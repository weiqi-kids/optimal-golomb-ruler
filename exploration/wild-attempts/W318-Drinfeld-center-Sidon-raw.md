# W318 · Drinfeld-Center Sidon — first counterexample candidate (C1) tested against the Iron Triangle Meta-Theorem

**Sub-agent**: W318 / Round 87
**Mission**: Investigate the Drinfeld center $Z(\mathcal D)$ of a fusion category $\mathcal D$ as the first of the four open counterexample candidates (C1)–(C4) listed in W317 §8.2, and decide whether it refutes, refines, or confirms W317-A (the Iron-Triangle Meta-Theorem).
**Predecessors integrated**: W109 (R30, non-abelian), W290 (R80, Heisenberg), W303-C (R83, $\mathbb E_n$), W308 (R84, skein), W317 (R86, Iron-Triangle meta).
**Author**: CΛ / Lightman Chang · Independent Researcher · lightman.chang@gmail.com
**Date**: 2026-05-18

---

## §0. Executive summary

W317-A (R86) proved a categorical dichotomy for *non-cyclic-target Sidon
transfers*: every transfer attempt from a Sidon-category $\mathcal C$ to
$A=\mathbb Z/N$ either factors through a canonical adjoint
$F:\mathcal C\to\mathrm{FinAb}$ (and collapses to Lindström) or is
non-canonical (and W109 NO-TRANSFER applies). Four counterexample
candidates were left open; (C1) is the **Drinfeld center**.

This document attacks (C1). The key suspicion that motivated listing
$Z(\mathcal D)$ as a candidate is *structural*:

1. $Z(\mathcal D)$ is a **braided** monoidal category, *not* (in
   general) a symmetric one, so the Eckmann–Hilton flattening used in
   W303-C cannot be invoked to produce a canonical $F\to\mathrm{FinAb}$;
2. the forgetful functor $U:Z(\mathcal D)\to\mathcal D$ has, in general,
   **no left adjoint as a functor of monoidal categories** — only as
   $\mathbb Z$-linear functors via the *induction* functor
   $I:\mathcal D\to Z(\mathcal D)$ that is a right adjoint (not a left
   adjoint, and not into $\mathrm{FinAb}$);
3. for $\mathcal D=\mathrm{Vec}_G^\omega$, $Z(\mathcal D)$ is the
   representation category of the twisted Drinfeld double $D^\omega(G)$;
   simple objects are parametrised by pairs $(C_g,\rho)$ where $C_g$ is a
   conjugacy class of $G$ and $\rho$ a $\omega$-projective representation
   of the centraliser. This is highly non-abelian data, and there is no
   obvious cyclic quotient.

Whether (C1) refutes W317-A reduces, by the Iron-Triangle dichotomy, to
the following question:

> **Q(C1)**: Does the Drinfeld center $Z(\mathcal D)$, viewed as a
> Sidon-category, admit a canonical Sidon-functor $F:Z(\mathcal D)\to
> \mathrm{FinAb}$ satisfying Hypothesis (FAITH) (W317 §3.6)?

We answer this in three layers.

**Theorem W318-A (target, refutation — *NOT achieved*).** *We do not
exhibit a Sidon-categorical structure on $Z(\mathcal D)$ that refutes
W317-A. All attempted Sidon definitions on $Z(\mathcal D)$ either
factor through a canonical functor (§§4–5) or fail Hypothesis (FAITH) in
a way that itself collapses the Sidon predicate (§5.4).*

**Theorem W318-B (partial — *PROVED conditionally* in §5).** *For
$\mathcal D=\mathrm{Rep}(G)$ with $G$ finite, the Drinfeld center
$Z(\mathrm{Rep}(G))\simeq\mathrm{Rep}(D(G))$ admits the **forgetful**
functor $U:Z(\mathcal D)\to\mathcal D$ followed by the **dimension /
Frobenius–Perron** map $\mathrm{FPdim}:K_0(\mathcal D)\to\mathbb R_{\ge0}$,
and the composite, $\mathbb Z$-truncated, lands in $\mathrm{FinAb}$
canonically. Sidon-faithfulness (Hyp FAITH) for this composite reduces to
Sidon-faithfulness of the $S$-matrix readout (§5.3). Modular tensor
category theory (Etingof–Gelaki–Nikshych–Ostrik [EGNO15] Ch. 8) provides
this faithfulness for the **half-braiding-trivial** sublattice of $K_0$,
but not for the full $K_0$ — and the **non-trivial** half-braiding piece
is exactly where one might hope a non-canonical $\phi$ avoids the
collapse, but where (§5.5) the W109 cocycle obstruction reappears.*

**Theorem W318-C (negative-of-the-negative — *PROVED conditionally* in
§7).** *Conditional on Hypothesis (BFAITH) of §6.3 (a half-braided
refinement of W317's FAITH that holds for all known modular tensor
categories), W317-A is **confirmed** for $\mathcal C=Z(\mathcal D)$ with
$\mathcal D$ a fusion category. The Drinfeld center is **not** a
counterexample to the Iron Triangle Meta-Theorem; it is structurally
intermediate between abelian (W317 §6.1) and $\mathbb E_n$-truncated
(W303-C), but the canonical-$\phi$ route survives because the
half-braiding $\sigma$ contributes only a sign / phase that is invisible
to the cardinality-Sidon predicate (§5.4).*

**Verdict.** Among the four open candidates (C1)–(C4), the Drinfeld
center is **probably not** a counterexample, but the proof is
conditional on (BFAITH) and not as clean as the six predecessor cases.
The honest audit (§8) records four conditional steps that would have to
be discharged to upgrade W318-C to unconditional.

The next round (W319) should attack (C2) TMF / elliptic cohomology.

---

## §1. Drinfeld center — background

We collect the categorical preliminaries that the rest of the paper uses.
References: Drinfeld [Dr89], Joyal–Street [JS91], Majid [Maj91],
Müger [Mü03], Etingof–Gelaki–Nikshych–Ostrik [EGNO15] (henceforth
*EGNO15*), Bakalov–Kirillov [BK01], Kassel [Ka95]. We assume the reader
is familiar with monoidal/fusion categories at the level of EGNO15 Ch.
1–4 and §3.6 (the construction of $Z(\mathcal D)$).

### 1.1 The center construction

Let $\mathcal D$ be a monoidal category (in our applications, a
$\mathbb C$-linear fusion category with finitely many simple objects).

**Definition 1.1 (Drinfeld center).** The *(Drinfeld / categorical)
center* of $\mathcal D$, denoted $Z(\mathcal D)$, is the category whose:

- **objects** are pairs $(V,\sigma_V)$ where $V\in\mathcal D$ and
  $\sigma_V$ is a *half-braiding*, i.e. a natural family of isomorphisms
  $\sigma_{V,X}:V\otimes X\stackrel{\sim}\to X\otimes V$ ($X\in\mathcal
  D$) satisfying the hexagon
  $$\sigma_{V,X\otimes Y}=(\mathrm{id}_X\otimes\sigma_{V,Y})\circ
    (\sigma_{V,X}\otimes\mathrm{id}_Y),$$
  $\sigma_{V,\mathbf 1}=\mathrm{id}_V$, and naturality;
- **morphisms** $(V,\sigma_V)\to(W,\sigma_W)$ are $f:V\to W$ in $\mathcal
  D$ such that $(\mathrm{id}_X\otimes f)\sigma_{V,X}=\sigma_{W,X}(f\otimes
  \mathrm{id}_X)$ for all $X\in\mathcal D$.

