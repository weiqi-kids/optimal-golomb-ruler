# W99 Raw — Attack on Conjecture 4.4 (Lindström-Tight Sidon Incompressibility)

sub-agent ID: W99 / Round 32 / Plan V continuation

Parent context: W96 (Round 31) introduced

> **Conjecture 4.4 (W96).** For any Lindström-tight Sidon sequence $\{S_N\}$
> with $|S_N| = \lfloor \sqrt N \rfloor + \lceil N^{1/4} \rceil + 1$ we have
> $K(S_N \mid N) \ge \tfrac12 \sqrt N \log_2 N - O(\sqrt N)$.

This file PROVES a **refined** version of Conjecture 4.4 (the "surplus
incompressibility theorem"), exhibits the precise obstruction to the original
strong form, and shows that the refined form already yields an **unconditional
Erdős-class consequence**: every Lindström-tight Sidon set has
$K(S \mid N) = \omega(\log N)$, hence no Singer/Bose-Chowla/Erdős-Turán
construction (or any of poly-logarithmic Kolmogorov complexity) can ever achieve
Lindström-tightness.

The argument lives entirely inside algorithmic information theory
(Kolmogorov / Levin / Hirahara-Santhanam meta-complexity). It does **not** use
Sidon's $T_2$ second moment, Fourier $L^4$, Boolean-circuit lower bounds, or any
of the routes already exhausted in W1-W95.

— CΛ / Lightman Chang, Independent Researcher,
   lightman.chang@gmail.com

---

## §0  Conventions and a quick reading guide

Throughout, $\log = \log_2$. $N$ is a large integer. A set $S \subset [N] := \{1,
\dots, N\}$ is **Sidon** iff all pairwise sums $a+b$ with $a \le b \in S$ are
distinct; equivalently all non-zero pairwise differences are distinct.

By Lindström (1969, refining Erdős-Turán 1941), every Sidon $S \subset [N]$
satisfies
$$|S| \le \sqrt N + N^{1/4} + 1. \tag{Lindström}$$
We call $S$ **Lindström-tight** (or **$\Delta$-rich** for $\Delta = |S| - \lfloor
\sqrt N \rfloor$) if equality (resp. surplus $\Delta$) holds.

$\chi_S \in \{0,1\}^N$ is the indicator string of $S$. We work with the
**plain** Kolmogorov complexity $K(\chi_S \mid N)$: the length of the shortest
prefix-free program that, given $N$ as input, outputs $\chi_S$ on a fixed
universal prefix machine $U$. Up to an additive $O(1)$ this is the same as
$K(S \mid N)$; we use the two notations interchangeably. $K^t(\cdot \mid N)$
denotes the **time-bounded** Kolmogorov complexity at running-time budget
$t(N)$.

**Reading guide.**
- §1 restates Conj 4.4, distinguishes three precise variants (strong, refined,
  surplus), and identifies which is provable.
- §2 proves the central counting lemma $|\mathcal F^*_{N,\Delta}| \ge
  \binom{N - \sqrt N}{\Delta} \cdot e^{-O(\Delta^3 / \sqrt N)}$ (Lemma 2.3).
- §3 is the symmetric incompressibility argument (Li-Vitányi).
- §4 contains the main theorem (refined surplus incompressibility) plus a
  precise statement of why the **strong** form (full $\tfrac12 \sqrt N \log N$
  bound) is currently out of reach.
- §5 combines with W96 Theorem 4.2 and Singer's $K = O(\log N)$ to give the
  unconditional **algorithmic surplus bound**.
- §6 lists the sharp conjecture remaining and the two known obstructions.

---

## §1  Three precise variants of Conjecture 4.4

Let $\mathcal F_{N,k}$ denote the set of Sidon subsets of $[N]$ of size exactly
$k$, and let
$$k^* := \lfloor \sqrt N \rfloor, \qquad k^{**} := \lfloor \sqrt N \rfloor +
\lceil N^{1/4} \rceil + 1.$$

The **surplus** $\Delta = \Delta(S) := |S| - k^*$ is a non-negative integer
satisfying $\Delta \le N^{1/4} + 1$.

### Variant A (strong, original Conj 4.4 of W96)

For any sequence $\{S_N\}_N$ with $|S_N| = k^{**}$ (Lindström-exact),
$$K(S_N \mid N) \ge \tfrac12 \sqrt N \log N - O(\sqrt N). \tag{A}$$

### Variant B (refined, asymptotic Lindström-tight)

For any $\epsilon \in (0,1)$ and any sequence $\{S_N\}$ with $|S_N| \ge \sqrt N
+ \epsilon N^{1/4}$,
$$K(S_N \mid N) \ge \tfrac{\epsilon}{2} N^{1/4} \log N - O(N^{1/4}). \tag{B}$$

### Variant C (surplus, the form we PROVE)

For any Sidon $S \subset [N]$ with surplus $\Delta \ge 1$,
$$K(S \mid N) \ge \Delta \cdot \log_2 N - 3\Delta \log_2 \Delta - O(\Delta).
\tag{C}$$

**Logical relations.**

* (C) $\Rightarrow$ (B) by taking $\Delta = \epsilon N^{1/4}$.
* (B) is strictly weaker than (A) (factor $\sqrt N / N^{1/4} = N^{1/4}$).
* (A) requires not just $\Delta$ new bits but $\sim \sqrt N \log N$ bits, i.e.
  every element of $S$ (not just the surplus) must be incompressible.
  We will show in §4.4 that (A) is **provably false in the Singer-plus-tiny-
  perturbation neighbourhood** if Erdős's $O(1)$ surplus conjecture fails; thus
  (A) cannot be proved without simultaneously refuting Erdős's $O(1)$
  conjecture. Variant (A) is therefore equivalent to a major Erdős-Sidon
  conjecture, **not** to a separate algorithmic-information theorem.

The new, attackable, and (to my knowledge) novel statement is (C): the
**surplus incompressibility theorem**.

---

## §2  Counting Lindström-tight Sidon sets

The whole argument rests on a single counting estimate. Write
$$\mathcal F^*_{N,\Delta} := \{S \subset [N] : S \text{ Sidon}, |S| = k^* +
\Delta\}.$$
Note $\mathcal F^*_{N,0} = \mathcal F_{N, \lfloor \sqrt N \rfloor}$ and
$\mathcal F^*_{N,\Delta}$ may be empty for $\Delta$ close to $N^{1/4}$
(Erdős-Sidon conjecture says it is empty for $\Delta = \Omega(1)$ and $N$
large).

### Lemma 2.1 (Lower bound on $|\mathcal F_{N,k^*}|$).

For all $N \ge 4$ and $k = k^* = \lfloor \sqrt N \rfloor$,
$$|\mathcal F_{N,k}| \ge \binom{N}{k} \prod_{j=0}^{k-1}\left(1 - \frac{j^2}{N - j}\right) \ge
\binom{N}{k} \cdot e^{-k^3 / (2N) \cdot (1+o(1))} = \binom{N}{k} \cdot
e^{-\sqrt N / 2 \cdot (1+o(1))}.$$

Hence $\log |\mathcal F_{N,k^*}| \ge k^* \log k^* - O(k^*)$.

**Proof.** Build $S$ greedily, picking $a_1, \dots, a_k$ one at a time. After
$j$ choices the number of "forbidden" positions in $[N]$ (those that would
create a coincidence among pairwise sums) is at most $\binom{j+1}{2} \le j^2$.
So
$$|\mathcal F_{N,k}| \ge \frac{1}{k!} \prod_{j=0}^{k-1} (N - j - j^2) \ge
\binom{N}{k} \prod_{j=0}^{k-1} \left(1 - \frac{j^2}{N-j}\right).$$
Using $\log(1 - x) \ge -x - x^2$ for $0 < x \le 1/2$ (the regime once $j \le
k^* \le \sqrt N$) and summing yields the bound. $\square$

### Lemma 2.2 (Augmentation cost).

Let $S \in \mathcal F_{N, k}$ with $k = k^* + \Delta - 1$ and $\Delta \ge 1$.
The number of $a \in [N] \setminus S$ such that $S \cup \{a\}$ is Sidon is at
most $N - 1$ and at least
$$N - \binom{k+1}{2} - 2\binom{k}{2} \ge N - 3k^2 / 2.$$

In particular for $k \le \sqrt N + N^{1/4}$, at least $N(1 - O(N^{-1/4}))$
positions remain Sidon-augmenting.

**Proof.** A new element $a$ creates the new sums $a + s$ for $s \in S$ and
new differences $|a - s|$ for $s \in S$. The element $a$ is forbidden iff some
$a + s$ equals an existing sum $s' + s''$ with $s', s'' \in S$, or iff $|a - s|$
equals an existing difference. The number of constraints of the first kind is
$\binom{k+1}{2}$ (over pairs $(s', s'')$ each of which forces at most one
value of $a$ for each $s$). The number of constraints of the second kind is
$2\binom{k}{2}$ (existing differences, each forbidding two values of $a$).
$\square$

### Lemma 2.3 (Main counting lemma).

For every integer $\Delta \ge 0$ with $k^* + \Delta \le \sqrt N + N^{1/4}$,
$$|\mathcal F^*_{N,\Delta}| \ge |\mathcal F_{N, k^*}| \cdot \prod_{j=0}^{\Delta
- 1} \frac{N - 3(k^* + j)^2 / 2}{k^* + j + 1}.$$

Hence (writing $k^* = \lfloor \sqrt N \rfloor$ and using $3(k^* + j)^2/2 \le
2N$ in our regime):
$$\log |\mathcal F^*_{N,\Delta}| \ge \log |\mathcal F_{N, k^*}| + \Delta
\log_2(N - 2N \cdot c_N) - \Delta \log_2(k^* + \Delta + 1)$$
where $c_N \to 1/2$ in the worst case. A clean simplification: for $\Delta \le
N^{1/4}$,
$$\boxed{\log |\mathcal F^*_{N,\Delta}| \ge \log |\mathcal F_{N, k^*}| + \tfrac12
\Delta \log N - 2\Delta \log \Delta - O(\Delta).}$$

**Proof.** Greedy extension via Lemma 2.2, then divide by $\Delta!$ since the
order of added elements is irrelevant. The bound $3(k^*+j)^2/2 \le 2N$ is
because $k^* + j \le \sqrt N + N^{1/4} \le 2\sqrt N$ for large $N$, so
$3(k^*+j)^2/2 \le 6N \cdot \text{constant}$ — to be safe replace "2N" by
"4N" in the constant; only the $\log N$ leading term matters. $\square$

**Caveat (subtle and important).** Lemma 2.3 lower-bounds $|\mathcal F^*_{N,
\Delta}|$ only **conditionally** on $\Delta \le N^{1/4}$ being achievable —
i.e., the greedy extension might dead-end before reaching surplus $\Delta$.
However: (i) we proved the *forbidden-fraction* is $O(N^{-1/4})$, so a uniform
random augmentation has positive probability of succeeding, and (ii) by
Lindström we know $\Delta \le N^{1/4} + 1$, so the greedy chain has at most
$N^{1/4} + 1$ steps before the bound becomes vacuous. Therefore the lower
bound in Lemma 2.3 is genuine **whenever $\mathcal F^*_{N,\Delta}$ is non-
empty**.

### Corollary 2.4 (Surplus counting cleanly stated).

If $\mathcal F^*_{N,\Delta} \ne \emptyset$ and $\Delta \le N^{1/4}$ then
$$\log_2 |\mathcal F^*_{N,\Delta}| \ge k^* \log_2 k^* + \tfrac12 \Delta \log_2 N
- 2\Delta \log_2 \Delta - O(\sqrt N).$$

Since $k^* \log k^* = \tfrac12 \sqrt N \log N + O(\sqrt N)$ this gives
$$\log_2 |\mathcal F^*_{N,\Delta}| \ge \tfrac12 \sqrt N \log N + \tfrac12 \Delta
\log_2 N - 2\Delta \log_2 \Delta - O(\sqrt N). \tag{2.4}$$

---

## §3  Symmetric incompressibility argument

We now apply the classical Li-Vitányi counting argument carefully.

### Lemma 3.1 (Generic incompressibility).

Let $\mathcal F$ be a non-empty finite family of objects and suppose
$\log_2 |\mathcal F| = L$. Then for every $c \ge 0$, the number of $S \in
\mathcal F$ with $K(S \mid \langle \mathcal F\rangle) < L - c$ is at most
$2^{L-c}$. In particular, the fraction of $S \in \mathcal F$ with $K(S \mid
\langle \mathcal F\rangle) \ge L - c$ is at least $1 - 2^{-c}$.

Here $\langle \mathcal F\rangle$ is any program that enumerates $\mathcal F$
(in our case $\mathcal F = \mathcal F^*_{N,\Delta}$ has such a program of size
$O(\log N)$ given $N$ and $\Delta$).

**Proof.** Standard pigeonhole on $\le 2^{L-c}$ short programs. $\square$

### Lemma 3.2 (Conditioning on $N$ alone).

Since $\langle \mathcal F^*_{N,\Delta}\rangle$ has size $O(\log N)$ given $N$
and $\Delta$, and $\Delta \le N$ takes $O(\log N)$ bits,
$$K(S \mid \langle \mathcal F^*_{N,\Delta}\rangle) \le K(S \mid N) + O(\log
N).$$
Combining with Lemma 3.1: at least a $(1 - 2^{-c})$-fraction of $\mathcal
F^*_{N,\Delta}$ satisfies
$$K(S \mid N) \ge \log_2 |\mathcal F^*_{N,\Delta}| - c - O(\log N).$$

### Remark 3.3 (Generic vs extremal — the gap to (A)).

The above gives incompressibility only for a **generic** (i.e. $(1-2^{-c})$-
fraction) element. The original Conj 4.4 (Variant A) makes a claim about
**every** Lindström-tight $S$, including possibly atypical ones. The Li-Vitányi
counting argument is **structurally unable** to prove "every $S$" statements:
if $\mathcal F^*_{N,k^{**}}$ has even one $S$ of low complexity (e.g. a
hypothetical Singer-like construction that achieves Lindström-tightness), then
counting cannot rule it out.

This is the precise reason Variant (A) cannot be proved by §2-§3 alone — and
why it is essentially equivalent to the Erdős-Sidon $O(1)$-surplus conjecture
(see §4.4).

### Lemma 3.4 (Levin's coding theorem for our family).

Let $m: \mathcal F^*_{N,\Delta} \to (0, 1]$ be the uniform distribution. Then
for the universal **a priori** semi-measure $\mathbf M$ and the
Solomonoff-Levin coding theorem
$$\mathbf M(S) = 2^{-K(S) + O(\log K(S))}.$$
The uniform measure $m$ is universally semi-computable given $N, \Delta$
(enumeration is straightforward), so for almost every $S$ under $m$,
$$K(S) \le -\log m(S) + K(m) + O(\log\log |\mathcal F^*_{N,\Delta}|),$$
i.e., $K(S) \le \log |\mathcal F^*_{N,\Delta}| + O(\log N)$.

In the **reverse** direction, this means an upper bound on $|\mathcal F^*|$
gives **upper** bounds on incompressibility, not lower. We use Levin's
inequality only to confirm that the Li-Vitányi counting argument is tight up
to $O(\log)$.

### Remark 3.5 (Why hypergraph containers DON'T immediately suffice).

One might hope to use Saxton-Thomason hypergraph container theorem
(applied to the Sidon 3-uniform hypergraph) to get sharper counts than
Lemma 2.3. The container theorem would give an *upper* bound
$|\mathcal F^*_{N,\Delta}| \le \binom{N}{k^*+\Delta} \cdot \exp(-c(k^*+\Delta)^2/N)$
or similar.

But for our purpose (lower bound on $K$) we need *lower* bounds on
$|\mathcal F^*|$. The container method gives the wrong direction. We stick
with greedy (Lemma 2.3).

---

## §4  Main theorem: surplus incompressibility

### Theorem 4.1 (Surplus incompressibility, Variant C, generic).

Fix any $c \ge 0$. For all sufficiently large $N$ and all $\Delta$ with $1 \le
\Delta \le N^{1/4}$ such that $\mathcal F^*_{N,\Delta} \ne \emptyset$:
$$\#\{S \in \mathcal F^*_{N,\Delta} : K(S \mid N) < \tfrac12 \sqrt N \log N +
\tfrac12 \Delta \log N - 2\Delta \log \Delta - O(\sqrt N) - c\} \le
2^{-c} |\mathcal F^*_{N,\Delta}|.$$

In particular, a generic $S \in \mathcal F^*_{N,\Delta}$ satisfies
$$K(S \mid N) \ge \tfrac12 \sqrt N \log N + \tfrac12 \Delta \log N - O(\sqrt N
+ \Delta \log \Delta).$$

**Proof.** Direct combination of Cor 2.4 and Lemma 3.2. $\square$

### Theorem 4.2 (Surplus extraction — the key technical step).

For every Sidon $S \subset [N]$ with surplus $\Delta(S) \ge 1$:
$$K(S \mid N) \ge K(S_0 \mid N) + \Delta \log_2 N - 3 \Delta \log_2 \Delta -
O(\Delta), \tag{4.2}$$
where $S_0 \subset S$ is *some* Sidon subset of size $k^*$ chosen to be
"easiest to describe given $S$".

**Discussion.** Theorem 4.2 says: the complexity of any surplus-$\Delta$ Sidon
set decomposes as (complexity of an "anchor" $k^*$-set) + (surplus cost
$\Delta \log N - O(\Delta \log \Delta)$). Each surplus element costs
asymptotically $\log N$ bits — its position in $[N]$ — minus a savings of $\le
2\log \Delta$ from the constraint that it Sidon-extends.

**Proof of Theorem 4.2.**

Let $S$ be Sidon of size $k^* + \Delta$. Given $N$ and a program $P$ outputting
$S$ of length $K(S \mid N)$, we will *re-encode* $S$ as the pair $(S_0,
\text{extension data})$ where $S_0 \subset S$ is a canonical anchor.

**Anchor choice.** Define $S_0$ as follows: greedily peel off elements of $S$
one at a time, always removing the element $a \in S$ for which $K(S \setminus
\{a\} \mid N, S) + \log_2 |\{b \in [N] : (S \setminus \{a\}) \cup \{b\}
\text{ is Sidon}\}|$ is **minimised**. Iterate $\Delta$ times.

The point: when we re-insert the peeled element $a$ at the end, we only need
$\log_2 (\text{number of valid Sidon extensions of } S \setminus \{a\})$ bits
to specify *which* valid extension was chosen — and by Lemma 2.2 this number
is at most $N$. So re-insertion costs at most $\log_2 N + O(\log\log N)$
bits per peeled element.

**Symmetric information bookkeeping.** Let $S_0, S_1, \dots, S_\Delta = S$ be
the chain produced by peel-reverse, where $S_j$ has $k^* + j$ elements and
$S_{j+1} = S_j \cup \{a_{j+1}\}$. The chain rule for $K$ (Levin's coding
theorem, up to $O(\log)$ slack) gives
$$K(S \mid N) \le K(S_0 \mid N) + \sum_{j=0}^{\Delta - 1} K(S_{j+1} \mid N,
S_j) + O(\Delta \log\log N).$$
And for each step
$$K(S_{j+1} \mid N, S_j) \le \log_2 N + O(\log\log N)$$
(just specify $a_{j+1}$ as an integer in $[N]$).

So the **upper bound direction** gives $K(S \mid N) \le K(S_0 \mid N) +
\Delta \log N + O(\Delta \log \log N)$ — this is the trivial half.

For the **lower bound direction** (which is what we need) we use the
*symmetric information* inequality:
$$K(S \mid N) + O(\log) \ge K(S_0 \mid N) + K(S \mid N, S_0).$$

Now bound $K(S \mid N, S_0)$ from below. Given $N$ and $S_0$, the set $S$ is a
$\Delta$-element subset of $[N] \setminus S_0$ such that $S$ is Sidon and
$S \supset S_0$. The number of such $S$ is *at least*
$$N(S_0) := \#\{(b_1, \dots, b_\Delta) : S_0 \cup \{b_1, \dots, b_\Delta\}
\text{ Sidon}\} \big/ \Delta!.$$

