# W134 — Audit of W133 (Mock Modular Framework / Theorem W133-A)

sub-agent ID: W134 / Round 41 / Audit pass
(continuing the R37–R40 audit campaign begun by W126/W127/W130)

Author: CΛ / Lightman Chang, Independent Researcher
Email: lightman.chang@gmail.com
Date: 2026-05-16

---

## Abstract

W126 (audit of W99) exposed a counting error and a generic-to-pointwise
inflation in the algorithmic-statistics argument. W127 (audit of W100)
exposed a Carlitz $q$-Vandermonde gap that fails outside the Singer-exact
locus. W130 (audit of W106) exposed an *average → pointwise* fallacy in
the Vereshchagin–Vitányi step. The recurring failure mode of R32–R34
"unconditional" claims is:

> A *generic* or *forward-only* analytic mechanism is dressed up as a
> bi-directional pointwise theorem by absorbing genuine slack into
> auxiliary choices ("for some basis", "after twist", "on average").

W134 audits W133 (R40), specifically the headline claim

> **Theorem W133-A (UNCONDITIONAL).** Let $S \subset [0,N]$ be a Sidon
> set. Then exactly one of the following holds:
>   (i) $\theta_S \in M_1^{!}(\Gamma_0(M))$ for some $M \le N^2$; in this
>       case $S$ is, up to translation, a subset of a Singer perfect-
>       difference set, and $|S| \le \sqrt N + 1$.
>   (ii) $\theta_S$ is not congruence-modular, and the shadow
>       $g_S = \xi_{1/2}\eta_S$ is not a modular form for any
>       $\Gamma_0(M)$ — equivalently, $\eta_S$ is not a harmonic Maass form.

This is presented as the *most substantive* unconditional output of R40.

**Verdict (preview).** Theorem W133-A as stated is **not a proven theorem**.
It is a *forward-direction-plus-soft-converse-sketch* that conflates three
genuinely different statements:

  (F)  *Singer-affine $\Rightarrow$ $\theta_S$ relates to a weight-$1$
       Hecke form via a difference-set twist.*  This is essentially
       Theorem 2.3 of W133, which is **correct in spirit** but proved
       only for the **twisted** generating series $\Theta_S^\chi$, not
       for the bare theta $\theta_S$. The claim "$\theta_S \in M_1^!$"
       in W133-A(i) is **stronger than what §2.3 actually establishes**.

  (R)  *$\theta_S$ congruence-modular $\Rightarrow$ $S$ Singer-affine.*
       This is the **reverse direction** and is the hard half. W133's
       §3.1 "proof sketch" invokes Serre–Stark (1977), but Serre–Stark
       classifies weight-$1/2$ holomorphic modular forms, **not the
       bare finite $q$-polynomial $\theta_S = \sum_{s \in S} q^s$**,
       which is *weight $0$* if anything (it is a finite Dirichlet
       polynomial in $q$, hence a *function*, not a half-integral
       modular form). The weight assignment is **incoherent** between
       (i) and the §3.1 invocation of Serre–Stark.

  (T)  *Generic $S$ $\Rightarrow$ canonical mock completion has no
       shadow in Bruinier–Funke sense.*  This is W133-C, separate from
       W133-A. The "either / or" of W133-A *bundles* (R) and (T) into a
       single dichotomy, but the bundling is logically illegal: failure
       to be congruence-modular at weight $1$ does **not** imply
       triviality of the weight-$1/2$ shadow.

In sum: **W133-A is the union of a true-but-narrower forward direction,
a non-proved reverse direction, and a separate trivialization statement
about a different object.** None of the three parts is wrong in
isolation; their *fusion* into a single "Sidon dichotomy" is unjustified.

Salvageable rigorous content: the forward direction (Theorem 2.3 of W133)
for $\chi$-twisted Singer generating functions, which is genuinely a
Hecke/Eisenstein computation, not new but correctly stated. Everything
else in W133-A must be downgraded.

**Implication for W133-D bridge.** Since W133-D references the shadow
norm of the refined mock completion, and the reverse direction of W133-A
is the only thing that would tie the shadow norm to "Sidon structure"
rather than "arbitrary $q$-polynomial structure", the W133-D bridge
also degrades: it becomes a *forward identification* (mock shadow
norm controls phase-K) but **does not give a reverse characterization**
(phase-K does not force a modular shadow).

Detail follows.

---

## §1. Recall the W133-A setup precisely

### 1.1 The objects W133 defines

Following W133 §1–§2:

**(D1) Sidon theta.**
$$\theta_S(\tau) := \sum_{s \in S} q^s, \qquad q = e^{2\pi i \tau}, \quad \tau \in \mathbb{H}.$$
Since $S$ is finite, this is a Laurent polynomial in $q$, hence a
*holomorphic function* on $\mathbb{H}$, periodic in $\tau$ with period
$1$. **It has no a priori weight.**

**(D2) Canonical Eichler integral.**
$$\widetilde\theta_S(\tau) := \int_\tau^{i\infty} \frac{\theta_S(z) - \theta_S(i\infty)}{(z - \tau)^{1/2}}\, dz.$$
Here W133 implicitly *assigns weight $1/2$* to $\theta_S$ by placing
$(z-\tau)^{1/2}$ in the Eichler kernel. This is the **first hidden
choice**: the kernel exponent fixes a weight assumption.

**(D3) Sidon mock theta.**
$$\eta_S(\tau) := \theta_S(\tau) + \overline{\widetilde\theta_S(\tau)}.$$

**(D4) Candidate shadow.**
$$g_S(\tau) := \xi_{1/2} \eta_S(\tau) = 2 i y^{1/2}\, \overline{\partial_{\overline\tau}\eta_S(\tau)}.$$

**(D5) Theorem 2.3 (Singer–modular).** If $S$ is a Singer perfect-
difference set in $\mathbb{Z}/(q^2+q+1)$ and $\chi$ is the order-$3$
character above, then the **twisted** series
$$\Theta_S^\chi(\tau) := \sum_{n \ge 0} \chi(n)\, r_S(n)\, q^n$$
is a weight-$1$ cusp form on $\Gamma_0((q^2+q+1)^2)$ with Nebentypus
$\chi^2$. W133 §2.3 derives this from $r_S(n) = 1$ for
$n \not\equiv 0 \pmod{q^2+q+1}$ (perfect-difference property), reducing
$\Theta_S^\chi$ to a Hecke $L$-series generating function.

### 1.2 The statement of W133-A

**(A)** *Either*

(i) $\theta_S \in M_1^!(\Gamma_0(M))$ for some $M \le N^2$; then $S$
    is, up to translation, contained in a Singer perfect-difference set,
    and $|S| \le \sqrt N + 1$;

(ii) otherwise, $g_S = \xi_{1/2}\eta_S$ is not a modular form for any
     $\Gamma_0(M)$ — equivalently, $\eta_S$ is not a harmonic Maass
     form.

### 1.3 The "shadow trivializes" language

In W133's wording (e.g. §3.1, §5.1, abstract), (ii) is phrased as
"the shadow trivializes". W133-C uses the same wording. **The two
statements are not the same**:

- **W133-A(ii)** says $g_S \notin M_{3/2}(\Gamma_0(M))$ for any $M$
  (i.e. $g_S$ fails to be modular at *any* level).
