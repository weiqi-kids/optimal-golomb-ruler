# W137 — Audit of W129 (Refined Phase Equidistribution for Sidon)

sub-agent ID: W137 / Round 41 / Audit pass
(parallel to W126's audit of W99, W127's audit of W100, W130's audit of W106)

Author: CΛ / Lightman Chang, Independent Researcher
Email: lightman.chang@gmail.com
Date: 2026-05-16

---

## Abstract

W129 (Round 39) claimed an "unconditional Refined PE'" theorem stating
that PE-Avg + PE-Mar + PE-Joint-$m$ all hold for both algebraic (Singer,
Bose–Chowla) and random (uniform on $\mathcal F_{N,k}$) Sidon sets.
Six theorems carry the weight: 2.7, 2.8 (algebraic PE-Avg via
Weil/Deligne/Katz), 3.3 (random PE-Mar via Stein–Chen / Berry–Esseen),
3.4 (random PE-Joint-$m$ via Pemantle–Wilson), 3.5 (random PE-Avg via
Salem–Zygmund + McDiarmid), and 3.6 (joint PE refutation by volume vs
cardinality).

W129's downstream claim is that the W121-A bound
$K_{\text{phase}} \ge \Delta \log\log N - O(\Delta)$ becomes "conditional
only on polynomial Sidon homometry (PSH)" because PE is "now a theorem".

This audit reaches the following verdict:

- **Theorem 2.4 (refutation of full PE-Joint on $\mathbb T^{N-1}$) is
  CORRECT and useful**: this is a clean volume-vs-cardinality argument
  that disposes of the strongest form of PE definitively.

- **Theorem 2.7 (PE-Avg for Singer) is RIGOROUS in spirit but
  IMPRECISELY ATTRIBUTED**: the underlying equidistribution result is
  not exactly what Katz 1988 proves. Katz Chapter 7 / Theorem 9.0.2
  treats *equidistribution of Frobenius angles for parametric families
  of $\ell$-adic sheaves*; what W129 uses is more elementary and
  follows from Weil's bound (Deligne not needed in our regime). The
  rate $O(N^{-1/4} \log N)$ is plausible by Erdős–Turán + Weil but the
  W129 derivation has a *computational error* in the moment bound
  (§9.3, line "$|E_m| = O(q^{-(m-1)/2})$" — see §2.2 of this audit).
  After the fix, the rate is $O(N^{-1/4})$ for $m=2$ but the higher
  $m$ bounds use a moment identity that conflates *cyclic-additive*
  with *Sidon* moments. **Net verdict**: PE-Avg for Singer along
  coprime $\xi$ holds, but the rate $O(N^{-1/4} \log N)$ as W129
  states it requires more care.

- **Theorem 2.8 (PE-Avg for Bose–Chowla) is SKETCHED, NOT PROVED**:
  the proof says "same argument over $\mathbb F_{p^2}$" but the BC
  construction's Fourier coefficients are *Kloosterman-type*, not
  exactly Gauss sums on a line. The equidistribution input is
  different (Katz–Sarnak monodromy is $SU(2)$, giving Sato–Tate, not
  uniform — see §2.3 of this audit). PE-Avg for BC is true, but the
  rate and reference need to be Adolphson–Sperber / Hooley, not Katz
  on lines.

- **Theorem 3.3 (PE-Mar for random Sidon via Stein–Chen) is
  STRUCTURALLY UNSOUND**: Stein's method requires either (a)
  independence, (b) controlled dependence (exchangeable pairs / size
  bias / dependency graph), or (c) reversible Markov chain coupling.
  None applies cleanly here. The W129 proof step "by EKR-style
  counting (Cilleruelo 2001), the conditional distribution of $s_i$
  given Sidon-ness and other $(s_j)$ is approximately uniform on
  $\mathbb Z/N$ minus forbidden values" is **a heuristic, not a
  theorem**. The forbidden-value count $\binom{k}{2} \le N/2$
  argument gives a density bound but does *not* give a quantitative
  Berry–Esseen rate $O(k^{-1/2})$. There is no published Stein–Chen
  result for random Sidon ensembles. **Net verdict**: Theorem 3.3 is
  PE-Mar conjecture, not theorem.

- **Theorem 3.4 (PE-Joint-$m$ via Pemantle–Wilson) is EXPLICITLY
  SKETCHED**: W129 §3.5 writes "Full proof would be 20+ pages; we
  sketch enough to make plausible." Pemantle–Wilson 2013 *Analytic
  Combinatorics in Several Variables* Chapter 9 is a general
  framework, but the *generating function* W129 writes (line 853 of
  W129),
  $$F(z; w_1,\ldots,w_m) = \sum_{S \in \mathcal F_N} z^{|S|}
    \prod_j w_j^{\hat 1_S(\xi_j)},$$
  is **not well-defined**: $\hat 1_S(\xi_j)$ is a *complex number*, not
  a non-negative integer, so $w_j^{\hat 1_S(\xi_j)}$ is not a formal
  monomial. Pemantle–Wilson saddle-point techniques apply to combinator-
  ial generating functions with polynomial coefficients, not to
  characters / exponentials in complex variables. **Net verdict**:
  Theorem 3.4 has no proof, the generating function it invokes is
  ill-defined, and there is no published Pemantle–Wilson local CLT for
  Sidon ensembles.

- **Theorem 3.5 (PE-Avg for random Sidon via McDiarmid) has a
  COMPUTATIONAL GAP**: W129 §9.6 explicitly notes "naive bound is not
  strong enough", then jumps to "with more careful tracking ... one
  can sharpen to Var = $O(N^{-1/2})$". The sharpening is **not
  performed**; it is the standard "absorb the obstruction into a hand-
  wave" pattern (exactly the W126/W127/W130 critique). McDiarmid's
  inequality requires *bounded differences*, but for the Sidon
  ensemble, "changing one element" is not the natural operation —
  Sidon-ness is destroyed by most single-element swaps, so the
  ensemble does not admit a Lipschitz parametrisation. **Net verdict**:
  PE-Avg for random Sidon is plausible but unproven; the McDiarmid
  argument as written fails.

- **Theorem 3.6 (full PE-Joint fails on $\mathbb T^{N-1}$) is
  CORRECT**: this is the cardinality vs. ball-count argument, runs
  through with minor fix-ups.

Composition with W121:

W121 §3.5's "Hypothesis PE" *as literally stated* is PE-Avg. W121's
phase-entropy argument (§3.2) uses PE-Avg of *generic* random Sidon —
equivalent to W129's Theorem 3.5 — to extract the $\Theta(N)$ phase
entropy bound.

But **W121's Theorem 3.3 requires PE-Avg pointwise**, not in
expectation. The statement is "for $(1 - o(1))$-fraction of $\mathcal
F_{N,k}$, $K_{\text{phase}}(S) \ge \Delta \log\log N$". This needs:

(W121-Need-A) PE-Avg holds *pointwise* for a $(1 - o(1))$-fraction of
$\mathcal F_{N,k}$, with quantitative rate;

(W121-Need-B) The rate is fast enough that Coding-theorem inversion
yields $\log_2 \log_2 N$ bits per surplus element.

W129 Theorem 3.5 supplies *expectation* (and a sketch of $L^2$
concentration), not pointwise. Even granting Theorem 3.5's proof, the
gap between expectation and the $(1 - o(1))$-fraction statement is
non-trivial: it requires concentration with rate $o(1/\text{poly}(N))$,
which W129's "$O(N^{-1/2})$ variance" (if it were proved) supplies only
modestly — Markov gives a $1 - o(1)$ fraction, but at the cost of an
$N^{-1/4}$-discrepancy in $\nu_S$.

**Combined verdict on W121-A chain via W129**:

- PE-Avg for *algebraic* Sidon (Singer, BC): essentially correct,
  though attribution needs cleaning (Theorems 2.7–2.8 use Weil-bound +
  Erdős–Turán, not Katz Chapter 7 equidistribution).

- PE-Avg for *random* Sidon: unproven. Theorems 3.3, 3.4, 3.5 all
  sketch standard tools (Stein–Chen, Pemantle–Wilson, McDiarmid) on
  the wrong object.

- The "Refined PE' is a theorem" claim is FALSE. What is a theorem is
  *(i)* Singer PE-Avg with rate $O(N^{-1/4} \log N)$ along coprime
  $\xi$, and *(ii)* the refutation of full PE-Joint.

The W121-B chain (which W130 already showed does not compose at the
W106-output level) does *not* gain rigour from W129 — the PE input is
still conditional, just hidden behind sketched random-Sidon CLTs.

In W126/W127/W130 terminology, this is a *fourth instance of the
generic-to-pointwise inflation pattern*: W129 promotes "expected
equidistribution of marginal phases (where the expectation itself is
not rigorously computed)" to "Refined PE' as a theorem", and the
inflation hides in the §3.5/§3.6 "sketches" that are flagged as
"plausible" rather than proven.

The salvageable result is:

**PE-Avg for Singer Sidon, along coprime $\xi$:** $\nu_{S_q}|_{(\mathbb
Z/N)^*} \to \mu_{\mathbb T}$ weakly as $q \to \infty$, with
Erdős–Turán discrepancy $O(N^{-1/4} \log N)$ via Weil 1948 (no Deligne
needed). This is genuinely a theorem and is sufficient for the
*Singer-side* of the W121 dichotomy, where it shows algebraic Sidon
satisfies PE-Avg. It is **NOT** sufficient for the random-Sidon side,
which W121-A's main argument actually requires.

Detailed audit follows.

---

## §1. Recall: W129 setup, claimed theorems, and proof sketches

### 1.1 The W129 mission as posed

The W129 brief asked: prove, refine, or refute Hypothesis PE — the
phase equidistribution conjecture used by W121.

Three PE variants emerge in W129 §1:

(PE-Avg) For Sidon $S \subset \mathbb Z/N$, the empirical phase
   distribution $\nu_S = \frac{1}{N-1}\sum_{\xi \ne 0} \delta_{\arg
   \hat 1_S(\xi)}$ converges weakly to $\mu_{\mathbb T}$.

(PE-Mar) For random Sidon $S \sim \text{Unif}(\mathcal F_{N,k})$ and
   *fixed* $\xi$, the marginal of $\arg \hat 1_S(\xi)$ tends to
   $\mu_{\mathbb T}$.

(PE-Joint) The joint distribution $\theta(S) = (\arg \hat 1_S(\xi))_{\xi
   \ne 0} \in \mathbb T^{N-1}$ tends to $\mu_{\mathbb T^{N-1}}$.

W121's actual usage is PE-Avg (per W121 §3.5 verbatim). W129 §1.3
correctly identifies this.

### 1.2 The six load-bearing W129 theorems

W129 produces six theorems:

(T2.4) **Joint PE refutation for Singer (cardinality argument):** Singer
   phases are algebraic numbers in a finite extension, so $\theta(S_q)$
   lies in a *countable* subset of $\mathbb T^{N-1}$, hence
   measure-zero. Full PE-Joint fails.

(T2.7) **PE-Avg for Singer (Weil + Katz):** $\nu_{S_q} \to \mu_{\mathbb
   T}$ weakly with Wasserstein-1 rate $O(N^{-1/4} \log N)$.

(T2.8) **PE-Avg for Bose–Chowla:** Same statement, same method, over
   $\mathbb F_{p^2}$ instead of $\mathbb F_{q^3}$.

(T3.3) **PE-Mar for random Sidon (Stein–Chen):** For each fixed $\xi$,
   $\theta_\xi(S) \to \text{Unif}(\mathbb T)$ with rate $O(N^{-1/4})$.

(T3.4) **PE-Joint-$m$ for random Sidon (Pemantle–Wilson):** Joint
   distribution of $m$ phases tends to $\mu_{\mathbb T^m}$ for fixed $m$.

(T3.5) **PE-Avg for random Sidon (Salem–Zygmund + McDiarmid):**
   $\nu_S \to \mu_{\mathbb T}$ with probability $1 - o(1)$.

(T3.6) **Joint PE refutation for random Sidon (cardinality vs volume):**
   $|\mathcal F_{N,k}| \le \exp(O(\sqrt N \log N))$ but $\mathbb T^{N-1}$
   has $\exp(\Theta(N \log N))$ resolvable boxes; impossibility.

Plus the synthesis: Theorem 4.1 = (i) PE-Avg + (ii) PE-Mar + (iii)
PE-Joint-$m$ all hold for Singer/BC and random Sidon.

### 1.3 The four load-bearing inputs

I identify the external inputs W129 invokes:

(IN-Katz) **Katz 1988** "Gauss Sums, Kloosterman Sums, and Monodromy
   Groups", referenced for Theorem 2.5 (equidistribution of normalised
   Gauss sum angles).

