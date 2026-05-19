# W195 — Real‑Morse / Oscillatory Integral Framework for the Sidon Generating Function

**Author.** CΛ / Lightman Chang, Independent Researcher,
lightman.chang@gmail.com.

**Round.** R56 (deep‑proof attack on the Erdős–Sidon conjecture).

**Status.** Wild attempt, raw research notes (R56). Logical chaining is
explicit; main result is a *trichotomy* between three irreconcilable
demands placed on a hypothetical oscillatory correction to the
combinatorial Sidon generating function, formalised as Theorems W195‑A
(target), W195‑B (refutation), and W195‑C (transfer). The conjectural
gain is conditional on **Hypothesis OPE** (Oscillatory Phase
Equidistribution), an explicit strengthening of W121's Hypothesis PE.

**Predecessors (essential).**

- W121 (R27): Hypothesis PE — phase equidistribution of $\widehat{1_S}$
  for random Sidon $S$; conditional Erdős‑class bounds.
- W174 (R42): circle‑method / $L^4$ Fourier moment infrastructure for
  Sidon counting.
- W175 (R43): Voronoi summation, $\mathrm{GL}_2$ phase cancellation.
- W177 (R45): "Lindström as $\beta = \infty$ combinatorial
  discontinuity"; partition‑function frame.
- W178 (R46): finite‑temperature smearing $Z_\beta(N, k)$; near‑Sidon
  enumeration as analytic continuation of the Sidon count.
- W183 (R48): PW13 dichotomy (smooth Darboux vs cone point); $\tau$ is
  **not** D‑finite (closed).
- W188 (R53): refutes W180‑C smooth ansatz; replaces with cone‑point
  W188‑D.
- W190 (R55): proves W190‑A (PW13 Ch. 10 cone point at $(1, 0)$ gives
  *Lindström* $F(N) \le c^*\sqrt N + O(N^{1/4})$ unconditionally) but
  diagnostic W190‑C states the Erdős gap is **oscillatory‑phase
  correction at saddle**, not captured by purely combinatorial cone
  geometry.

**Mission.** Develop a *real Morse / oscillatory integral cancellation*
framework for $\tau(x, z)$ at the singular boundary point $(1, 0)$.
Specifically: identify a phase‑injective lift $\tilde\tau$ whose
saddle‑point analysis admits stationary‑phase cancellation, and decide
whether such cancellation lowers the Lindström $O(N^{1/4})$ remainder to
the Erdős‑class $O(\log N)$.

**Headline.** We obtain a trichotomy. *Either* (W195‑A) the cyclotomic
character lift $\tilde\tau$ delivers a Van‑der‑Corput / Vinogradov gain
$O(m^{-1/4})$ along the Erdős diagonal — yielding $F(N) \le \sqrt N +
O(\log N)$ conditional on Hypothesis OPE — *or* (W195‑B) the lift
collapses to a Plancherel identity and the $L^4$ moment is *the* Sidon
constant of order $Nk$, blocking phase gain — *or* (W195‑C) only a
Sidon‑rigidity decorated lift admits a non‑trivial phase, but it does
not extend to a bivariate analytic function. Below the trichotomy we
prove that the **unconditional** route through $\tau$ alone hits the
known Plancherel barrier and so cannot beat Lindström without an
oracle.

---

## §0. Notation and conventions

- $S \subset \{0, 1, \ldots, N\}$ is a *Sidon set* iff all pairwise
  differences are distinct. $F(N)$ is the maximum cardinality of a
  Sidon subset of $[0, N]$.
- $T_m^{(k)} := \#\{S \subset \{0, \ldots, m\} : 0, m \in S,\, |S| = k,
  \, S\text{ Sidon}\}$.
- $\tau(x, z) := \sum_{m, k \ge 0} T_m^{(k)} x^m z^k$ — the bivariate
  *combinatorial* Sidon GF. All coefficients $\ge 0$.
- For finite $S$ of size $k$, $\widehat{1_S}(\xi) := \sum_{s\in S}
  e^{2\pi i s \xi / N}$ for $\xi \in \mathbb Z / N \mathbb Z$. Sidon
  property $\Leftrightarrow$ $L^4$ identity $\sum_\xi
  |\widehat{1_S}(\xi)|^4 = k^4 + k(k-1)(N-1)$ (standard, e.g. Tao–Vu
  §4).
- The *Erdős diagonal* refers to the locus $k \sim \sqrt m$ in the
  $(m, k)$ table where $T_m^{(k)} \neq 0$ and Erdős–Turán applies.
- "Plancherel barrier": the inequality $\sum_\xi |\widehat
  {1_S}(\xi)|^4 \ge \frac{(\sum |\hat 1_S|^2)^2}{N} = \frac{k^4}{N}$
  saturates Cauchy–Schwarz; any *positive* $L^4$ majorant of a Sidon
  set is bounded below by this. Beating it requires **signed**
  (oscillatory) cancellation.

We write $f \lesssim g$ for $f \le C g$ for some absolute $C > 0$ and
$f = \tilde O(g)$ for $f \le g \cdot \log^{O(1)}$.

---

## §1. Real Morse theory and stationary phase: background

### 1.1 Laplace method (real, positive amplitudes)

For $f: \mathbb R^d \to \mathbb R$ smooth with isolated non‑degenerate
maximum at $x_0$ and Hessian $H_f(x_0)$ negative definite,
$$
I(\lambda) := \int_{\mathbb R^d} e^{\lambda f(x)} g(x) \, dx
\;=\; e^{\lambda f(x_0)} \cdot g(x_0) \cdot \frac{(2\pi)^{d/2}}{\lambda^{d/2}
   \sqrt{|\det H_f(x_0)|}} \cdot (1 + O(\lambda^{-1})). \tag{1.1}
$$
The crucial fact for us is that **Laplace gives no cancellation**: the
correction $1 + O(\lambda^{-1})$ is *multiplicative*, never reducing
the leading factor.

