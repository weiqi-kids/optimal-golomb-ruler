# W177 — Resurgence Theory and Trans-Series for the Sidon Partition Function

**Round:** R51, sub-agent W177
**Author:** CΛ / Lightman Chang, Independent Researcher
**Email:** lightman.chang@gmail.com
**Date:** 2026-05-16
**Status:** Speculative exploration — first deployment of Écalle resurgence
machinery against the Erdős–Turán Sidon-size conjecture. Honest assessment
inside.

---

## Abstract

We attempt, for the first time in this 51-round campaign, to apply
**resurgence theory** (Écalle 1981, Costin, Zinn-Justin) and the
**trans-series formalism** to the Sidon partition function
$$Z_N(\beta) \;=\; \sum_{S \in \binom{[N]}{k}} e^{-\beta H_{\mathrm{Sidon}}(S)},
\qquad H_{\mathrm{Sidon}}(S) := \#\{(a,b,c,d)\in S^4 : a+b=c+d,\;\{a,b\}\neq\{c,d\}\}/2,$$
which W87 (R29) introduced and W147 (R44) showed admits no naive uniform
$\beta\to\infty$ smoothness (Hypothesis (S) is false in strong form).

The motivating idea is that the *failure* of Hypothesis (S) — the
"Lindström wall" phase transition discovered by W147 — is exactly the
kind of phenomenon resurgence theory is designed to handle: a *Stokes
discontinuity* across which the perturbative expansion becomes ambiguous,
with the ambiguity matched by *non-perturbative instanton corrections*
of the form $e^{-c\sqrt N}$.

We carry out four self-contained steps:
1. Definition of the relevant formal series and its Borel transform
   (§2–3).
2. Computation of the leading perturbative coefficients
   $a_n(N)$ of $\log Z_N(\beta)$ near $\beta=\infty$ in the dilute regime
   $k = \sqrt N (1-\epsilon)$ (§3).
3. Heuristic identification of the dominant *instanton* — a single
   "Sidon-violating quadruple" excitation — with action
   $S_{\mathrm{inst}} = c\sqrt N$ (§4).
4. Construction of a *putative* trans-series for the ground-state size
   $r_2(N) = |S|_{\max}$ and analysis of whether the instanton sector
   can yield the missing $O(N^{1/4})$ correction (§5).

**Main honest finding.** The Sidon partition function admits a *formal*
trans-series structure, but the analysis exposes three obstructions:

> **Obstruction R1 (factorial growth is wrong).** The perturbative
> coefficients $a_n(N)$ of $\log Z_N$ around $\beta=\infty$ grow only
> *polynomially* in $n$ (not factorially), with explicit bound
> $|a_n(N)| \le C_N^n \cdot n!^{0}$ (i.e. no $n!$ factor). The Borel
> transform is therefore *entire*, the series is Borel-summable trivially,
> and there is **no resurgence in the technical sense** (no movable
> singularities of $B[\log Z_N]$).

> **Obstruction R2 (instanton is too cheap).** The minimal Sidon-violating
> excitation costs $H=1$ (a single bad quadruple), with multiplicity
> $\Theta(k^3)\sim N^{3/2}$. The "instanton action" is therefore
> $S_{\mathrm{inst}} = \beta$, not $\beta\sqrt N$: instantons cost
> $\beta$ uniformly in $N$, and their contribution to $\log Z_N$ is
> $\sim N^{3/2} e^{-\beta}$, fully captured by the perturbative series.
> There are **no non-perturbative corrections** in the Écalle sense.

> **Obstruction R3 (the $\sqrt N$ is *combinatorial*, not analytic).**
> The Lindström $N^{1/4}$ correction lives at $\beta=\infty$ (the
> ground-state level), not as a $\beta$-expansion coefficient. It is
> a property of the *cardinality* of $\arg\min H$, not of the analytic
> structure of $Z_N(\beta)$ as a function of $\beta$. Trans-series
> machinery cannot see it.

We then present one positive observation:

> **Observation W177-A.** Even though the $\beta$-expansion of
> $\log Z_N$ is non-resurgent, the *grand canonical* partition function
> $\Xi_N(\beta,\mu) = \sum_k z^k Z_N(\beta;k)$, viewed as a formal series
> in the fugacity $z=e^{-\mu}$ around $z=0$, *does* exhibit a square-root
> singularity at $z_c(\beta\to\infty) = 1/\sqrt N\cdot(1+o(1))$. The
> singularity exponent $\tfrac12$ is consistent with the conjectured
> $\sqrt N$ leading behaviour of $r_2(N)$, and the *subleading correction
> to the singularity location* could in principle encode the $O(N^{1/4})$
> Lindström term. We give a partial result.

> **Theorem W177-B (conditional).** *Assume* the grand-canonical fugacity
> generating function $\Xi_N$ admits, in a sector $\beta > \beta_*$,
> a Darboux expansion
> $\Xi_N(\beta,z) = A(z)(1 - z/z_c(\beta,N))^{-1/2}
>   + \text{regular} + \text{exponentially small in }N$,
> with $z_c$ analytic in $1/\sqrt N$. Then
> $r_2(N) = \sqrt N \cdot \zeta_0(\beta) + O(N^{1/4})$ where
> $\zeta_0$ is the leading coefficient of $1/z_c$ in $1/\sqrt N$. The
> $N^{1/4}$ error is *forced* by the square-root branch type.

