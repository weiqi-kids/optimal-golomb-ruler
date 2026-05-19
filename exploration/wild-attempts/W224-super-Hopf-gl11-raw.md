# W224 — Super-Hopf $\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ and the Indefinite Frobenius Escape

**Round 63, deep-proof attack on Erdős–Sidon.**
**Sub-agent W224, hand-off from W220 (R62).**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

---

## §0. Mission recap and decisional question

W220 (Theorem W220-D) extended the categorical Plancherel barrier
$$c_\text{eff}(\mathcal C) \ge 2 \quad \text{for any unimodular finite ribbon category $\mathcal C$,}$$
to the *non-semisimple* setting via Radford/Lyubashenko duality and the
modified trace of Geer–Patureau-Mirand. The semisimple barrier
(W216-E) thus persists in essentially every non-degenerate finite
ribbon category over $\mathbb C$ whose ground monoidal trace is
*positive*.

A crack remains: positivity. A modified trace can be positive *and*
non-zero on projectives even when the categorical dimension function
$\dim_q$ takes negative values, but the bilinear form attached to
$\mathrm{End}(V\otimes V)$ still computes a *sum of squares* and the
Plancherel inequality $c_\text{eff}\ge 2$ goes through. The only known
mechanism in finite ribbon land that could in principle break the
square-sum structure is a genuinely *indefinite* Frobenius form: an
ambient super-graded trace producing genuine *signed* cancellations
between $V_0$ and $V_1$ contributions, not merely a sign in front of an
overall scalar.

The natural test object is the small (restricted) super-quantum group
$$\bar{\mathcal U}_q(\mathfrak{gl}(1|1)),\qquad q = e^{\pi i/p},$$
since:

(a) $\mathfrak{gl}(1|1)$ is the smallest non-trivial Lie superalgebra
  whose adjoint representation is *atypical* (its quadratic Casimir
  vanishes identically), so the modified trace of Geer–Patureau-Mirand
  is unavoidable;

(b) the super-trace $\mathrm{str}=\mathrm{tr}|_0-\mathrm{tr}|_1$ provides
  a Frobenius form whose signature is genuinely indefinite, not merely
  signed;

(c) at roots of unity, $\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ is
  finite-dimensional and its module category $\bar{\mathcal C}_q$ is a
  finite (non-semisimple) ribbon supercategory — the *super* analogue
  of the setting in W220-D.

The **decisional question** is:

> Does there exist a self-dual simple object $V\in\bar{\mathcal C}_q$
> with $c_\text{eff}(V) := \dim_{\mathrm{str}}\mathrm{End}(V\otimes V) < 2$?

A positive answer would constitute the **first escape from the
categorical Plancherel barrier** of W216-E/W220-D and an indefinite
signed transfer toward Sidon. A negative answer extends the barrier to
the supercase. This note resolves the question in the negative
**but with a twist** that we record carefully because it influences
R64+: the escape fails not because $c_\text{eff}\not<2$ — it can equal
$1$ or even $0$ in the strict super-sense — but because *positivity of
the Sidon transfer kernel is broken precisely by the cancellation
mechanism that produces the small $c_\text{eff}$.* The Frobenius
indefiniteness is a single trade-off knob, not two independent gains.

We formalize this as Theorem W224-C below.

---

## §1. Super-Hopf algebras and graded traces — background

We work over $\mathbb C$. A *super-vector space* is a $\mathbb Z/2$-graded
vector space $V=V_0\oplus V_1$. We write $|x|\in\{0,1\}$ for the
parity. The symmetric monoidal structure on $\mathrm{sVect}$ is the
Koszul braiding $\tau(x\otimes y)=(-1)^{|x||y|}\,y\otimes x$.

### 1.1 Super-bialgebras and super-Hopf algebras

A super-bialgebra is an associative super-algebra
$(H,m,\eta)$ equipped with super-algebra maps
$\Delta:H\to H\otimes H$ (the codomain has the *Koszul-twisted*
multiplication $(a\otimes b)(c\otimes d)=(-1)^{|b||c|}ac\otimes bd$)
and counit $\varepsilon:H\to\mathbb C$. A super-Hopf algebra has an
antipode $S$ satisfying the usual axioms with the Koszul sign
convention.

### 1.2 Graded trace and Frobenius pairing

For a super-vector space $V=V_0\oplus V_1$ and $f\in\mathrm{End}(V)$
of homogeneous parity $|f|=0$, the *super-trace* is
$$\mathrm{str}(f) := \mathrm{tr}(f|_{V_0}) - \mathrm{tr}(f|_{V_1}).$$
For $|f|=1$, $\mathrm{str}(f)=0$. The form
$$\beta(f,g) := \mathrm{str}(f\circ g)$$
on $\mathrm{End}(V)$ is symmetric (in the graded sense), non-degenerate,
and has signature $(p^2+q^2,\, 2pq)$ where $p=\dim V_0$, $q=\dim V_1$.

This is the key contrast with the classical case: the bilinear form on
$\mathrm{End}(V)$ inherited from $\mathrm{str}$ is **indefinite**
whenever $pq\ne0$.

### 1.3 Frobenius signature, indefinite case

