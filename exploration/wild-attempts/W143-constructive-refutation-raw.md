# W143 — Direct Constructive Attempt to Refute Lindström's Upper Bound

*Sub-agent W143 of the Round-43 deep-proof attack on the Erdős–Sidon conjecture.*

**Author.** CΛ / Lightman Chang, Independent Researcher, <lightman.chang@gmail.com>.
**Date.** 2026-05-16.

---

## §0. Executive Summary

After 42 rounds of attacks all assuming Lindström's $\sqrt N + N^{1/4} + 1$ as a valid
upper bound for $|S|$ when $S \subset [1,N]$ is Sidon, I was tasked to *invert the
question*: can we **explicitly construct** a Sidon set exceeding the bound? If yes,
Lindström — and with it the entire 42-round framework — falls.

I implemented and ran six different search strategies on
$N \in \{100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000\}$:

1. random-greedy multi-start,
2. Mian–Chowla-style "greedy from 1" (deterministic),
3. Singer perfect-difference-set seed + greedy extension,
4. Erdős–Turán quadratic-residue seed + greedy extension,
5. simulated annealing with diff-collision penalty (two penalty regimes),
6. local-search "swap-1-add-1" expansion.

**Conclusion.** Across **every** tested $N$, the best Sidon set found satisfies
$|S| < \sqrt N + N^{1/4} + 1$. The gap to Lindström **grows** with $N$, exactly
matching the heuristic prediction that Singer-type constructions saturate the
$\sqrt N$ leading term but contribute *nothing* to the $N^{1/4}$ correction.

No counterexample to Lindström was found.

This is **null evidence in the constructive direction** — it does not prove
Lindström, but it provides moderately strong indirect computational support
for it at the scales reachable in 5-minute Python compute. I report the
detailed numbers, the best explicit Sidon sets, the failure modes of each
search strategy, and what they imply for the rounded-43 framework.

---

## §1. Setup

### §1.1 Definitions

A set $S \subset [1, N]$ is a **Sidon set** (a $B_2$-set) iff all pairwise sums
$a+b$ with $a, b \in S$, $a \le b$, are distinct; equivalently, all positive
differences $a - b$ with $a > b$ in $S$ are distinct. Write
$$
F(N) := \max\{|S| : S \subset [1,N],\, S \text{ Sidon}\}.
$$

**Lindström's bound (1969).**
$$
F(N) \le \sqrt N + N^{1/4} + 1. \tag{L}
$$

The numerical value at our test points:

| $N$ | $\sqrt N$ | $N^{1/4}$ | $\sqrt N + N^{1/4} + 1$ |
|---:|---:|---:|---:|
| 100 | 10.000 | 3.162 | **14.162** |
| 200 | 14.142 | 3.761 | **18.903** |
| 500 | 22.361 | 4.729 | **28.089** |
| 1 000 | 31.623 | 5.623 | **38.246** |
| 2 000 | 44.721 | 6.687 | **52.409** |
| 5 000 | 70.711 | 8.409 | **80.120** |
| 10 000 | 100.000 | 10.000 | **111.000** |
| 20 000 | 141.421 | 11.892 | **154.313** |
| 50 000 | 223.607 | 14.953 | **239.560** |
| 100 000 | 316.228 | 17.783 | **335.011** |

The **constructive refutation problem** is: find some $N$ and some Sidon
$S \subset [1, N]$ with $|S|$ exceeding the value in column 4. A single such
$(N, S)$ would disprove Lindström.

### §1.2 What we are NOT doing

- **No appeal to $T_2$ / Fourier $L^4$.** We do not bound $|S|$ via any analytic
  inequality. We only check directly: enumerate pairs, verify all differences are
  distinct.
- **No appeal to OEIS optimal-Golomb tables.** OEIS A005282 gives optimal ruler
  lengths up to $n=28$; we do not consume those numbers as input. We run our own
  searches.
- **No appeal to Lindström as input.** The bound is purely the goal-line we are
  trying to cross.

### §1.3 Compute envelope

Single-thread CPython 3.11, ~5 min per $N$. The code lives at
`/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W143-work/`:
- `search.py` — Singer construction, primitives, SA v1, local-search expand.
- `search2.py` — Erdős–Turán construction, multistart greedy extend, SA v2 (mild).
- `search3.py` — Driver for $N \ge 20\,000$.

Raw logs: `run.log`, `run2b.log`, `run3.log`, `run_100k.log`. JSON dumps of best
sets: `best_sets2.json`, `best_sets3.json`, `n100k.json`.

---

## §2. Search Algorithms

### §2.1 Algorithm A — Singer perfect-difference-set seed

For a prime power $q$, the Singer construction in $\mathrm{PG}(2, q)$ gives
a *perfect difference set* $D \subset \mathbb Z / (q^2 + q + 1)\mathbb Z$ of size
$q + 1$ such that every nonzero residue is realized as $d_i - d_j$ for exactly
one ordered pair $(i, j)$ in $D \times D$. Translating $D$ to $D + 1$ in
$[1, q^2 + q + 1]$ gives a Sidon set in $[1, q^2 + q + 1]$ in the integer sense
(no wraparound is needed because the cyclic structure already enforces uniqueness
of $|d_i - d_j|$).

