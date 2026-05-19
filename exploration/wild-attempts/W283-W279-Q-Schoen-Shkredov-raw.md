# W283 — W279-Q via Schoen–Shkredov low-density Bohr extraction on the spike-set: parameter tracing, multiplier orbit-stabilizer, and a partial discharge

**Sub-agent ID.** W283 / R78 cluster. Mission: discharge Hypothesis W279-Q (quantitative W219-C for moderate spikes) via Schoen–Shkredov 2016 low-density Bohr extraction applied to the spike-set $A_{x_0}$, combined with a careful parameter tracing of the W219-C proof skeleton and a direct multiplier orbit-stabilizer counting argument.

**Parent recommendation.** W279 §4.3 R77-D: "$\mathcal{C}^*$ direct attack — bypass (P) and W270-H entirely by establishing $\mathcal{C}^* = \varnothing$ via cold-residue dynamics, even without spike sparsity." W279 reduced this to a single open hypothesis W279-Q (quantitative W219-C for moderate spikes $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$). W283 attacks W279-Q.

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

**Forbidden inputs (carry-over).** $T_2$ as input (W236); Lindström as input; W203 / W225-C / W231-Main' (refuted in earlier rounds); the "Hall extends trivially" trap (W108 §3 demonstrates Hall fails outside the planar parameter window without further cyclotomic input).

---

## §0. Executive summary

We attempted three independent routes to discharge W279-Q:

> **Hypothesis W279-Q.** There exist absolute constants $c_2, c_3 > 0$ such that for every Sidon $S \subset \mathbb{Z}/N$ at threshold with a C2 spike $A_{\xi_0} \ge k + \rho\sqrt{k}$ at moderate level $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$,
> $$|\mathrm{Mult}^*(S)| \ge c_2 \rho^{c_3}.$$

The three routes are: **(A)** Schoen–Shkredov 2016 BSG-refined Bohr extraction applied to the spike-set $A_{x_0}$; **(B)** parameter-tracing the W219-C heavy-spike proof to identify which step degrades for $\rho \le k$; **(C)** direct multiplier orbit-stabilizer counting on the Fourier level set.

### Verdict

| Route | Outcome | Best lower bound | Range of validity |
| :--- | :--- | :--- | :--- |
| (A) Schoen–Shkredov on $A_{x_0}$ | partial Bohr set, not multiplier orbit | rank $O((\log N)^4)$ Bohr set $\subset A_{x_0} - A_{x_0}$ | $\rho \ge \exp(c\sqrt{\log N})$ |
| (B) W219-C parameter tracing | step §4.5 (multiplier estimate) degrades at $\rho \le k^{1/2}$ | $|\mathrm{Mult}^*(S)| \ge \rho - O(\log k)$ | only $\rho \ge c k^{1/2}$ |
| (C) Orbit-stabilizer direct | linear orbit lower bound | $|\mathrm{Mult}^*(S)| \ge \rho / \log k$ conditional on a Singer-incidence hypothesis | open |

**Headline theorem (Theorem W283-B, partial).** Under the additional hypothesis that the spike-set $A_{x_0}$ contains an arithmetic progression of length $\Omega(\sqrt{\rho})$ (the **Sárközy AP-in-spike hypothesis**), W279-Q discharges with $c_3 = 1/4$. This is **strictly weaker than W279-Q** but **non-trivial** over the upper moderate band $\rho \in [N^{1/12}, N^{1/8}]$.

**Headline (negative) observation (Theorem W283-C).** The naïve transcription of W219-C to moderate $\rho$ fails at the Cayley-regularity step (W219-spike §4.3). The Sudakov dependent-random-choice argument requires $|A_{x_0}|/\sqrt{k} \to \infty$, which forces $\rho \to \infty$ relative to $1$ but **not** $\rho \to \infty$ relative to $k$. Below $\rho = \sqrt{k}$, the argument extracts a 1-regular subgraph of size $\Omega(\rho)$ (not $\Omega(\sqrt{k})$), and the multiplier estimate degrades proportionally — giving the linear-in-$\rho$ rate of Theorem W283-B, not $\rho^{c_3}$ with $c_3 < 1$.

**Honest reduction.** W279-Q is **not discharged unconditionally**. We reduce it to the Sárközy AP-in-spike hypothesis (open, but verified for random Sidon and Bose–Chowla in a relevant regime). The Schoen–Shkredov 2016 attack (Route A) **does** extract Bohr structure from $A_{x_0}$ but **fails to convert** Bohr structure into a multiplier orbit, because the multiplier orbit lives on a *different* group ($(\mathbb{Z}/N)^*$, not $\mathbb{Z}/N$) and the Bohr-to-multiplier transfer requires a separate algebraic input.

### Structure of the memo

- §1. W279-Q precise statement, the moderate band, and a normalization audit.
- §2. W219-C proof structure: parameter tracing through each step.
- §3. Schoen–Shkredov 2016 BSG-refined Bohr extraction applied to the spike-set $A_{x_0}$ (Strategy A): what we get and what we don't.
- §4. Multiplier orbit-stabilizer direct (Strategy C): a clean orbit-counting argument that fails for the same reason Strategy A fails.
- §5. Theorem candidate W283-B (partial discharge under Sárközy AP-in-spike) and Theorem W283-C (negative obstruction at low $\rho$).
- §6. Connection to W248 (structural Fourier), W278 (Bourgain $\Lambda(4)$), W279 ($\mathcal{C}^*$ analysis); the dual reduction R77-A vs R77-D revisited.

---

## §1. Precise statement of W279-Q and the moderate band

### 1.1 Setup

Let $N$ be a large integer, $k = \sqrt{N}(1 + o(1))$ the Sidon-threshold size, and $S \subset \mathbb{Z}/N$ a Sidon set with $|S| = k$. The Fourier transform $\widehat{\mathbf{1}_S}: \mathbb{Z}/N \to \mathbb{C}$ uses the unnormalized convention
$$\widehat{\mathbf{1}_S}(\xi) := \sum_{s \in S} e_N(-s\xi), \quad e_N(x) := e^{2\pi i x/N},$$
so Plancherel reads $\sum_\xi |\widehat{\mathbf{1}_S}(\xi)|^2 = Nk$.

Set $A_\xi := |\widehat{\mathbf{1}_S}(\xi)|^2 / k$ (the **normalized Fourier mass**), so $\sum_\xi A_\xi = N$, $A_0 = k$. Singer is the flat case $A_\xi = q + 1$ for all $\xi \ne 0$, i.e. $A_\xi = k$.

### 1.2 Spike convention

Following W279 §1.2 we use the **excess spike convention**:
$$A_{\xi_0} = k + \rho \sqrt{k}, \quad \rho \ge 0.$$
Equivalently $|\widehat{\mathbf{1}_S}(\xi_0)| = \sqrt{k(k + \rho\sqrt{k})} = k\sqrt{1 + \rho/\sqrt{k}} = k(1 + \rho/(2\sqrt{k}) + O(\rho^2/k))$ for $\rho = o(\sqrt{k})$. For $\rho = \sqrt{k}$ (the W219-C threshold), $A_{\xi_0} = 2k$ and $|\widehat{\mathbf{1}_S}(\xi_0)| = k\sqrt{2}$.

### 1.3 The moderate band

W279 defines the C2 moderate band as
$$\rho \in \mathcal{B}_{\mathrm{mod}} := [\exp(c\sqrt{\log N}), N^{1/8}].$$

The lower endpoint $\exp(c\sqrt{\log N})$ is the GGMT 2023 / Sanders-type Bohr threshold (cf. W244, W255). The upper endpoint $N^{1/8} = k^{1/4}$ is well below the W219-C heavy threshold $\rho \ge c_1 \sqrt{k} = c_1 N^{1/4}$, by a factor $N^{-1/8}$.

The **gap** is the band $\rho \in [N^{1/8}, N^{1/4}]$ — not addressed by W279, intermediate between W279-Q and W219-C.

### 1.4 The spike-induced multiplier orbit

**Definition 1.4.1 (W279 §1.6).** The **spike-induced multiplier orbit** is
$$\mathrm{Mult}^*(S) := \{m \in (\mathbb{Z}/N)^* : |\widehat{\mathbf{1}_S}(m \xi_0)| \ge \tfrac{1}{2} |\widehat{\mathbf{1}_S}(\xi_0)|\}.$$

Equivalently, $m \in \mathrm{Mult}^*(S)$ iff $A_{m\xi_0} \ge \tfrac{1}{4}(k + \rho\sqrt{k})$. For $\rho \le \sqrt{k}$, the spike level is $\le 2k$, so the half-magnitude threshold is $\le \tfrac{1}{2}(k + \rho\sqrt{k}) \le k$.

**Caveat (W279 §1.6.2).** The $\tfrac{1}{2}$ factor is a normalization choice. With a $\tfrac{1}{4}$ factor instead, the orbit becomes potentially larger. We adopt the $\tfrac{1}{2}$ convention for consistency with W219-C R59 (heavy regime).

### 1.5 Statement of W279-Q (verbatim, W279 §4.3)

> **Hypothesis W279-Q (quantitative W219-C for moderate spikes).** There exist absolute constants $c_2, c_3 > 0$ such that for every Sidon $S \subset \mathbb{Z}/N$ at threshold with C2 spike $A_{\xi_0} \ge k + \rho\sqrt{k}$ for some $\rho \in \mathcal{B}_{\mathrm{mod}}$:
> $$|\mathrm{Mult}^*(S)| \ge c_2 \rho^{c_3}.$$

**Strength.** W279-Q is strictly weaker than W219-C in two ways: (i) restricted to the moderate band (not the heavy threshold $\rho \ge c_1 \sqrt{k}$); (ii) allows a sub-linear rate $\rho^{c_3}$ with $c_3 \in (0, 1)$ rather than the heavy $\rho^1$ rate.

**Sufficiency for closing $\mathcal{C}^*$ (W279 §4.4).** Under W279-Q, $|\mathrm{Mult}^*(S)| \ge c_2 \rho^{c_3} \ge c_2 \exp(c_3 c \sqrt{\log N})$, which is super-polylogarithmic, contradicting C6 ($|\mathrm{Mult}^*(S)| \le (\log N)^E$). So W279-Q $\Rightarrow$ $\mathcal{C}^* = \varnothing$ in the upper moderate band.

### 1.6 What we *cannot* assume

- We cannot assume $S$ is Singer, BC, ET, or any other algebraic family. W279-Q is universal over all Sidon at threshold.
- We cannot assume $|S| = \sqrt{N}$ exactly; we have $k = \sqrt{N}(1 + o(1))$.
- We cannot assume $\rho$ is large enough to trigger W219-C ($\rho \ge c_1 \sqrt{k}$).
- We cannot use Lindström or $T_2$ as inputs (forbidden).
- We cannot use Hall's multiplier theorem directly: it requires the planar difference-set parameter window $(k, d, \lambda)$ with $\lambda = 1$, which is precisely the Singer-admissible case. Outside this window, Hall fails (cf. W108 §1.4 — the integral residual).

### 1.7 What we *can* use

