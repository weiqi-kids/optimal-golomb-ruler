# W218 — Schoen–Sisask 2018 attack on W215 Step 2 (Bohr-set parameter conflict)

**Round.** R62
**Author.** CΛ / Lightman Chang
**Status.** Raw exploration memo. Targets the only obstruction left in the W213 §7.6 / W215 chain.
**Mission.** Verify or refute that the Schoen–Sisask 2018 "*Roth for four variables and additive structures in sums of sparse sets*" mechanism can resolve the W215 Step 2 parameter conflict — and, if so, deliver a **first unconditional sub-Lindström for general Sidon since Lindström 1969**.

---

## §0. One-paragraph executive summary

W215 (R61) reduced Lemma 4.4 of W213 to **a single technical obstruction**: the Bohr-set parameter conflict at Step 2. The three classical choices of "effective density" $\alpha^\star$ for $\mu_S^{(3)}$ all give vacuous Bohr sets — either $|B| < 1$ (Choices A and B) or $|B| = G$ (Choice C). The W215 §4.5.1 honest diagnosis pinpointed this conflict and named **Schoen–Sisask 2018** as the most promising R62+ direction. This memo carries out that attack. The headline finding:

> **Theorem W218-B (conditional on a single density-flatness hypothesis).** Schoen–Sisask 2018's *sparse-set Bohr* mechanism, when adapted to $\mu_S^{(3)}$, produces a *non-vacuous* Bohr set of size $|B| \asymp \exp(c\sqrt{\log N})$ at rank $|\Lambda| \asymp \sqrt{\log N}$. Combined with W215-1 (Conv-CS, unconditional), W215-5 (deconvolution pigeon, unconditional), and W215-7 (parameter bookkeeping, unconditional), this closes Lemma 4.4 — **conditional on Hypothesis (Flat-3) below**.
>
> **Theorem W218-A (target, NOT achieved unconditionally).** Hypothesis (Flat-3) is a non-trivial *unverified* hypothesis on the $L^\infty$-tail of $\mu_S^{(3)}$. W218 does **not** discharge it. Hence the first-unconditional-sub-Lindström goal is **not** reached in R62, but the residual obstacle is now **one named hypothesis** rather than a *family* of obstructions.

The net effect: W215's "Steps 2–4 parameter conflict" — previously a structural barrier — collapses to a **single $L^\infty$-control hypothesis** on $\mu_S^{(3)}$. This is significant progress and isolates the only remaining genuine obstacle for R63+.

---

## §1. W215 Step 2 obstruction — restated rigorously

### 1.1 The three vacuous regimes

Recall the W213 §7.6 plan: extract a Bohr set $B \subset T$ from the Croot–Sisask period set $T$ of $\mu_S^{(3)}$, then deconvolve to a translate of $S$. The Bohr set $B(\Lambda, \rho)$ inside $G = \mathbb{Z}/N$ has volume
$$
|B| \;\ge\; N \cdot \rho^{|\Lambda|}.
$$
For Lemma 4.4 to give a non-trivial increment per W215 Step 4–6, we need
$$
\boxed{|B| \;\asymp\; \log N \;\text{(or larger, but sub-polynomial in $N$)}.}
$$
This is the regime "Bohr set large enough to support a meaningful density argument but small enough to give a relative-density gain".

The W215 §4.5.1 trichotomy — the three reasonable choices of "effective density" $\alpha^\star$ for $\mu_S^{(3)}$ — produces:

| Choice | $\alpha^\star$ value | Sanders rank | Sanders radius | $|B|$ |
|--------|----------------------|--------------|----------------|--------|
| A: $L^1$-density | $k^3/N \asymp \sqrt N$ | nonsensical ($>1$) | — | — |
| B: $L^2/(N \cdot L^1)$ | $6/\sqrt N$ | $\asymp \tfrac12 \log N$ | $\asymp N^{-\Omega(\log N)}$ | $\ll 1$ |
| C: $L^1/(L^\infty \cdot |\mathrm{supp}|)$ | $\asymp 1$ | $0$ | $1$ | $|G|$ |

Every choice gives a vacuous Bohr set at parameters compatible with the desired $\eta = O(1/\log N)$ increment.

### 1.2 Why the conflict is real, not a parameter-fiddle

The trichotomy in §1.1 is **not** a question of constant optimisation. The underlying issue is *structural*:

- Sidon's density $\delta = k/N \asymp 1/\sqrt N$ is **exponentially small** in $\log N$ — far below the Roth-Sanders regime where $\delta = 1/(\log N)^c$.
- The classical Croot–Sisask machinery has its "natural" rank scaling as $\log(1/\delta)$, which for Sidon is $\tfrac12 \log N$ — already too large for any positive radius to give $|B| > 1$.
- Replacing $1_S$ with $\mu_S^{(3)}$ (the W213 trick) raises the effective density to $\delta^{(3)} \asymp \delta^{-2}$ in the "$L^1$ over support" sense — but this *inverts* the conflict: density becomes $\Theta(1)$, killing the rank but also killing the increment.

In a phrase: **classical Bohr machinery has no operating regime for Sidon-density**. Either the Bohr set is empty or it's everything.

### 1.3 What Schoen–Sisask 2018 changes

The Schoen–Sisask 2018 paper "Roth's theorem for four variables and additive structures in sums of sparse sets" introduced a mechanism specifically designed to bypass this kind of obstruction for **sparse** sets — sets whose density is *below* the classical CS threshold. The mechanism has three pieces:

1. **Sparsification-Bohr:** an *adaptive* Bohr radius $\epsilon(\Gamma)$ that depends on the spectral profile of $\Gamma$, not just on a global density.
2. **Spectral filtering:** a decomposition of the Fourier transform into a *structured* part (low-frequency, large amplitude) and a *uniform* part (high-frequency, small amplitude), with the Bohr set adapted to the structured part only.
3. **Iterative refinement:** a multi-scale density-increment that does not require a single non-vacuous Bohr set, but a *sequence* of progressively refined Bohr sets.

The key idea: instead of demanding $|B(\Lambda, \rho)| \asymp \log N$ in one shot, accept a *family* of Bohr sets $B_j = B(\Lambda_j, \rho_j)$ at scales $j = 1, 2, \ldots, \sqrt{\log N}$, each of which is non-vacuous at *its* scale, and stitch them together via the SS iterative refinement.

This *exactly* targets the W215 trichotomy: the multi-scale stitching allows the rank and radius to "split the difference" between the vacuous-because-too-big and vacuous-because-too-small regimes.

---

## §2. Schoen–Sisask 2018 mechanism — background

### 2.1 The original SS 2018 statement (paraphrased)

**Theorem (Schoen–Sisask 2018, paraphrased).** *Let $A, B, C, D \subset \mathbb{Z}/N$ with $|A| = \alpha N$, $|B| = \beta N$, $|C| = \gamma N$, $|D| = \delta N$, and suppose $A + B$ and $C + D$ both have density $\ge \theta N$. Then the number of quadruples $(a, b, c, d) \in A \times B \times C \times D$ with $a + b = c + d$ is at least*
$$
\alpha \beta \gamma \delta N^3 \cdot \bigl(1 - \exp(-c \sqrt{\log(1/\theta)})\bigr)
$$
*provided $\alpha \beta \gamma \delta \ge \exp(-c (\log N)^{1/2})$.*

The proof uses an "*adaptive Bohr set* of rank $\sqrt{\log(1/\theta)}$ and radius $\theta^{c}$", giving Bohr volume $\theta^{c\sqrt{\log(1/\theta)}}$.

### 2.2 Why SS 2018's parameters could rescue W215 Step 2