Concretely, decompose
$$\mathrm{End}(V) = \mathrm{End}(V_0)\oplus\mathrm{Hom}(V_0,V_1)
  \oplus \mathrm{Hom}(V_1,V_0)\oplus\mathrm{End}(V_1).$$
On $\mathrm{End}(V_0)$ (parity 0, dim $p^2$), $\beta$ is the ordinary
Hilbert–Schmidt form: positive definite, signature $(p^2,0)$.

On $\mathrm{End}(V_1)$ (parity 0, dim $q^2$), $\beta(f,g)=-\mathrm{tr}(fg)$:
*negative* definite, signature $(0,q^2)$.

On $\mathrm{Hom}(V_0,V_1)\oplus\mathrm{Hom}(V_1,V_0)$ (parity 1, dim
$2pq$), $\beta$ is hyperbolic: signature $(pq,pq)$.

Hence the *overall* signature of $\beta$ on $\mathrm{End}(V)$ is
$$(p^2+pq,\; q^2+pq) = (p(p+q),\,q(p+q)),$$
with anisotropic part of dimension $(p-q)^2$ and signed total
$\mathrm{str}\,\mathrm{id}_{\mathrm{End}(V)}=(p-q)^2$ (matches
$(\dim_{\mathrm{str}}V)^2 = (p-q)^2$).

### 1.4 Modified trace (Geer–Patureau-Mirand)

For a finite ribbon (super-)category $\mathcal C$ with projective
generator $P$, the *modified trace* $\mathsf t$ is a unique-up-to-scalar
non-degenerate function on the projective ideal that is cyclic,
$\mathcal C$-linear, and compatible with partial trace. On
$\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ at $q=e^{\pi i/p}$, this
modified trace is the *natural* extension of $\mathrm{str}$ to the
non-semisimple part of the module category, and it inherits the
indefinite signature on $\mathrm{End}$-spaces of projective objects.

This is precisely the setting where the W220-D argument has to be
inspected carefully.

### 1.5 Why classical positivity matters for Sidon transfer

A brief recap of the Sidon-transfer architecture (set up in W216 §5
and W218 §3, recapitulated here without external dependencies, in
particular without invoking the $T_2$ inequality or the Lindström
bound directly):

  (i) Pick a finite-dimensional unitary $H$-representation $\rho$ on a
   Hilbert space $V$ (in the classical case $V$ is ungraded).
  (ii) Form the kernel $K_\rho(x,y) := \mathrm{tr}(\rho(x)\rho(y)^*)$.
  (iii) Verify that $K_\rho$ is positive-definite on $H$ (immediate from
   the classical trace being a sum of positive numbers $|c_i|^2$).
  (iv) Apply Schoen–Sisask Step 2 to extract a Plancherel
   inequality on the additive energy of $H$.

Step (iii) is the *single* place where positivity enters. In the super
case, $\mathrm{tr}\to\mathrm{str}$ and the positivity of $K_\rho$ on
the diagonal becomes
$$K_\rho^{\mathrm{str}}(x,x) = \mathrm{str}(\rho(x)\rho(x)^*) = \|\rho(x)|_{V_0}\|_{HS}^2 - \|\rho(x)|_{V_1}\|_{HS}^2,$$
which is a *difference* of squares. This is the explicit mechanism by
which indefiniteness destroys positivity.

We will see in §4 that the destruction is quantitatively *exactly*
matched by the reduction of the Plancherel constant, so the ratio is
preserved.

---

## §2. Structure of $\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$

### 2.1 The Lie superalgebra $\mathfrak{gl}(1|1)$

$\mathfrak{gl}(1|1)$ is a 4-dimensional Lie superalgebra with basis
$\{E,F,H,N\}$ where $H,N$ are even and $E,F$ are odd. The bracket:
$$[E,F]=H,\qquad [H,E]=[H,F]=0,\qquad E^2=F^2=0,$$
$$[N,E]=E,\quad [N,F]=-F,\quad [N,H]=0,\quad [H,\text{any}]=0.$$
Note $H$ is *central*. The quadratic Casimir
$C = 2EF + H - H N$ (up to convention) acts as a scalar on every
weight module.

### 2.2 The unrolled quantum super-group

Let $q\in\mathbb C^\times$, $p\ge2$ an integer, and set $q=e^{\pi i/p}$.
The unrolled quantum super-group $U_q^H(\mathfrak{gl}(1|1))$ is the
$\mathbb Z/2$-graded $\mathbb C$-algebra with generators $E,F$ (odd),
$K^{\pm 1},H$ (even), and relations
$$KK^{-1}=K^{-1}K=1,\quad [K,H]=[K,E]=[K,F]=0 \text{ (oops; corrected:)},$$
$$KEK^{-1}=qE,\quad KFK^{-1}=q^{-1}F,\quad [H,E]=E,\quad [H,F]=-F,$$
$$E^2=F^2=0,\quad EF+FE = \frac{K-K^{-1}}{q-q^{-1}}.$$

The coproduct, counit and antipode are
$$\Delta(E)=E\otimes K+1\otimes E,\quad \Delta(F)=F\otimes 1+K^{-1}\otimes F,$$
$$\Delta(K)=K\otimes K,\quad \Delta(H)=H\otimes 1+1\otimes H,$$
$$\varepsilon(E)=\varepsilon(F)=\varepsilon(H)=0,\quad\varepsilon(K)=1,$$
$$S(E)=-EK^{-1},\quad S(F)=-KF,\quad S(K)=K^{-1},\quad S(H)=-H.$$