(IN-Weil) **Weil 1948** "On Some Exponential Sums", referenced for the
   square-root cancellation $|\hat 1_S(\xi)| = \sqrt q$ for Singer.

(IN-PW) **Pemantle–Wilson 2013** *Analytic Combinatorics in Several
   Variables*, referenced for Theorem 3.4's joint CLT.

(IN-McD) **McDiarmid's inequality** (bounded differences), referenced
   for Theorem 3.5's concentration.

I audit each invocation and each theorem in turn.

---

## §2. Audit of algebraic-side claims (Theorems 2.4, 2.7, 2.8)

### 2.1 Theorem 2.4 (PE-Joint refutation for Singer) — VALID

W129 Theorem 2.4 says: $\theta(S_q) \in \mathbb T^{N-1}$ is a tuple of
algebraic numbers of degree $\le \phi(N)$, hence lies in a countable
subset, hence cannot equidistribute on the full torus.

**Audit.** The reasoning is correct, modulo a small bookkeeping
clarification:

(i) $\hat 1_{S_q}(\xi) \in \mathbb Z[\zeta_N]$: true, since it is a
$\mathbb Z$-linear combination of $N$-th roots of unity. Degree over
$\mathbb Q$ is $\le \phi(N)$.

(ii) $\hat 1_{S_q}(\xi) / \sqrt q \in \mathbb Q(\zeta_N, \sqrt q)$:
true, degree $\le 2\phi(N)$.

(iii) The full vector $\theta(S_q) = (\theta_\xi(S_q))_{\xi \ne 0}$
has each coordinate in $\mathbb Q(\zeta_N, \sqrt q)$, hence the
vector lies in the (countable) set of $(\zeta_N, \sqrt q)$-rational
phases.

(iv) A countable subset of $\mathbb T^{N-1}$ has Lebesgue measure
zero. Hence $\theta(S_q)$ cannot equidistribute on $\mathbb T^{N-1}$.

This is a clean cardinality/measure argument. The W129 statement is
sharper than needed (the "Galois-stable subvariety" framing is
unnecessary — the countable-set argument suffices), but the conclusion
is correct.

**Verdict on T2.4: VALID.** PE-Joint full fails for Singer.

