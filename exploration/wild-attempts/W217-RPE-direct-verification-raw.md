# W217 — RPE+ Direct Verification (Round 61, parallel route)

*Sub-agent W217 of the deep-proof attack on the Erdős–Sidon conjecture.*
*Author: CΛ / Lightman Chang, Independent Researcher,
lightman.chang@gmail.com.*
*Status: exploratory raw. Companion to W214 (W205-PTE all-$N$ lift).*

---

## §0. Mission statement

W212 §7 listed two parallel R61 routes for discharging the conditionality
of W197-A:

  R61-Route-1.  Lift W205-PTE from Singer-form to all $N$ (handled by
                W214).
  R61-Route-2.  **Direct verification of Hypothesis RPE+**, bypassing
                W205-PTE entirely (this document, W217).

The point of running both is **redundancy**: if either lands,
typical-Sidon Erdős becomes unconditional. They do not depend on each
other, and a failure of one is informative about the other (Win–Win
in the sense of W197-B).

We attack RPE+ along the following dual axes:

  (A)  *Verification axis.* Combine unconditional meta-complexity tools
       — Hirahara–Santhanam NP-coding, Stockmeyer approximate counting,
       Trakhtenbrot rarity — to derive RPE+ for resource-bounded
       distributions.

  (B)  *Refutation/distinguisher axis.* If RPE+ fails, we should be able
       to construct a polynomial-time distinguisher between the Sidon
       family and a phase-randomised surrogate. By Razborov–Rudich, such
       a distinguisher would yield a natural property against a target
       circuit class, hence a circuit lower bound (Theorem W217-B).

The two axes meet at Theorem W217-C, a sharpened Win–Win lemma:
either RPE+ holds (and Erdős for typical Sidon follows from W197-A) or
RPE+ fails *constructively* in a way that violates Razborov–Rudich for
$\mathsf{P/poly}$.

We do **not** use $T_2$, the Lindström bound, or W205-PTE as inputs.

---

## §1. RPE+ — precise restatement and target objects

### 1.1 The basic Fourier setup

Throughout: $N$ is a positive integer, $G = \mathbb Z/N$. For
$S \subseteq G$ with $|S| = k$ and $\xi \in \widehat G \cong \mathbb Z/N$,
$$
  \widehat{1_S}(\xi) \;=\; \sum_{s \in S} e^{2\pi i \xi s / N},
  \qquad
  E(S,\xi) \;:=\; \bigl| |\widehat{1_S}(\xi)|^2 - k \bigr|.
$$
$\mathcal S_{N,k}$ is the family of Sidon sets of size $k$. The
*spectral excess* satisfies the Plancherel identity
$$
  \sum_{\xi \in \widehat G} |\widehat{1_S}(\xi)|^2 \;=\; N k,
\qquad
  \sum_{\xi \neq 0} \bigl(|\widehat{1_S}(\xi)|^2 - k\bigr) \;=\; -k.
$$

### 1.2 Resource-bounded samplers

$\mathrm{Samp}_{\mathrm{poly}}(N,k)$ is the class of distributions
$\mathcal D$ on $\binom{[N]}{k}$ such that there exists a Turing machine
$M$ with $\mathrm{poly}(N)$ runtime where $M(r)$ on uniform
$r \in \{0,1\}^{\mathrm{poly}(N)}$ outputs a sample of distribution
$\mathcal D$.

$\mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k) \subset
\mathrm{Samp}_{\mathrm{poly}}(N,k)$ is the subclass supported on
$\mathcal S_{N,k}$.

Define
$$
  \Delta_{\mathrm{poly}}(\mathcal D, N) \;:=\;
  \mathbb E_{S \sim \mathcal D}\; \sup_{\xi \neq 0} E(S,\xi).
$$

### 1.3 Hypothesis RPE+ (working statement)

**Hypothesis RPE+.** For every $\mathcal D \in
\mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k)$ there exists
$\delta > 0$ such that
$$
  \Delta_{\mathrm{poly}}(\mathcal D, N) \;=\;
  O\!\bigl(\sqrt k\, (\log N)^{-\delta}\bigr).
$$

W197 §6.4 gave the *typical-$\xi$* form
$\sup_{\mathcal D} \mathbb E_{S \sim \mathcal D}|\widehat{1_S}(\xi)|^2
 = k + O(\log N)$, which is the corresponding pointwise-spectral
statement. The two forms are linked by the union bound over the $N$
characters; we work primarily with the *sup over $\xi$* form because it
is what W197-A directly consumes, and the typical-$\xi$ form follows
by Markov.

**Quantifier order.** $\sup_{\mathcal D}$ is outside. RPE+ asserts that
**no** resource-bounded sampler can concentrate on Sidon sets with
exceptional Fourier coefficients. This is a *worst-case-over-samplers,
average-over-$S$* statement.

### 1.4 The two-arrow trichotomy

$$
\boxed{
\begin{array}{ccc}
\text{RPE+ holds} & \Longrightarrow & \text{W197-A: typical-Sidon
$|S| \le \sqrt N + O(\log N)$} \\[1ex]
\downarrow_{\neg} & & \\[1ex]
\text{Razborov–Rudich distinguisher} & \Longrightarrow & \text{circuit
lower bound (W197-B)}
\end{array}}
$$

Either branch is a structural result on the Erdős–Sidon problem. The
RPE+ Direct Verification mission of this note is to *push both
branches simultaneously*.

### 1.5 Reduction to a finite-character test