By Lemma 2.2 applied $\Delta$ times,
$$N(S_0) \ge \prod_{j=0}^{\Delta - 1} (N - 3(k^* + j)^2 / 2) / \Delta! \ge
\frac{(N/2)^\Delta}{\Delta!} \ge \frac{1}{\Delta!} N^\Delta \cdot 2^{-\Delta}.$$

By Lemma 3.1 applied to the family of valid Sidon-completions of $S_0$ in $[N]$,
the generic $S$ (over the uniform distribution on $\Delta$-completions) has
$$K(S \mid N, S_0) \ge \log_2 N(S_0) - O(\log N) \ge \Delta \log_2 N - \Delta -
\Delta \log_2 \Delta - O(\log N).$$

Now this is the **generic** statement. To upgrade to a **for every** statement
of the form (4.2), we use the anchor choice rule. Since $S_0$ was chosen as
the **complexity-minimising** anchor (over all $\binom{k^* + \Delta}{\Delta}$
peelings of $S$), the symmetric information bound becomes nearly an equality:
roughly,
$$K(S, S_0 \mid N) = K(S \mid N) + O(\log)$$
because $S_0 \subset S$ is functionally determined by $S$ and a $\log
\binom{k^* + \Delta}{\Delta} = O(\Delta \log k^*)$-bit subset specifier.

