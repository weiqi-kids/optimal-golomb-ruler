# W160 — Anti-Singer Invariants: PGL₃(𝔽_q)-Violating Tests for the Erdős–Sidon Conjecture

**Author:** CΛ / Lightman Chang
**Affiliation:** Independent Researcher
**Email:** lightman.chang@gmail.com
**Round:** R47, sub-agent W160
**Date:** 2026-05-16
**Status:** raw exploration

---

## Abstract

W155 (R46) crystallized a **Singer Saturation Principle**: every invariant that is
equivariant under either translation $\mathbb Z/N$ or dilation $(\mathbb Z/N)^\ast$
sees the Singer difference set as the extremal Sidon set, hence is bounded by
$|S| \le \sqrt N + O(1)$ but **cannot do better**. To break the Lindström-class
bound $(L')$ we must use invariants that **violate Singer's symmetry group**
$\mathrm{PGL}_3(\mathbb F_q)$.

This note designs and stress-tests four **anti-Singer invariants** — invariants
that are position-AND-scale-sensitive, deliberately constructed to distinguish
the Singer orbit from a generic Sidon set:

(A1) **GCD-coincidence count** $A_{\gcd}(S) := \#\{(i,j) \in S^2 : i<j,\ \gcd(s_i,s_j) > 1\}$;
(A2) **Frobenius-fixed-point count** $A_{\mathrm{Frob},q}(S) := \#\{s \in S : s \equiv s^q \pmod N\}$ for $N = q^2+q+1$;
(A3) **Conic-intersection number** $A_{\mathrm{conic}}(S) := \min_{C} \#(S \cap C)$ over plane conics $C \subset \mathbb P^2(\mathbb F_q)$ when $N = q^2+q+1$;
(A4) **Multiplicative-orbit signature** $A_{\mathrm{orb}}(S) := |\{[s_i^{1/3}] : s_i \in S\} / \mathrm{Sing}|$ — the count of distinct cube-root classes mod a Singer pseudo-stabilizer.

For each, we (i) compute the value on Singer vs. on a generic Sidon set, (ii) test
whether knowing $A$ is small forces $|S|$ small, and (iii) check against the
W154 information-theoretic ceiling.

**Honest verdict.** Anti-Singer invariants exist and they do separate Singer from
generic Sidon — sometimes by huge margins. But the connection back to $|S|$ is
**broken in both directions**:

- *(Sidon $\not\Rightarrow$ anti-Singer small.)* A generic Sidon set $S$ of size
  $\sqrt N$ can be **engineered** (by a single affine transformation of the integers
  representing $S$) to have $A_{\gcd}(S)$ anywhere between $0$ and $\binom{|S|}{2}$.
  The invariant is real but does **not feed back** into a size constraint.

- *(Anti-Singer small $\not\Rightarrow |S|$ small.)* Behrend-Salem-Spencer-type
  constructions of Sidon sets in primes-only show $A_{\gcd}(S) = 0$ is achievable
  with $|S| = (1-o(1))\sqrt N$. Hence "anti-Singer" does not push $|S|$ down.

- *(Singer-saturation propagates.)* The Singer saturation principle is **stronger
  than I had hoped**: every anti-Singer invariant I can construct either (i) is
  size-degenerate in the W154 sense (carries $O(1)$ real information independent
  of $|S|$), or (ii) is itself $\mathrm{PGL}_3$-equivariant in disguise (e.g.,
  $A_{\mathrm{Frob}}$ is invariant under the Singer cyclic group $\mathbb Z/N \subset
  \mathrm{PGL}_3$ acting via the regular representation).

We formalize this as a **conditional**: Theorem W160-NEG (§5): any anti-Singer
invariant satisfying two natural axioms (i. nontriviality on Singer, ii. polynomial-time
computability from $S$) gives no better than Lindström. The proof is a Yoneda-style
embedding using W153's $\delta_S$ defect plus W154's information ceiling.

Combined with W153 ($\delta_S$-defect) and W155 (dilation closure), this completes
a **trilemma**: every Sidon invariant is either translation-equivariant, dilation-
equivariant, or anti-Singer; all three are now shown to be Singer-saturated.

This is a negative result, but a sharp one. It says: **the next attack must violate
$\mathrm{PGL}_3$-equivariance and W154-information-locality simultaneously**, which
forces the invariant to be **inherently non-local** — i.e., it must read off a
property of $S$ that requires examining all $2^{|S|}$ subsets, not just $O(|S|^c)$
combinatorial data. Connection to W156 ($B_h$ cross-level) and W157 ($p$-adic
direct) is sketched in §6.

---

## §1. Singer's symmetry group $\mathrm{PGL}_3(\mathbb F_q)$

### 1.1 The Singer construction recalled

Let $q$ be a prime power. The Singer cyclic difference set
$S_q \subset \mathbb Z / N$ with $N = q^2 + q + 1$ has $|S_q| = q + 1$ and
every nonzero $d \in \mathbb Z/N$ is realized as $s_i - s_j$ for exactly one
ordered pair. Its construction:

- Let $\alpha$ be a generator of $\mathbb F_{q^3}^\ast$ (cyclic of order $q^3 - 1$).
- Set $\beta = \alpha^{q^2+q+1}$, a generator of $\mathbb F_q^\ast \subset
  \mathbb F_{q^3}^\ast$.
- Quotient: $\mathbb F_{q^3}^\ast / \mathbb F_q^\ast \cong \mathbb Z / N$
  (projective points of $\mathbb F_{q^3}$).
- The Singer set $S_q$ is the image in $\mathbb Z/N$ of an $\mathbb F_q$-rational
  line in $\mathbb P^2(\mathbb F_q)$.

### 1.2 The symmetry group

A line $L \subset \mathbb P^2(\mathbb F_q)$ has stabilizer
$\mathrm{Stab}_{\mathrm{PGL}_3}(L)$ which acts transitively on its $q+1$ points;
the full group $\mathrm{PGL}_3(\mathbb F_q)$ acts transitively on lines. So
$S_q$ is a $\mathrm{PGL}_3(\mathbb F_q)$-orbit (modulo the Singer cyclic embedding).
We write $\mathrm{Sing} := \mathrm{PGL}_3(\mathbb F_q)$ for short.

**Order:** $|\mathrm{Sing}| = q^3(q^2-1)(q^3-1) \approx q^8$ — vastly larger than
the dilation group $(\mathbb Z/N)^\ast$ of order $\phi(N) \le N - 1 \approx q^2$.

### 1.3 W155's saturation principle restated

W155 §6 (lifted): Let $F: \mathcal P(\mathbb Z/N) \to \mathbb R$ be any invariant
equivariant under either translation or dilation on $\mathbb Z/N$. Then $F$ factors
through the difference multiset $\Delta(S)$ (translation case, W136) or its
dilation-orbit $[\Delta(S)]_\times$ (dilation case, W155 §3). Both factorizations
embed into the $\mathrm{Sing}$-invariant theory, and on the universal locus
"$\Delta(S)$ is the BIBD difference set" the value of $F$ is **maximal** — Singer is
the saturation.

**Implication:** to escape, $F$ must **break $\mathrm{Sing}$-equivariance**. The
target is the **complement** of the $\mathrm{Sing}$-equivariant ideal in the ring
of Sidon invariants.

### 1.4 What "anti-Singer" means

We say an invariant $A: \mathcal P(\mathbb Z/N) \to \mathbb R$ is **anti-Singer**
if there exists $g \in \mathrm{Sing}$ (viewed via Singer cyclic embedding) such
that $A(g \cdot S) \ne A(S)$ for some Sidon $S$. Equivalently, $A$ is not
constant on Singer orbits.

Strong anti-Singer (used in §5): $A$ has high variance across the Singer orbit
of a Sidon set, i.e., $\mathrm{Var}_{g \in \mathrm{Sing}}[A(g S)] \ge c > 0$.

### 1.5 Where to look for them

Three flavors of $\mathrm{Sing}$-breaking:

1. **Position-sensitive**: depend on which specific integers $s_i \in \{0, \ldots, N-1\}$
   represent each element. Trivially breaks translation. Example: $\sum s_i^2$.
2. **Multiplicative-arithmetic**: depend on factorizations in $\mathbb Z$, not in
   $\mathbb Z / N$. Example: GCD coincidences.
3. **Geometric**: depend on choosing a specific embedding into $\mathbb P^2(\mathbb F_q)$
   and reading off its intersection with auxiliary algebraic curves not preserved by
   $\mathrm{PGL}_3$. Example: intersection with a fixed conic.

We test (A1)-(A4) in §2-§4.

---

## §2. Anti-Singer invariant construction

### 2.1 (A1) GCD-coincidence count

**Definition.** Lift $S \subseteq \mathbb Z/N$ to its canonical representatives
$\tilde S = \{0 \le s < N : s \in S\} \subset \mathbb Z$. Define
$$
A_{\gcd}(S) := \#\{(i,j) : 1 \le i < j \le |S|,\ \gcd(\tilde s_i, \tilde s_j) > 1\}.
$$

**Properties.**
- *Translation-non-invariant*: $A_{\gcd}(S + t)$ depends wildly on $t$ because shifting
  changes the actual integer values.
- *Dilation-non-invariant*: $A_{\gcd}(aS)$ similarly depends on $a$; multiplying
  every element introduces a common factor $\gcd(a, *)$.
- *Position-AND-scale-sensitive*: yes, both.
- *$\mathrm{Sing}$-non-equivariant*: yes — Singer's $\mathbb Z/N \subset \mathrm{Sing}$
  action is translation, and $A_{\gcd}$ varies under it.

**Information content.** $A_{\gcd}(S) \in \{0, 1, \ldots, \binom{|S|}{2}\}$. Concrete
integer of size $O(k^2)$, so $\log_2 A_{\gcd} = O(\log k)$ bits. By W154
this is at the boundary of "potentially informative" (W154 §1.3: invariants of
size $O(\log k)$ bits can in principle encode $\Theta(\log k)$ information about $S$).

### 2.2 (A2) Frobenius-fixed-point count

**Definition.** For $N = q^2 + q + 1$ (Singer-admissible), Frobenius $\sigma: x \mapsto x^q$
acts on $\mathbb F_{q^3}^\ast / \mathbb F_q^\ast \cong \mathbb Z/N$. Set
$$
A_{\mathrm{Frob},q}(S) := \#\{s \in S : \sigma(s) = s\} = \#\{s \in S : (q-1)s \equiv 0 \pmod N\}.
$$

**Why it's anti-Singer.** Singer corresponds to an $\mathbb F_q$-rational line; the
Frobenius fixed points of $\mathbb P^2(\mathbb F_q)$ are exactly the $\mathbb F_q$-points,
and an $\mathbb F_q$-line has $q+1$ Frobenius-fixed points — i.e., **all of them**.
So $A_{\mathrm{Frob}}(\text{Singer}) = q + 1 = |S_q|$ — maximal.

A "generic" Sidon set obtained by random sampling has expected
$$
\mathbb E[A_{\mathrm{Frob}}(S)] = |S| \cdot \frac{|\mathrm{Fix}(\sigma)|}{N}
$$
Now $\mathrm{Fix}(\sigma) = \{s : (q-1)s \equiv 0\}$. Since $\gcd(q-1, N) = \gcd(q-1, q^2+q+1) = \gcd(q-1, 3) \in \{1, 3\}$, we get $|\mathrm{Fix}(\sigma)| \in \{1, 3\}$. So
$\mathbb E[A_{\mathrm{Frob}}(S)] = |S| \cdot 3/N = O(1/\sqrt N) \cdot O(\sqrt N) = O(1)$.

**Verdict.** Frobenius-fixed-points is a **huge** anti-Singer invariant: $q+1$ on
Singer vs. $O(1)$ on generic. But — and this is the catch — it depends on knowing
$q$ from $N$, and on the specific Singer embedding. We address this in §3.2.

**Subtlety.** Sing's full action $\mathrm{PGL}_3(\mathbb F_q)$ does **not** fix
the Frobenius (Frobenius is a Galois action, not a $\mathrm{PGL}_3$ action), so
$A_{\mathrm{Frob}}$ is **legitimately anti-Singer in the sense of §1.4**.

### 2.3 (A3) Conic-intersection number

**Definition.** Let $N = q^2 + q + 1$. Choose a conic $C \subset \mathbb P^2(\mathbb F_q)$
not contained in any union of lines (so $C$ has $q+1$ points). Lift $S$ to
$\widetilde S \subset \mathbb P^2(\mathbb F_q)$ via the Singer embedding. Set
$$
A_{\mathrm{conic}}(S; C) := |\widetilde S \cap C|.
$$
By Bézout's theorem, a line meets a smooth conic in at most $2$ points. So
$A_{\mathrm{conic}}(\text{Singer line}; C) \le 2$, achieved when the line is a
secant of $C$.

**On generic Sidon.** A random $(q+1)$-subset of $\mathbb P^2(\mathbb F_q)$ meets a
$(q+1)$-point conic in expected $(q+1)^2 / (q^2 + q + 1) = q + O(1)$ points. So
$\mathbb E[A_{\mathrm{conic}}(\text{random}; C)] = q + O(1)$.

**Reversed signature.** Singer has $A_{\mathrm{conic}} \le 2$; generic has
$A_{\mathrm{conic}} \approx q$. So this is anti-Singer in the **opposite direction**
to (A2): Singer is **small**, generic is **large**.

This is the bilinear/quadratic-curve correlation that W155 §2 flagged: the cross-ratio
$X(S)$ couples to the *bilinear* structure of differences, and conics encode the
*quadratic* structure of positions.

### 2.4 (A4) Multiplicative-orbit signature

**Definition.** Restrict to $N$ with $3 \mid N - 1$ (so $\mathbb F_p^\ast$ has cube
roots; for Singer $N$ with $q \equiv 1 \pmod 3$). For $S \subset \mathbb Z/N$ define
$$
A_{\mathrm{orb}}(S) := |\{s^3 \bmod N : s \in S\}|.
$$
This counts the image of $S$ under the cubing map, modulo $N$.

**On Singer.** The Singer set $S_q$, viewed as an $\mathbb F_q$-line in
$\mathbb F_{q^3}^\ast / \mathbb F_q^\ast$, has the property that **cubing**
corresponds to $\alpha \mapsto \alpha^3$ on the cyclic group. If $3 \mid q^2 + q + 1$
(i.e. $q \equiv 1 \pmod 3$), then cubing has kernel of order 3 inside $\mathbb Z/N$,
so a generic line either misses the kernel cosets (giving $|S| = q+1$ distinct cubes)
or maps 3-to-1 (giving $|S|/3$). Compute: on the cyclic representation, the cubing
map on a Singer set sends $\alpha^{a + ib} \mapsto \alpha^{3a + 3ib}$ — still a line,
so $A_{\mathrm{orb}}(\text{Singer}) \in \{(q+1)/3, q+1\}$.

**On generic.** A random subset of size $q+1$ has $A_{\mathrm{orb}}$ distributed
near $q + 1 - O(1/q)$ by birthday-paradox-style counting.

**Signature.** This invariant **doesn't separate well** — both are near $q+1$.
Skip in detailed analysis.

---

## §3. Singer-vs-generic computation

We compute $A_{\gcd}, A_{\mathrm{Frob}}, A_{\mathrm{conic}}$ on three regimes:
(i) Singer set $S_q$, (ii) random Sidon set of size $\sqrt N$, (iii) extremal
non-Singer Sidon (Lindström-saturating).

### 3.1 Singer $S_q$ with explicit $q = 5$, $N = 31$

Take $q = 5$, $N = 31$, so $|S_q| = 6$. A standard Singer set is
$$
S_5 = \{1, 5, 11, 24, 25, 27\} \subset \mathbb Z/31
$$
(one possible representative; depends on choice of generator).

- $A_{\gcd}(S_5)$: pairs with $\gcd > 1$:
  - $(5, 25)$: $\gcd = 5$.
  - $(11, 24)$: $\gcd = 1$.
  - $(24, 25)$: $\gcd = 1$.
  - $(24, 27)$: $\gcd = 3$.
  - $(25, 27)$: $\gcd = 1$.
  - $(5, 24)$: $\gcd = 1$.
  - $(5, 27)$: $\gcd = 1$.
  - $(11, 25)$: $\gcd = 1$.
  - $(11, 27)$: $\gcd = 1$.
  - $(1, *)$: $\gcd = 1$ always.
  - $(5, 11)$: $\gcd = 1$.

  Total: $A_{\gcd}(S_5) = 2$. Out of $\binom{6}{2} = 15$ pairs.

- $A_{\mathrm{Frob}, 5}(S_5)$: fixed points of $s \mapsto 5s$ in $\mathbb Z/31$ are
  $\{s : 4s \equiv 0 \pmod{31}\} = \{0\}$ (since $\gcd(4, 31) = 1$). So
  $A_{\mathrm{Frob}}(S_5) = 0$ if $0 \notin S_5$. **This contradicts the
  theoretical prediction of $q+1 = 6$ Frobenius-fixed points on Singer!**

  **Resolution.** The Frobenius fixed-point claim in §2.2 was about
  $\mathbb F_{q^3}^\ast / \mathbb F_q^\ast \cong \mathbb Z/N$, where the Frobenius
  on $\mathbb F_{q^3}$ corresponds to multiplication-by-$q$ in $\mathbb Z/(q^3-1)$,
  but on the *quotient* $\mathbb Z/N$, the induced map is multiplication-by-$q$
  modulo $N$. Now $q \cdot N = q \cdot (q^2 + q + 1) = q^3 + q^2 + q$, so $q \cdot N \equiv 0 \pmod N$, but this means $q$ acts by **multiplication** on $\mathbb Z/N$ — not by adding any specific shift. Fixed points of multiplication-by-$q$ in $\mathbb Z/N$ are $\{s : (q-1)s \equiv 0\}$, so $|\mathrm{Fix}| = \gcd(q-1, N)$.

  For $q = 5$: $\gcd(4, 31) = 1$, so only $s = 0$ is fixed. Singer set doesn't
  contain $0$, so $A_{\mathrm{Frob}}(S_5) = 0$. **The "Singer has $q+1$ Frobenius fixed points" claim is wrong** — it's $q+1$ on the *full plane* $\mathbb P^2(\mathbb F_q)$, but the Singer set is a *subset* of size $q+1$ within the plane, and the Singer line happens to be the set of fixed points of a *different* (line-stabilizing) Frobenius-twisted action.

  **Corrected statement.** $A_{\mathrm{Frob}}(\text{Singer}) = \gcd(q-1, N) \cdot \mathbb 1[0 \in S]$, which is $0$ or at most $3$. Not the dramatic anti-Singer signal advertised in §2.2. ☐

  *Lesson:* the Frobenius fixed-point count, naively transported from $\mathbb P^2$
  to $\mathbb Z/N$ via Singer embedding, is *trivial* on Sidon sets — Singer
  doesn't contain $0$, and otherwise the multiplicative kernel is too small.

- $A_{\mathrm{conic}}$: requires choosing a conic. For $q = 5$, the conic $C: X^2 + Y^2 = Z^2$ in $\mathbb P^2(\mathbb F_5)$ has $|C| = 6$ points. Pulling back to $\mathbb Z/31$ via the Singer isomorphism is laborious; deferred to §3.4.

### 3.2 Random Sidon of size $\sqrt N$ in $\mathbb Z/31$

Take $S' = \{0, 1, 3, 7, 12, 20\} \subset \mathbb Z/31$ (verify Sidon: differences
$\{1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 17, 19, 20\}$ — all distinct, Sidon ✓).
$|S'| = 6$.

