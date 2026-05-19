#!/usr/bin/env python3
"""
W256 cold-residue Sidon search.

Goal: search for Sidon sets S in Z/N realising the cold-residue profile
C*_prof of W246/W252:

  (C1) |S| = k near Lindstrom threshold ceil(sqrt(N))
  (C2) rho(S) = r_{3S,max}/k in [exp(c*sqrt(log N)), N^{1/8}]
  (C3) ||f_S||_{U^3}^8 <= k^4 (1 + (log N)^{-A})   (U^3 wall)
  (C4) sigma(S) <= (log N)^A                       (cold-cone bound)
  (C5) N_eps(S) = O(1)  for eps = (log N)^{-A}     (single resonance)
  (C6) |Mult(D(S))| <= (log N)^A                   (polylog mult of D(S))
  (C7) Bohr vacuity (heuristic check via no AP-of-length-3 inside Bohr nbhd)

Strategy:
  - construct candidates: Singer, Bose-Chowla, Erdos-Turan, random greedy Sidon.
  - compute Fourier transform via numpy FFT.
  - compute r_3S via direct triple sum / FFT cube.
  - evaluate each of the 7 constraints (with explicit constants).
  - catalogue results to JSON.

Author: CΛ / Lightman Chang
"""

import json
import math
import os
import random
import sys
import time
from itertools import combinations

import numpy as np

random.seed(20260518)
np.random.seed(20260518)

OUT = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# Number theory helpers
# ---------------------------------------------------------------------------
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def is_prime_power(n: int):
    """Return (p, e) if n = p^e, else None."""
    if n < 2:
        return None
    for p in range(2, int(n ** 0.5) + 2):
        if n % p == 0:
            if not is_prime(p):
                return None
            e = 0
            m = n
            while m % p == 0:
                m //= p
                e += 1
            if m == 1:
                return (p, e)
            return None
    if is_prime(n):
        return (n, 1)
    return None


# ---------------------------------------------------------------------------
# Sidon constructions
# ---------------------------------------------------------------------------
def singer_set(q: int):
    """
    Singer 1938 Sidon set in Z/(q^2+q+1), size q+1.
    Works for q prime (small).  Builds GF(q^3) via an irreducible cubic
    over GF(q), traverses the multiplicative group, and records indices
    where the element lies in the 2-dim hyperplane spanned by {1, x}.
    """
    if not is_prime(q):
        return None
    N = q * q + q + 1

    # find irreducible monic cubic over GF(q): x^3 + c2 x^2 + c1 x + c0
    # such that x has order q^3 - 1 in GF(q)[x]/(f).
    for c2 in range(q):
        for c1 in range(q):
            for c0 in range(1, q):
                # check irreducibility: no roots in GF(q)
                irred = True
                for a in range(q):
                    val = (pow(a, 3, q) + c2 * pow(a, 2, q) + c1 * a + c0) % q
                    if val == 0:
                        irred = False
                        break
                if not irred:
                    continue
                # multiplication by x mod f: send (a0, a1, a2) -> (-c0 a2, a0 - c1 a2, a1 - c2 a2)
                # representation: vector (a0, a1, a2) means a0 + a1 x + a2 x^2.
                target_order = q ** 3 - 1
                # iterate x^i, check order.
                v = [0, 1, 0]  # x
                seen = {(0, 1, 0)}
                for i in range(2, target_order + 1):
                    a0, a1, a2 = v
                    nv = ((-c0 * a2) % q, (a0 - c1 * a2) % q, (a1 - c2 * a2) % q)
                    v = list(nv)
                    if nv == (0, 1, 0):
                        break
                    seen.add(nv)
                if len(seen) != target_order:
                    continue
                # ok: x generates GF(q^3)*. Now find Singer set.
                singer = []
                v = [1, 0, 0]
                # the hyperplane is { a0 + a1 x : a0, a1 in GF(q) }, i.e. a2 == 0.
                # We treat zero=0 as not in mult group; we walk i=0..N-1 of cosets.
                # Standard Singer: PG(2,q) points = nonzero (a0,a1,a2) modulo scalar.
                # Indices i in Z/N correspond to cosets of GF(q)*.
                # We choose representative x^i for i = 0..N-1; index i in Singer if
                # x^i lies in the 2-dim hyperplane.
                rep = [1, 0, 0]
                for i in range(N):
                    if rep[2] == 0:
                        singer.append(i)
                    a0, a1, a2 = rep
                    rep = [(-c0 * a2) % q,
                           (a0 - c1 * a2) % q,
                           (a1 - c2 * a2) % q]
                if len(singer) == q + 1:
                    # verify Sidon
                    if is_sidon_cyclic(singer, N):
                        return sorted(singer)
    return None


