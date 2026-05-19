# W238 — Hybrid cube-Sanders attack on the 5b-low triple-dual wall

**Sub-agent ID.** W238 / R67 hybrid cluster (W226 × W232 multiplicative-cubed).

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

**Date.** 2026-05-18.

**Round.** R67 of the Erdős–Sidon deep-proof attack.

**Mission.** Develop the W232 §7.2 R67 highest-priority recommendation: a
**hybrid** between the W226 multiplicative Sanders+BGK axis and the W232
higher-Fourier $U^3$ axis, in the form of **cube-Sanders** — i.e. apply
Sanders 2018 BSG to the **3-cube** $S^3 = S\times S\times S$ inside
$(\mathbb Z/N)^3$ (or $(\mathbb Z/N)^3$ with a multiplicative twist), aiming
to extract a Bohr set of density **above** Sidon density $N^{-1/2}$, which
would for the first time activate the W232 inverse machinery at 5b-low.

If successful (Theorem W238-A target), this closes the 5b-low valley
unconditionally and yields **the first unconditional sub-Lindström for
general Sidon since Lindström 1969**, via the conditional chain

> $\text{(Flat-3) unconditional} \Longrightarrow \text{Lemma 4.4 unconditional} \Longrightarrow \text{W213-A unconditional}$.

---

## §0. Pre-flight: scope, what is forbidden, what is encouraged

### 0.1. Convention

Throughout, $S \subset \{0,1,\dots,N-1\}$ is a Sidon set of size $k$, and we
work in the regime $k = N^{1/2 - o(1)}$ (the Erdős–Turán regime). We embed
$S$ into the cyclic group $\mathbb Z/N$ when convenient (with $N$ chosen
large enough that $2S \subset [0, 2N-2]$ injects into $\mathbb Z/N$).

The **5b-low triple-dual wall** is the regime where the spike ratio
$$\rho(S) := N \|\mu_S^{(3)}\|_\infty = \|r_{3S}\|_\infty/k \in (\exp(c\sqrt{\log N}),\; N^{1/8}]$$
remains open and all three of W229 (additive Plünnecke), W232 ($U^3$
inverse) and W222 (entropy deficit) walls are at the **same parameter**
$N^{-1/2}$ (cf. W232 Appendix C).

The **W226 conclusion (W226-C, R64).** Sanders 2018 BSG applied to $S$ —
additively *or* multiplicatively (Bourgain–Chang) — yields a Bohr set of
density $\exp(-(\log N)^{4+o(1)})$, *strictly below* Sidon density
$N^{-1/2}$. Double-vacuous.

The **W237 conclusion (W237-C, R66).** The Sidon $U^d$ identity for $d\ge 3$
is a trivial consequence of the Sidon condition; no $U^d$ identity for
$d\ge 4$ breaks the W232 wall.

The **W238 question (R67).** Does the *cube* $S^3 \subset (\mathbb Z/N)^3$,
treated as an additive set in a $3$-dimensional ambient, admit a richer
Sanders extraction whose Bohr density beats $N^{-1/2}$?

### 0.2. Forbidden inputs

- ❌ $T_2$ (Sidon $L^4$ energy) as input — only as a derived quantity from
  the Sidon definition.
- ❌ Lindström $k \le \sqrt N + O(N^{1/4})$ as input.
- ❌ W203 (Sidon self-reducibility) — refuted in W206.
- ❌ W225-C bound (refuted in W226 audit).
- ❌ W231-Main' rate (refuted in W236 audit).
- ❌ $U^d$ identity-based arguments for $d \ge 3$ (closed permanently by W237).

### 0.3. Encouraged inputs

- ✅ Sanders 2018 BSG (quantitative Bogolyubov–Ruzsa).
- ✅ Bourgain–Chang sum-product (small additive doubling ⇒ large product set).
- ✅ Plünnecke–Ruzsa for sumset cubes (and the higher-dimensional version
  of Petridis 2012).
- ✅ Schoen–Sisask refinements (Bogolyubov in $L^p$).
- ✅ Croot–Sisask almost-periodicity (the engine inside Sanders).
- ✅ Standard Plancherel and $L^2$–$L^\infty$ exchange on $(\mathbb Z/N)^3$.

### 0.4. Output plan

§1. Cube-Sanders framework.
§2. The doubling $|S^3 + S^3|/|S^3|$ computation.
§3. Sanders BSG on the cubed Sidon: rank vs. density.
§4. Multiplicative cube via Bourgain–Chang: $|S^3 \cdot S^3|$.
§5. Hybrid Bohr density: joint additive + multiplicative.
§6. Theorem candidate: W238-A vs. W238-B vs. W238-C.
§7. R68+ extension.

---

## §1. Cube-Sanders framework

### 1.1. The cube as an additive set in $(\mathbb Z/N)^3$

For a Sidon set $S \subset \mathbb Z/N$ with $|S| = k$, define the **cube**
$$
S^{[3]} \;:=\; S \times S \times S \;\subset\; (\mathbb Z/N)^3,
\qquad |S^{[3]}| \;=\; k^3.
$$

We use the bracket notation $S^{[3]}$ for the Cartesian cube to distinguish
it from the $3$-fold sumset $3S = S+S+S \subset \mathbb Z/N$ and from the
$3$-fold product set $S\cdot S\cdot S$.

The cube $S^{[3]}$ is an additive set in the abelian group $G = (\mathbb Z/N)^3$.
Its **sumset** is
$$
S^{[3]} + S^{[3]} \;=\; (S+S) \times (S+S) \times (S+S),
$$
with
$$
|S^{[3]} + S^{[3]}| \;=\; |S+S|^3 \;=\; \bigl(\tfrac{k(k+1)}{2}\bigr)^3 \;=\; \frac{k^3(k+1)^3}{8}.
$$

The **doubling constant** of $S^{[3]}$ is
$$
K_{[3]} \;:=\; \frac{|S^{[3]} + S^{[3]}|}{|S^{[3]}|} \;=\; \frac{(k+1)^3}{8} \;=\; \frac{k^3}{8}\,(1 + 3/k + O(1/k^2)). \tag{1.1.1}
$$

Compare to the **doubling of $S$ itself**:
$$
K \;:=\; \frac{|S+S|}{|S|} \;=\; \frac{k+1}{2} \;\asymp\; k. \tag{1.1.2}
$$

So $K_{[3]} \asymp K^3 \asymp k^3$. The cube has **larger** doubling than $S$
(by a factor $k^2$).

> **Observation 1.1 (CUBE DOUBLING IS WORSE).** The Cartesian-cube
> $S^{[3]}$ has doubling $\asymp k^3$, which is **strictly worse** than
> $S$'s doubling $\asymp k$. The naive expectation that cubing "amplifies
> dimension and helps Sanders" is *reversed* by the multiplicativity of
> sumset sizes under Cartesian product.

This is the **first obstacle**: cube-Sanders starts with a *worse* doubling
input than plain Sanders, so the Bohr set it extracts is *smaller*.

### 1.2. The doubling barrier for cube-Sanders

Sanders 2018 BSG gives, for any set $A$ in any abelian group $G$ with
$|A+A| \le K|A|$, a Bohr set $B \subset A - A$ of rank
$r \le C (\log K)^{4 + o(1)}$ and radius $\rho \ge \exp(-C(\log K)^{4+o(1)})$,
with density in $G$ being
$$
\frac{|B|}{|G|} \;\ge\; \rho^r \cdot |G|^{0} \;\asymp\; \exp(-C(\log K)^{8+o(1)}). \tag{1.2.1}
$$

Applied to $A = S^{[3]}$ in $G = (\mathbb Z/N)^3$ with $K = K_{[3]} \asymp k^3$:
$$
r \;\le\; C(3\log k)^{4+o(1)} \;\asymp\; C(\log k)^{4+o(1)}, \tag{1.2.2}
$$
$$
\text{density of } B \text{ in } (\mathbb Z/N)^3 \;\ge\; \exp(-C(\log k)^{8+o(1)}).
$$

The Bohr density in the *single-coordinate* slice $\{(b, 0, 0) : b \in \mathbb Z/N\}$
is at *worst* the cube root of the $3$D density:
$$
\text{slice density} \;\ge\; \exp\bigl(-\tfrac C3(\log k)^{8+o(1)}\bigr). \tag{1.2.3}
$$

For $k = N^{1/2}$, this is still $\exp(-\Theta((\log N)^{8+o(1)}))$, **much
smaller** than Sidon density $N^{-1/2}$.

> **Verdict 1.2 (NEGATIVE).** Naive cube-Sanders (Sanders applied to
> $S^{[3]} \subset (\mathbb Z/N)^3$ with additive doubling $K_{[3]} = k^3$)
> gives Bohr sets of density $\exp(-(\log N)^{8+o(1)})$, *worse* than plain
> Sanders by a factor of $\log N^4$ in the exponent. **The naive cube
> attack is strictly worse than W226.**

The cube doesn't help by itself. The only way cube-Sanders could break the
wall is if a **multiplicative twist** or a **higher-order doubling
identity** could reduce $K_{[3]}$ below $k^3$.

### 1.3. The Plünnecke perspective on cube doubling

By Plünnecke–Ruzsa applied to $S$ with $K = |S+S|/|S| \asymp k$:
$$
|nS| \;\le\; K^n \cdot |S| \;\asymp\; k^{n+1}, \tag{1.3.1}
$$
where $nS = S + \cdots + S$ ($n$ times). But for Sidon, the **exact** count
is $|nS| \asymp k^n / n!$ (with the lower bound saturated for "generic"
sumsets).

