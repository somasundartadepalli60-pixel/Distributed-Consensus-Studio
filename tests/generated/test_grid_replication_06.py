"""Generated workload cases — regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class ConfigurationGrid(unittest.TestCase):

    def test_case_0720(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0721(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0722(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0723(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0724(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0725(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0726(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0727(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0728(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0729(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0730(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0731(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0732(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0733(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0734(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0735(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0736(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0737(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0738(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0739(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0740(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0741(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0742(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0743(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0744(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0745(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0746(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0747(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0748(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0749(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0750(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0751(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0752(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0753(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0754(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0755(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0756(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0757(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0758(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0759(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0760(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0761(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0762(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0763(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0764(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0765(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0766(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0767(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0768(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0769(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0770(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0771(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0772(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0773(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0774(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0775(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0776(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0777(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0778(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0779(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0780(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0781(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0782(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0783(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0784(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0785(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0786(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0787(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0788(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0789(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0790(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0791(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0792(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0793(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0794(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0795(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0796(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0797(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0798(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0799(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0800(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0801(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0802(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0803(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0804(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0805(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0806(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0807(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0808(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0809(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0810(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0811(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0812(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0813(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0814(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0815(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0816(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0817(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0818(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0819(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0820(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0821(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0822(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0823(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0824(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0825(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0826(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0827(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0828(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0829(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0830(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0831(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0832(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0833(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0834(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0835(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0836(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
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

    def test_case_0837(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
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

    def test_case_0838(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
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

    def test_case_0839(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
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
