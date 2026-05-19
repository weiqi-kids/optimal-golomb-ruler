"""Translation-symmetrize the phase spectrum:

Sigma_phase(S) := { sum over t of spectrum(W_phase(S+t)) } / N,
average of spectrum over translates.

This IS translation-invariant by construction.

If it factors through diffs, then it's W146-R closed.
Empirically check: does Sigma_phase distinguish Singer from non-Singer at PDS?
At a regime where multiple equivalence classes exist?
"""

import math, random
import numpy as np
import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')
from weighted_spectral import build_W_phase, spectrum, random_sidon
from singer import singer_set
from non_singer_N import canonical_translate, canonical_form


def avg_spectrum_phase(S, n):
    """Average sorted spectrum over translates of S."""
    k = len(S)
    avg_spec = np.zeros(k)
    for t in range(n):
        St = [(s + t) % n for s in S]
        A = build_W_phase(St, n)
        w = sorted(spectrum(A).tolist(), reverse=True)
        avg_spec += np.array(w)
    return avg_spec / n


def max_top_eigenvalue(S, n):
    """Max over translates of top eigenvalue."""
    best = -np.inf
    for t in range(n):
        St = [(s + t) % n for s in S]
        A = build_W_phase(St, n)
        w = spectrum(A)
        best = max(best, float(w[0]))
    return best


def min_top_eigenvalue(S, n):
    """Min over translates of top eigenvalue."""
    worst = np.inf
    for t in range(n):
        St = [(s + t) % n for s in S]
        A = build_W_phase(St, n)
        w = spectrum(A)
        worst = min(worst, float(w[0]))
    return worst


if __name__ == "__main__":
    random.seed(11)
    # at N=22, k=5, we have multiple non-equivalent Sidon classes
    for n, k in [(22, 5), (20, 4), (30, 5), (32, 5), (56, 7), (43, 6), (35, 5)]:
        print(f"\n--- N={n}, k={k}, sqrt(N)={math.sqrt(n):.3f} ---")
        sidons = []
        seen = set()
        for _ in range(200):
            S = random_sidon(n, k)
            if S is None: continue
            ct = canonical_translate(S, n)
            if ct in seen: continue
            seen.add(ct)
            sidons.append(S)
            if len(sidons) >= 25: break
        # canonical-affine groupings
        canon_groups = {}
        for S in sidons:
            cf = canonical_form(S, n)
            canon_groups.setdefault(cf, []).append(S)
        print(f"  Found {len(sidons)} distinct Sidon (up to translate); {len(canon_groups)} affine classes")

        # compute averaged spectrum top eigenvalue (translation-invariant invariant)
        invariants = []
        for cf, group in canon_groups.items():
            S = group[0]
            avg_spec = avg_spectrum_phase(S, n)
            mx = max_top_eigenvalue(S, n)
            mn = min_top_eigenvalue(S, n)
            invariants.append((cf, avg_spec[0], mx, mn))
        # check that translation-symmetrized invariant is constant on translation classes
        # (which it is by definition); check if it varies across affine classes
        invariants.sort(key=lambda x: x[1])
        for inv in invariants[:5]:
            print(f"  class {inv[0]}: avg_top={inv[1]:.4f}, max_top={inv[2]:.4f}, min_top={inv[3]:.4f}")
        if len(invariants) > 5:
            print(f"  ...")
            for inv in invariants[-3:]:
                print(f"  class {inv[0]}: avg_top={inv[1]:.4f}, max_top={inv[2]:.4f}, min_top={inv[3]:.4f}")
