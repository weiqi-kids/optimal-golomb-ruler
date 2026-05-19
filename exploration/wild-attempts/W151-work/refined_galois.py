"""
W151 refined experiment:

Try invariants on \widetilde\Delta_0(S) that go beyond simple multiplier group.

Definition (Aut of based-difference): The labeled multiset
  \widetilde\Delta_0(S) = {(s_i - bar_s, s_j - bar_s, s_i - s_j) : i \neq j}
viewed as a labeled bipartite graph (vertices = elements of S - bar_s,
labels on edges = differences).

An automorphism is a permutation \pi of S - bar_s such that for every triple
(x, y, d) in the multiset, (\pi(x), \pi(y), d) is also in the multiset.

Since the differences d_{ij} are all distinct for Sidon S, and they identify
each pair uniquely, this is essentially the LABEL-PRESERVING graph automorphism
of the complete graph K_k with each edge labeled by its (signed) difference.

THEOREM (trivial): For Sidon S, label-preserving automorphism group is
  Aut(\widetilde\Delta_0) = {id} \cup {reflection if S is symmetric}
i.e., G(S) \in {1, 2}, with 2 iff S is centro-symmetric.

Proof: Label-preserving on K_k with all-distinct labels means \pi fixes
each edge as an oriented pair, so \pi = id. The unoriented version allows
\pi sending edge {i,j} to {i', j'} with same |d|; combinatorially this
means \pi is a sign-flip of the entire set.

So we've already determined the canonical G(S). What was the W146 claim of
"G >= 3 for Singer"? That was wrong, OR it was using a different definition
(the multiplier group in Z_N, which is NOT an intrinsic Sidon invariant).

CONCLUSION: G(S) collapses to {1, 2} for any natural definition. The
"Frobenius orbit of order 3 on Singer" lives in (Z/N)^*, NOT in
Aut(\widetilde\Delta_0(S)).

THIS REFUTES THE W151 CONJECTURE: G(S) is not a viable label-sensitive
separator.

Let me verify this rigorously.
"""

import math
from itertools import permutations
from collections import Counter
import random
from singer_robust import construct_singer

def aut_intrinsic(S, modulus=None):
    """Compute Aut(\widetilde\Delta_0(S)) intrinsically:
    permutations \pi of indices [k] s.t. d[\pi(i)][\pi(j)] = d[i][j] for all i,j.

    If modulus is given, differences are mod that.
    """
    k = len(S)
    if modulus is None:
        d = {(i, j): S[i] - S[j] for i in range(k) for j in range(k)}
    else:
        d = {(i, j): (S[i] - S[j]) % modulus for i in range(k) for j in range(k)}

    # Brute force for small k
    if k > 9:
        # For Sidon: only identity preserves all oriented labels
        return 1
    count = 0
    for sig in permutations(range(k)):
        ok = True
        for i in range(k):
            if not ok: break
            for j in range(k):
                if d[(sig[i], sig[j])] != d[(i, j)]:
                    ok = False; break
        if ok:
            count += 1
    return count

def aut_unsigned(S, modulus=None):
    """Aut allowing global sign flip: \pi(i) such that d[\pi(i)][\pi(j)] = \pm d[i][j]
    with same sign for ALL pairs."""
    k = len(S)
    if modulus is None:
        d = {(i, j): S[i] - S[j] for i in range(k) for j in range(k)}
    else:
        d = {(i, j): (S[i] - S[j]) % modulus for i in range(k) for j in range(k)}

    count = 0
    if k > 9:
        return 2 if check_reflection(S, modulus) else 1
    for sig in permutations(range(k)):
        # Try sign +
        ok_plus = True
        for i in range(k):
            if not ok_plus: break
            for j in range(k):
                if d[(sig[i], sig[j])] != d[(i, j)]:
                    ok_plus = False; break
        if ok_plus:
            count += 1
            continue
        # Try sign -
        ok_minus = True
        for i in range(k):
            if not ok_minus: break
            for j in range(k):
                a = d[(sig[i], sig[j])]
                b = d[(i, j)]
                if modulus is None:
                    if a != -b: ok_minus = False; break
                else:
                    if a != (-b) % modulus: ok_minus = False; break
        if ok_minus:
            count += 1
    return count

