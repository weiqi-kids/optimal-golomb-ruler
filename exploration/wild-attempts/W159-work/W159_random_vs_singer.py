"""Compare |X(S)| / N for random Sidon vs Singer at matched (N, k)."""

import sys, random
sys.path.insert(0, '/tmp')
from W159_crossratio import singer_set, compute_X, compute_X_multiset, random_sidon
from sympy import isprime
from collections import Counter

# Singer for prime q, prime N
print("=== Singer ===")
for q in [3, 5, 17, 41]:
    if not isprime(q):
        continue
    N, S = singer_set(q)
    if not isprime(N): continue
    k = len(S)
    X = compute_X(S, N)
    print(f"  q={q}, N={N}, k={k}, |X|={len(X)}, |X|/N={len(X)/N:.4f}, |X|/(k^2)={len(X)/(k*k):.3f}")

# Random Sidon at same N (or N close), targeting k near sqrt(N)
print("\n=== Random Sidon at same N ===")
for N in [13, 31, 307]:
    if not isprime(N): continue
    target_k = int(N**0.5) + 1
    sizes_X = []
    for s in range(20):
        S = random_sidon(N, target_k, seed=s+1000)
        if len(S) < 4: continue
        X = compute_X(S, N)
        sizes_X.append((len(S), len(X)))
    avg_k = sum(p[0] for p in sizes_X)/len(sizes_X)
    avg_X = sum(p[1] for p in sizes_X)/len(sizes_X)
    print(f"  N={N}, avg k={avg_k:.2f}, avg |X|={avg_X:.1f}, |X|/N={avg_X/N:.3f}, |X|/(k^2)={avg_X/(avg_k*avg_k):.3f}")

# Larger N — Singer at q=17, q=41, q=53
print("\n=== Large Singer and matched random ===")
for q in [17, 41]:
    N, S = singer_set(q)
    if not isprime(N): continue
    k = len(S)
    X_singer = compute_X(S, N)
    # match k
    Xs_rand = []
    for s in range(5):
        S_r = random_sidon(N, k, max_tries=200, seed=s+2000)
        if len(S_r) < 4: continue
        X_r = compute_X(S_r, N)
        Xs_rand.append((len(S_r), len(X_r)))
    if not Xs_rand:
        print(f"  q={q}: no random Sidon found of size {k}")
        continue
    avg_kr = sum(p[0] for p in Xs_rand)/len(Xs_rand)
    avg_Xr = sum(p[1] for p in Xs_rand)/len(Xs_rand)
    print(f"  q={q}: N={N}, Singer |X|/N={len(X_singer)/N:.4f}, random (k≈{avg_kr:.1f}) |X|/N={avg_Xr/N:.4f}")
    # Both should be close to 1 if k is large enough
