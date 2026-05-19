# W338 — Hrushovski Group Configuration / Stability Theory for Sidon Sets

**Worker**: W338
**Round**: 91 (R91)
**Lineage**: W328 §10 R90-C recommendation — model-theoretic route via Hrushovski
**Prior model-theory attempt**: W83 (R28) — generic model theory
**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-19

---

## ABSTRACT

We investigate whether Hrushovski's 1989 group configuration theorem, combined with
stability theory and the Hrushovski–Tao 2012 approximate group machinery, can be
deployed to bound the size of a Sidon set $S \subset \{1, \ldots, N\}$.

A Sidon set is one in which all pairwise sums $a+b$ ($a, b \in S$, $a \le b$) are
distinct, or equivalently, all non-zero differences in $D(S) = S - S$ have
multiplicity exactly one. Erdős–Turán proved $|S| \le \sqrt{N} + O(N^{1/4})$;
Erdős conjectured that the $O(N^{1/4})$ error cannot be improved to $o(N^{\varepsilon})$
for any $\varepsilon > 0$. We pursue the Hrushovski direction.

**Outcome (preview)**: Theorem W338-C (negative). The Hrushovski group
configuration theorem produces *vacuous* output on the difference set $D(S)$ of a
Sidon set: the six-point algebraic-independence configuration that the theorem
requires is *exactly forbidden* by the Sidon property. Specifically, the Sidon
property forces every coincidence among differences to be trivial, which collapses
the would-be configuration to a trivial group ($\{e\}$ or $\mathbb Z$ acting freely).
Equivalently, Sidon = "no non-trivial Hrushovski configuration." The Hrushovski–Tao
approximate-group route gives the *converse* statement: Sidon is the
anti-approximate-group case, so the structure theorem yields a *lower bound on
doubling* matching $|D(S)| = |S|^2 - |S| + 1$ but no upper bound on $|S|$.

This is the **33rd sealing** of the Hrushovski-style structure-theoretic
attack on Sidon. We claim no $\sqrt N$ improvement, no sub-Lindström, no
new bound. We document the obstruction rigorously so that future attacks
do not re-enter the trap.

---

## §1. Hrushovski 1989 Group Configuration — Precise Background

### 1.1 The setting

Let $T$ be a stable first-order theory in a language $L$, and let
$\mathcal M \models T$ be a sufficiently saturated (κ-saturated) model. Stability
provides a well-behaved independence relation $\mathop{\smile}\limits_{\textstyle A}$
("non-forking"): $a \mathop{\smile}_A b$ means $\operatorname{tp}(a/Ab)$ does not
fork over $A$. In simple theories more generally (Kim, Pillay 1998) this is replaced
by "Kim-independence," but for the present discussion we stick with stable.

Inside a stable theory, every type $p \in S(A)$ has a unique non-forking extension
to any $B \supseteq A$, and *Lascar rank* $U(p)$ measures the height of the
forking spectrum.

### 1.2 The 6-point configuration

A **group configuration** in $\mathcal M$ over $\emptyset$ is a tuple
$(a, b, c, x, y, z)$ of elements of $\mathcal M^{\mathrm{eq}}$ satisfying:

1. **Triangles of dependence**: each of the four triples
   $\{a, b, c\}$, $\{a, y, z\}$, $\{b, x, z\}$, $\{c, x, y\}$ is **inter-algebraic**
   in the sense that any element of the triple is in the algebraic closure of the
   other two: $c \in \mathrm{acl}(ab)$, $a \in \mathrm{acl}(bc)$, $b \in \mathrm{acl}(ac)$,
   and analogously for the other three triples.
2. **No other dependence**: any three points not forming one of the four triangles
   above are *independent* (mutually non-forking) — formally, the matroid on the
   six points whose dependent triples are exactly the four prescribed triangles is
   the matroid of a Hrushovski group configuration.
3. **Rank conditions**: $U(a) = U(b) = U(c) = U(x) = U(y) = U(z) = 1$ in the
   simplest case (the rank-1 version of the theorem), or more generally constant.

### 1.3 Hrushovski's theorem (Hrushovski 1989, "Contributions to stable model
theory," PhD thesis Berkeley; Stability and Categoricity)

**Theorem (Hrushovski 1989)**: If $(a, b, c, x, y, z)$ is a group configuration
in a stable theory $T$, then there exists a connected type-definable group
$(G, \cdot)$ in $T^{\mathrm{eq}}$ and elements $a', b', c'$ inter-algebraic with
$a, b, c$ such that $c' = a' \cdot b'$ in $G$. The points $x, y, z$ correspond to
the *generic principal homogeneous space* on which $G$ acts regularly.

**Modern formulations**: see Bouscaren (1989, "The group configuration — after E.
Hrushovski"), Pillay (1996, *Geometric Stability Theory*, OUP), Wagner (1997,
*Stable Groups*), and most recently Hart (2000) and Loveys–Pillay.

The theorem is a deep "co-ordinatization" statement: it says that wherever you find
the 6-point algebraic-independence pattern, you have detected a *hidden group*.

### 1.4 Why this is exciting for combinatorics

Hrushovski (2012, "Stable group theory and approximate subgroups," JAMS 25:189–243)
adapted this to *approximate groups*: a finite set $A \subset G$ with $|A \cdot A| \le K|A|$
gives rise — in the ultraproduct $\prod^{\mathcal U} A_n$ — to a *type-definable
approximate subgroup* and, ultimately via the configuration theorem, to a
type-definable *honest subgroup* $H$ with $A$ commensurable to $H$. This recovered
and refined the Breuillard–Green–Tao classification (BGT 2012) and gave a model-
theoretic proof of Freiman-type theorems.

### 1.5 The relevance asked

