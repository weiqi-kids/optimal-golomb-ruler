"""Corrected cyclic Sidon sampler + entropy computation."""
import itertools, math, random
from collections import Counter
from singer2 import singer_set

def shannon_entropy(counter):
    total = sum(counter.values())
    H = 0.0
    for c in counter.values():
        p = c / total
        if p > 0:
            H -= p * math.log(p)
    return H

def is_cyclic_sidon(S, N):
    """All pair differences mod N are distinct (no repeats)."""
    diffs = []
    for a, b in itertools.permutations(S, 2):
        diffs.append((a-b) % N)
    return len(set(diffs)) == len(diffs)

def random_cyclic_sidon(N, k, max_tries=20000):
    """Greedy random Sidon subset of Z/NZ of size k - CORRECTED."""
    for trial in range(max_tries):
        S = []
        diffs = set()
        candidates = list(range(N))
        random.shuffle(candidates)
        for x in candidates:
            # Compute candidate diffs with x and ALL existing S
            cand_diffs = set()
            ok = True
            for y in S:
                d1 = (x-y) % N
                d2 = (y-x) % N
                if d1 in diffs or d2 in diffs or d1 in cand_diffs or d2 in cand_diffs:
                    ok = False; break
                if d1 == d2:  # only happens if d1 = N/2 for even N
                    ok = False; break
                cand_diffs.add(d1); cand_diffs.add(d2)
            if ok:
                # Final verification: adding x preserves Sidon
                S_new = S + [x]
                if is_cyclic_sidon(S_new, N):
                    S = S_new
                    diffs.update(cand_diffs)
                    if len(S) == k:
                        return sorted(S)
    return None

def path_entropy(S, m, N):
    """H_m(S) using all (k^(m+1)) paths over Z/NZ."""
    counter = Counter()
    for path in itertools.product(S, repeat=m+1):
        diff = tuple((path[j+1] - path[j]) % N for j in range(m))
        counter[diff] += 1
    return shannon_entropy(counter), counter

def report(S, label, N, m_max=3):
    k = len(S)
    print(f"\n--- {label}: N={N}, |S|={k} ---")
    print(f"  S = {S}")
    # check Sidon
    sid = is_cyclic_sidon(S, N)
    print(f"  cyclic Sidon: {sid}")
    for m in range(1, m_max+1):
        H, cnt = path_entropy(S, m, N)
        Hcap = math.log(len(cnt))
        # Counter for pair diffs to compute H_1
        H1, _ = path_entropy(S, 1, N)
        H_indep = m * H1
        gap = H_indep - H
        print(f"  m={m}: H={H:.5f} | log|supp|={Hcap:.5f} | m*H1={H_indep:.5f} | gap={gap:.5f}")
    return None

if __name__ == "__main__":
    random.seed(2024)
    # Singer first
    singer_results = {}
    for q in [3,5,7,11]:
        N = q*q+q+1
        S = singer_set(q)
        # already perfect difference set, hence cyclic Sidon
        print(f"\n========== Singer q={q} ==========")
        report(S, f"Singer q={q}", N)

    print(f"\n\n========== Random cyclic Sidon size q+1 in Z/{q*q+q+1} ==========")
    for q in [3,5,7]:
        N = q*q+q+1
        k = q+1
        n_trials = 20 if q <= 5 else 10
        found = []
        for t in range(n_trials):
            S = random_cyclic_sidon(N, k)
            if S is not None:
                found.append(S)
        # dedupe (cyclic translation, reflection)
        print(f"\nq={q}: found {len(found)} samples")
        for i, S in enumerate(found[:8]):
            report(S, f"RandSidon q={q} trial {i}", N)
