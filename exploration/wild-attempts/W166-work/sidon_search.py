"""
W166: Aggressive Sidon search at large N to test Lindstrom bound.

Lindstrom: For Sidon S in [1, N], |S| <= sqrt(N) + N^(1/4) + 1.

Strategy:
  1. Use Singer set in Z/(q^2+q+1) as seed; lift to integers in [0, q^2+q].
     Singer gives |S| = q+1 at N = q^2 + q + 1.
     sqrt(N) ~ q + 0.5, gap to bound is ~ q^(1/2).
  2. Translate / re-window the Singer set: take Singer mod M, look at sliding window in Z
     to get extra elements that still form a Sidon set in [1, N].
  3. Aggressive greedy augmentation: try adding each candidate c, check Sidon property.
  4. Simulated annealing: swap moves to escape local maxima.
  5. Test against Lindstrom: report ratio (|S| - 1 - N^(1/4)) / sqrt(N).
"""

import sys, time, math, random
sys.path.insert(0, '.')
from singer import singer_set_prime

def is_sidon(S):
    """O(|S|^2) check"""
    n = len(S)
    sums = set()
    Slist = sorted(S)
    for i in range(n):
        for j in range(i, n):
            s = Slist[i] + Slist[j]
            if s in sums:
                return False
            sums.add(s)
    return True

def sidon_sumset(S):
    """Return set of sums a+b for a<=b in S."""
    Slist = sorted(S)
    n = len(Slist)
    sums = set()
    for i in range(n):
        for j in range(i, n):
            sums.add(Slist[i] + Slist[j])
    return sums

def lindstrom_bound(N):
    return math.sqrt(N) + N**0.25 + 1

def greedy_augment(S0, N, max_iter=None):
    """Given Sidon set S0 (list) in [0, N], greedily try to add elements c in [0, N]
    that preserve Sidon property. O(|S|^2) per check using sumset incremental.
    """
    S = sorted(set(S0))
    sums = set()
    for i in range(len(S)):
        for j in range(i, len(S)):
            sums.add(S[i]+S[j])
    # Iterate candidates in random order for diversity
    candidates = list(range(N+1))
    random.shuffle(candidates)
    added = 0
    for c in candidates:
        if c in set(S): continue
        # Check: c+s in sums or 2c in sums or c+c collides?
        # Add c: new sums are c+x for x in S, and 2c.
        new_sums = []
        ok = True
        # 2c
        if 2*c in sums:
            continue
        seen_in_new = set()
        for x in S:
            ns = c + x
            if ns in sums:
                ok = False
                break
            if ns in seen_in_new:
                ok = False
                break
            seen_in_new.add(ns)
        if not ok: continue
        # Also check 2c not in new_sums (impossible since new_sums values are c+x with x!=c)
        # Accept c
        S.append(c)
        sums.add(2*c)
        for x in list(seen_in_new):
            sums.add(x)
        added += 1
        if max_iter is not None and added >= max_iter:
            break
    return sorted(S)

def random_sidon_attempt(N, target_size, max_tries=1000, seed=0):
    """Try to build Sidon set of size target_size in [0, N] by random greedy."""
    random.seed(seed)
    best = []
    for tr in range(max_tries):
        S = []
        sums = set()
        order = list(range(N+1))
        random.shuffle(order)
        for c in order:
            ok = True
            new_sums = set()
            if 2*c in sums: continue
            for x in S:
                ns = c + x
                if ns in sums or ns in new_sums:
                    ok = False
                    break
                new_sums.add(ns)
            if ok:
                S.append(c)
                sums.add(2*c)
                sums.update(new_sums)
                if len(S) >= target_size:
                    return sorted(S)
        if len(S) > len(best):
            best = sorted(S)
    return best

def shift_window_extract(M, S_mod_M, window_start, window_end):
    """
    Given a Sidon set S_mod_M in Z/M (Singer), and a window [window_start, window_end]
    inside Z of length L = window_end - window_start, extract all integers
    in [window_start, window_end] that are in S_mod_M + k*M for some k.

    The lifted set inside the window is Sidon as a subset of integers
    IF the window length L < M (Sidon set in Z/M lifts to Sidon set in any window of length < M).
    """
    L = window_end - window_start
    if L >= M:
        raise ValueError("Window must be shorter than M for Sidon lifting")
    result = []
    # Find k such that window contains S_mod_M + k*M residues
    k_min = window_start // M - 1
    k_max = window_end // M + 1
    Sset = set(S_mod_M)
    for k in range(k_min, k_max + 1):
        for s in S_mod_M:
            v = s + k * M
            if window_start <= v <= window_end:
                result.append(v)
    return sorted(set(result))

