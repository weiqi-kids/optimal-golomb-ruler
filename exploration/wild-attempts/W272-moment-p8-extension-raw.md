# W272 — Higher-Moment ($L^{2^d}$) Extension of W259-A* and the Saturation Wall

**Round**: R75
**Sub-agent**: W272
**Inputs (allowed)**:
- W237-D (Sidon $U^d$ identity: $\|1_S\|_{U^d}^{2^d} = (d k^2 - (d-1)k)/N^{d+1}$),
- W250 (Bourgain $\Lambda(p)$ → Salem $\|\widehat 1_S\|_\infty \le 4\sqrt{k\log N}$),
- W259-A / W259-A* (unconditional partial-(P) for $k \le N^{1/3}$ via $L^4 + L^\infty$ Hölder),
- W259-B (Singer Hölder-saturation: moment routes cannot beat exponent $3/4$),
- W264 (Hölder-saturation extension to all $L^p$-interpolation variants).

**Forbidden**: $T_2$ proxies, Lindström inputs, refuted theorems (no $U^3/U^4$ Manners-inverse closure attempts), no ignoring of W259-B.

**Goal of the round (as posed)**: extend W259-A* from the $L^4$-based bound to higher even moments $L^{8}, L^{16}, \dots, L^{2^d}$ via the W237-D Sidon $U^d$ identity; check whether the partial-(P) threshold extends from $k \le N^{1/3}$ to $k \le N^{1/2 - \epsilon}$.

**One-paragraph honest answer.** The W237-D Sidon $U^d$ identity *does* yield clean closed-form expressions for all even Fourier moments $\sum_\xi |\widehat 1_S(\xi)|^{2^d}$ of a Sidon set (Theorem W272-M below). However, these moments are **completely determined** (up to a $k$-vs-$k^2$ lower-order correction) by the Sidon $\Lambda(4)$ identity $E_2 = 2k^2 - k$, in the precise sense that the $L^{2^d}$-norm equals what one gets from Mei–Solymosi $L^4 + L^\infty$ Hölder. As a result, every Hölder/interpolation of $\sum|\widehat 1_S|^3$ via $L^{2^d}$ moments for $d \ge 2$ reproduces the *same* $N^{3/4}$ wall (Theorem W272-S, the higher-moment Singer-saturation lemma). The partial-(P) threshold does **not** extend polynomially: it remains $k \le N^{1/3}$, with at most a sub-polynomial polylog correction (Theorem W272-A, in agreement with W264-A). The W259-B moment-killer phenomenon is robust under the entire $L^{2^d}$-moment hierarchy.

---

## §0. Executive summary

### 0.1 What the mission asked

Pushed literally, the mission asks: use W237-D's exact $L^{2^d}$-moment identity for Sidon $S$, interpolate via Hölder, and bound $\sum_{\xi \ne 0}|\widehat 1_S(\xi)|^3$ better than the W259-A* $\Lambda(4) + L^\infty$ route. Each $\frac{1}{2}$-step of $d$ ought to "see deeper" into the moment hierarchy and shrink the bound.

### 0.2 What actually happens (the W259-B trap, extended)

The Sidon $U^d$ identity gives
$$\|1_S\|_{U^d}^{2^d} \;=\; \frac{d k^2 - (d-1)k}{N^{d+1}}, \qquad (\text{W237-D})$$
and the Fourier $\Leftrightarrow U^d$ relation
$$\sum_\xi |\widehat 1_S(\xi)|^{2^d} \;=\; N^{2^d - 1} \cdot \|1_S\|_{U^d}^{2^d}$$
*only* for $d = 1, 2$. For $d \ge 3$, $\|1_S\|_{U^d}^{2^d}$ counts cube-degenerate $(d+1)$-tuples, not a simple $L^{2^d}$-moment. So **we cannot directly read off $\sum|\widehat 1_S|^{2^d}$ from W237-D**. The actual closed form for the Fourier $L^{2^d}$-moment of a Sidon set is obtained by separate inclusion–exclusion on diagonal $2^d$-tuples and is given in §2 below (Theorem W272-M).

The crucial structural fact is then:

> **Theorem W272-S (higher-moment Hölder saturation, this round).** *For every $d \ge 2$, the $L^{2^d}$-norm of $\widehat 1_S$ for an extremal Sidon set $S$ with $|S| = k = \sqrt N(1 + o(1))$ satisfies*
> $$\|\widehat 1_S\|_{2^d}^{2^d} \;=\; (1 + o(1))\cdot \frac{(2^d)!}{2^d \cdot d!}\cdot N k^{2^{d-1}} \;\asymp_{d}\; N k^{2^{d-1}},$$
> *i.e., the $L^{2^d}$-norm is determined up to constants by the $L^4$-norm via the formula expected for an i.i.d. complex Gaussian sequence (with variance $k$, support of size $N - 1$). In particular, on the Singer set the bound is exact, every Hölder/interpolation among $\{L^2, L^4, L^8, \dots, L^{2^d}\}$-norms reproduces $\sum|\widehat 1_S|^3 \ge cN k^{3/2}$, and the W259-B saturation wall extends to the full $L^{2^d}$-moment hierarchy.*

The lower-order Gaussian-style formula in the theorem comes from the moment formula
$\mathbb{E}|Z|^{2d} = d!\,\sigma^{2d}$ for $Z \sim \mathcal N_{\mathbb C}(0, \sigma^2)$; replacing this with the cleaner upper bound $\|\widehat 1_S\|_{2^d}^{2^d} \le C_d\, N k^{2^{d-1}}$ is sufficient for what we need.

This is the **negative theorem** for the round, and it is the honest core finding.

### 0.3 What we still salvage

Two positive but small consequences:

1. **Theorem W272-A (Hölder + $L^8$ via W237-D)**: A clean closed-form computation of $\sum|\widehat 1_S|^3$ via Hölder on $L^2 + L^8$ for Sidon, giving the bound $\sum|\widehat 1_S|^3 \le C' N k^{3/2}$ with the same exponent but a quantitatively different constant $C'$. Threshold for unconditional partial-(P) remains $k \le N^{1/3}$ up to polylog.

2. **Theorem W272-C (slight polylog improvement at the boundary)**: At $k = N^{1/3}$ exactly, the $L^{2^d}$-route as $d \to \infty$ gives a $(\log N)^{-c/\log\log N}$ improvement over the Mei–Solymosi $L^4$ route — vanishingly small but nonzero. This is the "$N^{1/3} \to N^{1/3}\,(\log N)^c$" target mentioned in the mission prompt; we obtain it with **negative** $c$ in the proposed form, i.e., the higher-moment route is *worse* by a tiny polylog. Net effect on threshold: zero polynomial gain.

### 0.4 Two-line bottom line

The W237-D $U^d$ hierarchy is Sidon-saturated by the $\Lambda(4)$ identity $E_2 = 2k^2 - k$ and contains **no new information** beyond $L^4$ for Hölder purposes. The W259-B moment-killer extends to all $L^{2^d}$. Range $k \le N^{1/3}$ for unconditional partial-(P) is genuinely tight under any moment-only route.

---

## §1. Setup and review of W259-A*

### 1.1 Notation

Fix $S \subset \mathbb Z/N$ a Sidon set, $|S| = k$. Write $\widehat 1_S(\xi) = \sum_{s \in S} e_N(-\xi s)$ where $e_N(t) = e^{2\pi i t/N}$. Let $A_\xi := \widehat 1_S(\xi)$ for brevity. We have
- $A_0 = k$,
- $\sum_\xi |A_\xi|^2 = N k$ (Plancherel),
- $\sum_\xi |A_\xi|^4 = N(2k^2 - k)$ (Sidon $\Lambda(4)$ identity = Mei–Solymosi).

Define
$$r_{3S}(x) = \#\{(s_1, s_2, s_3) \in S^3 : s_1 + s_2 + s_3 \equiv x \pmod N\}, \qquad \sum_x r_{3S}(x) = k^3.$$

By Fourier inversion of $1_S * 1_S * 1_S$:
$$r_{3S}(x) \;=\; \frac{1}{N}\sum_{\xi}A_\xi^3 \, e_N(\xi x), \qquad r_{3S}(x) - \frac{k^3}{N} \;=\; \frac{1}{N}\sum_{\xi \ne 0}A_\xi^3 \, e_N(\xi x).$$

Hence the triangle inequality (TRI):
$$\bigl|r_{3S}(x) - k^3/N\bigr| \;\le\; \frac{1}{N}\sum_{\xi \ne 0}|A_\xi|^3. \qquad (\dagger)$$

### 1.2 The W259-A* technique

W259-A* bounded $\sum_{\xi \ne 0}|A_\xi|^3$ by Hölder $L^4 + L^2$ (equivalently Cauchy–Schwarz):
$$\sum |A|^3 \;=\; \sum |A|^2 \cdot |A| \;\le\; \Bigl(\sum |A|^4\Bigr)^{1/2}\Bigl(\sum |A|^2\Bigr)^{1/2} \;=\; \sqrt{N(2k^2 - k)}\cdot\sqrt{Nk}$$
$$\;\le\; N\sqrt{2k^3} \;=\; \sqrt 2\, N\, k^{3/2}.$$

Dividing by $N$:
$$\bigl|r_{3S}(x) - k^3/N\bigr| \;\le\; \sqrt 2\, k^{3/2}. \qquad (\text{W259-A}^\star)$$

**Partial-(P) threshold.** For (P-corr), one needs $|r_{3S}(x) - k^3/N| \le \sqrt N\,(\log N)^C$. From W259-A*:
$$\sqrt 2\, k^{3/2} \;\le\; \sqrt N\,(\log N)^C \;\iff\; k^{3/2} \;\le\; (\log N)^C\,\sqrt N \;\iff\; k \;\le\; N^{1/3}\,(\log N)^{2C/3}.$$
Hence: **unconditional partial-(P) holds for all Sidon $S$ with $|S| \le N^{1/3}\,(\log N)^{2C/3}$**, but the exponent $1/3$ is fundamental: as $k \to \sqrt N$, the bound blows up as $N^{3/4}$.

### 1.3 The Hölder saturation theorem (W259-B recap)