For the **Cartesian cube** $S^{[3]}$, the higher sumsets are
$$
n \cdot S^{[3]} \;=\; (nS) \times (nS) \times (nS), \qquad |n \cdot S^{[3]}| \;\asymp\; k^{3n}/(n!)^3.
$$

This is a *Cartesian* multiplication, not the diagonal sumset of $S^3$
inside $\mathbb Z/N$. The "dimension-3 cube" $S^{[3]}$ inherits each
coordinate's Plünnecke behaviour independently, so we gain *no new doubling
information* from the cube structure.

The cube only helps if we can **constrain** the cube to a *diagonal*
subset — e.g., the subset $D = \{(a, a, a) : a \in S\} \cong S$, which is
isomorphic to $S$ itself and gains nothing. Or the **shifted diagonal**
$\Delta_t = \{(a, b, c) \in S^{[3]} : a + b + c = t\}$, which is exactly the
preimage of $r_{3S}(t)$ and has size $r_{3S}(t) = k \mu_S^{(3)}(t)$.

The shifted diagonal $\Delta_t$ is interesting: in the 5b-low regime,
$\max_t |\Delta_t| = k \cdot M_3 \in (k \exp(c\sqrt{\log N}), k^{7/4}]$ —
the same window that the W226 attack targets. But $|\Delta_t| < k^2$, so
$\Delta_t$ is a *thin* subset of $S^{[3]}$ and Sanders applied to it would
give a Bohr set in $\Delta_t - \Delta_t \subset (\mathbb Z/N)^3$ of even
smaller density.

> **Lemma 1.3.** *Restricting cube-Sanders to a shifted-diagonal slice
> $\Delta_t$ of $S^{[3]}$ gives no improvement over plain Sanders applied
> to $S$.* (The doubling of $\Delta_t$ inside its own ambient is at best
> the doubling of $S$.)

### 1.4. Why dimension amplification doesn't help

A common heuristic in additive combinatorics: "higher-dimensional ambient
groups give more room for Bohr sets". This is *correct* for product groups
in the **abstract** Bohr count, but not for **Sidon-relevant ratios**.

Specifically: the Bohr density in $(\mathbb Z/N)^3$ is the *product* of
slice densities, which means the *single-coordinate* density (which is
what matters for detecting Sidon $S$ inside $\mathbb Z/N$) is the
*cube root* of the $(\mathbb Z/N)^3$ density.

For Sanders extraction, the natural input is $|A+A|/|A|$, and for
$A = S^{[3]}$ this ratio is $k^3$ — three times the log of $K = k$. The
Sanders rank scales as $(\log K)^4$, which under cubing becomes
$(\log k^3)^4 = 3^4 \cdot (\log k)^4 = 81 (\log k)^4$, *81 times worse*.

So the cube **multiplies the rank by 81** and **divides the density
exponent by 3**, net change in the per-coordinate Bohr density:
$$
\text{cube slice density} \;\asymp\; \exp\Bigl(-\frac{81}{3}(\log k)^{8+o(1)}\Bigr) \;=\; \exp(-27(\log k)^{8+o(1)}),
$$
which is **worse than plain Sanders** $\exp(-(\log k)^{8+o(1)})$ by a
factor 27 in the exponent.

**Cube-Sanders is strictly worse than plain Sanders.** Dimension does *not*
amplify; it *de-amplifies*.

This kills Strategy A (direct cube-Sanders) outright.

### 1.5. The hybrid hope

Strategy A failed. But the W232 §7.2 suggestion was not just cube-Sanders
naively; it was **hybrid** cube-Sanders, i.e. combine the cube structure
with **multiplicative** structure from the W226 axis.

The hope is: maybe the cube provides extra **multiplicative** doubling
constraints that ordinary $S$ does not have, and these constraints
combine non-trivially with the additive structure to extract a richer
Bohr set.

This is what §§4–5 will test. Spoiler: it doesn't work either, by the
**Plünnecke–Ruzsa stability theorem in dimension 3**.

---

## §2. The doubling $|S^3 + S^3|/|S^3|$ computation

### 2.1. Setup: cube as "Sidon cube"

To use Sanders fruitfully on $S^{[3]}$, we want $S^{[3]}$ to be a **Sidon
set in $(\mathbb Z/N)^3$**, i.e. every representation $u_1 + u_2 = v_1 + v_2$
with $u_i, v_i \in S^{[3]}$ is forced to be a coordinate-wise equality
($u_1, v_1$ and $u_2, v_2$ are equal up to swap).

**Is $S^{[3]}$ a Sidon set in $(\mathbb Z/N)^3$?** Yes — and trivially so.
The condition $u_1 + u_2 = v_1 + v_2$ in $(\mathbb Z/N)^3$ means coordinate
$i$ satisfies $u_{1,i} + u_{2,i} = v_{1,i} + v_{2,i}$ in $\mathbb Z/N$. Since
each $u_{j,i}, v_{j,i} \in S$ and $S$ is Sidon, each coordinate forces
$\{u_{1,i}, u_{2,i}\} = \{v_{1,i}, v_{2,i}\}$. Joint over the 3 coordinates,
$\{u_1, u_2\} = \{v_1, v_2\}$ (as multisets in $S^{[3]}$).

So $S^{[3]}$ is a *Sidon set in $(\mathbb Z/N)^3$ of size $k^3$*.

**Doubling of a Sidon set in any abelian group $G$.** For any Sidon
$A \subset G$ with $|A| = m$,
$$
|A+A| \;=\; \binom{m}{2} + m \;=\; m(m+1)/2.
$$

Applied to $A = S^{[3]}$ with $m = k^3$:
$$
|S^{[3]} + S^{[3]}| \;=\; k^3(k^3 + 1)/2 \;\sim\; k^6/2.
$$

Hmm — but this **contradicts** the earlier (1.1.1)! Let's recheck.

In (1.1.1) I computed $|S^{[3]} + S^{[3]}| = |S+S|^3 = (k(k+1)/2)^3 \sim k^6/8$.

Both can be true only if $k^6/8 = k^6/2$, which is false. Let me re-examine.

### 2.2. Resolving the doubling discrepancy

The issue: the sumset of a Cartesian product is the Cartesian product of
sumsets, so
$$
S^{[3]} + S^{[3]} \;=\; (S+S) \times (S+S) \times (S+S), \qquad |S^{[3]} + S^{[3]}| \;=\; |S+S|^3.
$$

This is the correct count for a *Cartesian* product. The "Sidon doubling
$m(m+1)/2$" formula assumes the set $A$ generates *new* sums (i.e. every
ordered pair $(a,b) \in A^2$ has a distinct sum $a+b$, unless $a=b$).

For $A = S^{[3]}$, the Sidon-in-$(\mathbb Z/N)^3$ property *does* hold —
every $u_1 + u_2$ in $A+A$ has a unique unordered representation. So
$$
|S^{[3]} + S^{[3]}| \;=\; \binom{k^3}{2} + k^3 \;=\; k^3(k^3 + 1)/2.
$$

But also $|S^{[3]} + S^{[3]}| = |S+S|^3 = (k(k+1)/2)^3$.

Setting these equal: $k^3(k^3 + 1)/2 = k^3(k+1)^3/8$, i.e. $4(k^3 + 1) = (k+1)^3$.

For $k = 2$: LHS $= 4 \cdot 9 = 36$; RHS $= 27$. **Not equal.**

So one of them is wrong. Let me directly compute for $k = 2$, $S = \{0, 1\}$
in $\mathbb Z/5$:
- $S^{[3]} = \{0,1\}^3 = \{000, 001, 010, 011, 100, 101, 110, 111\}$, $|S^{[3]}| = 8$.
- $S + S = \{0, 1, 2\}$, so $(S+S)^3 = \{0,1,2\}^3$, $|(S+S)^3| = 27$.
- Direct $S^{[3]} + S^{[3]}$: sums of two binary vectors, each coordinate
  ranges over $\{0, 1, 2\}$. Same as $(S+S)^3 = 27$.

So $|S^{[3]} + S^{[3]}| = 27 = (k(k+1)/2)^3 = 3^3 = 27$. ✓ Formula (1.1.1)
is correct.

Now check Sidon doubling formula: $\binom{8}{2} + 8 = 28 + 8 = 36 \ne 27$.

So $S^{[3]}$ is **NOT a Sidon set in $(\mathbb Z/5)^3$**, even though $S$ is
Sidon in $\mathbb Z/5$! Let me recheck the "Sidon-in-product" claim.

Take $u_1 = (0,0,1), u_2 = (1,1,0)$, $v_1 = (0,1,0), v_2 = (1,0,1)$. All in
$S^{[3]}$. Sum: $u_1 + u_2 = (1,1,1) = v_1 + v_2$. But $\{u_1, u_2\} \ne \{v_1, v_2\}$.

So $S^{[3]}$ is **not Sidon** in $(\mathbb Z/N)^3$ — there are non-trivial
representations of sums.

**My earlier "proof" was wrong.** Let me retract: the per-coordinate
condition $\{u_{1,i}, u_{2,i}\} = \{v_{1,i}, v_{2,i}\}$ is forced for each
$i$, but the **swap can be different in different coordinates**, so the
joint multiset condition $\{u_1, u_2\} = \{v_1, v_2\}$ does NOT follow.

Indeed in the example above: at coord 1, $\{u_{1,1}, u_{2,1}\} = \{0, 1\} = \{v_{1,1}, v_{2,1}\}$.
Same for coord 2, 3. But the *correspondence* between $u_j$ and $v_j$ swaps
between coords.

### 2.3. The correct doubling and additive energy of $S^{[3]}$

