"""
W143 phase 2 — Use Erdos-Turan and Singer + heavier search, including:
  - Erdos-Turan: B = {2*p*i + (i^2 mod p) : 0 <= i < p}, size p, max < 2p^2  (gives Sidon in [1, 2p^2])
  - Singer: size q+1, max <= q^2+q
  - For each, fit into [1,N] by choosing largest q/p and greedy extend.
  - Then SA with milder penalty + tabu list.
"""
import random, math, time, json
from collections import defaultdict
from search import (is_sidon, SidonState, singer_perfect_diff_set,
                    greedy_random, greedy_dense, simulated_annealing,
                    local_search_expand, lindstrom, primes_upto)

random.seed(20260516)

def erdos_turan(p):
    """Returns Sidon set of size p in [0, 2p^2 - 1]."""
    return sorted(set((2*p*i + (i*i) % p) for i in range(p)))

def best_singer_in_N(N):
    """Largest q (prime) such that Singer set of size q+1 fits in [1,N]."""
    best = []
    for q in [2,3,5,7,11,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311]:
        r = singer_perfect_diff_set(q)
        if r is None: continue
        D, M = r
        if M > N+1: break
        T = sorted([d+1 for d in D])  # shift into [1, M]
        if max(T) > N: continue
        if len(T) > len(best): best = T
    return best

def best_erdos_turan_in_N(N):
    """Largest prime p such that ET set fits in [1,N], i.e., 2p^2 <= N approximately."""
    best = []
    for p in primes_upto(int(math.sqrt(N/2))+5):
        S0 = erdos_turan(p)
        if max(S0) >= N: continue
        # shift to start at 1
        T = [x+1 for x in S0]
        if max(T) <= N and is_sidon(T):
            if len(T) > len(best): best = T
    return best

def greedy_extend(N, init):
    state = SidonState(N)
    for x in init: state.add(x)
    for x in range(1, N+1):
        if state.can_add(x): state.add(x)
    return sorted(state.S)

def multistart_greedy_extend(N, init, trials=50):
    """Try greedy extension with random order each time."""
    best = greedy_extend(N, init)
    for t in range(trials):
        state = SidonState(N)
        for x in init: state.add(x)
        order = list(range(1, N+1))
        random.shuffle(order)
        for x in order:
            if state.can_add(x): state.add(x)
        if len(state.S) > len(best):
            best = sorted(state.S)
    return best

def sa_mild(N, init, steps=100000, T0=3.0, Tend=0.05, lam=2.0):
    """Same as before but milder penalty and prefer add."""
    S = set(init)
    diffs = defaultdict(int)
    L = sorted(S)
    for i in range(len(L)):
        for j in range(i+1, len(L)):
            diffs[L[j]-L[i]] += 1
    def penalty_of():
        return sum(c-1 for c in diffs.values() if c>1)
    cur_pen = penalty_of()
    best_size = len(S) if cur_pen==0 else 0
    best_set = set(S) if cur_pen==0 else set()
    T = T0
    cool = (Tend/T0)**(1.0/steps)
    rnd = random.random
    rni = random.randint
    for step in range(steps):
        T *= cool
        r = rnd()
        if r < 0.55:
            # add
            x = rni(1, N)
            if x in S: continue
            new_coll = 0
            for y in S:
                d = abs(x-y)
                if diffs.get(d,0) >= 1: new_coll += diffs[d]  # adds new pair of diff d, each existing creates 1 new collision
            dE = -1 + lam * new_coll
            if dE < 0 or rnd() < math.exp(-dE/T):
                added = 0
                for y in S:
                    d = abs(x-y)
                    if diffs.get(d,0) >= 1: added += diffs[d]  # collisions from new pair
                    diffs[d] = diffs.get(d,0)+1
                S.add(x)
                cur_pen += new_coll
        elif r < 0.85:
            # remove
            if not S: continue
            x = random.choice(list(S))
            removed_coll = 0
            for y in S:
                if y==x: continue
                d = abs(x-y)
                removed_coll += diffs[d]-1
            dE = +1 - lam*removed_coll
            if dE < 0 or rnd() < math.exp(-dE/T):
                for y in S:
                    if y==x: continue
                    d = abs(x-y); diffs[d]-=1
                    if diffs[d]==0: del diffs[d]
                S.remove(x)
                cur_pen -= removed_coll
        else:
            # swap
            if not S: continue
            x_out = random.choice(list(S))
            x_in = rni(1, N)
            if x_in in S: continue
            # remove x_out
            removed_coll = 0
            for y in S:
                if y==x_out: continue
                d = abs(x_out-y); removed_coll += diffs[d]-1
                diffs[d]-=1
                if diffs[d]==0: del diffs[d]
            S.remove(x_out)
            # try add x_in
            new_coll = 0
            for y in S:
                d = abs(x_in-y)
                if diffs.get(d,0) >= 1: new_coll += diffs[d]
                diffs[d] = diffs.get(d,0)+1
            S.add(x_in)
            new_pen = cur_pen - removed_coll + new_coll
            dE = lam*(new_pen - cur_pen)
            if dE < 0 or rnd() < math.exp(-dE/T):
                cur_pen = new_pen
            else:
                # undo
                for y in S:
                    if y==x_in: continue
                    d = abs(x_in-y); diffs[d]-=1
                    if diffs[d]==0: del diffs[d]
                S.remove(x_in)
                for y in S:
                    d = abs(x_out-y); diffs[d] = diffs.get(d,0)+1
                S.add(x_out)
        if cur_pen == 0 and len(S) > best_size:
            best_size = len(S); best_set = set(S)
    return sorted(best_set) if best_set else sorted(init)

