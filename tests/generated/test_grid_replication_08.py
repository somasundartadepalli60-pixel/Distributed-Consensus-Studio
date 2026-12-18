"""Generated workload cases — regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class ConfigurationGrid(unittest.TestCase):

    def test_case_0960(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0961(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0962(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0963(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0964(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0965(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0966(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0967(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0968(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0969(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0970(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

    def test_case_0971(self):
        c = {'mode': 'replication', 'strategy': 'all', 'nodes': 7, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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
