"""Verify by hand: is [0,3,10,11,25,29] mod 31 really preserved by m=5 after translation?"""

S = [0, 3, 10, 11, 25, 29]
n = 31
for t in range(n):
    St = sorted([(s - t) % n for s in S])
    qSt = sorted([(5*s) % n for s in St])
    if set(qSt) == set(St):
        print(f"t={t}: S-t = {St}, 5*(S-t) = {qSt}  MATCH")

# also: check ALL random size-6 subsets of Z/31 (not Sidon), does this hold?
import random, itertools
random.seed(1)
count_yes = 0
count_total = 0
for trial in range(300):
    S = sorted(random.sample(range(n), 6))
    found = False
    for t in range(n):
        St = frozenset((s - t) % n for s in S)
        qSt = frozenset((5*s) % n for s in St)
        if qSt == St:
            found = True
            break
    count_total += 1
    if found:
        count_yes += 1
print(f"\nRandom 6-subsets of Z/31: {count_yes}/{count_total} preserved by m=5 after some translation")
