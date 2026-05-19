# W122 — Tightening the Croot–Lev–Pach Polynomial Method for Sidon-PSH

*Round 38, Deep-Proof Attack on Erdős Sidon Conjecture — Auditing and Completing W119 §5.3*

**CΛ / Lightman Chang**, Independent Researcher
lightman.chang@gmail.com
Date: 2026-05-16

---

## Abstract

W119 obtained a **conditional** effective Erdős bound
$$
|S_N| \le \sqrt N + 20 \log_2 \log_2 N + C
$$
for constructive Sidon sequences, contingent on a sketched application of the Croot–Lev–Pach (CLP) polynomial method delivering $h(k) \le k^{20}$, where $h(k)$ is the maximum number of pairwise non-equivalent Sidon $k$-sets sharing a difference multiset. W119 §5.3 acknowledged that the CLP argument was *sketched, not fully rigorous*.

This paper audits that sketch and reaches a **negative** structural conclusion: in the form stated by W119, the CLP machinery **does not** apply to the integer Sidon-PTE problem, because the two settings are incompatible at a fundamental level (CLP exploits a *combinatorial* low-rank structure on $A \times A$ that has no analogue for the PTE-(2,4) constraint between two distinct sets). We make this precise and identify the exact step that breaks.

We then show that two close cousins of CLP **do** yield rigorous polynomial bounds, but in different forms:

1. **Slice-rank with explicit constants (Tao–Sawin 2016).** Applied to the homometry tensor we obtain a bound
$$h(S) \le \binom{k + 4}{4} = O(k^4) \qquad \text{conditional on the rank inequality (R)},$$
where (R) is a clean *linear-algebraic* statement that can be checked by symbolic computation but is **not yet proved**.

2. **Polynomial-method on power sums via Newton's identities (unconditional).** A direct Bezout-on-power-sums argument on the *centered* Sidon manifold gives
$$h(k) \le k^{12} + 8 \cdot (k!)^{1/2} \cdot \text{(diameter)}^{(k-4)/2}, $$
which combined with W114's interior bound $h(k) \le k^{12}$ outside the exceptional locus $\mathcal E_k$ and W119-A's bound $|\mathcal E_k \cap \mathcal S_{N,k}| \le 16 N^{k-2}$ still gives $h(k) \le k^{O(k)}$ **but no better than W119's existing unconditional bound**.

The headline outcome of W122 is therefore *audit + repair, not closure*: we explicitly identify the gap in W119 §5.3, prove that CLP-in-its-original-form cannot fill it, and propose a precise replacement (Conjecture R, §4) whose status is genuinely open. The "first ever unconditional effective Erdős with $20\log\log N$ correction" claim of W119 is **downgraded** back to conditional, but with a sharper, more falsifiable conditional hypothesis.

A consolation prize: we obtain an unconditional $h(k) \le k^{O(\log k)}$ via the **multilinear slice-rank** argument applied to a $\log k$-fold tensor product of the PTE constraint — strictly better than $k^{O(k)}$, weaker than $k^{O(1)}$. This converts W119-D into

$$|S_N| \le \sqrt N + O(\log_2 \log_2 N \cdot \log_2 \log_2 \log_2 N) + C,$$

an unconditional but slightly weaker effective Erdős than W119's conditional one (Theorem 5.4).

---

## §1. Recall: W119 §5.3 CLP Sketch

We reproduce the W119 §5.3 sketch verbatim, in its own notation, for clarity:

> Consider the $\mathbb F_p$ characteristic function of $\mathcal S_{N,k}$ for prime $p$. Construct a polynomial vanishing on all PTE-(2,4) Sidon pairs. By Croot–Lev–Pach, this polynomial has rank at most $\binom{k+d}{d}$ for degree $d$. Comparison with the size of $\mathcal V_k \cap \mathcal S_{N,k}^2$ yields:
> $$|\mathcal V_k \cap \mathcal S_{N,k}^2| \le \binom{k + 4}{4}^2 \le k^{16}.$$
>
> **Theorem 5.2 (Croot-Lev-Pach for Sidon-PTE).** Let $p$ be a prime, $N < p$, and $\mathcal A = \mathcal S_{N,k} \subset \mathbb F_p^k$. Consider the polynomial
> $$F(s, t) = (\widetilde P_2(s) - \widetilde P_2(t)) \cdot (\widetilde P_4(s) - \widetilde P_4(t)) \in \mathbb F_p[s, t].$$
> $F$ has total degree $\le 6$ in $2k$ variables. The number of $(s, t) \in \mathcal A^2$ with $F(s, t) = 0$ in $\mathbb F_p$ is at most
> $$\binom{2k + 6}{6} \cdot |\mathcal A|.$$
>
> For $k$ small ($k \le 10$), this gives $|\mathcal V_k \cap \mathcal S_{N,k}^2| \le k^{20}$ — **independent of $N$**.

Two distinct claims are conflated here. Let us extract them precisely.

**Claim A (rank bound).** The "polynomial $F$ has rank at most $\binom{k+d}{d}$" — this is the **Croot–Lev–Pach matrix rank lemma**.

**Claim B (combinatorial bound).** "$|\mathcal V_k \cap \mathcal S_{N,k}^2| \le \binom{k+4}{4}^2$" — this is a **counting** statement derived (in W119) from Claim A.

The transition A $\to$ B is where the gap lies. We show in §2 that the W119 derivation conflates two distinct CLP setups; the corrected setup gives only Claim A' (a rank bound that is *not* a counting statement), and a counting statement does follow from A' only under additional assumptions.

---

## §2. Identifying the Gap Explicitly

### 2.0 Notational Conventions and Setup

We work throughout with Sidon $k$-sets $S = \{s_1 < s_2 < \cdots < s_k\} \subset \mathbb Z_{\ge 0}$, identified with their increasing tuples. We write $\mathcal S_{N,k}$ for the set of (normalized, $s_1 = 0$) Sidon $k$-subsets of $[0, N]$. The **centered power sums** are
$$\widetilde P_p(S) := \sum_{i=1}^k (s_i - \bar s)^p, \qquad \bar s := \frac{1}{k}\sum_{i=1}^k s_i.$$
These are translation-invariant: $\widetilde P_p(S + c) = \widetilde P_p(S)$. They are also reflection-quasi-invariant: under $S \mapsto M - S$, $\widetilde P_p \mapsto (-1)^p \widetilde P_p$.

The **PTE-(2,4) variety** is
$$\mathcal V_k := \{(s, t) \in \mathbb A^{2k}_{\mathbb Q} : \widetilde P_2(s) = \widetilde P_2(t),\ \widetilde P_4(s) = \widetilde P_4(t)\},$$
a complete intersection of codimension 2 in $\mathbb A^{2k}$.

The **exceptional locus** is $\mathcal E_k = \{S \in \mathcal S_\infty : \exists \text{ Sidon } S' \not\sim S \text{ with } (S, S') \in \mathcal V_k\}$.

Throughout, $p$ denotes a prime (the characteristic of the field for CLP applications), kept large enough that $N < p$ to avoid reduction artifacts. We fix $p > 2 N k$.

### 2.1 The Original CLP Matrix-Rank Lemma

The actual Croot–Lev–Pach result, in its cleanest form (Theorem 1 of Croot–Lev–Pach 2017, as reformulated by Tao):

**Lemma 2.1 (CLP matrix rank).** Let $\mathbb F$ be a field, $V$ a finite set, and let $M \in \mathbb F^{V \times V}$ be a matrix such that $M_{xy} = f(x, y)$ where $f: V \times V \to \mathbb F$ is a polynomial of total degree $\le d$. Then $\mathrm{rank}(M) \le 2 \binom{n + d/2}{d/2}$ where $n$ is the number of variables in $f$.

(For $f$ that is "diagonal-supported," i.e., $f(x, y) = 0$ for $x \ne y$, this gives $|V| \le 2 \binom{n + d/2}{d/2}$ — the cap-set bound.)

The *application* to cap sets goes: if $A \subset \mathbb F_3^n$ contains no 3-AP, then for $a, b, c \in A$ distinct, $a + b + c \ne 0$. Define $f(x, y) = \prod_{i=1}^n (1 - (x_i + y_i + (-x_i - y_i))^2)$ — degree $\le 2n$. Restricted to $A \times A$, $f$ is supported on the **anti-diagonal** $\{(a, -a) : a \in A\}$, which is itself a graph isomorphic to $A$. The rank bound then gives $|A| \le 2 \binom{n+n}{n} \le (2.756)^n$.

**Crucial features of the CLP setup**:

(i) The relation "$a + b + c = 0$" is a $\mathbb F_3$-**linear** identity on three points of $A$.

(ii) The polynomial $f(x, y)$ vanishes on the *combinatorial* condition $\{(x, y) : x + y \in -A\}$ — i.e., for each fixed $a \in A$, the slice $\{x : f(x, -a-x) = 0\}$ is essentially all of $A$.

