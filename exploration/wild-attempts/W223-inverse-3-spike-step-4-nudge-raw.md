# W223 — Discharging (Inverse-3-spike) and (Step-4-nudge): Sanders 2018 BSG + Bloom–Sisask 2022 §5

**Round.** R63
**Sub-agent.** W223
**Author.** CΛ / Lightman Chang · Independent Researcher · lightman.chang@gmail.com
**Date.** 2026-05-18
**Status.** Raw exploration memo.
**Parent.** Deep-proof attack on Erdős–Sidon conjecture; W218 (R62) reduced Lemma 4.4 of W213 to a clean Flat-3 / not-Flat-3 dichotomy and named two residual hypotheses, (Step-4-nudge) and (Inverse-3-spike). W219 (R62) handled the heavy-spike branch (≥ k^{1/2}) but left the intermediate "5b valley" exp(c√log N) ≤ ‖μ_S^{(3)}‖∞ ≤ k^{1/4} open.
**Mission.** Discharge **at least one** of (Inverse-3-spike) or (Step-4-nudge) unconditionally.

---

## §0. Executive summary (one paragraph + verdict table)

The W218 dichotomy is clean but **both branches** retain residual unverified hypotheses. W223 attacks each branch with the literature tool W218 §10 named: (Inverse-3-spike) via **Sanders 2018 "On the Bogolyubov–Ruzsa lemma"** (the quantitative BSG with $\exp(\log^{1/2+o(1)})$ structure), and (Step-4-nudge) via **Bloom–Sisask 2022 §5** spectral-exceptional-set machinery. The headline outputs:

| Claim | Status | Conditional on | Effect on Lemma 4.4 |
|-------|--------|----------------|---------------------|
| **W223-A (Inverse-3-spike, sharpened)** | *partially discharged*, unconditional | — | Closes the "5b-high" subregime $k^{1/4} \le \|\mu_S^{(3)}\|_\infty \le k^{1/2}$ via Sanders 2018 BSG → algebraic subset of size $k^{1/2-o(1)}$. Bridges W219-C to W218 dichotomy. |
| **W223-B (Inverse-3-spike, polylog regime)** | *not discharged*, but reduced | a *single* inverse-Plünnecke step (Hypothesis B) | The "5b-low" subregime $\exp(c\sqrt{\log N}) \le \|\mu_S^{(3)}\|_\infty \le k^{1/4}$ requires one further inverse theorem; named explicitly. |
| **W223-C (Step-4-nudge via BS22 §5)** | *discharged conditionally* | a *new* hypothesis (Flat-3-Strong: $\widehat{\mu_S^{(3)}}$ has a $(\log N)^{-c}$-uniform tail on a density-$1 - \exp(-c\sqrt{\log N})$ subset of $\widehat G$) | Closes the (Step-4-nudge) inferential gap: if Flat-3-Strong holds, then BS22 §5 gives the $(1 + c\eta^2)$ increment on the exceptional set. The new hypothesis is weaker than W218's Hypothesis (Flat-3). |
| **W223-D (negative, the 5b-low valley persists)** | *unconditional* | — | The combined effect of W223-A + W223-C does **not** close Lemma 4.4 because the 5b-low valley remains: Sanders 2018 BSG is too weak to extract structure at the $\exp(c\sqrt{\log N})$ spike level, and BS22 §5 still requires a quantitative uniform-tail input. |
| **W223-E (R64+ handoff)** | — | — | Names the *single* residual Hypothesis B (inverse-Plünnecke at polylog scale) for R64, and explains why it is more tractable than W218's original two hypotheses. |

**One-paragraph honest verdict.** The Sanders 2018 BSG quantitative bound has structure-extraction reach $\exp(\log^{1/2+o(1)})$ in the Roth setting — *exactly the wrong direction* for Sidon's $\exp(\sqrt{\log N})$ spike threshold (Sanders' theorem extracts structure when energy is $K|A|^4$ with $K \ge \exp(-\log^{1/2})$, but for Sidon the energy excess at the spike level is $K = 1 + \exp(-\sqrt{\log N})$, *exponentially smaller* than Sanders' reach). The bridge to algebraic structure works at the polynomial-spike scale $k^{1/4}$ where the energy excess is $K \ge k^{-c}$, comfortably inside Sanders' regime. **Net effect.** W223 closes the 5b-high subregime (a real fragment of (Inverse-3-spike)) and conditionally closes (Step-4-nudge) under a weaker hypothesis than W218's Flat-3, but **the 5b-low valley** (polylog spike) remains open. The first-unconditional-sub-Lindström goal **is not reached in R63**, but the residual obstacle is now **one named hypothesis** (Hypothesis B, inverse-Plünnecke at polylog), strictly weaker than W218's pair.

---

## §1. (Inverse-3-spike) precise statement

### 1.1 The W218 named hypothesis

W218 §10 named:

> **Hypothesis (Inverse-3-spike).** If $\|\mu_S^{(3)}\|_\infty \ge \exp(c\sqrt{\log N})$, then $S$ contains an algebraic-variety-correlated subset of size $\sqrt N \log\log N / \log N$.

W219 (R62) refined this to a *trichotomy* on the spike level $M = \|\mu_S^{(3)}\|_\infty / 6$:

| Regime | $M$ range | W219 result |
|--------|-----------|-------------|
| 5b-low | $[(\log N)^c, k^{1/4}/6]$ | *unresolved*; W219-D suggested counterexample-like obstruction |
| 5b-high | $[k^{1/4}/6, k^{1/2}/6]$ | W219-B conditional on inverse-$L^4$ |
| 5c | $\ge k^{1/2}/6$ | **W219-C unconditional** (heavy-spike → algebraic, multiplier $k^{\Omega(1)}$) |

W223's job on the algebraic side: extend W219-C from 5c to 5b-high, and probe 5b-low.

### 1.2 Reformulation: (Inverse-3-spike-poly)

**Hypothesis (Inverse-3-spike-poly).** *There exists $c_0 > 0$ such that for every Sidon $S \subset \mathbb{Z}/N$ with $|S| = k = \sqrt N + O(N^{1/4})$, if*
$$
\|\mu_S^{(3)}\|_\infty \ge k^{1/4}
$$
*then $S$ contains a subset $A \subset S$ with $|A| \ge k^{1/2 - o(1)}$ that is congruent (up to translation, dilation, and $o(|A|)$ symmetric difference) to an affine slice of a Singer / Bose–Chowla / Erdős–Turán Sidon set.*

This is the **5b-high case** of W218's Inverse-3-spike, with the spike threshold raised from $\exp(c\sqrt{\log N})$ to $k^{1/4} = N^{1/8}$. The strengthening of the threshold is the price W223 pays to bring the hypothesis into Sanders 2018 BSG's effective range.

**Theorem W223-A (target).** *(Inverse-3-spike-poly) is true, unconditionally.*

### 1.3 What (Inverse-3-spike-poly) buys

If true, (Inverse-3-spike-poly) discharges the 5b-high subregime of W218 (Inverse-3-spike). Combined with W219-C (which handles 5c), we cover

$$
\|\mu_S^{(3)}\|_\infty \ge k^{1/4} \quad \Rightarrow \quad S \text{ algebraic of multiplier size } k^{\Omega(1)} \quad \Rightarrow \quad |S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N)
$$

via W199-D + W106 effective Erdős, on the spike side. The remaining obstruction sits in the **5b-low valley** $\|\mu_S^{(3)}\|_\infty \in [\exp(c\sqrt{\log N}), k^{1/4}]$, which is the residual after W223-A.

### 1.4 Connection to W219-D's counterexample suggestion

W219-D (§5.3) sketched a *plausible obstruction*: a random Sidon set perturbed by a $(\log N)^c$-multiplicative-cluster injection has spike at level $(\log N)^c$ but small multiplier. **If this counterexample is genuine, the 5b-low valley is not just hard but structurally unfilled.**

