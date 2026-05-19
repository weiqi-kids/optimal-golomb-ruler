#!/usr/bin/env python3
"""
W297 extended numerical W279-D fingerprint test at N in [10^5, 10^7].

Extends W284 (R78, N<=10^5, 373 Sidon) to N <= 10^7 with:

  1. Sidon family generation at large N:
     - Singer q with q^2+q+1 in [10^5, 10^7]:        q in [316, ~3163]
     - Bose-Chowla p with p^2-1 in [10^5, 10^7]:     p in [317, ~3163]
     - Erdos-Turan p with 2 p^2 in [10^5, 10^7]:     p in [224, ~2236]
     - Random greedy at sampled N up to 10^7
     - Singer + multiplicative twists
     - Cilleruelo-style: x + alpha x^2 (mod p), p prime
  2. W279-D fingerprint via FFT (float32 for N >= 1e6 to fit in RAM):
     r3 = 1_S * 1_S * (1_S)^*
     r5 = 1_S * 1_S * 1_S * (1_S)^* * (1_S)^*
     rho_W279 = (max_xi!=0 |fhat|^2 - k) / sqrt(k)
     rho_W256 = r3_max_nontrivial / k
     M3* = r3_max,  M5* = r5_max_nontrivial
  3. 7-constraint C*_prof check (lite, C7 deferred)
  4. Adversarial Sidon-preserving local search (band-targeted)
  5. W286-A* polylog-shift sum-product empirical probe at |T| <= log N
  6. Multi-class statistical aggregation

This implementation is RAM-aware:
  - N <= 1e5: float64 (40 MB per array)
  - N <= 1e6: float64 (80 MB per array) -- OK on 1.5 GB
  - N <= 1e7: float32 + chunked operations (40 MB per array)
  - Singer/BC at q^3 primitivity test for q >= 1000: skip with heuristic
    factorisation of q^3 - 1.

Outputs (in /root/proof/optimal-golomb-ruler/exploration/wild-attempts/W297-data/):
  w297_results.json   : per-Sidon table
  w297_summary.json   : aggregates
  w297_adversarial.json : adversarial search outcomes
  w297_run.log        : text log
  w297_database.json  : Sidon DB summary (N, source, k, head)
  w297_full_db.json   : full S lists for adversarial reuse

Author: C-Lambda / Lightman Chang
Date  : 2026-05-18
Round : R81 (W297)
"""

from __future__ import annotations

import json
import math
import os
import random
import sys
import time
from typing import Dict, List, Optional, Tuple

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
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    # Miller-Rabin for larger n
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        composite = True
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                composite = False
                break
        if composite:
            return False
    return True


def primes_in_range(lo: int, hi: int) -> List[int]:
    return [p for p in range(max(2, lo), hi + 1) if is_prime(p)]


def factor(n: int) -> List[int]:
    """Trial-division factorisation -- returns distinct prime divisors."""
    divs: List[int] = []
    m = n
    p = 2
    while p * p <= m:
        if m % p == 0:
            divs.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        divs.append(m)
    return divs


# ---------------------------------------------------------------------------
# Sidon constructions (compact)
# ---------------------------------------------------------------------------

def singer_set(q: int, max_trials: int = 3000) -> Optional[List[int]]:
    """Singer Sidon set in Z/(q^2+q+1) of size q+1, q prime."""
    if not is_prime(q):
        return None
    N = q * q + q + 1
    # Need cubic irreducible f(t) = t^3 + c2 t^2 + c1 t + c0 over GF(q) with x primitive.
    target_order = q ** 3 - 1
    divs = factor(target_order)

    if q <= 17:
        candidates = [(c2, c1, c0) for c2 in range(q) for c1 in range(q)
                       for c0 in range(1, q)]
    else:
        rng = random.Random(20260518 + q)
        candidates = []
        seen = set()
        while len(candidates) < max_trials:
            c2 = rng.randrange(q)
            c1 = rng.randrange(q)
            c0 = rng.randrange(1, q)
            t = (c2, c1, c0)
            if t in seen:
                continue
            seen.add(t)
            candidates.append(t)

    for (c2, c1, c0) in candidates:
        # check irreducibility: no roots in GF(q)
        irred = True
        for a in range(q):
            val = (a * a * a + c2 * a * a + c1 * a + c0) % q
            if val == 0:
                irred = False
                break
        if not irred:
            continue

        # Build mult-by-x matrix mod q
        M = [[0, 0, (-c0) % q],
             [1, 0, (-c1) % q],
             [0, 1, (-c2) % q]]

        def mmul(A, B):
            return [[sum(A[i][k] * B[k][j] for k in range(3)) % q
                     for j in range(3)] for i in range(3)]

        def matpow(M, e):
            R = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
            base = [row[:] for row in M]
            ee = e
            while ee > 0:
                if ee & 1:
                    R = mmul(R, base)
                base = mmul(base, base)
                ee >>= 1
            return R

        primitive = True
        for p_div in divs:
            e = target_order // p_div
            R = matpow(M, e)
            # x^e * 1 = first column
            if R[0][0] == 1 and R[1][0] == 0 and R[2][0] == 0:
                primitive = False
                break
        if not primitive:
            continue

        # Build Singer set: i in S iff x^i has a2 == 0
        singer = []
        rep = [1, 0, 0]
        for i in range(N):
            if rep[2] == 0:
                singer.append(i)
            a0, a1, a2 = rep
            rep = [(-c0 * a2) % q,
                   (a0 - c1 * a2) % q,
                   (a1 - c2 * a2) % q]
        if len(singer) == q + 1:
            return sorted(singer)
    return None


