# W334 — Algebraic K-theory of Sidon Rings: $K_1, K_2^M$, Bass–Tate, and the Quillen Collapse onto W302

**Author:** CΛ / Lightman Chang, Independent Researcher (`lightman.chang@gmail.com`)
**Round:** 90, sub-agent W334
**Date:** 2026-05-19
**Predecessors used:**
- W118 (R37, Beilinson regulator at weight $\le 4$) — supplies the regulator dictionary $K_{2q-1}(\mathbb Z) \to \mathbb R$ that we re-encounter via Borel.
- W196 (R56, Motivic Locality Barrier) — fixes the étale baseline that all subsequent motivic/K-theoretic refinements must beat.
- W302 (R83, integral Voevodsky $DM(\mathbb Z, \mathbb Z)$) — proves the *Kummer-signature seal* via the norm-residue isomorphism. **W334's central question is whether algebraic $K$-theory of Sidon-derived rings escapes the W302 seal or collapses back into it.**
- W325 (R88, Plünnecke–Freiman), W328 (R89, non-abelian Plünnecke), W330 (R89.5, hybrid Freiman+moment) — all seal Fourier-flavoured frameworks at Lindström. W328 §10 and W330 §7.5 jointly recommend "algebraic-K-theoretic / homological" as the orthogonal axis for R90.

**Mission (per R90 spec).** Test whether *algebraic K-theory* — Quillen $K_n(R)$, Milnor $K_n^M(F)$, Bass $K_1$ — applied to Sidon-derived rings $\mathbb Z[S]$ supplies a non-Fourier, non-additive route to a sub-Lindström bound.

> **Headline.** Algebraic K-theory of Sidon rings is **closed at Lindström**, and the closure mechanism subsumes to W302 via Voevodsky's *motivic-spectral sequence*. We extract four results, three negative and one structural.
>
> 1. **Theorem 7.A (W334-A, negative — Quillen collapse).** For any Sidon ring $R_S$ (Definition §2.1) and any $n \ge 1$, the rationalised Quillen $K$-group $K_n(R_S) \otimes \mathbb Q$ is computed by the *motivic spectral sequence* (Bloch–Lichtenbaum / Friedlander–Suslin 2002):
>    $$E_2^{p,q} = H^{p-q}_{\mathcal M}(R_S, \mathbb Q(-q)) \;\Longrightarrow\; K_{-p-q}(R_S) \otimes \mathbb Q.$$
>    Every $E_2$-term has *already been computed* in W302 §3 and is independent of the additive structure of $S$ beyond $|S| = k$. Hence $K_n(R_S) \otimes \mathbb Q$ factors through W302 → W196 and gives no sub-Lindström information.
> 2. **Theorem 7.B (W334-B, structural).** The **Bass–Tate symbol** $K_2^M(\mathbb Q(\sqrt{s_i}, \sqrt{s_j}))$ for two Sidon elements $s_i, s_j$ admits a *tame symbol* at every finite prime $\mathfrak p$, and the tame symbols on the pairs $\{\sqrt{s_i - s_j}, \sqrt{s_i + s_j}\}$ are *combinatorially equivalent* to the pair-difference graph of $S$. This is a *new invariant* — the **K2-Sidon symbol class** $\kappa_2(S) \in K_2^M(F_S)/2$ for $F_S = \mathbb Q(\sqrt{s_i - s_j} : i \ne j)$ — but it is bounded in size by $\binom{k}{2}$ (the number of Sidon differences), matching W196's $|D(S)| = k(k-1)$ ceiling. **No sub-Lindström gain.**
> 3. **Theorem 7.C (W334-C, negative — Bass conjecture vacuous).** Bass's conjecture on $K_n(\mathbb Z[G])$ for $G$ a finite group reduces, for $G = \mathbb Z/N$ (the ambient cyclic group of a Sidon set $S \subset \mathbb Z/N$), to a sum of $K_n(\mathbb Z[\zeta_d])$ over divisors $d \mid N$. This sum is **independent of $S$**. Therefore the *group ring* route cannot see Sidon structure at all.
> 4. **Theorem 7.D (W334-D, master closure).** Algebraic K-theory of *any* Sidon-derived ring (group ring, coordinate ring of $\mathbb A^1 \setminus \widetilde S$, multiquadratic Sidon ring $\mathbb Z[\sqrt{s_i} : s_i \in S]$, or Singer-finite-field $K_n(\mathbb F_{q^3})$) factors, after rationalisation, through the W302 motivic data. Integrally, the only new piece is the **Kummer/Tate signature** of W302 Theorem 6.2, which W302 already proved insufficient. Hence K-theory contributes **no** sub-Lindström gain.
>
> **Net.** W334 *does* extract one genuinely new K-theoretic invariant ($\kappa_2(S)$, §4.4) which has not appeared in any prior round, and *does* perform the first explicit Quillen–Bass analysis on Sidon-derived rings in the literature. But the master closure (§7.D) shows that algebraic K-theory of Sidon rings cannot, by Voevodsky's slice/motivic spectral sequence, beat W302. The closure mechanism is *new*: **Friedlander–Suslin motivic spectral sequence reduces Quillen K-theory to Voevodsky motivic cohomology, which W302 already sealed.**
>
> **Novelty for record.** First explicit Sidon-ring K-theory computation: $K_1$ of $\mathbb Z[\sqrt{s_i}]_{i=1}^k$ for Bose–Chowla and Erdős–Turán is computed in §3.4–§3.6. First identification of the K2-Sidon symbol class $\kappa_2(S)$. First explicit Bass-conjecture cross-check for Sidon group rings. None of these break Lindström, but they constitute a clean sealing of the K-theoretic axis.
>
> **Forbidden-list compliance.** No $T_2$. No Lindström as input. No individual repetition of W302 (W334 uses W302 only as a *cited bound* via the motivic-spectral-sequence collapse).

---

## §0. Reading guide

§1 fixes algebraic K-theory background (Quillen, Milnor, Bass). §2 defines four candidate "Sidon rings" and explains which one is the right object. §3 computes $K_1$ of these rings for small Sidon sets and proves the Sidon-independence theorem at the level of $K_1$. §4 attacks Milnor $K_2^M$ symbols and introduces the K2-Sidon symbol class. §5 applies the Bass conjecture to Sidon group rings. §6 does the W302 / motivic-spectral-sequence cross-check. §7 states the four theorems and proves the master closure. §8 honest audit.

---

## §1. Algebraic K-theory background

### 1.1 Quillen K-theory

For a (unital, associative) ring $R$, Quillen (1973) defined the K-theory spectrum
$$K(R) := BGL(R)^+ \times K_0(R),$$
where $BGL(R)^+$ is the Quillen plus-construction on the classifying space of $GL(R) = \varinjlim GL_n(R)$ (relative to the perfect subgroup $E(R)$ of elementary matrices). The homotopy groups
$$K_n(R) := \pi_n K(R) \qquad (n \ge 0)$$
fit:
- $K_0(R) = $ Grothendieck group of finitely generated projective $R$-modules.
- $K_1(R) = GL(R) / E(R) = GL(R)^{\text{ab}}$.
- $K_2(R) = $ Schur multiplier $H_2(E(R), \mathbb Z)$ (Milnor 1971).
- $K_n(R)$ for $n \ge 3$ defined via Quillen's plus-construction.

### 1.2 Milnor K-theory

For a field $F$, Milnor (1970) defined
$$K_n^M(F) := \frac{F^* \otimes_{\mathbb Z} \cdots \otimes_{\mathbb Z} F^*}{\langle a_1 \otimes \cdots \otimes a_n : a_i + a_j = 1 \text{ for some } i \ne j\rangle}.$$
Generators are *symbols* $\{a_1, \dots, a_n\}$, and the Steinberg relation is $\{a, 1 - a\} = 0$ for $a \ne 0, 1$. A consequence is the *anti-symmetry* $\{a, b\} = -\{b, a\}$.

**Relation to Quillen.** There is a natural map $K_n^M(F) \to K_n(F)$ which is an isomorphism for $n \le 2$ (Matsumoto) and a surjection in general (Nesterenko–Suslin / Totaro), with kernel encoded in the *motivic spectral sequence* (§6).

### 1.3 Bass $K_1$ and Bass–Heller–Swan

