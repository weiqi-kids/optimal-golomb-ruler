"""Why do random Sidons also have rigidity index 3? Investigate."""

import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')
import math, random
from singer import singer_set
from weighted_spectral import random_sidon
from frobenius_translation import all_galois_powers_count


if __name__ == "__main__":
    random.seed(2024)
    q = 5
    n = q*q + q + 1
    k = q + 1
    S_singer = singer_set(q)
    print(f"Singer = {S_singer}")
    mults_singer = all_galois_powers_count(S_singer, n)
    print(f"All multipliers giving max(over translates) |Q_m(S-t)| = {k}:")
    for m in sorted(mults_singer):
        if mults_singer[m] == k:
            print(f"  m={m} -> {mults_singer[m]}")

    # check one random
    for _ in range(5):
        S = random_sidon(n, k)
        if S is None: continue
        if tuple(S) == tuple(S_singer): continue
        mults = all_galois_powers_count(S, n)
        print(f"\nRandom S = {S}")
        full = [m for m,v in mults.items() if v == k]
        print(f"  Full-Galois multipliers: {full}")
        # show actual structure
        for m in full:
            from frobenius_translation import Q_q_over_translates
            b, t = Q_q_over_translates(S, n, m)
            St = [(s - t) % n for s in S]
            print(f"  m={m}, t={t}, S-t = {sorted(St)}")