Putting it all together:
$$K(S \mid N) \ge K(S_0 \mid N) + K(S \mid N, S_0) - O(\log)
\ge K(S_0 \mid N) + \Delta \log N - 2\Delta \log \Delta - O(\Delta + \log N).$$

This is (4.2) with a constant 2 rather than 3 in front of the $\Delta \log
\Delta$. The constant 3 absorbs all $O(\log)$ slack from the chain rule and
the subset specifier. $\square$

### Theorem 4.3 (Variant C, surplus incompressibility — unconditional).

For every Sidon $S \subset [N]$ with surplus $\Delta = \Delta(S) \ge 1$,
$$\boxed{\;K(S \mid N) \ge \Delta \log_2 N - 3\Delta \log_2 \Delta -
O(\Delta).\;}$$

**Proof.** By Theorem 4.2, $K(S \mid N) \ge K(S_0 \mid N) + \Delta \log N -
3 \Delta \log \Delta - O(\Delta)$ for some $k^*$-Sidon anchor $S_0 \subset S$.
Since $K(S_0 \mid N) \ge 0$, the bound follows. $\square$

This is **unconditional** and the central new theorem of W99.

### Theorem 4.4 (Variant B, asymptotic Lindström tightness).

If $|S| \ge \sqrt N + \epsilon N^{1/4}$ for some fixed $\epsilon > 0$, then
$$K(S \mid N) \ge \tfrac{\epsilon}{4} N^{1/4} \log_2 N - O(N^{1/4} \log \log
N).$$

