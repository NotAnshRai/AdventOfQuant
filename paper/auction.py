"""Vectorised auction replay. Scores use integer totals until the final division."""
import gzip
import csv
import numpy as np

BIDS = np.arange(101,dtype=np.int32)
# Rows are trial bids, columns rival bids.
ADJUST = 50*np.sign(BIDS-BIDS[:,None])


def scores(H):
    """For each room (row) and trial (column), return total net, number ahead, ties."""
    m = H.sum(axis=1,dtype=np.int32)[:,None]
    if np.any(m < 1) or np.any(H < 0):
        raise ValueError("Need at least one opponent and nonnegative counts")
    totals = 100*H.cumsum(axis=1,dtype=np.int32) - 50*H - m*BIDS
    # Replace the phantom tie against each rival's own bid by the trial matchup.
    gaps = totals[:,None,:] + ADJUST - totals[:,:,None]
    ahead = ((gaps>0)*H[:,None,:]).sum(axis=2)
    ties = ((gaps==0)*H[:,None,:]).sum(axis=2)
    return totals, ahead, ties


def curve(u):
    return 30 + 70 * (1-u)/(1+2*u)


def load_rooms(file):
    with gzip.open(file,'rt') as handle:
        rows = csv.reader(handle)
        header = next(rows)
        assert header[4:] == ['bid_'+str(i) for i in BIDS]
        tags, weights, hist = [], [], []
        for i,(ident,family,weight,size,*row) in enumerate(rows,1):
            h = list(map(int,row))
            assert int(ident)==i and sum(h)==int(size) and min(h)>=0
            hist.append(h)
            tags.append(family)
            weights.append(float(weight))
    return np.array(hist,dtype=np.int32), np.array(tags), np.array(weights)


def evaluate(H,W,batch=256):
    """Aggregate scores in bounded batches. Lower tail means points strictly under 40."""
    out = np.zeros((101,6))
    for k in range(0,len(H),batch):
        h = H[k:k+batch]
        w = W[k:k+batch]
        money, ahead, ties = scores(h)
        m = h.sum(axis=1)[:,None]
        u = (ahead+ties/2)/m
        points = curve(u)
        alt = np.where(money==0,30,points)
        for i,x in enumerate([money/m,u,points,points<40,alt,alt<40]):
            out[:,i] += np.einsum('i,ij->j',w,x)
    return out


def regroup(H,tags,W,shuffle=False):
    """Change who meets whom, preserving the exact bid histogram per family and size."""
    out = np.zeros_like(H)
    sizes = H.sum(axis=1)
    rng = np.random.default_rng(20261226)
    for tag in np.unique(tags):
        for m in np.unique(sizes[tags==tag]):
            idx = np.flatnonzero((tags==tag)&(sizes==m))
            assert np.ptp(W[idx]) == 0
            total = H[idx].sum(axis=0)
            pool = np.repeat(BIDS,total)
            if shuffle:
                rng.shuffle(pool)
                dealt = pool.reshape(len(idx),m)
            else:
                dealt = pool.reshape(m,len(idx)).T
            ids = (dealt+101*np.arange(len(idx))[:,None]).ravel()
            out[idx] = np.bincount(ids,minlength=101*len(idx)).reshape(-1,101)
            assert np.array_equal(out[idx].sum(axis=0),total)
    assert np.array_equal(sizes,out.sum(axis=1))
    return out


def envelope(left,right):
    """All optimality intervals along a line between two model weightings."""
    slope = right-left
    for b in range(len(left)):
        lo,hi = 0.,1.
        for j in range(len(left)):
            c,d = left[b]-left[j],slope[b]-slope[j]
            if d>0:
                lo = max(lo,-c/d)
            elif d<0:
                hi = min(hi,-c/d)
            elif c<0:
                hi = -1.
        if lo<=hi:
            yield b,lo,hi
