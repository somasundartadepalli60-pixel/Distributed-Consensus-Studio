"""Generated workload cases — regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class ConfigurationGrid(unittest.TestCase):

    def test_case_1200(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1201(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1202(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1203(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1204(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1205(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1206(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1207(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1208(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1209(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1210(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1211(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1212(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1213(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1214(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1215(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1216(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1217(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1218(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1219(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1220(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1221(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1222(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1223(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1224(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1225(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1226(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1227(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1228(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1229(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1230(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1231(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1232(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1233(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1234(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1235(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1236(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1237(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1238(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1239(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1240(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1241(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1242(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1243(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1244(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1245(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1246(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1247(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1248(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1249(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1250(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1251(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1252(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1253(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1254(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1255(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1256(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1257(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1258(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1259(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1260(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1261(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1262(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1263(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1264(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1265(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1266(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1267(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1268(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1269(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1270(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1271(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1272(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1273(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1274(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1275(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1276(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1277(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 1, 'write_quorum': 4}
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

    def test_case_1278(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1279(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1280(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1281(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1282(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1283(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1284(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1285(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1286(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 4}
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

    def test_case_1287(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1288(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1289(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1290(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1291(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1292(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1293(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1294(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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

    def test_case_1295(self):
        c = {'mode': 'quorum', 'strategy': 'custom', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3, 'read_quorum': 4, 'write_quorum': 1}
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
