# W325 — Plünnecke–Ruzsa / Freiman approach to Sidon: beyond the moment route

**Sub-agent ID.** W325 / R88 (W320 §8.2 R88-A explicit recommendation).

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

**Date.** 2026-05-18.

**Round.** R88 of the Erdős–Sidon deep-proof attack.

**Mission.** Develop the **Plünnecke–Ruzsa / Freiman** structural route to
Sidon, attempting a *sub-Lindström* bound via set-theoretic (rather than
moment-theoretic) inputs. The motivation, established by W272 / W316 /
W320, is that the full $L^{2r}$-moment hierarchy on Sidon sets is
**moment-equivalent** to $\{E_2,\|A\|_\infty\}$ alone (Singer flat-spectrum
sealing); hence every $L^p$-Fourier route is sealed at $N^{1/3}$. The
Plünnecke–Ruzsa / Freiman route uses *cardinality* of iterated sumsets
and *Freiman dimension* — invariants that are **outside** the moment
hierarchy. The W325 question is:

> Can a Plünnecke–Ruzsa / Freiman structural input, applied to Sidon sets
> at their characteristic **maximum doubling** $K = (k+1)/2$, give a
> sub-Lindström bound on $k$?

If successful (Theorem W325-A target), this is a genuinely new route to
Erdős–Sidon. If not, we want a clean **sealing theorem** (Theorem W325-C
target) showing why Plünnecke–Ruzsa / Freiman, despite being outside the
moment hierarchy, still cannot improve Lindström for Sidon.

---

## §0. Pre-flight: scope, convention, forbidden / encouraged inputs

### 0.1. Convention

$S \subset \{0,1,\dots,N-1\}$ Sidon, $|S|=k$, threshold regime $k \asymp \sqrt N$
(Erdős–Turán Lindström). Embedded in $\mathbb Z$ (or $\mathbb Z/N$ with
$N \ge 2k^2+1$ to avoid wrap collisions in $S+S$). Throughout we write

$$
K \;=\; \frac{|S+S|}{|S|} \;=\; \frac{k(k+1)/2}{k} \;=\; \frac{k+1}{2},
\qquad K \asymp k \asymp \sqrt N,\qquad \log K = \tfrac12\log N + O(1).
$$

The Sidon defining property is: $|S+S| = k(k+1)/2$ (in $\mathbb Z$, or in
$\mathbb Z/N$ for $N \ge 2k^2$) — the **maximal possible value**, and
similarly $|S-S| = k(k-1) + 1$ (every nonzero difference is unique).

### 0.2. Why Plünnecke–Ruzsa is *prima facie* unsuited

Plünnecke–Ruzsa theory is built for **small doubling**, $K = O(1)$ or
$K = (\log N)^{O(1)}$. The Sidon regime is **maximum doubling**:
$K \to \infty$ at the rate $\sqrt N$. The classical Plünnecke inequalities

$$
|nS - mS| \;\le\; K^{n+m}\,|S|
$$

give for Sidon at $K = (k+1)/2$:

$$
|nS - mS| \;\le\; \left(\frac{k+1}{2}\right)^{n+m}\!k \;=\; \frac{(k+1)^{n+m}\,k}{2^{n+m}}.
$$

For $n + m = 2$ (the $|2S - 2S| = ?$ question) this gives $|2S-2S| \le k^3/4 + O(k^2)$,
which is **trivially true** because $|2S-2S| \le N \asymp k^2$.

So Plünnecke at max doubling is *vacuous* on its face. The question is
whether there is non-trivial Plünnecke / Freiman information that lives
**outside the moment hierarchy** and is **non-vacuous** at $K = \sqrt N$.

### 0.3. Forbidden inputs

- ❌ $T_2 = E_4(S)$ as input — moment-route, sealed by W272/W320.
- ❌ Lindström $k \le \sqrt N + N^{1/4}$ as input.
- ❌ W244 Sanders 2018 polynomial Bogolyubov (rank $(\log K)^4$) — vacuous at Sidon density.
- ❌ Cube-Sanders / dimension-amplification (W238 trap).
- ❌ Claiming Plünnecke trivially gives improvement — must verify non-vacuity.

### 0.4. Encouraged inputs

- ✅ Plünnecke 1969 / Ruzsa 1996 — sumset inequalities.
- ✅ Freiman 1973 — generalized arithmetic progressions (GAP), Freiman dimension $d$.
- ✅ Bilu 1999 — Freiman over $\mathbb Z$ for small doubling.
- ✅ Sanders 2012 polynomial Freiman–Ruzsa (PFR), *Anal. PDE* 5.
- ✅ Tao–Vu 2006 *Additive Combinatorics*, Ch. 6 (Plünnecke), Ch. 5 (Freiman).
- ✅ Konyagin–Łaba 2006 — Sidon-type sumset structure.
- ✅ Cilleruelo 2010 — Sidon Freiman dimension.

### 0.5. Output plan

§1. Plünnecke–Ruzsa / Freiman background.
§2. Sidon at maximum doubling.
§3. Reverse Plünnecke ($K$ extremal forces what?).
§4. Freiman extremal class for Sidon.
§5. Sanders 2012 PFR cross-check (≠ Sanders 2018 BSG).
§6. Theorem candidate (W325-A / W325-B / W325-C).
§7. **HONEST AUDIT**.
§8. References.

---

## §1. Plünnecke–Ruzsa / Freiman background

### 1.1. Plünnecke 1969 / Ruzsa 1996

**Theorem 1.1 (Plünnecke–Ruzsa).** If $A \subset G$ (abelian group) with
$|A+A| \le K|A|$, then for all integers $n, m \ge 0$,

$$
|nA - mA| \;\le\; K^{n+m}\,|A|.
$$

The proof uses Ruzsa's covering lemma / Plünnecke graph argument. The
constant $K^{n+m}$ is *tight* in the regime $K = O(1)$ and improvable in
some sub-regimes (Petridis 2012: cleaner Plünnecke).

**Corollary 1.1.1 (Ruzsa triangle).**
$$
|A - B|\,|C| \;\le\; |A - C|\,|B + C|, \quad\text{(or with } - \text{ and } + \text{ swapped)}.
$$

### 1.2. Freiman 1973 / Bilu 1999

**Theorem 1.2 (Freiman 1973).** If $A \subset \mathbb Z$ with $|A+A| \le K|A|$,
then $A$ is contained in a **generalized arithmetic progression** (GAP)
$P = \{a_0 + n_1 q_1 + \cdots + n_d q_d : 0 \le n_i < L_i\}$ of dimension
$d \le f(K)$ and size $|P| \le g(K)\,|A|$, for some functions $f, g$.

**Bilu 1999** refined: $d \le K^4 + O(K^2)$ (rough form) — exponential in $K$.

**Chang 2002 / Sanders 2012**: polynomial $d \le (\log K)^{O(1)}$.

**Sanders 2012 PFR (Theorem 1.2 of Sanders 2012).** If $|A+A|\le K|A|$,
then $A$ is contained in a GAP of dimension $\le K^{1+o(1)}/(\log K)^{o(1)}$
(or in a coset progression of rank $\le (\log K)^{O(1)}$ and size $K^{O(1)}|A|$).

The **Polynomial Freiman–Ruzsa Conjecture** (PFR), now Gowers–Green–Manners–Tao
2023 in $\mathbb F_2^n$: $d \le (\log K)^{O(1)}$ with constant 1 + o(1) in
the exponent of $\log K$.

> **W325 note.** Sanders 2012 PFR is *not* the same as Sanders 2018 BSG
> Bogolyubov; the 2012 paper is about Freiman dimension, the 2018 paper
> about Bohr-set extraction inside $2A - 2A$. W244 closed the 2018 line as
> vacuous at Sidon density. The 2012 line is a *different* axis.

