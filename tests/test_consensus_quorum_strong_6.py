import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_quorum_strong_6(self):
        c = config({'mode': 'quorum', 'strategy': 'strong', 'nodes': 6, 'read_quorum': 2, 'write_quorum': 6})
        cluster = Cluster(c)
        self.assertEqual(cluster.quorum_sizes(), (1, 6))
        s = simulate(c)['summary']
        self.assertEqual(s['read_quorum'], 1)
        self.assertEqual(s['write_quorum'], 6)
        self.assertEqual(s['quorum_overlap'], True)
        self.assertEqual(s['elections'], 0)
        self.assertEqual(s['term'], 0)

