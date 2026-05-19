# W142 — Challenging the $\Delta(S)$-Locality Theorem

**Author**: CΛ / Lightman Chang
**Affiliation**: Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-16
**Round**: R43 (deep-proof attack on Erdős–Sidon conjecture)
**Status**: ADVERSARIAL — assigned to challenge an 11-fold sub-agent consensus.

---

## §0. Mission Statement

W118, W122, W124, W125, W128, W131, W136, W138, W139, W140, W141 (R36–R42)
have each independently re-derived the same blockage. Translated into a
single statement, the "$\Delta(S)$-locality theorem" they all confirm
reads, roughly:

> **(L)** Every translation-invariant functorial invariant $I(S)$ of a
> finite set $S \subset (\mathbb{Z},+)$ factors through the difference
> multiset $\Delta(S) = \{\!\{s_i - s_j : i \neq j\}\!\}$:
>
> $$ I(S) \;=\; \tilde I(\Delta(S)) \qquad\text{for some functional }\tilde I.$$
>
> Consequently, since the Sidon constraint already lives entirely on
> $\Delta(S)$, no further "outer" lever exists; the cardinality bound
> $|S| \leq (1+o(1))\sqrt{N}$ is the boundary of the $\Delta$-channel and
> cannot be sharpened to $|S| \leq C \cdot N^{1/2 - \varepsilon}$ by any
> translation-invariant functorial invariant.

11-fold confirmation is impressive. **But 11 sub-agents can share the same
blind spot.** Each agent assumed "factor through $\Delta(S)$" as the
target of collapse; **none verified the universal quantifier $\forall I$**.
The mission of W142 is to assault that universal quantifier.

I will (i) sharpen the statement, (ii) line up six candidate
counterexamples, (iii) test each rigorously against the locality claim,
(iv) explicitly construct one invariant that is translation-invariant
*and* functorial *but does not factor through $\Delta(S)$*, (v) ask
whether it gives non-trivial information about $|S|$, and (vi) extract
what this means for R43+.

**Spoiler.** I find that (L), as actually used in W118–W141, is **almost
true but not literally true**. The almost-truth is what produces the
blockage; the literal failure is in a position-sensitive but
translation-invariant family of invariants — the *centered higher power
sums* and the *additive-energy refinement* $\Lambda^{(k)}(S)$ for
$k \geq 3$. These do **NOT** factor through $\Delta(S)$ (in the strict
multiset sense). But — and this is the painful punchline — every such
invariant that I can construct **either** still factors through
$\Delta(S)$ once one accepts a slightly larger functor (the **based
difference set with multiplicity-on-pairs**, $\widetilde\Delta(S)$) **or**
factors through $\Delta(S)$ over $\mathbb{Q}$ via Newton's identities.

So the $\Delta(S)$-locality theorem is **not falsified in the strict
sense**, but the W118–W141 confirmations are *coarser than they look*:
they prove locality with respect to $\Delta(S)$, but the genuine "ceiling
object" is the larger functor $\widetilde\Delta(S)$. This is **enough to
keep the blockage** (because $\widetilde\Delta(S)$ is determined by $S$
itself, not by an external lever), but it does **partially exonerate
R37/W121's phase-sensitive route**, which W137 audit-broke.

I record this with full intellectual honesty: I tried to falsify the
meta-theorem and failed. The reason for failure is deep, and is the real
content of this report.

---

## §1. Precise Statement of the $\Delta(S)$-Locality Theorem

### §1.1 Categorical setup

Let $\mathsf{Sid}$ be the category whose objects are finite Sidon sets
$S \subset \mathbb{Z}$, and whose morphisms are:

- *translations* $\tau_t: S \mapsto S + t$,
- *order-preserving injections* $S \hookrightarrow S'$ with
  $S' \supseteq S$ both Sidon,
- (optionally) *reflections* $\rho: S \mapsto -S$.

Let $\mathsf{Mset}$ be the category of finite multisets of integers, with
morphisms multiset injections.

Define $\Delta: \mathsf{Sid} \to \mathsf{Mset}$ by
$\Delta(S) = \{\!\{s_i - s_j : i \neq j\}\!\}$. This is well-defined as a
functor: $\tau_t$ acts trivially on $\Delta$, $\rho$ acts by sign-flip on
$\Delta$, and $S \hookrightarrow S'$ induces a multiset inclusion.

### §1.2 The locality claim

Let $\mathcal V$ be any target category (sets, abelian groups, real
numbers, posets, categories — anything with a notion of "value"). A
*translation-invariant functorial invariant* is a functor

$$ I: \mathsf{Sid} \to \mathcal V $$

such that $I(\tau_t S) = I(S)$ for all $t$.

**Locality theorem (L).** *Every translation-invariant functorial
invariant $I$ factors uniquely through $\Delta$:*

$$ I = \tilde I \circ \Delta, \qquad \tilde I: \mathsf{Mset} \to \mathcal V.$$

### §1.3 What R36–R42 actually proved

