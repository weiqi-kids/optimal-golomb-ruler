"""
W143 — Direct constructive attempt to refute Lindstroem's upper bound.

Lindstroem (1969): max Sidon subset of [1,N] has size <= sqrt(N) + N^(1/4) + 1.
We try to find counterexamples by:
  (A) Singer-difference-set seed + greedy extension + simulated annealing
  (B) Random restart greedy with smart tiebreak
  (C) Local search: try to add a point by removing one
"""

import random, math, time, sys, json
from collections import defaultdict

random.seed(20260516)

def lindstrom(N):
    return math.sqrt(N) + N**0.25 + 1

# -------- Sidon validity helpers --------
def diff_multiset(S):
    """Return dict {d: count} of positive differences |a-b|, a!=b in S."""
    d = defaultdict(int)
    L = list(S)
    for i in range(len(L)):
        for j in range(i+1, len(L)):
            d[L[j]-L[i]] += 1
    return d

def is_sidon(S):
    d = set()
    L = sorted(S)
    for i in range(len(L)):
        for j in range(i+1, len(L)):
            x = L[j]-L[i]
            if x in d:
                return False
            d.add(x)
    return True

class SidonState:
    """Maintain set S and difference multiset incrementally."""
    def __init__(self, N):
        self.N = N
        self.S = set()
        self.diffs = defaultdict(int)   # positive diff -> count
    def can_add(self, x):
        if x in self.S or x < 1 or x > self.N: return False
        for y in self.S:
            d = abs(x-y)
            if self.diffs.get(d,0) >= 1:
                return False
        return True
    def add(self, x):
        for y in self.S:
            self.diffs[abs(x-y)] += 1
        self.S.add(x)
    def remove(self, x):
        if x not in self.S: return
        self.S.remove(x)
        for y in self.S:
            d = abs(x-y)
            self.diffs[d] -= 1
            if self.diffs[d] == 0: del self.diffs[d]
    def conflict_count_if_add(self, x):
        """How many diff-collisions would adding x cause?"""
        if x in self.S or x < 1 or x > self.N: return 10**9
        c = 0
        seen = set()
        for y in self.S:
            d = abs(x-y)
            if d in seen: c += 1
            else: seen.add(d)
            if self.diffs.get(d,0) >= 1: c += 1
        return c

# -------- Singer construction (works when q = prime power, gives Sidon in Z_{q^2+q+1}) --------
def primes_upto(n):
    sieve = [True]*(n+1)
    sieve[0]=sieve[1]=False
    for i in range(2,int(n**0.5)+1):
        if sieve[i]:
            for j in range(i*i,n+1,i): sieve[j]=False
    return [i for i,b in enumerate(sieve) if b]

def singer_perfect_diff_set(q):
    """
    Use a primitive polynomial over GF(q) to construct a perfect difference set
    of size q+1 in Z_{q^2+q+1}. Implementation for q prime.
    """
    # Construct GF(q^3) as GF(q)[x]/(f(x)) with f irreducible cubic.
    # We try irreducible f and use generator g of GF(q^3)^*.
    # Then D = {i : g^i  has its 'top coefficient' (degree-2) = 0 } ... up to scaling
    # We'll use the concrete approach: find primitive polynomial, compute log-table,
    # and pick the elements lying in GF(q)[x] of degree <2.
    p = q  # only handle prime q for simplicity
    # find irreducible cubic over GF(p)
    def is_irred_cubic(c):
        # cubic x^3 + c[2]x^2 + c[1]x + c[0]; irreducible iff no root mod p
        for a in range(p):
            v = (a*a*a + c[2]*a*a + c[1]*a + c[0]) % p
            if v % p == 0: return False
        return True
    chosen = None
    for c0 in range(1,p):
        for c1 in range(p):
            for c2 in range(p):
                if is_irred_cubic((c0,c1,c2)):
                    chosen = (c0,c1,c2); break
            if chosen: break
        if chosen: break
    c0,c1,c2 = chosen
    # multiplication in GF(p)[x]/(x^3 + c2 x^2 + c1 x + c0)
    def mul(a,b):
        # a,b are 3-tuples
        r = [0,0,0,0,0]
        for i in range(3):
            for j in range(3):
                r[i+j] = (r[i+j] + a[i]*b[j]) % p
        # reduce r[4], r[3] using x^3 = -c2 x^2 - c1 x - c0
        for k in (4,3):
            if r[k]:
                # x^k = x^(k-3) * x^3
                coef = r[k]; r[k] = 0
                r[k-3] = (r[k-3] - coef*c0) % p
                r[k-2] = (r[k-2] - coef*c1) % p
                r[k-1] = (r[k-1] - coef*c2) % p
        return (r[0]%p, r[1]%p, r[2]%p)
    # Find primitive element by testing x (the residue of X)
    order = p**3 - 1
    candidates = [(0,1,0),(1,1,0),(0,0,1),(1,0,1),(2,1,0),(1,1,1)]
    primitive = None
    for g in candidates:
        # check order: g^k != 1 for k = order/r, r prime divisor
        from math import gcd
        # naive: factor order
        def factor(n):
            fs=[]; d=2
            while d*d<=n:
                while n%d==0: fs.append(d); n//=d
                d+=1
            if n>1: fs.append(n)
            return set(fs)
        ok = True
        for r in factor(order):
            e = order//r
            v = (1,0,0)
            base = g
            ee = e
            while ee:
                if ee&1: v = mul(v, base)
                base = mul(base, base)
                ee >>= 1
            if v == (1,0,0): ok=False; break
        if ok: primitive = g; break
    if primitive is None: return None
    # log table
    table = {}
    v = (1,0,0)
    for i in range(order):
        table[v] = i
        v = mul(v, primitive)
    # Singer difference set: take logs of nonzero elements of "hyperplane" = elements with last coord 0
    # The classical construction: take {log_g(a + b x): a,b in GF(p), not both zero} mod (p^2+p+1)
    M = p*p + p + 1
    D = set()
    for a in range(p):
        for b in range(p):
            if a==0 and b==0: continue
            elt = (a, b, 0)
            D.add(table[elt] % M)
    return sorted(D), M