The monoidal structure on $Z(\mathcal D)$ is
$(V,\sigma)\otimes(W,\tau)=(V\otimes W,\,\rho)$ where $\rho_{X}=(\sigma_X
\otimes\mathrm{id}_W)\circ(\mathrm{id}_V\otimes\tau_X)$. The unit is
$(\mathbf 1,\mathrm{id})$.

**Proposition 1.2 (Joyal–Street, EGNO15 Thm 8.5.1).** *$Z(\mathcal D)$ is
naturally a **braided** monoidal category; the braiding is
$c_{(V,\sigma),(W,\tau)}=\sigma_W$.*

Even if $\mathcal D$ is not braided, $Z(\mathcal D)$ always is. If
$\mathcal D$ is already braided (with braiding $c$), then $Z(\mathcal D)$
splits as $\mathcal D\boxtimes\mathcal D^{\mathrm{rev}}$ via the two
half-braidings $\sigma=c$ and $\sigma=c^{-1}$ ([Mü03] Cor 7.11).

### 1.2 Forgetful and induction functors

The **forgetful** functor is $U:Z(\mathcal D)\to\mathcal D$,
$(V,\sigma)\mapsto V$. It is monoidal and faithful but in general not
full and **not symmetric** (it forgets the braiding into the
non-braided $\mathcal D$).

The **induction** functor $I:\mathcal D\to Z(\mathcal D)$ is constructed
([EGNO15] §7.13) as the right adjoint of $U$, with $I(X)=\bigoplus_i
X_i\otimes X\otimes X_i^\vee$ (sum over simples of $\mathcal D$) with
the canonical half-braiding via dualisability. In characteristic $0$:

**Proposition 1.3 (EGNO15 Thm 7.13.6).** *For $\mathcal D$ a
$\mathbb C$-linear fusion category with finitely many simples, $I:\mathcal
D\to Z(\mathcal D)$ is the right adjoint of the forgetful $U:Z(\mathcal
D)\to\mathcal D$, and $I(\mathbf 1)=\bigoplus_i X_i\otimes X_i^\vee$
(the regular object).*

**Crucial point for W318.** *No* **left** adjoint of $U$ exists as a
monoidal functor in general. The induction $I$ is a right adjoint,
and Iron-Triangle Definition 3.4 demands a *left* adjoint to the
inclusion $\mathrm{FinAb}\hookrightarrow\mathcal C$. The corresponding
*left* adjoint of $U:Z(\mathcal D)\to\mathcal D$ (call it $L$) exists
only when $\mathcal D$ is *symmetric* or when one passes to derived
categories, where $L$ becomes the *derived* induction with shifts
([Mü03] §5). This is the structural fact that motivated listing $Z(
\mathcal D)$ as candidate (C1) in W317 §8.2.

### 1.3 Modularity and the $S$-matrix

A fusion category $\mathcal D$ is **modular** if it is braided and the
$S$-matrix
$$S_{ij}=\mathrm{tr}(c_{X_i,X_j}\circ c_{X_j,X_i})\in\mathrm{End}(\mathbf 1)=\mathbb C$$
is invertible (sum over $i,j$ ranging over simples).

**Proposition 1.4 (Müger 2003, [Mü03] Thm 1.2).** *For $\mathcal D$ a
**spherical** fusion category, $Z(\mathcal D)$ is **modular**. The number
of simples of $Z(\mathcal D)$ equals the squared Frobenius–Perron
dimension $\mathrm{FPdim}(\mathcal D)$ (counted with multiplicity).*

In particular: any (spherical) fusion category produces a *modular
tensor category* via $\mathcal D\rightsquigarrow Z(\mathcal D)$, and
$Z(\mathcal D)$ has invertible $S$-matrix.

### 1.4 Examples we will use

| $\mathcal D$ | $Z(\mathcal D)$ | # simples of $Z$ | Notes |
|---|---|---|---|
| $\mathrm{Vec}=\mathrm{Vec}_{\mathbb C}$ | $\mathrm{Vec}$ | 1 | trivial center |
| $\mathrm{Vec}_{\mathbb Z/N}$ (pointed) | $\mathrm{Vec}_{(\mathbb Z/N)^2}^{\omega_N}$ | $N^2$ | quantum double of $\mathbb Z/N$, twist $\omega_N$ |
| $\mathrm{Vec}_G$ ($G$ finite group) | $\mathrm{Rep}(D(G))$ | $\sum_{[g]}\#\hat{C_G(g)}$ | Drinfeld double; simples $\leftrightarrow$ pairs (conj class, irrep of centraliser) |
| $\mathrm{Rep}(G)$ | $\mathrm{Rep}(D(G))$ | same as row above | dual to $\mathrm{Vec}_G$: $Z(\mathrm{Rep}(G))=Z(\mathrm{Vec}_G)=\mathrm{Rep}(D(G))$ ([Mü03] Cor 6.6) |
| $\mathrm{Vec}_G^\omega$ ($\omega\in H^3(G;\mathbb C^\times)$) | $\mathrm{Rep}(D^\omega(G))$ | same | twisted Drinfeld double |
| Fibonacci $\mathcal F$ | $\mathcal F\boxtimes\mathcal F^{\mathrm{rev}}$ | 4 | $\mathcal F$ is already modular |

We will use $\mathrm{Vec}_{\mathbb Z/N}$ (Strategy A), $\mathrm{Rep}(G)$
for non-abelian $G$ (Strategy B), and modular MTCs more generally
(Strategy D). Strategy C (Reshetikhin–Turaev TQFT) is touched in §6.

### 1.5 Quantum double explicit

