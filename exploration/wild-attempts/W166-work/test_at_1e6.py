"""
W166: Test Singer at q=1009 (M=1019091) at N=10^6.

Plan:
  1. Load Singer set S from /tmp/s1009.txt.
  2. Verify Sidon (mod M).
  3. Restrict S to [0, 10^6]: count how many of the 1010 elements <= 10^6.
  4. Compare |S_restricted| vs Lindstrom(10^6) = 1032.62.
  5. Try to augment by adding elements in [0, 10^6] not in S_restricted.
"""
import sys, time, math, random
import numpy as np

def lindstrom(N): return math.sqrt(N) + N**0.25 + 1

# Load Singer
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

print(f"Singer at q=1009: M={M}, |S_full|={len(S_full)}")
print(f"max(S) = {max(S_full)}, min(S) = {min(S_full)}")

# Verify Sidon mod M (sample-check)
diffs = set()
for i in range(min(100, len(S_full))):
    for j in range(len(S_full)):
        if i==j: continue
        d = (S_full[i] - S_full[j]) % M
        if d in diffs:
            print(f"COLLISION at i={i},j={j}")
            break
        diffs.add(d)
print(f"Sample Sidon check: {len(diffs)} distinct diffs (subset)")

# Now test at N = 10^6
N = 10**6
Lb = lindstrom(N)
print(f"\n=== N = {N}, Lindstrom = {Lb:.2f} ===")

S_in = sorted([s for s in S_full if s <= N])
print(f"Restricting Singer to [0, {N}]: |S_in|={len(S_in)}")
# This is still Sidon (subset of Singer)
# Sidon since for any sums collision (a+b=c+d), differences would be equal: a-c = d-b
# and as elements of Singer, (a-c) and (d-b) being equal mod M with all in [0, M-1] means a-c = d-b as integers.
# But Sidon mod M means {a-c} all distinct, so a-c = d-b implies (a,b)=(c,d) or (a,c)=(d,b). OK.

# Augment: try to add elements c in [0, N] \ S_in
sums = np.zeros(2*N+2, dtype=bool)
in_S = np.zeros(N+1, dtype=bool)
S_arr = np.array(S_in, dtype=np.int64)
in_S[S_arr] = True
print("Building initial sumset...")
t0 = time.time()
# Vectorized: for each pair (i, j) with i<=j
for i in range(len(S_in)):
    js = S_arr[i:] + S_arr[i]
    sums[js] = True
print(f"  Sumset built in {time.time()-t0:.1f}s")

# Verify sidon
print("Verifying Sidon...")
# Count: should have exactly C(n+1, 2) distinct sums
n = len(S_in)
expected = n*(n+1)//2
actual = int(sums.sum())
print(f"  Expected {expected} distinct sums, got {actual}: {'OK' if expected==actual else 'MISMATCH'}")

if expected != actual:
    print("  Singer restricted NOT Sidon!! Investigating...")
    sys.exit(1)

# Now greedy augment
print(f"\nGreedy augment in [0, {N}]:")
candidates = np.where(~in_S)[0]
rng = np.random.default_rng(0)
rng.shuffle(candidates)
print(f"  {len(candidates)} candidates")

t0 = time.time()
added = 0
for c in candidates:
    if 2*c <= 2*N and sums[2*c]: continue
    ns = S_arr + c
    valid = ns <= 2*N+1
    ns_v = ns[valid]
    if np.any(sums[ns_v]): continue
    # Accept
    sums[ns_v] = True
    if 2*c <= 2*N+1: sums[2*c] = True
    in_S[c] = True
    S_arr = np.append(S_arr, c)
    added += 1
    if added % 5 == 0:
        print(f"    added {added}, |S|={len(S_arr)}, time={time.time()-t0:.1f}s")

print(f"\nFINAL: |S|={len(S_arr)}, Lindstrom={Lb:.2f}, gap={Lb-len(S_arr):.2f}")
if len(S_arr) > Lb:
    print(f"*** EXCEEDS LINDSTROM ***")
    S_final = sorted(S_arr.tolist())
    print(f"Sidon set: first 20 = {S_final[:20]}")
    print(f"           last 5  = {S_final[-5:]}")