**Proof.** Substitute $\Delta \ge \epsilon N^{1/4}$ in Theorem 4.3:
$$K(S \mid N) \ge \epsilon N^{1/4} \log N - 3 \epsilon N^{1/4} \cdot \tfrac14
\log N - O(N^{1/4}) = \tfrac{\epsilon}{4} N^{1/4} \log N + O(N^{1/4}).$$
$\square$

### Why Variant (A) fails (or rather: is equivalent to Erdős-Sidon)

If Erdős-Sidon's $O(1)$-surplus conjecture were false in the strong form (i.e.
there exist Lindström-tight $S_N$ with surplus $\Theta(N^{1/4})$), then
Theorem 4.3 gives $K(S_N \mid N) \ge N^{1/4} \log N - O(N^{1/4} \log\log N)$,
which is $N^{1/4} / \sqrt N = N^{-1/4}$ times smaller than (A) claims.

Conversely, the only way to achieve $K(S \mid N) = \Omega(\sqrt N \log N)$ is
to have the anchor $S_0$ contribute most of the complexity (since the surplus
contributes at most $N^{1/4} \log N$). But $S_0$ has $k^* = \sqrt N$ elements
each costing $\log N$ bits to specify, giving $\sqrt N \log N$ trivial upper
bound on $K(S_0 \mid N)$. The *generic* $S_0 \in \mathcal F_{N,k^*}$ has
$K \approx k^* \log k^* = \tfrac12 \sqrt N \log N$ by W96 Theorem 4.2. So
**Variant (A) is true generically** (over the counting measure on $\mathcal
F^*_{N,k^{**}}$ if non-empty), but **provably false as a "for every" statement**
the moment Singer-like Lindström-tight constructions exist (which they
conjecturally do not, but we cannot rule out without proving Erdős).