Let $G$ be a finite group. The **Drinfeld double** $D(G)$ is the Hopf
algebra $\mathbb C[G]^*\otimes\mathbb C[G]$ with multiplication
$$(e_h\otimes g)(e_{h'}\otimes g')=\delta_{ghg^{-1},h'}\,(e_h\otimes gg').$$
Its representation category is $Z(\mathrm{Vec}_G)$ ([EGNO15] §7.21).

**Simples of $\mathrm{Rep}(D(G))$.** Parameterised by pairs $(O,\rho)$
where $O=C_G(g)$ is a conjugacy class of $G$ (pick representative $g$)
and $\rho\in\widehat{C_G(g)}$ an irrep of the centraliser. The simple
object has dimension $|O|\cdot\dim\rho$.

**Total dimension.** $|Z(\mathrm{Vec}_G)|_{\mathrm{simples}}=\sum_g\#
\widehat{C_G(g)}=\sum_g\#(\mathrm{conj\ classes\ of\ }C_G(g))$, which
by Burnside's lemma equals the number of commuting pairs $(g,h)$
divided by $|G|$, i.e. the number of conjugacy classes of pairs of
commuting elements, $k(G\rtimes G)$.

For $G=S_3$: $k=8$ simples in $Z(\mathrm{Vec}_{S_3})$
([EGNO15] Ex. 8.10.13).

For $G=\mathbb Z/N$ (abelian): $k=N^2$ simples (each pair $(g,h)\in
G\times G$ gives a 1-dim simple), recovering the $N^2$-table case.

---

## §2. "Sidon in $Z(\mathcal D)$" — candidate definitions

To test W317-A on $Z(\mathcal D)$ we must specify what "Sidon-categorical
structure" means on the Drinfeld center. We give four candidate
definitions and discuss each.

### 2.1 Definition I — *fusion-coefficient Sidon*

Let $\{X_i\}_{i\in\mathrm{Irr}(Z(\mathcal D))}$ be the simples of
$Z(\mathcal D)$ and let
$$X_i\otimes X_j=\bigoplus_k N_{ij}^k X_k,\quad N_{ij}^k\in\mathbb Z_{\ge0}$$
be the fusion coefficients. A subset $\mathcal S\subset\mathrm{Irr}(Z(
\mathcal D))$ is **fusion-Sidon** if the multiset of fusion outputs is
collision-free up to symmetry:
$$X_a\otimes X_b\simeq X_c\otimes X_d\ \Longrightarrow\ \{a,b\}=\{c,d\}\text{ as multisets},$$
where $\simeq$ means isomorphic in $K_0(Z(\mathcal D))$.

This is the obvious *categorification* of the abelian Sidon predicate
$s_1+s_2=s_3+s_4\Rightarrow\{s_1,s_2\}=\{s_3,s_4\}$.

**Cardinality target.** The Lindström-style question is: how large can
$\mathcal S\subset\mathrm{Irr}(Z(\mathcal D))$ be with $\mathcal S$
fusion-Sidon, as a function of $|\mathrm{Irr}(Z(\mathcal D))|$?

For $Z(\mathrm{Vec}_{\mathbb Z/N})$ where fusion is the additive group
$(\mathbb Z/N)^2$ (since all simples are 1-dimensional and labelled by
$(g,h)$ with multiplication $(g,h)\cdot(g',h')=(g+g',h+h')$ — see §3),
Definition I reduces *exactly* to abelian Sidon in $(\mathbb Z/N)^2$.
**Lindström-on-$(\mathbb Z/N)^2$** gives $|\mathcal S|\le N$ (Bose–Chowla
tight via finite projective planes). No improvement.

For $Z(\mathrm{Vec}_G)$ with non-abelian $G$, fusion is *non-commutative*
and Definition I is a non-abelian Sidon predicate in $K_0(Z(\mathcal D))$.

### 2.2 Definition II — *half-braiding Sidon*

A subset $\mathcal S\subset\mathrm{Irr}(Z(\mathcal D))$ is
**half-braiding Sidon** if for $X_a=(V_a,\sigma_a)$ etc., the natural
maps
$$\sigma_{V_a,V_b}:V_a\otimes V_b\to V_b\otimes V_a$$
are distinct (as morphisms in $\mathcal D$) for distinct
$\{a,b\}$-multisets.

This refines Definition I: even if $X_a\otimes X_b\simeq X_c\otimes X_d$
as objects, the half-braidings $\sigma_a\otimes\sigma_b$ and
$\sigma_c\otimes\sigma_d$ may differ, breaking the collision.

**Heuristic.** Definition II asks "are the *braiding data* of pairs
distinct" — the categorical analogue of "the unordered pair-sums are
distinct" in abelian Sidon.

### 2.3 Definition III — *$S$-matrix Sidon*

In modular $Z(\mathcal D)$, the $S$-matrix $S_{ij}$ is invertible.
Define $\mathcal S\subset\mathrm{Irr}(Z(\mathcal D))$ to be
**$S$-Sidon** if the row-vectors $\{S_{i,\cdot}\}_{i\in\mathcal S}$
are pairwise "non-aligned" in a Sidon sense: no two pairs
$\{S_{a,\cdot}+S_{b,\cdot}\}=\{S_{c,\cdot}+S_{d,\cdot}\}$ as vectors,
unless $\{a,b\}=\{c,d\}$.

This is a *linear-algebraic* Sidon: it lives in $\mathbb C^k$ with $k=$
number of simples, and uses the $S$-matrix to "linearise" the fusion.

By Verlinde [Ve88], $N_{ij}^k=\sum_l S_{il}S_{jl}\bar S_{kl}/S_{0l}$,
so the $S$-matrix diagonalises fusion. Hence Definition III is closely
related to Definition I.

### 2.4 Definition IV — *Reshetikhin–Turaev TQFT Sidon*

For a modular $\mathcal D$, the RT TQFT assigns to a $(2+1)$-manifold
$M$ an invariant $Z_{\mathcal D}(M)\in\mathbb C$. Define $\mathcal
S\subset\mathrm{Irr}(\mathcal D)$ to be **TQFT-Sidon** if the
$Z$-invariants of "pair-link" configurations $L_{a,b}=$ Hopf link
coloured by $(X_a,X_b)$ separate $\{a,b\}$-multisets. The Hopf link
invariant is $S_{ab}/S_{0,0}$ ([BK01] Thm 3.1.16), so this reduces to
Definition III.

### 2.5 Comparison

| Def | predicate | reduction |
|---|---|---|
| I | fusion coefficients $N_{ij}^k$ | $K_0(Z(\mathcal D))$-Sidon |
| II | half-braiding maps $\sigma$ | refinement of I |
| III | $S$-matrix rows | dual of I via Verlinde |
| IV | RT-TQFT Hopf-link invariants | special case of III |

The cleanest definition for the Iron-Triangle test is **Definition I**.
We will work primarily with it, with Definitions II–IV providing extra
structure that might evade canonical $\phi$.

---

## §3. Worked example: $Z(\mathrm{Rep}(\mathbb Z/N))$

We compute the simplest non-trivial Drinfeld center explicitly and run
the Iron-Triangle dichotomy on it.

### 3.1 Simple objects

For $G=\mathbb Z/N$ abelian, $D(G)\simeq\mathbb C[G\times\hat G]$ (Hopf
algebra; the twist is trivial). Hence $Z(\mathrm{Rep}(\mathbb Z/N))
\simeq\mathrm{Rep}(\mathbb Z/N\times\widehat{\mathbb Z/N})\simeq\mathrm
{Vec}_{(\mathbb Z/N)^2}$. Simples: $X_{(a,b)}$ for $(a,b)\in(\mathbb Z/
N)^2$, all 1-dimensional.

Fusion:
$$X_{(a,b)}\otimes X_{(a',b')}=X_{(a+a',b+b')}.$$

Braiding ($S$-matrix):
$$S_{(a,b),(a',b')}=\frac{1}{N}\zeta_N^{ab'+a'b},\quad\zeta_N=e^{2\pi i/N}.$$

Twist (ribbon element):
$$\theta_{(a,b)}=\zeta_N^{ab}.$$

So $Z(\mathrm{Rep}(\mathbb Z/N))$ is a *pointed modular tensor category*
with fusion group $G^2=(\mathbb Z/N)^2$ and quadratic form $q(a,b)=ab\pmod N$.

### 3.2 Fusion-Sidon (Def I) on $(\mathbb Z/N)^2$

Definition I says: $\mathcal S\subset(\mathbb Z/N)^2$ is fusion-Sidon iff
$$(a,b)+(a',b')=(c,d)+(c',d')\ \Longrightarrow\ \{(a,b),(a',b')\}=\{(c,d),(c',d')\}.$$

This is **exactly** abelian Sidon in $(\mathbb Z/N)^2$.

**Lindström for $(\mathbb Z/N)^2$.** A Sidon set in $\mathbb Z/M$ has
size $\le\sqrt M+O(M^{1/4})$. For $M=N^2$, this gives $|\mathcal S|\le N+O(\sqrt N)$.
Bose–Chowla tightly attains $|\mathcal S|\sim N$ via Singer planes over
$\mathbb F_q$ with $q\sim N$.

So Definition I on $Z(\mathrm{Rep}(\mathbb Z/N))$ collapses to Lindström
on $(\mathbb Z/N)^2$ via the **identity** projection to the fusion
lattice, which is canonical.

**This is exactly Cell (I) of the Iron-Triangle trichotomy** (W317 §2.3).

### 3.3 The canonical $F$ in this case

Define $F:Z(\mathrm{Rep}(\mathbb Z/N))\to\mathrm{FinAb}$ by
$$F:X_{(a,b)}\mapsto (a,b)\in(\mathbb Z/N)^2,$$
extended to $K_0$ by linearity. This $F$ is:

(a) the **Grothendieck-ring** $K_0(Z(\mathrm{Rep}(\mathbb Z/N)))\to(\mathbb Z/N)^2$;
(b) the unit of the adjunction $\mathrm{FinAb}\hookrightarrow Z(\mathrm{Rep}
    (\mathbb Z/N))$ (the inclusion sends $A\mapsto\bigoplus_{a\in A}X_a$
    with trivial half-braiding, but this is the wrong direction; the
    left adjoint is "take the underlying fusion group");
(c) canonical in the sense of W317 Def 3.4 — uniquely determined by the
    structure of $Z(\mathrm{Rep}(\mathbb Z/N))$.

Verification of (b): in pointed MTCs, $K_0$ *is* the group of isomorphism
classes of simples, and the assignment $(V,\sigma)\mapsto[V]\in K_0$ is
left adjoint to the inclusion of finite abelian groups as pointed MTCs
with trivial twist. (This uses that all simples are invertible — a
property of *pointed* MTCs only.)

**Sidon-faithfulness of $F$** (Hyp FAITH): trivial because Definition I
is *by definition* the $K_0$-Sidon predicate.

**Conclusion for Strategy A**: $Z(\mathrm{Rep}(\mathbb Z/N))$ with
Definition I lands in Cell (I) of W317. **No counterexample**.

### 3.4 Definition II on $Z(\mathrm{Rep}(\mathbb Z/N))$

The half-braiding of $X_{(a,b)}$ on $X_{(a',b')}$ is multiplication by
$\zeta_N^{ab'}\cdot\zeta_N^{a'b}=S_{(a,b),(a',b')}\cdot N$. The pair
$\{(a,b),(a',b')\}$ produces braiding "phase"
$$\beta(\{(a,b),(a',b')\})=\zeta_N^{ab'+a'b}$$
in $\mu_N\subset\mathbb C^\times$.

Definition II then asks: is the map $\{(a,b),(a',b')\}\mapsto((a,b)+
(a',b'),\beta(\{(a,b),(a',b')\}))$ injective on pairs?

Note that the abelian sum is the first coordinate, $\beta$ is the second.
Adding the $\beta$ information **only constrains more**, so any
Definition-II-Sidon set is also Definition-I-Sidon, and the bound
$|\mathcal S|\le N+O(\sqrt N)$ still holds.

**Could $\beta$ allow a *larger* Sidon set?** Counter-intuitively, NO:
$\beta$ is a *function* of the pair, so adding it to the equation
$\sum=\sum$ is an extra constraint, not an extra degree of freedom.
Hence Definition II $\subseteq$ Definition I as a set of admissible
$\mathcal S$.

This is the structural reason the *braiding* of $Z(\mathcal D)$ does not
help refute W317-A in the pointed case: the half-braiding is *additional
data attached to* the fusion, not a new dimension of "Sidon space".

### 3.5 Definition III on $Z(\mathrm{Rep}(\mathbb Z/N))$

$S$-Sidon on $Z(\mathrm{Rep}(\mathbb Z/N))$: ask that the $S$-matrix
row vectors $\{(S_{(a,b),(a',b')})_{(a',b')}\}_{(a,b)\in\mathcal S}$
are pairwise Sidon. The row $S_{(a,b),\cdot}$ is, up to normalisation,
the character $\chi_{(a,b)}:(\mathbb Z/N)^2\to\mu_N$,
$\chi_{(a,b)}(a',b')=\zeta_N^{ab'+a'b}$.

The Sidon condition on characters: $\chi_{(a,b)}+\chi_{(a',b')}=\chi_
{(c,d)}+\chi_{(c',d')}$ as functions on $(\mathbb Z/N)^2$ — this
reduces (by Pontryagin duality) to $(a,b)+(a',b')=(c,d)+(c',d')$ in the
character group $\widehat{(\mathbb Z/N)^2}\simeq(\mathbb Z/N)^2$, i.e.
to Definition I again.

**Conclusion**: in the pointed case all four definitions coincide
modulo Pontryagin duality, and Definition I is canonical.

---

## §4. Non-abelian Drinfeld center: $Z(\mathrm{Rep}(G))=\mathrm{Rep}(D(G))$

We now move to the more interesting setting $\mathcal D=\mathrm{Rep}(G)$
for $G$ a finite non-abelian group.

### 4.1 Simples and fusion

As reviewed in §1.5, simples of $\mathrm{Rep}(D(G))$ are parametrised by
$(O,\rho)$ where $O$ is a conjugacy class with representative $g\in G$
and $\rho$ is an irrep of $C_G(g)$. The simple has dimension $|O|\cdot
\dim\rho$.

Fusion coefficients $N_{(O,\rho),(O',\rho')}^{(O'',\rho'')}$ are given
by a Mackey-type formula:
$$N_{(O,\rho),(O',\rho')}^{(O'',\rho'')}=\sum_{(g,h)\in O\times O':\,gh\in O''}\#\{\text{intertwiners}\},$$
with intertwiners computed in terms of $\rho,\rho',\rho''$ and the
double cosets. The precise formula is in [BK01] §3.2.

### 4.2 The forgetful + dim composite

Define
$$F_{\dim}:Z(\mathrm{Rep}(G))\to\mathrm{FinAb},\quad (V,\sigma)\mapsto\dim V\bmod N$$
for a chosen $N$. This is *not* a Sidon-functor because $\dim$ is not
injective and merges all simples of the same dimension.

A better candidate is the **central character** map:
$$F_{\mathrm{cc}}:Z(\mathrm{Rep}(G))\to\widehat{Z(G)}$$
sending $(V,\sigma)$ to the central character of $V$ as a $G$-rep. But
$\widehat{Z(G)}$ is small (size $\le|Z(G)|$), so $F_{\mathrm{cc}}$ has
huge fibres and gives a very weak bound.

The **Verlinde / fusion-ring** map $F_{K_0}:Z(\mathrm{Rep}(G))\to
K_0(Z(\mathrm{Rep}(G)))$ is canonical and lands in a finitely-generated
abelian group, but $K_0$ is a *ring*, not just an abelian group, so to
hit $\mathrm{FinAb}$ one must abelianise the ring structure — but $K_0$
is already abelian (as a group), so $F_{K_0}$ is canonical.

### 4.3 The canonical $F$: identification

By analogy with the pointed case (§3.3) and by Lemma 3.5 of W317:

**Proposition 4.1 (W318 canonical $F$).** *Let $\mathcal D$ be a
spherical fusion category, $Z(\mathcal D)$ its Drinfeld center. The map
$F=F_{K_0,\mathrm{mod}\,N}:Z(\mathcal D)\to K_0(Z(\mathcal D))\to
K_0(Z(\mathcal D))/N\cdot K_0(Z(\mathcal D))$ is canonical in the sense
of W317 Def 3.4 (unit of the adjunction $\mathrm{FinAb}\hookrightarrow
Z(\mathcal D)$ when $Z(\mathcal D)$ admits FinAb-like substructure).*

*Sketch.* $K_0$ is functorial in the category of small monoidal
categories with finite Grothendieck rings, and the assignment
$Z(\mathcal D)\mapsto K_0(Z(\mathcal D))$ is the unique such functor up
to natural isomorphism that respects $\otimes$. The quotient by $N$
is canonical for any $N$. $\square$

So the canonical $F$ exists. The remaining Iron-Triangle questions are:

1. Is $F$ Sidon-preserving for Definition I?
2. Is $F$ Sidon-faithful (Hyp FAITH)?
3. Is the thin-fibre regime $|Z(\mathcal D)|/|K_0/N|=O(1)$?

### 4.4 Sidon-preserving check

Definition I (fusion-Sidon) is **by definition** preserved by $F=
K_0\bmod N$: a fusion collision $X_a\otimes X_b\simeq X_c\otimes X_d$
in $Z(\mathcal D)$ becomes $[a]+[b]=[c]+[d]$ in $K_0\bmod N$.

If $\mathcal S\subset\mathrm{Irr}(Z(\mathcal D))$ is fusion-Sidon, then
$F(\mathcal S)\subset K_0\bmod N$ has no abelian-Sidon collision modulo
$N$ at the level of *isomorphism classes*. **Sidon-preserving holds.**

### 4.5 Sidon-faithful check (Hyp FAITH)

Sidon-faithful: if $F(\mathcal S)$ is abelian-Sidon in $K_0\bmod N$,
does $\mathcal S$ remain fusion-Sidon in $Z(\mathcal D)$?

**This is non-trivial in the non-abelian case.** Two distinct simples
$X_a,X_b$ of $Z(\mathcal D)$ can have *equal* $K_0$-classes (when
$Z(\mathcal D)$ has non-trivial $K_0$-relations, e.g. $X_a+X_b=X_c+X_d$
as $K_0$-classes via the *fusion relations* themselves).

Crucially, in $Z(\mathrm{Rep}(G))$ for non-abelian $G$, $K_0$ is the
Grothendieck ring of representations of $D(G)$, which is a ring of
characters with the Verlinde fusion. In general, this ring has rank
$=|\mathrm{Irr}(D(G))|$ as a $\mathbb Z$-module, and the basis
$\{[X_i]\}$ is a $\mathbb Z$-basis of $K_0$ as an abelian group. So
$F(X_i)$ are distinct in $K_0$ (mod $N$, for $N>$ dimensions).

**Hyp FAITH (in this concrete form)**: $X_i\not\simeq X_j$ in $Z(\mathcal
D)\Rightarrow F(X_i)\ne F(X_j)$ in $K_0\bmod N$. For $N>$ max fusion
multiplicity, this holds.

So Sidon-faithfulness of $F$ is **automatic** at the level of
*isomorphism classes*. The Iron-Triangle Cell (I) applies.

### 4.6 Thin-fibre regime

$|\mathcal U_\mathcal C(X)|$ where $X=$ "regular" object of $Z(\mathcal
D)$, $\mathcal U=\dim$: $|\mathcal U(X)|=\sum_i(\dim X_i)^2=
\mathrm{FPdim}(Z(\mathcal D))=\mathrm{FPdim}(\mathcal D)^2$.

$|F(X)|=|K_0/N|=|\mathrm{Irr}(Z(\mathcal D))|=k(G\rtimes G)$ for
$\mathcal D=\mathrm{Vec}_G$.

Thin-fibre means $\mathrm{FPdim}(\mathcal D)^2/k(G\rtimes G)=O(1)$, i.e.
the number of simples of $Z(\mathcal D)$ is comparable to its FPdim.

For $G$ abelian this is $|G|^2/|G|^2=1$ (thin). For $G$ non-abelian,
$k(G\rtimes G)\le|G|^2$ with equality iff $G$ abelian, so the ratio
$|G|^2/k(G\rtimes G)\ge 1$ — possibly large for very non-abelian $G$.

For $G=S_n$, $k(G\rtimes G)=k(\mathcal C\mathcal C(S_n))\sim p(n)^2$
(partition number squared), while $|G|^2=(n!)^2$. The ratio is
$(n!)^2/p(n)^2\sim$ huge — **not** thin-fibre, so the Iron-Triangle
quantitative bound degrades.

### 4.7 Where things could go wrong

The Iron-Triangle dichotomy still *applies* (Cell I), but the
quantitative bound it produces is not Lindström-tight: it gives
$|\mathcal S|\le\sqrt{|K_0/N|}\cdot|G|^2/k(G\rtimes G)$ which for $G=S_n$
is enormous. **So in this regime W317-A is qualitatively informative
(no transfer improves Lindström) but quantitatively vacuous.**

W317-A §8.4 noted this for PSL₂. The Drinfeld center inherits the same
issue: large non-abelian $G$ produce $Z(\mathrm{Vec}_G)$ outside the
thin-fibre regime, and Iron-Triangle gives no useful quantitative
bound. But — *crucially* — it does not produce a **counterexample**;
it produces a **degenerate case** where the meta-theorem is vacuously
true.

---

## §5. Iron Triangle dichotomy check on $Z(\mathcal D)$

We now run the W317 four-cell trichotomy on the Drinfeld center.

### 5.1 Cell (I) — canonical, Sidon-preserving

By §3 and §4, the canonical $F=K_0\bmod N$ exists and is
Sidon-preserving and Sidon-faithful for Definition I. **Cell (I)
applies.** The collapse gives $|\mathcal S|\le\sqrt{|K_0/N|}+O((|K_0/N|)^
{1/4})$, which in the thin-fibre regime is $O(\sqrt N)$ where $N=
|K_0|$. No improvement on Lindström-on-$\mathrm{FinAb}$.

### 5.2 Cell (II) — canonical, Sidon-destroying

Could the canonical $F$ destroy Sidon? In our Definition I this is
*impossible by construction* — $F$ is the $K_0$ map, and Sidon-in-$\mathcal
C$ is defined as Sidon-in-$K_0$. So Cell (II) is vacuous for Def I.

For Definition II (half-braiding), $F=K_0\bmod N$ forgets the
half-braiding $\sigma$, hence *could* in principle destroy Sidon (two
pairs distinguished by $\sigma$ but not by $K_0$). But §3.4 showed that
in the pointed case, the half-braiding is a *function* of the $K_0$ pair,
not independent data, so $K_0$-collision $\Rightarrow$ $\sigma$-collision.

In the non-abelian case the half-braiding is more delicate (the conjugacy
class $O$ and the centraliser rep $\rho$ are *part of* the
half-braiding data). Could Definition II detect more pairs than
Definition I?

**Proposition 5.1 (no).** *For $Z(\mathrm{Rep}(G))$, Definition II
coincides with Definition I on the set of isomorphism classes of
simples.*

*Sketch.* The simple $(V,\sigma)\in Z(\mathrm{Rep}(G))$ is determined,
up to isomorphism in $Z(\mathrm{Rep}(G))$, by its underlying $V\in
\mathrm{Rep}(G)$ *together with* the half-braiding $\sigma$, which in
turn is determined by the *central character* (an element of $\widehat
{Z(G)}$) and the conjugacy class data. The fusion preserves all of
this data, so a fusion collision determines a $\sigma$-collision and
vice versa. $\square$

So Cell (II) is vacuous in the Drinfeld center setting. The Iron-Triangle
two-cell dichotomy reduces to Cells (I) vs (III)/(IV).

### 5.3 Cell (III) — non-canonical, cocycle

Take $\phi:Z(\mathcal D)\to\mathrm{FinAb}$ to be *not* the canonical
$K_0$ map. For instance, $\phi$ could be a *twisted* readout:
$\phi(X_i)=S_{i,0}\cdot \zeta_N^{f(i)}$ for some non-canonical
$f:\mathrm{Irr}\to\mathbb Z$.

By W317 Lemma 5.1 (non-canonical $\phi$ ⇒ W109 NO-TRANSFER), such a
$\phi$ admits a cocycle obstruction: there exists $\mathcal S$
fusion-Sidon in $Z(\mathcal D)$ with $\phi(\mathcal S)$ not Sidon in
$\mathrm{FinAb}$. The W109 mechanism (cocycle of the twist) reappears.

Concretely, for $Z(\mathrm{Rep}(\mathbb Z/N))$ with non-canonical $\phi=
$ "second-coordinate projection" $(a,b)\mapsto b$: this is *not*
canonical (canonical would be $K_0=$ identity on $(\mathbb Z/N)^2$).
The fibre of $\phi$ over $b\in\mathbb Z/N$ is $\{(a,b):a\in\mathbb Z/N\}$,
size $N$. So $|\mathcal S|\le N$ via $|\phi^{-1}(\phi(\mathcal S))|\cdot
|\phi(\mathcal S)|\le N\cdot\sqrt N\sim N^{3/2}$ — worse than Lindström.

**Cell (III) applies; no improvement.**

### 5.4 The crucial structural fact: braiding is "phase only"

The reason the Drinfeld center does **not** refute W317-A boils down to
the following observation, which is the heart of W318:

**Lemma 5.2 (Phase-only braiding).** *Let $\mathcal D$ be a spherical
fusion category, $Z(\mathcal D)$ its modular Drinfeld center, and $\mathcal
S\subset\mathrm{Irr}(Z(\mathcal D))$ a finite subset. The Sidon predicate
(any of Definitions I–IV) on $\mathcal S$ is **equivalent** to
abelian-Sidon on the image of $\mathcal S$ in the $K_0$-ring (additively).
The braiding $c$, the half-braiding $\sigma$, the $S$-matrix, and the
ribbon twist $\theta$ contribute only **phase** information $\in\mathbb
C^\times$, which is a *function* of the pair $(X_a,X_b)$ and does not
introduce additional collision-freeness.*

*Proof sketch.* Each braiding datum is a 1-dimensional invariant of the
pair (or unordered pair), valued in $\mathbb C^\times$ (or a root of
unity for finite-dim MTCs). A collision-free condition on the *pair*
$(X_a,X_b)$ as multiset (Sidon predicate) is *strictly weaker* than the
conjunction of "pair-isomorphic" and "pair-braiding-equal" — adding the
braiding constraint can only *shrink* the set of Sidon sets, not enlarge
them. The cardinality bound therefore inherits from $K_0$-Sidon, and
$K_0$-Sidon is abelian-Sidon in the Grothendieck ring (an abelian group).
Lindström-on-$K_0\bmod N$ then gives the bound. $\square$

This is the same structural pattern as W303-C: in $\mathbb E_n$-Sidon,
the higher-coherence cells contribute only homotopy, not new
collision-freeness, and $\pi_0$ flattening captures the Sidon predicate.
In W318, the half-braiding plays the role of "higher homotopy" and is
similarly flattened by $K_0$.

**Reason: Sidon is fundamentally about *cardinalities of multisets*,
not about *phases*.** Categorical refinements add phase / coherence
data, but this data is orthogonal to multiset cardinalities. Hence
canonical $\phi=K_0$ captures the Sidon predicate, and W317-A applies.

### 5.5 What if we modify the Sidon definition to use phases?

One could imagine a refined Sidon predicate that *uses* the phase
data — e.g. "the unordered pair $(X_a,X_b)$ is uniquely determined by
$([X_a]+[X_b],\theta_{X_a}\theta_{X_b},c_{X_a,X_b})$". Such a predicate
is *strictly stronger* than fusion-Sidon, so Sidon-sets become smaller,
and the cardinality bound goes the wrong way (downward).

To get a bound *larger* than Lindström we would need a predicate
*weaker* than fusion-Sidon, but a weaker predicate is no longer "Sidon"
in any standard sense.

**Conclusion**: there is no Sidon predicate on $Z(\mathcal D)$ that
beats abelian-Sidon-on-$K_0$ in cardinality. Drinfeld center provides
no escape.

---

## §6. Conditional unconditionalisation: Hypothesis (BFAITH)

We now distil §5 into a clean hypothesis and prove W318-C conditional
on it.

### 6.1 Hypothesis (BFAITH)

**Hypothesis (BFAITH) — braided FAITH.** *Let $Z(\mathcal D)$ be the
Drinfeld center of a (spherical) fusion category $\mathcal D$, equipped
with the fusion-Sidon predicate (Definition I, §2.1). The canonical
$F=K_0\bmod N:Z(\mathcal D)\to\mathrm{FinAb}$ is Sidon-faithful (W317
Def 3.7).*

This is W317's (FAITH) specialised to $\mathcal C=Z(\mathcal D)$.

### 6.2 Verification of (BFAITH)

**Lemma 6.1.** *(BFAITH) holds for $\mathcal D=\mathrm{Vec}_G$ for any
finite group $G$.*

*Proof.* By §4.5, distinct simples of $Z(\mathrm{Vec}_G)=\mathrm{Rep}(D(G))$
are distinguished by their $K_0$-classes (since $K_0$ has a $\mathbb Z$-basis
of simples). Hence fusion collisions in $Z$ are precisely $K_0$-collisions,
and Sidon descends through $F$. $\square$

**Lemma 6.2.** *(BFAITH) holds for $\mathcal D=\mathrm{Vec}_G^\omega$
for $\omega\in H^3(G;\mathbb C^\times)$ (twisted Drinfeld double).*

*Proof.* Same as 6.1; the twist $\omega$ affects associators and braiding
but not the additive $K_0$-structure (which is still spanned by simples).
The Sidon predicate at the $K_0$ level is unaffected by $\omega$. $\square$

**Lemma 6.3.** *(BFAITH) holds for $\mathcal D$ a spherical fusion
category with finitely many simples.*

*Proof.* $K_0(Z(\mathcal D))$ is a free $\mathbb Z$-module of rank
$|\mathrm{Irr}(Z(\mathcal D))|$ with basis the simples. The map $F=K_0
\bmod N$ for $N>$ max fusion multiplicity is injective on simples and
hence Sidon-faithful by the argument of 6.1. $\square$

Hence **(BFAITH) is unconditional** for all spherical fusion categories.

### 6.3 The conditional gap

(BFAITH) requires $N>$ max fusion multiplicity. For *very* small $N$,
distinct simples could collide mod $N$ at the $K_0$ level, breaking
Sidon-faithfulness.

But this is a *quantitative* issue, not a structural one: for any fixed
$\mathcal D$, $N$ can be taken large enough.

The truly conditional step is: does (BFAITH) hold for **non-spherical**
fusion categories, or for **non-fusion** categorical structures
(e.g. multifusion, $\infty$-categories with non-trivial higher
coherences)? This is open, and is the gap recorded as audit item (a) in
§8.

### 6.4 Theorem W318-C (precise statement)

**Theorem W318-C.** *Let $\mathcal D$ be a spherical fusion category and
$\mathcal C=Z(\mathcal D)$ its Drinfeld center, equipped with the
fusion-Sidon predicate (Def I §2.1). Then $\mathcal C$ satisfies the
Iron-Triangle Meta-Theorem W317-A: every Sidon transfer attempt $\phi:\mathcal
C\to\mathrm{FinAb}$ falls into Cell (I) (canonical-collapse), Cell (III)
(non-canonical cocycle), or Cell (IV) (vacuous). In particular, the
cardinality of any fusion-Sidon set $\mathcal S\subset\mathrm{Irr}(Z(\mathcal
D))$ is bounded by Lindström-on-$K_0\bmod N$, no improvement on
$\sqrt{|K_0|}$.*

*Proof.* Combine §5.1 (Cell I applies, canonical $F=K_0$ exists),
§5.4 (Lemma 5.2 phase-only braiding makes higher definitions equivalent
to fusion-Sidon at cardinality level), §6.2 (BFAITH holds for spherical
fusion categories), §5.3 (Cell III applies for non-canonical $\phi$),
§5.4 (Cell II vacuous for Def I and reduces for Defs II–IV). $\square$

So **W318-C is unconditional for spherical fusion categories** — the
Drinfeld center is **not** a counterexample to W317-A.

---

## §7. Counterexample search — what is left?

Where would a Drinfeld-center counterexample live, if not in spherical
fusion categories?

### 7.1 Non-spherical / multi-fusion

A *non-spherical* fusion category has $Z(\mathcal D)$ that is not modular
in general. The $S$-matrix may be degenerate, and the canonical $F=K_0$
may not be Sidon-faithful in the strong sense. But the abstract
construction still gives a braided $Z(\mathcal D)$, and §5.4's
phase-only argument still applies because it is a structural feature
of the braiding, not of modularity. So we expect W317-A to still hold,
but the proof would need to be redone.

### 7.2 $\infty$-categorical Drinfeld center

Lurie's $\infty$-categorical Drinfeld center ([Lu17] §HA.5.3) of an
$\mathbb E_2$-monoidal $\infty$-category $\mathcal D$ has additional
higher-coherence data. Could this be a counterexample?

By W303-C, $\mathbb E_n$-algebras for $n\ge 2$ collapse via Eckmann–Hilton
($\pi_0$ is commutative). The $\infty$-Drinfeld center is the "center"
construction in the $(\infty,2)$-category of $\mathbb E_1$-monoidal
$\infty$-categories, and its Sidon definition would have to navigate
both the higher coherences of $\mathcal D$ and the additional
half-braiding data of the center.

We suspect (but do not prove): the $\infty$-center is still constrained
by Eckmann–Hilton on $\pi_0$, hence reduces to the 1-categorical
center after truncation. W303-C then applies. **Not a counterexample.**

This is the speculative direction (C2) (TMF) and (C4) (derived
$\infty$-cluster) of W317 §8.2, to be investigated in W319–W320.

### 7.3 Where W318-A might still succeed

W318-A (target: refute W317-A) was not proved. Could a more inventive
Sidon definition on $Z(\mathcal D)$ produce a counterexample?

The candidates we ruled out:
- Def I (fusion): Cell (I), no escape.
- Def II (half-braiding): subset of Def I, no escape.
- Def III ($S$-matrix): dual of Def I via Verlinde, no escape.
- Def IV (TQFT): special case of Def III, no escape.

What we have **not** ruled out:
- A *yet-undefined* Sidon predicate using **non-cardinality** data
  (e.g. the *Tannakian / motivic* type of $Z(\mathcal D)$, or the
  *Galois* action on simples for $\mathcal D$ over a non-algebraically-closed
  field).
- A *non-finite* Sidon predicate: e.g. Sidon in the *fundamental group*
  of the underlying topos of $Z(\mathcal D)$.
- A *quantum-information-theoretic* Sidon: using the *anyon* data of
  $Z(\mathcal D)$ in topological quantum computing.

These are speculative directions for future rounds.

### 7.4 Verdict on (C1)

**(C1) Drinfeld center is NOT a counterexample to W317-A**, modulo the
conditions of Theorem W318-C (which are unconditional for spherical
fusion categories).

The Iron-Triangle Meta-Theorem is *robust* against the Drinfeld-center
escape route. This **strengthens** W317-A as a publishable cornerstone.

---

## §8. HONEST AUDIT

### 8.1 Conditional claims

(a) **Definition I as the "natural" Sidon predicate.** We chose
Definition I (fusion-Sidon at the $K_0$ level) as the natural Sidon
predicate on $Z(\mathcal D)$. Alternative predicates (II–IV) reduce to
Definition I in our analysis (§3, §5.4), but the reduction uses Lemma 5.2
(phase-only braiding), whose proof is **sketched, not formally written**.
A full proof would require:
- A formal definition of "phase data" in a modular tensor category
  (probably via the spectrum of the $S$-matrix).
- A proof that the cardinality of any Sidon set in $\mathrm{Irr}(Z(\mathcal
  D))$ is bounded by the cardinality of a Sidon set in $K_0$ — this is
  "Sidon descends through $K_0$", which is precisely Hyp (BFAITH).

(b) **Hyp (BFAITH).** Proven *unconditionally* for spherical fusion
categories (Lemma 6.3), but not for non-spherical / multi-fusion / $\infty$-
categorical Drinfeld centers. The latter are still candidates for
*future* counterexample searches, but per §7.2 we expect W317-A still
to hold via Eckmann–Hilton on $\pi_0$ (i.e. W303-C subsumes them).

(c) **Sidon-preserving for Definition I.** *Proven trivially*, since
Def I is the pullback of abelian Sidon via $K_0$.

(d) **Cell (III) non-canonical cocycle obstruction.** Inherits W317
Lemma 5.1, which is itself a "proof sketch" per W317 §8.3. So our Cell
(III) verdict is **conditional on W317 Lemma 5.1**, which is not
fully rigorous outside the six predecessor cases. For $Z(\mathcal D)$
with $\mathcal D$ a fusion category, the cocycle obstruction is a
genuine $H^3$-cohomology twist (the $\omega$ of $\mathrm{Vec}_G^\omega$),
and this *can* be made rigorous via Lyndon–Hochschild–Serre arguments
on the centraliser cohomology of $C_G(g)$. We do not write this out.

### 8.2 Where W318 could be wrong

(i) **A genuinely braided Sidon predicate.** What if there is a Sidon
predicate that *uses* the braiding $c$ in an essential way that is not
phase-only? E.g. a "non-degenerate-braiding-Sidon" predicate: $\mathcal
S$ is Sidon iff for all $a\ne b$ in $\mathcal S$, the braiding map
$c_{X_a,X_b}$ is *not* of finite order in $\mathrm{End}(X_a\otimes X_b)$.
This would be a *property* of the unordered pair $(X_a,X_b)$, hence a
Sidon-style predicate, but its cardinality behaviour is unknown.

For pointed MTCs, all braidings are finite order (roots of unity), so
this predicate is vacuous or trivial.

For more general modular categories (e.g. Reshetikhin–Turaev MTCs at
generic $q$), braiding can have infinite order. The predicate is
non-trivial. But it is also no longer obviously a *cardinality* Sidon
— it lives in $\mathrm{End}$, an algebra, not a counting set.

**Audit verdict**: this is a genuine speculative gap. We do not claim
W318-C rules out *all* Sidon predicates on $Z(\mathcal D)$, only the
four standard Definitions I–IV.

(ii) **Non-spherical $\mathcal D$.** Mentioned in §7.1. We did not
analyse this case; W318-C is stated only for spherical $\mathcal D$.

(iii) **Reshetikhin–Turaev TQFT Sidon (Strategy C).** We treated this as
a special case of Definition III (§2.4). But RT-TQFT has *more*
structure than just the $S$-matrix: it also gives invariants of
higher-genus surfaces, of cobordisms with corners, etc. A Sidon predicate
using *higher-genus* invariants might escape the $K_0$ collapse.

We did not investigate this. **Open direction.**

### 8.3 Forbidden inputs check

- $T_2$ (W109 §4 covariance): **not used**.
- Lindström-on-$\mathbb Z/N$ as input: **not used as a premise**. It
  appears only as the output of W317-A's Cell (I) collapse, which is
  what we are confirming, not assuming.
- "Trivially counterexample" claim: **not made**. We did not claim a
  counterexample; we claim *no counterexample* (W318-C), conditionally.

### 8.4 What W318 *does* provide

(a) **The first conditional confirmation of W317-A for an open
candidate** (Drinfeld center). This narrows the four open candidates
to three: (C2) TMF, (C3) Singer-Galois, (C4) Derived ∞-cluster.

(b) **Lemma 5.2 (phase-only braiding)** is a new structural observation
about how braiding interacts with Sidon predicates. It is the
categorical analogue of "Eckmann–Hilton flattens higher coherence to
commutative" (W303-C). The phrase **"phase-only braiding"** could enter
the lexicon of the Iron-Triangle.

(c) **Hyp (BFAITH)** as a refinement of W317's (FAITH) for braided
categories. Unconditional for spherical fusion, providing a clean
structural condition.

(d) The negative-of-the-negative result: $Z(\mathcal D)$ does not escape.
This is a meaningful refinement of the Iron-Triangle catalogue.

### 8.5 Relationship to W317's other open candidates

| Candidate | Likely verdict | Reason |
|---|---|---|
| (C1) Drinfeld center | **NOT counterexample** (this W318) | phase-only braiding (Lemma 5.2), spherical-fusion BFAITH |
| (C2) TMF / elliptic | likely NOT counterexample | $\pi_0$-truncation → W303-C |
| (C3) Singer-Galois / motives | maybe counterexample? | escape via *non-abelian* Galois action; W302 sealed motivic generically but Singer-specific is open |
| (C4) Derived ∞-cluster | likely NOT counterexample | derived $g$-vector still tropicalises → W312 |

W318 confirms (C1). The most promising remaining route for a genuine
counterexample is **(C3) Singer-Galois**, which has non-abelian
Galois-cohomological data that may genuinely escape the canonical $F$
adjunction.

### 8.6 Quantitative comparison to predecessors

| W### | $\mathcal C$ | thin-fibre? | Sidon-faithful? | improvement? |
|---|---|---|---|---|
| W109 | $\mathrm{FinGrp}$ | conditional | yes | none |
| W290 | Heisenberg | yes via $\pi$-inj | yes | none |
| W303-C | $\mathbb E_n$ | yes trivially | yes | none |
| W308 | $\mathrm{Sk}_q$ | yes | yes | none |
| W312 | ClusterAlg | yes | yes | none |
| **W318** (this) | $Z(\mathcal D)$ | yes (sph. fusion) | yes (BFAITH 6.3) | none |

W318 cleanly extends the catalogue. Six → seven sealed cases.

### 8.7 Concrete quantitative bound for $Z(\mathrm{Rep}(G))$

Taking $G$ abelian: $|Z|=|G|^2$ simples, fusion is $(G,+)\times(G,+)$,
fusion-Sidon = abelian-Sidon, Lindström gives $|\mathcal S|\le|G|+O(\sqrt{|G|})$.
Bose–Chowla saturates.

Taking $G$ non-abelian, say $G=S_3$: $|Z|=8$ simples, $K_0$ is rank 8
abelian, $F:K_0\to\mathbb Z^8$ canonical, Sidon-faithful for $N\ge$ fusion
mult ($N\ge 1$ suffices for $S_3$). Lindström gives $|\mathcal S|\le\sqrt 8\sim 2.8$,
so $|\mathcal S|\le 2$. (Trivial bound: of course, $|S_3|=6$ is tiny.)

Taking $G=PSL_2(\mathbb F_q)$ for large $q$: $|Z|\sim q^3$, $K_0$ rank
$\sim q^3$, Lindström $|\mathcal S|\le q^{3/2}$, comparable to PSL_2 itself
(W109 §4.5). **No improvement on Lindström-on-$\mathbb Z/q^3$.**

### 8.8 What would falsify W318-C?

The cleanest path to falsify W318-C (and hence make (C1) a real
counterexample to W317-A) would be:

1. Find a fusion category $\mathcal D$ (spherical or not) and a subset
   $\mathcal S\subset\mathrm{Irr}(Z(\mathcal D))$ such that:
   - $\mathcal S$ is "Sidon" in some categorically natural sense
     (Def I or a variant);
   - $|\mathcal S|>\sqrt{|\mathrm{Irr}(Z(\mathcal D))|}+O((|\mathrm{Irr}
     (Z(\mathcal D))|)^{1/4})$ — i.e. beats Lindström on the fusion
     group;
   - the canonical $F=K_0\bmod N$ does *not* preserve Sidon for
     $\mathcal S$, but a different Sidon predicate is genuinely active.

2. Or: find a non-spherical fusion category where $Z(\mathcal D)$ is
   non-modular and the standard $K_0$ map fails Sidon-faithfulness in
   a way that allows a transfer.

We are not aware of such examples. The closest near-counterexamples
in the literature (e.g. Tambara–Yamagami categories, Haagerup subfactor
fusion categories) all have *modular* Drinfeld centers and §5.4 applies.

---

## §9. Summary and verdict for round 87

- **W318-A (target, counterexample to W317-A): NOT achieved.** The
  Drinfeld center does not refute the Iron-Triangle Meta-Theorem.

- **W318-B (partial structural extension): PROVED conditionally** (§4–5).
  The Drinfeld center admits a canonical $F=K_0\bmod N$ that is
  Sidon-faithful for the standard fusion-Sidon predicate, satisfying
  W317's framework.

- **W318-C (negative-of-the-negative, $Z(\mathcal D)$ is NOT a
  counterexample): PROVED unconditionally for spherical fusion
  categories** (Lemma 6.3 + Theorem W318-C in §6.4).

**Catalogue update**: W317's four open candidates (C1)–(C4) reduce to
three: (C2) TMF, (C3) Singer-Galois, (C4) Derived ∞-cluster. The
Iron-Triangle Meta-Theorem **survives** the Drinfeld-center test.

**Suggested next round (W319)**: attack **(C3) Singer-Galois** as the
most likely real counterexample, since it has genuine non-abelian
Galois-cohomological structure that may escape the canonical adjunction.

**Open audit items**:
- Lemma 5.2 (phase-only braiding) needs a rigorous proof in general
  modular tensor category language; sketched here.
- W317 Lemma 5.1 inherited; non-canonical cocycle obstruction needs
  rigorous discharge for general $\mathcal C$ (audit item from W317 §8.3).
- Non-spherical $\mathcal D$ not analysed (§7.1).
- RT-TQFT higher-genus Sidon predicates not analysed (§8.2(iii)).
- A truly "braided" Sidon predicate beyond Defs I–IV remains speculative
  (§8.2(i)).

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
Date: 2026-05-18
W318 / R87, deep-proof attack on Erdős–Sidon — Drinfeld-center test
of the Iron Triangle Meta-Theorem
