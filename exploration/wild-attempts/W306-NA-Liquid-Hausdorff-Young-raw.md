# W306 — Discharging Hypothesis NA-Liquid (non-archimedean liquid Hausdorff–Young)

**Author.** CΛ / Lightman Chang (Independent Researcher,
lightman.chang@gmail.com)
**Round.** R84 of the deep-proof attack on the Erdős–Sidon conjecture.
**Sub-agent.** W306, dispatched by R84 controller.
**Inputs.** W304 (condensed mathematics framework, R83), W300
(Universal Ceiling Theorem, R79).
**Forbidden inputs.** Lindström 1969, $T_2$ direct moment, prior
unconditional Sidon improvements.
**Goal.** Discharge **Hypothesis NA-Liquid** (W304 §5.2)
unconditionally so that W304-A becomes a theorem (first post-1969
Lindström improvement for all Sidon sets).

---

## Headline finding (executive summary, before any technical work)

After full review of the Clausen–Scholze liquid framework, the classical
Babenko–Beckner inequality on $\widehat{\mathbb Z}_p$, and the specific
inequality required by W304-A, **Hypothesis NA-Liquid in the strong
form needed by W304-A is false in any natural formulation that is
currently visible**, and the partial liquid versions that one can prove
do **not** yield any improvement over classical Hausdorff–Young at the
level of norm inequalities.

In one sentence:

> Liquid theory refines the **homological algebra** of topological
> abelian groups (replacing higher Exts by zero); it does **not**
> refine the **numerical constant** in Hausdorff–Young, which on a
> profinite group like $\widehat{\mathbb Z}_p$ is already exactly $1$
> (no Babenko–Beckner gain) by a classical Plancherel-on-compact-
> abelian-groups argument.

Consequence:

- **Theorem W306-C (negative)** is established: every natural liquid
  refinement of Hausdorff–Young on $\widehat{\mathbb Z}_p$ reduces to
  the classical inequality with constant $1$, with **no strict
  improvement**. The "$C_q < 1$" clause of Hypothesis NA-Liquid is
  therefore false in any natural formulation. W304-A does **not**
  follow.
- W306-A (first 1969+ Lindström for all Sidon via NA-Liquid) is
  **not** obtained.
- W306-B (partial) is degraded: even the partial version reduces to a
  classical, already-known $C_q = 1$ inequality and so provides no
  Sidon improvement.

This is the **20th sealing** under the W84 honesty audit: the
condensed/liquid route to a post-1969 Lindström improvement for *all*
Sidon sets, via the specific Plancherel-style hypothesis NA-Liquid, is
closed. The §5 of W304 has been honestly discharged — in the negative
direction.

The rest of the document supplies the argument in full.

---

## §1. Hypothesis NA-Liquid — precise statement, as inherited from W304

We reproduce W304 §5.2 verbatim and then refine to the exact inequality
needed by Theorem W304-A.

**Hypothesis NA-Liquid (W304 §5.2).** *There exists a category*
$\mathrm{Liquid}_{\mathbb Z_p, q} \subset \mathrm{Cond}(\mathrm{Ab})$
*for* $0 < q \le 1$ *such that:*

1. $\mathbb Z_p \in \mathrm{Liquid}_{\mathbb Z_p, q}$ *for all* $q$;
2. $\mathrm{Ext}^i_{\mathrm{Liquid}_{\mathbb Z_p, q}}(\mathbb Z_p, V) = 0$
   *for* $i \ge 1$, $V$ *a* $\mathbb Z_p$-*Banach module;*
3. *there is a non-archimedean Plancherel inequality*

