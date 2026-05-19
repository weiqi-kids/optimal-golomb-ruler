"""
W166: Try better strategies at N = 10^6.

Strategy 1: Build Singer at q ~ 1000 (huge cost ~1e9 ops in Singer build, but worth it).
  q=997 prime, M = 994013. Singer gives |S|=998 at N=994012.
  At N=10^6, sqrt(N)=1000, Lindstrom=1032.62.
  If Singer at q=997 gives |S|=998, gap to Lindstrom = 34.6.
  Just need to add 35 more elements in [0, 10^6].
  But the elements above M (i.e., in [M, 10^6] = [994013, 10^6]) are limited (~6000 candidates).
  Probably won't find 35 augmenting elements that satisfy Sidon.

Strategy 2: Use Singer at q=1009 (prime), M = 1019099 > 10^6. Restrict to [0, 10^6]:
  |S| <= 1010, but typically slightly less due to restriction.

Strategy 3: For N = 10^7, use Singer at q=3163 (prime, sqrt(10^7) ~ 3162).
  Lindstrom(10^7) = 3163.5 + 56.2 + 1 = 3220.7. (Note: not 3164 as in mission)
  Wait, let me recompute: sqrt(10^7) = 3162.28, (10^7)^(1/4) = 56.23, so Lindstrom = 3219.5.

Strategy 4: Pure greedy at very small q + huge N. We saw this gives gap ~ 700 at N=10^6.

KEY INSIGHT: Singer with q ~ sqrt(N) is the optimal strategy. We need
to build Singer at large q. Let me try q=1009.
"""
import sys, time, math, random
import numpy as np
sys.path.insert(0, '.')
from singer_fast import singer_set_prime_fast

def lindstrom(N): return math.sqrt(N) + N**0.25 + 1

def build_singer_and_test(q, verbose=True):
    """Build Singer at q, verify Sidon, report stats."""
    t0 = time.time()
    print(f"Building Singer at q={q} (this may take ~{(q/200)**3 * 5:.0f}s)...")
    S, M = singer_set_prime_fast(q)
    print(f"  Done in {time.time()-t0:.1f}s: M={M}, |S|={len(S)}, max(S)={max(S)}")

    # Verify integer Sidon (since S in [0, M-1] and Sidon mod M, must be Sidon as integers)
    # All sums a+b are in [0, 2M-2]. Two sums equal as integers => equal mod M.
    # But Singer is Sidon mod M, so sums equal mod M iff (a,b) = (c,d) or (d,c).
    # As integers? a+b = c+d AND a+b mod M = c+d mod M same. So equal as integers implies (a,b)=(c,d).
    # Hence Singer is Sidon as integers. Verify a small subset to be sure.
    if q < 100:
        sums = set()
        for i in range(len(S)):
            for j in range(i, len(S)):
                s = S[i] + S[j]
                assert s not in sums, f"Sum collision at {s}"
                sums.add(s)
        print(f"  Integer Sidon verified for q={q}")
    Lb_M = lindstrom(M-1)
    print(f"  At N=M-1={M-1}: Lindstrom={Lb_M:.2f}, |S|-bound={len(S)-Lb_M:.2f}")
    return S, M

def greedy_extend(S_init, N, time_limit=300, seed=0, verbose=True):
    """Given Sidon S_init in [0, N], greedily add as many elements as possible."""
    rng = np.random.default_rng(seed)
    sums = np.zeros(2*N+2, dtype=bool)
    in_S = np.zeros(N+1, dtype=bool)
    S = sorted(S_init)
    S_arr = np.array(S, dtype=np.int64)
    in_S[S_arr] = True
    # Build sumset
    for i in range(len(S)):
        for j in range(i, len(S)):
            sums[S[i]+S[j]] = True

    candidates = np.arange(N+1)
    rng.shuffle(candidates)

    t0 = time.time()
    added = 0
    for c in candidates:
        if time.time() - t0 > time_limit:
            if verbose: print(f"  Time limit hit at |S|={len(S)}")
            break
        if in_S[c]: continue
        c = int(c)
        if 2*c <= 2*N and sums[2*c]: continue
        # Vector check: S_arr + c
        ns = S_arr + c
        # Filter ns <= 2N+1
        valid_mask = ns <= 2*N+1
        if not valid_mask.all():
            ns = ns[valid_mask]
        if len(ns) > 0 and np.any(sums[ns]):
            continue
        # Accept c
        sums[S_arr + c] = True  # full vector (some may exceed but that's OK as bitmap is large)
        if 2*c <= 2*N+1: sums[2*c] = True
        in_S[c] = True
        S.append(c)
        S_arr = np.append(S_arr, c)
        added += 1
        if added % 50 == 0 and verbose:
            print(f"    |S|={len(S)} after {time.time()-t0:.1f}s")
    return sorted(S)

if __name__ == "__main__":
    # Build Singer at q=503 (~ 30s) -- M = 253009
    # That's not big enough for N=10^6. Let's try q=503 first as a feasibility test.
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 503
    N_test = int(sys.argv[2]) if len(sys.argv) > 2 else 1000000

    S, M = build_singer_and_test(q)

    # If M-1 >= N_test, restrict Singer to [0, N_test].
    if M-1 >= N_test:
        S_in = [s for s in S if s <= N_test]
        print(f"\nRestricting Singer to [0, {N_test}]: |S_in|={len(S_in)}")
    else:
        S_in = list(S)
        print(f"\nSinger fits within [0, {M-1}], using all of S, then trying to augment in [{M}, {N_test}]")

    Lb = lindstrom(N_test)
    print(f"At N={N_test}: Lindstrom={Lb:.2f}, Singer init |S|={len(S_in)}, gap={Lb-len(S_in):.2f}")

    # Augment in [0, N_test]
    print("\nGreedy extension:")
    S_ext = greedy_extend(S_in, N_test, time_limit=200, seed=0)
    print(f"After greedy: |S|={len(S_ext)}, gap={Lb-len(S_ext):.2f}")

    if len(S_ext) > Lb:
        print("\n*** EXCEEDS LINDSTROM ***")
        print(f"Sidon set of size {len(S_ext)} in [0, {N_test}]:")
        print(S_ext[:50], "...", S_ext[-20:])
