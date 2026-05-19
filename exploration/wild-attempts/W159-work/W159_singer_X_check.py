"""Targeted: for Singer S with prime N, compute |X(S)| and verify the claim |X(S)| ~ N."""

import sys
sys.path.insert(0, '/tmp')
from W159_crossratio import singer_set, compute_X, compute_X_multiset, is_sidon
from sympy import isprime

for q in [2, 3, 5, 11, 17, 23, 29, 41, 53]:
    if not isprime(q):
        continue
    N, S = singer_set(q)
    k = len(S)
    if not isprime(N):
        print(f"  q={q} N={N} (composite, k={k}) — skip detailed")
        continue
    p = N
    X = compute_X(S, p)
    multi = compute_X_multiset(S, p)
    num_ordered = sum(multi.values())
    expected_ordered = k * (k - 1) * (k - 2) * (k - 3)  # 24 * C(k,4)
    max_mult = max(multi.values()) if multi else 0
    print(f"  q={q:3d}  N={N:5d}  k={k:3d}  |X|={len(X):5d}  |X|/N={len(X)/N:.4f}  ord4tup={num_ordered}/{expected_ordered}  max_mult={max_mult}  k^2={k*k}, |X|/k^2={len(X)/(k*k):.3f}")