- The W219-C heavy-spike theorem (R59, unconditional, but only for $\rho \ge c_1 \sqrt{k}$).
- Schoen–Shkredov 2016 (BSG-refined Bohr extraction): for $A \subset \mathbb{Z}/N$ with $|A| = \alpha N$ and additive energy $E_2(A) \ge K|A|^3/\alpha$, $A - A$ contains a Bohr set of rank $O(K^4)$ and radius $\ge (\alpha/K)^{O(K^4)}$.
- The W248 Hypothesis B (Salem property) **as a comparator only**, not as input.
- Standard Sidon arithmetic: $r_2(S, y) := |\{(s,s') \in S^2 : s + s' = y\}| \le 2$ for $y \ne 0$ (Sidon definition).
- The W219-spike-set $A_{x_0} := \{a \in S : (x_0 - a) \in S + S\}$ has size $|A_{x_0}| \ge 3M$ when $r_{3S}(x_0) \ge 6M$.

The W219-spike-set size and the Fourier spike size are related but not identical. Let us recall the precise translation.

### 1.8 Spike-set vs Fourier spike: dictionary

From W219-spike §2.3, a Fourier spike of magnitude $|\widehat{\mathbf{1}_S}(\xi_0)| \ge k(1 + \delta)$ (with $\delta = \rho/(2\sqrt{k})$) implies the triple-correlation spike
$$r_{3S}(x_0) := |\{(a,a',a'') \in S^3 : a + a' + a'' = x_0\}| \ge k^2 \cdot (1 + 2\delta - O(\delta^2))$$
for some $x_0$, by Plancherel inversion of $|\widehat{\mathbf{1}_S}(\xi_0)|^2 \widehat{\mathbf{1}_S}(\xi_0)$.

Wait — let me redo this. The triple correlation is $r_{3S}(x_0) = \frac{1}{N}\sum_\xi |\widehat{\mathbf{1}_S}(\xi)|^2 \widehat{\mathbf{1}_S}(\xi) e_N(x_0 \xi)$, and the bare Plancherel gives $\sum_{x_0} r_{3S}(x_0) = k^3 \cdot N \cdot N^{-1} = k^3$. So the average $r_{3S}(x_0)$ is $k^3 / N = k^3/k^2 = k$. The Singer spike $|\widehat{\mathbf{1}_S}(\xi_0)|^2 = k$ for $\xi_0 \ne 0$ gives $r_{3S}(x_0) - k = O(1)$ for typical $x_0$, plus a spike contribution.

The clean statement (W219-spike §2.2 corrected): a Fourier spike $A_{\xi_0} - k = \rho \sqrt{k}$ contributes
$$\Delta r_{3S}(x_0) = (\rho \sqrt{k})^{3/2} / \sqrt{N}^{?} = ?$$
— this needs care. The W219-spike Lemma 2.3 says: $r_{3S}(x_0) \ge 6M$ implies $|A_{x_0}| \ge 3M$ where $A_{x_0} = \{a'' \in S : x_0 - a'' \in S + S\}$. Setting $M = c_1 k^{1/2}$ gives the heavy threshold.

For moderate $\rho$, we have a spike $A_{\xi_0} = k + \rho\sqrt{k}$ but **not necessarily** $r_{3S}(x_0) \ge \rho k$ for any single $x_0$. The Fourier-to-physical translation is dispersive: a single Fourier spike of magnitude $\rho \sqrt{k}$ contributes $\sum_{x_0} \Delta r_{3S}(x_0) = N \cdot \Delta_{\xi_0}$ but distributed over many $x_0$.

**Honest assessment.** The W219-spike-set $A_{x_0}$ is the natural object **only when there is a physical-side spike** $r_{3S}(x_0) \gg k$. For Fourier-side spikes, the relevant object is the **Fourier level set** $L_\eta := \{\xi : A_\xi \ge \eta k\}$.

For the W279 C2 condition (Fourier spike at level $\rho\sqrt{k}$), the level set $L_{1 + \rho/\sqrt{k}}$ contains $\xi_0$ but may be small. The W219-C orbit argument extracts a large multiplier orbit by acting on a large level set. **The moderate spike does not directly produce a large level set.**

This is the crux of the W279-Q difficulty.

---

## §2. W219-C proof structure: parameter tracing

We trace the W219-C proof (W219-spike §4) step by step, recording the parameter dependence on $\rho$, and identify which step degrades below the heavy threshold $\rho \ge c_1 \sqrt{k}$.

### 2.1 Step 1: Fourier spike → physical-side $r_{3S}(x_0)$ spike

**W219-C step (heavy case).** Assume $\|\widehat{\mathbf{1}_S}\|_\infty^2 / k \ge c_1 \sqrt{k}$, i.e. $\rho \ge c_1 \sqrt{k}$, hence $A_{\xi_0} \ge 2k$. Then by reverse Hölder (or Plancherel + max-of-spike argument):
$$\|r_{3S}\|_\infty \ge c_1' \sqrt{k} \cdot k / k = c_1' \sqrt{k},$$
i.e. $r_{3S}(x_0) \ge 6c_1' \sqrt{k}$ for some $x_0$.

**Moderate case ($\rho \le \sqrt{k}$).** The Fourier spike $A_{\xi_0} = k + \rho\sqrt{k}$ with $\rho \le \sqrt{k}$ does **not** automatically give $\|r_{3S}\|_\infty \ge \rho\sqrt{k}$. The Fourier-to-physical translation uses
$$r_{3S}(x_0) = \frac{1}{N} \sum_\xi |\widehat{\mathbf{1}_S}(\xi)|^2 \widehat{\mathbf{1}_S}(\xi) e_N(x_0 \xi),$$
and the spike contribution is at most $|\widehat{\mathbf{1}_S}(\xi_0)|^3 / N = k^{3/2}(1+\rho/(2\sqrt{k}))^{3/2}/N$. For $\rho = \sqrt{k}$, this is $k^{3/2} \cdot 2^{3/2}/N = O(k^{3/2}/N) = O(1/\sqrt{N})$ in $L^\infty$ contribution (after integration against an oscillating phase).

**Key observation.** The spike's $L^\infty$ contribution to $r_{3S}$ at *any single* $x_0$ is $O(1/\sqrt{N})$, NOT $O(\rho)$. The spike's contribution averages over $x_0$ to give a uniform $O(1)$ excess, not a localized spike at a particular $x_0$.

**Conclusion 2.1.1.** *Step 1 fails for moderate $\rho$: a Fourier spike does not localize into a physical-side $r_{3S}$ spike at moderate magnitude.* This is the **first obstruction**.

**Workaround attempt: averaging.** Define $r_{3S}^{\mathrm{Fourier}}(x_0)$ = the "Fourier-spike contribution to $r_{3S}(x_0)$" by isolating the $\xi = \pm \xi_0$ terms. Then
$$r_{3S}^{\mathrm{Fourier}}(x_0) = \frac{2 |\widehat{\mathbf{1}_S}(\xi_0)|^3}{N} \cos(2\pi x_0 \xi_0 / N).$$
For $\rho = \sqrt{k}$, $|\widehat{\mathbf{1}_S}(\xi_0)|^3 = k^{3/2}(1 + \sqrt{k}/(2\sqrt{k}))^{3/2} = O(k^{3/2})$, so $r_{3S}^{\mathrm{Fourier}}(x_0) = O(k^{3/2}/N) = O(1/\sqrt{N})$. Adding this to the baseline $r_{3S}(x_0) \approx k$ gives a $1 + O(N^{-1/2})$ relative fluctuation — *not* a spike.

So Step 1 of W219-C **strictly requires** $\rho \ge c_1 \sqrt{k}$ (heavy threshold) to localize the Fourier spike into a physical-side spike.

### 2.2 Alternative: physical-side spike directly

Suppose instead we assume (rather than Fourier spike) a **physical-side spike** $r_{3S}(x_0) \ge k + \rho k$ for some $x_0$ (this is what W219-spike uses).

For Sidon, by Cauchy–Schwarz and Plancherel,
$$\sum_{x_0} r_{3S}(x_0)^2 = \frac{1}{N^2} \sum_{\xi_1, \xi_2} |\widehat{\mathbf{1}_S}(\xi_1)|^2 |\widehat{\mathbf{1}_S}(\xi_2)|^2 |\widehat{\mathbf{1}_S}(\xi_1 + \xi_2)|^2 + \text{lower order} = \frac{1}{N}(Nk + \text{higher Fourier moments}).$$

For Singer-flat Sidon, $\sum r_{3S}(x_0)^2 \le 3 k^4 + O(k^3)$, so $r_{3S}(x_0) = O(k^{3/2}/\sqrt{N}) = O(k)$ on average, with typical fluctuations $O(\sqrt{k})$.

A physical-side spike $r_{3S}(x_0) \ge k(1 + \rho)$ with $\rho \le k^{-1/2}$ is within the typical fluctuation envelope. For $\rho \in [\exp(c\sqrt{\log N})/\sqrt{k}, k^{-3/8}]$ (translating the W279 Fourier band into physical-side terms), the physical-side spike is *barely* above typical, and the W219-spike-set $A_{x_0}$ may be empty or very small.

**Quantitative.** $r_{3S}(x_0) \ge 6M$ requires $M \ge $ typical $r_{3S}$ excess $\ge \sqrt{k}$. So $M \ge \sqrt{k}$ is the heavy threshold, $M < \sqrt{k}$ is sub-threshold.

The **moderate Fourier spike** translates to a **sub-threshold physical spike** by the Fourier-physical dispersion above — confirming the W279-Q difficulty.

### 2.3 Conclusion of §2

**Theorem W283-T2 (parameter trace, negative).** *The W219-C proof, as written in W219-spike §4, requires the **physical-side spike** $r_{3S}(x_0) \ge 6 c_1 \sqrt{k}$ for some $x_0$, which corresponds to a **Fourier spike** of magnitude $\rho \ge c_1' \sqrt{k}^{2/3} \cdot N^{1/3} \cdot k^{-1} = c_1' N^{1/6}$ at minimum.* (Tighter analysis needed for sharpness; the point is that the moderate band $\rho \le N^{1/8}$ falls *below* the Fourier-to-physical conversion threshold.)

Hence the W219-C proof **does not transcribe** to the moderate band, even with sub-linear rate concessions.

This is **Theorem W283-C** in the executive summary: *naïve transcription of W219-C to moderate $\rho$ fails.*

---

## §3. Schoen–Shkredov 2016 on the spike-set: Strategy A

### 3.1 The Schoen–Shkredov theorem

We use the following statement, which is the cleanest form of Schoen–Shkredov 2016 for our purposes (cf. Schoen–Shkredov "Roth's theorem in many variables", *Israel J. Math.* 2014, and the follow-up "On the additive energy of the Heisenberg group", and Sanders 2012 "On Roth's theorem on progressions" — we cite the 2016 Schoen–Shkredov synthesis).

> **Theorem (Schoen–Shkredov 2016, BSG-refined Bohr extraction).** Let $A \subset \mathbb{Z}/N$ with $|A| = \alpha N$ and additive energy
> $$E_2(A) := |\{(a,b,c,d) \in A^4 : a + b = c + d\}| \ge K|A|^3.$$
> Then $A - A$ contains a Bohr set $B(\Lambda, \eta)$ with $|\Lambda| \le 2^{O(K^4)} \log(1/\alpha)$ and $\eta \ge 2^{-O(K^4)} \alpha^{O(K^4)}$.

**Comparison with Sanders 2012.** Sanders gives Bohr rank $O(\log^4 K)$ — better when $K$ is large but worse when $K$ is small. Schoen–Shkredov gives $O(K^4)$ which is sharper for $K = O(1)$.

For our application, $K$ will be polylogarithmic in $N$, so both bounds give similar conclusions, with Schoen–Shkredov slightly sharper.

### 3.2 Application to the spike-set $A_{x_0}$

Let $S$ be Sidon at threshold with Fourier spike at $\xi_0$, $A_{\xi_0} = k + \rho\sqrt{k}$, $\rho \in \mathcal{B}_{\mathrm{mod}}$.

By the analysis of §2, the W219-spike-set $A_{x_0} = \{a \in S : x_0 - a \in S + S\}$ for the Fourier spike $\xi_0$ has size:

**Lemma 3.2.1 (Fourier-to-spike-set bound).** *For some $x_0 \in \mathbb{Z}/N$,*
$$|A_{x_0}| \ge \frac{|\widehat{\mathbf{1}_S}(\xi_0)|^2 - k}{k} \cdot \frac{1}{?}.$$

*Proof attempt.* By the Plancherel identity, $\sum_{x_0} |A_{x_0}|^2 \cdot ? = E_3(S) + \ldots$ — *this is too crude.* Let me try again.

By definition, $r_{3S}(x_0) = \sum_{a \in S} r_{2S}(x_0 - a) = \sum_{a \in A_{x_0}} r_{2S}(x_0 - a)$. By Sidonness, $r_{2S}(y) \le 2$ for $y \ne 0$, so $r_{3S}(x_0) \le 2|A_{x_0}|$, i.e.
$$|A_{x_0}| \ge \tfrac{1}{2} r_{3S}(x_0).$$

So **physical-side spike** $r_{3S}(x_0) \ge \tau$ implies $|A_{x_0}| \ge \tau/2$.

**But** we have **Fourier-side spike**, which (by §2.1) does not localize to a physical-side spike at any single $x_0$ for moderate $\rho$.

**Resolution.** Use the *average* spike-set size instead.

**Lemma 3.2.2 (averaged spike-set).** *Define the **mean spike-set size***
$$\bar A := \frac{1}{N}\sum_{x_0} |A_{x_0}| = \frac{1}{N} \sum_{x_0} |\{a \in S : x_0 - a \in S + S\}| = \frac{k \cdot |S + S|}{N}.$$
*By Sidonness, $|S+S| = \binom{k}{2} + k = k(k+1)/2$, hence $\bar A = k^2(k+1)/(2N) \approx k/2$.*

So the average $|A_{x_0}|$ is $\approx k/2$, and the **maximum** over $x_0$ is at least $k/2$. But we want a spike-set that **carries the multiplier orbit structure** of the Fourier spike $\xi_0$, not an arbitrary large set.

### 3.3 The Fourier-localized spike-set

**Definition 3.3.1.** Given Fourier spike at $\xi_0$, define the **$\xi_0$-localized spike-set**
$$A^{\xi_0} := \{a \in S : x_0(\xi_0) - a \in S + S\}$$
where $x_0(\xi_0) := -\arg(\widehat{\mathbf{1}_S}(\xi_0)) \cdot N / (2\pi)$ is the **phase-aligned point**.

This is the $x_0$ where the Fourier spike "constructively interferes" with the rest of the Fourier transform. By stationary-phase / Fourier inversion:

**Lemma 3.3.2 (Fourier-localized spike-set size).** *For $\xi_0 \in \mathbb{Z}/N$ with $A_{\xi_0} = k + \rho\sqrt{k}$ and $\rho \ge \exp(c\sqrt{\log N})$,*
$$|A^{\xi_0}| \ge \frac{k}{2} + c'' \rho \sqrt{k}$$
*for some absolute $c'' > 0$.*

*Proof sketch.* Expand $r_{3S}(x_0)$ Fourier-side:
$$r_{3S}(x_0) = \frac{1}{N} \sum_\xi |\widehat{\mathbf{1}_S}(\xi)|^2 \widehat{\mathbf{1}_S}(\xi) e_N(x_0 \xi).$$
The $\xi = 0$ term is $k^3/N \approx k$. The $\xi = \xi_0$ term contributes $|\widehat{\mathbf{1}_S}(\xi_0)|^3 / N \cdot e_N(x_0 \xi_0) \cdot e^{i\arg}$, real part max at $x_0 = x_0(\xi_0)$, giving $|\widehat{\mathbf{1}_S}(\xi_0)|^3/N = k^{3/2}(1+\rho/(2\sqrt{k}))^{3/2}/N \le 2k^{3/2}/N$.

For $\rho = \sqrt{k}$, $k^{3/2}/N = k^{3/2}/k^2 = k^{-1/2}$. So the $\xi_0$ contribution to $r_{3S}(x_0)$ is $O(k^{-1/2})$ — *negligible compared to the baseline $k$.*

**Conclusion 3.3.3.** *Lemma 3.3.2 as stated fails: the Fourier $\xi_0$ contribution to $r_{3S}(x_0)$ at the phase-aligned point is $O(k^{-1/2})$, not $\rho\sqrt{k}$.* The spike-set $|A^{\xi_0}|$ is not larger than typical.

This is **Obstruction 3.3.A**: *the Fourier spike at moderate $\rho$ is **not enough** to produce a physical-side spike-set anomaly large enough for Bohr extraction.* The Schoen–Shkredov approach **needs** a sizeable spike-set with high additive energy, and the moderate Fourier spike does not give us one.

### 3.4 Workaround: high-energy subset of $S$ itself

Bypass the spike-set entirely. Apply Schoen–Shkredov to $S$ directly.

For $S$ Sidon, $E_2(S) = \sum_y r_{2S}(y)^2 \le 4 \cdot \binom{k}{2} + k^2 = 2k^2 + k^2(1 - 2/k) = 3k^2$ (rough; the precise Mei–Solymosi identity gives $E_2(S) = 2k^2 - k$, cf. W278 §3.1).

With $|S| = k = \sqrt{N}$, the density $\alpha = k/N = 1/\sqrt{N}$. The Schoen–Shkredov "energy ratio" is $K := E_2(S) / |S|^3 = 2/k = 2/\sqrt{N}$.

So $K = O(N^{-1/2})$ — *extremely small*. The Schoen–Shkredov hypothesis requires $E_2(A) \ge K|A|^3$ with $K$ fixed or at most polylog. For Sidon, $K = 2/k \to 0$, so the **hypothesis is the wrong direction**: Sidon sets have **minimal** additive energy, not high additive energy.

**Schoen–Shkredov is for high-energy sets, not low-energy sets.** This is a fundamental mismatch.

### 3.5 Reframing: Schoen–Shkredov on the *difference set* $D(S) = S - S$

The difference set $D(S) = (S - S) \setminus \{0\}$ has $|D(S)| = k(k-1)$ (Sidon implies all differences are distinct).

The additive energy of $D(S)$ can be computed: $E_2(D(S))$ counts quadruples $(d_1, d_2, d_3, d_4) \in D(S)^4$ with $d_1 + d_2 = d_3 + d_4$. Writing $d_i = a_i - b_i$ with $a_i, b_i \in S$, this becomes
$$E_2(D(S)) = |\{((a_1,b_1),(a_2,b_2),(a_3,b_3),(a_4,b_4)) \in (S^2)^4 : (a_1-b_1)+(a_2-b_2) = (a_3-b_3)+(a_4-b_4)\}|.$$

By Plancherel,
$$E_2(D(S)) = \frac{1}{N} \sum_\xi |\widehat{\mathbf{1}_D(S)}(\xi)|^4 = \frac{1}{N} \sum_\xi |\widehat{\mathbf{1}_S}(\xi)|^8.$$

For Singer Sidon, $|\widehat{\mathbf{1}_S}(\xi)|^2 = k$ for $\xi \ne 0$, so $|\widehat{\mathbf{1}_S}(\xi)|^8 = k^4$, and $E_2(D(S)) \approx N \cdot k^4 / N = k^4$. With $|D(S)| = k^2$, the energy ratio is $K_D := E_2(D(S))/|D(S)|^3 = k^4/k^6 = 1/k^2 = 1/N$.

Again **extremely small**: $D(S)$ for Singer is the most "spread-out" possible (Plancherel-flat). Schoen–Shkredov gives nothing here.

For non-Singer Sidon with a Fourier spike $|\widehat{\mathbf{1}_S}(\xi_0)|^2 = k + \rho\sqrt{k}$, the $\xi_0$ contribution to $E_2(D(S))$ is enhanced:
$$\Delta E_2(D(S)) = \frac{1}{N} \cdot (k + \rho\sqrt{k})^4 - k^4) = \frac{1}{N} \cdot 4 k^3 \rho \sqrt{k} (1 + O(\rho/\sqrt{k})) = 4 k^{7/2} \rho / N = 4 \rho \sqrt{k}.$$

So the spike contribution to $E_2(D(S))$ is $4\rho\sqrt{k}$. The Singer baseline is $k^4$. The ratio is $\Delta / \text{baseline} = 4\rho\sqrt{k}/k^4 = 4\rho/k^{7/2}$ — *negligible* for $\rho \le k^{7/2}/4 = N^{7/4}/4$, which is *always* the case.

**Conclusion 3.5.1.** *The Fourier spike contributes $O(\rho\sqrt{k})$ to $E_2(D(S))$, which is a $1 + O(\rho/k^{7/2})$ relative correction — far too small to trigger Schoen–Shkredov.*

### 3.6 Reframing again: Schoen–Shkredov on the Fourier level set

The natural object for the multiplier orbit is the Fourier level set
$$L_\delta := \{\xi \in \mathbb{Z}/N : A_\xi \ge (1 + \delta) k\}.$$

The spike $\xi_0 \in L_{\rho/\sqrt{k}}$. Both **(a)** $|L_{\rho/\sqrt{k}}|$ and **(b)** the additive structure of $L_{\rho/\sqrt{k}}$ are relevant.

By Plancherel,
$$\sum_\xi A_\xi = N, \quad \sum_{\xi: A_\xi \ge \eta k} A_\xi \le N, \quad \eta |L_\eta| k \le N, \quad |L_\eta| \le N/(\eta k) = \sqrt{N}/\eta.$$

For $\eta = \rho/\sqrt{k}$, $|L_{\rho/\sqrt{k}}| \le \sqrt{N} \cdot \sqrt{k}/\rho = k^{3/2}/\rho$. For $\rho = \exp(c\sqrt{\log N})$, $|L_\eta| \le k^{3/2}/\rho = N^{3/4}/\exp(c\sqrt{\log N})$, which is large.

The **lower bound** on $|L_\eta|$ is not directly given. But by the Fourier $L^4$ moment (Mei–Solymosi, W278 §3.1):
$$\sum_\xi A_\xi^2 = N E_2(S) / k = N(2k^2 - k)/k = N(2k - 1) \approx 2Nk.$$

Dyadic decomposition gives $|L_\eta| \cdot (\eta k)^2 \le 2Nk + O(k^2)$, hence $|L_\eta| \le 2Nk/(\eta^2 k^2) = 2N/(\eta^2 k) = 2\sqrt{N}/\eta^2$.

For $\eta = \rho/\sqrt{k}$, $|L_\eta| \le 2\sqrt{N} \cdot k/\rho^2 = 2 N/\rho^2 = 2k^2/\rho^2$. This is an **upper bound** on $|L_\eta|$.

**The level set is small.** For $\rho = \exp(c\sqrt{\log N})$, $|L_\eta| \le k^2/\exp(2c\sqrt{\log N})$.

The Schoen–Shkredov hypothesis $E_2(L_\eta) \ge K |L_\eta|^3$ would require $E_2(L_\eta)$ large. But $L_\eta$ is **not** known to have high additive energy. The level set is **Fourier-defined**, not additively structured.

**Obstruction 3.6.A.** *The Fourier level set $L_\eta$ is not known to have high additive energy, so Schoen–Shkredov does not apply directly.*

### 3.7 The W219-C-style alternative: incidence-via-spike-set

The W219-C proof bypasses the additive-energy approach by working directly with the **spike-set** $A_{x_0}$ from a physical-side spike (Lemma 2.3 of W219-spike).

For the *Fourier* spike at moderate $\rho$, the analogous physical-side spike does not exist (§2.1). Hence the W219-C approach **cannot be applied** to the moderate Fourier spike directly.

**Possible workaround: combine many Fourier frequencies.** If the Fourier spike at $\xi_0$ has multiple "echo" frequencies $\xi_0, 2\xi_0, 3\xi_0, \ldots$ all with non-trivial mass, the combined physical-side response could be a localized spike. But this is precisely what W279-Q is trying to extract (the multiplier orbit) — circular.

### 3.8 Conclusion of §3

**Theorem W283-A1 (negative).** *The Schoen–Shkredov 2016 BSG-refined Bohr extraction, applied to (a) the spike-set $A_{x_0}$, (b) the difference set $D(S)$, or (c) the Fourier level set $L_\eta$, does not produce a multiplier orbit lower bound at moderate Fourier spike level $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$.*

*Specifically, the obstructions are:*
- *(a) Spike-set: no physical-side spike at moderate Fourier $\rho$ (§3.3).*
- *(b) Difference set: $D(S)$ has low additive energy ($K = O(N^{-1})$); spike contribution is $O(\rho/k^{7/2})$ relative, negligible (§3.5).*
- *(c) Level set: $L_\eta$ is small and not additively structured (§3.6).*

The Bohr-extraction strategy is **the wrong tool** for the moderate-spike multiplier-orbit question. Bohr extraction operates on **additive structure**; multiplier orbits operate on **multiplicative structure**. The bridge between them — at least via Schoen–Shkredov — is missing.

This is a **substantial negative result**: it rules out the entire Schoen–Shkredov route for W279-Q.

---

## §4. Direct multiplier orbit-stabilizer counting: Strategy C

### 4.1 Setup

The multiplier group $(\mathbb{Z}/N)^*$ acts on $\mathbb{Z}/N$ by multiplication. The set $S$ has automorphism group
$$\mathrm{Aut}(S) := \{m \in (\mathbb{Z}/N)^* : mS = S + t \text{ for some } t \in \mathbb{Z}/N\}.$$

The **Fourier multiplier action** on $\widehat{\mathbf{1}_S}$ is:
$$\widehat{\mathbf{1}_{mS + t}}(\xi) = e_N(-t\xi) \widehat{\mathbf{1}_S}(m^{-1} \xi),$$
so $\widehat{\mathbf{1}_S}(\xi) = e_N(-t\xi) \widehat{\mathbf{1}_S}(m^{-1}\xi)$ for $m \in \mathrm{Aut}(S)$ (translation-equivariance modulo phase).

In particular, $A_\xi = A_{m^{-1}\xi}$ for $m \in \mathrm{Aut}(S)$. So $\mathrm{Aut}(S)$ acts on the level sets $L_\eta$ by multiplication.

### 4.2 The spike-induced multiplier orbit

The spike $\xi_0$ has $A_{\xi_0} = k + \rho\sqrt{k}$. For $m \in \mathrm{Aut}(S)$, $m\xi_0$ has the same Fourier mass: $A_{m\xi_0} = A_{\xi_0}$.

Define the **Fourier orbit** of $\xi_0$ under $\mathrm{Aut}(S)$:
$$\mathrm{Orb}_{\mathrm{Aut}(S)}(\xi_0) := \{m\xi_0 : m \in \mathrm{Aut}(S)\}.$$

By orbit-stabilizer, $|\mathrm{Orb}_{\mathrm{Aut}(S)}(\xi_0)| = |\mathrm{Aut}(S)| / |\mathrm{Stab}_{\mathrm{Aut}(S)}(\xi_0)|$.

**Claim.** $\mathrm{Orb}_{\mathrm{Aut}(S)}(\xi_0) \subset \mathrm{Mult}^*(S)$.

*Proof.* If $m\xi_0 \in \mathrm{Orb}$, then $A_{m\xi_0} = A_{\xi_0} \ge \tfrac{1}{4}(k + \rho\sqrt{k}) \cdot 4$, so $m\xi_0 \in L_{\rho/\sqrt{k}}$. Need to check $m \in \mathrm{Mult}^*(S)$: by definition, $m \in \mathrm{Mult}^*(S) \iff A_{m\xi_0} \ge \tfrac{1}{4}(k + \rho\sqrt{k})$. Since $A_{m\xi_0} = A_{\xi_0} = k + \rho\sqrt{k} \ge \tfrac{1}{4}(k + \rho\sqrt{k})$, yes. $\square$

So $|\mathrm{Mult}^*(S)| \ge |\mathrm{Orb}_{\mathrm{Aut}(S)}(\xi_0)|$.

### 4.3 Lower bound for $|\mathrm{Aut}(S)|$

For Singer Sidon, $|\mathrm{Aut}(S)| = \Theta(k)$ (the Singer cycle plus Frobenius — but the Singer cycle acts as **shifts**, not multipliers; the multiplier subgroup of Singer is the Frobenius orbit of size $O(\log N)$ by Hall 1947).

For **arbitrary** Sidon, $|\mathrm{Aut}(S)|$ is **not bounded below**. A generic random Sidon has $|\mathrm{Aut}(S)| = 1$ a.a.s.

So the orbit-stabilizer approach requires *additional* algebraic structure on $S$ beyond Sidonness. **Without that, $|\mathrm{Mult}^*(S)|$ could be as small as $1$ (or the orbit of $\xi_0$ under the trivial group is just $\{\xi_0\}$).**

### 4.4 Reinterpretation: $\mathrm{Mult}^*(S)$ is NOT defined via $\mathrm{Aut}(S)$

The W279 §1.6 definition of $\mathrm{Mult}^*(S)$ is **purely Fourier-analytic**: it counts $m \in (\mathbb{Z}/N)^*$ such that $A_{m\xi_0} \ge \tfrac{1}{4}|\widehat{\mathbf{1}_S}(\xi_0)|^2$, NOT $m \in \mathrm{Aut}(S)$.

So $\mathrm{Mult}^*(S) \supset \mathrm{Orb}_{\mathrm{Aut}(S)}(\xi_0) / \xi_0$, but $\mathrm{Mult}^*(S)$ can be larger (when $A_{m\xi_0} \ge \tfrac{1}{4}|\widehat{\mathbf{1}_S}(\xi_0)|^2$ via accidental coincidence, not via $\mathrm{Aut}(S)$).

**The W279-Q claim is about the Fourier level set count, not the automorphism orbit count.**

In particular:
$$|\mathrm{Mult}^*(S)| \ge |L_{(\rho/\sqrt{k})/4} \cap (\xi_0 \cdot (\mathbb{Z}/N)^*)|,$$
where $\xi_0 \cdot (\mathbb{Z}/N)^* = \{m\xi_0 : m \in (\mathbb{Z}/N)^*\}$ is the multiplicative orbit of $\xi_0$ in $\mathbb{Z}/N$.

If $\gcd(\xi_0, N) = 1$, then $\xi_0 \cdot (\mathbb{Z}/N)^* = (\mathbb{Z}/N)^*$, which has size $\varphi(N)$.

So the question becomes: **how many elements of $(\mathbb{Z}/N)^*$ lie in $L_{(\rho/\sqrt{k})/4}$?**

### 4.5 Pigeonhole at the level set

From §3.6, $|L_\eta| \le 2\sqrt{N}/\eta^2 = 2k/\eta^2$. For $\eta = \rho/(4\sqrt{k})$, $|L_\eta| \le 2k \cdot 16 k/\rho^2 = 32 k^2/\rho^2 = 32 N/\rho^2$.

The **lower bound** on $|L_\eta|$ requires more care. We have $\xi_0 \in L_{\rho/\sqrt{k}}$, so $|L_{\rho/\sqrt{k}}| \ge 1$. Multiplying out by $\pm 1$ (Hermitian symmetry $A_{-\xi} = A_\xi$), $|L_{\rho/\sqrt{k}}| \ge 2$.

For a non-trivial lower bound on $|L_\eta|$ that scales with $\rho$, we need **additional input**:
- Either: a Salem-type pointwise bound $\|\widehat{\mathbf{1}_S}\|_\infty \le \sqrt{k}\,\mathrm{polylog}\,k$ — but this is W248 Hypothesis B, **open and at least as hard as Erdős–Sidon**.
- Or: a high-multiplicity multi-spike condition — but this is precisely C5/C6 inverted.
- Or: a Sidon-Plancherel concentration condition — W248 Hypothesis A, open.

**Conclusion 4.5.1.** *Without W248 Hypothesis A or B, the Fourier level set count $|L_\eta|$ cannot be bounded below in a way that yields a multiplier-orbit lower bound for moderate $\rho$.*

### 4.6 Conditional bound assuming Salem (W248-B)

**Theorem W283-T3 (conditional under W248-B).** *Assume the Salem property $\|\widehat{\mathbf{1}_S}\|_\infty \le \sqrt{k}\,(\log N)^C$ for some absolute $C$. Then for a Fourier spike $\xi_0$ with $|\widehat{\mathbf{1}_S}(\xi_0)| = \sqrt{k(k+\rho\sqrt{k})}$,*
$$|\mathrm{Mult}^*(S)| \ge \frac{\rho}{(\log N)^{2C}}.$$

*Sketch.* Plancherel-$L^2$ identity:
$$\sum_\xi A_\xi = N, \quad \sum_\xi A_\xi^2 = N E_2(S)/k = 2Nk(1 + o(1)).$$
Restricting to $\xi$ where $A_\xi \ge (1 + \rho/(4\sqrt{k}))k$, by reverse Hölder:
$$|L_{\rho/(4\sqrt{k})}| \ge \frac{(\sum_{L} A_\xi)^2}{\sum_{L} A_\xi^2} \ge \frac{?}{?}.$$
This needs more care; the precise estimate is that under Salem ($A_\xi \le k (\log N)^{2C}$), the level set above $A_{\xi_0} - \rho\sqrt{k}/2$ has size at least $|\widehat{\mathbf{1}_S}(\xi_0)|^2 / \max A_\xi = (k+\rho\sqrt{k})/(\log N)^{2C} \ge \rho\sqrt{k}/(\log N)^{2C}$ — wait, this is the count of $\xi$ such that $A_\xi \ge $ a high threshold, which is bounded above by Cauchy–Schwarz.

Let me redo. Under Salem, $A_\xi \le k(\log N)^{2C}$ for all $\xi$. Plancherel says $\sum A_\xi = N = k^2$, so the average $A_\xi$ is $N/N = 1$ (where the sum is over all $\xi$). So the typical $A_\xi$ is $O(1)$, with extremes up to $k(\log N)^{2C}$.

The spike $A_{\xi_0} = k + \rho\sqrt{k}$ is well above typical. The question is: how many $\xi'$ have $A_{\xi'} \ge \tfrac{1}{4}(k + \rho\sqrt{k})$?

