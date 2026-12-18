"""Generate executable regression cases from distinct policy and workload configurations."""
from itertools import product
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'tests'/'generated'
ROOT.mkdir(parents=True,exist_ok=True)
for p in ROOT.glob('test_grid_*.py'):
    p.unlink()

POLICIES={'replication':('async','majority','all'),
          'quorum':('weak','balanced','strong','custom'),
          'consensus':('majority','all')}

BODY = """
        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
            self.assertGreaterEqual(e['committed'],previous_commit)
            self.assertLessEqual(e['acks'],e['online'])
            self.assertEqual(e['version'] is None,e['acks']==0)
            for n in e['nodes']:
                self.assertEqual(len(n['versions']),c['keys'])
                self.assertTrue(all(0<=v<=i for v in n['versions']))
                self.assertEqual(n['log_length'],len(n['log_versions']))
                self.assertEqual(n['log_versions'],sorted(set(n['log_versions'])))
            previous_messages,previous_term,previous_commit=e['messages'],e['term'],e['committed']
"""
LEADER = """
        majority=c['nodes']//2+1
        for e in events:
            leaders=[n for n in e['nodes'] if n['role']=='leader']
            self.assertEqual(len(leaders),int(e['leader'] is not None))
            if e['acks']:
                self.assertGreaterEqual(sum(n['up'] and n['group']==leaders[0]['group'] for n in e['nodes']),majority)
            if e['acks'] and e['operation']=='write':
                needed=1 if c['strategy']=='async' else majority if c['strategy']=='majority' else c['nodes']
                self.assertGreaterEqual(e['acks'],needed)
        if c['strategy']!='async':
            self.assertEqual(s['lost_writes'],0)
            self.assertEqual(s['stale_reads'],0)
"""
QUORUM = """
        r,w=s['read_quorum'],s['write_quorum']
        self.assertEqual(s['quorum_overlap'],r+w>c['nodes'])
        self.assertEqual(s['elections'],0)
        self.assertEqual(s['term'],0)
        for e in events:
            self.assertIsNone(e['leader'])
            self.assertEqual(sum(n['role']=='leader' for n in e['nodes']),0)
            if e['acks']:
                self.assertEqual(e['acks'],w if e['operation']=='write' else r)
        if s['quorum_overlap']:
            self.assertEqual(s['stale_reads'],0)
"""
CONSENSUS = """
        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])
"""

total=0
for mode,strategies in POLICIES.items():
    combinations=product(strategies,(3,5,7),('healthy','crash','partition','chaos'),(0,7,91),(1,4,12),(10,55,100))
    for i,(strategy,n,scenario,seed,interval,write) in enumerate(combinations):
        c=dict(mode=mode,strategy=strategy,nodes=n,scenario=scenario,seed=seed,
               repair_interval=interval,write_percent=write,steps=20,keys=3)
        if mode=='quorum' and strategy=='custom':
            c.update(read_quorum=1 if seed==0 else n//2+1,write_quorum=1 if seed==91 else n//2+1)
        path=ROOT/f'test_grid_{mode}_{i//120:02d}.py'
        if i%120==0:
            path.write_text('"""Generated workload cases — regenerate with tools/generate_benchmarks.py."""\nimport unittest\nfrom engine import simulate\n\nclass ConfigurationGrid(unittest.TestCase):\n')
        with path.open('a') as f:
            f.write(f'\n    def test_case_{i:04d}(self):\n        c = {c!r}\n        result = simulate(c)\n        events = result["events"]\n        s = result["summary"]\n')
            f.write(BODY.rstrip()+'\n')
            f.write((QUORUM if mode=='quorum' else LEADER).rstrip()+'\n')
            if mode=='consensus':
                f.write(CONSENSUS.rstrip()+'\n')
        total+=1
print(f'Generated {total} distinct cases.')
