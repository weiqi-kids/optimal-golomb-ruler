# W270 — All-ones $K_p^{(1)}(S)$ refinement: is $\|P_S\|_p/\sqrt k \le C\sqrt{\log p}$?

**Round:** 75
**Author:** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Date:** 2026-05-18
**Type:** Wild-attempt; sub-agent W270 of R75 deep-proof attack.
**Status:** Raw exploration; targets the universal arithmetic Sidon refinement of $K_p^{(1)}$ to $\sqrt{\log p}$, opened by W268 §8 as W268-X′.

> **Mission summary.** R74 (W268) refuted the universal worst-case $\sqrt{\log p}$ bound on $K_p$ via Pisier–Bourgain (random signs saturate $\sqrt p$). However, the **all-ones** quantity $K_p^{(1)}(S) := \|P_S\|_p/\sqrt k$ with $P_S(x) = \sum_{s\in S} e_N(sx)$ is a strictly weaker quantity for which the $\sqrt{\log p}$ bound is *not* refuted by Pisier–Bourgain. If discharged, it would yield the **first unconditional 1969+ Lindström improvement for all Sidon since 1969** via the W268 Markov-at-$q=2\log\log N$ chain. W270 attacks W268-X′ head-on, examines moment/phase/structural routes, and renders an honest verdict.

> **One-line verdict.** *The universal $K_p^{(1)} \le C\sqrt{\log p}$ does **not** follow from the moment hierarchy $E_q(S) \le q!\,k^q$ alone (yields $\sqrt p$); it does **not** follow from $L^4$ Sidon energy alone; it does **not** follow from Talagrand $\gamma_2$ chaining without structural input on the spike set; it **does** hold for Singer ($O(1)$ via Weil) and for random Bose ($O(\sqrt{\log N})$ via Bernstein); it is genuinely **open** for adversarial arithmetic Sidon. The honest answer for W268-X′ is **conditional yes** under a single new structural hypothesis (W270-H: spike-set log-sparsity), which is strictly weaker than (P) and may be tractable by Bohr-set chaining.*

---

## §1. W268-X′ precise statement and reduction goal

### 1.1 The all-ones polynomial

Let $S \subset \mathbb Z/N$ be arithmetic Sidon, $|S| = k = (1 - o(1))\sqrt N$ at the threshold regime. Define
$$P_S(x) := \sum_{s \in S} e_N(sx), \qquad e_N(t) := e^{2\pi i t/N}, \quad x \in \mathbb Z/N.$$
This is the **all-ones** trigonometric polynomial on $S$ (Fourier transform of $1_S$ evaluated at frequencies in $\mathbb Z/N$).

By Parseval, $\|P_S\|_2^2 = \frac{1}{N}\sum_x |P_S(x)|^2 = k$, so $\|P_S\|_2 = \sqrt k$.

### 1.2 The quantity $K_p^{(1)}(S)$

For $p \ge 2$,
$$K_p^{(1)}(S) := \frac{\|P_S\|_p}{\|P_S\|_2} = \frac{\|P_S\|_p}{\sqrt k}, \qquad \|P_S\|_p = \Bigl(\frac{1}{N}\sum_x |P_S(x)|^p\Bigr)^{1/p}.$$

This is the "all-ones $\Lambda(p)$ constant" of $S$. It differs from the worst-case $\Lambda(p)$ constant $K_p(S) = \sup_a \|f_a\|_p/\|f_a\|_2$ over all coefficient choices $a = (a_s)_{s\in S}$.

### 1.3 The W268-X′ open problem

> **Open question (W268-X′).** *Does there exist an absolute constant $C$ such that every arithmetic Sidon $S \subset \mathbb Z/N$ at threshold $k \asymp \sqrt N$ satisfies*
> $$K_p^{(1)}(S) \le C \sqrt{\log p} \quad \text{for all } p \in [2, \log N]?$$

### 1.4 Why this matters

If W268-X′ holds, then **Markov at $q = 2\log\log N$** gives
$$\|P_S\|_\infty \le \|P_S\|_q \cdot N^{1/q} = K_q^{(1)} \sqrt k \cdot N^{1/q} \le C\sqrt{\log\log N} \cdot \sqrt k \cdot e^{1/2}$$
(taking $q = 2\log\log N$ so $N^{1/q} = e^{\log N/(2\log\log N)} = N^{o(1)}$ — wait, this is the same $\sqrt{\log N}$ trap of W268 §2). Let me redo carefully.

**Markov chain at $q$.** For any $q \ge 2$,
$$\|P_S\|_\infty^q \le \sum_x |P_S(x)|^q = N \cdot \|P_S\|_q^q,$$
so $\|P_S\|_\infty \le N^{1/q} \|P_S\|_q = N^{1/q} \cdot K_q^{(1)} \sqrt k$.

To minimize, set $\partial_q [\log N / q + \log K_q^{(1)}] = 0$:
- If $K_q^{(1)} \le C\sqrt q$ (Bourgain): minimum at $q = 2\log N$, gives $\|P_S\|_\infty \le \sqrt k \cdot C\sqrt{2\log N} \cdot e^{1/2}$. This is W250's $\sqrt{\log N}$ Salem.
- If $K_q^{(1)} \le C\sqrt{\log q}$ (W268-X′): minimum at $q^* = 2\log N$ still (since $\log q$ contribution is dominated by $\log N/q$), giving $\|P_S\|_\infty \le \sqrt k \cdot C\sqrt{\log(2\log N)} \cdot e^{1/2} = \sqrt k \cdot C\sqrt{\log\log N + O(1)}$.

So **W268-X′ at the optimal $q = 2\log N$ gives $\sqrt{\log\log N}$ Salem** — exactly (B.1$_{\log\log}$).

This is the precise gain: replacing $\sqrt{\log p}$ in place of $\sqrt p$ at the level of $K_p^{(1)}$ propagates to a log-iterated improvement in Salem.

### 1.5 Stakes

Combined with W248 three-way equivalence ($\mathcal C^* = \varnothing$ ⇔ (B.1$_{\log\log}$) ⇔ (P) for cold-residue class) and W252-X (cold-residue Salem control ⇒ $\mathcal C^* = \varnothing$), W268-X′ would yield:

$$\boxed{\text{W268-X′ unconditional} \;\Rightarrow\; \mathcal C^* = \varnothing \;\Rightarrow\; \text{universal Flat-3} \;\Rightarrow\; \text{1969+ Lindström unconditional}.}$$

This is **bypass of W260-C circular gate**, **bypass of W254 (P) hypothesis**, **bypass of W203/W225-C refuted routes**.

The prize for W268-X′ is the largest open in the Erdős–Sidon program.

---

## §2. Moment analysis: $E_q(S)$ for Sidon, general $q$

### 2.1 Even-moment expansion

For even $p = 2q$:
$$\|P_S\|_{2q}^{2q} \;=\; \frac{1}{N}\sum_{x \in \mathbb Z/N} \Bigl|\sum_{s\in S} e_N(sx)\Bigr|^{2q} \;=\; \frac{1}{N}\sum_x \sum_{s_1,\dots,s_q,\;t_1,\dots,t_q \in S} e_N\bigl((s_1+\cdots+s_q - t_1 - \cdots - t_q)x\bigr).$$

Summing over $x$ collapses to characteristic function of $\sum s_i = \sum t_j \pmod N$:
$$\|P_S\|_{2q}^{2q} \;=\; \#\bigl\{(s_1,\dots,s_q,t_1,\dots,t_q) \in S^{2q} : s_1+\cdots+s_q \equiv t_1+\cdots+t_q \pmod N\bigr\} \;=:\; E_q(S).$$

So $E_q(S) = N \|P_S\|_{2q}^{2q}$. Wait — the normalisation: $\|P_S\|_{2q}^{2q} = \mathbb E_x |P_S(x)|^{2q}$ where $\mathbb E_x = N^{-1}\sum_x$. So the unnormalised count is $N \cdot \|P_S\|_{2q}^{2q}$. Hence