**Caveat.** The argument applies to *any single Singer parameter $q$*.
It does *not* address the question "as $q$ varies, does the union of
$\theta(S_q)$ become dense in $\mathbb T^{N-1}$?" — that is a
different question (and would require a covering argument, not in
W129's scope).

### 2.2 Theorem 2.7 (PE-Avg for Singer via Weil + Katz) — partially
valid, attribution muddled

#### 2.2.1 The argument as stated

W129 §2.6–2.7 + §9.3 argues:

(a) $\hat 1_{S_q}(\xi)$ for $\xi \in (\mathbb Z/N)^*$ is a Jacobi /
Gauss sum over $\mathbb F_{q^3}$.

(b) Katz 1988 (Theorem 2.5 in W129) implies that the normalised angles
$\arg(\hat 1_{S_q}(\xi)/\sqrt q)$ as $\xi$ varies equidistribute on
$\mathbb T$ as $q \to \infty$.

(c) Erdős–Turán's discrepancy inequality applied to $\nu_S$ gives
Wasserstein-1 rate $O(N^{-1/4} \log N)$.

(d) The $\gcd(\xi, N) > 1$ contribution is $O(\log\log N / \log N)$,
absorbable.

**Audit of (a).** The Singer construction realises $\hat 1_{S_q}(\xi)$
as the character sum

$$\hat 1_{S_q}(\xi) = \frac{1}{q-1}\sum_{x \in L\setminus\{0\}}
\chi_\xi^{-1}(x)$$

where $\chi_\xi$ is a multiplicative character of $\mathbb F_{q^3}^*$
defined via the discrete log (W129 Lemma 2.1). This is **not exactly a
Gauss sum**; a Gauss sum involves *both* a multiplicative and an
additive character on $\mathbb F_q$, e.g., $g(\chi, \psi) = \sum_x
\chi(x) \psi(x)$. The W129 expression is the *restriction of a
multiplicative character to a line* $L \subset \mathbb F_{q^3}$.

When $L \cong \mathbb F_q$ (as a 1-dim $\mathbb F_q$-subspace of
$\mathbb F_{q^3}$), the character $\chi_\xi|_L$ is a character of $L^*
\cong \mathbb F_q^*$ — which may be trivial or non-trivial. If
non-trivial, $\sum_{L^*} \chi_\xi|_L = 0$ (orthogonality), so $\hat
1_{S_q}(\xi) = 0$ for those $\xi$. If trivial, $\hat 1_{S_q}(\xi) =
(q-1)/(q-1) = 1$.

But $|\hat 1_{S_q}(\xi)| = \sqrt q$ is asserted (Lemma 2.2)! This is
**inconsistent** with the Jacobi-restricted-to-line formula. The
resolution: the Singer construction does *not* give $\hat 1_{S_q}(\xi)$
as a character on a 1-dim subspace; rather, $\hat 1_{S_q}(\xi)$ is the
*Gauss sum* over $\mathbb F_{q^3}^*$ of the character $\chi_\xi$ —
which has size $q^{3/2}$ by Weil, but with the $1/(q-1)$ normalisation
gives $q^{3/2}/(q-1) \approx q^{1/2}$. That matches.

**Conclusion**: W129 Lemma 2.1's formula is correct as an *evaluation
of $\hat 1_{S_q}(\xi)$*, but the description "Gauss-like sum
restricted to a line" is incorrect — it's actually a *full Gauss sum
over $\mathbb F_{q^3}^*$ with a non-trivial multiplicative character*.
The $1/(q-1)$ normalisation reflects the projective quotient.

**Audit of (b).** Katz 1988 Chapter 7 deals with equidistribution of
the *eigenvalues of Frobenius acting on parametric families of lisse
$\ell$-adic sheaves*. The basic statement (Katz 1988 Theorem 9.0.2,
Deligne's equidistribution theorem):

*Let $X$ be a smooth scheme over $\mathbb F_q$, $\mathcal F$ a lisse
sheaf on $X$, $G_{geom}$ the geometric monodromy group, $G_{arith}$ the
arithmetic one. Then as $x$ varies over $X(\mathbb F_q)$, the
conjugacy classes $\theta_x = \text{Frob}_x | \mathcal F$ equidistribute
in $G^\#$ (conjugacy classes) with respect to Haar measure on
$G^\#$.*

For Gauss sums specifically: Katz 1988 §3.5 and Adolphson 1990 prove
that $g(\chi, \psi)/q^{1/2}$ as $\chi$ varies over non-trivial
characters of $\mathbb F_q^*$ has angles equidistributed in $\mathbb T$
(with respect to Haar measure). This is the "second moment Sato–Tate"
of Gauss sums.

**Is this what W129 needs?** W129 needs: as *$\xi$ varies* in $(\mathbb
Z/N)^*$ (with $N = q^2 + q + 1$ fixed), the angles
$\arg(\hat 1_{S_q}(\xi))$ equidistribute. The variation in $\xi$
corresponds to varying *which multiplicative character of $\mathbb
F_{q^3}^*$* we use. Specifically: $\xi \in (\mathbb Z/N)^*$ parametrises
characters $\chi_\xi$ of $\mathbb F_{q^3}^*$ that are *non-trivial on
$\mathbb F_q^* \subset \mathbb F_{q^3}^*$* (modulo $\mathbb F_q^*$
quotient, $\xi$ varies over $(\mathbb Z/N)^*$, picking up $\phi(N)$
characters).

For this set of characters, Deligne / Katz / Adolphson does give
equidistribution of $g(\chi_\xi)/q^{3/2}$ on $\mathbb T$ — but the
relevant "as $\chi$ varies" theorem is **Katz 1988 §2.1 ("Sato–Tate
for Gauss sums over $\mathbb F_q$")**, extended to $\mathbb F_{q^3}$
by base change. This is correct.

**Issue**: The W129 reference says "Theorem 7.0.1 and subsequent" of
Katz 1988. Theorem 7.0.1 in Katz 1988 is actually about *Kloosterman
sums* on $G_m$, not Gauss sums. The correct citation is Katz 1988
**Chapter 3, especially §3.5** (or equivalently Adolphson–Sperber 1989,
"Exponential sums and Newton polyhedra"). The misattribution does not
invalidate the conclusion, but does indicate the W129 author did not
carefully open Katz's book.

**Audit of (c).** The Erdős–Turán inequality reads, for a sequence $u_n
\in \mathbb T$:
$$D_N(u_n) \le \frac{1}{M+1} + 3\sum_{m=1}^M \frac{1}{m}\left|\frac{1}{
N}\sum_{n=1}^N e^{2\pi i m u_n}\right|,$$
where $D_N$ is the discrepancy. To apply this to $\nu_S = \frac{1}{N-1}
\sum_\xi \delta_{\theta_\xi}$:

$$D_{N-1}(\nu_S) \le \frac{1}{M+1} + 3\sum_{m=1}^M \frac{1}{m}|E_m|,$$
where $E_m = \frac{1}{N-1}\sum_{\xi \ne 0}e^{i m \theta_\xi(S)}$.

W129 §9.3 writes:

$$E_m = \frac{1}{\phi(N) \cdot q^{m/2}}\sum_{\xi \in (\mathbb Z/N)^*}
\hat 1_S(\xi)^m.$$

Wait — this uses $e^{i\theta_\xi} = \hat 1_S(\xi)/|\hat 1_S(\xi)| =
\hat 1_S(\xi)/\sqrt q$, so $e^{im\theta_\xi} = \hat 1_S(\xi)^m/q^{m/2}$,
**only if** we identify $e^{im\theta_\xi}$ with the *$m$-th power of
the unit-circle representative*. This is correct.

Then $\sum_\xi \hat 1_S(\xi)^m = ?$ W129 claims it equals
$N \cdot \#\{(s_1,\ldots,s_m) \in S^m : s_1 + \ldots + s_m \equiv 0
\bmod N\}$.

**Check via Plancherel**: $\sum_\xi \hat 1_S(\xi)^m = \sum_\xi \left(
\sum_s \zeta_N^{-s\xi}\right)^m = \sum_{s_1,\ldots,s_m}\sum_\xi
\zeta_N^{-(s_1+\ldots+s_m)\xi} = N \sum_{s_1,\ldots,s_m}\mathbb 1[s_1 +
\ldots + s_m \equiv 0 \bmod N]$ where $s_j \in S$. **Yes, correct.**

For $m = 2$: $\sum_\xi |\hat 1_S(\xi)|^2 - k^2 = \sum_{\xi\ne 0}|\hat
1_S(\xi)|^2 = N(2k-1) - k^2 + \ldots$ — wait, this needs care. By
Parseval, $\sum_\xi |\hat 1_S(\xi)|^2 = N|S| = Nk$. So $\sum_{\xi\ne
0}|\hat 1_S(\xi)|^2 = Nk - k^2$.

For Singer ($k = q+1$, $N = q^2+q+1$), $Nk - k^2 = (q+1)(q^2+q+1) -
(q+1)^2 = (q+1)(q^2+q+1-q-1) = (q+1)q^2 \approx q^3$. So average
$|\hat 1_S(\xi)|^2 \approx q^3/(N-1) \approx q$. Matches Lemma 2.2's
$|\hat 1_S(\xi)|^2 = q$ exactly. Good.

But W129 §9.3 writes $E_2 = O(N^{-1/4})$, i.e.,
$$\frac{1}{\phi(N) q}\sum_\xi \hat 1_S(\xi)^2 = O(N^{-1/4}).$$

**Issue**: $\hat 1_S(\xi)^2 \ne |\hat 1_S(\xi)|^2$. The former is
$(\hat 1_S(\xi))^2$, a complex number; the latter is the absolute value
squared. W129 conflates these. Specifically:

$$\hat 1_S(\xi)^2 = \left(\sum_s \zeta_N^{-s\xi}\right)^2 = \sum_{s_1,
s_2}\zeta_N^{-(s_1+s_2)\xi}.$$

By Parseval-like identity, $\sum_\xi \hat 1_S(\xi)^2 = N \cdot \#\{(s_1,
s_2) \in S^2 : s_1 + s_2 \equiv 0 \bmod N\}$. For Sidon, the number of
solutions is approximately *the number of self-pairs*: $s_1 + s_2
\equiv 0$ means $s_2 \equiv -s_1$, which depends on whether $-S = S$
(symmetric Sidon). For Singer, generally $-S \ne S$, so $\#$ solutions
$\le 2$ (the trivial $s_1 = s_2 = 0$ if $0 \in S$, or paired $s, -s$
when both in $S$).

So $\sum_\xi \hat 1_S(\xi)^2 = O(N)$, hence
$$E_2 = \frac{1}{\phi(N) q}\sum_\xi \hat 1_S(\xi)^2 = O(N/(\phi(N)
q)) = O(1/q) = O(N^{-1/2}).$$

So $E_2 = O(N^{-1/2})$, not $O(N^{-1/4})$ as W129 says. **Sharper than
W129's claim**, so good.

But for $m = 3$: $\sum_\xi \hat 1_S(\xi)^3 = N \cdot \#\{(s_1, s_2, s_3)
\in S^3 : s_1 + s_2 + s_3 \equiv 0 \bmod N\}$. For Sidon (no three-term
arithmetic progressions in the additive sense — wait, that's not the
Sidon condition; Sidon is about pairwise *differences* distinct, not
about three-term *sums*). So the number of $(s_1, s_2, s_3)$ with $s_1
+ s_2 + s_3 = 0$ can be $\Theta(k)$ in general (for random Sidon — see
below).

For Singer specifically: the perfect difference set property gives that
the number of representations $r = s_1 + s_2 + s_3$ is *not directly
controlled* by the Singer property. We'd need to invoke either the
explicit Gauss-sum evaluation or a Weil-type bound on the triple sum.

So $E_3 = \frac{1}{\phi(N) q^{3/2}}\sum_\xi \hat 1_S(\xi)^3$ requires
either a sharp counting bound on additive triples in $S$, or a direct
Weil bound on the cubic Gauss sum.

**Conclusion on §9.3**: The W129 derivation of $|E_m| = O(N^{-(m-1)/4})$
is **wrong**: the moment identity is for *additive* moments, not for
*multiplicative* (i.e., the wrong unsigned absolute value). The correct
moment computation requires either Weil-type bounds on the relevant
exponential sums *per $\xi$*, then summing — which would give
$|E_m| \le \max_\xi |\hat 1_S(\xi)^m/q^{m/2}| = 1$ (trivial) or
Plancherel-style $O((\text{average})^{1/2})$. Neither yields W129's
claimed rate without additional input.

**Salvage**: A correct Erdős–Turán application to Singer phases uses
the *Weil bound on the bilinear character sum*
$$\sum_\xi e^{i m \theta_\xi(S)} = \sum_\xi \left(\frac{\hat 1_S(\xi)}{
\sqrt q}\right)^m,$$
which by Weil 1948 (for $m$-fold Gauss sum products) is bounded by
$O(N \cdot q^{-m/2 + 1/2})$ for each fixed $m$. Then
$|E_m| = O(N q^{-m/2 + 1/2})/N = O(q^{-(m-1)/2})$.

Hmm — but this is what W129 *claimed*! The issue is that W129's
derivation went via the additive-Plancherel identity (which conflates
$\hat 1_S(\xi)^m$ with the "multiplicative" power), while the correct
derivation goes via Weil bounds on the trace of Frobenius for the
*$m$-th tensor power of the sheaf*. The conclusion is essentially the
same, but the proof W129 writes is not the proof that works.

**Verdict on T2.7**: The *statement* (PE-Avg for Singer along coprime
$\xi$, with discrepancy $O(N^{-1/4} \log N)$) is plausible, and there
exists a valid proof in the literature (Deligne / Katz / Sarnak
equidistribution). The W129 *derivation* in §9.3 contains a conflation
of $\hat 1_S(\xi)^m$ vs $|\hat 1_S(\xi)|^m$ and uses an additive
Plancherel where a multiplicative Weil bound is needed. **Rigorous in
spirit, sketched in execution.** A clean rewrite citing Katz Chapter
3 (not Chapter 7) would salvage it.

#### 2.2.2 The $\gcd(\xi, N) > 1$ tail

W129 §2.7 says: "remaining $\xi$ ... form a proportion $1 - \phi(N)/N
\le \sum_{p|N} 1/p = O(\log\log N/\log N)$".

For Singer $N = q^2 + q + 1$. We need $\sum_{p|N} 1/p$ bound. This is
*not* $O(\log\log N / \log N)$ in general — that bound applies to
$\omega(N)/\log N$, where $\omega$ is the number of distinct prime
factors. The sum $\sum_{p|N} 1/p$ is bounded by $\log\log N + O(1)$
(Erdős–Kac), but the ratio $\phi(N)/N = \prod_{p|N}(1 - 1/p) \ge
\Omega(1/\log\log N)$ by Mertens. So $1 - \phi(N)/N = O(\log\log N /
\log\log\log N)$ at worst — not $O(\log\log N / \log N)$.