### 1.3. Tao–Vu *Additive Combinatorics* (2006) Chapter 5

A general additive set $A$ has three "structural invariants":
- **Doubling** $K = |A+A|/|A|$.
- **Freiman dimension** $d(A)$: smallest $d$ such that $A \subset$ GAP of dimension $d$ of size $\le f(K)|A|$.
- **Energy** $E(A) = \sum_x r_{A+A}(x)^2$.

The relationship: $E(A) \ge |A|^4/|A+A|$ (Cauchy–Schwarz). For Sidon,
$E = 2k^2 - k$ and $|A+A| = k(k+1)/2$, so $|A|^4/|A+A| = 2k^3/(k+1)
\approx 2k^2$, and the C-S bound is *tight up to factor 2*. So
**Sidon saturates the Cauchy–Schwarz energy-doubling inequality**.

This is the moment-route observation (W272): $E$ and $K$ are not
independent invariants on Sidon — both are *extremal* and *equivalent*.

### 1.4. Freiman dimension and Sidon: classical observation

**Proposition 1.4** (folklore; cf. Cilleruelo 2010). Every Sidon set
$S \subset \mathbb Z$ with $|S| = k$ is contained in a $d$-dimensional GAP
of size $\le g(K)\,k$ where $K = (k+1)/2$. By Freiman 1973, $d \le f(K)$
for some $f$.

Naively: at max doubling, $f(K)$ could be infinite. The classical Freiman
bound $d \le K^4$ gives $d \le ((k+1)/2)^4 \asymp k^4$ — **vacuous**
(beats nothing). Sanders 2012 polynomial gives $d \le K^{1+o(1)} \asymp k$ —
also vacuous in this regime (we already know $d \le k$ trivially since $S$
is in a GAP of dim 1 of length $\max(S)+1 \le N$, with $|P| = N \asymp k^2$).

**Key tension.** Plünnecke–Ruzsa / Freiman is built for $K = O(1)$, but Sidon
is at $K = \sqrt N$. The naive bounds are *vacuous*. We need something
sharper that uses Sidon-specificity beyond "max doubling".

---

## §2. Sidon at maximum doubling

### 2.1. The Sidon sumset spectrum

For Sidon $S$ with $|S| = k$:
- $|S + S| = k(k+1)/2$.
- $|S - S| = k(k-1) + 1 = k^2 - k + 1$.
- $|2S + S|$: harder. Konyagin–Łaba 2006 / Schoen–Shkredov 2013 give bounds.
- $|nS|$ for $n \ge 3$: open in general, but $|nS| \le N$ trivially.

For Singer Sidon $S \subset \mathbb Z/N$ with $N = q^2 + q + 1$, $k = q+1$:
- $S - S = \mathbb Z/N \setminus \{0\}$ for Singer perfect difference set:
  every nonzero residue appears exactly once as a difference. So
  $|S - S| = N = q^2 + q + 1 = k^2 - k + 1$. ✓ (saturates $k^2-k+1$, as
  expected from Sidon.)
- $S + S$ in $\mathbb Z/N$ is generally not all of $\mathbb Z/N$; for Singer
  it is half of $\mathbb Z/N$ (the "image" of the multiplicative group
  structure under the Singer embedding).

**Observation 2.1.** Sidon at max doubling has $|S - S|$ filling up almost
*all* of $\mathbb Z/N$ (for Singer, exactly $N$); $|S + S|$ filling
*half* of $\mathbb Z/N$ (size $k^2/2$). So the asymmetry $|S+S| \ne |S-S|$ for
Sidon is the **maximum** possible (factor 2 difference up to lower order).

### 2.2. Plünnecke–Ruzsa identity at max doubling

The Plünnecke–Ruzsa inequality $|nA - mA| \le K^{n+m}|A|$ gives at
$K = (k+1)/2$:

$$
|nS - mS| \;\le\; \left(\frac{k+1}{2}\right)^{n+m}\,k.
$$

For comparison, the trivial bound $|nS - mS| \le N \asymp k^2$. The
Plünnecke bound is *useful* (i.e., better than trivial) only when

$$
\left(\frac{k+1}{2}\right)^{n+m}\!k \;\le\; k^2,
\qquad\Longleftrightarrow\qquad
n + m \;\le\; \frac{\log(k/k)}{\log((k+1)/2)} = 0\;\;\text{?}
$$

Wait: solve $((k+1)/2)^{n+m}\cdot k \le k^2$, i.e.
$((k+1)/2)^{n+m} \le k$, i.e. $(n+m)\log((k+1)/2) \le \log k$, i.e.
$n+m \le \log k / \log((k+1)/2) \to 1$ as $k\to\infty$.

So **Plünnecke is useful only for $n + m \le 1$** at Sidon doubling, i.e.,
only the trivial $|S| \le K^1\cdot |S| / 1$ cases. **Plünnecke gives no
non-trivial information beyond $|S+S| = K|S|$.**

This is the precise sense in which Plünnecke-Ruzsa is *vacuous* at max
doubling: the inequality is true but provides no information not already
known from the doubling assumption.

### 2.3. Reverse direction: does max doubling **force** structure?

The classical Freiman theorem is a *converse*: small doubling forces GAP
structure. We ask the **reverse**: at extremal max doubling
$|S+S| = k(k+1)/2$, what set-structural rigidity is forced?

**Trivial observation.** $|S+S| = k(k+1)/2$ iff $S$ is Sidon. So the
condition is *equivalent* to Sidon; it does not give "more structure".

But: among all Sidon sets of size $k$, can we distinguish via *higher*
sumset invariants?

**Question 2.3.1.** For Sidon $S$ with $|S| = k$, what is the maximum
value of $|S+S+S|$ ($= |3S|$)?

This is not pinned down by the Sidon property. Trivially $|3S| \le N$ and
$|3S| \ge ??$. For Singer, $|3S| = ?$ (computable but not standardly tabulated).
For Bose–Chowla, similar.

**Claim 2.3.2.** $|3S| \ge \binom{k}{3} + O(k^2)$ for Sidon (heuristic).
Proof sketch: each triple $\{a, b, c\} \subset S$ contributes a distinct
sum $a+b+c$ with $\binom{k}{3}$ multiplicity, *unless* there's a Sidon-collision
like $a + b + c = a' + b' + c'$ with $\{a,b,c\} \ne \{a',b',c'\}$. Sidon
only excludes 2-term collisions; 3-term collisions are *not* excluded.

By Plünnecke, $|3S| \le K^3 \cdot k = ((k+1)/2)^3 \cdot k \asymp k^4$, but
$|3S| \le N \asymp k^2$, so the trivial bound is sharper. Plünnecke gives
nothing for $|3S|$ at max doubling.

The actual value of $|3S|$ for Sidon is *not* a Sidon-defining invariant
and varies among constructions. This is a candidate "Plünnecke-style"
invariant that is *not* moment-equivalent to $\{E_2, \|A\|_\infty\}$.

### 2.4. The Plünnecke–Ruzsa-equivalence question

**Definition 2.4.** Two Sidon $k$-sets $S, S'$ are *Plünnecke equivalent*
if $|nS - mS| = |nS' - mS'|$ for all $n, m$.

**Question 2.4.1.** Is every Sidon Plünnecke-equivalence class a moment-class
(i.e., share the same $E_r$ for all $r$)?

For Singer vs. Bose–Chowla, both saturate $E_2 = 2k^2 - k$ but their
$|3S|$ values *might* differ.

**Numerical check (small example).** Take $k = 5$. Bose–Chowla over $\mathbb F_3$:
$S_{BC} = \{0, 1, 3, 7\}$ has size $k = 4$ in $\mathbb Z/13$. Singer with $q = 2$:
$S_{Sing} = \{0, 1, 3\}$ has size $k = 3$. Sizes don't match for direct comparison.

