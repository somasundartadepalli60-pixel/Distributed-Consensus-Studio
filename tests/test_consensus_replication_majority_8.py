import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_replication_majority_8(self):
        r = simulate({'mode': 'replication', 'strategy': 'majority', 'nodes': 8, 'scenario': 'healthy', 'steps': 48, 'write_percent': 100, 'repair_interval': 1})
        s = r['summary']
        self.assertEqual(s['writes'], 48)
        self.assertEqual(s['blocked_writes'], 0)
        self.assertEqual(s['availability'], 100.0)
        self.assertEqual(s['lost_writes'], 0)
        self.assertEqual(s['elections'], 0)
        self.assertEqual(s['term'], 1)
        self.assertTrue(all(e['online'] == 8 for e in r['events']))
        self.assertTrue(all(e['leader'] == 0 for e in r['events']))

