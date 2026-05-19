"""
Fast experiment using random sampling instead of full enumeration.

Goals:
1) Confirm G(S) = 3 for ALL Sidon of perfect size in Z_{q^2+q+1} (not just Singer)
2) Test G(S) for Sidon of NON-perfect size in Z_{q^2+q+1}
3) Test G(S) for Sidon in Z_M with M NOT of perfect form
4) Test G(S) for integer Sidon
"""

import random
import math
from collections import Counter

def multiplier_group_cyclic(N, S):
    S_set = set(s % N for s in S)
    mults = []
    for a in range(1, N):
        if math.gcd(a, N) != 1:
            continue
        aS = set((a * s) % N for s in S)
        x0 = min(aS)
        for s0 in S_set:
            b = (s0 - x0) % N
            shifted = set((y + b) % N for y in aS)
            if shifted == S_set:
                mults.append((a, b))
                break
    return mults

def random_sidon_in_ZN(N, k, seed=0, max_trials=500):
    random.seed(seed)
    for trial in range(max_trials):
        avail = list(range(N))
        random.shuffle(avail)
        S = []
        diffs = set()
        for x in avail:
            ok = True
            new_diffs = set()
            for y in S:
                d1 = (x - y) % N
                d2 = (y - x) % N
                if d1 in diffs or d2 in diffs or d1 in new_diffs or d2 in new_diffs:
                    ok = False
                    break
                new_diffs.add(d1)
                new_diffs.add(d2)
            if ok:
                S.append(x)
                diffs |= new_diffs
                if len(S) == k:
                    return sorted(S)
    return None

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

def integer_aut(S):
    s_min = S[0]; s_max = S[-1]
    target = s_min + s_max
    g = 1
    if set(target - s for s in S) == set(S):
        g += 1
    return g

# ===========================================
print("="*72)
print("(1) Confirm G(S) for ALL Sidon of size q+1 in Z_{q^2+q+1}")
print("="*72)
for q in [3, 5, 7, 11, 13]:
    N = q*q + q + 1
    k = q + 1
    print(f"\nq={q}, N={N}, k={k}")
    g_counts = []
    for seed in range(30):
        S = random_sidon_in_ZN(N, k, seed=seed, max_trials=1000)
        if S is None:
            print(f"  seed={seed}: failed to find Sidon")
            continue
        mults = multiplier_group_cyclic(N, S)
        g_counts.append(len(mults))
        if seed < 3:
            print(f"  seed={seed}: S={S}, |M|={len(mults)}")
    print(f"  G distribution over {len(g_counts)} sets: {Counter(g_counts)}")

# ===========================================
print("\n" + "="*72)
print("(2) G(S) for Sidon of size LESS than q+1 in Z_{q^2+q+1}")
print("="*72)
for q in [5, 7, 11, 13]:
    N = q*q + q + 1
    print(f"\nq={q}, N={N}, perfect_k={q+1}")
    for k in range(3, q+2):
        g_counts = []
        for seed in range(30):
            S = random_sidon_in_ZN(N, k, seed=seed, max_trials=500)
            if S is None: continue
            mults = multiplier_group_cyclic(N, S)
            g_counts.append(len(mults))
        c = Counter(g_counts)
        print(f"  k={k}: {len(g_counts)} sets, G dist: {dict(c)}")

# ===========================================
print("\n" + "="*72)
print("(3) G(S) in Z_M for M not of perfect-difference-set form")
print("="*72)
test_cases = [
    (20, 4), (20, 5),
    (40, 5), (40, 6), (40, 7),
    (60, 6), (60, 7), (60, 8),
    (100, 8), (100, 10),
    (150, 10), (150, 12),
    (200, 12), (200, 14),
    (300, 16),
]
for (N, k) in test_cases:
    g_counts = []
    for seed in range(20):
        S = random_sidon_in_ZN(N, k, seed=seed, max_trials=500)
        if S is None: continue
        mults = multiplier_group_cyclic(N, S)
        g_counts.append(len(mults))
    c = Counter(g_counts)
    print(f"  N={N}, k={k}: {len(g_counts)} sets, G dist: {dict(c)}")

# ===========================================
print("\n" + "="*72)
print("(4) Integer Sidon: distribution of reflection symmetry")
print("="*72)
for k in [4, 5, 6, 7, 8, 9, 10, 12, 14]:
    max_val = k * k + 5
    g_counts = []
    for seed in range(100):
        S = random_integer_sidon(k, max_val, seed=seed, max_trials=200)
        if S is None: continue
        g_counts.append(integer_aut(S))
    c = Counter(g_counts)
    sym = c.get(2, 0)
    n = len(g_counts)
    if n > 0:
        print(f"  k={k}, max_val={max_val}: {n} sets, G={dict(c)}, %symmetric={100*sym/n:.1f}%")