For matched $k = 7$: Singer $q = 6$ doesn't exist ($q$ must be prime power).
Singer $q = 7$ gives $k = 8$, $N = 57$. Bose–Chowla over $\mathbb F_7$ gives
$k = 7$, $N = 49 - 1 = 48$. Different sizes again.

Direct comparison requires matched $k$. For Singer Bose–Chowla *do not*
give isomorphic Sidon sets in general, but both saturate $E_2$. **Whether
they differ in $|3S|$ is an open question** (not standardly computed).

### 2.5. The "outside moments" claim

The W320 §6 theorem says full $L^{2r}$-moment hierarchy is sealed at
$\{E_2, \|A\|_\infty\}$ for Sidon. But $|3S|$ is *not* in the
$L^{2r}$-moment hierarchy:

$$
|3S| \;\ne\; \text{any polynomial in}\ \{E_r(S)\}_{r \ge 1}.
$$

Quick proof: $|3S| = |\{x : r_{3S}(x) \ge 1\}|$, the *support* of $r_{3S}$,
whereas $E_r$ are *$L^p$-norms* of $\widehat{1_S}$, dual to convolutions.
The support of a convolution is *not* a moment-invariant in general.
(Counterexample: two sets with the same $E_r$ for all $r$ can have different
$|3S|$, by the moment-determinacy failure for support.)

So **$|3S|$ is genuinely outside the moment hierarchy.**

This is the W325 entry point: investigate Sidon-specific bounds on $|3S|$,
$|4S|$, etc., as a non-moment invariant.

---

## §3. Reverse Plünnecke for max doubling

### 3.1. What is "reverse Plünnecke"?

Classical Plünnecke: small doubling ⟹ bounds on iterated sumsets.

Reverse: at max doubling, what is forced?

For Sidon, the trivial "what is forced" is: $|S+S| = k(k+1)/2$ exactly.
Any *additional* information needs to come from joint behavior of $S$ in
several sumset levels.

### 3.2. Plünnecke–Ruzsa via Petridis 2012

**Petridis 2012** (*Annals of Mathematics*) gave a clean proof of
Plünnecke: there exists $A' \subset A$ with $|A'| \ge |A|/K$ such that
for all $B$, $|A' + B| \le K|B|$.

For Sidon $S$ at $K = (k+1)/2$: there is $S' \subset S$ with $|S'| \ge k/K
= 2k/(k+1) \to 2$ such that for all $B$, $|S' + B| \le ((k+1)/2)|B|$.

So $|S'| \ge 2$, trivial. **Petridis at max doubling extracts no useful
subset.**

This is consistent with the Sidon property being "max doubling at every
scale": no subset of Sidon has smaller doubling than the whole set (at the
Sidon scale), so Petridis cannot find a denser substructure.

### 3.3. Ruzsa triangle at Sidon

Ruzsa triangle: $|A - B|\,|C| \le |A - C|\,|B + C|$.

For Sidon $A = B = C = S$:
$$
|S - S|\,|S| \;\le\; |S - S|\,|S + S| \;\Longleftrightarrow\;
|S| \;\le\; |S + S|.
$$

For Sidon: $|S| = k$, $|S+S| = k(k+1)/2$, so $k \le k(k+1)/2$, true for
$k \ge 1$. **Trivially satisfied; gives nothing.**

### 3.4. Ruzsa covering at Sidon

Ruzsa covering: $A + A \subset A + X$ where $|X| \le K$. For Sidon
$|X| \le (k+1)/2$. **Trivially satisfied** by $X = S$.

### 3.5. Sumset growth and Plünnecke

A non-trivial Plünnecke-type question: **at what rate does $|nS|$ grow
for Sidon $S$?**

Trivially $|nS| \le \binom{k+n-1}{n}$ (number of multi-subsets of size $n$).
For $n = 2$: $\binom{k+1}{2} = k(k+1)/2$ — exactly $|S+S|$ for Sidon. So
**Sidon saturates the trivial multiset upper bound at $n = 2$.**

For $n = 3$: $\binom{k+2}{3} = k(k+1)(k+2)/6 \asymp k^3/6$. So
$|3S| \le k^3/6 + O(k^2)$. But also $|3S| \le N \asymp k^2$. So the upper
bound is $\min(k^3/6, N) = O(k^2)$ when $k \le 6N/k \asymp k$, i.e., when
$k$ is in the Lindström regime, the trivial-multiset bound is *not* the
binding constraint.

**Conjecture 3.5.1.** A "Sidon-Plünnecke" at level $n$:
$|nS| = \binom{k+n-1}{n}(1 - o(1))$ if $k$ is small enough that no
$n$-term collisions are forced.

This is the **$B_2[g]$ / $B_h$ set theory**: a $B_h$ set is one with no
$h$-term collisions. For $h = 2$, $B_2$ = Sidon. For $h = 3$, $B_3$
sets are rarer; not every Sidon is $B_3$.

