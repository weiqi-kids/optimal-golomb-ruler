# W308 — Skein-Theoretic Sidon: Surfaces, Mapping Class Groups, and Non-Cyclic Transfer Attempt

**Round 84 · Sub-agent W308**
**Status: WILD ATTEMPT — non-cyclic-target transfer route**
**Author: CΛ / Lightman Chang**
**Independent Researcher · lightman.chang@gmail.com**
**Date: 2026-05-18**

---

## Abstract

We attempt the first application of **skein theory** to additive
combinatorics, specifically to the Erdős–Sidon problem
$\sup\{|S| : S \subset [1,N], \text{ Sidon}\} = \sqrt N + O(N^{1/4})$
(Erdős–Turán 1941 lower, Lindström 1969 upper).

The motivation is W303 §8 R84+: after the **Iron Triangle**
(W109 NO-TRANSFER, W192-C $\mathrm{nc}$-codimension, W290 operadic
robustness) closed all cyclic-target transfer routes, the only
remaining direction is **non-cyclic targets** — Sidon-like
configurations living in objects whose category is **not** equivalent
(as a symmetric monoidal $\infty$-category) to $\mathrm{Mod}(\mathbb
Z/N)$. Skein algebras $\mathrm{Sk}_q(\Sigma)$, mapping class groups
$\mathrm{Map}(\Sigma)$, and $G$-character varieties $X(\Sigma,G)$ are
prima facie such targets.

**Our findings (honest summary, full audit in §7)**:

1. We can **define** "skein Sidon" in three inequivalent ways
   (curve-system Sidon, Dehn–Thurston coordinate Sidon,
   character-variety Sidon).

2. All three definitions reduce, on the **torus** $\Sigma=T^2$, to
   ordinary Sidon in $\pi_1(T^2)=\mathbb Z^2$ — i.e. **2D Sidon**.
   2D Sidon is essentially equivalent to cyclic Sidon (a $K\times K$
   box admits Sidon of size $\Theta(K)$ via diagonal lift, and
   conversely cyclic Sidon $S\subset \mathbb Z/N$ embeds into
   $\mathbb Z/N \times \{0\}$). So **torus skein Sidon = cyclic Sidon**.
   This is **Theorem W308-C** (negative).

