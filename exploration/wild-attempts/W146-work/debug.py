import itertools
from collections import Counter
# S=[3, 5, 8, 9, 19, 28] in Z/31
# Differences mod 31:
S = [3, 5, 8, 9, 19, 28]
N = 31
diffs_signed = [(a, b, (a-b) % N) for a, b in itertools.permutations(S, 2)]
c = Counter([d for _,_,d in diffs_signed])
for d, m in sorted(c.items()):
    if m > 1:
        print(f"  diff {d} appears {m} times:")
        for a,b,dd in diffs_signed:
            if dd == d:
                print(f"     {a} - {b} = {dd} mod {N}")
