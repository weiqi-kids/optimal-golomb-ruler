"""
W151 — Galois rigidity index G(S) = |Aut(\widetilde\Delta_0(S))|

The based-difference invariant from W142 §2.6 is:
  \widetilde\Delta_0(S) = {(s_i - \bar s, s_j - \bar s, s_i - s_j) : i, j}
(centroid-based; translation-invariant)

For purposes of Aut, we work with a canonical, translation-normalized form:
the *ordered* sequence (s_0, ..., s_{k-1}) after fixing s_0 = 0.

An automorphism \sigma \in S_k acts on S by permuting indices:
  \sigma(S) = (s_{\sigma(0)}, ..., s_{\sigma(k-1)})

This is an automorphism of \widetilde\Delta_0(S) iff:
  The labeled multiset {(s_i, s_j, s_i - s_j) : i,j} equals
  {(s_{\sigma(i)}, s_{\sigma(j)}, s_{\sigma(i)} - s_{\sigma(j)}) : i,j}

After centroid-centering (which we do by working in Z_N for Singer, or by
fixing centroid for integer Sidon), this means \sigma acts as an affine
permutation of S that preserves the labeled multiset.

For Singer in Z_N: \widetilde\Delta_0(S) is naturally a labeled Cayley graph
on S as a subset of Z_N, with edges labeled by their difference. Aut is the
subgroup of Sym(S) that extends to a translation of Z_N. Since all of S - s_0
is a Sidon set in Z_N, the natural group action is:
  Aut(\widetilde\Delta_0(S)) =
    { affine maps x -> ax + b on Z_N : a(S) = S - b, and a is an automorphism
      that preserves the based-difference labels }

For Singer specifically, Frobenius x -> x^q on F_{q^3}^* gives multiplication
by q^{N(q-1)} = q^{?} which fixes the Singer set. This induces an automorphism.

Here we compute G(S) directly by brute force over permutations.
"""

from itertools import permutations, combinations
from collections import Counter
import random
import sys

# ----------------------------------------------------------------------
# Step 1: Singer sets in Z_N where N = q^2 + q + 1

def find_primitive_poly_F_q3(q):
    """Find irreducible monic cubic f(x) = x^3 + a x^2 + b x + c over F_q.
    We need an element \alpha in F_{q^3} = F_q[x]/(f) that is a generator
    of F_{q^3}^*. We use a brute-force search for any irreducible cubic, then
    check primitivity by checking the order.
    """
    # Try simple form x^3 - g where g is a primitive root mod q (works if 3 | q-1 or not)
    # General: enumerate cubics
    for a in range(q):
        for b in range(q):
            for c in range(1, q):  # c != 0 needed for irreducible (no root 0)
                # Check irreducibility: no root in F_q
                irred = True
                for x in range(q):
                    if (pow(x, 3, q) + a * x * x + b * x + c) % q == 0:
                        irred = False
                        break
                if not irred:
                    continue
                # Now check primitivity: \alpha represented by [0,1,0] = x has order q^3 - 1?
                return (a, b, c)
    return None

def mult_F_q3(u, v, abc, q):
    """Multiply two elements u = (u0, u1, u2) and v = (v0, v1, v2) of F_{q^3}
    where elements are polynomials in x mod f(x) = x^3 + a x^2 + b x + c.
    Returns (w0, w1, w2)."""
    a, b, c = abc
    # u * v as polynomial = sum u_i v_j x^{i+j}
    w = [0] * 5
    for i in range(3):
        for j in range(3):
            w[i+j] = (w[i+j] + u[i] * v[j]) % q
    # Reduce x^3 = -a x^2 - b x - c
    # x^4 = x * x^3 = -a x^3 - b x^2 - c x = -a(-a x^2 - b x - c) - b x^2 - c x
    #     = (a^2 - b) x^2 + (a b - c) x + a c
    # We do it iteratively
    while len(w) > 3:
        top = w.pop()  # coefficient of x^{len-1}
        deg = len(w)  # now degree of top is "deg" (we removed index len-1, which was deg = old_len - 1; after pop, top corresponds to x^deg)
        # x^deg = x^{deg-3} * x^3 = x^{deg-3} * (-a x^2 - b x - c)
        w[deg - 1] = (w[deg - 1] - a * top) % q
        w[deg - 2] = (w[deg - 2] - b * top) % q
        w[deg - 3] = (w[deg - 3] - c * top) % q
    return tuple(x % q for x in w)

