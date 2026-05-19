"""
Path-tower entropy comparison: SINGER perfect difference set (PDS) vs
INTEGER (non-cyclic) Sidon set of same size in [0, N-1].

KEY: We use SIGNED integer differences (not mod N), because in the
attacker scenario, S sits in [1, N] and is Sidon in the integers, not
cyclic. The path differences live in Z^m. mu_m is supported on
{-N+1, ..., N-1}^m.
"""
import itertools, math, random
from collections import Counter
from singer2 import singer_set

def shannon(c):
    t = sum(c.values()); H = 0.0
    for v in c.values():
        p = v / t
        if p > 0: H -= p * math.log(p)
    return H

def is_integer_sidon(S):
    d = []
    for a, b in itertools.combinations(S, 2):
        d.append(b - a)
    return len(set(d)) == len(d)

def random_integer_sidon(N, k, max_tries=20000):
    """Random Sidon set in [0, N-1] of size k - integer Sidon, no wraparound."""
    for trial in range(max_tries):
        S = []
        diffs = set()
        candidates = list(range(N))
        random.shuffle(candidates)
        for x in candidates:
            ok = True
            new_d = set()
            for y in S:
                d = abs(x-y)
                if d in diffs or d in new_d:
                    ok = False; break
                new_d.add(d)
            if ok:
                S.append(x)
                diffs.update(new_d)
                if len(S) == k:
                    return sorted(S)
    return None

def path_entropy_int(S, m):
    """H_m(S) over Z (integer signed differences)."""
    counter = Counter()
    for path in itertools.product(S, repeat=m+1):
        diff = tuple(path[j+1] - path[j] for j in range(m))
        counter[diff] += 1
    return shannon(counter), counter

def path_entropy_mod(S, m, N):
    counter = Counter()
    for path in itertools.product(S, repeat=m+1):
        diff = tuple((path[j+1] - path[j]) % N for j in range(m))
        counter[diff] += 1
    return shannon(counter), counter

def report(S, label, m_max=4, N_mod=None):
    k = len(S)
    print(f"\n--- {label}: |S|={k}, max(S)={max(S)} ---")
    print(f"  S = {S}")
    for m in range(1, m_max+1):
        if k**(m+1) > 5_000_000:
            print(f"  m={m}: skipped (paths={k**(m+1)})")
            continue
        H_int, cnt_int = path_entropy_int(S, m)
        line = f"  m={m}: H_int={H_int:.5f} | |supp_int|={len(cnt_int)}"
        if N_mod is not None:
            H_mod, cnt_mod = path_entropy_mod(S, m, N_mod)
            line += f" | H_mod={H_mod:.5f} | |supp_mod|={len(cnt_mod)}"
        print(line)
    return None

if __name__ == "__main__":
    random.seed(101)
    # Singer in [0, N-1] (lifted, NOT mod-treated)
    for q in [3,5,7,11]:
        N = q*q+q+1
        S_singer = singer_set(q)
        print(f"\n========== Singer q={q}, N={N} (treated as INTEGER set) ==========")
        report(S_singer, f"Singer q={q}", m_max=3, N_mod=N)

    print("\n\n========== Integer Sidon (in [0, N-1]) of same size as Singer ==========")
    for q in [3,5,7,11]:
        N = q*q+q+1
        k = q+1
        print(f"\n--- q={q}, N={N}, target k={k} ---")
        for trial in range(8):
            S = random_integer_sidon(N, k)
            if S is None:
                print(f"  trial {trial}: FAILED")
                continue
            report(S, f"IntSidon q={q} trial {trial}", m_max=3, N_mod=N)