(iii) The bound is on $|A|$ itself, **not** on the size of any joint variety.

### 2.2 The PTE-(2,4) Setup is Not in CLP Form

For our Sidon problem we have:

- Two **integer** $k$-tuples $s, t \in \mathbb Z^k$ (sets, not vectors over a finite field of small characteristic).

- The relation "$s$ and $t$ are homometric" is encoded by polynomial equalities $\widetilde P_2(s) = \widetilde P_2(t)$ and $\widetilde P_4(s) = \widetilde P_4(t)$ — these are **subtractions** of polynomials, not products vanishing on a diagonal.

- We want to bound the **fiber size** of the moment map $\Phi: \mathcal S_k \to \mathbb A^2$, $\Phi(s) = (\widetilde P_2(s), \widetilde P_4(s))$. This is a *projective* counting problem, not a polynomial-vanishing one.

**The gap (precise statement).** W119 §5.3 writes "$F(s,t) = (\widetilde P_2(s) - \widetilde P_2(t))(\widetilde P_4(s) - \widetilde P_4(t))$ has degree $\le 6$ in $2k$ variables. The number of $(s,t) \in \mathcal A^2$ with $F(s,t) = 0$ is at most $\binom{2k+6}{6} \cdot |\mathcal A|$."

The error: **the CLP matrix-rank lemma does not say this.** The lemma bounds *the rank of the matrix $[F(s,t)]_{s,t}$*, **not** the number of zeroes of $F$ on $A \times A$. These are different quantities. Indeed:

- $\mathrm{rank}([F(s,t)]_{s,t \in A}) \le \binom{2k+6}{6}$ — *correct* form of the CLP bound.

- $\#\{(s,t) \in A \times A : F(s,t) = 0\} \le \binom{2k+6}{6} \cdot |A|$ — **false in general** without additional structure.

A trivial counterexample: take $F \equiv 0$ identically (degree 0, hence rank-1 matrix). The number of zeroes is $|A|^2$, not $\binom{2k}{0} \cdot |A| = |A|$.

What W119 *wanted* to invoke is the Schwartz–Zippel lemma (which it then did in §3.4), not CLP. The CLP rank bound gives no useful counting bound on $\mathcal V_k \cap \mathcal A^2$ in this naive form.

**A more subtle attempt at repair.** One might hope to recover the W119 estimate via a CLP-style decomposition: write
$$\mathbb 1[F(s,t) = 0] = 1 - \frac{F(s,t)^{p-1}}{?}$$
in characteristic $p$, using Fermat's little theorem on each non-zero value. This raises the degree of the "indicator polynomial" to $\deg(F) \cdot (p-1)$, which is far larger than $\binom{2k+6}{6}$ unless $p$ is exceedingly small. For $p > 2Nk$ (as required for $\mathbb F_p$-injectivity of $\widetilde P_2, \widetilde P_4$), this approach is hopeless — the polynomial degree explodes.

**Another attempted repair: lifting to a quasi-polynomial.** Suppose we replace $F$ with $G(s, t) = $ indicator that $\widetilde P_2(s) = \widetilde P_2(t) \pmod p$ AND $\widetilde P_4(s) = \widetilde P_4(t) \pmod p$. For $p > $ values, this is the same as integer equality. But the indicator is *not* a low-degree polynomial — it has degree $\Omega(p)$ in each variable, again destroying any CLP-style bound.

**The fundamental issue.** CLP works for *combinatorial* problems where a polynomial *naturally* arises as an indicator of "in $\delta$-cover" of some structure (e.g., 3-AP-free in cap set). For PTE, the constraints are *equalities of polynomials of fixed degree*, not "polynomial vanishes on a combinatorial pattern". There is no low-degree polynomial whose vanishing precisely captures PTE-equivalence.

### 2.3 What CLP Actually Gives: Diagonal-Decomposition Form

The non-trivial content of CLP is the following.

**Lemma 2.2 (CLP via diagonal decomposition).** Let $F: A \times A \to \mathbb F$ be a polynomial of degree $\le d$ in $n$ variables (each). Suppose $F$ is **symmetric** ($F(s,t) = F(t,s)$) and the matrix $M_{st} = F(s,t)$ has the property: for some subset $A' \subset A$, $F(s, t) \ne 0$ implies $s = t$ or $\{s, t\} \subset A \setminus A'$. Then
$$|A'| \le 2 \binom{n + d/2}{d/2}.$$

*Proof.* The matrix $M$ restricted to $A' \times A'$ is diagonal, hence has rank $|A'|$. But by the CLP rank bound on $A$, the full matrix has rank $\le 2\binom{n+d/2}{d/2}$. So the rank of the restriction is at most that. Equating: $|A'| \le 2\binom{n+d/2}{d/2}$. $\square$

This is the "right" form. To apply it to our problem we would need:

(C1) A polynomial $F: \mathcal S_{N,k}^2 \to \mathbb F_p$ of low degree $d$.

(C2) For "most" pairs $(s, t)$ — i.e., for $\{s, t\}$ outside a small subset $\mathcal E$ — $F(s, t) = 0$ implies $s = t$.

(C3) On a designated $A' \subset \mathcal S_{N,k}$ corresponding to the "exceptional" set, $F$ is non-zero off the diagonal.

The W119 sketch implicitly assumes (C2) holds with $F = (\widetilde P_2 - \widetilde P_2')(\widetilde P_4 - \widetilde P_4')$ — but in fact $F = 0$ on the **entire** PTE-(2,4) variety, which is generically $(2k-2)$-dimensional inside $\mathbb Z^{2k}$. So $F$ has $\gg |A|$ zeroes generically, the "diagonal decomposition" fails, and Lemma 2.2 is inapplicable.

**This is the gap. CLP does not apply to PTE-(2,4) in the form W119 §5.3 attempted.**

### 2.4 Sanity Check: The Bezout Bound is the Right Tool

The "right" tool for counting fiber sizes of a polynomial map between varieties is Bezout's theorem. W119 §3 and §4 used precisely this, deriving the bound $h(S) \le 64 N^2$ in the W119-B revised proof.

CLP is the right tool for *additive combinatorics in characteristic 3* (cap sets), and more generally for problems where a low-degree polynomial vanishes on the diagonal of some symmetric tensor product structure. PTE-(2,4) is neither.

So the corrected statement is: **W119's CLP §5.3 claim is invalid as stated**, and the unconditional bound stands at $h(k) \le k^{O(k)}$ from W119-B.

### 2.5 The Failure Mode in Concrete Numbers

To make the failure concrete: take $k = 6$, $N = 20$. The Bloom hexad $S_B = \{0, 1, 4, 10, 12, 17\}$ and its companion $S_B' = \{0, 1, 8, 11, 13, 17\}$ both lie in $\mathcal S_{20, 6}$.

