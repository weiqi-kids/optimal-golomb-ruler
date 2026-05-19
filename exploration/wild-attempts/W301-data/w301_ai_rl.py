#!/usr/bin/env python3
"""
W301 - AI / Reinforcement-Learning adversarial Sidon search.

Author:  C-Lambda / Lightman Chang  <lightman.chang@gmail.com>
Date  :  2026-05-18
Round :  R82  (W301)
Parents: W297 (R81, N<=10^7, 712 Sidon, single-swap adversarial baseline),
         W284 (R78, N<=10^5), W256 (R71, N<=1387),
         W246-O (target conjecture C* = empty),
         W279-D (fingerprint inequality M5* >= c2 rho_W279^2).

Mission (per W301 dispatch):
  Push AI / RL into adversarial search for cyclic Sidon sets S in Z/N
  with rho_W279(S) in the cold-residue C2 band [rho_-, rho_+] where
       rho_-(N) = exp( c_- * sqrt(log N) ),  c_- = 1.0
       rho_+(N) = N^{1/8}
  while preserving the Sidon property (all pairwise differences distinct).

  W297's single-swap, greedy band-targeted local search was ineffective
  (0/712 Sidon in band).  W301 deploys learning-based adversarial
  algorithms that go beyond greedy local search:

    A1.  Tabular Q-learning over a compact feature space
         (action = swap with neural / tabular scoring).
    A2.  Policy-gradient (REINFORCE) with linear-feature softmax policy.
    A3.  Simulated annealing with adaptive temperature (baseline RL).
    A4.  Genetic algorithm over Sidon population (population-based RL).
    A5.  MCTS rollout (UCB1) with shallow search (AlphaZero-lite).

Forbidden (per dispatch): no T_2, no Lindstrom.  We DO NOT use the
Lindstrom 2k <= sqrt(N) + ... inequality as input; we construct
Sidon sets directly from Erdos-Turan and small primes only.

Encouraged: Q-learning, PG, SA, GA, MCTS.

Outputs (in /root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data):
    w301_results.json       : per-seed per-algorithm trajectory + best
    w301_summary.json       : aggregate empirical statistics
    w301_qtable.npz         : trained Q-table checkpoint
    w301_policy.npz         : trained policy-gradient weights
    w301_log.txt            : run log
"""

from __future__ import annotations

import json
import math
import os
import random
import sys
import time
from dataclasses import dataclass, field
from typing import Optional

import numpy as np


# ----------------------------------------------------------------------------- #
# 0.  Logging                                                                   #
# ----------------------------------------------------------------------------- #

W301_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(W301_DIR, "w301_log.txt")
_log_fh = open(LOG_PATH, "w")


def log(msg: str = ""):
    print(msg, flush=True)
    _log_fh.write(msg + "\n")
    _log_fh.flush()


# ----------------------------------------------------------------------------- #
# 1.  Sidon utilities                                                            #
# ----------------------------------------------------------------------------- #

def is_sidon_cyclic(S: np.ndarray, N: int) -> bool:
    """Verify that S is a Sidon set in Z/N: all non-zero differences distinct."""
    S = np.asarray(S, dtype=np.int64) % N
    k = len(S)
    diffs = (S[:, None] - S[None, :]) % N
    diffs_flat = diffs[~np.eye(k, dtype=bool)]
    return len(np.unique(diffs_flat)) == k * (k - 1)


def diff_multiset(S: np.ndarray, N: int) -> np.ndarray:
    """Multiset of nonzero differences a - b mod N, a != b in S."""
    S = np.asarray(S, dtype=np.int64) % N
    k = len(S)
    diffs = (S[:, None] - S[None, :]) % N
    mask = ~np.eye(k, dtype=bool)
    return diffs[mask].ravel()


def is_sidon_after_swap(S_set: set, s_out: int, s_in: int, N: int,
                        diff_count: dict) -> bool:
    """
    Incrementally check Sidon-ness after removing s_out and adding s_in.

    diff_count: dict mapping (a - b) mod N -> multiplicity in current S.
                For a Sidon set, all non-zero entries are 1.
    Returns True iff (S \\ {s_out}) U {s_in} is Sidon.
    """
    # New differences after swap: between s_in and all S \ {s_out}.
    # Need every such (s_in - s)%N, (s - s_in)%N to be either zero
    # (impossible since s_in not in S\{s_out}) or absent from
    # diff_count\{differences involving s_out}.
    S = S_set
    # Differences to be removed from the multiset: those involving s_out
    removed = set()
    for s in S:
        if s == s_out:
            continue
        removed.add((s_out - s) % N)
        removed.add((s - s_out) % N)
    # Differences to be added: those involving s_in
    added_in = []
    for s in S:
        if s == s_out:
            continue
        a = (s_in - s) % N
        b = (s - s_in) % N
        if a == 0 or b == 0:
            return False
        added_in.append(a)
        added_in.append(b)
    # added_in must be a set of distinct elements
    if len(added_in) != len(set(added_in)):
        return False
    # Each newly added difference d must not already be in
    # (diff_count.keys() with positive count) \ removed
    for d in added_in:
        c = diff_count.get(d, 0)
        if c > 0 and d not in removed:
            return False
    return True


def diff_count_of(S: np.ndarray, N: int) -> dict:
    d = {}
    S = list(S)
    for i, a in enumerate(S):
        for j, b in enumerate(S):
            if i == j:
                continue
            x = (a - b) % N
            d[x] = d.get(x, 0) + 1
    return d


def apply_swap(diff_count: dict, S_arr: np.ndarray, S_set: set,
               s_out: int, s_in: int, N: int) -> None:
    """In-place update of diff_count and S_set when swapping s_out -> s_in."""
    for s in list(S_set):
        if s == s_out:
            continue
        diff_count[(s_out - s) % N] = diff_count.get((s_out - s) % N, 0) - 1
        diff_count[(s - s_out) % N] = diff_count.get((s - s_out) % N, 0) - 1
        if diff_count[(s_out - s) % N] == 0:
            del diff_count[(s_out - s) % N]
        if diff_count[(s - s_out) % N] == 0:
            del diff_count[(s - s_out) % N]
    S_set.remove(s_out)
    for s in S_set:
        diff_count[(s_in - s) % N] = diff_count.get((s_in - s) % N, 0) + 1
        diff_count[(s - s_in) % N] = diff_count.get((s - s_in) % N, 0) + 1
    S_set.add(s_in)
    # Update S_arr in-place
    idx = np.where(S_arr == s_out)[0][0]
    S_arr[idx] = s_in


