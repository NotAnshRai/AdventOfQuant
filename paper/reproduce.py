"""Run all experiments. See METHODS.md for the assumptions of each one."""
import csv
import hashlib
from pathlib import Path

import numpy as np
import auction
import duel
import day22

ROOT = Path(__file__).resolve().parent
DATA, OUT = ROOT.parent/'data', ROOT/'results'


def read(file):
    return np.loadtxt(DATA/file,delimiter=',',skiprows=1)[:,1]


def save(stem,header,rows):
    with open(OUT/(stem+'.csv'),'w',newline='') as handle:
        writer = csv.writer(handle, lineterminator='\n')
        writer.writerow(header.split())
        for row in rows:
            writer.writerow([format(x,'.12g') if isinstance(x,(float,np.floating)) else x for x in row])


def verify():
    for line in (DATA/'SHA256SUMS').read_text().splitlines():
        checksum, file = line.split()
        if hashlib.sha256((DATA/file).read_bytes()).hexdigest()!=checksum:
            raise ValueError("Changed input: "+file)


def rivals(day,chosen):
    hist = read(f'day{day:02d}_field.csv').astype(np.int32)
    pos = chosen-(day==4)
    assert hist[pos]>0
    hist[pos] -= 1
    return hist


def duel_results(h):
    K = duel.kernel()
    own = K@h
    # A rival's old self interaction is zero. Insert the trial action.
    margin = own[None,:]+K.T-own[:,None]
    return own,(margin>0)@h,(margin==0)@h


def day_four():
    x = np.arange(1,101)
    h = rivals(4,63)
    M = duel.kernel()/10000
    eq = duel.equilibrium()
    q, alt = duel.reconstructed_models(eq)
    np.testing.assert_allclose(q,read('day04_model.csv'),atol=1e-12,rtol=0)
    smooth = np.where(x>=34,x.astype(float)**-3,0.)
    smooth /= smooth.sum()
    save('duel_equilibrium','step lp sampled gain_lp gain_sampled gain_uniform',
         zip(x,eq,smooth,M@eq,M@smooth,M.mean(axis=1)))
    total, ahead, tied = duel_results(h)
    u = total/(10000*h.sum())
    delta = (h/h.sum()-q)*(M[62]-M[66])
    save('duel_replay','step rivals raw place tied_other original_display base_share base_payoff extra_share extra_payoff contribution_63_minus_67',
         zip(x,h,u,1+ahead,tied,50+50*u,q,M@q,alt,M@alt,delta))
    moves = []
    for i in np.flatnonzero(h):
        for d in [-2,-1,1,2]:
            if 0<=i+d<len(h):
                change = h.copy()
                change[i] -= 1
                change[i+d] += 1
                r,a,t = duel_results(change)
                moves.append([i+1,i+d+1,abs(d),r.argmax()+1,a[62]+1,r[62]-r.max()])
    save('duel_moves','origin destination distance best_step_first_if_tie place_63 deficit_signed_units',moves)
    print('D4 | shares at 64–66, chosen step, U63 and U67')
    for f in (q,alt,h/h.sum()):
        values = M@f
        print(f[63:66].sum(), values.argmax()+1, values[[62,66]])
    print('D4 | net swing, signed share, TV, sampled gain',delta.sum(),
          delta[63:66].sum()/delta.sum(),sum(abs(eq-smooth))/2,max(M@smooth))
    print('D4 | perturbations that displace 63', [s for s in moves if s[-1]<0])


def small_rooms():
    rooms = [[(30,30),(100,100)],[(30,100),(100,30)],
             [(20,45),(100,100)],[(20,100),(45,100)]]
    def outcome(b, group):
        raw = [day22.average_payoff(b,list(r)) for r in group]
        pts = [day22.advent_points([b,*r],0) for r in group]
        floor = [30 if r==0 else p for r,p in zip(raw,pts)]
        return [np.mean(col) for col in (raw,pts,floor)]
    names = ['matched','split','matched_b','split_b']
    labels = [n+'_'+s for n in names for s in ('net','points','exact_zero')]
    save('auction_pairs','bid '+' '.join(labels),([b]+[v for g in rooms for v in outcome(b,g)] for b in range(101)))


