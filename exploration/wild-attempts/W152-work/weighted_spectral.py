"""W152: Weighted spectral gap experiments on based-difference graph.

Computes the spectrum of various weighted adjacency operators on Sidon
sets, and compares Singer perfect difference sets against generic Sidon
sets, for q = 3, 5, 7, 11.

Weighting schemes:
  1. Index-sum:    w(i,j) = (i+j) mod N
  2. Index-product: w(i,j) = (i*j) mod N
  3. Position-product: w(i,j) = (s_i * s_j) mod N
  4. Frobenius-pair: w(s_i,s_j) = 1 if s_j = q*s_i mod N (else 0)
  5. Sum-vertex (position-additive): w(i,j) = (s_i + s_j) mod N
  6. Phase weight (truly complex): w(i,j) = exp(2*pi*i*s_i*s_j/N) (multiplicative phase)

We additionally try the based-difference graph (BDG):
  Vertices = S (size k), basepoint s_0 = 0
  Edge weight A(i,j) = phi(s_i - s_j) for label-sensitive phi
"""

import numpy as np
import itertools, math, random
import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')
from singer import singer_set, verify_perfect_diff_set, is_prime


def all_sidon_in_zn(n, k, limit=200):
    """Enumerate up to `limit` Sidon subsets of Z/n of size k, containing 0."""
    results = []
    # greedy random sampling; expensive
    seen = set()
    attempts = 0
    while len(results) < limit and attempts < 50000:
        attempts += 1
        S = {0}
        while len(S) < k:
            cand = random.randint(1, n-1)
            S2 = S | {cand}
            ok = True
            diffs = set()
            elems = sorted(S2)
            for a, b in itertools.combinations(elems, 2):
                d = (b - a) % n
                if d == 0 or d in diffs or (n - d) in diffs:
                    ok = False
                    break
                diffs.add(d)
                diffs.add((n - d) % n)
            if ok:
                S = S2
            elif cand in S:
                pass
            else:
                # backtrack 1 step? we'll just retry from scratch eventually
                if random.random() < 0.1:
                    S = {0}
        key = tuple(sorted(S))
        if key not in seen:
            seen.add(key)
            results.append(sorted(S))
    return results


def is_sidon(S, n):
    diffs = set()
    elems = sorted(S)
    for a, b in itertools.combinations(elems, 2):
        d = (b - a) % n
        if d == 0 or d in diffs or (n - d) in diffs:
            return False
        diffs.add(d)
        diffs.add((n - d) % n)
    return True


def random_sidon(n, k, max_tries=2000):
    """Find a random Sidon set of size k mod n containing 0."""
    for _ in range(max_tries):
        S = [0]
        diffs = set()
        candidates = list(range(1, n))
        random.shuffle(candidates)
        for c in candidates:
            S2 = S + [c]
            ok = True
            new_diffs = set()
            for s in S:
                d = (c - s) % n
                if d == 0 or d in diffs or (n - d) % n in diffs or d in new_diffs or (n-d)%n in new_diffs:
                    ok = False
                    break
                new_diffs.add(d)
                new_diffs.add((n-d) % n)
            if ok:
                S.append(c)
                diffs |= new_diffs
                if len(S) == k:
                    return sorted(S)
    return None


# ------ weighting schemes (act on S indexed by position) ------

def build_W_index_sum(S, n):
    k = len(S)
    A = np.zeros((k,k), dtype=float)
    for i in range(k):
        for j in range(k):
            if i != j:
                A[i,j] = ((i+j) % n)
    return A

def build_W_index_prod(S, n):
    k = len(S)
    A = np.zeros((k,k), dtype=float)
    for i in range(k):
        for j in range(k):
            if i != j:
                A[i,j] = ((i*j) % n)
    return A

def build_W_pos_prod(S, n):
    k = len(S)
    A = np.zeros((k,k), dtype=float)
    for i in range(k):
        for j in range(k):
            if i != j:
                A[i,j] = ((S[i]*S[j]) % n)
    return A

def build_W_pos_sum(S, n):
    k = len(S)
    A = np.zeros((k,k), dtype=float)
    for i in range(k):
        for j in range(k):
            if i != j:
                A[i,j] = ((S[i]+S[j]) % n)
    return A

def build_W_frobenius_pair(S, n, q):
    """Edge i->j has weight 1 if s_j = q*s_i mod n, else 0."""
    k = len(S)
    Sset = {s:i for i,s in enumerate(S)}
    A = np.zeros((k,k), dtype=float)
    for i,s in enumerate(S):
        target = (q*s) % n
        if target in Sset:
            j = Sset[target]
            if j != i:
                A[i,j] = 1.0
                A[j,i] = 1.0  # symmetrize
    return A