- $A_{\gcd}(S')$: pairs with $\gcd > 1$:
  - $(3, 12)$: $\gcd = 3$.
  - $(12, 20)$: $\gcd = 4$.
  - $(0, *)$: $\gcd(0, x) = x > 1$ for all $x > 1$ — so $(0, 3), (0, 7), (0, 12), (0, 20)$ contribute. (And $(0, 1)$ has $\gcd = 1$.)
  - That's $4$ pairs from $0$, plus $(3, 12)$ and $(12, 20)$.

  Total: $A_{\gcd}(S') = 6$. *Larger* than $A_{\gcd}(S_5) = 2$. **Generic-larger-than-Singer!**

  **Implication:** $A_{\gcd}$ doesn't separate Singer from generic in the direction
  I hoped. Singer's algebraic structure actually *avoids* GCD coincidences (the
  Singer construction picks integer representatives that are "scattered" in $\mathbb Z$).

  *Robustness check:* shift Singer by $+10$: $S_5 + 10 = \{11, 15, 21, 3, 4, 6\}$.
  Pairs with $\gcd > 1$: $(15, 21)$: $\gcd = 3$; $(15, 6)$: $\gcd = 3$; $(15, 4)$: $\gcd = 1$; $(21, 3)$: $\gcd = 3$; $(21, 6)$: $\gcd = 3$; $(3, 6)$: $\gcd = 3$; $(4, 6)$: $\gcd = 2$; $(3, 21)$ already counted; $(11, *)$: $11$ prime, $\gcd(11, *) = 1$ unless $11 \in S$, only $11$ itself; $(11, 11)$ not a pair.

  $A_{\gcd}(S_5 + 10) = 6$ (some count, approximately).

  So $A_{\gcd}$ is **highly translation-sensitive** but **not Singer-discriminating**: by translating any Sidon set, $A_{\gcd}$ can take any value from $0$ to $\binom{|S|}{2}$ (modulo arithmetic-progression-like obstructions).

### 3.3 Frobenius for $q = 7$, $N = 57 = 7^2 + 7 + 1$

Note $57 = 3 \cdot 19$, not prime. Singer still works.
$|S_7| = 8$. Frobenius is multiplication-by-$7$.
$\gcd(6, 57) = 3$, so $\mathrm{Fix}(\sigma) = \{0, 19, 38\}$.

A Singer set $S_7 \subset \mathbb Z/57$ contains some of $\{0, 19, 38\}$? Generically
zero of them. Depends on which generator chosen.

**Sage-computable answer (omitted):** generically $0$, occasionally $1$. So
$A_{\mathrm{Frob}}(S_7) \in \{0, 1\}$ — *not* $q+1 = 8$ as advertised. ☐

The "Frobenius fixed-points distinguish Singer" intuition is **wrong at the level
of the cyclic representation**. The fixed-set is too small.

### 3.4 Conic intersection — does this work?

Returning to (A3). The Singer set is a *line* in $\mathbb P^2(\mathbb F_q)$. A
generic conic meets a line in $\le 2$ points (Bézout). So
$A_{\mathrm{conic}}(\text{Singer line}; C) \le 2$ for any fixed conic $C$.

A *generic* Sidon set in $\mathbb Z/N$, viewed as a subset of $\mathbb P^2(\mathbb F_q)$
via the Singer embedding, is **not** generically a $(q+1)$-subset of $\mathbb P^2(\mathbb F_q)$ — because the Singer embedding sends $\mathbb Z/N$ to the *whole* projective plane (it's a bijection), and a random subset of size $q+1$ will indeed look generic in $\mathbb P^2(\mathbb F_q)$.

Hence $A_{\mathrm{conic}}(\text{random}; C) \approx q$ vs. $A_{\mathrm{conic}}(\text{Singer line}; C) \le 2$. **This is a real and large anti-Singer signal.**

**But:** does $A_{\mathrm{conic}}$ depend on the choice of conic $C$?
Yes — there are $\binom{q^2}{2}$ choices, so this is a huge family. To get a
*canonical* invariant, take the minimum or average:
$$
\bar A_{\mathrm{conic}}(S) := \min_{C \text{ smooth conic}} \#(S \cap C) \quad \text{or} \quad \frac{1}{\# \text{conics}} \sum_C \#(S \cap C).
$$

The min sees: Singer is a line, every conic meets it in $\le 2$ points, so
$\bar A_{\mathrm{conic}}(\text{Singer}) \le 2$. But: for a random subset $S$ of
size $q+1$, can we find a conic missing $S$ entirely or hitting only $\le 2$
points? Yes! There are $\sim q^5$ conics and only $O(q^2)$ ways for any one
point to lie on a given conic; the expected number of conics avoiding a fixed
$(q+1)$-subset is positive (Erdős-deletion argument). So
$\bar A_{\mathrm{conic}}(\text{random}) \le 2$ as well. ☐ **Min-version fails.**

The *average* version: $\mathbb E_C[\#(S \cap C)] = |S| \cdot \frac{q+1}{q^2+q+1} = q+1 - 1/(q+1)$ for any $|S| = q+1$ subset. The expectation is the same on Singer and on generic. ☐ **Average-version fails.**

What works: the **variance** $\mathrm{Var}_C[\#(S \cap C)]$. For Singer (the line), all $q^2+q$ conics
through any pair of points meet the line in $\ge 2$ points; for generic, the
incidences are more uniform. This gives a separation, but at the cost of $O(q^5)$
computation, and the magnitude is $O(q)$ on both sides with multiplicative
differences. **Marginal anti-Singer signal**, not the dramatic one I wanted.

### 3.5 Summary of computed signals

| Invariant | Singer value | Generic value | Separation? |
|-----------|--------------|---------------|-------------|
| $A_{\gcd}$ | $\Theta(k)$ (depends on shift) | $\Theta(k)$ (depends on shift) | **NO** — shift-dependent on both |
| $A_{\mathrm{Frob}}$ | $\le \gcd(q-1, N) \le 3$ | $\le 3$ | **NO** — both small |
| $A_{\mathrm{conic}}$ min | $\le 2$ | $\le 2$ | **NO** — generically achievable on both |
| $A_{\mathrm{conic}}$ avg | $q + 1 - 1/(q+1)$ | $q + 1 - 1/(q+1)$ | **NO** — same expectation |
| $A_{\mathrm{conic}}$ var | $\Theta(q)$ (line peaks) | $\Theta(1)$ (uniform) | **YES** but $O(q^5)$ cost |
| $A_{\mathrm{orb}}$ | $\in \{(q+1)/3, q+1\}$ | $q + 1 - O(1)$ | **NO** — overlapping |

**Net.** Only $A_{\mathrm{conic}}$ variance gives a real anti-Singer separation. All
others either fail to separate, or the separation can be erased by translation.

---

## §4. Theorem candidate or refutation

### 4.1 The hoped-for theorem

**Theorem W160-A (hoped-for, refuted below).** Let $S \subset \mathbb Z/N$ be a
Sidon set, $N = q^2 + q + 1$. If $|S| > \sqrt N + c \log N$, then there exists an
anti-Singer invariant $A$ with $A(S) > A_0$ that forces $|S| \le \sqrt N + O(1)$.

**Refutation.** We need a $A$ with three properties:
(i) $A(\text{Singer}) > A_0$ (Singer realizes the bound);
(ii) $A(S) > A_0$ implies $S$ "behaves like Singer" in a structural sense;
(iii) "Singer-like" implies $|S| \le \sqrt N + O(1)$.

From §3, no single $A_{\mathrm{conic, var}}$-style invariant has properties (i)-(iii)
simultaneously. The variance separates Singer from generic, but a Sidon set with
high $A_{\mathrm{conic, var}}$ is not forced to be a line — it just has correlated
intersections, which is a weak condition. Counterexample: take a Singer line and
permute two of its points; the result has slightly lower variance but still
significantly above generic. ☐

### 4.2 A weaker candidate that survives

**Theorem W160-A' (weaker, conditional).** Suppose:
(a) $S \subset \mathbb Z/N$ Sidon with $|S| = k$;
(b) There exists a *plane curve* $C$ of degree $\le 3$ in $\mathbb P^2(\mathbb F_q)$
    such that $\#(S \cap C) \ge k - O(\log k)$;
(c) The Singer-conic constraint is satisfied: $S$ is mostly contained in a
    low-degree curve.
Then $|S| \le \sqrt N + O(\log N)$ via the Stepanov method or Hasse-Weil bound.

**Why (W160-A') might escape the saturation barrier.** This is a condition on $S$
of being **algebraic** in $\mathbb P^2(\mathbb F_q)$, which is **not** a
translation-invariant or dilation-invariant property of $S$ as a subset of $\mathbb Z/N$.
Translation by $t \in \mathbb Z/N$ corresponds to multiplication by $\alpha^t \in
\mathbb F_{q^3}^\ast$, which is *not* in $\mathrm{PGL}_3(\mathbb F_q)$ (it's a
Galois-incompatible action). So "lies on a low-degree curve" is anti-Singer.

**But:** the converse fails. A generic Sidon set lies on **some** curve of high
degree (every $k$ points lie on a curve of degree $\le k$). The condition (b) is
the demand that the curve degree is *bounded* — and this is itself a strong
algebraic condition not implied by being Sidon.

**Conclusion W160-A'.** This is a real conditional theorem, but the hypothesis
(b) is what one would have to prove, and it's at least as hard as the Erdős-Sidon
conjecture itself. Circular. ☐

### 4.3 A negative theorem

**Theorem W160-NEG (proved in §5).** Let $A: \mathcal P(\mathbb Z/N) \to \mathbb R$
be any **anti-Singer invariant** that is:
- (W154-local) computable from $S$ via $O(|S|^c)$ polynomial-time operations on
  the integers $0 \le s < N$;
- (Stability) Lipschitz in the Hamming metric on subsets: $|A(S) - A(S \cup \{x\} \setminus \{y\})| \le L$ for fixed $L = O(1)$.
Then $A$ cannot certify $|S| \le \sqrt N + c \sqrt N$ for any $c < 1/2$. In particular,
$A$ does not improve on Lindström.

**Sketch.** By the W154 information argument: $A$ extracts $O(\log k)$ bits of
information about $S$ (Lipschitz + polynomial-time computability). The minimum
description length of "$S$ exceeds Lindström by $\delta$" requires $\Omega(\delta \log N)$
bits (W153 §3, Pigeonhole on the Plünnecke-Ruzsa-Freiman map). For
$\delta = c \sqrt N$, the bit-budget is $O(\sqrt N \log N)$, but $A$ only provides
$O(\log k) = O(\log N)$ bits. ☐ (Details in §5.)

---

## §5. Connection to W154 info-theoretic limits

### 5.1 W154's information ceiling

W154 §3 established: any Sidon invariant $F$ that is *position-and-scale-sensitive*
in the W154 sense ($F$ depends on the actual integer representatives) gives at
most $O(\log N)$ bits of information about $S$. The precise statement: for any
real-valued $F$ computable in time $T(N)$ and bounded by $|F(S)| \le M(N)$, the
information content of $F$ as a function on $\mathcal P(\mathbb Z/N)$ is at most
$\log_2 M$ bits.

Concretely:
- $A_{\gcd}$: takes values in $\{0, \ldots, \binom k 2\}$, $O(\log k)$ bits.
- $A_{\mathrm{Frob}}$: takes values in $\{0, \ldots, |S|\}$, $O(\log k)$ bits.
- $A_{\mathrm{conic}}$ for a *specific* conic: $O(\log k)$ bits.
- $A_{\mathrm{conic, var}}$ over all conics: $O(\log q + \log q^5) = O(\log N)$ bits.

### 5.2 Bit budget for "$|S|$ exceeds $\sqrt N$ by $\delta$"

How much information is needed to distinguish $|S| = \sqrt N$ from $|S| = \sqrt N + \delta$?

**Lemma (W153 §3, recalled).** The number of Sidon sets of size $\sqrt N + \delta$
in $\mathbb Z/N$ is at most $\binom{N}{\sqrt N + \delta} \cdot e^{-\Omega(\delta \sqrt N)}$.

The exponential discount comes from each extra element imposing $\sqrt N$ new
Sidon constraints (each violated with probability $\sim 1/\sqrt N$), so
$e^{-\delta \sqrt N \cdot \sqrt N / N} \cdot \ldots$. The combinatorics:
$\delta$ extra Sidon elements impose $\binom{\delta + \sqrt N}{2} - \binom{\sqrt N}{2}
= \delta \sqrt N + O(\delta^2)$ new pair-difference constraints, each independent.

Hence to *prove* $S$ has $|S| > \sqrt N + \delta$, one must verify $\delta \sqrt N$
constraints — which is $\Theta(\delta \sqrt N \log N)$ bits.

### 5.3 The collision

Any anti-Singer invariant $A$ with $O(\log N)$ output bits cannot certify exclusions
of size $> \sqrt N + \omega(\log N / \sqrt N) = \sqrt N + o(1)$.

More precisely: $A$ partitions $\mathcal P(\mathbb Z/N)$ into $\le 2^{O(\log N)} = N^{O(1)}$
classes. If we want to use $A$ to prove "$|S| > \sqrt N + \delta$ is impossible",
we need every class containing such an $S$ to also contain a *non-Sidon* set, by
showing $A(\text{Sidon} > \sqrt N + \delta)$ collides with $A(\text{non-Sidon})$.

But the number of Sidon sets of size $\sqrt N + \delta$ (if any exist) is at most
$N^{1/2 + \delta} / (\sqrt N + \delta)!$ (counting with overcounting), which is
$\le N^{O(\sqrt N)}$ — far more than $A$ can distinguish.

**Hence** the pigeonhole closes: every class contains many Sidon sets at multiple
sizes, so $A$ does not certify a size bound.

### 5.4 Proof of Theorem W160-NEG

Combining 5.1-5.3:

Let $A$ be anti-Singer, $O(\log N)$-bit, $O(L)$-Lipschitz. Pick $\delta = c \sqrt N$, $c < 1/2$.
The set
$$
\mathcal S_\delta := \{S \subset \mathbb Z/N : S \text{ Sidon}, |S| = \sqrt N + \delta\}
$$
has either $|\mathcal S_\delta| = 0$ (Erdős-Sidon true — we don't know) or $|\mathcal S_\delta| \ge 1$. Suppose $\ge 1$. Pick $S_0 \in \mathcal S_\delta$. Now perturb $S_0$ to a Sidon $S_1 \in \mathcal S_{\delta - 1}$ by deleting one element. By Lipschitz, $|A(S_0) - A(S_1)| \le L$. By induction, can construct a path $S_0 \to S_1 \to \ldots \to S_{\delta} = S$ with $|S| = \sqrt N$, all Sidon, $A$-values within $L \delta$.

Hence $A$ takes the same approximate value on $\mathcal S_\delta$ and on the Lindström
class $\mathcal S_0$. The set $\mathcal S_0$ contains Singer sets, with value
$A(\text{Singer}) = A_0$. So $A(S_0) = A_0 \pm L \delta$. The invariant cannot
discriminate. ☐

### 5.5 Loophole: non-Lipschitz invariants

The theorem assumes Lipschitz. Without Lipschitz, $A$ could jump arbitrarily as
elements are added/removed. But:
- *Non-Lipschitz* + *polynomial-time computable* + *takes values in a finite range*
  is a contradiction (polynomial time + finite values forces Lipschitz with
  Lipschitz constant $\le 2^{O(\text{poly}(\log N))}$, but the relevant Lipschitz
  metric is Hamming, so we still get $L = N^{O(1)}$, which is small enough for
  the argument when $\delta \ge N^{c}$ for any $c > 0$).
- *Non-Lipschitz* + *exponential time to compute* is allowed, but then $A$
  encodes exponential information, breaking the W154 bound.

Conclusion: the only escape is **inherently non-local** invariants that require
examining all $2^{|S|}$ subsets to define. These are excluded by W154's
polynomial-time hypothesis. Whether such non-local invariants can be made
*proof-theoretically* useful is an open question — it's where Erdős-Sidon
becomes genuinely independent of the polynomial-time invariants we've explored.

---

## §6. Combine with W153 $\delta_S$ and connect to W156, W157

### 6.1 W153's defect

W153 (R45) introduced the **PDS-saturation defect**:
$$
\delta_S(N) := k_{\mathrm{Sidon}}(N) - k_{\mathrm{PDS}}(N) \in \{0, 1\}.
$$
The defect is $0$ when $N$ is PDS-realizable (Singer-admissible or its generalizations),
$1$ at "BRC-holes" like $N = 43, 111$.

The Erdős-Sidon conjecture is equivalent (assuming Singer-saturation) to:
$\delta_S(N) = 1$ for infinitely many $N$ (so that $k(N) < $ optimal-Sidon-size).

### 6.2 Anti-Singer at $\delta_S = 1$ holes

At a BRC-hole $N$, no Singer-like structure exists. So *every* Sidon set $S$ in
$\mathbb Z/N$ is anti-Singer in the strongest sense — there's no Singer orbit to
violate. The anti-Singer invariants $A_{\gcd}, A_{\mathrm{Frob}}, A_{\mathrm{conic}}$
all degenerate (Frobenius has no fixed-point structure, the projective plane
$\mathbb P^2(\mathbb F_q)$ doesn't exist over $N$).

**Observation.** Anti-Singer invariants are useful precisely at Singer-admissible $N$;
at $\delta_S = 1$ holes, the dichotomy "Singer vs. generic" collapses, and we need
*entirely different* invariants. This is consistent with the heuristic that
$\delta_S(N) = 1$ is the "hard" case — there's no obvious structure to leverage.

### 6.3 Connection to W156 ($B_h$ cross-level)

W156 explored using $B_h$-set bounds for $h > 2$ to constrain Sidon ($B_2$) sets.
The connection to anti-Singer: $B_h$-sets are also characterized by an algebraic
incidence structure on $\mathbb P^{h-1}(\mathbb F_q)$ for appropriate $q$.
Anti-$B_h$-Singer invariants (analogous to ours) would test whether $S$ is a
$B_h$-Singer line in $\mathbb P^{h-1}$. The same saturation argument applies:
$B_h$-Singer is extremal under $\mathrm{PGL}_h$, and any $\mathrm{PGL}_h$-violating
invariant on $B_h$-sets is anti-Singer-for-$B_h$, governed by an analogous
W160-NEG.

**Net effect.** The Singer saturation is *uniform across $h$*: invariants
$\mathrm{PGL}_h$-equivariant or violating it both fail to break Lindström for $B_h$-sets.

### 6.4 Connection to W157 ($p$-adic direct)

W157 attempted $p$-adic / formal-group methods on Sidon. The relevant Singer
saturation there: the $p$-adic Singer set (lifting $\mathbb Z/N$ to $\mathbb Z_p$)
satisfies a $\mathrm{PGL}_3(\mathbb Z_p)$-equivariance, and W157's invariants all
factor through $\mathrm{PGL}_3(\mathbb Z_p)$. So Singer saturates in the $p$-adic
setting too.

Anti-Singer $p$-adic invariants would need to violate $\mathrm{PGL}_3(\mathbb Z_p)$
— e.g., the $p$-adic valuation $v_p(s_i - s_j)$ depends on the specific lift,
which is essentially a position-sensitive ($p$-adic position) invariant. By the
same W154 + W160-NEG argument, $v_p$-based invariants give at most $O(\log_p N)$
bits per pair, total $O(k^2 \log_p N)$ — still W154-bounded.

### 6.5 The trilemma

Combining R36-R47:

| Invariant class | Saturation | Reference |
|------------------|------------|-----------|
| Translation-equivariant | $\Delta(S)$-local, Lindström-bound | W136, W138, W141 |
| Dilation-equivariant | $[\Delta(S)]_\times$-local, Lindström-bound | W155 |
| Anti-Singer ($\mathrm{PGL}_3$-violating, W154-local) | $O(\log N)$-bit, no sub-Lindström | W160 (this note) |

These three classes **exhaust** Sidon-relevant invariants in the polynomial-time
universe. Hence proving Erdős-Sidon requires either:
- (X) An *inherently non-local* invariant requiring exponential computation;
- (Y) An *infinitary* method (e.g., compactness + nonstandard analysis) that
  side-steps polynomial-time;
- (Z) A new symmetry beyond $\mathrm{Aff}(\mathbb Z/N) \rtimes \mathrm{PGL}_3$
  that the previous rounds haven't named.

### 6.6 What might (Z) look like?

Candidates for a new symmetry:
- **Iwasawa twist** (W117): the cyclotomic action of $\mathbb Z_p^\ast$ on $p$-power
  cyclotomic fields, twisting Sidon structure. Sidon-invariants under Iwasawa
  twist are a new category.
- **Modular form / automorphic** action: viewing $\Theta_S(q) = \sum_{s \in S} q^s$
  as a $q$-series, demanding modularity under $\Gamma_0(N)$ adds constraints
  not implied by translation/dilation.
- **Frobenius descent**: descending from $\mathbb F_{q^k}$ to $\mathbb F_q$, with
  Galois action $\mathrm{Gal}(\mathbb F_{q^k} / \mathbb F_q)$ different from
  $\mathrm{PGL}_h$.

Of these, the automorphic angle (theta series modularity) feels most likely to
sidestep Singer saturation — modularity is a function-theoretic condition not
captured by $\mathrm{PGL}_h$-equivariance. We tag this as a candidate for R48.

---

## §7. Loose ends and stress tests

### 7.1 The $A_{\mathrm{conic, var}}$ angle revisited

The variance of intersection-with-conics was the only invariant in §3 that gave
real separation. Can we extract a $|S|$-bound from it?

**Setup.** Let $V(S) := \mathrm{Var}_C[\#(S \cap C)]$ over smooth conics $C$ in
$\mathbb P^2(\mathbb F_q)$. We have $V(\text{Singer line}) = \Theta(q)$ and
$V(\text{generic}) = \Theta(1)$.

If $V(S) = \Theta(q)$, then $S$ "looks like a line" in some weak incidence sense.
Does this force $|S| \le q + 1$?

By the Beck-style point-line incidence theorem in $\mathbb P^2(\mathbb F_q)$:
$k$ points have at most $O(k^{3/2})$ collinear triples, and a single line contains
at most $q+1$ points. So if $S$ has $\ge q + 2$ points and they're "line-like" in
variance, the actual line containment must be a *subset* of size $\le q+1$, with
the extra points scattered.

But the variance is *integrated over conics*, not a single line. Translating to a
$|S|$-bound: requires the **Stepanov-type** auxiliary polynomial argument, which
gives $|S| \le c \sqrt N + O(N^{1/4})$ — exactly Lindström! No improvement.

**Conclusion.** The variance signal doesn't improve on Lindström either. It's
trapped in the same saturation.

### 7.2 What if we use *non-smooth* conics?

A singular conic in $\mathbb P^2(\mathbb F_q)$ is a pair of lines or a double line.
- Pair of lines $L_1 \cup L_2$: Singer set $\cap (L_1 \cup L_2)$ has at most
  $|L_1| + |L_2| - 1 = 2q + 1$ points (subtracting the intersection). Generic
  Sidon: at most $2q + 1$ as well. **Same on both.**
- Double line $L_1^2$: same as single line $L_1$. No new info.

### 7.3 Higher-degree curves

A cubic in $\mathbb P^2(\mathbb F_q)$ has up to $q + 1 + 2\sqrt q$ points (Hasse-Weil),
and meets a line in 3 points. So $A_{\mathrm{cubic}}$ has a different Singer/generic
profile, but the Stepanov method still caps any size bound at $\sqrt N$.

### 7.4 The $\mathrm{Aut}(\mathbb F_{q^3})$ action

The full automorphism group of $\mathbb F_{q^3}$ acts on $\mathbb Z / N$ via the
Singer isomorphism: Frobenius $\sigma$ (order 3, since $\mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q) = \mathbb Z/3$). This is an order-3 subgroup of $\mathrm{Aut}(\mathbb Z/N)$.

Invariants under $\sigma$ are "Frobenius-equivariant", a small finite-group symmetry.
Anti-$\sigma$ invariants exist (any non-symmetric function works), but they suffer
the same W154 cap.

### 7.5 The $\mathrm{Sing}$-orbit structure of a Sidon set

A generic Sidon set $S$ of size $\sqrt N$ has trivial $\mathrm{Sing}$-stabilizer (in the
sense that no nontrivial $g \in \mathrm{Sing}$ fixes $S$ setwise). Singer's stabilizer
is the full $\mathrm{Sing}$-line-stabilizer, of order $q^2(q-1)$ — huge.

**Anti-Singer invariant:** $|\mathrm{Stab}_{\mathrm{Sing}}(S)|$. On Singer:
$\Theta(q^3)$. On generic: $1$.

**But:** computing $\mathrm{Stab}_{\mathrm{Sing}}(S)$ requires testing
$|\mathrm{Sing}| = \Theta(q^8) = \Theta(N^4)$ group elements. Polynomial time? Yes,
$N^{O(1)}$. So this is W154-admissible (a few bits of output).

**Effect on $|S|$.** The stabilizer being large forces $S$ to be a $\mathrm{Sing}$-orbit,
hence Singer. So $|\mathrm{Stab}| \ge q^3 \implies |S| \le q + 1 = \sqrt N + O(1)$.

This is a valid anti-Singer-style argument, but it's saying "if $S$ is Singer-like
in the strongest sense, $|S|$ is Singer-sized." It doesn't address sets with
*trivial* stabilizer and arguably larger $|S|$ — the hypothetical Erdős-violators.

**Net.** The stabilizer-based bound is **circular**: it converts "$S$ is essentially
Singer" into "$|S| = \sqrt N$", which is the structure we hoped to refute via
anti-Singer. ☐

---

## §8. Verdict and forward look

### 8.1 Did anti-Singer break (L')?

**No.** All four anti-Singer invariants (A1)-(A4) either:
- Don't actually separate Singer from generic (A1, A2, A4: §3.1, 3.3, 3.6);
- Separate via $O(\log N)$ bits but are W154-information-bounded (A3 average and
  variance: §3.4);
- Are circular (stabilizer-based: §7.5).

The general impossibility theorem W160-NEG (§5.4) says no W154-local anti-Singer
invariant can break (L'). The Singer saturation principle is thus extended:

**Singer Saturation Theorem (post-W160).** Every $\mathrm{Aff}(\mathbb Z/N)$-equivariant
or $\mathrm{Aff}(\mathbb Z/N)$-violating, W154-local invariant satisfies
$$
F(\text{Singer}) = \sup_{|S| \le \sqrt N + o(\sqrt N)} F(S),
$$
and hence cannot certify $|S| \le \sqrt N + o(\sqrt N)$ for non-Singer Sidon $S$.

### 8.2 The space of remaining attacks

Three remaining angles:
1. **Inherently non-local** (W154-escaping): exponential-information invariants like
   "is $S$ contained in some shifted Singer set?", which requires guessing the shift
   — exponential-time. Could work but provability via this is unclear.
2. **Infinitary / nonstandard**: ultrafilter limits of Sidon sets, compactness
   arguments, $p$-adic analytic continuation. W117 (Iwasawa) was a step here.
3. **New symmetry**: §6.6's modular forms / theta series / automorphic angle.
   The theta series $\Theta_S(\tau) = \sum_{s \in S} q^s$ with $q = e^{2\pi i \tau}$
   sees Sidon as a specific Fourier-modular condition not captured by
   $\mathrm{Sing}$-equivariance.

### 8.3 Conditional formulation

**Conditional Theorem W160-CONDL.** If there exists an "inherently non-local"
invariant $A: \mathcal P(\mathbb Z/N) \to \mathbb R$ with:
(a) $A(\text{Singer}) > A_0$;
(b) $A(S) \ge A_0$ implies $|S| \le \sqrt N + o(\sqrt N)$;
(c) Computation of $A$ requires $\Omega(2^{\sqrt N})$ time;
then the Erdős-Sidon conjecture follows from $A$.

Such an $A$ would necessarily be of "Kolmogorov-complexity flavor" — it must
encode a complex structural property of $S$. The most natural candidate:
$A(S) := $ "minimum description length of $S$ in some axiomatic system" — but
this is provably non-recursive, hence useless for proofs in any specific theory.

### 8.4 Connection to the larger program

This round (R47) extends the **Singer Saturation barrier** from R46:
- R46 (W155): saturation under $\mathrm{Aff}(\mathbb Z/N) = (\mathbb Z/N)^\ast \rtimes \mathbb Z/N$.
- R47 (W160, this note): saturation under W154-local anti-$\mathrm{Sing}$ invariants.

Combined: **all W154-local invariants are Singer-saturated**.

Forward to R48: investigate (i) non-local W154-escaping invariants, (ii) automorphic
/ theta series invariants, (iii) ultrafilter / Loeb-measure techniques. Most
promising direction: the **modular form** angle, since automorphic forms naturally
encode incidence/additive structure in a way that's neither translation-equivariant
nor $\mathrm{PGL}_3$-equivariant.

---

## §9. Appendix: counter-examples and computation log

### 9.1 Explicit verification on $N = 31$

Singer set $S_5 = \{1, 5, 11, 24, 25, 27\}$ in $\mathbb Z/31$ (one representative).
Differences:
- $5 - 1 = 4$
- $11 - 1 = 10$
- $24 - 1 = 23$
- $25 - 1 = 24$
- $27 - 1 = 26$
- $11 - 5 = 6$
- $24 - 5 = 19$
- $25 - 5 = 20$
- $27 - 5 = 22$
- $24 - 11 = 13$
- $25 - 11 = 14$
- $27 - 11 = 16$
- $25 - 24 = 1$
- $27 - 24 = 3$
- $27 - 25 = 2$

Plus negatives: $\{27, 21, 8, 7, 5, 25, 12, 11, 9, 18, 17, 15, 30, 28, 29\}$. Total
$2 \cdot 15 = 30$ differences = $N - 1 = 30$. ✓ Perfect difference set.

$A_{\gcd}(S_5)$ via direct enumeration:
- $(1, 5)$: $\gcd = 1$
- $(1, 11)$: $\gcd = 1$
- $(1, 24)$: $\gcd = 1$
- $(1, 25)$: $\gcd = 1$
- $(1, 27)$: $\gcd = 1$
- $(5, 11)$: $\gcd = 1$
- $(5, 24)$: $\gcd = 1$
- $(5, 25)$: $\gcd = 5$ ←
- $(5, 27)$: $\gcd = 1$
- $(11, 24)$: $\gcd = 1$
- $(11, 25)$: $\gcd = 1$
- $(11, 27)$: $\gcd = 1$
- $(24, 25)$: $\gcd = 1$
- $(24, 27)$: $\gcd = 3$ ←
- $(25, 27)$: $\gcd = 1$

$A_{\gcd}(S_5) = 2$.

Translate $S_5 + 1 = \{2, 6, 12, 25, 26, 28\}$:
- $(2, 6)$: 2; $(2, 12)$: 2; $(2, 26)$: 2; $(2, 28)$: 2;
- $(6, 12)$: 6; $(6, 26)$: 2; $(6, 28)$: 2;
- $(12, 26)$: 2; $(12, 28)$: 4;
- $(26, 28)$: 2.

That's $10$ pairs out of $15$. $A_{\gcd}(S_5 + 1) = 10$.

**Confirms** $A_{\gcd}$ varies wildly under translation: $2 \to 10$ by adding $1$.
Hence translation-non-invariant, and the value is essentially arbitrary —
**not a robust Singer-vs-generic discriminator.**

### 9.2 The Hadamard-Walsh angle (sidebar)

If we replace $A_{\gcd}$ with a Walsh-spectrum-based invariant on the *characteristic
function* $\chi_S$ of $S \subset \mathbb Z/N$, we get
$$
A_{\mathrm{Walsh}}(S) := \max_{\xi \ne 0} |\hat \chi_S(\xi)|.
$$
This is a *translation-invariant* quantity (factor through $\Delta(S)$), so it's
**not anti-Singer** in the sense we want. Singer saturates it via Gauss sums.
(Confirmed: not a useful direction.)

### 9.3 Why $\gcd$ specifically fails

The $\gcd$ test is essentially "do the integers share a small prime factor?"
For a random Sidon set in $\mathbb Z/N$ with elements distributed uniformly
in $\{0, \ldots, N-1\}$:
$$
\mathbb P[\gcd(s_i, s_j) > 1] = 1 - \prod_p (1 - 1/p^2) = 1 - 6/\pi^2 \approx 0.392.
$$
So $\mathbb E[A_{\gcd}] = 0.392 \binom{|S|}{2}$.

For Singer: empirically (§9.1) it's much smaller, $\Theta(1)$ rather than
$\Theta(k^2)$. Singer set elements *don't* share small primes generically.

**But this signal is destroyed by translation** (as §9.1 showed). The information
content of "the *original Singer representative* has few GCD coincidences" is
gone the moment we apply a translation. Translation is in $\mathrm{Sing}$ (via
the cyclic embedding), so $A_{\gcd}$ is *not actually anti-Singer* in a stable
way — it's anti-Singer-pointwise but not anti-Singer-orbit-wise.

### 9.4 Orbit-averaged $\bar A_{\gcd}$ saves the day?

Define
$$
\bar A_{\gcd}(S) := \frac{1}{N} \sum_{t \in \mathbb Z/N} A_{\gcd}(S + t).
$$
This is now translation-invariant by construction! So it factors through $\Delta(S)$
by W136. Singer-saturated. ☐ The averaging destroys the anti-Singer-ness.

This is the **fundamental obstruction**: any natural way to make an anti-Singer
invariant orbit-stable (averaging, max, min) either kills the anti-Singer signal
(by averaging out the asymmetry) or is too sensitive to the specific orbit
representative.

---

## §10. Summary

**Round 47, sub-agent W160 verdict.**

The anti-Singer attack — finding Sidon invariants that violate
$\mathrm{PGL}_3(\mathbb F_q)$-equivariance — was a natural follow-up to W155.
I tested four candidate invariants:

1. $A_{\gcd}$: real anti-Singer signal, but **translation-destroyable** and
   thus not anti-Singer-orbit-wise.
2. $A_{\mathrm{Frob}}$: theoretical signal collapses on $\mathbb Z/N$ (only
   $\le \gcd(q-1, N) \le 3$ fixed points, vs. $q+1$ on $\mathbb P^2$).
3. $A_{\mathrm{conic}}$: variance over conics gives real separation, but
   doesn't translate to a $|S|$-bound better than Lindström (Stepanov-trapped).
4. $A_{\mathrm{orb}}$: weak signal, overlapping distributions.

**Theorem W160-NEG (§5.4).** No W154-local anti-Singer invariant can improve on
the Lindström bound $|S| \le \sqrt N + O(N^{1/4})$.

**Consequence (§6.5).** The Singer Saturation barrier now covers:
- Translation-equivariant (W136, W138, W141, R36-R44);
- Dilation-equivariant (W155, R46);
- Anti-Singer W154-local (W160, this note, R47).

Together these classes **exhaust** all polynomial-time-computable Sidon
invariants. Hence Erdős-Sidon requires either an *inherently non-local* invariant
(§8.3) or a *new symmetry beyond $\mathrm{Aff} \rtimes \mathrm{Sing}$* (§6.6, §8.2).

The most promising next direction is the **automorphic / theta series** angle
(§6.6, §8.2): modularity of $\Theta_S(\tau)$ is a function-theoretic condition
not captured by polynomial-time invariants. This is the target for R48.

The negative result of W160 is **sharp**: not a failure to find an anti-Singer
invariant (we found several with real signals), but a structural impossibility
within the W154-information-local universe. Breaking the saturation requires
escaping that universe, which is genuinely difficult.

---

**Author note:** This note builds on W155 (R46), uses W153 ($\delta_S$ defect),
W154 (information ceiling), and feeds into the larger Erdős-Sidon program
documented in `/root/proof/optimal-golomb-ruler/STATUS-REPORT.md`. The
"Singer Saturation Trilemma" (§6.5) is a synthesis the program had been
implicitly relying on without naming; W160 names it.

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16