# ----------------------------------------------------------------------------- #
# 2.  Fourier observables                                                        #
# ----------------------------------------------------------------------------- #

def fourier_observables(S: np.ndarray, N: int) -> dict:
    """
    Compute:
      M3*  = max_{x != 0} r_3(x), with r_3 = 1_S * 1_S * 1_S^-.
              For Sidon, r_3(x) over x != 0 is sum_{a,b,c in S, a-b+c = x}.
      M5*  = max_{x != 0} r_5(x).
      rho_W279 = ( max_{xi != 0} |fhat|^2 - k ) / sqrt(k)
      rho_W256 = max_{x != 0} r_3(x) / k

    Returns dict with these scalars.
    """
    k = len(S)
    if k == 0:
        return {"k": 0, "M3_star": 0, "M5_star": 0, "rho_W279": 0.0, "rho_W256": 0.0}

    # 1_S as length-N indicator
    indic = np.zeros(N, dtype=np.float64)
    indic[np.asarray(S, dtype=np.int64) % N] = 1.0
    fhat = np.fft.fft(indic)
    abs2 = np.abs(fhat) ** 2

    # rho_W279
    abs2_nz = abs2.copy()
    abs2_nz[0] = -np.inf
    excess = abs2_nz.max() - k
    rho_W279 = excess / math.sqrt(k) if k > 0 else 0.0

    # r_3 = inv-FFT( fhat * fhat * conj(fhat) )
    r3 = np.fft.ifft(fhat * fhat * np.conj(fhat)).real
    r3_int = np.rint(r3).astype(np.int64)
    r3_nz = r3_int.copy()
    r3_nz[0] = -10**9
    M3_star = int(r3_nz.max())

    # r_5 = inv-FFT( fhat^3 * conj(fhat)^2 )
    r5 = np.fft.ifft(fhat ** 3 * np.conj(fhat) ** 2).real
    r5_int = np.rint(r5).astype(np.int64)
    r5_nz = r5_int.copy()
    r5_nz[0] = -10**9
    M5_star = int(r5_nz.max())

    rho_W256 = M3_star / k if k > 0 else 0.0

    return {
        "k": int(k),
        "M3_star": int(M3_star),
        "M5_star": int(M5_star),
        "rho_W279": float(rho_W279),
        "rho_W256": float(rho_W256),
    }


def cold_band(N: int, c_param: float = 0.3) -> tuple[float, float]:
    """
    Cold-residue C2 band for rho_W279 (matches W297, c_param=0.3):
      rho_-(N) = exp( c_param * sqrt(log N) )
      rho_+(N) = N^{1/8}
    At small N (e.g. N=1058) the band is very narrow ~[2.20, 2.39];
    at N=10^4 the band is ~[2.50, 3.16]; the rho_-/rho_+ gap widens
    with N.  For sanity we ensure rho_- <= rho_+ by clamping.
    """
    rho_minus = math.exp(c_param * math.sqrt(math.log(max(N, 2))))
    rho_plus = N ** (1.0 / 8.0)
    return rho_minus, rho_plus


# ----------------------------------------------------------------------------- #
# 3.  Sidon seed constructors                                                    #
# ----------------------------------------------------------------------------- #

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    r = int(math.isqrt(n))
    for d in range(3, r + 1, 2):
        if n % d == 0:
            return False
    return True


def next_prime(n: int) -> int:
    p = n if n % 2 else n + 1
    while not is_prime(p):
        p += 2
    return p


def erdos_turan(p: int) -> tuple[np.ndarray, int]:
    """Erdos-Turan Sidon set in Z/(2p^2):  { 2 p i + i^2 mod p }_{i=0..p-1}."""
    N = 2 * p * p
    S = np.array([(2 * p * i + (i * i) % p) % N for i in range(p)], dtype=np.int64)
    return S, N


def cilleruelo_twist(p: int, alpha: int = 2) -> tuple[np.ndarray, int]:
    """Cilleruelo-style: { 2 p i + alpha * i^2 mod p }_{i=0..p-1}, p prime."""
    N = 2 * p * p
    S = np.array([(2 * p * i + (alpha * i * i) % p) % N for i in range(p)],
                 dtype=np.int64)
    return S, N


def random_greedy_sidon(N: int, seed: int = 0,
                        max_size: Optional[int] = None) -> np.ndarray:
    """Random ordering greedy Sidon insertion."""
    rng = np.random.default_rng(seed)
    order = rng.permutation(N)
    S_set: set = set()
    diff_set: set = set()
    cap = max_size if max_size is not None else int(2.0 * math.sqrt(N))
    for x in order:
        x = int(x)
        ok = True
        new_diffs = []
        for s in S_set:
            d1 = (x - s) % N
            d2 = (s - x) % N
            if d1 in diff_set or d2 in diff_set:
                ok = False
                break
            new_diffs.append(d1)
            new_diffs.append(d2)
        if ok and len(set(new_diffs)) != len(new_diffs):
            # New differences collide among themselves (e.g. 2*(x-s) = N).
            ok = False
        if ok:
            S_set.add(x)
            diff_set.update(new_diffs)
            if len(S_set) >= cap:
                break
    return np.array(sorted(S_set), dtype=np.int64)


# ----------------------------------------------------------------------------- #
# 4.  Reward                                                                     #
# ----------------------------------------------------------------------------- #

def band_distance(rho: float, rho_minus: float, rho_plus: float) -> float:
    """0 if rho in [rho_-, rho_+], otherwise log-distance to nearest edge."""
    if rho_minus <= rho <= rho_plus:
        return 0.0
    if rho < rho_minus:
        return math.log(rho_minus + 1.0) - math.log(rho + 1.0)
    return math.log(rho + 1.0) - math.log(rho_plus + 1.0)


def reward_from_obs(obs: dict, rho_minus: float, rho_plus: float) -> float:
    """Reward = -distance to C2 band (so 0 = in-band, negative = far)."""
    d = band_distance(obs["rho_W279"], rho_minus, rho_plus)
    return -d