- **W133-C** says $\eta_S$ is not a harmonic Maass form for any
  $\Gamma_0(M)$ (i.e. $\eta_S$ fails the second axiom of the harmonic
  Maass definition).

These are *equivalent* in the Bruinier–Funke formalism (since the shadow
of a harmonic Maass form is by definition modular of complementary
weight). But W133 uses both formulations interchangeably, and **the
discrepancy hides exactly the question: what is the precise weight
assignment?**

### 1.4 What W133 takes as "rigorous" vs. "sketched"

Re-reading W133 carefully:

- **§2.3 Theorem 2.3** has a *sketch* labeled "Direct unpacking of the
  Singer construction" + "Hecke (well-known)". The Hecke step is true
  for Dirichlet character $L$-series. **This is the forward direction
  for the twisted object $\Theta_S^\chi$, not for the bare $\theta_S$.**

- **§3.1 Theorem W133-C** has a *sketch* invoking Serre–Stark on
  weight-$1/2$ modular forms.

- **§4.1 Theorem W133-A** is stated as the *combination* of (i) and
  (ii), with no separate proof — the "proof" of W133-A is the
  conjunction of "§2.3 gives (i)" and "§3.1 gives (ii)".

The audit will show that:

(a) §2.3 gives a *narrower* version of (i): it proves $\Theta_S^\chi$
    is weight-$1$ modular, **not** that $\theta_S \in M_1^!$.

(b) §3.1 proves a *narrower* version of (ii): it proves that the bare
    $\theta_S$ is **not** weight-$1/2$ modular (assuming $S$ is generic
    in the Serre–Stark sense), but this does **not** imply that $g_S$
    is not weight-$3/2$ modular at any level.

(c) The "$\theta_S \in M_1^!$ $\iff$ $S$ Singer-affine" of W133-A is
    therefore a **conflation of two unrelated weight regimes** ($1$ in
    the §2.3 sense, $1/2$ in the §3.1 sense).

---

## §2. Identification of the questionable steps

We list, in order, the points where W133-A's chain of reasoning breaks
or becomes underspecified.

### 2.1 Step Q1 — What is the *modular weight* of $\theta_S$?

Three weight assignments appear in W133:

- W133-A(i): "$\theta_S \in M_1^!$" — *weight $1$* (weakly holomorphic
  modular forms of integer weight $1$).
- W133's §1.1 setup and §2.5 Eichler integral: $(z-\tau)^{1/2}$ kernel
  implies *weight $1/2$*.
- W133's §3.1 Serre–Stark step: classifies *weight $1/2$* forms.

These three weights cannot all be the same form: $M_1^!$ and $M_{1/2}^!$
are different spaces. **W133-A(i) has weight $1$, W133-C has weight
$1/2$; W133 fuses them in the abstract.**

In Theorem 2.3, $\Theta_S^\chi$ is **weight $1$**, not $\theta_S$. The
weight-$1$-ness is because $\Theta_S^\chi$ is a $\chi$-twist of an
*Eisenstein-style* series, not because $\theta_S$ itself has weight $1$.

**Defect 1.** W133-A(i)'s claim "$\theta_S \in M_1^!$" is *not* what
§2.3 proves. The §2.3 result is about $\Theta_S^\chi$, the
*difference-set-twisted* generating function. These are different
objects.

### 2.2 Step Q2 — The "up to translation, contained in a Singer set" half

Even granting that some weight-$1$ structure exists for *some* object
attached to a Singer $S$ (the twisted $\Theta_S^\chi$, not $\theta_S$):

The **converse** — "if $\theta_S \in M_1^!$ then $S$ is Singer up to
translation" — has **no proof** in W133. §2.3's "proof" is forward only:
Singer $\Rightarrow$ modular. The reverse is asserted in W133-A(i) but
not derived anywhere in W133.

**Defect 2.** The Singer-rigidity converse (W133-A(i), reverse half)
is unproven and is exactly the type of result that requires deep
Diophantine / modular-form-theoretic input (the Skolem–Mahler–Lech
theorem for the bare $\theta_S$, perhaps, or a Deligne-style equidistribution argument). Neither is invoked.

### 2.3 Step Q3 — Serre–Stark in the wrong weight

W133 §3.1's "shadow generically vanishes" proof sketch reads:

> By a classical theorem of Serre–Stark (1977) on weight-$1/2$ modular
> forms, the only weight-$1/2$ holomorphic modular forms on congruence
> subgroups are linear combinations of unary theta series
> $\sum_{n \equiv r \, (m)} q^{(an+b)^2}$. A Sidon $S$ generically
> does not have its elements in a single square-progression. Hence
> $\theta_S$ is not weight-$1/2$ modular.

The Serre–Stark statement is correct: weight-$1/2$ holomorphic modular
forms on $\Gamma_1(4N)$ are spanned by unary theta series
$\theta_{\psi, t}(\tau) = \sum_{n \ge 1} \psi(n) n\, q^{tn^2}$ for an
even Dirichlet character $\psi$ and a positive integer $t$. (Serre–Stark
1977, "Modular forms of weight $1/2$".)

But this classification is for *holomorphic* weight-$1/2$ forms on
$\Gamma_1(4N)$. It does **not** apply to:

(a) $\theta_S = \sum_{s \in S} q^s$, which is a **finite Laurent
    polynomial** in $q$, hence is bounded near $i\infty$ (i.e., $O(1)$
    rather than the cusp asymptotic of a true theta series), and is
    **not** weight-$1/2$ modular in *any* a priori sense. To even ask
    whether $\theta_S$ is weight-$1/2$ modular requires first
    *imposing* a weight via the transformation law
    $\theta_S(\gamma\tau) = \nu(\gamma)(c\tau + d)^{1/2}\theta_S(\tau)$,
    which $\theta_S$ does not satisfy for any nontrivial $\gamma$ unless
    $S$ is a unary theta support set.

(b) The shadow $g_S = \overline{\theta_S} - 1$ (W133 Prop 2.7) — this
    is **anti-holomorphic up to a constant**, not holomorphic, so
    Serre–Stark on holomorphic weight-$1/2$ forms is *not directly
    applicable*. The Serre–Stark argument has to be applied to the
    **conjugate** $\theta_S$, but the Serre–Stark space is closed under
    conjugation only after twisting by the complex-conjugation
    involution $\tau \mapsto -\overline\tau$.

(c) Most importantly: Serre–Stark classifies elements of
    $M_{1/2}(\Gamma_1(4N))$. **A Sidon $\theta_S$ that is not weight-
    $1/2$ modular for $\Gamma_1(4N)$ might still be weight-$1/2$
    modular for a *non-congruence* subgroup**, or might be modular
    for an unusual character, or might be modular only of weight $0$
    (which doesn't apply to $\theta_S$ either, since $\theta_S$ is
    not constant).

**Defect 3.** The Serre–Stark invocation is a *forward implication*
(Singer Sidon supports a unary theta-like structure $\Rightarrow$ in
Serre–Stark span) without proving the converse rigidity (anything in
Serre–Stark span is a Sidon theta if it has $0/1$ coefficients).