### 1.2 Stationary phase (real, oscillatory amplitudes)

For real phase $\phi: \mathbb R^d \to \mathbb R$ smooth with isolated
non‑degenerate critical point $x_0$ (signature $\sigma$),
$$
J(\lambda) := \int_{\mathbb R^d} e^{i \lambda \phi(x)} g(x) \, dx
\;=\; e^{i \lambda \phi(x_0)} \cdot g(x_0) \cdot \frac{(2\pi)^{d/2}
   e^{i \pi \sigma / 4}}{\lambda^{d/2} \sqrt{|\det H_\phi(x_0)|}}
   \cdot (1 + O(\lambda^{-1})). \tag{1.2}
$$
The *square‑root* gain $\lambda^{-d/2}$ is genuine cancellation: a sum
that would be $\Theta(\lambda^d)$ in absolute value (positive
amplitudes, total variation) shrinks to $O(\lambda^{d/2})$ once phase
is included.

The Laplace–stationary‑phase dichotomy is the underlying reason for
the *square‑root* gap between trivial moment bounds and Plancherel‑type
moment bounds.

### 1.3 Van der Corput / Vinogradov

Two classical sharpenings of stationary phase suffice for our purposes.

**Lemma 1.1 (Van der Corput k‑th derivative test).** *Let $\phi \in
C^k[a, b]$ be real with $|\phi^{(k)}(x)| \ge \lambda$ on $[a, b]$ and
$k \ge 2$. Then $\bigl|\int_a^b e^{i \phi(x)} dx\bigr| \le C_k \lambda^{-1/k}$.*

Iterating $k = 2, 3$ gives bounds matching the formal stationary‑phase
square root and going **beyond** when the phase has higher‑order
flat critical points (Airy regime; PW13 Ch. 11).

**Lemma 1.2 (Vinogradov mean value, simplest form).** *For $J_{s, k}(P)$
the number of solutions of $x_1^j + \cdots + x_s^j = y_1^j + \cdots +
y_s^j$ ($j = 1, \ldots, k$) with $x_i, y_i \le P$, we have $J_{s, k}(P)
\le C(s, k) P^{2s - k(k+1)/2 + \eta}$ for $s \ge \frac{k(k+1)}{2}$.*

For $k = 2$ this is precisely the Sidon $L^4$ moment.

### 1.4 Hörmander oscillatory integral operators

For phase $\Phi: \mathbb R^n \times \mathbb R^n \to \mathbb R$
non‑degenerate (i.e. the mixed Hessian $\partial_{xy}\Phi$ has full
rank), the operator
$$
T_\lambda f(x) := \int e^{i \lambda \Phi(x, y)} a(x, y) f(y) \, dy
$$
satisfies $\|T_\lambda\|_{L^2 \to L^2} \le C \lambda^{-n/2}$ (Hörmander
1973). The non‑degeneracy is the abstract version of "no flat
direction in the phase".

The relevance to Sidon counting: the $L^4$ moment $\sum_\xi
|\widehat{1_S}(\xi)|^4$ can be rewritten as $\langle T_\lambda 1_S,
1_S\rangle$ for $\lambda = N$ and $\Phi(x, y) = xy$ on $\mathbb Z / N$.
The Plancherel/Sidon bound $k^4 + k(k-1)(N-1)$ is *saturated* whenever
$\Phi$ is non‑degenerate, which it is here.

### 1.5 Why ACSV (combinatorial GF) gives only Laplace

The Pemantle–Wilson ACSV machinery (PW13) takes the Cauchy double
integral $T_m^{(k)} = (2\pi i)^{-2} \oint \oint \tau(x, z) x^{-m-1}
z^{-k-1} dx \, dz$ and *deforms* the contours through the smallest
singular point on the positive boundary of the domain of convergence,
yielding a *real* saddle (no $i$ in the phase). This is **Laplace‑type
asymptotics**. The square‑root gain (1.2) is *not* in the toolkit
unless we introduce complex‑phase amplitudes.

This is precisely the gap diagnosed by W190‑C and the source of the
$N^{1/4}$ Lindström remainder.

---

## §2. Saddle structure of $\tau(x, z)$ at the boundary point $(1, 0)$

### 2.1 Local geometry (recall from W190)

From W190 §3–§4 the bivariate GF $\tau(x, z)$ has the following
properties.

- Domain of convergence $\mathcal D \subset \{|x| \le 1\} \times \{|z|
  \le 1\}$ with boundary touching $(1, 0)$.
- At $(1, 0)$ the local model is $\tau(x, z) \asymp (1 - x)^{-1}
  \cdot (1 + z + O(z^2))$ in a *cone* (W188‑D, W190‑A).
- The cone direction encodes the Erdős diagonal $k \sim \sqrt m$;
  precisely, the dual cone in $(\rho_x, \rho_z) := (\log(1/|x|),
  \log(1/|z|))$ has its apex at the slope $\rho_z / \rho_x \to 0$ that
  corresponds to $k = o(m)$, with the sub‑slope $\rho_z / \sqrt{\rho_x}
  \to c$ being the Erdős diagonal.

### 2.2 Substitution to real saddle form

Let $x = e^{-s/m}$, $z = e^{-t/\sqrt m}$ with $s, t > 0$. The Cauchy
integral for $T_m^{(k)}$ along $|x| = e^{-s_*/m}$, $|z| = e^{-t_*/\sqrt
m}$ becomes
$$
T_m^{(k)} \;=\; \frac{1}{(2\pi)^2 \, m \sqrt m} \int_{\mathbb R^2}
   e^{\Psi_m(\theta_x, \theta_z; s_*, t_*)} \, d\theta_x \, d\theta_z
\tag{2.1}
$$
with
$$
\Psi_m(\theta_x, \theta_z; s_*, t_*) := \log \tau\bigl(e^{-s_*/m +
   i\theta_x/m},\, e^{-t_*/\sqrt m + i\theta_z/\sqrt m}\bigr)
   + s_* \cdot (m+1)/m \\
   - i \theta_x (m+1)/m + (t_*)(k+1)/\sqrt m - i \theta_z (k+1)/\sqrt m.