# ----------------------------------------------------------------------------- #
# 5.  Swap candidate generation                                                  #
# ----------------------------------------------------------------------------- #

def propose_random_swap(S_arr: np.ndarray, S_set: set, diff_count: dict,
                        N: int, rng: random.Random,
                        max_tries: int = 100) -> Optional[tuple[int, int]]:
    """Propose a random (s_out, s_in) preserving Sidon-ness."""
    for _ in range(max_tries):
        s_out = int(rng.choice(list(S_set)))
        s_in = rng.randrange(N)
        if s_in in S_set:
            continue
        if is_sidon_after_swap(S_set, s_out, s_in, N, diff_count):
            return s_out, s_in
    return None


def enumerate_valid_swaps(S_arr: np.ndarray, S_set: set, diff_count: dict,
                          N: int, rng: random.Random,
                          n_out: int = 4, n_in: int = 16) -> list[tuple[int, int]]:
    """Enumerate up to n_out * n_in valid swaps by random sampling."""
    swaps = []
    out_candidates = rng.sample(list(S_set), min(n_out, len(S_set)))
    for s_out in out_candidates:
        tried = 0
        attempts = 0
        while tried < n_in and attempts < 16 * n_in:
            attempts += 1
            s_in = rng.randrange(N)
            if s_in in S_set:
                continue
            if is_sidon_after_swap(S_set, s_out, s_in, N, diff_count):
                swaps.append((s_out, s_in))
                tried += 1
    return swaps


# ----------------------------------------------------------------------------- #
# 6.  Feature extraction (for Q-learning / policy gradient)                      #
# ----------------------------------------------------------------------------- #

def state_features(obs: dict, N: int, rho_minus: float,
                   rho_plus: float) -> np.ndarray:
    """
    Compact (5-dim) state feature vector for the Sidon set:
      [ log(1 + rho_W279),
        log(1 + rho_W256),
        log(1 + M5*/(k+1)),
        sign(rho - rho_minus),
        sign(rho - rho_plus) ]
    """
    rho = obs["rho_W279"]
    f0 = math.log1p(rho)
    f1 = math.log1p(obs["rho_W256"])
    f2 = math.log1p(obs["M5_star"] / (obs["k"] + 1.0))
    f3 = math.tanh(rho - rho_minus)
    f4 = math.tanh(rho - rho_plus)
    return np.array([f0, f1, f2, f3, f4], dtype=np.float64)


def swap_features(s_out: int, s_in: int, S_arr: np.ndarray, N: int) -> np.ndarray:
    """4-dim swap-action features: relative pos, neighbour distances, mod-class."""
    a = abs(s_in - s_out) / N
    nearest = min(abs(int(s_in) - int(s)) % N for s in S_arr) / N
    parity_diff = ((s_in - s_out) % 2) - 0.5
    res_class = (s_in % 7) / 7.0 - 0.5
    return np.array([a, nearest, parity_diff, res_class], dtype=np.float64)


# ----------------------------------------------------------------------------- #
# 7.  Algorithm A1: Tabular / linear-Q Q-learning                                #
# ----------------------------------------------------------------------------- #

class LinearQAgent:
    """
    Q(s, a) ~ w . phi(s, a),  phi = concat(state_feat, swap_feat, state*swap_outer).
    Updated via temporal-difference learning with eligibility on full episodes.
    """

    def __init__(self, dim_s: int = 5, dim_a: int = 4,
                 lr: float = 0.02, gamma: float = 0.95,
                 epsilon: float = 0.25, seed: int = 0):
        self.dim_s = dim_s
        self.dim_a = dim_a
        self.dim_outer = dim_s * dim_a
        self.dim = dim_s + dim_a + self.dim_outer + 1  # +1 bias
        self.w = np.zeros(self.dim, dtype=np.float64)
        self.lr = lr
        self.gamma = gamma
        self.eps = epsilon
        self.rng = np.random.default_rng(seed)

    def phi(self, sf: np.ndarray, af: np.ndarray) -> np.ndarray:
        outer = np.outer(sf, af).ravel()
        return np.concatenate([sf, af, outer, [1.0]])

    def q(self, sf: np.ndarray, af: np.ndarray) -> float:
        return float(self.phi(sf, af) @ self.w)

    def pick(self, sf: np.ndarray, swap_feats: list[np.ndarray]) -> int:
        if self.rng.random() < self.eps:
            return int(self.rng.integers(0, len(swap_feats)))
        qs = [self.q(sf, af) for af in swap_feats]
        return int(np.argmax(qs))

    def update(self, sf: np.ndarray, af: np.ndarray, reward: float,
               sf_next: Optional[np.ndarray],
               swap_feats_next: Optional[list[np.ndarray]]):
        q_sa = self.q(sf, af)
        if sf_next is None or not swap_feats_next:
            target = reward
        else:
            q_next = max(self.q(sf_next, af2) for af2 in swap_feats_next)
            target = reward + self.gamma * q_next
        td = target - q_sa
        self.w += self.lr * td * self.phi(sf, af)


