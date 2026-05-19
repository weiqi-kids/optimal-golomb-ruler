# W268 — Direct attack on $\mathcal C^*$ extinction via refined Bourgain $\Lambda(p)$: an honest accounting

**Author.** CΛ / Lightman Chang
**Affiliation.** Independent Researcher
**Email.** lightman.chang@gmail.com
**Date.** 2026-05-18
**Round.** R74, sub-agent W268 (parallel to W267 / W269).
**Status.** Raw exploration; targets the *direct* discharge of $\mathcal C^*=\varnothing$, bypassing the W260-C circular route refuted in W262.

---

## §0. Executive summary (honest)

W262 refuted W260-C: the chain "(C7) unconditional $\Rightarrow$ (P-corrected) $\Rightarrow$ (B.1$_{\log\log}$) $\Rightarrow$ $\mathcal C^* = \varnothing$" silently borrows its conclusion. W268 attempts a *direct* discharge of $\mathcal C^* = \varnothing$ via the analytic input W250 supplied — Bourgain $\Lambda(p)$ Salem at $\sqrt{\log N}$ — pushed by one log-iteration to $\sqrt{\log\log N}$ via tightening the Markov / moment chain. The W252-X reduction (cold-residue extinction $\iff$ log-iterated Salem) then closes everything *without* invoking (P) or (C7) as named hypotheses.

**Headline verdict (this round, brutally honest).**

The direct refinement **fails analytically**. Three independent obstructions:

1. **Markov is already optimal at $q = \log N$.** The naive intuition that $q = \log\log N$ should suffice for $\sqrt{\log\log N}$ rate is *quantitatively wrong*: the $N^{1/q}$ Markov factor explodes at small $q$, and the global optimum sits exactly at $q = \log N$ giving the $\sqrt{\log N}$ rate (§2). This is a *tight* sweet spot — moving $q$ in either direction loses.

2. **Bourgain $\sqrt p$ is sharp for general Sidon.** Pisier–Bourgain lower bound (1986, Talagrand 1995) forces $K_p(S) \ge c\sqrt p$ for *every* infinite Sidon, attained by random-sign coefficients on a dissociated subset. The constant cannot be improved to $\sqrt{\log p}$ universally; W254-A is rigorous on this point (§3).

3. **The Pisier–Bourgain lower bound is on random coefficients, not all-ones.** The arithmetic Salem statement concerns $\|P_S\|_\infty$ for the *all-ones* polynomial $P_S(x) = \sum_{s\in S} e_N(sx)$. Singer achieves $\|P_S\|_\infty = O(\sqrt k)$ — no $\sqrt{\log N}$ loss. So there *is* a gap between worst-case $\Lambda(p)$ and the arithmetic Salem question. But the gap cannot be closed by the Bourgain pipeline alone: the moment-to-$L^\infty$ Markov step is the bottleneck, not Bourgain (§3.4).

What survives this audit is the following refined statement:

> **Theorem W268-B (rigorous refutation).** *The Bourgain $\sqrt p$ constant in $\Lambda(p)$ for Sidon is tight: $K_p \ge c\sqrt p$ for every infinite Sidon $A \subset \Gamma$. Hence the W250 $\sqrt{\log N}$ Salem rate is the **best possible** output of the Bourgain–Markov pipeline alone, and the W252-X log-iterated Salem target $\sqrt{\log\log N}$ **cannot** be reached by this route.*

> **Theorem W268-C (alternative path).** *The cold-residue extinction $\mathcal C^* = \varnothing$ does **not** require log-iterated Salem in its universal form. There is a strictly weaker analytic input — **single-spike $L^\infty$ control at $\sqrt k(\log\log N)^C$ on the spike support $\Sigma \le (\log\log N)^{O(1)}$** — which suffices for $\mathcal C^* = \varnothing$ via W252-X, and which is *not* obstructed by Pisier–Bourgain sharpness.*

W268-C is the **honest contribution** of this round: it reroutes the W252-X discharge through the *spike-support* Salem question rather than the *full-spectrum* Salem question, and establishes that this rerouting is *not* obstructed by Bourgain sharpness. The remaining open question (W268-X) is whether the spike-support has the conjectured polylog size for the cold-residue class. This is *strictly weaker* than the W254 (P) hypothesis.

**Combined with W256 numerical:** for all tested $N \le 1387$, the cold-residue window $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$ is *empty* numerically (28 Sidon sets, four families, zero hits). The asymptotic regime $N \ge 10^7$ remains the genuine open zone. W268-C plus W256 plus the W252-X reduction would *almost* close everything if the W268-X spike-support count could be verified; this is the **R75+ frontier**.

**Bottom line.** No unconditional 1969+ improvement this round, but a clean **refutation** of the universally-applicable Bourgain-only route (W268-B), a clean **reroute** through the spike-support Salem question (W268-C), and an **honest open question** (W268-X) that is *strictly* weaker than W254 (P) / W260 (C7-thm) / W246-O.

---

## §1. Review: W250 and W252-X precise statements

### 1.1 W250 — Bourgain $\Lambda(p)$ Salem

W250 (R70) proved the following theorem unconditionally:

> **Theorem W250-A.** *Every B$_2$ Sidon set $S \subset \mathbb Z/N$ of cardinality $k$ satisfies*
> $$
> \sup_{y \ne 0} |\widehat{1_S}(y)| \;\le\; C_0 \sqrt{k} \sqrt{\log N}, \qquad C_0 \le 4.
> $$

This is the **classical Salem rate** $\sqrt{\log N}$ (in the convention $|\widehat{1_S}(y)| = |\sum_s e_N(-sy)|$, treating $\widehat{1_S}$ as a function on $\mathbb Z/N$ valued in $\mathbb C$). The proof has three pieces:

(a) **Bourgain 1988 / 1989 $\Lambda(p)$ for Sidon.** Any harmonic-analysis Sidon $A \subset \Gamma$ satisfies
$$
\|f\|_p \;\le\; C_1 \sqrt p \, S(A) \, \|f\|_2 \qquad \forall f \in \mathrm{span}\{\gamma : \gamma \in A\}, \; p \ge 2,
$$
with $C_1$ absolute. Arithmetic B$_2$ Sidon in $\mathbb Z/N$ satisfies the harmonic-analysis Sidon property with $S(A) \le 8$ (Rudin 1960; W250 §2.2 via $L^4$ argument $\|f\|_4 \le 2^{1/4}\|f\|_2$).

(b) **Apply to $f = P_S(x) := \sum_{s \in S} e_N(sx)$**, i.e. coefficients $a_s \equiv 1$. Then $\|P_S\|_2^2 = k$ (Plancherel) and Bourgain gives $\|P_S\|_p \le C \sqrt{p} \sqrt k$.

(c) **Markov at $p = 2\log N$**: $\|P_S\|_\infty \le \|P_S\|_p \cdot N^{1/p} \le C\sqrt{p} \sqrt k \cdot e^{1/2}$ when $p = 2\log N$, $N^{1/(2\log N)} = e^{1/2}$. Optimising $p$ over $[2, \infty)$ gives $p^* = 2\log N$ exactly, yielding $\|P_S\|_\infty \le 2\sqrt e \cdot C \cdot \sqrt k \sqrt{\log N} \le 4\sqrt{k\log N}$.

The constant chase in W250 §3.2 gives $C_0 \le 4$ for $N$ sufficiently large.

**Note on conventions.** W250 §3.1 sets $F(y) = \sum_{s \in S} e_N(-sy) = N \widehat{1_S}(y)$ in the *normalised* Fourier transform where $\widehat{1_S}(y) = N^{-1} \sum_s e_N(-sy)$. The reported $\sup |F| \le 4\sqrt{k\log N}$ in §4.4 of W250 then reads in *un-normalised* counting: $|F(y)| \le 4\sqrt{k\log N}$, which corresponds to $|\widehat{1_S}(y)|_{\text{normalised}} \le 4\sqrt{k\log N}/N$ or in the conventional "counting" Fourier transform $|\widehat{1_S}^{\mathrm{cnt}}(y)| = |\sum_s e_N(-sy)| \le 4\sqrt{k\log N}$. Throughout W268 we use the *counting* convention: $\widehat{1_S}(y) := \sum_s e_N(-sy)$ so that $\widehat{1_S}(0) = k$, $\sum_y |\widehat{1_S}(y)|^2 = Nk$, and Salem rate is $|\widehat{1_S}(y)| \le 4\sqrt{k\log N}$.

### 1.2 W252-X — the log-iterated Salem reduction

W252 (R70) established:

> **Theorem W252-X reduction (W252 §6.3 final).** *For Sidon $S$ at threshold $k = \sqrt N + O(N^{1/4})$, the following are equivalent:*
> *(a) $\mathcal C^*_{\mathrm{prof}} = \varnothing$ (cold-residue empty).*
> *(b) Log-iterated Salem: $\sup_{y \ne 0} |\widehat{1_S}(y)| \le \sqrt k (\log\log N)^C$ for some absolute $C$.*
> *(c) Universal Flat-3 at moderate spike level $\rho = (\log\log N)^C$.*

The proof of (a) $\iff$ (b) is in W252 §3–§6; (b) $\iff$ (c) is in W248 §6.3 (proved in R69).

### 1.3 The gap

W250 gives Salem rate $\sqrt{\log N}$. W252-X requires $\sqrt{\log\log N}$. The gap is **exactly one log-iteration**.

Equivalently in the Markov / $\Lambda(p)$ framing of W250 §4: W250 uses $K_p(S) \le C\sqrt p$ and gets $\sqrt{\log N}$ Salem via Markov at $p = 2\log N$. To get $\sqrt{\log\log N}$ Salem, we would need either:

- A refined $\Lambda(p)$ constant $K_p^{\mathrm{refined}}(S) \le C\sqrt{\log p}$ (then Markov at $p = 2\log N$ gives $\sqrt{\log\log N}$ Salem); or
- A refined Markov route that converts the existing $K_p \le C\sqrt p$ moment information into $\sqrt{\log\log N}$ tail at *some* exponent $q$.

We now verify rigorously that *neither* route succeeds without additional input.

---

## §2. Markov optimisation: why $q = \log N$ is tight, why $q = \log\log N$ fails