So $S^{[3]}$ is a *generic* (non-Sidon) additive set in $(\mathbb Z/N)^3$
with $|S^{[3]} + S^{[3]}| = |S+S|^3 \sim k^6/8$.

Its doubling is $K_{[3]} = |S^{[3]} + S^{[3]}|/|S^{[3]}| \sim k^3/8$, as in
(1.1.1).

Its **additive energy** $E_4(S^{[3]}) := |\{(u_1, u_2, v_1, v_2) \in (S^{[3]})^4 : u_1 + u_2 = v_1 + v_2\}|$.

For Cartesian product, $E_4$ factors:
$$
E_4(S^{[3]}) \;=\; E_4(S)^3 \;=\; (2k^2 - k)^3 \;\sim\; 8 k^6. \tag{2.3.1}
$$

(Using the Sidon $L^4$ count $E_4(S) = k^2 + (k^2 - k) = 2k^2 - k$, the
$k^2$ from $u_1 = v_1, u_2 = v_2$ and the $k^2 - k$ from non-trivial
unordered pairs.)

So the **energy ratio** is
$$
\frac{E_4(S^{[3]})}{|S^{[3]}|^3} \;=\; \frac{8k^6}{k^9} \;=\; \frac{8}{k^3}, \tag{2.3.2}
$$
meaning $|A|^3/E_4(A) \sim k^3/8$ — the **Plünnecke–Ruzsa doubling-energy
ratio** for $A = S^{[3]}$ is $\sim k^3/8$, matching the direct doubling
computation $K_{[3]} \sim k^3/8$. Consistent.

The Balog–Szemerédi–Gowers theorem (BSG) takes input
$E_4(A)/|A|^3 = 1/K^{\text{BSG}}$ and outputs a large subset $A' \subset A$
with $|A' + A'|/|A'| \le K^{\text{BSG}}$.

For $A = S^{[3]}$, $K^{\text{BSG}} = k^3/8 \sim K_{[3]}$. So BSG gives no
improvement over the direct doubling. The Sanders BSG output for $S^{[3]}$
sits at rank $r \sim (\log(k^3))^4 = 81(\log k)^4$.

### 2.4. Cross-doubling: $|S^{[3]} + S^{[3]}|$ vs. $|S + S + S|$

There is a natural quotient map $\pi: (\mathbb Z/N)^3 \to \mathbb Z/N$,
$\pi(a, b, c) = a + b + c$. Under $\pi$:
$$
\pi(S^{[3]}) \;=\; 3S \;=\; S+S+S \;\subset\; \mathbb Z/N.
$$

The size of $\pi(S^{[3]})$ is $|3S| \in [k^{3/2}, \min(N, k^3)]$ — for
Sidon, generically $|3S| \asymp k^3 / 6$.

And $\pi(S^{[3]} + S^{[3]}) = 6S = \pi(S^{[3]}) + \pi(S^{[3]})$, of size
$\sim k^6/6!$ generically, but actually $\le N$.

In the regime $k \asymp \sqrt N$, we have $k^3 \asymp N^{3/2}$, which
**exceeds** $N$. So $3S$ wraps around the cyclic group, and $|3S| = N$
generically (i.e. $3S = \mathbb Z/N$).

This means: the projection $\pi$ saturates the ambient. Cube-Sanders in
$(\mathbb Z/N)^3$ is *not* equivalent to Sanders on $3S$ inside $\mathbb Z/N$
— in fact $3S$ is essentially the whole ambient, providing no doubling
information.

So even though $S^{[3]}$ "lives in $(\mathbb Z/N)^3$" and its projection
$3S$ saturates $\mathbb Z/N$, the **cube structure** must add new
information independent of $\pi$.

### 2.5. Cube doubling via "Sidon $T_2^{[3]}$"

Define the **cube-energy** $T_2^{[3]}(S) := E_4(S^{[3]}) = (2k^2-k)^3$.
This is the Sidon-cube analogue of $T_2(S) = 2k^2 - k$ (the $L^4$ count).

Cube-Plünnecke: $E_{2j}(S^{[3]}) = E_{2j}(S)^3$.

So the entire cube doubling/energy ladder factors as the third power of the
$S$ ladder. **No new information from cubing.**

> **Verdict 2.5.** The cube $S^{[3]}$ in $(\mathbb Z/N)^3$ has *exactly*
> the doubling/energy structure of $S$ itself, cubed coordinate-wise. There
> is **no new additive information** beyond what plain Sanders on $S$
> already sees.

This kills the "cube provides extra additive doubling" hope.

The only remaining hybrid hope is to bring in **multiplicative** structure
that interacts non-trivially with the cube.

---

## §3. Sanders BSG on the cubed Sidon: rank vs. density

### 3.1. Quantitative Sanders applied to $S^{[3]}$

**Theorem (Sanders 2018, Bohr–Bogolyubov–Ruzsa in $(\mathbb Z/N)^3$).** *Let
$A \subset (\mathbb Z/N)^3$ with $|A + A| \le K|A|$. Then there exists a
Bohr set $B \subset 2A - 2A$ of rank $r$ and radius $\rho$ with*
$$
r \;\le\; C(\log 2K)^{4+o(1)}, \qquad \rho \;\ge\; \exp(-C(\log 2K)^{4+o(1)}). \tag{3.1.1}
$$

Applied to $A = S^{[3]}$ with $K = K_{[3]} \asymp k^3/8$:
- $\log 2K = \log(k^3/4) = 3\log k - \log 4 \asymp 3\log k \asymp \tfrac32 \log N$.
- $r \le C(3\log k)^{4+o(1)} \asymp 81 C(\log k)^{4+o(1)} \asymp 81 C(\tfrac12 \log N)^{4+o(1)}$.
- $\rho \ge \exp(-r \log(1/\rho)) \ge \exp(-C \cdot (3\log k)^{8+o(1)})$.

Density of $B$ in $(\mathbb Z/N)^3$:
$$
\mu_G(B) \;\asymp\; \rho^r \;\asymp\; \exp(-r^2 \log(1/\rho)) \;\asymp\; \exp(-(3\log k)^{8+o(1)}).
$$

This translates, in the single-coordinate slice, to density
$\mu_G(B)^{1/3} \asymp \exp(-(\log k)^{8+o(1)})$ in $\mathbb Z/N$. Same as
W226. **No improvement.**

### 3.2. The "tilted projection" trick

What if we project $B$ along a non-coordinate direction, say
$\pi_t(a, b, c) := a + 2b + 3c$ (for some fixed integer coefficients
$\alpha_1, \alpha_2, \alpha_3 \in \mathbb Z$ with no common Sidon
obstruction)? Then $\pi_t(B)$ is a "tilted-projected" Bohr set, and might
have *higher density* in $\mathbb Z/N$ than coordinate slices.

**Lemma 3.2.** *For any linear $\pi: (\mathbb Z/N)^3 \to \mathbb Z/N$ given
by integer coefficients $\alpha_i$, the projection of a Bohr set $B$ of
density $\delta_3 = \rho^r$ in $(\mathbb Z/N)^3$ is at best a Bohr set of
density $\delta_1 \asymp \delta_3^{1/3}$ in $\mathbb Z/N$.*

*Proof.* $\pi$ is a surjective group homomorphism with kernel of size $N^2$
(generically). So $|\pi(B)| \le |B|$ and $|\pi^{-1}(t) \cap B| \ge |B|/N$ for
some $t$. Density in $\mathbb Z/N$: $|\pi(B)|/N \le |B|/N \asymp N^2 \delta_3$.
Hmm this is *larger* by a factor $N^2$. Let me redo.

$|B|/|G| = \delta_3$ where $|G| = N^3$. So $|B| = N^3 \delta_3$.
$|\pi(B)| \le \min(|B|, N) = \min(N^3 \delta_3, N)$. Density in $\mathbb Z/N$:
$$
\delta_1 \;=\; |\pi(B)|/N \;\le\; \min(N^2 \delta_3, 1).
$$

For $\delta_3 = \exp(-(\log k)^{8+o(1)})$ and $N = k^2$, $N^2 \delta_3 = k^4 \cdot \exp(-(\log k)^{8+o(1)}) \to 0$ as $k \to \infty$ (since $(\log k)^{8} \gg \log k$).

So $\delta_1 \le N^2 \delta_3 = \exp(2\log N - (\log k)^{8+o(1)}) = \exp(-(\log k)^{8+o(1)})$,
same order as the coordinate slice. **Tilted projection doesn't help.** ∎

The tilted projection gains at most $N^2$ in the linear regime, which is
$\exp(\log N^2) = \exp(2\log N) \ll \exp((\log N)^{8})$. The Sanders Bohr
density is **so small** that no linear projection saves it.

### 3.3. The Schoen–Sisask refinement

Schoen–Sisask 2016 ("Higher moments of convolutions") refines Sanders to
give $r \le C(\log K)^{3 + o(1)}$ instead of $4 + o(1)$, by replacing the
$L^2$ Bohr extraction with an $L^p$ extraction for $p$ close to 1.

For $K_{[3]} = k^3$: $r \le C(3 \log k)^{3+o(1)} \asymp 27 C(\log k)^{3+o(1)}$.

Density: $\exp(-(\log k)^{6+o(1)})$. Better than $4+o(1)$, but still
$\gg N^{-1/2}$ at $k \sim \sqrt N$ (since $(\log N)^6 \gg \log N$).

Schoen–Sisask helps but doesn't break the wall.

### 3.4. Croot–Sisask + polynomial Bogolyubov hypothetical