def bose_chowla_set(q: int):
    """
    Bose-Chowla 1962 Sidon set in Z/(q^2-1), size q.
    Construction: alpha primitive in GF(q^2); set
        S = { i in Z/(q^2-1) : alpha^i - alpha in GF(q) }  (one common form).
    For numerical purposes we just enumerate.  Implementation uses GF(q^2)
    via an irreducible quadratic.
    """
    if not is_prime(q):
        return None
    N = q * q - 1
    # find irreducible monic quadratic x^2 + b x + c
    for b in range(q):
        for c in range(1, q):
            # check no roots
            disc_has_root = False
            for a in range(q):
                if (a * a + b * a + c) % q == 0:
                    disc_has_root = True
                    break
            if disc_has_root:
                continue
            # multiplication by x: (a0, a1) -> (-c a1, a0 - b a1)
            # verify x generates GF(q^2)*.
            v = (0, 1)
            seen = 1
            for _ in range(q * q):
                a0, a1 = v
                v = ((-c * a1) % q, (a0 - b * a1) % q)
                if v == (1, 0):
                    break
                seen += 1
            if seen != q * q - 1:
                continue
            # Bose-Chowla: S = { i : (alpha^i)_1 == 1 } shifted — but a cleaner
            # variant is: traverse i=0..N-1, take indices where component 1 == 1.
            S = []
            rep = (1, 0)
            for i in range(N):
                a0, a1 = rep
                if a1 == 1:
                    S.append(i)
                rep = ((-c * a1) % q, (a0 - b * a1) % q)
            if len(S) == q and is_sidon_cyclic(S, N):
                return sorted(S)
    return None


def erdos_turan_set(p: int):
    """
    Erdos-Turan 1941 Sidon set in Z/(2p), size p (for p prime).
    Construction: S = { 2 p i + (i^2 mod p) : i = 0..p-1 } subset of Z/(2 p^2)?
    The standard version is in Z/(p^2 - p) or Z/(2p(p-1)).  We use the
    canonical form: S = { i p + (i^2 mod p) : i = 0..p-1 } in Z/(p(p-1)).
    Simpler quadratic-residue Sidon: S = {(i, i^2 mod p) : i=0..p-1} embedded
    in Z/(p^2).
    """
    if not is_prime(p):
        return None
    # use form in Z/(p^2): S_i = i * p + (i^2 mod p)
    N = p * p
    S = []
    for i in range(p):
        S.append((i * p + (i * i) % p) % N)
    S = sorted(set(S))
    if len(S) == p and is_sidon_cyclic(S, N):
        return S
    return None


def cilleruelo_set(p: int):
    """
    Cilleruelo Sidon in Z/(p-1) of size approximately sqrt(p).
    For numerical purposes we just attempt a quadratic-residue construction.
    """
    if not is_prime(p):
        return None
    # quadratic residues mod p form a Sidon-ish set; not strictly Sidon though.
    # skip — handled elsewhere.
    return None


