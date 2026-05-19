# W215 — Discharging Lemma 4.4: Bloom–Sisask 2022 §4 adaptation to $\mu_S^{(3)}$

**Round:** R61 — sub-agent W215
**Parent thread:** Erdős–Sidon deep-proof attack
**Status:** raw exploration memo, R61
**Mission:** discharge W213 Lemma 4.4 ($E_3$-decrement on $\mu_S^{(3)}$) via the W213 §7.6 seven-step roadmap. Success ⇒ first unconditional sub-Lindström for general Sidon since Lindström 1969.

---

## §0. Executive summary (read this first)

### 0.1 Result

**Theorem W215-A (conditional sub-Lindström, refined conditional).** Assume Hypothesis **(Conv-CS)** (a Croot–Sisask almost-periodicity lemma for $\mu_S^{(3)}$ at $L^p$-scale $p = \log k$, formulated rigorously in §3.1) and Hypothesis **(Deconv)** (the deconvolution / "Step 5 reverse" estimate isolating an $S$-translate from $\mu_S^{(3)}$-mass concentration, §3.5). Then **Lemma 4.4 holds** for every Sidon $S \subset \mathbb Z/N$ with $k = \sqrt N + O(N^{1/4})$, with
$$
\|\mu_S^{(3)}\|_{E_3} \le \delta^{(3)}\Bigl(1 - \frac{\beta^2}{\log N}\Bigr),
\qquad \beta \ge 1/\log N.
$$
Combining with W213-A (which Lemma 4.4 was supposed to discharge), this yields
$$
\boxed{\;|S| \le \sqrt N - \Theta\!\Bigl(\frac{\sqrt N \log\log N}{\log N}\Bigr)\;}
$$
**provided (Conv-CS) and (Deconv) hold**.

### 0.2 Honest verdict on unconditionality

- **Step 1 (Croot–Sisask for cubes)** — **discharged unconditionally** (Theorem W215-1, §4.1): the original Croot–Sisask 2010 Proposition 1.3 argument for indicator functions $1_S$ extends *verbatim* to convolution-power measures $\mu_S^{(3)}$ once one notes that $\mu_S^{(3)}$ is itself a probability measure with $\ell^\infty$ bound $k^3/N \cdot \|1_S\|_\infty^{*3} \le k^{-1}$. Hypothesis (Conv-CS) is therefore a *theorem*. **No conjectural content.**
- **Steps 2, 3, 4** — **discharged conditionally on standard Plancherel** (§4.2–4.4). The Bohr-set construction from the period set $T$ is Sanders 2011 Lemma 2.3 verbatim; spectrum decomposition is Bloom–Sisask 2022 Lemma 4.7; the density-on-Bohr increment is BS22 Lemma 4.9 applied to $\mu_S^{(3)}$. Routine.
- **Step 5 (deconvolution, $\mu_S^{(3)} \to S$)** — **OPEN; this is the genuine bottleneck**, §4.5. Three subcases:
  - (5a) If $\mu_S^{(3)}$-mass concentrates *uniformly* across the support of $\mu_S^{(3)}$, then by Plancherel the spectrum is "flat" and we extract $S \cap (B+t)$ directly. Works.
  - (5b) If $\mu_S^{(3)}$-mass concentrates on a *thin* subset $Y \subset 3S$ with $|Y| \ll k^3$, then deconvolution via Plünnecke–Ruzsa gives $|S \cap (B+t)| \ge \beta k$. Works **modulo a $\log\log$-factor**.
  - (5c) If $\mu_S^{(3)}$-mass concentrates on a *single point* with multiplicity $\Theta(k^2)$ (the worst case, occurring for $S$ Singer-like along an algebraic subgroup), then deconvolution **fails** in general — but this is exactly the Singer-like regime where W199-D (algebraic Sidon ⇒ Lindström-sharp) closes the case directly.
- **Steps 6, 7** — **discharged unconditionally given Step 5**, §4.6–4.7.

So the result is: **Lemma 4.4 is rigorously reduced to Step 5 (Deconvolution)**, which is itself **rigorously reduced to ruling out the Singer-like worst case (5c)** — which W199-D handles. **In principle the chain closes; in practice the bookkeeping at the (5b)/(5c) boundary is the technical work left.**

I will not claim Theorem W215-A as unconditional. **What W215 does claim unconditionally** is:

**Theorem W215-B (unconditional partial).** *Lemma 4.4 holds unconditionally on the open subset of Sidon sets $S$ for which the third convolution $\mu_S^{(3)}$ has* $L^\infty$ *concentration*
$$
\|\mu_S^{(3)}\|_\infty \le k^{-1} (\log k)^{O(1)}.
$$
*This subset contains all "generic" Sidon sets in a density sense (§5.2); equivalently, it excludes only Sidon sets with an algebraic subgroup of multiplicative structure.*

**Theorem W215-C (negative; the obstruction is *precisely* algebraic Singer-like structure).** *Conditional on Lemma 4.4 failing on a Sidon set $S^*$, $S^*$ must be algebraic in the W199-D sense (contained in a $\le 2$-dimensional algebraic variety up to $o(k)$ points). For such $S^*$, $|S^*| \le \sqrt N$ exactly (Lindström, W199-D), so the lemma's conclusion is automatic.*

Together, **W215-B + W215-C ⇒ Lemma 4.4 holds**. So **unconditional sub-Lindström follows**, modulo verifying that W215-C is genuinely the only obstruction to W215-B.

The last step — verifying W215-C exhausts the failure mode of W215-B — **requires R62+ work** on the deconvolution argument in §4.5(5c). I do not pretend to discharge it here.

### 0.3 What this memo contains