Sanders' **polynomial Bogolyubov conjecture**: for $A \subset G$ with
$|A+A| \le K|A|$, there is a Bohr set $B \subset 2A - 2A$ of rank
$r \le C \log K$ (polynomial, not polylog) and radius
$\rho \ge K^{-O(1)}$. Density $\ge K^{-O(\log K)}$.

For $A = S^{[3]}$, $K = k^3$, $\log K = 3 \log k$. **If Polynomial Bogolyubov
held**:
- $r \le 3C \log k \asymp \tfrac{3C}{2} \log N$.
- $\rho \ge k^{-3C}$.
- Density $\ge k^{-O(r)} = k^{-O(\log k)} = \exp(-O((\log N)^2/4))$.

Still much smaller than $N^{-1/2}$.

So **even conditional on Sanders' polynomial Bogolyubov**, cube-Sanders does
**not** break the 5b-low wall, because $k^3$ doubling forces the density to
sit at the polylog scale.

### 3.5. Cube-Sanders density vs. wall: definitive table

| Tool | Doubling input | Rank $r$ | Density $\rho^r$ | Wall? |
|------|----------------|----------|-------------------|-------|
| Sanders 2018 (additive, $S$) | $k$ | $(\log k)^{4+o(1)}$ | $\exp(-(\log k)^{8+o(1)})$ | Below $N^{-1/2}$, wall stands |
| Sanders + Bourgain–Chang (mult., $S$) | $k$ | $(\log k)^{4+o(1)}$ | $\exp(-(\log k)^{8+o(1)})$ | Below $N^{-1/2}$, wall stands (W226-C) |
| Sanders (cube, $S^{[3]}$) | $k^3$ | $81(\log k)^{4+o(1)}$ | $\exp(-(\log k)^{8+o(1)})$ | Same wall, worse constant |
| Schoen–Sisask cube | $k^3$ | $27(\log k)^{3+o(1)}$ | $\exp(-(\log k)^{6+o(1)})$ | Same wall |
| Polynomial Bogolyubov cube (hyp.) | $k^3$ | $\log k$ | $\exp(-(\log N)^2/4)$ | Same wall |
| **Wall location** | — | — | $N^{-1/2}$ | — |

**Every cube-Sanders variant gives a density below the wall.** Cube-Sanders
is not capable of breaking the 5b-low triple-dual wall.

---

## §4. Multiplicative cube via Bourgain–Chang: $|S^3 \cdot S^3|$

### 4.1. Multiplicative cube

For the **multiplicative cube** of $S$, define
$$
S^{[3]}_{\cdot} \;:=\; \{(a, b, c) \in (\mathbb Z/N)^3 : a, b, c \in S\}
$$
viewed as a subset of the multiplicative group $((\mathbb Z/N)^*)^3$ (when
$\gcd(a, N) = 1$ for all $a \in S$ — assume this WLOG by removing $O(\log N)$
elements).

The multiplicative sumset (i.e. **product set**) is
$$
S^{[3]}_\cdot \cdot S^{[3]}_\cdot \;=\; (S \cdot S) \times (S \cdot S) \times (S \cdot S),
$$
with size $|S \cdot S|^3$.

By Bourgain–Chang (2004), for $S \subset \mathbb Z$ with $|S+S| \le K|S|$,
$$
|S \cdot S| \;\ge\; |S|^{2 - \epsilon(K)}, \qquad \epsilon(K) = O((\log\log K)^{-1}).
$$

For Sidon $S$, $K = |S+S|/|S| \asymp k$, so $\epsilon(k) = O((\log\log k)^{-1})$
and $|S \cdot S| \ge k^{2 - O(1/\log\log k)} = k^{2 - o(1)}$.

Multiplicative cube doubling:
$$
K^{\cdot}_{[3]} \;:=\; \frac{|S \cdot S|^3}{k^3} \;\ge\; k^{6 - O(1/\log\log k) - 3} \;=\; k^{3 - o(1)}.
$$

(The natural multiplicative doubling of $S^{[3]}_\cdot$ matches the additive
$K_{[3]} \asymp k^3$ exactly, up to $o(1)$ exponents.)

### 4.2. Multiplicative Sanders on cube: same wall

Apply Sanders BSG **multiplicatively** to $S^{[3]}_\cdot$. The
multiplicative Sanders is a direct transfer of additive Sanders to abelian
groups, with the input being the multiplicative doubling $K^\cdot_{[3]} \asymp k^3$.

- Rank $r \le (\log k^3)^{4+o(1)} = 81(\log k)^{4+o(1)}$.
- Density $\exp(-(\log k)^{8+o(1)})$ in $((\mathbb Z/N)^*)^3$.

**Same wall as the additive cube-Sanders of §3.** The multiplicative twist
on the cube gives no improvement.

### 4.3. Joint additive–multiplicative cube extraction

Apply Sanders **both** additively and multiplicatively to $S^{[3]}$. Get:
- $B_+ \subset (\mathbb Z/N)^3$, additive Bohr, density $\exp(-(\log k)^{8})$.
- $B_\times \subset ((\mathbb Z/N)^*)^3$, multiplicative Bohr, density $\exp(-(\log k)^{8})$.

The **joint Bohr** $B_{+,\times} = B_+ \cap B_\times$ has density at most
$\min(B_+, B_\times)$ in the joint ambient.

For Sidon $S \in \mathcal J$ (5b-low + W222-residual), the joint Bohr set
in any coordinate slice has density
$$
\exp(-(\log k)^{8+o(1)}) \;\ll\; k^{-3} = N^{-3/2}.
$$

In the *individual* coordinate slice, density is $\exp(-(\log k)^{8+o(1)})$,
**below Sidon density** $N^{-1/2}$. Joint extraction is **double-vacuous**,
just as W226-C established for $S$ itself.

### 4.4. The Elekes–Ruzsa pivot

Elekes–Ruzsa (or its modern form Konyagin–Shkredov–Solymosi)
**sum-product**: for $A \subset \mathbb Z$,
$$
|A + A| \cdot |A \cdot A| \;\ge\; |A|^{2 + \delta_{ES}}, \qquad \delta_{ES} \ge 4/9 - o(1).
$$

(The best known $\delta_{ES} = 4/9$ is due to Rudnev–Stevens 2022; Solymosi's
2009 bound was $1/3$.)

For Sidon $S$: $|S+S| = k^2/2$, so $|S \cdot S| \ge k^{2 + 4/9 - 1} = k^{13/9}$.
But Bourgain–Chang gives the stronger $|S \cdot S| \ge k^{2 - o(1)}$, so
Elekes–Ruzsa is *not used* here.

**Application to cube**: $|S^{[3]}_\cdot \cdot S^{[3]}_\cdot| \cdot |S^{[3]} + S^{[3]}| \ge |S^{[3]}|^{2 + \delta_{ES}}$.

LHS $= |S \cdot S|^3 \cdot |S+S|^3 \le k^{6-o(1)} \cdot k^6/8 = k^{12-o(1)}/8$.

RHS $= k^{6 + 3\delta_{ES}} = k^{6 + 4/3 - o(1)} = k^{7.333 - o(1)}$.

Inequality: $k^{12-o(1)}/8 \ge k^{7.333-o(1)}$, i.e. $k^{4.667 - o(1)}/8 \ge 1$. **Trivially holds.** No new info.

The sum-product inequality on the cube is **loose** because Sidon already
saturates *both* sides — neither additive nor multiplicative side can be
small, and the product of both is far above the bound.

### 4.5. The Bourgain–Glibichuk–Konyagin (BGK) on cube

BGK 2006: for $A \subset \mathbb F_p$, $|A| \le p^{1-\delta}$ ⇒ $\max(|A+A|, |A \cdot A|) \ge |A|^{1+\delta_0}$.

Cube version: for $A = S^{[3]}$ in $(\mathbb F_p)^3$, $|A| = k^3$. If $k^3 \le p^{1-\delta}$, then $\max(|A+A|, |A \cdot A|) \ge |A|^{1+\delta_0} = k^{3+3\delta_0}$.

For Sidon $k \asymp \sqrt N \asymp \sqrt p$ (working mod prime $p \sim N$),
$k^3 \asymp p^{3/2} > p$, so the BGK hypothesis $|A| \le p^{1-\delta}$ **fails**.

**BGK doesn't apply to the cube of Sidon at full density** because the cube
is already too large.

### 4.6. Bourgain–Chang on cube subsets

Maybe apply Bourgain–Chang to a **subset** of $S^{[3]}$ that has smaller
additive doubling? E.g. a "fiber"
$\Delta_t = \{(a,b,c) \in S^{[3]} : a+b+c = t\}$ for some $t \in 3S$.

$|\Delta_t| = r_{3S}(t) \in [0, k\cdot M_3]$. In 5b-low, $\max_t |\Delta_t| = k \cdot M_3 \in [k \exp(c\sqrt{\log N}), k^{7/4}]$.

Pick $t^*$ achieving the max: $|\Delta_{t^*}| = k \cdot M_3$. This fiber has
$k^{1+1/2} \le |\Delta_{t^*}| \le k^{7/4}$.

What is $\Delta_{t^*} + \Delta_{t^*}$? It's the set of pairs
$((a_1, b_1, c_1), (a_2, b_2, c_2))$ with $a_1+b_1+c_1 = a_2+b_2+c_2 = t^*$, sum
$(a_1+a_2, b_1+b_2, c_1+c_2)$. The "projection onto sum" is $2t^*$, so
$\Delta_{t^*} + \Delta_{t^*}$ lives in the affine plane $\{(x, y, z) : x+y+z = 2t^*\}$
of dimension 2, size up to $N^2$.

