import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')
import math, random
from singer import singer_set
from weighted_spectral import random_sidon


def Q_q_over_translates_setpres(S, n, q):
    """Find t such that q*(S-t) = (S-t) mod n exactly.

    This is set-preservation, not just element-count.
    """
    Sset = frozenset(S)
    for t in range(n):
        St = frozenset((s - t) % n for s in S)
        qSt = frozenset((q*s) % n for s in St)
        if qSt == St:
            return True, t
    return False, None


if __name__ == "__main__":
    random.seed(2024)
    for q in [3, 5, 7]:
        n = q*q + q + 1
        k = q + 1
        S_singer = singer_set(q)
        print(f"\nq={q}, N={n}, k={k}")
        ok, t = Q_q_over_translates_setpres(S_singer, n, q)
        print(f"  Singer set-preserved under m=q? {ok} (at t={t})")
        for m in range(1, n):
            if math.gcd(m, n) != 1: continue
            ok, t = Q_q_over_translates_setpres(S_singer, n, m)
            if ok:
                pass  # print(f"   m={m} preserves Singer at t={t}")

        # check Singer's full multiplier set
        full_set = []
        for m in range(1, n):
            if math.gcd(m, n) != 1: continue
            ok, t = Q_q_over_translates_setpres(S_singer, n, m)
            if ok:
                full_set.append(m)
        print(f"  Singer multipliers preserving the set (after translation): {full_set}")

        # random sidons
        for trial in range(5):
            S = random_sidon(n, k)
            if S is None: continue
            if tuple(S) == tuple(S_singer): continue
            full_set = []
            for m in range(1, n):
                if math.gcd(m, n) != 1: continue
                ok, t = Q_q_over_translates_setpres(S, n, m)
                if ok:
                    full_set.append(m)
            print(f"  Random[{trial}] S={S}: set-preserving multipliers = {full_set}")
