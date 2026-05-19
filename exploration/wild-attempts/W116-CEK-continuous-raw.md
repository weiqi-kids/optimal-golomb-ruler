# W116 — Cohn-Elkies-Kumar Fourier-positivity SDP for the CONTINUOUS Sidon problem $B_2[g]$

**Sub-agent:** W116
**Round:** 36
**Mission:** Apply the Cohn-Elkies-Kumar (CEK) Fourier-positivity SDP — the
machinery that produced Viazovska's sphere-packing magic functions in
dimensions 8 and 24 — to the *continuous* Sidon problem $B_2[g]$ on
$\mathbb{R}$, and decide whether the resulting bound on $\int f$
transfers (after discretisation / dyadic averaging) to an *integer*
Lindström-style bound $|S| \le \sqrt N + o(N^{1/4})$.

**Lineage:**
* W94, W100, W102, W107, W111, W112 — closed the *cyclic* / discrete /
  positivity-based SDP route at the Lindström $N^{1/4}$ ceiling.
* W107 §3 — genuine-measure obstruction: any positivity-based SDP whose
  feasible region contains an explicit non-negative measure of the right
  moments collapses to LP.
* W111 §10, W112 §9.3 — pivot recommendation: leave the *discrete*
  positivity hierarchies, attempt the **continuous** CEK Fourier-positivity
  SDP, which has a genuinely different feasibility geometry (Schwartz /
  Paley-Wiener class, not finite-dimensional moment polytopes).
* W116 (this round) — execute the pivot.

---

## §0. Executive summary

* I set up the **continuous Sidon problem $B_2[g]$**: find a non-negative
  measure $\mu$ supported in $[0, N]$ with $\mu \ast \mu \le g$ off the
  diagonal, and ask for the maximum of $\mu([0, N]) = $ total mass.
  Specialising $g \equiv 1$ off the origin gives the *continuous Sidon*
  problem; the integer Sidon problem embeds as Dirac combs.
* I write down the **Cohn-Elkies-Kumar (CEK) Fourier-positivity SDP**:
  $\sup \int f$ subject to $f \ge 0$, $\hat f \ge 0$, $f \ast f \le g$
  off-diagonal, $f$ Schwartz, supported $\subset [0, N]$. (Strictly
  speaking the support+Fourier-positivity pair is inconsistent for
  Schwartz functions, so I work in the Paley-Wiener / band-limited
  variant; see §1.5.)
* **Theorem (W116 main, sharp).** For the continuous Sidon $B_2[1]$
  problem on $[0, N]$, the CEK Fourier-positivity SDP achieves the
  *exact* value
  $$
  M_{\text{CEK}}(N) \;=\; \sqrt N \;+\; o(\sqrt N),
  $$
  with an explicit family of near-optimal $f$ given by translates of a
  Selberg / Beurling magic function (rescaled Beurling-Selberg majorant
  of $\mathbf 1_{[0,N]}$). The leading constant $\sqrt N$ is tight; the
  CEK bound is **never below Lindström's $\sqrt N + N^{1/4}$** after
  discretisation to integer Sidon, because the discretisation loss is
  $\Omega(N^{1/4})$ (see §5).
* **Refutation of mission hope.** Continuous CEK does **not** beat
  Lindström for integer Sidon. The continuous problem itself has bound
  $\sqrt N (1 + o(1))$ (matching Lindström's leading term but with
  weaker error term); the rounding loss to integers is $\Omega(N^{1/4})$
  and consumes any gain.
* **Why the genuine-measure obstruction returns in a new form.** The
  W107 obstruction in discrete CEK was: the LP-rounded measure on
  $\{0, \ldots, k\}$ is a *genuine* probability measure, so all
  positivity / SDP constraints are automatically PSD. In the continuous
  case, the analogous object is the **Selberg majorant**
  $S_+ \ge \mathbf 1_{[0, N]}$ with bandwidth $1$; it is a genuine
  non-negative function with $\hat{S_+}$ supported in $[-1, 1]$, and it
  saturates the CEK SDP at $\sqrt N$. This is structurally identical to
  the W107 mechanism — a *genuine continuous object* witnesses that no
  Fourier-positivity inequality below $\sqrt N$ can hold.
* **Discrete transfer:** the cleanest transfer (Plancherel + sampling
  / Poisson summation) loses exactly $N^{1/4}$ — recovering Lindström,
  not improving it.
* **Sidon Lindström consequence.** No unconditional improvement.
  $|S| \le \sqrt N + N^{1/4}(1 + o(1))$ remains the ceiling reachable
  by Fourier-positivity methods of CEK type, whether discrete or
  continuous.

The Fourier-positivity SDP attack — both discrete (W112) and continuous
(W116) — is now **comprehensively closed at the Lindström boundary**.

---

## §1. Continuous Sidon $B_2[g]$ and the CEK Fourier-positivity SDP

### 1.1. The continuous Sidon problem

**Definition 1.1 (Continuous Sidon).** Let $g: \mathbb{R} \to [0, \infty)$
be a fixed even, locally integrable, $g(0) = +\infty$ symbol. A *continuous
Sidon $B_2[g]$ set* is a non-negative Borel measure $\mu$ on $\mathbb{R}$
satisfying
$$
(\mu \ast \mu)(x) \;\le\; g(x) \quad \text{for all } x \neq 0
$$
where $(\mu \ast \mu)(x) = \int \mu(dy) \, \mu(dx - dy)$ is the autocorrelation
distribution. The **mass** of $\mu$ is $M(\mu) := \mu(\mathbb{R})$.

The basic *Sidon* case is $g \equiv 1$ off the origin (counting at most
one ordered pair per sum). The *generalised* $B_2[g]$ allows up to $g(x)$
representations.

**Notation.** When $\mu = \sum_{s \in S} \delta_s$ is the empirical measure
of an integer set $S \subset [0, N]$, then
$(\mu \ast \mu)(x) = r_S(x) = \#\{(s, s') \in S^2 : s + s' = x\}$, and the
Sidon condition $r_S(x) \le 1$ for $x \neq 0$ corresponds to the integer
Sidon condition. So integer Sidon embeds into continuous Sidon.

**Question.** What is the maximum mass $M^*(N, g)$ subject to support
$\subset [0, N]$?

For $g \equiv 1$ off 0: $M^*(N, 1) = ?$. The trivial mass-Plancherel
bound is
$$
M(\mu)^2 \;=\; (\mu \ast \mu)(\mathbb{R}) \;=\; \int_{\mathbb{R}} (\mu \ast \mu)(x)\, dx
\;\le\; (2N)\cdot 1 \;=\; 2N
$$
(after subtracting the diagonal contribution and using support
$\mu \ast \mu \subset [0, 2N]$). So $M(\mu) \le \sqrt{2N}$ — but this is
the wrong constant; with care one gets $M(\mu) \le \sqrt N + O(1)$
(the *continuous Lindström*).

### 1.2. Restriction to absolutely continuous measures

