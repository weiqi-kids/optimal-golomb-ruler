"""Check the invariance properties of the various weighting schemes.

A translation-invariant invariant should give the SAME spectrum on S and S+t.
A multiplier-invariant invariant should give the same on S and m*S.

Check both for our schemes.
"""

import math, random
import numpy as np
import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')
from weighted_spectral import (build_W_phase, build_W_pos_sum, build_W_pos_prod,
                                build_W_based_diff, spectrum, random_sidon)


def is_translation_invariant(build, S, n, q=None):
    """Test if spectrum is invariant under S -> S+t for various t."""
    if q is not None:
        A = build(S, n, q)
    else:
        A = build(S, n)
    spec_orig = sorted(spectrum(A).tolist())
    for t in range(1, n):
        St = sorted((s + t) % n for s in S)
        if q is not None:
            At = build(St, n, q)
        else:
            At = build(St, n)
        spec_t = sorted(spectrum(At).tolist())
        if not np.allclose(spec_orig, spec_t, atol=1e-6):
            return False, t
    return True, None


def is_multiplier_invariant(build, S, n, q=None):
    """Test if spectrum is invariant under S -> m*S for m coprime to n."""
    if q is not None:
        A = build(S, n, q)
    else:
        A = build(S, n)
    spec_orig = sorted(spectrum(A).tolist())
    for m in range(2, n):
        if math.gcd(m, n) != 1: continue
        Sm = sorted((m*s) % n for s in S)
        if q is not None:
            Am = build(Sm, n, q)
        else:
            Am = build(Sm, n)
        spec_m = sorted(spectrum(Am).tolist())
        if not np.allclose(spec_orig, spec_m, atol=1e-6):
            return False, m
    return True, None


if __name__ == "__main__":
    random.seed(7)
    schemes = [
        ('phase', build_W_phase, None),
        ('pos_sum', build_W_pos_sum, None),
        ('pos_prod', build_W_pos_prod, None),
        ('based_diff', build_W_based_diff, None),
    ]
    for n, k in [(13,4), (31,6), (57,8)]:
        print(f"\n=== N={n}, k={k} ===")
        # find one Sidon
        S = random_sidon(n, k)
        if S is None:
            print("  Couldn't find Sidon")
            continue
        print(f"  S = {S}")
        for name, build, q in schemes:
            ti, tf = is_translation_invariant(build, S, n, q)
            mi, mf = is_multiplier_invariant(build, S, n, q)
            print(f"  scheme {name}:  translation-invariant: {ti} (fail at t={tf}); "
                  f"multiplier-invariant: {mi} (fail at m={mf})")