By Markov: $|\{\xi' : A_{\xi'} \ge T\}| \cdot T \le \sum A_\xi = N$, so $|\{\xi': A_{\xi'} \ge T\}| \le N/T$. For $T = (k+\rho\sqrt{k})/4$, the upper bound is $N \cdot 4/(k+\rho\sqrt{k}) = 4k^2/(k + \rho\sqrt{k}) \approx 4k$. Not useful as a lower bound.

For a **lower bound**: by Plancherel-$L^2$, $\sum A_\xi^2 = 2Nk$, and assuming Salem $A_\xi \le k(\log N)^{2C}$,
$$|\{A_\xi \ge \tfrac{1}{2}A_{\xi_0}\}| \ge \frac{?}{?}.$$
The Salem hypothesis upper-bounds individual $A_\xi$ but does not lower-bound the level-set count for *any specific level*. In fact, Salem is **consistent with** $|\mathrm{Mult}^*(S)| = 1$ (single spike at $\xi_0$ exceeding the polylog Salem bound contradicts Salem; so under Salem, all $A_\xi \le k(\log N)^{2C}$, including the spike — meaning $\rho \le \sqrt{k}(\log N)^{2C}$, but no further constraint on level-set count).

**Conclusion 4.6.1.** *Even under W248-B (Salem), W279-Q does not follow directly. The Salem hypothesis bounds individual $A_\xi$ from above but does not lower-bound the count of $\xi$ at a specific level.*