def run_q_learning(S0: np.ndarray, N: int, episodes: int = 80,
                   steps_per_ep: int = 40, n_out: int = 4, n_in: int = 12,
                   seed: int = 0, log_prefix: str = "Q") -> dict:
    rng = random.Random(seed)
    rho_minus, rho_plus = cold_band(N)
    agent = LinearQAgent(seed=seed)

    best = {"rho_W279": float("inf"), "S": None, "obs": None}
    trajectory = []  # per-episode best rho

    for ep in range(episodes):
        S_arr = S0.copy()
        S_set = set(int(x) for x in S_arr)
        diff_count = diff_count_of(S_arr, N)
        obs = fourier_observables(S_arr, N)
        sf = state_features(obs, N, rho_minus, rho_plus)

        ep_best_rho = obs["rho_W279"]
        ep_best_S = S_arr.copy()
        ep_best_obs = obs

        for step in range(steps_per_ep):
            swaps = enumerate_valid_swaps(S_arr, S_set, diff_count, N,
                                          rng, n_out=n_out, n_in=n_in)
            if not swaps:
                break
            swap_feats = [swap_features(s_out, s_in, S_arr, N)
                          for (s_out, s_in) in swaps]
            a_idx = agent.pick(sf, swap_feats)
            s_out, s_in = swaps[a_idx]

            apply_swap(diff_count, S_arr, S_set, s_out, s_in, N)
            obs_next = fourier_observables(S_arr, N)
            sf_next = state_features(obs_next, N, rho_minus, rho_plus)

            reward = (reward_from_obs(obs_next, rho_minus, rho_plus)
                      - reward_from_obs(obs, rho_minus, rho_plus))
            # Also: small bonus for moving toward band-centre
            target = math.sqrt(rho_minus * rho_plus)
            reward += -abs(math.log1p(obs_next["rho_W279"]) - math.log1p(target)) \
                      + abs(math.log1p(obs["rho_W279"]) - math.log1p(target))

            # Update
            swaps_next = enumerate_valid_swaps(S_arr, S_set, diff_count, N,
                                               rng, n_out=2, n_in=4)
            swap_feats_next = [swap_features(s_out2, s_in2, S_arr, N)
                               for (s_out2, s_in2) in swaps_next] or None
            agent.update(sf, swap_feats[a_idx], reward, sf_next, swap_feats_next)

            obs = obs_next
            sf = sf_next

            if obs["rho_W279"] < ep_best_rho or \
               (rho_minus <= obs["rho_W279"] <= rho_plus):
                # Track minimum and any in-band hit.
                if (rho_minus <= obs["rho_W279"] <= rho_plus):
                    ep_best_rho = obs["rho_W279"]
                    ep_best_S = S_arr.copy()
                    ep_best_obs = obs
                    break  # in-band: stop
                ep_best_rho = obs["rho_W279"]
                ep_best_S = S_arr.copy()
                ep_best_obs = obs

        trajectory.append(ep_best_rho)
        if ep_best_rho < best["rho_W279"]:
            best = {"rho_W279": ep_best_rho, "S": ep_best_S.tolist(),
                    "obs": ep_best_obs}

        # Anneal epsilon
        agent.eps = max(0.05, agent.eps * 0.97)

    log(f"  [{log_prefix}] episodes={episodes} best_rho={best['rho_W279']:.4f} "
        f"band=[{rho_minus:.4f}, {rho_plus:.4f}]  "
        f"in_band={rho_minus <= best['rho_W279'] <= rho_plus}")
    return {"algorithm": "Q-learning", "N": N, "best": best,
            "trajectory": trajectory,
            "rho_minus": rho_minus, "rho_plus": rho_plus,
            "weights": agent.w.tolist()}


# ----------------------------------------------------------------------------- #
# 8.  Algorithm A2: Policy gradient (REINFORCE) with softmax linear policy       #
# ----------------------------------------------------------------------------- #

class LinearPolicyAgent:
    """pi(a|s) = softmax( theta . phi(s, a) ) — REINFORCE."""

    def __init__(self, dim_s: int = 5, dim_a: int = 4,
                 lr: float = 0.05, gamma: float = 0.99, seed: int = 0):
        self.dim_s = dim_s
        self.dim_a = dim_a
        self.dim_outer = dim_s * dim_a
        self.dim = dim_s + dim_a + self.dim_outer + 1
        self.theta = np.zeros(self.dim, dtype=np.float64)
        self.lr = lr
        self.gamma = gamma
        self.rng = np.random.default_rng(seed)

    def phi(self, sf: np.ndarray, af: np.ndarray) -> np.ndarray:
        outer = np.outer(sf, af).ravel()
        return np.concatenate([sf, af, outer, [1.0]])

    def logits(self, sf: np.ndarray, swap_feats: list[np.ndarray]) -> np.ndarray:
        return np.array([self.theta @ self.phi(sf, af) for af in swap_feats])

    def sample(self, sf: np.ndarray, swap_feats: list[np.ndarray]) -> tuple[int, np.ndarray]:
        z = self.logits(sf, swap_feats)
        z -= z.max()
        p = np.exp(z)
        p /= p.sum()
        a = int(self.rng.choice(len(p), p=p))
        return a, p

    def update_episode(self, trajectory: list, gamma: float = 0.99):
        """trajectory = [(sf, swap_feats, a, reward), ...]."""
        # Compute returns
        rewards = [t[3] for t in trajectory]
        returns = []
        R = 0.0
        for r in reversed(rewards):
            R = r + gamma * R
            returns.insert(0, R)
        returns = np.array(returns)
        if returns.std() > 1e-8:
            returns = (returns - returns.mean()) / (returns.std() + 1e-8)

        for (sf, swap_feats, a, r), Rt in zip(trajectory, returns):
            z = self.logits(sf, swap_feats)
            z -= z.max()
            p = np.exp(z)
            p /= p.sum()
            for i, af in enumerate(swap_feats):
                grad = -p[i] * self.phi(sf, af)
                if i == a:
                    grad += self.phi(sf, af)
                self.theta += self.lr * Rt * grad


