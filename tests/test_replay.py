"""Run after paper/reproduce.py so the checks cover the actual exported tables."""
import csv
import sys
import unittest
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'paper'))
import auction
import day22
import duel
import reproduce as job


def table(name):
    return np.genfromtxt(job.OUT/(name+'.csv'),delimiter=',',names=True)


class DuelTests(unittest.TestCase):
    def test_payoffs(self):
        K=duel.kernel()
        np.testing.assert_array_equal(K,-K.T)
        for x in range(1,101):
            for y in range(1,101):
                self.assertAlmostEqual(duel.payoff(x,y),K[x-1,y-1]/10000,places=14)

    def test_rules(self):
        A,B=duel.A,duel.B
        for fn,args,step,value in [(duel.best_response,A,49,.235),(duel.best_response,B,59,.149),
                                 (duel.maximin,[A,B],39,.085),(duel.minimax_regret,[A,B],49,.110)]:
            b,v=fn(args)
            self.assertEqual(b,step)
            self.assertAlmostEqual(v,value)

    def test_envelope_exact(self):
        K=duel.kernel().tolist()
        for lam,winners in [(0,[49]),(F(75,98),[39,49]),(F(4,5),[39]),(F(145,177),[39,59]),(1,[59])]:
            pay=[(1-lam)*v[49]+lam*F(v[39]+v[59],2) for v in K]
            self.assertEqual([i+1 for i,x in enumerate(pay) if x==max(pay)],winners)

    def test_linear_program(self):
        p=duel.equilibrium()
        self.assertAlmostEqual(sum(p),1)
        self.assertGreaterEqual(min(p),-1e-9)
        u=duel.kernel()@p/10000
        self.assertLess(u.max(),1e-8)
        self.assertLess(max(abs(u[p>1e-8])),1e-8)

    def test_duel_receipt(self):
        h=job.rivals(4,63)
        k=duel.kernel()[62]
        self.assertEqual([int(h[np.sign(k)==x].sum()) for x in (1,0,-1)],[204,2,315])
        a=table('duel_replay')
        self.assertEqual((a[62]['place'],a[62]['tied_other'],a[66]['place']),(1,2,333))
        self.assertAlmostEqual(a[62]['original_display'],51.71,places=2)
        self.assertEqual((a['base_payoff'].argmax(),a['extra_payoff'].argmax()),(66,62))
        self.assertAlmostEqual(a['contribution_63_minus_67'].sum(),(a['raw']-a['base_payoff'])[[62,66]]@[1,-1])

    def test_perturbations(self):
        a=table('duel_moves')
        self.assertEqual((len(a),sum(a['distance']==1)),(287,144))
        self.assertEqual([tuple(r) for r in a if r[-1]<0],[(64,62,2,41,25,-1682)])


class AuctionTests(unittest.TestCase):
    def test_pencil_examples(self):
        for room,score,points in [([40,0,0],[60,25,25],[100,37,37]),([40,100,100],[-40,-25,-25],[30,65,65]),
                                  ([40,0,100],[10,0,0],[100,37,37]),([31,30,30],[69,-5,-5],[100,37,37]),
                                  ([100]*3,[-50]*3,[47.5]*3)]:
            self.assertEqual(day22.room_scores(room),score)
            self.assertEqual([day22.advent_points(room,i) for i in range(3)],points)

    def test_fast_against_direct(self):
        # 1000 unordered rival rooms, all 101 candidate bids.
        pool=[0,1,20,30,40,45,50,83,99,100]
        rooms=[r for m in range(1,5) for r in combinations_with_replacement(pool,m)]
        H=np.array([np.bincount(r,minlength=101) for r in rooms],dtype=np.int32)
        for lo in range(0,len(H),100):
            net,a,e=auction.scores(H[lo:lo+100])
            for i,r in enumerate(rooms[lo:lo+100]):
                for b in range(101):
                    self.assertEqual(net[i,b]/len(r),day22.average_payoff(b,r))
                    self.assertAlmostEqual(auction.curve((a[i,b]+e[i,b]/2)/len(r)),
                                           day22.advent_points([b,*r],0))

    def test_auction_receipt(self):
        h=job.rivals(22,83)
        self.assertEqual((sum(h[:83]),h[83],sum(h[84:])),(267,3,24))
        a=table('auction_replay')
        self.assertEqual((a[83]['place'],a[83]['tied_other'],round(a[83]['points'],1)),(177,3,42.6))
        self.assertEqual(a['net'].argmax(),24)
        np.testing.assert_allclose(np.diff(a['net']),50*(h[1:]+h[:-1])/294-1,atol=1e-9,rtol=0)
        self.assertEqual(round(a[24]['net'],2),21.41)

    def test_marginal_example(self):
        t=table('auction_pairs')
        def best(k):
            return np.flatnonzero(t[k]==max(t[k])).tolist()
        for s in ('','_b'):
            np.testing.assert_array_equal(t['matched'+s+'_net'],t['split'+s+'_net'])
        self.assertEqual(best('matched_net'),[31])
        self.assertEqual(best('matched_points'),[100])
        self.assertEqual(best('split_points'),list(range(31,50)))
        for rule in ['points','exact_zero']:
            self.assertEqual(best('matched_b_'+rule),list(range(21,25)))
            self.assertEqual(best('split_b_'+rule),list(range(46,50)))

    def test_reweighting(self):
        t=table('auction_synthetic')
        self.assertEqual((t['mean_net'].argmax(),t['mean_u'].argmin(),t['mean_points'].argmax()),(4,4,82))
        self.assertTrue(np.all(t['jensen_gap']>=-1e-9))
        l,r=t['mean_points'],t['equal_families']
        ans=sorted(auction.envelope(l,r))
        self.assertEqual([x[0] for x in ans],[5,82])
        self.assertAlmostEqual(ans[0][1],.319777034,places=7)
        self.assertAlmostEqual(ans[0][1],ans[1][2])

    def test_conservation(self):
        H,t,w=auction.load_rooms(job.DATA/'day22_rooms.csv.gz')
        self.assertEqual(len(H),53760)
        q=w/H.sum(axis=1)
        for s in (False,True):
            G=auction.regroup(H,t,w,s)
            np.testing.assert_allclose(q@G,q@H,atol=1e-12,rtol=0)

    def test_all_replacements_by_direct_matches(self):
        for day,played,name in [(4,63,'duel'),(22,83,'auction')]:
            h=job.rivals(day,played)
            actions=np.arange(day==4,101)
            rivals=np.repeat(actions,h)
            for x,row in zip(actions,table(name+'_replay'),strict=True):
                b=np.r_[x,rivals]
                if day==22:
                    match=np.where(b[:,None]>b,100,np.where(b[:,None]==b,50,0))-b[:,None]
                    scale=1
                else:
                    hit=b[:,None]*np.where(b[:,None]<=b,100,100-b)
                    match=hit-hit.T
                    scale=10000
                np.fill_diagonal(match,0)
                total=match.sum(axis=1)
                self.assertAlmostEqual(total[0]/scale/len(rivals),row['raw' if day==4 else 'net'])
                self.assertEqual(1+sum(total>total[0]),row['place'])
                self.assertEqual(sum(total==total[0])-1,row['tied_other'])

    def test_partial_dice(self):
        job.verify()
        with open(job.OUT/'dice_matchups.csv') as f:
            data=list(csv.DictReader(f))
        self.assertEqual([int(r['wins'])-int(r['losses']) for r in data[:2]],[1,1])
        self.assertEqual(sum(int(r['count']) for r in data),128)


if __name__=="__main__":
    unittest.main()
