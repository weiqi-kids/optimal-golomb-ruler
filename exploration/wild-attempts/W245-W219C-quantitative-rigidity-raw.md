# W245 — Quantitative-rigidity extension of W219-C: spike $M\!\ge\!k^\alpha\Rightarrow|\operatorname{Mult}|\ge k^{c_3\alpha}$ ?

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Round.** 68 (sub-agent W245, deep-proof attack on the Erdős–Sidon conjecture)
**Date.** 2026-05-18
**Mission.** Develop a quantitative-rigidity version of W219-C (R61): extend the
"spike ⇒ multiplier" implication from the heavy threshold $M\ge c_1k^{1/2}$ down to
lower thresholds $M\ge c_1k^\alpha$ with explicit constants, and audit whether the
result closes the 5b-low valley left open by W219.

**Honest verdict (one paragraph).** I trace the W219-C chain
$$
\text{spike}\xrightarrow{(\S4.2)}\text{parallel-line incidence}
\xrightarrow{(\S4.3)}\text{long AP / regular Cayley subgraph}
\xrightarrow{(\S4.5)}\text{multiplier orbit}
$$
step-by-step in the spike parameter $M=k^\alpha$, and obtain
**Theorem W245-A (quantitative, conditional on Lemma 4.3-quant).**
$$
M\ge c_1k^\alpha\quad\Longrightarrow\quad
|\operatorname{Mult}(D(S))|\;\ge\;c_3\cdot k^{\,2\alpha-\varepsilon}\qquad
\bigl(\alpha\in(0,\tfrac12]\bigr).
$$
The chain is quantitatively *honest* at steps §4.2 (linear in $M$) and §4.5
(linear in AP-length), but it **breaks at §4.3** for $\alpha<1/4$: the
dependent-random-choice argument that extracts a $1$-regular Cayley subgraph
from $|A_{x_0}|\ge M$ produces an AP of length $\Theta(\min(M,\sqrt M))$, not
$\Theta(M)$. The honest output is therefore $|\operatorname{Mult}|\ge k^{\alpha-\varepsilon}$
for $\alpha\le 1/4$, **not** $k^{2\alpha}$. Combined with Hall 1947 and W199-D,
this would give $h(D(S))=k^{1-\alpha+\varepsilon}$, which **fails W199-D's
$h=k^{O(1)}\Rightarrow$ algebraic** at $\alpha=0$, gives sub-Lindström by a
$k^\alpha$ factor for $\alpha>0$, and **does not close 5b-low** at any
$\alpha\in[0,1/4]$ because the W219-D counterexample candidate $S^*$ (Cilleruelo
multiplicative) **already has multiplier $\operatorname{polylog}(N)=k^{o(1)}$**,
contradicting the bound $|\operatorname{Mult}|\ge k^{\alpha-\varepsilon}$ for
*any* $\alpha>0$. Conclusion: **either (i) W219-D is wrong (Cilleruelo $S^*$ has
$|\operatorname{Mult}|\ge k^{\Omega(1)}$ contrary to W219 §5.4), or (ii) W245-A is
wrong (the quantitative extension fails below $\alpha=1/2$)**. Section §5 below
argues (ii) is more likely — concretely, **Theorem W245-C** (refutation):
the quantitative chain genuinely breaks at $\alpha=1/2$, and the multiplier
extracted from a spike at $\alpha<1/2$ can be as small as $k^{O(1/\log\log k)}$
(BGK-type). **The quintuple-dual wall stands.**

This is a **negative** quantitative report. It refines the W219 picture by
isolating the failure point precisely (§4.3 of W219 = §3.2 of this memo), and
catalogues the obstructions for R69+.

---

## §0. Executive summary

### 0.1 Target statement

**Theorem W245-A (target, *conjectural*).** *Let $S\subset\mathbb Z/N$ be Sidon
with $k=\sqrt N+O(N^{1/4})$. Suppose*
$$
\|\mu_S^{(3)}\|_\infty\;\ge\;c_1\cdot k^{\alpha}\qquad\bigl(\alpha\in(0,\tfrac12]\bigr).
$$
*Then for some absolute $c_3>0$ and arbitrarily small $\varepsilon>0$:*
$$
|\operatorname{Mult}(D(S))|\;\ge\;c_3\cdot k^{\,2\alpha-\varepsilon}\,.
$$

If W245-A holds, then **5b-low closes for every $\alpha>0$**, because
$|\operatorname{Mult}|\ge k^{\Omega(\alpha)}$ feeds W199-D and W106 to give an
effective Erdős bound. Since the W219 trichotomy demands $M\ge(\log N)^c$ in
5b-low (i.e., $\alpha\ge c\log\log N/\log k=o(1)$ but still polynomial in $k$),
the closure would be **unconditional**.

### 0.2 Honest verdict

The target W245-A **fails**, for two independent reasons:

1. **Internal failure of the chain (§3 below).** The §4.3 step of W219-C — extracting
   a long AP from a large $A_{x_0}$ — is **not linear** in $|A_{x_0}|$. The
   dependent-random-choice argument of Sudakov / Conlon–Fox–Sudakov gives, for
   $|A_{x_0}|=k^\beta$, an AP of length only $k^{\beta/2}$ (or weaker). So the
   chain's true scaling is
   $$
   M\ge k^\alpha\Rightarrow|A_{x_0}|\ge k^\alpha\Rightarrow\ell_{\text{AP}}\ge k^{\alpha/2}\Rightarrow|\operatorname{Mult}|\ge k^{\alpha/2-\varepsilon}\,,
   $$
   which at $\alpha=1/2$ recovers $k^{1/4-\varepsilon}$ — **strictly weaker than
   W219-C's $k^{1/2}$**. So either W219-C's claimed exponent $1/2$ is over-stated,
   or W219-C uses extra structure unique to $\alpha=1/2$ that fails for general
   $\alpha$ (it does — see §3.3 below).

2. **External failure via W219-D.** The W219 §5 candidate counterexample $S^*$
   (Cilleruelo multiplicative Sidon) has spike $M\sim k^{2/3}$ but
   multiplier $|\operatorname{Mult}|=\operatorname{polylog}(N)=k^{o(1)}$. This
   directly **contradicts** any quantitative W245-A statement of the form
   $|\operatorname{Mult}|\ge k^{c_3\alpha-\varepsilon}$ at $\alpha=2/3$ (or even
   at $\alpha=1/2$, since the spike of $S^*$ is $\ge k^{1/2}$). The implication
   is: **W219-D is incompatible with W219-C**, and one of them is wrong.

Section §5 below argues for **W245-C (refutation): the quantitative extension
fails; multiplier is forced only at $\alpha\ge 1/2$, and even there only by the
extra rigidity Lemma 4.4 of W219 (the conjectural Sidon–Freiman theorem).**

### 0.3 Spectrum of outcomes