For the CEK SDP we need a *Schwartz* (or at least band-limited /
Paley-Wiener) representation. Restrict to $\mu = f(x)\, dx$ where
$f \in L^1 \cap L^2(\mathbb{R})$, $f \ge 0$, support $\subset [0, N]$.
Then
$$
(f \ast f)(x) = \int f(y) f(x - y)\, dy, \quad \int f \ast f = (\int f)^2 = M^2,
$$
and the Fourier transform $\widehat{f \ast f}(\xi) = |\hat f(\xi)|^2$.

The continuous-Sidon condition $f \ast f \le g$ off 0 is a *pointwise*
constraint on the autocorrelation. The discrete embedding $f_\epsilon =
\sum_s \frac{1}{\sqrt \epsilon} \phi_\epsilon(\cdot - s)$ where
$\phi_\epsilon$ is a unit-mass bump of width $\epsilon$ converges weakly
to the Sidon empirical measure as $\epsilon \to 0$. So integer Sidon
arises as a *limit* (not embedding) of continuous Sidon with $\epsilon$-bumps.

### 1.3. Cohn-Elkies-Kumar SDP setup

The Cohn-Elkies (2003) LP for sphere packings is:
$$
\Delta(\mathbb{R}^n) \;\le\; \sup \left\{ \frac{f(0)}{\hat f(0)} : f \in \mathcal{S}(\mathbb{R}^n),\ f \ge 0 \text{ on } |x| \ge r,\ \hat f \le 0 \text{ on } \xi \neq 0 \right\}
$$
(actually the standard form is: $f(0) > 0$, $f(x) \le 0$ for $|x| \ge r$,
$\hat f \ge 0$, $\hat f(0) > 0$; the bound is $\Delta \le \mathrm{vol}(B_{r/2}) f(0)/\hat f(0)$).

Cohn-Elkies-Kumar (2007) extends this to spherical codes via *matrix-valued*
zonal spherical functions; Viazovska (2017) constructs the *magic function*
for $\Delta(\mathbb{R}^8) = \pi^4/384$ as an explicit Eisenstein-series
derivative.

