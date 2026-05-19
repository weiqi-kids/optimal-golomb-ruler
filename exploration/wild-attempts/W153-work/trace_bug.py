"""
Trace why {0,1,3,7,12,20,30} wasn't rejected.
"""

N = 43
S = []
used = set()

def try_add(c):
    global S, used
    new_diffs = set()
    for s in S:
        d = (c - s) % N
        if d in used:
            print(f"  REJECT {c}: diff {d} (to {s}) already in used")
            return False
        new_diffs.add(d)
        new_diffs.add((N - d) % N)
    # Check internal: any duplicate in new_diffs (i.e., (c-s1) = (c-s2)? impossible since s1≠s2)
    # OR (c-s1) = N-(c-s2)? i.e., 2c = s1+s2, this would mean some |c-s1| = |c-s2|, but
    # we'd need to detect this!
    print(f"  ADD {c}: new diffs to S={S}: {[(c-s)%N for s in S]}")
    S.append(c)
    used |= new_diffs
    return True

for c in [0, 1, 3, 7, 12, 20, 30]:
    print(f"Trying {c} (S={S}, used has {len(used)} elements)")
    try_add(c)

# Final check: all ordered differences
print()
print("Final S:", S)
all_diffs = []
for i in range(len(S)):
    for j in range(len(S)):
        if i == j: continue
        all_diffs.append((S[i] - S[j]) % N)
print(f"#ordered diffs = {len(all_diffs)}, distinct = {len(set(all_diffs))}")
from collections import Counter
c = Counter(all_diffs)
multi = {k: v for k, v in c.items() if v > 1}
print(f"Duplicates: {multi}")
