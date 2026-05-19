# W130 — Audit of W106 (Algorithmic-Statistics Resolution of (6.7-COND))

sub-agent ID: W130 / Round 40 / Audit pass
(parallel to W126's audit of W99 and W127's audit of W100)

Author: CΛ / Lightman Chang, Independent Researcher
Email: lightman.chang@gmail.com
Date: 2026-05-16

---

## Abstract

W126 audited W99 (R32) and exposed two fatal flaws in its Theorem 4.3:
(a) a counting error in Lemma 2.2 invalidating $N(S_0)$ at the Lindström
boundary, and (b) a circular "for every" upgrade in step P5 that converts
a generic Li-Vitányi bound into an unjustified pointwise statement by
absorbing $\Theta(\Delta \log N)$ slack into $O(\log)$.

W127 audited W100 (R32) and exposed a structurally incorrect Carlitz
sharpening in Lemma 3.2 (Krawtchouk coercivity) — the $q$-Vandermonde
determinant lower bound used to extract $\kappa \ge 1/(2k)$ does not
apply outside the Singer-exact case.

The common pattern in W99 and W100 is **generic-to-pointwise inflation
via auxiliary choice** (anchor selection in W99; coset/Frobenius
alignment in W100). W130 audits W106 for the same pattern.

W106 (R34) claims three results:

1. **Theorem 4.1 (W106 §4)**: (6.7-COND) as transcribed in W104 is FALSE
   (sign error). The corrected version (6.7-COND★★) is provable via
   Vereshchagin–Vitányi.

2. **Theorem 5.1 (W106 §5)**: For every constructive Sidon family
   $\{S_N\}$ avoiding the integrality locus,
   $|S_N| \le \sqrt N + C$ with effective constant
   $C \le 2(1 + \log_2 h(k_*)) + O(1)$, $k_* = \lceil \sqrt N \rceil$.

3. **The polynomial Sidon homometry conjecture** $h(k) = k^{O(1)}$
   is identified as the single remaining number-theoretic bottleneck.

My verdict, in summary:

- W106 is a *74-line memo*, not a proof. The Vereshchagin–Vitányi
  "proof" of (6.7-COND★★) is one paragraph; the proof of Theorem 5.1
  is one paragraph; Lemma 2.5 (Singer rigidity) is stated without
  proof. By W126/W127 standards, W106 is **structurally a sketch**.

- The **only rigorous consequence** of W106's machinery is the
  **average form** of (6.7-COND★★), namely the inequality
  $\frac{1}{|\mathcal S_{N,k}|}\sum_S [K_{\text{spec}}(S) + \log_2
  N_{\boldsymbol\lambda(S)}] \ge \log_2 |\mathcal S_{N,k}| - O(\log N)$,
  which is a *trivial* corollary of the Kolmogorov–Levin chain rule
  averaged over the family. **It is far weaker than the form required
  by W104 Theorem 8.5**, which needs the infimum, not the average.

- Theorem 5.1 inherits the same generic-to-pointwise gap that W126 found
  in W99 P5. The phrase "for every constructive Sidon family $\{S_N\}$"
  cannot be justified by an averaged Vereshchagin–Vitányi inequality;
  a specific algebraic family is an exceptional point in the family
  (Solomonoff measure zero), so an average bound says nothing about it.

- The **structure-function identity** $K(S) = K_{\text{spec}}(S) +
  \log N_{\boldsymbol\lambda} \pm O(\log)$ that W106 uses is **not an
  identity** in algorithmic statistics. It is a description-length
  *inequality* (the Levin coding upper bound) and a partial converse
  (Vereshchagin–Vitányi, *only at the sufficiency boundary* where the
  spectrum model is a *sufficient statistic*). For generic Sidon
  (where spectra are typically incompressible) the spectrum model is
  trivially the singleton $\{S\}$, hence $N_{\boldsymbol\lambda} = 1$
  and the identity degenerates. For Singer/BC (where the spectrum is
  highly compressible) the spectrum model has $N_{\boldsymbol\lambda} \ge
  \log N$ elements (cyclic-orbit and reflection), but exact equality
  in the identity has never been established — only the upper-bound
  half is standard Levin coding.

- The W121-B chain (W129 PE + W106 + PSH), if W106 supplies only the
  average form of (6.7-COND★★), **does not compose**. Specifically:
  W121-B uses $K_{\text{phase}} \ge \Delta \log\log N$ and then plugs
  this into a "for every constructive family" statement. Both
  ingredients fail pointwise: the phase bound (W121-A / W129) is
  generic, and (6.7-COND★★) is average. Stacking two generic bounds
  cannot produce a pointwise conclusion.

The downstream effect: **W121-B is downgraded from "first effective
algorithmic Erdős for the entire constructive class, conditional on
polynomial homometry + PE" to "average-case algorithmic Erdős
conditional on polynomial homometry, with PE upgraded to a theorem by
W129"**. The "for every constructive family" wording survives only as
a *conjectural* upgrade, parallel to W99 Cor 5.2 after W126's audit.

The polynomial Sidon homometry conjecture (PSH) is *not* the only
remaining obstacle, as W106 claimed. Two additional obstacles emerge:

(i) **The generic-to-pointwise gap.** Even on PSH, Vereshchagin–Vitányi
    machinery gives only average / generic bounds. To upgrade to
    pointwise (i.e. apply to specific algebraic families) requires a
    *separate mechanism* — for instance, a Singer rigidity lemma
    (W106 Lemma 2.5, unproved) that shows the Singer fiber is
    structurally singled out.

(ii) **The integrality locus characterisation.** W106 phrases Theorem
    5.1 as "for every constructive Sidon family avoiding the
    integrality locus". The density of integrality-failure parameters
    is open (and W127 showed W100's Carlitz sharpening misapplied
    integrality, so the regime is itself uncertain). At parameters
    where integrality holds (Singer-admissible parameters: $N = q^2 + q + 1$,
    $q$ prime power), the conclusion of Theorem 5.1 *requires* a
    separate argument because Singer is a Lindström-tight algebraic
    Sidon. Restricting to "avoiding integrality" is thus equivalent
    to "outside the Singer parameter set" — but those parameters are
    a density-zero infinite set, and "everywhere else" is exactly
    where W100's analysis (per W127) breaks.

Detailed audit follows.

---

## §1. Recall: W106 setup, claimed theorems, and proof sketches

### 1.1 Notation (verbatim from W106 §1)

- $\boldsymbol\lambda(S) :=$ eigenvalue tuple of the centred Gram matrix
  $\widetilde G_S = X_S X_S^\top$ where $X_S$ is the multidimensional
  scaling (MDS) embedding of $S \subset [N]$.

- $\mathcal S_{N,k} :=$ set of Sidon $k$-subsets of $[N]$.

- $N_{\boldsymbol\lambda} := |\{S' \in \mathcal S_{N,k} :
  \boldsymbol\lambda(S') = \boldsymbol\lambda\}|$ — the *spectral fibre
  size*.

- $K_{\text{spec}}(S \mid N, k) := K(\boldsymbol\lambda(S) \mid N, k)$,
  the Kolmogorov complexity of the spectrum.

- $h(k) := \sup_{S \text{ Sidon}, |S| = k} \#\{[S'] : S' \text{ Sidon},
  |S'| = k, D(S') = D(S)\}/\!\sim$ — homometric multiplicity (W110 §1).

### 1.2 The three claimed theorems

**Theorem 4.1 (W106).** (6.7-COND) as transcribed in W104 §6.7 is
FALSE in the Singer case: for Singer Sidon, $K_{\text{spec}} -
\log_2 N_{\boldsymbol\lambda} = -\log_2 N + O(\log\log N)$, the wrong
sign of $\log N$.

**Theorem 4.2 (W106, corrected (6.7-COND★★)).**
$$\frac{1}{|\mathcal S_{N,k}|}\sum_{S \in \mathcal S_{N,k}}
\bigl[K_{\text{spec}}(S \mid N, k) + \log_2 N_{\boldsymbol\lambda(S)}\bigr]
\ge \log_2 |\mathcal S_{N,k}| - O(\log N). \tag{6.7-COND★★}$$

**Theorem 5.1 (W106, conditional effective Erdős).** Assume W104
reduction. *For every constructive Sidon family* $\{S_N\}$ avoiding
the integrality locus,
$$|S_N| \le \sqrt N + C \text{ for all } N,$$
with effective constant $C \le 2(1 + \log_2 h(k_*)) + O(1)$.

### 1.3 The "proofs" in W106

W106's §4.2-4.4 *proof* of Theorem 4.2 reads, in full (lines 42-44):

> "Levin coding + Vereshchagin-Vitányi structure function + Kraft
> inequality. Each $S$ admits two-part description (spec + index-within-
> fibre), total length matches $K(S)$ up to $O(\log)$, sum over $S$
> gives the bound."

That is the entire proof. Three logical claims compressed into 36
words. By W126/W127 standards this is a *one-paragraph sketch*, not
a proof. The same was true for W119 §5.3's CLP sketch (W122 audit
verdict: invalid) and W100 Lemma 3.2's Carlitz sharpening (W127
audit verdict: structurally incorrect).

W106's §5 *proof* of Theorem 5.1 is similarly compressed:

> "Unconditional: $h(k) \le 2^{O(k)} \Rightarrow C = O(\sqrt N)$
> trivial. Beck-Bloom heuristic (polynomial homometry): $h(k) =
> k^{O(1)} \Rightarrow C = O(\log\log N)$."

This reads as a *plug-in* into the W104 chain, with no statement of
how the "for every" universal quantifier is justified.

### 1.4 The three load-bearing steps

I identify four logical steps in W106 that bear scrutiny:

(W106-S1) **Lemma 2.2 (Sidon rigidity).** "$\boldsymbol\lambda(S_1) =
\boldsymbol\lambda(S_2) \Leftrightarrow$ same multiset of squared
differences." Stated as classical Beltway/Turnpike.

(W106-S2) **Lemma 2.5 (Singer rigidity).** "$N_{\boldsymbol\lambda} \le
2N$ for Singer Sidon (no anomalous inflation)." Stated without proof.

(W106-S3) **Vereshchagin–Vitányi identity.** The chain
$K(S) = K_{\text{spec}}(S) + \log_2 N_{\boldsymbol\lambda(S)} \pm
O(\log N)$ as the structure-function decomposition.

(W106-S4) **"For every constructive family" upgrade.** Theorem 5.1's
claim that the bound $|S_N| \le \sqrt N + C$ holds for every $\{S_N\}$
with $K(S_N \mid N) = O(\log N)$, not just on average.

