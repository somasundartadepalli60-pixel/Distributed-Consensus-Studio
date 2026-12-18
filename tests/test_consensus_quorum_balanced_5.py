import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_quorum_balanced_5(self):
        c = config({'mode': 'quorum', 'strategy': 'balanced', 'nodes': 5, 'read_quorum': 2, 'write_quorum': 5})
        cluster = Cluster(c)
        self.assertEqual(cluster.quorum_sizes(), (3, 3))
        s = simulate(c)['summary']
        self.assertEqual(s['read_quorum'], 3)
        self.assertEqual(s['write_quorum'], 3)
        self.assertEqual(s['quorum_overlap'], True)
        self.assertEqual(s['elections'], 0)
        self.assertEqual(s['term'], 0)