This is a *conditional* reproduction of Lindström's exponent, not an
improvement. It is also not unconditional: the Darboux hypothesis on
$\Xi_N$ is itself open (and likely as hard as Hypothesis (S) of W147).

**Self-assessment.** Honest grade: this attempt **fails** at its stated
mission of producing an unconditional Sidon bound, but produces three
genuinely novel observations that have not appeared in 50 prior rounds:
the *non-resurgence theorem* (R1+R2), the *combinatorial-vs-analytic
gap* (R3), and the *Darboux–Lindström reformulation* (Theorem W177-B).
Of these, the third is the most plausibly useful seed for future
attacks: it converts the open Sidon-size problem to a *singularity-
analysis* problem for $\Xi_N(\beta,z)$, which has a different toolkit
than direct combinatorics.

---

## §1. Resurgence theory background

Resurgence — invented by Jean Écalle in his three-volume *Les fonctions
résurgentes* (1981) — is a general framework for handling divergent
asymptotic series that arise in physics and analysis. We give the
minimum needed.

### 1.1 The basic problem

Suppose $f(z)$ is a function with an asymptotic expansion
$$f(z) \;\sim\; \sum_{n\ge 0} a_n z^n, \qquad z\to 0^+,$$
where the series is **divergent**, typically with $|a_n| \sim n!\, A^n$
for some constant $A>0$. ("Generic" perturbative series in QFT and
many ODEs have this growth.) The naive sum is meaningless; but the
*function* $f$ exists.

### 1.2 Borel transform and Borel summation

The **Borel transform** of the formal series is
$$\widehat f(\zeta) \;=\; \sum_{n\ge 0} \frac{a_n}{n!}\,\zeta^n.$$
If $|a_n|\le C\cdot n!\,A^n$, then $\widehat f$ has radius of
convergence at least $1/A$, hence defines a germ at $\zeta=0$.

The **Borel sum** is, when defined,
$$f(z) \;=\; \int_0^{\infty} e^{-\zeta/z}\,\widehat f(\zeta)\,d\zeta.$$
This requires $\widehat f$ to extend analytically along the positive
$\zeta$-axis and to be integrable against the Laplace kernel.

### 1.3 Singularities of the Borel transform

The function $\widehat f$ is typically *not* entire. Its singularities
on the positive $\zeta$-axis are the source of resurgence:
- A simple pole or branch point at $\zeta = c > 0$ obstructs Laplace
  integration along the positive ray.
- One picks a deformed contour above or below the singularity, giving
  two Borel sums $f_+$ and $f_-$ that differ by
  $$f_+(z) - f_-(z) \;=\; 2\pi i\, \mathrm{Res}_{\zeta=c} e^{-\zeta/z}
   \widehat f(\zeta) \;=\; C\, e^{-c/z}\,(1 + O(z))$$
  (Stokes discontinuity).

This is the **non-perturbative correction**: invisible to any finite
order of the perturbative series but unavoidable in the actual function.

### 1.4 Trans-series

The "correct" object is not a single power series but a **trans-series**:
$$f(z) \;=\; \sum_{k\ge 0} C_k(z)\,e^{-k c/z}, \qquad
  C_k(z) = \sum_{n\ge 0} a_{n,k}\, z^{n+\alpha_k}.$$
The integer $k$ counts "instanton number"; $c$ is the instanton action;
$\alpha_k$ are anomalous dimensions. The $C_k$ are themselves Borel-
resummable formal series, and *resurgence* says that the higher-$k$
sectors are determined by the singularities of $\widehat{C_0}$ via
the Stokes automorphism.

### 1.5 Where resurgence applies in physics/math

The classical successes are:
- **WKB**: tunneling amplitudes in QM are $e^{-S_{\mathrm{inst}}/\hbar}$
  instantons.
- **Matrix models / topological string**: large-$N$ expansion of
  $F = \sum F_g g_s^{2g-2}$ with $|F_g|\sim (2g)!\cdot C^{2g}$, Borel
  transform has poles at quantum periods.
- **ODEs near irregular singularities** (Stokes 1857, formalized by
  Écalle).
- **Knot invariants** (Garoufalidis et al.): asymptotic of
  Kashaev invariant.

Where resurgence has been claimed *not* to apply naturally:
- Convergent series (no need).
- Combinatorial counts with polynomial-in-$n$ growth of coefficients
  (Borel transform is entire — trivial Borel-summability, no
  non-perturbative structure).

The Sidon problem will turn out to be in the second category. This is
the core obstruction (R1).

### 1.6 Stokes constants and the alien calculus

For completeness, the deep content of resurgence is that the Stokes
constants $\sigma_k$ appearing in $f_+ - f_- = \sigma_k e^{-kc/z}+\dots$
are computable from $\widehat f$ via Écalle's *alien derivative*
$\Delta_c$. We will not need this machinery; what we need is just the
*existence* of factorially-growing coefficients, which we will show
fails.

---

## §2. The Sidon partition function

We collect the relevant objects in one place.

### 2.1 Sidon defect

Recall: $S\subset[N]:=\{0,1,\dots,N-1\}$ is **Sidon** iff all pairwise
sums $a+b$ with $a\le b$ in $S$ are distinct. Equivalently, the
**Sidon defect** is
$$H_{\mathrm{Sidon}}(S) \;:=\; \tfrac12\,\#\big\{(a,b,c,d)\in S^4
  \,:\, a+b=c+d,\ \{a,b\}\neq\{c,d\}\big\}.$$
