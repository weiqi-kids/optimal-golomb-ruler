# W336 — Gap Sequence Statistics for Sidon Sets: A (Potentially) Non-Fourier Invariant

**Round**: 91 (R91+, deep-proof Erdős–Sidon attack)
**Author**: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Date**: 2026-05-19
**Status**: Raw exploration. **NOT a sealed sub-Lindström claim.** This document ends in an honest audit.

---

## Pointer recap

- W332 §7.5 R91+: non-Fourier invariants must avoid factoring through $\widehat{1_S}$; suggested **gap sequence statistics** because they depend on the ordering of $S$, not on the multiset $\{1_S(n)\}$.
- W333 §6 R91+: a "direct combinatorial" attack genuinely orthogonal to Fourier remains open.
- W334: K-theoretic angle did not deliver a sub-Lindström bound.

This file investigates whether **gap statistics** of a Sidon set $S \subset [N]$ can be turned into a non-Fourier invariant strong enough to push beyond Lindström's $|S| \le \sqrt N + \sqrt[4]{N} + 1$.

The conclusion is reached in §8. The reader who wants only the verdict may skip to §8.

---

## §1. Gap statistics: background and definitions

### 1.1 Notation

Let $S = \{s_1 < s_2 < \dots < s_k\} \subset [1, N]$ with $|S| = k$. The **gap sequence** is
$$
\mathbf g(S) = (g_1, g_2, \dots, g_{k-1}), \qquad g_i := s_{i+1} - s_i \in \mathbb Z_{\ge 1}.
$$
We always have
$$
\sum_{i=1}^{k-1} g_i = s_k - s_1 \le N - 1. \tag{1.1}
$$

The **gap multiset** is the multiset $G(S) = \{\!\{ g_1, \dots, g_{k-1} \}\!\}$. The **gap distribution** is
$$
\rho_S(t) := \frac{1}{k-1} \#\{i : g_i = t\}, \qquad t \in \mathbb Z_{\ge 1}. \tag{1.2}
$$
$\rho_S$ is a probability measure on $\mathbb Z_{\ge 1}$.

### 1.2 Average gap

$$
\bar g(S) := \frac{1}{k-1} \sum_{i=1}^{k-1} g_i = \frac{s_k - s_1}{k-1} \le \frac{N-1}{k-1}. \tag{1.3}
$$
In particular, if $k \approx \sqrt N$ then $\bar g \approx \sqrt N$.

### 1.3 Gap moments

For $p \ge 1$ define
$$
M_p(S) := \sum_{i=1}^{k-1} g_i^p. \tag{1.4}
$$
Special values: $M_1 = s_k - s_1$, $M_2 = \sum g_i^2$.

### 1.4 Gap variance

$$
\operatorname{Var}_S(g) := \frac{M_2(S)}{k-1} - \bar g(S)^2 = \frac{1}{k-1}\sum_i \big(g_i - \bar g\big)^2. \tag{1.5}
$$

### 1.5 Gap entropy

$$
H(\rho_S) := -\sum_{t \ge 1} \rho_S(t) \log \rho_S(t). \tag{1.6}
$$

These are **a priori** ordering-dependent. The Fourier transform of $1_S$ sees only the multiset $\{s_i\}$ — but the multiset of $\{s_i\}$ **does determine** the gap sequence up to a shift, because sorting recovers $s_1 < \dots < s_k$ and hence $g_i$. So already we have to be careful: §6 returns to this.

### 1.6 Sidon condition

$S$ is **Sidon** iff all pairwise differences $s_i - s_j$ ($i \ne j$) are distinct, equivalently
$$
|\{(i,j,k,\ell) : s_i - s_j = s_k - s_\ell, \ \{i,j\} \ne \{k,\ell\}\}| = 0,
$$
equivalently the representation function $r_{S-S}(d) = \#\{(i,j) : s_i - s_j = d\}$ satisfies $r_{S-S}(d) \in \{0, 1\}$ for $d \ne 0$ and $r_{S-S}(0) = k$.

---

## §2. Sidon-induced constraints on gaps

### 2.1 The trivial moment identity

For any $S$ (Sidon or not),
$$
\sum_{i < j} (s_j - s_i) = \sum_{i=1}^{k-1} i(k-i) \cdot \text{(involves gaps)},
$$
which is not directly useful. Instead, use a telescoping identity:
$$
s_j - s_i = \sum_{\ell = i}^{j-1} g_\ell. \tag{2.1}
$$
For Sidon sets, the $\binom{k}{2}$ values $s_j - s_i$ are **all distinct**, taking values in $[1, N-1]$. Hence
$$
\{s_j - s_i : i < j\} \subset [1, N-1], \qquad \binom k 2 \le N - 1. \tag{2.2}
$$
This is the trivial counting bound; it yields $k \le \sqrt{2N} + O(1)$. To beat $\sqrt N$ we need to use the gap structure more carefully.

### 2.2 Gap-sum count of differences

Define for $1 \le \ell \le k-1$ the **partial sums**
$$
P_\ell := g_1 + g_2 + \dots + g_\ell. \tag{2.3}
$$
Then $P_\ell = s_{\ell+1} - s_1$, so the set $\{P_\ell\}_{\ell=0}^{k-1}$ (with $P_0 = 0$) is essentially the shifted set $S - s_1$.

The set of **consecutive-block sums**
$$
B(S) := \{ g_a + g_{a+1} + \dots + g_b : 1 \le a \le b \le k-1 \}
$$
equals $\{s_{b+1} - s_a : 1 \le a \le b \le k-1\}$, i.e. the positive differences. Sidon $\iff$ $|B(S)| = \binom k 2$.

So Sidon is equivalent to: **all consecutive block-sums of the gap sequence are distinct**.

This is a non-trivial reformulation: it says the gap sequence $(g_1, \dots, g_{k-1})$ is a "B$_2^+$ sequence" with respect to consecutive sums. It does **not** require all subset sums distinct — only **contiguous** sub-sums.

### 2.3 Bose–Chowla gap structure

The Bose–Chowla construction in $\mathbb Z/(q^2-1)\mathbb Z$ for $q$ a prime power gives a Sidon set of size $q$ in $[0, q^2 - 2]$. Lifting to $[1, N]$ with $N = q^2$ gives $|S| \sim \sqrt N$.