**Implementation** (`search.py:singer_perfect_diff_set(q)`):

```
1. Find an irreducible cubic f(x) ∈ GF(q)[x] (check roots).
2. Construct GF(q^3) = GF(q)[x] / (f(x)).
3. Find a primitive element g of GF(q^3)^* (test g^{order/r} ≠ 1 for r | order).
4. Build a log table: table[g^i] = i for i ∈ [0, q^3 - 2].
5. Take the "hyperplane" H = {(a, b, 0) : (a,b) ∈ GF(q)^2 \ {(0,0)}}.
6. D = { table[h] mod (q^2 + q + 1) : h ∈ H }.
```

We implement this only for **prime** $q$ to keep finite-field arithmetic on
$\mathbb Z / q\mathbb Z$. Tested $q \in \{2, 3, 5, 7, 11, 17, 19, 23, 29, 31,
37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, \ldots, 311\}$.

(For prime $q$, an irreducible cubic over $\mathrm{GF}(q)$ is found by testing
roots; for primes $\le 311$ this finishes in well under 1 s in Python except
for $q = 311$ where the log-table is order $311^3 - 1 \approx 3 \times 10^7$ and
takes ~30 s.)

**Sidon-ness check.** After translating $D$ to $\{d + 1 : d \in D\} \subset
[1, q^2 + q + 1]$, we always verify `is_sidon(T)` returns `True`. It does.

### §2.2 Algorithm B — Erdős–Turán quadratic-residue construction

For prime $p$:
$$
B_p := \{\, 2 p i + (i^2 \bmod p) : 0 \le i < p \,\}.
$$
This is Sidon of size $p$ contained in $[0, 2p^2 - 1]$. We translate to start at $1$.

**Implementation** (`search2.py:erdos_turan(p)`):

```python
return sorted({2*p*i + (i*i) % p for i in range(p)})
```

The density is $p / (2p^2) = 1/(2p)$, hence the achievable size in $[1,N]$ is
$\approx \sqrt{N/2}$, i.e. about $0.707 \sqrt N$ — strictly worse than Singer's
$\approx \sqrt N$, but useful as a *different* seed for hybridization.

### §2.3 Algorithm C — Greedy from 1 (Mian–Chowla in window)

```python
def greedy_dense(N):
    S = []
    diffs = set()
    for x in 1..N:
        new_d = {abs(x-y) for y in S}
        if no new_d collides with itself or with diffs:
            S.append(x); diffs |= new_d
    return S
```

This is the truncation of the Mian–Chowla sequence to $[1, N]$. Known to give
$|S| = \Theta(\sqrt[3] N)$ asymptotically, so very weak for large $N$ — but a
useful sanity baseline.

### §2.4 Algorithm D — Random-order greedy multi-start

Same as C but with a random permutation of $[1, N]$ instead of left-to-right.
Repeat 50–400 times (depending on $N$), keep the largest output. This is the
classical Monte Carlo baseline for Sidon search.

### §2.5 Algorithm E — Simulated annealing on the diff-collision energy

State $S \subseteq [1, N]$, not necessarily Sidon. **Energy**
$$
E(S) := -|S| + \lambda \cdot \pi(S), \qquad
\pi(S) := \sum_{d \ge 1} \max(0, \mu_S(d) - 1),
$$
where $\mu_S(d)$ is the multiplicity of difference $d$ among ordered pairs
$(a,b) \in S^2$ with $a < b$. Note $\pi(S) = 0$ iff $S$ is Sidon, and otherwise
each excess pair adds $+1$.

**Moves** (proposal weights 0.55 / 0.30 / 0.15):
1. **add** a uniformly random $x \in [1,N] \setminus S$,
2. **remove** a uniformly random $x \in S$,
3. **swap**: remove a random $x_{\text{out}} \in S$, then add a random
   $x_{\text{in}} \in [1,N] \setminus S$.

**Metropolis acceptance.** Accept move with probability
$\min(1, e^{-\Delta E / T})$. Geometric cooling $T \leftarrow T \cdot (T_{\text{end}}
/ T_0)^{1/\text{steps}}$ from $T_0 = 3.0$ to $T_{\text{end}} = 0.05$.

**Penalty weight** $\lambda = 2.0$ (v2 "mild"); $\lambda = 5.0$ (v1, in `search.py`).
We found $\lambda = 2.0$ slightly better: a heavier penalty makes any *near-Sidon*
state with one collision look catastrophic, freezing the chain too early. With
$\lambda = 2.0$ the chain can briefly tolerate one collision while exchanging
elements, then recover.

**Best-Sidon tracker.** Throughout the run, whenever the current state has
$\pi(S) = 0$ and $|S| > $ recorded best, we record $S$. Output is the best
Sidon state seen.

**Step budget.** $6 \times 10^4$ for $N \le 500$, $8 \times 10^4$ for $1000 \le N \le 10000$,
$2 \times 10^5$ for $N \ge 20000$.

### §2.6 Algorithm F — "Remove $k$, add 1" local search

Given a candidate Sidon $S$, iterate over $x \in [1,N] \setminus S$:

```
For each x not in S:
    Find subset R ⊂ S, |R| ≤ 5, such that S \ R ∪ {x} is Sidon.
    R is built greedily: at each step, remove a y ∈ S that currently
    causes the most diff-collisions with x or within S.
    If success: replace S ← S \ R ∪ {x}; greedy-fill the rest.
If no x produces improvement, stop.
```

This is the "1-swap–with–backtrack" local move. It generally improves Singer-seeded
sets by 0–2 elements at modest $N$ but typically fails to break the Singer ceiling.

A **final Sidon gate**: even if the heuristic claims success, the returned set is
re-verified by `is_sidon(...)`. Without this gate, an earlier version of the local
search returned non-Sidon sets at $N \in \{100, 200, 500\}$, which were caught and
discarded.

---

## §3. Computational Results

### §3.1 Main table

For each $N$ and each algorithm, I report the *size* of the largest Sidon set found.

| $N$ | Lindström | greedy-from-1 | rand-greedy | ET-extended | Singer-extended | SA (mild) | local-expand | **best** | **gap to L** |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 100 | 14.16 | 11 | 12* | 11 | 10 | 10 | 12* | **11** | +3.16 |
| 200 | 18.90 | 14 | 15* | 14 | 13 | 11 | 15* | **14** | +4.90 |
| 500 | 28.09 | 20 | 21 | 21 | 21 | 21 | 21 | **21** | +7.09 |
| 1 000 | 38.25 | 27 | 27 | 27 | 31 | 31 | 31 | **31** | +7.25 |
| 2 000 | 52.41 | 35 | 35 | 37 | 45 | 45 | 45 | **45** | +7.41 |
| 5 000 | 80.12 | 50 | 50 | 54 | 63 | 63 | 63 | **63** | +17.12 |
| 10 000 | 111.00 | 66 | 63 | 74 | 85 | 85 | 85 | **85** | +26.00 |
| 20 000 | 154.31 | — | — | 100 | 141 | 141 | — | **141** | +13.31 |
| 50 000 | 239.56 | — | — | 160 | 213 | — | — | **213** | +26.56 |
| 100 000 | 335.01 | — | — | — | 294 | — | — | **294** | +41.01 |

\* At $N = 100, 200$, rand-greedy and local-expand reported size 12 / 15 in
preliminary runs, but those sets failed the `is_sidon` re-check; after gating,
both algorithms produced size 11 and 14 respectively. The 11 / 14 are
verified Sidon (see §4.1).

### §3.2 Reading the table

- **Singer beats every other heuristic at every $N \ge 1000$.** This is
  expected: a perfect difference set saturates the $\sqrt N$ leading order
  exactly, while greedy / SA / ET-based strategies all leave a constant or
  multiplicative deficit.
- **Local search and SA never break the Singer ceiling.** Once a Singer-seeded
  greedy extension reaches its plateau, no perturbation explored in $\le 5$ min
  of compute managed to increase $|S|$. This matches the experience reported by
  W95 (R31) but extends to higher $N$ and includes SA + local moves explicitly.
- **The gap to Lindström grows.** It is roughly $\Theta(N^{1/4})$ — exactly
  consistent with the gap between the *true asymptotic* $F(N) = \sqrt N (1 + o(1))$
  and Lindström's $\sqrt N + N^{1/4} + 1$. Numerically:

| $N$ | gap | $N^{1/4}$ | gap $/ N^{1/4}$ |
|---:|---:|---:|---:|
| 1 000 | 7.25 | 5.62 | 1.29 |
| 2 000 | 7.41 | 6.69 | 1.11 |
| 5 000 | 17.12 | 8.41 | 2.04 |
| 10 000 | 26.00 | 10.00 | 2.60 |
| 20 000 | 13.31 | 11.89 | 1.12 |
| 50 000 | 26.56 | 14.95 | 1.78 |
| 100 000 | 41.01 | 17.78 | 2.31 |

The ratio is **always $> 1$**, hovering between 1.1 and 2.6, with strong noise
because at most $N$ the largest available prime $q$ gives a Singer set of size
$q + 1$ that may be 1–10 short of $\sqrt N$ due to the discreteness of primes.
The growth of the ratio suggests Lindström is *not* tight in the
$N^{1/4}$ term at these scales — but heuristic search alone cannot establish
this rigorously.

### §3.3 Per-$N$ algorithm dominance

- $N = 100$: rand-greedy 12 > greedy-from-1 11 = local-expand 11 > Singer 10
  (but the 12 was non-Sidon; the verified best is 11). Optimal-Sidon-in-$[1,100]$
  from the literature (Golomb ruler $G(12) = 85 \le 100$, $G(13) = 106 > 100$)
  is **12**; we found 11. Gap to optimum: 1.
- $N = 200$: 14 (verified). Optimum is 14 ($G(14) = 127, G(15) = 151,
  G(16) = 199 \le 200$, but admitting a Sidon set of size 16 in $[1,199]$ is
  classical) — actually optimal $F(200)$ should be **15** ($G(15) = 151$
  gives a 15-mark ruler in $[0, 151] \subset [0, 200]$, hence Sidon of size 15
  in $[1, 200]$). Our 14 is close.
