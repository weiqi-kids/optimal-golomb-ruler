"""
Hypothesis: For ANY integer Sidon set S of size k, the multiset
of difference vectors from paths of length m+1 in S is identical
(up to identifying via the canonical structure: each diff-vector
counted by # paths that realize it).

We compare the SORTED multiplicity-histograms.
"""
import itertools, random
from collections import Counter
from singer2 import singer_set
from entropy3 import random_integer_sidon, path_entropy_int

random.seed(0)

def mult_signature(S, m):
    cnt = Counter()
    for path in itertools.product(S, repeat=m+1):
        d = tuple(path[j+1] - path[j] for j in range(m))
        cnt[d] += 1
    # signature: sorted list of multiplicity values
    return tuple(sorted(cnt.values()))

# For multiple Sidon sets of same size k, compute signatures
for q in [3, 5]:
    N = q*q+q+1
    k = q+1
    print(f"\n=== k={k} (q={q}, N={N}) ===")
    # Singer
    S_singer = singer_set(q)
    for m in (1, 2, 3):
        sig = mult_signature(S_singer, m)
        print(f"  Singer m={m}: sig has {len(sig)} entries, histogram={dict(Counter(sig))}")
    # Several random integer Sidons
    for trial in range(3):
        S_r = random_integer_sidon(N, k)
        if S_r is None: continue
        for m in (1, 2, 3):
            sig = mult_signature(S_r, m)
            print(f"  RandSidon trial {trial} S={S_r} m={m}: histogram={dict(Counter(sig))}")
