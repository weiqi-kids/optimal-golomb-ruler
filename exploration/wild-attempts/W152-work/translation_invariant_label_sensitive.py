"""Construct translation-invariant label-sensitive weighted graphs.

Idea: take the "based-difference graph" structure where A[i,j] depends only
on differences (translation-invariant), but we orbit-average over basepoints
or normalize somehow to introduce label sensitivity.

Three attempts:

1. AVERAGE over orbit of basepoints, of phase-weight on Cayley graph
   on Z/N restricted to S - S diff support.
   This is just sum_a A_a where A_a is conjugate of A by translation.
   By Cayley graph structure, this is the SAME spectrum.

2. Higher-order based difference graph: vertex set = ordered pairs (s_i, s_j),
   weight = phi(s_k - s_i, s_l - s_j). Look at SPECTRUM of this larger op.

3. SCHRÖDINGER-style: A[i,j] = phi(s_i - s_j) * cos(2*pi*(s_i + s_j)/N).
   The cos(s_i+s_j)/N is translation-invariant up to phase? No - shifts by t
   send cos(2*pi*(s_i+s_j+2t)/N), different.

4. Triple-product: A[i,j,k] = phi(s_i+s_j+s_k) - this is translation-shifted
   by 3t. So sum over k gives sum over k of cos(2*pi*(s_i+s_j+s_k+3t)/N),
   shift-dep. Not invariant.

Actually the deep observation: any LINEAR-in-positions weight is at best
translation-equivariant (phase rotated). Spectrum of Hermitian matrix is
invariant under unitary conjugation, so if A_t = D_t A D_t^* where D_t is
diagonal unitary, spectrum invariant.

Check: phase-weight A[i,j] = exp(2 pi i s_i s_j / N). Under S -> S+t:
A_new[i,j] = exp(2 pi i (s_i+t)(s_j+t) / N)
           = exp(2 pi i (s_i s_j + t(s_i+s_j) + t^2)/N)
           = exp(2 pi i s_i s_j / N) * exp(2 pi i t(s_i+s_j) / N) * c
           = A[i,j] * D[i] * D[j] * c
where D[i] = exp(2 pi i t s_i / N) and c is a global phase.

So A_new = D A D, NOT D A D^* (since D^* would be exp(-2 pi i t s_i / N)).
So this is NOT conjugation, NOT preserving spectrum.

BUT: if we look at A_new = D A D^T = D A D (since D diagonal),
the eigenvalues of D A D are NOT eigenvalues of A in general.

However, if we replace s_i s_j by (s_i - s_j)^2 / 2 - (s_i^2 + s_j^2)/2 + s_i s_j ...
this is identity. The s_i^2/2 + s_j^2/2 transforms as a "potential", and quadratic
phase weights are essentially heat kernels on integers.

Alternative: A[i,j] = exp(2 pi i (s_i - s_j) / N) but this is just based-diff
real part, Sidon-blind.

Let me try one concrete proposal: A[i,j] = (s_i - s_j)^2 mod N. This is symmetric,
translation-invariant (differences only). Sidon condition makes the multiset of
{(s_i - s_j)^2 mod N : i != j} unique, so depends on diff multiset. Sidon-blind
by Theorem W146-R's spirit.

Conclusion of this exercise: there is NO label-sensitive (depending on positions
beyond differences) AND translation-invariant adjacency matrix on S.

This is essentially the W142 (L') theorem applied to graphs: any weight w on edges
that's translation-invariant in S must factor through differences, hence be Sidon-blind.

So Target 2 (weighted spectral gap on based-difference graph) is CLOSED by this
abstract argument: the only translation-invariant weights factor through diffs.
"""

# Numerical verification of the conjugation structure
import math
import numpy as np
import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')
from weighted_spectral import build_W_phase, spectrum


def show_phase_under_translation(S, n, t):
    A = build_W_phase(S, n)
    St = [(s + t) % n for s in S]
    A_t = build_W_phase(St, n)
    k = len(S)
    # try to find D such that A_t = D A D
    # D[i] = ?? from A_t[i,j] = A[i,j] * D[i] * D[j]
    D_inferred = np.zeros(k, dtype=complex)
    for i in range(k):
        # use A_t[i, j] / A[i, j] = D[i] * D[j] for some fixed j (say j=0 if k>1, but A[i,i]=0)
        # use j=i: A_t[i,i] = 0 = A[i,i] D[i]^2. Useless.
        # use any j != i:
        j = (i + 1) % k
        if i == j: j = (i + 2) % k
        if abs(A[i, j]) > 1e-9:
            ratio = A_t[i, j] / A[i, j]
            # need to find consistent D
            D_inferred[i] = ratio  # placeholder; not exact
    # Check spectra
    spec_orig = spectrum(A)
    spec_new = spectrum(A_t)
    return spec_orig, spec_new


if __name__ == "__main__":
    S = [0, 1, 3, 9]
    n = 13
    for t in range(5):
        spec_orig, spec_new = show_phase_under_translation(S, n, t)
        match = np.allclose(sorted(spec_orig), sorted(spec_new), atol=1e-6)
        print(f"t={t}: spec match = {match}")
        if not match:
            print(f"  orig: {sorted(spec_orig)}")
            print(f"  new:  {sorted(spec_new)}")