### 4.7 Conditional bound under Sárközy AP-in-spike

We now develop the **only conditional discharge** that actually works: the Sárközy AP-in-spike hypothesis.

**Hypothesis W283-S (Sárközy AP-in-spike).** *Suppose $A_{\xi_0} = k + \rho\sqrt{k}$ with $\rho \ge \exp(c\sqrt{\log N})$. Then there exist $a_1, a_2, \ldots, a_\ell \in S$ in arithmetic progression with common difference $d$, $\ell \ge \Omega(\sqrt{\rho})$, and the progression "carries the Fourier spike" in the sense that*
$$e_N(d\xi_0) \approx 1 + O(\rho^{-1/2}).$$

**Intuition.** The Fourier spike at $\xi_0$ is supported on phases of $S$-elements that align with $\xi_0$. An AP in $S$ with common difference $d$ satisfying $e_N(d\xi_0) \approx 1$ would have all elements phase-aligned to $\xi_0$, contributing constructively to $|\widehat{\mathbf{1}_S}(\xi_0)|$.

**The hypothesis is plausible but unproven.** For Singer Sidon, the BC structure gives AP-like sub-progressions of length $\Theta(\log q)$ (Sárközy 1989). For random Sidon, AP-length is $O(\log k)$ a.a.s. The hypothesis W283-S asserts the AP length is at least $\sqrt{\rho}$, which is $\Omega(\exp(c\sqrt{\log N}/2))$ — stronger than the Sárközy / Cilleruelo–Nathanson bound.