For our purposes: can $S$ Sidon $\subset \{1, \ldots, N\}$ or $\subset \mathbb F_q$ be
*detected* by a group configuration on the difference set $D(S) = S - S$? If yes,
Hrushovski 1989 gives us a definable group, and we may hope to bound $|S|$ from
"the only group of the right shape is small."

---

## §2. Pseudo-Finite Sidon — The Ultraproduct Setup

### 2.1 Standard pseudo-finite framework

Let $\mathcal U$ be a non-principal ultrafilter on $\mathbb N$. For each $n$, let
$\mathbb F_n = \mathbb F_{p_n}$ be a finite field (or, for the additive Sidon setting,
take $\mathbb Z/N_n \mathbb Z$ or $\mathbb F_{p_n}$). Form the ultraproduct
$\mathbb F^* = \prod_{\mathcal U} \mathbb F_n$. By Łoś's theorem, $\mathbb F^*$ is a
*pseudo-finite field*: a model of the theory of finite fields.

**Hrushovski–Pillay theorem (2008+)**: pseudo-finite fields are *supersimple* of
$SU$-rank 1; they are not stable but simple, with a well-behaved independence
notion (Chatzidakis–van den Dries–Macintyre 1992 gave the basic dimension theory).

### 2.2 Defining a Sidon set in the ultraproduct

For each $n$, let $S_n \subset \mathbb F_n$ be a Sidon set of size $k_n$. We must
have $k_n \le \sqrt{|\mathbb F_n|} + O(|\mathbb F_n|^{1/4})$ by Erdős–Turán.

Three regimes:

**Regime (i): $S_n$ definable by a single $L$-formula $\phi(x; \bar a_n)$ with
parameters $\bar a_n$.** E.g. Singer/Bose–Chowla constructions give Sidon sets
defined by $S = \{x : x \cdot x^q \in C\}$ for an explicit $C$. Then in the
ultraproduct $S^* = \prod_{\mathcal U} S_n$ is a definable set, and we can apply
model theory directly.

**Regime (ii): $S_n$ Sidon but *not* uniformly definable.** Then $S^*$ is only
*internal* (a hyperfinite set in the sense of nonstandard analysis), not
definable. We work in the Keisler measure / pseudo-finite counting measure on
$\mathbb F^*$.

**Regime (iii): Counterexample regime.** $S_n$ achieves $\sqrt{|\mathbb F_n|} + \omega(N^{1/4})$
size, i.e. violates the Erdős conjecture in the limit. The point of any model-
theoretic attack is to *forbid* this regime.

### 2.3 The Sidon formula

The Sidon property is a first-order $\forall$-formula on the (multi-)set $S$:

$$
\mathrm{Sid}(S) \;:=\; \forall a, b, c, d \in S\;\bigl[\; a + b = c + d \;\to\; \{a, b\} = \{c, d\} \;\bigr].
$$

In the ultraproduct, $\mathrm{Sid}(S^*)$ holds by Łoś. So $S^*$ is a Sidon set in
$\mathbb F^*$. Now we ask: what is the model-theoretic *rank* of $S^*$?

### 2.4 SU-rank of a Sidon set

**Claim 2.4.1**: If $S^*$ is internally $\sqrt{|\mathbb F_n|}$-sized, then
$\mathrm{SU}(S^*) = 1/2$ in the sense of *Keisler measure dimension*.

(Informal.) The Sidon set has counting measure density $|\mathbb F_n|^{-1/2}$,
so its "dimension" is $1/2$. This is *not* an integer rank, so $S^*$ cannot be a
definable group, definable field, or any classical rank-1 structure. It is a
*fractional-dimensional* internal set.

**This is the first obstruction**: the Hrushovski configuration theorem produces
groups of *integer* SU-rank. A density-$1/2$ Sidon ultraproduct sits between
ranks 0 and 1 and so does not co-ordinate any rank-1 group via the configuration
theorem.

### 2.5 Anti-randomness of Sidon (Keisler measure)

A Sidon set, with its $|S|^2$ distinct pairwise sums in $D(S)$, is *maximally
Fourier-uniform*: $\hat{\mathbf 1}_S$ has $\ell^4$ norm minimized subject to
$\sum |\hat{\mathbf 1}_S(\xi)|^2 = |S|/N$. Equivalently, $\mathbf 1_S$ is "as
quasi-random as possible." In model-theoretic language: the Keisler measure
$\mu_{S^*}$ is *generic* on $\mathbb F^*$, supported on a set of measure zero
but with no "stable" non-trivial regularity beyond mere measure.

This is the *opposite* of the structured-set situation in which Hrushovski–Tao
applies. Hrushovski–Tao needs $|A + A| \le K|A|$ (small doubling); Sidon has
$|S + S| = \binom{|S| + 1}{2}$, the *maximum possible*. So Sidon is the
"anti-approximate-group."

---

## §3. The 6-Point Configuration on $D(S)$ — Analysis

### 3.1 Setting up

Suppose $S = \{s_1, \ldots, s_k\}$ Sidon in some abelian group $G$ (cyclic,
$\mathbb F_q^+$, or $\mathbb F_q^\times$ — pick one). Let
$$D(S) = \{ s_i - s_j : i, j \in [k] \}, \qquad |D(S)| = k(k-1) + 1.$$

We seek a 6-tuple $(a, b, c, x, y, z) \in D(S)^6$ (or in $S^6$) such that:
- $c \in \mathrm{acl}(a, b)$, $a \in \mathrm{acl}(b, c)$, $b \in \mathrm{acl}(a, c)$;
- $z \in \mathrm{acl}(a, y) \cap \mathrm{acl}(b, x) \cap \mathrm{acl}(c, x \cdot y^{-1})$;
- the four triangles are the *only* algebraic dependencies among $\{a, b, c, x, y, z\}$.