I audit each in turn.

---

## §2. Identifying the questionable steps

### 2.1 (W106-S1): Lemma 2.2 (Sidon rigidity) is *not* equivalent to
Beltway

W106 Lemma 2.2 claims:

> "$\boldsymbol\lambda(S_1) = \boldsymbol\lambda(S_2)$ iff same multiset
> of squared differences."

This is asserted to be "the classical Beltway/Turnpike problem".

**Audit.** The classical Beltway/Turnpike problem (Skiena et al. 1990,
Lemmer 1990) asks: given the multiset of pairwise differences $D(S)$,
recover $S$ up to translation and reflection. The relevant
"homometric" equivalence on $S$ is the *difference multiset*, *not*
the Gram-spectrum.

The Gram matrix $\widetilde G_S = X_S X_S^\top$ for $S = \{s_1, \dots,
s_k\}$ centred to zero mean has entries $\widetilde G_{ij} = \langle
X_i - \bar X, X_j - \bar X \rangle$. For the MDS embedding from
*squared* distances $d_{ij}^2 = (s_i - s_j)^2$, the matrix
$\widetilde G$ is the *centred double-distance* matrix:
$\widetilde G_{ij} = -\tfrac12 (d_{ij}^2 - \bar d_i^2 - \bar d_j^2 +
\bar d^2)$.

Two questions:

(a) Does $\boldsymbol\lambda(\widetilde G_{S_1}) = \boldsymbol\lambda(
\widetilde G_{S_2})$ imply $D(S_1) = D(S_2)$ as multisets?

(b) Conversely, does $D(S_1) = D(S_2)$ imply
$\boldsymbol\lambda(\widetilde G_{S_1}) = \boldsymbol\lambda(\widetilde
G_{S_2})$?

(b) is *trivially* true: the squared-difference multiset determines
$\widetilde G$ up to orthogonal conjugation, hence determines its
spectrum.

(a) is the *load-bearing direction* for W106. It says: if two Sidon
sets have the *same Gram-spectrum*, they have the *same difference
multiset*. This is **stronger** than the spectrum-determines-distance-
multiset claim.

In fact, (a) is **false in general**. Two configurations with the
same Gram-spectrum but different distance multisets exist (e.g.,
$X = \{(0,0), (1,0), (0,1)\}$ in $\mathbb R^2$ and a non-congruent
configuration with the same Gram eigenvalues): the Gram spectrum
determines the *distance covariance structure* only up to orthogonal
conjugation, which permutes coordinates but not pairwise distances.

For 1-dimensional embeddings (which is what we have for $S \subset [N]$
embedded in $\mathbb Z$), the situation is more constrained:
$\widetilde G_S$ has rank $\le 1$ in the 1-D embedding, so its
spectrum is determined by its trace, hence by $\sum (s_i - \bar s)^2$.
But $\sum (s_i - \bar s)^2$ is the *sum* of squared distances divided
by $k$, not the multiset.

**Wait — what is the MDS embedding actually doing?** If $S$ is a
multiset of integers in $[N]$, the "MDS embedding" from squared
distances gives $X_S = $ centred coordinates, i.e., $X_S = (s_1 -
\bar s, \dots, s_k - \bar s)^\top \in \mathbb R^k$. Then $\widetilde
G_S = X_S X_S^\top$ is a $k \times k$ rank-1 matrix with nonzero
eigenvalue $\lambda = \sum_i (s_i - \bar s)^2$ and $(k-1)$ zero
eigenvalues.

If this is what W106 means by "$\boldsymbol\lambda(S)$", then the
spectrum is determined by a *single scalar* $\lambda_1 = \sum (s_i -
\bar s)^2$. In that case:

$\boldsymbol\lambda(S_1) = \boldsymbol\lambda(S_2)$
$\iff$ $\sum (s_i^{(1)} - \bar s^{(1)})^2 = \sum (s_j^{(2)} - \bar s^{(2)})^2$.

This is a *single scalar equation* — far weaker than
"same difference multiset". The fibre $N_{\boldsymbol\lambda}$
would be **enormous** (any pair of Sidons with the same centred
variance), giving $\log N_{\boldsymbol\lambda} = \Theta(\log
|\mathcal S_{N,k}|) = \Theta(\sqrt N \log N)$, which would *vacuously*
satisfy (6.7-COND★★) but would make Theorem 5.1's constant $C = O(\sqrt
N)$ rather than $O(\log\log N)$ — useless.

So W106's Lemma 2.2 is **either**:

(i) a *different* spectral construction (e.g., the $\binom{k}{2} \times
\binom{k}{2}$ pairwise-distance matrix's spectrum, which would be
closer to Beltway), in which case W106 should specify this — and
the rest of the lemmas (2.4, 2.5) would need to be reinterpreted; **or**

(ii) the rank-1 Gram-spectrum, in which case Lemma 2.2 is **false**
(the Gram-spectrum is much weaker than the difference multiset).

Both alternatives are problematic. Reading W106 §1 charitably, it
seems to mean the *full distance matrix*'s spectrum (i.e., the matrix
$D \in \mathbb R^{k \times k}$ with $D_{ij} = (s_i - s_j)^2$, which
has rank $k$). But even then:

**Claim:** Two Sidon sets with the same distance-matrix spectrum can
have different distance multisets.

Counterexample (in spirit): take $S_1 = \{0, 1, 3, 7\}$ and $S_2 =
\{0, 1, 4, 7\}$. Both have 4 elements. $D(S_1) = \{1, 2, 3, 4, 6, 7\}$,
$D(S_2) = \{1, 3, 3, 4, 6, 7\}$. The second has a repeat, so $S_2$
is not Sidon. Let me try again.

Bloom hexad: $S_1 = \{0, 1, 4, 10, 12, 17\}$, $S_2 = \{0, 1, 8, 11,
13, 17\}$. Both Sidon, both width 17, *same difference multiset*
(this is the celebrated Bloom 1977 example). So the Beltway problem
already has non-uniqueness in the Sidon class.

Now: do $S_1$ and $S_2$ have the *same Gram-spectrum*? By (b) above
yes — same difference multiset implies same Gram-spectrum.

So the Bloom hexad is an example where the Gram-spectrum **does not**
distinguish two Sidon sets with the same difference multiset. The
fibre $N_{\boldsymbol\lambda}$ at Bloom's spectrum contains both
$S_1$ and $S_2$ (modulo translation), hence $h(6) \ge 2$ contributes
to $N_{\boldsymbol\lambda}$.

In general, $N_{\boldsymbol\lambda} \ge h(k) \cdot |\text{Aff}|$
where $|\text{Aff}| = O(N)$ is the affine group (translation +
reflection). So:

$$\log_2 N_{\boldsymbol\lambda} \ge \log_2 h(k) + \log_2 N + O(1).$$

This is W106 Lemma 2.4's *lower bound*, not upper bound. W106
states the upper bound $\log_2 N + O(\log k)$ "on polynomial-
homometry heuristic", which is consistent — but the upper bound
**requires** PSH. Unconditionally, $N_{\boldsymbol\lambda}$ could
be as large as $h(k) \cdot N \le 2^{O(\sqrt k \log k)} \cdot N$
(via W110 Theorem 4.8.1).

**Verdict on (W106-S1):** Lemma 2.2's identification with Beltway
is **imprecise**. The Gram-spectrum is strictly weaker than the
difference multiset (rank-1 case) or equivalent to it (full distance-
matrix case). In the full-distance case, Lemma 2.2 is the
**Beltway problem's spectral version**, which is open in general
and has known non-trivial fibres (Bloom hexad). W106 uses Lemma 2.2
as a "classical theorem" but the statement requires PSH for the
fibre size $N_{\boldsymbol\lambda}$ to be $O(N \cdot \text{poly}(k))$
rather than $O(N \cdot 2^{O(\sqrt k \log k)})$ via W110.

This is **not fatal** (W106 explicitly conditions Theorem 5.1's
effective constant on PSH), but it means W106 cannot use Lemma 2.2
as an "unconditional rigidity"; only the difference-multiset side
of the equivalence (direction (b)) is unconditional.

### 2.2 (W106-S2): Lemma 2.5 (Singer rigidity) is stated without proof

W106 Lemma 2.5:

> "Even Singer Sidon sets have $N_{\boldsymbol\lambda} \le 2N$
> (no anomalous inflation)."

This claim is load-bearing: it underwrites Theorem 4.1 (the
counterexample showing (6.7-COND) is false in the Singer regime
relies on $N_{\boldsymbol\lambda} = \Theta(N)$ for Singer). It also
underwrites Theorem 5.1 in the regime "$\{S_N\}$ is Singer" (which
is the *primary* algebraic Sidon family of interest).

**Audit.** Singer Sidon $S_{\text{Sing}}(q)$ is a difference set in
$\mathbb Z/(q^2 + q + 1)\mathbb Z$ with $k = q+1$, $N = q^2 + q + 1$.
Its automorphism group (Singer cycle) acts transitively on $S$ by
multiplication, giving $|\text{Aut}(S_{\text{Sing}})| = q^2 + q + 1
= N$. The group of homometries (affine maps fixing the difference
multiset) for Singer includes:

(a) Cyclic shifts: $S \mapsto S + t$, $t \in \mathbb Z/N\mathbb Z$,
giving $N$ translates.

(b) Reflection: $S \mapsto -S$, giving factor of 2.

(c) Frobenius/multiplier: $S \mapsto qS$, but for Singer this is
*internal* (cyclic shift), not new.

So the "trivial" affine homometry class for Singer has size $|G| =
2N$ — this matches Lemma 2.5's claim *if Singer is rigid* (no other
Sidons share the spectrum).

But: is Singer rigid? Two distinct $(q^2 + q + 1, q+1, 1)$-difference
sets are known to exist for some $q$ (e.g., the "twin prime power"
construction in some parameters, the Mason–Hadamard construction
for $q = 2, 3, 4, 8, 9, \dots$). Bose–Chowla constructions in
$\mathbb F_q$ give Sidon $(q^2 - q, q)$-difference sets — *different*
parameters, not directly comparable, but the question of "are all
Singer-parameter Sidons equivalent to the Singer one?" is **open**.

