"""Test: For perfect difference sets, local-count distribution depends ONLY
on (N, k, L)?

If true, this means local-count distribution SATURATES Singer (any perfect
difference set has the same distribution as Singer), and Target 3 is
*closed* as a route.

If false, two perfect diff sets in same Z/N have different local-count
distributions — Target 3 has bite (but only for non-extremal Sidon).
"""
import itertools, statistics
from collections import Counter

def is_sidon_cyclic(S, N):
    diffs = set()
    for a, b in itertools.permutations(S, 2):
        d = (a - b) % N
        if d in diffs: return False
        diffs.add(d)
    return True

def local_count_dist(S, N, L):
    Sset = set(s % N for s in S)
    counts = [sum(1 for j in range(L) if (a+j)%N in Sset) for a in range(N)]
    return tuple(sorted(counts))

def all_sidon_in_ZN(N, k, limit=5000):
    out = []
    for combo in itertools.combinations(range(1, N), k-1):
        S = (0,) + combo
        if is_sidon_cyclic(S, N):
            out.append(S)
            if len(out) >= limit: return out
    return out

# Perfect diff set: |S|=k, N = k(k-1)+1, every nonzero diff appears once
def main():
    # N=7, k=3: only Singer class
    # N=13, k=4: 2 classes — are their distributions identical?
    # N=21, k=5: 1 class — Singer only
    # N=31, k=6: 5 classes — identical?

    print("=== Perfect difference set local-count distributions ===")
    for N, k in [(7,3), (13,4), (21,5), (31,6)]:
        if N != k*(k-1) + 1:
            print(f"\n  N={N}, k={k}: NOT perfect (need N = {k*(k-1)+1})")
            continue
        sets = all_sidon_in_ZN(N, k, limit=5000)
        # Now: do all these sets give the same local count distribution?
        # canonicalize via translation/reflection
        def canon(S):
            options = []
            for t in range(N):
                R = tuple(sorted((s + t) % N for s in S))
                options.append(R)
                Rrev = tuple(sorted((-s + t) % N for s in S))
                options.append(Rrev)
            return min(options)
        classes = {}
        for S in sets:
            c = canon(S)
            classes.setdefault(c, []).append(S)
        print(f"\n  N={N}, k={k} (perfect: yes): {len(classes)} classes")
        for L in [2, 3, N//4, N//3, N//2]:
            if L < 1 or L >= N: continue
            dists = {}
            for c in classes:
                d = local_count_dist(c, N, L)
                dists.setdefault(d, []).append(c)
            print(f"    L={L}: {len(dists)} distinct local-count distributions")
            if len(dists) > 1:
                for d, cs in dists.items():
                    print(f"      dist {Counter(d)}: {len(cs)} class(es), e.g. {cs[0]}")

    # Now non-perfect: Sidon sets of size k with k(k-1) < N - 1
    print("\n=== Non-perfect Sidon sets: how do local distributions differ? ===")
    for N, k in [(13, 3), (17, 4), (21, 4), (31, 5)]:
        if N == k*(k-1) + 1: continue
        sets = all_sidon_in_ZN(N, k, limit=800)
        def canon(S):
            options = []
            for t in range(N):
                R = tuple(sorted((s + t) % N for s in S))
                options.append(R)
                Rrev = tuple(sorted((-s + t) % N for s in S))
                options.append(Rrev)
            return min(options)
        classes = {}
        for S in sets:
            c = canon(S)
            classes.setdefault(c, []).append(S)
        L = N // 3
        dists = {}
        for c in classes:
            d = local_count_dist(c, N, L)
            dists.setdefault(d, []).append(c)
        print(f"  N={N}, k={k} (non-perfect): {len(classes)} classes, L={L}: {len(dists)} distinct dists")

if __name__ == "__main__":
    main()
