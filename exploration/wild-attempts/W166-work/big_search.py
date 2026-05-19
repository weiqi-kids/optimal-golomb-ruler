"""
W166: Aggressive Sidon search at N = 10^5, 10^6.

Uses numpy bitmap for the sumset (fast O(N) per add).
Greedy expansion + simulated annealing swap moves.
"""
import sys, time, math, random
import numpy as np
sys.path.insert(0, '.')
from singer_fast import singer_set_prime_fast

def lindstrom(N): return math.sqrt(N) + N**0.25 + 1

class SidonBitmap:
    """Maintain Sidon set S in [0, N] with fast sumset bitmap (size 2N+1)."""
    __slots__ = ('N', 'S', 'sums', 'Sarr')
    def __init__(self, N):
        self.N = N
        self.S = []
        self.Sarr = np.zeros(N+1, dtype=bool)  # membership
        self.sums = np.zeros(2*N+1, dtype=bool)  # bit for each possible sum a+b
    def can_add(self, c):
        """Check if adding c preserves Sidon property."""
        if c < 0 or c > self.N: return False
        if self.Sarr[c]: return False
        if self.sums[2*c]: return False
        # Check c+x not in sums for any x in S, AND no internal collision (c+x = c+y impossible for x != y, ok)
        # But c+x might equal c+y for distinct x,y? No, since x!=y. OK.
        # But we also need c+x to be distinct from each other - it is since x distinct.
        # And c+x not in current sums.
        for x in self.S:
            if self.sums[c + x]:
                return False
        return True
    def add(self, c):
        """Add c assuming can_add returned True."""
        for x in self.S:
            self.sums[c + x] = True
        self.sums[2*c] = True
        self.S.append(c)
        self.Sarr[c] = True
    def remove(self, c):
        """Remove c from S."""
        # Recompute sumset: easiest is to mark all sums involving c as False
        # But other pairs may also produce same sum! So we need to recompute.
        # Cheaper: O(|S|^2) recompute from scratch.
        self.S.remove(c)
        self.Sarr[c] = False
        # Recompute sums
        self.sums.fill(False)
        for i in range(len(self.S)):
            for j in range(i, len(self.S)):
                self.sums[self.S[i] + self.S[j]] = True

def greedy_random(N, seed=0, init=None, candidates=None):
    """Greedy Sidon construction by random ordering."""
    rng = random.Random(seed)
    sb = SidonBitmap(N)
    if init:
        for c in init:
            assert sb.can_add(c), f"Init element {c} not consistent"
            sb.add(c)
    if candidates is None:
        candidates = list(range(N+1))
    cs = [c for c in candidates if not sb.Sarr[c]]
    rng.shuffle(cs)
    for c in cs:
        if sb.can_add(c):
            sb.add(c)
    return sorted(sb.S)

def greedy_smart(N, seed=0, init=None):
    """Greedy with sorted candidate order (try low/high alternating)."""
    rng = random.Random(seed)
    sb = SidonBitmap(N)
    if init:
        for c in init:
            assert sb.can_add(c)
            sb.add(c)
    # Choose insertion order: alternating low and high
    candidates = list(range(N+1))
    # Bias toward extremes? Or random?
    # Heuristic: many Sidon constructions favor edges. Try sorted-by-distance-from-center.
    center = N/2
    cs_sorted = sorted([c for c in candidates if not sb.Sarr[c]], key=lambda c: -abs(c - center))
    for c in cs_sorted:
        if sb.can_add(c):
            sb.add(c)
    return sorted(sb.S)

def multistart_greedy(N, num_trials=20, init=None, time_limit=60):
    """Try many random orderings, return best."""
    best = []
    t0 = time.time()
    for tr in range(num_trials):
        if time.time() - t0 > time_limit: break
        S = greedy_random(N, seed=tr, init=init)
        if len(S) > len(best):
            best = S
            print(f"  Trial {tr}: |S|={len(S)} (NEW BEST)")
    return best

def sa_swap(S, N, max_iter=5000, T0=2.0, T_end=0.01, seed=0):
    """Simulated annealing: try to grow S by swap+grow moves.

    State: current Sidon set S.
    Move: remove k random elements, then greedy add as many as possible.
    Accept if |S'| > |S|, or with prob exp((|S'|-|S|)/T).
    """
    rng = random.Random(seed)
    S = sorted(S)
    best = list(S)
    sb = SidonBitmap(N)
    for c in S: sb.add(c)
    T = T0
    for it in range(max_iter):
        # Pick k = 1, 2, or 3
        k = rng.choices([1, 2, 3], weights=[60, 30, 10])[0]
        if len(sb.S) < k: continue
        removed = rng.sample(list(sb.S), k)
        # Remove them
        for c in removed:
            sb.S.remove(c)
            sb.Sarr[c] = False
        # Recompute sums
        sb.sums.fill(False)
        for i in range(len(sb.S)):
            for j in range(i, len(sb.S)):
                sb.sums[sb.S[i] + sb.S[j]] = True
        # Greedy refill
        cs = list(range(N+1))
        rng.shuffle(cs)
        for c in cs:
            if sb.can_add(c):
                sb.add(c)
        if len(sb.S) > len(best):
            best = sorted(sb.S)
            print(f"  SA it {it}: |S|={len(sb.S)} (BEST), T={T:.3f}")
        # Cooling
        T = T0 * (T_end/T0)**(it / max_iter)
    return best

def run_at_N(N, q_for_singer=None, multistart=20, sa_iter=2000, time_limit=180):
    """Run full pipeline at N."""
    Lb = lindstrom(N)
    print(f"\n=== N = {N}, Lindstrom = {Lb:.2f} ===")
    init = None
    if q_for_singer:
        t0 = time.time()
        try:
            S_singer, M = singer_set_prime_fast(q_for_singer)
            print(f"  Singer at q={q_for_singer}: M={M}, |S|={len(S_singer)}, built in {time.time()-t0:.1f}s")
            if M-1 > N:
                # Restrict
                init = [s for s in S_singer if s <= N]
            else:
                init = list(S_singer)
            print(f"  Using Singer seed: |init|={len(init)}, max(init)={max(init)}")
        except Exception as e:
            print(f"  Singer build failed: {e}")
    t0 = time.time()
    best = multistart_greedy(N, num_trials=multistart, init=init, time_limit=time_limit/3)
    print(f"  After multistart: |S|={len(best)}, time={time.time()-t0:.1f}s, gap={Lb-len(best):.2f}")
    # SA on top
    if sa_iter > 0 and time.time()-t0 < time_limit:
        t1 = time.time()
        best_sa = sa_swap(best, N, max_iter=sa_iter, seed=99)
        print(f"  After SA: |S|={len(best_sa)}, time={time.time()-t1:.1f}s, gap={Lb-len(best_sa):.2f}")
        if len(best_sa) > len(best): best = best_sa
    print(f"  FINAL: |S|={len(best)}, Lindstrom={Lb:.2f}, gap={Lb-len(best):.2f}, {'EXCEEDS!' if len(best) > Lb else 'within bound'}")
    return best, Lb

if __name__ == "__main__":
    # Test at moderate N first
    print("### Small-scale tests ###")
    run_at_N(1000, multistart=10, sa_iter=500, time_limit=30)
    run_at_N(10000, q_for_singer=97, multistart=5, sa_iter=200, time_limit=60)