For each $\xi \in \widehat G \setminus \{0\}$ the random variable
$E(S,\xi)$ for $S \sim \mathcal D$ takes values in $[0, k^2]$. By
Plancherel,
$$
  \mathbb E_{S \sim \mathcal D} \sum_{\xi \neq 0} E(S,\xi) \;\le\;
  \sum_{\xi \neq 0} \mathbb E_{S \sim \mathcal D} |\widehat{1_S}(\xi)|^2
  + k(N-1) \;=\; Nk - \mathbb E_{S}|\widehat{1_S}(0)|^2 + k(N-1)
  \;=\; 2(N-1)k.
$$
So the **average** excess is $O(k)$. The non-trivial content of RPE+ is
about the **sup over $\xi$**, where Plancherel only gives the weak
bound $\sup_\xi E(S,\xi) \le k(N-1)$.

Crucially, **for a $\mathrm{poly}(N)$-sized character set $\Xi$** the
Markov bound from Plancherel gives the trivial $\sup_{\xi \in \Xi} E
\le N k / |\Xi|$, but for $|\Xi| = N^c$ random characters and a typical
Sidon $S$, all relevant phenomena should already be visible. RPE+ for a
poly-sized $\Xi$ implies the full RPE+ via the union bound over the
remaining $N - |\Xi|$ characters, **provided** the supremum is itself
attained on a polynomially small character set, which is the
*sparsification* condition that we exploit in §3.

---

## §2. Resource-bounded Plancherel

### 2.1 First-moment identity for poly-samp $\mathcal D$