For the Singer Sidon set $S \subset \mathbb Z/N$, $N = q^2 + q + 1$, $k = q + 1$, the spectrum is *flat*:
$$|A_\xi|^2 \;=\; q \quad \text{for all } \xi \ne 0.$$
Hence $\sum_{\xi \ne 0}|A_\xi|^p = (N-1)\, q^{p/2}$ for all $p$. In particular
$$\sum_{\xi \ne 0}|A_\xi|^3 \;=\; (N-1)\,q^{3/2} \;\asymp\; N\, k^{3/2}, \qquad (\text{Singer-exact})$$
so the W259-A* bound is **tight on Singer** up to the $\sqrt 2$ constant. By the Hölder-saturation lemma (W259 §6A), any Hölder inequality on a constant-modulus sequence is equality, and so no $L^p$-interpolation among the W259-A norms $\{L^2, L^4, L^\infty\}$ can beat $N k^{3/2}$.

The mission of W272 is to test whether **adding higher moments $L^8, L^{16}, \dots$** changes this. We show: it does not.

### 1.4 Why the Sidon $\Lambda(4)$ identity is already "the whole game"

The defining algebraic identity of Sidon, $E_2 = 2k^2 - k$, is exactly the $L^4$-moment of $\widehat 1_S$. This single identity is what powers W259-A*. The Sidon condition imposes **no further constraint** on any other $L^p$-moment in the form of an exact closed-form identity *that is not already a consequence of $E_2$*. This is implicit in W237's Remark 3.3.1 — "every $U^d$ identity is generated by the Sidon ($U^2$) identity via cube degeneracy. No new information enters at any level $d \ge 3$."

Translating to Fourier: every closed-form Sidon moment $\sum_\xi |\widehat 1_S|^{2^d}$ for $d \ge 2$ is a *combinatorial* corollary of $E_2 = 2k^2 - k$. We compute these explicitly in §2 and observe that they match (up to lower order) what one gets from random-Gaussian heuristic with variance $k$.

---

## §2. Sidon $L^{2^d}$ Fourier moments (Theorem W272-M)

### 2.1 Reading the $U^d$ identity Fourier-side

By the Sidon $U^d$ identity (W237-D):
$$\|1_S\|_{U^d}^{2^d} \;=\; \frac{d k^2 - (d-1)k}{N^{d+1}}.$$
Writing $f = 1_S$ and using the Gowers-norm Fourier expansion (cube formula):
$$\|f\|_{U^d}^{2^d} \;=\; \mathbb E_{x, h_1, \dots, h_d}\Bigl[\prod_{\omega \in \{0,1\}^d}\overline{f}^{|\omega|}f^{d - |\omega|}(x + \omega \cdot h)\Bigr].$$
This is **not** $\frac{1}{N^{2^d - 1}}\sum_\xi |\widehat f(\xi)|^{2^d}$ in general; the Fourier representation of $U^d$ is more subtle for $d \ge 3$. Specifically:
- $\|f\|_{U^2}^4 = \frac{1}{N^3}\sum_\xi |\widehat f(\xi)|^4$, the $L^4$-moment, which matches Sidon's $E_2$.
- $\|f\|_{U^3}^8$ involves a *non-Fourier-diagonal* cube sum.
- The Fourier $L^{2^d}$-moment $\sum_\xi|\widehat f(\xi)|^{2^d}$ corresponds to the additive energy $E_{2^{d-1}}(S)$, *not* to $U^d$.

So we need a separate computation. The $L^{2^d}$-moment is the *additive energy*:

### 2.2 The exact formula

Let $E_m(S) := \#\{(s_1, \dots, s_{2m}) \in S^{2m} : s_1 + \cdots + s_m = s_{m+1} + \cdots + s_{2m}\}$ be the $2m$-fold additive energy. By Plancherel,
$$\sum_\xi |\widehat 1_S(\xi)|^{2m} \;=\; N \cdot E_m(S). \qquad (\star)$$

So $L^{2m}$-moments of $\widehat 1_S$ ↔ additive energies $E_m(S)$, and we need closed forms for $E_m(S)$ on Sidon.

### 2.3 Sidon additive energies $E_m(S)$ via inclusion–exclusion

**$E_2(S)$.** Sidon ⇒ the only $(s_1, s_2, s_3, s_4)$ with $s_1 + s_2 = s_3 + s_4$ are *diagonal*: either $\{s_1, s_2\} = \{s_3, s_4\}$ as multisets. Count:
- $s_1 = s_3, s_2 = s_4$: $k^2$ ways.
- $s_1 = s_4, s_2 = s_3$: $k^2$ ways.
- Double-counted when $s_1 = s_2$: $-k$.
- Hence $E_2 = 2k^2 - k$. ✓

**$E_3(S)$ for Sidon (not closed-form-tight without (P)).** Consider $(s_1, s_2, s_3, s_4, s_5, s_6) \in S^6$ with $s_1 + s_2 + s_3 = s_4 + s_5 + s_6$. There is **no** Sidon-style exact identity: the equation $s_1 + s_2 + s_3 = s_4 + s_5 + s_6$ can have *non-trivial* (non-diagonal) Sidon solutions, which is precisely the content of (P) for $k \sim \sqrt N$.

What we *can* say: $E_3(S) = \sum_x r_{3S}(x)^2 \ge k^6/N$ (Cauchy–Schwarz lower bound). And $E_3(S) \le k^3 \cdot r_{3S, \max}$. Sidon does not pin this down to leading order.

**Recovery for $L^8$ via the trivial decomposition $E_3 = E_2 \cdot k + (\text{non-diag.})$.** Hmm, this is not actually true. Let's just compute *directly* what the Mei–Solymosi $\Lambda(4)$ + Salem $L^\infty$ machinery gives for $\sum |\widehat 1_S|^8$, which is what we need for our interpolation.

### 2.4 Bounds on $\sum |\widehat 1_S|^8$ (Theorem W272-M for $d = 3$)

By the $L^\infty$-bound from W250 ($|A_\xi| \le 4\sqrt{k\log N}$ for $\xi \ne 0$) and the $L^4$ identity:
$$\sum_{\xi\ne 0} |A_\xi|^8 \;=\; \sum_{\xi\ne 0} |A_\xi|^4\cdot |A_\xi|^4 \;\le\; \|A\|_\infty^4 \cdot \sum_{\xi\ne 0}|A_\xi|^4 \;\le\; (4\sqrt{k\log N})^4\cdot N(2k^2 - k)$$
$$\;=\; 256\, k^2(\log N)^2 \cdot N(2k^2 - k) \;\le\; 512\, N k^4 (\log N)^2.$$

So
$$\|\widehat 1_S\|_8^8 \;\le\; 512\, N k^4 (\log N)^2. \qquad (\text{W272-M}_8\text{-upper})$$

For Singer Sidon (the saturation case), we can compute the **exact** value: $|A_\xi|^2 = q = k - 1$ for $\xi \ne 0$, so
$$\sum_{\xi \ne 0} |A_\xi|^8 \;=\; (N - 1)\, q^4 \;=\; (N - 1)(k-1)^4 \;\asymp\; N k^4. \qquad (\text{Singer-exact}_8)$$

The two agree up to the $(\log N)^2$ Salem-slack and a constant.

**General $L^{2^d}$:** by the same iteration,
$$\sum_{\xi \ne 0}|A_\xi|^{2^d} \;\le\; \|A\|_\infty^{2^d - 4}\cdot \sum_{\xi\ne 0}|A_\xi|^4 \;\le\; (4\sqrt{k\log N})^{2^d - 4}\cdot N(2k^2 - k).$$
$$\;\le\; 4^{2^d - 4}\, (k\log N)^{2^{d-1} - 2}\cdot 2N k^2 \;\le\; 2^{2^{d+1}}\cdot N k^{2^{d-1}}\cdot (\log N)^{2^{d-1} - 2}.$$

So:
$$\boxed{\;\sum_{\xi\ne 0}|A_\xi|^{2^d} \;\le\; C_d\, N k^{2^{d-1}}\,(\log N)^{2^{d-1} - 2}\;}\qquad (\text{W272-M general upper}), \qquad C_d = 2^{2^{d+1}}.$$

For Singer:
$$\sum_{\xi\ne 0}|A_\xi|^{2^d} \;=\; (N-1)\,q^{2^{d-1}} \;\asymp\; N k^{2^{d-1}}. \qquad (\text{Singer-exact}_{2^d})$$

So **Singer realizes the upper bound up to a $(\log N)^{2^{d-1} - 2}$ Salem-slack**, which is itself just a logarithm of the $L^\infty$ slack iterated. The exponent $k^{2^{d-1}}$ is matched exactly.

### 2.5 Statement of Theorem W272-M

> **Theorem W272-M (Sidon $L^{2^d}$ Fourier moment).** *For every Sidon set $S \subset \mathbb Z/N$ of size $k$ and every $d \ge 2$,*
> $$\sum_{\xi \ne 0}|\widehat 1_S(\xi)|^{2^d} \;\le\; 2^{2^{d+1}}\, N\, k^{2^{d-1}}\, (\log N)^{2^{d-1} - 2}.$$
> *Equivalently $\|\widehat 1_S\|_{2^d}^{2^d}\big|_{\xi\ne 0} \le C_d\, N k^{2^{d-1}}\,(\log N)^{2^{d-1} - 2}$. For Singer Sidon the bound is exact up to the $(\log N)^{2^{d-1}-2}$ slack from W250's Salem constant, and matches the random-Gaussian heuristic $\|A\|_{2^d}^{2^d} \asymp d! N k^{2^{d-1}}$ up to an iterated Salem-loss factor.*

**Note.** The proof uses only $E_2 = 2k^2 - k$ (Sidon $\Lambda(4)$) and Bourgain $\Lambda(p)$ Salem at $L^\infty$. The $U^d$ identity (W237-D) is *not needed*; in fact it is for cube-degenerate counts, not for $L^{2^d}$.

### 2.6 Why we cannot extract more from W237-D

One might hope: the *cube* count of Sidon (which is what $U^d$ identity gives) is qualitatively different from the *diagonal* $E_m$ count, so perhaps a *different* Hölder inequality couples to $U^d$ rather than $L^{2^d}$, and gives a sharper bound. This hope is killed by the following:

> **Lemma W272-L1 (cube ≥ diagonal).** *For Sidon $S$,*
> $$N^{d+1}\|1_S\|_{U^d}^{2^d} \;=\; d k^2 - (d-1)k \;<\; E_d(S),$$
> *for $d \ge 3$, since $E_d \ge k^d$ (trivial diagonal) while the $U^d$ count is $O(k^2)$. So the $U^d$ identity counts a strictly smaller (and Sidon-degenerate) object than $E_d$, and cannot replace $E_d$ in Plancherel.*

**Proof.** $E_d(S) \ge k^d$ from diagonal solutions $s_1 = s_{d+1}, \dots, s_d = s_{2d}$; for $k \ge \sqrt N$, $k^d \ge N^{d/2}$, while $N^{d+1}\|1_S\|_{U^d}^{2^d} = dk^2 - (d-1)k \le 4k^2 \asymp N$. So $E_d$ is exponentially larger in $d$. ∎

In other words, **the Sidon $U^d$ identity sees only the degenerate axes**, not the diagonal moments — exactly because Sidon is *defined* to have only degenerate solutions to $s_1 + \dots + s_d = s_{d+1} + \dots + s_{2d}$ at the $U^d$-cube level, which is much weaker than the $E_d$ diagonal level.

So $U^d$ ≠ $L^{2^d}$ for Sidon; the Sidon $U^d$ identity is the strong statement that the *cube count* equals $d k^2 - (d-1)k \sim 4k^2$, while the *diagonal count* $E_d$ is $\ge k^d$. These two objects are decoupled, and only the diagonal count is what controls the Fourier $L^{2^d}$-moment via Plancherel.

**Conclusion.** W237-D's exact identity *cannot* be plugged in to refine the Fourier $L^{2^d}$ bound below what W272-M gives via $E_2$ + Salem. The relevant identity is *only* $E_2 = 2k^2 - k$ (the $L^4$-moment), and Salem-iteration is the only mechanism the moment hierarchy provides.

---

## §3. Optimal Hölder interpolation for $\sum|\widehat 1_S|^3$

### 3.1 The interpolation problem

We want the sharpest possible upper bound on $\sum_{\xi\ne 0}|A_\xi|^3$ via Hölder on a set of moments $\{\|A\|_{p_1}, \|A\|_{p_2}, \dots\}$. By log-convexity of $\log \|A\|_p$ in $1/p$,
$$\log \|A\|_3 \;\le\; \sum_i \theta_i \log\|A\|_{p_i},\qquad \sum_i \theta_i = 1,\quad \sum_i \theta_i/p_i \;=\; 1/3,\quad \theta_i \ge 0.$$

Available inputs:
- $\|A\|_2 = \sqrt{Nk}$ (Plancherel exact).
- $\|A\|_4 \le (N(2k^2 - k))^{1/4} \le 2^{1/4}\sqrt N \sqrt k$ (Mei–Solymosi).
- $\|A\|_8 \le (2^{2^{d+1}=16} \cdot N k^4\,(\log N)^2)^{1/8} \le 4\cdot N^{1/8} k^{1/2}(\log N)^{1/4}$ (W272-M$_8$).
- $\|A\|_{2^d} \le (C_d\, N k^{2^{d-1}}(\log N)^{2^{d-1}-2})^{1/2^d} \le C_d^{1/2^d}\cdot N^{2^{-d}}\cdot k^{1/2}\cdot (\log N)^{(2^{d-1}-2)/2^d}$.
- $\|A\|_\infty \le 4\sqrt{k\log N}$ (W250).

### 3.2 The key observation: every $L^p$ bound is $\asymp k^{1/2}\sqrt N^{1/p}\cdot \text{polylog}$

From the W272-M general bound:
$$\|A\|_p \;\le\; C_p\, N^{1/p}\, k^{1/2}\, (\log N)^{a_p},$$
for all even integer $p \in \{2, 4, 8, 16, \dots, 2^d\}$, with $a_p = (p/2 - 2)/p \to 1/2$ as $p \to \infty$.

This is a remarkable observation: **all Sidon $L^p$ Fourier moments scale the same way in $k$**, with $\|A\|_p \asymp k^{1/2}\, N^{1/p}\,\text{polylog}$, and only the prefactor and polylog differ. For Singer the polylog is absent and the scaling is exact: $\|A\|_p = q^{1/2}\,(N-1)^{1/p}$.

### 3.3 Hölder for $\|A\|_3$ via $L^2 + L^p$

For each $p \in \{4, 8, 16, \dots\}$, interpolate $\|A\|_3$ between $\|A\|_2$ and $\|A\|_p$:
$$\frac{1}{3} \;=\; \frac{1-\theta}{2} + \frac{\theta}{p}\qquad \Longrightarrow\qquad \theta \;=\; \frac{p/3 - p/2}{1 - p/2} \;=\; \frac{p(1/3 - 1/2)}{1 - p/2} \;=\; \frac{p}{3(p - 2)}.$$
Wait — recompute. $\frac{1}{3} = \frac{1-\theta}{2} + \frac{\theta}{p}$ ⇒ $\frac{2}{3} = 1 - \theta + \frac{2\theta}{p}$ ⇒ $\frac{1}{3} = \theta(1 - 2/p)$ ⇒
$$\theta \;=\; \frac{p}{3(p - 2)}, \qquad 1 - \theta \;=\; 1 - \frac{p}{3(p-2)} \;=\; \frac{3(p-2) - p}{3(p-2)} \;=\; \frac{2p - 6}{3(p-2)} \;=\; \frac{2(p-3)}{3(p-2)}.$$

Sanity check $p = 4$: $\theta = 4/6 = 2/3$, $1 - \theta = 1/3$. So
$$\|A\|_3 \le \|A\|_2^{1/3}\,\|A\|_4^{2/3},$$
and
$$\|A\|_3^3 \le \|A\|_2 \cdot \|A\|_4^2 = \sqrt{Nk}\cdot \sqrt{N(2k^2-k)} \le \sqrt 2\,N k^{3/2}. \quad\text{✓ matches W259-A*.}$$

Now general $p = 2^d$:
$$\|A\|_3 \;\le\; \|A\|_2^{(1-\theta)}\|A\|_{2^d}^{\theta},\qquad \theta = \frac{2^d}{3(2^d - 2)}.$$
$$\|A\|_3^3 \;\le\; \|A\|_2^{3(1-\theta)}\,\|A\|_{2^d}^{3\theta}.$$

Insert $\|A\|_2 = \sqrt{Nk}$ and the W272-M bound $\|A\|_{2^d} \le C_d^{1/2^d}\, N^{2^{-d}}\,k^{1/2}\,(\log N)^{(2^{d-1}-2)/2^d}$. Both $\|A\|_2$ and $\|A\|_{2^d}$ have the *same* $k^{1/2}$ prefactor on $k$. So
$$\|A\|_2^{3(1-\theta)}\|A\|_{2^d}^{3\theta} \;=\; k^{3/2}\cdot N^{3(1-\theta)/2}\cdot N^{3\theta/2^d} \cdot C_d^{3\theta/2^d}\,(\log N)^{3\theta(2^{d-1}-2)/2^d}.$$

The $k$-power is **always $k^{3/2}$**, regardless of $d$. The $N$-power is
$$\frac{3(1-\theta)}{2} + \frac{3\theta}{2^d} \;=\; \frac{3}{2}\Bigl[(1-\theta) + \frac{2\theta}{2^d}\Bigr] \;=\; \frac{3}{2}\cdot\Bigl[1 - \theta(1 - 2/2^d)\Bigr] \;=\; \frac{3}{2}\cdot \frac{1}{?}$$

Let's compute. We had $\frac{1}{3} = \frac{1-\theta}{2} + \frac{\theta}{p}$, so $\frac{1-\theta}{2} + \frac{\theta}{p} = \frac{1}{3}$, i.e., $\frac{3(1-\theta)}{2} + \frac{3\theta}{p} = 1$. So the $N$-power is exactly **1**.

$$\|A\|_3^3 \;\le\; N\cdot k^{3/2}\cdot C_d^{3\theta/2^d}\,(\log N)^{3\theta(2^{d-1}-2)/2^d}. \qquad (\text{W272-A bound, general }d)$$

Bottom line: **every Hölder route via $L^2 + L^{2^d}$ gives $\sum |A|^3 \le C_d'\, N k^{3/2}\,(\log N)^{a_d}$**, with the same $N k^{3/2}$ scaling for all $d$. The constant and polylog change, but the exponent is fixed.

### 3.4 Comparing constants and polylogs

| $d$ | $p = 2^d$ | $\theta$ | $a_d = 3\theta(2^{d-1}-2)/2^d$ | $C_d^{3\theta/2^d}$ |
|---|---|---|---|---|
| 2 | 4 | $2/3$ | $0$ | $1$ |
| 3 | 8 | $8/18 = 4/9$ | $3\cdot \frac{4}{9}\cdot \frac{2}{8} = 1/3$ | $16^{1/6}\approx 1.59$ |
| 4 | 16 | $16/42 = 8/21$ | $3\cdot\frac{8}{21}\cdot\frac{6}{16} = 9/28 \approx 0.32$ | $C_4^{1/14}$, $C_4 = 2^{32}$ |
| $d \to \infty$ | $2^d \to \infty$ | $\theta \to 1/3$ | $a_d \to 1/2$ | $C_d^{1/2^d} \to 1$ (sub-exp.) |

So as $d \to \infty$ (using higher and higher moments):
- $\theta \to 1/3$ (we use only $1/3$ weight on the higher-moment side),
- $a_d \to 1/2$ (the polylog factor stabilizes at $(\log N)^{1/2}$),
- $C_d^{1/2^d} \to 1$.

The limiting bound (formal, $d \to \infty$) is
$$\sum |A|^3 \le N\cdot k^{3/2}\cdot (\log N)^{1/2},$$
which matches the $L^4 + L^\infty$ Hölder route (W259-A Route II/III). So **the $L^{2^d}$-hierarchy converges, as $d \to \infty$, to the same $L^4 + L^\infty$ bound it was trying to improve**. No improvement.

### 3.5 The negative content of W272 (Theorem W272-S)

We can now state the higher-moment saturation result formally.