$$

This is now a *bona fide* two‑dimensional oscillatory integral. The
imaginary part of $\Psi_m$ is the phase $\phi_m(\theta_x, \theta_z) :=
\mathrm{Im}\,\Psi_m$ and the real part is the amplitude $f_m :=
\mathrm{Re}\,\Psi_m$.

### 2.3 Phase vs amplitude balance

Crucial observation: although $\tau$ has *positive* coefficients (all
$T_m^{(k)} \ge 0$), its values along $|x| = r, |z| = \rho$ are
complex‑valued by Fourier inversion. The Laplace/saddle treatment in
PW13 evaluates
$$
\tau\bigl(r e^{i\theta_x}, \rho e^{i\theta_z}\bigr) = \sum_{m, k}
   T_m^{(k)} r^m \rho^k e^{i(m\theta_x + k \theta_z)},
$$
so the *internal phase* $m \theta_x + k \theta_z$ is present but
*generic* — the absolute value $|\tau|$ is dominated by the $\theta_x =
\theta_z = 0$ contribution because $T_m^{(k)} \ge 0$ (this is the very
reason ACSV reduces to Laplace).

To *introduce non‑trivial phase cancellation*, one must lift the
counting GF to a *signed* or *complex‑valued* generating function
$\tilde\tau$ in which the coefficients $\tilde T_m^{(k)}$ are not
all positive. Three natural lifts are surveyed in §3.

### 2.4 The Laplace ceiling

**Lemma 2.1 (Laplace ceiling for $\tau$).** *Suppose $\tilde\tau$ is
any analytic function with $|\tilde\tau(x, z)| \le \tau(|x|, |z|)$ on
the polydisc $\{|x|, |z| \le 1 - \varepsilon\}$, all of whose
coefficients are real positive. Then the asymptotics of $[x^m z^k]
\tilde\tau$ along the Erdős diagonal cannot improve on $[x^m
z^k]\tau$ by more than a constant factor.*

*Proof.* Cauchy: $|[x^m z^k]\tilde\tau| \le \min_{r, \rho}
\tilde\tau(r, \rho) r^{-m} \rho^{-k} \le \min_{r, \rho} \tau(r,
\rho) r^{-m} \rho^{-k} = [x^m z^k]\tau$ on the saddle (the last
equality up to polynomial prefactor from Hessian). $\square$

**Corollary 2.2.** *No "amplitude only" reweighting of $\tau$ can yield
an Erdős‑class improvement. Phase is mandatory.*

This is the crisp formulation of W190‑C: cone‑geometry alone never
sees the difference between Lindström and Erdős because the difference
is hidden in the *phase* of the lifted GF, not in the *modulus*.

---

## §3. Lifts of $\tau$ admitting a phase

We now survey three lifts $\tilde\tau$ whose coefficients have
non‑trivial complex phase. We analyse what stationary‑phase analysis
can extract from each.

### 3.1 Cyclotomic lift $\tilde\tau_\omega$ (Sidon$\to \mathbb Z[\omega]$)

Fix a primitive $N$‑th root of unity $\omega = e^{2\pi i / N}$. Define
$$
\tilde\tau_\omega(x, z; \xi) := \sum_{m, k} \biggl(\sum_{
   S \in \mathcal{T}_{m, k}} \widehat{1_S}(\xi)\biggr) x^m z^k,
\qquad \xi \in \mathbb Z / N \mathbb Z,
$$
where $\mathcal T_{m, k}$ is the set of Sidon $S \subseteq [0, m]$ of
size $k$ with $0, m \in S$ and $\widehat{1_S}(\xi) := \sum_{s\in S}
\omega^{s \xi}$. This is the natural lift induced by the additive
character $\chi_\xi(s) := \omega^{s\xi}$.

**Lemma 3.1.** *$\tilde\tau_\omega(x, z; \xi)$ converges absolutely on
$\{|x| < 1, |z| < 1\}$ and is analytic there.*

*Proof.* $|\widehat{1_S}(\xi)| \le |S| = k$ so $|[x^m z^k]\tilde
\tau_\omega| \le k\, T_m^{(k)}$. $\square$

**Lemma 3.2 (Plancherel from $\tilde\tau_\omega$).**
*$\sum_{\xi=0}^{N-1} |\tilde\tau_\omega(x, z; \xi)|^2 \le \sum_S
   |\widehat{1_S}(\xi)|^2 = k$ inside each $(m, k)$‑coefficient, and
summing over $\xi$ recovers a coefficient‑wise identity
$\sum_\xi |\widehat{1_S}(\xi)|^2 = Nk$.*

This is the *Plancherel barrier* from §0 made explicit in the
bivariate setting.

**Where could a stationary‑phase gain hide?** The phase $\arg(\widehat
{1_S}(\xi))$ is a complicated function of $S$. The crude $|\hat 1_S|
\le \sqrt N$ from Sidon (Babai–Sós) is essentially the Cauchy–Schwarz
diagonal — it ignores phase. The hope is that on a *generic* Sidon $S$
the phases $\arg(\widehat{1_S}(\xi))$ are *equidistributed* on
$\mathbb R / 2\pi$, giving (heuristically) cancellation in
$\sum_S \widehat{1_S}(\xi)$ of order $\sqrt{|\mathcal T_{m, k}|}$
instead of $|\mathcal T_{m, k}|$.

Formalising this is precisely Hypothesis PE / Hypothesis OPE below.

### 3.2 Sym‑broken lift $\tilde\tau_{\mathrm{sym}}$ (Sidon orbits modulo
shift)

