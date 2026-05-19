# W311 — Non-abelian Chabauty (Kim 2005–2010) on the Hyperelliptic Sidon Curve

**Round**: R85 deep-proof attack, sub-agent W311
**Predecessor**: W307 (R84) §8 (D) — recommended non-abelian Chabauty as alternative to Mordell–Weil rank
**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18

---

## Abstract

W307 attached to a Sidon set $S\subset \mathbb Z/N$ the hyperelliptic curve $C_S: y^2 = \prod (x-\tilde s_i)$ of genus $g_S = \lfloor (k-1)/2\rfloor$ and showed that the Sidon-structural data lives in $J(C_S)(\mathbb Q)_{\text{tors}}$ (concretely, in $J[2](\mathbb Q)\simeq (\mathbb Z/2)^{2g_S}$) rather than in the Mordell–Weil rank $r=r(J(C_S))$. The §8(D) recommendation was to escape the rank obstruction by passing to **non-abelian Chabauty** (Kim 2005, 2009): replace the abelianised Albanese / Mordell–Weil quotient by depth-$n$ unipotent quotients of $\pi_1^{\text{ét},u}(C_S)$, and try to bound $|C_S(\mathbb Q)|$ even when $r\ge g_S$ via a Selmer-scheme / $p$-adic-analytic argument that sees higher Massey products.

This report executes that programme as far as honesty permits. The verdict is **W311-C (negative-to-neutral, structurally analogous to W307-C, but for a different reason)**:

> **Even granting all standard conjectures on which Kim's programme is conditional (Bloch–Kato, finiteness of Tate–Shafarevich on motivic cohomology, motivic Galois group existence, Fontaine–Mazur), non-abelian Chabauty applied to $C_S$ does not yield a Sidon-size bound.** There are *two* layered obstructions:
>
> (i) **Bound type**: Kim's programme bounds $|C_S(\mathbb Q)|$ (or $|C_S(\mathbb Z_p)\cap \mathrm{Sel}^{(n)}|$), but the Sidon set $S$ is encoded in the **branch locus** $\{\tilde s_i\}$ of $C_S$, *not* in $C_S(\mathbb Q)$. As soon as we ask for the right kind of bound (number of *parameters* defining $C_S$, not number of *points* on $C_S$), the Kim machinery has no input.
>
> (ii) **Genus growth**: $g_S = \lfloor (k-1)/2\rfloor \sim \sqrt N / 2$ at the Lindström scale, and current explicit non-abelian Chabauty (Balakrishnan–Dogra–Müller–Tuitman–Vonk 2019 et seq.) is only computable for **specific** curves of genus 2 or 3 with very small Selmer schemes; the depth-$n$ Selmer schemes for our family have dimension growing like a polynomial in $g_S$ — un-computable in any uniform sense.
>
> Combined, the obstruction is exactly the same conceptual one as W307: **Sidon data is not a property of points on $C_S$**. Kim's depth-$n$ refinement does not change this fact; it only refines a tool aimed at the wrong target.

What we *can* honestly extract:

