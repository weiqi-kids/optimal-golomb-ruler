"""Theorem candidate: For any subset S of Z/N with |S|=k, the variance of
|S ∩ [a, a+L)| over a in Z/N is:

  Var = (k/N) * (L - L^2/N) - (1/N) * sum_{0 < d < L, 0 < d in Delta(S)} (L - d) * mult_S(d)

where mult_S(d) = |{(s,t) in S^2 : s-t = d mod N}|.

For Sidon sets (mult_S(d) in {0,1} for nonzero d):
  Var = (k/N) * (L - L^2/N) - (1/N) * sum_{0<d<L, d in Delta(S)+} (L - d)

For perfect difference sets (Delta(S)+ = all nonzero d, with multiplicity 1):
  Var = (k/N) * L * (1 - L/N) - (1/N) * sum_{0<d<L} (L - d)
      = k*L*(N-L)/N^2 - L*(L-1)/(2N)

For Singer-like or any PDS the variance is FIXED at this value.

Let's verify.
"""
import itertools, statistics

def variance_predicted(S, N, L):
    k = len(S)
    mu = L * k / N
    # E[X^2] = sum_a |S ∩ [a, a+L)|^2 / N
    # X = sum_j 1[a+j in S], X^2 = sum_{i,j} 1[a+i in S]1[a+j in S]
    # sum_a X^2 = sum_{i,j} #{a : a+i, a+j in S}
    #            = sum_{i,j} #{(s, t) in S^2 : s - t = j - i}
    # over (i,j) in [0,L)^2.
    # Let d = j - i, range over -(L-1) to L-1. Multiplicity in (i,j): L - |d|.
    # So sum_a X^2 = sum_{|d| < L} (L - |d|) * #{(s,t) in S^2: s-t = d mod N}
    # For d = 0: (s,s) gives k pairs, multiplicity L.
    # For d != 0: |L - |d|| weight, mult = mult_S(d).
    # E[X^2] = sum / N = (L*k + 2 * sum_{0<d<L} (L-d) * mult_S(d)) / N
    # (factor 2 because d and -d give symmetric contributions, mult_S(d) = mult_S(-d))
    Sset = set(s % N for s in S)
    var_predicted = mu - mu*mu  # = L*k/N - (Lk/N)^2
    # contribution from (s,s): L*k/N already in mu? Let me redo:
    # E[X^2] = (Lk + 2 * sum_{0<d<L} (L-d) mult_S(d)) / N
    # so the predicted variance equals
    #   E[X^2] - mu^2 = (Lk + 2 sum_{0<d<L}(L-d) mult_S(d)) / N - (Lk/N)^2
    pos_contrib = 0
    for d in range(1, L):
        m = sum(1 for s in Sset for t in Sset if (s - t) % N == d)
        pos_contrib += (L - d) * m
    EX2 = (L * k + 2 * pos_contrib) / N
    return EX2 - mu*mu

def variance_actual(S, N, L):
    Sset = set(s % N for s in S)
    counts = [sum(1 for j in range(L) if (a+j)%N in Sset) for a in range(N)]
    return statistics.pvariance(counts)

# Test
for S, N in [([0,1,3], 7), ([0,1,3,9], 13), ([0,1,4,6], 13), ([0,1,3,8,12,18], 31), ([0,1,4,10,12,17], 31)]:
    for L in [3, 5, 7]:
        v_pred = variance_predicted(S, N, L)
        v_act = variance_actual(S, N, L)
        ok = abs(v_pred - v_act) < 1e-9
        print(f"S={S}, N={N}, L={L}: pred={v_pred:.6f}, actual={v_act:.6f} {'OK' if ok else 'FAIL'}")