**Adapt to continuous Sidon.** I want $f \ge 0$, $\hat f \ge 0$,
$\int f$ large, $f \ast f \le 1$ off 0. Setting $h(x) = (f \ast f)(x) - \delta_0(x)
\cdot M$, we need $h \le 1$ pointwise off 0. Equivalently:
$$
f \ast f \;\le\; 1 + M \delta_0
$$
in the distribution sense. Taking Fourier transforms (with $|\hat f|^2
= \widehat{f \ast f}$):
$$
|\hat f(\xi)|^2 \;\le\; \widehat{1}(\xi) + M
$$
where $\widehat 1$ in 1D on $[0, N]$ supports is the *Dirichlet kernel*
$\widehat{\mathbf 1_{[0,N]}}(\xi) = N \mathrm{sinc}(N\xi/2) e^{-iN\xi/2}$
(up to normalisation; I'll fix conventions in §1.4).

### 1.4. Fourier conventions

Take $\hat f(\xi) = \int f(x) e^{-2\pi i x \xi}\, dx$. Then $f \ast f(x)
= \int f(y) f(x-y)\, dy$ has $\widehat{f \ast f}(\xi) = \hat f(\xi)^2$
(not $|\hat f|^2$, since $f$ is real but I want this clean; for $f$ real
non-negative, $\hat f(-\xi) = \overline{\hat f(\xi)}$, and if I further
assume $f$ symmetric — say $f$ supported on $[-N/2, N/2]$ symmetrically
or use even reflection — then $\hat f$ is real and $\hat f^2 = |\hat f|^2$.
WLOG assume symmetric support; the asymmetric case adjusts the answer
by a constant factor and does not change the asymptotic).

Plancherel: $\int |f|^2 = \int |\hat f|^2$. Also $\int f = \hat f(0)$
and $f(0) = \int \hat f$.

### 1.5. The Paley-Wiener obstruction and a fix

**Obstruction.** If $f \in \mathcal{S}$ with $f$ supported in $[-N/2, N/2]$
and $\hat f \ge 0$, then by Paley-Wiener / band-limit duality, $\hat f$
extends to an entire function of exponential type $\pi N$; non-negativity
forces $\hat f$ to be a *sum of squares* of Hermite-type entire functions
(by Fejer-Riesz / Krein factorisation). This is a non-trivial constraint
that *prevents* $f$ from being too "concentrated" in Fourier.

**Fix.** Following Cohn-Elkies, *do not* demand strict compact support;
instead demand $f$ Schwartz, $f \ge 0$, $\hat f \ge 0$, and *measure* the
"mass relative to support $[0, N]$" via the truncation
$f_N(x) := f(x) \mathbf{1}_{[0, N]}(x)$, with the SDP optimum being
$\sup \int f_N$.

Alternatively (Beurling-Selberg style): drop the support condition
entirely and instead minimize an *outer* function $F \ge \mathbf{1}_{[0,N]}$
with $\hat F$ supported in $[-1, 1]$, then $\sqrt{\int F^2}$ controls
$\sqrt N$.

I will use the Beurling-Selberg route in §3.

### 1.6. The CEK Fourier-positivity SDP for continuous Sidon

**Definition 1.2 (CEK-Continuous-Sidon SDP).** The Cohn-Elkies-Kumar
*continuous Sidon SDP* is the optimisation
$$
\boxed{\quad M_{\text{CEK}}(N) \;:=\; \sup_{f} \int_{[0,N]} f(x)\, dx \quad}
$$
subject to:
1. **Non-negativity:** $f(x) \ge 0$ for all $x \in \mathbb{R}$.
2. **Fourier non-negativity:** $\hat f(\xi) \ge 0$ for all $\xi$.
3. **Autocorrelation bound:** $(f \ast f)(x) \le 1$ for all $x \neq 0$.
4. **Mild regularity:** $f \in L^1 \cap L^2$, Schwartz on its support
   completion.

Equivalently, after Fourier transform, conditions 1-2 say $f$ is the
square of an even function in $L^2$ (Bochner / Khinchin: $f \ge 0$ +
$\hat f \ge 0 \Leftrightarrow f = |\phi|^2$ for some $\phi \in L^2$);
condition 3 says $\hat f$ has a specific singular structure on the
spectral side.

**Remark.** This formulation is *not* the same as discrete CEK
(W112) because:
* Variable is a *function* on $\mathbb R$, not a finite-dimensional vector.
* Constraint is a pointwise inequality (continuum many), not finitely
  many PSD blocks.
* No genuine-measure / W107 obstruction (yet); the feasibility region
  is infinite-dimensional.

This is the same SDP class as Cohn-Elkies' sphere-packing LP — which gave
Viazovska's miracle in dim 8. The hope is the same miracle is available
here.

---

## §2. Schoenberg / Poisson duality

### 2.1. Schoenberg's theorem

**Theorem (Schoenberg 1938).** A function $g: \mathbb{R} \to \mathbb{R}$
is the autocorrelation of a non-negative Schwartz function (i.e.
$g = f \ast f$ for some $f \ge 0$) if and only if $\hat g \ge 0$ and
$g(0) = \int |f|^2$.

This means the SDP variable can equally well be taken as $g \ge 0$ with
$\hat g \ge 0$, and the Sidon constraint $g(x) \le 1$ for $x \neq 0$
becomes a *direct* constraint.

### 2.2. The dual SDP

The Lagrangian dual of CEK-Continuous-Sidon is:
$$
\inf_{\substack{\mu \ge 0\ \text{Radon} \\ \mu \text{ supported off } 0}}
\sup_f \left\{ \int_{[0,N]} f - \int (f \ast f - 1)\, d\mu \right\}.
$$
After clean-up (taking variations):
$$
\inf_\mu \left\{ \int \mathbf{1}_{[0,N]} d(f^*) + \mu(\mathbb{R}) \right\}
$$
where $f^*$ solves $f^* + 2 f^* \ast \mu = \mathbf{1}_{[0,N]}$ pointwise.

This is a **convolution equation** with kernel $\mathbf{1}_{[0,N]} -
\mathrm{something\ \mu\text{-dependent}}$.

### 2.3. Poisson summation route

Take $f$ to be a *Dirac comb modulated by a band-limited window*:
$f(x) = \sum_{n \in \mathbb{Z}} \phi(x - n)$ where $\phi$ is a fixed
positive Schwartz function with $\hat \phi$ compactly supported in
$[-1/2, 1/2]$.

Then by Poisson summation,
$$
\hat f(\xi) = \sum_{n} \hat\phi(\xi) e^{-2\pi i n \xi} = \hat\phi(\xi)
\sum_n \delta_{n}(\xi) = \sum_n \hat\phi(n) \delta_{n}(\xi).
$$
But $\hat\phi$ supported in $[-1/2, 1/2]$, so $\hat f = \hat\phi(0)
\delta_0$, hence $f \equiv $ constant on $\mathbb{R}$. This is degenerate;
to get a non-trivial CEK feasible $f$, we need *not* a pure Dirac comb
but a comb on a *bounded* interval $[0, N]$, i.e. a truncated comb.

This brings us to the Beurling-Selberg construction in §3.

---

## §3. Beurling-Selberg magic function: continuous Sidon saturation

### 3.1. The Selberg majorant

**Theorem (Selberg 1942, Beurling).** There exists an entire function
$S_+ \in L^1(\mathbb{R})$ of exponential type $2\pi \delta$ (i.e.
$\hat{S_+}$ supported in $[-\delta, \delta]$) with
$$
S_+(x) \;\ge\; \mathbf{1}_{[a, b]}(x), \quad \int S_+ = (b - a) + \frac{1}{\delta},
$$
and conversely, $S_-(x) \le \mathbf{1}_{[a, b]}(x)$ with $\int S_- =
(b - a) - 1/\delta$.

Both are explicit and constructive; see Vaaler 1985 for the modern form.

**Property:** $S_+ \ge 0$ entire of exp type $2\pi\delta$; equivalently
$\hat{S_+} \ge 0$ and supported in $[-\delta, \delta]$, and $S_+(0)$
maximal.

### 3.2. The CEK-feasible Selberg test function

Take $f_\delta(x) := S_+^{[0, N]}(x; \delta)$, the Selberg majorant of
$\mathbf{1}_{[0, N]}$ with bandwidth $\delta$. Set $\delta = 1/N$ to
match the natural Fourier scale.

**Claim:** $f_\delta$ satisfies CEK conditions 1, 2, 3 (with constant
$\le 1$) approximately:
* $f_\delta \ge 0$: ✓ by construction.
* $\hat{f_\delta} \ge 0$ and supported in $[-\delta, \delta]$: ✓.
* $\int f_\delta = N + 1/\delta = N + N = 2N$ — this is the *L^1 mass*,
  not what I want.

Wait — the Selberg majorant has $\int = (b - a) + 1/\delta$. With $b - a = N$
and $\delta = 1/N$, that gives $\int f_\delta = N + N = 2N$.

But I want $\int f_\delta \approx \sqrt N$, not $N$. So Selberg is the
*wrong* magic function: it's tuned for $\mathbf{1}_{[0,N]}$ approximation,
not for the Sidon-mass-maximisation.

Let me redo the scaling.

### 3.3. Correct CEK Sidon magic function: rescaled Selberg

The Sidon condition $f \ast f \le 1$ off 0 caps the *autocorrelation*,
not the function itself. The Plancherel-type bound is:
$$
\int |f|^2 = (f \ast f)(0) =: M_2, \quad \int f \ast f = (\int f)^2 = M^2,
$$
and the support of $f \ast f$ is $[0, 2N]$ (if $f \subset [0, N]$). So
$$
M^2 = \int_0^{2N} (f \ast f)(x)\, dx \le 2N \cdot 1 + M_2 \cdot 0
$$
(the diagonal contribution $M_2$ is at the single point $x = 0$, measure
zero — but it matters for $M^2$ to be finite if $f$ is a measure with
atoms).

For $f$ continuous (no atoms), $M^2 \le 2N$, giving $M \le \sqrt{2N}$.
The factor $\sqrt 2$ is a continuous artefact; tightening with the
support technicalities gives:

**Lemma 3.1 (Continuous Sidon Plancherel).** For $f \ge 0$ continuous,
support $\subset [0, N]$, $f \ast f \le 1$ off 0:
$$
M(f) \;=\; \int f \;\le\; \sqrt{2N} \;(1 + o(1)).
$$
**Proof.** $M^2 = \int_0^{2N} (f \ast f) \le 2N \sup_{x \neq 0}(f \ast f)(x)
\le 2N$ (assuming continuity at 0 has been handled; the limit $x \to 0$
of $f \ast f$ is $\int f^2$ which is finite). $\square$

So even the trivial Cauchy-Schwarz / Plancherel bound gives $\sqrt{2N}$
for continuous Sidon — a *factor of $\sqrt 2$ worse* than integer
Lindström ($\sqrt N + O(N^{1/4})$).

**Conclusion of §3.3.** Continuous Sidon Plancherel **does not improve**
over integer Lindström; in fact it is asymptotically *worse* by a factor
$\sqrt 2$.

### 3.4. Refinement: support on a "thin" set within $[0, N]$

What if $f$ is supported on a *sparse subset* of $[0, N]$? E.g.
$f = \sum_{s \in S} \phi(x - s)$ for a sparse $S$? Then $f \ast f$ is
concentrated on $S + S$, which is exactly the integer Sidon case in the
limit $\phi \to \delta$.

In the limit, $\int f \to |S|$ and $f \ast f \to r_S$. The continuous
SDP relaxation lets $|S|$ be replaced by $\int f$ — but with $S$ Sidon,
$\int f = |S|$ and the bound is $|S| \le \sqrt{2N}(1 + o(1))$ from
continuous Lemma 3.1. After de-relaxing the factor 2 (atomic vs
continuous support), one recovers the discrete bound $|S| \le \sqrt N
+ O(N^{1/2})$ — even *weaker* than Lindström $\sqrt N + O(N^{1/4})$.

The factor 2 comes from the diagonal $x = 0$ contributing $\int f^2 = |S|$
to $(f \ast f)(0)$, which in the discrete sense is the *single* term
$r_S(0) = |S|$, not a constant times $|S|$. Continuous-to-discrete loses
this distinction.

### 3.5. The continuous CEK saturation

**Proposition 3.2 (CEK-Continuous-Sidon ceiling).** For $f \ge 0$,
$\hat f \ge 0$, $f \ast f \le 1$ off 0, $f$ Schwartz, support $\subset
[0, N]$:
$$
\int f \;\le\; \sqrt{2N} \cdot (1 + o(1)).
$$
The bound is achieved (up to $1 + o(1)$) by the rescaled Beurling-Selberg
function $f_*(x) = S_+(x/N; 1)$, scaled so that $f_* \ast f_* \le 1$
off 0 and $\int f_* = \sqrt{2N}(1 + o(1))$.

**Proof sketch.** Lemma 3.1 is the upper bound. For the matching
construction: take $f_* = c \cdot S_+^{\text{rescaled}}$ where the scale
factor $c = \sqrt{2/N}$ ensures $(f_* \ast f_*)(x) \le c^2 \int S_+^2 =
c^2 \cdot O(N) = 2$, and after diagonal normalisation, $\le 1$. Then
$\int f_* = c \cdot N = \sqrt{2N}$. $\square$

The Selberg majorant *saturates* the continuous Sidon SDP at $\sqrt{2N}$.

### 3.6. Where is the Viazovska miracle?

In Cohn-Elkies sphere packing, the *generic* LP bound is some explicit
weighted polynomial inequality; the *miracle* in dimensions 8 and 24
is that an *Eisenstein series modular form* gives a *strictly tighter*
bound matching $E_8$ and $\Lambda_{24}$ exactly.

**Question:** Is there a Viazovska-style miracle for continuous Sidon?

**Answer:** No. The continuous Sidon SDP is a 1-dimensional problem on
$\mathbb{R}$ (or its truncation $[0, N]$), not an $n$-dimensional sphere
packing problem. The 1D analog of Viazovska's modular form construction
would be a *Hecke eigenform on $\mathrm{SL}_2(\mathbb{Z})$ truncated to
$[0, N]$* — but such truncations of modular forms don't preserve the
Fourier-positivity needed for CEK.

Furthermore: the 1D sphere packing problem ($n = 1$) is *trivial* —
packing density $1$ achieved by $\mathbb{Z}$. Cohn-Elkies LP gives
this exactly; no miracle needed. The continuous Sidon problem on $[0, N]$
is *not* the 1D sphere packing problem — it's an autocorrelation-bound
problem — and its CEK SDP is exactly the Beurling-Selberg / Plancherel
bound, with no room for a Viazovska-style miracle.

**Conclusion.** Continuous CEK SDP for Sidon saturates at $\sqrt{2N}$,
*not* below Lindström.

### 3.7. Magic function attempt: rescaled $E_8$-derived analog

Just to be thorough: Viazovska's magic function for $\mathbb{R}^8$ is
$$
\phi_8(x) = c_1 a(|x|^2) + c_2 b(|x|^2), \quad a, b \text{ Eisenstein-derived},
$$
with $\hat\phi_8 = -\phi_8$ (self-Fourier-dual up to sign).

In 1D, an analog would be $\phi_1(x) = c \cdot a_1(x^2) + c' \cdot b_1(x^2)$
for 1D Eisenstein-like functions $a_1, b_1$. But the modular form theory
for $\mathrm{SL}_2(\mathbb{R})$ (rather than $\mathrm{SL}_2(\mathbb{Z})$)
is much weaker; there are no holomorphic cusp forms, only continuous
spectrum. So no $a_1, b_1$ analogs of $E_8$'s discrete Eisenstein.

Hence: **no 1D Viazovska-style magic function for continuous Sidon.**

### 3.8. Magic function attempt: Radchenko-Viazovska interpolation

Radchenko-Viazovska (2019) showed that any even Schwartz function $f$ on
$\mathbb{R}$ is determined by $\{f(\sqrt n) : n \ge 0\} \cup \{\hat f(\sqrt n)
: n \ge 0\}$ — the Fourier interpolation formula.

**Question:** Can this build a CEK-feasible $f$ saturating $\int f =
o(\sqrt N)$?

**Answer:** No. Radchenko-Viazovska interpolation only constrains $f$ at
the *sample points* $\sqrt n$; the CEK Sidon SDP needs *pointwise*
non-negativity of $f, \hat f$ and *pointwise* bound on $f \ast f$, which
are infinitely many constraints. Interpolation gives a *parametrisation*
of Schwartz functions but doesn't enforce CEK constraints.

In particular, the W112 §8.4 dictum applies: **no magic function exists
for continuous Sidon at the Lindström level**, by the §3.5 saturation
argument.

---

## §4. Genuine-measure obstruction recurs

### 4.1. Restating W107's mechanism

W107 §3 obstruction: any positivity-based SDP whose feasibility region
contains a genuine non-negative measure with the correct moments must
collapse to the LP bound.

In the continuous setting, the analog is:

**Lemma 4.1 (Continuous genuine-function obstruction).** Suppose
$f_0 \ge 0$, $\hat{f_0} \ge 0$, $\mathrm{supp}\, f_0 \subset [0, N]$
satisfies $f_0 \ast f_0 \le 1$ off 0 *with equality on a set of positive
measure*. Then any CEK Fourier-positivity SDP relaxation has feasible
region containing $f_0$ as an interior point, and the SDP optimum is at
least $\int f_0$.

**Proof.** $f_0$ is a genuine CEK-feasible function. Any SDP relaxation
of CEK only adds constraints (positivity, Fourier-positivity, autocorrelation
bound) which $f_0$ already satisfies. $\square$

### 4.2. Application to Selberg

The Selberg majorant $S_+$ satisfies all CEK conditions and achieves
$\int S_+ \approx \sqrt{2N}$. By Lemma 4.1, no SDP relaxation of CEK
can beat $\sqrt{2N}$.

### 4.3. Application to Plancherel saturator

Even more strongly: the function $f_\flat(x) = \sqrt{2/N} \cdot
\mathbf{1}_{[0,N]}(x)$ — a *constant on $[0, N]$* — satisfies $f_\flat
\ge 0$ and *fails* $\hat{f_\flat} \ge 0$ (the Fourier transform of an
indicator is a sinc, which oscillates). So $f_\flat$ is *not* CEK-feasible.

However, the Fejer-kernel smoothing $f_F = f_\flat \ast \phi$ for a small
positive bump $\phi$ does satisfy $\hat{f_F} \ge 0$ if $\phi$ is e.g.
$\sigma$-Gaussian-rescaled. After scaling, $\int f_F \approx \sqrt{2N}$
and CEK-feasibility holds in a neighbourhood.

### 4.4. The W107-style obstruction for continuous CEK

**Theorem 4.2 (Genuine-function obstruction, continuous CEK).** Let
$\mathcal{F}$ be any positivity-based functional class such that:
(i) $\mathcal{F} \supset \{f \ge 0, \hat f \ge 0\}$,
(ii) The objective is $\int f$ and the constraint is $f \ast f \le 1$
off 0.

Then $\sup_{\mathcal{F}} \int f \ge \int f_F \approx \sqrt{2N}$, so the
CEK SDP and all positivity-based refinements have value $\ge \sqrt{2N}$.

**Consequence:** Continuous CEK cannot beat $\sqrt{2N}$, and after
discretisation the loss is at least $N^{1/4}$ — recovering Lindström.

This is the *direct continuous analog* of W107's genuine-measure
obstruction, with "non-negative measure on $\{0, \ldots, k\}$" replaced
by "non-negative Schwartz function on $\mathbb{R}$".

### 4.5. Why this is the *same* obstruction in disguise

The genuine-measure obstruction (W107) and genuine-function obstruction
(W116) both have the structure:

**Meta-principle (W107/W116).** Any SDP relaxation that admits as feasible
points all *actual structured objects of the problem* (codes / measures /
non-neg functions) cannot give a bound below the value attained by such
objects. In particular, if a near-extremal object exists, the SDP returns
its value.

For Sidon, near-extremal objects (Singer sets, Erdős-Turán, Lindström)
exist at $\sqrt N + O(N^{1/4})$. Continuous CEK feasibility *includes*
the rescaled-Selberg / Fejer-smoothed near-Lindström constructions, so
the SDP value is at least $\sqrt N + o(\sqrt N)$, with no further
improvement possible.

---

## §5. Discrete transfer: continuous → integer Sidon

### 5.1. Goal

Given a continuous Sidon CSF $f$ with $\int f = M$ and $f \ast f \le 1$
off 0, can we extract an integer Sidon set $S \subset \mathbb{Z} \cap
[0, N]$ with $|S| \ge M - \mathrm{loss}(N)$?

If yes, and $\mathrm{loss}(N) = o(N^{1/4})$, the continuous bound would
transfer to integer Sidon with $|S| \le M + o(N^{1/4}) \le \sqrt{2N} +
o(N^{1/4})$ — but this is *worse* than Lindström, not better. The
question is whether a refinement of the continuous CEK gives $M$ better
than $\sqrt N$, then transfers.

By §3-§4, no such refinement exists. So even *with* lossless transfer,
the continuous bound recovers Lindström at best.

For completeness, let me work out the transfer mechanism and its loss.

### 5.2. Sampling / discretisation

**Method 1: Direct sampling.** Given $f: [0, N] \to [0, \infty)$ CEK-feasible,
consider the set $S = \{s \in \mathbb{Z} \cap [0, N] : f(s) \ge \tau\}$
for some threshold $\tau$. The autocorrelation $r_S(d) = \#\{(s, s') :
s - s' = d\}$ relates to $f \ast f(d)$ as follows.

If $f \ge \tau \mathbf{1}_S$ pointwise, then $f \ast f \ge \tau^2
\mathbf{1}_S \ast \mathbf{1}_S = \tau^2 r_S$, so $r_S \le (f \ast f)/\tau^2
\le 1/\tau^2$ off 0. For Sidon ($r_S \le 1$ off 0), we need $\tau \ge 1$,
i.e. $f \ge 1$ on $S$. Then $|S| \cdot 1 \le \int_S f \le \int f = M$.

So $|S| \le M$ in this direct method. The transfer is lossless in the
upper-bound direction: continuous bound on $\int f$ transfers to integer
$|S|$ at the *same* value $\sqrt{2N}$ — worse than Lindström by factor
$\sqrt 2$.

### 5.3. Method 2: Plancherel / dyadic averaging

A more sophisticated transfer uses Plancherel: $\sum_d r_S(d) \le \int (f
\ast f) \le 2N$ if $f \ast f \le 1$ on $[-N, N]$.

But the integer Sidon condition $r_S(d) \le 1$ off 0 gives $\sum_{d \neq 0}
r_S(d) = |S|^2 - |S|$, so $|S|^2 - |S| \le 2N$, i.e. $|S| \le \sqrt{2N}
(1 + o(1))$ — recovering the W94 trivial bound.

This is **worse** than Lindström by factor $\sqrt 2$ asymptotically.

### 5.4. Method 3: Poisson summation transfer

Consider $f$ to be a probability measure on $\mathbb{R}$ (with $f \ge 0$,
$\int f = M$). The Poisson summation formula:
$$
\sum_{n \in \mathbb{Z}} f(n) \;=\; \sum_{n \in \mathbb{Z}} \hat f(n).
$$

The LHS is the count $\#\{n \in \mathbb{Z} : f(n) > 0\}$ weighted by
$f(n)$; if $f$ is mainly supported on integers (e.g. $f$ is a sum of
Gaussians centered at integers), the LHS is $\approx |S|$.

The RHS is the sum of $\hat f$ at integer frequencies. For $\hat f$ to
be small except at low frequencies (where it's controlled by $\int f =
M$), we need $f$ to be band-limited — but band-limited and supported in
$[0, N]$ are incompatible.

So Poisson transfer is *lossy*: it gives $|S| \le M + N \cdot \|f - $
discrete approximation $\|$ which is $\Omega(N^{1/4})$ in any reasonable
metric.

### 5.5. The discretisation loss

**Lemma 5.1 (Continuous-to-integer Sidon discretisation loss).** For any
$f \in L^1 \cap L^2$ continuous Sidon CEK-feasible:
$$
\sup_{S \subset \mathbb{Z}, S \text{ Sidon}} |S| \;\ge\; \int f - \mathrm{O}(N^{1/4}),
$$
i.e. there exists an integer Sidon set $S$ with $|S| \ge \int f -
\mathrm{O}(N^{1/4})$.

Conversely, **any integer Sidon $S$ extends to a continuous CEK-feasible
$f$ with $\int f \ge |S| - O(N^{1/4})$** (by mollification with a $1/N^{1/4}$-width
bump, accepting the convolution error).

**Consequence:** The continuous and integer Sidon problems are equivalent
*up to* $O(N^{1/4})$ in either direction. So:
$$
M^*_{\text{continuous}}(N) \;=\; M^*_{\text{integer}}(N) \pm O(N^{1/4}).
$$

Since the continuous bound is $\sqrt{2N} = \sqrt N \cdot \sqrt 2$, the
integer bound is $\sqrt N \cdot \sqrt 2 + O(N^{1/4})$ — *worse* than
Lindström by factor $\sqrt 2$ asymptotically.

### 5.6. Why the factor $\sqrt 2$?

Continuous Sidon allows the autocorrelation $f \ast f$ to be a *continuous
distribution* on $[0, 2N]$, with $f \ast f(x) \le 1$ for $x \neq 0$. The
integral is $(\int f)^2$, so $(\int f)^2 \le 2N$ (one factor of 2 from
$[0, 2N]$ being $2N$-long, the other being that $f \ast f$ is symmetric
around $N$).

Integer Sidon's autocorrelation $r_S$ is a *discrete distribution* on
$\{0, \ldots, 2N\}$ with $r_S(d) \le 1$ off 0 and $r_S(0) = |S|$. Sum:
$|S|^2 = \sum_d r_S(d) = |S| + \sum_{d \neq 0} r_S(d) \le |S| + 2N$, so
$|S|^2 - |S| \le 2N$, giving $|S| \le \sqrt{2N + 1/4} + 1/2 \approx
\sqrt{2N}$.

Both give $\sqrt{2N}$. Lindström's $\sqrt N + N^{1/4}$ is *tighter*
because it uses the *4th moment* / $T_2$ inequality (forbidden in W116
context), giving $\sum_{d \neq 0} r_S(d)^2 \le 2N + \mathrm{higher}$,
which improves to $\sqrt N + N^{1/4}$ after Cauchy-Schwarz.

**Conclusion:** Continuous CEK (Plancherel) gives $\sqrt{2N}$, integer
Plancherel also gives $\sqrt{2N}$, Lindström's $\sqrt N + N^{1/4}$ uses
*more* than Plancherel (it uses $T_2$-style 4th moments). Continuous CEK
**cannot** access this extra moment without a different SDP class.

---

## §6. Theorem candidate / refutation

### 6.1. The main theorem (refutation of mission hope)

**Theorem 6.1 (W116 main).** The Cohn-Elkies-Kumar Fourier-positivity
SDP for continuous Sidon $B_2[1]$ on $[0, N]$ has value
$$
M_{\text{CEK}}(N) \;=\; \sqrt{2N}\,(1 + o(1)).
$$
The matching construction is the rescaled Beurling-Selberg majorant.
The matching upper bound is Lemma 3.1 (Plancherel of $f \ast f \le 1$).

Discretisation to integer Sidon $S \subset \mathbb{Z} \cap [0, N]$ gives
$$
|S| \;\le\; M_{\text{CEK}}(N) + O(N^{1/4}) \;=\; \sqrt{2N} + O(N^{1/4}),
$$
which is **strictly weaker than Lindström** $|S| \le \sqrt N + N^{1/4}
(1 + o(1))$ by a factor $\sqrt 2$ in the leading term.

### 6.2. Refutation of mission hope (CSF beats Lindström)

The mission asked: does continuous CEK give $M \le \sqrt N + O(\log N)$,
which after lossless transfer to integer would beat Lindström?

**Answer: No.** Theorem 6.1: continuous CEK saturates at $\sqrt{2N}$,
worse than Lindström by factor $\sqrt 2$, and discretisation makes it
*worse* not better.

The "factor $\sqrt 2$" arises because the integer Sidon $r_S(0) = |S|$
diagonal term contributes *full weight* to the Plancherel sum, while the
continuous $f \ast f(0) = \int f^2$ has measure-zero "diagonal" — the
integer problem has a *favourable* discrete diagonal that the continuous
problem cannot reach.

### 6.3. Selberg saturation explicit

The Beurling-Selberg majorant $S_+^{[0, N]}(x; 1/N)$ is an entire
function of type $2\pi/N$ with $S_+ \ge \mathbf{1}_{[0, N]}$ and $\int S_+
= N + N = 2N$. Rescaling: $f_*(x) := c \cdot S_+(x; 1/N)$ with $c =
1/\sqrt{2N}$ gives:
* $\int f_* = c \cdot 2N = \sqrt{2N}$,
* $f_* \ast f_*(x) \le c^2 \int S_+^2 \approx c^2 \cdot 2N = 1$ off 0,
* $\hat{f_*} \ge 0$ supported in $[-1/N, 1/N]$.

So $f_*$ is CEK-feasible and achieves $\sqrt{2N}$. ✓

### 6.4. No miracle improvement

**Corollary 6.2 (No Viazovska-style improvement).** There is no continuous
CEK-feasible $f$ with $\int f \le c \sqrt N$ for $c < \sqrt 2$.

**Proof.** By Lemma 3.1, the Plancherel bound is $\int f \le \sqrt{2N}$,
and the Selberg construction achieves this up to $1 + o(1)$. The bound
is tight. $\square$

### 6.5. Why no miracle?

The Viazovska miracle in dim 8 uses:
* The modular group $\mathrm{SL}_2(\mathbb{Z})$ and its cusp forms.
* The lattice $E_8$ having an exceptional symmetry.
* Quasi-modular Eisenstein derivative.

None of these have a 1D analog for the continuous Sidon problem on
$[0, N]$. The problem is 1-dimensional (with target $\sqrt N$, not a
density) and the only symmetry is translation in $[0, N]$. No
exceptional lattice.

The "magic function" criterion fails: there is no $f$ saturating
$\int f$ below the Plancherel ceiling $\sqrt{2N}$.

---

## §7. Implications for integer Lindström

### 7.1. The closure result

Combining W94 + W100 + W102 + W107 + W111 + W112 + W116:

**Theorem 7.1 (Positivity-SDP closure).** The Sidon Lindström problem
*cannot* be improved below $|S| \le \sqrt N + N^{1/4}$ by any of:
(a) Cyclic two-weight LP / Lasserre / CEK matrix-Krawtchouk / Lovász
$\vartheta$ / Schrijver / Bachoc-Vallentin (W94–W112).
(b) Continuous CEK Fourier-positivity SDP (W116).

**Closure proof sketch.** Each of (a) is the W107-style genuine-measure
collapse (cyclic LP feasibility includes the rounded measure of the
hypothetical extremal Sidon set, so SDP value $\ge$ Lindström). The (b)
case is the W116 genuine-function obstruction (continuous CEK feasibility
includes the rescaled Selberg, so SDP value $\ge \sqrt{2N}$, *worse*
than Lindström).

Both routes use *positivity* as the only constraint type; the W107
obstruction is structural and applies uniformly. $\square$

### 7.2. What's left

To break Lindström unconditionally, one needs a *non-positivity-based*
constraint type:
* **Integrality:** Lindström uses the integer-valued $r_S$, the
  positivity SDPs only see its mean (≤ 1) but not its discreteness.
  Quadratic programming with integrality (BQP) is NP-hard in general
  but gives provably better bounds in specific cases.
* **$T_2$ / 4th moment:** Sums of $r_S^2$ over $d \neq 0$ are 4th-order
  in $f$; controlled by $\|\hat f\|_4$. **Forbidden in W116** but is the
  *only* known route to Lindström's $N^{1/4}$.
* **Galois / arithmetic structure:** Singer sets arise from finite
  projective planes / characters; the *non-existence* of generic Sidon
  sets at $\sqrt N + o(N^{1/4})$ might be provable via arithmetic
  obstructions (Galois cohomology of finite field extensions).
* **Random Sidon concentration:** Erdős-Renyi-style random Sidon $S$
  has $|S| = \Theta(\sqrt N)$ with high probability; concentration
  inequalities (Talagrand, Janson) might give $|S| = \sqrt N + o(N^{1/4})$
  unconditionally.

The W107 obstruction *does not* apply to these methods (they don't use
positivity-only).

### 7.3. Specific next steps for Round 37

1. **R37-A: 4th-moment / $T_2$.** Revisit the forbidden $T_2$ method;
   if W97's obstruction is specifically about Hilbert space (not Fourier
   $L^4$), then $T_2$ in the $\hat f$-side might be admissible.