def augment_singer_and_test(q, extra_search=True):
    """Build Singer at prime q, lift to [0, q^2+q], try to augment."""
    print(f"\n=== q = {q} (Singer base) ===")
    t0 = time.time()
    S_mod, M = singer_set_prime(q)
    print(f"  Singer mod M={M}: |S|={len(S_mod)}, time={time.time()-t0:.2f}s")

    # Method A: window inside [0, M-1] gives Sidon
    S_lift = sorted(S_mod)  # all values in [0, M-1]
    N = M - 1  # largest element
    Lb = lindstrom_bound(N)
    print(f"  Lifted to [0, {N}], |S|={len(S_lift)}, Lindstrom bound={Lb:.2f}")
    print(f"  Gap to Lindstrom: {Lb - len(S_lift):.2f}")
    # Verify Sidon
    assert is_sidon(S_lift), "Singer lift not Sidon!"

    if not extra_search:
        return S_lift, N, Lb

    # Method B: augment with extra elements in [0, N] not already in S_lift
    t0 = time.time()
    S_aug = greedy_augment(S_lift, N)
    print(f"  After greedy augment: |S|={len(S_aug)}, gain={len(S_aug)-len(S_lift)}, time={time.time()-t0:.2f}s")
    print(f"  Gap to Lindstrom: {Lb - len(S_aug):.2f}")

    # Try multiple random orderings
    best = S_aug
    for trial in range(5):
        random.seed(trial+1)
        S_try = greedy_augment(S_lift, N)
        if len(S_try) > len(best):
            best = S_try
            print(f"  Trial {trial+1}: better! |S|={len(S_try)}")
    print(f"  Best after 5 trials: |S|={len(best)}, gap={Lb-len(best):.2f}")
    return best, N, Lb

def expand_singer_window(q, N_target, num_trials=3):
    """
    Lift Singer mod M=q^2+q+1 to a window [0, N_target] where N_target >> M.
    But Sidon property requires window < M! So we cannot directly window-lift.
    Instead, we use Singer as a SEED in [0, M-1] and augment with elements
    above M, checking explicit Sidon at each step.
    """
    print(f"\n=== Window-extend Singer q={q} to N={N_target} ===")
    S_mod, M = singer_set_prime(q)
    S = sorted(S_mod)  # in [0, M-1]
    if not is_sidon(S):
        print("Singer not Sidon??")
        return S, N_target

    Lb = lindstrom_bound(N_target)
    print(f"  Singer seed |S|={len(S)}, M={M}, N_target={N_target}, Lindstrom={Lb:.2f}")
    # Build sumset
    sums = sidon_sumset(S)

    # Augment with candidates in [M, N_target]
    t0 = time.time()
    best_S = list(S)
    for trial in range(num_trials):
        random.seed(trial)
        S_cur = list(S)
        sums_cur = set(sums)
        candidates = list(range(M, N_target+1))
        random.shuffle(candidates)
        # Also include candidates in [0, M-1] that might not be in S_mod (rare but check)
        extra_low = [c for c in range(M) if c not in set(S_mod)]
        random.shuffle(extra_low)
        candidates = extra_low + candidates  # try low first, then high
        for c in candidates:
            if 2*c in sums_cur: continue
            new_sums = set()
            ok = True
            for x in S_cur:
                ns = c + x
                if ns in sums_cur or ns in new_sums:
                    ok = False
                    break
                new_sums.add(ns)
            if ok:
                S_cur.append(c)
                sums_cur.add(2*c)
                sums_cur.update(new_sums)
        if len(S_cur) > len(best_S):
            best_S = sorted(S_cur)
        print(f"  Trial {trial}: |S|={len(S_cur)}, time={time.time()-t0:.2f}s")
    Lb_final = lindstrom_bound(N_target)
    print(f"  Best |S|={len(best_S)}, Lindstrom({N_target})={Lb_final:.2f}, gap={Lb_final-len(best_S):.2f}")
    if len(best_S) > Lb_final:
        print("  *** EXCEEDS LINDSTROM! ***")
    return best_S, N_target

if __name__ == "__main__":
    # Quick test at small q
    for q in [31, 53, 97]:
        S, N, Lb = augment_singer_and_test(q, extra_search=True)
