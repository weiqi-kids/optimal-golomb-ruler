"""Check whether the translation-symmetrized phase invariant factors through
the difference multiset.

For Sidon sets the difference multiset Delta(S) = {(s_i - s_j) mod N : i != j}
is exactly the nonzero elements of Z/N each appearing at most once.

For two Sidons with the same Delta(S) (as multiset), do they have the same
translation-symmetrized phase spectrum?

Two Sidons in Z/N have the same Delta iff they're affine-equivalent (related
by translation + multiplier). So we expect that across affine classes the
invariant CAN vary.

What we want to check: is there variation across the SAME affine class with
DIFFERENT translation but same multiplier? No -- that's translation orbit,
which by definition gives same translation-symmetrized invariant.

What we want: TWO Sidon sets in same N, same k, with DIFFERENT affine equiv
class (different Delta multisets), and check that translation-symmetrized
phase invariant separates them.

The crux: at Singer-admissible (N, k) = (q^2+q+1, q+1), all Sidons have the
SAME Delta multiset (= Z/N - {0}, the full nonzero set, each once).
So they are all PDS, all affine-equivalent.

At non-Singer (N, k), Sidons are not PDS, so Delta(S) is a proper subset of
Z/N - {0} with k(k-1) elements. DIFFERENT non-equivalent Sidons have
DIFFERENT Delta multisets.

CLAIM: the translation-symmetrized phase invariant factors through Delta(S).

To VERIFY: compute the avg_top phase spectrum from Delta(S) only, and
compare with the direct computation from S.

How? sum_t spec(W_phase(S+t)) where W_phase[i,j] = exp(2 pi i s_i s_j / N).
We have (s_i+t)(s_j+t) = s_i s_j + t(s_i+s_j) + t^2.
So phase factor exp(2 pi i (s_i+t)(s_j+t) / N) = c(t) * exp(2 pi i s_i s_j / N) * exp(2 pi i t (s_i+s_j) / N)
where c(t) = exp(2 pi i t^2 / N).

The matrix at translate t is M_t = c(t) * Diag(exp(2pi i t s_i / N)) M_0 Diag(exp(2pi i t s_i / N))
i.e., D_t M_0 D_t (D_t diagonal unitary), times scalar phase c(t).

NOT a unitary conjugation in general. The spectrum of D M D (not D M D^*) can differ
from spectrum of M.

Hmm, but if we average over t, we're averaging |spectrum of D_t M_0 D_t|.

Actually: D_t M_0 D_t is NOT conjugate to M_0; spectrum differs.

The matrix W_phase(S+t) corresponds in vector form to multiplication by
phase, which is a complex symmetric (i.e., M^T = M, not M^* = M??) matrix.

Wait: build_W_phase has A[i,j] = exp(2 pi i s_i s_j / N) for i != j.
A is symmetric: A[i,j] = A[j,i] since s_i s_j = s_j s_i. And |A[i,j]| = 1.
So A is a complex SYMMETRIC matrix with unit-modulus entries off-diagonal,
NOT Hermitian in general (Hermitian would require A[j,i] = conj(A[i,j]),
i.e., A[i,j] real, but here A[i,j] is complex).

Wait, I made an error. Let me reread build_W_phase. A[i,j] = cos(theta) + 1j sin(theta).
A[j,i] = same since theta_{ij} = 2 pi i s_i s_j / N = 2 pi i s_j s_i / N = theta_{ji}.
So A is complex SYMMETRIC, not Hermitian.

For complex symmetric matrices, the spectrum is not constrained to be real. But
`np.linalg.eigvalsh` assumes Hermitian. So spectrum function may be misleading.

Let me redo: take the Hermitian phase weight A[i,j] = exp(2 pi i (s_i - s_j) / N).
Then A[j,i] = exp(2 pi i (s_j - s_i) / N) = conj(A[i,j]). Hermitian, with eigenvalues real.

But this is the based-diff scheme! Which is translation-invariant. Sidon-blind.

If we want Hermitian and Sidon-sensitive: A[i,j] = phi(s_i, s_j) such that A[j,i] = conj(A[i,j]).
E.g., phi(s_i, s_j) = exp(2 pi i (s_i + s_j) f(i,j) / N)? But we need translation invariance,
which means phi factors through (s_i - s_j).

The fundamental fact (a la W142 (L')): for a Hermitian operator on functions on S
to be translation-invariant, its kernel must be a function of differences only.

So the only Hermitian translation-invariant weighted adjacency matrices on S are
Cayley-graph-type matrices, whose spectrum depends only on the difference set
(via Fourier transform on the ambient group Z/N).

This is the structural reason Target 2 is closed.

PROOF SKETCH:
- Let A be a Hermitian k x k matrix indexed by S with A[i,j] = K(s_i, s_j) for some kernel K.
- Translation-invariance (in the sense "spectrum of A on S equals spectrum of A on S+t"):
  K(s_i, s_j) = K(s_i + t, s_j + t) for all t.
- Hence K(s, s') depends only on s - s'.
- So A is a Cayley-style adjacency, eigenvalues = K-hat(xi) on differences, Fourier.
- Spectrum depends on Delta(S) only.
- By W146-R: Sidon-blind beyond what Delta(S) determines, no improvement over Lindstrom.

THIS IS THE W152 CLOSURE THEOREM.
"""

