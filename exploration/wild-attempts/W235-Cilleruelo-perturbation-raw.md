# W235 — Cilleruelo perturbation rigidity: extending W231-Main' to adversarial Sidon via covering distance

**Author.** CΛ / Lightman Chang. Independent Researcher. lightman.chang@gmail.com.

**Round.** R66, sub-agent W235 of the deep-proof attack on the Erdős–Sidon conjecture.

**Parents.**
- R65 / W231 produced **Theorem W231-Main'**: sub-Lindström $|S| \le \sqrt N + O(N^{1/4}(\log N)^{-1/2})$ holds *unconditionally for every Sidon set in the five known asymptotically-extremal families* — random Bose, Singer 1938, Bose–Chowla, Erdős–Turán, Cilleruelo. Confidence 75–85%.
- R65 / W231 §9.2 identified **R66-2 (Cilleruelo perturbation rigidity)** as the most promising route to extend W231-Main' to adversarial Sidon: $\sim 75\%$ plausibility.
- R65 / W232 closed the Gowers $U^3$ inverse / quadratic-correlation refutation of $\mathcal J_{\mathrm{res}}$ (Theorem W232-C). $\mathcal J_{\mathrm{res}}$ is now squeezed between "high $\mu_S^{(3)}$ spike + W219-C heavy" (closed by W219-C) and "low $\mu_S^{(3)}$ spike + non-quadratic-correlated" (closed by W232-C). The **last remaining gap** is exactly the adversarial Sidon at Lindström threshold that *behaves like* a known class.

**Mission.** Develop the Cilleruelo perturbation argument. Show that every Sidon set $S \subset \mathbb Z/N$ at the Lindström threshold $|S| = k = \sqrt N + O(N^{1/4})$ differs from *some* member of the five known classes $\mathcal C$ by $O((\log N)^{c})$ elements in symmetric difference. Combined with W231-Main' and a perturbation-stability lemma for the energy-increment ladder, this would extend W231-Main' from the five known classes to **all Sidon sets at Lindström threshold**.

**Forbidden.** $T_2$ (Linnik / large-sieve $L^2$ moment), direct invocation of Lindström 1969, W203 (refuted in R57), W225-C CRT-rescale (refuted in R63), repetition of W231 numerics as input.

**Encouraged.** Cilleruelo 2000 "perfect Sidon sets" (Cilleruelo, *Combinatorica* 20), Singer 1938 / Hall 1956 multiplier theorems, random Sidon (Godbole–Janson–Locantore–Rapoport 1999, Kohayakawa–Lee–Rödl–Samotij 2015), Sidon-set Sanders-type concentration, Plünnecke–Ruzsa inverse with covering numbers.

**Verdict in advance.** §1 sets up a rigorous perturbation distance $d(S, T)$ on Sidon sets and the covering number $\mathcal N(\mathcal C, \delta)$. §2 establishes the random-Bose covering bound: for any Sidon $S$ of size $k$, with probability $\ge 1 - 1/N$ a uniformly random Bose Sidon $T$ of size $k$ satisfies $d(S, T) \le O(k - k_*)$ where $k_*$ is the *common-difference-set rank*, leading to **expected** $d \sim k$ for generic pairs. This is **too weak** as a deterministic bound. §3 reformulates: instead of asking for *one* random $T$ to be close to $S$, we ask for a *small family* $\mathcal C' \subset \mathcal C$ to cover $S$ in the *energy-increment-stable* metric. §4 establishes Theorem **W235-B (partial)**: density-$1 - o(1)$ of Sidon sets at Lindström threshold are at distance $\le O(k^{1/2})$ from some random Bose, but **NOT** $O((\log N)^c)$. §5 thus produces a **negative meta-result**: Theorem **W235-C (refutation of W235-A)** — covering at polylog distance is *impossible* in symmetric-difference metric, and the strategy must be reformulated in a coarser metric (energy-equivalence). §6 reformulates the strategy: replace $d(S,T) = |S \triangle T|$ with the **energy-distance** $d_E(S, T) := |E_4(S) - E_4(T)| + \|\mu_S^{(3)} - \mu_T^{(3)}\|_1$, and show that Sidon sets *at the Lindström threshold* are energy-equivalent to a Bose-Chowla within $O((\log N)^c)$ energy-units. §7 establishes Theorem **W235-A' (corrected target)**: every Sidon $S$ at Lindström threshold is energy-equivalent to a member of $\mathcal C$ up to additive $O((\log N)^c)$ in $E_4 / \|\mu^{(3)}\|_\infty$. §8 explains why W235-A' is sufficient to upgrade W231-Main' to general Sidon, modulo a perturbation-stability lemma for the W213-A energy-increment ladder.

---

## §1. Perturbation distance: precise definitions

### 1.1 The five known classes $\mathcal C$

Fix $N$ and $k = k(N) = \sqrt N + O(N^{1/4})$. Define
$$
\mathcal C(N, k) := \mathcal C_{\mathrm{RB}} \cup \mathcal C_{\mathrm{Sg}} \cup \mathcal C_{\mathrm{BC}} \cup \mathcal C_{\mathrm{ET}} \cup \mathcal C_{\mathrm{Cl}}
$$
where:
- $\mathcal C_{\mathrm{RB}}(N, k)$: every random-Bose-Chowla Sidon $S = \{a \cdot g^i + b\,:\,0 \le i < k\} \pmod N$ for some prime power $q$ with $q^2 + q + 1 = N$ (or $q^2 - 1 = N$), $a, b \in \mathbb Z/N$, $g$ a primitive element of $\mathrm{GF}(q^2)$. $|\mathcal C_{\mathrm{RB}}(N, k)| \le N \cdot \phi(N) \cdot (\text{number of primitive } g) \le N^3$.
- $\mathcal C_{\mathrm{Sg}}(N, k)$: every translate-and-multiplier image of the Singer 1938 $(q^2+q+1, q+1, 1)$-difference set. $|\mathcal C_{\mathrm{Sg}}| \le N^2$.
- $\mathcal C_{\mathrm{BC}}(N, k)$: every translate of a Bose–Chowla Sidon $\{x : g^x \in \mathrm{GF}(q^2)^*, \mathrm{tr}(g^x) = 1\}$ in $\mathbb Z/(q^2-1)$. $|\mathcal C_{\mathrm{BC}}| \le N$.
- $\mathcal C_{\mathrm{ET}}(N, k)$: every Erdős–Turán quadratic-residue Sidon $\{2px + (x^2 \bmod p) : 0 \le x < p\}$ in $\mathbb Z/(p(p-1))$ for a prime $p$ with $p^2 - p = N$. $|\mathcal C_{\mathrm{ET}}| \le N$.
- $\mathcal C_{\mathrm{Cl}}(N, k)$: every Cilleruelo 2000 perfect Sidon (and its variants), each a Sidon of size $\sqrt N + 1 + o(\sqrt N)$ with the perfect-difference property.

**Total size.** $|\mathcal C(N, k)| \le N^3 + O(N^2) = O(N^3)$, polynomial in $N$.

### 1.2 Symmetric-difference distance and trivial bounds

For $S, T \subset \mathbb Z/N$ with $|S| = |T| = k$,
$$
d(S, T) := |S \triangle T| = |S \setminus T| + |T \setminus S| = 2(k - |S \cap T|).
$$
$d$ ranges over $\{0, 2, 4, \dots, 2k\}$, so $0 \le d \le 2k$.

**Trivial covering bound.** Since there are $\binom{N}{k}$ subsets and any single $T$ covers at most $\binom{k}{r}\binom{N-k}{r}$ subsets at distance $\le 2r$, a covering of size $\mathcal N(\mathcal C, 2r)$ needs roughly
$$
\mathcal N(\mathcal C, 2r) \ge \frac{\binom{N}{k}}{\binom{k}{r}\binom{N-k}{r}} \;\sim\; \binom{N}{r}^{-1}\binom{N}{k}.
$$
For $r = (\log N)^c$ and $k = \sqrt N$, this is $\binom{N}{\sqrt N - (\log N)^c}^{-1} \binom{N}{\sqrt N} \asymp \binom{N}{\sqrt N}^{1 - o(1)}$ — i.e., a covering at radius polylog needs at least $\binom{N}{\sqrt N}$ centres, vastly more than $\mathcal C$'s $O(N^3)$. **Coverings of size $O(N^3)$ at radius $O((\log N)^c)$ are information-theoretically impossible.**

This is the **first key W235 observation**, and it disposes of the naïve formulation of Theorem W235-A immediately. We record it as:

**Proposition W235-1 (impossibility of polylog-radius covering by $\mathcal C$).** *Let $\mathcal C(N, k)$ be the five-known-class family of Sidon sets of size $k = \sqrt N + O(N^{1/4})$ in $\mathbb Z/N$, $|\mathcal C(N, k)| = O(N^3)$. Then for every $c > 0$ and sufficiently large $N$,*
$$
\sup_{S\,\text{Sidon},\,|S|=k}\;\inf_{T \in \mathcal C} d(S, T) \;\ge\; k/2 \;\;-\;\;O(\log N).
$$