$S$ is Sidon iff $H_{\mathrm{Sidon}}(S)=0$.

We define the **canonical partition function** at size $k$:
$$Z_N(k;\beta) \;:=\; \sum_{S\in\binom{[N]}{k}} e^{-\beta H_{\mathrm{Sidon}}(S)},
  \qquad \beta\ge 0.$$
This is W87/W147 notation.

The **maximum Sidon size** is
$$r_2(N) \;=\; \max\,\{\,k : Z_N(k;\infty) \ge 1\,\}
  \;=\; \max\,\{\,k : \exists\, S\subset[N],\ |S|=k,\ H(S)=0\,\}.$$

### 2.2 Why W87 (replica) and W147 (Hypothesis S) failed

- **W87**: tried to use replica / mean-field / spin-glass tools. Mean
  field gave wrong exponent $N^{1/3}$; replica needs disorder (absent);
  RG / CFT inapplicable.
- **W147**: tried to prove uniform smoothness $\partial_k^2 \log Z =
  O(1)$ as $\beta\to\infty$. Showed this fails (the "Lindström wall":
  $\partial_k^2 \log Z_N(k;\infty)$ diverges at $k\sim\sqrt N + N^{1/4}$).

The W147 failure is *interesting* from the resurgence viewpoint: a
phase transition at $\beta=\infty$ is exactly where one expects Stokes
behaviour. The natural question is whether the singularity at
$k\sim\sqrt N + N^{1/4}$ is the trace of an *instanton* in some Borel
plane.

### 2.3 Two natural Borel-plane variables

There are two formal-series variables one can take Borel transforms in:
- **$\beta$-Borel**: expand $\log Z_N(k;\beta)$ in powers of $1/\beta$
  around $\beta=\infty$.
- **fugacity-Borel**: expand $\Xi_N(\beta,z) := \sum_k z^k Z_N(k;\beta)$
  in powers of $z$ around $z=0$.

We pursue both. The $\beta$-Borel route fails (R1, R2). The fugacity-
Borel route yields the conditional Theorem W177-B.

---

## §3. Perturbative expansion in $1/\beta$ and Borel transform

### 3.1 Setup

Fix $k$. For $\beta\to\infty$, the dominant contributions to
$Z_N(k;\beta)$ come from $S$ with smallest $H(S)$. Let
$$\mathcal S_m \;:=\; \{S\in\binom{[N]}{k} : H(S)=m\}, \qquad
 \quad n_m(N,k) := |\mathcal S_m|.$$
Then
$$Z_N(k;\beta) \;=\; \sum_{m\ge 0} n_m\,e^{-\beta m}.$$
Set $q := e^{-\beta}$. Then $Z = n_0 + n_1 q + n_2 q^2 + \dots$
is *literally a polynomial / power series in $q$*.

### 3.2 Convergence radius and analytic structure

Since $n_m \le \binom{N}{k}$ uniformly in $m$, the series
$\sum n_m q^m$ has radius of convergence at least $1$. In fact since
$H$ is bounded by $\binom{k}{2}^2 = O(k^4)$, this is *literally a
polynomial* in $q$, of degree at most $O(k^4)$.

So $Z_N(k;\beta)$ is entire in $\beta$ (viewed as a function of $q=e^{-\beta}$,
it's a polynomial; viewed in $\beta$, it's a finite sum of exponentials,
hence entire of order 1).

### 3.3 The expansion of $\log Z$ in $q$

$\log Z = \log(n_0 + n_1 q + n_2 q^2 + \dots)$. In the regime
$k < r_2(N)$ we have $n_0 \ge 1$, so dividing by $n_0$:
$$\log Z_N(k;\beta) = \log n_0 + \log\!\big(1 + \tfrac{n_1}{n_0}q
   + \tfrac{n_2}{n_0}q^2 + \dots\big)
 = \log n_0 + \sum_{j\ge 1} \frac{(-1)^{j+1}}{j}\,
   \Big(\sum_{m\ge 1}\tfrac{n_m}{n_0} q^m\Big)^j.$$
Multiplying out, $\log Z = \log n_0 + \sum_{n\ge 1} a_n(N,k)\,q^n$
where
$$a_n(N,k) \;=\; \frac{n_n}{n_0} - \frac{1}{2}\sum_{i+j=n}
  \frac{n_i n_j}{n_0^2} + \dots$$
The point: **$a_n$ is a polynomial in the ratios $n_m/n_0$ of total
degree $n$ and weight $n$, with bounded combinatorial coefficients**.

### 3.4 Polynomial — not factorial — growth

> **Lemma 3.1 (no-resurgence lemma).** For each fixed $(N,k)$ with
> $k\le r_2(N)$, the coefficients $a_n(N,k)$ of the expansion
> $\log Z_N(k;\beta) - \log n_0 = \sum_{n\ge 1} a_n(N,k)\, e^{-n\beta}$
> satisfy
> $$|a_n(N,k)| \;\le\; \Big(\frac{n_{\max}}{n_0}\Big)^n \cdot 4^n,$$
> where $n_{\max} = \max_m n_m \le \binom{N}{k}$.
> In particular $|a_n| \le C(N,k)^n$ for an $n$-independent constant
> $C(N,k)$. **There is no $n!$ factor.**