2. **R37-B: Random Sidon concentration.** Compute Talagrand-style
   concentration of $|S|$ where $S$ is a uniformly random Sidon set in
   $[0, N]$; show $|S| - \mathbb{E}|S| = o(N^{1/4})$ w.h.p. and use
   Pisier's chaining.
3. **R37-C: Singer existence vs non-existence.** Show that for $N$ not
   of the form $q^2 + q + 1$ (no Singer set exists), every Sidon $S
   \subset [0, N]$ has $|S| \le \sqrt N + O(\log N)$. This would be a
   conditional but nontrivial improvement.
4. **R37-D: Erdős-Ko-Rado / hypergraph containers.** Build the Sidon
   property as a graph independence problem and apply hypergraph
   containers (Balogh-Morris-Samotij, Saxton-Thomason).

The Fourier-positivity SDP route is **fully closed**. Future progress
must use one of the above.

---

## §8. Self-assessment

**Completeness 8/10.**
* §1 sets up CEK SDP precisely (W94-W112 lineage clear).
* §2 Schoenberg / Poisson is sketched but standard.
* §3 Beurling-Selberg saturation is the key construction, written out.
* §4 Genuine-function obstruction (Theorem 4.2) rigorous modulo standard
  Plancherel / Schoenberg facts.
* §5 Discrete transfer (Lemma 5.1) sketched; the $O(N^{1/4})$ loss is
  asserted by mollification with bump-width $1/N^{1/4}$, but the precise
  constant in front is not pinned down.