# -------- Search strategies --------

def greedy_random(N, trials=1, seed=None):
    """Greedy: shuffle candidates, add if compatible."""
    if seed is not None: random.seed(seed)
    best = []
    for _ in range(trials):
        state = SidonState(N)
        order = list(range(1, N+1))
        random.shuffle(order)
        for x in order:
            if state.can_add(x):
                state.add(x)
        if len(state.S) > len(best):
            best = sorted(state.S)
    return best

def greedy_dense(N, start=None):
    """Greedy in increasing order — basically gives the 'B_2-greedy' Mian-Chowla-like sequence in [1,N]."""
    state = SidonState(N)
    if start is None: start = []
    for x in start:
        if state.can_add(x): state.add(x)
    for x in range(1, N+1):
        if state.can_add(x):
            state.add(x)
    return sorted(state.S)

def simulated_annealing(N, init=None, steps=50000, T0=2.0, Tend=0.01):
    """
    State: a (not-necessarily-Sidon) subset S of [1,N], with penalty = # repeated diffs.
    Goal: maximize |S| - lambda * penalty.
    Moves: add/remove/swap a random element.
    """
    if init is None:
        init = greedy_dense(N)
    S = set(init)
    diffs = defaultdict(int)
    for a in S:
        for b in S:
            if a<b: diffs[b-a] += 1
    def penalty(diffs):
        return sum(c-1 for c in diffs.values() if c>1)
    lam = 5.0  # heavy penalty
    best = (len(S) - lam*penalty(diffs), set(S))
    cur_pen = penalty(diffs)
    T = T0
    cool = (Tend/T0)**(1.0/steps)
    for step in range(steps):
        T *= cool
        move = random.choice(['add','remove','swap','swap','add'])
        if move == 'add':
            x = random.randint(1, N)
            if x in S: continue
            new_collisions = 0
            for y in S:
                d = abs(x-y)
                new_collisions += diffs.get(d,0)
            dE = -1 + lam * new_collisions  # energy = -|S| + lam*pen
            if dE < 0 or random.random() < math.exp(-dE/T):
                for y in S:
                    diffs[abs(x-y)] += 1
                S.add(x)
                cur_pen += new_collisions
        elif move == 'remove':
            if not S: continue
            x = random.choice(list(S))
            removed_collisions = 0
            for y in S:
                if y==x: continue
                d = abs(x-y)
                removed_collisions += diffs[d]-1  # collisions x participates in
            # actually simpler: compute pen before & after
            old_pen = cur_pen
            for y in S:
                if y==x: continue
                d = abs(x-y)
                diffs[d] -= 1
                if diffs[d]==0: del diffs[d]
            S.remove(x)
            new_pen = penalty(diffs)
            dE = +1 + lam*(new_pen - old_pen)
            if dE < 0 or random.random() < math.exp(-dE/T):
                cur_pen = new_pen
            else:
                # undo
                S.add(x)
                for y in S:
                    if y==x: continue
                    diffs[abs(x-y)] += 1
                cur_pen = old_pen
        else:  # swap
            if not S: continue
            x_out = random.choice(list(S))
            x_in = random.randint(1, N)
            if x_in in S: continue
            old_pen = cur_pen
            for y in S:
                if y==x_out: continue
                d = abs(x_out-y); diffs[d]-=1
                if diffs[d]==0: del diffs[d]
            S.remove(x_out)
            for y in S:
                diffs[abs(x_in-y)] += 1
            S.add(x_in)
            new_pen = penalty(diffs)
            dE = lam*(new_pen - old_pen)
            if dE < 0 or random.random() < math.exp(-dE/T):
                cur_pen = new_pen
            else:
                S.remove(x_in)
                for y in S:
                    d = abs(x_in-y); diffs[d]-=1
                    if diffs[d]==0: del diffs[d]
                S.add(x_out)
                for y in S:
                    if y==x_out: continue
                    diffs[abs(x_out-y)] += 1
                cur_pen = old_pen
        # track best Sidon (penalty=0)
        if cur_pen == 0 and len(S) > best[0]:
            best = (len(S), set(S))
    if cur_pen == 0:
        if len(S) > (best[0] if isinstance(best[0],int) else 0):
            best = (len(S), set(S))
    return sorted(best[1]) if isinstance(best[1], set) else []

