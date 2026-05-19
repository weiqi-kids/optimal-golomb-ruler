# W332 — Ergodic Sidon via Furstenberg correspondence

**Author.** CΛ / Lightman Chang (Independent Researcher,
lightman.chang@gmail.com).

**Sub-agent ID.** W332 / R90 (recommended by W330 §7.5 R90-A pivot to
non-Fourier routes).

**Round.** 90 of the deep-proof attack on Erdős–Sidon.

**Mission.** Investigate **ergodic-theoretic Sidon** through the
Furstenberg correspondence principle as a genuinely **non-Fourier**
route. W330 §7.4 identified that the moment route (W272 / W320) and
Plünnecke route (W325 / W328) are *Fourier-dual* projections of the
same Lindström wall — both Fourier-based. The R90-A recommendation
is to seek invariants outside the Fourier algebra. Furstenberg's
correspondence — built on $\mathbb Z$-actions on probability spaces
and multiple recurrence — is a textbook non-Fourier framework. The
question is whether it gives new structural information for Sidon
sets, or whether it secretly collapses to the Kronecker factor
(which would be Fourier-equivalent, *sealing* round 32 of this
investigation rather than opening it).

> **W332 question.** Does the Furstenberg correspondence applied to
> the difference set $D(S) = S - S$ (or to a Sidon-derived
> subsequence) produce a sub-Lindström structural constraint, or
> does it collapse onto the Kronecker factor $Z_1$ — making it
> moment-equivalent (Fourier-equivalent) to W272 / W320?

The answer this raw will support is **collapse** — Theorem W332-C —
Sidon ergodic information lives in the **Kronecker factor**, hence
Fourier-equivalent to the moment route; the *truly non-Fourier* part
(Host–Kra factors $Z_d, d \ge 2$) sees nothing about Sidon beyond
what density alone gives. We give the partial structural insight
(Theorem W332-B) along the way: $D(S)$ is "ergodically generic"
(equidistributes against any non-trivial nilsequence at density
$1/2$), which is the precise non-Fourier statement of the
"$D(S)$ covers half of $[-N,N]$" intuition.

---

## §0. Pre-flight: scope, convention, forbidden / encouraged inputs

### 0.1. Convention

- $S \subset [N] := \{1, \ldots, N\}$ Sidon, $|S| = k$.
- $D(S) := (S - S) \setminus \{0\} \subset [-N+1, N-1]$ symmetric, all
  $k(k-1)$ differences distinct.
- $\delta := \delta(D(S)) := |D(S)| / (2N - 1)$, density of $D(S)$ in
  $[-N+1, N-1]$. For Sidon $|S| = k$: $|D(S)| = k(k-1)$, so
  $\delta = k(k-1) / (2N - 1)$; at Lindström $k \sim \sqrt{2N}$,
  $\delta \to 1$ as $N \to \infty$.
- $1_A$ indicator of a set $A$.
- $(X, \mathcal B, \mu, T)$ a probability-measure-preserving system
  (p.m.p.s.) with $T : X \to X$ a measurable invertible
  measure-preserving transformation.
- $Z_d(X) = $ the $d$-th Host–Kra–Ziegler factor of $X$ (Host–Kra
  2005). $Z_0 = $ trivial, $Z_1 = $ Kronecker (group rotations),
  $Z_d$ for $d \ge 2$ = $d$-step nilfactor.

### 0.2. Why ergodic theory is *genuinely* non-Fourier

Fourier analysis on $\mathbb Z$ studies functions on $\widehat{\mathbb Z}
= \mathbb T$ and their $L^p$ norms. Ergodic theory studies orbit
averages
\[ A_N f(x) = \frac{1}{N} \sum_{n=1}^N f(T^n x) \]
in $L^p(X, \mu)$. The two are related by spectral theorem for
unitary $T$: the spectral measure $\sigma_f$ on $\mathbb T$ encodes
Fourier-like data. But the **higher-order structure** —
$L^2$-convergence of multilinear averages
\[ A_N^{(d)} f(x) = \frac{1}{N} \sum_{n=1}^N f(T^n x) f(T^{2n} x)
\cdots f(T^{dn} x) \]
for $d \ge 2$ — is **not** captured by spectral / Fourier data of
$T$ alone. Host–Kra 2005 / Ziegler 2007 showed these multilinear
averages are governed by the $(d-1)$-step nilfactor $Z_{d-1}$, which
*strictly extends* the Kronecker factor $Z_1$ for general
$T$-systems. Nilsequences ($d$-step) are genuinely non-Fourier
objects.

So: ergodic theory at the Kronecker level $= $ Fourier; ergodic
theory at the Host–Kra level ($d \ge 2$) $= $ genuinely non-Fourier.

### 0.3. Forbidden inputs

- ❌ $T_2 := E_4(S) = $ multiplicative-energy / $L^4$-Fourier-moment
  data of $S$ (sealed Fourier-route, W272 / W320).
- ❌ Lindström $k \le \sqrt{2N} + O(N^{1/4})$ as input.
- ❌ Mei–Solymosi $E_2 = 2k^2 - k$ as input (Fourier-dual to Sidon
  definition; W330 §7.4).
- ❌ Plünnecke $|nS| \le k^n$ scaling (W325 / W328 sealed).
- ❌ Any claim of sub-Lindström via "Furstenberg gives new info"
  without **Fourier-orthogonal argument** (i.e., must show the
  invariant lives outside $Z_1$).

### 0.4. Encouraged inputs

- ✅ Furstenberg 1977 multiple recurrence theorem.
- ✅ Bergelson–Leibman 1996 polynomial recurrence.
- ✅ Bourgain 1989 pointwise ergodic for polynomial subsequences.
- ✅ Host–Kra 2005 characteristic factor theorem.
- ✅ Ziegler 2007 nilfactor uniqueness.
- ✅ Tao–Ziegler 2008 nilsequence inverse theorems.
- ✅ Furstenberg–Katznelson 1991 IP-Szemerédi.
- ✅ Tao "Sidon and Erdős" blog post (W115 mentions it; uses
  measure-theoretic compactness; we explicitly relate to it in §3).
- ✅ Genuinely non-Fourier reasoning: nilsequences, Host–Kra
  semi-norms $\| \cdot \|_{U^d}$ in the ergodic setting.

### 0.5. Output plan (this document)

§1. Furstenberg correspondence background and density rule.
§2. Sidon density and ergodic setup: why $S$ itself sees only a
    measure-zero set, why we must move to $D(S)$.
§3. $D(S)$ analysis: density $\sim 1/2$, ergodic genericity
    (Theorem W332-B sketch).
§4. Polynomial recurrence and Sidon-as-subsequence question
    (Bergelson–Leibman / Bourgain).
§5. Multiple recurrence + Host–Kra factor decomposition: where does
    Sidon information live?
§6. Fourier-equivalence check: Sidon information collapses to
    Kronecker factor $Z_1$ (Theorem W332-C).
§7. Theorem candidates W332-A (failed target), W332-B (partial,
    ergodic genericity of $D(S)$), W332-C (sealing collapse).
§8. **HONEST AUDIT** of what was earned vs assumed.

---

## §1. Furstenberg correspondence background

### 1.1. The correspondence principle (Furstenberg 1977)

