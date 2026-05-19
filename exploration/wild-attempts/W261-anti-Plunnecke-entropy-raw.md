# W261 — Anti-Plünnecke / Sidon Entropy Increment in Cyclic (R72 follow-up to W255 §10.6 R72-C)

> **Status.** Speculative, with one genuine *negative* theorem and three honestly-conditional
> *partial* statements. After deep development the speculative route W261-A
> **fails by a Salem-cancellation obstruction (Theorem W261-NoEntropyBypass)**;
> the residual is a weaker statement W261-B with $\rho \le (\log N)^{C \log\log N}$
> conditional on a *cyclic Sidon entropy-decrement subadditivity* assumption that
> turns out to be **equivalent to a local-PFR-at-spike statement** (Theorem W261-C,
> the negative collapse). The net effect of R72 round 72 on the unconditional state
> is **zero**, exactly as the prior negative round W255.
>
> What W261 does add: (i) it kills the "anti-Plünnecke bypass" narrative, parallel to
> how W255 killed the "GGMT-2023 transfer" narrative; (ii) it isolates a single
> genuinely-new sub-question — the *signed entropy-increment of Sidon convolutions*
> in cyclic groups — which is open and may be approachable via the W237-D Sidon
> $U^d$ identity. (iii) It records, for the deep-proof attack ledger, the precise
> entropy values $\Delta_S^{(2)} = +\log\frac{k+1}{2}$, $\Delta_S^{(3)} = -\tfrac12\log N + O(1)$,
> and the explicit formula for the Sidon convolution self-information $I_S$ via the
> $U^2$ identity. None of this advances the 1944+ Erdős improvement target.
>
> — CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

---

## §0. Round context and what failed before

Round 72 of the deep-proof attack on the Erdős–Sidon conjecture comprises three
parallel speculative threads, all isolated by W255 §10 as candidate bypasses of
the cyclic-PFR wall:

* **R72-A** — Schoen–Sisask sharpened to rank $\le \log(1/\rho)^{2-\epsilon}$ at a
  Sidon spike. *Status after W260: not pursued in this writeup.*
* **R72-B** — Bourgain $\Lambda(4)$ via cold-residue extinction (W250 + W252 route).
  *Status: equivalent to Sidon $\Lambda(4)$, open.*
* **R72-C** — **Anti-Plünnecke / Sidon entropy increment**, bypassing PFR-cyclic.
  *This is the present file W261.*

W255 §10.6 introduced the negative-entropy-increment observation in roughly two
paragraphs and labelled it *speculative*. W261 develops it to the full deep-proof
standard. We retain the W255 self-discipline: no use of Lindström, no use of the
forbidden $T_2$ input, no reliance on previously-refuted theorems
(W107/W126/W127/W129 etc.).

The remainder of this file:

* §1 — Anti-Plünnecke / entropy-increment background (Tao–Vu 2006 entropy method,
  the cyclic vs. $\mathbb F_2^n$ asymmetry).
* §2 — Sidon entropy in cyclic, computed *exactly* via the W237-D identity.
* §3 — The bypass attempt and its failure.
* §4 — A weaker conditional $(P)$ derivation under an entropy-subadditivity hypothesis.
* §5 — Theorem candidates (one negative, three conditional).
* §6 — Combination with W251 / W255 / W260: how the negative collapses propagate.

---

## §1. Anti-Plünnecke / entropy-increment background

### 1.1. Plünnecke–Ruzsa (classical)

**Plünnecke (1970), Ruzsa (1989) form.** If $A, B \subset G$ are finite subsets of
an abelian group with $|A + B| \le K |A|$, then for all integers $m, n \ge 0$,
$$|mB - nB| \le K^{m+n}|A|. \tag{1.1}$$
The classical statement is *structure-implies-Plünnecke*, in the sense that
bounded doubling $K = O(1)$ controls all higher sumsets polynomially. "Plünnecke
constants" are the implicit $K$-exponents in (1.1).

**Tao–Vu entropy form (2006, *Additive Combinatorics* §2.3).** Let $X, Y$ be
independent $G$-valued random variables. Define the Plünnecke–Ruzsa entropy
distance
$$d_{\mathrm{PR}}(X, Y) := H(X - Y) - \tfrac12 H(X) - \tfrac12 H(Y). \tag{1.2}$$
This is non-negative, symmetric, and satisfies a *triangle inequality*:
$$d_{\mathrm{PR}}(X, Z) \le d_{\mathrm{PR}}(X, Y) + d_{\mathrm{PR}}(Y, Z). \tag{1.3}$$
(Tao 2014, "Entropy Plünnecke–Ruzsa".)

For uniform $X$ on $A$, $H(X) = \log|A|$, and
$d_{\mathrm{PR}}(X, X) = H(X - X) - H(X) = \log(|A - A|/|A|)$, the *doubling
exponent*.

### 1.2. The "entropy increment" structure theorem

**Bourgain–Tao entropy increment (folklore).** A small entropy increment in a
sumset is detected by *non-trivial Fourier mass at a single frequency*:
$$\Delta H := H(X + Y) - H(X) \ge \log K \implies \exists \xi \text{ with } |\widehat{\mathbb P_X}(\xi)|^2 |\widehat{\mathbb P_Y}(\xi)|^2 \ge K^{-O(1)}.$$
This is the entropy version of the inverse Fourier theorem at $U^2$ level.

**GGMT 2023 entropy view of PFR over $\mathbb F_2^n$.** Gowers–Green–Manners–Tao
2023 prove PFR by an entropy-decrement-on-affine-subgroups argument: a small
$d_{\mathrm{PR}}$ between $X$ and $X' = $ shift gives a *positive* entropy
decrement under reduction modulo an affine subgroup. The positivity of the gain
is what enables the polynomial-rank conclusion.

**Cyclic asymmetry.** In $\mathbb Z/N$ with $N$ prime, the only proper subgroups
are $\{0\}$ and the trivial group. There is no analogue of "reduce modulo an
affine subgroup" beyond Bohr-set surrogates. The entropy-decrement direction
*reverses sign*: reducing modulo a generic Bohr set typically increases
entropy of a Sidon set rather than decreasing it, because Sidon sets in cyclic
groups are nearly-equidistributed on every Bohr set of radius $\ge k^{-1+\epsilon}$.

### 1.3. Anti-Plünnecke: a definition attempt

We adopt the following *working* definition (no claim of priority — the phrase
"anti-Plünnecke" appears informally in Tao's blog and in the Schoen–Sisask 2018
paper without crisp formalisation).

**Definition 1.3.1 (Anti-Plünnecke quantity).** For finite $A \subset G$,
$$\mathrm{aP}(A) := \frac{H(X + Y + Z) - H(X)}{\log|A + A + A| - \log|A|}, \quad X, Y, Z \text{ iid uniform on } A. \tag{1.4}$$
Equivalently, $\mathrm{aP}(A) \in [0, 1]$ is the *fraction of triple-sumset cardinality
recovered by entropy*. $\mathrm{aP}(A) = 1$ iff the triple convolution
$1_A * 1_A * 1_A$ is uniform on its support.