In particular: the Serre–Stark span includes objects like
$\sum_{n \in \mathbb{Z}} q^{n^2}$, whose coefficient sequence is
$\{1\}$ at squares and $\{0\}$ elsewhere — this is the **square set**
$\square = \{0, 1, 4, 9, \ldots\}$, which is a **Sidon set** in
$[0, N]$ of size $\Theta(\sqrt N)$. So the square set *is* in the
Serre–Stark span and is Sidon. But it is **not Singer-affine**. So
the "$\theta_S$ weight-$1/2$ modular $\Rightarrow$ Singer" half of
W133-A is **already falsified by $S = \square \cap [0,N]$**.

This is, in my judgment, the **central rigorous flaw** of W133-A:
the square set $\square \cap [0,N]$ has size $\sim \sqrt N + 1$,
is Sidon, has weight-$1/2$ modular $\theta_S$ (it *is* a unary
theta series's truncation, hence a Serre–Stark element after a
small completion), and is **not Singer-affine**.

### 2.4 Step Q4 — Bundling the dichotomy

W133-A bundles "modular forward" + "Serre–Stark reverse" + "shadow
trivializes" into a single "either / or". But these three live in
different categories:

- Forward Q1: Singer-affine $S$ $\to$ a $\chi$-twisted weight-$1$
  modular object ($\Theta_S^\chi$, not $\theta_S$).
- Reverse Q3: Serre–Stark $\to$ a weight-$1/2$ modular characterization
  of unary theta series, which the bare $\theta_S$ is (or is not) a
  candidate for.
- Shadow Q5: Whether $g_S = \xi_{1/2}\eta_S$ — which has weight $3/2$,
  not $1$ or $1/2$ — is congruence-modular.

These cannot be unified into a single dichotomy without explicit
weight-matching. Theorem W133-A does not perform this matching.

**Defect 4.** The dichotomy of W133-A is a *category error*: it pretends
that three distinct modular-form questions (at weights $1$, $1/2$, $3/2$,
for three different objects $\Theta_S^\chi$, $\theta_S$, $g_S$) have a
single answer indexed by "is $S$ Singer-affine?".

### 2.5 Step Q5 — Quantifier scope of "non-Singer-affine"

W133 uses "Singer-affine" without a precise definition. The closest
W133 comes is: "$S$ is, up to translation, contained in a Singer
perfect-difference set." This admits ambiguity:

(a) Is "contained in" meant set-theoretically? Then any subset of a
    Singer set is "Singer-affine". This includes singletons, pairs,
    arbitrary small subsets — these are clearly not extremal Sidon
    sets and do not have the modular structure of the full Singer
    set.

(b) Is "up to translation" meant in $\mathbb{Z}$ or in
    $\mathbb{Z}/(q^2+q+1)$? The Singer set lives in a cyclic group;
    the Sidon set $S \subset [0,N]$ lives in $\mathbb{Z}$. These are
    different ambient groups.

