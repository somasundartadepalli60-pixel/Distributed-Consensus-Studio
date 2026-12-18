import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_quorum_balanced_6(self):
        c = config({'mode': 'quorum', 'strategy': 'balanced', 'nodes': 6, 'read_quorum': 2, 'write_quorum': 6})
        cluster = Cluster(c)
        self.assertEqual(cluster.quorum_sizes(), (4, 4))
        s = simulate(c)['summary']
        self.assertEqual(s['read_quorum'], 4)
        self.assertEqual(s['write_quorum'], 4)
        self.assertEqual(s['quorum_overlap'], True)
        self.assertEqual(s['elections'], 0)
        self.assertEqual(s['term'], 0)