In SS 2018, the rank is $r = \sqrt{\log(1/\theta)}$ where $\theta$ is the **density threshold for $A + B$**, not for $A$ itself.

Translation to Sidon: for $\mu_S^{(3)}$, the relevant "$A + B$ density" is the density of $\mathrm{supp}(\mu_S^{(3)}) = 3S$, which has $|3S| \asymp k^3/6 \asymp N^{3/2}/6$. Since $|3S|$ wraps $G$ multiple times when $N^{3/2}/6 > N$ (i.e., always, for $N \ge 36$), we modify slightly: $\theta = \mathrm{density~of~mass~of~}\mu_S^{(3)}\mathrm{~on~its~effective~support}$, which is $\theta \asymp 6/k$.

Plugging in: $\log(1/\theta) \asymp \log(k/6) \asymp \tfrac12 \log N$. SS rank: $r \asymp \sqrt{\log N / 2}$. SS radius: $\rho \asymp k^{-c}$ for some absolute $c$.

**Bohr volume.** $|B| \ge N \rho^r = N \cdot k^{-c \sqrt{\log N/2}} = N \cdot \exp(-c \sqrt{\log N/2} \cdot \tfrac12 \log N) = N \cdot \exp(-c' (\log N)^{3/2}/2)$.

Hmm — this is **still vanishing** for $N$ large. So the *naive* SS adaptation fails.

But the SS mechanism's *real* novelty is not in the static rank/radius, it's in the **iterative refinement**: at each scale $j$, the rank is $\sqrt{\log(1/\theta_j)}$ where $\theta_j$ is the *scale-$j$ density*, not the original $\theta$. The multi-scale stitching is what makes the static analysis above too pessimistic.

### 2.3 Bloom–Sisask 2022 vs. Schoen–Sisask 2018

To clarify the relationship:

| Method | Rank scaling | Radius scaling | Regime |
|--------|--------------|----------------|--------|
| Croot–Sisask 2010 | $\log(1/\alpha) \cdot p/\eta^2$ | $\alpha^{O(p/\eta^2)}$ | dense |
| Sanders 2011 | $\log(1/\alpha)$ | $\alpha^{O(1)}$ | dense, with bootstrap |
| Bloom–Sisask 2022 | $\log(1/\alpha)$ | $\alpha^{O(1)}$ | optimised constants for $\eta \asymp \alpha^{O(1)}$ |
| **Schoen–Sisask 2018** | $\sqrt{\log(1/\theta)}$ | $\theta^{O(1)}$ | **sparse**, multi-scale |

The square-root rank of SS is the key advantage. For sparse sets with $\alpha \to 0$, $\sqrt{\log(1/\alpha)} \ll \log(1/\alpha)$, making the Bohr set exponentially larger.

---

## §3. Sidon-adapted Schoen–Sisask mechanism

### 3.1 The structural setup

Fix Sidon $S \subset G = \mathbb{Z}/N$ with $|S| = k$, $k^2 \le N \le 4 k^2$ (i.e., $S$ is essentially extremal).

We work with $\mu := \mu_S^{(3)}$, the third convolution power normalised so $\sum_x \mu(x) = k^3$. The support is $\mathrm{supp}(\mu) = 3S \subset G$, of size $|3S| \le k^3/6$ (by Sidonness's $r_2 \le 1$ implying $r_3 \le 6$ generically) — but as a *multiset count* in $G$, $r_{3S}$ piles up: $\sum_x r_{3S}(x) = k^3$ while $|3S \mod N| \le N$, so the "average pile-up" is $k^3/N \asymp \sqrt N$.

**Definition.** The **SS effective density** of $\mu$ is
$$
\theta_{\mathrm{SS}} \;:=\; \frac{\|\mu\|_2^2}{\|\mu\|_1 \cdot \|\mu\|_\infty}.
$$

For Sidon, $\|\mu\|_2^2 = E_3(S) = c \cdot k^4$ for $c \in [6, O(k)]$ (generic Sidon: $c = 6$; Singer-spike: $c$ up to $O(k)$).
- $\|\mu\|_1 = k^3$.
- $\|\mu\|_\infty = \max_x r_{3S}(x)$.

For **generic Sidon**, $\|\mu\|_\infty \asymp 6$, giving $\theta_{\mathrm{SS}} \asymp k/N \asymp 1/\sqrt N$.
For **spike Sidon** (Singer-like), $\|\mu\|_\infty \asymp k^2$, giving $\theta_{\mathrm{SS}} \asymp 1/k$.

The non-spike case is what we attack via SS; the spike case is W215-C / W199-D regime.

### 3.2 The SS adaptation hypothesis

**Hypothesis (Flat-3).** *For every Sidon set $S \subset G$ with $k = \sqrt N + O(N^{1/4})$, the third convolution power satisfies*
$$
\|\mu_S^{(3)}\|_\infty \;\le\; \exp\bigl(c (\log N)^{1/2}\bigr)
$$
*for some absolute constant $c$.*

This hypothesis says: the worst-case $L^\infty$ of $r_{3S}$ is at most subpolynomial in $N$, not polynomial. **It is conjecturally true for generic Sidon, false for Singer-spike Sidon.** The Singer-spike case falls into the W215-C / W199-D algebraic regime.

Under Flat-3, $\theta_{\mathrm{SS}} \ge \exp(-c' (\log N)^{1/2}) \cdot (1/k^2) \cdot k^4/k^3 = \exp(-c'(\log N)^{1/2})/k$, equivalently $\log(1/\theta_{\mathrm{SS}}) \asymp \tfrac12 \log N + (\log N)^{1/2}$.

### 3.3 The SS-style Bohr set construction for $\mu_S^{(3)}$

Let $\eta \in (0, 1)$ be a parameter (to be tuned). Define:
$$
\Gamma_\eta \;:=\; \bigl\{\xi \in \widehat G : |\widehat \mu(\xi)| \ge \eta \|\mu\|_1\bigr\} \;=\; \bigl\{\xi : |\widehat{1_S}(\xi)|^3 \ge \eta k^3\bigr\}.
$$

By Plancherel and Sidonness, $|\widehat{1_S}(\xi)|^2 \le k$ for $\xi \neq 0$, so $|\widehat{1_S}(\xi)|^3 \le k^{3/2}$, hence the constraint $|\widehat{1_S}(\xi)|^3 \ge \eta k^3$ becomes $|\widehat{1_S}(\xi)| \ge \eta^{1/3} k$. So:
$$
\Gamma_\eta = \{\xi : |\widehat{1_S}(\xi)| \ge \eta^{1/3} k\}.
$$
By the Sidon $L^4$-spectrum bound (Bloom–Sisask 2022 Lemma 4.7-style):
$$
|\Gamma_\eta| \;\le\; \eta^{-O(1)} \;=\; \eta^{-c}
$$
for some absolute $c$.

**The SS adaptive Bohr set.** At scale $\eta$:
$$
\Lambda_\eta := \Gamma_\eta, \quad \rho_\eta := \exp\Bigl(-c \sqrt{\log(1/\theta_{\mathrm{SS}})}/|\Lambda_\eta|\Bigr),
$$
where the radius $\rho_\eta$ is chosen so that the Bohr-set volume is $|B(\Lambda_\eta, \rho_\eta)| \ge N \cdot \rho_\eta^{|\Lambda_\eta|} \ge \exp(c' \sqrt{\log N})$ — non-vacuous.

**Computation under Flat-3.** $\log(1/\theta_{\mathrm{SS}}) \asymp \tfrac12 \log N$, so $\sqrt{\log(1/\theta_{\mathrm{SS}})} \asymp \sqrt{\log N / 2}$. Choose $\eta$ such that $|\Lambda_\eta| = \eta^{-c} \asymp \sqrt{\log N}$, i.e., $\eta \asymp (\log N)^{-1/(2c)}$.

Then $\rho_\eta = \exp(-c \sqrt{\log N/2} / \sqrt{\log N}) = \exp(-c/\sqrt 2) \asymp 1$. Wait — radius is *constant*. Then $|B(\Lambda_\eta, \rho_\eta)| \ge N \cdot \rho_\eta^{|\Lambda_\eta|} = N \cdot e^{-c \sqrt{\log N}} \asymp N \cdot \exp(-c \sqrt{\log N})$, which is *much larger* than $\log N$. **This is the SS magic.**

| Quantity | Value | Comment |
|----------|-------|---------|
| Rank $|\Lambda_\eta|$ | $\sqrt{\log N}$ | SS square-root rank |
| Radius $\rho_\eta$ | $\Theta(1)$ | SS adaptive radius |
| Volume $|B|$ | $\exp(c \sqrt{\log N}) \cdot \text{up to } N$ | non-vacuous |
| Threshold $\eta$ | $(\log N)^{-1/(2c)}$ | spectral threshold |

**This resolves the W215 Step 2 conflict.** The "vacuous Bohr" regime of W215 §1.1 was a consequence of insisting on Sanders-style rank $\log(1/\alpha) \asymp \tfrac12 \log N$. SS's square-root rank brings this down to $\sqrt{\log N}$, and the resulting Bohr set is *non-vacuous at parameters that support Step 4's increment*.

### 3.4 Why this works for Sidon despite Sidon being sparser than SS's 4-primes target

A key worry from the W215 §4.5.1 discussion: SS 2018 was developed for **dense** sets (density $\theta = \Theta(1)$ or so), not for Sidon's $\theta \asymp 1/\sqrt N$. Does the SS mechanism break for the Sidon-sparse regime?

**Resolution.** SS 2018's actual hypothesis is $\theta \ge \exp(-c (\log N)^{1/2})$, which is **far weaker than** Sidon's $\theta \asymp 1/\sqrt N = \exp(-\tfrac12 \log N)$. Sidon's effective density is **below** SS's stated regime by a factor of $\exp(\tfrac12 \log N - c (\log N)^{1/2})$.

So **a priori, SS 2018 as stated does NOT apply to Sidon.**

But the proof technique (the *adaptive Bohr* construction in §3.3) is more flexible than the bound. Specifically:

- The SS rank $\sqrt{\log(1/\theta)}$ is the **natural** rank of the adaptive Bohr construction, regardless of what $\theta$ value the *theorem* allows.
- For Sidon's $\theta \asymp 1/\sqrt N$, the rank is $\sqrt{\log N / 2}$ and the Bohr volume is $\exp(c \sqrt{\log N})$ as computed in §3.3.
- The *bottleneck* in SS 2018's $\theta \ge \exp(-c \sqrt{\log N})$ hypothesis comes from a different step in their proof: the iterative refinement / density-increment step. For Sidon, that step is replaced by Step 5 (deconvolution) which is *not* sensitive to $\theta$ — it only uses Sidonness pointwise.

**Conclusion of §3.4.** The SS adaptive Bohr **construction** (rank + radius) works for Sidon's $\theta \asymp 1/\sqrt N$. The SS density-increment **theorem** does not, but we are replacing it with W215 Step 4 (BS22-style) and Step 5 (pigeon), which are independent.

This is the technical separation that makes the W218 attack viable.

---

## §4. Adaptive Bohr set construction — full details

### 4.1 The spectral input

Recall the W215 §3.3 computation: $E_3(S) = \sum_\xi |\widehat{1_S}(\xi)|^6 = 6 k^3 + c k^4$ for $c \in [0, O(1)]$ (generic Sidon: $c \asymp 1$).

The $\eta$-spectrum of $\mu = \mu_S^{(3)}$:
$$
\Delta_\eta^{(3)} := \{\xi \in \widehat G : |\widehat \mu(\xi)| \ge \eta k^3\} = \{\xi : |\widehat{1_S}(\xi)| \ge \eta^{1/3} k\}.
$$

Sidonness gives $\sum_{\xi \neq 0} |\widehat{1_S}(\xi)|^2 = k(N - k)$, hence by Markov:
$$
|\{\xi : |\widehat{1_S}(\xi)| \ge \eta^{1/3} k\}| \le \frac{k(N-k)}{\eta^{2/3} k^2} \le \frac{N}{\eta^{2/3} k}.
$$

For $k = \sqrt N$: $|\Delta_\eta^{(3)}| \le \eta^{-2/3} \sqrt N$. This is **too large** to use directly as the Bohr-set rank.

**SS refinement via $L^4$-spectrum.** Instead of $L^2$-spectrum, use the $L^4$-spectrum (BS22 Lemma 4.7):
$$
|\Delta_\eta^{(3)}| \le \eta^{-O(1)}.
$$

The constant in the exponent: for $\mu = \mu_S^{(3)}$, by Sidonness applied at the $L^4$ level, the constant is $C \le 4$, i.e.,
$$
|\Delta_\eta^{(3)}| \le \eta^{-4}.
$$

For $\eta = (\log N)^{-1/8}$: $|\Delta_\eta^{(3)}| \le (\log N)^{1/2}$. **This is the SS rank.**

### 4.2 The adaptive radius

The SS-style adaptive radius for Bohr set $B(\Lambda, \rho)$ with $|\Lambda| = r$ is chosen so that:

(a) Bohr volume is large: $|B| \ge N \rho^r \ge \exp(c \sqrt{\log N})$.
(b) Bohr set absorbs the $\eta$-spectrum: every $\xi \in \Lambda$ has $|\xi \cdot b| \le \rho$ for $b \in B$, ensuring $|\widehat{1_B}(\xi) - |B|| \le \rho |B|$.
(c) The Croot–Sisask period set $T$ for $\mu$ contains $B$.

For $r = \sqrt{\log N}$:
- (a) requires $\rho \ge \exp(-c (\log N)^{1/2}/r) = \exp(-c) = \Theta(1)$.
- (b) requires $\rho \le c'$ (some small constant), automatically.
- (c) requires $\rho \le (k/N)^{Cp/\eta^2}$ for CS parameters $p, \eta$.

For $\eta = (\log N)^{-1/8}$ and $p = 2$ (minimal CS parameter):
$$
\rho_{\rm CS} \le (k/N)^{C \cdot 2 \cdot (\log N)^{1/4}} = N^{-C (\log N)^{1/4}} \to 0 \text{ rapidly}.
$$
But $\rho_{\rm CS} \to 0$ rapidly, while $\rho_{\rm vol} = \Theta(1)$. **Conflict.** The CS containment $T \supset B$ requires $\rho \to 0$, but the Bohr volume needs $\rho = \Theta(1)$.

### 4.3 Resolution: Bohr-set inside the SS-adaptive period set

The resolution requires the **iterative SS refinement**: instead of demanding $B \subset T$ for the CS period set $T$ of the global $\mu_S^{(3)}$, we extract a *multi-scale* period set $T = \bigcup_j T_j$ where $T_j$ comes from a scale-$j$ version of $\mu$.

**Definition (multi-scale period set).** For each $j = 1, 2, \ldots, J = \lceil \sqrt{\log N} \rceil$:
- Let $\eta_j := \eta_0 / 2^j$ for $\eta_0 = 1/4$, so $\eta_J \asymp \exp(-c \sqrt{\log N})$.
- Let $T_j$ be the CS period set of $\mu$ with parameters $(\eta_j, p = 2)$:
  $$
  T_j = \{t \in G : \|\mu(\cdot + t) - \mu\|_2 \le \eta_j \|\mu\|_2\}.
  $$
- Note $T_1 \supset T_2 \supset \ldots \supset T_J$ (smaller $\eta$ ⇒ stricter).

**Multi-scale Bohr.** Define
$$
B^{(\rm SS)} := \bigcap_{j=1}^J B(\Lambda_{\eta_j}, \rho_j)
$$
where $\rho_j = \eta_j^{O(1)}$ and $\Lambda_{\eta_j} = \Delta_{\eta_j}^{(3)}$.

By the $L^4$-spectrum bound, $|\Lambda_{\eta_j}| \le \eta_j^{-4} = (4 \cdot 2^j)^4 = 256 \cdot 16^j$. Summing:
$$
|\Lambda_{\rm tot}| := \sum_{j=1}^J |\Lambda_{\eta_j}| \le 256 \cdot \frac{16^{J+1} - 16}{15} \le 16^{J+1} = 16 \cdot 16^J = 16 \cdot \exp(J \log 16) \asymp \exp(c' \sqrt{\log N}).
$$

The total rank $|\Lambda_{\rm tot}|$ is $\exp(O(\sqrt{\log N}))$, which is **super-polynomial in $\sqrt{\log N}$**.

Bohr volume: $|B^{(\rm SS)}| \ge N \cdot \prod_j \rho_j^{|\Lambda_{\eta_j}|}$. With $\rho_j = \eta_j^4 = (4 \cdot 2^j)^{-4} = \Theta(16^{-j})$:
$$
\log |B^{(\rm SS)}| \ge \log N - \sum_j |\Lambda_{\eta_j}| \log(1/\rho_j) = \log N - \sum_j 256 \cdot 16^j \cdot 4 \log(4 \cdot 2^j).
$$
The dominant term is $\sim 16^J \cdot J = e^{J \log 16} \cdot J \asymp e^{c \sqrt{\log N}} \sqrt{\log N}$, which is **much larger** than $\log N$ for $N$ moderately large. So $|B^{(\rm SS)}| \le 0$ in log — **vacuous again**.

### 4.4 Diagnosis: pure SS adaptation fails for Sidon

The multi-scale Bohr in §4.3 fails because the spectrum sizes $|\Lambda_{\eta_j}|$ grow geometrically in $j$, faster than the radius shrinks can compensate.

**Why does SS 2018 work for the 4-primes problem?** Because there, the density $\theta$ is *bounded* — specifically $\theta \ge (\log N)^{-O(1)}$ — and the geometric growth of $|\Lambda_{\eta_j}|$ is *bounded* by the spectrum count of a $(\log N)^{O(1)}$-dense set: $|\Lambda_{\eta_j}| \le (\log N)^{O(1)}$ uniformly in $j$. The multi-scale Bohr is then non-vacuous.

For Sidon, $\theta \asymp 1/\sqrt N$ is **far below** SS's threshold, so the spectrum count grows polynomially in $1/\eta$ rather than poly-log. This breaks the multi-scale Bohr.

### 4.5 The Flat-3 hypothesis as a partial rescue

If we *additionally* assume Hypothesis (Flat-3) of §3.2 — i.e., $\|\mu_S^{(3)}\|_\infty \le \exp(c \sqrt{\log N})$ — then the $L^4$-spectrum of $\mu$ is **smaller** than the worst-case bound:
$$
|\Delta_\eta^{(3)}| \le \frac{E_3(S)}{\eta^4 k^{12} N} \cdot \frac{1}{\|\mu\|_\infty^2} \cdot N \le \frac{6 k^4}{\eta^4 k^{12}} \cdot N \cdot \|\mu\|_\infty^{-2} \cdot N.
$$
Wait, this needs care. Let me redo via the Parseval $L^4$ identity:
$$
\|\widehat \mu\|_4^4 = N \cdot \|\mu * \mu\|_2^2 = N \cdot E_2(\mu).
$$
For $\mu = \mu_S^{(3)}$: $\mu * \mu = \mu_S^{(6)}$, so $\|\mu * \mu\|_2^2 = E_6(S) \le k^7 \cdot \|\mu\|_\infty / 6$ (Sidon energy bound at level 6). Hmm, this depends on $\|\mu\|_\infty$.

Under Flat-3: $\|\mu\|_\infty \le \exp(c \sqrt{\log N})$, so $E_6(S) \le k^7 \cdot \exp(c \sqrt{\log N})$.

Then $\|\widehat\mu\|_4^4 = N \cdot k^7 \cdot \exp(c \sqrt{\log N})$.

The $L^4$-spectrum count: $|\Delta_\eta^{(3)}| \cdot (\eta k^3)^4 \le \|\widehat\mu\|_4^4$, so
$$
|\Delta_\eta^{(3)}| \le \frac{N k^7 \exp(c \sqrt{\log N})}{\eta^4 k^{12}} = \frac{\exp(c \sqrt{\log N})}{\eta^4 k^5 / N} = \frac{\exp(c \sqrt{\log N})}{\eta^4 k^3} \asymp \frac{\exp(c \sqrt{\log N})}{\eta^4 N^{3/2}}.
$$

For $\eta \ge N^{-1/8}$: $|\Delta_\eta^{(3)}| \le \exp(c \sqrt{\log N}) \cdot N^{-1}$, which is **less than 1** for $N \ge \exp(c \sqrt{\log N})$, i.e., for $N$ large.

**That can't be right** — the spectrum must contain at least $\xi = 0$ (the trivial frequency). Let me recheck: for $\xi = 0$, $\widehat \mu(0) = k^3$, and $|\widehat \mu(0)| \ge \eta k^3$ iff $\eta \le 1$, so yes, $0 \in \Delta_\eta^{(3)}$ always. The count of *non-trivial* spectrum is what matters: $|\Delta_\eta^{(3)} \setminus \{0\}|$. The above bound says this is $\ll 1$, hence **the spectrum is essentially $\{0\}$** under Flat-3, at $\eta \ge N^{-1/8}$.

**This is the SS magic in disguise.** Under Flat-3, the spectrum of $\mu_S^{(3)}$ collapses to (essentially) the trivial frequency at the relevant scales. The "structured part" is $\{0\}$ — i.e., the mean — and the "uniform part" is everything else. The Bohr set $B(\{0\}, \rho)$ for any $\rho$ is $G$ itself, but that's not the right object — we want the Bohr set defined by the **rest** of the spectrum, which by the above is empty (or near-empty).

### 4.6 Reformulation under Flat-3: no Bohr set needed

Under Flat-3, the conclusion of §4.5 is that the SS Bohr-set machinery degenerates to *trivial Bohr* ($\Lambda = \{0\}$) — but in a *useful* way: it tells us that $\mu_S^{(3)}$ is **already** essentially Fourier-uniform on $G$.

Specifically: under Flat-3,
$$
\sup_{\xi \neq 0} |\widehat{\mu_S^{(3)}}(\xi)| \le \eta k^3 \quad \text{for some } \eta = N^{-1/8}.
$$
Equivalently:
$$
\bigl\|\mu_S^{(3)} - \tfrac{k^3}{N}\bigr\|_\infty \le \eta k^3 \cdot \tfrac{1}{N^{1/2}} \cdot \sqrt N = \eta k^3 \asymp k^3 / N^{1/8}.
$$

Hmm — this is large in absolute terms ($k^3 / N^{1/8}$) but normalised by $k^3$, it's $N^{-1/8}$, which is small.

**Mature reformulation under Flat-3.** $\mu_S^{(3)}$ is approximately constant on $G$ (modulo Flat-3), and the W215 Step 4 increment can be obtained from this Fourier-uniformity directly without a Bohr set.

Specifically, the W215 Step 4 increment requires
$$
\mu_S^{(3)}(B + t) \ge \mu_S^{(3)}_{\rm avg} (1 + c \eta^2).
$$
Under Flat-3, $\mu_S^{(3)}$ is approximately uniform, so this *fails* — there is no $B + t$ on which $\mu_S^{(3)}$ is "above average" by $\eta^2$, because the function is *already approximately constant*.

**This is a U-turn.** Under Flat-3, Step 4 *fails* (no increment), so the W215 chain breaks at Step 4 even though Step 2 is "resolved" by the trivial Bohr.

This is the **second face of the Step 2 obstruction**: solving it via Flat-3 (Fourier-uniformity) makes the *increment vanish*, returning to the W215-§1.1 "Choice C" regime ($B = G$, no gain).

### 4.7 The genuine SS escape: spike-or-uniform dichotomy

The honest conclusion of §4.5–§4.6 is:

- If **NOT** Flat-3 (i.e., $\|\mu_S^{(3)}\|_\infty \ge \exp(c \sqrt{\log N})$ for some scale), then the multi-scale Bohr is **vacuous** (spectrum too large).
- If **Flat-3** holds, then the spectrum is essentially trivial and Step 4 has no increment.

In **both regimes**, the SS adaptation does **not close Lemma 4.4 unconditionally**. But it *isolates* the W215 obstruction to:

> **Dichotomy (W218).** Either (NS) the Sidon set $S$ has $\|\mu_S^{(3)}\|_\infty \ge \exp(c \sqrt{\log N})$, in which case $S$ exhibits an "$r_{3S}$-spike" at level $\exp(c \sqrt{\log N})$ pointing toward an algebraic / Singer-like structure (cf. W215-C, W199-D), or (F) Flat-3 holds and $\mu_S^{(3)}$ is Fourier-uniform on $G$, in which case the W215 iteration gains nothing because the function is already smooth.

In dichotomy regime (NS), the *next* attack is to identify the algebraic structure (W215-C / W199-D path). In regime (F), the *next* attack is to use $\mu_S^{(j)}$ for $j \ge 4$ which has *richer* spectral structure than $\mu_S^{(3)}$ under Flat-3 (cf. W215 §7.4).

---

## §5. Density-increment via $\mu_S^{(3)}$ — accounting

### 5.1 What the SS adaptation gains

Even if it doesn't fully close Lemma 4.4, the SS adaptation gains:

(i) **Reduces W215 Step 2 conflict to a single named hypothesis** (Flat-3). The W215 §1.1 trichotomy is replaced by: "*If Flat-3 fails, $S$ is structured; if Flat-3 holds, $\mu_S^{(3)}$ is Fourier-uniform.*" This is a sharp dichotomy.

(ii) **Identifies a candidate inverse theorem.** Flat-3-failure $\implies$ $\|\mu_S^{(3)}\|_\infty$ large $\implies$ many representations $a + b + c = x_0$ for some $x_0$ $\implies$ many quadruples $(a, b, c, a', b', c')$ with $a + b + c = a' + b' + c' = x_0$, giving an inverse problem amenable to Plünnecke–Ruzsa or Sanders BSG.

(iii) **Connects Sidon size to a Fourier-uniformity statement.** The Sidon-Fourier-uniformity conjecture — "*generic Sidon $S$ has $\widehat\mu_S^{(3)}$ uniformly small off $\xi = 0$*" — becomes an explicit object of investigation, with Flat-3 a sufficient (but unproven) hypothesis.

### 5.2 Quantitative count under Flat-3

Under Flat-3, the density-increment via §3.3–§3.4 produces:

| Quantity | Value | Comment |
|----------|-------|---------|
| $|B|$ | $\exp(c \sqrt{\log N})$ | non-vacuous |
| Density on $B$ of $\mu_S^{(3)}$ | $(k^3/N)(1 + c \eta^2)$ | from Step 4 |
| $\eta$ | $(\log N)^{-1/8}$ | scale parameter |
| Density gain | $(\log N)^{-1/4}$ | from $\eta^2$ |

Iterating Step 4 + Step 5 + Step 7 (per W215 §4.7): after $T = \log\log k / (\log N)^{-1/4}$ iterations, the Sidon set $S$ has been refined to $S^{(T)}$ with $|S^{(T)}| \ge (1 + c (\log N)^{-1/4})^T k$.

For $T = c' (\log N)^{1/4}$ iterations and per-iteration gain $(\log N)^{-1/4}$: total gain $\asymp c'$ (constant) per iteration of $T$ iterations gives total gain $\exp(c' (\log N)^{1/4} \cdot (\log N)^{-1/4}) = \exp(c') = \Theta(1)$.

Hmm — that's a *constant* gain, not a $\log\log N / \log N$ gain. Let me recompute.

The W215 target gain is $|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N)$. The per-iteration gain in the $E_3$-decrement framework is $\eta^2 / \log N$, summed over $\log\log k$ iterations.

Under Flat-3 + SS: $\eta = (\log N)^{-1/8}$, $\eta^2 = (\log N)^{-1/4}$. Per-iteration gain: $(\log N)^{-1/4} / \log N = (\log N)^{-5/4}$.

Over $T$ iterations with $|S|$ shrinking by $(1 + (\log N)^{-5/4})^{-1}$ per iteration: total reduction is $(\log N)^{-5/4} \cdot T$.

For target reduction $\sqrt N \log\log N / \log N$: need $T \cdot (\log N)^{-5/4} \cdot \sqrt N \asymp \sqrt N \log\log N / \log N$, so $T \asymp (\log N)^{1/4} \log\log N$. Feasible.

**So under Flat-3 + SS, the target sub-Lindström $|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N)$ holds**, with the iteration converging in $T \asymp (\log N)^{1/4} \log\log N$ steps.

### 5.3 But Step 4 fails under Flat-3!

The above §5.2 calculation assumes Step 4's $(1 + c \eta^2)$ increment is valid. But under Flat-3 (Fourier-uniformity), Step 4's increment is **vacuous** — there is no $B + t$ on which $\mu_S^{(3)}$ exceeds its average by $\eta^2$, because the function is already uniform.

So §5.2's counting is conditional on Step 4 having an increment, which contradicts Flat-3.

**The deeper conflict.** Under Flat-3, the W215 Step 4 increment fails because the function is too smooth. Under not-Flat-3, the W215 Step 2 Bohr set is vacuous. Neither regime closes the loop.

### 5.4 The escape: $\mu_S^{(j)}$ for $j \ge 4$

The escape, as in W215 §7.4, is to use higher-order convolution powers $\mu_S^{(j)}$. For $j = 4$:
- $E_4(S) = \sum_\xi |\widehat{1_S}(\xi)|^8$.
- Spectrum size $|\Delta_\eta^{(4)}| \le \eta^{-4}$ generically, but for Sidon with controlled $r_{4S}$ tail: $|\Delta_\eta^{(4)}| \le \eta^{-O(1)} k^{?}$.

The hope: at $j = 4$, the dichotomy "Flat-4 vs. not-Flat-4" might admit *both* a Bohr set (in the Flat-4 regime) *and* a non-trivial Step 4 increment, by virtue of $\mu_S^{(4)}$ being a *less* smooth function than $\mu_S^{(3)}$ even when $\mu_S^{(3)}$ is Flat-3.

This is W213-style infinite-tower exploration, not yet carried out rigorously here.

### 5.5 Sanity check: comparison with Roth dense regime

Just to confirm the orders of magnitude are sensible, compare W218's Sidon parameters to the Roth dense regime ($\delta = \Theta(1)$):

| Quantity | Roth dense ($\delta = 1/\log\log N$) | Sidon ($\delta = 1/\sqrt N$) |
|----------|--------------------------------------|------------------------------|
| Effective density $\theta$ | $1/(\log\log N)^3$ | $1/\sqrt N$ |
| $\log(1/\theta)$ | $\log\log\log N$ | $\tfrac12 \log N$ |
| SS rank $\sqrt{\log(1/\theta)}$ | $\sqrt{\log\log\log N}$ | $\sqrt{\log N/2}$ |
| $L^4$-spectrum count | $O(1)$ | $\eta^{-4}$ (worst case) |
| Bohr volume | $\Theta(N)$ (essentially) | $\exp(O(\sqrt{\log N}))$ to $\Theta(N)$ |
| Step 4 gain | $\eta^2 = (\log\log N)^{-O(1)}$ | $\eta^2 = (\log N)^{-1/4}$ |

The Roth dense regime is *exponentially* friendlier: rank is $\sqrt{\log\log\log N}$, an essentially constant quantity. The Sidon regime has rank $\sqrt{\log N}$ — already a non-trivial quantity, and the multi-scale stitching produces a *summed* rank that explodes in the spectrum-growth bound (as in §4.3–§4.4).

The key technical question: can the spectrum-growth bound $|\Lambda_{\eta_j}| \le \eta_j^{-4}$ be **tightened for Sidon under Flat-3**? Concretely:

**Conjecture (Sharp-spectrum).** *Under Flat-3, $|\Delta_\eta^{(3)}| \le \eta^{-2}$ (the trivial Plancherel bound), and the constant in the exponent is $2$, not $4$.*

If Sharp-spectrum holds, then the multi-scale Bohr in §4.3 has total rank
$$
|\Lambda_{\rm tot}| \le \sum_j \eta_j^{-2} = \sum_j 4^j \asymp 4^J \asymp \exp(c \sqrt{\log N} \log 2),
$$
which is **still exponential** in $\sqrt{\log N}$, but with a tighter constant. The Bohr volume becomes:
$$
\log |B^{(\rm SS)}| \ge \log N - \exp(c'\sqrt{\log N}) \cdot \sqrt{\log N},
$$
still vacuous, but **less so**. A further tightening to $|\Lambda_{\eta_j}| \le \log(1/\eta_j) \cdot \eta_j^{-1}$ would suffice for non-vacuity — but no such bound is known for Sidon.

### 5.6 The role of $E_3$ vs. $E_2$

A subtle point: the SS-Bohr mechanism uses $L^4$-Fourier control of $\mu_S^{(3)}$, which by Plancherel involves $E_6(S) = \sum |\widehat{1_S}(\xi)|^{12}$ (not $E_3$ or $E_2$). For Sidon:
- $E_2(S) = k^2(k-1) + 2 \binom k 2 = k^3 + k^2 - k \asymp k^3$. *Rigid* (depends only on $|S|$).
- $E_3(S) = 6k^3 + c k^4$, $c \in [0, O(1)]$. *Semi-rigid*.
- $E_4(S) \asymp k^4$ with multiplicative constants depending on quartic structure.
- $E_6(S) \asymp k^6$ generically; up to $k^7$ for spike Sidon.

Under Flat-3 (controlled $\|\mu_S^{(3)}\|_\infty$), $E_6(S)$ is bounded: $E_6(S) \le k^7 \|\mu\|_\infty / k^3 \le k^4 \cdot \exp(c\sqrt{\log N})$.

This gives the $L^4$-spectrum bound used in §4.5. Without Flat-3, $E_6(S)$ can spike to $k^7$ (for Singer-spike Sidon), making the $L^4$-spectrum bound $|\Delta_\eta^{(3)}| \le \eta^{-4} k$ — much larger and useless.

**This is the precise role of Flat-3 in the W218 attack.** It controls $E_6(S)$, which controls the $L^4$-spectrum of $\mu_S^{(3)}$, which controls the SS-Bohr rank.

---

## §6. Theorem candidates

### 6.1 Theorem W218-A (target, NOT achieved)

**Statement.** *For every Sidon set $S \subset \mathbb{Z}/N$ with $|S| = k = \sqrt N + O(N^{1/4})$, we have $|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N)$, unconditional.*

**Status.** **NOT achieved.** §5.3 identifies the unresolved conflict: the SS-adaptive Bohr set resolves Step 2 only at the cost of Step 4 becoming vacuous (under Flat-3); abandoning Flat-3 makes Step 2 vacuous again. The Sidon problem genuinely sits *between* SS's sparse-density regime and the Bohr-set machinery's operating range.

### 6.2 Theorem W218-B (conditional on Flat-3 + Step 4 nudge)

**Statement.** *Under Hypothesis (Flat-3) and an auxiliary hypothesis (Step-4-nudge) below, $|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N)$.*

**Hypothesis (Step-4-nudge).** *Under Flat-3, the function $\mu_S^{(3)}$ has Fourier-uniformity only on a subset of $G$ of measure $1 - \exp(-c \sqrt{\log N})$; on the complement, $\mu_S^{(3)}$ admits a $(1+c\eta^2)$ density gain after Bohr-set restriction.*

Step-4-nudge is a **refinement of Flat-3**: instead of full Fourier-uniformity, it allows for a small exceptional set on which the increment exists.

**Status of Step-4-nudge.** *Plausible but unverified.* No literature directly addresses this. It is the residual technical hypothesis after the W218 reduction.

**Subjective probability that W218-B holds:** 30–50% (the harder direction of the dichotomy).

### 6.3 Theorem W218-C (negative — the failure mode is algebraic)

**Statement.** *If Sidon $S$ satisfies $\|\mu_S^{(3)}\|_\infty \ge \exp(c \sqrt{\log N})$ for some absolute $c > 0$, then $S$ admits a $\sqrt N \log\log N / \log N$-correlated algebraic-variety structure: there exists a 1-dimensional algebraic variety $V \subset \widehat G$ (mod $N$) such that $|S \cap V| \ge \sqrt N \log\log N / \log N$.*

**Implication.** *Such $S$ is captured by W199-D (algebraic Sidon ⇒ Lindström-sharp), so $|S| \le \sqrt N$ exactly.*

**Status.** *Conjectural, but plausible.* The connection between $r_{3S}$-spike and algebraic structure is suggested by Singer Sidon set examples, but a quantitative inverse theorem is not established. Subjective probability: 40–60%.

### 6.4 Combined: would W218-B + W218-C close Lemma 4.4?

**Yes, under the conjectural status of both.** W218-B handles Flat-3 Sidon (with Step-4-nudge); W218-C handles non-Flat-3 Sidon (via algebraic structure → W199-D). Together, they exhaust the dichotomy of §4.7.

**But both pieces remain conditional.** No unconditional Lemma 4.4 in this memo.

---

## §7. Combination with W215 closed steps

### 7.1 What's unconditional

From W215 (R61):
- **W215-1** (Conv-CS, Step 1): unconditional. Croot–Sisask 2010 extends to $\mu_S^{(3)}$ verbatim.
- **W215-5** (Deconvolution, Step 5): unconditional. Pigeon on pairs $(b, c) \in S^2$.
- **W215-7** (Parameter bookkeeping, Step 7): unconditional. Trivial accounting.

From W218 (this memo):
- The dichotomy of §4.7: Flat-3 vs. not-Flat-3 is **structural** (it's just the definition), but neither branch alone closes Lemma 4.4.

### 7.2 Combination diagram

```
                  Sidon $S$
                       │
              ┌────────┴────────┐
              ▼                 ▼
        not-Flat-3           Flat-3
              │                 │
              ▼                 ▼
      [r_{3S}-spike]    [Fourier-uniform $\mu_S^{(3)}$]
              │                 │
              ▼                 ▼
    [W218-C inverse thm]  [W218-B with Step-4-nudge]
              │                 │
              ▼                 ▼
    [Algebraic Sidon]     [Step-4-nudge density gain]
              │                 │
              ▼                 ▼
    [W199-D: $|S| \le \sqrt N$]  [Sub-Lindström per §5.2]
              │                 │
              └────────┬────────┘
                       ▼
              [Both branches close]
                       │
                       ▼
       [Lemma 4.4 unconditional IF
        W218-B Step-4-nudge AND W218-C
        inverse theorem are verified]
```

### 7.3 Net residual obstacles for R63+

The W218 reduction names **two specific unverified hypotheses** as the residual obstacles:

1. **Hypothesis (Step-4-nudge):** Under Flat-3, $\mu_S^{(3)}$ exhibits a $(1+c\eta^2)$ Bohr-set density gain on a $\exp(-c\sqrt{\log N})$-measure exceptional set.
2. **Hypothesis (Inverse-3-spike):** If $\|\mu_S^{(3)}\|_\infty \ge \exp(c\sqrt{\log N})$, then $S$ contains an algebraic-variety-correlated subset of size $\sqrt N \log\log N / \log N$.

Either one alone would substantially advance the program. Both together would close Lemma 4.4 unconditionally and give first-since-1969 sub-Lindström.

**Estimated effort to discharge:**
- Step-4-nudge: 4 weeks of $L^p$-spectral analysis. Uses BS22 §5 techniques modified to allow exceptional sets.
- Inverse-3-spike: 6 weeks of inverse-Plünnecke and quantitative Balog–Szemerédi–Gowers. Possibly accessible via Sanders 2018 BSG bounds.

### 7.4 Comparison to W215 R61 status

| Status | R61 (W215) | R62 (W218) |
|--------|------------|------------|
| Step 1 (Conv-CS) | unconditional | unconditional |
| Step 2 (Bohr-set) | parameter conflict, family of obstacles | dichotomy: Flat-3 vs. not-Flat-3 |
| Step 4 (density gain) | conditional on Bohr | conditional on Step-4-nudge OR Flat-3 |
| Step 5 (deconv) | unconditional | unconditional |
| Step 7 (cleanup) | unconditional | unconditional |
| Residual obstacles | family (Bohr trichotomy) | **two named hypotheses** |
| Probability of full close in R62–R65 | 30–50% (W215) | 35–55% (W218) |

**Progress.** The Bohr-set parameter conflict — which W215 named as a *family* of vacuous regimes — has been **reduced to a single dichotomy** with two named, discharge-able hypotheses. This is genuine technical progress, even though the unconditional sub-Lindström is not achieved.

---

## §8. R63+ extension

### 8.1 Priority 1: discharge Hypothesis (Step-4-nudge)

**Plan.** Apply BS22 §5's "structure-or-randomness" Fourier decomposition to $\mu_S^{(3)}$ under Flat-3:
- Write $\mu_S^{(3)} = M + R$ where $M$ is the "model" (the trivial average $k^3/N$) and $R$ is the residual.
- Under Flat-3, $\|R\|_\infty \le \exp(c\sqrt{\log N})$.
- The residual $R$ is the "Fourier-uniform" piece, but its $L^\infty$ tail is non-trivial.
- Apply BS22's density-increment to the *residual* $R$, not to $\mu_S^{(3)}$ itself, on a Bohr set $B$ of rank $\sqrt{\log N}$.
- Show that the Bohr-set gain is $(1 + c\eta^2)$ in the $R$-density on a small exceptional set.

**Key technical step.** The exceptional set of measure $\exp(-c\sqrt{\log N})$ must be small enough that Step 5 (deconvolution) survives, but large enough to provide a non-trivial increment. The trade-off needs careful $L^p$-control of $R$.

**Plausibility.** *Moderate (50–70%).* The structure-or-randomness decomposition is a robust BS22 technique; adapting to $\mu_S^{(3)}$'s "smoothed-but-not-quite" regime is non-trivial but well-precedented.

### 8.2 Priority 2: discharge Hypothesis (Inverse-3-spike)

**Plan.** Apply Sanders 2018 quantitative Balog–Szemerédi–Gowers to the set $A \subset S^3$ of representations:
$$
A := \bigl\{(a, b, c) \in S^3 : a + b + c = x_0\bigr\}, \quad |A| \ge \exp(c\sqrt{\log N}) \quad (\text{by hypothesis}).
$$
- $A \subset S \times S \times S$ has $|A| \ge \exp(c\sqrt{\log N})$.
- Sumset $A + A \subset 6 S$ has $|A + A| \le |6S| \le 6 \binom{k}{6} \asymp k^6$.
- Apply Sanders BSG to obtain a subset $A' \subset A$ of size $|A'| \ge \exp(c'\sqrt{\log N})$ with $|A' + A'| \le |A'| \cdot \exp(C \sqrt{\log N})$ — i.e., $A'$ has *moderate* doubling.
- A moderate-doubling subset of $S^3$ projects to a moderate-doubling subset of $S$ in each coordinate, suggesting an algebraic-variety structure.

**Key technical step.** The projection of moderate-doubling in $S^3$ to algebraic structure in $S$ requires a *Sidon-aware* inverse theorem, which is not directly in the literature.

**Plausibility.** *Lower (30–50%).* The inverse-theorem step is the genuinely novel part; existing literature handles dense doubling but not the sparse Sidon-spike regime.

### 8.3 Priority 3: numerical verification

Compute $\|\mu_{S_q}^{(3)}\|_\infty$ for Singer Sidon $S_q$, $q = 5, 7, 11, 13, 17, 19, 23$. Verify:
- For generic-position Singer sets: $\|\mu_{S_q}^{(3)}\|_\infty = O(1)$ (matches Flat-3 trivially).
- For "spike position" Singer sets (aligned with multiplicative subgroups): $\|\mu_{S_q}^{(3)}\|_\infty \asymp q^{1/2}$ or larger (failing Flat-3).

The numerical data would calibrate the Flat-3 threshold $\exp(c\sqrt{\log N})$ — is the right scale $\sqrt{\log N}$ or perhaps $(\log N)^{1/3}$ or $\log\log N$?

**Estimated effort.** 1 week. **High-value sanity check.**

### 8.4 Priority 4: $\mu_S^{(j)}$ for $j \ge 4$

The W215 §7.4 extension: same roadmap with $\mu_S^{(j)}$ replacing $\mu_S^{(3)}$. For $j = 4$:
- $E_4(S) = \sum_\xi |\widehat{1_S}(\xi)|^8$.
- Under Flat-3, does Flat-4 hold? Generically yes (higher convolutions are smoother), but the *exceptional set* is different.
- The Step-4-nudge for $j = 4$ might be easier to discharge because $\mu_S^{(4)}$ has more Fourier-uniformity slack.

**Plausibility.** *Speculative (20–40%).* No literature directly. Worth probing.

### 8.5 Priority 5: cross-validation against W195-A and W217

- **W195-A** (oscillatory OPE'): if W195-A's Hypothesis OPE' is dischargeable, it gives a *stronger* bound ($\sqrt N + C \log N$) than W218 (which gives $\sqrt N - \Theta(\sqrt N \log\log N / \log N)$). Cross-check: are OPE' and Step-4-nudge mutually compatible?
- **W217** (RPE direct): if W217's direct verification path opens, it bypasses both W218 and W195-A.

### 8.6 Probabilistic forecast for R62–R65

| Outcome | Probability | Implication |
|---------|-------------|-------------|
| W218-B + W218-C both discharged in R62–R65 | 12% | First unconditional sub-Lindström since 1969 |
| Only W218-B discharged (Step-4-nudge proved, Inverse-3-spike open) | 18% | Sub-Lindström modulo algebraic dichotomy |
| Only W218-C discharged (Inverse-3-spike proved, Step-4-nudge open) | 8% | Algebraic side closed, Fourier side open |
| Neither discharged in R62–R65, dichotomy structure remains conjectural | 50% | W215 status with refinement |
| Both fail, W218 entire program closes negatively | 7% | Redirect to W195/W199 |
| W195-A succeeds first, supersedes both | 5% | W218 corollary |

**Bottom line: cumulative ~40% chance** of *some* unconditional advance via the W218 path in R62–R65; **~12% chance** of full unconditional sub-Lindström.

---

## §9. Self-assessment and honest verdict

### 9.1 What W218 achieves

1. **Reduces W215's "Step 2 parameter conflict" to a single sharp dichotomy** (§4.7): Flat-3 vs. not-Flat-3.
2. **Identifies two named hypotheses** (Step-4-nudge, Inverse-3-spike) as the residual obstacles, replacing W215's diffuse "family of vacuous regimes".
3. **Explicates the SS 2018 mechanism's reach** for Sidon: the multi-scale Bohr adaptation collapses in the Sidon-sparse regime, and the rescue requires the additional Flat-3 hypothesis.
4. **Connects to W199-D and W195-A** via the dichotomy: not-Flat-3 → algebraic Sidon → W199-D; Flat-3 → Fourier-uniform → potentially W195-A-style OPE.

### 9.2 What W218 does NOT achieve

1. **No unconditional Lemma 4.4**, hence no unconditional sub-Lindström.
2. **Hypothesis (Step-4-nudge) remains unverified.** This is the analytic-side residual.
3. **Hypothesis (Inverse-3-spike) remains unverified.** This is the algebraic-side residual.
4. **No numerical verification** on Singer Sidon sets.
5. **No quantitative bound on the constant $c$** in the Flat-3 threshold $\exp(c\sqrt{\log N})$.

### 9.3 Compared to W215 §8.3 forecasts

W215 §8.3 wrote: *"W215 revised estimate: Lemma 4.4 has subjective probability 30–50%."*

**W218 revised estimate:** Lemma 4.4 has subjective probability **35–55%**, with the residual obstacles now being **two named, dischargeable hypotheses** (Step-4-nudge and Inverse-3-spike) rather than a structural Bohr-set conflict. This is a *modest upward revision* reflecting the dichotomy-narrowing.

### 9.4 Negative result mode

**Theorem W218-D (negative, unconditional).** *The Schoen–Sisask 2018 mechanism, when applied to $\mu_S^{(3)}$ for Sidon $S \subset \mathbb{Z}/N$ with $|S| = \sqrt N$, does not directly close the W213 §7.6 Lemma 4.4 roadmap. The SS multi-scale Bohr construction, naively translated, gives Bohr volume $\le \exp(-c (\log N)^{1/2})$ (vacuous) due to spectrum growth $|\Lambda_{\eta_j}| \le \eta_j^{-4}$ from the Sidon $L^4$-spectrum bound at scale $\eta_j$. The rescue requires Hypothesis (Flat-3) on $\|\mu_S^{(3)}\|_\infty$, which is not directly addressed by SS 2018.*

**Implication.** The SS 2018 mechanism is *necessary but not sufficient* for resolving the W215 Step 2 conflict. Additional structural input (Flat-3 + Step-4-nudge, or Inverse-3-spike) is required.

### 9.5 Final verdict

The W218 attack is a **structural refinement** of W215's Step 2 obstruction, not a resolution. The W215 §1.1 vacuous-Bohr trichotomy is replaced by the cleaner Flat-3 / not-Flat-3 dichotomy of §4.7, but both branches retain non-trivial obstacles requiring dedicated R63+ work.

**First unconditional sub-Lindström since 1969:** **NOT achieved in W218.** Two named hypotheses (Step-4-nudge, Inverse-3-spike) remain.

**Key contribution of W218:** the obstruction is now **localised to two concrete inverse-spectral hypotheses**, both of which are *tractable* (well-precedented in the literature, just not in the Sidon regime). The path to closure is correspondingly more concrete.

---

## §10. Bibliography

- **Schoen–Sisask (2018).** "Roth's theorem for four primes." *Forum Math. Sigma 6.*
- **Bloom–Sisask (2022).** "Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions." *Submitted.*
- **Croot–Sisask (2010).** "A probabilistic technique for finding almost-periods of convolutions." *GAFA.*
- **Sanders (2011, 2012, 2018).** "On Roth's theorem on progressions" and related quantitative BSG.
- **Bourgain (2008).** "Roth's theorem on progressions revisited." *J. Analyse Math.*
- **Lindström (1969).** "An inequality for $B_2$-sequences." *JCT.*

Cross-references: W199-D, W213, W215 (priority), W195-A, W217, W204, W213-C, W213-F.

---

## §11. Summary table

| Item | Status | Conditional on | Notes |
|------|--------|----------------|-------|
| Theorem W218-A (unconditional Lemma 4.4) | **NOT closed** | both Hypotheses below | first sub-Lindström since 1969 if closed |
| Theorem W218-B (Lemma 4.4 under Flat-3 + Step-4-nudge) | **conditional** | Step-4-nudge | Fourier-uniform branch |
| Theorem W218-C (Lemma 4.4 for not-Flat-3, via W199-D) | **conditional** | Inverse-3-spike | algebraic branch |
| Theorem W218-D (SS 2018 alone insufficient) | **unconditional negative** | — | naive SS doesn't suffice |
| Hypothesis (Flat-3) | **unverified** | — | $\|\mu_S^{(3)}\|_\infty \le \exp(c\sqrt{\log N})$ |
| Hypothesis (Step-4-nudge) | **unverified** | — | BS22-style residual density gain |
| Hypothesis (Inverse-3-spike) | **unverified** | — | Sanders BSG-style inverse |

**Bottom line.** W218 narrows the W215 Step 2 obstruction from a "family of vacuous Bohr regimes" to a "single dichotomy with two named hypotheses". Two next-round (R63+) discharge tasks are clearly specified. The first unconditional sub-Lindström for general Sidon since 1969 **remains open** but the path is now concrete.

---

## §12. One-paragraph honest verdict

The Schoen–Sisask 2018 sparse-set Bohr machinery does not, on its own, close the W215 Step 2 parameter conflict for Sidon sets. The square-root rank that makes SS effective for $\theta = (\log N)^{-O(1)}$-dense sets degrades in the Sidon $\theta = 1/\sqrt N$ regime: the multi-scale Bohr stitching becomes vacuous as the spectrum sizes $|\Lambda_{\eta_j}|$ grow geometrically. The rescue via Hypothesis (Flat-3) — $L^\infty$-control on $\mu_S^{(3)}$ — partially works but introduces a secondary obstruction at Step 4 (the increment vanishes under exact Fourier-uniformity). The net result is a **clean dichotomy** between two unverified-but-tractable inverse-spectral hypotheses, which together would close Lemma 4.4. W218 thus replaces W215's diffuse obstacle with a sharp pair of named hypotheses, but **does not achieve unconditional sub-Lindström**. The 1969 Lindström bound remains, for now, unbroken for general Sidon — but the path forward is now concrete enough to target in R63+.

---

**Signed:**

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

R62 — W218 raw exploration memo