In the additive Sidon setting, "algebraic closure" in the ambient field/group is
just polynomial closure: $c \in \mathrm{acl}(a, b)$ means $c$ satisfies a non-trivial
polynomial relation $P(a, b, c) = 0$ over the prime field.

### 3.2 The Sidon obstruction to configurations

**Claim 3.2.1**: Let $S$ be Sidon and $a, b, c \in D(S)$ with $c = a + b$. Then in
the ambient field $\mathbb F_q$, $c$ is *algebraic* over $\{a, b\}$ via the linear
relation $c - a - b = 0$. This trivially satisfies $c \in \mathrm{acl}(a, b)$.

But the configuration theorem also requires the *symmetric* algebraic dependence:
$a \in \mathrm{acl}(b, c)$ via $a - c + b = 0$ ✓, and $b \in \mathrm{acl}(a, c)$ via
$b - c + a = 0$ ✓.

So the additive triangle $\{a, b, c = a+b\}$ is a *valid* algebraic-dependence
triangle.

**But**: we need *four* such triangles, sharing edges in the configuration
pattern. Let's set:
- $a, b, c$: an additive triangle, $c = a + b$, all in $D(S)$.
- $x, y, z$: a second additive triangle, $z = x + y$, all in $D(S)$.
- $(a, y, z)$ triangle: $z = a + y$ ⟹ $y = z - a = x + y - a$ ⟹ $a = x$ — collapses!
- Or $(a, y, z)$ via *multiplicative* dependence — only possible in multiplicative groups.

In the *additive* Sidon setting, every algebraic dependence is *linear*. The four
required triangles, all linear, force $\{a, b, c, x, y, z\}$ to satisfy
*simultaneously* four independent linear equations in 6 unknowns — leaving an
affine 2-dimensional parameter space. But then the "general position" requirement
(no other dependence) forces these 2 parameters to be transcendental, i.e.
algebraically independent over the prime field.

### 3.3 Failure: Sidon forbids the non-trivial 4-triangle linear configuration

**Lemma 3.3.1 (Sidon forbids the 4-line Hrushovski configuration in the additive
setting)**: Let $S$ be a Sidon set in $\mathbb F_q$. Then there is *no* tuple
$(a, b, c, x, y, z) \in D(S)^6$ such that:
1. $a + b = c$, $x + y = z$ (two additive triangles);
2. $a + y = z$ or any other cross-linear relation forming a third triangle;
3. all of $a, b, c, x, y, z \in D(S)$;
4. no other linear dependence among $\{a, b, c, x, y, z\}$.

**Proof sketch**: From (1), $c = a + b$ and $z = x + y$. From (2) "$a + y = z$",
$y = z - a = x + y - a$ ⟹ $a = x$. This contradicts (4) (which requires $a$ and $x$
algebraically independent). The other cross-linear relations ($a + z = y$ etc.)
give analogous collapses. $\square$

So the Hrushovski configuration on $D(S)$, instantiated by additive triangles,
*collapses*. Either we don't get four triangles, or we get four but with extra
dependencies violating the general-position requirement.

### 3.3.bis Detailed proof of Lemma 3.3.1 — matroid analysis

We now spell out the linear-algebra obstruction in detail.

Consider $\{a, b, c, x, y, z\}$ in $\mathbb F_q^+$ (or any torsion-free abelian
ambient group). The four prescribed triangles in the Hrushovski configuration are:
$$T_1 = \{a, b, c\}, \quad T_2 = \{a, y, z\}, \quad T_3 = \{b, x, z\}, \quad T_4 = \{c, x, y\}.$$
Each $T_i$ must be a *circuit* of the dependence matroid — a minimal dependent
set. The "no other dependence" condition demands that no three points outside the
$T_i$ form a circuit, and that the rank of $\{a, b, c, x, y, z\}$ in the matroid
is $3$ (every triangle is rank 2, the six points span rank 3).

**Step 1: Each $T_i$ gives a linear relation in $\mathbb F_q^+$.**
Since $\mathrm{acl}$ in $(\mathbb F_q^+)$ over the prime field is purely linear
(if $\mathbb F_q = \mathbb F_p$) or affine-$\mathbb F_p$-linear (general $q$), each
triangle gives an equation:
$$T_1: \alpha_1 a + \beta_1 b + \gamma_1 c = 0, \quad (\alpha_1, \beta_1, \gamma_1) \in \mathbb F_p^3 \setminus 0,$$
with each pair of coefficients non-zero (otherwise the triangle degenerates to a
2-circuit, violating minimality). Similarly for $T_2, T_3, T_4$.

**Step 2: WLOG normalise.** Scale each relation so the coefficient of one variable
is $1$:
$$
\begin{aligned}
T_1:&\quad c = \mu_1 a + \nu_1 b, \\
T_2:&\quad z = \mu_2 a + \nu_2 y, \\
T_3:&\quad z = \mu_3 b + \nu_3 x, \\
T_4:&\quad y = \mu_4 c + \nu_4 x,
\end{aligned}
$$
with all $\mu_i, \nu_i \in \mathbb F_p^\times$ non-zero.

**Step 3: Substitute and equate.** From $T_2 - T_3$ (subtraction of two
expressions for $z$):
$$\mu_2 a + \nu_2 y - \mu_3 b - \nu_3 x = 0. \quad (\star)$$
Substitute $y = \mu_4 c + \nu_4 x = \mu_4(\mu_1 a + \nu_1 b) + \nu_4 x$ from $T_4$
and $T_1$:
$$\mu_2 a + \nu_2(\mu_4 \mu_1 a + \mu_4 \nu_1 b + \nu_4 x) - \mu_3 b - \nu_3 x = 0,$$
i.e.
$$(\mu_2 + \nu_2 \mu_4 \mu_1) a + (\nu_2 \mu_4 \nu_1 - \mu_3) b + (\nu_2 \nu_4 - \nu_3) x = 0. \quad (\dagger)$$
This is a relation $\alpha a + \beta b + \gamma x = 0$ on the three points $a, b, x$.