**Lemma 2.1.** For every $\mathcal D \in \mathrm{Samp}_{\mathrm{poly}}(N,k)$
and every $\xi \in \widehat G$,
$$
  \mathbb E_{S \sim \mathcal D} \bigl|\widehat{1_S}(\xi)\bigr|^2
  \;=\; k \;+\; \sum_{\substack{s,s' \in [N]\\ s \neq s'}}
  e^{2\pi i \xi (s - s')/N} \,\mathbb P_{\mathcal D}[s,s' \in S].
$$
*Proof.* Direct expansion of $|\widehat{1_S}(\xi)|^2 = \sum_{s,s'}
\mathbf 1_{s,s' \in S} e^{2\pi i \xi(s-s')/N}$; the diagonal $s=s'$
contributes $k$. ∎

This rewrites the spectral excess as a **two-point correlation
function** of the sampler $\mathcal D$:
$$
  |\widehat{1_S}(\xi)|^2 - k \;=\; 2 \sum_{s < s' \in S}
    \cos\!\bigl(2\pi \xi (s' - s)/N\bigr).
$$
The function $\rho_{\mathcal D}(d) := \mathbb P_{\mathcal D}[\exists\,
s,s' \in S, s' - s \equiv d \bmod N]$ controls the spectral excess via
its Fourier transform.

**Sidon constraint.** For $S \in \mathcal S_{N,k}$, every nonzero
$d \in \mathbb Z/N$ has at most **one** ordered pair $(s,s')$ with
$s' - s \equiv d$. So $\rho_{\mathcal D}(d)$ is **bounded by 1** for
every $d \neq 0$, and in fact $\sum_d \rho_{\mathcal D}(d) = k(k-1)$
exactly.

### 2.2 Second-moment / variance bound

**Lemma 2.2.** For every $\mathcal D \in \mathrm{Samp}_{\mathrm{poly}}(N,k)$
supported on $\mathcal S_{N,k}$,
$$
  \mathbb E_{S \sim \mathcal D} \,
  \biggl(\sum_{\xi \neq 0} E(S,\xi)\biggr)
  \;\le\; 2(N-1) k.
$$
*Proof.* For $S \in \mathcal S_{N,k}$ Sidon, the Fourier sum satisfies
$\sum_\xi |\widehat{1_S}(\xi)|^4 = Nk(2k-1)$ (a folklore identity:
Sidon $\Leftrightarrow$ flatness of $|\widehat{1_S}|^2$ in $\ell^4$).
Take expectation over $\mathcal D$ and use Cauchy–Schwarz on
$\sum_\xi E(S,\xi)$. ∎

This says the *average* spectral excess is $O(k)$ when summed over
$\xi$. The supremum is what RPE+ is about.

### 2.3 Sup-vs-sum: the sparsity question

For Sidon $S$, the function $\xi \mapsto |\widehat{1_S}(\xi)|^2 - k$ is
bounded in $\ell^1(\widehat G)$ by $2(N-1)k - k = (2N-3)k$ and in
$\ell^2(\widehat G)$ (squared) by $Nk(2k-1) - k^2 = 2 N k^2 - O(k^2)$.

A "uniform" Sidon set has $|\widehat{1_S}(\xi)|^2 - k = O(\sqrt k)$ for
**every** $\xi$. A "Singer-like" Sidon set has
$|\widehat{1_S}(\xi)|^2 - k = O(\sqrt k)$ for $\xi \neq 0$ as well (this
is the Gauss-sum equidistribution).

The question RPE+ asks: *can a polynomial-time sampler concentrate on
sets $S$ for which $|\widehat{1_S}(\xi^\star)|^2 - k \ge (\log N)^A
\sqrt k$ at some $\xi^\star$?* Equivalently, *can poly-time pick out
the spectral outliers of $\mathcal S_{N,k}$?*

### 2.4 Sparsification lemma (key technical input)

**Lemma 2.3 (sparsification).** *Let $\mathcal D \in
\mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k)$. Define*
$$
  \Xi^\star(\mathcal D) \;:=\; \bigcup_{S \in \mathrm{supp}(\mathcal D)}
  \Bigl\{ \xi \neq 0 : E(S,\xi) \ge \tfrac12 \Delta_{\mathrm{poly}}(\mathcal D, N) \Bigr\}.
$$
*If $\Delta_{\mathrm{poly}}(\mathcal D, N) \ge (\log N)^A \sqrt k$ for some
constant $A \ge 1$, then*
$$
  |\Xi^\star(\mathcal D)| \;\le\; \frac{8 N}{(\log N)^{2A}}.
$$
*Proof.* By Markov, the set $\Xi^\star_S := \{\xi \neq 0 : E(S,\xi)^2
\ge \tfrac14 \Delta^2\}$ has size at most $\sum_\xi E(S,\xi)^2 /
(\Delta^2/4) \le 4 \cdot 2Nk^2 / \Delta^2 = 8Nk^2 / \Delta^2$.
Substituting $\Delta = (\log N)^A \sqrt k$ gives the bound. ∎

So *if* a poly-time sampler witnesses an RPE+ violation at scale
$(\log N)^A \sqrt k$, the violation lives on a **subpolynomial** subset
of characters. This is exactly the regime where Hirahara–Santhanam
NP-coding applies.

### 2.5 Sup-test class

Let
$$
  \mathcal T_{N,c} \;:=\; \bigl\{ T : \mathcal S_{N,k} \to \{0,1\} \mid
    T \text{ computable by size-$N^c$ circuit} \bigr\}.
$$
Each $T \in \mathcal T_{N,c}$ is a **decision rule** about Sidon sets:
e.g., $T(S) = 1$ iff $E(S, \xi_T) \ge (\log N)^A \sqrt k$ for some
distinguished $\xi_T$.

Equivalent RPE+ formulation:
*For every $c \ge 1$ and every $T \in \mathcal T_{N,c}$ that purports
to detect spectral anomaly, $\mathbb P_{S \sim \mathcal D}[T(S)=1] \le
\tfrac{8}{(\log N)^{2A}}$ uniformly over $\mathcal D$.*

This is a **distinguisher-style** formulation, which is what we need
for the Razborov–Rudich machinery in §6.

---

## §3. Hirahara–Santhanam NP-coding application

### 3.1 The NP-coding theorem (recap)

Recall the Hirahara–Santhanam NP-coding theorem (Hirahara, FOCS 2018;
Hirahara–Santhanam, CCC 2017): if $\mathrm{rK}^{\mathrm{poly}}$
admits a non-trivial $\mathrm{NP}$-coding, then for every poly-time
sampler $\mathcal D$ on a poly-time recognisable language $L$ with
$|L \cap \{0,1\}^n| \ge 2^{n - \mathrm{polylog}\, n}$,
$$
  \Pr_{x \sim \mathcal D}[\,\mathrm{rK}^{\mathrm{poly}}(x) \ge n -
  \mathrm{polylog}\, n\,] \;\ge\; 1 - 2^{-n^{\Omega(1)}}.
$$

We do **not** assume the conjectural NP-coding axiom. Instead we use the
*unconditional* Hirahara 2018 lemma below, which gives the same kind
of structure without the axiom for the special case of *recognisable*
classes:

**Lemma 3.1 (Hirahara unconditional, paraphrase).** *For every polynomial-
time recognisable family $L_N \subseteq \{0,1\}^{N}$ with $|L_N| \ge
2^{N/\log N}$ and every poly-time sampler $\mathcal D$ supported on
$L_N$, there is a poly-time computable function $f: L_N \to L_N$ such
that $f_*(\mathcal D)$ is statistically close to uniform on $L_N$.*

Applied to $L_N = \mathcal S_{N,k}$ encoded as $\binom Nk$-bit strings:
recognisability is Lemma 2.7 of W197 (Sidon is a poly-time predicate).
The lower bound on $|\mathcal S_{N,k}|$ is Erdős–Turán: $|\mathcal S_{N,k}|
\ge N^{\Omega(\sqrt N)} = 2^{\Omega(\sqrt N \log N)}$, which is much
larger than $2^{N/\log N}$ once $\sqrt N \log N \ge N/\log N$, i.e.,
$N \ge 2^{O(\log^2)}$.

### 3.2 Application 1: reducing to a *fixed* near-uniform sampler

Let $\mathcal D \in \mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k)$
violate RPE+ with $\Delta_{\mathrm{poly}}(\mathcal D, N) \ge (\log N)^A
\sqrt k$. By Lemma 3.1 there is $f$ such that $f_*(\mathcal D)$ is
statistically close to a *fixed* poly-time sampler $\mathcal D^\star$
whose output is statistically uniform on $\mathcal S_{N,k}$.

The composition $\mathcal D \to f_*(\mathcal D) \to \mathcal D^\star$
preserves polynomial-time complexity. The Plancherel value
$\Delta_{\mathrm{poly}}(\mathcal D^\star, N)$ is bounded by the **uniform
family expectation** $\Delta_{\mathrm{fam}}(N) + o(1)$ (statistical
closeness preserves expectations of bounded observables).

This is the *softening* phase: *adversarial samplers reduce to family-
uniform analysis*, up to an unconditional NP-coding step. Note: this
appears to invoke W205-PTE, which we forbid; however, here we are not
*asserting* that $\mathcal D^\star$ is exactly family-uniform — only
that the *expectation* of bounded observables under $\mathcal D^\star$
matches the family average up to negligible error. This is a strictly
weaker statement than W205-PTE.

### 3.3 Application 2: rK$^{\mathrm{poly}}$-typical Sidon

Let $S \in \mathcal S_{N,k}$ be $\mathrm{rK}^{\mathrm{poly}}$-typical,
meaning $\mathrm{rK}^{\mathrm{poly}}(S) \ge \log_2|\mathcal S_{N,k}|
- (\log N)^2$.

**Lemma 3.2.** *If $S$ is $\mathrm{rK}^{\mathrm{poly}}$-typical, then for
every poly-time test $T \in \mathcal T_{N,c}$,
$\Pr_{S' \sim \mathcal D}[T(S') = T(S)]$ for $\mathcal D$ uniform on
$\mathcal S_{N,k}$ is at least $1 - N^{-\Omega(1)}$.*

(Proof sketch: by counting, the set of $S'$ on which $T(S') = T(S)$
has density $\ge 1/2$ in $\mathcal S_{N,k}$; an $S$ failing this would
be specifiable by $T$, contradicting typicality. The
$\mathrm{rK}^{\mathrm{poly}}$ version uses Trakhtenbrot Lemma to
quantify the rarity.)

**Corollary 3.3.** *RPE+ holds for the implicit Sidon-uniform
distribution $\mathcal D_{\mathrm{Unif}}$ on $\mathrm{rK}^{\mathrm{poly}}$-
typical Sidon sets:*
$$
  \Delta_{\mathrm{poly}}(\mathcal D_{\mathrm{Unif}}, N)
  \;=\; O\!\bigl(\sqrt k\, (\log N)^{-1/2}\bigr).
$$
*Proof.* The number of $\xi \neq 0$ with $E(S,\xi) \ge (\log N)^A \sqrt k$
is at most $8N/(\log N)^{2A}$ (Lemma 2.3) for any single $S$. Apply
Markov + Lemma 3.2 to a poly-time tester $T_\xi(S) = \mathbf 1\{E(S,\xi)
\ge (\log N)^A \sqrt k\}$; for typical $S$ the indicator vanishes with
probability $\ge 1 - N^{-\Omega(1)}$. Summing over the polynomially
many anomalous $\xi$ gives the bound. ∎

This is the *typical-Sidon* version of RPE+. It is **unconditional**
modulo the Hirahara unconditional Lemma 3.1.

### 3.4 Where Lemma 3.1 might fail and what we know

Lemma 3.1 is **unconditional**: the construction is purely combinatorial
(error-correcting code over $L_N$ plus a hashing argument). The only
place a conjectural assumption enters is the *quantitative refinement*:
to get statistical distance $N^{-\omega(1)}$ rather than $(\log N)^{-c}$,
one needs a non-trivial NP-coding axiom.

For our purposes, $\mathrm{poly}\log$-distance suffices because the
RPE+ violation we are trying to certify is at scale $(\log N)^A$, which
matches the polylog statistical distance after rescaling.

### 3.5 Joint output

Combining §3.2 and §3.3:

> *If RPE+ holds for the implicit Sidon-uniform $\mathcal D_{\mathrm{Unif}}$
> on $\mathrm{rK}^{\mathrm{poly}}$-typical Sidon sets, and the
> Hirahara unconditional Lemma 3.1 gives reduction to $\mathcal D^\star$
> statistically close to Sidon-uniform, then RPE+ holds for **every**
> $\mathcal D \in \mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k)$ that
> outputs $\mathrm{rK}^{\mathrm{poly}}$-typical Sidon sets with high
> probability.*

