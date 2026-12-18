import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_validation_nodes_fractional(self):
        with self.assertRaises(ValueError):
            config({'nodes': 1.5})