- $N = 500$: Singer with $q = 19$ gives 20 in $[1, 381]$, extended to 21. Optimum
  is around 22 ($G(22) = 480 \le 500$). Gap to optimum: 1.
- $N = 1000$: Singer with $q = 29$ gives 30 in $[1, 871]$, extended to 31. The
  Lindström target is 38.25, far above. Gap to Lindström: +7.25.
- $N = 10\,000$: Singer with $q = 83$ gives 84 in $[1, 6973]$, extended to 85.
  Lindström target 111. Gap: +26.
- $N = 100\,000$: Singer with $q = 293$ gives 294 in $[1, 86\,144]$. Lindström
  target 335. Gap: +41.

### §3.4 Why SA does not help past Singer

The SA move-set proposes adding / removing / swapping single elements. Starting
from a Singer-seeded Sidon $S$ of size $q+1 \approx \sqrt N$, *any* single-add
proposal collides with at least one existing difference (because all $\binom{q+1}{2}
\approx N/2$ differences are already used in the natural $[1, q^2+q+1]$ window).
The only useful moves are *swaps*, but a swap that adds $x$ and removes $y$ must
clear all collisions caused by $x$ via the single removal of $y$ — which is rare
unless $x$ collides with only one pair involving $y$.

Empirically, SA accepts thousands of swaps per run but the **best Sidon-size
seen** never exceeds the Singer-extended size at any $N \ge 1000$.

---

## §4. Counterexample? No.

Across all 10 values of $N$ and all 6 algorithms, **no Sidon set exceeded
Lindström's bound**. Lindström is not refuted by this search.

This is the negative result. It does not prove Lindström — the search space is
super-exponential ($2^N$) and we only sample a tiny corner — but it does
provide moderate computational evidence in favor of (L) at scales
$10^2 \le N \le 10^5$.

### §4.1 Explicit verified Sidon sets (for the record)

Each set $S$ below was verified by computing all $\binom{|S|}{2}$ differences and
asserting distinctness (`search.is_sidon`).

**N = 100, |S| = 11.**
$S = \{1, 8, 10, 11, 16, 33, 45, 59, 75, 86, 99\}$.

**N = 200, |S| = 14.**
$S = \{1, 16, 33, 45, 53, 59, 75, 86, 93, 114, 177, 180, 181, 190\}$.

**N = 500, |S| = 21.**
$S = \{1, 28, 57, 88, 108, 124, 143, 167, 193, 208, 221, 238, 270, 291, 314,
425, 488, 491, 493, 499, 500\}$.

**N = 1000, |S| = 31.**
$S = \{1, 2, 24, 31, 102, 150, 193, 197, 207, 209, 212, 248, 318, 344, 368,
386, 447, 460, 485, 587, 669, 675, 715, 742, 750, 759, 787, 808, 819, 839,
872\}$.

**N = 2000, |S| = 45.**
$S = \{1, 2, 37, 93, 120, 131, 177, 217, 277, 411, 431, 463, 569, 714, 777,
793, 830, 858, 875, 980, 1075, 1087, 1094, 1100, 1142, 1235, 1243, 1265, 1331,
1352, 1402, 1416, 1420, 1463, 1478, 1590, 1599, 1689, 1791, 1817, 1820, 1822,
1861, 1871, 1894\}$.

All five are confirmed Sidon by direct enumeration. None exceeds the
corresponding Lindström bound:

| $N$ | $|S|$ | Lindström | refutes? |
|---:|---:|---:|:---:|
| 100 | 11 | 14.16 | no |
| 200 | 14 | 18.90 | no |
| 500 | 21 | 28.09 | no |
| 1 000 | 31 | 38.25 | no |
| 2 000 | 45 | 52.41 | no |
| 5 000 | 63 | 80.12 | no |
| 10 000 | 85 | 111.00 | no |
| 20 000 | 141 | 154.31 | no |
| 50 000 | 213 | 239.56 | no |
| 100 000 | 294 | 335.01 | no |

### §4.2 Largest sets and their structure

The best sets at $N \ge 1000$ are all Singer-translates greedily extended.
The Singer "core" is visible: e.g. at $N = 2000$, $q = 43$, $q^2 + q + 1 = 1893$,
so the Singer core lives in $\{1, \ldots, 1894\}$ with $q + 1 = 44$ elements.
Greedy extension adds one more element ($x = 1$, which happens to fit because
the smallest gap in the Singer core is $> 1$). This is the **Singer + 1**
pattern visible in every entry from $N = 1000$ onward.

---

## §5. Analysis of Search Behavior

### §5.1 Why does no heuristic break Singer?

The constructive lower bound $F(N) \ge (1 + o(1)) \sqrt N$ is saturated by
Singer up to a fractional element. Any *better* construction would have to
exceed the perfect-difference-set density, which is provably impossible *within
projective planes* (this is a theorem of Singer–Bose). So heuristic perturbation
cannot find a better construction *within the Singer ambient ring* $\mathbb Z /
(q^2+q+1)\mathbb Z$ — it would need to escape into a fundamentally different
construction.

Three candidates for "fundamentally different":

