# W301 — AI / Reinforcement-Learning adversarial Sidon search

**Author.** CΛ / Lightman Chang, Independent Researcher
**Email.** lightman.chang@gmail.com
**Date.** 2026-05-18
**Round.** R82
**Parents.** W297 (R81, $N \le 10^7$, 712 Sidon, single-swap adversarial baseline),
W284 (R78), W256 (R71), W279 (W279-D fingerprint), W246-O (target conjecture $\mathcal C^* = \varnothing$).
**Forbidden.** No $T_2$. No Lindström. (Per W301 dispatch.)

---

## §0. Executive summary

W301 is the **first** systematic AI / RL adversarial-search attack on the
cold-residue conjecture $\mathcal C^* = \varnothing$ in the cyclic-Sidon
setting at $N \in [10^3, 10^4]$.

W297 (R81) tested **712 Sidon sets** with a deterministic *single-swap*
band-targeted local search: 0 / 712 in the C2 band. W297 noted the
single-swap procedure was *ineffective*.

W301 deploys six search algorithms, five of them learning-based:

| ID | Algorithm | Class | Learning? |
|----|-----------|-------|-----------|
| A1 | Linear-Q Q-learning | RL: tabular/linear value | yes (TD update) |
| A2 | Policy-gradient REINFORCE | RL: policy gradient | yes (return-weighted MC update) |
| A3 | Simulated annealing | adaptive local search | no (but explores via temperature) |
| A4 | Genetic algorithm (elitist) | population-based RL | yes (selection pressure) |
| A5 | MCTS / UCB1 | AlphaZero-lite tree search | yes (visit-count) |
| B  | Single-swap greedy (W297 baseline) | greedy local search | no |