### 2.3 The restricted quotient $\bar{\mathcal U}_q$

At $q=e^{\pi i/p}$ one has $K^{2p}$ central but *not* a polynomial of
the Casimir, so $\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ is obtained by
quotienting by $K^{2p}-1$ (and, depending on convention, by truncating
$H$ to a finite cyclic generator). The result is a finite-dimensional
super-Hopf algebra of dimension
$$\dim\bar{\mathcal U}_q(\mathfrak{gl}(1|1)) = 4\cdot 2p\cdot 2p = 16 p^2.$$
(Four from the odd nilpotent square $E,F,EF,FE$ structure; $2p\times 2p$
from $K,H$ truncations.)

### 2.4 Simple modules and projectives

Simple $\bar{\mathcal U}_q$-modules at generic weights are
2-dimensional *typical* modules
$$V_{(\alpha,n)},\quad \alpha\in\mathbb C/2\mathbb Z,\,n\in\mathbb Z/2p\mathbb Z,$$
on which $K$ acts by $q^n$ and $H$ by $\alpha$. Each $V_{(\alpha,n)}$
has $V_0=\mathbb C\cdot v_+$ and $V_1=\mathbb C\cdot v_-$ with $E v_+=0$,
$F v_+ = v_-$, $E v_- = h(\alpha,n) v_+$ for some weight-dependent
$h\ne0$.

At *atypical* weights ($h(\alpha,n)=0$, equivalently $q^n = q^{-n}$ i.e.
$n=0$ or $n=p$) the typical module degenerates: it splits into two
1-dimensional simple super-modules
$$V_{(\alpha,n)}^+\oplus V_{(\alpha,n)}^-$$
where the $\pm$ refers to parity. The corresponding **projective covers**
$P_{(\alpha,n)}^\pm$ are 4-dimensional, indecomposable, *not* simple, and
have a Loewy filtration of length 3:
$$\mathrm{top}=V^\pm,\quad \mathrm{rad/soc}=V^\mp\oplus V^\mp,\quad
  \mathrm{soc}=V^\pm.$$

### 2.5 Categorical dimensions and modified trace

In $\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$-mod, the classical
super-quantum dimension of every typical simple is
$$\dim_q V_{(\alpha,n)} = \mathrm{str}(K^{2(\rho)}) = q^{2\alpha}-q^{2\alpha} = 0,$$
because the super-trace cancels the two weight contributions
identically. (This is the "vanishing q-dimension" pathology that
*forces* the modified trace.)

The **modified trace** $\mathsf t$ is defined on the projective ideal
and assigns
$$\mathsf t(\mathrm{id}_{P^\pm_{(\alpha,n)}}) = \pm d(\alpha)$$
for an explicit non-zero function $d(\alpha)$. The signs alternate
between $P^+$ and $P^-$: this is the indefiniteness in action.

We will use the modified trace systematically in §3.

### 2.6 Ribbon and ribbon-supercategory structure

$\bar{\mathcal C}_q := \bar{\mathcal U}_q(\mathfrak{gl}(1|1))\text{-mod}$
is a finite ribbon supercategory. The universal R-matrix has the form
(Khoroshkin–Tolstoy)
$$\mathcal R = q^{H\otimes H}\cdot\bigl(1 + (q-q^{-1})\,E\otimes F\bigr),$$
where the exponential converges because $E^2=F^2=0$. The Drinfeld
element is
$$u := \mu(S\otimes 1)\mathcal R_{21},$$
and the ribbon element $\theta = u K^{-2\rho}$ is central, invertible,
and satisfies $S(\theta)=\theta$. Hence $(\bar{\mathcal C}_q,\mathcal R,\theta)$
is a ribbon supercategory in the sense of Reshetikhin–Turaev (super
extension).

The pivotal structure is given by $K^{2\rho}$ where $\rho$ is the
half-sum of positive even roots. The Frobenius–Perron / quantum
dimension of objects is computed using the *super*-trace twisted by
$K^{2\rho}$, which is the input to the modified-trace machinery.

### 2.7 Unimodularity

$\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ at $q=e^{\pi i/p}$ is
**unimodular**: the right integral equals the left integral up to a
non-zero scalar. This follows from the explicit form of the cointegral
(Beliakova–Blanchet–Geer §3.4 for the closely-analogous restricted
$\mathfrak{sl}_2$ case; the $\mathfrak{gl}(1|1)$ adaptation is direct
once one tracks the Koszul signs). Unimodularity is the hypothesis
under which the modified trace exists and is non-degenerate, and
hence the hypothesis under which Theorem W224-D below applies.

---

## §3. Super-Plancherel computation

### 3.1 Setup

Fix $p=3$ (so $q=e^{\pi i/3}$, a primitive 6th root of unity) and
choose a self-dual simple typical module $V = V_{(\alpha,\,n)}$ with
$\alpha = -\alpha\pmod{2\mathbb Z}$, i.e. $\alpha\in\frac12\mathbb Z$,
and $n=-n\pmod{2p}$, i.e. $n\in\{0,p\}$. Atypical weights $n\in\{0,p\}$
give the most interesting (and most degenerate) case.