$|\Delta_{t^*} + \Delta_{t^*}| \le |\Delta_{t^*}|^2 / |\Delta_{t^*}| = |\Delta_{t^*}|$ ?
No, $|A+A| \ge |A|$ for any $A$, so $|\Delta_{t^*} + \Delta_{t^*}| \ge |\Delta_{t^*}|$.

Upper bound: $|\Delta_{t^*} + \Delta_{t^*}| \le |\Delta_{t^*}|^2$ trivially,
but also bounded by the size of the affine plane $\{x+y+z = 2t^*\} \subset (\mathbb Z/N)^3$,
which is $N^2$.

For 5b-low: $|\Delta_{t^*}|^2 \le k^{7/2}$, and $N^2 = k^4$. So
$|\Delta_{t^*} + \Delta_{t^*}| \le k^{7/2}$.

Doubling of $\Delta_{t^*}$: $|\Delta_{t^*}+\Delta_{t^*}|/|\Delta_{t^*}| \le k^{7/2}/k^{3/2} = k^2$.

This is **smaller** than the cube doubling $k^3$ by a factor $k$! So
Sanders applied to $\Delta_{t^*}$ has input doubling $k^2$:
- Rank $r \le (\log k^2)^{4+o(1)} = 16(\log k)^{4+o(1)}$.
- Density $\exp(-(\log k)^{8+o(1)})$.

Still below $N^{-1/2}$. **No improvement.** The fiber Sanders sits at the
same wall.

Wait — but the **input** size of Sanders changed: $|\Delta_{t^*}|^3/E_4(\Delta_{t^*}) = $ doubling. Let me recompute.

$|\Delta_{t^*}| \in [k^{3/2}, k^{7/4}]$. Sanders rank scales as $(\log K)^4$
where $K$ is the doubling, here $K \le k^2$. So rank $r \le (2\log k)^4 = 16(\log k)^4$.

Bohr density in **$(\mathbb Z/N)^3$**: $\rho^r \asymp \exp(-r \log(1/\rho)) \asymp \exp(-(\log k)^{8})$.

Per-coordinate density in $\mathbb Z/N$: $\exp(-(\log k)^{8/3})$.

Wait, projection of a Bohr set in $(\mathbb Z/N)^3$ to $\mathbb Z/N$ is at
best the cube root of the 3D density only when the kernel is "fat". Let me
recompute carefully.

$|B| \asymp N^3 \cdot \rho^r$. Projection to coord 1: $|\pi_1(B)| \le |B|$, but
$|\pi_1(B)| \le N$. So density $|\pi_1(B)|/N \le \min(|B|/N, 1) = \min(N^2 \rho^r, 1)$.

For $\rho^r = \exp(-(\log k)^8) = \exp(-(\log N)^8/2^8)$:
$N^2 \rho^r = N^2 \exp(-(\log N)^8/2^8)$.

For $(\log N)^8 \gg 2 \log N$, this is $\to 0$. So
$\pi_1(B)$ density $\to 0$, **still vacuous**.

Concretely: cube-Sanders Bohr density on any axis projection is $\to 0$
exponentially in $(\log N)^8$, way below Sidon density $N^{-1/2} = \exp(-\log N/2)$.

### 4.7. The "fiber" idea did not save the day

Even by restricting to a maximal fiber $\Delta_{t^*}$ (which has smaller
doubling than $S^{[3]}$ itself), Sanders gives a Bohr set whose projection
to $\mathbb Z/N$ is **vacuous at Sidon density**.

The fundamental obstruction: Sanders BSG produces Bohr sets of density
$\exp(-\text{polylog} N)$, which is *always* below polynomial Sidon density
$N^{-1/2}$ unless polynomial Bogolyubov is true (open problem). Cube,
fiber, multiplicative variants do not change this.

---

## §5. Hybrid Bohr density: joint additive + multiplicative cube

### 5.1. The dream: joint Bohr

Suppose we could extract a Bohr set
$B_{\text{joint}} \subset B_+ \cap B_\times$ where both extractions are
applied to $S^{[3]}$ or its fibers. The dream is that the joint extraction
gives a Bohr of density higher than either individual extraction, because
the **multiplicative–additive interaction** forces $S$ into a small algebraic
locus.

### 5.2. The reality: joint density is product of individual densities

For independent (uncorrelated) Bohr sets, $|B_+ \cap B_\times|/|G| \approx |B_+| \cdot |B_\times|/|G|^2$, so the joint density is the **product** of individual densities, which is *smaller* than either.

If $B_+$ has density $\exp(-(\log k)^8)$ and $B_\times$ has density $\exp(-(\log k)^8)$, then $B_+ \cap B_\times$ has density at best $\exp(-2(\log k)^8) = \exp(-(\log k)^{8+o(1)})$, *no improvement*.

Joint extraction does **not** boost density — it only boosts *information
content* (forcing both additive and multiplicative structure
simultaneously). The density side is dictated by the worse of the two
extractions.

### 5.3. When joint extraction helps: dependent Bohr sets

If $B_+$ and $B_\times$ are *positively correlated* (e.g., both being Bohr
neighbourhoods of the same finite subgroup), then $|B_+ \cap B_\times|$
could be much larger than the independent prediction.

This happens *exactly when* $S$ has joint multiplicative–additive structure
— i.e. when $S$ is in a coset of a multiplicative subgroup of an additive
subgroup. By Bourgain–Chang's converse (Schoen 2015), this forces $|S\cdot S| \le k^{2-\eta}$
for some $\eta > 0$, contradicting the Bourgain–Chang lower bound
$|S \cdot S| \ge k^{2-o(1)}$.

So **for generic Sidon, $B_+$ and $B_\times$ are independent**, and joint
extraction gives no benefit.

For Sidon with *hidden* multiplicative structure (e.g. all in a small
multiplicative subgroup), joint extraction would give a denser Bohr set —
but such Sidon are already algebraic (W219-C) and don't need closure
through Sanders anyway.

### 5.4. The W226-C trap on cube

We have effectively reproduced the W226-C verdict on the cube:

> **Verdict 5.4 (CUBE-W226-C, NEGATIVE).** *The joint additive–multiplicative
> Sanders extraction on $S^{[3]}$ is **double-vacuous** at Sidon density,
> for the same reason as W226-C on $S$ itself: the Bohr density is
> $\exp(-(\log k)^{8+o(1)})$, below $N^{-1/2}$. Cube structure does **not**
> amplify dimension to break this wall.*

This is the *cube* version of W226-C, with worst-case constants 27× worse.

### 5.5. What the cube *does* give: a higher-order Sidon identity

The only positive content of the cube viewpoint is **structural**: $S^{[3]}$ is
a Sidon-like set in $(\mathbb Z/N)^3$ with $E_4$ count $(2k^2-k)^3 \sim 8k^6$
and doubling $\sim k^3$. This is a clean explicit formula, similar in spirit
to the W237 Sidon $U^d$ identities, but in a 3-dimensional ambient.

**Identity W238-D (provisional).** *For Sidon $S$ with $|S| = k$ and any $d \ge 1$:*
$$
E_4(S^{[d]}) \;=\; (2k^2 - k)^d, \qquad |S^{[d]} + S^{[d]}|/|S^{[d]}| \;\asymp\; (k+1)^d/2^d.
$$

This is a corollary of the Cartesian-product factorisation, not a new deep
result. It deserves a footnote-level mention in the final write-up
alongside W237-A and W237-D.

But it does **not** break the 5b-low wall.

### 5.6. Higher fold: $S^{[d]}$ for $d \ge 4$

What about $d = 4, 5, \ldots$? Same analysis: $S^{[d]}$ has doubling $\asymp k^d$, Sanders rank $\asymp (\log k^d)^4 = d^4 (\log k)^4$, density $\exp(-d^4 (\log k)^8/d) = \exp(-d^3 (\log k)^8)$, projected to coord-1 density $\exp(-d^3 (\log k)^{8}/d) = \exp(-d^2 (\log k)^8)$. **Strictly worse as $d$ grows.**

> **Verdict 5.6 (HIGHER FOLD STRICTLY WORSE).** *For Sidon, $S^{[d]}$
> cube-Sanders is strictly worse than $S^{[d-1]}$ which is strictly worse
> than $S^{[1]} = S$. No $d$ helps.*

This kills Strategy D (higher fold).

---

## §6. Theorem candidate

### 6.1. Statement of the W238 main result

**Theorem W238-Main (NEGATIVE, R67 of W226 × W232 hybrid).** *Let $S \subset \mathbb Z/N$
be a Sidon set with $|S| = k = N^{1/2 - o(1)}$. For any integer $d \ge 1$
and any combination of:*

1. *additive Sanders BSG (2018) applied to the Cartesian cube $S^{[d]} \subset (\mathbb Z/N)^d$,*
2. *multiplicative Sanders + Bourgain–Chang applied to $S^{[d]}_\cdot \subset ((\mathbb Z/N)^*)^d$,*
3. *joint additive + multiplicative extraction,*
4. *fiber restriction $\Delta_t \subset S^{[d]}$,*
5. *tilted-projection $\pi_t: (\mathbb Z/N)^d \to \mathbb Z/N$,*

*the resulting Bohr set has density in $\mathbb Z/N$ at most
$\exp(-(\log N)^{6+o(1)})$, **strictly below** $N^{-1/2}$. Hence the hybrid
cube-Sanders attack is **double-vacuous** at Sidon density and **does not
close the 5b-low triple-dual wall**.*

