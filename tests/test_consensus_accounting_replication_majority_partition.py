import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_accounting_replication_majority_partition(self):
        r = simulate({'mode': 'replication', 'strategy': 'majority', 'scenario': 'partition', 'nodes': 5, 'steps': 80, 'seed': 19})
        s = r['summary']
        self.assertEqual(len(r['events']), 80)
        previous_messages = 0
        for e in r['events']:
            total = e['writes'] + e['blocked_writes'] + e['reads'] + e['blocked_reads']
            self.assertEqual(total, e['step'])
            self.assertLessEqual(e['stale_reads'], e['reads'])
            self.assertGreaterEqual(e['messages'], previous_messages)
            self.assertEqual(e['online'], sum(n['up'] for n in e['nodes']))
            self.assertEqual(e['divergent'], sum(n['lag'] > 0 for n in e['nodes']))
            previous_messages = e['messages']
        expected = round(100 * (s['reads'] + s['writes']) / 80, 2)
        self.assertEqual(s['availability'], expected)

