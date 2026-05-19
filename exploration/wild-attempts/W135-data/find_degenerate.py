"""
W135 - Find degenerate σ (rank < max).
For k=6, m=15: explore which σ have nullspace dim > 0.

For Sidon Bloom witness, σ corresponds to mapping edges of B = (0,1,4,10,12,17) to edges of B' = (0,1,8,11,13,17)
such that t_j - t_i = corresponding edge difference value.

Let me compute σ explicitly for the Bloom pair.
"""
import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W135-data')
from hom_ideal import edges, edge_idx, L_sigma_matrix, analyze_sigma, identity_sigma, reflection_sigma
from sympy import Matrix

def bloom_sigma(S, T, k):
    """
    Given two Sidon sets S, T sharing differences, compute σ:
    For each edge α=(i,j) of T, find edge β=(i',j') of S with d_S(β) = d_T(α). Set σ[α] = β.
    """
    E = edges(k)
    eidx = edge_idx(k)
    # Compute differences of S as a dict: diff -> edge
    diff_to_edge_S = {}
    for (i, j) in E:
        d = S[j] - S[i]
        diff_to_edge_S[d] = (i, j)
    sigma = []
    for (i, j) in E:
        d = T[j] - T[i]
        beta = diff_to_edge_S[d]
        sigma.append(eidx[beta])
    return sigma

def expected_full_rank(k):
    """Edges count C(k,2) = m. Variables count = 2(k-1). Full rank = min(m, 2k-2)."""
    m = k*(k-1)//2
    return min(m, 2*(k-1))

# Test Bloom hexad
B = (0, 1, 4, 10, 12, 17)
Bp = (0, 1, 8, 11, 13, 17)
k = 6
sigma_B = bloom_sigma(B, Bp, k)
print(f"Bloom σ (B -> B'): {sigma_B}")
rank, ns = analyze_sigma(sigma_B, k, verbose=False)
print(f"  rank {rank}, nullspace dim {ns}")
print(f"  Max possible rank: {expected_full_rank(k)} (= min(C(6,2), 2*5) = min(15, 10) = 10)")

# Also: try the other Bloom pair representatives
B2 = (0, 4, 6, 9, 16, 17)  # reflection?
sigma_B_B2 = bloom_sigma(B, B2, k)
print(f"σ (B -> {B2}): {sigma_B_B2}")
print(f"  rank, ns:", analyze_sigma(sigma_B_B2, k, verbose=False))

# Random search: find all σ in S_15 with nullspace dim > 0 -- not feasible (15! = 1.3e12).
# But: σ must map edges so that there's a CONSISTENT labeling.
# Equivalent: σ defines a labeling of K_k edges that is METRIC (3-point compatible).

# A labeling λ : edges(K_k) -> reals is "metric" iff for every cycle, the sum of signed
# differences is 0. Equivalently: λ comes from a vertex labeling, i.e., there exist t_0, ..., t_{k-1}
# with λ(i,j) = t_j - t_i.

# So given S (with edge differences = a labeling λ_S of K_k), the question is:
# which permutations σ of edges produce another metric labeling?

# Specifically: σ permutes the edges, producing a new labeling λ'(α) = λ(σ(α)).
# For λ' to be metric, we need: λ'(i,j) + λ'(j,l) = λ'(i,l) for all i < j < l.
# I.e., λ(σ(i,j)) + λ(σ(j,l)) = λ(σ(i,l)).
# This is a system of equations in σ (combinatorial).

# Counting σ that produce metric labelings for a GENERIC λ:
# - σ = id: works.
# - σ = "reverse" (edge (i,j) -> (k-1-j, k-1-i)): works (gives reflection).
# - Other σ: generically not metric.

# For specific λ (the Sidon edge labeling), MORE σ might give metric labelings.

# Number of triangles in K_k: C(k, 3) = k(k-1)(k-2)/6.
# Each triangle gives one consistency equation: 3 equations per triangle (cyclic).
# Total: C(k,3) consistency equations (after accounting for cyclic).

# For k=6: C(6,3) = 20 triangle equations on σ.

# The "Bloom σ" is one such non-trivial σ producing metric labeling.

# Conjecture (combinatorial): The number of σ producing metric labelings of K_k for ANY Sidon λ
# is exactly:
#   - 2 (id, reverse) for k = 4, 5, 7, 8, 9, 10, ...
#   - 4 (id, reverse, Bloom, Bloom-reverse) for k = 6.

print("\nNow systematically enumerate all σ for small k:")
# Actually feasible only for k=4 (m=6, 6! = 720) or k=5 (m=10, 10! = 3.6 million)
# For k=6 we have 15! ≈ 1.3e12 -- too many.

# Let's check k=4 fully.
import itertools
k = 4
m = k*(k-1)//2
print(f"\nk={k}, m={m}, |S_m|={1}")
fact = 1
for x in range(1, m+1):
    fact *= x
print(f"  m! = {fact}")

degenerate_count = 0
ns_distribution = {}
for sigma in itertools.permutations(range(m)):
    rank, ns = analyze_sigma(list(sigma), k, verbose=False)
    ns_distribution[ns] = ns_distribution.get(ns, 0) + 1
    if ns > expected_full_rank(k) - m + (m - min(m, 2*(k-1))):
        # nullspace dim more than expected baseline
        pass

print(f"  Nullspace dim distribution: {sorted(ns_distribution.items())}")
print(f"  Max rank = min({m}, {2*(k-1)}) = {min(m, 2*(k-1))}, expected min nullspace = {2*(k-1) - min(m, 2*(k-1))}")