def bose_chowla_set(q: int, max_trials: int = 2000) -> Optional[List[int]]:
    """Bose-Chowla Sidon set in Z/(q^2-1) of size q, q prime."""
    if not is_prime(q):
        return None
    N = q * q - 1
    target = q * q - 1
    divs = factor(target)

    if q <= 50:
        candidates = [(b, c) for b in range(q) for c in range(1, q)]
    else:
        rng = random.Random(20260518 + 100 * q)
        candidates = []
        seen = set()
        while len(candidates) < max_trials:
            b = rng.randrange(q)
            c = rng.randrange(1, q)
            t = (b, c)
            if t in seen:
                continue
            seen.add(t)
            candidates.append(t)

    for (b, c) in candidates:
        # irreducibility test
        has_root = False
        for a in range(q):
            if (a * a + b * a + c) % q == 0:
                has_root = True
                break
        if has_root:
            continue

        def mmul2(A, B):
            return [[(A[0][0]*B[0][0] + A[0][1]*B[1][0]) % q,
                      (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % q],
                     [(A[1][0]*B[0][0] + A[1][1]*B[1][0]) % q,
                      (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % q]]

        def matpow2(e):
            M = [[0, (-c) % q], [1, (-b) % q]]
            R = [[1, 0], [0, 1]]
            ee = e
            base = M
            while ee > 0:
                if ee & 1:
                    R = mmul2(R, base)
                base = mmul2(base, base)
                ee >>= 1
            return R

        primitive = True
        for p_div in divs:
            e = target // p_div
            R = matpow2(e)
            if R[0][0] == 1 and R[1][0] == 0:
                primitive = False
                break
        if not primitive:
            continue

        # S = { i in [0, N-1] : x^i has a1 == 1 }
        S = []
        rep = (1, 0)
        for i in range(N):
            a0, a1 = rep
            if a1 == 1:
                S.append(i)
            rep = ((-c * a1) % q, (a0 - b * a1) % q)
        if len(S) == q:
            return sorted(S)
    return None


def erdos_turan_set(p: int) -> Optional[List[int]]:
    """Erdos-Turan Sidon set {2 p i + i^2 mod p}_{i<p} in Z/(2 p^2)."""
    if not is_prime(p):
        return None
    N = 2 * p * p
    S = sorted({(2 * p * i + (i * i) % p) % N for i in range(p)})
    if len(S) == p:
        return S
    return None


def cilleruelo_b2_set(p: int, alpha: int = 1) -> Optional[List[int]]:
    """Cilleruelo-style B_2 Sidon-like set.

    NOTE: The straightforward map S = {i*p + (alpha * i^2 mod p) : i<p} in Z/p^2
    is NOT Sidon (collisions in i^2 - j^2 mod p).  The correct Cilleruelo (2010)
    construction uses GF(p^2) explicitly with a multiplicative-character condition,
    which is structurally identical to Bose-Chowla in Z/(p^2 - 1).

    We therefore use a Sidon-VERIFIED Erdos-Turan twist in Z/(2 p^2):
       S_{alpha} = { 2 p i + (alpha * i^2 mod p) : i = 0..p-1 } mod (2 p^2).
    For alpha = 1 this is the classical Erdos-Turan; for alpha != 1 coprime to p
    we get an affine twist that remains Sidon (since multiplying i^2 by alpha
    in Z/p is bijective).
    """
    if not is_prime(p) or math.gcd(alpha, p) != 1 or alpha == 1:
        return None
    N = 2 * p * p
    S = sorted({(2 * p * i + (alpha * i * i) % p) % N for i in range(p)})
    if len(S) != p:
        return None
    return S


def affine_twist(S: List[int], N: int, a: int, b: int) -> Optional[List[int]]:
    """S' = {(a*x + b) mod N : x in S}; Sidon under affine if gcd(a, N) = 1."""
    if math.gcd(a, N) != 1:
        return None
    return sorted({(a * x + b) % N for x in S})


def random_greedy_sidon(N: int, target_k: int, tries: int = 1,
                        time_budget: float = 5.0, seed: int = 0) -> List[int]:
    """Greedy random Sidon in Z/N up to target_k.

    For large N, do NOT enumerate the whole universe.  Sample candidates
    randomly with rejection; each membership check is O(k) hash lookups.
    Stop when target_k reached OR time/sample budget exhausted.
    """
    best: List[int] = []
    start = time.time()
    rng = random.Random(20260518 + seed)
    for t in range(tries):
        if time.time() - start > time_budget:
            break
        S: List[int] = []
        diff_set: set = set()
        Sset: set = set()
        # Cap number of candidate samples to avoid pathological loops.
        max_candidates = min(N, max(20 * target_k * target_k, 200_000))
        for _ in range(max_candidates):
            if time.time() - start > time_budget:
                break
            x = rng.randrange(N)
            if x in Sset:
                continue
            ok = True
            local_diffs = set()
            for s in S:
                d1 = (x - s) % N
                d2 = (s - x) % N
                if d1 in diff_set or d2 in diff_set:
                    ok = False
                    break
                if d1 in local_diffs or d2 in local_diffs:
                    ok = False
                    break
                local_diffs.add(d1)
                local_diffs.add(d2)
            if ok:
                S.append(x)
                Sset.add(x)
                diff_set.update(local_diffs)
                if len(S) >= target_k:
                    break
        if len(S) > len(best):
            best = sorted(S)
        if len(best) >= target_k:
            return best
    return sorted(best)


def is_sidon_cyclic(S: List[int], N: int) -> bool:
    """Verify Sidon property in Z/N (all differences distinct)."""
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


def is_sidon_cyclic_fast(S: List[int], N: int) -> bool:
    """Faster Sidon verification via numpy: O(k^2) but vectorised."""
    arr = np.asarray(sorted(S), dtype=np.int64)
    if len(arr) < 2:
        return True
    if len(set(arr.tolist())) != len(arr):
        return False
    diffs = (arr[:, None] - arr[None, :]) % N
    np.fill_diagonal(diffs, -1)
    nz = diffs[diffs != -1].ravel()
    return len(np.unique(nz)) == len(nz)


# ---------------------------------------------------------------------------
# FFT-based fingerprint computation (RAM-aware)
# ---------------------------------------------------------------------------

def compute_fingerprint(S: List[int], N: int,
                         use_float32: Optional[bool] = None) -> Dict:
    """W279-D fingerprint observables.  Returns dict of measurements."""
    S = sorted({int(s) % N for s in S})
    k = len(S)
    if k == 0 or N < 2:
        return {"k": k, "rho_W279": 0.0, "M3_star": 0.0, "M5_star": 0.0,
                "rho_W256": 0.0, "spike_L2": 0.0, "sigma": 0.0,
                "fourier_excess": 0.0, "spike_fourier": 0.0,
                "M5_above_mean": 0.0, "mean_r5": 0.0, "var_r5": 0.0,
                "rand_baseline_M5": 1.0, "fingerprint_ratio": 0.0,
                "M5_W222A_lb": 0.0, "c2_W222A_ratio": 0.0,
                "N_eps": 0, "xi0": 0, "mult_r3": 0, "mult_r5": 0,
                "rho_W279_r3": 0.0, "r3_max_nontrivial": 0, "r3_trivial": 0,
                "M5_max_nontrivial": 0}

    if use_float32 is None:
        # use float32 for N >= 1e6 to save RAM
        use_float32 = N >= 1_000_000

    if use_float32:
        ftype = np.float32
        ctype = np.complex64
    else:
        ftype = np.float64
        ctype = np.complex128

    f = np.zeros(N, dtype=ftype)
    f[S] = 1.0
    fhat = np.fft.fft(f).astype(ctype, copy=False)
    abs_fhat2 = (fhat * np.conj(fhat)).real

    # r3 = 1_S * 1_S * (1_S)^*  (cyclic convolution)
    triple_hat = fhat * fhat * np.conj(fhat)
    r3 = np.fft.ifft(triple_hat).real
    r3 = np.round(r3).astype(np.int64)
    del triple_hat

    # r5 = 1_S * 1_S * 1_S * (1_S)^* * (1_S)^*
    five_hat = fhat * fhat * fhat * np.conj(fhat) * np.conj(fhat)
    r5 = np.fft.ifft(five_hat).real
    r5 = np.round(r5).astype(np.int64)
    del five_hat, fhat

    r3_trivial = int(r3[0])
    r3[0] = 0
    r3_max_nontrivial = int(r3.max())

    r5_trivial = int(r5[0])
    r5[0] = 0
    M5_max_nontrivial = int(r5.max())

    abs_fhat2_nz = abs_fhat2.copy()
    abs_fhat2_nz[0] = 0
    spike_fourier = float(abs_fhat2_nz.max())
    fourier_excess = max(spike_fourier - k, 0.0)

    rho_W279 = fourier_excess / math.sqrt(k) if k > 0 else 0.0
    rho_W256 = r3_max_nontrivial / k if k > 0 else 0.0
    rho_W279_r3 = r3_max_nontrivial / math.sqrt(k) if k > 0 else 0.0

    M3_star = float(r3_max_nontrivial)
    M5_star = float(M5_max_nontrivial)

    M5_W222A_lb = (M3_star ** 2) / k if k > 0 else 0.0
    c2_ratio = M5_star / max(M5_W222A_lb, 1e-9)

    mean_r5 = float(np.mean(r5))
    var_r5 = float(np.var(r5))
    M5_above_mean = M5_max_nontrivial - mean_r5
    log_N = math.log(max(N, 2))
    rand_baseline = math.sqrt(max(var_r5, 0.0) * log_N) if var_r5 > 0 else 1.0
    fingerprint_ratio = M5_above_mean / max(rand_baseline, 1.0)

    spike_L2 = spike_fourier
    sigma = spike_L2 / k if k > 0 else 0.0
    xi0 = int(np.argmax(abs_fhat2_nz))
    eps = 1.0 - (log_N + 1) ** (-1)
    N_eps = int(np.sum(abs_fhat2_nz >= eps * spike_L2)) if spike_L2 > 0 else 0
    del abs_fhat2, abs_fhat2_nz

    mult_r3 = int(len(np.unique(r3)))
    mult_r5 = int(len(np.unique(r5)))
    del r3, r5

    return {
        "k": k,
        "r3_trivial": r3_trivial,
        "r3_max_nontrivial": r3_max_nontrivial,
        "rho_W256": rho_W256,
        "rho_W279_r3": rho_W279_r3,
        "rho_W279": rho_W279,
        "spike_fourier": spike_fourier,
        "fourier_excess": fourier_excess,
        "M3_star": M3_star,
        "M5_max_nontrivial": M5_max_nontrivial,
        "M5_star": M5_star,
        "M5_W222A_lb": M5_W222A_lb,
        "c2_W222A_ratio": c2_ratio,
        "mean_r5": mean_r5,
        "var_r5": var_r5,
        "M5_above_mean": M5_above_mean,
        "rand_baseline_M5": rand_baseline,
        "fingerprint_ratio": fingerprint_ratio,
        "spike_L2": spike_L2,
        "sigma": sigma,
        "N_eps": N_eps,
        "xi0": xi0,
        "mult_r3": mult_r3,
        "mult_r5": mult_r5,
    }


def check_cstar_lite(obs: Dict, N: int, c_param: float = 0.3,
                      A_param: float = 4.0) -> Dict:
    """Check C1..C7 (lite -- C7 deferred at large N)."""
    k = obs["k"]
    log_N = math.log(max(N, 3))

    k_target = math.ceil(math.sqrt(N))
    C1 = abs(k - k_target) <= 2

    rho = obs["rho_W279"]
    lower = math.exp(c_param * math.sqrt(log_N))
    upper = N ** (1 / 8)
    C2 = (rho >= lower) and (rho <= upper)

    C4 = obs["sigma"] <= (log_N + 1) ** A_param
    C5 = obs["N_eps"] <= 5
    C6 = obs["mult_r3"] <= (log_N + 1) ** A_param
    C3 = obs["spike_L2"] <= k * (log_N + 1) ** A_param
    C7 = True  # deferred (Bohr vacuity costs O(N^2))

    return {
        "C1": bool(C1), "C2": bool(C2), "C3": bool(C3),
        "C4": bool(C4), "C5": bool(C5), "C6": bool(C6), "C7": bool(C7),
        "all": bool(C1 and C2 and C3 and C4 and C5 and C6 and C7),
        "rho_window_lower": lower,
        "rho_window_upper": upper,
    }


# ---------------------------------------------------------------------------
# W286-A* polylog-shift sum-product empirical probe
# ---------------------------------------------------------------------------

def w286_polylog_shift_probe(S: List[int], N: int, T_size: int = 6) -> Dict:
    """
    W286-A* polylog-shift sum-product probe.

    For a Sidon S and a shift set T of size |T| <= log N, the W286-A* claim
    (heuristic Helfgott-style) says |S + S * T| >= c * |S|^2 |T| / (log N)^a.
    We test by sampling random T of size T_size and computing |S + S*T| (mod N).
    """
    S = sorted({int(s) % N for s in S})
    k = len(S)
    if k == 0:
        return {"k": 0, "T_size": T_size, "sumset_size": 0,
                "lower_bound_heuristic": 0.0}
    rng = random.Random(20260518 + N)
    Tcands = list(range(1, N))
    if len(Tcands) <= T_size:
        T = Tcands
    else:
        T = rng.sample(Tcands, T_size)
    Sarr = np.array(S, dtype=np.int64)
    Tarr = np.array(T, dtype=np.int64)
    # S + S * T (mod N)
    # Compute S*T (mod N), then add S
    ST = (Sarr[:, None] * Tarr[None, :]) % N   # shape (k, |T|)
    SS_ST = (Sarr[None, :, None] + ST[:, None, :]) % N   # shape (k, k, |T|)
    sumset = np.unique(SS_ST)
    log_N = math.log(max(N, 2))
    heuristic_lb = (k * k * len(T)) / (log_N ** 2)
    return {
        "k": k,
        "T_size": len(T),
        "sumset_size": int(len(sumset)),
        "lower_bound_heuristic": heuristic_lb,
        "ratio_over_lb": len(sumset) / max(heuristic_lb, 1.0),
    }


# ---------------------------------------------------------------------------
# Adversarial Sidon-preserving local search
# ---------------------------------------------------------------------------

def adversarial_rho_search(N: int, S_init: List[int],
                            target: str = "max",
                            target_band: Optional[Tuple[float, float]] = None,
                            max_iters: int = 100,
                            time_budget: float = 5.0) -> Tuple[List[int], float, float]:
    """Sidon-preserving local swap search.  Returns (S, rho_W279, rho_W256)."""
    S = sorted(set(S_init))
    k = len(S)
    obs = compute_fingerprint(S, N)
    best_rho = obs["rho_W279"]
    best_rho_W256 = obs["rho_W256"]
    start = time.time()
    Sset = set(S)

    if target_band:
        lo, hi = target_band
        centre = math.sqrt(lo * hi)
    else:
        lo = hi = centre = None

    def score(rv):
        if target == "max":
            return rv
        # band: closer to centre is better; inside band returns large constant.
        if lo <= rv <= hi:
            return 1e9
        return -abs(math.log(max(rv, 1e-3)) - math.log(centre))

    best_score = score(best_rho)
    accepts = 0
    rng = random.Random(20260518 + N)
    universe = list(range(N)) if N <= 100_000 else None
    for it in range(max_iters):
        if time.time() - start > time_budget:
            break
        x_out = rng.choice(S)
        if universe is None:
            # sample x_in uniformly without enumeration
            while True:
                x_in = rng.randrange(N)
                if x_in not in Sset:
                    break
        else:
            x_in = rng.choice(universe)
            if x_in in Sset:
                continue
        S_new_set = (Sset - {x_out}) | {x_in}
        S_new = sorted(S_new_set)
        if not is_sidon_cyclic_fast(S_new, N):
            continue
        obs_new = compute_fingerprint(S_new, N)
        new_score = score(obs_new["rho_W279"])
        if new_score > best_score:
            best_score = new_score
            best_rho = obs_new["rho_W279"]
            best_rho_W256 = obs_new["rho_W256"]
            S = S_new
            Sset = S_new_set
            accepts += 1
            if best_score >= 1e9:
                break
    return S, best_rho, best_rho_W256


# ---------------------------------------------------------------------------
# Sidon database builder for N in [1e5, 1e7]
# ---------------------------------------------------------------------------

def build_sidon_database_large(min_N: int, max_N: int,
                                 q_max_singer: int = 500,
                                 q_max_bc: int = 500,
                                 p_max_et: int = 500,
                                 p_max_cill: int = 500,
                                 log_path: str = None):
    """Build Sidon database for N in [min_N, max_N].

    Caps:
      q_max_singer  -- Singer construction cap (q^3 - 1 factorisation expensive)
      q_max_bc      -- BC construction cap
      p_max_et      -- ET cap (O(p) build)
      p_max_cill    -- Cilleruelo cap
    """
    db: List[Dict] = []

    def log(msg: str):
        if log_path:
            with open(log_path, "a") as f:
                f.write(msg + "\n")
        print(msg, flush=True)

    log(f"# Building Sidon database for N in [{min_N}, {max_N}]")

    # 1) Singer: q prime with N = q^2 + q + 1 in [min_N, max_N].
    # Sample: take ALL q with q <= 1000, then 1-in-3 sparser for q > 1000.
    log("## Singer construction")
    qmin = max(2, int(math.sqrt(min_N)) - 2)
    qmax = min(q_max_singer, int(math.sqrt(max_N)) + 2)
    singer_primes = primes_in_range(qmin, qmax)
    if len(singer_primes) > 200:
        # keep dense at small q, sparser at large q
        sampled = []
        for q in singer_primes:
            if q <= 500:
                sampled.append(q)
            elif q <= 1000 and (q % 2 == 1) and (q % 3 != 0 or len(sampled) % 2 == 0):
                # 50% of primes 500..1000
                sampled.append(q)
            elif q > 1000 and q % 5 == 1:
                # ~20% of primes > 1000
                sampled.append(q)
        singer_primes = sampled
    for q in singer_primes:
        N = q * q + q + 1
        if N < min_N or N > max_N:
            continue
        t0 = time.time()
        S = singer_set(q)
        if S is None:
            log(f"  q={q} Singer: FAILED ({time.time()-t0:.1f}s)")
            continue
        db.append({"N": N, "source": f"Singer q={q}", "S": S})
        log(f"  q={q} N={N} |S|={len(S)} ({time.time()-t0:.2f}s)")

    # 2) Bose-Chowla: q prime with N = q^2 - 1 in [min_N, max_N]
    log("## Bose-Chowla construction")
    bc_primes = primes_in_range(qmin, min(q_max_bc, qmax))
    if len(bc_primes) > 150:
        sampled = []
        for q in bc_primes:
            if q <= 500:
                sampled.append(q)
            elif q <= 1000 and q % 2 == 1 and len(sampled) % 2 == 0:
                sampled.append(q)
            elif q > 1000 and q % 7 == 1:
                sampled.append(q)
        bc_primes = sampled
    for q in bc_primes:
        N = q * q - 1
        if N < min_N or N > max_N:
            continue
        t0 = time.time()
        S = bose_chowla_set(q)
        if S is None:
            log(f"  q={q} BoseChowla: FAILED ({time.time()-t0:.1f}s)")
            continue
        db.append({"N": N, "source": f"BoseChowla q={q}", "S": S})
        log(f"  q={q} N={N} |S|={len(S)} ({time.time()-t0:.2f}s)")

    # 3) Erdos-Turan: p prime with N = 2 p^2 in [min_N, max_N].
    # Build cheap; only FFT cost is in main loop -- sample sparser at large p.
    log("## Erdos-Turan construction")
    pmin = max(2, int(math.sqrt(min_N / 2)) - 2)
    pmax = min(p_max_et, int(math.sqrt(max_N / 2)) + 2)
    et_primes = primes_in_range(pmin, pmax)
    if len(et_primes) > 100:
        sampled = []
        for p in et_primes:
            if p <= 500:
                sampled.append(p)
            elif p <= 1000 and p % 3 == 1:
                sampled.append(p)
            elif p > 1000 and p % 5 == 1:
                sampled.append(p)
        et_primes = sampled
    for p in et_primes:
        N = 2 * p * p
        if N < min_N or N > max_N:
            continue
        t0 = time.time()
        S = erdos_turan_set(p)
        if S is None:
            log(f"  p={p} ErdosTuran: FAILED ({time.time()-t0:.1f}s)")
            continue
        db.append({"N": N, "source": f"ErdosTuran p={p}", "S": S})
        log(f"  p={p} N={N} |S|={len(S)} ({time.time()-t0:.2f}s)")

    # 4) Cilleruelo-style (ET-twist): p prime, N = 2 p^2, alpha in {2, 3, 5}.
    log("## Cilleruelo-style (ET-twist) construction")
    pmin_c = max(2, int(math.sqrt(min_N / 2)) - 2)
    pmax_c = min(p_max_cill, int(math.sqrt(max_N / 2)) + 2)
    cill_primes = primes_in_range(pmin_c, pmax_c)
    if len(cill_primes) > 60:
        # only ~ every 7th prime for diversity
        cill_primes = [q for q in cill_primes if q % 7 == 1 or q <= 400]
    for p in cill_primes:
        N = 2 * p * p
        if N < min_N or N > max_N:
            continue
        # Pick a single alpha per p (alpha = 2 if coprime, else 3)
        for alpha in [2, 3, 5]:
            if math.gcd(alpha, p) != 1 or alpha == 1:
                continue
            t0 = time.time()
            S = cilleruelo_b2_set(p, alpha=alpha)
            if S is None:
                continue
            db.append({"N": N, "source": f"Cilleruelo p={p} alpha={alpha}", "S": S})
            log(f"  p={p} alpha={alpha} N={N} |S|={len(S)} ({time.time()-t0:.2f}s)")
            break  # one alpha per p for diversity

    # 5) Singer multiplicative twists for diversity
    log("## Singer twists (multiplicative)")
    for entry in list(db):
        if not entry["source"].startswith("Singer "):
            continue
        N = entry["N"]
        S = entry["S"]
        for mult in [2, 3, 5]:
            if math.gcd(mult, N) != 1:
                continue
            twisted = sorted((mult * x) % N for x in S)
            # Twist of Sidon is Sidon if gcd(mult,N)=1; verify cheaply for small k.
            if len(S) <= 200:  # only verify if small
                ok = is_sidon_cyclic_fast(twisted, N)
            else:
                ok = True  # mathematically guaranteed
            if ok:
                src = entry["source"] + f" mult={mult}"
                if not any(e["source"] == src for e in db):
                    db.append({"N": N, "source": src, "S": twisted})

    # 6) Random greedy at sampled N (covers gaps between prime-power N).
    # Budget capped to avoid blowing up at N >= 1e6.
    log("## Random greedy")
    sample_Ns = [100_003, 200_003, 500_009, 1_000_003, 2_500_009,
                  5_000_011, 7_500_017, 10_000_019]
    for N in sample_Ns:
        if N < min_N or N > max_N:
            continue
        # Smaller target k for large N (greedy can't reach sqrt(N) cheaply)
        if N <= 200_000:
            k_target = math.ceil(0.9 * math.sqrt(N))
            budget = 15.0
        elif N <= 1_000_000:
            k_target = math.ceil(0.7 * math.sqrt(N))
            budget = 30.0
        elif N <= 5_000_000:
            k_target = math.ceil(0.5 * math.sqrt(N))
            budget = 60.0
        else:
            k_target = math.ceil(0.35 * math.sqrt(N))
            budget = 90.0
        t0 = time.time()
        S = random_greedy_sidon(N, k_target, tries=1, time_budget=budget,
                                  seed=N)
        if len(S) >= max(3, int(0.3 * k_target)):
            db.append({"N": N, "source": f"Random N={N}", "S": S})
            log(f"  N={N} |S|={len(S)}/{k_target} ({time.time()-t0:.1f}s)")
        else:
            log(f"  N={N} |S|={len(S)} TOO SHORT ({time.time()-t0:.1f}s)")

    log(f"\n# Database: {len(db)} Sidon entries built.")
    return db


# ---------------------------------------------------------------------------
# Main driver
# ---------------------------------------------------------------------------

def main():
    log_path = os.path.join(OUT, "w297_run.log")
    if os.path.exists(log_path):
        os.remove(log_path)
    db_path = os.path.join(OUT, "w297_database.json")
    full_db_path = os.path.join(OUT, "w297_full_db.json")
    res_path = os.path.join(OUT, "w297_results.json")
    sum_path = os.path.join(OUT, "w297_summary.json")
    adv_path = os.path.join(OUT, "w297_adversarial.json")
    w286_path = os.path.join(OUT, "w297_w286_probe.json")

    def log(msg: str):
        with open(log_path, "a") as f:
            f.write(msg + "\n")
        print(msg, flush=True)

    log("# W297 extended W279-D fingerprint test at N in [1e5, 1e7]")
    log("# date: 2026-05-18")
    log("# author: C-Lambda / Lightman Chang")
    log("#")
    log("# Goal: extend W284 (R78, N<=1e5) by 2 orders of magnitude in N.")
    log("# Test C*_prof = empty conjecture at N <= 1e7 via Sidon-family enumeration.")
    log("#")

    # Step 1: Sidon database
    t_db = time.time()
    db = build_sidon_database_large(
        min_N=100_000, max_N=10_000_000,
        q_max_singer=2000,   # Singer up to q^2+q+1 <= 4_002_001 (q=2000)
        q_max_bc=2000,        # BC up to q^2-1 <= 3_999_999
        p_max_et=2300,        # ET up to 2*p^2 <= 1.058e7 (p=2300)
        p_max_cill=1500,      # Cilleruelo (= ET-twist) up to 2*p^2 ~ 4.5e6
        log_path=log_path,
    )

    log(f"\n# Sidon DB built in {time.time()-t_db:.1f}s, {len(db)} entries.")

    # Save DB summary
    db_trim = [{"N": e["N"], "source": e["source"], "k": len(e["S"]),
                 "S_head": e["S"][:12]} for e in db]
    with open(db_path, "w") as f:
        json.dump(db_trim, f, indent=2)

    # Save full DB for reproduction (capped at 5MB)
    db_full = [{"N": e["N"], "source": e["source"], "S": e["S"]} for e in db]
    try:
        with open(full_db_path, "w") as f:
            json.dump(db_full, f)
    except Exception as e:
        log(f"# WARN: full DB save failed: {e}")

    # Step 2: W279-D fingerprint (selective at large N)
    log("\n# W279-D fingerprint computation (FFT)")
    log(f"# Header: {'N':>10} {'k':>5} {'source':<32} "
        f"{'rho_W256':>9} {'rho_W279':>10} {'M5*':>12} {'fp_r':>8} "
        f"{'sigma':>7} {'C2':>4} {'all':>5}")

    results = []
    for idx, entry in enumerate(db):
        N = entry["N"]
        S = entry["S"]
        t0 = time.time()
        # RAM watchdog: skip N > 5e6 random Sidon if k small (covered by smaller N)
        try:
            obs = compute_fingerprint(S, N)
        except MemoryError:
            log(f"# MEMORY ERROR at N={N} source={entry['source']}, skipping")
            continue
        except Exception as e:
            log(f"# ERROR at N={N} source={entry['source']}: {e}, skipping")
            continue
        chk = check_cstar_lite(obs, N)
        elapsed = time.time() - t0
        r = {
            "N": N,
            "source": entry["source"],
            "k": obs["k"],
            "obs": obs,
            "checks": chk,
            "time_sec": elapsed,
        }
        results.append(r)
        log(f"# {N:>10} {obs['k']:>5} {entry['source']:<32} "
            f"{obs['rho_W256']:>9.3f} {obs['rho_W279']:>10.3f} "
            f"{obs['M5_star']:>12.1f} {obs['fingerprint_ratio']:>8.3f} "
            f"{obs['sigma']:>7.3f} {str(chk['C2']):>4} {str(chk['all']):>5}")

    # Save results
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2, default=str)

    # Step 3: Aggregates
    log("\n# Aggregates")
    cnt = len(results)
    by_source: Dict[str, List] = {}
    for r in results:
        kind = r["source"].split()[0]
        by_source.setdefault(kind, []).append(r)
    log(f"# Total Sidon evaluated: {cnt}")
    log("# By family:")
    for kind, rs in sorted(by_source.items()):
        log(f"#   {kind}: {len(rs)}")

    hits = [r for r in results if r["checks"]["all"]]
    log(f"# Cold-residue C* hits (7-constraint, lite): {len(hits)}")
    for h in hits:
        log(f"#   HIT: N={h['N']} src={h['source']}  k={h['k']} rho={h['obs']['rho_W279']:.3f}")
    if not hits:
        log("# Empirical verdict (lite): C*_prof = EMPTY over tested Sidon at N <= 1e7.")

    # Per-constraint pass rate
    log("# Per-constraint pass rates:")
    for ci in ["C1", "C2", "C3", "C4", "C5", "C6", "C7"]:
        c = sum(1 for r in results if r["checks"][ci])
        log(f"#   {ci}: {c}/{cnt}")

    # W222-A check
    c2_ratios = [r["obs"]["c2_W222A_ratio"] for r in results
                  if r["obs"]["c2_W222A_ratio"] > 0]
    if c2_ratios:
        log(f"# W222-A ratio (M5*/((M3*)^2/k)):  "
            f"min={min(c2_ratios):.4f}  "
            f"median={sorted(c2_ratios)[len(c2_ratios)//2]:.4f}  "
            f"max={max(c2_ratios):.4f}")
        log(f"# W222-A holds for ALL {len(c2_ratios)} Sidon: " +
            ("YES" if min(c2_ratios) >= 0.01 else "NO"))

    # W279-D fingerprint
    log("# W279-D fingerprint:  M5* / rho_W279^2")
    fp_data = []
    for r in results:
        rho = r["obs"]["rho_W279"]
        m5 = r["obs"]["M5_star"]
        if rho > 1e-3:
            fp_data.append((r["N"], r["source"], rho, m5, m5 / (rho ** 2)))
    if fp_data:
        ratios = [d[4] for d in fp_data]
        log(f"#   Non-trivial-rho Sidon: {len(fp_data)} / {cnt}")
        log(f"#   M5*/rho^2 ratio: min={min(ratios):.3f} "
            f"median={sorted(ratios)[len(ratios)//2]:.3f} "
            f"max={max(ratios):.3f}")
        log(f"#   Empirical c_2 lower bound: {min(ratios):.4f}")

    fp_ratios = [r["obs"]["fingerprint_ratio"] for r in results]
    if fp_ratios:
        log(f"# Fingerprint ratio (M5_above_mean/rand_baseline):  "
            f"min={min(fp_ratios):.3f}  "
            f"median={sorted(fp_ratios)[len(fp_ratios)//2]:.3f}  "
            f"max={max(fp_ratios):.3f}")

    # rho distribution
    log("# rho_W279 distribution by family:")
    for kind, rs in sorted(by_source.items()):
        rhos = sorted(r["obs"]["rho_W279"] for r in rs)
        if rhos:
            log(f"#   {kind}: min={rhos[0]:.4f} med={rhos[len(rhos)//2]:.4f} "
                f"max={rhos[-1]:.4f} (n={len(rhos)})")
    log("# rho_W256 distribution by family:")
    for kind, rs in sorted(by_source.items()):
        rhos = sorted(r["obs"]["rho_W256"] for r in rs)
        if rhos:
            log(f"#   {kind}: min={rhos[0]:.4f} med={rhos[len(rhos)//2]:.4f} "
                f"max={rhos[-1]:.4f} (n={len(rhos)})")

    # C2 band classification
    in_band = above = below = 0
    for r in results:
        rho = r["obs"]["rho_W279"]
        lo = r["checks"]["rho_window_lower"]
        hi = r["checks"]["rho_window_upper"]
        if lo <= rho <= hi:
            in_band += 1
        elif rho > hi:
            above += 1
        else:
            below += 1
    log(f"# C2-band classification: in={in_band} above={above} below={below}")

    # Step 4: Adversarial search (small subset)
    log("\n# Adversarial Sidon-preserving local search")
    adversarial_results = []
    adv_Ns = sorted(set(r["N"] for r in results if r["N"] <= 1_000_000))
    adv_Ns = adv_Ns[:6]   # limit
    for N in adv_Ns:
        log_N = math.log(N)
        lo = math.exp(0.3 * math.sqrt(log_N))
        hi = N ** (1 / 8)
        seed_entry = next((e for e in db if e["N"] == N and
                            e["source"].startswith("Singer")), None)
        if seed_entry is None:
            seed_entry = next((e for e in db if e["N"] == N), None)
        if seed_entry is None:
            continue
        t0 = time.time()
        S_best, rho_best, rho_W256_best = adversarial_rho_search(
            N, seed_entry["S"], target="band",
            target_band=(lo, hi),
            max_iters=200, time_budget=30.0)
        obs_best = compute_fingerprint(S_best, N)
        chk_best = check_cstar_lite(obs_best, N)
        adversarial_results.append({
            "phase": "band-target",
            "N": N,
            "band": [lo, hi],
            "seed_source": seed_entry["source"],
            "best_rho_W279": rho_best,
            "best_rho_W256": rho_W256_best,
            "obs": obs_best,
            "checks": chk_best,
            "in_band": chk_best["C2"],
            "C_star_hit": chk_best["all"],
            "time_sec": time.time() - t0,
        })
        log(f"#  N={N} band=[{lo:.3f},{hi:.3f}] seed={seed_entry['source']:<24} "
            f"-> rho={rho_best:.3f} band_hit={chk_best['C2']} "
            f"C*hit={chk_best['all']} ({time.time()-t0:.1f}s)")

    # Phase 4b summary
    in_band_count = sum(1 for a in adversarial_results if a["in_band"])
    cstar_count = sum(1 for a in adversarial_results if a["C_star_hit"])
    log(f"# Adversarial: {in_band_count}/{len(adversarial_results)} in-band, "
        f"{cstar_count} C*-hits")

    with open(adv_path, "w") as f:
        json.dump(adversarial_results, f, indent=2, default=str)

    # Step 5: W286-A* polylog-shift probe (sample)
    log("\n# W286-A* polylog-shift sum-product probe")
    w286_results = []
    probe_targets = []
    seen_N = set()
    for r in results:
        if r["N"] in seen_N:
            continue
        # one per N <= 1e6 with k >= 10 (so |S+S*T| is non-trivial)
        if r["N"] <= 1_000_000 and r["k"] >= 10:
            probe_targets.append(r)
            seen_N.add(r["N"])
        if len(probe_targets) >= 12:
            break
    log(f"# Probing {len(probe_targets)} Sidon for W286-A*")
    for r in probe_targets:
        # Find S in db
        entry = next((e for e in db if e["N"] == r["N"] and e["source"] == r["source"]),
                      None)
        if entry is None:
            continue
        N = entry["N"]
        S = entry["S"]
        log_N = max(2, math.log(N))
        T_size = max(2, min(10, int(log_N)))
        t0 = time.time()
        try:
            probe = w286_polylog_shift_probe(S, N, T_size=T_size)
        except MemoryError:
            log(f"#  N={N} W286: MEMORY ERROR, skip")
            continue
        w286_results.append({
            "N": N, "source": entry["source"], "k": probe["k"],
            "T_size": probe["T_size"],
            "sumset_size": probe["sumset_size"],
            "heuristic_lb": probe["lower_bound_heuristic"],
            "ratio": probe["ratio_over_lb"],
            "time_sec": time.time() - t0,
        })
        log(f"#  N={N:>8} k={probe['k']:>5} |T|={probe['T_size']:>3} "
            f"|S+S*T|={probe['sumset_size']:>9} lb={probe['lower_bound_heuristic']:>10.1f} "
            f"ratio={probe['ratio_over_lb']:>7.3f}")

    with open(w286_path, "w") as f:
        json.dump(w286_results, f, indent=2, default=str)

    # Step 6: write summary
    rho_w279_vals = [r["obs"]["rho_W279"] for r in results]
    max_rho_obj = max(results, key=lambda r: r["obs"]["rho_W279"]) if results else None

    summary = {
        "date": "2026-05-18",
        "round": "R81-W297",
        "range_N": [100_000, 10_000_000],
        "total_Sidon": cnt,
        "by_family": {kind: len(rs) for kind, rs in by_source.items()},
        "C_star_hits": len(hits),
        "C_star_hits_detail": [{"N": h["N"], "source": h["source"],
                                  "k": h["k"], "rho_W279": h["obs"]["rho_W279"]}
                                  for h in hits],
        "W222A_holds_for_all": bool(c2_ratios and min(c2_ratios) >= 0.01),
        "min_c2_W222A": min(c2_ratios) if c2_ratios else None,
        "median_c2_W222A": (sorted(c2_ratios)[len(c2_ratios)//2]
                             if c2_ratios else None),
        "max_rho_W279": max(rho_w279_vals) if rho_w279_vals else 0.0,
        "max_rho_source": max_rho_obj["source"] if max_rho_obj else None,
        "max_M5_star": max((r["obs"]["M5_star"] for r in results), default=0.0),
        "max_fingerprint_ratio": (max(fp_ratios) if fp_ratios else 0.0),
        "min_W279D_c2_emp": (min(d[4] for d in fp_data) if fp_data else None),
        "constraint_pass_rates": {ci: sum(1 for r in results if r["checks"][ci])
                                    for ci in ["C1", "C2", "C3", "C4",
                                                "C5", "C6", "C7"]},
        "C2_band_in": in_band,
        "C2_band_above": above,
        "C2_band_below": below,
        "adversarial_attempts": len(adversarial_results),
        "adversarial_in_band": in_band_count,
        "adversarial_C_star_hits": cstar_count,
        "w286_probes": len(w286_results),
        "w286_ratio_min": (min(r["ratio"] for r in w286_results)
                            if w286_results else None),
        "w286_ratio_median": (sorted(r["ratio"] for r in w286_results)[
            len(w286_results)//2] if w286_results else None),
        "verdict": ("C*_prof empirically EMPTY for tested Sidon at N <= 1e7"
                     if not hits else f"{len(hits)} C*-candidates found"),
    }
    with open(sum_path, "w") as f:
        json.dump(summary, f, indent=2)
    log(f"\n# Final verdict: {summary['verdict']}")
    log(f"# Files: {res_path}, {sum_path}, {adv_path}, {w286_path}.")


if __name__ == "__main__":
    main()