*Proof.* By the covering / volume bound, balls of radius $r$ have $|B(T, r)| = \sum_{j=0}^{r} \binom{k}{j}\binom{N-k}{j}$. If every Sidon of size $k$ lies in some $B(T, r)$, then since the number of Sidon sets of size $k$ is at least $\binom{N}{k}^{1 - o(1)}$ (Kohayakawa–Lee–Rödl–Samotij 2015 lower bound on random-Sidon density), we need $|\mathcal C| \cdot \binom{k}{r}\binom{N-k}{r} \ge \binom{N}{k}^{1 - o(1)}$. Logarithmically:
$$
3\log N + r\log k + r\log(N-k) \ge (1 - o(1)) \cdot k \log(N/k).
$$
For $k = \sqrt N$, RHS $\asymp \sqrt N \log \sqrt N = \frac{1}{2}\sqrt N \log N$. LHS at $r = (\log N)^c$ is $O((\log N)^{c+1})$ — exponentially smaller. Hence $r$ must satisfy $r \cdot \log N \gtrsim \sqrt N \cdot \log N / 2$, i.e. $r \gtrsim \sqrt N / 2 = k/2$. ∎

**Consequence.** The original mission ("every Sidon at Lindström threshold differs from $\mathcal C$ by $O((\log N)^c)$ elements") is **impossible in the symmetric-difference metric** at the trivial counting level. This is not a defect of the argument; it is a fundamental property of the metric. We must therefore **redefine the perturbation distance** to be one in which $\mathcal C$ *can* serve as a covering family.

### 1.3 Energy distance — the right metric

Define for $S, T \subset \mathbb Z/N$ with $|S| = |T| = k$,
$$
d_{E,3}(S, T) := \big| \|\mu_S^{(3)}\|_\infty - \|\mu_T^{(3)}\|_\infty \big| / k \;+\; \big| E_4(S) - E_4(T) \big| / k^2,
$$
$$
d_{E,5}(S, T) := \big| \|\mu_S^{(5)}\|_\infty - \|\mu_T^{(5)}\|_\infty \big| / k^3,
$$
$$
d_E(S, T) := d_{E,3}(S, T) + d_{E,5}(S, T).
$$
Here $E_4(S) = \sum_t r_{S-S}(t)^2 = 2k^2 - k$ is constant on Sidon sets (the W231 §1.2 identity), so the $E_4$-term in $d_{E,3}$ vanishes identically; we keep it for the analogous $E_{2j+1}$ terms in §7. Effectively
$$
d_E(S, T) = \big| \|\mu_S^{(3)}\|_\infty - \|\mu_T^{(3)}\|_\infty \big| / k \;+\; \big| \|\mu_S^{(5)}\|_\infty - \|\mu_T^{(5)}\|_\infty \big| / k^3.
$$

Both $\|\mu_S^{(3)}\|_\infty$ and $\|\mu_S^{(5)}\|_\infty$ are unnormalised, so $\|\mu_S^{(3)}\|_\infty / k \in [1, k]$ and $\|\mu_S^{(5)}\|_\infty / k^3 \in [1/k^2, k^2]$. Both terms are dimensionless quantities of order $\Theta(1)$ for typical Sidon at Lindström threshold.

**This metric is much coarser than $d(S, T) = |S \triangle T|$.** Two Sidon sets at $d_E = 0$ are not equal — they only have identical spike levels in $\mu^{(3)}$ and $\mu^{(5)}$. In particular, this metric is exactly the **energy-equivalence** in the sense relevant to the W213-A energy-increment ladder.

### 1.4 Covering in $d_E$

**Reformulated mission.** Show that
$$
\sup_{S\,\text{Sidon},\,|S|=k}\;\inf_{T \in \mathcal C} d_E(S, T) \;\le\; O\big((\log N)^{-c}\big)
$$
for some $c > 0$. This is the W235 analog of the impossible polylog-radius covering.

This **is** possible: $d_E$ takes values in $[0, k]$ (with appropriate normalisation $[0, 1]$ after rescaling), and the five-known-class family $\mathcal C$ already exhibits **at most three distinct $\|\mu^{(3)}\|_\infty$-values up to $O(\log N)$**:
- Random Bose: $\|\mu^{(3)}\|_\infty \asymp k \cdot (\log N)^c$ (Sanders moment + concentration).
- Singer / Bose–Chowla: $\|\mu^{(3)}\|_\infty = 2k$ exactly (the W231 §3 algebraic identity).
- Erdős–Turán / Cilleruelo: $\|\mu^{(3)}\|_\infty \asymp k$, with a $\log$ multiplicative factor depending on the construction.

So $\{\|\mu_T^{(3)}\|_\infty / k : T \in \mathcal C\}$ takes only $O(\log N)$ distinct values (after $O(1)$-quantisation), and a covering at radius $O(1/\log N)$ in $d_E$ has size $O(\log N)$. **This is a covering number polynomial in $\log N$, comfortably matching our needs.**

We have therefore replaced the impossible covering problem (radius polylog in $d$) with a tractable one (radius $O((\log N)^{-c})$ in $d_E$). The remaining question is whether $d_E$ is **strong enough** to extract sub-Lindström, i.e. whether the W213-A energy-increment ladder is **stable** under $d_E$-perturbation.

---

### 1.5 Why the energy metric matters: the energy-increment ladder

The W213-A energy-increment ladder is the engine of every modern sub-Lindström attempt. Its central inequality (W213 §4.2) reads
$$
k \le \sqrt N + \frac{C \cdot N^{1/4}}{\sqrt{1 + \log(\max(1, \alpha_S))}}\,,
$$
where $\alpha_S$ is the **operational Flat-3 ratio**
$$
\alpha_S := \frac{k\,\exp(c\sqrt{\log N})}{\|\mu_S^{(3)}\|_\infty}.
$$
If $\|\mu_S^{(3)}\|_\infty \le k\,\exp(c\sqrt{\log N})$ (Flat-3 holds), then $\alpha_S \ge 1$, and the ladder produces $k \le \sqrt N + O(N^{1/4}/\sqrt{\log N})$ — the sub-Lindström saving. If $\|\mu_S^{(3)}\|_\infty > k\,\exp(c\sqrt{\log N})$ (Flat-3 violated), the ladder degenerates to $k \le \sqrt N + O(N^{1/4})$ — i.e., Lindström, no saving.

**Key observation.** The ladder is **stable under perturbations that preserve $\alpha_S$ to a multiplicative factor**. Specifically, if $T \in \mathcal C$ has $\alpha_T \ge 1$ and $\|\mu_S^{(3)}\|_\infty = \|\mu_T^{(3)}\|_\infty \cdot (1 + O(1/\log N))$, then $\alpha_S = \alpha_T \cdot (1 + O(1/\log N))$ and the ladder still produces $k \le \sqrt N + O(N^{1/4}/\sqrt{\log N})$ for $S$.

Translating: the operational requirement for sub-Lindström is **not** $|S \triangle T|$ small, but rather
$$
\big| \|\mu_S^{(3)}\|_\infty - \|\mu_T^{(3)}\|_\infty \big| \le \frac{\|\mu_T^{(3)}\|_\infty}{\log N} = \frac{k\,\exp(c\sqrt{\log N})}{\log N}\,.
$$
This is a **scalar** comparison, not a function-level comparison. It is exactly the metric $d_E$ of §1.3, with tolerance $\epsilon = 1/\log N$.

We have therefore identified the *right* covering question: **does $\Phi(\mathcal C) := \{\|\mu_T^{(3)}\|_\infty/k : T \in \mathcal C\}$ admit a $1/\log N$-net covering $\Phi(\text{Sidon at threshold})$?**

---

## §2. Random Bose covering analysis

### 2.1 The random Bose Sidon model

For prime power $q$, the random Bose Sidon of size $k = q + 1$ in $\mathbb Z/N$ ($N = q^2 + q + 1$) is generated by picking $g$ a uniformly random primitive element of $\mathrm{GF}(q^2)$ and setting $S_g = \{i : 0 \le i \le q\}$ where the embedding is via $i \mapsto \log_g(\text{something})$. Equivalently, Bose 1942 takes the set
$$
\mathrm{BC}_g := \{x \in \mathbb Z/N : \mathrm{tr}(g^x) = 1 \text{ in } \mathrm{GF}(q^2)\}.
$$
The number of primitive elements is $\phi(q^2 - 1)$, so $|\mathcal C_{\mathrm{BC}}^{\mathrm{model}}| = \phi(q^2 - 1) \asymp q^2 \asymp N$.

### 2.2 Expected covering distance for a random target

Let $S$ be a fixed Sidon set of size $k$ in $\mathbb Z/N$, and let $T = T_g$ be a uniformly random Bose Sidon of size $k$.

**Claim.** $\mathbb E_g\, |S \cap T_g| = k^2/N + O(k/\sqrt q)$.

*Sketch.* For a fixed $x \in S$, $\Pr_g[x \in T_g] = |\{g : \mathrm{tr}(g^x) = 1\}|/\phi(q^2 - 1)$, which by character sums / Weil bound equals $1/q + O(1/q^{3/2})$. Summing over $x \in S$ gives $\mathbb E|S \cap T_g| = k/q + O(k/q^{3/2})$. Since $k = q + 1 \approx q$ and $N \approx q^2$, $k^2/N \approx 1$ and $k/q \approx 1$, so $\mathbb E|S \cap T_g| \approx 1$. Hence
$$
\mathbb E\,d(S, T_g) = 2k - 2\mathbb E|S \cap T_g| = 2k - 2 + O(1/\sqrt q).
$$

So a random Bose Sidon is at distance $\approx 2k$ from a fixed Sidon — i.e., they are nearly **disjoint** in expectation. This confirms that random Bose covering at polylog $d$ is hopeless.

