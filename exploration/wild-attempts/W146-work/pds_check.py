"""Check claim: every cyclic Sidon set of size q+1 in Z/(q^2+q+1) is a PDS."""
from entropy2 import is_cyclic_sidon, random_cyclic_sidon
import itertools, random
from collections import Counter

def verify_pds(S, N):
    """Perfect difference set: every nonzero residue is hit exactly once as s_i - s_j."""
    diffs = Counter()
    for a, b in itertools.permutations(S, 2):
        diffs[(a-b) % N] += 1
    return all(diffs[d] == 1 for d in range(1, N))

random.seed(13)
for q in [5, 7]:
    N = q*q+q+1
    k = q+1
    print(f"\nq={q}, N={N}, k={k}: k(k-1) = {k*(k-1)}, N-1 = {N-1}")
    for trial in range(15):
        S = random_cyclic_sidon(N, k)
        if S is None: continue
        sid = is_cyclic_sidon(S, N)
        pds = verify_pds(S, N)
        print(f"  S={S}: cyclic Sidon={sid}, PDS={pds}")