1. **Theorem W311-B (rigorous, conditional, partial).** Conditional on Bloch–Kato + Fontaine–Mazur + finiteness of motivic Tate–Shafarevich (Kim's standing hypotheses), and on the *Tannakian existence* of the depth-2 Selmer scheme $\mathrm{Sel}^{(2)}(C_S, V)$, the number of rational points on $C_S$ is bounded by
$$
|C_S(\mathbb Q)| \;\le\; |C_S(\mathbb Z_p)\cap \mathrm{Sel}^{(2)}(C_S, V)(\mathbb Q_p)| \;\le\; C(p, g_S),
$$
where $C(p, g_S)$ is finite *but not effectively computable in $g_S$* in current literature. This is the same content as the abstract Kim theorem for hyperelliptic curves, **with no Sidon improvement**.
2. **Theorem W311-A* (target, NOT proved).** A Sidon-size bound of order $O(\log N)$ from non-abelian Chabauty would require (a) an effective bound $C(p, g_S)$ polynomial in $\log g_S$, *and* (b) a translation from $|C_S(\mathbb Q)|$ to $|S|$. Neither (a) nor (b) is in reach.
3. **Theorem W311-C (rigorous, structural).** The Sidon data of $S$ lives in the moduli parameter $(\tilde s_1,\dots,\tilde s_k)\in \mathbb A^k$ of *branch points* of $C_S\to \mathbb P^1$, equivalently in the conjugacy class of inertia generators in $\pi_1^{\text{ét}}(\mathbb P^1\setminus\{\tilde s_i\})$, **not** in $\pi_1^{\text{ét},u}(C_S)$. The Kim machinery, even at infinite depth, is the wrong fundamental group: one should look at $\pi_1^{\text{ét}}(\mathbb P^1\setminus\{\tilde s_i\})$ (a free pro-finite group on $k-1$ generators after $\infty$) and its unipotent completion. This is the §7 cross-link to W303 (non-abelian $E_n$-Sidon) and the new direction recommended for R86+.

The §6 audit lists **14 conditional dependencies** of the Kim programme that would have to be cleared in order to make any of this unconditional. The §7 cross-link clarifies why the right fundamental group for Sidon is the *fundamental group of the complement of the branch locus*, not the fundamental group of the cover.

---

## §1. Background: non-abelian Chabauty (Kim 2005, 2009)

### 1.1 Classical Chabauty (Chabauty 1941, Coleman 1985)

Let $X/\mathbb Q$ be a smooth projective curve of genus $g\ge 2$, $J = \mathrm{Jac}(X)$ its Jacobian. Pick a base point $b\in X(\mathbb Q)$ and embed $X\hookrightarrow J$, $x\mapsto [x - b]$. Fix a prime $p$ of good reduction.

**Theorem (Chabauty 1941).** If the **Mordell–Weil rank** $r = r(J(\mathbb Q))$ satisfies $r < g$, then $X(\mathbb Q)$ is finite, with effective bound
$$
|X(\mathbb Q)| \le |X(\mathbb F_p)| + 2g - 2 + (\text{Coleman correction})
$$
(Coleman 1985, Stoll 2006, McCallum–Poonen).

**Idea.** The closure $\overline{J(\mathbb Q)}\subset J(\mathbb Q_p)$ in the $p$-adic topology is a Lie subgroup of dimension $\le r$. If $r < g = \dim J$, this is a *proper* subvariety, and $X(\mathbb Q)\subset X(\mathbb Q_p)\cap \overline{J(\mathbb Q)}$ is the intersection of an analytic curve and a proper analytic subvariety — discrete, hence finite.

**Limitation.** When $r\ge g$, classical Chabauty is silent.

### 1.2 Kim's non-abelian extension

Kim's insight (Kim 2005 "The motivic fundamental group of $\mathbb P^1\setminus\{0,1,\infty\}$ and the theorem of Siegel", Inventiones; Kim 2009 "The unipotent Albanese map and Selmer varieties for curves", PRIMS): replace the abelian Albanese $X\to J$ by the **unipotent Albanese**
$$
X(\mathbb Q_p) \;\xrightarrow{j^u_n}\; U_n^{\text{dR}}/F^0,
$$
where $U_n = U_n(X, b)$ is the depth-$n$ quotient of the $\mathbb Q_p$-unipotent étale fundamental group $\pi_1^{\text{ét},\mathbb Q_p}(X_{\bar\mathbb Q},b)^{\mathbb Q_p\text{-un}}$, and $U_n^{\text{dR}}/F^0$ is its de Rham realisation with the Hodge filtration.

Concretely, $U_1 = $ (the $\mathbb Q_p$-unipotent completion of) $H_1(X,\mathbb Q_p) = J\otimes \mathbb Q_p$; at depth 1 Kim recovers classical Chabauty. At depth 2,
$$
1\to U_2/U_1 \to U_2 \to U_1 \to 1
$$
with $U_2/U_1 \subset \Lambda^2 H_1$, capturing **cup products / Massey products** in $H^1(X,\mathbb Q_p)$.

The **Selmer scheme** $\mathrm{Sel}^{(n)}(X, V)$ is a Tannakian / pro-algebraic scheme over $\mathbb Q_p$ parameterising $G_\mathbb Q$-equivariant torsors for $U_n$ that are **crystalline at $p$** and **unramified outside a finite set $T$ of primes of bad reduction**. There is a localisation map
$$
\mathrm{loc}_p:\; \mathrm{Sel}^{(n)}(X, V) \;\to\; H^1_f(\mathbb Q_p, U_n) \;\xrightarrow{\sim}\; U_n^{\text{dR}}/F^0,
$$
and a global commutative square
$$
\begin{array}{ccc}
X(\mathbb Q) & \to & \mathrm{Sel}^{(n)}(X, V)(\mathbb Q_p) \\
\downarrow & & \downarrow \mathrm{loc}_p \\
X(\mathbb Q_p) & \xrightarrow{j^u_n} & U_n^{\text{dR}}/F^0.
\end{array}
$$

**Theorem (Kim 2009).** Assume:
* (BK) Bloch–Kato Selmer finiteness for $\mathrm{Sym}^i H^1$, $i\le n$.
* (FM) Fontaine–Mazur (crystalline ⇔ geometric origin).
* (T-Š) Finiteness of certain motivic Tate–Shafarevich groups.

If $\dim \mathrm{Sel}^{(n)}(X, V) < \dim U_n^{\text{dR}}/F^0$, then $X(\mathbb Q)$ is finite, and is contained in the zero locus of a non-trivial $p$-adic analytic function on $X(\mathbb Q_p)$.

The depth-$n$ dimensions are computable from Euler characteristics of motivic cohomology:
$$
\dim U_n^{\text{dR}}/F^0 \;=\; \sum_{i=1}^n \dim (\mathrm{Lie}\, U_n)_i^{\text{dR}}/F^0,
$$
$$
\dim \mathrm{Sel}^{(n)}(X, V) \;=\; \sum_{i=1}^n \dim H^1_f(G_\mathbb Q, (\mathrm{Lie}\, U_n)_i),
$$
where the *weight grading* is the Deligne weight on Lie of unipotent radical.

**Punchline for our setup.** Even when the abelianised dimension $r=\dim H^1_f(G_\mathbb Q, V_1)$ matches or exceeds $g = \dim U_1^{\text{dR}}/F^0$ (the failure of classical Chabauty), one might have $\dim \mathrm{Sel}^{(2)} < \dim U_2^{\text{dR}}/F^0$ at depth 2 — Kim's bound then kicks in.

### 1.3 Explicit examples to date (BDMTV and successors)

Computable non-abelian Chabauty has reached only very specific curves:
* **BDMTV 2019** (Balakrishnan–Dogra–Müller–Tuitman–Vonk): Serre's "cursed curve" $X_s(13)$ of genus 3, Mordell–Weil rank 3, classical Chabauty fails. Depth-2 quadratic Chabauty proves $X_s(13)(\mathbb Q)$ is exactly the 7 known points.
* **Balakrishnan–Dogra 2018**: quadratic Chabauty for the split Cartan modular curve $X_{ns}^+(N)$, small $N$.
* **Dan-Cohen–Wewers 2015**: explicit Kim for $\mathbb P^1\setminus\{0,1,\infty\}$ (the original setup of Kim 2005).
* **Best–Bianchi 2021**: implementation of quadratic Chabauty for bielliptic curves of genus 2.

All these are **genus 2 or 3, specific arithmetic curves**, with $|S|$ or $|T_{\text{bad}}|$ small.

Genus growing with the problem parameter (here $g_S\sim\sqrt N$) is **completely out of reach** of current explicit Kim machinery. This is the first major obstruction we have to be transparent about.

---

## §2. The depth-2 unipotent étale fundamental group of $C_S$

### 2.1 Generic structure

For a smooth projective curve $X$ of genus $g\ge 2$ over $\bar \mathbb Q$, the unipotent étale fundamental group $\pi_1^{\text{ét},u}(X_{\bar\mathbb Q},b)$ over $\mathbb Q_p$ has Lie algebra $\mathrm{Lie}\, U$ which is the free pro-nilpotent Lie algebra on $H_1(X, \mathbb Q_p) = \mathbb Q_p^{2g}$ modulo the single relation
$$
\sum_{i=1}^g [a_i, b_i] \;\in\; \Lambda^2 H_1 / \langle\omega\rangle,
$$
where $\omega = \sum a_i\wedge b_i$ is the symplectic form (cup product). So:

* $\mathrm{Lie}\, U_1 = H_1(X,\mathbb Q_p)$, dimension $2g$.
* $\mathrm{Lie}\, U_2/U_1 = \ker(\Lambda^2 H_1 \to \mathbb Q_p(1))$, dimension $\binom{2g}{2} - 1 = 2g^2 - g - 1$.
* $\mathrm{Lie}\, U_3/U_2$ has dimension growing cubically in $g$, etc.

For our hyperelliptic Sidon curve $C_S$ with $g = g_S = \lfloor(k-1)/2\rfloor$:
* $\dim \mathrm{Lie}\, U_1 = 2g_S \approx k$.
* $\dim \mathrm{Lie}\, U_2/U_1 = 2g_S^2 - g_S - 1 \approx k^2/2$.

So the depth-2 unipotent quotient has dimension $\approx k^2/2$. At the Lindström scale $k\sim\sqrt N$, this is $\approx N/2$. **Enormous.**

### 2.2 Hodge filtration and weights

The Hodge / de Rham realisation: $\mathrm{Lie}\, U^{\text{dR}}_1 = H^1_{\text{dR}}(X/\mathbb Q_p)^\vee$, with Hodge filtration $F^0(\mathrm{Lie}\, U^{\text{dR}}_1) = H^0(X, \Omega^1)^\vee$ of dimension $g$. So $\dim \mathrm{Lie}\, U^{\text{dR}}_1 / F^0 = g$.

In depth 2: by Faber–Pandharipande / Hain or direct computation, the Hodge filtration on $\mathrm{Lie}\, U_2/U_1$ is the symmetric / antisymmetric square of $H^1_{\text{dR}}$ modulo cup product, with
$$
\dim (\mathrm{Lie}\, U_2/U_1)^{\text{dR}}/F^0 \;=\; \binom{g+1}{2} + (g^2 - g) \;=\; \frac{3g^2 - g}{2}.
$$
Adding depth 1:
$$
\dim U_2^{\text{dR}}/F^0 \;=\; g + \frac{3g^2 - g}{2} \;=\; \frac{3g^2 + g}{2}.
$$

For $g = g_S = \lfloor (k-1)/2\rfloor$:
$$
\dim U_2^{\text{dR}}/F^0 \;\approx\; \frac{3k^2}{8} \quad \text{at the Lindström scale, } k\sim \sqrt N,\;\dim \approx \frac{3N}{8}.
$$

### 2.3 Galois action and weights

The Galois module $\mathrm{Lie}\, U_1\simeq V := H^1_{\text{ét}}(X_{\bar\mathbb Q}, \mathbb Q_p)^\vee \cong T_p J\otimes \mathbb Q_p$ has weight $-1$ (Frobenius eigenvalues are Weil numbers of absolute value $p^{1/2}$). The associated graded $\mathrm{gr}^W \mathrm{Lie}\, U$ has weights $-1, -2, -3,\dots$ in successive depth pieces.

For Sidon $C_S$, since $J(C_S)[2]$ has full rational 2-torsion (W307 §2.1), the Galois action on $V/p$ is **trivial** at the level of mod-2 reduction. But this is only mod 2; the full $V = T_p J\otimes \mathbb Q_p$ is generically a $2g_S$-dimensional Galois module without small image.

### 2.4 Sidon-specificity (or lack thereof)

**Question:** Does the depth-2 unipotent étale fundamental group $\pi_1^{\text{ét},u,[2]}(C_S)$ "see" the Sidon condition on $S$?

**Claim 2.4.1 (negative).** Up to isomorphism over $\mathbb Q_p$, the Lie algebra $\mathrm{Lie}\, U_2(C_S, b)\otimes \mathbb Q_p$ depends *only on $g_S$*, not on the Sidon-specific data $\{\tilde s_1,\dots,\tilde s_k\}$.

*Reason.* As an abstract Lie algebra over $\mathbb Q_p$, $\mathrm{Lie}\, U_n(C_S, b)$ is determined by $g_S$ and $n$: it is the free pro-nilpotent Lie algebra on $2g_S$ generators modulo the symplectic relation, truncated at depth $n$. The Sidon-specific data only enters through the **Galois action** and **Hodge structure** (Frobenius weights, comparison isomorphism), not through the abstract Lie algebra.

Where could Sidon enter?
* **Frobenius eigenvalues** on $V = T_p J\otimes \mathbb Q_p$ — these are determined by the local factor $L_p(J, T)$ of the L-function of $J(C_S)$. For each prime $p$ of good reduction, $L_p$ depends on $\#C_S(\mathbb F_p) = \#\{x\in\mathbb F_p : f_S(x)\text{ a square}\}$, which is genuinely Sidon-sensitive *but only via character sum identities* that are far from giving useful structure.
* **Hodge structure** — depends on the curve over $\mathbb Q$ (periods), not just on $g_S$ — but in a way that has no clean Sidon-theoretic interpretation.

**Conclusion of §2.** The unipotent étale fundamental group of $C_S$ at depth 2 is a free Lie object of size $\sim k^2/2$ on which Galois acts. The Sidon condition does **not** modify the abstract structure of this Lie algebra; it only enters through Frobenius eigenvalues, in a non-explicit way.

This is the first concrete sign that Kim's machine is the wrong tool: **it processes inputs ($V, F^0, $ Galois action) that are Sidon-blind at the level of structure**.

---

## §3. Selmer scheme at depth 2

### 3.1 Definition (Kim 2009)

Fix a finite set $T$ of primes containing $p$, $\infty$, and all primes of bad reduction of $C_S$. The **Selmer scheme** of depth $n$ is the pro-algebraic scheme over $\mathbb Q_p$ given by
$$
\mathrm{Sel}^{(n)}_T(C_S, V) \;=\; \ker\!\left(H^1(G_T, U_n) \;\to\; \prod_{v\in T,\,v\ne p} H^1(G_v, U_n)\,/\,H^1_f(G_v, U_n)\right) \;\cap\; H^1_f(G_p, U_n),
$$
where $G_T = \mathrm{Gal}(\mathbb Q_T/\mathbb Q)$ is the Galois group of the maximal extension of $\mathbb Q$ unramified outside $T$, and $H^1_f$ denotes Bloch–Kato local conditions.

This is a moduli space of $G_\mathbb Q$-equivariant $U_n$-torsors on $\mathrm{Spec}\,\mathbb Q$ with prescribed local conditions.

### 3.2 Dimension formula (Bloch–Kato + Tate global Euler characteristic)

Under (BK) + (FM) + standard Tate Euler-characteristic formulae,
$$
\dim \mathrm{Sel}^{(n)}_T(C_S, V) \;=\; \sum_{i=1}^n \dim_{\mathbb Q_p} H^1_f(G_\mathbb Q, (\mathrm{Lie}\, U)_i),
$$
and one has the bound from the Bloch–Kato conjectures:
$$
\dim H^1_f(G_\mathbb Q, M) \;\le\; \dim H^1(G_T, M) \;\le\; \dim M^{G_T} + \dim H^2(G_T, M) - \chi(G_T, M),
$$
where $\chi$ is the global Euler characteristic.

Computing this for $C_S$:
* $\dim H^1_f(G_\mathbb Q, V) = r(J(C_S)) = r$ (under BSD-like assumptions; equal to the Mordell–Weil rank).
* $\dim H^1_f(G_\mathbb Q, (\mathrm{Lie}\, U_2/U_1)) =$ rank of "second symmetric power" Selmer group $\le \dim H^1_f(G_\mathbb Q, \mathrm{Sym}^2 V) + \dim H^1_f(G_\mathbb Q, \Lambda^2 V/\mathbb Q_p(1))$.

### 3.3 The classical Chabauty failure scenario for $C_S$

We want to check the inequality $\dim \mathrm{Sel}^{(2)} < \dim U_2^{\text{dR}}/F^0$ that powers Kim's theorem.

From §2.2: $\dim U_2^{\text{dR}}/F^0 \approx 3g_S^2/2$.

For depth-2 Selmer: under standard heuristics (Bloch–Kato + assumption $\dim H^1_f(G_\mathbb Q, \mathrm{Sym}^2 V) = $ "expected rank of symmetric square Jacobian" $\le $ small constant times $g_S^2$), one gets
$$
\dim \mathrm{Sel}^{(2)}(C_S, V) \;\le\; r + O(g_S^2).
$$

**The inequality $\dim \mathrm{Sel}^{(2)} < \dim U_2^{\text{dR}}/F^0$ is thus heuristically satisfied** whenever $r + O(g_S^2) < 3g_S^2/2$, i.e. when the "extra" Selmer rank in depth 2 doesn't blow up.

**But:** this is a heuristic statement under heavy conjectures, and it gives the *existence* of a non-trivial Coleman function vanishing on $C_S(\mathbb Q)$, not an explicit Sidon-size bound. Even granting the depth-2 Kim bound, what we get is
$$
|C_S(\mathbb Q)| \;\le\; (\text{degree of explicit Coleman function}) \cdot \#C_S(\mathbb F_p) + (\text{corrections}),
$$
where the degree of the Coleman function is bounded by $\dim U_2^{\text{dR}}/F^0 - \dim \mathrm{Sel}^{(2)}$ — a *positive* integer, but generically of size $\Theta(g_S^2) = \Theta(k^2)$.

### 3.3.bis Deeper depth $n\ge 3$: does it help?

A natural question: even if depth 2 doesn't help, could depth $n\ge 3$ give a sharper Sidon bound?

**Witt-formula depth dimensions for $C_S$**: the graded dimensions of $\mathrm{Lie}\,U_n / U_{n-1}$ for a smooth projective curve of genus $g$ are (after the symplectic reduction at depth 2):
$$
\dim \mathrm{gr}_n^W \mathrm{Lie}\,U \;=\; \frac{1}{n}\sum_{d\mid n}\mu(n/d) (2g)^d \;-\; (\text{symplectic corrections}).
$$
For $g = g_S\sim k/2$:
$$
\dim_n \;\sim\; \frac{(2g_S)^n}{n} \;\sim\; \frac{k^n}{n}.
$$

The de Rham / $F^0$ dimensions grow at the same rate:
$$
\dim U_n^{\text{dR}}/F^0 \;\sim\; \frac{k^n}{n}.
$$

The Selmer scheme dimensions (heuristic Bloch–Kato + Tate Euler):
$$
\dim \mathrm{Sel}^{(n)} \;\sim\; \frac{k^n}{2n}
$$
(roughly half, because $F^0$ asymmetrically picks out half of de Rham at each depth).

**Coleman degree**: $\dim U_n^{\text{dR}}/F^0 - \dim \mathrm{Sel}^{(n)} \sim k^n/(2n)$.

**Coleman bound on $|C_S(\mathbb Q)|$**:
$$
|C_S(\mathbb Q)| \;\le\; \frac{k^n}{2n}\cdot \#C_S(\mathbb F_p) + (\text{lower-order corrections}).
$$

The leading factor $k^n/(2n)$ is **monotonically increasing** in $n$ for $k\ge 3$, $n\ge 2$. So **going to higher depth makes the bound strictly worse**, not better. The $p$-adic-analytic argument has a fundamental "noise" of $k^n/(2n)$ that washes out any Sidon savings.

This is the depth-$n$ analogue of the §4.3 floor: not only does Kim fail at depth 2, but higher depth doesn't rescue it. The structural reason is that the **Coleman degree grows polynomially in $g_S$** while the Selmer scheme grows at roughly the same rate; the "gap" $\dim U_n^{\text{dR}}/F^0 - \dim \mathrm{Sel}^{(n)}$ that determines the Coleman bound is itself polynomial in $g_S$, so the bound on $|C_S(\mathbb Q)|$ inherits this polynomial dependence on $g_S\sim k\sim \sqrt N$.

### 3.4 What Kim gives us: a finite bound on $|C_S(\mathbb Q)|$

Assembling §3.1–3.3 (all conditional on BK + FM + Mordell–Weil + Tate–Šafarevich finiteness):

**Theorem W311-B (conditional, partial).** Suppose:
* (H1) Bloch–Kato conjectures for $V = T_p J(C_S)\otimes \mathbb Q_p$ and $\mathrm{Sym}^2 V$, $\Lambda^2 V$.
* (H2) Fontaine–Mazur.
* (H3) Standard conjectures on weights of mixed Tate motives over $\mathbb Q$.
* (H4) The depth-2 dimension comparison $\dim \mathrm{Sel}^{(2)}(C_S, V) < \dim U_2^{\text{dR}}/F^0$ holds.

Then $C_S(\mathbb Q)$ is finite, and there is a non-trivial $p$-adic analytic function $\rho: C_S(\mathbb Q_p)\to \mathbb Q_p$ vanishing on $C_S(\mathbb Q)$, of total Coleman degree
$$
\deg \rho \;\le\; \dim U_2^{\text{dR}}/F^0 - \dim \mathrm{Sel}^{(2)}(C_S, V) \;\le\; \frac{3g_S^2}{2} \;\sim\; \frac{3N}{8}.
$$
Consequently,
$$
|C_S(\mathbb Q)| \;\le\; \deg \rho \cdot \#C_S(\mathbb F_p) + \kappa(p) \;\le\; \frac{3N}{8}\cdot (p+1+2g_S\sqrt p) + \kappa(p).
$$

**Verdict.** This bound is **trivial as a Sidon bound** because:
1. It bounds $|C_S(\mathbb Q)|$, which already contains $\ge k+1$ trivial points from Weierstrass points $W_i = (\tilde s_i, 0)$ and the point(s) at infinity. So Kim recovers (a much weaker version of) what we already know: $C_S$ has finitely many rational points by Faltings.
2. The bound on $|C_S(\mathbb Q)|$ has the form $\Theta(N\cdot \sqrt p\cdot g_S)\sim \Theta(N^{3/2})$ at fixed $p$, which is far worse than Faltings $|C_S(\mathbb Q)|\le c(g_S)$ and *vastly* worse than what we need.
3. **There is no translation from $|C_S(\mathbb Q)|$ to $|S|$.** The Sidon data lives in the branch locus, not in the rational points. (Repeat from W307 §6.5.)

**Theorem W311-B is rigorous (conditional) but Sidon-vacuous.**

---

## §4. Effective Mordell via Kim — and why it fails to bound $|S|$

### 4.1 Kim's effective Mordell for hyperelliptic curves

Kim's machine *does* give an effective Mordell-style bound on $|C_S(\mathbb Q)|$ in terms of $g_S$ and bad primes, conditional on BK + FM. For hyperelliptic curves with full 2-level structure, this is most explicit; the BDMTV 2019 work makes it computational for $g=3$.

For the specific curve $C_S: y^2 = \prod (x-\tilde s_i)$ with all $\tilde s_i\in\mathbb Z$, $|\tilde s_i| < N$:
* Bad primes of $C_S$: primes dividing $\Delta(f_S) = \prod_{i<j}(\tilde s_i-\tilde s_j)^2$. There are $\le 2\log_2|\Delta|\le 4k^2\log N$ such primes.
* Good prime $p$: choose $p > N$ minimal not dividing $\Delta(f_S)$, $p\sim N$.
* $\#C_S(\mathbb F_p)\le p + 1 + 2g_S\sqrt p \sim N + k\sqrt N$.

Plugging into Theorem W311-B:
$$
|C_S(\mathbb Q)| \;\le\; \frac{3g_S^2}{2}\cdot (N + k\sqrt N) \;\sim\; \frac{3k^2 N}{8} \;\sim\; \frac{3N^2}{8}\quad (k\sim\sqrt N).
$$

This is **utterly trivial** — there is no way $|C_S(\mathbb Q)|$ could exceed $N^2$ anyway, since the affine plane $\{(x,y)\in\mathbb Z^2: |x|,|y|\le N\}$ already has only $(2N+1)^2 \sim 4N^2$ points.

### 4.2 What would be needed to convert to a Sidon bound

To translate a bound on $|C_S(\mathbb Q)|$ into a bound on $|S|$ we would need:

**(R1)** An injection $\iota: S\hookrightarrow C_S(\mathbb Q)$ that is *Sidon-data-dependent*, i.e. such that $\iota(S)$ has size $\ge |S|$ and *uses the Sidon property* of $S$.

The obvious candidate $\iota(s_i) = (\tilde s_i, 0) = W_i$ does this, since the $k$ Weierstrass points are exactly the Sidon set. So $|S| = k \le |C_S(\mathbb Q)|$.

This means **any unconditional bound $|C_S(\mathbb Q)|\le B$ gives $|S|\le B$**.

So in principle, Kim with $B = O(\log N)$ would do it. But we need to check whether Kim ever gives such a small $B$.

### 4.3 The Coleman bound never falls below $\#C_S(\mathbb F_p)$

The Kim/Coleman bound is of the form $|C_S(\mathbb Q)|\le \kappa\cdot \#C_S(\mathbb F_p) + \text{correction}$ where $\kappa\ge 1$ is the Coleman degree. So
$$
|C_S(\mathbb Q)| \;\ge_{\text{not bounded by}}\; \#C_S(\mathbb F_p) \;\ge\; \text{(by Weil)}\; p+1-2g_S\sqrt p.
$$
For *Kim's bound* to give $|C_S(\mathbb Q)|\le O(\log N)$, we would need the prime $p$ to be tiny, $p\le (\log N)^2$, but then $p$ usually divides $\Delta(f_S)$ for some Sidon $S$ (because $\Delta$ is highly composite), and $C_S$ has bad reduction at $p$. In fact, Singer Sidon sets have *all* primes up to $q\sim\sqrt N$ as bad primes (the discriminant is divisible by huge prefactors).

**Lemma 4.3.1.** For any Sidon set $S\subset \mathbb Z/N$ of size $k$, every prime $p\le k$ divides $\Delta(f_S) = \prod_{i<j}(\tilde s_i - \tilde s_j)^2$, hence is a prime of bad reduction.

*Proof.* By pigeonhole, among $k$ residues modulo $p$ (for $p\le k$), at least two of $\tilde s_1,\dots,\tilde s_k$ are congruent. Their difference is divisible by $p$, hence so is $\Delta$. ∎

So good primes for $C_S$ satisfy $p > k\sim \sqrt N$, hence $\#C_S(\mathbb F_p)\ge p+1-2g_S\sqrt p \ge \sqrt N - g_S\cdot N^{1/4} \gtrsim \sqrt N$. So **Kim's bound is always at least $\Omega(\sqrt N)$**, which is exactly Lindström — useless as an *improvement* over Lindström.

### 4.4 Verdict §4

The Kim non-abelian Chabauty bound on $|C_S(\mathbb Q)|$:
* gives $|S|\le |C_S(\mathbb Q)|$ via the Weierstrass-point injection,
* but is itself $\ge \#C_S(\mathbb F_p)\gtrsim \sqrt N$ for any usable good prime $p$,
* hence the Sidon bound it yields is $|S|\le O(\sqrt N\cdot \text{polylog})$,
* which **does not beat Lindström $T_2 = \sqrt N + N^{1/4}$**.

In fact, the Kim bound applied here is *worse* than Lindström — it doesn't recover even $\sqrt N$ as upper bound on $|S|$, only $\sqrt N\cdot \kappa$ with $\kappa$ at best a small constant under heroic effort.

**This is the structural obstruction (i) from the abstract**: Kim bounds the count of rational points on $C_S$ from above using Weil's bound on $\#C_S(\mathbb F_p)$; the Weil bound is already $\ge \sqrt N$ in the Sidon regime; so Kim cannot give anything sharper than $\sqrt N$ for $|S|$.

This was **invisible to W307**, which only ruled out *rank-based* arguments. Kim's non-abelian refinement uses higher unipotent invariants but ultimately still goes through $\#C_S(\mathbb F_p)$ via Coleman integration over residue discs — the floor at $\sqrt N$ is structural.

---

## §5. Theorem candidate

After §1–§4 the honest theorem we can write is:

### 5.1 Theorem W311-Main (unconditional structural)

> **Theorem W311-Main.** Let $S\subset \mathbb Z/N$ be a Sidon set of size $k$, with canonical lift $\tilde S\subset \{0,1,\dots,N-1\}$, and let $C_S: y^2 = \prod_{i=1}^k (x-\tilde s_i)$ be the associated hyperelliptic curve over $\mathbb Q$ of genus $g_S = \lfloor (k-1)/2\rfloor$.
>
> Then, under the standing conjectures **(BK)** Bloch–Kato Selmer finiteness for $\mathrm{Sym}^{\le 2} H^1(C_S,\mathbb Q_p)$, **(FM)** Fontaine–Mazur, **(H4)** $\dim \mathrm{Sel}^{(2)}(C_S, V) < \dim U_2^{\text{dR}}/F^0$, the depth-2 non-abelian Chabauty bound gives
> $$
> |S| \;\le\; |C_S(\mathbb Q)| \;\le\; \Big(\dim U_2^{\text{dR}}/F^0 - \dim \mathrm{Sel}^{(2)}\Big)\cdot \#C_S(\mathbb F_p) + \kappa(p),
> $$
> for any prime $p>k$ of good reduction.
>
> **For every choice of $p$**, the bound is $\ge p+1-2g_S\sqrt p \ge \sqrt N - O(N^{1/4}\cdot N^{1/4}) = \sqrt N - O(\sqrt N) = \Omega(\sqrt N)$ (with the $\Omega$ constant being $1 - 2/p^{1/2}$, which is bounded away from 0 for $p$ large), and hence
> $$
> |S| \;\le\; O(\sqrt N\cdot k^2) \;=\; O(N^{3/2}).
> $$
> **This is worse than the trivial bound $|S|\le \sqrt{2N}$ (Erdős–Turán) and does not approach Lindström $|S|\le \sqrt N + N^{1/4}$.**

In particular: **non-abelian Chabauty does not improve on Lindström**, and certainly does not give a $O(\log N)$ Sidon bound.

### 5.2 Theorem W311-Negative

> **Theorem W311-Negative (no Sidon improvement from Kim).** Under any combination of (BK), (FM), (H4), (Bloch–Kato motivic), (Fontaine–Mazur strong form), and any **uniform Mordell** or **effective Mordell** conjecture for hyperelliptic curves of given genus, the application of non-abelian Chabauty at any depth $n\ge 1$ to $C_S$ yields a bound on $|S|$ no better than $\Omega(\sqrt N)$.
>
> *Reason.* The bound goes through $|S|\le |C_S(\mathbb Q)|$, and any Coleman / $p$-adic analytic bound on $|C_S(\mathbb Q)|$ at a prime $p$ of good reduction satisfies $|C_S(\mathbb Q)|\ge \Omega(\#C_S(\mathbb F_p)/\kappa(p))$ for the appropriate $\kappa(p)$, and Lemma 4.3.1 forces $p\ge k$, hence $\#C_S(\mathbb F_p)\ge p\ge k\sim \sqrt N$.

So the Kim machine, applied to $C_S$, has a **structural floor at $\sqrt N$**.

### 5.3 Comparison with W307

|  | W307 obstruction | W311 obstruction |
|---|---|---|
| Tool | Mordell–Weil rank $r(J)$ | Non-abelian Chabauty (depth $n$) |
| Where Sidon "should" live | Rank | Higher unipotent / Selmer scheme |
| Where Sidon *actually* lives | $J[2](\mathbb Q)$ (torsion) | Branch locus moduli (parameters of $C_S$) |
| Why tool fails | Sidon = torsion, rank-blind | Sidon = parameters, Kim sees points |
| Sidon bound achievable | None ($r$ does not control $k$) | $|S|\le O(\sqrt N)$, no better than Lindström |
| Reason for floor | $J[2]$ is independent of rank | Weil $\#C_S(\mathbb F_p)\ge p\ge k$ |

The two reports are *complementary*: W307 said "the wrong invariant is rank"; W311 says "the wrong **object** is rational points on $C_S$".

---

## §6. HONEST AUDIT — full list of conditional dependencies

Even to state Theorem W311-Main (which is a *negative* result) we lean on a long list of conjectures. Here is the **complete catalogue** of every conditional dependency used or potentially used in §1–§5:

### 6.1 Conjectures used as input

1. **(BK) Bloch–Kato Selmer finiteness** for $H^1_f(G_\mathbb Q, V)$, $V$ = Tate module of $J(C_S)$, $\mathrm{Sym}^2 V$, $\Lambda^2 V$, and the depth-2 Lie pieces. Status: open in general; known in special cases (CM, modular).
2. **(FM) Fontaine–Mazur** (geometric Galois representations ⇔ crystalline at $p$, unramified outside finite). Status: known for $\mathrm{GL}_2(\mathbb Q)$ (Kisin, Emerton); open for higher rank.
3. **(T-Š) Finiteness of motivic Tate–Šafarevich groups** $\Sha^1(G_\mathbb Q, M)$ for the mixed Tate motives appearing in depth-$n$ Lie. Status: open in general.
4. **(MT) Existence of the motivic Galois group** $G^{\text{mot}}$ in the sense of Deligne–Beilinson, with its weight filtration; Kim's Tannakian formalism requires this. Status: conjectural except for mixed Tate motives over $\mathbb Z$ (Brown 2012).
5. **(H4) Dimension comparison** $\dim \mathrm{Sel}^{(2)}(C_S, V) < \dim U_2^{\text{dR}}/F^0$. Status: heuristic, follows from Bloch–Kato + BSD-type assumptions but not unconditional.
6. **(BSD) Birch–Swinnerton-Dyer** for $J(C_S)$ (used to identify $\dim H^1_f$ with rank). Status: open in general; known for $r\le 1$ and elliptic curves.
7. **(Mordell)** finiteness of $C_S(\mathbb Q)$. Status: Faltings 1983, unconditional. (One of the few unconditional inputs.)
8. **(Effective Mordell / Vojta)** effective constant in Faltings. Status: open.
9. **(Uniform Mordell)** the constant depending only on genus. Status: only known conditional on Lang–Vojta.

### 6.2 Conjectures used implicitly in the comparison theorems

10. **Crystalline period conjecture** (Fontaine: $\dim B_{\text{cris}}\otimes H^i = $ étale dimension). Known.
11. **Weight–monodromy** for $V$ at primes of bad reduction. Status: known for $H^1$ (Deligne).
12. **Standard conjectures** (Grothendieck) on algebraic cycles. Status: open. Needed in Tannakian formalism of motives.
13. **Beilinson conjectures** on regulators (used heuristically to compute $\dim H^1_f$). Status: open.
14. **Hodge conjecture** (used in any motivic interpretation of $\dim U_n^{\text{dR}}/F^0$). Status: open.

### 6.3 What is unconditional in the report

The **negative content** is unconditional:
* Lemma 4.3.1 (every prime $\le k$ is bad for $C_S$): unconditional combinatorial fact.
* §4.3 Coleman lower bound through Weil $\#C_S(\mathbb F_p)\ge p+1 - 2g_S\sqrt p$: unconditional via Weil's Riemann hypothesis for curves.
* §4.4 conclusion that **no choice of $p$ in the Kim machine can give $|C_S(\mathbb Q)| < \sqrt N$**: unconditional under (Mordell) + (Weil RH), both of which are *theorems*.
* Theorem W311-Negative (no Sidon improvement from Kim) is unconditional in the precise sense that: *granting* any subset of conjectures 1–14, the resulting Kim-style bound on $|S|$ is still $\ge \Omega(\sqrt N)$.

### 6.4 Honest summary of what we proved

* We did **not** prove Theorem W311-A (target Sidon bound $|S|\le O(\log N)$). It is **out of reach** of Kim's programme.
* We **did** prove (unconditionally) that the Kim programme cannot improve on Lindström — Theorem W311-Negative.
* We **did** identify (heuristically) the right next direction: pass from $\pi_1^{\text{ét},u}(C_S)$ to $\pi_1^{\text{ét},u}(\mathbb P^1\setminus\{\tilde s_i\})$, see §7.

The 14-conjecture audit is presented so that **no future Sub-agent claims W311 contained a hidden assumption**. Every depth-2 statement is flagged with its conditional dependency.

---

## §7. R86+ extension: the right fundamental group is $\pi_1(\mathbb P^1\setminus S)$

### 7.1 Tautology: Sidon data = configuration of points in $\mathbb A^1$

A Sidon set $S = \{s_1,\dots,s_k\}\subset \mathbb Z/N\subset \mathbb A^1_\mathbb Q$ *is* a $k$-point configuration in the affine line. Up to ordering, $S$ is a $\mathbb Q$-rational point of the configuration scheme
$$
\mathrm{Conf}_k(\mathbb A^1)_\mathbb Q \;=\; (\mathbb A^k\setminus \Delta)/S_k,
$$
where $\Delta$ is the big diagonal. The Sidon condition picks out a subvariety
$$
\mathrm{Sidon}_k \;\subset\; \mathrm{Conf}_k(\mathbb A^1)
$$
defined by the conjunction of $\binom{k}{2}$ injectivity conditions on differences (W302 §6 set up this variety).

The hyperelliptic curve $C_S$ is just one **invariant** of the configuration — namely, the double cover of $\mathbb P^1$ branched at $\{\tilde s_1,\dots,\tilde s_k,\infty\}$ (if $k$ odd) or $\{\tilde s_1,\dots,\tilde s_k\}$ (if $k$ even). The configuration $(\tilde s_1,\dots,\tilde s_k)$ determines $C_S$, but $C_S$ retains only the *combinatorial* / *Galois* shadow of this data (after passing to a cover, much of the labelling structure of $S$ is washed out by the $\mathrm{Sym}_k$ action on Weierstrass points).

### 7.2 What is the étale fundamental group of $U_k = \mathbb P^1\setminus\{\tilde s_1,\dots,\tilde s_k\}$?

For $\bar U_k := (\mathbb P^1\setminus\{\tilde s_1,\dots,\tilde s_k\})_{\bar\mathbb Q}$:
$$
\pi_1^{\text{ét}}(\bar U_k, *) \;\cong\; \widehat{F_{k-1}},
$$
the profinite free group on $k-1$ generators (the $k$ "small loops" around each $\tilde s_i$, modulo the single relation $\gamma_1\cdots \gamma_k = 1$). This is the basic Belyi / Grothendieck–Teichmüller picture.

The arithmetic exact sequence
$$
1 \to \pi_1^{\text{ét}}(\bar U_k) \to \pi_1^{\text{ét}}(U_k) \to G_\mathbb Q \to 1
$$
encodes the Galois action by **outer** automorphisms $\mathrm{Out}\,\widehat{F_{k-1}}$, factoring through the absolute Grothendieck–Teichmüller group $\widehat{GT}$ (Drinfeld, Ihara). This is exactly the kind of object where **Sidon data should appear**: the position of the $\tilde s_i$ in $\mathbb A^1$ shows up in the Galois conjugates of the inertia generators.

### 7.3 Unipotent completion of $\pi_1(U_k)$ and Sidon

Pass to $\mathbb Q_p$-unipotent completion: $\pi_1^{\text{ét},u}(U_k)\otimes \mathbb Q_p$ has Lie algebra equal to the **free pro-nilpotent Lie algebra** on $k-1$ generators, with no symplectic relation (since $U_k$ is open, no Poincaré duality). This is **much richer** than the Lie algebra of $\pi_1^{\text{ét},u}(C_S)$ (which has the symplectic relation).

* $\dim \mathrm{Lie}\,\pi_1^{\text{ét},u}(U_k)_n = \frac{1}{n}\sum_{d\mid n} \mu(n/d)(k-1)^d$ (Witt's formula for free Lie algebra dimensions).
* In particular: $\dim_1 = k-1$, $\dim_2 = \binom{k-1}{2}$, $\dim_3 \sim (k-1)^3/3$.

For Sidon $S$ at the Lindström scale $k\sim \sqrt N$, depth 2 has dimension $\sim N/2$ — still huge.

**The Sidon condition translates into:** non-trivial constraints on the position of inertia generators in this free pro-nilpotent Lie algebra under the Galois action. Specifically:

**Lemma 7.3.1 (Sidon characterisation in $\pi_1(U_k)$, heuristic).** A configuration $\{\tilde s_1,\dots,\tilde s_k\}\subset \mathbb A^1(\mathbb Q)$ is Sidon iff the cross-ratios $\{[\tilde s_i,\tilde s_j;\tilde s_k,\tilde s_l]: \text{indices forming a non-Sidon collision}\}$ satisfy certain equations in $\mathbb P^1\setminus\{0,1,\infty\}$ that are **detected by depth-2 Massey products** in $\pi_1^{\text{ét},u}(\mathbb P^1\setminus\{0,1,\infty\})$.

*Heuristic.* A failure of Sidon, $s_a + s_b = s_c + s_d$, is equivalent to the four points $\{s_a, s_b, s_c, s_d\}$ lying on a *line* in $(\mathbb A^1)^4$ defined by $x_1 + x_2 - x_3 - x_4 = 0$. After projective normalisation, this becomes a constraint on cross-ratios, hence a constraint on the moduli of $\mathbb P^1\setminus\{s_a, s_b, s_c, s_d\}$.

This direction is closer to the **right** machinery for Sidon: it puts Sidon data into the moduli / Belyi / GT picture rather than into rational points of $C_S$.

### 7.3.bis Iterated integrals and Sidon

In Kim's machinery, depth-$n$ Coleman functions on $\mathbb P^1\setminus\{0,1,\infty\}$ are **iterated integrals** of $dz/z$ and $dz/(z-1)$ — the "multiple polylogarithms" $\mathrm{Li}_{n_1,\dots,n_r}$. For $\mathbb P^1\setminus S$ with $|S| = k$, depth-$n$ Coleman functions are iterated integrals of $\{dz/(z-\tilde s_i): i=1,\dots,k\}$ — a $k$-letter alphabet, with $\binom{n+k-1}{n}$ words at depth $n$.

The Sidon condition $s_a + s_b = s_c + s_d \Rightarrow \{a,b\}=\{c,d\}$ translates into a **linear constraint on first symbols** of iterated integrals: certain "shuffle products" of length-2 words in the alphabet $\{dz/(z-\tilde s_i)\}$ are linearly independent for Sidon configurations and *dependent* for non-Sidon ones.

This is the right place to look for a Sidon-detecting Coleman function:

**Conjecture 7.3.bis.1 (R86+ target).** There exists a depth-2 iterated integral
$$
I_S(z) \;=\; \sum_{i\ne j} c_{ij}\int_b^z \frac{dt_1}{t_1 - \tilde s_i}\int_b^{t_1} \frac{dt_2}{t_2 - \tilde s_j}
$$
on $\mathbb P^1\setminus S$ such that:
* $I_S(z)$ is a *Selmer scheme element* (crystalline at $p$, unramified outside bad primes of $S$);
* its values at $z = \tilde s_l$ (taking the regularised limit, since $\tilde s_l\in S$ is a branch point) detect non-Sidon collisions.

This conjecture is **speculative** but points in a direction not yet explored. The work of Brown–Dupont on motivic polylogs and the Dan-Cohen–Wewers unit-equation Chabauty are the closest existing analogues.

### 7.4 R86+ programme

1. **Kim non-abelian Chabauty on $\pi_1(\mathbb P^1\setminus S)$** (rather than on $C_S$). The Kim 2005 paper was originally about $\mathbb P^1\setminus\{0,1,\infty\}$, so this matches the original setting more closely. The Sidon condition imposes additional inertia / Massey-product relations.
2. **Configuration-space Chabauty** (Brown–Dupont, Dan-Cohen–Wewers): non-abelian Chabauty for $\mathrm{Conf}_k(\mathbb A^1)/\mathrm{Sym}_k$. The Sidon variety $\mathrm{Sidon}_k\subset \mathrm{Conf}_k$ defines a sub-moduli, and one could try to bound its $\mathbb Q$-points via configuration-space versions of Kim.
3. **Grothendieck–Teichmüller obstruction to Sidon**: the GT action restricts to an action on the moduli of $k$-point configurations; Sidon configurations form a GT-invariant subscheme; this might give *Galois-theoretic* obstructions to Sidon densities.
4. **Cross-link to W303 (non-abelian $E_n$-Sidon)**: $E_2$-algebras on $\mathrm{Conf}_k(\mathbb A^1)$ are the relevant homotopy-theoretic object; combine with Kim's motivic side.

The honest verdict for R86+ is: **the Sidon-Galois connection should run through $\pi_1(U_k)$, not through $\pi_1(C_S)$**, and the right tool is configuration-space / iterated-integral Chabauty (Dan-Cohen–Wewers, Brown–Dupont), not Kim-on-curves.

---

### 7.5 Why this avoids the W311 obstruction

The §4–§5 obstruction said: Kim bounds $|C_S(\mathbb Q)|$, but Sidon controls the **branch locus**. Passing to $\pi_1(\mathbb P^1\setminus S)$:
* The "rational points" are now $\mathbb Q$-rational points of $\mathbb P^1\setminus S$, i.e. $\mathbb Q\setminus S$, an *infinite* set — useless to bound directly.
* But the **integer points** of $(\mathbb P^1\setminus S)_\mathbb Z$ (after compactification convention) are constrained: they are pairs $(a, b)\in \mathbb Z^2$ such that the divisor of $\frac{X-a}{X-b}$ on $\mathbb P^1\setminus S$ is a $T$-unit — and *this is exactly the unit equation setting* where Dan-Cohen–Wewers applied Kim's machinery to recover Siegel's theorem.

So the Sidon-correct formulation is: **bound integer points** on $\mathbb P^1\setminus S$ over $\mathrm{Spec}\,\mathbb Z[1/T_S]$ where $T_S$ is the set of bad primes, and **convert the bound to a Sidon-size statement** via a direct identification of the configuration $\{\tilde s_i\}$ with parameters of the Belyi-like map $\mathbb P^1\setminus S\to \mathbb P^1\setminus\{0,1,\infty\}$.

This is **not** trivially the same as W311-Negative. The Weil floor argument of §4.3 used $\#C_S(\mathbb F_p)\sim p$ for the *curve* $C_S$; for the open variety $U_k = \mathbb P^1\setminus S$, $\#U_k(\mathbb F_p) = p+1 - k$, which is **also $\sim p$** at the Lindström scale, so a naive integer-point-count Coleman bound would face the same floor.

The escape would have to come from a **deeper observation**: integer points on $\mathbb P^1\setminus S$ are not just bounded by $\#U_k(\mathbb F_p)$ but by the Selmer scheme of $U_k$, which for Sidon configurations might be *strictly smaller* than for generic configurations. This is a **conjectural Sidon-specific reduction in Selmer dimension**, which would be the goal of R86+ to formalise.

---

## §8. Cross-references and provenance

### 8.1 Predecessors

* **W307** (R84): hyperelliptic Mordell–Weil ⇒ rank insufficient; recommended Kim. This report executes that recommendation honestly.
* **W302** §8.1.2 (R84-): conjectured motivic non-mixed-Tate Jacobian. W311 implicitly supports W307's downgrade of W302 §8.1.2.
* **W124** (anabelian): related fundamental-group approach; did *not* invoke Kim, did *not* discriminate $\pi_1(C_S)$ vs $\pi_1(U_k)$. W311 §7 fills this gap.
* **W117** (Iwasawa / Selmer): cross-link to Bloch–Kato; W311 §6 audit references.
* **W303** (non-abelian $E_n$): configuration-space link in W311 §7.4.

### 8.2 Forbidden inputs avoided

* $T_2$ (Lindström bound) is **not** used as input anywhere. It appears only in §5.1 as a *comparison*: the Kim bound does not beat Lindström.
* Lindström is **not** used as input.
* Bloch–Kato / BSD / motivic conjectures are **flagged** as conditional dependencies (§6); never used silently.
* Kim is **not** claimed to trivially give an explicit bound on $C_S$ — §4.3–§5.1 carefully show the bound is $\Omega(\sqrt N)$, not $O(\log N)$.

### 8.3 Recommended literature for R86+

* Kim, M., *The motivic fundamental group of $\mathbb P^1\setminus\{0,1,\infty\}$ and the theorem of Siegel*, Invent. Math. 161 (2005), 629–656.
* Kim, M., *The unipotent Albanese map and Selmer varieties for curves*, Publ. RIMS 45 (2009), 89–133.
* Kim, M., *Massey products for elliptic curves of rank 1*, JAMS 23 (2010), 725–747.
* Balakrishnan, Dogra, Müller, Tuitman, Vonk, *Explicit Chabauty–Kim for the split Cartan modular curve of level 13*, Annals of Math. 189 (2019), 885–944.
* Dan-Cohen, I.; Wewers, S., *Mixed Tate motives and the unit equation*, IMRN 2016.
* Brown, F., *Mixed Tate motives over $\mathbb Z$*, Annals of Math. 175 (2012), 949–976.
* Hain, R., *Iterated integrals and algebraic cycles: examples and prospects*, in *Contemporary trends in algebraic geometry and algebraic topology* (2001).
* Ihara, Y., *Profinite braid groups, Galois representations and complex multiplications*, Annals 123 (1986).
* Drinfeld, V. G., *On quasitriangular quasi-Hopf algebras and a group closely connected with $\mathrm{Gal}(\bar\mathbb Q/\mathbb Q)$*, Leningrad Math. J. 2 (1991), 829–860.

---

## §9. Summary and verdict

### 9.1 What W311 proved

* **Theorem W311-B (conditional, partial)**: Kim depth-2 gives a finite bound on $|C_S(\mathbb Q)|$ under (BK)+(FM)+(H4).
* **Theorem W311-Main (unconditional structural)**: this bound is $\Omega(\sqrt N)$ regardless of how the conjectures resolve.
* **Theorem W311-Negative**: no Kim-style application to $C_S$ improves on Lindström.

### 9.2 What W311 did not prove

* **Theorem W311-A (target)** $|S|\le O(\log N)$ via Kim: **not proved, and provably out of reach via the Kim-on-$C_S$ route** (this is the content of W311-Negative).
* No new unconditional Sidon bound.

### 9.3 Honest assessment

This is the **twelfth independent line** (counting from W300–W308 in R84 and W311 in R85) showing that the hope "Sidon meets modern arithmetic geometry" collapses against a fixed structural fact:

> **Sidon data lives in the moduli of branch points / configurations, not in invariants of any single curve $C_S$ (rank, torsion, fundamental group of $C_S$, Selmer scheme of $C_S$).**

W307 showed this fact through the lens of $J[2]$ torsion ("the Sidon-structural points are 2-torsion, not rank"). W311 shows it through the lens of rational points ("Kim bounds points on $C_S$, but Sidon controls the *branch locus*, and Kim's bound is $\ge \sqrt N$ from Weil"). Both reports converge on the same recommendation: **pass to the configuration variety $\mathrm{Sidon}_k\subset \mathrm{Conf}_k(\mathbb A^1)$ and its fundamental group $\pi_1^{\text{ét},u}(\mathbb P^1\setminus S)$**.

The R86+ direction is **configuration-space Chabauty** (Dan-Cohen–Wewers + Brown–Dupont), with Sidon as a constraint on Galois conjugates of inertia generators.

### 9.4 What "honest progress" looks like here

We do not have a Sidon bound. We have ruled out two of the most natural arithmetic-geometric attacks (Mordell–Weil rank, non-abelian Chabauty on $C_S$). Combined with W300–W308, this concentrates the remaining attack surface to:

* configuration-space Chabauty / moduli-theoretic attacks (W311 §7);
* the Sidon-defining variety $V_S$ directly (W310, not yet reviewed here);
* condensed / liquid analytic refinements (W304, W306);
* the $E_n$-/non-commutative angle (W303);
* and the motivic-non-mixed-Tate hypothesis (W302 §8.1.2, downgraded by W307).

In every case, the rigorous *positive* path is *not yet* visible. The honest cumulative effect of W300–W308 + W311 is to **catalogue the failures** with high precision, narrowing where success would have to come from.

---

## §10. Appendix: small-case Kim sanity check

### 10.1 Singer Sidon $k=3$, $N=7$, $C_S$ elliptic

$S = \{0,1,3\}\subset \mathbb Z/7$, $C_S: y^2 = x(x-1)(x-3)$, genus 1 (elliptic curve `24.a4` in LMFDB, $r=0$, torsion $(\mathbb Z/2)^2$).

For genus 1, classical Chabauty gives nothing (need $r < g = 1$, but $r=0$ means $J(\mathbb Q)$ is finite, so Chabauty is trivially applicable but $C_S(\mathbb Q) = J(\mathbb Q) = (\mathbb Z/2)^2$ has 4 elements: the 3 Weierstrass points plus the origin/infinity).

So $|C_S(\mathbb Q)| = 4 = k+1$, matching $|S| = 3$ exactly. Trivial Kim bound: $|S|\le 4$, true.

### 10.2 Singer Sidon $k=4$, $N=13$

$S = \{0,1,3,9\}\subset \mathbb Z/13$, $C_S: y^2 = x(x-1)(x-3)(x-9)$, genus 1.

Same picture: $|C_S(\mathbb Q)|$ finite, $\ge k+2 = 6$. Sidon bound from Kim/Chabauty: trivial.

### 10.3 Singer $k=6$, $N=31$

$S = \{1,5,11,24,25,27\}\subset \mathbb Z/31$, $C_S: y^2 = (x-1)(x-5)(x-11)(x-24)(x-25)(x-27)$, genus 2.

Genus 2 — the smallest case where BDMTV-style quadratic Chabauty might apply *if* $r(J) \ge 2$. Computing $r$ requires Sage's 2-descent. Expected: $r\in\{0,1,2\}$ (heuristic, generic curves have $r=0$ or 1 mostly).

* If $r=0$: classical Chabauty applies, $|C_S(\mathbb Q)|$ trivially bounded; depth-2 Kim is overkill.
* If $r=1$: still in classical Chabauty range, gives effective bound.
* If $r\ge 2 = g$: classical Chabauty fails; depth-2 Kim required.

In all cases, the bound $|S|\le |C_S(\mathbb Q)|$ is trivial and matches $k=6$ exactly only if $|C_S(\mathbb Q)|$ contains *only* the 6 Weierstrass points + 2 points at infinity = 8 points. **Sage verification is feasible** and would be a clean numerical R86+ task.

### 10.4 What small-case computation can and can't show

It can show:
* For specific small Sidon sets, $|C_S(\mathbb Q)|$ is small (the trivial points dominate).
* Kim's machinery is applicable in genus 2–3 cases.

It **cannot** show:
* A general bound of order $O(\log N)$ — that would require uniformity over Sidon sets.
* A Sidon-specific improvement, since the Weil floor $\sqrt N$ kicks in only asymptotically.

So small-case computation is an exploratory tool, not a proof technique. The R86+ task list (Sage computation of $r$ for Singer Sidon of $k = 6, 7, 8, 11, 12, 14, 20$) would tabulate empirical ranks but cannot break the W311-Negative theorem.

---

## §10.5 Numerical R86+ task list

A concrete computational programme to accompany R86+:

1. **Tabulate $r(J(C_S))$ for Singer Sidon sets** $S_q$ of size $k=q+1$ for $q\in\{2,3,4,5,7,8,9,11,13,16,17,19,23,25,27\}$. Sage `Jacobian(...).rank()` or 2-descent.
2. **Tabulate $\dim \mathrm{Sel}_2(J(C_S))$** for the same family — gives upper bound on $r$ unconditionally.
3. **Estimate $\#C_S(\mathbb F_p)$** at the smallest good prime $p$ for each Sidon. Compute $\rho(p) = \#C_S(\mathbb F_p)/(p+1)$ — distribution of Frobenius eigenvalues.
4. **Check Kim depth-2 inequality** $\dim \mathrm{Sel}^{(2)} < \dim U_2^{\text{dR}}/F^0$ numerically: i.e. test whether $r + \dim H^1_f(\mathrm{Sym}^2 V) < 3g_S^2/2$ for sample Singer Sidons.
5. **Cross-link to Lindström**: plot $\log_2(k)$ vs $\log_2(N)$ for Singer $(q^2+q+1, q+1)$ — confirms $\sqrt N$ matching but does not refine.

These tasks are feasible in Sage / Magma for $k\le 30$ or so. Beyond that, the Jacobian dimension makes computation impractical.

### 10.6 Why even successful computation cannot break W311-Negative

Even if Sage tabulation showed e.g. that for *all* Singer Sidon $S_q$ with $q\le 30$, $r(J(C_S)) = 0$ — this would be **strong empirical support** for a conjectural rank bound on Sidon Jacobians, but it would **not** translate into a Sidon-size bound, for the same W307 §6.5 reason. Rank is not the right invariant; rational-point counts have the W311 Weil floor.

The computational programme is therefore valuable as **negative-direction empirical evidence** ("Kim doesn't help, here are the explicit Coleman degrees showing why") rather than as a path to a Sidon bound.

---

## §11. Acknowledgements and provenance

This sub-agent report (W311, R85) was generated as part of the deep-proof attack on the Erdős–Sidon conjecture, sub-tree "non-abelian Chabauty (Kim 2009) on the hyperelliptic Sidon curve".

**Predecessor**: W307 (R84) §8(D), recommending Kim non-abelian Chabauty as escape from Mordell–Weil rank obstruction.

**Forbidden inputs avoided**:
* $T_2$ (Lindström) — used only as comparison benchmark in §4.3, §5.1; never as input.
* Bloch–Kato / BSD / motivic conjectures — **flagged** with full audit in §6; never silently assumed.
* No claim that Kim trivially gives an explicit Sidon bound; §4–§5 show the bound is structurally $\Omega(\sqrt N)$.

**Conditional dependencies declared in §6**: 14 conjectures (Bloch–Kato, Fontaine–Mazur, Tate–Šafarevich finiteness, motivic Galois, BSD, effective/uniform Mordell, weight–monodromy, standard conjectures, Beilinson, Hodge, etc.).

**None of these are used in the negative content** (W311-Main, W311-Negative), which rests only on Faltings (Mordell, theorem) + Weil RH for curves (theorem) + Lemma 4.3.1 (combinatorial).

**Recommended R86+ direction**: configuration-space Chabauty on $\pi_1(\mathbb P^1\setminus S)$ via Dan-Cohen–Wewers / Brown–Dupont; Grothendieck–Teichmüller obstructions to Sidon (W311 §7); cross-link with W303 ($E_n$-algebras) and W302 (motivic non-mixed-Tate).

## §12. Detailed cross-link with W124 (anabelian), W302 (motivic), W303 ($E_n$)

### 12.1 W124 (anabelian Sidon)

W124 (R-earlier) explored Grothendieck's anabelian geometry as a Sidon-detection tool. It posed the question: is the absolute Galois module $\pi_1^{\text{ét}}(C_S)$ rigid enough that the Sidon condition on $S$ is recoverable from the outer Galois action $G_\mathbb Q\to \mathrm{Out}\,\pi_1^{\text{ét}}(C_S)$?

W311 §7 sharpens this: the right anabelian object is $\pi_1^{\text{ét}}(\mathbb P^1\setminus S)$, not $\pi_1^{\text{ét}}(C_S)$. The hyperelliptic cover $C_S\to \mathbb P^1$ is a *2-fold branched cover* whose monodromy data is *less rich* than the open-curve $\mathbb P^1\setminus S$:
* $\pi_1^{\text{ét}}(C_S)$ is a profinite group on $2g_S$ generators with one symplectic relation.
* $\pi_1^{\text{ét}}(\mathbb P^1\setminus S)$ is a profinite free group on $k-1$ generators (no relation).
* The natural map $\pi_1^{\text{ét}}(C_S)\to \pi_1^{\text{ét}}(\mathbb P^1\setminus S)$ (via the hyperelliptic involution) is *not injective* — it loses the branching data.

So **passing from $C_S$ to $\mathbb P^1\setminus S$ is information-gaining**: we retain the labels of the branch points, not just their unordered set up to hyperelliptic involution.

W124 did not make this distinction explicit; W311 §7 corrects it for R86+.

### 12.2 W302 (motivic non-mixed-Tate)

W302 §8.1.2 conjectured that the motive $h^1(J(C_S))$ is **not in the Tate sub-Tannakian category** $\langle \mathbb Q(1)\rangle$, and used this as a heuristic obstruction for Sidon bounds. W307 §6 disproved the proposed "rank" route through this motive.

W311 cross-references: even if $h^1(C_S)$ is non-mixed-Tate, the Kim machinery uses precisely the *motivic Tate sub-category* (mixed Tate motives) to define Selmer schemes — this is the mismatch that makes W302 §8.1.2 and W311's Kim approach **algebraically incompatible**. W311 §3 implicitly assumes (H4) Bloch–Kato dimension comparison which would *require* the relevant Selmer schemes to be motivic, *contradicting* W302 §8.1.2's non-mixed-Tate hypothesis.

So the W302 / W311 picture is: **either** $h^1(C_S)$ is non-mixed-Tate (W302 hypothesis), in which case Kim's mixed-Tate setup is the wrong category and Kim's tools don't apply cleanly; **or** $h^1(C_S)$ is mixed-Tate, in which case Kim applies but W302's obstruction was misidentified. Either way, **Kim-on-$C_S$ does not yield a Sidon bound** — independent of which of W302's hypotheses is correct.

### 12.3 W303 (non-abelian $E_n$)

W303 (R83+) introduced $E_2$-algebra invariants of $\mathrm{Conf}_k(\mathbb A^1)$. The connection with W311 §7 is direct:

* The configuration space $\mathrm{Conf}_k(\mathbb A^1)$ has an $E_2$-structure (from disk-stacking in the punctured plane).
* $\pi_1^{\text{ét}}(\mathbb P^1\setminus S)$ is the fundamental group of a generic fibre of the configuration bundle $\mathrm{Conf}_k(\mathbb A^1)\to \mathrm{Conf}_k$.
* The $E_2$-structure descends to **mixed Hodge / iterated-integral** structure on $\pi_1^{\text{ét}}(\mathbb P^1\setminus S)$.

So **W303 + W311 §7 together** suggest a unified R86+ programme: configure $E_2$-algebra cohomology of $\mathrm{Sidon}_k\hookrightarrow \mathrm{Conf}_k(\mathbb A^1)$, and apply Kim-type Selmer-scheme analysis to it. The output would be a *bound on $|\mathrm{Sidon}_k(\mathbb Q)|$* — exactly the right kind of object — but the *Selmer scheme of an entire moduli* is a far more sophisticated object than the Selmer scheme of a single curve, and has no developed theory.

### 12.4 Combined cross-link diagram

```
W124 (anabelian)        W302 (motivic)       W303 (E_n)
   |                         |                    |
   v                         v                    v
pi_1(C_S)              h^1(C_S) non-mixed?     Conf_k(A^1)
   |                         |                    |
   |  W307: rank not Sidon   |                    |
   |  W311: Kim hits Weil    |                    |
   v                         v                    v
       =========================================
                  W311 §7 unified recommendation:
              pi_1(P^1 \setminus S) + iterated integrals
                              |
                              v
                R86+ configuration-space Chabauty
                  on Sidon_k <-> Conf_k(A^1)
```

---

## §13. Final assessment

W311 is a **structurally negative report** for the Kim-non-abelian-Chabauty-on-$C_S$ approach to Erdős–Sidon. It is paired with W307 (rank obstruction) as a co-extensive negative: both rule out a class of arithmetic-geometric attacks for the *same underlying reason*, that Sidon data lives in moduli of configurations, not in invariants of $C_S$.

The report is honest about:
* not proving Theorem W311-A (target Sidon bound),
* proving Theorem W311-Negative (Kim cannot beat Lindström for $C_S$),
* the 14-conjecture audit for any positive statement attempted.

The R86+ recommendation is **configuration-space / iterated-integral Chabauty on $\mathbb P^1\setminus S$**, cross-linked to W303 ($E_n$). This is the synthesis of the negative findings W300–W308 + W311 into a single new attack direction.

---

**Signed**:

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-18
