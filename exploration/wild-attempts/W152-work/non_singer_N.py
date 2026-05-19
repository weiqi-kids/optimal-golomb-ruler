"""Compare spectral gap on Sidon sets where Singer-admissible N is NOT in play.

We pick N where the maximal Sidon size is k > sqrt(N), and look at Sidon sets
near the maximum (Lindstrom regime, k close to sqrt(N) + 1) but smaller than
PDS-saturation.

For example: N = 20 (not q^2+q+1 for any prime power q). Maximum cyclic Sidon
size is some k(20), and we can compare.
"""

import math, random
import numpy as np
import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')
from weighted_spectral import random_sidon, build_W_phase, build_W_pos_sum, build_W_pos_prod, spectrum


def max_sidon_size_lb(n):
    """A lower bound on the max Sidon size in Z/n (Lindstrom: sqrt(n))."""
    return int(math.sqrt(n)) + 1


def find_sidons_at_size(n, k, count=20, max_attempts=10000):
    """Find distinct Sidon sets of size k in Z/n."""
    sidons = []
    seen = set()
    attempts = 0
    while len(sidons) < count and attempts < max_attempts:
        attempts += 1
        S = random_sidon(n, k)
        if S is None: continue
        canon_t = canonical_translate(S, n)
        if canon_t in seen: continue
        seen.add(canon_t)
        sidons.append(S)
    return sidons


def canonical_translate(S, n):
    """Canonical translate: pick translate with smallest tuple."""
    best = None
    for t in range(n):
        St = tuple(sorted((s - t) % n for s in S))
        if best is None or St < best:
            best = St
    return best


def canonical_form(S, n):
    """Full canonical form: orbit under affine (Z/n)* x Z/n."""
    best = None
    for t in range(n):
        St = [(s - t) % n for s in S]
        for m in range(1, n):
            if math.gcd(m, n) != 1: continue
            Sm = [(m*s) % n for s in St]
            # rebase
            offset = min(Sm)
            Sm_re = tuple(sorted((s - offset) % n for s in Sm))
            if best is None or Sm_re < best:
                best = Sm_re
    return best


def report(n, k, n_samples=15):
    print(f"\n--- N={n}, k={k}, sqrt(N)={math.sqrt(n):.2f} ---")
    sidons = find_sidons_at_size(n, k, count=n_samples)
    print(f"  Found {len(sidons)} distinct (mod translate) Sidon sets of size {k}")
    canons = {canonical_form(S, n) for S in sidons}
    print(f"  Distinct canonical forms (mod affine): {len(canons)}")

    for scheme_name, scheme in [('phase', build_W_phase), ('pos_sum', build_W_pos_sum), ('pos_prod', build_W_pos_prod)]:
        print(f"  scheme: {scheme_name}")
        gaps = []
        for S in sidons:
            A = scheme(S, n)
            w = spectrum(A)
            top = w[0]; sec = w[1] if len(w)>1 else 0
            gaps.append((tuple(sorted(S)), float(top), float(sec), float(top-sec)))
        gaps.sort(key=lambda x: x[3])
        for g in gaps[:3]:
            print(f"    smallest gap S={g[0]}, top={g[1]:.3f}, lambda_2={g[2]:.3f}, gap={g[3]:.4f}")
        for g in gaps[-3:]:
            print(f"    largest  gap S={g[0]}, top={g[1]:.3f}, lambda_2={g[2]:.3f}, gap={g[3]:.4f}")


if __name__ == "__main__":
    random.seed(2026)
    # N = 21 = q^2+q+1 for q=4 (not prime, but Singer exists if q prime power)
    # Singer for q=4 (which exists, GF(4) primitive)
    # But let's also test N's NOT of Singer form
    report(21, 5)   # max Sidon size; Singer q=4 yields k=5
    report(22, 5)   # NOT Singer admissible; max Sidon size?
    report(20, 4)   # below Lindstrom
    report(30, 5)
    report(31, 6)   # Singer N=q^2+q+1, q=5
    report(32, 5)   # NOT Singer-admissible
    report(57, 8)   # Singer q=7
    report(56, 7)   # below Singer
