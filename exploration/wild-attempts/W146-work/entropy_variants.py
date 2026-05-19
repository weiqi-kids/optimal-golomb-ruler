"""
Test multiple definitions of path-tower entropy to find one that
SEPARATES Singer from generic Sidon.

Variants tested:
(A) Standard H_m(S) = entropy of step-diff vec over all paths.
    Already shown: depends only on k, m. USELESS.
(B) Distinct-vertex paths H_m^{dist}(S) = entropy of step-diffs over
    injective paths (i_0,...,i_m all distinct).
(C) Diff-tile entropy: entropy of TILE locations, i.e. positions
    of the unique path that realizes each non-zero step-diff vector.
(D) Mod-N entropy when N is fixed: entropy over Z/NZ (N from the
    ambient).
(E) Skew/asymmetry: ratio H_m(S)/H_m^{dist}(S).
(F) Conditional entropy H_m^{dist}(d_m | d_1, ..., d_{m-1}).
(G) Truncated path: distinct INDEX paths but with steps weighted by
    1[d_j != 0] (effective steps).
"""
import itertools, math
from collections import Counter
from singer2 import singer_set
from entropy3 import random_integer_sidon
import random

random.seed(42)

def shannon(c):
    t = sum(c.values()); H = 0.0
    for v in c.values():
        p = v/t
        if p > 0: H -= p*math.log(p)
    return H

def H_dist(S, m):
    """Distinct-vertex paths."""
    counter = Counter()
    for path in itertools.permutations(S, m+1):
        d = tuple(path[j+1] - path[j] for j in range(m))
        counter[d] += 1
    return shannon(counter), counter

def H_modN(S, m, N):
    counter = Counter()
    for path in itertools.product(S, repeat=m+1):
        d = tuple((path[j+1] - path[j]) % N for j in range(m))
        counter[d] += 1
    return shannon(counter), counter

def H_dist_modN(S, m, N):
    counter = Counter()
    for path in itertools.permutations(S, m+1):
        d = tuple((path[j+1] - path[j]) % N for j in range(m))
        counter[d] += 1
    return shannon(counter), counter

def H_conditional(S, m, N=None):
    """H(d_m | d_1, ..., d_{m-1}) using distinct-vertex paths."""
    # joint dist of (d_1, ..., d_m); marginal of (d_1, ..., d_{m-1})
    joint = Counter()
    marginal = Counter()
    for path in itertools.permutations(S, m+1):
        d_full = tuple(path[j+1] - path[j] for j in range(m))
        d_mar = d_full[:-1]
        joint[d_full] += 1
        marginal[d_mar] += 1
    # conditional entropy = H(joint) - H(marginal)
    return shannon(joint) - shannon(marginal)

def report(S, label, N, m=3):
    print(f"\n--- {label}: |S|={len(S)} ---")
    print(f"  S = {S}")
    Hd, cd = H_dist(S, m)
    print(f"  m={m}  H_dist (perm paths)       = {Hd:.5f} | |supp|={len(cd)}")
    Hm, cm = H_modN(S, m, N)
    print(f"  m={m}  H_modN (mod {N})          = {Hm:.5f} | |supp|={len(cm)}")
    Hdm, cdm = H_dist_modN(S, m, N)
    print(f"  m={m}  H_dist_modN (perm, mod {N})= {Hdm:.5f} | |supp|={len(cdm)}")
    Hc = H_conditional(S, m, N=N)
    print(f"  m={m}  H_conditional (perm)      = {Hc:.5f}")
    # multiplicity signature for distinct paths
    sig = tuple(sorted(cd.values()))
    sig_hist = dict(Counter(sig))
    print(f"  m={m}  dist-mult-histogram       = {sig_hist}")
    # for mod
    sig_m = tuple(sorted(cm.values()))
    sig_hist_m = dict(Counter(sig_m))
    print(f"  m={m}  modN-mult-histogram        = {sig_hist_m}")

# Compare Singer vs RandInt-Sidon at q=5,7
for q in [5, 7]:
    N = q*q+q+1
    k = q+1
    print(f"\n========== q={q}, N={N}, k={k} ==========")
    S = singer_set(q)
    report(S, f"Singer q={q}", N, m=3)
    for trial in range(4):
        Sr = random_integer_sidon(N, k)
        if Sr is None: continue
        report(Sr, f"RandIntSidon trial {trial}", N, m=3)
