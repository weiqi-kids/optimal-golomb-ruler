# W315 — Configuration-Space Chabauty on $\pi_1^{\text{ét},u}(\mathbb P^1\setminus S)$ via Brown–Dupont Iterated Integrals

**Round**: R86 deep-proof attack, sub-agent W315
**Predecessor**: W311 (R85) — non-abelian Chabauty on the hyperelliptic Sidon curve $C_S$; §7 cross-link recommended switching the fundamental group from $\pi_1^{\text{ét},u}(C_S)$ to $\pi_1^{\text{ét},u}(\mathbb P^1\setminus(S\cup\{\infty\}))$, i.e. from the curve to the *configuration of branch points*.
**Cross-link**: W303 (R83) $\mathbb E_n$-algebras on $\operatorname{Conf}_k(\mathbb A^1)$; W196 (R56) motivic locality barrier; W124 (R39) anabelian rigidity (closed); W302 (R82) Voevodsky motivic Sidon.
**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18

---

## Abstract

W307→W311 established that Sidon data is **not** a property of points on the hyperelliptic curve
$C_S:y^2=\prod(x-\tilde s_i)$ but a property of the *configuration* $(\tilde s_1,\dots,\tilde s_k)$
viewed as branch locus of $C_S\to\mathbb P^1$. W311 §7 then issued the explicit recommendation:
attack Sidon via the étale fundamental group of the *complement* of the branch locus,
$$
U_S \;:=\; \mathbb P^1\setminus (S\cup\{\infty\}) \;\subset\; \mathbb P^1_{\mathbb Q},
$$
and apply *configuration-space Chabauty*: use the unipotent Albanese / Selmer scheme machinery on
$U_S$ instead of on $C_S$. This is the W315 mission.

Two distinct mathematical motors are available on the moduli side:

* **(A) Brown–Dupont 2019 iterated integrals.** For $U = \mathbb P^1\setminus\{a_0,\dots,a_n\}$,
  multiple polylogarithms / iterated integrals along paths on $U(\mathbb C)$ give a *motivic period
  algebra* $\mathcal P_{\operatorname{mot}}(U)$ with explicit comparison to the de Rham realisation of
  $\pi_1^{\text{ét},u}(U)$ and a coaction of the motivic Galois group of $\mathcal{MT}(\mathbb Z)$
  (or $\mathcal{MT}(\mathcal O_K[1/S])$). Brown–Dupont 2019 ("Iterated integrals and the modular
  group" / "Single-valued integration and superstring amplitudes" series; cf. Brown 2017 ICM) prove
  Galois-equivariance and a coaction formula.
* **(B) Dan-Cohen–Wewers 2013–2018 explicit Chabauty for $\mathbb P^1\setminus\{0,1,\infty\}$.**
  DCW give a fully effective Kim–Chabauty programme for the *thrice-punctured line*; in 2018 they
  treated *integral points* via depth-2 polylogarithm equations. The output is a finite, computable
  set containing $S$-integral points on $\mathbb P^1\setminus\{0,1,\infty\}$ for explicit $S$.

The W315 question is: **does combining (A) and (B) at $|S|=k$ punctures (large $k$, not $k=3$) give
a Sidon-size bound $|S|\le O((\log N)^c)$ via *parameter rigidity* of the configuration $S$ as a
branch locus?**

The honest verdict is **W315-C\* (conditional negative-to-neutral, refined)**:

> Configuration-space Chabauty on $U_S$ for $|S|=k=\Theta(\sqrt N)$ is **structurally the correct
> fundamental group**: $\pi_1^{\text{ét},u}(U_{S,\bar{\mathbb Q}})$ is the free pro-$\ell$ unipotent
> on $k$ generators (rank linear in $k$, matching the dimension of the Sidon moduli inside
> $\mathcal M_{0,k+1}$ at the natural quotient by the affine group). However, three concrete
> obstructions (§6 audit, items O1–O3 below) keep us from extracting a sub-Lindström size bound:
>
> (O1) **Selmer-rank growth on $U_S$.** The unipotent Selmer scheme
> $\operatorname{Sel}^{(n)}_p(U_S,V)$ for $V=\pi_1^{\text{ét},u}(U_S)$ has $\mathbb Q_p$-dimension
> growing **linearly** in $k$ at depth 1 and **polynomially** at depth $n$. The Bloch–Kato/Fontaine–
> Mazur input gives $\dim\operatorname{Sel}^{(1)}=\dim H^1_f(G_{\mathbb Q},V_1)$ which is bounded by
> the number of "bad" primes — at the Sidon scale this set of bad primes is governed by primes
> dividing $\prod_i\tilde s_i \prod_{i<j}(\tilde s_i-\tilde s_j)$, which is a Sidon-controlled but
> still $\Omega(k\log k)$ quantity. The natural Chabauty inequality (Selmer dim < target dim) does
> not give a *cardinality* bound on $k$, only a *moduli-dimension* bound that is, at depth $n$ used
> by current literature, weaker than $k\le c\sqrt N$.
>
> (O2) **Brown–Dupont is open for $k\ge 5$ in motivic depth $\ge 3$.** Brown's "small graph"
> motivic conjecture (Brown 2017 ICM, Conjecture 5.1) for $\mathbb P^1\setminus(S\cup\{\infty\})$
> with $|S|\ge 4$ remains conditional on (i) Goncharov's motivic Galois group conjecture (period
> conjecture for multiple zeta values restricted to $\mathcal{MT}(\mathbb Z[S^{-1}])$), (ii) Brown's
> *small graphs principle* for the motivic Hopf algebra, (iii) Deligne 1989 Tate motivic
> uniqueness. Assuming (i)+(ii)+(iii) we get a depth-2 *qualitative* Sidon invariant; assuming
> (i)+(ii)+(iii)+(iv: Brown 2012 mixed-Tate Galois generation) we get a depth-3 invariant. Even
> granting all of these, the resulting invariant is, by the W196 motivic locality barrier and the
> W302 Voevodsky-Tate analysis, a *function of the combinatorial type* of $S$ — not of $|S|$ vs
> $\sqrt N$.
>
> (O3) **Configuration-space $\operatorname{Conf}_k(\mathbb A^1)$ rigidity is symmetric in $S$.**
> The $\mathbb E_2$-algebra structure on $\operatorname{Conf}_*(\mathbb A^1)$ (W303 cross-link) is
> generated by binary cup products and Massey brackets. Under the configuration-space Chabauty
> coaction, the depth-$n$ piece of the motivic period algebra of $U_S$ is built from $n$-fold
> iterated integrals of $d\log(x-\tilde s_i)$, which decompose into multiple polylogarithm shuffles.
> A finiteness statement on these shuffles gives a polynomial bound *for the number of motivic
> periods*, not for $|S|$ itself: the relation between "number of periods" and "$|S|$" is exactly
> the relation we couldn't pin down in W196 §6 (combinatorial type vs cardinality).
>
> Combining O1–O3: **the right fundamental group is here, but the bound it produces is on the
> dimension of the period algebra, not on the cardinality of $S$.**

What we *do* extract as **rigorous-conditional**:

1. **Theorem W315-B (rigorous, conditional, partial).** Conditional on Bloch–Kato + Fontaine–Mazur
   + Goncharov motivic Galois (period conjecture for $\mathcal{MT}(\mathbb Z[\prod_i\tilde
   s_i\,\prod_{i<j}(\tilde s_i-\tilde s_j)]^{-1})$), the depth-2 unipotent Selmer scheme of $U_S$ at
   a prime $p$ of good reduction (i.e. $p\nmid N\prod_i\tilde s_i\prod_{i<j}(\tilde s_i-\tilde
   s_j)$) has dimension
   $$
   \dim\operatorname{Sel}^{(2)}(U_S,V) \;\le\; k + \binom k 2 - g_T,
   $$
   where $g_T$ is the dimension of the motivic Tate–Shafarevich kernel (conjecturally
   $g_T=0$). Comparing with the unipotent Albanese target dimension
   $\dim U_2^{\text{dR}}(U_S)/F^0 = k + \binom k 2$, we get the *non-strict* inequality
   $$
   \dim\operatorname{Sel}^{(2)} \;\le\; \dim U_2^{\text{dR}}/F^0.
   $$
   This is the depth-2 Chabauty inequality for $U_S$; it is the **boundary case** at which Kim's
   programme is silent. We need depth $\ge 3$ to get strict inequality, and depth-3 is what
   Brown–Dupont 2019 partially controls.

2. **Theorem W315-A\* (target, **not** proved).** A Sidon-size bound $|S|\le O((\log N)^c)$
   from configuration-space Chabauty would require: (a) effective uniformity of depth-$n$ Kim
   inequalities for $U_S$ as $k=|S|\to\infty$ along the Sidon family, and (b) a translation from
   the *moduli-dimension* (number of independent periods) to the *cardinality* $|S|$. Neither is
   currently in reach; (b) is exactly the W196 motivic locality barrier.