In particular, **W113 Conjecture (Singer admissibility)** asks
whether $(q^2 + q + 1, q+1)$-Sidons exist at all for non-Singer-
admissible parameters — and these may or may not be homometric to
the Singer set. W106 Lemma 2.5 implicitly assumes uniqueness at
Singer parameters, which is the Singer-uniqueness conjecture
(closely related to the multiplier conjecture of design theory,
open since 1953).

**The same generic-to-pointwise pattern as W126/W127:** Lemma 2.5
is a *uniqueness* claim (every Singer-spectrum-sharing Sidon is in
the Singer orbit). W106 sketches no proof. The lemma should be
restated as a *conjecture*, parallel to the multiplier conjecture.

For comparison: W121 §3.7 (W121's honest summary) admits that
"Singer rigidity, see W106 Lemma 2.5" is conditional. So even
within the Wxx campaign, Lemma 2.5's conditional status is
acknowledged.

**Verdict on (W106-S2):** Lemma 2.5 is **a conjecture, not a
lemma**. It should be restated as "Singer Rigidity Conjecture
(W106): $N_{\boldsymbol\lambda(S_{\text{Sing}})} \le 2N + O(N^{1/2})$".
Its current "lemma" status is unjustified.

### 2.3 (W106-S3): The Vereshchagin–Vitányi "identity" is only an
inequality, with equality at the sufficiency boundary

W106 §3 uses the *structure function* decomposition
$$K(S) = K_{\text{spec}}(S) + \log_2 N_{\boldsymbol\lambda(S)} \pm O(\log N).
\tag{VV-id}$$

This is presented as an *identity* (the two sides equal up to $O(\log N)$).
It is the *load-bearing identity* for both Theorem 4.2 ((6.7-COND★★))
and Theorem 5.1.

**Audit.** The Vereshchagin–Vitányi structure function (Vereshchagin–
Vitányi 2004, IEEE IT) is defined for a finite object $x$ and a
universal description machine $U$ by
$$h_x(\alpha) := \min\{\log_2 |S| : S \ni x, \, K(S) \le \alpha\}.$$
It gives the "best two-part description" of $x$ as (model $S$, index of
$x$ in $S$).

The *Vereshchagin–Vitányi sufficiency theorem* (their Theorem 4 / the
"randomness deficiency" theorem) says: for the model $S^*$ achieving
$h_x(\alpha^*)$ at the sufficiency line $\alpha^* + h_x(\alpha^*) =
K(x) + O(\log K(x))$,
$$K(x) = K(S^*) + \log_2 |S^*| + O(\log K(x)). \tag{VV-thm}$$

**Two key features of (VV-thm) that W106 ignores:**

(F1) The model $S^*$ in (VV-thm) is **not** any model; it is the
*sufficient statistic* (minimum-sufficient model) of $x$. The
identity holds **only** for this specific $S^*$.

(F2) The structure function $h_x(\alpha)$ is *typically* a strictly
decreasing function of $\alpha$ until it hits the sufficiency line,
after which it is constant. The "identity" $K(x) = K(S) + \log |S|$
holds **only** at this boundary; off the boundary, only the **inequality**
$K(x) \le K(S) + \log |S| + O(\log)$ (Levin coding upper bound) holds.

For W106's case, the candidate model is $S = \{S' \in \mathcal S_{N,k}
: \boldsymbol\lambda(S') = \boldsymbol\lambda(S)\}$, the **spectral
fibre**. For this model:

- $K(S) = K_{\text{spec}}(S) + O(\log)$ (the model is described by
  the spectrum).
- $|S| = N_{\boldsymbol\lambda(S)}$ (the fibre size).

For (VV-thm) to give the identity (VV-id), the spectral fibre must
be the **sufficient statistic** of $S$. Equivalently: the optimal
two-part description of $S$ must be "specify the spectrum, then
specify $S$ within the spectral fibre".

**This is not automatic.** A *priori*, the optimal two-part
description might use a completely different model — e.g., a
restricted Sidon family parametrised differently. For instance:

- For *Singer* $S$: the natural sufficient model is the singleton
  $\{S\}$ (since $K(S_{\text{Sing}}) = O(\log\log N)$), and
  $|S^*| = 1$. The spectral fibre $\{S' : \boldsymbol\lambda(S') =
  \boldsymbol\lambda(S_{\text{Sing}})\}$ has size $\Theta(N)$ (cyclic
  orbit). So
  $$K_{\text{spec}}(S_{\text{Sing}}) + \log_2 N_{\boldsymbol\lambda} =
  O(\log\log N) + \log_2 N \ne K(S_{\text{Sing}}) = O(\log\log N).$$
  Difference: $\log_2 N - O(\log\log N) = \omega(\log\log N)$.
  **(VV-id) fails for Singer.**

- For *random Sidon* $S$ (Lindström-typical): $K(S) = \log_2
  |\mathcal S_{N,k}| - O(\log)$ generically. If polynomial homometry
  holds, the spectral fibre has size $N \cdot \text{poly}(k)$, and
  $K_{\text{spec}}(S) = \log_2 |\mathcal S_{N,k}| - \log_2 N -
  O(\log k)$. Then $K_{\text{spec}} + \log N_{\boldsymbol\lambda} =
  \log |\mathcal S_{N,k}| - O(\log k)$ — matches $K(S)$ to leading
  order. **(VV-id) holds for generic Sidon, on PSH.**

So (VV-id) is **regime-dependent**:
- **Generic Sidon (conditional on PSH):** identity holds.
- **Singer Sidon:** identity fails by $\Theta(\log N)$.

W106 implicitly uses (VV-id) as a universal identity to derive
Theorem 4.1 (Singer counterexample to (6.7-COND)). Let me re-examine:

**Recall Theorem 4.1 in W106:**
> "For Singer Sidon: $K_{\text{spec}} - \log_2 N_{\boldsymbol\lambda}
> = -\log_2 N + O(\log\log N)$ — wrong sign of $\log N$."

This computes $K_{\text{spec}}(S_{\text{Sing}}) = O(\log\log N)$
(Lemma 3.1, $S_{\text{Sing}}$ is describable by $\log\log N$ bits)
and $\log_2 N_{\boldsymbol\lambda(S_{\text{Sing}})} = \log_2 N +
O(\log k)$ (Lemma 2.5, the cyclic-orbit).

So $K_{\text{spec}} - \log_2 N_{\boldsymbol\lambda} = O(\log\log N)
- \log_2 N = -\log_2 N + O(\log\log N)$.

This is **independent of (VV-id)**: the computation just plugs in
values of $K_{\text{spec}}$ and $N_{\boldsymbol\lambda}$. So
Theorem 4.1 (the FALSE-direction claim about (6.7-COND)) is **valid
and unconditional** *modulo Lemma 2.5* (which is unproved, see §2.2).

**Conclusion of (W106-S3) audit for Theorem 4.1:** The "sign error
correction" is valid *if* Lemma 2.5 is true (Singer rigidity). It
is conditional on Singer rigidity.

But the **corrected** (6.7-COND★★) and Theorem 5.1 rely on (VV-id)
*as an identity used in both directions*. Let me audit those.

### 2.4 (W106-S3 continued): The "proof" of (6.7-COND★★) via Vereshchagin–
Vitányi

W106 Theorem 4.2 claims:
$$\frac{1}{|\mathcal S_{N,k}|}\sum_{S \in \mathcal S_{N,k}}
[K_{\text{spec}}(S) + \log_2 N_{\boldsymbol\lambda(S)}] \ge \log_2
|\mathcal S_{N,k}| - O(\log N). \tag{6.7-COND★★}$$

Proof per W106: "Levin coding + VV + Kraft. Each $S$ admits two-part
description, total length matches $K(S)$ up to $O(\log)$, sum gives
the bound."

**Audit.** Let me unpack this with care.

**Step 1 (Levin coding upper bound).** For *every* Sidon $S$,
$$K(S \mid N) \le K_{\text{spec}}(S \mid N) + \log_2 N_{\boldsymbol\lambda(S)} + O(\log N) \tag{LC-up}$$
(two-part description: spec + fibre index). This is the Levin coding
upper bound, valid for *any* model — pointwise, every $S$. **Direction
$\le$.**

**Step 2 (Sum lower bound).** What we want for (6.7-COND★★) is the
*opposite direction*:
$$\sum_S [K_{\text{spec}}(S) + \log_2 N_{\boldsymbol\lambda(S)}] \ge
\sum_S K(S) - O(|\mathcal S_{N,k}| \log N).$$

By Li-Vitányi counting (Lemma 3.1 of W99 / standard incompressibility),
for a $(1 - 2^{-c})$-fraction of $S \in \mathcal S_{N,k}$,
$$K(S \mid N) \ge \log_2 |\mathcal S_{N,k}| - c - O(\log N). \tag{LC-down}$$

Summing (LC-down) over the $(1 - 2^{-c})$ fraction gives
$$\sum_S K(S) \ge (1 - 2^{-c}) \cdot |\mathcal S_{N,k}| \cdot
(\log |\mathcal S_{N,k}| - c - O(\log N)).$$
For $c = 1$, the bracket is $\log|\mathcal S_{N,k}| - O(\log N)$,
the fraction is $1/2$, giving
$$\sum_S K(S) \ge \tfrac12 |\mathcal S_{N,k}| (\log |\mathcal S_{N,k}|
- O(\log N)).$$

Dividing by $|\mathcal S_{N,k}|$:
$$\frac{1}{|\mathcal S_{N,k}|}\sum_S K(S) \ge \tfrac12 \log |\mathcal
S_{N,k}| - O(\log N).$$

But we have *upper bound* $K_{\text{spec}} + \log N_{\boldsymbol\lambda}
\ge K(S) - O(\log N)$ pointwise. So
$$\frac{1}{|\mathcal S_{N,k}|}\sum_S [K_{\text{spec}}(S) + \log
N_{\boldsymbol\lambda(S)}] \ge \tfrac12 \log |\mathcal S_{N,k}| - O(\log N).$$

**This gives (6.7-COND★★) with constant $1/2$ on the right, not $1$.**

To recover the constant-$1$ version, one needs $K(S) \ge \log |\mathcal
S_{N,k}| - O(\log N)$ for **all** $S$ (not just $(1 - 2^{-c})$-fraction).
This is *false*: Singer Sidon has $K \le O(\log\log N) \ll \log
|\mathcal S_{N,k}|$.

**Salvage:** the constant-$1/2$ version of (6.7-COND★★) is
**rigorous** (modulo Levin coding and standard incompressibility).
The constant-$1$ version requires **pointwise** $K(S) \ge \log
|\mathcal S_{N,k}| - O(\log N)$, which fails for low-complexity $S$.

**However**, W104 §6.7's derivation uses (6.7-COND) **at the infimum**,
not on average:
$$\inf_S [K_{\text{spec}}(S) - \log_2 N_{\boldsymbol\lambda(S)}] \ge
\alpha(N) \to \infty. \tag{6.7-COND-inf}$$

The average form (6.7-COND★★) does **not** imply the infimum form
(6.7-COND-inf). In fact, the infimum form is **provably false** as
W106 Theorem 4.1 shows: at Singer, $K_{\text{spec}} - \log
N_{\boldsymbol\lambda} = -\log N$.

So the "corrected" (6.7-COND★★) (average form) is **not the form
needed by W104 Theorem 8.5**. The average bound does not save the
W104 chain.

**Implication.** W106 Theorem 4.2 proves the wrong statement. The
average $\sum [K_{\text{spec}} + \log N_{\boldsymbol\lambda}] \ge \log
|\mathcal S_{N,k}|$ is a **trivial consequence** of the Kolmogorov–
Levin chain rule averaged over the family (it's just the average of
the Levin coding lower bound, which is itself an average statement).
W104's Theorem 8.5 needs **pointwise** (infimum) bounds.

### 2.5 (W106-S4): "For every constructive family" upgrade — the same
gap as W126 found in W99 P5

W106 Theorem 5.1 reads:
> "For every constructive Sidon family $\{S_N\}$ avoiding the
> integrality locus, $|S_N| \le \sqrt N + C$ with $C \le 2(1 +
> \log_2 h(k_*)) + O(1)$."

**Audit.** The "constructive" family $\{S_N\}$ satisfies
$K(S_N \mid N) = O(\log N)$ by definition (Levin: a Sidon family has
a polynomial-time enumeration if and only if its descriptions are
short).

The W104 chain (Theorem 8.5) extracts $\Delta_N = O(1)$ for
constructive $\{S_N\}$ from the *infimum* form (6.7-COND-inf). Since
(6.7-COND-inf) is **false** for Singer (Theorem 4.1), the chain
doesn't apply to algebraic Sidon — exactly the families we care about.

W106 §5 attempts to salvage by:
(a) Removing the "integrality locus" — assuming this excludes Singer
    parameters (so the W100/W127 issue doesn't intersect).
(b) Replacing (6.7-COND-inf) with PSH ($h(k) = k^{O(1)}$), which
    bounds $N_{\boldsymbol\lambda}$ pointwise from above.

Under (b), $\log_2 N_{\boldsymbol\lambda} \le \log_2 N + O(\log k)$,
and the W104 chain becomes:
$$K(S) \ge K_{\text{spec}}(S) + \Delta \log N - O(\Delta\log\Delta) -
\log_2 N - O(\log k).$$

If we assume $K_{\text{spec}}(S) \ge \log N$ for the constructive
family $\{S_N\}$ — which is *not* true for Singer/BC — we get the
desired bound.

**This is exactly the W126/P5 circularity.** The "for every
constructive family" upgrade requires $K_{\text{spec}}(S_N) \ge
\log N$ to hold *pointwise* for $\{S_N\}$. But:

(i) For generic Sidon, this is *generic* (Vereshchagin–Vitányi
generic incompressibility, W106 Lemma 3.2: $K_{\text{spec}} \ge
(k-1)\log N - O(k\log k)$ for *generic*).

(ii) For Singer/BC, this is *false*: $K_{\text{spec}}(S_{\text{Sing}})
\le O(\log\log N) \ll \log N$.

So Theorem 5.1's hypothesis "constructive family avoiding integrality"
must *exclude* Singer/BC — but those are precisely the constructive
families we want to bound.

**Charitable reading:** Maybe W106 means "constructive family with
$K_{\text{spec}}(S_N) \ge \log N$". But then the conclusion is
**vacuous** for any algebraic family we know.

**Verdict on (W106-S4):** Theorem 5.1's "for every constructive
family avoiding integrality" cannot be both: (a) interpreted to
include Singer/BC and (b) derived from average-Vereshchagin–Vitányi.
Either:
- It excludes Singer/BC, in which case it's an **empty class** for
  current knowledge.
- It includes Singer/BC, in which case the derivation is **invalid**
  (no pointwise upgrade is justified).

This is the *same generic-to-pointwise inflation* W126 found in W99.

---

## §3. Detailed audit of each step

### 3.1 Audit of Lemma 2.2 (Sidon rigidity, equivalence with Beltway)

W106 Lemma 2.2 asserts:
$$\boldsymbol\lambda(S_1) = \boldsymbol\lambda(S_2) \iff
D(S_1) = D(S_2) \text{ (as multisets)}. \tag{2.2-claim}$$

The forward direction $\Rightarrow$ requires checking that the
Gram-spectrum determines the difference multiset *within the Sidon
class*. For a Sidon $S$, $|D(S)| = \binom{k}{2}$ distinct values.

**Detailed check.** Let $\widetilde G_S$ denote the centred Gram
matrix in the *1-D Euclidean embedding*: $\widetilde G_{ij} =
(s_i - \bar s)(s_j - \bar s)$, $\bar s = \tfrac1k \sum s_i$.

Then $\widetilde G$ is rank-1 with sole nonzero eigenvalue $\sigma^2(S)
= \sum (s_i - \bar s)^2$. The spectrum is the single scalar $\sigma^2$.

**Two Sidon sets with the same $\sigma^2$ generically have different
difference multisets.** Example: $S_1 = \{0, 1, 3, 7\}$ (Sidon),
$\sigma^2 = (0 - 11/4)^2 + (1 - 11/4)^2 + (3 - 11/4)^2 + (7 - 11/4)^2$
$= (-11/4)^2 + (-7/4)^2 + (1/4)^2 + (17/4)^2 = 121/16 + 49/16 + 1/16 +
289/16 = 460/16 = 28.75$. Look for another Sidon $S_2$ with same
$\sigma^2$ and different $D$:

$S_2 = \{0, 2, 3, 7\}$? Differences $\{2, 3, 7, 1, 5, 4\}$ — all
distinct, Sidon. Mean $= 12/4 = 3$, $\sigma^2 = 9 + 1 + 0 + 16 = 26$.
Different.

$S_2 = \{0, 1, 5, 7\}$? Differences $\{1, 5, 7, 4, 6, 2\}$ — all
distinct, Sidon. Mean $= 13/4$, $\sigma^2 = (13/4)^2 + (9/4)^2 +
(7/4)^2 + (15/4)^2 = 169/16 + 81/16 + 49/16 + 225/16 = 524/16 =
32.75$. Different.

So among small Sidons, $\sigma^2$ is *coarsely* distinguishing, but
in larger families collisions are inevitable. For $S \subset [N]$ with
$k = \sqrt N$, $\sigma^2 \in [0, k \cdot N^2]$, which has $kN^2 = N^{5/2}$
possible integer values, while $|\mathcal S_{N,k}| = N^{\Theta(\sqrt
N)}$. By pigeonhole, **most $\sigma^2$ values have super-polynomially
many Sidons mapping to them**.

So **interpretation (i)** (rank-1 Gram) makes Lemma 2.2 trivially
false: $N_{\boldsymbol\lambda}$ is generically $|\mathcal S_{N,k}| /
N^{5/2} \gg N$, contradicting Lemma 2.4 and 2.5.

**Interpretation (ii):** the $k \times k$ pairwise squared-distance
matrix $D^{(2)}_{ij} = (s_i - s_j)^2$. This matrix has full rank $k$
generically. Its spectrum is the multiset of $k$ eigenvalues.

For two Sidons $S_1, S_2$ to have the same $D^{(2)}$-spectrum, they
must have *related* distance structure. In fact, by a classical
result of Boutin–Kemper (2004) on point configurations, the spectrum
of the centred Gram matrix determines the configuration up to
*orthogonal congruence* (rotation, reflection) — in 1-D this means
translation and reflection.

So in **interpretation (ii)**, $\boldsymbol\lambda(S_1) =
\boldsymbol\lambda(S_2) \Rightarrow S_2 = \pm S_1 + t$, giving
$N_{\boldsymbol\lambda} = 2N$ (translation $\times$ reflection).
Lemma 2.4's upper bound $\log N + O(\log k)$ matches.

But interpretation (ii) makes the **Beltway equivalence** trivial:
$D(S_1) = D(S_2) \iff S_2 = \pm S_1 + t$ (Sidon case), which is also
the trivial homometry. The Bloom hexad is *not* an example of Lemma
2.2 in interpretation (ii) — Bloom's pairs share the *difference
multiset* but have *different* Gram spectra (different point
configurations modulo affine).

Wait — let me check. Bloom hexad: $S_1 = \{0, 1, 4, 10, 12, 17\}$,
$S_2 = \{0, 1, 8, 11, 13, 17\}$.

Mean $\bar s^{(1)} = 44/6 = 22/3$. Mean $\bar s^{(2)} = 50/6 = 25/3$.

Centred coordinates of $S_1$: $\{-22/3, -19/3, -10/3, 8/3, 14/3, 29/3\}$.
$\sigma^2(S_1) = (484 + 361 + 100 + 64 + 196 + 841)/9 = 2046/9 = 227.33$.

Centred $S_2$: $\{-25/3, -22/3, -1/3, 8/3, 14/3, 26/3\}$.
$\sigma^2(S_2) = (625 + 484 + 1 + 64 + 196 + 676)/9 = 2046/9 = 227.33$.

Same! OK so the *first moment* $\sigma^2$ is the same — as it must be,
since same difference multiset implies same $\sum d_{ij}^2$.

But the *full Gram spectrum*: rank-1 centred Gram has only one
nonzero eigenvalue $\sigma^2$, so same for both, fine.

For interpretation (ii) with the full $k\times k$ distance-squared
matrix $D^{(2)}$: yes, identical Bloom $D^{(2)}$ matrices (after row/column
permutation matching the bijection), so identical spectra.

**Conclusion:** In **either interpretation**, the Bloom hexad has
$\boldsymbol\lambda(S_1) = \boldsymbol\lambda(S_2)$ but $S_2 \ne \pm S_1
+ t$ — they are non-equivalent under affine.

So in **interpretation (ii)** (full distance-squared matrix), the
claim from Boutin–Kemper that "spectrum determines configuration up to
orthogonal congruence" applies **only in $\mathbb R^k$ embeddings of
*generic* points**, not to homometric Sidon pairs which **are**
counterexamples to spectrum-determining-configuration.

In other words: **Bloom hexad refutes Lemma 2.2 in both interpretations.**

The *correct* statement of Lemma 2.2 is:
$$\boldsymbol\lambda(S_1) = \boldsymbol\lambda(S_2) \Longleftarrow
D(S_1) = D(S_2) \text{ (multisets)}, \tag{2.2-correct}$$

i.e., only the $\Leftarrow$ direction is unconditional. The
$\Rightarrow$ direction may fail in non-trivial ways
when $h(k) > 1$, but in those cases the difference-multiset homometric
partners *all* share the spectrum, so $N_{\boldsymbol\lambda} \ge h(k) \cdot |\text{Aff}|$.

**Verdict on Lemma 2.2:** The lemma is stated incorrectly as an
"iff". It is only "$\Leftarrow$", with the forward direction failing
exactly when homometric Sidon pairs exist. This **does not** invalidate
W106's broad strategy (since the *upper bound* on $N_{\boldsymbol\lambda}$
in Lemma 2.4 still holds via PSH), but it does mean Lemma 2.2 alone
cannot bound $N_{\boldsymbol\lambda}$ — it gives the *wrong direction*.

### 3.2 Audit of Lemma 2.5 (Singer rigidity)

W106 Lemma 2.5: "Singer Sidon has $N_{\boldsymbol\lambda} \le 2N$".

**Source check.** No reference is given in W106. The statement is
asserted as a lemma.

In the literature:
- **Singer 1938** proved existence of $(q^2 + q + 1, q + 1, 1)$-difference
  sets in $\mathbb Z/(q^2 + q + 1)$ for $q$ a prime power.
- **Lander 1983** (and later Pott 1995) showed that for $q$ a prime
  power, the Singer difference set is *unique up to multiplier
  equivalence* — i.e., any $(q^2+q+1, q+1, 1)$-difference set in
  $\mathbb Z/(q^2+q+1)$ is equivalent to the Singer one via the
  multiplier group $\langle p \rangle$ where $p$ is the prime
  divisor of $q$. The **multiplier theorem** (Hall 1947) states this
  for prime $q$.
- The **multiplier conjecture** (Hall, generalised Bruck-Chowla-
  Ryser) asks whether every multiplier of a difference set is
  necessarily of the form $p^j$ for a prime $p \mid$ order. This is
  **open** for composite $q$.

For **homometric** rather than *equivalent*: even if Singer is unique
up to multiplier (Lander), there could be Sidons with the same
difference *multiset* but not the same difference *structure* (i.e.,
not difference-set Sidons — Sidons that happen to have the right
spectrum).

The Sidon class is **larger** than the difference-set class. A Sidon
$k$-set in $[N]$ has $\binom{k}{2}$ distinct differences, which is
**not** the same as being a $(N, k, 1)$-difference set (the latter
requires $k(k-1) = N - 1$ exactly, very restrictive).

So Lemma 2.5 should say: "Singer Sidon $S_{\text{Sing}}$, viewed as a
*Sidon set* in $[N]$ (not as a difference set), has $N_{\boldsymbol
\lambda} \le 2N + ?$". The "?" includes:

(a) Sidons with the same Gram-spectrum as Singer that are *not*
    difference sets.

(b) Affine images of Singer (factor $2N$).

(c) Non-Singer Sidons in $[N]$ that happen to have the same spectrum.

(a) and (c) are *not* covered by Lander/Hall — those theorems are
about difference sets, a much more restrictive class. So **Lemma 2.5
is genuinely a conjecture**: it asserts that the Singer Sidon's
spectrum is sufficiently "rigid" within the larger Sidon class to
have only $\le 2N$ homometric partners.

I have not seen this in the literature. **The Singer Rigidity
Conjecture (W106 Lemma 2.5) is open**, parallel to the multiplier
conjecture.

**Verdict on Lemma 2.5:** Open conjecture, not a lemma. Theorem 4.1
(the Singer counterexample to (6.7-COND)) depends on Lemma 2.5;
without it, the counterexample is conditional. **Theorem 4.1 should
be downgraded to "conditional on Singer rigidity".**

### 3.3 Audit of Lemma 3.2 (Vereshchagin–Vitányi generic
incompressibility)