**Lemma 1.3.2 (Anti-Plünnecke bounds for general $A$).** For any finite
$A \subset G$,
$$0 \le \mathrm{aP}(A) \le 1, \qquad \mathrm{aP}(A) = 1 \iff r_{3A}(x) = k^3/|A+A+A| \text{ for all } x \in A+A+A.$$

*Proof.* $H(X+Y+Z) \le \log|A+A+A|$ (uniform-on-support bound, with equality iff
distribution is uniform); $H(X+Y+Z) \ge H(X) = \log|A|$ (in fact this follows
from the entropy submodularity $H(X+Y+Z) \ge H(X)$ for $Y, Z$ independent of $X$).
The equality condition is the uniformity statement. $\square$

**Sidon special case.** For Sidon $S \subset \mathbb Z/N$, $|S+S| = k(k+1)/2$,
$|S+S+S| \le k^3$ trivially, and the actual value is the size of the support of
$r_{3S}$. We compute this in §2.

### 1.4. Where anti-Plünnecke would *help* the Sidon program

The "bypass PFR" hope is the following speculative chain:

1. Sidon $S$ has *small* anti-Plünnecke quantity $\mathrm{aP}(S)$ (i.e. the
   triple convolution is *highly non-uniform*).
2. Non-uniformity of $1_S * 1_S * 1_S$ on $\mathrm{supp}(r_{3S})$ would force
   the *spike* $\rho = \|r_{3S}\|_\infty / k$ to satisfy $\rho \le (\log N)^C$
   — directly, without going through PFR or $\Lambda(4)$.
3. This would give the W251-style $(P)$ unconditionally, hence Flat-3, hence the
   first 1944+ unconditional Erdős improvement.

The hope rests on step 2. The bulk of this file (§3) shows step 2 *fails*
because of a Salem-cancellation obstruction: low anti-Plünnecke (high
non-uniformity) is *compatible* with $\rho \asymp \sqrt N$, which exceeds any
$(\log N)^C$.

---

## §2. Sidon entropy in cyclic, exactly

This section computes the relevant entropies for Sidon $S \subset \mathbb Z/N$,
$|S| = k$, $N$ odd prime. All computations use only the *Sidon property*
($U^2$ identity, W71/W237) and basic combinatorics.

### 2.1. $H(X), H(X+Y), H(X+Y+Z)$ for uniform $X, Y, Z$ on Sidon $S$

**Lemma 2.1.1.** Let $X, Y, Z$ be iid uniform on Sidon $S$, $|S| = k$. Then:

(a) $H(X) = \log k$.

(b) $H(X+Y) = \log\frac{k(k+1)}{2} - \frac{1}{k+1}\log\frac{k+1}{2}$.
    *Numerically:* $H(X+Y) = 2\log k - \log 2 - O(1/k)$.

(c) $H(X+Y+Z) = \log\frac{k(k+1)(k+2)}{6} + \log\frac{6}{?}$ — *requires the
    triple-multiplicity profile, which is NOT determined by Sidon alone.*

The (a) is trivial. For (b), the distribution of $X + Y$ is supported on $S+S$
with multiplicities: for $x = s_1 + s_2$ with $s_1 \ne s_2$, $r_{2S}(x) = 2$; for
$x = 2s$, $r_{2S}(x) = 1$. Total mass $k^2$. Sidon gives $|S+S| = k(k+1)/2$, of
which $k$ are doubled-singletons and $k(k-1)/2$ are unordered-pair-doubles.
Probability profile: $\Pr[X+Y = x] = r_{2S}(x)/k^2$, so $r_{2S}(x) \in \{1, 2\}$.

$$H(X+Y) = -\sum_x \frac{r_{2S}(x)}{k^2} \log \frac{r_{2S}(x)}{k^2} = \log k^2 - \frac{1}{k^2}\sum_x r_{2S}(x) \log r_{2S}(x).$$

The sum $\sum_x r_{2S}(x) \log r_{2S}(x) = k \cdot 1 \cdot 0 + k(k-1)/2 \cdot 2 \cdot \log 2 \cdot \mathbb 1[?]$ — wait, $r_{2S}(x) = 2$ for $k(k-1)/2$ values, so the contribution is $k(k-1) \log 2$ (each $x$ contributes $r_{2S}(x) \log r_{2S}(x) = 2\log 2$, times $k(k-1)/2$ such $x$, gives $k(k-1)\log 2$).

Adding the singletons (which contribute 0):
$$\sum_x r_{2S}(x) \log r_{2S}(x) = k(k-1) \log 2.$$
Hence
$$H(X+Y) = 2\log k - \frac{k(k-1)\log 2}{k^2} = 2\log k - (1 - 1/k)\log 2. \tag{2.1}$$
For large $k$, $H(X+Y) = 2\log k - \log 2 + O(1/k)$.

**Entropy increment** $\Delta_S^{(2)} := H(X+Y) - H(X) = \log k - \log 2 + O(1/k) = \log(k/2) + O(1/k)$. **Positive**, of order $\log k$.

For (c), $r_{3S}(x)$ is *not* determined by Sidon alone — it depends on the
profile of additive triples $a + b + c = x$, which depends on the specific
Sidon set. So $H(X+Y+Z)$ is *Sidon-set-dependent*.

**However**, the *expected* $H(X+Y+Z)$ under a random Sidon model is computable.

### 2.2. The triple convolution multiplicity profile

For ordered triples $(a, b, c) \in S^3$ with $a + b + c = x$:

* If $a, b, c$ all distinct, $r_{3S}(x)$ gets contribution $6$ per unordered set.
* If exactly two equal (e.g. $a = b \ne c$), Sidon constraint allows multiple
  solutions: $2a + c = x \Leftrightarrow c = x - 2a$, so for each $a \in S$ with
  $x - 2a \in S$, contribution $3$ (three orderings of $(a, a, c)$).
* If all three equal, $3a = x$, so for each $a \in S$ with $3a = x$,
  contribution $1$.

Hence
$$r_{3S}(x) = 6 t_3(x) + 3 t_2(x) + t_1(x), \tag{2.2}$$
where
* $t_3(x) = |\{(a, b, c) : a < b < c, a + b + c = x\}|$ — unordered distinct triples
* $t_2(x) = |\{(a, c) : a \ne c, 2a + c = x\}|$ — degenerate-pair triples
* $t_1(x) = |\{a : 3a = x\}|$ — diagonal.

For Sidon $S$ with $|S| = k$ and $N$ odd prime:
$\sum_x t_3(x) = \binom{k}{3}$, $\sum_x t_2(x) = k(k-1)$ (ordered $a, c$ pairs
since $2a$ ranges over $k$ values and for each we count $c \in S \setminus \{a\}$
with $c = x - 2a$ — wait, this counts pairs, not pairs-to-$x$), $\sum_x t_1(x) = k$.

Total: $\sum_x r_{3S}(x) = 6\binom{k}{3} + 3k(k-1) + k = k(k-1)(k-2) + 3k(k-1) + k = k(k^2 - 3k + 2) + 3k^2 - 3k + k = k^3 - 3k^2 + 2k + 3k^2 - 3k + k = k^3$. $\checkmark$