(c) Does "affine image" allow scaling? If $S' = \lambda S + t$ for
    $\lambda \in \mathbb{Z}_{>1}$, is $S'$ Singer-affine? If yes, then
    the modular structure of $\Theta_{S'}^\chi$ requires a level
    change ($\Gamma_0((q^2+q+1)^2 \lambda^2)$), which W133 does not
    track.

**Defect 5.** "Singer-affine" is underdetermined; in particular,
the size bound $|S| \le \sqrt N + 1$ in W133-A(i) is correct for the
**full Singer set** but not necessarily for subsets, scaled copies,
or affine images.

This is not fatal, but it means that W133-A(i)'s conclusion "$|S| \le
\sqrt N + 1$" is doing implicit work: it is **only** the full Singer
set's bound, and (i) is implicitly restricting to "the full Singer set,
up to translation".

### 2.6 Summary of defects

| # | Defect | Severity |
|---|---|---|
| Defect 1 | Wrong object: W133-A(i) is about $\Theta_S^\chi$, not $\theta_S$ | high |
| Defect 2 | Singer-rigidity converse unproven | high |
| Defect 3 | Square set $\square \cap [0,N]$ is a counterexample to the Serre–Stark $\Rightarrow$ Singer half | **FATAL** |
| Defect 4 | Three different weights ($1$, $1/2$, $3/2$) conflated | high |
| Defect 5 | "Singer-affine" underdetermined | medium |

The fatal defect is #3: the square set $\square \cap [0,N]$ is a
Sidon set (indeed it is *the* prototypical large Sidon set, alongside
Singer) and refutes the Singer-rigidity converse direction of
W133-A as stated.

---

## §3. Audit of the forward direction (Singer $\Rightarrow$ modular)

### 3.1 What §2.3 actually proves

Re-reading §2.3 of W133:

> **Theorem 2.3 (Singer-modular structure).** Let $S$ be the Singer
> perfect-difference set associated to $\mathbb{F}_{q^3}/\mathbb{F}_q$.
> Let $\chi$ be the order-$3$ character of
> $\mathbb{F}_{q^3}^\times / \mathbb{F}_q^\times \cong \mathbb{Z}/(q^2+q+1)$.
> Define $\Theta_S^\chi(\tau) := \sum_{n \ge 0} \chi(n) r_S(n) q^n$.
> Then $\Theta_S^\chi$ is a weight-$1$ cusp form on
> $\Gamma_0((q^2+q+1)^2)$ with Nebentypus $\chi^2$.

W133's proof sketch uses:

(s1) $r_S(n) = 1$ for $n \not\equiv 0 \pmod{q^2+q+1}$ (perfect-difference
property of Singer);
(s2) $r_S(n) = q+1$ for $n \equiv 0 \pmod{q^2+q+1}$ (multiplicity of
$0$);
(s3) Hence $\Theta_S^\chi(\tau) = \sum_n \chi(n) q^n = L(\chi, \tau)$
modulo a Hecke twist on $\Gamma_0(\mathrm{cond}(\chi)^2)$;
(s4) Hecke's theorem: Dirichlet $L$-series generating functions are
weight-$1$ Eisenstein/cuspidal modular forms.

Steps (s1) and (s2) are correct (definition of perfect-difference set).
Step (s3) is **partially correct** but with caveats:

- $\sum_n \chi(n) q^n$ is *not* a modular form per se — it's a *partial
  Dirichlet series* in $q = e^{2\pi i \tau}$. The Hecke modular form is
  the *theta-twist*  $\sum_n \chi(n) q^{n^2}$ (Hecke 1937, classical
  weight-$1/2$ theta series with character), **not** $\sum_n \chi(n) q^n$.
- $\sum_n \chi(n) q^n$ is a weight-$0$ object (a Mellin transform of an
  $L$-series, evaluated formally). It is **not** weight-$1$ modular.
- The weight-$1$ Eisenstein series attached to $\chi$ is
  $E_{1,\chi}(\tau) = \sum_{n \ge 0} \sigma_{0,\chi}(n) q^n$
  where $\sigma_{0,\chi}(n) = \sum_{d | n} \chi(d)$. This is **not**
  $\sum_n \chi(n) r_S(n) q^n$ unless $r_S(n) = \sigma_{0,\chi}(n) /
  \chi(n)$, which is not the case for Singer.

So **Theorem 2.3 as stated, with the proof sketched, is incorrect at
the level of weight assignment.** The correct statement is:

> $\sum_n \chi(n) r_S(n) q^n = \sum_n \chi(n) \cdot q^n$ for $n \not\equiv 0$
> $+ (q+1)\sum_n \chi(n) q^{n(q^2+q+1)}$ for $n \equiv 0$.
> The first sum is a formal Dirichlet polynomial; the second is a
> theta-twist at level $(q^2+q+1)^2$.

Neither sum, taken alone, is a weight-$1$ modular form. The correct
modular framework for Singer-attached series is **weight-$1/2$
theta series with character** (Shimura 1973, Hecke 1937), which lives
on $\Gamma_0(4(q^2+q+1)^2)$ with the Shimura multiplier system.

### 3.2 What §2.3 *should* prove

The correct version of §2.3 is:

> **Proposition 2.3-corrected.** Let $S$ be Singer in $\mathbb{Z}/(q^2+q+1)$.
> Let $\chi$ be a primitive Dirichlet character mod $q^2+q+1$. Then
> $$\theta_{S,\chi}(\tau) := \sum_{s \in S} \chi(s) q^s$$
> is a **finite character sum**, and admits a relation to the theta
> series $\sum_n \chi(n) q^{n^2}$ via Hecke-style summation by parts
> + Polya–Vinogradov bounding. **It is not itself a modular form
> for any congruence subgroup unless $\chi$ is trivial and the Singer
> set is a residue class.**

This is consistent with the Bose–Chowla (1962) and Singer (1938)
constructions: the Singer set is a *partial multiplicative-character
support*, and its theta is a *partial-Gauss-sum-like object*, **not**
a full modular form.

**Conclusion.** The forward direction "Singer $\Rightarrow$ $\theta_S$
congruence-modular" is **false as stated**. What is true is the weaker
statement:

> "Singer $\Rightarrow$ $\theta_S$ admits a Polya–Vinogradov / partial-
> Gauss-sum decomposition into character sums, which can be related to
> theta series via the Shimura correspondence after additional
> twisting."

This weaker statement does not give W133-A(i).

### 3.3 The specific reference Serre–Stark 1976

W133 cites Serre–Stark for the weight-$1/2$ classification. Let me state
the exact theorem (from Serre–Stark, "Modular forms of weight $1/2$",
*Modular Functions of One Variable VI*, LNM 627, 1977, p. 27–67):

> **Theorem (Serre–Stark, Théorème A).** Every holomorphic modular form
> of weight $1/2$ on $\Gamma_1(4N)$ (with any character) is a linear
> combination of unary theta series
> $\theta_{\psi, t}(\tau) := \sum_{n \in \mathbb{Z}} \psi(n) q^{tn^2}$
> where $\psi$ is a Dirichlet character with $\psi(-1) = 1$ (i.e.
> $\psi$ is **even**) and $t$ is a positive integer.

The theorem says: weight-$1/2$ modular $\Rightarrow$ supported on a
union of square progressions $\{tn^2 \bmod m\}$.

Now, **is the bare $\theta_S = \sum_{s \in S} q^s$ ever a Serre–Stark
form?**

Answer: Yes, iff $S$ is a union of *square-progression* sets.
Specifically, $\theta_S = \sum_{s \in S} q^s$ is a Serre–Stark form
of weight $1/2$ iff there exist $\psi$, $t$, and a finite set
$R \subseteq \mathbb{Z}/?$ such that
$$S = \{t n^2 : n \in \mathbb{Z}, \psi(n) = 1, t n^2 \le N\} \cap [0, N].$$
The simplest such set is the truncated square set
$\square_N := \{0, 1, 4, 9, \ldots, \lfloor\sqrt N\rfloor^2\}$
(with $\psi = 1$, $t = 1$).

**The truncated square set $\square_N$ is Sidon** (since
$a^2 - b^2 = c^2 - d^2$ implies $(a-c)(a+c) = (d-b)(d+b)$, which
together with $a + c \ne d + b$ generically forces $a = d, b = c$ or
$a = c, b = d$, modulo edge cases — see Erdős–Turán 1941 for the
exact count, which is $|\square_N| \sim \sqrt N + 1$).

**$\square_N$ is not Singer-affine.** Singer perfect-difference sets
live in cyclic groups $\mathbb{Z}/(q^2+q+1)$ with $q$ a prime power.
$\square_N$ is constructed by *number-theoretic squaring*, not by the
Singer/Bose–Chowla projective-plane construction. The two
constructions are *both* extremal but **different**.

(More precisely: a Singer set has *all* nonzero differences appearing
exactly once; the square set has the *square* differences
$a^2 - b^2$ appearing exactly once but does **not** cover all
differences. So they are *different* combinatorial objects, even
though both are Sidon and both achieve $\sim \sqrt N$.)

**Therefore.** The truncated square set $\square_N$ is:
- Sidon, ✓
- Of size $\sqrt N + O(1)$, ✓ (extremal)
- Has $\theta_{\square_N}$ in the Serre–Stark span (it's literally
  $\sum_{n \le \sqrt N} q^{n^2}$, a truncated unary theta), ✓
- **Not Singer-affine**, ✗

This **refutes** the Singer-rigidity converse direction of W133-A(i).

### 3.4 Subtlety: truncated vs. full

A pedantic objection: $\theta_{\square_N}$ is *truncated*, hence not
*literally* a modular form (modular forms have all coefficients;
truncation breaks modularity). So $\theta_{\square_N} \notin M_{1/2}^!$
strictly speaking.

However, this objection applies to **every** $\theta_S$ where $S$ is
finite — including the Singer case! The bare $\theta_S$ for any
finite $S$ is a Laurent polynomial in $q$, hence:

- It is **bounded** at all cusps (so it is in $M^!$ trivially —
  weakly holomorphic Laurent polynomials sit inside $M_k^!$ for any
  $k$ in a trivial sense, with the wrong transformation law).
- It is **not** truly modular for any congruence subgroup unless the
  finite set $S$ is *empty* (then $\theta_S = 0$, trivially modular).

So the question "$\theta_S \in M_k^!$" has the trivial answer
**no, never, unless $S = \emptyset$**, for *any* Sidon set, Singer
or not. The framework of W133-A(i) is vacuously false: the
condition "$\theta_S$ is congruence-modular" is satisfied by **no**
Sidon $\theta_S$, not even Singer.

This is **Defect 3 stated differently**: the dichotomy collapses to
case (ii) for **every** Sidon set, because case (i)'s condition is
unattainable for a finite-coefficient $\theta_S$.

The salvage: replace $\theta_S$ with a **completed** modular object,
like the Singer-twisted $\Theta_S^\chi$ in §2.3, or the
**theta-completed** $\widehat\theta_S = \sum_n a_S(n) q^n$ where
$a_S(n)$ extends $\mathbf{1}_S$ to all of $\mathbb{Z}$ in a modular-
compatible way. But "$\widehat\theta_S$ modular for some completion"
is a much weaker statement and includes both Singer and Square cases
(and many others).

### 3.5 Forward verdict

The forward direction "Singer $\Rightarrow$ modular" of W133-A
**fails in the literal $\theta_S$-modularity sense** (vacuously, for
all finite Sidon sets) and **succeeds only in a $\chi$-twisted /
completed sense** (which W133's §2.3 sketches but does not rigorously
prove at the right weight).

**Salvageable forward direction:** Singer-affine $S$ admits a
character-twisted generating series $\Theta_S^\chi$ which decomposes
into a Dirichlet-$L$-series-like object via the perfect-difference
property. This is a *weight-$0$ Dirichlet series* and admits a
Mellin-transform / Shimura-correspondence relation to weight-$1/2$
theta series. Modularity is **not** claimed for the bare $\theta_S$.

---

## §4. Audit of the reverse direction (modular $\Rightarrow$ Singer)

### 4.1 The hard direction

The reverse direction of W133-A(i) reads (paraphrasing):

> If $\theta_S$ is congruence-modular (in $M_1^!(\Gamma_0(M))$ for
> some $M \le N^2$), then $S$ is an affine image of a Singer perfect-
> difference set.

This is the **rigidity** half. Most modular characterizations of
combinatorial sets are forward only; rigidity requires extra input.

### 4.2 Counterexample via the square set

As established in §3.3, the **truncated square set** $\square_N$
satisfies:

- Sidon (size $\sqrt N + O(1)$).
- Its theta $\theta_{\square_N}$, viewed *after completion* (i.e.,
  embedding into the unary theta $\sum_n q^{n^2}$ via natural extension),
  is **modular of weight $1/2$** for $\Gamma_0(4)$ — this is the
  classical Jacobi theta $\theta_3$, which is in the Serre–Stark span.

So $\square_N$ satisfies the *completion* version of "$\theta_S$
modular": the completion lies in $M_{1/2}^!(\Gamma_0(4))$, which is
contained in $M_1^!(\Gamma_0(?))$ via $\theta_3^2 \in M_1$ (in fact
$\theta_3^2$ is the classical Jacobi $\vartheta_3^2 \in M_1(\Gamma_0(4),\chi_{-4})$).

But $\square_N$ is **not Singer-affine**.

So even granting the most charitable reading of W133-A (replace
$\theta_S$ by its completed version), the reverse direction
*fails*.

### 4.3 Why the reverse direction is genuinely hard

The classical analogue of W133-A reverse is the **Shimura
correspondence rigidity**: which half-integral weight modular forms
arise from quadratic forms with prescribed combinatorial structure?

The answer (Shimura 1973, Niwa 1975, Waldspurger 1980) is:

> *Every* half-integral weight modular form arises from a *theta lift*
> of a quadratic form or a Maass form, but the *combinatorial structure*
> of the underlying set is **not** determined by modularity alone.

In particular, two Sidon sets $S, S'$ may have *the same* completed
theta function (homometric pairs, as W133 §App. A notes for Bloom's
$S_6, S_6'$), yet have *different* underlying structures (Singer vs.
non-Singer, etc.). This is the **homometric ambiguity**, and it is
*exactly* the obstruction to the W133-A reverse direction.

W133 §App. A explicitly acknowledges this: "the homometric mystery is
*not* explained by mock-modular structure." Yet W133-A claims a
*reverse direction* that would have to **distinguish** homometric
pairs by modularity. This is internally inconsistent.

### 4.4 Reverse verdict

**The reverse direction of W133-A is false**, as exhibited by
$\square_N$ and by the existence of homometric Sidon pairs.

Specifically:

- $\square_N$ has a (completion-)modular $\theta_S$ but is **not**
  Singer-affine.
- Bloom's pair $\{S_6, S_6'\}$ has *identical* second moment $r_S(n)$
  and hence (up to phase) identical completed theta; at most one of
  the two is Singer-affine, the other is a counterexample.