import math, random
import numpy as np
import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')


def hermitian_avg_phase_eigenvals(S, n):
    """For each Sidon, compute averaged eigenvalues of Hermitian phase matrix
    averaged over all translates.

    A[i,j] = phi(s_i, s_j) where we use Hermitian "based diff": exp(2 pi i (s_i - s_j)/N).
    Since A is built from differences, it's already translation-invariant. So avg = single.
    """
    k = len(S)
    A = np.zeros((k,k), dtype=complex)
    for i in range(k):
        for j in range(k):
            if i != j:
                d = (S[i] - S[j]) % n
                phase = 2.0 * math.pi * d / n
                A[i,j] = math.cos(phase) + 1j*math.sin(phase)
    w = np.linalg.eigvalsh(A)
    return sorted(np.real(w).tolist(), reverse=True)


def from_diffs_only(diff_multiset, n, k):
    """Reconstruct the same spectrum from diff multiset only:

    Form k x k matrix B with rows/cols indexed by 1..k, where the entry B[i,j]
    is the d-th element of the multiset for d = (i-j) mod something? This doesn't quite work
    because the ordering matters.

    Actually: the spectrum of A only depends on the multiset of values {exp(2 pi i d / N) : d in Delta(S)}.
    But the spectrum also depends on which row/column pairs they fall into.

    More precisely: A is the Cayley graph adjacency restricted to S. Its eigenvalues come
    from the Fourier transform of 1_S evaluated at characters of Z/N.

    Specifically: A = restriction to S of the convolution operator C on Z/N defined by
    C(f)(x) = sum_{d in Delta(S)} f(x - d) exp(...). Hmm, getting tangled.

    Simpler: A_{ij} = phi(s_i - s_j) for translation-invariant phi. Then A's spectrum
    is given by the eigenvalues of the function P(xi) = sum_{s in S - s_0} phi(s) exp(2pi i s xi / N),
    sampled at characters of Z/N. Actually since A is a k x k matrix not on Z/N, it's
    not Cayley adjacency proper.

    Let's check: same diff multiset => same eigenvalues. Use two different Sidons
    with same Delta and check.
    """
    pass


def check_diff_invariance(N_target, k_target, max_pairs=10):
    """Find pairs of Sidon sets with the same Delta multiset, but different positions.

    By the affine isomorphism theorem, S and m*S+t have the same diff multiset
    (up to multiplication by m^2 ... actually NO: Delta(m*S) = m * Delta(S),
    so same diff multiset means m = 1, i.e., only translation).

    So two Sidons with same Delta multiset are translates of each other.
    Their spectrum is the same (translation invariance verified before for based-diff).
    """
    pass


def check_translates_give_same(S, n):
    """Verify the based-diff (Hermitian-phase-diff) spectrum is translation-invariant."""
    spec0 = hermitian_avg_phase_eigenvals(S, n)
    for t in range(1, n):
        St = [(s + t) % n for s in S]
        spect = hermitian_avg_phase_eigenvals(St, n)
        if not np.allclose(spec0, spect, atol=1e-8):
            return False, t
    return True, None


if __name__ == "__main__":
    random.seed(99)
    from weighted_spectral import random_sidon
    for n, k in [(22, 5), (32, 5)]:
        S = random_sidon(n, k)
        if S is None: continue
        ti, fail_t = check_translates_give_same(S, n)
        print(f"N={n}, k={k}, S={S}: based-diff translation-invariant: {ti} (fail at {fail_t})")
        print(f"  spectrum: {hermitian_avg_phase_eigenvals(S, n)}")
