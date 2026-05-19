"""
Compute path-tower correlation entropy H_m(S) for Singer sets vs random Sidon sets.

Definition (Working Form A): For a finite set S subset Z/NZ,
    a level-m path is a tuple (s_{i_0}, s_{i_1}, ..., s_{i_m}) in S^{m+1}.
    Its difference vector is (s_{i_1}-s_{i_0}, s_{i_2}-s_{i_1}, ..., s_{i_m}-s_{i_{m-1}}) in (Z/NZ)^m.
    mu_m(S) = uniform distribution over all (q+1)^{m+1} paths, pushed forward to the
              joint distribution on (Z/NZ)^m.
    H_m(S) = Shannon entropy of mu_m(S) (in nats; we'll also report bits).

This is INVARIANT under translation S -> S+t (differences unchanged).
This factors through the path-tower (level-m paths give level-m difference data).

For comparison: max possible entropy is m*log(N), with equality when all m-step
difference vectors are equally likely (impossible for small Sidon; we measure
the gap).

We also compute the "normalized excess gap":
    Gap_m(S) = m*log(|S|) - H_m(S)
    [= mutual information between consecutive steps, roughly]

For Sidon sets at level m=1 (pair differences):
    H_1(S) = log(|S|^2 - |S|) since all |S|(|S|-1) ordered diffs are distinct.
    Singer's case: all (|S|^2 - |S|) diffs are distinct AND tile Z/N\{0}.
"""
import itertools, math, random
from collections import Counter
from singer2 import singer_set, is_prime, verify_perfect_diff_set

def shannon_entropy(counter):
    total = sum(counter.values())
    H = 0.0
    for c in counter.values():
        p = c / total
        if p > 0:
            H -= p * math.log(p)
    return H

def path_entropy(S, m, N=None):
    """Compute H_m(S): entropy of m-step difference vectors from paths in S.
    S as integer list; if N is given, differences are mod N (cyclic Sidon)."""
    counter = Counter()
    k = len(S)
    # Enumerate all paths (s_{i_0}, ..., s_{i_m}). For Sidon sets we
    # typically take ALL tuples (allow repeats) - matches the "generic walk"
    # interpretation.
    for path in itertools.product(S, repeat=m+1):
        diff = []
        for j in range(m):
            d = path[j+1] - path[j]
            if N is not None:
                d = d % N
            diff.append(d)
        counter[tuple(diff)] += 1
    return shannon_entropy(counter), counter

def path_entropy_no_repeat(S, m, N=None):
    """Variant: distinct-vertex paths only (avoid trivial loops)."""
    counter = Counter()
    for path in itertools.product(S, repeat=m+1):
        if len(set(path)) < m+1:
            continue  # skip repeated vertices
        diff = []
        for j in range(m):
            d = path[j+1] - path[j]
            if N is not None: d = d % N
            diff.append(d)
        counter[tuple(diff)] += 1
    return shannon_entropy(counter), counter

def random_sidon_zN(N, k, max_tries=5000):
    """Greedy random Sidon subset of Z/NZ of size k."""
    for trial in range(max_tries):
        S = []
        diffs = set()
        candidates = list(range(N))
        random.shuffle(candidates)
        for x in candidates:
            new_diffs = set()
            ok = True
            for y in S:
                d1 = (x-y) % N
                d2 = (y-x) % N
                if d1 in diffs or d2 in diffs:
                    ok = False; break
                new_diffs.add(d1); new_diffs.add(d2)
            if ok:
                S.append(x)
                diffs.update(new_diffs)
                if len(S) == k:
                    return sorted(S)
    return None

def random_sidon_interval(N, k, max_tries=5000):
    """Random Sidon subset of [0, N-1] (no wraparound), size k."""
    for trial in range(max_tries):
        S = []
        diffs = set()
        candidates = list(range(N))
        random.shuffle(candidates)
        for x in candidates:
            ok = True
            new_diffs = set()
            for y in S:
                d = abs(x-y)
                if d in diffs:
                    ok = False; break
                new_diffs.add(d)
            if ok:
                S.append(x)
                diffs.update(new_diffs)
                if len(S) == k:
                    return sorted(S)
    return None

def report_entropy_stats(S, label, N, m_range=(1,2,3,4)):
    k = len(S)
    print(f"\n=== {label}: N={N}, |S|={k} ===")
    print(f"  S = {S}")
    for m in m_range:
        if (k**(m+1)) > 2_000_000:
            print(f"  m={m}: skipped (paths={k**(m+1)} too large)")
            continue
        H, cnt = path_entropy(S, m, N=N)
        Hmax = m * math.log(N)  # absolute max if differences uniform on (Z/NZ)^m
        Hcap = math.log(len(cnt))  # max if support has |cnt| atoms
        # baseline: random walk on Sidon -> H ~ m*log(k(k-1)+1) approximately
        # but for paths with repeats: H ~ (m+1)*log(k) minus entropy of starting point
        # We use a cleaner reference: the entropy of i.i.d. uniform on the
        # multiset of pair differences D = {s_i - s_j}.
        pair_diffs = Counter()
        for a, b in itertools.product(S, repeat=2):
            pair_diffs[(a-b) % N] += 1
        H_pair = shannon_entropy(pair_diffs)
        H_indep = m * H_pair  # if steps were i.i.d.
        print(f"  m={m}: H_m={H:.4f} nats | log|supp|={Hcap:.4f} | m*log(N)={Hmax:.4f} | m*H_1={H_indep:.4f} | gap={m*H_pair - H:.4f}")
    return None

if __name__ == "__main__":
    random.seed(42)
    # Singer sets
    for q in [3, 5, 7, 11]:
        n = q*q+q+1
        S_singer = singer_set(q)
        report_entropy_stats(S_singer, f"Singer q={q}", n, m_range=(1,2,3))

    print("\n\n" + "="*60)
    print("Random Sidon comparisons")
    print("="*60)
    for q, n_trials in [(3,5), (5,5), (7,3), (11,2)]:
        n = q*q+q+1
        k = q+1
        for trial in range(n_trials):
            S_rand = random_sidon_zN(n, k)
            if S_rand is None:
                print(f"  q={q} trial {trial}: could not build Sidon size {k} in Z/{n}")
                continue
            report_entropy_stats(S_rand, f"Random Sidon trial {trial}, target q={q}", n, m_range=(1,2,3))