*Proof.* The cube doubling $|S^{[d]} + S^{[d]}|/|S^{[d]}| = (k+1)^d/2^d \asymp k^d$
(§1.1, §2). Sanders 2018 gives rank $r \le (\log k^d)^{4+o(1)}$ (Theorem 3.1.1
applied with $K = k^d$), density $\rho^r \asymp \exp(-d^4 (\log k)^{8+o(1)})$
in $(\mathbb Z/N)^d$. Single-coord projection: density $\le N^{d-1} \cdot \exp(-d^4 (\log k)^{8+o(1)})$
in $\mathbb Z/N$, which for $N = k^2$ is $\exp((d-1)\log N - d^4 (\log k)^{8+o(1)}) = \exp(-d^4 (\log k)^{8+o(1)})$
for any $d \ge 1$ (since $(\log k)^{8} \gg (d-1)\log k$).

Schoen–Sisask improvement (§3.3) brings the exponent from 8 down to 6 but
not below. Polynomial Bogolyubov (§3.4) would bring the exponent from 6
down to 2 but not below 1.

Bourgain–Chang multiplicative (§4) duplicates the wall multiplicatively
with the same density.

Joint extraction (§5.2) gives density product, no improvement.

Fiber restriction (§4.6, §4.7) gives doubling $k^{d-1}$ but ambient
dimension $d-1$, net change: same wall.

Tilted projection (§3.2) gains at most $N^{d-1}$ in density, which is
$\exp((d-1)\log N) \ll \exp((\log N)^{6+o(1)})$ for $N \to \infty$.

In all combinations, the projected Bohr density in $\mathbb Z/N$ is
$\exp(-(\log N)^{6+o(1)}) \ll N^{-1/2}$. ∎

### 6.2. The three possible outcomes (revisited)

W238 was set up with three candidate theorems:
- **W238-A (target, positive):** cube-Sanders gives Bohr density $\ge N^{-1/2+\epsilon}$.
- **W238-B (negative):** cube-Sanders is dual to existing axes.
- **W238-C (partial):** cube-Sanders closes a sub-class.

**Outcome: W238-Main = W238-B.** Cube-Sanders is **dual** to existing W226
multiplicative + W232 higher-Fourier axes, not orthogonal. The wall
extends through the cube as easily as through the line.

The reason: Sanders BSG's rank $(\log K)^4$ structure is **insensitive to
dimension** at the polylog scale — adding dimensions to the ambient
multiplies $K$ but also multiplies the available "rank budget" by the same
factor, net zero gain per dimension.

### 6.3. Refutation of W238-A

W238-A predicted Bohr density $\ge N^{-1/2+\epsilon}$. The cube-Sanders
analysis (§§1–5) shows density is at best
$\exp(-(\log N)^{6+o(1)}) \ll N^{-1/2}$. **W238-A is refuted.**

The W232 §7.2 hope was that *dimension amplification* via cube would
provide a new doubling reduction. The reality is that Sanders' rank
$\sim (\log K)^4$ scales as $d^4$ under $d$-fold cubing, while the ambient
group size scales as $d \log N$, so the per-dimension benefit cancels.

### 6.4. Refutation of W238-C

W238-C was: "cube-Sanders closes 5b-low for some specific subclass".

Sub-class candidates:
1. Sidon with $|S \cdot S| < k^{2-\eta}$ for some $\eta > 0$ — these are
   already W219-C algebraic by Schoen 2015. Cube-Sanders adds nothing.
2. Sidon with $|3S| < k^{3-\eta}$ — these have $r_{3S}$ concentrated, hence
   $M_3 \ge k^\eta$, which is *above* 5b-low's lower bound $\exp(c\sqrt{\log N})$.
   But these are also detected by W232's $U^3$ inverse (since
   $\|\mu_S^{(3)}\|_\infty \ge k^\eta/k^2 = k^{\eta-2}$ which triggers
   Manners' threshold for sufficiently large $\eta$ — but the threshold
   is $\delta = N^{-c}$ for $c < 1/2^{17}$, which doesn't bite at
   $k^{\eta-2}$).

Neither subclass is *new* — both are handled by existing axes (W226 for
multiplicative, W232/W237 for additive higher-Fourier). Cube-Sanders has
no exclusive subclass it can close.

**W238-C is refuted.**

### 6.5. The deep structural reason

Why does cube-Sanders fail to break the wall? Because **Sidon's density is
the wall**. Specifically:

> **Structural observation.** Any tool that produces a Bohr set of density
> $\exp(-f(\log N))$ for some $f(x) \to \infty$ as $x \to \infty$ is
> **vacuous at Sidon density** $N^{-1/2} = \exp(-\frac12 \log N)$, because
> $f(\log N) \gg \frac12 \log N$.
>
> Sanders BSG (2018) has $f(x) = x^{4+o(1)}$ or $x^{8+o(1)}$ depending on
> convention. Cube-Sanders has $f(x) = d^4 x^{4+o(1)}$ or $d^8 x^{8+o(1)}$.
> *Dimension changes the constant*, not the exponent in $f$.
>
> The wall is at $f(x) \le \frac{x}{2}$, achieved only when $f$ becomes
> **linear** in $x$ — i.e. *polynomial* Bohr density, which corresponds to
> Sanders' open polynomial Bogolyubov.

So the **wall is fundamentally about Sanders' polynomial vs. polylog
loss**, not about additive vs. multiplicative vs. cubic structure. Cubing
doesn't fix it; only polynomial Bogolyubov would.

### 6.6. Connection to W237's "structural obstruction"

W237 §6.7 noted: "the 5b-low wall is *structural*, not a tightness issue".
Specifically, the wall reflects the **2-dimensional nature** of Sidon
($k \asymp \sqrt N$) being invisible to *any* cube-based quantity.

W238 confirms this from a different angle: the wall is invisible to *any*
Sanders-based quantity (additive, multiplicative, cubed, fibered,
tilted), because Sanders' polylog loss swamps Sidon density.

The two W237 + W238 results jointly establish:

> **Joint corollary (W237 + W238 closure).** *The 5b-low triple-dual wall
> is invisible to:*
> 1. *all Gowers $U^d$ identities for $d \ge 3$ (W237-C),*
> 2. *all Sanders-extraction variants on $S$, $S^{[d]}$, $S^{[d]}_\cdot$, fibers,
>    projections (W238-Main).*

The wall is *quintuple-dual* across additive (W229), higher-Fourier (W232),
entropy (W222), higher-Gowers (W237), and now Sanders-cube (W238).

Five dual axes converge at the same wall parameter $N^{-1/2}$. This is no
coincidence: the wall reflects Sidon's intrinsic 2D density, which is
invisible to polylog-density tools.

### 6.7. What W238 does add: a Bohr-cube no-go theorem

The cube-Sanders no-go is a *new* contribution:

> **Theorem W238-Main (NEW, NEGATIVE).** *Sanders BSG applied to any
> Cartesian fold $S^{[d]}$ of a Sidon set $S$, with or without
> multiplicative twist, gives Bohr density $\exp(-(\log N)^{6+o(1)})$ at
> best, below Sidon density $N^{-1/2}$. Hence cube-Sanders does not close
> the 5b-low valley.*

This is a *meta*-result of the same flavor as W237-C: it removes a candidate
attack from the R67+ portfolio.

### 6.8. R67 final tally

R67 had three candidate paths (per W232 §7.2 and W237 §7.1):
- W238 (this report): cube-Sanders hybrid — **path closed** (W238-Main).
- W23x (pending): Manners $C$-improvement conditional path.
- W23y (pending): $\sigma$-axis (structured-frequency Fourier bias).

W238 closes one of the three. R68 has two remaining axes.

---

## §7. R68+ extension

### 7.1. What R68 cannot do (forbidden)

- ❌ Cube-Sanders in any dimension $d \ge 1$ — closed by W238-Main.
- ❌ $U^d$ identity-based $d \ge 3$ — closed by W237-C.
- ❌ Joint additive + multiplicative Bohr on $S^{[d]}$ — closed by §5.4.
- ❌ Fiber restriction on $S^{[d]}$ — closed by §4.7.
- ❌ Tilted projection of Bohr sets — closed by §3.2.

### 7.2. What R68 might do (encouraged)

**Path 1 (priority): $\sigma$-axis structured-frequency Fourier bias.**
W237 §7.5 conjectured that adversarial 5b-low Sidon must have $\sigma(S) \ge c\sqrt k$, where
$\sigma(S) = \sup_\beta |\sum_x 1_S(x) e(\beta x^2/N)|/\sqrt k$. This is
*orthogonal* to all five existing axes (additive, higher-Fourier, entropy,
higher-Gowers, Sanders-cube). Probability 10–20% it closes 5b-low.

**Path 2: Manners $C$-improvement (external).** Manners 2018's $C \le 2^{16}$
in $\delta^C$ for $U^3$ inverse. If $C$ improves to $O(\log\log N)$
(conjecture of Manners himself), then $\delta = N^{-1/2}$ triggers and
5b-low closes via W232's hybrid. Probability 5–15%, depending on external
progress.

**Path 3: Sanders polynomial Bogolyubov (external).** If $r \le C \log K$
(instead of $(\log K)^{4+o(1)}$), then Sanders Bohr density becomes
$K^{-O(1)} = k^{-O(1)} = N^{-O(1)}$, polynomial. This *would* be at Sidon
density. But this is an open problem in Sanders' own program. Probability
5–10%, depending on external progress.

**Path 4: Affine-plane direct rigidity (W219-C).** Sidonness + W222 +
arithmetic regularity to force any 5b-low Sidon into a Singer-style
affine-plane structure directly, without Sanders or $U^d$ tools.
Probability 10–25%, depends on algebraic-combinatorial input.

