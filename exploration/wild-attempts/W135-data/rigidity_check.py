"""
W135 - Check Sidon-rigidity for k=7 (and k=6 for Bloom comparison).
"""
import itertools
import sys
sys.path.insert(0, '.')
from sidon_census_v2 import enumerate_sidon_diam

def delta_S(S, k):
    edges = [(i, j) for i in range(k) for j in range(i+1, k)]
    return tuple(S[j] - S[i] for (i, j) in edges)

def is_rigid_count(S, k):
    """
    A pi in S_k acts on edges by (i,j) -> (pi(i), pi(j)).
    delta_S is preserved as a LABELING iff for all edges (i,j):
       s_{pi(j)} - s_{pi(i)} (signed, or with abs) equals s_j - s_i.
    Equivalently: pi is an automorphism of (S, +) as ordered set up to reflection.

    Concretely: delta_S(pi(i,j)) = delta_S(i,j) means the difference at the IMAGE edge equals
    the difference at the ORIGINAL edge.

    Returns count of pi preserving labeling.
    """
    edges = [(i, j) for i in range(k) for j in range(i+1, k)]
    count = 0
    pis = []
    for pi in itertools.permutations(range(k)):
        ok = True
        for (i, j) in edges:
            a, b = pi[i], pi[j]
            if a > b:
                a, b = b, a
            d_orig = S[j] - S[i]
            d_img = S[b] - S[a]
            if d_orig != d_img:
                ok = False
                break
        if ok:
            count += 1
            pis.append(pi)
    return count, pis

# Test on Bloom hexad first
B = (0, 1, 4, 10, 12, 17)
k = 6
cnt, pis = is_rigid_count(B, k)
print(f'Bloom {B}: |Aut|={cnt}, sample pis = {pis[:5]}')

# Sample some Sidon 7-sets
k = 7
sets = enumerate_sidon_diam(k, 0, 25)
print(f'Number of Sidon 7-sets with N <= 25: {len(sets)}')
nonrigid = 0
for S in sets[:50]:
    cnt, _ = is_rigid_count(S, k)
    if cnt > 2:
        nonrigid += 1
        print(f'  NON-RIGID: S={S}, |Aut|={cnt}')
print(f'Total non-rigid (|Aut|>2) in first 50: {nonrigid}')

# All Sidon 7-sets
all_nonrigid = 0
for S in sets:
    cnt, _ = is_rigid_count(S, k)
    if cnt > 2:
        all_nonrigid += 1
print(f'Total non-rigid in {len(sets)} Sidon 7-sets at N<=25: {all_nonrigid}')

# Also test some Sidon 8-sets
k = 8
sets8 = enumerate_sidon_diam(k, 0, 34)
print(f'Number of Sidon 8-sets with N <= 34: {len(sets8)}')
nonrigid8 = 0
for S in sets8:
    cnt, _ = is_rigid_count(S, k)
    if cnt > 2:
        nonrigid8 += 1
print(f'Total non-rigid Sidon 8-sets at N<=34: {nonrigid8}')
