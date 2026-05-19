"""
W166: Singer at q=997, M=994013, |S|=998 at N=994012.
At N=10^6, sqrt(N)=1000, Lindstrom=1032.62.
Singer gives 998 at N=994012; just 4 short of sqrt(N).
Goal: extend by adding elements in [994013, 10^6] (= 6000 candidates).
Need to add ~35 elements to exceed Lindstrom.
"""
import sys, time, math, random
import numpy as np

def lindstrom(N): return math.sqrt(N) + N**0.25 + 1

with open('/tmp/s997.txt') as f:
    lines = f.read().strip().split('\n')
S_full = []
M = None
for line in lines:
    if line.startswith('M='):
        M = int(line.split('=')[1])
    else:
        try: S_full.append(int(line))
        except: pass

print(f"Singer at q=997: M={M}, |S|={len(S_full)}, max(S)={max(S_full)}")

N = 10**6
Lb = lindstrom(N)
print(f"N={N}, Lindstrom={Lb:.2f}, Singer init |S|={len(S_full)}, gap={Lb-len(S_full):.2f}")

# Augment in [0, N] \ S_full
S_arr = np.array(sorted(S_full), dtype=np.int64)
sums = np.zeros(2*N+2, dtype=bool)
in_S = np.zeros(N+1, dtype=bool)
in_S[S_arr] = True
print("Building sumset...")
for i in range(len(S_arr)):
    js = S_arr[i:] + S_arr[i]
    sums[js] = True
print(f"Sumset built; {sums.sum()} sums = expected {len(S_arr)*(len(S_arr)+1)//2}")
assert int(sums.sum()) == len(S_arr)*(len(S_arr)+1)//2, "Singer not Sidon"

# Augment - try MULTIPLE random orderings
best = list(S_arr.tolist())
for trial in range(30):
    rng = np.random.default_rng(trial)
    sums2 = sums.copy()
    in_S2 = in_S.copy()
    S_arr2 = S_arr.copy()
    candidates = np.where(~in_S2)[0]
    rng.shuffle(candidates)
    added = 0
    for c in candidates:
        c = int(c)
        if 2*c <= 2*N+1 and sums2[2*c]: continue
        ns = S_arr2 + c
        valid = ns <= 2*N+1
        ns_v = ns[valid]
        if len(ns_v) > 0 and np.any(sums2[ns_v]): continue
        sums2[ns_v] = True
        if 2*c <= 2*N+1: sums2[2*c] = True
        in_S2[c] = True
        S_arr2 = np.append(S_arr2, c)
        added += 1
    if len(S_arr2) > len(best):
        best = sorted(S_arr2.tolist())
        print(f"  Trial {trial}: |S|={len(S_arr2)}, added={added}, gap={Lb-len(S_arr2):.2f}")
    if trial < 5 or trial % 5 == 0:
        print(f"  Trial {trial} done: |S|={len(S_arr2)}")

print(f"\nBEST after 30 trials: |S|={len(best)}, Lindstrom={Lb:.2f}, gap={Lb-len(best):.2f}")
if len(best) > Lb:
    print(f"*** EXCEEDS LINDSTROM ***")
    print(f"First 10: {best[:10]}")
    print(f"Last 5: {best[-5:]}")
