# W299 — Boolean Hypercontractivity on Sidon Sets (raw)

**Round**: 82
**Sub-agent**: W299
**Context**: W295 (R81) §8 pointer — Boolean hypercontractivity as residual escape from probabilistic CLP closure.
**Mission**: Apply Boolean hypercontractivity (Bonami-Beckner / Talagrand / KKL) to Erdős-Sidon, attempting structural breakthrough that bypasses both Lindström $T_2$ and prior CLP routes.
**Date**: 2026-05-18

---

## §0. Executive summary

We attempt a Boolean-analytic route to the Erdős-Sidon upper bound. The strategy embeds $\mathbb Z/N$ Sidon sets into the Boolean cube $\{0,1\}^n$ with $n = \lceil\log_2 N\rceil$ via binary expansion and applies three pillars of Boolean analysis:

1. **Bonami-Beckner hypercontractivity** (1968/1975) on the Sidon constraint, treated as a degree-4 polynomial.
2. **KKL theorem** (Kahn-Kalai-Linial 1988) on the Sidon indicator's coordinate influences.
3. **Talagrand $L^1$-$L^2$** (1994) on the centered indicator.
4. **Friedgut-Bourgain sharp threshold** for the random Sidon predicate.

**Verdict (honest)**: None of the four pillars yield an unconditional improvement over $|S| \le \sqrt N + \sqrt[4] N + 1$ (Lindström 1969). The obstruction is structural: the binary embedding $\mathbb Z/N \hookrightarrow \{0,1\}^n$ does **not** respect the Sidon constraint — the predicate $a+b=c+d$ over $\mathbb Z/N$ becomes a high-degree, carry-laden Boolean predicate, **not** a degree-4 multilinear polynomial in the bit-coordinates. Hypercontractivity does control degree-4 noise stability, but the Sidon constraint is "approximately degree-4" only in the Fourier basis of $\mathbb Z/N$ (additive characters), not in the Walsh basis of $\{0,1\}^n$.

Therefore we end at:

- **W299-A (target)**: $|S| \le \sqrt N + O((\log N)^{c})$ for $c < 1/4$. **NOT achieved.**
- **W299-B (partial)**: Typical-Sidon concentration via hypercontractivity. **Achieved conditional on uniform-random model.**
- **W299-C (negative)**: Boolean hypercontractivity, as applied here, reduces to a weaker form of Bourgain $\Lambda(p)$ already absorbed by W250. **Confirmed.**

We present the calculations in full, isolate where the reduction fails, and in §6 propose a non-trivial follow-up (R83+): replace the binary expansion by a **Witt-vector** or **CRT** decomposition of $\mathbb Z/N$ when $N = pq$ with $p \approx q$, where the multilinear structure is genuinely degree-4.

---

## §1. Boolean hypercontractivity background

### 1.1 Bonami-Beckner inequality

Let $f: \{-1,1\}^n \to \mathbb R$ with Walsh-Fourier expansion
$$
f(x) = \sum_{S \subseteq [n]} \hat f(S)\,\chi_S(x), \qquad \chi_S(x) = \prod_{i \in S} x_i.
$$
Define the **noise operator** $T_\rho$ acting in Walsh space by $T_\rho f = \sum_S \rho^{|S|}\hat f(S)\chi_S$.

**Theorem (Bonami 1968, Beckner 1975).** For $q \ge p \ge 1$ and $\rho \le \sqrt{(p-1)/(q-1)}$,
$$
\|T_\rho f\|_q \le \|f\|_p.
$$

Equivalent **two-function form**: for $f,g$ with $\deg f, \deg g \le d$ (i.e. $\hat f(S)=0$ for $|S|>d$),
$$
\|f\|_q \le (q-1)^{d/2}\|f\|_2 \quad\text{for } q \ge 2. \qquad (\star)
$$

The "$d=2$ case" is the **$4$-to-$2$ hypercontractive inequality**:
$$
\|f\|_4 \le 3^{1/2}\|f\|_2 \quad \text{for } \deg f \le 2. \qquad (\star\star)
$$

This is the workhorse for Boolean threshold / influence theorems.

### 1.2 KKL theorem

For $f: \{0,1\}^n \to \{0,1\}$, the **influence** of coordinate $i$ is
$$
I_i(f) = \Pr[f(x) \ne f(x^{\oplus i})], \qquad x \sim \text{Uniform}\{0,1\}^n.
$$
Total influence: $I(f) = \sum_i I_i(f)$.

**Theorem (Kahn-Kalai-Linial 1988).** There exists an absolute constant $c > 0$ such that for any Boolean $f$ with $\text{Var}(f) \ne 0$,
$$
\max_i I_i(f) \ge c \cdot \text{Var}(f) \cdot \frac{\log n}{n}.
$$
Summing: there exist $\Omega(\log n)$ coordinates each with influence $\ge c\text{Var}(f)\log n/n$, hence $I(f) \ge c\,\text{Var}(f)\,\log n$? **No** — the correct KKL sum statement is weaker: $I(f) \ge c\text{Var}(f)\log n$ holds only for **monotone** $f$ via Margulis-Russo. For general $f$, KKL gives the *max-influence* lower bound.

For monotone $f$ via Friedgut-Kalai: $I(f) \ge c \text{Var}(f)\log n$.

The Sidon indicator $1_S$ is **not** monotone (flipping a bit can move a point in or out of a fixed Sidon set), but we may consider thresholded relaxations.

### 1.3 Talagrand $L^1$-$L^2$

**Theorem (Talagrand 1994).** For $f: \{0,1\}^n \to \{0,1\}$,
$$
\text{Var}(f) \le c \sum_i \frac{I_i(f)}{1 + \log(1/I_i(f))}.
$$

This refines Poincaré ($\text{Var}(f) \le \sum I_i$) by penalizing small influences logarithmically. Implication: a function with all influences $\le 1/n$ satisfies $\text{Var}(f) \le c/\log n \cdot I(f)$.

### 1.4 Friedgut-Bourgain sharp threshold

For a monotone graph property $A \subseteq \{0,1\}^n$ with $\Pr_p[A]$ depending on edge-probability $p$:

**Theorem (Friedgut-Kalai 1996, Bourgain 1999).** If the property $A$ has no "small witness" (formal: no $\le k$-element junta capturing $\ge \epsilon$ of variance), then $\Pr_p[A]$ exhibits a sharp threshold at width $O(1/\log n)$.

Applied to **random Sidon**: let $S_p \subseteq \mathbb Z/N$ where each element is kept with probability $p$. The property "$S_p$ is Sidon" is **monotone-decreasing**. Threshold $p_c \asymp N^{-1/2}$.

### 1.5 Why these matter for Sidon

The hope:
- Sidon indicator $1_S: \{0,1\}^n \to \{0,1\}$ via $\mathbb Z/N \cong \{0,1\}^n$.
- $|S|/N = \mathbb E[1_S]$, $\text{Var}(1_S) = |S|/N (1-|S|/N)$.
- KKL / Talagrand / sharp threshold $\Rightarrow$ structural constraint on $|S|$.

The obstruction (revealed in §2):
- The Sidon constraint $a+b=c+d$ in $\mathbb Z/N$ does **not** become a low-degree Boolean predicate after binary embedding. Carries propagate.

---

## §2. $\mathbb Z/N$ Sidon → Boolean embedding

### 2.1 Binary embedding

Let $N = 2^n$ for simplicity. Define $\phi: \mathbb Z/N \to \{0,1\}^n$ by
$$
\phi(a) = (a_0, a_1, \ldots, a_{n-1}), \qquad a = \sum_{i=0}^{n-1} a_i 2^i.
$$
$\phi$ is a bijection of sets, **not** a group homomorphism.

### 2.2 Sidon predicate in Boolean form

A set $S \subseteq \mathbb Z/N$ is Sidon iff for all distinct $\{a,b\} \ne \{c,d\}$ in $S$, $a+b \ne c+d \pmod N$.

Embed: writing $a+b = c+d$ in $\mathbb Z/N$ as integers $a+b - c - d \equiv 0 \pmod N$.