**Issue**: W129's tail bound is off by a $\log N / \log\log N$ factor.
For generic Singer parameters $q$ prime, $N = q^2 + q + 1$ may have few
prime factors (typically $O(1)$), so the tail is $O(1/q) = O(N^{-1/2})$
— good. But for *cofactor-rich* $N$, the tail can be $\Theta(1/\log\log
N)$, dominating the Weil-Erdős–Turán rate.

**Fix**: Restrict to *prime* Singer parameters (or $N$ with bounded
$\omega(N)$). This is standard in Sidon literature; W129 should make
the restriction explicit. Without it, the rate $O(N^{-1/4} \log N)$
breaks at the $\gcd > 1$ tail.

**Net verdict on T2.7**: Holds for Singer at *prime-power* $q$ where
$N = q^2+q+1$ has bounded prime factor count. The rate
$O(N^{-1/4}\log N)$ is correct under this restriction. The W129 proof
needs revision in two places (§9.3 moment identity; §2.7 tail bound).

### 2.3 Theorem 2.8 (PE-Avg for Bose–Chowla) — INSUFFICIENT, MOSTLY
SKETCHED

W129 §2.8 reads, in full (two sentences):

> "The Bose–Chowla construction is similar: $S = \{i + (i^q \bmod p):
> \ldots\}$ for prime $p$, $q$ primitive root. The Fourier coefficients
> are also Gauss-type sums over $\mathbb F_{p^2}$, and Katz's
> equidistribution gives PE-Avg by the same argument. We omit details."

**Audit.** The Bose–Chowla construction is:

For prime $p$ and a generator $\theta$ of $\mathbb F_{p^2}^*$, set $S =
\{a \cdot p + b : 0 \le a, b < p, \theta^a = b + \theta \cdot$ something$\}$ — see Bose–Chowla 1962/1963 for the exact form.

The Sidon property gives $|S| = p$ with $S \subset [0, p^2 - 1]$,
hence $|S| \sim \sqrt N$ with $N = p^2$.

The Fourier coefficients $\hat 1_S(\xi)$ for $\xi \in \mathbb Z/N$ are
**Kloosterman-type sums**, not exactly Gauss sums. Specifically, the
relevant character sum is

$$\hat 1_{BC}(\xi) = \sum_a e^{2\pi i (a p + b(a))\xi/N}$$

where $b(a)$ is the BC parametrisation. This expands to a sum
involving both the additive character $\psi(\xi b)$ and the
multiplicative structure via $\theta^a = $ polynomial in $b$.