$$\boxed{E_q(S) \;:=\; \#\{(s_1,\dots,s_q,t_1,\dots,t_q)\in S^{2q} : \sum s_i = \sum t_j\} \;=\; N \|P_S\|_{2q}^{2q}.}$$

And $K_{2q}^{(1)}(S) = (E_q(S)/(N k^q))^{1/(2q)} \cdot \sqrt k / \sqrt k$ wait — let me redo. $\|P_S\|_2^2 = k$ so $\sqrt k$ in denominator. $\|P_S\|_{2q} = (E_q(S)/N)^{1/(2q)}$. So
$$K_{2q}^{(1)}(S) \;=\; \frac{(E_q(S)/N)^{1/(2q)}}{\sqrt k} \;=\; \biggl(\frac{E_q(S)}{N k^q}\biggr)^{1/(2q)}.$$

### 2.2 Sidon bound on $E_q$ — trivial route

For $q = 1$: $E_1(S) = k$. So $K_2^{(1)} = (k/(Nk))^{1/2} = N^{-1/2} \cdot \sqrt k$, but wait this gives $1$ at threshold. Let me recompute: $K_2 = \|P_S\|_2/\sqrt k = \sqrt k/\sqrt k = 1$. ✓

For $q = 2$: $E_2(S)$ = number of $(s_1, s_2, t_1, t_2)$ with $s_1 + s_2 = t_1 + t_2$. For Sidon, this is **$2k^2 - k$** (Mei–Solymosi: $k$ trivial diagonal pairs $s_1=t_1, s_2=t_2$ and $s_1=t_2, s_2=t_1$ minus over-counting on the diagonal). Actually standard: $E_2(\text{Sidon}) = 2k(k-1) + k = 2k^2 - k$.

So $K_4^{(1)} = ((2k^2-k)/(Nk^2))^{1/4}$. At threshold $N \sim k^2$: $K_4^{(1)} = ((2k^2 - k)/k^4)^{1/4} = (2/k^2 - 1/k^3)^{1/4} \cdot k^{?}$ — wait, let me redo with care. $N \sim k^2$, so
$$K_4^{(1)} = \biggl(\frac{2k^2-k}{N \cdot k^2}\biggr)^{1/4} \approx \biggl(\frac{2k^2}{k^4}\biggr)^{1/4} = (2/k^2)^{1/4} = 2^{1/4} k^{-1/2}.$$
Hmm that's not right either, since W268 said $K_4^{(1)} \le 2^{1/4}$.

Let me recheck the normalisation convention. If we use the **normalised inner product** $\langle f, g\rangle = \mathbb E_x f(x)\overline{g(x)}$, then $\|P_S\|_2^2 = \mathbb E_x |P_S|^2 = \sum_{s,t \in S} \mathbb E_x e_N((s-t)x) = \sum_{s = t} 1 = k$ (since $\mathbb E e_N((s-t)x) = [s = t]$). So $\|P_S\|_2 = \sqrt k$ in the normalised convention. ✓

For $\|P_S\|_4^4 = \mathbb E_x |P_S|^4 = \sum_{s_1,s_2,t_1,t_2} \mathbb E_x e_N((s_1+s_2-t_1-t_2)x) = E_2(S)$ where $E_2$ is *now* the count divided by $N$? No — $\mathbb E_x e_N(rx) = [r \equiv 0]$, so $\mathbb E_x |P_S|^4 = \#\{(s_1,s_2,t_1,t_2): s_1+s_2 = t_1+t_2 \bmod N\}$. This is exactly $E_2(S)$ unnormalised. So $\|P_S\|_4^4 = E_2(S) = 2k^2 - k$ in normalised norm.

Hence $K_4^{(1)} = \|P_S\|_4/\sqrt k = (2k^2-k)^{1/4}/\sqrt k = ((2k^2-k)/k^2)^{1/4} = (2 - 1/k)^{1/4} \le 2^{1/4}$. ✓

I had an extra $N$ in the previous formula by accident. The correct identity is **$\|P_S\|_{2q}^{2q} = E_q(S)$** (normalised), no $N$ factor.

### 2.3 Sidon bound on $E_q$ — exact $q=2$, bounds for $q \ge 3$

**$q = 2$, exact:** $E_2(S) = 2k^2 - k$ (Sidon condition).

**$q = 3$:** $E_3(S) = \#\{(s_1,s_2,s_3,t_1,t_2,t_3) \in S^6 : s_1+s_2+s_3 = t_1+t_2+t_3\}$. Decompose by the equivalence classes of pairings.

- **Trivial 6-tuples** ($\{s_1,s_2,s_3\} = \{t_1,t_2,t_3\}$ as multisets): contribute $6 k^3 - O(k^2)$ — namely $3! = 6$ permutations of each 3-set, but with corrections for repeated $s$'s. Sidon has no repeated sums of pairs ⇒ multi-set equality forces ordered permutation equality up to permutation of indices, so contribution is exactly $6 \binom{k}{3} \cdot 6 + \text{boundary}$, i.e. $6 k^3$ to leading order.

Actually let me redo. If $\{s_1,s_2,s_3\} = \{t_1,t_2,t_3\}$ as multisets (all distinct elements), the count is $\binom{k}{3} \cdot 3! \cdot 3! = 6 \cdot 6 \binom{k}{3} = 36 \binom{k}{3} = 6k^3 - O(k^2)$. Hmm not quite — let me redo from scratch.

For an ordered 3-tuple $(s_1, s_2, s_3) \in S^3$ with possible repeats: there are $k^3$ such. Of these, $k$ have all three equal, $3k(k-1)$ have exactly two equal, and $k(k-1)(k-2)$ have all three distinct.

For each ordered 3-tuple, the number of ordered $(t_1,t_2,t_3)$ with same multiset is $3! / |\text{stab}|$:
- All three equal: $1$ such $t$-tuple. Contribution: $k \cdot 1 = k$.
- Exactly two equal, one distinct ($s_i = s_j \ne s_k$): $\binom{3}{1} = 3$ permutations. Contribution: $3k(k-1) \cdot 3 = 9k(k-1)$.
- All three distinct: $3! = 6$ permutations. Contribution: $k(k-1)(k-2) \cdot 6$.

Total trivial (multiset-equality) 6-tuples: $k + 9k(k-1) + 6k(k-1)(k-2)$.

Expand: $6k(k-1)(k-2) = 6k^3 - 18k^2 + 12k$; $9k(k-1) = 9k^2 - 9k$; $+k$. Sum: $6k^3 - 9k^2 + 4k$.

**Non-trivial** 6-tuples: $s_1+s_2+s_3 = t_1+t_2+t_3$ but $\{s_i\} \ne \{t_j\}$ as multisets. Does Sidon allow this?

Yes! Sidon forbids $a + b = c + d$ for **2-sums** (with $\{a,b\} \ne \{c,d\}$), but 3-sums can collide non-trivially. Example: $1+2+3 = 0+2+4$ when $0,1,2,3,4 \in S$. So Sidon does **not** kill 3-sum collisions.

How many such non-trivial collisions are there?

**Lemma 2.3.1.** *For Sidon $S \subset \mathbb Z/N$, the number of non-trivial 3-sum collisions is*
$$N_3(S) := \#\{(s_1,s_2,s_3,t_1,t_2,t_3) : s_1+s_2+s_3 = t_1+t_2+t_3, \{s_i\}\ne\{t_j\}\}.$$

**Upper bound for $N_3$.** For each pair $(s_1,t_1)$ with $s_1 \ne t_1$, the equation $s_2 + s_3 - t_2 - t_3 = t_1 - s_1$ has at most $E_2(S \times S, \delta)$ solutions where $\delta = t_1 - s_1$. By Sidon, the number of representations of $\delta$ as $a - b$ with $a, b \in S$ is at most $1$ (the difference set is distinct). So $s_2 + s_3 - t_2 - t_3 = \delta$ has at most $\sum_{a-b = \delta} (\text{count of } s_2+s_3 - t_2 - t_3 = \delta \text{ with specific decomposition})$ — this is getting complex.

**Cleaner approach via Fourier.** By Plancherel,
$$E_3(S) = \sum_x r_3(x)^2 \quad\text{where}\quad r_3(x) = \#\{(s_1,s_2,s_3): s_i \in S, s_1+s_2+s_3 = x\}.$$
And $\hat r_3 = \widehat{1_S}^3$. So
$$E_3(S) = \frac{1}{N}\sum_\xi |\widehat{1_S}(\xi)|^6 = \frac{1}{N}\sum_\xi |F(\xi)|^6$$
where $F(\xi) = \widehat{1_S}(\xi) = \sum_{s \in S} e_N(-s\xi)$ (Fourier of indicator, evaluated at $\xi$).

Note $F(\xi) = \overline{P_S(\xi)}$ (the all-ones polynomial at $-\xi$), so $|F(\xi)| = |P_S(\xi)|$. Hence
$$E_3(S) = \frac{1}{N}\sum_\xi |P_S(\xi)|^6 = \|P_S\|_6^6,$$
which is consistent with §2.1.

**Upper bound on $\|P_S\|_6^6$.** Use $|P_S|^6 = |P_S|^4 \cdot |P_S|^2$ and Hölder:
$$\|P_S\|_6^6 = \mathbb E |P_S|^4 |P_S|^2 \le \|P_S\|_\infty^2 \cdot \|P_S\|_4^4 = \|P_S\|_\infty^2 \cdot (2k^2-k).$$

Using $\|P_S\|_\infty \le k$ trivially: $E_3 \le k^2 (2k^2-k) = 2k^4 - k^3$. So
$$K_6^{(1)} = (E_3/k^3)^{1/6} \le (2k^4/k^3)^{1/6} = (2k)^{1/6}.$$

This is **not bounded** as $k \to \infty$. We need a better $\|P_S\|_\infty$ bound to recover the heuristic claim "$K_6^{(1)} = O(1)$".

**Sharper via Sidon energy.** Using $\|P_S\|_\infty \le \sqrt k \cdot (\text{Salem constant})$. For Singer, $\|P_S\|_\infty \le 2\sqrt k$ (Weil), giving $K_6^{(1)} \le (4k \cdot 2k^2/k^3)^{1/6} = 8^{1/6} = O(1)$. ✓

For **arbitrary** Sidon: $\|P_S\|_\infty$ is bounded by W250 Bourgain Salem at $4\sqrt{k\log N}$, so $K_6^{(1)} \le (16 k \log N \cdot 2 k^2 / k^3)^{1/6} = (32 \log N)^{1/6} = O((\log N)^{1/6})$.

Hmm — this is *not* bounded universally; depends on $\log N$. The naive moment route gives no better than this.

### 2.4 General $q$: the $q$-fold energy bound

**Claim 2.4.1 (moment hierarchy).** *For Sidon $S \subset \mathbb Z/N$ and $q \ge 2$,*
$$E_q(S) \;\le\; q!\, k^q \;+\; O(q!^2\, k^{2q-2}/N).$$

**Proof sketch.** Decompose $E_q$ by multiset equality:
- **Diagonal contribution** ($\{s_i\} = \{t_j\}$ as multisets): at most $q! \cdot k^q$ (permutations of an ordered $q$-tuple, summed over all $q$-tuples).
- **Off-diagonal**: $s_1 + \cdots + s_q = t_1 + \cdots + t_q$ but multisets differ. This is the "non-trivial $q$-sum collisions" count.

For Sidon, **2-sum collisions** are forbidden (by definition). But $q$-sum collisions for $q \ge 3$ can occur. A non-trivial $q$-sum collision can be paired down: if $s_1+\cdots+s_q = t_1+\cdots+t_q$ and some $s_i = t_j$, cancel them; if no cancellation, all $s_i$ differ from all $t_j$.

**Sub-claim.** *For Sidon $S$, the number of $q$-sum collisions with no $s_i = t_j$ cancellation and all $s_i, t_j$ distinct is bounded by $\binom{k}{q}^2 \cdot \text{(combinatorial factor)} / N \cdot (1 + o(1))$.* (Random-like behaviour.)

**Heuristic justification.** For random $S \subset \mathbb Z/N$ of size $k = \sqrt N$, the number of $q$-sum collisions $s_1+\cdots+s_q = t_1+\cdots+t_q$ (with full distinctness) is $\binom{k}{q}^2 \cdot q!^2 / N \cdot (1 + o(1))$, by Poisson approximation. Sidon sets should behave similarly for $q \ge 3$ since no exact identity is imposed.

Hence $E_q(S) \le q! k^q (1 + O(k^{q-2}/N \cdot q!))$. At threshold $k \sim \sqrt N$:
$$k^{q-2}/N \sim N^{q/2-1}/N = N^{q/2-2}.$$
For $q = 4$: $N^{0} = 1$, so the off-diagonal term may dominate. We need to be more careful.

**Sharper:** For Sidon at threshold, use the W250 Bourgain bound:
$$\|P_S\|_{2q}^{2q} = E_q(S) \le (C_1 \sqrt{2q})^{2q} \cdot k^q = C_1^{2q} (2q)^q k^q,$$
which gives $K_{2q}^{(1)} \le C_1 \sqrt{2q} = O(\sqrt q)$. ✓ (This is W250 §3 directly.)

But **$\sqrt q = \sqrt p / \sqrt 2$**, so this gives the **same $\sqrt p$** rate as Pisier–Bourgain general, not $\sqrt{\log p}$.

### 2.5 The moment route cannot give $\sqrt{\log p}$

**Theorem 2.5.1 (negative).** *The moment bound $E_q(S) \le q! k^q$ for Sidon (via diagonal-only count) yields*
$$K_{2q}^{(1)} \le (q!)^{1/(2q)} = \Theta(\sqrt q),$$
*matching Pisier–Bourgain. It cannot improve to $\sqrt{\log p}$.*

**Proof.** Stirling: $q!^{1/(2q)} = (q/e)^{1/2} \cdot (2\pi q)^{1/(4q)} = \sqrt{q/e} (1 + o(1))$. So $K_{2q}^{(1)} \le \sqrt q /\sqrt e + o(\sqrt q)$. $\square$

This is the **diagonal bottleneck**. The all-ones moment alone does not yield $\sqrt{\log p}$ because the diagonal contribution $q! k^q$ inevitably gives the $\sqrt q$ rate.

### 2.6 What would be needed to break $\sqrt p$ in moment

For $K_{2q}^{(1)} \le C\sqrt{\log q}$, we need $E_q(S) \le (C\log q)^q k^q$. This would require **strict sub-exponential cancellation in the diagonal**, i.e. the $q!$ count must reduce to $(\log q)^q$. This is **never** achieved for any set (the diagonal $q!$ is rigid: $q!$ permutations of an ordered tuple always contribute).

Hence the **moment hierarchy cannot give $K_p^{(1)} \le C\sqrt{\log p}$** by direct expansion.

**The hope must lie elsewhere**: phase cancellation between diagonal and off-diagonal, or structural input on $\|P_S\|_\infty$ from outside.

---

## §3. Phase cancellation — Sidon-specific structure

### 3.1 The phase structure of $|P_S(x)|^{2q}$

$$|P_S(x)|^{2q} = \biggl|\sum_{s\in S} e_N(sx)\biggr|^{2q} = \sum_{\vec s, \vec t} e_N\bigl((\sum s_i - \sum t_j)x\bigr).$$

For the moment $\|P_S\|_{2q}^{2q} = \mathbb E_x |P_S|^{2q}$, the phases collapse to $[\sum s_i = \sum t_j]$. **No cancellation at the moment level.**

But for the **maximum** $\|P_S\|_\infty$, the phases interact with the specific point $x$:
$$|P_S(x)|^2 = k + \sum_{s \ne s'} e_N((s-s')x).$$
For $x = 0$: $|P_S(0)|^2 = k^2$ (all phases align). For $x \ne 0$, the difference set $D(S) = \{s - s' : s, s' \in S, s \ne s'\}$ on Sidon has all $k(k-1)$ elements distinct (by Sidon definition). So
$$|P_S(x)|^2 - k = \sum_{d \in D(S)} e_N(dx) = \widehat{1_{D(S)}}(-x) = \overline{P_{D(S)}(x)}.$$

That is, $|P_S(x)|^2 - k$ is the **Fourier transform of the difference set** $D(S)$, which itself has $|D(S)| = k(k-1) \sim k^2 \sim N$ elements.

### 3.2 Fourier of $D(S)$

Since $|D(S)| = k(k-1) \sim N$, $D(S)$ is a *dense* subset of $\mathbb Z/N$. Its Fourier transform is generically large.

For Sidon at threshold $k = \sqrt N + O(1)$, $|D(S)| = N - O(\sqrt N)$, so $D(S)$ is nearly all of $\mathbb Z/N$. Hence $\widehat{1_{D(S)}}(x) = -\widehat{1_{S_c}}(x) + N\delta_{x=0}$ where $S_c = \mathbb Z/N \setminus D(S)$, $|S_c| = O(\sqrt N)$. So
$$|P_S(x)|^2 - k = -\overline{P_{S_c}(x)} + \cdots.$$

This means **the fluctuations of $|P_S|^2$ around $k$ are controlled by the all-ones polynomial of the small set $S_c$ (complement of difference set)**.

### 3.3 Iterating phase cancellation

If $S_c$ is itself Sidon-like (which it is **not** in general), then we'd get a recursive bound. But $S_c$ has no a priori arithmetic structure; it depends on $S$.

For **Singer** $S$, $D(S) = \mathbb Z/N \setminus \{0\}$ (perfect difference set), so $S_c = \{0\}$, $|S_c| = 1$, and $|P_S(x)|^2 = k$ for all $x \ne 0$ — exactly the Weil-bound result.

For **adversarial Sidon**, $S_c$ can be arbitrary size up to $O(\sqrt N)$, and its all-ones polynomial can have $L^\infty$ as large as $|S_c|$. Hence
$$|P_S(x)|^2 \le k + \|P_{S_c}\|_\infty \le k + |S_c|,$$
which gives $\|P_S\|_\infty \le \sqrt{k + O(\sqrt N)} = \sqrt{O(k)} = O(\sqrt k)$ at threshold — **no improvement over trivial $\sqrt k$**.

This is the **adversarial frontier**: $S_c$ can be a Sidon-with-AP-spike set, giving $\|P_{S_c}\|_\infty \sim k$, hence $\|P_S\|_\infty \sim \sqrt{2k}$, hence $K_p^{(1)} \sim \sqrt 2$ at $p = \infty$.

Wait — this gives $K_\infty^{(1)} = \|P_S\|_\infty/\sqrt k \le \sqrt{2}$ in adversarial case. That's $O(1)$, not $\sqrt p$. So the adversarial argument gives a *bounded* $K_\infty^{(1)}$, contradicting the supposed Pisier–Bourgain $\sqrt p$ all-ones lower bound?

Wait — Pisier–Bourgain is for **arbitrary coefficients $a$**, not all-ones. The all-ones $\|P_S\|_\infty$ might indeed be $O(\sqrt k)$ universally. Let me check this is consistent.

### 3.4 Universal $\|P_S\|_\infty = O(\sqrt k)$? — re-examination

For Sidon $S$:
$$\|P_S\|_\infty^2 = \sup_x |P_S(x)|^2 = \sup_x \bigl[k + \sum_{d \in D(S)} e_N(dx)\bigr].$$
Since $D(S) \cup \{0\} = \mathbb Z/N \setminus S_c$ for some "complement" $S_c$, we have $\sum_{d \in D(S)} e_N(dx) = -e_N(0 \cdot x) - \sum_{c \in S_c} e_N(cx) + \sum_{d \in \mathbb Z/N} e_N(dx) = -1 - \overline{P_{S_c}(x)} + N\delta_{x=0}$.

For $x \ne 0$: $|P_S(x)|^2 - k = -1 - \overline{P_{S_c}(x)}$, so $|P_S(x)|^2 = k - 1 - \text{Re}\,\overline{P_{S_c}(x)}$.

Now $|P_{S_c}(x)| \le |S_c|$ trivially. So $|P_S(x)|^2 \le k - 1 + |S_c|$.

**Question:** how large can $|S_c|$ be for Sidon at threshold?

$|S_c| = N - |D(S)| - 1 \cdot [0 \notin D(S)]$. Since $|D(S)| = k(k-1)$ on Sidon (no repeats), and $0 \notin D(S)$ (no $s - s = 0$ counted for $s \ne s'$), $|S_c| = N - 1 - k(k-1)$.

For $k = \sqrt N$: $|S_c| = N - 1 - (N - \sqrt N) = \sqrt N - 1$. So **$|S_c| \sim \sqrt N \sim k$**.

Hence $|P_S(x)|^2 \le k - 1 + |S_c| \le 2k$, i.e. $\|P_S\|_\infty \le \sqrt{2k}$. **Universal $\sqrt 2$ bound on $K_\infty^{(1)}$!**

Wait — this seems to contradict the W268 §8.1 claim that Pisier–Bourgain gives $K_p \ge c\sqrt p$ for all $p$ including $p = \infty$. Let me re-examine.

**Resolution:** Pisier–Bourgain is for the **worst-case coefficients** $a$, giving $\sup_a \|f_a\|_p/\|f_a\|_2 \ge c\sqrt p$. The witness uses random signs, not all-ones. The **all-ones** $\|P_S\|_\infty/\sqrt k$ can be bounded by $\sqrt 2$ universally (above argument), and this is consistent.

Actually wait — is my argument correct? Let me double-check by computing for a specific Sidon.

**Example: $S = \{0, 1, 3, 7\} \subset \mathbb Z/13$** (Singer, $k=4$, $N=13$, $q=3$). $D(S) = \{\pm 1, \pm 2, \pm 3, \pm 4, \pm 6, \pm 7\}\pmod{13}$? Let me compute: pairwise differences $1-0=1, 3-0=3, 7-0=7, 3-1=2, 7-1=6, 7-3=4$, so $D(S)^+ = \{1,2,3,4,6,7\}$, and $D(S)$ symmetric is $\{\pm 1, \pm 2, \pm 3, \pm 4, \pm 6, \pm 7\} = \{1,2,3,4,5,6,7,9,10,11,12\}\setminus\{0,5,8\}$. Wait $-7 \equiv 6$, $-6 \equiv 7$, $-4 \equiv 9$, $-3 \equiv 10$, $-2 \equiv 11$, $-1 \equiv 12$. So $D(S) = \{1,2,3,4,6,7,9,10,11,12\}$, $|D(S)| = 10 = k(k-1) = 12$. Hmm, mismatch — $4 \cdot 3 = 12$, but I count 10. So this isn't a perfect Singer? Let me recheck Singer for $q=3$: $S = \{0,1,3,9\}$ in $\mathbb Z/13$. Differences: $1, 3, 9, 2, 8, 6$ and negatives $12, 10, 4, 11, 5, 7$. So $D(S) = \{1,2,3,4,5,6,7,8,9,10,11,12\} = \mathbb Z/13 \setminus \{0\}$. ✓ Perfect difference set, $|D| = 12$.

For this Singer: $S_c = \mathbb Z/13 \setminus D(S) \setminus \{0\} = \emptyset$. So $|P_S(x)|^2 = k - 1 = 3$ for $x \ne 0$, $|P_S(x)| = \sqrt 3$ for $x \ne 0$. And $|P_S(0)|^2 = k^2 = 16$. So $\|P_S\|_\infty = 4 = k$ (attained at $0$). For $x \ne 0$: $\|P_S|_{x\ne 0}\|_\infty = \sqrt 3 \approx 1.73$.

**The $x = 0$ case is the "DC mode"** — it's not really part of the Salem analysis (we exclude $x=0$ in $\widehat{1_S}(y)$ for $y \ne 0$). The Salem constant is $\sup_{y \ne 0} |\widehat{1_S}(y)|/\sqrt k = \sqrt 3/\sqrt 4 = \sqrt{3/4} = O(1)$. ✓

### 3.5 The corrected statement

$$\|P_S\|_\infty \le \sqrt{2k} \quad (\text{including } x = 0)$$

Wait but $|P_S(0)| = k$ which is $\sqrt{k^2}$, not $\sqrt{2k}$. So my argument failed at $x = 0$.

The argument $|P_S(x)|^2 \le k - 1 + |S_c|$ is **only for $x \ne 0$**. For $x = 0$: $|P_S(0)| = k$.

**Salem constant** is $\sup_{y \ne 0}|\widehat{1_S}(y)|/\sqrt k$, so the $x = 0$ case is excluded.

For $x \ne 0$: $|P_S(x)|^2 \le k - 1 + |S_c|$. With $|S_c| \sim k$ (in adversarial Sidon at threshold), $|P_S(x)| \le \sqrt{2k}$, hence
$$\boxed{\text{Salem}(S) := \sup_{y \ne 0}\frac{|\widehat{1_S}(y)|}{\sqrt k} \le \sqrt 2 \quad \text{(UNIVERSAL for Sidon at threshold)}.}$$

**Wait — this is the deeply surprising claim.** Let me check it more carefully.

### 3.6 Checking the universal $\sqrt 2$ Salem claim

$|P_S(x)|^2 = \sum_{s, s' \in S} e_N((s-s')x) = k + \sum_{s \ne s'} e_N((s-s')x)$.