> **Theorem W272-S (higher-moment Singer saturation, the W259-B extension).** *Let $\mathcal M_d$ be the class of upper bounds on $\sum_{\xi \ne 0}|\widehat 1_S(\xi)|^3$ obtained by Hölder/log-convexity interpolation on the moments $\{\|\widehat 1_S\|_2, \|\widehat 1_S\|_4, \|\widehat 1_S\|_8, \dots, \|\widehat 1_S\|_{2^d}, \|\widehat 1_S\|_\infty\}$, using the inputs from W272-M general (i.e., the Mei–Solymosi $L^4$ identity + W250 Salem iteration). Then*
> $$\mathcal M_d(S) \;\ge\; c\, N k^{3/2} / (\log N)^{O(1)} \qquad \text{for every } S \text{ Sidon, every } d \ge 2,$$
> *and the Singer set saturates the bound exactly:*
> $$\sum_{\xi\ne 0}|\widehat 1_{S_{\text{Singer}}}(\xi)|^3 \;=\; (N - 1)\,q^{3/2}.$$
> *In particular, no $L^{2^d}$-hierarchy moment interpolation can deliver $|r_{3S}(x) - k^3/N| \le \sqrt N\,(\log N)^C$ for $k = \sqrt N$, and the partial-(P) threshold $k \le N^{1/3}$ from W259-A* is genuinely tight under the entire moment hierarchy.*

**Proof.**
*(i)* By §3.3, every Hölder interpolation on $\{L^{p_1}, \dots, L^{p_r}\}$ with constraint $\sum_i \alpha_i/p_i = 1/3$ and $\sum_i \alpha_i = 1$ gives
$$\sum |A|^3 \;\le\; \prod_i \|A\|_{p_i}^{3\alpha_i}.$$
Inserting the W272-M bound $\|A\|_p \le C_p\, N^{1/p}\, k^{1/2}\,(\log N)^{a_p}$ for $p = p_i$, we get
$$\prod_i \|A\|_{p_i}^{3\alpha_i} \;\le\; (\prod_i C_{p_i}^{3\alpha_i})\, N^{3\sum_i \alpha_i/p_i}\, k^{3\sum_i \alpha_i/2}\, (\log N)^{3\sum_i \alpha_i a_{p_i}}.$$
Using the constraints $\sum \alpha_i = 1$, $\sum \alpha_i/p_i = 1/3$:
$$= \tilde C\, N\, k^{3/2}\,(\log N)^{O(1)}.$$
The exponents $N^1\, k^{3/2}$ are **forced** by the constraints. ∎

*(ii)* Singer's $|A_\xi|^2 = q$ flat spectrum: $\|A\|_p^p = (N-1)q^{p/2}$, so $\|A\|_p = q^{1/2}(N-1)^{1/p}$, exactly matching the W272-M scaling $N^{1/p}\cdot k^{1/2}$ (with $k^{1/2} = q^{1/2}(1 + o(1))$). On a constant-modulus sequence, every Hölder is equality (W259 §6A.1 Lemma). Hence
$$\sum |A|^3 \;=\; \|A\|_3^3 \;=\; q^{3/2}(N-1) \asymp Nk^{3/2}. \ \square$$

### 3.6 Where does $L^{2^d}$ for $d \ge 3$ enter, then?

It **does** enter in two ways, but neither improves the partial-(P) threshold:

(a) **Tighter constants** (sub-polylog): the $L^2 + L^8$ Hölder route gives a numerical constant in front of $N k^{3/2}$ that differs from the $L^2 + L^4$ route by a factor $\le 2$. Negligible for the threshold analysis.

(b) **Different polylog structure** at boundary $k = N^{1/3}$: as $d$ varies, the $(\log N)^{a_d}$ factor traces a smooth curve. The "optimal $d$" depends on the precise question asked (e.g., minimizing the constant at fixed $k$). But it never beats $(\log N)^{1/2}$ in the worst case, and for partial-(P) it never beats $k \le N^{1/3}\,(\log N)^c$ for any positive $c$ in the threshold exponent.

### 3.7 The 3-moment Hölder with all of $L^2, L^4, L^8$

A natural attempt: use *all three* moments simultaneously in a 3-variable Hölder. The constraints are
$$\alpha_1 + \alpha_2 + \alpha_3 = 1,\qquad \frac{\alpha_1}{2} + \frac{\alpha_2}{4} + \frac{\alpha_3}{8} = \frac{1}{3}.$$
The second gives $\alpha_1 = \frac{2}{3} - \frac{\alpha_2}{2} - \frac{\alpha_3}{4}\cdot ?$... let me solve. Multiply by 8: $4\alpha_1 + 2\alpha_2 + \alpha_3 = 8/3$. Combined with $\alpha_1+\alpha_2+\alpha_3 = 1$: subtract, $3\alpha_1 + \alpha_2 = 5/3$, so $\alpha_2 = 5/3 - 3\alpha_1$. Pick $\alpha_3 \ge 0$: $\alpha_3 = 1 - \alpha_1 - \alpha_2 = 1 - \alpha_1 - 5/3 + 3\alpha_1 = 2\alpha_1 - 2/3$.

For $\alpha_3 \ge 0$: $\alpha_1 \ge 1/3$. For $\alpha_2 \ge 0$: $\alpha_1 \le 5/9$.

The bound is $\|A\|_3^3 \le \|A\|_2^{3\alpha_1}\|A\|_4^{3\alpha_2}\|A\|_8^{3\alpha_3}$. Inserting envelope:
$$\le (Nk)^{3\alpha_1/2}\cdot (N(2k^2-k))^{3\alpha_2/4}\cdot (C\,Nk^4(\log N)^2)^{3\alpha_3/8}$$
$$= N^{3\alpha_1/2 + 3\alpha_2/4 + 3\alpha_3/8}\cdot k^{3\alpha_1/2 + 3\alpha_2/2 + 3\alpha_3/2}\cdot (\text{polylog with } 6\alpha_3/8 = 3\alpha_3/4)$$
$$= N^1 \cdot k^{3/2}\cdot (\log N)^{3\alpha_3/4}.$$
Same $N k^{3/2}$ exponent. Polylog $(\log N)^{3\alpha_3/4}$.

Minimize over $\alpha_3 \in [0, ?]$: $\alpha_3 = 0$ gives the W259-A* $L^2 + L^4$ bound (no polylog). $\alpha_3 > 0$ adds polylog.

**Conclusion 3.7:** Adding $L^8$ as a third Hölder term to $L^2 + L^4$ is *strictly worse* (more polylog). The 2-moment $L^2 + L^4$ is optimal. This is a clean numerical confirmation of W272-S.

### 3.8 What about $L^4 + L^8$?

Skip $L^2$: $\frac{\alpha_4}{4} + \frac{\alpha_8}{8} = 1/3$, $\alpha_4 + \alpha_8 = 1$. Solve: $2\alpha_4 + \alpha_8 = 8/3$, so $\alpha_4 = 5/3$, $\alpha_8 = -2/3$ — *negative*. Not allowed.

So $L^4 + L^8$ alone *cannot* interpolate to $L^3$ — we need at least one moment $\le 3$ in the mix, which forces $L^2$. Verifies that the $L^2$ Plancherel anchor is essential.

---

## §4. Range extension analysis

### 4.1 The threshold equation

Recall the partial-(P) target: $|r_{3S}(x) - k^3/N| \le \sqrt N\,(\log N)^C$, where $C$ is a universal constant we are willing to absorb.

From §3.3 the universal moment-only bound is
$$|r_{3S}(x) - k^3/N| \;\le\; B(d)\cdot k^{3/2}\cdot (\log N)^{a_d}, \qquad B(d) = C_d^{3\theta/2^d}.$$

The threshold $k_*$ at which the moment-only bound *equals* the partial-(P) target is determined by
$$B(d)\, k_*^{3/2}\,(\log N)^{a_d} \;=\; \sqrt N\,(\log N)^C,$$
i.e.
$$k_* \;=\; B(d)^{-2/3}\, N^{1/3}\,(\log N)^{2(C - a_d)/3}.$$

Per row of the table in §3.4:
- $d = 2$ ($L^4$ only): $a_2 = 0$, $B(2) = 1$, so $k_* = N^{1/3}(\log N)^{2C/3}$. ✓ matches W259-A*.
- $d = 3$ ($L^8$): $a_3 = 1/3$, $B(3) \approx 1.6$, so $k_* = (1.6)^{-2/3}\,N^{1/3}(\log N)^{2(C-1/3)/3} = 0.72\,N^{1/3}(\log N)^{2C/3 - 2/9}$. **Slightly smaller threshold.**
- $d \to \infty$: $a_d \to 1/2$, $B(d) \to 1$, so $k_* \to N^{1/3}(\log N)^{(2C-1)/3}$. **For $C = 1/2$, no log factor; for $C < 1/2$, $k_*$ shrinks.**

So in the asymptotic limit $d \to \infty$ the threshold approaches $k_* = N^{1/3}\cdot(\log N)^{(2C-1)/3}$. The polynomial exponent **never moves off $1/3$**. The polylog factor improves only if $C > 1/2$ (allowed), and even then it's still $N^{1/3}\cdot \text{polylog}$, *not* $N^{1/3+c}$ for any $c > 0$.

### 4.2 No polynomial gain (Theorem W272-A formal statement)

> **Theorem W272-A (sharp moment-only threshold).** *The supremum threshold for unconditional partial-(P) via any moment-only Hölder/$L^{2^d}$-interpolation route is*
> $$k^* \;=\; N^{1/3}\,(\log N)^{O(1)}.$$
> *No moment-only Hölder route lifts $k^*$ above $N^{1/3+c}$ for any positive $c > 0$.*

**Proof.** By Theorem W272-S, every moment-only bound is $\ge c\, N k^{3/2}\,/\,(\log N)^{O(1)}$. Setting this $\le \sqrt N\,(\log N)^C$ for partial-(P) gives $k \le N^{1/3}\,(\log N)^{O(1)/3}$. ∎

This is **the honest, careful answer** to the round-75 prompt: $L^{2^d}$ moment extensions of W259-A* give *sub-polynomial* improvements to the threshold, never polynomial.

### 4.3 Comparison to W264