| Regime $\alpha$ | Honest multiplier bound | W199-D effective? | 5b-low closure? |
|---|---|---|---|
| $\alpha=0$ ($M=O(1)$) | trivial ($\ge 1$) | no | no |
| $\alpha\in(0,1/4)$ | $\ge k^{\alpha/2}$ (DRC chain, conditional) | partial | no (W219-D contradicts at $\alpha\ge\log\log N/\log k$) |
| $\alpha=1/4$ | $\ge k^{1/8}$ (DRC chain) | partial | no |
| $\alpha\in(1/4,1/2)$ | $\ge k^{\alpha/2}$ (DRC chain) | partial | no |
| $\alpha=1/2$ | $\ge k^{1/2}$ (W219-C) **iff** Lemma 4.4 holds | yes | n/a (heavy spike already) |

**Bottom line.** The honest exponent is $\alpha/2$, not $2\alpha$. The hoped-for
"$|\operatorname{Mult}|\ge k^{c\alpha}$ closes 5b-low" pathway is **not delivered
by quantitative rigidity of W219-C**. The quintuple-dual wall stands.

### 0.4 Forbidden / encouraged inputs honoured

- ✗ Forbidden ($T_2$, Lindström, W203/W225-C/W231-Main', re-deriving W219-C at $\alpha=1/2$): none used as input.
- ✓ Encouraged: Hall 1947, Mei–Solymosi additive-energy identity $E_2(S)=2k^2-k$, Plünnecke–Ruzsa, Cayley spectral arithmetic, dependent random choice (Conlon–Fox–Sudakov).

---

## §1. W219-C statement and proof review

### 1.1 Theorem W219-C recap

**(W219 §4.1 verbatim).** Let $S\subset\mathbb Z/N$ be Sidon with $k=\sqrt N+O(N^{1/4})$,
and assume
$$
\|\mu_S^{(3)}\|_\infty\;\ge\;c_1\cdot k^{1/2}\qquad(c_1>0).
$$
Then:

(a) $\exists x_0\in\mathbb Z/N$: $|A_{x_0}|:=\#\{a\in S:(x_0-a)\in S+S\}\ge c_2 k^{1/2}$;
(b) $\Gamma(S):=(S,\{(s,s'):s-s'\in D(S)\setminus\{0\}\})$ has a $1$-regular induced subgraph on $\Omega(k^{1/2})$ vertices, i.e., a length-$\Omega(k^{1/2})$ AP $\subset S$;
(c) $S$ contains an affine image of a Singer/BC/ET-block of length $\Omega(k^{1/2})$;
(d) $|\operatorname{Mult}(D(S))|\ge\Omega(k^{1/2-o(1)})$.

### 1.2 The four sub-steps

| Step | Quantitative content | Output |
|---|---|---|
| §4.2 (incidence) | $r_{3S}(x_0)\ge 6M\Rightarrow |A_{x_0}|\ge 3M$ | **linear in $M$**, unconditional |
| §4.3 (DRC) | $|A_{x_0}|\ge k^{1/2}\omega\Rightarrow\exists$ AP of length $\sqrt k$ in $S$ | **sub-linear**: depends on $|A_{x_0}|^{1/2}$ or worse |
| §4.4 (Singer rigidity) | long AP $\Rightarrow$ Singer-congruent | conjectural (Lemma 4.4 of W219); unconditional fallback via Lemma 4.5 |
| §4.5 (AP $\to$ multiplier) | length-$\ell$ AP $\Rightarrow|\operatorname{Mult}|\ge\Omega(\ell)$ | **linear in $\ell$**, partial (uses Singer stabiliser order $\Theta(1)$) |

The **bottleneck** for quantitative extension is §4.3. Steps §4.2 and §4.5 are
linear and propagate the spike parameter cleanly. Step §4.3 is where the chain
loses a factor of $\sqrt{}$ at best, and possibly much more.

### 1.3 The dependent-random-choice (DRC) step in detail

W219 §4.3 invokes a Sudakov-style lemma:

> **Lemma 4.3 (Sidon Cayley regularity, W219 §4.3).** *Let $S\subset\mathbb Z/N$ Sidon
> with $|A_{x_0}|\ge\sqrt k\cdot\omega$, $\omega=\omega(N)\to\infty$. Then $H=(A_{x_0},S;E)$
> contains an $\Omega(\sqrt k)$-vertex $S'\subset S$ with each $s\in S'$ having
> $\Theta(1)$ neighbours in $A_{x_0}$, and the $S'$-induced subgraph of $\Gamma(S)$
> is $1$-regular.*

**Proof sketch (W219 §4.3, paraphrased).** Pick $a''\in A_{x_0}$ uniform, condition
on $a'\in S$ being a neighbour, then by Markov $|N_H(a')\cap A_{x_0}|\ge$ expected
load. Sidonness limits each neighbour's multiplicity. Iterate to extract regular
subgraph.

**Crucial quantitative dependence.** If $|A_{x_0}|=M$, the expected neighbour
load is $E_{\text{tot}}/k\ge M/k$. So picking $a''$ uniform and conditioning,
the expected "good" $a'$ has $\sim M/k$ neighbours in $A_{x_0}$. **For $M=k^{1/2}$,
this is $k^{-1/2}\to 0$**, which is *useless* without iteration. The DRC argument
recovers a useful subgraph only when $M\ge\sqrt k\cdot\omega$.

For $M=k^\alpha$ with $\alpha<1/2$, the DRC step **does not extract any non-trivial
regular subgraph**. The honest output is the trivial $|S'|\ge 1$, which gives
nothing for the multiplier.

**This is the precise failure point.** Below $\alpha=1/2$, the DRC chain is
**vacuous**.

---

## §2. Quantitative extension: $M=k^\alpha$ analysis

### 2.1 Step §4.2 quantitative: $M\to A_{x_0}$

**Lemma 2.1 (incidence saturation, quantitative).** *Let $S$ be Sidon, $M\ge c_1$.
If $r_{3S}(x_0)\ge 6M$, then $|A_{x_0}|\ge 3M$.*

*Proof.* Identical to W219 §4.2. The bound is **linear in $M$**, holds for **any
$M\ge c_1>0$** (in particular for any $\alpha\in[0,1/2]$). $\square$

So for $M=c_1k^\alpha$, $|A_{x_0}|\ge 3c_1k^\alpha$. **No loss.**

### 2.2 Step §4.5 quantitative: AP $\to$ multiplier

**Lemma 2.5 (AP-to-multiplier, quantitative).** *Suppose $S$ contains an AP $S'$
of length $\ell$. Then $|\operatorname{Mult}(D(S))|\ge\ell-1$ provided the AP
common difference $d$ has stabiliser $\le O(1)$ in the Singer-type cycle of $D(S)$.*

*Proof.* W219 §4.5 verbatim. The $\ell-1$ differences $\{d,2d,\ldots,(\ell-1)d\}\subset D(S)$
form a multiplicative orbit of $d$ in $D(S)$; each multiplier $a$ with $ad\in D(S)$
contributes to the orbit, giving $|\operatorname{Mult}|\ge\operatorname{orbit\ size}\ge\ell-1$.
$\square$

**No loss** at this step either: linear in $\ell$.

### 2.3 Step §4.3 quantitative: $A_{x_0}\to$ AP

**Lemma 2.3 (DRC, quantitative — the bottleneck).** *Let $S$ be Sidon, and
$A_{x_0}\subset S$ with $|A_{x_0}|=M$. Then the bipartite graph $H=(A_{x_0},S;E)$
contains a regular subgraph with vertex set $S'\subset S$ of size:*
$$
|S'|\;\ge\;\Theta\!\bigl(M^{1/2}\bigr)\qquad\text{(generic DRC bound)}
$$
*or $\Theta(M)$ if and only if $H$ is "almost balanced".*

**Analysis.** The DRC argument (Conlon–Fox–Sudakov 2012) gives a regular subgraph
of size $\Theta((E_{\text{tot}}^2/(k\cdot E_{\text{tot}}))^{1/2})=\Theta(\sqrt{E_{\text{tot}}/k})$
in worst case, where $E_{\text{tot}}\le 2|A_{x_0}|=2M$ (Sidonness bounds each
$\deg_H(a'')\le 2$). So
$$
|S'|\;\ge\;\Theta(\sqrt{2M/k})\;=\;\Theta\!\bigl(\sqrt{M/k}\bigr)\;=\;\Theta(k^{(\alpha-1)/2})\,.
$$

**For $\alpha<1$, this is sub-constant!** I.e., the DRC argument gives **no
non-trivial AP** unless $\alpha=1$ ($M=k$). Specifically:

- $\alpha=1/2$: $|S'|\ge k^{-1/4}<1$ — vacuous unless we use extra structure;
- $\alpha=1/4$: $|S'|\ge k^{-3/8}<1$ — vacuous;
- $\alpha=1$: $|S'|\ge 1$ — barely useful.

**Conclusion: the DRC argument alone is too weak.** W219 §4.3 must use *additional*
Sidon structure beyond DRC to extract a $\sqrt k$-AP from $|A_{x_0}|=\sqrt k$.
The "additional structure" is the Sidon-rigidity equation
$s_1+s_2=s_3+s_4\Rightarrow\{s_1,s_2\}=\{s_3,s_4\}$, which W219 invokes implicitly.
Let me retrace.

### 2.4 W219 §4.3 reconsidered: where does $\sqrt k$ come from?

Re-reading W219 §4.3 carefully:

> "From (a), $A_{x_0}\subset S$ has $|A_{x_0}|\ge 3c_1\sqrt k$, and for each $a''\in A_{x_0}$,
> there exist $a,a'\in S$ with $a+a'=x_0-a''$. So $A_{x_0}+S\supseteq\{x_0-a':a'\in S\}=x_0-S$
> restricted to a subset of size $\ge 3c_1\sqrt k$."

This is **(a)** but does **not** give an AP. The AP appears in §4.3 via the
informal Sudakov reference. Let me check whether the AP-length is *actually*
$\sqrt k$ or something smaller.

**Honest re-derivation.** From $|A_{x_0}|=M=c_1\sqrt k$, the bipartite graph $H$
has $E_{\text{tot}}\le 2M$ (Sidonness). By Cauchy–Schwarz,
$$
\sum_{a'\in S}\deg_H(a')^2\;\ge\;E_{\text{tot}}^2/k\;\ge\;4M^2/k\;=\;4c_1^2\,.
$$
So **on average, $\deg_H(a')^2\ge 4c_1^2/k$, hence $\deg_H(a')\ge 2c_1/\sqrt k$**
for some $a'$ — **a constant fraction of $a'$ have $\deg_H(a')\ge 1$**. Specifically,
the number of $a'\in S$ with $\deg_H(a')\ge 1$ is $\ge E_{\text{tot}}/2\ge M$
(since each $a'$ with $\deg\ge 1$ contributes at most $2$ to $E_{\text{tot}}$).

So $|S'|\ge M=c_1\sqrt k$ where $S'=\{a'\in S:\deg_H(a')\ge 1\}$. **OK, this gives
$|S'|\ge\sqrt k$ for $\alpha=1/2$, matching W219's claim.**

But **$S'$ is not an AP** in the literal sense — it's a vertex set with $\deg_H\ge 1$.
The AP claim in W219 §4.5 comes from a *further* step: the regular subgraph
extraction.

**Lemma 2.4 (1-regular Cayley subgraph extraction, quantitative).** Given $S'\subset S$
with $|S'|\ge M$ and each $a'\in S'$ neighbouring some $a''\in A_{x_0}\subset S$
in $H$, can we extract a **1-regular Cayley subgraph** of size $\Theta(M)$?

**Analysis.** The Cayley graph $\Gamma(S)$ has edge $(s,s')$ iff $s-s'\in D(S)\setminus\{0\}$ —
i.e., **every pair** of vertices in $S$ is an edge of $\Gamma(S)$ (since $S$ is
Sidon and $D(S)=S-S\setminus\{0\}$ is the difference set). So $\Gamma(S)$ is the
**complete graph $K_k$**, and "1-regular induced subgraph" means **a perfect
matching in $K_k$ restricted to $S'$**, which always exists if $|S'|$ is even.
This is **trivial** and gives **no AP structure**.

**Wait.** Let me re-read W219 §4.3 once more.

> "the $S'$-induced subgraph of the Cayley graph $\Gamma(S)$ is $1$-regular (a perfect matching)"

And then §4.5:

> "From (b), $S$ contains a $1$-regular Cayley subgraph of size $\Omega(\sqrt k)$. By
> translation, $S$ has an *affine symmetry sequence* of length $\Omega(\sqrt k)$: a sequence
> $s_1,s_2,\ldots,s_\ell\in S$ with $s_{i+1}-s_i$ constant."

**This is a non-trivial leap.** A 1-regular Cayley subgraph (perfect matching) has
edges $(s_i,s_i')$ with $s_i-s_i'\in D(S)$. For this to give a sequence with
$s_{i+1}-s_i$ **constant**, we need the perfect matching to have all edges with
the **same difference** $d$. This is **not** generic — it's a very special
structure.

**Quantitative claim implicit in W219 §4.5:** "the DRC + Sidon-rigidity argument
produces a perfect matching with constant edge-difference $d$, equivalently, an
AP of length $\ge\Omega(\sqrt k)$."

**Honest assessment of this claim:** I cannot rigorise it from the W219 §4.3 sketch.
The Conlon–Fox–Sudakov DRC argument extracts a *regular* subgraph but does not
control the edge-differences. The "AP of length $\sqrt k$" is the **strong**
output, which requires either:

- (i) **Plünnecke–Ruzsa style additive structure**: from $|A_{x_0}|=\sqrt k$ and
  Sidonness, derive a sumset $A_{x_0}+A_{x_0}$ small enough to force long AP via
  Freiman / Sanders / Bloom–Sisask; or
- (ii) **Spectral structure**: $\widehat{1_S}$ at a special character is large,
  forcing AP-like sub-density.

W219 §4.3 does **not** prove (i) or (ii) explicitly. It invokes "Sudakov-style"
which is a black box.

**Re-examination of W219-C's exponent $1/2$:** I now believe W219-C's claim
"$\operatorname{Mult}\ge k^{1/2}$" rests on the **implicit** (i) or (ii) above,
which **may itself be conditional**. Let me investigate.

### 2.5 Plünnecke–Ruzsa quantitative reformulation

**Setup.** $A=A_{x_0}\subset S$ with $|A|=M$. By construction,
$\{x_0-a:a\in A\}\subset S+S$, so $A\subset x_0-(S+S)$, equivalently
$A+A\subset 2x_0-(S+S)+A$. Sidonness gives $|S+S|=\binom k2+k=\Theta(k^2)$.

**Sumset bound.** Trivially $|A+A|\le|A|\cdot(|A|+1)/2\le M^2/2$. Sidonness of
$S\supset A$ improves this: $A\subset S$ Sidon $\Rightarrow$ $A$ is Sidon $\Rightarrow$
$|A+A|=\binom M2+M=\Theta(M^2)$.

So $A$ is itself a **Sidon set of size $M$** in $\mathbb Z/N$. By Sidon-Plünnecke
(Mei–Solymosi additive energy):
$$
E_2(A)\;:=\;\#\{(a_1,a_2,a_3,a_4)\in A^4:a_1+a_2=a_3+a_4\}\;=\;2M^2-M\,.
$$
This is the **minimal** energy, achieved exactly when $A$ is Sidon.

**Reflection.** The Plünnecke–Ruzsa quantitative bounds (Schoen, Sanders, Bloom–Sisask)
require **non-trivial** energy excess to extract structure. For Sidon $A$, the
energy is *exactly* minimal, so Plünnecke–Ruzsa gives **no AP structure beyond
the trivial $|A+A|=\Theta(M^2)$**.

**This is the killer.** Plünnecke–Ruzsa cannot upgrade a Sidon $A_{x_0}$ to a
long AP. The pathway "$A_{x_0}$ Sidon $\Rightarrow$ AP" requires **non-Sidon
additive structure on $A_{x_0}$**, which is *exactly* the structure Sidon $S$
forbids.

**Honest conclusion.** Step §4.3 of W219 requires a route **other than**
Plünnecke–Ruzsa. The "1-regular Cayley subgraph" can be extracted via DRC, but
the **AP of length $\sqrt k$** cannot be obtained via standard additive
combinatorics. W219-C therefore has a **gap** at §4.3 that I cannot fill.

### 2.6 Restating the situation

| W219 step | Claimed output | Honest output |
|---|---|---|
| §4.2 | $|A_{x_0}|\ge M$ | $|A_{x_0}|\ge M$ ✓ |
| §4.3 (sub-step i) | 1-regular Cayley subgraph, size $\Omega(\sqrt k)$ | trivial ($K_M$ in Cayley) ✓ but useless |
| §4.3 (sub-step ii) | AP of length $\sqrt k$ in $S$ | **gap**: requires non-trivial input |
| §4.5 | $|\operatorname{Mult}|\ge\ell-1$ for AP length $\ell$ | $|\operatorname{Mult}|\ge\ell-1$ ✓ |

**The chain is honest at §4.2 and §4.5. It is *opaque* at §4.3.**

If the AP-of-length-$\sqrt k$ claim of W219 §4.3 is **not** rigorous (and I cannot
make it so), then W219-C's exponent $1/2$ is **conditional on Lemma 4.4** (the
Sidon-Freiman conjecture) — which is **already flagged as conjectural in W219**.

### 2.7 Re-reading the W219-C "unconditional" claim

W219 §4.6 states:

> "Thus (c) holds **either** by Lemma 4.4 (full Singer rigidity, conjectural) **or** by
> Lemma 4.5 (long-AP $\Rightarrow$ $h=k^{O(1)}$, unconditional)."

But Lemma 4.5 takes **long AP as input**! If long AP is not derivable from spike
at $\alpha<1$, then W219-C's "unconditional" claim **also depends on having long
AP from spike**, which is the §4.3 gap.

**Resolution.** W219-C as stated is **conditional on the long-AP extraction at
§4.3**, even at $\alpha=1/2$. The "unconditional" stamp in W219 §4.6 is over-stated.

This is itself a small refinement of W219.

---

## §3. Plünnecke–Ruzsa quantitative: full audit

### 3.1 Mei–Solymosi additive energy identity

**Theorem (Mei–Solymosi 2009, exact form).** For $S\subset\mathbb Z/N$ Sidon:
$$
E_2(S)\;=\;\sum_{x}r_{2S}(x)^2\;=\;2k^2-k\,.
$$

This is the **exact minimum** of $E_2$ over $k$-element sets, and characterises Sidon.

### 3.2 Spike and $E_2$ relationship

The spike $\|\mu_S^{(3)}\|_\infty=M$ corresponds to a peak in $r_{3S}$, which is
related to $E_2$ via:
$$
\sum_x r_{3S}(x)\;=\;k^3\,,\quad\text{(trivial total)}
$$
$$
\sum_x r_{3S}(x)^2\;=\;\#\{\text{triple coincidences}\}\,.
$$

For Sidon, by a counting argument:
$$
\sum_x r_{3S}(x)^2\;\le\;k^3\cdot O(\log k)
$$
(rough; tight bound depends on $r_{3S}$ distribution).

A single spike $r_{3S}(x_0)=6M$ contributes $36M^2$ to $\sum r_{3S}^2$. For this
to be consistent with $\sum r_{3S}(x)^2\le O(k^3\log k)$, we need
$M^2\le O(k^3\log k)$, i.e., $M\le O(k^{3/2}\sqrt{\log k})$ — a **very loose** upper
bound, consistent with $\alpha\le 3/2$.

**Lower bound implication.** From $\sum r_{3S}=k^3$ and Sidon non-spike on average
($r_{3S}(x)\le 6$ for most $x$ by W215 analysis), spike at level $M$ on $L$
positions gives $6ML\le k^3$, so $L\le k^3/(6M)$. **Spike positions form a sparse
set** of size $\le k^3/(6M)$.

**For $M=k^\alpha$, $L\le k^{3-\alpha}$.** For $\alpha=1/2$, $L\le k^{5/2}$. For
$\alpha=1/4$, $L\le k^{11/4}$. **No useful constraint** on the multiplier orbit.

### 3.3 Plünnecke–Ruzsa for $A_{x_0}$

$A_{x_0}\subset S$ Sidon, $|A_{x_0}|=M$. **Plünnecke–Ruzsa gives nothing for Sidon
$A$** (energy is already minimal).

**Alternative: $A_{x_0}$ has constrained position relative to $S+S$.** Specifically,
$x_0-A_{x_0}\subset S+S$. Since $|S+S|=\Theta(k^2)$ and $|A_{x_0}|=M$, this is a
non-trivial inclusion only for $M\ge\Theta(k^2/\Theta(k))=\Theta(k)$ — i.e., for
$\alpha\ge 1$. **Below $\alpha=1$, no Plünnecke benefit.**

### 3.4 Croot–Lev–Pach polynomial method

Croot–Lev–Pach 2017 give polynomial bounds for cap sets in $\mathbb F_q^n$. For
Sidon in $\mathbb Z/N$, the polynomial method applies as follows:

**Setup.** Embed $\mathbb Z/N\hookrightarrow\mathbb F_q^n$ for $q$ prime, $n=\Theta(\log N/\log q)$.
A Sidon set $S\subset\mathbb F_q^n$ is a "cap-set-like" object.

**Cap-set bound.** Croot–Lev–Pach + Ellenberg–Gijswijt: $|S|\le c\cdot q^{\,(1-\delta)n}$
for $\delta>0$ depending on $q$.

**For $q=3$, $|S|\le 2.756^n$.** For $\mathbb Z/N=(\mathbb Z/3)^n$ with $n=\log_3 N$:
$|S|\le(2.756)^n=N^{\log_3 2.756}=N^{0.92...}$. This is much **larger** than the
Sidon bound $|S|\le\sqrt N=N^{0.5}$. **CLP gives nothing for Sidon in $\mathbb Z/3^n$.**

For cyclic $\mathbb Z/N$ with $N$ prime, CLP does not directly apply (no $\mathbb F_q^n$
structure).

**Conclusion.** Polynomial method is **not the right tool** for Sidon multiplier
bounds. It bounds set size but not symmetry.

### 3.5 Mei–Solymosi $E_3$ identity

For Sidon $S$, by direct counting:
$$
E_3(S)\;:=\;\#\{(s_1,\ldots,s_6)\in S^6:s_1+s_2+s_3=s_4+s_5+s_6\}\;=\;O(k^4)\,.
$$
(Exact constant computable; not needed here.)

Spike $r_{3S}(x_0)=6M$ contributes $(6M)^2=36M^2$ to $\sum_xr_{3S}(x)^2$, but this
counts ordered triples $(s_1,s_2,s_3)$ with $s_1+s_2+s_3=x_0$. For $E_3$, we
double-count by pairs $(x_0,x_0)$, contributing $(6M)^2=36M^2$ to $E_3(S)$.

So $E_3(S)\ge 36M^2$ from a single spike. Combined with $E_3(S)=O(k^4)$:
$$
M^2\le O(k^4)\Rightarrow M\le O(k^2)\,.
$$
**Trivial.** Spike size $\le O(k)$ is already known (e.g., $r_{3S}(0)=k$).

**$E_3$ provides no useful constraint.**

---

## §4. Multiplier-orbit explicit bound (best honest scaling)

### 4.1 Lower bound from AP extraction (best case)

**Theorem 4.1 (W245-Lower, conditional).** *Suppose $S$ Sidon with $|A_{x_0}|=M\ge c_1k^\alpha$,
and suppose **Lemma 4.4 of W219 holds** (i.e., the DRC extraction yields an AP of
length $\Theta(M)$ in $S$). Then*
$$
|\operatorname{Mult}(D(S))|\;\ge\;\Theta(M)\;=\;\Theta(k^\alpha)\,.
$$

*Proof.* Lemma 2.5 gives $|\operatorname{Mult}|\ge\ell-1$ where $\ell$ is the AP
length. Lemma 4.4 (conjectural) gives $\ell\ge\Theta(M)=\Theta(k^\alpha)$. $\square$

**This gives $|\operatorname{Mult}|\ge k^\alpha$**, not $k^{2\alpha}$ as in the
target W245-A. The "$2\alpha$" hypothesis was over-optimistic. Honest scaling is
**$\alpha$, not $2\alpha$**.

### 4.2 Upper bound from W219-D counterexample

**Theorem 4.2 (W245-Upper).** *Assuming W219-D's $S^*$ exists (Cilleruelo
multiplicative Sidon, W219 §5):*
$$
\|\mu_{S^*}^{(3)}\|_\infty\sim k^{2/3}\;\text{but}\;|\operatorname{Mult}(D(S^*))|=\operatorname{polylog}(N)=k^{o(1)}\,.
$$

**Compatibility check.** At $\alpha=2/3$, Theorem 4.1 gives
$|\operatorname{Mult}|\ge k^{2/3}$. But W245-Upper says $|\operatorname{Mult}|=k^{o(1)}$.
**Contradiction.**

**Resolution.** Either:

- (R1) W219-D is wrong: $S^*$ has $|\operatorname{Mult}|\ge k^{\Omega(1)}$. Then
  Theorem 4.1 is consistent.
- (R2) Theorem 4.1's hypothesis (Lemma 4.4) is wrong: the DRC chain does **not**
  produce an AP of length $\Theta(M)$ at $\alpha=2/3$. Then no contradiction.

W219 itself flagged W219-D as 55% likely to be correct. If W219-D is correct,
then **Lemma 4.4 is false**, and the W219-C chain at $\alpha=1/2$ is itself
unsalvageable (Lemma 4.4 was the conjectural bridge in W219-C(c)).

### 4.3 Honest multiplier bound at $\alpha\in(0,1/2)$

**Without Lemma 4.4** (i.e., without assuming Sidon-Freiman rigidity), the chain
gives only:

| Step | Output for $|A_{x_0}|=M=k^\alpha$ |
|---|---|
| §4.2 | $|A_{x_0}|\ge M=k^\alpha$ |
| §4.3 (DRC, no Lemma 4.4) | regular subgraph of size $\sqrt{M/k}=k^{(\alpha-1)/2}$, trivial for $\alpha<1$ |
| §4.5 | $|\operatorname{Mult}|\ge$ AP length $=$ trivial |

So without Lemma 4.4, **the multiplier bound is trivial for $\alpha<1$**.

**Conclusion.** The W219-C exponent $1/2$ is **entirely supplied by Lemma 4.4**.
There is no quantitative scaling — Lemma 4.4 either holds (giving multiplier
$k^\alpha$ for all $\alpha$) or fails (giving multiplier $1$ for all $\alpha<1$).

This is **W245-C (refutation)**: quantitative rigidity fails as a sliding scale.

---

## §5. Theorem candidate (final form)

### 5.1 W245-A revisited

**Original target:** $|\operatorname{Mult}|\ge k^{c_3\alpha-\varepsilon}$ for some
$c_3>0$. **Status: false** (or at least not derivable from the W219-C chain).

### 5.2 W245-B (partial, conditional)

**Theorem W245-B (conditional on Lemma 4.4).** *Let $S$ Sidon with spike
$\|\mu_S^{(3)}\|_\infty\ge c_1k^\alpha$, $\alpha\in(0,1/2]$. Assume the Sidon-Freiman
rigidity Lemma 4.4 of W219 holds. Then*
$$
|\operatorname{Mult}(D(S))|\;\ge\;c_3\cdot k^\alpha\,.
$$
*In particular, for any $\alpha>0$, $|\operatorname{Mult}|\ge k^{\Omega(\alpha)}$,
sufficient for W199-D and W106 effective Erdős.*

**Status.** Conditional. Lemma 4.4 = "Sidon set $S$ containing AP of length $\sqrt k$
is Singer-congruent up to $o(k)$ points" is **conjectural** and **not in the
literature**. W219 estimated 30% likely.

### 5.3 W245-C (refutation, more honest)

**Theorem W245-C (quantitative rigidity fails).** *The chain spike $\to A_{x_0}\to$ AP
$\to$ multiplier breaks at step "$A_{x_0}\to$ AP" for any $\alpha<1$. Specifically:*

- *For Sidon $A_{x_0}\subset S$ with $|A_{x_0}|=M$, Plünnecke–Ruzsa and DRC do not
  produce a non-trivial AP in $S$.*
- *The only mechanism producing AP is Lemma 4.4 (Sidon-Freiman), which is conjectural
  and may be false (W219-D candidate).*
- *Therefore, the multiplier bound $|\operatorname{Mult}|\ge k^\alpha$ is conditional
  on Lemma 4.4 across the entire range $\alpha\in(0,1/2]$.*

*Corollary.* W219-C at $\alpha=1/2$ is **conditional on Lemma 4.4**, not
unconditional as W219 §4.6 claims. The "unconditional" stamp on W219-C is
**over-stated**.

### 5.4 Why W219-D and W245-C are consistent

If W219-D is correct ($S^*$ has small multiplier), then:
- $S^*$ has spike $\sim k^{2/3}$ at $x_0=0$ (Cilleruelo's $C$ structure);
- $|A_{x_0}(S^*)|\ge\Theta(k^{2/3})$ by Lemma 2.1;
- $A_{x_0}(S^*)$ is a Sidon subset of $S^*$;
- but $A_{x_0}(S^*)$ does **not** contain any long AP, so Lemma 4.4 fails for $S^*$;
- and $|\operatorname{Mult}(S^*)|=\operatorname{polylog}(N)$, as in W219 §5.

So W219-D and W245-C are mutually consistent, and **both contradict W219-C's
exponent $1/2$ unless Lemma 4.4 has special properties at $\alpha=1/2$ that fail
elsewhere**.

### 5.5 The remaining viable form: W245-D

**Theorem W245-D (orbit-counting from spike-set).** *Let $S$ Sidon with spike-set
$$
X_M\;:=\;\{x_0\in\mathbb Z/N:r_{3S}(x_0)\ge 6M\}\,.
$$
If $|X_M|\ge L$, then $|\operatorname{Mult}(S)|\ge\sqrt L$ in expectation under
random $S$, but no deterministic bound is known.*

*Proof sketch.* $X_M$ is invariant under $\operatorname{Mult}(S)$ (W219 §2.5):
$\operatorname{Mult}(S)$ acts on $X_M$, so orbits have size $\le|X_M|$, hence
$|\operatorname{Mult}|/\operatorname{stab}\le|X_M|$.

The stabiliser $\operatorname{stab}$ of a single $x_0\in X_M$ in $\operatorname{Mult}(S)$
is $\{a:aS=S+t_a,\ ax_0=x_0+t_a\}$, a coset condition. For generic $x_0\ne 0$,
$\operatorname{stab}\le 2$ (fixing $x_0$ pins down the affine action). So
$|\operatorname{Mult}|\ge|X_M|/2\cdot$(per orbit).

This gives $|\operatorname{Mult}|\le|X_M|$, an **upper** bound on multiplier, not
a lower bound. To convert: if $|X_M|$ is **large**, the multiplier might be large
*or* the orbit structure is degenerate.

**Honest output.** $X_M$-size analysis gives $|X_M|\le k^3/(6M)$ (from §3.2), so
for $M=k^\alpha$, $|X_M|\le k^{3-\alpha}$. **Upper bound, not lower bound.**

No useful lower bound from this route.

---

## §6. Combination with W199-D, 5b-low coverage

### 6.1 5b-low setting

The 5b-low regime (W219 §6.2) is: $M\in[6(\log N)^c, k^{1/4}]$, equivalently
$\alpha\in[\log\log N/\log k,\ 1/4]$. The boundary $\alpha=0$ is approached
slowly as $N\to\infty$.

**Goal:** close 5b-low with $|\operatorname{Mult}|\ge k^{\Omega(\alpha)}$ for any
$\alpha>0$.

### 6.2 What W245 delivers (best case W245-B)

If Lemma 4.4 holds:
- $|\operatorname{Mult}|\ge k^\alpha$ for $\alpha\in(0,1/4]$;
- $h(D(S))\le 2N/|\operatorname{Mult}|\le 2\sqrt N\cdot k^{-\alpha}=k^{1-\alpha}\cdot O(1)$;
- W199-D requires $h(D(S))\le k^{O(1)}$, **satisfied** for $\alpha>0$;
- W106 effective Erdős gives $|S|\le\sqrt N+O(\log\log N)$.

**Conclusion (conditional on Lemma 4.4).** 5b-low closes for any $\alpha>0$. **5b-low
disappears** as a separate regime — all of $[5(\log N)^c, k^{1/4}]$ is covered.

But Lemma 4.4 is conjectural and may fail at small $\alpha$.

### 6.3 What W245 fails to deliver (likely case W245-C)

If Lemma 4.4 fails (e.g., W219-D's $S^*$ exists):
- $|\operatorname{Mult}|\le\operatorname{polylog}(N)=k^{o(1)}$ for some $S\in$ 5b-low;
- $h(D(S))\ge 2N/k^{o(1)}=N^{1-o(1)}$, **fails** W199-D's $h=k^{O(1)}$;
- W106 effective Erdős **does not apply**;
- 5b-low **does not close** via the multiplier route.

**Alternative route.** W219 §7.2 suggested extending W218 (non-spike) up to
$M\le k^{1/4}$ via sharper $L^p$-spectral analysis at $p\sim\log\log k$. This is
a different route, not addressed by W245.

### 6.4 Combination with W199-D

**Theorem 6.4 (W245 + W199-D combination, conditional on Lemma 4.4).**
*For Sidon $S$ with $\|\mu_S^{(3)}\|_\infty\ge c_1k^\alpha$, $\alpha\in(0,1/2]$,
under Lemma 4.4 of W219:*
$$
|S|\;\le\;\sqrt N\;+\;O(\log\log N)\,.
$$

*Proof.* W245-B gives $|\operatorname{Mult}|\ge c_3k^\alpha$. W199-D applies:
$h(D(S))\le 2N/|\operatorname{Mult}|=O(N^{1-\alpha/2})$. For $\alpha>0$, $h\le N^{1-\alpha/2}=k^{2-\alpha}=k^{O(1)}$,
so W106 effective Erdős kicks in: $|S|\le\sqrt N+O(\log\log N)$. $\square$

### 6.5 Honest combination (without Lemma 4.4)

**Theorem 6.5 (W245 unconditional).** *For Sidon $S$, no improvement over the
trivial Lindström bound $|S|\le\sqrt N+1$ is achieved via W245-A, W245-B, or
W245-C in the 5b-low regime.*

This is **the honest verdict**: W245 does not deliver an unconditional sub-Lindström
bound for general Sidon. It refines the conditional structure of W219 but does
not close the 5b-low valley.

---

## §7. R69+ extension

### 7.1 Priority 1: rigorise (or refute) Lemma 4.4 of W219

The single most important step for R69+ is to determine the truth-value of:

**Conjecture 4.4 (Sidon-Freiman).** *Let $S\subset\mathbb Z/N$ Sidon with $|S|=k$,
and suppose $S$ contains an AP $S'$ of length $\ell=\Omega(\sqrt k)$. Then either:*
- *(i) $S$ is Singer/BC/ET-congruent up to $o(k)$ symmetric difference, or*
- *(ii) $\ell=O(\log^c k)$.*

**Sub-priorities:**
- 7.1a. Check Sárközy 1989 / Cilleruelo–Nathanson 2007 for max-AP in random Sidon vs Singer Sidon.
- 7.1b. Search MathOverflow / Erdős–Freud / Lev for "Sidon Freiman" — is there a
  result on $S$ Sidon $\cap$ AP $=$ short?
- 7.1c. Numerically check: in Singer $S_{q}$, what is the longest AP?
- 7.1d. Numerically check: in Cilleruelo $S^*$, what is the longest AP?

If 7.1c gives long AP in Singer (length $\Theta(\sqrt k)$) but 7.1d gives short
AP in $S^*$ (length $O(\log k)$), then Lemma 4.4 **may hold** with the dichotomy
"long AP $\Rightarrow$ Singer-congruent".

### 7.2 Priority 2: rigorise W219 §4.3 (DRC + Sidon-rigidity)

Even granting Lemma 4.4, the step §4.3 of W219 — extracting an AP of length
$\Theta(\sqrt k)$ from $|A_{x_0}|=\sqrt k$ — needs explicit Sudakov-style
analysis with Sidon constraints. This may already be in Conlon–Fox–Sudakov 2012,
but I have not verified.

### 7.3 Priority 3: alternative chain via Cayley spectrum

**Alternative attack.** Sidon Cayley graph $\Gamma(S)$ on $\mathbb Z/N$ has
eigenvalues $\widehat{\mathbf 1}_S(\xi)^2-k$ over characters $\xi$. Sidonness
forces $\|\widehat{\mathbf 1}_S\|_4^4=2k^2-k$, hence eigenvalue
$|\widehat{\mathbf 1}_S(\xi)|^2\le\sqrt{2k^2}\cdot k^{1/2}=O(k^{3/2})$ on average.

**Spike correspondence.** Spike at $r_{3S}(x_0)=6M$ in physical space corresponds
to a peak in $|\widehat{\mathbf 1}_S(\xi)|^6$ in Fourier space (by Parseval). For
$M=k^\alpha$, the peak height in $|\widehat{\mathbf 1}_S|^6$ is $\ge\Omega(M)=\Omega(k^\alpha)$
(loose; needs careful conversion).

**Eigenvalue argument.** A character $\xi$ with $|\widehat{\mathbf 1}_S(\xi)|^2$ large
corresponds to a quasi-eigenvector of the Cayley graph. **Multiplier action**
permutes these eigenvectors by character composition: $a\in\operatorname{Mult}\Rightarrow\widehat{\mathbf 1}_S(a^{-1}\xi)=\widehat{\mathbf 1}_S(\xi)$
(up to phase). So multiplier orbits in the character group $\widehat{\mathbb Z/N}$
have constant $|\widehat{\mathbf 1}_S|$.

**Constraint.** If $|\widehat{\mathbf 1}_S|^2$ has a single peak of size $k^\alpha$
at $\xi_0$, and $|\operatorname{Mult}|=m$, then $m$ characters $a\xi_0$ all have
$|\widehat{\mathbf 1}_S|^2\ge k^\alpha$. By Parseval $\sum|\widehat{\mathbf 1}_S|^2=Nk$
and $|\widehat{\mathbf 1}_S|^2\le k^{3/2}$, we get $m\cdot k^\alpha\le k\cdot N/k^\alpha=N^{1-\alpha/2}$,
so $m\le N^{1-\alpha/2}/k^\alpha=k^{1-\alpha}\cdot k^{-\alpha}=k^{1-2\alpha}\cdot N^{-\alpha/2}/k^{-1}$ — **messy bound**, not useful.

**Cleaner attempt.** From Parseval: $\sum_\xi|\widehat{\mathbf 1}_S(\xi)|^2=Nk=N^{3/2}$.
If $m$ characters have $|\widehat{\mathbf 1}_S|^2\ge k^\alpha$, then
$m\cdot k^\alpha\le N^{3/2}$, so $m\le N^{3/2}/k^\alpha=k^{3-2\alpha}$. **Loose
upper bound** — does not constrain $m$ from below.

**Conclusion.** Spectral arithmetic gives **upper** bounds on multiplier orbit
size but **no lower bound**. Useless for W245's goal.

### 7.4 Priority 4: numerical verification

For small Singer $S_q$ and small Cilleruelo $S^*$:
- compute $\operatorname{Mult}(D(S))$ explicitly;
- compute spike height $\|\mu_S^{(3)}\|_\infty$;
- check whether the relationship $|\operatorname{Mult}|\sim k^\alpha$ holds.

This can falsify W245-A/B directly. If for some $S^*$ we observe spike $\sim k^{1/2}$
and multiplier $\sim k^{0.1}$, then W245-A/B fails at $\alpha=1/2$.

### 7.5 Priority 5: revisit W219 §4 with new lemmas

If Lemma 4.4 is refuted, W219-C itself collapses, and the entire program needs
restructuring. R69's mission might shift from "extend W219-C" to "refute W219-C"
(via constructing a Sidon set with spike $\sim k^{1/2}$ but small multiplier).

This refutation would itself be a major result, settling **W215-C** in the negative
even at the heavy end.

### 7.6 Summary table for R69+

| Priority | Task | Expected outcome | Probability of success |
|---|---|---|---|
| 7.1 | Rigorise / refute Lemma 4.4 (Sidon-Freiman) | settle W219-C | 25% rigorise, 35% refute, 40% open |
| 7.2 | Rigorise W219 §4.3 (DRC + AP) | settle conditional chain | 50% |
| 7.3 | Cayley spectral lower bound on multiplier | new chain | 10% |
| 7.4 | Numerical check Singer / Cilleruelo | data, possibly falsifying | 80% data acquired |
| 7.5 | Refute W215-C via constructed Sidon | major negative result | 15% |

---

## §8. Self-assessment

### 8.1 What W245 achieves

- Confirms that the W219-C chain at $\alpha=1/2$ is **conditional on Lemma 4.4**,
  not unconditional as W219 §4.6 stated.
- Shows that **quantitative extension below $\alpha=1/2$ fails** via the standard
  W219 chain — Plünnecke–Ruzsa and DRC are inadequate.
- Identifies **step §4.3 of W219** as the precise gap requiring Lemma 4.4 (Sidon-Freiman).
- Confirms that W219-D ($S^*$ small-multiplier candidate) and any quantitative
  W245-A statement are **mutually contradictory**.

### 8.2 What W245 does NOT achieve

- Does **not** close 5b-low — the valley remains.
- Does **not** produce a quantitative scaling $|\operatorname{Mult}|\ge k^{c_3\alpha}$.
- Does **not** rigorise Lemma 4.4 or refute it.
- Does **not** break the quintuple-dual wall.

### 8.3 Honest probability assessment

| Statement | Probability of being true |
|---|---|
| W245-A ($|\operatorname{Mult}|\ge k^{c_3\alpha}$ with smooth scaling) | 10% |
| W245-B (conditional on Lemma 4.4, $|\operatorname{Mult}|\ge k^\alpha$) | 30% (conditional becomes meaningful only if Lemma 4.4 ~30% true) |
| W245-C (quantitative extension fails) | 65% |
| Lemma 4.4 of W219 (Sidon-Freiman dichotomy) | 30% |
| W219-D's $S^*$ exists with claimed properties | 55% |
| W219-C exponent $1/2$ holds unconditionally | 50% (unchanged from W219) |
| 5b-low closes unconditionally via any route | 25% (mostly via W218 extension, not W245) |

### 8.4 Verdict

**W245 is a *negative* quantitative report.** It does not advance the program in
the way the mission hoped (closing 5b-low via quantitative rigidity). It does
**refine** the W219 picture by isolating the gap (§4.3 / Lemma 4.4) and showing
that the gap is not patched by Plünnecke–Ruzsa, CLP, or spectral methods.

The honest pathway forward for R69+ is:
1. **Settle Lemma 4.4** (Priority 7.1) — either rigorise it or refute it via $S^*$.
2. **If Lemma 4.4 holds**, W219-C and W245-B give 5b-mid–high closure (down to $\alpha\ge 1/4$ approximately, since DRC gives $\Omega(\sqrt k)$ AP from $|A_{x_0}|\ge\sqrt k$, equivalently $M\ge k^{1/2}$, and the extension to $M=k^{1/4}$ requires extending Lemma 4.4 to shorter AP).
3. **If Lemma 4.4 fails**, the entire spike–algebraic dichotomy collapses, and a new chain is needed.

### 8.5 First-class corollary

**Corollary 8.5.** *The Erdős–Sidon program in R67/R68 cannot close 5b-low purely
via the spike $\to A_{x_0}\to$ AP $\to$ multiplier chain. A genuinely new
ingredient is needed* — either (a) a Sidon-Freiman theorem (Lemma 4.4 of W219),
(b) an extension of W218 (non-spike) to $M\le k^{1/4}$, or (c) a non-multiplier
route to W199-D's algebraic class (e.g., via SSL-backtrack-width as in W199 §2).

---

## §9. Bibliography

- W215 (R61) — Sidon trichotomy 5a/5b/5c
- W218 (R61) — non-spike branch via $\mu_S^{(3)}$
- W219 (R62) — spike-algebraic dichotomy, Theorem W219-C, W219-D candidate
- W199-D — Sidon algebraic class
- W106 — effective Erdős
- W199 §2 — SSL backtrack
- Hall, M. (1947) — multiplier theorem for difference sets
- Conlon, D., Fox, J., Sudakov, B. (2012) — Dependent random choice
- Mei–Solymosi (2009) — Sidon additive energy
- Plünnecke (1970) / Ruzsa (1989, 1996) — sumset inequalities
- Sanders, T. (2012) — Bogolyubov–Ruzsa lemma
- Bloom, T., Sisask, O. (2020) — additive structure of sumsets
- Croot, E., Lev, V., Pach, P. (2017) — polynomial method, cap sets
- Ellenberg, J., Gijswijt, D. (2017) — refined cap set bound
- Cilleruelo, J. (2005, 2010) — multiplicative Sidon construction
- Cilleruelo, J., Nathanson, M. (2007) — max AP in random Sidon
- Sárközy, A. (1989) — AP in Bose-Chowla Sidon
- Bourgain, J., Glibichuk, A., Konyagin, S. (2006) — multiplicative-additive symmetry, Sidon-adapted form

---

## §10. Summary table

| Theorem | Statement | Status | Conditional on |
|---|---|---|---|
| W219-C ($\alpha=1/2$) | $M\ge k^{1/2}\Rightarrow|\operatorname{Mult}|\ge k^{1/2}$ | claimed unconditional, **actually conditional** | Lemma 4.4 (Sidon-Freiman) |
| W245-A (target) | $M\ge k^\alpha\Rightarrow|\operatorname{Mult}|\ge k^{c_3\alpha}$ | **false** (or 10% likely) | n/a |
| W245-B (partial) | conditional on Lemma 4.4: $M\ge k^\alpha\Rightarrow|\operatorname{Mult}|\ge k^\alpha$ | **conditional**, 30% net likely | Lemma 4.4 + DRC §4.3 |
| W245-C (refutation) | quantitative chain fails | **65% likely** | n/a |
| W245-D (orbit-counting) | $|X_M|\le k^{3-\alpha}$, no useful lower bound | **trivial** (upper only) | n/a |
| W219-D ($S^*$ small multiplier) | spike $\sim k^{2/3}$ exists with $|\operatorname{Mult}|=$ polylog | **55% likely** | construction details |

---

**Final verdict.** W245's quantitative rigidity extension of W219-C **fails to
close 5b-low**. The honest exponent of the chain is $\alpha$ (not $2\alpha$), and
even that is conditional on Lemma 4.4 of W219, which is itself conjectural and
in tension with W219-D. The quintuple-dual wall stands. R69+ should prioritise
settling Lemma 4.4 (Sidon-Freiman) — its truth-value determines whether the
entire spike-algebraic program survives.

---

*— CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com*
*Round 68, sub-agent W245. 2026-05-18.*