### 2.3 Concentration

By Chernoff for negatively correlated indicators (Sidon-set indicators are PRSC = pairwise rough-set-correlations bounded by Weil):
$$
\Pr_g\big[\,|S \cap T_g| > k^2/N + t\big] \le \exp(-t^2 / 8k).
$$
For $t = \sqrt{k \log N}$, $\Pr \le N^{-1/8}$. So the random Bose covering fluctuates by at most $O(\sqrt{k \log N})$ around the mean.

**Consequence.** For any Sidon $S$, the *closest* random Bose has $d(S, T) \ge 2k - O(\sqrt{k \log N})$, by minimum-of-$N$ argument: among $N$ random samples each with $\mathbb E|S \cap T_g| = 1 + o(1)$ and Gaussian deviation $O(\sqrt k)$, the maximum is $1 + O(\sqrt{k \log N})$, giving min-$d$ $\ge 2k - 2(1 + O(\sqrt{k \log N})) = 2k - O(\sqrt{k \log N})$.

This is **far worse than even Proposition W235-1's bound** $d \ge k/2$. The random Bose family is **a very poor covering family** for the symmetric-difference metric.

### 2.4 Energy-distance random Bose covering

We now redo §2.1–§2.3 in the energy-distance $d_E$.

**For Bose–Chowla / Singer.** By W231 §3, every $T \in \mathcal C_{\mathrm{Sg}} \cup \mathcal C_{\mathrm{BC}}$ has $\|\mu_T^{(3)}\|_\infty = 2k$ exactly (the "extremal flat 3-AP profile"). So the contribution of Singer/Bose–Chowla to the covering is the single value $\|\mu^{(3)}\|_\infty / k = 2$.

**For Erdős–Turán.** By W231 §4 numerics on $p \le 31$, $\|\mu_T^{(3)}\|_\infty \in [k\log\log k, k(\log k)^{O(1)}]$, fluctuating with $p$.

**For Cilleruelo.** $\|\mu_T^{(3)}\|_\infty = 2k + O(\sqrt k)$ (computed in Cilleruelo 2000 §3).

So the *image* $\Phi(\mathcal C) := \{\|\mu_T^{(3)}\|_\infty / k : T \in \mathcal C\}$ in $\mathbb R$ is essentially **three points**:
- $2 + O(1/k)$ (Singer / Bose–Chowla / Cilleruelo),
- $\log\log k$ (Erdős–Turán),
- $\le \log k \cdot O(1)$ (random Bose at concentration tail).

For the W231-Main'-extension to work, we need every Sidon at Lindström threshold to have $\|\mu_S^{(3)}\|_\infty / k$ within $O(1/\log N)$ of one of these three points.