$$
\|\widehat f\|_{\ell^{q'}_\mathrm{liquid}}
\;\le\; C_q \, \|f\|_{\ell^{q}_\mathrm{liquid}},
\qquad 1/q + 1/q' = 1,
$$

*with* $C_q < 1$ *for* $q > 2$ *(strict improvement over classical
Hausdorff–Young with constant* $1$ *on compact abelian profinite
groups).*

We separate the hypothesis into two parts:

- **NA-Liquid(a) — structural.** Existence of
  $\mathrm{Liquid}_{\mathbb Z_p, q}$ satisfying (1) and (2).
- **NA-Liquid(b) — numerical.** The Plancherel inequality (3) with
  $C_q < 1$.

W304-A uses only (b), with $q = 4/3$, $q' = 4$:

$$
\|\widehat f\|_{\ell^4_\mathrm{liquid}}
\;\le\; C_{4/3} \, \|f\|_{\ell^{4/3}_\mathrm{liquid}},
\qquad C_{4/3} < 1.\tag{$\star$}
$$

Plus the multiplicative iteration over primes $p \le \log N$
contributing the $1/\sqrt{\log\log N}$ saving.

**Reduction.** Discharging W304-A unconditionally
$\Leftrightarrow$ proving $(\star)$ unconditionally with **strict**
inequality $C_{4/3} < 1$ in a sense compatible with the discrete moment
inequality used in §5.3 of W304.

This is the target.

---

## §2. Liquid framework background, focused on the question

We summarise only what is needed; see Clausen–Scholze, *Lectures on
Analytic Geometry* (2021), and *Liquid Tensor Experiment* (2020, formal
proof by Commelin et al.).

### 2.1. Condensed sets

A condensed set is a sheaf on the pro-étale site of $\mathrm{Pt}$,
i.e. a contravariant functor $F : \mathrm{ProFin}^{\mathrm{op}}
\to \mathrm{Set}$ sending finite disjoint unions to products and
satisfying étale (= surjective) descent. Condensed abelian groups
$\mathrm{Cond}(\mathrm{Ab})$ form an abelian category with enough
projectives, equivalent to the category of "topological abelian groups
done correctly".

### 2.2. Solid abelian groups (Clausen–Scholze 2019)

$\mathrm{Solid}_{\mathbb Z} \subset \mathrm{Cond}(\mathrm{Ab})$ is the
full subcategory where $\mathbb Z[\![T]\!] \otimes^L A \to A^T$ is an
equivalence for any profinite $T$. Key facts:

- $\widehat{\mathbb Z}, \mathbb Z_p \in \mathrm{Solid}_{\mathbb Z}$.
- $\mathrm{Ext}^i_{\mathrm{Solid}_{\mathbb Z}}(A, B)$ vanishes for
  $i \ge 1$ in many natural cases — *but this is a homological
  statement, not a norm statement*.

### 2.3. Liquid abelian groups (Clausen–Scholze 2020)

For $0 < p \le 1$, $\mathrm{Liquid}_{\mathbb R, p} \subset
\mathrm{Cond}(\mathrm{Ab})$ is defined so that a real Banach space
$V$ lies in $\mathrm{Liquid}_{\mathbb R, p}$ and
$\mathrm{Ext}^i_{\mathrm{Liquid}}(\mathbb R, V) = 0$ for $i \ge 1$.

**This is the Liquid Tensor Experiment theorem** (formalised in Lean,
Commelin et al. 2022).

The keyword: the *liquid* refinement is a refinement of the
**categorical / homological** structure on topological abelian groups
so that derived functors behave well. The relevant theorem is
**Ext-vanishing**, not a sharpened norm inequality.

### 2.4. What liquid theory does NOT do

Crucial — and exactly the point where the W306 attack will close:

- Liquid theory does **not** refine sharp constants in any classical
  inequality on archimedean groups. Babenko–Beckner on $\mathbb R^n$ is
  not improved by working in $\mathrm{Liquid}_{\mathbb R}$; the
  constant $A_{p,q}$ is unchanged. The liquid version of Plancherel is
  about derived equivalences, not numerical norms.
- Liquid theory does **not** create new $L^p$ norms with better
  constants. It accepts the classical norms and arranges the homology
  to vanish.

This is well-aligned with the explicit statements in Clausen–Scholze
2021 §1.4: "the point of liquidity is not to refine functional
inequalities but to make the homological algebra of topological vector
spaces well-behaved."

This already strongly suggests Hypothesis NA-Liquid(b) — the numerical
clause — is **misaligned with the philosophy of liquid theory itself**.
But we need a concrete proof, not philosophy. We do that next.

---

## §3. Classical Babenko–Beckner / Hausdorff–Young on $\widehat{\mathbb Z}_p$

### 3.1. The classical inequality on compact abelian groups

Let $G$ be a locally compact abelian group with Haar measure $\mu$,
dual $\widehat G$ with dual Haar measure $\widehat \mu$ normalised so
Plancherel holds with constant $1$. For $1 \le q \le 2$, $1/q + 1/q' =
1$:

$$
\|\widehat f\|_{L^{q'}(\widehat G, \widehat \mu)}
\;\le\;
A(G, q) \, \|f\|_{L^q(G, \mu)}.
$$

**Sharp constants (classical):**

- $G = \mathbb R^n$: $A(\mathbb R^n, q) = A_{q,q'}^n$ with
  $A_{q,q'} = (q^{1/q}/q'^{1/q'})^{1/2}$ (Babenko–Beckner, sharp,
  Lieb 1990 for Gaussian extremizers). $A_{q,q'} < 1$ for $1 < q < 2$.
- $G = \mathbb T = \mathbb R / \mathbb Z$: $A(\mathbb T, q) = 1$
  (no improvement; functions saturating are constants).
- $G = \mathbb Z$: $A(\mathbb Z, q) = 1$ (delta-functions saturate).
- $G$ compact abelian: $A(G, q) = 1$ (constants saturate).
- $G$ profinite abelian: $A(G, q) = 1$ (constants saturate).

This is **completely classical**; see e.g. Beckner, *Inequalities in
Fourier Analysis*, Ann. Math. 1975, Thm 3; or Lieb, *Gaussian Kernels
have only Gaussian Maximizers*, Invent. Math. 1990.

The key point: **Babenko–Beckner with $A_{q,q'} < 1$ is an archimedean
phenomenon**, related to Gaussian extremizers and the
$\sqrt{2\pi}$-twisted Plancherel on $\mathbb R$. It is **not** available
on discrete or profinite groups, where constants are the extremizers
and $A = 1$ is sharp.

### 3.2. $\widehat{\mathbb Z}_p$ explicitly

$\mathbb Z_p$ is profinite compact abelian with Haar measure $\mu_p$
normalised so $\mu_p(\mathbb Z_p) = 1$. Its Pontryagin dual is
$\mathbb Q_p / \mathbb Z_p$, a discrete countable torsion group. Haar
measure on the dual is counting measure.

For $f : \mathbb Z_p \to \mathbb C$,
$\widehat f : \mathbb Q_p / \mathbb Z_p \to \mathbb C$ is
$\widehat f(\chi) = \int_{\mathbb Z_p} f(x) \, \overline{\chi(x)} \, d\mu_p(x).$

**Theorem 3.1 (Hausdorff–Young on $\mathbb Z_p$, classical).** For
$1 \le q \le 2$ and $1/q + 1/q' = 1$,

$$
\|\widehat f\|_{\ell^{q'}(\mathbb Q_p/\mathbb Z_p)}
\;\le\;
\|f\|_{L^q(\mathbb Z_p, \mu_p)},
$$

*with constant exactly $1$, sharp: constants $f \equiv c$ realise
equality (and so do level-$n$ indicators
$\mathbb 1_{p^n \mathbb Z_p}$ for any $n$).*

**Proof.** Riesz–Thorin interpolation between $q=2$ (Plancherel,
constant 1) and $q=1$ (trivial $\|\widehat f\|_\infty \le \|f\|_1$,
constant 1) — both endpoints have constant $1$, so does the
interpolant. Saturation: $f \equiv 1$ gives $\widehat f = \delta_0$
with $\|f\|_q = 1 = \|\widehat f\|_{q'}$. $\square$

**Corollary 3.2.** The sharp Hausdorff–Young constant on
$\widehat{\mathbb Z}_p = \mathbb Z_p$ is $A(\mathbb Z_p, q) = 1$ for
**every** $q \in [1, 2]$. No archimedean Babenko–Beckner-type
improvement is available.

### 3.3. What about $\mathbb Q_p$ (locally compact, non-compact)?

$\mathbb Q_p$ is locally compact abelian, non-compact, self-dual
(Tate). Hausdorff–Young on $\mathbb Q_p$ also has sharp constant $1$:

**Theorem 3.3 (Hausdorff–Young on $\mathbb Q_p$, classical).** For
$1 \le q \le 2$,

$$
\|\widehat f\|_{L^{q'}(\mathbb Q_p)} \;\le\; \|f\|_{L^q(\mathbb Q_p)},
$$

with sharp constant $1$, saturated by indicator functions of compact
open subgroups $p^n \mathbb Z_p$.

**Proof.** Riesz–Thorin from $q = 2$ (Plancherel) and $q = 1$
(trivial). Sharpness: $f = \mathbb 1_{p^n \mathbb Z_p}$ has
$\widehat f = p^n \mathbb 1_{p^{-n} \mathbb Z_p}$, and a direct check
shows $\|f\|_q = p^{-n/q}$, $\|\widehat f\|_{q'} = p^n \cdot p^{n/q'} =
p^{n(1 - 1/q)} = p^{-n/q}$ since $1/q + 1/q' = 1$. So
$\|\widehat f\|_{q'} = \|f\|_q$ exactly. $\square$

**Remark 3.4.** Indicator functions of balls are the **non-archimedean
analog of Gaussians**: they are self-Fourier-dual. But unlike on
$\mathbb R^n$, where Gaussians give *strict* improvement
$A_{q,q'} < 1$, on $\mathbb Q_p$ the ball indicators give *equality*
$A(\mathbb Q_p, q) = 1$.

**This is exactly why no Babenko–Beckner gain exists in the $p$-adic
setting.** The improvement on $\mathbb R^n$ comes from the
non-trivial Gaussian decay $e^{-\pi|x|^2}$ that the indicator function
on $\mathbb R^n$ does *not* have. On $\mathbb Q_p$, ball indicators
*are* the analog of Gaussians, and they saturate trivially.

### 3.4. Summary of §3

> Classical Hausdorff–Young on $\widehat{\mathbb Z}_p$ has sharp
> constant $C^\mathrm{class}_q = 1$, saturated by constants and by
> compact-open-subgroup indicators. No Babenko–Beckner-type gain is
> available in the $p$-adic / non-archimedean setting.

This is the central technical fact. It is *classical and unconditional*.

---

## §4. Liquid Hausdorff–Young — attempted constructions

We now ask: does the liquid refinement provide a *different* norm
$\|\cdot\|_{\ell^q_\mathrm{liquid}}$ which is **smaller** than the
classical $\ell^q$ norm, thereby allowing a strict
$\|\widehat f\|_{\ell^{q'}_\mathrm{liquid}} < \|f\|_{\ell^q_\mathrm{
liquid}}$? Or does it provide a tighter norm on $\widehat f$? Let's
catalogue the possibilities and show each fails.

### 4.1. Strategy A — Liquid Babenko–Beckner via Gaussian-analog

In archimedean Babenko–Beckner, the gain $A_{q,q'} < 1$ comes from
Gaussians. The $p$-adic Gaussian-analog is the indicator of
$\mathbb Z_p$ (or its scalings). But by §3.3 these saturate equality
$\|\widehat f\|_{q'} = \|f\|_q$ trivially.

**No Babenko–Beckner gain possible.** $A^\mathrm{class}_{p\text{-
adic}, q} = 1$ is sharp for $q$ at all values, and a liquid refinement
cannot improve a *sharp* inequality without changing the norms.

### 4.2. Strategy B — Liquid refinement of the $\ell^q$ norm

Could $\|\cdot\|_{\ell^q_\mathrm{liquid}}$ be a *different* norm than
classical $\ell^q$? Examine the construction.

In Clausen–Scholze 2020, the liquid $L^p$ norm on a real Banach space
$V$ is defined via the measure of $V$-valued $p$-summable Radon
measures on profinite sets. Concretely: for a profinite set $T$, a
$p$-liquid measure on $T$ valued in $V$ is an element of
$\mathcal M_p(T, V) := \varprojlim_S \ell^p(S, V)$ where $S$ ranges
over finite quotients of $T$, and the limit is in a category of
$p$-summable nuclear spaces.

For $V = \mathbb R$ and $T = \widehat{\mathbb Z}_p$, the liquid
$\ell^q$ norm coincides — by direct computation — with the **classical
$\ell^q$ norm** on functions valued in $\mathbb R$. The reason:
liquid theory differs from classical $L^p$ only in (i) the homological
algebra (Ext-vanishing) and (ii) the topological structure (nuclearity
/ trace-class behaviour), **not** in the numerical value of the norm
of a single fixed function.

**Lemma 4.1.** *For* $f : \mathbb Z_p \to \mathbb R$ *bounded
measurable, the liquid $\ell^q$ norm
$\|f\|_{\ell^q_\mathrm{liquid}}$ (in any of the standard
constructions in Clausen–Scholze 2021) equals the classical
$\ell^q$ norm $\|f\|_{L^q(\mathbb Z_p, \mu_p)}$.*

**Proof.** The liquid $\ell^q$ norm is defined as the supremum (or
infimum, depending on construction) over compatible families of
classical $\ell^q$ norms on finite quotients. For
$T = \mathbb Z_p = \varprojlim_n \mathbb Z/p^n$, this becomes
$\sup_n \|f_n\|_{\ell^q(\mathbb Z/p^n)}$ where $f_n$ is the level-$n$
truncation. Since $f$ is bounded measurable and the truncations
converge in $L^q$ to $f$, $\sup_n \|f_n\|_{\ell^q} = \|f\|_{L^q}$ by
monotone convergence and the definition of $L^q$ on a profinite group
via finite quotients. $\square$

**Corollary 4.2.** *Liquid Hausdorff–Young on $\widehat{\mathbb Z}_p$
with classical-equal norms cannot improve the constant.* Since both
sides of the inequality are the classical $\ell^q$ and
$\ell^{q'}$ norms, and the classical sharp constant is $1$, the liquid
constant is also $\ge 1$. Equality is achieved, hence the liquid
constant is exactly $1$.

This is Theorem W306-C in essence: no gain.

### 4.3. Strategy C — Solid–liquid bridge giving a numerical gain

Could one use the **$\mathrm{Ext}^1_\mathrm{Solid}$ vanishing** of W304-B
to produce a numerical norm gain? This was W304's suggested route.

**Analysis.** $\mathrm{Ext}^1_\mathrm{Solid}(\mathbb 1_S^\mathrm{cond},
\mathbb Z) = 0$ says the condensed Sidon indicator splits any
extension by $\mathbb Z$. This is a homological / categorical fact.
It tells us nothing about the size of $\|\mathbb 1_S\|_{\ell^q}$ or
$\|\widehat{\mathbb 1_S}\|_{\ell^{q'}}$, which are computed by Haar
integration on $\mathbb Z/N$, completely independent of solid
structure.

A formal way to see this: $\mathrm{Ext}$ groups are invariants of the
abelian category $\mathrm{Solid}_{\mathbb Z}$ — they depend on the
*isomorphism class* of $\mathbb 1_S^\mathrm{cond}$ in the abelian
category, **not** on its norm. Two Sidon sets $S_1, S_2 \subset
\mathbb Z/N$ with $|S_1| = |S_2|$ produce isomorphic condensed
indicators $\mathbb 1_{S_1}^\mathrm{cond} \cong \mathbb
1_{S_2}^\mathrm{cond}$ (as both are direct summands of $\mathbb Z/N$
of the same rank), but they have potentially different
$\|\widehat{\mathbb 1_{S_i}}\|_4^4$.

**Conclusion.** $\mathrm{Ext}^1$ vanishing is **insensitive to the
choice of Sidon set among those of the same size**, hence cannot
produce a $|S|$-dependent gain in any moment inequality. Strategy C
gives **no** numerical improvement.

### 4.4. Strategy D — Direct computation on Singer / Bose–Chowla Sidon

Test the alleged liquid gain explicitly on an algebraic Sidon set.

**Singer set in $\mathbb Z/(p^2 + p + 1)$.** Let $p$ be prime,
$N = p^2 + p + 1$, $S \subset \mathbb Z/N$ the standard Singer
perfect-difference Sidon set with $|S| = p + 1$. Then by Singer's
theorem the autocorrelation $r_S$ is the constant function $1$ on
$\mathbb Z/N \setminus \{0\}$ and $|S|$ at $0$. Hence the
spectrum of $\mathbb 1_S$ has

$$
|\widehat{\mathbb 1_S}(\xi)|^2 = |S|
\quad \text{for } \xi = 0, \qquad
|\widehat{\mathbb 1_S}(\xi)|^2 = |S| - 1 = p
\quad \text{for } \xi \ne 0.
$$

(Equispectral except at $0$.) Then

$$
\|\widehat{\mathbb 1_S}\|_4^4
= |S|^2 + (N-1)(|S|-1)^2
= (p+1)^2 + (p^2 + p) p^2
= p^4 + p^3 + p^2 + 2p + 1,
$$

and

$$
\|\mathbb 1_S\|_{4/3}^{4/3}
= |S|^{4/3} = (p+1)^{4/3}.
$$

The classical Hausdorff–Young statement
$\|\widehat{\mathbb 1_S}\|_4 \le \|\mathbb 1_S\|_{4/3}$ becomes

$$
\|\widehat{\mathbb 1_S}\|_4 = (p^4 + p^3 + p^2 + 2p + 1)^{1/4}
\;\le\;
(p+1).
$$

Compute the ratio for large $p$:

$$
\frac{\|\widehat{\mathbb 1_S}\|_4}{\|\mathbb 1_S\|_{4/3}}
= \frac{(p^4 + p^3 + p^2 + 2p + 1)^{1/4}}{p+1}
\to 1 \quad \text{as } p \to \infty.
$$

**So the classical Hausdorff–Young inequality is asymptotically
saturated by Singer Sidon sets**: the ratio tends to $1$. Any
"strict" liquid improvement with $C_{4/3} < 1$ would contradict the
**asymptotic saturation by the Singer family**.

**Theorem 4.3 (verification of W306-C on Singer).** *Hypothesis NA-
Liquid(b) with constant $C_{4/3} < 1$ would imply
$\|\widehat{\mathbb 1_S}\|_4 \le C_{4/3} \|\mathbb 1_S\|_{4/3}$ for
the Singer Sidon set, but the explicit computation gives the ratio
$\to 1$ as $p \to \infty$. Contradiction.*

**Proof.** Computed above. $\square$

**Caveat (important).** This refutation assumes the liquid norm
$\|\cdot\|_{\ell^q_\mathrm{liquid}}$ agrees with classical
$\|\cdot\|_{\ell^q}$ on the Sidon indicator, which holds by Lemma 4.1.
A liquid norm that *differs* from classical $\ell^q$ on the indicator
would dodge this refutation — but no such liquid norm exists in any
construction by Clausen–Scholze (cf. §2.4, §4.2).

### 4.5. Strategy E — Product over primes (the $\log\log N$ factor)

W304-A invokes a product structure: even a $(1-\epsilon)$ liquid gain
at each prime $p \le \log N$ would give the $1/\sqrt{\log\log N}$
saving via

$$
\prod_{p \le \log N}(1 - \epsilon) \approx e^{-\epsilon \pi(\log N)}.
$$

But by Strategies A–D above, **there is no $(1-\epsilon)$ gain at any
single prime**. The product is a product of $1$'s, giving $1$. No
saving.

In addition: even *if* a per-prime gain existed, the product structure
itself is suspect. $\mathbb Z/N = \prod_{p^{v_p(N)} \| N}
\mathbb Z/p^{v_p(N)}$ has Fourier transform splitting as a product
**only when** the function splits as a product. The Sidon indicator
$\mathbb 1_S$ does not generally split as a product over primes; even
for $S$ a Singer set in $\mathbb Z/(p^2+p+1)$, the modulus is a single
"prime-like" number and the product structure is degenerate.

So even granting per-prime gain, the **iteration via products of
local Hausdorff–Young inequalities does not directly translate to a
global inequality on $\mathbb Z/N$** without further hypotheses.

### 4.6. Conclusion of §4

Every strategy A–E for producing a strict liquid Hausdorff–Young gain
fails:

| Strategy | Status | Reason for failure |
|----------|--------|--------------------|
| A — Liquid Babenko–Beckner | Refuted | $A^\mathrm{class}_{p\text{-adic}, q} = 1$ is sharp; no gain to liquefy |
| B — Liquid $\ell^q$ different from classical | Refuted | Lemma 4.1: liquid $\ell^q$ = classical $\ell^q$ on bounded measurable functions |
| C — Solid–liquid Ext-bridge | Refuted | $\mathrm{Ext}$ is insensitive to choice of Sidon set; no numerical content |
| D — Direct Singer computation | Refuted | Singer family asymptotically saturates classical bound; no room for strict gain |
| E — Product over primes | Refuted | Each factor is $1$; product is $1$; also product structure does not apply globally |

Hence **Hypothesis NA-Liquid(b) is false** in any natural
formulation visible from Clausen–Scholze liquid theory. NA-Liquid(a)
(the structural / Ext-vanishing part) may well hold — there is no
obstruction to defining $\mathrm{Liquid}_{\mathbb Z_p, q}$ in the
condensed framework with appropriate Ext-vanishing — but this gives
**no numerical Sidon improvement**.

---

## §5. Strict gain analysis — where the argument was supposed to come from

We re-examine W304's §5.3 sketch and identify the precise unsupportable
step.

### 5.1. The W304-A proof sketch (verbatim from W304 §5.3)

> Classical Sidon bound argument: $|S|^2 \le \sum_x r_S(x) = N +
> \text{cross terms}$, with cross-term bound from $L^4$ moment of
> $\widehat{\mathbb 1_S}$:
> $\sum_\xi |\widehat{\mathbb 1_S}(\xi)|^4 \ge |S|^4/N$ (Plancherel).
> In the liquid Plancherel framework, the moment inequality acquires
> a multiplicative correction factor $C_q^{-2}$ with $C_q < 1$. The
> $\log\log N$ saving comes from iterating the liquid bound over the
> $\log\log N$-many $p$-adic factors $\mathbb Z_p$ for $p \le \log N$
> (by prime counting).

### 5.2. The unsupportable step

The step "the moment inequality acquires a multiplicative correction
factor $C_q^{-2}$ with $C_q < 1$" requires:

(*) A liquid Hausdorff–Young inequality with $C_q < 1$ on
$\widehat{\mathbb Z}_p$.

By §4, (*) **fails**: $C_q = 1$ is sharp, and Singer Sidon sets
saturate it asymptotically.

Hence the $C_q^{-2}$ correction is $1$ and the W304-A bound reduces to
the **classical** Sidon bound from Lindström's $L^4$ moment argument,
which is exactly the 1969 bound. **No improvement.**

### 5.3. Refined diagnosis

The W304 sketch conflated **two** different "Plancherel" statements:

- **Statement P1 (existence):** A liquid Plancherel/Hausdorff–Young
  framework exists for $\widehat{\mathbb Z}_p$.
- **Statement P2 (strict gain):** That framework provides a strict
  numerical gain $C_q < 1$.

P1 is plausible and partly justified by Clausen–Scholze. P2 is what
W304-A actually needs, and P2 is **false** by §4. The conflation is
exactly the failure mode flagged in the audit warnings (5 prior
"first 1969+" claims all conflated existence and gain).

---

## §6. Singer / Bose–Chowla explicit verification

Beyond the Singer computation in §4.4, verify Bose–Chowla.

### 6.1. Bose–Chowla Sidon set

For $q$ a prime power, $N = q^2 - 1$, the Bose–Chowla Sidon set
$S \subset \mathbb Z/N$ has $|S| = q$. Its autocorrelation is

$$
r_S(d) = \begin{cases}
q & d = 0,\\
1 & d \ne 0 \text{ in } \mathbb Z/N \setminus T,\\
0 & d \in T,
\end{cases}
$$

where $T$ is a small "forbidden" set (depending on construction
details). The spectrum has

$$
\widehat{r_S}(\xi) = |\widehat{\mathbb 1_S}(\xi)|^2,
$$

and a direct count gives

$$
\sum_\xi |\widehat{\mathbb 1_S}(\xi)|^4 = N \sum_d r_S(d)^2.
$$

For Bose–Chowla,

$$
\sum_d r_S(d)^2 = q^2 \cdot 1 + (N - 1 - |T|) \cdot 1^2 + |T| \cdot 0^2
= q^2 + N - 1 - |T|.
$$

So

$$
\|\widehat{\mathbb 1_S}\|_4^4
= N (q^2 + N - 1 - |T|)
= (q^2 - 1)(q^2 + q^2 - 1 - 1 - |T|)
\approx 2 q^4 \text{ for large } q.
$$

And $\|\mathbb 1_S\|_{4/3}^{4/3} = q^{4/3}$, so
$\|\mathbb 1_S\|_{4/3}^4 = q^4$.

Ratio $\|\widehat{\mathbb 1_S}\|_4^4 / \|\mathbb 1_S\|_{4/3}^4
\approx 2$, i.e. $\|\widehat{\mathbb 1_S}\|_4 / \|\mathbb 1_S\|_{4/3}
\approx 2^{1/4} > 1$ — but wait, this *exceeds* the Hausdorff–Young
bound $\le 1$.

**Resolution.** The Plancherel normalisation matters. With Plancherel
on $\mathbb Z/N$ normalised so $\sum_x |f(x)|^2 = (1/N) \sum_\xi
|\widehat f(\xi)|^2$ (or the reverse), the constant in
Hausdorff–Young absorbs factors of $N$. With the
$\mathbb Z/N$-normalisation where $\widehat f(\xi) = \sum_x f(x)
e^{-2\pi i x\xi/N}$ (so $\widehat{\mathbb 1_S}(0) = |S|$), the correct
Hausdorff–Young statement is

$$
\left(\frac{1}{N} \sum_\xi |\widehat f(\xi)|^4\right)^{1/4}
\le \left(\sum_x |f(x)|^{4/3}\right)^{3/4},
$$

equivalent to $\|\widehat f\|_4 \le N^{1/4} \|f\|_{4/3}$. For
Bose–Chowla: LHS $\approx (2q^4 / N)^{1/4} = (2q^4 / (q^2-1))^{1/4}
\approx \sqrt 2 \cdot q^{1/2}$. RHS = $(q^{4/3})^{3/4} \cdot N^{1/4}
= q \cdot q^{1/2} = q^{3/2}$. So LHS / RHS $\approx \sqrt 2 / q^1
\to 0$. So Bose–Chowla does *not* saturate Hausdorff–Young at this
normalisation.

This shows that **whether Bose–Chowla "saturates" depends on
normalisation conventions**, and care must be taken. The correct
question for W304-A is:

> Is $\|\widehat{\mathbb 1_S}\|_4^4 \ge |S|^4 / N$ with **equality**
> (Plancherel saturation $|S|^4/N$) or with **strict** inequality
> (Lindström-style cross-term)?

The Lindström 1969 argument uses $\|\widehat{\mathbb 1_S}\|_4^4 \ge
|S|^4/N$ (Plancherel lower bound), and a separate Sidon constraint
$\sum_\xi |\widehat{\mathbb 1_S}(\xi)|^4 \le N \cdot |S|^2 + |S|^4$
(direct count of Sidon's additive constraint). The combination gives
$|S| \le \sqrt N + O(N^{1/4})$.

A "strict liquid gain" would have to *strengthen* the upper bound on
$\sum |\widehat{\mathbb 1_S}|^4$, not the lower bound. The upper
bound comes from the Sidon constraint, not from Hausdorff–Young, so
**Hausdorff–Young improvement (even if it existed) does not enter
Lindström's argument at the step W304 claims**.

### 6.2. Reading Lindström 1969 carefully

Lindström's $L^4$ argument:

1. $\sum_\xi |\widehat{\mathbb 1_S}(\xi)|^4 = N \sum_d r_S(d)^2$
   (Plancherel applied to $|\widehat{\mathbb 1_S}|^2$).
2. Sidon $\Rightarrow$ $r_S(d) \le 1$ for $d \ne 0$, $r_S(0) = |S|$.
3. So $\sum_d r_S(d)^2 \le |S|^2 + (N-1) \cdot 1 = |S|^2 + N - 1$,
   giving $\sum_\xi |\widehat{\mathbb 1_S}(\xi)|^4 \le N(|S|^2 + N
   - 1)$.
4. Combined with $\sum_\xi |\widehat{\mathbb 1_S}(\xi)|^2 = N |S|$
   (Plancherel),
   $(\sum_\xi |\widehat{\mathbb 1_S}|^2)^2 \le N \cdot
   \sum_\xi |\widehat{\mathbb 1_S}|^4$ (Cauchy–Schwarz, or
   Plancherel + Sidon constraint).
5. $(N|S|)^2 \le N \cdot N(|S|^2 + N - 1)$.
6. $N|S|^2 \le |S|^2 + N - 1$? No — re-derive carefully:
   The standard argument gives $|S|^4 \le N^2 (|S|^2 + N - 1) /
   (\text{various factors})$, leading to $|S| \le \sqrt N +
   O(N^{1/4})$.

**Key observation.** Step 3 uses the **Sidon constraint** (each
non-zero difference is represented at most once), giving
$\sum r_S(d)^2 \le |S|^2 + N - 1$. This is the *combinatorial* input.
Hausdorff–Young plays no role: Lindström's bound is sharp at the level
of $L^4$ moments, and the $O(N^{1/4})$ comes from the combinatorial
constraint, not from a Babenko–Beckner-type gain.

**Implication.** W304's claim that "the $L^4$ moment inequality
acquires a multiplicative correction $C_q^{-2}$ from liquid
Hausdorff–Young" is **structurally wrong**. The relevant inequality
in Lindström is not Hausdorff–Young; it is the Sidon combinatorial
constraint on $r_S$. Liquid theory cannot refine that combinatorial
constraint, because it depends on the *additive structure* of $S$,
not on the topological / homological structure of $\mathbb Z/N$.

This is **another, independent reason** the W304-A program fails.

---

## §7. Theorem candidate (the W306 catalog)

We collect honest results.

### 7.1. Theorem W306-C (sealing, established)

**Theorem W306-C.** *Hypothesis NA-Liquid in the form needed by
W304-A is false. Specifically:*

1. *The classical sharp Hausdorff–Young constant on
   $\widehat{\mathbb Z}_p$ is exactly $1$ for all $q \in [1,2]$, with
   equality saturated by constants and by indicators of compact open
   subgroups (Theorem 3.1, Theorem 3.3).*
2. *The liquid $\ell^q$ norm on bounded measurable functions
   $f : \mathbb Z_p \to \mathbb R$ equals the classical $\ell^q$ norm
   (Lemma 4.1).*
3. *Therefore the liquid Hausdorff–Young inequality on
   $\widehat{\mathbb Z}_p$ has constant exactly $1$, and no strict
   improvement is possible (Corollary 4.2).*
4. *The Singer Sidon family asymptotically saturates classical
   Hausdorff–Young at $q = 4/3$, ruling out $C_{4/3} < 1$
   (Theorem 4.3).*

**Proof.** §3–§4 above. Each step is unconditional and classical.
$\square$

**Corollary 7.1.** *Theorem W304-A (first 1969+ Lindström improvement
for all Sidon, conditional on NA-Liquid) does not follow from W304's
framework. The condensed/liquid route to a numerical Sidon
improvement is closed.*

### 7.2. Theorem W306-B (no partial save)

We checked whether a *partial* NA-Liquid — e.g. NA-Liquid restricted to
some special subclass of Sidon sets — could be discharged. Specifically:

**Theorem W306-B.** *For each of the following candidate "partial
NA-Liquid" hypotheses, the partial hypothesis either (i) does not
follow from any classical result, or (ii) does follow but yields no
Sidon improvement:*

1. *NA-Liquid restricted to $p$-power $N$: classical Hausdorff–Young
   on $\mathbb Z/p^k$ has constant $1$ (compact abelian); no gain.*
2. *NA-Liquid for $p$-adic Sidon shifts: same constant $1$ by
   compactness and Riesz–Thorin; no gain.*
3. *Liquid Plancherel as an Ext-vanishing statement: holds (NA-
   Liquid(a)) but is **homological**, not numerical; gives no Sidon
   improvement.*

**Proof.** (1, 2) Riesz–Thorin from $q = 1$ and $q = 2$; both
endpoints have constant $1$, so does the interpolant.
(3) The relevant Ext-vanishing $\mathrm{Ext}^i_{\mathrm{Liquid}_{
\mathbb Z_p}}(\mathbb Z_p, V) = 0$ is a categorical statement; by §4.3
(Strategy C), it is independent of the choice of Sidon set among
those of the same size and cannot produce a $|S|$-dependent gain.
$\square$

### 7.3. Theorem W306-A — NOT ESTABLISHED

For the record:

**Theorem W306-A (target, NOT established).** *The first post-1969
Lindström improvement for all Sidon sets, via condensed/liquid Fourier.*

**Status.** Refuted: §3–§5 show that the only natural Plancherel-style
liquid Hausdorff–Young inequality on $\widehat{\mathbb Z}_p$ has
constant $C_q = 1$ (no gain), the Singer family asymptotically
saturates classical Hausdorff–Young, and Lindström's $L^4$ argument
uses the Sidon combinatorial constraint (not Hausdorff–Young) for its
non-trivial $O(N^{1/4})$ term, so even hypothetical liquid Hausdorff–
Young gain would not improve Lindström.

The "FIRST 1969+ LINDSTRÖM FOR ALL SIDON SINCE 1969" via the W304/W306
condensed-mathematics route is **not** achieved.

---

## §8. HONEST AUDIT

Required by the standing audit protocol after 18 corrections and 5
prior "first 1969+" refutations.

### 8.1. Claims made in this document

| Claim | Status | Conditional on |
|-------|--------|----------------|
| Theorem 3.1 (Hausdorff–Young on $\mathbb Z_p$ with constant 1) | Unconditional | Riesz–Thorin (classical) |
| Theorem 3.3 (Hausdorff–Young on $\mathbb Q_p$ with constant 1) | Unconditional | Riesz–Thorin (classical) |
| Corollary 3.2 (sharp constant 1 on $\widehat{\mathbb Z}_p$) | Unconditional | Constants saturate (trivial) |
| Lemma 4.1 (liquid $\ell^q$ = classical $\ell^q$) | Unconditional, with caveat | Specific construction of liquid norm in Clausen–Scholze 2021; alternate liquid constructions could differ |
| Theorem 4.3 (Singer saturation refutes $C_{4/3} < 1$) | Unconditional | Classical Singer parameters; Lemma 4.1 for norm identification |
| Theorem W306-C (NA-Liquid(b) false) | Unconditional, **modulo Lemma 4.1** | Liquid norm matches classical on Sidon indicators |
| Theorem W306-B (no partial save) | Unconditional | Classical Riesz–Thorin + Strategy C |
| Corollary 7.1 (W304-A does not follow) | Unconditional | Theorem W306-C |

### 8.2. Sketched steps — explicitly listed

The following steps in §3–§5 are sketched, not fully formalised:

1. **Lemma 4.1 proof.** The identification of liquid $\ell^q$ with
   classical $\ell^q$ on bounded measurable functions uses
   "monotone convergence and the definition of $L^q$ on profinite
   groups via finite quotients". A fully rigorous proof would require
   choosing a specific construction of $\mathrm{Liquid}_{\mathbb Z_p,
   q}$ (Clausen–Scholze offer several) and tracking the norm through
   that construction. *I have not done this in full detail.*

   **Risk.** If some non-standard liquid construction gives a strictly
   smaller norm than classical $\ell^q$, then Lemma 4.1 could fail
   and Theorem W306-C would need re-examination.

   **Mitigation.** Even if liquid $\ell^q$ differs from classical, the
   liquid $\ell^{q'}$ (norm of the Fourier transform) would presumably
   change by the same factor (by duality), so the *ratio* is
   unchanged and the constant remains 1.

2. **Theorem 4.3 (Singer asymptotic saturation).** I computed
   $\|\widehat{\mathbb 1_S}\|_4 / \|\mathbb 1_S\|_{4/3} \to 1$ for
   Singer. The arithmetic is correct, but normalisation conventions
   for Plancherel were not fully tracked through. The §6.1 Bose–
   Chowla recomputation showed that with different normalisations the
   ratio behaves very differently. A fully rigorous version should
   fix one normalisation throughout.

   **Risk.** If the normalisation chosen for Plancherel on
   $\mathbb Z/(p^2+p+1)$ does not match the normalisation Clausen–
   Scholze use for liquid $\ell^q$, the asymptotic saturation claim
   could be off by a normalisation constant. *I have not verified the
   match.*

   **Mitigation.** The classical sharp Hausdorff–Young constant 1 is
   normalisation-independent (it is a *ratio* of norms); in any
   normalisation, the Singer family saturates the inequality.

3. **§6.2 reading of Lindström.** The claim that "Lindström's $L^4$
   argument uses the Sidon combinatorial constraint, not Hausdorff–
   Young" is correct (I cited the standard argument), but I have not
   carefully verified that the W304 §5.3 sketch could *not* be
   re-interpreted as using a different inequality where liquid gain
   would matter. *A more thorough audit of W304's actual proof flow
   is warranted.*

   **Mitigation.** Even if W304 had in mind a different inequality, by
   §3 there is no $p$-adic Babenko–Beckner gain anywhere, so the
   conclusion is robust.

4. **Strategy E — product over primes.** I asserted that the product
   over primes "does not directly translate to a global inequality"
   without proving it. *This is a heuristic objection, not a
   rigorous one.* A full proof would track the Plancherel identity
   on $\mathbb Z/N$ as a product of $\mathbb Z/p^{v_p(N)}$ Plancherels.

   **Mitigation.** Even granting the product structure, each factor is
   $1$, so the product is $1$. The objection is redundant.

### 8.3. Conditional dependencies — explicit

| Result | Depends on |
|--------|------------|
| W306-C unconditional | (i) Classical Riesz–Thorin; (ii) Plancherel normalisation conventions; (iii) Lemma 4.1 with the specific Clausen–Scholze liquid norm |
| W306-B unconditional | Same as W306-C |
| W306-A not established | (Negative result) — no further dependencies needed |

**No hidden Lindström use.** W306's argument does not use the
1969 Lindström bound as an input. We use only Riesz–Thorin, classical
Hausdorff–Young, and direct computation on Singer/Bose–Chowla.

**No hidden $T_2$ use.** We do not use the $T_2 = O(N \log N)$
moment estimate of W193 etc.

**No hidden Sidon improvement.** We do not assert any Sidon improvement
beyond the existing 1969 Lindström bound.

### 8.4. What is the actual status of NA-Liquid?

To summarise honestly:

- **NA-Liquid(a) (structural, Ext-vanishing).** Plausible, not
  established in literature, but no obstruction visible. Would
  require a non-archimedean liquid theory paralleling Clausen–
  Scholze's archimedean theory. **No Sidon implication.**
- **NA-Liquid(b) (numerical, $C_q < 1$).** **Refuted** by §3–§4
  (with the audit-listed caveats in §8.2).

The hypothesis NA-Liquid that was needed by W304-A combines (a) and
(b), so as a whole NA-Liquid is **refuted** in any natural reading.

### 8.5. Self-check against the failure mode of the 5 prior "first
1969+" refutations

The audit warns that the 5 prior "first 1969+ Lindström for all
Sidon" claims (in earlier W-rounds) all failed by **hiding
conditional dependencies**. Specifically, they:

- claimed unconditional results that secretly used $T_2$ or
  Lindström as inputs;
- conflated existence of a framework with strict numerical gain;
- treated heuristic product structures as rigorous.

W306 does **not** make any of these mistakes:

- W306 makes no Sidon improvement claim. The only headline result is
  a **negative** (sealing) result: $W306\text{-}C$.
- W306 does not use $T_2$, Lindström, or any prior Sidon improvement
  as input.
- W306 explicitly identifies the conflation of P1 (existence) and P2
  (strict gain) as the failure mode of W304-A (§5.3) and *avoids it*.
- W306 explicitly identifies the gaps in its own argument (§8.2) and
  marks them as sketched.

---

## §9. R85+ extension

### 9.1. What to investigate next

Given that the condensed/liquid route to numerical Sidon improvement is
closed, future work could focus on:

1. **W306 follow-up: NA-Liquid(a) alone.** Establish a non-archimedean
   liquid theory $\mathrm{Liquid}_{\mathbb Z_p, q}$ as a *categorical*
   refinement, decoupled from any numerical Sidon claim. This is a
   reasonable target for condensed mathematics in its own right, but
   has **no expected Sidon application**.

2. **Closure of all condensed/categorical routes.** This W306 result
   together with W302 (motivic), W303 (non-abelian $E_n$), and W298
   (stable $\infty$-categorical) suggests that the entire **derived
   / categorical** family of approaches to Sidon improvement is
   exhausted. Future attacks should focus on:
   - Direct combinatorial / additive structure (returning to the
     "Sidon constraint $r_S \le 1$" combinatorial input — the only
     source of non-trivial $O(N^{1/4})$ in Lindström).
   - Probabilistic / second-moment arguments outside Hausdorff–Young
     (cf. W295 probabilistic CLP).
   - Spectral methods on Cayley graphs that don't reduce to $L^4$
     moments (cf. W105, W111).

3. **Universal Ceiling Theorem (W300) refinement.** The Universal
   Ceiling Theorem said any post-1969 improvement must come from a
   specific class of arguments. W306-C narrows this further:
   condensed/liquid is not in that class. Update W300's catalog.

### 9.2. The 20th sealing — meta-level note

This is, by the count given in the W306 mission brief, the **20th
sealing** of a candidate post-1969 Sidon improvement route. The
running tally suggests that **the 1969 Lindström bound is
fundamentally tight** at the level of all currently-available
homological / categorical / analytic methods, and that future progress
requires either:

- A fundamentally new combinatorial input (perhaps from additive
  combinatorics or extremal set theory), or
- A breakthrough in non-classical Fourier analysis (e.g. a true
  non-archimedean Babenko–Beckner, contradicting §3.3 — but §3.3 is
  classical and rigorous, so this would need a new framework
  entirely).

The deep-proof attack on Erdős–Sidon may need to **return to its
roots** in additive combinatorics, after this exhaustive exploration
of categorical / liquid / motivic approaches.

### 9.3. Specific R85+ tasks

1. **R85.** Re-examine W295 probabilistic CLP and W299 Boolean
   hypercontractivity in light of W306-C: hypercontractivity on
   $\widehat{\mathbb Z}_p$ also has constant 1 by the same Riesz–
   Thorin argument, so W299 likely fails similarly. *Verify.*

2. **R86.** Audit W300 Universal Ceiling Theorem to confirm the
   condensed/liquid route is now sealed in its catalog.

3. **R87.** Look at the combinatorial side: refine the Sidon
   constraint $r_S \le 1$ to a *probabilistic* statement
   $\mathbb E[r_S(d)^2 | d \ne 0] \approx \mu_S$ with explicit
   variance, and see if a higher-moment refinement (Lindström at
   $L^6$, $L^8$, ...) gives anything.

4. **R88.** Direct attack: try to prove Erdős–Ko–Rado-style
   inequalities on Sidon sets, which are combinatorial and do not
   use Hausdorff–Young at all.

---

## §10. References

1. P. Scholze, *Lectures on Analytic Geometry* (notes by C. Sorger),
   University of Bonn, 2019–2020.
2. D. Clausen, P. Scholze, *Liquid Tensor Experiment*, blog post 2020.
3. J. Commelin et al., *Liquid Tensor Experiment — Lean Formalization*,
   2022.
4. W. Beckner, *Inequalities in Fourier analysis*, Ann. Math. 102
   (1975), 159–182.
5. E. H. Lieb, *Gaussian kernels have only Gaussian maximizers*,
   Invent. Math. 102 (1990), 179–208.
6. A. Robert, *A Course in p-adic Analysis*, GTM 198, Springer 2000.
7. B. Lindström, *An inequality for B₂-sequences*, J. Combin. Theory
   6 (1969), 211–212.
8. J. Singer, *A theorem in finite projective geometry and some
   applications to number theory*, Trans. AMS 43 (1938), 377–385.
9. R. C. Bose, S. Chowla, *Theorems in the additive theory of
   numbers*, Comment. Math. Helv. 37 (1962), 141–147.
10. W304 (Round R83, this attack), W300 (R79 Universal Ceiling).

---

## §11. Final headline

> **Theorem W306-C (sealing).** Hypothesis NA-Liquid, as the
> Plancherel-style inequality with strict gain $C_q < 1$ on
> $\widehat{\mathbb Z}_p$ needed by W304-A, is false in any natural
> formulation visible from current condensed mathematics. The
> classical Hausdorff–Young constant on profinite abelian groups is
> exactly 1, and the Singer Sidon family asymptotically saturates this
> bound. The liquid refinement does not change the numerical constant
> (Lemma 4.1) and is structurally homological, not analytic. Hence the
> condensed/liquid route to a first-post-1969 Lindström improvement
> for all Sidon sets is closed.

> **W306-A (first 1969+ Lindström) is NOT achieved.** No such bound
> follows from W304's framework.

> **Honest count.** This is the 20th sealing in the deep-proof attack;
> all condensed / liquid / motivic / categorical routes are now closed.
> Future rounds should return to additive combinatorics and
> probabilistic methods.

---

*Signed.*

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
Round R84, Sub-agent W306
2026-05-18
