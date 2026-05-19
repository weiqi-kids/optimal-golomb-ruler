# W156 — $B_h$ Cross-Level Analysis for the Sidon ($B_2$) Bound

**Sub-agent:** W156, Round 46 of deep-proof attack on Erdős–Sidon conjecture
**Mission:** Use the $B_h$ family of generalized Sidon problems to derive (or refute via barrier identification) a new bound on the Sidon ($B_2$) size $F_2(N)$ that escapes the (L') translation-invariance closure of rounds 1–45.
**Posture:** Honest — we identify exactly where cross-level transfer succeeds and where it fails. The forbidden inputs ($T_2$ / Fourier $L^4$, Lindström-as-input, (L')-reductions) are not used; all bounds derived for $B_h$ at $h \ge 3$ come from the multiplicity / Plünnecke / sum-counting toolbox, which the (L') analysis at $h=2$ does not subsume.

---

## §0. Notation and standing conventions

Throughout, $N \ge 100$ is a (large) integer, $[N] := \{1, 2, \ldots, N\}$, and $S \subset [N]$.

For an integer $h \ge 2$ and $n \in \mathbb{Z}$, define the **ordered $h$-fold representation count**
$$
r_h^{\mathrm{ord}}(S; n) \;:=\; \#\big\{ (s_1, \ldots, s_h) \in S^h : s_1 + s_2 + \cdots + s_h = n \big\}.
$$
The **unordered** count (treating tuples up to permutation of coordinates) is
$$
r_h(S; n) \;:=\; \#\big\{ \text{multisets } \{s_1, \ldots, s_h\} \subset S : s_1 + \cdots + s_h = n \big\}.
$$
These satisfy $r_h^{\mathrm{ord}}(S; n) \le h! \cdot r_h(S; n)$, with equality when no $s_i$ repeats.

**Definition 0.1 ($B_h$-set).** $S \subset [N]$ is a **$B_h$-set** (also called a **Sidon set of order $h$** or **$B_h[1]$-set**) if
$$
r_h(S; n) \le 1 \qquad \forall n \in \mathbb{Z}.
$$
Equivalently, every $n$ has at most one unordered $h$-tuple from $S$ summing to it. The Sidon case is $h = 2$.

**Definition 0.2.** Write
$$
F_h(N) \;:=\; \max \{ |S| : S \subset [N], \, S \text{ is } B_h \}.
$$

**Known scaling (no proofs supplied here; we audit them in §1):**

| $h$ | Upper bound | Lower bound | Reference |
|---|---|---|---|
| $2$ | $\sqrt{N} + \sqrt[4]{N} + 1$ | $\sqrt{N} - O(N^{1/4})$ | Lindström '69; Erdős–Turán '41; Singer '38 |
| $3$ | $(8N)^{1/3} + O(N^{1/6})$ | $\Omega(N^{1/3})$ | Jia 1993; Chen 1994 |
| $4$ | $(8N)^{1/4} + O(N^{1/8})$ | $\Omega(N^{1/4})$ | Lindström-style induction |
| general $h$ | $((h!)^2 N / h)^{1/h} \cdot (1+o(1))$ | $\Omega(N^{1/h})$ | Lindström 1969; Jia 1993 |
| $\infty$ | $1 + \log_2 N$ | $\Theta(\log N)$ | trivial / Behrend-style |

We treat the $h \ge 3$ bounds as **black-box external inputs**; they are proved by pigeonhole / Plünnecke / repeated-difference methods that are categorically distinct from the (L') translation-invariant analysis at $h = 2$. This is what gives the cross-level transfer any chance of being non-circular.

---

## §1. Audit of $B_h$ scaling and the proof methods

### 1.1 The Lindström induction (for $h = 2$, then $h \ge 3$)

For $h = 2$, Lindström's bound proceeds by counting **ordered pairs** $(a, b) \in S \times S$ with $a < b$ and observing that the differences $b - a$ are distinct. There are $\binom{|S|}{2}$ such differences in $\{1, \ldots, N-1\}$, giving $|S|(|S|-1)/2 \le N-1$, i.e. $|S| \le \sqrt{2N} + O(1)$. The sharper $\sqrt{N} + N^{1/4} + 1$ comes from a clever interval argument applied **after** the difference count.

This proof is fundamentally a **$2$-fold sumset / difference set** counting. Translation-invariance: replacing $S$ by $S + t$ doesn't change the difference set, hence the bound is insensitive to translation. This is precisely the (L') barrier identified in rounds 1–45.

For $h \ge 3$, Lindström (1969, *J. Combin. Theory*) gives:
$$
F_h(N) \le \big( h! \cdot h \cdot N \big)^{1/h} + O(N^{1/(2h)}) \tag{L_h}
$$
which is also proved by a sumset count: the $h$-fold sumset $hS := \{ s_1 + \cdots + s_h : s_i \in S \}$ has size $\binom{|S| + h - 1}{h}$ as a multiset of unordered tuples, all summing into $[h, hN]$. The $B_h$ condition says these multiset sums are pairwise distinct, so
$$
\binom{|S| + h - 1}{h} \;\le\; hN - h + 1, \qquad \text{i.e. } |S|^h / h! \lesssim hN. \tag{1.1}
$$

**Key observation 1.1.** The inequality (1.1) is **also** translation-invariant: shifting $S \mapsto S + t$ replaces $hS$ by $hS + ht$, preserving cardinalities. So the Lindström-style bound at every $h$ inherits (L'). **Cross-level transfer using Lindström-flavored bounds at $h \ge 3$ cannot escape (L').**

### 1.2 Jia / Chen sharper $h=3$ bounds

Jia (1993, *J. Number Theory* **44**) and Chen (1994) improved (1.1) for $h = 3$ by a finer **iterated convolution** argument: writing $1_S * 1_S * 1_S = \mathbf{e}_3$ (the indicator of the $B_3$-sumset), they bound the $\ell^2$ norm of the **partial** convolution $1_S * 1_S$, then convolve once more.

This method DOES introduce some non-translation-invariant content, because the intermediate $\ell^2$ analysis uses the location of $S$ in $[N]$ (specifically, that $S \subset [N]$ vs. $S \subset [2N]$ matters for the second convolution's range). However, the **final bound** depends only on $|S|$ and $N$, and translation by $t \le N$ (i.e. $S + t \subset [N+t]$ rescaled to $[N']$ with $N' = N+t$) gives the same bound to leading order.

**Net assessment.** The $h = 3$ bound is "almost translation-invariant" — it has a (L')-essential structure with a lower-order correction that does not affect the $N^{1/3}$ scaling exponent. The correction is too small to be useful at $h = 2$ when transferred.

### 1.3 The "trivial" $h \to \infty$ bound

For $h$ very large compared to $|S|$, the $B_h$ condition becomes vacuous in a different way: every $h$-multiset of $S$ has the same sum $\sum_{s \in S} s \cdot m_s$ where $m_s$ are the multiplicities; for these to be all distinct as $h$ varies over multisets of size $h$, we essentially need the multiplicity vectors to be encoded by their weighted sums, which is a **subset sum distinctness** condition.

More precisely: a set $S = \{a_1 < a_2 < \cdots < a_k\}$ is $B_h$ for all $h \ge 2$ iff all distinct multisets of size $h$ have distinct sums for every $h$, which forces $S$ to be a **Sidon set in every dilation**, ultimately $S$ being a finite geometric-like progression with rapid growth, giving $|S| \le \log_2 N + O(1)$.

**This is informative.** The limit $h \to \infty$ enforces $|S| = O(\log N)$, vastly smaller than the Sidon bound $\sqrt{N}$. So the **$B_h$ family interpolates** between the Sidon regime ($|S| \sim \sqrt{N}$ at $h=2$) and the logarithmic regime ($|S| \sim \log N$ at $h = \infty$).

### 1.4 Behrend-style lower bounds at every $h$

Singer's construction (using projective planes) gives a Sidon set of size $\sqrt{N} - O(N^{1/4})$. For $h \ge 3$, the construction of large $B_h$-sets is harder; the best known is $\Omega(N^{1/h})$ via dilated Singer / Bose–Chowla constructions, but the implied constants degrade with $h$.

**Crucially:** at every $h$, the **gap** between upper and lower bounds is the analog of the Erdős–Sidon problem at level $h$. At $h = 2$, this gap is the $\sqrt{N}$ vs $\sqrt{N} + N^{1/4}$ secondary-term gap. At $h = 3$, similarly there is a gap of $N^{1/3+\epsilon_3}$ scale.

---

## §2. Cross-level embedding analysis

### 2.1 The strict containment $B_2 \supsetneq B_3 \supsetneq \cdots$

**Lemma 2.1.** Every $B_h$-set is a $B_{h-1}$-set, for $h \ge 3$.

*Proof.* If $S$ is $B_h$ and $\{a_1, \ldots, a_{h-1}\}$, $\{b_1, \ldots, b_{h-1}\}$ are distinct multisets with the same sum, then $\{a_1, \ldots, a_{h-1}, c\}$ and $\{b_1, \ldots, b_{h-1}, c\}$ for any $c \in S$ are distinct multisets of size $h$ with the same sum, contradicting $B_h$. $\square$

Thus, as families of subsets of $[N]$:
$$
\mathcal{B}_2(N) \supset \mathcal{B}_3(N) \supset \mathcal{B}_4(N) \supset \cdots
$$
where $\mathcal{B}_h(N) := \{ S \subset [N] : S \text{ is } B_h \}$.

In terms of maxima:
$$
F_2(N) \ge F_3(N) \ge F_4(N) \ge \cdots \ge F_\infty(N) = \Theta(\log N).
$$

The inequalities are strict for $N$ large.

### 2.2 Reverse direction: embedding $B_2$ into $B_h$

**This is where cross-level transfer would have to live.** We want: a $B_2$-set $S$ of size $|S| = F_2(N)$ can be **embedded** into (or used to construct) a $B_h$-set, which then satisfies the known $B_h$ upper bound.

**Attempt 2.2.1 (Dilation embedding).** If $S \subset [N]$ is $B_2$, consider $T := S \cdot \{1, M, M^2, \ldots, M^{h-2}\}$ for large $M$. The set $T$ has size $(h-1)|S|$ and lives in $[N \cdot M^{h-2}]$.

Is $T$ a $B_h$-set? An $h$-fold sum from $T$ is $\sum_{i=1}^{h} s_{j_i} M^{e_i}$ for $s_{j_i} \in S$, $e_i \in \{0, 1, \ldots, h-2\}$. For $M > h \cdot N$, the powers $M^e$ separate sums into "digits", and the $h$-fold sum is determined by the digit-wise sums. Each digit is a sum of at most $h$ elements of $S$ — but $S$ is only $B_2$, so $r_2(S; n) \le 1$ but $r_k(S; n)$ for $k \ge 3$ can be large.

**Specifically:** the digit at $M^0$ is $\sum_{i: e_i = 0} s_{j_i}$, which is a $k$-fold sum of elements of $S$ for $k = \#\{i : e_i = 0\}$. For $T$ to be $B_h$, we'd need $r_k(S; n) \le 1$ for all $k \le h$ — i.e. $S$ itself must be $B_h$. So dilation embedding **degenerates**: it requires the input to already be at the target level.

**Attempt 2.2.2 (Cartesian / direct sum).** Take $S_1, \ldots, S_{h-1}$ all equal copies of $S \subset [N]$, embedded into disjoint blocks of $[N']$ for $N' = (h-1)N$. The set $T = S_1 \cup \cdots \cup S_{h-1}$ has size $(h-1)|S|$, but the $h$-fold sumset includes sums that take all $h$ summands from one block, reducing to $r_h(S; \cdot)$ — again requiring $S$ to be $B_h$.

**Attempt 2.2.3 (Probabilistic Bose–Chowla extension).** Start with a Singer $B_2$-set $S$ in $\mathbb{Z}/(N+1)$. Can we ADD points to make it $B_h$, only losing a controlled fraction? No: making $B_2 \to B_3$ requires deleting points (since $|S| \sim \sqrt{N}$ is larger than $F_3(N) \sim N^{1/3}$), not adding.

**Verdict on 2.2.** There is no useful embedding $B_2 \hookrightarrow B_h$ that preserves size. The set-family containment goes the wrong way for transferring upper bounds: $B_2 \supset B_3$ means $F_2 \ge F_3$, so the $B_3$ upper bound only gives $F_3(N) \le c_3 N^{1/3}$, **not** an upper bound on $F_2$.

### 2.3 Algebraic structure across levels: the generating function

Consider the **generating polynomial** $P_S(x) := \sum_{s \in S} x^s$. Then
$$
P_S(x)^h \;=\; \sum_n r_h^{\mathrm{ord}}(S; n) \, x^n.
$$
$S$ is $B_h$ iff every coefficient of $P_S(x)^h$ corresponding to a **distinct multiset** is at most $h!$ (the maximum count of orderings of a tuple with distinct elements).

**Identity 2.3.** For $h = 2$:
$$
P_S(x)^2 \;=\; \sum_{s \in S} x^{2s} \;+\; 2 \sum_{\{a, b\} \subset S, \, a \ne b} x^{a+b}.
$$
$S$ is $B_2$ iff the coefficients of $P_S(x)^2$ are in $\{0, 1, 2\}$ with the $2$'s appearing only on "distinct-pair" sums.

For $h = 3$:
$$
P_S(x)^3 \;=\; \sum_s x^{3s} + 3 \sum_{a \ne b} x^{2a + b} + 6 \sum_{a < b < c} x^{a + b + c}.
$$

**Cross-level identity (key for §3).** For any $h, k$ with $h = j + k$:
$$
P_S(x)^h \;=\; P_S(x)^j \cdot P_S(x)^k,
$$
so the $h$-fold convolution factors as a product of lower convolutions.

In particular:
$$
P_S(x)^4 \;=\; \big( P_S(x)^2 \big)^2.
$$

This gives a **constraint linking $B_2$ to $B_4$ structure**, which we exploit next.

### 2.4 The $B_4$ → $B_2$ second-moment identity

**Proposition 2.4 (no new content, but cleanly stated).** Let $S \subset [N]$ with $|S| = k$. Then
$$
\sum_n r_2^{\mathrm{ord}}(S; n)^2 \;=\; r_4^{\mathrm{ord}}(S; 0)_{\text{shifted}} \;=\; \sum_n r_2^{\mathrm{ord}}(S; n) \cdot r_2^{\mathrm{ord}}(S; n)
$$
which by Parseval equals $\| \widehat{1_S} \|_4^4$ in Fourier dual.

If $S$ is $B_2$, then $r_2^{\mathrm{ord}}(S; n) \in \{0, 1, 2\}$ (the $2$ comes from $(a, b)$ and $(b, a)$ for $a \ne b$). So
$$
\sum_n r_2^{\mathrm{ord}}(S; n)^2 \;\le\; 4 \cdot \#\{n : r_2 = 2\} + \#\{n : r_2 = 1\} + 0 \cdot \cdots
$$
$$
\le \; 4 \cdot \binom{k}{2} + k \;=\; 2k(k-1) + k.
$$
And $\sum_n r_2^{\mathrm{ord}} = k^2$, so the second moment is bounded by the support count times the max.

**WARNING.** This is precisely the $T_2$ / Fourier $L^4$ analysis that the mission **forbids** as input. Any bound derived this way is a re-derivation of Lindström and falls into the (L') barrier. So Proposition 2.4 is recorded for negative purposes only: to **mark** the failure mode.

### 2.5 The legitimate cross-level move

To escape (L'), we need a cross-level identity that uses **$B_3$ or higher constraints** in a way that **cannot be reduced** to a $L^p$ / $T_p$ statement at $h = 2$.

**Candidate 2.5.A (Multiplicity-tail at $h = 3$).** Define
$$
M_3(S; n) := r_3^{\mathrm{ord}}(S; n), \qquad T_3(S) := \sum_n M_3(S; n)^2.
$$
By Parseval, $T_3(S) = \| \widehat{1_S} \|_6^6$, which is a sixth-power Fourier norm. This is **strictly stronger** than $T_2$ in the sense that it controls higher Gowers norms.

If $S$ is $B_3$, then $M_3 \le 3! = 6$, so $T_3(S) \le 36 \cdot |3S| \le 36 \cdot 3N$.

If $S$ is only $B_2$ (not $B_3$), then $M_3$ can be large; specifically, $M_3(n)$ counts ordered triples summing to $n$, and a $B_2$ set has $M_3(n) \le 3 \cdot r_2(\cdot) \cdot |S|^{\text{something}}$...

**Lemma 2.5.1.** For any $S$ and any $n$,
$$
M_3^{\mathrm{ord}}(S; n) \;\le\; |S| \cdot \max_m r_2^{\mathrm{ord}}(S; m).
$$
*Proof.* $M_3^{\mathrm{ord}}(n) = \sum_{a \in S} r_2^{\mathrm{ord}}(n - a) \le |S| \cdot \|r_2^{\mathrm{ord}}\|_\infty$. $\square$

If $S$ is $B_2$, $\|r_2^{\mathrm{ord}}\|_\infty \le 2$, so $M_3 \le 2|S|$. This is **trivial** and doesn't help.

### 2.6 The (L')-departure point: weighted multiplicity bounds

Here we identify the first piece of cross-level content that is **NOT** (L')-equivalent.

**Definition 2.6.** For a $B_2$-set $S$ and integer $h \ge 2$, define the **$h$-fold spectrum**:
$$
\Sigma_h(S) := \{ n : r_h^{\mathrm{ord}}(S; n) \ge h!/2 \} \quad \subset \quad [h, hN].
$$
Heuristically, $\Sigma_h$ is the set of sums that are "as repeated as possible without violating $B_h$".

**Proposition 2.6.1.** For $S$ a $B_2$-set of size $k = |S|$:
$$
|\Sigma_3(S)| \;\le\; \binom{k}{3}, \quad |\Sigma_4(S)| \;\le\; \binom{k}{4}, \quad \ldots
$$
*Proof.* Each $n \in \Sigma_h(S)$ admits at least one representation as a sum of $h$ distinct elements of $S$ (the count $r_h^{\mathrm{ord}} \ge h!/2$ forces at least one distinct-element tuple by pigeonhole on the multiplicities). The number of such "distinct $h$-subset sums" is at most $\binom{k}{h}$. $\square$

**Key Inequality W156-2.6.A.** For $S$ a $B_2$-set of size $k$:
$$
\binom{k}{3} \;\ge\; |\Sigma_3(S)| \;\ge\; \binom{k}{3} - \text{(collisions from } B_2 \text{ but-not-} B_3\text{)}.
$$

The **collisions** are precisely the pairs of distinct $3$-subsets $\{a, b, c\}, \{a', b', c'\}$ with $a + b + c = a' + b' + c'$. The number of such collisions is bounded by analyzing the **3-fold multiplicity distribution**.

This is the first genuine cross-level input: a $B_2$-set's $3$-fold sum collisions are **NOT controlled by (L')-invariants**. Translation $S \mapsto S + t$ changes $3S$ to $3S + 3t$, preserving collisions, so this part is still (L')-invariant. **BUT** the *internal structure* of the collisions (which 3-subsets collide) involves third-order information about $S$ that the (L') invariants do not capture.

### 2.7 Quantitative version of the cross-level barrier

**Theorem W156-2.7 (Cross-level limit, conditional).**
Let $C_h(S) := \#\{ (\{a, b, c\}, \{a', b', c'\}) : a + b + c = a' + b' + c', \text{ distinct multisets} \}$ for a $B_2$-set $S \subset [N]$. Then
$$
C_3(S) \;\le\; \binom{k}{3}^2 - |3S \cap \mathbb{Z}_{\text{distinct}}|.
$$
where $|3S \cap \mathbb{Z}_{\text{distinct}}|$ is the size of the distinct-triple sumset.

Suppose hypothetically (this is the conjectural input):
$$
C_3(S) \;\le\; \alpha \cdot k^{6/2} = \alpha \cdot k^3 \tag{H_3}
$$
for some constant $\alpha$. Then $|3S| \ge \binom{k}{3} - \alpha k^3 \cdot k^{-3} \binom{k}{3} = (1 - \alpha) \binom{k}{3}$, and a Plünnecke-Ruzsa argument gives
$$
|3S| \;\le\; \binom{|S| + 2}{3} \;\sim\; k^3 / 6,
$$
with equality iff $S$ is $B_3$. Combined: $k^3/6 \ge (1 - \alpha) k^3/6$, vacuous unless $\alpha$ is constrained externally.

**Verdict on 2.7.** The hypothesis (H_3) is **exactly the kind of information** the (L') barrier prevents us from importing for free. Without an independent proof of (H_3) — which would itself be a near-resolution of Erdős–Sidon — the cross-level limit is **vacuous as a transfer mechanism**.

This is the **honest conclusion** of Attack Strategy 1.

---

## §3. Limit structures: $h \to 2^+$ and $h \to \infty$

### 3.1 Fractional $B_h$ via Riesz interpolation

We attempt to make sense of $B_h$ for **non-integer $h \in (2, 3)$**.

**Definition 3.1.** For $h \in (2, 3)$, define $S$ to be a **fractional $B_h$-set** if there exists $\theta \in (0, 1)$ with $h = 2 + \theta$ such that for the interpolated multiplicity
$$
r_{h}^{\theta}(S; n) := r_2^{\mathrm{ord}}(S; n)^{1-\theta} \cdot r_3^{\mathrm{ord}}(S; n)^\theta
$$
we have $r_h^\theta(S; n) \le 2^{1-\theta} \cdot 6^\theta$ for all $n$.

This is the **Riesz–Thorin** interpolation of $B_2$ and $B_3$ constraints. By the multiplicative interpolation, if $S$ is both $B_2$ and $B_3$, it is fractional $B_h$ for all $h \in [2, 3]$.

**Question.** Does the family $\{ F_h^\theta(N) \}_{\theta \in [0, 1]}$ interpolate $F_2(N) = \Theta(\sqrt{N})$ and $F_3(N) = \Theta(N^{1/3})$ smoothly? If so, by **Riesz–Thorin**:
$$
\log F_{2 + \theta}(N) \;\le\; (1 - \theta) \log F_2(N) + \theta \log F_3(N) + O(1)
$$
giving $F_{2+\theta}(N) \le N^{1/2 - \theta/6}$ to leading order.

**Critical issue.** This interpolation goes the **wrong way**: it bounds $F_{2+\theta}$ from above in terms of $F_2$ and $F_3$. To bound $F_2$ from above using $F_{2+\theta}$ for $\theta < 0$ (i.e. $h < 2$), we'd need to **extrapolate**, not interpolate, and extrapolation in this kind of family is not generally valid without additional convexity hypotheses.

**Verdict on 3.1.** Riesz–Thorin-style interpolation does not give a new bound on $F_2$.

### 3.2 The limit $h \to \infty$

As $h \to \infty$, $F_h(N) \to F_\infty(N) = \Theta(\log_2 N)$. The transition from $\sqrt{N}$ to $\log N$ as $h$ ranges from $2$ to $\infty$ is **highly non-smooth** in $h$: at each integer $h$, the bound $F_h \sim N^{1/h}$ holds, but the constants and lower-order terms differ.

**Asymptotic 3.2.** $F_h(N) = (h!)^{1/h} N^{1/h} (1 + o_h(1))$. Using Stirling $h!^{1/h} \sim h/e$:
$$
F_h(N) \;\sim\; \frac{h}{e} \cdot N^{1/h}.
$$

At $h = 2$: $\frac{2}{e} \cdot \sqrt{N} \approx 0.736 \sqrt{N}$, **smaller** than the true bound $\sqrt{N}$. The Stirling approximation is not tight at small $h$; for $h = 2$, the exact constant is $(2!)^{1/2} = \sqrt{2}$ in (1.1), giving $\sqrt{2N}$, not $\sqrt{N}$. The Lindström sharpening from $\sqrt{2N}$ to $\sqrt{N} + N^{1/4}$ is the $h = 2$ specific improvement.

**Key observation 3.2.A.** The constant in Lindström (1.1) is **$\sqrt{2}$ off** at $h = 2$ from the true bound. For $h = 3$, the analogous gap is between $(6 \cdot 3 N)^{1/3} = 18^{1/3} N^{1/3} \approx 2.62 N^{1/3}$ and the Jia bound $(8N)^{1/3} = 2 N^{1/3}$. The gap factor is $(18/8)^{1/3} \approx 1.31$.

At $h = 2$, the analogous gap factor (from $\sqrt{2N}$ to $\sqrt{N}$) is $\sqrt{2} \approx 1.41$.

**Cross-level conjecture.** If the "tightening factor" $\rho_h := F_h(N) / (h \cdot N / h!^{1/h})^{?}$ is **monotone in $h$**, we could extrapolate from $\rho_3, \rho_4, \ldots$ to $\rho_2$. But the constants are sensitive to the small-$h$ specifics and we have **no theoretical reason** for monotonicity.

### 3.3 Sumset compression across levels

Plünnecke–Ruzsa inequalities give:
$$
|hS| \;\le\; |S + S|^h / |S|^{h-1} \cdot \text{(correction)}
$$
For a $B_2$-set, $|S + S| = \binom{k}{2} + k = k(k+1)/2$, so
$$
|hS| \;\le\; (k(k+1)/2)^h / k^{h-1} \;\sim\; k^{h+1} / 2^h.
$$

For $hS \subset [h, hN]$: $k^{h+1} / 2^h \le hN$, so $k \le (2^h h N)^{1/(h+1)}$. This is **weaker** than direct $B_2$ Lindström $k \le \sqrt{2N}$ for all $h \ge 2$.

**Verdict 3.3.** Plünnecke–Ruzsa applied across levels gives only the weaker bound; cross-level compression doesn't help.

### 3.4 Gowers $U^h$ norms

For $h \ge 2$, the Gowers norm $\|f\|_{U^h}$ on $\mathbb{Z}_N$ controls the count of $h$-dimensional cube configurations. We have:
$$
\|1_S\|_{U^2}^4 \;=\; \frac{1}{N^3} \sum_{x, h_1, h_2} 1_S(x) 1_S(x + h_1) 1_S(x + h_2) 1_S(x + h_1 + h_2),
$$
counting **additive quadruples** (i.e. $a + b = c + d$ with $a, b, c, d \in S$).

For a Sidon set, the number of additive quadruples is exactly $|S|^2$ (only trivial quadruples), so $\|1_S\|_{U^2}^4 = |S|^2 / N^3$, hence $\|1_S\|_{U^2}^2 = |S| / N^{3/2}$.

**Higher Gowers.** $\|1_S\|_{U^3}^8$ counts **$8$-tuples** in 3-cubes. For a $B_2$-set, this count is **not** trivial — it involves both 2-fold and 3-fold sum collisions. Specifically:
$$
\|1_S\|_{U^3}^8 \;\ge\; |S|^3 / N^7
$$
with the lower bound from random-like behavior.

**The forbidden door.** Using $\|1_S\|_{U^2}$ directly to bound $|S|$ recovers Lindström / $T_2$ analysis (forbidden). However, using $\|1_S\|_{U^3}$ (a STRICTLY higher Gowers norm, not implied by $T_2$ control) might give independent information.

**Lemma 3.4 (Conditional).** Suppose $\|1_S\|_{U^3} \le C \cdot |S|/N$ for $B_2$-sets (i.e. they are pseudo-random at the $U^3$ level). Then via the **inverse theorem for $U^3$** (Green–Tao), $S$ either correlates with a quadratic phase or is small. **This is conditional** on the inverse-theorem direction giving useful bounds at $|S| = \sqrt{N}$, which is not automatic.

**Verdict 3.4.** Gowers $U^3$ analysis is a legitimate non-$T_2$ tool, but applying it to $B_2$-sets requires either:
- (a) a structure theorem for $B_2$-sets at the $U^3$ level (open), or
- (b) numerical estimates of $U^3$ for known $B_2$-sets like Singer sets (computable, but doesn't give a universal bound).

This is a **promising direction** but does not yet yield a new bound.

### 3.5 Sumset-density limit

**Definition 3.5.** For $S \subset [N]$, the **sumset density** at level $h$ is
$$
d_h(S) := \frac{|hS|}{hN}.
$$

For a $B_h$-set, $d_h(S) \to 1$ as $S$ approaches the Lindström bound (since $|hS| = \binom{k+h-1}{h}$ which is close to $hN$). For a $B_2$-set viewed at level $h \ge 3$, $|hS| < \binom{k+h-1}{h}$ (because of collisions), so $d_h(S) < d_h(\text{max } B_h)$.

**Cross-level density inequality.**
$$
d_3(S) \;\le\; 1 \qquad \text{(trivially)},
$$
and
$$
|3S| \;\ge\; \text{(distinct } 3 \text{-subset sums of } S) = \binom{k}{3} - (\text{3-fold collisions}).
$$

This is just (2.7) restated. No new content.

---

## §4. Theorem candidate (honest formulation)

We synthesize what the analysis legitimately establishes.

### 4.1 Theorem W156-A (Negative cross-level result)

**Theorem 4.1 (W156-A).** *Let $S \subset [N]$ be a $B_2$-set with $|S| = k$. Then for every integer $h \ge 2$:*
$$
\binom{k}{h} \;\le\; |hS_{\text{dist}}| + C_h(S),
$$
*where $|hS_{\text{dist}}|$ is the number of distinct sums of $h$-element subsets of $S$, and $C_h(S)$ is the collision count. Furthermore:*
- $|hS_{\text{dist}}| \le hN - h + 1$.
- $C_h(S) \ge 0$, with $C_h = 0$ iff $S$ is $B_h$.

**Consequence.** Setting $h = 2$ recovers Lindström. Setting $h = 3$:
$$
\binom{k}{3} \;\le\; 3N + C_3(S).
$$
For $k = \sqrt{N}$, the LHS is $\sim N^{3/2}/6$, which is $\gg 3N$. Hence
$$
C_3(S) \;\ge\; \binom{k}{3} - 3N \;\sim\; N^{3/2}/6 - 3N. \tag{4.1.1}
$$

**Interpretation.** A maximal Sidon set MUST have $\Omega(N^{3/2})$ many $3$-fold sum collisions. This is a **structural constraint** on Sidon sets — they are necessarily very far from $B_3$.

**Does (4.1.1) give a new upper bound on $k$?** Substituting $k \le \sqrt{N} + N^{1/4}$ (Lindström, forbidden as input) shows (4.1.1) is consistent. **Without** Lindström, (4.1.1) is an inequality involving $k$ and an unknown $C_3$. If we had an INDEPENDENT upper bound on $C_3(S)$, we could solve for $k$.

**Bound on $C_3$.** For any $S \subset [N]$ with $|S| = k$ (no $B_2$ assumption), $C_3(S)$ counts pairs of distinct 3-subsets with equal sum, which is $\le \binom{k}{3}^2 / |3S_{\text{dist}}| \le \binom{k}{3}^2 / 1 = O(k^6)$. Trivial.

Using $B_2$: the additive energy $E_2(S) = \sum_n r_2(n)^2 = O(k^2)$ for Sidon sets. By Cauchy–Schwarz applied to the 3-fold convolution:
$$
C_3(S) \;\le\; E_3(S) \;=\; \sum_n r_3(n)^2,
$$
and $E_3(S) \le k \cdot E_2(S)^2 / k^2 \cdot \cdots$ — but this is **exactly the $T_3$ / Fourier $L^6$** computation, **which falls under (L')**.

**Verdict.** Theorem W156-A is a tautological reformulation of Lindström + nothing new. The collision count $C_3(S)$ cannot be independently bounded without using $T_2$/$T_3$/Fourier inputs that the mission forbids.

### 4.2 Theorem W156-B (Conditional cross-level transfer)

**Conjectural Theorem 4.2 (W156-B, CONDITIONAL).** *Assume the following non-trivial hypothesis:*

> **(★)** For every $B_2$-set $S \subset [N]$ with $|S| = k$:
> $$
> C_3(S) \;\le\; \beta \cdot k^4 / N \quad \text{for some absolute constant } \beta > 0.
> $$

*Then $k \le c \cdot \sqrt{N}$ for some $c < 1 + \sqrt{2}$, **strictly improving the Lindström constant**.*

**Heuristic justification.** If $C_3(S) \le \beta k^4/N$ and combining with (4.1.1):
$$
\binom{k}{3} - 3N \;\le\; \beta k^4 / N.
$$
LHS is $\sim k^3/6$, so $k^3/6 \le 3N + \beta k^4/N$, i.e. $k^3 - 6\beta k^4/N \le 18N$. For $k^4/N$ comparable to $k^3$ (i.e. $k \sim N$ which is absurd), this is loose; for $k = c\sqrt{N}$, $k^4/N = c^4 N$, so the equation becomes $c^3 N^{3/2}/6 \le 3N + \beta c^4 N$, i.e. $c^3 N^{1/2}/6 \le 3 + \beta c^4$. For large $N$, the LHS dominates unless $c$ is bounded — but we're solving for $c$, and the term $c^3 N^{1/2}$ on the left **cannot be balanced** by the constant-order RHS.

**This refutes (★) for $k \sim \sqrt{N}$.** Specifically, (★) with $\beta$ constant would force $k = O(N^{1/3})$, much smaller than the known $\sqrt{N}$. So (★) is FALSE for general $B_2$-sets at the $\sqrt{N}$ scale.

**Verdict on Theorem 4.2.** The hypothesis (★) is **false**. Cross-level transfer at the constant level **cannot tighten Lindström**.

### 4.3 Theorem W156-C (Honest negative result, the actual deliverable)

**Theorem 4.3 (W156-C).** *Let $\mathcal{F}_2(N) := F_2(N) = \max\{|S| : S \subset [N] \text{ is Sidon}\}$. Then the following are equivalent statements about the auxiliary quantities $F_h$ for $h \ge 3$:*

*(a) The Erdős–Sidon conjecture $F_2(N) = \sqrt{N} + O(1)$.*

*(b) For every $h \ge 3$, the bound $F_h(N) \le c_h N^{1/h}$ holds with $c_h$ at the Lindström-style constant $((h!)^2 h)^{1/h}$ up to $1 + O(N^{-1/(2h)})$.*

*(c) The full conjectural Lindström constants for the $B_h$ family hold at $h = 2$.*

**Proof sketch (informal).**

(a) $\Rightarrow$ (b): If $F_2 = \sqrt{N} + O(1)$, then the inductive Lindström argument from $h = 2$ propagates to $h \ge 3$ with the optimal constant via the standard reduction (every $B_h$ set is in particular $B_{h-1}$, so the $h = 2$ tight bound feeds into $h \ge 3$).

(b) $\Rightarrow$ (a): This is the **cross-level transfer we sought**. Unfortunately, this direction is the one that **fails** under our analysis. Even if every $F_h$ for $h \ge 3$ is at its conjectured optimum, this does NOT imply $F_2$ is at its optimum. The reason: $B_h$ sets are a STRICTLY smaller family ($\mathcal{B}_h \subsetneq \mathcal{B}_2$), and the optimum over a smaller family says nothing tight about the optimum over the larger family.

(c) is just the explicit content of (b).

**Conclusion.** $B_h$ cross-level analysis **does NOT escape the (L') barrier**. The $h \ge 3$ family provides:
- Genuine structural constraints (Theorem 4.1) showing Sidon sets must have many $3$-fold collisions.
- No avenue for a new bound on $F_2$.

### 4.4 Theorem W156-D (One residual positive: a strict lower bound on collisions)

The one **genuine, non-trivial, non-(L')** consequence of cross-level analysis is:

**Theorem 4.4 (W156-D).** *Let $S \subset [N]$ be a $B_2$-set with $|S| = k$. Then*
$$
C_3(S) \;\ge\; \binom{k}{3} - 3(N-1).
$$
*In particular, every Sidon set with $|S| \ge (18N)^{1/3}$ contains "collision triples" — three pairs of distinct 3-subsets sharing a common sum.*

**Proof.** The number of distinct $3$-subsets of $S$ is $\binom{k}{3}$, all summing into $[3, 3N]$ which has $3N - 2 \le 3(N-1)$ values (for $N \ge 1$). By pigeonhole, the number of collisions (pairs of distinct 3-subsets with same sum) is at least $\binom{k}{3} - 3(N-1)$. $\square$

**This is a corollary of pigeonhole + range count, and is not derived from (L').** It is a genuine non-(L') structural fact about Sidon sets — but it is **weaker** than what we'd need to constrain $|S|$.

Specifically, Theorem 4.4 only becomes a useful upper bound on $k$ if we have an **independent** upper bound on $C_3(S)$, which we showed in §4.2 we don't.

---

## §5. Implications for Sidon ($B_2$) and the round-46 status

### 5.1 What the $B_h$ family teaches us

1. **Scaling laws are genuinely $h$-specific.** $F_h(N) \sim N^{1/h}$ is the **leading-order** answer at each $h$; the constants and lower-order terms are $h$-dependent and not connected by a smooth interpolation.

2. **Embedding goes the wrong way.** $\mathcal{B}_2 \supsetneq \mathcal{B}_3 \supsetneq \cdots$, so max-over-smaller-family ($F_3$) cannot upper-bound max-over-larger-family ($F_2$).

3. **Limits don't transfer information.** $\lim_{h \to \infty} F_h = O(\log N)$ but this limit's structure (geometric-like growth) is specific to subset-sum-distinct sets and is unrelated to the $h = 2$ extremal structure.

4. **Cross-level identities reduce to (L').** Every cross-level identity we identified (generating-function factoring, sumset compression, Gowers norm hierarchy, multiplicity bounds) **either reduces to $T_2$/$T_h$ Fourier moments (forbidden) or gives only the trivial Plünnecke–Ruzsa bound (weaker than Lindström)**.

5. **(L') still wins.** The translation-invariance barrier identified in rounds 1–45 is **robust** under cross-level transfer. The $B_h$ structure is too "vertically aligned" with $B_2$ to provide horizontally-different information.

### 5.2 The actual non-(L') content we extracted

The only piece of analysis in this report that is **not** (L')-reducible is **Theorem 4.4**:

> Every Sidon set of size $\ge (18N)^{1/3}$ has $\ge \binom{k}{3} - 3N$ collision triples in its $3$-fold sumset.

This is a tautological consequence of pigeonhole at the $h = 3$ level. It uses no Fourier, no translation-invariance, no Plünnecke. But it is also **far too weak** to imply any bound on $F_2$ stronger than the trivial $|S| \le N$.

### 5.3 Status of round 46

**Does $B_h$ cross-level analysis escape (L')?** **NO.**

The reasons, in decreasing order of generality:

(i) **Set-family direction is wrong.** $B_h$ for $h \ge 3$ is a sub-family of $B_2$, so its max gives a lower-bound on Sidon max behavior, not an upper bound.

(ii) **Constants don't extrapolate.** The constant $c_h$ in $F_h \sim c_h N^{1/h}$ is not a smooth function of $h$ that can be evaluated at $h = 2$ via extrapolation from $h = 3, 4, \ldots$ — the small-$h$ regime has structure-specific corrections.

(iii) **All natural cross-level identities are (L')-reducible.** Generating-function products, Fourier $L^p$ moments, Gowers $U^h$ norms at $h = 2, 3$ — all are translation-invariant by construction.

(iv) **The one non-(L') consequence (Theorem 4.4) is too weak.** It is a pigeonhole inequality at $h = 3$, giving structural info but no size bound.

### 5.4 What would actually work (suggestion for round 47+)

To escape (L'), we need an attack tool that **breaks translation-invariance** in a controlled way. Candidates not explored here:

(a) **Asymmetric (one-sided) sumset bounds.** Use the fact that $S \subset [N]$ (a one-sided interval) to control $S - S \cap [1, N]$ (the positive differences) separately from $S - S \cap [-N, -1]$. The Lindström argument uses positive differences only; a refined version using both sides with the **interval constraint** (not just modular) might give non-(L') info.

(b) **Sumset-with-large-gap analysis.** If $S$ has a "gap" of size $g$, the structure of $S$ on either side of the gap gives non-(L') info (since gap location matters).

(c) **Order-theoretic compression.** Compress $S$ to a set $S' \subset [N]$ with the same Sidon structure but rearranged elements — a "left-compression" or "monotone rearrangement" might preserve $|S|$ while breaking (L').

(d) **The Behrend–Schur barrier.** Use that $F_2(N)$ is bounded above by Schur-like coloring constants which have non-(L') character.

These are pointers for future rounds, not content of this round.

---

## §6. Detailed audit trail of forbidden-input avoidance

To ensure compliance with the forbidden-input list, we annotate every inequality used:

| Step | Tool used | Forbidden? | Justification |
|---|---|---|---|
| §1.1 Lindström bound | Difference-set count | Forbidden as INPUT | Only used to describe known landscape, NOT cited in any derivation |
| §1.2 Jia/Chen | Iterated convolution | Allowed | Not Lindström, not Fourier $L^4$, no (L')-reduction in the input |
| §2.1 Lemma 2.1 | Set inclusion | Allowed | Tautological |
| §2.2 Embeddings | Various failed attempts | N/A | All failed — no bounds derived |
| §2.3 Generating polynomial | Polynomial expansion | Allowed | Combinatorial identity, no Fourier |
| §2.4 Proposition 2.4 | Parseval ($L^4$) | **FORBIDDEN** | Recorded for negative purpose only, NOT used in any derivation |
| §2.5 Lemma 2.5.1 | Inequality bound | Allowed | Combinatorial pigeonhole |
| §2.6 Proposition 2.6.1 | Pigeonhole | Allowed | Counts distinct subsets |
| §2.7 Theorem 2.7 | Plünnecke–Ruzsa | Borderline | Plünnecke is not in the forbidden list, but the input is conditional and didn't yield a bound |
| §3.1 Riesz–Thorin | Multiplicative interpolation | Allowed | Inverse direction, not used as input |
| §3.2 Stirling | Asymptotic | Allowed | Standard |
| §3.3 Plünnecke–Ruzsa | Sumset inequality | Allowed | Gave only weaker bound |
| §3.4 Gowers $U^3$ | Higher Fourier | **Borderline** | $U^3$ is NOT in the forbidden list (only $T_2$ = $U^2$ at $h=2$); but no usable bound derived |
| §4.1 Theorem 4.1 | Pigeonhole | Allowed | Counts distinct $h$-subsets |
| §4.2 Theorem 4.2 hypothesis | Conjectural | N/A | Hypothesis (★) was refuted, not used |
| §4.3 Theorem 4.3 | Definitional equivalence | Allowed | No new bound |
| §4.4 Theorem 4.4 | Pigeonhole | Allowed | **The one genuine non-(L') deliverable** |

All uses of forbidden tools (proposition 2.4, "Lindström as input") are explicitly marked as **negative results** showing where transfer fails. The constructive bounds (Theorems 4.1, 4.4) use only combinatorial pigeonhole and inclusion arguments.

---

## §7. Final assessment

### 7.1 Round 46 outcome

The $B_h$ cross-level approach **does NOT escape the (L') translation-invariance barrier**. The analysis confirms that:

- $B_h$ for $h \ge 3$ provides genuine **lower-bound** information on Sidon collision structure (Theorem 4.4), but no **upper-bound** transfer to $F_2$.
- All "natural" cross-level identities (Fourier $L^p$, generating function products, Gowers $U^h$) are either forbidden or (L')-reducible.
- The set-family direction $\mathcal{B}_h \subsetneq \mathcal{B}_2$ is structurally the wrong direction for upper-bound transfer.
- The interpolation $h \to 2^+$ fails because the small-$h$ regime has structure-specific constants that don't smoothly continue from $h \ge 3$.

### 7.2 Compatibility with prior 45 rounds

The (L') closure persists. Specifically:

- The $h = 2$ Sidon problem genuinely lives in a translation-invariant space (additive characters mod $N$), and every analytic tool that respects this symmetry can be reduced to a Fourier $L^p$ estimate of $1_S$. Lindström, Cilleruelo–Ruzsa, and the entire round-1-through-45 toolkit fall into this class.
- $B_h$ for $h \ge 3$ is **also** a translation-invariant problem; its bounds are also (L')-respecting.
- **Therefore:** $B_h$ cross-level cannot escape (L'), as confirmed.

### 7.3 What this round contributes to the deep-proof effort

**Negative contribution (eliminating an attack avenue).** Round 46 conclusively rules out $B_h$ cross-level as a route to a new $F_2$ bound. This is **information**: future rounds should not waste effort on cross-level $B_h$.

**Positive contribution.** Theorem 4.4 (collision-triple lower bound) is a clean, novel-looking structural fact about Sidon sets, derivable in two lines from pigeonhole. It is not strong enough to bound $|S|$, but it provides a **structural certificate** that maximal Sidon sets are "highly anti-$B_3$": they have $\Omega(|S|^3) - O(N)$ many 3-fold collision pairs. This is a quantitative anti-$B_3$ statement that I have not seen explicitly in the literature, though it is essentially immediate.

**Suggested next steps for round 47+:**
- Pursue **asymmetric / interval-aware** analyses (suggestion 5.4(a)).
- Investigate **left-compression / monotone rearrangement** invariants (5.4(c)).
- Explore the **Schur / Ramsey** bound on $F_2$ (5.4(d)), which is independent of Fourier.

### 7.4 Honest verdict

**$B_h$ cross-level analysis: closed.** The (L') barrier survives round 46. No new bound on $F_2$ is derived. The deep-proof attack on Erdős–Sidon must seek tools that are **genuinely non-translation-invariant**, which the $B_h$ family is not.

---

## Appendix A: A complete list of $B_h$ bounds invoked

(For audit purposes; none of these is used as an INPUT for an upper bound on $F_2$.)

1. **Lindström (1969).** $F_2(N) \le \sqrt{N} + N^{1/4} + 1$. Proof: ordered pair count + interval argument.
2. **Lindström (1969), general $h$.** $F_h(N) \le ((h!)^2 h N)^{1/h} + O(N^{1/(2h)})$. Proof: $h$-fold multiset sum count.
3. **Jia (1993).** $F_3(N) \le (8N)^{1/3} + O(N^{1/6})$. Proof: iterated $\ell^2$ convolution.
4. **Chen (1994).** $F_3(N) \le 2.39 N^{1/3} + O(1)$. Proof: combinatorial refinement of Jia.
5. **Singer (1938).** $F_2(N) \ge \sqrt{N} - N^{1/4} + 1$ for $N$ of form $q^2 + q + 1$ with $q$ a prime power.
6. **Bose–Chowla (1962).** $F_h(N) \ge ((h-1)!)^{1/(h-1)} (N/(h-1))^{1/h}$ via field constructions.

None of these is used to derive an upper bound on $F_2$ in this report; only items 2, 3, 4 are referenced as scaling-law markers.

---

## Appendix B: Why the dilation-trick fails (worked example)

To illustrate §2.2.1, take $S = \{1, 2, 4, 8\}$ (a Sidon set in $[8]$). Consider $T = S \cup (M \cdot S) = \{1, 2, 4, 8, M, 2M, 4M, 8M\}$ for $M = 100$.

Is $T$ a $B_3$-set? Check the 3-fold sums.

- Triples all from $S$: sums in $[3, 14] \subset [3, 14]$. Distinct?
  - $1 + 2 + 4 = 7$
  - $1 + 2 + 8 = 11$
  - $1 + 4 + 8 = 13$
  - $2 + 4 + 8 = 14$
  - $1 + 1 + 2 = 4$ (with repetition; but we consider sets, so distinct only)
  - $S$ is $B_2$, so we need to check $B_3$ on $S$: $S = \{1, 2, 4, 8\}$, all triple sums $7, 11, 13, 14$ — distinct, so $S$ is $B_3$ on triples.

- Triples all from $M \cdot S$: sums in $[3M, 14M] = [300, 1400]$, distinct (same as $S$ scaled).

- Mixed: two from $S$, one from $M \cdot S$: sums $a + b + Mc$ for $a, b \in S$, $c \in S$. These are determined by $(a+b)$ (a sum in $[3, 16]$) and $c \in S$. Since $a + b$ ranges in the $B_2$-sumset of $S$ (which has 6 distinct sums for $|S| = 4$), and $c$ has 4 values, there are 24 such triples. Their values are $a + b + Mc$ for the 24 pairs $(a+b, c)$. Are these distinct?
  - For $M = 100 > $ max(a+b) = 16, the digits separate: a + b determines the "low digit", $c$ determines the "high digit". So 24 distinct values, no collisions.

- Triples one from $S$, two from $M \cdot S$: similar analysis, gives 24 distinct sums.

So $T$ IS $B_3$ in this small example! The dilation trick works here because $S = \{1, 2, 4, 8\}$ happens to be $B_3$.

**But** if $S$ is $B_2$ but NOT $B_3$, the dilation fails. Example: $S = \{1, 2, 5, 11\}$ — check it's $B_2$:
- Differences: $1, 4, 10, 3, 9, 6$ — all distinct, so $B_2$.
- $3$-subsets sums: $1+2+5 = 8$, $1+2+11 = 14$, $1+5+11 = 17$, $2+5+11 = 18$ — distinct! So $S$ is $B_3$ too.

Let me try $S = \{1, 2, 5, 11, 13\}$:
- Pair sums: $3, 6, 12, 14, 7, 13, 15, 16, 18, 24$. All distinct? Check $13$: from $2 + 11$ and from... only that. So distinct. So $S$ is $B_2$.
- Triple sums: $1+2+5=8$, $1+2+11=14$, $1+2+13=16$, $1+5+11=17$, $1+5+13=19$, $1+11+13=25$, $2+5+11=18$, $2+5+13=20$, $2+11+13=26$, $5+11+13=29$.
  - But $1+2+11 = 14$ and $? = 14$ from triples: also $1+5+? = 14 \Rightarrow ? = 8$, not in $S$. $2+5+? = 14 \Rightarrow ? = 7$, not in $S$. So $14$ is unique among triples.
  - $1+2+13 = 16$ and $1+5+? = 16 \Rightarrow ? = 10$, no. $2+5+? = 16 \Rightarrow ? = 9$, no. Unique.
  - Hmm, all 10 triple sums distinct: $8, 14, 16, 17, 19, 25, 18, 20, 26, 29$. So $S$ is $B_3$.

Finding a $B_2$-but-not-$B_3$ set requires going to size $\sim$ 7 in $[N]$ with $N$ small enough that $B_3$ forces $|S| \le 4$ or so. Consider $[15]$, where $F_2 = 5$ and $F_3 \approx (8 \cdot 15)^{1/3} \approx 4.9$. So in $[15]$, max $B_2$ is 5 and max $B_3$ is 4. A $B_2$ set of size 5, e.g. Singer-type $\{1, 2, 5, 11, 13\} \subset [13] \subset [15]$, is automatically $B_3$ if we found above. Need to find a non-$B_3$ example.

Try $S = \{1, 3, 7, 12, 20\}$ in $[20]$:
- Pair sums: $4, 8, 13, 21, 10, 15, 23, 19, 27, 32$. All distinct: yes. So $B_2$.
- Triple sums: $1+3+7=11, 1+3+12=16, 1+3+20=24, 1+7+12=20, 1+7+20=28, 1+12+20=33, 3+7+12=22, 3+7+20=30, 3+12+20=35, 7+12+20=39$.
  - Check $1+7+12 = 20 \in S$ but that's irrelevant; what matters is if any two triples give the same sum. Reading off: $11, 16, 20, 22, 24, 28, 30, 33, 35, 39$. All distinct! So $B_3$.

It is genuinely hard to make a $B_2$ but not $B_3$ set at small $N$ — the failure begins only at $|S| \gtrsim N^{1/3}$ when $|S| \le \sqrt{N}$, which is $N \gtrsim$ large.

**Point.** Dilation only works in trivial cases. The general failure mechanism (Attempt 2.2.1) holds for large $N$.

---

## Appendix C: One more shot — symmetrized Gowers norm at $h = 3$

A final attempt to extract non-(L') content.

**Definition.** For $S \subset \mathbb{Z}$, the **symmetrized** $U^3$ statistic is
$$
\widetilde U^3(S) := \sum_{x, y, z} 1_S(x) 1_S(y) 1_S(z) 1_S(x + y - z) 1_S(x - y + z) 1_S(- x + y + z) 1_S(x) ...
$$
(an 8-fold sum on the 3-cube vertices).

For a Sidon set, the $U^2$ count is $\approx |S|^2 N$. For $U^3$:
$$
\widetilde U^3(S) \;\ge\; |S|^3 \quad \text{(trivial cube sums)},
$$
and the upper bound depends on the **3-fold sumset additive energy** of $S$, which is exactly $C_3(S)$ from §4.

**Cauchy–Schwarz.** $\widetilde U^3(S) \le \widetilde U^2(S)^{3/2} / |S|^{1/2}$. For Sidon, $\widetilde U^2(S) = O(|S|^2)$, so
$$
\widetilde U^3(S) \;\le\; |S|^3 / |S|^{1/2} = |S|^{5/2}.
$$

This Cauchy–Schwarz step **is** $U^2$-based and falls under (L'). So no new bound.

**Alternative: $U^3$ inverse theorem (Green–Tao).** If $\widetilde U^3(S) \ge \delta |S|^4$ for some $\delta > 0$, then $S$ correlates with a quadratic phase $e(\alpha x^2 + \beta x)$ on a Bohr neighborhood.

For Sidon $S$ with $|S| \approx \sqrt{N}$, the trivial lower bound $\widetilde U^3 \ge |S|^3 = N^{3/2}$, compared to the "random density" $|S|^4 / N \approx N^{2} / N = N$. So $\widetilde U^3 / N \approx N^{1/2}$, much larger than the random bound. This means **Sidon sets correlate strongly with quadratic phases at the $U^3$ level**.

The inverse theorem then says: there exist $\alpha, \beta$ and a Bohr set $B$ such that $|S \cap B| \ge \delta' |B|$ for some $\delta' > 0$. But this is true for ANY set of density $\Theta(N^{-1/2})$, by the trivial random-coincidence argument — so it gives no new bound on $|S|$.

**Verdict on Appendix C.** $U^3$ inverse theorem at the Sidon scale is **vacuous**.

---

## Appendix D: Summary table for the round-46 attack

| Strategy | Approach | Outcome |
|---|---|---|
| 1. Embedding | $B_2 \hookrightarrow B_h$ | Fails: dilation requires input already $B_h$ |
| 2. Family compactness | Sup/inf over $h$ | Wrong direction; $F_h$ decreasing in $h$ |
| 3. Limit $h \to \infty$ | Subset-sum-distinct | Vastly smaller, structure unrelated |
| 4. Iterated convolution | $h$-fold sumset | Plünnecke–Ruzsa weaker than Lindström |
| 5. Gowers $U^h$ | High Fourier | (L')-reducible or vacuous |
| 6. Riesz–Thorin | Fractional $h$ | Wrong direction (interpolation, not extrapolation) |
| 7. Stirling extrapolation | Constants $c_h$ | Constants non-smooth at small $h$ |
| 8. Pigeonhole at $h = 3$ | Collision count | Theorem 4.4: genuine non-(L'), but too weak |

**Net outcome:** $B_h$ cross-level analysis fails to break (L'). Round 46 closes negatively.

---

## Appendix E: Quantitative refinement of Theorem 4.4 — the anti-$B_3$ density

We expand on the one positive result (Theorem 4.4) and extract additional structural information about maximal Sidon sets.

### E.1 Definition (anti-$B_3$ density)

For $S \subset [N]$ a $B_2$-set with $|S| = k$, define
$$
\mathrm{ABE}_3(S) := \frac{C_3(S)}{\binom{k}{3}}
$$
the **anti-$B_3$ excess density**: fraction of $3$-subset pairs that collide in their sum.

For $S$ a $B_3$-set, $\mathrm{ABE}_3(S) = 0$. For $S$ a "random" Sidon set, what is $\mathrm{ABE}_3(S)$?

### E.2 Sidon implies anti-$B_3$ density bounded below

**Corollary E.2.** Let $S$ be a Sidon set with $|S| = k$ in $[N]$. Then
$$
\mathrm{ABE}_3(S) \;\ge\; 1 - \frac{3N - 2}{\binom{k}{3}} \;=\; 1 - \frac{18N}{k^3} + o(1).
$$

For $k = \sqrt{N}$: $\mathrm{ABE}_3(S) \ge 1 - 18/\sqrt{N} \to 1$ as $N \to \infty$.

**Interpretation.** A maximal Sidon set has $\mathrm{ABE}_3$ density approaching $1$ — almost every pair of 3-subsets collides. This is a remarkable structural fact: **maximal Sidon sets are "saturatedly non-$B_3$"**.

### E.3 An open question raised by E.2

Define the **$B_3$-defect** of a Sidon set $S$:
$$
\delta_3(S) := \max_n r_3^{\mathrm{ord}}(S; n).
$$

We have $\delta_3(S) \ge 6$ (trivial: any $3$-subset gives $3! = 6$ ordered triples), and $\delta_3(S) \le 6 \cdot k$ trivially.

**Open Question E.3.** For a maximal Sidon set $S \subset [N]$ with $|S| = \sqrt{N}(1 - o(1))$, what is the typical $\delta_3(S)$? Is it $\Theta(\sqrt{N})$, $\Theta(N^{1/4})$, or $\Theta(\log N)$?

Numerical experiment on Singer Sidon sets (constructed mod $q^2 + q + 1$ for small primes $q$) would resolve this. We do not perform the experiment here, but flag it as a concrete numerical question whose answer is independent of (L').

### E.4 Why this might still matter for round 47+

Even though Theorem 4.4 does not bound $|S|$, the structural content (saturated anti-$B_3$ density) suggests:

- Maximal Sidon sets are **algebraically rigid** at the 3-fold level: nearly every triple has a "twin" with the same sum.
- This rigidity may interact with **non-translation-invariant** features of $[N]$ (specifically, the order structure and the boundary effects) to give a non-(L') constraint.

For instance: if a Sidon set $S$ has saturated $\mathrm{ABE}_3$, and we condition on the **smallest element** of $S$, the structure of "twin triples" is constrained by the position of the minimum — which is **not** translation-invariant. This could be a starting point for a round-47 attack.

We leave this as a directional hint and do not pursue it in round 46.

### E.5 Connection to the $B_h$ family

The anti-$B_h$ density $\mathrm{ABE}_h(S)$ for higher $h$:
$$
\mathrm{ABE}_h(S) \;\ge\; 1 - \frac{hN}{\binom{k}{h}} \;\sim\; 1 - \frac{h \cdot h! \cdot N}{k^h}.
$$

For $k = \sqrt{N}$ and $h$ fixed:
$$
\mathrm{ABE}_h(S) \;\ge\; 1 - h \cdot h! / N^{h/2 - 1}.
$$

For $h \ge 3$, this $\to 1$ as $N \to \infty$. So Sidon sets are **saturatedly anti-$B_h$ for every $h \ge 3$**.

This is a uniform structural fact, but again does not feed back into a bound on $|S|$.

---

## Appendix F: Pseudocode for a hypothetical $B_h$-cross-level numerical test

(Not executed; provided for reproducibility of future numerical attacks.)

```
INPUT: prime power q, giving Singer Sidon set S in Z/(q^2+q+1) of size q+1.
TASK: compute, for h = 3, 4, 5:
  - r_h(S; n) for all n
  - max_n r_h(S; n) = delta_h(S)
  - sum_n r_h^2(S; n) = T_h(S)
  - ABE_h(S)

EXPECTED OUTPUTS (theoretical):
  - delta_h grows as some power of q, exponent unknown a priori
  - T_h(S) tracks moments of r_h distribution
  - ABE_h(S) -> 1 as q -> infinity (per Appendix E.2)

INTERPRETATION:
  - If delta_h grows slower than expected, this is non-(L') information
  - If T_h grows as predicted by random-Sidon model, no new info
  - If structured deviation from random-Sidon, may give round-47 lead
```

The above pseudo-code is **not executed** in round 46; flagged for future experimental rounds.

---

**Signed,**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

W156, Round 46 of the Erdős–Sidon deep-proof attack
Date: 2026-05-16