def build_W_phase(S, n):
    """Complex phase weights w(i,j) = exp(2 pi i s_i s_j / n).

    NOTE: This is Hermitian if we use A[i,j] = exp(2 pi i s_i s_j / n) and
    A[j,i] = conjugate. The matrix is Hermitian by construction since the
    role of i,j is symmetric in s_i*s_j.
    """
    k = len(S)
    A = np.zeros((k,k), dtype=complex)
    for i in range(k):
        for j in range(k):
            if i != j:
                phase = 2.0 * math.pi * (S[i]*S[j] % n) / n
                A[i,j] = math.cos(phase) + 1j*math.sin(phase)
    return A

def build_W_based_diff(S, n):
    """Based-difference graph: vertices = S, with basepoint s_0=0.

    A(i,j) = phi(s_i - s_j) where phi is a label-sensitive function.
    Use phi(d) = cos(2*pi*d/n) for the real case (Cayley graph spectrum).
    """
    k = len(S)
    A = np.zeros((k,k), dtype=float)
    for i in range(k):
        for j in range(k):
            if i != j:
                d = (S[i] - S[j]) % n
                A[i,j] = math.cos(2.0*math.pi*d/n)
    return A


# ------ spectrum ------

def spectrum(A):
    if np.iscomplexobj(A):
        # Hermitian
        w = np.linalg.eigvalsh(A)
    else:
        # Symmetric
        if np.allclose(A, A.T):
            w = np.linalg.eigvalsh(A)
        else:
            w = np.real(np.linalg.eigvals((A+A.T)/2))
    w = np.sort(np.real(w))[::-1]
    return w


def gap(A):
    w = spectrum(A)
    return w[0], (w[0] - w[1]) if len(w) > 1 else 0.0, w[1] if len(w) > 1 else 0.0


# ------ main experiment ------

def run_q(q, n_random=10, seed=42):
    random.seed(seed)
    np.random.seed(seed)
    n = q*q + q + 1
    k = q + 1
    print(f"\n===== q={q}, N={n}, k={k} =====")
    S_singer = singer_set(q)
    assert verify_perfect_diff_set(S_singer, n)
    print(f"Singer = {S_singer}")

    # collect Sidon sets of same size
    Sidons = [S_singer]
    used = {tuple(S_singer)}
    tries = 0
    while len(Sidons) < n_random + 1 and tries < 500:
        S = random_sidon(n, k)
        tries += 1
        if S is None: continue
        if tuple(S) in used: continue
        used.add(tuple(S))
        Sidons.append(S)
    print(f"Found {len(Sidons)-1} non-Singer Sidon sets of size {k} mod {n}")

    schemes = {
        'index_sum': lambda S,n,q: build_W_index_sum(S, n),
        'index_prod': lambda S,n,q: build_W_index_prod(S, n),
        'pos_sum': lambda S,n,q: build_W_pos_sum(S, n),
        'pos_prod': lambda S,n,q: build_W_pos_prod(S, n),
        'frobenius_pair': lambda S,n,q: build_W_frobenius_pair(S, n, q),
        'phase': lambda S,n,q: build_W_phase(S, n),
        'based_diff': lambda S,n,q: build_W_based_diff(S, n),
    }

    for name, build in schemes.items():
        print(f"\n  scheme: {name}")
        all_specs = []
        for idx, S in enumerate(Sidons):
            A = build(S, n, q)
            w = spectrum(A)
            top = w[0]
            sec = w[1] if len(w) > 1 else 0
            label = 'SINGER' if idx == 0 else f'rand{idx:2d}'
            all_specs.append((label, top, sec, w))
            if idx == 0 or idx <= 3:
                print(f"    {label}: lambda_top={top:.4f}, lambda_2={sec:.4f}, spec[:5]={[f'{x:.3f}' for x in w[:5]]}")
        # report Singer vs avg of randoms
        s_top, s_sec = all_specs[0][1], all_specs[0][2]
        rest_top = [x[1] for x in all_specs[1:]]
        rest_sec = [x[2] for x in all_specs[1:]]
        if rest_top:
            print(f"    Singer:  top={s_top:.4f}, lambda_2={s_sec:.4f}")
            print(f"    Random:  top in [{min(rest_top):.4f},{max(rest_top):.4f}], "
                  f"avg={np.mean(rest_top):.4f}; "
                  f"lambda_2 in [{min(rest_sec):.4f},{max(rest_sec):.4f}], "
                  f"avg={np.mean(rest_sec):.4f}")
            singer_gap = s_top - s_sec
            rand_gaps = [a-b for a,b in zip(rest_top, rest_sec)]
            print(f"    Gap (top - lambda_2):  Singer={singer_gap:.4f}, "
                  f"random in [{min(rand_gaps):.4f},{max(rand_gaps):.4f}], avg={np.mean(rand_gaps):.4f}")

    return Sidons


if __name__ == "__main__":
    for q in [3, 5, 7]:
        run_q(q, n_random=8, seed=42)
