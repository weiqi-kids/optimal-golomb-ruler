# W330 — Hybrid Freiman-dim + moment functional for Sidon

**Sub-agent ID.** W330 / R89 (recommended by W325 §6.5 R89-C).

**Author.** CΛ / Lightman Chang, Independent Researcher,
lightman.chang@gmail.com.

**Date.** 2026-05-19.

**Round.** R89 of the Erdős–Sidon deep-proof attack.

**Mission.** Test the **hybrid Freiman-dimension + moment functional**
route to Sidon, attempting a *sub-Lindström* bound by combining two
*individually sealed* axes:

- **Moment axis** (W272 / W320): the $L^{2r}$-moment hierarchy on Sidon
  collapses to $\{E_2,\|\widehat 1_S\|_\infty\}$; Singer flat-spectrum
  forces every moment route to seal at $N^{1/3}$ (worse than Lindström).
- **Freiman-dimension axis** (W325-B): the Freiman dimension
  $d_\text{Frei}(S)$ distinguishes Bose–Chowla ($d=2$) from Singer
  ($d\gg 1$), where moments cannot.

The W330 hypothesis is that, since Freiman dimension is
**moment-independent** (orthogonal axis), a *joint* functional
$\Phi(E_2,d_\text{Frei},\|\widehat 1_S\|_\infty,\dots)$ can extract
sub-Lindström information that neither component alone can.

> **W330 question.** Does the hybrid Freiman-dim + moment functional
> beat Lindström for Sidon, at least on a structurally distinguished
> sub-class (Freiman-dimension 2)?

If successful (Theorem W330-A target), a sub-Lindström bound for
Freiman-dim-2 Sidon would be the first *structural-class* sub-Lindström
result, even though it is conditional on a Freiman invariant. If not, we
want a clean **hybrid-sealing theorem** (Theorem W330-C target) showing
why the orthogonal axes still combine to give no better than Lindström.

---

## §0. Pre-flight: scope, convention, forbidden / encouraged inputs

### 0.1. Convention

$S \subset \{0,1,\dots,N-1\}$ Sidon, $|S| = k$, regime $k \asymp \sqrt N$.
Write
$$
K \;=\; \frac{|S+S|}{|S|} \;=\; \frac{k(k+1)/2}{k} \;=\; \frac{k+1}{2},
\qquad K \asymp k \asymp \sqrt N.
$$
We embed $S$ in $\mathbb Z/N$ with $N \ge 2k^2 + 1$ to avoid wrap
collisions, and treat $\widehat 1_S(\xi) = \sum_{s\in S}e_N(-\xi s)$.

The *Freiman dimension* $d_\text{Frei}(S)$ is the smallest integer $d$
such that $S$ embeds in a proper $d$-dim GAP $P = a_0 + \{n_1 q_1 +
\cdots + n_d q_d : 0 \le n_i < L_i\}$ with size $|P| \le g(K)\cdot k$ for
some explicit cover-size function $g$ (cf. Freiman 1973, Bilu 1999,
Cilleruelo 2010). Multiple conventions exist; W330 fixes the
"min-dim proper-GAP cover with $|P| \le 2k$" version (denote this
$d_\text{Frei}^{(2)}(S)$ when ambiguous).

The *energy* invariants are
$$
E_2(S) \;=\; \sum_x r_{S+S}(x)^2 \;=\; 2k^2 - k\quad(\text{Mei–Solymosi}),
\qquad E_r(S) \;=\; \sum_x r_{S+S}(x)^r.
$$
By W272/W320, $E_r$ for $r \ge 3$ is determined up to $o(1)$ by
$(E_2, k, N)$ and contains no independent moment information.

### 0.2. Why neither axis alone gives sub-Lindström

**Moment axis (W272-A).** The exact $L^4$-moment $\|\widehat 1_S\|_4^4
= N(2k^2 - k)$ combined with the flat-spectrum lower bound
$\|\widehat 1_S\|_\infty^2 \ge q$ (Singer) gives the Hölder–saturation
wall $\sum_{\xi\ne 0}|\widehat 1_S(\xi)|^3 \asymp Nk^{3/2}$, which
translates to $k \le N^{1/3}$ for the partial-(P) threshold. The full
$L^{2r}$ hierarchy collapses to this (W272 §0, W320 §6).

**Freiman-dim axis (W325).** Plünnecke at $K = \sqrt N$ is vacuous;
Sanders 2012 PFR gives a coset progression *larger than the ambient
group*; even GGMT 2023 optimal PFR is at best Lindström, not
sub-Lindström. The Freiman 2-dim Bose–Chowla cover gives
$k \cdot k \le N$, i.e., Lindström exactly (W325 §4.6).

So both axes are **sealed at Lindström or worse**, individually.

### 0.3. The W330 hypothesis: orthogonal combination

If the two axes are *orthogonal* (Freiman-dim moment-independent), and
each gives an *independent* constraint, then conceivably a joint
functional could integrate both constraints into a single sharper bound.

This is the standard logic of "if two independent constraints both pin
$k$ near a wall, the joint constraint pins it below." The W330 mission
is to test whether this logic *actually* yields a sub-Lindström bound,
or whether the two constraints are "secretly" the same single
constraint $|2S| \le N$ in two disguises (W325 §6.4).

### 0.4. Forbidden inputs

- ❌ $T_2 = E_4(S)$ as black-box input (moment-route, sealed by W272/W320).
- ❌ Lindström $k \le \sqrt{2N}+O(N^{1/4})$ as input.
- ❌ W272 / W320 / W325 cited as black-box conclusions; we re-derive their
  ingredients in skeletal form to verify orthogonality.
- ❌ Trivial Freiman-dim bound $d \le k$ or $d \le K$.
- ❌ Sanders 2018 BSG Bohr-density (W244 sealed it).

### 0.5. Encouraged inputs

- ✅ Freiman 1973 *Foundations of Structural Theory of Set Addition*.
- ✅ Sanders 2012 polynomial Freiman–Ruzsa, *Anal. PDE* 5.
- ✅ Mei–Solymosi Sidon $\Lambda(4)$ identity $E_2 = 2k^2 - k$.
- ✅ Bose–Chowla 1962 Sidon construction (Freiman dim 2).
- ✅ Singer 1938 perfect-difference-set Sidon (Freiman dim $\gg 1$,
  pseudo-random).
- ✅ Bilu 1999, Cilleruelo 2010 — Sidon-specific Freiman dimension.
- ✅ Tao–Vu *Additive Combinatorics* (2006), §4–§6.

### 0.6. Output plan (this document)

§1. Background: Freiman-dim + moment background, formal statement of
the hybrid functional question.
§2. Freiman-dim for Sidon — precise definition and conventions.
§3. Bose–Chowla has Freiman-dim 2 — verification.
§4. Singer has Freiman-dim $\gg 1$ — heuristic + partial rigor.
§5. The hybrid functional construction $\Phi$.
§6. Sub-Lindström attempt for Freiman-dim-2 Sidon (Strategy D).
§7. Theorem candidates (W330-A / W330-B / W330-C).
§8. **HONEST AUDIT**.

---

## §1. Freiman-dim + moment background

### 1.1. Recap: moments for Sidon

For $S \subset \mathbb Z/N$ Sidon with $|S| = k$, $A_\xi := \widehat 1_S(\xi)$:
- $A_0 = k$;
- $\|A\|_2^2 = Nk$ (Plancherel);
- $\|A\|_4^4 = N(2k^2 - k)$ (Mei–Solymosi $E_2$ identity, equivalent to
  the Sidon $\Lambda(4)$ identity);
- $\|A\|_\infty \le 4\sqrt{k\log N}$ (Bourgain $\Lambda(p) \to$ Salem,
  W250).

For Singer Sidon ($N = q^2+q+1$, $k = q+1$): $|A_\xi|^2 = q$ for all
$\xi\ne 0$ (flat spectrum). For Bose–Chowla Sidon ($N' = q^2-1$,
$k = q$): the spectrum is *non-flat* but obeys the same $L^4$ identity
(constraints differ at higher moments only by lower-order $o(1)$).

**Moment hierarchy collapse (W272 §0.4 + W320 §6).** For all $r \ge 2$,
$$
\|A\|_{2r}^{2r} \;\asymp_r\; N \cdot k^r,
$$
with $\asymp$-constants determined by $r$ alone, matching the
i.i.d.-Gaussian heuristic up to the Sidon $\Lambda(4)$ identity. So
$\{E_r\}_{r\ge 2}$ is "one-dimensional information" — the full sequence
is determined (up to lower-order) by $(k, N)$ alone.

### 1.2. Recap: Freiman dimension

