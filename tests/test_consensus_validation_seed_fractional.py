import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_validation_seed_fractional(self):
        with self.assertRaises(ValueError):
            config({'seed': 1.5})

