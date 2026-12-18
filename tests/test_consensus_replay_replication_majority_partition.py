import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_replay_replication_majority_partition(self):
        cfg = {'mode': 'replication', 'strategy': 'majority', 'scenario': 'partition', 'nodes': 7, 'steps': 100, 'seed': 2026}
        first = simulate(cfg)
        second = simulate(cfg)
        self.assertEqual(first, second)
        self.assertEqual(workload(config(cfg)), workload(config(cfg)))
        self.assertEqual([e['step'] for e in first['events']], list(range(1, 101)))