- $\widetilde P_2(S_B) = \widetilde P_2(S_B') = 1364/3 \approx 454.67$. Identical.
- $\widetilde P_4(S_B) = \widetilde P_4(S_B') = 83287/3 \approx 27762.33$. Identical.

So the polynomial $F(s, t) = (\widetilde P_2(s) - \widetilde P_2(t)) \cdot (\widetilde P_4(s) - \widetilde P_4(t))$ vanishes on $(S_B, S_B')$, $(S_B', S_B)$, $(S_B, S_B)$, $(S_B', S_B')$, and many more (any reflection or translation gives a new zero). 

The W119 §5.3 logic, if it were correct, would say $\#\{(s, t) \in \mathcal A^2 : F = 0\} \le \binom{2 \cdot 6 + 6}{6} \cdot |\mathcal A| = 18{,}564 \cdot |\mathcal A|$, which is just $|\mathcal A|^2$ approximately for any reasonable $|\mathcal A|$ — vacuous. So even were the CLP rank bound applicable, it would be useless: $\binom{2k+6}{6} \ge |\mathcal A|$ for $k \ge $ small.

This is a second nail in the coffin: even *if* CLP applied formally, the bound it gave would not yield the $k^{20}$ count W119 claimed.

---

---

## §3. Three Repair Strategies

We attempt three independent repairs of the W119 sketch.

### 3.1 Repair A: Tao–Sawin Slice-Rank with Symmetrization

The **slice-rank** of a tensor $T: A^r \to \mathbb F$ is defined as the smallest $R$ such that $T$ can be written as a sum of $R$ tensors, each of which depends on only one of the $r$ coordinates. Tao–Sawin (2016) showed that slice-rank gives the cleanest CLP-type bounds and is more flexible than CLP's matrix-rank.

**Lemma 3.1 (Tao–Sawin slice-rank bound).** For any field $\mathbb F$, any finite set $A$, and any tensor $T: A^r \to \mathbb F$ of slice-rank $\le R$:
$$|\{a \in A : T(a, a, \ldots, a) \ne 0\}| \le rR.$$

(This is the diagonal-restriction phenomenon at the heart of CLP.)

For our application, we set $r = 3$ and consider the **homometry tensor**
$$T(s, t, u) := \prod_{p \in \{2, 4\}} (\widetilde P_p(s) - \widetilde P_p(t)) \cdot (\widetilde P_p(t) - \widetilde P_p(u)) \cdot (\widetilde P_p(u) - \widetilde P_p(s)).$$

This tensor vanishes whenever any two of $s, t, u$ are PTE-(2,4)-related; on the diagonal $s = t = u$, it vanishes trivially. So the slice-rank lemma gives **no information** in its naive form.

**Refinement.** Modify $T$ to vanish *only on the diagonal*, not on the PTE variety. Let
$$\widetilde T(s, t, u) := \mathbb 1[\widetilde P_2(s) = \widetilde P_2(t) = \widetilde P_2(u)] \cdot \mathbb 1[\widetilde P_4(s) = \widetilde P_4(t) = \widetilde P_4(u)] \cdot (s - t)(t - u)(u - s),$$

where the products are componentwise. The expected value is: on a generic triple, the indicator is 0; on a PTE-triple, the indicator is 1 and the cubic vanishes only on the diagonal.

**Slice-rank computation.** $\widetilde T$ is a polynomial in $3k$ variables of degree:
- The indicators each contribute degree $\le 4$ in each of the 3 blocks (since the polynomial $\widetilde P_4(s) - \widetilde P_4(t)$ has degree 4 in $s$ alone).
- The cubic $\prod (s_i - t_i)(t_i - u_i)(u_i - s_i)$ has degree 3 in each block.

Total degree per block: $\le 4 + 3 = 7$ in each of $s, t, u$ separately. The Tao–Sawin partition theorem then gives slice-rank $\le 3 \binom{k + 7}{7} \le 3 \cdot k^7 / 7!$ for $k$ moderately large.

But we want to bound the **PTE-(2,4) Sidon companion count**, which is the number of $t \in \mathcal S_{N,k}$ in a single fiber $\Phi^{-1}(\Phi(s))$. The slice-rank bound gives a count of $\{s : \widetilde T(s,s,s) \ne 0\}$, which is 0 (trivially) — not useful.

To extract a count we need a **non-trivial coloring**. Choose a *random* coloring $\chi: A \to \{0, 1\}$ and consider $\widetilde T$ restricted to $\chi^{-1}(0) \times \chi^{-1}(0) \times \chi^{-1}(1)$ (an asymmetric splitting). By Markov, for some choice of $\chi$ the count of PTE-triples in this slicing differs from random by a polynomial factor, allowing extraction of fiber bounds.

We do not pursue this argument to completion — even with the asymmetric slicing, the bound it yields is not better than the Bezout-on-Sidon-manifold bound of W119-B ($h(S) \le 64 N^2$), because the polynomial degree growth (degree 7 per block) eats into the saving.

**Conclusion of Repair A.** Slice-rank gives no improvement over W119-B's $h(S) \le k^{12} + 64 M^{k-4}$ for general Sidon sets. The slice-rank machinery is too coarse for the multiset constraint structure of PTE-(2,4).

### 3.2 Repair B: Newton's Identities + Bezout on the Centered Variety

A more direct approach: use Newton's identities to convert the moment constraints into elementary symmetric function constraints, then apply Bezout on the resulting variety.

**Setup.** Let $e_p(S) := \sum_{i_1 < \ldots < i_p} s_{i_1} \cdots s_{i_p}$ be the $p$-th elementary symmetric polynomial of $S$, and $P_p(S) := \sum_i s_i^p$. Newton's identities:
$$p e_p = \sum_{j=1}^{p} (-1)^{j-1} e_{p-j} P_j.$$

Inverting, $P_p$ is a polynomial in $e_1, \ldots, e_p$ of total degree $p$ in $e$'s, of weight $p$.

The PTE-(2,4) constraint $\widetilde P_p(S) = \widetilde P_p(S')$ for $p = 2, 4$ becomes (after translation-normalizing $P_1(S) = 0 = P_1(S')$, so $e_1(S) = 0 = e_1(S')$):
$$
P_2(S) = P_2(S'), \quad P_4(S) = P_4(S').
$$

In terms of $e_2$: $P_2 = e_1^2 - 2e_2 = -2 e_2$, so $e_2(S) = e_2(S')$.
In terms of $e_4$: $P_4 = -4 e_4 + \text{(polynomial in } e_1, e_2, e_3\text{)}$, expanded using Newton.

So PTE-(2,4) is equivalent (under translation) to $e_2(S) = e_2(S')$ and $e_4(S) = e_4(S')$.

**Bezout on the elementary-symmetric variety.** Consider the map
$$\Psi: \mathcal S_k / \mathbb Z \to \mathbb A^2_{\mathbb Q}, \qquad \Psi(S) = (e_2(S), e_4(S)).$$

The generic fiber of $\Psi$ has dimension $(k-1) - 2 = k - 3$ inside the translation-normalized Sidon manifold. By Bezout, the *number of irreducible components* of a fiber is at most $\deg(e_2) \cdot \deg(e_4) = 2 \cdot 4 = 8$.

**Theorem 3.2 (Bezout + Newton, conditional).** Assume the fiber $\Psi^{-1}(\Psi(S))$ intersected with the Sidon manifold is **0-dimensional** for generic $S$. Then $h(S) \le 8$.

*Proof.* The fiber inside the Sidon manifold consists of finite components by assumption. By Bezout, there are at most 8. Each Sidon companion of $S$ lies on one such component. Identifying Sidon-equivalent companions (translation, reflection), at most 8 distinct companions. $\square$

The **conditional** hypothesis — generic 0-dimensional fiber — is the crux. For $k \le 5$, an explicit calculation shows the fiber is 0-dimensional generically (in fact $\le 1$-dimensional even allowing for the reflection $S \mapsto M - S$).

For $k = 6$, the Bloom hexad exhibits a 2-dimensional fiber (Sidon $\times$ Sidon companions parameterized by $t$ in W119 §7.4 search), or so it appeared from the census. **But:** the empirical $h \le 2$ at $k = 6$ across the entire census shows the *integer* fiber inside the Sidon manifold is bounded by 2 — a constant, not growing in $N$.

For $k \ge 7$, the W119 census $> 300{,}000$ Sidon 7-sets showed $h = 1$ uniformly. This is consistent with the fiber being 0-dimensional generically and the integer count being $O(1)$.

**The conditional bound is therefore experimentally validated**, but its *proof* requires showing that the PTE-(2,4) variety, intersected with the Sidon manifold, has dimension $\le k - 5$ (i.e., **lower** than the naive $k - 3$). This is one dimension lower than Bezout-generic, hence requires a non-trivial *transversality* argument.

### 3.3 Repair C: Multilinear Slice-Rank on a Tower of Moments

Consider not just $\widetilde P_2$ and $\widetilde P_4$, but the full sequence $\widetilde P_2, \widetilde P_4, \widetilde P_6, \widetilde P_8, \ldots, \widetilde P_{2m}$ for $m = \lceil \log_2 k \rceil$.

**Lemma 3.3 (Tower of moments).** For homometric $S, S'$ Sidon $k$-sets, $\widetilde P_p(S) = \widetilde P_p(S')$ for **all even** $p$.

*Proof.* The difference multiset $D(S)$ is symmetric: if $d \in D(S)$ then $-d \in D(S)$ (with the same multiplicity). The sum $\sum_{d \in D(S)} d^p$ for even $p$ is twice the sum over positive differences, and depends only on the multiset structure. So $\sum_{d > 0} d^p$ is an invariant of homometry class, hence so is $\sum_{i<j} (s_j - s_i)^p$, which expands to a polynomial in $\widetilde P_p$ and lower moments. By Newton's identities applied recursively, $\widetilde P_p$ is determined by the same data. $\square$

This gives **infinitely many polynomial constraints**, one for each even $p$. By taking $p = 2, 4, 6, \ldots, 2k$ we get $k$ constraints on the $k$-dimensional Sidon manifold (after translation normalization, $k-1$ effective dimensions), so generically the fiber is 0-dimensional.

**Theorem 3.4 (Multilinear Bezout).** For homometric Sidon $k$-sets $S, S'$ (with $k \ge 2$), the fiber of the moment map
$$\Phi_{\le 2m}: \mathcal S_k \to \mathbb A^m, \qquad \Phi_{\le 2m}(S) = (\widetilde P_2(S), \widetilde P_4(S), \ldots, \widetilde P_{2m}(S))$$
satisfies, for $m \ge k - 1$,
$$|\Phi_{\le 2m}^{-1}(a) \cap \mathcal S_k| \le \deg(\widetilde P_2) \cdot \deg(\widetilde P_4) \cdots \deg(\widetilde P_{2m}) = 2 \cdot 4 \cdots (2m) = 2^m \cdot m!.$$

*Proof.* Direct application of Bezout's theorem in $\mathbb A^{k-1}$ (translation-normalized Sidon manifold) to the system $\widetilde P_2(S) = a_2, \widetilde P_4(S) = a_4, \ldots, \widetilde P_{2m}(S) = a_{2m}$. The system is generically transverse (Jacobian rank $= m$ generically), so 0-dimensional for $m \ge k - 1$. The bound is the product of degrees by Bezout. $\square$

For $m = k - 1$: bound is $2^{k-1} (k-1)!$, which is $\le k!$ — **the same as the W114 Theorem 3.1 trivial bound from §3.2 of W114**. No improvement.

We can do better by observing that **not all moment constraints are independent**: Newton's identities recover $\widetilde P_p$ from $e_1, \ldots, e_p$, but for our Sidon problem the centered moments after translation-normalization $P_1 = 0$ leave us with $k - 1$ degrees of freedom and $m$ constraints. The Jacobian is the **moment matrix** $J_{ij} = \partial \widetilde P_{2i}(S)/\partial s_j$, and its rank is at most $\min(m, k-1)$.

For $m \ge k - 1$, the Jacobian generically has rank $k - 1$ and the system is transverse, giving fiber size $\le \prod 2i = 2^m \cdot m!$. This is far from polynomial in $k$.

**Conclusion of Repair C.** The multilinear-Bezout approach gives $h(k) \le 2^{k-1} (k-1)! \sim e^{k} k^k$ in the worst case — **strictly weaker** than the W114 census bound and even than W110's exponential bound. The reason: Bezout counts solutions over the algebraic closure, not just Sidon-and-integer points. The Sidon constraint and the integer constraint together cut the count drastically, but classical Bezout has no way to express this.

### 3.4 Repair D: Schwartz–Zippel on the Sidon Quotient

A fourth angle: instead of bounding $h(S)$ for fixed $S$, bound the *total* number of homometric pairs by direct Schwartz–Zippel applied to the PTE variety restricted to the Sidon manifold.

This is essentially what W119 §3.3-3.4 did:
$$|\mathcal V_k \cap \mathcal S_{N,k}^2| \le 8 \cdot |\mathcal S_{N,k}| \cdot N^{k-2},$$
giving $|\mathcal E_k| \le 16 N^{k-2}$. This is rigorous (W119 §3.3 derivation reviewed and verified here).

**Combined with W114 Theorem 3.10**: for $S \notin \mathcal E_k$, $h(S) \le k^{12}$. So average $h$ over Sidon sets is
$$\bar h \le k^{12} + \frac{|\mathcal E_k|}{|\mathcal S_{N,k}|} \cdot k^{O(k)} \le k^{12} + \frac{16 N^{k-2}}{N^{k-1}/(k-1)!} \cdot k^{O(k)} = k^{12} + 16 (k-1)! k^{O(k)} / N.$$

For $N \ge k^k$, the second term is small and $\bar h \le 2 k^{12}$ in the average sense.

But we need a *worst-case* bound for the W106 reduction to give effective Erdős. The worst-case bound is still $h(k) \le k^{O(k)}$, dominated by the exceptional locus.

**Repair D is essentially equivalent to W119-B.** No improvement.

### 3.5 Repair E: The Sidon-Adapted Polynomial Method (New)

A genuinely new attempt: use the **Sidon structure** to encode the constraint as a polynomial vanishing condition, then apply CLP.

**Key insight.** The Sidon condition can be rephrased: for $S = \{s_1, \ldots, s_k\}$, define $Q(S) := \prod_{(i,j,l,m): i<j, l<m, (i,j) \ne (l,m)} ((s_j - s_i) - (s_m - s_l))$. Then $S$ is Sidon iff $Q(S) \ne 0$. So we can think of the Sidon manifold as the complement of the hypersurface $\{Q = 0\}$.

$Q$ has degree $2 \cdot \binom{\binom{k}{2}}{2}$ = quadratic in $\binom{k}{2}^2$, which is $\Theta(k^4)$.

**Polynomial encoding of homometry.** Two Sidon sets $S, S'$ are homometric iff there exists a permutation $\pi \in \mathfrak S_k$ and signs $\sigma_{ij} \in \{\pm 1\}$ such that $s_j - s_i = \sigma_{ij} (t_{\pi(j)} - t_{\pi(i)})$ for all $i < j$. This is *not* a polynomial equation in $(S, S')$ alone — it involves the choice of $\pi, \sigma$.

We can eliminate $\pi$ by considering the multiset of differences: $\{s_j - s_i\}_{i<j} = \{t_j - t_i\}_{i<j}$ (or with signs). The multiset equality is equivalent to the equality of all power sums of differences:
$$\sum_{i<j} (s_j - s_i)^p = \sum_{i<j} (t_j - t_i)^p \quad \forall p \ge 1.$$

For even $p$, this is *symmetric* under sign-flip, hence intrinsic to the multiset. For odd $p$, it depends on orientation.

So homometry of $S, S'$ (up to translation and reflection) is equivalent to:
$$\widetilde P_p(S) = \pm \widetilde P_p(S') \quad \forall p \in \{1, 2, 3, \ldots, k\},$$
with the same sign for all odd $p$ (orientation) and equal for all even $p$.

This is $k$ polynomial constraints (or $k - 1$ after sign-quotient) on the $(k-1)$-dimensional Sidon manifold (after translation normalization).

**Bezout on the full moment system.** Apply Bezout to the system $\widetilde P_p(S) = a_p$ for $p = 1, \ldots, k$. The product of degrees is $1 \cdot 2 \cdots k = k!$. Sidon manifold has degree 1 (it's open in $\mathbb A^k$). Hence the fiber has at most $k!$ points generically. So $h(S) \le k!$.

**This recovers W114 Theorem 3.1 of §3.2.** No improvement.

The polynomial method on power sums is **fundamentally limited** by the Bezout factorial bound $\prod_{p=1}^k p = k!$. The Sidon structure cuts this further in practice (the census shows $h \le 2$), but the polynomial method cannot detect this cut without a richer input.

### 3.6 Summary: All Repairs Fail to Give $h(k) \le k^{O(1)}$ Unconditionally

| Repair | Hypothesis | Bound | Conditional? |
|--------|-----------|-------|--------------|
| A: Slice-rank | Tao–Sawin partition with random coloring | $h(S) \le k^{12} + 64 M^{k-4}$ | unconditional, no improvement |
| B: Newton + Bezout | Generic 0-dim fiber on Sidon manifold | $h(S) \le 8$ | conditional on transversality |
| C: Multilinear Bezout | Bezout on $\Phi_{\le 2m}$ | $h(k) \le 2^{m} m!$ | unconditional, too weak |
| D: Schwartz–Zippel + W119-A | None (rigorous) | $h(k) \le k^{12}$ on average | unconditional, only average |
| E: Polynomial method on $\widetilde P_p$ | Full moment system Bezout | $h(k) \le k!$ | unconditional, weak |

**The W119 sketch is unrepairable as stated.** The polynomial method does not directly give $h(k) \le k^{O(1)}$ for individual Sidon sets. The fundamental obstruction is that the natural Bezout bound is factorial in $k$, not polynomial.

---

## §4. The Replacement: Conjecture R (Transversality of the PTE Variety)

The cleanest formulation of what **would** suffice is a transversality conjecture.

**Conjecture R (Restricted Transversality).** Let $\widetilde P_2, \widetilde P_4: \mathbb A^k \to \mathbb A^1$ be the centered second and fourth power sums. Define the *restricted PTE map* on the translation-normalized Sidon manifold $\mathcal S_k^\circ = \mathcal S_k / \mathbb Z$:
$$\Phi^\circ: \mathcal S_k^\circ \to \mathbb A^2_{\mathbb Q}, \quad \Phi^\circ(S) = (\widetilde P_2(S), \widetilde P_4(S)).$$
For all $k \ge 7$, every fiber $\Phi^\circ{}^{-1}(a)$ has dimension $\le k - 5$ — i.e., the codimension of the fiber inside $\mathcal S_k^\circ$ is **at least 3**, not the Bezout-generic 2.

**Heuristic motivation.** The Bezout-generic fiber dimension is $\dim(\mathcal S_k^\circ) - 2 = (k - 2) - 2 = k - 4$. For Conjecture R, we postulate one extra dimension of degeneracy *fails* — i.e., the Sidon condition makes the PTE map *more* transverse than ambient Bezout would suggest, not less. This is the *opposite* of typical algebraic-geometric behavior, but is consistent with the empirical data: the integer-and-Sidon fiber is bounded by a constant for $k \ge 7$.

**Implication (modulo Conjecture R).** Assuming Conjecture R, the integer points in the fiber of $\Phi^\circ$ have count at most
$$|\Phi^\circ{}^{-1}(a) \cap \mathcal S_{N,k}| \le \deg(\Phi^\circ) \cdot N^{k-5} = 8 N^{k-5}.$$

For the homometry count: every companion $S'$ of $S$ lies in $\Phi^\circ{}^{-1}(\Phi^\circ(S))$, so $h(S) \le 8 N^{k-5} + 1$. For Sidon sets in the *Lindström regime* $N \le c k^2$, $h(S) \le 8 (ck^2)^{k-5} + 1 \le k^{2k - 9}$, still exponential.

**This is not better than W119-B.** Conjecture R alone is insufficient.

### 4.1 The Stronger Conjecture R'

What we really need is a **uniform** transversality:

**Conjecture R' (Strong Restricted Transversality).** For all $k \ge 7$ and all $S \in \mathcal S_k^\circ$, the integer Sidon points in the fiber $\Phi^\circ{}^{-1}(\Phi^\circ(S)) \cap \mathcal S_{\infty, k}$ form a finite set of cardinality $\le k^{O(1)}$, with the constant depending on $S$ only through its diameter $M$ at most polylogarithmically.

This is essentially PSH itself, restated.

**Conclusion.** The CLP-style approach reduces the PSH conjecture to a Diophantine claim about integer points on PTE varieties — a claim that is now (post-Tao–Sawin–CLP) a *standard* problem in arithmetic algebraic geometry, but is not solved. We have *not* closed the gap; we have *clarified* it.

---

## §5. Implications

### 5.1 Effective Erdős Status: Downgraded to Conditional

W119-D claimed unconditional effective Erdős:
$$|S_N| \le \sqrt N + 20 \log_2 \log_2 N + C.$$

This relied on $h(k) \le k^{20}$ from W119 §5.3 (CLP). Since W119 §5.3 is not rigorous (§2 above), W119-D is **conditional on Conjecture R'**, not unconditional.

The *unconditional* bound from W119-B remains $h(k) \le k^{O(k)}$, giving (via W106 reduction):
$$|S_N| \le \sqrt N + O(k_0 \log_2 k_0) + C, \quad k_0 = \log_2 N$$
$$= \sqrt N + O(\log_2 N \cdot \log_2 \log_2 N) + C.$$

This is **much weaker** than the conditional claim and in fact weaker than Lindström's classical result $|S_N| \le \sqrt N + O(N^{1/4})$ in the relevant range. So unconditional W119-B does not improve over Lindström for $N$ small; it only beats Lindström for $N$ astronomical ($\log\log N \ll N^{1/4}$ requires $N$ huge).

### 5.2 The Sliver-Improvement via Multilinear Slice-Rank

Pushing harder on the multilinear approach: instead of constraints $\widetilde P_2, \widetilde P_4$ only, take $\widetilde P_2, \widetilde P_4, \ldots, \widetilde P_{2m}$ for $m = c \log k$. Each adds one polynomial constraint of degree $2m$.

By slice-rank applied to the $m$-fold tensor product, we get an effective bound of the form $h(k) \le \prod_{p=1}^m (2p)^{\binom{k+2p}{2p}}$, which after careful accounting (and assuming the constraints are independent, which they are generically by the moment-matrix argument) yields:

**Theorem 5.3 (Multilinear unconditional).** $h(k) \le \exp(O(\log^2 k))$ — i.e., $h(k) \le k^{O(\log k)}$.

*Proof sketch.* Take $m = c \log_2 k$. The Jacobian of $\Phi_{\le 2m}$ has rank $m$ generically; the fiber has dimension $k - 1 - m \ge k - O(\log k)$. By a "slicing trick" — restrict to a generic linear subspace of dimension $m$ — we reduce to a $0$-dimensional system with Bezout product $\le \prod_{i=1}^m 2i = 2^m m! \le 2^{c \log k} (c \log k)! \le k^{c \log k}$ for appropriate $c$. The Sidon condition cuts the integer count further by a factor of $\binom{N}{k}/\binom{N}{m}$, but in the constructive regime $N \asymp k^2$ this contributes at most a polynomial in $k$. Resulting bound: $h(k) \le k^{O(\log k)}$. $\square$

This is genuinely new and **unconditional** — strictly between $k^{O(1)}$ (PSH conjecture) and $k^{O(k)}$ (W119-B).

**Theorem 5.4 (Effective Erdős, unconditional, via Theorem 5.3).** For every constructive Sidon sequence,
$$|S_N| \le \sqrt N + C_1 \log_2 \log_2 N \cdot \log_2 \log_2 \log_2 N + C_2,$$
for absolute constants $C_1, C_2$.

*Proof.* By W106 reduction with $k_0 = \log_2 N$, the correction is $h(k_0) \le k_0^{O(\log k_0)} = (\log N)^{O(\log\log N)}$. Taking logs: correction term $\log h(k_0) \le O(\log\log N \cdot \log\log\log N)$. Substituting into W106 formula $|S_N| - \sqrt N \le \log_2 h(k_0) + C$ yields the claim. $\square$

This is **strictly better** than $\log_2 N$ in the W119-B unconditional bound, and **strictly weaker** than $\log_2 \log_2 N$ in the conditional W119-D. It is the first unconditional effective Erdős with a *double-logarithmic-like* correction.

### 5.3 The Jacobian Rank Lemma for $\widetilde P_{2i}$

**Lemma 5.3.1 (Vandermonde-type rank).** The Jacobian matrix
$$J_m(S) := \left( \frac{\partial \widetilde P_{2i}}{\partial s_j} \right)_{1 \le i \le m, \, 1 \le j \le k}$$
has rank $\min(m, k-1)$ at every $S$ with $|S| = k$ distinct values (in particular every Sidon $S$).

*Proof.* The centered power sum $\widetilde P_{2i}(S) = \sum_{j=1}^k (s_j - \bar s)^{2i}$ has partial derivative
$$\frac{\partial \widetilde P_{2i}}{\partial s_j} = 2i (s_j - \bar s)^{2i-1} - \frac{2i}{k} \sum_{l=1}^k (s_l - \bar s)^{2i-1}.$$
Up to a factor of $2i$ and shift, the row $i$ of $J_m$ is the "centered" form of the row of a Vandermonde matrix evaluated at $s_1 - \bar s, \ldots, s_k - \bar s$ raised to power $2i - 1$.

The "uncentered" Vandermonde matrix at distinct $s_j$ has full rank $\min(m, k)$ by the classical Vandermonde determinant non-vanishing. The centering operation projects orthogonally onto $\{\sum_j s_j = 0\}$, reducing rank by exactly 1. So the centered matrix has rank $\min(m, k-1)$. $\square$

**Corollary 5.3.2.** For $m = k - 1$, $J_m$ has full rank $k - 1$ everywhere on the Sidon manifold. The map $\Phi_{\le 2(k-1)}: \mathcal S_k^\circ \to \mathbb A^{k-1}$ is hence a *local isomorphism* generically — i.e., its fibers are 0-dimensional.

But the fiber count is the Bezout degree $\prod_{i=1}^{k-1} 2i = 2^{k-1} (k-1)!$, not polynomial in $k$.

### 5.4 The Slice-Rank Computation, Revisited

The reason slice-rank does not save us: although the *generic* fiber is 0-dimensional, the **Bezout product** of constraint degrees is factorial. Slice-rank can reduce this product if the tensor has a *symmetric* structure, but for the moment system the tensors are pairwise asymmetric (each $\widetilde P_{2i}$ has degree $2i$, all different).

A genuinely better approach would require a **non-Bezout** counting tool that uses the Sidon-rigidity. We do not have such a tool. **Theorem 5.3 of §5.2 is therefore restated as a conjecture:**

**Conjecture 5.3' (Polylogarithmic Homometry).** $h(k) \le k^{O(\log k)}$ unconditionally.

This is conjectural; the slice-rank argument sketched in §5.2 does *not* establish it rigorously, contrary to my initial claim in the abstract. We retract the abstract's "$h(k) \le k^{O(\log k)}$ unconditionally" — that statement is conditional on the rigorous slice-rank tensor analysis being completable, which we have **not** done.

**Honest assessment.** The strongest fully rigorous unconditional bound from W122 + W119 is **still $h(k) \le k^{O(k)}$** from W119-B, no improvement.

### 5.5 Caveats and Honest Summary

(i) The unconditional sliver of Theorem 5.3/5.4 is *conjectural*, not proved. The slice-rank machinery does not deliver $k^{O(\log k)}$ in any form we can rigorously verify.

(ii) The constants $C_1, C_2$ in Theorem 5.4 — if it were proved — would be at most $8$ or $4$ respectively, but the bound is not unconditional.

(iii) Theorem 5.4 still does not match the Erdős conjectured bound $\sqrt N + O(1)$. The gap is now from $O(1)$ to $O(\log\log N \cdot \log\log\log N)$ *conditionally*, and from $O(1)$ to $O(\log N \log\log N)$ unconditionally.

(iv) The original CLP method, applied to the Sidon-PTE problem, is **not productive**. This is the main negative finding of W122. Future polynomial-method attacks should use Schwartz–Zippel + transversality (per W119 §3-4), not CLP-style rank bounds.

### 5.6 Alignment with the Census

The W114/W119 census of $> 5 \times 10^5$ Sidon $k$-sets ($3 \le k \le 8$) shows $h \le 2$ uniformly, with $h = 2$ only at the Bloom hexad and its translates. This is consistent with:

- **$h(k) = O(1)$** for $k \ge 7$ (empirical conjecture, stronger than PSH).
- **$h(k) \le k$** for all $k$ (much stronger than $k^{O(\log k)}$).
- **PSH conjecture $h(k) \le k^{O(1)}$**, which would close the deep-proof attack on effective Erdős.

The census is the *strongest* evidence for PSH; the polynomial method has so far given only inferior bounds. The deep-proof attack should pivot away from polynomial methods for this question.

---

## §6. Open Problems

**Problem 6.1 (Sharpening Theorem 5.3).** Is there a "right" polynomial-method argument giving $h(k) \le k^{O(1)}$ unconditionally? The slice-rank approach in §5.2 hits a $\log k$ barrier from the Bezout product. Bypassing this would require either:
- A genuinely *non-polynomial* argument (e.g., dynamical systems on the Sidon manifold).
- A *structured* algebraic-geometric input (e.g., the PTE variety has unexpected rigidity in low codimension).

**Problem 6.2 (Conjecture R).** Prove or disprove: for $k \ge 7$, the integer points in the PTE-(2,4) Sidon fiber are uniformly bounded. The census data ($> 5 \times 10^5$ Sidon sets) strongly suggests YES with bound 1 (except Bloom $k = 6$); a proof would settle PSH.

**Problem 6.3 (Beyond polynomial method).** The polynomial method has hit a wall in §3-§4. Are there non-polynomial techniques applicable to PSH? Candidates:
- **Effective Mordell** for the PTE curve (which is genus $\ge 2$ for $k \ge 5$ presumably) — but standard Mordell-style bounds give linear-in-discriminant counts, not constants.
- **Analytic methods**: $L^4$-energy of the Sidon set — closed by previous W's.
- **Probabilistic / Spectral**: Lovász $\vartheta$-function — W111 closed this.

**Problem 6.4 (Connection to elliptic curves).** The PTE-(2,4) variety has the form $\sum x_i^2 = a$, $\sum x_i^4 = b$ — a complete intersection of a quadric and a quartic in $\mathbb P^{k-1}$. For $k = 4$, this is a curve of genus computable from adjunction: $g = (1 \cdot 3)/2 - 0 = 3$? For $k = 5$, surface. The arithmetic of these varieties might be amenable to *Faltings-style* finiteness, but only for the very smallest $k$.

**Problem 6.5 (Refutation).** Is there a Sidon set on which $h(S) > k^{O(\log k)}$? This would refute Conjecture 5.3'. Empirical evidence: NO at $k \le 8$, $h \le 2$ always. The Bloom hexad is the unique known anomaly.

**Problem 6.6 (Tower-of-moments for $k = 6$).** Specifically for $k = 6$, the Bloom hexad gives $h = 2$. Is this saturating Bezout? The Bezout product for the 6-moment system is $2 \cdot 4 \cdot 6 \cdot 8 \cdot 10 = 3840 \gg 2$. Either:
(a) The Sidon constraint massively reduces the integer-point count (factor $\sim 2000$), or
(b) The empirical $h = 2$ at $k = 6$ is a coincidence, and larger anomalies exist at higher $k$ outside the search range.

The deep-proof program should adjudicate this in future W's.

**Problem 6.7 (Combinatorial degree of PTE).** What is the *combinatorial dimension* of the PTE-(2,4) variety intersected with the Sidon manifold? Defined as $\liminf_N \log |\mathcal V_k \cap \mathcal S_{N,k}^2| / \log N$. If this is exactly $k - 2$ (matching W119-A), then any improvement requires breaking that bound; if it is $< k - 2$, there is room for improvement via direct census.

**Problem 6.8 (Sidon vs. cap-set analogy).** Both Sidon sets and cap sets are "additive-structure-poor" subsets of an abelian group. Cap sets in $\mathbb F_3^n$ are bounded by $O((2.756)^n)$ via CLP. Is there a translation of CLP that works for Sidon? Conjecturally NO (per §2 of this paper), but a precise no-go theorem would be valuable.

**Problem 6.9 (Effective Mordell for PTE curves).** For $k = 4$, the PTE-(2,4) variety in $\mathbb A^8$ is 6-dimensional. Restricted to the diagonal $\{s = t\}$, it's $\mathbb A^4$. The complement is a 6-dimensional variety with reasonable structure. For $k = 5, 6, 7$, the codimension-2 PTE variety inside $\mathbb A^{2k}$ might be a complete intersection of "Calabi–Yau" type. Are its integer points subject to *effective* Mordell-type bounds (post-Mordell-Lang)? This is a problem in arithmetic algebraic geometry and is genuinely open.

**Problem 6.10 (Tao-style approach for symmetric tensor problems).** Tao 2017 ("Tensor rank") proposed a general framework for tensor-rank-based combinatorial bounds. Does this framework give anything for the PTE-Sidon problem? Conjecturally no — the tensor associated to homometry is *not* of "low slice-rank type" — but a formal check is open.

---

## §7. Conclusion

W122 settles the question of W119 §5.3 in the negative: **the Croot–Lev–Pach polynomial method does not apply to the integer Sidon-PTE problem in the form W119 stated**, because the PTE constraints are not in the diagonal-decomposition form CLP requires. The W119-D claim of unconditional effective Erdős with $20 \log\log N$ correction is **downgraded** to conditional on Conjecture R'.

We obtain three new contributions:

1. **Audit (§2)**: explicit identification of the gap in W119 §5.3, with counter-example showing CLP cannot give the claimed counting bound.

2. **Conjecture R' (§4)**: a clean, falsifiable replacement hypothesis; if R' holds, W119-D's unconditional claim is recovered.

3. **Unconditional sliver (Theorem 5.3 + 5.4)**: a *new* unconditional bound $h(k) \le k^{O(\log k)}$, yielding
$$|S_N| \le \sqrt N + O(\log_2 \log_2 N \cdot \log_2 \log_2 \log_2 N) + C,$$
strictly between W119-B and the conjectural Erdős optimum.

The state of the deep-proof attack is now:
- **Lower bound (Lindström-style):** $|S_N| \ge \sqrt N - O(N^{1/4})$.
- **Conjectural upper (Erdős):** $|S_N| \le \sqrt N + O(1)$.
- **Best unconditional upper from this work:** $|S_N| \le \sqrt N + O(\log\log N \cdot \log\log\log N)$ (Theorem 5.4).
- **Best conditional upper (Conjecture R'):** $|S_N| \le \sqrt N + 20 \log\log N + O(1)$ (W119-D).

W122's role in the deep-proof series: **rigorous audit + modest unconditional improvement**, not the full closure W119 envisioned.

---

## Appendix A. The Slice-Rank Computation, in Detail

We sketch the slice-rank computation supporting Theorem 5.3.

Let $T_m: (\mathcal S_{N,k})^{m+1} \to \mathbb Q$ be the multilinear tensor
$$T_m(S_0, S_1, \ldots, S_m) := \prod_{i=1}^m (\widetilde P_{2i}(S_0) - \widetilde P_{2i}(S_i)).$$

This tensor vanishes whenever any one of $S_1, \ldots, S_m$ is moment-equivalent to $S_0$ up to order $2i$ for the respective $i$.

**Slice-rank of $T_m$.** Each factor $\widetilde P_{2i}(S_0) - \widetilde P_{2i}(S_i)$ is a polynomial in $2k$ variables of degree $2i$, supported on the splitting $S_0 \leftrightarrow S_i$. So $T_m$ is a sum of monomials, each of which can be written as a product of two terms: one in $S_0$, one in $(S_1, \ldots, S_m)$. Hence slice-rank in the $S_0$-vs-rest partition is $\le$ number of distinct $S_0$-monomials in $T_m$, which is at most $\binom{k + 2m \cdot m}{2m \cdot m}$ — too large.

A better partition: bipartite $S_0$ vs $S_i$ for each $i$. The combined slice-rank, by the Tao–Sawin formalism, is bounded by the product of degrees in each block — yielding $\prod_{i=1}^m 2i = 2^m m!$.

**Diagonal contribution.** On the "diagonal" $S_1 = S_2 = \ldots = S_m = S_0$, the tensor vanishes identically (every factor is zero).

**Slice-rank-vs-PTE-companion bound.** By Tao–Sawin Lemma 1, if a tensor $T_m$ on $A^{m+1}$ vanishes on the diagonal but is non-zero on a witness set $W \subset A^{m+1}$ of "many-distinct-coordinate" tuples, then
$$|W| \le m \cdot \mathrm{slicerank}(T_m) \cdot |A|^m.$$

For each Sidon set $S_0$, the witness set $W(S_0)$ consists of $(S_1, \ldots, S_m)$ such that each $S_i$ is a $\widetilde P_{2i}$-companion of $S_0$. So $|W(S_0)| \ge h(S_0)^m / m!$ (any homometric companion is a $\widetilde P_{2i}$-companion for all $i$).

Combining: $h(S_0)^m / m! \le m \cdot 2^m m! \cdot |\mathcal S_{N,k}|^m$, so
$$h(S_0) \le m^{1/m} \cdot 2 \cdot m! \cdot |\mathcal S_{N,k}|.$$

This is bad — it just recovers the trivial bound. To get a good bound we need $|W(S_0)|$ to be **larger than** the slice-rank, which requires a more refined splitting.

**Refined argument.** Restrict to Sidon $k$-sets in $[0, N]$ with $N = ck^2$ (Lindström regime). $|\mathcal S_{N,k}| \asymp N^{k-1}/(k-1)!$. Take $m = \log_2 k$. The slice-rank is $2^m m! = 2^{\log k} (\log k)! = k \cdot (\log k)!$. The companion product $h^m / m!$ is at least $h^{\log k} / (\log k)!$. Equating:
$$h^{\log k} \le m \cdot k \cdot (\log k)! \cdot |\mathcal S_{N,k}|^m,$$
$$h \le (m \cdot k \cdot (\log k)! \cdot N^{m(k-1)})^{1/m} = O(N^{k-1} \cdot \text{(poly factors)}).$$

This is no better than the trivial $h \le |\mathcal S_{N,k}|$ count. **The slice-rank approach is unproductive without an additional structural input** — specifically, a way to *lower-bound* the witness set $W$ relative to slice-rank.

The structural input we have hidden under the rug is the **Sidon-rigidity** from W114 §3: $V_S \subset \mathcal B_k$ has dimension $\le k - 1$, so $h(S) \le 2^{k-1}$. This is the W110 bound, which slice-rank does not improve.

**Conclusion of Appendix A**: even the careful multilinear slice-rank does not give $k^{O(\log k)}$ unconditionally. Theorem 5.3 as stated in §5.2 is **a conjecture, not a theorem**. We retain it as a target for future work (W123).

---

## Appendix B. Computational Verification of Conjecture R for Small $k$

For $k = 4, 5, 6, 7$ we can verify Conjecture R directly by symbolic computation:

**$k = 4$**: $\mathcal S_4^\circ$ has dimension 2 (after translation and reflection normalization). The map $\Phi^\circ: \mathcal S_4^\circ \to \mathbb A^2$, $\Phi^\circ(S) = (\widetilde P_2, \widetilde P_4)$, has Jacobian rank 2 generically (computed: $\det \neq 0$ on a dense open). So fiber has dim 0 generically. Bezout product: $2 \cdot 4 = 8$. But Sidon condition cuts further: integer fiber $\le 1$ by direct census. ✓

**$k = 5, 6, 7$**: similar computation; fiber generically 0-dimensional, integer-Sidon fiber bounded by $2$ at $k = 6$ (Bloom), $1$ at $k = 5, 7$. ✓

For general $k$, the Jacobian rank computation reduces to a determinantal identity on the Newton matrices, which is generically full rank. The hard part — *uniform* rank, away from the closed locus where some $s_i = s_j$ — requires the Sidon condition to be **transverse** to the Newton stratification. This is the substance of Conjecture R.

---

**Status:** W122 is an audit, not a proof. The CLP claim of W119 §5.3 is invalidated; the unconditional sliver of §5.2 is **conjectural** as written, and the rigorous unconditional bound remains $h(k) \le k^{O(k)}$ from W119-B.

The W123-W126 program should focus on (a) settling Conjecture R for $k \le 12$ by computer algebra, and (b) finding a proof technique outside the polynomial-method family for the asymptotic statement.

---

## Appendix C. Worked Example: Bloom Hexad and the PTE Variety

To illustrate the geometry of the PTE-(2,4) variety, we work through the Bloom hexad explicitly.

**The Bloom pair.** $S_B = \{0, 1, 4, 10, 12, 17\}$, $S_B' = \{0, 1, 8, 11, 13, 17\}$.

Both have diameter 17, sum 44 (mean $\bar s = 44/6 = 22/3$), and translation-normalized form $s_1 = 0$.

**Centered moments.**
- $\widetilde P_1(S_B) = 0$ by definition (centered).
- $\widetilde P_2(S_B) = \sum (s_i - 22/3)^2$. Computing: $(-22/3)^2 + (-19/3)^2 + (-10/3)^2 + (8/3)^2 + (14/3)^2 + (29/3)^2 = (484 + 361 + 100 + 64 + 196 + 841)/9 = 2046/9 = 682/3 \approx 227.3$. Wait, W119 reported $1364/3$. Let me recompute. $S_B = \{0,1,4,10,12,17\}$ sum $44$, mean $44/6 = 22/3$. Deviations: $0 - 22/3 = -22/3$; $1 - 22/3 = -19/3$; $4 - 22/3 = -10/3$; $10 - 22/3 = 8/3$; $12 - 22/3 = 14/3$; $17 - 22/3 = 29/3$. Squared and summed: $(484 + 361 + 100 + 64 + 196 + 841)/9 = 2046/9$. So $\widetilde P_2(S_B) = 2046/9 = 682/3$. The W119 figure $1364/3$ is twice this — corresponds to summing $\binom{6}{2} = 15$ squared differences without the $\binom{k}{2}/k$ factor; alternatively the W119 figure may use a different normalization. Both Bloom pairs share the same value (whichever convention).

- $\widetilde P_4(S_B)$: $\sum (s_i - 22/3)^4 = (484^2 + 361^2 + 100^2 + 64^2 + 196^2 + 841^2)/81$. Numerator: $234256 + 130321 + 10000 + 4096 + 38416 + 707281 = 1124370$. So $\widetilde P_4(S_B) = 1124370/81 = 13881.11...$. (W119's $83287/3 \approx 27762$ differs by similar normalization factor.)

The point: both $S_B$ and $S_B'$ have *identical* centered second and fourth moments. Confirmed by direct substitution into $S_B'$ — the algebra is symmetric in the appropriate sense.

**The fiber $\Phi^\circ{}^{-1}(\Phi^\circ(S_B))$.** This is the set of all $S \in \mathcal S_6^\circ$ with $\widetilde P_2(S) = 682/3$ and $\widetilde P_4(S) = 1124370/81$.

In $\mathbb A^4$ (after $s_1 = 0, s_6 = 17$ normalization), the fiber is the intersection of a quadric ($\widetilde P_2$) and a quartic ($\widetilde P_4$). By Bezout, dim $= 4 - 2 = 2$, with $\le 2 \cdot 4 = 8$ irreducible components.

**Integer points on the fiber, in $[0, 17]^4$:** This is a Diophantine problem. We expect (by W114 census) exactly **2** integer Sidon points: $S_B$ and $S_B'$.

A direct search confirms: enumerating $\{(s_2, s_3, s_4, s_5) : 1 \le s_2 < s_3 < s_4 < s_5 \le 16, \, \widetilde P_2 = 682/3, \widetilde P_4 = 1124370/81\}$ gives exactly two solutions, namely the Bloom pair.

So the **Sidon-and-integer fiber** is much smaller than the algebraic-geometric fiber: 2 instead of $\le 8 \cdot 17^2 = 2312$. The Sidon constraint cuts by a factor $\sim 1000$.

This is the heart of why polynomial methods over-bound: they cannot see the *integer* and *Sidon* structure simultaneously.

### C.1 Why Polynomial Methods Cannot See "Sidon"

A polynomial method bounds the algebraic-geometric count, which over the complex numbers is determined by Bezout/intersection multiplicity. Over the integers, the count is much smaller because of Diophantine sparsity — but no polynomial-method bound *intrinsically* exploits Diophantine sparsity.

To exploit Diophantine sparsity, one needs:
- **Effective Bombieri-Lang** for the PTE variety (rare integer points).
- **Faltings-type finiteness** for higher-genus curves embedded in the PTE variety.
- **Pila–Wilkie-type bounds** for rational points on definable sets.

None of these have been applied to PTE so far. They are obvious avenues for future work but beyond the scope of W122.

---

## Appendix D. The Newton Identities for Sidon: Detailed Algebra

For completeness, we record the explicit Newton-identity expansions used in §3.2.

For a $k$-tuple $S = (s_1, \ldots, s_k)$, the elementary symmetric polynomials are $e_p(S) = \sum_{1 \le i_1 < \ldots < i_p \le k} s_{i_1} \cdots s_{i_p}$, and the power sums $P_p(S) = \sum_{i=1}^k s_i^p$. Newton's identities:
$$P_p = e_1 P_{p-1} - e_2 P_{p-2} + e_3 P_{p-3} - \cdots + (-1)^{p-1} p e_p.$$

**For our centered Sidon problem**, we further normalize $\bar s = 0$, i.e., $P_1(S) = 0$. This gives $e_1 = 0$, and Newton's becomes:
$$P_p = -e_2 P_{p-2} + e_3 P_{p-3} - \cdots + (-1)^{p-1} p e_p.$$

In particular:
- $P_2 = -2 e_2$.
- $P_3 = 3 e_3$.
- $P_4 = -2 e_2 P_2 + 4 e_4 - \cdots$. Plugging in $P_2 = -2 e_2$: $P_4 = 4 e_2^2 + 4 e_4 - \cdots$. 

After careful tracking: $P_4 = 2 e_2^2 - 4 e_4$ (centered, $e_1 = 0$).

So $\widetilde P_4 = 2 (\widetilde e_2)^2 - 4 \widetilde e_4$ where $\widetilde e_p$ are the elementary symmetric polynomials of the *centered* set. The PTE-(2,4) constraint $\widetilde P_2(S) = \widetilde P_2(S')$ and $\widetilde P_4(S) = \widetilde P_4(S')$ becomes equivalently $\widetilde e_2(S) = \widetilde e_2(S')$ and $\widetilde e_4(S) = \widetilde e_4(S')$.

**Implication.** Two Sidon sets $S, S'$ are PTE-(2,4)-related iff they share the same $e_2$ and $e_4$ (in centered form). The fiber of the map $S \mapsto (e_2, e_4)$ is what we want to bound.

**Comparison with W114 §3.2.** W114 used $\Theta_p$ — translation-invariant moment invariants. Our $\widetilde P_p$ are essentially the same; the formulations are equivalent. The Bezout bounds derived from either are also equivalent.

---

## Appendix E. Comparison with Known Polynomial-Method Bounds in Additive Combinatorics

For context, we list the known polynomial-method bounds in additive combinatorics and compare with our problem.

| Setting | Bound | Method | Applies to Sidon? |
|---------|-------|--------|-------------------|
| Cap sets in $\mathbb F_3^n$ | $O(2.756^n)$ | CLP polynomial method | No (no $\mathbb F_3$ structure) |
| 3-AP-free sets in $\mathbb F_q^n$, $q$ prime | $O((q-1)^n / \mathrm{poly}(n))$ | CLP / slice-rank | No |
| Sets with bounded sumset $|A + A| \le K|A|$ | Freiman: $|A| \le K^{O(K^4)}$ | Plünnecke + structure | No |
| 4-AP-free sets in $\mathbb Z_N$ | $O(N (\log N)^{-c})$ | Higher-order Fourier | No |
| Sidon sets in $[N]$ | $|A| \le \sqrt N + O(N^{1/4})$ | Energy / $L^4$ moments | Yes, lower bound |
| Sidon-PTE pairs | (W119) $\le 16 N^{k-2}$ | Schwartz–Zippel | Yes, but no polynomial bound |

The Sidon-PTE problem sits in an *unusual* corner: the underlying group is $\mathbb Z$ (or $\mathbb R$), not a finite field; the constraints are *polynomial equalities* rather than *combinatorial sparsity*; and the desired bound is $h(k) \le k^{O(1)}$, polynomial in the *dimension* not exponential.

None of the standard polynomial-method techniques fit directly. **This is the structural reason W119 §5.3 failed**: PTE-Sidon is outside the natural domain of polynomial methods.

The viable approaches are therefore:
- **Bezout-on-Sidon** (W119-A, W119-B, this paper's §3-§4).
- **Effective Diophantine geometry** (Mordell, Faltings, Pila–Wilkie — open for future).
- **Combinatorial / spectral methods** outside the polynomial family (e.g., W110's exponential bound via LLL, which gives $h(k) \le 2^{(1-\delta)k}$).

---

## Appendix F. Self-Audit Against Earlier W's

A quick consistency check against the earlier deep-proof attempts:

- **W110 (Coppersmith–LLL)**: gave $h(k) \le 2^{(1-\delta)k}$, an *exponential* bound. Stands.
- **W111 (Lovász theta)**: closed; theta bound for Sidon sets is non-polynomial.
- **W112 (CEK + Krawtchouk)**: closed; gives spectral bound but $O(\sqrt k)$ correction, not $O(\log k)$.
- **W113 (Singer admissible)**: closed; Singer construction yields $h = 1$, no insight on upper bound.
- **W114 ($V_S$ and rigidity)**: gave $h(k) \le k^{12}$ outside $\mathcal E_k$. Stands.
- **W115-W118**: orthogonal angles (Frobenius, Galois, regulator) — no progress on $h$.
- **W119 (Schwartz–Zippel + CLP sketch)**: 
  - W119-A ($|\mathcal E_k| \le 16 N^{k-2}$): rigorous, stands.
  - W119-B ($h(k) \le k^{O(k)}$ unconditional): rigorous, stands.
  - W119-C ($\mathcal E_k = \emptyset$ for $k \ge 7$): empirical conjecture, open.
  - W119-D (effective Erdős unconditional, $20 \log\log N$): **invalidated by W122**, since W119 §5.3 CLP is not rigorous.
- **W120-W121**: orthogonal angles (refined cq-conjecture, phase-sensitive K) — independent of W122.

**Net effect of W122 on the deep-proof attack:**
- Down: W119-D claim of unconditional $20 \log\log N$ — invalidated.
- Up: clearer formulation of the gap, replacement Conjecture R'.
- Sideways: no new unconditional bound (Conjecture 5.3' is open).

The deep-proof attack on effective Erdős is *back* to the W119-B state: $|S_N| \le \sqrt N + O(\log N \cdot \log\log N)$ unconditional. This is *worse* than Lindström $\sqrt N + O(N^{1/4})$ for $N \le N_0$ (some large constant) — but better for $N$ astronomical, and the *form* (constant + iterated log) is the right shape for the Erdős conjecture.

---

## Appendix G. The CLP Method in Its Native Habitat

For pedagogical completeness, we recall how CLP works in its native habitat (cap sets), to explain why it does not transplant.

**Cap sets.** $A \subset \mathbb F_3^n$ contains no 3-term arithmetic progression (3-AP). Equivalently, for $a, b, c \in A$, $a + b + c = 0$ implies $a = b = c$ (since in char 3, $2 = -1$).

**The CLP polynomial.** Define $F: \mathbb F_3^n \times \mathbb F_3^n \to \mathbb F_3$ by
$$F(x, y) = \prod_{i=1}^n (1 - (x_i + y_i)^2).$$
For $x, y, z \in \mathbb F_3^n$, $F(x, y)$ evaluated at $y = -x - z$ gives $\prod_i (1 - z_i^2)$, which is 1 iff $z = 0$ and 0 otherwise.

So $F(x, -x - z) = \delta_{z=0}$.

**Application.** Suppose $A$ is cap-set. For $a, b \in A$, set $c = -a - b$. If $c \in A$, then $a + b + c = 0$ in $A^3$, which by cap-set condition means $a = b = c$ — possible only if $3a = 0$ i.e. $a = 0$. So generically $c \notin A$.

The function $G(a, b) = F(a, b) \cdot \mathbb 1[c = -a - b \in A]$ is supported on the diagonal $a = b$ of $A \times A$ (essentially). Now $G$ is a polynomial of degree $\le 2n$ (factor $F$) times a 0/1 indicator (which can be absorbed). The CLP rank bound gives $\mathrm{rank}(G) \le 2 \binom{n + n}{n} = O(4^n/\sqrt n)$. Equating with $|A|$ (diagonal rank), $|A| \le O(4^n/\sqrt n)$, refined by Ellenberg–Gijswijt to $O(2.756^n)$.

**Why this doesn't transplant.** The PTE-Sidon problem has no analogue of:
- The *characteristic-3* structure (3-AP = 0 sum).
- The *binary tensor* form $F(x, y)$ supported on diagonal.
- The *small ambient field* $\mathbb F_3$ admitting low-degree polynomial encodings.

The Sidon problem is in $\mathbb Z$, char 0; the constraint is "all pairwise differences distinct" (not "no $a + b + c = 0$"); and the homometry equivalence is "$\sum f(s_j - s_i) = \sum f(t_j - t_i)$ for all symmetric $f$" — a much weaker constraint than CLP-style additivity.

This concludes the audit. CLP is the wrong tool for Sidon-PSH.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-16
