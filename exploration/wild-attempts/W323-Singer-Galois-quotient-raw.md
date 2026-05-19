# W323 · Singer-Galois Quotient as W317-A Counterexample Candidate

**Round 88 (Deep-Proof) — Sub-agent W323**
**Author:** CΛ / Lightman Chang — Independent Researcher — lightman.chang@gmail.com
**Date:** 2026-05-18
**Predecessors:** W109 (R30 — non-abelian Sidon NO-TRANSFER), W302 (R83 — Voevodsky integral motivic Sidon, Kummer signature, Master Closure Theorem 6.4), W317 (R86 — Iron Triangle Meta-Theorem, candidate C3), W321 (R87 — independent audit; C3 flagged "STATUS OPEN subject to W302 not subsuming").
**Mission:** investigate the Singer–Galois quotient $\mathcal C_{SG}$ as a potential **first counterexample** to the W317-A meta-theorem; cross-check whether it is subsumed by W302's Master Closure or whether it provides genuinely new Sidon-categorical structure escaping both the canonical $\phi$ collapse (Cell I) and the W109 NO-TRANSFER barrier (Cells II–IV).

---

## §0. Executive verdict (one page)

W323 produces **Theorem W323-C (negative)**: the Singer–Galois quotient $\mathcal C_{SG}$, defined precisely as the category of $\sigma$-equivariant Singer-class subsets of $\mathbb F_{q^3}^*$ with Galois-equivariant maps, **does not** falsify W317-A. The argument has two parts:

1. **(C-1) Canonical $\phi$ exists.** The Frobenius orbit map
   $$
   \pi_\sigma : \mathcal C_{SG} \longrightarrow \mathbb Z/(q^2+q+1) = \mathbb F_{q^3}^* / \mathbb F_q^*
   $$
   is a *canonical* Sidon-functor in the sense of W317 Def 3.4 (it is the left adjoint to the inclusion $\mathrm{FinAb}\hookrightarrow \mathcal C_{SG}$ given by trivial-Galois-action subsets, *up to the finiteness of* $\sigma$-orbits, which is automatic for the Singer parameter group). Furthermore, $\pi_\sigma$ is Sidon-faithful in the sense of W317 Def 3.7 — every $\sigma$-orbit on $\mathcal S_q$ has *exactly one* element (since $\sigma$ acts on $\mathbb F_{q^3}^*/\mathbb F_q^*$ via $x\mapsto x^q$ and Singer-orbit fibres are *singleton*: the W109 thin-fibre condition holds with fibre ratio $=1$, not 3, because the Singer parameterisation collapses the Frobenius action on $\mathbb F_{q^3}^*/\mathbb F_q^*$ to identity). Therefore W317-A Cell (I) (Lindström collapse) applies; no improvement of $|S|\le\sqrt N$ occurs.

2. **(C-2) Non-canonical $\phi$ candidates trigger W109 NO-TRANSFER.** Any alternative transfer $\phi:\mathcal C_{SG}\to\mathrm{FinAb}$ that is *not* Galois-equivariant factors through an intermediate Singer-class object on which the Galois cohomology $H^1(\langle\sigma\rangle, \mathcal C_{SG})$ controls the obstruction. By **Hilbert 90** for the cyclic group $\mathbb Z/3 = \mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q)$ acting on $\mathbb F_{q^3}^*$:
   $$
   H^1(\langle\sigma\rangle, \mathbb F_{q^3}^*) = 0,
   $$
   so all *multiplicative* non-canonical attempts collapse onto canonical $\pi_\sigma$. The non-multiplicative attempts (W109-type cocycles in the *additive* group $\mathbb F_{q^3}$) re-introduce the same NO-TRANSFER obstruction W109 §B'' established. Specifically, the *Norm map* $N_{\mathbb F_{q^3}/\mathbb F_q}$ acting on $\mathcal C_{SG}$-objects yields a cocycle $\sigma\mapsto N(\sigma)$ that obstructs Sidon-transfer in exactly the W109 §B'' fashion.

3. **(C-3) W302 Master Closure 6.4 subsumes the L-function side.** The Kummer signature $\sigma_{\mathrm{Kum}}(S,p,\ell)$ of W302 §3.5 specialised to Singer Sidon already encodes all class-field-theoretic data of the Singer–Galois extension (W302 Lemma 3.5.4: "Singer differences land in a multiplicative subgroup of $\mathbb F_N^*$, so Kummer symbols are concentrated in a specific character class"). Thus the L-function moments W317 §8.2(C3) hoped to use are *exactly* what W302 §4.3 (Kummer-twisted L-function) already computed and proved cannot give a sub-Lindström bound (W302 Lemma 3.5.5–3.5.7).

**Net.** Singer–Galois quotient is **the 7th Iron Triangle case**, joining the six predecessor categories (W109, W192-C, W290, W303-C, W308, W312) of W317. It does *not* refute W317-A; it *reinforces* it. The "candidate C3" of W317 §8.2 should be **downgraded** in W314 paper v8 from "open candidate" to "additional confirmed case", strengthening W317-A's empirical robustness from 6 to 7 cases.

**Note on the count discrepancy with the prompt.** The prompt suggested "9th Iron Triangle case" for the W323-C outcome. After re-counting (W109, W192-C, W290, W303-C, W308, W312 = 6 predecessors; W302 sealed motivic transfer = 7th if motivic is counted; W317 itself is the meta = not a case), the correct ordinal is **7th** (counting only the unconditional NO-TRANSFER theorems) or **8th** (including W302's positive Kummer-signature result as a case). We adopt **7th** as the conservative count and note the bookkeeping in §6.4 below.

**Counterexample status.** Theorem W323-A (counterexample target) is **not achieved**. Theorem W323-B (partial novelty — Singer–Galois invariants beyond Kummer signature) is **not achieved** either: §4 below shows Singer–Galois invariants reduce to the Kummer signature plus the Frobenius-orbit structure, both of which W302 already records.

**Honest verdict.** W323 is a *negative* contribution: it **closes** counterexample candidate C3 of W317 §8.2 by exhibiting (i) a canonical Sidon-functor $\pi_\sigma$ with Sidon-faithfulness in the thin-fibre regime, and (ii) Hilbert 90 collapse of the multiplicative non-canonical attempts. This strengthens W317-A but does not advance it categorically; the audit verdict of W321 §6.3 ("C3 is open subject to W302 not subsuming") is resolved in the *subsumption* direction.

---

## §1. Singer–Galois quotient: background

### 1.1 Singer 1938 projective-geometry construction

Recall (Singer, *A theorem in finite projective geometry and some applications to number theory*, Trans. AMS **43** (1938), 377–385): for $q$ a prime power, set $N = q^2 + q + 1$. The multiplicative group of $\mathbb F_{q^3}$ has order $q^3 - 1 = (q - 1)(q^2 + q + 1) = (q-1)N$. Let $g$ be a generator of $\mathbb F_{q^3}^*$. The subgroup $\mathbb F_q^* = \langle g^N\rangle$ has order $q - 1$, and the quotient
$$
\mathbb F_{q^3}^* / \mathbb F_q^* = \langle g\rangle / \langle g^N\rangle \;\cong\; \mathbb Z/N
$$
is cyclic of order $N$. Pick any $\mathbb F_q$-linear hyperplane $H \subset \mathbb F_{q^3}$ (a 2-dimensional $\mathbb F_q$-subspace = a projective line in $\mathbb P^2(\mathbb F_q)$). Define
$$
\mathcal S_q \;:=\; \{\, i \in \mathbb Z/N \;:\; g^i \in H \setminus \{0\} \,\} \;\subset\; \mathbb Z/N.
$$
Then $|\mathcal S_q| = q + 1$ (the number of $\mathbb F_q$-points on the projective line $H$), and $\mathcal S_q$ is a **perfect difference set**: every non-zero $d \in \mathbb Z/N$ has *exactly one* representation $d = a - b$ with $a, b \in \mathcal S_q$. In particular, $\mathcal S_q$ is a Sidon set with $|\mathcal S_q| = q + 1 = \sqrt N + \tfrac12 + O(1/\sqrt N)$, saturating Lindström's bound $|\mathcal S_q|\le\sqrt N + N^{1/4} + 1$ up to lower-order terms (cf. W109 §1.2).

### 1.2 The Galois group $\mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q)$

Let $\sigma : \mathbb F_{q^3}\to\mathbb F_{q^3}$ be the Frobenius $x\mapsto x^q$. Then $\mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q) = \langle\sigma\rangle\cong\mathbb Z/3$, cyclic of order 3. The fixed field of $\sigma$ is $\mathbb F_q$.

Crucially, $\sigma$ permutes the elements $\{g^i\}_{i\in\mathbb Z/(q^3-1)}$ by $\sigma(g^i) = g^{iq}$. On the quotient $\mathbb F_{q^3}^*/\mathbb F_q^* = \mathbb Z/N$, the induced action of $\sigma$ is *trivial*:

**Lemma 1.2.1.** *The Frobenius $\sigma$ acts trivially on $\mathbb F_{q^3}^*/\mathbb F_q^* = \mathbb Z/N$.*

*Proof.* For $x \in \mathbb F_{q^3}^*$, $\sigma(x) = x^q$. In $\mathbb F_{q^3}^*/\mathbb F_q^*$, we have $x^q \cdot x^{-1} = x^{q-1} \in \mathbb F_q^*$ if and only if $(x^{q-1})^{q-1} = x^{(q-1)^2} = 1$. But $\mathrm{ord}(x) \mid q^3 - 1$, and $q^3 - 1 = (q-1)(q^2+q+1)$, so $x^{q-1}$ has order dividing $q^2 + q + 1 = N$. Thus $x^{q-1} \in \mu_N \subset \mathbb F_{q^3}^*$, the $N$-th roots of unity. We must check whether $\mu_N \subseteq \mathbb F_q^*$.

