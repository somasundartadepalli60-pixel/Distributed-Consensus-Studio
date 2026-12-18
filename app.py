"""Local-only HTTP application; session-owned run storage."""
import json
import os
import re
import secrets
import sqlite3
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from http.cookies import SimpleCookie, CookieError
from pathlib import Path
from engine import simulate, compare

ROOT=Path(__file__).resolve().parent
DB=Path(os.environ.get('CONSENSUS_DB',str(ROOT/'experiments.sqlite3')))

@contextmanager
def connect():
    db=sqlite3.connect(DB,timeout=5)
    try:
        with db:
            db.execute('CREATE TABLE IF NOT EXISTS runs(id INTEGER PRIMARY KEY, owner TEXT NOT NULL, result TEXT NOT NULL, created TEXT DEFAULT CURRENT_TIMESTAMP)')
            yield db
    finally:
        db.close()

class Handler(BaseHTTPRequestHandler):
    def session(self):
        cookie=SimpleCookie()
        try:
            cookie.load(self.headers.get('Cookie',''))
            token=cookie['studio'].value
            if re.fullmatch('[a-f0-9]{64}',token): return token
        except (KeyError,CookieError,ValueError):
            pass
        self.new_token=secrets.token_hex(32)
        return self.new_token

    def send(self,status,body,mime='application/json'):
        if mime=='application/json': body=json.dumps(body,allow_nan=False).encode()
        self.send_response(status)
        for k,v in {'Content-Type':mime,'Content-Length':str(len(body)),'Cache-Control':'no-store','X-Content-Type-Options':'nosniff','X-Frame-Options':'DENY','Referrer-Policy':'no-referrer','Content-Security-Policy':"default-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'"}.items():
            self.send_header(k,v)
        if getattr(self,'new_token',None):
            self.send_header('Set-Cookie',f'studio={self.new_token}; HttpOnly; SameSite=Strict; Path=/')
        self.end_headers()
        self.wfile.write(body)

    def allowed(self,write=False):
        port=self.server.server_port
        host=self.headers.get('Host')
        if host not in (f'127.0.0.1:{port}',f'localhost:{port}'): return False
        return not write or (self.headers.get('Origin') in (None,'http://'+host) and self.headers.get('Sec-Fetch-Site')!='cross-site')

    def do_GET(self):
        if not self.allowed(): return self.send(403,{'error':'Invalid host'})
        owner=self.session()
        assets={'/':('index.html','text/html; charset=utf-8'),'/app.js':('app.js','application/javascript'),'/style.css':('style.css','text/css')}
        if self.path in assets:
            filename,mime=assets[self.path]
            return self.send(200,(ROOT/'static'/filename).read_bytes(),mime)
        with connect() as db:
            if self.path=='/api/history':
                rows=db.execute('SELECT id,created FROM runs WHERE owner=? ORDER BY id DESC LIMIT 50',(owner,)).fetchall()
                return self.send(200,[dict(id=i,created=t) for i,t in rows])
            match=re.fullmatch(r'/api/history/(\d{1,18})',self.path)
            if match:
                row=db.execute('SELECT result FROM runs WHERE id=? AND owner=?',(int(match[1]),owner)).fetchone()
                if row: return self.send(200,json.loads(row[0]))
        return self.send(404,{'error':'Not found'})

    def do_POST(self):
        if not self.allowed(True): return self.send(403,{'error':'Origin or host rejected'})
        owner=self.session()
        if self.path not in ('/api/run','/api/compare'): return self.send(404,{'error':'Not found'})
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=32768: return self.send(413,{'error':'Request size rejected'})
            if self.headers.get_content_type()!='application/json': return self.send(415,{'error':'JSON required'})
            data=json.loads(self.rfile.read(size))
            if self.path=='/api/compare': return self.send(200,compare(data))
            result=simulate(data)
            with connect() as db:
                db.execute('INSERT INTO runs(owner,result) VALUES(?,?)',(owner,json.dumps(result)))
                db.execute('DELETE FROM runs WHERE owner=? AND id NOT IN (SELECT id FROM runs WHERE owner=? ORDER BY id DESC LIMIT 50)',(owner,owner))
            return self.send(200,result)
        except (ValueError,TypeError,OverflowError):
            return self.send(400,{'error':'Invalid cluster configuration. Check policy and numeric ranges.'})

    def do_DELETE(self):
        if not self.allowed(True): return self.send(403,{'error':'Origin or host rejected'})
        owner=self.session()
        match=re.fullmatch(r'/api/history/(\d{1,18})',self.path)
        if not match: return self.send(404,{'error':'Not found'})
        with connect() as db:
            changed=db.execute('DELETE FROM runs WHERE id=? AND owner=?',(int(match[1]),owner)).rowcount
        return self.send(200 if changed else 404,{'deleted':bool(changed)})

if __name__=='__main__':
    print('Distributed Consensus Studio: http://127.0.0.1:8000')
    ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