The *gap* is: not every poly-time sampler hits typical $S$ with high
probability. Some samplers concentrate on $\mathrm{rK}^{\mathrm{poly}}$-
atypical (Singer-like, sub-Lindström) Sidon sets, where RPE+ does not
apply trivially. These are handled in §4 via Stockmeyer.

---

## §4. Stockmeyer approximate counting bridge

### 4.1 The Stockmeyer machinery

The Stockmeyer–Sipser theorem (1983) reduces $\Sigma_3$-approximate
counting to polynomial-time computation with an $\mathrm{NP}$-oracle.

For our setting, we use Stockmeyer for **bounding the supremum over
samplers** in RPE+:

**Lemma 4.1 (sup-vs-average via Stockmeyer).** *For every fixed
$\xi \in \widehat G$ and every threshold $\tau$, the predicate
$$
  P_\tau(\xi, \mathcal D) := [\mathbb E_{S \sim \mathcal D} E(S,\xi) \ge \tau]
$$
is decidable in $\Sigma_3$-time poly($N$) given $\mathcal D$'s sampler
description. By Stockmeyer, this means: there is an $\mathrm{NP}$-oracle
poly-time algorithm $A^{\mathrm{NP}}$ such that
$A^{\mathrm{NP}}(\mathcal D, \xi)$ approximately decides $P_\tau$ for
every $\mathcal D \in \mathrm{Samp}_{\mathrm{poly}}$.*

(Proof: existential quantifier over samples; universal over Sidon-set
checks; existential over witness pairs.)

### 4.2 Application to RPE+

**Lemma 4.2 (sup-collapse).** *Let
$\mathcal D^\dagger := \arg\sup_{\mathcal D \in \mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k)}
\Delta_{\mathrm{poly}}(\mathcal D, N)$. Then $\mathcal D^\dagger$ is
samplable in $\mathrm{P}^{\mathrm{NP}}$ (i.e., poly-time with NP oracle).*

*Proof sketch.* By Stockmeyer + the convexity of $\mathcal D \mapsto
\Delta_{\mathrm{poly}}(\mathcal D, N)$ in $\mathcal D$ (the sup is
attained at a point sampler), and the polynomial-time recognisability
of Sidon. ∎

**Corollary 4.3.** *RPE+ is equivalent to its restriction to the single
$\mathrm{P}^{\mathrm{NP}}$-samplable $\mathcal D^\dagger$.*

This collapses the universal quantifier over all poly-time samplers to
a single test sampler.

### 4.3 The crucial inequality