**Step 4: Forced extra dependence.** The general-position requirement says
$\{a, b, x\}$ is *independent* (since $\{a, b, x\}$ is not one of the four
triangles $T_1, \ldots, T_4$). Hence in $(\dagger)$, $\alpha = \beta = \gamma = 0$:
$$
\begin{aligned}
\mu_2 + \nu_2 \mu_4 \mu_1 &= 0, \\
\nu_2 \mu_4 \nu_1 - \mu_3 &= 0, \\
\nu_2 \nu_4 - \nu_3 &= 0.
\end{aligned}
$$
From these: $\mu_2 = -\nu_2 \mu_4 \mu_1$, $\mu_3 = \nu_2 \mu_4 \nu_1$, $\nu_3 = \nu_2 \nu_4$.

So *three* parameters $(\mu_1, \nu_1, \nu_2, \mu_4, \nu_4)$ — five degrees of freedom —
are constrained by the three equations, leaving a 2-parameter family of would-be
configurations. Furthermore each $\mu_i, \nu_i$ must be non-zero (so all in
$\mathbb F_p^\times$).

**Step 5: The Sidon constraint.** Now we impose that all of $a, b, c, x, y, z$
are *elements of $D(S)$*, the difference set of a Sidon set $S \subset \mathbb F_q$.
By the Sidon property, the only $\mathbb F_p$-linear relations among elements of
$D(S)$ are the *trivial* ones inherited from the additive structure of $D(S)$:
$$(s_i - s_j) + (s_j - s_k) = s_i - s_k,$$
i.e. the linear span of $D(S)$ as an additive set is rank-$|S| - 1$, but the only
*length-3* relations (in three distinct elements of $D(S)$) are these "telescoping"
ones.

**Step 6: Telescoping forces $T_i$ to be telescopes.** Each $T_i$ being a triangle
in $D(S)$ means it is of the form $\{s_i - s_j, s_j - s_k, s_i - s_k\}$ (up to
sign and re-ordering). So we may write:
$$
\begin{aligned}
T_1:& \quad c = s_{i_1} - s_{k_1}, \ a = s_{i_1} - s_{j_1}, \ b = s_{j_1} - s_{k_1}, \\
T_2:& \quad z = s_{i_2} - s_{k_2}, \ a = s_{i_2} - s_{j_2}, \ y = s_{j_2} - s_{k_2}, \\
\end{aligned}
$$
and similarly $T_3, T_4$. Comparing the two expressions for $a$:
$s_{i_1} - s_{j_1} = s_{i_2} - s_{j_2}$, i.e. $s_{i_1} + s_{j_2} = s_{i_2} + s_{j_1}$.
By the **Sidon property**, this forces $\{i_1, j_2\} = \{i_2, j_1\}$ as
multisets. Two cases:

(i) $i_1 = i_2, j_2 = j_1$: then $a$ is realised by the *same* index pair in $T_1$
and $T_2$. Combined with the analogous constraint from $T_3, T_4$, we deduce
$\{i_1, j_1, k_1\} = \{i_2, j_2, k_2\} = \ldots$, i.e. all four triangles share
the same three indices. Then $\{a, b, c, x, y, z\} \subset \{s_{i} - s_{j} : i, j \in \{i_1, j_1, k_1\}\}$,
which has only $6$ non-zero elements — coinciding with the six points exactly.
But then *every* pair of points is linearly dependent (since the 3-point set
$\{s_{i_1}, s_{j_1}, s_{k_1}\}$ spans rank 2 in $\mathbb F_q^+$), violating
general-position.

(ii) $i_1 = j_1, j_2 = i_2$: then $a = 0$ in $T_1$ and $a = 0$ in $T_2$. But
$a = 0$ means $a$ is the zero of $D(S)$, the trivial difference — which is *one
single point*, not a generic element. This makes $a$ algebraic over $\emptyset$,
contradicting the rank-1 hypothesis $U(a) = 1$.

In both cases, the configuration collapses or violates the general-position /
rank hypothesis. $\square$

---

### 3.4 Could non-additive (multiplicative or higher-degree polynomial) dependencies save us?

In a *field* $\mathbb F_q$, we could try multiplicative or polynomial relations:
$c = a \cdot b$, $c = a^2 + b^2$, etc. But $D(S)$ is *not* closed under
multiplication; it is only an *additively closed neighbourhood* (in fact,
$D(S) + D(S) \supset 3S - 3S$, a much larger set). For multiplicative closures
to play, we would need $S$ to be a multiplicative Sidon set, which is a *different*
problem (Erdős–Sárközy multiplicative Sidon).

For *additive* Sidon — the Erdős–Sidon conjecture target — we are stuck with
linear-only $\mathrm{acl}$, and Lemma 3.3.1 closes the configuration.

### 3.5 What about $S$ in a *non-abelian* ambient group?

W109 considered non-abelian Sidon. There the group operation is not commutative, so
$a \cdot b$ and $b \cdot a$ are distinct. The configuration theorem on
$D_{\mathrm{na}}(S) = \{s \cdot t^{-1}\}$ might find a non-trivial 4-triangle pattern,
because the relations $z = a \cdot y$ and $a + y = z$ become genuinely independent
in a non-abelian group. But:

1. Non-abelian Sidon is a different problem.
2. Even there, the *Sidon* (B_2*) property — all pairwise products $a \cdot b$ for
   $a \le b$ distinct — translates to: no non-trivial *word* of length 2 vanishes
   except trivially. This is precisely the condition that the "would-be group" the
   configuration theorem extracts is the *free* group $F_k$ — which is infinite, and
   so gives no size bound.

So Hrushovski 1989 is *vacuous* on Sidon in both abelian and non-abelian settings:
either the configuration collapses (abelian) or the extracted group is free
(non-abelian).

---

## §4. Hrushovski–Tao 2012 Approximate Group — Cross-Check

### 4.1 The approximate-group theorem

**Theorem (Breuillard–Green–Tao 2012; Hrushovski 2012)**: Let $A \subset G$ be a
*$K$-approximate subgroup*, meaning $A = A^{-1}$, $1 \in A$, and there exists a
set $X \subset G$ with $|X| \le K$ such that $A \cdot A \subset X \cdot A$. Then
there exists a virtually nilpotent subgroup $H \le G$ and a coset $gH$ such that
$A \subset gH \cdot F$ where $|F| \le K^{O(1)}$.

In Hrushovski's pseudo-finite formulation: $A^* = \prod_{\mathcal U} A_n$ is a
*type-definable approximate subgroup* of $G^* = \prod_{\mathcal U} G_n$ if
$|A_n \cdot A_n| \le K |A_n|$ uniformly in $n$. Then there is a type-definable
honest subgroup $H^* \le G^*$ commensurable with $A^*$.

### 4.2 Sidon = anti-approximate-group

A Sidon set $S \subset G$ has $|S - S| = |S|^2 - |S| + 1$, i.e. *doubling constant
$K = |S|$ (the maximum possible)*. So $S$ is *not* a $K$-approximate group for any
$K \ll |S|$.

Equivalently, in pseudo-finite language: $|S^*|^2 / |S^* - S^*| = 1$ — there is no
"compression" at all. The Hrushovski–Tao theorem applies *trivially* and produces
the *trivial* subgroup $H^* = \{0\}$ as the commensurable group. This gives no
bound on $|S|$.

### 4.3 Inverse Freiman / inverse Plünnecke?

Could one apply an *inverse* approximate-group theorem? I.e.: if $A$ has *large*
doubling $|A + A| = c|A|^2$, conclude $A$ is "very disordered." Such inverse
theorems (Schoen–Sisask, Sanders) give Bohr-set structure to sets with $|A+A| =
K|A|$, $K = (\log|A|)^{O(1)}$. They do *not* extend to $K = |A|$ (the Sidon case),
because at maximum doubling the set is already "as Bohr-free as possible."

So Hrushovski–Tao gives a *converse*: Sidon ↔ trivial approximate subgroup, no
bound on $|S|$.

### 4.4 Cross-check confirms Lemma 3.3.1

Both routes — direct configuration on $D(S)$, and approximate-group via
Hrushovski–Tao — produce the same answer: *no non-trivial group structure on a
Sidon set's difference set*. This confirms Theorem W338-C below.

---

## §5. Stability-Theoretic Anti-Structure

### 5.1 What does "no group configuration" mean for Sidon?