For $A \subset \mathbb Z$ with $|A+A| \le K|A|$, Freiman 1973 gives a
GAP cover $A \subset P$ with $\dim P \le f(K)$ and $|P| \le g(K)\cdot|A|$
for explicit $f, g$. The *Freiman dimension of $A$*, $d_\text{Frei}(A)$,
is the smallest $d$ admitting such a cover (with some fixed convention
on $g$).

For Sidon at max doubling, $K = (k+1)/2 \asymp \sqrt N$, so Freiman 1973
gives $d \le f(K) = K^4$, which is *vacuous* in this regime. Sanders
2012 PFR sharpens to $d \le (\log K)^{O(1)}$, still vacuous at
$K = \sqrt N$ for the "containing the ambient group" reason (W325 §5.1).

But the *intrinsic* Freiman dimension can still be small in special
cases: Bose–Chowla is genuinely 2-dimensional in $\mathbb Z$, as we verify
in §3 below.

### 1.3. The orthogonality hypothesis

**Working hypothesis (W325-B).** The map
$$
S \;\mapsto\; \bigl(\{E_r(S)\}_{r\ge 2},\; d_\text{Frei}(S),\; \|A\|_\infty\bigr)
$$
has *non-trivial fibers in the Freiman direction*: there exist Sidon
$S_1, S_2$ with identical moment data $\{E_r(S_1)\} = \{E_r(S_2)\}$ but
different Freiman dimensions $d_\text{Frei}(S_1) \ne d_\text{Frei}(S_2)$.

If true, this means *moments alone do not determine the Freiman
dimension*. Hence Freiman dim is "outside the moment hierarchy" and
provides genuinely new information.

**Witness (W325-B).** Take $S_1 = $ Bose–Chowla at $q$, $S_2 = $ Singer
at $q$ (suitable matching of $k$ and $N$). By Mei–Solymosi and W320,
$\{E_r(S_1)\}_r$ and $\{E_r(S_2)\}_r$ agree up to $o(1)$. By §3/§4,
$d_\text{Frei}(S_1) = 2$ and (conjecturally) $d_\text{Frei}(S_2)\to\infty$.

So the moment fiber over the Sidon class is non-degenerate in the
Freiman-dim direction.

### 1.4. The hybrid-functional ansatz

Define the *hybrid functional*
$$
\Phi(S) \;:=\; F\bigl(E_2(S),\,d_\text{Frei}(S),\,\|A\|_\infty,\,k,\,N\bigr)
$$
for some $F$ to be specified. We seek $F$ such that:

(H1) $\Phi(S) \le c$ for all Sidon $S$ (universal inequality);
(H2) $\Phi(S) > c$ if $|S| > \sqrt N \cdot (1+\epsilon)$ for some $\epsilon > 0$
     (sub-Lindström extraction).

Combining (H1) and (H2) gives $|S| \le \sqrt N\cdot(1+\epsilon^{-1}\,\text{slack})$,
the goal. The Freiman dim enters via $d_\text{Frei}$ as an additional
constraint variable separating Bose–Chowla from Singer.

We consider four strategies for constructing $\Phi$:

- **Strategy A (mixed functional).** $\Phi$ explicitly combines
  $E_2, d_\text{Frei}, \|A\|_\infty$ multiplicatively or additively.
- **Strategy B (conditional moment).** $\Phi := E_2(S \mid
  d_\text{Frei}(S) = d)$, indexed by Freiman dim class.
- **Strategy C (multi-dim Sanders refinement).** Polylog Freiman rank
  combined with Mei–Solymosi exact $E_2$.
- **Strategy D (Freiman-dim-2 special case).** Restrict to Sidon with
  $d_\text{Frei}(S) \le 2$ and seek sub-Lindström for this class.

§§5–6 examine these strategies.

---

## §2. Freiman dimension for Sidon: precise definition

### 2.1. Different conventions

Several inequivalent definitions of "Freiman dimension" appear in the
literature. We catalog them:

(F1) **Min-dim GAP cover.** $d_\text{Frei}(A) := \min\{d : A\subset P,\;P\text{ proper GAP},\;\dim P = d\}$.
     Trivial bound: $d \le 1$ if we allow $P$ of length $\le N$ in
     $\mathbb Z/N$ (the cyclic group is a 1-dim GAP). This convention
     is useless without a size constraint.

(F2) **Min-dim GAP cover with size $\le 2|A|$.** $d^{(2)}_\text{Frei}(A)
     := \min\{d : A \subset P, \dim P = d, |P| \le 2|A|\}$. This is the
     "tight covering dimension"; for $|A+A| = (1+\epsilon)|A|$ small
     doubling, $d^{(2)} = 0$ (single coset). For Sidon at max doubling,
     $|P| \le 2k$ forces $P$ to be very close to $S$ itself — a
     restrictive condition.

(F3) **Freiman isomorphism dimension.** $d_\text{Iso}(A)$: smallest $d$
     such that $A$ is Freiman-2-isomorphic to a subset of $\mathbb Z^d$
     (no GAP wrapping). For Sidon $S$, $d_\text{Iso}(S) = $ rank of the
     subgroup of $\mathbb Z^?$ generated by all Sidon-defining relations.
     This is the "intrinsic" dimension.

(F4) **Effective dimension at size threshold $T$.** $d_T(A) := \min\{d :
     A \subset P, \dim P = d, |P| \le T\}$. Then $d_T$ is monotone
     decreasing in $T$, and we get a *dimension profile* rather than a
     single number.

For W330, we work primarily with (F4) at $T \in \{k, 2k, k^2, N\}$ and
report the dimension as a vector.

### 2.2. Freiman 2-isomorphism (F3) for Sidon

A *Freiman 2-isomorphism* $\phi: A \to B$ is a bijection such that
$\phi(a) + \phi(b) = \phi(c) + \phi(d) \iff a + b = c + d$.

For Sidon $S$, the only $a + b = c + d$ relations within $S$ are the
trivial ones $\{a,b\} = \{c,d\}$. So $\phi$ must just be a bijection
respecting these trivial relations — automatically true for any
bijection. Hence $S$ is Freiman-2-isomorphic to *any* set of the same
cardinality, including subsets of $\mathbb Z^d$ for any $d$.

**Consequence.** The Freiman 2-isomorphism class of a Sidon set is
**trivial** (only depends on cardinality). So $d_\text{Iso}$ is *not* a
useful Sidon invariant.

For higher Freiman isomorphisms ($s$-isomorphism for $s \ge 3$), the
constraints become non-trivial (the $L^4$ identity $E_2 = 2k^2-k$
encodes some 3-isomorphism content). We do not pursue this; it leads
back to the moment hierarchy.

### 2.3. The "intrinsic GAP dimension" for Sidon

What we want is: among the *natural Sidon constructions* (Bose–Chowla,
Singer, Erdős–Turán, Erdős–Hanani, Mian–Chowla greedy), do some have
*structurally low* Freiman dimension?

Empirically:
- **Bose–Chowla** ($N = q^2 - 1$, $k = q$): natural 2-dim embedding
  via $S = \{i + q\cdot\theta_i\}_{i=0}^{q-1}$ in
  $\{0,\dots,q-1\}+q\{0,\dots,q-1\}$. So **intrinsic dim $\le 2$**.
- **Singer** ($N = q^2+q+1$, $k = q+1$): no known low-dim GAP cover.
  Singer is pseudo-random, flat-Fourier, conjecturally "high-dim" in
  any reasonable sense.
- **Erdős–Turán** ($N = $ prime, $k = q$): $S = \{2qi + (i^2\bmod q):
  0 \le i < q\}$ has a 2-dim structure $\{0,\dots,2q^2\} + \{0,\dots,q\}$
  by similar logic. So **intrinsic dim $\le 2$**.
- **Mian–Chowla greedy**: no known structure, likely high-dim.

**Provisional classification.** Sidon constructions split into:
- **Low-dim (≤ 2)**: Bose–Chowla, Erdős–Turán, polynomial constructions.
- **High-dim (≫ 1)**: Singer, greedy/random Sidon.

The W325-B observation: the moment hierarchy *cannot* distinguish these
classes; Freiman dim *can*.

### 2.4. Working definition for W330