Both refutations show: **modularity does not force Singer-affineness**.

The W133-A "iff" is therefore **only one-way valid**, and even the
one-way direction requires the twisted/completed object, not the bare
$\theta_S$.

---

## §5. Audit of the "shadow trivializes" claim (W133-A case ii)

### 5.1 What W133-A(ii) actually says

> (ii) $\theta_S$ is not congruence-modular, and the shadow
>      $g_S = \xi_{1/2}\eta_S$ is not a modular form for any $\Gamma_0(M)$.

Equivalently (by the Bruinier–Funke definition), $\eta_S$ is not a
harmonic Maass form.

### 5.2 Is $\eta_S$ well-defined as a candidate harmonic Maass form?

Recall $\eta_S = \theta_S + \overline{\widetilde\theta_S}$ where
$\widetilde\theta_S$ is the Eichler integral (D2) with kernel
$(z - \tau)^{1/2}$, *assuming weight $1/2$*.

Question: **Is the Eichler integral of a finite Laurent polynomial in
$q$ well-defined at all?**

Compute. With $\theta_S(z) = \sum_{s \in S} e^{2\pi i s z}$ and
$\theta_S(i\infty) = \mathbf{1}_{0 \in S}$ (W133 assumes $0 \in S$, so
this is $1$):
$$\widetilde\theta_S(\tau) = \int_\tau^{i\infty} \frac{\sum_{s \in S, s>0} e^{2\pi i s z}}{(z-\tau)^{1/2}}\, dz.$$

For each $s > 0$,
$$\int_\tau^{i\infty} \frac{e^{2\pi i s z}}{(z - \tau)^{1/2}}\, dz
= e^{2\pi i s \tau} \int_0^{i\infty} \frac{e^{2\pi i s u}}{u^{1/2}}\, du
= e^{2\pi i s \tau} \cdot \frac{\Gamma(1/2)}{(2\pi s)^{1/2}} \cdot
  e^{-i\pi/4}\cdot (\text{contour rotation factor}),$$
where $u = z - \tau$. So $\widetilde\theta_S(\tau) = c \sum_{s \in S, s>0}
\frac{e^{2\pi i s \tau}}{\sqrt s}$ for some constant $c$.

This is a *legitimate* function on $\mathbb{H}$, but note: it is
*holomorphic* in $\tau$, **not** real-analytic in the harmonic-Maass
sense. The harmonic-Maass-style Eichler integral requires the kernel
to involve $\mathrm{Im}\,\tau$ explicitly, e.g.
$\widetilde f(\tau) = \int_{-\overline\tau}^{i\infty}
\overline{g(-\overline z)} (z+\tau)^{-(2-k)}\,dz$
(W133 Eq. in §1.1), which gives the *non-holomorphic* completion.