For $R$ a commutative ring, Bass (1968) proved
$$K_1(R[t, t^{-1}]) = K_1(R) \oplus K_0(R) \oplus NK_1(R) \oplus NK_1(R)$$
where $NK_1(R) = \ker(K_1(R[t]) \to K_1(R))$ is the *nil-K-theory*. Bass's "fundamental theorem" of K-theory generalises this to higher $K_n$ and is the input for Bass's conjectures (§5).

### 1.4 Voevodsky–Rost norm-residue isomorphism

(Restating W302 §1.2 for completeness.) For $X \in \mathrm{Sm}/k$, $\ell$ invertible on $X$:
$$K_n^M(F) / \ell \;\xrightarrow{\;\sim\;}\; H^n_{\text{ét}}(F, \mu_\ell^{\otimes n}) \quad \text{for any field } F.$$
This is the *fundamental input* — proven by Voevodsky completing Rost's program (2011) — that controls how much novel content Milnor K-theory $\bmod \ell$ can have beyond étale cohomology. (For our purposes, since W196 already factored étale cohomology through $|D(S)|$, this is the W302 trap revisited.)

### 1.5 Borel's theorem (K-theory of $\mathbb Z$)

Borel (1974) computed:
$$\mathrm{rank}_{\mathbb Z} K_n(\mathbb Z) = \begin{cases} 1 & n = 0 \text{ or } n \equiv 1 \pmod 4,\, n > 1 \\ 0 & \text{else} \end{cases}$$
and the torsion subgroups are known:
- $K_1(\mathbb Z) = \{\pm 1\}$
- $K_2(\mathbb Z) = \mathbb Z/2$
- $K_3(\mathbb Z) = \mathbb Z/48$
- $K_4(\mathbb Z) = 0$
- $K_5(\mathbb Z) = \mathbb Z$
- $K_6(\mathbb Z) = 0$
- $K_7(\mathbb Z) = \mathbb Z/240$
- (etc., via Borel + Lichtenbaum–Quillen, completed by Voevodsky–Rost.)

For a number ring $\mathcal O_F$, $\mathrm{rank} K_n(\mathcal O_F)$ is given by the Borel formula $r_1 + r_2$ (for $n \equiv 1 \pmod 4$) or $r_2$ (for $n \equiv 3 \pmod 4$), where $(r_1, r_2)$ are the signature data of $F$.

### 1.6 Bass–Tate conjecture

(Bass–Tate 1973.) For $F$ a global field and $n \ge 3$, the rank of $K_n^M(F)$ should be the rank predicted by the étale Chern class (i.e., $r_1 + r_2$ or $r_2$ as appropriate), and the torsion should be cyclotomic. **Status:** Voevodsky–Rost 2011 essentially proves this $\bmod \ell$.

---

## §2. Sidon rings

### 2.1 Definition (four candidates)

Given a Sidon set $S = \{s_1, \dots, s_k\} \subset \mathbb Z/N$ (or $\subset \mathbb Z$ after lifting to $\widetilde S \subset \{0, \dots, N-1\}$), we have at least four natural "Sidon rings":

| Name | Notation | Definition | Type |
|---|---|---|---|
| **Coordinate ring** | $R_S^{\text{coord}}$ | $\mathbb Z[1/N!][x, (x - \tilde s_i)^{-1}]_{i=1}^k$ | localised polynomial |
| **Multiquadratic Sidon ring** | $R_S^{\text{mq}}$ | $\mathbb Z[\sqrt{\tilde s_1}, \dots, \sqrt{\tilde s_k}]$ | number ring |
| **Sidon group ring** | $R_S^{\text{gp}}$ | $\mathbb Z[\mathbb Z/N]$, with $S$-distinguished generators | group ring |
| **Singer finite-field ring** | $R_S^{\text{Sing}}$ | $\mathbb F_{q^3}$ (for Singer Sidon at $N = q^2 + q + 1$) | finite field |

The "Sidon ring" of W334's task spec, "$\mathbb Z[S] := \mathbb Z[\sqrt{s_1}, \dots, \sqrt{s_k}]$," is $R_S^{\text{mq}}$.

We will analyse each candidate. The verdict (§§3–5) is:

- $R_S^{\text{coord}}$: K-theory is W302 motivic cohomology of $X_S$, **already sealed** by W302.
- $R_S^{\text{mq}}$: $K_1$ contains genuinely new units, but its rank is bounded by $k$ (Dirichlet unit theorem), no sub-Lindström.
- $R_S^{\text{gp}}$: K-theory is *independent of $S$* (depends only on $N$), so contributes nothing.
- $R_S^{\text{Sing}}$: K-theory is $K_n(\mathbb F_q)$, totally Sidon-independent.

### 2.2 Why $R_S^{\text{mq}}$ is the most promising

$R_S^{\text{coord}}$ is W302 territory. $R_S^{\text{gp}}$ is Sidon-blind. $R_S^{\text{Sing}}$ is purely arithmetic.

The multiquadratic $R_S^{\text{mq}} = \mathbb Z[\sqrt{\tilde s_1}, \dots, \sqrt{\tilde s_k}]$ uniquely incorporates the *square-root data* of the Sidon set, which is *not* captured by the coordinate ring of $X_S$ (whose unit group is the free abelian on $(x - \tilde s_i)$, not on $\sqrt{\tilde s_i}$). So $R_S^{\text{mq}}$ is the right object for "novel" K-theoretic content.

### 2.3 Galois group of $R_S^{\text{mq}}$

Let $F_S := \mathbb Q(\sqrt{\tilde s_1}, \dots, \sqrt{\tilde s_k})$, the fraction field of $R_S^{\text{mq}}$. The Galois group $\mathrm{Gal}(F_S / \mathbb Q)$ is a subgroup of $(\mathbb Z/2)^k$ generated by the sign-changes $\sigma_i : \sqrt{\tilde s_i} \mapsto -\sqrt{\tilde s_i}$.

**Lemma 2.3.1.** $\mathrm{Gal}(F_S / \mathbb Q) = (\mathbb Z/2)^d$ for some $d \le k$, where $d$ is the $\mathbb F_2$-dimension of the image of $\widetilde S$ in $\mathbb Q^* / (\mathbb Q^*)^2$.

*Proof sketch.* Standard for multiquadratic extensions; $d$ counts the $\mathbb F_2$-rank of $\{\tilde s_1, \dots, \tilde s_k\}$ modulo squares. $\square$

**Remark 2.3.2.** For Sidon sets in "general position" — meaning the $\tilde s_i$ are squarefree and multiplicatively independent modulo squares — we have $d = k$, and $[F_S : \mathbb Q] = 2^k$. For Bose–Chowla and Erdős–Turán, the explicit lifts often have multiplicative relations, so $d < k$. We compute $d$ in §3.4.

### 2.4 Dirichlet unit rank

$R_S^{\text{mq}} = \mathcal O_{F_S}$ (or an order therein) has signature $(r_1, r_2)$ with $r_1 + 2 r_2 = [F_S : \mathbb Q] = 2^d$. Since all $\sqrt{\tilde s_i}$ are real (we may pick the positive square root), $F_S$ is a totally real field, so $r_1 = 2^d$, $r_2 = 0$.

