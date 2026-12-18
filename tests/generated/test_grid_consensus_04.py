"""Generated workload cases — regenerate with tools/generate_benchmarks.py."""
import unittest
from engine import simulate

class ConfigurationGrid(unittest.TestCase):

    def test_case_0480(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0481(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0482(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0483(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0484(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0485(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0486(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0487(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0488(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0489(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0490(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0491(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0492(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0493(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0494(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0495(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0496(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0497(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0498(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0499(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0500(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0501(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0502(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0503(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0504(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0505(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0506(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0507(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0508(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0509(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0510(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0511(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0512(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'partition', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0513(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0514(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0515(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0516(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0517(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0518(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0519(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0520(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0521(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0522(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0523(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0524(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0525(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0526(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0527(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0528(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0529(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0530(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0531(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0532(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0533(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0534(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0535(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0536(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0537(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0538(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0539(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 5, 'scenario': 'chaos', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0540(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0541(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0542(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0543(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0544(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0545(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0546(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0547(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0548(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0549(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0550(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0551(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0552(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0553(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0554(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0555(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0556(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0557(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0558(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0559(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0560(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0561(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0562(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0563(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0564(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0565(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0566(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'healthy', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0567(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0568(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0569(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0570(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0571(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0572(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0573(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0574(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0575(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 0, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0576(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0577(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0578(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0579(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0580(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0581(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0582(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0583(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0584(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 7, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0585(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0586(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0587(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0588(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0589(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0590(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0591(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0592(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0593(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'crash', 'seed': 91, 'repair_interval': 12, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0594(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0595(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0596(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 1, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0597(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 10, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0598(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 55, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])

    def test_case_0599(self):
        c = {'mode': 'consensus', 'strategy': 'all', 'nodes': 7, 'scenario': 'partition', 'seed': 0, 'repair_interval': 4, 'write_percent': 100, 'steps': 20, 'keys': 3}
        result = simulate(c)
        events = result["events"]
        s = result["summary"]

        self.assertEqual(len(events), c['steps'])
        self.assertEqual(s['reads']+s['writes']+s['blocked_reads']+s['blocked_writes'],c['steps'])
        self.assertEqual(s['availability'],round(100*(s['writes']+s['reads'])/c['steps'],2))
        self.assertLessEqual(s['stale_reads'],s['reads'])
        self.assertEqual(s['divergent'],events[-1]['divergent'])
        self.assertEqual(s['elections'],events[-1]['elections'])
        self.assertEqual(s['messages'],events[-1]['messages'])
        previous_messages = previous_term = previous_commit = 0
        for i,e in enumerate(events,1):
            self.assertEqual(e['step'],i)
            self.assertEqual(len(e['nodes']),c['nodes'])
            self.assertEqual(e['online'],sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'],sum(n['lag']>0 for n in e['nodes']))
            self.assertEqual(e['reads']+e['writes']+e['blocked_reads']+e['blocked_writes'],i)
            self.assertGreaterEqual(e['messages'],previous_messages)
            self.assertGreaterEqual(e['term'],previous_term)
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

        committed=[]
        self.assertEqual(s['committed'],s['writes'])
        for e in events:
            if e['operation']=='write' and e['acks']:
                committed.append(e['step'])
            self.assertEqual(e['committed'],len(committed))
            for n in e['nodes']:
                self.assertEqual(n['log_versions'],committed[:n['log_length']])