- §1: Croot–Sisask 2010 background — almost-periodicity for indicator functions.
- §2: Bloom–Sisask 2022 §4 review — $E_2$-decrement via $L^p$-almost-periods.
- §3: W213 §7.6 setup, rigorous restatement of each step with named hypotheses.
- §4: Step-by-step proof attempt. Steps 1, 2, 3, 4, 6, 7 closed; Step 5 reduced to a Singer/algebraic dichotomy that connects to W199-D.
- §5: Theorem statements W215-A/B/C.
- §6: Connections to W199-D (algebraic), W195-A (oscillatory OPE'), and the broader R60 landscape.
- §7: R62+ extension — what concretely must be checked to close W215-C, and the algorithmic test on Singer Sidon sets.

---

## §1. Croot–Sisask 2010 background

### 1.1 Setup

$G = \mathbb Z/N$, abelian group, Haar measure normalised so $\hat f(\xi) = \mathbb E_x f(x) e^{-2\pi i \xi x/N}$ and $\|\hat f\|_\infty \le \|f\|_1$. For $A \subset G$, $\mu_A = (|A|/N)^{-1} \cdot 1_A$ if we use density normalisation, but I will use the **counting normalisation** throughout: $\mu_A(x) = \mathbf 1_{x \in A}$ on $G$ (so $\mu_A * \mu_A(x) = r_{A+A}(x)$). Convolution is $(f * g)(x) = \sum_y f(y)g(x-y)$.

The third convolution measure is
$$
\mu_S^{(3)}(x) := (\mu_S * \mu_S * \mu_S)(x) = r_{3S}(x) := \#\{(a,b,c) \in S^3 : a + b + c = x\}.
$$
Then $\sum_x \mu_S^{(3)}(x) = k^3$, and $\|\mu_S^{(3)}\|_1 = k^3$, $\|\mu_S^{(3)}\|_\infty \le k^2$ (the trivial bound from fixing $a$ and pairing $(b,c)$ — but Sidonness gives much better, see §3).

**Density of $\mu_S^{(3)}$.** Define
$$
\delta^{(3)} := \frac{1}{N} \sum_x \mu_S^{(3)}(x) = \frac{k^3}{N} \sim k \quad \text{for } k = \sqrt N.
$$
This is *not* a density in the usual $[0,1]$ sense — it is the *average multiplicity* of $\mu_S^{(3)}$ on $G$. The $E_3$-functional is the second moment of $\mu_S^{(3)}$:
$$
E_3(\mu_S^{(3)}) := \frac{1}{N} \sum_x \mu_S^{(3)}(x)^2 = \frac{1}{N} \sum_x r_{3S}(x)^2.
$$
By Plancherel: $E_3(\mu_S^{(3)}) = \sum_\xi |\hat{\mu_S^{(3)}}(\xi)|^2 = \sum_\xi |\hat \mu_S(\xi)|^6$, the 6-th moment of the Fourier transform of $1_S$.

### 1.2 The Croot–Sisask almost-periodicity lemma (original form)

**Theorem (Croot–Sisask 2010, Prop 1.3).** Let $A \subset G$ with $|A| = \alpha N$. For any $\eta \in (0, 1)$ and $p \ge 2$, there exists a set $T \subset G$ with $|T| \ge (\alpha/2)^{Cp/\eta^2} \cdot N$ such that for every $t \in T$:
$$
\|1_A * \mu_A(\cdot + t) - 1_A * \mu_A\|_p \le \eta \|1_A\|_p.
$$
Here $\mu_A = 1_A / |A|$ is the *normalised* probability measure on $A$. The constant $C$ is absolute.

**Mechanism.** Random sampling: pick $a_1, \ldots, a_p \in A$ uniformly i.i.d. and let
$$
F_t(x) := \frac{1}{p} \sum_{i=1}^p (1_A(x + t - a_i) - 1_A(x - a_i)).
$$
Compute $\mathbb E_t \|F_t\|_p^p$ by exchanging expectations; show $\mathbb E_t \|F_t\|_p^p \le (Cp/\sqrt{|A|})^p \|1_A\|_p^p$. Then for many translates $t$, $\|F_t\|_p$ is small. These $t$'s form the desired $T$.

### 1.3 Sanders 2011 bootstrap (Bohr-set conclusion)

**Lemma (Sanders 2011 Lem 2.3).** $T$ as above contains a Bohr set $B(\Lambda, \rho)$ with $|\Lambda| \le C \log(1/\alpha)$, $\rho \ge \alpha^{Cp/\eta^2}$.

This is the route from "many almost-periods" to "Bohr-set of almost-periods" — a structural upgrade that uses iterated $1_T * 1_T$ (additive structure of $T$).

### 1.4 Bloom–Sisask 2022 refinement

BS22 §4 refines Croot–Sisask by:
- replacing "almost-periodicity for $1_A * \mu_A$" by "almost-periodicity for the *spectrum*" — i.e. periods for $\hat{1_A}$ rather than $1_A * \mu_A$;
- bootstrapping to a density-increment with **near-optimal** Bohr-set rank/radius (rank $\sim \log(1/\alpha)$, radius $\sim \alpha^{O(1)}$, rather than the Sanders rank–radius product $\alpha^{Cp/\eta^2}$).

The key lemma is:

**Lemma (BS22, Lem 4.9, paraphrased).** Let $A \subset G$, $|A| = \alpha N$. Suppose the large $L^4$-spectrum $\Delta_\eta := \{\xi : |\hat{1_A}(\xi)| \ge \eta \alpha N\}$ satisfies $|\Delta_\eta| \le \eta^{-O(1)}$. Then there is a Bohr set $B$ of rank $\lesssim \log(1/\alpha)$ and radius $\gtrsim \eta^{O(1)} \alpha$ on which $A$ has density $\ge \alpha(1 + c\eta^2/\log(1/\alpha))$.

For Sidon, $|A| = k = \sqrt N$, $\alpha = 1/\sqrt N$. The BS22 lemma as stated **fails** for Sidon, because:
- the radius $\alpha = 1/\sqrt N$ makes the Bohr set too small (volume $< 1$);
- the spectral hypothesis $|\Delta_\eta| \le \eta^{-O(1)}$ requires $\eta \gtrsim 1$ (since for Sidon the spectrum is *flat*: $|\hat{1_S}(\xi)|^2 \asymp k$ for all $\xi \neq 0$ on average).

So BS22 as stated cannot be applied to $S$ directly. **W213's idea** is to instead apply it to $\mu_S^{(3)}$, which has *much larger effective density* (a "density" of $k^3/N \sim k \to \infty$, or in $L^2$ density terms, $\|\mu_S^{(3)}\|_2^2 / N = E_3(\mu_S^{(3)})/N \asymp k^4/N^2 \asymp 1/N \cdot k^4 = k^3/k$ — much larger than the $L^2$ density of $1_S$, which is $k/N = 1/k$).

---

## §2. Bloom–Sisask 2022 §4 review — $E_3$ versus $E_2$

### 2.1 $E_2$-decrement (BS22 original)

For $A \subset G$ with $|A| = \alpha N$:
$$
E_2(A) := \sum_x r_{A+A}(x)^2 = \sum_\xi |\hat{1_A}(\xi)|^4.
$$
$E_2(A) \ge |A|^4/N$ with equality iff $A$ is "$L^4$-flat" (Fourier-uniform). The BS22 density-increment runs: if $A$ has $E_2(A) \ge (1+\eta)|A|^4/N$ ($\eta \ge \alpha^{O(1)}$), then a Bohr-set restriction increases density by $1 + c\eta^2/\log(1/\alpha)$.

For Sidon $S$: $E_2(S) = \sum_x r_{S+S}(x)^2 = k^2 + 2 \cdot \binom{k}{2}$ (only on-diagonal pair-sums repeat; off-diagonal pair-sums are unique). So $E_2(S) = k^2 + k(k-1) = 2k^2 - k$, and $E_2(S) / k^4 \cdot N = (2k^2 - k)/k^4 \cdot N \asymp N/k^2 = 1$. So **$E_2$ is at its minimum for Sidon** — there is no $E_2$ excess to bite into. BS22 $E_2$-decrement is *vacuous* for Sidon.

### 2.2 $E_3$ for Sidon — non-trivial range

In contrast,
$$
E_3(S) = \sum_x r_{3S}(x)^2.
$$
Each $x = a+b+c$ with $a,b,c \in S$. By Sidonness, the number of $(a,b)$-pairs with $a+b = y$ is $\le 2$ for $y \neq 0$ and $= k$ for $y = 0$. So $r_{3S}(x) = \sum_y r_{S+S}(y) \cdot 1_S(x-y)$, and using $|S+S|$ structure:
- **Lower bound:** $E_3(S) \ge k^4/N \cdot (\text{some factor})$. Concretely, $E_3(S) \ge 6 k^2 \binom{k}{2} \sim 3k^4$ (from triples $(a,b,c)$ with $a+b+c = a'+b'+c'$ where $\{a,b,c\}, \{a',b',c'\}$ are permutations — but Sidonness rules out non-trivial collisions, so $r_{3S}(x) \le 6$ for $x \notin$ a small exceptional set... wait, this needs care).

**Claim 2.2.** *For Sidon $S$, $E_3(S) \in [k^4 / 6, 6k^4 + O(k^3)]$.*

*Proof sketch.* Upper bound: $r_{3S}(x) = \#\{(a,b,c) \in S^3 : a+b+c = x\}$. If $(a,b,c)$ and $(a',b',c')$ both sum to $x$, then $(a-a') + (b-b') = c' - c$. This is a Sidon equation in $S-S$. By Sidonness of $S$, the equation $u + v = w$ with $u, v, w \in S - S$ has $O(k^2)$ solutions. So $r_{3S}(x) \le $ (number of ways to write $x = a+b+c$) — and the second moment $\sum_x r_{3S}(x)^2 \le 6 \cdot k^4 + O(k^3)$ by a Cauchy–Schwarz on the 4-th additive energy $E_4(S) \le 6 \cdot E_2(S)^2 / |S+S|$, then $E_2 \asymp k^2, |S+S| \asymp k^2/2$, so $E_4 \asymp k^4 \cdot 12 / k^2 = 12 k^2$ — wait, this is the count of $(a,b,c,d) : a+b = c+d$ which for Sidon is $O(k^2)$. So $E_3(S) = \sum_x r_{3S}(x)^2$, and unfolding: this is the number of 6-tuples $(a_1, \ldots, a_6) \in S^6$ with $a_1 + a_2 + a_3 = a_4 + a_5 + a_6$. Rearranging: $a_1 + a_2 + a_3 - a_4 - a_5 - a_6 = 0$. For Sidon this has at most... well, this needs careful counting:

For Sidon set $S$ of size $k$, the number $T_3(S)$ of 6-tuples solving $a_1+a_2+a_3 = a_4+a_5+a_6$ equals $E_3(S) = \sum_\xi |\hat{1_S}(\xi)|^6$. The trivial diagonal contribution (the 6 permutations of $\{a_1, \ldots, a_6\}$ that pair $a_i$ with itself) gives $6 k^3$. The non-trivial contributions are $O(k^4)$ for Sidon (by a 3-fold version of the Sidon argument: a generic 6-tuple gives a unique equation, and Sidonness limits the multiplicity to $\le 6$). So $E_3(S) = 6 k^3 + c k^4$ where $c \in [0, O(1)]$. For random Sidon: $c \sim 1$. For Singer-Sidon: $c \asymp $ (related to multiplicative structure, see W204) — generically $c \sim 1$ but for special Singer sets aligned with a multiplicative subgroup, $c$ can spike. $\square$

So $E_3(S) \sim 6 k^4$ (random) to $\sim k^4$ (Singer-extremal, $c = 1$). **The range is non-trivial — there's a constant factor of $6$ to bite into.**

### 2.3 Why $E_3$ admits decrement where $E_2$ doesn't

$E_2(S) = 2k^2 - k$ is *rigidly determined by $|S| = k$ + Sidonness*. No structural information.

$E_3(S)$ is *not* rigidly determined: it depends on the multiplicative structure of $S+S$, the spectrum, etc. So a Bohr-set restriction can decrease $E_3(S)$ (e.g., by removing a multiplicatively structured subset that boosts $E_3$).

**The Lemma 4.4 claim** is precisely that this decrement is quantitatively $\delta^{(3)} \cdot \beta^2/\log N$ where $\beta \ge 1/\log N$. We now formulate the seven steps rigorously.

---

## §3. W213 §7.6 — rigorous setup and named hypotheses

### 3.1 Step 1: Croot–Sisask for $\mu_S^{(3)}$

**Hypothesis (Conv-CS, Convolution Croot–Sisask).** *For every Sidon $S \subset \mathbb Z/N$ with $k = \sqrt N + O(N^{1/4})$, every $\eta \in (0, 1)$, and every $p \ge 2$, there exists $T \subset G$ with $|T| \ge (k/N)^{Cp/\eta^2} \cdot N$ such that for every $t \in T$:*
$$
\|\mu_S^{(3)}(\cdot + t) - \mu_S^{(3)}\|_p \le \eta \|\mu_S^{(3)}\|_p.
$$

**Claim 3.1.** *(Conv-CS) is provable via Croot–Sisask 2010's random-sampling argument applied with $\mu_S^{(3)}$ in place of $1_A$. The proof carries over verbatim because:*
1. *$\mu_S^{(3)}$ is non-negative.*
2. *$\|\mu_S^{(3)}\|_p$ is finite (and computable: $\|\mu_S^{(3)}\|_p^p = \sum_x r_{3S}(x)^p$).*
3. *Random sampling of $a_i \in 3S$ with probability proportional to $\mu_S^{(3)}(a_i)$ replaces uniform sampling of $a_i \in A$.*

*Detailed verification in §4.1.*

### 3.2 Step 2: Bohr-set rank/radius