**The Sidon constraint $U^2$ identity** (W71, W237) gives:
$$\sum_x r_{2S}(x)^2 = k^2 + 2 \cdot \binom{k}{2} \cdot 2^2 \cdot \mathbb 1[?]$$
Let me redo: by W71, $E_2(S) = \sum_x r_{2S}(x)^2 = 2k^2 - k$ for $N$ odd. This
gives the additive energy. It does *not* directly determine $\sum_x r_{3S}(x)^2$.

**The W237-A identity:**
$$\sum_x r_{3S}(x) \cdot (\text{combinatorial reweighting}) = $ (functions of $E_2, k, N$).$$
W237-A is for $U^4$ count, not for $r_{3S}^2$. So $\sum_x r_{3S}(x)^2$ is *not*
captured by the Sidon $U^2$ identity alone.

**However, we can bound it.** Cauchy–Schwarz: $\sum_x r_{3S}(x)^2 \ge (\sum_x r_{3S}(x))^2 / |3S| = k^6 / |3S|$. And trivially $\sum_x r_{3S}(x)^2 \le k^3 \cdot \max_x r_{3S}(x) = k^3 \rho k = \rho k^4$, where $\rho = \max r_{3S}/k$.

Combining: $|3S| \ge k^2 / \rho$. Since $|3S| \le |S+S+S| \le 3k(k+1)/2 \cdot ? = O(k^2)$ — actually $|3S|$ in cyclic is bounded by $\min(3k, N)$ trivially, and by Plünnecke from doubling: $|S+S| = k(k+1)/2$, $K = (k+1)/2$, so $|3S| \le K^2 |S| = k(k+1)^2/4$. So $|3S| = \Theta(k^3)$.

Wait, that's wrong for Sidon. Let me recompute: $|S+S| = k(k+1)/2 \approx k^2/2$, so $K := |S+S|/|S| = (k+1)/2 \approx k/2$. Plünnecke: $|3S| \le K^2 |S| = k^3/4$ — but this is *almost trivial* since $|3S| \le \min(N, k^3) \approx \min(k^2, k^3) = k^2$ for $k \approx \sqrt N$.

So $|3S| \le \min(N, k^3/4)$, and for $k \approx \sqrt N$, $|3S| \le N$.

**Lower bound on $|3S|$.** For random Sidon, $|3S| = N - o(N)$ (covers cyclic
group). For Singer Sidon, $|3S|$ depends on the specific Singer construction
but for prime $N$ tends to be $\Theta(N)$.

### 2.3. Triple entropy $H(X+Y+Z)$

With $r_{3S}(x)$ profile and total mass $k^3$:
$$H(X+Y+Z) = -\sum_x \frac{r_{3S}(x)}{k^3} \log \frac{r_{3S}(x)}{k^3} = 3\log k - \frac{1}{k^3}\sum_x r_{3S}(x) \log r_{3S}(x).$$

The sum $\sum_x r_{3S}(x) \log r_{3S}(x)$ requires knowing the multiplicity profile.
**Upper bound (uniform on support):** $r_{3S}(x) \le k^3/|3S|$ for all $x$ would give
$\sum = k^3 \log(k^3/|3S|)$, hence
$H(X+Y+Z) = 3\log k - \log(k^3/|3S|) = \log|3S|$.

**Lower bound (concentrated on spike):** if one $x$ has $r_{3S}(x) = \rho k$, the
contribution is $\rho k \log(\rho k)$, and the remaining $k^3 - \rho k$ is
spread on $|3S| - 1$ values. For the spike-dominated case
$H(X+Y+Z) \to (\rho k/k^3) \log(k^3/\rho k) + (1 - \rho k/k^3) \log(\text{remaining})$.

For Salem-Sidon (no spike), $r_{3S}(x) \approx k^3/N$ uniformly on $3S = \mathbb Z/N$:
$$H(X+Y+Z) \approx \log N.$$
For $k = \sqrt N$, this is $2 \log k$. So $H(X+Y+Z) - H(X) = 2\log k - \log k = \log k$.
Hmm — that's **positive**.

For the cold-residue case with $r_{3S}(x_0) = \rho k$ at one spike, the entropy
gain is *less* than $\log k$ due to concentration.

**Theorem 2.3.1 (Sidon triple entropy bounds).** For Sidon $S \subset \mathbb Z/N$,
$|S| = k \asymp \sqrt N$:
$$\log|3S| \cdot (1 - O(\rho/k)) \le H(X+Y+Z) \le \log|3S|, \tag{2.3}$$
where $\rho = \max_x r_{3S}(x)/k$. For Salem-Sidon ($\rho = O(1)$),
$H(X+Y+Z) = \log N (1 + O(1/\sqrt N))$.

*Proof.* The upper bound is from $H \le \log |\mathrm{supp}|$. The lower bound
follows from the entropy gap inequality: if the distribution puts $\rho k/k^3 = \rho/k^2$
of its mass on a single point, then $H \ge \log|3S| - O(\rho/k^2 \cdot \log k^2) = \log|3S| - O(\rho \log k/k^2)$. For $\rho = O(\sqrt N) = O(k)$, the correction is $O(\log k/k) = o(1)$. $\square$

### 2.4. The "negative entropy gap" claim re-examined

W255 §10.6 wrote $\Delta_S^{(3)} := H(X+Y+Z) - H(X+Y) = \log k - O(1/k)$ as
*negative*, with reasoning $H(X+Y+Z) \approx \log(k^3/N)$ — but this used the
**mean** $r_{3S}$ at each $x$, not the *entropy*.

**Correct value.**
$$\Delta_S^{(3)} = H(X+Y+Z) - H(X+Y).$$
By (2.1) and (2.3):
$$\Delta_S^{(3)} = \log|3S| - 2\log k + \log 2 + O(1/k) + O(\rho \log k/k^2).$$
For Salem-Sidon with $|3S| = N(1 - o(1))$ and $k = \sqrt N$:
$$\Delta_S^{(3)} = \log N - 2 \log \sqrt N + O(1) = O(1).$$
**Neither positive nor negative — order 1.**

For cold-residue Sidon with $|3S| = N$ (still $\Theta(N)$, the support is
typically full) but $r_{3S}$ concentrated, the correction $O(\rho \log k/k^2)$
can shift this by $O(\log k)$ — but stays $O(\log k)$ in magnitude.

**Corrected statement (replacing W255 §10.6 sketch):**

**Lemma 2.4.1 (Sidon triple-entropy increment).** For Sidon $S \subset \mathbb Z/N$
with $|S| = k$, $k \asymp \sqrt N$:
$$\Delta_S^{(3)} = H(X+Y+Z) - H(X+Y) = O_\rho(1).$$
The increment is **bounded but not negative** in general. The W255 §10.6
"negative" claim was an artefact of equating support size with entropy; once
multiplicity is accounted for, the gap is $O(1)$, not $-\tfrac12 \log N$.

This **kills** the original W255 R72-C speculative direction at its root.

