import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_validation_steps_boolean(self):
        with self.assertRaises(ValueError):
            config({'steps': True})