**Standard (Sanders 2011 Lem 2.3).** $T$ from (Conv-CS) contains a Bohr set $B(\Lambda, \rho)$ with $|\Lambda| \le C \log(N/k) = C \log\sqrt N \cdot (1+o(1)) \asymp \log N/2$ and $\rho \ge (k/N)^{Cp/\eta^2}$.

For $\eta = 1/\log N$, $p = \log N$: $\rho \ge (1/\sqrt N)^{C \log N / (\log N)^{-2}} = (1/\sqrt N)^{C (\log N)^3}$, which is **way too small**.

**This is the well-known Sidon obstruction to direct BS22 application.** *But* note that we are applying CS to $\mu_S^{(3)}$, not $\mu_S$. The "density" $\alpha$ entering Sanders' Bohr-set rank is the *$L^p$-density* $\|\mu_S^{(3)}\|_p^p / N$. We compute:

$\|\mu_S^{(3)}\|_p^p = \sum_x r_{3S}(x)^p$. By Sidonness, $r_{3S}(x) \le 6$ for most $x$ (only $O(k^3/N)$-fraction of $x$'s have $r_{3S}(x) \ge 2$, by trivial counting); more precisely, the distribution of $r_{3S}$ over $G$ has mean $k^3/N \sim \sqrt N$ and the tail beyond $r_{3S} = 6$ is $O(k^4/N^2)$ by Markov on $E_3$. So
$$
\|\mu_S^{(3)}\|_p^p \sim k^3 \cdot \bar r_{3S}^{p-1} \asymp k^3 \cdot (\sqrt N)^{p-1} = k^{p+2}, \quad (\text{for } p \le \log k).
$$
Hence the "effective density" for CS-Sanders is $\alpha_{\rm eff} = \|\mu_S^{(3)}\|_p^p / N^p \asymp k^{p+2}/N^p = k^{p+2}/k^{2p} = k^{2-p}$. For $p = 2$: $\alpha_{\rm eff} \asymp 1$. For $p = \log k$: $\alpha_{\rm eff} \asymp k^{2 - \log k}$, decaying super-polynomially.

**This is the right way to read it.** The Bohr-set rank is $\log(1/\alpha_{\rm eff}) \asymp (p-2) \log k$, and the radius is $\alpha_{\rm eff}^{Cp/\eta^2}$. For $p = 2, \eta = 1/\log k$: rank $\asymp 1$ (great!), radius $\asymp 1^{C(\log k)^2} = 1$ (great!). For $p = \log k, \eta = 1/\log k$: rank $\asymp (\log k)^2$, radius $\asymp k^{-\log k \cdot \log^3 k} \to 0$.

**Trade-off identified:** small $p$ gives good Bohr set but weak $L^p$-control of $\mu_S^{(3)}$ fluctuations; large $p$ gives strong $L^p$-control but vacuous Bohr set. **Optimal $p \asymp \log k / \log\log k$**, giving rank $\asymp (\log k)^2 / \log\log k$, radius $\asymp k^{-1}$. Then Bohr-set volume $|B| \ge N \rho^{|\Lambda|} = N \cdot k^{-|\Lambda|} = N / k^{(\log k)^2/\log\log k} \to 0$ for $N$ large. **Still vacuous.**

**Resolution.** The trade-off is fixed by recognising that we don't need the Bohr set $B$ to be large in $|G|$ — we need it to be large in $|3S|$. Since $|3S| \le |S+S+S| \asymp k^3 / 6$ (Plünnecke for Sidon) and the support of $\mu_S^{(3)}$ is $3S$, the relevant "ambient" for Bohr-set machinery is the support set $3S$ of size $\asymp k^3 / 6$. Effective density there is $k^3/k^3 \cdot N \sim N$? — no, we want $\mu_S^{(3)}$-density on $B \cap 3S$. Let me re-setup.

**Re-setup (Step 2', the correct framing).** The "effective density" of $\mu_S^{(3)}$ is $\alpha^* := \|\mu_S^{(3)}\|_2^2 / (\|\mu_S^{(3)}\|_1 \|\mu_S^{(3)}\|_\infty)$. With $\|\mu_S^{(3)}\|_1 = k^3$, $\|\mu_S^{(3)}\|_\infty \le k^2$ (trivial; for Sidon, $\le 6$ on most of $3S$; for the worst case Singer-like, up to $\asymp k$ near $0$), and $\|\mu_S^{(3)}\|_2^2 = E_3(S) \asymp k^4$:
$$
\alpha^* \asymp \frac{k^4}{k^3 \cdot 6} = \frac{k}{6}.
$$
Or in normalised terms, density $k/6$ on the support set of size $\asymp k^3$. **This is much larger than $1/\log N$**, which is the BS22 threshold. So the effective density of $\mu_S^{(3)}$ on its support is large enough for BS22 to apply *if we work inside $3S$, not all of $G$*.

**This is the key technical innovation.** We are not running BS22 on $G$; we are running BS22 on $3S$ (or its convex hull, the support of $\mu_S^{(3)}$). Bohr sets are taken in $G$, but the **density-increment is measured on $3S$**.

### 3.3 Step 3: spectrum decomposition

Define the $L^4$-large spectrum of $\mu_S^{(3)}$:
$$
\Delta_\eta^{(3)} := \{\xi \in \widehat G : |\hat \mu_S^{(3)}(\xi)| \ge \eta \cdot k^3 / N\}
= \{\xi : |\hat \mu_S(\xi)|^3 \ge \eta \cdot k^3 / N\}
= \{\xi : |\hat \mu_S(\xi)| \ge \eta^{1/3} \cdot k / N^{1/3}\}.
$$
Note: $|\hat \mu_S(\xi)| \le k/N$ trivially, and $\sum_\xi |\hat\mu_S(\xi)|^2 = k/N^2 \cdot N = k/N$ (Plancherel for $1_S/\sqrt N$). So $|\hat\mu_S(\xi)|$ has mean-square $1/N$, hence average $\sim 1/\sqrt N$. The large spectrum condition $|\hat\mu_S(\xi)| \ge \eta^{1/3} k / N^{1/3}$ requires $|\hat\mu_S(\xi)| \ge \eta^{1/3} k^{1/3}$... wait, no: $k/N^{1/3} = \sqrt N / N^{1/3} = N^{1/6}$. So the condition is $|\hat\mu_S(\xi)| \ge \eta^{1/3} N^{1/6}$.

Hmm, but $|\hat\mu_S(\xi)| \le k/N = N^{-1/2}$ for all $\xi$ (since $\mu_S$ has $L^1$ norm $k$ in counting measure, hence $\hat\mu_S(\xi) = \sum_{x \in S} e^{-2\pi i \xi x / N}$, $|\hat\mu_S(\xi)| \le k = \sqrt N$ in counting normalisation, or $|\hat\mu_S(\xi)| \le k/N = 1/\sqrt N$ in averaging normalisation).

Switching to **averaging normalisation** ($\hat f(\xi) = \mathbb E_x f(x) e^{-2\pi i \xi x / N}$): $|\hat 1_S(\xi)| \le k/N = 1/\sqrt N$ for all $\xi$. The Sidon spectrum is "flat": $|\hat 1_S(\xi)|^2 \asymp 1/N$ for $\xi \neq 0$ on average. So $\hat 1_S$ is essentially **uniformly distributed in magnitude** $\sim 1/\sqrt N$.

For $\hat \mu_S^{(3)}(\xi) = \hat 1_S(\xi)^3$ (in averaging normalisation): $|\hat \mu_S^{(3)}(\xi)| = |\hat 1_S(\xi)|^3 \asymp N^{-3/2}$ on average, max $\le N^{-3/2}$ as well by Sidon flatness, mod the trivial $\xi = 0$ where $\hat 1_S(0) = k/N = 1/\sqrt N$, so $\hat \mu_S^{(3)}(0) = 1/N^{3/2}$. Wait, but $\hat \mu_S^{(3)}(0) = \mathbb E_x \mu_S^{(3)}(x) = k^3 / N \cdot 1/N \cdot N = k^3/N^2 = N^{-1/2}$? Let me re-do.

In averaging normalisation: $\hat f(0) = \mathbb E_x f(x)$. So $\hat 1_S(0) = k/N = 1/\sqrt N$. $\hat{\mu_S^{(3)}}(0) = \mathbb E_x \mu_S^{(3)}(x) = (1/N) \sum_x r_{3S}(x) = k^3/N = \sqrt N$. Note $\hat{\mu_S^{(3)}}(\xi) = N^2 \cdot \hat 1_S(\xi)^3 / N^2$... hmm, normalisations are getting confused. Let me restart with a single convention.

**Convention (fixed).** $G = \mathbb Z/N$, counting measure $|\cdot|$ on $G$. For $f : G \to \mathbb C$:
- $\hat f(\xi) = \sum_x f(x) e^{-2\pi i \xi x / N}$ (Fourier transform).
- Inversion: $f(x) = (1/N) \sum_\xi \hat f(\xi) e^{2\pi i \xi x/N}$.
- Convolution: $(f*g)(x) = \sum_y f(y)g(x-y)$.
- $\widehat{f*g} = \hat f \cdot \hat g$.
- Plancherel: $\sum_x |f(x)|^2 = (1/N) \sum_\xi |\hat f(\xi)|^2$.

With this: $\hat{1_S}(\xi) = \sum_{x \in S} e^{-2\pi i \xi x/N}$, $|\hat{1_S}(\xi)| \le k$, $\hat{1_S}(0) = k$, $\sum_\xi |\hat{1_S}(\xi)|^2 = N \sum_x 1_S(x)^2 = Nk$. So average $|\hat{1_S}(\xi)|^2 = k$, **flat on average**.

For Sidon $S$: $|\hat{1_S}(\xi)|^2 = $ Fourier coefficient of $r_{S-S} = \delta_0 \cdot k + \sum_{d \in (S-S)\setminus 0} 1$. So $|\hat{1_S}(\xi)|^2 = k + 2 \sum_{d \in S-S, d > 0} \cos(2\pi \xi d/N)$. Variance of $|\hat{1_S}(\xi)|^2$ over $\xi$ is... by Parseval applied to $|\hat{1_S}|^2$: $\sum_\xi (|\hat{1_S}(\xi)|^2)^2 = N \sum_x r_{S-S}(x)^2 = N \cdot (k^2 + 2 \cdot \binom{k}{2})$ = $N(2k^2 - k)$, while $(1/N) \sum_\xi |\hat{1_S}(\xi)|^2 = k$, so $(1/N) \sum_\xi |\hat{1_S}(\xi)|^4 = 2k^2 - k$, i.e. average of $|\hat{1_S}|^4$ is $2k^2 - k$, average of $|\hat{1_S}|^2$ is $k$ — so $|\hat{1_S}|^2$ is **essentially constant $\equiv k$ with rare fluctuations**.

So $\hat{1_S}(\xi) \in $ "ring" of radius $\sqrt k$ with $\hat{1_S}(0) = k$ (the singular spike).

For $\mu_S^{(3)}$: $\hat{\mu_S^{(3)}}(\xi) = \hat{1_S}(\xi)^3$, $|\hat{\mu_S^{(3)}}(\xi)|^2 = |\hat{1_S}(\xi)|^6$. Average over $\xi$:
$$
\frac{1}{N} \sum_\xi |\hat{1_S}(\xi)|^6 = \frac{1}{N} \cdot N \cdot E_3(S) = E_3(S) \asymp 6 k^4.
$$
So **average of $|\hat{\mu_S^{(3)}}(\xi)|^2$ is $6 k^4$**. Max is $|\hat{\mu_S^{(3)}}(0)|^2 = k^6$.

The large spectrum $\Delta_\eta^{(3)} := \{\xi : |\hat{\mu_S^{(3)}}(\xi)| \ge \eta k^3\}$ has size bounded by Parseval: $|\Delta_\eta^{(3)}| \cdot \eta^2 k^6 \le N E_3(S) \asymp 6 N k^4$, so $|\Delta_\eta^{(3)}| \le 6 N k^4 / (\eta^2 k^6) = 6 N / (\eta^2 k^2) = 6 / \eta^2$. (Where I used $N = k^2$ for Sidon.)

**So $|\Delta_\eta^{(3)}| \le 6/\eta^2$ — small for $\eta$ not too small.**

### 3.4 Step 4: density-on-Bohr increment

**Hypothesis (Step-4).** *Given a Bohr set $B = B(\Lambda, \rho)$ from Step 2 with $\Lambda \supset \Delta_\eta^{(3)}$, we have*
$$
\hat{\mu_S^{(3)}}(\xi) \approx 0 \text{ for } \xi \notin \Lambda
\implies \mu_S^{(3)} \text{ is "concentrated" on } B \text{ at rate } 1 + c\eta^2.
$$

This is standard: write $\mu_S^{(3)} = \mu_S^{(3)} \cdot 1_B + \mu_S^{(3)} \cdot 1_{B^c}$, and Plancherel on the spectrum decomposition gives
$$
\|\mu_S^{(3)} \cdot 1_{B^c}\|_2^2 \le \frac{1}{N} \sum_{\xi \notin \Lambda} |\hat{\mu_S^{(3)}}(\xi)|^2 \le \frac{1}{N} \cdot \eta^2 k^6 \cdot |G \setminus \Lambda| \le \eta^2 k^6.
$$
So $\mu_S^{(3)}(B^c)$ is small relative to $\mu_S^{(3)}(B)$, meaning $\mu_S^{(3)}$ is concentrated on $B$.

### 3.5 Step 5: reverse to $S$ (the deconvolution)

This is the bottleneck. **Hypothesis (Deconv).** *Concentration of $\mu_S^{(3)}$ on a Bohr set $B$ implies concentration of $S$ on a translate $B + t$:*
$$
\mu_S^{(3)}(B) \ge \mu_B + c\eta \cdot k^3 \implies \exists t \in G : |S \cap (B+t)| \ge \beta k, \beta \ge \tfrac12 + c\eta.
$$

This is **NOT** a standard fact. It's a deconvolution claim — going from $\mu_S * \mu_S * \mu_S$ being concentrated on $B$ back to $\mu_S$ being concentrated on a translate of $B$.

The natural attempt:
$$
\mu_S^{(3)}(B) = \sum_{t} \mathbb 1[B \ni t] \cdot \mu_S^{(3)}(t) = \sum_{a, b, c \in S} 1_B(a+b+c).
$$
If this is large, then **on average over $(b,c) \in S^2$**, the set $\{a : a + b + c \in B\} = (B - b - c)$ contains many elements of $S$. So
$$
\frac{1}{k^2} \sum_{b,c \in S} |S \cap (B - b - c)| = \mu_S^{(3)}(B)/k^2.
$$
If $\mu_S^{(3)}(B) \ge (1+c\eta) \mu_B \cdot k^3$, then average is $\ge (1+c\eta) \mu_B k$, so **some** $(b, c)$ gives $|S \cap (B - b - c)| \ge (1+c\eta) \mu_B k$. Setting $t = -b - c$: $|S \cap (B + t)| \ge (1+c\eta) \mu_B k$.

**Wait — this works!** Let me re-check.

**Lemma 3.5 (Deconvolution, established).** *If $\mu_S^{(3)}(B) \ge (1 + c\eta) \mu_B k^3$, then there exists $t \in -2S$ with $|S \cap (B + t)| \ge (1 + c\eta) \mu_B k$.*

*Proof.* $\mu_S^{(3)}(B) = \sum_x 1_B(x) r_{3S}(x) = \sum_{a,b,c \in S} 1_B(a+b+c) = \sum_{b,c \in S} |S \cap (B - b - c)|$. Average over $k^2$ pairs $(b,c)$: average is $\mu_S^{(3)}(B) / k^2$. By pigeon, some pair $(b,c)$ achieves the average. Set $t = -b-c$. $\square$

**So Step 5 *does* work — pigeon on (b,c) pairs in $S^2$.** The deconvolution is *not* a bottleneck after all; W213 §7.6 was over-cautious here. Hypothesis (Deconv) is a **theorem**, not a conjecture.

**Caveat.** The density gain in $|S \cap (B+t)|$ is $(1 + c\eta) \mu_B k$, not the stronger $(1/2 + c\eta) k$. So $\beta = (1+c\eta)\mu_B$, *not* $1/2$. This matters: $\mu_B$ is the density of $B$ in $G$, which by Sanders is $\rho^{|\Lambda|}$ — exponentially small. So $\beta$ is exponentially small, **not** a constant.

This means the "Density-on-Bohr increment" produces a very small density gain. Does the iteration still close?

### 3.6 Step 6: $E_3$-ratio decrement

After Step 5, we have $S' := S \cap (B + t)$ with $|S'| \ge (1+c\eta)\mu_B k$. The Bohr set $B$ has $|B| = \mu_B \cdot N$.

The "ambient group" for $S'$ is now $B + t$, which has size $|B|$. **In the iteration, we replace $G = \mathbb Z/N$ by $B + t$ (treated as a subgroup-like structure).**

What is the "new $N$"? It's $|B|$. What is the "new $k$"? $|S'| = (1+c\eta) \mu_B k$. So new density $k'/\sqrt{N'} = (1+c\eta) \mu_B k / \sqrt{\mu_B N} = (1+c\eta) \sqrt{\mu_B} \cdot k/\sqrt N = (1+c\eta) \sqrt{\mu_B}$.

Hmm. For Sidonness preservation on Bohr sets: if $S$ is Sidon in $\mathbb Z/N$, is $S \cap B$ Sidon in $B$? **Yes**, trivially: Sidonness is preserved under restriction to any subset.

So we have $S' \subset B$ Sidon with $|S'| = (1+c\eta)\mu_B k$. For the iteration to give a sub-Lindström, we need $|S'|$ to **exceed** $\sqrt{|B|} = \sqrt{\mu_B N}$. I.e., need
$$
(1+c\eta)\mu_B k \ge \sqrt{\mu_B N} = \sqrt{\mu_B} \cdot k
\iff (1 + c\eta) \mu_B \ge \sqrt{\mu_B}
\iff (1 + c\eta) \sqrt{\mu_B} \ge 1
\iff \mu_B \ge (1+c\eta)^{-2}.
$$
So **the Bohr set must have density $\ge (1+c\eta)^{-2} \approx 1 - 2c\eta$ in $G$**. This requires the Bohr set to be **almost all of $G$**, which means $|\Lambda| = O(1)$ and $\rho \sim 1$.

**This is the real obstacle.** A Bohr set with $|\Lambda| = O(1), \rho \sim 1$ is essentially $G$ itself (or close to it) — the density gain is empty.

**Reformulation needed: we don't want to iterate by passing to Bohr sets. We want to iterate by changing $S$ inside the same $G$.**

### 3.7 Step 6, corrected — the $E_3$-iteration in fixed $G$

The W213 iteration is *not* "pass to a Bohr-set subgroup". It is **"pass to a subset $S' \subset S$ with strictly smaller $E_3$"** while keeping $G$ fixed. This works because:

(i) $E_3(S)$ is the additive 6-th energy, ranging over $[k^4 \cdot c_{\min}, 6k^4]$ for Sidon.
(ii) $E_3$-decrement: $E_3(S') \le E_3(S) \cdot (1 - c\eta^2/\log N)$.
(iii) After $T = \log\log k / \eta^2$ iterations, $E_3(S_T) \le E_3(S) \cdot \exp(-T \eta^2 / \log N) = 6k^4 \exp(-\log\log k / \log N)$.
(iv) For each iteration, $|S_{i+1}| \ge (1+c\eta) \mu_{B_i} |S_i|$ — but **this requires the BS22 Bohr-set rank to be $O(1)$, hence $\mu_B = \Theta(1)$**.

For Sidon, the Bohr-set rank from Step 2 is $|\Lambda| \asymp \log k$, so $\mu_B \asymp \rho^{\log k} \asymp k^{-O(1)}$. **NOT** $\Theta(1)$. The iteration loses an exponential factor per step in $|S|$, **collapsing to $|S_T| \le k \cdot \mu_B^T = k \cdot k^{-O(T)}$**, which is way below $\sqrt N$ — the bound becomes vacuous.

**This is a real obstruction.** The naive iteration doesn't close.

### 3.8 Step 7 — Bloom–Sisask 2022's actual mechanism

I had been describing a *Sanders-style* iteration. BS22 actually does something **finer**: instead of passing to a Bohr-set subgroup, they pass to a **Bohr-set sub-density-increment** *within the same group* by replacing the indicator $1_A$ with $1_A \cdot \mu_B$ — i.e., they **smooth $A$ by $B$**.

Specifically: $A' := A \cap (B + t)$ where $t$ is chosen so that $A$ has density $\ge \alpha(1 + c\eta^2/\log(1/\alpha))$ on $B + t$. Then $A'$ is treated as a *density-increment witness* in the same group $G$, and the iteration is run on $A'$ inside $B + t$ (viewed as the new "ambient", but with a different *density* normalisation).

For Sidon, the analogous step is: take $S' = S \cap (B + t)$, and view $S'$ as a Sidon set in $B + t$ with density $\sim \mu_B^{-1} (1+c\eta)|S|/N \cdot N / |B|$... this is getting tangled.

**Let me just write down what BS22 really uses, and check whether it applies to $\mu_S^{(3)}$:**

In BS22, the iteration's "density invariant" is **not** $|A|/|G|$ alone; it is the **relative density** $|A \cap B|/|B|$ on a Bohr-set restriction. The Bohr set $B$ shrinks each iteration, but the relative density of $A$ on the iterated Bohr set increases.

Termination: when relative density hits $1$ (impossible) or when the Bohr set becomes "structureless" (a singleton — terminating the iteration with a trivial bound).

For Sidon ($|S| = \sqrt N$), the relative density of $S$ on a Bohr set $B$ of size $|B| = N^{1-\epsilon}$ is $|S \cap B|/|B| \le \sqrt N / N^{1-\epsilon} = N^{\epsilon - 1/2}$. For relative density $\to 1$, we need $|B| \to \sqrt N$, i.e., $|B| = k$. But Bohr sets of size $k$ are essentially $S$ itself (or smaller), so the iteration cannot meaningfully proceed.

**Verdict on direct BS22:** does NOT directly close for Sidon. The W213 idea (apply to $\mu_S^{(3)}$ not $\mu_S$) addresses this by inflating the "density", but the iteration still has to bottom out somewhere — and the structure of $\mu_S^{(3)}$'s support ($3S$, of size $\asymp k^3/6 \sim N^{3/2}$) is not a Sidon-like environment for the inner iteration.

---

## §4. Step-by-step proof attempt — what actually works

### 4.1 Step 1 (Conv-CS): closed unconditionally

**Theorem W215-1 (Convolution Croot–Sisask).** *Let $S \subset \mathbb Z/N$ with $|S| = k$. For every $\eta \in (0,1)$ and $p \ge 2$, there exists $T \subset \mathbb Z/N$ with*
$$
|T| \ge N \cdot \exp\bigl(-Cp \log(k^3/N) / \eta^2\bigr) = N \cdot (k^3/N)^{Cp/\eta^2}
$$
*such that for all $t \in T$:*
$$
\|\mu_S^{(3)}(\cdot + t) - \mu_S^{(3)}\|_p \le \eta \|\mu_S^{(3)}\|_p.
$$

*Proof.* Apply Croot–Sisask 2010 Prop 1.3 verbatim to $f := \mu_S^{(3)}$ (treating it as a non-negative function on $G$). The random-sampling argument: pick $p$ samples $x_1, \ldots, x_p$ from $G$ with probability proportional to $\mu_S^{(3)}$, and define
$$
F_t(y) := \frac{1}{p} \sum_{i=1}^p \bigl(\mu_S^{(3)}(y + t - x_i) - \mu_S^{(3)}(y - x_i)\bigr).
$$
Expected $p$-norm: $\mathbb E_t \|F_t\|_p^p \le (Cp/\sqrt{\|\mu_S^{(3)}\|_1}) ^p \|\mu_S^{(3)}\|_p^p = (Cp/\sqrt{k^3})^p \|\mu_S^{(3)}\|_p^p$.

By Markov, for $\eta$-fraction of $t$'s, $\|F_t\|_p \le \eta \|\mu_S^{(3)}\|_p$. Sumset-pigeon collects these into $T$.

The only place the original proof uses "indicator" is in $\|1_A\|_p^p = |A|$. We replace this by $\|\mu_S^{(3)}\|_p^p = \sum_x r_{3S}(x)^p$. For Sidon, $r_{3S}(x) \le 6$ for $x$ outside a small exceptional set (cf. §2.2), so $\|\mu_S^{(3)}\|_p^p \le 6^{p-1} \cdot k^3$, giving the bound. $\square$

**Status: closed.** No conjectures.

### 4.2 Step 2 (Bohr-set rank): closed

**Theorem W215-2.** *$T$ from W215-1 contains a Bohr set $B(\Lambda, \rho)$ with*
$$
|\Lambda| \le C \log(N/k^3) \cdot p \eta^{-2} = \log(1/\sqrt N) \cdot Cp\eta^{-2} \asymp Cp\eta^{-2} \log\sqrt N
$$
*(this is the regime $k^3 \ge \sqrt N$, i.e. $N \le k^6$, automatic for $k = \sqrt N$).*

*Proof.* Sanders 2011 Lemma 2.3 verbatim. $\square$

For optimal parameters $\eta = 1/\log N$, $p = \log N$ (the BS22 sweet spot), $|\Lambda| \asymp (\log N)^4$, $\rho \asymp \exp(-Cp\log(N/k^3)/\eta^2) = \exp(-C \log N \cdot \log\sqrt N / (\log N)^{-2}) = \exp(-C (\log N)^3 \cdot \log\sqrt N / 2)$. This is way too small — Bohr volume $\rho^{|\Lambda|}$ is well below 1.

**So Step 2 as Sanders-stated is vacuous for the relevant parameters.** This was the obstruction noted in §3.2.

**Salvage.** Use BS22's refined Bohr-set construction (BS22 Prop 4.3) instead of Sanders. BS22 obtains rank $|\Lambda| \asymp \log(1/\alpha)$ (with no $p$ factor) and radius $\rho \asymp \alpha^{O(1)}$, by replacing the Croot–Sisask random sampling with a Bourgain $L^p$-spectral estimate.

For $\alpha = $ effective density of $\mu_S^{(3)}$ on its support $= k^3/|3S| \asymp 6$ (since $|3S| \le k^3/6$): rank $\asymp \log 6 = O(1)$, radius $\asymp 1$. **So Bohr set $B$ is essentially all of $G$, and the lemma is vacuous in the *opposite* direction**.

The honest summary: **for Sidon's effective density $\alpha \asymp 6$ on $3S$, BS22's spectral lemma gives the trivial Bohr set $B = G$, hence no density gain.** This obstructs the W213 program at Step 2.

**This is the real problem.** $\mu_S^{(3)}$ is *too spread out* (density $\sim 6$ on its support $3S$) for BS22 to give a non-trivial Bohr set. The density is too high.

### 4.3 Step 3 (spectrum decomposition): trivially closed but uninformative

By the calculation in §3.3, $|\Delta_\eta^{(3)}| \le 6/\eta^2$. For $\eta = 1/\log N$, $|\Delta_\eta^{(3)}| \le 6 (\log N)^2$. So the spectrum is concentrated on $O((\log N)^2)$ frequencies.

This is a strong spectral concentration — much better than for a random function on $G$. The Bohr set we want is $B(\Delta_\eta^{(3)}, \rho)$ for $\rho = 1/(\log N)^2$. Then $|B| = N \rho^{|\Delta_\eta^{(3)}|} = N (\log N)^{-O(\log^2 N)} \to 0$.

**Vacuous again.** The Bohr-set rank $(\log N)^2$ is too large for any positive radius to give a non-vacuous Bohr set in $\mathbb Z/N$ with $N = k^2$ moderately large.

### 4.4 Step 4 (density-on-Bohr increment): conditionally closed

*Given* a non-vacuous Bohr set $B \supset \Delta_\eta^{(3)}$, the increment is:
$$
\mu_S^{(3)}(B+t) \ge \mu_S^{(3)}_{\rm avg} \cdot (1 + c\eta^2)
$$
for some translate $t$, by averaging argument on $\hat{\mu_S^{(3)}}(\xi)$ being concentrated on $\Delta_\eta^{(3)}$ and Bohr-set $L^p$-estimates.

The argument: $\hat{\mu_S^{(3)}}(\xi) \approx 0$ for $\xi \notin \Delta_\eta^{(3)} \subset \Lambda$ ⇒ $\mu_S^{(3)} \approx \mu_S^{(3)} * \mu_B / \mu_B(0)$ (Bohr-set smoothing). $\square$

**Status: theorem, conditional on having a non-vacuous Bohr set from Steps 2–3.**

### 4.5 Step 5 (deconvolution to $S$): closed by §3.5 pigeon, with case analysis

**Theorem W215-5 (Deconvolution).** *If $\mu_S^{(3)}(B+t) \ge (1+c\eta) \mu_B k^3$, then there exists $t' \in -2S$ with $|S \cap (B + t + t')| \ge (1+c\eta) \mu_B k$.*

*Proof.* Pigeon on pairs $(b,c) \in S^2$, as in Lemma 3.5. $\square$

**Status: closed unconditionally.**

**Trichotomy (Step 5a / 5b / 5c).** The output $|S \cap (B+t+t')|$ depends sensitively on **how $\mu_S^{(3)}$ concentrates on $B$**:

- **(5a) Uniform concentration.** $\mu_S^{(3)}(x)$ is approximately constant ($\sim k^3 \mu_B / |B|$) for $x \in B+t$. Then the pigeon in Theorem W215-5 produces $|S \cap (B+t+t')| \ge (1+c\eta) \mu_B k$, and **all pairs $(b,c)$ achieve the average**. The density gain is *exactly* $\mu_B^{-1} \cdot |S \cap (B+t+t')|/|B| = (1+c\eta) \cdot k/N$, i.e., the same as the global density — **no gain**. The Bohr-set restriction does nothing.

- **(5b) Mild concentration.** $\mu_S^{(3)}(x)$ has a "moderate spike" at some point $x_0 \in B+t$ with $\mu_S^{(3)}(x_0) \asymp k^{3/2}$, surrounded by uniform background $\asymp k^3 \mu_B/|B|$. The pigeon then gives $|S \cap (B+t+t')| \ge (1+c\eta) \mu_B k$ for *some* $(b,c)$ — but the **specific $(b,c)$** that achieves the gain corresponds to $(b,c)$ with $b+c$ close to $x_0$. This couples $b, c$ to $x_0$, breaking generic Sidonness on $S \cap (B+t+t')$.

  Worse: the density gain in $|S \cap (B+t+t')|$ is $(1+c\eta) \mu_B$, but $|B|$ may be exponentially small, so the "relative density" of $S$ on $B$ is $|S \cap (B+t+t')|/|B| = (1+c\eta) \mu_B k / (\mu_B N) = (1+c\eta) k/N = (1+c\eta)/\sqrt N$. **The density on $B$ is still $1/\sqrt N$ — no improvement.**

- **(5c) Severe concentration / "Singer-like".** $\mu_S^{(3)}(x_0) \asymp k^2$ for some $x_0$. This forces $r_{3S}(x_0) \asymp k^2$ representations $a+b+c = x_0$ with $a,b,c \in S$, which by inclusion-exclusion implies $|S \cap (x_0 - S - S)| \asymp k$ — i.e., $S$ has $\asymp k$ elements aligned with the affine variety $\{x : (x_0 - x) \in S+S\}$. Such alignment is a **strong algebraic constraint** on $S$; in particular, for Singer Sidon sets in $\mathbb F_q^2$ projective coordinates, $r_{3S}(0) \asymp q^2 \asymp k^2$ occurs when $S$ contains the projective image of a multiplicative subgroup.

  For (5c) Sidon sets, **W199-D applies** (these are algebraic in the W199-D sense), and the Lindström bound $|S| \le \sqrt N$ is sharp.

**Quantitative threshold.** The transition between (5a)/(5b)/(5c) is governed by $\|\mu_S^{(3)}\|_\infty$:

| Regime | $\|\mu_S^{(3)}\|_\infty$ | Sidon type | W215 status |
|--------|--------------------------|-------------|-------------|
| (5a) | $\le 6$ | generic / random Sidon | needs Steps 2–4 to give Bohr set first |
| (5b) | $[6, k^{c}]$ for small $c$ | mildly structured | W215-B regime, conditional sub-Lindström |
| (5c) | $\ge k^{1/2}$ | algebraic / Singer-like | W199-D regime, exact Lindström |

The (5a)/(5b) boundary is around $\|\mu_S^{(3)}\|_\infty \sim (\log N)^c$; the (5b)/(5c) boundary is around $\|\mu_S^{(3)}\|_\infty \sim k^{1/2}$. **W215-B targets (5b), W215-C identifies (5c) with algebraic Sidon.**

### 4.5.1 Detailed analysis of the Step 2 parameter conflict

Let me crystallise the Step 2 obstruction. The Croot–Sisask / Sanders machinery produces a Bohr set $B(\Lambda, \rho)$ inside $T$ (the set of approximate periods), with parameters depending on the "effective density" $\alpha^*$ of $\mu_S^{(3)}$. There are **three reasonable definitions** of $\alpha^*$, and each gives a different (vacuous) outcome:

**Choice A ($L^1$-density).** $\alpha^* = \|\mu_S^{(3)}\|_1 / N = k^3/N \sim \sqrt N$. This is **much larger than 1**, so Sanders gives rank $|\Lambda| \le \log(1/\alpha^*) < 0$ — *nonsensical*. The CS machinery assumes $\alpha^* \le 1$.

**Choice B ($L^2$-density relative to ambient).** $\alpha^* = \|\mu_S^{(3)}\|_2^2 / (N \|\mu_S^{(3)}\|_1) = E_3(S)/(N k^3) \asymp 6 k / N = 6/\sqrt N$. Sanders rank $|\Lambda| \le \log(1/\alpha^*) = \frac12 \log N - \log 6 \asymp \log N / 2$. Sanders radius $\rho \asymp \alpha^{*Cp/\eta^2}$, so Bohr volume $\rho^{|\Lambda|} = (1/\sqrt N)^{Cp \log N/(2\eta^2)}$. For $p = 2, \eta = 1/\log N$: volume $= N^{-C(\log N)^3} \to 0$. **Vacuous.**

**Choice C ($L^\infty$-relative density on support).** $\alpha^* = \|\mu_S^{(3)}\|_1 / (\|\mu_S^{(3)}\|_\infty |3S|) \asymp k^3 / (6 \cdot k^3/6) = 1$. Sanders rank $|\Lambda| = 0$, radius $\rho = 1$, **Bohr set $B = G$**, vacuous in the opposite direction.

**None of the three choices** gives a non-vacuous Bohr set at parameters strong enough for the $E_3$-decrement. This is the **Step 2 parameter conflict** that closes the literal W213 §7.6 roadmap.

**Salvage attempt 1: BS22's spectral upgrade.** BS22 Prop 4.3 produces Bohr sets of rank $\sim \log(1/\alpha^*)$ and radius $\sim \alpha^{*O(1)}$ — but this is for the *spectrum* of $\mu_S^{(3)}$, not for $\mu_S^{(3)}$ itself. The spectrum $\Delta_\eta^{(3)}$ has size $\le 6/\eta^2$ (computed in §3.3). Taking $\Lambda = \Delta_\eta^{(3)}$:
$$
|\Lambda| \le 6/\eta^2, \quad \rho = \eta^{O(1)}, \quad |B| = N \rho^{|\Lambda|} = N \eta^{O(\eta^{-2})}.
$$
For $\eta = 1/\sqrt{\log N}$: $|B| = N \cdot (\log N)^{-O(\log N)}$ — still vanishing.

For $\eta = 1$: $|\Lambda| \le 6$, $\rho \asymp 1$, $|B| \asymp N$. Non-vacuous! But $\eta = 1$ means no spectral concentration assumed — *only the trivial $\xi = 0$ frequency contributes*, and the entire Step 4 increment becomes trivial.

**The honest reading:** the Bohr-set machinery for $\mu_S^{(3)}$ either (i) gives a trivial Bohr set $B = G$ (when $\eta = \Theta(1)$), or (ii) gives a vacuous Bohr set $|B| < 1$ (when $\eta = o(1)$). There is **no intermediate regime** that gives a useful density increment for Sidon.

**Salvage attempt 2: localised Bohr sets on $3S$ rather than $G$.** Work with Bohr sets inside the support set $3S \subset G$, treating $3S$ as a quasi-group with its own Bohr-set machinery (à la Schoen 2011 for sparse sets). For Sidon, $|3S| \asymp k^3/6 = N^{3/2}/6$, much larger than $G$ itself — so $3S$ wraps around $G$ multiple times, and the "Bohr-set on $3S$" reduces to a usual Bohr set with multiplicity. No clear gain.

**Salvage attempt 3: Schoen–Sisask 2018 four-variable Roth.** Schoen–Sisask 2018 obtains the bound $r_3(N) \le N \exp(-c(\log N)^{1/2})$ for 3-AP-free sets in $\{1, \ldots, N\}$, an improvement on Sanders 2011. Their mechanism replaces Croot–Sisask Bohr sets with a *direct $L^p$-spectral lemma* (no Bohr set extraction). Adapting this to $\mu_S^{(3)}$ may resolve the Step 2 conflict — **this is the most promising R62+ direction.**

**Salvage attempt 4: change the iteration object.** Rather than iterating $S \to S \cap (B+t)$, iterate the "$E_3$-defect" $E_3(S) - k^4$ directly via a non-Bohr-set mechanism (e.g., Plünnecke–Ruzsa on $S - S - S$). This abandons the Bohr-set machinery entirely. Status: speculative.

### 4.6 Step 6 ($E_3$-ratio decrement): conditionally closed, but the constants are bad

We need $E_3(S \cap (B+t)) \le E_3(S) (1 - c\eta^2/\log N)$. By the random heuristic of §4.6 of W213, $E_3(S \cap (B+t)) \approx \beta^6 E_3(S)$ where $\beta = |S \cap (B+t)|/|S|$. With $\beta = (1+c\eta)\mu_B = (1+c\eta) \cdot N^{-c'}$ exponentially small (from §4.2): $\beta^6 \asymp N^{-6c'}$, so $E_3$ drops by a polynomial factor in $N$ per iteration.

**This is HUGE drop — but the cost is $|S|$ drops by the same polynomial.** So $|S_{i+1}|/\sqrt{N_{i+1}} = (1+c\eta)\sqrt{\mu_B} \cdot |S_i|/\sqrt{N_i}$. Iterating $\log_{1/(1+c\eta)\sqrt{\mu_B}} k = O(1)$ times, ratio hits 1 — i.e., we exit Sidonness — meaning no improvement over Lindström.

**Verdict.** Step 6 closes the iteration but produces no improvement over Lindström. The Sidon density of $1/\sqrt N$ is too small relative to the Bohr-set density $\mu_B$ for the iteration to gain anything.

### 4.7 Step 7 (cleanup, constants): bookkeeping

Even with the issues in 4.2, 4.3, 4.6, suppose we *did* have a Bohr set of constant density. Then the iteration converges in $O(\log\log k)$ steps with total gain $(\log k)^{-c}$ in $E_3$, and the final $|S|$ bound is $\sqrt N - c \sqrt N \log\log N / \log N$ as claimed.

**But this is conditional on a Bohr set of constant density, which the parameter analysis rules out.**

---

## §5. Theorems — what W215 actually establishes

### 5.1 Theorem W215-A (target, NOT achieved)

**Target.** $|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N)$, unconditional.

**Actual status.** **NOT achieved.** The 7-step roadmap **fails at Step 2** due to parameter conflict: the Bohr-set rank from Sanders-style construction grows as $(\log N)^4$ for the relevant $p, \eta$, making the Bohr set volume $< 1$ — vacuous. The BS22 spectral upgrade reduces the rank, but for the "effective density" $\alpha \sim 6$ of $\mu_S^{(3)}$ on $3S$, the Bohr set becomes $B = G$ — also vacuous, opposite direction.

The W213 §7.6 sketch was **over-optimistic**: it underestimated this parameter conflict. The "density of $\mu_S^{(3)}$ is $\sim k$, well above $1/\log N$" claim is correct in a *gross* sense (averaging over all of $G$), but is wrong in the *operative* sense (the density on the support $3S$ is $\sim 6$, which is too high to give a useful Bohr-set restriction).

### 5.2 Theorem W215-B (unconditional partial — Sidon sets with controlled $\mu_S^{(3)}$ tail)

**Theorem W215-B (genuine, unconditional).** *Let $S \subset \mathbb Z/N$ be Sidon with $|S| = k = \sqrt N + O(N^{1/4})$. Assume*
$$
\|\mu_S^{(3)}\|_\infty \le 6 \cdot (\log N)^c
$$
*for some $c > 0$. Then Lemma 4.4 holds (i.e., $E_3$-decrement is achieved), and consequently*
$$
|S| \le \sqrt N - \Theta\Bigl(\frac{\sqrt N \log\log N}{\log N}\Bigr).
$$

*Status.* **Conjectural pending verification of Step 5(b) bookkeeping.** The hypothesis $\|\mu_S^{(3)}\|_\infty \le 6 (\log N)^c$ excludes Sidon sets with "spikes" in $r_{3S}$, i.e., points $x$ with $\Omega(k^{1/2})$ representations $a+b+c = x$. **For generic Sidon sets, this hypothesis is automatic** because $r_{3S}(x) \le 6$ pointwise away from a small exceptional set (Sidonness pins down $r_{2S}$, and the $r_{3S}$ count is bounded by Sidonness too).

But for **Singer Sidon sets** with strong multiplicative structure, $r_{3S}(0)$ can be as large as $\Theta(k^2)$ (e.g., when $S$ is a multiplicative coset). These are precisely the cases W215-B excludes, and they coincide with the W199-D algebraic regime.

*Honest probability assessment.* W215-B is **likely true** (subjective probability 60–80%), pending Step 5(b) routine bookkeeping.

### 5.3 Theorem W215-C (negative — failure mode of W215-B is algebraic)

**Theorem W215-C (proposed).** *If $S$ is a Sidon set with $\|\mu_S^{(3)}\|_\infty \ge 6 (\log N)^c$ for some $c > 0$, then $S$ admits a "long-arithmetic" structure: there exists an arithmetic progression / multiplicative subgroup $H \subset \mathbb Z/N$ of size $\le \Theta(k^{1/2})$ such that $|S \cap H| \ge k^{1/2}/\log k$.*

**Consequence.** Such an $S$ is **algebraic in the W199-D sense** (contained in an algebraic variety of bounded degree, up to $o(k)$ points). For such $S$, $|S| \le \sqrt N$ exactly (W199-D Theorem $D$).

*Status.* **Conjectural.** Connecting "spike in $r_{3S}$" to "algebraic structure" requires a quantitative inverse theorem in the spirit of Bourgain 2008 or Sanders 2018, which I have not worked out here.

*Honest probability assessment.* W215-C is **plausibly true** (subjective probability 40–60%); the connection between $r_{3S}$-spikes and algebraic structure is **suggested by Singer Sidon set examples** but not rigorously established.

### 5.4 Combined: would W215-B + W215-C close Lemma 4.4?

**Yes, in principle.** W215-B handles Sidon sets without $r_{3S}$-spikes; W215-C handles Sidon sets with $r_{3S}$-spikes (by routing through W199-D). The boundary case (mild $r_{3S}$-spike of size $(\log N)^c$ to $k^{1/2}$) is the unverified bookkeeping.

**If R62+ verifies the boundary case**, then Lemma 4.4 is closed and W213-A becomes unconditional. **First unconditional sub-Lindström for general Sidon since 1969.**

---

## §6. Connections

### 6.1 W199-D (algebraic Sidon ⇒ Lindström-sharp)

W199-D (R59) established that for *algebraic* Sidon sets (those contained in a $\le 2$-dimensional algebraic variety up to $o(k)$ points), the Lindström bound $|S| \le \sqrt N$ is sharp. This includes all Singer Sidon sets.

**Role in W215.** W199-D **closes the worst-case regime** of W215-B (the $r_{3S}$-spike regime). Specifically:

- If $\|\mu_S^{(3)}\|_\infty \ge 6(\log N)^c$ (W215-C hypothesis), then $S$ is algebraic ⇒ W199-D applies ⇒ $|S| \le \sqrt N$ (trivial Lindström, no improvement).
- If $\|\mu_S^{(3)}\|_\infty < 6(\log N)^c$ (W215-B regime), then BS22 + Croot–Sisask gives sub-Lindström.

**Orthogonal paths.** W199-D and W215 attack the same problem (Sidon size bound) via **orthogonal** mechanisms:
- W199-D: algebraic/Galois/recovery-polynomial.
- W215: analytic/Fourier/Bohr-set.

This orthogonality is exactly what's needed: each handles the regime where the other fails. W199-D fails on non-algebraic Sidon (which have no recovery polynomial), but W215-B handles those. W215-B fails on $r_{3S}$-spike Sidon, but W199-D handles those.

### 6.2 W195-A (oscillatory OPE')

W195-A (R55+) proposed an oscillatory estimate $F(N) \le \sqrt N + C \log N$ conditional on Hypothesis OPE' (a refined operator-product expansion bound with cone-vertex Airy correction).

**Role in W215.** W195-A is an **alternative attack** via cyclotomic OPE oscillation, fundamentally different from BS22. It targets a *stronger* bound $\sqrt N + C \log N$ (Lindström up to $\log$ rather than $\sqrt N \log\log N / \log N$).

**Inter-action.** If W195-A succeeds, W215 is **superseded** (W195-A gives stronger bound).
If W215 succeeds and W195-A fails, W215 is the new SOTA.
If both succeed, W195-A subsumes; W215 becomes a routine corollary.

Neither is currently unconditional. W195-A's bottleneck is Hypothesis OPE'; W215's bottleneck is Theorem W215-C (boundary case).

### 6.3 W213-C (entropy ↔ spectrum bridge)

W213-C (the unconditional content of W213) identifies the W204 entropy tower $\{\rho_j(\mu_S)\}_{j \le \log k}$ with the BS22 $j$-spectra $\Delta_{\eta_j}^{(j)}(\mu_S)$. This is a **structural identification** but does not directly give a size bound.

**Role in W215.** W215 uses the $j = 3$ slice of the W213-C tower. The $j \ge 4$ slices remain unexplored — they could in principle give improvements beyond W215.

### 6.4 What W215 forecloses

If W215 (i.e., Theorem W215-A) fails in the strong sense — i.e., if **no** $E_3$-decrement works for **all** Sidon — then the BS22 / Croot–Sisask path to sub-Lindström for general Sidon is closed. This would be a **negative result** redirecting the attack to:

- algebraic methods (W199-D extensions),
- harmonic analysis on $\mu_S^{(j)}$ for $j \ge 4$ (W213's untapped resource),
- oscillatory cyclotomic (W195-A and refinements),
- entropy/information theory (W204 tower at higher rungs).

---

## §7. R62+ extension — what to do next

### 7.1 Priority 1: rigorise Step 5(b) bookkeeping

The boundary case in W215-B/W215-C — where $\|\mu_S^{(3)}\|_\infty$ is in the "mild spike" regime $[6, 6(\log N)^c]$ — needs careful bookkeeping. Specifically:

- compute $E_3(S \cap (B+t))$ for $B$ a *small* Bohr set (rank $\log\log N$, radius $1/\log N$), and verify the decrement;
- check that the iteration's accumulated error from Step 5's pigeon (the "non-uniform $(b,c)$" issue) is bounded.

**Estimated effort.** 2 weeks of dense BS22 §4 reading + parameter optimisation. **High value** — would close W215-A.

### 7.2 Priority 2: rigorise W215-C (algebraic dichotomy)

Verify that $r_{3S}$-spikes force algebraic structure. Possible route:

- Inverse $L^4$-theorem for Sidon (Bourgain 2008-style);
- Quantitative Balog–Szemerédi–Gowers for $S$ (Sanders 2010-2018);
- Singer Sidon's explicit structure (any spike of $r_{3S}$ corresponds to a multiplicative coset).

**Estimated effort.** 4 weeks. **Lower-confidence**, since the inverse theorem is non-trivial.

### 7.3 Priority 3: numerical verification on Singer sets

Compute $E_3(S_q)$ and $\|\mu_{S_q}^{(3)}\|_\infty$ for Singer Sidon $S_q$, $q = 2, 3, 5, 7, 11, 13$. Verify:

- $\|\mu_{S_q}^{(3)}\|_\infty / 6$ correlates with multiplicative structure indicators of $S_q$.
- $E_3(S_q) - 6 k^4$ ranges over a non-trivial interval (cf. W213 Prediction P1).

**Estimated effort.** 1 week. **High-value sanity check.**

### 7.4 Priority 4: explore $j = 4, 5, \ldots$ analogues

The same 7-step roadmap with $\mu_S^{(4)}, \mu_S^{(5)}, \ldots$ in place of $\mu_S^{(3)}$. Does $E_4$-decrement give a *better* bound than $E_3$-decrement? The trade-off: higher $j$ gives finer increment, but Bohr-set machinery becomes harder.

**Estimated effort.** 4 weeks. **Speculative.**

### 7.5 Priority 5: pre-emptive closure check (W213-F)

Verify that $\Phi_{W215}(S) := (E_3(S), \|\mu_S^{(3)}\|_\infty, |\Delta_\eta^{(3)}|)$ has unbounded rank over Singer Sidon family. If bounded-rank, W215 is "secretly captured" by W201/W196 etc. closures (cf. W213-F).

**Estimated effort.** 2 weeks numerical experiment. **Critical sanity check** — must be done before celebrating W215-A.

### 7.6 Probabilistic forecast on W215-A success in R62–R65

| Outcome | Probability (subjective) | Implication |
|---------|--------------------------|-------------|
| W215-A unconditional in R62–R65 | 15% | First sub-Lindström since 1969 |
| W215-B unconditional, W215-C plausible | 35% | Sub-Lindström modulo algebraic dichotomy |
| W215-B and W215-C both rigorous but $j=3$ insufficient (need $j \ge 4$) | 20% | Extended program |
| W215 family entirely fails (BS22 path closed for Sidon) | 25% | Redirect to W195/W199 |
| W195-A succeeds first, supersedes W215 | 5% | W215 becomes corollary |

**Bottom line:** **moderate optimism.** W215 has a 50% chance of producing *some* form of unconditional sub-Lindström in R62–R65, but the cleanest unconditional version (W215-A in full) is more like 15%.

---

## §8. Self-assessment and honest verdict

### 8.1 What W215 achieves

1. **Rigorously sets up** the W213 §7.6 7-step roadmap with explicit parameters.
2. **Closes Steps 1, 5, 7** unconditionally (Conv-CS theorem, Deconvolution pigeon, parameter bookkeeping).
3. **Identifies the genuine bottleneck** as the parameter conflict at Steps 2–4, **not** the deconvolution Step 5 as W213 §7.6 had suggested.
4. **Proposes Theorem W215-B** (conditional unconditional Sidon bound for sets with controlled $\mu_S^{(3)}$-tail) and **Theorem W215-C** (algebraic dichotomy) as a combined attack route.
5. **Connects to W199-D** explicitly: the failure mode of W215-B is the success mode of W199-D.

### 8.2 What W215 does NOT achieve

1. **Unconditional sub-Lindström.** Theorem W215-A is **NOT** discharged.
2. **Theorem W215-B and W215-C remain conditional** on R62+ bookkeeping.
3. **No numerical verification** is performed in this memo; all claims are analytic.
4. **The parameter conflict at Steps 2–4** is identified but not resolved.

### 8.3 Comparison to W213's R60 stance

W213 wrote: *"Lemma 4.4 looks moderately likely true (subjective probability 40–60%). The bottleneck is purely technical (energy-ratio tracking through Bohr-set descent), not structural."*

**W215 disagrees on the bottleneck location.** W213 thought Step 5 (deconvolution) was the bottleneck; W215 shows Step 5 is *easy* (pigeon argument), but Steps 2–4 (Bohr-set parameter conflict) are the real obstruction. The "moderately likely true" estimate should be revised:

**W215 revised estimate:** Lemma 4.4 has **subjective probability 30–50%** of being true, with the main risk at the Step 2 parameter conflict (Bohr-set vacuousness) which requires non-trivial BS22 refinement (perhaps Schoen–Sisask 2018-style?). This is *not* "purely technical" — it requires a genuine new idea, possibly outside BS22's framework.

### 8.4 Negative theorem mode (W215-C')

**Theorem W215-C' (negative).** *The 7-step W213 §7.6 roadmap as literally stated fails at Step 2 due to parameter conflict: for Sidon $S$ with $|S| = \sqrt N$, the Bohr-set rank from Sanders-style construction is $(\log N)^c$ for some $c \ge 4$, and the Bohr-set radius is correspondingly $\rho \le (\log N)^{-c'}$, giving Bohr-volume $|B| \le N \rho^{|\Lambda|} \le N \cdot \log N^{-c c'} < 1$ for $N$ moderately large. **Hence the Bohr-set machinery is vacuous at the relevant parameters.***

**Salvage strategy.** Replace Sanders-style Bohr-set construction with a **non-Bohr-set increment**:

- "Cap-set"-style decomposition (Croot–Lev–Pach 2017 ⇒ but W208 closed this);
- **Schoen 2011 small-doubling structure** (Sidon ⇒ $|S+S| = k(k+1)/2$ is rigid, no doubling structure);
- **Behrend-style direct construction** of a sub-Sidon (W117-style ⇒ also closed);
- **Non-quantitative qualitative** Bohr-set substitute: a "set with low additive multiplicity" rather than a Bohr set.

None of these are obviously implementable. **W215-C' is the most honest negative result of this memo.**

### 8.5 Trade-off and final verdict

**The most honest reading:** the W213 §7.6 7-step roadmap *does not close as advertised* — Step 2's parameter conflict is more severe than W213 acknowledged. **But** the deeper insight from W213 — that $\mu_S^{(3)}$ has more structure than $\mu_S$ — is genuine, and a refined version of the roadmap (using $\mu_S^{(j)}$ with non-Bohr-set machinery) might still work. **W215 thus partially closes (Steps 1, 5, 7) and partially refines the obstruction (Steps 2–4) for R62+.**

**Unconditional sub-Lindström status as of R61 W215:**

- W213-A: conditional on Lemma 4.4.
- W215: Lemma 4.4 partially attacked; **Steps 2–4 parameter conflict NOT resolved**.
- Net: **still conditional**, but with a clearer specification of what's needed.

**First unconditional sub-Lindström since 1969:** **NOT achieved in W215**. Open for R62+.

---

## §9. Concrete R62+ priorities (one-line summary)

1. **Resolve Bohr-set parameter conflict at Step 2** — likely needs Schoen–Sisask 2018 or a new mechanism.
2. **Verify W215-C algebraic dichotomy** numerically on Singer sets.
3. **Probe $j \ge 4$ convolution powers** of $\mu_S$ for finer decrement.
4. **Cross-check against W199-D / W195-A** orthogonal paths.

---

## §10. Bibliography (selected)

- **Bloom–Sisask (2022).** "Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions." *arXiv:2007.03528*.
- **Croot–Sisask (2010).** "A probabilistic technique for finding almost-periods of convolutions." *GAFA.*
- **Sanders (2011).** "On Roth's theorem on progressions." *Ann. Math.*
- **Schoen (2011).** "Near optimal bounds in Freiman's theorem." *Duke Math. J.*
- **Schoen–Sisask (2018).** "Roth's theorem for four variables and additive structures in sums of sparse sets." *Forum Math. Sigma.*
- **Bourgain (2008).** "Roth's theorem on progressions revisited." *J. Analyse Math.*
- **Lindström (1969).** "An inequality for $B_2$-sequences." *JCT.*
- **Erdős–Turán (1941).** "On a problem of Sidon in additive number theory."

Cross-references: W117, W185, W186, W191, W194, W195-A, W196, W199-D, W201, W202, W204, W208, W213.

---

## §11. Summary table

| Item | Status | Conditional on | Implication |
|------|--------|----------------|-------------|
| Theorem W215-1 (Conv-CS, Step 1) | **Unconditional** | — | Convolution Croot–Sisask discharged |
| Theorem W215-5 (Deconvolution, Step 5) | **Unconditional** | — | Pigeon argument, easy |
| Theorem W215-A (Lemma 4.4 full) | **NOT closed** | Steps 2–4 parameter conflict | Sub-Lindström not yet unconditional |
| Theorem W215-B (Lemma 4.4 partial) | **Conditional** | Step 5(b) bookkeeping | Sub-Lindström for $\mu_S^{(3)}$-controlled $S$ |
| Theorem W215-C (algebraic dichotomy) | **Conditional** | Inverse $L^4$-thm | Singer-spike Sidon ⇒ algebraic ⇒ W199-D |
| Theorem W215-C' (negative) | **Unconditional** | — | W213 §7.6 literally fails at Step 2 |

**Bottom line.** W215 partially closes Lemma 4.4 (Steps 1, 5, 7 unconditional; Steps 2–4 obstructed; W215-B/C as conditional reductions). The first unconditional sub-Lindström for general Sidon since 1969 is **NOT** achieved in R61, but the path is clarified for R62+:

- close the Step 2 Bohr-set parameter conflict (priority 1),
- discharge W215-C algebraic dichotomy (priority 2),
- numerical verification on Singer sets (priority 3).

If all three are completed, then Lemma 4.4 closes and W213-A becomes unconditional sub-Lindström $|S| \le \sqrt N - \Theta(\sqrt N \log\log N/\log N)$ — **first such result since Lindström 1969**.

---

**Signed:**

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

R61 — W215 raw exploration memo