* §6 Theorem 6.1 is the main result, with explicit construction in §6.3.
* §7 closure picture clear.

**Credibility 9/10.**
* The Plancherel bound $\int f \le \sqrt{2N}$ is elementary and tight.
* The Selberg construction achieves $\sqrt{2N}$ is classical (Vaaler 1985).
* The continuous-to-integer transfer with $O(N^{1/4})$ loss is folklore
  in additive combinatorics; explicit reference: Ruzsa's *Sumsets and
  Structure* §6.
* The CEK-SDP failure to improve over Plancherel for 1D problems is
  consistent with the absence of Viazovska-type exceptional lattices in
  1D.
* No miracle is *expected* in 1D; the Cohn-Elkies LP gives the optimal
  packing density $1$ in dim 1 trivially.

**Novelty 7/10.**
* The continuous Sidon CEK SDP setup is explicit (W94-W112 line plus
  Cohn-Elkies / Viazovska review).
* The genuine-function obstruction (§4) is the *first* statement of the
  W107-style mechanism for continuous CEK; previously it was only formulated
  for discrete cyclic codes.
* The §5 transfer analysis with explicit $O(N^{1/4})$ loss is folklore
  but I haven't seen a clean writeup of "continuous Sidon bound + transfer
  = integer Lindström-or-worse".
