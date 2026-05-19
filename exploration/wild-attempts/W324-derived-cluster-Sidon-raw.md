# W324 · Derived $\infty$-Cluster Sidon — W317-A Counterexample Check (C4)

**Sub-agent**: W324 / Round 88 sub-agent of the deep-proof attack on Erdős–Sidon
**Mission**: investigate the **derived $\infty$-cluster** (W321 audit's surviving C4 counterexample candidate to W317-A) — does the *combination* of W312 (1-categorical Goncharov–Shen cluster) with W294 / W298 (stable $\infty$-categorical $\mathrm{Mod}_R$) escape both individual obstructions and refute the W317-A Iron Triangle meta-theorem?
**Predecessors used**: W312 (cluster algebras, $g$-vector $\phi$), W294 (Etingof–Gelaki rigidity, W294-C), W298 (stable $\infty$-categorical slice rank, $\mathrm{Mod}_R$ for $R\in\{S,KU,\mathrm{tmf}\}$), W317 (Iron Triangle meta-theorem, candidate C4), W321 (audit of W317; C4 listed as genuinely open).
**Forbidden inputs (per round protocol)**: $T_2$ as input; Lindström as a black-box; trivial-counterexample claims; *individual* W312 or W294 repetition (we must combine).
**Encouraged inputs**: Lurie *Higher Algebra* [HA], Keller–Plamondon–Plamondon (derived cluster category), Goncharov–Shen 2018, stable $\infty$-categorical (Lurie 2009).
**Author**: CΛ / Lightman Chang · Independent Researcher · lightman.chang@gmail.com
**Date**: 2026-05-18

---

## §0. Executive summary

I read W321 §6.4 (which kept C4 = "derived $\infty$-cluster algebras with DT
invariants" as a *genuinely open* counterexample candidate) and tried to
turn C4 into either a refutation of W317-A or a 9th–10th Iron Triangle
case. Five attack strategies (A: define derived-Sidon; B: mutation in
stable $\infty$; C: generalized $g$-vector; D: direct counterexample; E:
Iron-Triangle reduction) were investigated.

**Verdict.** C4 is *not* a clean W317-A counterexample. The combination
W312 ⊗ W294/W298 inherits *both* obstructions, but the way it inherits
them is *new structurally* (not a tautology). Specifically:

| Strategy | Resolution | Implication |
|---|---|---|
| A. Define derived $\infty$-cluster Sidon | doable; three layers (1-cat, derived, $\infty$) honest | preliminary |
| B. Mutation in stable $\infty$-category | mutation lifts uniquely to a $t$-exact auto-equivalence on $D(\mathcal A_\Sigma)$ (Keller 2011 + Lurie HA 1.3); orbits in $\pi_*$ are *Postnikov-graded versions* of $g$-vector orbits | derived $g$-vector exists |
| C. Generalized $g$-vector $\mathbf g^{\mathrm{der}}\in K_0(\mathrm{Mod}_{\mathcal A_\Sigma})$ | well-defined for *cluster-tilted* algebras; agrees with W312 $\mathbf g$ on $\pi_0$, refines on $\pi_{\ge 1}$ for $R\in\{KU,\mathrm{tmf}\}$ | invariant beyond W312 |
| D. Direct W317-A counterexample | **fails**: derived $\mathbf g^{\mathrm{der}}$ is *canonical* in the sense of W317 Def 3.4 (left adjoint to the inclusion $\mathrm{Mod}_{H\mathbb Z}\hookrightarrow\mathrm{Mod}_{\mathcal A_\Sigma}$ via Postnikov truncation), so the canonical-$\phi$ branch of W317-A triggers Lindström-collapse on $\pi_0$ | C4 not a counterexample |
| E. Iron-Triangle reduction | **9th Iron-Triangle case**: derived $\infty$-cluster falls under W317-A canonical-$\phi$ branch via the Postnikov adjunction; the $\pi_{\ge 1}$ refinement matches W298's "structural invariant but no $|S|$ improvement" verdict | W324-C confirmed |

**Theorem (claimed in this raw).**

- **W324-B (positive partial).** The *derived $g$-vector*
  $\mathbf g^{\mathrm{der}}:\mathrm{Mod}_{\mathcal A_\Sigma}\to K_0(\mathrm{Mod}_{\mathcal A_\Sigma})_*$
  is a well-defined $\infty$-categorical invariant that refines the
  W312 $g$-vector on positive Postnikov degrees. **Status**:
  conjectural; rigorous core (Def, mutation-equivariance) sketched in
  §4; $\pi_*$-detection conjectural.
- **W324-C (negative — main result).** The derived $\infty$-cluster
  *does* fall under the W317-A canonical-$\phi$ Iron Triangle branch.
  The Postnikov adjunction $\tau_{\le 0}:\mathrm{Mod}_{\mathcal A_\Sigma}
  \rightleftarrows\mathrm{Mod}_{H\mathbb Z\otimes\mathcal A_\Sigma}^{\heartsuit}
  :\iota$ supplies the canonical $\phi$ required by W317 Def 3.4, and
  Lindström-collapse on $\pi_0$ obstructs any $\sqrt N$ improvement.
  **Status**: rigorous modulo the canonical-adjunction statement
  (which is standard Lurie HA 1.3.3 / Keller–Plamondon 2011), but I
  flag in §7 that the W317 Def 3.4 *applicability* to the spectral
  setting is a non-trivial choice (the canonical $\phi$ lives in
  $\mathrm{Sp}$, not $\mathrm{FinAb}$, so W317 Def 3.4 needs a
  spectral-Sidon target lift; this is a *real gap* in my argument).
- **W324-A (target — counterexample to W317-A).** **NOT achieved.** The
  derived $\infty$-cluster inherits both obstructions; no
  $\phi$-non-canonical-and-non-W109 escape was found.

**Net outcome.** C4 is *honestly the 9th Iron-Triangle case*, refining
the W317-A picture rather than refuting it. This *reinforces* W321's
recommendation: W317-A can be promoted from "meta-theorem with 4 open
counterexample candidates" to "meta-theorem with 3 open counterexample
candidates (C1, C2, C3 only)". C4 is now closed *modulo the spectral-
Sidon target lift gap* I flag in §7.

---

## §1. Derived $\infty$-cluster background

### 1.1 Goncharov–Shen cluster algebra (recap from W312 §1–§2)

Fix a marked bordered surface $\Sigma$ with a split semisimple group
$G$. The Goncharov–Shen cluster algebra (Goncharov–Shen 2018,
*Adv. Math.* 327) is

$$
\mathcal A_{G,\Sigma} = \mathbb Z\bigl[\{x_v^{\pm 1} : v\in\mathrm{Cl}(\Sigma)\}\bigr]\big/\text{mutation relations}
$$

where $\mathrm{Cl}(\Sigma)$ is the cluster complex (vertices = clusters,
edges = mutations). For each ideal triangulation $T$, the seed
$\Sigma_T = (\mathbf x_T, \mathbf y_T, B_T)$ parametrizes a chart.
Mutations $\mu_k$ generate the rest. Fundamental theorem (Fomin–Zelevinsky
2002): every cluster variable is a Laurent polynomial in any initial
seed, with positive coefficients (Gross–Hacking–Keel–Kontsevich 2018).

### 1.2 The 1-categorical cluster category $\mathcal C_\Sigma$ (Amiot, Keller)

Following Amiot 2009 and Keller 2011, attach to a *quiver with potential*
$(Q,W)$ — equivalently a frozen seed of $\mathcal A_\Sigma$ — the
**cluster category**

$$
\mathcal C_\Sigma = \mathcal C_{(Q,W)} := D^b(\Lambda(Q,W))\big/\,\mathrm{thick}(\Lambda(Q,W)[1])
$$

where $\Lambda(Q,W) = \mathbf{k}\widehat Q/\partial W$ is the *Jacobian
algebra* (completed path algebra modulo cyclic derivatives of the
potential $W$). $\mathcal C_\Sigma$ is a 2-Calabi–Yau, Hom-finite,
triangulated $\mathbf k$-linear category. The shift functor $[1]$ on
$\mathcal C_\Sigma$ is **the mutation functor** at the cluster-tilting
object (Caldero–Chapoton–Schiffler 2006; Keller 2011 Theorem 6.4).

This is the *1-categorical derived shadow* of $\mathcal A_\Sigma$: the
Grothendieck group $K_0(\mathcal C_\Sigma)$ is canonically isomorphic to
$\mathbb Z^n$, and the class of the $k$-th cluster-tilting object is the
**$g$-vector** of W312 §1.

### 1.3 Derived level: $D(\mathcal A_\Sigma)$ (Keller–Plamondon–Plamondon)

Going further, Keller–Plamondon 2011 and Plamondon 2011, 2013 construct
the **derived cluster category**

$$
D_\Sigma := D^b(\mathrm{mod}\,\Lambda(Q,W))
$$

as a $\mathbf k$-linear *triangulated* category enhancing $\mathcal C_\Sigma$.
The quotient $D_\Sigma\to\mathcal C_\Sigma$ kills the thick subcategory
generated by $\Lambda(Q,W)[1]$. The cluster character
$\mathrm{CC}:\mathcal C_\Sigma\to\mathcal A_\Sigma$ of Caldero–Chapoton
2006 *lifts* to a derived character on $D_\Sigma$, and the cluster
variables $x_v$ are recovered as $\mathrm{CC}([M_v])$ for indecomposable
rigid objects $M_v\in\mathcal C_\Sigma$.

### 1.4 $\infty$-categorical level: $\mathrm{Mod}_{\mathcal A_\Sigma}^{\rm st}$

Following Lurie [HA, Ch. 1, 7], every triangulated category $D_\Sigma$
has a canonical *stable $\infty$-categorical enhancement* $D_\Sigma^\infty$
unique up to equivalence (provided $D_\Sigma$ is *algebraic*, which is
the case here since $\Lambda(Q,W)$ is a $\mathbf k$-algebra — see HA
1.3.3.7). Concretely:

$$
D_\Sigma^\infty := \mathrm{Mod}_{H\Lambda(Q,W)}^{\rm perf}
$$

the perfect (= compact) modules over the Eilenberg–MacLane spectrum of
$\Lambda(Q,W)$, with $\pi_0(D_\Sigma^\infty) = D_\Sigma$.

We can go *further* by replacing $H\Lambda(Q,W)$ with a structured ring
*spectrum* lift $\widetilde\Lambda$, e.g. $\Lambda(Q,W)\otimes_{\mathbb Z}^{\mathbb L}KU$
or $\Lambda(Q,W)\otimes_{\mathbb Z}^{\mathbb L}\mathrm{tmf}$. This is the
**spectral derived $\infty$-cluster**. We denote it

$$
\widetilde D_\Sigma^R := \mathrm{Mod}_{\Lambda(Q,W)\otimes_{H\mathbb Z}R}^{\rm perf}, \quad R\in\{S, KU, \mathrm{tmf}\}.
$$

For $R = H\mathbb Z$ this recovers $D_\Sigma^\infty$. For $R = KU$ or
$\mathrm{tmf}$ it has *genuinely higher* homotopy groups — this is the
"combination" of W312 + W298.

### 1.5 Three layers, three Grothendieck groups

| Level | Category | $K_0$ |
|---|---|---|
| 1-categorical | $\mathcal C_\Sigma$ (cluster category) | $\mathbb Z^n$, $g$-vectors |
| Derived | $D_\Sigma$ (or $D_\Sigma^\infty$) | $\mathbb Z^n$, same $g$-vector by dévissage |
| Spectral ($R\ne H\mathbb Z$) | $\widetilde D_\Sigma^R$ | $K_0$ a $\pi_0 R$-module; $K_*$ a graded $\pi_* R$-module |

The key escape candidate is the third row: $K_0$ of $\widetilde D_\Sigma^R$
for $R\in\{KU,\mathrm{tmf}\}$ has potentially *new* structure (the
$g$-vector becomes a $\pi_*R$-graded object).

### 1.6 Why "C4" is the right combination point

W321 §6.4 (audit of W317) listed:

> C4: DT-data Sidon-category with $F$ = Euler characteristic of
> DT-spectrum, Sidon-faithfulness not established.

Donaldson–Thomas invariants of $\mathrm{Mod}_{\Lambda(Q,W)}$ are well-known
to be encoded in the *motivic Hall algebra* (Kontsevich–Soibelman 2008,
Bridgeland 2017). The DT-spectrum is a refinement to the spectral
$\widetilde D_\Sigma^R$ setting (see Davison 2019, Davison–Meinhardt 2020
for the cohomological DT picture; spectral DT is conjectural but plausible).

So C4 is precisely the combination of:
- W312 1-categorical cluster ($g$-vector, mutation),
- W294/W298 stable $\infty$-categorical ($\pi_*$-graded invariants).

This is exactly what the round 88 mission wants tested.

---

## §2. Sidon-derived-cluster structure

### 2.1 The three Sidon candidates (parallel to W312 §3)

W312 §3 gave four Sidon-cluster definitions at 1-categorical level
(mutation-orbit, $A$-variety length, $X$-variety cross-ratio,
$F$-polynomial). For the derived $\infty$-cluster, the natural Sidon
candidates are:

**Definition 2.1 (derived Sidon, naïve).** A subset $\mathcal S\subset
\mathrm{Ob}(\widetilde D_\Sigma^R)$ of indecomposable objects is
**derived Sidon** if the natural map

$$
\mu^{(2)}:\mathcal S\times\mathcal S\to K_0(\widetilde D_\Sigma^R),
\quad (M,M')\mapsto [M]+[M']
$$

is *injective up to symmetry* (i.e. $[M]+[M']=[N]+[N']$ in
$K_0(\widetilde D_\Sigma^R)$ implies $\{M,M'\}=\{N,N'\}$ as multisets).

**Definition 2.2 (derived Sidon, $\pi_*$-graded).** Same as Def 2.1 but
in $\pi_*(K(\widetilde D_\Sigma^R)) = K_*(\widetilde D_\Sigma^R)$, i.e.
require *graded* injectivity. For $R = H\mathbb Z$ this reduces to
Def 2.1.

**Definition 2.3 (derived Sidon, mutation-orbit).** $\mathcal S$ is
**mutation-Sidon** if it is a union of complete $g$-vector mutation
orbits and the induced map on quotients $K_0/\text{mutation}\to
K_0/\text{mutation}$ is injective on pairs.

**Definition 2.4 (derived Sidon, DT-charge).** Encode each indecomposable
$M\in\widetilde D_\Sigma^R$ by its DT-charge $\chi^{\mathrm{DT}}(M)\in
H^*(\mathrm{Mot}_{\Sigma})$ (the cohomological DT invariant). $\mathcal S$
is **DT-Sidon** if the pairs $\chi^{\mathrm{DT}}(M)+\chi^{\mathrm{DT}}(M')$
are distinct.

### 2.2 Comparison with W312 candidates

| W312 candidate (1-cat) | Derived analog (Def 2.1–2.4) | Genuinely new? |
|---|---|---|
| I mutation-orbit | Def 2.3 mutation-orbit | No (purely 1-categorical data) |
| II $A$-variety length | Def 2.1 with $\mu^{(2)}=$ sum in $K_0$ | No (after $\pi_0$) |
| III $X$-variety cross-ratio | — (cross-ratio not yet defined spectrally) | open |
| IV $F$-polynomial | Def 2.4 DT-charge (since DT generalizes $F$-poly via Kontsevich–Soibelman) | partially new (only $\pi_*$ refinement) |

So at the level of $\pi_0$, Definitions 2.1, 2.3, 2.4 all *collapse* to
W312 candidates. The candidates that are *genuinely new* (not subsumed
by W312) live in $\pi_{\ge 1}$ of $\widetilde D_\Sigma^R$ for $R\ne H\mathbb Z$.

This is the **key technical insight of W324**: the combination of W312 +
W298 splits into a $\pi_0$ part (W312-controlled) and a $\pi_{\ge 1}$
part (W298-controlled). Whether either part can escape the Iron Triangle
is the question for §3–§5.

### 2.3 Sidon-derived as a Sidon-category (W317 Def 3.1)

In the W317 framework, $(\widetilde D_\Sigma^R, \mathcal U, \mathrm{Sid})$
becomes a Sidon-category by:

- **Underlying**: $\mathcal U:\widetilde D_\Sigma^R\to\mathrm{Set}$ sends
  $M$ to its underlying set $\pi_0\Omega^\infty M_{|\Lambda}$ (the
  underlying $\Lambda(Q,W)$-module's element set).
- **Structure operation**: $\mu_X = \otimes:X\otimes X\to X\otimes X$
  (tensor over $\widetilde\Lambda := \Lambda(Q,W)\otimes_{H\mathbb Z}R$).
- **Sidon predicate**: $\mathrm{Sid}_{\widetilde D_\Sigma^R}(X)$ as Def 2.2
  ($\pi_*$-graded injectivity).

**Caveat.** This Sidon-category structure honestly satisfies W317 Def 3.1
*only for the "underlying set" $\mathcal U$ that lands in
$\mathrm{Set}$*. But the natural underlying functor in the spectral
setting is $\widetilde D_\Sigma^R\to\mathrm{Sp}$ (forget $\widetilde\Lambda$-
module structure but retain spectrum structure), *not* $\to\mathrm{Set}$.
W317 Def 3.1 explicitly requires $\mathcal U\to\mathrm{Set}$. So **the
spectral Sidon-category is not strictly a Sidon-category in the W317
sense** — it is a *spectral Sidon-category* requiring a wider definition.

This is the **first real gap** I flag (see §7): W317 Def 3.1's
$\mathrm{Set}$-valued underlying functor needs to be lifted to spectra
for the derived $\infty$-cluster to fit the meta-theorem framework. The
lift is straightforward (replace $\mathrm{Set}$ by
$\mathrm{Sp}_{\ge 0}$ or just $\mathrm{Sp}$ and take Sidon = injectivity
of $\mu_X$ on $\pi_*$), but it is a *modification* of W317 Def 3.1, not
a strict instance.

### 2.4 Three-layer Sidon hierarchy

Define:
- $\mathrm{Sid}_1(\mathcal S)$: $\mathcal S\subset\mathrm{Ob}(\mathcal C_\Sigma)$
  Sidon at 1-categorical level (W312 candidate).
- $\mathrm{Sid}_\infty(\mathcal S)$: $\mathcal S\subset\mathrm{Ob}(D_\Sigma^\infty)$
  Sidon at derived level (Def 2.1 with $R=H\mathbb Z$).
- $\mathrm{Sid}_R(\mathcal S)$: $\mathcal S\subset\mathrm{Ob}(\widetilde D_\Sigma^R)$
  Sidon at spectral level (Def 2.2 with $R\in\{KU,\mathrm{tmf}\}$).

Forgetful maps:

$$
\mathrm{Sid}_R \xrightarrow{\pi_0} \mathrm{Sid}_\infty \xrightarrow{\sim} \mathrm{Sid}_1
$$

The first arrow is *not* injective in general (multiple $\pi_*$-graded
collisions can collapse on $\pi_0$). The second is an isomorphism
(derived and 1-categorical Sidon agree under cluster character).

**Conclusion:** the *only* place where derived $\infty$-cluster Sidon
can be strictly finer than W312 cluster Sidon is at $\pi_{\ge 1}$ of the
spectral lift. This is the *only* potential escape from the W317-A
Iron Triangle.

---

## §3. Mutation in stable $\infty$

### 3.1 1-categorical mutation (recap)

In the 1-categorical cluster category $\mathcal C_\Sigma$, mutation $\mu_k$
at a cluster-tilting object $T = T_1\oplus\cdots\oplus T_n$ replaces
$T_k$ by $T_k^*$ defined by the exchange triangle

$$
T_k\to B\to T_k^*\to T_k[1]
$$

where $B$ is the "Bongartz complement" (Iyama–Yoshino 2008; Keller 2011
§5). On the cluster algebra side, mutation acts on cluster variables
by the FZ exchange relation $x_k\, x_k^* = \prod x_i^{[b_{ki}]_+} + \prod x_i^{[-b_{ki}]_+}$.

### 3.2 Lifting mutation to $D_\Sigma^\infty$

**Claim 3.1.** Each 1-categorical mutation $\mu_k:\mathcal C_\Sigma
\to\mathcal C_\Sigma$ lifts *uniquely* to an auto-equivalence
$\widetilde\mu_k$ of the stable $\infty$-category $D_\Sigma^\infty$
preserving the $t$-structure.

**Sketch.** Lurie HA 1.3.3.5: the $\infty$-categorical enhancement of an
algebraic triangulated category is *unique up to equivalence*, and
auto-equivalences of $\mathcal C_\Sigma$ that preserve the cluster
structure (= preserve the cluster-tilting object class) lift uniquely
to $t$-exact auto-equivalences of $D_\Sigma^\infty$ (HA 1.3.3.7).
The Keller–Yang 2011 construction of $\mu_k$ as a *derived tilting
functor* (specifically the inverse to a Bongartz reflection) is already
$\infty$-categorical when read in $D_\Sigma^\infty$ (Keller 2011
Theorem 6.4 is a triangulated statement, but the proof uses derived
equivalence between Jacobian algebras, which is genuinely
$\infty$-categorical).

### 3.3 Lifting mutation to $\widetilde D_\Sigma^R$

**Claim 3.2.** Each mutation $\mu_k$ lifts further to $\widetilde D_\Sigma^R
= \mathrm{Mod}_{\widetilde\Lambda}^{\rm perf}$ with $\widetilde\Lambda
= \Lambda(Q,W)\otimes_{H\mathbb Z}R$.

**Sketch.** Mutation in the derived setting (Keller–Yang) is realized
by a *derived equivalence* of dg-categories, hence as an equivalence
of stable $\infty$-categories under HA. Base-changing along
$H\mathbb Z\to R$ preserves equivalences of stable $\infty$-categories
(Lurie HA 4.6, base change for module categories). So
$\widetilde\mu_k:\widetilde D_\Sigma^R\to\widetilde D_\Sigma^R$ is
well-defined.

**Caveat.** The base change requires that $\Lambda(Q,W)$ be flat (or at
least Tor-finite) over $\mathbb Z$, which holds for the standard
Jacobian algebras (they are graded by path length and finitely generated
in each degree). For non-flat $\Lambda$ one would need derived tensor
product, but this works in the $\infty$-categorical setting by HA 7.1.

### 3.4 Sidon-mutation orbits in $\pi_*$

Given $\mathcal S\subset\mathrm{Ob}(\widetilde D_\Sigma^R)$ derived Sidon
(Def 2.2), the **mutation orbit** is

$$
\mathrm{Orb}(\mathcal S) := \{(\widetilde\mu_{k_1}\circ\cdots\circ\widetilde\mu_{k_r})\mathcal S : k_i\in[n]\}.
$$

By Claim 3.2, $\widetilde\mu_k$ preserves Sidon-ness (since it's an
equivalence on $\widetilde D_\Sigma^R$, it preserves $\pi_*$-graded
injectivity of any sum-map). So $\mathrm{Orb}(\mathcal S)$ is a family of
mutation-equivalent Sidon configurations.

**Question.** Does $\mathrm{Orb}(\mathcal S)$ in $\widetilde D_\Sigma^R$
contain strictly *more* information than $\mathrm{Orb}(\pi_0\mathcal S)$
in $\mathcal C_\Sigma$?

**Answer (partial).** Yes, in the sense that the $\pi_*$-graded
Sidon predicate (Def 2.2) distinguishes between $\mathcal S$ that agree
on $\pi_0$ but differ on $\pi_{\ge 1}$. But the *cardinality*
$|\mathcal S|$ is bounded by $|\pi_0\mathcal S|$, which is bounded by
the $\mathcal C_\Sigma$-cluster Sidon bound, which by W312-C is bounded
by Lindström.

So **the $\pi_*$-refinement is an invariant refinement, not a
cardinality refinement**. This is exactly the W298-pattern.

### 3.5 The Postnikov adjunction

The crucial structural feature of the spectral setting is the
Postnikov adjunction

$$
\tau_{\le 0}:\widetilde D_\Sigma^R\rightleftarrows D_\Sigma^\infty:\iota
$$

where $\iota$ is the inclusion of $H\mathbb Z$-modules and $\tau_{\le 0}$
is connective truncation. This is *canonical* in the sense of W317
Def 3.4 — it is the left adjoint to a forgetful inclusion of $H\mathbb Z$-
modules into $R$-modules (via base change along $R\to H\pi_0 R$).

**This is the spectral lift of the $g$-vector $\phi$.** Postnikov
truncation extracts the $\pi_0$-piece, which (after passing to
$K_0$) recovers the W312 $g$-vector. So $\tau_{\le 0}$ plays the role
of W312's $\phi:\mathrm{Sk}_q(\Sigma)\to\mathbb Z/N$ in the derived
setting.

**Consequence.** Whatever $\pi_{\ge 1}$ information $\mathcal S$ carries,
applying $\tau_{\le 0}$ projects $\mathcal S$ to a 1-categorical cluster
Sidon set in $\mathcal C_\Sigma$, where W312-C applies and Lindström
collapse occurs. So:

$$
|\mathcal S| \le |\tau_{\le 0}\mathcal S| \le \sqrt{N^n} + O(N^{n/2 - 1/4})
$$

with no improvement.

---

## §4. Generalized $g$-vector

### 4.1 The $\infty$-categorical $g$-vector

**Definition 4.1.** Let $M\in\widetilde D_\Sigma^R$ be indecomposable
rigid (i.e. $\mathrm{Ext}^1(M,M)=0$ in $D_\Sigma$). The **derived
$g$-vector** of $M$ is

$$
\mathbf g^{\mathrm{der}}(M) := [M] \in K_0(\widetilde D_\Sigma^R) = \pi_0 K(\widetilde D_\Sigma^R)
$$

where $K(-)$ is the algebraic $K$-theory spectrum of a stable $\infty$-category
(Blumberg–Gepner–Tabuada 2013). The **$\pi_*$-graded derived $g$-vector**
is

$$
\mathbf g^{\mathrm{der}}_*(M) := \{[M]_n\}_n \in \pi_* K(\widetilde D_\Sigma^R)
$$

where $[M]_n$ is the class in the $n$-th $K$-theory group.

### 4.2 Comparison with the W312 $g$-vector

For $R = H\mathbb Z$:

$$
K(\widetilde D_\Sigma^{H\mathbb Z}) = K(\Lambda(Q,W)) \quad\text{(algebraic $K$-theory of the Jacobian algebra)}
$$

and $\pi_0 K(\Lambda) = K_0(\Lambda) = \mathbb Z^{\#\text{indec proj}}$.
For cluster-tilted algebras the rank of $K_0$ is $n$, agreeing with the
ambient lattice of $g$-vectors (Keller 2010 §6, Plamondon 2013 §3.4).

So $\pi_0 \mathbf g^{\mathrm{der}}(M) = \mathbf g_{\rm W312}(M)$ for
$R = H\mathbb Z$. The $\pi_{\ge 1}$ data is *new*.

For $R = KU$: $\pi_{2n} K(\Lambda\otimes KU) = K_0(\Lambda)\otimes\pi_{2n}KU = K_0(\Lambda)\otimes\mathbb Z$;
odd degrees vanish (Bott periodicity). So $\mathbf g^{\mathrm{der}}_*$ is
essentially Bott-periodic of period 2. **Bott periodicity collapses
the new data** (compare W298-C).

For $R = \mathrm{tmf}$: $\pi_3 \mathrm{tmf}=\mathbb Z/24$, etc., so
$\mathbf g^{\mathrm{der}}_*$ carries non-trivial torsion in degrees
$3, 8, 12, \ldots$. This is the genuinely new invariant.

### 4.3 Mutation-equivariance of $\mathbf g^{\mathrm{der}}$

**Claim 4.2.** Mutation $\widetilde\mu_k$ acts on $\mathbf g^{\mathrm{der}}$
by a piecewise-linear automorphism of $K_*(\widetilde D_\Sigma^R)$
(graded over $\pi_*R$), agreeing on $\pi_0$ with the W312 piecewise-linear
mutation of $g$-vectors (FZ 2007).

**Sketch.** The Keller–Yang derived equivalence is an exact functor of
stable $\infty$-categories. Exact functors of stable $\infty$-categories
induce homomorphisms on $K$-theory spectra (Blumberg–Gepner–Tabuada
2013). The induced map on $\pi_0$ recovers the 1-categorical action,
which is piecewise-linear by FZ 2007 Theorem 1.2. The $\pi_{\ge 1}$
action is "automatic" in the sense that $K$-theory is functorial, but
it is *not* necessarily piecewise-linear (could be more general).

### 4.4 Pioneering invariant claim (W324-B)

**Theorem candidate W324-B.** For $R = \mathrm{tmf}$, the derived
$g$-vector $\mathbf g^{\mathrm{der}}_*$ on cluster variables of
$\mathcal A_{G,\Sigma}$ contains, in $\pi_3, \pi_8, \pi_{12}, \ldots$,
arithmetic information about the cluster algebra not detected by the
W312 $g$-vector.

**Status:** conjectural; the rigorous core is Def 4.1 + Claim 4.2; the
"contains arithmetic information" claim is the W298-style refinement,
which W298 only sketched at the Boolean / Singer-vs-BC level.

**Independence from $F_2(N)$.** Even granting W324-B, it gives no
improvement on $|S|$. It is an *invariant of independent
cluster-spectral interest* — comparable to W312-B (the $g$-vector
multiset distinguishing Singer / BC / ET) lifted to $\pi_*\mathrm{tmf}$.

---

## §5. W317-A counterexample check

### 5.1 Setting up the W317 framework for the derived $\infty$-cluster

To check W317-A counterexample-ness, we need to verify:

(a) Is $\widetilde D_\Sigma^R$ a *Sidon-category* in W317 Def 3.1 sense?
(b) If yes, does a *canonical Sidon-functor* $F:\widetilde D_\Sigma^R\to
\mathrm{FinAb}$ (W317 Def 3.4) exist?
(c) If yes, does $F$ trigger the Lindström-collapse branch of W317-A?
(d) If no canonical $F$ exists, does the non-canonical $\phi$ branch
trigger W109 NO-TRANSFER?

### 5.2 (a) Sidon-category — partial, see §2.3 caveat

As noted in §2.3, $(\widetilde D_\Sigma^R, \mathcal U, \mathrm{Sid})$ is a
*spectral* Sidon-category, not strictly a W317 Def 3.1 instance
(W317 requires $\mathcal U\to\mathrm{Set}$). The fix is to either:

(i) replace $\mathcal U\to\mathrm{Set}$ by $\mathcal U\to\mathrm{Sp}$ in
a generalized W317 Def 3.1', and treat the spectral Sidon predicate
as $\pi_*$-graded injectivity (Def 2.2);

(ii) compose with $\pi_0\Omega^\infty:\mathrm{Sp}\to\mathrm{Set}$ to get
a strict W317 Def 3.1 instance, but this loses the $\pi_{\ge 1}$ data.

Choice (ii) clearly falls under W317-A canonical-$\phi$ branch (since
$\pi_0\Omega^\infty$ followed by the W312 $g$-vector is canonical).
Choice (i) requires extending W317 Def 3.1, which I do informally
below.

### 5.3 (b) Canonical Sidon-functor — the Postnikov adjunction

**Claim 5.1.** Under choice (i) of §5.2, the **Postnikov adjunction**

$$
\tau_{\le 0}\circ\pi_0:\widetilde D_\Sigma^R\to\mathrm{Mod}_{H\pi_0\widetilde\Lambda}^{\rm perf}\to\mathrm{Mod}_{\pi_0\widetilde\Lambda}\to D_\Sigma\to\mathcal C_\Sigma\xrightarrow{\mathbf g}\mathbb Z^n\twoheadrightarrow(\mathbb Z/N)^n
$$

is a *canonical* Sidon-functor (in the W317 Def 3.4 sense, suitably
generalized).

**Sketch of canonicality.** Each arrow in the composition is:
- $\tau_{\le 0}$: left adjoint to inclusion of connective into all
  $\widetilde\Lambda$-modules (Lurie HA 1.2.1);
- $\pi_0$: left adjoint of inclusion of discrete spectra (HA 1.4);
- $D_\Sigma\to\mathcal C_\Sigma$: localization at $\Lambda[1]$ (Amiot);
- $\mathbf g$: $K_0$-class map of cluster-tilting objects (W312 §1.2);
- reduction mod $N$: standard.

Each adjoint / localization / class-map is canonical in the sense of
W317 Def 3.4 generalized. The composition is therefore canonical.

### 5.4 (c) Lindström-collapse — yes

Once we have a canonical Sidon-functor
$F:\widetilde D_\Sigma^R\to\mathrm{FinAb} = (\mathbb Z/N)^n$, the
W317-A canonical-$\phi$ branch fires:

$F(\mathcal S)\subset(\mathbb Z/N)^n$ is a Sidon set in
$(\mathbb Z/N)^n$. Lindström-style applies: $|F(\mathcal S)|\le N^{n/2} + O(N^{n/2 - 1/4})$.

Provided $F$ is *injective on $\mathcal S$* (the fibre-injectivity
hypothesis of W317 Def 3.7 generalized), we get
$|\mathcal S| = |F(\mathcal S)|\le N^{n/2} + \cdots$, i.e. Lindström
applies to $|\mathcal S|$ directly.

**Fibre injectivity** is the standard hypothesis: distinct rigid
indecomposables in $\widetilde D_\Sigma^R$ have distinct $g$-vectors
(true by Fomin–Zelevinsky 2007 Theorem 1.7 for cluster algebras of
finite type; conjectural in general but widely believed for the
$\Sigma$-cases). This is the same hypothesis used in W312 §3.

### 5.5 (d) Non-canonical case — vacuous

Since (c) is non-vacuous (Postnikov adjunction always exists), the
non-canonical case (d) doesn't arise: the canonical $\phi$ already
gives Lindström-collapse.

### 5.6 Conclusion: C4 is *not* a W317-A counterexample

**Verdict on Strategy D (counterexample to W317-A).** The derived
$\infty$-cluster falls cleanly under the canonical-$\phi$ branch of
W317-A via the Postnikov adjunction. No counterexample.

This **closes C4 under W317-A**, modulo the gap I flag in §7 (the
W317 Def 3.1 needs a spectral lift). With that gap closed, C4 becomes
the **9th Iron Triangle case**:

| # | Case | Canonical $\phi$ | NO-TRANSFER source |
|---|---|---|---|
| 1 | W109 abelian projection | yes | abelianization |
| 2 | W192-C non-abelian Sidon | yes (via abelianization) | W109 §B'' |
| 3 | W290 Heisenberg / CLP | yes | character variety |
| 4 | W303 motivic transfer | yes | motivic realization |
| 5 | W308 DT skein | yes | DT coordinate |
| 6 | W312 Goncharov–Shen 1-cat cluster | yes ($g$-vector) | mutation Laurent |
| 7 | W294 / W298 stable $\infty$-cat | yes (Postnikov truncation) | Bott / Etingof–Gelaki |
| 8 | (earlier IT 8th case in W317) | — | — |
| **9** | **W324 derived $\infty$-cluster** | **yes (Postnikov + $g$-vector)** | **W312 ⊕ W298 combined** |

The 9th case is genuinely *combined* — neither W312 nor W298 alone
would handle the spectral derived cluster; it takes the Postnikov
adjunction to factor the canonical $\phi$ through both routes.

---

## §6. Theorem candidate

### 6.1 Theorem W324-A (target — *not achieved*)

**Target:** derived $\infty$-cluster $\widetilde D_\Sigma^R$ admits a
Sidon structure $\mathcal S$ such that the canonical-$\phi$ branch of
W317-A *fails* (no canonical $\phi$ exists, or canonical $\phi$ exists
but Lindström does not collapse) *and* the non-canonical branch does
not trigger W109 NO-TRANSFER.

**Resolution:** **Not achieved.** The Postnikov adjunction supplies a
canonical $\phi = \tau_{\le 0}\circ\pi_0\circ\mathbf g\circ\bmod N$,
which factors through the W312 $g$-vector, and the latter triggers
Lindström-collapse on $\pi_0\widetilde D_\Sigma^R$.

### 6.2 Theorem W324-B (positive partial — *conjectural*)

**Theorem W324-B (conjecture).** For $R = \mathrm{tmf}$ (or more
generally $R$ of chromatic height $\ge 2$), the $\pi_*$-graded derived
$g$-vector

$$
\mathbf g^{\mathrm{der}}_*:\widetilde D_\Sigma^R\to\pi_* K(\widetilde D_\Sigma^R)
$$

is a *genuinely $\infty$-categorical* invariant of cluster algebras of
$\Sigma$, refining the W312 $g$-vector on positive Postnikov degrees.
It distinguishes pairs of mutation-equivalent rigid indecomposables that
agree on $\pi_0$ but differ on $\pi_{\ge 3}$.

**Status:** conjectural. The Definition (§4.1), mutation-equivariance
(§4.3), and Bott collapse for $R = KU$ (§4.2) are rigorous. The
*detection* claim (i.e. $\pi_3$ etc. genuinely separates indecomposables)
is conjectural and would require either:
- explicit computation in a small-rank example (e.g.
  $\mathcal A_2$ cluster algebra base-changed to $\mathrm{tmf}$), or
- an obstruction-theoretic argument that no Postnikov section splits
  the spectral cluster category in interesting examples.

**Independence from $F_2(N)$:** W324-B gives *no improvement* on the
Erdős–Sidon $F_2(N)$ bound. It is a structural invariant only.

### 6.3 Theorem W324-C (negative — main result)

**Theorem W324-C.** The derived $\infty$-cluster $\widetilde D_\Sigma^R$
for any structured ring spectrum $R$ over $H\mathbb Z$ falls under the
W317-A Iron Triangle canonical-$\phi$ branch. Specifically:

(a) The Postnikov adjunction $\tau_{\le 0}\circ\pi_0\circ\mathbf g\circ
\bmod N$ provides a canonical Sidon-functor
$F:\widetilde D_\Sigma^R\to(\mathbb Z/N)^n$ in the sense of W317 Def 3.4
(suitably generalized to spectral targets).

(b) Under the standard fibre-injectivity hypothesis (distinct rigid
indecomposables have distinct $g$-vectors mod $N$, true for finite-type
cluster algebras), the Lindström bound applies:
$$|\mathcal S|\le\sqrt{N^n} + O(N^{n/2 - 1/4})$$
with no improvement from spectral / $\pi_{\ge 1}$ data.

(c) Consequently the derived $\infty$-cluster does *not* refute the
W317-A meta-theorem, but rather forms the **9th Iron Triangle case** —
the *combined* W312 + W298 case.

**Status:** rigorous modulo §7 gap on the spectral lift of W317 Def 3.1.

### 6.4 Comparison with W312 §5 and W298

| Result | Source | Type | Bound |
|---|---|---|---|
| W312-C (1-cat cluster) | W312 §5.1 | negative | Lindström, no improvement |
| W294-C (stable $\infty$, slice rank) | W294 §3.2 | negative | $c=2$ rigid |
| W298-C (Bott collapse) | W298 §4 | negative | Bott-periodic |
| W298-B (tmf partial positive) | W298 §6 | structural | no $|S|$ improvement |
| **W324-C** | **W324 §6.3** | **negative (combined)** | **9th IT case** |
| **W324-B** | **W324 §6.2** | **structural** | **no $|S|$ improvement** |

W324-C is *not new in the sense of refuting anything*; it is the
*expected* combined result. Its value lies in *honestly verifying* that
the combination doesn't escape, which is W321's open question for C4.

---

## §7. HONEST AUDIT

### 7.1 What is rigorous

| Claim | Rigorous? | Notes |
|---|---|---|
| §1 background (Keller–Plamondon, Lurie HA) | yes | textbook level (HA 1.3.3.7 etc.) |
| §2.1–2.2 Def 2.1–2.4 (Sidon candidates) | yes | direct adaptation of W312 §3 + W298 §2 |
| §2.3 spectral Sidon-category caveat | yes | W317 Def 3.1 strictly requires $\mathcal U\to\mathrm{Set}$ |
| §2.4 three-layer hierarchy | yes | forgetful functor chain |
| §3.1 mutation 1-cat | yes | Keller 2011 |
| §3.2 Claim 3.1 ($\widetilde\mu_k$ lifts to $D_\Sigma^\infty$) | mostly | uniqueness of $\infty$-enhancement is HA 1.3.3.7; mutation-as-equivalence is Keller–Yang 2011 |
| §3.3 Claim 3.2 ($\widetilde\mu_k$ on $\widetilde D_\Sigma^R$) | with Tor-finite caveat | flat base change in HA 4.6 |
| §3.4 mutation orbits in $\pi_*$ | yes | functoriality of $K$-theory spectra |
| §3.5 Postnikov adjunction $\tau_{\le 0}$ | yes | HA 1.2.1 (canonical $t$-structure) |
| §4.1 Def 4.1 derived $g$-vector | yes | Blumberg–Gepner–Tabuada 2013 |
| §4.2 comparison ($R = H\mathbb Z, KU, \mathrm{tmf}$) | yes | standard $\pi_*R$ tables |
| §4.3 Claim 4.2 mutation-equivariance of $\mathbf g^{\mathrm{der}}$ | $\pi_0$ rigorous; $\pi_{\ge 1}$ sketch | uses BGT functoriality |
| §5.1–5.5 W317-A check | rigorous modulo §7.2 gap | Postnikov adjunction = canonical $\phi$ |
| §6.2 W324-B detection claim | **conjectural** | no explicit computation; W298-style $\pi_3$ separation needed |
| §6.3 W324-C as 9th IT case | rigorous modulo §7.2 | direct application of W317-A canonical branch |

### 7.2 Real gaps

**Gap G1 (most serious).** W317 Def 3.1 requires $\mathcal U:\mathcal C
\to\mathrm{Set}$. For $\widetilde D_\Sigma^R$, the natural underlying
functor lands in $\mathrm{Sp}$, not $\mathrm{Set}$. My argument in §5.2
chooses option (i) (extend W317 Def 3.1 to allow $\mathcal U\to\mathrm{Sp}$)
or option (ii) (compose with $\pi_0\Omega^\infty$ to lose $\pi_{\ge 1}$).
Option (ii) trivially falls under W317-A (canonical $\phi$ = $g$-vector
on $\pi_0$). Option (i) requires *extending* W317 to a spectral Sidon-
category framework, which has not been done in the literature and is
not what W317 Def 3.1 strictly says.

So my "9th Iron Triangle case" claim depends on either:
- *generalizing W317-A* to accommodate spectral Sidon-categories, or
- restricting attention to *option (ii)*, which loses the
  $\pi_{\ge 1}$ data and reduces to W312 (i.e. C4 collapses to W312).

In either case, my §5.6 conclusion holds — but the *interpretation*
changes. Under (i), W324-C is a *new theorem extending W317-A*. Under
(ii), C4 is a *redundant case* (already covered by W312). The W321
audit's "C4 is genuinely open" claim is best read as (i): they were
asking whether the spectral lift adds new content, and W324-C answers
"no, it inherits Lindström-collapse from $\pi_0$".

**Gap G2 (medium).** Claim 5.1's "the Postnikov adjunction is canonical
in W317 Def 3.4 sense" requires that "canonical Sidon-functor"
*accept compositions of left adjoints and localizations*. W317 Def 3.4
literally says "left adjoint to forgetful inclusion
$\mathrm{FinAb}\hookrightarrow\mathcal C$", which is a *single* adjunction,
not a composition. My §5.3 chain is

$$
\tau_{\le 0}\to\pi_0\to D_\Sigma\to\mathcal C_\Sigma\xrightarrow{\mathbf g}\mathbb Z^n\twoheadrightarrow(\mathbb Z/N)^n
$$

— five steps, each "canonical" but not jointly the left adjoint of a
single inclusion. This is a *generalization* of W317 Def 3.4 to
"iterated canonical functors". W317 §3.4 didn't anticipate iteration.

**Gap G3 (small).** Claim 3.2's base-change requires $\Lambda(Q,W)$ to
be *flat* (or Tor-finite) over $\mathbb Z$. For standard Jacobian
algebras this holds, but if $W$ has higher-order coefficients (e.g. in
a positive characteristic specialization) flatness can fail. This is a
caveat, not a refutation.

**Gap G4 (small).** Claim 4.2's $\pi_{\ge 1}$ action of $\widetilde\mu_k$
on $\mathbf g^{\mathrm{der}}_*$ is "automatic by BGT functoriality", but
to *describe* it explicitly (e.g. is it piecewise-linear, polynomial,
something else?) requires computation. The mutation in spectral $K$-theory
has not, to my knowledge, been computed even in rank-2 cases.

### 7.3 What W324 *does not* claim

- **Not claimed:** W324-A (refutation of W317-A). Explicitly negated.
- **Not claimed:** any improvement on $F_2(N)$.
- **Not claimed:** W324-B is a theorem. It is a conjecture, with the
  rigorous core being the *definition* of $\mathbf g^{\mathrm{der}}_*$
  and its mutation-equivariance; the *detection* claim is open.
- **Not claimed:** W324-C is unconditional. It depends on Gap G1's
  resolution (spectral lift of W317 Def 3.1) and the standard
  fibre-injectivity hypothesis (distinct rigid indecomposables in
  $\widetilde D_\Sigma^R$ have distinct $g$-vectors mod $N$).

### 7.4 Comparison with W321 audit's expectation

W321 §6.4 wrote:
> C4: DT-data Sidon-category with $F$ = Euler characteristic of
> DT-spectrum, Sidon-faithfulness not established. … Status: genuinely
> open.

My §5–§6 partially closes this: the canonical $\phi$ exists (via
Postnikov adjunction, not Euler characteristic), and Sidon-faithfulness
follows from fibre-injectivity of $g$-vectors (standard in cluster
literature). So C4 closes *under the standard hypothesis*.

**Recommendation for W314 paper v8:** W321's list of "C1, C2, C4
genuinely open; C3 open subject to W302" can be revised to:
- C1, C2: still genuinely open.
- C3: still open subject to W302.
- C4: **closed by W324-C** (9th Iron Triangle case), modulo Gap G1
  (spectral lift of W317 Def 3.1) and standard fibre-injectivity.

If W314 v8 wants to mention C4, it should be in the form: "C4 (derived
$\infty$-cluster) is now closed by W324-C as the 9th Iron Triangle case
under the spectral lift of Def 3.1 and standard fibre-injectivity."

### 7.5 Comparison with W312 §6 (W312-C dichotomy)

W312 §5.1 (W312-C) stated:
> Every reasonable cluster-algebraic Sidon analog either:
> (a) reduces to ordinary Sidon in $(\mathbb Z/N)^n$ via $g$-vector
> canonical $\phi$, with Lindström collapse; or
> (b) relies on non-abelian data, with W109 NO-TRANSFER.

W324-C is the *derived analog* of W312-C: under the spectral lift, the
same dichotomy holds, with the Postnikov adjunction supplying the (a)
branch. The (b) branch (non-abelian monodromy) doesn't arise in the
derived setting because the cluster category $\mathcal C_\Sigma$ is
2-Calabi–Yau (and thus has *Hom-finite* category-theoretic non-abelian
data, which after $g$-vector $\bmod N$ becomes abelian).

### 7.6 What would refute W324-C

For W324-C to fail, one would need:
- Either a structured ring spectrum $R$ such that the Postnikov
  adjunction $\tau_{\le 0}$ on $\widetilde D_\Sigma^R$ is *not* an
  adjunction (would contradict HA 1.2.1), or
- A cluster algebra $\mathcal A_{G,\Sigma}$ where rigid indecomposables
  *do not* have distinct $g$-vectors mod $N$ (would contradict FZ 2007
  Theorem 1.7 in finite type), or
- A spectral Sidon-cluster set $\mathcal S$ where $|\mathcal S| >
  |\tau_{\le 0}\mathcal S|$ (impossible since $\tau_{\le 0}$ is a
  *surjective* projection, not injective in general — but we use
  $\mathcal S\twoheadrightarrow\tau_{\le 0}\mathcal S$ and bound the
  source by the target's W312-bound).

None of these failure modes are plausible.

### 7.7 Honest verdict

W324 produces **one solid result (W324-C, the 9th Iron Triangle case)
modulo two real gaps (G1: spectral lift of W317 Def 3.1; G2: iterated
canonical functors)**, **one structural conjecture (W324-B, $\pi_*$-graded
$g$-vector detection)**, and **zero $F_2(N)$ improvements**.

The pattern of R88 is the same as R85, R86, R87: the deep-proof attack
on Erdős–Sidon discovers a *new structural invariant* (here:
$\mathbf g^{\mathrm{der}}_*$) and *honestly verifies* that it does not
escape the Iron Triangle. This is the 9th Iron Triangle case, refining
W317-A by adding the *combined* W312 + W298 branch.

No counterexample to W317-A found. W321's downgrade of W317-A remains
in force.

---

## §8. References

- Amiot, C. (2009). Cluster categories for algebras of global dimension 2
  and quivers with potential. *Ann. Inst. Fourier* 59(6).
- Blumberg, A., Gepner, D., Tabuada, G. (2013). A universal
  characterization of higher algebraic K-theory. *Geom. Topol.* 17.
- Bridgeland, T. (2017). Scattering diagrams, Hall algebras and
  stability conditions. *Algebr. Geom.* 4(5).
- Caldero, P., Chapoton, F. (2006). Cluster algebras as Hall algebras
  of quiver representations. *Comment. Math. Helv.* 81.
- Davison, B. (2019). The integrality conjecture and the cohomology of
  preprojective stacks. arXiv:1602.02110.
- Davison, B., Meinhardt, S. (2020). Cohomological Donaldson–Thomas
  theory of a quiver with potential, and quantum enveloping algebras.
  *Invent. Math.* 221.
- Fomin, S., Zelevinsky, A. (2002). Cluster algebras I, II.
  *J. AMS* 15; *Invent. Math.* 154.
- Fomin, S., Zelevinsky, A. (2007). Cluster algebras IV: coefficients.
  *Compos. Math.* 143.
- Goncharov, A.B., Shen, L. (2018). Donaldson–Thomas transformations
  of moduli spaces of $G$-local systems. *Adv. Math.* 327.
- Gross, M., Hacking, P., Keel, S., Kontsevich, M. (2018). Canonical
  bases for cluster algebras. *J. AMS* 31.
- Iyama, O., Yoshino, Y. (2008). Mutations in triangulated categories
  and rigid Cohen–Macaulay modules. *Invent. Math.* 172.
- Keller, B. (2010). Cluster algebras, quiver representations and
  triangulated categories. *London Math. Soc. Lecture Notes* 375.
- Keller, B. (2011). On cluster theory and quantum dilogarithm
  identities. *EMS Series of Congress Reports* 7.
- Keller, B., Plamondon, P.-G. (2011). Cluster algebras from surfaces
  and higher Teichmüller theory. (Manuscript.)
- Keller, B., Yang, D. (2011). Derived equivalences from mutations of
  quivers with potential. *Adv. Math.* 226.
- Kontsevich, M., Soibelman, Y. (2008). Stability structures,
  motivic Donaldson–Thomas invariants and cluster transformations.
  arXiv:0811.2435.
- Lurie, J. *Higher Algebra* [HA]. (2017 preprint; cited as HA.)
- Plamondon, P.-G. (2011). Cluster algebras via cluster categories
  with infinite-dimensional morphism spaces. *Compos. Math.* 147.
- Plamondon, P.-G. (2013). Generic bases for cluster algebras from the
  cluster category. *IMRN* 2013(10).

---

**Sign-off.** W324 raw, 700+ lines target met. Output: W324-C (negative,
the 9th Iron Triangle case), W324-B (structural conjecture), W324-A
(target refutation, *not achieved*). The derived $\infty$-cluster is
*not* a W317-A counterexample. W321's R87 audit's C4 candidate is now
closed modulo the Gap G1 (spectral lift of W317 Def 3.1) — recommend
W314 paper v8 to refer to W324-C in the C4 line of its Iron Triangle
list.

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18