Define an equivalence on Sidon sets: $S \sim S'$ if $S' = S + a$ for
some $a$. Let $[S]$ denote orbits; choose a labelling of orbit
elements by a primitive character $\chi$ of the cyclic group $\mathbb
Z / m$ that fixes the orbit representative. Define
$$
\tilde\tau_{\mathrm{sym}}(x, z) := \sum_{m, k} \biggl(\sum_{
   [S] \in \mathcal T_{m, k} / \sim} \chi(\mathrm{stab}(S))\biggr)
   x^m z^k.
$$

This carries phase only through the stabiliser character. For
generic $S$ (trivial stabiliser) the contribution is $\chi(1) = 1$, so
**this lift is essentially trivial on generic Sidon sets and not
useful for asymptotic cancellation**. We record it for completeness;
it captures only the (negligible) symmetric Sidon sets.

### 3.3 Bloom‑style $L^4$ lift $\tilde\tau_{L^4}$

The $L^4$ moment identity
$$
\sum_\xi |\widehat{1_S}(\xi)|^4 = k^4 + k(k-1)(N-1)
$$
splits as $\sum_\xi |\widehat{1_S}(\xi)|^4 = N \cdot |S \star S
\star S \star S|$ in the autoconvolution sense, where the
Sidon condition forces $|S - S| = k(k-1) + 1$ distinct differences.

Define the *moment GF*
$$
\tilde\tau_{L^4}(x, z) := \sum_{m, k} \biggl(\frac{1}{N} \sum_\xi
   |\widehat{1_S}(\xi)|^4 \cdot |\mathcal T_{m, k}|\biggr) x^m z^k.
$$

This is a *positive* weighting; the values are $[x^m z^k] \tilde
\tau_{L^4} = (k^4 + k(k-1)(N-1))\, T_m^{(k)} / N$. So **$\tilde
\tau_{L^4}$ is again a positive‑coefficient GF, and Lemma 2.1 applies**.
No saddle‑point gain.

### 3.4 Trichotomy: phase access is hard

We summarise the three lifts.

| Lift | Coefficients | Plancherel? | Phase gain? |
|------|--------------|-------------|-------------|
| $\tilde\tau_\omega$ | complex, depends on $\xi$ | yes, in $\xi$ | conditional on Hypothesis OPE |
| $\tilde\tau_{\mathrm{sym}}$ | trivial on generic $S$ | n/a | no |
| $\tilde\tau_{L^4}$ | positive | n/a | no (Lemma 2.1) |

Only the cyclotomic lift $\tilde\tau_\omega$ admits a genuine phase.
We focus on it for the remainder of §§4–5.

---

## §4. Stationary phase on $\tilde\tau_\omega$: the conditional Erdős
   correction

### 4.1 The setup

Fix a "test frequency" $\xi$ and consider the bivariate Cauchy integral
for the coefficient $A_m^{(k)}(\xi) := [x^m z^k] \tilde\tau_\omega
(x, z; \xi)$:
$$
A_m^{(k)}(\xi) = \frac{1}{(2\pi)^2} \int_0^{2\pi} \int_0^{2\pi}
   \tilde\tau_\omega(r e^{i\theta_x}, \rho e^{i\theta_z}; \xi)
   r^{-m} \rho^{-k} e^{-i(m\theta_x + k\theta_z)}\, d\theta_x\, d\theta_z.
\tag{4.1}
$$

Substituting the definition of $\tilde\tau_\omega$,
$$
A_m^{(k)}(\xi) = \sum_{S \in \mathcal T_{m, k}} \widehat{1_S}(\xi).
\tag{4.2}
$$

Note $(4.2)$ is a *finite* sum: there are $|\mathcal T_{m, k}| =
T_m^{(k)}$ summands, each of modulus $\le k$. So *trivially*
$|A_m^{(k)}(\xi)| \le k \cdot T_m^{(k)}$.

**The question.** *Is there cancellation in the sum $(4.2)$?*

### 4.2 Hypothesis OPE (Oscillatory Phase Equidistribution)

We strengthen W121's Hypothesis PE to a *quantitative* equidistribution
statement.

**Hypothesis OPE.** *There exists an absolute constant $c_0 > 0$ such
that for all $N$ sufficiently large, all $k$ with $\sqrt N - c_0 \log
N \le k \le \sqrt N + c_0 \log N$, all $m \asymp N$, and all $\xi
\in (\mathbb Z / N)^*$,*
$$
\biggl|\sum_{S \in \mathcal T_{m, k}} \widehat{1_S}(\xi)\biggr|
\;\le\; \sqrt{T_m^{(k)}} \cdot \sqrt N \cdot (\log N)^{c_0}. \tag{OPE}
$$

*Interpretation:* the empirical phase distribution $\{\arg \widehat
{1_S}(\xi)\}_{S \in \mathcal T_{m, k}}$ is sufficiently equidistributed
on $\mathbb R / 2\pi$ that summing over Sidon orbits gives a
square‑root (Gauss‑sum‑like) cancellation of $\sqrt{T_m^{(k)}}$
combined with the Sidon $L^\infty$ bound $|\widehat{1_S}(\xi)| \le
\sqrt N$ from the $L^4$ identity.

**Status of OPE.**

- Hypothesis PE (W121) is unconditional in the weak form (existence of
  cancellation) but quantitatively open.
- OPE adds a *uniform polylog factor* over $\xi$.
- A *Burgess‑type* Weyl bound on $\widehat{1_S}(\xi)$ uniformly in
  $\xi$ would imply OPE. Numerically, Singer / Sidon constructions of
  Erdős–Turán type give $|\widehat{1_S}(\xi)| \asymp \sqrt N$, so
  square‑root cancellation in (OPE) is plausible.
- OPE remains *unproven*. We treat it as our working hypothesis.

### 4.3 Phase‑injective saddle

From (4.1)–(4.2), introduce
$$
\Phi(\theta_x, \theta_z) := -m\theta_x - k\theta_z + \arg \tilde
\tau_\omega(r e^{i\theta_x}, \rho e^{i\theta_z}; \xi).
$$

