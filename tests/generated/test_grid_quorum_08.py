"""Generated workload cases — regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class ConfigurationGrid(unittest.TestCase):

    def test_case_0960(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0961(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0962(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0963(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0964(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0965(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0966(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0967(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0968(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0969(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0970(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0971(self):
        c = {'mode': 'quorum', 'strategy': 'strong', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0972(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0973(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0974(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0975(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0976(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0977(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0978(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0979(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0980(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0981(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0982(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0983(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0984(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0985(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0986(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0987(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0988(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0989(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0990(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0991(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0992(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0993(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0994(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0995(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0996(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0997(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0998(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_0999(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1000(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1001(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1002(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1003(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1004(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1005(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1006(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1007(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1008(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1009(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1010(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1011(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1012(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1013(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1014(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1015(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1016(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1017(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1018(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1019(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1020(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1021(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1022(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1023(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1024(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1025(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1026(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1027(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1028(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1029(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1030(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1031(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1032(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1033(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1034(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1035(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1036(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1037(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1038(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1039(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1040(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1041(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1042(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1043(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1044(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1045(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1046(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1047(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1048(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1049(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1050(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1051(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1052(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1053(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1054(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1055(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1056(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1057(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1058(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1059(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1060(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1061(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1062(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1063(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1064(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1065(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1066(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1067(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1068(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1069(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1070(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 2}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1071(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1072(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1073(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1074(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1075(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1076(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1077(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1078(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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

    def test_case_1079(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 2, 'write_quorum': 1}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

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