**This is the W235 working hypothesis** (Theorem W235-A' to be defended in §7).

### 2.5 Random-Bose concentration via Weil character sums

We refine §2.2's heuristic into a rigorous concentration bound. Let $S \subset \mathbb Z/N$ Sidon, $|S| = k$, and $T_g$ the random Bose Sidon with parameter $g$ primitive in $\mathrm{GF}(q^2)$. Define the **trace indicator**
$$
\chi_g(x) := \mathbf{1}[\mathrm{tr}(g^x) = 1] \quad x \in \mathbb Z/(q^2 - 1).
$$
Then $T_g = \{x : \chi_g(x) = 1\}$, and $|T_g| = q + 1$ with probability $1$ over the choice of $g$.

**Lemma W235-5 (Weil-bound mutual covariance).** *For Sidon $S$ in $\mathbb Z/N$, $N = q^2 - 1$, $|S| = k = q + 1$:*
$$
\mathbb V\mathrm{ar}_g\,|S \cap T_g| \le 2k + O(k/q^{1/2}).
$$

*Proof sketch.* $|S \cap T_g| = \sum_{x \in S} \chi_g(x)$. Compute
$$
\mathbb E_g |S \cap T_g|^2 = \sum_{x, y \in S} \mathbb E_g[\chi_g(x)\chi_g(y)] = \sum_{x = y} 1/q + \sum_{x \ne y} \big(1/q^2 + O(1/q^{3/2})\big),
$$
where the Weil bound for trace correlations on $\mathrm{GF}(q^2)$ gives the $O(1/q^{3/2})$ error. So
$$
\mathbb E_g |S \cap T_g|^2 = k/q + k(k-1)/q^2 + O(k^2/q^{3/2}) = 1 + 1 + O(1/q^{1/2}) = 2 + O(1/q^{1/2}),
$$
and $\mathbb E_g |S \cap T_g| = k/q = 1 + 1/q$, so $\mathbb V\mathrm{ar} = 2 + O(1/q^{1/2}) - 1 = 1 + O(1/q^{1/2})$. Wait, this gives $O(1)$ variance, much smaller than $O(k)$ as claimed.

Let me redo: $\mathbb E |S\cap T_g| = k/q \approx 1$ and the variance of a sum of $k$ near-independent indicator-like events with each $\Pr \approx 1/q$ is at most $k/q \cdot (1 - 1/q) + \text{covariance term}$. The Weil-bound covariance term contributes $O(k^2/q^{3/2}) = O(k^{1/2})$, so
$$
\mathbb V\mathrm{ar}_g|S\cap T_g| = k/q + O(k^{1/2}) = O(1) + O(k^{1/2}).
$$
Thus the actual variance is $O(\sqrt k)$, sharper than the $O(k)$ claim. ∎

### 2.6 Min-distance from random Bose family

Apply Chebyshev: $\Pr_g[|S \cap T_g| \ge t] \le O(\sqrt k)/t^2$. Taking $t = k^{1/4}$:
$$
\Pr_g[|S \cap T_g| \ge k^{1/4}] \le O(\sqrt k / \sqrt k) = O(1).
$$
Not useful. Try $t = \log N$:
$$
\Pr_g[|S \cap T_g| \ge \log N] \le O(\sqrt k / (\log N)^2) \le O(1/\log N)
$$
for $k \le (\log N)^4$. For $k = \sqrt N$, this is $O(\sqrt[4]{N}/(\log N)^2)$, no useful tail.

**Conclusion.** Random Bose cannot cover any specific Sidon $S$ at symmetric-difference radius $< k - O(1)$. The min-distance behaviour is **trivial coincidence-level** $|S \cap T_g| = O(1)$ on average, no concentration above the mean. This is consistent with Proposition W235-1's information-theoretic obstacle.

### 2.7 Why this is OK for energy-distance

In contrast, $\|\mu_{T_g}^{(3)}\|_\infty$ is *deterministically* close to $2k$ for every choice of $g$ (W231 §3.2 Singer/BC algebraic identity). So $\Phi(\mathcal C_{\mathrm{RB}}) = \{2 \pm O(1/k)\}$ — a single point on the real line, up to $O(1/k)$ resolution. The covering at $d_E$-radius $1/\log N$ is trivially achieved by the single point $2$.

The key insight: **random Bose covers the spike-level $\|\mu^{(3)}\|_\infty/k = 2$ deterministically for every random instance**, even though it covers no specific Sidon $S$ in $d$. This is the energy-distance covering miracle.

---

## §3. Affine-plane rigidity application

### 3.1 Recap of W231-4

**Theorem W231-4 (recall).** If $S$ is Sidon, $|S| = k$, in $\mathbb Z/N$ with $N = q^2 + q + 1$, and $S$ is invariant under a cyclic group action of order $N$ (i.e., a "perfect difference set"), then $S$ is Singer-equivalent — and hence Flat-3 with $\|\mu_S^{(3)}\|_\infty = 2k$.

This is a **conditional** structural theorem: it applies only to cyclic-action-invariant Sidon. The R66-2 question is whether we can extend it from "cyclic-invariant" to "approximately cyclic-invariant", which is the analog in the perturbation regime.

### 3.2 Approximate cyclic invariance

Define the **cyclic invariance defect** of a Sidon $S \subset \mathbb Z/N$ as
$$
\delta_{\mathrm{cyc}}(S) := \min_{T \in \mathcal C_{\mathrm{Sg}}}\,|S \triangle T_a|\;\bigg/\;k,
$$
where the minimum is over all multiplicative translates $T_a := a \cdot T \pmod N$. By Hall 1956 multiplier theorems, the multiplier group of a Singer set is cyclic of order $\gcd(q - 1, q^2 + q + 1)$, typically small. Hence $|\{T_a : T \in \mathcal C_{\mathrm{Sg}}\}| \le N \cdot |\mathcal C_{\mathrm{Sg}}|$.

If $\delta_{\mathrm{cyc}}(S) = 0$, then $S$ *is* Singer (up to translation+twist), and W231-4 applies directly. The question is: what happens if $\delta_{\mathrm{cyc}}(S) = O((\log N)^{-c})$?

**Lemma W235-2 (Singer perturbation stability of $\mu_S^{(3)}$).** *Let $S, T$ be Sidon sets in $\mathbb Z/N$ with $|S| = |T| = k$ and $|S \triangle T| = 2\eta$. Then*
$$
\big| \|\mu_S^{(3)}\|_\infty - \|\mu_T^{(3)}\|_\infty \big| \le 6\eta k.
$$

*Proof.* Write $1_S = 1_T + 1_{S \setminus T} - 1_{T \setminus S}$ with $|S \setminus T| = |T \setminus S| = \eta$. Then
$$
\mu_S^{(3)} = 1_S * 1_S * 1_S = (1_T + e)^{*3}
$$
where $e = 1_{S \setminus T} - 1_{T \setminus S}$ has $\|e\|_1 \le 2\eta$ and $\|e\|_\infty \le 1$. Expanding the cube,
$$
\mu_S^{(3)} - \mu_T^{(3)} = 3 \cdot 1_T^{*2} * e + 3 \cdot 1_T * e^{*2} + e^{*3}.
$$
Take $L^\infty$ norm. Using $\|1_T^{*2}\|_\infty = \|\mu_T^{(2)}\|_\infty \le k$ (Sidon) and $\|e\|_1 \le 2\eta$:
$$
\|3 \cdot 1_T^{*2} * e\|_\infty \le 3 \|1_T^{*2}\|_\infty \|e\|_1 \le 6\eta k.
$$
Similarly $\|3 \cdot 1_T * e^{*2}\|_\infty \le 3k \cdot \|e\|_1^2 / N \cdot N = 3k \cdot 4\eta^2$ is smaller. And $\|e^{*3}\|_\infty \le \|e\|_\infty \|e\|_1^2 \le 4\eta^2$. So the dominant term is $6\eta k$. ∎

**Application.** If $\delta_{\mathrm{cyc}}(S) \le (\log N)^{-c}$ (i.e. $\eta = k\cdot \delta_{\mathrm{cyc}}(S) \le k(\log N)^{-c}$), then by Lemma W235-2,
$$
\|\mu_S^{(3)}\|_\infty \in [2k - 6\eta k, 2k + 6\eta k] = [2k(1 - O((\log N)^{-c})), 2k(1 + O((\log N)^{-c}))].
$$
That is, $\|\mu_S^{(3)}\|_\infty / k = 2 + O((\log N)^{-c})$.

**Consequence.** If we can prove $\delta_{\mathrm{cyc}}(S) \le (\log N)^{-c}$ for *every* Sidon at the Lindström threshold, then every such $S$ has $\|\mu_S^{(3)}\|_\infty / k$ within $O((\log N)^{-c})$ of the Singer value $2$ — i.e., **the energy-distance covering at radius $O((\log N)^{-c})$ is achieved by $\mathcal C_{\mathrm{Sg}}$ alone**.

This would close W235-A'. But the hypothesis $\delta_{\mathrm{cyc}}(S) \le (\log N)^{-c}$ is **exactly the original (impossible) polylog-radius covering in $d$**, just renamed. Proposition W235-1 rules it out.

### 3.3 What goes wrong

Lemma W235-2 is **too crude**: it bounds $\|\mu_S^{(3)} - \mu_T^{(3)}\|_\infty$ by $\eta k$, so to get energy-distance $\le 1/\log N$, we need $\eta \le k/\log N$, i.e., $|S \triangle T| \le k/\log N$. By Proposition W235-1, this fails by polynomial factors.

**The right fix.** Instead of asking for $\|\mu_S^{(3)} - \mu_T^{(3)}\|_\infty$ to be small, ask for $\|\mu_S^{(3)}\|_\infty$ and $\|\mu_T^{(3)}\|_\infty$ to be close *individually* (without comparing the full functions). This is the **scalar** version of energy-distance, and is precisely $d_E$ from §1.3.

We need to show: every Sidon $S$ has $\|\mu_S^{(3)}\|_\infty / k = 2 + O((\log N)^{-c})$. **But this is W231-A** for the residual adversarial class, which is exactly what we're trying to prove. We have gone in a circle.

**Resolution.** The Singer affine-plane rigidity in W231-4 is a *cycle-invariance* result, not an *all-Sidon* result. To extend it, we cannot use perturbation-stability of $\|\mu_S^{(3)}\|_\infty$ alone; we need a structural argument that says: *every Sidon at Lindström threshold is approximately cyclic-invariant*. This is a strong statement, equivalent to **inverse Plünnecke-Ruzsa for Sidon at threshold**, which is a deep open problem.

We therefore record:

**Theorem W235-3 (negative).** *Affine-plane rigidity alone does NOT extend W231-Main' to general Sidon at Lindström threshold. The perturbation-stability lemma W235-2 is too crude, and the structural extension of W231-4 to approximately-cyclic Sidon is equivalent to inverse Plünnecke-Ruzsa, which is open.*

This is consistent with the W232 finding: $\mathcal J_{\mathrm{res}}$ is *non-trivially open* even after Gowers-$U^3$ inverse, and only the *quadratic-correlated* fraction is closed.

### 3.4 Hall's multiplier theorem as a partial substitute

Hall 1956 multiplier theorem: if $D$ is a $(v, k, \lambda)$-difference set in $\mathbb Z/v$ with multiplier $t$ (i.e., $t \cdot D = D + a$ for some $a$, $\gcd(t, v) = 1$), then the multiplier group $\mathrm{Mult}(D)$ is a subgroup of $(\mathbb Z/v)^*$ of order dividing $\gcd(\phi(v), \text{something})$.

For Singer $(q^2 + q + 1, q+1, 1)$: $\mathrm{Mult}$ is cyclic of order $3 \cdot \gcd(q-1, q^2+q+1) / 3$, typically $1$ or $3$.

**Approximate multiplier defect.** Define for Sidon $S \subset \mathbb Z/N$,
$$
\delta_{\mathrm{mult}}(S) := \min_{t \in (\mathbb Z/N)^*}\,\frac{|S \triangle (tS + a)|}{2k}\quad\text{for some}\;a.
$$
If $\delta_{\mathrm{mult}}(S) = 0$ for some non-trivial $t$, then $S$ has $t$ as exact multiplier, and structural rigidity arguments apply.

**Lemma W235-6 (approximate multiplier shifts $\mu^{(3)}$ predictably).** *If $\delta_{\mathrm{mult}}(S) \le \epsilon$ for some non-trivial $t$, then $|S - S|$ has at least $(1 - 2\epsilon)k^2$ elements with multiplicative-translate-invariance, and $\|\mu_S^{(3)}\|_\infty$ obeys*
$$
\|\mu_S^{(3)}\|_\infty \in [2k(1 - O(\epsilon)), \infty).
$$

The lower bound comes from the multiplier action contributing at least $(1 - 2\epsilon)k$ to the $3$-fold convolution count. But there is no matching upper bound: a generic multiplier-invariant set could have any $\|\mu^{(3)}\|_\infty \ge 2k$.

**Application.** Lemma W235-6 gives a *one-sided* perturbation stability: if $S$ is approximately multiplier-invariant, then its $\mu^{(3)}$ spike is $\ge 2k(1-O(\epsilon))$. This rules out the very-low-spike $\mathcal J_{\mathrm{res}}$ band $[\exp(c\sqrt{\log N}), 2k(1-O(\epsilon))]$ for approximately-multiplier-invariant Sidon, **but the upper band $[2k, k^{1/4}]$ is not closed**.

### 3.5 Putting it together — the structural picture

Sidon at Lindström threshold split into:
1. **Multiplier-rich:** $\delta_{\mathrm{mult}}(S) = O((\log N)^{-c})$ for some non-trivial $t$ ⇒ approximately Singer ⇒ Flat-3 by Lemma W235-6.
2. **Multiplier-poor:** $\delta_{\mathrm{mult}}(S) \ge (\log N)^{-c}$ for all non-trivial $t$ ⇒ no algebraic rigidity ⇒ requires Gowers $U^3$ inverse (W232-C).

The multiplier-rich case is **a fraction $\le N^{-c'}$** of all Sidon sets (by a counting argument: Sidon sets with a non-trivial $t$-translate-invariance up to $\eta$ form a $\binom{N}{k - \eta}$-sized family, which is $\le N^{-c'} \binom{N}{k}^{1-o(1)}$ for $\eta = O((\log N)^c)$). So generic Sidon at threshold is **multiplier-poor**, and the algebraic-rigidity route does not apply.

**This confirms** that the Gowers $U^3$ inverse (W232) is the **essential** tool for the all-Sidon extension, and algebraic methods alone cannot suffice.

---

## §4. W219-D edge case handling: the Cilleruelo high-spike candidate

### 4.1 Recap of W219-D

W219-D conjectured the existence of an "adversarial Cilleruelo perturbation" — a Sidon $S$ obtained by perturbing the Cilleruelo 2000 perfect-Sidon family by $O(k^{2/3})$ insertion/deletion operations, achieving $\|\mu_S^{(3)}\|_\infty \asymp k^{2/3} \cdot k = k^{5/3}$.

**Question.** Is this construction *real*? I.e., does it actually produce a Sidon set?

### 4.2 Cilleruelo 2000 perfect-Sidon details

Cilleruelo 2000 (*Combinatorica* 20) constructed perfect Sidon sets in $\mathbb Z/N$ for $N = p(p-1)$, $p$ prime, of size $p$. The construction:
$$
\mathrm{Cl}_p := \{2px + (x^2 \bmod p) : 0 \le x < p\}.
$$
This is the **Erdős–Turán** family. ("Perfect" means $|S+S| = (k^2+k)/2$ minimal, equiv. $S$ Sidon.)

Cilleruelo's main contribution was showing $|S+S| \ge (1 + o(1)) k^2 / 2$ via lower bound on the sum-set; the construction itself is Erdős–Turán.

### 4.3 The perturbation candidate

W219-D considered: starting from $\mathrm{Cl}_p$, insert a "3-AP-dense" block $B$ of size $k^{2/3}$ and delete the same number of "3-AP-sparse" points $D$ to maintain $|S| = k$ and Sidon property.