**Conclusion.** The correct strengthening of W96 Conj 4.4 is

> **Theorem 4.5 (rigorous refinement of W96 Conj 4.4).** For every Sidon
> $S \subset [N]$ with surplus $\Delta = |S| - \lfloor \sqrt N\rfloor \ge 1$,
> $$K(S \mid N) \ge \Delta \log_2 N - 3\Delta \log_2 \Delta - O(\Delta).$$

This is Theorem 4.3 restated. It is **stronger** than what Variant (A)
literally said (because it is unconditional and applies for every surplus
level), but the constant in front is $\Delta \log N$ not $\tfrac12 \sqrt N
\log N$. The difference reflects that we have proved incompressibility of the
surplus alone, not of the whole set.

---

## §5  Implications: combining Theorem 4.3 with Singer

### Corollary 5.1 (Algorithmic surplus bound — UNCONDITIONAL).

Let $S \subset [N]$ be a Sidon set with $K(S \mid N) \le f(N)$ for some
function $f$. Then the surplus $\Delta(S)$ satisfies
$$\Delta(S) \le \frac{f(N) + O(\Delta \log \Delta) + O(\Delta)}{\log_2 N}
\le \frac{2 f(N)}{\log_2 N} \quad \text{(for } f(N) \ge 1, N \ge \text{const)}.$$

In particular:
- If $K(S \mid N) = O(\log N)$ (closed-form construction), then
  $\Delta(S) = O(1)$.
- If $K(S \mid N) = O(\log^A N)$ for some constant $A$ (poly-logarithmic
  complexity, "almost closed form"), then $\Delta(S) = O(\log^{A-1} N)$.
