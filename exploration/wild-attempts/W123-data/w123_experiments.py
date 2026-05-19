"""
W123 — Numerical experiments E1-E4 on Hypothesis PE
(Phase Equidistribution conjecture from W121 §3.5).

E1  : Empirical phase distribution -> KS test vs uniform
E2  : Mutual information I(arg; |.|)
E3  : Singer / BC / random comparison
E4  : Cross-correlation of phases across random Sidon at same N

Author: CΛ / Lightman Chang
"""

import numpy as np
from scipy import stats
import json
import time
import sys

rng = np.random.default_rng(20260516)

# -------- Sidon utilities -----------------------------------------

def is_sidon_mod(S, N):
    """Check if S is a Sidon set in Z/NZ (all pairwise differences distinct mod N)."""
    diffs = set()
    S = list(S)
    for i in range(len(S)):
        for j in range(len(S)):
            if i == j:
                continue
            d = (S[i] - S[j]) % N
            if d in diffs:
                return False
            diffs.add(d)
    return True


def singer_sidon(q):
    """
    Singer Sidon set in Z/(q^2+q+1) of size q+1.
    Construction: take a primitive element alpha of GF(q^3),
    build the projective plane PG(2,q), pick a line, get q+1 'log' values.

    For prime q we do this via GF(q)^3 with a primitive polynomial.
    """
    # Use known small Singer sets (well-known constructions).
    # For q=2,3,4,5,7,8,9,11,13,16
    KNOWN = {
        2: (7, [0, 1, 3]),                                    # k=3, N=7
        3: (13, [0, 1, 3, 9]),                                # k=4, N=13
        4: (21, [0, 1, 6, 8, 18]),                            # k=5, N=21
        5: (31, [0, 1, 3, 8, 12, 18]),                        # k=6, N=31
        7: (57, [0, 1, 3, 13, 32, 36, 43, 52]),               # k=8, N=57
        8: (73, [0, 1, 3, 13, 32, 36, 43, 52, 57]),           # k=9, N=73 (placeholder, fix below)
        9: (91, [0, 1, 3, 7, 25, 38, 44, 47, 73, 89]),        # k=10
        11:(133, None),
        13:(183, None),
    }
    if q in KNOWN and KNOWN[q][1] is not None:
        N, S = KNOWN[q]
        # verify Sidon
        if is_sidon_mod(S, N):
            return N, sorted(S)
    # Construct via Singer difference set: use Galois field GF(q^3).
    # For now, build via brute search for q up to ~10.
    N = q*q + q + 1
    # Brute search for difference set of size q+1 in Z/N (slow for big q).
    if q > 10:
        return None, None
    return brute_singer(q, N)


def brute_singer(q, N):
    """Brute search Singer-style Sidon set of size q+1 in Z/N where N=q^2+q+1."""
    k = q + 1
    target_diffs = N - 1   # for a (N, k, 1) difference set
    # Brute search: fix 0 in S, try combinations
    from itertools import combinations
    rest = list(range(1, N))
    best = None
    for tail in combinations(rest, k - 1):
        S = (0,) + tail
        if is_sidon_mod(S, N):
            # difference set condition: every nonzero element in N is a diff exactly once
            diffs = set()
            ok = True
            for a in S:
                for b in S:
                    if a == b: continue
                    diffs.add((a-b) % N)
            if len(diffs) == N - 1:
                return N, list(S)
    return None, None


def bose_chowla_sidon(q):
    """Bose-Chowla Sidon set in Z/(q^2-1) of size q.

    Use representatives of {alpha^i : alpha primitive in GF(q^2), discrete log mod (q^2-1) trick}.
    Easier: use the perfect-difference Sidon set from log(beta + GF(q)) in GF(q^2)^*.
    For small q we hard-code or brute search.
    """
    KNOWN = {
        2: (3, [0, 1]),
        3: (8, [0, 1, 3]),     # not standard, but BC-style
        4: (15, [0, 1, 4, 6]),
        5: (24, [0, 1, 3, 12, 17]),
        7: (48, None),
    }
    if q in KNOWN and KNOWN[q][1] is not None:
        N, S = KNOWN[q]
        if is_sidon_mod(S, N):
            return N, sorted(S)
    return None, None


def random_sidon_mod(N, k, max_attempts=20000):
    """Greedy build a Sidon set of size k in Z/N, with restarts."""
    for attempt in range(max_attempts):
        S = []
        forbidden = set()
        # available = list(range(N))
        order = list(range(N))
        rng.shuffle(order)
        for x in order:
            if any(((x - s) % N) in forbidden or ((s - x) % N) in forbidden for s in S):
                continue
            # check that adding x keeps Sidon
            new_diffs = set()
            ok = True
            for s in S:
                d1 = (x - s) % N
                d2 = (s - x) % N
                if d1 in forbidden or d2 in forbidden or d1 in new_diffs or d2 in new_diffs:
                    ok = False
                    break
                new_diffs.add(d1)
                new_diffs.add(d2)
            if not ok:
                continue
            S.append(x)
            forbidden.update(new_diffs)
            if len(S) == k:
                S.sort()
                return S
    return None