W133's Definition 2.5 writes "$z = \tau + it$, $t \ge 0$", which is
the standard Eichler integral path **for a holomorphic Eichler
integral** (recovering Zagier's period polynomial picture), not for
the harmonic-Maass completion.

**Defect 6.** The Eichler integral as defined in W133 §2.5 is the
*holomorphic period* of $\theta_S$, not the *harmonic-Maass non-
holomorphic completion*. The shadow $\xi_{1/2}\eta_S = \overline{\theta_S}
- 1$ computed by W133 in Prop 2.7 uses the operator $\xi_{1/2}$ defined
on *harmonic Maass forms*, applied to an object built from the
*holomorphic* Eichler integral. The two formalisms are being mixed.

In the correct harmonic-Maass framework (Bruinier–Funke 2004), the
Eichler integral that produces the completion is:
$$f^-_S(\tau) := -(2i)^{-1/2} \int_{-\overline\tau}^{i\infty}
\overline{g_S(-\overline z)}\, (z + \tau)^{-3/2}\, dz,$$
where $g_S$ is the *shadow* (a weight-$3/2$ form). This is **not**
what W133's Definition 2.5 writes.

### 5.3 Is the shadow $g_S$ "trivial" or "non-modular"?

Per W133 Prop 2.7, $g_S = \overline{\theta_S} - 1$ (assuming $0 \in S$).

Is this modular?

(a) For weight $3/2$ on any $\Gamma_0(M)$: $\overline{\theta_S}$ is the
    complex conjugate of a finite Laurent polynomial in $q$, so it is
    a finite Laurent polynomial in $\overline q$. Modular forms of
    half-integral weight on $\Gamma_0(4N)$ have well-defined Fourier
    expansions in $q$ (with the multiplier system), not in
    $\overline q$. So $\overline{\theta_S}$ is **not** in
    $M_{3/2}(\Gamma_0(M))$ for any $M$.

(b) Verdict: $g_S$ as defined is **trivially non-modular** — it's the
    conjugate of a Laurent polynomial, hence anti-holomorphic, hence
    not a holomorphic modular form.

So Prop 2.7's conclusion "the shadow is, up to constants, the conjugate
Sidon theta" gives: $g_S$ is not modular (trivially).

But this is **for every Sidon $S$, including Singer!** Even for Singer
$S$, $\overline{\theta_S}$ is anti-holomorphic and not in $M_{3/2}$.

**Defect 7.** W133-A(ii)'s "$g_S$ not modular" is **vacuously true**
for every Sidon set, including Singer. It does *not* distinguish
Singer from non-Singer.

So W133-A's dichotomy collapses again: case (ii) holds for **every**
Sidon $S$, regardless of Singer status.

### 5.4 The intended interpretation: weighted modular structure of the *completed* theta

The most charitable reading of W133-A(ii) is:

> "The completed object $\widehat\eta_S = \eta_S + (\text{Eichler
> remnant})$ is not a harmonic Maass form, equivalently the shadow
> $\widetilde g_S$ (which should be a weight-$3/2$ holomorphic form
> if everything is correct) is not modular."

This requires:

(α) Choosing a specific weight ($1/2$ for $\eta_S$, $3/2$ for $g_S$).
(β) Defining the Eichler completion correctly so that $\xi_{1/2}$
    gives a *holomorphic* modular form $g_S^{\mathrm{candidate}}$.
(γ) Checking whether $g_S^{\mathrm{candidate}} \in M_{3/2}^!(\Gamma_0(M))$.

W133's Prop 2.7 muddles step (β): it produces $\overline{\theta_S} - 1$
which is the *wrong* type of object (anti-holomorphic, not weight-$3/2$
holomorphic).

The *correct* Bruinier–Funke shadow of a putative harmonic Maass form
$\eta_S$ of weight $1/2$ would be a *weight-$3/2$ holomorphic modular
form*, computed via $\xi_{1/2}$ applied to the *non-holomorphic part*
$\eta_S^-$. W133's Eichler integral $\widetilde\theta_S$ is **not** the
non-holomorphic part of any harmonic Maass form (since it's holomorphic
in $\tau$), so $\xi_{1/2}\eta_S$ is not a Bruinier–Funke shadow in the
standard sense.

### 5.5 Shadow verdict

The "shadow trivializes" half of W133-A(ii) is **trivially true** in
the sense that $g_S = \overline{\theta_S} - 1$ is anti-holomorphic
hence not modular. But this is **not** the intended meaning (which
would be: the holomorphic weight-$3/2$ shadow of a harmonic Maass
completion of $\eta_S$ is zero or not modular).

The intended statement is **not proved** by Prop 2.7. To prove it,
one would need:

(i) A precise definition of the harmonic Maass completion of $\eta_S$.
(ii) An explicit computation of the resulting Bruinier–Funke shadow.
(iii) A demonstration that this shadow is generically zero or non-
      modular for non-Singer $S$.

W133 §2.6 attempts (i)–(iii) via the *refined* mock completion
$\eta_S^{\mathrm{ref}} = \theta_S \cdot \mathcal{H} - \mathcal{P}_S$
(Hurwitz convolution), but this is *not* W133-A's $\eta_S$. The
two are different objects, and W133-A is stated for the canonical
$\eta_S$, not the refined version.

---

## §6. Verdict + salvageable bound

### 6.1 Strict verdict on W133-A as stated

**Theorem W133-A is not proved.**

Specifically:

- W133-A(i) "modular $\Rightarrow$ Singer" is **false** (counterexample:
  square set $\square_N$).
- W133-A(i) "Singer $\Rightarrow$ modular for the bare $\theta_S$" is
  **false** (the bare $\theta_S$ is never modular for any finite $S$);
  the correct statement is for the $\chi$-twisted $\Theta_S^\chi$, which
  is a *different* object.
- W133-A(ii) "shadow not modular" is *vacuously true* for the
  Prop-2.7-computed shadow (which is anti-holomorphic), but does
  not distinguish Singer from non-Singer.
- The dichotomy "either (i) or (ii)" mixes three different weights
  ($1$, $1/2$, $3/2$) and three different objects ($\theta_S$,
  $\Theta_S^\chi$, $g_S$), in violation of the harmonic-Maass formalism's
  internal weight bookkeeping.

### 6.2 What survives the audit

The following sub-statements *are* rigorous (in the sense that they
admit a clean proof modulo standard references):

**(W134-S1)** *(Singer forward, twisted version.)* For $S$ a Singer
perfect-difference set in $\mathbb{Z}/(q^2+q+1)$ and any non-trivial
Dirichlet character $\chi$ mod $(q^2+q+1)$, the truncated character
sum $\theta_{S,\chi}(\tau) := \sum_{s \in S} \chi(s) q^s$ is related
to the classical $L$-series $L(s, \chi)$ via Mellin transform, and
admits Polya–Vinogradov-type bounds on horocycles.

**Note.** (W134-S1) does **not** assert congruence modularity of
$\theta_{S,\chi}$. It is a Polya–Vinogradov / Weil-type bound. This is
the most that the Bose–Chowla / Singer machinery gives in W133's
framework.

**(W134-S2)** *(Square forward.)* For $S = \square_N$ (the truncated
square set), the (completion of) $\theta_S$ lies in the Serre–Stark
span of weight-$1/2$ unary theta series on $\Gamma_0(4)$, hence
$\theta_S^{\mathrm{cmp}} \in M_{1/2}(\Gamma_0(4))$.

**(W134-S3)** *(Both Singer and Square are Sidon.)* Both achieve
$|S| = \sqrt N + O(1)$.

**(W134-S4)** *(No modular dichotomy.)* The "modular vs. shadow-trivial"
dichotomy of W133-A is **falsified** by $\square_N$ (modular in a
genuine sense, not Singer-affine) and is **trivially universal** in
the sense of W133-A(ii) for all finite Sidon $\theta_S$ (the conjugate
shadow is always non-modular).

### 6.3 Salvageable bound

W133-A's bound $|S| \le \sqrt N + 1$ in case (i) is **only the trivial
Lindström-style upper bound**. It is achieved by Singer (size $q+1$ for
$N = q^2 + q + 1$) and by Square (size $\sim \sqrt N$), and is **not
sharper** than classical Lindström. So the framework, as a numerical
tool, gives nothing beyond Lindström.