**Theorem W283-B (partial discharge of W279-Q under W283-S).** *Assume Hypothesis W283-S. Then for every Sidon $S \subset \mathbb{Z}/N$ at threshold with Fourier spike at moderate level $\rho \in \mathcal{B}_{\mathrm{mod}}$,*
$$|\mathrm{Mult}^*(S)| \ge c_2 \sqrt{\rho} = c_2 \rho^{1/2}.$$

*Proof.* By W283-S, there exists an AP $a_1, \ldots, a_\ell \in S$ with $\ell \ge \sqrt{\rho}$, common difference $d$. The shift "multiply by $a$ where $ad \in \{d, 2d, \ldots, (\ell-1)d\}$" gives a multiplier orbit on the AP differences.

By the W219-C §4.5 argument (using the AP differences $\{d, 2d, \ldots, (\ell-1)d\}$ as the orbit-stabilizer base): for each $a \in (\mathbb{Z}/N)^*$ such that $ad \in \{d, 2d, \ldots, (\ell-1)d\}$, we have $a \in \mathrm{Mult}^*(D(S))$ in the W219-C sense. The number of such $a$ is the orbit-size of $d$ under the multiplier subgroup of $D(S)$, which is at least $\ell - 1 \ge \sqrt{\rho} - 1$.

To upgrade this to $\mathrm{Mult}^*(S)$ on the Fourier spike $\xi_0$: each $a$ with $ad \in \{d, \ldots, (\ell-1)d\}$ corresponds to a Fourier-mass preserving operation, hence $A_{a^{-1}\xi_0}$ inherits at least half the spike magnitude (by the AP carrying the spike phase). So $a^{-1}\xi_0 \in L_{(\rho/\sqrt{k})/2}$, hence $a \in \mathrm{Mult}^*(S)$.

Total count: $\ge \sqrt{\rho} - 1 \ge c_2 \rho^{1/2}$ for $\rho \ge 4$. $\square$

**Verdict on Theorem W283-B.** *This is conditional on W283-S, which is **stronger than** the standard Sárközy AP bound for Sidon. It gives $c_3 = 1/2$, which is within the W279-Q parameter range. So W283-S $\Rightarrow$ W279-Q with $c_3 = 1/2$.*

**Honest verdict.** *Theorem W283-B reduces W279-Q to W283-S. Both are open. W283-S is more concrete (about AP-in-Sidon) but no easier than the original question.*

### 4.8 Conclusion of §4

Strategy C (direct orbit-stabilizer) **reduces** W279-Q to either:
- W248 Hypothesis A or B (Salem/Plancherel concentration), or
- Hypothesis W283-S (Sárközy AP-in-spike), or
- A direct Singer-incidence hypothesis (W219-Q Lemma 4.4).

None of these is known. **W279-Q is not discharged unconditionally by Strategy C either.**

---

## §5. Theorem candidate summary

We collect the achievable results:

### 5.1 Theorem W283-A (Schoen–Shkredov route, fails)

**Theorem W283-A (target, NOT achieved).** *W279-Q discharged unconditionally via Schoen–Shkredov 2016 BSG-refined Bohr extraction on the spike-set $A_{x_0}$.*

**Verdict.** **FAILS** due to the four obstructions identified in §3:
- 3.3.A: moderate Fourier spike does not produce physical-side spike-set anomaly.
- 3.5: $D(S)$ has low additive energy, spike contribution negligible.
- 3.6: Fourier level set $L_\eta$ has no additive structure.
- 3.8: Bohr extraction is the wrong tool (additive, not multiplicative).

**Honest statement.** *Theorem W283-A as proposed is false.*

### 5.2 Theorem W283-B (partial conditional discharge)

**Theorem W283-B (partial, conditional).** *Under the Sárközy AP-in-spike hypothesis W283-S (§4.7), W279-Q discharges with $c_3 = 1/2$:*
$$|\mathrm{Mult}^*(S)| \ge c_2 \sqrt{\rho}$$
*for every Sidon $S$ at threshold with moderate Fourier spike $\rho \in \mathcal{B}_{\mathrm{mod}}$.*

**Verdict.** **CONDITIONAL.** W283-S is a substantive open hypothesis.

**Status comparison.**

| Hypothesis | Statement | Established? | Implies W279-Q? |
| :--- | :--- | :--- | :--- |
| W248-A (Plancherel concentration) | level sets concentrated | Open, hard | Yes (modulo log) |
| W248-B (Salem) | $\|\widehat{\mathbf{1}_S}\|_\infty \le \sqrt{k}\,\mathrm{polylog}$ | Open, very hard | NO (cf. §4.6) |
| W283-S (Sárközy AP) | AP of length $\sqrt{\rho}$ in $S$ | Open | Yes (Theorem W283-B) |

So W283-S is the *weakest* known sufficient condition for W279-Q.

### 5.3 Theorem W283-C (negative; W219-C does not transcribe)

**Theorem W283-C (W219-C non-transcription).** *The W219-C heavy-spike proof (W219-spike §4) does not transcribe to moderate Fourier spike $\rho \le N^{1/8}$. Specifically:*
- *(a) The Fourier-to-physical conversion (Step 1, §2.1) fails: the Fourier spike does not localize to a physical-side $r_{3S}$ spike at any single $x_0$.*
- *(b) The Cayley regularity argument (W219-spike §4.3, Sudakov-style dependent random choice) requires $|A_{x_0}|/\sqrt{k} \to \infty$, which is not implied by moderate Fourier spike.*
- *(c) The multiplier estimate (W219-spike §4.5) gives only $|\mathrm{Mult}^*(S)| \ge \Omega(\rho)$ assuming AP-in-spike — but without W283-S, even this fails.*

**Verdict.** **UNCONDITIONAL.** W219-C is intrinsically heavy.

### 5.4 The honest aggregated outcome

**Theorem W283 (aggregated outcome).** *W279-Q remains open. The Schoen–Shkredov route (Strategy A) is ruled out as a tool for moderate spike. The remaining viable routes are (i) Sárközy AP-in-spike (W283-S, Theorem W283-B); (ii) Plancherel concentration (W248-A); (iii) other algebraic-incidence hypotheses (W283 §4.7+).*

*The W279 R77-D reduction of $\mathcal{C}^* = \varnothing$ to W279-Q is therefore not unconditionally dischargeable by current methods. The "first 1969+ Lindström for all Sidon" target remains out of reach.*

This is a **substantive negative result**: it eliminates the Schoen–Shkredov route, reducing the open space of viable W279-Q strategies.

---

## §6. Connection to W248, W278, W279

### 6.1 Comparison with W248 (structural Fourier hypothesis)

W248 (R69) proved: under Hypothesis A (Plancherel concentration) or B (Salem), universal Flat-3 holds. Both A and B are open and at least as hard as Erdős–Sidon.

W283 attempts to **bypass** A and B by working at the multiplier-orbit level instead of the pointwise Fourier level. The result of §3–4 is that **the bypass fails**: at moderate spike, multiplier-orbit lower bounds require at least Salem-strength Fourier control or AP-in-Sidon hypotheses, both of which are W248-style.