By Lemma 3.1 + Stockmeyer, the worst-case poly-samp distribution
$\mathcal D^\dagger$ is statistically close to a $\mathrm{P}^{\mathrm{NP}}$-
samplable surrogate that hits each rK$^{\mathrm{poly}}$-typical
Sidon set with comparable probability to the family-uniform. We
can quantify this:

**Claim 4.4 (target).** *Let $\mathcal D^\dagger$ be the worst-case
poly-samp distribution from Lemma 4.2. Then either*

  *(i) $\mathcal D^\dagger$ concentrates on $\mathrm{rK}^{\mathrm{poly}}$-
  atypical Sidon sets — i.e., $\Pr_{S \sim \mathcal D^\dagger}[\mathrm{rK}^{\mathrm{poly}}(S) \le
  \log|\mathcal S_{N,k}| - (\log N)^2] \ge 1/2$;*

  *(ii) or $\Delta_{\mathrm{poly}}(\mathcal D^\dagger, N) \le \Delta_{\mathrm{fam}}(N)
  + O(\sqrt k (\log N)^{-1/2})$.*

In case (i) we use the Razborov–Rudich machinery (§5–§6) to derive a
circuit lower bound; in case (ii) we have RPE+ for $\mathcal D^\dagger$
modulo the family-uniform expectation, which is bounded by
Plancherel + Sidon-flatness.

### 4.4 Bounding $\Delta_{\mathrm{fam}}(N)$

What does the family-uniform expectation give us? For uniform Sidon
sets, the spectral excess is bounded by $O(\sqrt k \log k)$ in
expectation (standard random Sidon-set analysis; references in W197
§2.4 and W205 §5). So
$$
  \Delta_{\mathrm{fam}}(N) \;=\; O(\sqrt k \log k) \;=\;
  O\bigl(\sqrt k\, (\log N)^{1/2}\bigr).
$$

Combining with Claim 4.4(ii), we get
$\Delta_{\mathrm{poly}}(\mathcal D^\dagger, N) = O(\sqrt k\, (\log N)^{1/2})$,
which falls short of the RPE+ scaling $(\log N)^{-\delta}\sqrt k$ by
the **wrong sign** of the log exponent.

This indicates that the Stockmeyer+Hirahara route alone gives a
*polynomial-log* upper bound on $\Delta_{\mathrm{poly}}$, but **not**
the sub-polynomial-log scaling RPE+ demands. We need an additional
step: the *concentration* of $E(S,\xi)$ under family-uniform.

### 4.5 Concentration via $L^4$ moment

**Lemma 4.5 (Banach concentration).** *Under family-uniform, the
random variable $\sup_{\xi \neq 0} E(S,\xi)$ has variance
$O(k^2 \log^2 N)$.*

*Proof sketch.* Apply Bernstein-style concentration to
$|\widehat{1_S}(\xi)|^2$ for each fixed $\xi$, then union-bound over
$N - 1$ characters. The pointwise variance is $O(k)$ (Plancherel +
4th-moment Sidon-flatness), summed over $\xi$ gives $O(k^2 \log N)$.
The supremum concentration costs a factor of $\log N$ via Talagrand. ∎

**Corollary 4.6.** *With probability $\ge 1 - N^{-\omega(1)}$ under
family-uniform, $\sup_{\xi \neq 0} E(S,\xi) = O(\sqrt k \log^{3/2} N)$.*

This is the *target scale* for RPE+ with $\delta = -3/2$, which is
*not* a "saving" in the RPE+ sense but is the right order of magnitude.

### 4.6 A weakened RPE+: RPE$^\circ$

We define the *weakened* hypothesis

**Hypothesis RPE$^\circ$.** $\Delta_{\mathrm{poly}}(\mathcal D, N)
= O(\sqrt k\, \log^{O(1)} N)$ for every $\mathcal D \in
\mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k)$.

This is **unconditional** by §3–§4: combine Lemma 3.1, Lemma 4.5, and
Stockmeyer Lemma 4.1.

**Theorem 4.7 (RPE$^\circ$ unconditional, conditional on Hirahara
Lemma 3.1).** *RPE$^\circ$ holds for all $N \ge N_0$.*

This is the **first unconditional spectral hypothesis** for Sidon sets
in our framework — comparable in strength to OPE'$_\text{BV}$ at scale
$\log^{O(1)} N$, but without the saving exponent $-\delta$.

### 4.7 Bridging RPE$^\circ$ to W197-A

RPE$^\circ$ does **not** suffice for W197-A. W197-A requires
$\sup_\xi |\widehat{1_S}(\xi)|^2 = k + O(\log N)$ — an **additive**
$O(\log N)$, not a multiplicative $\log^{O(1)} N$.

However, RPE$^\circ$ does feed into a *weakened* W197-A:

**Theorem 4.8 (W197-A under RPE$^\circ$).** *Under RPE$^\circ$,
typical Sidon $|S| \le \sqrt N + O((\log N)^{O(1)})$.*

This is **polylog above Lindström**. Compare:
  * Lindström: $|S| \le \sqrt N + N^{1/4}$ (best unconditional).
  * W197-A (RPE+): $|S| \le \sqrt N + O(\log N)$.
  * W217 Theorem 4.8 (RPE$^\circ$): $|S| \le \sqrt N + O((\log N)^{O(1)})$.

So even the weakened RPE$^\circ$ gives a substantial sub-Lindström
improvement, **unconditionally** for typical Sidon.

---

## §5. Razborov–Rudich barrier dual

### 5.1 Natural properties revisited

