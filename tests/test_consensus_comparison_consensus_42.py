import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_comparison_consensus_42(self):
        cfg = {'mode': 'consensus', 'nodes': 5, 'steps': 80, 'scenario': 'partition', 'seed': 42}
        results = compare(cfg)
        self.assertEqual([x['strategy'] for x in results], ['majority', 'all'])
        for item in results:
            expected = simulate(dict(cfg, strategy=item['strategy']))['summary']
            self.assertEqual(item['summary'], expected)
        self.assertEqual(results, compare(cfg))