def order_in_F_q3(u, abc, q, max_order):
    """Find the multiplicative order of u in F_{q^3}^*."""
    one = (1, 0, 0)
    v = u
    for k in range(1, max_order + 1):
        if v == one:
            return k
        v = mult_F_q3(v, u, abc, q)
    return None

def singer_set(q):
    """Construct the Singer difference set in Z_{q^2+q+1}.

    The Singer set is {k : x^k lies in the hyperplane (1, 0, 0) coset of F_q^* in F_{q^3}^*}.
    Equivalently: identifying P^2(F_q) = F_{q^3}^* / F_q^*, the Singer set is one
    line viewed in this cyclic representation.

    Concrete construction: let \alpha be a primitive element of F_{q^3}.
    N = q^2 + q + 1 = [F_{q^3}^* : F_q^*].
    \beta = \alpha^{q-1} (wait, that's wrong dimension; actually we want
    \alpha generating, and the projective image \alpha mod F_q^* has order N).

    Simplest: identify P^2(F_q) coordinates with F_{q^3}. The line at infinity
    or any line is {points whose representatives lie in F_q + F_q * \alpha} —
    a subset of F_{q^3} stable under F_q^*-scaling.

    Singer set:
      D = {k in Z_N : trace condition or specific line}

    Better: I implement the direct difference-set construction by enumeration.
    """
    abc = find_primitive_poly_F_q3(q)
    if abc is None:
        return None
    N = q * q + q + 1
    # alpha = x = (0, 1, 0)
    alpha = (0, 1, 0)
    # Verify alpha has order q^3 - 1 = (q-1) * N
    # If not, multiply by some adjustment - for simplicity try alpha^k for various k.
    target_order = q**3 - 1
    ord_alpha = order_in_F_q3(alpha, abc, q, target_order)
    if ord_alpha != target_order:
        # Try other generators
        return None

    # Define beta = alpha^{q-1}, then beta has order N (since q^3-1 = N * (q-1))
    # Actually alpha generates F_{q^3}^*, and F_q^* = <alpha^N> (subgroup of index q-1).
    # So projective generator is alpha mod F_q^*, with order N.

    # Compute the powers alpha^0, alpha^1, ..., alpha^{q^3 - 2}
    elements = []
    cur = (1, 0, 0)  # alpha^0
    for _ in range(target_order):
        elements.append(cur)
        cur = mult_F_q3(cur, alpha, abc, q)
    # elements[k] = alpha^k for k = 0..q^3-2

    # A Singer set: {k : alpha^k has third coordinate 0} (in the hyperplane x^2 = 0,
    # i.e., F_q + F_q * x \subset F_{q^3}).
    # This is invariant under F_q^* (scaling fixes the hyperplane).
    # Mapping to Z_N: k mod N.

    singer_z_n = set()
    for k, e in enumerate(elements):
        if e[2] == 0:
            singer_z_n.add(k % N)

    # Check we got q+1 elements (a line in P^2(F_q))
    if len(singer_z_n) != q + 1:
        # fallback to other hyperplane
        return None

    # Verify Sidon
    S = sorted(singer_z_n)
    diffs = []
    for i in range(len(S)):
        for j in range(len(S)):
            if i != j:
                diffs.append((S[i] - S[j]) % N)
    if len(set(diffs)) != len(diffs):
        return None  # not a perfect difference set
    return (N, S)