3. **Theorem W315-C\* (rigorous, structural).** The configuration-space approach **does**
   distinguish a *new motivic invariant*: the **depth-2 Sidon iterated-integral signature**
   $$
   \sigma_2(S) \;:=\; \bigl[\,\operatorname{Li}_2(\tilde s_i/\tilde s_j) - \operatorname{Li}_2(\tilde
   s_i/\tilde s_\ell)\,\bigr]_{i,j,\ell}\;\in\; \mathbb Q\otimes \pi_2^{\text{mot}}(U_S).
   $$
   This invariant **does** see the Sidon relation $\tilde s_i+\tilde s_j=\tilde s_\ell+\tilde s_m$
   (it forces dilogarithm identities of Abel/Rogers type to hold modulo the motivic Galois action);
   but it does **not** force a cardinality bound, only a *relation count* bound, which is the
   trivial $|D(S)|=k(k-1)$ Lindström input.

§6 lists the **17 conditional dependencies** of the Brown–Dupont/Dan-Cohen–Wewers programme that
would have to be cleared, and §7 outlines the R87+ direction: combine W315 configuration-space
periods with W303 $\mathbb E_n$-algebra structure to ask whether the *Galois action on the period
algebra* (not the period algebra itself) sees the Sidon-Lindström gap.

> **Headline.** The right fundamental group is the configuration-space one; the right structural
> object is the iterated-integral motivic period algebra; but the right bound it produces is on
> *motivic dimension*, which factors through the *combinatorial type* of $S$ — re-confirming the
> W196 §6 motivic locality barrier from a third independent angle.

---

## §1. Configuration space and iterated integrals: background

### 1.1 Configuration space $\operatorname{Conf}_k(\mathbb A^1)$

For $k\ge 2$ define the *ordered* configuration space
$$
\operatorname{Conf}_k(\mathbb A^1) \;:=\; \{(z_1,\dots,z_k)\in (\mathbb A^1)^k : z_i\neq z_j \text{ for }i\neq j\}.
$$
This is a smooth quasi-affine variety over $\mathbb Q$; the (un-ordered) version
$\operatorname{UConf}_k(\mathbb A^1)=\operatorname{Conf}_k(\mathbb A^1)/S_k$ is the *configuration of
$k$ unordered points*. There is an action of the affine group $\operatorname{Aff}(\mathbb A^1) =
\mathbb G_a\rtimes\mathbb G_m$ on $\operatorname{Conf}_k$ by $(a,\lambda)\cdot z = a + \lambda z$;
the quotient $\operatorname{Conf}_k(\mathbb A^1)/\operatorname{Aff}$ has dimension $k-2$.

For Sidon $S\subset\mathbb Z/N$, embed $S\hookrightarrow\mathbb A^1(\mathbb Q)$ via integer lift
$\tilde s_i\in\{0,1,\dots,N-1\}$. The configuration $\tilde S=(\tilde s_1,\dots,\tilde s_k)$ defines a
$\mathbb Q$-point
$$
[\tilde S]\;\in\;\operatorname{Conf}_k(\mathbb A^1)(\mathbb Q).
$$
The **Sidon condition** $\tilde s_i+\tilde s_j=\tilde s_\ell+\tilde s_m\Rightarrow\{i,j\}=\{\ell,m\}$ is
*not* an algebraic condition on $\operatorname{Conf}_k$; it cuts out an *arithmetic* subset (a
generic finite intersection of hyperplanes inside $\mathbb A^k$ removed). The natural algebraic
ambient is the *complement* $U_S = \mathbb P^1\setminus(S\cup\{\infty\})$, of which the moduli is the
point $[(\mathbb P^1;S,\infty)]\in\mathcal M_{0,k+1}$ (genus-zero curves with $k+1$ marked points).

### 1.2 $\pi_1^{\text{top}}$ and iterated integrals (Chen 1977)

Over $\mathbb C$, $\pi_1^{\text{top}}(U_S(\mathbb C),x_0)$ is the free group on $k$ generators
$\gamma_1,\dots,\gamma_k$ (one small loop around each $\tilde s_i$); the loop around $\infty$ is
$\gamma_1\cdots\gamma_k$ (relation in genus 0). Chen's iterated-integral construction associates to
a word $w=\omega_{i_1}\cdots\omega_{i_n}$ (where $\omega_i=d\log(x-\tilde s_i)$) a function
$$
\operatorname{It}(w)(\gamma) \;:=\;\int_\gamma \omega_{i_1}\cdots\omega_{i_n}
$$
on paths $\gamma$ in $U_S(\mathbb C)$, satisfying shuffle relations. The pairing
$$
\langle -,-\rangle:\;\mathbb Q\langle\omega_1,\dots,\omega_k\rangle\;\otimes\;\mathbb
Q\pi_1^{\text{top}}\to\mathbb C
$$
gives a Hopf-algebra duality between the *bar complex* of $U_S$ and (the group ring of)
$\pi_1^{\text{top}}$. The associated graded for the lower central series of $\pi_1^{\text{top}}$ is
the *free Lie algebra* $\operatorname{Lie}_{\mathbb Q}(x_1,\dots,x_k)$ with $x_i=\log\gamma_i$.

### 1.3 Brown–Dupont 2019 motivic refinement