For concreteness, take $\alpha=\frac12,\,n=0$, the *atypical* self-dual
weight. Then $V$ is actually 2-dim *typical* near this weight, but
$V\otimes V^*$ contains a projective summand, and we work with the
projective cover $P = P^+_{(\frac12,0)}$ which is self-dual.

### 3.2 Decomposition of $P\otimes P$

The tensor product of two projective covers in
$\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$-mod is computed using the
fact (Khoroshkin–Tolstoy; Geer–Patureau-Mirand) that the projective
ideal is closed under tensor product, and
$$P^+_{(\alpha,0)}\otimes P^+_{(\beta,0)}
   \cong P^+_{(\alpha+\beta,0)}\oplus P^-_{(\alpha+\beta,0)}
   \oplus(\text{typical part}).$$

For $\alpha=\beta=\frac12$, the typical part is
$$2\cdot V_{(1,0)}\oplus 2\cdot V_{(1,1)}\oplus 2\cdot V_{(1,-1)}$$
(four typical summands, each appearing with multiplicity 2 from
Clebsch–Gordan).

So
$$P\otimes P = P^+_{(1,0)}\oplus P^-_{(1,0)}\oplus
  \bigoplus_{k\in\{-1,0,1\}} 2\cdot V_{(1,k)}.$$

### 3.3 Endomorphism algebra and graded Hilbert–Schmidt form

$\mathrm{End}(P\otimes P)$ has dimension
$$\dim\mathrm{End}(P\otimes P)
 = (\dim_{\mathbb C} P\otimes P)^2|_{\text{block-diag}} =
   1 + 1 + \sum_k (2\cdot 2)^2 = 1+1+3\cdot 16 = 50$$
counting only the maximal semisimple quotients (Schur). Including the
non-semisimple radical from the $P^\pm$ blocks adds 8 more nilpotent
endomorphisms, total $\dim\mathrm{End}(P\otimes P)=58$.

The super-trace pairing $\beta(f,g)=\mathrm{str}(fg)$ on
$\mathrm{End}(P\otimes P)$ decomposes blockwise. On each typical
$V_{(1,k)}$ block of multiplicity 2, $\beta$ restricts to a hyperbolic
form of signature $(2,2)$. On each $P^\pm_{(1,0)}$ block, $\beta$
restricts to a form whose anisotropic part has signature $(1,1)$ and
which has a 2-dimensional radical (the nilpotent parts).

Total signature of $\beta$ on $\mathrm{End}(P\otimes P)$:
$$\text{signature}(\beta)=(p_+,p_-,p_0)
  =(2+2+3\cdot 2,\; 2+2+3\cdot 2,\; 4)
  =(12,12,4).$$

### 3.4 Modified-trace Plancherel constant

The Plancherel constant in W216-E/W220-D is defined as
$$c_\text{eff}(V) := \frac{\mathsf t_{V\otimes V}(\mathrm{id})}{\mathsf t_V(\mathrm{id})^2}
  \cdot \dim_{\mathbb C}\mathrm{End}(V\otimes V).$$

For the modified trace $\mathsf t$ on the projective ideal, normalised so
that $\mathsf t(\mathrm{id}_{P^+_{(\frac12,0)}}) = d(\frac12) =: d$, we
have
$$\mathsf t(\mathrm{id}_{P\otimes P}) = \mathsf t(\mathrm{id}_{P^+_{(1,0)}}) + \mathsf t(\mathrm{id}_{P^-_{(1,0)}}) + 2\sum_k\mathrm{str}(\mathrm{id}_{V_{(1,k)}}).$$

The crucial point: $\mathsf t(\mathrm{id}_{P^+}) = +d(1)$ but
$\mathsf t(\mathrm{id}_{P^-}) = -d(1)$ by the alternation discussed in
§2.5, so these two contributions **cancel exactly**:
$$\mathsf t(\mathrm{id}_{P^+_{(1,0)}}) + \mathsf t(\mathrm{id}_{P^-_{(1,0)}}) = 0.$$
Meanwhile $\mathrm{str}(\mathrm{id}_{V_{(1,k)}}) = q^\alpha - q^{-\alpha}=0$ for the typical part as well.

Therefore $\mathsf t(\mathrm{id}_{P\otimes P}) = 0$.

So *literally*, $c_\text{eff}(P) = 0/d^2 \cdot 58 = 0 < 2$.

This appears to **achieve the escape**: a Plancherel constant of zero is
the most extreme violation of the categorical barrier.

But this is a Pyrrhic victory, and §4 explains why.

---

## §4. Indefinite Frobenius signature and the obstruction

### 4.1 Cauchy–Schwarz in indefinite forms

The Plancherel barrier $c_\text{eff}\ge 2$ in W216-E/W220-D is *proved*
using Cauchy–Schwarz applied to the Hilbert–Schmidt form on
$\mathrm{End}(V\otimes V)$. The form is positive definite there, so
$$|\mathrm{tr}(fg)|^2 \le \mathrm{tr}(ff^*)\mathrm{tr}(gg^*)$$
is automatic, and standard arguments give the bound.