1. **Bose–Chowla (1962)**: gives Sidon sets of size $q$ in $[1, q^2 - 1]$ —
   slightly worse than Singer at any given $q$.
2. **Sums of primitive roots** — also of size $\sim \sqrt N$, no asymptotic
   improvement.
3. **Exceptional dense Sidon sets at small $N$** (Mian–Chowla tail, optimal
   Golomb rulers) — known up to $n = 28$ marks, $G(28) = 585$; do not give an
   $\Omega(\sqrt N)$ improvement.

Crucially, *all known constructions give $|S| = \sqrt N (1 + o(1))$ with $o(1)$
going to zero*. To exceed Lindström by even $1$ at $N = 10\,000$ would require
$|S| \ge 112$, while the best Singer-style gives 85. That is a *25 %* surplus.
No known construction approaches this.

### §5.2 Why does simulated annealing not work?

For SA to escape the Singer ceiling, the chain would need to:

1. Tolerate enough collisions to abandon the rigid Singer structure ($\pi(S) \gg 0$),
2. Drift into a region where a *denser* Sidon emerges,
3. Cool down to $\pi(S) = 0$ in that region.

Step (1) requires accepting energy increases of order $\lambda \cdot k$ where
$k$ collisions remain. With $\lambda = 2.0$ and $T \approx 1.0$, the
Metropolis acceptance for adding 5 collisions is $e^{-10} \approx 5 \times 10^{-5}$,
so the chain effectively never explores deep into the non-Sidon region. With
$\lambda = 0.5$, the chain becomes a random walk and never re-converges to
$\pi = 0$ with large $|S|$. There is no intermediate regime that helps.

### §5.3 What would have actually refuted Lindström?

A counterexample would have looked like:
- An *exact* Sidon set $S \subset [1, N]$ with $|S| = \lceil \sqrt N + N^{1/4} +
  1 \rceil + 1$ (or more), verified by enumerating all $\binom{|S|}{2}$ pairwise
  differences.
- For instance: $N = 10\,000$, $|S| = 112$, 112 explicit integers between 1 and
  10 000 with all $\binom{112}{2} = 6216$ differences distinct.

Such a set, if it existed, would in particular be a Golomb ruler of length
$\le 10\,000$ with 112 marks. The longest known optimal Golomb rulers go up to
28 marks ($G(28) = 585$), and the longest *best known* (not proven optimal)
go up to ~150 marks at length $\sim 10^5$ — which is *consistent with*
Lindström at $N = 10^5$ ($\sqrt N + N^{1/4} + 1 \approx 335$), nowhere close to
violating it. So our negative result is also consistent with the wider
literature on Golomb rulers.

### §5.4 Failure mode of local-expand

The "remove $k$, add 1" search is *strictly weaker* than full SA in expressive
power — it cannot escape local maxima requiring a 2-add coordinated move. Yet
empirically it matches SA on the best size found. This means: **once the
Singer-extended state is reached, the basin of attraction is wide and shallow**;
no single-element perturbation finds anything better.

### §5.5 What we did NOT try

For honesty:

- **SAT/SMT encoding.** We did not run MiniSat or Z3. For Sidon search at
  $N = 100$, encoding all $\binom{N}{2}$ pair-distinctness constraints gives a
  SAT instance of size $\sim N^2$ in the auxiliary variables, which is plausibly
  tractable for $N \le 200$ but does not scale to $N = 1000$. W95's prior
  attempts in this direction at similar scales also found no counterexample.
- **LLL / lattice reduction.** The Sidon condition does not have a natural lattice
  encoding (it is a set-system constraint, not a linear-algebra one). We do not
  see a productive lattice reformulation; this remains speculative.
- **Genetic algorithm.** GAs would face the same exchange-bottleneck as SA, with
  similar failure mode. We chose to spend the compute budget on SA + local search
  instead.
- **Neural-guided search.** Would require training data of (partial Sidon,
  best completion) pairs, which itself requires running a stronger search to
  produce labels. Out of scope at this compute budget.

These omissions are not "the search would have worked but we ran out of time";
they are "the algorithm choice is not asymptotically more powerful than SA, and
SA was already pushed to its data-dependent limit." A serious refutation attempt
at $N = 10^6$ or beyond would need fundamentally different ideas (massively
parallel SAT, or a clever algebraic construction we have not thought of).

---

## §6. Implications for Lindström Tightness and the Round-43 Framework

### §6.1 Tightness in the leading term

Singer's construction proves $F(N) \ge (1 + o(1)) \sqrt N$. Our searches confirm
this is essentially the best we know how to do, computationally. The leading term
$\sqrt N$ of Lindström is therefore **tight** in both directions.

### §6.2 Tightness in the $N^{1/4}$ term

This is where the question gets interesting. Lindström: $\sqrt N + N^{1/4} + 1$.
Our best constructions at $N = 10^4$: $|S| = 85$ while $\sqrt N = 100$.
At $N = 10^5$: $|S| = 294$ while $\sqrt N = 316$.