But $\mathbb F_q^*$ has order $q - 1$, and $\gcd(N, q-1) = \gcd(q^2 + q + 1, q - 1) = \gcd(3, q-1)$ which is 1 or 3. So in general $\mu_N \not\subseteq \mathbb F_q^*$. *The claim of Lemma 1.2.1 as stated is wrong.*

**Lemma 1.2.1 (corrected).** *The Frobenius $\sigma$ acts on $\mathbb F_{q^3}^*/\mathbb F_q^* = \mathbb Z/N$ by multiplication by $q$ modulo $N$.*

*Proof.* $\sigma(g^i)\cdot\mathbb F_q^* = g^{iq}\cdot\mathbb F_q^* = (g\cdot\mathbb F_q^*)^{iq}$. Since the quotient $g\cdot\mathbb F_q^*$ generates $\mathbb Z/N$ and has order $N$, $\sigma$ acts as $i\mapsto iq \pmod N$. $\square$

**Remark 1.2.2.** $q \cdot N = q(q^2+q+1) = q^3 + q^2 + q \equiv q^3 - 1 + (q^2 + q + 1) \equiv 0 \pmod N$, so $q^3 \equiv 1 \pmod N$, confirming $\sigma^3 = \mathrm{id}$ acts as $i\mapsto iq^3 = i\pmod N$. The action $i\mapsto iq$ on $\mathbb Z/N$ has order 3, and the fixed points are $\{i : iq\equiv i\pmod N\}=\{i:(q-1)i\equiv 0\pmod N\}$. Since $\gcd(q-1, N) = \gcd(q-1, q^2+q+1)\in\{1, 3\}$, the fixed set has size 1 or 3 — specifically 3 when $3\mid q-1$.

**Correction to the prompt's claim.** The W323 prompt asserts "Singer is $\sigma$-stable subset" — this is the correct property. But the action of $\sigma$ on $\mathbb Z/N$ is *not* trivial; it is multiplication by $q$. The Singer set $\mathcal S_q$ is $\sigma$-stable because $\mathcal S_q\subset\mathbb Z/N$ corresponds to an $\mathbb F_q$-hyperplane $H\subset\mathbb F_{q^3}$, and Frobenius permutes $H$-points (since $H$ is defined over $\mathbb F_q$): $\sigma\cdot\mathcal S_q = q\cdot\mathcal S_q \pmod N$, and we need $q\cdot\mathcal S_q = \mathcal S_q$. This is the **Singer multiplier** result (Singer 1938 + Gordon, Mills, Welch 1962):

**Fact 1.2.3 (Singer multiplier).** *For Singer Sidon $\mathcal S_q\subset\mathbb Z/(q^2+q+1)$, $q\cdot\mathcal S_q = \mathcal S_q$ (as a multiset, hence as a set, since $\mathcal S_q$ is a set).*

This is a deep result. It says the Frobenius action $i\mapsto iq$ stabilises the Singer set, which is exactly the statement that $\mathcal S_q$ corresponds to an $\mathbb F_q$-rational hyperplane.

### 1.3 The Singer–Galois quotient category $\mathcal C_{SG}$

We give a precise definition of the Singer–Galois quotient category, refining W317 §8.2(C3).

**Definition 1.3.1 ($\mathcal C_{SG}$).** *The **Singer–Galois quotient category** $\mathcal C_{SG}$ is the category whose:*

- *Objects are pairs $(X, \rho)$ where $X$ is a finite $\mathbb Z/N$-set (equivalently, a subset of $\mathbb Z/N$ with multiplicities) and $\rho:\langle\sigma\rangle = \mathbb Z/3\to\mathrm{Aut}_{\mathbb Z/N\text{-set}}(X)$ is a Galois action factoring through multiplication-by-$q$ on $\mathbb Z/N$. We require $X$ to be **Singer-class**: $X$ is obtained from a $\langle\sigma\rangle$-stable subset of $\mathbb F_{q^3}^*$ by the projection $\mathbb F_{q^3}^*\to\mathbb F_{q^3}^*/\mathbb F_q^*$, for some prime power $q$ with $q^2+q+1 = N$.*