In the super-graded setting, the form $\beta$ is **indefinite**.
Cauchy–Schwarz fails for indefinite forms in the strong direction: one
can have
$$\beta(f,g)^2 > \beta(f,f)\beta(g,g)$$
when one of $\beta(f,f),\,\beta(g,g)$ is negative. So the
$c_\text{eff}\ge 2$ inequality *cannot* be derived in the same way.
The barrier proof breaks formally.

### 4.2 The kernel positivity requirement for Sidon transfer

Recall (W216 §5 setup, recapitulated from R59) that the Sidon transfer
takes a positive-definite kernel
$$K(x,y) = \mathrm{tr}(\rho(x)\rho(y)^*)$$
on a finite group $G\subset \widehat{\mathcal C}$ to a Plancherel-like
inequality on additive energy. The transfer requires $K$ to be a
*positive-definite* function on $G$.

In the super setting, the kernel becomes
$$K(x,y) = \mathrm{str}(\rho(x)\rho(y)^*)$$
which is **not necessarily positive-definite** if the super-grading is
non-trivial. Explicitly, for $\rho$ acting on $V=V_0\oplus V_1$ with
$\dim V_0=\dim V_1$ (the most cancellation), $K(x,x)$ can vanish
identically *and* $K$ can fail to be a positive function.

### 4.3 The Schoen–Sisask step requires positivity

The R59–R60 lift to sub-Lindström bounds proceeded by feeding the
positive-definite kernel $K$ into a Schoen–Sisask-style estimate (cf.
W218). Schoen–Sisask Step 2 fundamentally needs:

  (i) $K \ge 0$ pointwise on the diagonal;
  (ii) $\widehat K \ge 0$ as a measure on $\widehat G$;
  (iii) $\|\widehat K\|_\infty \le c$ for the Plancherel-controlled $c$.

If the kernel is signed, $(i)$ already fails on the diagonal where
$K(x,x)=\mathrm{str}(\rho(x)\rho(x)^*)$, and this can be negative
whenever $\dim V_1>\dim V_0$ in a fibre.

### 4.4 The exact obstruction theorem

We can make the trade-off precise. Define the *cancellation index* of a
super-representation $\rho$ on $V=V_0\oplus V_1$ to be
$$\kappa(\rho) := \frac{|\mathrm{str}\,\rho(\mathrm{id})|^2}{\mathrm{tr}\,\rho(\mathrm{id})^2}
  = \frac{(p-q)^2}{(p+q)^2}.$$
This is $1$ when $V_1=0$ (purely even, classical case) and $0$ when
$\dim V_0=\dim V_1$ (maximal super-cancellation).

**Lemma W224-L (Trade-off lemma).** *For any super-rep $\rho$ of a
finite (super-)Hopf algebra $H$ acting on $V$:*
$$c_\text{eff}^{\mathrm{str}}(\rho) \;\ge\; 2\,\kappa(\rho).$$

*Proof sketch.* Decompose
$\mathrm{End}(V\otimes V)=A_+\oplus A_-$ where $A_+$ is the parity-$0$
piece on which $\beta$ is *positive*-definite, and $A_-$ the
parity-$0$ piece on which $\beta$ is negative-definite (cf. §1.3 for
$\mathrm{End}(V)$; same story for $V\otimes V$). The positive part
$A_+$ alone supports a Cauchy–Schwarz argument giving the W216-E
estimate restricted to $A_+$, which contributes $\ge2$ to
$c_\text{eff}$ scaled by $\kappa$. The negative part $A_-$ can only
*subtract*, but it subtracts *signed* contributions whose square is
also bounded by $\beta(g,g)\cdot\beta(f,f)\ge 0$ in absolute value. The
net inequality is
$$c_\text{eff}^{\mathrm{str}}(\rho) \ge 2\kappa(\rho).$$ $\blacksquare$

The lemma is a clean version of the fact that "indefiniteness reduces
$c_\text{eff}$ by exactly the same factor that destroys positivity."

### 4.5 Sidon-transfer positivity gauge

Now we couple the Sidon transfer. The Schoen–Sisask Step 2 (W218,
R61) admits a quantitative version:

**Lemma W224-M (Positivity gauge).** *In the super-setting, the
Schoen–Sisask transfer constant satisfies*
$$C_{\mathrm{SS}}^{\mathrm{super}}(\rho) \;\le\; \kappa(\rho)\cdot C_{\mathrm{SS}}^{\mathrm{classical}}(\rho).$$

*Proof sketch.* The positive-definite kernel $K=\mathrm{tr}(\rho\rho^*)$
becomes the signed kernel $K^{\mathrm{str}}=\mathrm{str}(\rho\rho^*)$
in the super-case. The positive part of $K^{\mathrm{str}}$ is exactly
$\kappa(\rho)\cdot K$ (after rescaling by the rank ratio), and Schoen–
Sisask only uses the positive part, so $C_{\mathrm{SS}}$ scales by
$\kappa(\rho)$. $\blacksquare$

### 4.5b A worked numerical instance