def random_greedy_sidon(N: int, target_k: int, tries: int = 200):
    """Random greedy: shuffle Z/N, add elements maintaining Sidon."""
    best = []
    for _ in range(tries):
        order = list(range(N))
        random.shuffle(order)
        S = []
        diff_set = set()
        for x in order:
            new_diffs = set()
            ok = True
            for s in S:
                d1 = (x - s) % N
                d2 = (s - x) % N
                if d1 in diff_set or d2 in diff_set or d1 == 0:
                    ok = False
                    break
                new_diffs.add(d1)
                new_diffs.add(d2)
            if ok:
                S.append(x)
                diff_set |= new_diffs
                if len(S) >= target_k:
                    break
        if len(S) > len(best):
            best = sorted(S)
        if len(best) >= target_k:
            return best
    return sorted(best)


def is_sidon_cyclic(S, N):
    diffs = set()
    for i, a in enumerate(S):
        for j, b in enumerate(S):
            if i == j:
                continue
            d = (a - b) % N
            if d == 0:
                return False
            if d in diffs:
                return False
            diffs.add(d)
    return True


# ---------------------------------------------------------------------------
# Numerical observables
# ---------------------------------------------------------------------------
def compute_observables(S, N):
    """
    Returns dict with:
       k, indicator (np.array), fhat (np.array), rho, sigma, N_eps,
       mult_D, U3_norm, bohr_AP_flag, plus auxiliary.
    """
    S = sorted(set(int(s) % N for s in S))
    k = len(S)
    f = np.zeros(N, dtype=np.float64)
    f[S] = 1.0
    fhat = np.fft.fft(f)            # \hat 1_S (xi) = sum_{s in S} e(-2pi i xi s / N)
    abs_fhat = np.abs(fhat)

    # r_{3S}(x) = #{(a,b,c) in S^3 : a + b - c = x} = (f * f * \bar f)(x)
    # Compute via FFT.
    fhat_conj = np.conj(fhat)
    # f * f corresponds to fhat * fhat (componentwise) ifft -> convolution in Z/N
    # Actually convolution f * g has Fourier (fhat)(ghat).  We want r_3 = f * f * f-flipped.
    # Define g(x) = f(-x).  ghat = conj(fhat).  Then r_3 = f * f * g, fourier = fhat^2 * conj(fhat).
    triple_hat = fhat * fhat * fhat_conj
    r3 = np.fft.ifft(triple_hat).real
    r3 = np.round(r3).astype(np.int64)

    # rho(S) = max r_3 / k   (peak / k)
    r3_max = int(r3.max())
    rho = r3_max / k

    # sigma: W239 spike profile.  Use simple proxy: sigma = sum_xi |fhat(xi)|^2 / k^2
    # but Plancherel says sum|fhat|^2 = N * sum f^2 = N k.  We use the
    # "concentration outside the trivial spike" measure:
    # sigma(S) := (max_{xi != 0} |fhat(xi)|^2) / k   (i.e. spike size in L^2 units)
    abs_fhat2 = abs_fhat ** 2
    abs_fhat2_nonzero = abs_fhat2.copy()
    abs_fhat2_nonzero[0] = 0
    spike_L2 = abs_fhat2_nonzero.max()
    sigma = spike_L2 / k

    # N_eps:  count of xi != 0 with |fhat(xi)|^2 >= eps * (spike_L2)
    # W243 defines "cold sub-cell" as: only O(1) frequencies carry near-spike
    # mass.  So threshold should be relative to the *spike size*, not to k^2.
    log_N = math.log(max(N, 2))
    eps = 1.0 - (log_N + 1) ** (-1)   # near 1 — count freqs within factor of 1 - 1/log
    threshold = eps * spike_L2
    N_eps = int(np.sum(abs_fhat2_nonzero >= threshold))

    # |Mult(D(S))|: distinct values of multiplicity of differences.
    # For Sidon set, D(S) is set; multiplicities are all 1.  But the *outer*
    # difference set D(S) = S - S can have multiplicities = 1 (trivially Sidon).
    # We measure |Mult(r_3)| = #distinct values of r_3(x).
    mult_r3 = len(set(r3.tolist()))

    # U^3 norm.
    # ||f||_{U^3}^8 = sum_{a,b,c,d in Z/N} f(a) f(a+b) f(a+c) f(a+b+c) ... (8-fold)
    # By Gowers identity for Z/N:
    #     ||f||_{U^3}^8 = (1/N^7) sum_{xi1,xi2,xi3} |sum...|^2 ...
    # Simpler: use the standard fact ||f||_{U^3}^8 = ||f * f * \bar f||_{U^2}^4 (recursive).
    # We compute ||f||_{U^2}^4 = sum |fhat|^4 / N^3  (in this normalisation
    # ||f||_{U^2}^4 = (1/N^3) sum_xi |fhat(xi)|^4).
    # And ||f||_{U^3}^8 = (1/N^7) * sum_{xi} |F(xi)|^2  where F(xi) = convolution.
    # We use an alternative formula valid for indicator:
    #     ||1_S||_{U^3}^8 = #{ 3-dim parallelepipeds (a; b1,b2,b3) with all 8 corners in S }
    #     = sum_{b1,b2,b3} |S ∩ (S+b1) ∩ (S+b2) ∩ (S+b3) ∩ ...|^? — costly for N>~200.
    # Instead use Fourier:
    # ||f||_{U^3}^8 = (1/N^7) sum_{xi1,xi2,xi3} |hat f(xi1) hat f(xi2) hat f(xi3) hat f(-xi1-xi2-xi3)|^2
    # = (1/N^7) sum_{xi1,xi2,xi3} |F(xi1+xi2+xi3)|^2 with F = |hat f|^2 ?  No, more subtle.
    # Use Gowers' factorisation: ||f||_{U^3}^8 = (1/N^4) * sum_h ||Delta_h f||_{U^2}^4
    # where Delta_h f(x) = f(x) overline{f(x+h)}.  For real f this is f(x) f(x+h).
    # ||Delta_h f||_{U^2}^4 = (1/N^3) sum_xi |\widehat{Delta_h f}(xi)|^4.
    # We compute this for each h: O(N * N log N) for FFT each, total O(N^2 log N).
    # For N up to ~1000 this is OK.
    U3_8 = 0.0
    for h in range(N):
        Dh = f * np.roll(f, -h)
        Dhhat = np.fft.fft(Dh)
        U3_8 += np.sum(np.abs(Dhhat) ** 4)
    # Normalisation:  ||f||_{U^3}^8 = (1/N^7) sum_h sum_xi |hat Dh(xi)|^4
    # because sum_xi |hat Dh|^4 = N^3 ||Dh||_{U^2}^4 and average over h gives U^3.
    U3_8 /= (N ** 7)
    # k_target value: ||1_S||_{U^3}^8 ~ k^4/N^3 for "flat" S (random).
    # The W232 wall: ||f_S||_{U^3}^8 <= k^4 (1 + (log N)^{-A}).
    # We report the *ratio* U3_8 / (k^4 / N^7)  i.e. scaled.
    # Better: compute ||f_S||_{U^3}^8 directly where f_S = 1_S - k/N.  Then we
    # report the value as raw (it should be of size ~ k^4 / N^3 for Sidon).
    # Recompute for f_S = 1_S - k/N:
    fS = f - k / N
    U3_8_fS = 0.0
    for h in range(N):
        Dh = fS * np.roll(fS, -h)
        Dhhat = np.fft.fft(Dh)
        U3_8_fS += np.sum(np.abs(Dhhat) ** 4)
    U3_8_fS /= (N ** 7)

    # Bohr vacuity heuristic: any 3-AP inside the "Bohr neighbourhood" of the
    # spike location.  Define spike location xi0 = argmax |fhat(xi)|, xi != 0.
    # Bohr nbhd B(xi0, delta) = { x in Z/N : || xi0 * x / N || < delta }.
    # Check if B contains any non-trivial 3-AP.
    xi0 = int(np.argmax(abs_fhat2_nonzero))
    # Bohr radius: target size ~ sqrt(N) (smallest meaningful Bohr ball that
    # could contain a 3-AP).  delta = log(N)/N gives |B| ~ 2 log N + O(1).
    # We test whether 1_S restricted to B contains any 3-AP of S (the W226 /
    # Sanders / W244 condition: Bohr-aligned 3-AP would yield a multiplier).
    delta = (math.log(max(N, 3)) ** 2) / N
    bohr = []
    for x in range(N):
        u = (xi0 * x) / N
        u_frac = abs(u - round(u))
        if u_frac < delta:
            bohr.append(x)
    # Test: does the Bohr neighbourhood intersected with S contain a 3-AP?
    # (Pure Bohr-vacuity in W244 sense: no length-3 AP inside B ∩ S.)
    bohr_AP = False
    Sset = set(S)
    BS = [x for x in bohr if x in Sset]
    BSset = set(BS)
    for a in BS:
        for b in BS:
            if a == b:
                continue
            d = (b - a) % N
            c = (a + 2 * d) % N
            if c in BSset and c != a and c != b:
                bohr_AP = True
                break
        if bohr_AP:
            break

    return {
        "k": k,
        "rho": rho,
        "r3_max": r3_max,
        "sigma": sigma,
        "N_eps": N_eps,
        "mult_r3": mult_r3,
        "U3_8": float(U3_8),
        "U3_8_fS": float(U3_8_fS),
        "bohr_xi0": xi0,
        "bohr_size": len(bohr),
        "bohr_AP": bohr_AP,
        "spike_L2": float(spike_L2),
    }


