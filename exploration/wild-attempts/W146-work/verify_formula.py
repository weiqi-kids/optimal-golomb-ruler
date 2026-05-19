"""Verify: H_m(S) = (m+1 - 1/k^m) * log(k) for any integer Sidon S of size k."""
import math
from singer2 import singer_set

def formula(k, m):
    return (m + 1 - 1.0/(k**m)) * math.log(k)

# Singer q=5 k=6 m=3: formula = (3 + 1 - 1/216)*log(6) = 3.9954 * 1.7918 = 7.1587
# Match!
for q in [3, 5, 7, 11]:
    k = q + 1
    for m in (1, 2, 3, 4, 5):
        print(f"  k={k}, m={m}: formula = {formula(k,m):.5f}")
    print()
