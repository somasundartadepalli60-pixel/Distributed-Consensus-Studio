"""Generated workload cases — regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class ConfigurationGrid(unittest.TestCase):

    def test_case_0600(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0601(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0602(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0603(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0604(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0605(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0606(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0607(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0608(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0609(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0610(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0611(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0612(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0613(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0614(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0615(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0616(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0617(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0618(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0619(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0620(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0621(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0622(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0623(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0624(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0625(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0626(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0627(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0628(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0629(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0630(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0631(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0632(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0633(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0634(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0635(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0636(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0637(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0638(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0639(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0640(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0641(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0642(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0643(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0644(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0645(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0646(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0647(self):
        c = {'mode': 'replication', 'strategy': 'majority', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0648(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0649(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0650(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0651(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0652(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0653(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0654(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0655(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0656(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0657(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0658(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0659(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0660(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0661(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0662(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0663(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0664(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0665(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0666(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0667(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0668(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0669(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0670(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0671(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0672(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0673(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0674(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0675(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0676(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0677(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0678(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0679(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0680(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0681(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0682(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0683(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0684(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0685(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0686(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0687(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0688(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0689(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0690(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0691(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0692(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0693(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0694(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0695(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0696(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0697(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0698(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0699(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0700(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0701(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0702(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0703(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0704(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0705(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0706(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0707(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0708(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0709(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0710(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0711(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0712(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0713(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0714(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0715(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0716(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0717(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0718(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0719(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 3, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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
