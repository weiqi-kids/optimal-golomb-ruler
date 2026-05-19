"""
Renyi entropy of path measure for Sidon S.

H_alpha(S, m) = (1/(1-alpha)) * log sum_d mu_m(d)^alpha
For our multiplicity distribution (k constant paths at d=0 with prob k^{-m},
others uniform with prob k^{-(m+1)} each):

mu^alpha = k^{-m*alpha} (the d=0 atom) + (k^{m+1} - k) * k^{-(m+1)*alpha}
        = k^{-m*alpha} + (k^{m+1} - k) * k^{-(m+1)*alpha}
        = k^{-m*alpha} * [1 + (k - k^{-m}) * k^{-alpha}]

H_alpha = log of that / (1 - alpha).

This is again a function of k, m, alpha only - S-independent.

Let's verify:
"""
import math
from singer2 import singer_set
from entropy3 import random_integer_sidon
from collections import Counter
import itertools, random

def renyi(c, alpha):
    t = sum(c.values())
    s = sum((v/t)**alpha for v in c.values())
    if abs(alpha - 1) < 1e-10:
        # Shannon
        H = 0.0
        for v in c.values():
            p = v/t
            if p > 0: H -= p*math.log(p)
        return H
    return math.log(s)/(1 - alpha)

def path_dist_int(S, m):
    c = Counter()
    for p in itertools.product(S, repeat=m+1):
        d = tuple(p[j+1]-p[j] for j in range(m))
        c[d] += 1
    return c

random.seed(11)
print("Renyi H_alpha for various alpha:")
for q in [5, 7]:
    N = q*q+q+1; k = q+1
    S_s = singer_set(q)
    print(f"\nq={q}, k={k}, m=3:")
    c_s = path_dist_int(S_s, 3)
    for alpha in [0.5, 1.0, 2.0, 3.0, 0.1, 5.0]:
        Hs = renyi(c_s, alpha)
        Hrs = []
        for trial in range(5):
            Sr = random_integer_sidon(N, k)
            if Sr is None: continue
            c_r = path_dist_int(Sr, 3)
            Hrs.append(renyi(c_r, alpha))
        diff = max(Hrs) - min(Hrs)
        sing_match = all(abs(h - Hs) < 1e-10 for h in Hrs)
        print(f"  alpha={alpha}: Singer={Hs:.6f}, Random=[{min(Hrs):.6f}, {max(Hrs):.6f}], match: {sing_match}")
