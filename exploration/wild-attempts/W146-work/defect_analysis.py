"""
Critical question: for integer Sidon S in [1, N] with |S|=k, define
   G_m(S) = H_m^{int}(S) - H_m^{mod N}(S)
This measures the "wraparound collision deficit" of S relative to Z/NZ.

For PDS (Singer): G_m = 0 (mod-N differences are all distinct).
For non-PDS: G_m > 0 (some integer diffs collide mod N).

Claim: G_m(S) > 0 unless S is a perfect difference set mod some N',
which only happens for Singer-type N.

But: this requires the SPECIFIC N. If we want a translation-invariant
invariant of integer-Sidon, we need to choose N intrinsically.

ATTEMPT: For an integer Sidon S, define
   G_m^{*}(S) = sup_{N >= diam(S)+1} [H_m^{int}(S) - H_m^{mod N}(S)] / log N

This is intrinsic; Singer attains G_m^* = 0 at N = q^2+q+1 EXACTLY.
For non-PDS-supporting Sidons, G_m^* > 0 for ALL N. 

But: random integer Sidons of size > sqrt N can NOT be PDS (impossible:
would force k(k-1) <= N-1, i.e., k <= sqrt N + O(1)).

Conjecture: |S| > sqrt(N) + O(1) ==> G_m^*(S) bounded below by something
positive, leading to |S| bound.

PROBLEM: G_m^* is sup over N -> infinity, so it always tends to 0 trivially.
Need refined normalization.
"""
import math
from singer2 import singer_set
from entropy3 import path_entropy_int, path_entropy_mod, random_integer_sidon
import random

def G_m(S, m, N):
    Hi, _ = path_entropy_int(S, m)
    Hm, _ = path_entropy_mod(S, m, N)
    return Hi - Hm

random.seed(2025)
for q in [5, 7]:
    N = q*q+q+1
    k = q+1
    print(f"\n=== q={q}, k={k}, N={N} ===")
    S_s = singer_set(q)
    for m in (1, 2, 3):
        g = G_m(S_s, m, N)
        print(f"  Singer m={m}: G_m = {g:.5f}")
    print("  Random integer Sidons:")
    for trial in range(5):
        S = random_integer_sidon(N, k)
        if S is None: continue
        gs = [G_m(S, m, N) for m in (1,2,3)]
        print(f"   trial {trial} S={S}: G_1={gs[0]:.5f}, G_2={gs[1]:.5f}, G_3={gs[2]:.5f}")