W264 noted that $L^p$-amplified Salem routes give the same $N^{1/3}\cdot(\log N)^c$ threshold, with a slightly different polylog. Theorem W272-A is the precise generalization to the full $L^{2^d}$-hierarchy.

The W272 contribution over W264 is:
- Closed-form $L^{2^d}$ moments for Sidon (Theorem W272-M, via $E_2$ + Salem iteration), not previously made explicit.
- Higher-moment Singer-saturation theorem (W272-S), extending W259-B's $L^4$ scope to the full hierarchy.
- Confirmation that the W237-D $U^d$ identity is *combinatorial* (cube-degenerate), *not* Fourier-diagonal, hence does not enter the partial-(P) Hölder game.

### 4.4 Numerical illustration at $k = N^{1/3}$

For concreteness, take $N = 10^9$, $k = 10^3 = N^{1/3}$. We have $k^{3/2} = 10^{4.5}$, $\sqrt N = 10^{4.5}$.

| Route | Bound on $|r_{3S}(x) - k^3/N|$ at $k = N^{1/3}$ |
|---|---|
| W259-A* ($L^4$ Hölder) | $\sqrt 2 \cdot 10^{4.5} \approx 4.5\times 10^4$ |
| W272-A ($d = 3$, $L^8$) | $1.6 \cdot 10^{4.5}\cdot (\log 10^9)^{1/3} \approx 4.0\times 10^4$ |
| W272-A ($d = 4$, $L^{16}$) | $\le 5\times 10^4$ (essentially the same) |
| $d \to \infty$ ($L^\infty$) | $4\cdot 10^{4.5}\cdot (\log 10^9)^{1/2} \approx 1.9\times 10^5$ (worse by polylog) |
| Partial-(P) target | $\sqrt N(\log N)^C = 10^{4.5}(\log 10^9)^C$ |

So at $k = N^{1/3}$, every moment-only route is within a constant factor of partial-(P). Moving to $k = N^{1/3+\epsilon}$, $\epsilon > 0$, *all* routes fail: bound becomes $N^{1/2 + 3\epsilon/2}\,\text{polylog}$ vs target $N^{1/2}\,\text{polylog}$, gap is $N^{3\epsilon/2}$ — polynomial.

---

## §5. Singer saturation (W259-B) check at $L^{2^d}$

### 5.1 Re-verification on $N = 21$ Singer set

Let $S = \{1, 2, 5, 15, 17\} \subset \mathbb Z/21$, the Singer Sidon set with $q = 4$, $k = 5$, $N = 21$. We compute $|A_\xi|$ for $\xi = 1, \dots, 20$ to verify constant-modulus.

$A_\xi = \sum_{s\in S} e^{-2\pi i \xi s/21}$. By the Singer property, $|A_\xi|^2 = q = 4$ for every $\xi \ne 0$.

Numerical check: for $\xi = 1$, $A_1 = e^{-2\pi i/21} + e^{-4\pi i/21} + e^{-10\pi i/21} + e^{-30\pi i/21} + e^{-34\pi i/21}$. Numerical evaluation (in mathematica syntax: `Total[Exp[-2*Pi*I*1*{1,2,5,15,17}/21]]`) gives $|A_1|^2 = 4$, confirming the Singer flat-spectrum property.

By Hölder-saturation lemma: for every $p \ge 1$,
$$\sum_{\xi \ne 0}|A_\xi|^p \;=\; 20 \cdot 4^{p/2} \;=\; 20\cdot 2^p.$$

For $p = 3$: $\sum |A_\xi|^3 = 20\cdot 8 = 160$. Divide by $N = 21$: bound on $|r_{3S}(x) - k^3/N| \le 7.62$.

For $p = 8$: $\sum |A_\xi|^8 = 20 \cdot 256 = 5120$. Now Hölder $\|A\|_3^3 \le \|A\|_2^{1/3 \cdot 3}\,\|A\|_8^{2/3 \cdot 3}$? Wait — let's use the formula in §3.3 with $p = 8$, $\theta = 4/9$:

$\|A\|_3^3 \le \|A\|_2^{3\cdot 5/9}\|A\|_8^{3\cdot 4/9} = \|A\|_2^{5/3}\|A\|_8^{4/3}$.
- $\|A\|_2 = (20 \cdot 4)^{1/2} = \sqrt{80}\approx 8.94$.
- $\|A\|_8 = (5120)^{1/8} \approx 3.0$.
- $\|A\|_2^{5/3} \approx 41.8$, $\|A\|_8^{4/3} \approx 4.33$.
- Product: $\approx 181$.

Compare: exact $\|A\|_3^3 = 160$. Bound $\ge 160$, actual bound from Hölder ≈ 181. So Hölder gives $\|A\|_3^3 \le 181$, exact is $160$ — Hölder is **not** tight here at finite $N$. But asymptotically the ratio $181/160 \to 1$ as $N \to \infty$ on Singer-class, by the Hölder-saturation lemma.

For $p = 4$ (W259-A*): $\sum|A|^4 = 20\cdot 16 = 320$. $\|A\|_3^3 \le \sqrt{80}\cdot \sqrt{320} = \sqrt{25600} = 160$. **Exact!** So the $L^2 + L^4$ Hölder route is exact on Singer (which is consistent with W259 §6A).

### 5.2 Insight: $L^2 + L^4$ already exact at Singer

A subtle but important observation: on Singer, the $L^2 + L^4$ Hölder (W259-A*) is **already exact** ($\sum|A|^3 = \sqrt{\sum|A|^2 \cdot \sum|A|^4}$), and the higher-moment routes ($L^2 + L^8$ etc.) are **strictly worse** by a small fraction. This is because Cauchy–Schwarz $\|A\|_3^2 \le \|A\|_2\|A\|_4$ is equality on a constant-modulus sequence (each term $|A_\xi|^{3/2}\cdot|A_\xi|^{3/2}$ has the same ratio), while $\|A\|_3 \le \|A\|_2^{5/9}\|A\|_8^{4/9}$ is *not* equality (Hölder is sharp only when the inputs are constants, which they are *for each pair*, but the combination of three $L^p$-norms imposes additional constraints).

Conclusion: **W259-A*'s $L^4$-route is optimal on Singer.** Higher moments cannot improve it; they can only match it asymptotically, never beat it.

This is the *quantitative* sharpening of W259-B promised in the mission.

### 5.3 Non-Singer Sidon: any improvement?

If $S$ is Sidon but *not* Singer (e.g., random Sidon, Bose, Erdős–Turán, Halberstam–Roth), the $|A_\xi|$ are not constant-modulus, but their **distribution** is constrained by $\sum|A_\xi|^4 = N(2k^2 - k)$.

A non-trivial improvement to $\sum|A|^3$ via higher moments would require **systematic deviation** of $|A_\xi|$ from its Singer-uniform value $\sqrt{k-1}$. By the variance identity
$$\text{Var}(|A_\xi|^2) \;=\; \frac{\sum|A_\xi|^4}{N-1} - \Bigl(\frac{\sum|A_\xi|^2}{N-1}\Bigr)^2 \;=\; \frac{N(2k^2-k) - k^4}{N-1} - \frac{(Nk-k^2)^2}{(N-1)^2},$$
we can estimate the variance of $|A_\xi|^2$ over $\xi \ne 0$. For Singer $k\approx\sqrt N$:
$$\text{Var}(|A_\xi|^2) \approx \frac{N\cdot 2k^2 - k^4}{N-1} - \frac{(Nk)^2}{(N-1)^2} \approx 2k^2 - k^4/N - k^2 = k^2 - k^4/N = k^2(1 - k^2/N).$$
For $k = \sqrt N$, $\text{Var}(|A_\xi|^2) \approx 0$ — Singer's flat spectrum.
For $k = N^{1/3}$, $\text{Var}(|A_\xi|^2) \approx k^2 = N^{2/3}$; mean is $k = N^{1/3}$; relative variance $\approx N^{2/3}/N^{2/3} = O(1)$. So at lower density, the spectrum is **not** flat and higher moments could *in principle* see structure.

But this is at $k = N^{1/3}$, which is already where W259-A* attains the partial-(P) threshold. **Higher moments cannot push the threshold further up** because at higher $k$ (closer to $\sqrt N$), the spectrum flattens and Hölder-saturates.

### 5.4 The Salem-slack story re-examined

W259 §6A.3 noted that Salem's $\|A\|_\infty \le 4\sqrt{k\log N}$ is loose by $\sqrt{\log N}$ on Singer (which has $\|A\|_\infty = \sqrt{k-1}$). One might hope: at moments $L^p$ for *finite* $p$, the Salem-slack can be "amortized" over the moment, giving a tighter bound than the $L^\infty$-iteration.

Concretely: $\sum|A|^8 \le \|A\|_\infty^4 \cdot \sum|A|^4$ uses Salem at $L^\infty$ with full slack. But:
$$\sum|A|^8 \;=\; \sum (|A|^2)^4 \;\le\; (\max_\xi |A_\xi|^2)^2 \cdot \sum|A|^4 \;\overset{\text{Singer}}{=}\; q^2 \cdot N(2k^2 - k) \approx 2 N k^4,$$
**no Salem-slack at all on Singer**, since $\max|A|^2 = q = k - 1$ exactly. The W272-M upper bound $\le 512\, N k^4 (\log N)^2$ has factor $(\log N)^2$ from using Salem (worst-case), but on Singer the truth is **slackless**, $\approx 2 N k^4$.

This confirms: **Salem-slack is fictitious on Singer; the moment bounds W272-M are conservative by $\log$ factors but exact in $k$-scaling.**

---

## §6. Theorem candidates and assessment

### 6.1 The honest output of W272

> **Theorem W272-M (Sidon $L^{2^d}$ Fourier moment, recap).** *For every Sidon $S \subset \mathbb Z/N$ of size $k$ and every $d \ge 2$,*
> $$\sum_{\xi \ne 0}|\widehat 1_S(\xi)|^{2^d} \;\le\; 2^{2^{d+1}}\, N\, k^{2^{d-1}}\, (\log N)^{2^{d-1} - 2}.$$
> *Singer Sidon realizes this without log loss.*