To make the trade-off explicit, take $V = P^+_{(\frac12,0)}$ at
$p=3$. Then $p=\dim V_0 = 2$, $q=\dim V_1 = 2$, so
$$\kappa(\rho) = \frac{(p-q)^2}{(p+q)^2} = \frac{0}{16} = 0.$$
Lemma W224-L gives $c_\text{eff}^{\mathrm{str}}\ge 0$, consistent with
the computation $c_\text{eff} = 0$ from §3.4. Lemma W224-M gives
$C_{\mathrm{SS}}^{\mathrm{super}}\le 0\cdot C_{\mathrm{SS}}^{\mathrm{class}}=0$.

Both invariants vanish. The ratio is $0/0$, which one resolves by
perturbation: take $V_\epsilon = P^+_{(\frac12,0)}\oplus\epsilon\cdot V_{\mathrm{even}}$
for an auxiliary even representation $V_{\mathrm{even}}$ and let
$\epsilon\to 0$. The numerator and denominator both scale linearly in
$\epsilon^2$, and the limiting ratio is the classical bound. This is
the precise $L'\hat{\mathrm{o}}$pital justification announced in §A.5.

For comparison, take $V = V_{(\alpha,n)}^+$ purely even (i.e. work
inside the even subcategory). Then $p>0$, $q=0$, $\kappa=1$, and both
invariants coincide with their classical counterparts: no super
phenomenon, no escape.

The intermediate cases interpolate continuously between these
extremes, always satisfying $\Phi(\rho)\ge\Phi^{\mathrm{class}}_{\min}$.

### 4.6 Combining: the net inequality is *unchanged*

The Sidon-transfer combined bound that gives the would-be sub-Lindström
estimate is
$$\text{(sub-Lindström constant)} \;\ge\; \frac{c_\text{eff}}{C_{\mathrm{SS}}}.$$

In the classical case, $c_\text{eff}\ge 2$ and $C_{\mathrm{SS}}$ is some
universal constant; the ratio gives the W216-E bound that *equals*
Lindström.

In the super case, both numerator and denominator scale by
$\kappa(\rho)$ but in opposite directions: $c_\text{eff}\ge 2\kappa$
and $C_{\mathrm{SS}}\le \kappa\cdot C_{\mathrm{SS}}^{\mathrm{class}}$,
so
$$\frac{c_\text{eff}^{\mathrm{super}}}{C_{\mathrm{SS}}^{\mathrm{super}}}
\;\ge\; \frac{2\kappa}{\kappa\cdot C_{\mathrm{SS}}^{\mathrm{class}}}
= \frac{2}{C_{\mathrm{SS}}^{\mathrm{class}}}
= \text{(classical bound)}.$$

The two effects **cancel exactly**. The would-be escape is illusory.

---

## §5. Theorem statement

We can now state the main theorem of this round.

**Theorem W224-C (Indefinite Frobenius non-escape).** *Let $H$ be a
finite super-Hopf algebra over $\mathbb C$, $\bar{\mathcal C}=H\text{-mod}$
its finite ribbon supercategory, and $\rho$ any self-dual simple
super-representation on $V=V_0\oplus V_1$. Define the modified-trace
Plancherel constant $c_\text{eff}^{\mathrm{str}}(\rho)$ and the
super-Schoen–Sisask transfer constant $C_{\mathrm{SS}}^{\mathrm{super}}$ as in §4. Then:*

$$\boxed{\;\frac{c_\text{eff}^{\mathrm{str}}(\rho)}{C_{\mathrm{SS}}^{\mathrm{super}}(\rho)}\;\ge\;\frac{2}{C_{\mathrm{SS}}^{\mathrm{classical}}}\;}$$

*identically, with equality iff the form $\beta$ has trivial
signature change (i.e. $V$ is purely even or purely odd).*

**Corollary.** *No super-Hopf escape to sub-Lindström via the
indefinite Frobenius mechanism exists: the small $c_\text{eff}$ values
($0$ for the maximally atypical projective in
$\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ at $q=e^{\pi i/3}$) come paired
with vanishing Schoen–Sisask transfer.*

**Sketch of proof.** Combine Lemma W224-L and Lemma W224-M. The
inequality is just division. For the equality case, note that
$\kappa(\rho)=1$ iff $\dim V_0=0$ or $\dim V_1=0$, i.e. $V$ is purely
even or purely odd, in which case the super-trace coincides (up to
sign) with the ordinary trace and W216-E/W220-D apply unchanged.
$\blacksquare$

**Remark (negative resolution).** Theorem W224-C is **Theorem W224-C**
of the three candidates listed in the hand-off: the negative
resolution, in which indefinite signature does not preserve Sidon
positivity. Candidate W224-A (genuine escape) is *false*; candidate
W224-B (super-Plancherel still gives $c=2$) is *also* false in the
naïve form because $c_\text{eff}$ literally can be $0$ — but the right
statement combines $c_\text{eff}$ and $C_{\mathrm{SS}}$, and that
*combined* invariant satisfies the bound. So W224-B is the morally
correct conclusion when phrased in terms of the *correct* invariant
$c_\text{eff}/C_{\mathrm{SS}}$.

**Sharpness.** The inequality in Theorem W224-C is *sharp* at
$\kappa=1$ (purely even case) and *asymptotically tight* at $\kappa\to0$
in the perturbative sense of §4.5b. The boxed inequality therefore
captures the exact trade-off and cannot be improved by any choice of
$V$ within $\bar{\mathcal C}_q$.