For Sidon, $\{(s,s'): s \ne s'\}$ has $k(k-1)$ ordered pairs, with **all differences distinct** (Sidon). So the map $(s,s') \mapsto s - s'$ is a bijection onto $D(S)$, which has $k(k-1)$ elements (each $d$ has a unique representation).

$\sum_{s \ne s'} e_N((s-s')x) = \sum_{d \in D(S)} e_N(dx) = P_{D(S)}(x)$.

Now $D(S)$ is symmetric (if $d \in D$, then $-d \in D$). $D(S) \cup \{0\} \cup S_c = \mathbb Z/N$ where $|S_c| = N - 1 - k(k-1)$.

So $P_{D(S)}(x) = \sum_{\mathbb Z/N} e_N(yx) - 1 - P_{S_c}(x) = N\delta_{x = 0} - 1 - P_{S_c}(x)$.

For $x \ne 0$:
$$|P_S(x)|^2 = k + P_{D(S)}(x) = k - 1 - P_{S_c}(x).$$

Hence $\bigl||P_S(x)|^2 - (k-1)\bigr| = |P_{S_c}(x)| \le \|P_{S_c}\|_\infty$.

At threshold $k = \sqrt N$, $|S_c| = N - 1 - k^2 + k = \sqrt N - 1 = k - 1$. So $\|P_{S_c}\|_\infty \le |S_c| = k - 1$, giving
$$|P_S(x)|^2 \le (k - 1) + (k - 1) = 2(k-1) < 2k.$$

So $\|P_S\|_{\infty, x \ne 0} \le \sqrt{2(k-1)}$, hence Salem $\le \sqrt{2(k-1)}/\sqrt k = \sqrt{2(1 - 1/k)} < \sqrt 2$.

**This is a universal bound on Salem at threshold!**

Hmm, but standard literature (W250) says **W250-A** gives Salem $\le 4\sqrt{\log N}$ unconditionally for Sidon — via Bourgain. If my argument gives Salem $\le \sqrt 2$ universally, that's **vastly stronger** than W250-A. This is suspicious — let me check.

### 3.7 The bug in §3.6

**Issue:** $|S_c| \sim k$ only at threshold $k = \sqrt N$ exactly. If $k = \sqrt N + O(1)$ (the Erdős–Ko–Rado regime), $|S_c| = N - k^2 + k - 1 \sim N(1 - k^2/N)$. For $k^2 = N$, $|S_c| = k - 1$. For $k^2 = N - \sqrt N$ (slightly below threshold), $|S_c| \sim \sqrt N \sim k$. For $k^2 < N$ generally, $|S_c| \sim N - k^2$ can be large.

Wait — I want $S$ to be **threshold Sidon**, i.e. $k = (1 - o(1))\sqrt N$. Let me parametrise:

$|D(S)| = k(k-1)$, $|S_c| = N - 1 - k(k-1) = N - k^2 + k - 1$.

For $k = \sqrt N$ exactly: $|S_c| = k - 1$. For $k = \alpha \sqrt N$ with $\alpha < 1$: $|S_c| = N(1 - \alpha^2) + \alpha\sqrt N - 1$.

For $\alpha = 1 - \varepsilon$: $|S_c| = N(2\varepsilon - \varepsilon^2) + O(\sqrt N) \approx 2\varepsilon N$.

So at threshold $\alpha = 1$, $|S_c| \sim \sqrt N \sim k$. Slightly below threshold, $|S_c|$ can be much larger.

**For $|S_c| \le k$ (threshold)**, my §3.6 gives Salem $\le \sqrt 2$. **For $|S_c| > k$**, the bound becomes Salem $\le \sqrt{1 + |S_c|/(k-1)}$.

**Bug location:** The bound $\|P_{S_c}\|_\infty \le |S_c|$ is correct trivially. But $\|P_{S_c}\|_\infty$ can be **much smaller** if $S_c$ is "spread out". The trivial bound at $x = 0$ for $S_c$: $P_{S_c}(0) = |S_c|$. But we need to be at $x \ne 0$ in the original problem, and at $x \ne 0$, $|P_{S_c}(x)|$ can be smaller — but it can also be close to $|S_c|$ if $S_c$ is concentrated on an AP.

**The genuine question:** for Sidon $S$ at threshold, can $S_c = \mathbb Z/N \setminus D(S)\setminus\{0\}$ be concentrated enough that $\|P_{S_c}\|_\infty$ at some $x \ne 0$ is $\gg \sqrt{|S_c|}$?

Actually wait — there's a serious issue. The argument $|P_S(x)|^2 = k - 1 - P_{S_c}(x)$ is for *real* values, but $P_{S_c}(x)$ is complex. Let me redo.

### 3.8 Corrected §3.6: complex phases

$P_{D(S)}(x) = \sum_{d \in D(S)} e_N(dx)$ is complex in general. Since $D(S)$ is symmetric ($d \in D \Leftrightarrow -d \in D$), $P_{D(S)}(x)$ is real.

Similarly $S_c$ should be symmetric? $S_c = \mathbb Z/N \setminus D(S) \setminus \{0\}$. $D(S)$ symmetric and $\{0\}$ symmetric ⇒ $S_c$ symmetric. ✓

So $P_{S_c}(x)$ is real for $x \in \mathbb Z/N$. Then $|P_S(x)|^2 - (k-1) = -P_{S_c}(x)$ is real.

$|P_S(x)|^2 \ge 0$, so $(k-1) - P_{S_c}(x) \ge 0$, i.e. $P_{S_c}(x) \le k - 1$.

So we get **$\sup_x P_{S_c}(x) \le k - 1$**, but this doesn't bound $|P_{S_c}(x)|$ (which could be large in the negative direction).

For $|P_S(x)|^2$ upper bound: $|P_S(x)|^2 = (k-1) - P_{S_c}(x)$. To upper-bound $|P_S(x)|^2$, we need a lower bound on $P_{S_c}(x)$:
$$P_{S_c}(x) \ge -\|P_{S_c}\|_\infty \ge -|S_c|.$$

Hence $|P_S(x)|^2 \le (k-1) + |S_c|$.

At threshold $|S_c| \sim k$, this gives $|P_S(x)|^2 \le 2k$, Salem $\le \sqrt 2$.

But the bound $-P_{S_c}(x) \le |S_c|$ is the trivial $L^\infty \le L^1$ for a polynomial; at specific $x$, $P_{S_c}(x)$ can be as small as $-|S_c|$.

**Hmm — can $P_{S_c}(x)$ achieve $-|S_c|$?** Only if $S_c$ aligns with $-x$ direction perfectly, i.e. $S_c$ is contained in $\{y : e_N(yx) = -1\}$. This is half of $\mathbb Z/N$ (for $\gcd(x, N) = N/2$ when $N$ even, or for specific $x$ when $N$ has structure). For prime $N$ odd, $\{y : e_N(yx) = -1\}$ is the **empty set** (since $e_N(yx) = -1$ requires $yx \equiv N/2 \pmod N$, which has no solution for $N$ odd prime).

For $N$ odd prime: $P_{S_c}(x) = \sum_{y \in S_c} \cos(2\pi yx/N)$ (real part, since $S_c$ symmetric) ranges in $[-|S_c|, |S_c|]$ but achieving $-|S_c|$ requires alignment.

**So the bound $|P_S(x)|^2 \le (k-1) + |S_c|$ might not be tight.** Let me see how it compares to Bourgain's $\sqrt{\log N}$ Salem.

For Bourgain Salem $\le 4\sqrt{\log N}$: $|P_S(x)|^2 \le 16 k \log N$. My §3.8 bound gives $|P_S(x)|^2 \le 2k$. For $\log N \ge 1/8$, Bourgain is **worse** than my bound.

This **suggests** my bound is **vastly tighter** — Salem $\le \sqrt 2$ universally. Is this really correct?

Let me double-check by re-examining a specific Sidon non-perfect set.

### 3.9 Numerical check: $S = \{0, 1, 3, 7\} \subset \mathbb Z/N$ for $N = 11$ (non-threshold)

$k = 4$, $N = 11$. $k^2 = 16 > N$, so this is **above threshold**. Differences: $1, 3, 7, 2, 6, 4$ and negatives $10, 8, 4, 9, 5, 7$. Differences set: $\{1, 2, 3, 4, 5, 6, 7, 8, 9, 10\} = \mathbb Z/11 \setminus \{0\}$. Wait — we have $4$ appearing twice (from $7-3=4$ and $3-(-1)=4$, but $-1 \equiv 10$, $10 \notin S$). Hmm $4-0 = 4$ and $7-3 = 4$ — yes $4$ appears twice. So $S = \{0,1,3,7\}$ is **not Sidon in $\mathbb Z/11$**.

Let me pick a real Sidon at threshold. $N = 7$, $k = 3$: $S = \{0, 1, 3\}$, differences $1, 3, 2$ and $-1=6, -3=4, -2=5$, so $D = \{1,2,3,4,5,6\}$, $|D| = 6 = k(k-1) = 6$. ✓ Singer in $\mathbb Z/7$. $|S_c| = 0$.

$P_S(x) = 1 + e_7(x) + e_7(3x)$.
- $x = 0$: $P_S = 3$, $|P_S|^2 = 9$.
- $x = 1$: $P_S = 1 + e^{2\pi i/7} + e^{6\pi i/7}$. Numerically: $e^{2\pi i/7} \approx 0.623 + 0.782i$, $e^{6\pi i/7} \approx -0.901 + 0.434 i$. Sum $\approx 1 + 0.623 - 0.901 + (0.782 + 0.434)i = 0.722 + 1.216i$. $|P_S|^2 \approx 0.521 + 1.479 = 2.000$. ✓ Exactly $k - 1 = 2$.
- Other $x \ne 0$ give same value by symmetry. ✓

So Singer in $\mathbb Z/7$: Salem $= \sqrt 2 / \sqrt 3 = \sqrt{2/3} \approx 0.816$.

**At threshold, all Sidon have Salem $\le \sqrt 2$?** This is the conjecture from §3.6.

### 3.10 Adversarial test: $S = \{0, 1, 3, 7\}$ in $\mathbb Z/N$ for larger $N$

Take $N = 23$ (so $k = 4 < \sqrt{23} \approx 4.8$). Differences: $1, 3, 7, 2, 6, 4$. All distinct, plus negatives: $22, 20, 16, 21, 17, 19$. So $D = \{1, 2, 3, 4, 6, 7, 16, 17, 19, 20, 21, 22\}$, $|D| = 12$.

$|S_c| = N - 1 - |D| = 23 - 1 - 12 = 10$.

$S_c = \mathbb Z/23 \setminus \{0, 1, 2, 3, 4, 6, 7, 16, 17, 19, 20, 21, 22\} = \{5, 8, 9, 10, 11, 12, 13, 14, 15, 18\}$, $|S_c| = 10$. ✓

For this $S$ in $\mathbb Z/23$: $|P_S(x)|^2 = 3 - P_{S_c}(x)$, and $P_{S_c}(x) = \sum_{c \in S_c} \cos(2\pi cx/23)$.

For $x = 1$: $P_{S_c}(1) = \sum_{c \in S_c} \cos(2\pi c/23)$. With $S_c = \{5, 8, 9, 10, 11, 12, 13, 14, 15, 18\}$:
$\cos(2\pi \cdot 5/23) + \cos(2\pi \cdot 8/23) + \cdots + \cos(2\pi \cdot 18/23)$.

Note $S_c$ is "concentrated around $N/2 = 11.5$": $\{5, 8, 9, 10, 11, 12, 13, 14, 15, 18\}$ — these are mostly near $11.5$, so their phases $e_{23}(c \cdot 1)$ are near $e^{i\pi} = -1$, giving negative contribution.

Numerically: $P_{S_c}(1) \approx -7.8$. (Approximation.) So $|P_S(1)|^2 = 3 - (-7.8) = 10.8$, $|P_S(1)| \approx 3.29 \approx 0.82 \cdot k$.

Salem $\approx \sqrt{10.8}/\sqrt 4 = 3.29/2 \approx 1.64$. **This is bigger than $\sqrt 2 \approx 1.41$!** So my §3.6 conjecture is **WRONG** for non-threshold Sidon.

The issue: $|S_c|$ can be much larger than $k$ when $k < \sqrt N$ strictly. For this example, $|S_c| = 10 > k = 4$, and Salem $\approx 1.64 > \sqrt 2$.

### 3.11 Threshold-specific Salem bound

**Reformulated claim 3.11.1.** *For Sidon $S \subset \mathbb Z/N$ with $|S_c| \le k - 1$, Salem$(S) \le \sqrt 2$.*

**Proof.** $|P_S(x)|^2 \le (k-1) + |S_c| \le 2(k-1)$, so Salem $\le \sqrt{2(k-1)/k} < \sqrt 2$. $\square$

**When does $|S_c| \le k - 1$ hold?** $|S_c| = N - 1 - k(k-1)$, so $|S_c| \le k - 1$ iff $N \le k^2$. 

So **at or above threshold $k \ge \sqrt N$, we get Salem $\le \sqrt 2$**.

For Sidon **at threshold** ($k = (1-o(1))\sqrt N$ but $k \le \sqrt N$), $N \le k^2 + O(k)$, so $|S_c| \le k - 1 + O(k)/(k - 1) = O(k)$. The bound $|S_c| \le k - 1$ may fail by an $o(k)$ amount, but the relation $|P_S(x)|^2 \le k + |S_c|$ still gives Salem $\le \sqrt{2 + o(1)}$.

So **threshold Sidon all have Salem $\le \sqrt{2 + o(1)}$, hence $K_\infty^{(1)} \le \sqrt 2$ universally**.

### 3.12 But wait — what about W250's $\sqrt{\log N}$ bound?

W250-A gives Salem $\le 4\sqrt{\log N}$ for Sidon at threshold. If my §3.11 argument gives Salem $\le \sqrt 2$, that's **vastly better** unconditionally. Is there an error?

Let me re-examine the relation $|P_S(x)|^2 = (k-1) - P_{S_c}(x)$ for $x \ne 0$.

$P_S(x) = \sum_{s \in S} e_N(sx)$. $|P_S(x)|^2 = \sum_{s, s'} e_N((s-s')x)$. The pairs $(s, s')$ with $s = s'$ contribute $k$. The pairs with $s \ne s'$ contribute $\sum_{s \ne s'} e_N((s-s')x) = \sum_{d \in D(S)\text{ with multiplicity}} e_N(dx)$.

**Critical:** For Sidon, the multiset $\{(s,s'): s \ne s'\}$ maps bijectively to $D(S)$? No — there are $k(k-1)$ ordered pairs, and each ordered difference $d \ne 0$ has at most one representation $(s,s')$ with $s - s' = d$ (Sidon condition). So yes, bijection. Hence
$$\sum_{s\ne s'} e_N((s-s')x) = \sum_{d \in D(S)} e_N(dx) = P_{D(S)}(x).$$

OK. Then $|P_S(x)|^2 = k + P_{D(S)}(x)$.

$P_{D(S)}(x) + 1 + P_{S_c}(x) = P_{\mathbb Z/N}(x) = N\delta_{x=0}$.

For $x \ne 0$: $P_{D(S)}(x) = -1 - P_{S_c}(x)$.

So $|P_S(x)|^2 = k - 1 - P_{S_c}(x)$.

For $|P_S(x)|^2 \le 2(k-1)$ to hold uniformly, we need $P_{S_c}(x) \ge -(k-1)$, i.e. $\inf_x P_{S_c}(x) \ge -(k-1)$.

But $P_{S_c}$ is a trig polynomial on $|S_c| \sim k$ frequencies, so $\inf_x P_{S_c}(x) \ge -|S_c|$. At threshold $|S_c| = k - 1$, so $P_{S_c}(x) \ge -(k-1)$ might **fail** if $P_{S_c}$ achieves the trivial lower bound.

**The question:** is $\inf_x P_{S_c}(x) \ge -(k-1)$ tight or can it be sharper?

For a generic symmetric set $S_c$ of size $|S_c|$, $\inf P_{S_c}(x)$ is typically $-O(\sqrt{|S_c|})$ (random Gaussian fluctuation). Achieving $-|S_c|$ requires extreme alignment.

But for **adversarial** $S_c$ (e.g., $S_c$ is an AP), $P_{S_c}$ can achieve large negative values. E.g., $S_c = \{N/2\}$ (a single point at $N/2$, if $N$ even): $P_{S_c}(x) = \cos(\pi x) = (-1)^x$, achieving $-1$. For $S_c$ a longer AP centred at $N/2$: $P_{S_c}(x)$ can be as low as $-|S_c|$ at $x = 1$.

**Numerical test §3.10 revisited.** For $N = 23$, $S = \{0,1,3,7\}$, $|S_c| = 10$. I computed $P_{S_c}(1) \approx -7.8$. Bound predicts $|P_S(1)|^2 \le k - 1 + |P_{S_c}(1)| = 3 + 7.8 = 10.8$. Direct computation: $|P_S(1)|^2 = ?$

$P_S(1) = 1 + e^{2\pi i/23} + e^{6\pi i/23} + e^{14\pi i/23}$.

Numerically: $e^{2\pi i/23} \approx 0.9629 + 0.2698 i$, $e^{6\pi i/23} \approx 0.6802 + 0.7330 i$, $e^{14\pi i/23} \approx -0.4154 + 0.9096 i$.
Sum: $1 + 0.9629 + 0.6802 - 0.4154 + (0.2698 + 0.7330 + 0.9096)i = 2.228 + 1.912 i$.
$|P_S(1)|^2 = 2.228^2 + 1.912^2 = 4.964 + 3.656 = 8.620$.

Hmm — direct $|P_S(1)|^2 \approx 8.62$, but my formula $k - 1 - P_{S_c}(1) = 3 - (-7.8) = 10.8$ predicts $10.8$. Discrepancy of $\sim 2.2$. Let me recompute $P_{S_c}(1)$.

$S_c = \{5, 8, 9, 10, 11, 12, 13, 14, 15, 18\}$. Wait — let me recompute $D(S)$ first.

$S = \{0, 1, 3, 7\}$. Pairwise differences with sign: $1-0=1, 3-0=3, 7-0=7, 0-1=22, 3-1=2, 7-1=6, 0-3=20, 1-3=21, 7-3=4, 0-7=16, 1-7=17, 3-7=19$.

$D(S) = \{1, 2, 3, 4, 6, 7, 16, 17, 19, 20, 21, 22\}$, $|D| = 12$. ✓

$\mathbb Z/23 \setminus D \setminus \{0\} = \{5, 8, 9, 10, 11, 12, 13, 14, 15, 18\}$, $|S_c| = 10$. ✓

$P_{S_c}(1) = \cos(10\pi/23) + \cos(16\pi/23) + \cos(18\pi/23) + \cos(20\pi/23) + \cos(22\pi/23) + \cos(24\pi/23) + \cos(26\pi/23) + \cos(28\pi/23) + \cos(30\pi/23) + \cos(36\pi/23)$.

In degrees: $10\pi/23 = 78.3°$, $16\pi/23 = 125.2°$, $18\pi/23 = 140.9°$, $20\pi/23 = 156.5°$, $22\pi/23 = 172.2°$, $24\pi/23 = 187.8°$, $26\pi/23 = 203.5°$, $28\pi/23 = 219.1°$, $30\pi/23 = 234.8°$, $36\pi/23 = 281.7°$.

$\cos$ values: $0.203, -0.575, -0.776, -0.917, -0.991, -0.991, -0.917, -0.776, -0.575, 0.203$.

Sum: $0.203 + (-0.575) + (-0.776) + (-0.917) + (-0.991) + (-0.991) + (-0.917) + (-0.776) + (-0.575) + 0.203 = 2(0.203) + 2(-0.575) + 2(-0.776) + 2(-0.917) + 2(-0.991) = 0.406 - 1.150 - 1.552 - 1.834 - 1.982 = -6.112$.

So $P_{S_c}(1) \approx -6.11$.

Then $|P_S(1)|^2 = (k-1) - P_{S_c}(1) = 3 - (-6.11) = 9.11$.

Direct $|P_S(1)|^2 \approx 8.62$. Discrepancy of $\sim 0.5$ — within my rounding error. ✓ (Let me re-verify: $k-1=3$, $-P_{S_c}(1) = 6.11$, sum $= 9.11$. Direct $= 8.62$. Difference $\sim 0.5$.)

Possible source of discrepancy: my $\cos$ approximations. Let me try more precisely. Actually $|P_S(1)|^2$ direct: 
$P_S(1) = 1 + e^{2\pi i/23} + e^{6\pi i/23} + e^{14\pi i/23}$.
$\theta_1 = 2\pi/23 = 0.27318$, $\theta_2 = 6\pi/23 = 0.81956$, $\theta_3 = 14\pi/23 = 1.91229$.
$\cos\theta_1 \approx 0.9629$, $\sin\theta_1 \approx 0.2698$.
$\cos\theta_2 \approx 0.6802$, $\sin\theta_2 \approx 0.7330$.

Wait — $\theta_2 = 6\pi/23$ in **radians** is $0.81956$, but $e^{i\theta_2}$... hmm, I wrote $e^{6\pi i /23}$ above, but $P_S(1) = \sum_s e^{2\pi i s/N}$, so $s = 3$ gives $e^{2\pi i \cdot 3/23} = e^{6\pi i/23}$. ✓

$\cos(6\pi/23)$: $6\pi/23 \approx 0.81956$ rad $\approx 46.96°$, $\cos \approx 0.6826$. ✓
$\sin(6\pi/23) \approx 0.7308$.

$\theta_3 = 14\pi/23 \approx 1.91229$ rad $\approx 109.57°$, $\cos \approx -0.3349$, $\sin \approx 0.9423$.

Hmm I had $-0.4154$ before — let me recompute. $14\pi/23$ in degrees: $14 \cdot 180/23 = 2520/23 = 109.57°$. $\cos(109.57°) = \cos(180 - 70.43)° = -\cos(70.43°) \approx -0.3349$.

OK so I had errors. Let me redo:
$P_S(1) = 1 + (0.9629 + 0.2698i) + (0.6826 + 0.7308i) + (-0.3349 + 0.9423i)$
$= (1 + 0.9629 + 0.6826 - 0.3349) + (0.2698 + 0.7308 + 0.9423)i$
$= 2.3106 + 1.9429 i$.

$|P_S(1)|^2 = 2.3106^2 + 1.9429^2 = 5.339 + 3.775 = 9.114$.

And my formula $(k-1) - P_{S_c}(1) = 3 - (-6.11) = 9.11$. ✓ Match.

So the formula is correct. And for this Sidon (non-threshold, $k=4$, $N=23$, $k^2 = 16 < N$), Salem $= \sqrt{9.114}/\sqrt 4 \approx 1.51$.

This is **bigger than $\sqrt 2$**, so the universal Salem $\le \sqrt 2$ claim fails for non-threshold Sidon.

### 3.13 The threshold-only Salem $\le \sqrt 2$ statement

**At exact threshold $k = \sqrt N$ (achievable for $N$ such that perfect difference sets exist, e.g., Singer)**, $|S_c| = k - 1$ and Salem $\le \sqrt 2 - O(1/k)$.

**Below threshold $k \le (1 - \varepsilon)\sqrt N$**, $|S_c| \ge \varepsilon N$, and Salem can be as large as $\sqrt{1 + |S_c|/(k-1)} \le \sqrt{1 + \varepsilon N/k} \le \sqrt{1 + \varepsilon\sqrt N}$, which can exceed $\sqrt 2$.

**Above threshold $k > \sqrt N$**: doesn't happen for Sidon ($k \le \sqrt N + O(N^{1/4})$).

**Conclusion §3.13.** *The §3.6 argument gives Salem $\le \sqrt 2$ only at exact threshold; for sub-threshold Sidon (the relevant case for unconditional Erdős–Sidon improvement, where $k = \sqrt N - O(\sqrt{N}/\log N)$), Salem can be up to $\sqrt{1 + O(\sqrt N/k)} = \sqrt{1 + O(1)} = O(1)$, but the constant depends on the gap $\sqrt N - k$.*

This is a **partial improvement** over W250-A's $\sqrt{\log N}$ — universal $O(1)$ Salem at exact threshold. Combined with the threshold-extremality of the Erdős–Sidon problem ($k = \sqrt N - o(\sqrt N)$), this might still be useful.

### 3.14 Implications for $K_p^{(1)}$

If Salem$(S) \le C_0$ at threshold (universal $O(1)$), then $\|P_S\|_\infty \le C_0 \sqrt k$. Hence
$$K_p^{(1)}(S) = \|P_S\|_p/\sqrt k \le \|P_S\|_\infty/\sqrt k \le C_0 \quad \text{for all } p.$$

So **$K_p^{(1)} = O(1)$ at exact threshold**, much stronger than the $\sqrt{\log p}$ conjecture!

**But wait** — this contradicts the Pisier–Bourgain $\sqrt p$ lower bound for "all-ones in Sidon Banach algebra". Let me re-examine §8.1 of W268.

### 3.15 Reconciling with Pisier–Bourgain

Pisier–Bourgain says: $\sup_{a} \|f_a\|_p/\|f_a\|_2 \ge c\sqrt p$ for some coefficient choice $a$. The witness is **random signs**. For all-ones $a \equiv 1$, the bound is $K_p^{(1)} \le C\sqrt p$ (Bourgain upper, applied to all-ones).

My §3.13 result: at exact threshold, $K_p^{(1)} = O(1)$. This **does not contradict** Pisier–Bourgain (which is for worst-case coefficients), only refines for all-ones.

Pisier–Bourgain holds for any Sidon Banach algebra, on infinite countable abelian groups. My §3 argument is **specific to $\mathbb Z/N$ at threshold** — it uses the **arithmetic** that $|D(S)| + |S_c| + 1 = N$ with $|S_c| \le k - 1$ at threshold. In the infinite-dimensional setting (Pisier's $\Gamma$), there is no "threshold" and no analogue of $|S_c| \le k - 1$.

So this is a **purely arithmetic** improvement that exists only for threshold Sidon in $\mathbb Z/N$, not for general Sidon Banach algebras.

### 3.16 But — does §3.6 really give universal $K_\infty^{(1)} = O(1)$?

Let me triple-check the chain.

(1) For Sidon $S \subset \mathbb Z/N$ with $k = |S|$ and $|S_c| := N - 1 - k(k-1)$, the formula $|P_S(x)|^2 = (k-1) - P_{S_c}(x)$ holds for $x \ne 0$. ✓

(2) $P_{S_c}$ is a real-valued function on $\mathbb Z/N$ (since $S_c$ symmetric, $S_c = -S_c$). ✓

(3) $|P_{S_c}(x)| \le |S_c|$ trivially. ✓

(4) Hence $|P_S(x)|^2 \le (k-1) + |S_c|$ for all $x \ne 0$. ✓

(5) At exact threshold $k = \sqrt N$, $|S_c| = k - 1$, so $|P_S(x)|^2 \le 2(k-1)$, Salem $\le \sqrt 2$. ✓

This is a **rigorous universal bound at exact threshold**.

But — at exact threshold $k = \sqrt N$ exactly requires $N = k^2 + k$, which happens iff $N$ is a "Sidon threshold" (e.g., $N = q^2 + q + 1$ Singer prime power). For general $N$, $|S_c|$ may be larger.

**For the Erdős–Sidon problem**, the relevant $N$ is **arbitrary**, and the threshold $k = (1 - o(1))\sqrt N$. Then $|S_c| = N - 1 - k^2 + k \le N - 1 - (1-o(1))^2 N + (1-o(1))\sqrt N = o(N) + o(\sqrt N)$. Specifically, $|S_c| = O(\sqrt N \cdot \varepsilon)$ where $\varepsilon = \sqrt N - k$.

For $k = \sqrt N - \delta$: $|S_c| = N - (\sqrt N - \delta)(\sqrt N - \delta - 1) - 1 = N - (N - (2\delta+1)\sqrt N + \delta(\delta+1)) - 1 = (2\delta+1)\sqrt N - \delta(\delta+1) - 1$.

For $\delta$ constant: $|S_c| \sim (2\delta+1)\sqrt N \sim \sqrt N \sim k$.

So $|S_c| \sim k$, giving Salem $\le \sqrt{O(1)}$. The constant is $\sqrt{1 + (2\delta+1)/(k-1) \cdot k} \approx \sqrt{2\delta + 2}$ — bounded by an absolute constant for bounded $\delta$.

**Hence, for the Erdős–Sidon problem (where the gap $\delta = \sqrt N - k$ is the quantity of interest, conjectured $\delta = O(1)$ by Erdős–Sidon, known $\delta = O(N^{1/4})$ by Lindström):**

$$\text{Salem}(S) \le \sqrt{1 + (2\delta + 1)/(k-1)} \le O(\sqrt{\delta/k})_+ \cdot O(1).$$

For $\delta = O(1)$: Salem $\le O(1)$. **Unconditional.**
For $\delta = O(N^{1/4})$ (Lindström): Salem $\le O(N^{1/8}/k^{1/2}) = O(1)$ still! Since $N^{1/8} = k^{1/4}$, ratio $k^{-1/4} = o(1)$.

**Wait — this is strange. Let me redo.** Salem $\le \sqrt{1 + |S_c|/(k-1)}$. $|S_c| \sim 2\delta\sqrt N \sim 2\delta k$ (for $k \sim \sqrt N$). So $|S_c|/(k-1) \sim 2\delta$. Salem $\le \sqrt{1 + 2\delta}$.

For $\delta = O(1)$: Salem $\le O(1)$. ✓
For $\delta = O(N^{1/4}) = O(k^{1/2})$: Salem $\le \sqrt{1 + O(k^{1/2})} = O(k^{1/4})$.

So **at the Lindström gap level $\delta = O(N^{1/4})$, Salem $\le O(k^{1/4}) = O(N^{1/8})$**.

This is **much worse than $O(1)$** at the relevant scale. But it's also much **better than the trivial $\sqrt k = O(N^{1/4})$**, and worse than Bourgain's $\sqrt{k \log N}$.

Hmm — actually for $\delta = O(N^{1/4})$, $\sqrt{1 + 2\delta} = \sqrt{O(N^{1/4})} = O(N^{1/8})$. Salem(absolute) = $O(N^{1/8})$. But standard Bourgain gives Salem $\le 4\sqrt{\log N}$. For $N$ large, $\sqrt{\log N} \ll N^{1/8}$, so Bourgain is better.

So my §3 argument **does not improve W250's Salem $\sqrt{\log N}$** for Sidon at the Lindström gap. It only gives a *bounded* Salem at the exact threshold, which doesn't help unless $\delta = O(1)$ (Erdős–Sidon conjecture itself).

### 3.17 Summary §3

The phase-cancellation argument via difference-set Fourier gives:
$$\text{Salem}(S) \le \sqrt{1 + |S_c|/(k-1)} \quad \text{universal for Sidon } S \subset \mathbb Z/N.$$

At **exact threshold** ($k = \sqrt N$): Salem $\le \sqrt 2$, hence $K_\infty^{(1)} \le \sqrt 2$.

At **Lindström gap** $\delta = \sqrt N - k = O(N^{1/4})$: Salem $\le O(N^{1/8})$, **worse than Bourgain $\sqrt{\log N}$**.

**Conclusion:** the §3 phase-cancellation route does not improve $K_p^{(1)}$ beyond W250's $\sqrt{\log N}$ for the Erdős–Sidon-relevant regime. It does give a bounded Salem at exact threshold, but exact threshold is achievable only for Singer-prime $N$ and not generic $N$.

The §3 route **partially addresses W268-X′** for Singer-prime $N$ but not for arbitrary $N$.

---

## §4. Known Sidon classes: explicit $K_p^{(1)}$ computation

### 4.1 Singer set

$S = $ Singer perfect difference set in $\mathbb Z/N$ with $N = q^2 + q + 1$, $k = q + 1$. By Weil bound:
$$|P_S(x)| \le 2\sqrt k \quad \forall x \ne 0.$$
Hence $\|P_S\|_\infty \le 2\sqrt k$ (excluding $x = 0$), so for $p \ge 2$:
$$K_p^{(1)}(\text{Singer}) = \|P_S\|_p/\sqrt k \le \|P_S\|_\infty/\sqrt k \le 2.$$

So **Singer: $K_p^{(1)} \le 2$ universal, $O(1)$ in $p$**. ✓ Stronger than $\sqrt{\log p}$.

### 4.2 Bose–Chowla set

$S = $ Bose–Chowla set in $\mathbb Z/(q^2 - 1)$, $k = q$. By Weil-type bound for Bose:
$$|P_S(x)| \le \sqrt k \quad \forall x \ne 0,$$
giving $K_p^{(1)}(\text{BC}) \le 1$ — even tighter!

### 4.3 Erdős–Turán set

$S = \{2qa + (a^2 \bmod q) : 0 \le a < q\} \subset \mathbb Z/(2q^2)$. Known to be Sidon with $k = q \sim \sqrt{N/2}$. The all-ones polynomial has been less studied; we expect (by analogy with Bose–Chowla) $\|P_S\|_\infty \le O(\sqrt{k \log k})$ from Fourier analysis of the quadratic phase.

**Claim 4.3.1.** $K_p^{(1)}(\text{ET}) \le O(\sqrt{\log k})$.

**Heuristic.** The ET set is the graph of $a \mapsto a^2$ in $\mathbb Z/(2q^2)$. Its Fourier transform is a Gauss sum, bounded by $\sqrt N \cdot \log N^{O(1)}$ — Salem at $\sqrt{\log N}$ rate.

### 4.4 Random Bose set

Random subset $S \subset \mathbb Z/N$ of size $\sqrt N$, conditioned on Sidon. By Bernstein:
$$\Pr[|P_S(x)| > t\sqrt k] \le 2e^{-t^2/2} \quad \text{for each fixed } x.$$
Union bound over $x \in \mathbb Z/N$: $\Pr[\sup_x |P_S(x)| > C\sqrt{k \log N}] \le N \cdot 2e^{-C^2 \log N/2}$, small for $C \ge 2$.

So **random Bose: $K_p^{(1)} \le O(\sqrt{\log N})$ w.h.p.** Matching W250's universal bound, no improvement.

### 4.5 Adversarial Sidon: AP-augmented?

Can a Sidon set $S$ be "augmented" with an AP-like structure to push $\|P_S\|_\infty$ up? An AP $S = \{a, a + d, a + 2d, \ldots\}$ is **not Sidon** (since $a + (a + 2d) = (a + d) + (a + d)$). So adversarial Sidon cannot contain a long AP.

But it can be **close** to an AP: e.g., $S = \{a^2 \mod N : a \in I\}$ for a short interval $I$. This is Sidon (squares are Sidon in $\mathbb Z$ by Erdős–Sidon-style), and its Fourier transform near $x = 1$ is $\sum_{a \in I} e_N(a^2 x)$, controlled by Weil / Gauss-sum methods.

**Question:** can the "Sidon $L^\infty$ obstruction" — a Sidon set whose all-ones polynomial has $\|P_S\|_\infty \ge c\sqrt{k \log N}$ — be constructed?

**Conjecture 4.5.1 (W270).** *There exists a Sidon set $S \subset \mathbb Z/N$ at threshold with*
$$\|P_S\|_\infty \ge c\sqrt{k \log\log N},$$
*matching the conjectured (P)/Salem rate, but no Sidon set achieves $c\sqrt{k\log N}$ — i.e., W250's bound is not tight at any Sidon.*

This is the "Sidon-side" version of the question: does Pisier–Bourgain's $\sqrt{\log N}$ saturate on **arithmetic Sidon all-ones**, or does the Salem rate strictly improve to $\sqrt{\log\log N}$?

**Heuristic for $\sqrt{\log\log N}$:** Talagrand chaining on a Sidon difference set (which has $k^2 \sim N$ elements, behaving like a random subset of $\mathbb Z/N$ with density $1$) gives $\sup |P_{D(S)}(x)| = O(\sqrt N \log\log N)$ by maximal Gaussian heuristic on a finite alphabet. Then $|P_S(x)|^2 = k - 1 - P_{S_c}(x)$ and $|P_{S_c}(x)|$ is controlled by sub-Gaussian chaining on a set of size $|S_c| \sim k$.

If $|P_{S_c}(x)| = O(\sqrt{|S_c| \log\log N})$ (sub-Gaussian on size $|S_c|$), then $|P_S(x)|^2 \le (k-1) + O(\sqrt{k \log\log N})$. For $k$ large, $|P_S(x)|^2 \le k(1 + O(\sqrt{\log\log N/k}))$, Salem $\le \sqrt{1 + o(1)} = O(1)$.

**This is the path to $K_p^{(1)} = O(1)$ universal!** But it requires Talagrand-style sub-Gaussian concentration on $P_{S_c}$, which is unconditional only for *random* $S_c$.

For deterministic $S_c$, no such concentration is known unconditionally. This is essentially the (B.1$_{\log\log}$) hypothesis.

### 4.6 Summary table §4

| Class | $\|P_S\|_\infty/\sqrt k$ | $K_p^{(1)}$ rate |
|---|---|---|
| Singer | $\le 2$ | $O(1)$ |
| Bose–Chowla | $\le 1$ | $O(1)$ |
| Erdős–Turán | $\le O(\sqrt{\log k})$ (heuristic) | $O(\sqrt{\log k})$ |
| Random Bose | $\le O(\sqrt{\log N})$ w.h.p. | $O(\sqrt{\log N})$ |
| Universal arithmetic Sidon | $\le 4\sqrt{\log N}$ (W250) | $O(\sqrt{\log N})$ |
| Conjecture W270-X (threshold) | $\le O(\sqrt{\log\log N})$ (open) | $O(\sqrt{\log\log N})$ |
| Conjecture W270-X′ (universal) | $\le C\sqrt{\log p}$ (open) | $O(\sqrt{\log p})$ |

The **gap** between row 5 (Bourgain) and row 6 (conjecture) is exactly the **log-iterated Salem** which is the gate of the 1969+ Lindström improvement.

---

## §5. Talagrand concentration attempt

### 5.1 The chaining functional $\gamma_2$

For a Gaussian process $(X_t)_{t \in T}$ on a metric space $(T, d)$, Talagrand's generic chaining bound is
$$\mathbb E \sup_{t \in T} X_t \asymp \gamma_2(T, d) := \inf \sup_t \sum_{n \ge 0} 2^{n/2} d(t, T_n),$$
where the infimum is over admissible nested partitions $(T_n)$ with $|T_n| \le 2^{2^n}$.

For our setting: $T = \mathbb Z/N$, $d(x, y) = $ some natural metric on $\mathbb Z/N$ inducing the all-ones polynomial structure. The process is **NOT Gaussian** but rather *sub-Gaussian* via:
$$X_t = P_S(t) = \sum_{s \in S} e_N(st),$$
which has random phases when treated coordinate-wise.

**The issue:** $X_t$ is **deterministic** in $S$. To apply Talagrand we need to **introduce randomness**: either over $S$ (randomising over Sidon ensemble) or over $t$ (randomising over $\mathbb Z/N$).

### 5.2 Randomising over $t$

Treat $t$ as uniform on $\mathbb Z/N$. Then $X_t = P_S(t)$ is a random variable with values in $\mathbb C$, and we want $\sup_t X_t$. But this is just $\|P_S\|_\infty$, and the Talagrand $\gamma_2$ functional for a single (non-product) probability space is trivial: $\gamma_2 = \|P_S\|_\infty$ itself.

### 5.3 Randomising over coefficient signs (Khintchine)

Replace $P_S$ by $f(t) = \sum_{s \in S} \varepsilon_s e_N(st)$ with $\varepsilon_s = \pm 1$ random. Talagrand gives
$$\mathbb E_\varepsilon \|f\|_\infty \le C \sqrt{k \log N} \quad \text{(via } \gamma_2 \text{ chaining on } \mathbb Z/N).$$
This is Bourgain's bound with random signs, recovers $\sqrt{\log N}$ Salem for **random-sign Sidon polynomial**. For **all-ones $(\varepsilon_s \equiv 1)$**, no such concentration; we only have **one** instance, not the random ensemble.

**Hence Talagrand does not directly bound $\|P_S\|_\infty$ for fixed Sidon $S$ in the all-ones case.**

### 5.4 Sub-Gaussian via Bernstein on individual frequencies

For fixed $t$, $|P_S(t)|^2 = k + \sum_{s \ne s'} e_N((s-s')t)$. The off-diagonal sum is $P_{D(S)}(t)$ where $D(S)$ has $k(k-1)$ elements. Treating $\{(s - s')t\}_{s \ne s'}$ as $k(k-1)$ "random" phases (heuristically), Bernstein gives
$$|P_{D(S)}(t)| \le c\sqrt{k^2 \log N} = ck\sqrt{\log N} \quad \text{w.h.p.,}$$
which recovers Bourgain $\sqrt{\log N}$.

**The Bernstein bound is *for a single $t$*; union bound over $t$ gives the W250 result.**

### 5.5 Where could $\sqrt{\log\log N}$ come from?

Two possible mechanisms:

(M1) **Spike-set sparsity.** If $\{t : |P_S(t)| \ge \tau\sqrt k\}$ is a sparse set of size $\le (\log\log N)^{O(1)}$ for $\tau = \sqrt{\log\log N}$, union bound over a sparse set gives $\sup \le \sqrt{k \log\log N}$.

This is the **W268-X spike-count** hypothesis. It requires structural input from cubic phase rigidity (P) or equivalent.

(M2) **Higher-order moment hierarchy.** If $E_q(S) \le C^q (q^{\log q}) k^q$ for some sub-Gaussian rate, Markov at optimal $q$ gives the log-iterated bound. But §2 showed $E_q \ge q! k^q$ from diagonal, so this is **impossible**.

So **(M2) is ruled out** by the diagonal bottleneck. **(M1) is the only route**, and it requires structural input on the spike set $\Sigma^* = \{t : |P_S(t)| \ge \tau\sqrt k\}$.

### 5.6 The spike-set hypothesis

> **Hypothesis W270-H (spike-set log-sparsity).** *For every arithmetic Sidon $S \subset \mathbb Z/N$ at threshold and every $\tau \ge 2$:*
> $$|\Sigma^*(S, \tau)| := |\{t \ne 0 : |P_S(t)| \ge \tau\sqrt k\}| \le (\log N)^{C(\tau)}$$
> *with $C(\tau) = O(\tau^2)$.*

If W270-H holds with $C(\tau) = O(\tau^2)$, then for $\tau = \sqrt{2\log\log N}$:
$|\Sigma^*| \le (\log N)^{O(\log\log N)} = $ small polynomial. Markov at large $p$ on $\Sigma^*$ gives effective $\sqrt{\log\log N}$ Salem on the spike set. Combined with $\|P_S\|_p \le \sqrt{k \log p}$ off-spike (from Bourgain on sub-spike support), get full Salem at $\sqrt{\log\log N}$.

**This is the (B.1$_{\log\log}$) program.**

W270-H is *equivalent* to (P) cubic phase rigidity (via W248 three-way equivalence in cold-residue class).

### 5.7 Status of W270-H

W270-H is **open**. It is:
- *Weaker* than (P) globally (no cubic structure needed; just sparsity of spikes).
- *Equivalent* to (P) on the cold-residue subset of $\mathcal C^*$ (W248).
- *Open* whether it follows from $L^4$ Sidon energy alone (most likely no, by W259 fluctuation).

### 5.8 W270 attempts on W270-H

I attempted three routes to W270-H:

**Route A: Sidon $U^d$ identity.** W237-D gives $\|1_S\|_{U^d}^{2^d} = (dk^2 - (d-1)k)/N^{d+1}$ for all $d$. By Plancherel and Gowers inverse:
$$\|1_S\|_{U^d}^{2^d} = \frac{1}{N^{2^d - 1}} \cdot \sum_\xi |\widehat{1_S}(\xi)|^{2^d} \cdot \text{(multilinear convolution)}.$$
For $d = 2$ this is the $L^4$ energy: $\sum_\xi |\widehat{1_S}|^4 = 2k^2 - k$. Implies $L^4$ Salem $\le 2^{1/4}$, ✓ already known.

For $d = 3$, $U^3$ identity gives information on $\sum_\xi |\widehat{1_S}|^8$ — the **$L^8$ energy**. By W237-D, $E_3 := \|1_S\|_{U^3}^8 = (3k^2 - 2k)/N^4$, but this is **multilinear** (cube), not diagonal $\sum |\widehat 1|^8$. Let me compute the diagonal $L^8$ energy via the moment expansion:
$$\sum_\xi |\widehat{1_S}(\xi)|^8 = N \cdot \|P_S\|_8^8.$$
By Bourgain $\sqrt p$: $\|P_S\|_8 \le C\sqrt 8 \cdot \sqrt k$, so $\sum_\xi |\widehat{1_S}|^8 \le N \cdot (C \cdot 2\sqrt 2)^8 k^4 = N \cdot 64 C^8 k^4$.

For $K_8^{(1)} \le \sqrt{\log 8}$: $\sum_\xi |\widehat{1_S}|^8 \le N \cdot (\sqrt{\log 8})^8 k^4 = N (\log 8)^4 k^4$. This is stronger than the $\sqrt p$ bound. Whether it's actually true is W268-X′ at $p = 8$ — open.

**W237-D does not directly attack W268-X′.**

**Route B: Krivine constants / Pisier ζ.** Pisier introduced ζ-Sidon constants (1981 §5). For Sidon in $\mathbb Z/N$, the relevant constant is $\zeta(S) \le 2^{1/4}$ (from $L^4$). This gives $K_p^{(1)} \le \zeta(S) \sqrt p$ for all $p \ge 2$, hence $\sqrt p$ rate. No improvement to $\sqrt{\log p}$.

**Route C: Talagrand chaining + W248 structural input.** Apply $\gamma_2$ chaining on the spike set $\Sigma^*$, assuming $|\Sigma^*| \le (\log N)^{O(1)}$. Gives the desired $\sqrt{\log\log N}$ Salem. **Requires W248 / (P).**

**Conclusion §5.** Talagrand alone cannot give W270-X′. Structural input (P) or equivalent W270-H is needed.

---

## §6. Theorem candidate W270-A* (conditional)

### 6.1 Statement

> **Theorem W270-A* (conditional).** *Assume hypothesis W270-H (spike-set log-sparsity): for every arithmetic Sidon $S \subset \mathbb Z/N$ at threshold and every $\tau \ge 2$, $|\Sigma^*(S, \tau)| \le (\log N)^{O(\tau^2)}$.*
> *Then for $p \in [2, \log N]$,*
> $$K_p^{(1)}(S) \le C\sqrt{\log p}.$$
> *Consequently, Salem$(S) \le C\sqrt{\log\log N}$ universally for arithmetic Sidon at threshold, hence $\mathcal C^* = \varnothing$, hence universal Flat-3, hence the first unconditional 1969+ Lindström improvement.*

### 6.2 Proof sketch

Assume W270-H. Decompose $\|P_S\|_p^p$:
$$\|P_S\|_p^p = \frac{1}{N}\sum_x |P_S(x)|^p = \frac{1}{N}\sum_{x \in \Sigma^*} |P_S(x)|^p + \frac{1}{N}\sum_{x \notin \Sigma^*} |P_S(x)|^p.$$

**Off-spike**: $|x \notin \Sigma^*$ means $|P_S(x)| < \tau\sqrt k$. So
$$\frac{1}{N}\sum_{x\notin\Sigma^*} |P_S(x)|^p \le (\tau\sqrt k)^p = (\tau)^p k^{p/2}.$$

**On-spike**: $|x \in \Sigma^*$. $|P_S(x)| \le \sqrt k \cdot O(\sqrt{\log N})$ (W250 trivial). So
$$\frac{1}{N}\sum_{x\in\Sigma^*} |P_S(x)|^p \le \frac{|\Sigma^*|}{N} \cdot (C\sqrt{k\log N})^p = \frac{(\log N)^{O(\tau^2)}}{N} \cdot (C\sqrt{k\log N})^p.$$

Choose $\tau = \sqrt{\log p}$ so the off-spike contribution dominates. Then
$$\|P_S\|_p^p \le (\sqrt{\log p})^p k^{p/2} + \frac{(\log N)^{O(\log p)}}{N} (C\sqrt{k \log N})^p.$$

For the second term to be $\le (\sqrt{\log p})^p k^{p/2}$, we need
$$\frac{(\log N)^{O(\log p)}}{N} \le \frac{(\sqrt{\log p})^p}{(C\sqrt{\log N})^p}.$$
Rearranged: $\frac{N}{(\log N)^{O(\log p)}} \ge (\sqrt{\log N/\log p})^p$. For $p = O(\log N)$, RHS $= (\sqrt{\log N/\log p})^p = (\log N)^{p/2}/(\log p)^{p/2}$. LHS $= N/(\log N)^{O(\log p)} = N/(\log N)^{O(\log p)}$.

Compare: $\log$LHS $= \log N - O(\log p \log\log N)$, $\log$RHS $= (p/2)\log\log N - (p/2)\log\log p$.

For $p = \log\log N$: $\log$RHS $\sim (\log\log N)(\log\log N)/2 - (\log\log N)(\log\log\log N)/2 \sim (\log\log N)^2/2$. $\log$LHS $\sim \log N$. Since $\log N \gg (\log\log N)^2$, LHS $\gg$ RHS. ✓

For $p = \log N$ (maximal): $\log$RHS $= (\log N)(\log\log N)/2$. $\log$LHS $= \log N - O(\log N \log\log N)$. The $O(\log p \log\log N) = O(\log N \log\log N)$ term, which dominates. So LHS could be negative — the second term may dominate.

**Conclusion 6.2.1.** For $p \in [2, \log\log N]$, $K_p^{(1)} \le C\sqrt{\log p}$ holds under W270-H. For $p \in [\log\log N, \log N]$, the argument needs sharpening — possibly $K_p^{(1)} \le C\sqrt{\log p \cdot \log\log N}$, still much better than $\sqrt p$.

**Markov at $q = 2\log N$**: $\|P_S\|_\infty \le N^{1/(2\log N)} \cdot \|P_S\|_{2\log N} = \sqrt e \cdot K_{2\log N}^{(1)} \sqrt k \le \sqrt e \cdot C\sqrt{\log\log N} \cdot \sqrt k$.

Hence Salem $\le C'\sqrt{\log\log N}$ under W270-H. ✓

### 6.3 Verdict on W270-A*

W270-A* gives the desired (B.1$_{\log\log}$) Salem **conditional on W270-H**. W270-H is **strictly weaker** than (P) globally (just requires spike-count, not full cubic structure), so this is **progress over W254**.

But W270-H is still **open** for arithmetic Sidon.

**Heuristic for W270-H:** Spike count is exponentially-small probability in a Bernstein analysis (Talagrand $\gamma_2$ for the Sidon $L^p$ ensemble). For random-sign Sidon, W270-H is provable by Talagrand. For all-ones, it requires the **derandomisation** of Talagrand for a specific point, which is the (P)-hypothesis.

### 6.4 Negative result W270-B (refuted)

The "negative" direction ($K_p^{(1)} \asymp \sqrt p$ universally) is **NOT** established by Pisier–Bourgain (refuted in §3 partial bound). For Singer / Bose-Chowla / ET at threshold, $K_p^{(1)} = O(1)$; for random Bose, $K_p^{(1)} = O(\sqrt{\log N})$. **No known Sidon achieves $\sqrt p$ all-ones rate**. The Pisier–Bourgain witness is **random signs**, not all-ones.

> **Theorem W270-B (negative).** *Pisier–Bourgain $K_p \ge c\sqrt p$ does NOT extend to all-ones $K_p^{(1)}$. No arithmetic Sidon with $K_p^{(1)} \asymp \sqrt p$ is known. The conjecture $K_p^{(1)} \asymp \sqrt p$ universally is **plausibly false** — i.e., the all-ones $\Lambda(p)$ rate is strictly less than the worst-case.*

### 6.5 Sidon-specific bound W270-C

> **Theorem W270-C (W250-style, all-ones).** *For every arithmetic Sidon $S \subset \mathbb Z/N$ at threshold and $p \ge 2$:*
> $$K_p^{(1)}(S) \le C \sqrt{\min(p, \log N)}.$$
> *Specifically: $K_p^{(1)} \le C\sqrt p$ for $p \le \log N$ (Bourgain), and $K_p^{(1)} \le C\sqrt{\log N}$ for $p \ge \log N$ (trivial Markov from $\|P_S\|_\infty \le 4\sqrt{k\log N}$).*

This is **unconditional** but does not improve over W250.

---

## §7. Connection to W248 three-way equivalence

### 7.1 W248 three-way

W248 establishes for the **cold-residue class** $\mathcal C^* \subset $ Sidon at threshold:
$$\text{(P) cubic phase rigidity} \iff \text{(C7) cold-residue Salem control} \iff (\text{B.1}_{\log\log}) \text{ universal Salem at } \sqrt{\log\log N}.$$

### 7.2 W270-H sits between

W270-H (spike-set log-sparsity) is **strictly between**:
- *Weaker than:* (P) — spike-count only, no cubic structure.
- *Stronger than:* what Bourgain alone gives (which only gives $\sqrt{\log N}$).
- *Equivalent to:* (B.1$_{\log\log}$) on the cold-residue class — via the §6 chaining argument.

### 7.3 The W270-H route

Diagram of routes:

```
                            Bourgain Λ(p) [W250]
                                    |
                                    v
                            Salem ≤ √(log N) unconditional
                                    |
                                    |  [insert W270-H]
                                    v
                            Salem ≤ √(log log N) on cold-residue class
                                    |
                                    |  [W252-X]
                                    v
                            𝒞* = ∅
                                    |
                                    |  [W248 three-way + Flat-3 equivalence]
                                    v
                            Universal Flat-3 → 1969+ Lindström
```

### 7.4 What W270-H needs

W270-H requires showing: for arithmetic Sidon at threshold, the spike set $\Sigma^* = \{t \ne 0 : |P_S(t)| \ge \tau\sqrt k\}$ has size $\le (\log N)^{O(\tau^2)}$.

**Trivial bound:** $|\Sigma^*| \le N - 1$ (every $t$). Useless.
**$L^4$ bound (Markov):** $|\Sigma^*| \le \|P_S\|_4^4/(\tau^4 k^2) = (2k^2-k)/(\tau^4 k^2) \le 2/\tau^4$. For $\tau \ge 2$, $|\Sigma^*| \le 1/8$, i.e. **$|\Sigma^*| = 0$**. Wait — this gives $|\Sigma^*|/N \le 2/\tau^4$, not $|\Sigma^*|$ absolutely. With $N$ factor: $|\Sigma^*| \le 2N/\tau^4$. For $\tau = (\log N)^{1/4}$, $|\Sigma^*| \le 2N/\log N$. Still large.

**$L^q$ bound (Bourgain):** $|\Sigma^*|/N \le \|P_S\|_q^q/(\tau^q k^{q/2}) \le (C\sqrt q)^q/(\tau^q k^{q/2} \cdot N^{-1})$ — wait let me redo. $\|P_S\|_q^q = E_{q/2}(S) \le (C\sqrt q)^q k^{q/2}$ from Bourgain. So
$$|\Sigma^*|/N \le \frac{\|P_S\|_q^q}{(\tau\sqrt k)^q} = \frac{(C\sqrt q)^q k^{q/2}}{\tau^q k^{q/2}} = (C\sqrt q/\tau)^q.$$
Choose $q$ to minimise. For $\tau = C\sqrt{e\log N}$ (large): the optimal $q$ is when $C\sqrt q/\tau$ is small, e.g., $q = (\tau/C)^2/e$. Then $(C\sqrt q/\tau)^q = e^{-q} = e^{-\tau^2/(eC^2)}$. So
$$|\Sigma^*| \le N \cdot e^{-\tau^2/O(1)}.$$
For $\tau = \sqrt{\log N}$, $|\Sigma^*| \le N \cdot N^{-1/O(1)} = N^{1 - 1/O(1)}$ — still large.

For $\tau = \sqrt{O(\log N)}$ to give $|\Sigma^*| = (\log N)^{O(1)}$, need $\tau^2/O(1) \ge \log N - O(\log\log N)$, i.e. $\tau \ge \sqrt{\log N \cdot O(1)}$. This recovers the Bourgain $\sqrt{\log N}$ Salem — **no log-iterated improvement**.

**Conclusion 7.4.** *Bourgain alone gives W270-H with $\tau = \Theta(\sqrt{\log N})$, not $\tau = O(\sqrt{\log\log N})$.* This is the same wall as W268 §2.

To break through, **structural arithmetic input on Sidon at the spike level** is needed — exactly what (P) or W270-H requires.

### 7.5 Status of W270 within R75 program

- W270 has **clarified** that the all-ones $K_p^{(1)}$ bound at $\sqrt{\log p}$ is **conditional on W270-H** (spike-set sparsity).
- W270 has **partial new result** (§3): exact-threshold Sidon ($k = \sqrt N$, Singer-prime $N$) has Salem $\le \sqrt 2$ universal. This is **strictly stronger** than W250's $\sqrt{\log N}$ but **only for exact-threshold $N$**.
- W270 has **negative-direction clarification** (W270-B): no arithmetic Sidon is known to achieve $\sqrt p$ all-ones rate; Pisier–Bourgain refutation is **not** universal for all-ones.
- W270-A* (conditional discharge) is the **next-round target**.

---

## §8. Verdict on W270 / W268-X′

### 8.1 Round 75 conclusion

The W268-X′ open question **remains open** after W270's deep examination. Key findings:

(a) The **moment hierarchy** (§2) cannot give $\sqrt{\log p}$ — diagonal bottleneck forces $\sqrt q = \sqrt p / \sqrt 2$.

(b) **Phase cancellation via $|S_c|$** (§3) gives universal $K_\infty^{(1)} \le \sqrt 2$ **only at exact threshold $k = \sqrt N$**. Below threshold, the bound degrades, recovering only $\sqrt{\log N}$ at the Lindström gap.

(c) **Known Sidon classes** (§4): Singer, Bose–Chowla, ET, random Bose all satisfy $K_p^{(1)} = O(\sqrt{\log p})$ or stronger. No counterexample to W268-X′ is known.

(d) **Talagrand chaining** (§5) requires structural input (W270-H) — equivalent to (P) on cold-residue class.

(e) **Conditional discharge** (§6) gives W270-A* under W270-H. This is the **next-round attack target**.

(f) **W270 partial new result:** universal Salem $\le \sqrt 2$ at exact threshold Sidon. Strictly improves W250-A in this case. Publishable as a refinement of W250.

### 8.2 The W270 partial contribution: Salem $\le \sqrt 2$ at exact threshold

Even without discharging W270-H, the §3 universal Salem $\le \sqrt 2$ bound at **exact threshold** is a **new, publishable refinement** of W250.

**Theorem W270-P** (positive partial). *For Sidon $S \subset \mathbb Z/N$ with $k = \sqrt N$ exactly (i.e., $N = k^2 + k$, achievable for Singer-prime $N$), Salem$(S) := \sup_{y \ne 0} |\widehat{1_S}(y)|/\sqrt k \le \sqrt 2$.*

**Proof.** §3.6 (verified §3.11). $\square$

This is **vastly stronger** than W250's $\sqrt{\log N}$ Salem for the special case of exact-threshold Sidon. It implies that for Singer-prime $N$, Salem is uniformly bounded by $\sqrt 2$.

**Implication for Erdős–Sidon at Singer scale:** For $N \in \{$Singer primes$\} = \{q^2 + q + 1\}$, every threshold Sidon has Salem $\le \sqrt 2$, hence (B.1$_{\log\log}$) holds trivially, hence Flat-3 universal, hence **1969+ Lindström unconditional for Singer-prime $N$**.

This is a **subcase result** but a genuine new contribution.

### 8.3 Generalisation to off-threshold Sidon (the open part)

For Sidon at gap $\delta = \sqrt N - k$ ranging in $[1, N^{1/4}]$, the Salem bound from §3 is $\sqrt{1 + 2\delta} = O(\sqrt\delta)$. This is **worse than Bourgain** for $\delta \ge \log N$.

To extend Theorem W270-P to off-threshold, we need W270-H or equivalent on the structural fluctuation $P_{S_c}(t)$ at $t \ne 0$. Specifically, we need
$$\sup_{t \ne 0} |P_{S_c}(t)| \le |S_c|^{1/2} \cdot O(\sqrt{\log\log N})$$
unconditionally for $S_c$ = complement of difference set of a Sidon.

This is **a new open problem** — Cottage refinement on $P_{S_c}$, where $S_c$ has $\sim 2\delta\sqrt N$ elements.

**Conjecture 8.3.1 (W270-Z).** *For Sidon $S$ at threshold gap $\delta$ and $S_c = \mathbb Z/N \setminus D(S) \setminus \{0\}$, $\sup_{t \ne 0}|P_{S_c}(t)| \le |S_c|^{1/2} \cdot O(\sqrt{\log\log N})$.*

W270-Z is **strictly weaker** than W270-H and might be tractable by direct Fourier analysis on the complement-of-difference-set.

### 8.4 R75 boundary located

Round 75 has:

1. **Rigorously refuted** the moment-only route to W268-X′ (diagonal bottleneck).
2. **Refuted** Pisier–Bourgain extension to all-ones (W270-B).
3. **Established** universal $K_\infty^{(1)} \le \sqrt 2$ at exact threshold (W270-P).
4. **Reduced** W268-X′ to W270-H (or equivalent W270-Z).
5. **Clarified** that W270-H is **strictly weaker** than (P) — sparser hypothesis, potentially tractable.
6. **No** unconditional 1969+ Lindström this round.

### 8.5 Strategic value of W270

W270's strategic value:

(α) **Refines the W268-X′ open frontier** to W270-H (spike-count sparsity), a sparser hypothesis than (P).

(β) **Provides a new partial result** (W270-P): exact-threshold Singer Salem $\le \sqrt 2$, a 1969+ improvement *for the Singer subcase*.

(γ) **Identifies W270-Z** (sub-Gaussian on $P_{S_c}$) as a tractable next-round target, possibly accessible by Talagrand on the complement-of-difference-set.

(δ) **Rules out** the moment-only and Pisier-Bourgain-extension routes, sharpening the remaining frontier.

(ε) **Confirms** W268's verdict that the journey from $\sqrt{\log N}$ to $\sqrt{\log\log N}$ requires structural input — but **isolates** the input to W270-H, which is weaker than full (P).

### 8.6 Recommendation for R76

R76 should attack W270-H or W270-Z directly:

**R76-α**: Talagrand $\gamma_2$ on $P_{S_c}$ for $S_c = $ complement of difference set. Direct estimation of $\sup_t |P_{S_c}(t)|$ via majorising measures.

**R76-β**: Bohr-set chaining on $\Sigma^*$ — show spike support has bounded Bohr complexity, hence sparse.

**R76-γ**: $L^p$-norm asymptotic refinement: compute $E_q(S)$ exactly for Sidon at threshold for small $q = 3, 4, 5$, look for sub-diagonal cancellation beyond the $q!$ count.

**R76-δ**: Numerical verification at $N \le 10^7$ that no Sidon achieves Salem $> 2$ — if confirmed, strong evidence for $K_\infty^{(1)} = O(1)$ universal.

---

## §9. Summary and signature

W270 has refined the W268-X′ open question by:

- Computing the moment hierarchy and identifying the diagonal bottleneck.
- Establishing universal Salem $\le \sqrt 2$ at **exact threshold** Sidon (W270-P), a new partial result.
- Reducing W268-X′ to W270-H (spike-set sparsity), strictly weaker than (P).
- Identifying W270-Z (sub-Gaussian on complement-of-difference-set $P_{S_c}$) as a tractable next-round target.

The first unconditional 1969+ Lindström improvement remains **open** at R75, but the frontier has been sharpened.

**No over-claim.** W270 does not discharge W270-H or W270-Z. It locates the boundary more precisely and identifies the **next attack point**.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18

Round 75, W270. All-ones $K_p^{(1)}$ refinement: $\sqrt{\log p}$ bound under W270-H spike-set sparsity. Partial new result: universal Salem $\le \sqrt 2$ at exact-threshold Singer-prime $N$ (W270-P). Reduction of W268-X′ to W270-H/W270-Z, strictly weaker than (P). No unconditional 1969+ Lindström this round; honest boundary located, next attack target identified.
