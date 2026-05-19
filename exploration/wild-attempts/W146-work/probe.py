"""Look more carefully at random Sidon trial 0 for q=5: S=[3, 5, 8, 9, 19, 28] in Z/31.
- Compute pair differences mod 31.
- Compare to Singer."""
from collections import Counter
import itertools

def diffs(S, N):
    c = Counter()
    for a, b in itertools.product(S, repeat=2):
        if a != b:
            c[(a-b) % N] += 1
    return c

# Random Sidon
S1 = [3, 5, 8, 9, 19, 28]
N = 31
d1 = diffs(S1, N)
print(f"S1 (random Sidon in Z/31): |supp|={len(d1)}, max mult={max(d1.values())}")
print(f"  multiplicities: {sorted(Counter(d1.values()).items())}")
missing = [x for x in range(1, N) if x not in d1]
print(f"  missing residues: {missing}")
print(f"  duplicates: {[(d, m) for d, m in d1.items() if m > 1]}")

# Singer
S2 = [0, 1, 3, 10, 14, 26]
d2 = diffs(S2, N)
print(f"\nSinger S2: |supp|={len(d2)}, max mult={max(d2.values())}")
print(f"  multiplicities: {sorted(Counter(d2.values()).items())}")