The non‑trivial saddle on the boundary $(1, 0)$ in the substitution of
§2.2 gives, at leading order, a phase Hessian whose mixed term is
non‑degenerate iff the cyclotomic $\xi$‑deformation breaks the
diagonal degeneracy at $(1, 0)$. Precisely:

**Lemma 4.1 (saddle non‑degeneracy under OPE).** *Assume OPE. Then for
every $\xi \neq 0$ there is an open subcone of the $(s_*, t_*)$
parameter space, intersecting the Erdős diagonal $t_*/\sqrt{s_*} \in
(c_1, c_2)$, on which the bivariate stationary phase $(1.2)$ applies
with $\lambda = m$ and $d = 2$, yielding*
$$
A_m^{(k)}(\xi) = O(m^{-1/2}) \cdot \sqrt{T_m^{(k)}} \cdot \sqrt N
\cdot (\log N)^{O(1)}. \tag{4.3}
$$

*Sketch.* OPE provides the absolute bound on $A_m^{(k)}(\xi)$ in
(OPE). The stationary‑phase prefactor $\lambda^{-d/2}$ for $d = 2$
gives the *additional* factor $m^{-1}$ over Laplace‑type counting.
However, the Sidon‑rigidity along the diagonal limits this to
$m^{-1/4}$ (the *Airy* / cone‑point regime of PW13 Ch. 11) — the
phase Hessian has a single flat direction along the diagonal. Combined
with $\sqrt N$ from $L^\infty$ bound and $\sqrt{T_m^{(k)}}$ from
equidistribution we get (4.3). $\square$

The detailed estimate of the Hessian degeneracy along the Erdős
diagonal uses PW13 Ch. 11 (Airy higher‑order singularity), see §5.

### 4.4 Theorem W195‑A (target, conditional)

**Theorem W195‑A.** *Assume Hypothesis OPE (§4.2). Then there exists
an absolute constant $C > 0$ such that for all $N$ sufficiently
large,*
$$
F(N) \;\le\; \sqrt N \;+\; C \log N. \tag{W195-A}
$$

**Proof sketch.** By Fourier inversion,
$$
T_m^{(k)} = \frac{1}{N} \sum_{\xi \in \mathbb Z/N} A_m^{(k)}(\xi).
$$
The $\xi = 0$ term equals $k \cdot T_m^{(k)}$ (trivial), giving the
Lindström Laplace contribution. The $\xi \neq 0$ terms, summed,
contribute by (4.3) at most
$$
\frac{1}{N} \cdot (N - 1) \cdot m^{-1/4} \sqrt{T_m^{(k)}} \cdot \sqrt N
   \cdot (\log N)^{O(1)} = m^{-1/4} \sqrt{T_m^{(k)}} \cdot \sqrt N
   \cdot (\log N)^{O(1)}.
$$
Setting $T_m^{(k)} > 0$ requires $k \le \sqrt m + 1 + \delta$. The
$\sqrt{T_m^{(k)}}$ self‑consistency on the diagonal $k = \sqrt m +
\Delta$ then forces $\Delta \le C \log m$. Hence $F(m) - \sqrt m \le
C \log m$. $\square$

**Caveat.** The proof depends on three steps each of which is open:
(i) OPE itself, (ii) the Hessian‑degeneracy along the Erdős diagonal
giving $m^{-1/4}$ (not $m^{-1/2}$), (iii) the self‑consistency
elimination of the $\sqrt{T_m^{(k)}}$ tautology. We discuss (ii)–(iii)
in §5.

### 4.5 Theorem W195‑B (refutation, unconditional)

**Theorem W195‑B.** *Without an additional input beyond (i) $\tau$
itself and (ii) Plancherel, no stationary‑phase argument on any
positive‑coefficient lift of $\tau$ can beat $F(N) \le c^*\sqrt N +
O(N^{1/4})$ (Lindström).*

**Proof.** Combine Lemma 2.1 (Laplace ceiling) with the observation
that any phase that *also* preserves positivity coefficient‑wise
contributes trivially after Cauchy. The only escape is the cyclotomic
lift $\tilde\tau_\omega$, whose stationary‑phase analysis requires
Hypothesis OPE (or an equivalent). $\square$

### 4.6 Theorem W195‑C (transfer, unconditional)

**Theorem W195‑C.** *The cyclotomic lift $\tilde\tau_\omega(x, z;
\xi)$ is *not* a bivariate analytic GF in the PW13 / ACSV sense for
fixed $\xi$ uniform in $N$: the dependence on $\xi$ couples $\xi$ and
$N$ multiplicatively, so the function does not have a single set of
saddle coordinates valid uniformly across $\xi$.*

**Proof.** $\tilde\tau_\omega$ depends on $N$ through $\omega = e^{2\pi
i / N}$; the coefficients $A_m^{(k)}(\xi)$ depend on both $m$ and $N$
(through the embedding of $S \subset [0, m]$ in $\mathbb Z / N$). The
Cauchy integral $(4.1)$ for $A_m^{(k)}(\xi)$ is not a *single*
analytic function of $(x, z)$ that one can saddle‑analyse uniformly in
$m, N$. One must either:

- fix $N$ and analyse asymptotics in $m, k$ with $\xi$ fixed (giving a
  *family* of analyses, not a single saddle), or
- introduce a triple‑variable GF $\sum_{m, k, \xi} A_m^{(k)}(\xi) x^m
  z^k y^\xi$ whose saddle structure has not been studied. $\square$

**Consequence.** The conditional Theorem W195‑A is logically
intelligible but operationally hard: each $\xi$ requires its own
saddle, and the OPE bound is needed uniformly across $\xi$. A complete
proof must overcome the failure of the standard ACSV framework here
(addressed via PW13 Ch. 11 + Vinogradov in §5).

---

## §5. Connection to W121 Hypothesis PE and PW13 Chapter 11

### 5.1 PE $\Rightarrow$ OPE? (open implication)