def run_N(N, budget=90):
    t0 = time.time()
    print(f"\n=== N={N}  Lindstroem={lindstrom(N):.3f} ===", flush=True)
    rec = {'N':N, 'lindstrom':lindstrom(N)}
    # ET
    et = best_erdos_turan_in_N(N)
    print(f"  ET best:        size={len(et)}, max={max(et) if et else 0}")
    # Singer
    sg = best_singer_in_N(N)
    print(f"  Singer best:    size={len(sg)}, max={max(sg) if sg else 0}")
    # extend each
    et_ext = multistart_greedy_extend(N, et, trials=50 if N<=5000 else 20) if et else []
    sg_ext = multistart_greedy_extend(N, sg, trials=50 if N<=5000 else 20) if sg else []
    print(f"  ET extended:    {len(et_ext)}")
    print(f"  Singer extended:{len(sg_ext)}")
    # also pure greedy random (no seed)
    best_rand = []
    rt0 = time.time()
    while time.time()-rt0 < min(20, budget/4):
        S = greedy_random(N, trials=1, seed=random.randint(0,10**9))
        if len(S) > len(best_rand): best_rand = S
    print(f"  rand greedy:    {len(best_rand)}")
    # best seed
    cand = max([et_ext, sg_ext, best_rand], key=len)
    # SA with mild penalty
    remain = budget - (time.time()-t0)
    if remain > 5:
        steps = min(200000, int(80000 * min(1, remain/30)))
        sa_out = sa_mild(N, cand, steps=steps)
        print(f"  SA mild:        {len(sa_out)}  (steps={steps})")
    else:
        sa_out = cand
    # local expand
    remain = budget - (time.time()-t0)
    if remain > 5:
        exp = local_search_expand(N, max([cand, sa_out], key=len), time_limit=remain)
        print(f"  local expand:   {len(exp)}")
    else:
        exp = sa_out
    cands = [et_ext, sg_ext, best_rand, sa_out, exp]
    cands = [c for c in cands if is_sidon(set(c))]
    best = max(cands, key=len) if cands else []
    rec.update({
        'et_size': len(et_ext),
        'sg_size': len(sg_ext),
        'rand_size': len(best_rand),
        'sa_size': len(sa_out),
        'exp_size': len(exp),
        'best_size': len(best),
        'gap': lindstrom(N) - len(best),
        'time': time.time()-t0,
    })
    print(f"  ===> BEST: |S|={len(best)}, Lindstroem={lindstrom(N):.3f}, gap={rec['gap']:+.3f}")
    if len(best) > lindstrom(N):
        print(f"  *** POTENTIAL REFUTATION ***")
        print(f"  S = {best}")
        rec['REFUTES_LINDSTROM'] = True
    rec['best_set'] = best
    return rec

if __name__ == '__main__':
    Ns = [100, 200, 500, 1000, 2000, 5000, 10000]
    out = {}
    for N in Ns:
        budget = 30 if N <= 500 else (45 if N <= 2000 else 80)
        r = run_N(N, budget=budget)
        out[N] = r
    with open('/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W143-work/results2.json','w') as f:
        d = {str(k):{kk:vv for kk,vv in v.items() if kk!='best_set'} for k,v in out.items()}
        json.dump(d, f, indent=2)
    with open('/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W143-work/best_sets2.json','w') as f:
        json.dump({str(k):v['best_set'] for k,v in out.items()}, f)
    print("\n\nSUMMARY:")
    print(f"{'N':>8} {'|S|':>6} {'Lindstroem':>14} {'gap':>9}")
    for N in Ns:
        print(f"{N:>8} {out[N]['best_size']:>6} {out[N]['lindstrom']:>14.3f} {out[N]['gap']:>+9.3f}")