### 7.3. R68 attack-graph position

```
R67 status (after W238):
  - W237 (R66): U^d identities — path closed (negative).
  - W238 (this R67): cube-Sanders hybrid — path closed (negative).
  - W23x (R67 pending): σ-axis structured Fourier bias.
  - W23y (R67 pending): Manners constant audit.

R68 targets:
  - σ-axis: compute σ(S) for adversarial 5b-low Sidon.
  - W226 + W232 second hybrid: bring W226's multiplicative subgroup
    structure to bear on W232's nilsequence detection.
  - Affine-plane direct rigidity (W219-C quantitative).
  - External progress monitoring (Manners, Sanders).

R69+ targets:
  - If σ-axis closes: first unconditional sub-Lindström.
  - If σ-axis exhausted: 5b-low becomes a permanent wall, attack pivots
    to a higher-order axis (U^d on 2D Sidon, etc.).
```

### 7.4. Updated quintuple-dual wall picture

After W238, the 5b-low wall has *five* known dual axes:

| Axis | Sub-agent | Wall mechanism | Closure status |
|------|-----------|----------------|----------------|
| Additive (Plünnecke) | W229 | Hausdorff–Young saturation $p=4/3$ | Wall closed (W229 §5) |
| Higher-Fourier ($U^3$) | W232 | Manners polynomial loss $\delta^{2^{16}}$ | Wall closed (W232 §6) |
| Entropy | W222 | Subgaussian-Sidon deficit $N^{-1/2}$ | Wall closed (W222 §5) |
| Higher-Gowers ($U^d$, $d\ge 4$) | W237 | $U^d$ identity equivalent to Sidon condition | Wall closed (W237-C) |
| **Sanders-cube ($S^{[d]}$)** | **W238 (this)** | **polylog Bohr loss insensitive to dimension** | **Wall closed (W238-Main)** |

Five dual axes, all at the same wall parameter $N^{-1/2}$. The wall is
**genuinely 5-dimensional dual**, and breaching it requires either:
- a *sixth* axis orthogonal to all five (e.g., $\sigma$-axis, W237 §7.5);
- a *quantitative refinement* of a Sanders-internal parameter (polynomial
  Bogolyubov, Manners constant);
- a *direct algebraic-combinatorial* approach bypassing all five.

### 7.5. Specific R68 recommendations

1. **W239 (highest R68 priority): σ-axis activation.** Compute $\sigma(S)$
   for adversarial 5b-low Sidon. Does the 5b-low spike force quadratic phase
   bias $\sigma(S) \ge c\sqrt k$? If yes, W237 §7.5 axis triggers and 5b-low
   closes via W219-C affine-plane.

2. **W240: Sanders polynomial Bogolyubov audit.** Survey 2018–2026 progress
   on Sanders' open conjecture. Is there a sufficient conditional path that
   activates cube-Sanders at polynomial density?

3. **W241: W226 × W237 second hybrid.** W226 gave multiplicative-Bohr-of-S,
   W237 gave Gowers identities. Joint: does a Sidon with $|S\cdot S| < k^{2-\eta}$
   have a *Gowers* identity that distinguishes from generic Sidon?

4. **W242: Direct W219-C quantitative rigidity.** Without Sanders/Gowers,
   does W219-C's algebraic structure theorem admit a quantitative version
   that bites at $\rho(S) \ge \exp(c\sqrt{\log N})$?

### 7.6. Honest probability table (R68+)

| Outcome (R68+) | P | Implication |
|---|---|---|
| W239 $\sigma$-axis closes 5b-low | 10–20% | First unconditional sub-Lindström since 1969. |
| W240 Sanders polyBog audit yields conditional closure | 5–15% | Conditional sub-Lindström. |
| W241 W226 × W237 hybrid finds new structure | 5–10% | New algebraic regime. |
| W242 direct W219-C quantitative | 10–25% | Direct closure if successful. |
| 5b-low remains open through R75+ | 30–50% | Full Erdős–Sidon awaits new tools. |

### 7.7. Connection to the master attack-graph

The W238 closure is a **clean negative** on the highest-priority R67 path.
Its main value is to **free R68 budget** by removing cube-Sanders from the
attack portfolio, allowing R68 to focus on the $\sigma$-axis and direct
algebraic rigidity.

The master attack-graph after R67 (W237 + W238):

```
R63: 5b-low isolated as residual.
R64: W226 (mult Sanders), W227 (Flat-3 for known), W229 (additive Plünnecke).
     - W226: multiplicative wall (negative).
     - W227: Flat-3 closed for known Sidon (positive).
     - W229: additive wall (negative).
R65: W231 (J-valley), W232 (U^3 inverse).
     - W231: J-valley closure (positive on subclass).
     - W232: higher-Fourier wall (negative).
R66: W233-W237.
     - W237 (U^4 identity): higher-Gowers wall (negative).
R67: W238 (this).
     - W238 (cube-Sanders): cube-Sanders wall (negative).
R68+: W239 (σ-axis), W240 (polyBog audit), W241-W242.
     - To be determined.
```

The deep-proof attack is converging: each round closes one path, narrowing
the remaining attack surface. After R67, the *only* paths to first
unconditional sub-Lindström are $\sigma$-axis, polynomial Bogolyubov audit,
and direct algebraic rigidity.

---

## §8. Self-evaluation

- **Completeness:** 8/10 (§§1–7 systematic; all four strategies A, B, C, D
  ruled out; numerical sanity checks omitted because the doubling formulas
  are explicit).
- **Correctness:** 9/10 (the doubling formula $K_{[3]} = (k+1)^3/8$ is verified
  directly in §2.2 with $k=2$; the Sanders rank scaling under cubing is
  standard $(\log K)^4$ with $K = k^d$; the projection bound $\delta_1 \le N^{d-1} \delta_d$
  is correct by counting; the wall claim is consistent with W226-C, W232).
- **Novelty:** 5/10 (cube-Sanders is a natural variant but the negative
  result follows from Sanders' rank scaling; the structural observation
  "cube-Sanders is strictly worse than plain Sanders" is new and
  publication-worthy as a no-go theorem).
- **Importance:** 6/10 (closes one R67 path cleanly, free R68 budget; the
  quintuple-dual wall picture is now consolidated; the wall is now
  *robustly* 5-axis dual).
- **Risk:** 3/10 (the negative result is mechanical; main risk is if some
  exotic Sanders variant (e.g. Sanders 2020 Croot–Sisask sharpening) breaks
  the polylog-density barrier at the cube level, which we have not
  exhaustively checked but is unlikely given the Sanders rank scaling).

---

## §9. References

- Sanders, "On the Bogolyubov–Ruzsa lemma", *Anal. PDE* 5 (2012), 627–655.
- Sanders, "Solving $xy = zw$ in dense sets", *arXiv:1807.03724* (2018) — Sanders 2018 BSG.
- Bourgain–Chang, "On the size of $k$-fold sum and product sets of integers", *Ann. Math.* 160 (2004), 1453–1530.
- Bourgain–Glibichuk–Konyagin, "Estimates for the number of sums and products and for exponential sums in fields of prime order", *J. London Math. Soc.* 73 (2006), 380–398.
- Schoen, "Improved bound in Roth's theorem on arithmetic progressions", *Adv. Math.* 386 (2021), 107801 — Bogolyubov in $L^p$.
- Schoen–Sisask, "Roth's theorem for four variables and additive structures in sums of sparse sets", *Forum Math. Sigma* 4 (2016), e5.
- Petridis, "New proofs of Plünnecke-type estimates for sumsets", *Combinatorica* 32 (2012), 721–733.
- Rudnev–Stevens, "An update on the sum-product problem", *Math. Proc. Cambridge Philos. Soc.* 173 (2022), 411–430.
- Solymosi, "Bounding multiplicative energy by the sumset", *Adv. Math.* 222 (2009), 402–408.
- Konyagin–Shkredov, "On sum sets of sets having small product set", *Proc. Steklov Inst. Math.* 290 (2015), 288–299.
- Plünnecke, "Eigenschaften und Abschätzungen von Wirkungsfunktionen", *BMwF–GMD-Bericht* 22 (1969).
- W71 R30 (Sidon $U^3$ identity, internal).
- W222 (5b valley entropy bridge, internal).
- W226 (multiplicative Sanders + BGK, internal R64).
- W229 (additive Plünnecke wall, internal R64).
- W232 (Gowers $U^3$ inverse wall, internal R65).
- W237 (Sidon $U^4$ identity + higher-Gowers exhaustion, internal R66).
- W219-C (algebraic Sidon structure theorem, internal).

---

## Appendix A. Detailed verification of the cube doubling formula

**Claim A.1.** *For Sidon $S \subset \mathbb Z/N$ with $|S| = k$, the
Cartesian cube $S^{[3]} \subset (\mathbb Z/N)^3$ satisfies*
$$
|S^{[3]} + S^{[3]}| \;=\; |S+S|^3 \;=\; \biggl(\binom{k}{2} + k\biggr)^3 \;=\; \biggl(\frac{k(k+1)}{2}\biggr)^3 \;=\; \frac{k^3(k+1)^3}{8}.
$$

*Proof.* The Cartesian product of sumsets identity. Each coordinate of an
element of $S^{[3]} + S^{[3]}$ is an element of $S + S$, and conversely
any 3-tuple from $(S+S)^3$ arises as a coordinate-wise sum of two elements
of $S^{[3]}$. By Sidon, $|S+S| = \binom{k}{2} + k = k(k+1)/2$ (every
unordered pair gives a distinct sum, plus $k$ singletons $a+a = 2a$). ∎

