import unittest
from engine import simulate, config, compare, Cluster, workload


class ConsensusRegression(unittest.TestCase):
    def test_partition_replication_all_4(self):
        r = simulate({'mode': 'replication', 'strategy': 'all', 'scenario': 'partition', 'nodes': 4, 'steps': 48, 'write_percent': 100})
        events = r['events']
        self.assertIn('Network partition created', events[11]['notice'])
        self.assertIn('Cluster healed', events[35]['notice'])
        for e in events[11:35]:
            self.assertEqual(len({n['group'] for n in e['nodes']}), 2)
            if e['leader'] is not None:
                leader = e['nodes'][e['leader']]
                members = [n for n in e['nodes'] if n['up'] and n['group'] == leader['group']]
                self.assertGreaterEqual(len(members), 3)
        for e in events[35:]:
            self.assertTrue(all(n['up'] and n['group'] == 0 for n in e['nodes']))
        self.assertEqual(events[34]['writes'], events[10]['writes'])
        self.assertEqual(events[34]['blocked_writes'] - events[10]['blocked_writes'], 24)