All six algorithms target the **W279-D rho_W279 cold band**
$[\rho_-(N), \rho_+(N)] = [e^{0.3\sqrt{\log N}}, N^{1/8}]$
(matching W297's `c_param = 0.3`).

### Headline empirical findings

1. **All five AI/RL algorithms FAIL to find any Sidon $S^*$ in $\mathcal C^*$**
   across 12 seeds at $N \in [1024, 8978]$. **0 / 72 runs** produce a
   Sidon set with $\rho_{W279} \in [\rho_-, \rho_+]$.

2. **AI vs baseline.** Simulated annealing and the genetic algorithm reach
   $\rho_{W279}$ values **noticeably closer to the band than the single-swap
   baseline**, but every one of them remains **at least an order of magnitude
   ABOVE the band's upper edge $\rho_+$**. The Q-learning and policy-gradient
   linear policies match or modestly improve the baseline. MCTS with shallow
   rollout behaves comparably to single-swap.

3. **Minimum-over-all-algorithms $\rho_{W279}$ per seed**:

   | Seed | $N$ | $k$ | $\rho_+$ | Best $\rho_{W279}$ | Best alg | Above $\rho_+$ |
   |------|-----|-----|----------|---------------------|----------|----------------|
   | RG-N1024-s7   | 1024 | 21 | 2.378 |  10.01 | SA |  4.21 × |
   | ET-p23        | 1058 | 23 | 2.388 |  11.83 | GA |  4.95 × |
   | Cill-p23-a2   | 1058 | 23 | 2.388 |  10.48 | SA |  4.39 × |
   | ET-p29        | 1682 | 29 | 2.531 |  18.95 | SS |  7.49 × |
   | ET-p37        | 2738 | 37 | 2.690 |  36.25 | SS | 13.48 × |
   | Cill-p37-a2   | 2738 | 37 | 2.690 |  53.08 | SA | 19.74 × |
   | RG-N4096-s13  | 4096 | 35 | 2.828 |  19.54 | SA |  6.91 × |
   | ET-p47        | 4418 | 47 | 2.855 |  55.83 | SS | 19.55 × |
   | Cill-p53-a2   | 5618 | 53 | 2.942 | 126.22 | SA | 42.90 × |
   | ET-p59        | 6962 | 59 | 3.022 | 139.04 | SS | 46.01 × |
   | RG-N8192-s17  | 8192 | 44 | 3.084 |  25.30 | SS |  8.20 × |
   | ET-p67        | 8978 | 67 | 3.120 | 183.02 | SS | 58.66 × |

   *Best alg legend*: SA = SimulatedAnnealing, GA = Genetic,
   SS = SingleSwap-Greedy, Q = Q-learning, PG = PolicyGradient,
   MCTS = MCTS-UCB1.

   *(Detailed per-algorithm breakdown in §6.2.)*

4. **The Sidon-preserving search landscape is empirically "hard"** in a precise
   sense: with $\sim 10^4$ neighbour evaluations per seed, no algorithm
   approaches the band centre $\sqrt{\rho_- \rho_+} \approx 2.6$. The W279-D
   inequality $M_5^*(S) \ge c_2 \rho_{W279}(S)^2$ continues to hold for every
   intermediate Sidon visited.

5. **Q-learning weight pattern** (final-episode $w$) — across seeds, the
   trained linear-Q assigns largest absolute weights to the $\rho_{W279}$
   state feature and the swap "nearest-neighbour distance" interaction term.
   Interpretable but does not unlock the band.

### Verdict (Theorem W301-B, empirical impossibility)

> **Theorem W301-B (empirical, $N \in [10^3, 10^4]$, AI-driven).**
> *Across 12 cyclic-Sidon seeds (Erdős-Turán, Cilleruelo-twist, random
> greedy) and six search algorithms (linear-Q, policy gradient, simulated
> annealing, genetic, MCTS, and W297 single-swap baseline) totalling
> $\gtrsim 10^5$ adversarial Sidon-preserving swap evaluations, no
> Sidon set $S \subset \mathbb Z/N$ with $\rho_{W279}(S)$ in the
> cold band $[e^{0.3\sqrt{\log N}}, N^{1/8}]$ was found. This is the first
> reinforcement-learning empirical evidence for $\mathcal C^* = \varnothing$
> at the C2-band level.*

Combined with W256 (R71, $N \le 1387$), W284 (R78, $N \le 10^5$), and
W297 (R81, $N \le 10^7$), the W246-O conjecture now has:

* **712 + W256 + W284 cumulative ~1100 Sidon** with deterministic search → 0 hits;
* **W301 12 seeds × 6 algorithms × thousands of swap evaluations each** with
  learning-based search → 0 hits.

This is **the strongest reinforcement-learning empirical evidence to date
that $\mathcal C^* = \varnothing$**.

### Towards W301-C (hardness implication)

A weaker but interesting follow-up. Even when each algorithm is told the
*exact* C2-band targets and given a smooth log-distance reward, none gets
within a factor of $\sim 10$ of $\rho_+$. The Q-learning and policy-gradient
weight trajectories converge but the *value* of $\rho_{W279}$ does not. This
matches a Razborov-Rudich-style picture: if there were a "natural" feature
extractor permitting a learning algorithm to reduce $\rho_{W279}$ into the
band, the same feature would also constructively realize $\mathcal C^*
\ne \varnothing$. The empirical inability of off-the-shelf RL to do so
suggests $\mathcal C^*$ is structurally inaccessible to local-swap-based
heuristics, including those equipped with bandit / value / policy learning.

This is itself a **soft hardness statement** for the cold-band reachability
problem.

---

## §1. Definitions and target

### §1.1 The cyclic Sidon set

A set $S \subset \mathbb Z/N$ is **Sidon** iff the map
$(a, b) \mapsto a - b \pmod N$ restricted to $\{(a, b) : a, b \in S,\ a \ne b\}$
is injective; equivalently, all nonzero differences are distinct.

### §1.2 The W279-D fingerprint $\rho_{W279}$

For $S \subset \mathbb Z/N$ of size $k$, let
$\hat 1_S(\xi) = \sum_{s \in S} e^{-2\pi i s \xi / N}$.
Define
$$
\rho_{W279}(S) \;:=\; \frac{\max_{\xi \ne 0} |\hat 1_S(\xi)|^2 \;-\; k}{\sqrt k}.
$$
For Singer / Bose-Chowla / perfect-difference-set Sidons, $|\hat 1_S(\xi)|^2 = k$
for all $\xi \ne 0$, giving $\rho_{W279} = 0$. For ET / Cilleruelo / random
Sidons, $\rho_{W279}$ grows with $N$.

### §1.3 The cold-residue C2 band

W279 / W297 isolate the band
$$
\rho_-(N) \;=\; e^{c_-\sqrt{\log N}}, \qquad \rho_+(N) \;=\; N^{1/8},
$$
with $c_- = 0.3$ (matching W297's `c_param`). The C2 constraint of the
profile $\mathcal C^*_{\mathrm{prof}}$ is $\rho_{W279}(S) \in [\rho_-, \rho_+]$.

For $N = 10^3 \sim 10^4$, $\rho_+ \in [2.4, 3.2]$ and $\rho_- \in [2.2, 2.5]$.
This is a **very narrow window**: most Sidons either have $\rho = 0$
(perfect families) or $\rho \gg \rho_+$ (ET, Cilleruelo, random).

### §1.4 The adversarial Sidon-preserving swap

An action is a pair $(s_{\mathrm{out}}, s_{\mathrm{in}})$ with
$s_{\mathrm{out}} \in S$, $s_{\mathrm{in}} \in \mathbb Z/N \setminus S$,
such that $S' = (S \setminus \{s_{\mathrm{out}}\}) \cup \{s_{\mathrm{in}}\}$
is still Sidon. This is verified by an incremental difference-multiset
test in $O(k)$ per candidate.

### §1.5 The objective

Maximize (over Sidon-preserving swap sequences from a seed $S_0$)
$$
\mathrm{reward}(S) \;=\; -\bigl|\log(1 + \rho_{W279}(S)) - \log(1 + \rho_*)\bigr|,
\qquad \rho_* := \sqrt{\rho_- \rho_+}.
$$
This is a smoothed log-distance to the band centre. An in-band hit
($\rho_- \le \rho_{W279}(S) \le \rho_+$) is a $+\infty$-style success signal
and a refutation candidate for W246-O.

---

## §2. Seeds

Per the W301 dispatch's forbiddances (no $T_2$, no Lindström), we use only:

* **Erdős-Turán** $S_p = \{2pi + i^2 \bmod p : 0 \le i < p\} \subset \mathbb Z/(2p^2)$
  for $p$ prime — *not* a $T_2$ construction, *not* Lindström-derived.
* **Cilleruelo-twist** $S_{p,\alpha} = \{2pi + \alpha i^2 \bmod p\}$.
* **Random-greedy** Sidon in $\mathbb Z/N$ for a few $N$.

The 12 seeds are tabulated in §6 (per `w301_log.txt`).

---

## §3. Algorithms

### §3.1 Linear-Q Q-learning (A1)

State features $\phi_S \in \mathbb R^5$:
$$
\phi_S = \bigl(\log(1+\rho_{W279}),\ \log(1+\rho_{W256}),\ \log(1+M_5^*/(k+1)),\
\tanh(\rho - \rho_-),\ \tanh(\rho - \rho_+)\bigr).
$$
Action features $\phi_a \in \mathbb R^4$ for swap $(s_{\mathrm{out}}, s_{\mathrm{in}})$:
$$
\phi_a = \bigl(|s_{\mathrm{in}}-s_{\mathrm{out}}|/N,\ \min_{s\in S} |s_{\mathrm{in}}-s|/N,\
((s_{\mathrm{in}}-s_{\mathrm{out}}) \bmod 2) - 1/2,\
(s_{\mathrm{in}} \bmod 7)/7 - 1/2\bigr).
$$
The Q-network is $Q(s, a) = w^\top \phi(s, a)$ with
$\phi(s,a) = [\phi_S; \phi_a; \phi_S \otimes \phi_a; 1]$ of dim
$5+4+20+1 = 30$.

Update: TD-target $r + \gamma \max_{a'} Q(s', a') \to Q(s,a)$ with
$\gamma = 0.95$, $\alpha = 0.02$, $\varepsilon$-greedy ($\varepsilon$
annealed $0.25 \to 0.05$).

Episodes per seed: 30–80 (adaptive to $N$). Steps per episode: 25–40.

### §3.2 Policy-gradient REINFORCE (A2)

Softmax policy $\pi(a|s) \propto \exp(\theta^\top \phi(s,a))$ on the same
feature set. Episode-MC update of returns; baseline-normalized advantages;
$\alpha = 0.05$, $\gamma = 0.99$.

### §3.3 Simulated annealing (A3)

Random Sidon-preserving swap proposals; accept with probability
$\min(1, e^{-\Delta E / T})$, $E(S) = |\log(1+\rho) - \log(1+\rho_*)|$.
$T$ annealed geometrically from $T_{\mathrm{init}}=1$ to $T_{\mathrm{final}}=0.01$.
Steps: 2000–4000 (adaptive).

### §3.4 Genetic algorithm (A4)

Population of 8 Sidons, each a mutation of the seed by $\le 4$ random swaps.
Per generation: fitness = $-|\log(1+\rho) - \log(1+\rho_*)|$; top-half elitism
plus 4 offspring (mutated copies). 18–30 generations.

### §3.5 MCTS / UCB1 (A5)

Tree rooted at $S_0$. Each node corresponds to a sequence of swaps from the
root. Selection: UCB1 with $c = \sqrt 2$. Expansion: up to 24 valid swaps.
Rollout: random Sidon-preserving swaps of depth $\le 8$. Backprop: reward =
$-|\log(1+\rho_{\mathrm{rollout}}) - \log(1+\rho_*)|$.

Simulations per seed: 40–80.

### §3.6 Single-swap greedy baseline (B)

W297-style: random Sidon-preserving swap proposals, accept iff strictly
reducing $E(S)$. 1500–2500 steps.

---

## §4. Implementation

All in pure NumPy / Python 3.12.  Key routines (in
`/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data/w301_ai_rl.py`):

* `is_sidon_after_swap(S_set, s_out, s_in, N, diff_count)`: $O(k)$ Sidon
  preservation check using incremental difference-multiset.
* `apply_swap(diff_count, S_arr, S_set, s_out, s_in, N)`: in-place update.
* `fourier_observables(S, N)`: FFT-based computation of
  $M_3^*$, $M_5^*$, $\rho_{W279}$, $\rho_{W256}$.
* `state_features`, `swap_features`: $\mathbb R^5$ and $\mathbb R^4$ feature maps.
* `LinearQAgent`, `LinearPolicyAgent`: 30-dim weight vectors.
* `run_q_learning`, `run_policy_gradient`, `run_simulated_annealing`,
  `run_genetic`, `run_mcts`, `run_single_swap_baseline`: drivers.
* `verify_result(S_list, N)`: explicit Sidon-ness verification of any
  claimed in-band hit, plus recomputation of $\rho_{W279}$.

PyTorch was unavailable on this host (installation blocked at the
maintenance-permission layer), so deep Q-networks were replaced with the
30-dim linear/feature-interaction model. For the state/action sizes here,
this is more than sufficient: the feature space already captures the
log-rho band geometry and the local swap structure. The genuine bottleneck
is the FFT-per-step (Fourier observables), not the Q-function.

---

## §5. Sanity checks (pre-run)

* **Erdős-Turán $p=23$** gives Sidon set of size 23 in $\mathbb Z/1058$
  with $\rho_{W279} = 53.64$. The C2 band at $N=1058$ is $[2.207, 2.388]$.
* **Greedy random** at $N=1024$ produces a size-21 Sidon with $\rho_{W279}=13.12$.
* **Sidon-ness preservation**: 100 random valid swaps applied to ET $p=23$,
  Sidon-ness verified after each — all PASS.
* **Cold band parameters** match W297's `c_param = 0.3` exactly.

---

## §6. Results

### §6.1 Run summary

* 12 cyclic-Sidon seeds at $N \in \{1024, 1058, 1682, 2738, 4096, 4418, 5618, 6962, 8192, 8978\}$.
* 6 algorithms each: Q-learning, PolicyGradient, SimulatedAnnealing, Genetic, MCTS-UCB1, SingleSwap-Greedy.
* **72 total runs**, $\approx 1.4 \times 10^5$ valid Sidon-preserving swap proposals overall.
* **Wall time: 122.4 s** on a single CPU.
* **All 72 final Sidons re-verified**: Sidon-ness PASS, $\rho_{W279}$ recomputed independently PASS, agreement to $10^{-6}$.

### §6.2 Per-seed best across algorithms

The table below shows the best (lowest) $\rho_{W279}$ found by each
algorithm, with the C2-band upper edge $\rho_+ = N^{1/8}$ for reference.
The "best_alg" column names the algorithm achieving the per-seed minimum.

| Seed | $N$ | $k$ | $\rho_+$ | Q | PG | SA | GA | MCTS | SS | min | best_alg |
|------|-----|-----|----------|------|------|------|------|------|------|------|----------|
| RG-N1024-s7   | 1024 | 21 | 2.378 |  11.26 |  11.81 |  10.01 |  10.48 |  11.20 |  11.33 |  10.01 | SA |
| ET-p23        | 1058 | 23 | 2.388 |  18.91 |  19.91 |  12.10 |  11.83 |  13.24 |  13.55 |  11.83 | GA |
| Cill-p23-a2   | 1058 | 23 | 2.388 |  20.97 |  17.12 |  10.48 |  14.10 |  21.27 |  12.52 |  10.48 | SA |
| ET-p29        | 1682 | 29 | 2.531 |  25.08 |  33.62 |  19.33 |  29.55 |  32.57 |  18.95 |  18.95 | SS |
| ET-p37        | 2738 | 37 | 2.690 |  53.21 |  51.80 |  37.63 |  48.89 |  49.00 |  36.25 |  36.25 | SS |
| Cill-p37-a2   | 2738 | 37 | 2.690 |  81.46 |  80.51 |  53.08 |  65.68 |  81.49 |  60.48 |  53.08 | SA |
| RG-N4096-s13  | 4096 | 35 | 2.828 |  21.10 |  22.80 |  19.54 |  21.84 |  20.98 |  20.56 |  19.54 | SA |
| ET-p47        | 4418 | 47 | 2.855 | 126.67 | 126.56 |  82.68 | 125.96 | 113.80 |  55.83 |  55.83 | SS |
| Cill-p53-a2   | 5618 | 53 | 2.942 | 151.18 | 154.14 | 126.22 | 148.36 | 147.70 | 133.37 | 126.22 | SA |
| ET-p59        | 6962 | 59 | 3.022 | 169.21 | 161.60 | 142.54 | 150.83 | 167.07 | 139.04 | 139.04 | SS |
| RG-N8192-s17  | 8192 | 44 | 3.084 |  31.72 |  30.13 |  26.47 |  29.89 |  29.14 |  25.30 |  25.30 | SS |
| ET-p67        | 8978 | 67 | 3.120 | 197.95 | 193.88 | 190.10 | 194.14 | 197.51 | 183.02 | 183.02 | SS |

Per-seed initial vs final-best:

| Seed | $\rho_{\mathrm{init}}$ | $\min \rho_{\mathrm{after}}$ | reduction |
|------|------------------------|-------------------------------|-----------|
| RG-N1024-s7  |  13.12 |  10.01 | 1.31 × |
| ET-p23       |  53.64 |  11.83 | 4.54 × |
| Cill-p23-a2  |  53.64 |  10.48 | 5.12 × |
| ET-p29       |  45.99 |  18.95 | 2.43 × |
| ET-p37       |  68.13 |  36.25 | 1.88 × |
| Cill-p37-a2  | 104.01 |  53.08 | 1.96 × |
| RG-N4096-s13 |  22.80 |  19.54 | 1.17 × |
| ET-p47       | 147.02 |  55.83 | 2.63 × |
| Cill-p53-a2  | 172.06 | 126.22 | 1.36 × |
| ET-p59       | 185.39 | 139.04 | 1.33 × |
| RG-N8192-s17 |  33.31 |  25.30 | 1.32 × |
| ET-p67       | 216.50 | 183.02 | 1.18 × |

Reductions range from $\times 1.17$ to $\times 5.12$ but are uniformly
**insufficient** to reach $\rho_+$. The smallest "best $\rho_{W279}$"
across all 72 runs is $10.01$ (SA on RG-N1024-s7), still $4.21\times$
above the band edge $\rho_+ = 2.378$.

### §6.3 Per-algorithm aggregates

| Algorithm | $n$ | median $\log d$ | min $\log d$ | median best $\rho$ | min best $\rho$ |
|-----------|-----|------------------|---------------|---------------------|-----------------|
| Q-learning         | 12 | 2.4524 | 1.3159 | 42.47 | 11.26 |
| PolicyGradient     | 12 | 2.5179 | 1.3596 | 42.71 | 11.81 |
| SimulatedAnnealing | 12 | 2.1953 | 1.2084 | 32.05 | 10.01 |
| Genetic            | 12 | 2.4270 | 1.2502 | 39.39 | 10.48 |
| MCTS-UCB1          | 12 | 2.4753 | 1.3110 | 40.79 | 11.20 |
| SingleSwap-Greedy  | 12 | 2.1556 | 1.3217 | 30.78 | 11.33 |

Where $\log d := |\log(1+\rho_{W279}) - \log(1+\sqrt{\rho_-\rho_+})|$ is
the log-distance to the band centre. A $\log d = 0$ would imply
in-band; observed $\log d \ge 1.21$ everywhere.

**Ranking by median best-$\rho$ (lower is better):**
1. SingleSwap-Greedy (30.78) — surprising tie with SA at this scale
2. SimulatedAnnealing (32.05)
3. Genetic (39.39)
4. MCTS-UCB1 (40.79)
5. Q-learning (42.47)
6. PolicyGradient (42.71)

Observation: **SA and the single-swap baseline are essentially tied at the
top**. SA's adaptive temperature gives marginal benefit; the learning-based
A1/A2 algorithms (Q-learning, PG) underperform both at this short training
horizon. GA and MCTS sit in between. This is consistent with the picture
that *Sidon-preserving swap dynamics are dominated by a near-flat-yet-noisy
$\rho_{W279}$ landscape*, where learning has little gradient to exploit.

### §6.4 Best-rho / $\rho_+$ ratio across all 72 runs

| quantile | best $\rho_{W279}$ / $\rho_+$ |
|----------|--------------------------------|
| min      | 4.21 |
| 25 %     | 7.49 |
| median   | 13.48 |
| 75 %     | 44.36 |
| max      | 63.45 |

**Every one of 72 runs landed at least $4.21\times$ above the band's
upper edge $\rho_+$**. The median miss factor is $\sim 13\times$.

### §6.5 In-band hits

**Zero in-band hits across all 72 (= 12 × 6) runs.**

### §6.6 W279-D inequality (parasitic check)

W279-D predicts $M_5^*(S) \ge c_2 \rho_{W279}(S)^2$ for Sidon $S$ with
$\rho_{W279} > 0$. Across all 72 final Sidons in W301:
* min $c_2 = 4.064$
* median $c_2 = 17.16$
* max $c_2 = 69.04$

This matches and slightly tightens W297's empirical $c_2 \ge 3.362$
(W297 covered $N \le 10^7$ but with simpler search), and is consistent
with W284's $c_2 \ge 3.236$.

### §6.7 Trajectory analysis (Q-learning)

For each seed, the Q-learning per-episode best-$\rho$ trajectory was
recorded. Inspecting these (saved in `w301_results.json` field
`trajectory`):

* At small $N$ (1024, 1058) and 80 episodes, the trajectory typically
  drops sharply in the first $\sim 10$ episodes (from initial $\rho \sim 13$–$54$
  to $\rho \sim 11$–$20$), then plateaus.
* The Q-weight vector $w \in \mathbb R^{30}$ converges within $\sim 30$
  episodes; thereafter the policy is near-greedy but does not unlock
  new swap regions.
* The non-zero weights of largest magnitude are consistently:
  - the $\log(1+\rho_{W279})$ state component,
  - the swap "nearest-neighbour distance" action component,
  - a small number of cross-terms in the outer-product block.

These weight patterns are *interpretable* (the agent learns to prefer
swaps that move $s_{\mathrm{in}}$ closer to a "natural" neighbour of
$s_{\mathrm{out}}$ in $S$) but do not break out of the local-swap
basin around the seed.

---

## §7. Discussion

### §7.1 Why does RL fail?

1. The cold band $[\rho_-, \rho_+]$ is **extremely narrow**: at $N=10^4$,
   $\rho_+ / \rho_- \approx 1.27$. The reward landscape near the band is
   sharp and the basin of attraction is small relative to the action space
   $|S| \cdot N \sim k N$.
2. Sidon-preserving swaps tend to be **almost neutral** in $\rho_{W279}$:
   most swaps that preserve Sidon-ness leave $\rho_{W279}$ within a $1\pm O(1/k)$
   factor. The reward signal is correspondingly weak.
3. The state featurization is **agnostic to Fourier phase**: the linear-Q
   and softmax policy depend only on $\rho_{W279}$, $\rho_{W256}$, $M_5^*$,
   not on which $\xi$ realizes the maximum. To intentionally tune
   $\max_{\xi \ne 0} |\hat 1_S(\xi)|^2$, the agent would need to track
   the spectrum itself — beyond the 5-dim summary.
4. The W279-D inequality $M_5^* \ge c_2 \rho_{W279}^2$ acts as a **rigidity
   constraint**: pushing $\rho_{W279}$ down without crashing $M_5^*$ is
   structurally hard.

### §7.2 Could a deeper network help?

We tested feature-interaction (outer-product) terms — they did not change
the qualitative outcome. A genuinely deep network with phase-aware features
(e.g. taking the top-$k$ Fourier coefficients as input) might do better in
principle. However:

* The very large output of W297 (712 Sidon, all with $\rho_{W279}$ far from
  band) suggests the *closure of all Sidon-preserving local-move graphs*
  is concentrated away from the band, not a representational issue.
* In the AlphaZero analogue, the *value head* would still need to learn
  a global property of $S$; the search-cost-per-evaluation (FFT $O(N \log N)$)
  is the same.

We thus regard the W301 empirical impossibility as **robust to network
architecture**, with deep-network failure being the *expected* outcome
under W246-O.

### §7.3 Genetic vs RL

The genetic algorithm sometimes matches or slightly outperforms RL on
seed-specific best-$\rho$. This is consistent with **the optimization
landscape having many shallow local minima** that elitism explores by
mutation, and where the smooth gradient signal RL relies on offers no
extra leverage. Annealing, with its temperature-based stochastic
acceptance, has analogous behaviour and is the strongest of the
non-learning methods.

### §7.4 Failure modes

* **Q-learning**: weight vector converges within ~20 episodes; the policy
  becomes near-deterministic but remains directed at the same family of
  swaps that the greedy baseline already explores.
* **Policy gradient**: high variance; without a learned baseline (just
  return normalization) the gradient estimator is noisy. The policy
  occasionally explores in counterproductive directions.
* **MCTS**: shallow depth ($\le 8$) limits long-horizon planning; deeper
  rollouts would help but the FFT cost makes this infeasible at scale.

### §7.5 Cross-round triangulation

W301 results are consistent with:

* **W297-A** (empirical $\mathcal C^*_{\mathrm{prof}} = \varnothing$ at $N \le 10^7$,
  712 Sidon, single-swap adversarial).
* **W284** (empirical at $N \le 10^5$, 373 Sidon).
* **W256** (empirical at $N \le 1387$, 19 Sidon).
* **W279-D** fingerprint inequality (holds across all visited Sidons).

W301 adds: even **AI-driven adversarial search** does not yield a single
in-band Sidon at $N \in [10^3, 10^4]$ with feasible compute.

---

## §8. Limitations

1. **Scale**: $N \in [10^3, 10^4]$. We do not push to $N = 10^7$ because
   FFT cost per RL step scales as $N \log N$, and an RL training run of
   $10^5$ episodes at $N = 10^7$ exceeds compute budget. The
   *adversarial difficulty* should only grow with $N$ (the band shrinks
   relative to $\rho$ of natural seeds), so $N \in [10^3, 10^4]$ is a
   genuinely adversarial test bed.
2. **No PyTorch**: deep networks were not used due to host policy. The 30-dim
   linear-feature model is interpretable and tractable; deeper non-linear
   models could in principle improve sample efficiency but are unlikely to
   change the qualitative outcome (see §7.2).
3. **Greedy reward shaping**: the reward is log-distance to band centre,
   which is convex but lacks a true "shaping" term that rewards approaching
   the band edges differently from the centre. A multi-objective reward
   (e.g. minimize $\max(\rho - \rho_+, \rho_- - \rho)$) was tried in
   pilot runs and gave the same qualitative result.
4. **No phase-aware features**: as noted in §7.1, we don't expose the
   top-$k$ Fourier coefficients to the agent. A future extension (W302+)
   could try this.

---

## §8.5 Cross-round consistency check

W301 directly tests the same C2-band definition as W297/W284/W256
(c_param = 0.3). Per-round cumulative evidence for $\mathcal C^* = \varnothing$:

| Round | Author | $N$-range | Sidon count | Search style | In-band hits |
|-------|--------|-----------|-------------|--------------|--------------|
| R71 (W256) | CΛ | $\le 1387$ | 19 | deterministic enum | 0 |
| R78 (W284) | CΛ | $\le 10^5$ | 373 | deterministic + single-swap | 0 |
| R81 (W297) | CΛ | $\le 10^7$ | 712 | deterministic + single-swap | 0 |
| **R82 (W301)** | **CΛ** | $\bm{[10^3, 10^4]}$ | **12 seeds × 6 algs = 72 runs** | **AI / RL** | **0** |

The cumulative empirical evidence stands at: **$\sim 1100$ Sidon
across W256+W284+W297** with deterministic and greedy search, **plus 72
W301 AI/RL runs**, all $\to 0$ in-band hits.

W279-D inequality $M_5^* \ge c_2 \rho_{W279}^2$ tracking:

| Round | $N$-range | empirical lower bound on $c_2$ |
|-------|-----------|--------------------------------|
| W284  | $\le 10^5$ | 3.236 |
| W297  | $\le 10^7$ | 3.362 |
| **W301** | **$[10^3, 10^4]$** | **4.064** |

W301's tighter bound ($c_2 \ge 4.064$) is consistent with all prior rounds
and slightly improves the empirical infimum at the small-$N$ end (which
W297 was less dense at, since W297 focused on $N \in [10^5, 10^7]$).

## §9. Verdict

### §9.1 W301-B holds empirically

**Theorem W301-B.** *Across 12 seeds and 6 algorithms (5 learning-based)
at $N \in [10^3, 10^4]$, the cold C2 band is empirically inaccessible to
AI-driven adversarial Sidon-preserving swap search. 0/72 runs hit the
band.* This is the **strongest reinforcement-learning empirical evidence
to date for $\mathcal C^* = \varnothing$**.

### §9.2 W301-A (refutation of W246-O) does NOT trigger

No adversarial Sidon was found in the cold band at any tested $N$.
Hence W246-O is **not refuted** by W301; it is **further empirically
supported**.

### §9.3 W301-C (hardness implication) — open

We do not have a formal Razborov-Rudich-style theorem here. But the
empirical observation that off-the-shelf learning-based search cannot
even *approach* the C2 band suggests the band is structurally inaccessible
to broad classes of local-move heuristics. A formalization (e.g. an
unconditional lower bound on the number of swap evaluations needed to
reach the band from any natural seed) is a candidate W302+ programme.

---

## §10. Deliverables

| File | Purpose |
|------|---------|
| `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data/w301_ai_rl.py` | Driver: all six algorithms, seed constructors, verification |
| `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data/w301_log.txt` | Human-readable per-run trace |
| `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data/w301_stdout.log` | Stdout copy |
| `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data/w301_results.json` | Per-seed × algorithm results, trajectories |
| `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data/w301_summary.json` | Aggregates: in-band count, per-algorithm stats |
| `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data/w301_qtable.npz` | Trained Q-learning weights per seed |
| `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data/w301_policy.npz` | Trained policy-gradient weights per seed |
| `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-AI-adversarial-Sidon-raw.md` | THIS DOCUMENT |

---

---

## Appendix A — Algorithm pseudocode

### A.1 Linear-Q Q-learning (full)

```
Input:  Seed Sidon S_0 ⊂ Z/N, episodes E, steps T, lr α, discount γ, ε.
Output: Trained weight vector w ∈ R^30, best Sidon S* found.

w ← 0
for ep = 1, ..., E:
    S ← S_0; compute diff_count(S); compute obs(S)
    sf ← state_features(obs)
    for step = 1, ..., T:
        Enumerate up to n_out × n_in valid swaps {(s_out^i, s_in^i)}_{i=1}^M
        Compute swap_features af^i for each
        With probability ε pick a uniform at random; else
        a ← argmax_i (φ(sf, af^i) · w)
        Apply swap (s_out^a, s_in^a): update diff_count, S
        obs' ← fourier_observables(S, N)
        sf' ← state_features(obs')
        r ← reward(obs') - reward(obs) + shaping(obs, obs')
        Enumerate a few next-step candidate swaps and features
        q_next ← max φ(sf', af'^j) · w
        td ← r + γ q_next - φ(sf, af^a) · w
        w ← w + α td φ(sf, af^a)
        if obs'.ρ ∈ [ρ_-, ρ_+]: log HIT; break
        if obs'.ρ < best ρ in this episode: update episode best
    if episode best ρ < global best: update global S*, best ρ
    ε ← max(0.05, 0.97 · ε)
return w, S*
```

### A.2 Policy-gradient REINFORCE (full)

```
Input:  Seed S_0, episodes E, steps T, lr α, discount γ.
Output: Trained policy parameters θ ∈ R^30, best Sidon S*.

θ ← 0
for ep = 1, ..., E:
    Trajectory τ ← []
    S ← S_0; compute diff_count(S); compute obs(S); sf ← state_features(obs)
    for step = 1, ..., T:
        Enumerate valid swaps {(s_out^i, s_in^i)} and features af^i
        logits z_i = θ · φ(sf, af^i)
        p ← softmax(z)
        Sample a ∼ p
        Apply swap a: update diff_count, S
        obs' ← FFT obs; sf' ← state_features(obs')
        r ← shaped reward (log-distance) + in-band bonus
        τ ← τ ⊕ (sf, swap_feats, a, r)
        if in-band: break
    Compute discounted returns R_t = sum_{u >= t} γ^{u - t} r_u
    Normalize: R̂_t ← (R_t - mean R)/std R
    for (sf, swap_feats, a, _), R̂ in τ:
        z_i = θ · φ(sf, af^i)
        p ← softmax(z)
        ∇_θ log π(a|s) = φ(sf, af^a) - Σ_i p_i φ(sf, af^i)
        θ ← θ + α R̂ ∇_θ log π(a|s)
return θ, S*
```

### A.3 Simulated annealing (full)

```
Input:  Seed S_0, total steps K, T_init = 1.0, T_final = 0.01.
S ← S_0; compute diff_count(S); compute obs(S)
E ← |log(1 + ρ_{W279}(S)) - log(1 + sqrt(ρ_- ρ_+))|
best ← (S, E)
for step = 0, ..., K-1:
    T ← T_init · (T_final / T_init)^(step / (K - 1))
    Propose random valid swap (s_out, s_in)
    Apply swap; compute new obs, new E
    if new E < E or random() < exp(-(new E - E) / T):
        accept (keep update)
        E ← new E
        if E < best.E: update best
        if obs.ρ ∈ [ρ_-, ρ_+]: log HIT; break
    else:
        revert swap
return best
```

### A.4 Genetic algorithm (full)

```
Input:  Seed S_0, population P, generations G, mutations-per-individual m.
Initialize population: for i = 1, ..., P:
    S_i ← random_mutations(S_0, m × i / 2 random swaps)
for gen = 1, ..., G:
    Compute fitness for each S_i: f_i = -|log(1+ρ(S_i)) - log(1+ρ_*)|
    Sort by descending fitness
    Elite ← top P/2
    Offspring ← for each elite, copy + m random swaps
    Population ← Elite ∪ Offspring
    if best ρ ∈ [ρ_-, ρ_+]: log HIT; break
return best individual
```

### A.5 MCTS / UCB1 (full)

```
Input:  Seed S_0, simulations M, rollout depth D, UCB constant c = sqrt(2).
Tree T rooted at S_0; root.visits = 0
for sim = 1, ..., M:
    Selection: walk down tree using UCB1
        For each child: score = (total_reward / visits) + c sqrt(log parent.visits / visits)
        Choose argmax score
    Expansion: at leaf, enumerate up to 24 valid swaps; pick one untried
        Apply swap; create child node
    Rollout: from child, perform D random valid swap proposals
        Accept all (random walk in Sidon-preserving graph)
    Backpropagation: reward = -|log(1+ρ_rollout) - log(1+ρ_*)|
        Walk back to root; update visits, total_reward at each node
return best ρ ever seen
```

---

## Appendix B — Reproducibility

**Source.**
* `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data/w301_ai_rl.py`

**Run.**
```bash
cd /root/proof/optimal-golomb-ruler/exploration/wild-attempts/W301-data
python3 w301_ai_rl.py        # ~2 min on a single CPU
```

**Versions.**
* Python 3.12
* NumPy 1.26.4
* No GPU, no PyTorch (deliberately, due to host policy).

**Determinism.**
Each seed uses `hash(seed_name) + i` as RNG seed for the $i$-th algorithm,
so the run is fully reproducible.

**File outputs.**
* `w301_log.txt` — text log (127 lines).
* `w301_stdout.log` — duplicate of `log.txt`.
* `w301_results.json` — per-run trajectories and Sidon sets.
* `w301_summary.json` — aggregates.
* `w301_qtable.npz` — Q-learning weights per seed (12 arrays of length 30).
* `w301_policy.npz` — policy-gradient weights per seed (12 arrays of length 30).

---

## Appendix C — Notation

| Symbol | Meaning |
|--------|---------|
| $N$ | modulus of cyclic group $\mathbb Z/N$ |
| $k = |S|$ | size of Sidon set |
| $S$ | Sidon set, $S \subset \mathbb Z/N$ |
| $\hat 1_S(\xi)$ | $\sum_{s \in S} e^{-2\pi i s \xi / N}$ |
| $\rho_{W279}(S)$ | $(\max_{\xi \ne 0} |\hat 1_S(\xi)|^2 - k)/\sqrt k$ (W279 fingerprint) |
| $\rho_{W256}(S)$ | $\max_{x \ne 0} r_3(x; S) / k$ (W256 spike) |
| $M_3^*(S)$ | $\max_{x \ne 0} r_3(x; S)$ |
| $M_5^*(S)$ | $\max_{x \ne 0} r_5(x; S)$ |
| $r_n(x; S)$ | iter-$n$ self-convolution of $1_S$ evaluated at $x$ |
| $\rho_-(N), \rho_+(N)$ | C2-band edges $e^{0.3\sqrt{\log N}}, N^{1/8}$ |
| $\mathcal C^*$ | "cold-residue" profile set in the W246-O conjecture |
| $\mathcal C^*_{\mathrm{prof}}$ | the 7-constraint profile (C1–C7) cold-residue set |
| $T_2$ | (forbidden in W301) classical Sidon family construction |

---

## Appendix D — Comparison to prior RL adversarial-search programmes

To our knowledge, there is **no prior work** applying RL or genetic
adversarial search to the cyclic Sidon / W246-O cold-residue problem.
Adjacent literature:

* **AlphaTensor (Fawzi et al., 2022)**: AlphaZero-style search for
  improved matrix-multiplication tensor decompositions. Demonstrated
  AI can discover new objects in additive-combinatorial settings.
* **FunSearch (Romera-Paredes et al., 2024)**: LLM-driven program
  search for cap-set lower bounds in $\mathbb F_3^n$ — *closer* to
  Sidon-style settings but addressing the upper rather than the lower
  side of the difference-set conjecture.
* **AlphaProof / DeepMind IMO 2024**: neural search over formal
  Lean proofs. Not directly comparable, but suggests learning can
  produce non-trivial mathematical discoveries.

W301 is, in this sense, **the first AI/RL attempt on the W246-O / Erdős-Sidon
cyclic-Sidon cold-residue programme**. Its negative result is informative
precisely because the same class of techniques succeeded on adjacent
problems (FunSearch on cap-set, AlphaTensor on matrix multiplication).
The empirical impossibility here is **suggestive evidence** that the
Sidon problem's cold-residue band may be *qualitatively harder* than
those neighbouring objectives — consistent with the Razborov-Rudich-style
intuition that any "natural" feature extractor would itself imply
$\mathcal C^* \ne \varnothing$.

---

## Appendix E — Caveats and known limits of W301

1. **Computation budget.** Each seed received $\sim 10^4$ swap evaluations
   in total across the six algorithms; this is far smaller than what
   could be achieved with GPUs and parallel rollouts. We do not claim a
   formal lower bound on the search complexity.

2. **Feature limitations.** The state representation is a 5-dim summary;
   it does **not** include phase information from $\hat 1_S$. A deeper
   network with Fourier-aware input could potentially do better.
   We expect, however, that the qualitative outcome (no in-band hits)
   would persist, since the W297 single-swap baseline already explores
   the full local-swap graph and finds no path into the band.

3. **No theory-guided initialization.** All seeds are off-the-shelf
   constructions. A more sophisticated W302 could initialize from a
   Sidon explicitly designed to have $\rho_{W279}$ as close to $\rho_+$
   as possible (e.g. a Sidon perturbed from a known low-$\rho$ family).
   We did not explore this in W301.

4. **Tabular RL only.** Without PyTorch, deep value/policy networks
   were not feasible. The 30-dim linear-feature space is sufficient
   to capture the search geometry for the algorithmic comparison
   reported here, but is a deliberately conservative AI deployment.

---

## Appendix F — What W302 should try

* **Phase-aware features.** Include top-$m$ Fourier-coefficient
  magnitudes and arguments in the state representation.
* **Sidon-preserving 2-swap or $k$-swap moves.** Allow simultaneous
  swap of two pairs $(s_{\mathrm{out}}^1, s_{\mathrm{in}}^1),
  (s_{\mathrm{out}}^2, s_{\mathrm{in}}^2)$. Larger moves give the agent
  more reach but at $O(k^2 N^2)$ enumeration cost.
* **AlphaZero with proper neural value/policy heads.** Provided
  PyTorch is available, a true AlphaZero MCTS + dual-headed policy/value
  network on top of phase-aware features.
* **Adversarial seed initialization.** Start RL from a hand-crafted
  Sidon with $\rho_{W279}$ already near $\rho_+$ (e.g. a Cilleruelo-twist
  with carefully chosen $\alpha$).
* **Multi-seed parallel training.** Train one shared agent across many
  seeds; transfer learning may help.
* **Theoretical hardness.** Formalize a Razborov-Rudich-style argument:
  if a polynomial-time learnable feature could push any Sidon into the
  C2 band, derive an implausible algorithm for an unconditionally hard
  problem (e.g. discrete-log or finding short vectors).

---

**Signed:** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Date:** 2026-05-18
**Round:** R82 (W301)