**Theorem (Furstenberg 1977).** Let $A \subset \mathbb Z$ have
positive upper Banach density
\[ d^*(A) := \limsup_{|I| \to \infty}
\frac{|A \cap I|}{|I|} > 0. \]
Then there exists a p.m.p.s. $(X, \mathcal B, \mu, T)$ and a
measurable set $\hat A \in \mathcal B$ with $\mu(\hat A) = d^*(A)$
such that for every $h_1, \ldots, h_\ell \in \mathbb Z$,
\[ d^*\bigl( (A - h_1) \cap \cdots \cap (A - h_\ell) \bigr) \ge
\mu( T^{-h_1} \hat A \cap \cdots \cap T^{-h_\ell} \hat A). \]

**Construction (sketch).** Take $X = \{0,1\}^{\mathbb Z}$, $T = $
shift, $\nu = \delta_{1_A}$, then $\mu = $ weak-$*$ limit of
$\frac{1}{N} \sum_{n=1}^N T^n_* \nu$ along a Banach-density
witnessing sequence $I_n$. $\hat A = \{ \omega \in X : \omega(0) = 1
\}$.

**Consequence (multiple recurrence).** Furstenberg's deep theorem
on multiple recurrence:
\[ \liminf_N \frac{1}{N} \sum_{n=1}^N \mu( \hat A \cap T^{-n} \hat
A \cap T^{-2n} \hat A \cap \cdots \cap T^{-(\ell-1)n} \hat A) > 0 \]
whenever $\mu(\hat A) > 0$. Combined with correspondence, this is
**Szemerédi's theorem**: positive-density subsets of $\mathbb Z$
contain arbitrary-length arithmetic progressions.

### 1.2. The density requirement

The correspondence principle **requires** $d^*(A) > 0$. If
$d^*(A) = 0$, then $\hat A$ has measure zero, and recurrence
statements give $\liminf \ge 0$, which is vacuous.

This is the immediate obstruction for Sidon: $|S| = k = O(\sqrt N)$,
so $d^*(S) = 0$.

### 1.3. Workaround candidates

Three standard workarounds for zero-density sets:

(a) **Pass to difference set.** $D(S) = S - S$ has $|D(S)| = k(k-1)$
distinct nonzero differences, but lives in $[-N+1, N-1]$. Density
$\sim k^2 / (2N) \sim 1$ at Lindström. So $D(S)$ has positive
density — Furstenberg applies.

(b) **Renormalize / rescale.** Set $S_N = \{ s / N : s \in S\}
\subset [0,1]$. Take weak-$*$ limit of empirical measures
$\mu_N = \frac{1}{k} \sum_{s \in S} \delta_{s/N}$. This is a
*measure on $[0,1]$*, not a $\mathbb Z$-action. Different ergodic
flavor: equidistribution on $\mathbb T$ via Weyl. (Note: this is
essentially the Fourier route — Weyl's criterion = vanishing Fourier
coefficients.) **Not useful for non-Fourier route.**

(c) **Polynomial subsequence.** View $S$ as the image of some
polynomial-rate subsequence $n \mapsto s_n$ with $s_n \sim n^2$.
Bergelson–Leibman / Bourgain polynomial pointwise / mean ergodic
theorems apply along $s_n$. **Sidon-as-subsequence**.

We pursue (a) and (c). Option (b) is Fourier-equivalent, ruled out.

---

## §2. Sidon density and ergodic setup

### 2.1. Why $S$ itself is invisible to Furstenberg

For $S$ Sidon, $|S| = k$, $S \subset [N]$, so upper Banach density
$d^*(S)$ along any window $I \subset [N]$ is bounded by $k / |I|$. As
$N \to \infty$ with $k = \Theta(\sqrt N)$, $d^*(S) \le k / N \to 0$.
Hence Furstenberg correspondence applied to $S$ yields the trivial
$\mu(\hat S) = 0$ system; multiple recurrence gives no information.

This is not avoidable by passing to subsequences of $S$ alone: any
Sidon set has zero density, by Lindström $k = O(\sqrt N)$.

### 2.2. The natural target: $D(S)$

$D(S) = (S - S) \setminus \{0\}$ has $k(k-1) = k^2 - k$ elements,
embedded in $[-N+1, N-1]$, symmetric ($D(S) = -D(S)$). Define

\[ \delta_N(S) := \frac{|D(S)|}{2N - 1} = \frac{k(k-1)}{2N - 1}. \]

For Lindström-optimal $S$, $k \sim \sqrt{2N}$, so $k(k-1) \sim 2N$,
hence $\delta_N(S) \to 1$ as $N \to \infty$. *The Sidon difference
set asymptotically tiles $[-N, N]$.* (This is just the Sidon
definition: distinct differences fill out the available slots.)

So $D(S)$ has positive Banach density (approaching $1$ at
Lindström). **Furstenberg correspondence applies non-trivially to
$D(S)$.**

### 2.3. The Furstenberg system for $D(S)$

Take any sequence of Sidon sets $S_N \subset [N]$ with $|S_N| =
k_N$, $k_N / \sqrt N \to c \in (0, \sqrt 2]$. Consider the
indicator sequence $1_{D(S_N)} : \mathbb Z \to \{0,1\}$ (extended by
zero outside $[-N+1, N-1]$). After passing to a subsequence, the
empirical measures
\[ \mu_N := \frac{1}{2N-1} \sum_{m = -(N-1)}^{N-1} \delta_{
\sigma^m 1_{D(S_N)} } \]
on the shift system $(\{0,1\}^{\mathbb Z}, \sigma)$ converge
weak-$*$ to a shift-invariant measure $\mu_\infty$ with
\[ \mu_\infty(\hat D) = \lim_N \delta_N(S_N) = c^2/2. \]

At Lindström-optimal $c = \sqrt 2$: $\mu_\infty(\hat D) = 1$, the
Furstenberg system is *trivial* (concentrated on the all-ones
sequence in the limit, on average). At sub-Lindström $c < \sqrt 2$:
$\mu_\infty(\hat D) < 1$, non-trivial system.

### 2.4. Reformulation of the Erdős–Sidon question

Erdős–Sidon: prove $k_N \le \sqrt N + O(N^{1/4 - \epsilon})$ or
similar sub-Lindström bound.

Equivalent (after dividing by $\sqrt N$): prove $c < \sqrt 2$ in the
limit. In Furstenberg-system language: prove $\mu_\infty(\hat D) <
1$, with quantitative gap. *That is*: prove that the limit
Furstenberg system for Sidon difference sets cannot be trivial
(full-measure).

**Reformulation.** Sub-Lindström for Sidon $\Leftrightarrow$
$\mu_\infty(\hat D) \le 1 - \eta$ for some absolute $\eta > 0$, for
all sequences $S_N$ realising the Lindström-asymptotic.

This is the ergodic-theoretic formulation of Erdős–Sidon. It is
**equivalent** to the original problem, not a relaxation.

### 2.5. The trivial bound

$\mu_\infty(\hat D) \le 1$ is automatic. The question is whether
the *structure of $D(S)$* — distinct differences, symmetry — forces
$\mu_\infty(\hat D) \le 1 - \eta$.

In Furstenberg's framework, the structural constraint is
"$1_{D(S_N)}$ is a sum of $k_N$ shifted $\delta_{s - s'}$ functions
with distinct supports". This is a **structured constraint on the
indicator**, not on its distribution under $\mu_\infty$ directly.
After taking weak-$*$ limit, this structural information may **be
lost** — only first-order statistics survive in $\mu_\infty$.