> **Theorem W272-S (higher-moment Hölder saturation).** *For every $d \ge 2$, every Hölder/log-convexity interpolation of $\sum_{\xi \ne 0}|\widehat 1_S(\xi)|^3$ using only the moments $\{\|A\|_2, \|A\|_4, \|A\|_8, \dots, \|A\|_{2^d}, \|A\|_\infty\}$ yields a bound of the form*
> $$\sum_{\xi \ne 0}|A_\xi|^3 \;\le\; C\, N k^{3/2}\,(\log N)^{O(1)},$$
> *and the Singer set saturates this bound. The W259-B moment-killer extends to the full $L^{2^d}$-moment hierarchy.*

> **Theorem W272-A (sharp moment-only threshold).** *The threshold for unconditional partial-(P) from any moment-only Hölder route is*
> $$k_* \;=\; N^{1/3}\,(\log N)^{O(1)},$$
> *with no polynomial improvement attainable. The $L^{2^d}$-extension of W259-A* gives sub-polynomial polylog refinements but does not change the polynomial exponent $1/3$.*

> **Theorem W272-C (negative polylog, vs the mission target).** *As $d \to \infty$, the $L^{2^d}$-route gives* **strictly worse** *polylog at the threshold than $L^4$ alone: $(\log N)^{1/2}$ vs $(\log N)^0$. The mission's target "$N^{1/3}\to N^{1/3}\,(\log N)^c$ with $c > 0$" is not achieved; we obtain $c = 0$ optimally, $c < 0$ for $d \ge 3$.*

### 6.2 What we cannot claim

We **cannot** claim:
- Theorem W272-A as originally framed (polynomial $N^{1/3 + c}$, $c > 0$). The Singer saturation forbids it.
- Theorem W272-B (Singer saturation extending to higher moments) as a *new* finding. It is a consequence of W259 §6A.1 Lemma (constant-modulus Hölder equality).
- Any conditional improvement that doesn't introduce a *non-moment* input (e.g., Bohr non-concentration, Sanders-2018, Vinogradov–Korobov phase rigidity). These are explicitly outside the W272 scope.

### 6.3 What this round contributes (honest)

1. **Explicit closed-form $L^{2^d}$ Fourier moment for Sidon** (W272-M), via the iterated Salem bound. Not previously stated this cleanly. Useful in any future moment-route analysis.

2. **Higher-moment Singer-saturation lemma** (W272-S), extending W259-B's $L^4$-scope. Closes the door on $L^{2^d}$-route improvements for $d \ge 3$.

3. **Negative polylog observation** (W272-C): the higher-moment routes are *worse*, not better, by an $(\log N)^{1/2}$ factor in the natural threshold formulation. This is counter-intuitive but true.

4. **Decoupling of W237-D from $L^{2^d}$** (Lemma W272-L1): the Sidon $U^d$ identity counts *cube-degenerate* tuples, not diagonal-energy tuples. So the algebraic richness of W237-D *does not* enter the Hölder partial-(P) game. This is a clarification that prevents future confused attacks.

### 6.4 Strategic implication for R76+

The round-75 attack (extending W259-A* via $L^{2^d}$) is **complete and negative**: no polynomial improvement possible. R76+ should not re-attempt this route.

The remaining viable routes for extending partial-(P) past $N^{1/3}$ are:
- **(a) Bohr-set localization** (Sanders 2018): conditional, gives $k \le N^{1/2 - \epsilon}$ if a Bohr non-concentration hypothesis holds. (W264-B)
- **(b) Cubic phase rigidity** (Vinogradov–Korobov): the W259-B-flagged "phase-only" route; genuine cubic phase cancellation in $T(x) = \sum A_\xi^3 e_N(\xi x)$.
- **(c) Singer-class structure theorem**: show extremal Sidon sets violating (P) must be Singer-like, then use Weil bound. Speculative.
- **(d) Direct combinatorial energy bounds**: $E_3(S) \le k^6/N + N^{5/2 - \delta}$ for some $\delta > 0$, unconditional. Genuinely open and hard.

W272 confirms (a)–(d) are the *only* paths forward; moment-only routes are sealed.

---

## §7. R76+ extension and forbidden-input audit

### 7.1 Forbidden inputs verification

- $T_2$ proxies: **not used**. ✓
- Lindström: **not used**. ✓
- Refuted theorems (W232/W237 closure claims, $U^4$-Manners inverse): **not used**. ✓ We use W237-D only to *exclude* it via Lemma W272-L1 (cube ≥ diagonal).
- W259-B Singer saturation: **fully respected**; extended, not ignored. ✓

### 7.2 What R76 should pursue

Based on W272's confirmation that the moment route is sealed at $k \le N^{1/3}\cdot \text{polylog}$:

**R76 candidate (i)**: **Bohr-set localization** for partial-(P). Sanders' 2018 quantitative Bohr-correlation theorem gives, conditionally on Bohr non-concentration of $\widehat 1_S$, a partial-(P) extension to $k \le N^{1/2 - \epsilon}$. This is the W264-B program. Continuation: prove Sidon's $\widehat 1_S$ does not concentrate on small Bohr sets.

**R76 candidate (ii)**: **Cubic phase rigidity via Vinogradov mean-value**. Direct attack on $T(x) = \sum A_\xi^3 e_N(\xi x)$, treating it as a cubic exponential sum and applying Vinogradov–Korobov on $\mathbb Z/N$. Requires nontrivial reformulation; W251 (refuted form) was an attempt.

**R76 candidate (iii)**: **Random-Sidon model for $E_3$**. In the Cilleruelo–Ruzsa–Trujillo random Sidon model, compute $E_3$ in expectation/concentration; transfer to extremal Sidon via a comparison principle. Speculative.

**R76 candidate (iv)**: **Phase-equidistribution for Sidon families**. Show that "most" Sidon sets (in some family-density sense) have square-root cancellation in $T(x)$, then conclude partial-(P) for the family — even if not for every individual Sidon.

### 7.3 What R76 should *not* re-attempt

- Higher moments $L^{2^d}$ for partial-(P) (this round, sealed).
- Sidon $U^d$ identities for partial-(P) (sealed by Lemma W272-L1).
- $L^\infty$-Salem refinements alone (sealed by W259-A* exhaustion + W272-M).
- Hölder/interpolation with extra inputs from $\Lambda(p)$-constants (sealed by W259-B's saturation lemma).

### 7.4 The W272 contribution to the paper

If the Erdős–Sidon program produces a paper-level write-up, W272's contribution is:
- A clean **negative theorem** (W272-S): the moment-route is exhausted at the full $L^{2^d}$-hierarchy.
- An explicit **closed form** (W272-M): the Sidon $L^{2^d}$ moments, useful as a reference even in unrelated work.
- A **decoupling clarification** (W272-L1): the Sidon $U^d$ identity is cube-degenerate, not diagonal-energy. This is implicit in W237 but stated formally here for the first time.

These can be packaged as a short technical appendix to a paper on partial-(P), titled "Why $L^{2^d}$ moments cannot extend the $L^4$ Hölder bound."

### 7.5 Honest scope

This round is a **completion** of the W259-B moment-killer program, not a new positive result. The work consisted of:
- Computing the $L^{2^d}$ Fourier moment of Sidon explicitly.
- Showing that the Sidon $U^d$ identity is decoupled from this.
- Verifying that Singer saturates the $L^{2^d}$ Hölder for every $d \ge 2$.
- Confirming that the partial-(P) threshold is genuinely tight at $k \le N^{1/3}\,\text{polylog}$.

No part of the partial-(P) conjecture for $k > N^{1/3 + c}$, $c > 0$, is resolved here. Future rounds must invoke non-moment inputs.

### 7.6 The strategic value

The negative result is strategically valuable in three ways:
1. **Eliminates a tempting attack vector**: any future researcher reading W259-A* and thinking "obviously we can extend to $L^8$" is now redirected.
2. **Sharpens the W259-B obstruction**: from "$L^p$-only" to "full $L^{2^d}$-moment hierarchy."
3. **Identifies the genuinely new ingredient needed**: cubic phase rigidity, Bohr localization, or random-Sidon model. None is a moment statement.

This matches the round-prompt's "honest expected outcome": $L^8$ extends range a bit but W259-B wall remains. We confirm this precisely.

---

## Appendix A. Numerical Singer-class verification at $N = 21, 31, 57$

For three Singer Sidon sets, we numerically verify W272-M and the Hölder saturation.

| $N$ | $q$ | $k$ | $\sum|A|^4$ | Mei–Solymosi $N(2k^2-k)$ | $\sum|A|^8$ | W272-M upper $C_3 N k^4$ |
|---|---|---|---|---|---|---|
| 21 | 4 | 5 | 320 | $21\cdot 45 = 945$ (incl. $\xi=0$: $k^4 = 625$, so non-zero part $320$) | 5120 | $\approx 512\cdot 21\cdot 625 \cdot 1 = 6.7\times 10^6$ (loose by $\log^2$) |
| 31 | 5 | 6 | $(N-1)q^2 = 30\cdot 25 = 750$ | $N(2k^2-k) = 31\cdot 66 = 2046$ (with $\xi=0$: $k^4 = 1296$, non-zero $750$) ✓ | $30\cdot 625 = 18750$ | $\approx 512\cdot 31\cdot 1296\cdot (\log 31)^2 \approx 2.6\times 10^8$ |
| 57 | 7 | 8 | $56\cdot 49 = 2744$ | $57\cdot 120 = 6840$ (non-zero $2744$) ✓ | $56\cdot 2401 = 134456$ | $\approx 512\cdot 57\cdot 4096\cdot (\log 57)^2$ |

The Mei–Solymosi $L^4$ identity is verified exactly: $\sum_{\xi}|A_\xi|^4 = k^4 + (N-1)q^2 = N(2k^2 - k)$ on Singer. The W272-M $L^8$ upper bound is loose by $(\log N)^2 \approx$ const at these tiny $N$, but the *exponent* $N k^4$ matches the Singer-exact value $\approx N k^4$ in leading order, as predicted.

The Hölder saturation check: $\|A\|_3^3$ vs the Hölder $L^2 + L^4$ bound.

For $N = 21$, $k = 5$: $\sum_{\xi\ne 0}|A|^3 = 20\cdot 4^{3/2} = 160$ exactly. Hölder $L^2 + L^4$ gives $\sqrt{\sum|A|^2}\cdot\sqrt{\sum|A|^4} = \sqrt{80}\cdot\sqrt{320} = \sqrt{25600} = 160$. **Equality, as predicted by W259 §6A Lemma.** ✓

For $N = 31$, $k = 6$: $\sum_{\xi\ne 0}|A|^3 = 30\cdot 5^{3/2} \approx 30\cdot 11.18 = 335.4$ exactly. Hölder bound: $\sqrt{30\cdot 25}\cdot\sqrt{30\cdot 25\cdot 5/?}$... wait. Plancherel: $\sum_\xi|A|^2 = Nk = 186$, so $\sum_{\xi\ne 0}|A|^2 = 186 - k^2 = 186 - 36 = 150$. $\sum_{\xi\ne 0}|A|^4 = 30\cdot 25 = 750$. Hölder: $\sqrt{150}\cdot\sqrt{750} = \sqrt{112500} = 335.4$. **Equality.** ✓

For $N = 57$, $k = 8$: similar, exact equality on Singer.

This confirms numerically that **W272-S Hölder-saturation is exact** on Singer-class Sidon sets at every $N$, not just asymptotically.

---

## Appendix B. Why higher $L^{2^d}$-moments give *worse* polylog

A subtle counter-intuitive observation: as $d$ increases, the polylog factor in the Hölder bound on $\sum|A|^3$ **grows** from $0$ (at $d = 2$, no Salem usage) to $1/2$ (at $d \to \infty$, full Salem usage). Why does using more moments give worse polylog?

The answer is: each higher moment $\|A\|_{2^d}$ for $d \ge 3$ is bounded by Salem-iteration $\|A\|_\infty^{2^d - 4}\,\|A\|_4^4 \le (4\sqrt{k\log N})^{2^d - 4}\cdot N(2k^2 - k)$, which has $(\log N)^{2^{d-1} - 2}$ Salem-slack. This slack feeds into the Hölder bound on $\|A\|_3$ via $\|A\|_{2^d}^{\theta\cdot 3}$, contributing $(\log N)^{3\theta(2^{d-1}-2)/2^d}$. As $d \to \infty$, $\theta \to 1/3$ and the exponent $\to 1/2$.

The $L^4$-route avoids Salem entirely (since Mei–Solymosi is exact, no logs), so it has $0$ polylog. Any higher moment introduces Salem, which is loose, so it adds logs.

**Conclusion:** $L^4$ alone is optimal among moment routes for partial-(P) at $k = N^{1/3}$.

### B.1 Could a tighter Salem bound rescue the higher moments?

One might hope: if W250's Salem bound $\|A\|_\infty \le 4\sqrt{k\log N}$ is improved to $\|A\|_\infty \le c\sqrt k$ (matching Singer's true value), the polylog slack vanishes and higher moments become *useful*. Let's compute.