def check_cstar(obs, N):
    """
    Evaluate 7 cold-residue constraints against W252 §1.1 thresholds.
    Use mild constants (A = 4) for polylog bounds.
    """
    k = obs["k"]
    log_N = math.log(max(N, 3))
    A = 4.0
    # The W246/W252 constant c is the one inside exp(c sqrt(log N)).
    # For asymptotic profile c can be any small positive constant; numerical
    # window [exp(c sqrt(log N)), N^{1/8}] is non-empty only when log N >= 64 c^2.
    # We choose c = 0.3 so the window opens at N ~ 320 (covers most of our test range).
    c = 0.3

    # (C1) Threshold size: k near ceil(sqrt(N))
    k_target = math.ceil(math.sqrt(N))
    C1 = abs(k - k_target) <= 2  # tolerate +/- 2

    # (C2) Moderate spike: rho in [exp(c sqrt log N), N^{1/8}]
    lower = math.exp(c * math.sqrt(log_N))
    upper = N ** (1 / 8)
    rho = obs["rho"]
    C2 = (rho >= lower) and (rho <= upper)

    # (C3) U^3 wall:
    # The Sidon-flat baseline value for ||f_S||_{U^3}^8 is exactly k^4 / N^3
    # (this is the lower bound from Plancherel: sum |fhat|^4 = at least
    # something).  We check that observed value is <= k^4/N^3 * (1 + (log N)^{-A}).
    baseline = (k ** 4) / (N ** 3)
    ratio_U3 = obs["U3_8_fS"] / baseline if baseline > 0 else float("inf")
    tol = 1.0 + (log_N + 1) ** (-A)
    # Actually for Sidon, the U^3 norm equals exactly k^4/N^3 + small.
    # We measure deviation; the constraint is "no U^3 excess" meaning small.
    C3 = ratio_U3 <= tol * 1.5  # allow factor 1.5 slack for small N

    # (C4) sigma <= (log N)^A
    C4 = obs["sigma"] <= (log_N + 1) ** A

    # (C5) N_eps = O(1) — bound at e.g. 5.
    C5 = obs["N_eps"] <= 5

    # (C6) |Mult(D(S))| <= (log N)^A
    C6 = obs["mult_r3"] <= (log_N + 1) ** A

    # (C7) Bohr vacuity: no non-trivial AP-3 in Bohr neighbourhood
    C7 = not obs["bohr_AP"]

    return {
        "C1": C1, "C2": C2, "C3": C3, "C4": C4, "C5": C5, "C6": C6, "C7": C7,
        "all": C1 and C2 and C3 and C4 and C5 and C6 and C7,
        "rho_window": (lower, upper),
        "ratio_U3": ratio_U3,
    }