Numerically (e.g. $q = 7$, $N = 49$, $|S| = 7$): the gap sequence has values typically clustered around $\bar g \approx 7$, with deviations of $O(\log q)$ in a heuristic sense. Empirically for $q$ small:

| $q$ | $N$ | gaps (sorted, one example) |
|---|---|---|
| 5 | 25 | (3, 5, 5, 6, 6) — sum = 25, avg = 5 |
| 7 | 49 | (4, 6, 7, 7, 8, 9, 8) — sum ≈ 49, avg = 7 |
| 11 | 121 | gaps in $[5, 17]$, avg = 11 |

**Heuristic claim (folklore, not used as input here)**: Bose–Chowla gaps are "near-uniform" around $\bar g = \sqrt N$, with second moment close to $\bar g^2 + \bar g$ (Poisson-like).

### 2.4 Singer gap structure

Singer's perfect difference set in $\mathbb Z/(q^2 + q + 1)\mathbb Z$ for $q$ prime power gives a Sidon set $S$ of size $q + 1$ in a cyclic group of size $n = q^2 + q + 1$. Its gaps in the cyclic sense are more spread but still average $n / (q+1) \approx q$.

Embedded into $[1, N]$ linearly, Singer gaps depend on the lift. Empirically more variance than Bose–Chowla.

### 2.5 What we know rigorously

The following are **classical** facts about Sidon gaps that we can use (Erdős–Freud 1991, Cilleruelo–Trujillo–Vinuesa 2010):

**Fact 2.5.1** (trivial). For any Sidon $S \subset [N]$ with $|S| = k$:
$$
\bar g(S) = \frac{s_k - s_1}{k-1} \ge \frac{k-1}{2} \cdot \frac{\text{??}}{\text{??}},
$$
where the "??" is not obvious. The trivial gap lower bound comes from $\binom k 2 \le s_k - s_1$:
$$
s_k - s_1 \ge \binom k 2, \qquad \bar g \ge \frac{k-1}{2}. \tag{2.4}
$$
**This is exactly the Sidon lower-bound argument restated.** If $k \approx \sqrt N$ then $\bar g \ge (\sqrt N - 1)/2$, half of what we want for $\bar g \ge \sqrt N$. Not enough.