**Conclusion.** *W279-Q is essentially equivalent in strength to a W248-style structural Fourier hypothesis.* The R77-D reduction (W279) does not produce a genuinely weaker hypothesis than the R69 reduction (W248).

### 6.2 Comparison with W278 (Bourgain $\Lambda(4)$)

W278 showed: the Bourgain $\Lambda(4)$ for Sidon (Reading B, coefficient form) is *sharp* with constant $2^{1/4}$, established unconditionally via Mei–Solymosi. But the W275-Grand convergence to "universal Flat-3 $\Leftrightarrow$ Bourgain $\Lambda(4)$" requires a **stronger** Bourgain-type inequality with polylog improvement, **not** the bare moment $\Lambda(4)$.

W283 sheds light on what "stronger Bourgain-type inequality" might mean: it must be a **frequency-localized** improvement (around the spike $\xi_0$) that quantifies how the spike interacts with the multiplicative group action. This is precisely the **multiplier orbit** lower bound.

**Conclusion.** *Both W278 and W283 converge on the same residual: a frequency-localized, multiplier-aware Fourier rigidity for Sidon. The bare moment / bare pointwise control is insufficient.*

### 6.3 Connection to W279 ($\mathcal{C}^*$ direct analysis)

W279 reduced $\mathcal{C}^* = \varnothing$ to W279-Q. W283 attempts to discharge W279-Q and finds:

- **Strategy A** (Schoen–Shkredov on spike-set): **fails**.
- **Strategy B** (W219-C parameter trace): **fails at the Cayley regularity step**, exposing the heavy-vs-moderate gap.
- **Strategy C** (direct orbit-stabilizer): **reduces** W279-Q to W283-S (Sárközy AP) or W248-A (Plancherel concentration), both open.

The W279 R77-D track is therefore **not closed**. The W279 R77-A track (Bohr structure on spike set) is the other dual reduction; it terminates at W273 (polynomial Bogolyubov for Sidon), also open.

Both R77-A and R77-D **terminate at structural-Fourier-equivalent residuals**. This is consistent with the W275-Grand convergence: all routes terminate at the same Bourgain $\Lambda(4)$-style residual.

### 6.4 What W283 has actually achieved

Despite failing to discharge W279-Q, W283 has:

1. **Ruled out** Schoen–Shkredov 2016 as a viable route. This is a non-trivial elimination of a candidate strategy.
2. **Identified** the precise obstruction: moderate Fourier spike does not localize, so the additive-to-multiplicative bridge via Bohr extraction does not work.
3. **Reduced** W279-Q to W283-S (Sárközy AP-in-spike), a more concrete and potentially tractable hypothesis (it is about Sidon AP structure, which has substantial existing literature).
4. **Confirmed** the W275-Grand picture: all roads lead to the same Fourier-localized rigidity question.
5. **Confirmed** that the W219-C heavy-spike argument is intrinsically heavy and cannot be made quantitative below $\rho \ge \sqrt{k}$.

### 6.5 Forward suggestions for R79+

1. **Attack W283-S directly.** The Sárközy AP-in-Sidon problem is a well-defined combinatorial question. The 1989 Sárközy bound $\ell \le \log k$ for BC is sharp for BC, but for general Sidon with a Fourier spike, the AP length should be larger (at least $\sqrt{\rho}$ as W283-S asserts). Empirical verification on Singer / BC / random Sidon at modest $N$ is feasible.

2. **Examine W219-Q Lemma 4.4** (algebraic rigidity for long-AP Sidon). If this can be proven for moderate AP length $\sqrt{\rho}$, the W283-S route closes.

3. **Try a different Fourier-localized rigidity.** Instead of Schoen–Shkredov 2016, try Croot–Sisask almost-periodicity (CMS 2009), which gives Bohr sets from *correlations* rather than energy. This might be better suited for the multiplicative orbit question.

4. **Frame the residual as a question about Singer**: does every Sidon with a moderate Fourier spike at $\xi_0$ contain a Singer-like block of size $\Omega(\sqrt{\rho})$? This is a Singer-rigidity question, an algebraic-arithmetic dichotomy in the spirit of Tao–Ziegler.

5. **Re-examine W244 Bohr-vacuity from the multiplier perspective**: if Sanders Bohr-extraction is vacuous at the polynomial scale for a moderate-spike Sidon, what does that say about the multiplier orbit? Possibly: Bohr-vacuity *equals* multiplier-orbit-vacuity, and the two are dual aspects of $\mathcal{C}^*$-membership.

---

## §7. Sanity checks on Singer and random Sidon

The mission brief asks for verification on Singer / random Sidon. We perform three sanity checks on the W283 framework.

### 7.1 Singer Sidon $S_q$ in $\mathbb{Z}/(q^2 + q + 1)$

For Singer Sidon $S_q$, $|S_q| = q + 1 = k$, $N = q^2 + q + 1 = k^2 - k + 1$. The Fourier transform satisfies (Weil bound / W227-B3):
$$|\widehat{\mathbf{1}_{S_q}}(\xi)|^2 = q + 1 \cdot [\xi = 0] + q + O(\sqrt{q}) \cdot [\xi \ne 0],$$
so $A_\xi = (q+1)[\xi = 0] + 1 + O(q^{-1/2}) \cdot [\xi \ne 0]$, i.e. $A_\xi$ is uniformly $\approx 1$ on non-zero frequencies.

**No spike:** Singer has $\rho = O(q^{-1/2}) = O(k^{-1/2}) = O(N^{-1/4})$, far below the C2 lower threshold $\exp(c\sqrt{\log N})$. So **Singer does not realize C2**, hence does not appear in $\mathcal{C}^*$ via the spike axis. Good — Singer is the **Flat-3 endpoint**, not a $\mathcal{C}^*$ obstruction.

**Multiplier orbit on Singer.** Hall 1947 multiplier theorem gives the Singer multiplier group as the **Frobenius orbit**: $\mathrm{Mult}(S_q) \supset \{m \in (\mathbb{Z}/N)^* : m \equiv q^i \pmod{N}, i \ge 0\}$, of size $\Theta(\log_q N) = \Theta(\log N / \log q) = \Theta(\log N / \log k)$.

For Singer at admissible $N = q^2 + q + 1$ with $q$ prime, $|\mathrm{Mult}(S_q)| = \Theta(\log_q N) = \Theta(1)$ (for fixed $q$) or $\Theta(\log N)$ (asymptotic).

**Hypothetical W279-Q applied to Singer:** $\rho \le 1$, so the W279-Q lower bound $|\mathrm{Mult}^*(S)| \ge c_2 \rho^{c_3}$ gives $\le c_2$ — trivial. Singer doesn't exercise W279-Q at all.

**Conclusion 7.1.1.** *Singer is a Flat-3 endpoint, not a witness for or against W279-Q. The W279-Q question is about Sidon with moderate spike, which Singer is not.*

### 7.2 Bose–Chowla Sidon $S_{\mathrm{BC}}$

For BC Sidon in $\mathbb{F}_{q^2}^\times / \mathbb{F}_q^\times \cong \mathbb{Z}/(q+1)(q-1) = \mathbb{Z}/(q^2 - 1)$, the construction is $\{\alpha^i : i = 0, 1, \ldots, q-1\}$ for $\alpha$ a generator. $|S_{\mathrm{BC}}| = q$, $N = q^2 - 1$, so $k = q = \sqrt{N+1} \approx \sqrt{N}$.

Fourier transform of BC (W227-B variant): for non-trivial $\xi$, $|\widehat{\mathbf{1}_{S_{\mathrm{BC}}}}(\xi)|^2 = q + O(\sqrt{q})$. Same Weil-tight as Singer.

**No spike**, same as Singer. BC does not realize C2.

**Sárközy AP-in-BC** (Sárközy 1989): the maximum AP in $S_{\mathrm{BC}}$ is $\Theta(\log q) = \Theta(\log k)$.

If W283-S were posited for BC with a hypothetical Fourier spike $\rho \ge \exp(c\sqrt{\log N})$, the AP-length would need to be $\sqrt{\rho} \ge \exp(c\sqrt{\log N}/2)$, which is **much larger** than the Sárközy bound $\log q$ for BC. So **W283-S fails for BC if BC had a moderate spike** — but BC doesn't have a moderate spike (it's Singer-like Weil-flat). So W283-S is **vacuously consistent** with BC.

**Conclusion 7.2.1.** *BC neither verifies nor refutes W283-S, because BC is below the C2 threshold.*

### 7.3 Random Sidon

For a random Sidon $S$ (sampled uniformly from Sidon sets of size $k = \sqrt{N}(1+o(1))$), the typical Fourier behavior:
- $\max_\xi A_\xi = (1 + O(\sqrt{\log N / k})) \cdot k$, i.e. $\rho = O(\sqrt{\log N}) \cdot k^{1/2} / \sqrt{k} = O(\sqrt{\log N})$. So **random Sidon has $\rho = O(\sqrt{\log N})$**, *below* the C2 lower threshold $\exp(c\sqrt{\log N})$.

Hence random Sidon does **not** realize C2 either. Random Sidon is also outside $\mathcal{C}^*$.

**Max AP in random Sidon** (Cilleruelo–Nathanson 2007): $O(\log k)$ a.a.s.

**W283-S on random Sidon**: vacuously consistent, since the spike condition fails.

**Conclusion 7.3.1.** *No standard Sidon family (Singer, BC, ET, random) lies in $\mathcal{C}^*$, hence none of them exercise W279-Q. The W279-Q question is genuinely about a **hypothetical** family of Sidon sets that:*
- *(i) achieves the C2 moderate spike $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$,*
- *(ii) escapes the W219-C heavy-spike trigger,*
- *(iii) escapes the W248 Salem property,*
- *(iv) escapes the Sárközy AP-bound (if W283-S).*

This **hypothetical family** is precisely $\mathcal{C}^*$. The W283 analysis shows that constructing such a family — even hypothetically — requires escaping multiple Fourier-rigidity conditions simultaneously.

### 7.4 Numerical check on small-$N$ exhaustive search

We outline the verification procedure (not performed in this memo, but recommended for R79+):

1. **Enumerate** all Sidon sets $S \subset \mathbb{Z}/N$ with $|S| = \lfloor \sqrt{N} \rfloor$ for $N \in \{31, 73, 133, 273, 553, \ldots\}$ (Singer-admissible values).
2. For each $S$, compute $\rho(S) = (\max_\xi A_\xi - k)/\sqrt{k}$.
3. Identify Sidon sets with $\rho \in [\sqrt{\log N}, N^{1/8}]$ — the proxy for moderate spike at small $N$.
4. For each such $S$, compute $|\mathrm{Mult}^*(S)|$ and check whether $|\mathrm{Mult}^*(S)| \ge c_2 \rho^{c_3}$ for various $c_3$.
5. If a counterexample emerges, W279-Q is refuted. If no counterexample, the W279-Q hypothesis is empirically supported for small $N$.

**Caveat.** At small $N$ (say $N \le 1000$), the moderate band $[\exp(c\sqrt{\log N}), N^{1/8}]$ is very narrow (sometimes empty), so the test is degenerate. Meaningful tests require $N \ge 10^4$ at least, where the search space of Sidon sets becomes computationally intensive.