# ----------------------------------------------------------------------
# Step 2: Bose-Chowla sets in Z_{q^2 - 1}

def find_primitive_poly_F_q2(q):
    """Find irreducible monic quadratic over F_q."""
    for a in range(q):
        for b in range(1, q):
            irred = True
            for x in range(q):
                if (x * x + a * x + b) % q == 0:
                    irred = False
                    break
            if irred:
                # Check primitivity: x has order q^2 - 1?
                v = (0, 1)
                target = q * q - 1
                cur = (1, 0)
                ord_x = None
                for k in range(1, target + 1):
                    cur = ((-a * cur[1] - b * 0 * cur[0]) % q, cur[0])  # wait wrong
                    # Actually need x * cur = x * (c0 + c1 x) = c0 x + c1 x^2 = c0 x + c1 (-a x - b)
                    #                     = (-b c1) + (c0 - a c1) x
                    pass
                # Just check
                return (a, b)
    return None

def mult_F_q2(u, v, ab, q):
    """Multiply (u0, u1) and (v0, v1) in F_q[x]/(x^2 + a x + b)."""
    a, b = ab
    # (u0 + u1 x)(v0 + v1 x) = u0 v0 + (u0 v1 + u1 v0) x + u1 v1 x^2
    # x^2 = -a x - b
    c0 = u[0] * v[0] - u[1] * v[1] * b
    c1 = u[0] * v[1] + u[1] * v[0] - u[1] * v[1] * a
    return (c0 % q, c1 % q)

def bose_chowla_set(q):
    """Bose-Chowla in Z_{q^2 - 1}: S = {k : alpha^k = alpha + c, c in F_q}.

    Standard form: let alpha be a primitive root of F_{q^2}. The Bose-Chowla
    set is B = {b in Z_{q^2 - 1} : alpha^b - alpha \in F_q} (or similar),
    which is a Sidon set of size q in Z_{q^2 - 1}.

    More common: B = {k : alpha^k has a specific form}.

    We implement: B = {discrete_log(alpha + t) : t in F_q}, which gives q
    elements in Z_{q^2 - 1}. This is Sidon (Bose 1942).
    """
    ab = find_primitive_poly_F_q2(q)
    if ab is None:
        return None
    a, b = ab
    N = q * q - 1
    alpha = (0, 1)  # x

    # Verify alpha primitive
    cur = (1, 0)
    powers = [cur]
    for k in range(1, N):
        cur = mult_F_q2(cur, alpha, ab, q)
        powers.append(cur)
    # powers[k] = alpha^k
    # Verify powers[N] would be (1,0)
    cur = mult_F_q2(cur, alpha, ab, q)
    if cur != (1, 0):
        return None

    # Bose-Chowla: discrete log of (alpha + t) for t \in F_q
    elem_to_k = {tuple(p): k for k, p in enumerate(powers)}
    bose = set()
    for t in range(q):
        target = (t, 1)  # t + alpha
        if target in elem_to_k:
            bose.add(elem_to_k[target])

    if len(bose) != q:
        return None

    # Verify Sidon in Z_N
    S = sorted(bose)
    diffs = []
    for i in range(len(S)):
        for j in range(len(S)):
            if i != j:
                diffs.append((S[i] - S[j]) % N)
    if len(set(diffs)) != len(diffs):
        return None
    return (N, S)

# ----------------------------------------------------------------------
# Step 3: Random / generic Sidon sets (integer)

def random_sidon_integer(k, max_val, seed=0):
    """Greedy random Sidon set in [0, max_val] of size k."""
    random.seed(seed)
    found = None
    for trial in range(1000):
        candidates = random.sample(range(max_val + 1), max_val + 1)
        S = []
        diffs = set()
        for c in candidates:
            new_diffs = set()
            ok = True
            for s in S:
                d1 = c - s
                d2 = s - c
                if d1 in diffs or d2 in diffs or d1 in new_diffs or d2 in new_diffs:
                    ok = False
                    break
                new_diffs.add(d1)
                new_diffs.add(d2)
            if ok:
                S.append(c)
                diffs |= new_diffs
                if len(S) == k:
                    return sorted(S)
        if len(S) == k:
            return sorted(S)
    return sorted(S)  # best attempt

