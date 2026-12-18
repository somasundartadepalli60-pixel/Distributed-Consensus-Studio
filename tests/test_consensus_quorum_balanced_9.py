import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_quorum_balanced_9(self):
        c = config({'mode': 'quorum', 'strategy': 'balanced', 'nodes': 9, 'read_quorum': 2, 'write_quorum': 9})
        cluster = Cluster(c)
        self.assertEqual(cluster.quorum_sizes(), (5, 5))
        s = simulate(c)['summary']
        self.assertEqual(s['read_quorum'], 5)
        self.assertEqual(s['write_quorum'], 5)
        self.assertEqual(s['quorum_overlap'], True)
        self.assertEqual(s['elections'], 0)
        self.assertEqual(s['term'], 0)