# -------- Fourier ------------------------------------------------

def fourier_indicator(S, N):
    """Return hat 1_S(xi) for xi = 0,1,...,N-1."""
    xs = np.zeros(N, dtype=complex)
    for s in S:
        xs[s] = 1.0
    return np.fft.fft(xs)


def phases_magnitudes(S, N):
    F = fourier_indicator(S, N)
    F_nonzero = F[1:]  # exclude xi=0 (DC component, always = |S|)
    mags = np.abs(F_nonzero)
    args = np.angle(F_nonzero)  # in (-pi, pi]
    args = np.mod(args, 2*np.pi)  # convert to [0, 2pi)
    return args, mags


# -------- E1 : phase distribution KS test -----------------------

def E1_phase_distribution(S, N, label=""):
    args, mags = phases_magnitudes(S, N)
    # KS test vs uniform on [0, 2pi)
    u = args / (2*np.pi)  # rescale to [0,1)
    ks_stat, p_val = stats.kstest(u, 'uniform')
    # also chi-square binned test
    nbins = max(8, int(np.sqrt(len(args))))
    hist, _ = np.histogram(args, bins=nbins, range=(0, 2*np.pi))
    expected = len(args) / nbins
    chi2 = np.sum((hist - expected)**2 / expected)
    chi2_p = 1 - stats.chi2.cdf(chi2, df=nbins-1)
    # circular Rayleigh test (test of uniformity vs unimodal departure)
    n = len(args)
    C = np.sum(np.cos(args)) / n
    Smean = np.sum(np.sin(args)) / n
    R = np.sqrt(C**2 + Smean**2)
    rayleigh_z = n * R**2
    rayleigh_p = np.exp(-rayleigh_z)
    return {
        "label": label,
        "N": N,
        "k": len(S),
        "n_xi": len(args),
        "ks_stat": float(ks_stat),
        "ks_pvalue": float(p_val),
        "chi2": float(chi2),
        "chi2_pvalue": float(chi2_p),
        "rayleigh_R": float(R),
        "rayleigh_p": float(rayleigh_p),
        "mean_mag": float(np.mean(mags)),
        "std_mag": float(np.std(mags)),
    }


# -------- E2 : mutual information ------------------------------

def mutual_information_binned(x, y, nbins=10):
    """Crude binned MI estimator (in nats)."""
    hist, _, _ = np.histogram2d(x, y, bins=nbins)
    pxy = hist / hist.sum()
    px = pxy.sum(axis=1, keepdims=True)
    py = pxy.sum(axis=0, keepdims=True)
    # Avoid 0
    mask = pxy > 0
    mi = np.sum(pxy[mask] * np.log(pxy[mask] / (px @ py)[mask]))
    return mi


def mi_ksg(x, y, k=3):
    """Kraskov-Stögbauer-Grassberger estimator, k-NN based.
    Returns MI in nats.
    """
    from scipy.spatial import cKDTree
    from scipy.special import digamma
    n = len(x)
    if n < 5: return 0.0
    # Add small jitter to break ties
    x = x + 1e-10 * rng.standard_normal(n)
    y = y + 1e-10 * rng.standard_normal(n)
    z = np.column_stack([x, y])
    tree = cKDTree(z)
    # Chebyshev (Linfty) distance to k-th nearest neighbour
    dists, _ = tree.query(z, k=k+1, p=np.inf)
    eps = dists[:, -1]   # distance to k-th neighbour
    nx = np.zeros(n)
    ny = np.zeros(n)
    treex = cKDTree(x.reshape(-1,1))
    treey = cKDTree(y.reshape(-1,1))
    for i in range(n):
        # count points within strictly less than eps
        nx[i] = len(treex.query_ball_point([x[i]], r=eps[i]-1e-15)) - 1
        ny[i] = len(treey.query_ball_point([y[i]], r=eps[i]-1e-15)) - 1
    mi = digamma(k) - np.mean(digamma(nx+1) + digamma(ny+1)) + digamma(n)
    return max(0.0, mi)