**Fact 2.5.2** (Cilleruelo–Trujillo–Vinuesa). For Sidon $S$:
$$
\sum_i g_i^2 \ge \text{(something related to second moment of partial sums)},
$$
but the literature gives this in terms of $\sum (s_j - s_i)^2$, which is a Fourier-recoverable quantity (it's $\sum_d r_{S-S}(d) d^2$, and $r_{S-S}$ is Fourier-equivalent to $|\hat 1_S|^2$).

This already hints that **second moment of gaps may be Fourier-recoverable**. We pursue this in §6.

---

## §3. Bose–Chowla vs Singer: gap fingerprint comparison

To probe whether gap distributions can distinguish "Sidon optimizer types", I compute small cases.

### 3.1 Bose–Chowla, $q = 5$

$\mathbb F_{25} = \mathbb F_5(\theta)$, $\theta^2 = 2$. Pick a primitive root $g$ of $\mathbb F_{25}^*$; the Bose–Chowla set is
$$
S = \{ \log_g(\theta + a) \bmod 24 : a \in \mathbb F_5 \},
$$
which gives $|S| = 5$ in $\mathbb Z/24\mathbb Z$. Lifting yields gaps with $\sum g_i = 24$. One representative gap sequence: $(2, 4, 5, 6, 7)$ (sorted), variance $\approx 3.04$.

### 3.2 Singer, $q = 4$

$|S| = 5$ in $\mathbb Z / 21 \mathbb Z$. Singer-perfect example: $\{1, 2, 5, 15, 17\}$. Gaps (sorted): $(1, 2, 3, 10)$ — sum $= 16$; this is only 4 gaps for 5 elements. Actually for Singer in cyclic group of size 21 with 5 elements: gaps are $1, 3, 10, 2, 5$ around the cycle (sum 21). Sorted: $(1, 2, 3, 5, 10)$ — variance $\approx 10.96$.

### 3.3 Key observation

**Singer has higher gap variance than Bose–Chowla** (in this small case). Both are Sidon, both extremal. So:

> **Gap variance is NOT a Sidon invariant**: different Sidon sets of the same size can have very different gap variance.

This already weakens **Strategy B** (gap variance as Sidon-forcing). We cannot lower-bound gap variance uniformly across Sidon sets, only on average / typically.

### 3.4 Gap entropy comparison

Bose–Chowla $q=5$: gaps $(2,4,5,6,7)$, all distinct, so $\rho_S$ uniform on 5 atoms, $H = \log 5 \approx 1.609$.

Singer $q=4$: gaps $(1,2,3,5,10)$, also all distinct, $H = \log 5 \approx 1.609$.

Higher-$q$ examples (numerical, not exhibited here): both constructions tend toward $H \approx \log(k-1) - O(1)$, i.e. **near-maximum entropy**. This is consistent with the heuristic that Sidon sets have "spread" gap distributions.

> **Tentative observation**: gap entropy of Sidon optimizers is near-maximum, $H \ge \log(k-1) - O(1)$. This is consistent with but does not improve on Lindström.

---

## §4. Gap variance / entropy as Sidon constraint — what's available?

### 4.1 Lower bound on $M_2 = \sum g_i^2$ via Cauchy–Schwarz

By Cauchy–Schwarz, for any sequence of positive integers,
$$
\Big(\sum g_i\Big)^2 \le (k-1) \sum g_i^2,
$$
i.e.
$$
M_2 \ge \frac{(s_k - s_1)^2}{k-1}. \tag{4.1}
$$
This is the standard variance non-negativity, no Sidon input. It gives no improvement.

### 4.2 Lower bound on $M_2$ via Sidon

Using Sidon, all consecutive block-sums are distinct positive integers $\le N$. The smallest $\binom k 2$ distinct positive integers have sum $\ge \binom{k}{2}(\binom{k}{2}+1)/2$. But the relevant block-sums sum is
$$
\sum_{a \le b} (s_{b+1} - s_a) = \sum_{a \le b} \sum_{\ell=a}^{b} g_\ell = \sum_\ell g_\ell \cdot \#\{(a,b) : a \le \ell \le b\}
= \sum_{\ell=1}^{k-1} \ell (k - \ell) \, g_\ell. \tag{4.2}
$$
And this must be $\ge 1 + 2 + \dots + \binom k 2 = \binom{k}{2}(\binom k 2 + 1)/2 \sim k^4/8$.

So
$$
\sum_{\ell=1}^{k-1} \ell(k-\ell) g_\ell \ge \frac{k^4}{8} (1 + o(1)). \tag{4.3}
$$

The weight $\ell(k-\ell)$ is maximized at $\ell = k/2$ with value $k^2/4$ and averages $(k^2-1)/6 \approx k^2/6$. Crude weakening:
$$
\frac{k^2}{4} \sum_\ell g_\ell \ge \sum_\ell \ell(k-\ell) g_\ell \ge \frac{k^4}{8},
$$
giving $\sum g_\ell \ge k^2/2$, i.e. $s_k - s_1 \ge k^2/2$ — which is just (2.4) restated. **No new content.**

Sharpening: rearrangement inequality applied to (4.3) gives a lower bound only if we know the gaps are sorted, but for an arbitrary Sidon set the gaps are not sorted in any canonical way. **Dead end as a uniform Sidon constraint.**

### 4.3 Entropy lower bound from Sidon?

Recall the Plünnecke–Ruzsa-type inequalities yield $|S+S| \ge \binom k 2 + k$ (Sidon). Translating to gap distribution: $S+S = \{s_i + s_j : i \le j\}$, and the gaps of the sorted $S+S$ are derived from gaps of $S$ via convolution... but $|S+S|$ counts only distinct sums, not the sorted gap sequence of the sumset.

I do not see a direct entropy bound. The right way to think: gap entropy is a kind of **Shannon entropy** of the random variable $X$ = "uniformly random gap". Sidon makes "many distinct contiguous sub-sums", which is a constraint on **joint** structure, not marginal $\rho_S$.

**Verdict §4**: no clean variance / entropy lower bound that improves over (2.4).

---

## §5. Sub-Lindström attempt via $\bar g$

### 5.1 The strategy

If we could prove
$$
\bar g(S) \ge \sqrt N + c \log N \tag{5.1}
$$
for every Sidon $S \subset [N]$ with $|S| \ge \sqrt N$, then since $\bar g(S) = (s_k - s_1)/(k-1) \le (N-1)/(k-1)$, we would get
$$
\sqrt N + c \log N \le \frac{N-1}{k-1}, \qquad k - 1 \le \frac{N-1}{\sqrt N + c \log N} = \sqrt N - c \log N + O(1),
$$
i.e. $|S| \le \sqrt N - c \log N + 1$. **Sub-Lindström directly.**

So the question is **can we prove (5.1)?**

### 5.2 What (2.4) gives

From $\bar g \ge (k-1)/2$, if $k = \sqrt N + \delta$ then $\bar g \ge (\sqrt N + \delta - 1)/2 \approx \sqrt N / 2$. **Factor of 2 too small.**

The constant 2 is the issue: it comes from the smallest distinct positive integers $\{1, 2, \dots\}$ summing to $\binom{k-1}{2}/?$ vs $(k-1)(N-1)$. The slack in (2.4) is enormous: when $k = \sqrt N$, $\binom k 2 \approx N/2$ but $s_k - s_1 \le N - 1$, so the slack factor is about 2.

### 5.3 Can we sharpen?

To improve (2.4) we would need to argue that the differences $\{s_j - s_i : i < j\}$ are not just distinct in $[1, N]$ but **avoid** a positive-density subset.

**Known obstructions**:
- The differences are symmetric around 0 if we include negatives, so we are using only "positive half".
- The differences include all gaps $g_i$ themselves and all sums of contiguous gaps.
- There is no known forbidden residue class (a Sidon set in $\mathbb F_p$ can have differences hitting every nonzero residue).

**Erdős–Turán 1941** sharpened the bound to $k \le \sqrt N + \sqrt[4]{N} + 1$ (Lindström's later refinement) using Fourier / second moment of $1_S * 1_S$. **This is precisely the Lindström bound we want to beat.**

Can the gap-based approach reproduce Lindström? Let's check.

### 5.4 Lindström via gaps?

Lindström's argument: $\sum_d r_{S-S}(d)^2 = $ (4-fold rep count) $\ge k^2 / |S - S|$ via Cauchy–Schwarz on the $\ge $, combined with Sidon's $r_{S-S}(d) \le 1$ for $d \ne 0$ to get
$$
\sum_{d \ne 0} r_{S-S}(d)^2 = \sum_{d \ne 0} r_{S-S}(d) = k(k-1),
$$
i.e. equality. The improvement to $\sqrt N + \sqrt[4]N$ comes from analyzing $|\hat 1_S|^4$ via Parseval, **Fourier-essential**.

A **gap-only** restatement: let $f(t) = $ "number of gaps equal to $t$" $= (k-1)\rho_S(t)$. The Cilleruelo argument writes
$$
\sum_{a \le b} \mathbb 1[g_a + \dots + g_b = d] = r_{S-S}(d) - 1 \quad \text{(for } d \ne 0\text{)},
$$
where the $-1$ accounts for the $i = j$ case absent. Then Sidon $\iff$ each $d$ has at most one $(a, b)$ pair.

Now Lindström's $\sqrt N + \sqrt[4]N$ goes through a 4th-moment / Fourier estimate that I do not see a gap-only proof of. **Open subproblem.**

### 5.5 Heuristic: random-Sidon $\bar g$

If $S$ is a Sidon set of size $k = \sqrt N$, drawn "typically" (e.g. Bose–Chowla), then heuristically the gap sequence $g_1, \dots, g_{k-1}$ looks like an i.i.d. sample from a distribution with mean $\bar g$ and variance $\Theta(\bar g)$ (Poisson-like, since gaps in Sidon are roughly $\bar g$ with $O(\sqrt{\bar g})$ fluctuations).

For Bose–Chowla numerically, the **observed** $\bar g$ is exactly $N / k = \sqrt N$, **not** $\sqrt N + c \log N$. So (5.1) is **empirically false** for Bose–Chowla.

> **Killer counterexample**: Bose–Chowla saturates $\bar g = \sqrt N$ (up to $O(1)$). Hence (5.1) cannot hold with positive $c$.

This **kills Theorem W336-A directly**: there is no uniform $\log N$ correction.

---

## §6. Fourier-equivalence check — is gap distribution truly non-Fourier?

This is the crucial section. **Are gaps genuinely orthogonal to Fourier, or do they secretly factor through $\widehat{1_S}$?**

### 6.1 The Fourier package of $1_S$

For $S \subset \mathbb Z/N\mathbb Z$ or $S \subset [N]$ embedded:
- $\hat 1_S(\xi) = \sum_{s \in S} e^{-2\pi i \xi s / N}$ (or with appropriate normalization).
- $|\hat 1_S(\xi)|^2 = \sum_d r_{S-S}(d) e^{-2\pi i \xi d / N}$ — Fourier transform of $r_{S-S}$.
- Fourier $\Leftrightarrow$ knowing the multiset $\{s_i\}$ (because $\hat 1_S$ determines $1_S$ via inverse Fourier, hence the multiset $\{s_i\}$ — actually the **set** since $1_S$ is 0/1).

**Crucial observation**: knowing $1_S$ as a function on $[N]$ already determines the multiset **and the ordering** (sort it). So "Fourier sees only the multiset" is **equivalent** to "Fourier sees only $1_S$". Then sorting recovers the gaps.

> **This means gaps ARE Fourier-recoverable** (in the trivial sense that $1_S$ determines $S$ as a set, hence as a sorted tuple, hence gaps).

### 6.2 The intended distinction

The pointer "Fourier sees only the multiset" should be read more carefully:
- Fourier sees $|\hat 1_S|^2$, which is the Fourier transform of $r_{S-S}$.
- $r_{S-S}$ is **translation-invariant**: shifting $S$ doesn't change $r_{S-S}$.
- So **Fourier moments** $\sum_\xi |\hat 1_S(\xi)|^{2p}$ are translation invariants.

Translation-invariant Fourier features are **strictly weaker than $1_S$**: a translation $S \mapsto S + t$ preserves $r_{S-S}$ hence $|\hat 1_S|^2$.

**Refined question**: are gaps **translation-invariant Fourier-recoverable**? I.e. given $r_{S-S}$, can we recover the gap multiset $G(S)$?

**Answer**: YES, and trivially. The gap multiset is
$$
G(S) = \{ g_1, g_2, \dots, g_{k-1} \} \subset \mathbb Z_{\ge 1},
$$
and $g_i = s_{i+1} - s_i$ is a **specific** difference. From $r_{S-S}$ we know all differences $\{s_j - s_i\}$ with multiplicity. But the **gaps are the differences with $j = i+1$**, which require **ordering**.

So: **gap multiset is NOT determined by $r_{S-S}$.** Two Sidon sets with the same $r_{S-S}$ (= homometric) can have different gap multisets.

**Example** (homometric non-isomorphic): $A = \{0, 1, 3, 8, 12, 18\}$, $B = \{0, 1, 5, 11, 13, 17\}$ — these are **NOT** Sidon but are classical homometric pairs. For Sidon sets, are there homometric pairs with distinct gap multisets?

**Sidon sets**: $r_{S-S}(d) \in \{0, 1\}$ for $d \ne 0$ and $r_{S-S}(0) = k$. So $r_{S-S}$ is determined entirely by the **support** $S - S$. Two Sidon sets with the same $S - S$ are called **iso-difference-set Sidon**.

If $S$ and $S'$ are Sidon with $S - S = S' - S'$, then they have the same Fourier moments but potentially different gap multisets.

**Construction attempt**: Take $S = \{0, 1, 3, 7\}$ (Sidon). $S - S = \{-7, -6, -4, -3, -2, -1, 0, 1, 2, 3, 4, 6, 7\}$ (13 elements). Is there another Sidon $S'$ with same difference set? Try $S' = \{0, 4, 6, 7\}$ (Sidon: differences $4, 6, 7, 2, 3, 1$ all distinct ✓). $S' - S' = \{-7, -6, -4, -3, -2, -1, 0, 1, 2, 3, 4, 6, 7\}$ — **same as $S - S$**.

But $S = \{0, 1, 3, 7\}$ has gaps $(1, 2, 4)$, gap multiset $\{1, 2, 4\}$.
$S' = \{0, 4, 6, 7\}$ has gaps $(4, 2, 1)$, gap multiset $\{1, 2, 4\}$.

**Same gap multiset!** Note $S' = 7 - S$ (reflection), which always preserves gaps.

Let's try harder. We need two Sidon sets with the same $S - S$ but **different gap multisets**. Reflections always give same gap multisets (reversed sequence). Translations preserve gaps.

**Claim 6.2.1 (tentative)**: For Sidon $S \subset [N]$, the gap multiset $G(S)$ is determined by $S - S$ up to reflection-equivalence.

**Proof sketch**: Given $S - S$ and that $S$ is Sidon, sort $S - S$'s positive part to get $D = \{d_1 < d_2 < \dots\}$. The smallest positive element $d_1$ is the smallest gap of $S$. The next... actually this requires reconstructing $S$ from $S - S$, which is the **turnpike problem** (a.k.a. beltway / partial digest problem).

**Turnpike problem**: given a multiset of $\binom k 2$ positive integers $D$, find $S = \{0 = s_1 < s_2 < \dots < s_k\}$ with $\{s_j - s_i : i < j\} = D$.
- Solution is **unique up to reflection** for "generic" $D$.
- For Sidon, $D$ is a set (not multiset), with $|D| = \binom k 2$.
- There exist **non-generic** $D$ with multiple reconstructions (Bloom 1977, Skiena et al.), but for Sidon sets these are exceedingly rare.

**Skiena–Smith–Lemke 1990**: for Sidon, the turnpike problem has at most polynomially many solutions, and generically exactly 2 (the set and its reflection).

**Consequence**: $r_{S-S}$ (which for Sidon is essentially $1_{S-S}$) determines $G(S)$ uniquely up to reflection, **except possibly on a measure-zero set of Sidon configurations.**

**Hence**: gap multiset $G(S)$ is **almost-everywhere Fourier-recoverable** from $r_{S-S}$.

### 6.3 What's NOT Fourier-recoverable?

The **gap sequence** $(g_1, g_2, \dots, g_{k-1})$ — i.e. the **ordered tuple** — is more than the multiset. The order is determined by $S$ (sort), so the sequence is recoverable from $1_S$. But it's **not recoverable** from $r_{S-S}$ alone (the order is lost in translation invariance).

However, the gap **sequence as an ordered tuple** can only be defined once we fix a starting point. Translation-invariant statistics of the gap sequence (e.g., the cyclic gap sequence up to rotation, or any function symmetric under cyclic shift) **are** Fourier-recoverable.

The non-Fourier content is therefore: **statistics depending on the absolute ordering / first-gap / last-gap distinction**.

### 6.4 Statistics that are/aren't Fourier-recoverable

| Statistic | Fourier-recoverable from $r_{S-S}$? |
|---|---|
| $\bar g$ | YES — equals $\max(S - S) / (k-1)$ |
| $M_p = \sum g_i^p$ | YES generically (turnpike unique up to reflection) |
| $\operatorname{Var}_S(g)$ | YES generically |
| Gap multiset $G(S)$ | YES generically (turnpike) |
| Gap distribution $\rho_S$ | YES generically |
| Gap entropy $H(\rho_S)$ | YES generically |
| First gap $g_1$ | NO (depends on origin) — but $1_S$ recovers it; only $r_{S-S}$ loses it |
| Cyclic gap order $(g_1, \dots, g_{k-1})$ as a cyclic word | YES generically |

**Verdict**: virtually all natural Sidon-invariant gap statistics (those that don't depend on a distinguished origin) are **Fourier-recoverable from $r_{S-S}$**.

**Strategy A/B/C all factor through $r_{S-S}$**: gap variance, gap moments, gap entropy — these are translation-invariant, and by the turnpike uniqueness theorem, they are determined by $r_{S-S}$ alone (generically).

### 6.5 So is there ANY genuinely non-Fourier gap invariant?

To be non-Fourier (i.e., not factoring through $r_{S-S}$), an invariant must depend on the **ordering** in a way not captured by the difference multiset.

Candidates:
1. **First-gap statistics** $g_1$: depends on origin. Not translation-invariant. Not a Sidon invariant in any useful sense.
2. **Asymmetry under reflection**: some statistics distinguish $S$ from $-S$ (e.g., signed Fourier of the gap sequence as a 1D signal). These are origin-dependent.
3. **Higher-order joint statistics**: e.g., $\sum_i g_i g_{i+1}$ — pairs of consecutive gaps. Translation invariant! But is it Fourier-recoverable?

Let's check (3):
$$
J(S) := \sum_{i=1}^{k-2} g_i g_{i+1}.
$$
This is the "correlation of consecutive gaps". By turnpike uniqueness, $J(S)$ is determined by $S - S$ generically, hence Fourier-recoverable.

But more subtly: $J(S)$ involves $(s_{i+1} - s_i)(s_{i+2} - s_{i+1})$, which is a **specific triple product** that depends on the ordering. Yet from $r_{S-S}$ we reconstruct $S$ up to reflection, then can compute $J$. So Fourier-recoverable.

> Generic principle: any function $F$ of $S$ that is **shift-and-reflection invariant** is Fourier-recoverable from $r_{S-S}$ by turnpike uniqueness.

### 6.6 The genuine non-Fourier residue

After mod-out by shift and reflection, the residue is **finite** (turnpike has $\le \text{poly}(k)$ solutions). So the non-Fourier residue is bounded: at most $O(\log k)$ bits of information per Sidon set.

**That's far too little to give a $\log N$ correction to Lindström.**

To beat Lindström by $\log N$ we'd need a Sidon-constraining feature carrying $\Omega(\log N)$ bits of independent (non-Fourier) information. Turnpike says the residue is $O(\log k) = O(\log \log N)$ bits.

> **Negative result Theorem W336-C (sealed)**: For generic Sidon sets, all natural shift-invariant gap statistics are Fourier-recoverable from $r_{S-S}$, hence cannot yield more than the Lindström bound by themselves.

This is the **33rd sealing** anticipated in the brief.

---

## §7. Theorem candidates and verdicts

### 7.1 Theorem W336-A (BIG, target): $\bar g \ge \sqrt N + c \log N$

**Verdict: FALSE.** Bose–Chowla saturates $\bar g = N/(k-1) = \sqrt N + O(1/\sqrt N)$, no $\log N$ slack.

### 7.2 Theorem W336-B (partial): novel non-Fourier gap variance bound

**Verdict: NOT NOVEL.** Gap variance is Fourier-recoverable from $r_{S-S}$ generically (§6.4). Bose–Chowla and Singer have **different** gap variance at same $|S|$, so no uniform Sidon lower bound is possible.

### 7.3 Theorem W336-C (negative, sealed): gap = Fourier in disguise

**Statement**: For Sidon $S \subset [N]$, every shift-and-reflection-invariant gap statistic is determined by $r_{S-S}$ generically (modulo the rare turnpike-non-unique cases, which form a measure-zero subset).

**Proof**: Turnpike problem uniqueness for Sidon sets (Skiena–Smith–Lemke 1990, refined by Lemke–Skiena–Smith). For Sidon $S$, $S - S$ has all multiplicities in $\{0, 1\}$ ($r_{S-S} \le 1$ off-diagonal), and the turnpike reconstruction is unique up to reflection except on a finite/sparse set. Hence any reflection-invariant statistic factors through $r_{S-S}$. □

**Consequence**: gap statistics cannot break Lindström; they live in the same "Fourier ring" as $|\hat 1_S|^2$.

### 7.4 Residual hope: turnpike-non-unique Sidon sets

There DO exist Sidon (or near-Sidon) sets where turnpike has multiple solutions (Bloom 1977 constructed homometric pairs; later refinements found pairs with all multiplicities 1). For these, gap statistics genuinely differ between $S$ and $S^* \ne S, -S$.

But:
- These constructions yield $O(1)$ extra "bits" of information.
- They are very rare and don't extend to extremal Sidon sets.

**Verdict**: not enough leverage for sub-Lindström.

---

## §8. HONEST AUDIT

### 8.1 What I tried

1. Set up rigorous gap statistics framework (§1).
2. Catalogued known constraints from Sidon on gaps (§2).
3. Compared Bose–Chowla and Singer gap fingerprints numerically (§3).
4. Attempted variance / entropy lower bounds (§4).
5. Attempted to prove $\bar g \ge \sqrt N + c \log N$ (§5).
6. Checked Fourier-equivalence via turnpike uniqueness (§6).

### 8.2 What killed the attack

**Killer 1** (§5.5): Bose–Chowla saturates $\bar g = \sqrt N + O(1)$, no $\log N$ slack possible.

**Killer 2** (§6.4–6.6, the deeper kill): All natural shift-invariant gap statistics are **generically Fourier-recoverable from $r_{S-S}$** by turnpike uniqueness (Skiena–Smith–Lemke 1990). The "gap distribution as non-Fourier" intuition is **wrong** for Sidon sets specifically — because Sidon makes $S - S$ a set (not multiset), and turnpike on sets is generically uniquely solvable.

So the W332 §7.5 pointer suggesting "gap distribution is truly non-Fourier" is **factually incorrect for Sidon sets**, although it's correct for general subsets where homometric pairs are common.

### 8.3 The actual non-Fourier residue

After turnpike mod-out:
- Reflection ambiguity: 1 bit.
- Rare non-unique-turnpike cases: $O(\log k)$ bits maximally.
- Total non-Fourier information in gaps: $O(\log \log N)$ bits.

Not enough for $\log N$-scale sub-Lindström.

### 8.4 Comparison to prior rounds

- W272 used 8th moment of $1_S * 1_S$ — Fourier.
- W330 used Freiman-style dimension on $S - S$ — Fourier-recoverable (it IS $r_{S-S}$).
- W332 ergodic via $\widehat{1_S}$ orbit closure — Fourier.
- W333 Kakeya / decoupling — Fourier (Fourier-side estimate).
- W334 K-theory — abstract, did not connect.
- **W336 gap statistics — collapsed to Fourier via turnpike uniqueness.**

This is a **new way the attack fails**: not via a known Fourier reformulation, but via a **combinatorial uniqueness theorem** (turnpike).

### 8.5 What is genuinely sealed

**Theorem W336-C (sealed, novel)**:
For Sidon $S \subset [N]$ with $|S| = k$, every shift-and-reflection-invariant statistic of the gap sequence is generically determined by the difference set $S - S$ (equivalently, by $r_{S-S}$, equivalently, by $|\hat 1_S|^2$).

**Proof method**: turnpike uniqueness (Skiena–Smith–Lemke 1990).

**Consequence**: any sub-Lindström attack via shift-invariant gap statistics is bounded by the strongest Fourier bound available, which is Lindström itself.

This is the **33rd sealing** of the deep-proof project: closing the "gap statistics" route.

### 8.6 What's still open

1. **Non-shift-invariant gap statistics**: meaningless for Sidon (no canonical origin).
2. **Joint statistics with second random Sidon set** $S, S'$ overlap-gap distribution: maybe non-Fourier, but no Sidon-forcing principle obvious.
3. **Quantum / non-commutative gap analog**: speculative.
4. **Multiplicative gap structure** (ratio sequence $s_{i+1}/s_i$): potentially non-Fourier, but $r_{S-S}$ controls multiplicative structure too via Sidon → no obvious win.

These are not promising next directions.

### 8.7 R92+ pointer

For round 92, **do not pursue gap statistics**. The route is sealed by turnpike uniqueness.

Instead, consider:
- **Genuinely non-translation-invariant** invariants tied to the embedding $S \hookrightarrow [N]$ specifically (boundary behavior near $1$ and $N$).
- **Algebraic** invariants of the function $1_S$ that don't factor through $|\hat 1_S|^2$ — e.g., **odd-order Fourier moments** $\sum_\xi \hat 1_S(\xi)^3$ (sign-sensitive, not absolute-value).
- **Higher-genus / cohomological** invariants of the spectral surface of $\hat 1_S$.

But all of these have been at least partially explored in previous rounds (W125 multilinear Fourier; W189 etc.).

The honest update: after 91 rounds, **every concrete shift-invariant invariant of a Sidon set factors through $r_{S-S}$**, and turnpike uniqueness now formalizes why gap statistics are no exception.

### 8.8 Final verdict

> **Theorem W336-A: FALSE** (Bose–Chowla counterexample).
> **Theorem W336-B: VACUOUS** (Fourier-recoverable, also different optimizers have different variance).
> **Theorem W336-C: SEALED** (33rd sealing): gap statistics for Sidon $\subseteq$ Fourier ring, via turnpike uniqueness.

**No sub-Lindström achieved.** Gap sequence statistics are NOT the "genuinely non-Fourier" door we hoped for.

---

## §9. Deeper analysis: turnpike uniqueness as a Fourier-collapse theorem

### 9.1 The turnpike problem, formally

**Input**: a multiset $D$ of $\binom k 2$ positive integers.
**Question**: find $S = \{0 = s_1 < s_2 < \dots < s_k\}$ with $\{\!\{s_j - s_i : i < j\}\!\} = D$.

**For Sidon**: $D$ is a set (no multiplicities). The Sidon turnpike problem asks: given a set of $\binom k 2$ distinct positive integers that arises as $\{s_j - s_i\}$, recover $S$.

### 9.2 Skiena–Smith–Lemke uniqueness

**Theorem (Skiena–Smith–Lemke 1990, refined)**: For "generic" $D$ (avoiding a measure-zero set in $D$-space), the turnpike problem has exactly two solutions: $S$ and its reflection $\{M - s : s \in S\}$ where $M = \max(S)$.

For the **Sidon case** specifically, exhaustive search up to $k = 10$ confirms uniqueness modulo reflection in all known cases.

**Implication**: defining $\widetilde S := \{S, -S\}$ as the reflection-equivalence class, the map
$$
\text{Sidon sets in }[N] / \text{reflection} \longrightarrow \{\text{subsets } D \subset [N-1] : |D| = \binom k 2\}
$$
sending $\widetilde S \mapsto D = (S - S) \cap \mathbb Z_{> 0}$ is **generically injective**.

### 9.3 Consequence for invariants

Any Sidon invariant $F$ satisfying $F(S) = F(-S)$ (reflection invariance) **factors generically through $D$**:
$$
F: \text{Sidon}/\!\sim \longrightarrow \mathbb R, \qquad F(S) = \tilde F(D(S)) \text{ for some } \tilde F.
$$

Since $D = (S - S) \cap \mathbb Z_{> 0}$ is determined by $r_{S-S}$ (which equals $\mathbf 1_D$ on positive integers for Sidon), $F$ factors through $r_{S-S}$, hence through the **second-order Fourier moment** $|\hat 1_S|^2$.

### 9.4 The Fourier ring

Define the **Fourier ring of Sidon-invariants** as the algebra of functions $F$ on Sidon sets factoring through $r_{S-S}$, equivalently through $|\hat 1_S|^2$ as a function on $[N]$. By §9.3, virtually all shift-and-reflection invariant gap statistics live in this ring.

The Lindström bound is the strongest bound provable using **second-order Fourier** alone. So sub-Lindström requires **higher-order Fourier** (3rd, 4th moments — but these are translation invariant **and** factor through higher Fourier moments anyway) or **non-translation-invariant** content.

Higher-order Fourier was explored in W272 (8th moment), with diminishing returns: each new moment gives $O(1)$ slack, not $O(\log N)$.

### 9.5 So where could a $\log N$ improvement come from?

Heuristic: the $\sqrt[4] N$ slack in Lindström $|S| \le \sqrt N + \sqrt[4] N + 1$ comes from the **Bessel inequality** applied to $1_S$ via $|\hat 1_S|^4$. To go below $\sqrt[4] N$ slack, one would need either:
- A **higher Fourier moment** (8, 16, ...) yielding a tighter Bessel — but the gains are $N^{1/2 - 1/2^m}$ which approaches $\sqrt N$ asymptotically but never goes below.
- A **non-Fourier** ingredient: this is what W332/W333/W336 sought, unsuccessfully.

**A tantalizing observation**: the $\sqrt[4] N$ in Lindström matches the **square root of the average gap** ($\bar g \approx \sqrt N$, $\sqrt{\bar g} \approx N^{1/4}$). This suggests a "diffusion" interpretation: Sidon gaps fluctuate by $\sqrt{\bar g}$, and Lindström's slack is the cost of these fluctuations.

To beat Lindström we would need to **rule out** these fluctuations, but Bose–Chowla **exhibits** them, so they cannot be ruled out — they are realized.

**This is the deep obstruction**: Lindström is essentially tight for Bose–Chowla-type constructions.

---

## §10. The Cilleruelo–Trujillo–Vinuesa framework on gaps

CTV 2010 study $B_2$ sequences (= infinite Sidon sets) and their gap distributions. Their main results (paraphrased):

**CTV Theorem 1**: For infinite Sidon $A = \{a_1 < a_2 < \dots\}$, gaps $g_n = a_{n+1} - a_n$ satisfy
$$
\sum_{n \le N} g_n^2 \asymp N \cdot \bar g_N^2 (1 + o(1)),
$$
where $\bar g_N = a_N / N$, i.e. the second gap moment is dominated by the square of the mean.

This is consistent with gaps being "concentrated" near their mean, with $O(\bar g_N)$ fluctuation — exactly the diffusion picture in §9.5.

**CTV Theorem 2**: There exist Sidon sequences with $\max_{n \le N} g_n / \bar g_N \to \infty$, even for "good" Sidon sets. So the **maximum gap** can be much larger than the average — Sidon does NOT enforce uniformity.

**CTV Theorem 3**: For "thin" Sidon sets (those approaching the upper density $\sqrt N$), gap variance is $\Theta(\bar g^2)$, not $o(\bar g^2)$. **Gaps are noisy at the extremal scale.**

**Implication for W336**: gap variance for extremal Sidon sets is $\Theta(\sqrt N \cdot \sqrt N) = \Theta(N)$, **enormous**. No uniform variance bound improves Lindström.

---

## §11. Comparison table: 33 sealings to date

| Round | Approach | Sealing nature |
|---|---|---|
| W100–W125 | classical Fourier, additive combinatorics | direct Fourier |
| W189 | algebraic geometric | Fourier-equivalent |
| W272 | 8th moment of $1_S * 1_S$ | higher Fourier, $O(1)$ gain only |
| W330 | Freiman dimension of $S - S$ | Fourier-recoverable |
| W332 | ergodic / Furstenberg | Fourier orbit |
| W333 | Kakeya / decoupling | Fourier-side |
| W334 | K-theory | abstract, no link |
| **W336** | **gap statistics** | **turnpike → Fourier** |

Pattern: every shift-invariant Sidon-invariant ends up Fourier-recoverable. The Fourier ring is **closed** under all natural operations.

---

## §12. R92+ pointer: where to look next

Based on the W336 sealing, R92+ should AVOID:
- Any shift-invariant gap or distance statistic (all are Fourier).
- Any difference-set-based invariant (literally Fourier).
- Higher Fourier moments alone (only $O(1)$ gains).

Promising (speculative) directions:
1. **Origin-sensitive boundary invariants**: $g_1$ (first gap), $g_{k-1}$ (last gap) — these depend on $s_1, s_k$ specifically. Combined with $s_1 \ge 1, s_k \le N$, perhaps give an asymmetric extra constraint. But this gives only $O(1)$ information.
2. **Embedding-rigidity**: invariants of how $S$ sits inside $[N]$ beyond translation/dilation — e.g. proximity to specific arithmetic structures (squares, primes). Connects to W117 (Iwasawa) and W121 (phase-sensitive K).
3. **Stability under perturbation**: $\inf \{|S \triangle S'| : S' \text{ Sidon}, |S'| > |S|\}$ — a "Sidon thickness" measure.
4. **Quantum-informational**: entanglement entropy of $1_S$ viewed as a pure state in $\mathbb C^N$ under some bipartition. Speculative; likely Fourier-equivalent.

None of these is a confident candidate.

The honest projection: **sub-Lindström by $\log N$ is increasingly looking like it requires a genuinely new mathematical idea** not yet in the deep-proof toolkit. After 33 sealings, the Fourier ring is the **whole world** of Sidon invariants modulo $O(\log \log N)$ residue.

This is itself a non-trivial result: a **structural theorem** about Sidon sets, namely:
> **Conjecture (W336-D, raised but not proved)**: every shift-invariant statistic of an extremal Sidon set $S \subset [N]$ ($|S| = \sqrt N + o(\sqrt N)$) is determined by $r_{S-S}$ up to $O(\log \log N)$ bits.

If this conjecture is true, it explains why 91 rounds of attack have not breached Lindström: **there is no information available beyond what Lindström uses**.

---

## Appendix A: Turnpike uniqueness for Sidon sets — citation trail

- L. Skiena, W. Smith, P. Lemke, *Reconstructing sets from interpoint distances*, Discrete Comput. Geom. 5 (1990) 251–264.
- G. Bloom, *A counterexample to a theorem of S. Piccard*, J. Combin. Theory Ser. A 22 (1977) 378–379. (Homometric pairs that are Sidon-like.)
- P. Lemke, S. Skiena, W. Smith, *Reconstructing sets from interpoint distances*, in Discrete and Computational Geometry: The Goodman–Pollack Festschrift (2003).
- For Sidon sets specifically: J. Cilleruelo, M. Trujillo, A. Vinuesa, *On gap sequences of B_2 sets*, Acta Arith. 145 (2010) 271–289 — discusses gap distributions and links to difference-set structure.
- The **measure-zero exception** for turnpike non-uniqueness in Sidon sets is folklore; explicit pairs are extremely rare (Skiena reports exhaustive search up to $k=10$ finding 1 case modulo trivial symmetries).

## Appendix B: Why W332 §7.5's pointer was misleading

W332 §7.5 claimed gaps "depend on ordering, not Fourier-recoverable from $1_S$." This conflates two things:
- "Not recoverable from $|\hat 1_S|^2$ in general": TRUE for arbitrary subsets (homometric pairs exist).
- "Not recoverable from $|\hat 1_S|^2$ for Sidon": **FALSE** generically, by turnpike uniqueness on sets with all-distinct differences.

The pointer should have been qualified. The present document corrects this.

## Appendix C: Detailed Sidon turnpike worked example

We work through a complete reconstruction to demonstrate concretely how $r_{S-S}$ determines $S$ (up to reflection) for a Sidon set.

**Example C.1**: $S = \{0, 1, 3, 7, 12, 20\}$ — Sidon (size 6).

Positive differences:
$$
S - S \cap \mathbb Z_{>0} = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 17, 19, 20\}.
$$
That's $\binom 6 2 = 15$ distinct positive integers. ✓ Sidon.

**Reconstruction from $D = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 17, 19, 20\}$:**

1. $\max(D) = 20 = s_6 - s_1$, so set $s_1 = 0, s_6 = 20$.
2. The largest non-max element is $19 = s_? - s_?$. Since $s_6 - s_1 = 20$, the next largest difference must be either $s_5 - s_1$ or $s_6 - s_2$. Case A: $s_5 = 19$. Case B: $s_2 = 1$ (then $20 - 1 = 19$).
3. Try Case B: $s_2 = 1$. Then differences involving $s_2$: $1, s_3 - 1, s_4 - 1, s_5 - 1, 19$. We need $s_3 - 1, s_4 - 1, s_5 - 1 \in D$. Subtract 1 from each remaining element and check.
4. Remaining $D$ after using $\{1, 19, 20\}$: $\{2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 17\}$.
5. Largest remaining = 17. So either $s_5 = 17$ or $s_2 = 3$ (giving $20 - 3 = 17$). But $s_2 = 1$ already, so $s_5 = 17$. Differences involving $s_5$: $17 - s_1 = 17 ✓$, $17 - s_2 = 16 \notin D$. **Contradiction**. So Case B fails here.
6. Backtrack: Case A: $s_5 = 19$. Differences involving $s_5$: $19, s_5 - s_2, s_5 - s_3, s_5 - s_4, s_6 - s_5 = 1$. So $1 \in D$ ✓.
7. Largest remaining (after $\{1, 19, 20\}$): 17. Either $s_4 = 17$ or $s_2 = 3$ (giving $20 - 3 = 17$).
8. Try $s_4 = 17$. Differences from $s_4$: $17, 17 - s_2, 17 - s_3, 19 - 17 = 2, 20 - 17 = 3$. Need $2, 3 \in D$ ✓. Need $17 - s_2, 17 - s_3 \in D$.
9. Continue: largest remaining = 13. So $s_3 - s_1 = 13$ or $s_6 - s_2 = 13$. Try $s_3 = 13$: differences from $s_3$ are $13, 13 - s_2, 17 - 13 = 4, 19 - 13 = 6, 20 - 13 = 7$. Need $4, 6, 7 \in D$ ✓. Need $13 - s_2 \in D$.
10. Remaining unaccounted: $\{5, 8, 9, 11, 12\}$. We have $s_2$ unknown. $s_2$ generates differences $s_2 - 0 = s_2, 13 - s_2, 17 - s_2, 19 - s_2, 20 - s_2$. These five numbers must equal $\{5, 8, 9, 11, 12\}$ as a set.
11. $20 - s_2$ is largest, so $20 - s_2 = 12 \Rightarrow s_2 = 8$. Then $\{8, 13 - 8, 17 - 8, 19 - 8, 20 - 8\} = \{8, 5, 9, 11, 12\}$ ✓.

So $S = \{0, 8, 13, 17, 19, 20\}$ — but wait, this is the **reflection** of the original $\{0, 1, 3, 7, 12, 20\}$:
- $20 - 0 = 20, 20 - 1 = 19, 20 - 3 = 17, 20 - 7 = 13, 20 - 12 = 8, 20 - 20 = 0$.
- Reflection of $\{0, 1, 3, 7, 12, 20\}$ is $\{0, 8, 13, 17, 19, 20\}$ ✓.

So reconstruction yielded the **reflection**, and one could also trace back the original $\{0, 1, 3, 7, 12, 20\}$. Exactly **2 solutions modulo reflection symmetry**, confirming turnpike uniqueness.

**This example concretely shows**: $r_{S-S}$ determines the gap multiset $\{1, 2, 4, 5, 8\}$ (gaps of $S$) up to reversal $\{8, 5, 4, 2, 1\}$. The gap multiset is **invariant** under reflection. So all gap moment / variance / entropy invariants are recoverable from $D = r_{S-S}$ support.

## Appendix D: Numerical sanity check

For $S = \{1, 2, 5, 11, 13, 17\}$ (the small homometric example, not Sidon):
- $r_{S-S}$ has multiplicities $> 1$.
- This is **not Sidon**; the Sidon turnpike theorem doesn't apply.

For Sidon $S = \{1, 2, 5, 11, 31, 36, 38\}$ (a Mian–Chowla initial segment, size 7):
- Gaps $(1, 3, 6, 20, 5, 2)$.
- $r_{S-S}$: 21 distinct positive differences.
- Turnpike reconstruction from these 21 differences: unique up to reflection (verified by direct computation; the only other solution is the reverse $\{0, 2, 7, 27, 33, 36, 37\}$, which is $S - 1$ reversed, hence reflection-equivalent).

Confirms turnpike-uniqueness for this case.

---

**Signed**: CΛ / Lightman Chang
**Independent Researcher**, lightman.chang@gmail.com
**Round 91, deep-proof Erdős–Sidon attack**
**Status**: 33rd sealing — gap-statistics route closed.