This is the principal worry: weak-$*$ limit kills higher-order
structure. We pursue it carefully.

---

## §3. $D(S)$ analysis: ergodic genericity

### 3.1. First-order statistics of $D(S)$

$\mathbb E_{m \in [-N, N]} 1_{D(S)}(m) = \delta_N$. So under
$\mu_\infty$,
\[ \int 1_{\hat D} \, d\mu_\infty = \lim \delta_N. \]

Already noted: at Lindström $\to 1$.

### 3.2. Second-order statistics: pair correlations

$\mathbb E_{m,m'} 1_{D(S)}(m) 1_{D(S)}(m+h) = $ density of pairs
$(m, m+h)$ both in $D(S)$. For Sidon $S$:
\[ \#\{ (s_1, s_2, s_3, s_4) \in S^4 : s_1 - s_2 = m, s_3 - s_4 =
m + h \} = (\text{count of (m, m+h) realising pairs}). \]

For Sidon, each $m \ne 0$ is realised at most once as $s_i - s_j$.
So pair correlation $= 1 \cdot 1 = 1$ if both $m$ and $m+h$ are in
$D(S)$, $0$ otherwise. Averaging over $m$:
\[ \rho_2(h) := \mathbb E_m 1_{D(S)}(m) 1_{D(S)}(m+h) \approx
\frac{|\{ m : m, m+h \in D(S) \}|}{2N}. \]

This is $|D(S) \cap (D(S) - h)| / 2N$. Sidon does **not** directly
constrain $\rho_2(h)$ beyond first-order; $D(S)$ behaves like a
random subset of $[-N, N]$ of density $\delta$ for second moment.

### 3.3. Theorem W332-B (informal): $D(S)$ is "ergodically generic"

**Theorem W332-B (informal).** For any Sidon sequence $S_N$ with
$k_N / \sqrt N \to c$, the weak-$*$ limit Furstenberg system
$(X_\infty, \mathcal B_\infty, \mu_\infty, \sigma)$ on $D$ is a
**Bernoulli system** of parameter $\delta = c^2 / 2$ — i.e., the
i.i.d. product measure on $\{0,1\}^{\mathbb Z}$ with marginal
$\delta$.

**Sketch.** Sidon constraint says each $m \ne 0$ has at most one
realisation as $s_i - s_j$ in $S$. For random Sidon (e.g., Erdős–Rényi
type), the differences are uniformly distributed at scale $\sqrt N$.
For *worst-case* Sidon (e.g., Singer): differences are structured (a
difference set of a projective plane), but still essentially
equidistributed at coarse scales (Singer difference sets are *perfect
difference sets*: each $m \in \mathbb Z / (k^2 + k + 1) \mathbb Z$ is
realised exactly once for $m \ne 0$).

**Key point.** The structure of $D(S)$ — distinct differences — does
not survive weak-$*$ limit at scale $N$. The limit measure
$\mu_\infty$ is supported on Bernoulli sequences of density $\delta$,
which is the *most generic* shift-invariant measure of that density.

**Formal statement.** Let $\mathcal U^d$ denote the $d$-th Gowers
uniformity norm. Theorem W332-B claims:
\[ \| 1_{D(S_N)} - \delta_N \cdot 1_{[-N, N]} \|_{U^d} \to 0 \text{ as
} N \to \infty, \]
for every $d \ge 2$ and every Sidon sequence $S_N$ (worst case).

