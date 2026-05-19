"""
W166: Test at N=10^7 using Singer q=1009 as seed.

Lindstrom(10^7) = sqrt(10^7) + (10^7)^(1/4) + 1 = 3162.28 + 56.23 + 1 = 3219.5.
Singer at q=1009 gives 1010 elements in [0, ~10^6]. We have lots of room [10^6, 10^7]
to add elements.

Expected: gap will be much larger than at N=10^6 because we lack a good seed at this scale.

Better seed: Singer at q=3163 (sqrt(10^7)=3162). But building Singer at q=3163 takes
~30 minutes in C. Skipping that and using q=1009.
"""
import sys, time, math, random
import numpy as np

def lindstrom(N): return math.sqrt(N) + N**0.25 + 1

with open('/tmp/s1009.txt') as f:
    lines = f.read().strip().split('\n')
S_full = []
M = None
for line in lines:
    if line.startswith('M='):
        M = int(line.split('=')[1])
    else:
        try: S_full.append(int(line))
        except: pass

N = 10**7
Lb = lindstrom(N)
print(f"Singer q=1009: M={M}, |S|={len(S_full)}")
print(f"At N={N}, Lindstrom={Lb:.2f}, Singer init |S|={len(S_full)}, gap={Lb-len(S_full):.2f}")

# Augment in [M, N] (and any holes in [0, M))
S_arr = np.array(sorted(S_full), dtype=np.int64)
sums_size = 2*N+2
print(f"Allocating sums bitmap of size {sums_size} bytes ~ {sums_size/(1024**2):.1f} MB")
sums = np.zeros(sums_size, dtype=bool)
in_S = np.zeros(N+1, dtype=bool)
in_S[S_arr] = True
print("Building sumset...")
t0 = time.time()
for i in range(len(S_arr)):
    js = S_arr[i:] + S_arr[i]
    sums[js] = True
print(f"  Done in {time.time()-t0:.1f}s")

# Multiple random orderings
best = list(S_arr.tolist())
for trial in range(5):
    rng = np.random.default_rng(trial)
    sums2 = sums.copy()
    in_S2 = in_S.copy()
    S_arr2 = S_arr.copy()
    candidates = np.where(~in_S2)[0]
    rng.shuffle(candidates)

    t0 = time.time()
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
        if added % 100 == 0:
            print(f"    Trial {trial}: |S|={len(S_arr2)}, time={time.time()-t0:.1f}s")
    print(f"  Trial {trial}: added {added}, |S|={len(S_arr2)}, time={time.time()-t0:.1f}s, gap={Lb-len(S_arr2):.2f}")
    if len(S_arr2) > len(best):
        best = sorted(S_arr2.tolist())

print(f"\nFINAL: |S|={len(best)}, Lindstrom({N})={Lb:.2f}, gap={Lb-len(best):.2f}")
print(f"  exceeds bound: {len(best) > Lb}")