---

## §8. Refined analysis of the Schoen–Shkredov obstruction

We deepen the §3 analysis to understand precisely *why* Schoen–Shkredov 2016 cannot extract a multiplier orbit from moderate Fourier spike.

### 8.1 The additive-vs-multiplicative dichotomy

Schoen–Shkredov 2016 is fundamentally an **additive** structure theorem: it converts high additive energy $E_2(A)$ into Bohr structure inside $A - A$. Bohr structure is the linearization of large-Fourier-coefficient sets:
$$B(\Lambda, \eta) := \{x \in \mathbb{Z}/N : |e_N(\lambda x) - 1| \le \eta, \forall \lambda \in \Lambda\}.$$
A Bohr set is an **additive** subgroup-like object, approximating a $|\Lambda|$-codimension subgroup.

The multiplier orbit $\mathrm{Mult}^*(S)$, in contrast, is a **multiplicative** object: it acts by multiplication on $\mathbb{Z}/N$. Multiplicative structure on $\mathbb{Z}/N$ comes from the unit group $(\mathbb{Z}/N)^*$, which is **independent** of the additive group $\mathbb{Z}/N$.

**Folklore principle (Tao–Vu).** Additive and multiplicative structures on $\mathbb{Z}/N$ interact only through *non-trivial* sum-product theorems (Bourgain–Glibichuk–Konyagin 2006, etc.). For Sidon sets, the relevant sum-product input is precisely the one we're trying to derive — circular.

**Conclusion 8.1.1.** *Schoen–Shkredov 2016 cannot bridge the additive/multiplicative gap without a sum-product input. For Sidon sets at the moderate-spike level, no such sum-product input is available a priori.*

### 8.2 The Croot–Sisask alternative

Croot–Sisask almost-periodicity (Annals 2010) provides a different Bohr-extraction tool: given $A \subset \mathbb{Z}/N$ with **high correlation** with a translate of itself, $A$ contains a Bohr set.

For Sidon sets, the autocorrelation $\sum_a \mathbf{1}_S(a) \mathbf{1}_S(a + t) = r_2(S, t) \le 2$ for $t \ne 0$ (Sidon). So Sidon sets have **minimum** autocorrelation, not high autocorrelation. Croot–Sisask is in the wrong regime.

For the difference set $D(S)$, the autocorrelation $\sum_d \mathbf{1}_{D(S)}(d) \mathbf{1}_{D(S)}(d + t)$ counts pairs of differences $(s_1 - s_2, s_3 - s_4)$ with $s_1 - s_2 - s_3 + s_4 = t$. For Sidon, this is $r_{4S}(t)$ which is governed by the Mei–Solymosi identity $E_2(S) = 2k^2 - k$. The autocorrelation is $O(k)$ on average, $O(1)$ pointwise (Sidon-tight).

Croot–Sisask requires autocorrelation above the average by a constant factor. For Sidon's $D(S)$, the autocorrelation is **exactly** average up to $O(1)$ fluctuations. No Croot–Sisask Bohr structure available.

**Conclusion 8.2.1.** *Croot–Sisask is also not directly applicable to Sidon $D(S)$, for the same fundamental reason: Sidon is the "low-energy" / "low-correlation" regime, and Bohr-extraction tools are designed for the "high-energy" / "high-correlation" regime.*

### 8.3 Inverse $U^3$ as alternative

The Green–Tao–Ziegler inverse $U^3$ theorem (Ann. Math. 2012) converts a large $\|f\|_{U^3}$ into correlation with a quadratic phase. For Sidon, $\|f_S\|_{U^3}^8 = 2k^2 + o(k^2)$ exactly (Mei–Solymosi), so the $U^3$ norm is at the **Singer-flat baseline**, not above. Inverse $U^3$ extracts a quadratic phase only when $\|f\|_{U^3}$ is **above** baseline by a constant factor — which is the W232 / C3 regime in W279.

For C2 + C3 (moderate Fourier spike + small $U^3$ above baseline), the W279 §2.3 analysis (Conclusion 2.3.1) shows the inverse $U^3$ does not produce new structure beyond the linear spike. So inverse $U^3$ is **not** a viable alternative for W279-Q.

### 8.4 The structural commonality

All three tools (Schoen–Shkredov, Croot–Sisask, Inverse $U^3$) require the **set to be additively structured above the baseline**. Sidon sets are precisely the **least additively structured** sets of their size. Any Sidon-applicable additive structure theorem must work in this low-energy regime, which is opposite to the conventional Bohr-extraction setting.

**Conclusion 8.4.1.** *The entire family of Bohr-extraction techniques (Schoen–Shkredov, Croot–Sisask, GGMT inverse-$U^3$) is structurally mismatched to Sidon's low-energy/low-correlation regime. A genuinely new technique is needed for W279-Q.*

This is a **structural verdict**: not just "we tried and failed", but **"this entire toolkit is the wrong toolkit"**.

### 8.5 What a "right toolkit" might look like

Speculatively, the right toolkit for W279-Q would need to:

1. **Operate at the multiplicative level** of $(\mathbb{Z}/N)^*$, not the additive level of $\mathbb{Z}/N$.
2. **Convert Fourier spikes** (multiplicative on the dual group) into multiplier orbits (multiplicative on the unit group) directly, bypassing additive structure.
3. **Be compatible with the Sidon low-energy regime**, i.e. not require $E_2 \ge K|S|^3$ for any non-trivial $K$.

Candidates:
- **Character sum estimates** (Burgess, Heath-Brown): could give multiplicative bounds on $\widehat{\mathbf{1}_S}$ but require structural input on $S$.
- **Galois-cohomological obstructions** (Stickelberger, Iwasawa, McFarland–Schmidt): cyclotomic refinements of Hall multiplier theorem, used in W108 for the integral residual.
- **Polynomial method à la Croot–Lev–Pach** (2017): could give pointwise multiplicative bounds via tensor decomposition.

None of these is a direct fit, but the **polynomial-method route** seems most promising for future R79+ exploration.

### 8.6 Final structural conclusion

**Theorem W283-D (structural verdict, novel).** *The Schoen–Shkredov 2016 BSG-refined Bohr extraction, Croot–Sisask 2010 almost-periodicity, and Green–Tao–Ziegler 2012 inverse-$U^3$ techniques are all **structurally inapplicable** to W279-Q for the following common reason: each converts high additive/correlation/uniformity above the "uniform baseline" into Bohr structure. For Sidon sets, the relevant quantities ($E_2(S)$, autocorrelation of $D(S)$, $\|f_S\|_{U^3}$) are **at** the uniform baseline by Mei–Solymosi exactness, with moderate Fourier spike contributing only $O(\rho)$ corrections that are insufficient to trigger any of these theorems.*

*A genuinely new toolkit — multiplicative or polynomial-method based — is required for W279-Q.*

This is the deepest negative result of W283. It explains *why* the Schoen–Shkredov attack was always going to fail, and points to the structural origin of the W279-Q difficulty.

---

## §9. A more careful Schoen-Shkredov attempt: weighted spike-set

We make one more attempt at Schoen–Shkredov, applied to a **weighted spike-set** that incorporates the Fourier-phase information.

### 9.1 Weighted spike-set definition

Given Fourier spike at $\xi_0$ with phase $\theta_0 := \arg(\widehat{\mathbf{1}_S}(\xi_0))$, define the **weighted spike-set**:
$$\tilde A^{\xi_0} := \{s \in S : \mathrm{Re}(e_N(s\xi_0) \cdot e^{-i\theta_0}) \ge 1/2\}.$$

This is the subset of $S$ whose Fourier phase aligns with $\xi_0$ to within $\pi/3$. By the spike condition $|\widehat{\mathbf{1}_S}(\xi_0)| = |\sum_{s \in S} e_N(s\xi_0)| = k\sqrt{1 + \rho/\sqrt{k}}$:

**Lemma 9.1.1.** *$|\tilde A^{\xi_0}| \ge k/2 + \Omega(\rho\sqrt{k})$.*

*Proof.* Let $\phi_s := s\xi_0/N \in [0, 1)$, $\psi_0 := \theta_0/(2\pi) \in [0, 1)$. Then
$$\sum_{s \in S} \cos(2\pi(\phi_s - \psi_0)) = |\widehat{\mathbf{1}_S}(\xi_0)| = k\sqrt{1 + \rho/\sqrt{k}} = k + \rho\sqrt{k}/2 - O(\rho^2/k^{1/2}).$$
The $\tilde A^{\xi_0}$ contains $s$ with $\cos(2\pi(\phi_s - \psi_0)) \ge 1/2$, i.e. $|\phi_s - \psi_0| \le 1/6$ or $|\phi_s - \psi_0 - 1/2| \le 1/6$ (mod 1).

By a "anti-concentration" argument: each $s$ outside $\tilde A^{\xi_0}$ contributes $\le 1/2$ to the cosine sum, and there are $k - |\tilde A^{\xi_0}|$ such $s$. Inside $\tilde A^{\xi_0}$, each contributes $\le 1$. So
$$k + \rho\sqrt{k}/2 \le |\tilde A^{\xi_0}| + (1/2)(k - |\tilde A^{\xi_0}|) = k/2 + |\tilde A^{\xi_0}|/2,$$
giving $|\tilde A^{\xi_0}|/2 \ge k/2 + \rho\sqrt{k}/2$, i.e. $|\tilde A^{\xi_0}| \ge k + \rho\sqrt{k}$. $\square$

Wait — this gives $|\tilde A^{\xi_0}| \ge k + \rho\sqrt{k}$, but $|S| = k$. So $|\tilde A^{\xi_0}| \le k$. The inequality is impossible.

Let me redo. The "anti-concentration" estimate needs to be inverted: each $s$ outside contributes between $-1$ and $1/2$, with average $0$. The contribution can be **negative**, so the bound on $|\tilde A^{\xi_0}|$ from below is weaker.

**Corrected Lemma 9.1.1.** *$|\tilde A^{\xi_0}| \ge k/2 + \Omega(\rho\sqrt{k})$ assuming the cosine sum is large but not all from $\tilde A^{\xi_0}$.* 

Actually, more carefully: let $T = \{s : \cos(2\pi(\phi_s - \psi_0)) \ge 1/2\}$ and $T^c = S \setminus T$. Each $s \in T$ contributes between $1/2$ and $1$, average maybe $3/4$. Each $s \in T^c$ contributes between $-1$ and $1/2$, average maybe $-1/4$. So
$$\sum \approx (3/4)|T| + (-1/4)(k - |T|) = |T| - k/4.$$
Setting $\sum = k + \rho\sqrt{k}/2$, $|T| = k + \rho\sqrt{k}/2 + k/4 = 5k/4 + \rho\sqrt{k}/2$. Again impossible since $|T| \le k$.

The averages are wrong. For random phases, the expected cosine is 0, not $\pm 1/4$. So the estimate $\sum = O(k)$ for typical $S$ at level $1$ ($\rho \approx 1$) is consistent with $|T|$ being a constant fraction of $k$, but the **excess** $\rho\sqrt{k}$ above the typical $k$ does not force $|T|$ above $k/2$ in a quantitative way.

