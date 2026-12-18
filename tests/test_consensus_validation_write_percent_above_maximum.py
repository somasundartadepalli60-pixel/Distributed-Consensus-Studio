import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_validation_write_percent_above_maximum(self):
        with self.assertRaises(ValueError):
            config({'write_percent': 101})