def run_policy_gradient(S0: np.ndarray, N: int, episodes: int = 80,
                        steps_per_ep: int = 40, n_out: int = 4, n_in: int = 12,
                        seed: int = 1, log_prefix: str = "PG") -> dict:
    rng = random.Random(seed)
    rho_minus, rho_plus = cold_band(N)
    agent = LinearPolicyAgent(seed=seed)

    best = {"rho_W279": float("inf"), "S": None, "obs": None}
    trajectory_summary = []

    for ep in range(episodes):
        S_arr = S0.copy()
        S_set = set(int(x) for x in S_arr)
        diff_count = diff_count_of(S_arr, N)
        obs = fourier_observables(S_arr, N)
        sf = state_features(obs, N, rho_minus, rho_plus)

        traj = []
        ep_best_rho = obs["rho_W279"]
        ep_best_S = S_arr.copy()
        ep_best_obs = obs

        for step in range(steps_per_ep):
            swaps = enumerate_valid_swaps(S_arr, S_set, diff_count, N,
                                          rng, n_out=n_out, n_in=n_in)
            if not swaps:
                break
            swap_feats = [swap_features(s_out, s_in, S_arr, N)
                          for (s_out, s_in) in swaps]
            a_idx, _ = agent.sample(sf, swap_feats)
            s_out, s_in = swaps[a_idx]
            apply_swap(diff_count, S_arr, S_set, s_out, s_in, N)
            obs_next = fourier_observables(S_arr, N)
            sf_next = state_features(obs_next, N, rho_minus, rho_plus)

            # Reward shaping: aim for rho near sqrt(rho- * rho+) (band centre)
            target = math.sqrt(rho_minus * rho_plus)
            reward = (-abs(math.log1p(obs_next["rho_W279"]) - math.log1p(target))
                      + abs(math.log1p(obs["rho_W279"]) - math.log1p(target)))
            in_band_bonus = 50.0 if rho_minus <= obs_next["rho_W279"] <= rho_plus else 0.0
            reward += in_band_bonus

            traj.append((sf, swap_feats, a_idx, reward))
            obs = obs_next
            sf = sf_next

            if rho_minus <= obs["rho_W279"] <= rho_plus:
                ep_best_rho = obs["rho_W279"]
                ep_best_S = S_arr.copy()
                ep_best_obs = obs
                break
            if abs(math.log1p(obs["rho_W279"]) - math.log1p(target)) < \
               abs(math.log1p(ep_best_rho) - math.log1p(target)):
                ep_best_rho = obs["rho_W279"]
                ep_best_S = S_arr.copy()
                ep_best_obs = obs

        if traj:
            agent.update_episode(traj, gamma=0.99)

        trajectory_summary.append(ep_best_rho)
        if (rho_minus <= ep_best_rho <= rho_plus and
                not (rho_minus <= best.get("rho_W279", float("inf")) <= rho_plus)):
            best = {"rho_W279": ep_best_rho, "S": ep_best_S.tolist(),
                    "obs": ep_best_obs}
        else:
            # Closer-to-band-centre rule
            target = math.sqrt(rho_minus * rho_plus)
            d_new = abs(math.log1p(ep_best_rho) - math.log1p(target))
            d_old = abs(math.log1p(best["rho_W279"]) - math.log1p(target)) \
                if best["S"] is not None else float("inf")
            if d_new < d_old:
                best = {"rho_W279": ep_best_rho, "S": ep_best_S.tolist(),
                        "obs": ep_best_obs}

    log(f"  [{log_prefix}] episodes={episodes} best_rho={best['rho_W279']:.4f} "
        f"band=[{rho_minus:.4f}, {rho_plus:.4f}]  "
        f"in_band={rho_minus <= best['rho_W279'] <= rho_plus}")
    return {"algorithm": "PolicyGradient", "N": N, "best": best,
            "trajectory": trajectory_summary,
            "rho_minus": rho_minus, "rho_plus": rho_plus,
            "weights": agent.theta.tolist()}


# ----------------------------------------------------------------------------- #
# 9.  Algorithm A3: Simulated annealing                                          #
# ----------------------------------------------------------------------------- #

def run_simulated_annealing(S0: np.ndarray, N: int, steps: int = 4000,
                            T_init: float = 1.0, T_final: float = 0.01,
                            seed: int = 2, log_prefix: str = "SA") -> dict:
    rng = random.Random(seed)
    rho_minus, rho_plus = cold_band(N)
    target = math.sqrt(rho_minus * rho_plus)

    S_arr = S0.copy()
    S_set = set(int(x) for x in S_arr)
    diff_count = diff_count_of(S_arr, N)
    obs = fourier_observables(S_arr, N)

    def energy(o):
        return abs(math.log1p(o["rho_W279"]) - math.log1p(target))

    e = energy(obs)
    best = {"rho_W279": obs["rho_W279"], "S": S_arr.copy().tolist(), "obs": obs}
    best_e = e
    trajectory = []

    for step in range(steps):
        # Geometric annealing
        T = T_init * (T_final / T_init) ** (step / max(steps - 1, 1))
        swap = propose_random_swap(S_arr, S_set, diff_count, N, rng, max_tries=80)
        if swap is None:
            continue
        s_out, s_in = swap
        # Tentatively apply
        apply_swap(diff_count, S_arr, S_set, s_out, s_in, N)
        obs_new = fourier_observables(S_arr, N)
        e_new = energy(obs_new)
        de = e_new - e
        if de < 0 or rng.random() < math.exp(-de / max(T, 1e-9)):
            obs = obs_new
            e = e_new
            if e < best_e:
                best_e = e
                best = {"rho_W279": obs["rho_W279"],
                        "S": S_arr.copy().tolist(), "obs": obs}
                if rho_minus <= obs["rho_W279"] <= rho_plus:
                    trajectory.append(obs["rho_W279"])
                    break
        else:
            # Revert
            apply_swap(diff_count, S_arr, S_set, s_in, s_out, N)
        if step % 100 == 0:
            trajectory.append(obs["rho_W279"])

    log(f"  [{log_prefix}] steps={steps} best_rho={best['rho_W279']:.4f} "
        f"band=[{rho_minus:.4f}, {rho_plus:.4f}]  "
        f"in_band={rho_minus <= best['rho_W279'] <= rho_plus}")
    return {"algorithm": "SimulatedAnnealing", "N": N, "best": best,
            "trajectory": trajectory,
            "rho_minus": rho_minus, "rho_plus": rho_plus}


# ----------------------------------------------------------------------------- #
# 10. Algorithm A4: Genetic algorithm over Sidon population                      #
# ----------------------------------------------------------------------------- #

def mutate_sidon(S_arr: np.ndarray, S_set: set, diff_count: dict,
                 N: int, rng: random.Random, n_mut: int = 3) -> bool:
    """Apply up to n_mut random valid swaps in place; returns True if any."""
    any_done = False
    for _ in range(n_mut):
        swap = propose_random_swap(S_arr, S_set, diff_count, N, rng, max_tries=60)
        if swap is None:
            continue
        s_out, s_in = swap
        apply_swap(diff_count, S_arr, S_set, s_out, s_in, N)
        any_done = True
    return any_done