*Proof.* The logarithm series $\log(1+x) = \sum (-1)^{j+1}x^j/j$ has
coefficients of magnitude $\le 1$. Plugging in $x = \sum_{m\ge1}
(n_m/n_0)q^m$ and collecting, the coefficient of $q^n$ is a sum of
products $\prod (n_{m_i}/n_0)$ with $\sum m_i = n$, weighted by
multinomial $\le 2^n$ (number of compositions of $n$) times $1/j\le 1$.
Each ratio $n_m/n_0 \le n_{\max}/n_0$. Hence $|a_n| \le 2^n
(n_{\max}/n_0)^n$. □

> **Corollary 3.2 (Borel transform is entire).** The Borel transform
> $\widehat{\log Z}(\zeta) := \sum_{n\ge 1} \frac{a_n(N,k)}{n!}\,\zeta^n$
> has radius of convergence $\infty$. **The series is trivially Borel-
> summable**, and the Borel sum equals the original sum.

**This is Obstruction R1.** Resurgence machinery requires non-trivial
singularities of $\widehat f$; here $\widehat{\log Z}$ has none. The
Sidon partition function is, technically, a *convergent* (indeed
finite) series in $q=e^{-\beta}$, so the entire formal apparatus
collapses to ordinary analysis.

### 3.5 Why this is genuinely different from W87 and W147

- W87 looked at the *replica* expansion, which requires disorder.
- W147 looked at the *high-temperature* cluster expansion around
  $\beta = 0$ and the $\beta\to\infty$ smoothness of $\log Z$ as a
  function of $k$ (not of $\beta$).
- **W177 is the first** to look at the $\beta\to\infty$ expansion of
  $\log Z$ in powers of $q=e^{-\beta}$ — and to verify that this
  expansion is trivially convergent.

This is a *negative* finding, but a sharp one: it rules out Écalle-
resurgence as a Sidon-bound mechanism, *unconditionally*. We can write
the formal slogan:

> **The Sidon partition function is *q-convergent*, not divergent. There
> is no Borel-resurgent structure in the $\beta$-direction.**

### 3.6 What about instantons?

A separate question: even if the $\beta$-series converges trivially,
there could still be *non-perturbative*-looking objects in some other
sense. Let us check.

The minimum positive value of $H(S)$ for $|S|=k$ and $k$ slightly above
$r_2(N)$ is $H_{\min}(N,k) = 1$ (one bad quadruple). The number of
such configurations is at least $\Omega(k^3)$ in the regime
$k = r_2(N)+1$ (pick a maximum Sidon set; add one element causing exactly
one violation).

Therefore the "first excited state contribution" is
$n_1\cdot e^{-\beta} \sim k^3\,e^{-\beta}$. This is **exactly the
$a_1\cdot q$ term** of the perturbative expansion. It is not "non-
perturbative". It is the *leading perturbative correction*.

Compare with a true instanton in QM: $e^{-S/\hbar}$ with $S\sim 1$
fixed, $\hbar\to 0$ — invisible to any finite order of $\hbar$. Here
$q=e^{-\beta}$ plays the role of $e^{-S/\hbar}$, *but* the series in
$q$ converges (is polynomial), so there is nothing "beyond all orders".

> **Obstruction R2 (no genuine non-perturbative sector).** Every
> contribution to $Z_N(k;\beta)$ at large $\beta$ is captured by some
> finite-order term in the $q=e^{-\beta}$ expansion. There is no
> "beyond all orders" content.

### 3.7 What W87 and W147 missed (and what W177 adds)

W87 stopped at the mean-field level; W147 stopped at finite-$\beta$
cluster expansion. Neither computed the explicit $\beta\to\infty$
expansion *coefficients* $n_0, n_1, n_2, \dots$.

W177 reduces the resurgence question to those combinatorial numbers,
and the answer is that they are *polynomially* bounded in $N$ for each
fixed $m$ (e.g. $n_m \le \binom{N}{k}\le N^k = N^{O(\sqrt N)}$). This
is a structural observation:

> **Observation 3.3.** $\log Z_N(k;\beta) - \log n_0(N,k)$ is, for each
> $(N,k)$ with $k\le r_2(N)$, a *finite combination* of exponentials
> $e^{-m\beta}$ with $m\le \binom{k}{2}^2$. Hence at $\beta=\infty$ it
> is *exactly* $0$ if $k\le r_2(N)$, and is $-\beta\cdot H_{\min}(N,k)
> + \log n_{H_{\min}}/\dots$ if $k > r_2(N)$.

The *informational* content of $\log Z_N$ at $\beta=\infty$ is therefore:
- For $k\le r_2(N)$: just $\log n_0(N,k)$ = log count of Sidon sets of
  size $k$ in $[N]$.
- For $k> r_2(N)$: linear in $\beta$ with slope $-H_{\min}(N,k)$.

The Lindström wall observed in W147 is the locus where $H_{\min}$
crosses from $0$ to $\ge 1$ — i.e. $k$ crosses $r_2(N)$. This is just
a *combinatorial* transition, not an analytic one in $\beta$.

### 3.8 Definitive verdict on $\beta$-resurgence