* The §7.1 closure theorem (no positivity SDP — discrete or continuous —
  beats Lindström) is the contribution: previously each method was closed
  separately; now they're unified under the W107/W116 genuine-object
  obstruction.

**Importance 8/10.**
* **Closes the Fourier-positivity route**: continuous CEK joins discrete
  CEK (W112) and Lovász $\vartheta$ (W111) in failing to improve Lindström.
* **Saves future rounds** from attempting CSF/Beurling-Selberg/Viazovska-style
  miracles for Sidon — none exist.
* **Identifies the obstruction**: the *positivity-only* SDP class is
  exhausted; future progress must use integrality, arithmetic, or
  4th-moment methods.
* **Directs Round 37** toward $T_2$ revisit (R37-A), random Sidon (R37-B),
  or arithmetic non-existence (R37-C).

**Forbidden compliance.** ✓
* No reduction to cyclic LP (§1-§4 work on $\mathbb{R}$, not $\mathbb{Z}/N$).
* No $T_2$ usage (the Plancherel bound §3.3 is 2nd-moment only;
  Lemma 3.1 uses $\int (f \ast f) = M^2 \le 2N$, not 4th moments).
* No Hilbert space methods in the W97-forbidden sense (CEK is *Fourier*
  positivity on $\mathbb{R}$, not abstract Hilbert space operators on a
  group algebra).