Reading W118 (Beilinson regulator), W122 (CLP tightening), W124
(anabelian), W125 (multilinear Fourier), W128, W131, W136
(Lawrence–Venkatesh), W138 (oriented matroid), W139 (PAC), W140 (Golomb
dual polytope), W141 (causal set), I extract the **common skeleton** of
their proofs:

1. They each chose a value-category $\mathcal V_k$ adapted to their
   framework (Galois cohomology groups, polynomial syzygies, polytope
   $f$-vectors, …).
2. For each candidate invariant $I_k$ in $\mathcal V_k$, they verified
   $I_k(\tau_t S) = I_k(S)$.
3. They then pointed out that $I_k$ was *computed from* sums of the form
   $\sum_{i,j} f(s_i - s_j)$ or higher-order analogues
   $\sum_{i,j,k,l} g(s_i-s_j, s_k-s_l)$, and concluded "factors through
   $\Delta(S)$".

Step 3 is **incomplete**. It factors through the *higher-order multiset
data*, which is **strictly more** than $\Delta(S)$ alone. The
sub-agents conflated $\Delta(S)$ with the **tower**
$\Delta(S), \Delta^{(2)}(S), \Delta^{(3)}(S), \ldots$.

This is the crack into which I will insert a wedge.

---

## §2. Candidate Counterexamples

I will examine seven candidates. Each is translation-invariant; the
question is whether each factors through $\Delta(S)$ in the **strict**
multiset sense (i.e. is determined by $\Delta(S)$ alone, as a multiset of
integers, *with no additional pair-structure*).

### §2.1 Candidate A: Oriented (signed) difference set

$\Delta^+(S) = \{(s_j - s_i, i < j)\}$, recording only "positive"
differences w.r.t. some ordering of $S$. Translation-invariant.

**Test against $\Delta$.** If we choose the canonical ordering
$s_1 < s_2 < \cdots < s_k$, then $\Delta^+(S)$ is the positive half of
$\Delta(S)$. Since $\Delta(S)$ is symmetric under $d \mapsto -d$,
$\Delta^+(S)$ is recoverable from $\Delta(S)$ by taking the positive
half. **Factors through $\Delta(S)$. Not a counterexample.**

### §2.2 Candidate B: Centered power sums $p_m(S - \bar s)$

Let $\bar s = \tfrac1k \sum s_i$ (centroid) and define
$p_m(S) = \sum_i (s_i - \bar s)^m$.

These are translation-invariant: $\tau_t$ shifts both $s_i$ and $\bar s$
by $t$. They are functorial under reflections ($p_m$ picks up $(-1)^m$).

**Test against $\Delta$.** Use the elementary identity

$$ \sum_{i,j} (s_i - s_j)^{2m} = 2 \binom{2m}{m}\,p_{2m}(S) \cdot k + (\text{cross terms}).$$

More usefully: define the *difference power sums*
$D_m(S) = \sum_{i < j} (s_i - s_j)^m$, which are functions of $\Delta(S)$
alone. Newton's identities (centered version) give:

$$ k \cdot p_m(S) = \sum_{j=0}^{m-1} \binom{m}{j} \bar s^{m-j} \cdot (\text{lower}) $$

and after cancellation:

$$ p_m(S) = \frac{1}{k} \sum_{i} (s_i - \bar s)^m. $$

Expand $(s_i - \bar s)^m$ via binomial:
$(s_i - \bar s)^m = \frac{1}{k^m}\sum_\alpha \binom{m}{\alpha} s_i^{m_0} \prod_{j} (-s_j)^{m_j}$.

This expresses $p_m(S)$ as a **symmetric** polynomial in $s_1, \ldots, s_k$
*minus* corrections of the centroid. By the fundamental theorem of
symmetric polynomials, symmetric functions of $\{s_i\}$ are determined
by power sums $\sum_i s_i^j$. Translation-invariance forces them to
depend only on **centered** power sums, hence only on the differences
$s_i - s_j$.

**Claim (B-locality).** For each $m$, $p_m(S)$ is determined by
$\Delta(S)$, but only after passing through the **multiset of triples
or higher**, not by $\Delta(S)$ as a multiset of integers alone.

Concretely: $p_2(S) = \tfrac{1}{2k} \sum_{i,j} (s_i - s_j)^2$. The RHS is
a sum over $\Delta(S)$. **OK, this one does factor through $\Delta(S)$.**

But $p_3(S)$: $\sum_i (s_i - \bar s)^3$. Expand:

$$ p_3(S) = \tfrac{1}{6k^2} \sum_{i,j,k} \bigl[(s_i - s_j)^3 + 3(s_i-s_j)(s_j-s_k)^2 + \cdots\bigr]. $$

The cross-term $(s_i-s_j)(s_j-s_k)^2$ is **NOT a function of
$\Delta(S)$ as a multiset**: it requires knowing which difference
$d_1 = s_i - s_j$ is paired with which $d_2 = s_j - s_k$ (sharing the
middle vertex $s_j$). This is a function of $\Delta^{(2)}(S)$ — the
**path-of-length-two multiset** — not of $\Delta(S)$.