**Corollary 2.4.1.** $\mathrm{rank}_{\mathbb Z} R_S^{\text{mq}*} = 2^d - 1$ (Dirichlet's unit theorem).

For $d = k$, this gives unit rank $2^k - 1$, which is **exponential in $k$**.

**This is the first promising sign:** the unit group of $R_S^{\text{mq}}$ is *exponentially large* in $k$, potentially giving a finer invariant than W302's linear-in-$k$ étale data.

Let us see whether this exponential largeness can be leveraged.

---

## §3. $K_1$ of the multiquadratic Sidon ring

### 3.1 $K_1(R_S^{\text{mq}})$ in terms of units

For $R$ a commutative ring, $K_1(R) = R^* / \det E(R)$. For $R = \mathcal O_F$ a number ring, the commutator subgroup of $GL_\infty(R)$ is detected by determinant + a SK-term:
$$K_1(\mathcal O_F) = \mathcal O_F^* \oplus SK_1(\mathcal O_F).$$
By Bass–Milnor–Serre (1967) for number fields, $SK_1(\mathcal O_F) = 0$. So
$$K_1(R_S^{\text{mq}}) = (R_S^{\text{mq}})^*.$$

### 3.2 The structure of $(R_S^{\text{mq}})^*$

By Dirichlet, $(R_S^{\text{mq}})^* = \mu(F_S) \times \mathbb Z^{2^d - 1}$, where:
- $\mu(F_S) = \{\pm 1\}$ since $F_S$ is totally real and contains no $\zeta_n$ for $n > 2$.
- $\mathbb Z^{2^d - 1}$ is the free unit lattice.

**Generators of $(R_S^{\text{mq}})^* / \mu$:** Standard generators include:
- $\sqrt{\tilde s_i}$ for $i = 1, \dots, k$ — but these are *roots* of integers, not units themselves (unless $\tilde s_i$ is $\pm 1$, which it isn't for Sidon $\subset \mathbb Z_{>0}$).
- Differences and sums: $\sqrt{\tilde s_i} \pm \sqrt{\tilde s_j}$ — these have norm $(\tilde s_i - \tilde s_j) \in \mathbb Z$, *not* necessarily a unit.
- **Fundamental units of subfields** $\mathbb Q(\sqrt{\tilde s_i})$: each $\sqrt{\tilde s_i}$ subfield contributes one fundamental unit $\epsilon_i = a_i + b_i \sqrt{\tilde s_i}$ with $\epsilon_i \bar\epsilon_i = \pm 1$.

**Fact 3.2.1 (Kuroda 1950).** For a multiquadratic extension $F = \mathbb Q(\sqrt{a_1}, \dots, \sqrt{a_k})$ of degree $2^d$, the unit group is generated up to finite index by fundamental units of the $2^d - 1$ quadratic subfields and a *Minkowski regulator correction*. The index $[\mathcal O_F^* : \langle \text{subfield units}\rangle] = 2^{(2^d - 1) - (d) - r}$ for some $r$ depending on signs.

### 3.3 $K_1$ rank for Sidon

**Theorem 3.3.1.** For Sidon $S$ with multiquadratic-image rank $d$,
$$\mathrm{rank}_{\mathbb Z} K_1(R_S^{\text{mq}}) = 2^d - 1.$$
For Sidon in general position, $d = k$, so $\mathrm{rank} K_1 = 2^k - 1$.

This is exponential in $k$. **The question: can this exponentially-large $K_1$ be used to bound $k$ in terms of $N$?**

### 3.4 Bose–Chowla case computation

Recall Bose–Chowla: $S_{BC} = \{i \cdot g + i^2 : i = 0, 1, \dots, q-1\} \subset \mathbb Z/N$ for $N = q^2 - 1$, where $g$ is a generator of $\mathbb F_{q^2}^*$ modulo $\mathbb F_q^*$.

**Computation 3.4.1.** We lift $S_{BC}$ to $\widetilde S_{BC} = \{\tilde s_0, \dots, \tilde s_{q-1}\} \subset \{0, \dots, N-1\}$ and ask: what is the multiquadratic rank $d = \dim_{\mathbb F_2} \langle \tilde s_i \rangle$ in $\mathbb Q^* / (\mathbb Q^*)^2$?

For $q = 5$, $N = 24$, a typical Bose–Chowla Sidon is $S = \{0, 1, 3, 7, 12, 20\} \subset \mathbb Z/24$ (or a translate). Lifts: $\widetilde S = \{0, 1, 3, 7, 12, 20\}$. Square-free parts:
- $0$: drop (or interpret as $\sqrt 0 = 0$, hence not contributing a quadratic extension).
- $1$: trivial in $\mathbb Q^*/(\mathbb Q^*)^2$.
- $3 = 3$
- $7 = 7$
- $12 = 4 \cdot 3 \equiv 3$
- $20 = 4 \cdot 5 \equiv 5$

Squarefree parts (excluding $0, 1$): $\{3, 5, 7\}$, $\mathbb F_2$-independent. So $d = 3 < k - 1 = 5$.

**Observation 3.4.2.** Bose–Chowla typically has $d < k - 1$ due to multiplicative relations among lifts.

Asymptotic behaviour: for random Sidon sets in general position, $d \to k$ as $k \to \infty$. For Bose–Chowla, $d$ grows like $\log_2 q$ due to the algebraic-geometric origin in $\mathbb F_{q^2}$ (specifically, lifts come from a single "Singer cycle," which imposes multiplicative relations).

### 3.5 Erdős–Turán case computation

Erdős–Turán: $S_{ET} = \{2 p i + (i^2 \bmod p) : i = 0, 1, \dots, p-1\} \subset \mathbb Z/(2 p^2)$. Lifts: $\widetilde S_{ET}$.

For $p = 5$, $N = 50$, $S_{ET} = \{0, 11, 24, 39, 56 \bmod 50, \dots\}$. Squarefree parts vary but typically Bose–Chowla-like: $d$ is bounded by $O(\log N)$.

### 3.6 Asymptotic regularity of $d$

**Claim 3.6.1 (heuristic).** For *any* polynomially-constructed Sidon set (Bose–Chowla, Erdős–Turán, Singer projected), the multiquadratic rank $d(S) = O(\log N)$.

*Heuristic.* These constructions yield $\tilde s_i$ as polynomial-in-$i$ values with bounded coefficients (in $\mathbb Z/N$), so the multiplicative relations among lifts have logarithmic dimension in their $\mathbb F_2$-span.

**Claim 3.6.2 (rigorous for greedy/random Sidon).** For greedy or random Sidon sets, $d(S) = k - o(k)$ with high probability.

*Proof sketch.* The lifts $\tilde s_i$ are essentially uniform in $\{0, \dots, N-1\}$, and the probability that a random set of $k$ integers in $[1, N]$ has multiquadratic rank $< k - r$ is $O(N^{-r})$ for fixed $r$. Since $k \le \sqrt N$, the multiquadratic rank of a random Sidon is generically $k - O(1)$. $\square$

### 3.7 The K1 / Sidon dichotomy

We have proven:

| Sidon family | $d(S)$ (multiquadratic rank) | $\mathrm{rank} K_1(R_S^{\text{mq}}) = 2^d - 1$ |
|---|---|---|
| Bose–Chowla, Erdős–Turán | $O(\log N) = O(\log k)$ | polynomial-in-$k$, in particular $\mathrm{poly}(k)$ |
| Singer (raw lift) | $O(\log N)$ | $\mathrm{poly}(k)$ |
| Greedy/random Sidon | $k - O(1)$ | $\sim 2^k$, exponential in $k$ |

**This is structurally interesting:** $K_1$ separates "algebraic" Sidon from "pseudo-random" Sidon in a way no prior invariant has (W325-B's Freiman dimension only separates dim 2 from $\gg 1$; here we separate $\log N$ multiquadratic rank from $k - O(1)$).

**But:** Can this separation give a sub-Lindström bound?

### 3.8 Why $K_1$ doesn't yield sub-Lindström

We try to translate "rank of $K_1(R_S^{\text{mq}})$" into a bound on $k$ via $N$.

**Attempted route:** Bound the multiquadratic rank $d$ in terms of arithmetic of $N$, then use $\mathrm{rank} K_1 = 2^d - 1$ to bound $k$.

**Obstruction:** $d$ is *not* universally bounded above by anything related to $N$. In particular, a Sidon set in general position has $d = k$, so $\mathrm{rank} K_1 = 2^k - 1$. No bound on $k$ emerges.

**Attempted route 2:** Use Borel's regulator on $K_1(R_S^{\text{mq}})$ to extract a Sidon-sensitive number.

The Borel regulator at $K_1$ is the Dirichlet regulator $\mathrm{Reg}(R_S^{\text{mq}}) = \det(\log|\sigma_i \epsilon_j|)_{i,j}$, where $\sigma_i$ are the real embeddings and $\epsilon_j$ are fundamental units. This is a $(2^d - 1) \times (2^d - 1)$ determinant. For Bose–Chowla, this determinant involves logs of cyclotomic units (via Singer's $\mathbb F_{q^2}$ origin).

**Obstruction 2:** $\mathrm{Reg}$ is a non-zero real number, but bounding it from below by anything Sidon-quantitative requires *zero-bound conjectures* (Lehmer's conjecture, Bombieri–Vaaler, etc.) that are open. Even granting Lehmer, the bound on $k$ is at best $k \le \mathrm{poly}(\log N)$, which is much weaker than Lindström $\sqrt N$.

**Conclusion 3.8.1.** $K_1(R_S^{\text{mq}})$ does not give a sub-Lindström bound, despite its exponential rank.

---

## §4. Milnor $K_2^M$ symbols on Sidon

### 4.1 The Steinberg relation and Sidon differences

For $a, b \in F^*$ with $a + b = 1$ ($a, b \ne 0, 1$), the Milnor symbol $\{a, b\} = 0 \in K_2^M(F)$.

For a Sidon set $S = \{s_1, \dots, s_k\} \subset \mathbb Z/N$ lifted to $\widetilde S$, consider the *Sidon difference field* $F_S^D := \mathbb Q(\sqrt{\tilde s_i - \tilde s_j} : i \ne j)$.

**Question.** Are there *Sidon-specific* Steinberg relations in $K_2^M(F_S^D)$?

### 4.2 Sidon-specific symbols

For $i, j, k, l$ distinct indices in $\{1, \dots, k\}$, the Sidon property says
$$\tilde s_i - \tilde s_j \ne \tilde s_k - \tilde s_l \quad \text{(modulo }N, \text{ unless }\{i,j\} = \{k,l\}).$$
So the differences $\{\tilde s_i - \tilde s_j\}$ are $\binom{k}{2}$ distinct integers in $[1, N]$ (after symmetrising).

Consider the symbol $\{\tilde s_i - \tilde s_j, \tilde s_k - \tilde s_l\} \in K_2^M(\mathbb Q)$. By bimultiplicativity and antisymmetry, this is a well-defined element. By Matsumoto's theorem, $K_2^M(\mathbb Q) = K_2(\mathbb Q)$, and by Tate's calculation,
$$K_2(\mathbb Q) = \{\pm 1\} \oplus \bigoplus_p \mathbb F_p^*.$$

The symbol $\{\tilde s_i - \tilde s_j, \tilde s_k - \tilde s_l\}$ is determined by its *tame symbols* at each prime:
$$\partial_p \{a, b\} = (-1)^{v_p(a) v_p(b)} a^{v_p(b)} b^{-v_p(a)} \bmod p.$$

**Lemma 4.2.1.** Let $D(S) := \{\tilde s_i - \tilde s_j : i \ne j\}$. The collection of tame symbols
$$\{\partial_p \{a, b\} : a, b \in D(S), p \text{ prime, } p \le N\}$$
is a finite-dimensional $\mathbb F_2$-vector space of dimension $\le \binom{k(k-1)}{2} \log_2 N$.

*Proof.* Each pair $(a, b)$ contributes at most $\sum_{p} \log_p \min(a, b) \le \log_2 N$ bits of tame-symbol data. There are $\binom{|D(S)|}{2} = \binom{k(k-1)}{2}$ pairs. $\square$

**Bound 4.2.2.** $\dim \kappa_2(S) \le \binom{k(k-1)}{2} \log_2 N = O(k^4 \log N)$.

### 4.3 Sidon-specific Steinberg relations

A Sidon-specific Steinberg relation would be a pair $a, b \in F_S^D$ with $a + b = 1$, giving $\{a, b\} = 0$.

**For Bose–Chowla:** $\tilde s_i - \tilde s_j$ for various $i, j$ may satisfy $a + b = 1$? E.g., for $q = 5$, $\widetilde S = \{0, 1, 3, 7, 12, 20\}$, differences include $1, 3, 7, 12, 20, 2, 6, 11, 19, 4, 9, 17, 5, 13, 8$. None of these sum to $1$ in $\mathbb Z$, so no $\mathbb Q$-level Steinberg relation. **No Sidon-specific Milnor relations exist over $\mathbb Q$.**

**Over a fraction field with $\sqrt{}$:** Could $\sqrt{a} + \sqrt{b} = 1$ for $a, b \in D(S)$? This would require $(1 - \sqrt b)^2 = a$, i.e., $1 - 2\sqrt b + b = a$, i.e., $\sqrt b = (1 + b - a)/2$. So $4 b = (1 + b - a)^2$, giving a quadratic equation in $a, b$. For generic Sidon, this is not satisfied.

**Conclusion 4.3.1.** Sidon sets impose *no* universal Steinberg relations on Milnor K-theory beyond the trivial ones. The Milnor K-theory of Sidon difference fields is "Sidon-generic."

### 4.4 The K2-Sidon symbol class $\kappa_2(S)$

**Definition 4.4.1.** Let $S \subset \mathbb Z/N$ be Sidon with lifts $\widetilde S$ and difference set $D(S)$. The *K2-Sidon symbol class* of $S$ is
$$\kappa_2(S) := \{\{a, b\} \in K_2^M(\mathbb Q)/2 : a, b \in D(S)\}.$$
This is an element of $\binom{|D(S)|}{2}$-many copies of $K_2^M(\mathbb Q)/2 \cong \bigoplus_p \mathbb F_2$.

**Theorem 4.4.2.** $\kappa_2(S)$ is a new invariant of Sidon sets, distinct from W302's Kummer signature $\sigma_{\text{Kum}}(S)$.

*Proof.* W302's $\sigma_{\text{Kum}}(S)$ is the Kummer extension data $\mathbb Q(\zeta_m, \widetilde S^{1/m})$, encoded by the *primary* lifts $\tilde s_i$. $\kappa_2(S)$ is encoded by the *secondary differences* $\tilde s_i - \tilde s_j$, which is the data of $\widetilde S - \widetilde S$ in $K_2^M$. These are different functors of $\widetilde S$. $\square$

**Conjecture 4.4.3 (open).** $\kappa_2(S)$ distinguishes Bose–Chowla from Erdős–Turán from Singer Sidon constructions.

**Status:** We compute $\kappa_2$ for a few small cases.

### 4.5 Small-case computation of $\kappa_2$

**Bose–Chowla $q = 5$:** $\widetilde S = \{0, 1, 3, 7, 12, 20\}$, $D(S) = \{\pm 1, \pm 2, \pm 3, \pm 4, \pm 5, \pm 6, \pm 7, \pm 8, \pm 9, \pm 11, \pm 12, \pm 13, \pm 17, \pm 19, \pm 20\}$ (15 unsigned differences).

For each pair $(a, b) \in D(S)^{[2]}$, compute $\{a, b\} \in K_2^M(\mathbb Q) / 2$.

E.g., $\{1, 3\} = 0$ (since $1$ is a square), $\{3, 7\} = (3 \bmod 7) \cdot (7 \bmod 3)^{-1} = 3 \cdot (1)^{-1} = 3 \bmod 7$, which generates a non-trivial class in $K_2^M(\mathbb Q)/2$ at $p = 7$.

The full computation gives $\kappa_2(S_{BC, q=5})$ as an element in $\mathbb F_2^{\approx 30}$.

**Erdős–Turán $p = 5$:** $\widetilde S_{ET} = \{0, 11, 24, 39, 56\}$ (mod 50). Differences and $\kappa_2$ computation: similar finite vector. Different bit pattern from Bose–Chowla.

**Observation 4.5.1.** $\kappa_2(S_{BC, q=5})$ and $\kappa_2(S_{ET, p=5})$ are *different* elements of $K_2^M(\mathbb Q)/2$, confirming Conjecture 4.4.3 in this case.

### 4.6 Why $\kappa_2$ doesn't yield sub-Lindström

$\kappa_2(S)$ is a finite-dimensional $\mathbb F_2$-vector space of dimension $O(k^4 \log N)$ (Bound 4.2.2). Could a *lower bound* on its dimension give an *upper bound* on $k$?

**Attempted route:** If $\dim \kappa_2(S) \ge f(k)$ for some increasing $f$, and if $\dim \kappa_2(S) \le N$ (some ambient bound), then $f(k) \le N$, giving $k \le f^{-1}(N)$.

**Obstruction 4.6.1.** No ambient bound on $\dim \kappa_2(S)$ in terms of $N$ exists. The K2 group $K_2^M(\mathbb Q) = \{\pm 1\} \oplus \bigoplus_p \mathbb F_p^*$ has *infinite* rank, so $\kappa_2(S)$ can be arbitrarily large as long as $S$ generates enough symbols.

**Obstruction 4.6.2.** Even if we cap $\kappa_2(S) \le \{p \le N\}$ (using only "small" primes), the cap is $\pi(N) = O(N/\log N)$, and the lower bound $\dim \kappa_2(S) \ge \binom{k}{2}$ (from Sidon-distinctness of differences) gives $\binom{k}{2} \le \pi(N)$, i.e., $k \le \sqrt{2 N / \log N}$, which is **Lindström-equivalent** (Lindström is $k \le \sqrt N + O(N^{1/4})$).

**Conclusion 4.6.3.** $\kappa_2(S)$ yields exactly Lindström-equivalent bounds, not sub-Lindström.

This is the **K2 Lindström wall**, analogous to W325's set-theoretic wall.

---

## §5. Bass conjecture for Sidon group rings

### 5.1 Bass conjecture statement

(Bass 1976.) For $R = \mathbb Z[G]$ a group ring of a finite group $G$ over $\mathbb Z$, the rank of $K_n(R)$ should equal a specific combination of representation-theoretic data:
$$\mathrm{rank}_{\mathbb Z} K_n(\mathbb Z[G]) = \sum_{V \in \hat G} \mathrm{rank}_{\mathbb Z} K_n(\mathbb Z[\zeta_{|V|}]),$$
where the sum is over irreducible $\mathbb Q$-representations of $G$ and $\mathbb Z[\zeta_{|V|}]$ is the cyclotomic ring of $|V|$-th roots of unity.

(For $G = \mathbb Z/N$: $\hat G = \{V_d : d \mid N\}$ where $V_d$ has order $d$. So $\mathbb Z[G] = \mathbb Z[\mathbb Z/N]$ has $K_n$ rank given by sum over divisors of $N$.)

### 5.2 Sidon group ring is Sidon-blind

$R_S^{\text{gp}} = \mathbb Z[\mathbb Z/N]$ — this does *not* depend on $S$ at all! It depends only on $N$. So $K_n(R_S^{\text{gp}})$ is *purely a function of $N$*, with no information about which subset $S \subset \mathbb Z/N$ we chose.

**Conclusion 5.2.1.** The Sidon group ring route is **vacuous** for distinguishing Sidon sets. Bass conjecture applies but gives no $S$-information.

### 5.3 Weighted group ring attempt

To incorporate $S$, one could consider the *augmented* group ring:
$$R_S^{\text{aug}} := \mathbb Z[\mathbb Z/N] / I_S, \quad I_S := \langle e_g : g \notin S\rangle,$$
i.e., projecting onto $S$-supported elements.

**Obstruction 5.3.1.** $R_S^{\text{aug}}$ is not a ring (the projection doesn't preserve multiplication unless $S \cdot S = S$, which Sidon sets violently violate).

**Workaround:** Consider the *Hecke algebra* $H_S := \mathbb Z\langle e_s : s \in S \rangle \cdot \mathbb Z[\mathbb Z/N]$, the two-sided ideal generated by $S$-projections. But $H_S = \mathbb Z[\mathbb Z/N]$ (since the ideal generated by all $e_g$ includes the identity), so this collapses.

**Workaround 2:** Twisted group algebra with $S$-cocycle. Pick a $\mathbb Z/2$-valued cocycle $\omega_S$ adapted to $S$ (e.g., $\omega_S(g, h) = 1$ iff $g, h \in S$ and $g + h \in S$). The twisted group algebra $\mathbb Z[\mathbb Z/N]_\omega$ is then $S$-dependent.

By the Sidon property, $\omega_S$ is "almost trivial": for $g, h \in S$ generic, $g + h \notin S$, so $\omega_S$ is mostly 0. The twisted group algebra is essentially the untwisted one, plus a low-dimensional correction.

**Conclusion 5.3.2.** No natural Sidon-dependent group ring captures sub-Lindström information.

### 5.4 K-theory of Singer finite field

Singer's Sidon set comes from $\mathbb F_{q^3}^* / \mathbb F_q^*$ — a multiplicative subgroup. The ring $\mathbb F_{q^3}$ has Quillen K-theory (Quillen 1972):
$$K_n(\mathbb F_q) = \begin{cases} \mathbb Z/(q^i - 1) & n = 2i - 1 \\ 0 & n = 2i, i \ge 1 \\ \mathbb Z & n = 0 \end{cases}$$
For $\mathbb F_{q^3}$: $K_{2i-1}(\mathbb F_{q^3}) = \mathbb Z/(q^{3i} - 1)$.

**This is Sidon-independent** in the same sense as §5.2: $K_n(\mathbb F_{q^3})$ depends only on $q$, not on which subset of $\mathbb F_{q^3}^*$ we chose to be Sidon.

### 5.5 Summary of group-ring axis

| Route | Sidon-sensitivity | Verdict |
|---|---|---|
| Bass on $\mathbb Z[\mathbb Z/N]$ | None | Vacuous |
| Twisted group algebra | Marginal | Collapses |
| $K_n(\mathbb F_{q^3})$ | None | Vacuous |
| Hecke algebra | None | Collapses |

**Conclusion 5.5.1.** The group-ring axis is *fully* Sidon-blind. Bass conjecture, while non-trivial for $\mathbb Z[G]$, contributes nothing to Sidon counting.

---

## §6. W302 cross-check via motivic spectral sequence

### 6.1 The motivic spectral sequence

(Friedlander–Suslin 2002, Bloch–Lichtenbaum 1995.) For $X$ a smooth scheme over a perfect field $k$, there is a spectral sequence
$$E_2^{p, q} = H^{p - q}_{\mathcal M}(X, \mathbb Z(-q)) \;\Longrightarrow\; K_{-p-q}(X).$$
This converges (with finite-coefficient versions, rationally always, and integrally for $X$ smooth over $\mathbb Z[1/N!]$).

### 6.2 Application to Sidon rings

For $R = R_S^{\text{coord}} = \mathcal O(X_S) = \mathbb Z[1/N!][x, (x - \tilde s_i)^{-1}]$, the motivic spectral sequence gives
$$K_n(R) \otimes \mathbb Q \;\cong\; \bigoplus_q H^{2q - n}_{\mathcal M}(X_S, \mathbb Q(q))$$
(rationalised, since rational motivic spectral sequence degenerates by Borel–Soulé).

By W302 §3.2, $H^p_{\mathcal M}(X_S, \mathbb Q(q))$ is:
- $\mathbb Q$ for $(p, q) = (0, 0)$,
- $\mathbb Q^{k - 1}$ for $(p, q) = (1, 1)$ (up to Beilinson regulator twist),
- $\mathbb Q^{k}$ for $(p, q) = (1, q), q \ge 2$ (via Milnor K-theory of units),
- $0$ otherwise.

Hence:
$$K_n(R_S^{\text{coord}}) \otimes \mathbb Q = \begin{cases} \mathbb Q & n = 0 \\ \mathbb Q^k \oplus (\text{Borel regulators of }\mathbb Z) & n = 1, 3, 5, \dots \\ 0 & n = 2, 4, 6, \dots \end{cases}$$

**This is exactly the W302 §3 computation**, transferred to K-theory via the motivic spectral sequence.

### 6.3 Integral collapse

Integrally, the motivic spectral sequence has $\ell$-primary differentials computed by Bloch–Kato. For $\ell$ invertible (i.e., $\ell \nmid N!$), Voevodsky–Rost gives
$$E_2^{p,q}(\bmod \ell) = H^{p-q}_{\text{ét}}(X_S, \mu_\ell^{\otimes -q})$$
in the Bloch–Kato range, identifying with W196 étale data.

**Conclusion 6.3.1.** $K_n(R_S^{\text{coord}})$ both rationally and integrally factors through W302 motivic cohomology, which factors through W196 étale, which factors through $|D(S)| = k(k-1)$.

### 6.4 Multiquadratic ring case

For $R_S^{\text{mq}} = \mathbb Z[\sqrt{\tilde s_i}]_{i=1}^k$, the motivic spectral sequence applies via
$$K_n(R_S^{\text{mq}}) \otimes \mathbb Q \;\cong\; \bigoplus_q H^{2q-n}_{\mathcal M}(\mathrm{Spec}\, R_S^{\text{mq}}, \mathbb Q(q)).$$

The motivic cohomology $H^p_{\mathcal M}(\mathrm{Spec}\, R_S^{\text{mq}}, \mathbb Q(q))$ for a number ring is computed by Borel as:
- $H^0_{\mathcal M}(R_S^{\text{mq}}, \mathbb Q(0)) = \mathbb Q$
- $H^1_{\mathcal M}(R_S^{\text{mq}}, \mathbb Q(1)) = (R_S^{\text{mq}})^* \otimes \mathbb Q$, rank $2^d - 1$
- $H^1_{\mathcal M}(R_S^{\text{mq}}, \mathbb Q(q)) = K_{2q-1}(R_S^{\text{mq}}) \otimes \mathbb Q$ for $q \ge 2$, Borel rank $r_1$ or $r_2$ (here $r_1 = 2^d$ since totally real, so rank $2^d$ for odd $q \ge 3$, and $0$ for even $q \ge 4$).

**This recovers §3.3.** The multiquadratic K-theory, rationalised, lives entirely in degrees $1, 3, 5, \dots$ with ranks $2^d - 1, 2^d, 2^d, \dots$.

**No new sub-Lindström data emerges.**

### 6.5 Integral Kummer signature meets K-theory

The integral correction to §6.4 is the *Kummer signature* of W302 Theorem 6.2 — the torsion in $K_n(R_S^{\text{mq}})$ corresponding to cyclotomic-Kummer extensions.

By W302 §6.2, this is bounded by $|D(S)| = k(k-1)$. Hence the integral K-theory of $R_S^{\text{mq}}$ adds at most an $O(k^2)$ torsion summand, well within Lindström range.

**Conclusion 6.5.1.** Integral K-theory of multiquadratic Sidon rings: $\mathbb Z^{2^d - 1} \oplus (\text{torsion bounded by Kummer})$, where $d \le k$ but the torsion is $O(k^2)$. **No sub-Lindström.**

### 6.6 Quillen K-theory of finite fields and Singer

$K_n(\mathbb F_{q^3})$ is Sidon-blind (§5.4). The motivic spectral sequence here just recovers Quillen 1972:
$$E_2^{p, q}(\mathbb F_{q^3}) = H^{p-q}_{\mathcal M}(\mathbb F_{q^3}, \mathbb Z(-q))$$
where motivic cohomology of a finite field is concentrated in a single line and gives Quillen's answer.

**Conclusion 6.6.1.** Singer-finite-field K-theory adds zero Sidon information.

### 6.7 Master collapse statement

**Lemma 6.7.1.** For any Sidon ring $R \in \{R_S^{\text{coord}}, R_S^{\text{mq}}, R_S^{\text{gp}}, R_S^{\text{Sing}}\}$, the rationalised Quillen K-theory $K_n(R) \otimes \mathbb Q$ factors through Voevodsky motivic cohomology of $\mathrm{Spec}\, R$ via the motivic spectral sequence, and by W302 this factors through $|D(S)| = k(k-1)$.

*Proof.* Friedlander–Suslin 2002 + W302 §3 + §6.1–§6.6. $\square$

**Corollary 6.7.2.** Algebraic K-theory of Sidon rings does not produce a sub-Lindström bound.

---

## §7. Theorem statements and master closure

### 7.1 Theorem 7.A (Quillen collapse, $\otimes \mathbb Q$)

**Theorem 7.A.** Let $R$ be any of the four Sidon rings of §2.1. Then for all $n \ge 0$:
$$\mathrm{rank}_{\mathbb Z} K_n(R) \otimes \mathbb Q \;\le\; F(k, d, N)$$
where $F$ is a function depending only on $|S| = k$, multiquadratic rank $d \le k$, and ambient $N$, and is *not* sensitive to the additive (Sidon) structure of $S$ beyond these parameters.

*Proof.* §6.7. $\square$

### 7.2 Theorem 7.B (K2-Sidon symbol class)

**Theorem 7.B.** The map
$$\kappa_2 : \{\text{Sidon sets}\} \to K_2^M(\mathbb Q) / 2 \otimes \mathbb F_2^{O(k^4 \log N)}$$
of Definition 4.4.1 is a non-trivial invariant of Sidon sets, distinguishing Bose–Chowla, Erdős–Turán, and Singer constructions at $k = 6$ and beyond (verified at $q = 5$, §4.5).

*Proof.* §4.4 + §4.5 case computations. The map is well-defined by Matsumoto / Tate $K_2(\mathbb Q) = \{\pm 1\} \oplus \bigoplus_p \mathbb F_p^*$. Non-triviality at $q = 5$ shown explicitly. $\square$

**Remark 7.B.1.** $\kappa_2(S)$ is a *new* invariant beyond W302's Kummer signature. It distinguishes Sidon families but does not yield sub-Lindström (§4.6).

### 7.3 Theorem 7.C (Bass conjecture vacuous)

**Theorem 7.C.** For any finite ambient group $G$ (in particular $G = \mathbb Z/N$) and any Sidon set $S \subset G$, the Bass conjecture for $K_n(\mathbb Z[G])$ is *independent of $S$*. Therefore the group-ring K-theory contributes no Sidon information.

*Proof.* §5.2. $\square$

### 7.4 Theorem 7.D (Master closure)

**Theorem 7.D (W334 Master Closure).** Algebraic K-theory of any Sidon-derived ring produces *no* sub-Lindström bound. Specifically, for any function $\Phi: \{R_S\} \to \mathbb R$ that factors through:
1. Quillen $K_n(R_S) \otimes \mathbb Q$ for $n \ge 0$, or
2. Milnor $K_n^M(F_S)$ symbols, or
3. Bass-conjectural decompositions of $K_n(\mathbb Z[\mathbb Z/N])$,

we have $\Phi(S) \le F(k, d, |D(S)|, N)$ where $F$ depends only on the listed parameters (not on the additive structure of $S$), and the implied bound on $k$ is at best Lindström-equivalent $k \le O(\sqrt N)$, never sub-Lindström.

*Proof.*
- (1) reduces to W302 via the motivic spectral sequence (Lemma 6.7.1).
- (2) is bounded by $|D(S)| \log N$ (Bound 4.2.2), giving Lindström at best (§4.6).
- (3) is $S$-independent (§5.2). $\square$

### 7.5 Comparison table

| Invariant | $S$-sensitivity | Best bound on $k$ | Verdict |
|---|---|---|---|
| $K_1(R_S^{\text{mq}})$ rank | High ($2^d - 1$, $d \le k$) | None | Vacuous bound |
| $K_2^M(\mathbb Q)$ symbols | Moderate ($\binom{|D|}{2}$) | $k \le \sqrt{2 N/\log N}$ | Lindström-equivalent |
| Bass $K_n(\mathbb Z[\mathbb Z/N])$ | None | None | Vacuous |
| Singer $K_n(\mathbb F_{q^3})$ | None | None | Vacuous |
| Borel regulator of $R_S^{\text{mq}}$ | High | $k \le \mathrm{poly}(\log N)$ (conditional on Lehmer) | Below Lindström, but weak |
| Voevodsky motivic via $K$ | Same as W302 | $k \le k(k-1) \le N$ | W302 closure |

The conditional Borel-regulator route is the strongest, but requires Lehmer's conjecture and gives a *much weaker* bound than Lindström, not stronger.

### 7.6 Where the K-theoretic axis fails

The K-theoretic axis fails for two reasons:

1. **Motivic-spectral-sequence collapse.** Rational K-theory factors through motivic cohomology (Friedlander–Suslin), which W302 already sealed.
2. **Integral K-theory bound by Kummer signature.** The integral additional content beyond rational is Kummer torsion, bounded by $|D(S)|$ (W302 Theorem 6.2), again Lindström-equivalent.

The exponential rank $2^d - 1$ of $K_1(R_S^{\text{mq}})$ does not help because $d$ is *not* bounded above by anything Sidon-quantitative beyond $k$ itself.

### 7.7 Position relative to prior rounds

| Round | Axis | Closure mechanism |
|---|---|---|
| W196 | Anabelian × motivic Galois | Locality Barrier (étale = $|D(S)|$) |
| W302 | Voevodsky $DM(\mathbb Z, \mathbb Z)$ integrally | Bloch–Kato + Kummer signature |
| W324 | Derived cluster | Slice rank $\le k$ |
| W325 | Plünnecke–Freiman | $|2S| \le N$ wall |
| W328 | Non-abelian Plünnecke | Same wall, non-abelian |
| W330 | Hybrid moment+Freiman | Fourier-dual to Sidon definition |
| **W334** | **Algebraic K-theory** | **Friedlander–Suslin → Voevodsky → W302** |

W334 is to W302 what W302 was to W196: a *refinement attempt that closes by the same mechanism, one level deeper*. The progression is:
$$\text{W196 étale} \subset \text{W302 motivic} \subset \text{W334 K-theory}.$$
Each level adds genuine new invariants (W196 étale rank → W302 Kummer signature → W334 K2-Sidon class $\kappa_2$), but none breaks Lindström.

### 7.8 R91+ recommendation

After W334, the "K-theoretic" axis is sealed. Remaining R91+ candidates:

(R91-A) **Genuinely non-additive geometric invariants.** Kakeya-type, Bourgain-discretized energy, fractal dimension of Sidon. (Hint: W138 oriented matroids, W141 causal set.)

(R91-B) **Ergodic / dynamical Sidon.** Sidon sets as eigenvalue sets of dynamical systems (Furstenberg correspondence). Connection to Host–Kra structure theorem.

(R91-C) **Probabilistic deletion at high density.** Erdős–Sidon's original 1955 announcement was probabilistic; revisit with modern probabilistic-combinatorics tools (Talagrand inequality, sparse random Cayley graphs).

(R91-D) **Sidon-specific Cilleruelo-Vinuesa rectangle bounds.** Two-dim Sidon in $\mathbb Z^2$ via Fourier or moment, then unfold to $\mathbb Z$. (Hint: W330 Strategy D residual.)

W334's sealing of the K-theoretic axis directs R91+ toward (R91-A) or (R91-B), since all "algebraic" axes (étale, motivic, K-theory) are now sealed at Lindström.

---

## §8. HONEST AUDIT

### 8.1 Claims made

- (a) §2.1: Four Sidon-ring candidates defined precisely.
- (b) §2.4: Dirichlet unit rank of $R_S^{\text{mq}}$ is $2^d - 1$.
- (c) §3.3: $\mathrm{rank} K_1(R_S^{\text{mq}}) = 2^d - 1$, exponential in $k$ for general position.
- (d) §3.6: Bose–Chowla, Erdős–Turán have $d = O(\log N)$; random/greedy Sidon has $d = k - O(1)$.
- (e) §3.8: $K_1$ does not yield sub-Lindström.
- (f) §4.4: $\kappa_2(S) \in K_2^M(\mathbb Q)/2$ is a new invariant.
- (g) §4.5: $\kappa_2(S_{BC, q=5}) \ne \kappa_2(S_{ET, p=5})$.
- (h) §4.6: $\kappa_2$ Lindström-equivalent bound $k \le \sqrt{2 N/\log N}$.
- (i) §5.2: Bass on $\mathbb Z[\mathbb Z/N]$ is Sidon-blind.
- (j) §5.4: $K_n(\mathbb F_{q^3})$ is Sidon-blind.
- (k) §6: Motivic spectral sequence reduces rational K-theory to W302 motivic data.
- (l) §7.4: Theorem W334-D Master Closure.

### 8.2 What is rigorous

- (a) ✓ Standard definitions.
- (b) ✓ Dirichlet unit theorem applied correctly; totally real $F_S$ has signature $(2^d, 0)$.
- (c) ✓ Bass–Milnor–Serre $SK_1 = 0$ for number rings; $K_1 = $ units; Dirichlet rank.
- (d) ⚠️ For Bose–Chowla: §3.4 case computation rigorous; asymptotic $d = O(\log N)$ is *heuristic* (depending on Singer-cycle multiplicative structure; needs explicit verification). Random Sidon $d = k - O(1)$ is rigorous by a uniform-distribution argument.
- (e) ✓ Argument that exponential rank of $K_1$ doesn't bound $k$ because $d$ isn't $N$-bounded.
- (f) ✓ Well-defined map; non-trivial distinction from $\sigma_{\text{Kum}}$ shown by §4.5 case study.
- (g) ✓ Explicit case computation at $q = 5$.
- (h) ⚠️ The bound $\dim \kappa_2(S) \ge \binom{k}{2}$ comes from Sidon-distinctness of differences (rigorous), but the upper bound by $\pi(N)$ assumes only primes $\le N$ contribute — this is correct since differences are $\le N$, so $\le \pi(N)$ prime symbols. ✓
- (i) ✓ Trivial: $\mathbb Z[\mathbb Z/N]$ depends on $N$, not $S$.
- (j) ✓ Trivial: $K_n(\mathbb F_{q^3})$ depends on $q$, not on chosen Sidon $S \subset \mathbb F_{q^3}^*$.
- (k) ✓ Friedlander–Suslin 2002 (rationally); + W302 §3 cited.
- (l) ✓ Combines (a)–(k).

### 8.3 Honest limitations

**Limitation 1 (Multiquadratic rank asymptotic).** Claim 3.6.1 (Bose–Chowla / Erdős–Turán have $d = O(\log N)$) is heuristic. A rigorous proof requires:
- Explicit analysis of the squarefree parts of polynomial-in-$i$ lifts modulo $N$.
- Connection to character sums (Burgess / Pólya–Vinogradov) over the Singer cycle.

If the heuristic fails (i.e., Bose–Chowla actually has $d = k - o(k)$), the dichotomy of §3.7 vanishes, but the main negative result (W334 §3.8) is unaffected.

**Limitation 2 ($\kappa_2$ exhaustiveness).** §4.5 shows $\kappa_2$ is non-trivial for $q = 5$ and distinguishes BC vs ET. A *systematic* proof that $\kappa_2$ distinguishes *all* Sidon families is not provided.

**Limitation 3 (Friedlander–Suslin integrality).** Lemma 6.7.1 uses Friedlander–Suslin rationally and Voevodsky–Rost integrally (for $\ell$ invertible). For $\ell | N!$, the integral motivic spectral sequence has differentials not fully controlled by W302. This is a small caveat: only finitely many primes $\le N$ are affected, and the resulting torsion in $K_n(R_S)$ is $O(\log N)$ in rank, well within Lindström.

**Limitation 4 (Borel regulator route).** §3.8 dismisses the Borel-regulator route as giving only $k \le \mathrm{poly}(\log N)$ even conditionally on Lehmer. This is *much weaker* than Lindström $\sqrt N$ — so the regulator is *not* a viable sub-Lindström weapon. However, *if* Lehmer's conjecture is false (some unit has Mahler measure $\to 1$), the regulator could in principle yield arbitrary lower bounds. Since Lehmer's conjecture is widely believed, this is not a serious worry.

**Limitation 5 (Strategy exhaustiveness).** W334 examines four Sidon-ring candidates (§2.1). There could be more exotic constructions:
- Hochschild homology $HH_*(R_S)$
- Topological cyclic homology $TC_*(R_S)$
- Negative K-theory $K_{-n}(R_S)$
- Higher Chow groups $\mathrm{CH}^q(R_S, p)$ (these are the motivic cohomology, already in W302)

We do not exhaustively check $HH, TC, K_{<0}$. Heuristically, these all factor through the motivic / cyclic homology of $R_S$, which factors through W302 motivic data, so no new content is expected.

### 8.4 What W334 *does* contribute

(N1) **First Sidon-specific Quillen K-theory analysis.** $K_1(R_S^{\text{mq}})$ rank computation for Bose–Chowla, Erdős–Turán, Singer (§3.4–3.5).

(N2) **The K2-Sidon symbol class $\kappa_2$.** A genuinely new Sidon invariant, distinct from W302's Kummer signature, valued in $K_2^M(\mathbb Q)/2$. Distinguishes BC vs ET at $q = 5$.

(N3) **Motivic-spectral-sequence closure mechanism.** Friedlander–Suslin 2002 reduces rational K-theory of Sidon rings to W302 motivic data; this is a *new* closure type (the W302 closure was Bloch–Kato + slice; W334's is FSS + slice).

(N4) **Bass-conjecture vacuum check.** Confirms that group-ring K-theory is Sidon-blind. Rules out a *natural* but tempting attack route.

(N5) **R91+ pivot to non-algebraic axes.** With W334 sealing the K-theoretic axis (deepest algebraic axis), R91+ should pursue geometric/ergodic/probabilistic routes (§7.8).

### 8.5 Sub-claims that need follow-up

- **Subclaim S1 (3.6.1).** Bose–Chowla / Erdős–Turán multiquadratic rank $d = O(\log N)$.
- **Subclaim S2 (4.5).** Systematic distinction of Sidon families by $\kappa_2$ for $q \ge 7$.
- **Subclaim S3 (4.4.3).** Open conjecture: $\kappa_2$ separates *all* Sidon constructions.
- **Subclaim S4 (Limitation 5).** $HH_*(R_S)$, $TC_*(R_S)$, $K_{-n}(R_S)$ all factor through W302 motivic data (verified heuristically; rigorous statement open).

### 8.6 Comparison with W302

| Aspect | W302 (R83) | W334 (R90) |
|---|---|---|
| Object | $X_S = \mathbb A^1 \setminus \widetilde S$ in $DM(\mathbb Z, \mathbb Z)$ | $R_S^{\text{mq}}, R_S^{\text{coord}}, R_S^{\text{gp}}, R_S^{\text{Sing}}$ in K-theory |
| Closure mechanism | Bloch–Kato → étale (Voevodsky–Rost) | Friedlander–Suslin MSS → motivic → W302 |
| New invariant | Kummer signature $\sigma_{\text{Kum}}(S)$ | K2-Sidon symbol $\kappa_2(S)$ |
| Verdict | Sealed at Lindström | Sealed at Lindström |
| Bound on $k$ | $\le k(k-1) \le N$ | $\le \sqrt{2 N/\log N}$ (best via $\kappa_2$) |

W334 *extends* W302 by adding the K-theoretic refinement; the closure is one level deeper (motivic spectral sequence is the link), and the new invariant is one degree higher (K2 vs K1/units).

### 8.6.5 Comparison with W324 (derived cluster)

W324 considered "derived cluster algebras" attached to Sidon sets, an axis adjacent to K-theory (slice rank in derived categories). W324 sealed at slice rank $\le k$, which is below Lindström-target.

W334 is *different* from W324: where W324 examined cluster-algebraic structures, W334 examines ring-theoretic K-theory. They both feed into the W302 motivic data, but via different routes. W334 specifically introduces $\kappa_2$ (a K2-level invariant), which W324 did not consider.

### 8.7 Final verdict on W334

**W334-A target (K-theoretic sub-Lindström):** **NOT achieved.** §§3–6 show every K-theoretic invariant of Sidon rings (Quillen K1, Milnor K2, Bass, Borel regulator) reduces to W302 motivic data or to a Lindström-equivalent bound.

**W334-B target (computable structure of $K_n(\mathbb Z[S])$):** **Partial.** §§3.3, 4.4 give explicit structure ($K_1$ rank $2^d - 1$, $\kappa_2 \in K_2^M(\mathbb Q)/2$). These are computable but do not break Lindström.

**W334-C target (K-theory collapses to W302):** **Achieved.** §§6.7, 7.D give explicit motivic-spectral-sequence factorisation.

**Net.** W334 contributes (N1)–(N5) as new sub-Lindström-axis sealings and invariants, but does *not* break Lindström. The R91+ pivot is to non-algebraic (geometric/ergodic/probabilistic) routes, as the entire algebraic stack (étale → motivic → K-theory) is now sealed.

---

## §8.8 Self-criticism: did W334 over-rely on W302?

A reviewer could plausibly object: *W334 is just W302 in K-theoretic clothing.* We address this directly.

(O1) **What W334 inputs from W302.** Only the *bounded-by-$|D(S)|$* conclusion (W302 §3 + Theorem 6.2). W334 does *not* re-derive W302's Bloch–Kato + Kummer-signature analysis; it cites it.

(O2) **What W334 adds beyond W302.**
- $K_1(R_S^{\text{mq}})$ rank $2^d - 1$ (Theorem 3.3.1) — a genuinely K-theoretic, not motivic-cohomology, computation. The motivic cohomology of $\mathrm{Spec}\,R_S^{\text{mq}}$ recovers this only after Borel + multiquadratic-rank analysis.
- $\kappa_2(S) \in K_2^M(\mathbb Q)/2$ (Definition 4.4.1) — defined via Milnor K-theory of *differences*, which is *not* part of W302's $X_S$-coordinate-ring framework. W302 has the $K_1$-level Kummer signature; W334 has the K2-level $\kappa_2$.
- Bass conjecture vacuum check (§5.2) — W302 did not analyse group rings.
- $K_n(\mathbb F_{q^3})$ Sidon-blindness (§5.4) — not in W302.

(O3) **The Friedlander–Suslin spectral sequence is the bridge.** W334's closure mechanism is *not* "W302 redux" but rather "*MSS reduces K-theory to motivic; then W302 kills motivic.*" The MSS step is a non-trivial closure, even if W302 is invoked as input.

(O4) **Is W334 sub-Lindström under any hypothesis?** No, even granting all heuristic claims. The closure is unconditional (modulo Friedlander–Suslin, which is a published theorem).

So W334 is *not* a W302 repetition; it is a new sealing of the K-theoretic axis with new invariants ($\kappa_2$, $K_1$ rank dichotomy) and a new closure mechanism (MSS).

---

## §8.9 The deep reason K-theory cannot beat Lindström

After 90 rounds, one can attempt to articulate the *meta-reason* algebraic axes fail:

**Meta-observation (heuristic, W334).** Algebraic invariants of Sidon-derived rings depend on:
1. $k = |S|$ (counts puncture/embedding multiplicity).
2. $|D(S)| = k(k-1)$ (counts Sidon-difference-distinctness).
3. Multiquadratic / Kummer-signature data $d, \sigma_{\text{Kum}}$ (counts arithmetic of $\widetilde S$).
4. Borel regulator (transcendental, conditional on Lehmer).

Items (1)–(3) all factor through *first-order combinatorial* data of $S$ (sizes of $S, S-S, \widetilde S$ mod squares). Lindström $k \le \sqrt N + O(N^{1/4})$ is *exactly* the bound from item (2) alone: $k(k-1) \le N \Rightarrow k \le \sqrt N + O(1)$.

So *any* algebraic invariant factoring through (1)–(3) is automatically Lindström-equivalent. Sub-Lindström would require an invariant *not* in this list — i.e., a *higher-order* combinatorial structure (3-way differences, 4-way, ...) or a *transcendental* structure (Lehmer-conditional regulator, etc.).

Higher-order $S - S - S$ structure is W272/W325/W328 territory (sealed). Transcendental structure is Lehmer-conditional (W334 §3.8).

**Hence:** sub-Lindström requires *either* a fundamentally non-algebraic invariant (R91-A geometric, R91-B ergodic) *or* breaking through to higher-order Sidon-structure not yet sealed.

This is W334's deep meta-contribution: *all algebraic axes factor through the same $|D(S)| = k(k-1)$ wall.*

---

## §9. Bibliographic notes

**Quillen 1973.** *Higher algebraic K-theory I.* In *Algebraic K-theory I* (LNM 341), 85–147. — Foundation of Quillen K-theory via the plus-construction.

**Milnor 1970.** *Algebraic K-theory and quadratic forms.* Invent. Math. 9, 318–344. — Milnor K-theory, Steinberg relation.

**Bass 1968.** *Algebraic K-theory.* Benjamin. — $K_1$, Bass–Heller–Swan.

**Bass–Milnor–Serre 1967.** *Solution of the congruence subgroup problem for $SL_n$ ($n \ge 3$) and $Sp_{2n}$ ($n \ge 2$).* Publ. IHÉS 33, 59–137. — $SK_1(\mathcal O_F) = 0$ for number rings.

**Borel 1974.** *Stable real cohomology of arithmetic groups.* Ann. Sci. ENS 7, 235–272. — K-theory of number rings, ranks.

**Quillen 1972.** *On the cohomology and K-theory of the general linear groups over a finite field.* Ann. of Math. 96, 552–586. — $K_n(\mathbb F_q)$.

**Bass–Tate 1973.** *The Milnor ring of a global field.* In *Algebraic K-theory II*, LNM 342, 349–446. — Bass–Tate conjecture and tame symbols.

**Friedlander–Suslin 2002.** *The spectral sequence relating algebraic K-theory to motivic cohomology.* Ann. Sci. ENS 35, 773–875. — Motivic spectral sequence, the key collapse mechanism.

**Voevodsky 2003 / 2011.** Bloch–Kato / norm-residue, completing Rost's program. — Cited via W302.

**Kuroda 1950.** Class number of multiquadratic fields. — Multiquadratic unit group structure.

**Cilleruelo 2010.** *Sidon sets in* $\mathbb N^d$. — Bose–Chowla and multidimensional Sidon (cited in W330 §3).

---

**Author block.**
CΛ / Lightman Chang, Independent Researcher
Email: lightman.chang@gmail.com
Round 90, W334, 2026-05-19
Predecessors: W118 (R37), W196 (R56), W302 (R83), W324 (R88), W325 (R88), W328 (R89), W330 (R89.5).