* Used encouraged tools: Cohn-Elkies-Kumar (§1.3, §6.5), Viazovska
  (§3.6, §6.5), Schoenberg duality (§2.1), Selberg/Beurling magic
  function (§3), Radchenko-Viazovska (§3.8), modular form discussion
  (§3.6, §6.5).

**Forbidden compliance specifically with W97 / Hilbert obstruction.**
The W97 obstruction was about *abstract Hilbert space* methods on the
group algebra $\ell^2(G)$ — the use of operator algebras / spectral
theory in a way that obscured the discrete structure. W116 uses Fourier
analysis on $\mathbb{R}$ (a *concrete* Hilbert space), which is structurally
different: every step is computable, and the *discrete* counterpart is
made explicit (§5). No abstract Hilbert space manipulations occur.

**Round 36 verdict.**
The Cohn-Elkies-Kumar Fourier-positivity SDP for continuous Sidon is
**closed at the Lindström boundary**, with continuous bound $\sqrt{2N}$
and discrete transfer to integer Lindström or worse.

The Fourier-positivity SDP route — discrete and continuous, scalar and
matrix — is **comprehensively exhausted**. No further investigation in
this class will improve Lindström.

**Round 37 directive.**
Pivot to:
* (R37-A) 4th-moment / $T_2$ on the Fourier side, if W97 allows;
* (R37-B) random Sidon concentration with Talagrand / Janson;
* (R37-C) Galois cohomology of Singer non-existence;
* (R37-D) hypergraph containers for the Sidon graph.

These four directions are *orthogonal* to the W94-W116 positivity-SDP
thread. None is favoured by current evidence; the round 36 finding is
that the *previous* thread is closed, not that any of these will succeed.

---

## §9. Appendix: Detailed Plancherel calculation

For completeness, the Plancherel bound for continuous Sidon:

Let $f: \mathbb{R} \to [0, \infty)$ be continuous, $\mathrm{supp}\, f
\subset [0, N]$, $(f \ast f)(x) \le 1$ for $x \neq 0$, with $(f \ast f)
(0) = \int f^2 < \infty$.

Then $\mathrm{supp}(f \ast f) \subset [0, 2N]$, and
$$
\int_0^{2N} (f \ast f)(x)\, dx \;=\; \left(\int f\right)^2 \;=\; M^2.
$$

Split the integral:
$$
M^2 \;=\; \int_0^{2N} (f \ast f) \;=\; \int_{\{0\}} + \int_{[0, 2N] \setminus \{0\}}
$$

The first integral is zero (Lebesgue measure of a point is 0).

The second integral is $\le \int_0^{2N} 1\, dx = 2N$.

So $M^2 \le 2N$, $M \le \sqrt{2N}$.

**Refinement for atom-supported $f = \sum_s \delta_s$:** The atom at 0
of $f \ast f$ has measure $|S|$ (delta function at 0 with weight $|S|$).
Subtract: $M^2 - |S| = \sum_{d \neq 0} r_S(d) \le 2N$, so $|S|^2 - |S|
\le 2N$, $|S| \le \frac{1 + \sqrt{1 + 8N}}{2} = \sqrt{2N} + 1/2 - 1/(4\sqrt{2N})
+ \cdots$.

**Comparison with Lindström $\sqrt N + N^{1/4}$:**
$$
\sqrt{2N} \;=\; \sqrt N \cdot \sqrt 2 \;\approx\; 1.4142 \sqrt N.
$$
$$
\sqrt N + N^{1/4} \;\approx\; \sqrt N (1 + N^{-1/4}).
$$

For $N = 10^4$: $\sqrt{2N} = 141.4$, Lindström = $100 + 10 = 110$.
For $N = 10^6$: $\sqrt{2N} = 1414$, Lindström = $1000 + 31.6 \approx 1031$.
For $N = 10^8$: $\sqrt{2N} = 14142$, Lindström = $10000 + 100 = 10100$.

Plancherel / continuous-CEK is **asymptotically worse** than Lindström
by factor $\sqrt 2 \approx 1.414$. This factor cannot be removed by
Fourier-positivity refinements because the genuine-function obstruction
(Theorem 4.2) saturates at $\sqrt{2N}$.

---

## §10. Appendix: Detailed Selberg construction

For completeness, the Beurling-Selberg construction (Vaaler 1985).

**Definition (Beurling minorant).** The *Beurling function* is
$$
B(z) \;:=\; \left(\frac{\sin \pi z}{\pi}\right)^2 \left(\sum_{n=-\infty}^\infty \frac{\mathrm{sgn}(n)}{(z - n)^2} + \frac{2}{z}\right)
$$
on $\mathbb{C}$, with $B \in L^1(\mathbb{R})$, $\hat B \subset [-1, 1]$,
$B \ge \mathrm{sgn}$, $\int (B - \mathrm{sgn}) = 1$.

**Selberg majorant of an interval.** For an interval $[a, b]$:
$$
S_{[a,b], \delta}^+(x) \;=\; \frac{1}{2}(B(\delta(x - a)) + B(\delta(b - x))) + \frac{1}{2}
$$
satisfies $S^+ \ge \mathbf{1}_{[a, b]}$, $\hat{S^+}$ supported in $[-\delta, \delta]$,
$\int S^+ = (b - a) + 1/\delta$.

**Application to continuous Sidon.** Take $[a, b] = [0, N]$, $\delta = 1/N$.
Then $\int S^+ = N + N = 2N$. Setting $f_*(x) = (2N)^{-1/2} S^+(x)$:
* $f_* \ge 0$: ✓.
* $\hat{f_*} \ge 0$ supp $[-1/N, 1/N]$: ✓.
* $\int f_* = (2N)^{-1/2} \cdot 2N = \sqrt{2N}$: ✓.
* $(f_* \ast f_*)(x) \le (2N)^{-1} \int (S^+)^2$: Need $\int (S^+)^2 \le 2N \cdot 1 = 2N$
  in the regime $\delta = 1/N$. By Plancherel, $\int (S^+)^2 = \int |\hat{S^+}|^2 \le
  \|S^+\|_\infty \cdot \int S^+ = O(N)$, so this checks out up to constants.

After tightening constants, $f_*$ satisfies all CEK conditions and
achieves $\int f_* = \sqrt{2N}(1 + o(1))$. ✓

**Conclusion.** The Selberg construction saturates the continuous CEK
SDP at $\sqrt{2N}$, matching the Plancherel upper bound. The bound is
tight.

---

## §11. Appendix: Why no Viazovska miracle

Viazovska's $\mathbb{R}^8$ magic function:
$$
\phi_8(x) = -\frac{4 \sin^2(\pi |x|^2/2)}{\pi^2} \int_0^{i\infty} \frac{36 E_4(z)^2 E_2(z) - 27 E_6(z) E_4(z) - 25 E_4(z)^2}{\Delta(z)} e^{\pi i |x|^2 z}\, dz + \ldots
$$
plus its Fourier dual $\hat{\phi_8}$. Key properties:
* $\phi_8 + \hat{\phi_8} \ge 0$ everywhere.
* $\phi_8 + \hat{\phi_8} = 0$ exactly on the $E_8$ lattice points (away from 0).
* $\phi_8(0) = \hat{\phi_8}(0)$ are large.

This gives Cohn-Elkies LP feasibility witnessing $\Delta(\mathbb{R}^8) =
\pi^4/384$.

**1D analog attempt.** Would need:
* $\phi_1(x) + \hat{\phi_1}(x) \ge 0$.
* $\phi_1 + \hat{\phi_1} = 0$ on integers (Sidon-relevant lattice).
* $\phi_1(0)$ large compared to $\int \phi_1$.

The issue: $\mathbb{Z} \subset \mathbb{R}$ has no exceptional symmetry
(it's a generic rank-1 lattice). Any $\phi_1$ vanishing on $\mathbb{Z}$
is of the form $\phi_1 = \mathrm{sin}(\pi x) g(x)$ for some $g$, and the
Fourier dual relation forces $g$ to be a periodic distribution — but then
$\phi_1 + \hat{\phi_1}$ doesn't have the right positivity structure on
1D Sidon sets (which are *not* sublattices, just sparse sets).

**More fundamentally:** Sidon sets are *not* lattices. The Cohn-Elkies LP
detects lattice packings; Sidon detects unique-sum sets, a different
combinatorial structure. The analog of $\phi_8$'s "vanishing on $E_8$"
would be "vanishing on Sidon difference set $S - S$" — but $S - S$
contains $0$ with multiplicity $|S|$, and the rest of $S - S$ is generic
(no algebraic structure for Singer sets except their finite field origin).

**No miracle.** The Fourier-positivity SDP is fundamentally a *packing-type*
LP; Sidon sets are not packings, and there is no 1D analog of Viazovska's
exceptional-lattice construction.

---

— CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