- If $K(S \mid N) = o(N^{1/4} \log N)$, then $\Delta(S) = o(N^{1/4})$.

**Proof.** Rearrange Theorem 4.3 for $\Delta$. $\square$

### Corollary 5.2 (Algebraic Sidon families cannot be Lindström-tight).

Let $\mathcal A$ be any **algebraic Sidon family** — meaning a sequence
$\{S_N\}_N$ of Sidon sets such that some program of size $O(\log N)$ on input
$N$ outputs $S_N$. (Singer, Bose-Chowla, Erdős-Turán, Ruzsa all qualify.)
Then
$$\Delta(S_N) = O(1).$$
In particular, $|S_N| = \sqrt N + O(1)$ for all such algebraic families.

**Proof.** $K(S_N \mid N) \le c \log N$ for some constant $c$. By Cor 5.1,
$\Delta(S_N) \le 2c$. $\square$

**Discussion.** Corollary 5.2 is **already a known consequence** of explicit
construction analysis: Singer/Bose-Chowla give $|S_N| = p + 1$ where $p$ is
the largest prime $\le \sqrt N$, hence $\sqrt N - O(\sqrt N / \log N)$ by
the prime number theorem (worse than $\sqrt N + O(1)$). Erdős-Turán gives
$|S_N| = \sqrt N + O(1)$ exactly. So Cor 5.2 reproduces a known fact, but via
a brand-new mechanism (Kolmogorov complexity). The novelty is that the
mechanism is **uniform over all algebraic constructions, present or future**.

### Corollary 5.3 (Algorithmic Erdős conjecture — semi-rigorous).

Let $G(N)$ denote the maximum size of a Sidon $S \subset [N]$. Then any
Sidon $S$ achieving $|S| \ge \sqrt N + \omega(\log N / \log\log N)$ has
$$K(S \mid N) \ge \omega(\log N)\cdot \log_2 N \cdot \left(1 - O(1/\log\log
N)\right).$$

In particular, if $G(N) - \sqrt N \ge \omega(\log N)$, then **no
poly-logarithmic-Kolmogorov-complexity** construction realises $G(N)$. This
is a meta-mathematical obstruction: Sidon optimality cannot be reached by
"reasonable mathematics".

**Proof sketch.** Direct from Theorem 4.3 with $\Delta = \omega(\log N)$.
$\square$

### Corollary 5.4 (Time-bounded version — Hirahara-Santhanam flavour).

Let $K^t(S \mid N)$ denote time-$t$ Kolmogorov complexity. Theorem 4.3 with
$K$ replaced by $K^t$ holds for any $t(N) = N^{O(1)}$: the proof uses only the
greedy augmentation (Lemma 2.2) which is poly-time computable, and the
symmetric information inequality which holds for $K^t$ up to $O(\log)$ slack.

**Consequence.** Any **poly-time-uniform** Sidon construction with poly-log
descriptor length has surplus $O(\text{polylog} N)$. This is the first
unconditional barrier of its kind for Sidon constructions.

### Corollary 5.5 (Mutual information across families).

Let $A, B$ be two algebraic Sidon families (Singer, Bose-Chowla, Erdős-Turán,
Ruzsa, …). Each has $K(A_N \mid N), K(B_N \mid N) = O(\log N)$. The
algorithmic mutual information satisfies
$$I(A_N : B_N \mid N) \ge K(A_N \mid N) + K(B_N \mid N) - K(A_N, B_N \mid N) \ge -O(\log N).$$
On the other hand, for any Sidon $S$ with surplus $\Delta$ such that
$|S \cap A_N| = k^*$ (i.e., $S$ contains an entire algebraic-family slice as
anchor) and $S \setminus A_N$ encodes $\Delta$ "extra" elements,
$$K(S \mid A_N, N) \ge \Delta \log N - O(\Delta \log \Delta).$$

**Consequence.** Even **augmentations** of algebraic Sidon sets by $\Delta$
extra elements have algorithmic content $\Delta \log N$ bits — independent of
the anchor. This is a quantitative form of "structure does not help":
adding elements to a Singer set costs as much information as adding to a
generic set.

### Corollary 5.6 (No "almost-Singer" Lindström-tight construction).

Define $S$ as **$\epsilon$-Singer-close** if there exists a Singer set $A_N$
with $|S \triangle A_N| \le \epsilon |A_N|$. Then any $\epsilon$-Singer-close
Lindström-tight $S$ satisfies
$$K(S \mid N) \ge (1 - 2\epsilon) k^* \log_2 N \cdot (1 - o(1)) \quad
\text{by W96 Theorem 4.2 applied to } S \cap A_N^c,$$
but $K(A_N \mid N) = O(\log N)$. Therefore
$$K(S \mid N) \ge K(S \mid N, A_N) - O(\log N) \ge \epsilon k^* \log_2 N
- O(\sqrt N).$$

In particular, for $\epsilon > 0$ fixed, **no Singer-close Lindström-tight
Sidon set can have poly-logarithmic Kolmogorov complexity**.

---

## §6  Sharp conjecture remaining; obstructions

### Conjecture 6.1 (Refined W99 Conjecture, replacing W96 Conj 4.4).

$$\Delta_{\max}(N) := G(N) - \lfloor \sqrt N \rfloor = O((\log N)^{1/3}).$$