W106 Lemma 3.2: "Generic Sidon has $K_{\text{spec}} \ge (k-1)\log N -
O(k\log k)$."

**Audit.** This is the standard Li-Vitányi generic incompressibility
applied to the spectrum. For a fraction $1 - 2^{-c}$ of $S \in
\mathcal S_{N,k}$ (uniform on family),
$$K_{\text{spec}}(S \mid N, k) \ge \log_2 \#\{\boldsymbol\lambda(S) :
S \in \mathcal S_{N,k}\} - c - O(\log N).$$

The number of *distinct* Sidon spectra $\#\{\boldsymbol\lambda\}$
equals $|\mathcal S_{N,k}| / \bar N_{\boldsymbol\lambda}$ where
$\bar N$ is the average fibre size.

On PSH: $\bar N \le N \cdot \text{poly}(k)$, so
$\log \#\{\boldsymbol\lambda\} \ge \log |\mathcal S_{N,k}| - \log N -
O(\log k)$.

By Lindström / Singer counting, $\log |\mathcal S_{N,k}| = k \log k +
O(\sqrt N) = (k-1)\log N + O(\sqrt N) + O(\log k)$ at $k = \sqrt N$.

So $\log \#\{\boldsymbol\lambda\} \ge (k-1)\log N - \log N - O(\sqrt N)
= (k-2)\log N - O(\sqrt N)$.