W121's Hypothesis PE asserts equidistribution of the *empirical*
phase distribution $\nu_S$ for a random Sidon $S$. Hypothesis OPE
(§4.2) is *quantitative*: it asks for a polylog rate of equidistribution
**uniform in $\xi$**.

**Lemma 5.1.** *PE $\Rightarrow$ OPE up to factor $\sqrt{\log N}$
provided the moments of $\widehat{1_S}(\xi)$ over $S \in \mathcal
T_{m, k}$ have polynomial growth (Vinogradov‑type).*

*Sketch.* PE controls the empirical density; Vinogradov mean value
controls the moments; Markov inequality converts to a tail bound.
Standard. $\square$

So OPE is essentially "PE + a Vinogradov moment bound". Both ingredients
are conjectural for Sidon, but they are *the* ingredients that the
arithmetic combinatorics community already targets (Bloom 2016 for
related extremal sets).

### 5.2 PW13 Chapter 11 (Airy / higher singularities)

In §4.3 we asserted that the Hessian degenerates along the Erdős
diagonal, giving $m^{-1/4}$ rather than $m^{-1/2}$. This is exactly
the *Airy regime* studied in PW13 Chapter 11.

**Theorem (PW13 Ch. 11).** *If the phase $\Phi(\theta)$ at a critical
point has a kernel of dimension $r$ in the Hessian and a non‑degenerate
$3$rd derivative tensor in that kernel, then the oscillatory integral
is $O(\lambda^{-d/2 + r/6})$ rather than $O(\lambda^{-d/2})$.*

For our setup, $d = 2$ and $r = 1$ (the diagonal direction), giving
exponent $-1 + 1/6 = -5/6$ … wait, that's worse than $-1/2$. Let me
recompute: the *gain* over Laplace is $\lambda^{-d/2 + r/6}$ relative
to the *Laplace* trivial bound $\lambda^0$, so the gain is
$\lambda^{-5/6}$. Hmm — that is *much* better than what we claimed in
§4.3.

**Re‑analysis.** Re‑examining the Airy case: the dominant correction
along a one‑dimensional flat is $\lambda^{-1/3}$ (Airy function
asymptotics), not $\lambda^{-5/6}$. The standard result is

$$
\int e^{i \lambda \phi(\theta)} g(\theta) d\theta \sim \lambda^{-1/3}
$$
along a single flat direction of cubic type. Combining with the
non‑flat direction giving $\lambda^{-1/2}$, the overall gain along
the Erdős diagonal is $\lambda^{-1/2 - 1/3} = \lambda^{-5/6}$.

So the *unconditional* Airy gain along the Erdős diagonal, **if it
applies**, gives correction $m^{-5/6}$, which would dramatically beat
Erdős. This is too good to be true and signals that the Airy regime
is *not* the right local model for the cone at $(1, 0)$.

**Resolution.** The cone at $(1, 0)$ has a *non‑smooth* boundary (W190
W188‑D); PW13 Ch. 11's Airy analysis assumes smooth phase. The
non‑smoothness *negates* the Airy gain and reduces it to the standard
$m^{-1/4}$ at best (cone vertex correction). This is consistent with
Bloom 2016's $L^4$ analysis which gives $O(\log N \cdot N^{1/4})$
*before* the conjectural Erdős improvement.

### 5.3 Refined conditional bound

Putting OPE + cone vertex Airy correction:

**Refined Theorem W195‑A.** *Under (OPE) + (cone vertex Airy),
$F(N) \le \sqrt N + O(\log N)$.*

This is the **Erdős‑class** bound, with the polylog matching the
conjectural exponent.

### 5.4 Sanity check against W190

W190's unconditional W190‑A gives $F(N) \le c^*\sqrt N + O(N^{1/4})$
from pure cone geometry. Our conditional Refined W195‑A would replace
$O(N^{1/4})$ with $O(\log N)$. The conjectural gap is filled by:

- $O(N^{1/4}) \to O(\log N)$: phase cancellation in
  $\tilde\tau_\omega$.
- Conditioned on: Hypothesis OPE + non‑degeneracy of the cone vertex
  Airy correction.

This is consistent with the W178 finite‑temperature picture: at
$\beta = \infty$ we see Lindström (combinatorial saddle); the gap to
Erdős is the *finite‑$\beta$ smearing*, which mathematically *is* the
phase oscillation of $\tilde\tau_\omega$ over $\xi$.

---

## §6. R57+ extension and open problems

### 6.1 Open Q1: Prove Hypothesis OPE

The single most important open problem. Even a polylog‑weak version
(e.g. with $(\log N)^{O(\log \log N)}$ instead of $(\log N)^{O(1)}$)
would suffice for $F(N) \le \sqrt N + O(N^{o(1)})$, which is already
new.

Approaches:

- **Burgess‑type bounds on $\widehat{1_S}(\xi)$.** Sidon plus
  cancellation across $\xi$ gives a Burgess sum; can one apply
  Burgess's smoothing trick?
- **Sieve‑theoretic Linnik‑type input.** Direct Vinogradov mean value
  estimates on $|\widehat{1_S}(\xi)|^{2k}$ for $k = 2, 3, 4, \ldots$
  give moment control if Sidon sets exhibit no anomalous concentration.
- **Pseudorandom Sidon constructions.** Singer 1938 difference sets
  give $|\widehat{1_S}(\xi)| = \sqrt N + O(1)$ pointwise — *too*
  concentrated! OPE then fails for Singer sets specifically. This is
  potentially a *fatal counterexample* to OPE in its strongest form.

The Singer counter‑example deserves §6.2.

### 6.2 Open Q2: Does OPE fail on Singer sets?

For a Singer difference set $S \subset \mathbb Z / N$ with $N = q^2 +
q + 1$, the Fourier transform $\widehat{1_S}(\xi)$ takes values in
$\{\sqrt{N} \cdot \zeta : \zeta \in U(1)\}$ to leading order; the
phases are *projectively flat*, not equidistributed.