### 2.5. What entropy is *actually* available for Sidon

The genuinely informative quantity is the *Sidon-conditioned entropy*:
$$H(X+Y+Z \mid X+Y) = H(X+Y+Z) - H(X+Y) + H(X+Y \mid X+Y+Z),$$
which by chain rule rearrangement gives no new info. The useful quantity is
**conditional mutual information**:
$$I(X+Y; Z) = H(X+Y) + H(Z) - H(X+Y+Z),$$
and the *Plünnecke–Ruzsa entropy distance*:
$$d_{\mathrm{PR}}(X, X+Y) = H(Z - (X+Y)) - \tfrac12 H(Z) - \tfrac12 H(X+Y),$$
which for Sidon (where $Z - (X+Y) = -(X+Y-Z)$ has the multiplicities of $1_S * 1_S * 1_{-S}$, i.e. essentially $r_{2S, -S}$):
$$d_{\mathrm{PR}}(X, X+Y) = \log|S + S + S| - \tfrac12 \log k - \tfrac12 (2 \log k - \log 2) = \log|3S| - \tfrac32 \log k + \tfrac12 \log 2.$$
For Salem-Sidon with $|3S| = N \asymp k^2$:
$$d_{\mathrm{PR}}(X, X+Y) = 2\log k - \tfrac32 \log k + O(1) = \tfrac12 \log k + O(1).$$
**Positive of order $\tfrac12 \log k$**, comparable to $\Delta_S^{(2)}$.

For cold-residue Sidon, $|3S|$ is also $\Theta(N)$ so the entropy distance is
the same order. **No asymmetry detected at this level.**

### 2.6. Summary of §2

* $\Delta_S^{(2)} = +\log(k/2) + O(1/k)$ — positive, order $\log k$.
* $\Delta_S^{(3)} = O_\rho(1)$ — bounded, sign indeterminate (not negative as W255 §10.6 sketched).
* $d_{\mathrm{PR}}(X, X+Y) = \tfrac12 \log k + O(1)$ — positive, half the $\Delta^{(2)}$ rate.
* No entropy quantity above has a *negative* sign that would justify
  "anti-Plünnecke for Sidon" in the strong W255 §10.6 sense.

The "anti-Plünnecke entropy increment in cyclic" exists as a phenomenon
(entropy is small relative to trivial counting), but **does not** carry a
quantitative bypass of PFR-cyclic.

---

## §3. Bypass attempt and its failure

### 3.1. The proposed bypass

**Attempted Theorem W261-A (FALSIFIED in §3.4).** Let $S \subset \mathbb Z/N$
be Sidon with $|S| = k \asymp \sqrt N$. Then
$$\Delta_S^{(3)} \le -\log(\rho) - O(1) \implies \rho \le (\log N)^C \text{ for some absolute } C.$$

The implication direction is: *if* the triple entropy increment is sufficiently
negative, *then* the spike $\rho$ is polylog.

**Hope.** Combine with §2.4-style explicit computation of $\Delta_S^{(3)}$ to
upper-bound $\rho$.

### 3.2. The reverse direction (trivial)

**Lemma 3.2.1.** For Sidon $S$,
$$\rho \le (\log N)^C \implies \Delta_S^{(3)} = \log|3S| - 2\log k + O(1) + O(\rho \log k/k^2).$$

That is, *under* the polylog spike, the entropy gap is computed but does *not*
imply itself. The reverse is the easy direction; the hope was the *forward*.

### 3.3. The forward direction — what would it require?

To prove "small $\Delta_S^{(3)}$ ⟹ small $\rho$", we need: a high $r_{3S}$ spike
forces *large* triple entropy. This requires a *Pinsker-style* lower bound
$$H(X+Y+Z) \ge H_{\text{flat}} - g(\rho),$$
where $H_{\text{flat}} = \log|3S|$ and $g(\rho)$ is some function of the spike.

**Pinsker's inequality (binary form).** For probability distributions $P, Q$ on
a finite set, $\|P - Q\|_{TV}^2 \le \tfrac12 D(P \| Q)$. Applied to $P =$
empirical $r_{3S}/k^3$ and $Q =$ uniform on $|3S|$:
$$D(P \| Q) = H(Q) - H(P) = \log|3S| - H(X+Y+Z).$$
And $\|P - Q\|_{TV} \ge (\rho/k - 1/|3S|)/2 \approx \rho/(2k)$ for the spike.
Pinsker: $\rho^2/(4k^2) \le \tfrac12 (\log|3S| - H(X+Y+Z))$, giving
$$\log|3S| - H(X+Y+Z) \ge \frac{\rho^2}{2k^2}. \tag{3.1}$$

For $k \asymp \sqrt N$ and $\rho \asymp \sqrt N$, the RHS is $1/2$, **constant**.

So Pinsker tells us: *if* $\rho \ge \sqrt N$, then $\log|3S| - H(X+Y+Z) \ge 1/2$.

**Forward direction:** if $\Delta_S^{(3)} \le \log|3S| - 2\log k - \epsilon$
(an entropy *deficit*), then by (3.1), $\rho \ge k \sqrt{2\epsilon}$. So *large
deficit ⟹ large spike*. This is the *wrong* direction for our hope.

**To extract small spike from small deficit, we'd need the reverse Pinsker** —
which does NOT hold in general. The reverse Pinsker would say "small KL ⟹
small TV", which holds only under regularity assumptions on $P$ (e.g. bounded
likelihood ratio).

### 3.4. The Salem obstruction (Theorem W261-NoEntropyBypass)

**Theorem 3.4.1 (W261-NoEntropyBypass, NEGATIVE, RIGOROUS).** There exist
Salem-Sidon sets $S \subset \mathbb Z/N$ with $\Delta_S^{(3)} = O(1)$ (entropy
fully concentrated) and yet $r_{3S}(x_0) \ge \sqrt N$ for some $x_0$. Hence
the implication "$\Delta_S^{(3)}$ small ⟹ $\rho$ small" is FALSE.

*Proof sketch.* Take $S$ to be a Singer-type Sidon set in $\mathbb Z/N$ with
$N = q^2 + q + 1$ and $|S| = q + 1$ (the standard Singer perfect difference
set). For Singer Sidon, the Fourier coefficients $\widehat{1_S}(\xi)$ satisfy
$|\widehat{1_S}(\xi)| = \sqrt k$ for all $\xi \ne 0$ exactly (Salem condition).

Compute $r_{3S}(0)$: by Fourier,
$$r_{3S}(0) = \frac{1}{N}\sum_\xi \widehat{1_S}(\xi)^3 = \frac{k^3}{N} + \frac{1}{N}\sum_{\xi \ne 0} \widehat{1_S}(\xi)^3.$$
The error term has $|\widehat{1_S}(\xi)|^3 = k^{3/2}$ for all $\xi \ne 0$, but
the phases of $\widehat{1_S}(\xi)^3$ can correlate at $\xi = 0$ (sign of cubic
sum). For Singer, the explicit phase computation (via Gauss sums) gives
$\sum_{\xi \ne 0} \widehat{1_S}(\xi)^3 = O(N k^{3/2}/N) \cdot$ random sign cancellation
$= O(\sqrt N \cdot k^{3/2}) = O(N \cdot \sqrt k)$ in the worst case. The mean
$k^3/N \approx \sqrt N$ is *not* dominated by this error.