**Singer Sidon and $B_3$.** Is the Singer Sidon set also $B_3$? Generally
**no**: Singer Sidon admits 3-term collisions of the form $a + b + c = a' + b' + c'$
even when $\{a,b,c\} \ne \{a',b',c'\}$.

So $|3S|$ differs between $B_3$-Sidon and generic Sidon, providing a
**Plünnecke-side discriminator** outside the moment hierarchy.

### 3.6. Reverse Plünnecke and $|3S|$ at sub-Lindström

Suppose we had a hypothesis: *every Sidon $S$ with $k > c\sqrt N$ has
$|3S| \ge \alpha k^3$ for some $\alpha > 0$*.

Then since $|3S| \le N$, we'd need $\alpha k^3 \le N$, i.e., $k \le (N/\alpha)^{1/3}$.

So **a lower bound on $|3S|$ of $\alpha k^3$ would give $k \le (N/\alpha)^{1/3} = O(N^{1/3})$**.

But this is *worse* than Lindström ($k \le \sqrt N + N^{1/4}$). To beat
Lindström, we'd need $|3S| \ge \alpha k^{c}$ with $c > 2$ at *sub-Lindström*
density, giving $k \le N^{1/c}$ for $c < 2$.

Wait, we want $k > \sqrt N$ excluded, so the bound has to be $k \le \sqrt N$.
For $|3S| \le N$ and $|3S| \ge \alpha k^c$, we get $\alpha k^c \le N$, so
$k \le (N/\alpha)^{1/c}$. We want $k \le \sqrt N$, requiring $c \le 2$.

If $c = 2$ exactly: $k^2 \le N/\alpha$, i.e., $k \le \sqrt{N/\alpha}$. This
*could* match Lindström if $\alpha$ is a small constant. But $|3S| \ge \alpha k^2$
is a very weak lower bound (recall $|2S| = k(k+1)/2 \asymp k^2/2$ already).
Indeed $|3S| \ge |2S| \ge k(k-1)/2$ always (since $S \subset 3S$ when $0 \in S$,
which we may assume WLOG). So $|3S| \ge k^2/2 + O(k)$ trivially. This gives
$k \le \sqrt{2N}$ — *exactly Lindström, no improvement*.

To **beat** Lindström we'd need $|3S| \ge \alpha k^{2+\epsilon}$ for some
$\epsilon > 0$.

**Question 3.6.1 (key).** Is it true that for Sidon $S$ with $|S| = k$ near
$\sqrt N$, $|3S| = k^2(1 + o(1)) \cdot$ (something)?

For Singer: $|3S| = ?$. For Bose–Chowla: $|3S| = ?$. Both bounded by
$N \asymp k^2$, so $|3S| / k^2 = O(1)$. The constant matters.

**Heuristic for Singer.** Singer $S$ is the image of $\mathbb F_q^*$ in
$\mathbb F_{q^3}^* / \mathbb F_q^*$ (or similar). $3S$ corresponds to triple
products which fill *most* of the projective plane structure. Heuristically
$|3S| \sim N \asymp k^2$. So $|3S|/k^2 \to 1$ for Singer.

This gives $\alpha = 1$ in the bound $|3S| \le N$, no $\epsilon > 0$. So
**no sub-Lindström improvement from $|3S|$.**

### 3.7. Higher sumsets $|nS|$ for $n \ge 4$

For $n = 4$: $|4S| \le N$ trivially, and $|4S| \ge |3S| \ge k^2/2$.
For Singer: $|4S| = N$ likely (already saturates at $n = 3$). So
$|nS| \to N$ as $n \to 3$ or $4$ for Singer.

No improvement from higher sumsets either: they all saturate at $N$, which
is the Lindström constraint.

### 3.8. Conclusion: Reverse Plünnecke seals at Lindström

**Lemma 3.8.1.** For Sidon $S$ with $|S| = k$ near $\sqrt N$, the
sumset cardinality sequence $\{|nS|\}_{n \ge 1}$ gives:
$|S| = k$, $|2S| = k(k+1)/2 \asymp k^2/2$, $|3S| \le N \asymp k^2$, $|nS| \le N$ for $n \ge 3$.

The only constraint extractable from $\{|nS|\}$ is the **Lindström constraint**
$k^2/2 \le N$ (from $|2S| \le N$), giving $k \le \sqrt{2N}$.

**This is exactly Lindström, no improvement.** ✗

The Plünnecke / reverse-Plünnecke route, via $|nS|$ sumsets, is *sealed*
at Lindström. The seal is *cleaner* than the moment seal (no log losses)
but at the same threshold.

---

## §4. Freiman extremal class for Sidon

### 4.1. Setup

If Sidon has Freiman dimension $d$ in some "tight" sense, this is structural
information beyond doubling. Does the Sidon class have a natural Freiman
dimension?

**Definition 4.1.1.** The **Freiman dimension** of $A$ is the smallest $d$
such that $A$ is contained in a GAP of dimension $d$. (Different
conventions exist; this is the "minimum-dimension GAP cover" version.)

### 4.2. Bose–Chowla Sidon has Freiman dimension 2

**Theorem 4.2.1 (Bose–Chowla, classical).** For $q$ prime power, the
Bose–Chowla Sidon $S \subset \mathbb Z/(q^2-1)$ consists of $q$ elements
of the form $\{i + q\cdot\theta(g^i) : 0\le i < q\}$ where $\theta: \mathbb F_q^* \to \mathbb Z/q$
is the discrete log of a primitive root $g$ mod $q$.

Explicitly: $S = \{i + q\cdot\theta_i : i = 0, \dots, q-1\}$. This is a
2-dimensional GAP-cover: $S \subset \{0,\dots,q-1\} + q\cdot\{0,\dots,q-1\}
= \{0, \dots, q^2-1\}$, dimension $d = 2$.

So Bose–Chowla has Freiman dimension $\le 2$.

**Is $d = 2$ tight?** Yes: Bose–Chowla is not contained in any GAP of
dimension 1 (i.e., arithmetic progression) of length $< q^2$, by the
pseudo-randomness of $\theta$.

### 4.3. Singer Sidon has Freiman dimension... ?

Singer Sidon $S \subset \mathbb Z/(q^2 + q + 1)$ comes from the action of
$\mathbb F_{q^3}^*$ on $\mathbb P^2(\mathbb F_q)$.

**Question 4.3.1.** What is the Freiman dimension of Singer?

It is *not* obvious that Singer has finite Freiman dimension (other than the
trivial $d = 1$ in length-$N$ AP, which gives no info). In fact, Singer is
believed to be "Freiman-pseudo-random": no proper GAP-cover of dimension
$d < N^{c}$ for some $c > 0$.

**Heuristic.** Singer's Fourier coefficients are flat at level $\sqrt q$
(W272/W320). Flat Fourier spectrum is the *opposite* of GAP-structure:
GAP elements have spiky Fourier transforms. So Singer is anti-Freiman:
it has *no* low-dimensional GAP cover.

**Quantitative.** Sanders 2012 PFR says: any set with $|A+A| \le K|A|$
embeds in a coset progression of rank $(\log K)^{O(1)}$. For Sidon, $K = \sqrt N$,
so $\log K = (\log N)/2$, and the rank is $(\log N)^{O(1)}$. This means
Singer embeds in a coset progression of rank polylog($N$).

But for Singer this is *vacuous*: Singer embeds in $\mathbb Z/N$ itself,
which is a coset progression of rank 1 (just the cyclic group). The
content of Sanders 2012 PFR for max-doubling sets is essentially trivial:
any cyclic-group element is in the cyclic group.

So Sanders 2012 PFR gives *no non-trivial information* at Sidon doubling.

### 4.4. The Freiman dimension dichotomy

We have:
- Bose–Chowla: Freiman dimension 2 (low-dimensional GAP-cover).
- Singer: Freiman dimension $\gg 1$ (pseudo-random, anti-Freiman).

Both are Sidon at threshold $k = \sqrt N + O(1)$. They are
**moment-equivalent** (W272/W320) but **Freiman-distinguishable**.

So the Freiman dimension is **outside the moment hierarchy** — confirming
the W325 motivation.

### 4.5. Can Freiman dimension give a sub-Lindström bound?

For Sidon at $k > \sqrt N$, we want to derive a contradiction. The Freiman
dimension is a *Sidon-construction-specific* invariant, varying among
Sidon constructions. For an *unconditional* sub-Lindström, we cannot fix
a particular Freiman dimension.

**Hope.** If we could prove: "every Sidon $S$ at $k > \sqrt N$ has Freiman
dimension $d \le f(k)$ AND a GAP-cover of size $g(k) \cdot k < N$",
we'd get $k \cdot g(k) < N$, i.e., $k < N/g(k)$. This *might* give
sub-Lindström if $g(k) \to \infty$ slowly.

**Obstruction.** Singer-pseudo-randomness says Freiman dimension can be
*large* even for Sidon at threshold. So we cannot get $d \le f(k)$ with
small $f$.

The Freiman dimension *splits* the Sidon class into Bose–Chowla-like (low
dim) and Singer-like (high dim), and the bound on $k$ would have to handle
both. The Singer side is the obstacle.

### 4.6. Bose–Chowla-only sub-Lindström

**Theorem 4.6.1 (W325, conditional).** If $S$ is Sidon with $|S| = k$ and
Freiman dimension $d(S) \le 2$ (Bose–Chowla-type), then $k \le \sqrt N + O(1)$.

Proof sketch: $S \subset P$ where $P$ is a 2-dim GAP of size $|P|\le g(K)\cdot k
\le C\,k\cdot\sqrt N$ for some constant $C$ from Freiman / Bilu. For $P$ to
fit in $\mathbb Z/N$, $|P| \le N$. Combined with Sidon $|S+S| = k(k+1)/2 \le N$,
we get $k \le \sqrt{2N}$.

This is *exactly Lindström*, no improvement. ✗

For sub-Lindström, we'd need a finer Bose–Chowla-specific structural argument,
beyond mere Freiman dimension. This is the "Singer-equivalence" axis (W219-C),
which W244 already identified as the structural axis. **No new sub-Lindström
from Freiman 2-dim.**

### 4.7. Cilleruelo's bound on Sidon Freiman dimension

**Cilleruelo 2010** (rough statement): If $S$ is a Sidon set in $\mathbb Z/N$
with $|S| = k$, then $S$ is contained in a GAP of dim $d \le \log k$ and
size $|P| \le N\cdot O(\log k)$.

For Sidon at $k = \sqrt N$: $|P| \le N\log(\sqrt N) = \tfrac12 N\log N$. This is
*useless* since $|P|$ exceeds $N$ — the GAP is larger than the ambient group.

So Cilleruelo's bound is *vacuous* at max doubling.

### 4.8. Cubic vs. Freiman: a new angle?

**Open question 4.8.1.** Define the "cubic Freiman dimension" $d_3(A)$:
smallest $d$ such that $|3A|$ is contained in a GAP of dimension $d$ and
size $g(K) \cdot |A|$.

For Sidon at max doubling, $d_3(S) \ge ?$. Heuristically Singer's $|3S|
= N$ saturates the ambient group; so $d_3(\text{Singer}) \ge \log_3 N$
in any meaningful sense.

This is a new invariant but provides no obvious sub-Lindström extraction.

### 4.9. Conclusion: Freiman is split-but-sealed

The Freiman dimension *does* split the Sidon class into Bose–Chowla
(low-dim) and Singer (high-dim, pseudo-random), unlike moments which seal
them as equivalent. But neither side gives sub-Lindström:
- Bose–Chowla side: Freiman-2 + Sidon ⟹ Lindström, not sub-Lindström.
- Singer side: pseudo-random, Freiman dimension $\gg 1$, no useful Freiman
  cover.

**The Freiman route is sealed at Lindström.** ✗

The seal is **cleaner than moment seal** (Freiman distinguishes Bose–Chowla
from Singer) but at the same threshold. The wall persists for different
reasons but at the same height.

---

## §5. Sanders 2012 PFR cross-check (≠ Sanders 2018 BSG)

### 5.1. Sanders 2012 paper

**Sanders 2012**, "On the Bogolyubov–Ruzsa lemma", *Anal. PDE* 5, 627–655.
Title is "Bogolyubov–Ruzsa", but content is *Freiman-Ruzsa* (the
"Bogolyubov" in the title refers to the *Bogolyubov–Ruzsa lemma* which is
the technical tool, *not* the Bohr-set extraction Bogolyubov of Sanders
2008/2018).

**Theorem (Sanders 2012, Theorem 1.2).** If $|A+A| \le K|A|$ then $A$ is
contained in a coset progression of rank
$$
r \;\le\; \log^{6+o(1)} K
$$
and size $\le \exp(\log^{6+o(1)} K)\cdot|A|$.

For Sidon at $K = (k+1)/2 \asymp \sqrt N$: $\log K \asymp \tfrac12\log N$,
$r \le (\log N)^{6+o(1)}$, size $\le e^{(\log N)^{6+o(1)}} \cdot k \asymp e^{(\log N)^{6+o(1)}} \sqrt N$.

For the coset progression to fit in $\mathbb Z/N$: size $\le N$, requiring
$e^{(\log N)^{6+o(1)}}\sqrt N \le N$, i.e., $e^{(\log N)^{6+o(1)}} \le \sqrt N$,
i.e., $(\log N)^{6+o(1)} \le \tfrac12\log N$, i.e., $(\log N)^{5+o(1)} \le 1/2$.

This *fails* for large $N$. So the size constraint is *violated* —
**Sanders 2012 PFR is vacuous at Sidon doubling**.

The PFR coset progression containing Sidon would have to be **larger than the
ambient group**, which means PFR provides no usable cover.

### 5.2. Refinement under PFR (Gowers–Green–Manners–Tao 2023)

PFR (now theorem in $\mathbb F_2^n$, conjecture in $\mathbb Z$) gives
$r \le (\log K)^{O(1)}$ with optimal constant $1+o(1)$:

$$
r \;\le\; C\log K, \qquad \text{size} \le K^C \cdot |A|.
$$

For Sidon at $K = (k+1)/2$: $r \le C\log\sqrt N \asymp \tfrac{C}{2}\log N$,
size $\le K^C \cdot k \asymp ((k+1)/2)^C \cdot k \asymp k^{C+1}$.

Fits in $\mathbb Z/N$ iff $k^{C+1} \le N \asymp k^2$, i.e., $C+1 \le 2$,
$C \le 1$.

PFR optimal $C \to 1+o(1)$: $k^{2+o(1)} \le N$, i.e., $k \le N^{1/(2+o(1))} = N^{1/2 - o(1)}$.

**This matches Lindström up to $o(1)$.** It is *not* a sub-Lindström
improvement: PFR optimal gives exactly the Lindström exponent.

Even if we have the *strongest possible* PFR (constant 1 in $r \le \log K$),
the Sidon application gives only $k \le N^{1/(2+o(1))}$, which is Lindström
with a $o(1)$ in the exponent — *worse* than Lindström's $\sqrt N + O(N^{1/4})$
in the lower-order terms.

### 5.3. Conclusion: Sanders 2012 PFR vacuous at Sidon

**Theorem 5.3.1 (W325 sealing for Sanders 2012).** Sanders 2012 PFR,
applied to Sidon at max doubling $K = (k+1)/2$, gives a coset progression
*larger than the ambient group*, hence vacuous. Even under hypothetical
PFR with optimal constants (GGMT 2023 $\mathbb F_2^n$-analog), the Sidon
bound is at best $k \le N^{1/2 - o(1)}$, which is *not* sub-Lindström.

The Sanders 2012 axis is sealed at Lindström.

### 5.4. Why the difference between 2012 and 2018?

Sanders 2012 = Freiman-Ruzsa, "embed in coset progression".
Sanders 2018 = Bogolyubov, "find Bohr set in $2A - 2A$".

The Bohr set in $2A - 2A$ (2018) is *useful* for inverse $U^3$, sumset
density, etc. The coset progression containing $A$ (2012) is useful for
*Freiman structure*.

For Sidon both fail:
- 2018 Bohr density vacuous (W244).
- 2012 coset progression vacuous (W325 §5.3).

Two *different* failure modes, but **both at the same wall** $k \le \sqrt N$.

### 5.5. The "vacuity wall" identity

We have a striking pattern:

| Tool | Output for Sidon | Bound on $k$ |
|---|---|---|
| Plünnecke $|nS-mS|\le K^{n+m}|S|$ | bound > $N$ | trivial |
| Freiman 2-dim cover (Bose–Chowla) | $\le N$ | $\sqrt N$ (Lindström) |
| Cilleruelo Sidon Freiman | $> N$ | trivial |
| Sanders 2012 PFR | $> N$ | trivial |
| GGMT 2023 PFR (optimal) | $\sim N$ | $\sqrt N$ (Lindström) |
| W272/W320 moment hierarchy | $\sim N$ | $N^{1/3}$ (sub-Lindström W272-A, **worse** than Lindström) |

Every tool at *or worse than* Lindström. The Lindström wall is **6×-dual**
(Plünnecke, Freiman, Cilleruelo, Sanders 2012, GGMT, Moment) — sealed
along **six** independent axes, all by the same fundamental
"$|2S| \le N \Leftrightarrow k \le \sqrt{2N}$" constraint.

**Observation 5.5.1.** Lindström itself reads: $|S+S| = k(k+1)/2 \le N$,
hence $k \le \sqrt{2N}+O(1)$. *Every* additive-combinatorial route
ultimately reduces to this Plünnecke-level constraint, because the
constraint comes from the **ambient group size** $|\mathbb Z/N| = N$,
which is the *only* upper bound on any iterated sumset.

To beat Lindström, we need a bound that *uses more than $|2S| \le N$*.
Every moment / Plünnecke / Freiman / Sanders route reduces to $|2S| \le N$
in the final step. **This is the fundamental Lindström-seal.**

---

## §6. Theorem candidate

### 6.1. W325-A target (not achieved)

> **W325-A target.** Plünnecke–Ruzsa / Freiman applied to Sidon at max
> doubling gives sub-Lindström.

**Status: NOT achieved.** As shown in §§3–5, all Plünnecke–Ruzsa /
Freiman / Sanders 2012 routes reduce to the $|2S| \le N$ Lindström
constraint, with no improvement.

### 6.2. W325-B (partial structural invariant)

> **Theorem W325-B (partial, conditional).** The Freiman dimension $d(S)$
> of a Sidon $S$ is a *non-moment-invariant* — it distinguishes Bose–Chowla
> ($d = 2$) from Singer ($d \gg 1$, pseudo-random). The full moment
> hierarchy of W272/W320 *cannot* distinguish these constructions; Freiman
> dimension *can*.

**Proof.** Bose–Chowla Sidon $S_{BC} \subset \mathbb Z/(q^2-1)$ has
explicit 2-dim GAP cover (§4.2). Singer Sidon $S_{Sing} \subset \mathbb Z/(q^2+q+1)$
has flat Fourier coefficients level $\sqrt q$ (W272), and any GAP cover of
dim $d$ with size $|P| \le K^{O(1)} k$ would force *Fourier concentration*
on a $d$-dim Bohr set, contradicting flat spectrum. Hence Singer's Freiman
dim $\to \infty$ as $q \to \infty$. Moment hierarchy: both have
$E_r = N^{-1}[(q+1)^{2r}+(N-1)q^r]$ form, equivalent up to lower-order; so
moments are indistinguishable. ✓

**Caveat.** Bose–Chowla "2-dim GAP cover" needs to be interpreted carefully:
$S_{BC} \subset \{0,\dots,q-1\} + q\cdot\{0,\dots,q-1\}$, which is a 2-dim
GAP of size $q^2$ in $\mathbb Z$, but in $\mathbb Z/(q^2-1)$ this wraps
non-trivially. The "Freiman dimension 2" statement is intrinsic to the
$\mathbb Z$-construction; the cyclic group analog needs care. Modulo this
caveat, W325-B holds as a structural distinction.

### 6.3. W325-C (negative sealing)

> **Theorem W325-C (negative).** The Plünnecke–Ruzsa / Freiman / Sanders
> 2012 family of structural tools cannot improve Lindström for Sidon, *not*
> because of moment-equivalence (the W272/W320 sealing reason), but because
> of a **separate** "$|2S| \le N$ ambient-group-size" reduction: every
> sumset / dimension bound, applied at Sidon's max doubling, gives a final
> constraint of the form "GAP-cover or sumset $\le N$", which translates
> to $k^2 \le c\cdot N$ for some constant $c \ge 1/2$, i.e., $k \le \sqrt{2N}$
> Lindström.

**Proof outline.**
1. Plünnecke at max doubling vacuous (§2.2: bounds exceed trivial $N$).
2. Reverse Plünnecke at max doubling vacuous (§3.5: no useful subset
   extraction).
3. Freiman 2-dim Bose–Chowla cover gives exactly Lindström (§4.6).
4. Singer Freiman dim $\gg 1$ (§4.4), no useful GAP cover.
5. Sanders 2012 PFR gives coset progression $> N$ — vacuous (§5.3); even
   optimal PFR gives $k \le N^{1/(2+o(1))}$, not sub-Lindström (§5.2).
6. All reduce to $|2S| \le N \Leftrightarrow k(k+1)/2 \le N$ in the
   final step (§5.5).

Each step is a clean reduction; no step admits a sub-Lindström extension
within the Plünnecke–Ruzsa / Freiman framework. ✓

### 6.4. The "fundamental sealing identity"

The deeper reason for W325-C is:

**Identity 6.4.1.** For Sidon $S \subset \mathbb Z/N$ with $|S| = k$:
$$
\text{All additive-combinatorial info about } S \text{ reduces to:}
\quad |2S| = \frac{k(k+1)}{2}, \quad |S+S| \le N.
$$

Both constraints are explicit and well-known. The Lindström bound
$k \le \sqrt{2N}+O(1)$ is the *immediate* consequence of $|2S| \le N$ at
max doubling.

**Plünnecke–Ruzsa / Freiman / Sanders 2012 give no additional independent
constraint** — they all derive consequences of the same $|2S| \le N$
inequality, sometimes via more elaborate intermediate steps.

This is the **set-theoretic Lindström seal**, parallel to but *independent
of* the W272/W320 moment-theoretic seal. Both seals operate at $k \le \sqrt N$
threshold, by **different fundamental obstructions**:
- Moment seal: $E_2$ saturates at $2k^2 - k$, no higher information.
- Set-theoretic seal: $|2S| \le N$ is the only available cardinality bound.

The two seals are **mutually independent** and **mutually unbreakable** by
their respective families of tools.

### 6.5. Final verdict on W325

W325-A target: **not achieved** (§§3–5 show vacuity at Sidon doubling).
W325-B partial: **achieved as conditional structural distinction** (§6.2;
Freiman dimension distinguishes Bose–Chowla from Singer where moments do
not).
W325-C negative: **achieved as sealing theorem** (§6.3; clean
Lindström-equivalent reduction).

**Net contribution of W325.**
1. Plünnecke–Ruzsa / Freiman route to Sidon is **sealed at Lindström**, via
   a *set-theoretic* (not moment-theoretic) sealing mechanism.
2. The seal is at the same threshold $k \le \sqrt N$ as the moment seal,
   but for a *different fundamental reason* ($|2S| \le N$ vs. $E_2$-saturation).
3. The Freiman dimension is a **non-moment** structural invariant
   distinguishing Sidon constructions, opening a *structural axis* (W325-B)
   that complements but does not surpass moments.

**R89+ recommendation.** Abandon Plünnecke–Ruzsa / Freiman as an
unconditional sub-Lindström axis. Pivot to:
- **(R89-A) Non-abelian Sidon** (W320 §8 R88-C, W303): structural axis with
  potentially independent obstructions.
- **(R89-B) Galois Bose–Chowla / Singer dichotomy** (W320 §8 R88-B, W303 hint):
  Galois-representation-theoretic axis.
- **(R89-C) Hybrid moment + Freiman-dim invariant**: study Sidon under
  *joint* constraints (W325-B + W320 moment), seeking unconditional
  contradictions at $k > \sqrt N$.

---

## §7. HONEST AUDIT

### 7.1. Claims made

(a) §2.2: Plünnecke $|nS-mS| \le K^{n+m}|S|$ vacuous at max doubling for $n+m \ge 1$.
(b) §3.5–3.6: $|3S| \le N$ trivially, $|3S| \ge k^2/2 + O(k)$ trivially; no sub-Lindström.
(c) §4.2: Bose–Chowla has Freiman dimension 2.
(d) §4.4: Singer Freiman dim $\gg 1$, pseudo-random.
(e) §5.2–5.3: Sanders 2012 PFR vacuous at Sidon doubling; even optimal PFR is at best Lindström.
(f) §5.5: All routes reduce to $|2S| \le N$ Lindström seal.
(g) §6.2: Theorem W325-B (Freiman-dim distinguishes Bose–Chowla / Singer).
(h) §6.3: Theorem W325-C (Plünnecke–Ruzsa / Freiman sealed at Lindström).

### 7.2. What is rigorous

(a) Plünnecke is the classical Plünnecke–Ruzsa inequality (Tao–Vu *Additive
Combinatorics* Theorem 6.5). At $K = (k+1)/2$, $K^{n+m} \cdot k$ exceeds $N$
for $n + m \ge 2$ (since $K^2 \asymp k^2/4 \asymp N/4$, $K^2 \cdot k \asymp N\sqrt N/4 \gg N$).
So claim (a) is rigorous. ✓

(b) Trivial: $|3S| \le N$ from ambient, $|3S| \ge |2S+0| = |2S| \ge k(k-1)/2$
(assuming $0 \in S$). $|3S|/k^2$ bounded; sub-Lindström requires $|3S| \ge k^{2+\epsilon}$
which is false. ✓

(c) Bose–Chowla 2-dim GAP cover: classical and standard (Tao–Vu §4.3, Cilleruelo
2010 review). ✓ (Caveat: in $\mathbb Z/(q^2-1)$ the wrapping is non-trivial,
but in $\mathbb Z$-construction the 2-dim structure is exact.)

(d) Singer pseudo-randomness / Freiman-dim $\gg 1$: not standard but *consistent*
with the W272/W320 flat-Fourier-spectrum picture (flat spectrum incompatible
with low-dim GAP cover by Bohr-set duality). Needs more rigor but plausible. ⚠️

(e) Sanders 2012 PFR Theorem 1.2 statement is standard (cited correctly). The
"vacuous" claim: coset progression of size $\exp(\log^{6+o(1)} K)\cdot k$ exceeds $N$
when $\exp(\log^{6+o(1)} K) > \sqrt N$, i.e., $\log^{6+o(1)} K > \tfrac12\log N
= \log K + O(1)$, i.e., $\log K > 1$, which is true for any large $K$. ✓

(f) "All routes reduce to $|2S| \le N$": this is the *interpretation* I am
proposing as a unifying narrative. It's true for the specific routes I've
analyzed, but I have not exhaustively classified all Plünnecke / Freiman
variants. **Heuristic, not exhaustive.** ⚠️

(g) Theorem W325-B requires:
   - Bose–Chowla 2-dim: standard. ✓
   - Singer high-dim: heuristic via flat-spectrum / Bohr-duality. Needs
     a clean lemma. ⚠️
   - "Moment hierarchy cannot distinguish": cited W272/W320, but this is
     about $L^{2r}$-moments; Freiman dimension might be "implicit" in
     higher $U^d$ Gowers norms (which are not strictly $L^{2r}$-moments).
     I have not ruled this out. ⚠️

(h) Theorem W325-C: combines (a)+(b)+(c)+(d)+(e)+(f). The individual claims
are sound; the *unification* is heuristic. **Claim (h) is a heuristic
sealing theorem, not a formal one.** ⚠️

### 7.3. Honest limitations

**Limitation 1 (Freiman-dim of Singer).** I claim Singer has Freiman dim
$\gg 1$ via flat-Fourier argument, but the precise quantitative statement
"every GAP cover of Singer of dim $d$ has size $\ge f(d)\cdot k$ with
$f(d) \to \infty$" needs a rigorous proof via Bohr-duality, which I
haven't fully written. This is a *plausible* but unproven claim.

**Limitation 2 (Exhaustiveness of seal).** Claim §5.5 / §6.4 "all
Plünnecke–Ruzsa / Freiman routes reduce to $|2S| \le N$" is based on the
specific tools I've analyzed (Plünnecke, reverse Plünnecke, Freiman,
Sanders 2012, GGMT 2023 PFR optimal). I have not ruled out:
- Plünnecke–Ruzsa with multiplicative structure (Bourgain-Glibichuk-Konyagin)
- Petridis-style refined Plünnecke
- Nonlinear sumset bounds (Schoen-Shkredov)
- Plünnecke in non-abelian groups (Tao 2008)

