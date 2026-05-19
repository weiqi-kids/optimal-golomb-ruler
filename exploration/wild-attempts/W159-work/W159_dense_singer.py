"""Check: for Singer at prime q with prime N, the formula |X(S)| = N - 2 exactly.
And: |X(S)| / k^2 → 1 as q grows."""
import sys
sys.path.insert(0, '/tmp')
from W159_crossratio import singer_set, compute_X
from sympy import isprime

print("q    N     k    |X|    N-2-|X|   |X|/k^2   k^2/N")
for q in [3, 5, 17, 23, 41, 47, 53, 59, 71, 83, 89, 101]:
    if not isprime(q):
        continue
    try:
        N, S = singer_set(q)
    except Exception as e:
        print(f"  q={q}: skip ({e})")
        continue
    if not isprime(N):
        continue
    k = len(S)
    X = compute_X(S, N)
    print(f"{q:3d}  {N:5d}  {k:3d}  {len(X):5d}  {N-2-len(X):5d}   {len(X)/(k*k):.4f}   {k*k/N:.4f}")