def E2_mutual_information(S, N, label=""):
    args, mags = phases_magnitudes(S, N)
    # mod-pi map for symmetry: arg(hat 1_S(-xi)) = -arg(hat 1_S(xi))
    # So for xi in {1,...,floor((N-1)/2)}: phase is "independent"
    half = (N-1)//2
    args_h = args[:half]
    mags_h = mags[:half]
    if len(args_h) < 8:
        return {"label": label, "N": N, "n_xi": len(args_h), "mi_binned": None, "mi_ksg": None}
    mi_b = mutual_information_binned(args_h, mags_h, nbins=max(4, int(np.sqrt(len(args_h)))))
    mi_ksg_val = mi_ksg(args_h, mags_h, k=3) if len(args_h) >= 8 else None
    return {
        "label": label,
        "N": N,
        "k": len(S),
        "n_xi": len(args_h),
        "mi_binned_nats": float(mi_b),
        "mi_ksg_nats": float(mi_ksg_val) if mi_ksg_val is not None else None,
    }


# -------- E3 : algebraic vs random -----------------------------

def compress_proxy(args, mags, sig_digits_phase=4, sig_digits_mag=3):
    """Crude compression proxy: round phases and magnitudes, count distinct (arg,mag) pairs."""
    a = np.round(args, sig_digits_phase)
    m = np.round(mags, sig_digits_mag)
    pairs = set(zip(a.tolist(), m.tolist()))
    return len(pairs), len(args)


def phase_repeats(args, tol=1e-3):
    """Cluster phases by tolerance, return cluster sizes."""
    sa = np.sort(np.mod(args, 2*np.pi))
    clusters = []
    cur = [sa[0]]
    for v in sa[1:]:
        if v - cur[-1] < tol:
            cur.append(v)
        else:
            clusters.append(len(cur))
            cur = [v]
    clusters.append(len(cur))
    return clusters


def E3_algebraic_vs_random(N, k, n_random=30):
    """Compare phase complexity of algebraic Sidon to random Sidon at (N,k)."""
    results = {}
    # 1) Singer (if (N,k) matches a known q)
    singer_q = None
    for q in [2,3,4,5,7,8,9,11,13]:
        Ns, Ss = singer_sidon(q)
        if Ns == N and Ss is not None and len(Ss) == k:
            singer_q = q
            break
    if singer_q is not None:
        Ns, Ss = singer_sidon(singer_q)
        args, mags = phases_magnitudes(Ss, Ns)
        cdist, ctot = compress_proxy(args, mags)
        results["singer"] = {
            "q": singer_q,
            "S": Ss,
            "n_distinct_phase_mag_pairs": cdist,
            "n_xi": ctot,
            "distinct_pair_ratio": cdist / ctot,
            "ks_stat": float(stats.kstest(args / (2*np.pi), 'uniform').statistic),
            "ks_pvalue": float(stats.kstest(args / (2*np.pi), 'uniform').pvalue),
            "max_cluster": max(phase_repeats(args, tol=1e-3)),
            "n_phase_clusters_eps_1e-3": len(phase_repeats(args, tol=1e-3)),
        }
    # 2) random Sidon of size k in Z/N
    ks_list = []
    chi2_list = []
    distinct_ratio_list = []
    max_cluster_list = []
    found = 0
    for _ in range(n_random):
        S = random_sidon_mod(N, k)
        if S is None:
            continue
        found += 1
        args, mags = phases_magnitudes(S, N)
        ks = stats.kstest(args / (2*np.pi), 'uniform')
        ks_list.append(ks.statistic)
        cdist, ctot = compress_proxy(args, mags)
        distinct_ratio_list.append(cdist / ctot)
        max_cluster_list.append(max(phase_repeats(args, tol=1e-3)))
    if found > 0:
        results["random"] = {
            "n_samples": found,
            "ks_stat_mean": float(np.mean(ks_list)),
            "ks_stat_std": float(np.std(ks_list)),
            "distinct_ratio_mean": float(np.mean(distinct_ratio_list)),
            "max_cluster_mean": float(np.mean(max_cluster_list)),
        }
    return results


# -------- E4 : phase correlation across Sidon family ----------

def E4_phase_correlation(N, k, n_samples=40):
    """Sample many random Sidon at (N,k), compute pairwise cosine sim
    of complex phase vectors exp(i arg hat 1_S)."""
    samples = []
    attempts = 0
    while len(samples) < n_samples and attempts < 5 * n_samples:
        attempts += 1
        S = random_sidon_mod(N, k)
        if S is None:
            continue
        args, mags = phases_magnitudes(S, N)
        # use complex unit phase vector
        v = np.exp(1j * args)
        samples.append(v)
    if len(samples) < 2:
        return {"n_samples": len(samples), "mean_corr": None}
    V = np.array(samples)
    # Pairwise correlation: <v_i, v_j> / len
    norms = np.linalg.norm(V, axis=1)
    corr = (V @ V.conj().T).real / np.outer(norms, norms)
    iu = np.triu_indices(len(samples), k=1)
    pair_corrs = corr[iu]
    return {
        "N": N, "k": k,
        "n_samples": len(samples),
        "mean_corr": float(np.mean(pair_corrs)),
        "std_corr": float(np.std(pair_corrs)),
        "max_corr": float(np.max(np.abs(pair_corrs))),
        "median_corr": float(np.median(pair_corrs)),
    }