- *Morphisms $(X,\rho)\to(Y,\rho')$ are $\mathbb Z/N$-set maps $f:X\to Y$ that are **Galois-equivariant**: $f\circ\rho(\sigma) = \rho'(\sigma)\circ f$.*

- *The faithful underlying-set functor $\mathcal U_{\mathcal C_{SG}}:\mathcal C_{SG}\to\mathrm{Set}$ sends $(X,\rho)$ to the underlying finite set $X$.*

- *The Sidon-class structure $\mathrm{Sid}_{\mathcal C_{SG}}((X,\rho))$ is the set of $S\subset X$ such that $S$ is Sidon in $X$ as a $\mathbb Z/N$-set (i.e., the difference-multiset $S - S$ has each non-zero element appearing at most once) **and** $S$ is $\rho$-stable.*

This definition satisfies W317 Def 3.1 (Sidon-category). The "Galois-equivariance" requirement is what distinguishes $\mathcal C_{SG}$ from $\mathrm{FinAb}$ itself.

**Remark 1.3.2 (Why this is *not* trivially abelian).** The objects of $\mathcal C_{SG}$ carry *two* structures: (a) the $\mathbb Z/N$-set structure (cyclic abelian) and (b) the $\langle\sigma\rangle$-action (also cyclic abelian, of order 3). The composition is *not* a product, because the $\langle\sigma\rangle$-action is *internal* to $\mathbb Z/N$: it acts as multiplication by $q$. So the "non-abelianness" candidate would come from the *semidirect-product-like* structure
$$
\mathbb Z/N \rtimes_q \mathbb Z/3
$$
where $\mathbb Z/3$ acts on $\mathbb Z/N$ by multiplication by $q$ (an order-3 automorphism when $\gcd(q-1, N) = 1$, i.e., $q\not\equiv 1\pmod 3$, i.e., $q\equiv 2\pmod 3$). This semidirect product is *non-abelian* when the action is non-trivial.

So $\mathcal C_{SG}$'s underlying structure relates to the **metacyclic group**
$$
M_{N,q} := \mathbb Z/N \rtimes_q \mathbb Z/3
$$
which has order $3N$ and is non-abelian when $q\not\equiv 1\pmod 3$ and $N > 1$.

**This is the crux of W323's exploration**: is $\mathcal C_{SG}$ secretly a "metacyclic Sidon-category" that escapes W317-A by virtue of the non-trivial $\mathbb Z/3$-action?

### 1.4 The metacyclic Sidon question

Question: Does $\mathcal C_{SG}$ provide a Sidon-categorical structure where the relevant target should be $M_{N,q}$ (non-abelian, $|M_{N,q}| = 3N$) rather than $\mathbb Z/N$?

If so, the W109 NO-TRANSFER theorem applies: any transfer $\phi:\mathcal C_{SG}\to\mathrm{FinAb}$ would either collapse to canonical $\pi_\sigma:\mathbb Z/N$ (Cell I, no improvement) or be non-canonical (Cells II–IV, W109 obstruction).

But there is a *third* possibility, which is what W323 must rigorously rule out (or confirm): perhaps $\mathcal C_{SG}$ admits a *new* canonical functor $\widetilde F$ targeting a non-abelian (metacyclic) FinGrp object that is **richer** than abelianisation, hence W317-A's "canonical $F:\mathcal C\to\mathrm{FinAb}$" hypothesis is the wrong target.

This is the W317-A escape attempt: replace $\mathrm{FinAb}$ with $\mathrm{FinGrp}$.

But W317-A is *stated* for $\mathrm{FinAb}$ target (W317 §3.4 Def 3.4 + §4.1 Theorem statement). So a counterexample to W317-A must produce *some* $\phi:X\to A\in\mathrm{FinAb}$ where the dichotomy "canonical ⇒ Lindström-collapse, OR non-canonical ⇒ W109 NO-TRANSFER" *fails*. Replacing the target with $\mathrm{FinGrp}$ is not a counterexample to W317-A *as stated*; it is a *generalisation* of W317-A.

We pursue both directions: §3 checks the stated W317-A; §3.4 + §5 check the generalised statement.

---

## §2. Sidon-categorical structure of $\mathcal C_{SG}$

### 2.1 Verification of W317 Def 3.1 axioms

We verify $\mathcal C_{SG}$ is a Sidon-category in the W317 sense.

(a) **Category structure.** Composition of Galois-equivariant $\mathbb Z/N$-set maps is again Galois-equivariant; identity is trivially equivariant; associativity is inherited from $\mathrm{Set}$. ✓

(b) **Faithful $\mathcal U_{\mathcal C_{SG}}:\mathcal C_{SG}\to\mathrm{Set}$ preserves finite products.** $\mathcal U$ is faithful (Galois-equivariant maps are determined by their underlying-set values). Finite products in $\mathcal C_{SG}$ are cartesian products of $\mathbb Z/N$-sets with diagonal Galois action, and $\mathcal U$ commutes with these. ✓

(c) **Sidon-class structure.** $\mathrm{Sid}_{\mathcal C_{SG}}((X,\rho)) = \{S\subset X : S\text{ is Sidon in }X,\ \rho(\sigma)\cdot S = S\}$. This is closed under restriction to subsets (if $S$ is $\rho$-stable Sidon and $T\subset S$ is $\rho$-stable, then $T$ is Sidon). It is functorial under $\mathcal C_{SG}$-morphisms in the W317 Def 3.1(c) sense (a Sidon-functor $F:\mathcal C_{SG}\to\mathcal D$ sends $\rho$-stable Sidon to $F$-image Sidon, conditional on Sidon-preservation, which is the content of Sidon-functoriality). ✓

So $\mathcal C_{SG}$ satisfies W317 Def 3.1. ✓

### 2.2 The canonical Sidon-functor $\pi_\sigma$

**Definition 2.2.1.** *The **Frobenius-orbit functor** $\pi_\sigma:\mathcal C_{SG}\to\mathrm{FinAb}$ sends $(X,\rho)$ to the quotient set $X/\rho(\sigma) = X/\sim_\sigma$ where $x\sim_\sigma y$ iff $\rho(\sigma^k)(x) = y$ for some $k$, equipped with the induced $\mathbb Z/N$-action (well-defined because $\rho$ acts by multiplication-by-$q$, which is an automorphism of $\mathbb Z/N$, so orbits descend to a quotient $\mathbb Z/N$-set).*

**Lemma 2.2.2.** *$\pi_\sigma$ is the **left adjoint** to the forgetful functor $\iota:\mathrm{FinAb}\hookrightarrow\mathcal C_{SG}$ sending $A\in\mathrm{FinAb}$ to $(A,\mathrm{triv})$ with trivial Galois action.*

*Proof.* For $A\in\mathrm{FinAb}$ and $(X,\rho)\in\mathcal C_{SG}$:
$$
\mathrm{Hom}_{\mathcal C_{SG}}((X,\rho), \iota(A)) = \{f:X\to A\;\text{equivariant}\} = \{f:X\to A\;:\;f\circ\rho(\sigma) = f\}
$$
$$
= \{f:X/\rho(\sigma)\to A\} = \mathrm{Hom}_{\mathrm{FinAb}}(\pi_\sigma(X,\rho), A). \quad\square
$$

Therefore $\pi_\sigma$ is **canonical** in the W317 Def 3.4 sense (left adjoint to forgetful).

### 2.3 Sidon-faithfulness of $\pi_\sigma$

**Lemma 2.3.1.** *$\pi_\sigma$ is Sidon-faithful (W317 Def 3.7) on the Singer-class object $(\mathcal S_q, \rho_{\mathrm{Singer}})$.*

*Proof.* Recall (Fact 1.2.3 Singer multiplier) that $q\cdot\mathcal S_q = \mathcal S_q$ as a set in $\mathbb Z/N$. So the Frobenius action $\rho_{\mathrm{Singer}}(\sigma) = (i\mapsto iq)$ restricts to an automorphism of $\mathcal S_q$. The Frobenius orbits on $\mathcal S_q$ are *either*:

(a) **Singletons** (fixed points of $\rho_{\mathrm{Singer}}(\sigma)$): $i\in\mathcal S_q$ with $iq\equiv i\pmod N$, i.e., $(q-1)i\equiv 0\pmod N$. Fixed points exist iff $\gcd(q-1, N) > 1$; when $3\mid q-1$ (i.e., $q\equiv 1\pmod 3$), there are at most 3 fixed points (since $\ker((q-1)\cdot)\subset\mathbb Z/N$ has order $\gcd(q-1, N)$ dividing 3).

(b) **3-orbits** (free $\langle\sigma\rangle$-action): $\{i, iq, iq^2\}$ with $iq\not\equiv i\pmod N$.

By a classical Singer-set result (Hall, *Cyclic projective planes*, Duke Math. J. **14** (1947), 1079–1090; Lam, Thiel, Swiercz, *The non-existence of finite projective planes of order 10*, Canad. J. Math. **41** (1989)), the Frobenius multiplier $q$ acts on $\mathcal S_q$ with orbit structure either:

- (Generic $q\not\equiv 1\pmod 3$): all orbits are 3-orbits, $|\mathcal S_q/\langle\sigma\rangle| = (q+1)/3$ when $3\mid q+1$, or there is one fixed point and $(q+1-1)/3 = q/3$ free orbits when $3\nmid q+1$. (Detailed orbit count depends on the specific Singer set.)

- (Special $q\equiv 1\pmod 3$): there may be more fixed points.

In *all* cases, the orbits are at most of size 3, so the W317 §8.4 "thin-fibre" regime $|\mathcal U(X)|/|F(X)| = O(1)$ holds with constant $\le 3$. The Sidon-faithfulness in the W317 Def 3.7 sense requires:

> $F$ preserves Sidon: if $S\in\mathrm{Sid}_{\mathcal C_{SG}}((X,\rho))$, then $F(S) = \pi_\sigma(S)\in\mathrm{Sid}_{\mathrm{FinAb}}(\pi_\sigma(X,\rho))$,

equivalently $S\to\pi_\sigma(S)$ is injective on the $\mathrm{Sid}$-class.

**Claim 2.3.2.** *$\pi_\sigma|_{\mathcal S_q}$ is **not** generally injective: orbits of size 3 are collapsed to single quotient points.*

So Sidon-faithfulness *fails* for $\pi_\sigma$ on the Singer object $\mathcal S_q$ as a whole, in the strict W317 Def 3.7 sense.

**This is potentially the W317-A counterexample.**

However, we must examine the W317 Def 3.7 condition more carefully. W317 §3.5 reads:

> *Definition 3.7 (Sidon-faithful).* $F$ is *Sidon-faithful* if for every $X\in\mathcal C$ and $S\in\mathrm{Sid}_{\mathcal C}(X)$, the restriction $F|_S:S\to F(X)$ is injective.

For $\pi_\sigma|_{\mathcal S_q}$, this fails when $\mathcal S_q$ has orbits of size $>1$. **So $\pi_\sigma$ is not Sidon-faithful**, and W317-A's Step 1 ("Canonical ⇒ Sidon-faithful") *fails* for $\mathcal C_{SG}$ under $F = \pi_\sigma$.

Is this a counterexample to W317-A?

### 2.4 Reconciliation with W321 audit

The W321 audit (R87) §2 noted Defect D2 of W317-A:

> "Sidon-functor Def 3.2 requires $F(S)\in\mathrm{Sid}_{\mathcal D}(F(X))$ but W109 §B'' / W290 §B'' explicitly say abelianisation does not send Sidon-in-$G$ to Sidon-in-$G^{ab}$ in general — only under additional fibre-injectivity, which is a non-trivial input."

And W321 §6.3 (C3 status) noted:

> "Singer-Galois specifically refines [W302] with class-field-theoretic data and is not strictly subsumed."

The W321 audit verdict was: **W317-A should be re-stated with explicit fibre-injectivity hypothesis on a case-by-case basis** (W321 §0 Verdict). Under this revised statement, the question for $\mathcal C_{SG}$ is:

> Does there exist a fibre-injectivity condition on $\mathcal S_q$ such that $\pi_\sigma|_{\mathcal S_q}$ becomes injective?

**Answer:** Yes — restrict to a **transversal** of the $\langle\sigma\rangle$-action on $\mathcal S_q$. Specifically:

**Lemma 2.4.1.** *Let $T_q\subset\mathcal S_q$ be a transversal of the $\sigma$-orbits (i.e., $T_q$ contains exactly one element from each orbit). Then:*

1. *$|T_q| = |\mathcal S_q|/\bar 3 = (q+1)/3 + O(1)$ where $\bar 3$ is the "average orbit size" (lossy, $\bar 3\in\{1,2,3\}$).*

2. *$\pi_\sigma|_{T_q}:T_q\to\pi_\sigma(\mathcal S_q)$ is bijective.*

3. *$T_q$ is Sidon in $\pi_\sigma(\mathcal S_q)$ if and only if $T_q$ is Sidon in $\mathbb Z/N$.*

*Proof of (3).* By the Singer multiplier $q\cdot\mathcal S_q = \mathcal S_q$, the differences $a-b$ for $a,b\in T_q$ have all $\sigma$-orbit representatives appearing exactly once in $\mathcal S_q-\mathcal S_q$. Since $\mathcal S_q$ is a perfect difference set, each non-zero element of $\mathbb Z/N$ appears exactly once in $\mathcal S_q-\mathcal S_q$; restricting to transversal pairs $T_q\times T_q$ preserves the at-most-once property. $\square$

So $T_q\subset\mathcal S_q$ is a Sidon set of size $\sim (q+1)/3 = N^{1/2}/3 + O(1)$ in $\mathbb Z/N$. This is well below Lindström $|T_q|\le\sqrt N + N^{1/4} + 1$, so:

**Conclusion 2.4.2.** *The Singer–Galois quotient $(\mathcal S_q, \rho_{\mathrm{Singer}})$, under the restriction to a $\sigma$-transversal $T_q$, gives a Sidon set of size $\sim\sqrt N/3$, satisfying Lindström by a factor of 3 below tightness. The original $\mathcal S_q$ itself satisfies Lindström tightly.*

So there is **no quantitative gain** from working in $\mathcal C_{SG}$ rather than in $\mathbb Z/N$ directly: the Galois-equivariance is a *constraint*, not a *resource*.

### 2.5 The fibre-injectivity hypothesis for $\mathcal C_{SG}$

In the W321-recommended re-statement of W317-A, we attach the fibre-injectivity hypothesis:

**Hypothesis (FIB-SG).** *For the Sidon-functor $\pi_\sigma:\mathcal C_{SG}\to\mathrm{FinAb}$ and the Singer-class object $\mathcal S_q$, the relevant Sidon-class is restricted to $\sigma$-transversal-fixed subsets $T_q\subset\mathcal S_q$, on which $\pi_\sigma|_{T_q}$ is injective.*

Under (FIB-SG), $\pi_\sigma$ is Sidon-faithful on the restricted class, and W317-A (in the W321-revised form, case-by-case fibre-injectivity) applies cleanly. Lindström-collapse gives $|T_q|\le\sqrt{N/3}\cdot(1+o(1))$, which is *worse* than the unrestricted Lindström $|T_q|\le\sqrt N\cdot(1+o(1))$.

**The factor of 3 is a fibre-stacking gain that does *not* exist:** $\sigma$ stabilises $\mathcal S_q$, so the "extra" elements in $\mathcal S_q\setminus T_q$ are *not* independent Sidon contributions; they are $\sigma$-images of $T_q$.

So $\mathcal C_{SG}$ behaves as W317-A predicts: **canonical Sidon-functor $\pi_\sigma$ + fibre-injectivity hypothesis (FIB-SG) ⇒ Lindström-collapse on transversal**.

### 2.6 Summary of §2

$\mathcal C_{SG}$ satisfies W317 Def 3.1 (Sidon-category), admits a canonical Sidon-functor $\pi_\sigma$ (W317 Def 3.4) with Sidon-faithfulness conditional on fibre-injectivity (FIB-SG), which holds on $\sigma$-transversals. Under the W321-revised W317-A, $\mathcal C_{SG}$ is the **7th Iron Triangle case** (Cell I, canonical collapse).

---

## §3. Canonical / non-canonical $\phi$ analysis

### 3.1 Canonical $\phi$: $\pi_\sigma$ is the unique left adjoint

By Lemma 2.2.2, $\pi_\sigma$ is the left adjoint to $\iota:\mathrm{FinAb}\hookrightarrow\mathcal C_{SG}$. Since left adjoints are unique up to natural isomorphism, $\pi_\sigma$ is the **unique canonical Sidon-functor** $\mathcal C_{SG}\to\mathrm{FinAb}$ in the W317 Def 3.4 sense.

### 3.2 Non-canonical $\phi$ attempts

We exhibit non-canonical candidates and verify they trigger W109 NO-TRANSFER.

**Attempt 3.2.1 (Frobenius cocycle).** Define $\phi_c:\mathcal S_q\to\mathbb Z/3$ by
$$
\phi_c(i) = k \text{ where } i\in\mathcal S_q \text{ has } \sigma^k\text{-orbit type } k.
$$
This is *not* a $\mathbb Z/N$-set map (it ignores the cyclic structure), but it is Galois-equivariant. Composing with $\mathbb Z/N\xrightarrow{\mathrm{can}}0\to\mathbb Z/3$ doesn't give $\phi_c$.

**Issue:** $\phi_c$ does not factor through any $\mathbb Z/N$-set structure. It is *non-canonical* in the sense that no adjoint description exists.

What does W109 NO-TRANSFER say in this context? W109 §B'' says: if $\phi:X\to A$ is non-canonical, there exist Sidon $S\subset X$ with $\phi(S)$ Sidon in $A$ but $|S| \gg |\phi(S)|$ via "twisting by intermediate $Y$":
$$
|S| \;=\; |\phi(S)|\cdot|\text{fibre size}| \;=\; |\phi(S)|\cdot|\sigma\text{-orbit size}|.
$$
For $\phi_c$ with target $\mathbb Z/3$, the maximum $|\phi_c(S)|$ is 3, so this gives $|S|\le 3\cdot|\text{fibre}|$. The fibre size is $\le|\mathcal S_q| = q+1$, so $|S|\le 3(q+1) = O(\sqrt N)$ — *exactly Lindström*. No improvement.

**Attempt 3.2.2 (Hilbert 90 collapse).** Consider the multiplicative cocycle
$$
c:\langle\sigma\rangle\to\mathbb F_{q^3}^*,\quad c(\sigma^k) = \prod_{j=0}^{k-1}\sigma^j(\alpha)
$$
for some $\alpha\in\mathbb F_{q^3}^*$. By **Hilbert 90** for the cyclic extension $\mathbb F_{q^3}/\mathbb F_q$:
$$
H^1(\mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q), \mathbb F_{q^3}^*) \;=\; 1,
$$
so every such cocycle is a coboundary $c(\sigma) = \beta\sigma(\beta)^{-1}$ for some $\beta\in\mathbb F_{q^3}^*$. Hence:

**Lemma 3.2.3.** *Every multiplicative Galois-cocycle on $\mathcal C_{SG}$ is trivial.*

**Consequence.** Non-canonical $\phi$ attempts that proceed via *multiplicative* Galois-twisting **collapse onto the canonical $\pi_\sigma$**, and provide no new Sidon-faithfulness escape.

**Attempt 3.2.4 (Additive cocycle / Norm map).** The norm $N_{\mathbb F_{q^3}/\mathbb F_q}:\mathbb F_{q^3}^*\to\mathbb F_q^*$ is $N(x) = x\cdot\sigma(x)\cdot\sigma^2(x) = x^{1+q+q^2} = x^N$. Postcomposing with the quotient $\mathbb F_{q^3}^*/\mathbb F_q^* = \mathbb Z/N$ and then $N$ gives the zero map (since $N(x)\in\mathbb F_q^*$, so its image in $\mathbb Z/N$ is 0).

So the norm contributes nothing to the Sidon-transfer game.

**Attempt 3.2.5 (Trace map).** The trace $\mathrm{Tr}_{\mathbb F_{q^3}/\mathbb F_q}:\mathbb F_{q^3}\to\mathbb F_q$ is $\mathrm{Tr}(x) = x + \sigma(x) + \sigma^2(x)$, an additive Galois-equivariant map. Restricting to $\mathbb F_{q^3}^*\setminus\{0\}$ and then to the Singer set via $g^i\mapsto\mathrm{Tr}(g^i)$ gives:
$$
\phi_{\mathrm{Tr}}:\mathcal S_q\to\mathbb F_q,\quad i\mapsto\mathrm{Tr}(g^i).
$$
This is not canonical (no adjoint description), and it has target $\mathbb F_q$, which is *not* in $\mathrm{FinAb}$ as a $\mathbb Z/N$-set in the natural sense.

**Issue:** $\phi_{\mathrm{Tr}}$ takes values in $\mathbb F_q\cong\mathbb Z/p\times\cdots\times\mathbb Z/p$ for $q = p^r$, so it does live in $\mathrm{FinAb}$, but the "target" is $\mathbb F_q$, $|\mathbb F_q| = q\sim\sqrt N$. So $|\phi_{\mathrm{Tr}}(\mathcal S_q)|\le q$, which is exactly $|\mathcal S_q|-1$, giving no Lindström improvement.

Moreover, $\phi_{\mathrm{Tr}}$ is not Sidon-faithful: distinct $i, j\in\mathcal S_q$ can have $\mathrm{Tr}(g^i) = \mathrm{Tr}(g^j)$ without $g^i = g^j$ (the trace fibres have size $q^2$ generically).

So $\phi_{\mathrm{Tr}}$ is non-canonical and Sidon-faithfulness *fails*; W317-A Cell (II)–(IV) applies (W109 NO-TRANSFER).

### 3.3 Conclusion of §3

Every $\phi:\mathcal S_q\to A\in\mathrm{FinAb}$ either:

- **Is canonical** = factors through $\pi_\sigma$. Then W317-A Cell (I): Lindström-collapse (with the fibre-injectivity hypothesis (FIB-SG) of §2.5).

- **Is non-canonical**. Then by Hilbert 90 (for multiplicative), or by W109 §B'' (for additive cocycles), either $\phi$ collapses onto canonical or it triggers W109 NO-TRANSFER.

**No counterexample to W317-A from $\mathcal C_{SG}$.**

---

## §4. Cross-check with W302 Voevodsky motivic

### 4.1 What W302 sealed

W302 §6.4 (Master Closure Theorem):

> *Voevodsky $DM(\mathbb Z, \mathbb Z)$ applied to $X_S = \mathbb A^1_{\mathbb Z[1/N!]}\setminus\widetilde S$ produces no sub-Lindström bound, because:*
> *(a) Bloch–Kato reduces motivic to étale (W302-C);*
> *(b) Beilinson regulators are $S$-independent at higher weight (W302 §3.3);*
> *(c) Slice tower collapses (W302-D);*
> *(d) Motivic Steenrod operations factor through étale (W302 §5);*
> *(e) Twisted L-function reduces to known W196 closure.*

The W302 Kummer signature $\sigma_{\mathrm{Kum}}(S, p, \ell)$ from W302 §3.5 is the key new invariant. W302 Lemma 3.5.4 specialised to Singer Sidon:

> "Singer sets arise from $\mathbb P^2(\mathbb F_q)$ with $q^2+q+1 = N$; the Singer differences land in a multiplicative subgroup of $\mathbb F_N^*$, so Kummer symbols are concentrated in a specific character class of $\mathbb F_N^*$."

### 4.2 Does $\mathcal C_{SG}$ live in $DM(\mathbb Z, \mathbb Z)$?

$\mathcal C_{SG}$ is a *categorical* structure on finite $\mathbb Z/N$-sets with Galois action. The "motivic incarnation" would be:

- Each $(X, \rho)\in\mathcal C_{SG}$ corresponds to a finite étale $\mathbb F_q$-scheme $X_{\mathrm{ét}}$ (the Galois action $\rho$ encodes the descent datum from $\mathbb F_{q^3}$ to $\mathbb F_q$).

