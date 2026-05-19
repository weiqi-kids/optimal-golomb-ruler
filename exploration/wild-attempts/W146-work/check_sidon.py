"""Check: every Sidon set of size q+1 in Z/(q^2+q+1)Z is a perfect difference set?"""
from singer2 import singer_set
from entropy import random_sidon_zN, verify_perfect_diff_set
import random

random.seed(7)
for q in [5,7]:
    n = q*q+q+1
    k = q+1
    for trial in range(10):
        S = random_sidon_zN(n, k)
        if S is None: continue
        ok = verify_perfect_diff_set(S, n)
        print(f"q={q}, trial {trial}: S={S}, perfect-diff-set={ok}")