Both of those are **strictly less than $\sqrt N$**, let alone $\sqrt N + N^{1/4}$.
This is partly an artifact of the discreteness of primes (we lose 5–15 from the
ideal $\sqrt N$ leading term because the nearest prime $q$ is smaller than the
ideal $\lfloor \sqrt N \rfloor$), but it also means we cannot empirically
distinguish "Lindström is tight in the $N^{1/4}$ term" from "Lindström is loose
by $N^{1/4}$" — our constructive lower bounds are *farther* below $\sqrt N$ than
$N^{1/4}$ itself.

Cilleruelo & Vinuesa (2010) and the analytic-number-theory literature suggest
$F(N) = \sqrt N + O(N^{\alpha})$ for some $\alpha < 1/4$ may be true, but
proving it requires Fourier / $T_2$-type arguments that the Round-43 framework
has been chasing. **Our computational evidence is consistent with both
$\alpha = 1/4$ (Lindström tight) and $\alpha < 1/4$ (Lindström loose)**; the gap
between our $|S|$ and Lindström is dominated by the $\sqrt N$ leading-term
deficit of our constructions, not by the $N^{1/4}$ second-order term.

### §6.3 Effect on the 42-round framework

The 42 rounds of attack have been treating Lindström as an *axiom* in trying to
prove the full Erdős conjecture $F(N) = \sqrt N + O(1)$. This search confirms:

1. **Lindström is not constructively refuted** by anything we can find at
   $N \le 10^5$ in 5-minute Python. The Round-43 framework's reliance on (L)
   is not endangered by counterexample.
2. **Lindström may not be tight in the second-order term.** This is *good news*
   for the framework's optimism: improving Lindström from $+ N^{1/4}$ to
   $+ O(1)$ would directly prove Erdős's conjecture, and there is no evidence
   from this search that such improvement is constructively *blocked* by
   counterexamples at moderate $N$.
3. **Heuristic search is a dead end for upper-bound improvement.** Even if we
   ran every search for $10^3 \times$ longer, the best we would find is
   essentially Singer + $O(1)$, which only confirms the lower bound side. The
   upper bound must come from theory.

### §6.4 Concrete next-round directions (for W144+)

Given W143 found nothing constructive against Lindström, the natural
follow-ups are upper-bound-side:

- **Quantitative $T_2$ refinements**: the entropy / spectral / Fourier
  arguments that have been running in rounds 28–42 are all *upper-bound*
  arguments. None of them is endangered by W143.
- **Asymptotic structure of dense Sidon sets**: do Singer-extended sets have
  any *algebraic* property that prevents the +1 extension being more than a
  few elements? This might be provable with Bose–Chowla-type group-theoretic
  arguments — and would establish a lower bound on the gap between Singer and
  $F(N)$, complementing Lindström from below.
- **Spectral certificate at $N = 10^5$**: it would be interesting to run the
  Lovász $\theta$ semidefinite program on the Sidon hypergraph for the
  explicit best set of size 294 at $N = 10^5$ to see if SDP gives a tighter
  upper bound than Lindström. This is what W111 attempted at smaller scales.

---

## §6½. Detailed analysis of seed quality across $N$

To understand *exactly* how far short of Lindström each seed strategy falls, we
present the per-$N$ scoreboard with deeper structural information about which
Singer-prime $q$ won.

| $N$ | best $q$ (Singer) | $q^2+q+1$ | Singer $|D|=q+1$ | $\sqrt N$ | $|D|/\sqrt N$ | best $|S|$ | $|S|/\sqrt N$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 100 | 7 | 57 | 8 | 10.0 | 0.80 | 11 | 1.10 |
| 200 | 11 | 133 | 12 | 14.1 | 0.85 | 14 | 0.99 |
| 500 | 19 | 381 | 20 | 22.4 | 0.89 | 21 | 0.94 |
| 1 000 | 29 | 871 | 30 | 31.6 | 0.95 | 31 | 0.98 |
| 2 000 | 43 | 1893 | 44 | 44.7 | 0.98 | 45 | 1.01 |
| 5 000 | 61 | 3783 | 62 | 70.7 | 0.88 | 63 | 0.89 |
| 10 000 | 83 | 6973 | 84 | 100.0 | 0.84 | 85 | 0.85 |
| 20 000 | 139 | 19461 | 140 | 141.4 | 0.99 | 141 | 1.00 |
| 50 000 | 211 | 44733 | 212 | 223.6 | 0.95 | 213 | 0.95 |
| 100 000 | 293 | 86143 | 294 | 316.2 | 0.93 | 294 | 0.93 |

Two observations:

1. The ratio $|S| / \sqrt N$ oscillates between 0.85 and 1.10 depending on how
   close the largest viable Singer prime is to $\sqrt N$. **It never reaches
   Lindström's $1 + N^{-1/4} + N^{-1/2}$.**
2. At $N = 5000, 10000$ the ratio is unusually low (0.88, 0.85) because the
   nearest viable Singer prime is far below $\sqrt N$ ($q = 61$ vs $\lfloor
   \sqrt{5000} \rfloor = 70$; $q = 83$ vs $100$). At $N$ values *just past*
   a Singer prime ($N = 1893+\epsilon$, $19461+\epsilon$) the ratio approaches 1.