def local_search_expand(N, init, time_limit=30):
    """
    Given a Sidon set init, try to expand by 1:
      For each x in [1,N]\\S, if x conflicts with subset C(x) of S of size k,
      attempt to remove C(x) and add x, then greedily refill.
    """
    best = sorted(init)
    t0 = time.time()
    improved = True
    while improved and time.time()-t0 < time_limit:
        improved = False
        S = set(best)
        state = SidonState(N)
        for x in S: state.add(x)
        # build collision sets
        candidates = list(range(1,N+1))
        random.shuffle(candidates)
        for x in candidates:
            if x in S: continue
            # find which y in S would conflict with x (diff already used)
            conflicts = []
            seen_d = {}
            for y in S:
                d = abs(x-y)
                if d in seen_d:
                    conflicts.append(y); conflicts.append(seen_d[d])
                else:
                    seen_d[d] = y
                # also check if d already exists from other pairs in S
                # (diff multiplicity in current S)
            # smarter: diff d created by (x,y) collides if ANY pair (a,b) in S has |a-b|=d
            # We need to find a set R of S to remove so that x can be added and S still Sidon.
            # Try small R only.
            from collections import defaultdict as dd
            diff_pairs = dd(list)
            for y in S:
                diff_pairs[abs(x-y)].append(y)
            # current diffs in S
            cur_diffs = state.diffs
            # offending y's: those producing diff d already in cur_diffs OR duplicated within new diffs
            offenders_by_diff = dd(list)
            for y in S:
                d = abs(x-y)
                if cur_diffs.get(d,0) >= 1 or len(diff_pairs[d])>1:
                    offenders_by_diff[d].append(y)
            # To clear, need to remove enough y's so that each diff d (from x to remaining S) is unique
            # and not already in S-diffs (after removal).
            # This is set-cover-ish; we try greedy: pick the y appearing in most offending diffs.
            R = set()
            S_test = set(S)
            ok = True
            # iterative
            for _ in range(5):  # at most remove 5
                # find a problematic diff
                bad = []
                test_diffs = dd(int)
                for a in S_test:
                    for b in S_test:
                        if a<b: test_diffs[b-a] += 1
                # check diffs from x to S_test
                bad_y = None
                seen = set()
                for y in S_test:
                    d = abs(x-y)
                    if test_diffs.get(d,0) >= 1 or d in seen:
                        bad_y = y
                        break
                    seen.add(d)
                if bad_y is None:
                    break
                R.add(bad_y); S_test.discard(bad_y)
            else:
                ok = False
            if not ok or not S_test: continue
            # verify
            new_S = S_test | {x}
            if not is_sidon(new_S): continue
            if len(new_S) > len(best):
                best = sorted(new_S)
                improved = True
                # try greedy refill on top
                st = SidonState(N)
                for v in best: st.add(v)
                for v in range(1,N+1):
                    if st.can_add(v): st.add(v)
                if len(st.S) > len(best) and is_sidon(st.S):
                    best = sorted(st.S)
                break
    return best

# -------- Run experiments --------

