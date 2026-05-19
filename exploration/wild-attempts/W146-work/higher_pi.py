"""Level-m PDS defect: 
   Pi_m(S, N) = H_m^{int}(S) - H_m^{mod N}(S).

For integer Sidon, H_m^{int} = (m+1 - 1/k^m) log k (formula).
So Pi_m(S, N) = (m+1 - 1/k^m) log k - H_m^{mod N}(S).

For Singer of size q+1 in Z/(q^2+q+1):
   H_m^{mod N}(Singer) = same formula (no collisions) = (m+1 - 1/k^m) log k.
   So Pi_m(Singer) = 0.

For non-PDS Sidon:
   H_m^{mod N}(non-PDS) < H_m^{int} (mod N has collisions, lower entropy)
   So Pi_m(non-PDS) > 0.

Can Pi_m provide bound? Specifically, if |S| > sqrt(N) + 1, what's Pi_m?
"""
import math
from collections import Counter
import itertools
from singer2 import singer_set
from entropy3 import path_entropy_int, path_entropy_mod, random_integer_sidon
import random

def Pi(S, m, N):
    Hi, _ = path_entropy_int(S, m)
    Hm, _ = path_entropy_mod(S, m, N)
    return Hi - Hm

# Probe: for FIXED N = q^2+q+1, what are the possible Pi(S, m, N) for
# Sidon S in [0, N-1] of size k = q+1?
# Specifically: what's the MINIMUM positive Pi?

random.seed(404)
for q in [5, 7]:
    N = q*q+q+1
    k = q+1
    print(f"\n=== q={q}, N={N}, k={k} ===")
    pis_m1 = []
    pis_m2 = []
    pis_m3 = []
    for trial in range(50):
        S = random_integer_sidon(N, k)
        if S is None: continue
        pis_m1.append(Pi(S, 1, N))
        pis_m2.append(Pi(S, 2, N))
        pis_m3.append(Pi(S, 3, N))
    print(f"  Pi_1 range: {min(pis_m1):.5f} .. {max(pis_m1):.5f} ({len(pis_m1)} trials)")
    print(f"  Pi_2 range: {min(pis_m2):.5f} .. {max(pis_m2):.5f}")
    print(f"  Pi_3 range: {min(pis_m3):.5f} .. {max(pis_m3):.5f}")
    # Histogram (clustered to 4 decimal places)
    from collections import Counter as C
    h1 = C(round(p, 4) for p in pis_m1)
    print(f"  Pi_1 histogram: {dict(h1)}")
    # Is there a non-PDS with Pi_1 = 0? (would require collision-free mod N differences)
    # By pigeonhole, k(k-1) = N-1 exactly fills nonzero residues, so any non-PDS must
    # have collisions, i.e., Pi_1 > 0.