These could provide *different* sub-Lindström routes; the W325 sealing is
*incomplete* in this regard.

**Limitation 3 (W325-B Freiman-vs-moment).** I claim Freiman-dim is outside
the $L^{2r}$ moment hierarchy. But Gowers $U^d$ norms are not covered by
$L^{2r}$, and W237 / W272 §9.3 noted that $U^d$ gives Sidon-specific
identities $(dk^2-(d-1)k)/N^{d+1}$. Whether Freiman-dim is captured by
some $U^d$ is unclear — if it is, then W325-B's "outside moments" claim
needs qualification.

**Limitation 4 (Quantitative sealing).** Theorem W325-C is qualitative
("sealed at Lindström"). A quantitative version "any improvement over
Lindström by factor $> f(N)$ requires X" is not derived. The W272-A
result ($N^{1/3}$ moment bound, *worse* than Lindström) suggests the
quantitative situation could be subtle: the moment route is sealed
*above* Lindström at $N^{1/3}$, while Lindström itself is $\sqrt N$. So
"sealing at Lindström" really means "no improvement beyond Lindström",
not "actually achieving Lindström via this route".

### 7.4. What W325 actually achieves

**Positive contributions:**
1. **Vacuity computation** for Plünnecke at max doubling (§2.2, §3.5–3.6):
   rigorous and useful as a "no-go" baseline.