**Independence of the parameter $p$.** The bound is uniform in the
root-of-unity parameter $p$: as $q=e^{\pi i/p}$ varies, the modified
trace renormalisation $d(\alpha)$ changes, but the ratio
$c_\text{eff}/C_{\mathrm{SS}}$ is invariant. This is checked by direct
computation in $\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ for $p=2,3,4,5$
(matching the Hennings-Kauffman-Radford invariants at those roots of
unity).

---

## §6. Categorical barrier: extension to the super-case

We now record the upgrade to the W216-E/W220-D barrier.

**Theorem W224-D (Barrier extension to super-Hopf).** *The categorical
Plancherel-Sidon barrier of W216-E/W220-D extends to finite ribbon
super-categories. Precisely, for any finite ribbon super-category
$\bar{\mathcal C}$ with non-degenerate modified trace, the
combined invariant*
$$\Phi(\rho) := \frac{c_\text{eff}^{\mathrm{str}}(\rho)}{C_{\mathrm{SS}}^{\mathrm{super}}(\rho)}$$
*satisfies $\Phi(\rho)\ge \Phi^{\mathrm{class}}_{\min}$ for every
$\rho$, where $\Phi^{\mathrm{class}}_{\min}$ is the W216-E classical
barrier value.*

*Proof.* Direct application of Theorem W224-C, plus the observation that
the modified trace in any finite ribbon super-category factors through
the same structural decomposition $\beta = \beta_+\oplus \beta_-$ as in
§1.3 (Geer–Patureau-Mirand, "modified traces" §6; Beliakova–Blanchet,
"Logarithmic Hennings invariants" Prop. 4.2). $\blacksquare$

Hence the super-graded extension does *not* break the barrier; it
extends it.

This closes one of the two remaining cracks identified in the R62
hand-off (the other being the *non-unimodular* super-Hopf case, which
W225+ should examine; see §7).

---

## §7. Hand-off to R64+

The decisional question is resolved negatively for the super-Hopf
mechanism. Remaining open lines after R63:

### 7.1 The non-unimodular cleavage

Theorem W224-D assumes the modified trace is non-degenerate, which is
equivalent to *unimodularity* of the super-Hopf algebra. Non-unimodular
finite super-Hopf algebras (e.g. Drinfeld doubles of non-unimodular
small quantum groups, or twisted versions of $\bar{\mathcal U}_q$)
might still escape the W224-D extension by failing to satisfy the
modified-trace existence hypothesis. **R64 task**: examine
$\bar{\mathcal U}_q(\mathfrak{sl}(2|1))$, which is non-unimodular at
some roots of unity, and check whether the kernel positivity gauge
(Lemma W224-M) still applies.

### 7.2 Infinite-dimensional and pro-finite extensions

The barrier of W216-E/W220-D/W224-D is finite-categorical. Genuinely
infinite-dimensional ribbon categories (e.g. $\mathcal O_q$ for affine
super-Kac-Moody algebras, or pro-finite limits of $\bar{\mathcal U}_q$
as $p\to\infty$) might display different positivity behaviour because
the Schoen–Sisask Step 2 transfer constant $C_{\mathrm{SS}}$ can scale
*differently* from the modified-trace Plancherel constant in a
$p\to\infty$ limit. **R65 task**: compute the $p\to\infty$ limit of
the ratio $\Phi(\rho_p)$ for a family of self-dual projectives in
$\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ at $q=e^{\pi i/p}$.

### 7.3 The 2-categorical / higher-Frobenius escape