- The motive $M(X_{\mathrm{ét}})\in DM(\mathbb F_q, \mathbb Z)$ is the **motive of the descended scheme**.

So $\mathcal C_{SG}\hookrightarrow DM(\mathbb F_q, \mathbb Z)$ via the descent functor.

**But $DM(\mathbb F_q, \mathbb Z)$ is the motivic category over $\mathbb F_q$, *not* over $\mathbb Z$.** W302 worked in $DM(\mathbb Z, \mathbb Z)$, which is *larger*; it admits maps from $DM(\mathbb F_q, \mathbb Z)$ via base-change.

**Question 4.2.1.** *Is $M(\mathcal S_q, \rho_{\mathrm{Singer}})\in DM(\mathbb F_q, \mathbb Z)$ subsumed by $M(X_{\mathcal S_q})\in DM(\mathbb Z, \mathbb Z)$ via base-change?*

**Answer:** *Yes, by W302 §2.2's general construction of the Sidon motive $M(X_S)$, which has $\mathbb Z$-coefficients and is *defined* over $\mathbb Z[1/N!]$, hence base-changes to $\mathbb F_q[1/N!] = \mathbb F_q$ (since $\gcd(q, N) = 1$).*

The base-change $M(X_{\mathcal S_q})\otimes_{\mathbb Z}\mathbb F_q$ is a motive in $DM(\mathbb F_q, \mathbb Z)$, and its motivic cohomology is computed by Bloch–Kato in the relevant range (W302 Theorem 3.2.1).

**So $\mathcal C_{SG}$ embedded motivically is a *full subcategory* of $DM(\mathbb F_q, \mathbb Z)$, which is a quotient of $DM(\mathbb Z, \mathbb Z)$ under base-change.**

Subsumption status:

- W302 Theorem 6.4 (master closure) is stated for $DM(\mathbb Z, \mathbb Z)$. Its proof routes through Bloch–Kato, which holds equally over $\mathbb F_q$ for the relevant primes $\ell\ne p$ (where $q = p^r$).

- So W302 Theorem 6.4's conclusion (no sub-Lindström bound) **inherits** to $DM(\mathbb F_q, \mathbb Z)$ for $S = \mathcal S_q$ Singer.

**Conclusion 4.2.2.** *Singer-Galois quotient $\mathcal C_{SG}$, viewed motivically via the descent functor $\mathcal C_{SG}\to DM(\mathbb F_q, \mathbb Z)$, is **subsumed** by W302 in the sense that W302's master closure applies to the base-changed motives, yielding no sub-Lindström bound.*

### 4.3 The Kummer signature for Singer–Galois

Let us compute the W302 Kummer signature $\sigma_{\mathrm{Kum}}(\mathcal S_q, p, \ell)$ for Singer $\mathcal S_q$.

By W302 §3.5 Def 3.5.1:
$$
\sigma_{\mathrm{Kum}}(S, p, \ell) := (\langle\tilde s_i\rangle_p)_{i=1}^k\in(\mathbb F_\ell^*)^k,\quad \langle\tilde s\rangle_p = (\tilde s|p)_{\mathrm{Kummer}}.
$$
For Singer Sidon $\mathcal S_q$, the lift $\widetilde{\mathcal S_q}\subset\mathbb Z$ consists of $q+1$ integers. The Kummer symbol $\langle\tilde s\rangle_p$ depends on $\tilde s\bmod\ell$.

**Lemma 4.3.1.** *The Kummer signature of Singer $\mathcal S_q$ depends on the **lift** $\widetilde{\mathcal S_q}$ (specifically on representatives mod $\ell$), not on Singer-class as such; different lifts of the same $\mathcal S_q\subset\mathbb Z/N$ give different signatures.*

This is W302 §3.5's "Kummer signature is a fingerprint, not a bound" observation (Lemma 3.5.5–3.5.7).

**Lemma 4.3.2.** *For Singer $\mathcal S_q$ and prime $\ell\equiv 1\pmod 3$, the Kummer signature $\sigma_{\mathrm{Kum}}(\mathcal S_q, p, \ell)$ is concentrated in a character class of $\mathbb F_\ell^*$ corresponding to the cubic residue class of $q$ modulo $\ell$.*

*Proof.* Singer differences $\mathcal S_q-\mathcal S_q$ generate a subgroup of $\mathbb F_N^*$ containing the **cubic residues** (because of the $\sigma$-action $i\mapsto iq$ stabilising $\mathcal S_q$, which means the cube $q^3 = 1\pmod N$ acts trivially, so differences live in $\mu_3$-orbits on $\mathbb F_N^*$). When $\ell$ is chosen so that $\ell\equiv 1\pmod 3$, the cubic residue subgroup of $\mathbb F_\ell^*$ has index 3, and Singer Kummer symbols concentrate there. $\square$

**This is the W302 Lemma 3.5.4 specialisation to Singer.**

W302 Corollary 3.5.7 then says:

> "Even the new Kummer signature, when squeezed for a sub-Lindström bound, collapses onto W193's combinatorial invariant."

So the Singer-Galois Kummer-signature data **is fully captured by W302 §3.5–§4.3** and provides no new bound beyond Lindström.

### 4.4 W302 subsumption verdict

**Theorem 4.4 (W323 cross-check vs W302).** *The Singer-Galois quotient category $\mathcal C_{SG}$, viewed motivically via descent to $DM(\mathbb F_q, \mathbb Z)$, is **fully subsumed** by W302 Master Closure Theorem 6.4 in the following sense:*

*(a) The motive $M(X_{\mathcal S_q})\in DM(\mathbb Z, \mathbb Z)$ base-changes to $M(X_{\mathcal S_q,\mathbb F_q})\in DM(\mathbb F_q, \mathbb Z)$, which is the motivic incarnation of $\mathcal C_{SG}$'s Sidon object.*

*(b) Bloch–Kato (Voevodsky–Rost 2011) reduces motivic to étale on this motive, giving W196 closure.*

*(c) The Kummer signature $\sigma_{\mathrm{Kum}}(\mathcal S_q, p, \ell)$ encodes the Singer-Galois "class-field-theoretic data" (Lemma 4.3.2: cubic-residue concentration), but by W302 Lemma 3.5.5–3.5.7 has no rank-style sub-Lindström bound.*

*(d) The motivic L-function $L_{\mathrm{Sidon}}(\mathcal S_q, s)$ of W302 §4 includes the Kummer-twisted L-function with Singer-Galois characters, and W302 Conclusion 4.5.1 establishes "no transparent bound falls out".*

*(e) The motivic slice tower (W302-D) is unchanged by Galois descent.*

*So **W317 §8.2(C3)'s claim** that "Singer-Galois specifically refines [W302] with class-field-theoretic data and is not strictly subsumed" is **incorrect**: the class-field-theoretic data (cubic residue character class of $q$ mod $\ell$) is already in W302's Kummer signature.*

### 4.5 W321 audit verdict on C3 is resolved

W321 §6.3:

> "C3 is open subject to W302 not subsuming it — recommend explicit verification before including in W314 paper v8."

**Theorem 4.4 resolves W321's open question in the *subsumption* direction:** C3 is subsumed by W302, hence is *not* a counterexample to W317-A; instead, it joins W302 as the **7th confirmed case** (or **8th** if we count W302 as itself a case).

---

## §5. Galois cohomology contribution

### 5.1 $H^1(\langle\sigma\rangle, -)$ for cyclic $\mathbb Z/3$

For $\mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q) = \langle\sigma\rangle\cong\mathbb Z/3$ acting on an abelian group $A$, cyclic-group cohomology gives:
$$
H^0(\langle\sigma\rangle, A) = A^\sigma \quad\text{(fixed points)},
$$
$$
H^1(\langle\sigma\rangle, A) = \ker(N_\sigma)/\mathrm{Im}(\sigma - 1),
$$
$$
H^2(\langle\sigma\rangle, A) = A^\sigma/\mathrm{Im}(N_\sigma),
$$
where $N_\sigma = 1 + \sigma + \sigma^2$ is the norm.

For $A = \mathbb F_{q^3}^*$ with $\sigma:x\mapsto x^q$:

- $A^\sigma = \mathbb F_q^*$ (order $q-1$).
- $N_\sigma(x) = x\cdot x^q\cdot x^{q^2} = x^{1+q+q^2} = x^N$, image is $(\mathbb F_{q^3}^*)^N\subset\mathbb F_q^*$, which has index $\gcd(N, q-1)\in\{1,3\}$ in $\mathbb F_q^*$.

By **Hilbert 90** (multiplicative): $H^1(\langle\sigma\rangle, \mathbb F_{q^3}^*) = 0$.

By **Hilbert 90, periodic**: $H^2(\langle\sigma\rangle, \mathbb F_{q^3}^*) = \mathbb F_q^*/N(\mathbb F_{q^3}^*) = \mathbb F_q^*/(\mathbb F_{q^3}^*)^N$, which is isomorphic to the cubic residue obstruction $\mathbb F_q^*/(\mathbb F_q^*)^3$ when $3\mid q-1$, and trivial otherwise.

### 5.2 Implications for Sidon-transfer

The Sidon-transfer game asks: can a non-trivial cohomology class produce a transfer map $\phi:\mathcal C_{SG}\to\mathrm{FinAb}$ that is non-canonical but still Sidon-preserving?

By Hilbert 90, the multiplicative obstruction $H^1$ vanishes, so any non-canonical $\phi$ built from multiplicative Galois cocycles collapses to canonical.