# ---------------------------------------------------------------------------
# Main search loop
# ---------------------------------------------------------------------------
def main():
    targets = []  # list of (N, k, source, S)

    # Singer for q in {2,3,5,7,11,13,17,19}
    for q in [2, 3, 5, 7, 11, 13, 17, 19, 23]:
        S = singer_set(q)
        if S is None:
            continue
        N = q * q + q + 1
        targets.append((N, len(S), f"Singer q={q}", S))

    # Bose-Chowla for q in {3,5,7,11,13,17,19}
    for q in [3, 5, 7, 11, 13, 17, 19]:
        S = bose_chowla_set(q)
        if S is None:
            continue
        N = q * q - 1
        targets.append((N, len(S), f"BoseChowla q={q}", S))

    # Erdos-Turan for p in {5,7,11,13,17,19,23,29,31}
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
        S = erdos_turan_set(p)
        if S is None:
            continue
        N = p * p
        targets.append((N, len(S), f"ErdosTuran p={p}", S))

    # Random greedy for various N
    for N in [17, 31, 57, 91, 133, 183, 273, 381, 553, 741, 993]:
        k_target = math.ceil(math.sqrt(N))
        for trial in range(3):
            S = random_greedy_sidon(N, k_target, tries=80)
            if len(S) >= k_target - 1:
                targets.append((N, len(S), f"Random N={N} trial={trial}", S))

    # Translation/dilation perturbations of Singer (multiplicative twist)
    for q in [7, 11, 13, 17]:
        base = singer_set(q)
        if base is None:
            continue
        N = q * q + q + 1
        for mult in [2, 3]:  # multiplicative twists
            if math.gcd(mult, N) != 1:
                continue
            twisted = sorted((mult * x) % N for x in base)
            if is_sidon_cyclic(twisted, N):
                targets.append((N, len(twisted), f"Singer-twist q={q} mult={mult}", twisted))

    results = []
    for (N, k, source, S) in targets:
        if N > 1500:
            continue   # U^3 computation O(N^2 log N), too costly above ~1500
        t0 = time.time()
        obs = compute_observables(S, N)
        chk = check_cstar(obs, N)
        elapsed = time.time() - t0
        entry = {
            "N": N,
            "source": source,
            "set_head": S[:8] + (["..."] if len(S) > 8 else []),
            "set_size": len(S),
            "obs": obs,
            "checks": {k: (bool(v) if isinstance(v, (bool, np.bool_)) else v) for k, v in chk.items()},
            "time_sec": elapsed,
        }
        results.append(entry)
        flag = "*** HIT ***" if chk["all"] else ""
        print(f"N={N:5d} src={source:30s} k={k:3d} rho={obs['rho']:.3f} "
              f"sigma={obs['sigma']:.3f} N_eps={obs['N_eps']} mult={obs['mult_r3']} "
              f"U3_ratio={chk['ratio_U3']:.3f} bohrAP={obs['bohr_AP']} "
              f"C={int(chk['C1'])}{int(chk['C2'])}{int(chk['C3'])}"
              f"{int(chk['C4'])}{int(chk['C5'])}{int(chk['C6'])}{int(chk['C7'])} {flag}")

    out_file = os.path.join(OUT, "cstar_results.json")
    with open(out_file, "w") as f:
        json.dump(results, f, indent=2, default=str)
    print(f"\nSaved {len(results)} entries to {out_file}")

    # Aggregate
    hits = [r for r in results if r["checks"]["all"]]
    print(f"\nTotal Sidon tested: {len(results)}")
    print(f"Cold-residue hits (all 7): {len(hits)}")
    if hits:
        print("HITS:")
        for h in hits:
            print(f"  N={h['N']} src={h['source']}")
    else:
        print("Empirical verdict: C* prof = empty (over tested set).")

    # Per-constraint pass rates
    print("\nPer-constraint pass rates:")
    for ci in ["C1", "C2", "C3", "C4", "C5", "C6", "C7"]:
        cnt = sum(1 for r in results if r["checks"][ci])
        print(f"  {ci}: {cnt}/{len(results)}")


if __name__ == "__main__":
    main()