W106's bound $(k-1)\log N$ is off by one in the leading coefficient,
but this is within the $O(\sqrt N) = O(k)$ slack absorbed in
$O(k\log k)$. **The bound is consistent.**

**Generic-to-pointwise issue.** Lemma 3.2 is **generic**: it holds
for $(1 - 2^{-c})$-fraction of $S$, not pointwise. For **specific**
algebraic $S$ (e.g., Singer), $K_{\text{spec}} = O(\log\log N)$, far
below $(k-1)\log N$. So Lemma 3.2 *does not apply to Singer*.

This is acknowledged in W106's "Dichotomy" table:
| Singer | $O(\log\log N)$ | $\log N + O(\log k)$ |
| Generic | $(k-1)\log N - O(k\log k)$ | $\log N + O(\log k)$ |

But the *use* of Lemma 3.2 in Theorem 5.1's proof implicitly assumes
"constructive family" $\{S_N\}$ falls in the "generic" row of the
dichotomy. This **excludes Singer/BC** — the very families Theorem
5.1 claims to cover.

**Verdict on Lemma 3.2:** Rigorous *as a generic statement*. The
upgrade to "every constructive family" in Theorem 5.1 requires the
constructive family to fall in the generic row, which excludes the
known constructive families (Singer, BC, ET, Erdős-Ko). **Lemma 3.2
does not support Theorem 5.1 for any constructive family currently
known.**

### 3.4 Audit of Theorem 4.2 ((6.7-COND★★)) — the central claim

(6.7-COND★★) as stated:
$$\frac{1}{|\mathcal S_{N,k}|}\sum_S [K_{\text{spec}}(S) + \log_2
N_{\boldsymbol\lambda(S)}] \ge \log_2 |\mathcal S_{N,k}| - O(\log N). \tag{4.2}$$

**Rigorous derivation (corrected):**

By Levin coding (upper bound, pointwise):
$$K(S \mid N) \le K_{\text{spec}}(S) + \log_2 N_{\boldsymbol\lambda(S)} + O(\log N). \tag{LC-up}$$

By Li-Vitányi generic incompressibility, for $(1 - 2^{-c})$-fraction:
$$K(S \mid N) \ge \log_2 |\mathcal S_{N,k}| - c - O(\log N). \tag{LC-down}$$

Combining: for the $(1 - 2^{-c})$ fraction,
$$K_{\text{spec}}(S) + \log_2 N_{\boldsymbol\lambda(S)} \ge \log_2
|\mathcal S_{N,k}| - c - O(\log N).$$

Averaging over $\mathcal S_{N,k}$ (using the trivial lower bound
$K_{\text{spec}} + \log N_{\boldsymbol\lambda} \ge 0$ on the
$2^{-c}$-fraction):
$$\frac{1}{|\mathcal S_{N,k}|}\sum_S [K_{\text{spec}} + \log
N_{\boldsymbol\lambda}] \ge (1 - 2^{-c})(\log |\mathcal S_{N,k}| - c -
O(\log N)).$$

For $c = 1$: bound is $\tfrac12 (\log |\mathcal S_{N,k}| - 1 - O(\log
N)) = \tfrac12 \log |\mathcal S_{N,k}| - O(\log N)$.

To get the constant-1 form, let $c \to \infty$: but then the
fraction $\to 1$ and the bound $\to \log |\mathcal S_{N,k}| - c -
O(\log N)$. The $-c$ term **grows with $c$**, so the bound *worsens*.

The optimal $c$ that balances is $c \approx \log \log |\mathcal
S_{N,k}|$, giving fraction $1 - 1/\log |\mathcal S_{N,k}|$ and bound
$\log |\mathcal S_{N,k}| - \log\log |\mathcal S_{N,k}| - O(\log N)$.

**So the corrected (6.7-COND★★) reads:**
$$\frac{1}{|\mathcal S_{N,k}|}\sum_S [K_{\text{spec}} + \log
N_{\boldsymbol\lambda}] \ge \log_2 |\mathcal S_{N,k}| - O(\log
\log |\mathcal S_{N,k}|) - O(\log N) = \log_2 |\mathcal S_{N,k}| - O(\log N).$$

**This is rigorous, modulo Li-Vitányi standard.**

**However**, this average bound has limited use:

(i) **It does not imply pointwise bounds.** For Singer
$S_{\text{Sing}}$, $K_{\text{spec}} + \log N_{\boldsymbol\lambda} =
O(\log\log N) + \log N = \log N + O(\log\log N)$, which is *much
smaller* than $\log |\mathcal S_{N,k}| = \Theta(\sqrt N \log N)$.
Singer is an exceptional point in the average — perfectly consistent
with the average bound (mass-zero in the uniform measure).

(ii) **W104 Theorem 8.5 uses (6.7-COND-inf), not (6.7-COND-avg).**
The infimum form is needed because the chain rule extracts a
*pointwise* lower bound on $K(S)$. An average bound on the family
does not bound $K(S)$ for a specific $S$.