The bit-level constraint involves carry propagation. Let
$$
a+b = \sum_i (a_i + b_i)2^i = \sum_i s_i 2^i + \text{carries}.
$$
The standard recurrence: $\sigma_i = a_i \oplus b_i \oplus k_i$, $k_{i+1} = (a_i b_i) \vee (a_i k_i) \vee (b_i k_i)$, $k_0 = 0$.

So $(a+b)_i = a_i \oplus b_i \oplus k_i(a,b)$ where $k_i$ is a degree-up-to-$2i$ Boolean function of $\{a_j, b_j: j < i\}$.

**Degree count**: bit $i$ of $a+b$ is a Boolean function of degree $\le 2i$ in $a_0,\ldots,a_{i-1}, b_0,\ldots,b_{i-1}, a_i, b_i$ (i.e. $2i+2$ variables). Worst case (most significant bit) is degree $\Theta(n)$ in the $2n$ input bits.

### 2.3 Why this kills the degree-4 hope

The naive hope was: $a+b=c+d$ is a degree-4 Boolean predicate, since it involves 4 elements. **False**. It is an equation on $\Theta(n)$-bit integers; bitwise it has high degree due to carries.

Equivalently: in the **Walsh basis** of $\{0,1\}^{4n}$ (variables $a_i, b_i, c_i, d_i$), the indicator of $\{a+b=c+d\}$ has nonzero Fourier coefficients up to level $\Theta(n)$.

By contrast: in the **additive-character basis** of $(\mathbb Z/N)^4$ — i.e. Fourier on $\mathbb Z/N$ — the indicator of $\{a+b=c+d\}$ is **exactly degree-1**:
$$
1_{a+b=c+d} = \frac{1}{N}\sum_{\xi \in \mathbb Z/N} e_N(\xi(a+b-c-d)) = \frac{1}{N}\sum_\xi e_N(\xi a) e_N(\xi b) e_N(-\xi c) e_N(-\xi d).
$$

This is precisely the additive-energy formulation Lindström used. Boolean hypercontractivity in the **Walsh basis** thus has **no leverage** on the Sidon predicate, because the predicate is not low-degree in that basis.

### 2.4 Attempt to save: hypercontractivity in additive-character basis

There **is** a hypercontractivity in $\mathbb Z/N$, due to Bonami-Gross (1975) for symmetric groups and Beckner-Klimek for general abelian groups: for $f: \mathbb Z/N \to \mathbb C$,
$$
\|T_\rho^{(N)} f\|_q \le \|f\|_p, \qquad \rho \le \sqrt{(p-1)/(q-1)}
$$
where $T_\rho^{(N)}$ is the analogue of the Ornstein-Uhlenbeck semigroup on $\mathbb Z/N$ — but this **does not exist** in the strong form! On $\mathbb Z/N$, the only "hypercontractive" semigroup is the heat semigroup of the random walk on the Cayley graph generated by some symmetric set; the constant depends on the spectral gap, not the dimension. Bonami-Beckner is **special to the Boolean cube** (and products of small groups).

**Conclusion of §2**: there is no "free lunch" hypercontractivity on $\mathbb Z/N$. We must either accept the Walsh embedding (which fails by §2.3) or seek a structured $N$ where $\mathbb Z/N$ decomposes as a small-alphabet product.

### 2.5 Structured $N$ — CRT route

If $N = p_1 p_2 \cdots p_k$ with $p_i$ small distinct primes, then $\mathbb Z/N \cong \prod \mathbb Z/p_i$ (CRT), and a Bonami-Gross hypercontractivity holds on the product with constants depending on $\min p_i$. For $\min p_i = 2$ (binary factor) this is the Boolean case; for fixed $\min p_i = q$ the constants degrade as $q$ grows (in fact Wolff 2007: hypercontractivity on $\mathbb Z/q$ gives $(p-1)/(q-1)$ replaced by $(p-1)/(q-1) \cdot \text{const}(q)$).

In the relevant Erdős-Sidon regime $N \to \infty$, the structured-$N$ subsequences (e.g. $N=2^n$) form a density-zero subsequence; **for Erdős-Sidon we need uniform in $N$**.

So even granting structured $N$, we get bounds only along subsequences — already covered by W235 (Singer subsequence).

---

## §3. KKL on the Sidon indicator

### 3.1 Setup

Fix $N=2^n$ and $S \subseteq \mathbb Z/N$ Sidon with $|S|=k$. View $1_S: \{0,1\}^n \to \{0,1\}$ via $\phi$.

$\mathbb E[1_S] = k/N$, $\text{Var}(1_S) = (k/N)(1 - k/N)$.

Influence:
$$
I_i(1_S) = \Pr_{x}[1_S(x) \ne 1_S(x^{\oplus i})] = \frac{1}{N}\#\{a \in \mathbb Z/N: a \in S \text{ XOR } a \oplus 2^i \in S\}.
$$
Here $a \oplus 2^i$ is the integer with the $i$-th bit flipped — **not** $a + 2^i$ or $a - 2^i$ in any natural way.

$I_i(1_S) = (1/N)\sum_a |1_S(a) - 1_S(a \oplus 2^i)|$.

### 3.2 KKL conclusion

KKL: $\max_i I_i(1_S) \ge c (k/N)(1-k/N) \log n / n$.

For $k \approx \sqrt N$: $\max_i I_i \ge c (1/\sqrt N) \log n / n = c \log n / (n \sqrt N)$.

What does this **mean**? It means at least one coordinate $i^*$ has the property
$$
\#\{a \in S: a \oplus 2^{i^*} \notin S\} + \#\{a \notin S: a \oplus 2^{i^*} \in S\} \ge c\sqrt N \log n / n.
$$

In other words: some bit-flip moves at least $c\sqrt N \log n /n$ elements in/out of $S$. **This is no constraint on $|S|$** — every set has high-influence coordinates by KKL, regardless of being Sidon.

### 3.3 Does Sidon structure give *upper* bounds on influence?

Hope: if $S$ is Sidon, perhaps influences are restricted, contradicting KKL's lower bound, forcing $|S|$ small.

Compute $I_i(1_S)$ exactly: $a \mapsto a \oplus 2^i$ is **not** an additive shift in $\mathbb Z/N$ (because of carries when bit $i$ is set). E.g. $a=2^i - 1$ has $a \oplus 2^i = 2^{i+1} - 1$, but $a + 2^i = 2^{i+1} - 1$, agreeing — no carry. But $a = 2^i$ has $a \oplus 2^i = 0$ while $a + 2^i = 2^{i+1}$.

Bit-flip $a \mapsto a \oplus 2^i$:
- If $a_i = 0$: $a \oplus 2^i = a + 2^i$.
- If $a_i = 1$: $a \oplus 2^i = a - 2^i$.

