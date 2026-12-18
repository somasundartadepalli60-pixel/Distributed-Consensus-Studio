import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_consensus_majority_partition_8(self):
        r = simulate({'mode': 'consensus', 'strategy': 'majority', 'scenario': 'partition', 'nodes': 8, 'steps': 64, 'seed': 42})
        previous = 0
        committed_versions = []
        for e in r['events']:
            self.assertGreaterEqual(e['committed'], previous)
            self.assertEqual(e['committed'], e['writes'])
            if e['committed'] > previous:
                committed_versions.append(e['step'])
            for node in e['nodes']:
                log = node['log_versions']
                self.assertEqual(log, committed_versions[:len(log)])
                self.assertEqual(len(log), node['log_length'])
            previous = e['committed']
        self.assertEqual(r['summary']['committed'], previous)