def day_twenty_two():
    bids = auction.BIDS
    h = rivals(22,83)
    m = h.sum()
    t,a,e = [z[0] for z in auction.scores(h[None,:])]
    u = (a+e/2)/m
    save('auction_replay','bid rivals net place tied_other fraction_ahead points',
         zip(bids,h,t/m,1+a,e,u,auction.curve(u)))
    winners = h*(t+auction.ADJUST[83]>t[83])
    print('D22 | ahead, below 83, in 10–29', winners.sum(),winners[:83].sum(),winners[10:30].sum())
    H,tag,w = auction.load_rooms(DATA/'day22_rooms.csv.gz')
    assert np.isclose(w.sum(),1) and len(H)==53760
    q = (w/H.sum(axis=1))@H
    np.testing.assert_allclose(q,read('day22_model.csv'),rtol=0,atol=1e-12)
    band = []
    with open(DATA/'day22_second.csv') as f:
        for label,pct in list(csv.reader(f))[1:]:
            lo,hi = map(int,label.split('-'))
            ix = slice(lo,hi+1)
            band.append([label,100*q[ix].sum(),float(pct),h[ix].sum(),100*h[ix].sum()/m,winners[ix].sum()])
    save('auction_bands','bids original_pct other_pct rivals rivals_pct ahead',band)
    families = np.unique(tag)
    means, weights = [], []
    for g in families:
        mask = tag==g
        weight = w[mask].sum()
        weights.append(weight)
        means.append(auction.evaluate(H[mask],w[mask]/weight))
    means = np.array(means)
    net, mean_u, pts, tail, floor, floor_tail = np.tensordot(weights,means,axes=1).T
    expected_rank_score = auction.curve(mean_u)
    points_by_group = means[:,:,2]
    equal = points_by_group.mean(axis=0)
    save('auction_families','bid '+' '.join(families),zip(bids,*points_by_group))
    cross = list(auction.envelope(pts,equal))
    save('auction_weights','best start end',cross)
    removed = []
    for g,wt,r in zip(families,weights,points_by_group):
        leave = (pts-wt*r)/(1-wt)
        removed.append([g,wt,leave.argmax(),leave.max()])
    save('auction_omissions','excluded original_weight best_bid mean_points',removed)
    print('D22 | optimum intervals, omissions',cross,[(r[0],int(r[2])) for r in removed])
    rearranged = []
    for shuffle in [False,True]:
        G = auction.regroup(H,tag,w,shuffle)
        changed = auction.evaluate(G,w)
        np.testing.assert_allclose(changed[:,0],net,rtol=0,atol=1e-10)
        r = changed[:,2]
        i = np.argmax(abs(r-pts))
        print('D22 | shuffled, optimum, largest change', shuffle,r.argmax(),i,pts[i],r[i])
        rearranged.append(r)
    save('auction_synthetic','bid mean_net mean_u points_at_mean_u mean_points jensen_gap prob_lt40 mean_zero_rule prob_lt40_zero_rule equal_families cyclic shuffled',
         zip(bids,net,mean_u,expected_rank_score,pts,pts-expected_rank_score,tail,floor,floor_tail,equal,*rearranged))
    allowed = pts >= pts.max()-1
    print('D22 | net, rank, points, downside leaders',net.argmax(),mean_u.argmin(),pts.argmax(),
          np.argmin(np.where(allowed,tail,np.inf)))


def dice():
    me = [1,1,1,5,6,7]
    rows = []
    with open(DATA/'day21_partial.csv') as f:
        for die,people,_ in list(csv.reader(f))[1:]:
            theirs = [int(x) for x in die.split()]
            assert sum(theirs)==21 and len(theirs)==6
            margins = [x-y for x in me for y in theirs]
            rows.append([die,people,sum(x>0 for x in margins),sum(x<0 for x in margins),margins.count(0)])
    save('dice_matchups','die count wins losses ties',rows)


if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    verify()
    day_four()
    small_rooms()
    day_twenty_two()
    dice()
    import figures
    figures.draw()