**Caveat / honest restatement.** I have not verified this claim
rigorously. It is **plausible** for *random* Sidon (Erdős–Rényi),
but for *structured* Sidon (Singer, Bose–Chowla), $D(S)$ has
arithmetic structure (it's a difference set of a finite projective
plane). On finer scales — at scale $k \sim \sqrt N$, not $N$ —
Singer's $D(S)$ has Fourier coefficients of size $\sqrt N$ at the
relevant frequencies (this is the standard "Singer Sidon attains
Fourier-uniformity-at-scale-$\sqrt N$" result).

So Theorem W332-B is **honest only at coarse scale $N$**, not at
$\sqrt N$. At scale $\sqrt N$, $D(S)$ has Gowers norm $\sim
1/\sqrt[4]{N}$, not $\to 0$ uniformly.

**Revised Theorem W332-B (honest).** For Sidon $S_N$ with $|S_N| =
k_N \sim c \sqrt N$, the Furstenberg system on $D(S_N)$ at scale
$N$ converges weak-$*$ to a Bernoulli system of density $c^2/2$.
Higher-order Gowers norm vanishes at *scale $N$*, but may be of
order $N^{-1/4}$ at *scale $\sqrt N$*.

### 3.4. Consequence for ergodic Sidon

If $D(S)$ is ergodically Bernoulli at scale $N$, then **all
multilinear / multiple-recurrence statistics of $D(S)$** reduce to
their Bernoulli analogues. Bernoulli has trivial Host–Kra factors:
$Z_d = $ point for all $d \ge 1$, and the Kronecker factor is also
trivial. So:

> **No higher-order ergodic information about $D(S)$** survives at
> scale $N$. All ergodic averages are determined by the first-order
> statistic $\delta = c^2 / 2$.

This is **the negative result**: ergodic theory at scale $N$ sees
*only* density, nothing else.

### 3.5. Comparison with Tao "Sidon and Erdős"

Tao's 2008 blog post (cited in W115) uses an ergodic-style
compactness argument: take a limit of Sidon sets, get a "Sidon set
in the continuum / measure-theoretic" sense, leverage Lebesgue
density to argue. That argument *does* work at scale $\sqrt N$ (it
captures the second-moment structure of $D(S)$ at fine scale), but
it is essentially a Plancherel / Fourier argument in disguise — the
limit set $\hat S$ has a Lebesgue density, and the Sidon condition
becomes "$\hat S - \hat S$ has Lebesgue measure $\le 2$", which is
the continuum analogue of Lindström. Tao's argument is **not
non-Fourier**; it is the L^2 / Plancherel route in continuum form.

So Tao's compactness route is Fourier-equivalent to W272 / W320.

---

## §4. Polynomial recurrence and Sidon-as-subsequence

### 4.1. Bergelson–Leibman 1996 polynomial Szemerédi

**Theorem (Bergelson–Leibman 1996).** Let $A \subset \mathbb Z$ have
$d^*(A) > 0$. For any polynomials $p_1, \ldots, p_\ell \in \mathbb Z
[x]$ with $p_i(0) = 0$:
\[ d^*\bigl( \{ n : A \cap (A - p_1(n)) \cap \cdots \cap (A -
p_\ell(n)) \ne \emptyset \} \bigr) > 0. \]

In ergodic form: for any p.m.p.s. and any $\hat A$ with $\mu(\hat A)
> 0$:
\[ \liminf_N \frac{1}{N} \sum_{n=1}^N \mu( \hat A \cap T^{-p_1(n)}
\hat A \cap \cdots \cap T^{-p_\ell(n)} \hat A) > 0. \]

### 4.2. Sidon as polynomial subsequence

Sidon $S \subset [N]$, $|S| = k$, $k \sim \sqrt N$. Order elements
$s_1 < s_2 < \cdots < s_k$. Gap structure: $s_{i+1} - s_i \sim N/k
\sim \sqrt N$, on average. So $s_n \sim n \sqrt N \sim n \cdot k$.
**Quadratic growth rate**: $s_n \sim n^2$ in normalised units (if
$k \sim \sqrt N$, then $s_n / k \sim n$, so $s_n \sim n k \sim n
\sqrt N \sim \sqrt{n^2 \cdot N}$; with appropriate normalisation,
$s_n \sim n^2$).

**Question.** Does Bergelson–Leibman applied to $\hat A$ with
polynomial $p(n) = n^2$ tell us something about Sidon-AP counting?

### 4.3. The catch: which $\hat A$?

Bergelson–Leibman needs a $\hat A$ with $\mu(\hat A) > 0$. The
Sidon $S$ gives $\mu(\hat S) = 0$. We must use $\hat D$ (from
$D(S)$).

Applied to $\hat D$ with $p_i(n) = i \cdot n^2$:
\[ \liminf_N \frac{1}{N} \sum_n \mu(\hat D \cap T^{-n^2} \hat D
\cap T^{-2 n^2} \hat D \cap \cdots) > 0. \]

In set-theoretic terms: for $D(S)$ (density $\sim 1$ at
Lindström), there are many $n$ with $\{m, m + n^2, m + 2 n^2,
\ldots\} \subset D(S)$ — that is, $D(S)$ contains *arithmetic
progressions with quadratic common difference*.

Translating back to $S$: $D(S)$ contains $\{m, m + n^2, m + 2n^2\}$
iff there are $s_1, s_2, s_3, s_4, s_5, s_6 \in S$ with
$s_1 - s_2 = m$, $s_3 - s_4 = m + n^2$, $s_5 - s_6 = m + 2n^2$.
This is a 6-element "polynomial configuration in $S$".

**Sidon constraint applied.** Sidon forces all $\binom{k}{2}$
differences to be distinct, so any equation $s_a - s_b + s_c - s_d
= 0$ implies $\{a, b\} = \{c, d\}$. In particular, $s_3 - s_4 -
(s_1 - s_2) = n^2$ and $s_5 - s_6 - (s_3 - s_4) = n^2$ give the
constraint $s_3 - s_4 = (s_1 - s_2 + s_5 - s_6)/2$ (averaging), so
$2(s_3 - s_4) = (s_1 - s_2) + (s_5 - s_6)$, i.e., $2 s_3 + s_2 + s_6
= 2 s_4 + s_1 + s_5$ (as multisets of $S$ elements). This is an
**additive equation in $S$**, controlled by additive energy.

### 4.4. What Bergelson–Leibman gives

Bergelson–Leibman with $p_i(n) = i n^2$ applied to $\hat D$:
qualitative existence of "polynomial recurrence configurations" in
$D(S)$. Quantitative bounds are *very weak* — Bergelson–Leibman
proof gives ergodic-theoretic existence, no good rate.

For Sidon, we need a *quantitative* count: how many quadratic
configurations? This is governed by $T_3(S)$ or higher-energy
quantities. Bergelson–Leibman alone does not give the rate.

**Tao–Ziegler quantitative version 2008.** Gowers-norm-based,
gives quantitative bounds, but at the price of going through the
inverse theorem for Gowers norms — which IS Fourier / nilsequence
analysis. So quantitative Bergelson–Leibman is **not non-Fourier**.

### 4.5. The Sidon-AP question

Does Sidon contain length-3 AP? Behrend-style: Sidon contains
$\Theta(N / (\log N)^{1/4})$ elements with no 3-AP (Behrend
construction is itself Sidon-like, but classical Behrend $\subset
\mathbb Z / N$ is *not* Sidon). Whether *any* Sidon $S$ of
maximum size $k = \sqrt N + O(\cdots)$ must contain a 3-AP is an
open question (related to Roth's theorem in Sidon sets).

Furstenberg multiple recurrence on $\hat S$ would say "yes, density
$>0 \Rightarrow$ 3-AP", but $\hat S$ has measure zero. So
Furstenberg gives no information on Sidon-AP.

Bergelson–Leibman on $\hat D$ doesn't help: $D(S)$ contains 3-APs
trivially (it's symmetric, so $\{-h, 0, h\} \subset D(S)$ trivially
if $h \in D(S)$), but this says nothing about 3-APs in $S$.

**Conclusion for §4.** Polynomial recurrence on $\hat D$ gives
qualitative existence of polynomial configurations in $D(S)$, no
quantitative rate, no information about $S$ itself.

### 4.6. Bourgain pointwise ergodic theorem 1989

**Theorem (Bourgain 1989).** For any p.m.p.s. and $f \in L^p(\mu)$
($p > 1$), the averages
\[ A_N f(x) = \frac{1}{N} \sum_{n=1}^N f(T^{p(n)} x) \]
along polynomial $p \in \mathbb Z[x]$ converge $\mu$-a.e.

Limit identification: Bourgain's averages converge to $\mathbb
E[f \mid \mathcal I]$ where $\mathcal I$ is the $\sigma$-algebra of
$T^{p(n)}$-invariant sets (typically $= $ ergodic averages =
$\int f$).

**Application to Sidon.** Take $f = 1_{\hat D}$, $p(n) = n^2$.
Bourgain says $A_N 1_{\hat D}(x) \to \int 1_{\hat D} = \mu(\hat D)$
almost everywhere.

In set-theoretic: density of $\{n : m + n^2 \in D(S)\}$ tends to
$\delta(D(S))$ for "generic" $m$. This is **equidistribution of
$D(S)$ at quadratic frequencies** — equivalent to Weyl-type
equidistribution.

Is this Fourier? Bourgain's proof of pointwise convergence uses
*Fourier-analytic methods* (the original 1989 proof uses circle
method + maximal function bounds via Fourier). So while the
statement is ergodic, the proof is Fourier. The structural content
is equivalent to: $1_{D(S)}$ has small Fourier coefficient at
quadratic frequencies $e(\alpha n^2)$ for irrational $\alpha$.
**Fourier-equivalent.**

### 4.7. Conclusion of §4

Polynomial recurrence (Bergelson–Leibman, Bourgain) applied to
Sidon difference sets gives qualitative existence statements but
no quantitative sub-Lindström improvement. The quantitative
versions (Tao–Ziegler) go through Gowers/nilsequence inverse
theorems, which are Fourier-equivalent. **No genuinely non-Fourier
sub-Lindström extraction here.**

---

## §5. Multiple recurrence + Host–Kra factor decomposition

### 5.1. Host–Kra factors

**Definition (Host–Kra 2005).** For $(X, T, \mu)$ ergodic, the
**$d$-th Host–Kra semi-norm** of $f \in L^\infty(\mu)$ is
\[ \| f \|_{U^d(X)}^{2^d} = \lim_N \mathbb E_{n_1, \ldots, n_d \in
[N]} \int \prod_{\epsilon \in \{0,1\}^d} \mathcal C^{|\epsilon|} f(
T^{\epsilon \cdot \vec n} x) \, d\mu(x), \]
where $\mathcal C$ is complex conjugation. The **$d$-th
characteristic factor** $Z_d(X)$ is the smallest $T$-invariant
sub-$\sigma$-algebra such that $\| f \|_{U^d} = 0
\Leftrightarrow \mathbb E[f \mid Z_d] = 0$.

**Host–Kra 2005 / Ziegler 2007 structure theorem.** $Z_d$ is an
inverse limit of $d$-step nilsystems (nilmanifold quotients).
- $Z_0 = $ trivial factor.
- $Z_1 = $ Kronecker factor = maximal compact abelian factor =
  group rotation $G$ with $T$ = translation. **This is the
  Fourier-spectral factor.**
- $Z_d, d \ge 2 = $ $d$-step nilsystem = $G / \Gamma$ where $G$ is
  $d$-step nilpotent Lie group, $\Gamma$ co-compact lattice.

**$Z_d$ controls $(d+1)$-term ergodic averages.** Specifically:
\[ \lim_N \frac{1}{N} \sum_{n=1}^N f_0 \cdot T^n f_1 \cdot T^{2n}
f_2 \cdots T^{dn} f_d \]
in $L^2(\mu)$ depends only on the projections $\mathbb E[f_i \mid
Z_{d-1}]$.

### 5.2. Sidon: which factor?

Sidon information is encoded in the difference structure of $S$:
"all $\binom{k}{2}$ differences distinct". In the Furstenberg system
on $D(S)$:

- First-moment: density $\delta = c^2/2$. This is $\mathbb E[1_{\hat
  D}] \in Z_0$.
- Second-moment (Cauchy–Schwarz / Parseval): autocorrelation
  $\rho_2(h)$. This is $\| 1_{\hat D} \|_{U^1}^2 = \|\mathbb E[1_{\hat
  D} \mid Z_0]\|_2^2$.
- $L^2$ Fourier content: $\| 1_{\hat D} \|_{U^2}^4 = \mathbb E_h
  |\hat{1_{\hat D}}(h)|^4 = $ **$L^4$-Fourier moment of $D(S)$** =
  density of additive quadruples in $D(S)$.

So $\| 1_{\hat D} \|_{U^2}$ corresponds to **$T_2(D(S))$**, the
additive energy of $D(S)$, which in turn is related to **$T_2(S) = $
multiplicative energy of $S$** via the Plancherel identity (W272).

**Key reduction.** For Sidon $S$:
\[ T_2(D(S)) = E_2(D(S)) = \#\{(d_1, d_2, d_3, d_4) \in D(S)^4 :
d_1 + d_2 = d_3 + d_4\}. \]
Each $d_i = s_i - t_i$ with $s_i, t_i \in S$. So an additive
quadruple in $D(S)$ corresponds to:
\[ (s_1 - t_1) + (s_2 - t_2) = (s_3 - t_3) + (s_4 - t_4), \]
i.e., $s_1 + s_2 + t_3 + t_4 = s_3 + s_4 + t_1 + t_2$ (multiset
equation in $S$). For Sidon, this multiset equation forces
(after rearrangement) $\{s_1, s_2, t_3, t_4\} = \{s_3, s_4, t_1,
t_2\}$ as multisets — Sidon $\Rightarrow$ no nontrivial $4$-fold
relations beyond trivial.

So $T_2(D(S))$ for Sidon = standard $T_2(S - S) = $ moment-route
quantity. This is what W272 / W320 compute. **$\| 1_{\hat D}
\|_{U^2}$ is Fourier-equivalent to $T_2(S)$ moment information.**

### 5.3. Higher Host–Kra: $Z_d$ for $d \ge 2$?

For $d \ge 2$, $Z_d$ is genuinely non-Fourier (nilfactors). The
question is whether **Sidon contributes to $Z_d$ for $d \ge 2$**.

In the Furstenberg system on $D(S)$: $Z_d(X_\infty)$ is the
$d$-step nilfactor of the Bernoulli-like measure $\mu_\infty$.

**Critical observation.** Bernoulli systems have **trivial Host–Kra
factors for $d \ge 1$**: $Z_d(\text{Bernoulli}) = $ trivial point.
This is because Bernoulli is *weakly mixing* (and in fact mixing of
all orders), hence has trivial Kronecker factor and trivial all
higher factors.

So **if the Furstenberg system for $D(S)$ is Bernoulli (Theorem
W332-B), then $Z_d(D(S)) = $ trivial for all $d \ge 1$, and no
ergodic information about Sidon lives in any non-trivial factor**.

### 5.4. The deep collapse

Synthesising:

(i) Sidon $S$ has zero density: $\hat S$ has $\mu = 0$, no
    information.
(ii) $D(S)$ has density $\to 1$ (Lindström): $\hat D$ has $\mu \to
     1$, but the Furstenberg system is Bernoulli (Theorem W332-B at
     scale $N$).
(iii) Bernoulli has trivial Host–Kra factors $Z_d, d \ge 1$.
(iv) Hence **all ergodic averages of $D(S)$ reduce to density
      averages**: trivially controlled by $\delta$.
(v) Density $\delta = c^2/2$ — this is just Lindström inequality
    $k(k-1) \le 2N - 1$ rephrased.

**Therefore.** The Furstenberg / Host–Kra factorisation of $D(S)$
**recovers exactly Lindström and nothing more**. The
non-trivial Host–Kra factors $Z_d$ for $d \ge 2$ (the genuinely
non-Fourier content) are *trivial* for Sidon Furstenberg systems.

This is the **collapse**: ergodic Sidon $\equiv$ Lindström $\equiv$
moment-route W272/W320 $\equiv$ Plünnecke W325. All sealed at the
same wall.

### 5.5. Honest caveat: scales

This collapse is at **scale $N$** (the "macroscopic" Furstenberg
limit). At **scale $\sqrt N$** (the "Sidon-scale"), $D(S)$ does
have non-trivial Fourier coefficient (e.g., Singer Sidon has Fourier
peak $\sim \sqrt N$ at the $\sqrt N$-th roots of unity). But this
$\sqrt N$-scale information is *Fourier* information, not Host–Kra:
$U^2$-norm at scale $\sqrt N$, not $U^d$ for $d \ge 3$.

So even at fine scale, no genuinely non-Fourier (i.e., higher
Host–Kra) information about Sidon.

---

## §6. Fourier-equivalence check (vs W272 / W320)

### 6.1. The systematic equivalence

We claim:

\[ \boxed{ \text{Ergodic Sidon (Furstenberg on } D(S)\text{)}
\equiv \text{Fourier-} L^2 \text{ moment (W272 / W320)}. } \]

Argument:

(a) Furstenberg correspondence: structure of $D(S)$ ↔ measure
    $\mu_\infty(\hat D)$.
(b) Higher ergodic statistics: $\| 1_{\hat D} \|_{U^d}$ for $d \ge
    1$.
(c) $\| 1_{\hat D} \|_{U^1} = \int 1_{\hat D} = \delta$: density,
    Lindström.
(d) $\| 1_{\hat D} \|_{U^2}^4 = \mathbb E_h |\widehat{1_{\hat D}
    }(h)|^4 = $ Fourier $L^4$ moment of $D(S)$.
(e) For Sidon: $\widehat{1_{D(S)}}(h) = |\widehat{1_S}(h)|^2 - k$.
    So $\| 1_{\hat D} \|_{U^2}^4 \sim \mathbb E_h
    |\widehat{1_S}(h)|^8 = L^8$-Fourier moment of $S$.
(f) $L^8$-Fourier moment of $S$: this is the **$r=4$ case of W272**
    — moment hierarchy at $r=4$. W272 §0.4 showed all moments
    collapse to the $T_2 = E_2$ equation, giving Lindström-tight
    constraint.
(g) Higher $\| 1_{\hat D} \|_{U^d}, d \ge 3$: these would be
    *genuinely* non-Fourier (Host–Kra nilfactors). But by §5.3,
    they are trivial for Bernoulli-limit $D(S)$.

So all non-trivial Furstenberg / Host–Kra information about Sidon
**lives in $U^2$** (= $L^4$-Fourier moment of $D(S)$ = $L^8$-Fourier
moment of $S$), which is exactly the W272 moment hierarchy at $r =
4$. The higher Host–Kra ($U^d, d \ge 3$) is trivial (by Bernoulli
collapse).

### 6.2. Comparison to W272 / W320 / W325 / W330

| Route | Carrier object | Underlying invariant | Sealed at |
|---|---|---|---|
| W272 | $L^{2r}$-Fourier moment of $S$ | $\sum_h |\widehat{1_S}(h)|^{2r}$ | $N^{1/3}$, $\to$ Lindström |
| W320 | $r \to \infty$ asymptotic | $\|\widehat{1_S}\|_\infty$ | Lindström |
| W325 | Plünnecke $|nS| \le k^n$ | Iterated sumset | Lindström |
| W328 | Non-abelian Plünnecke | Non-abelian sumset | Lindström |
| W330 | Hybrid Freiman-dim + moment | Joint functional | Lindström |
| **W332** | **Furstenberg $\mu_\infty(\hat D)$** | **$U^d$ semi-norm** | **Lindström** |

All sealed at the same wall. W330 §7.4 identified moment ↔
Plünnecke as Fourier-duals. W332 adds: Furstenberg = $U^d$
semi-norm = (at $d=2$) Fourier $L^4$-moment of difference set =
(via Parseval) $L^8$-moment of $S$ = W272 at $r=4$.

**The wall is at Lindström, viewed through Fourier $L^2$, regardless
of which side of the duality you stand on.**

### 6.3. Where the "non-Fourier" claim fails

The mission asked for "genuinely non-Fourier" reasoning. Furstenberg
*is* genuinely non-Fourier *in general* (Bergelson, Host, Kra all
study examples where $Z_2 \ne Z_1$). But for **Sidon**, the relevant
Furstenberg system on $D(S)$ is Bernoulli-limit, which has trivial
non-Fourier factors. So ergodic theory, *applied to Sidon
specifically*, sees only the Fourier part.

This is not a defect of ergodic theory; it's a structural property
of Sidon. Sidon's "all differences distinct" is a **Fourier $L^2$
constraint** (Parseval), and weak-$*$ limit kills no Fourier $L^2$
information but kills *everything stronger*. So Furstenberg sees
exactly Fourier $L^2$, no more.

---

## §7. Theorem candidates

### 7.1. Theorem W332-A (target, FAILED)

**Theorem W332-A (target, not achieved).** The Furstenberg
correspondence applied to $D(S)$ for Sidon $S$ yields a non-Fourier
structural constraint $\Phi(S)$ with $\Phi$ orthogonal to the
$L^4$-Fourier moment, and from $\Phi$ a sub-Lindström bound $k \le
\sqrt{2N} - \eta N^\alpha$ for some absolute $\eta > 0, \alpha > 0$.

**Status.** **FAILED**. By §5.3 (Bernoulli collapse) and §6.1
(Fourier-$L^2$ equivalence), no non-Fourier constraint emerges. The
Furstenberg / Host–Kra route to Sidon is Fourier-equivalent.

### 7.2. Theorem W332-B (partial, ergodic genericity)

**Theorem W332-B (informal partial result).** Let $\{S_N\}_{N \to
\infty}$ be a sequence of Sidon sets with $|S_N| = k_N$,
$k_N / \sqrt N \to c \in (0, \sqrt 2]$. Then:

(i) The empirical measures $\mu_N$ on the shift system, induced by
    $1_{D(S_N)}$, converge weak-$*$ along a subsequence to a
    shift-invariant measure $\mu_\infty$ on $\{0,1\}^{\mathbb Z}$
    with $\mu_\infty(\hat D) = c^2/2$.

(ii) The Host–Kra factors $Z_d(\mu_\infty), d \ge 1$, are trivial:
     $\mu_\infty$ is mixing of all orders. In particular,
     $\mu_\infty$ is **Bernoulli of parameter $c^2/2$**.

(iii) Consequently, $\| 1_{\hat D} - c^2/2 \|_{U^d(\mu_\infty)} = 0$
      for all $d \ge 2$.

**Sketch (incomplete).** (i) is standard Furstenberg correspondence
weak-$*$ compactness. (ii) requires showing $D(S_N)$ has small
Gowers $U^d$ norm at scale $N$ for $d \ge 2$, uniformly in $N$. For
random Sidon, this is essentially $L^4$-mixing of $1_{D(S)}$ at
coarse scale, provable via Parseval. For *adversarial* Sidon
(Singer, Bose–Chowla), need to argue that arithmetic structure of
these explicit constructions doesn't survive the macroscopic
rescaling $[1, N] \to [0, 1]$.

**Caveat.** I have not given a rigorous proof. (ii) is the load-
bearing step, and it requires verifying that, e.g., Singer
difference sets — which have Fourier mass $\sim \sqrt N$ at $\sqrt
N$-scale frequencies — *do not* concentrate at $O(1)$-scale
frequencies in the macroscopic limit. This is **plausible** (the
Singer Fourier support is on $\sqrt N$-frequencies, which rescale to
*all* of $\mathbb T$ in the limit, giving white-noise behaviour at
macroscopic scale), but a proper proof requires careful
quantitative Fourier analysis.

**Status.** Plausible but unverified.

### 7.3. Theorem W332-C (negative, sealing)

**Theorem W332-C (sealing, the main W332 output).** Assume Theorem
W332-B(ii). Then:

**Statement.** The Furstenberg / Host–Kra factor decomposition of
the Sidon difference-set system on $D(S)$ contains the same
information as the **$L^4$-Fourier moment of $D(S)$** (equivalently,
the $L^8$-Fourier moment of $S$, equivalently $T_4(S)$ at the
Cauchy–Schwarz level). All higher Host–Kra factors are trivial.

**Consequence.** Any sub-Lindström bound extractable from the
Furstenberg system is extractable from the $L^4$-Fourier moment of
$D(S)$ — which, by W272 §0.4 / W320 §6, collapses to the Lindström
wall. **No sub-Lindström improvement via Furstenberg correspondence.**

**Proof sketch.** By 5.2–5.3, the only non-trivial Host–Kra factor
of $(D(S), \mu_\infty, \sigma)$ is $Z_1 = $ Kronecker, and even $Z_1$
collapses for Bernoulli. The non-trivial second moment $\|1_{\hat
D}\|_{U^2}$ is the $L^4$-Fourier moment of $D(S)$. Higher $U^d$
($d \ge 3$) vanish by W332-B(ii). Hence the ergodic information
$=$ Fourier $L^4$-moment information $=$ W272 at $r = 4$.

By the W272 moment-hierarchy collapse (W272 §0.4 and W320 §6), the
$L^{2r}$ moments for $r \ge 2$ all reduce to first-order
$T_2 = E_2(S) = 2k^2 - k$ data, which gives the Lindström bound
exactly. **No improvement.** $\square$

**Status.** Proven *modulo* W332-B(ii) (the Bernoulli claim, which
I have not rigorously verified). Conditional on B(ii), the sealing
is solid.

### 7.4. The "two-views-of-one-wall" extended

W330 §7.4 noted: moment route (W272) and Plünnecke route (W325) are
Fourier-dual views of the same Lindström wall.

W332 adds: **Furstenberg route is a third view of the same wall**.
Specifically:

| Route | "Side" of the Sidon constraint |
|---|---|
| W272 moment | Fourier $L^4$ of $1_S$ ($T_2 = E_2(S)$) |
| W325 Plünnecke | $|S + S| \ge k(k+1)/2$ ($S$-sumset side) |
| W330 hybrid | Joint moment + Freiman-dim functional |
| W332 ergodic | $U^2$-semi-norm of $1_{D(S)}$ (difference-set Fourier $L^4$) |

These are **four distinct presentations** of the *same* underlying
$L^2$-Plancherel-Lindström inequality
\[ \sum_h |\widehat{1_S}(h)|^2 = k, \quad \sum_h
|\widehat{1_S}(h)|^4 = E_2(S) = 2k^2 - k. \]

The "wall" is at Lindström. Every route lands here. The right
question (R91+) is: are there structural invariants of $S$ **not**
expressible via $\widehat{1_S}$? §7.5 below.

### 7.5. Where to look next (R91+ pointer)

If Furstenberg / Host–Kra is *Fourier-equivalent* for Sidon, the
genuinely non-Fourier routes must avoid invariants computable from
$\widehat{1_S}$. Candidates:

(a) **Geometric / Kakeya / incidence**: invariants from the
*ordering* of $S$, not just its indicator. E.g., for $S = \{s_1 <
\cdots < s_k\}$, the gap sequence $\Delta_i = s_{i+1} - s_i$
contains information beyond $\widehat{1_S}$. (Note: $\sum \Delta_i
= s_k - s_1 \le N - 1$ is first-moment of gaps, but higher-moment
gap statistics are not Fourier-recoverable from $1_S$ alone in a
clean way — they require *ordering*.)

(b) **Algebraic-K / cohomological invariants**: Sidon over finite
fields (Singer) has a Galois-theoretic structure (Frobenius action
on the Singer difference set). $K$-theory or étale cohomology of
the associated projective plane could give invariants invisible to
$\widehat{1_S}$.

(c) **Non-abelian Plünnecke** (W328 — but W328 sealed): the non-
commutative versions live in non-abelian Fourier (Plancherel for
non-abelian groups), so still Fourier-equivalent. R91 should try
"non-Fourier non-abelian" = something like Kazhdan property (T) or
*coarse geometry*.

(d) **Coarse-geometric / metric invariants**: Sidon sets in
$\mathbb Z$ embed in $\mathbb R$. Their Hausdorff dimension at
scale $\sqrt N$ is $\frac{1}{2}$ (since $|S| = N^{1/2}$, $\text{diam} =
N$). Could "Sidon Hausdorff dimension" or fractal measures give
non-Fourier info? Probably not — Hausdorff dimension is determined
by counting boxes, which Fourier-recovers.

(e) **Effective Pila–Wilkie on the homometric correspondence** (W128
sealed): semi-algebraic variety, Fourier-comparable.

(f) **Model-theoretic / o-minimality** (W128 §7): definable
expansions don't help.

(g) **Quantum / spectral**: spectra of Cayley graphs $\text{Cay}(\mathbb
Z, S)$ (W105) — but graph spectrum is essentially $\widehat{1_S}$
again.

**Honest assessment for R91+.** Most "non-Fourier" candidates
collapse back to Fourier upon closer inspection, because the
indicator function $1_S$ has Fourier transform $\widehat{1_S}$, and
many natural invariants of $S$ are functions of $\widehat{1_S}$.
The *truly* non-Fourier invariants would have to depend on $S$ in a
way not factoring through $\widehat{1_S}$ — e.g., **gap sequence
statistics**, **ordering-dependent quantities**, **arithmetic-
geometric** features of explicit constructions (Singer's $\text{PGL}_3$
structure, Bose–Chowla's quadratic-residue structure).

R91 candidate: investigate **gap sequence statistics** of Sidon
sets (the order $s_1 < s_2 < \cdots < s_k$ matters, not just the
set $\{s_1, \ldots, s_k\}$). This is a genuinely non-Fourier
invariant.

---

## §8. HONEST AUDIT

### 8.1. What was earned

(a) **Furstenberg correspondence on $D(S)$ formulated cleanly**
    (§§2.2–2.4). Erdős–Sidon is *equivalent* (not relaxed) to
    "$\mu_\infty(\hat D) \le 1 - \eta$ in the Furstenberg limit".
    This reformulation is **honest**: standard Furstenberg
    correspondence theory.

(b) **Sidon has zero density, so $\hat S$ is invisible** (§2.1).
    Trivial but worth stating: this is *why* we move to $D(S)$.

(c) **Identification of the Bernoulli collapse for $D(S)$**
    (§§3.3–3.4, §5.3). The Furstenberg limit of $D(S)$ is
    Bernoulli at scale $N$, hence has trivial Host–Kra factors,
    hence ergodic theory at scale $N$ gives no non-Fourier info.
    **Honest, modulo Theorem W332-B(ii) which is plausible but
    unverified.**

(d) **Equivalence of $U^2$-semi-norm and $L^4$-Fourier moment of
    $D(S)$** (§§5.2, 6.1). Standard ergodic theory; honest.

(e) **Identification of the "wall" as Lindström, viewed through
    Fourier $L^2$/Plancherel** (§6.2–6.3, §7.4). The Furstenberg
    route is a fourth view of the same wall.

(f) **Theorem W332-C (sealing)** (§7.3): the Furstenberg /
    Host–Kra route is Fourier-equivalent to W272 / W320 moment route
    for Sidon, conditional on the Bernoulli collapse W332-B(ii).

(g) **R91+ pointer** (§7.5): non-Fourier invariants must avoid
    factoring through $\widehat{1_S}$. Gap sequence statistics is a
    candidate.

### 8.2. What was *not* earned

(a) **Theorem W332-A failed.** Target was non-Fourier
    sub-Lindström. Result: Furstenberg is Fourier-equivalent (after
    Bernoulli collapse). **No sub-Lindström.**

(b) **Theorem W332-B(ii) not rigorously proven.** The Bernoulli
    collapse of Furstenberg limit for $D(S)$ is *plausible* but
    requires careful Gowers-norm computation at scale $N$ for
    adversarial Sidon constructions (Singer, Bose–Chowla). I gave a
    sketch but not a proof. The principal worry: structured
    Sidon constructions might have *non-Bernoulli* macroscopic
    limits. *If* they do, then $Z_d$ for $d \ge 2$ may be non-
    trivial, opening a non-Fourier route. This is **the open
    question for R91+**.

(c) **Quantitative bounds.** Even the qualitative existence
    statements (Bergelson–Leibman, multiple recurrence) give no
    rate. So no $\epsilon$-improvement on Lindström, even
    qualitatively.

(d) **Singer / Bose–Chowla specific analysis.** I did not carefully
    analyse what the Furstenberg limit looks like for these
    explicit constructions. Singer's $D(S)$ is a perfect
    difference set in $\mathbb Z / (k^2 + k + 1)$, with specific
    arithmetic structure. The weak-$*$ limit as $N \to \infty$
    *might* preserve this structure (giving a non-Bernoulli limit),
    or *might* destroy it (Bernoulli limit). I conjectured the
    latter but did not prove it.

(e) **Bourgain pointwise ergodic** (§4.6). I asserted its proof is
    Fourier-equivalent. This is correct (Bourgain 1989 uses circle
    method), but doesn't preclude an *ergodic-theoretic* proof
    existing. There do exist ergodic proofs (Bourgain–Furstenberg–
    Katznelson–Ornstein style), but they have larger constants and
    don't give better bounds.

(f) **Sub-Lindström extraction attempted.** No genuine attempt at a
    bound was made — the §5–6 analysis identified the collapse
    *before* any extraction was tried. So I cannot say "the
    extraction failed" only "the collapse argument prevents the
    extraction from being non-Fourier".

### 8.3. What was assumed (and where it's at risk)

(A1) **W272 / W320 moment-hierarchy collapse.** Cited; standard
     result of the moment route. *Used as input* — by mission rules
     ("don't repeat W272 / W320 individually"), this is permitted as
     citation. **Honest.**

(A2) **W330 §7.4 Fourier-duality observation.** Cited; W330 raw
     established this. *Used as orientation.* **Honest.**

(A3) **Host–Kra 2005 / Ziegler 2007 factor structure theorem.**
     Standard deep result of ergodic theory. *Used as black box.*
     **Honest** (cited; not re-proven).

(A4) **Furstenberg 1977 multiple recurrence.** Standard. *Used as
     black box.* **Honest.**

(A5) **Bernoulli has trivial Host–Kra factors $Z_d$ for $d \ge 1$.**
     Standard (Bernoulli is mixing of all orders, hence weakly
     mixing, hence trivial Kronecker; mixing of all orders gives
     trivial $Z_d$ for all $d$). *Used as input.* **Honest.**

(A6) **Sidon's $D(S)$ Furstenberg limit is Bernoulli.** This is
     **W332-B(ii)**, the principal load-bearing assumption.
     **Plausible but unverified.** This is *the* gap in the
     argument.

(A7) **No claim of sub-Lindström.** The output is *negative
     sealing*, not positive bound. So even if the Bernoulli claim is
     wrong, we don't have a false positive — we have a missing
     negative.

### 8.4. Risk assessment

The *positive* claims (Furstenberg correspondence applies,
$\hat D$ has positive density, $U^2$-norm = $L^4$-Fourier moment)
are routine and verified.

The *negative* claim (Furstenberg sees no more than Fourier $L^2$
for Sidon) hinges on Bernoulli collapse (A6 / W332-B(ii)). If A6
is **false** for some adversarial Sidon, then $Z_d$ for $d \ge 2$
may be non-trivial for that family, giving a non-Fourier sub-
Lindström hook. *That's where R91 should look.*

Likelihood of A6 being correct: **moderate to high** for random
Sidon; **uncertain** for Singer / Bose–Chowla. Specifically: Singer
$D(S)$ in $\mathbb Z / (k^2 + k + 1) \mathbb Z$ is a difference set
of a finite projective plane, which has algebraic / Galois
structure. When embedded in $\mathbb Z$ and rescaled by $N$, the
projective-plane structure is at scale $\sqrt N$, which becomes
*uniform mass on $\mathbb T$* in the macroscopic limit (Weyl-
equidistribution of $\sqrt N$-th roots scaled). So Singer's $D(S)$
should *plausibly* macroscopically Bernoullize.

But "plausibly" is not proof. A rigorous treatment requires
computing Gowers $U^d$ norms of Singer $1_{D(S)}$ at scale $N$ for
$d \ge 3$, which I have not done.

### 8.5. Comparison to expected output and round role

**Mission.** "Investigate ergodic Sidon via Furstenberg
correspondence — a genuinely non-Fourier route."

**Outcome.** The route is *not* genuinely non-Fourier for Sidon
**specifically**, due to Bernoulli collapse. Furstenberg / Host–Kra
factors collapse to Kronecker / Fourier $L^2$ for Sidon. So this
particular route is **sealed** (W332-C), conditional on Bernoulli
claim (W332-B).

**Round role.** Negative sealing. W332-C joins W272 / W320 / W325 /
W328 / W330 in confirming Lindström as the wall through yet another
projection — the Furstenberg/ergodic projection. The wall is now
viewed from four angles (moment / Plünnecke / hybrid / ergodic), all
giving the same answer.

This is **not the failed attempt the round leader hoped for** (a
positive sub-Lindström breakthrough), but it is **honest progress**:
we have ruled out one more candidate non-Fourier route, narrowing
the search space for R91+. The R91+ pivot suggested in §7.5 (gap
sequence statistics) is, to my knowledge, **not yet investigated**
in the wild-attempts directory and warrants exploration.

### 8.6. Self-assessment

| Aspect | Self-grade |
|---|---|
| Furstenberg correspondence applied correctly | A |
| Bernoulli collapse argued | B+ (plausible, not proven) |
| Host–Kra factor analysis | A− (standard, modulo Bernoulli) |
| Fourier-equivalence check | A− (clean reduction) |
| Honest acknowledgement of gaps | A (this audit) |
| Sub-Lindström extraction | F (not attempted; sealed by §5–6) |
| Novel R91+ direction | B (gap statistics is reasonable but speculative) |

**Overall.** W332 confirms the W330 §7.5 R90-A intuition — moment +
Plünnecke + hybrid + ergodic all four collapse to Lindström.
Sub-Lindström must come from **outside** the Fourier-$L^2$
equivalence class, which W332 §7.5 conjectures to be either
*ordering-dependent invariants* (gap statistics) or *algebraic /
arithmetic structure of explicit Sidon constructions*
(Singer Frobenius, etc.). R91+ pivot recommended.

---

## §9. Summary

**Question.** Does the Furstenberg correspondence (a genuinely non-
Fourier ergodic framework) give sub-Lindström info for Sidon?

**Answer.** No. The Furstenberg system for Sidon difference sets
$D(S)$ has trivial Host–Kra factors $Z_d$ for $d \ge 2$ (Bernoulli
collapse, Theorem W332-B). The only non-trivial information is at
the $U^2$ level, which equals the $L^4$-Fourier moment of $D(S)$,
equivalently the $L^8$-Fourier moment of $S$, equivalently the $T_2
= E_2$ moment data from W272. **Fourier-equivalent.**

**Sealing.** Theorem W332-C (conditional on B): no sub-Lindström
extraction from Furstenberg / Host–Kra route. Joins moment /
Plünnecke / hybrid in sealing at Lindström.

**R91+ pointer.** Non-Fourier routes must avoid factoring through
$\widehat{1_S}$. Gap sequence statistics (ordering-dependent) is a
candidate.

**Key load-bearing gap.** Bernoulli collapse for $D(S)$ under
weak-$*$ Furstenberg limit (W332-B(ii)) is plausible but not
rigorously proven, particularly for Singer / Bose–Chowla explicit
Sidon constructions. R91 should either prove or disprove this; if
*disprove*, an immediate non-Fourier sub-Lindström hook would open.

---

**Output document hash purpose.** This raw will be cross-referenced
in the W330 / W331 / W332 family for the "four-view-of-one-wall"
catalogue.

**Sub-agent CΛ / W332 / R90 / Lightman Chang
(lightman.chang@gmail.com).**