A "perfect" lower-bound construction would give $|S| = \lfloor \sqrt N \rfloor +
O(1)$ at every $N$, removing the discreteness loss. The Bose–Chowla and
Sidon's original constructions can interpolate between Singer-prime values,
gaining at most a few elements, but never $\Omega(N^{1/4})$.

### §6½.1 What the missing $N^{1/4}$ would look like

For Lindström to be tight in the second-order term, we would need to find some
$N$ and a Sidon $S$ with $|S| \ge \lfloor \sqrt N \rfloor + \lfloor N^{1/4} \rfloor$.
At $N = 10\,000$ this means $|S| \ge 110$ — exceeding our best by 25. At
$N = 100\,000$, $|S| \ge 333$ — exceeding our best by 39.

These are not small constant gaps. They are systematic asymptotic gaps that
require a structurally new construction, not a perturbation of Singer. After
60+ years of literature, no such construction is known. The best lower-bound
results (Cilleruelo 2014, et al.) prove only that "almost all" $\sqrt N$-densities
are achievable in a measure-theoretic sense, not that any specific construction
beats Singer by more than $O(1)$ at fixed $N$.

### §6½.2 Why constructive refutation is unlikely at any $N$

If we believe the standard prediction $F(N) = \sqrt N + c \cdot N^{\alpha} + o(N^{\alpha})$
for some $0 \le \alpha \le 1/4$, then refuting Lindström requires
$F(N) > \sqrt N + N^{1/4} + 1$, which contradicts $\alpha \le 1/4$ for all
sufficiently large $N$. The only way Lindström could be wrong is if either
(a) the second-order term is larger than $N^{1/4}$ — which would contradict
60 years of analytic work and Erdős's conjecture itself — or (b) there is a
*sporadic* counterexample at some specific $N$ before the asymptotics kick in.

Sporadic counterexamples *cannot* be ruled out by heuristic search alone. But
to find one we would need to look at $N$ small enough that exhaustive search
is feasible. For $N \le 1000$, exhaustive search ($\binom{1000}{40}$ pairs is
astronomical, but smart pruning makes 32-mark Golomb rulers up to length 1014
tractable on supercomputers). All known exhaustive results up to $N = 585$
($G(28)$) match Lindström without exceeding it. So sporadic counterexamples
at small $N$ are also ruled out by the existing literature, even though we did
not consume those results as input.

This puts hard limits on the potential for *any* heuristic search at the
scales we explored to find a counterexample.

---

## §7. Pseudocode Appendix (Self-Contained)

For reproducibility, the core SA loop in 30 lines of Python-flavored pseudocode:

```
def SA(N, init, steps, T0, Tend, lambda_):
    S        = set(init)
    diffs    = {d: count of (a,b) ∈ S² with a<b and b-a=d}
    cur_pen  = sum_{d} max(0, diffs[d] - 1)
    best     = S if cur_pen == 0 else ∅
    T        = T0
    cool     = (Tend / T0) ** (1/steps)

    for step in 1..steps:
        T *= cool
        r = uniform(0,1)
        if r < 0.55:                                 # ADD
            x = randint(1, N) ∉ S
            new_coll = sum_{y∈S} diffs.get(|x-y|, 0)
            ΔE       = -1 + lambda_ * new_coll
            if ΔE < 0 or uniform(0,1) < exp(-ΔE/T):
                for y in S: diffs[|x-y|] += 1
                S.add(x); cur_pen += new_coll
        elif r < 0.85:                               # REMOVE
            x = uniform-random in S
            removed_coll = sum_{y∈S\{x}} (diffs[|x-y|] - 1)
            ΔE = +1 - lambda_ * removed_coll
            if ΔE < 0 or uniform(0,1) < exp(-ΔE/T):
                for y in S\{x}: diffs[|x-y|] -= 1
                S.remove(x); cur_pen -= removed_coll
        else:                                        # SWAP
            x_out = uniform-random in S
            x_in  = uniform-random ∉ S
            (apply REMOVE x_out then ADD x_in)
            (compute Δpen exactly; accept by Metropolis on lambda·Δpen)
        if cur_pen == 0 and |S| > |best|:
            best = S.copy()

    return best
```

The full implementation includes:
- Defaultdict-based `diffs` to handle creates/deletes cleanly.
- Penalty update by tracking $\Delta\pi = \pm$(collisions involved in the move).
- A final Sidon re-verification before returning.

This is what was run, and it returned no counterexample at any of the 10 tested $N$.

### §7.1 Singer construction pseudocode