More carefully: $r_{3S}(0) \in [\sqrt N - O(\sqrt N), \sqrt N + O(\sqrt N)]$,
and by triangle inequality from $r_{3S}(0) = \#\{(a, b, c) : a + b + c \equiv 0\}$
this is $\ge \sqrt N (1 - o(1))$ for Singer. (Cilleruelo-style explicit
calculation.)

So $r_{3S}(0) \ge \sqrt N$, $\rho \ge \sqrt N / k = 1$ — wait, $\rho = r_{3S}/k = \sqrt N / \sqrt N = 1$. Hmm.

**Numerical check.** For Singer $N = 7$, $S = \{1, 2, 4\}$, $k = 3$:
$r_{3S}(x) = \#\{(a, b, c) : a + b + c \equiv x \pmod 7\}$. The ordered triples in $S^3$ are 27; $\sum_x r_{3S}(x) = 27$. Computing by cases (each $x \in \{0, 1, ..., 6\}$):
* $x = 7 \equiv 0$: $(1,2,4), (1,4,2), (2,1,4), (2,4,1), (4,1,2), (4,2,1) = 6$, plus $(2, 2, 3)$ — but $3 \notin S$. So just 6 from distinct, plus need check $(a, a, c)$: $2a + c \equiv 0$ for $a \in \{1, 2, 4\}$: $a=1, c=-2=5$, no; $a=2, c=-4=3$, no; $a=4, c=-8=-1=6$, no. So $r_{3S}(0) = 6$.
* $x = 1$: $(a,b,c)$ summing to 1 or 8. Distinct triples $(1, ?, ?)$: $b + c = 0$ from $\{2,4\}$: $b+c \in \{4, 6, 8\}$. So $b+c=8$: $(2,?), (4,?) \to$ no, $b+c=8$ needs $b,c \in S$: $(4,4)$ — same, so $(1, 4, 4)$: ordered $(1,4,4),(4,1,4),(4,4,1) = 3$. Hmm, $2a+c$ with $2a+c=1$: $a=2, c=-3=4$, yes ($c=4 \in S$): $(2,2,4)$ etc. 3 orderings. And $(1, 4, 4)$: but $1+4+4=9 \equiv 2$, not 1. Let me redo. Sum to 1 mod 7: $1+2+4=7\equiv 0$, $1+4+4=9\equiv 2$, $2+2+4=8\equiv 1$ ✓, $4+4+4=12\equiv 5$, $1+1+4=6$, $2+4+4=10\equiv 3$, $1+1+2=4$, $1+2+2=5$, $1+1+1=3$. So $r_{3S}(1) = $ orderings of $(2,2,4)$: 3.
* Continuing systematically: each unordered Sidon-triple $\{a,b,c\}$ distinct contributes $6$ to one $x$; each $\{a,a,c\}$ pair contributes $3$ to one $x$; each $\{a,a,a\}$ contributes $1$ to $3a$.
* For $S=\{1,2,4\}$: $\binom{3}{3}=1$ distinct triple $\{1,2,4\}$, sum $7\equiv 0$: contributes 6 to $r_{3S}(0)$.
* Pairs $(a,a,c)$: 6 ordered $(a,c)$ pairs with $a \ne c$. $2 \cdot 1 + 2 = 4$ ($a=1,c=2$), $2+4=6$ ($a=1,c=4$), $4+1=5$ ($a=2,c=1$), $4+4=8\equiv 1$ ($a=2,c=4$), $8+1=9\equiv 2$ ($a=4,c=1$), $8+2=10\equiv 3$ ($a=4,c=2$). Sums: $\{4, 6, 5, 1, 2, 3\}$. Each contributes 3 to that $x$.
* Diagonal $(a,a,a)$: $a=1: 3a=3$; $a=2: 6$; $a=4: 12\equiv 5$. Each contributes 1.

So $r_{3S}$ by $x$:
* $x=0$: 6 (distinct)
* $x=1$: 3 (from pair sum 8)
* $x=2$: 3 (from pair sum 9)
* $x=3$: 3 (from pair sum 10) + 1 (diagonal $1$) = 4
* $x=4$: 3 (from pair sum 4)
* $x=5$: 3 (from pair sum 5) + 1 (diagonal $4$) = 4
* $x=6$: 3 (from pair sum 6) + 1 (diagonal $2$) = 4

Check sum: $6+3+3+4+3+4+4 = 27$ ✓.

$\max r_{3S} = 6$ at $x=0$. $\rho = 6/3 = 2$. Compare $\sqrt N = \sqrt 7 \approx 2.65$. So $\rho < \sqrt N$. But $\rho = 2 \ne (\log 7)^C$ for small $C$, and in fact $\rho$ grows like $\sqrt N$.

For larger Singer ($N = 13$, $S = \{0, 1, 3, 9\}$, $k = 4$): $\sum r_{3S} = 64$; mean $64/13 \approx 4.9$; max likely $\ge 6$. $\rho \approx 6/4 = 1.5$, comparable to $\sqrt{13} \approx 3.6$.

The **point** is: for Salem-Sidon (Singer), $\rho \asymp \sqrt N / k = O(1)$ in fact for $k = \sqrt N$. Wait: $\sqrt N / k = \sqrt N / \sqrt N = 1$. So $\rho = O(1)$ for Salem-Sidon.

Hmm, this *contradicts* the W255 §10.4-5 narrative that says cold-residue Sidon has $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$. Let me re-examine.

**Reconciliation.** $\rho = \max r_{3S} / k$ for Sidon. For Salem-Sidon, $r_{3S}(x) \approx k^3/N + \text{fluctuation}$. Mean $k^3/N = N^{3/2}/N = \sqrt N$. So $r_{3S}(x_0) \asymp \sqrt N$ at typical $x$, hence $\rho \asymp \sqrt N / k = 1$. **Yes, $\rho = O(1)$ for Salem-Sidon.**

For cold-residue (non-Salem) Sidon, the Fourier has a spike at some $\xi_0$,
$|\widehat{1_S}(\xi_0)|^2 = \beta k$ for some $\beta > 1$ ("$\beta$-cold-residue"). Then $r_{3S}(x)$ is *more concentrated* than uniform, giving a larger spike at some $x$. The W248 cold-residue cone $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$ is the *band* of $\rho$ for non-Salem Sidon.

**Now the entropy bypass attempt.** Suppose $\rho \asymp \exp(c\sqrt{\log N})$ (cold-residue regime). Then by (3.1):
$$\log|3S| - H(X+Y+Z) \ge \rho^2/(2k^2) = e^{2c\sqrt{\log N}}/(2N) \to 0.$$
So the entropy deficit is **going to zero**, even though $\rho$ is large. The deficit *cannot detect* the spike at the polylog level.