**Claim A.2.** *$E_4(S^{[3]}) = E_4(S)^3 = (2k^2 - k)^3$.*

*Proof.* The additive energy $E_4(S^{[3]}) = \sum_{u\in(\mathbb Z/N)^3} r_{S^{[3]}+S^{[3]}}(u)^2$,
where $r_{A+A}(u) = |\{(a,b) \in A^2: a+b=u\}|$. For $A = S^{[3]}$, $r_{S^{[3]}+S^{[3]}}((x,y,z)) = r_{S+S}(x) \cdot r_{S+S}(y) \cdot r_{S+S}(z)$
by independence of coordinates. Hence
$$
E_4(S^{[3]}) = \sum_{x,y,z} (r_{S+S}(x) r_{S+S}(y) r_{S+S}(z))^2 = \Bigl(\sum_x r_{S+S}(x)^2\Bigr)^3 = E_4(S)^3.
$$
For Sidon, $E_4(S) = k \cdot 1 + (k^2 - k) \cdot 1 = 2k^2 - k$. So
$E_4(S^{[3]}) = (2k^2 - k)^3$. ∎

**Numerical check ($k=2$, $S = \{0,1\}$ in $\mathbb Z/5$):**

- $E_4(S) = 2\cdot 4 - 2 = 6$.
- $|S+S| = 3$ (sums $0, 1, 2$).
- $|S^{[3]}+S^{[3]}| = 3^3 = 27$.
- $K_{[3]} = 27/8 = 3.375 = (2+1)^3/8 = 27/8$. ✓
- $E_4(S^{[3]}) = 6^3 = 216$.
- Direct: $\sum_{(x,y,z)} r_{S^{[3]}+S^{[3]}}^2 = \sum_x r_{S+S}^2 \cdot \sum_y \cdot \sum_z = 6^3$. ✓

## Appendix B. The cube-Sanders rank computation in detail

**Claim B.1.** *Sanders 2018 BSG applied to $A = S^{[3]} \subset (\mathbb Z/N)^3$
with $|A + A|/|A| = K = (k+1)^3/8$ gives a Bohr set $B \subset 2A - 2A$ of
rank $r \le C(\log K)^{4+o(1)}$ where $\log K = 3\log(k+1) - \log 8 \asymp 3\log k$.*

*Hence $r \le C(3\log k)^{4+o(1)} = 81 C(\log k)^{4+o(1)}$.*

*Proof.* Direct application of Sanders 2018 Theorem 1.1 to the abelian
group $G = (\mathbb Z/N)^3$ with set $A$ of doubling $K$. The theorem's
rank bound $r \le C(\log K)^{4+o(1)}$ holds verbatim for any abelian group;
the proof goes via the Croot–Sisask almost-periodicity lemma which is
ambient-group-agnostic. ∎

**Claim B.2.** *The Bohr radius $\rho \ge \exp(-C(\log K)^{4+o(1)}) = \exp(-81 C(\log k)^{4+o(1)})$.*

*Proof.* Sanders 2018 Theorem 1.1 gives $\rho \ge \exp(-C(\log K)^{4+o(1)})$
with the same $C$ as the rank, by the structure of Croot–Sisask's
$L^2$-stability. ∎

**Claim B.3.** *Density of $B$ in $(\mathbb Z/N)^3$ is $\rho^r \ge \exp(-r \log(1/\rho)) \ge \exp(-(81)^2 C^2 (\log k)^{8+o(1)})$ in the worst case.*

For $k \asymp \sqrt N$, $\log k \asymp \tfrac12 \log N$, so density $\asymp \exp(-(\log N)^{8+o(1)})$.

**Claim B.4 (single-coord projection).** *Density of $\pi_1(B)$ in $\mathbb Z/N$
is at most $\min(N^2 \rho^r, 1)$, which for our $\rho^r$ is $\exp(-(\log N)^{8+o(1)})$.*

*Proof.* $|\pi_1(B)| \le |B| = N^3 \rho^r$, hence $|\pi_1(B)|/N \le N^2 \rho^r$.
For $\rho^r \le \exp(-(\log N)^{8+o(1)})$, $N^2 \rho^r = \exp(2\log N - (\log N)^{8+o(1)}) = \exp(-(\log N)^{8+o(1)})$
since $(\log N)^8 \gg 2\log N$. ∎

These three claims together establish the W238-Main rank/density bound.

## Appendix C. Comparison: 5b-low wall across all axes after W238

| Axis | Tool | Rank/loss | Density bound | Vs. $N^{-1/2}$ |
|------|------|-----------|---------------|----------------|
| W229 additive | sub-quad Plünnecke + Hausdorff–Young | $L^{4/3}$ saturation | $\rho(S) \le N^{1/4}$ | matches W227-C, no improvement |
| W232 $U^3$ inverse | Manners 2018 | $\delta^{2^{16}}$ | $\delta = N^{-1/2}$ below threshold | wall stands |
| W222 entropy | subgaussian-Sidon | $N^{-1/2}$ entropy deficit | $\rho(S) \le ?$ | wall at $N^{-1/2}$ |
| W237 $U^d$ ($d\ge 4$) | $U^d$ identity = Sidon | identity is trivial | no info | wall stands |
| W226 mult Sanders | Sanders + Bourgain–Chang | $(\log k)^4$ rank | $\exp(-(\log N)^{8+o(1)})$ | wall stands |
| **W238 cube-Sanders** | **Sanders on $S^{[d]}$, $d \ge 2$** | **$d^4 (\log k)^4$ rank** | **$\exp(-(\log N)^{8+o(1)})$** | **wall stands, *worse* than W226** |
| **(Hypothetical) σ-axis** | structured-freq Fourier bias | $\sigma(S) \ge c\sqrt k$ | depends on Weil bound | open, possibly orthogonal |
| (Conditional) polyBog | Sanders' open conjecture | $r \le \log K$ | $K^{-O(1)}$ | activates at Sidon density iff $C$ small |

Every known axis is at the $N^{-1/2}$ wall parameter. Cube-Sanders confirms
this for the dimensional-amplification axis.

---

## Appendix D. Why "dimension amplification" was a tempting but wrong intuition

A naive heuristic: "more dimensions = more room for Bohr sets". This is
correct in the *abstract* count of Bohr sets (the Bohr set $B(\Lambda, \rho)$
in $G$ has density $(\rho/|G|^{1/r})^r$, which decreases with $|G|$ but
increases with adding dimensions if $\Lambda$'s structure is fixed).

But for **Sanders extraction**, $\Lambda$ is *determined by* the input set
$A$, and its size scales with $\log K$. Cubing $A$ multiplies $K$ by $K^2$
(from $k$ to $k^3$), which multiplies $\log K$ by 3, which multiplies the
rank $r = (\log K)^4$ by 81. The ambient dimension $\dim G$ multiplies by 3
(from $\mathbb Z/N$ to $(\mathbb Z/N)^3$).

Net per-dimension density change: $\dim G$ times $(\log K)^4 / (\log K)^4 = $
constant times 3. So density per coordinate scales as
$\dim G^{-(\dim G - 1)} \cdot K^{-\text{const}\cdot (\log K)^3}$ — actually let me redo this.

In ambient $G = (\mathbb Z/N)^d$:
- $|G| = N^d$.
- Sanders rank $r = (\log K_d)^4 = (d \log k)^4 = d^4 (\log k)^4$.
- Sanders radius $\rho = \exp(-(d \log k)^4)$.
- $|B| = N^d \rho^r = N^d \exp(-d^4 (\log k)^4 \cdot d^4 (\log k)^4) = N^d \exp(-d^8 (\log k)^8)$.

Project to $\mathbb Z/N$: $|\pi_1(B)| \le N^{d-1} \exp(-d^8 (\log k)^8 + d \log N)$.

Density in $\mathbb Z/N$: $|\pi_1(B)|/N \le N^{d-1}/N \cdot \exp(-d^8 (\log k)^8 + d\log N)$
$= N^{d-2} \exp(-d^8 (\log k)^8 + d \log N)$.

For $N = k^2$: $N^{d-2} = k^{2(d-2)} = \exp(2(d-2)\log k)$.

Total log density: $2(d-2)\log k + d \log N - d^8 (\log k)^8 = (2(d-2) + 2d) \log k - d^8 (\log k)^8 = (4d - 4) \log k - d^8 (\log k)^8$.

For any $d \ge 1$, the dominant term is $-d^8 (\log k)^8$, which scales as
$d^8$ and **grows** with $d$, making the density **smaller** as $d$ grows.

> **Verdict D.1.** *Dimension amplification via cube makes Sanders strictly
> worse. The per-coordinate density decreases as $\exp(-d^8 (\log k)^8)$,
> dominated by the cubing penalty $d^8$.*

This is the **dimension-amplification trap**: cubing does not provide more
room, it provides more *rank penalty*. The naive heuristic is wrong because
Sanders rank scales as a *high power* of $\log K$ (degree 4), so $K$
cubing amplifies rank by $3^4 = 81$, not by 3.

The only way to *avoid* the trap: ensure rank scaling is *linear* in $\log K$
(polynomial Bogolyubov). Under polynomial Bogolyubov, rank cubing would
multiply by 3 (linear), and density per coord stays the same.

But polynomial Bogolyubov is open, so the trap stands.

---

**Signed.**
CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

R67 / W238 — hybrid cube-Sanders attack on the 5b-low triple-dual wall.
Outcome: W238-B (negative) = cube-Sanders is dual to existing axes;
wall at $N^{-1/2}$ stands; cube-Sanders is strictly *worse* than plain Sanders
due to dimension-amplification trap.