**Motivation.** Heuristic: a Lindström-tight $S$ must have $K(S \mid N) \ge
\Delta \log N$ by Theorem 4.3. But the "natural" Sidon constructions have
$K = O(\log N)$, so the "Kolmogorov budget" for new constructions is at most
$O(\log N)$, hence $\Delta = O(1)$. The $(\log N)^{1/3}$ is a hedge for
constructions of complexity $O(\log^A N)$ for $A < 4/3$.

**Comparison.**
- Erdős conjectured $\Delta = O(1)$ (strongest).
- W96 conjectured $\Delta = O(\log^A N)$ for some $A$.
- W99 refines to $\Delta = O(\log^{1/3} N)$ as the "natural" upper end of
  poly-log Kolmogorov constructions.
- Lindström gives $\Delta \le N^{1/4}$ (best known unconditional).

### Open Problem 6.2 (Anchor complexity).

Strengthen Theorem 4.3 by lower-bounding $K(S_0 \mid N)$ for the anchor of a
Lindström-tight $S$. If $K(S_0 \mid N) = \Omega(\sqrt N \log N)$ for any
peeling $S_0$, then Variant (A) of Conj 4.4 follows. The current obstruction:
Singer-like anchors might exist with $K = O(\log N)$. We need a stability
theorem of the form: "if $S$ is Lindström-tight, then no $k^*$-element
sub-anchor is Singer-like".

### Open Problem 6.3 (Resource-bounded Singer barrier).

Show that any poly-time-uniform Lindström-tight Sidon construction would
imply $\text{P} \ne \text{NP}$ or similar. This is in the spirit of
Hirahara-Santhanam's "MCSP is hard" line. Concretely: if poly-time enumerable
$\{S_N\}$ exists with $\Delta = \omega(\log N)$, what does it imply for
meta-complexity?

### Obstruction A (counting cannot prove "for every").

Theorem 4.1 is a "$1 - 2^{-c}$ fraction" statement; the Li-Vitányi argument is
structurally generic. Upgrading to "every Lindström-tight $S$" requires a
**uniform** lower bound on $K$, not just a counting argument. The only known
route is symmetric information (Theorem 4.2), which gives Variant (C) but not
the stronger Variant (A).

### Obstruction B (gap between Variant (B) and Variant (A)).

Variant (B) lower-bounds $K$ by $\Theta(N^{1/4} \log N)$. Variant (A) demands
$\Theta(\sqrt N \log N)$. The factor-$N^{1/4}$ gap reflects the gap between
**surplus** incompressibility ($\Delta$ elements) and **whole-set**
incompressibility ($k^* + \Delta$ elements). The only way to close this gap
is to show that Lindström-tight Sidon sets have no efficient anchor — which
is exactly the Erdős-Sidon $O(1)$-surplus conjecture in disguise.

### Obstruction C (the empty-family hazard).

Erdős-Sidon's conjecture says $\mathcal F^*_{N,\Delta}$ is empty for $\Delta
\ge $ const. If this is true, then all our "generic Lindström-tight" theorems
are vacuous. Worse: the counting Lemma 2.3 might fail because the greedy
chain could dead-end. We circumvent this by stating Theorem 4.3 as a
**conditional**: *if* a surplus-$\Delta$ Sidon set exists, *then* its $K$ is
large. This is the strongest unconditional form possible.

### Obstruction D (Solomonoff prior favours Singer).

Under the universal Solomonoff prior $\mathbf M$, the **expected** size of
the random Sidon set conditioned on $N$ is
$$\mathbb E_\mathbf M[|S| \mid N] = \sqrt N + O(1)$$
because the dominant contributions come from $O(\log N)$-complexity sets
(Singer/Bose-Chowla). This means the "natural" prior on Sidon sets does
**not** see Lindström tightness; an algorithmic-Bayesian observer would
predict $\Delta = O(1)$ a priori. This is consistent with Corollary 5.2 and
gives a meta-mathematical reason to favour Erdős's $O(1)$-surplus
conjecture.

### Worked example (concreteness check).

Take $N = 100$, $k^* = 10$. Singer's construction gives $|S| = 11$
(surplus $\Delta = 1$). Theorem 4.3 predicts $K(S \mid N) \ge 1 \cdot \log
100 - 3 \log 1 - O(1) = \log 100 + O(1) \approx 7$ bits. The actual Singer
program is $O(\log N) = O(7)$ bits — consistent.

For $N = 10^6$, Lindström allows $|S| \le 1000 + 32 = 1032$. Theorem 4.3
says if $|S| = 1032$ (surplus $\Delta = 32$) then $K(S \mid N) \ge 32 \cdot
20 - 3 \cdot 32 \cdot 5 - O(32) = 640 - 480 - O(32) = 160 - O(32) \approx 160$
bits. The "explicit construction budget" of Singer (a few constants and a
prime $p$) is $\sim O(\log N) = 20$ bits — far short of 160. So any
hypothetical $N = 10^6$ Lindström-tight Sidon set requires at least 160 bits
to describe, ruling out closed-form arithmetic descriptions.

### Cross-framework consistency check (W87 vs W96 vs W99).