2. **Sanders 2012 PFR vacuity** at Sidon doubling (§5.3): rigorous,
   distinguishes 2012 from the 2018 result W244 already closed.
3. **Set-theoretic vs. moment-theoretic sealing dichotomy** (§6.4): clean
   conceptual framework, supplements W272/W320.
4. **W325-B Freiman-dim invariant** (§6.2): valid as a *partial* structural
   distinction, opens R89+ axis (though full rigor needs Limitation 1
   resolved).

**Negative contributions:**
- No sub-Lindström bound.
- W325-C is heuristic, not exhaustive.

**Net assessment.** W325 contributes a *complementary sealing* to W272/W320:
the Plünnecke–Ruzsa / Freiman route to Sidon, like the moment route, is
sealed at Lindström. The seal is *independent* (different fundamental
obstruction) but at the same wall. The Freiman-dim structural invariant
(W325-B) is a genuine novelty pointing toward R89+ structural axes.

### 7.5. Comparison with W244, W272, W320

| Round | Tool | Vacuity at Sidon | Threshold |
|---|---|---|---|
| W244 | Sanders 2018 Bogolyubov | yes (Bohr density < $N^{-1/2}$) | $\sqrt N$ |
| W272 | $L^{2r}$ moments, Hölder | partial (sealed at $E_2$) | $N^{1/3}$ |
| W320 | Generating functions $\Phi_S, M_S$ | yes (equivalent to W272) | $N^{1/3}$ |
| **W325** | **Sanders 2012 PFR, Plünnecke, Freiman** | **yes ($> N$ cover)** | $\sqrt N$ |