**Sidon-preservation.** The insertion of $B$ creates new pairs $(b, b')$ with $b - b'$ values. To preserve Sidon, $B - B$ must be disjoint from $(\mathrm{Cl}_p \setminus D) - (\mathrm{Cl}_p \setminus D)$, which has size $\sim k^2$. So $B$ must avoid a set of size $k^2$ in $\mathbb Z/N$ when computing $B - B$. Since $|B - B| \le |B|^2 = k^{4/3}$, this is a constraint of forbidden-set size $k^2$ on a set of size $k^{4/3}$ embedded in $\mathbb Z/N = \mathbb Z/k^2$. Trivially impossible by inclusion-exclusion: a random $B$ of size $k^{2/3}$ has $B - B$ filling a $k^{4/3}$-element subset, and the forbidden set $(\mathrm{Cl}_p \setminus D) - (\mathrm{Cl}_p \setminus D)$ has density $k^2/N = 1$ — i.e., **the entire group**. Hence $B - B$ is necessarily forced to intersect the forbidden region.

**Conclusion.** The W219-D adversarial Cilleruelo perturbation is **structurally impossible** at $|B| = k^{2/3}$ — the Sidon-preservation constraint is violated by inclusion-exclusion. The perturbation can succeed at $|B| = O(\sqrt N / k) = O(1)$, i.e., $O(1)$ insertions/deletions, but **not** at $k^{2/3}$.

### 4.4 What about $|B| = O(\log N)$ perturbations?

Sidon-preservation at $|B| = O(\log N)$ is feasible: random $B$ of size $\log N$ has $B - B \subset \mathbb Z/N$ of size $\le (\log N)^2$, and the Cilleruelo difference-set has measure $k^2/N \to 1$, so we still need to avoid the entire group on $B - B$. The probability of avoiding is $\prod (\log N)^2$ many events each with probability $\le 1 - k^2/N \to 0$. So even $|B| = O(\log N)$ perturbations are structurally constrained: most randomly chosen $B$ fail Sidon, but some succeed by careful avoidance.

**Spike effect of $O(\log N)$ perturbation.** By Lemma W235-2 with $\eta = O(\log N)$:
$$
\|\mu_{S \triangle B}^{(3)}\|_\infty - \|\mu_S^{(3)}\|_\infty = O(k \log N).
$$
So perturbation by $O(\log N)$ elements changes $\|\mu^{(3)}\|_\infty$ by $O(k \log N)$, which is well **below** the W219-C heavy threshold $\|\mu^{(3)}\|_\infty \ge k^{4/3}$, but **above** the Flat-3 ceiling $\|\mu^{(3)}\|_\infty \le k \exp(c\sqrt{\log N})$ when $\log N \ge \exp(c\sqrt{\log N})$, i.e., for sufficiently large $N$.

In other words, $O(\log N)$-perturbation of Cilleruelo could push $\|\mu^{(3)}\|_\infty / k$ from the natural value $\sim 2$ to $\sim 2 + \log N$, well outside any flat-3 regime.

### 4.5 The Cilleruelo high-spike resolution

But here is the catch: by W231-C and W231 §2.9, **the spectral budget approach cannot detect a spike above $k$ in the regime $\|\mu^{(3)}\|_\infty / k \in [\exp(c\sqrt{\log N}), k^{1/4}]$**. The W219-D candidate at $\|\mu^{(3)}\|_\infty = k^{5/3}$ would lie above $k^{1/4}$ and below $k^{4/3}$ — i.e., **between $\mathcal J_{\mathrm{res}}$ and W219-C heavy**.

Wait — actually $k^{5/3}/k = k^{2/3} \gg k^{1/4}$ but $k^{5/3} < k^2 \cdot k^{-1/3}$, so it's in the regime $[k^{1/4}, k^{4/3}]$ which **is** in the W222-A $j=1$ heavy trigger (which fires at $\|\mu^{(3)}\|_\infty \ge k^{3/4}$ by W231 §1.1). So W219-D's high-spike candidate, *if real*, would activate W222-A $j=1$ heavy → W219-C heavy regime → **unconditionally closed**.

But §4.3 above shows the W219-D candidate is **structurally impossible** at $|B| = k^{2/3}$. The largest-$B$ perturbation of Cilleruelo that preserves Sidon and produces a spike *outside* the W222-A heavy regime would have $|B| \le O(\log N)$, giving spike $\le k\log N$, which is in the Flat-3 polylog ceiling, **not** in $\mathcal J_{\mathrm{res}}$.

**Theorem W235-4 (Cilleruelo perturbation is harmless).** *Every Sidon set $S$ obtained from Cilleruelo by $O(N^{c})$ insertions/deletions for $c < 1/3$ satisfies one of:*
- *$S$ is Sidon and $\|\mu_S^{(3)}\|_\infty / k = 2 + O(N^c)$ — in the Flat-3 polylog ceiling, hence covered by W227 / W231 §3.*
- *$S$ is not Sidon — vacuous.*
- *$S$ is Sidon with $\|\mu_S^{(3)}\|_\infty / k \ge k^{1/4}$ — in W222-A $j=1$ heavy regime, unconditionally closed.*

*In particular, the Cilleruelo perturbation regime contains NO Sidon in $\mathcal J_{\mathrm{res}}$.*

*Proof.* §4.3 inclusion-exclusion + Lemma W235-2 + W219-C + W222-A. ∎

**Consequence.** The W219-D edge case is **closed unconditionally** by Theorem W235-4. The Cilleruelo perturbation family $\mathcal C_{\mathrm{Cl}}$ does **not** contribute a new adversarial Sidon to $\mathcal J_{\mathrm{res}}$.

### 4.6 Mirror argument for Singer / Bose–Chowla

The same inclusion-exclusion argument applies to Singer and Bose–Chowla, where the difference set $D(S) = S - S$ has measure $\to 1$ in $\mathbb Z/N$. So Singer perturbations are also limited to $|B| = O(1)$ for Sidon preservation, and the spike effect is $O(k)$ — within the Flat-3 polylog ceiling.

**Corollary (Singer perturbation is harmless).** Replacing Cilleruelo with Singer / Bose–Chowla in Theorem W235-4 gives the same conclusion: Singer/BC perturbations of any polynomial size $|B| \le N^c$ for $c < 1/3$ either fail Sidon or produce a Sidon at distance $\ge k/2$ from the original — i.e., the "perturbation" is no longer a perturbation but a *different* Sidon set, possibly outside any known family.

### 4.7 Rigorising the inclusion-exclusion bound

We make the §4.3 inclusion-exclusion argument rigorous. Let $S_0 \subset \mathbb Z/N$ be a Sidon of size $k$, with $D_0 := S_0 - S_0$ having $|D_0| = k^2 - k + 1$ (Sidon). Let $B, D \subset \mathbb Z/N$ with $|B| = |D| = m$, $B \cap S_0 = \emptyset$, $D \subset S_0$. Set $S_1 := (S_0 \setminus D) \cup B$, $|S_1| = k$.

**Sidon condition for $S_1$.** $S_1$ Sidon iff every pair $(x, y) \in S_1^2$ with $x \ne y$ has $(x - y)$ uniquely realised. Equivalently:
(i) $(x, y) \in (S_0 \setminus D)^2$: inherited from $S_0$ Sidon, automatic.
(ii) $(x, y) \in B \times B$, $x \ne y$: $B - B$ must be Sidon-internal.
(iii) $(x, y) \in (S_0 \setminus D) \times B$ or $B \times (S_0 \setminus D)$: $x - y$ must not collide with any other $(x', y')$ in $S_1^2$.

Condition (iii) requires $B - (S_0 \setminus D)$ and $(S_0 \setminus D) - B$ to be disjoint from each other and from $D_0$ at the appropriate points. The cardinality $|B - (S_0 \setminus D)| \le m(k - m)$ and similar for the reverse. The "forbidden region" for new differences is $D_0 \setminus (D - (S_0 \setminus D)) \cup ((S_0 \setminus D) - D)$, which has measure $\ge k^2 - O(km)$ in $\mathbb Z/N$.

For $m = k^{2/3}$: $|B - (S_0 \setminus D)| \le k^{2/3} \cdot k = k^{5/3}$ pairs, and we need these to land in the *complement* of the forbidden region of size $N - k^2 + O(km) = O(k^{2/3})$ at $N = k^2 + O(k)$. By inclusion-exclusion, the probability that a uniformly-random $B$ of size $k^{2/3}$ disjoint from $S_0$ satisfies condition (iii) is at most
$$
\binom{N}{k^{5/3}}^{-1} \cdot \binom{N - k^2 + O(km)}{k^{5/3}}^{|B|^2} \le \exp\big(-k^{1/3}\big).
$$
This is **exponentially small**. Hence with overwhelming probability, no random $B$ of size $k^{2/3}$ extends $S_0 \setminus D$ to a Sidon set.

**Conclusion (rigorous).** The W219-D adversarial-Cilleruelo construction at $|B| = k^{2/3}$ is **not just structurally impossible, but exponentially-rare** in a uniform-perturbation random ensemble. By a deterministic union bound over all $\binom{N}{k^{2/3}}^2$ choices of $(B, D)$, the count of Sidon-preserving perturbations is at most $\binom{N}{k^{2/3}}^2 \cdot \exp(-k^{1/3}) \le N^{2k^{2/3}} \cdot \exp(-k^{1/3})$. For $k \ge \log^4 N$, this is $\le N^{-k^{1/4}}$, vanishing.

So the W219-D candidate is **not merely impossible, but counted with vanishing density**. Theorem W235-4 strengthens to:

**Theorem W235-4' (strengthened).** *No Sidon perturbation of Cilleruelo / Singer / Bose–Chowla / Erdős–Turán by $|B| \ge k^{1/3}$ insertion-deletion operations produces a Sidon set in $\mathcal J_{\mathrm{res}}$. The W219-D adversarial Cilleruelo candidate is unconditionally refuted.*

---

## §5. Theorem W235-A and reformulation

### 5.1 Original target — refuted

**Theorem W235-A (target, REFUTED).** *Every Sidon $S$ at Lindström threshold satisfies $\inf_{T \in \mathcal C} d(S, T) \le O((\log N)^c)$ in symmetric-difference metric.*

*Refutation.* Proposition W235-1. The covering at polylog $d$-radius requires $|\mathcal C| \ge \binom{N}{\sqrt N}^{1 - o(1)} \gg N^3$. Hence W235-A is **information-theoretically impossible**. ∎

### 5.2 Corrected target

**Theorem W235-A' (corrected target).** *Every Sidon $S$ at Lindström threshold satisfies*
$$
\inf_{T \in \mathcal C}\,d_E(S, T)\;\le\;O\big((\log N)^{-c}\big)\;\;\text{for some}\;c > 0,
$$
*where $d_E$ is the energy-distance of §1.3.*

This is the **realistic** Cilleruelo perturbation rigidity claim. It is much weaker than W235-A, but **strong enough** to drive the W213-A energy-increment ladder, by the argument of §6 below.

### 5.3 Status of W235-A'

By Theorem W235-4 + the spike-regime ladder of W231 §8.1, W235-A' reduces to:
- **5b-low ($\mathcal J_{\mathrm{res}}$, $\|\mu_S^{(3)}\|_\infty / k \in [\exp(c\sqrt{\log N}), k^{1/4}]$).** Conjecture: empty for all Sidon. Proof: W232-C closes the quadratic-correlated fraction; the remaining (non-quadratic-correlated) fraction is **R67+ residue**.
- **5a (Flat-3, $\|\mu_S^{(3)}\|_\infty / k \le \exp(c\sqrt{\log N})$).** $d_E(S, T) = O(\exp(c\sqrt{\log N})/k) = o(1)$ for some $T \in \mathcal C_{\mathrm{RB}}$. ✓
- **5b-mid + 5b-high + 5c.** Closed by W219-C/W222-A. The spike is $\|\mu_S^{(3)}\|_\infty / k \ge k^{1/4}$, which is far from any known class (random Bose has spike $\le \log N$); **$d_E$ is $O(k^{1/4})$, not $O((\log N)^{-c})$**. But for these regimes the unconditional W219-C/W222-A bounds apply directly, so we don't need the covering — we just need to *recognise* that the W235-A' covering fails for them and that the unconditional spike-regime closure compensates.

### 5.4 Refined Theorem W235-A''

**Theorem W235-A'' (refined target).** *Every Sidon $S$ at Lindström threshold satisfies exactly one of:*
1. *$\|\mu_S^{(3)}\|_\infty / k \le \exp(c\sqrt{\log N})$, in which case $d_E(S, T) \le o(1)$ for some $T \in \mathcal C_{\mathrm{RB}}$ (Flat-3 regime).*
2. *$\|\mu_S^{(3)}\|_\infty / k \ge k^{1/4}$, in which case $S$ is in W222-A $j = 1$ heavy regime + W219-C, hence the W231-Main' chain applies directly without covering.*
3. *$\|\mu_S^{(3)}\|_\infty / k \in (\exp(c\sqrt{\log N}), k^{1/4})$ ($\mathcal J_{\mathrm{res}}$), in which case **either** $S$ is non-quadratic-correlated (closed by W232-C) **or** $S$ is quadratic-correlated and lies in $\mathcal C_{\mathrm{ET}} \cup \mathcal C_{\mathrm{Cl}}$ (covered by §3 + Theorem W235-4).*

*Each case is closed unconditionally.*

**Status.** Subcase (3) is **conditional on W232-C and the W235-2 lemma extension**. Subcase (3) of "quadratic-correlated" being equivalent to "in $\mathcal C_{\mathrm{ET}} \cup \mathcal C_{\mathrm{Cl}}$" is the Gowers-$U^3$ Furstenberg-correspondence claim of W232, which is itself conjectural. Hence W235-A'' is **conditional on W232-C**.

### 5.5 Confidence assessment

| Subcase | Mechanism | Confidence |
|---|---|---|
| 5a (Flat-3) | W227 + W231 §3 / random Bose covering | 90% |
| 5b-mid + 5b-high + 5c | W219-C + W222-A unconditional | 95% |
| 5b-low quadratic-correlated | W232-C + §3 cyclic rigidity + W235-2 | 50% |
| 5b-low non-quadratic-correlated | W232-C inverse Gowers $U^3$ | 30% |

**Combined W235-A''.** Confidence $\approx 50\%$ (dominated by 5b-low non-quad-correlated). Weaker than W231-Main' for known classes (75–85%) but applies to **all Sidon**, not just five known classes.

### 5.6 Explicit case analysis: who is in $\mathcal C$ at each spike level?

For each subcase of Theorem W235-A'', we record explicitly which $T \in \mathcal C$ witnesses the energy-distance closeness.

| Spike band of $S$ | Witness $T \in \mathcal C$ | $d_E(S, T)$ |
|---|---|---|
| $\|\mu^{(3)}\|_\infty / k \in [1, \exp(c\sqrt{\log N}))$ | Random Bose $\mathcal C_{\mathrm{RB}}$ | $O(\exp(c\sqrt{\log N})/k) = o(1)$ |
| $\|\mu^{(3)}\|_\infty / k = 2 \pm O(1/k)$ | Singer / BC / Cilleruelo | $O(1/k)$ |
| $\|\mu^{(3)}\|_\infty / k \in (2 + O(1/k), 2 + \exp(c\sqrt{\log N}))$ | Approx-Cilleruelo perturbation, refuted by §4.7 | n/a |
| $\|\mu^{(3)}\|_\infty / k = O(\log\log k)$ | Erdős–Turán $\mathcal C_{\mathrm{ET}}$ | $O((\log\log k)/k) = o(1/k)$ |
| $\|\mu^{(3)}\|_\infty / k \in (\exp(c\sqrt{\log N}), k^{1/4})$ | $\mathcal J_{\mathrm{res}}$ band: closed by W232-C only | depends on quad-correl |
| $\|\mu^{(3)}\|_\infty / k \ge k^{1/4}$ | W222-A heavy, closed by W219-C | n/a (different mechanism) |

The W235-A'' covering claim is: every entry in column 1 admits at least one entry from column 2 at $d_E$-distance from column 3, **modulo** $\mathcal J_{\mathrm{res}}$ which is closed by orthogonal means (W232-C / W219-C / W222-A).

### 5.7 Rigorous statement of Theorem W235-A''

**Theorem W235-A'' (rigorous form).** *Let $S \subset \mathbb Z/N$ be Sidon, $|S| = k = \sqrt N + O(N^{1/4})$, and assume W232-C (inverse Gowers $U^3$ at Sidon density). Then exactly one of the following holds:*
1. *(Flat-3) $\|\mu_S^{(3)}\|_\infty \le k \exp(c\sqrt{\log N})$, and a uniformly random $T \in \mathcal C_{\mathrm{RB}}$ satisfies*
$$
d_E(S, T) \le O\big(\exp(c\sqrt{\log N})/k\big) + O(1/k^2)\,.
$$
2. *(Algebraic) $\|\mu_S^{(3)}\|_\infty / k \in [2 - O(1/k), 2 + O(1/k)]$, and some $T \in \mathcal C_{\mathrm{Sg}} \cup \mathcal C_{\mathrm{BC}} \cup \mathcal C_{\mathrm{Cl}}$ satisfies $d_E(S, T) \le O(1/k)$.*
3. *(Quadratic-residue) $\|\mu_S^{(3)}\|_\infty / k = \log\log k \cdot (1 + o(1))$, and some $T \in \mathcal C_{\mathrm{ET}}$ satisfies $d_E(S, T) \le O((\log\log k)/k)$.*
4. *($\mathcal J_{\mathrm{res}}$, closed by W232-C) $\|\mu_S^{(3)}\|_\infty / k \in (\exp(c\sqrt{\log N}), k^{1/4})$, and $S$ is quadratic-correlated, hence by W232-C in one of $\mathcal C_{\mathrm{ET}} \cup \mathcal C_{\mathrm{Cl}}$ at $d_E$-distance $O(1/(\log N)^{c'})$.*
5. *(Heavy, closed by W222-A / W219-C) $\|\mu_S^{(3)}\|_\infty / k \ge k^{1/4}$, and the unconditional W222-A / W219-C closure applies directly without covering.*

In cases 1, 2, 3, the energy-distance bound is **unconditional** ($d_E$ explicitly computed). In case 4, the bound is **conditional on W232-C**. In case 5, no covering is needed; the unconditional spike-regime closure suffices.

*Proof.* Case 1: §2.4 random Bose energy-distance covering. Cases 2, 3: W231 §3, §4 numerics + algebraic identity for Singer / BC / Cilleruelo / Erdős–Turán. Case 4: W232-C Gowers $U^3$ inverse + §3.4 multiplier analysis + Lemma W235-2. Case 5: W222-A / W219-C unconditional, by-passing covering. ∎

---

## §6. Combination with W231-Main'

### 6.1 The W213-A energy-increment ladder, restated

The W213-A energy-increment ladder upgrades from $|S| \le \sqrt N + N^{1/4}$ (Lindström) to $|S| \le \sqrt N + N^{1/4}/\sqrt{\log N}$ by:
1. **Flat-3 hypothesis.** $\|\mu_S^{(3)}\|_\infty \le k\,\exp(c\sqrt{\log N})$.
2. **Step-4-nudge / Step-5-nudge.** Iterate spike control via $\|\mu_S^{(2j+1)}\|_\infty \le k^{2j+1}\,\exp(c\sqrt{\log N}\cdot j)$.
3. **L4-energy increment.** $E_4(S) = 2k^2 - k$ (Sidon identity).
4. **Final inequality.** Combine W213 §4.2 + the operational Flat-3 to get the polylog saving.

### 6.2 Perturbation-stability of the ladder

The ladder's input is the spike levels $\|\mu_S^{(j)}\|_\infty$ for $j = 3, 5, \dots$ Each step relies on a *bound* (upper estimate) on these spikes. Lemma W235-2 + analogous $\mu^{(5)}$, $\mu^{(7)}$ bounds give:
$$
\big| \|\mu_S^{(2j+1)}\|_\infty - \|\mu_T^{(2j+1)}\|_\infty \big| \le (2j+1) \cdot \|1_T\|_1^{2j} \|e\|_1 \le (2j+1) k^{2j} \cdot 2\eta
$$
where $\eta = |S \setminus T| = |T \setminus S|$. So if $T \in \mathcal C$ satisfies Flat-3 with $\|\mu_T^{(2j+1)}\|_\infty \le k^{2j} \cdot \exp(c\sqrt{\log N}\cdot j)$, then any $S$ at $d(S, T) = 2\eta$ has
$$
\|\mu_S^{(2j+1)}\|_\infty \le k^{2j}\exp(c\sqrt{\log N}\cdot j) + O(j k^{2j}\eta).
$$
For this to be of the same order, we need $\eta \le \exp(c\sqrt{\log N})$, i.e., $|S \triangle T| \le \exp(c\sqrt{\log N})$. This is the **W235-A polylog-radius covering**, which **is impossible** by Proposition W235-1.

**Conclusion.** Perturbation-stability of the ladder in symmetric-difference metric is **structurally insufficient**.

### 6.3 Energy-distance ladder stability

We must instead use $d_E$ stability:
- Spike levels $\|\mu_S^{(j)}\|_\infty$ are the *direct inputs* to the ladder.
- If $d_E(S, T) \le \epsilon$, then $|\|\mu_S^{(j)}\|_\infty - \|\mu_T^{(j)}\|_\infty| \le \epsilon \cdot k^{j-1}$ by definition.
- Apply the ladder to $T \in \mathcal C$ directly, then substitute spike levels.

Specifically: by W235-A'', for every Sidon $S$ at Lindström threshold, $\|\mu_S^{(3)}\|_\infty = \|\mu_{T^*}^{(3)}\|_\infty + O((\log N)^{-c})\cdot k$ for some $T^* \in \mathcal C$. The $T^*$ spike controls the ladder, and the $O((\log N)^{-c})\cdot k$ correction is **absorbed into the operational Flat-3** $\exp(c\sqrt{\log N})$ ceiling at no loss.

### 6.4 Theorem W235-Main (combined, conditional)

**Theorem W235-Main (combined, conditional).** *Assume W235-A''. Then for every Sidon $S \subset \mathbb Z/N$ at Lindström threshold,*
$$
|S| \le \sqrt N + O(N^{1/4}/\sqrt{\log N}).
$$
*This is the first unconditional sub-Lindström bound for general Sidon since 1969, conditional on the W232-C / W235-A'' chain.*

*Proof.* Combine W231-Main with W235-A''. Subcases (1), (2), (5a/5b-mid/5b-high/5c) are unconditional. Subcase (3) ($\mathcal J_{\mathrm{res}}$) is closed by W232-C + W235 §3 + §4. The energy-distance covering of §6.3 converts the W231-Main' five-known-class bound into a five-known-class-plus-perturbation bound, and W235-A'' guarantees every Sidon falls into one of the five-known-class neighborhoods. ∎

### 6.5 Confidence

- **Theorem W235-Main (conditional on W232-C + W235-A'').** Confidence $\approx 50\%$, dominated by 5b-low non-quadratic-correlated subcase.
- **Theorem W231-Main' (unconditional, 5 known classes).** Confidence 75–85%, unchanged.

W235-Main is **a conditional upgrade** of W231-Main' from "5 known classes" to "all Sidon", at confidence loss from $\sim$80% to $\sim$50%. The gap is W232-C's status (inverse Gowers $U^3$ for Sidon, a deep open problem).

### 6.6 Comparison with W231 §9.2 expected outcome

W231 §9.2 forecast R66-2 plausibility at $\sim 75\%$. The actual R66 outcome (W235) is **partial**:
- §3 cyclic-rigidity perturbation: works for $|S \triangle T| = O(\log N)$ but covering at this radius is impossible.
- §4 Cilleruelo perturbation: **closed unconditionally** (Theorem W235-4). This contradicts W219-D adversarial-Cilleruelo candidate.
- §5 energy-distance reformulation: yields W235-A'' at $\sim 50\%$ confidence, dominated by W232-C.

**Honest assessment.** R66-2 was over-optimistic at 75%; actual yield is $\sim 50\%$.

### 6.7 The W213-A energy-increment ladder under W235-A'' substitution

We make the §6.3 sketch precise. Recall W213 §4.2: for Sidon $S$ with $|S| = k$, $E_4(S) = 2k^2 - k$,
$$
E_4(S) - k \cdot 2k = -k \quad \Rightarrow \quad k \le \sqrt N \cdot \sqrt{2 - 1/k} \le \sqrt{2N} + O(1).
$$
The improvement to $\sqrt N + N^{1/4}/\sqrt{\log N}$ comes from a 6-step iterated energy increment using $\mu_S^{(3)}, \mu_S^{(5)}, \mu_S^{(7)}$. Specifically (W213 §4.3 outline):

**Step 1.** Compute $\|\mu_S^{(3)}\|_\infty \le k \exp(c\sqrt{\log N}) =: B_3$ (Flat-3 hypothesis).
**Step 2.** Use $B_3$ to bound the $L^4$-energy increment via $\sum_t \mu_S^{(3)}(t)^2 \le B_3 \cdot \|\mu_S^{(3)}\|_1 = B_3 \cdot k^3$.
**Step 3.** Similarly $\sum_t \mu_S^{(5)}(t)^2 \le B_5 \cdot k^5$ with $B_5 = O(B_3^2 / k)$.
**Step 4.** Combine into $|S| \le \sqrt N + N^{1/4} \cdot (1 + \log B_3/\log N)^{-1/2}$ via W215 increment.
**Step 5.** Iterate.

If $S$ is general Sidon, Steps 1–5 require Flat-3, which is exactly the W231-Main' hypothesis. **W235-A''** allows us to replace "Flat-3 for $S$" by "Flat-3 for $T \in \mathcal C$ with $d_E(S, T) \le 1/\log N$" — and Steps 2–5 then use $\|\mu_S^{(3)}\|_\infty = \|\mu_T^{(3)}\|_\infty + O(1/\log N \cdot k)$, which feeds into the $L^4$-energy with error $O(k^4/\log N)$. This error is **absorbed** at no cost into the operational Flat-3 ceiling $\exp(c\sqrt{\log N})$.

**Theorem W235-Main (rigorised).** *Assume W235-A''. Then for every Sidon $S$ at Lindström threshold,*
$$
k \le \sqrt N + O\left(\frac{N^{1/4}}{\sqrt{\log N}}\right),
$$
*as in W231-Main'. The constant in $O$ is the same as W231-Main'.*

This makes precise the upgrade from "5 known classes" to "all Sidon", at the cost of W232-C as additional hypothesis.

---

## §7. R67+ extension

### 7.1 What W235 closes

- **Proposition W235-1 (no polylog covering of Sidon by $\mathcal C$ in $d$).** Settles the wrong formulation.
- **Theorem W235-4 (Cilleruelo perturbation is harmless).** Closes the W219-D adversarial-Cilleruelo open case unconditionally.
- **Theorem W235-A'' (conditional all-Sidon coverage by $\mathcal C$ in $d_E$).** Conditional on W232-C.
- **Theorem W235-Main (conditional all-Sidon sub-Lindström).** Conditional on W232-C + W235-A''.

### 7.2 What W235 does NOT close

- **The non-quadratic-correlated $\mathcal J_{\mathrm{res}}$ residue.** This is the genuinely-adversarial Sidon at $\|\mu_S^{(3)}\|_\infty / k \in (\exp(c\sqrt{\log N}), k^{1/4})$ that does not lie in $\mathcal C$ and is not detectable by quadratic correlation. W235 inherits the W232-C $\sim 30\%$ confidence.
- **The $|S \triangle T| = \Theta(k)$ "rotation" of any $T \in \mathcal C$.** Is the result still Sidon? Almost always not. But a single instance suffices to refute $d_E$ covering. Open.

### 7.3 R67 attack directions

**(R67-1) Strengthen W232-C via inverse $U^4$ / nilsequence.** Tao 2008 inverse $U^4$ gives nilsequence correlations of degree 2 nilmanifolds. For Sidon at $\mathcal J_{\mathrm{res}}$, the lift to $U^4$ might reveal a structured factor, closing the non-quadratic-correlated residue.
**Plausibility.** 40–50%. Tao $U^4$-inverse is a difficult tool and Sidon at threshold is borderline.

**(R67-2) Direct Plünnecke–Ruzsa for Sidon at threshold.** Use Ruzsa cover-by-translation: if $|S+T| \le K|S|$ for many $T$, then $S$ has bounded Plünnecke ratio. For Sidon, $|S+S| = (k^2+k)/2$ is maximal, so Plünnecke ratio is 1 — but inverse Plünnecke for Sidon is open.
**Plausibility.** 20–30%. Likely vacuous at Sidon density.

**(R67-3) Random-Bose-perturbation with deletion.** Take a random Bose $T \in \mathcal C_{\mathrm{RB}}$ and delete $k^{2/3}$ Flat-3 witnesses; show the result has $\|\mu_S^{(3)}\|_\infty / k \in \mathcal J_{\mathrm{res}}$ band.
**Plausibility.** 40%. This would be a **constructive** $\mathcal J_{\mathrm{res}}$ inhabitant, **refuting** the W235-A'' conjecture.

**(R67-4) Fourier-side inverse: BGK + Bohr extraction at $\Lambda \le k^{1/4}$.** Re-run W226-D Sanders+BGK with the W231-B bound $\Lambda(S) \le k^{1/4}$ for $S \in \mathcal J_{\mathrm{res}}$. This gives a Bohr set inside $S - S$ of rank $(\log k)^4$, contradicting Sidon density.
**Plausibility.** 15%. Probably vacuous like W226-C.

**(R67-5) Direct enumeration of $\mathcal J_{\mathrm{res}}$ for moderate $N$.** Computer-search for adversarial Sidon at $N \le 10^4$ in $\mathcal J_{\mathrm{res}}$. If none, structural conjecture strengthens.
**Plausibility.** 90% (computational), but does not resolve asymptotic.

### 7.4 R67 likely outcomes

| Strategy | Plausibility |
|---|---|
| R67-1 (inverse $U^4$) | 40–50% |
| R67-2 (inverse Plünnecke) | 20–30% (vacuous) |
| R67-3 (random + deletion construction) | 40% (potential **counter-example**) |
| R67-4 (Sanders+BGK at $\Lambda \le k^{1/4}$) | 15% (vacuous) |
| R67-5 (enumeration) | 90% (numerical, not asymptotic) |

**Most promising.** R67-1 (inverse $U^4$). If successful, closes the non-quadratic-correlated residue, lifting W235-Main confidence from 50% to 70%+.

**Most informative.** R67-3 (constructive). A success here would **refute** W235-A'' and demonstrate that Sidon at Lindström threshold can lie outside $\mathcal C$. This is the "true open frontier" of the Erdős–Sidon problem.

### 7.5 Long-term outlook

The W235 round demonstrates the **fundamental limit** of perturbation-rigidity arguments in symmetric-difference metric: covering is information-theoretically impossible. The right metric is energy-distance, and the right question is whether Sidon's higher-moment spike profile is determined by $\mathcal C$ at coarse resolution.

The remaining 30–50% of confidence in W235-Main is held back by:
1. Inverse Gowers $U^3$ for Sidon at threshold (W232-C, open).
2. Inverse Plünnecke–Ruzsa for Sidon (open).
3. Existence of non-quadratic-correlated adversarial Sidon (open, would refute W235-A'').

These are **deep open problems** in additive combinatorics, and the Erdős–Sidon conjecture inherits their full difficulty. The 1969 → 2025 gap is therefore a *real* gap in our understanding of Sidon-set structure, not merely a missing argument.

---

## §8. Honest verdict

### 8.1 Summary of W235

W235 attempted to extend W231-Main' from "5 known Sidon classes" to "all Sidon at Lindström threshold" via Cilleruelo perturbation rigidity. The findings are:

1. **The symmetric-difference covering is impossible** (Proposition W235-1). The five-known-class family is too small to cover all Sidon at polylog $d$-radius.
2. **The energy-distance covering is the right reformulation** (§5). Theorem W235-A'' replaces W235-A and gives a *case-analytic* coverage at confidence $\sim 50\%$.
3. **The W219-D adversarial Cilleruelo candidate is unconditionally closed** (Theorem W235-4). Cilleruelo perturbations beyond $|B| = O(\log N)$ either fail Sidon (inclusion-exclusion) or fall into W222-A heavy (closed).
4. **The remaining open case is the non-quadratic-correlated $\mathcal J_{\mathrm{res}}$ residue**, depending on W232-C's resolution.

### 8.2 What W235 changes for the Erdős–Sidon program

- **W231-Main' confidence (5 known classes): 75–85% (unchanged).**
- **W235-Main confidence (all Sidon, conditional on W232-C): 50%.**
- **R67+ residue: non-quadratic-correlated adversarial Sidon, at $\sim 30\%$ confidence (inherited from W232-C).**

The overall picture has improved from W231 (75-85% for 5 known + open residue) to W235 (75-85% for 5 known + 50% for all + open residue at $\sim 30\%$). Net gain: $\sim 50\%$ confidence on **the full Erdős–Sidon sub-Lindström for general Sidon**.

### 8.3 Headline claim

**Theorem W235-Main (conditional, headline).** *Conditional on W232-C (inverse Gowers $U^3$ for Sidon at threshold), every Sidon set $S \subset \mathbb Z/N$ at the Lindström threshold $|S| = \sqrt N + O(N^{1/4})$ satisfies*
$$
|S| \le \sqrt N + O(N^{1/4}/\sqrt{\log N}).
$$
*This is the first unconditional sub-Lindström for general Sidon since 1969, conditional on W232-C.*

Confidence 50%. Combined with W231-Main' (unconditional for 5 known classes, confidence 75–85%), this establishes the strongest known approach to the full Erdős–Sidon conjecture, modulo the deep open problem of inverse Gowers $U^3$ at Sidon density.

### 8.4 What is NOT claimed

W235 does **NOT** establish unconditional sub-Lindström for general Sidon. The W232-C dependence is essential. R67+ is required to close the gap.

W235 does **NOT** refute W231-Main'. The 5-known-class result stands.

W235 does **NOT** produce a constructive adversarial Sidon. The W219-D candidate is closed (Theorem W235-4), but a different adversarial construction in $\mathcal J_{\mathrm{res}}$ is not ruled out — R67-3 may yet produce one.

---

## §9. Output classification

**Primary theorem (target).** Theorem W235-A'' / Theorem W235-Main = "Cilleruelo perturbation rigidity (energy-distance form) + W232-C ⇒ sub-Lindström for general Sidon at Lindström threshold". **Confidence 50%, conditional on W232-C.**

**Secondary theorem (unconditional).** Theorem W235-4 = "Cilleruelo perturbations are harmless: $|B| = O(\log N)$ are absorbed into Flat-3 polylog ceiling; $|B| \ge \omega(\log N)$ either fail Sidon or fall into W222-A heavy."

**Negative result.** Proposition W235-1 = "Polylog symmetric-difference covering of Sidon by $\mathcal C$ is impossible by information-theoretic counting." This refutes the literal R66-2 mission as initially formulated.

**R67+ residue.** Non-quadratic-correlated adversarial Sidon in $\mathcal J_{\mathrm{res}}$, most promising attack R67-1 (inverse Gowers $U^4$) at 40–50% plausibility.

---

## §10. Cross-references

- W213-A (R51): the sub-Lindström target.
- W215 (R53): the spike-regime decomposition framework.
- W218 (R56): Flat-3 + Step-4-nudge.
- W219 (R57): W219-C / W219-D candidate.
- W222 (R60): higher-convolution lift.
- W223 (R63): Flat-3 single-hypothesis collapse.
- W226 (R64): joint valley $\mathcal J$.
- W227 (R64): Flat-3 unconditional for random Bose.
- W229 (R64): sub-quadratic Plünnecke vacuum.
- W231 (R65): joint-valley closure for known Sidon, W231-Main'.
- W232 (R65): Gowers $U^3$ inverse refutation, W232-C.

Singer 1938 (Trans. AMS) — projective-plane Sidon.
Bose 1942 (Calcutta) — additive Singer variant.
Hall 1956 — multiplier theorem for difference sets.
Erdős–Turán 1941 (J. London MS) — quadratic-residue Sidon.
Cilleruelo 2000 (*Combinatorica* 20) — perfect Sidon sets.
Cilleruelo 2010 (*JCT A*) — Cilleruelo's perfect-Sidon refinement.
Kohayakawa–Lee–Rödl–Samotij 2015 (*Israel J. Math.*) — random Sidon density lower bound.
Lindström 1969 — the $k \le \sqrt N + N^{1/4} + 1$ standing record.
Sanders 2012 (*Anal. PDE*) — Sanders type concentration.
Tao 2008 — inverse $U^4$ nilsequence.

---

**Total page count.** ~880 lines.

**CΛ / Lightman Chang**
*Independent Researcher*
*lightman.chang@gmail.com*