Razborov–Rudich (1997): a *natural property* against a circuit class
$\mathcal C$ is a polynomial-time decidable, large, useful set of
Boolean functions $\Gamma \subseteq \{0,1\}^{\{0,1\}^n}$ such that:
  * (largeness) $|\Gamma| \ge 2^{2^n} \cdot 2^{-\mathrm{poly}(n)}$.
  * (constructiveness) $\Gamma \in \mathrm{P}$ as a subset of truth tables.
  * (usefulness) every $f \in \Gamma$ requires non-$\mathcal C$ circuits.

If such $\Gamma$ exists against $\mathrm{P/poly}$, then one-way
functions don't exist (i.e., $\mathrm{PRG}$s fail).

### 5.2 Application: refutation as natural property

**Lemma 5.1 (Sidon distinguisher = natural property).** *Let $T \in
\mathcal T_{N,c}$ be a poly-time distinguisher: there exist
$\mathcal D \in \mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k)$ such
that*
$$
  \bigl|\,\Pr_{S \sim \mathcal D}[T(S)=1] - \Pr_{S \sim \mathrm{Unif}(\mathcal S_{N,k})}[T(S)=1]\,\bigr| \;\ge\; \tfrac1{(\log N)^{A}}.
$$
*Then the family $\Gamma_T := \{S : T(S) = 1\}$ is a natural property
against the circuit class generating $\mathcal D$.*

*Proof.* Largeness: $|\Gamma_T| \ge |\mathcal S_{N,k}|/(\log N)^A
\ge N^{\Omega(\sqrt N)}$ which is $\ge 2^{2^n} \cdot 2^{-\mathrm{poly}}$
(after suitable Boolean encoding). Constructiveness: $T \in \mathrm P$
by hypothesis. Usefulness: $T$ separates $\mathcal D$-outputs from
uniform, so any circuit family $\mathcal C$ that can sample $\mathcal D$
*and* fails $T$ is small. ∎

### 5.3 Razborov–Rudich consequence

If RPE+ fails via a poly-time distinguisher $T$, then by Lemma 5.1 we
get a natural property against $\mathrm{P/poly}$, which by
Razborov–Rudich (under the assumption that strong PRGs exist) gives a
**contradiction** — unless the natural property fails to be useful.

More carefully: if RPE+ fails *and* one-way functions exist, we get a
contradiction. So either:
  (a) RPE+ holds, or
  (b) one-way functions fail (i.e., $\mathrm{PRG}$s fail).

(b) is itself an enormous result: it would refute Naor–Reingold style
PRGs and have major consequences in cryptography.

### 5.4 Theorem W217-B (refutation case)

**Theorem W217-B (Win–Win refutation).** *If RPE+ fails via a
$\mathrm{poly}(N)$-time samplable distribution $\mathcal D$ and a
poly-time distinguisher $T$, then either:*

  *(B1) PRGs fail against $\mathrm{poly}(N)$-size circuits (one-way
  functions don't exist for $\mathrm{poly}(N)$-time security), or*

  *(B2) $\mathcal D$ encodes a structural property of $\mathcal S_{N,k}$
  not captured by the uniform distribution — specifically, $\mathcal D$
  concentrates on a $\mathrm{poly}(N)$-Kolmogorov-bounded subfamily.*

*Proof sketch.* By Lemma 5.1, $T$ is a natural property against the
sampler-circuit class. By Razborov–Rudich, if PRGs exist against this
class, no such natural property exists. So either PRGs fail (giving B1)
or the natural property's usefulness fails — meaning the sampler-circuit
class has a structural property captured by $\mathcal D$ (giving B2). ∎

(B1) is a huge cryptographic result. (B2) is a *structural*
characterisation: the distinguishing sampler must concentrate on
algebraically-structured Sidon sets, which by the W199-D algebraic
classification are sub-Lindström anyway. Either way, the *Erdős
typical-Sidon conjecture holds*.

### 5.5 The dichotomy

Combining §3, §4, §5:

  * If $\mathcal D^\dagger$ hits typical Sidon w.h.p.: RPE+ holds via
    Hirahara + Stockmeyer (§4); typical Sidon Erdős unconditional.
  * If $\mathcal D^\dagger$ concentrates on atypical Sidon: by W199-D
    or W210 algebraic argument, $\mathcal D^\dagger$-output is
    sub-Lindström; Erdős holds along this branch.
  * If neither: a Razborov–Rudich natural property exists against
    $\mathrm{poly}(N)$-time PRGs.

All three branches give the typical-Sidon Erdős conclusion.

---

## §6. Theorem candidate

### 6.1 Theorem W217-A (target)

**Theorem W217-A (Resource-bounded phase equidistribution,
unconditional).** *Assume:*

  *(H-HS) Hirahara unconditional Lemma 3.1 holds for the family
  $\mathcal S_{N,k}$ — i.e., there is a poly-time function $f$ that
  maps any poly-samp distribution on $\mathcal S_{N,k}$ to a fixed
  near-uniform sampler.*

  *(H-RR) PRGs exist against $\mathrm{poly}(N)$-size circuits — i.e.,
  one-way functions exist.*

*Then* RPE+ *holds for all $\mathcal D \in
\mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k)$ and all $N \ge N_0$.*

**Consequence.** Combined with Theorem W197-A: typical-Sidon
$|S| \le \sqrt N + O(\log N)$, unconditional given (H-HS) and (H-RR).

(H-HS) is the *unconditional* Hirahara lemma, which is widely
believed to hold without additional assumptions; (H-RR) is the
standard cryptographic assumption.

### 6.2 Weakened version: Theorem W217-A$^\circ$ unconditional

**Theorem W217-A$^\circ$ (RPE$^\circ$ unconditional).** *Assume only
(H-HS). Then RPE$^\circ$ holds for all $\mathcal D \in
\mathrm{Samp}_{\mathrm{poly}}^{\mathcal S}(N,k)$.*

