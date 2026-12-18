import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_comparison_replication_2026(self):
        cfg = {'mode': 'replication', 'nodes': 5, 'steps': 80, 'scenario': 'partition', 'seed': 2026}
        results = compare(cfg)
        self.assertEqual([x['strategy'] for x in results], ['async', 'majority', 'all'])
        for item in results:
            expected = simulate(dict(cfg, strategy=item['strategy']))['summary']
            self.assertEqual(item['summary'], expected)
        self.assertEqual(results, compare(cfg))