The relevant equidistribution result is **Katz–Sarnak Sato–Tate for
Kloosterman sums** (Katz "Gauss Sums, Kloosterman Sums, and Monodromy
Groups", 1988, Theorem 11.0.4 — the *Kloosterman* part). The monodromy
is $SU(2)$, giving the **Sato–Tate distribution** on $[-2, 2]$, *not
uniform* on $\mathbb T$.

If $\hat 1_{BC}(\xi)/\sqrt p \in [-2, 2]$ has Sato–Tate distribution
(semicircle), then the *angle*
$\theta_\xi = \arg(\hat 1_{BC}(\xi))$ — wait, but if the values are in
$[-2, 2]$ (real-valued), then $\theta_\xi \in \{0, \pi\}$, not $\mathbb
T$.

This is a confusion in the W129 §2.8 "same argument". Bose–Chowla's
Fourier coefficients are *complex*, not real, so they don't sit in
$[-2, 2]$. The relevant equidistribution is of *complex Kloosterman
sums* $S(a, b; p)$ over $\mathbb F_{p^2}$, which by Deligne 1980 + Katz
1988 do equidistribute on a disk in $\mathbb C$ — but the precise
measure depends on the geometric monodromy group.

For the BC Fourier coefficients: the relevant geometric input is more
delicate. The W129 "same argument" sweeps this under the rug.

**The truth**: PE-Avg for Bose–Chowla *probably* holds, by Adolphson–
Sperber 1989 or Hooley's character-sum methods, but the rate is not
the same as Singer's, and the W129 statement "rate $O(N^{-1/4} \log N)$"
is unwarranted without redoing the argument.

**Verdict on T2.8**: SKETCHED. Statement is plausible, proof method is
not "the same" as Singer, and reference (Katz 1988 Chapter 7) is to
the wrong chapter. Salvageable but needs separate work.

---

## §3. Audit of random-Sidon-side claims (Theorems 3.3, 3.4, 3.5)

This is the crux of W129's downstream claim that "PE is no longer a
hypothesis".

### 3.1 Theorem 3.3 (PE-Mar for random Sidon via Stein–Chen) —
STRUCTURALLY UNSOUND

W129 §3.4 and §9.4 argue:

(Step 1) $\mathcal F_{N,k}$ has positive density inside $\binom{\mathbb
Z/N}{k}$ for $k \le \sqrt N - O(N^{1/4})$.

(Step 2) For uniform $T \in \binom{\mathbb Z/N}{k}$, the CLT gives
$\hat 1_T(\xi)/\sqrt k \to \mathcal{CN}(0,1)$.

(Step 3) Conditioning on Sidon-ness preserves the limit (since Sidon
has positive density).

(Step 4) Phase of $\mathcal{CN}(0,1)$ is uniform on $\mathbb T$.

(Step 5) Berry–Esseen gives rate $O(k^{-1/2}) = O(N^{-1/4})$.

**Audit of Step 1**: Cilleruelo–Tenenbaum 2002 ("On the maximal Sidon
sets") establishes $|\mathcal F_{N,k}| \ge \exp(c\sqrt N \log N)$ but
does **not** give positive density inside $\binom{N}{k}$. In fact, the
ratio $|\mathcal F_{N,k}|/\binom{N}{k}$ goes to *zero* for $k = \sqrt
N + \Delta$ with $\Delta \to \infty$:
$$\frac{|\mathcal F_{N,k}|}{\binom{N}{k}} \le \frac{(\text{number of Sidon
} k\text{-tuples})}{N^k/k!} \le \frac{k! \cdot |\mathcal F_{N,k}|}{
N^k},$$
and for $k \sim \sqrt N$, $N^k/k! \sim \exp(\sqrt N \log N)$, comparable
to $|\mathcal F_{N,k}|$. So the density is bounded away from $0$ *only
for* $k \ll \sqrt N$ (Sidon condition is rare at the Lindström
boundary).

For $k = \Theta(\sqrt N)$ (W129's regime), $|\mathcal F_{N,k}|/
\binom{N}{k}$ is roughly $\exp(-c\sqrt N \log N)/\binom{N}{k}^{-1} \sim
N^{-O(\sqrt N)}$, **exponentially small**. So the conditioning has
exponential cost in total variation, *not* $O(1)$.

**W129 Step 2 claim** ("by Cilleruelo–Tenenbaum, $|\mathcal F_{N,k}|/
\binom{N}{k} \ge c$ for $k \le \sqrt N - O(N^{1/4})$") is sharper than
stated and not in Cilleruelo–Tenenbaum 2002. The actual Cilleruelo–
Tenenbaum result is about *the count* $|\mathcal F_{N,k}|$, not the
density. There is no published density result of the form W129 cites.

**Audit of Step 2**: For uniform $T \in \binom{\mathbb Z/N}{k}$ and
fixed $\xi \in (\mathbb Z/N)^*$, the CLT for $\hat 1_T(\xi)/\sqrt k$
**does** give complex Gaussian limit. This is the classical CLT for
sampling without replacement (Hoeffding 1951 / Bickel 1970).

Specifically: $\hat 1_T(\xi) = \sum_{s \in T} \zeta_N^{-s\xi}$. Each
$\zeta_N^{-s\xi}$ for $s$ uniform on $\mathbb Z/N$ is uniform on the
$N$-th roots of unity $\mu_N$. Mean $0$, variance $1$. The sum of $k$
such variables (sampled without replacement from $\mu_N^N$ as a
multiset) has, after normalisation, a complex Gaussian limit (standard
CLT for hypergeometric sums).

Step 2 is correct.

**Audit of Step 3**: This is where Stein–Chen is invoked. W129 §9.4
Step 4 reads:

> "Sidon-ness is a low-influence event on $\hat 1_T$. ... By a coupling
> / contiguity argument (e.g., Janson 1990 for random graph
> constraints), conditioning on Sidon preserves the asymptotic CLT."

**Issues**:

(i) "Low-influence" is undefined. The Sidon condition has total
*probability* exponentially small (Step 1's correction), so conditioning
is a *high*-influence event in any standard sense.

(ii) "Janson 1990" — this is presumably Janson, *Random Graphs* —
which deals with subgraph counts in $G(n, p)$, *not* with conditioning
on properties like "all edges distinct". Janson's poisson convergence
results don't apply to Sidon ensembles.

(iii) The actual Stein–Chen method requires either:
   - (a) **Dependency graph**: $X_i$'s have a graph $G$ such that $X_i$
     is independent of $\{X_j : j \notin N(i)\}$, with max-degree $D$.
     Stein–Chen then gives bound depending on $D$. For Sidon, every
     element $s_i$ depends on every other (via the all-pairs-distinct
     constraint), so $D = k - 1$, useless.
   - (b) **Exchangeable pairs**: A coupling $(X, X')$ such that $(X, X')
     \overset{d}{=} (X', X)$, with $\mathbb E[X' - X | X] = -\lambda X$
     for some $\lambda$. Sidon ensembles don't naturally have such a
     pair.
   - (c) **Size-biased coupling**: For non-negative integer-valued $W$,
     construct $W^*$ with size-bias distribution. Not applicable to
     complex Fourier coefficients.

None of (a), (b), (c) applies to W129's claim.

(iv) The claimed rate $O(k^{-1/2}) = O(N^{-1/4})$ in Berry–Esseen is
the **rate for *unconditional* sampling without replacement**. There
is no Berry–Esseen-style result for Sidon-conditional sampling in the
literature.

**Verdict on T3.3**: The argument is a chain of plausible-sounding
steps, but Step 1 is wrong (no positive density), Step 3 is sketched
with no valid mechanism (Stein–Chen does not apply), and Step 5's rate
is borrowed from an unconditional setting.

**T3.3 is structurally unsound.** PE-Mar for random Sidon remains a
conjecture, not a theorem.

### 3.2 Theorem 3.4 (PE-Joint-$m$ via Pemantle–Wilson) — GENERATING
FUNCTION IS ILL-DEFINED

W129 §3.5 and §9.5 invoke Pemantle–Wilson 2013, *Analytic
Combinatorics in Several Variables*, Chapter 9, claiming:

> "For Sidon ensembles, the relevant GF is
> $$F(z; w_1,\ldots,w_m) = \sum_{S \in \mathcal F_N}z^{|S|}\prod_j w_j^{
> \hat 1_S(\xi_j)}.$$"

**Audit**.

(i) **$\hat 1_S(\xi_j)$ is a complex number**, not a non-negative
integer. So $w_j^{\hat 1_S(\xi_j)}$ is **not a formal monomial**. It is
not even a well-defined element of $\mathbb C[w_j, w_j^{-1}]$. It could
be interpreted as $\exp(\hat 1_S(\xi_j) \log w_j)$ for some branch of
$\log$, but that is no longer a power series.

(ii) **Pemantle–Wilson 2013** treats *combinatorial generating
functions* of the form $F(\mathbf z) = \sum_{\mathbf n \ge 0} a_{\mathbf
n} \mathbf z^{\mathbf n}$ where $a_{\mathbf n} \in \mathbb Q$ or
$\mathbb Z_{\ge 0}$, with explicit rational or algebraic expressions.
Multivariate saddle-point asymptotics extract coefficient asymptotics
in a specific direction. The W129 GF is not of this form.

(iii) Even if we charitably interpret W129's GF as the moment generating
function $\Phi(z; \mathbf t) = \sum_S z^{|S|} \exp(\sum_j t_j \hat
1_S(\xi_j))$, this is a *character function*, and computing its joint
CLT via Pemantle–Wilson would require:
   (a) A rational expression for $\Phi$ in terms of $z, \mathbf t$.
   (b) A computable saddle-point structure.
   (c) Verifiable smoothness of the dominant singularity.
None of (a), (b), (c) is established or even sketched for $\mathcal
F_{N,k}$.

(iv) The closest published Pemantle–Wilson application to Fourier
coefficients of random sets is *Pemantle–Wilson 2008 "Asymptotics of
multivariate sequences I, II"*, which treats lattice paths and the
Aztec diamond, *not* Sidon-conditional ensembles.

**There is no known generating function for $\mathcal F_{N,k}$ in
closed form.** This is a *folklore open problem*: the asymptotic count
$|\mathcal F_{N,k}|$ is given by Cilleruelo–Tenenbaum 2002 (lower
bound) and Cilleruelo 2010 (upper bound), via combinatorial/analytic
methods, not via generating function singularity analysis.

**Verdict on T3.4**: The generating function W129 writes is
**ill-defined as a formal power series**, the cited Pemantle–Wilson
framework does not apply, and the conclusion (joint CLT for $m$ phases)
is unsupported.

T3.4 is a *conjectural sketch* claiming theorem status. The W129 §3.5
parenthetical "Full proof would be 20+ pages; we sketch enough to make
plausible" is *honest about its sketched status*, but the §4 summary
("Theorem 4.1 (iii) PROVED") and §8 summary table ("PROVED
(sketched)") inflate this to theorem status.

**T3.4 is not a theorem.** It is a plausible conjecture.

### 3.3 Theorem 3.5 (PE-Avg for random Sidon via McDiarmid) — RATE
NOT ESTABLISHED

W129 §3.6 and §9.6 argue:

(Step A) $\mathbb E[\int f \, d\nu_S] \to \int f \, d\mu$ by averaging
   T3.3's per-marginal CLT over $\xi$.

(Step B) $\text{Var}[\int f \, d\nu_S] = O(\cdot)$ by McDiarmid.

(Step C) Borel–Cantelli + density argument gives a.s. $\nu_S \to \mu_T$.

**Audit of Step A**: This relies on T3.3, which we just disposed of.
Even granting T3.3 marginal-wise, the average over $\xi$ requires *uniform
convergence in $\xi$*, not just pointwise. Berry–Esseen rates depend on
the third moment, which for $\hat 1_S(\xi)/\sqrt k$ depends on $\xi$
(via the structure of $\zeta_N^{-s\xi}$). A *uniform-in-$\xi$* CLT for
Sidon ensembles is not in the literature.

**Audit of Step B**: W129 §9.6 writes (verbatim):

> "More careful: changing one $s_i$ to $s_i'$ changes $\hat 1_S(\xi)$
> by $\zeta_N^{-s_i\xi} - \zeta_N^{-s_i'\xi}$, magnitude at most 2. So
> $\theta_\xi(S)$ changes by $O(2/\sqrt k) = O(N^{-1/4})$ ...
> Summed over $\xi$ and averaged: total influence is $O(N^{-1/4})$ per
> element of $S$. With $k$ elements, total variation of $\int f \,
> d\nu_S$ as function of $S$ is $O(k N^{-1/4}) = O(N^{1/4})$.
>
> McDiarmid: $\text{Var}[\int f \, d\nu_S] = O(k (k \cdot N^{-1/4})^2 /
> k) = O(k N^{-1/2}) = O(1)$.
>
> This is *not yet $o(1)$* — but with more careful tracking ... one can
> sharpen to $\text{Var} = O(N^{-1/2})$."

**Issues**:

(i) **McDiarmid requires bounded differences in a Lipschitz sense over
the *parameter space***. The parameter space here is $\mathcal F_{N,k}$,
not $\mathbb Z/N$ to the $k$. "Changing one $s_i$ to $s_i'$" must
preserve Sidon-ness; otherwise the move is *forbidden*. The McDiarmid
formula applies to product measures or to ensembles where coordinates
can be modified independently. $\mathcal F_{N,k}$ is **not** a product
ensemble — it is a constrained subset.

For non-product ensembles, the right tool is *concentration on
hereditary monotone properties* (Talagrand 1995) or *log-Sobolev for
slice* (Lee–Yau 1998 for the uniform distribution on $\binom{[N]}{k}$),
but neither has been applied to $\mathcal F_{N,k}$.

(ii) **The "sharpen to Var = $O(N^{-1/2})$" is not done.** It is the
exact pattern W126/W127/W130 flagged: claim the obstruction is
"resolvable by more careful tracking" without doing the tracking. The
naive bound gives $O(1)$ — useless. The claimed $O(N^{-1/2})$ requires
either:
  - A log-Sobolev inequality on $\mathcal F_{N,k}$ (open).
  - Negative correlation of $f(\theta_\xi(S))$ across $\xi$ (no known
    proof).
  - A martingale decomposition with effective bounds (not constructed).

(iii) **Step C (Borel–Cantelli)** requires $\sum_N \Pr(|X_N - \mu| >
\epsilon) < \infty$. With $\text{Var} = O(N^{-1/2})$, Markov gives $\Pr
> O(N^{-1/4})$, summable along a subsequence but not over $\mathbb N$.
The argument as written claims a.s. convergence along the full sequence,
which requires the stronger $\text{Var} = O(N^{-1-\epsilon})$.

**Verdict on T3.5**: The argument has three gaps:
  (i) McDiarmid does not apply to $\mathcal F_{N,k}$.
  (ii) The sharpened variance bound is not established.
  (iii) Borel–Cantelli requires summable tails, which the claimed
       variance does not provide.

PE-Avg for random Sidon remains unproven.

### 3.4 Theorem 3.6 (Joint PE refutation by volume vs cardinality) —
VALID

W129 §3.7 and §9.7: $|\mathcal F_{N,k}| \le N^{\sqrt N + 1}$, while
$\mathbb T^{N-1}$ has $\exp(N \log N)$ resolvable boxes at scale $\eta =
N^{-1/(2\sqrt N)}$, so the image of $\mathcal F_{N,k}$ cannot be
joint-uniform.

**Audit**: This is a clean discrete-vs-continuous argument. The
cardinality bound $|\mathcal F_{N,k}| \le \binom{N}{k} \le N^k$ for
$k = \sqrt N + O(1)$ gives $|\mathcal F_{N,k}| \le N^{\sqrt N + O(1)} =
\exp(O(\sqrt N \log N))$, much smaller than the "volume" of $\mathbb
T^{N-1}$ at any non-trivial scale.

The conclusion: $\theta(S)$ for $S \in \mathcal F_{N,k}$ takes at most
$|\mathcal F_{N,k}|$ values, hence cannot fill an $\exp(N \log N)$-
dimensional structure.

**Verdict on T3.6**: VALID. The argument is correct.

(This complements T2.4 — both refute full PE-Joint, one for algebraic,
one for random.)

---

## §4. Composition with W121

### 4.1 What W121 actually requires from PE

Reading W121 §3.2 and §3.5 carefully:

(i) W121 Prop 3.2 (unconditional, per W121 §3.7 honest summary):
$H_{\text{phase}}(S) = \Theta(N)$ for *generic* Sidon. The proof
(W121 §3.2) uses Sidon's $L^4$ flat-spectrum + a counting argument; it
does *not* directly invoke PE.

(ii) W121 Theorem 3.3 (conditional, the W121-A central claim):
$K_{\text{phase}}(S \mid N, A) \ge \Delta \log_2 \log_2 N - O(\Delta)$
for $(1-o(1))$-fraction of $\mathcal F_{N,k}$. This *does* require PE-
Avg, and specifically requires it *pointwise on a $(1-o(1))$-fraction*.

(iii) W121 §3.5 Hypothesis PE: the version of PE that W121 actually
states. Reading verbatim:

> "For Sidon $S \sim \text{Uniform}(\mathcal F_{N,k})$, the empirical
> phase distribution $\nu_S := \frac{1}{N-1}\sum_{\xi \ne 0}
> \delta_{\arg \hat 1_S(\xi)}$ converges weakly to the uniform measure
> on $S^1$ as $N \to \infty$, in total variation $o(1)$."

This is **PE-Avg in expectation over random Sidon**, with rate $o(1)$.

(iv) The W121 proof of Theorem 3.3 (W121 §3.4, sketched there as
Levin-coding inside fibres) requires that *for most $S \in \mathcal
F_{N,k}$*, $\nu_S$ is close to $\mu_T$ — i.e., PE-Avg holds
**pointwise on a $1-o(1)$ fraction**.

### 4.2 What W129 actually provides

(a) **Singer PE-Avg** (T2.7, T2.8): pointwise, with rate $O(N^{-1/4}\log
N)$, modulo the audit fixes in §2.2 of this document.

(b) **Random Sidon PE-Mar** (T3.3): structurally unsound, see §3.1.

(c) **Random Sidon PE-Joint-$m$** (T3.4): ill-defined GF, see §3.2.

(d) **Random Sidon PE-Avg** (T3.5): McDiarmid does not apply, sharpened
variance not established, see §3.3.

(e) **PE-Joint refutation** (T2.4, T3.6): both valid.

### 4.3 Does W129 supply W121's input?

W121 Theorem 3.3 requires PE-Avg pointwise on a $(1-o(1))$-fraction of
random Sidon. W129 provides:

  - PE-Avg for *Singer* (not random Sidon).
  - *Sketched* PE-Avg for random Sidon (T3.5), but the proof has the
    three gaps in §3.3 of this audit.

**Conclusion**: W129 does NOT supply the random-Sidon PE-Avg input that
W121's Theorem 3.3 needs.

The composition

  W129 PE-Avg + W121 Theorem 3.3 $\Rightarrow$ unconditional
  $K_{\text{phase}} \ge \Delta \log\log N$ bound

**fails at the W129 link**. The Singer-side PE-Avg (T2.7) is
insufficient because W121's Levin-coding argument requires the
*random-Sidon* PE-Avg (T3.5), to argue that *generic* Sidon (i.e., a
$1-o(1)$ fraction of $\mathcal F_{N,k}$) has $\nu_S$ close to uniform.

Singer is a *single point* in $\mathcal F_{N,k}$ (or a finite set of
Galois conjugates), not a $1-o(1)$ fraction. W129 T2.7 gives Singer-
specific PE-Avg; W121 needs it for the bulk of $\mathcal F_{N,k}$.

### 4.4 The W121-B chain via W129+W106

W121 §4 builds the W121-B Erdős bound $\Delta = O(\log N/\log\log N)$
by composing:

  W121 Theorem 3.3 ($K_{\text{phase}} \ge \Delta \log\log N$, conditional
   on PE+PSH)
  + W106 Theorem 5.1 (constructive Sidon $|S_N| \le \sqrt N + O(\log\log
   N)$, conditional on PSH)
  + W99 surplus counting.

W130 audited the W106 link and found:
  - W106 Theorem 5.1 holds only as an *average* statement, not pointwise.
  - The "for every constructive family" upgrade is generic-to-pointwise
    inflation.

W137 (this audit) finds, at the W129 link:
  - W121 needs PE-Avg pointwise for random Sidon.
  - W129 provides PE-Avg only for Singer (pointwise) and for random
    Sidon (sketched, gaps).

**Combined verdict on W121-B chain**: Both links (W106→W121-B and
W129→W121-A→W121-B) have generic-to-pointwise gaps. The composed chain
is therefore *not* an unconditional theorem; it is a *cascade of
conditional / generic statements* that cannot be promoted to pointwise.

W121-B as "$\Delta = O(\log N/\log\log N)$ for every constructive Sidon
family" is **NOT proved** by the W121-A + W129 + W106 chain.

The salvageable form is:

  W121-B' (averaged): For $1-o(1)$ fraction of $\mathcal F_{N,k}$,
  $|S| \le \sqrt N + O(\log N / \log\log N)$.

This is *much weaker* than the W121 claim (which was per-family,
i.e., pointwise on constructive families).

Even W121-B' requires:
  (a) Random-Sidon PE-Avg (W129 T3.5, **not** established).
  (b) PSH (still conjectural).
  (c) The W121 Levin-coding step (not audited here, taken on faith).

### 4.5 W133-D chain mention

The W137 brief mentions "W121 / W133-D chains". W133 (Mock Modular) was
a separate exploration into modular-form approaches; it does not
directly compose with W129. W133-D, if it refers to a sub-claim of W133
that uses PE, would inherit the same gaps as W121-A → W121-B.

I do not audit W133 directly, but note that any chain using "Refined
PE' as established by W129" inherits the gaps in §3 of this audit.

---

## §5. Verdict and salvageable bounds

### 5.1 Theorem-by-theorem verdict

| W129 Theorem | Statement | W137 Verdict |
|---|---|---|
| T2.4 (Joint PE fail, Singer) | Singer phases algebraic, $\theta$ in countable set | **VALID** (clean cardinality argument) |
| T2.7 (PE-Avg, Singer) | $\nu_{S_q} \to \mu_T$, rate $O(N^{-1/4}\log N)$ | **VALID in spirit**, proof has computational gaps in §9.3 and tail bound in §2.7 |
| T2.8 (PE-Avg, BC) | Same for Bose–Chowla | **SKETCHED**, "same argument" is misleading (Kloosterman vs Gauss), reference (Katz Ch. 7) wrong |
| T3.3 (PE-Mar, random) | Marginal $\theta_\xi \to \mu_T$ via Stein–Chen | **STRUCTURALLY UNSOUND** — Stein–Chen does not apply to Sidon ensemble |
| T3.4 (PE-Joint-$m$, random) | Joint $m$-CLT via Pemantle–Wilson | **ILL-DEFINED GF**, no published PW result for Sidon |
| T3.5 (PE-Avg, random) | $\nu_S \to \mu_T$ a.s. via McDiarmid | **RATE NOT ESTABLISHED**, McDiarmid does not apply to constrained $\mathcal F_{N,k}$ |
| T3.6 (Joint PE fail, random) | Cardinality vs volume | **VALID** |
| T4.1 (Refined PE') | Synthesis | **PARTIAL** — only T2.4, T2.7 (with fixes), T3.6 hold; T3.3/T3.4/T3.5 do not |

### 5.2 What is genuinely a theorem after this audit

**Theorem 5.1 (Salvaged from W129).** Let $S_q$ be the Singer Sidon set
at $N = q^2 + q + 1$ for $q$ a prime power, restricted to parameters
where $N$ has bounded number of prime factors. Then the empirical
phase distribution restricted to coprime $\xi$,
$$\nu_{S_q}|_{(\mathbb Z/N)^*} = \frac{1}{\phi(N)}\sum_{\xi \in
(\mathbb Z/N)^*}\delta_{\theta_\xi(S_q)},$$
converges weakly to $\mu_{\mathbb T}$ with Wasserstein-1 discrepancy
$$W_1(\nu_{S_q}|_{(\mathbb Z/N)^*}, \mu_{\mathbb T}) = O(N^{-1/4}\log N),$$
via Weil's bound for character sums + Erdős–Turán's inequality.

**Theorem 5.2 (Salvaged from W129).** The full joint phase
distribution $\theta(S) \in \mathbb T^{N-1}$ does *not* converge to
$\mu_{\mathbb T^{N-1}}$ for any Sidon family (algebraic or random), by
cardinality / volume comparison.

These are the two genuine theorems extractable from W129.

### 5.3 What is NOT a theorem after this audit

  - PE-Avg for Bose–Chowla (with the rate $O(N^{-1/4}\log N)$).
  - PE-Avg for random Sidon.
  - PE-Mar for random Sidon (per-$\xi$ marginal CLT).
  - PE-Joint-$m$ for random Sidon at any $m \ge 2$.
  - The "Refined PE' is a theorem" claim (Theorem 4.1 of W129).

These remain *conjectures*, each with plausibility from numerical /
heuristic considerations (e.g., W123) but no rigorous proof.

### 5.4 Pattern: generic-to-pointwise inflation in W129

W126 (audit of W99) found the pattern: generic Li–Vitányi bound inflated
to "for every" pointwise claim via auxiliary anchor selection.

W127 (audit of W100) found: Krawtchouk coercivity "every $k$" claim
inflated from Singer-specific $q$-Vandermonde identity.

W130 (audit of W106) found: average Vereshchagin–Vitányi
inflated to "every constructive family" via missing Singer-rigidity
lemma.

**W137 (this audit) finds**: PE-Avg / PE-Mar / PE-Joint claims for
random Sidon are inflated from per-Singer Gauss-sum-equidistribution
results, via three sketches (Stein–Chen, Pemantle–Wilson, McDiarmid)
none of which actually delivers a proof for the Sidon ensemble.

The pattern is: **borrow a CLT-style tool (Stein–Chen, PW, McDiarmid)
designed for product or weakly-dependent ensembles, declare it applies
to the constrained Sidon ensemble, and claim the rate**. The borrowing
does not produce a theorem because the Sidon constraint is *not weak*
— it changes the measure exponentially.

### 5.5 What W121-A / W121-B chains require, post-audit

To revive the W121 chain *unconditionally*, one needs:

(R-PE-A) **A genuine proof of PE-Avg for random Sidon**: either via a
   log-Sobolev inequality on $\mathcal F_{N,k}$ (open), or via a
   coupling argument that does not destroy Sidon-ness (open), or via
   direct moment computation using Cilleruelo's $L^4$ bounds combined
   with concentration on the slice (partially developed in Tao 2008's
   notes on Sidon, but not at the precision needed).

(R-PE-B) **A pointwise version**: PE-Avg holds for $(1-o(1))$-fraction
   of $\mathcal F_{N,k}$. This requires either:
   - (R-PE-B.i) A concentration-of-measure argument on $\mathcal F_{N,k}$,
     which is currently open.
   - (R-PE-B.ii) A character-theoretic argument showing that *every*
     Sidon set has small phase discrepancy. This would essentially be
     a uniform Weil bound for non-Singer Sidon, which has been claimed
     in Bourgain 2007–2009 for some structured Sidon families but not
     for the full ensemble.

(R-PSH) **Polynomial Sidon homometry** (still open, per W130).

These three remain *separate* open problems. W129 does not resolve any
of them — it sketches (R-PE-A) via three different routes, each with
the issues documented in §3.

---

## §6. Recommendations for next round

(R6.1) **Restate W129 as "PE-Avg for Singer + PE-Joint refutation"**.
   This is what's genuinely proved. Drop the random-Sidon claims, or
   reclassify them as conjectures with numerical support from W123.

(R6.2) **Clean up the Singer-PE-Avg proof**: replace the Pemantle–
   Wilson-style derivation in §9.3 with a direct citation of Adolphson–
   Sperber 1989 or Katz Chapter 3 (not Chapter 7). Make the $\gcd(\xi,
   N) > 1$ tail restriction explicit (prime $q$, $N = q^2+q+1$).

(R6.3) **Identify the right tool for random-Sidon PE-Mar**: not
   Stein–Chen. The natural framework is Chatterjee's *exchangeable
   pairs in non-reversible chains* or *Spectral gap on the slice for
   the Sidon ensemble*. Either requires a sustained 50-page paper.

(R6.4) **Note the W121-B chain status**: not unconditionally proved.
   W121-B holds *only* averaged over the random-Sidon ensemble, and even
   then *only* assuming the gaps in W129 §3 and W106 §5 can be filled.
   The "first algorithmic Erdős conditional only on PSH" claim is
   premature.

(R6.5) **Connect with W133/W128**: W128 (Pila–Wilkie PSH) and W133
   (Mock modular) explore alternative routes to PSH and PE. W137
   confirms that W129 alone does not bypass either; the W121 program
   genuinely needs both PSH (W128 or analytic methods) and PE (a real
   proof, not W129's sketches).

(R6.6) **Numerical verification of T2.7 rate**: W123 went to $N \le 57$.
   With T2.7's $O(N^{-1/4}\log N)$ prediction restricted to coprime
   $\xi$ and prime $q$, run $N \in [100, 10000]$ to verify the rate
   constant. If the empirical rate matches, that's evidence for T2.7
   even though the W129 proof has gaps.

---

## §7. Detailed proofs / counter-considerations

### 7.1 On the Stein–Chen method for Sidon

The Stein–Chen method (Chen 1975, Stein 1986) for Poisson approximation
extends to Gaussian approximation via Stein's equation
$f'(x) - x f(x) = h(x) - \mathbb E[h(Z)]$ for $Z \sim N(0,1)$. The
method requires:

  (a) **Test function regularity**: $h$ bounded and Lipschitz.
  (b) **Random variable structure**: a sum $W = \sum X_i$ with one of:
   - independent $X_i$,
   - exchangeable pairs $(X, X')$,
   - dependency graph with controlled max-degree,
   - size-bias coupling.

For Sidon-conditional Fourier coefficients $\hat 1_S(\xi) = \sum_{s \in
S}\zeta^{-s\xi}$ where $S \sim \text{Unif}(\mathcal F_{N,k})$:

  - The elements $s \in S$ are NOT independent (Sidon constraint).
  - There is no natural exchangeable pair: swapping $s_i$ with $s_i'$
    typically destroys Sidon-ness.
  - The dependency graph has max-degree $k - 1$ (every $s$ depends on
    every other), useless.
  - No size-bias coupling for complex Fourier coefficients.

So Stein–Chen does **not directly apply**. The W129 §9.4 "Janson 1990"
reference is a misattribution — Janson's poisson method for subgraph
counts in $G(n, p)$ is a *different* application of Stein's framework.

To make a Stein-type argument work for Sidon, one would need a *new*
Stein equation tailored to the Sidon slice. This is an open research
direction (cf. Chatterjee 2014 "A short survey of Stein's method"),
not a citation.

### 7.2 On Pemantle–Wilson for random Sidon

Pemantle–Wilson 2013 *Analytic Combinatorics in Several Variables*
develops multivariate saddle-point asymptotics for sequences

$$a_{\mathbf n} = [\mathbf z^{\mathbf n}] F(\mathbf z)$$

where $F = G/H$ with $G, H$ polynomial or analytic, and the asymptotic
is in a *direction* $\mathbf n/\|\mathbf n\| \to \mathbf r$. The
generating function must be *meromorphic in a polydisk* and have a
*smooth (or stratified) singular variety*.

For Sidon ensembles:

  - $|\mathcal F_{N,k}|$ has no known closed-form GF as a function of
    $N$ and $k$.
  - The "Fourier coefficient" GF $F(z; \mathbf w) = \sum_S z^{|S|}
    \prod_j w_j^{\hat 1_S(\xi_j)}$ is not a meromorphic function in
    $\mathbf w$ — it's a sum of exponentials in complex variables.

To recover something like W129's claim, one would need:

  - A 2-variable GF for $|\mathcal F_{N,k}|$ in $(N, k)$, with
    controlled singular structure. (Open.)
  - A joint moment generating function for $(\hat 1_S(\xi_1), \ldots,
    \hat 1_S(\xi_m))$ over $S \sim \text{Unif}(\mathcal F_{N,k})$, with
    accessible asymptotic structure. (Open.)

The W129 invocation is a wishful citation, not an applied theorem.

### 7.3 On McDiarmid for the Sidon slice

McDiarmid's inequality:
$$\Pr(|f(X_1, \ldots, X_n) - \mathbb E[f]| > t) \le 2\exp\left(-\frac{2
t^2}{\sum_i c_i^2}\right)$$
where $|f(\mathbf x) - f(\mathbf x')| \le c_i$ whenever $\mathbf x,
\mathbf x'$ differ only in coordinate $i$, and $X_i$ are independent.

The independence assumption is essential. For the Sidon slice $\mathcal
F_{N,k}$ as a subset of $\binom{\mathbb Z/N}{k}$, the natural
parametrisation is $(s_1, \ldots, s_k)$ with the Sidon constraint, which
*destroys independence*.

Variants for non-independent random variables exist (Talagrand 1995,
Boucheron–Lugosi–Massart 2013), but typically require either:
  - Product structure on slices (e.g., uniform on $\binom{[N]}{k}$ — has
    log-Sobolev with optimal constant).
  - Negative dependence (e.g., balanced random allocations).

For $\mathcal F_{N,k}$, neither structure is known.

The W129 proof writes: "changing one $s_i$ to $s_i'$ changes
$\hat 1_S$ by ..., so $\theta_\xi$ changes by $O(N^{-1/4})$". This
implicitly assumes the move $s_i \to s_i'$ is valid (preserves Sidon).
But for most $s_i'$, the move *destroys* Sidon — and McDiarmid's
inequality has no provision for forbidden moves.

The right framework is the *exchange chain on $\mathcal F_{N,k}$*: a
Markov chain that swaps elements while preserving Sidon, with a spectral
gap bound. This chain's spectral gap is **not known** to be polynomial
in $N$. So McDiarmid-style concentration on $\mathcal F_{N,k}$ is, at
best, a tail bound from a Markov chain with unknown mixing time.

### 7.4 On the Erdős–Turán inequality precise form

The Erdős–Turán inequality (Erdős–Turán 1948) for a sequence $u_1, \ldots,
u_N \in \mathbb R/\mathbb Z$:

$$D_N^*(u_1, \ldots, u_N) \le \frac{C}{M+1} + C\sum_{m=1}^M \frac{1}{m}
\left|\frac{1}{N}\sum_{n=1}^N e^{2\pi i m u_n}\right|,$$

where $D_N^*$ is the star discrepancy and $C$ is an absolute constant
(usually taken as $C = 1$ or $C = 3$ depending on convention; KN 1974
gives $C = 1, 3$).

The bound is **a $W_1$ Wasserstein discrepancy** (after a smoothing)
or **a Kolmogorov–Smirnov-type discrepancy** (without smoothing).
Conversion between the two costs a logarithmic factor.

For W129 §9.3 to derive $W_1(\nu_S, \mu_T) = O(N^{-1/4}\log N)$ from
Erdős–Turán applied with $M = N^{1/4}$, one needs $|E_m| = O(N^{-\alpha
m})$ for some $\alpha > 0$. The Weil bound for individual character
sums gives $|E_m| = O(q^{-(m-1)/2}/\phi(N))$ at *average over $\xi$*,
but the W129 derivation conflates additive and multiplicative
representations of $\hat 1_S(\xi)^m$.

A clean derivation:

(Step 1) For Singer $S_q$, $\hat 1_S(\xi)/\sqrt q = e^{i\theta_\xi}$
   for $\xi \in (\mathbb Z/N)^*$.

(Step 2) The "$m$-th moment" $\sum_\xi e^{im\theta_\xi}$ is a character
   sum of the $m$-th power of a primitive character on $\mathbb
   F_{q^3}^*$.

(Step 3) By Weil's bound (1948, *Sur les courbes algébriques et les
   variétés qui s'en déduisent*) applied to character sums on $\mathbb
   F_{q^3}$, $|\sum_\xi e^{im\theta_\xi}| = O(q)$ for $1 \le m \le q -
   1$, and saturates trivially for $m = q$ (a Hasse–Davenport relation).

(Step 4) So $|E_m| = |\sum_\xi e^{im\theta_\xi}/\phi(N)| = O(q/\phi(N))
   = O(1/q) = O(N^{-1/2})$.

(Step 5) Apply Erdős–Turán with $M = N^{1/2}$ to get $W_1(\nu_S, \mu_T)
   = O(N^{-1/2}\log N)$.

This is actually *sharper* than W129's $O(N^{-1/4}\log N)$! The W129
rate is achievable but the proof writes the wrong moment-counting
identity.

So Theorem 5.1 (this audit's salvage) gives:

**Theorem 5.1' (Cleaner version).** Under the conditions of Theorem 5.1,
$W_1(\nu_{S_q}|_{(\mathbb Z/N)^*}, \mu_{\mathbb T}) = O(N^{-1/2}\log N)$.

This is one of the genuine outputs of the W129 program, suitably
cleaned up.

### 7.5 What is the implicit probability measure on random Sidon?

W129 writes "$S \sim \text{Unif}(\mathcal F_{N,k})$". This is the
*uniform distribution* on the (finite) set of Sidon $k$-subsets of
$\mathbb Z/N$. Important caveats:

  (i) For $k = \Theta(\sqrt N)$ at the Lindström boundary, $\mathcal
   F_{N,k}$ has cardinality $\exp(\Theta(\sqrt N \log N))$ and is *not
   a product space*. It is a "slice" of $\binom{[N]}{k}$.

  (ii) Alternative natural distributions on Sidon sets:
   - **Erdős–Rényi-like**: include each $s \in [N]$ independently w.p.
     $p \sim N^{-1/2}$, then keep only Sidon configurations. Has
     positive probability $\exp(-O(\sqrt N))$ for moderate $N$.
   - **Greedy growth**: at each step, pick $s$ uniformly among elements
     not creating a difference collision. Halts at $|S| = \Theta(\sqrt
     N)$ a.s.
   - **Cilleruelo–Trujillo greedy**: pick $s$ via specific
     character-sum criteria, ensures Lindström tightness.

The three distributions differ in *expected $\nu_S$* and in
*concentration properties*. W129's "Unif" is the most natural for
$K_{\text{phase}}$ analysis but is the *least understood* in terms of
quantitative bounds.

The W129 §3 results are stated for Unif but the methods (Pemantle–
Wilson, Stein–Chen, McDiarmid) would, if they worked, apply to
*independent* or *product* models, *not* to the Unif-on-slice model.

This is a substantive issue: even the statement of "PE-Mar for random
Sidon" is ambiguous about which measure, and the proofs implicitly drift
between measures. A careful version of W129 would *fix* the measure
upfront and rigorously verify each step.

### 7.6 Comparison with Cilleruelo / Tao on random Sidon

Cilleruelo 2010, "Sidon sets in $\mathbb N^d$": establishes upper and
lower bounds on $|\mathcal F_{N,k}|$ via probabilistic + deterministic
arguments. Does *not* analyse phase distribution of $\hat 1_S$ for random
$S$.

Tao 2008 (blog, "The probabilistic method"): discusses Sidon sets at the
Lindström boundary, notes that the natural random model (Erdős–Rényi-
like) gives $|S| \sim (1/\sqrt 2) \sqrt N$ a.s., short of Lindström.
Suggests no published phase-CLT.

Ruzsa 1998, "Solving a linear equation in a set of integers": Fourier-
analytic methods for Sidon sets, magnitude bounds, but not phases.

**Conclusion**: There is no published quantitative phase equidistribution
result for random Sidon sets. W129's Theorems 3.3, 3.4, 3.5 would be
genuinely new — if they were proved. As stated, they are conjectures
with sketched proofs that don't close.

---

## §8. Final summary

### 8.1 What the W129 → W121 chain looks like, post-audit

Before W137:
  - W121-A bound conditional on PE + PSH.
  - W129 claims "Refined PE' is a theorem".
  - W121-A bound therefore conditional only on PSH.

After W137:
  - W121-A bound conditional on PE + PSH.
  - W129 establishes PE-Avg for Singer only (one specific family).
  - W121-A bound's PE input is **for random Sidon**, which W129 does
    not establish.
  - W121-A bound therefore remains conditional on both **PE for random
    Sidon** (open) and **PSH** (open).

In short: W129 does not advance the W121 chain. It produces a clean
side result (Singer PE-Avg) but does not resolve the load-bearing PE
hypothesis.

### 8.2 The four-audit pattern (W126, W127, W130, W137)

Each round-37+ sub-agent (W99, W100, W106, W129) has been audited by a
subsequent round's sub-agent (W126, W127, W130, W137). The consistent
finding:

  - **W99** (Round 32, audited by W126 in R37+): generic-to-pointwise
    inflation via anchor selection.
  - **W100** (Round 32, audited by W127): Krawtchouk coercivity inflated
    from Singer-specific identity.
  - **W106** (Round 34, audited by W130): Vereshchagin–Vitányi average
    inflated to "every constructive family".
  - **W129** (Round 39, audited by W137): PE-Avg for Singer inflated to
    "Refined PE' for both algebraic and random Sidon".

The pattern is the same: **borrow rigorous toolkit (Li–Vitányi /
Krawtchouk / Vereshchagin–Vitányi / Weil-Katz), apply to a constrained
ensemble where the tools don't actually apply, and claim the same rate
as in the unconstrained setting**.

The four audits suggest a *systemic* issue: each sub-agent assumes that
proofs of "for Singer" + "for random over $\binom{[N]}{k}$" suffice for
the Sidon ensemble $\mathcal F_{N,k}$. They don't — the constraint
changes the measure exponentially, and tools designed for
product/independent ensembles produce wrong rates.

### 8.3 The honest state of the W121 / Refined PE program

What is genuinely proved (post-W137):

  (T-Singer-PE-Avg) PE-Avg for Singer, coprime $\xi$, prime-power $q$
   with $\omega(N) = O(1)$, rate $O(N^{-1/2}\log N)$ via Weil + Erdős–
   Turán. (Salvaged from W129 T2.7.)

  (T-Joint-Refute) Full PE-Joint on $\mathbb T^{N-1}$ is false for any
   Sidon family. (W129 T2.4, T3.6.)

What is open:

  (O-RS-PE-Avg) PE-Avg for random Sidon $S \sim \text{Unif}(\mathcal
   F_{N,k})$.

  (O-PE-Mar) Per-$\xi$ marginal CLT for $\hat 1_S(\xi)/\sqrt k$ over
   random Sidon.

  (O-PE-Joint-m) $m$-marginal joint CLT for fixed $m \ge 2$.

  (O-Pointwise-PE) PE-Avg pointwise on $(1-o(1))$-fraction of $\mathcal
   F_{N,k}$.

  (O-PSH) Polynomial Sidon homometry $h(k) = k^{O(1)}$.

W121-A conditional bound stands (per W137 audit), conditional on
{(O-Pointwise-PE), (O-PSH)} — both still open. W121-B chain does *not*
compose pointwise (per W130 + W137).

### 8.4 The forward path

(P8.1) Cleanly publish (T-Singer-PE-Avg) and (T-Joint-Refute) as the
   W129 result. Drop the random-Sidon claims.

(P8.2) Open separate sub-agent (W140?) to tackle (O-RS-PE-Avg) via
   either:
   - Log-Sobolev on the Sidon slice (Bobkov–Götze framework).
   - Spectral gap of an exchange chain on $\mathcal F_{N,k}$.
   - Direct moment computation using Cilleruelo's $L^4$ bounds.

(P8.3) Open separate sub-agent (W141?) to tackle (O-PSH) (already W128
   = Pila–Wilkie, W132 = Gröbner, W133 = Mock modular all attempt this).

(P8.4) Verify (T-Singer-PE-Avg) numerically at $N \in [100, 10000]$;
   compare rate $O(N^{-1/2}\log N)$ vs W129's $O(N^{-1/4}\log N)$. If
   the empirical exponent is $-1/2$, that confirms the cleaned-up
   theorem.

(P8.5) Identify a *separate* per-Sidon PE-Avg statement that doesn't
   require random-Sidon assumptions. E.g., for *Erdős–Turán Sidon sets*
   (which are deterministic, like Singer/BC), establish PE-Avg directly
   via Weil bounds.

---

## §9. Conclusion

W129 (R39) claimed unconditional "Refined PE'" = PE-Avg + PE-Mar +
PE-Joint-$m$ for both algebraic and random Sidon. The W137 audit finds:

(A) **Theorems 2.4 and 3.6** (joint PE refutation) are correct.

(B) **Theorem 2.7** (PE-Avg for Singer) is correct in spirit, but the
W129 derivation in §9.3 conflates additive Plancherel with multiplicative
Weil bounds; a clean version gives rate $O(N^{-1/2}\log N)$ (sharper than
the claimed $O(N^{-1/4}\log N)$).

(C) **Theorem 2.8** (PE-Avg for Bose–Chowla) is sketched with
"same argument" but BC requires different equidistribution input
(Kloosterman vs Gauss); not yet a theorem.

(D) **Theorem 3.3** (PE-Mar for random Sidon via Stein–Chen) is
structurally unsound: Stein–Chen does not apply to the Sidon
constraint, and the cited "Janson 1990" is a misattribution.

(E) **Theorem 3.4** (PE-Joint-$m$ via Pemantle–Wilson) has an
ill-defined generating function; the Pemantle–Wilson framework does
not apply.

(F) **Theorem 3.5** (PE-Avg for random Sidon via McDiarmid) has a
sharpened-variance gap that W129 admits but does not close, and
McDiarmid requires independence which the Sidon slice does not have.

**Net consequence for W121**: W129 does **not** advance the W121-A
chain. The PE input W121 needs (PE-Avg pointwise for random Sidon)
remains conditional. The "first effective algorithmic Erdős conditional
only on polynomial homometry" claim is premature.

**Net consequence for the deep-proof attack**: same pattern as W126,
W127, W130 — sub-agent claims more than the underlying tools
deliver. Each fix produces a smaller, more honest theorem, but the
overall program (Erdős–Sidon $O(1)$ via algorithmic information) has
not advanced past R32.

**Salvageable from W129**:

- **PE-Avg for Singer**, prime-power $q$, $\omega(N) = O(1)$, rate
  $O(N^{-1/2}\log N)$.
- **Refutation of full PE-Joint** on $\mathbb T^{N-1}$ for any Sidon
  family.

These are useful but do not deliver the random-Sidon PE that W121
requires. The right next step is to either (a) prove random-Sidon
PE-Avg via a genuinely new tool (log-Sobolev on $\mathcal F_{N,k}$),
or (b) reformulate W121 to use only algebraic PE inputs (which would
limit the bound to specific algebraic families, weakening the
conclusion).

---

CΛ / Lightman Chang, Independent Researcher
lightman.chang@gmail.com