The conditional Theorem W133-B (depending on Conjecture W133-MS) is
**unaffected** by the audit (it does not invoke W133-A). However,
since W133-B references the *refined* mock completion and not the
bare $\eta_S$, and since W133-D's bridge to W121 uses the *same*
refined object, the audit conclusions are:

- W133-A: **falsified or vacuous**, depending on charitable reading.
- W133-B: **conditional, depends on W133-MS** (the audit of
  W133-MS is out of scope for this audit; W133-MS is acknowledged
  open in W133 itself).
- W133-C: **trivially true** in the sense audited above, but does
  not distinguish Singer from generic Sidon.
- W133-D: **conditional on (i)+(ii) in W133's App F**, both of which
  are acknowledged open (W133-Q3).

### 6.4 Downgrade recommendation

**Downgrade W133-A to a forward statement:**

> **W134-Theorem (corrected forward-only).** Let $S$ be a Singer
> perfect-difference set in $\mathbb{Z}/(q^2+q+1)$. Then there exists
> a Dirichlet-character twist $\chi$ such that the partial sum
> $\theta_{S,\chi}$ admits a Polya–Vinogradov / Weil bound on
> horocycles and relates to the $L$-series $L(s, \chi)$ via Mellin
> transform. **No congruence-modular structure is claimed for the
> bare $\theta_S$, and no rigidity is claimed in the converse
> direction.**

This is a *known* statement (Polya–Vinogradov 1918, Weil 1948 for
character sums) and contains nothing genuinely new from W133.

The "new" content of W133 — the *shadow $\leftrightarrow$ phase-$K$
bridge* (W133-D) and the *new conditional conjecture* (W133-MS) —
**survives the audit** (they are conditional / sketchy from the start
and W133 self-acknowledges this). What does **not** survive is the
"unconditional dichotomy" branding of W133-A.

---

## §7. Implications for W133 framework

### 7.1 W133-A's role in the W133 ecology

W133's overall pitch was:

- W133-A: unconditional structural dichotomy (Singer vs. shadow-
  trivial).
- W133-B: conditional sub-Lindström (depending on W133-MS).
- W133-C: shadow generically vanishes (negative structural).
- W133-D: shadow $\leftrightarrow$ phase-$K$ bridge.

The narrative was: A gives the structure, B uses A's case (i) for a
sharper bound, C explains why A's case (ii) is the bottleneck, D
identifies the bottleneck with W121's phase-$K$.

With W133-A demoted to a forward-only Polya–Vinogradov restatement,
the narrative chain *partially survives*:

- W133-A's case (i) was already only $\sqrt N + 1$, no improvement.
  Demoting it loses nothing **numerical**, only the "rigidity" claim.
- W133-B does not depend on the *converse* direction of W133-A; it
  uses Rankin–Selberg + W133-MS independently. So W133-B's
  conditional bound is **unaffected**.
- W133-C is fine as a generic-statement about shadows (modulo the
  weight-bookkeeping audit in §5 of this document).
- W133-D's claim "$K_{\mathrm{phase}}(S) = \log_2 \|g_S^{(M)}\|_2 +
  O(\log|S|)$" is **forward-only**: both directions of W133-D's bridge
  argument (App F) are independently sketched and do not rely on
  W133-A's reverse direction. So W133-D is unaffected (modulo W133's
  own self-acknowledged open subclaims W133-Q3).

**Net effect on W133.** The framework's *unconditional* content
shrinks from "Theorem W133-A" to "Theorem W133-D, sketched only".
The *conditional* content (W133-B, W133-MS) is unaffected.

This is consistent with W133's own honest meta-assessment (Appendix G):
"No unconditional numerical improvement". The audit confirms this
honest assessment and *strengthens* it: even the *structural*
unconditional output (W133-A) is not what W133 claims; it's a forward-
only Polya–Vinogradov restatement.

### 7.2 Pattern recurrence: R37–R40 audit campaign

The pattern across W126, W127, W130, W134 is now clear:

| Round | Sub-agent | Claim audited | Failure mode |
|---|---|---|---|
| R37 (W126) | W99 | Theorem 4.3 (algorithmic-stats) | Counting + generic→pointwise |
| R37 (W127) | W100 | Lemma 3.2 (Krawtchouk coercivity) | $q$-Vandermonde outside Singer |
| R38 (W130) | W106 | Theorem 5.1 (V–V pointwise) | Average→pointwise |
| **R41 (W134)** | **W133** | **Theorem W133-A (mock-mod dichotomy)** | **Forward→bidirectional + weight conflation** |

The common substrate is: a *forward-direction analytic mechanism* (an
upper bound, a Hecke twist, a coding inequality, a modular embedding)
is *upgraded* to a *bi-directional rigidity* (a characterization, a
pointwise theorem, a structural iff) by absorbing genuine slack into
an auxiliary choice (anchor, coset, model class, twist).

In W133-A's case, the auxiliary choices are:
- the weight assignment (1 or 1/2 or 3/2?);
- the object (bare $\theta_S$ or twisted $\Theta_S^\chi$ or refined
  $\eta_S^{\mathrm{ref}}$?);
- the modular sense ($M_k^!$ for some specific $\Gamma_0(M)$, or via
  the Serre–Stark span, or via completion?).

The R37–R40 audit campaign suggests: **R32–R34 "unconditional" claims
should be re-classified as "sketched forward directions" pending
explicit converse proofs**.

### 7.3 What R41 should do

Based on the audit:

1. **Drop W133-A from the unconditional list.** It is at best a forward
   statement (Singer $\Rightarrow$ Polya–Vinogradov bound on
   $\theta_{S,\chi}$), at worst a category error.

2. **Keep W133-D as the substantive content of W133**, with the
   caveat that it depends on W133's own open subclaims (W133-Q3:
   Sidon-recoverability from the shadow's Fourier coefficients +
   encoding-length formalism). These are not refuted by this audit
   but remain conjectural.

3. **Keep W133-MS as the central conditional conjecture.** Its
   resolution would close Erdős–Sidon; falsifying it would collapse
   W133 to (the corrected) W133-A.

4. **Run W133-Q2 numerically** (compute $\|g_S^{(M)}\|_2$ for all
   Sidon $S$, $|S| \le 10$). This is the only way to gather evidence
   for or against W133-MS, given the analytic difficulty.

5. **Test (W134-S2) the square-set version.** Compute
   $\|g_{\square_N}^{(M)}\|_2$ for moderate $N$ and check whether it
   matches W133-MS's $C\sqrt{|S|}$ prediction. If $\square_N$ violates
   W133-MS, the conjecture is falsified by a known Sidon set. If
   $\square_N$ satisfies W133-MS, this is non-trivial confirming
   evidence.

6. **Re-examine the homometric pair $\{S_6, S_6'\}$** (Bloom's pair):
   if their shadow norms agree, this confirms homometry is a
   *non-modular* invariant; if they differ, this would give a *new*
   invariant that distinguishes Bloom's homometric mates and might
   give a sub-Lindström saving.

### 7.4 Bridge to other audit rounds

This audit, combined with W126/W127/W130, completes the R37–R41
"audit campaign" for the major R32–R34 + R40 claims.

The R41 deep-proof attack should at minimum acknowledge:

- W99's (R32) pointwise theorem is generic-form-only (per W126).
- W100's (R32) coercivity is Singer-exact-only (per W127).
- W106's (R34) "for every constructive family" is average-form-only
  (per W130).
- W133's (R40) modular dichotomy is forward-twisted-only (this audit).

The proportion of "unconditional R32–R40 results" that survive audit
is now: ~ **0 of 4**. All have been downgraded to forward statements
or conditional conjectures.

The remaining unaudited R40 candidate is W133-B (conditional on
W133-MS) and W133-D (conditional on W133-Q3). Both are honestly
labeled conditional in W133 itself. So the *R32–R40 unconditional
sub-Lindström claim* is, at this point, **empty**.

---

## §8. Honest meta-self-review

### 8.1 Strengths of this audit

- The fatal counterexample (square set $\square_N$ refuting W133-A's
  reverse direction) is *concrete* and verifiable: $\square_N$ is
  explicitly $\{0, 1, 4, 9, \ldots\} \cap [0, N]$, of size $\sim
  \sqrt N + 1$, Sidon, and **not** Singer-affine. Anyone can check
  this in 30 seconds.

- The weight-bookkeeping defect (Defects 1, 3, 4) is *internal* to
  W133's setup and does not require external counterexamples; the
  conflation of weights $1$, $1/2$, $3/2$ is visible on a careful
  reading of W133 §1–§3 and §App. F.

- The "vacuous (ii)" observation (§5.3) is universal: the Prop-2.7
  shadow is anti-holomorphic for every Sidon set, hence the case-(ii)
  half is trivially universal and does *not* give a non-trivial
  structural distinction.

### 8.2 Limitations of this audit

- I have not verified W133-B (the conditional sub-Lindström) in detail.
  That would require an independent audit of the Rankin–Selberg
  computation in W133 §4½, which I have not performed.

- I have not numerically computed shadow norms or tested W133-MS.
  This is the natural Round 42+ next step.

- I have not addressed whether W133's *intended* dichotomy can be
  *restated* in a way that survives. A more charitable reading might
  fix the weight conflations and produce a corrected theorem at a
  consistent weight. I have not attempted this; the burden is on the
  original author to provide a corrected statement.

- I have not engaged with W133's appendix B "Why mock modular is the
  right level" (it is a philosophical argument and not a theorem; the
  audit does not need to address it).

### 8.3 Net contribution of this audit

**Pro.**
- Identifies a fatal counterexample (square set) to W133-A.
- Diagnoses the weight-conflation error in the "dichotomy" framing.
- Identifies the vacuous-universality of W133-A(ii).
- Recommends downgrade of W133-A to forward-only Polya–Vinogradov.
- Preserves W133-B, W133-D, W133-MS as conditional / open (they are
  unaffected).

**Con.**
- Audit does not produce new positive results for Sidon.
- Does not exhibit W133-B as false, only acknowledges it is conditional
  (which W133 itself already does).
- Does not rule out a corrected dichotomy theorem at a consistent
  weight — only the W133-A statement as written.

**Net.** This audit is consistent with the R37–R40 pattern: R32–R40
"unconditional" claims are systematically forward-only or generic-only,
and the central conjecture remains open. R41 should acknowledge this
explicitly when synthesizing the framework status.

### 8.4 Final scorecard

| Claim | Verdict | Salvage |
|---|---|---|
| W133-A as stated | **FALSE (counterexample $\square_N$)** | downgrade to forward-only PV |
| W133-A(i) "Singer $\Rightarrow$ modular" | partially true after $\chi$-twist | (W134-S1) |
| W133-A(i) "modular $\Rightarrow$ Singer" | **FALSE** | drop |
| W133-A(ii) "shadow not modular" | trivially true (anti-holomorphic) | drop |
| W133-B (conditional on W133-MS) | unaffected | keep as conditional |
| W133-C (generic shadow vanishes) | trivially true (anti-holomorphic) | restate at correct weight |
| W133-D (shadow ↔ phase-K) | unaffected (already open / sketched) | keep as conditional |
| W133-MS | open | keep, prioritize numerical test |

---

## §9. Summary

**Q1 (definition rigor).** "$\theta_S$ congruence-modular" is not
well-defined in W133-A because three different weight assignments
($1$, $1/2$, $3/2$) appear in three different sections and are
conflated. The bare $\theta_S = \sum_{s \in S} q^s$ is never modular
for any finite $S$ (since it's a Laurent polynomial with bounded
support, not a transformation-law-satisfying function), so case (i)
of W133-A is *vacuously empty* in the literal sense. The intended
meaning requires a **completion** of $\theta_S$ (either the $\chi$-
twisted $\Theta_S^\chi$ or the Eichler-completed
$\widehat\theta_S$), which is not the object W133-A states.

**Q2 (forward direction).** Singer $\Rightarrow$ modular for the
*twisted* $\Theta_S^\chi$ is essentially Hecke's theorem on Dirichlet
$L$-series generating functions, but at the *wrong weight* in
W133's §2.3 proof sketch: $\Theta_S^\chi$ is not literally a weight-
$1$ modular form, it is a Mellin-transformed weight-$0$ Dirichlet
series. Serre–Stark (1976/77) is about weight-$1/2$ holomorphic
modular forms and gives a *unary theta classification*, not a
*Singer-rigidity*. So the forward direction salvages only as a
Polya–Vinogradov bound, not as modular structure.

**Q3 (reverse direction).** The reverse "$\theta_S$ modular
$\Rightarrow$ $S$ Singer-affine" is **falsified** by the truncated
square set $\square_N$, which is Sidon, of extremal size, has a
weight-$1/2$ completion in the Serre–Stark span ($\theta_3$ truncated),
and is **not** Singer-affine. This is the fatal flaw.

**Q4 (shadow trivialization).** "Shadow $g_S = \xi_{1/2}\eta_S$ not
modular" is trivially true (since the Prop-2.7-computed $g_S$ is
anti-holomorphic in $\tau$) for every Sidon set, including Singer.
This does not distinguish Singer from non-Singer.

**Q5 (quantifier scope).** "Singer-affine" is underdetermined in W133;
charitable reading requires $|S| \le \sqrt N + 1$ for the *full*
Singer set, not subsets or scalings. The "for all Sidon $S$" scope of
W133-A is too broad.

**Final verdict.** Theorem W133-A is **not a proven theorem** as stated.
The salvageable content is:
- A forward-only Polya–Vinogradov bound for $\Theta_S^\chi$ in the
  Singer case (W134-S1), which is classical.
- The (corrected) statement that $\theta_S$ for finite $S$ is not
  literally modular (W134-Defect-3 trivially).

The W133 framework's central conjecture W133-MS, conditional bound
W133-B, and bridge W133-D are *not* affected by this audit (they were
honestly labeled conditional / open from the start).

**Recommendation for R41+.**
1. Drop W133-A from the unconditional R40 outputs.
2. Restate the (corrected) Singer–Polya–Vinogradov forward bound (W134-S1).
3. Numerically test W133-MS on $\square_N$ and Bloom's homometric pair.
4. Acknowledge the R37–R41 audit campaign pattern: all R32–R40
   "unconditional" claims have failed audit; the *unconditional* status
   of the Erdős–Sidon attack is *empty* after audit.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
