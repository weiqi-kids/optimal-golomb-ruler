"""Check: is every Sidon set of size q+1 in Z/(q^2+q+1) automatically a PDS?

A perfect difference set (PDS) of size k in Z/N has every nonzero residue appearing
exactly lambda times among differences. For k(k-1) = N-1, lambda=1 — these are
"planar PDS" and correspond to projective planes of order q.

Sidon means lambda <= 1. Since k(k-1) = (q+1)*q = q^2+q = N-1 exactly, the only way
to be Sidon at this size is to have every nonzero residue appearing exactly once,
i.e., be a PDS.

So Sidon of size q+1 in Z/(q^2+q+1) <=> PDS in Z/(q^2+q+1).

ALL PDS in Z/(q^2+q+1) (q prime power) are equivalent to Singer up to multiplier
and translation — this is the Singer Multiplier Theorem (Hall 1947, Bruck-Ryser).

So the W152 experiment is conflating: the "random Sidon" sets I generated are
actually all just translates+multiplier-shifts of Singer!
"""

import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')
import math, random
from collections import Counter
from singer import singer_set
from weighted_spectral import random_sidon


def is_pds(S, n):
    """Check if S is a PDS in Z/n with lambda=1."""
    diffs = Counter()
    for a in S:
        for b in S:
            if a != b:
                diffs[(a-b) % n] += 1
    # every nonzero element should appear exactly once
    expected = (len(S)*(len(S)-1)) / (n-1)
    return all(diffs[d] == expected for d in range(1, n)), expected


def normalized_form(S, n):
    """Normalize S: smallest translate, then smallest multiplier orbit."""
    # All translates
    best = None
    for t in range(n):
        St = tuple(sorted((s - t) % n for s in S))
        for m in range(1, n):
            if math.gcd(m, n) != 1: continue
            Sm = tuple(sorted((m*s) % n for s in St))
            # canonicalize: rotate so 0 appears
            if 0 in Sm:
                # translate so smallest is 0
                # but Sm is already sorted; need cyclic minimum
                # Actually canonical: pick translate making it start with 0
                pass
            # rebase
            offset = Sm[0]
            Sm_rebased = tuple(sorted((s - offset) % n for s in Sm))
            if best is None or Sm_rebased < best:
                best = Sm_rebased
    return best


if __name__ == "__main__":
    for q in [3, 5, 7]:
        n = q*q + q + 1
        k = q + 1
        print(f"\n=== q={q}, N={n}, k={k} ===")
        S_singer = singer_set(q)
        ok, expected = is_pds(S_singer, n)
        print(f"Singer PDS check: {ok} (expected lambda={expected})")
        canon_singer = normalized_form(S_singer, n)
        print(f"Canonical form of Singer: {canon_singer}")

        random.seed(42)
        # generate "random" Sidons; check if they're all PDS-equivalent to Singer
        random_sidons = []
        for _ in range(20):
            S = random_sidon(n, k)
            if S is None: continue
            if tuple(S) == tuple(S_singer): continue
            random_sidons.append(S)

        canon_set = {canon_singer}
        for S in random_sidons[:5]:
            ok, _ = is_pds(S, n)
            canon = normalized_form(S, n)
            print(f"  S={S}, PDS={ok}, canon={canon}, same as Singer? {canon == canon_singer}")
            canon_set.add(canon)
        print(f"  Distinct canonical forms among Singer + {len(random_sidons)} 'random': {len(canon_set)}")