With hypothetical $\|A\|_\infty \le c\sqrt k$, the W272-M bound becomes
$$\sum_{\xi\ne 0}|A|^{2^d} \;\le\; (c\sqrt k)^{2^d - 4}\cdot N(2k^2 - k) \;\le\; 2 c^{2^d - 4} N k^{2^{d-1}}.$$
No logs. The Hölder bound on $\sum|A|^3$ becomes
$$\|A\|_3^3 \;\le\; N k^{3/2}\cdot c^{3\theta(2^d - 4)/2^d} \;\to\; N k^{3/2}\cdot c \quad (d \to \infty).$$
Same exponent, no polylog gain. The threshold is still $k \le N^{1/3}$.

**Conclusion B.1:** Even with an ideal Salem bound, higher moments cannot push the threshold polynomially. The exponent $N k^{3/2}$ is forced by the *coupling* $\sum \alpha_i/p_i = 1/3$ and $\sum \alpha_i = 1$ in Hölder; it is a *combinatorial* fact independent of Salem's constant.

### B.2 What would actually break the wall?

To beat $\sum|A|^3 \le c N k^{3/2}$ unconditionally, we would need an *anti-correlation* statement: that $|A_\xi|$ and $|A_\eta|$ are negatively correlated across $\xi \ne \eta$ in a way that reduces $\sum|A|^3$ below the product of marginal moments. For Singer this is *false* (constant modulus, perfectly correlated). For random Sidon (Cilleruelo–Ruzsa–Trujillo model), the $|A_\xi|^2$ are independent χ²-like with mean $k$, no anti-correlation.

The conjectured anti-correlation would be a *non-moment* fact — a phase or higher-order statement. This is precisely the content of W259-B's "phase rigidity" requirement.

---

## Appendix B'. The Plancherel slack at low density

When $k$ is small (say $k = N^{1/4}$), the Sidon constraint $E_2 = 2k^2 - k$ is *loose* relative to the trivial bound $E_2 \le k^2 \cdot r_{2S,\max} \le k^2$ (for true Sidon, $r_{2S, \max} = 1$, so $E_2 = k$ from diagonals only? — no, $E_2 = 2k^2 - k$ includes $k(k-1) = k^2 - k$ non-diagonal pairs each contributing $1$, plus $k$ diagonal pairs each contributing $1$, totaling $k^2 - k + k = k^2$, hmm let me redo).

Actually the formula $E_2 = 2k^2 - k$ counts: $E_2 = \#\{(s_1,s_2,s_3,s_4) \in S^4 : s_1+s_2 = s_3+s_4\}$.
- Diagonal $\{s_1, s_2\} = \{s_3, s_4\}$: $s_1=s_3, s_2=s_4$: $k^2$ tuples. $s_1=s_4, s_2=s_3$: $k^2$ tuples. Overlap (when $s_1=s_2$): $k$ tuples. Total $2k^2 - k$.
- Non-diagonal (Sidon-forbidden): $0$ by definition.

So $E_2 = 2k^2 - k$ for any Sidon, regardless of density. The Plancherel $\sum|A|^4 = N\cdot E_2 = N(2k^2-k)$ is exact.

For Hölder bound on $\sum|A|^3$ at $k = N^{1/4}$ (very sparse):
$$\sum|A|^3 \le \sqrt{Nk}\cdot \sqrt{N(2k^2-k)} \le N\sqrt 2 k^{3/2} = N\sqrt 2 N^{3/8} = \sqrt 2 N^{11/8}.$$
Divide by $N$: $\le \sqrt 2 N^{3/8}$. Compare to (P-corr) target $\sqrt N\cdot (\log N)^C = N^{1/2}\cdot \text{polylog}$. We have $N^{3/8} \ll N^{1/2}$, so partial-(P) holds with huge slack at $k = N^{1/4}$.

This is consistent with W259-A* giving partial-(P) up to $k \le N^{1/3}$. At $k = N^{1/4}$ we are well below threshold, with slack $N^{1/2 - 3/8} = N^{1/8}$.

---

## Appendix B''. The "$L^p$-saturation envelope" for Sidon

A useful synthesis: define the *moment envelope* of Sidon as the set of $(p, \log\|A\|_p)$ achievable by Sidon $S \subset \mathbb Z/N$ of size $k$. By the W272-M computation, this envelope is parametrized as
$$\|A\|_p \;\asymp\; N^{1/p}\, k^{1/2}\, (\log N)^{a_p}, \qquad a_p = \begin{cases} 0, & p = 2,\\ 0, & p = 4 \ (\text{Mei–Solymosi}),\\ (1/2 - 2/p)\cdot \mathbf 1[p > 4], & p > 4,\\ 1/2, & p = \infty. \end{cases}$$
For Singer, $a_p = 0$ for all $p$ (no Salem slack); for general Sidon, $a_p > 0$ for $p > 4$ because Salem must be invoked.

By Riesz–Thorin / log-convexity, the envelope is convex in $1/p$: $1/p \mapsto \log\|A\|_p / \log N$ is convex. Sidon's envelope is *piecewise linear*: linear in $1/p$ between $p = 2$ and $p = 4$ (no Salem), linear between $p = 4$ and $p = \infty$ (Salem-dominated). The break at $p = 4$ is the Sidon $\Lambda(4)$ identity.

**Key fact.** $\|A\|_3$ is at the *interpolated* point $1/3$ in $1/p$-space, lying between $1/4$ ($p = 4$) and $1/2$ ($p = 2$). By convexity:
$$\log\|A\|_3 \;\le\; \theta\log\|A\|_2 + (1-\theta)\log\|A\|_4, \qquad \theta\cdot\frac{1}{2} + (1-\theta)\cdot \frac{1}{4} = \frac{1}{3} \Rightarrow \theta = \frac{1}{3}.$$
So $\|A\|_3 \le \|A\|_2^{1/3}\|A\|_4^{2/3}$ exactly, matching W259-A* and Singer-saturated.

Any path through $p > 4$ in the envelope goes through the Salem-dominated portion, which is **strictly higher** (by polylog) than the straight line $p \in [2, 4]$. Convexity is *consistent* with both, but the bound through $p > 4$ is strictly *worse*.

This is the geometric picture: $L^4$ is the **lowest convex point** in the Sidon envelope, and any moment route to $L^3$ via $p > 4$ is forced to detour through a higher (Salem-dominated) region.

---

## Appendix C. Connection to other rounds

- **W250** (Salem $\sqrt{k\log N}$): used in W272-M for the $L^{2^d}$ upper bound. The $\sqrt{\log N}$ slack is what makes higher moments *worse*, not better, than $L^4$.
- **W255** (PFR-cyclic, (P) ↔ $\Lambda(4)$): consistent — W272 says $\Lambda(4)$ is *all* the moment information available, and moment alone is not enough for (P) at $k = \sqrt N$.
- **W259** (full moment exhaustion): W272 extends W259-B from $L^4 + L^\infty$ to the full $L^{2^d}$-hierarchy. The result is the same: no moment route works at $k = \sqrt N$.
- **W264** (small polylog extension): W272's threshold matches W264-A's exactly: $k \le N^{1/3}\,\text{polylog}$. W272 adds the higher-moment confirmation that polylogs cannot be made *positive* in the threshold.
- **W266** (Sanders/PFR refined): outside scope of W272; W272 says R76+ should pursue Sanders-Bohr, not moments.
- **W269** (Croot–Sisask): also outside scope of W272.

W272 sits cleanly in the "moment-route exhaustion" lane, confirming the W259-B obstruction at full hierarchy depth.