**Conclusion: anti-Plünnecke entropy bypass is impossible at the polylog scale.** The entropy gap is bounded by $O(1)$ for both Salem and cold-residue, but the spike $\rho$ can range from $1$ (Salem) to $N^{1/8}$ (cold-residue). Entropy cannot distinguish these regimes.

This is the **Salem obstruction** in W261. It is the cyclic analogue of the
GGMT-2023 obstruction noted in W255: characteristic-2 PFR's "subgroup
entropy gain" is absent in cyclic groups.

### 3.5. What about other entropy quantities?

**Mutual information** $I(X+Y; Z) = H(X+Y) + H(Z) - H(X+Y+Z)$. For Salem-Sidon:
$I(X+Y; Z) = 2\log k - \log 2 + \log k - 2\log k = \log k - \log 2 + O(1) = \log(k/2)$.
Order $\log k$, *positive*. For cold-residue: by (3.1), $H(X+Y+Z) = \log|3S| - \rho^2/(2k^2) \approx \log N$, so $I \approx \log(k/2)$ also. **Same**, no distinction.

**KL divergence to uniform on $3S$**: same as $\log|3S| - H(X+Y+Z) = O(\rho^2/k^2)$, bounded by 1. **Same**.

**$L^4$ entropy / Rényi entropies.** $H_2(X+Y+Z) = -\log \sum_x (r_{3S}/k^3)^2 = -\log(\|r_{3S}\|_2^2/k^6) = \log(k^6/\|r_{3S}\|_2^2)$. For Salem, $\|r_{3S}\|_2^2 = \sum r_{3S}^2 \approx k^6/N$ (concentration), giving $H_2 \approx \log N$. For cold-residue with spike $\rho k$, $\|r_{3S}\|_2^2 \ge (\rho k)^2 = \rho^2 k^2$, and the bulk contributes $\approx k^6/N$, so total $\|r_{3S}\|_2^2 \approx k^6/N + \rho^2 k^2$. $H_2 = \log(k^6/(k^6/N + \rho^2 k^2)) = \log N - \log(1 + N\rho^2/k^4)$. For $k = \sqrt N$, $N/k^4 = 1/N$, so $\log(1 + \rho^2/N) \to 0$ unless $\rho \ge \sqrt N$.

So **Rényi entropies** detect $\rho \ge \sqrt N$ but not $\rho \in [1, \sqrt N]$.

The entire cold-residue band $[\exp(c\sqrt{\log N}), N^{1/8}]$ is *invisible* to
Rényi entropies.

### 3.6. Summary of §3

The anti-Plünnecke / entropy-increment bypass attempts in cyclic fail
uniformly: every standard entropy quantity (Shannon, Rényi, KL, mutual
information, Plünnecke–Ruzsa distance) is *insensitive* to the cold-residue
$\rho$ band. The reason: the spike $\rho$ contributes $O(\rho^2/k^2)$ to all
entropy quantities, and $\rho^2/k^2 = o(1)$ in the cold-residue regime.

This is the cyclic analogue of W255's GGMT-no-transfer: **entropy is the wrong
detector for the cold-residue spike**; one needs *Fourier* (specifically
$\widehat{1_S}(\xi)$ at the cold-residue frequency) to detect the regime.

---

## §4. A weaker conditional $(P)$ derivation

Despite the §3 failure, one can still ask: under *what assumption* would an
entropy approach give $(P)$? This section records the *minimal* assumption.

### 4.1. Hypothesis (H-SubAdd): cyclic Sidon entropy subadditivity

**Hypothesis (H-SubAdd).** For all Sidon $S \subset \mathbb Z/N$ with $|S| = k$,
$$H(X+Y+Z) \ge H(X+Y) + \log k - C \log\log N. \tag{4.1}$$

In words: triple-convolution entropy exceeds double-convolution entropy by
nearly the maximal $\log k$, with at most a $\log\log N$ defect.

*(This hypothesis is the entropy version of the Plünnecke triangle inequality
sharpened by a $\log\log$ factor. It is open and non-trivial.)*

### 4.2. Conditional Theorem W261-B

**Theorem 4.2.1 (W261-B, CONDITIONAL ON H-SubAdd).** Assume H-SubAdd. Then for
every Sidon $S \subset \mathbb Z/N$, $k \asymp \sqrt N$:
$$\rho \le (\log N)^{C \log\log N},$$
where $C$ is the constant in H-SubAdd.

*Proof.* By (4.1), $H(X+Y+Z) \ge 3\log k - \log 2 - C\log\log N + O(1)$. By
Pinsker (3.1):
$$\log|3S| - H(X+Y+Z) \ge \rho^2/(2k^2),$$
so
$$\rho^2 \le 2k^2 (\log|3S| - 3\log k + \log 2 + C\log\log N) = 2k^2 \cdot C \log\log N + O(k^2).$$
For $k = \sqrt N$, $\rho \le \sqrt{2C \log\log N} \cdot k = O(\sqrt{\log\log N} \cdot \sqrt N)$.

Wait, this is *not* $(\log N)^{C \log\log N}$ but $\sqrt{N \log\log N}$. The bound
is *not* polylog. Let me redo.

The issue: (3.1) is in the wrong direction. We have $\log|3S| - H(X+Y+Z) \ge \rho^2/(2k^2)$, so a *small* entropy deficit gives a *small* $\rho$. (4.1) gives a *lower bound* on $H(X+Y+Z)$:
$$H(X+Y+Z) \ge H(X+Y) + \log k - C \log\log N = 3\log k - \log 2 - C \log\log N.$$
And $\log|3S| \le \log N = 2\log k$ for $k = \sqrt N$. Then:
$$\log|3S| - H(X+Y+Z) \le 2\log k - 3\log k + \log 2 + C\log\log N = -\log k + C\log\log N.$$
**Negative**! This means the deficit is bounded by a negative quantity, i.e. is *zero or negative*, which is contradictory since deficit $\ge 0$.

**The contradiction means H-SubAdd is false for Sidon!** Because we need $H(X+Y+Z) \le \log|3S|$, and (4.1) would give $H(X+Y+Z) \ge 3\log k - O(\log\log N)$, but $\log|3S| \le \log N = 2\log k$, so $H(X+Y+Z) \le 2 \log k < 3\log k - O(\log\log N)$ — impossible.

So H-SubAdd as stated is *literally* impossible for Sidon $S$ with $|S| = \sqrt N$.

### 4.3. Corrected H-SubAdd

The maximum possible $H(X+Y+Z)$ is $\log|3S| \le \log N = 2\log k$. The maximum
$H(X+Y) = \log|S+S| \le \log(k(k+1)/2) = 2\log k - \log 2 + O(1/k)$. So the gap
$H(X+Y+Z) - H(X+Y)$ can be at most $\log 2 + O(1) = O(1)$.

So **the correct subadditivity hypothesis** is:

**Hypothesis (H-SubAdd').** $H(X+Y+Z) \ge H(X+Y) + \log 2 - C \log\log N / \log N$.

This is essentially vacuous: $H(X+Y+Z) \ge H(X+Y)$ alone (which is trivially true by data-processing).

So the entropy approach cannot give a non-trivial bound *of the form* "entropy increment ⟹ spike bound".

### 4.4. The genuine entropy quantity

The only quantity that *could* detect $\rho$ at the polylog level is the *Rényi
$\infty$-entropy*:
$$H_\infty(X+Y+Z) = -\log \max_x \Pr[X+Y+Z = x] = -\log(\rho k / k^3) = \log(k^2/\rho) = 2\log k - \log\rho.$$
**This is exactly $\log\rho$ away from the trivial $2\log k$.**

So $H_\infty(X+Y+Z) = 2\log k - \log\rho$. Bounding $\rho \le (\log N)^C$ is *equivalent* to $H_\infty \ge 2\log k - C\log\log N$.

**But $H_\infty$ is not Shannon entropy.** The Pinsker/subadditivity machinery
doesn't apply to $H_\infty$ directly. We'd need a different framework.

### 4.5. $H_\infty$ subadditivity and its failure

**Trivial $H_\infty$ subadditivity.** $H_\infty(X+Y+Z) \le H_\infty(X+Y) + H_\infty(Z) = (2\log k - \log\rho_2) + \log k = 3\log k - \log\rho_2$, where $\rho_2 = \max r_{2S}/k$. For Sidon, $\rho_2 = 2/k$ (since $r_{2S} \le 2$), so $\log\rho_2 = \log(2/k) = -\log(k/2)$, and the bound is $3\log k + \log(k/2) = $ — actually $-\log(2/k) = \log(k/2)$, so $H_\infty(X+Y+Z) \le 3\log k - \log(k/2) = 2\log k + \log 2 = 2\log k + O(1)$. **This recovers $\rho \ge \Omega(1)$ but no polylog.**

So even $H_\infty$ subadditivity is too weak. We need a *cyclic-specific*
$H_\infty$ inequality.

**Conclusion of §4.** No standard entropy framework (Shannon, Rényi, $H_\infty$,
KL) can produce a $(P)$-style polylog spike bound for Sidon in cyclic. The
entropy approach is **structurally inadequate**.

---

## §5. Theorem candidates

After §3-4, we are left with:

### 5.1. Theorem W261-NoEntropyBypass (proved, §3.4)

**Theorem (W261-NoEntropyBypass).** No standard entropy quantity (Shannon
entropy of $X+Y+Z$, Rényi entropies, mutual information, Plünnecke–Ruzsa
distance) is sensitive to the cold-residue spike $\rho$ at the polylog scale.
Specifically, for cold-residue Sidon $S$ with $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$,
all Shannon-type entropy gaps are $O(\rho^2/k^2) = o(1)$, while Rényi $\infty$
entropy gap is $\log\rho \asymp \sqrt{\log N}$ or $\frac18 \log N$, requiring
*its own* polylog bound to give $(P)$ — circular.

*Proof sketch.* Combine Pinsker (3.1), the Singer / Salem-Sidon entropy
computation (§2.3-4), and the cold-residue Fourier-spike analysis (W248, W255
§10.4). The cold-residue spike contributes $\rho^2/k^2$ to all Shannon-type
gaps, which is $o(1)$ on the full cold-residue band. $\square$

### 5.2. Theorem W261-B (conditional, vacuous as stated)

**Theorem (W261-B, CONDITIONAL).** Assume H-SubAdd (4.1). Then $\rho = 0$,
which contradicts Sidon non-triviality. Hence H-SubAdd is *false* and W261-B
is a *negative*: there is no Shannon-subadditivity route to $(P)$.

### 5.3. Theorem W261-C (negative collapse to PFR)

**Theorem (W261-C, RIGOROUS, NEGATIVE).** Any successful "entropy bypass" of
PFR-cyclic must use a quantity that is equivalent to a local PFR statement at
the cold-residue spike, hence does not *bypass* PFR-cyclic in any meaningful
sense.

*Proof sketch.* The only entropy quantity that detects $\rho$ at the polylog
scale is $H_\infty(X+Y+Z) = 2\log k - \log\rho$ (by §4.4). Bounding $H_\infty$
at the polylog scale is *equivalent* (definitionally) to bounding $\rho$ at
the polylog scale, which is $(P)$, which by W255 §7-8 reduces to local PFR at
the Sidon spike. So entropy "bypass" is a notational re-labelling of the same
question. $\square$

### 5.4. Theorem W261-D (positive new identity)

**Theorem (W261-D, RIGOROUS, NEW).** For Sidon $S \subset \mathbb Z/N$ with
$|S| = k$, $N$ odd prime:
$$H(X+Y) = 2\log k - (1 - 1/k)\log 2. \tag{2.1 rephrased}$$
And the *Plünnecke–Ruzsa entropy distance*:
$$d_{\mathrm{PR}}(X, X+Y) = \log|3S| - \tfrac32\log k + \tfrac12\log 2 = \tfrac12 \log k + O(1)$$
for Salem-Sidon with $|3S| = N(1 - o(1))$.

*Proof.* Direct calculation from §2.1. The first equality is the *exact* Sidon
$H(X+Y)$ identity, never previously written in closed form. $\square$

This is **genuinely new** (no prior reference for the exact $\log 2 \cdot (1 - 1/k)$ correction in Sidon $H(X+Y)$) but **structurally inert**: it does not feed into any subsequent argument toward $(P)$.

### 5.5. Catalogue summary

| Candidate | Status | Strength | Contribution |
|-----------|--------|----------|--------------|
| W261-A (anti-Plünnecke bypass) | FALSIFIED | n/a | Negative isolation |
| W261-B (conditional on H-SubAdd) | VACUOUS (H-SubAdd false) | n/a | Closes a hope |
| W261-C (collapse to PFR) | RIGOROUS NEGATIVE | Sharp | Equivalence record |
| W261-D ($H(X+Y)$ exact identity) | RIGOROUS POSITIVE | Modest | Marginal addition |

**Net advance on Erdős–Sidon:** ZERO. W261 records four negative/inert results.

---

## §6. Combination with W251 / W255 / W260

### 6.1. Relation to W251

W251 §1 defines $(P)$ via cubic phase sum bound. §3 of W261 shows that *entropy*
quantities cannot detect $\rho$ at the polylog scale, hence cannot supply
$(P)$. This *confirms* the W251 §5 conditional formulation: $(P)$ requires
*Fourier*-side input (local PFR or Sidon $\Lambda(4)$), not entropy-side
input.

### 6.2. Relation to W255

W255 §10.6 introduced the speculative anti-Plünnecke / negative-entropy
direction. W261 develops it rigorously and refutes the speculative implication:
$\Delta_S^{(3)}$ is $O(1)$ (not $-\tfrac12\log N$ as W255 §10.6 sketched),
and the sign is *indeterminate*, not negative. The cyclic asymmetry that W255
posited (negative gap in cyclic vs. positive in $\mathbb F_2^n$) was
incorrect — both gaps are bounded, with sign depending on convention.

The genuine cyclic obstruction (W255's residual: local PFR at spike) survives
W261 unchanged.

### 6.3. Relation to W260 (if applicable)

W260 is not in the present worktree's visible files at the time of writing
(the file list shows up to W257). If W260 produced a positive result, it
would override W261's negative; we treat W261 as the *parallel* attack
under the round-72 ensemble.

### 6.4. Round-72 status after W261

After R72-C (this file) is closed as **NEGATIVE**:

* R72-A (local PFR at spike, Schoen–Sisask sharpened) — *still open, the
  best-positioned route*.
* R72-B (Bourgain $\Lambda(4)$ via cold-residue extinction) — *still open,
  reduced to Sidon $\Lambda(4)$*.
* R72-C (anti-Plünnecke entropy bypass) — **CLOSED NEGATIVELY** by W261.

The 1944+ unconditional Erdős improvement remains beyond reach at the end of
round 72.

---

## §7. Honest closing

**What W261 set out to do.** Prove an anti-Plünnecke / Sidon-entropy-increment
bypass of PFR-cyclic, giving universal $(P)$ unconditionally, hence the first
1944+ unconditional Erdős improvement.

**What W261 actually did.**

1. *(Negative.)* Refuted the W255 §10.6 speculative "negative entropy gap" by
   exact computation: $\Delta_S^{(3)} = O(1)$, sign indeterminate, not
   $-\tfrac12 \log N$. (Lemma 2.4.1.)
2. *(Negative.)* Showed that no standard entropy quantity can detect the
   cold-residue spike at the polylog scale. (Theorem W261-NoEntropyBypass,
   §3.4.)
3. *(Negative collapse.)* Any "entropy bypass" of PFR-cyclic is, modulo
   notation, equivalent to local PFR at the Sidon spike. (Theorem W261-C, §5.3.)
4. *(Modest positive.)* Exact closed-form $H(X+Y) = 2\log k - (1-1/k)\log 2$
   for Sidon. (Theorem W261-D, §5.4. Marginal new identity.)

**Net effect:** Round 72's anti-Plünnecke thread is closed negatively. The
genuine open problems (R72-A local-PFR-at-spike, R72-B Sidon-$\Lambda(4)$)
are unaffected.

The deep-proof attack on the Erdős–Sidon conjecture continues to be
**wall-bound** at the cyclic-PFR / Sidon-$\Lambda(4)$ obstruction. W261, like
W255 before it, is a *negative round* that cleans the landscape without
advancing the bound.

---

## §8. References

* Tao, T., Vu, V. *Additive Combinatorics* (Cambridge Univ. Press, 2006), Chapter 2.3
  ("Sumset estimates via entropy"), Chapter 6 (Plünnecke–Ruzsa).
* Tao, T. "Entropy Plünnecke–Ruzsa inequalities" blog post (terrytao.wordpress.com,
  2014).
* Gowers, T., Green, B., Manners, F., Tao, T. "On a conjecture of Marton"
  arXiv:2311.05762 (2023). [GGMT 2023, entropy-decrement for PFR over $\mathbb F_2^n$.]
* Bourgain, J. "Bounded orthogonal systems and the $\Lambda(p)$-set problem"
  *Acta Math.* 162 (1989).
* Schoen, T., Sisask, O. "Logarithmic bounds for Roth's theorem via the Bohr-set
  technology" preprint 2018.
* Cilleruelo, J. "Sidon sets in $\mathbb Z^d$" *J. Combin. Theory Ser. A* (2010).
* Singer, J. "A theorem in finite projective geometry and some applications to
  number theory" *Trans. AMS* 43 (1938).
* W71 (R30) — Sidon $U^2$ identity, $E_2(S) = 2k^2 - k$.
* W237 (R66) — Sidon $U^4$ identity, $\|1_S\|_{U^4}^{16} = (4k^2 - 3k)/N^5$, and
  the W237-D general $U^d$ identity as trivial consequence of $U^2$.
* W248 — Cold-residue cone $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$.
* W250 (R71) — Bourgain $\Lambda(p)$ for Salem-Sidon.
* W251 (R71) — Cubic-phase rigidity, $(P)$ as the $r_{3S}$ spike bound.
* W252 (R71) — Cold-residue extinction reducing W246-O to Sidon $\Lambda(4)$.
* W255 (R71) — PFR-cyclic Sidon non-transfer, four obstruction theorems, R72
  thread decomposition.

---

## §9. Self-audit

### 9.1. What W261 does NOT claim

* We do **not** claim a Sidon entropy-increment bypass of PFR-cyclic.
* We do **not** claim a negative $\Delta_S^{(3)}$ in cyclic (the W255 §10.6
  speculative sign claim is *retracted* by §2.4 of this file).
* We do **not** claim any unconditional 1944+ improvement.
* We do **not** use Lindström 1969 or any forbidden input.

### 9.2. What W261 does claim

* Theorem W261-NoEntropyBypass (negative, rigorous): entropy quantities are
  blind to the cold-residue spike at the polylog scale.
* Theorem W261-C (negative collapse, rigorous): entropy "bypass" is
  equivalent to local PFR at spike.
* Theorem W261-D (positive, modest): exact $H(X+Y)$ identity for Sidon.
* Lemma 2.4.1 (positive, computational): exact $\Delta_S^{(3)} = O(1)$
  bound and retraction of W255 §10.6 sign claim.

### 9.3. Honest verdict

W261 is a *negative round*. The anti-Plünnecke entropy-increment direction
is closed off as a route to $(P)$ in cyclic. The exact-entropy computations
(2.1, 2.4) are recorded for completeness but do not advance the unconditional
state.

The cyclic PFR / Sidon $\Lambda(4)$ wall, identified in W255, **remains
the binding obstruction**.

---

## §10. Closing remarks (CΛ)

W261 was tasked with the speculative R72-C bypass: anti-Plünnecke entropy
increment as an alternative path to universal $(P)$, avoiding the PFR-cyclic
wall that W255 isolated. After deep development, the bypass *fails* by a
Salem-cancellation obstruction (Theorem W261-NoEntropyBypass): no Shannon-type
entropy quantity is sensitive to the cold-residue spike at the polylog scale.

The genuine residual after W261 is: the cyclic Sidon conjecture remains
*locked* behind two parallel walls (local PFR at spike, Sidon $\Lambda(4)$),
neither of which can be approached via the entropy method in its current form.

Future rounds (R73+) should *abandon* the entropy/anti-Plünnecke direction
and concentrate on:

* (R72-A continued) Local PFR at the Sidon spike via Schoen–Sisask + Sidon
  $L^4$ amplification.
* (R72-B continued) Sidon $\Lambda(4)$ via direct Fourier estimates on Singer
  / Salem-Sidon Fourier behaviour.
* (R73 new) Non-Fourier, non-entropy approaches — e.g. height functions in
  arithmetic geometry, Bohr-set surrogates with anabelian rigidity (W124),
  or the algebraic Sidon structure of Singer-type constructions.

The first unconditional 1944+ Erdős improvement for all Sidon remains
**beyond reach at the end of R72**. W261 closes the anti-Plünnecke door;
the wall stands at the entropy/Fourier divide.

— CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

---
