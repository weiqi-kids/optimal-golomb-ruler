"""For Sidon S of size k in [0, N-1] that's NOT a PDS mod N:
how does its mod-N differences distribute?"""
from collections import Counter
import itertools
from singer2 import singer_set
from entropy3 import random_integer_sidon
import random

def mod_diff_signature(S, N):
    c = Counter()
    for a, b in itertools.permutations(S, 2):
        c[(a-b) % N] += 1
    return tuple(sorted(c.values()))

random.seed(99)
for q in [5,7]:
    N = q*q+q+1
    k = q+1
    print(f"\n=== q={q}, N={N}, k={k} ===")
    S_s = singer_set(q)
    sig = mod_diff_signature(S_s, N)
    print(f"  Singer: signature histogram = {dict(Counter(sig))}")
    sigs = []
    for trial in range(20):
        S = random_integer_sidon(N, k)
        if S is None: continue
        sig = mod_diff_signature(S, N)
        sigs.append(sig)
    from collections import Counter as C
    sig_counter = C(sigs)
    for sig, cnt in sig_counter.items():
        h = dict(C(sig))
        print(f"  RandIntSidon (×{cnt}): signature histogram = {h}")