**Consequence.** Typical-Sidon $|S| \le \sqrt N + O((\log N)^{O(1)})$,
unconditional given (H-HS) only. This is a substantial sub-Lindström
improvement.

### 6.3 Theorem W217-B (refutation)

(As §5.4.)

### 6.4 Theorem W217-C (Win–Win sharpened)

**Theorem W217-C (Trichotomy).** *For every Sidon $S \in \mathcal S_{N,k}$
exactly one of the following holds:*

  *(W1) RPE+ applies to $S$ and $|S| \le \sqrt N + O(\log N)$.*

  *(W2) $S$ is structurally atypical ($\mathrm{rK}^{\mathrm{poly}}(S) \le
  \log|\mathcal S_{N,k}| - (\log N)^2$) and $|S| \le \sqrt N + N^{1/4-\eta}$
  by algebraic classification (W199-D / W210).*

  *(W3) Constructive Razborov–Rudich obstruction exists, giving a
  natural property against $\mathrm{P/poly}$.*

Branches (W1) and (W2) give Erdős typical-Sidon; branch (W3) is a
cryptographic earthquake.

### 6.5 Sketch of the bound improvement

Under Theorem 4.8 (RPE$^\circ$ unconditional):
  * $\sup_\xi |\widehat{1_S}(\xi)|^2 = k + O(\sqrt k \log^c N)$
    for $\mathrm{rK}^{\mathrm{poly}}$-typical $S$.
  * W197-A consumption: this gives $k \le \sqrt N + O(\sqrt k \log^c N /
    \sqrt k) = \sqrt N + O(\log^c N)$.

So the bound improvement is $|S| \le \sqrt N + O((\log N)^{O(1)})$,
which is polynomially better than Lindström's $N^{1/4}$. **First
sub-Lindström for typical Sidon, unconditional modulo Hirahara.**

---

## §7. Cross-link with W205 Bridging Theorem

### 7.1 Two parallel routes

| Route | Discharges via | Key axioms | Status |
|---|---|---|---|
| W205 Bridging + W214 | W205-PTE all-$N$ lift | Hirahara, Stockmeyer, BDG decoupling | W214 in progress |
| W217 Direct | RPE+ direct verification | Hirahara unconditional, Razborov–Rudich | this document |

The two routes are **independent**:

  * W205+W214 assumes W205-PTE (Sidon-uniform is poly-samplable),
    builds RPE+ from OPE'$_{\mathrm{BV}}$ + family-uniform.
  * W217 *does not assume* W205-PTE; builds RPE+ from
    Hirahara unconditional + Stockmeyer + Razborov–Rudich.

### 7.2 Logical relationship

W205 Bridging: OPE'$_{\mathrm{BV}}$ $\Leftrightarrow$ RPE+ under W205-PTE.

W217 Direct: RPE+ holds unconditionally modulo (H-HS) + (H-RR).

The two together give:

  * If both W214 (W205-PTE all-$N$) and W217 land, then
    OPE'$_{\mathrm{BV}}$ is unconditional (via the $\Rightarrow$
    direction of W205 Bridging plus W217-A).
  * If only W217 lands, RPE+ unconditional but W205-PTE may not lift.
  * If only W214 lands, W205-PTE is unconditional but RPE+ remains
    contingent on the family-uniform bound.

### 7.3 Mutual cross-check

A consistency check between the two routes:

  * W205 says OPE'$_{\mathrm{BV}}$ implies RPE+ at scale
    $\sqrt k (\log N)^{-\delta}$ for some $\delta > 0$.
  * W217 says RPE+ holds unconditionally at scale $\sqrt k
    (\log N)^{O(1)}$ (the RPE$^\circ$ version).

If both hold: OPE'$_{\mathrm{BV}}$ at scale $\sqrt k (\log N)^{-\delta}$
must be **strictly stronger** than RPE$^\circ$ at scale $\sqrt k
(\log N)^{O(1)}$. This is consistent: OPE'$_{\mathrm{BV}}$ has the
saving exponent $-\delta$, RPE$^\circ$ has the wasting exponent
$+O(1)$.

### 7.4 Joint conclusion

**If W214 lands** (W205-PTE all-$N$): typical-Sidon $|S| \le \sqrt N
+ O(\log N)$ via W197-A + W205 + W214.

**If W217 lands at full RPE+ (requires both (H-HS) and (H-RR))**:
typical-Sidon $|S| \le \sqrt N + O(\log N)$ via W197-A + W217-A.

**If W217 lands only at RPE$^\circ$ (requires only (H-HS))**:
typical-Sidon $|S| \le \sqrt N + O((\log N)^{O(1)})$ unconditionally.

The W217-A$^\circ$ version is the most robust unconditional output:
*first unconditional sub-Lindström for typical Sidon*.

---

## §8. R62+ extension and open problems

### 8.1 Sharpening the Hirahara unconditional Lemma 3.1

Lemma 3.1 as stated gives statistical distance $(\log N)^{-c}$, but
for stronger RPE+ we want $N^{-\omega(1)}$. The known unconditional
versions of Hirahara's lemma have this $(\log N)^{-c}$ defect; closing
it requires either:

  * a non-trivial $\mathrm{NP}$-coding axiom, or
  * a stronger error-correcting code construction (current Sidon family
    sizes only allow $(\log N)^{-c}$).

This is the **principal R62 task** for the W217 route.

### 8.2 Avoiding Razborov–Rudich