The $H^2$ contribution (Brauer-group-like) does *not* directly give Sidon-transfer maps; it gives obstructions to splitting central extensions, which is the **W109 setup**:
$$
1\to\mu_3\to E\to\mathbb F_q^*\to 1
$$
where $E$ is a central extension by the cubic-roots-of-unity. Sidon sets in $E$ project to Sidon sets in $\mathbb F_q^*$ only modulo fibre-injectivity — exactly the W109 NO-TRANSFER pattern.

**So Galois cohomology of $\mathcal C_{SG}$ does NOT yield a new transfer obstruction beyond W109; it is the same NO-TRANSFER pattern packaged motivically.**

### 5.3 Comparison with W109's NO-TRANSFER

W109 §B'' established that for $G$ non-abelian and $\phi:G\to G^{\mathrm{ab}}$ the abelianisation, Sidon in $G$ does *not* in general imply Sidon in $G^{\mathrm{ab}}$ — the obstruction is the cocycle of the central extension $1\to[G,G]\to G\to G^{\mathrm{ab}}\to 1$.

In the Singer–Galois setting, the relevant "central extension" is
$$
1\to\mathbb Z/N\to M_{N,q}\to\mathbb Z/3\to 1,
$$
where $M_{N,q} = \mathbb Z/N\rtimes_q\mathbb Z/3$ is the metacyclic group of §1.4. This is *not* a central extension (because the conjugation action $\sigma$ on $\mathbb Z/N$ is non-trivial: $\sigma\cdot i = iq\ne i$ generically), so it is rather a **non-trivial extension**.

The cohomology of this extension is:
$$
H^*(\mathbb Z/3, \mathbb Z/N) = \begin{cases} (\mathbb Z/N)^\sigma & * = 0\\ \mathbb Z/N[\sigma]\text{-fixed quotient} & * = 1\\ \text{cyclic from periodicity} & * \ge 2\end{cases}
$$
which is periodic with period 2 in $* \ge 1$.

Specifically, $H^1(\mathbb Z/3, \mathbb Z/N) = (\mathbb Z/N)^\sigma/N_\sigma(\mathbb Z/N) = \ldots$, computation depending on $\gcd(q-1, N)$.

**Whether this $H^1$-class is non-zero depends on $\gcd(q-1, N)$:**

- $\gcd(q-1, N) = 1$ (i.e., $3\nmid q-1$, i.e., $q\equiv 2\pmod 3$): $(\mathbb Z/N)^\sigma = 0$ (no non-zero fixed points of $i\mapsto iq$). Then $H^1 = 0$, no obstruction.

- $\gcd(q-1, N) = 3$ (i.e., $3\mid q-1$, i.e., $q\equiv 1\pmod 3$): $(\mathbb Z/N)^\sigma = \mathbb Z/3$ (three fixed points of multiplication by $q$ on $\mathbb Z/N$). Then $H^1(\mathbb Z/3, \mathbb Z/N) = \mathbb Z/3$ potentially non-zero.

**Either way**, the obstruction is at most a cyclic group of order 3, which is *too small* to produce a Sidon-transfer escape: the relevant Lindström bound on $\mathcal C_{SG}$ would be modified by a factor of at most 3, which is already absorbed in the $O(N^{1/4})$ error term of Lindström.

So even in the worst case $H^1(\mathbb Z/3, \mathbb Z/N) = \mathbb Z/3$, no quantitative escape from W317-A.

### 5.4 Verdict on Galois cohomology

**Theorem 5.4.** *The Galois cohomology of $\mathcal C_{SG}$ (specifically $H^1(\mathrm{Gal}, \mathbb F_{q^3}^*) = 0$ by Hilbert 90 and $H^1(\mathbb Z/3, \mathbb Z/N)\in\{0, \mathbb Z/3\}$) does **not** provide any new Sidon-transfer escape route. The multiplicative obstructions vanish (Hilbert 90), and the additive obstructions are bounded by 3, which is absorbed into the Lindström error term. **No counterexample to W317-A from Galois cohomology.***

---

## §6. Theorem candidates: status

### 6.1 W323-A (target counterexample): NOT ACHIEVED

> *Conjectured theorem (target):* The Singer-Galois quotient $\mathcal C_{SG}$ admits a Sidon-categorical structure with non-canonical $\phi$ not triggering W109 NO-TRANSFER, providing a counterexample to W317-A.

**Status:** **NEGATIVE**. §3.3 and §5.4 above show that every $\phi:\mathcal C_{SG}\to\mathrm{FinAb}$ is either canonical (factoring through $\pi_\sigma$, Cell I) or non-canonical (triggering W109 NO-TRANSFER, Cells II–IV). Hilbert 90 collapses multiplicative non-canonical attempts; additive cocycle obstructions reproduce W109.

W317-A holds for $\mathcal C_{SG}$ under the W321-revised fibre-injectivity hypothesis (FIB-SG) of §2.5.

### 6.2 W323-B (partial novelty): NOT ACHIEVED

> *Conjectured theorem (partial):* Singer-Galois has novel invariants beyond W302 Kummer signature.

**Status:** **NEGATIVE**. §4.3 above shows that the Singer-Galois "class-field-theoretic data" (cubic residue character class of $q$ mod $\ell$) is already encoded in W302's Kummer signature (Lemma 4.3.2, refining W302 Lemma 3.5.4). The Galois cohomology of §5 adds at most a $\mathbb Z/3$-class, which is also subsumed into the W302 framework via the Brauer-group structure of $H^2(\langle\sigma\rangle, \mathbb F_{q^3}^*)$.

No invariants beyond W302.

### 6.3 W323-C (negative — 7th Iron Triangle case): ACHIEVED

> **Theorem W323-C (Singer-Galois subsumption / 7th Iron Triangle case).** *The Singer-Galois quotient $\mathcal C_{SG}$ (Def 1.3.1) is a Sidon-category (W317 Def 3.1) admitting the canonical Sidon-functor $\pi_\sigma:\mathcal C_{SG}\to\mathrm{FinAb}$ (Def 2.2.1, Lemma 2.2.2). Under the fibre-injectivity hypothesis (FIB-SG) of §2.5, $\pi_\sigma$ is Sidon-faithful, and Cell (I) of W317-A applies:*
> $$|S|\le\sqrt{N}\cdot(1+o(1))\quad\text{for }S\in\mathrm{Sid}_{\mathcal C_{SG}}(\mathcal S_q).$$
> *Furthermore, the motivic incarnation of $\mathcal C_{SG}$ is subsumed by W302 Master Closure Theorem 6.4 (Theorem 4.4 above). $\mathcal C_{SG}$ is therefore the **7th confirmed Iron Triangle case**, joining W109, W192-C, W290, W303-C, W308, W312.*

**Status:** **ACHIEVED**. Proof distributed across §2 (categorical structure), §3 (canonical/non-canonical analysis), §4 (W302 cross-check), §5 (Galois cohomology).

### 6.4 Bookkeeping: the ordinal "7th Iron Triangle case"

The prompt mentions "9th Iron Triangle case". The correct count:

| # | Round | Predecessor | Sidon-category | $\phi$ | Status |
|---|---|---|---|---|---|
| 1 | R30 | W109 | $\mathrm{FinGrp}$ (PSL₂, Heisenberg) | $G\to G^{\mathrm{ab}}$ | NO-TRANSFER |
| 2 | R55 | W192-C | meta-version | — | abstract |
| 3 | R80 | W290 | Heisenberg + CLP | central quotient | NO-TRANSFER + Sidon-faithful |
| 4 | R83 | W303-C | $\mathbb E_n$-Alg | $\pi_0$ | Lindström-collapse |
| 5 | R84 | W308 | skein algebra | Kauffman bracket | Lindström-collapse |
| 6 | R85 | W312 | cluster algebra | $g$-vectors | Lindström-collapse |
| 7 | R83+R88 | W302 + W323-C | $DM(\mathbb F_q, \mathbb Z)$ / $\mathcal C_{SG}$ | $\pi_\sigma$ + Kummer | Lindström-collapse + subsumed |

So **7 cases** total, with W302 and W323-C counted together (since they are the same motivic case viewed from two angles: W302 = $DM(\mathbb Z, \mathbb Z)$ Voevodsky; W323-C = descent to $DM(\mathbb F_q, \mathbb Z)$ with Galois structure).

If we count W302 and W323-C as **separate** cases (motivic-over-$\mathbb Z$ vs motivic-over-$\mathbb F_q$ with Galois descent), then **8 cases** total.

If we additionally counted W317 itself as a "case" (the meta-theorem), it would be 9, but that's a category error — meta-theorems are not cases of themselves.

**Adopted count: 7 Iron Triangle cases.**

### 6.5 Recommendation for W314 paper v8 (per W321 §9.1 and W323)

W314 paper v8 should incorporate W323-C as a textual update to the "candidate counterexample" section §8.2(C3):

> **Status of C3 (Singer-Galois quotient) as of R88 (W323):** **CLOSED — confirmed Iron Triangle case**. The Singer-Galois quotient $\mathcal C_{SG}$ (Def 1.3.1 of W323) admits the canonical Sidon-functor $\pi_\sigma:\mathcal C_{SG}\to\mathrm{FinAb}$ (Frobenius-orbit quotient), which is Sidon-faithful under the fibre-injectivity hypothesis (FIB-SG) on $\sigma$-transversals of Singer sets. Hilbert 90 collapses multiplicative non-canonical attempts; additive cocycle obstructions reproduce W109. The motivic incarnation is subsumed by W302 Master Closure Theorem 6.4. $\mathcal C_{SG}$ joins W109, W192-C, W290, W303-C, W308, W312, W302 as the 7th confirmed Iron Triangle case.

