"""Analyze multiplicity in X(S) for Singer.

For Singer Sidon S of size k with prime N:
- |X(S)| ≈ N - 2
- num ordered 4-tuples = 24 * C(k,4) ≈ k^4
- max multiplicity per value = M
- sum of multiplicities = k^4 (approx)

So we expect: k^4 ≈ |X(S)| * avg_mult ≤ N * M
=> M ≥ k^4 / N ≈ k^2 (since N ≈ k^2 for Singer)

But max_mult might be even larger (for the special value 1, or for symmetry-induced repeats).

The question: what is the *distribution* of multiplicities?
And: does the histogram have a heavy tail at a few special values, or is it uniform?
"""
import sys
sys.path.insert(0, '/tmp')
from W159_crossratio import singer_set, compute_X_multiset
from sympy import isprime
from collections import Counter

for q in [3, 5, 17, 41]:
    if not isprime(q):
        continue
    N, S = singer_set(q)
    if not isprime(N):
        continue
    k = len(S)
    multi = compute_X_multiset(S, N)
    vals = sorted(multi.values(), reverse=True)
    total = sum(vals)
    print(f"\nq={q}  N={N}  k={k}  |X|={len(multi)}  total_ord4tup={total}")
    print(f"  top 10 multiplicities: {vals[:10]}")
    print(f"  bottom 10: {vals[-10:]}")
    print(f"  avg = {total/len(multi):.2f}")
    print(f"  k^4 / N = {k**4 / N:.2f}  (expected avg mult)")
    # histogram of mult values
    histo = Counter(vals)
    print(f"  multiplicity distribution: {dict(sorted(histo.items(), reverse=True)[:8])}")