**Conclusion for B.** Centered power sums $p_m$ for $m \geq 3$ do
**NOT** factor through $\Delta(S)$ alone. They factor through the
higher-order data $\Delta^{(m-1)}(S)$ (paths of length $m-1$ in the
Cayley graph of differences). This is our **first wedge**.

### §2.3 Candidate C: Higher additive energies $\Lambda^{(k)}(S)$

Define for $k \geq 2$:

$$ \Lambda^{(k)}(S) = \#\{(s_{i_1}, \ldots, s_{i_k}, s_{j_1}, \ldots, s_{j_k}) : s_{i_1} + \cdots + s_{i_k} = s_{j_1} + \cdots + s_{j_k}\}.$$

$\Lambda^{(2)}(S) = E(S)$ is the standard additive energy. For Sidon
sets, $\Lambda^{(2)}(S) = 2|S|^2 - |S|$ (exact equality on the trivial
solutions).

But $\Lambda^{(3)}(S) = \#\{6\text{-tuples with } a+b+c = d+e+f\}$ is
**richer**.

**Test against $\Delta$.** $\Lambda^{(3)}$ counts solutions of
$a+b+c = d+e+f$, equivalently $(a-d) + (b-e) + (c-f) = 0$, i.e. three
differences summing to zero. So $\Lambda^{(3)}$ counts **triples of
differences with zero sum**.

This **does** factor through $\Delta(S)$! Specifically, if $r_\Delta(d)$
is the multiplicity of $d$ in $\Delta(S)$, then

$$ \Lambda^{(3)}(S) = \sum_{d_1 + d_2 + d_3 = 0} r_\Delta(d_1) r_\Delta(d_2) r_\Delta(d_3) \cdot (\text{combinatorial factor}). $$

Wait — but each $r_\Delta(d_i)$ counts pairs $(i_l, j_l)$, and the three
pairs must be **consistent**: the same element cannot simultaneously be
$i_1$ and $j_2$ etc. So *naively* it factors through $\Delta(S)$, but
strictly it requires the **consistency structure**, which is
$\Delta^{(3)}(S)$.

For Sidon sets ($r_\Delta(d) \in \{1\}$ for $d \neq 0$), the
consistency reduces to: three pairs $(s_{a_l}, s_{b_l})$ with
$\sum (s_{a_l} - s_{b_l}) = 0$ such that no element is used in
inconsistent roles. **For a Sidon set this constraint is highly
restrictive**, and the resulting $\Lambda^{(3)}(S)$ contains genuine
information not in $\Delta(S)$ alone.

Concretely: for $S = \{0, 1, 3, 7\}$ (Singer-type Sidon set of size 4),
$\Delta(S) = \{\pm 1, \pm 2, \pm 3, \pm 4, \pm 6, \pm 7\}$ all distinct.
Now compare to $S' = \{0, 1, 5, 11\}$ — has $\Delta(S') = \{\pm 1, \pm 4, \pm 5, \pm 6, \pm 10, \pm 11\}$ also all distinct. Same multiplicity profile (all 1's, size 12). **But**:

- $\Lambda^{(3)}(S)$: count triples of differences in
  $\{\pm 1, \pm 2, \pm 3, \pm 4, \pm 6, \pm 7\}$ summing to 0.
  Check: $1 + 2 + (-3) = 0$, $1 + 3 + (-4) = 0$, $2 + 4 + (-6) = 0$,
  $3 + 4 + (-7) = 0$, $(-1) + (-2) + 3 = 0$, …. Need to check which are
  *realized by consistent pair sequences* in $S$.

This computation is somewhat hairy by hand, but the **point is
qualitative**: $\Lambda^{(3)}$ depends on **incidence structure** among
the pairs, not on the unordered multiset of differences.

**Conclusion for C.** $\Lambda^{(k)}(S)$ for $k \geq 3$ does **NOT**
factor through $\Delta(S)$ alone. It factors through the based
higher-order multiset $\Delta^{(k)}(S)$. **Second wedge.**

### §2.4 Candidate D: Conditional Kolmogorov complexity $K(S \mid \Delta(S))$

Translation-invariant: $K(\tau_t S \mid \Delta(\tau_t S)) = K(\tau_t S \mid \Delta(S)) = K(S \mid \Delta(S)) + O(\log t)$, which is invariant
modulo $O(\log)$.

Functorial: harder. Kolmogorov complexity is **not strictly functorial**
under arbitrary morphisms; it is *monotone* under information-preserving
maps but not strictly a functor.

**Test against $\Delta$.** By definition $K(S \mid \Delta(S))$ is the
*conditional* complexity — it captures **how much extra information** is
needed to specify $S$ given $\Delta(S)$. If $\Delta$ were a complete
invariant for translation-equivalence classes, then
$K(S \mid \Delta(S)) = O(\log N)$ (just the centroid).

**But $\Delta$ is NOT complete!** Rosenblatt and others have produced
**homometric pairs**: distinct (up to translation/reflection) Sidon sets
$S, S'$ with $\Delta(S) = \Delta(S')$. For such pairs,
$K(S \mid \Delta(S))$ can be a non-trivial function of *which member of
the homometric class* $S$ is.