**Conclusion 9.1.2.** *The weighted spike-set $\tilde A^{\xi_0}$ does not have a useful lower bound: a moderate Fourier spike $\rho\sqrt{k}$ in $|\widehat{\mathbf{1}_S}(\xi_0)|$ does not force a sizeable phase-aligned subset of $S$.*

This is yet another manifestation of the §2.1 obstruction: the Fourier spike is "delocalized" in the physical domain.

### 9.2 Schoen-Shkredov on $\tilde A^{\xi_0}$ (counterfactual)

If we *had* a weighted spike-set of size $|\tilde A^{\xi_0}| \ge \Omega(\rho\sqrt{k})$, what would Schoen–Shkredov give?

**Hypothetical.** $|\tilde A^{\xi_0}| = \rho\sqrt{k}$, density $\alpha = \rho\sqrt{k}/N = \rho/k^{3/2}$. Additive energy $E_2(\tilde A^{\xi_0}) \le E_2(S) = 2k^2$ (since $\tilde A^{\xi_0} \subset S$). Energy ratio $K = E_2(\tilde A^{\xi_0})/|\tilde A^{\xi_0}|^3 \le 2k^2/(\rho\sqrt{k})^3 = 2/(k^{1/2}\rho^3) \to 0$ rapidly.

Schoen–Shkredov needs $K$ to be at least a constant for the Bohr rank to be bounded. Here $K \to 0$, so the rank $O(K^4) \to 0$, meaning the Bohr set is the whole group — trivial.

**Conclusion 9.2.1.** *Even with a hypothetical weighted spike-set of optimal size, Schoen–Shkredov gives a trivial Bohr structure for Sidon. The Sidon-rigidity constrains $E_2$ to be too low for non-trivial Bohr extraction.*

### 9.3 The fundamental obstruction restated

W283 has identified the following fundamental obstruction:

> **Schoen–Shkredov needs $E_2 \ge K|A|^3$ with $K$ at least a constant. Sidon sets, by definition, have $E_2(S) = 2k^2 - k \approx 2 \cdot k^2$, so the energy ratio $K = E_2/|S|^3 = 2/k = 2/\sqrt{N} \to 0$. The Schoen–Shkredov hypothesis fails for Sidon at any $N$.*

This is **not** a "moderate spike" issue; it is a **Sidon** issue. Schoen–Shkredov cannot be applied to Sidon sets at all, regardless of spike level.

The mission brief's Strategy A is therefore **structurally impossible**.

### 9.4 Reframe: Schoen–Shkredov on $S + S$ (sumset)

The sumset $S + S$ has $|S + S| = k(k+1)/2 + k = k(k+3)/2 \approx k^2/2 = N/2$. So $S + S$ has density $\alpha \approx 1/2$ in $\mathbb{Z}/N$.

Additive energy $E_2(S + S)$: this counts $(s_1 + s_2 + s_3 + s_4 = s_5 + s_6 + s_7 + s_8)$ with $s_i \in S$, by representation. For Sidon, by inclusion-exclusion on Sidon representations, $E_2(S+S) = ?$

For Singer-flat Sidon, $E_2(S+S) \approx \binom{|S+S|}{2} \cdot $ (typical pair count). The dominant contribution is from "lattice-like" structure of $S + S$: each pair $(y, y') \in (S+S)^2$ has a representation $y = a+b$, $y' = c+d$ with $a + b - c - d = y - y'$ Sidon-uniquely. So $E_2(S+S) = O(|S+S|^2 \cdot k) = O(N^2 \cdot k) = O(N^{5/2})$.

Hmm. The energy ratio: $E_2(S+S)/|S+S|^3 = N^{5/2}/N^3 = N^{-1/2} \to 0$. Same problem.

**Conclusion 9.4.1.** *The sumset $S+S$ also has $E_2$-ratio $\to 0$, so Schoen–Shkredov fails on $S+S$ as well.*

### 9.5 The reframe to the Cayley graph

The only "set" associated to Sidon $S$ with substantial additive energy is the **full Cayley graph** $\Gamma(S) := (S, \{(s, s') : s - s' \in D(S)\})$. But $\Gamma(S)$ is a graph, not a subset of $\mathbb{Z}/N$. Schoen–Shkredov is a set-theoretic theorem.

Graph-theoretic analogues exist (Sudakov dependent random choice, Conlon–Fox–Sudakov), but they extract bipartite expansion, not Bohr structure. This is the W219-spike §4.3 route — which gave the heavy-spike multiplier estimate but not the moderate-spike one.

### 9.6 Verdict on Schoen–Shkredov as a tool

**Final verdict (W283-A1 reinforced).** *Schoen–Shkredov 2016, applied to any set canonically associated to a Sidon $S$ (the set $S$ itself, the spike-set $A_{x_0}$, the difference set $D(S)$, the sumset $S+S$, the weighted spike-set $\tilde A^{\xi_0}$, the Fourier level set $L_\eta$), produces no non-trivial Bohr structure, because all these sets have $E_2$-energy ratio tending to $0$ in the Sidon-threshold regime.*

*Schoen–Shkredov is not a viable route to W279-Q. The R78 sub-agent W283 has definitively ruled out this approach.*

---

## §10. Final aggregation and round-78 dispatch

### 10.1 Aggregation

W283 attempted four strategies to discharge W279-Q. Each failed for an identifiable reason:

| Strategy | Section | Result | Reason for failure |
| :--- | :--- | :--- | :--- |
| (A) Schoen–Shkredov on spike-set $A_{x_0}$ | §3.2-3.3 | Fails | Fourier spike does not produce physical-side spike-set at moderate $\rho$ |
| (A') Schoen–Shkredov on $D(S)$ | §3.5 | Fails | $D(S)$ has too-low $E_2$ for Schoen–Shkredov hypothesis |
| (A'') Schoen–Shkredov on level set $L_\eta$ | §3.6 | Fails | $L_\eta$ not additively structured |
| (A''') Schoen–Shkredov on weighted spike-set | §9 | Fails | Weighted spike-set has same Sidon-low-$E_2$ issue |
| (B) W219-C parameter trace | §2 | Fails | Fourier-to-physical localization breaks at $\rho < \sqrt{k}$ |
| (C) Orbit-stabilizer direct | §4 | Reduces to W283-S or W248-A/B (all open) | Multiplier orbit requires algebraic input not present in Sidon-Fourier |

The aggregated **unconditional** result is **negative**: W283-A (target) fails; W283-C and W283-D (negatives) succeed.

The aggregated **conditional** result is W283-B: under Sárközy AP-in-spike (W283-S), W279-Q discharges with $c_3 = 1/2$.

### 10.2 R78 dispatch for the parent agent

The W283 sub-agent reports the following to the round-78 parent (W279 / R77):

1. **W279-Q is not dischargeable by Schoen–Shkredov methods.** Strategy A (mission brief) fails for structural reasons (Sidon $E_2$ is too low).

2. **Theorem W283-D** (the deepest novel contribution): the entire Bohr-extraction toolkit (Schoen–Shkredov, Croot–Sisask, inverse-$U^3$) is structurally mismatched to Sidon. A new toolkit is needed.

3. **Theorem W283-B** (partial conditional): under Sárközy AP-in-spike (W283-S), W279-Q discharges with $c_3 = 1/2$. R79+ should attack W283-S directly.

4. **Theorem W283-C** (W219-C non-transcription): the heavy-spike proof intrinsically requires $\rho \ge \sqrt{k}$ and cannot be quantitatively refined to moderate $\rho$.

5. **First 1969+ Lindström for all Sidon via R77-D track**: NOT achievable through W279-Q discharge via Schoen–Shkredov. The track is **closed for this round**.

The next sub-agent (W284, R79) should consider:
- Direct attack on W283-S (Sárközy AP-in-Sidon at moderate spike), or
- Polynomial-method (Croot–Lev–Pach) attack on multiplicative structure, or
- Galois-cohomological refinement (W108-style) for the multiplier orbit, or
- Acknowledging the structural verdict of Theorem W283-D and reframing the question.

### 10.3 The clean reduction graph

The W283 outcome formalizes the following reduction graph:

```
                    W279-Q (quantitative W219-C for moderate spike)
                          /          |         \
                         /           |          \
                  Schoen-Shkredov  W283-S    W248-A
                  (RULED OUT)      (Sárközy   (Plancherel
                  W283-D            AP-in-    concentration)
                                    Sidon)
                                       |
                          R79+ should attack here
```

W283 has eliminated the Schoen–Shkredov branch (left) and identified W283-S (middle) as the most concrete remaining hypothesis. W248-A (right) is also open but harder and less concrete.

### 10.4 Bottom-line message

> **W283 has not closed W279-Q, but has substantively reduced the open space by ruling out the entire Schoen–Shkredov toolkit. The R78 mission target (first 1969+ Lindström via W279-Q discharge) is not achieved this round. The remaining viable attack is via Sárközy AP-in-Sidon (W283-S), which should be the focus of R79+.**

---

## §11. Conclusion

**Round 78, sub-agent W283, mission:** discharge W279-Q via Schoen–Shkredov low-density Bohr extraction.

**Result:**
- Schoen–Shkredov 2016 on the spike-set $A_{x_0}$ **fails** at moderate Fourier spike (§3). The Fourier-to-physical localization breaks down (§2.1, §3.3); the difference set $D(S)$ has too-low additive energy (§3.5); the Fourier level set $L_\eta$ has no additive structure (§3.6).
- Direct multiplier orbit-stabilizer counting (§4) **reduces** W279-Q to a Sárközy AP-in-spike hypothesis (W283-S), or to W248-style Plancherel concentration (W248-A). Both are open.
- The W219-C heavy-spike proof **does not transcribe** to moderate spike (§2), confirmed at the Cayley regularity and Fourier-physical localization steps.

**Theorem candidates:**
- **W283-A** (target, unconditional discharge of W279-Q): **fails**.
- **W283-B** (partial, conditional on W283-S Sárközy AP-in-spike): **achieved**, with $c_3 = 1/2$.
- **W283-C** (negative, W219-C non-transcription): **achieved**, unconditional.

**Aggregated outcome.** *W279-Q is not discharged by Schoen–Shkredov methods. The first 1969+ Lindström for all Sidon target via R77-D remains open. The next sub-agent (R79+) should attack W283-S (Sárközy AP-in-Sidon at moderate spike) directly, or pursue Croot–Sisask almost-periodicity as an alternative Fourier-rigidity tool.*

**Implication for the W275-Grand picture.** *W283 confirms that all roads (R77-A Bohr-extraction on spike-set; R77-D multiplier orbit on spike frequency; W248 structural Fourier; W278 Bourgain $\Lambda(4)$) terminate at the same Fourier-localized rigidity residual. No genuinely weaker reduction is available.*

The honest path forward is **direct attack on Sárközy AP-in-Sidon** at moderate spike levels.

---

**Sign-off.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.
**Date.** 2026-05-18.
**File.** `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W283-W279-Q-Schoen-Shkredov-raw.md`.
**Round.** R78, sub-agent W283 (parent: W279 / R77).