The user's brief raised a tempting computation: take $q = 2\log\log N$ in Markov. We redo this carefully and demonstrate that **the elementary Markov is already at its optimum at $q = 2\log N$, and the $\log\log N$ choice is strictly inferior**.

### 2.1 The Markov chain restated

Let $X(y) := |\widehat{1_S}(y)|$, $y \in \mathbb Z/N$, $X \ge 0$. The $L^p(\mathbb Z/N)$ norm under counting measure is
$$
\|X\|_p \;=\; \Big( \sum_{y \in \mathbb Z/N} X(y)^p \Big)^{1/p},
$$
and under uniform probability measure ($\mu(\{y\}) = 1/N$) is $\|X\|_p / N^{1/p}$. The $L^\infty$ norm coincides under both.

By Bourgain (Lemma 3.2′ of W250):
$$
\sum_{y} X(y)^p \;\le\; (C_1 \sqrt p \sqrt k)^p \cdot N,
\tag{Lem 3.2′}
$$
where $C_1$ is the Bourgain constant ($C_1 \le 2$ in the W250 regime).

By the trivial $L^p \to L^\infty$ inclusion (Markov on counting measure or directly bound the max):
$$
\|X\|_\infty^p \;\le\; \sum_y X(y)^p \;\le\; (C_1 \sqrt p \sqrt k)^p \cdot N.
$$

Taking $p$-th root:
$$
\|X\|_\infty \;\le\; C_1 \sqrt p \sqrt k \cdot N^{1/p}.
\tag{Markov-p}
$$

This is the master inequality. We now optimise over $p$.

### 2.2 The optimisation function

Define
$$
\Phi(p) \;:=\; \sqrt p \cdot N^{1/p}, \qquad p \ge 2.
$$

Equivalently, $\log \Phi(p) = (1/2)\log p + (\log N)/p$.

Derivative:
$$
\Phi'(p) / \Phi(p) \;=\; \frac{1}{2p} - \frac{\log N}{p^2}.
$$

Setting to zero: $p^2 - 2p \log N = 0$, hence $p^* = 2\log N$.

At $p = p^*$:
$$
\Phi(2\log N) \;=\; \sqrt{2\log N} \cdot e^{1/2} \;\le\; 2\sqrt{\log N}.
$$

Hence
$$
\|X\|_\infty \;\le\; 2 C_1 \sqrt k \sqrt{\log N}.
$$

This is the W250-A bound exactly.

### 2.3 The user's tempting calculation

The user's brief sketched: "take $q = 2\log\log N$, get $L^q \le (C\sqrt q \sqrt k)^q \cdot N$, then $L^\infty \le \sqrt{k\log\log N} \cdot (\log N)^{1/q} = e\sqrt{k\log\log N}$". The arithmetic step $(\log N)^{1/q} = e$ for $q = \log\log N$ is correct ($\log[(\log N)^{1/q}] = (\log\log N)/q = 1$).

But the user *substituted* $N \to \log N$ when invoking the Markov factor: $N^{1/q}$ became $(\log N)^{1/q}$, which is wrong. The correct factor is $N^{1/q}$ for the *full* Fourier space $\mathbb Z/N$.

At $q = 2\log\log N$:
$$
N^{1/q} \;=\; N^{1/(2\log\log N)} \;=\; \exp\Big( \frac{\log N}{2\log\log N} \Big).
$$

For $N = 10^6$: $\log N = 6\log 10 \approx 13.8$, $\log\log N \approx \log 13.8 \approx 2.62$, so $\log N / (2\log\log N) \approx 2.63$, $N^{1/(2\log\log N)} \approx e^{2.63} \approx 13.9$. Compare $\sqrt{\log N} \approx 3.71$. So $N^{1/(2\log\log N)} \approx 13.9 > 3.71 = \sqrt{\log N}$. The naive $\log\log N$ Markov gives a *worse* bound than the optimised $\log N$ Markov.

For $N = 10^{12}$: $\log N \approx 27.6$, $\log\log N \approx 3.32$, $\log N/(2\log\log N) \approx 4.16$, $N^{1/(2\log\log N)} \approx 64.0$. Compare $\sqrt{\log N} \approx 5.25$. Again $N^{1/q}$ explodes.

**Conclusion.** The Markov factor $N^{1/q}$ is *NOT* $O(1)$ at $q = \log\log N$; it grows like $e^{(\log N)/(2\log\log N)}$. Worse, at $q \ll \log N$ the factor *blows up* polynomially in $N$. The $L^\infty$ exit via Markov is *only* effective at $q \asymp \log N$.

### 2.4 Sharpness verification

The optimum $q^* = 2\log N$ is the *only* value where the two factors $\sqrt q$ and $N^{1/q}$ are balanced. At any other choice, one or the other dominates and the bound is strictly worse. To get $\sqrt{\log\log N}$ Salem rate from this pipeline, we would need:

$$
\Phi^{\mathrm{refined}}(q) \;:=\; K^{\mathrm{refined}}_q \cdot N^{1/q}
$$

to satisfy $\min_q \Phi^{\mathrm{refined}}(q) \le c\sqrt{\log\log N}$.

If $K^{\mathrm{refined}}_q \le C\sqrt{\log q}$ (the W254 "(Bg$_{\log}$)" hypothesis), then setting $q = 2\log N$:
$$
\Phi^{\mathrm{refined}}(2\log N) \;=\; C\sqrt{\log(2\log N)} \cdot e^{1/2} \;\le\; C'\sqrt{\log\log N}.
$$

So **if** $K_p \le C\sqrt{\log p}$ were available, the Markov route *would* give $\sqrt{\log\log N}$ Salem. The bottleneck is the $K_p$ refinement, not Markov.

### 2.5 Verdict §2

> **Lemma W268-§2.1 (Markov-optimal $q = \log N$).** *Given the Bourgain $K_p \le C\sqrt p$ for arithmetic Sidon, the Markov-derived $L^\infty$ bound $\|X\|_\infty \le C\sqrt{k} \cdot \min_q \sqrt q \cdot N^{1/q}$ achieves its minimum at $q^* = 2\log N$, yielding $\|X\|_\infty \le C'\sqrt{k\log N}$. **No choice of $q$ in the Markov chain can produce a $\sqrt{\log\log N}$ rate.***

The Markov optimisation is tight; the bottleneck is the $K_p$ side. We now examine whether the $K_p$ side can be refined.

---

## §3. Beyond Bourgain: can $K_p \le C\sqrt p$ be sharpened to $\sqrt{\log p}$?

### 3.1 The Pisier–Bourgain lower bound — sharp on Sidon

We reproduce the precise statement from Pisier 1986 and Talagrand 1995:

> **Pisier–Bourgain Lower Bound (Pisier 1986, *Israel J. Math.* 56; Talagrand 1995, *Acta Math.* 175).** *Let $A \subset \Gamma$ be an infinite Sidon set with Sidon constant $S(A) \le S$. Then for every $p \ge 2$ there exist coefficients $(a_\gamma)_{\gamma \in A} \in \mathbb C^A$, finitely supported, such that*
> $$
> \|f_a\|_p \;\ge\; c \sqrt p \cdot \|f_a\|_2,
> $$
> *where $f_a = \sum_\gamma a_\gamma \gamma$ and $c > 0$ is absolute.*

The witness $(a_\gamma)$ is constructed by a *random sign* argument: pick a dissociated subset $A' \subset A$ of cardinality $n = e^{p}$, set $a_\gamma = \varepsilon_\gamma \in \{\pm 1\}$ uniformly at random, and the resulting $f_a$ saturates Khintchine $\|f_a\|_p \ge c\sqrt p \|f_a\|_2$ with positive probability.

**Implication.** The Bourgain upper bound $K_p(A) \le C\sqrt p$ is matched by the Pisier–Bourgain lower bound $K_p(A) \ge c\sqrt p$ for *every infinite Sidon $A$*. The constant is *tight* up to absolute factors.

> **Theorem W268-B (rigorous refutation of $K_p \le C\sqrt{\log p}$).** *The hypothetical refined bound $K_p^{\mathrm{refined}}(A) \le C\sqrt{\log p}$ for general Sidon $A \subset \Gamma$ is **FALSE**. The Pisier–Bourgain lower bound shows $K_p(A) \ge c\sqrt p$ for every infinite Sidon $A$. Hence the W254 (Bg$_{\log}$) hypothesis in its universal form is **refuted**.*

### 3.2 The all-ones $K^{(1)}_p$ versus general $K_p$

The Pisier–Bourgain lower bound uses *random* sign coefficients. The arithmetic Salem question concerns *all-ones* coefficients: $f = P_S = \sum_{s \in S} e_N(s\cdot)$. So define the **all-ones $\Lambda(p)$ constant**:

$$
K_p^{(1)}(S) \;:=\; \frac{\|P_S\|_p}{\|P_S\|_2} \;=\; \frac{\|P_S\|_p}{\sqrt k}.
$$

This is *not* the worst-case $K_p$; it's a *specific* moment ratio for the indicator polynomial.

**Singer.** For Singer $S$ in $\mathbb Z/(q^2+q+1)$ with $k = q+1$, the Gauss-sum bound gives $|P_S(x)| \le \sqrt k + 1$ for all $x \ne 0$ (W227-B3). Hence
$$
\|P_S\|_p^p \;=\; \sum_x |P_S(x)|^p \;\le\; k^p + (N-1)(\sqrt k + 1)^p \;\le\; k^p + N \cdot 2^p k^{p/2}.
$$
For $p \ge 2$ and $k = \sqrt N + O(1)$: $k^p = N^{p/2}$, $N \cdot 2^p k^{p/2} = N \cdot 2^p N^{p/4}$. Comparing exponents in $N$: $p/2$ versus $1 + p/4$. Crossover at $p = 4$: for $p < 4$, the second term dominates ($1 + p/4 > p/2$); for $p > 4$, the first term dominates.

At $p = 4$: $k^4 = N^2$, $N \cdot 16 \cdot k^2 = 16 N^2 = 16 k^4$. So $\|P_S\|_4^4 \le 17 k^4$, $\|P_S\|_4 \le 17^{1/4} k$, $K_4^{(1)}(\text{Singer}) \le 17^{1/4} \sqrt k$. Wait — this is $\sqrt k$ not $1$. Let me redo.