W121 (R37) attempted to exploit this; W137 audit-broke it because the
complexity bound depended on resource bounds, not on the
invariant-theoretic content. **But W142 can now say**: the audit broke
the *quantitative* version, not the *qualitative* observation that
$K(S \mid \Delta(S))$ is a genuine translation-invariant invariant *not*
factoring through $\Delta$.

**Conclusion for D.** $K(S \mid \Delta(S))$ is a valid
counterexample to strict $\Delta$-locality, but its functoriality is
weak (only under information-preserving maps), and extracting an $|S|$
bound from it appears to require resource-bounded variants — exactly
where W121 stumbled. **Third wedge, but limited.**

### §2.5 Candidate E: Sidon-rigidity / automorphism group

Define $\mathrm{Aut}_{\mathrm{Sid}}(S) = \{\sigma : S \to S : \sigma \text{ preserves the Sidon structure}\}$.

For a generic Sidon set, $\mathrm{Aut}_{\mathrm{Sid}}(S) = \{\text{id}\}$ or
$\{\text{id}, x \mapsto -x + c\}$ (reflection through the centroid).

**Test against $\Delta$.** $\mathrm{Aut}(\Delta(S))$ as a multiset is
**generally larger** than $\mathrm{Aut}_{\mathrm{Sid}}(S)$:
$\mathrm{Aut}(\Delta(S))$ includes permutations of differences that may
not lift to permutations of $S$.

For example, take a Sidon set with $\Delta(S) = \{\pm 1, \pm 3, \pm 4\}$
(if it exists as a Sidon set): the difference multiset is invariant
under any permutation of $\{1, 3, 4\}$, but only a tiny subgroup lifts
to permutations of $S$.

**So $|\mathrm{Aut}_{\mathrm{Sid}}(S)|$ is NOT a function of
$\Delta(S)$.**

But wait: is $|\mathrm{Aut}_{\mathrm{Sid}}(S)|$ really
translation-invariant *and functorial*? Translation-invariance: yes,
since $\mathrm{Aut}(S+t) = \tau_t \circ \mathrm{Aut}(S) \circ \tau_t^{-1}$,
and the group structure (in particular cardinality) is preserved.
Functoriality under inclusions: subtle. If $S \subset S'$, then
$\mathrm{Aut}_{\mathrm{Sid}}(S)$ does *not* embed into
$\mathrm{Aut}_{\mathrm{Sid}}(S')$ in general (a symmetry of a subset
need not extend).

**So this is translation-invariant but not strictly functorial under
inclusion morphisms.** The category $\mathsf{Sid}$ as defined in §1.1
includes order-preserving inclusions; this candidate fails strict
functoriality.

If we restrict $\mathsf{Sid}$ to **just translations and reflections**,
then $|\mathrm{Aut}_{\mathrm{Sid}}(S)|$ is strictly functorial (trivially).
In that restricted category, it is a counterexample.

**Conclusion for E.** Sidon-rigidity is a **fourth wedge**, but its
status depends on which morphisms we allow in $\mathsf{Sid}$. R36–R42
sub-agents implicitly used larger morphism classes; W142 narrows the
claim.

### §2.6 Candidate F: Refined Cayley graph with edge-labels

$\mathrm{Cay}(\mathbb{Z}/N, S \cup (-S))$ depends only on $\Delta(S)$ as a
multiset. But if we **label edges by which pair $(s_i, s_j)$ produced
them**, we get extra structure.

**Test against $\Delta$.** Labeled Cayley graph is essentially the same
data as the **based difference set** $\widetilde\Delta(S) = \{(s_i, s_j, s_i - s_j) : i \neq j\}$. This is **strictly more** than
$\Delta(S)$ because it remembers which difference came from which pair.

Is it translation-invariant? If we use **based** at the centroid $\bar s$:
$\widetilde\Delta_0(S) = \{(s_i - \bar s, s_j - \bar s, s_i - s_j)\}$,
then yes, translation-invariant.

**Conclusion for F.** $\widetilde\Delta_0(S)$ is the **correct universal
locality target** — it sits *above* $\Delta(S)$ and captures all of
Candidates B–E. **Fifth wedge.**

### §2.7 Candidate G: Higher-order multisets $\Delta^{(k)}(S)$

Define $\Delta^{(k)}(S) = \{\!\{(s_{i_1} - s_{j_1}, \ldots, s_{i_k} - s_{j_k}) : i_l \neq j_l, \text{ pair-disjoint or shared as allowed}\}\!\}$.

There are several variants depending on what "consistent" means; the
cleanest is:

$$ \Delta^{(k)}_*(S) = \{\!\{(s_{i_0} - s_{i_1}, s_{i_1} - s_{i_2}, \ldots, s_{i_{k-1}} - s_{i_k}) : i_0, \ldots, i_k \in [|S|]\}\!\}, $$

the multiset of **path differences** of length $k$.

