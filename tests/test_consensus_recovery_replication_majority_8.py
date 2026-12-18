import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_recovery_replication_majority_8(self):
        r = simulate({'mode': 'replication', 'strategy': 'majority', 'nodes': 8, 'scenario': 'crash', 'steps': 48, 'write_percent': 100})
        events = r['events']
        self.assertFalse(events[11]['nodes'][0]['up'])
        self.assertNotEqual(events[11]['leader'], 0)
        self.assertEqual(events[11]['online'], 7)
        self.assertGreaterEqual(events[11]['elections'], 1)
        self.assertGreaterEqual(events[11]['term'], 2)
        self.assertTrue(all(n['up'] for n in events[35]['nodes']))
        self.assertEqual(events[35]['online'], 8)
        self.assertEqual(r['summary']['lost_writes'], 0)