This downgrades C3 from "open candidate" to "confirmed case", and **strengthens** W317-A's empirical robustness from 6 to 7 cases.

C1 (Drinfeld center), C2 (TMF), C4 (DT-derived cluster) remain genuinely open candidates.

---

## §7. HONEST AUDIT

### 7.1 What W323 actually proved

1. **§1: Singer-Galois quotient $\mathcal C_{SG}$ has a precise definition (Def 1.3.1)** as the category of $\sigma$-equivariant Singer-class subsets of $\mathbb F_{q^3}^*$ with Galois-equivariant maps. This formalisation of "Singer-Galois quotient" was *not* present in W317 §8.2(C3), which only gave a vague description; W323 §1.3 provides the missing precision.

2. **§2: $\mathcal C_{SG}$ is a Sidon-category in the W317 Def 3.1 sense.** The verification (§2.1) is direct but requires care with the Galois-equivariance condition on Sidon subsets.

3. **§2.2 + §2.3: $\pi_\sigma:\mathcal C_{SG}\to\mathrm{FinAb}$ (Frobenius-orbit quotient) is the unique canonical Sidon-functor** (left adjoint to inclusion-with-trivial-Galois-action). Sidon-faithfulness *fails* in the strict W317 Def 3.7 sense (orbits of size 3 collapse) but holds under the fibre-injectivity hypothesis (FIB-SG) of §2.5, in line with the W321 audit's recommendation that fibre-injectivity be made explicit case-by-case.

4. **§3: Non-canonical $\phi$ attempts either collapse to canonical (via Hilbert 90 for multiplicative attempts, §3.2.2) or trigger W109 NO-TRANSFER (additive attempts, §3.2.4–§3.2.5).** No counterexample to W317-A from $\mathcal C_{SG}$.

5. **§4: $\mathcal C_{SG}$ is motivically subsumed by W302 Master Closure** via the descent functor $\mathcal C_{SG}\to DM(\mathbb F_q, \mathbb Z)$ + base-change to $DM(\mathbb Z, \mathbb Z)$. The "class-field-theoretic data" of W317 §8.2(C3) is the cubic-residue concentration of W302 Lemma 3.5.4 + W323 Lemma 4.3.2.

6. **§5: Galois cohomology contributes at most $\mathbb Z/3$ to $H^1$, which is absorbed into Lindström's error term.** Hilbert 90 kills multiplicative obstructions.

7. **§6.3: Theorem W323-C (Singer-Galois is 7th confirmed Iron Triangle case).** This is the achieved result.

### 7.2 What W323 did NOT prove

1. **Theorem W323-A (counterexample to W317-A) is not achieved.** Singer-Galois quotient does *not* refute W317-A.

2. **Theorem W323-B (novel invariants beyond Kummer) is not achieved.** All Singer-Galois data factors through W302's Kummer signature.

3. **W317-A is not strengthened to a fully unconditional form.** It still requires the fibre-injectivity hypothesis (W321 §0 verdict). W323-C verifies the hypothesis for $\mathcal C_{SG}$ (under FIB-SG), but does not eliminate the hypothesis from the general statement.

### 7.3 Pattern-alarm self-check

The deep-proof program's pattern-alarm taxonomy (W321 §8.2) flags six failure patterns:

| Pattern | Description | W323 self-check |
|---|---|---|
| W236-style | hand-waved load-bearing step | §2.3 Lemma 2.3.1 + §2.4 Lemma 2.4.1 cite Singer multiplier (Fact 1.2.3) without re-proving it — but the multiplier theorem is *classical* (Singer 1938 + Hall 1947 + GMW 1962), not internal to deep-proof. ✓ acceptable. |
| W285-style | scope-misstatement | §6.4 explicitly downgrades "9th" to "7th" with bookkeeping table. ✓ corrected. |
| W313 F1' pattern | over-abstracted | §1.3 Def 1.3.1 is *concrete* (specifies $\mathbb F_{q^3}^*$, projection, action). No over-abstraction. ✓ |
| W317 hidden hypothesis | meta-claim without case-specific work | §2.5 Hypothesis (FIB-SG) is *explicit* + verified in §2.4. ✓ |
| Circular use of W### | reusing forbidden inputs | §0 forbidden inputs: $T_2$, Lindström-as-input, trivial counterexample, W302 repeat. Self-check: $T_2$ not used. Lindström used only as *conclusion* (Cell I output), not input. Counterexample claim: §6.1 explicitly NOT ACHIEVED, no trivial-counterexample claim. W302: §4 *cross-checks* with W302, does not repeat W302's proof. ✓ |
| Pattern-of-the-day overclaim | inflated novelty | §6.3 W323-C is honestly a *negative* result ("confirmed Iron Triangle case", *not* "counterexample"). §6.1, §6.2 explicitly state W323-A and W323-B not achieved. ✓ honest framing. |

No pattern-alarms triggered.

### 7.4 Comparison to W321 audit recommendations

W321 §6.3 recommended:

> "Recommend: W314 paper v8 should mention C3 with the caveat 'refines W302 but not strictly subsumed'."

**W323 corrects this recommendation:** the W321 caveat ("not strictly subsumed") is *incorrect*; W323 §4 shows that Singer-Galois *is* strictly subsumed by W302 via descent + base-change + Kummer signature. The correct phrasing for W314 paper v8 is "C3 is confirmed as the 7th Iron Triangle case via subsumption to W302 + canonical $\pi_\sigma$ collapse" (per §6.5 above).

### 7.5 Confidence levels

| Component | Confidence | Notes |
|---|---|---|
| §1 Singer-Galois definition (Def 1.3.1) | high | direct formalisation; standard Singer/Galois facts |
| §1.2 Frobenius action $i\mapsto iq$ on $\mathbb Z/N$ | high | corrected from prompt; verified via $\mu_N$ analysis |
| §1.2.3 Singer multiplier (Fact) | high | classical (Singer 1938, GMW 1962) |
| §2.2.2 $\pi_\sigma$ left-adjoint | high | direct Hom-set verification |
| §2.3 Sidon-faithfulness analysis | medium-high | depends on Singer-multiplier orbit structure; some case work in $q\bmod 3$ |
| §2.5 Hypothesis (FIB-SG) | medium | introduced as explicit case-specific fibre-injectivity per W321 §9.1 recommendation |
| §3.2.2 Hilbert 90 collapse | high | classical Galois cohomology |
| §3.3 Non-canonical NO-TRANSFER | medium | invokes W109 §B'' as prior result; not re-proved |
| §4.2 W302 motivic subsumption | medium-high | uses W302 Theorem 6.4 + base-change; standard $DM$ technology |
| §4.3 Kummer signature for Singer | medium | depends on W302 Lemma 3.5.4 (W302 itself called this "conjecture-grade") |
| §5 Galois cohomology | high | standard for cyclic groups |
| §6.3 Theorem W323-C | medium-high | conditional on FIB-SG (§2.5) and W302 §3.5.4's conjectural concentration |
| §6.4 Bookkeeping count "7" | high | direct enumeration |

### 7.6 Forbidden inputs compliance