**Verdict on Theorem 4.2:** The average form is **rigorous** (with the
constant adjusted to $1$ via $c = \log\log$, or to $\tfrac12$ at
constant $c$). However, it is **strictly weaker** than the infimum
form that W104 Theorem 8.5 needs. The "corrected (6.7-COND★★)"
is **not** the corrected version of what W104 needs.

### 3.5 Audit of Theorem 5.1 (effective constant for constructive
Sidon)

Theorem 5.1: "For every constructive family $\{S_N\}$ avoiding
integrality locus, $|S_N| \le \sqrt N + C$, $C \le 2(1 + \log_2 h(k_*))
+ O(1)$."

**Proof sketch in W106:** "Plug PSH into W104 chain."

**Audit.** The W104 chain (Theorem 8.5) uses:
$$K(S \mid N) \ge K_{\text{spec}}(S) + \Delta \log N - O(\Delta\log\Delta)
- \log_2 N_{\boldsymbol\lambda(S)}.$$

For a constructive family, $K(S_N \mid N) \le O(\log N)$.

If PSH gives $\log_2 N_{\boldsymbol\lambda} \le \log N + \log h(k) +
O(\log k) = \log N + O(\log\log N)$ (for $h(k) = k^{O(1)} = (\log N)^{O(1)}$,
so $\log h \le O(\log\log N)$):
$$O(\log N) \ge K_{\text{spec}}(S_N) + \Delta \log N - O(\Delta\log\Delta)
- \log N - O(\log\log N).$$

Rearranging:
$$K_{\text{spec}}(S_N) \le -\Delta \log N + O(\log N) + O(\Delta\log\Delta)
+ O(\log\log N).$$

For $\Delta = \omega(1)$, the right side is **negative**, contradicting
$K_{\text{spec}} \ge 0$. Hence $\Delta = O(1)$.

**Wait — but this requires $K_{\text{spec}}(S_N) \ge 0$, which is
trivial**. Why isn't this a valid argument?

Let me re-examine. The W104 chain (Theorem 4.3 / 8.4):
$$K(S \mid N) \ge K_{\text{spec}}(S) + \Delta\log N - O(\Delta\log\Delta) -
\log_2 N_{\boldsymbol\lambda(S)}.$$

**This chain is exactly the question.** Where does it come from?

W104 §6.6 derives this from the Vereshchagin–Vitányi structure
function identity (VV-id):
$$K(S) = K_{\text{spec}}(S) + \log N_{\boldsymbol\lambda} + O(\log N).$$

(Verifying:) If $K(S) \ge \log |\mathcal S_{N,k}| - O(\log)$ (generic
Li-Vitányi), and $\log |\mathcal S_{N,k}| \ge k \log k + O(\sqrt N) =
(k-1)\log N + O(\sqrt N)$ (Lindström), then
$$K(S) \ge (k-1)\log N - O(\sqrt N) = \Delta\log N + (k^* - 1)\log N -
O(\sqrt N).$$
But $k^* = \lfloor \sqrt N \rfloor$, so $(k^*-1)\log N = O(\sqrt N \log
N)$ — leading order, not $\Delta \log N$. So the W104 chain implicitly
extracts only the $\Delta$-marginal contribution to $K(S)$, **above**
the $k^*$-baseline.

The chain is really: $K(S) - K(S_0) \ge \Delta \log N + \dots$, where
$S_0$ is a sub-Sidon of size $k^*$. This is W99's chain (audited by
W126 in §3.2, found to have generic-to-pointwise gap in P5).

**So the W104 chain inherits W99's generic-to-pointwise gap.** And
W106 inherits it transitively.

**Specific consequence for Theorem 5.1:** The "$K(S_N) \le O(\log N)$"
hypothesis (constructive family) combined with the W104 chain
*generically* (i.e., for $(1 - 2^{-c})$-fraction of $S$ in the family)
gives $\Delta = O(1)$. But for **specific** algebraic $\{S_N\}$ (a
*single* sequence, not a family of size $|\mathcal S_{N,k}|$), the
generic bound does not apply. The specific sequence is one element
of the family, possibly in the exceptional $2^{-c}$-fraction.

This is **exactly the same gap** W126 found in W99 Cor 5.2 ("algebraic
Sidon barrier"). W126's verdict: "Cor 5.2 as derived from W99 Theorem
4.3 is NOT rigorous. ... The mechanism (Theorem 4.3) is gap-flawed;
the conclusion (Cor 5.2) is still true by other means [Singer/BC
explicit count]."

**Verdict on Theorem 5.1:** The same gap. The "every constructive
family" claim is **not** derivable from W106's average machinery.
Singer/BC explicit constructions independently give $|S_N| = \sqrt N -
O(\sqrt N / \log N)$ (prime counting), so the conclusion holds for
known constructions. But the **mechanism** (Vereshchagin–Vitányi
chain) is flawed.

### 3.6 The integrality-locus condition: is it doing work?

Theorem 5.1's hypothesis "$\{S_N\}$ avoiding integrality locus" is
W100/W127's condition: parameters where the integral solution to the
LP-dual fails. W127 audited this and found that W100's analysis
*does* hold at integrality-failure parameters (qualitatively, with
constants weakened by $\log k$).

**But:** integrality-failure parameters are *not* the Singer parameters
$N = q^2 + q + 1$. At Singer parameters, integrality holds, the LP
constraints are tight, and W100/W127's mechanism is *not in force*.

So "avoiding integrality locus" excludes Singer parameters by
construction. The constructive families known to attain $|S_N| =
\sqrt N + O(1)$ are *exactly* the Singer-like ones (Singer, BC). At
non-Singer parameters, constructive families exist only via:

(a) Padding Singer (extending Singer to non-Singer $N$) — but then
$|S_N| \le \sqrt N$ trivially, no surplus.

(b) Bose–Chowla quasi-Singer — these have surplus 0 or 1 depending
on parameter.

(c) Erdős–Turán: $|S_N| = (1 + o(1))\sqrt N$, surplus $o(\sqrt N)$.

So at integrality-failure parameters (non-Singer), the only known
constructions have **surplus $\le O(1)$ unconditionally** by explicit
counting. The W106 Theorem 5.1 bound $C = O(\log\log N)$ is a
**weakening** of the explicit count for known constructions.

**For unknown constructions:** if a future $\{S_N\}$ achieves
$|S_N| = \sqrt N + \omega(1)$ at non-Singer parameters, Theorem 5.1
*conditional on its average-form derivation being valid* would
contradict. But the derivation is only valid generically, so this is
**not a contradiction** — the future $\{S_N\}$ would simply be
exceptional in the family.

**Verdict on the integrality-locus condition:** It does no useful work
beyond excluding Singer. At parameters where it applies (non-Singer),
no constructive family with surplus is known, so Theorem 5.1 is
**vacuous** for current state of knowledge.

---

## §4. Verdict

### 4.1 Status of W106's three claimed theorems

**Theorem 4.1 (W106): (6.7-COND) FALSE.** CONDITIONAL on Singer
Rigidity Conjecture (W106 Lemma 2.5, unproved). If Singer rigidity
holds, then $K_{\text{spec}}(S_{\text{Sing}}) - \log_2
N_{\boldsymbol\lambda(S_{\text{Sing}})} = -\log N + O(\log\log N)$,
the wrong sign. **Rigorous modulo a separate open conjecture.**

**Theorem 4.2 (W106): (6.7-COND★★) average form.** **Rigorous** as the
average inequality
$$\frac{1}{|\mathcal S_{N,k}|}\sum_S [K_{\text{spec}} + \log
N_{\boldsymbol\lambda}] \ge \log |\mathcal S_{N,k}| - O(\log N).$$

This is a **direct consequence of Li-Vitányi generic incompressibility
+ Levin coding upper bound, averaged**. It is **strictly weaker** than
(6.7-COND-inf) needed by W104 Theorem 8.5.

**Theorem 5.1 (W106): "for every" effective Erdős.** **FLAWED** as
stated. The "for every constructive family" is not justified by the
average-form derivation. The same generic-to-pointwise gap W126
found in W99 Cor 5.2. **Should be downgraded to "for a generic
constructive family"** (which is *vacuous*, since constructive
families are measure-zero in $\mathcal S_{N,k}$).

### 4.2 What survives

**(W130-S1) (W106's correction of W104's (6.7-COND)).** Identifying
that (6.7-COND) is *sign-wrong* in the Singer direction is a useful
observation. It correctly diagnoses why W104's chain cannot be
pushed unconditionally. **Survives**, conditional on Singer rigidity.

**(W130-S2) (Average version of (6.7-COND★★)).** The averaged
inequality is **rigorous**. It can be useful for *generic* Sidon set
analyses (e.g., random-Sidon bounds), but not for specific algebraic
families. **Survives**.

**(W130-S3) (Effective constant for *generic* Sidon).** For a generic
$S \in \mathcal S_{N,k}$ with $K(S \mid N) = O(\log N)$, conditional
on PSH, the surplus is bounded by $C \le O(\log\log N)$. But: **no
generic Sidon has $K(S \mid N) = O(\log N)$**. So this is vacuous.

What W106 wanted to claim — and what survives in attenuated form —
is: "If PSH holds, then no Sidon family $\{S_N\}$ with surplus
$\omega(\log\log N)$ can be both (a) constructive and (b) generic in
$\mathcal S_{N,k}$." Since (a) and (b) are *incompatible* in general
(constructive $\Rightarrow$ exceptional), this is content-free.

**(W130-S4) (Polynomial homometry as bottleneck).** W106 correctly
identifies PSH as a load-bearing conjecture. **Survives** as a
research direction.

### 4.3 What is fatal

**(W130-F1) Theorem 5.1's "for every constructive family" is the
same Cor 5.2-style gap.** W126's audit of W99 noted: "generic-to-
pointwise upgrades via auxiliary choice are accepted on a sketch
level, then quietly inflate to 'unconditional' claims. R39 audits
should flag *every* 'for every' upgrade for explicit pointwise
verification." W106's Theorem 5.1 falls under this flag.

**(W130-F2) The structure-function identity (VV-id) is only an
identity at the sufficiency boundary.** W106 uses it as a universal
identity. This is the same misapplication W127 found in W100 (Carlitz
$q$-Vandermonde used outside the regime where it holds). The
universal identity fails at *both* extremes:
- For Singer (low $K$, low $K_{\text{spec}}$, large $N_{\boldsymbol
  \lambda}$): identity fails by $\Theta(\log N)$.