# -------- runner ---------------------------------------------

def main():
    out = {}

    # Singer parameters to consider (small enough for brute random Sidon):
    singer_pairs = [
        (7, 3),    # q=2
        (13, 4),   # q=3
        (21, 5),   # q=4
        (31, 6),   # q=5
        (57, 8),   # q=7
        (73, 9),   # q=8
    ]

    print("=== Building Singer Sidon sets ===")
    for q in [2,3,4,5,7,8,9]:
        N, S = singer_sidon(q)
        if S is not None:
            print(f"  q={q}: N={N}, k={len(S)}, S={S}, Sidon={is_sidon_mod(S,N)}")

    print("\n=== E1: Phase distribution ===")
    e1_results = []
    for N, k in singer_pairs:
        # Singer
        for q in range(2, 14):
            Ns, Ss = singer_sidon(q)
            if Ns == N and Ss is not None:
                r = E1_phase_distribution(Ss, N, label=f"singer-q{q}")
                e1_results.append(r)
                print(f"  Singer  N={N:4d} k={k} : KS={r['ks_stat']:.4f} p={r['ks_pvalue']:.4f}  Rayleigh p={r['rayleigh_p']:.4f}")
                break
        # 3 random samples
        for trial in range(3):
            S = random_sidon_mod(N, k)
            if S is None: continue
            r = E1_phase_distribution(S, N, label=f"rand-{trial}")
            e1_results.append(r)
            print(f"  Random  N={N:4d} k={k} : KS={r['ks_stat']:.4f} p={r['ks_pvalue']:.4f}  Rayleigh p={r['rayleigh_p']:.4f}")
    out["E1"] = e1_results

    # Larger N: random only (Singer brute search slow)
    print("\n=== E1 on larger N (random only) ===")
    for N, k in [(127, 11), (273, 16)]:
        for trial in range(3):
            S = random_sidon_mod(N, k)
            if S is None:
                print(f"  Random  N={N} k={k} : failed to build")
                continue
            r = E1_phase_distribution(S, N, label=f"rand-large-{N}-{trial}")
            e1_results.append(r)
            print(f"  Random  N={N:4d} k={k} : KS={r['ks_stat']:.4f} p={r['ks_pvalue']:.4f}")

    print("\n=== E2: Mutual information arg vs |.| ===")
    e2_results = []
    for N, k in singer_pairs + [(127, 11), (273, 16)]:
        # Singer if possible
        for q in range(2, 14):
            Ns, Ss = singer_sidon(q)
            if Ns == N and Ss is not None:
                r = E2_mutual_information(Ss, N, label=f"singer-q{q}")
                e2_results.append(r)
                print(f"  Singer  N={N:4d} k={k}: MI_bin={r['mi_binned_nats']:.4f}  MI_ksg={r['mi_ksg_nats']}")
                break
        for trial in range(3):
            S = random_sidon_mod(N, k)
            if S is None: continue
            r = E2_mutual_information(S, N, label=f"rand-{N}-{trial}")
            e2_results.append(r)
            print(f"  Random  N={N:4d} k={k}: MI_bin={r['mi_binned_nats']:.4f}  MI_ksg={r['mi_ksg_nats']}")
    out["E2"] = e2_results

    print("\n=== E3: Algebraic vs random ===")
    e3_results = []
    for N, k in singer_pairs:
        r = E3_algebraic_vs_random(N, k, n_random=15)
        e3_results.append({"N": N, "k": k, "result": r})
        if "singer" in r:
            print(f"  Singer N={N} k={k}: distinct/total={r['singer']['distinct_pair_ratio']:.3f}  max_cluster={r['singer']['max_cluster']}")
        if "random" in r:
            print(f"  Random N={N} k={k}: KS_mean={r['random']['ks_stat_mean']:.4f}  distinct/total mean={r['random']['distinct_ratio_mean']:.3f}  max_cluster mean={r['random']['max_cluster_mean']:.2f}")
    out["E3"] = e3_results

    print("\n=== E4: Phase cross-correlation across random Sidon ===")
    e4_results = []
    for N, k in singer_pairs + [(127, 11), (273, 16)]:
        r = E4_phase_correlation(N, k, n_samples=20)
        e4_results.append(r)
        print(f"  N={N:4d} k={k}: mean_corr={r['mean_corr']}  max_|corr|={r.get('max_corr')}")
    out["E4"] = e4_results

    with open("/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W123-data/results.json", "w") as f:
        json.dump(out, f, indent=2)
    print("\nSaved to results.json")


if __name__ == "__main__":
    t0 = time.time()
    main()
    print(f"\nTotal time: {time.time()-t0:.1f}s")