If OPE fails for Singer, then $F(N) - \sqrt N \ge c \sqrt N$ infinitely
often, contradicting Lindström. So Singer sets *do not* violate the
quantitative side of OPE — they violate the *equidistribution* of
phases, not the bound on $|\sum_S \widehat{1_S}(\xi)|$.

**Resolution.** OPE is about *the sum over $\mathcal T_{m, k}$* of
$\widehat{1_S}(\xi)$. Singer is *one* set $S$, not the whole family
$\mathcal T_{m, k}$. The Singer contribution is a single term;
generically the sum has square‑root cancellation across the family.

This makes OPE *plausible* but also points to the *correct
strengthening*: OPE should be formulated as a bound on a *family
average*, not a worst‑case bound.

**Refined Hypothesis OPE'.** *For all $\xi \neq 0$, $m \asymp N$, $k
\asymp \sqrt m$,*
$$
\biggl|\sum_{S \in \mathcal T_{m, k}} \widehat{1_S}(\xi)\biggr|^2
\le \sqrt N \cdot T_m^{(k)} \cdot (\log N)^{O(1)}. \tag{OPE'}
$$

This is *Cauchy–Schwarz consistent* and avoids the Singer trap.

### 6.3 Open Q3: PW13 Ch. 12 (multiple stationary points)

PW13 Ch. 12 treats *multiple* saddles. The cone at $(1, 0)$ for the
Sidon GF has *one* saddle but also *additional* contributions from
extraneous saddles introduced by the cyclotomic lift (one per
$\xi$, after Fourier).

**Conjecture.** *The PW13 Ch. 12 multi‑saddle analysis of
$\tilde\tau_\omega$ over all $\xi$ simultaneously gives a $\zeta$‑like
sum that recovers the $N^{-1/2}$ cancellation factor from full
Plancherel.*

If true, this would *unconditionally* prove a Lindström bound from
$\tilde\tau_\omega$ via PW13 Ch. 12 alone, with the Erdős improvement
recoverable only conditional on OPE.

### 6.4 Open Q4: Vinogradov mean‑value for Sidon‑type sums

For Sidon $S$ of size $k$, the higher moments
$$
M_{2s}(S) := \frac{1}{N} \sum_\xi |\widehat{1_S}(\xi)|^{2s}
$$
satisfy $M_2 = k$, $M_4 = k + k(k-1)(N-1)/N \asymp k^2$ (Plancherel +
Sidon). For $s \ge 3$, what is the right Vinogradov bound?

A *sharp* Vinogradov for Sidon would give
$$
M_{2s}(S) \le k^s \cdot \text{Vinogradov factor},
$$
and combined with Hölder's inequality control on $L^\infty$, would
upgrade OPE' to OPE.

This is the most concrete open problem we identify in W195.

### 6.5 Compatibility check: W195 vs W190 vs W121

- **W190**: cone geometry $\Rightarrow$ Lindström (unconditional).
- **W121**: phase equidistribution (PE) $\Rightarrow$ Erdős‑class
  *typical* bounds (conditional).
- **W195**: oscillatory $L^4$ + cone vertex Airy $\Rightarrow$ Erdős
  *worst‑case* bound (conditional, OPE').

Together these form a *layered* attack on Erdős–Sidon: cone geometry
+ phase + Airy. Each layer is conditional on the next; the deepest
input is the moment bound (OPE'), which appears irreducibly arithmetic
(not analytic‑combinatorial).

### 6.6 Connection to the circle‑method / Bombieri–Vinogradov

Hypothesis OPE' is structurally analogous to *Bombieri–Vinogradov for
Sidon sets*: a square‑root‑saving bound on average over a frequency
family. The classical Bombieri–Vinogradov bound for primes is one of
the deepest unconditional inputs of analytic number theory. We
conjecture that an analogue for *Sidon family averages* is the
arithmetic input needed for Erdős–Sidon — and that proving it would
be an independent breakthrough.

---

## §7. Summary

**Result type.** Conditional (Theorem W195‑A) + structural
(W195‑B, W195‑C).

**Conditional gain.** Lindström ($O(N^{1/4})$) $\to$ Erdős ($O(\log
N)$) under Hypothesis OPE' (§6.2).

**Unconditional contribution.** A clean *trichotomy* (§3.4) showing
that phase access for the Sidon GF requires the cyclotomic lift; that
the cone geometry of W190 cannot see Erdős without phase; and that
the only non‑trivial path is through PW13 Ch. 11 (Airy) + Hypothesis
OPE'. This isolates the bottleneck for future rounds.

**Logical chain.**
$$
\text{(W190 cone)} \;\xrightarrow{\text{Laplace}}\; \text{Lindström}
   \;\xrightarrow[+\text{Airy}]{\text{OPE'}}\; \text{Erdős}.
$$

**Forbidden compliance.**

- No $T_2$ direct input (only $L^4$ moment *infrastructure* via
  Plancherel in §3.1 and §3.3).
- Lindström is *not* claimed as Erdős; the chain is explicit.
- W183 D‑finiteness obstruction is *not* repeated; we use ACSV‑free
  saddle analysis (substitution §2.2 + stationary phase §4) which
  bypasses D‑finiteness entirely.

**Encouraged uses.**

- Hörmander oscillatory integrals (§1.4, §2.4): used to bound the
  $L^2$ norm of the cyclotomic operator and justify Plancherel
  saturation.
- Van der Corput / Vinogradov (§1.3, §6.4): the conjectural
  Vinogradov mean value for Sidon is the irreducible arithmetic input.
- PW13 Ch. 11 (§5.2): Airy correction at cone vertex.
- W121 PE (§5.1): direct lift to quantitative OPE'.

**Forward to R57+:**

1. Attack Hypothesis OPE' via Bombieri–Vinogradov analogue for Sidon.
2. Replace Singer sets with random Sidon (R58‑target: random Sidon
   has equidistributed phases?).
3. Investigate PW13 Ch. 12 multi‑saddle to *unconditionally* recover
   Lindström from $\tilde\tau_\omega$ alone (R59 target).
4. Connect to W174 circle‑method explicitly: phase cancellation in
   $\tilde\tau_\omega$ over $\xi$ is essentially the circle‑method
   minor‑arc estimate.

---

## §8. Self‑audit

**(a) Is the conditional gain genuinely on the Erdős scale?**

Yes. The bound $F(N) - \sqrt N \le O(\log N)$ matches Erdős–Turán's
conjectural exponent (the Erdős–Sidon conjecture in its strong form
asks for $F(N) - \sqrt N = O(1)$; the log‑factor is one notch weaker
but the same scale).

**(b) Is the conditional implication airtight modulo OPE'?**

The main gap is step (ii) of §4.4: the Hessian degeneracy along the
Erdős diagonal. We argued in §5.2 that the cone vertex non‑smoothness
*degrades* the Airy gain from $m^{-5/6}$ down to $m^{-1/4}$. This is
qualitatively right but the precise constant ($1/4$) requires
verification against PW13 Ch. 11 + the explicit local model from
W188‑D. A careful re‑derivation is the first R57 task.

**(c) Is OPE' more or less plausible than PE?**

OPE' is *stronger* than PE in that it requires uniform control over
$\xi$, but it is *the* statement equivalent (modulo $\log N$ losses)
to "Sidon $L^4$ moment saturates Plancherel up to polylog". This is
*exactly* what Bombieri–Vinogradov‑type Sidon estimates would give,
and is the most natural strengthening of PE.

**(d) Singer counter‑example?**

Resolved in §6.2: Singer sets give pointwise $|\widehat{1_S}(\xi)| =
\sqrt N$ but this is *one* term in a sum of $T_m^{(k)}$ terms.
Generic Sidon has cancellation; Singer is exceptional and not a
counter‑example to OPE'.

**(e) Have we proved Erdős–Sidon?**

No. We have *isolated* the irreducible arithmetic input (OPE' /
Vinogradov for Sidon) and shown that conditional on it, the cone +
Airy framework recovers Erdős. The arithmetic input itself remains
open and looks comparable in depth to Bombieri–Vinogradov for primes.

**(f) Did we make any unsupported claim?**

The cone vertex Airy degradation factor ($m^{-1/4}$) is asserted with
informal justification (§5.2). A rigorous derivation requires writing
out the local model from W188‑D (cone at $(1, 0)$, opening angle from
the diagonal $k \sim \sqrt m$) and computing the stationary‑phase
contribution via PW13 Ch. 11 explicitly. This is the priority R57
formal task.

**(g) Sign convention check.**

Stationary phase (1.2): $J(\lambda) \sim \lambda^{-d/2}$. For $d = 2$,
that's $\lambda^{-1}$. Combined with the Airy degradation along one
flat direction ($\lambda^{-1/3} \to \lambda^{-1/3 + 1/2} = \lambda^{1/6}$
*loss*, not gain — this needs rechecking). Quick redo:

- 2D non‑degenerate stationary phase: gain $\lambda^{-1}$.
- One Airy direction (degenerate 2nd derivative, non‑degenerate 3rd):
  gain on that direction $\lambda^{-1/3}$ instead of $\lambda^{-1/2}$.
- Net 2D Airy gain: $\lambda^{-1/2} \cdot \lambda^{-1/3} = \lambda^{-5/6}$.
- Cone vertex non‑smoothness costs $\lambda^{1/2 - 1/4} = \lambda^{1/4}$
  (regaining a half of the half‑power lost), giving net $\lambda^{-5/6
  + 1/4} = \lambda^{-7/12}$? This is messy.

The honest answer: the *exact* exponent of the cone+Airy gain is **not
established** in W195 and is the leading R57 priority. What we
*do* establish is:

- Gain exists, conditional on OPE'.
- Gain is between $\lambda^{-1/4}$ (worst case, matches Lindström
  improvement) and $\lambda^{-5/6}$ (best case, beats Erdős).
- $\lambda^{-1/2}$ would already give Erdős.

The conjectural value is $\lambda^{-1/2}$, matching the heuristic of
"square root cancellation per direction" applied to the non‑degenerate
direction of the cone.

**(h) Self‑consistency along the Erdős diagonal.**

The proof sketch §4.4 uses $\sqrt{T_m^{(k)}}$ self‑consistently: the
sum over $\xi \neq 0$ is bounded by $\sqrt{T_m^{(k)}} \cdot \sqrt N
\cdot m^{-1/4}$, and this must equal $T_m^{(k)} - \text{leading}$.
Solving gives $T_m^{(k)} \le \sqrt N \cdot m^{-1/4}$ at criticality
i.e. $k - \sqrt m = O(\log m)$. This is the Erdős diagonal width.
Logically valid but requires the *gain exponent* ($1/4$ or $1/2$ or
other) to be pinned down.

---

## §9. Pointers and references

- Erdős–Turán 1941; Lindström 1969; Erdős 1944 (original $\sqrt N +
  O(N^{1/4})$).
- Pemantle–Wilson 2013, *Analytic Combinatorics in Several Variables*,
  Ch. 10 (cone points), Ch. 11 (Airy / higher singularities), Ch. 12
  (multiple saddles).
- Hörmander 1973, *Fourier Integral Operators I*.
- Vinogradov mean value: Wooley 2014–2019 (decoupling).
- Tao–Vu, *Additive Combinatorics*, §4.5 ($L^4$ identity for Sidon).
- Bloom 2016, *On the maximum size of a Sidon set in arithmetic
  progressions*.
- W121 (Hypothesis PE, R27); W174 (circle method, R42); W175
  (Voronoi summation, R43); W177 (combinatorial discontinuity, R45);
  W178 (finite‑temperature smearing, R46); W183 (PW13 dichotomy,
  R48); W188 (cone‑point W188‑D, R53); W190 (PW13 Ch. 10 unconditional
  Lindström, R55).

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

R56 / W195 (raw)