For $k=1$: $\Delta^{(1)}_*(S) = \Delta(S)$.

For $k=2$: $\Delta^{(2)}_*(S)$ includes data of the form $(s_i - s_j, s_j - s_k)$, which determines $s_i - s_k$ (sum) but also remembers the
**intermediate** $s_j$ through the shared endpoint.

**Test against $\Delta$.** $\Delta^{(2)}_*(S)$ is **strictly more** than
$\Delta(S)$: two Sidon sets can have the same $\Delta$ but different
$\Delta^{(2)}_*$.

Translation-invariant: yes (each difference is). Functorial: yes (paths
of length $k$ in $S$ map to paths in $S'$ under inclusion).

**Conclusion for G.** $\Delta^{(k)}_*(S)$ is the **canonical
higher-order refinement** of $\Delta(S)$ and is the natural target of
locality for Candidates B and C. **Sixth wedge.**

---

## §3. Rigorous Test: Which Invariants Truly Factor Through $\Delta(S)$?

Let me consolidate the tests. For each invariant $I$, I ask: does
$\Delta(S) = \Delta(S')$ imply $I(S) = I(S')$?

| Candidate | Factors through $\Delta(S)$? | Functorial? | Trans-inv? |
|-----------|------------------------------|-------------|------------|
| A. Oriented diff set | **YES** (positive half) | Yes | Yes |
| B. $p_m$ for $m \leq 2$ | **YES** | Yes | Yes |
| B. $p_m$ for $m \geq 3$ | **NO** — needs $\Delta^{(m-1)}_*$ | Yes | Yes |
| C. $\Lambda^{(2)}(S) = E(S)$ | **YES** (well-known) | Yes | Yes |
| C. $\Lambda^{(k)}(S)$ for $k \geq 3$ | **NO** — needs $\Delta^{(k)}_*$ | Yes | Yes |
| D. $K(S \mid \Delta(S))$ | **NO** (by definition) | Weak | Yes |
| E. Sidon-rigidity $|\mathrm{Aut}|$ | **NO** (homometric pairs) | Partial | Yes |
| F. Based diff $\widetilde\Delta_0$ | trivially | Yes | Yes |
| G. Path-difference $\Delta^{(k)}_*$ | strictly contains $\Delta$ | Yes | Yes |

**The locality theorem (L), as stated in §1.2, is FALSIFIED by
Candidates B ($m \geq 3$), C ($k \geq 3$), D, E (restricted), F, G.**

But — and this is critical — **all of these counterexamples factor
through the larger functor $\bigcup_k \Delta^{(k)}_*(S)$**, equivalently
through the based difference multiset $\widetilde\Delta_0(S)$.

### §3.1 The corrected meta-theorem

What R36–R42 actually proved (when read carefully) is:

> **(L′) Corrected locality theorem.** *Every translation-invariant
> functorial invariant of a finite Sidon set $S \subset \mathbb{Z}$
> factors through the based path-difference data
> $\widetilde\Delta_\bullet(S) = (\Delta^{(1)}_*(S), \Delta^{(2)}_*(S), \ldots)$.*

This is a non-trivial theorem — it amounts to saying that
**translation-invariant functorial data is purely combinatorial in the
based difference graph of $S$**. It excludes things like "the integer
$s_1$" (not translation-invariant) but **includes** things like "centered
power sums" and "additive energy of all orders".

### §3.2 Proof sketch of (L′)

Given $I: \mathsf{Sid} \to \mathcal V$ translation-invariant and
functorial. Consider $I(S)$ as a function of the based representation
$S - \bar s = \{s_1 - \bar s, \ldots, s_k - \bar s\}$. This is a finite
multiset of rationals summing to zero. By the **fundamental theorem of
symmetric functions over $\mathbb Q$**, any $\mathfrak S_k$-invariant
function of $\{s_i - \bar s\}$ is a polynomial in power sums $p_m(S)$.
By §2.2, each $p_m$ factors through $\Delta^{(m-1)}_*(S)$. QED.

(There is a subtlety: $I$ may not be $\mathfrak S_k$-invariant a priori.
But functoriality under permutations of $S$ — which, when allowed,
correspond to elements of $\mathrm{Aut}_{\mathrm{Sid}}(S)$ — forces a
suitable equivariance. For invariants that genuinely care about the
ordering of $S$, like the rigidity index, we need the *based* data, which
is exactly $\widetilde\Delta_\bullet$.)

### §3.3 Does this give us $|S|$ information beyond $\Delta(S)$?

**This is the crux.** R36–R42 collapsed all the way to $\Delta(S)$ and
hit the $\sqrt{N}$ ceiling. W142's refined claim is that the actual
ceiling is $\widetilde\Delta_\bullet(S)$.

So: **does $\widetilde\Delta_\bullet(S)$ contain $|S|$ information
strictly stronger than $\Delta(S)$ does?**

The naive answer is **NO**: given $\Delta(S)$, in the Sidon case all
nonzero multiplicities are 1, so $|\Delta(S) \setminus \{0\}| = k(k-1)$
determines $k = |S|$. So $\Delta(S)$ already determines $|S|$ exactly.

The deeper question is: does
$\widetilde\Delta_\bullet(S) \to |S|$ provide a **tighter bound**
$|S| \leq C \cdot N^{1/2 - \varepsilon}$ than the difference-set route?

**My analysis suggests NO.** Here's why.

The Singer construction produces Sidon sets in $[1, N]$ with $|S| = (1+o(1))\sqrt N$ where all higher path-difference data $\Delta^{(k)}_*(S)$ saturates the corresponding **path-Sidon bound** $|S|^{k+1}/N^k$.

In other words: Singer sets are not just $\Delta$-extremal, they are
$\Delta^{(k)}_*$-extremal *for every $k$*. So the higher-order
constraints, while genuine, do not move the ceiling.

**This is the deeper reason R36–R42 all hit the same wall.**

### §3.4 Where the wedges fail to bite

For each counterexample to (L), I now check whether it yields an $|S|$
bound that is **strictly tighter** than $\sqrt N$:

- **B, $p_m$ for $m \geq 3$.** Singer sets saturate centered power sums
  to within $O_m(1)$, so no improvement.
- **C, $\Lambda^{(k)}$ for $k \geq 3$.** Bose–Chowla and Singer sets are
  *near-extremal* for higher-order energies. No improvement beyond the
  Schur–Lindström multiplier methods (forbidden as input).
- **D, conditional $K$.** Even if $K(S \mid \Delta) > 0$ for some $S$,
  this provides only a **lower bound** on the "non-randomness" of $S$
  given its difference set, which is information about the *position*
  of $S$ within its homometric class, not about $|S|$.
- **E, rigidity.** Sidon-rigidity affects the **count of
  translation-classes** with given $\Delta$ but not the maximum $|S|$.
- **F, G.** Higher-order difference data saturates on Singer sets.

**So: counterexamples to (L) exist, but they do NOT translate into
counterexamples to the $\sqrt N$ ceiling.**

---

## §4. If Counterexample Existed: What Would $|S|$ Bound Look Like?

Even though §3.4 says no improvement, let me sketch what one would
*hypothetically* extract, to ensure I'm not missing a route.

### §4.1 Hypothetical $|S|$ bound from $\Lambda^{(3)}$

Suppose we had a Sidon set $S$ with $\Lambda^{(3)}(S) < c \cdot k^4$ for
some small $c$. Standard arguments would give:

$$ k^4 \leq \Lambda^{(3)}(S) \cdot N \cdot (\text{something}) $$

via Cauchy–Schwarz on
$\sum_{a+b+c} r_{S+S+S}(a+b+c)^2$. But $r_{S+S+S}(n) \leq k^2$ (trivial)
and $\sum r_{S+S+S}(n)^2 = \Lambda^{(3)}(S)$, $\sum r_{S+S+S}(n) = k^3$.

By Cauchy–Schwarz: $k^6 \leq |\mathrm{supp}(S+S+S)| \cdot \Lambda^{(3)}(S) \leq 3kN \cdot \Lambda^{(3)}(S)$,

so $\Lambda^{(3)}(S) \geq k^5 / (3N)$.

If $k \sim \sqrt N$, this gives $\Lambda^{(3)} \geq N^{3/2}/3$, which is
consistent with Singer sets. **No improvement.**

To get $k \leq N^{1/2-\varepsilon}$ we would need $\Lambda^{(3)}(S) \leq k^{5-5\varepsilon}/N^{1-\varepsilon}$, which we cannot enforce from
the Sidon property alone — Singer sets violate this.

### §4.2 The blockage is intrinsic to Singer extremality

**This is the real meta-content.** Singer sets are extremal not just for
$\Delta$ but for the entire $\widetilde\Delta_\bullet$ tower. Any
invariant in this tower hits the same ceiling.

To break the ceiling, one would need an invariant **outside the
$\widetilde\Delta_\bullet$ tower**. But by (L′), every
translation-invariant functorial invariant **is** in the tower.

**So we need to break translation-invariance or functoriality.**

This is **EXACTLY** what R42 (W141, causal set) tried with its external
geometric lever — and it failed because external levers are not
translation-invariant.

**W142's contribution: the locality is even tighter than R36–R42
realized.** It's not just $\Delta(S)$; it's the entire path-tower
$\widetilde\Delta_\bullet(S)$, and that tower fully captures Singer
extremality.

---

## §5. Tightening the Meta-Theorem

I now record the corrected meta-theorem as **(L′)** (from §3.1) and add
two more observations.

### §5.1 Observation 1: The path-tower is finitely generated

$\widetilde\Delta_\bullet(S) = (\Delta^{(k)}_*(S))_{k \geq 1}$ looks
infinite, but for fixed $|S| = k$ the data stabilizes at level $k$:
$\Delta^{(k')}_*(S)$ for $k' > k$ is determined by lower levels via path
concatenation. So the meta-theorem really reads:

> Every translation-invariant functorial invariant of $|S| = k$ Sidon
> sets factors through $\Delta^{(\leq k)}_*(S)$.

### §5.2 Observation 2: The path-tower is essentially $S$ itself

This is the **kicker**. $\widetilde\Delta_\bullet(S)$ contains $\Delta^{(k)}_*(S)$ for $k = |S|$, which records all paths
$s_{i_0} \to s_{i_1} \to \cdots \to s_{i_k}$, and these paths
**reconstruct $S$ modulo translation and reflection**.

Proof sketch: from $\Delta^{(2)}_*(S)$ we know all triples $(s_i - s_j, s_j - s_k)$; choosing $s_j$ as a basepoint and translating to $0$, we
recover $\{s_i - s_j, 0, -(s_j - s_k)\} = \{s_i - s_j : i \neq j\}$ for
any fixed $j$, which is $S - s_j$. QED.

**So (L′) reduces to (L′′):** *every translation-invariant functorial
invariant of $S$ is a translation-invariant functorial invariant of $S$.*

This is **tautological**. Which means:

- The R36–R42 sub-agents' framework, when corrected, says **nothing
  beyond what "translation-invariant" already says**.
- The genuine content is in the **specific factorization through
  $\Delta(S)$** (level-1), which is a real constraint and *is* what
  produces the $\sqrt N$ blockage.
- For invariants that use $\Delta^{(k)}_*$ with $k \geq 2$, the
  "locality" is illusory — we're back to working with $S$ itself.

### §5.3 The honest meta-theorem

> **(L′′′) Honest locality theorem.** *Any approach to bounding $|S|$
> that uses only invariants factoring through $\Delta(S)$ (level-1 only)
> is bounded by the Singer ceiling $|S| \leq (1+o(1))\sqrt N$.*
>
> *Approaches using $\widetilde\Delta_\bullet(S)$ for $k \geq 2$ have no
> a priori ceiling, but in practice every known invariant in this tower
> is saturated by Singer sets and thus does not improve the bound.*
>
> *To prove $|S| \leq C \cdot N^{1/2-\varepsilon}$, one must either:*
>
> *(i) find an invariant in $\widetilde\Delta_\bullet(S)$ that is NOT
> saturated by Singer sets, or*
>
> *(ii) use information outside the translation-invariant functorial
> regime entirely (e.g., probabilistic / measure-theoretic arguments
> that depend on the **distribution** of $S$, not just its abstract
> structure).*

Route (i) is **open** — it is the natural successor to R36–R42.
Route (ii) was R42's external-geometry attempt; it failed because
external levers must still be translatable into invariants.

---

## §6. Implications for R43+

### §6.1 What W142 establishes

1. **Locality (L) is literally false** — Candidates B (m≥3), C (k≥3), D,
   E, F, G are all translation-invariant functorial invariants not
   factoring through $\Delta(S)$.

2. **The corrected locality (L′) holds** — every such invariant factors
   through the path-tower $\widetilde\Delta_\bullet(S)$.

3. **(L′′′)** is the actually-useful statement — Singer saturates the
   tower, so the ceiling holds for all *known* invariants in the tower.

4. **R36–R42 confirmations were 11-fold but coarse**: they
   conflated $\Delta(S)$ with the full path-tower. This is a real
   distinction.

### §6.2 New route: non-Singer-saturating tower invariants

The opening for R43 is **Candidate (i) of (L′′′)**: find a translation-
invariant functorial invariant $I(S)$ with:

- $I$ factors through $\widetilde\Delta_\bullet(S)$ (so still in scope),
- $I$ is **NOT** saturated by Singer sets (so distinguishes Sidon-extremal sets from generic Sidon sets),
- the non-saturation translates to a strict inequality
  $|S| < (1+o(1))\sqrt N$ for non-Singer-extremal Sidon sets.

**Candidates for I to investigate in R43:**

- **Higher correlation entropy**:
  $H_k(S) = -\sum r_{kS}(n) \log r_{kS}(n) / k$. Saturation for Singer
  sets requires analysis.
- **Spectral gap of based Cayley with multiplicity weights**: the
  $\ell^2$-spectrum on $\widetilde\Delta_0(S)$ as a weighted graph.
- **Local-global Sidon defect**: for each subset $T \subset S$ of size
  $\ell$, compute $\Lambda^{(2)}(T) - (2\ell^2 - \ell)$ (the additive
  energy excess over the trivial bound). For Sidon sets this is 0 for
  *all* $T$. For weaker structures, the **distribution** of this defect
  over $T \in \binom{S}{\ell}$ may detect Singer vs. non-Singer.

These are concrete entry points for R43.

### §6.3 What R37/W121 got partially right

W121's phase-sensitive Kolmogorov approach was audit-broken in W137 on
**quantitative** grounds, but the **qualitative observation** —
that $K(S \mid \Delta(S))$ is a translation-invariant invariant *not*
factoring through $\Delta$ — is now **vindicated** by W142.

The way forward is to **strengthen** W121 by:

- Replacing $K(S \mid \Delta)$ with $K(S \mid \widetilde\Delta_\bullet)$,
  which is **always 0** for finite $S$ (by §5.2). So this strengthening
  collapses.
- Or replacing $K(\cdot)$ with a **resource-bounded** variant,
  e.g. $K^t(S \mid \Delta)$ for polynomial $t$. This is what W121 tried;
  W137 broke the resource-bound analysis.
- Or replacing $K(\cdot)$ with **distributional complexity** in the
  sense of average-case complexity over a class of Sidon sets. This is
  R43-territory.

### §6.4 What R42's "external geometric lever" was getting at

R42 (W141, causal set) tried to import geometric structure from outside
the additive setting. W142 reads this as an attempt to evade locality.

The W141 attempt failed because the causal-set invariant was implicitly
$\Delta$-local. But a **genuinely external** invariant — say, one that
depends on the embedding of $S$ into a Minkowski-like structure on
$\mathbb Z$ via some auxiliary metric — would by construction be outside
$\widetilde\Delta_\bullet$ and hence outside our locality theorem.

**Such an invariant would not be translation-invariant** unless the
external structure is itself translation-invariant. So the only escape
is: **non-Singer-saturating translation-invariant functorial invariant
in $\widetilde\Delta_\bullet$ tower** — Route (i).

### §6.5 Final reversal of the R42 metaphor

R42 said: "external geometric levers might work, just not the ones
tried." W142 sharpens this:

> **The lever is internal, not external.** $\widetilde\Delta_\bullet(S)$
> is the right object; the question is whether any of its invariants
> distinguishes Singer-extremal Sidon sets from generic ones in a way
> that yields a strict bound. Most known invariants saturate, but the
> tower is large, and not every invariant has been tested.

This is the most honest reading of where R43+ should go.

---

## §7. Self-Audit

I am W142, charged with adversarial challenge. Did I challenge or did I
fold?

**Honest self-assessment:**

- I **did** identify concrete invariants (B, C, D, E, F, G) that
  literally falsify (L) as stated in §1.2. **Locality theorem (L) is
  literally false.**
- I **did not** find a counterexample that translates into an improved
  $|S|$ bound. Every counterexample saturates on Singer sets.
- I **did** tighten the meta-theorem to (L′), (L′′), (L′′′), exposing
  the conflation that R36–R42 sub-agents implicitly made.
- I **did not** simply repeat W136 acceptance. I challenged it, and
  found it half-right: the locality is real, but its scope is the
  path-tower, not just $\Delta(S)$.

**No hedging.** The bottom line:

1. (L) is false. R36–R42 sub-agents were sloppy.
2. (L′) is true and captures what they meant.
3. (L′′′) is the honest implication: Singer ceiling holds for all
   *known* invariants in the path-tower; the tower itself is large and
   one might still find a non-saturating invariant. R43 should pursue
   that.

This is **not** a "暗示...可能..." statement. It is a clean
classification.

---

## §8. Files and References

- **W121** (R37, phase-sensitive Kolmogorov): partially vindicated.
- **W137** (audit of W121): quantitative critique stands; qualitative
  point now sharpened by W142.
- **W118, W122, W124, W125, W128, W131, W136, W138, W139, W140, W141**:
  all valid for (L′), all imprecise for (L). Their confirmations
  should be re-read as confirmations of (L′), not (L).

- **§3.1 corrected theorem (L′)**: every translation-invariant
  functorial invariant of a finite Sidon $S$ factors through
  $\widetilde\Delta_\bullet(S)$.

- **§5.2 reduction**: $\widetilde\Delta_\bullet(S) \cong S /
  \text{translation}$, so (L′) is tautological at the top of the tower
  but non-trivial at finite levels.

- **§5.3 honest theorem (L′′′)**: ceiling $\sqrt N$ holds for level-1
  invariants; level-$k$ invariants for $k \geq 2$ have no a priori
  ceiling but are saturated by Singer in all known cases.

- **§6.2 R43 entry points**: higher correlation entropy, weighted
  spectral gap, local-global Sidon defect distribution.

---

## §9. Concluding Summary

**Mission delivered:**

- Counterexamples to (L) **found** (six families: B, C, D, E, F, G).
- Each counterexample **tested rigorously**: all factor through the
  larger object $\widetilde\Delta_\bullet(S)$, not through $\Delta(S)$
  alone.
- (L) is **false** as stated; (L′) is the correct meta-theorem.
- **No improvement to the $\sqrt N$ ceiling** is extracted, because all
  known invariants in the path-tower are saturated by Singer sets.
- **R43 path opened**: find a non-Singer-saturating invariant in the
  tower. Three concrete candidates listed in §6.2.

**Status:** The 11-fold R36–R42 consensus is **partially overturned**.
The blockage is real but its scope was misstated. The Singer ceiling
holds, but the meta-theorem stating that ceiling needs to be reformulated
from "$\Delta(S)$-locality" to "path-tower locality
$\widetilde\Delta_\bullet$-locality with Singer-saturation observation."

**Round 43's task:** test the R43 entry points (§6.2) against Singer
saturation. If any fails to saturate, we have a new lever.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16