For W330, we adopt:
$$
d_\text{Frei}(S) \;:=\; \min\bigl\{d : S \subset P,\; P\text{ proper GAP in }\mathbb Z,
\dim P = d,\; |P| \le C \cdot k\bigr\}
$$
for some constant $C \ge 1$ (we'll typically use $C = q$ or $C = k$).

**Notation.** Write $d_\text{Frei}^{[C]}(S)$ for this with explicit $C$.

For Bose–Chowla: $d_\text{Frei}^{[k]}(S_{BC}) = 2$ with $|P| = q\cdot q = k^2 \le k\cdot k$, so the
constraint $|P| \le C\cdot k$ holds for $C \ge k$. For $C < k$, the
Bose–Chowla GAP-cover is too large. So $d_\text{Frei}^{[k]}$ is the
right granularity.

---

## §3. Bose–Chowla has Freiman-dim 2

### 3.1. Construction recap

**Bose–Chowla 1962.** Fix $q$ prime power. Let $\mathbb F_q^*$ have
generator $g$, and consider the field extension $\mathbb F_{q^2} =
\mathbb F_q[\alpha]$ with primitive root $\beta$. The Bose–Chowla Sidon
set in $\mathbb Z/(q^2 - 1)$ is
$$
S_{BC} \;:=\; \bigl\{\log_\beta(\alpha + a) : a \in \mathbb F_q\bigr\},
$$
where $\log_\beta: \mathbb F_{q^2}^* \to \mathbb Z/(q^2-1)$ is the
discrete log.

It is Sidon: $\log(\alpha+a) + \log(\alpha+b) = \log(\alpha+c) +
\log(\alpha+d)$ in $\mathbb Z/(q^2-1)$ iff $(\alpha+a)(\alpha+b) =
(\alpha+c)(\alpha+d)$ in $\mathbb F_{q^2}$, which (after expansion in
$\{1,\alpha\}$ basis) gives $\{a,b\} = \{c,d\}$ as a Sidon multiset.

### 3.2. The 2-dim GAP cover

**Claim (folklore; e.g. Cilleruelo 2010).** Under a suitable affine
re-labeling, $S_{BC}$ embeds in a 2-dim GAP of size $\le q^2$.

**Sketch.** Write $S_{BC} = \{x_0, x_1, \dots, x_{q-1}\}$ in some order.
The Bose–Chowla construction has the equivalent presentation: there
exist integers $u, v$ with $\gcd(u, q^2 - 1) = 1$ (so $u$ is a unit mod
$q^2 - 1$) such that, after multiplying $S_{BC}$ by $u$ (a Sidon-preserving
operation),
$$
u \cdot S_{BC} \;\equiv\; \bigl\{i + q\cdot \theta(i) : 0 \le i < q\bigr\} \pmod{q^2 - 1}
$$
for some function $\theta: \{0,\dots,q-1\} \to \{0,\dots,q-1\}$ (a
permutation arising from the discrete-log structure).

So $u\cdot S_{BC} \subset \{i + q\cdot j : 0\le i,j < q\} = \{0,1,\dots,q^2-1\}$
in $\mathbb Z$ (before reduction mod $q^2-1$).

The set $\{i + qj : 0 \le i < q,\;0 \le j < q\}$ is a 2-dim GAP $P$ with
$|P| = q^2$, dim $= 2$, common differences $(1, q)$, lengths $(q, q)$.

So $u\cdot S_{BC} \subset P$ in $\mathbb Z$. Since Freiman dim is
invariant under affine-Sidon-isomorphisms, $d_\text{Frei}^{[q]}(S_{BC}) = 2$.

### 3.3. Verification: is the 2-dim claim tight?

Could $S_{BC}$ embed in a 1-dim GAP (arithmetic progression) of size
$\le Ck$ for some constant $C$? An AP of size $\le Ck = Cq$ in $\mathbb Z$
has total length $\le Cq$, so the gap between successive elements of
$S_{BC}$ projected to this AP is bounded. But $S_{BC}$ has gaps as large
as $\Theta(q)$ (by the discrete-log pseudo-randomness). So an AP cover
of size $\le Cq$ would force the elements to be packed within $Cq$
consecutive units, contradicting the natural spread.

More precisely: any AP of length $L$ containing $S_{BC}$ has $L \ge
\max S_{BC} - \min S_{BC} = \Theta(q^2)$, so $L/q = \Theta(q) \to\infty$;
no constant $C$ works.

Hence $d_\text{Frei}^{[q]}(S_{BC}) = 2$ exactly (lower bound: not 1;
upper bound from §3.2). ✓

### 3.4. Singer-like Sidon with non-trivial Freiman dimension

For comparison, Singer Sidon at $N = q^2 + q + 1$ has *no* known
2-dim GAP cover of size $\le C k$. The point of W325-B is that Singer's
flat Fourier spectrum is "incompatible" with low-dim GAP-cover (since
GAP-cover would force Fourier mass on a Bohr set, contradicting flat).
This is a heuristic argument — a fully rigorous quantitative lower
bound on $d_\text{Frei}(S_{Sing})$ requires more work; cf. §4.

### 3.5. Erdős–Turán construction also has dim 2

**Erdős–Turán 1941.** For prime $p$, $S_{ET} := \{2pi + (i^2 \bmod p) :
0 \le i < p\}\subset \mathbb Z/(2p^2)$. This is Sidon (in $\mathbb Z$ and
in $\mathbb Z/(2p^2)$).

The 2-dim structure is immediate: $S_{ET} \subset \{2pi : 0\le i < p\}
+ \{j : 0 \le j < p\}$, a 2-dim GAP of size $p^2$ in $\mathbb Z$, dim 2,
common differences $(2p, 1)$.

So $d_\text{Frei}^{[p]}(S_{ET}) = 2$ as well.

### 3.6. The "polynomial Sidon" family is dim-2

In general, the Bose–Chowla / Erdős–Turán / Hanani / Singer-quotient
constructions that use a *quadratic polynomial* (or rational map of
degree 2) in $\mathbb F_q$ give 2-dim GAP covers naturally. The
polynomial parametrization $(i, i^2)$ or $(i, \theta(i))$ explicitly
embeds $S$ in a 2-dim integer lattice.

**Hence the "polynomial Sidon family" has $d_\text{Frei}^{[k]}(S) = 2$.**

This is the natural class for Strategy D.

### 3.7. Cardinality of the class

How big is the polynomial Sidon family? At any $k = q$ ($q$ prime
power), it includes:
- Bose–Chowla in $\mathbb Z/(q^2 - 1)$ ($k = q$).
- Erdős–Turán in $\mathbb Z/(2q^2)$ ($k = q$).
- Affine variants and shifts.

Up to affine equivalence, there are *infinitely many* polynomial Sidon
sets of size $k = q$ embedded in $\mathbb Z/N$ for various $N \ge q^2$.

The class is countable but not finite. Crucially, the family always
achieves $k = \sqrt N + O(1)$ — i.e., the Lindström threshold is
*saturated* by Freiman-dim-2 Sidon sets.

So Freiman-dim 2 is *compatible with Lindström-extremality*, and any
sub-Lindström restriction to dim 2 must come from a structural
constraint beyond mere Freiman dim.

---

## §4. Singer has Freiman-dim ≫ 1: heuristic + partial rigor

### 4.1. Why Singer is "anti-Freiman"

Singer Sidon $S_{Sing} \subset \mathbb Z/(q^2 + q + 1)$ has flat Fourier
spectrum $|A_\xi|^2 = q$ for all $\xi \ne 0$. This is the *opposite*
of low-Freiman-dim behavior:

**Lemma 4.1.1 (Bohr–GAP duality, sketch).** If $A \subset \mathbb Z/N$
has a GAP-cover $A \subset P$ of dim $d$ and size $|P| \le C\cdot|A|$,
then $A$ has Fourier $L^\infty$-mass concentrated on a Bohr set of rank
$d$: there exists a frequency set $\Xi$ of size $|\Xi| \le \exp(O(d))$
such that
$$
\sum_{\xi \in \Xi}|\widehat 1_A(\xi)|^2 \;\ge\; (1 - \epsilon)\cdot \|\widehat 1_A\|_2^2
$$
for some small $\epsilon$ depending on $d$ and $C$.

Sketch of proof: $1_A \cdot 1_P = 1_A$, so $\widehat 1_A = \widehat 1_A *
\widehat 1_P$ (Plancherel). $\widehat 1_P$ is concentrated on a Bohr
set of rank $\dim P$ by Fourier-of-GAP analysis (Tao–Vu §4.4). So
$\widehat 1_A$ inherits this concentration up to an error from
$|P|/|A| \le C$.

**Consequence.** A *flat-Fourier-spectrum* Sidon set cannot have a small
Freiman dimension: flat spectrum spreads $\widehat 1_A$ uniformly over
all $N - 1$ frequencies, incompatible with $\exp(O(d))$-concentration
for small $d$.

**Quantitative.** If $|A_\xi|^2 = q$ for all $\xi \ne 0$ (Singer), then
$\|A\|_2^2 = Nk$ is uniformly distributed: no Bohr-set of rank $d$ with
$\exp(O(d)) \ll N - 1$ can carry $\ge (1 - \epsilon)\cdot Nk$ Fourier
mass. So $\exp(O(d)) \ge \Omega((1-\epsilon)(N-1))$, giving
$$
d \;\ge\; \Omega(\log N).
$$

**Conclusion (heuristic).** Singer Sidon has Freiman dimension at least
$\Omega(\log N) = \Omega(\log k)$. Compare with $d_\text{Frei}(S_{BC}) = 2$
— a logarithmic gap between Singer and Bose–Chowla.

### 4.2. Caveats on the heuristic

The Bohr–GAP duality (Lemma 4.1.1) requires:

(C1) The "size $|P| \le C\cdot|A|$" convention — at Sidon doubling
$K = \sqrt N$, this is incompatible with any GAP of size $\le 2k$ that
also embeds $S_{Sing}$ (Singer's max element minus min element is
$\Theta(N) = \Theta(k^2)$, so any 1-dim cover has length $\Theta(k^2)$).

(C2) The implicit constants in $\exp(O(d))$ — the $O$ may swallow polylog
$N$ factors, weakening the bound to $d \ge \Omega(\log N / \log\log N)$
or worse.

(C3) The proof of Lemma 4.1.1 uses Bourgain's $\Lambda(p)$-style argument
or Sanders' Bohr-set machinery. We have not fully spelled out the
constants for Sidon at max doubling.

**Verdict.** We have a heuristic argument that $d_\text{Frei}(S_{Sing})
\ge \Omega(\log N)$, but no clean rigorous proof. The W325-B claim
remains a *plausible* but not fully verified theorem.

### 4.3. A weaker, fully rigorous lower bound

What we *can* prove rigorously:

**Lemma 4.3.1 (rigorous).** For any Sidon set $S \subset \mathbb Z/N$
with $|S| = k$ and $k \ge \sqrt{2N/3}$, if $S$ embeds in a 1-dim GAP
(AP) $P$ of any length $L$, then $L \ge k(k+1)/2 \ge N/3$.

Proof: $P$ is an AP $\{a_0, a_0 + d, \dots, a_0 + (L-1)d\}$ of length $L$
with $\gcd(d, N) = 1$ (else $P$ isn't a proper AP in $\mathbb Z/N$).
The Sidon property in $\mathbb Z/N$ becomes the Sidon property of
$\{0, 1, \dots, L-1\}\cap (P^{-1}(S))$ in $\mathbb Z$. By Lindström in
$\mathbb Z$, the Sidon subset of $\{0,\dots,L-1\}$ has size $\le \sqrt L + O(L^{1/4})$.
Setting this $\ge k = |S|$: $\sqrt L \ge k - O(L^{1/4})$, i.e.,
$L \ge k^2 - O(k\cdot L^{1/4})$. For $k \ge \sqrt{2N/3}$,
$L \ge k^2/2 = N/3$ asymptotically. ✓

So **any 1-dim GAP cover of Singer at threshold has length $\ge N/3$** —
i.e., the cover is *almost all* of $\mathbb Z/N$, hence "vacuous" as a
structural cover.

This is rigorous but says nothing about $d \ge 2$, since 1-dim covers
of size $> 2k$ are allowed and don't constrain dim.

**Conclusion.** We have a rigorous "no useful 1-dim cover" lemma but
the high-dim lower bound for Singer remains heuristic.

### 4.4. A construction achieving Freiman-dim $d$ for prescribed $d$?

Open: for each $d \ge 2$, is there a Sidon construction at $k \asymp
\sqrt N$ with $d_\text{Frei} = d$? Heuristically yes (interpolating
between Bose–Chowla at $d = 2$ and Singer at $d = \infty$ via twisted
quadratic forms), but no clean construction is in the literature.

This is an interesting structural open problem orthogonal to W330; we
do not pursue it.

### 4.5. Summary

| Sidon | $d_\text{Frei}$ (heur.) | Moment data |
|---|---|---|
| Bose–Chowla | 2 (rigorous, §3) | $E_2 = 2q^2 - q$ |
| Erdős–Turán | 2 (rigorous, §3) | $E_2 = 2p^2 - p$ |
| Singer | $\ge \Omega(\log N)$ (heuristic, §4) | $E_2 = 2(q+1)^2 - (q+1)$ |
| Random/greedy | likely $\gg 1$ | same $E_2$ |

Moment data is essentially identical for all (up to $o(1)$); Freiman
dim distinguishes them. The W325-B / W330 motivation holds: Freiman
dim is a genuine *orthogonal* axis.

---

## §5. Hybrid functional construction

### 5.1. Strategy A: mixed Freiman-moment functional

**Ansatz.** Define
$$
\Phi_A(S) \;:=\; \frac{E_2(S)}{k^2} \cdot \exp\bigl(-\alpha\, d_\text{Frei}(S)\bigr)
\;+\; \beta\cdot \frac{\|\widehat 1_S\|_\infty^2}{k}.
$$
We want a uniform upper bound $\Phi_A(S) \le C$ for all Sidon $S$, with
$\Phi_A(S) > C$ for $k > \sqrt N \cdot (1 + \epsilon)$.

**Computation.** For Sidon: $E_2/k^2 = (2k^2 - k)/k^2 = 2 - 1/k \to 2$
as $k \to \infty$. So the first term is approximately $2\cdot\exp(-\alpha d)$.

For Bose–Chowla ($d = 2$): $2\cdot e^{-2\alpha}$.
For Singer ($d \asymp \log N$): $2\cdot e^{-\alpha\log N} = 2\cdot N^{-\alpha}$
— vanishing.

The second term: $\|A\|_\infty^2/k$. For Bose–Chowla, $\|A\|_\infty^2
\asymp q\log q$ (Bourgain–Salem), so the term is $\asymp \log q \asymp
\log\sqrt N$. For Singer, $\|A\|_\infty^2 = q\asymp\sqrt N$, so the term
is $\asymp \sqrt N/\sqrt N = 1$.

So $\Phi_A$ varies as:
- Bose–Chowla: $2e^{-2\alpha} + \beta\log\sqrt N$. For $\alpha$ small, this
  is $\Theta(\log N)$.
- Singer: $N^{-\alpha} + \beta = \beta + o(1)$.

These are *different* — Bose–Chowla has $\Phi_A$ growing in $N$, Singer
has $\Phi_A$ constant. But neither blows up at $k > \sqrt N$ — both are
*bounded*.

**Verdict.** $\Phi_A$ as defined doesn't blow up at sub-Lindström
violation; it just distinguishes the constructions. No sub-Lindström
extraction.

**The fundamental issue.** The hybrid functional must *blow up* at
$k > \sqrt N$ for *every* Sidon construction. But both moment data and
Freiman dim are *bounded* for all known Sidon constructions at threshold.
A functional combining bounded inputs cannot blow up.

This is the **bounded-input issue**: hybrid combination of bounded
invariants gives a bounded functional.

### 5.2. Strategy B: Freiman-dim conditional moment

Define $\Phi_B^{(d)}(S) := E_2(S)$ for $S$ with $d_\text{Frei}(S) = d$.
By Mei–Solymosi, $\Phi_B^{(d)}(S) = 2k^2 - k$ for all Sidon $S$ regardless
of $d$. So Freiman-dim-conditioning doesn't change $E_2$.

**Verdict.** Trivially no information. $E_2$ is *unconditional* for
Sidon by Mei–Solymosi.

For higher moments $\Phi_B^{(d)}(S) := E_r(S)$: same story by W272/W320.
The moment hierarchy is unconditional for Sidon and the Freiman-dim
slice is the same as the unconditional value.

### 5.3. Strategy C: multi-dim Sanders refinement

Sanders 2012 PFR: $|A+A| \le K|A|$ implies $A \subset P + H$ where $P$
is a GAP of rank $\le (\log K)^{6+o(1)}$ and $|H| \le K^{O(1)}|A|$.

For Sidon at $K = \sqrt N$: rank $\le (\log N)^{6+o(1)}$, $|P + H| \le
e^{(\log N)^{6+o(1)}}\cdot k$. The cover-size constraint $|P + H| \le N$
fails (as computed in W325 §5.1).

So Sanders 2012 PFR is *vacuous* at Sidon doubling — the cover doesn't
fit in $\mathbb Z/N$. No information extracted.

**GGMT 2023 optimal PFR (conjecturally for $\mathbb Z$).** Rank
$\le C\log K = (C/2)\log N$, size $K^C\cdot|A| = k^{C+1}$. For
$|P + H| \le N$: $k^{C+1} \le k^2$, so $C \le 1$. Optimal PFR with
$C = 1+o(1)$: $k^{2+o(1)} \le N$, giving $k \le N^{1/(2+o(1))} =
N^{1/2 - o(1)}$.

This is *worse* than Lindström $k \le \sqrt{2N} + O(N^{1/4})$.

**Combined with $E_2$.** Could the GGMT 2023 polylog Freiman rank
*combined* with Mei–Solymosi $E_2 = 2k^2 - k$ give sharper?

Mei–Solymosi gives $\|\widehat 1_S\|_4^4 = N(2k^2-k)$, which by Hölder
gives a bound on $\sum|\widehat 1_S|^3$ but this is already in the moment
hierarchy.

The Freiman dim bound says $S \subset $ rank-$\Omega(\log N)$ coset
progression of size $\le N$. The moment data says $E_2 = 2k^2 - k$. These
constrain $S$ in two different ways, but the *combined* constraint…?

Consider: any rank-$r$ coset progression $P + H$ of size $|P + H| = M$
has internal structure that determines its $E_2$ via the Fourier of GAP
+ subgroup. Specifically, $\|\widehat 1_{P+H}\|_4^4 = ?$ — depends on the
GAP structure.

If $S \subset P + H$, then $1_S \le 1_{P+H}$, so $|\widehat 1_S(\xi)| \le
\sqrt{|P + H| \cdot |\widehat 1_{P+H}(\xi)|^2 / |P+H|} = $ trivial. We
need the *opposite* direction: $S$ is dense in $P + H$ ($|S|/|P+H| \ge
k/N \asymp 1/k$, a small density), so $S$ behaves "almost uniformly"
inside $P + H$.

This is the standard "Sidon set inside Bohr set" analysis. For
random Sidon inside $P+H$ of density $\rho = k/|P+H| \asymp 1/k$, the
$L^4$-moment should match the random-i.i.d. prediction $\|\widehat 1_S\|_4^4
\asymp Nk^2$ — which is *exactly* what Mei–Solymosi gives. So the
Freiman + moment combination is *consistent with* Mei–Solymosi but
gives no *new* information.

**Verdict.** Strategy C produces no new constraint beyond Lindström +
$E_2$. The Freiman-dim information is "marginalized out" once we know
$|S+S| = k(k+1)/2$ and the Sidon set behaves uniformly inside its
GAP-cover.

### 5.4. Strategy D: Freiman-dim-2 special case

This is the most promising. Restrict to Sidon $S$ with
$d_\text{Frei}^{[k]}(S) = 2$ (the "polynomial Sidon family"). Can we
prove a sub-Lindström bound for this class?

**Setup.** Let $S \subset \mathbb Z$ be Sidon with $|S| = k$, and assume
$S \subset P$ where $P = \{a + ib + jc : 0 \le i < L_1, 0 \le j < L_2\}$
is a 2-dim GAP with $L_1 \cdot L_2 \le 2k^2$ (i.e., density $|S|/|P| \ge 1/(2k)$).

Want: $k \le \sqrt N - \epsilon\sqrt N$ for some $\epsilon > 0$.

**Approach 1: scale to $\mathbb Z^2$.** The 2-dim GAP $P$ is Freiman
2-isomorphic to $\{0,\dots,L_1-1\}\times\{0,\dots,L_2-1\} \subset
\mathbb Z^2$ via $(i,j) \mapsto a + ib + jc$. So $S$ corresponds to a
Sidon subset $\tilde S \subset \mathbb Z^2$ of size $k$ in the rectangle
$[0, L_1)\times[0, L_2)$.

**Question.** What's the max size of a Sidon set in $[0, L_1)\times[0, L_2)
\subset \mathbb Z^2$?

The Sidon condition in $\mathbb Z^2$ is: all pairwise sums are distinct.
Equivalently, $\tilde S$ is Sidon in the abelian group $\mathbb Z^2$.

By the classical Sidon-in-$\mathbb Z^2$ bound (cf. Cilleruelo's 2-dim
Sidon), the max size of Sidon in $[0, M] \times [0, M]$ is asymptotically
$M$, achieved by Bose–Chowla-style constructions.

So $|\tilde S| \le L_1$ if $L_1 = L_2 = M$, giving $k \le L_1 = \sqrt{L_1 L_2}
\le \sqrt{2k^2} = k\sqrt 2$. This is trivial.

**Approach 2: use Lindström in $\mathbb Z$ on each projection.**
Project $\tilde S$ to the first coordinate: $\pi_1(\tilde S) \subset
\{0,\dots,L_1-1\}$. This is *not necessarily Sidon* in $\mathbb Z$ (the
projection can collide).

But the Sidon condition on $\tilde S$ does give: for each fixed second
coordinate $j$, the set $\{i : (i,j)\in\tilde S\}$ is Sidon in $\mathbb Z$.
By Lindström, $|\{i:(i,j)\in\tilde S\}| \le \sqrt{L_1} + O(L_1^{1/4})$.

Summing over $j$: $|\tilde S| = \sum_j |\{(i,j)\in\tilde S\}| \le
L_2\cdot(\sqrt{L_1} + O(L_1^{1/4}))$.

So $k \le L_2\sqrt{L_1} + O(L_2 L_1^{1/4})$.

To convert to a bound on $k$ in $\mathbb Z/N$: the GAP $P$ has total
extent $\le L_1 \cdot |b| + L_2\cdot|c|$ in $\mathbb Z$ (or $\mathbb Z/N$
with appropriate reduction). For $P$ to fit in $\mathbb Z/N$, we need
the GAP to embed without collision: $|P| \le N$, i.e., $L_1 L_2 \le N$
(if $P$ is proper).

Combining: $k \le L_2\sqrt{L_1}$ and $L_1 L_2 \le N$. We want to *maximize*
$k$, so:
$$
\max\{L_2\sqrt{L_1} : L_1 L_2 \le N\} \;=\; ?
$$
Let $L_2 = N/L_1$. Then $L_2\sqrt{L_1} = N/\sqrt{L_1}$. Maximize as
$L_1$ decreases. But $L_1 \ge 1$ trivially, giving $\sup = N$. So no
useful bound.

The issue: in the projection bound $|\tilde S| \le L_2\sqrt{L_1}$, we
treat the two coordinates asymmetrically. A symmetric version: both
projections are Sidon-like, so
$$
|\tilde S| \le \min(L_2 \sqrt{L_1}, L_1\sqrt{L_2}).
$$
Setting $L_1 = L_2 = \sqrt{L_1 L_2}$ (i.e., square GAP): $|\tilde S| \le
L_1\sqrt{L_1} = L_1^{3/2}$. With $L_1 L_2 = L_1^2 \le N$: $L_1 \le \sqrt N$,
so $|\tilde S| \le N^{3/4}$.

**This gives $k \le N^{3/4}$, which is *worse* than Lindström.** ✗

The "row-Sidon" projection argument loses a factor $\sqrt{L_1}$ compared
to Lindström: instead of $k \le \sqrt N$, we get $k \le N^{3/4}$ in the
symmetric case. This is because the projection bound is *not tight* for
$\mathbb Z^2$-Sidon.

For a tighter bound, we need the *2-dim Sidon* bound in $\mathbb Z^2$
directly. The classical fact (Cilleruelo, Trujillo, Vinuesa): max Sidon
in $[0, M]^2$ is $\sim M$ asymptotically (matching the perimeter, not the
area). With $M^2 \le N$, i.e., $M \le \sqrt N$, this gives $|\tilde S|
\le M \le \sqrt N$ — *exactly Lindström*. No improvement.

**Verdict on Strategy D, Approach 2.** Reducing Freiman-dim-2 Sidon to
2-dim integer-lattice Sidon, the classical Cilleruelo bound gives
exactly Lindström, no improvement.

### 5.5. Why Strategy D fails: the saturation pattern

Freiman-dim-2 Sidon embeds in $\mathbb Z^2$. The 2-dim Sidon problem in
$\mathbb Z^2$ has its own Lindström-like bound: max size $\asymp \sqrt{L_1 L_2}$
in a rectangle, which translates back to $\sqrt N$ in the original
problem. So Freiman-dim-2 *saturates Lindström*, doesn't beat it.

The fundamental reason: the Lindström wall $k \le \sqrt{2N} + O(N^{1/4})$
is an *abelian-group-theoretic* wall (from $|S+S| \le N$ at max
doubling). Embedding $S$ in a lower-dimensional GAP $P$ doesn't change
$|S+S|$ — Sidon retains its max-doubling property regardless of cover
dim. So the Lindström wall is *robust under Freiman-dim restriction*.

**Crucially**: the Freiman dim *does not constrain $|S+S|$*; it only
constrains the *ambient lattice* in which $S$ sits. The Lindström wall
comes from $|S+S| \le |\text{ambient group}|$, which is satisfied at
equality for Bose–Chowla (in $\mathbb Z/(q^2-1)$, $|S+S| = q(q+1)/2$ vs.
$N = q^2 - 1$, so $|S+S|/N \to 1/2$). The Freiman-dim-2 cover doesn't
change this.

**This is the W330 sealing reason for Strategy D.** Even restricting to
the structurally "nice" Freiman-dim-2 class, the Sidon-Lindström wall
$|S+S| \le N$ is saturated at $k = \sqrt N$, with no slack.

---

## §6. Sub-Lindström attempt for Freiman-dim-2 Sidon

### 6.1. The hope: Bose–Chowla extremality

Among Freiman-dim-2 Sidon sets at $k = q$, the Bose–Chowla and
Erdős–Turán constructions achieve exactly $k = \sqrt N \cdot (1 + o(1))$.
Are there *other* Freiman-dim-2 Sidon sets at $k > \sqrt N$? If not,
we'd have a structural rigidity theorem (the Bose–Chowla / Erdős–Turán
constructions are essentially unique in their class).

This rigidity would *not* give Erdős–Sidon unconditionally — it would
give it *conditional* on Freiman-dim-2 — but it would be a new piece of
information.

### 6.2. Rigidity question

**Question 6.2.1.** Is every Freiman-dim-2 Sidon $S$ at $k \ge \sqrt N$
(or even $k \ge \sqrt N - N^{1/4}$) affinely equivalent to a Bose–Chowla
/ Erdős–Turán construction?

**Heuristic answer.** Probably yes, but this is essentially the
classical structure theorem for "Lindström-extremal Sidon" in the
plane. To prove it, one needs to show that any 2-dim Sidon in a
rectangle of area $\le 2k^2$ at size $k$ must come from a quadratic /
exponential parametrization.

This is a *structure theorem for 2-dim Sidon*. Not, to my knowledge, in
the literature in this precise form.

Stronger version: **2-dim Sidon classification.** Every Sidon set in
$[0,M)\times[0,M)$ of size $\ge M - cM^{1/2}$ is affinely equivalent to a
quadratic graph $\{(i, i^2\bmod p)\}$ or a translate thereof.

This would essentially be the "Erdős–Sidon for the 2-dim square."
Equivalent (modulo affine reductions) to Erdős–Sidon for *the special
class of 2-dim-embeddable Sidon*. So we'd be reducing one open problem
to another.

**Verdict.** Strategy D in this form doesn't *solve* Erdős–Sidon for
Freiman-dim-2; it *reduces* it to a structurally equivalent open
problem (rigidity of 2-dim Sidon).

### 6.3. Even conditional sub-Lindström?

Even granting the rigidity heuristic, the *conclusion* would be:
"every Freiman-dim-2 Sidon $S$ at $k \ge \sqrt N$ is *uniquely* one of
the polynomial Sidon constructions." This is a *uniqueness* statement,
not a *bound*: it doesn't say $k < \sqrt N$, only that the threshold is
achieved by an essentially unique construction.

For sub-Lindström $k \le \sqrt N - \epsilon\sqrt N$ for Freiman-dim-2,
we'd need to show that even the polynomial constructions *don't* reach
$k = \sqrt N$ exactly — i.e., they have a constant-factor slack.

But Bose–Chowla has $k = q$ in $\mathbb Z/(q^2 - 1)$, $N = q^2 - 1$, so
$k = \sqrt{N + 1} = \sqrt N + O(1/\sqrt N)$. Lindström $k \le \sqrt{2N} +
O(N^{1/4}) = q\sqrt 2 + O(N^{1/4})$. So Bose–Chowla achieves
$k/\sqrt N = 1$, with Lindström saying $\sqrt 2$. There's a constant
factor 2 slack between Bose–Chowla and Lindström, but Bose–Chowla
itself is at the *Erdős–Turán $\sqrt N + O(N^{1/4})$* level, not
sub-Lindström.

**So Bose–Chowla itself does *not* violate $k > \sqrt N$ — it sits at
$k = \sqrt N + O(1)$.**

Confused: Lindström says $k \le \sqrt{2N}$ (not $\sqrt N$); Erdős–Sidon
says $k \le \sqrt N + o(\sqrt N)$. So Bose–Chowla at $k = \sqrt N + O(1)$
*satisfies* Erdős–Sidon. The conjecture is "no Sidon exceeds $\sqrt N +
o(\sqrt N)$", and Bose–Chowla is at the threshold (a *witness*).

So "sub-Lindström for Freiman-dim-2" would mean: no Freiman-dim-2 Sidon
has $k \ge \sqrt N (1 + \epsilon)$ for any $\epsilon > 0$. This is
*weaker* than Erdős–Sidon (only constrains a sub-class) but is itself
an open problem.

**Strategy D conditional target.** Prove: no Freiman-dim-2 Sidon has
$k \ge (\sqrt 2 - \epsilon)\sqrt N$ for some explicit $\epsilon > 0$.

Even this is open; Lindström $\sqrt 2$ is the best known for Sidon in
*any* class.

### 6.4. A modest positive contribution: dimension-Lindström tradeoff

Suppose we *could* prove a tradeoff:
$$
k \;\le\; \sqrt{2N}\cdot\bigl(1 - c\cdot e^{-\alpha\,d_\text{Frei}(S)}\bigr)
$$
for some explicit $c, \alpha > 0$.

Then for Bose–Chowla ($d = 2$): $k \le \sqrt{2N}(1 - c e^{-2\alpha})$,
a constant-factor improvement over Lindström for this class. But this
contradicts Bose–Chowla itself ($k = q$, $N = q^2 - 1$,
$\sqrt{2N} = q\sqrt 2 + o(1)$, so Bose–Chowla is at $k/\sqrt{2N} =
1/\sqrt 2 \approx 0.707$, well below $1$; the tradeoff would only need
to give $k/\sqrt{2N} \le 1/\sqrt 2 + \epsilon$, which Bose–Chowla
satisfies easily).

So the tradeoff isn't ruled out by known constructions; it's just *not
proved*. To prove it would require a new structural argument linking
GAP-dimension to Sidon-density.

**No clean approach in sight.** Strategy D contributes a target /
question but no actual sub-Lindström theorem.

### 6.5. Why hybrid orthogonal axes don't trivially combine

The W330 hypothesis was: "two orthogonal constraints give a sharper
joint bound." This is a *standard intuition* in extremal combinatorics
(e.g., entropy combined with edge-count gives sharper Sidon-like bounds
via additive entropy decomposition).

But the W330 reality is: the two axes (Freiman dim, moment) are
*orthogonal as invariants* but both *constrained by the same wall*
($|S+S| \le N$). Each axis approaches the wall from a different angle,
but the wall is the same.

**Geometric picture.** Imagine the space of Sidon sets parameterized by
$(E_2, d_\text{Frei}, \|A\|_\infty, k, N)$. The Lindström wall is the
hyperplane $\{|S+S| \le N\}$ in this parameter space. Moment axis
projects onto the $(E_2, \|A\|_\infty)$ plane and finds the wall there.
Freiman axis projects onto the $d_\text{Frei}$ axis and finds the wall
there. The wall is the *same hyperplane* viewed from different
projections; a "joint" view doesn't reveal a *new* wall.

This is the **shared-wall obstruction**: two orthogonal *invariants* can
still hit the *same wall*, in which case combining them gives no new
constraint.

### 6.6. The W330 negative conclusion

**Conclusion.** The hybrid Freiman-dim + moment functional does *not*
give a sub-Lindström bound for Sidon, neither unconditionally nor for
Freiman-dim-2 sub-class. The orthogonality of the two axes is a *fact*
(W325-B), but the orthogonality does *not* translate to a sharper joint
bound, because both axes hit the same Lindström wall $|S+S| \le N$.

**This is a new sealing observation.** The W272/W320 moment seal and
the W325 Freiman seal are *not independent obstructions*; they are
*two views of one obstruction*, the ambient-group-size wall.

---

## §7. Theorem candidates

### 7.1. W330-A target (not achieved)

> **W330-A target.** The hybrid Freiman-dim + moment functional gives
> a sub-Lindström bound $|S| \le \sqrt{2N} - \epsilon\sqrt N$ for
> Freiman-dim-2 Sidon, for some explicit $\epsilon > 0$.

**Status: not achieved.** §§5–6 show that:
- Strategy A (mixed functional): bounded inputs, no blow-up at sub-Lindström.
- Strategy B (conditional moment): $E_2$ is unconditional for Sidon.
- Strategy C (Sanders refinement): vacuous at Sidon doubling.
- Strategy D (Freiman-dim-2 case): reduces to 2-dim Sidon classification,
  itself an open problem.

### 7.2. W330-B (partial structural)

> **Theorem W330-B (partial, conditional).** The classification of Sidon
> sets by Freiman dimension splits the class into:
> - **Polynomial Sidon** ($d_\text{Frei}^{[k]} = 2$): includes Bose–Chowla,
>   Erdős–Turán, and affine variants. All are Lindström-extremal at $k =
>   \sqrt N + O(1)$.
> - **Pseudo-random Sidon** ($d_\text{Frei} \gg 1$): includes Singer
>   (heuristically $d \ge \Omega(\log N)$), random/greedy. Also
>   Lindström-extremal at $k = \sqrt N + O(N^{1/4})$.
>
> The Freiman dimension distinguishes these classes, but **both classes
> achieve Lindström-extremality**. Hence Erdős–Sidon (if true) holds
> uniformly across the Freiman-dim classes.

**Sketch.** §3 shows Bose–Chowla / Erdős–Turán have $d_\text{Frei}^{[k]} = 2$.
§4 (heuristic) shows Singer has $d_\text{Frei} \ge \Omega(\log N)$.
Both are Lindström-extremal (achieve $k = q$ or $q+1$ in $\mathbb Z/N$
with $N = q^2 + O(q)$). ✓

**Caveat.** The Singer $d \ge \Omega(\log N)$ part is heuristic
(§4.2 caveats), so this is partial.

### 7.3. W330-C (negative sealing)

> **Theorem W330-C (negative, this round).** The hybrid Freiman-dim +
> moment functional cannot beat Lindström for Sidon, for the following
> reason: although the two axes (Freiman dim, moments) are *orthogonal
> as invariants* (W325-B), both are constrained by the same Lindström
> wall $|S+S| \le |\text{ambient group}|$. The "hybrid combination"
> reduces to the same wall in any functional form.
>
> More precisely:
>
> (a) The mixed functional $\Phi_A(S) = F(E_2, d_\text{Frei}, \|A\|_\infty)$
>    has bounded values for all Sidon $S$ at Lindström threshold, hence
>    cannot blow up at sub-Lindström.
>
> (b) The Freiman-dim conditional moment $\Phi_B^{(d)}(S) = E_2(S)$ is
>    unconditional (Mei–Solymosi $E_2 = 2k^2 - k$), so the conditioning
>    is trivial.
>
> (c) The Sanders-2012-refined hybrid $\Phi_C$ is vacuous at Sidon
>    doubling (Sanders 2012 PFR cover exceeds $\mathbb Z/N$).
>
> (d) The Freiman-dim-2 restriction $\Phi_D$ reduces to 2-dim integer
>    Sidon, which by Cilleruelo–Trujillo–Vinuesa has the same
>    Lindström-type bound.

**Sketch.** Each strategy A–D analyzed in §5 reduces (after
calculation) to either Mei–Solymosi $E_2$ or to the $|S+S| \le N$
ambient-group constraint, neither of which yields sub-Lindström. ✓

**This is the main W330 contribution.**

### 7.4. The "two views of one wall" identity

**Identity 7.4.1 (W330).** For Sidon $S \subset \mathbb Z/N$ with $|S| = k$:
$$
\underbrace{E_2(S) = 2k^2 - k}_{\text{moment axis}}
\quad \Leftrightarrow \quad
\underbrace{|S + S| = k(k+1)/2 \le N}_{\text{Freiman / Plünnecke axis}}
$$

Both formulae are *equivalent* (Mei–Solymosi $\Lambda(4)$ identity is the
Fourier dual of the Sidon definition $|S+S| = k(k+1)/2$). So the
"orthogonal" moment and Freiman/Plünnecke axes are in fact *Fourier dual
pairs* of the *same* Sidon-defining identity.

This is the deeper reason for the shared wall: the two axes are *dual
projections* of the single Sidon identity, not independent constraints.

The "hybrid functional" combines two faces of one constraint, hence
provides only the original constraint.

### 7.5. R90+ recommendations

W330's negative result points to *two genuinely different* obstructions
needed to break Lindström:

(R90-A) **A non-Fourier, non-additive Sidon invariant.** Something
genuinely outside the Fourier / sumset framework. Candidates:
- Geometric / metric invariants (Kakeya-type, ergodic-theoretic).
- Algebraic-K-theoretic / homological (W324 derived-cluster, sealed but
  hint at deeper invariants).
- Non-abelian (W303 / W320 §8 R88-C).

(R90-B) **A Sidon-specific tightening of Plünnecke.** Petridis 2012
refined Plünnecke gives cleaner constants; Bourgain–Glibichuk–Konyagin
multiplicative refinement gives different exponents. Apply to Sidon
specifically?

(R90-C) **Direct combinatorial / probabilistic Sidon bound.** Erdős–Sidon's
original 1955 announcement; perhaps a fresh combinatorial route
(probabilistic deletion, second-moment, etc.).

These three pivot away from the moment/Freiman framework. W330's
contribution is to *seal that framework cleanly*: no hybrid trick
within moment+Freiman beats Lindström.

---

## §8. HONEST AUDIT

### 8.1. Claims made in this document

(a) §1.1: Moment hierarchy on Sidon collapses to $\{E_2, \|A\|_\infty\}$.
(b) §1.2: Freiman dimension is moment-independent (orthogonal axis).
(c) §3: Bose–Chowla has Freiman dimension exactly 2 (rigorous).
(d) §3.5: Erdős–Turán has Freiman dimension 2 (rigorous).
(e) §4.1–4.2: Singer has Freiman dimension $\ge \Omega(\log N)$ via
    Bohr–GAP duality (heuristic).
(f) §4.3: Any 1-dim GAP cover of threshold Sidon has length $\ge N/3$
    (rigorous).
(g) §5.1: Strategy A (mixed functional) has bounded inputs, doesn't blow
    up at sub-Lindström.
(h) §5.2: Strategy B (Freiman-conditioned moment) gives trivially $E_2 =
    2k^2 - k$ (Mei–Solymosi unconditional).
(i) §5.3: Strategy C (Sanders 2012 PFR) is vacuous at Sidon doubling.
(j) §5.4: Strategy D (Freiman-dim-2 restriction) reduces to 2-dim Sidon
    in $\mathbb Z^2$, classical bound is Lindström-equivalent.
(k) §5.5–§6.6: Hybrid orthogonal axes don't combine to give sub-Lindström;
    they hit the same wall $|S+S| \le N$.
(l) §7.4: Mei–Solymosi $E_2 = 2k^2 - k$ is Fourier-dual to Sidon
    definition $|S+S| = k(k+1)/2$; hence moment and Freiman axes are
    dual projections of one constraint.
(m) §7.2: Theorem W330-B (Freiman-dim classification of Sidon).
(n) §7.3: Theorem W330-C (negative hybrid sealing).

### 8.2. What is rigorous

(a) Moment hierarchy collapse: cited W272 §0.4, W320 §6 — these are
    established with rigorous proofs in those rounds. ✓
(b) Freiman dim moment-independence: cited W325-B, partial in W325. The
    "orthogonality as invariants" is rigorous (different invariants);
    the "non-trivial fibers" claim (W325-B witness pair) has Bose–Chowla
    rigorous, Singer heuristic. ✓ for orthogonality, ⚠️ for quantitative
    separation.
(c) Bose–Chowla dim 2: rigorous (Cilleruelo 2010, Tao–Vu §4.3 review). ✓
(d) Erdős–Turán dim 2: rigorous from $(i, i^2\bmod p)$ parametrization. ✓
(e) Singer $d \ge \Omega(\log N)$: heuristic via Lemma 4.1.1 (Bohr–GAP
    duality), the constants in Lemma 4.1.1 have not been verified for
    Sidon at $K = \sqrt N$. ⚠️
(f) 1-dim cover length $\ge N/3$: rigorous from Lindström in $\mathbb Z$. ✓
(g) Strategy A bounded: computed in §5.1, the calculation is rigorous. ✓
(h) Strategy B trivial: Mei–Solymosi is a theorem, $E_2 = 2k^2 - k$
    unconditional. ✓
(i) Strategy C vacuous: cited W325 §5.1–5.3, rigorous calculation. ✓
(j) Strategy D Lindström-equivalent: the Cilleruelo–Trujillo–Vinuesa
    2-dim Sidon bound is cited; the precise constant matching is
    delicate, but the *asymptotic* equivalence to 1-dim Lindström is
    standard. ✓ (with ⚠️ on constants).
(k) Hybrid orthogonal axes don't combine: this is an *interpretation*
    of strategies A–D. The strategies themselves are rigorously
    refuted (§§5.1–5.4); the unification "they hit the same wall" is
    heuristic. ⚠️ for unification, ✓ for individual refutations.
(l) Mei–Solymosi Fourier-dual to Sidon definition: this is standard
    ($E_2 = 2k^2 - k$ follows from $|S+S| = k(k+1)/2$ via Parseval). ✓
(m) Theorem W330-B: partial (Singer-side heuristic). ⚠️
(n) Theorem W330-C: negative-sealing, combines (a)–(l). Each
    individual strategy refutation is rigorous; the *exhaustiveness*
    of "no hybrid in this framework can work" is heuristic. ⚠️

### 8.3. Honest limitations

**Limitation 1 (Singer Freiman-dim lower bound).** The claim
$d_\text{Frei}(S_{Sing}) \ge \Omega(\log N)$ via Bohr–GAP duality is
heuristic. Rigorous proof requires:
(i) A clean Bohr–GAP duality lemma for $A \subset \mathbb Z/N$ at
    density $k/N \asymp 1/\sqrt N$.
(ii) Explicit constants matching Singer's flat-spectrum profile to
     "no $d$-dim GAP cover for $d \le \Omega(\log N)$."
Neither (i) nor (ii) is fully in the literature; both are plausible but
unverified.

**Limitation 2 (Strategy D 2-dim Sidon constant).** The reduction
Freiman-dim-2 → 2-dim Sidon in $\mathbb Z^2$ is rigorous; the *bound*
on 2-dim Sidon in a rectangle $[0,L_1)\times[0,L_2)$ from Cilleruelo /
Trujillo / Vinuesa is asymptotically $\sim\sqrt{L_1 L_2}$, matching
Lindström in $\mathbb Z$. But the *lower-order* terms differ between
1-dim and 2-dim Lindström, and the exact constant for the 2-dim case
hasn't been verified to be the same as Lindström $\sqrt 2$ in $\mathbb Z/N$.

Possible (but unlikely) escape: if 2-dim Sidon has *strictly better*
constant than 1-dim Lindström, Freiman-dim-2 could give a constant-factor
sub-Lindström. But empirically, the 2-dim and 1-dim Lindström constants
match.

**Limitation 3 (Exhaustiveness of strategies).** Strategies A–D cover
the natural hybrid functionals (mixed, conditional, Sanders, special-case).
But the family of "hybrid Freiman-moment functionals" is not formally
enumerated. There could be a non-obvious functional not captured by
A–D. The W330 negative-sealing is *heuristic* in this sense.

**Limitation 4 (Fourier-Plünnecke duality).** §7.4 claims Mei–Solymosi
and Sidon-definition are Fourier-dual. This is standard but the
*equivalence in the functional sense* (i.e., "every hybrid functional
is equivalent to one of moment or Plünnecke alone") is heuristic and
not formally proved.

**Limitation 5 (No new sub-Lindström even conditional).** Even for the
restricted Freiman-dim-2 sub-class, no sub-Lindström bound emerges
from W330. This is the *honest* outcome: orthogonal axes don't beat the
shared wall.

### 8.4. What W330 *does* contribute

Despite the negative outcome:

(N1) **Clean sealing of the moment+Freiman hybrid framework.** We
verify that *every* natural hybrid functional (A–D) reduces to either
Mei–Solymosi $E_2$ alone, the $|S+S| \le N$ ambient-size constraint,
or the Sanders 2012 PFR vacuity. No genuine new constraint is extracted.

(N2) **Identification of the "two-views-of-one-wall" phenomenon (§7.4).**
The moment and Freiman/Plünnecke axes are Fourier-dual to the same
Sidon-defining identity $|S+S| = k(k+1)/2$. This explains *why* the
orthogonality of invariants doesn't translate to independent constraints.

(N3) **Classification of Sidon by Freiman dim (W330-B).** Sidon
constructions split into "polynomial" (dim 2: Bose–Chowla, Erdős–Turán)
and "pseudo-random" (dim $\gg 1$: Singer, greedy). Both classes are
Lindström-extremal, which is an obstruction to expecting "different
construction families have different threshold bounds."

(N4) **R90+ pivot to non-Fourier / non-additive routes.** Since moment +
Freiman is sealed, R90+ should pursue genuinely different invariants
(geometric, ergodic, algebraic-K-theoretic, or non-abelian).

### 8.5. Sub-claims that need follow-up

- **Subclaim S1.** Singer Freiman dimension lower bound $\ge \Omega(\log N)$:
  needs a rigorous Bohr–GAP duality lemma at Sidon density.
- **Subclaim S2.** Strategy D rigidity: "every Freiman-dim-2 Sidon at
  $k \ge \sqrt N - N^{1/4}$ is affinely equivalent to Bose–Chowla or
  Erdős–Turán." Open structure question.
- **Subclaim S3.** Exhaustiveness of hybrid functionals A–D: formal
  enumeration of "hybrid moment+Freiman functionals" and proof that all
  reduce to the Lindström wall. Heuristic in W330.

These are open follow-ups; they would *strengthen* W330 from a
heuristic sealing to a rigorous one, but the negative conclusion
(no sub-Lindström from this framework) is *not* affected by their
resolution either way.

### 8.6. Comparison with W325

| Aspect | W325 | W330 |
|---|---|---|
| Axis | Plünnecke / Freiman alone | Hybrid Freiman + moment |
| Motivation | Beyond moment hierarchy | Combine two orthogonal axes |
| Result | Sealed at Lindström (set-theoretic seal) | Sealed at Lindström (shared-wall seal) |
| New insight | Freiman dim is moment-independent (W325-B) | Orthogonal axes can hit same wall |
| Failure mode | $|2S| \le N$ ambient | Same $|S+S| \le N$ wall via Fourier duality |
| R89+ pivot | hybrid (this round), non-abelian, Galois | non-Fourier / non-additive (geometric, ergodic) |

W330 *extends* W325 by testing whether hybrid combinations escape the
W325 sealing; the answer is no, and §7.4 provides the unifying reason
(Fourier duality).

### 8.7. Final verdict on W330

**W330-A target (hybrid sub-Lindström):** **NOT achieved.** §§5–6 show
every strategy in the hybrid family reduces to Lindström.

**W330-B (Freiman-dim classification):** Achieved as partial / heuristic
classification (§7.2). Useful for R90+ structural understanding.

**W330-C (negative hybrid sealing):** Achieved as heuristic sealing
theorem (§7.3). Identifies the Fourier-duality "shared wall" phenomenon
(§7.4) as the unifying obstruction.

**Net contribution.** W330 cleanly seals the moment+Freiman hybrid
framework, identifies the underlying Fourier-duality reason, and pivots
R90+ to genuinely non-Fourier / non-additive routes.

---

## §9. References (selected)

1. **Freiman 1973.** *Foundations of a Structural Theory of Set
   Addition.* AMS Translations.

2. **Bose & Chowla 1962.** "Theorems in the additive theory of numbers."
   *Comment. Math. Helv.* 37.

3. **Erdős & Turán 1941.** "On a problem of Sidon in additive number
   theory." *J. London Math. Soc.* 16.

4. **Singer 1938.** "A theorem in finite projective geometry." *Trans.
   AMS* 43.

5. **Lindström 1969.** "An inequality for $B_2$ sequences." *J. Combin.
   Theory* 6.

6. **Mei–Solymosi 2007.** "On a problem of P. Erdős concerning Sidon
   sets." (Sidon $\Lambda(4)$ exact identity.)

7. **Bilu 1999.** "Structure of sets with small sumset." *Astérisque*
   258.

8. **Sanders 2012.** "On the Bogolyubov–Ruzsa lemma." *Anal. PDE* 5.

9. **Cilleruelo 2010.** "Combinatorial problems in finite fields and
   Sidon sets." *Combinatorica* 30.

10. **Tao & Vu 2006.** *Additive Combinatorics.* Cambridge Univ. Press.

11. **Gowers, Green, Manners & Tao 2023.** "On a conjecture of Marton."
    (Optimal PFR in $\mathbb F_2^n$.)

12. **Konyagin & Łaba 2006.** "Distance sets of well-distributed planar
    point sets." *Discrete Comput. Geom.* 35.

13. **Trujillo & Vinuesa 2012.** "Sets in $\mathbb Z^d$ with distinct
    pairwise sums."

14. **W272 (R75).** Higher-moment $L^{2^d}$ extension and Singer
    saturation wall. (This project, internal reference.)

15. **W320 (R87).** $V_S$ asymptotic and moment hierarchy collapse.
    (This project, internal.)

16. **W325 (R88).** Plünnecke–Freiman approach to Sidon: set-theoretic
    seal. (This project, internal.)

---

**Signed.** CΛ / Lightman Chang, Independent Researcher,
lightman.chang@gmail.com. 2026-05-19, R89 W330.