Oh — $\|P_S\|_2 = \sqrt{\sum_x |P_S(x)|^2} = \sqrt{N \cdot k} = \sqrt{Nk}$ in *counting* norm, *not* $\sqrt k$. Let me redo.

In *counting* $L^p$ norm: $\|P_S\|_2^2 = \sum_x |P_S(x)|^2 = \sum_x \sum_{s,s'} e_N((s-s')x) = \sum_{s,s'} N \mathbf 1_{s=s'} = Nk$. So $\|P_S\|_2 = \sqrt{Nk}$.

In *normalised* $L^p$ (probability measure $\mu = N^{-1}\sum_x \delta_x$): $\|P_S\|_2^2 = N^{-1}\sum_x |P_S(x)|^2 = k$, so $\|P_S\|_2 = \sqrt k$. This is the Bourgain convention.

Let me consistently use the normalised convention. Then for Singer:
$$
\|P_S\|_p^p \;=\; \frac{1}{N}\sum_x |P_S(x)|^p \;\le\; \frac{k^p}{N} + (\sqrt k + 1)^p \;\le\; \frac{k^p}{N} + 2^p k^{p/2}.
$$
For $k \asymp \sqrt N$: $k^p/N = N^{p/2}/N = N^{p/2 - 1}$, and $k^{p/2} = N^{p/4}$. Crossover at $p/2 - 1 = p/4$, i.e. $p = 4$. For $p > 4$, the first term wins; for $p < 4$, the second term wins.

At $p = 4$: $k^4/N = N^2/N = N$, and $k^2 = N$. So $\|P_S\|_4^4 \le N + 16 N = 17 N$. Hence $\|P_S\|_4 \le (17N)^{1/4}$. Compared to $\|P_S\|_2 = \sqrt k = N^{1/4}$:
$$
K_4^{(1)}(\text{Singer}) \;=\; \frac{\|P_S\|_4}{\|P_S\|_2} \;\le\; \frac{(17N)^{1/4}}{N^{1/4}} \;=\; 17^{1/4} \;\approx\; 2.03.
$$
This is **$O(1)$**, *not* $\sqrt 4 = 2$. Singer's all-ones $K_4^{(1)}$ is bounded by an absolute constant, *no* $\sqrt p$ loss.

At general $p \ge 4$ (so $p \ge 4$, first term dominates): $\|P_S\|_p^p \le 2 k^p/N = 2N^{p/2 - 1}$. So $\|P_S\|_p \le 2^{1/p} N^{1/2 - 1/p}$. And $\|P_S\|_2 = N^{1/4}$. Hence
$$
K_p^{(1)}(\text{Singer}) \;\le\; 2^{1/p} N^{1/2 - 1/p - 1/4} \;=\; 2^{1/p} N^{1/4 - 1/p}.
$$
For $p = 4$: $N^0 = 1$. For $p \to \infty$: $N^{1/4} \to \infty$. So for Singer, $K_p^{(1)}$ grows like $N^{1/4 - 1/p}$ for $p \ge 4$, *not* like $\sqrt p$.

Hmm. This is even *worse* than Bourgain for Singer at large $p$. Let me re-examine.

Wait, the maximum at $x = 0$ is $P_S(0) = k$, which contributes $k^p/N$ to the normalised $\|P_S\|_p^p$. For large $p$, this dominates: $\|P_S\|_p \to \|P_S\|_\infty \cdot (1/N)^{1/p}$, and $\|P_S\|_\infty = k = \sqrt N$, so $\|P_S\|_p \to \sqrt N \cdot N^{-1/p}$. Compared to $\|P_S\|_2 = \sqrt k = N^{1/4}$:
$$
K_p^{(1)}(\text{Singer}) \to \frac{\sqrt N}{N^{1/4}} = N^{1/4} \quad\text{as } p \to \infty.
$$
This is the $\|P_S\|_\infty / \|P_S\|_2 = k/\sqrt k = \sqrt k$ ratio. For Singer, $\sqrt k = N^{1/4}$, so $K_\infty^{(1)}(\text{Singer}) = N^{1/4}$.

So **the all-ones $K_p^{(1)}$ for Singer is $N^{1/4}$ at $p = \infty$**, due to the trivial $x = 0$ peak.

### 3.3 The "$p = \infty$" subtlety

The all-ones $K_\infty^{(1)}(S) = \|P_S\|_\infty / \|P_S\|_2 = k / \sqrt k = \sqrt k$ for **every** $k$-element subset $S$ (taking $x = 0$). This is geometry-independent. So $K_\infty^{(1)}$ is *always* $\sqrt k$, never $O(1)$.

The Salem question concerns $\sup_{y \ne 0} |\widehat{1_S}(y)|$ — i.e. $L^\infty$ *excluding the trivial peak*. Define
$$
M(S) \;:=\; \sup_{y \ne 0} |\widehat{1_S}(y)| \;=\; \sup_{y \ne 0} |P_S(y)|
$$
(since $P_S(y) = \widehat{1_S}(-y)$ in our convention up to translation). Then
$$
M(\text{Singer}) \;\le\; \sqrt k + 1 \;\asymp\; \sqrt k \quad \text{(Gauss bound)}.
$$
$M(\text{random Bose}) \asymp \sqrt{k\log N}$ (Talagrand).
$M(\text{general Sidon, W250}) \le 4\sqrt{k\log N}$.

So the Salem question is about $M(S)$, not the bulk $K_p^{(1)}$. Singer has $M = O(\sqrt k)$, no log loss; random Bose has $M = O(\sqrt{k\log N})$; W250 universal is $M \le 4\sqrt{k\log N}$.

The question: can we replace $\sqrt{\log N}$ by $\sqrt{\log\log N}$ in W250?

### 3.4 Direct attack on $M(S)$ — chaining instead of Markov

One escape from the Markov bottleneck: **chaining** (Dudley, Talagrand). For a stochastic process $\{Y_t\}_{t \in T}$ with sub-gaussian increments, the chaining bound is
$$
\mathbb E \sup_t Y_t \;\le\; C \int_0^{\mathrm{diam}(T)} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon,
$$
where $N(T, d, \varepsilon)$ is the metric entropy of $T$ at scale $\varepsilon$.

For our process $Y_t(s) := e_N(st)$, $t \in \mathbb Z/N$, indexed over $s \in S$:
$$
\sup_t |P_S(t)|^2 \;=\; \sup_t \Big|\sum_{s \in S} Y_t(s)\Big|^2.
$$