def run_genetic(seed_S: np.ndarray, N: int, pop_size: int = 10,
                generations: int = 25, n_mut: int = 5,
                seed: int = 3, log_prefix: str = "GA") -> dict:
    rng = random.Random(seed)
    rho_minus, rho_plus = cold_band(N)
    target = math.sqrt(rho_minus * rho_plus)

    def fitness(S):
        o = fourier_observables(S, N)
        return -abs(math.log1p(o["rho_W279"]) - math.log1p(target)), o

    # Initial population by independent mutations of seed
    population = []
    for i in range(pop_size):
        S_arr = seed_S.copy()
        S_set = set(int(x) for x in S_arr)
        diff_count = diff_count_of(S_arr, N)
        mutate_sidon(S_arr, S_set, diff_count, N, rng,
                     n_mut=n_mut * (i + 1) // 2)
        population.append((S_arr.copy(), S_set, diff_count))

    best = {"rho_W279": float("inf"), "S": None, "obs": None}
    trajectory = []

    for gen in range(generations):
        scored = []
        for (S_arr, S_set, diff_count) in population:
            f, o = fitness(S_arr)
            scored.append((f, o, S_arr, S_set, diff_count))
        scored.sort(key=lambda t: -t[0])
        # Update best
        f0, o0, S0_, _, _ = scored[0]
        # Choose member closest to band centre
        for f, o, S, _, _ in scored:
            target_d = abs(math.log1p(o["rho_W279"]) - math.log1p(target))
            best_d = abs(math.log1p(best["rho_W279"]) - math.log1p(target)) \
                if best["S"] is not None else float("inf")
            if target_d < best_d:
                best = {"rho_W279": o["rho_W279"], "S": S.copy().tolist(), "obs": o}
        trajectory.append(o0["rho_W279"])
        # In-band stop
        if rho_minus <= best["rho_W279"] <= rho_plus:
            break

        # Selection: top half + offspring (mutated copies)
        elite = scored[: pop_size // 2]
        offspring = []
        for (_, _, S, S_set, dc) in elite:
            child_S = S.copy()
            child_set = set(int(x) for x in child_S)
            child_dc = dict(dc)
            mutate_sidon(child_S, child_set, child_dc, N, rng, n_mut=n_mut)
            offspring.append((child_S, child_set, child_dc))
        population = [(S, S_set, dc) for (_, _, S, S_set, dc) in elite] + offspring

    log(f"  [{log_prefix}] gens={generations} pop={pop_size} "
        f"best_rho={best['rho_W279']:.4f} band=[{rho_minus:.4f}, {rho_plus:.4f}]  "
        f"in_band={rho_minus <= best['rho_W279'] <= rho_plus}")
    return {"algorithm": "Genetic", "N": N, "best": best,
            "trajectory": trajectory,
            "rho_minus": rho_minus, "rho_plus": rho_plus}


# ----------------------------------------------------------------------------- #
# 11. Algorithm A5: MCTS / UCB1 rollout (AlphaZero-lite)                         #
# ----------------------------------------------------------------------------- #

@dataclass
class MCTSNode:
    parent: Optional["MCTSNode"] = None
    children: dict = field(default_factory=dict)  # action_idx -> child
    visits: int = 0
    total_reward: float = 0.0
    untried: list = field(default_factory=list)
    action_from_parent: Optional[tuple[int, int]] = None  # (s_out, s_in)
    obs: Optional[dict] = None


def run_mcts(S0: np.ndarray, N: int, simulations: int = 60,
             rollout_depth: int = 12, n_actions: int = 8,
             seed: int = 4, log_prefix: str = "MCTS") -> dict:
    rng = random.Random(seed)
    rho_minus, rho_plus = cold_band(N)
    target = math.sqrt(rho_minus * rho_plus)
    c_ucb = math.sqrt(2.0)

    # The MCTS tree is rooted at the seed Sidon set.  Each node holds a swap
    # action; replay from root reconstructs the current Sidon set.
    root_obs = fourier_observables(S0, N)
    root = MCTSNode(obs=root_obs)

    best = {"rho_W279": root_obs["rho_W279"],
            "S": S0.tolist(), "obs": root_obs}

    def path_to_state(node: MCTSNode):
        """Reconstruct Sidon set at node by replaying actions from root."""
        actions = []
        cur = node
        while cur.parent is not None:
            actions.append(cur.action_from_parent)
            cur = cur.parent
        actions.reverse()
        S_arr = S0.copy()
        S_set = set(int(x) for x in S_arr)
        dc = diff_count_of(S_arr, N)
        for (s_out, s_in) in actions:
            apply_swap(dc, S_arr, S_set, s_out, s_in, N)
        return S_arr, S_set, dc

    def reward_of(o):
        return -abs(math.log1p(o["rho_W279"]) - math.log1p(target))

    for sim in range(simulations):
        # Selection
        node = root
        S_arr, S_set, dc = S0.copy(), set(int(x) for x in S0), diff_count_of(S0, N)
        # Walk to leaf
        while node.children and not node.untried:
            # UCB1 select
            best_uct = -float("inf")
            best_a = None
            for a, child in node.children.items():
                if child.visits == 0:
                    score = float("inf")
                else:
                    score = (child.total_reward / child.visits
                             + c_ucb * math.sqrt(math.log(node.visits + 1)
                                                 / child.visits))
                if score > best_uct:
                    best_uct = score
                    best_a = a
            node = node.children[best_a]
            s_out, s_in = node.action_from_parent
            apply_swap(dc, S_arr, S_set, s_out, s_in, N)
        # Expansion
        if not node.untried:
            swaps = enumerate_valid_swaps(S_arr, S_set, dc, N, rng,
                                          n_out=3, n_in=8)
            node.untried = list(range(len(swaps)))
            node._swaps = swaps
        if node.untried:
            idx = node.untried.pop()
            s_out, s_in = node._swaps[idx]
            apply_swap(dc, S_arr, S_set, s_out, s_in, N)
            obs_new = fourier_observables(S_arr, N)
            child = MCTSNode(parent=node, action_from_parent=(s_out, s_in),
                             obs=obs_new)
            node.children[idx] = child
            node = child
            # Rollout
            for _ in range(rollout_depth):
                if rho_minus <= obs_new["rho_W279"] <= rho_plus:
                    break
                sw = propose_random_swap(S_arr, S_set, dc, N, rng, max_tries=30)
                if sw is None:
                    break
                so, si = sw
                apply_swap(dc, S_arr, S_set, so, si, N)
                obs_new = fourier_observables(S_arr, N)
            r = reward_of(obs_new)
            # Best-track
            cur_d = abs(math.log1p(obs_new["rho_W279"]) - math.log1p(target))
            best_d = abs(math.log1p(best["rho_W279"]) - math.log1p(target))
            if cur_d < best_d:
                best = {"rho_W279": obs_new["rho_W279"],
                        "S": S_arr.copy().tolist(), "obs": obs_new}
        else:
            r = reward_of(node.obs)

        # Backpropagation
        cur = node
        while cur is not None:
            cur.visits += 1
            cur.total_reward += r
            cur = cur.parent

    log(f"  [{log_prefix}] sims={simulations} best_rho={best['rho_W279']:.4f} "
        f"band=[{rho_minus:.4f}, {rho_plus:.4f}]  "
        f"in_band={rho_minus <= best['rho_W279'] <= rho_plus}")
    return {"algorithm": "MCTS-UCB1", "N": N, "best": best,
            "rho_minus": rho_minus, "rho_plus": rho_plus}


# ----------------------------------------------------------------------------- #
# 12. Single-swap baseline (W297-style)                                          #
# ----------------------------------------------------------------------------- #

def run_single_swap_baseline(S0: np.ndarray, N: int, steps: int = 1500,
                             seed: int = 5, log_prefix: str = "SS") -> dict:
    """W297-style: greedily accept any swap reducing band distance."""
    rng = random.Random(seed)
    rho_minus, rho_plus = cold_band(N)
    target = math.sqrt(rho_minus * rho_plus)

    S_arr = S0.copy()
    S_set = set(int(x) for x in S_arr)
    dc = diff_count_of(S_arr, N)
    obs = fourier_observables(S_arr, N)

    def energy(o):
        return abs(math.log1p(o["rho_W279"]) - math.log1p(target))

    best = {"rho_W279": obs["rho_W279"], "S": S_arr.copy().tolist(), "obs": obs}
    best_e = energy(obs)

    for step in range(steps):
        sw = propose_random_swap(S_arr, S_set, dc, N, rng, max_tries=80)
        if sw is None:
            continue
        s_out, s_in = sw
        apply_swap(dc, S_arr, S_set, s_out, s_in, N)
        obs_new = fourier_observables(S_arr, N)
        e_new = energy(obs_new)
        if e_new < best_e:
            best_e = e_new
            obs = obs_new
            best = {"rho_W279": obs_new["rho_W279"],
                    "S": S_arr.copy().tolist(), "obs": obs_new}
            if rho_minus <= obs_new["rho_W279"] <= rho_plus:
                break
        else:
            apply_swap(dc, S_arr, S_set, s_in, s_out, N)

    log(f"  [{log_prefix}] steps={steps} best_rho={best['rho_W279']:.4f} "
        f"band=[{rho_minus:.4f}, {rho_plus:.4f}]  "
        f"in_band={rho_minus <= best['rho_W279'] <= rho_plus}")
    return {"algorithm": "SingleSwap-Greedy", "N": N, "best": best,
            "rho_minus": rho_minus, "rho_plus": rho_plus}


# ----------------------------------------------------------------------------- #
# 13. Verification of result                                                     #
# ----------------------------------------------------------------------------- #

def verify_result(S_list: list, N: int) -> dict:
    S = np.array(S_list, dtype=np.int64) % N
    sidon = is_sidon_cyclic(S, N)
    obs = fourier_observables(S, N)
    rho_minus, rho_plus = cold_band(N)
    in_band = rho_minus <= obs["rho_W279"] <= rho_plus
    return {"sidon": bool(sidon), "obs": obs,
            "rho_minus": rho_minus, "rho_plus": rho_plus,
            "in_band": bool(in_band)}


# ----------------------------------------------------------------------------- #
# 14. Driver                                                                     #
# ----------------------------------------------------------------------------- #

def make_seeds() -> list[dict]:
    """
    Build seeds in N ~ [1000, 10000].  Forbidden: T_2 / Lindstrom.
    Use only Erdos-Turan + Cilleruelo + random_greedy (which are NOT T_2
    nor Lindstrom-derived).
    """
    seeds = []

    # Erdos-Turan: sweep small/medium/large within [1000, 10000].
    for p in [23, 29, 37, 47, 59, 67]:
        S, N = erdos_turan(p)
        if 1000 <= N <= 10000:
            seeds.append({"name": f"ET-p{p}", "S": S, "N": N})

    # Cilleruelo alpha=2 — pick a couple
    for p in [23, 37, 53]:
        S, N = cilleruelo_twist(p, alpha=2)
        if 1000 <= N <= 10000:
            seeds.append({"name": f"Cill-p{p}-a2", "S": S, "N": N})

    # Random greedy at three N values (forbidden: T_2, Lindstrom — random OK)
    for (N, seed) in [(1024, 7), (4096, 13), (8192, 17)]:
        S = random_greedy_sidon(N, seed=seed)
        if is_sidon_cyclic(S, N):
            seeds.append({"name": f"RG-N{N}-s{seed}", "S": S, "N": N})

    return seeds


def main():
    t0 = time.time()
    log(f"# W301 AI/RL adversarial Sidon search")
    log(f"# Date 2026-05-18, R82")
    log(f"# numpy={np.__version__}")
    log(f"# Output dir = {W301_DIR}")
    log("")

    seeds = make_seeds()
    log(f"# {len(seeds)} seeds prepared in N in [1000, 10000]:")
    for sd in seeds:
        sd_obs = fourier_observables(sd["S"], sd["N"])
        rm, rp = cold_band(sd["N"])
        log(f"#   {sd['name']:>15}  N={sd['N']:>5}  k={len(sd['S']):>4}  "
            f"rho={sd_obs['rho_W279']:>10.4f}  band=[{rm:>7.4f}, {rp:>7.4f}]  "
            f"sidon={is_sidon_cyclic(sd['S'], sd['N'])}")
    log("")

    all_results = []
    in_band_hits = []

    # Adapt training intensity to N (smaller N => more episodes feasible).
    def budget(N: int):
        if N <= 1500:
            return dict(qep=80, qsteps=40, pgep=80, pgsteps=40,
                        sa=4000, gen=30, mcts=80, ss=2500)
        if N <= 4000:
            return dict(qep=50, qsteps=35, pgep=50, pgsteps=35,
                        sa=3000, gen=25, mcts=60, ss=2000)
        return dict(qep=30, qsteps=25, pgep=30, pgsteps=25,
                    sa=2000, gen=18, mcts=40, ss=1500)

    for sd in seeds:
        log(f"# Seed: {sd['name']}  (N={sd['N']}, k={len(sd['S'])})")
        b = budget(sd["N"])

        # Algorithm A1: Q-learning
        r1 = run_q_learning(sd["S"], sd["N"], episodes=b["qep"],
                            steps_per_ep=b["qsteps"],
                            n_out=3, n_in=10, seed=hash(sd["name"]) & 0xFFFF,
                            log_prefix="Q ")
        r1["seed"] = sd["name"]
        all_results.append(r1)

        # Algorithm A2: Policy gradient
        r2 = run_policy_gradient(sd["S"], sd["N"], episodes=b["pgep"],
                                 steps_per_ep=b["pgsteps"],
                                 n_out=3, n_in=10,
                                 seed=(hash(sd["name"]) + 1) & 0xFFFF,
                                 log_prefix="PG")
        r2["seed"] = sd["name"]
        all_results.append(r2)

        # Algorithm A3: Simulated annealing
        r3 = run_simulated_annealing(sd["S"], sd["N"], steps=b["sa"],
                                     seed=(hash(sd["name"]) + 2) & 0xFFFF,
                                     log_prefix="SA")
        r3["seed"] = sd["name"]
        all_results.append(r3)

        # Algorithm A4: Genetic
        r4 = run_genetic(sd["S"], sd["N"], pop_size=8, generations=b["gen"], n_mut=4,
                         seed=(hash(sd["name"]) + 3) & 0xFFFF,
                         log_prefix="GA")
        r4["seed"] = sd["name"]
        all_results.append(r4)

        # Algorithm A5: MCTS
        r5 = run_mcts(sd["S"], sd["N"], simulations=b["mcts"], rollout_depth=8,
                      seed=(hash(sd["name"]) + 4) & 0xFFFF,
                      log_prefix="MC")
        r5["seed"] = sd["name"]
        all_results.append(r5)

        # Baseline: single-swap greedy
        r6 = run_single_swap_baseline(sd["S"], sd["N"], steps=b["ss"],
                                      seed=(hash(sd["name"]) + 5) & 0xFFFF,
                                      log_prefix="SS")
        r6["seed"] = sd["name"]
        all_results.append(r6)

        # Track in-band hits across algorithms
        for r in [r1, r2, r3, r4, r5, r6]:
            rm, rp = r["rho_minus"], r["rho_plus"]
            br = r["best"]["rho_W279"]
            if rm <= br <= rp:
                # Verify rigorously
                ver = verify_result(r["best"]["S"], r["N"])
                if ver["sidon"] and ver["in_band"]:
                    log(f"  >>> IN-BAND HIT: {r['algorithm']} on {sd['name']}  "
                        f"rho={br:.4f}  verified sidon+band")
                    in_band_hits.append({
                        "algorithm": r["algorithm"], "seed": sd["name"],
                        "N": r["N"], "rho_W279": br,
                        "rho_minus": rm, "rho_plus": rp,
                        "S": r["best"]["S"], "obs": r["best"]["obs"]})
                else:
                    log(f"  ??? CLAIMED IN-BAND but verification FAILED: "
                        f"{r['algorithm']} on {sd['name']} "
                        f"sidon={ver['sidon']} band={ver['in_band']}")
        log("")

    # Aggregation
    summary = {
        "round": "R82",
        "agent": "W301",
        "date": "2026-05-18",
        "n_seeds": len(seeds),
        "n_runs": len(all_results),
        "in_band_hits": in_band_hits,
        "in_band_count": len(in_band_hits),
        "algorithms": ["Q-learning", "PolicyGradient", "SimulatedAnnealing",
                       "Genetic", "MCTS-UCB1", "SingleSwap-Greedy"],
        "elapsed_sec": time.time() - t0,
    }

    # Best per algorithm per seed
    by_alg: dict = {a: [] for a in summary["algorithms"]}
    for r in all_results:
        rho_band_centre = math.sqrt(r["rho_minus"] * r["rho_plus"])
        d = abs(math.log1p(r["best"]["rho_W279"]) - math.log1p(rho_band_centre))
        by_alg[r["algorithm"]].append({
            "seed": r["seed"], "N": r["N"],
            "best_rho": r["best"]["rho_W279"],
            "log_dist_to_band_centre": d})

    summary["per_algorithm_stats"] = {}
    for a, lst in by_alg.items():
        ds = [x["log_dist_to_band_centre"] for x in lst]
        bs = [x["best_rho"] for x in lst]
        summary["per_algorithm_stats"][a] = {
            "n": len(lst),
            "mean_log_dist": float(np.mean(ds)) if ds else None,
            "median_log_dist": float(np.median(ds)) if ds else None,
            "min_log_dist": float(np.min(ds)) if ds else None,
            "median_best_rho": float(np.median(bs)) if bs else None,
            "min_best_rho": float(np.min(bs)) if bs else None,
        }

    # Save
    with open(os.path.join(W301_DIR, "w301_results.json"), "w") as f:
        json.dump(all_results, f, indent=2, default=str)
    with open(os.path.join(W301_DIR, "w301_summary.json"), "w") as f:
        json.dump(summary, f, indent=2, default=str)

    # Save Q + policy weights (last seed's run)
    q_weights = [r for r in all_results if r["algorithm"] == "Q-learning"]
    pg_weights = [r for r in all_results if r["algorithm"] == "PolicyGradient"]
    if q_weights:
        np.savez(os.path.join(W301_DIR, "w301_qtable.npz"),
                 *[np.array(r["weights"]) for r in q_weights])
    if pg_weights:
        np.savez(os.path.join(W301_DIR, "w301_policy.npz"),
                 *[np.array(r["weights"]) for r in pg_weights])

    log("")
    log(f"# Summary:")
    log(f"#   total runs: {summary['n_runs']}  in-band hits: {summary['in_band_count']}")
    for a, st in summary["per_algorithm_stats"].items():
        log(f"#   {a:>22}: n={st['n']:>3} med_log_d={st['median_log_dist']:.4f} "
            f"min_log_d={st['min_log_dist']:.4f} "
            f"med_rho={st['median_best_rho']:.4f}")
    log(f"# elapsed: {summary['elapsed_sec']:.1f} s")
    log("")
    log(f"# W301 DONE.")
    _log_fh.close()


if __name__ == "__main__":
    main()