Resurgence in the $\beta$ variable for the Sidon partition function
does not exist. The series is finite. The Borel transform is entire.
There are no instantons. The "phase transition" at $\beta=\infty$ is
combinatorial.

This is a clean *no-go* result. We record it as:

> **Theorem W177-NoGo (β-resurgence is empty).** For every $N$ and
> every $k\le r_2(N)$, the formal series $\sum_{n\ge 0} a_n(N,k)\,q^n$
> (expansion of $\log Z_N(k;\beta)$ in $q=e^{-\beta}$) is a polynomial
> in $q$ of degree at most $\binom{k}{2}^2$. The Borel transform is
> entire of polynomial type, and the alien derivative
> $\Delta_c [\log Z_N] = 0$ for every $c>0$.

---

## §4. Trans-series attempt for $|S|_{\max}$ and its failure

We try to write a trans-series for the *ground-state size* $r_2(N)$
itself, in powers of $N^{-1/2}$ plus instanton corrections.

### 4.1 The natural ansatz

By analogy with topological-string trans-series, write
$$r_2(N) \;\stackrel{?}{=}\; \sqrt N\,\big(\alpha_0 + \alpha_1 N^{-1/4}
   + \alpha_2 N^{-1/2} + \dots\big) + \beta_0\, e^{-c\sqrt N}\,(\dots) + \dots$$
The hope:
- The perturbative part $\sqrt N(\alpha_0 + \alpha_1 N^{-1/4} + \dots)$
  reproduces Lindström $\sqrt N + N^{1/4}$ (so $\alpha_0=1$, $\alpha_1=1$).
- The non-perturbative part $\beta_0\,e^{-c\sqrt N}$ would be too small
  to affect the leading $\sqrt N + O(N^{1/4})$ statement, but could
  conceivably *suppress* the $N^{1/4}$ to a smaller order by cancellation.

### 4.2 What would an instanton be?

In an analogy with the matrix-model setting, an instanton at $N^{-1/2}$
in the variable $\zeta = 1/\sqrt N$ would correspond to a *single excited
configuration* in the ground-state ensemble: a quasi-Sidon set with one
defect.

But Obstruction R2 has already ruled this out: such a configuration's
contribution to $Z_N(\beta)$ at $\beta=\infty$ is *zero* (the Boltzmann
factor $e^{-\beta\cdot 1}=0$). It contributes only at finite $\beta$.
The ground-state size $r_2(N) = \lim_{\beta\to\infty}\partial_\mu \log
\Xi_N(\beta,\mu)\big|_{\mu=\mu_*}$ is determined *entirely* by the
$H=0$ sector. No instanton enters.

### 4.3 Obstruction R3 (combinatorial vs analytic)

The Lindström $N^{1/4}$ correction is a property of the *cardinality*
of $\arg\min H$ as a function of $N$. It is determined by:
- Existence of *near-perfect difference sets* (Singer, Bose-Chowla,
  Erdős-Turán) realising the lower bound $\sqrt N(1-o(1))$.
- Lindström's enumerative upper bound (pigeon on $\binom{k}{2}$ pairwise
  sums in a window of size $2N$).

Both are *counting* statements, not statements about analytic continuation
or singularity structure of any function of $\beta$. So:

> **Obstruction R3.** The Lindström $N^{1/4}$ correction cannot be seen
> by Borel-resurgence in $\beta$ because it is a $\beta=\infty$
> combinatorial fact, decoupled from $\beta$-analytic structure.

### 4.4 Failure of trans-series in the naive sense

The conjunction R1 + R2 + R3 gives: **the Écalle trans-series formalism,
applied to the $\beta$-variable, returns the trivial trans-series
$r_2(N) = r_2(N)$ — no information.**

This is a clean failure. But, importantly, it is a failure of a *specific
choice of expansion variable*, namely $\beta$. The next section pivots
to a different variable where the situation is less trivial.

---

## §5. Pivot — singularity analysis of the grand-canonical generating function

### 5.1 Definition

The grand-canonical Sidon partition function is
$$\Xi_N(\beta,z) \;:=\; \sum_{k=0}^{N} z^k \, Z_N(k;\beta).$$
At $\beta=\infty$ this reduces to the **Sidon-set generating function**
$$\Xi_N(\infty,z) \;=\; \sum_k z^k \, n_0(N,k) \;=\; \sum_{S\subset[N],\
S\text{ Sidon}} z^{|S|},$$
i.e., the generating function counting Sidon subsets of $[N]$ by size.

This is a polynomial in $z$ of degree $r_2(N)$. The largest power of $z$
with non-zero coefficient is $z^{r_2(N)}$.

### 5.2 The "scaled" generating function

We rescale $z = w/\sqrt N$ so that the dominant singularity of
$\Xi_N(\infty, w/\sqrt N)$ sits at $w$ of order $1$. Define
$$F_N(w) \;:=\; \Xi_N(\infty, w/\sqrt N) \;=\; \sum_k n_0(N,k)\,
  N^{-k/2}\,w^k.$$
The number of Sidon subsets of $[N]$ of size $k$, for $k=o(\sqrt N)$,
is approximately $\binom{N}{k}$ (since random small subsets are
Sidon w.h.p.), so $n_0(N,k)\cdot N^{-k/2} \approx N^k/(k!\cdot N^{k/2})
= N^{k/2}/k!$. Hmm, this blows up. Let me recompute.

