import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_validation_nodes_above_maximum(self):
        with self.assertRaises(ValueError):
            config({'nodes': 10})