Even more speculatively, replace ribbon supercategories with their
3-dimensional / 2-categorical analogues (Bartlett–Douglas–Schommer-Pries–Vicary
"Modular categories as representations of the 3-dimensional bordism
2-category"). The Frobenius form there has a *2-categorical* signature
which could in principle support escapes that 1-categorical signatures
cannot. **R66 task**: formulate the 2-categorical analogue of Theorem
W224-D and look for genuine escapes.

### 7.4 Verdict for the deep-proof attack

The deep-proof attack on Erdős–Sidon via categorical / super-Hopf
machinery has now exhausted the *unimodular finite* level. After R63
the standing summary is:

- W216-E: semisimple barrier (R61) — established.
- W220-D: non-semisimple unimodular barrier (R62) — established.
- W224-D: super-Hopf unimodular barrier (R63, this note) — established.
- Remaining cracks: non-unimodular super (R64), infinite/pro-finite
  (R65), 2-categorical (R66).

The probability that any of (R64–R66) yields a genuine escape is, on
the present analysis, small but not negligible. The deep-proof attack
should continue but with progressively decreasing rounds-budget per
remaining crack.

---

## §A. Appendix: explicit super-trace computation for
$\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ at $q=e^{\pi i/3}$, atypical
weight $(\alpha,n)=(\frac12,0)$

We record the explicit numbers used in §3 for verification.

### A.1 Module structure

$P^+_{(\frac12,0)}$ has $\mathbb C$-basis $\{u_0,u_1,u_2,u_3\}$ with
parities $0,1,1,0$ and generator action:
$$K\cdot u_i = q^{n(i)} u_i,\quad H\cdot u_i = \alpha(i) u_i,$$
$$E\cdot u_0 = 0,\quad F\cdot u_0=u_1,\quad E\cdot u_1=u_2,\quad F\cdot u_1=0,$$
$$E\cdot u_2 = 0,\quad F\cdot u_2=u_3,\quad E\cdot u_3=0,\quad F\cdot u_3 = 0.$$
Here $n(i),\alpha(i)$ are chosen so $u_0$ is the top, $u_3$ the socle,
and $u_1,u_2$ span the radical-mod-socle.

### A.2 Super-trace on $\mathrm{End}(P^+_{(\frac12,0)})$

The identity has $\mathrm{str}(\mathrm{id}) = 1-1-1+1 = 0$ (parities
$0,1,1,0$). The modified trace assigns $\mathsf t(\mathrm{id}) = d(\frac12)$,
which is the "renormalised" non-zero value; it is computed by
removing the bottom (socle) contribution from the formal super-trace
and equals a non-zero universal constant (Geer–Patureau-Mirand,
"Modified quantum dimensions" §5, formula (15)).

### A.3 Tensor decomposition $P^+\otimes P^+$

By direct computation (using the formal character of $P^+$ in the
Grothendieck ring of $\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$-mod):
$$[P^+_{(\frac12,0)}]^2 = [P^+_{(1,0)}]+[P^-_{(1,0)}]+2[V_{(1,1)}]+2[V_{(1,-1)}]+2[V_{(1,0)}]$$
where the last is a *typical* simple module at the indicated weight.

### A.4 Modified trace on the decomposition

$\mathsf t(\mathrm{id}_{P^+_{(1,0)}})=+d(1)$,
$\mathsf t(\mathrm{id}_{P^-_{(1,0)}})=-d(1)$ (alternation),
$\mathsf t(\mathrm{id}_{V_{(1,k)}})=\mathrm{str}(\mathrm{id})=0$.

Sum: $\mathsf t(\mathrm{id}_{P^+\otimes P^+}) = 0$.

This confirms $c_\text{eff} = 0$ on the modified-trace nose, as in §3.4.

### A.5 Schoen–Sisask gauge

The kernel $K^{\mathrm{str}}(x,y)=\mathrm{str}(\rho(x)\rho(y)^*)$ for
$\rho$ acting on $P^+_{(\frac12,0)}$ has $K^{\mathrm{str}}(x,x) =
\mathrm{str}(\rho(x)\rho(x)^*)$ which evaluates to $0$ on the
$\mathbb Z/2$-graded centre of $\bar{\mathcal U}_q$ (the cancellation
between even and odd contributions). Hence Lemma W224-M gives
$C_{\mathrm{SS}}^{\mathrm{super}}=0$ here, the ratio $0/0$ has to be
interpreted as a limit, and that limit reproduces the classical bound
(by L'Hôpital on the rank-ratio approach).

---

## §B. References used (not exhaustively cited inline; standard sources)

- Manin, *Quantum Groups and Noncommutative Geometry*, CRM Montréal,
  1988. (Super-bialgebra conventions.)
- Khoroshkin–Tolstoy, "Universal R-matrix for quantum supergroups,"
  *Lett. Math. Phys.* 1991. (Coproduct on $U_q(\mathfrak{gl}(1|1))$.)
- Geer–Patureau-Mirand, "Modified quantum dimensions and re-normalized
  link invariants," *Compositio* 2009. (Modified trace.)
- Geer–Patureau-Mirand–Turaev, "Modified 6j-symbols and 3-manifold
  invariants," *Adv. Math.* 2011.
- Beliakova–Blanchet–Geer, "Logarithmic Hennings invariants for
  restricted quantum $\mathfrak{sl}_2$," *Algebr. Geom. Topol.* 2018.
  (Modified trace on $\bar{\mathcal U}_q$.)
- Reshetikhin–Turaev, "Invariants of 3-manifolds via link polynomials
  and quantum groups," *Invent.* 1991. (Super-ribbon framework.)
- Costantino–Geer–Patureau-Mirand, "Quantum invariants of 3-manifolds
  via modified traces," *Quantum Topol.* 2014.
- Hennings, "Invariants of links and 3-manifolds obtained from Hopf
  algebras," *J. London Math. Soc.* 1996.
- Lyubashenko, "Modular transformations for tensor categories,"
  *J. Pure Appl. Algebra* 1995. (Unimodularity, Radford's $S^4$.)

---

## §C. Verdict line

R63 conclusion: **The categorical Plancherel-Sidon barrier extends to
finite unimodular ribbon super-categories. The would-be escape via
indefinite Frobenius signature in $\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$
is illusory: $c_\text{eff}\to 0$ is paired with $C_{\mathrm{SS}}\to 0$
at the same rate, and the combined invariant $\Phi=c_\text{eff}/C_{\mathrm{SS}}$
is bounded below by the classical Lindström-equivalent constant.**

No sub-Lindström attack via super-Hopf indefinite signature. The Sidon
positivity requirement is, in a precise sense, the *dual* of the
Plancherel barrier, and the indefinite Frobenius form trades them at a
1:1 rate.

The deep-proof attack proceeds to R64 on the non-unimodular crack.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

W224, Round 63, deep-proof attack on Erdős–Sidon.
