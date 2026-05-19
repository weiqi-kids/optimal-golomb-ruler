"""
W151 — Try an INTRINSIC formulation of G(S) that doesn't depend on modulus.

Approach A: Translation-invariant graph isomorphism.

The based-difference \widetilde\Delta_0(S) is essentially an EDGE-LABELED
COMPLETE GRAPH K_k where edge (i,j) has label d_{ij} = s_i - s_j (modulo
the global affine action s -> a s + b with a = +/- 1).

The automorphism group is:
  Aut(\widetilde\Delta_0(S)) =
    {permutations \sigma : there exist a = +/- 1, b in Z such that
                            s_{\sigma(i)} = a * s_i + b for all i}

This is a *purely combinatorial* automorphism group of the integer set S.

For Sidon S, this group is small:
- Always contains identity (a=1, b=0)
- Sometimes contains reflection (a=-1, b = max+min)

So for integer Sidon S, G(S) ∈ {1, 2}.

But we've seen: 0% of random integer Sidon are symmetric, so G(S) = 1 generically.

What about Bose-Chowla integer projection? Bose-Chowla in Z_N where N = q^2 - 1
projects to an integer set. Does it have G = 2?
"""

import math
from collections import Counter
import random

from singer_robust import construct_singer

def integer_aut(S):
    """Integer automorphism: count {(a, b) : a = +/- 1, b in Z, a*S + b = S}."""
    S_set = set(S)
    g = 1
    target = S[0] + S[-1]
    if set(target - s for s in S) == S_set:
        g += 1
    return g

# Bose-Chowla construction: alpha primitive in F_{q^2}, B = {disc_log(alpha+t) : t in F_q}
def find_primitive_quadratic(q):
    """Find a primitive irreducible quadratic over F_p (prime)."""
    for a in range(q):
        for b in range(1, q):
            # x^2 + a x + b irreducible?
            irred = True
            for r in range(q):
                if (r*r + a*r + b) % q == 0:
                    irred = False; break
            if not irred: continue
            # Check x has order q^2 - 1
            # x represented as (0, 1), multiplication x*(c0, c1) = (-b*c1, c0 - a*c1)
            cur = (1, 0)
            target_ord = q*q - 1
            order = None
            seen = {cur: 0}
            for k in range(1, target_ord + 1):
                c0, c1 = cur
                cur = ((-b * c1) % q, (c0 - a * c1) % q)
                if cur == (1, 0):
                    order = k
                    break
                seen[cur] = k
            if order == target_ord:
                return (a, b, seen)
    return None

def bose_chowla_set(q):
    """Bose-Chowla in Z_{q^2 - 1}."""
    res = find_primitive_quadratic(q)
    if res is None: return None
    a, b, seen = res
    # seen[(c0, c1)] = k where x^k = c0 + c1*x
    # Bose-Chowla: B = {k : x^k = t + x for some t in F_q}, i.e., (t, 1) for some t
    B = []
    for t in range(q):
        if (t, 1) in seen:
            B.append(seen[(t, 1)])
    N = q*q - 1
    return (N, sorted(B))

print("="*72)
print("Bose-Chowla (Z_{q^2-1}) — integer projection")
print("="*72)
for q in [3, 5, 7, 11, 13]:
    res = bose_chowla_set(q)
    if res is None: continue
    N, B = res
    print(f"\nq={q}, N={N}, |B|={len(B)}: B = {B}")
    # Verify Sidon
    diffs = set()
    ok = True
    for i in range(len(B)):
        for j in range(len(B)):
            if i != j:
                d = (B[i] - B[j]) % N
                if d in diffs: ok = False; break
                diffs.add(d)
        if not ok: break
    if not ok:
        print(f"  NOT SIDON!")
        continue

    # G in Z_N
    from full_experiment import multiplier_group_cyclic
    mults = multiplier_group_cyclic(N, B)
    print(f"  In Z_{N}: G = {len(mults)}, mults_a = {sorted(m[0] for m in mults)}")
    # Integer G (treating B as integer Sidon)
    print(f"  As integer set: G_int = {integer_aut(B)}")

print()
print("="*72)
print("Singer projection — integer G")
print("="*72)
for q in [3, 5, 7, 11, 13]:
    res = construct_singer(q)
    if res is None: continue
    N, S, _ = res
    print(f"\nq={q}, N={N}, S = {S}")
    print(f"  Integer aut: G_int = {integer_aut(S)}")

# Try a different formulation: take the "natural" Singer set including
# reflection. There exist constructions of Singer where S is centro-symmetric
# in Z_N (i.e., -S = S mod N). Check this.
print()
print("="*72)
print("Singer: is -S = S mod N?")
print("="*72)
for q in [2, 3, 5, 7, 11, 13]:
    res = construct_singer(q)
    if res is None: continue
    N, S, _ = res
    minus_S = sorted((-s) % N for s in S)
    S_sorted = sorted(s % N for s in S)
    symm = set(minus_S) == set(S_sorted)
    print(f"  q={q}, S={S}, -S = {minus_S}, -S == S? {symm}")