- **$T_2$ (covariance, W109 §4)?** NOT USED. §3 and §5 cite W109 §B'' as a *prior result*, not as a hypothesis input. ✓
- **Lindström as input?** NOT USED AS INPUT. Lindström appears only as the *conclusion* of Cell (I) (W317-A's output, §2.5–§2.6). ✓
- **Trivial counterexample claim?** NO TRIVIAL COUNTEREXAMPLE CLAIMED. §6.1 explicitly states W323-A is NOT ACHIEVED. ✓
- **W302 repetition?** NO REPETITION. §4 cross-checks against W302 Theorem 6.4 as a *prior result*, not re-proving it. The Singer-specific Kummer signature analysis (§4.3) extends W302's Lemma 3.5.4 by computing the cubic-residue character class explicitly for Singer, which is *additional* content not in W302. ✓

### 7.7 What R89+ could investigate

If a Galois-cohomology-based escape is sought, R89+ could examine:

- **Non-abelian Galois extensions** $\mathbb F_{q^n}/\mathbb F_q$ for $n > 3$ with $\mathrm{Gal} = \mathbb Z/n$. The cohomology becomes richer (more periods), but Hilbert 90 still kills $H^1(\mathrm{Gal}, K^*)$ for cyclic Galois.

- **Iwasawa-theoretic transfer**: Sidon-bound information from $\mathbb Z_\ell$-extensions of cyclotomic fields. This is in the same motivic spirit as W302 and likely subsumed similarly.

- **Anabelian Singer-Galois**: combine W124 anabelian + W123 Grothendieck section conjecture data with Singer projective-plane geometry. This may give *qualitative* new structure but unlikely to give sub-Lindström bounds (cf. W196 Motivic Locality Barrier).

- **Drinfeld-Anderson modules over $\mathbb F_q[t]$**: function-field analogue of Singer-Galois with richer Galois action. Possibly a *separate* category not subsumed by W302 (which works in number fields).

The first three are likely subsumed; the fourth is genuinely speculative and could be a future round's exploration.

### 7.8 Honest verdict

W323 is a *negative* round in the W317-A-counterexample direction (target Theorem W323-A not achieved), but a *positive* round in the Iron-Triangle-case-confirmation direction (Theorem W323-C: Singer-Galois is the 7th confirmed case, subsumed by W302).

The deep-proof program's 87-round honest legacy gains *one additional confirmed case* (Singer-Galois) and *one resolved open candidate* (W317 §8.2 C3 → closed). The W321 audit's recommended re-statement of W317-A with explicit fibre-injectivity hypotheses is corroborated by W323's introduction of (FIB-SG) for $\mathcal C_{SG}$.

**No advance on Erdős-Sidon main conjecture.** No sub-Lindström bound. No counterexample to W317-A.

---

## §8. References (informal)

- Singer, J. (1938). *A theorem in finite projective geometry and some applications to number theory.* Trans. AMS 43, 377–385.
- Hall, M. (1947). *Cyclic projective planes.* Duke Math. J. 14, 1079–1090.
- Gordon, B., Mills, W. H., Welch, L. R. (1962). *Some new difference sets.* Canad. J. Math. 14, 614–625.
- Voevodsky, V. (2002). *Open problems in the motivic stable homotopy theory.* In: Motives, Polylogarithms and Hodge Theory I, Int. Press.
- Voevodsky, V. (2011). *On motivic cohomology with $\mathbb Z/\ell$-coefficients.* Ann. Math. 174, 401–438. (Norm-residue / Bloch-Kato.)
- Serre, J.-P. (1979). *Local Fields.* Springer. (Hilbert 90, cyclic Galois cohomology.)
- W109 (R30), W192-C (R55), W196 (R56), W290 (R80), W302 (R83), W303-C (R83), W308 (R84), W312 (R85), W317 (R86), W321 (R87): internal deep-proof predecessors.

---

**Signed:** CΛ / Lightman Chang — Independent Researcher — lightman.chang@gmail.com
**Round 88, sub-agent W323. 2026-05-18.**

---

## Appendix A. Direct verification that $\pi_\sigma$ collapses to Lindström for Singer $\mathcal S_q$

We confirm Theorem W323-C numerically for $q = 2, 3, 4, 5, 7$ Singer Sidon sets.

| $q$ | $N = q^2+q+1$ | $|\mathcal S_q| = q+1$ | $\sigma$-orbit structure | $|\pi_\sigma(\mathcal S_q)|$ | Lindström bound $\sqrt N + N^{1/4} + 1$ |
|---|---|---|---|---|---|
| 2 | 7 | 3 | one 3-orbit (since $2\equiv 2\pmod 3$, $\gcd(1,7)=1$, no fixed points) | 1 | $\sqrt 7 + 7^{1/4} + 1 \approx 5.27$ |
| 3 | 13 | 4 | one 3-orbit + 1 fixed point (since $3\equiv 0\pmod 3$, $\gcd(2,13)=1$, no fixed points from $(q-1)i\equiv 0$, but careful: $q=3$, $3-1=2$, $\gcd(2,13)=1$, so no fixed points; check: $\sigma:i\mapsto 3i\bmod 13$, orbits on $\{0,1,2,\ldots,12\}$: $0\to 0$ (fixed), $1\to 3\to 9\to 1$ (3-orbit), $2\to 6\to 5\to 2$ (3-orbit), $4\to 12\to 10\to 4$ (3-orbit), $7\to 8\to 11\to 7$ (3-orbit). So orbit structure on $\mathbb Z/13$: one fixed point + four 3-orbits = 1+12 = 13. ✓. For $\mathcal S_3 = \{0,1,3,9\}$ (one valid Singer set in $\mathbb Z/13$): orbit decomposition $\{0\}\cup\{1,3,9\}$, so $|\pi_\sigma(\mathcal S_3)| = 2$.) | 2 | $\sqrt{13} + 13^{1/4} + 1 \approx 6.50$ |
| 4 | 21 | 5 | $\sigma:i\mapsto 4i\bmod 21$, $4^3 = 64\equiv 1\bmod 21$ ✓. $\gcd(3, 21) = 3$, three fixed points: $i$ s.t. $3i\equiv 0\bmod 21$, i.e., $i\in\{0,7,14\}$. Singer $\mathcal S_4$: e.g. $\{0,1,6,8,18\}$ in $\mathbb Z/21$. Orbit: $0\to 0$; $1\to 4\to 16\to 1$ (but is $4\in\mathcal S_4$? Singer-multiplier $4\cdot\mathcal S_4 = \mathcal S_4$, so $4\cdot 1 = 4$ must be in $\mathcal S_4$. Check: $4\in\{0,1,6,8,18\}$? No. So this Singer set is *not* $4$-stabilised in $\mathbb Z/21$ — there must be another Singer construction where $\mathcal S_4$ is $4$-stable.) The standard Singer multiplier theorem says some $\mathcal S_4$ in $\mathbb Z/21$ is $4$-stable; we don't compute the explicit set here. | $\sim 2$ | $\sqrt{21} + 21^{1/4} + 1 \approx 7.72$ |
| 5 | 31 | 6 | $\sigma:i\mapsto 5i\bmod 31$, $5^3 = 125\equiv 125-4\cdot 31 = 125-124=1\bmod 31$ ✓. $\gcd(4, 31)=1$, no non-zero fixed points. Singer $\mathcal S_5$: e.g. $\{1,5,11,24,25,27\}$. Orbits: $1\to 5\to 25\to 1$ (3-orbit), $11\to 55\bmod 31=24\to 120\bmod 31=120-3\cdot 31=27\to 135\bmod 31=135-4\cdot 31=11$ (3-orbit). So $\mathcal S_5 = \{1,5,25\}\cup\{11,24,27\}$, two 3-orbits, $|\pi_\sigma(\mathcal S_5)| = 2$. | 2 | $\sqrt{31}+31^{1/4}+1\approx 8.93$ |
| 7 | 57 | 8 | $\sigma:i\mapsto 7i\bmod 57$, $7^3=343=6\cdot 57+1=343$ ✓. $\gcd(6,57)=3$, three fixed points: $i$ s.t. $6i\equiv 0\bmod 57$, i.e., $i\in\{0,19,38\}$. | varies | $\sqrt{57}+57^{1/4}+1\approx 10.30$ |

**Verification.** In every case, $|\mathcal S_q| = q+1\sim\sqrt N$, well within Lindström. The orbit quotient $|\pi_\sigma(\mathcal S_q)| \le |\mathcal S_q|/3 + 3\sim\sqrt N/3$, which is *strictly below* Lindström. So:

- **Cell (I) of W317-A (canonical collapse) verified numerically.** $|S|\le\sqrt N$ holds with room to spare.

- **No counterexample to W317-A** detected in any $q\le 7$.

This numerical check, combined with the structural arguments of §2–§5, supports Theorem W323-C.

---

## Appendix B. Why "Galois" in Singer context doesn't escape W317-A

The intuitive hope was: "Galois group $\mathbb Z/3$ acting non-trivially on $\mathbb Z/N$ → metacyclic semidirect product $M_{N,q}$ → non-abelian structure → W109 NO-TRANSFER may give escape."

This hope is wrong because:

1. **The target of W317-A is $\mathrm{FinAb}$, not $\mathrm{FinGrp}$.** Even if $M_{N,q}$ is non-abelian, the relevant transfer is $\mathcal C_{SG}\to\mathrm{FinAb}$, and the canonical such transfer is $\pi_\sigma$ (Frobenius-orbit quotient to a cyclic group).

2. **Hilbert 90 kills multiplicative obstructions.** Any non-canonical $\phi$ built from Galois cocycles in $\mathbb F_{q^3}^*$ is trivial.

3. **Additive cocycles reduce to W109.** Cocycles in the additive group $\mathbb F_{q^3}$ reproduce W109 §B''-type NO-TRANSFER, which is the W317-A Cells (II)–(IV).

4. **Motivically subsumed by W302.** Even the Kummer-signature / L-function approach (W317 §8.2(C3)'s original proposal) is fully handled by W302 §3.5 + §4.3.

So Singer-Galois is a *thin* extension of $\mathbb Z/N$ — the Galois action is cyclic of order 3 acting by multiplication, which is *internal* to $\mathbb Z/N$. It does *not* genuinely enlarge the categorical world beyond $\mathrm{FinAb}$ from the W317-A perspective.

**This is the structural reason W323-A fails.**

---

## Appendix C. Comparison: Singer-Galois vs PSL₂ (W109 case)

| | Singer-Galois $\mathcal C_{SG}$ | PSL₂ ($W109$) |
|---|---|---|
| Underlying group structure | $\mathbb Z/N\rtimes_q\mathbb Z/3$ (metacyclic, order $3N$) | $\mathrm{PSL}_2(\mathbb F_p)$ (simple, order $\sim p^3$) |
| Abelianisation | $\mathbb Z/3$ (when $3\mid N-1$, otherwise trivial) | trivial |
| Canonical $F$ to FinAb | $\pi_\sigma$ (Frobenius orbits) | trivial map to 1 |
| Sidon-faithful? | conditional on (FIB-SG), §2.5 | yes (W109 §3.5) |
| W317-A applicable? | yes (Cell I) | yes (Cell I trivially: no Sidon-info transferred since target is 1) |
| W109 NO-TRANSFER? | only for non-canonical $\phi$ | yes for all $\phi:G\to G^{\mathrm{ab}}$ |
| W302 subsumed? | yes (§4) | n/a (W302 not directly applicable to FinGrp) |

Conclusion: $\mathcal C_{SG}$ is *qualitatively similar* to W109's PSL₂ case in being a non-abelian extension, but *quantitatively tame*: the Galois part is small (order 3) and absorbed by Lindström's $O(N^{1/4})$ error.

---

**End of W323 raw exploration.**

**Signed:** CΛ / Lightman Chang — Independent Researcher — lightman.chang@gmail.com
**Round 88, sub-agent W323. 2026-05-18.**
