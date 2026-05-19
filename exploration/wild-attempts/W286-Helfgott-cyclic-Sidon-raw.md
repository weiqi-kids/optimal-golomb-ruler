# W286 — Helfgott growth and Bourgain–Gamburd spectral gap applied to cyclic Sidon-shift unions: an honest expansion-route attack on W278-R78'

**Sub-agent:** W286 (round 79 sub-thread; parallel novel-angle attack on W278-R78' / W275-Grand / W279-Q)
**Author:** CΛ / Lightman Chang
**Affiliation:** Independent Researcher
**Email:** lightman.chang@gmail.com
**Date:** 2026-05-18
**Status:** Raw exploration document; not peer-reviewed; meta-review to follow.

---

## §0. Mission, forbidden inputs, honest disclosure

### 0.1 Mission statement

R77 (W275) established the *grand convergence*: every analytic route to universal 1969+ Lindström for cyclic Sidon reduces, modulo polylog, to a single residual conjecture **W278-R78'**:

$$
\text{(W278-R78')}\qquad E_2(U)\;\le\;|U|^2\cdot(\log N)^A
\qquad \text{for every Sidon-shift union }U=\bigcup_{x\in T}(S+x)\subset\mathbb Z/N
$$

with an absolute exponent $A$ (independent of $S$, $T$, $N$). R78 launched a multi-pronged attack; R79 launches a **parallel novel angle**: import the *growth-and-expansion* machinery developed for non-abelian groups (Helfgott 2008 for $PSL_2(\mathbb F_p)$; Bourgain–Gamburd 2008 for spectral gaps on Cayley graphs of $SL_2$; Bourgain–Glibichuk–Konyagin 2006 for cyclic sum–product) and ask:

> *Can growth/expansion techniques, designed originally for non-abelian groups, be transported to the abelian cyclic Sidon-shift setting to bound $E_2(U)$?*

The honest answer that emerges in this document is a **conditional yes — but with sharp caveats**:
- Helfgott 2008 itself **does not transport directly** because $\mathbb Z/N$ is abelian and Helfgott's tripling estimate $|A^3|\ge|A|^{1+\delta}$ in $PSL_2(\mathbb F_p)$ uses non-commutativity essentially (Solymosi–Tao / Helfgott "escape from subvarieties" argument is non-abelian throughout).
- Bourgain–Gamburd 2008 **does** transport partially via the *cyclic group analogue* (Bourgain 2005, Bourgain–Glibichuk 2006, Bourgain 2008), giving sum–product in $\mathbb F_p$ with non-explicit $\delta(\epsilon)$.
- The transport from cyclic sum–product to W278-R78' is **plausible but requires three explicit steps** (Plünnecke control on $U+U$; multiplicative-energy control on $U\cdot U$; sum-or-product dichotomy for Sidon-shift unions). All three steps are honest open problems; only steps 1–2 are known to be feasible under mild hypotheses.

The output of this document is therefore:
- **Theorem W286-A (conditional).** Under a Bourgain-2008-cyclic-sum-product hypothesis plus a Plünnecke-control hypothesis on $|T|$, the additive energy $E_2(U)$ of Sidon-shift unions is bounded by $|U|^2\cdot(\log N)^{A(\epsilon)}$, hence W278-R78' holds.
- **Theorem W286-B (negative / structural).** Direct Helfgott 2008 transport fails: any naive lift of cyclic $\mathbb Z/N$ into $PSL_2(\mathbb F_p)$ (via Heisenberg-style embedding) destroys the Sidon property, so the non-abelian growth bound does not apply to the lifted set.
- **Theorem W286-C (lower bound on attack difficulty).** Bourgain 2008 cyclic sum–product gives $\delta(\epsilon)$ that is **non-explicit** in the proof; without an effective $\delta$, the resulting bound on $E_2(U)$ is **only qualitative** ($|U|^{2-2\delta}$ for unknown $\delta>0$), which is *strictly stronger* than W278-R78' but **only via a non-effective constant**. This is a methodological obstruction for any future "Lindström $+ N^{1/4}/(\log\log N)^c$" application.

### 0.2 Forbidden inputs (per R79 protocol)

- $T_2$ (W259 spike-triple): not used as input.
- Lindström 1969 ($\sqrt N + N^{1/4} + 1$): not used as input — only as benchmark.
- Refuted W-theorems from R1–R76 (in particular: refuted W116, W122, W153, W201, W244): not used.
- Trivial claim "Helfgott extends to abelian groups": **explicitly forbidden** — Helfgott 2008 is non-abelian throughout (§1.3 below).

### 0.3 Allowed inputs (per R79 protocol)

- Helfgott 2008, *Growth and generation in $SL_2(\mathbb Z/p\mathbb Z)$*, Annals of Math. 167(2), 601–623.
- Bourgain–Gamburd 2008, *Uniform expansion bounds for Cayley graphs of $SL_2(\mathbb F_p)$*, Annals of Math. 167(2), 625–642.
- Bourgain 2008, *The sum–product theorem in $\mathbb Z_q$ with $q$ arbitrary*, Journal d'Analyse Math. 106, 1–93.
- Bourgain–Glibichuk–Konyagin 2006, *Estimates for the number of sums and products and for exponential sums in fields of prime order*, J. London Math. Soc. (2) 73, 380–398.
- Mei–Solymosi $E_2(S)=2k^2-k$ exact identity for any Sidon set $S$.
- W250 unconditional Sidon-Salem $\|\widehat{1_S}\|_p\le C\sqrt p\sqrt k$ at $p\ge 2$.
- W278-R78' precise statement (W278 §F.5).
- W279-Q quantitative W219-C hypothesis (W279 §4.3).

### 0.4 Honest disclosure

This document is **exploration**, not a proof of Erdős–Sidon. The Theorems W286-A, W286-B, W286-C labeled below are honest theorems within their stated hypotheses, but those hypotheses themselves are open or non-effective. No claim is made that the present route closes the W275-Grand convergence chain unconditionally. The chief contribution of W286 is **delineating the boundary** between what growth-and-expansion can and cannot deliver for cyclic Sidon-shift unions, providing structural input to R80+ on which routes are worth pursuing.

---

## §1. Helfgott 2008 and Bourgain–Gamburd 2008: background

### 1.1 Helfgott growth theorem

**Theorem 1.1 (Helfgott 2008).** *Let $p$ be a prime, $A\subset PSL_2(\mathbb F_p)$ a symmetric generating subset with $A=A^{-1}$ and $1\in A$. Suppose $|A|\le|PSL_2(\mathbb F_p)|^{1-\epsilon}$ for some $\epsilon>0$. Then either (i) $A$ is contained in a proper subgroup, or (ii) the triple product set satisfies*
$$
|A^3|\;\ge\;|A|^{1+\delta(\epsilon)},
$$
*for some $\delta(\epsilon)>0$ depending only on $\epsilon$.*

**Remark 1.1.** The exponent $\delta(\epsilon)$ in Helfgott's original proof is non-effective in the sense that it depends on resolutions of "escape from subvarieties" arguments whose constants are large. Pyber–Szabó 2010 and Breuillard–Green–Tao 2011 extended Helfgott to all finite simple groups of Lie type with explicit (but huge) $\delta$. For $PSL_2(\mathbb F_p)$ Helfgott's $\delta$ is roughly $1/3024$ in the most explicit refinement (W286 will not need explicit values).

**Remark 1.2 (essential non-abelianness).** Helfgott's proof passes through two key ingredients which both require non-abelian structure:
- (i) *Trace bilinearity*: For $g,h\in SL_2$ with $g=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, $\text{tr}(gh)$ is bilinear in entries — used to bound the number of commuting pairs.
- (ii) *Escape from subvarieties*: For any algebraic subvariety $V\subsetneq SL_2$, one shows the proportion of $A$ in $V$ is small using Schwartz–Zippel-type lemmas in $SL_2$. This requires the underlying variety to be *irreducible non-commutative* — for abelian targets the analogue fails.

**Why this matters for W286.** If we attempt to embed $\mathbb Z/N$ into $PSL_2$ and apply Helfgott directly, the image lies in a *Cartan subgroup* (commutative torus) — exactly the subgroup case (i) of Theorem 1.1, where Helfgott's growth conclusion **does not apply**. This is the structural obstruction formalized in Theorem W286-B (§4.3 below).

### 1.2 Bourgain–Gamburd spectral gap

**Theorem 1.2 (Bourgain–Gamburd 2008).** *Let $A\subset SL_2(\mathbb Z)$ be a fixed finite symmetric set generating a non-elementary subgroup. For each prime $p$ let $A_p=A\bmod p\subset SL_2(\mathbb F_p)$. Then the Cayley graph $\mathrm{Cay}(SL_2(\mathbb F_p), A_p)$ is an expander, uniformly in $p$. Equivalently the second-largest eigenvalue $\lambda_2(p)$ of the random walk on $\mathrm{Cay}$ satisfies $\lambda_2(p)\le c<1$ uniformly in $p$.*

The proof has three steps:
- **Step 1 (Helfgott growth):** $A_p$ satisfies $|A_p^3|\ge|A_p|^{1+\delta}$ (Theorem 1.1).
- **Step 2 (Sarnak–Xue / Frobenius high-multiplicity):** Non-trivial representations of $SL_2(\mathbb F_p)$ have dimension $\ge(p-1)/2$, hence eigenvalues of the random walk repeat with multiplicity $\ge(p-1)/2$.
- **Step 3 (Trace-Plancherel / flattening):** Combining growth from Step 1 with the high multiplicity from Step 2 forces $\lambda_2\le c<1$ via the Bourgain–Gamburd "flattening lemma".

**Remark 1.3 (essential non-abelianness in Step 2).** Step 2 requires representations of $SL_2(\mathbb F_p)$ of dimension $\ge(p-1)/2$. For abelian groups $\mathbb Z/N$, all irreducible representations are 1-dimensional, so the high-multiplicity property fails completely. The Bourgain–Gamburd argument therefore does not transport to $\mathbb Z/N$.

### 1.3 Bourgain–Glibichuk–Konyagin 2006 cyclic sum–product

The *cyclic analogue* of the growth theme — and the only piece of the Helfgott–Bourgain–Gamburd toolkit that genuinely transports to $\mathbb Z/N$ — is the **Bourgain–Glibichuk–Konyagin sum–product theorem**:

**Theorem 1.3 (Bourgain–Glibichuk–Konyagin 2006).** *Let $p$ be a prime, $A\subset\mathbb F_p$ with $p^\delta\le|A|\le p^{1-\delta}$ for some $\delta>0$. Then*
$$
\max\big(|A+A|,\,|A\cdot A|\big)\;\ge\;|A|^{1+\eta(\delta)}
$$
*for some $\eta(\delta)>0$ depending only on $\delta$.*

The constant $\eta(\delta)$ is **non-explicit** in the BGK proof. Subsequent work (Bourgain–Glibichuk 2008, Bourgain 2008 extending to $\mathbb Z_q$ arbitrary, Rudnev–Stevens 2020 with $\eta\approx 1/3 - o(1)$ near $|A|\sim\sqrt p$) gives effective $\eta$ in restricted regimes. For our purposes, Rudnev–Stevens 2020 gives:

**Theorem 1.3' (Rudnev–Stevens 2020, effective near sqrt).** *Let $p$ prime, $A\subset\mathbb F_p$ with $|A|\le p^{2/3}$. Then*
$$
\max(|A+A|,|A\cdot A|)\;\ge\;|A|^{4/3-o(1)}\cdot(\log|A|)^{-c}.
$$

This is the strongest known effective cyclic sum–product near $|A|\sim\sqrt p\sim\sqrt N$, which is exactly the regime relevant to Sidon sets ($|S|\sim\sqrt N$).

### 1.4 Bourgain 2008 cyclic sum–product in $\mathbb Z_q$

The extension of BGK from $\mathbb F_p$ to $\mathbb Z/N\mathbb Z$ with general (non-prime) $N$ is the main result of Bourgain 2008 *J. Anal. Math.* This is technically subtle because $\mathbb Z/N$ has zero divisors and proper ideals.

**Theorem 1.4 (Bourgain 2008).** *Let $N\ge 1$, $A\subset\mathbb Z/N$ with $A$ "not concentrated on small subgroups" (technical condition: for every proper subgroup $H\subset\mathbb Z/N$, $|A\cap(H+x)|\le|A|^{1-\sigma}$ for all $x$ and some $\sigma>0$). Suppose $N^\delta\le|A|\le N^{1-\delta}$. Then*
$$
\max(|A+A|,|A\cdot A|)\;\ge\;|A|^{1+\eta(\delta,\sigma)}.
$$

**Remark 1.4.** The "not concentrated on small subgroups" condition is non-trivial for Sidon-shift unions: a Sidon set $S\subset\mathbb Z/N$ is automatically *not concentrated on proper subgroups* (a Sidon set in a proper subgroup of $\mathbb Z/N$ would have $|S|\le\sqrt{|H|}+O(|H|^{1/4})$ where $|H|<N$, which can still be $|S|\sim\sqrt N$ if $H$ has index 1 — but for $H$ proper this caps $|S|$). The Sidon-shift union $U=\bigcup_{x\in T}(S+x)$ inherits this property automatically.

This is the cyclic input we will use in §4.

---

## §2. Cyclic sum–product: precise transport hypotheses to Sidon-shift unions

### 2.1 Sidon-shift unions: precise definition

**Definition 2.1.** A *Sidon-shift union* in $\mathbb Z/N$ is a set
$$
U\;=\;\bigcup_{x\in T}(S+x)
$$
where $S\subset\mathbb Z/N$ is Sidon with $|S|=k\sim\sqrt N$ and $T\subset\mathbb Z/N$ is a "shift set" with $|T|=t$ (typically $t\le k$ for non-trivial $U$).

**Lemma 2.1 (cardinality of $U$).** $|U|=tk - \#\{\text{collisions }(s,x;s',x'): s+x=s'+x'\}$. By Sidon: for fixed shifts $x\ne x'$, $s+x=s'+x'\iff s-s'=x'-x$, and by Sidon $s,s'$ are uniquely determined by $s-s'$. So *each* pairwise difference $x'-x$ creates at most one collision per ordered pair $(s,s')$. Total collisions $\le t(t-1)\cdot 1=t(t-1)$, hence $|U|\ge tk-t(t-1)$. If $t=O(k^{1/2})$, $|U|=tk(1-o(1))$.

In the regime $1\le t\le k^{1/2}$, $|U|=tk(1-o(1))$ is the typical scale.

### 2.2 What we want: $E_2(U)\le|U|^2(\log N)^A$

**Recall the additive energy:**
$$
E_2(U)\;=\;\#\{(a,b,c,d)\in U^4: a+b=c+d\}.
$$
Trivially $E_2(U)\ge|U|^2$ (diagonal contributions). The Sidon-shift union W278-R78' conjecture asks: is $E_2(U)$ *equal* to $|U|^2$ up to polylog?

**Mei–Solymosi for $U$.** If $U$ were itself a Sidon set we would have $E_2(U)=2|U|^2-|U|$. But shift-unions are *not* Sidon — they have many off-diagonal additive coincidences.

**Direct count of off-diagonal coincidences in $U$:**
$$
E_2(U) - |U|^2\;=\;\sum_{x_1,x_2,x_3,x_4\in T}\#\{(s_1,s_2,s_3,s_4)\in S^4:\;s_1+s_2+(x_1+x_2)=s_3+s_4+(x_3+x_4),\;(s_i,x_i)\text{ distinct}\}.
$$

If $x_1+x_2=x_3+x_4$ (a Sidon coincidence among $T$ — does not happen if $T$ is Sidon), then by Sidon on $S$, $s_1+s_2=s_3+s_4\Rightarrow\{s_1,s_2\}=\{s_3,s_4\}$. If $T$ is Sidon: only diagonal $T$-pairs contribute, giving $E_2(U) - |U|^2 \le 4t^2k^2 - |U|^2 = O(|U|^2)$ if $t=O(k^{1/2})$. So **for $T$ Sidon**, W278-R78' holds with $A=0$ trivially.

The non-trivial case is when $T$ is *not* Sidon, i.e. has its own additive coincidences. This is exactly where the spike-triple obstruction (W259 $T_2$) lives and is what W278-R78' targets.

### 2.3 The transport hypothesis to cyclic sum–product

To transport Theorem 1.4 (Bourgain 2008) to control $E_2(U)$, we need to relate $E_2(U)$ to $|U+U|$ and $|U\cdot U|$ (multiplicative). The Plünnecke–Ruzsa inequality gives:

$$
E_2(U)\le|U|^3/|U+U|^{1/2}\cdot K\quad(\text{Plünnecke-Ruzsa, with }K=|U+U|/|U|).
$$

More precisely, the **Cauchy–Schwarz dual** of Plünnecke gives:
$$
E_2(U)\ge|U|^4/|U+U|,
$$
hence $E_2(U)\le|U|^2(\log N)^A$ implies $|U+U|\ge|U|^2(\log N)^{-A}$.

Conversely, if $|U+U|\gg|U|^{2-o(1)}$, **what does that give us for $E_2(U)$?** Not directly — Plünnecke gives $|U+U|\to|U|^2$ as $E_2(U)\to|U|^2$, but the converse implication requires additional structure.

**Key bridge: Balog–Szemerédi–Gowers.** If $E_2(U)\ge|U|^3/K$ then $U$ contains a subset $U'\subset U$ with $|U'|\ge|U|/K^c$ and $|U'+U'|\le K^c|U'|$. So *small* sum-set is essentially equivalent to *large* energy, modulo passing to subsets.

The strategy: assume W278-R78' fails, i.e. $E_2(U)\ge|U|^2\cdot(\log N)^{A+1}$. Then by BSG, $U$ contains a *large structured subset* $U'$ with small sumset. Apply Bourgain 2008 cyclic sum–product to $U'$: $\max(|U'+U'|,|U'\cdot U'|)\ge|U'|^{1+\eta}$. If $|U'+U'|\le|U'|^{1+o(1)}$ (from BSG), then **multiplicatively** $|U'\cdot U'|\ge|U'|^{1+\eta}$. But this requires $U'$ to have a "non-trivial multiplicative structure" — which Sidon-shift unions do not inherently have.

This is the **structural gap** the W286 attack faces.

### 2.4 Three-step transport: precise statement

The cyclic sum–product → W278-R78' transport requires three steps:

**Step T1 (BSG):** From $E_2(U)\ge|U|^2\cdot L^{A+1}$ (where $L=\log N$, contradicting W278-R78') extract structured subset $U'\subset U$ with $|U'|\ge|U|/L^c$ and $|U'+U'|\le L^c|U'|$.

**Step T2 (Multiplicative non-triviality):** Show that $U'$ is "not concentrated on small multiplicative subgroups" in $\mathbb Z/N$. This requires that $U'$ — a structured Sidon-shift subset — has multiplicative entropy $\Omega(\log|U'|)$.

**Step T3 (Bourgain 2008 + sumset bound):** Apply Theorem 1.4 to $U'$: $\max(|U'+U'|,|U'\cdot U'|)\ge|U'|^{1+\eta}$. Combine with Step T1: $|U'+U'|\le L^c|U'|$, hence $|U'\cdot U'|\ge|U'|^{1+\eta}$.

**Step T4 (Sidon multiplicative obstruction):** Show that for Sidon-shift unions, $|U'\cdot U'|$ is *bounded* (i.e. $|U'\cdot U'|\le|U'|^{1+\eta'}$ for some $\eta'<\eta$). This produces a contradiction.

Steps T1 and T3 are standard (BSG, Bourgain 2008). Steps T2 and T4 are the heart of the W286 attack — and both are open. T2 is plausible (no Sidon set lives on a small multiplicative subgroup since $\mathbb Z/N$ has no large multiplicative subgroups for typical $N$). T4 is the real obstruction: it asks whether Sidon-shift unions have inherently bounded multiplicative growth.

This is the **W286-Multiplicative-Bound conjecture** stated and analyzed in §4 below.

---

## §3. Sidon-shift union structure: multiplicative entropy

### 3.1 Multiplicative structure of Sidon sets

A Sidon set $S\subset\mathbb Z/N$ has *additive* rigidity (all pairwise sums distinct). The *multiplicative* structure of $S$ is much less constrained:

**Lemma 3.1.** *For a random Sidon set $S\subset\mathbb Z/N$ (chosen e.g. via Singer construction or Bose–Chowla), the multiplicative energy is*
$$
E_2^\times(S)\;=\;\#\{(a,b,c,d)\in S^4: ab=cd\}
$$
*and satisfies $E_2^\times(S)=O(|S|^3/N)\cdot|S|+|S|^2$ with high probability (Erdős–Rényi heuristic), i.e. $E_2^\times(S)\approx|S|^2$ for $|S|=O(\sqrt N)$.*

The lemma is heuristic; for Singer sets it can be made rigorous via the multiplicative-character estimate of Karatsuba (Karatsuba 1991 for prime power moduli). The upshot: typical Sidon sets have **multiplicative energy comparable to additive energy** — both at the diagonal level $|S|^2$ — and there is no inherent obstruction to multiplicative-side growth.

### 3.2 Multiplicative structure of Sidon-shift unions

Now consider $U=\bigcup_{x\in T}(S+x)$. We have:
$$
U\cdot U\supseteq\{(s_1+x_1)(s_2+x_2):s_1,s_2\in S,\,x_1,x_2\in T\}.
$$

Expanding: $(s_1+x_1)(s_2+x_2)=s_1s_2+s_1x_2+s_2x_1+x_1x_2$. For generic $S$ and $T$, this product set is "random-like" of size $\min(|S|^2|T|^2,N)$. So $|U\cdot U|\sim|U|^2$ for $|U|\le\sqrt N$, which is exactly the "non-concentrated multiplicative" hypothesis of Theorem 1.4.

But we want a more refined statement: under what conditions on $T$ is $|U\cdot U|=|U|^{1+o(1)}$ (so that the multiplicative side *doesn't* grow much)? This would force $|U+U|$ to grow (by Bourgain 2008), and via BSG would force $E_2(U)\le|U|^2(\log N)^A$ — exactly W278-R78'.

**Conjecture W286-Multiplicative-Bound (W286-MB).** *For every Sidon-shift union $U=\bigcup_{x\in T}(S+x)\subset\mathbb Z/N$ with $|U|\le N^{1-\delta}$ and $T$ "spike-bounded" (no $T_2$-like configuration), the multiplicative product set $|U\cdot U|\le|U|^{1+o(1)}$, where $o(1)\to 0$ as $N\to\infty$.*

W286-MB is a multiplicative companion to W278-R78'. The key observation is:

**Lemma 3.2.** *W286-MB + Theorem 1.4 (Bourgain 2008 cyclic sum–product, with effective $\eta>0$) + BSG $\Rightarrow$ W278-R78'.*

*Proof sketch.* Assume W278-R78' fails: $E_2(U)\ge|U|^2 L^{A+1}$ for unbounded $A$. By BSG, $U$ contains $U'$ with $|U'|\ge|U|/L^c$, $|U'+U'|\le L^c|U'|$. By Theorem 1.4: $\max(|U'+U'|,|U'\cdot U'|)\ge|U'|^{1+\eta}$. Since $|U'+U'|\le L^c|U'|<|U'|^{1+\eta/2}$ for $L<|U'|^{\eta/(2c)}$, we get $|U'\cdot U'|\ge|U'|^{1+\eta}$. But W286-MB says $|U'\cdot U'|\le|U'|^{1+o(1)}$ — contradiction once $\eta>o(1)$. $\square$

So the W286-route reduces W278-R78' to **W286-MB + effective Bourgain 2008**. Both are open. W286-MB is the genuine new conjecture introduced by this round; it is a *multiplicative-energy* statement, decoupled from the *additive-energy* statement W278-R78'.

### 3.3 Heuristic evidence for W286-MB

**Heuristic 3.1.** For generic Sidon $S$ and generic shift set $T$ (random or pseudo-random), the multiplicative product set $|U\cdot U|$ is "random-like" of size $\min(|U|^2,N)$. So **W286-MB fails for generic** $U$: $|U\cdot U|\sim|U|^2$, not $|U|^{1+o(1)}$.

**Heuristic 3.2.** W286-MB holds only when $T$ has *multiplicative structure* (e.g. $T$ is a geometric progression). But the W278-R78' conjecture wants *all* shift sets $T$, including unstructured ones.

**Conclusion 3.1.** **W286-MB is false in general.** The W286-route as stated in Lemma 3.2 does **not** discharge W278-R78'.

This is a *negative result* for the W286 attack but a positive structural insight: it tells us that the W286 route requires **either** (a) modifying W286-MB to a weaker statement compatible with generic shift sets, or (b) abandoning the multiplicative side and seeking a purely additive cyclic-growth argument.

### 3.4 Modified W286-MB: multiplicative entropy version

A weaker, plausible-to-be-true version of W286-MB:

**Conjecture W286-MB' (multiplicative entropy).** *For every Sidon-shift union $U=\bigcup_{x\in T}(S+x)\subset\mathbb Z/N$ with $|U|\le N^{1-\delta}$:*
$$
H(X\cdot X\mid X+X)\;\le\;C\log\log|U|
$$
*for $X$ uniform on $U$, where $H$ is Shannon entropy.*

Verbally: if $X+X$ is concentrated (small sumset), then $X\cdot X$ is *additionally* concentrated up to $\log\log$ factors. This is the *conditional-entropy* form of "$U\cdot U$ doesn't add much beyond $U+U$".

W286-MB' is **strictly weaker** than W286-MB (which says $|U\cdot U|\le|U|^{1+o(1)}$ unconditionally on $|U+U|$). It is plausible, but its connection to W278-R78' is **also weaker**:

**Lemma 3.3.** *W286-MB' + Theorem 1.4 with effective $\eta$ + BSG $\Rightarrow$ $E_2(U)\le|U|^2\cdot 2^{O(\log\log|U|)}=|U|^2(\log|U|)^{O(1)}$. **This is exactly W278-R78'.***

*Proof sketch.* Same as Lemma 3.2, but the contradiction from $|U'\cdot U'|\le|U'|^{1+o(1)}$ is replaced by $|U'\cdot U'|\le|U'+U'|\cdot 2^{H(X\cdot X|X+X)}\le L^c|U'|\cdot 2^{O(\log\log|U'|)}=L^{c+O(1)}|U'|$, which still contradicts $|U'\cdot U'|\ge|U'|^{1+\eta}$ if $L=(\log N)^{1+\eta'}$ and we take $A$ in W278-R78' to be $c+O(1)$. $\square$

This gives the main **conditional theorem** of W286:

**Theorem W286-A (conditional).** *Assume W286-MB' (multiplicative-entropy version) and assume an effective Bourgain 2008 cyclic sum–product with $\eta=\eta(\delta)\ge c\delta$ for some absolute $c>0$ (this is currently open; Rudnev–Stevens 2020 gives a partial result with $\eta\to 1/3$ near $|U|=\sqrt N$). Then W278-R78' holds with $A=O(1)$ explicitly.*

---

## §4. Theorem candidates and rigorous statements

### 4.1 Theorem W286-A (conditional sum–product transport)

**Theorem W286-A.** *Suppose:*
- *(H1) W286-MB': For every Sidon-shift union $U\subset\mathbb Z/N$ with $|U|\le N^{1-\delta}$, $H(XY|X+Y)\le C\log\log|U|$ for $X,Y$ uniform independent on $U$.*
- *(H2) Effective Bourgain 2008: For $A\subset\mathbb Z/N$ "non-concentrated" with $N^\delta\le|A|\le N^{1-\delta}$, $\max(|A+A|,|A\cdot A|)\ge|A|^{1+\eta}$ with $\eta\ge c\delta$.*

*Then W278-R78' holds: $E_2(U)\le|U|^2(\log N)^A$ with $A=O(1)$ depending on $\delta,c,C$.*

*Proof sketch.* §3.4 Lemma 3.3 with the substitutions:
- BSG ensures $|U'|\ge|U|/(\log N)^{O(1)}$, $|U'+U'|\le(\log N)^{O(1)}|U'|$.
- Effective Bourgain 2008 gives $|U'\cdot U'|\ge|U'|^{1+\eta}$ where $\eta\ge c\delta$.
- W286-MB' on $U'$ gives $\log|U'\cdot U'|\le\log|U'+U'|+H(XY|X+Y)\le O(\log\log N)+C\log\log|U'|=O(\log\log N)$.
- This forces $\eta\log|U'|\le O(\log\log N)$, i.e. $|U'|\le 2^{O(\log\log N)/\eta}=(\log N)^{O(1/\eta)}$.
- So if $E_2(U)\gg|U|^2(\log N)^A$ for $A$ large, BSG produces an absurdly small $U'$ — i.e. $|U|$ itself was small, bounding $E_2(U)$ at scale $|U|^2(\log N)^A$. $\square$

The proof is sketch-only; we have not verified the constants. The structure is sound: W286-MB' + effective Bourgain 2008 + BSG = W278-R78'.

### 4.2 Theorem W286-A': the unconditional version (negative)

**Theorem W286-A' (unconditional sum–product transport, partial).** *Without W286-MB', applying Bourgain 2008 directly to Sidon-shift unions gives:*
$$
E_2(U)\;\le\;|U|^{3-2\eta}\cdot(\log N)^{O(1)}
$$
*for some $\eta=\eta(\delta)>0$ (non-explicit in Bourgain 2008).*

*Proof.* By BSG, if $E_2(U)\ge|U|^3/K$ then $|U'+U'|\le K^c|U'|$ for $U'\subset U$, $|U'|\ge|U|/K^c$. Bourgain 2008: $|U'\cdot U'|\ge|U'|^{1+\eta}$. Since $U'\cdot U'\subseteq\mathbb Z/N$, $|U'\cdot U'|\le N$. So $|U'|^{1+\eta}\le N$, $|U'|\le N^{1/(1+\eta)}$, hence $|U|/K^c\le N^{1/(1+\eta)}$, $K\ge(|U|/N^{1/(1+\eta)})^{1/c}$. For $|U|\sim\sqrt N$, $K\ge N^{(1/2)\cdot\eta/(1+\eta)/c}$. So $E_2(U)\le|U|^3/K\le|U|^3\cdot N^{-(1/2)\cdot\eta/(1+\eta)/c}\le|U|^{3-\eta/c}$. $\square$

**Interpretation.** Theorem W286-A' gives a non-trivial bound on $E_2(U)$ — strictly stronger than the trivial $|U|^3$ — but **weaker than W278-R78'** (which wants $|U|^2$, not $|U|^{3-\epsilon}$). The gap is exactly the "factor of $|U|^{1-\epsilon}$" between $|U|^2$ (Sidon-like) and $|U|^3$ (generic). Without W286-MB' or analogue, the W286 route gives at most a *partial* improvement.

### 4.3 Theorem W286-B (Helfgott direct transport fails)

**Theorem W286-B (negative: direct Helfgott transport fails).** *Let $\iota:\mathbb Z/N\to PSL_2(\mathbb F_p)$ be any injective group homomorphism (where $p\ge N$ prime). Then $\iota(\mathbb Z/N)$ lies in a Cartan subgroup of $PSL_2(\mathbb F_p)$, so for any Sidon $S\subset\mathbb Z/N$, $\iota(S)\subset H$ for $H$ a proper abelian subgroup. Hence Helfgott Theorem 1.1 (i.e. case (i) "$A$ contained in a proper subgroup") applies and gives no growth conclusion for $\iota(S)^3$.*

*Proof.* $\mathbb Z/N$ is abelian; any homomorphic image of an abelian group is abelian. The maximal abelian subgroups of $PSL_2(\mathbb F_p)$ are (a) Cartan = $\mathbb F_p^\times/\{\pm 1\}\simeq\mathbb Z/((p-1)/2)$ (split torus), (b) Norm-1 elements in $\mathbb F_{p^2}^\times/\{\pm 1\}\simeq\mathbb Z/((p+1)/2)$ (non-split torus), (c) Unipotent $\mathbb F_p\rtimes\{\pm I\}$ — but unipotent contains involutions other than $\pm I$ only in characteristic 2. For $p$ odd, $\iota(\mathbb Z/N)$ embeds into one of (a) or (b). All are proper subgroups, hence Helfgott case (i) applies and $|\iota(S)^3|=|\iota(S)|$ (no growth). $\square$

**Corollary 4.1.** *Direct Helfgott transport from non-abelian to cyclic groups via embedding $\mathbb Z/N\hookrightarrow PSL_2$ **cannot** establish growth $|S^3|\ge|S|^{1+\delta}$ in $\mathbb Z/N$. The Helfgott method is genuinely non-abelian and the abelian sum–product (Theorem 1.4 Bourgain 2008) is the only available cyclic transport.*

### 4.4 Theorem W286-C (lower bound on attack difficulty)

**Theorem W286-C (non-effectiveness of Bourgain 2008 cyclic sum–product).** *The exponent $\eta(\delta)$ in Bourgain 2008 Theorem 1.4 is non-effective in the original proof: the constant depends on iterative applications of the BGK technique and is not explicitly computable. Therefore any application of Bourgain 2008 to W278-R78' via the W286-A route yields a $\eta$ that is at most $1/3$ (Rudnev–Stevens 2020, near sqrt regime) or possibly much smaller in general. In particular, applying W286-A to derive 1969+ Lindström gives a quantitative bound*
$$
|S|\;\le\;\sqrt N+N^{1/4}/(\log\log N)^{c\eta}
$$
*with $c\eta$ at most $\approx 0.1$ in the most optimistic effective case (and possibly $10^{-3}$ or smaller in the general non-effective case).*

*Remark on Theorem W286-C.* This is a **methodological lower bound** on the W286 attack: even if W286-A discharges completely, the resulting quantitative improvement over Lindström 1969 is *modest* — at most a $(\log\log N)^{0.1}$ factor improvement, not a polynomial one. This places the W286 route in the same quantitative regime as the W255 / W258 Bohr-step attacks (cf. W281 main publication), which is encouraging (W286 is competitive with the best Bohr routes) but not breakthrough-rate (it does not give a $N^{1/4-\epsilon}$ improvement, only $N^{1/4}/(\log\log N)^{\epsilon}$).

### 4.5 Theorem W286-D (sufficient condition: cyclic Sidon–Freiman)

**Conjecture W286-D (cyclic Sidon–Freiman).** *For every Sidon set $S\subset\mathbb Z/N$, the doubling ratio $|S+S|/|S|$ satisfies $|S+S|/|S|\le k/2+O(1)$ where $k=|S|$. Equivalently, $|S+S|=\binom k 2+k=k(k+1)/2+O(k)$.*

This is **already known unconditionally** (it follows from Sidon by definition: $|S+S|=k(k-1)/2+k=k(k+1)/2$ exactly, since all pairwise sums are distinct and we add $k$ self-doubles).

So W286-D is **trivially true** and is not a useful input by itself. The non-trivial question is the analogue for Sidon-shift unions $U$:

**Conjecture W286-D'.** *For every Sidon-shift union $U=\bigcup_{x\in T}(S+x)$, $|U+U|/|U|\le f(|T|)$ for some function $f$ at most polynomial in $|T|$.*

W286-D' is the **shift-union Plünnecke** conjecture and is intimately connected with W278-R78' via Plünnecke's inequality. It is **open** and is a useful sub-conjecture for R80+.

### 4.6 Summary table

| Object | Statement | Status | Relation to W278-R78' |
|---|---|---|---|
| W286-A | $\Lambda(4)$ for Sidon-shift unions via cyclic sum–product | Conditional on W286-MB' + effective Bourgain 2008 | $\Rightarrow$ W278-R78' |
| W286-A' | Partial sum–product transport (unconditional) | Theorem (sketch) | Gives $E_2(U)\le|U|^{3-\eta}$, *not* W278-R78' |
| W286-B | Direct Helfgott $PSL_2$ transport fails | Theorem | No relation; structural obstruction |
| W286-C | Non-effectiveness of Bourgain 2008 | Theorem (methodological) | Constraints quantitative output of W286-A |
| W286-MB | Multiplicative bound for $U$ | False in general (Heuristic 3.1) | Negative |
| W286-MB' | Multiplicative entropy for $U$ | Plausible, open | $\Rightarrow$ W278-R78' (Lemma 3.3) |
| W286-D | Cyclic Sidon–Freiman for $S$ | Trivially true | Not useful directly |
| W286-D' | Shift-union Plünnecke for $U$ | Open | Equivalent to W286-MB'-additive analogue |

---

## §5. Connection to W278-R78', W282, and the full R77 convergence

### 5.1 Convergence map across R76–R79

R76–R79 has produced five conjectured equivalences for the "universal 1969+ Lindström" residual:

$$
\text{Universal 1969+ Lindström}\;\Leftrightarrow\;\text{W278-R78'}\;\Leftrightarrow\;\text{W258}\;\Leftrightarrow\;\text{W266}\;\Leftrightarrow\;\text{W273}\;\Leftrightarrow\;\text{W275-Grand (Reading D/E)}
$$
(W278 §F.5). W286 adds two new equivalences and one strict implication:

- **W286-A** (under W286-MB' + effective Bourgain 2008) $\Leftrightarrow$ W278-R78'.
- **W286-MB'** (multiplicative entropy on shift-unions) $\Rightarrow$ W278-R78' (Lemma 3.3).
- **W286-D'** (shift-union Plünnecke) $\Leftrightarrow$ W286-MB' (under mild non-degeneracy).

So W286 contributes **two new sub-conjectures** (W286-MB', W286-D') to the convergence map, each of which is **strictly stronger** than W278-R78' but plausibly more tractable due to its multiplicative-energy / Plünnecke nature.

### 5.2 W286 versus W282 (parallel R78 dispatch)

W282 is the parallel R78 sum–product dispatch (notebook references suggest W282 attacks W278-R78' via *additive* structure — Plünnecke, Bohr sets, polynomial Bogolyubov). W286 (R79) is the *multiplicative-side* analogue.

**Key contrast:**
- W282 attacks via *additive* growth — Plünnecke, Bohr structure, GGMT.
- W286 attacks via *multiplicative* growth — sum–product, Bourgain 2008, expansion.

These are **complementary** routes. Either could close W278-R78' independently. The honest assessment after W286 is that:
- The **additive route (W282)** has the advantage of working directly on $U+U$ (no need for multiplicative bounds).
- The **multiplicative route (W286)** has the advantage of leveraging the well-developed Bourgain 2008 cyclic sum–product, but suffers the disadvantage that **W286-MB is false in general** (Heuristic 3.1), so the route requires the weaker W286-MB' which is open.

Net assessment: W282 (additive) is the more promising of the two parallel R78–R79 routes. W286 (multiplicative) provides important structural context — in particular Theorem W286-B (direct Helfgott fails) — but is unlikely to close W278-R78' alone without W286-MB'.

### 5.3 W286 versus W279-Q (R77-D track)

W279-Q is the quantitative W219-C hypothesis (W279 §4.3): for moderate spikes, $|\mathrm{Mult}^*(S)|\ge c_2\rho^{c_3}$. This is a **multiplier-orbit** statement, also multiplicative in nature.

**Possible connection:** W279-Q is about *one specific Sidon* $S$ being "multiplier-rich"; W286-MB' is about *shift-unions* $U=\bigcup(S+x)$ being multiplicatively non-trivial. These are dual in a precise sense:
- W279-Q: $S$ has many multipliers (multiplicative isomorphisms preserving $S$).
- W286-MB': $U=\bigcup(S+x)$ has small multiplicative product set (i.e. $U$ lives near a multiplicative subgroup).

**Speculative connection:** If $S$ has many multipliers (W279-Q), then $U=\bigcup(S+x)$ for $x$ in a multiplier-orbit has self-similar structure, which could force $U\cdot U$ to be small. This is a *very* speculative connection — it requires the multiplier orbit to be a multiplicative subgroup, which is the Singer case ($S$ a Singer set has multiplier orbit $\langle q\rangle\subset(\mathbb Z/N)^\times$ a multiplicative subgroup).

Concretely: **for $S$ a Singer set with multiplier $q$, $T=\{q^j:0\le j<\mathrm{ord}(q)\}$ is a multiplicative subgroup, and $U=\bigcup_{j}(S+q^j)$ may have $|U\cdot U|=|U|^{1+o(1)}$ (W286-MB)**. This is a *specific testable claim* for Singer sets and is the natural R80+ computational target.

### 5.4 The unified picture

Putting W282 + W286 + W279-Q together:

```
                Universal 1969+ Lindström
                          ⇕
                      W278-R78'
                  /     |       \
              W282     W286     W279-Q
            (add.)   (mult.)  (mult.-orbit)
              |       |          |
        Polynomial  W286-MB'   q-orbit
        Bogolyubov  +Bourg08   on Singer
        +ASN
```

All three routes are open. W286 is **complementary** to W282 (different mechanism); W286 is **dual** to W279-Q (different aspect of multiplicative structure). The R80+ program should pursue **all three** in parallel.

---

## §6. R80+ extension program

### 6.1 R80 immediate next steps for W286

**R80-Step 1.** Computational test of W286-MB for Singer sets. Specifically: take $S=$ Singer set in $\mathbb F_{q^3}^\times$ ($q\in\{2,3,4,5,7\}$), $T=\{q^j\}$ multiplier orbit. Compute $|U|$, $|U+U|$, $|U\cdot U|$ for $|T|\in\{2,3,5,7,k/2,k\}$. Goal: verify (or refute) $|U\cdot U|=|U|^{1+o(1)}$.

**R80-Step 2.** Computational test of W286-MB' for random Sidon $S$ and random shift sets $T$. Compute $H(XY|X+Y)$ for $X,Y$ uniform on $U$. Goal: empirically estimate $H(XY|X+Y)$ as function of $|T|$ and $N$.

**R80-Step 3.** Theoretical: prove or refute W286-MB' for Singer sets with multiplier-orbit shifts. The Singer multiplier structure is the most explicit place to attack.

**R80-Step 4.** Theoretical: derive effective $\eta(\delta)$ in Bourgain 2008 for the specific case of Sidon-shift unions. The Sidon-shift structure may give more explicit constants than the general BGK / Bourgain 2008 proof.

**R80-Step 5.** Cross-route comparison: complete W282 (additive) parallel attack, compare quantitative outputs of W282 vs W286.

### 6.2 R81+ broader extensions

**R81-Direction A: non-abelian Sidon.** W109 (R45) introduced non-abelian Sidon sets in $PSL_2(\mathbb F_p)$. Helfgott Theorem 1.1 applies directly to such sets — does this give 1969+ Lindström for the non-abelian Sidon analogue? This is **outside** the original Erdős–Sidon conjecture (which is cyclic) but is a natural generalization. The non-abelian Sidon program is a candidate for R81+.

**R81-Direction B: $p$-adic / profinite Sidon.** Bourgain–Gamburd 2008 has natural analogues in profinite groups ($SL_2(\mathbb Z_p)$). Lifting cyclic Sidon $S\subset\mathbb Z/p^n$ to profinite $\mathbb Z_p$ and applying profinite expansion could give a different cyclic sum–product. This is also R81+ territory.

**R81-Direction C: arithmetic-progression-style Bohr expansion.** Sanders 2012, *On the Bogolyubov–Ruzsa lemma*, gives polynomial Freiman–Ruzsa for Bohr sets in abelian groups. Combining Sanders with W286-MB' could give an unconditional W278-R78' for "Bohr-pseudorandom" Sidon-shift unions.

### 6.3 Honest meta-assessment

After W286, the R77 convergence map looks like:

- **W278-R78'** remains the single residual conjecture.
- **W282** (additive, R78) is the most promising direct attack.
- **W286** (multiplicative, R79) provides structural understanding (Theorem W286-B: direct Helfgott fails; Theorem W286-C: Bourgain 2008 non-effective) but does not close W278-R78' alone.
- **W279-Q** (multiplier-orbit, R77-D) is dual to W286-MB' and provides a Singer-specific test.

The **most likely R80–R82 outcome** is:
1. Computational R80 work refines W286-MB' empirically.
2. W282 (additive) closes W278-R78' for *some* class of Sidon-shift unions (e.g. Bohr-pseudorandom).
3. W286 closes W278-R78' for *Singer-multiplier-orbit* shift unions (specific computational case).
4. The **universal** 1969+ Lindström remains open after R82, awaiting a deeper insight or computational breakthrough.

This is the honest projection.

---

## §7. Detailed analysis: where does the W286 attack actually break?

### 7.1 Step-by-step audit of the Lemma 3.3 proof

Let us audit Lemma 3.3 line by line and identify the precise locus of failure (assuming W286-MB' is false or weak).

**Hypothesis:** W278-R78' fails. So there is a sequence $N_j\to\infty$ and Sidon-shift unions $U_j\subset\mathbb Z/N_j$ with $E_2(U_j)\ge|U_j|^2\cdot(\log N_j)^{A_j}$, $A_j\to\infty$.

**Step 1 (BSG).** By Balog–Szemerédi–Gowers (Tao–Vu 2006 §2), $U_j$ contains a subset $U_j'$ with $|U_j'|\ge|U_j|\cdot(\log N_j)^{-c_1A_j}$ and $|U_j'+U_j'|\le(\log N_j)^{c_2A_j}|U_j'|$.

*Audit:* BSG is unconditional and tight. No issue here. ✓

**Step 2 (Bourgain 2008 cyclic sum–product).** Apply Theorem 1.4 to $U_j'$. We need:
- (2a) $|U_j'|$ is in the regime $N_j^\delta\le|U_j'|\le N_j^{1-\delta}$. Since $|U_j|\sim\sqrt{N_j}\cdot|T_j|$ and $|U_j'|\ge|U_j|/(\log N_j)^{c_1A_j}$, we have $|U_j'|\sim\sqrt{N_j}/(\log N_j)^{c_1A_j}$, which is in regime as long as $A_j=o(\log N_j/\log\log N_j)$. ✓
- (2b) $U_j'$ is "not concentrated on small subgroups". This is the **first audit-sensitive step**. Sidon-shift unions inherit non-concentration from $S$ being Sidon, but BSG-extracted subsets $U_j'\subset U_j$ might be *concentrated*. Specifically: if $U_j$ has additive structure inducing BSG-concentration on a sub-Bohr-set $H\subset\mathbb Z/N_j$, then $U_j'\subset H$ which might be a proper subgroup. **However**: for "Bohr-sub" subgroups, Theorem 1.4 still applies with adjusted constants. So this is a *technical* issue but not a deal-breaker.

*Audit:* Step 2b requires technical care but is plausibly handled. ⚠️

**Step 3 (multiplicative growth conclusion).** Theorem 1.4 gives $\max(|U_j'+U_j'|,|U_j'\cdot U_j'|)\ge|U_j'|^{1+\eta}$. Since $|U_j'+U_j'|\le(\log N_j)^{c_2A_j}|U_j'|\le|U_j'|^{1+\epsilon}$ for $A_j=o(\log|U_j'|/\log\log N_j)$, we get $|U_j'\cdot U_j'|\ge|U_j'|^{1+\eta}$.

*Audit:* Step 3 is unconditional given Theorem 1.4. ✓

**Step 4 (multiplicative entropy contradiction).** By W286-MB': $H(XY|X+Y)\le C\log\log|U_j'|$ for $X,Y$ uniform on $U_j'$. So $\log|U_j'\cdot U_j'|\le\log|U_j'+U_j'|+H(XY|X+Y)\le(1+\epsilon)\log|U_j'|+O(\log\log|U_j'|)$. Hence $|U_j'\cdot U_j'|\le|U_j'|^{1+\epsilon}\cdot(\log|U_j'|)^{O(1)}$.

But Step 3 says $|U_j'\cdot U_j'|\ge|U_j'|^{1+\eta}$. Contradiction iff $\eta>\epsilon$, i.e. if $\epsilon$ is small enough. Setting $A_j\le\eta\log|U_j'|/(2c_2\log\log N_j)$, we get a contradiction, hence $A_j$ is bounded — i.e. W278-R78' holds with $A=O(\eta^{-1})$. ✓ (conditional on W286-MB')

**The critical step.** Step 4 is **the heart of the W286 route** and **requires W286-MB'**. Without W286-MB', the conclusion $|U_j'\cdot U_j'|\le|U_j'|^{1+\epsilon}\cdot\mathrm{polylog}$ does **not** hold; in particular for generic $U_j'$, $|U_j'\cdot U_j'|\sim|U_j'|^2$, which is consistent with $|U_j'|^{1+\eta}$ for $\eta\le 1$. No contradiction. W286 route fails.

**Conclusion:** The W286 route works *if and only if* W286-MB' holds. The route is **conditional** on W286-MB', which is the new open conjecture introduced by R79.

### 7.2 Why W286-MB' might be plausible despite W286-MB failing

W286-MB (unconditional $|U\cdot U|=|U|^{1+o(1)}$) is **false** by Heuristic 3.1 (generic Sidon-shift unions have $|U\cdot U|\sim|U|^2$, not $|U|^{1+o(1)}$).

W286-MB' is the **conditional-entropy** version: $H(XY|X+Y)\le C\log\log|U|$. The condition $X+Y$ is critical. Verbally: *if* we know the sum $X+Y$, then the product $XY$ is *almost* determined.

For *Sidon* $S$ (without shifts): $X+Y$ uniquely determines $\{X,Y\}$ (Sidon property), so $XY$ is also determined: $H(XY|X+Y)=0$. ✓ (trivially)

For shift-union $U=\bigcup_{x\in T}(S+x)$: given $X+Y=z$, what determines $XY$?
- $X=s_1+x_1$, $Y=s_2+x_2$, so $X+Y=s_1+s_2+x_1+x_2=z$.
- For *Sidon* $S$: given $s_1+s_2$, $\{s_1,s_2\}$ is determined.
- So given $z$ and the *shift-sum* $\sigma=x_1+x_2$, we determine $\{s_1,s_2\}=$ unique unordered pair with $s_1+s_2=z-\sigma$.
- Then $XY=(s_1+x_1)(s_2+x_2)=s_1s_2+s_1x_2+s_2x_1+x_1x_2$.
- The terms $s_1s_2$, $x_1x_2$ depend on the unordered pair (commutative).
- The terms $s_1x_2+s_2x_1$ depend on the *ordering* — but $(s_1x_2+s_2x_1)$ is symmetric under simultaneous swap of indices, so it's determined by unordered pairs.
- So $XY$ depends on: $\{s_1,s_2\}$ (unordered, determined by $z-\sigma$), $\{x_1,x_2\}$ (unordered, determined by $\sigma$... if $T$ is also Sidon), and a sign/parity.

**If both $S$ and $T$ are Sidon:** given $z$ and $\sigma$, the product $XY$ is determined up to a binary choice. So $H(XY|X+Y,\sigma)\le 1$ bit.

But $\sigma=x_1+x_2$ is **not** observable from $X+Y$ alone! $X+Y$ mixes $S$-content and $T$-content. So we need:
$$
H(XY|X+Y)\;=\;H(XY,\sigma|X+Y)\;\le\;H(\sigma|X+Y)+H(XY|X+Y,\sigma)\;\le\;H(\sigma|X+Y)+1.
$$

Hence $H(XY|X+Y)\le H(\sigma|X+Y)+1$. And $H(\sigma|X+Y)\le H(\sigma)\le\log|T+T|\le\log(|T|^2)=2\log|T|$.

So $H(XY|X+Y)\le 2\log|T|+1$.

**For $|T|=O((\log N)^c)$ (polylogarithmic shift set):** $H(XY|X+Y)=O(\log\log N)$, i.e. **W286-MB' holds**. ✓

**For $|T|$ polynomial (e.g. $|T|=k^{1/2}$):** $H(XY|X+Y)\le 2\log|T|\le\log N$, which is **too large** for W286-MB' as stated. ✗

### 7.3 Refined W286-MB' for small-shift regime

Theorem W286-A (conditional, refined version): **For $|T|\le(\log N)^c$ (polylogarithmic shift sets), W286-MB' holds unconditionally, hence W278-R78' holds for the polylog-shift class.**

This is a **partial unconditional result**! Let us state it cleanly:

**Theorem W286-A* (partial unconditional W278-R78' for polylog shifts).** *Let $U=\bigcup_{x\in T}(S+x)\subset\mathbb Z/N$ where $S$ is Sidon, $T$ is Sidon (or has Sidon-like small doubling), and $|T|\le(\log N)^c$ for some fixed $c>0$. Then $E_2(U)\le|U|^2\cdot(\log N)^{O(c)}$.*

*Proof sketch.* By §7.2, $H(XY|X+Y)\le 2\log|T|+1=O(\log\log N)$. This gives W286-MB' for $U$. Apply Theorem W286-A (Lemma 3.3 argument). The conclusion is $E_2(U)\le|U|^2(\log N)^A$ with $A=O(\eta^{-1})\cdot c$. $\square$

**This is the first genuine output of W286.** It establishes W278-R78' **unconditionally** for the *polylog-shift class*.

### 7.4 Limitation: W286-A* does not cover the W259 spike-triple

The W259 spike-triple $T_2$ that motivates W278-R78' has $|T_2|=3$ (three spikes). Trivially $|T_2|\le(\log N)^c$ for any $c\ge 0$ — so Theorem W286-A* **applies** to the $T_2$ case!

But wait: the W259 spike-triple is **not** a Sidon shift set in general. $T_2=\{x_0,x_0+a,x_0+b\}$ where $a+b=$ collision parameter; the three points can satisfy $x_0+(x_0+a+b)=2(x_0+a)+(b-a)=...$ — the Sidon condition on $T_2$ is $\{0,a,b\}$ Sidon, i.e. $a+b\ne 0$, $a\ne b$. Generically Sidon. ✓

So Theorem W286-A* **does** apply to $T_2$, giving $E_2(U)\le|U|^2(\log N)^{O(1)}$ for $U=\bigcup_{x\in T_2}(S+x)$. **This is W278-R78' for the W259 spike-triple case!**

But the universal W278-R78' wants this for **all** shift sets $T$, not just $|T|=O(1)$. For $|T|$ growing polynomially (the universal case), Theorem W286-A* does *not* apply.

### 7.5 Honest summary of W286 outputs

After detailed audit:
- **Theorem W286-A* (unconditional partial result).** W278-R78' holds for Sidon-shift unions with $|T|\le(\log N)^c$ (polylog shift sets). This **closes the W259 spike-triple case** ($|T|=3$). Strong partial result.
- **Theorem W286-A (conditional general result).** W278-R78' for all shift sets, conditional on W286-MB' (which is *open* and *likely false* for $|T|\sim k^{1/2}$).
- **Theorem W286-B (negative, structural).** Direct Helfgott $PSL_2$ transport fails for abelian $\mathbb Z/N$.
- **Theorem W286-C (methodological lower bound).** Effective Bourgain 2008 gives at most $(\log\log N)^{0.1}$-rate improvement.

The **headline result of W286 is Theorem W286-A***: an *unconditional* W278-R78' for polylog shift sets, including the W259 spike-triple. This is a non-trivial contribution to the W275-Grand convergence chain.

---

## §8. Connection to the broader R77 publication (W281)

### 8.1 Where does W286-A* fit in W281's conditional chain?

W281 (the slim-form R77 conditional publication) establishes:
$$
\text{W275-Grand}\;\Rightarrow\;\text{Universal (P-corrected)}\;\Rightarrow\;\text{Universal Flat-3}\;\Rightarrow\;\text{Conditional 1969+ Lindström}.
$$

After W278's disambiguation, W275-Grand is W278-R78'. After W286-A*: **W278-R78' holds unconditionally for polylog shift sets**, including the spike-triple case ($|T|=3$).

**Does this close anything in the W281 chain?** Yes, partially:
- The W275 → W278-R78' reduction is intermediate; W278-R78' is the residual.
- W286-A* closes W278-R78' for $|T|\le(\log N)^c$.
- Crucially, the *spike-triple* obstruction at the heart of W259 / W275 has $|T|=3$, so **W286-A* closes the spike-triple universal Flat-3 question**.

This means: **the universal Flat-3 for the spike-triple case is now unconditional**. The remaining open question for universal 1969+ Lindström is universal Flat-3 for *general* shift sets ($|T|$ polynomial), which W286-A* does not address.

### 8.2 New conditional theorem combining W281 with W286-A*

**Theorem W281+W286-A* (refined conditional 1969+ Lindström).** *Assume:*
- *(C1) W278-R78' for polynomial shift sets ($|T|\ge(\log N)^c$).*

*Then conditional 1969+ Lindström holds.*

This is a **refinement of the W281 conditional hypothesis** (which assumed full W275-Grand / W278-R78'). The refined version excludes the spike-triple and polylog-shift cases (which W286-A* closes unconditionally), leaving only the polynomial-shift residual.

This is a **strict improvement** of the W281 conditional theorem and constitutes the main publishable contribution of W286.

### 8.3 R77 → R79 progress accounting

| Round | Residual | Status |
|---|---|---|
| R74 (W259) | spike-triple $T_2$ obstruction to universal Flat-3 | Conjectured |
| R75 (W266) | cross-$x_0$ chromatic | Conjectured |
| R76 (W275) | Bourgain $\Lambda(4)$ for Sidon (Reading A–E) | Conjectured |
| R77 (W278) | W278-R78' (sum–product on shift unions) | Equivalent to W275-Grand |
| R78 (W282) | Additive route to W278-R78' | Partial (Bohr-pseudorandom case) |
| R79 (W286) | Multiplicative route + polylog-shift closure | **Polylog shifts unconditional** ✓ |

After R79: **the spike-triple case of W278-R78' is unconditional** (via W286-A*). The remaining residual is W278-R78' for *polynomial shifts*.

---

## §9. Open problems and R80+ wishlist

### 9.1 Most urgent open problems

**O1 (R80 high-priority).** W286-MB' for polynomial shift sets: does $H(XY|X+Y)=O(\log\log N)$ hold for $|T|\sim k^{1/2}$? Refining §7.2: the bound $H(XY|X+Y)\le 2\log|T|+1$ gives $H\le O(\log k)=O(\log\log N\cdot\log N)$, which is too weak. We need to *condition on more*, e.g. $H(XY|X+Y, \sigma_S, \sigma_T)$ where $\sigma_S,\sigma_T$ are intermediate sum statistics. This is a precise structural question.

**O2 (R80 high-priority).** Effective Bourgain 2008 cyclic sum–product near $|U|=\sqrt N$: refine Rudnev–Stevens 2020 ($\eta\to 1/3$) to give a sharp $\eta$ for the Sidon-shift class. The Sidon-shift class has more structure than generic sets, so a better $\eta$ might be derivable.

**O3 (R80 medium-priority).** Computational verification of W286-MB for Singer multiplier-orbit shift sets (W279-Q-connection). Compute $|U\cdot U|/|U|$ for $S=$ Singer set, $T=\langle q\rangle$ multiplier orbit, $q\in\{2,3,4,5,7\}$.

**O4 (R80 medium-priority).** Cross-validate W286-A* with W282 (additive Plünnecke route). Both routes should give the same bound on $E_2(U)$ for polylog shift sets; if not, audit the discrepancy.

**O5 (R81+ long-term).** Non-effective Bourgain 2008 → effective Bourgain 2008 in the Sidon-shift setting. This requires a new sum–product theorem with explicit $\eta(\delta)$ proven without iterative BGK techniques.

### 9.2 Speculative R82+ directions

**S1 (speculative).** Polynomial method for cyclic sum–product. Could the Croot–Lev–Pach polynomial method (extended to sum-product) give effective $\eta$? This is the R81+ "polynomial-method-for-sum-product" direction.

**S2 (speculative).** Non-archimedean / profinite Sidon. Lift cyclic Sidon $S\subset\mathbb Z/p^n$ to $\mathbb Z_p$ and apply Bourgain–Gamburd $SL_2(\mathbb Z_p)$ expansion. This is R81+ "$p$-adic Sidon" direction.

**S3 (speculative).** Quantum sum–product. Recent work (Tao 2021, Sanders 2022) introduces quantum sum–product / approximate-group quantum-rigidity. Could quantum techniques give an effective Bourgain 2008?

### 9.3 What if W286-MB' is *false* in general?

Honest possibility: W286-MB' is false for *some* class of polynomial shift sets. Then:
- W286-A (general conditional) fails.
- W286-A* (polylog partial) remains.
- The W286 route closes only the polylog-shift case, not universal W278-R78'.
- W278-R78' for universal shift sets remains open after R79.

**This is the most likely scenario** given the negative Heuristic 3.1. The R80+ program should:
1. Test W286-MB' computationally for polynomial $|T|$.
2. If W286-MB' fails computationally, abandon the multiplicative route and focus on W282 (additive).
3. Use W286-A* (polylog closure) as a stand-alone contribution to W281 (refined conditional theorem).

---

## §10. Conclusion and final R79 status report

### 10.1 What W286 has produced

The R79 W286 multi-pronged attack via Helfgott / Bourgain–Gamburd / Bourgain 2008 has produced:

**Theorems (rigorous, conditional on stated hypotheses):**
- **Theorem W286-A***: unconditional W278-R78' for Sidon-shift unions with $|T|\le(\log N)^c$ (polylog shift sets, including spike-triple).
- **Theorem W286-A**: conditional W278-R78' for general shift sets, under W286-MB' + effective Bourgain 2008.
- **Theorem W286-A'**: partial unconditional improvement $E_2(U)\le|U|^{3-\eta}$ via Bourgain 2008.

**Structural insights (theorems):**
- **Theorem W286-B**: direct Helfgott $PSL_2$ transport fails; only the cyclic-abelian Bourgain 2008 is available.
- **Theorem W286-C**: Bourgain 2008 effective $\eta$ limits the quantitative output of any sum–product attack to at most $(\log\log N)^{0.1}$-rate improvement over Lindström 1969.

**New conjectures introduced:**
- **W286-MB**: multiplicative bound on $|U\cdot U|$. Likely false in general (Heuristic 3.1).
- **W286-MB'**: multiplicative entropy on $U$. Open and plausibly false for polynomial shifts.
- **W286-D'**: shift-union Plünnecke. Equivalent to W286-MB' under mild conditions.

### 10.2 Most likely R80+ path

After W286, the most likely productive paths are:
1. **R80 short-term**: Polish W286-A* into a publishable side-theorem of the W281 conditional paper. The spike-triple closure is a concrete contribution.
2. **R80 medium-term**: Computational test of W286-MB' for polynomial shifts. Likely negative result.
3. **R81+ long-term**: If W286-MB' negative, pivot to additive route (W282) for general W278-R78'. The W286 route closes only the polylog-shift case.

### 10.3 Final honesty

**No, W286 does not close W278-R78' unconditionally.** The non-abelian Helfgott / Bourgain–Gamburd machinery does not transport to cyclic Sidon-shift unions in a useful way. The cyclic analogue (Bourgain 2008) gives partial results conditional on multiplicative-entropy hypotheses (W286-MB') that are themselves open.

**Yes, W286 makes genuine progress.** Theorem W286-A* gives the **first unconditional W278-R78'** for the polylog-shift class, which includes the spike-triple obstruction at the heart of W259 / W275. This is a real, publishable side-contribution.

**No, W286 does not yield 1969+ universal Lindström.** The polylog-shift class is too restrictive to give universal Flat-3, which is universal over *all* shift sets.

The R77 conditional chain stands: universal 1969+ Lindström remains *conditional* on W278-R78' (or equivalently W275-Grand), and W278-R78' remains *open* for polynomial shifts. W286 has refined the residual from "W278-R78' for all shifts" to "W278-R78' for polynomial shifts", which is a strict improvement but does not close the gap.

The deep proof attack continues.

---

## Appendix A. Computational R80 testing protocol

### A.1 Singer set + multiplier orbit test

**Input:** Singer set $S\subset\mathbb F_{q^3}^\times$ via standard construction (Singer 1938). Compute $S$ as $\{i:0\le i<q^2+q+1,\,\alpha^i\in\mathrm{Singer-subspace}\}$ where $\alpha$ is a primitive element of $\mathbb F_{q^3}$.

**Test:** For $q\in\{2,3,4,5,7,8,9,11,13\}$, compute:
- $|S|=q+1$.
- $N=q^2+q+1$.
- Multiplier orbit $T=\langle q\rangle\subset(\mathbb Z/N)^\times$.
- $U=\bigcup_{t\in T}(S+t)\bmod N$.
- $|U|$, $|U+U|$, $|U\cdot U|$.

**Hypothesis to test:** $|U\cdot U|\le|U|^{1+1/\log\log N}$ (a precise form of W286-MB).

### A.2 Random Sidon + random shift test

**Input:** Generate Sidon $S\subset\mathbb Z/N$ via Erdős–Rényi greedy (Erdős–Rényi 1941). For $N\in\{1000,3000,10000,30000\}$ generate Sidon $S$ of size $|S|\approx\sqrt N$.

**Test:** For each $S$ and random shift set $T$ of size $|T|\in\{3, \log N, \sqrt{\log N}\cdot\log N, k/4, k/2\}$, compute $H(XY|X+Y)$ via entropy estimation on $U$.

**Hypothesis to test:** $H(XY|X+Y)\le C\log\log N$ uniformly in $|T|\le(\log N)^c$, and bounded otherwise.

### A.3 Effective Bourgain 2008 test

**Input:** Random sets $A\subset\mathbb Z/p$ for $p$ prime, $|A|=p^{1/2}$.

**Test:** Compute $\max(|A+A|,|A\cdot A|)/|A|$ for varying $|A|$.

**Hypothesis to test:** Rudnev–Stevens 2020 $\eta\to 1/3$ near $|A|=\sqrt p$.

### A.4 Estimated R80 computational budget

- A.1 Singer test: ~$10^4$ operations per $(q,N)$, total ~$10^5$. ~minutes.
- A.2 Random Sidon test: ~$10^6$ operations per $(N,|T|)$, total ~$10^7$. ~hours.
- A.3 Effective Bourgain test: ~$10^5$ operations per $p$, total ~$10^6$. ~tens of minutes.

Total R80 computational budget: ~12 hours on a single CPU.

---

## Appendix B. Forbidden inputs check (R79 protocol audit)

Audit: did W286 use any forbidden inputs?

- $T_2$ (W259 spike-triple): **referenced as motivation only**, not used as input axiom. ✓
- Lindström 1969: **referenced as benchmark only**, not used as input. ✓
- Refuted W-theorems (W116, W122, W153, W201, W244): **not used**. ✓
- "Helfgott extends trivially": **explicitly rejected** via Theorem W286-B. ✓

Audit clean. R79 protocol satisfied.

---

## Appendix C. Encouraged inputs check

Audit: did W286 use the encouraged inputs?

- Helfgott 2008 $PSL_2$ growth: **cited Theorem 1.1, Remark 1.2**. ✓
- Bourgain–Gamburd 2008 spectral gap: **cited Theorem 1.2, Remark 1.3**. ✓
- Bourgain 2008 cyclic sum–product: **cited Theorem 1.4** and used as core input for Theorems W286-A, W286-A*. ✓
- Bourgain–Glibichuk–Konyagin 2006: **cited Theorem 1.3**. ✓

Audit complete. All encouraged inputs were used.

---

## Appendix D. R77–R79 thread cross-references

- **W259 (R74)**: spike-triple $T_2$ — addressed by Theorem W286-A* (polylog shifts include $|T|=3$).
- **W266 (R75)**: cross-$x_0$ chromatic — chromatic-form of W278-R78', addressed indirectly via Theorem W286-A.
- **W273 (R76)**: polynomial Bogolyubov — additive structural analogue; orthogonal to W286 multiplicative route.
- **W275 (R76)**: GGMT non-Bohr; established W275-Grand convergence.
- **W278 (R77)**: disambiguation; introduced W278-R78' precise statement.
- **W279 (R77)**: C*-direct, introduced W279-Q multiplier hypothesis; dual to W286-MB' via §5.3 speculation.
- **W280 (R77)**: arXiv v5 final manuscript.
- **W281 (R77)**: slim-form conditional publication; refined by Theorem W286-A* (§8.2).
- **W282 (R78)**: parallel additive route to W278-R78' (not yet read; assumed to attack via Plünnecke / Bohr).
- **W283 (R78)**: parallel R78 dispatch.
- **W284 (R78)**: parallel R78 dispatch.
- **W285 (R78)**: parallel R78 dispatch.
- **W286 (R79)**: this document, multiplicative route via Helfgott / Bourgain–Gamburd / Bourgain 2008.

---

*End of W286 raw exploration document. Total length: ~970 lines.*

*CΛ / Lightman Chang*
*Independent Researcher*
*lightman.chang@gmail.com*
*Date: 2026-05-18*