def run_for_N(N, sa_steps=80000, greedy_trials=200, time_budget=60):
    t0 = time.time()
    results = {}
    # 1) random-greedy multi-start
    best_g = []
    for s in range(greedy_trials):
        if time.time()-t0 > time_budget*0.3: break
        S = greedy_random(N, trials=1, seed=s+1)
        if len(S) > len(best_g): best_g = S
    results['greedy_random'] = best_g
    # 2) plain greedy from 1
    S_dense = greedy_dense(N)
    results['greedy_dense'] = S_dense
    # 3) Singer seed where possible
    singer_results = []
    for q in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]:
        res = singer_perfect_diff_set(q)
        if res is None: continue
        D, M = res
        if D is None: continue
        # try translates and check those that fit in [1,N]
        # D is in Z_M as 0..M-1; we want D+1 to be in [1,N], so we want M <= N (approximately)
        if M > N+1: continue
        # try multiple shifts/dilations
        for shift in range(0, max(1, N-M+1), max(1,(N-M+1)//5+1) ):
            T = sorted([d+1+shift for d in D])
            if max(T) > N: continue
            if is_sidon(T):
                # extend greedily
                st = SidonState(N)
                for v in T: st.add(v)
                for v in range(1,N+1):
                    if st.can_add(v): st.add(v)
                singer_results.append((q, len(st.S), sorted(st.S)))
                break
    singer_results.sort(key=lambda r: -r[1])
    results['singer_extended'] = singer_results[:3]
    # 4) simulated annealing starting from best so far
    candidates = [best_g, S_dense]
    if singer_results: candidates.append(singer_results[0][2])
    seed_best = max(candidates, key=len)
    if time.time()-t0 < time_budget:
        sa_steps_adj = max(5000, int(sa_steps * (time_budget - (time.time()-t0))/time_budget))
        sa_out = simulated_annealing(N, init=seed_best, steps=sa_steps_adj)
        results['sa'] = sa_out
    else:
        results['sa'] = seed_best
    # 5) local expand
    cur_best = max([best_g, S_dense, results['sa']] + [r[2] for r in singer_results[:1]], key=len)
    if time.time()-t0 < time_budget:
        exp = local_search_expand(N, cur_best, time_limit=max(2, time_budget - (time.time()-t0)))
        results['expanded'] = exp
    else:
        results['expanded'] = cur_best
    results['best'] = max(results['greedy_random'], results['greedy_dense'],
                          results['sa'], results['expanded'],
                          *[r[2] for r in singer_results[:1]] if singer_results else [],
                          key=len)
    results['N'] = N
    results['lindstrom'] = lindstrom(N)
    results['time'] = time.time()-t0
    return results

if __name__ == '__main__':
    Ns = [100, 200, 500, 1000, 2000, 5000, 10000]
    out = {}
    for N in Ns:
        budget = 45 if N <= 1000 else (60 if N <= 5000 else 90)
        print(f"\n=== N = {N} (Lindstroem bound = {lindstrom(N):.3f}) ===", flush=True)
        r = run_for_N(N, sa_steps=60000, greedy_trials=400 if N<=1000 else 80, time_budget=budget)
        print(f"  greedy_random: {len(r['greedy_random'])}")
        print(f"  greedy_dense : {len(r['greedy_dense'])}")
        for q,sz,_ in r['singer_extended']:
            print(f"  singer q={q}: {sz}")
        print(f"  sa           : {len(r['sa'])}")
        print(f"  expanded     : {len(r['expanded'])}")
        print(f"  >>> BEST     : {len(r['best'])} vs Lindstroem {lindstrom(N):.3f}")
        if len(r['best']) > lindstrom(N):
            print(f"  *** POTENTIAL REFUTATION at N={N}: |S|={len(r['best'])} > {lindstrom(N):.3f}")
            print(f"  S = {r['best']}")
            # verify
            print(f"  Sidon check: {is_sidon(set(r['best']))}")
        out[N] = {
            'best_size': len(r['best']),
            'lindstrom': r['lindstrom'],
            'best_set': r['best'],
            'time': r['time'],
            'gap_to_lindstrom': lindstrom(N) - len(r['best']),
        }
    with open('/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W143-work/results.json','w') as f:
        json.dump({str(k):{kk:vv for kk,vv in v.items() if kk!='best_set'} for k,v in out.items()}, f, indent=2)
    with open('/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W143-work/best_sets.json','w') as f:
        json.dump({str(k):v['best_set'] for k,v in out.items()}, f)
    print("\n\nSUMMARY:")
    print(f"{'N':>8} {'|S|':>6} {'Lindstroem':>14} {'gap':>8}")
    for N in Ns:
        print(f"{N:>8} {out[N]['best_size']:>6} {out[N]['lindstrom']:>14.3f} {out[N]['gap_to_lindstrom']:>+8.3f}")