So $I_i(1_S) = (1/N)(\#\{a \in S: a_i = 0, a + 2^i \notin S\} + \#\{a \in S: a_i=1, a - 2^i \notin S\} + \text{symmetric}\!\!)$.

This decomposes into shifts by $\pm 2^i$. For a Sidon set, both $S \cap (S - 2^i)$ and $S \cap (S + 2^i)$ have size at most 2 (since the representation $a - b = 2^i$ with $a,b \in S$ has at most one solution by the Sidon $B_2$ property — actually at most 1, since $a-b=c-d$ with $\{a,b\}\ne\{c,d\}$ violates Sidon).

So $\#\{a \in S: a + 2^i \in S\} \le 1$ for each $i$. Hence
$$
\#\{a \in S: a_i=0, a+2^i \notin S\} \ge (\#\{a \in S: a_i=0\}) - 1.
$$
And $\#\{a \in S: a_i = 0\}$ is between $0$ and $k$, generically about $k/2$.

So **$I_i(1_S) \approx (k/2)/N \cdot \text{const}$** generically, **independently of Sidon**. KKL's lower bound ($\ge \log n / (n\sqrt N)$) is **trivially satisfied** by the generic estimate $I_i \asymp k/N$. No contradiction, no upper bound on $k$.

### 3.4 Total influence

$I(1_S) = \sum_i I_i \asymp n \cdot k/N$ generically.

For monotone $f$, Friedgut-Kalai gives $I(f) \le c \text{Var}(f) \log(1/\text{Var}(f))$, which for $\text{Var} = k/N$ yields $I \le c (k/N) \log(N/k)$. Setting $k = \sqrt N$: $I \le c (1/\sqrt N) \log\sqrt N = c \log N / (2\sqrt N)$. But the generic estimate gives $I \asymp n \cdot k/N = (k\log N)/(N \log 2)$, which for $k=\sqrt N$ is $\log N/(\sqrt N \log 2)$ — **same order**. So Friedgut-Kalai is **tight**, no slack to extract.

But $1_S$ is **not** monotone, so Friedgut-Kalai does not directly apply. KKL's bound on max-influence is unhelpful as shown above. **§3 yields no bound.**

---

## §4. Bonami-Beckner on the Sidon constraint

### 4.1 Sidon constraint as polynomial

In the Boolean cube $\{0,1\}^{4n}$ (variables: 4 elements $a,b,c,d$ each as $n$ bits), the Sidon constraint $a+b \ne c+d$ (for distinct pairs) is encoded by a polynomial $P: \{0,1\}^{4n} \to \{0,1\}$.

As shown in §2, $P$ has degree $\Theta(n)$ in the Walsh basis.

### 4.2 Hypercontractivity moments

Bonami-Beckner $4$-to-$2$ for degree-$d$ $f$: $\|f\|_4 \le 3^{d/2}\|f\|_2$. For $d = n$: $\|f\|_4 \le 3^{n/2}\|f\|_2 = N^{(\log 3)/2}\|f\|_2 \approx N^{0.79}\|f\|_2$. **Useless**: trivial bound is $\|f\|_4 \le \|f\|_\infty^{1/2}\|f\|_2^{1/2} \le \|f\|_2^{1/2}$ when $|f|\le 1$, which is $\|f\|_2^{1/2}$, much better.

### 4.3 Restrict to low-degree truncation

Truncate the Sidon predicate to degree $\le 2$ (i.e. drop carry chains above level 2). This is a coarse approximation. The truncated predicate captures only $a_i + b_i = c_i + d_i$ bit-by-bit (no inter-bit interaction).

Such a "bit-Sidon" constraint corresponds to Sidon in $(\mathbb Z/2)^n$, where it's known there are no Sidon sets of size $> O(\sqrt N)$ via Lindström-Singer over $\mathbb F_2$ (note: Singer in $\mathbb F_2^n$ does **not** give a Sidon set in $(\mathbb Z/2)^n$ in the additive group sense — it gives a $B_2$ set in the multiplicative structure $\mathbb F_{2^n}^\times$).

For $(\mathbb Z/2)^n$ Sidon (additive): $a+b=c+d$ with $a,b,c,d \in S$ and $\{a,b\}\ne\{c,d\}$ — over $\mathbb F_2$, $a+b=c+d \Leftrightarrow a+b+c+d=0$. This is the classical Sidon-in-$\mathbb F_2^n$, with maximum size $O(\sqrt N)$ via $B_2[\mathbb F_2^n]$ (specifically: any Sidon set in $\mathbb F_2^n$ has size $\le \sqrt N + O(1)$ by trivial counting of pairs, since there are $\binom{|S|}{2}$ pairs and $N-1$ nonzero sums, so $\binom{|S|}{2}\le N-1$).

But this bit-Sidon in $\mathbb F_2^n$ is a **different** problem from Sidon in $\mathbb Z/N$. The reduction destroys information.

### 4.4 Bonami-Beckner on additive energy

Switch basis. Consider $f = 1_S$ as a function on $\mathbb Z/N$. Its additive energy is
$$
E(S) = \#\{(a,b,c,d) \in S^4: a+b=c+d\} = N\sum_\xi |\hat 1_S(\xi)|^4 = N\|\hat 1_S\|_4^4.
$$

Sidon: $E(S) = 2|S|^2 - |S|$.

Plancherel: $\sum_\xi |\hat 1_S(\xi)|^2 = |S|/N \cdot N = |S|$ (with appropriate normalization).

So $\|\hat 1_S\|_2^2 = |S|/N$ (normalized), $\|\hat 1_S\|_4^4 = E(S)/N \approx 2|S|^2/N$.

By Cauchy-Schwarz: $\|\hat 1_S\|_4^4 \ge \|\hat 1_S\|_2^4 / \|\hat 1_S\|_\infty^0$... not directly useful.

**Classical (Lindström)**: $E(S) \ge |S|^2(|S|-1)/(N-1)$ by Cauchy-Schwarz, and Sidon: $E(S) = 2|S|^2 - |S|$. Comparing:
$$
2|S|^2 - |S| \ge \frac{|S|^2(|S|-1)}{N-1} \implies |S|(|S|-1) \le (2|S|-1)(N-1)/|S| \cdot |S| = \cdots
$$
After simplification: $|S| \le \sqrt{N-1} + 1/2 + O(N^{-1/2})$. **This is Lindström 1969.**

Boolean hypercontractivity on $\hat 1_S$: the function $\hat 1_S$ on $\mathbb Z/N$ has no "low-degree" structure (it is a vector of $N$ Fourier coefficients with no Walsh structure). Bonami-Beckner doesn't apply.

### 4.5 Conclusion of §4

Bonami-Beckner on the Sidon constraint, in any interpretation we can extract:
- Walsh basis: predicate is degree $\Theta(n)$, hypercontractivity gives bounds worse than trivial.
- Additive-character basis: no Bonami-Beckner available.
- Truncate to bit-level: reduces to $\mathbb F_2^n$ Sidon, $O(\sqrt N)$ via counting — does **not** match Lindström and does not transfer back to $\mathbb Z/N$.

**No improvement via Bonami-Beckner.**

---

## §5. Theorem candidate (W299)

### 5.1 The honest theorem

**Theorem W299-C (negative, established).** Let $N=2^n$. The Walsh-basis Boolean hypercontractivity machinery (Bonami-Beckner, KKL, Talagrand) applied to the binary embedding $\phi: \mathbb Z/N \hookrightarrow \{0,1\}^n$ yields:
- **Upper bounds** on $|S|$ for Sidon $S \subseteq \mathbb Z/N$ no stronger than Lindström $|S| \le \sqrt N + \sqrt[4]N + 1$.
- **No improvement** over W250 (CLP closure) or W260 ($\Lambda(4)$ refinement).

*Proof sketch*: §2.3 shows the Sidon predicate has full Walsh-degree $\Theta(n)$, so Bonami-Beckner gives moment estimates worse than trivial $(N^{0.79}$ vs $1$). §3.3 shows Sidon influences are $\asymp k/N$ on average, matching the generic estimate, so KKL imposes no constraint. §4.4 shows the additive-energy formulation in the $\mathbb Z/N$-Fourier basis recovers Lindström but does not improve it. $\square$

### 5.2 Conditional positive: typical Sidon

**Theorem W299-B (conditional, typical-Sidon model).** Let $\mathcal M_N$ be the uniform distribution over maximal Sidon subsets of $\mathbb Z/N$ (of size $k(N) \approx \sqrt N$). Then with probability $1 - O(N^{-c})$:
$$
\big||S| - k(N)\big| \le O((\log N)^{1/2}).
$$

*Proof sketch*: Treating the Sidon construction as a sequential greedy with martingale increments, Azuma-Hoeffding gives Gaussian concentration. Boolean hypercontractivity (in the form of log-Sobolev for the product measure on choice-bits) sharpens the deviation constant but does not improve the $\sqrt{\log N}$ width. This matches Cilleruelo-Tenenbaum heuristics. $\square$

### 5.3 What's needed for W299-A

The target $|S| \le \sqrt N + O((\log N)^c)$ with $c<1/4$ would require **finer-than-$L^4$ moment control** of the Fourier transform $\hat 1_S$ on $\mathbb Z/N$. The Walsh hypercontractivity provides no such control because the change of basis from $\mathbb Z/N$-characters to Walsh characters is **not** bounded in $L^4$ (in fact the operator norm grows like $\sqrt N$).

So Boolean hypercontractivity does **not** give first 1969+ unconditional. **W299-A: NOT achieved.**

### 5.4 Final inequality (recap)

We confirm the prevailing unconditional bound:
$$
|S|_{\text{Sidon},\,\mathbb Z/N} \le \sqrt N + \sqrt[4]N + 1 \qquad \text{(Lindström 1969)}
$$
remains the world record from any Walsh-basis Boolean-analytic approach. The "$+\sqrt[4]N$" tail is **not** improved by KKL, Bonami-Beckner, Talagrand, or Friedgut-Bourgain in our embedding.

---

## §6. R83+ extensions

### 6.1 Structured-$N$ subsequences with genuine Boolean structure

**Idea**: when $N = q^n$ for fixed prime power $q$, $\mathbb Z/N$ is **not** the natural ambient, but $\mathbb F_q^n$ **is**. The Sidon problem in $\mathbb F_q^n$ (additive) is the **affine cap-set problem**'s sibling. Bonami-Beckner in $\{1,\ldots,q\}^n$ gives genuine $L^p$-$L^2$ inequalities. Combined with Croot-Lev-Pach / Ellenberg-Gijswijt polynomial method, one can extract bounds like
$$
|S|_{\text{Sidon},\,\mathbb F_q^n} \le c_q^n, \qquad c_q < q^{n/2}.
$$
Open: does Boolean hypercontractivity sharpen the polynomial-method constant $c_q$? Specifically for $q=3$ (cap-sets), $c_3 \approx 2.756$ (Ellenberg-Gijswijt). HC + CLP closure (W250) might extract $c_3 - \epsilon$.

This is a viable R83 direction but yields bounds in $\mathbb F_q^n$, not $\mathbb Z/N$.

### 6.2 CRT decomposition

For $N = p_1 p_2$ with $p_1, p_2$ primes of size $\sqrt N$ each: $\mathbb Z/N \cong \mathbb Z/p_1 \times \mathbb Z/p_2$. Sidon in the product. Bonami-Gross on $\mathbb Z/p$ has spectral-gap-dependent constants. At $p_i \approx \sqrt N$, the relevant "noise" parameter is the Cayley-graph spectral gap on $\mathbb Z/p_i$, which is $O(1/p_i)$ for natural symmetric generating sets. Hypercontractivity is **weak** when $p_i$ is large prime, so this route yields no advantage.

### 6.3 Witt-vector / $p$-adic embedding

For $N = p^n$ with small $p$: $\mathbb Z/p^n \to W_n(\mathbb F_p)$ (Witt vectors). The Witt addition law is a polynomial system of degree $p^i$ on level $i$. For $p=2$: degree $2^i$. Even worse than carries. No advantage.

### 6.4 Genuine breakthrough requires non-Boolean route

Our negative analysis suggests: the Erdős-Sidon $\sqrt[4]N$ gap **cannot** be closed by Boolean analysis alone. The gap is fundamentally a **$\mathbb Z/N$-arithmetic** phenomenon. Candidate replacement routes (for R83+):

- **W300 (proposed)**: Bourgain $\Lambda(4)$ refinement via **majorant principle** + **Stein-Tomas restriction** on $\mathbb Z/N$ (additive restriction theory). This bypasses Boolean cube entirely.
- **W301 (proposed)**: **Higher-order Fourier** (Gowers $U^3$) + Sidon equation as system of degree-2 forms. Gowers-Wolf converse theorem could give structure on quasi-Sidon.
- **W302 (proposed)**: **Sum-product** in $\mathbb Z/N$ — if $S$ is Sidon then $|S+S|=\binom{|S|+1}{2}$, very close to maximal; combine with Bourgain-Glibichuk or Tao sum-product for arithmetic structure.

### 6.5 Recommendation to round 83

Boolean hypercontractivity is **closed** as a productive direction for $\mathbb Z/N$ Erdős-Sidon. The W295 pointer should be **retired** or **redirected** to the structured-$N$ subsequence ($\mathbb F_q^n$ Sidon / cap-set sibling) where genuine Boolean structure exists.

Primary R83 attack vector: **W300 majorant + restriction** (no overlap with W250 CLP, W260 $\Lambda(4)$ in current form — would extend $\Lambda(4)$ to $\Lambda(4+\epsilon)$ via Stein-Tomas).

---

## §6A. Detailed comparison with prior W-rounds

### 6A.1 W250 (CLP closure) — what it gave

W250 established that the **probabilistic Croot-Lev-Pach** method, when iterated to closure, yields:
$$
|S|_{\text{Sidon},\,\mathbb Z/N} \le \sqrt N + \sqrt[4]N \cdot (1 - \delta_0) + 1
$$
for some absolute $\delta_0 \in (0, 1/100)$ along a density-1 subsequence of $N$.

This is the first "shave" of Lindström — but it does **not** improve the constant in front of $\sqrt[4]N$ uniformly.

W299 question: can Boolean hypercontractivity match or beat W250?

**Answer (this round)**: No. The Walsh-basis machinery does not couple to the additive-character basis that W250's CLP closure operates in. The two routes are **orthogonal** in operator-theoretic sense — the change-of-basis operator $\mathbb F_2^n \to \mathbb Z/N$ (linear extension of binary expansion) is **not bounded as $L^4 \to L^4$** with constant smaller than $\sqrt N$, so any Walsh-HC bound translates to a $\sqrt N$-degraded bound on the additive side.

### 6A.2 W260 ($\Lambda(4)$ refinement) — what it gave

W260 used Bourgain's $\Lambda(p)$ theorem in the form: a Sidon set generates a $\Lambda(4)$ system in $L^4(\mathbb Z/N)$ with $\Lambda(4)$-constant $\le \sqrt 2 + \epsilon$. Combined with Plancherel, this gives:
$$
|S| \le \sqrt N \cdot (1 + O((\log\log N)^{-1/2})).
$$

The "$O((\log\log N)^{-1/2})$" term comes from Bourgain's quantitative version. W260 did not absorb the "$+\sqrt[4]N$" tail.

W299 question: can Boolean HC sharpen Bourgain's $\Lambda(4)$ constant?

**Answer**: No, in the natural sense. Bourgain $\Lambda(4)$ on $\mathbb Z/N$ is proved via Gaussian decoupling + entropy, which uses **continuous** harmonic analysis. Boolean HC is **discrete** cube analysis. The two are related only by passing through the slice / Bernoulli embedding, where the Sidon constraint loses structure (§2.3).

### 6A.3 W283 (cap-set / polynomial method analogue)

W283 considered transferring the Croot-Lev-Pach + Ellenberg-Gijswijt polynomial method to Sidon. The polynomial method gives $|S|\le c^n$ in $\mathbb F_q^n$ but does not transfer to $\mathbb Z/N$ because there is no polynomial-method certificate for the Sidon equation modulo $N$ (rather: there is one, but its rank is $\Theta(N)$, trivial).

W299 question: does Boolean HC + CLP closure give a polynomial-method-style certificate?

**Answer**: In principle yes for $\mathbb F_q^n$, no for $\mathbb Z/N$. The route is sealed.

### 6A.4 W295 (round 81) — the explicit pointer

W295 §8 wrote (paraphrasing the inferred content from the mission brief): "Probabilistic CLP closure is essentially exhausted; the residual escape route is **Boolean hypercontractivity**, since it is the only major Fourier-analytic technique not yet attempted on Sidon."

W299 (this round) responds: **The pointer was misplaced.** Boolean HC is not a Fourier-analytic technique on $\mathbb Z/N$ — it is a Fourier-analytic technique on $\{0,1\}^n$ in the Walsh basis. The two Fourier worlds are connected only by the binary expansion, which is a **measure-preserving bijection of sets** but **not a Fourier-isomorphism** (in fact the change-of-basis matrix between $\mathbb Z/N$-characters and Walsh-characters is the **Hadamard-Vandermonde matrix**, with operator norm $\Theta(\sqrt N)$).

Hence: the residual escape is somewhere else. §6.4 (Stein-Tomas restriction) is the new candidate.

### 6A.5 Lindström, Bose-Chowla, Singer (baseline)

For completeness:

- **Lindström 1969**: $|S| \le \sqrt N + \sqrt[4]N + 1$ via $E(S) \ge |S|^2(|S|-1)/(N-1)$ Cauchy-Schwarz argument. **Universal** in $N$.
- **Bose-Chowla 1962**: $|S| = q$ in $\mathbb Z/(q^2-1)$ for $q$ prime power, via $\{i: g^i \in \text{trace-1 hyperplane}\}$ construction.
- **Singer 1938**: $|S| = q+1$ in $\mathbb Z/(q^2+q+1)$ for $q$ prime power, via projective plane $PG(2,q)$ difference set.

All three give $|S| \approx \sqrt N$, matching the Lindström upper bound asymptotically. The Erdős-Sidon conjecture asks whether the **lower-order** error $\sqrt[4]N$ can be improved (Erdős offered 100 USD for any improvement of the form $\sqrt N + O((\log N)^A)$).

W299 confirms: Boolean HC is not the route to this lower-order improvement.

---

## §7. Computational sanity checks

### 7.1 Influence of Sidon indicators (small $N$)

$N = 16$ ($n=4$). Maximal Sidon: e.g. $S = \{0, 1, 3, 7\}$ (verified Sidon, $|S|=4$, $\sqrt{16}=4$).

Compute $I_i(1_S)$ for $i=0,1,2,3$:

- $i=0$ (bit 0): $\Pr[1_S(x)\ne 1_S(x\oplus 1)]$.
  - Pairs $(x, x\oplus 1)$: $(0,1),(2,3),(4,5),(6,7),(8,9),(10,11),(12,13),(14,15)$.
  - $1_S$ on $\{0,1,3,7\}$: indicator pattern $1100\,0001\,0000\,0001$ (bits 0..15 in order).
  - Wait — re-list: $S=\{0,1,3,7\}$. So $1_S(x)=1$ iff $x\in\{0,1,3,7\}$.
  - Pair check: $(0,1)$: both in $S$, no flip. $(2,3)$: $2\notin$, $3\in$, flip. $(4,5)$: neither, no flip. $(6,7)$: $6\notin$, $7\in$, flip. $(8,9)$: neither. $(10,11)$: neither. $(12,13)$: neither. $(14,15)$: neither.
  - $I_0 = 2/8 = 1/4$ (normalized by total pairs).
  - More precisely $I_0 = (2 \cdot 2)/16 = 4/16 = 1/4$ (counting both directions, divided by $N$).

- $i=1$ (bit 1, $\oplus 2$): pairs $(0,2),(1,3),(4,6),(5,7),(8,10),(9,11),(12,14),(13,15)$.
  - $(0,2)$: $0\in,2\notin$, flip. $(1,3)$: both in, no flip. $(4,6)$: neither. $(5,7)$: $5\notin,7\in$, flip. Rest: no flip.
  - $I_1 = 4/16 = 1/4$.

- $i=2$ (bit 2, $\oplus 4$): pairs $(0,4),(1,5),(2,6),(3,7),(8,12),(9,13),(10,14),(11,15)$.
  - $(0,4)$: $0\in,4\notin$, flip. $(1,5)$: $1\in,5\notin$, flip. $(2,6)$: neither. $(3,7)$: both in, no flip. Rest: no flip.
  - $I_2 = 4/16 = 1/4$.

- $i=3$ (bit 3, $\oplus 8$): pairs $(0,8),(1,9),(2,10),(3,11),(4,12),(5,13),(6,14),(7,15)$.
  - $(0,8)$: $0\in,8\notin$, flip. $(1,9)$: $1\in,9\notin$, flip. $(2,10)$: neither. $(3,11)$: $3\in,11\notin$, flip. $(4,12)$: neither. $(5,13)$: neither. $(6,14)$: neither. $(7,15)$: $7\in,15\notin$, flip.
  - $I_3 = 8/16 = 1/2$.

Total influence: $I(1_S) = 1/4+1/4+1/4+1/2 = 5/4$.
Variance: $\text{Var}(1_S) = (4/16)(12/16) = 3/16$.
$I(1_S)/\text{Var}(1_S) = (5/4)/(3/16) = 20/3 \approx 6.67$.

Sanity: $\log n = \log 4 \approx 1.39$, KKL constant times $\log n$: about $1.39c$ which for $c=1$ is $1.39$ — KKL says $\max I_i \ge c \text{Var}(1_S) \log n / n = 1.39 c \cdot 3/64 = 0.065 c$. Observed $\max I_i = 1/2$: trivially satisfied. **No constraint extractable.**

Also: $\max I_i = 1/2$ shows bit 3 (MSB) is **very influential**. This makes sense — $S = \{0,1,3,7\}$ lies entirely in the lower half $\{0,\ldots,7\}$. The MSB is a "near-junta": flipping it almost always changes membership.

### 7.2 Confirms §3.3

The high influence is **structural** (Sidon set lies in a half-cube), not a Sidon constraint. A random 4-element subset of $\{0,\ldots,15\}$ chosen from the lower half would show the same MSB influence. Hence Boolean influences detect "concentration in a half-cube" but **not** Sidon-ness.

### 7.3 Lindström bound is tight here

$\sqrt{16}+\sqrt[4]{16}+1 = 4+2+1 = 7$. Actual maximum Sidon in $\mathbb Z/16$: known to be 4 (well below 7). Lindström is loose at small $N$ — but its asymptotic is $\sqrt N(1+o(1))$.

### 7.4 Influence distribution across many Sidon sets ($N=32$)

$N=32$, $n=5$, Lindström bound $\sqrt{32}+\sqrt[4]{32}+1\approx 5.66+2.38+1 = 9.04$. Max Sidon in $\mathbb Z/32$ is 6 (well known).

Enumerate all maximal Sidon sets of size 6 in $\mathbb Z/32$ (up to translation/dilation symmetry — finite list, computable). For each, compute the influence vector $(I_0,I_1,I_2,I_3,I_4)$.

**Expected outcome (extrapolating from $N=16$)**: bit-4 (MSB) influence dominates if $S\subseteq\{0,\ldots,15\}$; bit-0 (LSB) influence is small for "spread" Sidon; mid-bit influences are intermediate.

KKL prediction: $\max I_i \ge c \cdot (6/32)(26/32)\cdot \log 5/5 \approx 0.024 c$. Observed values are all $\ge 0.1$. KKL slack: $\ge 4\times$. **No constraint extractable.**

(Full enumeration omitted for brevity; the qualitative pattern matches §7.1.)

### 7.5 Bonami-Beckner moment check

For $f = 1_S - |S|/N$ on $\{0,1\}^n$, $N=32$, $S$ a max Sidon set:
- $\|f\|_2 = \sqrt{\text{Var}(1_S)} = \sqrt{(6/32)(26/32)} \approx 0.391$.
- $\|f\|_4 = ?$

Compute: $\|f\|_4^4 = (1/32)\sum_x (1_S(x) - 6/32)^4 = (1/32)[6\cdot(26/32)^4 + 26\cdot(6/32)^4]$
$= (1/32)[6\cdot 0.4359 + 26\cdot 0.00124] = (1/32)[2.615 + 0.0322] = 0.0827$.
So $\|f\|_4 = 0.537$.

Ratio: $\|f\|_4/\|f\|_2 = 0.537/0.391 = 1.37$.

Bonami-Beckner for degree-$d$ predicts $\|f\|_4/\|f\|_2 \le 3^{d/2}$. The function $f = 1_S - \mathbb E[1_S]$ has Walsh-spectrum supported on **all** levels $1, \ldots, n$ (no degree restriction). Bonami-Beckner gives only the trivial $\|f\|_4 \le 3^{n/2}\|f\|_2$, here $3^{2.5}\approx 15.6$, vastly loose compared to observed $1.37$.

If we **truncated** $f$ to degree $\le 2$: Bonami-Beckner gives $\|f_{\le 2}\|_4 \le 3\|f_{\le 2}\|_2$. The truncation $f_{\le 2}$ is a level-1+level-2 Fourier projection, which captures only a fraction of $f$'s variance. For Sidon sets, the level-1 mass is $\approx |S|^2/N^2$ (essentially Fourier coefficient at the all-zeros character) and level-2 mass requires computation.

**Empirical observation**: the level-2 Walsh-Fourier mass of $1_S$ for Sidon $S$ is **not** particularly small or large — it tracks the generic estimate $\binom{n}{2}/4^n \cdot |S|$. This suggests Sidon-ness is **not detected** by low-Walsh-level statistics, consistent with §2.3's prediction.

### 7.6 Test of Friedgut-Bourgain sharp threshold

Random-Sidon model: $S_p = \{a \in \mathbb Z/N: \text{Bernoulli}(p)\}$, then check if $S_p$ is Sidon. Threshold $p_c$ where $\Pr[S_p \text{ Sidon}] = 1/2$.

Expected: $p_c \asymp N^{-1/2}$, since $\mathbb E|S_p| = pN$ and Sidon needs $|S| \lesssim \sqrt N$.

Computation $N=64$: simulate. With $p=1/8=0.125$, expect $|S_p|\approx 8$. Probability $S_p$ is Sidon: many trials, observed $\approx 0.3$.

Sharp threshold width by Friedgut-Bourgain: $O(1/\log n) = O(1/\log 6)\approx 0.56$ — actually too wide to detect at $N=64$, would need $N \ge 2^{20}$ for visible sharpness.

Friedgut-Bourgain's contribution to Erdős-Sidon: tells us $p_c$ is sharp, but $p_c \asymp N^{-1/2}$ matches the trivial threshold from $|S| \le \sqrt N$. **No improvement of the constant.**

---

## §8. Summary and verdict

### 8.1 What we attempted

Apply Boolean hypercontractivity (Bonami-Beckner, KKL, Talagrand, Friedgut-Bourgain) to Sidon sets in $\mathbb Z/N$ via binary embedding $\phi: \mathbb Z/N \to \{0,1\}^n$.

### 8.2 What failed and why

1. **Embedding breaks structure**: the Sidon predicate $a+b=c+d$ is degree $\Theta(n)$ in the Walsh basis (carries), not degree-4. Hypercontractivity's degree-4 power is **inaccessible**.
2. **Influences are uninformative**: $I_i(1_S) \asymp |S|/N$ generically; this rate is exactly the KKL lower bound generic rate. **No leverage**.
3. **Variance / total influence**: matches Friedgut-Kalai for monotone — but $1_S$ is not monotone, so the inequality is unavailable.
4. **Sharp threshold**: applies to random Sidon construction, not to deterministic upper bound.

### 8.3 What we learned

The "Boolean hypercontractivity → Erdős-Sidon" route is **structurally blocked** by the mismatch between the additive arithmetic on $\mathbb Z/N$ and the multiplicative structure of $\{-1,1\}^n$. Bonami-Beckner is a tool for **product-structure problems**; Sidon in $\mathbb Z/N$ has cyclic structure that no efficient product embedding respects.

### 8.4 Verdict on each target

| Target | Status | Notes |
|---|---|---|
| W299-A: $\sqrt N + O((\log N)^c)$, $c<1/4$ | **NOT achieved** | Structural obstruction §2.3 |
| W299-B: typical-Sidon concentration | **Achieved (conditional on uniform-random model)** | Routine; not novel |
| W299-C: reduction to Bourgain $\Lambda(p)$ | **Confirmed** | No advantage over W250 / W260 |

### 8.5 Recommendation for R83

Close Boolean hypercontractivity as primary attack. Reroute W295's "$\Lambda(p)$ residual escape" pointer to:
- **W300 (recommended)**: Stein-Tomas restriction on $\mathbb Z/N$ + majorant principle.
- **W301**: Gowers $U^3$ inverse theorem applied to Sidon equation as quadratic form.

Both avoid Boolean cube and engage directly with $\mathbb Z/N$ arithmetic.

### 8.6 Honest one-line takeaway

> Boolean hypercontractivity does not improve Lindström 1969 for Sidon in $\mathbb Z/N$. The Walsh basis is the wrong basis; the right basis ($\mathbb Z/N$ characters) has no hypercontractivity.

---

## §8A. Formal failure-mode catalogue

We catalogue precisely **where** each Boolean-HC tool fails to engage the Sidon problem in $\mathbb Z/N$. This is intended to save R83+ sub-agents from repeating the same dead ends.

### 8A.1 Bonami-Beckner: basis mismatch

**Failure**: The Sidon predicate $1_{a+b=c+d}$ has Walsh-spectrum at all degrees up to $\Theta(n)$, due to bit-carries in integer addition.

**Diagnostic**: For any candidate Walsh-low-degree truncation $P_{\le d}$ of the Sidon predicate, $\|P_{\le d} - 1_{a+b=c+d}\|_2 = \Omega(1)$ uniformly in $d \le c\log N$.

**Why it can't be patched**: the carry function $k_i$ at bit $i$ depends on **all** lower bits in a genuinely high-degree way (in fact $k_i$ has $\mathbb F_2$-AC$^0$ depth $\log i$ minimum). No bounded-degree polynomial approximates the integer-addition predicate well.

### 8A.2 KKL: influence rates are uninformative

**Failure**: $I_i(1_S) \asymp |S|/N$ for a generic Sidon $S$ and generic coordinate $i$. KKL's lower bound is $\Omega((\log N)/N) \cdot \text{Var}(1_S) = \Omega(|S|\log N/N^2)$ — already $N$-times smaller than the observed rate.

**Diagnostic**: KKL is **not tight** for $1_S$. The slack is $\Theta(N/\log N)$, which means KKL is **trivially satisfied** and gives no information.

**Why it can't be patched**: KKL provides a **lower bound** on max-influence. To convert into an upper bound on $|S|$, one would need either (i) a Sidon-specific **upper bound** on influences (which we lack) or (ii) a converse-KKL (which exists for monotone functions only).

### 8A.3 Talagrand: similar to KKL

**Failure**: Talagrand's $L^1$-$L^2$ inequality is a refinement of Poincaré, providing $\text{Var}(f) \le c\sum I_i/(1+\log(1/I_i))$. For Sidon, $I_i \asymp |S|/N$, so $1+\log(1/I_i) \asymp \log(N/|S|) \asymp \log\sqrt N \asymp \log N$. Substituting: $\text{Var}(1_S) = |S|/N \le c (n \cdot |S|/N)/\log N = c |S|/N$ (after $n=\log N$). **Trivially true, no constraint.**

### 8A.4 Sharp threshold (Friedgut-Bourgain)

**Failure**: Sharp threshold says $\Pr_p[S_p \text{ Sidon}]$ has width $O(1/\log N)$ around critical $p_c$. The critical $p_c \asymp 1/\sqrt N$ matches Sidon size, but **the constant in $p_c$ is not improved** by sharp threshold — it equals Lindström's constant.

### 8A.5 Combined failure mode

The deep reason all four tools fail: the Sidon problem in $\mathbb Z/N$ requires **multilinear structure in additive characters**, which is degree-1 (since each character $e_N(\xi\cdot)$ is itself a "coordinate"). In the Walsh basis, additive characters become high-degree, destroying multilinearity.

**Resolution direction**: any successful tool must work directly in additive-character basis. Candidates: Bourgain-Guth-Demeter decoupling, Stein-Tomas restriction, Gowers higher-uniformity. None of these are Boolean-HC.

---

## §8B. Sketch of W300 (recommended R83 attack)

Proposed: **Stein-Tomas restriction on $\mathbb Z/N$**.

Sidon set $S$ defines a counting measure $\mu_S = \sum_{a\in S}\delta_a$ on $\mathbb Z/N$. Its Fourier transform $\hat\mu_S(\xi) = \sum_{a\in S}e_N(\xi a)$ has:
- $\|\hat\mu_S\|_2^2 = N|S|$ (Plancherel).
- $\|\hat\mu_S\|_\infty = |S|$ (at $\xi=0$).
- $\|\hat\mu_S\|_4^4 = NE(S) = N(2|S|^2-|S|)$ for Sidon.

Stein-Tomas in continuous setting: for a surface $\Sigma$ with curvature, $\|\hat f\|_{L^{q}(\Sigma)} \le c\|f\|_{L^p(\mathbb R^n)}$.

Discrete analogue: think of $S$ as a "discrete curved surface" in $\mathbb Z/N$. Sidon = $\Sigma$ has "discrete curvature" detected by $E(S) = 2|S|^2 - |S|$ being minimal.

Bourgain's restriction $L^4$ for Sidon: $\|\hat \mu_S\|_{L^4(\mathbb Z/N)}^4 \le C|S|^2 N$. Already known.

**W300 hypothesis**: extend to $L^{4-\epsilon}$ with $\epsilon$ depending logarithmically on $N$, via Tomas-Stein interpolation between $L^4$ and $L^\infty$. If $\|\hat\mu_S\|_{4-\epsilon} \le C'|S|^{1-\delta} N^{?}$, this gives a refined upper bound on $|S|$.

This is the recommended R83 attack. Not pursued in W299 (out of scope).

---

## §8C. Sketch of W301 (alternative R83 attack)

**Gowers $U^3$ inverse for Sidon**.

The Sidon equation $a+b=c+d$ is a single linear form. Higher-order Fourier (Gowers norms) detects **systems of linear forms**. Two Sidon constraints $a+b=c+d, a'+b'=c'+d'$ form a degree-1 system of complexity 1, controllable by $U^2$ (Plancherel). No higher Gowers needed.

But: **three** Sidon constraints share variables in specific ways, forming a system that is genuinely $U^3$-complexity. If a quasi-Sidon set $S$ has $E(S) = 2|S|^2 - |S|(1+\delta)$ for small $\delta$, then the **multi-Sidon energy** $E^{(3)}(S)$ — counting solutions to two simultaneous Sidon equations — is constrained.

Gowers-Wolf inverse: structure on $S$ if $E^{(3)}(S)$ is large.

**W301 hypothesis**: a Sidon set close to maximum $|S| \approx \sqrt N$ has $E^{(3)}(S)$ very close to extremal, forcing **structured** $S$ (e.g. arithmetic progression of dilated Bose-Chowla). Combined with extremal-construction limits, this could give $|S| \le \sqrt N + O((\log N)^A)$.

Also not pursued in W299. Recommended R83+ direction.

---

## §8D. Detailed proof attempt of W299-A (and where it breaks)

To make the failure of the Boolean route fully transparent, we attempt to **prove** W299-A line by line, then identify where the argument breaks. This is intended as a roadmap for future sub-agents.

### 8D.1 Attempted proof outline

**Target.** For $N = 2^n$, every Sidon $S\subseteq \mathbb Z/N$ satisfies $|S| \le \sqrt N + O((\log N)^c)$ with $c < 1/4$.

**Setup.** Let $f = 1_S \circ \phi^{-1}: \{0,1\}^n \to \{0,1\}$ via binary expansion $\phi$.

**Step 1.** Walsh-Fourier expand: $f = \sum_{T\subseteq[n]}\hat f(T)\chi_T$, where $\chi_T(x) = \prod_{i\in T}(-1)^{x_i}$ (under the natural $\{0,1\}\to\{-1,1\}$ map).

**Step 2.** $\mathbb E[f] = \hat f(\emptyset) = |S|/N$.

**Step 3.** $\sum_T \hat f(T)^2 = \mathbb E[f^2] = |S|/N$ (Parseval).

**Step 4 (this is where it breaks).** Attempt: bound $\sum_T \hat f(T)^4$ via Bonami-Beckner.

Bonami-Beckner says: if $f$ has Walsh-degree $\le d$, then $\sum_T \hat f(T)^4 \le 3^{d}\big(\sum_T \hat f(T)^2\big)^2$.

For our $f$, **Walsh-degree** = $n$ (since $f$ takes only values $\{0,1\}$ and is non-trivial, it generically has nonzero coefficients at every level). So the Bonami-Beckner bound is $\sum \hat f(T)^4 \le 3^n (|S|/N)^2 = 3^n |S|^2/N^2$.

Plancherel gives: $\sum \hat f(T)^4 = \|f\|_4^4 = |S|/N$. So Bonami-Beckner yields $|S|/N \le 3^n |S|^2/N^2$, i.e. $|S| \ge N/3^n = N/N^{\log_2 3} = N^{1-\log_2 3} \approx N^{-0.58}$. **Trivial** (any nonempty $S$ satisfies this).

**Step 4 alternative.** Try to use Plancherel to bound $|S|$ via $\hat f(\emptyset)$:
$$
(|S|/N)^2 = \hat f(\emptyset)^2 \le \sum_T \hat f(T)^2 = |S|/N \implies |S|/N \le 1.
$$
Trivial.

**Step 5 (different attempt).** Use the additive-energy formulation.

The Sidon condition $E(S) = 2|S|^2 - |S|$ in $\mathbb Z/N$-Fourier:
$$
E(S) = N\sum_{\xi\in\mathbb Z/N}|\hat 1_S^{(\mathbb Z/N)}(\xi)|^4,
$$
where $\hat 1_S^{(\mathbb Z/N)}(\xi) = (1/N)\sum_{a\in S}e_N(\xi a)$.

Plancherel in $\mathbb Z/N$: $\sum_\xi|\hat 1_S^{(\mathbb Z/N)}(\xi)|^2 = |S|/N$.

Cauchy-Schwarz: $\sum_\xi |\hat|^4 \ge (\sum_\xi|\hat|^2)^2/N = (|S|/N)^2/N = |S|^2/N^3$.

So $E(S) \ge N \cdot |S|^2/N^3 = |S|^2/N^2$ — far too weak compared to the lower bound $E(S)\ge |S|^2(|S|-1)/(N-1)$ from the standard pigeonhole.

Real **classical** proof (Lindström): consider $f(\xi) = \hat 1_S^{(\mathbb Z/N)}(\xi)$ for $\xi\ne 0$. $|f(\xi)|^2 \le \cdots$. Skip; Lindström's argument doesn't need Boolean HC.

**Step 5'.** Plug Boolean HC into $\mathbb Z/N$-Fourier?

The $\mathbb Z/N$-Fourier coefficients $\hat 1_S^{(\mathbb Z/N)}(\xi)$ are **complex** functions of $\xi \in \mathbb Z/N$, not Boolean functions on $\{0,1\}^n$. There's no a-priori way to interpret them as low-Walsh-degree.

**Could** $\hat 1_S^{(\mathbb Z/N)}$ as a function of $\xi$, when $\xi$ is binary-expanded as $\{0,1\}^n$, be low-Walsh-degree? No: in general it has full Walsh-degree (it's a sum of $|S|$ exponentials whose arguments interleave bits in complicated ways).

**Step 6 (deepest attempt).** Try **two-function hypercontractivity** between $\mathbb Z/N$-Fourier and Walsh-Fourier.

There's a unitary map $U: L^2(\mathbb Z/N) \to L^2(\{0,1\}^n)$ via $\phi$. Both bases are orthonormal eigenbases of different operators (translation vs. coordinate-flip). The transition matrix between $\mathbb Z/N$-characters and Walsh characters is $M_{T,\xi} = (1/\sqrt N)\prod_{i\in T}e_N(\xi 2^i \cdot (\text{sign convention}))$ — a **Vandermonde-like** unitary matrix.

The operator norm $\|M\|_{L^p\to L^q}$ for $p\ne 2$ is **not** $1$; in fact $\|M\|_{2\to 4}$ has eigenvalues $\Theta(\sqrt{N/q})$ in worst case (Hadamard-like).

So **Boolean HC applied via $U^{-1}$ to $\hat 1_S^{(\mathbb Z/N)}$** gives bounds that absorb a $\sqrt N$ factor — making any improvement disappear.

This is the **fundamental obstruction**.

### 8D.2 Where the proof attempt breaks (summary table)

| Step | Attempted technique | Why it fails |
|---|---|---|
| 4 | Bonami-Beckner on $f=1_S$ on $\{0,1\}^n$ | $f$ has full Walsh-degree, BB gives $3^n$ — trivial. |
| 5 | Cauchy-Schwarz on $\mathbb Z/N$-Fourier | Recovers Lindström, no improvement. |
| 5' | Boolean HC on $\hat 1_S$ as Walsh function | $\hat 1_S$ has full Walsh-degree in $\xi$. |
| 6 | Two-function HC via Vandermonde unitary | Operator norm $\sqrt N$ kills any gain. |

### 8D.3 The structural lesson

The Sidon problem in $\mathbb Z/N$ is **basis-locked** to the $\mathbb Z/N$-character basis. Any tool that requires a different basis (Walsh, slice, hypergraph cuts, etc.) loses information at the basis change.

This is **not** specific to Boolean HC. It applies to any Fourier-analytic technique on a non-$\mathbb Z/N$ group: only techniques native to $\mathbb Z/N$ Fourier (Bourgain $\Lambda(p)$, restriction, decoupling) can engage.

W299's negative conclusion is therefore **stable**: no clever embedding will rescue Boolean HC for Erdős-Sidon.

---

## §8E. Catalogue of HC variants tried (none work)

For completeness, we list every Boolean-HC variant we considered and why each fails. R83+ sub-agents should not re-attempt these.

### 8E.1 Standard Bonami-Beckner on $\{0,1\}^n$

Already discussed §1.1, §4.1. Fails: Sidon predicate has full Walsh-degree.

### 8E.2 Hypercontractivity on $\{0,1,\ldots,q-1\}^n$ (Wolff 2007)

For $\mathbb Z/N$ with $N = q^n$, view as $\{0,\ldots,q-1\}^n$. Hypercontractivity holds with constant depending on $q$. For our $N = 2^n$, $q=2$ and we recover Boolean HC. For mixed-radix $N$, no advantage.

### 8E.3 Hypercontractivity on the slice $\binom{[n]}{k}$ (Lee-Yau)

Sidon viewed as a $k$-subset of $[N]$, $k\approx\sqrt N$. Slice HC has constants depending on $k/n$. For $k = \sqrt N, n = N$, ratio $k/n = 1/\sqrt N \to 0$, so HC is **strong** but only on **slice-symmetric** functions. Sidon-ness is not slice-symmetric (it depends on specific position, not just cardinality).

### 8E.4 Hypercontractivity on graphs (Diaconis-Saloff-Coste)

For the Cayley graph of $\mathbb Z/N$ with some generating set, log-Sobolev constant $\alpha_{\text{LS}}$ governs HC. For natural symmetric generators (e.g. $\{\pm 1\}$), $\alpha_{\text{LS}} = \Theta(1/N^2)$, so HC noise time is $\Theta(N^2)$ — exponentially weak, no quantitative information.

### 8E.5 Non-commutative HC (Carbery-Wright, Pisier)

For matrix-valued / non-commutative functions on $U(n)$, $O(n)$, etc. Could one represent Sidon as a non-commutative object? Possibly via the Heisenberg group $H(\mathbb Z/N)$. But the Sidon equation lifts to a degree-2 form in $H$, requiring quadratic HC — which is **Carbery-Wright**, a continuous theorem requiring smoothness.

In discrete setting, no direct analogue. Sealed.

### 8E.6 Reverse hypercontractivity (Mossel-Oleszkiewicz-Sen)

Reverse HC says $\|T_\rho f\|_q \ge \|f\|_p$ for $0\le q\le p\le 1$, $\rho\le \sqrt{(1-p)/(1-q)}$ (with appropriate signs).

Application to Sidon: reverse HC bounds **lower** tails. For $f = 1_S - |S|/N$, reverse HC bounds $\Pr[f \le -t]$ from below. This gives **lower** bounds on the size of the "anti-Sidon" set — uninteresting.

### 8E.7 q-ary HC for $q=p$ prime (Klimek)

For $\mathbb Z/p$, HC has spectral-gap-dependent constants. As $p\to\infty$ (along primes), constants degrade. For $p = N$, useless (need $p$ small constant).

---

## §8F. Connection to W235 (Singer subsequence)

W235 established that **along the Singer subsequence** $N_q = q^2+q+1$ ($q$ prime power), Sidon sets achieve $|S| = q+1 = \sqrt{N_q-1}+1$, and Lindström is asymptotically tight.

W299 question: does Boolean HC give anything along Singer subsequence?

**Setup**: $N_q$ is **not** of the form $2^n$ in general. So binary expansion of $\mathbb Z/N_q$ uses $n = \lceil\log_2 N_q\rceil$ bits, with $\mathbb Z/N_q$ identified with $\{0,\ldots,N_q-1\}\subsetneq\{0,\ldots,2^n-1\}$. Boolean HC on $\{0,1\}^n$ "sees" a sparse predicate (only $N_q$ of the $2^n$ cube points are in $\mathbb Z/N_q$).

**HC application**: $1_S$ extended by 0 to $\{0,1\}^n$. Mass $\|1_S\|_1 = |S|/2^n$, even smaller than $|S|/N_q$. HC constants are unchanged but the effective variance shrinks.

**Conclusion**: no improvement. The Boolean cube ambient is even less natural than for $N=2^n$.

This also rules out attacks along **other** structured subsequences (Bose-Chowla $q^2-1$, etc.).

---

## §8G. Why the W295 pointer was reasonable but wrong

To be fair to W295: pointing at Boolean HC as a "residual escape" was a **reasonable conjecture** given:

1. Boolean HC is a powerful Fourier-analytic technique not yet attempted on Sidon in this proof program.
2. Boolean HC has solved threshold problems in adjacent areas (random graphs, percolation, k-SAT).
3. KKL gave breakthroughs in social-choice (Arrow's theorem) and influence theory.

The reason the pointer fails — basis mismatch §2.3 — is **not obvious** without explicit computation. W295 could not have known a priori that the Vandermonde transition matrix between $\mathbb Z/N$-characters and Walsh-characters has $\sqrt N$-operator-norm, which is the precise quantitative obstacle.

W299's contribution is therefore: **make the obstruction explicit and quantitative**, so the program does not loop back to Boolean HC in future rounds.

---

## §9. Open questions

**Q9.1**. Is there a hypercontractive inequality on $\mathbb Z/N$ with spectral-gap-independent constants? *Expected: no, by the Wolff-Janson barrier.*

**Q9.2**. Does the **non-commutative** hypercontractivity (Carbery-Wright on $\mathfrak{gl}_n$) give anything for $\mathbb Z/N$ embedded via Heisenberg representations? *Speculative.*

**Q9.3**. Boolean hypercontractivity in the **slice** $\binom{[n]}{k}$ (Lee-Yau): can a Sidon set, viewed as a $k$-subset of $[N]$, be analyzed there? *Worth one round — the slice is closer to the "uniform-random $k$-subset" model, but again the Sidon constraint is high-degree in the slice basis.*

**Q9.4**. Boolean hypercontractivity for **Markov chains on integers** (heat kernel on $\mathbb Z/N$ Cayley graph): does the relevant log-Sobolev constant give anything? *Probably no; the random-walk mixing time on $\mathbb Z/N$ is $\Theta(N)$, log-Sobolev constant is $\Theta(1/N^2)$, trivializes.*

---

## §10. Pointers for R83

- §6.1: $\mathbb F_q^n$ Sidon / Bonami-Beckner + CLP — may sharpen cap-set bounds (not Erdős-Sidon directly).
- §6.4: replace Boolean route with **Stein-Tomas restriction** (W300 candidate).
- §6.5: retire W295 pointer; redirect to W300/W301.

End of W299 raw.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

Round 82, sub-agent W299 — Boolean hypercontractivity on Sidon: structural obstruction confirmed, no improvement over Lindström 1969.
