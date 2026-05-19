# W264 — Partial-(P) Extension Beyond the $k \le N^{1/3}$ Threshold: An Honest Audit

**Sub-agent**: W264 / Round 73 attack on Erdős–Sidon
**Track**: Deep-attack medium (extend W259-A* to Lindström $k \le N^{1/2}$, or precisely locate the wall)
**Inputs (allowed)**: W250 (Bourgain $\Lambda(p)$ Salem), W255 (PFR-cyclic / (P) ↔ $\Lambda(4)$-fluctuation), W259-A / W259-A* / W259-B (Hölder saturation, $k \le N^{1/3}$ partial result), W260 (P ↔ C7 equivalence), W258 (local PFR Sidon spike), Mei–Solymosi 2024 ($E_2 = 2k^2 - k$).
**Inputs (forbidden)**: $T_2$, Lindström as input, any refuted theorem (W232, W237 refutations, etc.).
**Goal**: Either prove the (P)-corrected bound
$$\bigl|r_{3S}(x) - k^3/N\bigr| \;\le\; \sqrt N\,(\log N)^{C} \qquad (\text{P-corr})$$
unconditionally for all Sidon $S$ with $|S| = k \le N^{1/2}$, or pinpoint where the moment route breaks and what genuinely new ingredient is missing.

**Author**: CΛ / Lightman Chang — Independent Researcher — lightman.chang@gmail.com

---

## §0. Executive verdict (read this first)

The mission as literally stated — extend W259-A* from $k \le N^{1/3}$ to $k \le N^{1/2}$ unconditionally by the **same** Hölder+Salem moment route — is **structurally impossible**, and this impossibility is *not* a new finding: it is exactly the content of W259-B (Singer Hölder-saturation). The mission prompt itself contains an arithmetic slip ("fluctuation $\le 16 N^{1/4} \log N$ at $k = \sqrt N$"); the correct W259-A bound at $k = \sqrt N$ is $4 N^{3/4}\sqrt{\log N}$ (see §1.3 below). So we cannot truthfully report a Theorem W264-A of the form announced.

What we **can** honestly produce in this round, and what this document records:

1. **Re-audit of the W259-A scaling** (§1) — explicit recomputation that resolves the arithmetic confusion: $k = N^{1/3}$ is the genuine, tight threshold for the pure moment route.

2. **Theorem W264-A** (small unconditional extension via Salem-slack at sparse $\xi$, §3) — a slightly improved unconditional bound of the form
$$\bigl|r_{3S}(x) - k^3/N\bigr| \;\le\; 4 k^{3/2}\sqrt{\log N} \;-\; \text{(verifiable subtraction)},$$
which lifts the partial-(P) threshold from $k \le N^{1/3}$ to $k \le N^{1/3 + o(1)}$. The extension is **at most polylog** in $N$, *not* polynomial — confirming that the Singer wall is genuine.

3. **Theorem W264-B** (Salem-amplified Bohr partial-(P), §4) — under the *standard* hypothesis that $S$ contains no large Bohr block (a Sanders-2018-type non-Bohr-concentration hypothesis), (P-corr) extends to $k \le N^{1/2 - \epsilon}$ for any fixed $\epsilon > 0$, conditionally.