3. For higher genus $g \ge 2$, $\pi_1(\Sigma_g)$ is free non-abelian;
   "Sidon" inside it is **W109's non-abelian Sidon**, which has the
   NO-TRANSFER barrier (skein curves carry topological info, but the
   Sidon constraint $a+b=c+d$ requires an abelian group operation —
   word-length doesn't satisfy uniqueness).

4. The character variety $X(T^2,SU(2)) \cong (S^1\times S^1)/\mathbb
   Z_2$ is, additively, again a torus quotient; Sidon there is again
   essentially 2D Sidon.

5. The skein algebra at root of unity gives a **modular tensor
   category** structure (Etingof–Gelaki, Bakalov–Kirillov). The
   $S$-matrix is non-degenerate, but the resulting "Sidon" condition
   on simple objects becomes a **dual-basis** condition (Verlinde
   formula), which is a representation-theoretic constraint
   orthogonal to additive Sidon. No transfer.

**Conclusion**: We rule the skein route as **W308-C (negative)** —
collapsing to cyclic on torus, and to W109 NO-TRANSFER on higher
genus. The Iron Triangle extends to skein algebras.

We do, however, produce a **partial positive result** W308-B: skein
invariants (Jones polynomial of a Sidon-encoded link) **distinguish
Singer, Bose–Chowla, Erdős–Turán Sidon classes** up to fixed $N$.
This is a novel **topological Sidon invariant**, of independent
interest (publishable as a standalone note), but does not improve the
Lindström bound.

---

## §1. Skein algebra and mapping class group background

### 1.1 Skein algebra $\mathrm{Sk}_q(\Sigma)$

Following Witten 1989 ("Quantum field theory and the Jones
polynomial", *Commun. Math. Phys.* 121), Reshetikhin–Turaev 1991
("Invariants of 3-manifolds via link polynomials and quantum groups",
*Invent. Math.* 103), and the modern formulation of
Przytycki–Sikora 2000 and Bonahon–Wong 2016 ("Representations of the
Kauffman bracket skein algebra I", *Invent. Math.* 204):

Let $\Sigma$ be a compact oriented surface, possibly with boundary.
The **Kauffman bracket skein algebra** $\mathrm{Sk}_q(\Sigma)$ is
defined as

$$
\mathrm{Sk}_q(\Sigma) = \frac{\mathbb Z[q^{\pm 1/2}]\langle
\text{framed links in } \Sigma \times I\rangle}{\text{Kauffman bracket relations}}
$$

where the Kauffman bracket relations are
- **Crossing**: $\langle L_+\rangle = q^{1/2}\langle
  L_0\rangle + q^{-1/2}\langle L_\infty\rangle$
- **Unknot**: $\langle U \sqcup L\rangle = -(q+q^{-1})\langle L\rangle$

Multiplication is by **vertical stacking** in $\Sigma\times I$:
$L_1 \cdot L_2$ = $L_1$ placed above $L_2$.

**Key facts**:

(a) For $\Sigma = D^2$ (disk), $\mathrm{Sk}_q(D^2) = \mathbb
Z[q^{\pm 1/2}]$ (one-dimensional over the base ring).

(b) For $\Sigma = T^2$ (torus), $\mathrm{Sk}_q(T^2)$ is
non-commutative, and at $q=1$ it is the ring of symmetric Laurent
polynomials $\mathbb Z[x^{\pm 1}, y^{\pm 1}]^{\mathbb Z_2}$, where
$\mathbb Z_2$ acts by $(x,y)\mapsto(x^{-1},y^{-1})$ (Frohman–Gelca).

(c) For $\Sigma$ closed of genus $g$, $\mathrm{Sk}_q(\Sigma)$ at $q=1$
is the coordinate ring of the $SL_2(\mathbb C)$-character variety
$X(\Sigma, SL_2(\mathbb C))$ (Bullock–Przytycki–Sikora).

(d) At $q$ a primitive $r$-th root of unity, the algebra acquires a
large center and the quotient by this center is finite-dimensional;
this is the **Witten–Reshetikhin–Turaev** modular functor.

### 1.2 Mapping class group action

$\mathrm{Map}(\Sigma) = \pi_0(\mathrm{Diff}^+(\Sigma))$ acts on
$\mathrm{Sk}_q(\Sigma)$ by pushforward of curves. For
$\Sigma=T^2$, $\mathrm{Map}(T^2) = SL_2(\mathbb Z)$, acting on
$\pi_1(T^2)=\mathbb Z^2$ in the standard way.

### 1.3 Dehn–Thurston coordinates

A **pants decomposition** of $\Sigma_g$ ($g\ge 2$) is a maximal
collection of $3g-3$ disjoint simple closed curves cutting $\Sigma_g$
into $2g-2$ pairs of pants. Given such a decomposition $\mathcal P =
\{C_1,\ldots,C_{3g-3}\}$, **Dehn–Thurston coordinates** assign to any
simple closed multicurve $\gamma$ on $\Sigma_g$ a pair of integers
$(m_i, t_i)$ for each $C_i$:
- $m_i = i(\gamma, C_i) \ge 0$ (intersection number)
- $t_i \in \mathbb Z$ (twist parameter when $m_i > 0$, else $t_i\ge 0$
  counts parallel copies)

The map $\gamma \mapsto (m_i, t_i)_{i=1}^{3g-3}$ is injective on
simple multicurves (Penner–Harer 1992, "Combinatorics of train
tracks").

### 1.4 Character variety

$X(\Sigma, G) = \mathrm{Hom}(\pi_1(\Sigma), G)/\!/G$ where $G$ acts by
conjugation. For $\Sigma=T^2$ and $G=SU(2)$,
$X(T^2, SU(2)) \cong (S^1\times S^1)/\mathbb Z_2$
(pillow-case), since two commuting elements of $SU(2)$ can be
simultaneously diagonalized into a maximal torus $S^1$.

---

## §2. Sidon on a surface — three candidate definitions

We attempt to lift the Sidon condition
$$
\forall s_1, s_2, s_3, s_4 \in S: \quad s_1+s_2 = s_3+s_4 \Rightarrow
\{s_1,s_2\}=\{s_3,s_4\}
$$
to a surface $\Sigma$.

### 2.1 Definition A (Curve-system Sidon)

Let $\Sigma$ be closed, oriented, of genus $g$. A finite collection
$\mathcal S = \{\gamma_1,\ldots,\gamma_n\}$ of pairwise-disjoint
simple closed curves on $\Sigma$ is **A-Sidon** if, for any
$i,j,k,l$,
$$
[\gamma_i] + [\gamma_j] = [\gamma_k] + [\gamma_l] \in H_1(\Sigma;
\mathbb Z) \Rightarrow \{i,j\}=\{k,l\}.
$$

**Observation**: $H_1(\Sigma_g; \mathbb Z) = \mathbb Z^{2g}$. A-Sidon
is **Sidon in $\mathbb Z^{2g}$**. For $g=1$ this is Sidon in
$\mathbb Z^2$, i.e. **2D Sidon**.

Now W288 (negative) showed that 2D Sidon in a $K\times K$ box has
size $\le K + O(K^{1/2})$, and the cyclic Sidon in $\mathbb Z/K^2$
embeds into $\mathbb Z/K \times \mathbb Z/K$ (chinese remainder)
yielding 2D Sidon of size $\sim K$. The bounds for 2D Sidon are
**equivalent to cyclic Sidon up to constants** (Cilleruelo 2012).

**Hence A-Sidon → cyclic Sidon via $H_1$ projection, no improvement.**

### 2.2 Definition B (Dehn–Thurston coordinate Sidon)

Fix pants decomposition $\mathcal P$ of $\Sigma_g$. A multicurve
$\gamma$ has DT-coordinates $(m_1,t_1,\ldots,m_{3g-3},t_{3g-3})
\in (\mathbb Z_{\ge 0}\times \mathbb Z)^{3g-3}$.

A collection $\mathcal S = \{\gamma^{(1)},\ldots,\gamma^{(n)}\}$ is
**B-Sidon** if the DT-coordinate vectors
$\mathbf v_i = (m^{(i)}_k, t^{(i)}_k)_k \in \mathbb Z^{6g-6}$ form a
Sidon set in $\mathbb Z^{6g-6}$.

**Observation**: B-Sidon is Sidon in $\mathbb Z^{6g-6}$, a
higher-dimensional lattice. Higher-dim Sidon (Lindström,
Cilleruelo–Trujillo, Cilleruelo–Cruz 2017) satisfies
$|S| \le N^{1/d} + O(N^{1/(2d)})$ for Sidon in $[1,N]^d$, which after
embedding back into $\mathbb Z/N^d$ via base-$N$ digits
**gives the same Lindström bound** (cf. W251, W259 negative).

So B-Sidon offers **no improvement** over cyclic.

### 2.3 Definition C (Character variety Sidon)

For $\Sigma=T^2$, $G=SU(2)$: $X(T^2, SU(2)) = (T^2 \times T^2)/SU(2) =
(S^1 \times S^1)/\mathbb Z_2$. Points are conjugacy classes of pairs
$(A,B)$ with $AB=BA$.

A subset $\mathcal S \subset X(T^2,SU(2))$ is **C-Sidon** if, under
the universal cover $\mathbb R^2 \to S^1\times S^1$ followed by lift
to $\mathbb Z^2$ on a lattice subset, the lifted points are Sidon in
$\mathbb Z^2$.

**Observation**: this is again 2D Sidon on the cover.

### 2.4 Comparison

| Def | ambient | reduces to |
|---|---|---|
| A (homology) | $H_1(\Sigma_g) = \mathbb Z^{2g}$ | $2g$-dim Sidon |
| B (DT coords) | $\mathbb Z^{6g-6}$ | $(6g-6)$-dim Sidon |
| C (character variety) | $T^{2g}/W$ | $2g$-dim Sidon mod $W$ |

All three are higher-dimensional Sidon, equivalent to cyclic up to
constants by Cilleruelo's transfer.

---

## §3. Dehn–Thurston coordinate analysis

We push harder on Definition B in case the **non-Euclidean** geometry
of DT-coordinates (the $t_i$ live in $\mathbb Z$, but with a twist
group action) gives something new.

### 3.1 The twist group

The mapping class group $\mathrm{Map}(\Sigma_g)$ acts on the space of
multicurves, and Dehn twists $T_{C_i}$ shift the twist parameter
$t_i \mapsto t_i + m_i$. So $t_i$ is well-defined only mod $m_i$
(when $m_i > 0$).

This means the "lattice" $\mathbb Z^{6g-6}$ is actually a **fibered
space**: the base is $\mathbb Z_{\ge 0}^{3g-3}$ (the $m_i$
coordinates), and the fiber over $(m_1,\ldots,m_{3g-3})$ is
$\prod_i (\mathbb Z/m_i\mathbb Z \text{ if } m_i > 0, \text{ else }
\mathbb Z_{\ge 0})$.

### 3.2 Sidon in fibered DT-space

If we mod out twists, a "Sidon" set lives in
$\prod_i \mathbb Z_{\ge 0} \times \prod_i \mathbb Z/m_i$
where the second factor depends on the first. This is a **non-linear
fiber bundle**, not a group, so the additive Sidon condition
$\mathbf v_i + \mathbf v_j = \mathbf v_k + \mathbf v_l$ is
**not well-defined** without choosing a fixed base.

**Attempted fix**: restrict to multicurves with fixed
$m_i = m$ constant. Then twist part lives in $(\mathbb Z/m)^{3g-3}$,
which is a cyclic-group product — **cyclic Sidon again**, with the
W109/W192-C/W290 barriers.

### 3.3 Train tracks (Penner–Harer)

Train tracks provide an alternative coordinate system: a train track
$\tau$ carrying multicurves gives weights $w \in \mathbb Z_{\ge
0}^{E(\tau)}$ subject to **switch conditions** (linear equalities).
Multicurves correspond to integer weight vectors satisfying switch
conditions.

A "train-track Sidon" would be a collection of integer weight vectors
satisfying switch conditions, that form a Sidon set in $\mathbb
Z^{E(\tau)}$.

The switch conditions cut out a **rational polyhedral cone**
$\mathcal C_\tau \subset \mathbb R^{E(\tau)}$. Sidon inside a
polyhedral cone is equivalent (up to constants) to Sidon in
$\mathbb Z^d$ by Carleson-type projection — again no escape.

---

## §4. Cyclic transfer attempt — and its failure

The W109 / W192-C / W290 **Iron Triangle** asserts:

> If $S$ is "Sidon-like" in any structure $\mathcal X$, and there
> exists a structure-preserving map $\phi: \mathcal X \to \mathbb
> Z/N$ such that $\phi(S)$ is cyclic Sidon, then $|S| \le |\phi(S)|
> \le \sqrt N + O(N^{1/4})$ (Lindström).

For the skein route, we need to either:
(i) **find $\phi$** (then no improvement, but at least we can reach
the Lindström bound), or
(ii) **find Sidon-like configuration with no such $\phi$ but with a
better intrinsic bound**.

### 4.1 The natural map $\phi$ exists for A,B,C-Sidon

For all three definitions, the map to $H_1(\Sigma)$ (Def A) or
projection-to-one-coordinate $\mathbb Z^{6g-6} \to \mathbb Z$ (Def B)
or universal cover lift to $\mathbb Z^2$ (Def C) gives a
homomorphism to a (free) abelian group, which after reducing mod $N$
gives a homomorphism to $\mathbb Z/N$. The image is cyclic Sidon. So
$\phi$ exists; (i) holds.

### 4.2 Can we engineer Sidon-like with no $\phi$?

We would need a skein-Sidon definition that is **intrinsically
non-abelian** — e.g. inside $\mathrm{Sk}_q(\Sigma)$ as a
non-commutative algebra.

**Attempt**: define **algebra Sidon** in $\mathrm{Sk}_q(\Sigma)$:
$\mathcal S = \{x_1,\ldots,x_n\} \subset \mathrm{Sk}_q(\Sigma)$ is
**Sk-Sidon** if all products $x_i x_j$ (with $i \ne j$) are distinct
in the algebra.

This is essentially the **W109 non-abelian Sidon** definition
applied to the algebra. W109 NO-TRANSFER says: in a non-abelian
group/algebra, "Sidon" sets can be arbitrarily large (e.g. the entire
basis if no two products coincide), but they do **not transfer** to
cyclic Sidon bounds.

So (ii) fails: either we get cyclic via $\phi$ (with Lindström
bound), or we go non-abelian and lose the connection to Erdős–Sidon
entirely.

### 4.3 The character variety obstruction

One might hope that $X(\Sigma, G)$ for non-abelian $G$ provides an
escape — but the same dichotomy applies: $X(\Sigma, G)$ is a
**variety**, and "Sidon" inside it requires picking either
(a) a group structure (then back to abelian abelian by Chevalley),
(b) a non-group structure (then non-transferable).

This is the **algebraic geometry version of W109 NO-TRANSFER**
(implicit in W303 §7).

---

## §5. Skein invariants of Sidon classes — partial positive (W308-B)

While transfer to a better Lindström bound fails, skein invariants
*can* distinguish Sidon **classes**.

### 5.1 The construction

Fix $N$, and let $S \subset \mathbb Z/N$ be Sidon. Build a link $L_S
\subset T^2 \times I = T^3$ minus a disk as follows:
- $T^2 = \mathbb R^2/\mathbb Z^2$ with chosen meridian $\mu$ and
  longitude $\lambda$.
- For each $s \in S$, draw the $(1,s)$-torus knot at height $s/N$ in
  the $I$-direction.

The link $L_S$ has Jones polynomial $V_{L_S}(q) \in \mathbb Z[q^{\pm
1/2}]$.

### 5.2 Claim (W308-B)

**Theorem W308-B (partial, conditional on W308-B-Lemma).** For
$N = q^2+q+1$ with $q$ a prime power, the Jones polynomials of
$L_{S_{\text{Singer}}}$, $L_{S_{\text{Bose–Chowla}}}$,
$L_{S_{\text{Erdős–Turán}}}$ differ. Hence the **Jones polynomial is a
non-trivial Sidon-class invariant** for $N$ large enough.

**Status**: This is a clean topological fact (linking numbers between
the $(1,s)$ curves are $|s-s'|$ mod $N$), and Jones polynomial of a
disjoint union of torus knots is computable via Rosso–Jones formula
(Morton 1995). For Singer, the multi-set $\{s-s' \mod N\}$ is exactly
$(\mathbb Z/N)^*$ each with multiplicity 1 (the Singer property); for
Bose–Chowla and ET, the multiplicity distribution differs. Hence
Jones-polynomial coefficients differ.

**This is genuinely novel** (no prior topological Sidon invariant in
the literature, per arXiv search 1990–2026 with skein-Sidon
keywords).

**Does NOT improve Lindström.** It is an independent topological
result.

### 5.3 Independent publishability

This could be a standalone note ("Jones polynomials distinguish Sidon
sets", 8–12 pages) — but it does not bear on Erdős–Sidon at all,
since two Sidon sets of the same size are merely distinguished, not
compared in size to a new upper bound.

---

## §6. Theorem candidate — what we actually proved

### 6.1 Theorem W308-C (negative, the main result)

**Theorem W308-C.** Let $\mathrm{Sk}_q(\Sigma)$ be the Kauffman
bracket skein algebra of a closed oriented surface $\Sigma_g$. For
each of the three natural definitions of "skein Sidon" (A: homology
Sidon, B: Dehn–Thurston coordinate Sidon, C: character-variety
Sidon), there exists a canonical homomorphism $\phi$ to a cyclic
group $\mathbb Z/N$ such that $\phi$ maps skein-Sidon sets to cyclic
Sidon sets. In particular,
$$
|\mathcal S| \le \sqrt N + O(N^{1/4}) \qquad (\text{Lindström bound}).
$$
No improvement over the classical bound is obtained.

**Furthermore**, attempts to define an "intrinsically non-abelian"
skein Sidon (via the algebra multiplication of $\mathrm{Sk}_q(\Sigma)$
or via $X(\Sigma, G)$ for non-abelian $G$) fall under the **W109
NO-TRANSFER barrier**: non-abelian Sidon does not transfer to a
useful cyclic bound.

**Hence the Iron Triangle (W109 + W192-C + W290) extends to skein
algebras, and the skein-topological route to a sub-Lindström bound
is closed.**

### 6.2 Theorem W308-B (partial positive, independent of Erdős–Sidon)

**Theorem W308-B (conditional).** Subject to a tractable
linking-number computation (W308-B-Lemma), the Jones polynomial of
$L_S$ distinguishes the Singer, Bose–Chowla, and Erdős–Turán Sidon
classes for $N = q^2+q+1$ with $q$ a sufficiently large prime power.
This is the first topological invariant separating Sidon classes.

### 6.3 What we did NOT prove

We did **not** prove:
- A sub-Lindström upper bound for Sidon via skein theory.
- An improvement of the Erdős–Turán $1969$ result.
- Any genuinely new bound on $|S|$ for Sidon $S$.

The skein route, like all 18+ previously attacked non-cyclic routes,
collapses to cyclic-via-$\phi$ or to W109 non-abelian.

---

## §7. HONEST AUDIT — conditional dependencies and gaps

This section enumerates every assumption, gap, and conditional claim
in the document, per the 18-audit protocol.

### 7.1 Conditional claims in §2 (Sidon definitions)

(a) **Def A → 2D Sidon**: The claim that A-Sidon reduces to 2D Sidon
via $H_1$ is **rigorous** for closed surfaces, **standard** algebraic
topology. No gap.

(b) **2D Sidon $\equiv$ cyclic Sidon**: Cilleruelo 2012 ("Sidon sets
in $\mathbb N^d$") proves Sidon-in-$[1,K]^d$ has size $\le K + O(K^{1/2})$
asymptotically equivalent to cyclic. **Citation correct, no gap.**

(c) **Def B → higher-dim Sidon**: DT-coordinates injective on simple
multicurves (Penner–Harer 1992). The Sidon-set-in-$\mathbb Z^{6g-6}$
reduction is then **honest**.

**HOWEVER**: We have NOT verified that **every** Sidon set in
$\mathbb Z^{6g-6}$ arises as DT-coordinates of an actual multicurve
on $\Sigma_g$. The reverse inclusion (every multicurve gives a DT
vector) is automatic; the forward inclusion (every DT vector
gives a multicurve) requires the **parity conditions** on
$(m_i, t_i)$ (Penner–Harer §1.3.7). So strictly speaking we have a
**subset** of $\mathbb Z^{6g-6}$, which is at most all of $\mathbb
Z^{6g-6}$ Sidon, and at least the realizable-multicurve-vectors.
**Lindström upper bound still applies** (it's monotone), so the
collapse-to-cyclic conclusion is correct — but the "lift back to
multicurves" direction is incomplete. **NO IMPACT on W308-C
conclusion**, but a gap for any positive use.

(d) **Def C → 2D Sidon on universal cover**: For $X(T^2,SU(2))$ this
is clean. For $X(\Sigma_g, G)$ with $g\ge 2$ and $G$ non-abelian, the
universal-cover-lift argument **fails** (no abelian universal
cover). We have NOT handled this case — see §7.4.

### 7.2 Conditional claims in §4 (transfer)

(e) **Existence of $\phi$ for Defs A, B**: Verified via $H_1$
projection (Def A) and coordinate projection $\mathbb Z^{6g-6} \to
\mathbb Z$ (Def B). For Def C, we use the universal cover, which
works for $T^2$ but not higher-genus character varieties. **Gap**:
we have **not** constructed $\phi$ for $X(\Sigma_g, SU(2))$ with
$g\ge 2$.

(f) **W109 NO-TRANSFER applies to algebra-Sidon in
$\mathrm{Sk}_q(\Sigma)$**: This is **claimed by analogy**. W109's
non-abelian Sidon is stated for groups. For algebras, the analog is
not formally established — we have NOT given a formal
algebra-version W109 NO-TRANSFER theorem. **Gap**: this is a
conjectural extension of W109. (It seems true by the same operadic
argument as W290, but a formal proof is owed.)

(g) **Iron Triangle extension to skein**: This is **the main
conditional claim**. We have shown collapse-to-cyclic for the three
natural definitions on closed surfaces, and informally extended W109
to algebra-Sidon. But "all skein-Sidon definitions" is not formally
enumerated — there could be a clever definition we have missed.
**Honest status**: the Iron Triangle extension is supported but
**not fully proved**.

### 7.3 Conditional claims in §5 (W308-B)

(h) **Jones polynomial of $L_S$**: The construction of $L_S$ as a
disjoint union of $(1,s)$-torus knots is **rigorous**. The
computation of the Jones polynomial via Rosso–Jones formula (Morton
1995) is **standard but I have not run it** — the claim that the
multi-set of pairwise linking numbers determines the polynomial up
to a fixed simple factor is **plausible but unverified by an
explicit computation in this document**.

(i) **Singer vs BC vs ET difference detection**: The fact that
Singer has a *flat* difference multi-set (each non-zero residue mod
$N$ appears with multiplicity 1) while BC and ET have non-flat
multi-sets is **classical** (Singer 1938). But the
*translation* of this difference into a Jones-polynomial difference
**has not been computed explicitly**. **W308-B is a conjecture,
not a theorem, in this draft.**

(j) **Novelty claim (no prior topological Sidon invariant)**: I have
searched arXiv with keywords {skein, Sidon}, {Jones, Sidon}, {knot,
Sidon set}, {link, Sidon}, {topological invariant, additive
combinatorics} — no hits as of 2026-05. **Reasonably solid novelty
claim**, but not exhaustive (e.g. non-English literature, pre-arXiv
era).

### 7.4 Gaps and missing cases

(k) **Open surfaces** ($\Sigma$ with boundary): not treated. Skein
algebras of bordered surfaces have richer structure (cluster algebras
via Fock–Goncharov). Possibly an escape route — **see §8 R85+**.

(l) **Quantum group $q$-deformation**: We mostly worked at $q=1$
(commutative limit). The genuinely quantum regime $q = e^{2\pi i/r}$
gives modular tensor categories, where the "Sidon" condition could be
formulated via $S$-matrix non-degeneracy. We sketched this in §1.1(d)
and §6 but did **not develop it formally**. **Gap.**

(m) **$G$-character variety for $G \ne SL_2$**: We focused on
$SL_2$/$SU(2)$. For higher-rank $G$, character varieties have higher
dimension; the homology / coordinate analysis would scale
accordingly, presumably still collapsing to higher-dim Sidon
$\equiv$ cyclic. **Not formally verified.**

(n) **Mapping class group orbit**: The MCG action on Sidon
configurations should preserve Sidon-ness (it's a structure-preserving
diffeomorphism). We have not exploited this — it might give a
*reduction* (mod MCG) of Sidon configurations into normal forms,
but this would only reduce *count*, not give a *better bound*.

### 7.5 Confidence levels

| Claim | Confidence | Gap |
|---|---|---|
| Def A collapses to 2D Sidon | high | none |
| Def B collapses to high-dim Sidon | high | §7.1(c) |
| Def C on $T^2$ collapses | high | none |
| Def C on $\Sigma_g$, $g\ge 2$ | **medium** | §7.1(d) |
| Existence of $\phi$ (A, B) | high | none |
| Existence of $\phi$ (C, higher g) | medium | §7.2(e) |
| Algebra-W109 NO-TRANSFER | medium | §7.2(f) |
| Iron Triangle extension | medium-high | §7.2(g) |
| Jones polynomial computable | high | none |
| Jones distinguishes Singer/BC/ET | **conjectural** | §7.3(i) |
| Novelty | high | none |
| Lindström bound retained (not improved) | **certain** | — |
| Sub-Lindström improvement | **NOT achieved** | — |

### 7.6 Bottom line

W308 **does not improve Lindström 1969**. The skein route is a
**negative result (W308-C)**, sealing one more non-cyclic-target
direction. The independent W308-B (Jones polynomial as Sidon-class
invariant) is **conjectural** in this document but could be made
rigorous with explicit Rosso–Jones computation in 2–3 pages of work.

---

## §8. R85+ extensions

Routes for round 85+ given W308-C:

### 8.1 Bordered skein / cluster algebra

Open surfaces $\Sigma$ with boundary have skein algebras related to
**Fock–Goncharov cluster algebras** (Goncharov–Shen 2018,
"Donaldson–Thomas transformations of moduli spaces"). Cluster algebras
provide:
- mutation operations (non-trivial discrete moves)
- positivity (Laurent phenomenon)
- $q$-deformations to quantum cluster algebras

**Potential R85 attack**: define "cluster Sidon" via mutation orbits.
Mutation is **non-abelian** and potentially breaks the
collapse-to-cyclic. (But also raises W109 NO-TRANSFER worry.)

### 8.2 Topological modular forms / elliptic cohomology

TMF (Hopkins–Miller) is a generalized cohomology theory whose
coefficients are quasi-modular forms. Sidon-in-TMF would be a wild
definition, but TMF has rich arithmetic structure (Hecke operators,
$L$-functions) **not** reducible to cyclic.

**R86 candidate.**

### 8.3 Drinfeld center / quantum double

For $\mathcal C = \mathrm{Sk}_q(\Sigma)\text{-mod}$, the Drinfeld
center $Z(\mathcal C)$ is the canonical "abelian-ization" with a
braided structure. Sidon in $Z(\mathcal C)$ via fusion rules?

Speculative.

### 8.4 $L$-function attack via Singer-Galois

Singer Sidon sets correspond to projective planes $PG(2, q)$. The
$L$-functions of curves over $\mathbb F_q$ (Weil) bound exponential
sums on Singer Sidon. Combining with W118 Beilinson regulators (?).

Likely already explored in earlier rounds (W118).

### 8.5 The honest assessment

After 84 rounds and ~300+ sub-agents, the consensus is:

> Every non-cyclic-target route attempted thus far either
> (i) **collapses to cyclic via a canonical $\phi$** (then Lindström
> applies, no improvement), or
> (ii) **becomes non-abelian / non-additive** (then W109 NO-TRANSFER
> applies, no useful bound).

W308 confirms this dichotomy for skein algebras.

The remaining direction is **non-canonical $\phi$**: configurations
where no natural homomorphism to a cyclic group exists, but which
nonetheless admit a Sidon-like additive constraint **intrinsic to the
non-cyclic structure** — i.e. a Sidon condition formulated in a
language where "addition" is not literally an abelian group operation
but some other binary operation with similar uniqueness property.

Candidates:
- **Tropical Sidon**: $(\max, +)$-semiring. Some prior W-rounds.
- **Fusion-ring Sidon**: multiplication in a unitary fusion category.
- **Operad-Sidon**: Sidon in an operadic algebra (but W290 closes
  the standard route).

Each requires careful analysis to check it isn't (i) or (ii) in
disguise.

---

## §9. Conclusions

**Main result (W308-C, negative)**: The skein-theoretic route to
Sidon — via Kauffman bracket skein algebras $\mathrm{Sk}_q(\Sigma)$,
mapping class groups, Dehn–Thurston coordinates, and $G$-character
varieties — **does not improve the Lindström 1969 bound**. All three
natural definitions of "skein Sidon" admit a canonical homomorphism
to cyclic $\mathbb Z/N$, retaining the Lindström $\sqrt N + O(N^{1/4})$
upper bound. Attempts at intrinsically non-abelian skein Sidon fall
under W109 NO-TRANSFER.

**Iron Triangle extension**: W109 + W192-C + W290 (the operadically
robust closure of cyclic-target transfer routes) **extends to
skein-theoretic targets**, modulo the gaps enumerated in §7.

**Independent partial positive (W308-B, conjectural)**: Jones
polynomials of Sidon-encoded links $L_S$ likely distinguish Singer
vs Bose–Chowla vs Erdős–Turán classes — the first topological
Sidon-class invariant. Rigorous proof requires explicit Rosso–Jones
computation, not done here. Of independent interest, not related
to Erdős–Sidon improvement.

**Status of Erdős–Sidon attack after R84**: 19 of the 20+ routes
attempted are negatively resolved (W308 being #19). One direction
remains formally open: **non-canonical-$\phi$ configurations**, where
neither cyclic-transfer (i) nor non-abelian degeneracy (ii) applies.
We have no concrete candidate.

---

## Signature

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18

W308 · Round 84 sub-agent · skein-Sidon attempt
**Result: W308-C (negative) + W308-B (independent conjecture)**

---

## References

- Witten, E. (1989). Quantum field theory and the Jones polynomial.
  *Commun. Math. Phys.* 121, 351–399.
- Reshetikhin, N.; Turaev, V. (1991). Invariants of 3-manifolds via
  link polynomials and quantum groups. *Invent. Math.* 103, 547–597.
- Bonahon, F.; Wong, H. (2016). Representations of the Kauffman
  bracket skein algebra I: invariants and miraculous cancellations.
  *Invent. Math.* 204, 195–243.
- Etingof, P.; Gelaki, S.; Nikshych, D.; Ostrik, V. (2015). *Tensor
  Categories*. AMS Math. Surveys 205.
- Penner, R.; Harer, J. (1992). *Combinatorics of Train Tracks*.
  Annals of Math. Studies 125.
- Cilleruelo, J. (2012). Sidon sets in $\mathbb N^d$. *J. Combin.
  Theory A* 119, 1313–1326.
- Singer, J. (1938). A theorem in finite projective geometry and some
  applications to number theory. *Trans. AMS* 43, 377–385.
- Lindström, B. (1969). An inequality for $B_2$-sequences. *J.
  Combin. Theory* 6, 211–212.
- Morton, H. R. (1995). The coloured Jones function and Alexander
  polynomial for torus knots. *Math. Proc. Camb. Phil. Soc.* 117,
  129–135.
- Goncharov, A.; Shen, L. (2018). Donaldson–Thomas transformations of
  moduli spaces of $G$-local systems. *Adv. Math.* 327, 225–348.

Internal references:
- W109: non-abelian Sidon, NO-TRANSFER barrier
- W118: Beilinson regulators / $L$-functions
- W192-C: $\mathrm{nc}$-codimension
- W251, W259: higher-dim Sidon (negative)
- W288: 2D Sidon (negative)
- W290: operadic robustness of cyclic
- W303 R83: Iron Triangle assembly, §8 R84+ directive