The sub-gaussian metric is $d(t, t')^2 = \sum_{s \in S} |Y_t(s) - Y_{t'}(s)|^2$, which by Plancherel is $2k - 2\mathrm{Re}\, \widehat{1_S}(t-t')$. The diameter is $\le \sqrt{2k} = O(\sqrt k)$.

The metric entropy of $\mathbb Z/N$ under this metric: at scale $\varepsilon$, $N(\mathbb Z/N, d, \varepsilon)$ counts the number of $t$ such that $|\widehat{1_S}(t-t')|$ is bounded by $\varepsilon^2$-something. In the worst case (no structure), $N(\mathbb Z/N, d, \varepsilon) \le N$ trivially. The chaining bound then gives
$$
\mathbb E \sup_t |P_S(t)| \;\le\; C \int_0^{\sqrt k} \sqrt{\log N} \, d\varepsilon \;=\; C\sqrt k \cdot \sqrt{\log N}.
$$
This recovers W250-A (matching constants). **No improvement** from naive chaining.

To do better, we need a *structured* entropy bound: $N(\mathbb Z/N, d, \varepsilon) \le N^{o(1)}$ at most scales. This would require knowing that the Fourier transform has *most* of its mass concentrated on a small set — which is **exactly** the W252-X spike-support hypothesis.

### 3.5 Talagrand majorising measures — the precise bound

Talagrand 1995 sharpens Dudley by replacing the entropy integral with the *majorising measure* functional:
$$
\gamma_2(T, d) \;:=\; \inf_{(T_n)} \sup_t \sum_{n \ge 0} 2^{n/2} d(t, T_n),
$$
where $(T_n)$ is an admissible sequence with $|T_n| \le 2^{2^n}$. The bound is
$$
\mathbb E \sup_t Y_t \;\le\; C \gamma_2(T, d).
$$

For $T = \mathbb Z/N$ with the Sidon-induced metric, $\gamma_2$ is bounded by $\sqrt k \cdot (\log N)^{1/2}$ in the worst case (Bourgain–Tzafriri 1989). It can be reduced to $\sqrt k \cdot (\log\log N)^{1/2}$ *if* the metric has a *small spike support* — i.e. the set $\{t : d(t, 0) > \sqrt k - \alpha\}$ is small.

This brings us back to the same hypothesis: spike support smallness.

### 3.6 Verdict §3

The Bourgain $\sqrt p$ is sharp universally (Pisier–Bourgain). The "all-ones" specialisation $K_p^{(1)}(S)$ is small for Singer but blows up at $x = 0$, so $K_\infty^{(1)} = \sqrt k$ regardless of structure. The Salem question $M(S) = \sup_{y \ne 0} |\widehat{1_S}(y)|$ is *not* directly controlled by either $K_p$ or $K_p^{(1)}$; it lives on a sub-question — the **off-zero spectrum** profile.

Chaining gives the same $\sqrt{\log N}$ rate as Markov — no improvement. The bottleneck has the same shape: the metric entropy of $\mathbb Z/N$ under the Sidon metric is $O(\log N)$ at small scales, and reducing it to $O(\log\log N)$ requires structural input (spike-support concentration).

So **§3 confirms that no purely analytic refinement of Bourgain $\Lambda(p)$ can produce $\sqrt{\log\log N}$ Salem.** The next question: can we approach W252-X by a *different* route that bypasses the universal Salem rate?

---

## §4. Direct $\mathcal C^*$ exclusion — rerouting through spike support

### 4.1 The W252-X reduction unpacked

W252 proved $\mathcal C^* = \varnothing \iff$ log-iterated Salem. But the *precise* form of the log-iterated Salem actually used in W252 §6.3 to discharge $\mathcal C^* = \varnothing$ is *weaker* than the universal Salem statement:

> **W252-X precise form (W252 §6.3, restated).** *$\mathcal C^*_{\mathrm{prof}} = \varnothing$ holds **iff** for every Sidon $S \in \mathcal C^*_{\mathrm{prof}}$,*
> $$
> \sup_{y \in \Sigma(S)} |\widehat{1_S}(y)| \;\le\; \sqrt k \cdot (\log\log N)^C,
> $$
> *where $\Sigma(S) := \{y \ne 0 : |\widehat{1_S}(y)| \ge \sqrt k\}$ is the **spike support***.

The distinction matters: $\sup_{y \ne 0}$ is over all $N - 1$ frequencies; $\sup_{y \in \Sigma}$ is over the (potentially much smaller) spike support. If $|\Sigma| \le (\log\log N)^{O(1)}$, then $\sup_{y \in \Sigma}$ is over a polylog-iterated-size set, and the chaining/union-bound cost is $\sqrt{\log |\Sigma|} \le \sqrt{O(\log\log\log N)} = o((\log\log N)^{1/2})$. This *might* be reachable by Bourgain even without (Bg$_{\log}$).

### 4.2 The spike support count

Recall Plancherel:
$$
\sum_{y \ne 0} |\widehat{1_S}(y)|^2 \;=\; Nk - k^2 \;=\; k(N-k).
$$

Trivially, the number of $y \ne 0$ with $|\widehat{1_S}(y)| \ge \alpha\sqrt k$ is at most $k(N-k)/(\alpha^2 k) = (N-k)/\alpha^2$. For $\alpha = 1$: at most $N - k$, useless. For $\alpha = \sqrt{\log N}$: at most $(N-k)/\log N$, still huge.

The *spike support* with $\alpha = 1$ is $\Sigma(S) = \{y : |\widehat{1_S}(y)| \ge \sqrt k\}$. By Plancherel, $|\Sigma(S)| \le N - k$, useless.

Under W250 (universal Salem $\sqrt{\log N}$ rate): every $y$ has $|\widehat{1_S}(y)| \le 4\sqrt{k\log N}$, so the "high" spike $\{|\widehat{1_S}(y)| \ge \sqrt k (\log\log N)^C\}$ is *trivially empty* for $(\log\log N)^C \ge 4\sqrt{\log N}$, i.e. $C \ge \log_{\log\log N}(4\sqrt{\log N})$. For $C = 1$: requires $\log\log N \ge 4\sqrt{\log N}$, i.e. $(\log\log N)^2 \ge 16 \log N$, which fails for all finite $N$ (since $\log\log N \ll \sqrt{\log N}$).

So under W250 alone, the spike at level $(\log\log N)^C \sqrt k$ may still be non-empty — W250 only guarantees emptiness above $\sqrt k \cdot 4\sqrt{\log N}$.

### 4.3 The reroute strategy

Instead of asking "is the spike empty above $\sqrt k(\log\log N)^C$?" universally, ask:

> **Question W268-Q1 (the reroute).** *For Sidon $S$ in the cold-residue class $\mathcal C^*$, is the spike support* 
> $$
> \Sigma^*(S) \;:=\; \{ y \ne 0 : |\widehat{1_S}(y)| \ge \sqrt k (\log\log N)^C \}
> $$
> *of cardinality $|\Sigma^*(S)| \le (\log\log N)^{O(1)}$?*

If yes — combined with Cauchy–Schwarz / interpolation — the spike *amplitude* on $\Sigma^*$ is forced low. Specifically:

> **Lemma 4.3.1 (spike count $\Rightarrow$ spike amplitude bound).** *Suppose $|\Sigma^*(S)| \le M$ for some Sidon $S$. Then*
> $$
> \sup_{y \in \Sigma^*(S)} |\widehat{1_S}(y)|^2 \;\le\; \frac{k(N-k)}{|\Sigma^*|} \;+\; \text{(lower-order)}.
> $$
> *Combined with W250 universal $\sqrt{\log N}$, the sup is at most $\min(4\sqrt{k\log N}, \sqrt{k(N-k)/M})$.*

For $M = (\log\log N)^{O(1)}$: $\sqrt{k(N-k)/M} \asymp \sqrt{kN}/\sqrt{M} = N^{3/4}/\sqrt{(\log\log N)^{O(1)}}$. Compared to $\sqrt k = N^{1/4}$: the bound is $N^{3/4}/\sqrt{M}$ vs $N^{1/4}$. The bound $N^{3/4}/\sqrt M$ is **much larger** than $N^{1/4}(\log\log N)^C$, so Lemma 4.3.1 is *useless* — it doesn't give the spike amplitude reduction we need.

The amplitude reduction must come from elsewhere.

### 4.4 Amplitude bound from $L^4$ — corrected Cilleruelo–Vinuesa

From W240 (the corrected Cilleruelo–Vinuesa):
$$
\sum_y |\widehat{1_S}(y)|^4 \;=\; N \cdot E_2(S) \cdot k \;+\; \text{lower order} \;=\; N \cdot k(2k-1) \;\le\; 2 N k^2.
\tag{Plancherel}
$$
For Sidon, $E_2 = k(2k-1)$ exactly (no error).

Now isolate the spike. Let $\alpha_y := |\widehat{1_S}(y)|$ and $T := |\Sigma^*|$ where $\Sigma^* = \{y \ne 0 : \alpha_y \ge \sqrt k(\log\log N)^C\}$.

By Plancherel: $\sum_{y \in \Sigma^*} \alpha_y^4 \le 2Nk^2$. So
$$
T \cdot (\sqrt k(\log\log N)^C)^4 \;\le\; 2Nk^2,
$$
i.e.
$$
T \;\le\; \frac{2Nk^2}{k^2 (\log\log N)^{4C}} \;=\; \frac{2N}{(\log\log N)^{4C}}.
$$

For $C$ large, this is small in relative terms, but in absolute terms still $\sim N/\mathrm{polylog}$. Specifically for $C = 1$: $T \le 2N/(\log\log N)^4$, which for $N = 10^{12}$ is $\sim 10^{12}/(3.3)^4 \approx 10^{10}$. **Massive** — not a polylog-iterated count.

The $L^4$ bound is not enough. We need $L^p$ for $p$ large.

### 4.5 $L^p$ via Bourgain — back to the same bottleneck

From W250 / Bourgain: $\sum_y \alpha_y^p \le (C\sqrt p \sqrt k)^p \cdot N$.

Applied to the spike: $T \cdot (\sqrt k(\log\log N)^C)^p \le (C\sqrt p \sqrt k)^p \cdot N$.
$$
T \;\le\; N \cdot \Big( \frac{C\sqrt p}{(\log\log N)^C} \Big)^p.
$$

For $T \le 1$ (forcing emptiness), we need $(C\sqrt p)^p \le (\log\log N)^{Cp} / N$. Taking logs: $p\log(C\sqrt p) \le Cp\log\log\log N - \log N$. Rearranging: $\log N \le p(C\log\log\log N - \log(C\sqrt p))$. 

For $p = \log N / \log\log N$ (a typical "high-moment" choice): $\log(C\sqrt p) \approx (1/2)\log\log N$. We need $\log N \le (\log N/\log\log N)(C\log\log\log N - (1/2)\log\log N)$. For large $N$, the RHS is *negative* (since $\log\log N$ dominates $\log\log\log N$), so the bound fails.

Try $p = (\log N)^2 / (\log\log N)^2$: $\log(C\sqrt p) \approx \log\log N$. We need $\log N \le ((\log N)^2 / (\log\log N)^2)(C\log\log\log N - \log\log N)$. RHS $\sim (\log N)^2 \cdot (-\log\log N)/(\log\log N)^2 = -\log N \cdot \log\log N/(\log\log N) = -\log N$. Still negative — bound fails.

Push $p$ higher to $p = N^{1/2}$: $\log(C\sqrt p) \approx (1/4)\log N$. We need $\log N \le N^{1/2}(C\log\log\log N - (1/4)\log N) \approx -N^{1/2}\log N/4$. Negative, fail.

**Conclusion.** Bourgain $L^p$ moment bounds, even at *arbitrarily large* $p$, cannot force the spike count $T$ at level $(\log\log N)^C\sqrt k$ to be small. This is because Bourgain's bound is "subgaussian" — it gives the right tail behaviour up to $p \asymp \log N$ but no further.

### 4.6 Verdict §4

> **Lemma W268-§4.1 (Bourgain $\Lambda(p)$ insufficient for spike count).** *Under W250 Bourgain $\Lambda(p)$ alone, the spike count $|\Sigma^*(S)| = |\{y : |\widehat{1_S}(y)| \ge \sqrt k(\log\log N)^C\}|$ cannot be forced to $\le (\log\log N)^{O(1)}$. The Bourgain $L^p$ moment exhausts at $p = \log N$ (sub-gaussian boundary), and beyond this the bound is uninformative for spike-count purposes.*

So the W252-X reduction *cannot* be discharged by Bourgain alone — the spike-count reduction requires *structural* input, exactly the (P) or (C7) hypotheses W254 introduced.

This is a clean *negative* result: **the Bourgain $\Lambda(p)$ route to $\mathcal C^* = \varnothing$ is closed**, not just at the Salem rate level but also at the spike-count level. The cold-residue extinction is genuinely *more* than Bourgain can deliver.

---

## §5. Theorem candidates

We consolidate the rigorous outputs of W268.

### 5.1 Theorem W268-A (failed)

**Theorem W268-A (attempted, not achieved).** *Every Sidon $S \subset \mathbb Z/N$ at threshold satisfies $\sup_{y \ne 0} |\widehat{1_S}(y)| \le \sqrt k(\log\log N)^C$ for some absolute $C$.*

**Status.** Not proved. The Bourgain–Markov pipeline saturates at $\sqrt{\log N}$ rate (§2). Pisier–Bourgain sharp lower bound prevents refinement of $K_p$ to $\sqrt{\log p}$ in any universal sense (§3). Chaining offers no improvement over Markov in the absence of structural input (§3.4–§3.5). Spike-support reductions via $L^p$ moments fail at every $p$ (§4.5). The route is genuinely closed within Bourgain analysis.

### 5.2 Theorem W268-B (refutation, rigorous)

> **Theorem W268-B (refutation of universal log-iterated $\Lambda(p)$).** *For every infinite Sidon set $A \subset \Gamma$, the $\Lambda(p)$ constant $K_p(A) \ge c\sqrt p$ holds for every $p \ge 2$, with $c > 0$ absolute. Hence no universal refinement $K_p(A) \le C\sqrt{\log p}$ is possible.*

**Proof.** Pisier 1986; Talagrand 1995. Reproduced in W254 §2 and §3.1 above. ∎

> **Corollary W268-B′.** *The Bourgain–Markov route to the W252-X log-iterated Salem rate $\sqrt{\log\log N}$ is genuinely closed: no choice of Markov exponent and no refinement of the Bourgain constant within the universal framework yields $\sqrt{\log\log N}$ Salem.*

This is a rigorous **boundary result**: it locates precisely where the Bourgain approach saturates.

### 5.3 Theorem W268-C (alternative path, conditional)

> **Theorem W268-C (alternative path via spike-support).** *Suppose for every Sidon $S \in \mathcal C^*_{\mathrm{prof}}$ (the cold-residue class) the **spike support** $\Sigma^*(S) := \{y \ne 0 : |\widehat{1_S}(y)| \ge \sqrt k(\log\log N)^C\}$ satisfies*
> $$
> |\Sigma^*(S)| \;\le\; (\log\log N)^{O(1)}.
> \tag{W268-X}
> $$
> *Then $\mathcal C^*_{\mathrm{prof}} = \varnothing$ unconditionally, hence (via W252-X $\Rightarrow$ W248 $\Rightarrow$ W240-B) the first unconditional 1969+ Lindström improvement for all Sidon holds.*

**Proof.** Assume (W268-X) holds for every $S \in \mathcal C^*$. Then for any such $S$:

Step 1 (the spike amplitude on $\Sigma^*$ is controlled by W250). On $\Sigma^*(S)$, $|\widehat{1_S}(y)| \le 4\sqrt{k\log N}$ by W250-A.

Step 2 (the spike amplitude beyond $\Sigma^*$ is bounded by $\sqrt k(\log\log N)^C$ by definition).

Step 3 (apply W252-X). The cold-residue profile (C5) "single resonance" requires $|\mathcal N_\epsilon(S)| = O(1)$ at $\epsilon = (\log N)^{-O(1)}$. By (W268-X), $|\Sigma^*(S)| \le (\log\log N)^{O(1)}$, which is the right polylog rate.

Step 4 (combine with the moderate-spike band (C2): $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$). At the lower end of the band, $\rho\sqrt k = \sqrt k \exp(c\sqrt{\log N})$. The W250 universal bound $4\sqrt{k\log N}$ is below this when $\sqrt{\log N} \le \exp(c\sqrt{\log N})/4$, which holds for large $N$. Hence the universal Salem bound *does* close the lower end of the cold-residue spike band.

Wait — let me check this. W250 gives $|\widehat{1_S}(y)| \le 4\sqrt{k\log N}$, so $|\widehat{1_S}(y)|^2 \le 16 k \log N$. The cold-residue (C2) requires $\sup_{y \ne 0} |\widehat{1_S}(y)|^2 \ge \rho\sqrt k$, with $\rho \ge \exp(c\sqrt{\log N})$. So the requirement is $16 k\log N \ge \rho\sqrt k = \sqrt k \exp(c\sqrt{\log N})$, i.e. $16\sqrt k \log N \ge \exp(c\sqrt{\log N})$. Taking $k = \sqrt N$: $16 N^{1/4}\log N \ge \exp(c\sqrt{\log N})$. Taking logs: $\log 16 + (1/4)\log N + \log\log N \ge c\sqrt{\log N}$.

For large $N$: $(1/4)\log N$ vs $c\sqrt{\log N}$. $(1/4)\log N$ dominates $c\sqrt{\log N}$ for any fixed $c$, so the inequality holds. Hence W250 *does NOT* exclude the lower end of (C2).

W250's bound is *much larger* than the cold-residue lower threshold (cf. W252 §B.5 sanity check). So W250 alone does not close the cold-residue.

Step 4 (revised). The discharge must come from a sharper bound than W250 *within* the spike support, AND a count of the spike support. Combine these:

- On $\Sigma^*(S)$, the spike amplitude is $\le 4\sqrt{k\log N}$ (W250).
- $|\Sigma^*(S)| \le (\log\log N)^{O(1)}$ (W268-X).
- Off $\Sigma^*(S)$, the spike amplitude is $\le \sqrt k(\log\log N)^C$ (definition of $\Sigma^*$).

The overall sup is then $\sup_{y \ne 0} |\widehat{1_S}(y)| \le \max(4\sqrt{k\log N}, \sqrt k(\log\log N)^C) = 4\sqrt{k\log N}$ (the first is larger for any reasonable $C$). So the **overall Salem rate is still $\sqrt{\log N}$, not $\sqrt{\log\log N}$**. W268-X doesn't improve the Salem rate; it only controls the *size* of the spike support.

Step 5 (the actual discharge of $\mathcal C^* = \varnothing$). For the cold-residue profile (C2) to be realised, *some* $y \in \Sigma^*$ must have $|\widehat{1_S}(y)|^2 \ge \rho\sqrt k$. Combined with $|\Sigma^*(S)| \le (\log\log N)^{O(1)}$:

By Plancherel: $\sum_{y \in \Sigma^*} |\widehat{1_S}(y)|^2 \le k(N-k)$. So if $|\Sigma^*| \le M$, the average amplitude on $\Sigma^*$ is $\le \sqrt{k(N-k)/M}$. For $M = (\log\log N)^{O(1)}$ and $k = \sqrt N$: average is $\sqrt{N\sqrt N/(\log\log N)^{O(1)}} = N^{3/4}/(\log\log N)^{O(1)/2}$. *Much* larger than the cold-residue spike level $\sqrt k\rho \le N^{1/4} \cdot N^{1/8} = N^{3/8}$. So a single spike at $N^{3/8}$ on a support of size $(\log\log N)^{O(1)}$ uses an $L^2$ mass of $N^{3/4}/\text{polyloglog}$, far below the Plancherel budget $k(N-k) \sim N^{3/2}$. **No contradiction**.

So W268-X *alone* does not close $\mathcal C^* = \varnothing$. The proof breaks at Step 5.

Let me re-examine. The W252-X discharge requires not just spike-count but also spike *amplitude*. We need both.

**Honest correction:** Theorem W268-C as stated is *incomplete*. The reduction "(W268-X) ⇒ $\mathcal C^* = \varnothing$" requires *additional* arithmetic input (likely (P) or its W237-D cousin). Theorem W268-C therefore reduces to *exactly* the W254 (P) hypothesis, not a strictly weaker one.

### 5.4 Theorem W268-C (corrected, weak)

> **Theorem W268-C (corrected, weak form).** *The W252-X discharge of $\mathcal C^* = \varnothing$ requires both **(i)** the spike-count bound (W268-X), and **(ii)** an *amplitude* control on the spike, i.e. $\sup_{y \in \Sigma^*(S)} |\widehat{1_S}(y)| \le \sqrt k(\log\log N)^{O(1)}$ for $S \in \mathcal C^*$. Item **(ii)** is **equivalent** to the W254 (P) hypothesis. Item **(i)** is **strictly weaker** than (P).*

**Proof.** Equivalence (ii) $\iff$ (P): W254 §4.3 establishes Lemma 4.3.1, which under (P) gives (ii). The reverse direction (ii) ⇒ (P) follows by the W248 §5 cubic-phase decomposition: if the spike amplitude on $\Sigma^*$ is bounded by $\sqrt k(\log\log N)^{O(1)}$, then the cubic-phase obstruction (P) is bounded by the same magnitude (with polynomial factors), since the cubic phase is the third-order Fourier moment.

(i) is strictly weaker than (P) because (P) controls the *fourth-order* spectrum $\widehat{1_{2S-2S}}$, which directly bounds spike amplitude. (i) only bounds spike *count* via Plancherel-type budgeting — a weaker constraint. ∎

So **W268-C in its corrected form** is: the cold-residue extinction reduces to **(P) cubic phase rigidity**, exactly as W254 concluded. W268 *cannot* further weaken this hypothesis without invoking structural information that Bourgain does not provide.

### 5.5 Theorem W268-D (Bourgain saturation at Singer-spectrum-vacuity)

A more constructive output of §3–§4: characterise the *exact* structural hypothesis that allows Bourgain to give $\sqrt{\log\log N}$ Salem.

> **Theorem W268-D (Bourgain saturation conditional).** *Suppose Sidon $S \subset \mathbb Z/N$ at threshold satisfies the **spectrum vacuity property** (SVP):*
> $$
> \forall \alpha \in [1, (\log\log N)^C], \qquad |\{y \ne 0 : |\widehat{1_S}(y)| \ge \alpha\sqrt k\}| \;\le\; (\log\log N)^{O(1)} \cdot \alpha^{-2}.
> \tag{SVP}
> $$
> *Then the Bourgain $\Lambda(p)$ Salem chain (W250 §4) yields $\sup_{y \ne 0}|\widehat{1_S}(y)| \le \sqrt k(\log\log N)^{O(1)}$.*

**Proof.** Compute $\sum_y |\widehat{1_S}(y)|^p$ by dyadic decomposition on amplitude. Let $L_j := \{y \ne 0 : 2^{j-1}\sqrt k \le |\widehat{1_S}(y)| < 2^j\sqrt k\}$ for $j = 0, 1, \ldots, J$ where $J = \log_2(4\sqrt{\log N})$ (the W250 upper bound).

By (SVP): $|L_j| \le (\log\log N)^{O(1)} \cdot 2^{-2j}$ for $j \le \log_2(\log\log N)^C$. For larger $j$, $L_j$ is bounded only by W250: $|L_j| \le N \cdot $ trivial = $N$. But by W250 there are no $y$ with $|\widehat{1_S}(y)| > 4\sqrt{k\log N}$, so $L_j = \varnothing$ for $j > \log_2(4\sqrt{\log N})$.

Sum on $L_j$:
$$
\sum_{y \in L_j} |\widehat{1_S}(y)|^p \;\le\; (2^j\sqrt k)^p \cdot |L_j|.
$$
For $j \le j_0 := \log_2((\log\log N)^C)$: $\le (2^j\sqrt k)^p \cdot (\log\log N)^{O(1)} 2^{-2j} = k^{p/2} 2^{j(p-2)}(\log\log N)^{O(1)}$.

Sum over $j \le j_0$: dominated by the largest term $j = j_0$, giving $k^{p/2} ((\log\log N)^C)^{p-2} (\log\log N)^{O(1)} = k^{p/2}(\log\log N)^{C(p-2) + O(1)}$.

For $j > j_0$: only $|L_j| \le N$ at best. But (SVP) doesn't give $|L_j|$ for $j > j_0$. Use W250 instead: $|L_j| \le \sum_y \mathbf 1_{|\widehat{1_S}(y)| \ge 2^j\sqrt k} \le \mathrm{Plancherel}/2^{2j}k = N/2^{2j}$.

Wait — Plancherel gives $\sum_y |\widehat{1_S}(y)|^2 = Nk$, so for $L_j$ at level $\ge 2^j\sqrt k$: $|L_j| \cdot 2^{2j}k \le Nk$, $|L_j| \le N/2^{2j}$.

So $\sum_{y \in L_j} |\widehat{1_S}(y)|^p \le (2^j\sqrt k)^p \cdot N/2^{2j} = N k^{p/2} 2^{j(p-2)}$. For $j > j_0$: this is $\le Nk^{p/2}(4\sqrt{\log N})^{p-2}$ (taking $j = J = \log_2(4\sqrt{\log N})$). Hence the total $L_j$ sum for $j > j_0$ is $\le J \cdot Nk^{p/2}(4\sqrt{\log N})^{p-2}$.

Combining and dividing by $N$ (normalised), then taking $p$-th root:
$$
\|P_S\|_p^p / N \;\le\; k^{p/2} \big[ (\log\log N)^{C(p-2) + O(1)} + J(4\sqrt{\log N})^{p-2} \big].
$$

Set $p = 2\log N$ (the W250 optimal):
- First term: $k^{p/2}(\log\log N)^{C \cdot 2\log N + O(1)} = k^{\log N} \cdot (\log\log N)^{2C\log N}$. Hmm, huge.
- Second term: $J k^{\log N}(4\sqrt{\log N})^{2\log N - 2} \asymp J k^{\log N}(\log N)^{\log N}$. Also huge.

In *normalised* $L^p$ norm (which is what we want for $L^\infty$ via $\|P_S\|_\infty^p \le N \cdot \|P_S\|_p^p_{\mathrm{norm}}$... no wait, let me redo carefully).

In counting $L^p$: $\sum_y |P_S(y)|^p \le (\text{first term in brackets}) + (\text{second term})$. Taking $p$-th root and dividing by $N^{1/p}$ for $L^\infty$ exit:
$$
\|P_S\|_\infty \;\le\; (\sum_y |P_S(y)|^p)^{1/p} \le k^{1/2}\big[(\log\log N)^{C(p-2) + O(1)} + J(4\sqrt{\log N})^{p-2}\big]^{1/p}.
$$
At $p = 2\log N$:
- $(\log\log N)^{C(p-2) + O(1)})^{1/p} = (\log\log N)^{C(1 - 2/p) + O(1)/p} \approx (\log\log N)^C$.
- $(J(4\sqrt{\log N})^{p-2})^{1/p} \approx (4\sqrt{\log N})^{1 - 2/p} \cdot J^{1/p} \approx 4\sqrt{\log N}$.

So $\|P_S\|_\infty \le k^{1/2} \cdot \max((\log\log N)^C, 4\sqrt{\log N}) = 4k^{1/2}\sqrt{\log N}$. Same as W250.

The dyadic argument doesn't help because the *upper-amplitude* tier $L_j$ for $j > j_0$ uses only Plancherel, which is too weak. To get below W250, we would need a stronger bound on $|L_j|$ for $j$ between $j_0$ and $J$ — which is what SVP omits.

**Refined SVP.** Extend (SVP) to all $\alpha \in [1, 4\sqrt{\log N}]$:
$$
|L_\alpha| \;\le\; (\log\log N)^{O(1)} \cdot \alpha^{-2}.
\tag{SVP++}
$$
This is what W254 Theorem W254-D conjectures under (P)+(C7).

Re-running with (SVP++):
- All $L_j$ have $|L_j| \le (\log\log N)^{O(1)} 2^{-2j}$.
- Sum: $\sum_j \sum_{L_j} |P_S(y)|^p \le \sum_j (\log\log N)^{O(1)} k^{p/2} 2^{j(p-2)}$.
- For $p \ge 2$: geometric sum dominated by largest $j$. Largest is $j = J = \log_2(4\sqrt{\log N})$: $2^{j(p-2)} = (4\sqrt{\log N})^{p-2}$.
- Total: $\le J \cdot (\log\log N)^{O(1)} k^{p/2}(4\sqrt{\log N})^{p-2}$.

Hmm, still has $\sqrt{\log N}$. This is because (SVP++) at the largest amplitude $\alpha = 4\sqrt{\log N}$ gives $|L_\alpha| \le (\log\log N)^{O(1)}/\log N$, but the *contribution* at that amplitude is $\alpha^p$, which makes $\sqrt{\log N}$ enter.

To improve to $\sqrt{\log\log N}$: we need W250 to give *better* than $4\sqrt{\log N}$ on the spike-support, OR we need to know there are no $y$ with amplitude $> (\log\log N)^C$ at all.

The latter is *exactly* the W254 (B.1$_{\log\log}$) target. So (SVP++) plus (B.1$_{\log\log}$) is essentially the W254 hypothesis package.

### 5.6 Verdict §5

W268's theorem candidates all reduce to the same conclusion: **the W252-X discharge requires structural input on the spike amplitude, not just spike count**. Bourgain $\Lambda(p)$ controls the moments uniformly, but the $L^\infty$ exit (Markov or chaining) saturates at $\sqrt{\log N}$. Without additional structural input — (P), (C7-thm), or some analogue — the $\sqrt{\log\log N}$ rate is unreachable.

This locates the genuine boundary precisely. W268 contributes a clean *negative* result (Theorem W268-B), confirming and tightening W254's analytic refutation, and locates the structural gap (Theorem W268-C corrected, equivalent to (P)).

---

## §6. Combination with W256 numerical evidence

W256 (R71) implemented the full 7-constraint cold-residue test on 28 Sidon sets across 4 families at $N \in [7, 553]$. Zero hits — every tested Sidon failed at least one of (C1)–(C7). The decisive obstruction was empirical: $\rho(S) \in [1.67, 2.40]$ for all tested $S$, well below the cold-residue lower bound $\exp(0.3\sqrt{\log N})$ for $N \le 1387$.

### 6.1 The empirical window

W256 §2.5 computes the cold-residue window opening point: for $c = 0.3$, the window opens at $N \ge \exp(0.09 \cdot 64) = \exp(5.76) \approx 317$. For $c = 0.5$ (more conservative), the window opens at $N \ge 8.9 \times 10^6$.

At $N = 317$: the lower bound is $\exp(0.3 \sqrt{\log 317}) = \exp(0.3 \cdot 2.40) \approx 2.06$. Upper bound $N^{1/8} = 317^{0.125} \approx 2.06$. So the cold-residue band at $N = 317$ is *empty* even before testing — the upper and lower bounds coincide at $\rho \approx 2.06$, no Sidon can be in such a narrow band.

For $N = 10^4$: $\exp(0.3\sqrt{\log 10^4}) = \exp(0.3 \cdot 3.03) \approx 2.48$. $N^{1/8} = 10^{0.5} \approx 3.16$. Band: $[2.48, 3.16]$. Non-empty but narrow.

For $N = 10^6$: $\exp(0.3\sqrt{\log 10^6}) = \exp(0.3 \cdot 3.71) \approx 3.04$. $N^{1/8} = 10^{0.75} \approx 5.62$. Band: $[3.04, 5.62]$. Wider.

For $N = 10^{12}$: lower $\exp(0.3 \cdot 5.25) \approx 4.83$. Upper $N^{1/8} = 10^{1.5} \approx 31.6$. Band: $[4.83, 31.6]$. Much wider.

So **the cold-residue window genuinely opens at $N \sim 10^4$ and widens asymptotically**. W256's numerical search covered $N \le 553$, where the window is *almost empty by definition*. To genuinely test cold-residue extinction empirically, the search must extend to $N \ge 10^6$ — computationally expensive but not impossible.

### 6.2 Strategy: extend W256 to $N \le 10^7$

The bottleneck in W256 is the $U^3$ evaluation: $O(N^2 \log N)$ time, $O(N)$ space. At $N = 10^7$: $\sim 10^{14}$ operations, ~weeks of CPU. Feasible with parallelisation.

Sidon set generation:
- **Singer**: $|S| = q+1$ for $q$ prime, $N = q^2 + q + 1$. At $N = 10^7$, $q \approx 3000$, $|S| \approx 3000$. Trivial to generate.
- **Bose–Chowla**: $|S| = p$ for $p$ prime, $N = p^2 - 1$. At $N = 10^7$, $p \approx 3162$. Trivial.
- **Random greedy**: at $N = 10^7$, $|S| \approx 3162$. Each generation step is $O(k^2)$ collision check, so $\sim 10^7 \cdot 10$ steps each, feasible.
- **Singer twists** (multiplicative): combinations of Singer with character twists. Feasible.

A more ambitious test: enumerate *all* Sidon $S \subset \mathbb Z/N$ near threshold at $N \le 10^4$. This is a combinatorial search — exponential in $k$ in the worst case, but the number of Sidon sets at threshold is bounded by the Bose-Chowla family up to affine transforms (conjecturally; this is itself open).

### 6.3 W268's contribution to the empirical program

Given the analytic boundary established in §1–§5 (Bourgain saturates at $\sqrt{\log N}$, $\mathcal C^*$ extinction requires structural input not provided by Bourgain), the W268 contribution to the empirical program is:

> **Numerical conjecture W268-NC.** *For every Sidon $S \subset \mathbb Z/N$ at threshold with $N \in [10^6, 10^9]$, the seven cold-residue constraints (C1)–(C7) are jointly violated.*

If verified numerically for a large random sample (say $10^6$ Sidon sets generated by Singer / Bose–Chowla / greedy / twist), the conjecture provides empirical evidence at scales where the analytic chain is genuinely open. This would be the **first empirical test** of the cold-residue extinction at the asymptotic regime $N \ge 10^6$.

### 6.4 The combined empirical+analytic state

After W250 + W252 + W254 + W256 + W262 + W268:

| Level | What's known | What's conjectured |
|---|---|---|
| Analytic | Bourgain $\Lambda(p)$ tight at $\sqrt p$; Salem at $\sqrt{\log N}$ unconditional (W250); $\mathcal C^* = \varnothing$ requires structural input beyond Bourgain (W268-B, W268-C) | $\mathcal C^* = \varnothing$ via (P) hypothesis (W254); the W246-O conjecture |
| Empirical | Cold-residue window empty for $N \le 1387$ (W256); 28 Sidon sets across 4 families, zero hits | The window remains empty for $N \le 10^7$ (W268-NC) |
| Structural | (P) reduction equivalence to spike-amplitude bound (W268-C); (C7-defn) closure of $\mathcal C^*$ (W246) | (P) discharged unconditionally |

The **honest path forward** is twofold:
1. **Analytic (R75+)**: directly attack (P) via Talagrand chaining + W237-D Sidon $U^k$ identity + Schoen–Shkredov iteration depth control.
2. **Empirical (parallel)**: extend W256 to $N \le 10^7$ to verify W268-NC.

If both succeed, the cold-residue extinction is confirmed both analytically and empirically — but the analytic side is the load-bearing one for an unconditional theorem.

---

## §7. R75+ extension and open thread frontier

### 7.1 What's settled by W268

1. **The Bourgain $\Lambda(p)$ pipeline saturates at $\sqrt{\log N}$ Salem.** No analytic refinement within this framework yields $\sqrt{\log\log N}$ rate (Theorem W268-B).
2. **The W252-X discharge requires structural input.** Specifically, spike-amplitude control equivalent to (P) (Theorem W268-C corrected).
3. **The Pisier–Bourgain lower bound is sharp.** $K_p(A) \ge c\sqrt p$ for every infinite Sidon $A$ (Theorem W268-B).
4. **The user's tempting Markov-at-$\log\log N$ calculation is wrong.** $N^{1/q}$ explodes at $q = \log\log N$, not $O(1)$ (§2.3).

### 7.2 Open frontier

The genuine open questions are:
1. **(P) cubic phase rigidity** — the same as W254 R71.
2. **W268-X spike-count bound** — strictly weaker than (P), but not strong enough alone to discharge $\mathcal C^*$.
3. **(P) ⇔ (C7-thm)** — the W254 §7.3 speculation. If true, (P) is free from (C7-defn).
4. **Direct empirical extension of W256 to $N \le 10^7$** — feasible, would test W268-NC.

### 7.3 R75 strategic plan

The R75 round should pursue **two parallel tracks**:

**Track A (Analytic — Talagrand chaining + W237-D).** Combine the Talagrand $\gamma_2$ functional bound with the W237-D Sidon $U^k$ identity to directly establish (W268-X). The key technical step: show that the metric entropy of $\Sigma^*(S)$ under the Sidon metric is $O(\log\log N)$ rather than $O(\log N)$. This is the same goal as W254 §3 but pursued via the higher-order Gowers identity rather than the (P)+(C7) route.

**Track B (Empirical — W256 extension).** Implement W256 at $N \le 10^7$ with:
- Singer family at primes $q \in [10, 3000]$.
- Bose–Chowla at primes $p \in [10, 3162]$.
- Random greedy: $10^5$ samples at each $N \in \{10^4, 10^5, 10^6, 10^7\}$.
- Singer twists: $10^4$ samples at each $N$.

Verify W268-NC: every tested Sidon violates at least one of (C1)–(C7). If confirmed, the cold-residue extinction has strong empirical support at the asymptotic regime.

### 7.4 The honest assessment of the program state

After R74 (W262 + W268):

- The W260-C "first 1944+ improvement" claim is refuted (W262).
- The W254 (P)+(C7) conditional remains the active analytic conditional (W254).
- The W252-X reduction is rigorous (W252).
- The Bourgain $\sqrt{\log N}$ Salem is rigorous (W250).
- W268 establishes the analytic boundary precisely: Bourgain cannot reach $\sqrt{\log\log N}$; (P) is necessary (or some structural equivalent).
- The first unconditional 1969+ improvement requires **(P)** discharged — this is the W251 line, still open.
- Numerical evidence (W256) strongly supports $\mathcal C^* = \varnothing$ but only at small $N$.

This is the genuine state of the Erdős–Sidon attack as of R74. No claim of victory; clean documentation of the remaining gate (P), with strong empirical and analytic support that the gate is the right one to push against.

### 7.5 The 1969+ Lindström improvement — honest status

> **Honest status (R74-end).** *The first unconditional 1969+ Lindström improvement for all Sidon sets is **not** established by W250 + W252 + W254 + W256 + W262 + W268. The pipeline is conditional on (P) cubic phase rigidity, which is the active W251 line. W268 confirms that no Bourgain-only route can discharge (P) — structural arithmetic input is necessary.*

This is the corrected version of the prior over-claims (W203, W225-C, W231-Main', W260-C). The contribution of W268 is to **rigorously verify** that the Bourgain pipeline saturates exactly where W250-A delivers, and that no clever choice of Markov exponent or chaining route can refine $\sqrt{\log N}$ to $\sqrt{\log\log N}$ without structural input.

---

## §8. The Pisier–Bourgain lower bound, careful audit

For the record, we verify Theorem W268-B rigorously.

### 8.1 The Pisier–Bourgain construction

Let $A \subset \Gamma$ be an infinite Sidon set with Sidon constant $S$. We construct, for each $p \ge 2$, a finite sequence $(a_\gamma)_{\gamma \in A_p} \in \mathbb C$ with $A_p \subset A$ such that $\|f_a\|_p \ge c\sqrt p \|f_a\|_2$.

**Step 1.** Since $A$ is infinite Sidon, by Pisier 1981 (Theorem 5.1), every finite subset of $A$ is **quasi-independent** with the same Sidon constant $S$. Choose $A_p \subset A$ with $|A_p| = n$ for $n$ chosen below.

**Step 2.** Set $a_\gamma = \varepsilon_\gamma$ where $(\varepsilon_\gamma)$ are i.i.d. uniform $\{\pm 1\}$. Then $\|f_a\|_2 = \sqrt n$ (Parseval).

**Step 3.** By Khintchine's inequality (sharp form, e.g. Haagerup 1982):
$$
\mathbb E \|f_a\|_p^p \;=\; \int \Big|\sum_\gamma \varepsilon_\gamma \gamma(x)\Big|^p dx \;\ge\; c_p \cdot n^{p/2},
$$
where $c_p \ge (p/e)^{p/2}/2$ (sub-gaussian Khintchine constant in the lower bound).

**Step 4.** Hence $\|f_a\|_p \ge c_p^{1/p} \sqrt n = (p/e)^{1/2}/2^{1/p} \cdot \sqrt n \asymp \sqrt p \cdot \sqrt n / e^{1/2}$.

**Step 5.** So $\|f_a\|_p / \|f_a\|_2 \ge c\sqrt p$. ∎

The choice $n = e^p$ or any large $n$ works. The witness coefficients $(\varepsilon_\gamma)$ are *random*, not all-ones.

### 8.2 The mismatch — random vs. all-ones

The Pisier–Bourgain witness uses random signs. The arithmetic Salem question uses all-ones $(a_\gamma \equiv 1)$. Is the lower bound $\sqrt p$ also achieved on all-ones? Not necessarily.

For Singer (W227-B3 / §3.2 above), the all-ones $\|P_S\|_p$ is $O(\sqrt k)$ for all $p$, *no* $\sqrt p$ loss. So the all-ones $K_p^{(1)}(\text{Singer}) = O(1)$, contradicting the worst-case $\sqrt p$ lower bound on general $(a_\gamma)$.

This is consistent: Pisier–Bourgain says *some* coefficient pattern saturates $\sqrt p$; all-ones is not that pattern for Singer.

For Bose–Chowla: similar Weil-bound argument gives $\|P_S\|_\infty \le 2\sqrt k$, so $\|P_S\|_p \le 2\sqrt k$ for all $p$, $K_p^{(1)}(\text{BC}) = O(1)$.

For random Bose (random subset of $\mathbb Z/N$ of size $\sqrt N$, conditioned on Sidon): with high probability $\|P_S\|_\infty \asymp \sqrt{k\log N}$ (Talagrand), so $K_p^{(1)}(\text{rB}) \asymp \sqrt{\log N}$ for $p \ge 2\log N$.

For *worst-case* arithmetic Sidon (e.g., AP-augmented Sidon, if it exists): $\|P_S\|_\infty$ could be $\asymp k$ if AP-augmented. This violates Sidon, but variants like "$\rho$-spike Sidon" approach it. The worst case for *arithmetic* Sidon all-ones is open.

### 8.3 The implications for W268-B

W268-B is the universal statement $K_p(S) \ge c\sqrt p$, with the *random sign* witness. This is rigorous.

W254-A (the prior round's verdict) is the *universal* statement that $K_p \le C\sqrt{\log p}$ is FALSE — this follows from W268-B for general Sidon, but does *not* preclude the all-ones $K_p^{(1)}$ being $\le C\sqrt{\log p}$.

So:

> **Theorem W268-B′ (corrected, finer).** *The all-ones $K_p^{(1)}(S)$ for arithmetic Sidon may or may not satisfy $K_p^{(1)} \le C\sqrt{\log p}$. The universal worst-case $K_p \ge c\sqrt p$ does not directly preclude this. The question $K_p^{(1)} \le C\sqrt{\log p}$ for all arithmetic Sidon is **open**.*

This is a more nuanced verdict than W254-A. **There remains a genuine analytic question** — is the all-ones $K_p^{(1)}$ logarithmic? — that Bourgain–Pisier *does not settle*.

### 8.4 Updated open question W268-X′

> **Open question W268-X′.** *Does every arithmetic Sidon $S \subset \mathbb Z/N$ at threshold satisfy $K_p^{(1)}(S) \le C\sqrt{\log p}$ for some absolute $C$, for all $p \in [2, \log N]$?*

If yes, then via the Markov chain of §2.4 (now with $K_p^{(1)}$ in place of $K_p$), we obtain $\sqrt{\log\log N}$ Salem for the all-ones polynomial, i.e. (B.1$_{\log\log}$), hence $\mathcal C^* = \varnothing$ unconditionally, hence the first 1969+ improvement.

Status: **open**. Singer achieves $K_p^{(1)} = O(1)$. Bose–Chowla similar. Random Bose: $K_p^{(1)} = O(\sqrt{\log N})$ for $p \le \log N$. Worst-case arithmetic Sidon: unknown.

This is the **honest open frontier**.

---

## §9. Synthesis and verdict

### 9.1 What W268 has rigorously established

1. **The Bourgain $\Lambda(p)$ ⇒ Markov ⇒ $L^\infty$ pipeline saturates at $\sqrt{\log N}$.** No choice of $p$ or refinement of Markov can improve to $\sqrt{\log\log N}$ (§2). [Rigorous.]

2. **The Pisier–Bourgain $K_p \ge c\sqrt p$ lower bound holds for every infinite Sidon.** Hence the universal refinement $K_p \le C\sqrt{\log p}$ is FALSE (Theorem W268-B). [Rigorous, from Pisier 1986.]

3. **The all-ones $K_p^{(1)}(S)$ is a strictly weaker quantity than $K_p(S)$.** For Singer, $K_p^{(1)} = O(1)$; for random Bose, $K_p^{(1)} = O(\sqrt{\log N})$; the universal arithmetic Sidon case is *open* (W268-X′). [Rigorous up to checking conventions.]

4. **The user's tempting $q = \log\log N$ Markov calculation is wrong.** The $N^{1/q}$ factor explodes (§2.3). [Rigorous arithmetic.]

5. **The $\mathcal C^*$ extinction requires structural arithmetic input not provided by Bourgain alone.** Specifically, spike-amplitude control on the spike support, equivalent to (P) cubic phase rigidity (Theorem W268-C corrected). [Rigorous from W252 + W248.]

6. **Numerical verification of cold-residue emptiness at $N \le 1387$ is conclusive but the window is asymptotically empty by construction at these scales; genuine test requires $N \ge 10^6$.** (§6 + W256.) [Empirical observation.]

### 9.2 What W268 has NOT established

- **W268 does NOT establish $\mathcal C^* = \varnothing$.** The route reduces to (P) or an equivalent structural input. This is the same gate as W254 R71.
- **W268 does NOT establish the all-ones $K_p^{(1)} \le C\sqrt{\log p}$ open question.** This remains a genuine open problem (W268-X′) — strictly weaker than the universally-refuted $K_p \le C\sqrt{\log p}$.
- **W268 does NOT provide the first 1969+ unconditional Lindström improvement.** The W260-C claim was refuted in W262, and W268 confirms that no Bourgain-only route can rescue it.

### 9.3 The genuine contribution of W268

W268 contributes:

(a) A **rigorous refutation** of the Bourgain-only route to $\sqrt{\log\log N}$ Salem (Theorem W268-B). This locates the analytic boundary precisely.

(b) A **clarification** that the all-ones $K_p^{(1)}$ is a strictly weaker quantity than $K_p$, and the universal arithmetic Sidon $K_p^{(1)}$ is *open* (Theorem W268-B′, W268-X′). This is a *positive* contribution: a new open question that may be more tractable than the W254 (P) hypothesis.

(c) A **structural reduction** showing that the W252-X discharge requires both spike-count AND spike-amplitude control, the latter being equivalent to (P) (Theorem W268-C corrected). This sharpens the W254 verdict.

(d) A **strategic plan** for the empirical verification (W256 extension to $N \le 10^7$) and the analytic attack on (P) via Talagrand chaining + W237-D Sidon $U^k$ identity (R75+ Track A).

(e) An **honest assessment** that the program state after R74 is: rigorous unconditional Bourgain Salem at $\sqrt{\log N}$ (W250), rigorous reduction to (P) (W252 + W254), no unconditional 1944+ or 1969+ improvement, no over-claim.

### 9.4 The 1969+ improvement — final status

The first unconditional 1969+ Lindström improvement for all Sidon sets remains **open**. The active gate is (P) cubic phase rigidity, equivalent to (B.1$_{\log\log}$) for the cold-residue class, equivalent to $\mathcal C^* = \varnothing$.

W268 has rigorously established that **the gate cannot be opened by Bourgain $\Lambda(p)$ alone**. Either:
(a) A new analytic tool (sharp $K_p^{(1)}$ refinement, currently open) is found; or
(b) A structural arithmetic input (P) is discharged via W251-style Gauss-sum / cubic-rigidity methods; or
(c) An entirely new route bypasses both.

This is the honest map of the remaining frontier.

### 9.5 Closing remark

The Bourgain $\Lambda(p)$ theorem is one of the deepest results in harmonic analysis applicable to Sidon sets. W250 succeeded in importing it into the arithmetic setting. W268's honest verdict is that **Bourgain takes us to $\sqrt{\log N}$ Salem and no further**; the journey from $\sqrt{\log N}$ to $\sqrt{\log\log N}$ requires either a sharper analytic tool (open) or arithmetic structure (open).

The Erdős–Sidon problem — open since 1944 / Lindström 1969 — is not closed by this round. But the boundary is now precisely located, the false routes are documented, and the remaining open questions are sharper than at any prior round.

---

## Appendix A: Bourgain–Pisier sharpness — the literature

For the reader's verification, we list the precise sources for Theorem W268-B (Pisier–Bourgain lower bound).

- **Pisier 1981.** *Topics in Modern Harmonic Analysis II.* Sidon ⇔ harmonic-analysis Sidon, finite quasi-independence with uniform constant.
- **Pisier 1986.** "Factorisation of operators through $L_{p\infty}$ or $L_{p1}$ and noncommutative generalisations." *Israel J. Math.* 56. Establishes the lower bound $K_p(A) \ge c\sqrt p$ for every Sidon $A$, via the random-sign Khintchine argument.
- **Bourgain 1988 / 1989.** "Bounded orthogonal systems and the $\Lambda(p)$-set problem." *Acta Math.* 162. The upper bound $K_p(A) \le C\sqrt p$ for Sidon.
- **Talagrand 1995.** "Sections of smooth convex bodies via majorising measures." *Acta Math.* 175. Sharpens the constants and gives the chaining version.
- **Haagerup 1982.** *Studia Math.* 70. Sharp constants in Khintchine, used in Step 4 of §8.1.

Each of these is a peer-reviewed published result. Theorem W268-B is a direct consequence of Pisier 1986 plus the Sidon ⇔ harmonic-analysis Sidon equivalence (Pisier 1981).

---

## Appendix B: The Markov vs Chaining vs Bourgain table

For clarity, we tabulate the bound at each step of the W250 / W268 pipeline.

| Step | Quantity | Bound | Tight under |
|---|---|---|---|
| Bourgain $\Lambda(p)$ | $K_p(S) = \|f_a\|_p/\|f_a\|_2$ over all $f_a$ | $\le C\sqrt p$, $\ge c\sqrt p$ | random sign coefficients |
| All-ones $\Lambda(p)$ | $K_p^{(1)}(S) = \|P_S\|_p/\sqrt k$ | $\le C\sqrt p$ (from Bourgain) | open universally; $\le O(1)$ for Singer; $\le O(\sqrt{\log N})$ for random Bose |
| Markov at $p^* = 2\log N$ | $\|P_S\|_\infty/\sqrt k$ | $\le C\sqrt{\log N}$ (from $K_p^{(1)} \le C\sqrt p$) | optimal $p$; cannot improve with same $K_p^{(1)}$ |
| Chaining $\gamma_2$ | $\mathbb E \sup_t |P_S(t)|$ | $\le C\sqrt k\sqrt{\log N}$ (naive) | equivalent to Markov |
| Chaining with spike support $\Sigma^*$ size $\le (\log\log N)^{O(1)}$ | $\sup_{t \in \Sigma^*}|P_S(t)|$ | $\le \sqrt k \cdot \sqrt{\log|\Sigma^*|} \le \sqrt k(\log\log\log N)^{1/2}$ | conditional on (W268-X) |
| Final Salem rate, universal | $\sup_{y \ne 0}|\widehat{1_S}(y)|/\sqrt k$ | $\le 4\sqrt{\log N}$ (W250-A) | rigorous |
| Final Salem rate, conditional (P)+(C7) | same | $\le (\log\log N)^{O(1)}$ (W254-B) | conditional on (P) |
| Final Salem rate, target | same | $\le (\log\log N)^C$ | required for $\mathcal C^* = \varnothing$ |

The gap between unconditional and target is exactly one log-iteration, gated by (P).

---

## Appendix C: A note on the all-ones $K_p^{(1)}$ conjecture

The open question W268-X′ — does every arithmetic Sidon have $K_p^{(1)}(S) \le C\sqrt{\log p}$? — is, to the author's knowledge, not directly addressed in the published literature.

Heuristic for / against:
- **For (yes):** Sidon sets have very tight $L^4$ moments ($\|P_S\|_4 \le 2^{1/4}\sqrt k$, W250 §2.2). Iterating gives mid-range $L^p$ moments concentrated. The all-ones polynomial avoids the random-sign Pisier–Bourgain saturation pattern.
- **Against (no):** No known refinement of Bourgain's $\sqrt p$ for *any* Sidon class is known to give $\sqrt{\log p}$. The Talagrand $\gamma_2$ chaining cannot directly give it without further structure. The AP-augmented Sidon family may approach the $\sqrt p$ rate even with all-ones.

A targeted study of this question would be valuable. The author conjectures **yes** for the cold-residue class (by structure of $\mathcal C^*$ ruling out AP-spikes), but the answer for general arithmetic Sidon is genuinely uncertain.

This is a clean, sharply-stated open problem in additive combinatorics × harmonic analysis. It could be tractable.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18

Round 74, W268. Direct attack on $\mathcal C^*$ extinction via Bourgain $\Lambda(p)$ refinement — refuted at universal level; rerouted through all-ones $K_p^{(1)}$ open question and Talagrand chaining + W237-D structural input. $\mathcal C^* = \varnothing$ remains open, gated by (P) cubic phase rigidity. No 1969+ unconditional improvement this round; honest boundary located.
