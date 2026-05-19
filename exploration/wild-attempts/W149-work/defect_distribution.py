"""Compute local Sidon defect distributions for Singer vs generic Sidon sets.

Defect of a window W (interval of length L in Z/N):
  defect(W) = |W \cap S| - L * |S| / N  (centered local count)
or for higher moments:
  T_2(S \cap W) - expected_T_2(L, k_local)

We compare:
  Singer perfect difference sets (B_2[1] in Z/N with N = q^2+q+1, |S|=q+1)
  Random greedy Sidon sets of same size in Z/N
"""
import itertools, random, math
from collections import Counter
import statistics

# Singer construction (copy from W146 work)
def is_prime_power(q):
    if q < 2: return False
    for p in range(2, int(q**0.5)+1):
        if q % p == 0:
            r = q
            while r % p == 0: r //= p
            return r == 1
    return True

def irreducible_cubic(q):
    for a, b, c in itertools.product(range(q), repeat=3):
        has_root = any((x*x*x + a*x*x + b*x + c) % q == 0 for x in range(q))
        if not has_root: return (a, b, c)
    return None

def mul_poly(p1, p2, mod_cubic, q):
    a, b, c = mod_cubic
    r = [0]*5
    for i in range(3):
        for j in range(3):
            r[i+j] = (r[i+j] + p1[i]*p2[j]) % q
    while len(r) > 3:
        top_idx = len(r)-1
        coef = r[top_idx]; r = r[:-1]
        base = top_idx - 3
        r[base+2] = (r[base+2] - coef*a) % q
        r[base+1] = (r[base+1] - coef*b) % q
        r[base+0] = (r[base+0] - coef*c) % q
    return [x % q for x in r]

def singer_set(q):
    n = q*q+q+1
    cubic = irreducible_cubic(q)
    cur = [1,0,0]; S = set()
    alpha = [0,1,0]
    for i in range(q*q*q - 1):
        if cur[2] == 0:
            S.add(i % n)
        cur = mul_poly(cur, alpha, cubic, q)
    return sorted(S)

# Greedy random Sidon set in Z/N of target size k
def random_sidon(N, k, max_tries=50):
    best = []
    for _ in range(max_tries):
        S = []
        diffs = set()
        order = list(range(N)); random.shuffle(order)
        for x in order:
            ok = True
            new_diffs = set()
            for s in S:
                d1 = (x - s) % N
                d2 = (s - x) % N
                if d1 in diffs or d2 in diffs:
                    ok = False; break
                new_diffs.add(d1); new_diffs.add(d2)
            if ok:
                S.append(x)
                diffs |= new_diffs
                if len(S) == k: return sorted(S)
        if len(S) > len(best): best = S
    return sorted(best)

def cyclic_intervals(N, L):
    """All cyclic intervals of length L in Z/N."""
    return [[(a + j) % N for j in range(L)] for a in range(N)]

def local_count_defect(S, N, L):
    """Centered local count |S∩W| - L*k/N over all length-L cyclic intervals."""
    Sset = set(S); k = len(S)
    mean = L * k / N
    defs = []
    for W in cyclic_intervals(N, L):
        c = sum(1 for x in W if x in Sset)
        defs.append(c - mean)
    return defs

def local_T2(S, N, L):
    """T_2(S∩W) = number of (a,b,c,d) in (S∩W)^4 with a+b=c+d (mod N), a!=b ordered.
    We use the simpler count: |{(a,b) in (S∩W)^2 : a < b}|, this is the Sidon-defining count.
    For exact T_2 excess, define T_2 = sum_d r_W(d)^2 - r_W(0)
    where r_W(d) = |{(a,b) in (S∩W)^2 : a-b=d}|.
    For Sidon-rigid S, r_W(d) <= 1 for d != 0, so T_2(S∩W) = |S∩W|^2 - |S∩W|.
    Hence local T_2 is fully determined by |S∩W|: no extra info beyond the count.
    """
    Sset = set(S)
    excess = []
    for W in cyclic_intervals(N, L):
        local = [x for x in W if x in Sset]
        m = len(local)
        # representation count of differences (nonzero)
        diff_count = Counter()
        for a, b in itertools.permutations(local, 2):
            d = (a - b) % N
            diff_count[d] += 1
        # T_2 = sum of diff_count[d]^2 over d != 0 in Z/N
        T2 = sum(v*v for d, v in diff_count.items() if d != 0)
        # Sidon implies each diff_count[d] in {0, 1} for d != 0, so T2 = m(m-1)
        # Excess relative to m(m-1)
        excess.append(T2 - m*(m-1))
    return excess

def variance(xs):
    if len(xs) < 2: return 0.0
    return statistics.pvariance(xs)

def mean_(xs):
    return sum(xs) / len(xs) if xs else 0.0

if __name__ == "__main__":
    print("=== Local-global defect: Singer vs random Sidon ===\n")
    for q in [2, 3, 5]:
        N = q*q+q+1
        S_singer = singer_set(q)
        k = len(S_singer)
        print(f"\n--- q={q}, N={N}, |S|={k} ---")
        print(f"Singer S = {S_singer}")
        random.seed(42)
        S_rand = random_sidon(N, k)
        print(f"Random Sidon (size {len(S_rand)}) = {S_rand}")
        for L in range(2, min(N, 7)):
            sd = local_count_defect(S_singer, N, L)
            rd = local_count_defect(S_rand, N, L)
            mu = L * k / N
            print(f"  L={L} (mean={mu:.3f}):")
            print(f"    Singer:  defects={Counter(sd)}, var={variance(sd):.4f}")
            print(f"    Random:  defects={Counter(rd)}, var={variance(rd):.4f}")

    # Larger N comparison
    print("\n=== Larger scale: N=31 (q=5), N=57 ill, N=73 (q=8) ===")
    # Use Singer q=5 sweep over L from 4 to 12
    q = 5; N = q*q+q+1; S = singer_set(q); k = len(S)
    print(f"\nq=5, N={N}, |S|={k}")
    for L in range(3, 16):
        sd = local_count_defect(S, N, L)
        mean_local = L * k / N
        v = variance(sd)
        v_random_expected = mean_local * (1 - mean_local/k) if k>0 else 0  # hypergeometric variance approx
        # actually variance for hypergeometric: L*K/N*(1 - K/N)*(N-L)/(N-1)
        v_hyper = L * (k/N) * (1 - k/N) * (N - L) / (N - 1)
        print(f"  L={L}: var(defect)={v:.4f}, hypergeometric={v_hyper:.4f}, ratio={v/v_hyper if v_hyper>0 else 'NA'}")

    # Check uniformity: how many distinct local counts?
    print("\n=== Uniformity test: Singer's local counts have small support ===")
    for q in [2,3,5]:
        N = q*q+q+1; S = singer_set(q); k = len(S)
        for L in [3, 5, 7, 10]:
            if L > N: continue
            sd = local_count_defect(S, N, L)
            counts = sorted([d + L*k/N for d in sd])
            unique = sorted(set(counts))
            print(f"  q={q}, L={L}: distinct local counts = {unique[:6]}{' ...' if len(unique)>6 else ''}, support size={len(unique)}")