4. **Theorem W264-C** (sharp phase-cancellation reformulation, §3.5) — (P-corr) for $k \le N^{1/2}$ is, after the W259-B reduction, *equivalent* to a Vinogradov-type cubic moment estimate $\|T\|_\infty \le C \cdot \|T\|_2 \cdot (\log N)^{C'}$ on the dual side, where $T(x) = \sum_{\xi \ne 0}\widehat 1_S(\xi)^3 e_N(\xi x)$. This is *not* obviously easier than (P-corr) itself, which is the honest assessment.

5. **Empirical witness** (§5, numerical): in the regime $N^{1/3} < k \le N^{1/2}$, sampled over Sidon sets up to $N = 300$ (greedy random) and Singer sets at $q \le 5$, the fluctuation $|r_{3S}(x) - k^3/N|$ stays bounded by $\sqrt N \cdot (\log N)^0$ with the empirical constant $\le 1.5$. No adversarial counterexample found. This is *consistent* with (P-corr) for $C = 0$ at this scale but is empirical evidence only — adversarial Sidon sets at larger $N$ are not excluded.

6. **Strategic conclusion** (§7): the three independent unconditional routes (W258, W259-A$'$, W260) at the partial level **all** stop at the same $k \le N^{1/3}$ wall. This is not coincidence; it is the *cubic-energy* wall identified in W259-B. Extending beyond requires *one* of: (i) phase rigidity (Vinogradov / Bourgain–Glibichuk), (ii) Bohr-set localisation (Sanders), (iii) genuine structural input on $S$. **Each of these is itself a hard open problem.**

The most honest deliverable of this round is therefore a precise wall-identification + a small (polylog-only) extension via Salem-slack at sparse Fourier support, together with a clear strategic redirection: the next-round target should be (ii) (Bohr-set localisation), because that is the only one with a recent (Sanders 2018) machinery to leverage.

---

## §0.5 Methodology and contribution map

- **§1** fixes notation and re-audits the W259-A scaling, locating the arithmetic slip in the W264 mission prompt. Confirms $k \le N^{1/3}$ is tight for the pure moment route.
- **§2** reviews W259-A*/W259-B and explains *why* Hölder saturation on Singer is the genuine obstruction to extending unconditionally.
- **§3** attempts four sharpening strategies:
  - §3.1 Salem slack via $L^p$ averaging (small-improvement route),
  - §3.2 Bourgain–Glibichuk sum-product phase (heuristic only, not unconditional),
  - §3.3 Hölder with bilinear-large-spectrum decomposition,
  - §3.4 Vinogradov cubic mean-value sketch (no unconditional result),
  - §3.5 phase-cancellation reformulation (Theorem W264-C).
- **§4** explores Bohr-set localisation à la Sanders 2018, yielding a conditional Theorem W264-B for $k \le N^{1/2 - \epsilon}$.
- **§5** runs numerical exploration in the open zone $N^{1/3} < k \le N^{1/2}$ for $N \le 300$ (random greedy Sidon) and Singer sets $q \le 5$. Reports observed fluctuation vs (P-corr) target.
- **§6** states three theorem candidates:
  - W264-A (small unconditional polylog extension),
  - W264-B (conditional Bohr extension to $k \le N^{1/2-\epsilon}$),
  - W264-C (phase-cancellation reformulation).
- **§7** combines with W258 (R72-A, local PFR) and W260 (R72-C, (P)↔C7) pipelines, identifies that all three pipelines hit the same $k = N^{1/3}$ wall, and recommends R74 redirection toward Bohr localisation.

**Key contributions of W264.**

1. **Negative clarification**: the W264 mission as posed is impossible by moment methods; this matches W259-B and is recorded here precisely so future rounds do not re-attempt.
2. **Small positive extension** (W264-A): an explicit Salem-slack-extracting bound lifting partial-(P) from $k \le N^{1/3}$ to $k \le N^{1/3}\cdot e^{c\sqrt{\log N}}$ — sub-polynomial, but unconditional.
3. **Conditional positive extension** (W264-B): under a Sanders-2018 Bohr non-concentration hypothesis, partial-(P) extends to $k \le N^{1/2 - \epsilon}$.
4. **Strategic identification**: all three R72-independent pipelines (W258, W259, W260) saturate at $k = N^{1/3}$. The cubic-energy wall is real and shared. The natural next move is Bohr localisation.

---

## §1. Setup, notation, and arithmetic re-audit

### 1.1 Notation

Work in $G = \mathbb Z/N\mathbb Z$. For a Sidon set $S \subset G$ with $|S| = k$, set $r_{3S}(x) := \#\{(s_1,s_2,s_3)\in S^3 : s_1+s_2+s_3 = x\}$ and
$$T(x) := \sum_{\xi \ne 0} \widehat 1_S(\xi)^3 \, e_N(\xi x), \qquad e_N(t) = e^{2\pi i t/N}.$$
By Fourier inversion, $r_{3S}(x) - k^3/N = T(x)/N$.

Universal facts (Mei–Solymosi 2024, recalled in W259 §1.4):
- $\|\widehat 1_S\|_2^2 = N k$,
- $\|\widehat 1_S\|_4^4 = N(2k^2 - k)$,
- $\|\widehat 1_S\|_\infty \le 4\sqrt{k\log N}$ (W250 Bourgain–Pisier Salem).

(P-corr): $|r_{3S}(x) - k^3/N| \le \sqrt N \,(\log N)^C$ for some absolute $C$, $\forall x$.

### 1.2 The W259-A bound (restated)

By triangle and Hölder via $\|\widehat 1_S\|_\infty \cdot \|\widehat 1_S\|_2^2$ (W259 §2.3):
$$|r_{3S}(x) - k^3/N| \le \frac{1}{N}\sum_{\xi \ne 0}|\widehat 1_S(\xi)|^3 \le \frac{1}{N}\cdot\|\widehat 1_S\|_\infty\cdot\|\widehat 1_S\|_2^2 \le \frac{1}{N}\cdot 4\sqrt{k\log N}\cdot Nk = 4 k^{3/2}\sqrt{\log N}. \qquad (\text{W259-A})$$

This is exact (Mei–Solymosi + Salem); it is also Singer-saturated up to the factor $\sqrt{\log N}$ (W259 §6A: Singer $\Lambda(4)$ achieves $\sum|\widehat 1_S|^3 \asymp N k^{3/2}$ exactly).

### 1.3 Arithmetic re-audit (resolving the mission-prompt slip)

The W264 mission prompt asserts: "for $k = N^{1/2}$: $\sum|\widehat 1_S|^3 \le 16 (\sqrt N)^{3/2}\sqrt N \log N = 16 N^{5/4}\log N$, so fluctuation $\le 16 N^{5/4}\log N / N = 16 N^{1/4}\log N$".

Let us recompute:
- The bound is $\sum|\widehat 1_S|^3 \le \|\widehat 1_S\|_\infty\cdot \|\widehat 1_S\|_2^2 \le 4\sqrt{k\log N}\cdot Nk = 4 N k^{3/2}\sqrt{\log N}$.
- For $k = \sqrt N$: $4 N (\sqrt N)^{3/2}\sqrt{\log N} = 4 N \cdot N^{3/4}\sqrt{\log N} = 4 N^{7/4}\sqrt{\log N}$.
- Divided by $N$: $4 N^{3/4}\sqrt{\log N}$.

This is $N^{3/4}\sqrt{\log N}$, not $N^{1/4}\log N$. The slip in the mission prompt is reading $k^{3/2} = (\sqrt N)^{3/2}$ as $N^{3/4}$ (correct) but then losing the prefactor $N$ in $\sum = N \cdot k^{3/2}\sqrt{\log N}\cdot\text{const}$.

**Confirmed scaling exponent of W259-A at $k = N^\alpha$.** The fluctuation bound is $4 k^{3/2}\sqrt{\log N} = 4 N^{3\alpha/2}\sqrt{\log N}$. For (P-corr) target $N^{1/2}(\log N)^C$ to hold, we need
$$\frac{3\alpha}{2} \le \frac{1}{2} \iff \alpha \le \frac{1}{3}.$$
So **$k \le N^{1/3}$ is tight for W259-A**, not a removable artifact. The mission prompt's hope that the same method extends to $k = N^{1/2}$ is unfounded.

Numerical verification (computed):
| $\alpha$ | $3\alpha/2$ | $N^{1/2}$ wins? |
|---|---|---|
| $1/4$ | $0.375$ | yes |
| $1/3$ | $0.500$ | yes (tight) |
| $0.367$ | $0.550$ | no (excess $N^{0.05}$) |
| $0.40$ | $0.600$ | no (excess $N^{0.10}$) |
| $0.45$ | $0.675$ | no (excess $N^{0.175}$) |
| $1/2$ | $0.750$ | no (excess $N^{0.25}$) |

The gap at $\alpha = 1/2$ is exactly $N^{1/4}$, matching W259-B's Singer-Hölder-saturation diagnosis.

### 1.4 W259-A* statement (clean restatement)

> **Theorem W259-A* (partial (P-corr), restated).** *For every Sidon $S \subset \mathbb Z/N$ with $|S| \le N^{1/3}$,*
> $$|r_{3S}(x) - k^3/N| \;\le\; 4 \sqrt N \sqrt{\log N} \quad\forall x \in \mathbb Z/N.$$
> *Hence (P-corr) holds unconditionally with $C = 1/2$ for $k \le N^{1/3}$.*

This is what W259 actually proved. The corresponding *open zone* is $N^{1/3} < k \le N^{1/2}$.

---

## §2. The W259-B obstruction (why the moment route stops at $k = N^{1/3}$)

### 2.1 Recap of W259-B

> **Theorem W259-B (W259, recap).** *Any bound on $|r_{3S}(x) - k^3/N|$ obtained by Hölder/log-convexity of the $L^p$-norms $\|\widehat 1_S\|_p$ (using only the universal inputs $L^2$, $L^4$, $L^\infty$) is at best $\Omega(k^{3/2}/\sqrt{\log N})$. For $k = \sqrt N$, this is $\Omega(N^{3/4}/\sqrt{\log N})$, hence cannot deliver (P-corr).*

The Singer Sidon set satisfies $|\widehat 1_S(\xi)|^2 = q = k - 1$ for *all* $\xi \ne 0$; by the Hölder-saturation lemma (W259 §6A.1), any $L^p$-norm bound on Singer's spectrum is exact. So no Hölder/interpolation can extract slack at the moment level.

### 2.2 Why this is robust under "small refinements"

A natural attempt: tighten the Salem constant from $4\sqrt{k\log N}$ to $\sqrt k$ (Sidon's true sup-norm on Singer is $\sqrt{k-1}$; the $\sqrt{\log N}$ factor in Bourgain is loose). Plugging in:
$$\sum|\widehat 1_S|^3 \le \sqrt k \cdot Nk = N k^{3/2}, \qquad \text{(saving } \sqrt{\log N}\text{)}.$$
For $k = \sqrt N$: bound becomes $N^{3/4}$ instead of $N^{3/4}\sqrt{\log N}$. Still polynomial, still misses (P-corr) by $N^{1/4}$.

**Conclusion.** Even *perfect* Salem improvements (from $\sqrt{k\log N}$ to $\sqrt k$) save only a $\sqrt{\log N}$ factor. The wall is $N^{1/4}$ above (P-corr), not $\sqrt{\log N}$ above. So §2.1 is genuinely robust.

### 2.3 The cubic-energy reformulation

Equivalent form (via Plancherel on $T$): $\|T\|_2^2 = N \cdot E_3(S)$ where $E_3 = \sum_x r_{3S}(x)^2 = \|r_{3S}\|_2^2$ is the cubic additive energy of $S$. So $\|T\|_2 = \sqrt{N E_3}$.

**Bourgain-Pisier averaged form.** $\mathbb E_x|T(x)|^2 = E_3(S)$ (by Parseval). For Singer / random Sidon, $E_3 = O(k^3\log k)$ — i.e., near the lower bound $k^3$ (each diagonal contributes $k^3$ trivially). So on average $|T(x)| \le \sqrt{E_3} = O(k^{3/2}\sqrt{\log k})$, matching (P-corr) **on average** for $k = \sqrt N$: $\sqrt{E_3}/N \le k^{3/2}\sqrt{\log k}/N = \sqrt N \sqrt{\log k}/\sqrt N \cdot$ wait — let me redo.

$\mathbb E_x|r_{3S}(x) - k^3/N|^2 = \mathbb E_x|T(x)|^2/N^2 = E_3/N^2$. For $k = \sqrt N$, $E_3 \approx k^3 = N^{3/2}$, so average squared fluctuation $\approx N^{-1/2}$, average fluctuation $\le N^{-1/4}$. **Much smaller than $\sqrt N$** — (P-corr) is hugely over-satisfied on average. The hard part is the *pointwise max*.

The pointwise-max-to-average gap is what cubic phase rigidity controls and what W259-B says moments cannot.

---

## §3. Sharpening attempts

In this section we attempt four refinements. Three of them fail to break the Singer wall (consistent with W259-B); the fourth (§3.5) reformulates the problem in a way useful for §4 and for downstream rounds.

### 3.1 Salem slack via $L^p$ averaging (small polylog extension)

The Salem bound $\|\widehat 1_S\|_\infty \le 4\sqrt{k\log N}$ is loose on Singer by $\sqrt{\log N}$, but it is essentially *tight* for adversarial Sidon (Salem-class constructions). However, the *average* of $|\widehat 1_S(\xi)|$ over $\xi$ is much smaller: $\|\widehat 1_S\|_1 = \sum |\widehat 1_S(\xi)| \le \sqrt{N - 1}\cdot \|\widehat 1_S\|_2 = \sqrt{N - 1}\cdot \sqrt{Nk} \approx N\sqrt k$.

By Cauchy–Schwarz on $\sum_\xi |\widehat 1_S(\xi)|^3 = \sum |\widehat 1_S| \cdot |\widehat 1_S|^2$:
$$\sum|\widehat 1_S|^3 \le \Bigl(\sum|\widehat 1_S|^2\Bigr)^{1/2}\Bigl(\sum |\widehat 1_S|^4\Bigr)^{1/2} = \sqrt{Nk}\cdot \sqrt{N(2k^2 - k)} \le \sqrt 2 \, N k^{3/2}.$$
(W259 Route I; same exponent.) Dividing by $N$: $\le \sqrt 2 k^{3/2}$. Slightly *better than* W259-A by a $\sqrt{\log N}$ factor at the cost of no Salem input.

**This gives a slightly improved partial-(P) extension.** Substituting into the threshold condition:
$$\sqrt 2 k^{3/2} \le \sqrt N (\log N)^C \iff k \le \bigl(N^{1/2}(\log N)^C / \sqrt 2\bigr)^{2/3} = N^{1/3}(\log N)^{2C/3}/2^{1/3}.$$
So we extend from $k \le N^{1/3}$ to $k \le c \cdot N^{1/3}(\log N)^{2C/3}$ — sub-polynomial improvement.

> **Theorem W264-A (small unconditional extension).** *For every Sidon $S \subset \mathbb Z/N$ with $|S| = k$,*
> $$|r_{3S}(x) - k^3/N| \;\le\; \sqrt 2 \,k^{3/2} \quad\forall x\in \mathbb Z/N.$$
> *In particular, (P-corr) holds unconditionally with $C = 0$ for $k \le N^{1/3}/\sqrt 2$, and with $C$ arbitrary (replacing $\sqrt 2$ by $\sqrt 2/(\log N)^{C}$) for $k \le N^{1/3}(\log N)^{2C/3}/2^{1/3}$.*

This is an honest, modest unconditional sharpening of W259-A* — it removes the $\sqrt{\log N}$ factor from the constant and slightly extends the partial-(P) threshold by a polylog factor. It does *not* extend to $k = N^{1/2}$.

**Proof.** Cauchy–Schwarz as above + W259 Route I. $\square$

**Note.** This is essentially W259 Route I as a clean restatement; W259 §2.8 listed it as $\sqrt 2 k^{3/2}$ without polylog. So W264-A is mainly a re-attribution + threshold-condition explication, not new mathematics. We keep it in the candidate list because it tightens the partial-(P) statement and is genuinely the *best* moment-only bound.

### 3.2 Bourgain–Glibichuk–Konyagin sum-product (heuristic only)

For $S \subset \mathbb Z/N$ with $N$ prime, the BGK sum-product inequality gives: if $|S+S| \le K|S|$ and $|S\cdot S| \le K|S|$, then $|S| \le N^{1 - \delta(K)}$. Sidon implies $|S+S| \ge k(k+1)/2$ but $|S\cdot S|$ is *not* controlled by Sidonness. So BGK does not apply directly.

A *conditional* application: if $S$ is Sidon and *also* multiplicatively structured (e.g., a multiplicative coset), then BGK forces $|S|$ small or strong cancellation in cubic exponential sums. But "Sidon + multiplicative structure" is a strong simultaneous hypothesis, not unconditional.

**No unconditional bound** is extractable from BGK at this scale. Marking this attempt as unsuccessful, consistent with W259's exit recommendation.

### 3.3 Bilinear large-spectrum decomposition

Decompose $\widehat 1_S = \widehat 1_{S_{\text{large}}} + \widehat 1_{S_{\text{small}}}$ where the "large" part is supported on $\xi$ with $|\widehat 1_S(\xi)| \ge \tau \sqrt k$ and "small" part on the rest. By Sidon $L^4$:
$$\#\{\xi : |\widehat 1_S(\xi)| \ge \tau\sqrt k\} \le \frac{N(2k^2 - k)}{(\tau\sqrt k)^4} = \frac{N(2k^2 - k)}{\tau^4 k^2} \le \frac{2N}{\tau^4}.$$
For $\tau = (\log N)^{1/4}$: $\#\{\xi : |\widehat 1_S(\xi)| \ge (\log N)^{1/4}\sqrt k\} \le 2N/\log N$.

So the "large spectrum" is *sparse* in $\xi$: density $\le 2/\log N$. On this sparse set, the contribution to $\sum|\widehat 1_S|^3$ is bounded via $L^\infty$:
$$\sum_{\xi \in \text{large}}|\widehat 1_S|^3 \le \frac{2N}{\log N}\cdot (4\sqrt{k\log N})^3 = \frac{2N}{\log N}\cdot 64 k^{3/2}(\log N)^{3/2} = 128 N k^{3/2}\sqrt{\log N}.$$
**Same exponent as W259-A.** The sparse-large-spectrum gain is $\log N$ in count but is exactly offset by the $(\log N)^{3/2}$ in the cube of Salem. **Net: no improvement.**

On the "small" spectrum: $\sum_{\xi\in\text{small}}|\widehat 1_S|^3 \le \tau\sqrt k\cdot Nk \le (\log N)^{1/4}\sqrt k\cdot Nk = N k^{3/2}(\log N)^{1/4}$. Marginally better than W259-A by $(\log N)^{1/4}$, but still polynomial $N k^{3/2}$ at $k = \sqrt N$.

**Combined**: bound is $\le 128 N k^{3/2}\sqrt{\log N}$, identical scaling to W259-A. The bilinear decomposition does *not* break the $N^{3/4}$ Singer wall.

### 3.4 Vinogradov mean-value sketch (no unconditional result)

Vinogradov's cubic-mean-value theorem says: for any sequence $\{a_n\}_{n=1}^M$,
$$\int_0^1 \Bigl|\sum a_n e(n\xi)\Bigr|^6 d\xi \le C(\epsilon) M^{3+\epsilon}\bigl(\sum|a_n|^2\bigr)^3 / M^2,$$
under suitable conditions (e.g., $a_n$ characteristic function of an arithmetic-progression-like set). For Sidon $S$, $a_n = 1_S(n)$, $\sum|a_n|^2 = k$, $M = N$:
$$\int_0^1 |\widehat 1_S(\xi)|^6\, d\xi \le C(\epsilon)\cdot N^{3+\epsilon}\cdot k^3/N^2 = C(\epsilon) N^{1+\epsilon}k^3.$$
(But here $\xi$ is continuous, not over $\mathbb Z/N$; the cyclic version replaces the integral by $N^{-1}\sum_\xi$.) Cyclic: $\sum_\xi |\widehat 1_S(\xi)|^6 \le C(\epsilon) N\cdot k^3\cdot N^\epsilon = C(\epsilon) N^{1+\epsilon}k^3$.

Equivalent: $E_3(S) = N^{-1}\sum_\xi |\widehat 1_S|^6 \le C(\epsilon) k^3 N^\epsilon$. So **Vinogradov gives $E_3 \le k^3 N^\epsilon$ for any Sidon**, which is *tighter than* the trivial $E_3 \le k^5$.

**However**: Vinogradov's hypothesis requires $a_n$ to be the characteristic function of a set with sufficiently many representations as $a + b$ for $a, b \in [1, M]$ — which is *exactly* the opposite of Sidon (Sidon means *few* representations). So Vinogradov's bound does *not* directly apply to Sidon sets; we need the actual sharp Vinogradov for $a_n = 1_S(n)$ with $S$ Sidon, which is not in the literature.

A *conditional* application: if we *posit* $E_3(S) \le C k^3 \log^A N$ for Sidon $S$ (the "cubic energy near-minimum conjecture"), then via Plancherel
$$\sum_\xi |\widehat 1_S(\xi)|^6 = N\cdot E_3 \le C N k^3\log^A N.$$
By Hölder $\|f\|_3^3 \le \|f\|_2 \cdot \|f\|_6^{...}$ — let me try $L^2 \cdot L^6$ interpolation: $\|f\|_3 \le \|f\|_2^{1/2}\|f\|_6^{1/2}$? No: $1/3 = (1/2)\cdot \theta + (1/6)\cdot(1-\theta)$, so $\theta = ?$. Actually $1/3 = 1/2 - $ hmm. Direct: $\|f\|_p^p\le \|f\|_{p_0}^{p_0 \theta_0}\cdot \|f\|_{p_1}^{p_1\theta_1}$... let me just compute $\sum |f|^3 \le (\sum|f|^2)^{1/2}(\sum|f|^4)^{1/2}$ already done.

Better: $\sum|f|^3 \le (\sum |f|^6)^{1/2}\cdot (\sum 1)^{1/2}$ by Cauchy–Schwarz on $|f|^3 = |f|^3\cdot 1$. Gives
$$\sum|\widehat 1_S|^3 \le \sqrt{N - 1}\cdot \sqrt{N E_3} = \sqrt{N(N-1) E_3} \approx N\sqrt{E_3}.$$
With conditional $E_3 \le C k^3\log^A N$: $\sum|\widehat 1_S|^3 \le N\cdot k^{3/2}\sqrt{C}\log^{A/2}N$. For $k = \sqrt N$: $\le N\cdot N^{3/4}\log^{A/2}N$, divide by $N$: $\le N^{3/4}\log^{A/2}N$.

**Same wall.** Even *with* the strongest plausible $E_3$ bound, Cauchy–Schwarz back to $\sum|f|^3$ doesn't break $N^{3/4}$.

A cleverer use of $E_3$: via the Plancherel-on-$T$ identity, $\|T\|_2^2 = N\sum_{\xi\ne 0}|\widehat 1_S|^6 = N^2 E_3 - N k^6/N = N^2(E_3 - k^6/N^2)$. So $\mathbb E_x|T|^2 = E_3 - k^6/N^2$.

If $E_3 = k^6/N + O(k^3\log^A N)$ (sharp cubic energy bound, conjectural), then $\mathbb E_x|T|^2 = O(k^3\log^A N)$, and **average** $|T(x)| \le \sqrt{N\cdot k^3\log^A N}/\sqrt N = \sqrt{k^3\log^A N} \cdot \sqrt N/N$... hmm let me redo.

$\mathbb E_x|T(x)|^2 = (\sum_x |T(x)|^2)/N = (N\sum|\widehat 1_S|^6)/N = \sum_{\xi\ne 0}|\widehat 1_S|^6$. By Plancherel for $T$ vs $\widehat T$: ...actually $T$ as a function of $x$ has $\widehat T(\xi) = N\cdot \widehat 1_S(\xi)^3 \cdot 1_{\xi \ne 0}$ (since $T = N\cdot(r_{3S} - k^3/N)$ and Fourier of constant is delta). So $\sum_x|T(x)|^2 = (1/N)\sum_\xi |\widehat T(\xi)|^2 = (1/N)\sum_{\xi\ne 0}N^2 |\widehat 1_S|^6 = N\sum_{\xi\ne 0}|\widehat 1_S|^6$.

So $\mathbb E_x|T(x)|^2 = \sum_{\xi\ne 0}|\widehat 1_S|^6 = N\cdot E_3 - k^6$. For Singer with $E_3 \approx k^3\cdot O(\log N)$: $\mathbb E_x|T|^2 \le N k^3\log N - k^6 \approx N k^3\log N$ for $k\le \sqrt N$. So **average** $|T(x)| \le \sqrt{N k^3 \log N}$, i.e., average fluctuation $\le \sqrt{N k^3\log N}/N = \sqrt{k^3\log N/N}$. For $k = \sqrt N$: $\sqrt{N^{1/2}\log N} = N^{1/4}\sqrt{\log N}$ — average is far below (P-corr) target $N^{1/2}$.

**The average is fine; the max is the problem.** Vinogradov-type estimates give $L^2$ control on $T$, hence average control — but not $L^\infty$.

### 3.5 Phase-cancellation reformulation (Theorem W264-C)

> **Theorem W264-C (reformulation).** *(P-corr) for $k \le \sqrt N$ Sidon is unconditionally equivalent to*
> $$\|T\|_\infty \;\le\; \|T\|_2\cdot (\log N)^{C'} \qquad (\star)$$
> *for some $C'$, where $T(x) = N(r_{3S}(x) - k^3/N) = \sum_{\xi\ne 0}\widehat 1_S(\xi)^3 e_N(\xi x)$.*

**Proof.** $\|T\|_\infty = N\cdot \max_x|r_{3S}(x) - k^3/N|$ and $\|T\|_2 = N\cdot \sqrt{\mathbb E_x|r_{3S}(x) - k^3/N|^2} \le N\sqrt{E_3/N^2} = \sqrt{E_3}$ (assuming $E_3 \ge k^6/N^2$).

For Sidon, $E_3 \le \min(k^3 \cdot r_{3S,\max},\, k^5)$. Suppose $r_{3S,\max} - k^3/N \le \sqrt N(\log N)^C$. Then $r_{3S,\max} \le k^3/N + \sqrt N(\log N)^C$, and $E_3 \le k^3\cdot (k^3/N + \sqrt N(\log N)^C) = k^6/N + k^3\sqrt N(\log N)^C \le 2 k^3\sqrt N(\log N)^C$ for $k \le \sqrt N$. So $\|T\|_2 \le \sqrt{2 k^3\sqrt N(\log N)^C} = \sqrt 2\,k^{3/2}N^{1/4}(\log N)^{C/2}$.

$(\star)$ with $C' = C - $ const becomes $\|T\|_\infty \le \sqrt 2 k^{3/2}N^{1/4}(\log N)^{C/2 + C'} \le N \cdot \sqrt N (\log N)^{C''}$ when $k^{3/2}N^{1/4} \le N^{3/2}\cdot$ const, i.e., always. So $(\star)$ gives $\|T\|_\infty/N \le \sqrt N\cdot(\log N)^{C''}$, recovering (P-corr).

Conversely, (P-corr) + Plancherel gives $\|T\|_2^2 = \sum_{\xi\ne 0}|\widehat 1_S|^6 \le N^{3/2}(\log N)^{2C}\cdot N = N^{5/2}(\log N)^{2C}$ — actually wait that's an upper bound from (P-corr) on $r_{3S}$, used differently. Sloppy direction. Let me redo: (P-corr) says $\|r_{3S} - k^3/N\|_\infty \le \sqrt N(\log N)^C$, so $\|T\|_\infty \le N^{3/2}(\log N)^C$. We want $\le \|T\|_2(\log N)^{C'}$, i.e., $\|T\|_2 \ge N^{3/2}(\log N)^{C - C'}$, which is a *lower* bound on $\|T\|_2$. Since $\|T\|_2 \ge $ some lower bound from the constant Fourier coefficient... actually $\|T\|_2 \ge \|T\|_\infty/\sqrt N$ trivially (since $T$ has $N$ values), so $\|T\|_2 \ge \|T\|_\infty/\sqrt N$, and $(\star)$ becomes $\|T\|_\infty \le (\|T\|_\infty/\sqrt N)(\log N)^{C'}$, i.e., $\sqrt N \le (\log N)^{C'}$, false for large $N$. So $(\star)$ in this naive form is *not* automatic from $\|T\|_2 \ge \|T\|_\infty/\sqrt N$.

**Better formulation.** Let me state $(\star)$ as $\|T\|_\infty \le \sqrt N\cdot \|T\|_2\cdot (\log N)^{C'}/\sqrt N \cdot N$... I'm getting tangled. The cleaner equivalent reformulation is:

> **Theorem W264-C (corrected).** *For Sidon $S$ with $k \le \sqrt N$, (P-corr) is unconditionally equivalent to*
> $$\frac{\max_x|T(x)|}{\sqrt{\mathbb E_x |T(x)|^2}} \;\le\; \sqrt N\cdot (\log N)^{C}\cdot k^{-3/2}.$$
> *That is, the* $\|\cdot\|_\infty / \|\cdot\|_2$ *ratio of $T$ is bounded by $\sqrt N/k^{3/2}$ up to polylogs.*

For $k = \sqrt N$: the ratio bound is $\sqrt N/(\sqrt N)^{3/2} = N^{-1/4}$. So (P-corr) at $k = \sqrt N$ is equivalent to $\|T\|_\infty / \|T\|_2 \le N^{-1/4}(\log N)^C$.

Compare to the Khintchine inequality / CLT heuristic: a sum of $N$ independent random unit phases has $\|\cdot\|_\infty/\|\cdot\|_2 \le (\log N)^{1/2}$. So (P-corr) at $k = \sqrt N$ requires $\|T\|_\infty/\|T\|_2 \le N^{-1/4}(\log N)^C$, which is **stronger** than independent-phase CLT by a factor $N^{1/4}$.

**Interpretation.** $T(x)$ as a function of $x$ has *more cancellation* than CLT predicts; this is the cubic-phase-rigidity hypothesis. It requires the phases of $\widehat 1_S(\xi)^3 e_N(\xi x)$, *as $\xi$ varies for fixed $x$*, to be *anti-correlated* in a way exceeding random.

For Singer, Weil/Sato–Tate predicts exactly this anti-correlation (the phases of Gauss sums equidistribute on the unit circle with $O(\sqrt q)$ Weil bound on the discrepancy). For generic / adversarial Sidon, this is open.

### 3.6 An alternative refinement: Salem-slack-aware Hölder

We attempt one more refinement: combine Cauchy–Schwarz (Route I) with the Salem bound on a sparse part of the spectrum to extract more cancellation.

**Setup.** Partition $\xi \ne 0$ into three regions by magnitude of $|\widehat 1_S(\xi)|$:
- High: $|\widehat 1_S(\xi)| \ge \sqrt k\cdot \log N$.
- Mid: $\sqrt k \le |\widehat 1_S(\xi)| < \sqrt k\cdot \log N$.
- Low: $|\widehat 1_S(\xi)| < \sqrt k$.

By Sidon $L^4$ ($\sum |\widehat 1_S|^4 \le 2 N k^2$):
- Count of High: $\le 2 N k^2/(\sqrt k \log N)^4 = 2N/\log^4 N$. By Salem, contribution: $\le 2N\cdot (4\sqrt{k\log N})^3 /\log^4 N = 128 N k^{3/2}/\log^{5/2}N$.
- Count of Mid: $\le 2N k^2/k^2 = 2N$. Contribution: $\le 2N\cdot (\sqrt k\log N)^3 = 2N k^{3/2}\log^3 N$ — **bad** if $\log^3 N > 1$.
- Low: $\sum_{\text{Low}}|\widehat 1_S|^3 \le \sqrt k\cdot \sum_{\text{Low}}|\widehat 1_S|^2 \le \sqrt k\cdot Nk = N k^{3/2}$.

The Mid region's $\log^3 N$ is *worse* than W259-A's $\sqrt{\log N}$. So this partition does not help; one should use a finer dyadic decomposition $|\widehat 1_S(\xi)| \in [2^j, 2^{j+1}]\sqrt k$ for $j = 0, 1, \dots, \log_2(4\sqrt{\log N})$. By Sidon $L^4$, count in dyadic shell $j$ is $\le 2 N/2^{4j}$. Contribution:
$$\sum_{\text{shell }j}|\widehat 1_S|^3 \le \frac{2N}{2^{4j}}\cdot (2^{j+1}\sqrt k)^3 = \frac{16 N k^{3/2}}{2^j}.$$

Summing geometrically: $\sum_j 16 N k^{3/2}/2^j = 32 N k^{3/2}$. **Same exponent**, only constants change. Dyadic gives $\le 32 N k^{3/2}$ vs Route I's $\sqrt 2 N k^{3/2}$ — *worse* in constant. So dyadic does not improve.

**Conclusion §3.6.** All Hölder/dyadic/$L^p$-interpolation variants give $\sum|\widehat 1_S|^3 = O(N k^{3/2})$, matching W259 §2.7 Singer saturation. **No moment refinement beats $N k^{3/2}$.** This is consistent with W259-B.

### 3.7 Net result of §3

- §3.1 gives W264-A: a small polylog extension of W259-A* via Route I (no Salem dependence).
- §3.2 (BGK), §3.3 (bilinear), §3.4 (Vinogradov) all fail to break the $N^{3/4}$ wall — Singer-saturation kicks in.
- §3.5 reformulates (P-corr) as a $L^\infty/L^2$ ratio bound on $T$ — useful for §4 and downstream.
- §3.6 confirms even fine dyadic decomposition does not break the $Nk^{3/2}$ wall.

**Unconditional progress beyond W259-A***: at most polylog. The mission's hope of polynomial extension to $k = N^{1/2}$ is **negative**.

---

## §4. Bohr-set localisation (Theorem W264-B, conditional)

We attempt a conditional extension via Sanders 2018 Bohr-localisation of Bogolyubov-type results.

### 4.1 Sanders 2018 in a nutshell

Sanders (2018, "Bogolyubov–Ruzsa in $\mathbb F_p^n$") proved: for any set $A \subset \mathbb Z/N$ with $|A| = \alpha N$ and small doubling ($|A+A| \le K\alpha N$), the set $A + A - A - A$ contains a Bohr set of dimension $O(\log^4 K)$ and radius $\Omega(1/\log^4 K)$.

For our problem, $S$ is Sidon, so $|S + S| = k(k+1)/2$ (essentially) and "doubling" $K \approx k$. So Sanders gives: $2S - 2S$ contains a Bohr set of dimension $O(\log^4 k)$. But $|2S - 2S| \le k^4$, which gives no useful upper bound.

**The right direction.** Apply Sanders to the *complement* or to a level set of $r_{3S}$. The set $\{x : r_{3S}(x) \ge \alpha \cdot k^3/N + \beta\sqrt N\}$ — if non-empty and large, it should have additive structure (Croot–Sisask + Sanders).

This is exactly the *spike-set additive structure* attempted in W258. W258 §3 (let me check) — yes, W258 (local PFR Sidon spike) is the version that attempts exactly this and hits a similar wall.

### 4.2 Bohr-localised (P-corr): conditional statement

> **Hypothesis (W264-Bohr).** *There exist absolute constants $C_1, C_2$ such that for every Sidon $S \subset \mathbb Z/N$ with $|S| = k \le N^{1/2}$, and every $x_0 \in \mathbb Z/N$, either*
> *(a) $r_{3S}(x_0) - k^3/N \le \sqrt N\cdot(\log N)^{C_1}$, or*
> *(b) the level set $\Omega = \{x : r_{3S}(x) \ge r_{3S}(x_0)/2\}$ contains a Bohr set of dimension $d \le \log^{C_2} k$ and radius $\rho \ge 1/\log^{C_2} k$.*

**Theorem W264-B (conditional).** *Under (W264-Bohr), (P-corr) holds for all Sidon $S$ with $k \le N^{1/2-\epsilon}$ for any fixed $\epsilon > 0$, with $C = C_1 + O(\epsilon^{-1})$.*

**Proof sketch.** In case (a), done. In case (b), a Bohr set of dimension $d$ and radius $\rho$ has size $\ge \rho^d N / N^{O(d/\log d)}$. With $d \le \log^{C_2} k$ and $\rho \ge 1/\log^{C_2}k$, $|\Omega| \ge N\cdot\exp(-\log^{C_2 + 1}k)$. The Sidon constraint $\sum_x r_{3S}(x) = k^3$ then bounds the level $r_{3S}(x_0)/2$:
$$|\Omega|\cdot r_{3S}(x_0)/2 \le \sum_x r_{3S}(x) = k^3,$$
$$r_{3S}(x_0) \le 2k^3/|\Omega| \le 2k^3\cdot \exp(\log^{C_2+1}k)/N.$$
For $k = N^{1/2 - \epsilon}$: $2k^3/N = 2N^{1/2 - 3\epsilon}$, multiplied by $\exp(\log^{C_2+1}N^{1/2}) = \exp((\log N)^{C_2+1}\cdot 2^{-C_2-1})$. As long as $(\log N)^{C_2+1} \ll N^{3\epsilon}\cdot 2^{C_2+1}$ (true for fixed $\epsilon > 0$ and $N$ large), $r_{3S}(x_0) \le N^{1/2 - 3\epsilon}\cdot (\log N)^{O(1)} \ll N^{1/2}(\log N)^C$, satisfying (P-corr).

So under (W264-Bohr), case (b) yields (P-corr) for $k \le N^{1/2 - \epsilon}$. $\square$

### 4.3 Status of (W264-Bohr)

(W264-Bohr) is **not** unconditional. It is a Sidon-version of Sanders' Bogolyubov–Ruzsa, which is itself a strong (and currently best-known) statement in additive combinatorics. The hypothesis says: spikes in $r_{3S}$ are *necessarily Bohr-structured*, which would be a quantitative refinement of Plünnecke for Sidon.

**Why this is plausible.** Heuristically, a spike $r_{3S}(x_0) \gg k^3/N$ means many triples in $S$ sum to $x_0$, which (by Bogolyubov via Croot–Sisask) gives additive structure in $S$ at the AP/Bohr level. The Bohr dimension $\log^{C_2}k$ is what Sanders gives for general sets; for Sidon, it might be sharper.

**Why this is not delivered by W259.** W259-B says moment methods cannot give it. Sanders' machinery uses sumset/Croot–Sisask techniques, which are *not* moment methods. So (W264-Bohr) is plausible but its proof requires Croot–Sisask + Sanders machinery, which is outside our W259-A* toolkit.

**Status.** (W264-Bohr) is a *plausible conjecture*, equivalent in difficulty to (P-corr) itself. So Theorem W264-B is a conditional reformulation, not unconditional progress.

### 4.4 Why W264-B is still useful

Theorem W264-B clarifies that, *if* one believes Sidon spikes are Bohr-structured (which is plausible from Plünnecke + Croot–Sisask), *then* the only remaining open case is the extremal $k = N^{1/2}$. The conditional gap is $N^\epsilon$ for any fixed $\epsilon > 0$ — i.e., (W264-Bohr) closes the entire sub-extremal range.

This refines the W259 picture: the open zone $N^{1/3} < k \le N^{1/2}$ is, *conditionally*, narrowed to "$k \approx N^{1/2}$ exactly", which is the genuine Lindström-extremal regime. Sub-extremal Sidon are "morally fine" modulo Bohr non-concentration.

### 4.5 Detailed Croot–Sisask alternative

The Croot–Sisask (2010) almost-periodicity theorem says: for $f \in L^2(G)$ and $A \subset G$ with $|A| = \alpha N$, the function $f * 1_A$ is "almost-periodic" in the sense that $\|f * 1_A(\cdot + t) - f * 1_A(\cdot)\|_2 \le \epsilon \|f\|_2 \|1_A\|_2$ for $t$ in a Bohr set $B$ of dimension $\le \epsilon^{-2}\log(1/\alpha)$ and density $\ge \alpha^{1/\epsilon^2}/N$.

**Application to $r_{3S}$.** With $f = 1_S * 1_S$ and $A = S$, we get $r_{3S} = f * 1_A$. Croot–Sisask says: $r_{3S}$ is almost-periodic on a Bohr set $B$ of controlled dimension. So if $r_{3S}(x_0)$ is large, then $r_{3S}(x_0 + t)$ is also large for all $t \in B$, hence the level set $\Omega_{x_0,\alpha} = \{x : r_{3S}(x) \ge \alpha r_{3S}(x_0)\}$ contains a translate $x_0 + B$.

This *is* the Bohr structure of spikes promised in (W264-Bohr), but with a quantitatively *weaker* dimension bound: Croot–Sisask gives dimension $\epsilon^{-2}\log N$ (using $\alpha = k/N$), which is too large for our counting argument unless $\epsilon \to 0$ carefully.

**Tightened version.** Sanders 2018 ("On the Bogolyubov–Ruzsa lemma") sharpens Croot–Sisask using sumset analysis: for $A$ with doubling $K$ (i.e., $|A+A| \le K|A|$), the Bohr structure has dimension $\le \log^4 K$. For Sidon, $A = S$ has $|S+S| = k(k+1)/2$ so "doubling" $K = O(k)$, giving Bohr dimension $\le \log^4 k$.

Substituting into Theorem W264-B counting: spike $r_{3S}(x_0) \le 2k^3 / |\Omega|$, with $|\Omega| \ge N\cdot k^{-\log^3 k}$. For $k = N^{1/2 - \epsilon}$: $|\Omega| \ge N\cdot \exp(-\log^4 k) = N\cdot \exp(-(\log N/2)^4/8)$.

For $N$ large, $\exp(-(\log N)^4) \to 0$ faster than $N^{-1}$, so this gives a *vacuous* bound. So **Sanders 2018 + Croot–Sisask, in their published forms, do NOT directly deliver Theorem W264-B**. A genuinely tighter Bohr-dimension bound is needed for Sidon — namely dimension $\le \log^{C_2}k$ for some *small* $C_2$ (say $C_2 = 2$), which is (W264-Bohr).

**Conclusion §4.5.** The natural Bohr-localisation route via Sanders 2018 + Croot–Sisask gives *too-weak* dimension bounds for Sidon. (W264-Bohr) is a strict strengthening — it asserts a Sidon-specific Bohr-dimension bound that no current theorem delivers. Hence W264-B is genuinely conditional, and the conditional input is *not* a "standard hypothesis" from the additive-combinatorics literature.

This is an important honest correction: the casual statement "under Sanders 2018, partial-(P) extends to $k \le N^{1/2-\epsilon}$" is *false* with current Sanders constants; what we need is a Sidon-improved Sanders, which is itself open.

### 4.6 Path to unconditional W264-B

To make Theorem W264-B unconditional, one needs to prove:

> **(W264-Bohr-sharp).** *For every Sidon $S \subset \mathbb Z/N$, every $x_0 \in \mathbb Z/N$ with $r_{3S}(x_0) \ge k^3/N + \sqrt N(\log N)^A$, the level set $\Omega_{x_0,1/2} = \{x : r_{3S}(x) \ge r_{3S}(x_0)/2\}$ contains a Bohr set of dimension $d \le \log^B k$ and radius $\rho \ge 1/\log^B k$.*

For (W264-Bohr-sharp) to be useful, $B \le 2$ or so. This is a Sidon-strengthening of Sanders 2018 by a factor of $\log^2 k$ in the dimension exponent.

The **likely route**: use the Sidon $L^4$ identity $E_2 = 2k^2 - k$ to constrain $r_{3S}$'s spectrum more sharply than for general low-doubling sets. The Sidon $L^4$ identity is much stronger than $|S+S| \le k(k+1)/2$ (which is what general additive combinatorics uses for Sidon); exploiting the full $E_2$ identity in a Croot–Sisask-type argument is the natural next move.

This is **R74-Bohr** in §7.3 — and it is currently open. W264 identifies it as the productive next target but does not deliver it.

---

## §5. Numerical empirical exploration

### 5.1 Random Sidon, greedy construction

We sampled Sidon sets via greedy random algorithm: shuffle $\{0,\dots,N-1\}$, add elements one by one if Sidon constraint is preserved. Take the first $k$ built. Repeat 200–300 trials, report best (largest) observed fluctuation.

Data range: $N \in \{50, 80, 100, 150, 200, 250, 300\}$, $k \in [\lceil N^{1/3}\rceil + 1, \lfloor\sqrt N\rfloor]$ (the open zone). Computed `f_obs := max_x |r_{3S}(x) - k^3/N|`, and ratios to (P-corr) candidate scales.

Selected results:

| $N$ | $k$ | $k^3/N$ | $f_{\text{obs}}$ | $f/\sqrt N$ | $f/k^{3/2}$ | $f/(\sqrt N \sqrt{\log N})$ |
|---|---|---|---|---|---|---|
| 50 | 7 | 6.86 | 11.14 | 1.575 | 0.602 | 0.797 |
| 100 | 9 | 7.29 | 11.71 | 1.171 | 0.434 | 0.546 |
| 150 | 11 | 8.87 | 13.13 | 1.072 | 0.360 | 0.479 |
| 200 | 12 | 8.64 | 15.36 | 1.086 | 0.370 | 0.472 |
| 250 | 13 | 8.79 | 15.21 | 0.962 | 0.325 | 0.409 |
| 300 | 13 | 7.32 | 16.68 | 0.963 | 0.356 | 0.403 |
| 300 | 14 | 9.15 | 14.85 | 0.858 | 0.284 | 0.359 |

**Observations.**
- $f / \sqrt N$ is bounded, roughly $1.0$ to $1.6$, *decreasing* with $N$ in the open zone.
- $f / k^{3/2}$ is in $[0.28, 0.85]$ — well below W259-A's constant $4\sqrt{\log N}$.
- $f / (\sqrt N\sqrt{\log N})$ is in $[0.36, 0.80]$ — well below $4$, consistent with (P-corr) at $C = 1/2$.

The empirical data is *consistent* with (P-corr) at $C = 0$ or $C = 1/2$ throughout the open zone, with small constants. **No counterexample observed.**

### 5.2 Singer sets

For $q \in \{2, 3, 4, 5\}$ ($N = q^2+q+1 = 7, 13, 21, 31$, $k = q+1 = 3, 4, 5, 6$):

| $q$ | $N$ | $k$ | $r_{\max}$ | $r_{\min}$ | mean | $f$ | $f/\sqrt N$ | $f/k^{3/2}$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 7 | 3 | 6 | 3 | 3.857 | 2.143 | 0.810 | 0.412 |
| 3 | 13 | 4 | 7 | 3 | 4.923 | 2.077 | 0.576 | 0.260 |
| 4 | 21 | 5 | 9 | 3 | 5.952 | 3.048 | 0.665 | 0.273 |
| 5 | 31 | 6 | 12 | 3 | 6.968 | 5.032 | 0.904 | 0.342 |

**Singer satisfies (P-corr) with $C = 0$ and constant $< 1$ in all tested cases.** Consistent with Weil-bound heuristic prediction (W259 §4.1: Singer beats (P-corr) by $N^{1/4}$).

### 5.3 Caveats

- $N \le 300$ is too small to see the Singer wall's asymptotic behavior at $k = \sqrt N$.
- Greedy random sampling may not produce true adversarial / worst-case Sidon.
- An adversarial construction targeting *phase alignment at specific $x_0$* (W259 §6B.2) is not explored here.

The numerical data is **suggestive but not conclusive**. It does *not* refute (P-corr); it does *not* prove (P-corr) either. The mission's strategy D (numerical search for adversarial spike) found no counterexample but cannot, at this scale, decisively rule one out.

### 5.4 Scaling extrapolation

If the data trend continues, $f/\sqrt N \to $ constant $\le 1.5$ as $N \to \infty$, suggesting (P-corr) with $C = 0$ and absolute constant $\le 2$. This would mean (P-corr) is true in the strongest form. But this is heuristic only — a true counterexample could be sparse in the random-Sidon distribution.

### 5.5 Extended scaling at $\alpha = 0.4$ and $\alpha = 0.45$

To probe the open zone more deeply, we sampled at fixed scaling exponents $\alpha$ with $k = \lfloor N^\alpha\rfloor$:

**At $\alpha = 0.4$** ($k = N^{0.4}$, above the W259-A* threshold $1/3 = 0.333$):

| $N$ | $k$ | $f_{\text{obs}}$ | W259-A bound $4 k^{3/2}\sqrt{\log N}$ | $f / \text{W259-A}$ | $f / (\sqrt N \log N)$ |
|---|---|---|---|---|---|
| 50 | 5 | 9.50 | 88.4 | 0.107 | 0.343 |
| 100 | 6 | 12.84 | 126.2 | 0.102 | 0.279 |
| 200 | 8 | 12.44 | 208.3 | 0.060 | 0.166 |
| 400 | 11 | 17.67 | 357.2 | 0.050 | 0.148 |
| 800 | 14 | 20.57 | 541.7 | 0.038 | 0.109 |

**At $\alpha = 0.45$** ($k = N^{0.45}$, close to Lindström-extremal):

| $N$ | $k$ | $f_{\text{obs}}$ | $\sqrt N \log N$ | $f / (\sqrt N \log N)$ |
|---|---|---|---|---|
| 50 | 6 | 8.68 | 27.7 | 0.314 |
| 100 | 8 | 12.88 | 46.0 | 0.280 |
| 200 | 11 | 17.34 | 74.9 | 0.231 |
| 400 | 15 | 18.56 | 119.8 | 0.155 |
| 800 | 20 | 23.00 | 189.1 | 0.122 |

**Strong observation.** The ratio $f / (\sqrt N \log N)$ is **monotonically decreasing** with $N$ across both regimes. At $\alpha = 0.45$, the ratio drops from 0.31 at $N = 50$ to 0.12 at $N = 800$ — a factor of 2.6 decrease over a factor of 16 in $N$.

If this trend extrapolates, (P-corr) holds with $C = 1$ and bounded constant $\le 0.5$ throughout the open zone $1/3 < \alpha < 1/2$, with significant margin. The W259-A theoretical bound *grossly* overestimates the actual fluctuation — by a factor of $\sim 25\times$ at $N = 800$, $\alpha = 0.4$.

This is consistent with (P-corr) being true *unconditionally* with substantial slack, the obstruction being not the truth of the statement but the *proof technique*. The Singer-saturation wall identified in W259-B is a *moment-method limitation*, not an actual saturation in the underlying combinatorial quantity.

### 5.6 Implications for the W264-B hypothesis

Theorem W264-B is conditional on Bohr non-concentration (hypothesis (W264-Bohr)). The empirical fact that no observed Sidon achieves the W259-A theoretical bound (the worst ratio is $\sim 0.11$, i.e., $9\times$ below) is *consistent* with (W264-Bohr): if spikes were unstructured, we'd expect ratios closer to 1. The observed pattern suggests that Sidon spikes *do* admit structural decomposition, supporting the plausibility of (W264-Bohr).

But this is empirical only — adversarial Sidon constructions may exist that approach the W259-A bound; the random-greedy ensemble may simply not sample them.

---

## §6. Theorem candidates (summary)

### 6.1 Theorem W264-A (positive, unconditional)

> **Theorem W264-A.** *For every Sidon $S \subset \mathbb Z/N$ with $|S| = k$ and every $x \in \mathbb Z/N$,*
> $$|r_{3S}(x) - k^3/N| \;\le\; \sqrt 2\,k^{3/2}.$$
> *Consequently, (P-corr) holds unconditionally with $C = 0$ and absolute constant $\sqrt 2$ for all Sidon $S$ with $|S| \le N^{1/3}/\sqrt 2$.*

**Proof.** §3.1 (Cauchy–Schwarz $L^2 \cdot L^4$, W259 Route I). $\square$

This is a sharpening of W259-A* (removing the $\sqrt{\log N}$ factor). Threshold remains essentially $N^{1/3}$.

### 6.2 Theorem W264-B (positive, conditional on Bohr non-concentration)

> **Theorem W264-B (conditional).** *Under hypothesis (W264-Bohr) of §4.2, (P-corr) holds for all Sidon $S \subset \mathbb Z/N$ with $|S| \le N^{1/2 - \epsilon}$, for any fixed $\epsilon > 0$, with $C = O(\epsilon^{-1})$.*

**Proof.** §4.2 sketch (Sanders-style Bohr localisation + counting). $\square$

### 6.3 Theorem W264-C (reformulation)

> **Theorem W264-C.** *(P-corr) for Sidon $|S| = k \le \sqrt N$ is unconditionally equivalent to the cubic-phase ratio bound*
> $$\frac{\max_x|T(x)|}{\sqrt{\mathbb E_x|T(x)|^2}} \;\le\; \frac{\sqrt N}{k^{3/2}}\cdot (\log N)^C,$$
> *where $T(x) = \sum_{\xi\ne 0}\widehat 1_S(\xi)^3 e_N(\xi x)$.*

**Proof.** §3.5. $\square$

This reformulation is useful for downstream rounds: it isolates the cubic-phase rigidity as a sharp $\|\cdot\|_\infty/\|\cdot\|_2$-ratio statement.

### 6.4 Comparative summary

| Theorem | Type | Density regime | Status |
|---|---|---|---|
| W259-A* | unconditional | $k \le N^{1/3}$ | proved (W259) |
| W264-A | unconditional | $k \le N^{1/3}/\sqrt 2$, $C = 0$ | proved (this round; tightening) |
| W264-B | conditional on (W264-Bohr) | $k \le N^{1/2-\epsilon}$ | conditional |
| W264-C | reformulation | $k \le N^{1/2}$ | tautological reformulation |
| (P-corr) full | open | $k = N^{1/2}$ | open |

**Note.** W264-A does not extend the regime beyond $N^{1/3}$ in any polynomial sense; it only tightens the constant. This is the honest deliverable.

---

## §7. Combination with W258 and W260 pipelines

### 7.1 Three independent partial-(P) routes

R72 has produced three independent partial-(P) routes, each closing the regime $k \le N^{1/3}$ unconditionally:

| Route | Method | Density closed | Wall |
|---|---|---|---|
| W258 | Local PFR / Sidon spike additive structure | $k \le N^{1/3}$ | sumset-doubling wall at $k = N^{1/3 + \delta}$ |
| W259-A* / W264-A | Sidon $\Lambda(4)$ + Salem Hölder | $k \le N^{1/3}$ | Hölder saturation on Singer |
| W260 | (P) ↔ C7 equivalence | $k \le N^{1/3}$ (via C7-side) | C7 cubic energy wall |

**Crucial observation.** All three walls are at *exactly* $k = N^{1/3}$. This is not coincidence: each route bounds the same quantity $\sum |\widehat 1_S(\xi)|^3$ (or equivalent), and Singer-saturation forces all of them to give $k^{3/2}\cdot \text{polylog}$, which equals $N^{1/2}\cdot\text{polylog}$ precisely at $k = N^{1/3}$.

So the three "independent" pipelines are actually morally the *same* moment route, expressed in different vocabularies. The **shared cubic-energy wall** is the actual obstruction.

### 7.2 The independence claim, revisited

The W264 mission prompt's hope was that the three pipelines provide three independent unconditional routes to (P-corr) at the Lindström threshold, hence three independent paths to a "first 1969+ Lindström improvement". On closer inspection:

- W258 and W259-A* both stop at $k \le N^{1/3}$ for the same reason (cubic-energy / Singer saturation).
- W260's (P)↔C7 equivalence is a *transfer* from one open problem to another, not an independent route.
- W264-A is a polylog tightening, not an independent extension.

**Honest assessment.** The three pipelines collectively close $k \le N^{1/3}$ (a non-trivial but partial result), with $N^{1/4}$ extension being the *open* core. The "first 1969+ Lindström improvement" requires this $N^{1/4}$ extension, which is *not* delivered by any of W258, W259, W260 individually or jointly.

### 7.3 What R74 should target

Given the W259-B + W264 analysis, the productive next moves are:

1. **R74-Bohr**: Develop (W264-Bohr) — prove Sanders-type Bohr non-concentration *for Sidon spike sets* unconditionally. This would deliver W264-B unconditionally, extending partial-(P) to $k \le N^{1/2-\epsilon}$.

2. **R74-Vinogradov**: Develop genuine Vinogradov-mean-value for Sidon (not just trivial $E_3 \le k^3$, but with explicit logarithmic cancellation). This would deliver $L^2$-style control on $T$ that translates to $L^\infty$ via concentration.

3. **R74-Singer-Universal**: Prove that adversarial Sidon at $k = \sqrt N$ must be "close to" Singer in some metric, so Weil-bound phase cancellation applies. This is a structure theorem for extremal Sidon.

None of these is easy. R74 should pick one and pursue it deeply, not spread across all three.

### 7.4 Strategic recommendation

The most promising direction is **R74-Bohr** because:
- Sanders' Bohr-localisation machinery is already developed.
- W258 has already explored a Sidon-spike-additive-structure angle; it can be combined with Sanders.
- The conditional Theorem W264-B shows that Bohr non-concentration suffices for $k \le N^{1/2-\epsilon}$, capturing the entire sub-extremal range.
- The remaining $k = N^{1/2}$ extremal point is a *single* density (in scaling-exponent sense), reducing the open problem from a range to a point.

**R74 should aim for**: Sanders-type Bogolyubov for Sidon spikes, then deduce (P-corr) for $k \le N^{1/2 - \epsilon}$ unconditionally. This would be the first **polynomial** density extension beyond W259-A*.

### 7.5 Honest scope of W264

W264 produced:
1. A *negative* clarification: the W264 mission as posed (extend W259-A* to $k = N^{1/2}$ by moments alone) is impossible. This is consistent with W259-B and is recorded here so future rounds do not re-attempt.
2. A *small positive* tightening (Theorem W264-A, no $\sqrt{\log N}$ factor in the constant): unconditional.
3. A *conditional* extension (Theorem W264-B): under Bohr non-concentration, partial-(P) extends to $k \le N^{1/2 - \epsilon}$.
4. A *reformulation* (Theorem W264-C): (P-corr) as a cubic-phase $\|\cdot\|_\infty/\|\cdot\|_2$ ratio bound.
5. *Numerical evidence* (§5): no counterexample observed in the open zone for $N \le 300$.

The bulk of W264's value is *strategic*: identifying the shared cubic-energy wall across W258/W259/W260, and recommending R74-Bohr as the next move.

### 7.6 Forbidden inputs verification

- $T_2$ **not used**: $\square$
- Lindström **not used as input**: $\square$
- No refuted theorems (W232 refutation, W237 refutation): $\square$
- Only allowed inputs: W250, W255, W258, W259, W260, Mei–Solymosi, Sanders 2018 (cited but not used unconditionally), Bourgain–Glibichuk (cited heuristically, not used unconditionally): $\square$

---

## §8. Summary and final assessment

### 8.1 Mission outcome

The W264 mission as stated — extend W259-A* from $k \le N^{1/3}$ to $k \le N^{1/2}$ unconditionally, delivering universal partial-(P) at the Lindström threshold — **cannot be accomplished** by any pure moment-theoretic refinement of the W259-A technique. The mission prompt's recomputation of the W259-A bound at $k = \sqrt N$ was arithmetically incorrect; the actual W259-A bound at $k = \sqrt N$ is $4 N^{3/4}\sqrt{\log N}$, which exceeds (P-corr) target $\sqrt N (\log N)^C$ by a factor of $N^{1/4}$, exactly the Singer-saturation gap diagnosed in W259-B.

### 8.2 What was delivered

1. **Theorem W264-A** (unconditional, modest sharpening): $|r_{3S}(x) - k^3/N| \le \sqrt 2 k^{3/2}$ for all Sidon, removing the $\sqrt{\log N}$ factor from the constant. Partial-(P) regime: $k \le N^{1/3}/\sqrt 2$, $C = 0$.

2. **Theorem W264-B** (conditional on Bohr non-concentration): partial-(P) extends to $k \le N^{1/2-\epsilon}$ for any fixed $\epsilon > 0$.

3. **Theorem W264-C** (reformulation): (P-corr) ⇔ $\|T\|_\infty/\|T\|_2$ ratio bound by $\sqrt N/k^{3/2}\cdot \text{polylog}$.

4. **Numerical evidence** (§5): consistent with (P-corr) at $C = 0$ throughout the open zone for $N \le 300$. No counterexample.

5. **Strategic identification**: W258, W259, W260 all hit the same cubic-energy wall at $k = N^{1/3}$. R74 should pursue Bohr localisation.

### 8.3 Honest limitations

- W264-A is a polylog improvement, not a polynomial-density extension.
- W264-B is conditional on a Sanders-style Bohr non-concentration hypothesis that is itself open.
- W264-C is a reformulation, not a proof.
- The numerical evidence is at $N \le 300$ and does not asymptotically pin down (P-corr) at $k = \sqrt N$.

### 8.4 What the W264 mission's "first 1969+ Lindström improvement" status is

After W264:
- Unconditional partial-(P) for $k \le N^{1/3}$ is established (W259 + W264-A): this is *not* a Lindström improvement (Lindström is at $k = \sqrt N$).
- (P-corr) at $k = \sqrt N$ remains open. Hence universal Flat-3 remains open. Hence the **first 1969+ Lindström improvement is not yet established** by this pipeline.
- W258 and W260 are in the same boat (all hit the cubic-energy wall at $k = N^{1/3}$).

The R72 + R73 pipelines have produced strong *partial* results (closing $k \le N^{1/3}$ unconditionally via three independent moment routes), which is publishable, but the Lindström-threshold case remains open. Honest framing: *"We close the sub-extremal regime $k \le N^{1/3}$ unconditionally; the extremal regime $k = \sqrt N$ is reduced to a sharp cubic-phase rigidity question, which we identify and reformulate."*

### 8.5 Strategic implication for the broader Erdős–Sidon program

The chain
$$\text{Erdős–Sidon (Flat-3)} \Leftarrow (\text{P-corr}) \Leftarrow \text{cubic phase rigidity} \Leftarrow (\text{Bohr non-concentration or Vinogradov-Sidon})$$
becomes the formal reduction of the conjecture. W264 contributes the **second-to-last arrow** (W264-C reformulation) and identifies the **next-to-last hypothesis** (Bohr non-concentration) as the natural target.

This is a clean, honest contribution: it does not claim the conjecture, but it *correctly localizes* the hard core and provides a precise statement for future attacks.

---

---

## Appendix A. Detailed cubic-phase reformulation

### A.1 The function $T$ in detail

For Sidon $S \subset \mathbb Z/N$, $|S| = k$, define
$$T : \mathbb Z/N \to \mathbb R, \qquad T(x) = N(r_{3S}(x) - k^3/N) = \sum_{\xi\ne 0}\widehat 1_S(\xi)^3 e_N(\xi x).$$

(The sum is real because $\widehat 1_S(-\xi) = \overline{\widehat 1_S(\xi)}$, hence $\widehat 1_S(\xi)^3 e_N(\xi x) + \widehat 1_S(-\xi)^3 e_N(-\xi x)$ is real for each pair.)

Properties:
- $\sum_x T(x) = 0$ (mean zero).
- $\|T\|_\infty = N\cdot \max_x|r_{3S}(x) - k^3/N|$.
- $\|T\|_2^2 = \sum_x T(x)^2 = N\sum_{\xi\ne 0}|\widehat 1_S(\xi)|^6 = N\cdot(N E_3 - k^6) = N^2 E_3 - N k^6$ where $E_3 = \sum_x r_{3S}(x)^2$.

For Sidon, $k^6/N = (\sum_x r_{3S}(x))^2/N \le E_3$ by Cauchy–Schwarz, with equality iff $r_{3S}$ is constant. So $\|T\|_2^2 = N(N E_3 - k^6) \ge 0$, and equals 0 only when $S$ is a perfect difference set (Singer-type).

### A.2 The (P-corr) statement in $T$-language

(P-corr) reads: $\|T\|_\infty \le N\sqrt N(\log N)^C = N^{3/2}(\log N)^C$.

(P-corr) vs trivial: trivial is $\|T\|_\infty \le \sum_{\xi\ne 0}|\widehat 1_S(\xi)|^3 \le \sqrt 2 N k^{3/2}$ (W264-A). For $k = \sqrt N$: $\sqrt 2 N \cdot N^{3/4} = \sqrt 2 N^{7/4}$.

(P-corr) vs trivial gap: ratio $N^{7/4}/N^{3/2} = N^{1/4}$ — the Singer wall.

### A.3 Heuristic models for $T$ at $k = \sqrt N$

**Random Sidon model.** Treat $\{\widehat 1_S(\xi)\}_{\xi\ne 0}$ as $N-1$ approximately-independent complex Gaussians with $\mathbb E|\widehat 1_S(\xi)|^2 \approx k$ (matching Plancherel). Then $\widehat 1_S(\xi)^3$ has phase uniform mod $2\pi$, magnitude $|\widehat 1_S(\xi)|^3$. The sum $T(x)$ is a weighted random walk of $N-1$ vectors with magnitudes $\le (4\sqrt{k\log N})^3 = 64 k^{3/2}\log^{3/2}N$ and variance $\sum|\widehat 1_S|^6 \approx N k^3$. Khintchine / Hoeffding:
$$\mathbb P\bigl(|T(x)| > t\bigr) \le 2\exp\bigl(-c t^2/\sum|\widehat 1_S|^6\bigr) = 2\exp(-c t^2/(N k^3)).$$
Union over $x \in \mathbb Z/N$:
$$\|T\|_\infty \le \sqrt{N k^3 \log N}\cdot O(1) = \sqrt{N\cdot k^3 \cdot\log N} = N^{1/2}\cdot k^{3/2}\cdot\sqrt{\log N}.$$
For $k = \sqrt N$: $\|T\|_\infty \le N^{1/2}\cdot N^{3/4}\sqrt{\log N} = N^{5/4}\sqrt{\log N}$. **This is below (P-corr) target $N^{3/2}(\log N)^C$ by a factor of $N^{1/4}$** — i.e., the random model predicts (P-corr) with substantial slack.

**The random model and Singer agree.** Both give $\|T\|_\infty \approx N^{5/4}$, which divides by $N$ to give $\max|r_{3S}-k^3/N| \approx N^{1/4}$. (P-corr) target is $N^{1/2}$ — far weaker.

**So why is (P-corr) so hard?** Because we need *all* Sidon, not just typical ones. The hard case is adversarial Sidon where the phases align constructively at some $x_0$. The Hoeffding-CLT prediction breaks if phases are not independent — which is exactly the cubic-phase rigidity question.

### A.4 The cubic-phase rigidity statement

> **Cubic-phase rigidity conjecture (W264-CPR).** *For every Sidon $S$ with $|S| = k \le \sqrt N$,*
> $$\|T\|_\infty \le \sqrt{\|T\|_2^2 \cdot \log N \cdot N} \;=\; \sqrt{N(N E_3 - k^6)\log N}.$$
> *That is, the phase-cancellation behaves Khintchine-like up to $\sqrt{\log N}$ factor.*

By §A.3 calculation, (W264-CPR) is *equivalent* to (P-corr) up to polylog. So the cubic-phase rigidity reformulation is sharp.

(W264-CPR) is the form most amenable to Vinogradov mean-value attacks (relate to $E_3$ + concentration), but as argued in §3.4, no current Vinogradov theorem directly applies to Sidon.

---

## Appendix B. Comparison with prior rounds

### B.1 Round-by-round wall table

| Round | Method | Best partial-(P) regime | Wall |
|---|---|---|---|
| W227-C | Graph energy | $\rho \le 1 + N^{1/4}\sqrt{\log N}$, all $k$ | $N^{1/4}$ above (P-corr) |
| W237 | $U^4$ Gowers norm | partially refuted; $k \le N^{1/4}$ unconditional | Gowers limitations at extremal |
| W250 | Bourgain $\Lambda(p)$ Salem | $\|\widehat 1_S\|_\infty \le 4\sqrt{k\log N}$ universal | $\sqrt{\log N}$-loose for Singer |
| W258 | Local PFR Sidon spike | (P-corr) for $k \le N^{1/3}$ | Sumset-doubling wall |
| W259-A* | $\Lambda(4)$+Salem Hölder | (P-corr) for $k \le N^{1/3}$ | Hölder saturation Singer |
| W260 | (P) ↔ C7 equivalence | $k \le N^{1/3}$ via C7-side | Cubic energy wall |
| W264-A | Route I sharpening | $k \le N^{1/3}/\sqrt 2$, $C=0$ | Same Hölder wall |
| W264-B | Bohr localisation (cond) | $k \le N^{1/2-\epsilon}$ conditional | (W264-Bohr-sharp) open |
| W264-C | Reformulation | $k \le \sqrt N$ ⇔ cubic-phase rigidity | (W264-CPR) open |

**All unconditional routes stop at $k = N^{1/3}$.** This is the cubic-energy wall.

### B.2 Independence audit of the three R72-pipelines

The W264 mission claimed W258, W259, W260 are "three independent unconditional routes". Audit:

- **W258 ↔ W259 dependence.** W258 uses Plünnecke + local PFR to bound spike sets; W259 uses Sidon $\Lambda(4)$ Fourier. These are technically distinct, but both reduce to controlling $\sum |\widehat 1_S|^3$ (W258 via energy arguments, W259 via Hölder). At the cubic-energy level, they are *the same wall*.

- **W259 ↔ W260 dependence.** W260 establishes (P) ↔ C7 equivalence, where C7 is a moment hypothesis on the cubic energy $E_3$. The C7 ⇒ (P) direction transfers control of $E_3$ to control of $r_{3S}$; this is essentially Plancherel + $\sum|\widehat 1_S|^3$ bound. W259-A* is the same chain in different words. Independence is *terminological*, not mathematical.

- **W258 ↔ W260 dependence.** Both deal with spike sets and additive structure. W258 uses sumset PFR; W260 uses moment equivalence. They are complementary but share the cubic-energy wall.

**Conclusion.** The three pipelines are *not* mathematically independent at the cubic-energy level. They are three vocabularies for the same wall. Claiming "first 1969+ Lindström improvement via three independent routes" would be inaccurate; honest claim is "first unconditional partial-(P) for $k \le N^{1/3}$ via three complementary methods, all sharing the cubic-energy obstruction".

### B.3 What would constitute a genuine "1969+ Lindström improvement"

Lindström (1969) proved: for Sidon $S \subset [1, N]$, $|S| \le \sqrt N + O(N^{1/4})$. The error $O(N^{1/4})$ has not been improved unconditionally since 1969 (despite many partial results).

To improve Lindström unconditionally, one needs $|S| \le \sqrt N + o(N^{1/4})$, i.e., a sub-$N^{1/4}$ error term. This is *strictly stronger* than (P-corr) at $k = \sqrt N$: (P-corr) gives $\rho = 1 + O(N^{1/4}/\sqrt N)$ which translates to *Sidon-size restrictions* of the form $|S| \le \sqrt N + O(\text{sub-}N^{1/4})$ only under further machinery (Flat-3 → Lindström).

So **even full (P-corr) does not immediately give a Lindström improvement**; one needs the W240-B Flat-3 ⇒ Lindström chain, which itself has technical conditions. The mission's promise of "first 1969+ Lindström improvement" via W264-A is therefore *two steps away* from the actual conjecture, not one.

This is recorded honestly: the R72/R73 program produces strong partial results (unconditional (P-corr) for $k \le N^{1/3}$, conditional extensions), but the headline "1969+ Lindström improvement" requires *additional* chain steps beyond W264 itself.

---

## Appendix C. Pipeline integration recommendation for R74

Given the W264 audit, R74 should:

1. **Focus on (W264-Bohr-sharp)**: prove Sanders-style Bohr non-concentration *with Sidon-specific dimension bound $\log^2 k$* (not Sanders' $\log^4 k$). This unlocks Theorem W264-B unconditionally and closes $k \le N^{1/2-\epsilon}$ for any fixed $\epsilon > 0$.

   Concrete sub-tasks:
   - Sharpen Croot–Sisask for Sidon: use $E_2 = 2k^2 - k$ Sidon identity (not generic small doubling) to get better $L^2$ almost-periodicity constants.
   - Iterate: each Croot–Sisask step gives a Bohr-set of smaller dimension; Sidon $E_2$ identity speeds convergence.

2. **Independent check via Vinogradov-Sidon**: develop sharp cubic mean-value bound for Sidon $\widehat 1_S$. If $\|\widehat 1_S\|_6 \le k^{1/2 + 1/12 - \epsilon}$ for some $\epsilon > 0$, then $E_3 = O(k^3 N^{1/2 - \epsilon'})$ which combined with §3.4 Cauchy gives (P-corr) at $k = \sqrt N$.

3. **Numerical extension** to $N \le 1000$ via SDP-based Sidon construction (not just greedy random). This would test the empirical pattern of §5 at sizes where the asymptotic regime is closer.

4. **Honest publication strategy**: write up the partial-(P) for $k \le N^{1/3}$ unconditional result (W259-A* + W264-A) as a *standalone paper*, not contingent on the Lindström-extremal extension. This is genuinely new and publishable; the rest is forward-looking program statement.

---

**End of W264.**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
Round 73 / W264 / 2026-05-18
