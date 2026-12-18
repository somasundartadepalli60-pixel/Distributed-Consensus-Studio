import unittest
from engine import simulate, compare, config, Cluster, workload, POLICIES

class EngineTests(unittest.TestCase):
    def test_healthy_consensus(self):
        result=simulate(dict(mode='consensus',nodes=5,scenario='healthy',write_percent=100,steps=24))
        self.assertEqual(result['summary']['committed'],24)
        self.assertEqual(result['summary']['availability'],100)
        self.assertEqual(result['summary']['lost_writes'],0)
        self.assertEqual(result['summary']['divergent'],0)

    def test_majority_partition(self):
        result=simulate(dict(mode='consensus',nodes=5,scenario='partition',write_percent=100,steps=24))
        self.assertGreater(result['summary']['blocked_writes'],0)
        self.assertGreaterEqual(result['summary']['elections'],1)
        self.assertEqual(result['summary']['lost_writes'],0)
        self.assertTrue(all(e['acks']>=3 for e in result['events'] if e['version'] is not None))

    def test_all_nodes_policy(self):
        result=simulate(dict(mode='consensus',strategy='all',nodes=5,scenario='partition',steps=24,write_percent=100))
        mid=[e for e in result['events'] if 6<=e['step']<18]
        self.assertTrue(all(e['acks']==0 for e in mid))

    def test_quorum_overlap(self):
        c=dict(mode='quorum',nodes=5,steps=48,scenario='partition',seed=7)
        self.assertGreater(simulate(dict(c,strategy='weak'))['summary']['stale_reads'],0)
        for strategy in ('balanced','strong'):
            r=simulate(dict(c,strategy=strategy))
            self.assertEqual(r['summary']['stale_reads'],0)
            self.assertTrue(r['summary']['quorum_overlap'])

    def test_async_loss(self):
        c=dict(mode='replication',strategy='async',nodes=5,steps=48,scenario='partition',seed=7)
        self.assertGreater(simulate(c)['summary']['lost_writes'],0)
        self.assertEqual(simulate(dict(c,strategy='majority'))['summary']['lost_writes'],0)

    def test_determinism(self):
        for mode in POLICIES:
            c=dict(mode=mode,scenario='chaos',seed=99)
            self.assertEqual(simulate(c),simulate(c))

    def test_compare_preserves_workload(self):
        for mode in POLICIES:
            c=config(dict(mode=mode))
            traces=[workload(dict(c,strategy=s)) for s in POLICIES[mode]]
            self.assertTrue(all(t==traces[0] for t in traces))
            self.assertEqual(len(compare(c)),len(POLICIES[mode]))

    def test_invalid_configs(self):
        for c in [None,{'nodes':True},{'nodes':10},{'mode':'invalid'},{'seed':-1},
                  {'steps':0},{'scenario':'external'},{'mode':'quorum','read_quorum':0},
                  {'mode':'consensus','strategy':'async'},{'keys':20}]:
            with self.subTest(c=c),self.assertRaises((ValueError,TypeError)):
                config(c)

    def test_no_majority(self):
        c=Cluster(config(dict(mode='consensus')))
        for n in c.nodes[1:]:
            n.up=False
        self.assertIn('no majority',c.elect())
        self.assertIsNone(c.leader)
        self.assertEqual(c.leader_operation(dict(client=0,key=0,step=1,write=True))[2],0)