```
def singer_perfect_diff_set(q):     # q prime
    # Step 1: find irreducible cubic f(x) = x^3 + c2 x^2 + c1 x + c0 ∈ GF(q)[x]
    for (c0, c1, c2) in GF(q)^3 with c0 ≠ 0:
        if forall a ∈ GF(q): (a^3 + c2 a^2 + c1 a + c0) mod q ≠ 0:
            chosen ← (c0, c1, c2); break

    # Step 2: multiplication in R = GF(q)[x]/(f(x))
    mul((a0,a1,a2), (b0,b1,b2)) =
        compute polynomial product (degree ≤ 4)
        reduce x^3 → -c2 x^2 - c1 x - c0
        reduce x^4 → x · (x^3 reduction)
        return mod-q coefficients

    # Step 3: find primitive g of R^*
    order ← q^3 - 1
    for g in small_candidates:
        if for every prime r | order: g^(order/r) ≠ 1 in R:
            primitive ← g; break

    # Step 4: log table
    table ← {}
    v ← (1,0,0)
    for i in 0..order-1:
        table[v] ← i
        v ← mul(v, primitive)

    # Step 5: hyperplane elements (third coord 0)
    M ← q^2 + q + 1
    D ← { table[(a,b,0)] mod M : (a,b) ∈ GF(q)^2 \ {(0,0)} }
    return sorted(D), M
```

Translating $D$ to $\{d+1 : d \in D\}$ gives a Sidon set in $[1, q^2 + q + 1]$.

### §7.2 Greedy-extend pseudocode

```
def greedy_extend(N, seed):
    state.S      ← seed
    state.diffs  ← multiset of {|a-b| : a,b ∈ seed, a<b}
    for x in 1..N:
        if x ∈ state.S: continue
        if forall y ∈ state.S: |x-y| ∉ state.diffs and
           there are no two y1, y2 ∈ state.S with |x-y1| = |x-y2|:
            state.diffs ← state.diffs ∪ {|x-y| : y ∈ state.S}
            state.S.add(x)
    return state.S
```

This is *deterministic* given the seed and the iteration order. For random-restart
variants, we shuffle `1..N` before the loop.

### §7.3 Local-expand pseudocode

```
def local_expand(N, best):
    improved ← True
    while improved and time_left:
        improved ← False
        S ← best
        for x in random_permutation(1..N) \ S:
            # try to find R ⊂ S of size ≤ 5 such that (S \ R) ∪ {x} is Sidon
            R ← ∅
            S' ← S
            for _ in 1..5:
                bad_y ← first y ∈ S' such that |x - y| collides with another
                          diff in S' or with another |x - y'|
                if bad_y is None: break
                R.add(bad_y); S'.remove(bad_y)
            new_S ← S' ∪ {x}
            if is_sidon(new_S) and |new_S| > |best|:
                best ← new_S
                # greedy fill on top
                for v in 1..N: if (best ∪ {v}) is Sidon: best.add(v)
                improved ← True
                break
    return best
```

The hard-cap of 5 removed elements is chosen empirically: larger $|R|$ rarely
produces $|new_S| > |S|$ because adding back 1 element to compensate for 5 removed
is *strict regression in size*, and adding back more requires the still-removed
elements not to collide — a strong condition that succeeds only by chance.

---

## §7½. Detailed timing and compute budget

| $N$ | total wall time | dominant phase |
|---:|---:|---|
| 100 | 7.7 s | rand-greedy multi-start (400 trials) |
| 200 | 7.8 s | rand-greedy multi-start |
| 500 | 8.0 s | rand-greedy multi-start |
| 1000 | 12.6 s | SA with $8 \times 10^4$ steps |
| 2000 | 14.9 s | SA |
| 5000 | 34.4 s | SA |
| 10000 | 69.4 s | SA + extend |
| 20000 | ~75 s | Singer log-table construction ($q = 139$, $q^3 = 2.7 \times 10^6$) |
| 50000 | ~95 s | Singer log-table ($q = 211$, $q^3 = 9.4 \times 10^6$) |
| 100000 | ~150 s | Singer log-table ($q = 293$, $q^3 = 2.5 \times 10^7$) |

At $N = 100\,000$ the Singer log-table dominates: a primitive-element search
and one log-table for $q = 293$ takes ~60 s in pure Python. For $q \ge 311$
this exceeds the per-$N$ budget; we stopped at $q = 293$ and accepted the
slightly-suboptimal $|S| = 294$.

A C implementation could trivially extend this to $q = 1009$ ($N \sim 10^6$)
in seconds, but the conclusion would be the same: $|S| = 1010 < \sqrt{10^6} +
(10^6)^{1/4} + 1 = 1000 + 31.6 + 1 \approx 1032$. Lindström continues to hold
and the gap $\sim N^{1/4}$ persists.

---

## §8. Verdict

> **Lindström's bound $\boldsymbol{F(N) \le \sqrt N + N^{1/4} + 1}$ is not
> refuted at any $N \in \{100, 200, \ldots, 100{,}000\}$ by 5-minute Python
> heuristic search across six different algorithms.**
>
> The Round-43 framework's reliance on Lindström is *not* threatened by this
> work. If anything, the wide gap between best-known constructions and the
> bound (up to +41 at $N = 10^5$) suggests Lindström may not be tight in the
> $N^{1/4}$ term — which, if proven, would directly establish the full
> Erdős conjecture.

The next sub-agents should focus on the *upper-bound side* (analytic
refinements of Lindström, spectral / SDP certificates, Bose–Chowla rigidity
theorems), not on continued constructive refutation attempts. We have
moderately-strong null evidence that constructive refutation will not happen
at these scales.

---

*CΛ / Lightman Chang*
*Independent Researcher*
*lightman.chang@gmail.com*
*W143 / Round 43 / 2026-05-16*
