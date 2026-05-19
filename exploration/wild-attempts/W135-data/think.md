The W132 dimension count claim:
- V(I_k^PTE(N)) has codimension 3 in A^{2k-4}, hence dim = 2k - 7.
- Sidon constraint imposes 2 * C(k-1,2) effective open conditions on the variety.
- dim_exp = (2k-7) - 2*C(k-1,2) = 2k - 7 - (k-1)(k-2) = -k^2 + 5k - 9.

The issue: "open conditions" don't drop dimension. Sidon conditions are non-equations (D(S) != 0), they keep the dimension the same. They only restrict to a Zariski-open subset.

So the heuristic in W132 §5.2 is WRONG in the standard algebraic geometry sense. We need a different argument.

CORRECT FRAMING: homometric (not PTE-(2,4)) means D(S) = D(S') as multisets. The HOMOMETRIC ideal I_k^hom is:
For each multiset partition / permutation tau: (s_j - s_i) - (t_{tau(i,j)} - t_{tau(i,j)'}) = 0 for all i<j.

A homometric Sidon pair corresponds to a permutation σ: {edges of S} -> {edges of T} = bijection on C(k,2) elements such that for each edge {i<j}, t_{σ_1(i,j)} - t_{σ_0(i,j)} = s_j - s_i.

This gives a SYSTEM OF C(k,2) LINEAR EQUATIONS in t (given σ, given s). The system has dimension (k-1) variables (t_0=0, t_{k-1} treated as variable, but actually constrained).

Wait — since D(S) determines max(S) - min(S) = diameter, t spans the same diameter. With t_0 = 0, t_{k-1} = N (diameter), we have k-2 free variables for t.

For each choice of permutation σ in S_{C(k,2)} ≈ (k(k-1)/2)! options, we get a system of linear equations. Most are inconsistent. The CRITICAL count: how many σ give consistent systems with t a real (or integer) solution distinct from s and its reflection?

This is the right framing. Let me make it precise.

HOMOMETRIC ALGEBRAIC SYSTEM:
Given S = (0 = s_0 < s_1 < ... < s_{k-1} = N), homometric companion T satisfies:
There exists a permutation π of the C(k,2) edges and a labeling of edges of T (as ordered pairs i<j) such that t_j - t_i = s_{π^{-1}(i,j)_1} - s_{π^{-1}(i,j)_0} for all i<j edges of T.

Equivalently: there's a bijection between edge differences. Let d_1 ≤ d_2 ≤ ... ≤ d_m (m=C(k,2)) be the sorted differences of S. The same applies to T. So T's edge differences, sorted, equal d_1, ..., d_m.

So the question is: given sorted differences d_1, ..., d_m of a Sidon S, how many DISTINCT (up to translation) Sidon k-sets T have the same sorted difference multiset?

For Sidon sets, all differences are DISTINCT, so the multiset is just a set of m elements.

PROBLEM REFORMULATION: A Sidon k-set with k(k-1)/2 distinct differences {d_1 < ... < d_m}. The set of k integers (up to translation) realizing this difference set is, in general, unique (up to reflection). The Bloom phenomenon is the exception.

This is the standard "homometric Sidon set" question, well-studied. The empirical evidence (extensive computer search) shows h(S) ≤ 2 for all k ≤ 10 and only Bloom-type at k=6 has h=2.

Now the dimension count must work differently. Let me try again with the correct algebraic framework.

ALGEBRAIC: Fix S (with diameter N). The companion T satisfies linear equations (after choosing σ):
- t_{i_α} - t_{j_α} = c_α for k(k-1)/2 edges (with c_α being some d_β).
- t_0 = 0, t_{k-1} = N.
This is C(k,2) + 2 = (k^2-k+4)/2 linear equations in k unknowns (t_0, ..., t_{k-1}).

A consistent system has dimension k - rank. If rank = k, unique solution (if exists). If rank < k, family.

For the trivial solution T = S: works for permutation σ = id, rank = k (gives T = S).
For reflection T = N - S^rev: works for σ = reflection, rank = k.

Nontrivial: σ that doesn't fall into these and gives a consistent system with all t_i integers in [0, N], distinct, Sidon.

So the question becomes: enumerate "consistent permutations" σ ∈ S_m that map a Sidon set's edge set bijectively to itself via a valid reordering, such that the resulting t_i are distinct integers in [0, N].

For k=6 (m=15): there's a specific σ producing Bloom companion.

The space of σ is finite (m!), so this is a combinatorial / Diophantine question, not really a variety-dimension question. The "dimension count" in W132 §5.2 was misframed.

CORRECT APPROACH: HILBERT FUNCTION VIA MULTISET
The number of Sidon k-sets with diameter N is O(N^{k-2}) (from k-2 free parameters s_1, ..., s_{k-2}). The number with a fixed difference multiset is O(1) (Bloom gives 4, generically gives 2 = identity + reflection).

A homometric pair (S, T) gives a fiber over a difference multiset. The total count of homometric pairs is O(N^{k-2}) * O(1) = O(N^{k-2}).

The PTE-(2,4) constraint cuts this differently. The actual *empty* prediction for k ≥ 7 should come from a different argument.

PERHAPS: The right unconditional result is via "Lambert series" or "generating function" of difference sets. A Sidon difference set with m elements is constrained algebraically. Bloom himself proved a uniqueness type result for k=6. For k≥7 the result is folklore but maybe not proven.