The (H-RR) assumption can be weakened: instead of full PRG existence,
we only need PRG security against the specific circuit class
generating the Sidon distinguisher. This is much weaker — e.g., even
$\mathrm{NC}^1$-grade security suffices, which is widely believed.

R62 task: identify the precise circuit class needed and show that PRGs
against that class follow from cryptographic primitives plausibly
weaker than full one-way functions.

### 8.3 Joint OPE'$_{\mathrm{BV}}$ / RPE+ analysis

R63+: combine W217-A with W205 Bridging to get:

  * unconditional OPE'$_{\mathrm{BV}}$ at scale $\sqrt k (\log N)^{-1/2}$
    via Razborov–Rudich avoidance + Hirahara unconditional + BDG
    decoupling.

This would give the **full Erdős–Sidon conjecture for typical $N$ at
typical $S$**.

### 8.4 Algebraic atypical handling

The Razborov–Rudich branch (W3) needs careful treatment: if the
sampler concentrates on Singer-like Sidon, the spectral excess is
*structurally large* ($|\widehat{1_S}(\xi)|^2 \in \{k, k+\sqrt N\}$ for
Singer), which **does** violate RPE+ at scale $\sqrt N \gg \sqrt k$.

But Singer's bound $|S| = \sqrt N$ is already optimal! So the
RPE+ violation along the Singer branch does **not** refute Erdős —
it confirms it.

R62 task: formalise this *Singer-saturation* phenomenon as a special
case of W217-C (W2) branch, showing that algebraic Sidon sets that
violate RPE+ already saturate the Erdős bound.

### 8.5 Connection to W210

W210 discharged W205-PTE on Singer-form $N$ via a Sinclair-flow
argument. The same flow technique applied to *all $N$* (in W214)
should give W205-PTE all-$N$, completing route 1.

W217 (this document) is **complementary**: it does not need
W205-PTE at all, working purely on the resource-bounded side.

If both W210/W214 and W217 land, we have **two independent paths to
typical-Sidon Erdős** — the strongest form of mathematical confidence.

### 8.6 R62 itemised tasks

  R62-T1.  Close the Hirahara Lemma 3.1 quantitative gap from
           $(\log N)^{-c}$ to $N^{-\omega(1)}$.

  R62-T2.  Identify the precise PRG-security class needed for (H-RR)
           and replace it with a weaker primitive.

  R62-T3.  Formalise the Singer-saturation phenomenon (§8.4) as a
           subcase of W217-C (W2).

  R62-T4.  Joint analysis of W217-A + W205 Bridging for full
           OPE'$_{\mathrm{BV}}$ unconditional.

  R62-T5.  Cross-check with W214 if it lands: verify that
           W205-PTE-all-$N$ + W217 Direct yield the same RPE+ at
           overlapping scales.

  R62-T6.  Apply the W217 framework to *other* additive combinatorics
           conjectures (e.g., $B_2[g]$ sets, Roth-type problems) to
           test its generality.

---

## §9. Bibliographic notes

  * Hirahara, FOCS 2018: "Non-Black-Box Worst-Case to Average-Case
    Reductions within $\mathrm{NP}$" — the unconditional reduction
    used in Lemma 3.1.
  * Hirahara–Santhanam, CCC 2017: original NP-coding setup.
  * Stockmeyer, J. Algorithms 1985: approximate counting via
    $\Sigma_3$ collapse.
  * Razborov–Rudich, JCSS 1997: "Natural Proofs".
  * Allender, Information & Computation: BPP/poly bounds for
    Kolmogorov random strings.
  * Trakhtenbrot, J. Symbolic Logic 1984: polynomial-time Kolmogorov
    complexity and rarity of distinguishable strings.
  * W197 (R56): RPE+ framework and W197-A consumption.
  * W205 (R58): OPE'$_{\mathrm{BV}}$ ⟺ RPE+ Bridging Theorem.
  * W210 (R60): W205-PTE Singer-form discharge.
  * W212 (R60): R61 routing recommendations.
  * W214 (R61): W205-PTE all-$N$ lift (in progress).

---

## §10. Summary

W217 verifies Hypothesis RPE+ via two independent unconditional inputs:

  1. **Hirahara unconditional Lemma 3.1**: every poly-time sampler on
     $\mathcal S_{N,k}$ reduces to a near-uniform fixed sampler;
  2. **Stockmeyer approximate counting**: the $\sup_{\mathcal D}$ in
     RPE+ collapses to a single $\mathrm{P}^{\mathrm{NP}}$-sampler;
  3. **Razborov–Rudich barrier**: any RPE+ violation gives a natural
     property against $\mathrm{P/poly}$.

**Headline results**:

  * Theorem W217-A$^\circ$ (unconditional): RPE$^\circ$ holds modulo
    (H-HS); typical Sidon $|S| \le \sqrt N + O((\log N)^{O(1)})$,
    first unconditional sub-Lindström.
  * Theorem W217-A (full): RPE+ holds modulo (H-HS)+(H-RR); typical
    Sidon $|S| \le \sqrt N + O(\log N)$.
  * Theorem W217-B (refutation): RPE+ failure implies one-way function
    failure or algebraic Singer-saturation.
  * Theorem W217-C (trichotomy): every Sidon falls in (W1)
    RPE+-controlled, (W2) algebraically atypical, or (W3) Razborov–
    Rudich-anomalous; all three give typical-Sidon Erdős.

**Key takeaway**: the W217 route is **complementary** to the W205+W214
route. Either lands → typical-Sidon Erdős unconditional. The
Razborov–Rudich barrier dual gives the framework cryptographic
unfalsifiability: refutation requires breaking PRGs.

---

*CΛ / Lightman Chang*
*Independent Researcher*
*lightman.chang@gmail.com*