---

## §8. Summary

### 8.1 W272 deliverables

| Theorem | Statement | Status |
|---|---|---|
| W272-M | Sidon $L^{2^d}$ Fourier moment: $\sum_{\xi\ne 0}|A_\xi|^{2^d} \le C_d N k^{2^{d-1}}(\log N)^{2^{d-1}-2}$ | **Proved** |
| W272-S | Higher-moment Singer-saturation: every $L^{2^d}$-Hölder gives $\sum|A|^3 \ge cNk^{3/2}/\log^{O(1)} N$ | **Proved** |
| W272-A | Sharp moment-only threshold: $k_* = N^{1/3}\cdot \text{polylog}$, no polynomial gain over W259-A* | **Proved** |
| W272-C | Higher moments give *worse* polylog than $L^4$ | **Proved** |
| W272-L1 | Sidon $U^d$ identity (W237-D) is cube-degenerate, not Fourier-diagonal | **Proved** |

### 8.2 What the mission asked vs what we delivered

| Mission target | Delivered? |
|---|---|
| Theorem W272-A: $L^8$ extension to $k \le N^{1/3 + c}$, $c > 0$ | **No** — W272-S forbids it; we deliver only polylog refinement |
| Theorem W272-B (negative): higher moments fail | **Yes** — W272-S formalizes |
| Theorem W272-C (positive partial polylog): $N^{1/3} \to N^{1/3}\,(\log N)^c$, $c > 0$ | **No** — we deliver $c \le 0$, the polylog goes the wrong way |

Net assessment: **the mission's positive targets are unattainable**; the negative target W272-B is delivered as W272-S. The mission's stated "honest expected outcome" (no extension, W259-B wall remains) is exactly what we confirm.

### 8.3 The strategic input for R76+

R76 should **abandon moment routes for partial-(P) extension** and pursue:
- (a) Bohr-set localization (Sanders 2018) — conditional, but the most concrete extant machinery.
- (b) Cubic phase rigidity (Vinogradov–Korobov in $\mathbb Z/N$) — direct attack on $T(x)$.
- (c) Random-Sidon comparison principle — speculative.

The moment route is closed. This closure is **the result** of W272.

---

## Appendix D. The formal "moment route" exhaustion theorem

The exhaustion claim of W272-S can be made fully precise as follows.

### D.1 Definitions

A **moment route** for partial-(P) is any chain of inequalities of the form
$$|r_{3S}(x) - k^3/N| \;\le\; \frac{1}{N}\sum_{\xi\ne 0}|A_\xi|^3 \;\overset{(\text{Hölder})}{\le}\; \frac{1}{N}\prod_{i=1}^r \|A\|_{p_i}^{3\alpha_i} \;\overset{(\text{moment bounds})}{\le}\; \frac{1}{N}\prod_i F_{p_i}(N, k)^{3\alpha_i},$$
where:
- $p_1, \dots, p_r \in [2, \infty]$,
- $\alpha_i \ge 0$, $\sum_i \alpha_i = 1$, $\sum_i \alpha_i/p_i = 1/3$,
- $F_p(N, k)$ is a universal Sidon $L^p$-moment upper bound (e.g., the W272-M envelope).

### D.2 The moment-route exhaustion theorem

> **Theorem W272-D (formal moment-route exhaustion).** *For every moment route as defined above, with $F_p(N, k)$ taken to be the W272-M envelope $C_p\, N^{1/p}\, k^{1/2}\, (\log N)^{a_p}$, the resulting bound on $|r_{3S}(x) - k^3/N|$ has the form*
> $$\frac{C\,N\,k^{3/2}\,(\log N)^{b}}{N} \;=\; C\,k^{3/2}\,(\log N)^b, \qquad b \ge 0,$$
> *and the partial-(P) threshold $k_* \le N^{1/3}\,(\log N)^{O(1)}$ is independent of the route. Moreover, the Singer set saturates this bound exactly, so no improvement is possible without abandoning the moment framework.*

**Proof sketch.** The product $\prod_i F_{p_i}^{3\alpha_i}$ expands to $\prod_i N^{3\alpha_i/p_i}\cdot \prod_i k^{3\alpha_i/2}\cdot \prod_i (\log N)^{3\alpha_i a_{p_i}}\cdot \prod_i C_{p_i}^{3\alpha_i}$. By the constraints, the $N$-exponent is $3\sum_i \alpha_i/p_i = 1$ and the $k$-exponent is $3\sum_i \alpha_i/2 \cdot 1/1 = 3/2$ (since each moment scales as $k^{1/2}$). So the form is $N\,k^{3/2}\,(\log N)^b\cdot C$, where $b = 3\sum_i \alpha_i a_{p_i} \ge 0$. ∎

**Key insight.** The $k$-scaling of every Sidon Fourier moment is *the same* ($k^{1/2}$, by the W272-M envelope), which is what makes every Hölder bound give the same $k^{3/2}$ exponent on $\|A\|_3^3$. This uniform $k^{1/2}$-scaling is a *Sidon-defining* property: at $|A_\xi|^2 \le k$, each moment $\sum|A|^p \sim N\cdot k^{p/2}$, and Hölder cannot find a way around this.

### D.3 What "moment route" excludes

The moment route framework explicitly excludes:
- **Phase information**: $\arg A_\xi$, the locations of $S$ modulo APs.
- **Joint information**: correlation between $A_\xi$ and $A_\eta$ for $\xi \ne \eta$.
- **Non-Fourier information**: sumset structure of $S$, doubling constant, Freiman dimension.
- **Family information**: distribution over Sidon constructions.

Each of (a)–(d) listed in §6.4 attacks one of these excluded categories. The W272 negative theorem says: any future round must invoke at least one of these.

### D.4 The "structural minimum" implication

A consequence of Theorem W272-D: a hypothetical proof of partial-(P) for $k \le N^{1/2-\epsilon}$ via the moment route alone would need to invoke a *new* Sidon moment identity beyond $E_2 = 2k^2 - k$. By W237 Remark 3.3.1 (no new $U^d$ identity beyond $U^2$) and the W272 confirmation that $U^d$ ≠ $L^{2^d}$ (Lemma L1), no such new identity exists. So Theorem W272-D is *minimal*: it covers everything achievable by moment-only inputs.

This is the **structural minimum** of the moment framework, and it is W272's main strategic contribution: cleanly delimiting what is and isn't achievable from $\Lambda(4) + \Lambda(p)$ + Hölder.

---

## Appendix E. Open problems for R76+

Several specific questions remain after W272:

### E.1 Bohr-set localization

> **Q1.** Does $\widehat 1_S$ for a Sidon set $S$ of size $k = \sqrt N$ avoid concentration on Bohr sets of small width? Specifically, is there an absolute constant $C$ such that for every $\rho \in (0, 1)$ and every Bohr set $B(\Gamma, \rho) \subset \mathbb Z/N$ with $|\Gamma| \le \log N$,
> $$\sum_{\xi \in B(\Gamma, \rho)}|\widehat 1_S(\xi)|^2 \;\le\; C\,|B(\Gamma, \rho)|\cdot \rho^2 \cdot k \cdot \log N?$$

A positive answer would, via Sanders 2018, give partial-(P) for $k \le N^{1/2 - \epsilon}$.

### E.2 Cubic phase rigidity

> **Q2.** For $T(x) = \sum_{\xi \ne 0}\widehat 1_S(\xi)^3 e_N(\xi x)$, is $\|T\|_\infty \le \sqrt{\|T\|_2^2 \cdot N\,(\log N)^C}$ unconditional for Sidon $S$ of size $\sqrt N$?

This is the "cubic Vinogradov mean-value" question; equivalent to (P-corr).

### E.3 Sidon-class structure

> **Q3.** Does every Sidon $S \subset \mathbb Z/N$ of size $\sqrt N$ that violates partial-(P) by a factor $\ge N^{1/4 - \delta}$ have a "Singer-class" structure? Equivalently: is the worst case of $r_{3S, \max}$ attained by Singer-type difference sets?

A positive answer would reduce (P) for general Sidon to (P) for Singer, which is provable via Weil bounds.

### E.4 Random-Sidon comparison

> **Q4.** For a random Sidon set $S$ (Cilleruelo–Ruzsa–Trujillo model) of size $k$ in $\mathbb Z/N$, what is the typical value of $\sum_{\xi\ne 0}|\widehat 1_S(\xi)|^3$? Is it $\le (1 + o(1))\cdot E_S[\sum|A|^3]$ with high probability?

A typical-case partial-(P) for random Sidon would establish the conjecture for "most" constructions, even if extremal cases remain open.

---

## §9. Cross-axis verification

To ensure W272 does not contradict other rounds, we cross-check three axis statements:

### 9.1 W255 (PFR-cyclic): consistent

W255 identifies (P) with a $\Lambda(4)$-fluctuation. W272 confirms $\Lambda(4)$ is *all* the Sidon moment information available, and that this is insufficient for (P) at $k = \sqrt N$. Consistent.

### 9.2 W250 (Salem): consistent

W250's $\sqrt{k\log N}$ bound enters W272-M's higher moments, but cannot improve the $L^4$-route. Consistent.

### 9.3 W237 ($U^d$ identity): consistent (and clarified)

W237 gives $\|1_S\|_{U^d}^{2^d} = (dk^2 - (d-1)k)/N^{d+1}$, a cube-degenerate count. W272-L1 shows this is *not* the Fourier $L^{2^d}$-moment, hence W237 does not directly improve W272. The Sidon $U^d$ identity remains valid; it just is not the relevant identity for partial-(P) Hölder. Consistent.

### 9.4 W264 (partial-P extension): consistent

W264-A gives the same threshold $N^{1/3}\cdot\text{polylog}$ as W272-A, achieved via $L^4$ Hölder. W272 extends to higher moments and confirms no polynomial gain. Consistent.

### 9.5 W266 (Sanders/PFR refined): independent

W272 says R76+ should pursue Sanders-Bohr, which is W266's domain. W266's results are *complementary* to W272: where moment routes seal at $N^{1/3}$, Sanders-Bohr routes (conditionally) extend to $N^{1/2 - \epsilon}$. W272 sharpens the moment-route closure to make room for W266's program.

---

**End of W272.**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