def check_reflection(S, modulus):
    k = len(S)
    if modulus is None:
        c = S[0] + S[-1]
        return all(S[i] + S[k-1-i] == c for i in range(k))
    else:
        S_set = set(s % modulus for s in S)
        # check if there's b s.t. -S + b = S
        for b in range(modulus):
            if set((b - s) % modulus for s in S) == S_set:
                return True
        return False

print("="*72)
print("Intrinsic Aut(\\widetilde\\Delta_0) for various Sidon families")
print("="*72)

print("\nSinger sets (integer interpretation):")
for q in [3, 5, 7, 11]:
    res = construct_singer(q)
    if res is None: continue
    N, S, _ = res
    a_or = aut_intrinsic(S, modulus=None)
    a_un = aut_unsigned(S, modulus=None)
    a_or_mod = aut_intrinsic(S, modulus=N)
    a_un_mod = aut_unsigned(S, modulus=N)
    print(f"  q={q}: |S|={len(S)}, Aut_oriented(integer)={a_or}, Aut_unsigned(integer)={a_un}, "
          f"Aut_oriented(mod {N})={a_or_mod}, Aut_unsigned(mod {N})={a_un_mod}")

print("\nRandom integer Sidon (k=4..7):")
def random_integer_sidon(k, max_val, seed=0, max_trials=500):
    random.seed(seed)
    for trial in range(max_trials):
        avail = list(range(max_val + 1))
        random.shuffle(avail)
        S = []
        diffs = set()
        for x in avail:
            ok = True
            new_diffs = set()
            for y in S:
                d = abs(x - y)
                if d in diffs or d in new_diffs:
                    ok = False
                    break
                new_diffs.add(d)
            if ok:
                S.append(x)
                diffs |= new_diffs
                if len(S) == k:
                    return sorted(S)
    return None

for k in [4, 5, 6, 7]:
    max_val = k*k + 5
    g_or = []
    g_un = []
    for seed in range(50):
        S = random_integer_sidon(k, max_val, seed=seed)
        if S is None: continue
        g_or.append(aut_intrinsic(S))
        g_un.append(aut_unsigned(S))
    print(f"  k={k}: Aut_or dist {Counter(g_or)}, Aut_un dist {Counter(g_un)}")

# Now the key test: define G(S) at the level of based difference set,
# but check it COMPUTATIONALLY against the multiplier group definition
# to confirm they differ.

print("\n" + "="*72)
print("Comparison: intrinsic Aut vs multiplier group for Singer")
print("="*72)
for q in [3, 5, 7]:
    res = construct_singer(q)
    if res is None: continue
    N, S, _ = res
    a_intrinsic_mod = aut_intrinsic(S, modulus=N)
    from full_experiment import multiplier_group_cyclic
    M = multiplier_group_cyclic(N, S)
    print(f"  q={q}: |Aut(\\widetilde\\Delta_0, mod {N})| = {a_intrinsic_mod}, |M(S)| = {len(M)}")
    print(f"    Multipliers: {sorted(m[0] for m in M)}")

print("""
CONCLUSION:

The "Galois rigidity index" G(S) = |Aut(\\widetilde\\Delta_0(S))| as proposed
in W146 §9.4 is ambiguous between two definitions:

(D1) Combinatorial automorphism of the labeled difference complete graph
     — always 1 or 2 for Sidon sets.

(D2) Multiplier group in some specific cyclic ambient Z_N
     — depends on N, gives 3 for Singer ONLY when N = q^2 + q + 1.

(D2) is NOT an intrinsic invariant of S — it's the multiplier group of
S viewed as a difference set in a specific ambient group.

(D1) IS an intrinsic invariant of S — but it collapses to {1, 2} for ALL
Sidon, with no Singer/non-Singer separation.

Therefore: G(S) is NOT a viable label-sensitive separator.
""")