# ----------------------------------------------------------------------
# Step 4: Compute G(S) for integer Sidon set

def galois_rigidity_integer(S):
    """For integer Sidon S = {s_0 < ... < s_{k-1}}, compute G(S).

    G(S) = number of permutations \sigma of S such that the based-difference
    multiset is preserved.

    Two natural definitions:

    (a) Affine: \sigma(s_i) = a * s_i + b (a = \pm 1, b chosen). The only
        affine automorphisms of an integer set are S itself = id and the
        reflection s_i -> -s_i + s_0 + s_{k-1} (the unique 'order-2 symmetry').
        G(S) = 2 if S is symmetric (reflection sends S to itself), G(S) = 1
        otherwise.

    (b) Combinatorial: any permutation \sigma of [k] such that the multiset
        {(\sigma(s_i), \sigma(s_j), \sigma(s_i)-\sigma(s_j))} = {(s_i, s_j, s_i-s_j)}
        — but \sigma(s_i) is by abuse meaning "the s_i-th symbol after relabel",
        actually this comes out to ONLY the identity.

    The MEANINGFUL definition (a.k.a. "graph automorphism of weighted Cayley
    graph"): see graph_automorphism below.
    """
    k = len(S)
    s_min = S[0]
    s_max = S[-1]
    S_set = set(S)

    count = 0
    # Affine automorphisms of Z: x -> a x + b with a = \pm 1
    # a = +1: x -> x + b. We need S + b = S, so b = 0 only.
    # a = -1: x -> -x + b. We need -S + b = S, i.e., b = s_min + s_max if S is symmetric.
    aut_count = 1  # identity
    target = s_min + s_max
    reflection = set(target - s for s in S)
    if reflection == S_set:
        aut_count += 1
    return aut_count

def galois_rigidity_cyclic(N, S):
    """For cyclic Sidon S \subset Z_N, compute G(S) via affine automorphisms
    of Z_N preserving S as a set (up to translation, which is fixed by centering).

    The relevant group is:
        G(S) = |{a \in (Z/N)^* : exists b s.t. a*S + b = S}|

    This is the "multiplier group" of the difference set. For Singer, this
    contains the Frobenius (multiplication by q) — giving G(S) >= 3 typically
    (subgroup of order dividing 3, since q^3 = q mod N from Frobenius cube).
    """
    S_set = set(s % N for s in S)
    multipliers = []
    for a in range(1, N):
        if pow(a, 1, N) == 0:  # not needed
            continue
        # gcd(a, N) must be 1 — actually not strictly: multipliers can be non-coprime
        # if a*S mod N still gives the set. Let's allow all a.
        aS_set = set((a * s) % N for s in S)
        # Check if aS is a translate of S
        is_translate = False
        if len(aS_set) == len(S_set):
            # find shift
            s0 = next(iter(S_set))
            for x in aS_set:
                shift = (s0 - x) % N
                shifted = set((y + shift) % N for y in aS_set)
                if shifted == S_set:
                    is_translate = True
                    break
        if is_translate:
            multipliers.append(a)
    return len(multipliers), multipliers

# ----------------------------------------------------------------------
# Step 5: Stronger definition — labeled graph automorphism

