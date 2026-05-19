"""
Erdos-Turan / Singer-style Sidon constructions to compare with Lindstrom.

Erdos-Turan: For prime p, S = {2pk + (k^2 mod p) : 0 <= k < p} is Sidon, |S|=p, max <= 2p^2 - p + (p-1).
So for N = 2p^2 - p + (p-1) ~ 2p^2, |S| = p ~ sqrt(N/2). Less than Singer.

Singer: |S| = q+1 at N = q^2+q+1. sqrt(N) ~ q+0.5, gap ~ q^{0.5} = sqrt(sqrt(N)) = N^{1/4}.
This matches Lindstrom's gap exactly.

Singer-Bose: For q prime power, alternative construction gives q elements in [1, q^2-1].
|S|=q at N=q^2-1, sqrt(N) ~ q, gap = N^{1/4}.

CONCLUSION: All known constructions match Lindstrom's gap exactly. To refute Lindstrom,
we'd need a NEW construction that beats sqrt(N) by MORE than N^{1/4}.

This is consistent with W143's earlier finding: gap grows as ~ N^{1/4}.

Below: actual code to run Erdos-Turan construction.
"""
import sys, math
sys.path.insert(0, '.')

def erdos_turan(p):
    """Build Sidon S = {2pk + (k^2 mod p): 0 <= k < p}.
    Max element: 2p(p-1) + (p-1) = 2p^2 - p - 1 + p - 1 = 2p^2 - 2.
    For p prime, this is Sidon.
    """
    S = []
    for k in range(p):
        S.append(2*p*k + (k*k) % p)
    return sorted(S)

def is_sidon(S):
    sums = set()
    Sl = sorted(S)
    n = len(Sl)
    for i in range(n):
        for j in range(i,n):
            s = Sl[i]+Sl[j]
            if s in sums: return False
            sums.add(s)
    return True

def lindstrom(N): return math.sqrt(N)+N**0.25+1

if __name__ == "__main__":
    from sympy import isprime, nextprime
    print(f"{'p':>6} {'|S|':>6} {'N':>10} {'sqrt(N)':>10} {'Lindstrom':>12} {'gap':>8}")
    for p in [11, 23, 47, 101, 211, 401, 1009, 2003, 3001, 10007]:
        if not isprime(p): continue
        S = erdos_turan(p)
        N = max(S)
        Lb = lindstrom(N)
        gap = Lb - len(S)
        # Note: only sample-check Sidon for small p (full check is O(p^2))
        ok = "?" if p > 200 else ("Y" if is_sidon(S) else "N")
        print(f"{p:>6} {len(S):>6} {N:>10} {math.sqrt(N):>10.2f} {Lb:>12.2f} {gap:>8.2f} sidon={ok}")