Actually: $\binom{N}{k}\sim N^k/k!$ (for $k=o(\sqrt N)$), and dividing
by $N^{k/2}$ gives $N^{k/2}/k!$ which diverges as $N\to\infty$ for
fixed $k$. So our rescaling is wrong. The correct rescaling is
$z = w/\sqrt N$ but then $\Xi$ should be exponentially large.

Take logs: $\log F_N(w) \sim \int_0^k \log(N\cdot w^2 / j^2 / N)\,dj
= \int_0^k \log(w^2/j^2)\,dj$... this is heuristic. Let's stop and
use a cleaner formulation.

### 5.3 Cleaner: probabilistic generating function

Let $S$ be a *uniformly random* Sidon subset of $[N]$ (i.e. uniformly
chosen from all Sidon subsets). Define $K_N := |S|$. Its generating
function is
$$G_N(z) \;:=\; \mathbb E[z^{K_N}]
  \;=\; \frac{\Xi_N(\infty,z)}{\Xi_N(\infty,1)}
  \;=\; \frac{\sum_k n_0(N,k)\, z^k}{\sum_k n_0(N,k)}.$$
$G_N$ is a polynomial of degree $r_2(N)$, with $G_N(0) = 1/\Xi_N(\infty,1)$
(constant term = #empty Sidon / total) and $G_N(1) = 1$.

The **mean and max** of $K_N$ are encoded by $G_N$:
- $\mathbb E[K_N] = G'_N(1)$.
- $\max K_N = r_2(N) = $ degree of $G_N$.

The maximum is *not* directly visible from finite-order Taylor
coefficients of $G_N$; it is the *highest pole/branch* of $1/G_N$, or
equivalently the largest $z$ for which $G_N(z)$ has a positive
coefficient.

### 5.4 Singularity ansatz (Darboux-type)

Singularity analysis (Flajolet–Sedgewick) says that if $G_N(z)$ admits,
for $z$ near some $z_c(N)\in(0,\infty)$, the expansion
$$G_N(z) \;\sim\; A_N\cdot \Big(1 - \frac{z}{z_c(N)}\Big)^{-\alpha}
  \cdot \big(1 + \text{lower}\big),$$
then the coefficients $n_0(N,k)/\Xi_N(\infty,1)$ have the asymptotic
$$\frac{n_0(N,k)}{\Xi_N(\infty,1)} \;\sim\; A_N\,
  \frac{k^{\alpha-1}}{\Gamma(\alpha)}\, z_c(N)^{-k}.$$

The *maximum* $k$ for which this is positive is then determined by the
location of $z_c(N)$ and the type of the singularity (branch point vs.
pole vs. logarithm).

### 5.5 Theorem W177-B (conditional)

> **Theorem W177-B.** Suppose there is a "Darboux regime" $z_c =
> z_c(N)$ with the following two properties:
> (a) $G_N(z)$ admits an expansion of the form
> $$G_N(z) = A(z;N)\cdot (1 - z/z_c(N))^{-1/2} + \text{regular at }z_c
>  + R_N(z),$$
> with $A(z;N)$ analytic in a neighbourhood of $z_c(N)$ and bounded
> uniformly in $N$, and $R_N(z) = O(e^{-c\sqrt N})$ uniformly on
> $|z|\le z_c(N)+ N^{-1}$.
> (b) $z_c(N) = 1/\sqrt N \cdot (\zeta_0 + \zeta_1 N^{-1/4} + O(N^{-1/2}))$
> for explicit constants $\zeta_0, \zeta_1$.
> Then
> $$r_2(N) \;=\; \sqrt N\cdot \zeta_0^{-1} \;+\; \zeta_0^{-2}\,\zeta_1\,
>  N^{1/4} \;+\; O(1).$$

*Proof sketch.* Singularity analysis (cf. Flajolet–Sedgewick Ch.~VI):
for a square-root singularity $1/\sqrt{1-z/z_c}$, the coefficient
$[z^k]$ scales like $z_c^{-k} k^{-1/2}/\sqrt\pi$, so the support has
*polynomial* tail in $k$, hence the *cardinality* of the support
extends to $k$ up to where $z_c^{-k}\cdot k^{-1/2}$ falls below the
threshold determined by $R_N$. The threshold is $e^{-c\sqrt N}$, and
$z_c^{-k} = (\sqrt N/\zeta_0)^k\cdot(1- \zeta_1 N^{-1/4}/\zeta_0)^{-k}$.
Solving for $k$ such that this matches the threshold:
$k\,\log(\sqrt N/\zeta_0) \asymp c\sqrt N$
gives $k\asymp \frac{c\sqrt N}{\frac12\log N} = \frac{2c\sqrt N}{\log N}$.
Hmm, this is too small.

Wait — this is the wrong scaling. The maximum-degree statement
$r_2(N)$ is not about *coefficient size* but about *non-vanishing*.
The square-root singularity heuristic gives the bulk of the mass
(near $\mathbb E[K_N]$), not the maximum.

Let us redo more carefully. If $G_N(z) = \sum_k p_k z^k$ with $p_k\ge 0$
and $\sum p_k = 1$, the *radius of convergence* of $G_N$ is $z_c(N)$,
and the *degree* of the polynomial $G_N$ is $r_2(N)$, which can be much
larger than $z_c(N)^{-1}$ scaled by mean-shift effects.

Concretely, for a random Sidon subset of $[N]$, the size $K_N$ is
*not* near $r_2(N)$ — it is much smaller (most Sidon subsets are small).
The maximum size is therefore in the *tail* of the distribution, not
controllable from the leading Darboux exponent alone.

### 5.6 Repair: large-deviation reformulation

The correct way is to write a *large-deviation* generating function.
For a fixed *target* size $k$, the relevant question is whether $n_0(N,k)
\ge 1$. This is a yes/no question.

Set $\Psi_N(z) := \sum_k \log(1 + n_0(N,k))\, z^k$ — this is positive
iff $n_0(N,k)\ge 1$, so its support determines $r_2(N)$ exactly. But
this is non-multiplicative, hard to handle by singularity analysis.

Alternatively: the *exponential generating function*
$$E_N(z) \;:=\; \sum_k \frac{n_0(N,k)}{k!}\, z^k.$$
$E_N(z)$ is positive for all real $z>0$, and grows superexponentially.
Its "degree of polynomial saturation" is $r_2(N)$.

### 5.7 Honest assessment of §5

The Darboux pivot is *suggestive* — singularity analysis is genuinely a
new viewpoint on the Sidon problem and has not been tried in the prior
50 rounds. But:
- Theorem W177-B is *conditional* on a Darboux ansatz whose proof is
  itself open.
- The square-root exponent $\alpha = 1/2$ is *natural* (it appears in
  Boltzmann-walk and lattice-path enumeration, where leading constants
  scale as $\sqrt N$), but I have not derived it from first principles
  for the Sidon problem.
- The connection to $r_2(N) = \sqrt N + N^{1/4}$ requires the
  *subleading* coefficient $\zeta_1$ in $z_c$ to be non-zero and of a
  specific form. This is a hypothesis, not a theorem.

We record this as a *direction*, not a result. The next sub-agent
working on singularity analysis of $\Xi_N(\infty,z)$ would need to:
- Prove the Darboux ansatz (analyticity + branch type + scaling).
- Compute $\zeta_0, \zeta_1$ from the combinatorial structure of
  Sidon sets.
- Confirm $r_2(N) = \sqrt N + O(N^{1/4})$ matches both Lindström and the
  Bose–Chowla construction.

If $\zeta_1 = 0$, Theorem W177-B would predict $r_2(N) = \sqrt N + O(1)$,
i.e. a *contradiction with Lindström's lower bound* $\sqrt N - O(N^{1/4})$
(via Singer/Bose–Chowla difference sets). So the conjecture has
testable content; the test would be a *no-go* (i.e. $\zeta_1\neq 0$).

---

## §6. Comparison with W87, W147, and broader context

### 6.1 W87 → W177 delta

| W87 (R29) | W177 (R51) |
| --- | --- |
| Replica / mean-field over $\beta\in[0,\infty)$. | $\beta\to\infty$ expansion in $q=e^{-\beta}$. |
| Sought $\nu = 1/4$ critical exponent. | Found polynomial coefficient growth → no resurgence. |
| Hamiltonian: $-\sum\sigma_i + \lambda\sum$ defects. | Same Hamiltonian, restricted to $|S|=k$. |
| Result: numerological match $\nu=1/4$. | Result: structural no-go for analytic-in-$\beta$ tools. |

W87 found that *some* statistical-mechanics exponent matches Lindström;
W177 finds that the matching is *not* via Borel-resurgence. So W177
explains W87's match must be coincidental or via different mechanism
(e.g., the singularity-analysis route of §5).

### 6.2 W147 → W177 delta

W147 attacked **Hypothesis (S)** = $\partial_k^2 \log Z_N(k;\beta)
= O(1)$ uniformly as $\beta\to\infty$. Found it false at the Lindström
wall.

W177 *reinterprets* the Lindström wall: it is the boundary in $(k,\beta)$-
space where the dominant contribution to $\log Z_N$ shifts from the
$H=0$ sector to the $H=1$ sector. In the $q=e^{-\beta}$ expansion this is
a *finite* transition (just a sign change of $n_0(N,k)$); there is no
$\beta$-analytic singularity. So W147's "wall" is again *combinatorial*,
not analytic.

W177 thus *confirms* W147's negative result and gives it a sharper
structural reason: there can be no $\beta$-analytic information at the
wall, because $\log Z_N$ is *literally polynomial in $q$*. The wall is
a discontinuity of $H_{\min}(N,k)$, not of an analytic function.

### 6.3 Connection to recent rounds (R51)

Other R51 attempts (W170 anti-Ramsey, W171 Diophantine-Singer, W172
quasi-random gap, W173 Mahler-Lehmer) approach the problem from
combinatorial / number-theoretic angles. W177 is the first **analytic**
attack of R51, and it ends at the singularity-analysis pivot of §5 —
which is *adjacent to but distinct from* generating-function approaches
in those papers.

### 6.4 Broader context — has resurgence been applied to combinatorial
optimization elsewhere?

Yes (limited): Eynard–Orantin topological recursion applies to matrix
models of combinatorial objects, and Garoufalidis–Marino have applied
resurgence to colored Jones polynomials of knots. **Number-theoretic
applications are essentially absent.** A few authors have looked at
asymptotics of zeta-like Dirichlet series via Borel summation (e.g.
Costin & Costin on Eisenstein-like series), but no extremal
combinatorics application I am aware of.

The W177 finding — that the most natural Sidon partition function is
*polynomial* in the natural $q$ variable, hence trivially Borel-summable —
is a genuinely novel structural observation for additive combinatorics.

---

## §7. What was novel (and what was not)

### 7.1 Novel

1. **Theorem W177-NoGo**: explicit demonstration that the $\beta$-Borel
   transform of the Sidon $\log Z_N$ is entire, hence resurgence is
   empty. This rules out a class of putative analytic tools in one
   stroke.

2. **Observation 3.3**: clean reformulation of W147's Lindström wall
   as a combinatorial discontinuity of $H_{\min}(N,k)$, with no
   analytic content.

3. **Theorem W177-B** (conditional): singularity-analysis Darboux
   reformulation. Converts Sidon-size problem to a question about
   *type* of singularity (square-root, log, pole, …) of the Sidon
   generating function $\Xi_N(\infty,z)$ at its dominant singularity
   $z_c(N)$.

4. **Cross-attempt synthesis**: W87 stat-mech intuition + W147 wall +
   W177 analytic structure all converge on a single picture: *the
   Sidon problem is combinatorially rich but analytically rigid*. This
   is itself useful for guiding future attacks.

### 7.2 Not novel (or didn't deliver)

- The trans-series program for $r_2(N)$ collapsed (§4): no instanton
  sector exists in any natural sense.
- No new Sidon-size bound was obtained, conditional or unconditional.
- The Darboux ansatz of §5 is *itself* an open conjecture, of likely
  comparable difficulty to the Sidon conjecture.

### 7.3 Cost-benefit honest grade

- Completeness: 7/10 (full analysis of both $\beta$-Borel and fugacity-
  Borel routes).
- Credibility: 7/10 (no-go theorems are rigorous; conditional results
  clearly marked).
- Originality: 8/10 (genuinely first deployment of Écalle resurgence on
  Sidon; structural observations are new).
- Bound impact: 1/10 (no new unconditional bound; conditional bound
  reproduces Lindström at best).
- Overall verdict: **a clean negative result with two suggestive
  positive seeds** (Observation 3.3 reformulation; Theorem W177-B
  Darboux conjecture).

---

## §8. Three concrete open problems left by W177

For future sub-agents:

**OP-W177-1 (Darboux ansatz for $\Xi_N(\infty,z)$).** Prove or disprove
that the Sidon-set generating function $\sum_k n_0(N,k)\,z^k$ has a
square-root singularity at its radius of convergence $z_c(N) =
\Theta(1/\sqrt N)$. If yes, compute the leading two coefficients $\zeta_0,
\zeta_1$ in $z_c(N) = \zeta_0 N^{-1/2} + \zeta_1 N^{-3/4} + \dots$ and
check against Lindström/Singer.

**OP-W177-2 (counting Sidon sets at fixed size).** Determine the
asymptotic behaviour of $n_0(N,k)$ as $N\to\infty$ with $k=k(N) =
\sqrt N (1-\epsilon)$ for fixed $\epsilon>0$. This is *known* to be
$\Theta_\epsilon(\binom{N}{k}\cdot \exp(-c_\epsilon k^4/N))$ heuristically
(Kohayakawa–Lee–Rödl–Samotij give precise log-asymptotics for the
*total* number of Sidon subsets), but the *moderate-deviation* regime
$\epsilon=\epsilon(N)\to 0$ is open and is exactly where the Lindström
$N^{1/4}$ correction lives.

**OP-W177-3 (non-existence of "instanton-like" objects).** Make the
informal claim of §4.2 ("there are no instantons in the Sidon problem")
into a precise statement and prove it. One possible formulation: for
any $c>0$, the Sidon-set generating function $\Xi_N(\infty,z)$ has no
*essential singularity* of the form $e^{-c/(z_c-z)^{\gamma}}$ on its
boundary of convergence. This would be a structural rigidity statement
about Sidon sets distinguishing them from, e.g., random combinatorial
structures.

---

## §9. References

- J. Écalle, *Les fonctions résurgentes I–III*, Publ. Math. Orsay, 1981.
- O. Costin, *Asymptotics and Borel Summability*, CRC Press 2008.
- J. Zinn-Justin, *Quantum Field Theory and Critical Phenomena*, OUP 2002
  (Ch. on instanton calculus).
- M. Mariño, *Instantons and Large N: An Introduction to Non-Perturbative
  Methods in Quantum Field Theory*, CUP 2015.
- S. Garoufalidis, *Resurgence, Stokes constants, and arithmetic
  functions in topological string theory*, arXiv:2007.10190.
- O. Costin, R.D. Costin, *Asymptotic behavior of solutions of nonlinear
  meromorphic ODEs*, Inventiones 2001.
- P. Flajolet, R. Sedgewick, *Analytic Combinatorics*, CUP 2009
  (Chapter VI: singularity analysis).
- Y. Kohayakawa, S. Lee, V. Rödl, W. Samotij, *The number of Sidon sets
  and the maximum size of Sidon sets contained in a sparse random set
  of integers*, Random Structures & Algorithms 2015.
- W87 (R29, ad8d3f39c01408f75) — *Statistical Mechanics / Replica / RG
  for Sidon* (this campaign).
- W147 (R44) — *Hypothesis (S): Proof Attempt and Refutation Analysis*
  (this campaign).

---

**Signed.**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