def galois_rigidity_labeled_graph(S, modulus=None):
    """Compute G(S) as the automorphism group of the labeled difference graph.

    Vertices: indices 0..k-1 corresponding to s_0, ..., s_{k-1}.
    Edges: (i, j) labeled with d_{ij} = s_i - s_j (in Z if modulus=None, else mod N).

    An automorphism is a permutation \sigma of [k] such that for all i,j:
        d_{\sigma(i), \sigma(j)} = d_{ij}
    i.e., the label-preserving automorphism.

    Since S is Sidon, all d_{ij} are distinct for i != j. The label-preserving
    constraint becomes: for each label \ell, the pair (i,j) with d_{ij}=\ell
    must map to the pair (\sigma(i), \sigma(j)) with d_{\sigma(i),\sigma(j)}=\ell.
    Since labels are unique to pairs, this means \sigma fixes each pair setwise.

    Actually: if d_{ij} = \ell is the UNIQUE pair giving \ell, then
    \sigma must send (i,j) to (i,j), so \sigma(i)=i and \sigma(j)=j.

    But "labeled graph aut" can ALSO allow sign-flip: \sigma(i)=j, \sigma(j)=i,
    if the labels are reversed (d_{ji} = -d_{ij}). For the labeled graph with
    ORIENTED labels, only identity works. For UNORIENTED labels (label = |d|),
    the sign-flip is allowed if -d is also a valid label.

    For Sidon S: d_{ij} \neq -d_{ji}' for any other pair (i',j'), so the
    sign-flip works only globally: \sigma(i) = perm such that for all (i,j),
    the pair {\sigma(i), \sigma(j)} = {i', j'} where d_{i'j'} = \pm d_{ij}.

    The global sign-flip is \sigma(i) = k-1-i (reverse), which sends s_i to
    s_{k-1-i}. This gives d_{\sigma(i)\sigma(j)} = s_{k-1-i} - s_{k-1-j}
    = -(s_{k-1-j} - s_{k-1-i}). Not the same as d_{ij} = s_i - s_j in general.

    Hmm, so for *oriented labels*, only identity. For *unoriented*, only
    identity unless there's a symmetric reflection.

    Conclusion: this combinatorial definition gives G(S) = 1 or 2 (with 2
    iff S is symmetric).
    """
    k = len(S)
    if modulus is None:
        d = [[S[i] - S[j] for j in range(k)] for i in range(k)]
    else:
        d = [[(S[i] - S[j]) % modulus for j in range(k)] for i in range(k)]

    # We need permutations \sigma of [k] with d[\sigma(i)][\sigma(j)] = d[i][j].
    # For Sidon set, the only permutations are identity and possibly the
    # global involution.

    # Brute force for small k
    if k > 8:
        # Too large to enumerate; check only id and global reversal
        count = 0
        candidates = [tuple(range(k)), tuple(range(k-1, -1, -1))]
    else:
        candidates = permutations(range(k))

    auts_oriented = []
    auts_unoriented = []
    for sigma in candidates:
        ok_o = True
        for i in range(k):
            if not ok_o:
                break
            for j in range(k):
                if d[sigma[i]][sigma[j]] != d[i][j]:
                    ok_o = False
                    break
        if ok_o:
            auts_oriented.append(sigma)
        # Unoriented: check |d|
        ok_u = True
        for i in range(k):
            if not ok_u:
                break
            for j in range(k):
                if modulus is None:
                    if abs(d[sigma[i]][sigma[j]]) != abs(d[i][j]):
                        ok_u = False
                        break
                else:
                    a = d[sigma[i]][sigma[j]]
                    b = d[i][j]
                    if a != b and a != (-b) % modulus:
                        ok_u = False
                        break
        if ok_u:
            auts_unoriented.append(sigma)
    return len(auts_oriented), len(auts_unoriented), auts_oriented, auts_unoriented

# ----------------------------------------------------------------------
# Step 6: Multiplier group for cyclic Sidon sets