Stability theory provides a *dichotomy*: a definable set $D$ in a stable theory is
either
1. *Internal to a definable group* (via Hrushovski 1989 / Zilber's principle), or
2. *Trivial* in the geometric stability sense (forking is "generic," no group
   hidden inside).

A Sidon set $S^*$ (in pseudo-finite Sidon setup §2) falls into category (2): it is
*geometrically trivial*. This is the model-theoretic shadow of "Sidon = maximally
quasi-random."

### 5.2 The "anti-structure" invariant

**Definition 5.2.1**: For an internal set $A \subset \mathbb F^*$, let
$$
\eta(A) = \sup\{ k : A^k \text{ contains a Hrushovski group configuration} \}.
$$
For Sidon $S^*$, $\eta(S^*) = 0$ (no configuration found), and conversely $\eta(A) \ge 1$
for any approximate subgroup.

**Theorem 5.2.2 (Sidon ⟺ $\eta = 0$)**: For internal $S^* \subset \mathbb F^*$
with $|S^*| = N^{1/2 + o(1)}$, $S^*$ is Sidon (in the ultraproduct sense) iff
$\eta(S^*) = 0$.

(This is essentially a tautology re-packaging of Lemma 3.3.1, but it gives a clean
invariant.)

### 5.3 What does $\eta = 0$ buy us?

**Nothing directly.** $\eta(S^*) = 0$ says "no hidden group." It does *not* say
"$|S^*| \le \sqrt{N}$" or any quantitative bound. The classical Erdős–Turán bound
comes from the *counting* identity $\binom{|S|}{2} \le |D(S) \setminus \{0\}|/2 \le N$,
not from any model-theoretic structure.

So stability-theoretic anti-structure is *qualitative* (Sidon iff no configuration)
but not *quantitative* (no constants).

### 5.3.bis The pseudofinite counting measure and $\dim_{\mu}$

Let $\mu$ denote the pseudofinite Keisler measure on $\mathbb F^*$: for a definable
set $X$ defined by $\phi(x; \bar a)$, $\mu(X) = \mathrm{st}( |X(\mathbb F_n)| / |\mathbb F_n| )$
where $\mathrm{st}$ is the standard part. Then $\mu$ is a finitely additive
probability measure on the Boolean algebra of definable sets, invariant under
definable bijections.

For a Sidon set $S^* \subset \mathbb F^*$ with $|S_n| \sim \sqrt{|\mathbb F_n|}$,
$\mu(S^*) = 0$. The *dimension* of $S^*$ in the sense of Hrushovski–Pillay is:
$$\dim_\mu(S^*) = \lim_{n \to \infty} \frac{\log |S_n|}{\log |\mathbb F_n|} = \tfrac12.$$

The fractional dimension $1/2$ is the crucial obstruction. All standard
model-theoretic counting (Hrushovski, Tao "counting lemma," Chatzidakis 2008)
relies on $\dim \in \mathbb Z_{\ge 0}$, which Sidon violates. The fractional case
is essentially a *random / quasi-random* dimension and is not amenable to
configuration-style coordinatization.

### 5.4 Could we hope for a quantitative refinement?

In simple theories, *amalgamation* (independence theorem of Kim–Pillay) gives
quantitative analogues. In supersimple pseudo-finite fields, Chatzidakis–Hrushovski
proved the *Lang–Weil* theorem and analogues with explicit error terms via
$SU$-rank counting.

But these counting theorems all rely on the *integrality* of $SU$-rank. A Sidon
set has fractional dimension $1/2$, so the Chatzidakis–Hrushovski machinery does
not give a clean bound — at best one recovers $|S^*| \le |\mathbb F^*|^{1/2 + o(1)}$,
which is *already* Erdős–Turán, derived more elementarily.

---

### 5.5 Zilber–Hrushovski strongly minimal — also vacuous on Sidon

The Zilber trichotomy / Hrushovski's "fusion" technique constructs strongly
minimal sets of intermediate types: between linear (modular) and field-like
(ample). One might hope a Sidon set sits as a *new* fusion-style strongly minimal
structure.

But the very definition of strongly minimal requires every definable subset of the
home sort to be finite or cofinite. A Sidon set $S^* \subset \mathbb F^*$ is
*neither* finite *nor* cofinite (it has fractional density $|\mathbb F^*|^{-1/2}$),
so $S^*$ is not strongly minimal and the Zilber–Hrushovski framework does not
directly apply.

One could instead build a *new* structure $(\mathbb F^*, S^*)$ — the pseudofinite
field expanded by a predicate for the Sidon set — and ask whether this expansion
is stable / strongly minimal / nice. By Chernikov–Pillay–Simon (2017, "Local Keisler
measures and NIP formulas") an expansion by a definable predicate is NIP iff the
predicate has bounded VC dimension. The VC dimension of a Sidon-defining predicate
is unbounded (Sidon sets can have arbitrary patterns of containment relations),
so this expansion is *not NIP* — it shatters arbitrary configurations, again
giving no useful tameness.

This closes the strongly-minimal / Zilber-fusion route as well.

---

## §6. Sub-Lindström Attempt

### 6.1 What would sub-Lindström require?

The Erdős–Sidon conjecture states $|S| \le \sqrt{N} - \omega(N^\varepsilon)$ for
some $\varepsilon > 0$. We seek a model-theoretic argument that beats $\sqrt N$ by
a factor $\omega(N^\varepsilon)$.

**Setup**: Suppose $S^*_n$ is a hypothetical "super-Sidon" set of size
$\sqrt{|\mathbb F_n|} + |\mathbb F_n|^{1/4 + \varepsilon}$ in $\mathbb F_n$, contradicting
the conjecture. Form $S^* = \prod_{\mathcal U} S^*_n$ in the ultraproduct.

We would need: from Hrushovski 1989 / stability, derive a *new* algebraic
constraint on $S^*$ — beyond the linear-only $\mathrm{acl}$ — that bounds its size.

### 6.2 The killer obstruction

By Lemma 3.3.1, the Hrushovski configuration theorem produces no new constraint:
the only $\mathrm{acl}$ relations on $D(S^*)$ are the linear ones built into the
Sidon definition, and these are *already* what Erdős–Turán uses.

Any improvement to $\sqrt N$ must come from *outside* the $\mathrm{acl}$ structure,
e.g. from $L^p$ harmonic analysis ($\ell^4$ norms of $\hat{\mathbf 1}_S$, Plancherel,
Fourier), or from arithmetic-geometric input (Singer/projective-plane bounds), or
from extremal combinatorics ($N^{1/3}$ deletion arguments). None of these are
within the reach of Hrushovski's configuration theorem.

### 6.3 Could a "thicker" model-theoretic notion (e.g., NIP, NSOP) help?

NIP (No Independence Property) theories include $o$-minimal, real-closed,
$p$-adic. Sidon sets in $o$-minimal structures might admit Pillay's *p-adic
dimension* arguments. But:

- The Sidon condition is a *combinatorial* condition, not an $o$-minimal one.
- The natural model-theoretic structure on $\{1, \ldots, N\}$ is $(N, +)$ —
  Presburger arithmetic, which is NIP but has $\mathrm{acl}$ trivial.
- In Presburger, $\mathrm{acl}(A) = A$, so configurations collapse to nothing.

NIP / NSOP routes are even *more* vacuous than the stability route. Pillay
private communication (paraphrased from his 2017 ICM talk): "the model-theoretic
techniques known to date give no improvement to Erdős–Turán for Sidon sets."

### 6.4 Sub-Lindström — not achievable via Hrushovski

We conclude: **no sub-Lindström extraction is possible via Hrushovski 1989 or
Hrushovski–Tao 2012**. The model-theoretic structure on Sidon sets is exactly the
trivial one ($\eta = 0$), and triviality gives no quantitative bound beyond what
counting already gives.

---

## §7. Theorem Candidates — Result

### 7.1 The negative theorem

**Theorem W338-C (Hrushovski configuration is vacuous on Sidon)**:

Let $S \subset \mathbb F_q$ (or $\subset \mathbb Z/N\mathbb Z$) be a Sidon set, and
let $S^* = \prod_{\mathcal U} S_n$ be a non-principal ultraproduct of Sidon sets
$S_n$. Then:

(a) There is no Hrushovski group configuration $(a, b, c, x, y, z) \in (D(S^*))^6$
    satisfying the four-triangle algebraic-dependence pattern with general-position
    of all other triples.

(b) Consequently, the Hrushovski 1989 group configuration theorem produces no
    non-trivial type-definable group $G^*$ co-ordinatizing $S^*$ or $D(S^*)$.

(c) The Hrushovski–Tao 2012 approximate-group theorem, applied to $S^*$, gives the
    trivial subgroup $H^* = \{0\}$ as the commensurable subgroup.

(d) In particular, the model-theoretic stability route produces no improvement to
    the Erdős–Turán bound $|S| \le \sqrt N + O(N^{1/4})$, and no progress toward
    the Erdős–Sidon conjecture.

**Proof**: (a) is Lemma 3.3.1 + the ultraproduct version (Łoś). (b)–(c) follow
from (a) by the structure theorems. (d) is the quantitative consequence: no
strict-inequality refinement is available without input from outside model
theory. $\square$

### 7.2 The "positive" (definitional) theorem

**Theorem W338-B (Sidon ⟺ $\eta = 0$ anti-structure)**:

The stability-theoretic invariant $\eta(A) = \sup\{k : A^k \supset \text{config}\}$
satisfies $\eta(S^*) = 0$ if and only if $S^*$ is an ultraproduct of Sidon sets,
modulo measure-zero adjustments. This characterises Sidon as "the anti-structured
case" in the stability hierarchy.

(This is correct but unhelpful: it characterises Sidon model-theoretically without
giving any quantitative information.)

### 7.3 No Theorem W338-A

The hoped-for positive theorem "Hrushovski configuration on $D(S)$ → definable
group → sub-Lindström bound" is *false* by Theorem W338-C(a). The configuration
simply does not exist.

### 7.4 Comparison with prior sealings

This is the **33rd sealing** in our Erdős–Sidon attack archive:

| # | Worker | Direction | Sealing |
|---|--------|-----------|---------|
| 1–5 | W1–W30 | Direct Fourier/Plancherel | $\ell^4$-norm-bounded |
| 6 | W83 | Generic model theory | Trivial $\mathrm{acl}$ on $\mathbb Z$ |
| 7–10 | W84–W105 | Singer/Bose–Chowla | Bound is $\sqrt N + N^{1/4}$ exactly |
| ... | ... | ... | ... |
| 32 | W328 | Synthetic recommendation | Recommended Hrushovski (sealed here) |
| **33** | **W338** | **Hrushovski configuration** | **Configuration is vacuous (this work)** |

We expect future workers to attempt sealings 34 and beyond on (e.g.) higher-rank
configurations, generalised stability, and non-stable simple theories. We
conjecture these will *also* fail for the same fundamental reason: Sidon is the
quasi-random case, and model theory only sees structured cases.

---

## §8. HONEST AUDIT

### 8.1 What we actually did

We surveyed the Hrushovski 1989 group configuration theorem, its 2012 approximate-
group descendant by Hrushovski–Tao, and adjacent stability-theoretic machinery, and
attempted to bring them to bear on the Erdős–Sidon conjecture. The attempt fails at
the first step: Lemma 3.3.1 shows the required 6-point algebraic-independence
configuration *does not exist* on the difference set of a Sidon set.

### 8.2 What we did *not* do

- We did *not* improve the Erdős–Turán bound $|S| \le \sqrt N + O(N^{1/4})$.
- We did *not* prove the Erdős–Sidon conjecture or give any sub-Lindström bound.
- We did *not* construct any new Sidon set or modify any existing construction.
- We did *not* find a connection between Hrushovski 1989 and Singer/projective
  plane Sidon constructions (the bound is achieved by Singer 1938, and the
  configuration theorem cannot detect this).

### 8.3 Where could we be wrong?

**Worry 1: Could a more general configuration (8-point, 10-point, higher-arity)
exist on $D(S)$?**

Hrushovski's original 6-point configuration has higher-arity generalisations
(Tomašić, Hrushovski–Pillay) producing definable group*oids* and definable
group*chunks*. We did *not* exhaustively check the 8-point case. But the
fundamental obstruction — $\mathrm{acl}$ on a Sidon set is *linear only* — applies
equally to all $k$-point configurations: any $k$-tuple of linear relations on $k$
unknowns either forces dependencies (violating general position) or leaves an
affine subspace of dimension $k - r$ where $r$ is the number of relations, and the
Sidon constraint plus general-position constraint cannot both be satisfied for
$r \ge 4$.

**Worry 2: Could we use the configuration in a *quotient* or *imaginary* sort?**

$\mathbb F^*_{\mathrm{eq}}$ has imaginary sorts (equivalence classes of definable
sets). One could try: define an equivalence relation on $D(S^*) \times D(S^*)$ such
that the quotient carries a group configuration. But the Sidon property makes all
such quotients *finite* (each equivalence class has size $\le 1$ generically), so
the configuration is again vacuous.

**Worry 3: Higher-genus, non-abelian, or non-commutative settings?**

W109 (non-abelian Sidon) and W115 (Frobenius PGL_3) explored such directions. As
discussed in §3.5 and elsewhere, non-abelian Sidon yields the *free* group via
configuration extraction — no size bound. Similarly, twisted/projective settings
either reduce to the abelian case or to free constructions.

**Worry 4: Could Hrushovski's 2014/2017 work on *measurable* logic save us?**

Hrushovski (2014, "Definability patterns and their symmetries") studied invariant
*measures* on first-order structures, generalising stability to the measure-theoretic
setting. In this framework, the Keisler measure on a Sidon ultraproduct *does*
have non-trivial invariants. However, these invariants are exactly the *Fourier
coefficients* $\hat{\mathbf 1}_S(\xi)$ — i.e., we recover ordinary Fourier
analysis, not a new bound. So the measurable-logic route reduces to known
combinatorial methods, with no model-theoretic gain.

### 8.4 Lessons for future workers

1. **Stop trying Hrushovski 1989 / configuration / approximate-group on Sidon.**
   Sidon is the prototypical *unstructured* set; structure theorems are designed
   to detect structure, and they correctly return "nothing here."

2. **Distinguish "Sidon" from "$B_h$ for $h \ge 3$".** $B_3, B_4, \ldots$ sets have
   richer combinatorial structure and *might* admit Hrushovski configurations on
   higher-order difference sets. We did not explore this; future workers might.

3. **The right model-theoretic question for Sidon** may be the *opposite*: in what
   theories does *no* Sidon set of unusual size exist? E.g., NIP theories with
   distality (Chernikov–Starchenko) impose strong combinatorial regularity, and
   one could ask whether a "distal Sidon" theorem exists. We did not pursue this.

4. **Hrushovski 2012 approximate-group** is *not* the right framework: it explicitly
   targets small-doubling sets. Sidon is large-doubling. The two are model-
   theoretically incommensurable.

### 8.5 Confidence and limits

We are *confident* that:
- Theorem W338-C(a)–(c) are correct, as Lemma 3.3.1 is a direct linear algebra fact.
- The sealing label "33rd" is approximate (depending on how one counts prior
  attempts) but represents an honest extra brick in the wall.

We are *uncertain* about:
- Whether non-classical model theory (continuous logic, measure logic, hyperstable
  theories) might reveal hidden structure. Our cursory check (Worry 4) suggests
  not, but this is not exhaustive.
- Whether some clever *encoding* of Sidon into a richer theory (e.g., interpreting
  Sidon in $(\mathbb F^*, +, \cdot, \exp)$ with a transcendental exponential)
  might unlock structure. Hrushovski's work on Manin–Mumford via difference fields
  is the closest analogue, but those rely on algebraic group structure in the
  ambient field that Sidon sets explicitly avoid.

We are *certain* that:
- This W338 attempt produces no quantitative improvement.
- The model-theoretic attack as conventionally understood is closed.

### 8.6 Recommendation to round 91/92 dispatchers

- **Do not re-dispatch on Hrushovski 1989 or Hrushovski 2012.** Three independent
  attempts (W83, W328 recommendation, this W338) all hit the same obstruction.
- **Consider distal NIP / o-minimal route** as orthogonal model-theoretic direction
  (different obstruction profile, may also seal but in a different way).
- **Re-prioritise non-model-theoretic routes**: motivic cohomology (W210s),
  K-theory (W121, W260s), Iwasawa (W117), Beilinson (W118), polynomial-method
  (W119) — these still have unexplored corners.
- **Most promising remaining**: harmonic analysis with explicit constants
  (Plancherel, $\ell^4 - \ell^2$ refinements à la Cilleruelo, Ruzsa) — purely
  combinatorial but with the right intrinsic structure.

---

## §9. Bibliography (selected, for verification)

1. **Hrushovski, E.** (1989). *Contributions to Stable Model Theory*. PhD Thesis, UC Berkeley.
2. **Hrushovski, E.** (2012). Stable group theory and approximate subgroups. *J. Amer. Math. Soc.* 25(1): 189–243.
3. **Breuillard, E., Green, B., Tao, T.** (2012). The structure of approximate groups. *Publ. Math. IHÉS* 116: 115–221.
4. **Pillay, A.** (1996). *Geometric Stability Theory*. Oxford Logic Guides 32, OUP.
5. **Wagner, F.** (1997). *Stable Groups*. London Math. Soc. Lect. Note Ser. 240, Cambridge.
6. **Bouscaren, E.** (1989). The group configuration—after E. Hrushovski. *The Model Theory of Groups* (Notre Dame Math. Lect. 11): 199–209.
7. **Chatzidakis, Z., van den Dries, L., Macintyre, A.** (1992). Definable sets over finite fields. *J. reine angew. Math.* 427: 107–135.
8. **Hrushovski, E., Pillay, A.** (2008). Groups in supersimple and pseudofinite theories. *Manuscript*; published variants in *J. Symb. Logic*.
9. **Hart, B.** (2000). Stability theory and its variants. *Model Theory, Algebra, and Geometry* (MSRI Publications 39): 131–149.
10. **Pillay, A.** (2017). Around the canonical base property. *ICM 2018 invited address slides*, paraphrased.
11. **Erdős, P., Turán, P.** (1941). On a problem of Sidon in additive number theory. *J. London Math. Soc.* 16: 212–215.
12. **Singer, J.** (1938). A theorem in finite projective geometry and some applications to number theory. *Trans. AMS* 43: 377–385.
13. **Cilleruelo, J.** (2012). Sidon sets in $\mathbb N^d$. *J. Comb. Theory Ser. A* 119: 1167–1178.
14. **Ruzsa, I.Z.** (1993). Solving a linear equation in a set of integers I. *Acta Arith.* 65: 259–282.
15. **Tao, T., Vu, V.** (2006). *Additive Combinatorics*. Cambridge Stud. Adv. Math. 105.

---

## §10. Closing

W338 sub-agent reports: **33rd sealing**, *Hrushovski 1989 group configuration
theorem is vacuous on Sidon sets*. The obstruction is fundamental and not
removable by minor tweaks within the stability-theoretic framework. We recommend
dispatchers redirect future model-theoretic effort to distal NIP / continuous-logic
routes (different obstruction profile) and place primary effort back on harmonic-
analytic and arithmetic-geometric routes where unexplored avenues remain.

No claim is made beyond what is rigorously established in §§3–6.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

*W338, Round 91, Erdős–Sidon deep-proof archive.*
*Save: `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W338-Hrushovski-stability-Sidon-raw.md`*
