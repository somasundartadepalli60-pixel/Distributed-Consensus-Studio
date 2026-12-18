import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_quorum_strong_3(self):
        c = config({'mode': 'quorum', 'strategy': 'strong', 'nodes': 3, 'read_quorum': 2, 'write_quorum': 3})
        cluster = Cluster(c)
        self.assertEqual(cluster.quorum_sizes(), (1, 3))
        s = simulate(c)['summary']
        self.assertEqual(s['read_quorum'], 1)
        self.assertEqual(s['write_quorum'], 3)
        self.assertEqual(s['quorum_overlap'], True)
        self.assertEqual(s['elections'], 0)
        self.assertEqual(s['term'], 0)