def multiplier_group(N, S):
    """For S \subset Z_N, compute the full multiplier group M(S) = {(a,b) in
    (Z/N)^* x Z/N : a*S + b = S}.

    For a Singer difference set, M contains q (Frobenius) and powers.
    """
    S_set = set(s % N for s in S)
    multipliers = []
    for a in range(1, N):
        aS = set((a * s) % N for s in S)
        if len(aS) != len(S_set):
            continue
        # Find b such that aS + b = S
        # b = s0 - a*s0_pre  for any s0 in S, s0_pre in aS
        if not aS:
            continue
        x0 = next(iter(aS))
        s0 = next(iter(S_set))
        for x in S_set:
            b = (x - x0) % N
            shifted = set((y + b) % N for y in aS)
            if shifted == S_set:
                multipliers.append((a, b))
                break
    return multipliers

def fixed_multiplier_group(N, S):
    """Multipliers fixing S as a set under x -> a*x (no shift):
    {a in (Z/N)^* : a*S = S}

    For centroid-centered S this is the meaningful invariant.
    """
    S_set = set(s % N for s in S)
    multipliers = []
    for a in range(N):
        aS = set((a * s) % N for s in S)
        if aS == S_set:
            multipliers.append(a)
    return multipliers


# ----------------------------------------------------------------------
# Step 7: Run experiments

def main():
    print("=" * 72)
    print("W151: Galois rigidity index G(S) for Sidon sets")
    print("=" * 72)

    # Part 1: Singer sets
    print("\n--- Singer Sidon sets ---")
    for q in [2, 3, 4, 5, 7, 8, 9, 11, 13]:
        # Only prime q for now (prime power handling needs F_q implementation)
        if q in [4, 8, 9]:
            continue
        result = singer_set(q)
        if result is None:
            print(f"q={q}: failed to construct")
            continue
        N, S = result
        print(f"\nq={q}, N={N}, |S|={len(S)}: S = {S}")

        # Multiplier group (cyclic, with translation)
        mults = multiplier_group(N, S)
        print(f"  Multiplier group |M(S)| = {len(mults)}: M = {mults[:10]}...")

        # Fixed multipliers (no shift)
        fmults = fixed_multiplier_group(N, S)
        print(f"  Fixed multipliers (a*S = S): {fmults}")

        # Labeled graph aut
        if len(S) <= 8:
            ao, au, _, _ = galois_rigidity_labeled_graph(S, modulus=N)
            print(f"  Labeled graph Aut (oriented): {ao}, (unoriented): {au}")
        else:
            ao, au, _, _ = galois_rigidity_labeled_graph(S, modulus=N)
            print(f"  Labeled graph Aut (oriented): {ao}, (unoriented): {au}")

        # G(S) = |M(S)|
        print(f"  ==> G(S) = {len(mults)}")

    # Part 2: Bose-Chowla
    print("\n--- Bose-Chowla Sidon sets ---")
    for q in [2, 3, 5, 7, 11, 13]:
        result = bose_chowla_set(q)
        if result is None:
            print(f"q={q}: failed")
            continue
        N, S = result
        print(f"\nq={q}, N={N}, |S|={len(S)}: S = {S}")
        mults = multiplier_group(N, S)
        print(f"  Multiplier group |M(S)| = {len(mults)}")
        fmults = fixed_multiplier_group(N, S)
        print(f"  Fixed multipliers: {fmults}")
        if len(S) <= 8:
            ao, au, _, _ = galois_rigidity_labeled_graph(S, modulus=N)
            print(f"  Labeled graph Aut (oriented): {ao}, (unoriented): {au}")

    # Part 3: Random integer Sidon
    print("\n--- Random integer Sidon sets ---")
    for k in [4, 5, 6, 7]:
        max_val = k * k + 5
        for seed in range(5):
            S = random_sidon_integer(k, max_val, seed=seed)
            if len(S) < k:
                continue
            ao, au, _, _ = galois_rigidity_labeled_graph(S, modulus=None)
            sym = "Y" if au > ao else "N"
            print(f"  k={k}, seed={seed}: S={S}, Aut_oriented={ao}, Aut_unoriented={au}, symmetric={sym}")


if __name__ == "__main__":
    main()