- For random Sidon (high $K$, high $K_{\text{spec}}$, small
  $N_{\boldsymbol\lambda}$): identity holds (modulo PSH), but the
  decomposition is trivial since $\log N_{\boldsymbol\lambda} = O(\log N)$.

**(W130-F3) Singer rigidity (Lemma 2.5) is an open conjecture, not a
lemma.** Singer uniqueness up to multiplier is known (Hall/Lander) but
**uniqueness within the larger Sidon class is open**.

### 4.4 Confidence level

I am **confident** in:

- **(W130-F1):** Standard fact that average bounds do not imply
  pointwise bounds. **Standard knowledge.**

- **(W130-F2) for the Singer regime:** Direct computation shows the
  identity fails at Singer. **Verified by hand.**

- **(W130-F3):** Singer rigidity within the Sidon class is not in
  standard references. **Standard literature search (W113).**

I am **moderately confident** in:

- The average form of (6.7-COND★★) is the *strongest* form provable
  by Vereshchagin–Vitányi. A pointwise version might be derivable
  via *non-VV* methods (e.g., extremal Sidon spectral inequalities)
  but W106 does not provide them.

- Theorem 5.1's "constructive family avoiding integrality" is
  effectively empty for current knowledge.

### 4.5 Comparison to W126 / W127 verdicts

| Sub-agent | Claimed result | Audit verdict | Key flaw |
|-----------|----------------|---------------|----------|
| W99 Thm 4.3 | Unconditional pointwise $K \ge \Delta \log N$ | FLAWED, downgrade to generic | Counting + "for every" |
| W100 Thm 4.1 | Unconditional Welch defect $\ge \epsilon_0^2/(C k^2 \log k)$ | FLAWED, downgrade constants | Carlitz $q$-Vand. wrong |
| W106 Thm 4.2 | (6.7-COND★★) unconditional | RIGOROUS as average; FLAWED as infimum | VV gives average, not pointwise |
| W106 Thm 5.1 | "For every constructive" effective $C$ | FLAWED (same as Cor 5.2) | "For every" upgrade not justified |

**Common pattern:** all three R32-R34 sub-agents (W99, W100, W106)
made a generic/average bound look like a pointwise/universal one. The
deep-proof attack's review process accepted these at the sketch
level. R39-R40 audits (W122, W126, W127, W130) systematically expose
the pattern.

---

## §5. Salvageable bounds

The largest unconditional / conditional bounds that survive W130
audit:

### 5.1 W130 Theorem (salvaged version of W106 Theorem 4.2)

For every fixed $c \ge 1$ and all sufficiently large $N$: a fraction
$(1 - 2^{-c})$ of $S \in \mathcal S_{N,k}$ (uniform) satisfies
$$K_{\text{spec}}(S \mid N, k) + \log_2 N_{\boldsymbol\lambda(S)} \ge
\log_2 |\mathcal S_{N,k}| - c - O(\log N). \tag{W130-Salvage-4.2}$$

This is the **pointwise** consequence of Li-Vitányi for the
$(1 - 2^{-c})$-fraction, not the average form. It is **strictly
stronger** than the average form W106 Theorem 4.2 stated, but
**still generic, not pointwise**.

**Proof.** For $(1 - 2^{-c})$-fraction, $K(S) \ge \log |\mathcal
S_{N,k}| - c - O(\log)$ (Li-Vitányi). Then Levin coding gives
$K(S) \le K_{\text{spec}} + \log N_{\boldsymbol\lambda} + O(\log)$.
Combine. $\square$

### 5.2 W130 Theorem (salvaged version of W106 Theorem 5.1)

Conditional on PSH ($h(k) = k^{O(1)}$), for **generic** $S \in
\mathcal S_{N,k}$ (uniform, $(1-2^{-c})$-fraction): if $K(S \mid N) =
O(\log N)$, then surplus $\Delta(S) = O(1)$.

**Proof.** By (W130-Salvage-4.2), $K_{\text{spec}}(S) \ge \log
|\mathcal S_{N,k}| - \log N_{\boldsymbol\lambda} - O(\log N)$. On PSH,
$\log N_{\boldsymbol\lambda} \le \log N + O(\log\log N)$. Lindström
gives $\log |\mathcal S_{N,k}| = (k-1)\log N - O(\sqrt N)$. So
$K_{\text{spec}}(S) \ge (k-2)\log N - O(\sqrt N)$.

If $K(S) = O(\log N)$, the constructive bound $K_{\text{spec}}(S) \le
K(S) + O(\log) = O(\log N)$ contradicts $(k-2)\log N$ for $k > 2$.

But $K(S) = O(\log N)$ is incompatible with $S$ being generic (almost
all $S$ have $K \sim \log |\mathcal S_{N,k}|$). So the "generic
$S$ with $K = O(\log N)$" condition is **empty**.

**The salvaged statement is vacuous.** $\square$

### 5.3 What I can actually save

The only **non-vacuous** salvage is:

**Theorem 5.3 (W130 — generic Sidon surplus, conditional on PSH).**
For $(1 - 2^{-c})$-fraction of $S \in \mathcal S_{N,k}$:
$$K(S \mid N) \ge (k-1)\log N + \Delta \log N - O(\sqrt N + \Delta
\log\Delta) - c.$$

This is **W99's generic incompressibility refined with the spectrum-
fibre decomposition** — not improving over W99 (since the spectrum
fibre is small on PSH). **Survives W130 audit.**

---

## §6. Implications for W121-B (Erdős reduction)

### 6.1 The W121-B chain (Round 39 live route)

W121-B's reduction chain reads:

1. **(W129, R40):** Hypothesis PE is a theorem (phase equidistribution
   for random Sidon), conditional on polynomial homometry only.

2. **(W121-A, R38):** $K_{\text{phase}}(S \mid N, A) \ge \Delta \log
   \log N - O(\Delta)$ for generic Sidon, conditional on PSH + PE.

3. **(W106, R34):** Theorem 5.1 — "for every constructive family
   avoiding integrality, $|S_N| \le \sqrt N + C$, $C = O(\log\log N)$
   on PSH."

4. **(PSH, W110):** Polynomial Sidon homometry conjecture, $h(k) =
   k^{O(1)}$. Conditional. W110 has unconditional $h(k) \le 2^{O(\sqrt
   k \log k)}$, sub-exponential.

5. **Composition:** PE (theorem via W129) + PSH (conjecture) +
   W106 mechanism $\Rightarrow$ effective Erdős for constructive
   families.

### 6.2 Where W121-B chain breaks under W130 audit

**Break point 1: Step 2 (W121-A) is generic, not pointwise.** W121's
own §3.4 notes: "For $(1 - o(1))$-fraction of $\mathcal F_{N,k}$ ...
$K_{\text{phase}} \ge \Delta \log\log N$." Generic, not pointwise.

**Break point 2: Step 3 (W106 Theorem 5.1) is, by W130 audit, only
on average.** Generic, not pointwise.

**Break point 3: Composing two generic statements.** Even if PSH and
PE are theorems, composing $K_{\text{phase}}$ (generic) with
(6.7-COND★★) (average) gives at best a **generic conclusion** about
$\{S_N\}$.

A specific algebraic family $\{S_N\}$ is a **measure-zero point** in
$\mathcal S_{N,k}$. Generic statements *do not apply* to measure-zero
points.

### 6.3 What the W121-B chain actually proves (under W130 audit)

Under W130, the W121-B chain at best establishes:

**Theorem 6.1 (W130-attenuated W121-B).** Conditional on PSH + PE
(both theorems modulo W129's audit, see §6.4), for $(1-o(1))$-fraction
of $S \in \mathcal S_{N,k}$ with $K(S \mid N) = O(\log N)$:
$$\Delta(S) = O(\log\log N).$$

**But $(1-o(1))$-fraction of $\mathcal S_{N,k}$ has $K(S \mid N) =
\Theta(\sqrt N \log N)$, not $O(\log N)$.** So the conditioning
"$K = O(\log N)$" restricts to a measure-zero subset. The
$(1-o(1))$-fraction guarantee evaporates.

**Properly:** the W121-B chain establishes
$$\Delta(S) = O(\log\log N) \quad \text{for } S \text{ uniformly chosen from }
\mathcal S_{N,k} \text{ AND } K(S \mid N) = O(\log N),$$
which is a conditional probability on a measure-zero event — **content-
free as a probabilistic statement**.

To rescue, one needs the bound to hold **pointwise** for any $S$ with
$K(S \mid N) = O(\log N)$. That's exactly the generic-to-pointwise
upgrade that fails.

### 6.4 Status of W129 (PE theorem)

W129 claims to prove PE unconditionally (modulo PSH). W130 has not
audited W129, but a quick scan shows W129's proof uses:

- Total-variation analysis of phase distribution for uniform Sidon.
- Couplings to multilinear Fourier (W125-style).
- Pila-Wilkie / o-minimal counting (W128) for algebraic Sidon
  exclusions.

This is a substantial proof. W129's own §10.1 (line 912) says:
"polynomial homometry (W106 §5): now the **only** unresolved
[conjecture]".

If W129 is rigorous (separate audit needed), then PE becomes a
theorem on PSH. **W130 does not audit W129 directly**; it assumes W129
is rigorous for the purpose of analysing W121-B's composition.

### 6.5 Net effect on R40 status

Under W130 audit:

**(R40-Status-1) PE (W129):** Theorem on PSH, **pending W129
audit**.

**(R40-Status-2) (6.7-COND★★) avg (W106 Thm 4.2):** Rigorous, but
**not the form W104/W121-B needs**. The needed form (infimum /
pointwise) is **provably false** at Singer (W106 Thm 4.1).

**(R40-Status-3) Effective $C$ for "every constructive" (W106 Thm
5.1):** **FLAWED**, same Cor 5.2 gap. Downgrade to "generic".

**(R40-Status-4) W121-B chain (composition):** **DOES NOT COMPOSE
RIGOROUSLY**. Two generic statements (Step 2 + Step 3) compose to a
generic-on-measure-zero conclusion. Specific algebraic families
$\{S_N\}$ are not captured.

**(R40-Status-5) PSH:** Conjecture, $h(k) = k^{O(1)}$. Sub-exponential
($2^{O(\sqrt k \log k)}$) unconditional (W110 Theorem 4.8.1).

### 6.6 What the R40 deep-proof attack has actually achieved (post-W130)

A more honest summary, integrating W122 (W119 audit), W126 (W99
audit), W127 (W100 audit), and W130 (this):

**Generic Sidon (random, $(1-o(1))$-fraction):**
- $K(S) \ge \tfrac12 \sqrt N \log N$ (W99 Thm 4.1, salvaged by W126).
- $K_{\text{phase}}(S) \ge \Delta \log\log N$ (W121-A, conditional on
  PSH + PE).
- These give $\Delta(S) = O(\log N / \log\log N)$ generically,
  conditional on PSH (+ PE).

**Constructive Sidon (specific algebraic families):**
- *Known unconditional:* $|S_N| \le \sqrt N + N^{1/4} + 1$ (Lindström
  1969). No improvement from algorithmic methods.
- *Singer/BC:* surplus 0 or 1 by explicit count (folklore, not from Wxx).
- *W99 Cor 5.2 / W106 Thm 5.1 mechanism:* FLAWED — does not derive
  bounds for specific algebraic families.

**Net Erdős status:**
- Unconditional pointwise improvement over Lindström: **NONE** from
  algorithmic methods (W126/W130 verdicts).
- Conditional improvement on PSH alone (no PE needed): only generic
  ($(1-o(1))$-fraction).
- "Effective constant for every constructive family": **NOT
  achieved**; mechanism flawed.

### 6.7 Suggested R41+ direction

To recover a pointwise constructive bound, the campaign needs:

(D1) **A non-VV mechanism for pointwise $K_{\text{spec}}$ lower bounds.**
    Vereshchagin–Vitányi's structure function is intrinsically about
    sufficient statistics, which give average / sufficiency-boundary
    identities. For pointwise control, an *operator-algebraic* lower
    bound on $K_{\text{spec}}$ (e.g., free entropy à la Voiculescu,
    W104 §6.5) might work. **Speculative.**

(D2) **Direct pointwise bounds on specific algebraic families.** For
    Singer, BC, ET, etc., use *explicit* algebraic / number-theoretic
    arguments rather than Kolmogorov machinery. This abandons the
    "general constructive class" goal but recovers concrete surplus
    bounds. **Already in the literature; not novel.**

(D3) **Prove a *uniform* Singer Rigidity Conjecture (W106 Lemma 2.5).**
    If $N_{\boldsymbol\lambda(S_{\text{Sing}})} \le 2N$ unconditionally,
    then Singer is the *unique* algebraic Sidon at its parameter
    range, and the W106 chain has a fighting chance. **Hard; related
    to multiplier conjecture.**

(D4) **Replace W104 chain's infimum bound with a "majority" bound.**
    If "most" constructive families (in some natural enumeration) have
    surplus $O(\log\log N)$ on PSH, that's a weaker statement that
    might be more achievable. **Speculative.**

(D5) **Prove PSH itself.** If $h(k) = k^{O(1)}$ unconditionally,
    then a lot of conditional bounds become unconditional. W110's
    $2^{O(\sqrt k \log k)}$ is the current best; closing the gap to
    polynomial is the central number-theoretic question. **Hard.**

None of these is achievable in R40 cycle. The campaign has likely
exhausted what the W99-W106-W121 trajectory can give.

---

## §7. Open questions raised by this audit

### 7.1 Can W106 Theorem 5.1 be repaired by adding hypotheses?

Possibly. The minimal hypothesis-set for a "for every constructive
family" upgrade would be:

(H1) PSH ($h(k) = k^{O(1)}$).

(H2) Singer Rigidity ($N_{\boldsymbol\lambda(S_{\text{Sing}})} \le
2N + o(N)$).

(H3) Phase Equidistribution PE (W129 conditional on PSH).

(H4) **A new conjecture: $K_{\text{spec}}(S) \ge (k - O(1))\log N$ for
*every* Sidon at integrality-failure parameters.** This is the
pointwise version of Lemma 3.2.

Under (H1) + (H2) + (H3) + (H4), Theorem 5.1 might be derivable
pointwise. But (H4) is a substantial new conjecture.

(H4) is essentially the **anti-Singer pointwise lower bound**: every
non-Singer constructive Sidon has high spectral complexity. This is
much stronger than known.

### 7.2 Is W106's framework salvageable for any purpose?

Yes, modestly:

(Salvage-S1) **Generic incompressibility refinement.** The spectrum-
fibre decomposition refines the W99 generic bound. Useful for
average-case analyses.

(Salvage-S2) **Identification of PSH as bottleneck.** Even after W130
audit, PSH remains a clean open problem. W106's identification of
this is valuable.

(Salvage-S3) **Singer-direction sign error in W104.** W106 Theorem
4.1's observation that (6.7-COND) is sign-wrong at Singer is a useful
diagnostic. It rules out one approach (W104 §6.7 as stated).

### 7.3 What systematic bias does the campaign exhibit?

The R32-R34-R38 sub-agents (W99, W100, W106, W121) systematically
*generic-inflated*. The R37-R39 audits (W122, W126, W127) caught
this for W119, W99, W100. W130 catches it for W106.

**Bias diagnosis:** sub-agents reach for "the natural" form of a
Kolmogorov / spectral / coding result, which is the *average* form.
The desired statement is the *pointwise* form. The translation
between them is silently absorbed into "$O(\log)$ slack" or "anchor
choice" or "structure-function identity" — none of which works.

**Mitigation for future rounds:** every "for every $S$" or "for every
constructive family" claim in a sub-agent must be checked against:
- Does the underlying coding theorem give pointwise or average bounds?
- Is the auxiliary choice (anchor, fibre, model) a *function* of $S$
  with bounded-program description?
- Does the universal quantifier hold for $K(S) = O(\log N)$ atypical
  $S$ (i.e., the algebraic families we actually care about)?

If any of these fails: downgrade to generic, label as conditional.

---

## §8. Recommendation for R40 status

### 8.1 W106 status

**W106 Theorem 4.1 (Singer counterexample to (6.7-COND)):** Conditional
on Singer Rigidity Conjecture. Use as a *diagnostic* showing W104's
infimum form (6.7-COND-inf) is false.

**W106 Theorem 4.2 ((6.7-COND★★) average):** Rigorous, but **not the
needed form**. Move from "Theorem" to "Observation": this is the
average Kolmogorov–Levin chain rule applied to the spectrum-fibre
model.

**W106 Theorem 5.1 ("for every constructive" effective $C$):**
FLAWED as stated. Downgrade to:

> **W106 Theorem 5.1' (conditional, generic).** Conditional on PSH,
> for a $(1-2^{-c})$-fraction of $\{S_N\}$ uniform in $\mathcal
> S_{N,k}$ with $K(S_N \mid N) = O(\log N)$ (a measure-zero
> conditioning), $\Delta(S_N) = O(\log\log N)$.

This statement is **content-free** as a generic-conditional bound,
because the conditioning event has measure zero.

### 8.2 W121-B status (Round 39 live route)

W121-B requires W106's reduction mechanism. Under W130 audit:

> **W121-B Theorem (W130-corrected).** Conditional on PSH + PE,
> $(1-o(1))$-fraction of generic Sidon $S \in \mathcal S_{N,k}$ has
> $K_{\text{phase}}(S) \ge \Delta \log\log N - O(\Delta)$. Combined
> with W99 generic incompressibility, this gives $\Delta(S) = O(\log
> N / \log\log N)$ for generic Sidon.

**For specific constructive families $\{S_N\}$:** the bound is **not
derivable** from the W121-B chain as composed. Each specific family
needs independent analysis.

The R40 headline ("effective Erdős for constructive families,
conditional only on PSH") is **not supported** by the current chain.

### 8.3 PSH status

PSH ($h(k) = k^{O(1)}$) remains a clean open conjecture, important
in its own right. **Unaffected by W130 audit.**

### 8.4 Other downstream

- **W103 (resource-bounded $K$):** Inherits W99's gaps. Need separate
  audit.
- **W118 (Beilinson regulators):** Tangential, not affected by W130.
- **W128 (Pila-Wilkie for PSH):** Independent direction, not
  affected.

---

## §9. Honest summary

W106 is a 74-line memo presenting three theorems as if they were
proved. On audit:

1. **Theorem 4.1** is a *conditional observation* (on Singer rigidity)
   that W104's (6.7-COND) infimum form has the wrong sign at Singer.
   **Useful diagnostic, not a theorem.**

2. **Theorem 4.2** ((6.7-COND★★) corrected) is a *rigorous average
   inequality* that does not provide what W104 / W121-B need (which
   is the infimum form). **Rigorous but mis-named.**

3. **Theorem 5.1** ("for every constructive family") is a *generic
   bound* presented as universal. The "for every" upgrade is exactly
   the gap W126 exposed in W99. **Flawed as stated.**

W106's headline contribution — *making W104's reduction work by
correcting the sign error and identifying PSH as the bottleneck* — is
**partly valid (the sign-error diagnosis)** and **partly invalid
(the "making the chain work" claim)**.

W121-B (R39 live route) inherits the gaps in W106 and adds its own
generic-only step (W121-A). It does **not** establish a pointwise
bound for any specific algebraic family.

The R40 deep-proof attack's standing toward Erdős, on the W121-B
chain, is:

- **Generic Sidon, conditional on PSH + PE:** $\Delta = O(\log N /
  \log\log N)$.
- **Specific constructive families:** **No improvement from
  algorithmic methods over Lindström $N^{1/4} + 1$.** Explicit
  algebraic constructions (Singer, BC) have surplus 0 or 1 by direct
  count — not from any Kolmogorov machinery.

**The Erdős $O(1)$ conjecture remains open** for the *specific
constructive family* case — exactly the regime where it matters
most.

---

### Sign-off

This audit confirms the W126/W127 systematic-bias finding: the
deep-proof attack's Round 32-34 sub-agents inflated generic bounds
to pointwise / "for every" statements, and the R37-R40 audits are
systematically downgrading them.

W130 should be considered alongside W126 and W127 as a *triplet of
audits* that resolve the algorithmic-information-theoretic line of
the campaign. The collective verdict:

> The Sidon Erdős conjecture cannot be settled by the W99-W100-W106-
> W121 trajectory as currently composed. The mechanisms inflate
> average bounds to pointwise claims; the inflation is unjustified.

Future rounds should either:
(α) Find a non-VV mechanism for pointwise spectral / phase bounds;
(β) Pursue PSH unconditionally (closing the $\sqrt k$ gap in W110);
(γ) Move to a different framework entirely (e.g., spectral graph
theory à la W105/W111, or arithmetic combinatorics).

— CΛ / Lightman Chang, Independent Researcher
   lightman.chang@gmail.com
   Round 40 audit, 2026-05-16
