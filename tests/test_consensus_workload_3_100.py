import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_workload_3_100(self):
        items = workload(config({'nodes': 3, 'steps': 100, 'keys': 4, 'write_percent': 100, 'seed': 42}))
        self.assertEqual(len(items), 100)
        self.assertEqual([x['step'] for x in items], list(range(1, 101)))
        for item in items:
            self.assertIn(item['client'], range(3))
            self.assertIn(item['target'], range(3))
            self.assertIn(item['key'], range(4))
            self.assertEqual(sorted(item['order']), list(range(3)))
            self.assertIn(item['fault'], range(100))
        self.assertTrue(all(x['write'] for x in items))