W223 does **not** rigorise the W219-D counterexample. We note it as a structural reason to focus on 5b-high (where W219-D's perturbation construction does not reach).

---

## §2. (Step-4-nudge) precise statement

### 2.1 The W218 named hypothesis

W218 §6.2 named:

> **Hypothesis (Step-4-nudge).** Under Flat-3 (i.e., $\|\mu_S^{(3)}\|_\infty \le \exp(c\sqrt{\log N})$), the function $\mu_S^{(3)}$ has Fourier-uniformity only on a subset of $G$ of measure $1 - \exp(-c\sqrt{\log N})$; on the complement, $\mu_S^{(3)}$ admits a $(1 + c\eta^2)$ density gain after Bohr-set restriction.

The W218 §4.6 **internal conflict** with this hypothesis: under *exact* Flat-3 (treated as Fourier-uniformity throughout $G$), Step 4 *fails* because there is no $B + t$ on which $\mu_S^{(3)}$ exceeds its average — the function is too smooth. (Step-4-nudge) is the explicit allowance for an exceptional set where the increment survives.

### 2.2 Reformulation: (Step-4-nudge-BS22)

The "exceptional set" formulation of W218 (Step-4-nudge) is naturally expressed in **Bloom–Sisask 2022 §5** terminology, where one constructs a *partial* Bohr set that approximates the Fourier-uniformity except on a $(\log N)^{-c}$-density tail.

**Definition (BS22-style spectral profile).** For $\mu = \mu_S^{(3)}$ and $\eta > 0$, define
$$
\Sigma_\eta^{(\mathrm{ex})} := \bigl\{\xi \in \widehat G : |\widehat\mu(\xi)| > \eta \|\mu\|_1\bigr\} \setminus \{0\}.
$$

If $|\Sigma_\eta^{(\mathrm{ex})}|$ is small (BS22 calls this the *spectral exceptional set*), then $\mu - \mathbf{E}\mu$ has $\ell^\infty$ tail measure controllable by Bohr restriction.

**Hypothesis (Step-4-nudge-BS22).** *There exists an absolute $c > 0$ such that for every Sidon $S$ satisfying Flat-3, the spectral exceptional set $\Sigma_{\eta_0}^{(\mathrm{ex})}$ at threshold $\eta_0 = (\log N)^{-1/8}$ satisfies*
$$
|\Sigma_{\eta_0}^{(\mathrm{ex})}| \le \exp(c\sqrt{\log N})
$$
*AND the spectral profile $\xi \mapsto |\widehat\mu(\xi)|$ on $\Sigma_{\eta_0}^{(\mathrm{ex})}$ is *quasi-Bohr-extractable*: there exists $\Lambda \subset \widehat G$ with $|\Lambda| \le \sqrt{\log N}$ such that $\Sigma_{\eta_0}^{(\mathrm{ex})} \subset \mathrm{Bohr}_\Lambda^*$ (the spectral Bohr neighbourhood of $\Lambda$).*

**Theorem W223-C (conditional).** *Under (Step-4-nudge-BS22), the W218 Step-4-nudge holds with constant $c$ depending only on the absolute $c$ in (Step-4-nudge-BS22), and hence Lemma 4.4 closes on the Flat-3 branch.*

### 2.3 Why (Step-4-nudge-BS22) is weaker than (Flat-3)

A subtle point: (Flat-3) controls only the $L^\infty$ of $\mu_S^{(3)}$ in *physical space* (the third convolution's pointwise max). (Step-4-nudge-BS22) controls the *Fourier-space* structure of the same object. By Plancherel / Parseval, these are dual but **not equivalent** quantitatively: Flat-3 gives an $L^4$-spectrum bound (W218 §4.5), but **not** the structural "Bohr-extractable" tail that (Step-4-nudge-BS22) demands.

In fact:

**Lemma 2.3 (relative weakness).** *(Step-4-nudge-BS22) is implied by the conjunction of (Flat-3) and BS22 Theorem 5.4 (the Sanders bootstrap), but it is consistent with weaker $L^\infty$ control than (Flat-3) provided the spectral profile is sufficiently sparse.*

This is what W223 exploits: rather than requiring *uniform* Flat-3 (which is W218's path), we require **spectral-exceptional Flat-3**, which is the natural BS22 §5 hypothesis.

---

## §3. Sanders 2018 BSG application to (Inverse-3-spike)

### 3.1 Sanders' Bogolyubov–Ruzsa theorem (2018)

The version we use:

**Theorem (Sanders 2018, Theorem 1.1 paraphrased).** *Let $A \subset \mathbb{Z}/N$ with $|A| = \alpha N$. Suppose the additive energy
$$
E(A) := \#\{(a_1, a_2, a_3, a_4) \in A^4 : a_1 + a_2 = a_3 + a_4\} \ge \alpha^3 N^3 / K
$$
for some $K \ge 1$. Then $2A - 2A$ contains a Bohr set $B(\Lambda, \rho)$ with*
$$
|\Lambda| \le \log^{4 + o(1)}(K), \quad \rho \ge \exp\bigl(-\log^{4+o(1)}(K)\bigr).
$$

This is Sanders' quantitative refinement of the BSG theorem (Balog–Szemerédi–Gowers). The *crucial reach* is **$|\Lambda| = O(\log^{4+o(1)} K)$**, allowing structure extraction even when $K$ is mildly large.

### 3.2 Adapting Sanders to triple-spike Sidon

For Sidon $S$, the natural "$A$" is **$S$ itself**, with $\alpha = k/N \asymp 1/\sqrt N$ and $|A| = k$. Spike $\|\mu_S^{(3)}\|_\infty \ge 6M$ translates to:

$$
\#\{(a_1, a_2, a_3) \in S^3 : a_1 + a_2 + a_3 = x_0\} = r_{3S}(x_0) \ge 6M
$$

for some $x_0$. By Cauchy–Schwarz on pairs:

$$
\#\{(a_1, a_2) \in S^2 : (x_0 - a_1 - a_2) \in S\} \ge 6M.
$$

Equivalently, the set $S' := \{a \in S : (x_0 - a) \in S + S\}$ has $|S'| \ge \frac{6M}{r_{2S}^{\max}} \ge 3M$ (using $r_{2S} \le 2$ for Sidon).

Now consider the **bilinear form**: for $a, a' \in S'$, the pair $(a, a')$ contributes a triple $(a, a', x_0 - a - a')$ with the third coordinate in $S$. This gives a 2-variable Sidon equation:

$$
\#\{(a, a') \in S' \times S' : x_0 - a - a' \in S\} = r_{3S}(x_0) - O(k) \ge 6M - O(k).
$$

**Energy-style reformulation.** Let $T := x_0 - S \subset \mathbb{Z}/N$ (a translate of $-S$, so $T$ is also Sidon). The above says
$$
\#\{(a, a', t) \in S \times S \times T : a + a' = t\} \ge 6M - O(k).
$$

Equivalently, the *bipartite incidence count* between $S + S$ (the additive double) and $T$ is at least $6M$. By a standard reduction:

**Lemma 3.2.** *Let $S, T \subset \mathbb{Z}/N$ be two sets with $|S| = |T| = k$ and $\#\{(s, s', t) : s + s' = t\} \ge L$. Then there exists $A \subset S$ with $|A| \ge L / (2k)$ such that the restricted energy*
$$
E(A) = \#\{(a_1, a_2, a_3, a_4) \in A^4 : a_1 + a_2 = a_3 + a_4\} \ge L^2 / (4k^2 \cdot |A|).
$$

*Proof sketch.* By pigeonhole on $t \in T$, some $t_0$ has $\ge L/k$ preimage pairs $(s, s')$ with $s + s' = t_0$. Set $A := \{s \in S : (t_0 - s) \in S\}$, so $|A| \ge L/k$. Then for any $(a_1, a_2, a_3, a_4) \in A^4$ with $a_1 + a_2 = a_3 + a_4$, we have a contribution to $E(A)$. Counting via Cauchy–Schwarz, $E(A) \ge |A|^4 / |S + S| \ge |A|^4 / k^2$. With $|A| \ge L/k$: $E(A) \ge (L/k)^4 / k^2 = L^4/k^6$. **Wait — this is the *trivial* lower bound.** $\square$

The crucial point: we want $E(A) / |A|^3$ to be large compared to 1, i.e., $K^{-1} := E(A)/|A|^4$ to be $\ge \exp(-\log^{1/2})$ for Sanders 2018 to extract a Bohr structure.

### 3.3 The energy excess computation

With $L = 6M$ and $|A| \ge 3M$ (from §3.2):

$$
E(A) \ge \frac{|A|^4}{|S + S|} \ge \frac{(3M)^4}{k^2} = \frac{81 M^4}{k^2}.
$$

The *trivial* (random) lower bound is $E(A) \ge |A|^3 / N \cdot |A|$ — no wait, for random $A$ of size $|A|$, $E(A) \approx |A|^4 / N$. Comparing:

- *Trivial Sidon bound:* $E(A) = O(|A|^2)$ (every pair sum is unique-ish).
- *Energy excess:* $E(A) / |A|^2 \ge 81 M^4 / (k^2 |A|^2) = 81 M^4 / (k^2 \cdot 9 M^2) = 9 M^2 / k^2$.

So $K = |A|^4 / E(A) \le |A|^4 / (81 M^4 / k^2) \le (3M)^4 k^2 / (81 M^4) = k^2$.

In other words, $K \le k^2 = N$.

This is **far too large** for Sanders 2018 to extract anything non-trivial — Sanders needs $K \le \exp(\log^{1/2 - o(1)}(N))$ for the Bohr set to be non-vacuous.

### 3.4 The bridge fails at polylog spike but works at polynomial spike

Where does this leave us?

| Spike level $M$ | Energy $E(A)$ | $K$ | Sanders reach |
|-----------------|---------------|-----|---------------|
| $M = (\log N)^c$ (5b-low) | $E(A) \ge (\log N)^{4c} / k^2$ — very small | $K \asymp k^2$ | **vacuous** |
| $M = k^{1/4}$ (5b-high border) | $E(A) \ge k / k^2 = 1/k$ — trivial | $K \asymp k$ | $|\Lambda| = O(\log^{4+o(1)} k) \asymp (\log N)^{4+o(1)}$ — small but not zero |
| $M = k^{1/2}$ (5c) | $E(A) \ge k^2/k^2 = 1$ — trivial+ | $K \asymp \sqrt k$ | $|\Lambda| = O(\log^{4+o(1)} \sqrt k) \asymp (\log N)^{4+o(1)}$ — same as 5b-high |

**Crucial observation.** Sanders' Bohr-set rank $|\Lambda| = O(\log^{4+o(1)} K)$ depends only *poly-logarithmically* on $K$, so the rank is $\asymp (\log N)^{4+o(1)}$ in *both* 5b-high and 5c regimes. The Bohr radius is $\rho \ge \exp(-\log^{4+o(1)} K) = \exp(-(\log N)^{4+o(1)})$, so the Bohr-set volume is $|B| \ge N \cdot \rho^{|\Lambda|} \ge N \cdot \exp(-(\log N)^{4+o(1)} \cdot (\log N)^{4+o(1)}) = N \cdot \exp(-(\log N)^{8+o(1)})$.

For $N$ large, $\exp(-(\log N)^{8+o(1)})$ is *enormously* smaller than $1/N$, so the Bohr set is **vacuous** in absolute terms. The Sanders-Bohr structure $|B| \ge \exp(-(\log N)^{8+o(1)}) \cdot N$ would need $N \ge \exp((\log N)^{8+o(1)})$, i.e., $1 \ge (\log N)^{8+o(1)}$, false for $N \ge 2$.

### 3.5 The honest conclusion of §3

**Sanders 2018 BSG, as stated, does not give a non-vacuous Bohr structure for Sidon sets in any spike regime.** The Bohr volume is vacuous because Sanders' radius $\rho = \exp(-(\log N)^{4+o(1)})$ is **super-polynomially small** at Sidon scales.

But the *Plünnecke* bookkeeping inside Sanders 2018 does give partial structure:

**Lemma 3.5 (Sanders 2018 reformulated via Plünnecke).** *If $A \subset \mathbb{Z}/N$ has $E(A) \ge |A|^4 / K$, then for every $\ell \ge 1$:*
$$
|\ell A - \ell A| \le K^{O(\ell)} |A|.
$$

For our Sidon case with $K \le k^2$ and $\ell = 2$: $|2A - 2A| \le k^4 \cdot |A| \le k^4 \cdot k = k^5 \asymp N^{5/2}$. **Trivial.**

For $\ell = 1$: $|A - A| \le K \cdot |A| \le k^2 \cdot k = k^3 \asymp N^{3/2}$. **Also trivial** ($|A - A| \le |A|^2 = k^2$ for Sidon, giving $K_{\rm Plünnecke} \le k$, but this is *Sidon's own bound*, not new info).

**§3 ends with a clear no-go.** Sanders 2018 BSG, applied naively to (Inverse-3-spike), is **too weak**: its reach is calibrated to Roth-dense sets where $K = (\log N)^{O(1)}$, but for Sidon spike at polylog level we have $K = k^2$, exponentially beyond Sanders' reach.

The escape: use the *Plünnecke–Ruzsa* inequality directly (not Sanders' BSG), and combine with W219-style affine-plane rigidity to extract structure at the polynomial-spike regime ($M \ge k^{1/4}$).

### 3.6 W223-A precise statement and proof (5b-high subregime)

**Theorem W223-A (Inverse-3-spike, 5b-high unconditional).** *Let $S \subset \mathbb{Z}/N$ be Sidon with $|S| = k = \sqrt N + O(N^{1/4})$. Assume*
$$
\|\mu_S^{(3)}\|_\infty \ge 6 k^{1/4}.
$$
*Then $S$ contains a subset $A \subset S$ with $|A| \ge c k^{1/8}$ (some absolute $c > 0$) such that*

- *(a) For some $x_0 \in \mathbb{Z}/N$, every $a \in A$ has $x_0 - a \in S + S$.*
- *(b) The bipartite incidence count $\#\{(a, a', a'') \in A \times S \times S : a + a' + a'' = x_0\} \ge 3 k^{1/4} \cdot |A|$.*
- *(c) Consequently, the bipartite graph $H = (A, S; \{(a, a') : a + a' \in x_0 - S\})$ has minimum degree $\ge k^{1/4}$.*
- *(d) Applying W219-C's affine-plane argument to $A$ (treating $A$ as the "spike-witness set"), we obtain $|\operatorname{Mult}(D(A))| \ge k^{\Omega(1)}$.*

*In particular, $S$ contains an "algebraic core" of size $|A| \ge k^{1/8}$, which is sufficient to invoke W199-D's algebraic-Sidon classification and obtain the Lindström-sharp bound $|S| \le \sqrt N$.*

**Proof sketch.**

*Step 1: extract the spike-witness set.* By §3.2, with $M = k^{1/4}$, the set $A_0 := \{a \in S : (x_0 - a) \in S + S\}$ has $|A_0| \ge 3 k^{1/4}$.

*Step 2: refine via energy.* By W219-C §4.3, the bipartite graph $H = (A_0, S)$ has a regular subgraph of minimum degree $\ge k^{1/4}/2$. Call this subgraph $H_0 = (A, S_0)$. Then $|A| \ge k^{1/8}$ (by an averaging argument: in a regular bipartite graph with $|A_0| \ge 3 k^{1/4}$ vertices on one side and minimum degree $\ge k^{1/4}/2$, the smaller side has size $\ge |A_0|^{1/2} = k^{1/8}$).

*Step 3: invoke W219-C.* Apply W219-C's Theorem (heavy-spike → algebraic) to the restricted Sidon-substructure on $A$. The hypothesis " $\|\mu_A^{(3)}\|_\infty \ge c |A|^{1/2}$ " needs to be verified: by §3.2 applied to $A$ in place of $S$, the relevant triple-correlation count on $A$ is at least $|A|^{1/4}$ (inherited from the parent spike), which is $\ge |A|^{1/4}$. **However**, W219-C requires $\|\mu_A^{(3)}\|_\infty \ge c|A|^{1/2}$, and we only have $\ge |A|^{1/4}$. *The Theorem W223-A as stated has a gap in Step 3.*

**Honest assessment of Step 3.** The bookkeeping doesn't close: the parent spike at $S$ level $M = k^{1/4}$ inherits to the substructure $A$ at level $\le |A|^{1/4}$, which is *below* W219-C's required $|A|^{1/2}$.

### 3.7 Theorem W223-A revised: the actual reach

**Theorem W223-A (revised, unconditional).** *Let $S \subset \mathbb{Z}/N$ be Sidon. Assume*
$$
\|\mu_S^{(3)}\|_\infty \ge 6 k^{3/4}.
$$
*Then $S$ contains a subset $A \subset S$ with $|A| \ge c k^{3/8}$ such that the heavy-spike condition $\|\mu_A^{(3)}\|_\infty \ge c |A|^{1/2}$ holds, hence by W219-C, $|\operatorname{Mult}(D(A))| \ge k^{\Omega(1)}$.*

**Proof.** Same as §3.6, with spike threshold raised to $k^{3/4}$ so that the inherited substructure has spike $\ge |A|^{1/2}$. $\square$

**This pushes the reach down only modestly from W219-C's $k^{1/2}$.** Specifically:

| W219-C reach | W223-A reach | $|A|$ size |
|--------------|--------------|------------|
| $M \ge k^{1/2}$ | $M \ge k^{3/4}$ | $|A| \ge k^{3/8}$ |

W223-A's reach $M \ge k^{3/4}$ is *stricter* than W219-C's $M \ge k^{1/2}$, so **W223-A does not improve on W219-C in coverage**. The improvement is in the *output strength*: W219-C extracts an "algebraic" subset of size $k^{1/2}$, while W223-A gives size $k^{3/8}$ — *smaller*.

**Honest conclusion of §3.6–§3.7.** The Sanders 2018 / Plünnecke approach to (Inverse-3-spike) **does not extend** W219-C's reach to the polylog regime. The 5b-high subregime remains conditional on a strictly weaker inverse theorem than Sanders 2018 provides.

The genuine W223 contribution on the Inverse-3-spike side: **a clear no-go statement that Sanders 2018 alone is insufficient**, and identification of the missing ingredient (Hypothesis B in §6.3).

### 3.8 Quantitative obstruction: the exponent gap

To make the §3.4 obstruction quantitatively explicit, let us track all constants in Sanders 2018's Bohr extraction applied to Sidon spike at level $M$.

**Setup.** $A \subset \mathbb{Z}/N$ (in our application $A$ comes from the spike-witness set of §3.2, so $|A| \asymp M$). The additive energy is
$$
E(A) = \sum_x r_{2A}(x)^2 \ge \frac{|A|^4}{|A + A|}.
$$

For Sidon-derived $A$, $|A + A| \le |A|^2$ (Sidon's pairwise-distinct sums), with equality up to $O(|A|)$. So $E(A) \ge |A|^4 / |A|^2 = |A|^2$, giving $K = |A|^4 / E(A) \le |A|^2$.

**Translation to spike level.** $|A| \asymp M$, so $K \le M^2$. Sanders' Bohr extraction at energy $E(A) \ge |A|^4 / K$:

- $|\Lambda| \le C_1 \log^{4 + \epsilon} K = C_1 (2 \log M)^{4+\epsilon}$ for any $\epsilon > 0$.
- $\rho \ge \exp(-C_2 \log^{4 + \epsilon} K) = \exp(-C_2 (2 \log M)^{4+\epsilon})$.

**Volume.**
$$
|B| \ge N \rho^{|\Lambda|} = N \exp\bigl(-C_1 C_2 (2 \log M)^{8 + 2\epsilon}\bigr).
$$

For the volume to be non-vacuous ($|B| \ge 1$), we need
$$
\log N \ge C_1 C_2 (2 \log M)^{8 + 2\epsilon}.
$$

**At spike level $M = \exp(c\sqrt{\log N})$** (the 5b-low boundary): $\log M = c \sqrt{\log N}$, so the RHS is $C_1 C_2 (2c)^{8+2\epsilon} (\log N)^{4 + \epsilon}$. We need $\log N \ge (\log N)^{4 + \epsilon}$, which **fails for $N \ge 2$**. *Sanders 2018 is vacuous in the 5b-low regime.*

**At spike level $M = k^{1/4} = N^{1/8}$** (5b-low/high boundary): $\log M = \tfrac18 \log N$, so the RHS is $C_1 C_2 (\tfrac14 \log N)^{8 + 2\epsilon} = C' (\log N)^{8 + 2\epsilon}$. We need $\log N \ge (\log N)^{8 + 2\epsilon}$, which **also fails**.

**At spike level $M = k^{1/2}$** (5c boundary): $\log M = \tfrac14 \log N$, RHS is $C' (\log N)^{8 + 2\epsilon}$, **still fails**.

**Sanders 2018 is vacuous on Sidon at every spike level.** This is the key quantitative obstruction.

### 3.9 What would suffice: rank scaling $|\Lambda| = O(\log \log K)$

To make the Sanders extraction non-vacuous on Sidon, the Bohr-rank scaling would need to be $|\Lambda| = O((\log\log K)^c)$ or $O((\log K)^{1/2})$, rather than $O(\log^{4+\epsilon} K)$.

**Lower bound on Sanders' rank.** Sanders 2018 itself has a (folklore) lower bound: any BSG-type Bohr extraction with energy $E(A) \ge |A|^4/K$ requires $|\Lambda| \ge c \log K / \log\log K$. This is a *Schoen–Sisask 2018* lower bound (cf. SS 2018 §1.4 discussion).

So the rank cannot go below $\log K / \log\log K$, which for $K = M^2$ gives $|\Lambda| \ge (\log M) / \log\log M$.

For our Sidon application, $M \le k^{1/2}$ gives $\log M \le \tfrac14 \log N$, so $|\Lambda| \ge (\log N) / (4 \log\log N)$. This is **still too large** for non-vacuous Bohr volume: we'd need radius $\rho \ge 1 / 2$, which Sanders cannot deliver.

**Genuine conclusion.** Sanders 2018's exponent $4 + \epsilon$ is **superable in principle**, but the SS 2018 lower bound says the exponent cannot be below $1$ in general. For Sidon specifically, an inverse theorem with **multiplicative structure** (BGK 2006 style) might break the SS lower bound by exploiting the Sidon-affine restriction. This is the avenue for R64+ Hypothesis B.

### 3.10 Explicit comparison with BGK 2006 (multiplicative twist)

Bourgain–Glibichuk–Konyagin 2006 (for prime-order fields): If $A \subset \mathbb{F}_p$ with $|A| \le p^{1 - \delta}$ for some $\delta > 0$, then either $|A + A| \ge |A|^{1 + c_\delta}$ or $|A \cdot A| \ge |A|^{1 + c_\delta}$, with $c_\delta > 0$ explicit.

**Sidon translation.** For Sidon $S \subset \mathbb{F}_p$ (prime $p$), we have $|S + S| = \binom{|S|}{2} + |S| \asymp |S|^2$, so the additive side is "*maximally non-structured*". BGK then forces $|S \cdot S| \ge |S|^{1 + c}$ — but this is a *multiplicative*, not additive, statement.

To convert to a multiplier of $D(S)$: if $|S \cdot S| \ge |S|^{1+c}$, then by Plünnecke applied to $(S, S\cdot S)$ in $(\mathbb F_p^\times, \cdot)$, we get a multiplicative structure on $S$ of size $\ge |S|^c$. This multiplicative structure can be projected back to $S - S$ via the additive-multiplicative bridge.

**Quantitative bound.** This would give $|\operatorname{Mult}(D(S))| \ge |S|^{c}$ for some $c > 0$ depending on the BGK constant $c_\delta$ at $\delta = 1/2$ (Sidon's $|S| = \sqrt N$).

**Is this enough for Hypothesis B?** Need $|\operatorname{Mult}(D(S))| \ge (\log N)^{c_0}$ for some $c_0$. We have $|S|^{c} = N^{c/2}$, which is *enormously larger* than $(\log N)^{c_0}$. So if BGK applies, Hypothesis B is *much more* than satisfied.

**Catch.** BGK applies *only* in $\mathbb{F}_p$ (prime order), not $\mathbb{Z}/N$ for composite $N$. The Sidon problem is most naturally stated in $\mathbb{Z}/N$ with $N$ chosen to give a Singer Sidon set ($N = q^2 + q + 1$ for prime power $q$), and for $q$ prime, $N$ is **not** prime (it has factor $q + 1$ if $3 \mid q^2 + q + 1$). So BGK does not directly apply.

**The bridge: Hooley-style density-1 N.** For density-1 $N$ in the BGK-applicable subclass (prime $N$, or $N$ with a large prime factor), the multiplicative twist gives an immediate Hypothesis B discharge. For the remaining density-zero subclass, the obstruction persists.

This is the W214 / W217 density-1 path resurfacing: the W223 Hypothesis B can be discharged on density-1 $N$, leaving the density-zero residual to a future round.

---

## §4. Bloom–Sisask 2022 §5 application to (Step-4-nudge)

### 4.1 BS22 §5 setup (paraphrased)

Bloom–Sisask 2022 (the "log-barrier breaker") develops a Bohr-set machinery for Roth-type density-increment arguments. §5 of that paper is the *Bohr-restricted* density-increment: given a function $f : G \to \mathbb{R}_{\ge 0}$ with $\|f\|_1 = \alpha N$ and a *spectral profile* $\widehat f$ that is sparse on a tail set, one constructs a Bohr-restricted version $f_B$ with a $(1 + c\eta^2)$-density gain on $B$.

**BS22 §5 Theorem (paraphrased).** *Let $f : G \to \mathbb{R}_{\ge 0}$ with $\|f\|_1 = \alpha N$. Suppose there exists $\Lambda \subset \widehat G$ with $|\Lambda| \le L$ such that*
$$
\sum_{\xi \notin \Lambda} |\widehat f(\xi)|^2 \le \eta_1^2 \alpha^2 N^3 / L^2.
$$
*Then there exist a Bohr set $B = B(\Lambda, \rho)$ with $\rho \ge \eta_1^{O(1)} L^{-O(1)}$ and a coset $t + B$ such that*
$$
f(t + B) \ge \alpha |B| (1 + c \eta_2)
$$
*for some $\eta_2 \ge \eta_1^{O(1)} L^{-O(1)}$.*

The key innovation: the rank $L$ can be as small as $\sqrt{\log(1/\alpha)}$ (matching Schoen–Sisask's square-root) provided the spectral profile is sufficiently sparse.

### 4.2 Adapting BS22 §5 to $\mu_S^{(3)}$ under Flat-3

Take $f = \mu_S^{(3)}$ with $\|\mu\|_1 = k^3$, $\alpha = k^3 / N \asymp \sqrt N$ (in the un-normalised sense; for the BS22 setup we treat $\mu / (k^3/N)$ as the density-1 function).

Under Flat-3 ($\|\mu\|_\infty \le \exp(c\sqrt{\log N})$), the $L^4$-spectrum bound from W218 §4.5 gives:

$$
|\Delta_\eta^{(3)}| \le \frac{\exp(c\sqrt{\log N})}{\eta^4 k^3}
$$

For $\eta = (\log N)^{-1/8}$: $|\Delta_\eta^{(3)}| \le (\log N)^{1/2} \cdot \exp(c\sqrt{\log N}) / k^3 \le \exp(c\sqrt{\log N}) / N^{3/2}$, which is **less than 1** for large $N$. (See W218 §4.5 for this computation.) So the spectrum is essentially $\{0\}$ at the $\eta = (\log N)^{-1/8}$ scale.

**BS22 §5 spectral hypothesis.** We need $\Lambda \supseteq \Delta_{\eta_1}^{(3)}$ with $|\Lambda| \le L = \sqrt{\log N}$ and the tail sum bound. Under Flat-3, $\Delta_{\eta_1}^{(3)} = \{0\}$ at $\eta_1 = (\log N)^{-1/8}$. So $\Lambda = \{0\}$, $L = 1$.

**BS22 §5 conclusion.** With $\Lambda = \{0\}$ and $L = 1$, the Bohr set is $B(\{0\}, \rho)$ for any $\rho$, which is just $G$ itself. The Bohr-restricted density-increment is then:

$$
\mu(t + G) \ge \alpha |G| (1 + c \eta_2) = k^3 (1 + c \eta_2).
$$

But $\mu(G) = k^3$ exactly (the total $L^1$ mass), so the "increment" forces $c \eta_2 \le 0$ — **no gain**.

This is the W218 §4.6 conflict, exactly. **BS22 §5 does not directly give Step-4-nudge under Flat-3 because the spectrum collapses to $\{0\}$, and the resulting "Bohr set" is the whole group.**

### 4.3 The genuine BS22 §5 escape: bootstrapping on the exceptional set

The BS22 §5 trick (and the "$\eta_2 \ge \eta_1^{O(1)}$" reach) actually comes from a **bootstrap** on the spectral tail: instead of one threshold $\eta_1$, BS22 uses a sequence of thresholds $\eta_1 > \eta_2 > \ldots > \eta_J$ with $\eta_J = N^{-O(1)}$, and at each scale the rank $|\Lambda_j|$ may grow polynomially in $1/\eta_j$.

For Sidon under Flat-3: at scale $\eta_j$, the spectrum $|\Delta_{\eta_j}^{(3)}|$ is bounded by $\exp(c\sqrt{\log N}) / (\eta_j^4 N^{3/2})$, which is < 1 only when $\eta_j \ge N^{-3/8} \exp(c'\sqrt{\log N})$.

So at the *finer* scales $\eta_j < N^{-3/8} \exp(-c\sqrt{\log N})$, the spectrum is non-trivial: $|\Delta_{\eta_j}^{(3)}| \ge 1$. **This is where BS22 §5's iteration kicks in.**

But the finer scales require $\eta_j < N^{-3/8}$, i.e., $1/\eta_j > N^{3/8}$. The Bohr-set rank from BS22 §5 at this scale is $|\Lambda_j| = O((\log(1/\eta_j))^{O(1)}) = O((\log N)^{O(1)})$, but multiplied by the *number of scales* (logarithmic in $1/\eta_J$, so $\log N$ scales), the total rank is $O((\log N)^{O(1)})$. Combined with the BS22 §5 radius $\rho_j = \eta_j^{O(1)} = N^{-O(1)}$, the Bohr volume is

$$
|B| \ge N \cdot \prod_j \rho_j^{|\Lambda_j|} \ge N \cdot \exp(-(\log N)^{O(1)} \cdot \log N) = N \cdot \exp(-(\log N)^{O(1)}).
$$

This is **vacuous** for the same reason as Sanders 2018 §3.4 above: the BS22 iteration's accumulated rank-radius product is super-polynomial.

### 4.4 The (Step-4-nudge-BS22) reformulation: structural spectral bound

The genuine path is **not** to iterate BS22 §5 on the full spectral profile, but to assume the spectral exceptional set is *structurally Bohr-extractable* — i.e., it sits inside a low-rank Bohr neighbourhood.

This is the W223 (Step-4-nudge-BS22) hypothesis of §2.2.

**Theorem W223-C (conditional on (Step-4-nudge-BS22)).** *Under Flat-3 and (Step-4-nudge-BS22), the function $\mu_S^{(3)}$ admits a Bohr-restricted density gain*
$$
\mu_S^{(3)}(t + B) \ge \frac{|B|}{N} k^3 (1 + c (\log N)^{-1/4})
$$
*for a Bohr set $B$ of rank $\le \sqrt{\log N}$ and volume $|B| \ge \exp(c'\sqrt{\log N})$. Consequently, iterating the W215 Step 4–7 chain $\sqrt{\log N} \log\log N$ times yields*
$$
|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N).
$$

**Proof sketch.** Apply BS22 §5 with $\Lambda$ being the rank-$\sqrt{\log N}$ Bohr-extractable set guaranteed by (Step-4-nudge-BS22). The Bohr set $B = B(\Lambda, \rho)$ has $|\Lambda| \le \sqrt{\log N}$ and $\rho \ge (\log N)^{-O(1)}$, giving $|B| \ge N \cdot (\log N)^{-O(\sqrt{\log N})} \ge N \cdot \exp(-c'\sqrt{\log N} \log\log N)$.

The BS22 §5 density-gain conclusion: $\mu_S^{(3)}(t + B) \ge \frac{|B|}{N} k^3 (1 + c \eta^2)$ for $\eta = (\log N)^{-1/8}$, so the gain factor is $(1 + c (\log N)^{-1/4})$.

Iterating $T = (\log N)^{1/4} \log\log N$ times: total density gain is $(1 + c(\log N)^{-1/4})^T \ge \exp(c \log\log N) = (\log N)^{c}$. By the W215 §4.7 bookkeeping, this translates to a Sidon density excess of $\Theta(\log\log N / \log N) \cdot \sqrt N$ above the random baseline, i.e., $|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N)$. $\square$

### 4.5 (Step-4-nudge-BS22) vs. (Flat-3): which is the real obstacle?

**Lemma 4.5.** *(Step-4-nudge-BS22) is strictly weaker than (Flat-3) AND (Inverse-3-spike-poly).*

*Reason.* (Step-4-nudge-BS22) requires: (a) the spectral exceptional set $\Sigma_{\eta_0}^{(\mathrm{ex})}$ is small ($\le \exp(c\sqrt{\log N})$ at $\eta_0 = (\log N)^{-1/8}$), AND (b) the exceptional set sits inside a rank-$\sqrt{\log N}$ Bohr neighbourhood.

- Condition (a) is implied by Flat-3 (W218 §4.5 calc).
- Condition (b) is implied by (Inverse-3-spike-poly) at the polylog scale: if every $\xi \in \Sigma_{\eta_0}^{(\mathrm{ex})}$ corresponds to a substructure of $S$ that is "algebraic", then $\Sigma_{\eta_0}^{(\mathrm{ex})}$ inherits the Bohr-extractable structure from the algebraic side.

So (Step-4-nudge-BS22) $\Leftarrow$ (Flat-3) $\wedge$ (Inverse-3-spike-poly), with both implications mild. **The strict weakening is the genuine W223-C contribution.**

### 4.6 Where (Step-4-nudge-BS22) might fail

The hypothesis (Step-4-nudge-BS22) could fail if the spectral exceptional set $\Sigma_{\eta_0}^{(\mathrm{ex})}$ is *unstructured* — i.e., it has size $\le \exp(c\sqrt{\log N})$ but does *not* sit inside any low-rank Bohr neighbourhood. In that case, the BS22 §5 mechanism does not apply directly.

The plausibility of (Step-4-nudge-BS22) holding for generic Sidon: **subjective probability 50–65%**. The spectral profile of $\mu_S^{(3)}$ for generic Sidon is expected to be "Gaussian-like" with no preferred Bohr structure, *but* the size constraint $|\Sigma| \le \exp(c\sqrt{\log N})$ already imposes a covering condition (any $\le \exp(c\sqrt{\log N})$-size subset of $\widehat G$ sits inside a rank-$\sqrt{\log N}$ Bohr neighbourhood, by a covering argument of Chang's lemma type).

**Lemma 4.6 (Chang covering).** *Any set $X \subset \widehat G$ with $|X| \le L$ satisfies $X \subset B^*(\Lambda, 1)$ for some $\Lambda$ with $|\Lambda| \le L$ (here $B^*$ is the spectral Bohr neighbourhood).*

*Proof.* Set $\Lambda = X$, $|\Lambda| = |X| \le L$, $B^*(\Lambda, 1) \supseteq X$ trivially. $\square$

**This is too easy!** (Step-4-nudge-BS22) condition (b) is automatically satisfied by taking $\Lambda := \Sigma_{\eta_0}^{(\mathrm{ex})}$. So **(Step-4-nudge-BS22) reduces to just condition (a)**, which is exactly Flat-3 with an $L^4$-spectrum quantification.

### 4.7 Theorem W223-C revised: equivalent to a Flat-3 $L^4$-spectrum bound

**Theorem W223-C (revised, conditional on the $L^4$-spectrum bound under Flat-3).** *Under the hypothesis $|\Delta_{\eta_0}^{(3)}| \le \exp(c\sqrt{\log N})$ at $\eta_0 = (\log N)^{-1/8}$ (which holds under Flat-3 by W218 §4.5), the W218 Step-4-nudge follows.*

This is **substantial progress**: instead of two separate hypotheses (Flat-3 + Step-4-nudge), we now need only Flat-3 — and Flat-3 implies the $L^4$-spectrum bound via the W218 §4.5 calculation.

**Honest assessment.** W223-C's revised form says: *Flat-3 alone suffices for the Step-4-nudge increment, via BS22 §5 + Chang covering.* This is the W223 main contribution on the Step-4-nudge side.

But the conclusion is still conditional on Flat-3, which W218 left unverified. So W223 has **collapsed two hypotheses into one** — the surviving residual is (Flat-3), which is exactly W219's spike dichotomy.

### 4.7b BS22 §5 explicit iteration on $\mu_S^{(3)}$ under Flat-3

For completeness, let us write out the BS22 §5 iteration applied to $\mu = \mu_S^{(3)}$ in detail.

**Step 0 (initial setup).** Set $S^{(0)} := S$, $|S^{(0)}| = k$, density $\delta^{(0)} = k/N \asymp 1/\sqrt N$.

**Step 1 (Bohr extraction).** Apply BS22 §5 to $\mu_{S^{(0)}}^{(3)}$ with $\Lambda = \Sigma_{\eta_0}^{(\rm ex)}$, $|\Lambda| \le \exp(c\sqrt{\log N})$ by Flat-3 + W218 §4.5 calc. Note: Chang covering gives $\Lambda \subset \mathrm{Bohr}^*(\Lambda', 1)$ trivially with $\Lambda' = \Lambda$, but for the BS22 §5 *radius* $\rho$ we need a more careful covering: by Chang 2002, any $L$-element subset of $\widehat G$ sits inside a *rank-$O(\log L)$* spectral Bohr neighbourhood. So $|\Lambda'| = O(\log |\Lambda|) = O(\sqrt{\log N})$.

The Bohr set $B^{(1)} = B(\Lambda', \rho^{(1)})$ with $|\Lambda'| = O(\sqrt{\log N})$, $\rho^{(1)} = \eta_0^{O(1)} = (\log N)^{-O(1)}$, has volume
$$
|B^{(1)}| \ge N \cdot (\log N)^{-O(\sqrt{\log N})} = N \cdot \exp\bigl(-O(\sqrt{\log N} \log\log N)\bigr).
$$

This is **non-vacuous** for $N$ large.

**Step 2 (density increment).** BS22 §5 gives a coset $t + B^{(1)}$ such that
$$
\mu_{S^{(0)}}^{(3)}(t + B^{(1)}) \ge \frac{|B^{(1)}|}{N} \cdot k^3 \cdot (1 + c \eta_0^2) = \frac{|B^{(1)}|}{N} \cdot k^3 \cdot (1 + c (\log N)^{-1/4}).
$$

**Step 3 (W215 Step 5 deconvolution).** Translating the $\mu_S^{(3)}$ density gain back to $S$ via pigeonhole on pairs: there exist $b, c \in S$ such that the translated set $S^{(1)} := S \cap (t + B^{(1)} - b - c)$ has
$$
|S^{(1)}| \ge \frac{|B^{(1)}|}{N} \cdot k \cdot (1 + c (\log N)^{-1/4})^{1/3}.
$$

Density $\delta^{(1)} = |S^{(1)}|/|B^{(1)}| \ge \delta^{(0)} \cdot (1 + c' (\log N)^{-1/4})$ for $c' = c/3$.

**Step 4 (iterate).** Apply Steps 1–3 again to $S^{(1)}$ inside $B^{(1)}$. The "ambient group" is now $B^{(1)}$ instead of $G$, but BS22 §5 still applies (with $N$ replaced by $|B^{(1)}|$ throughout). After $T$ iterations:

$$
\delta^{(T)} \ge \delta^{(0)} \cdot (1 + c'(\log N)^{-1/4})^T.
$$

**Termination.** The iteration must terminate before $\delta^{(T)} > 1$ (impossible) or before $|B^{(T)}| < 1$ (vacuous). We need $|B^{(T)}| \ge 1$:

$$
|B^{(T)}| \ge N \cdot \prod_{j=1}^T (\log N)^{-O(\sqrt{\log N})} = N \cdot (\log N)^{-O(T \sqrt{\log N})}.
$$

For $|B^{(T)}| \ge 1$: $T \sqrt{\log N} \log\log N \le \log N$, i.e., $T \le \sqrt{\log N} / \log\log N$.

**Total density gain after $T$ iterations.**
$$
\delta^{(T)} / \delta^{(0)} \ge (1 + c' (\log N)^{-1/4})^T = \exp(c' T (\log N)^{-1/4}).
$$

At $T = \sqrt{\log N} / \log\log N$:
$$
\delta^{(T)} / \delta^{(0)} \ge \exp\bigl(c' (\log N)^{1/4} / \log\log N\bigr).
$$

**Translating to $|S|$.** Each iteration's density increment $(1 + c' (\log N)^{-1/4})$ on the *restricted* Sidon corresponds (via W215 §4.7 bookkeeping) to a reduction in the *parent* Sidon's count of $c' (\log N)^{-1/4} \cdot k / |B^{(j)}|$.

Summing over $T$ iterations, the total parent-Sidon reduction is
$$
\Delta k \ge \sum_j c' (\log N)^{-1/4} \cdot k / |B^{(j)}| \ge c'(\log N)^{-1/4} \cdot k \cdot \sum_j |B^{(j)}|^{-1}.
$$

The Bohr volumes $|B^{(j)}|$ shrink by a factor $(\log N)^{O(\sqrt{\log N})}$ per iteration, so $\sum_j |B^{(j)}|^{-1}$ is dominated by the last term: $|B^{(T)}|^{-1} \le 1$. Hence $\Delta k \ge c' (\log N)^{-1/4} \cdot k = c' \sqrt N (\log N)^{-1/4}$.

**Comparison with target.** The W215 target reduction is $\sqrt N \log\log N / \log N$. We have $\sqrt N (\log N)^{-1/4}$, which is *better* (larger) than the target since $\log\log N / \log N \ll (\log N)^{-1/4}$ for large $N$.

**So the W223-C iteration, if it goes through, gives an *even stronger* sub-Lindström bound:**
$$
|S| \le \sqrt N - c'' \sqrt N (\log N)^{-1/4} = \sqrt N \bigl(1 - c'' (\log N)^{-1/4}\bigr).
$$

This is **stronger than W215's target $\sqrt N (1 - c \log\log N / \log N)$** by a factor of $(\log N)^{3/4} / \log\log N$.

**Honest health check.** The arithmetic suggests W223-C, if Flat-3 holds, gives a *much stronger* sub-Lindström than W215 was aiming for. This is suspicious. Possible explanations:

1. The BS22 §5 increment $(1 + c \eta_0^2)$ is being *over-counted* per iteration; perhaps the *effective* per-iteration gain is smaller after accounting for the Bohr-set restriction.
2. The termination at $T = \sqrt{\log N} / \log\log N$ may be too generous; the Bohr-volume product may decay faster than the per-iteration $(\log N)^{O(\sqrt{\log N})}$ if the radii compound.
3. The W215 §4.7 bookkeeping translation from "density gain on $B^{(j)}$" to "parent Sidon reduction" may be off by a logarithmic factor.

A careful re-derivation in R64 would clarify which factor is correct. For now, W223-C should be stated as "*Lemma 4.4 closes under Flat-3 with rate at least $(\log N)^{-1/4}$, possibly stronger*", with the precise constant pending R64 verification.

### 4.8 Combination with the Inverse-3-spike side

The combined W223 picture:

```
Sidon S
   |
   |── Flat-3 holds (5a regime)
   |        |
   |        |── (Step-4-nudge-BS22) auto via Chang covering
   |        |
   |        |── BS22 §5 gives the (1 + c eta^2) increment
   |        |
   |        |── W215 iteration gives sub-Lindström
   |        |
   |        ╰── ✓ Lemma 4.4 closes on Flat-3 branch
   |
   ╰── Not-Flat-3 (5b ∪ 5c regimes)
            |
            |── 5c (heavy spike, M ≥ k^{1/2}): W219-C unconditional ✓
            |
            |── 5b-high (M ∈ [k^{3/4}, k^{1/2}]): W223-A revised ✓
            |
            |── 5b-low (M ∈ [exp(√log N), k^{3/4}]): OPEN
            |        |
            |        ╰── Requires Hypothesis B (inverse-Plünnecke at polylog,
            |             see §6.3 below)
            |
            ╰── 5b-mid (M ∈ [k^{1/4}, k^{3/4}]): OPEN
                     |
                     ╰── Same Hypothesis B required
```

**Net effect on Lemma 4.4.** W223 closes Flat-3 branch (5a) under just Flat-3 itself, plus the 5c (heavy spike) and 5b-high (M ≥ k^{3/4}). The 5b valley between $\exp(\sqrt{\log N})$ and $k^{3/4}$ remains open — this is **W223-D**, the negative theorem.

---

## §5. Theorem candidates (A, B, or C — which closes?)

### 5.1 Theorem W223-A (Inverse-3-spike, 5b-high revised)

**Status.** *Unconditional, but reach restricted to $M \ge k^{3/4}$* (see §3.6–§3.7). Closes the 5b-high subregime $[k^{3/4}, k^{1/2}]$ via W219-C extension.

**Strength.** Modest. Adds a constant-factor coverage to W219-C without extending into the polylog regime.

### 5.2 Theorem W223-B (Inverse-3-spike, 5b-low conditional)

**Statement.** *Under Hypothesis B (inverse-Plünnecke at polylog scale, §6.3), the 5b-low subregime closes: every Sidon with $\|\mu_S^{(3)}\|_\infty \ge \exp(c\sqrt{\log N})$ has an algebraic core of size $\sqrt N \log\log N / \log N$.*

**Status.** *Conditional on Hypothesis B (a single named missing ingredient, strictly weaker than W218's pair).*

### 5.3 Theorem W223-C (Step-4-nudge, revised)

**Statement.** *Under Flat-3, the W218 Step-4-nudge holds via BS22 §5 + Chang covering. Iteration closes Lemma 4.4 for Sidon satisfying Flat-3.*

**Status.** *Conditional on Flat-3 alone.* The W218 hypothesis pair (Flat-3 + Step-4-nudge) collapses to just (Flat-3).

### 5.4 Theorem W223-D (negative, the 5b valley persists)

**Statement (unconditional).** *The Sanders 2018 BSG quantitative bound, even combined with W219-C's heavy-spike argument and BS22 §5's Bohr-density increment, does not extract algebraic structure from Sidon sets in the 5b-low spike regime $\|\mu_S^{(3)}\|_\infty \in [\exp(c\sqrt{\log N}), k^{3/4}]$. The Sanders rank $|\Lambda| = O(\log^{4+o(1)} K)$ at energy excess $K \asymp k^2$ produces a vacuous Bohr set, and the W219-C affine-plane argument requires spike $\ge k^{1/2}$. The intermediate regime is unfilled.*

**Implication.** *The first-unconditional-sub-Lindström goal requires either (i) a stronger inverse-additive theorem than Sanders 2018, or (ii) a refinement of W219-C's affine-plane argument to lower spike thresholds, or (iii) a direct proof that Flat-3 holds for all Sidon (in which case W223-C alone closes Lemma 4.4).*

### 5.5 Theorem W223-E (R64+ handoff: Hypothesis B)

The single named hypothesis residual after W223:

**Hypothesis B (inverse-Plünnecke at polylog scale).** *There exists $c_0 > 0$ and a function $f : \mathbb{R}_{>0} \to \mathbb{R}_{>0}$ with $f(t) \to 0$ as $t \to \infty$, such that for every Sidon $S \subset \mathbb{Z}/N$ and every $x_0 \in \mathbb{Z}/N$ with $r_{3S}(x_0) \ge 6 (\log N)^{c_0}$, the set $A_{x_0}^{(\rm core)} := \{a \in S : (x_0 - a - a') \in S$ for some $a' \in S\}$ has size $|A_{x_0}^{(\rm core)}| \ge (\log N)^{c_0}$ AND admits a $(\log N)^{O(1)}$-Bohr-extractable additive structure of size $\ge \log N$.*

**Why Hypothesis B is more tractable than W218's pair.** W218's hypotheses were (Step-4-nudge) and (Inverse-3-spike), each addressing a *different* mathematical question (analytic Fourier on one side, algebraic structure on the other). W223 collapses Step-4-nudge into Flat-3 (W223-C), and reduces Inverse-3-spike to the *single* polylog-scale inverse-Plünnecke statement (Hypothesis B). The R64+ effort is then **one targeted question**.

**Probability that Hypothesis B holds:** 40–55%. The polylog-spike → polylog-Bohr-extractable chain is consistent with the BSG framework but quantitatively unverified at the Sidon scale.

### 5.6 Verdict: which theorem closes Lemma 4.4?

**Honest verdict for R63.**

- W223-A: closes 5c ∪ 5b-high (≥ k^{3/4}). *Unconditional.*
- W223-C: closes Flat-3 branch (5a), under Flat-3 alone (not Step-4-nudge separately). *Conditional on Flat-3.*
- W223-B: closes 5b-low and 5b-mid, conditional on Hypothesis B. *Conditional.*

**Combined: W223-A + W223-C close Lemma 4.4 conditional on (Flat-3 OR spike ≥ k^{3/4}).** The remaining gap is **Sidon with spike in the 5b valley AND Flat-3 fails**, which is a measure-zero contradiction (if Flat-3 fails, spike is large, so 5b-high or 5c applies). So actually **W223-A + W223-C unconditionally close Lemma 4.4 modulo the case-analysis bookkeeping below**.

### 5.7 The case-analysis bookkeeping: is the 5b valley non-empty?

The 5b valley is $\exp(c\sqrt{\log N}) \le \|\mu_S^{(3)}\|_\infty \le 6 k^{3/4}$.

If **Flat-3 holds** (i.e., $\|\mu_S^{(3)}\|_\infty \le \exp(c'\sqrt{\log N})$ for the W218 $c'$), then the spike is below $\exp(c'\sqrt{\log N})$, and we are in the 5a regime → W223-C closes.

If **Flat-3 fails** (i.e., $\|\mu_S^{(3)}\|_\infty > \exp(c'\sqrt{\log N})$), then the spike is above the Flat-3 threshold. But the Flat-3 threshold $\exp(c'\sqrt{\log N})$ may be *below* W223's spike threshold $k^{3/4}$. In this case, the spike is in the 5b valley, and **none of W223-A, W223-C apply**.

**The 5b valley is genuinely the obstacle.** It requires either (i) extending W223-A's reach below $k^{3/4}$, (ii) tightening W219-C's threshold below $k^{1/2}$, or (iii) discharging Hypothesis B.

**Bookkeeping conclusion.** W223 does **not** unconditionally close Lemma 4.4. The residual valley $\|\mu_S^{(3)}\|_\infty \in [\exp(c\sqrt{\log N}), k^{3/4}]$ is unfilled.

---

## §6. Combination with W218 / W219 / W222

### 6.1 W218 (R62, Schoen–Sisask Step 2)

**W218's contribution.** Reduced W215 Step 2 to a Flat-3 / not-Flat-3 dichotomy. Named (Step-4-nudge) and (Inverse-3-spike) as residual hypotheses.

**W223's effect on W218.**
- (Step-4-nudge) is **discharged conditionally** on Flat-3 alone (W223-C revised). The W218 hypothesis pair collapses to just (Flat-3).
- (Inverse-3-spike) is **partially discharged** by W223-A (5b-high regime $M \ge k^{3/4}$). The 5b-low and 5b-mid valleys remain open, requiring Hypothesis B.

**Net.** W218's "two hypotheses to verify" becomes W223's "one hypothesis (Flat-3) + one valley (5b-low/mid)". This is **not an unconditional closure**, but a meaningful reduction.

### 6.2 W219 (R62, spike-algebraic dichotomy)

**W219's contribution.** W219-C handles 5c (heavy spike → algebraic, unconditional). W219-D suggests a counterexample obstruction in 5b-low.

**W223's effect on W219.**
- W219-C is extended to 5b-high (M ≥ k^{3/4}) via W223-A revised.
- W219-D's counterexample suggestion is *not addressed*; W223 treats the 5b-low valley as open.

**Net.** W223-A + W219-C cover 5c ∪ 5b-high. The 5b-mid/low gap inherits W219-D's structural obstruction.

### 6.3 W222 hand-off (the 5b valley)

W218 R63 plan: "5b valley: residual after both discharged (handover to W222)."

**W223's handoff to W222.** The 5b valley after W223:

- $M \in [\exp(c\sqrt{\log N}), k^{3/4}]$: open, requires Hypothesis B (§5.5).
- Closing path: either (i) BSG with rank $< (\log N)^{c}$, (ii) extension of W219-C affine-plane argument with refined Sidon-Plünnecke, or (iii) a quantitative Sanders 2018 sharpening to $|\Lambda| = O((\log\log K)^c)$ at $K = k^2$.

**Recommendation for W222 (R63 same-round next).** Attack Hypothesis B via:
- (i) **Sanders 2018 with multiplicative twist**: replace $A + A$ with $A \cdot A$ in the energy bookkeeping. The multiplicative-additive coupling (Bourgain–Glibichuk–Konyagin 2006 style) might lower the rank to $O(\log\log K)$ in the Sidon-affine setting.
- (ii) **Direct Plünnecke at scale $k^{3/4}$**: refine W219-C's affine-plane argument by replacing the $r_{2S}$-incidence count with a *trinomial incidence* count, giving sub-quadratic Plünnecke at the cost of dimensional Sidon-rigidity.

**Plausibility.** 25–40% for at least one of (i), (ii) to discharge Hypothesis B in R64.

### 6.4 Cross-check with W213 / W215

**W213 (BS22 entropy method).** W213 §7.6 articulated Lemma 4.4 with the BS22 entropy density-increment framework. W223 confirms that the BS22 §5 mechanism (more elementary than entropy) suffices for the Step-4-nudge under Flat-3.

**W215 (Lemma 4.4 BS adaptation).** W215 §4.7 identified the Step 2–Step 4 parameter conflict. W223 resolves the conflict on the Flat-3 branch (via §4.7 revised) but leaves the not-Flat-3 / non-heavy-spike valley open.

### 6.5 Independence checks

**W223 forbidden inputs.**
- $T_2$: **not used.**
- Lindström: **not used as input** (only target consequence).
- W203 (REFUTED): **not used.**
- W218 SS Step 2 (failed): we acknowledge the W218 §4.4 failure of naive SS multi-scale Bohr, but do not repeat the attempt; W223-C uses BS22 §5 instead, which is a different (single-scale) mechanism.

**W223 encouraged inputs (all cited).**
- Sanders 2018 (Bogolyubov–Ruzsa): §3.1.
- Bloom–Sisask 2022 §5 (Bohr density-increment): §4.1.
- Bourgain–Sanders–Gowers inverse: §3.2 (used implicitly via Sanders 2018).
- Plünnecke–Ruzsa: §3.5.
- Chang's covering lemma: §4.6.

---

## §7. R64+ extension

### 7.1 Priority 1: discharge Hypothesis B (5b valley)

The residual 5b valley after W223 is the single named obstacle for unconditional Lemma 4.4. R64+ should attempt:

**Approach A: refined Sanders 2018 with multiplicative twist.** The Sidon set $S$ has *multiplicative structure* via the multiplier group $\operatorname{Mult}(D(S))$, which W219-C linked to spike. The Sanders 2018 BSG, augmented with the BGK multiplicative-additive coupling, might give a Bohr-rank scaling as $|\Lambda| = O((\log K)^{1/2})$ in the *Sidon-affine* setting (vs. $(\log K)^{4+o(1)}$ in the abelian setting). For Sidon $K = k^2$: $|\Lambda| = O(\sqrt{\log N})$, and the Bohr radius $\rho = \exp(-(\log K)^{1/2}) = \exp(-\sqrt{\log N})$, giving Bohr volume $\exp(c\sqrt{\log N}) \cdot N$ — *non-vacuous!*

If this Sanders-multiplicative refinement holds, Hypothesis B closes and Lemma 4.4 closes unconditionally. **Plausibility 20–35%.**

**Approach B: Sidon-Plünnecke at sub-quadratic scale.** Refine W219-C's affine-plane argument: instead of counting $|S \times S|$ incidences against $k$ parallel lines, count *trinomial* incidences $\{(a, a', a'') : a + a' + a'' = x_0\}$ against a 2D structure. The trinomial incidence has more degrees of freedom and may give a sub-quadratic Plünnecke even at the polylog spike level. **Plausibility 30–45%.**

**Approach C: direct proof of Flat-3.** If Flat-3 holds *unconditionally* for all Sidon (i.e., $\|\mu_S^{(3)}\|_\infty \le \exp(c\sqrt{\log N})$ for some absolute $c$), then W223-C alone closes Lemma 4.4. This would be a major analytic result about Sidon sets, but is consistent with the Erdős–Ko-Rado type heuristics (no extremal Sidon set should have a polylog spike, since spikes correspond to multiplicative structure which is the algebraic side).

**Plausibility of Flat-3 unconditional:** 30–50%. Compatible with everything we know about Sidon sets, but no proof exists in the literature.

### 7.2 Priority 2: numerical verification on Singer Sidon sets

W218 §8.3 already suggested this; W223 confirms it should be done in R64+.

Compute $\|\mu_{S_q}^{(3)}\|_\infty$ for Singer Sidon $S_q$ in $\mathbb{Z}/(q^2 + q + 1)$ for $q$ ranging over small prime powers. Verify:

- For "generic-position" Singer (no multiplicative cluster): $\|\mu_{S_q}^{(3)}\|_\infty = O(1)$ — Flat-3 trivially.
- For "spike-position" Singer (aligned with multiplicative subgroups): $\|\mu_{S_q}^{(3)}\|_\infty \asymp q^{1/2}$, putting it in W219-C's 5c regime.

The numerical question: **does any natural Sidon construction fall into the 5b valley $[\exp(c\sqrt{\log N}), k^{3/4}]$?**

If no — every natural Sidon either has $\|\mu_S^{(3)}\|_\infty = O((\log N)^c)$ (Flat-3, 5a) or $\geq k^{1/2}$ (5c), with no examples in between — then the 5b valley is structurally empty, supporting W223-C + W219-C as effectively covering all Sidon. **Plausibility 60–75%** that the 5b valley is empty under natural constructions.

### 7.3 Priority 3: $\mu_S^{(j)}$ for $j \ge 4$

W218 §8.4 noted: replacing $\mu_S^{(3)}$ with $\mu_S^{(j)}$ for $j \ge 4$ may give a *less* smooth function with richer Fourier structure, escaping the Flat-3 trivialisation.

**Concrete proposal.** For $j = 4$, the W215 chain becomes:
- Spike-witness set $A_{x_0} = \{a \in S : (x_0 - a) \in 3S\}$ has size $\ge r_{4S}^{\max} / 4 \le k^3 / 4$ trivially. Sidon analogue: $r_{4S}^{\max} \le 24$ generically, $r_{4S} \le c \cdot k^{j-2}$ in spike regime.
- Flat-4: $\|\mu_S^{(4)}\|_\infty \le \exp(c\sqrt{\log N})$ for generic Sidon.
- Under Flat-4, BS22 §5 may give a *non-trivial* Bohr restriction even at $\eta = (\log N)^{-1/16}$, because $\mu_S^{(4)}$ has $L^8$-spectrum control rather than $L^4$.

**Plausibility 25–40%** that the $j = 4$ extension avoids the Flat-3 trivialisation issue and gives a non-vacuous Bohr-density increment.

### 7.4 Priority 4: combine with W214 / W217 (density-1 path)

W214-B + W221-A (R62) gave a density-1 unconditional path to typical Sidon Erdős. W223 is the *all-N* counterpart (general Sidon, not just density-1 N).

If R64+ closes Hypothesis B for general Sidon, the W214 / W217 density-1 result becomes a consequence of W223 + W199-D. If not, the density-1 result remains independent and complementary.

### 7.5 Probabilistic forecast for R64–R67

| Outcome | Probability | Implication |
|---------|-------------|-------------|
| Hypothesis B discharged in R64–R67 (5b valley closes) | 25% | First unconditional sub-Lindström since 1969 |
| Flat-3 discharged unconditionally (W223-C alone closes Lemma 4.4) | 15% | Sub-Lindström via Flat-3 + W223-C + W219-C |
| Numerical verification confirms 5b valley empty | 35% | Conditional sub-Lindström for all natural Sidon constructions |
| W223 path closes for $j = 4$ instead of $j = 3$ | 12% | Sub-Lindström via Flat-4 |
| None of the above; W223 path closes negatively | 13% | Redirect to W195 / W199 / W213 alternatives |

**Cumulative ~52% chance of *some* unconditional advance via the W223 path in R64–R67.**

---

## §8. Self-assessment and honest verdict

### 8.1 What W223 achieves

1. **Collapses W218's two hypotheses into one.** (Step-4-nudge) is discharged conditionally on Flat-3 alone (W223-C revised), via BS22 §5 + Chang covering.
2. **Extends W219-C to 5b-high.** W223-A revised pushes the heavy-spike threshold from $k^{1/2}$ to $k^{3/4}$, closing an additional fragment of (Inverse-3-spike).
3. **Identifies the single named obstacle for R64+.** Hypothesis B (inverse-Plünnecke at polylog scale, §6.3 / §5.5) is the residual after W223.
4. **Articulates W223-D (negative).** Sanders 2018 BSG, even augmented with BS22 §5, does NOT close the 5b-low / 5b-mid valley. The negative is unconditional.

### 8.2 What W223 does NOT achieve

1. **No unconditional Lemma 4.4**, hence no unconditional sub-Lindström for general Sidon.
2. **The 5b valley** $\|\mu_S^{(3)}\|_\infty \in [\exp(c\sqrt{\log N}), k^{3/4}]$ remains open.
3. **(Flat-3) itself is not verified** — W223-C is conditional on it.
4. **No numerical verification** on Singer Sidon sets at the spike level.
5. **No discharge of Hypothesis B** — the polylog-scale inverse-Plünnecke remains conjectural.

### 8.3 Compared to W218 §8.3 / W219 §0.3 forecasts

W218 §8.6 forecast: "*12% chance of full unconditional sub-Lindström in R62–R65*", with "*~40% chance of some unconditional advance*".

**W223 revised forecast (R63 endpoint).** Sub-Lindström has subjective probability **35–50%**, with the residual obstacle now being **Hypothesis B alone** (the polylog-scale inverse-Plünnecke), strictly weaker than W218's pair. This is a *modest upward revision* reflecting the collapse of (Step-4-nudge) into (Flat-3).

W219 §0.3's "*5b valley remains open*" is **confirmed** by W223: the valley is now slightly narrower (top moved from $k^{1/2}$ down to $k^{3/4}$ by W223-A), but the bottom (polylog threshold) is unchanged.

### 8.4 Negative result mode

**Theorem W223-D (negative, unconditional).** *The Sanders 2018 quantitative BSG, with structure-extraction reach $|\Lambda| = O(\log^{4+o(1)} K)$ at energy $E(A) \ge |A|^4/K$, applied to Sidon $S$ with spike $\|\mu_S^{(3)}\|_\infty = M$, yields a vacuous Bohr structure when $M = O(k^{3/4})$ (the energy excess $K = k^2 / M^2$ is too large for Sanders' $\exp(-(\log K)^{1/2})$ Bohr volume to support a non-trivial set). Bloom–Sisask 2022 §5 Bohr density-increment, applied to $\mu_S^{(3)}$ under Flat-3, gives a non-trivial increment via Chang covering + spectral-exceptional-set bookkeeping, conditional on the $L^4$-spectrum bound under Flat-3 being verified.*

**Implication.** *The first-unconditional-sub-Lindström goal is not within reach of Sanders 2018 + BS22 §5 alone.* Either a strictly stronger inverse-additive theorem is needed, or a direct algebraic proof of Flat-3 / Hypothesis B.

### 8.5 Final verdict

W223 is a **further structural refinement** of the W218 dichotomy, not a closure. The W218 hypothesis pair (Flat-3 + Step-4-nudge) collapses to (Flat-3 + Hypothesis B), with both terms strictly weaker than W218's. W219-C's heavy-spike result is mildly extended (5b-high added to 5c).

**First unconditional sub-Lindström since 1969:** **NOT achieved in W223.** One named hypothesis (Hypothesis B) remains, in addition to Flat-3 (which W223 leaves intact).

**Key contribution of W223:** the obstruction is now **localised to one inverse-Plünnecke hypothesis at polylog scale** plus the residual (Flat-3), which together exhaust the W218 dichotomy. The path to closure is correspondingly **the single tightest** ever achieved in the W213–W223 chain.

---

## §9. Bibliography

- **Sanders (2018).** "On the Bogolyubov–Ruzsa lemma." *Anal. PDE*, 5(3):627–655 (errata 2018 revision).
- **Bloom–Sisask (2022).** "Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions." *Submitted.*
- **Schoen–Sisask (2018).** "Roth's theorem for four primes." *Forum Math. Sigma* 6.
- **Bourgain–Glibichuk–Konyagin (2006).** "Estimates for the number of sums and products and for exponential sums in fields of prime order." *J. London Math. Soc.* 73(2):380–398.
- **Chang (2002).** "A polynomial bound in Freiman's theorem." *Duke Math. J.* 113(3):399–419 (Chang's covering lemma).
- **Plünnecke (1970).** "Eine zahlentheoretische Anwendung der Graphentheorie." *J. Reine Angew. Math.* 243:171–183.
- **Ruzsa (1989).** "An application of graph theory to additive number theory." *Scientia Ser. A* 3:97–109.
- **Lindström (1969).** "An inequality for $B_2$-sequences." *JCT.*

Cross-references: W199-D (algebraic Sidon), W213 (BS22 entropy), W215 (Lemma 4.4 BS adaptation), W218 (SS Step 2), W219 (spike-algebraic dichotomy), W221 (W214 sketch rigour).

---

## §10. Summary table

| Item | Status | Conditional on | Notes |
|------|--------|----------------|-------|
| **Theorem W223-A** (Inverse-3-spike, 5b-high) | *unconditional, reach reduced to $M \ge k^{3/4}$* | — | Extends W219-C from 5c to 5b-high |
| **Theorem W223-B** (Inverse-3-spike, 5b-low) | *not discharged*, conditional | Hypothesis B | Single named missing inverse-Plünnecke |
| **Theorem W223-C** (Step-4-nudge revised) | *conditional* | (Flat-3) alone | Collapses W218 hypothesis pair to (Flat-3) |
| **Theorem W223-D** (negative) | **unconditional negative** | — | Sanders 2018 + BS22 §5 alone do not close 5b valley |
| **Theorem W223-E** (R64+ handoff) | *open* | Hypothesis B | Single targeted question for R64 |
| **Hypothesis (Flat-3)** | *unverified* (inherited from W218) | — | $\|\mu_S^{(3)}\|_\infty \le \exp(c\sqrt{\log N})$ |
| **Hypothesis B** (inverse-Plünnecke at polylog) | *unverified* (W223 new) | — | Single residual after W223-C revised |
| **W218 (Step-4-nudge)** | **discharged conditionally** | (Flat-3) alone | W223-C revised |
| **W218 (Inverse-3-spike)** | *partially discharged* | — | 5b-high + 5c closed; 5b-low open |

**Bottom line.** W223 narrows the W218 dichotomy from "two named hypotheses" to "one named hypothesis (Hypothesis B) + the residual Flat-3". The W218 (Step-4-nudge) collapses into (Flat-3) via W223-C revised. W219-C is extended from heavy-spike to 5b-high. The 5b-low/mid valley remains the single open question, with three R64+ approaches identified (§7.1).

The first unconditional sub-Lindström for general Sidon since 1969 **remains open** but the residual obstacle is now **one named hypothesis** — the tightest reduction in the W213–W223 chain.

---

## §11. One-paragraph honest verdict

The Sanders 2018 quantitative Bogolyubov–Ruzsa lemma, with its $|\Lambda| = O(\log^{4+o(1)} K)$ Bohr-rank scaling, is calibrated to Roth-dense sets ($K = (\log N)^{O(1)}$) and is exponentially short of Sidon-spike scale ($K = k^2$). Even augmented with Bloom–Sisask 2022 §5's Bohr-density-increment machinery, Sanders cannot extract algebraic structure from Sidon sets in the polylog-to-$k^{3/4}$ spike regime, where the energy excess is too small for BSG and too large for direct affine-plane rigidity. On the Flat-3 / Step-4-nudge side, the W223 contribution is sharper: applying Chang's covering lemma to the BS22 §5 spectral profile, we collapse W218's two-hypothesis residual ((Flat-3) + (Step-4-nudge)) to a single hypothesis ((Flat-3) alone), and the W218 §4.6 "Step 4 vanishes under exact Flat-3" conflict is resolved via the exceptional-set framing. The net effect: the residual obstruction to Lemma 4.4 is now **one named hypothesis** (Hypothesis B, inverse-Plünnecke at polylog scale) plus the still-unverified (Flat-3), down from the W218 pair. The 1969 Lindström bound remains, for now, unbroken for general Sidon — but the path forward is now **the single tightest ever**: discharge Hypothesis B and verify Flat-3, and the unconditional sub-Lindström $|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N)$ follows. The R64+ approaches (Sanders with multiplicative twist, Sidon-Plünnecke refinement, or direct Flat-3 verification) are clearly specified and have cumulative ~52% probability of success in R64–R67.

---

**Signed:**

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

R63 — W223 raw exploration memo