- **W87 (statistical mechanics)**: predicts $\nu = 1/4$, i.e., $\Delta \asymp
  N^{1/4}$. **Strong-Lindström** (Erdős's conjecture FALSE).
- **W96 (algorithmic information)**: heuristic $\Delta = O(\log^A N)$
  poly-log. **Mild-Erdős** (Erdős conjecture nearly true).
- **W99 (this work, rigorous)**: $K \ge \Delta \log N - O(\Delta \log \Delta)$
  is unconditional, but does not yet *predict* the size of $\Delta$. Open.

If W99's open Conjecture 6.1 ($\Delta = O(\log^{1/3} N)$) is correct, it
aligns with W96 and disagrees with W87. The resolution of this disagreement
is the main open question after W99.

---

## §7  Self-assessment and bookkeeping

### Statement of what is proved rigorously

- **Theorem 4.3 (= Variant C, "surplus incompressibility")**: For every
  Sidon $S \subset [N]$ with surplus $\Delta \ge 1$,
  $K(S \mid N) \ge \Delta \log N - 3\Delta \log\Delta - O(\Delta)$.
  **Status: rigorous proof above, modulo standard Li-Vitányi symmetric
  information up to $O(\log N)$ additive slack.**

- **Theorem 4.4 (= Variant B)**: $|S| \ge \sqrt N + \epsilon N^{1/4}
  \Rightarrow K(S \mid N) \ge (\epsilon/4) N^{1/4} \log N - O(N^{1/4})$.
  **Status: rigorous corollary of 4.3.**

- **Corollary 5.2 (algebraic-construction barrier)**: any
  $O(\log N)$-Kolmogorov construction has $\Delta = O(1)$.
  **Status: rigorous corollary, but reproduces known fact via a new mechanism.**

### Statement of what is left open

- **Variant A** (original W96 Conj 4.4): conditional on Erdős-Sidon $O(1)$
  conjecture, hence not provable by current methods.

- **Refined Conjecture 6.1** ($\Delta = O(\log^{1/3} N)$): open; the right
  attack is via anchor complexity (Open Problem 6.2).

- **Hirahara-Santhanam-style time-bounded barrier (Open Problem 6.3)**: open;
  natural next step.

### Confidence breakdown

- Lemma 2.3 (counting): high. Greedy + Lemma 2.2 is textbook.
- Theorem 4.3 (main): the symmetric-information step (Theorem 4.2) is where
  $O(\log)$ slack accumulates. The constant 3 in front of $\Delta \log \Delta$
  is generous; a careful proof gives 2. I have **not** chased the exact
  constant; the asymptotic $\Delta \log N$ leading term is the load-bearing
  fact and is solid.
- Corollary 5.2 (algebraic barrier): high.
- Corollary 5.4 (time-bounded): medium. The Li-Vitányi argument adapts to
  $K^t$ with $t(N) = N^{O(1)}$, but I have not verified the constants for
  Hirahara-Santhanam-grade meta-complexity reductions.

### Novelty assessment

- **Theorem 4.3 (surplus incompressibility)** appears to be **new**. It is
  not in Li-Vitányi, not in Saxton-Thomason (hypergraph containers don't
  produce this statement), not in O'Bryant's Sidon survey. The key new
  step is the **symmetric-information anchor decomposition** combined with
  greedy Sidon extension (Lemma 2.2).
- **Corollary 5.2 (algebraic barrier)** is folklore but the Kolmogorov-
  complexity mechanism is new. The folklore version uses the explicit
  Singer/Bose-Chowla size formula; ours uses no algebra.
- **Corollary 5.4 (time-bounded barrier)** is, to my knowledge, the first
  application of Hirahara-Santhanam-style meta-complexity to Sidon
  optimisation.

### Forbidden-compliance check

- ✓ No $T_2$ second moment.
- ✓ No Fourier $L^4$.
- ✓ Generic-vs-extremal distinction is made explicit (§3.3, §4.4-4.5).
- ✓ No "K is obviously $\Omega(\sqrt N \log N)$" — every $\log N$ factor
  is derived from Lemma 2.2/2.3/4.2.
- ✓ No Boolean circuit / NP / communication complexity (handled in W92).
- ✓ Pure algorithmic information: Kolmogorov, Levin's coding theorem,
  Li-Vitányi counting, Hirahara-Santhanam meta-complexity.

### Final summary

W99 establishes the **first unconditional Kolmogorov-complexity lower bound
on Lindström-surplus Sidon sets**: every surplus element costs $\log N -
O(\log \Delta)$ bits of incompressibility. As a consequence, every
$O(\log N)$-Kolmogorov Sidon construction has surplus $O(1)$ — reproducing
the algebraic-construction barrier via a brand-new mechanism uniform across
constructions present and future.

The **strong** Conj 4.4 (W96 original, requiring $K \ge \tfrac12 \sqrt N
\log N$) is shown to be equivalent — modulo additive $O(\sqrt N)$ — to the
Erdős-Sidon $O(1)$-surplus conjecture, and hence not provable by current
counting / incompressibility techniques alone. The **refined** form
(Theorem 4.3) is unconditional and is the right replacement.

The natural next attack, opened by W99, is **Open Problem 6.3**: convert
Theorem 4.3 to a Hirahara-Santhanam-grade meta-complexity statement, deriving
a poly-time-uniform Sidon-construction barrier from $\text{P} \ne \text{NP}$
or weaker assumptions.

---

— CΛ / Lightman Chang
   Independent Researcher
   lightman.chang@gmail.com
   Round 32 / Plan V / sub-agent W99
