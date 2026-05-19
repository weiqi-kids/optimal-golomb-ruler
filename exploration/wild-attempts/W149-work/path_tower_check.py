"""Check whether local-count distribution factors through path-tower.

Path-tower (per W142 §5.2): widetilde-Delta_bullet(S) is isomorphic to
S modulo translation. So any translation-invariant invariant of S factors
through path-tower automatically.

Our local-count distribution {|S∩[a, a+L)|}_a IS translation-invariant
(as a multiset). So by W142 §5.2, it DOES factor through the path-tower.

Hence local-count distribution is in scope of the path-tower-locality
meta-theorem (L'). Per W142, the question is whether it SATURATES Singer.

Empirical test from defect_distribution.py:
  Singer q=5 has local-count variance EXACTLY matching hypergeometric.
  Random Sidon of same size in Z/31 has LOWER variance.
  Min-variance Sidon (e.g., (0,1,5,14,21,...)) has SUBSTANTIALLY lower.

So Singer maximizes variance? Let's check.
"""
import itertools, random, statistics
from collections import Counter

def is_sidon_cyclic(S, N):
    diffs = set()
    for a, b in itertools.permutations(S, 2):
        d = (a - b) % N
        if d in diffs: return False
        diffs.add(d)
    return True

def all_sidon_in_ZN(N, k, limit=10000):
    """Enumerate Sidon sets of size k in Z/N (containing 0)."""
    out = []
    for combo in itertools.combinations(range(1, N), k-1):
        S = (0,) + combo
        if is_sidon_cyclic(S, N):
            out.append(S)
            if len(out) >= limit: return out
    return out

def local_count_variance(S, N, L):
    Sset = set(s % N for s in S)
    counts = [sum(1 for j in range(L) if (a+j)%N in Sset) for a in range(N)]
    return statistics.pvariance(counts)

def main():
    # For N=7, k=3 (Singer q=2): all Sidon are translates of {0,1,3}
    # For N=13, k=4 (Singer q=3): how many Sidon classes?
    # For N=31, k=6 (Singer q=5): how many?

    # Hypergeometric variance: L*k/N * (1 - k/N) * (N-L)/(N-1)
    for N, k in [(7,3), (13,4), (21,5), (31,6)]:
        sets = all_sidon_in_ZN(N, k, limit=5000)
        # group by translation/reflection equivalence
        # canonical form: sort, then translate so 0 is first, take lex min over rotations/reflections
        def canon(S):
            Slist = sorted(S)
            options = []
            for t in range(N):
                R = sorted((s + t) % N for s in Slist)
                options.append(tuple(R))
                Rrev = sorted((-s + t) % N for s in Slist)
                options.append(tuple(Rrev))
            return min(options)
        classes = {}
        for S in sets:
            c = canon(S)
            classes.setdefault(c, []).append(S)
        print(f"\nN={N}, k={k}: {len(sets)} Sidon sets, {len(classes)} translation/reflection classes")
        Ls = [N // 5, N // 3, N // 2]
        for L in Ls:
            if L < 2 or L > N-1: continue
            v_hyper = L * k / N * (1 - k/N) * (N - L) / (N - 1)
            print(f"  L={L} (hypergeometric var={v_hyper:.4f}):")
            stats = []
            for c, group in classes.items():
                # all in same class have same variance
                v = local_count_variance(c, N, L)
                stats.append((v, c))
            stats.sort()
            for v, S in stats[:3]:
                print(f"    min: var={v:.4f}, S={S}")
            for v, S in stats[-3:]:
                print(f"    max: var={v:.4f}, S={S}")

    print("\n=== Hypothesis: Singer has maximum variance among Sidon? ===")
    # Singer q=5 is {0, 1, 3, 8, 12, 18} in Z/31
    Singer = [0, 1, 3, 8, 12, 18]
    print(f"Singer q=5: {Singer}, sidon: {is_sidon_cyclic(Singer, 31)}")
    for L in [3, 5, 7, 10, 15]:
        v = local_count_variance(Singer, 31, L)
        v_hyper = L * 6 / 31 * (1 - 6/31) * (31 - L) / (31 - 1)
        print(f"  L={L}: Singer var={v:.4f}, hypergeometric={v_hyper:.4f}")

if __name__ == "__main__":
    main()