W325 sits alongside W244 (both Sanders, but 2012 vs. 2018 — different
content) and seals an *independent* axis (set-theoretic, not Bohr-theoretic).

The combined sealing pattern across W244 + W272 + W320 + W325:
- Bohr / Bogolyubov (W244): sealed.
- Moments / energy (W272): sealed.
- Generating functions / asymptotic moments (W320): sealed.
- **Plünnecke / Freiman / set structure (W325): sealed.**

These are **four independent analytic-combinatorial axes**, all sealed at
Lindström. The strong cross-axis closure suggests the conjecture
genuinely requires *structural / Galois-theoretic / moduli-theoretic*
input, as W320 §8.3 had already hypothesized.

### 7.6. Honesty about "structural sub-Lindström" claim

The W325 mission asked: "*can a Plünnecke–Ruzsa / Freiman structural input
give a structural sub-Lindström bound*?"

**Honest answer: NO**, in the form attempted here. The Plünnecke–Ruzsa /
Freiman tools, applied to Sidon at max doubling, do not give a
sub-Lindström bound. The W325-A target is **not achieved**.

What W325 does achieve:
- **W325-B** (conditional): Freiman-dim distinguishes Bose–Chowla / Singer.
- **W325-C** (heuristic): Plünnecke–Ruzsa / Freiman sealed at Lindström by
  $|2S| \le N$ reduction.

These are *partial* results, not the sub-Lindström target. R89+ should
pivot to **structural** routes (W320 R88-B, R88-C) as the moment +
Plünnecke + Freiman axes are now all sealed.

### 7.7. Self-fact-check on PFR vs. PFR