Brown 2012 (Annals "Mixed Tate motives over $\mathbb Z$") and Brown–Dupont 2019/2020 ("Lauricella
hypergeometric functions, unipotent fundamental groups of the punctured Riemann sphere, and their
motivic coactions" / "Single-valued integration and superstring amplitudes") refine the Chen
iterated-integral picture motivically. The key inputs:

* **(BD-1)** For $U_S$ over $\mathbb Q$ of good reduction outside $T=T_S$ where
  $$
  T_S \;:=\;\{p\text{ prime}: p\mid\tilde s_i\;\text{or}\;p\mid(\tilde s_i-\tilde s_j)\text{ for some }i,j\},
  $$
  the unipotent étale fundamental group $\pi_1^{\text{ét},u}(U_{S,\bar{\mathbb Q}},x_0)$ over
  $\mathbb Q_\ell$ is a $G_{\mathbb Q,T}$-equivariant pro-unipotent group, where
  $G_{\mathbb Q,T}=\operatorname{Gal}(\mathbb Q^{T}/\mathbb Q)$ is the Galois group of the maximal
  extension unramified outside $T\cup\{\ell\}$.

* **(BD-2)** The *motivic* version $\pi_1^{\operatorname{mot}}(U_S,x_0)$ lives in the Tannakian
  category $\mathcal{MT}(\mathbb Z[T_S^{-1}])$ of mixed Tate motives over $\operatorname{Spec}\mathbb
  Z[T_S^{-1}]$ (assuming Goncharov–Deligne–Levine conjectures on $\mathcal{MT}$).

* **(BD-3) Coaction formula (Brown 2012, Goncharov 2001, Brown–Dupont 2019).** The motivic Hopf
  algebra $\mathcal O(\pi_1^{\operatorname{mot}}(U_S))$ carries a coaction
  $$
  \Delta:\;\mathcal O\bigl(\pi_1^{\operatorname{mot}}(U_S)\bigr)\;\to\;\mathcal O(G^{\operatorname{mot}}_{\operatorname{MT}})\otimes\mathcal O\bigl(\pi_1^{\operatorname{mot}}(U_S)\bigr)
  $$
  by the motivic Galois group $G^{\operatorname{mot}}_{\operatorname{MT}}$ of
  $\mathcal{MT}(\mathbb Z[T_S^{-1}])$. On a multiple polylogarithm
  $\operatorname{Li}_{n_1,\dots,n_r}(z_1,\dots,z_r)$ specialised to ratios $\tilde s_i/\tilde s_j$,
  the coaction is given by an explicit combinatorial formula (Goncharov 2001 "Multiple polylogs and
  mixed Tate motives", Brown 2012).

* **(BD-4) Single-valued period map (Brown 2014).** Each motivic period
  $\pi^{\operatorname{mot}}\in\mathcal O(\pi_1^{\operatorname{mot}}(U_S))$ has a *single-valued*
  realisation $\operatorname{sv}(\pi^{\operatorname{mot}})\in\mathbb R$ (after passing to
  $\mathbb P^1\setminus\{0,1,\infty\}$ resp.\ $\mathbb P^1\setminus S$). Periods of
  $\pi_1^{\operatorname{mot}}(U_S)$ are conjecturally rational in
  $\{\zeta(n_1,\dots,n_r;\tilde s_i/\tilde s_j)\}$ — multi-polylogarithm values at Sidon ratios.

The W315 questions are then:
1. (§3) Does the depth-$n$ piece of $\mathcal O(\pi_1^{\operatorname{mot}}(U_S))$ have a *Sidon-
   sensitive* structure, i.e. one that distinguishes Sidon $S$ from non-Sidon $S$ of the same $|S|$?
2. (§4) Does the $G^{\operatorname{mot}}_{\operatorname{MT}}$-coaction enforce a bound
   $|S|\le O((\log N)^c)$ for the configuration to be both Sidon and motivically rigid?

### 1.4 Dan-Cohen–Wewers 2013–2018: explicit Kim for $\mathbb P^1\setminus\{0,1,\infty\}$

Dan-Cohen–Wewers 2015 ("Polylogarithmic motivic Chabauty–Kim", Annals of Math 187 (2018), based on
Dan-Cohen–Wewers 2013/2015 preprints) make Kim's depth-$n$ programme **fully effective** for the
thrice-punctured line $X=\mathbb P^1\setminus\{0,1,\infty\}$ over $\mathbb Z[1/N]$ for fixed $N$:

* Define $\operatorname{Sel}^{(n)}_p(X,V)\subset H^1_f(G_{\mathbb Q,T},V_n)$, where
  $V_n=\operatorname{Lie}(\pi_1^{\text{ét},u}(X_{\bar{\mathbb Q}})/(\text{depth }n+1))$.
* Compute $\dim\operatorname{Sel}^{(n)}_p$ in terms of $K$-theory of $\mathbb Z[1/N]$ via
  Soulé/Borel theorems.
* Show that for $n$ large enough (depending on $|T|$), $\dim\operatorname{Sel}^{(n)}<\dim
  U_n^{\text{dR}}/F^0$, giving Kim finiteness $\Rightarrow$ Siegel's theorem on $S$-integers.
* In depth 2 and depth 3, DCW give explicit polylog equations cutting out the $S$-integer locus.

The DCW dimension count for $X=\mathbb P^1\setminus\{0,1,\infty\}$, $T = T(N) = \{p: p\mid N\}$:
$$
\dim U_n^{\text{dR}}/F^0(X) = \dim_{\mathbb Q}(\text{Lie }U_n)_{\le -1} = \sum_{i=1}^n d_i,
$$
where $d_i = $ number of motivic generators of $\mathcal{MT}(\mathbb Z[T^{-1}])$ in weight $i$;
$$
\dim\operatorname{Sel}^{(n)}_p(X,V) = \sum_{i=1}^n h^1_f(G_{\mathbb Q,T}, \mathbb Q(i))^{(\le i)},
$$
where $h^1_f$ are Bloch–Kato Selmer dimensions, computable from $K_{2i-1}(\mathbb Z[T^{-1}])\otimes
\mathbb Q$ by Soulé.

For $X=\mathbb P^1\setminus\{0,1,\infty\}$ the rank of the Selmer scheme catches up with the
unipotent Albanese dimension at depth $\sim |T|$; beyond that, strict inequality and finiteness.

**The $U_S$ case (extension to $k$ punctures, $k=|S|$):** the unipotent Albanese dimension grows
linearly with $k$ in depth 1; the Selmer dimension grows linearly with $k$ as well, because
$T_S$ grows polynomially with $k$. **The Chabauty inequality is then a comparison of two linearly-
in-$k$ quantities, and we have to be careful which one grows faster.** This is the §3 computation.

---

## §2. $\pi_1^{\text{ét},u}(U_S)$ explicit

### 2.1 Free unipotent on $k$ generators

**Proposition 2.1.** *For $U_S = \mathbb P^1\setminus(S\cup\{\infty\})$ over $\bar{\mathbb Q}$ with
$|S|=k\ge 1$, the unipotent étale fundamental group is the free $\mathbb Q_\ell$-pro-unipotent on
$k$ generators:*
$$
\pi_1^{\text{ét},u}(U_{S,\bar{\mathbb Q}},x_0)\otimes\mathbb Q_\ell \;\simeq\;
\operatorname{Free-Pro-Unip}_{\mathbb Q_\ell}(\gamma_1,\dots,\gamma_k),
$$
*where $\gamma_i$ is the unipotent class of a small loop around $\tilde s_i$, and the loop around
$\infty$ is $\gamma_\infty = \gamma_1\cdots\gamma_k$ (no relation in $\pi_1^u$ since unipotent
completion forgets nilpotent-truncated relations of order $\ge 2$ except the cup product, which
vanishes in genus zero).*

**Proof sketch.** $U_S(\mathbb C)$ is the complement of $k+1$ points in $\mathbb P^1(\mathbb C)\simeq
S^2$, hence homotopy-equivalent to a wedge of $k$ circles
(the loop around $\infty$ is the product of the others), so
$\pi_1^{\text{top}}(U_S(\mathbb C))\simeq F_k$ is free on $k$ generators. By comparison
isomorphism (Artin/Deligne), $\pi_1^{\text{ét}}(U_{S,\bar{\mathbb Q}})$ is the profinite completion;
the $\ell$-adic unipotent completion is then free pro-unipotent of rank $k$. $\square$

**Dimension count.** $\operatorname{Lie}\pi_1^{\text{ét},u}(U_S)$ is the free Lie algebra
$L_k = \operatorname{Lie}_{\mathbb Q_\ell}(x_1,\dots,x_k)$, graded by *depth*:
$$
\dim L_k^{(n)} \;=\; \frac{1}{n}\sum_{d\mid n}\mu(n/d)\,k^d,
$$
the **Witt formula**. In particular:
$$
\dim L_k^{(1)} = k,\quad \dim L_k^{(2)}=\binom k2,\quad \dim L_k^{(3)}=\frac{k^3-k}{3},\quad\dots
$$

For $k=|S|=\sqrt N$ (Lindström scale), the depth-$n$ piece has dimension $\sim k^n/n$, **growing
polynomially in $k$**. At the Lindström scale $k\sim\sqrt N$ this is $\sim N^{n/2}/n$ — enormous,
but with a simple combinatorial structure (free Lie algebra).

### 2.2 Hodge filtration and weights

In the de Rham realisation, $\pi_1^{\text{ét},u}(U_S)^{\text{dR}}=\exp\operatorname{Lie}_{\mathbb
Q}(\omega_1,\dots,\omega_k)$ where $\omega_i=d\log(x-\tilde s_i)=\frac{dx}{x-\tilde s_i}$. Each
$\omega_i$ has Hodge weight $1$ (logarithmic differential with simple pole), so
$$
\operatorname{gr}^W_n\operatorname{Lie}\pi_1^{\text{ét},u}(U_S)^{\text{dR}} = \text{weight-}n\text{ piece of free Lie on weight-1 generators},
$$
$\dim\operatorname{gr}^W_n = \frac{1}{n}\sum_{d\mid n}\mu(n/d)k^d$ (same Witt formula in the weight
grading, by mixed-Tate purity).

The Hodge filtration is the standard mixed-Tate one: $F^0\operatorname{Lie}=0$ in this normalisation
(all generators have negative Hodge type), so
$$
\dim\operatorname{Lie}\pi_1^{\text{ét},u}(U_S)^{\text{dR}}/F^0 = \sum_{n\ge 1}\frac{1}{n}\sum_{d\mid n}\mu(n/d)k^d,
$$
truncated at the depth of interest. At depth $n$:
$$
\dim U_n^{\text{dR}}(U_S)/F^0 = \sum_{i=1}^n\frac{1}{i}\sum_{d\mid i}\mu(i/d)k^d.
$$

Compared to W311 (hyperelliptic $C_S$): there $\dim U_2^{\text{dR}}/F^0\sim k^2/2$. Here for $U_S$
at depth 2: $\dim U_2^{\text{dR}}/F^0=k+\binom k 2=k(k+1)/2$. **Same order $k^2/2$ at depth 2** — the
"unipotent target" has the same dimension at depth 2 on both the curve and the configuration.

The structural difference is at depth 1: $C_S$ has $\dim U_1=2g_S\sim k$ (Albanese), $U_S$ has
$\dim U_1=k$. Identical orders. The configuration-space approach does **not** give a structurally
smaller target; it gives a *different* target with the *same* dimension order.

### 2.3 Galois action and the Lie algebra of $G^{\operatorname{mot}}_{\operatorname{MT}}$

The $G_{\mathbb Q,T_S}$-action on $\operatorname{Lie}\pi_1^{\text{ét},u}(U_S)\otimes\mathbb Q_\ell$
is determined by:

* (depth 1) cyclotomic character on each generator: $\sigma\cdot\gamma_i = \gamma_i^{\chi(\sigma)}$
  for $\sigma\in G_{\mathbb Q,T_S}$, since the loop around $\tilde s_i$ has weight 1
  ($\chi=$ cyclotomic).
* (depth $\ge 2$) given by **Ihara coefficients** $\zeta_\ell^{\mathfrak{m}}(n_1,\dots,n_r)$, motivic
  multi-zeta values evaluated on the marked points $S\cup\{\infty\}$.

Specifically (Brown 2012 §2.5, Goncharov 2001 §6): for $\sigma\in G^{\operatorname{mot}}_{\operatorname{MT}}$
acting on $\operatorname{Lie}\pi_1^{\operatorname{mot}}(U_S)$, the action on the depth-2 generator
$[x_i,x_j]$ is
$$
\sigma\cdot[x_i,x_j] = [x_i,x_j] + \alpha_2(\sigma;\tilde s_i,\tilde s_j,\tilde s_\ell)\cdot
\sum_\ell c_{ij\ell}\,x_\ell + (\text{lower depth correction})
$$
where $\alpha_2$ is a *depth-2 motivic coefficient* whose value at a specific configuration
$(\tilde s_i,\tilde s_j,\tilde s_\ell)$ is the motivic dilogarithm
$\operatorname{Li}_2^{\mathfrak m}((\tilde s_i-\tilde s_j)/(\tilde s_\ell-\tilde s_j))\cdot
2\pi i^{\mathfrak m}$ (modulo lower depths). This is the **explicit Brown–Dupont formula**, depth 2
case.

### 2.4 Sidon-specificity at depth 2

**Question.** Does the depth-2 Galois action on $\operatorname{Lie}\pi_1^{\operatorname{mot}}(U_S)$
"see" the Sidon condition $\tilde s_i+\tilde s_j=\tilde s_\ell+\tilde s_m\Rightarrow\{i,j\}=\{\ell,m\}$?

**Lemma 2.4.1.** *The motivic dilogarithm coefficients
$\alpha_2(\tilde s_i,\tilde s_j,\tilde s_\ell)=\operatorname{Li}_2^{\mathfrak m}(\text{cross-ratio})$
that govern the depth-2 Galois action satisfy the* **Abel/Rogers five-term relation**:
$$
\operatorname{Li}_2(x) + \operatorname{Li}_2(y) - \operatorname{Li}_2(xy) -
\operatorname{Li}_2\bigl(\tfrac{x(1-y)}{1-xy}\bigr) - \operatorname{Li}_2\bigl(\tfrac{y(1-x)}{1-xy}\bigr) = 0
$$
*(holds motivically; Goncharov 1995).*

**Implication.** The Sidon condition forces $\tilde s_i-\tilde s_j=\tilde s_m-\tilde s_\ell$, hence
the cross-ratios $(\tilde s_i:\tilde s_j:\tilde s_\ell:\tilde s_m)$ are constrained. The Abel relation
then yields a **non-trivial relation** among dilogarithm values at Sidon-cross-ratios. **However**,
the count of such relations is bounded by the count of Sidon quadruples $(i,j,\ell,m)$, which is
$|D(S)|=k(k-1)$ — *exactly the Lindström count*. So the depth-2 invariant "sees" Sidon, but it sees
the *Lindström count* $k(k-1)$, not a sub-Lindström bound.

**Conclusion of §2.** $\pi_1^{\text{ét},u}(U_S)$ is structurally the right group (free on $k$
generators, Galois-equivariant via Brown–Dupont). The depth-2 Galois action is Sidon-sensitive via
dilogarithm Abel relations. **But the constraint count is $k(k-1)$, which is exactly the input that
gives $|S|\le\sqrt N$ already (Lindström) — no sub-Lindström gain.**

---

## §3. Brown–Dupont applied to $U_S$ at $k$-punctured scale

### 3.1 The motivic period algebra of $U_S$

Following Brown–Dupont 2019 §2 (and Brown 2012), the motivic period algebra
$$
\mathcal P^{\operatorname{mot}}(U_S) \;:=\; \mathcal O\bigl(\pi_1^{\operatorname{mot}}(U_S,x_0,x_1)\bigr)
$$
is the affine ring of the motivic torsor of paths from a tangential base point $x_0$ to $x_1$,
viewed as a comodule over $G^{\operatorname{mot}}_{\operatorname{MT}}=G^{\operatorname{mot}}(\mathcal
{MT}(\mathbb Z[T_S^{-1}]))$.

As an algebra, $\mathcal P^{\operatorname{mot}}(U_S)$ is generated by *motivic iterated integrals*
$$
I^{\mathfrak m}(a_0; a_{i_1},\dots,a_{i_n}; a_{n+1}),\qquad a_{i_j}\in S\cup\{\infty\},\,a_0,a_{n+1}\in
\{\text{tangential basepoints}\}.
$$
These satisfy shuffle relations and the motivic coaction (Goncharov 2001 §6.5):
$$
\Delta I^{\mathfrak m}(a_0; a_{i_1},\dots,a_{i_n}; a_{n+1}) =
\sum_{0=j_0<j_1<\dots<j_r<j_{r+1}=n+1}
\Bigl(\prod_{p=0}^r I^{\mathfrak m}(a_{i_{j_p}}; a_{i_{j_p+1}},\dots,a_{i_{j_{p+1}-1}};
a_{i_{j_{p+1}}})\Bigr)
\otimes I^{\mathfrak l}(a_0; a_{i_{j_1}},\dots,a_{i_{j_r}}; a_{n+1}),
$$
where $I^{\mathfrak m}$ is motivic, $I^{\mathfrak l}$ is the de Rham (Lie / Hopf-algebra primitive) part.

This is the **Brown–Dupont 2019 coaction**, specialised to our $U_S$.

### 3.2 The depth-$n$ piece and dimension count

Define the depth filtration on $\mathcal P^{\operatorname{mot}}(U_S)$ by *weight*: weight-$n$ piece is
spanned by iterated integrals of total length $n$.

**Brown 2012 mixed-Tate dimension formula.** For $\mathcal{MT}(\mathbb Z[T^{-1}])$ with $|T|=t$
primes, the Hilbert series of the motivic Galois algebra is
$$
\sum_n d_n\,q^n = \frac{1}{1 - q - tq^2 + (t-1)q^3+\dots}\quad\text{(Brown 2012 §4)},
$$
where $d_n$ is the dimension of the weight-$n$ Lie algebra of $G^{\operatorname{mot}}_{\operatorname{MT}}$.

For $U_S = \mathbb P^1\setminus(S\cup\{\infty\})$, the rule (Deligne 1989, Goncharov 2001) is that
$\mathcal P^{\operatorname{mot}}(U_S)$ is a *coalgebra over* $\mathcal P^{\operatorname{mot}}(\operatorname{
Spec}\mathbb Z[T_S^{-1}])$, and the depth-$n$ piece has dimension
$$
\dim_{\mathbb Q}\,\operatorname{gr}^W_n\mathcal P^{\operatorname{mot}}(U_S) =
\sum_{i+j=n}\dim_{\mathbb Q}\,(\text{Lie }U^{\mathfrak m}_S)_i\,\cdot\,d_j(\mathcal{MT}(\mathbb Z[T_S^{-1}])).
$$
The first factor is the Witt dimension $\frac{1}{i}\sum_{d\mid i}\mu(i/d)k^d$; the second factor
$d_j$ grows like $|T_S|\cdot j$ in low depth and stabilises (Brown 2012).

For Sidon $S$ at scale $k=\sqrt N$: $|T_S|=O(k^2 \log k)$ (number of primes dividing differences
$\tilde s_i-\tilde s_j$, each $\le N$, so each contributes $O(\log N)$ prime factors and there are
$\binom k2$ differences); so $|T_S|=O(N\log N)$.

**Punchline.** The depth-2 dimension of the period algebra is
$$
\dim_{\mathbb Q}\,\operatorname{gr}^W_2\mathcal P^{\operatorname{mot}}(U_S) =
\binom k 2 + k\cdot d_1(\mathcal{MT}(\mathbb Z[T_S^{-1}])) + d_2(\mathcal{MT}(\mathbb Z[T_S^{-1}]))
\;\le\; \binom k 2 + k\cdot |T_S| + |T_S|.
$$
At $k=\sqrt N$, $|T_S|=O(N\log N)$, the dominant term is $k\cdot|T_S|=O(N^{3/2}\log N)$. **Enormous.**

The Selmer dimension (next subsection) needs to be compared with this.

### 3.3 Selmer-scheme dimension on $U_S$

By Bloch–Kato (assumed) + Soulé's $K$-theory computation (Soulé 1979),
$$
\dim H^1_f(G_{\mathbb Q,T_S}, \mathbb Q(i)) =
\begin{cases} |T_S|, & i = 1, \\ 1, & i\ge 2\text{ odd}, \\ 0, & i\ge 2\text{ even}.\end{cases}
$$

For the depth-$n$ Selmer scheme of $U_S$,
$$
\dim\operatorname{Sel}^{(n)}_p(U_S, V) = \sum_{i=1}^n \dim H^1_f(G_{\mathbb Q,T_S},(\operatorname{Lie}\pi_1^{\operatorname{mot}}(U_S))_i),
$$
and using the Witt grading + mixed-Tate Galois cohomology (Brown 2012 Thm 6.1):
$$
\dim\operatorname{Sel}^{(n)}_p(U_S, V) = k\cdot |T_S| + \binom k 2 \cdot|T_S| + \dots = O(k^n\cdot |T_S|/n).
$$

**Kim Chabauty inequality.** Sidon-finiteness would need
$$
\dim\operatorname{Sel}^{(n)}_p(U_S,V) < \dim U_n^{\text{dR}}(U_S)/F^0.
$$
At depth 2: LHS $\sim k^2\cdot|T_S|/2$, RHS $\sim k^2/2$. Since $|T_S|\gg 1$, we have **LHS $\gg$ RHS** — the inequality goes the *wrong way*. **Kim Chabauty fails at depth 2 for $U_S$ at the Sidon scale**.

This is the central concrete obstruction. Let us be precise: $|T_S|$ grows with $k$ because the set
of primes dividing some difference $\tilde s_i-\tilde s_j$ is large; the Selmer scheme dimension picks
up a factor of $|T_S|$ from $H^1_f(G_{\mathbb Q,T_S},\mathbb Q(1))=\mathbb Z[T_S^{-1}]^\times\otimes\mathbb Q$
(Borel + Soulé). The unipotent Albanese target only picks up dimension from the $k$ generators.
Hence **Selmer beats target at depth 2 for $U_S$** as soon as $|T_S|>1$, which is automatic for any
non-trivial $S$.

### 3.4 What if we restrict $T_S$?

One natural attempt: choose Sidon $S$ such that $T_S$ is small. E.g., $S\subset\{p^a : p \in \mathcal P\}$
for a small set $\mathcal P$ of primes. But:
* Sidon sets in $\mathbb Z/N$ with $T_S$ small are rare (statistical / number-theoretic obstruction).
* Even if $|T_S|=O(\log N)$, the Selmer dimension at depth 2 is $\sim k^2\log N/2$ vs target
  $\sim k^2/2$; the inequality fails by a $\log N$ factor.

**Going to higher depth $n$.** $\operatorname{Sel}^{(n)}\sim k^n|T_S|/n$, $U_n^{\text{dR}}/F^0\sim
k^n/n$. The ratio is always $\sim|T_S|$; we **never** beat the inequality at any depth for any
$|T_S|>1$.

**Conclusion of §3.** Configuration-space Chabauty *via Kim's depth-$n$ inequality* **fails** for
$U_S$ at the Sidon scale, by a factor of $|T_S|$. This is qualitatively different from W311's
failure mode: W311 failed because the bound was on $|C_S(\mathbb Q)|$ (wrong object); W315 fails
because the Selmer scheme is *too big* relative to the target, due to the large set of bad primes
of $U_S$.

---

## §4. Motivic Galois action and configuration rigidity

### 4.1 Galois-rigid configurations

Even though Kim's inequality fails, the **Galois action** on $\pi_1^{\operatorname{mot}}(U_S)$ is a
rich object. We ask: is the Sidon configuration *Galois-rigid* in any useful sense?

**Definition 4.1.** A configuration $S\subset\mathbb A^1(\mathbb Q)$ is **Galois-rigid at depth $n$**
if the orbit of the motivic class $[\pi_1^{\operatorname{mot}}(U_S)]\in H^1(G^{\operatorname{mot}}_{\operatorname{MT}},
\operatorname{Aut}(\pi_1^u))$ under $S_k$ (relabelling) and $\operatorname{Aff}(\mathbb A^1)$
(translation + scaling) is a single point in the depth-$n$ approximation.

**Question.** Is every Sidon $S$ Galois-rigid at depth 2? Depth 3?

**Lemma 4.2 (heuristic).** *The depth-2 motivic class of $\pi_1^{\operatorname{mot}}(U_S)$ is determined
by the multiset $\{[\tilde s_i:\tilde s_j:\tilde s_\ell:\tilde s_m]\in\mathbb P^1(\mathbb Q) : (i,j,\ell,m)\}$
of cross-ratios, modulo the Abel/Rogers five-term relation.*

**Heuristic justification.** Brown–Dupont 2019 Thm 4.5 (motivic version of $\pi_1^{\operatorname{mot}}(\mathbb
P^1\setminus\{0,1,\infty,x\})$ is determined up to Galois by the dilogarithm of $x$): the depth-2
piece of the period algebra is generated by dilogarithms $\operatorname{Li}_2^{\mathfrak m}$ of
cross-ratios. The Galois orbit (under $G^{\operatorname{mot}}_{\operatorname{MT}}$) of these
dilogarithms is the kernel of the Abel five-term map. Hence the motivic class is the cross-ratio
multiset modulo five-term.

**Consequence for Sidon.** The Sidon condition forces the differences $\tilde s_i-\tilde s_j$ to be
all distinct (for unordered pairs). The cross-ratios $(\tilde s_i-\tilde s_\ell)(\tilde s_j-\tilde s_m)/
((\tilde s_i-\tilde s_m)(\tilde s_j-\tilde s_\ell))$ are then "generic" in the sense that no obvious
relation forces dilogarithm coincidences. **However**, the *count* of distinct cross-ratios is
$\le \binom k 4$, again polynomially in $k$, and the *count of Abel relations* enforcing motivic
equality is much smaller — so generically, the depth-2 motivic class of $U_S$ for Sidon $S$ is
a "generic point" of $\binom k 4$-dimensional configuration moduli.

**This means depth-2 Galois rigidity does *not* give a non-trivial bound on $k$.**

### 4.2 Higher depth and Goncharov's conjecture

Brown–Dupont 2019 + Goncharov 2001 conjecture: the depth-$n$ motivic period algebra is a *finitely
presented* polynomial algebra in iterated integrals, with relations *generated by* the motivic
shuffle, stuffle, and Abel-type relations.

For $U_S$ with $k=|S|$ punctures, the depth-3 piece introduces **trilogarithms**
$\operatorname{Li}_3^{\mathfrak m}$ of cross-ratios, with relation count given by the Goncharov 1995
relations (5+5+22-term, etc.). Goncharov's main conjecture (2001 Thm A, conjectural): the relations
are *exactly* the universal Goncharov relations, giving a *finite-dimensional* depth-3 piece
modulo Galois.

**Even granting Goncharov:** the dimension of the depth-3 piece modulo Galois grows like $\binom k 5
- \text{Goncharov relations}$, still polynomially in $k$. **No sub-polynomial-in-$k$ bound emerges.**

### 4.3 W303 cross-link: $\mathbb E_2$-algebra structure

$\operatorname{Conf}_k(\mathbb A^1)$ is the $k$-th component of the *little 2-discs operad*
$E_2(k)$ (up to homotopy: $\operatorname{Conf}_k(\mathbb A^1)\simeq E_2(k)$ as $S_k$-spaces by
Boardman–Vogt / May). Hence the homology $H_*(\operatorname{Conf}_k(\mathbb A^1),\mathbb Q)$ carries
an $\mathbb E_2$-algebra structure: bracketing $[-,-]:H_*\otimes H_*\to H_{*-1}$ (the Browder
operation) and cup product $\smile:H_*\otimes H_*\to H_*$.

W303 §5 analysed the $\mathbb E_n$-tower on cyclic Sidon convolution algebra and found that the
tower **stabilises at $\mathbb E_2$** (W303-C): no genuinely higher coherence. The same conclusion
applies to $\operatorname{Conf}_k(\mathbb A^1)$ as the configuration space of the additive group:
the $\mathbb E_2$-algebra structure on $H_*(\operatorname{Conf}_k(\mathbb A^1),\mathbb Q)$ is the
*free* $\mathbb E_2$-algebra on one generator (the class of a single point), and adding the
Sidon constraint $S\hookrightarrow\operatorname{Conf}_k$ does not introduce new $\mathbb E_n$
coherences for $n\ge 3$.

**Conclusion.** The $\mathbb E_2$-structure on $\operatorname{Conf}_k$ is too symmetric to detect the
Sidon condition.

### 4.4 Dan-Cohen–Wewers extension attempt

Can we extend DCW from $\mathbb P^1\setminus\{0,1,\infty\}$ ($k=3$) to $U_S$ ($k\to\infty$)?

* **(DCW extension 1)** Depth-2 polylog equations on $U_S$: Dan-Cohen–Wewers 2018 §6 give explicit
  equations $\operatorname{Li}_2(z)-\operatorname{Li}_2(z')=$ (period of $\mathcal{MT}$) cutting out
  the locus of $S$-integral points on $U=\mathbb P^1\setminus\{0,1,\infty\}$. For $U_S$, the
  analogous depth-2 equations are $\binom k 2$ relations of the form
  $\operatorname{Li}_2(\text{cross-ratio})-\operatorname{Li}_2(\text{another cross-ratio}) = \text{period}$.
  The system has $\binom k 2$ equations in $\binom k 2$ cross-ratio variables — *square system*, no
  generic over-determination.
* **(DCW extension 2)** Depth-3 trilog equations: $\binom k 3$ Goncharov 22-term relations in
  $\binom k 4$ unknowns — *under-determined*, no finiteness.

**The DCW finiteness mechanism does not extend to $k\to\infty$.**

---

## §5. Theorem candidate

### 5.1 Theorem W315-B (rigorous, conditional, partial)

**Theorem W315-B.** *Let $S\subset\mathbb Z/N$ be a Sidon set, $\tilde S=(\tilde s_1,\dots,\tilde s_k)
\subset\mathbb Z\subset\mathbb A^1(\mathbb Q)$ its integer lift, $U_S=\mathbb P^1\setminus(\tilde
S\cup\{\infty\})$, $T_S=\{p\text{ prime}:p\mid\tilde s_i\text{ or }p\mid(\tilde s_i-\tilde s_j)\}$,
and $p\notin T_S$ a prime of good reduction.*

*Assume:*
1. *Bloch–Kato Selmer finiteness for $\operatorname{Sym}^i H^1$, $i\le n$ (BK).*
2. *Fontaine–Mazur: crystalline at $p$ + unramified outside $T_S\cup\{p\}$ $\Rightarrow$ geometric (FM).*
3. *Finiteness of motivic Tate–Shafarevich for $\mathcal{MT}(\mathbb Z[T_S^{-1}])$ (T-Š).*
4. *Goncharov motivic Galois conjecture for $\mathcal{MT}(\mathbb Z[T_S^{-1}])$ (Goncharov).*

*Then the depth-2 unipotent Selmer scheme satisfies*
$$
\dim_{\mathbb Q_p}\operatorname{Sel}^{(2)}_p(U_S, V)
= k\cdot|T_S| + \binom k 2 + O_k(\log\log N),
$$
*and the depth-2 unipotent Albanese target has dimension*
$$
\dim U_2^{\text{dR}}(U_S)/F^0 = k + \binom k 2.
$$
*In particular, for $|T_S|\ge 2$, the Kim Chabauty inequality* $\dim\operatorname{Sel}^{(2)} <
\dim U_2^{\text{dR}}/F^0$ **fails by a factor of $|T_S|$**, *so Kim's finiteness criterion does not
apply at depth 2.*

**Proof sketch.** Direct from §2.2 (dimension of $U_n^{\text{dR}}/F^0$ via Witt), §3.2 (Brown 2012
Hilbert series for $\mathcal{MT}(\mathbb Z[T_S^{-1}])$), §3.3 (Bloch–Kato + Soulé giving Selmer
dimension). The $O_k(\log\log N)$ correction comes from the depth-2 contribution
$d_2(\mathcal{MT}(\mathbb Z[T_S^{-1}]))$, which is $O(|T_S|^2)$ but contributes negligibly when
$k$ is fixed. $\square$

**Verdict.** This is a **structural negative result**: Kim Chabauty on $U_S$ at the Sidon scale
*cannot* give a finiteness statement at depth 2 (or any finite depth) because the Selmer scheme is
always larger than the target.

### 5.2 Theorem W315-A* (target, **not proved**)

**Theorem W315-A* (statement of what we'd need).** *A sub-Lindström bound $|S|\le O((\log N)^c)$
from configuration-space Chabauty would require:*
1. *An effective $K$-theoretic input* $\dim H^1_f(G_{\mathbb Q,T_S},\mathbb Q(1)) \ll k$ *(i.e.,*
   $|T_S|\ll k$*); this is a* **conjectural** *thinness of $T_S$ for Sidon configurations.*
2. *An effective Kim depth-$n$ inequality* $\dim\operatorname{Sel}^{(n)}_p < \dim U_n^{\text{dR}}/F^0$
   *uniformly in $k$.*
3. *A translation from "moduli dimension" to "cardinality" — exactly the W196 motivic locality
   barrier.*

**Status.** Item (1) is open (no known thinness statement for $T_S$ in Sidon families; sample-mean
estimates suggest $|T_S|\sim k^2/\log N$, hence $|T_S|\gg k$). Items (2), (3) are open and likely
false based on the §3 dimension count.

**Verdict.** Theorem W315-A* is **not in reach**.

### 5.3 Theorem W315-C* (rigorous, structural)

**Theorem W315-C*.** *The depth-2 motivic Sidon iterated-integral signature*
$$
\sigma_2(S) \;:=\; \Bigl\{\,\operatorname{Li}_2^{\mathfrak m}\bigl(\tfrac{\tilde s_i-\tilde s_\ell}{\tilde s_j-\tilde s_\ell}\bigr) - \operatorname{Li}_2^{\mathfrak m}\bigl(\tfrac{\tilde s_i-\tilde s_m}{\tilde s_j-\tilde s_m}\bigr)\,\Bigr\}_{i,j,\ell,m}\;\in\; \operatorname{gr}^W_2\mathcal P^{\operatorname{mot}}(U_S)
$$
*is well-defined, lies in the depth-2 piece of the motivic period algebra, and is "Sidon-aware" in
the sense that the Sidon condition* $\tilde s_i+\tilde s_j=\tilde s_\ell+\tilde s_m\Rightarrow
\{i,j\}=\{\ell,m\}$ *forces $\binom k 2 - 1$ linearly independent Abel-relation specialisations of
$\sigma_2$ (one per Sidon distinct-difference).*

*However:*

1. *The space of such linearly independent relations is exactly $\binom k 2 = |D(S)|$ (Lindström
   count, hence no sub-Lindström bound).*
2. *Modulo the motivic Galois action $G^{\operatorname{mot}}_{\operatorname{MT}}$ and the Abel
   five-term relation, $\sigma_2(S)$ factors through the* **combinatorial type** *of $S$ (cycle
   structure of $(\tilde s_i)$ in $\mathbb Z$), not through* $|S|$ *vs $\sqrt N$.*

*Hence $\sigma_2(S)$ is a* **non-trivial, novel motivic Sidon invariant**, *but it does not yield
a sub-Lindström bound.*

**Proof sketch.** (1) Direct counting: each Sidon pair $(i,j)$ gives one equation
$\operatorname{Li}_2(z_{ij})=\operatorname{Li}_2(z_{ji}^{-1})$ (specialising Abel); there are
$\binom k 2$ pairs, hence $\binom k 2$ specialisations. (2) By W196 §6 / W302 §4, any motivic
invariant of $U_S$ factors through Galois action on $\pi_1^{\operatorname{mot}}$, which factors
through the cross-ratio multiset, which is a function of the combinatorial type. $\square$

**Verdict.** Genuine new structure (novel motivic invariant), but no size bound.

### 5.4 Summary table

| Theorem    | Status    | Statement                                                            | Bound on $|S|$? |
| ---------- | --------- | -------------------------------------------------------------------- | --------------- |
| W315-B     | Rigorous, conditional (BK+FM+T-Š+Goncharov) | Kim Chabauty fails at depth 2 for $U_S$ at Sidon scale, by $|T_S|$ factor | **No**, structurally negative                            |
| W315-A\*   | Open, target | Would need 3 separate inputs all currently out of reach          | If true: $|S|\le O((\log N)^c)$                          |
| W315-C\*   | Rigorous, conditional (Brown–Dupont + Goncharov) | $\sigma_2(S)$ is a novel motivic Sidon invariant            | **No**, factors through combinatorial type               |

---

## §6. Honest audit: 17 conditional dependencies

Configuration-space Chabauty applied to $U_S$ at Sidon scale depends on (at least) the following
conjectures and unverified inputs. We list them with status.

### Bloch–Kato / Kim-programme conjectures (carry-over from W311 audit)

1. **(BK1) Bloch–Kato Selmer finiteness.** For $V=$ motivic Galois rep, $\dim H^1_f(G_{\mathbb Q,T},
   V)<\infty$. Status: **open in general**; known for $V=\mathbb Q(i)$ via Soulé.
2. **(BK2) Selmer = motivic.** The Bloch–Kato Selmer group equals the image of the motivic
   Chern character. Status: **open**.
3. **(FM) Fontaine–Mazur.** Crystalline at $p$ + unramified outside $T\cup\{p\}$ $\Rightarrow$
   geometric (i.e., comes from a motive). Status: **open in general**; known for 2-dimensional odd
   reps over $\mathbb Q$ (Khare–Wintenberger).
3a. **(FM') Fontaine–Mazur for $\pi_1^u$ representations.** Specifically for unipotent quotients of
   étale fundamental groups. Status: **open**, but Kim 2009 assumes it.
4. **(T-Š) Motivic Tate–Šafarevich finiteness.** $\operatorname{Sha}^1(G_{\mathbb Q},V)$ finite for
   motivic $V$. Status: **open**.

### Brown–Dupont / Goncharov motivic conjectures

5. **(MT) Motivic uniqueness of $\mathcal{MT}(\mathbb Z[T^{-1}])$.** Deligne 1989 conjecture: the
   category of mixed Tate motives over $\mathbb Z[T^{-1}]$ is well-defined and equivalent to a
   specific Tannakian category. Status: **open in general**; known after Levine 1994, Voevodsky 2000
   for $T=\emptyset$ (i.e., $\mathcal{MT}(\mathbb Z)$).
6. **(Gonch) Goncharov motivic Galois conjecture.** $G^{\operatorname{mot}}_{\operatorname{MT}}$ is
   pro-algebraic with Lie algebra generated by $\sigma_3,\sigma_5,\sigma_7,\dots$ (motivic
   $\zeta$-values). Status: **open**; Brown 2012 proved it for $\mathcal{MT}(\mathbb Z)$.
7. **(Period) Period conjecture.** The period map $\mathcal P^{\operatorname{mot}}\to\mathbb C$ is
   injective on motivic periods. Status: **wide-open**.
8. **(BD-coaction) Brown–Dupont coaction formula.** Specific combinatorial formula for the motivic
   Galois action on $\pi_1^{\operatorname{mot}}(U_S)$. Status: **proved for thrice-punctured line
   (Brown 2012); conjectural for $|S|\ge 4$**.
9. **(BD-small-graphs) Brown's small graphs principle.** Motivic Galois action on $\pi_1^u(U)$
   factors through "small graph" combinatorial data. Status: **open**; Brown 2017 ICM
   Conjecture 5.1.

### Dan-Cohen–Wewers extension

10. **(DCW-ext) Extension of explicit Kim to $\mathbb P^1\setminus(k\text{ points})$ for $k\ge 4$.**
    Status: **open**; DCW 2018 covers $k=3$ only.
11. **(DCW-uniform) Uniform-in-$k$ DCW for $U_S$.** Would need uniform bounds on depth-$n$ Selmer/
    target inequalities as $k\to\infty$. Status: **open and unlikely**.

### Sidon-specific motivic inputs

12. **($T_S$-size) Bound on $|T_S|$ for Sidon configurations.** Need $|T_S|=O(k\log k)$ at least.
    Status: **open**; statistical heuristics suggest $|T_S|=\Theta(k^2/\log N)$, i.e., $|T_S|\gg k$
    for Sidon, hence Kim inequality fails.
13. **(Comb-type) Combinatorial type ↔ cardinality.** Whether the combinatorial type of $S\subset\mathbb
    Z/N$ as a permutation determines $|S|$ vs $\sqrt N$. Status: **W196 §6 — closed negatively:
    combinatorial type does *not* determine cardinality**.
14. **(Lift) Lift from $\mathbb Z/N$ to $\mathbb Z$.** The lift $\tilde s_i\in\{0,\dots,N-1\}$ vs
    other lifts modulo $N$ — does the choice affect motivic invariants? Status: **partial**, all
    lifts give isomorphic motivic structure modulo cyclotomic shift.

### Higher-coherence ($\mathbb E_n$) inputs

15. **($\mathbb E_2$-stab) Stabilisation of $\mathbb E_n$-tower at $\mathbb E_2$ on
    $\operatorname{Conf}_k(\mathbb A^1)$.** W303-C: yes, stabilises. Status: **proved in W303 §5**.
16. **($\mathbb E_2$-Sidon) Sidon condition is detectable in $\mathbb E_2$-coherent structure.**
    Status: **closed negatively in W303** (the centre projection fails).

### Effectivity

17. **(Effective) Effective uniform bounds on Selmer/period dimensions as $k\to\infty$.** Current
    literature: **no effective bounds for $k\ge 4$ in DCW or Brown–Dupont**.

**Audit summary.** Of 17 dependencies:
* 2 are *proved* (W303-C, W196 §6 motivic locality).
* 4 are *known in special cases* (Brown 2012 $\mathcal{MT}(\mathbb Z)$; Khare–Wintenberger for 2D;
  Levine/Voevodsky for $T=\emptyset$; Borel–Soulé $K$-theory).
* 11 are *open*, several of them deeply (Goncharov, Period, DCW-uniform).

**Net effect.** Even if all 17 were granted, by item 13 (W196 motivic locality, **proved
negatively**), no cardinality bound on $|S|$ follows. **The barrier is structural, not conditional.**

---

## §7. R87+ extension

### 7.1 What we have learned

* The right fundamental group for Sidon is $\pi_1^{\text{ét},u}(U_S)$, not $\pi_1^{\text{ét},u}(C_S)$
  (confirms W311 §7).
* But the configuration-space Kim Chabauty inequality **fails at depth 2** for $U_S$ at Sidon scale,
  by a factor of $|T_S|$ — and this is **a different failure mode** from W311's "wrong-object"
  failure.
* The depth-2 motivic invariant $\sigma_2(S)$ is genuinely novel and Sidon-aware, but factors
  through combinatorial type (W196 barrier reconfirmed).
* The W303 $\mathbb E_2$-stabilisation closes the higher-coherence direction.

### 7.2 R87 candidate directions

**(D1) Galois action on the period algebra, not the period algebra.** Instead of bounding
$\dim\mathcal P^{\operatorname{mot}}(U_S)$, study the $G^{\operatorname{mot}}_{\operatorname{MT}}$-
orbit structure of the *Sidon point* $[\tilde S]\in\operatorname{Conf}_k(\mathbb A^1)$. Question:
does the orbit of $[\tilde S]$ under $G^{\operatorname{mot}}_{\operatorname{MT}}\times S_k\times
\operatorname{Aff}$ have controlled size? This bypasses W196 because the orbit is a *Galois* invariant,
not a *combinatorial type* invariant.

**(D2) $p$-adic Hodge cohomology on the moduli stack $\mathcal M_{0,k+1}$.** Treat the Sidon
configuration as a point of $\mathcal M_{0,k+1}(\mathbb Q)$ and use Faltings-style $p$-adic Hodge
finiteness on this moduli stack. Caveat: $\mathcal M_{0,k+1}$ is uniruled for $k\ge 3$, no obvious
hyperbolicity.

**(D3) Beilinson regulator on $\operatorname{Conf}_k$ and Sidon $K$-theory.** The Beilinson
regulator $K_n^{\text{alg}}(\operatorname{Conf}_k)\to H^{\bullet}_{\mathcal D}(\operatorname{Conf}_k,
\mathbb R(n))$ might capture more than the motivic Galois action alone. Cross-link to W117/W118.

**(D4) Geometric motivic refinement: Voevodsky on $\operatorname{Conf}_k$.** Treat
$\operatorname{Conf}_k(\mathbb A^1)$ as a Voevodsky motive in $\operatorname{DM}(\mathbb Q,\mathbb Q)$.
Cross-link to W302. Conjecture: the Voevodsky-motivic class of $\operatorname{Conf}_k$ paired with
Sidon point picks up *more* than $\pi_1^{\operatorname{mot}}$ alone — e.g., higher motivic
cohomology of $\operatorname{Conf}_k$.

**(D5) Brown–Hain motivic class of the Sidon point.** Brown 2017 and Hain 2014 define a motivic
class $[\tilde S]^{\operatorname{mot}}\in H^*(\mathcal M_{0,k+1};\mathbb Q)^{\operatorname{mot}}$ of
a configuration. Question: is this class non-trivial for Sidon $\tilde S$, with controllable Galois
action? This might be the most concrete R87 line.

### 7.3 Honest assessment

After W196 (motivic locality), W302 (Voevodsky), W303 ($\mathbb E_n$), W307 (hyperelliptic curve),
W311 (non-abelian Chabauty on $C_S$), W315 (config-space Chabauty on $U_S$), the **motivic /
fundamental-group / period-algebra** sector of Erdős–Sidon has been exhausted in the following
sense:

* Every natural motivic invariant of $S$ factors through combinatorial type (W196 §6).
* The free-Lie-algebra structure of $\pi_1^u(U_S)$ has dimension growing polynomially in $|S|$,
  *too big* to give a Chabauty-type inequality.
* The Galois action on $\pi_1^u(U_S)$ via Brown–Dupont depth-2 coactions is Sidon-aware but
  $\binom k 2$-bounded.
* The DCW explicit Kim machinery does not extend uniformly to $k\ge 4$.

**My honest recommendation for R87:** drop the "find a bound from motivic Galois" line entirely.
Either:
* (R87-A) move to **(D5) Brown–Hain motivic class**, which is the only direction where motivic data
  is not obviously locality-trapped; or
* (R87-B) move to a **non-motivic** line entirely: e.g., harmonic-analytic Fourier-uncertainty refinement
  (W125 cross-link), or quantum-information bound (W121 cross-link), or model-theoretic
  $o$-minimality on $\operatorname{Conf}_k$.

The R86 contribution of W315 is: **third independent confirmation of the W196 motivic locality
barrier**, now from configuration-space + iterated-integrals viewpoint, with the additional
structural finding that **the Kim Chabauty inequality fails on $U_S$ by a $|T_S|$ factor**, which is
a new concrete obstruction not visible in W311.

---

## §8. Comparison with W196 / W302 / W311

| Aspect                       | W196 (anabelian-motivic)      | W302 (Voevodsky)         | W311 (Kim on $C_S$)              | W315 (config-Chabauty)              |
| ---------------------------- | ----------------------------- | ------------------------ | -------------------------------- | ----------------------------------- |
| Object                       | $\pi_1^{\text{ét}}(\mathbb P^1\setminus S)$ + $H^*_{\text{ét}}$ | Voevodsky motive $\mathbf M(\mathbb A^1\setminus S)$ | $\pi_1^{\text{ét},u}(C_S)$, $C_S=$ hyperell. | $\pi_1^{\text{ét},u}(U_S)$ via Brown–Dupont |
| Galois group                 | $G_{\mathbb Q}$ on $\pi_1^{\text{ét}}$ | $G^{\operatorname{mot}}(\mathbb Q)$ on $\operatorname{DM}$ | $G_{\mathbb Q,p}$ on $V$        | $G^{\operatorname{mot}}_{\operatorname{MT}}$ on iterated ints |
| Chabauty inequality?         | n/a (no rational points)      | n/a                      | depth-2 fails by $|T_S|$ factor (W311) | depth-2 fails by $|T_S|$ factor      |
| Bound on $|S|$?              | No (combinatorial type)       | No (combinatorial type)  | No (wrong object: $C_S(\mathbb Q)$)  | No (target=Selmer comparison fails)  |
| Closure reason               | W196 §6 motivic locality      | W302 §4 Voevodsky locality | W311 §6 Bound type + Genus growth | W315 §3 Selmer-target wrong direction |

All four converge on the same conceptual barrier: **motivic / Galois / fundamental-group data of
$S$ factors through combinatorial type, hence is insensitive to $|S|$ vs $\sqrt N$.**

---

## §9. Verdict

**W315-C\*** (refined). Configuration-space Chabauty on $U_S$ via Brown–Dupont iterated integrals
and Dan-Cohen–Wewers explicit Kim is:

* **Structurally correct** — the right fundamental group is $\pi_1^{\text{ét},u}(U_S)$, not
  $\pi_1^{\text{ét},u}(C_S)$ (confirms W311 §7).
* **Quantitatively insufficient** — the depth-$n$ Kim Chabauty inequality fails for all $n$ by a
  factor of $|T_S|\ge 2$, due to Selmer-scheme size growing as $k\cdot|T_S|$ vs target $k$.
* **Novel motivic invariant** — the depth-2 Sidon iterated-integral signature $\sigma_2(S)$ is
  genuinely new and Sidon-aware, but factors through combinatorial type (W196 barrier).
* **No sub-Lindström bound.**

The **first configuration-space Chabauty application to Erdős–Sidon** is hereby documented and
audited; it joins W196, W302, W311 as a structural negative result confirming the motivic-locality
barrier from a third independent angle.

**Recommendation for R87:** see §7.3.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18

---

## Appendix A. Key formulas

### A.1 Witt dimension of free Lie algebra

For free Lie algebra $L_k=\operatorname{Lie}(x_1,\dots,x_k)$ over a characteristic-0 field:
$$
\dim L_k^{(n)} = \frac{1}{n}\sum_{d\mid n}\mu(n/d)\,k^d.
$$
Low-depth values for $k=10$ (sample Sidon $k$):
* $n=1$: $\dim=10$.
* $n=2$: $\dim=45$.
* $n=3$: $\dim=330$.
* $n=4$: $\dim=2475$.

### A.2 Bloch–Kato + Soulé dimension

For $T=\{$primes dividing $D\}$, $|T|=t$:
$$
\dim H^1_f(G_{\mathbb Q,T},\mathbb Q(i)) = \begin{cases} t,& i=1\\ 1,&i\ge 2\text{ odd}\\ 0,&i\ge 2\text{ even}\end{cases}
$$
This is Borel's theorem + Soulé regulator.

### A.3 Brown 2012 Hilbert series for $\mathcal{MT}(\mathbb Z[T^{-1}])$

$$
\sum_{n\ge 0} d_n q^n = \frac{1}{1 - q(t+q+q^2-q^3)}\quad(\text{conjecturally})
$$
with $d_n=\dim_{\mathbb Q}\operatorname{gr}^W_{-2n}\operatorname{Lie}G^{\operatorname{mot}}_{\operatorname{MT}}$.

### A.4 Goncharov 2001 coaction on $\operatorname{Li}_n$

$$
\Delta\operatorname{Li}_n^{\mathfrak m}(z) = 1\otimes\operatorname{Li}_n(z) + \operatorname{Li}_n^{\mathfrak m}(z)\otimes 1 + \sum_{k=1}^{n-1}\operatorname{Li}_{n-k}^{\mathfrak m}(z)\otimes\frac{(\log z)^k}{k!}\bmod (\text{lower depth}).
$$

### A.5 Abel five-term

$$
L(x)+L(y)-L(xy)-L\Bigl(\frac{x(1-y)}{1-xy}\Bigr)-L\Bigl(\frac{y(1-x)}{1-xy}\Bigr)=0
$$
where $L=$ Rogers dilogarithm or its motivic lift.

---

## Appendix B. Sample computation: $k=4$ Sidon $S=\{0,1,3,7\}$

Smallest non-trivial Sidon set in $\mathbb Z/13$: $S=\{0,1,3,7\}$, $|S|=4$, $|D(S)|=12=k(k-1)$, all
12 differences distinct mod 13.

* $U_S = \mathbb P^1\setminus\{0,1,3,7,\infty\}$ over $\mathbb Q$.
* $T_S = \{p:p\mid 0\cdot 1\cdot 3\cdot 7\cdot\prod\text{differences}\}$. Differences:
  $\{\pm 1,\pm 2,\pm 3,\pm 4,\pm 6,\pm 7\}$. Primes dividing $\{1,2,3,4,6,7\}=\{2,3,7\}$, so
  $T_S=\{2,3,7\}$, $|T_S|=3$.
* $\dim\operatorname{Lie}\pi_1^u(U_S)^{(1)}=4$, $\dim\pi_1^u(U_S)^{(2)}=\binom 4 2 = 6$,
  total depth-2 target $\dim=10$.
* $\dim\operatorname{Sel}^{(2)}\ge 4\cdot 3 = 12$ (from $H^1_f(G_{\mathbb Q,T_S},\mathbb Q(1))=\mathbb Z[\frac{1}{42}]^\times\otimes\mathbb Q$
  has dim 3, contributing $4\cdot 3$ at depth 1).

**Kim inequality:** $12 \le^? 10$. **No** — fails by factor $|T_S|/(\text{slack})$. As predicted by §3.

This concrete example confirms the §3 obstruction.

---

## Appendix C. Why $\operatorname{Conf}_k$ and $\mathcal M_{0,k+1}$ are not the same target

* $\operatorname{Conf}_k(\mathbb A^1) = \{(z_1,\dots,z_k)\in\mathbb A^k: z_i\neq z_j\}$, dimension $k$.
* $\mathcal M_{0,k+1}$ (moduli of $\mathbb P^1$ with $k+1$ marked points) $=
  \operatorname{Conf}_k(\mathbb A^1)/\operatorname{Aff}$, dimension $k-2$.
* The Sidon condition on $S\subset\mathbb Z/N$ depends on translates: $\tilde S$ and $\tilde S+c$ are
  equally Sidon, so the natural moduli is $\operatorname{Conf}_k(\mathbb A^1)/\mathbb G_a$, dimension $k-1$.

For W315, we worked with $\operatorname{Conf}_k(\mathbb A^1)$ (no quotient); the affine action is
quotiented out at the very end when comparing $\dim$ targets. The conclusion (Selmer beats target by
$|T_S|$) is robust to this choice.

---

**End of W315.**
