#!/usr/bin/env python3
"""
W189 — F_2(N) table at N ∈ {50, 100, 150, 200} under strict Sidon (=OEIS).

Use OEIS A003022 (optimal Golomb ruler lengths) — known exact values for k <= 27.
"""

import math

GOLOMB = {1:0, 2:1, 3:3, 4:6, 5:11, 6:17, 7:25, 8:34, 9:44, 10:55,
          11:72, 12:85, 13:106, 14:127, 15:151, 16:177, 17:199,
          18:216, 19:246, 20:283, 21:333, 22:356, 23:372, 24:425,
          25:480, 26:492, 27:553, 28:585}

def F2_strict(N):
    """Diameter convention: Sidon set in [1, N] has diameter ≤ N-1."""
    return max(k for k, length in GOLOMB.items() if length <= N - 1)

def lindstrom(N):
    return math.sqrt(N) + N**0.25 + 1

if __name__ == '__main__':
    print("=" * 80)
    print("W189: F_2^strict(N) vs Lindström at extended N")
    print("(strict Sidon = standard Sidon = OEIS Golomb ruler convention)")
    print("=" * 80)
    print(f"{'N':>5} {'F_strict':>9} {'Golomb_k=F+1?':>13} {'Lindstrom':>12} {'floor':>6} {'gap':>5}")
    for N in [25, 30, 35, 40, 45, 50, 60, 70, 80, 100, 120, 150, 180, 200,
              250, 300, 400, 500]:
        f = F2_strict(N)
        Lk = GOLOMB.get(f, '?')
        Lkp1 = GOLOMB.get(f+1, '?')
        L = lindstrom(N)
        Lf = math.floor(L)
        gap = Lf - f
        print(f"{N:>5} {f:>9} length={Lk}->{Lkp1:>3} {L:>12.4f} {Lf:>6} {gap:>5}")

    print()
    print("=" * 80)
    print("ANALYSIS: gap = Lindstrom_floor - F_2^strict")
    print("=" * 80)
    print("If gap > 0 uniformly: Lindstrom is NOT achievable by strict Sidon")
    print("(i.e., strict Sidon size always strictly less than Lindstrom).")
    print()
    print("W181 claimed gap = 0 (Lindstrom-tight) at N=25,30,35,40,50.")
    print("Under STRICT Sidon, the gap is NEVER 0 in these ranges.")