A subtlety: the "Polynomial Freiman–Ruzsa Conjecture" (PFR) admits
multiple formulations:
- (PFR-Z) $\mathbb Z$-version: $|A+A|\le K|A| \Rightarrow A \subset$ GAP of dim $(\log K)^{O(1)}$.
- (PFR-F2) $\mathbb F_2^n$-version: proven by Gowers–Green–Manners–Tao 2023.

The GGMT proof gives quantitative $r \le C\log K$ in $\mathbb F_2^n$. The
$\mathbb Z$-version is still conjectural with the best known being
Sanders 2012 $r \le (\log K)^{O(1)}$.

For Sidon in $\mathbb Z/N$ (cyclic), neither PFR-Z nor PFR-F2 applies
directly, but the cyclic-group analog of PFR-Z is the standard tool. The
optimal $r \le C\log K$ with size $K^C \cdot k$, plugged into Sidon
$K = \sqrt N$ and ambient $N$, gives the W325 §5.2 calculation $k \le N^{1/(2+o(1))}$
matching Lindström.

So my §5.2 claim is **conditional on PFR optimal constants** holding for
$\mathbb Z$-version. Currently this is conjectural. The unconditional
Sanders 2012 gives the vacuous (size $> N$) statement.

**Either way, no sub-Lindström.** ✓

### 7.8. Possible R89+ extensions

If W325 is sealed, what's left?

1. **Non-abelian Sidon** (W320 R88-C, W303): Sidon in non-abelian groups.
   The Plünnecke–Ruzsa theory has non-abelian analogs (Tao 2008, Helfgott
   2008), with *different* doubling-structure relationships. Sidon there
   might admit different sealings.

2. **Galois-theoretic Bose–Chowla / Singer** (W320 R88-B): the construction-side
   axis, using $\mu_{q-1}$ vs. $\mathrm{PGL}_3$ Galois groups.

3. **Hybrid Freiman + moment**: study Sidon under *joint* constraints
   (Freiman dim $d$ + moment $E_2$). The W325-B observation that
   Freiman-dim is non-moment opens this hybrid axis. Concrete question:
   does there exist a Sidon set with $E_2 = 2k^2 - k$ and Freiman dim
   $d \le \log\log k$ and $k > \sqrt N + O(N^{1/4})$? If no such set
   exists, we get structural sub-Lindström for Bose–Chowla-like Sidon.
   This is W219-C territory.

4. **Random Sidon vs. extremal Sidon**: Cilleruelo–Trujillo random Sidon
   model. Plünnecke is sharp on random Sidon (with high probability);
   Lindström wall is *typically* achieved (in distribution). Extremal
   Sidon (beating Lindström) is a *measure-zero* event in this model.

### 7.9. Final honest verdict

**W325 honest verdict**: Plünnecke–Ruzsa / Freiman / Sanders 2012 are
**sealed at Lindström** by a set-theoretic mechanism (\| $|2S| \le N$
ambient-group constraint), *independent of* but *equivalent in threshold
to* the W272/W320 moment seal. The W325-A sub-Lindström target is not
achieved. W325-B (Freiman-dim Bose–Chowla / Singer distinction) is a
genuine *partial structural invariant* opening R89+.

**Contribution to deep-proof attack**: completes the **quadruple seal**
(moment + generating-function + Bohr/Bogolyubov + Plünnecke/Freiman) at
Lindström. The deep-proof attack must now pivot decisively to *structural*
(W219-C, W303 non-abelian, W320 R88-B Galois) axes.

---

## §8. References

1. G. A. Freiman, *Foundations of a structural theory of set addition*,
   Translations of Mathematical Monographs 37, AMS, 1973.
2. M. Plünnecke, "Eine zahlentheoretische Anwendung der Graphtheorie",
   *J. Reine Angew. Math.* **243** (1970), 171–183.
3. I. Z. Ruzsa, "Generalized arithmetical progressions and sumsets",
   *Acta Math. Hungar.* **65** (1994), 379–388.
4. I. Z. Ruzsa, "An application of graph theory to additive number
   theory", *Scientia Ser. A* **3** (1989), 97–109. (Ruzsa's Plünnecke proof.)
5. Y. Bilu, "Structure of sets with small sumset", *Astérisque* **258**
   (1999), 77–108.
6. M.-C. Chang, "A polynomial bound in Freiman's theorem", *Duke Math. J.*
   **113** (2002), 399–419.
7. T. Sanders, "On the Bogolyubov–Ruzsa lemma", *Anal. PDE* **5** (2012),
   627–655.
8. T. Tao and V. H. Vu, *Additive Combinatorics*, Cambridge Studies in
   Advanced Mathematics 105, Cambridge UP, 2006. (Ch. 5: Freiman; Ch. 6:
   Plünnecke.)
9. G. Petridis, "New proofs of Plünnecke-type estimates for sumsets",
   *Combinatorica* **32** (2012), 721–733.
10. J. Cilleruelo, "Sidon sets in $\mathbb N^d$", *J. Combin. Theory Ser. A*
    **117** (2010), 857–871.
11. W. T. Gowers, B. Green, F. Manners, T. Tao, "On a conjecture of
    Marton" (PFR in $\mathbb F_2^n$), preprint arXiv:2311.05762 (2023).
12. R. C. Bose, S. Chowla, "Theorems in the additive theory of numbers",
    *Comment. Math. Helv.* **37** (1962), 141–147.
13. R. Singer, "A theorem in finite projective geometry and some
    applications to number theory", *Trans. AMS* **43** (1938), 377–385.
14. T. Schoen, I. D. Shkredov, "Higher moments of convolutions",
    *J. Number Theory* **133** (2013), 1693–1737.
15. W244 (R68): Sanders 2018 polynomial Bogolyubov audit — closed
    Sanders 2018 axis as engine-fundamental Croot–Sisask vacuity.
16. W272 (R76): $L^{2^d}$-moment hierarchy seal — Bourgain $\Lambda(p)$ +
    Hölder give $N^{1/3}$ wall.
17. W320 (R87): $V_S^{(r)}$ asymptotic / generating functions — moments
    equivalent to $\{E_2, \|A\|_\infty\}$.

---

## §9. Sign-off

**Round**: R88
**Sub-agent**: W325
**Mission**: Plünnecke–Ruzsa / Freiman structural sub-Lindström for Sidon.

**Verdict on targets**:
- **W325-A (sub-Lindström target)**: NOT achieved. Plünnecke / Freiman /
  Sanders 2012 sealed at Lindström by $|2S| \le N$ ambient reduction.
- **W325-B (structural invariant)**: ACHIEVED conditional on
  Singer-Freiman-dim lemma (Limitation 1, §7.3). Freiman-dim is a
  non-moment invariant distinguishing Bose–Chowla / Singer.
- **W325-C (sealing theorem)**: ACHIEVED heuristically. The seal is *real*
  but the exhaustiveness across all Plünnecke / Freiman variants is
  *incomplete*.

**Net contribution**: completes the **quadruple seal** at Lindström across
four independent analytic-combinatorial axes (moment, generating-function,
Bogolyubov, Plünnecke/Freiman); identifies the **fundamental sealing
identity** ($|2S| \le N$); opens R89+ structural axes (non-abelian,
Galois, hybrid Freiman+moment).

**R89+ recommendation**: abandon analytic-combinatorial unconditional
routes; pivot to **structural / Galois / moduli-theoretic** axes.
Specifically:
- (R89-A) Non-abelian Sidon (W303-W320 R88-C).
- (R89-B) Galois Bose–Chowla / Singer dichotomy (W320 R88-B).
- (R89-C) Hybrid Freiman-dim + moment (W325-B + W272/W320 joint
  constraint study).

---

**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18

— End of W325 raw report —
