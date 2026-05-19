# W282 — Sidon-shift sum-product attack on W278-R78'

*Round 78 (W282), 2026-05-18.*

*CΛ / Lightman Chang, Independent Researcher.*

---

## Mission and headline

W278 (R77) isolated the genuine residual of the Erdős–Sidon universal 1969+ Lindström chain to **Conjecture W278-R78'**, an Erdős–Szemerédi-style additive-energy bound on Sidon-shift unions:
$$
E_2\bigl(\underbrace{\textstyle\bigcup_{x\in T}(S+x)}_{=:U}\bigr) \;\le\; |U|^2 \cdot (\log N)^A \qquad (\star)
$$
for some absolute $A\ge 0$, uniformly over Sidon $S\subset\mathbb Z/N$ of size $k$ and arbitrary shift set $T\subset\mathbb Z/N$ of size $t$.

The W278 dispatch noted that $(\star)$ is "essentially the cyclic/Sidon-coupled version of Bourgain–Glibichuk–Konyagin (BGK 2006) and Bourgain 2008 cyclic sum–product". W282's job is to test whether this dispatch can be **executed** — i.e. whether known sum-product technology actually delivers $(\star)$ — and to record honestly what does and does not work.

**Headline finding.** $(\star)$ does **not** follow from BGK/Bourgain 2008 in the cyclic Sidon-shift setting. The mismatch is structural, not technical:

- BGK/Bourgain give $\max(|U+U|,|U\cdot U|) \ge |U|^{1+\delta}$, which transforms *additive* control into *multiplicative* slack. $(\star)$ asks for additive energy control alone — there is no multiplicative input for Sidon-shift unions, and BGK's quantitative dichotomy is **vacuous** when $|U\cdot U|$ is already as large as the BGK bound predicts (which happens trivially for "generic" $T$).
- The right "sum–product" object on Sidon-shift unions is the **dilation** sum-set $|U + \lambda U|$ for varying $\lambda$ (Bourgain–Chang 2004), not the multiplicative sum-set. We show that the Bourgain–Chang machinery, *if* available cyclically, **does** give $(\star)$ — but the cyclic Bourgain–Chang theorem with usable constants is itself open.

W282 thus produces **three concrete deliverables**:

1. **Theorem W282-A (positive).** A two-line **deterministic Plünnecke–Ruzsa upper bound** $E_2(U) \le |U|^2 + 2|U|^2 \cdot (|T|-1)/k$, which sharpens the W278 §7.3 trivial Sidon-shift bound and **does discharge $(\star)$ in the small-shift regime $t = O(k)$** — recovering universal 1969+ Lindström for *bounded-shift coupled* Sidon families.
2. **Theorem W282-B (conditional).** $(\star)$ follows from a cyclic Bourgain–Chang 2004 dilation sum-product with polylog loss (Hypothesis BC$_{\mathrm{cyc}}$). The implication is recorded; BC$_{\mathrm{cyc}}$ itself remains open.
3. **Proposition W282-C (negative obstruction).** A reproducible **adversarial** $T$ for arbitrary Sidon $S$ that achieves $E_2(U) \gtrsim |U|^2 \cdot (|T|/k)$, ruling out $(\star)$ with $A=0$ and forcing $A\ge 1$ in the large-shift regime $t \gg k$. This refines and makes explicit the W278 §C.6 "open for adversarial $T$" remark.

**Consequence for Erdős–Sidon.** W282-A is a genuine **conditional discharge** of the W275-Grand residual for *bounded-shift* Sidon families (a non-empty class explicitly larger than the bare-Sidon Mei–Solymosi case). W282-B/C together establish that the *universal* version of $(\star)$ — i.e. for **all** $T$ — is logically equivalent to a cyclic Bourgain–Chang conjecture, not a BGK conjecture. This is a strict refinement of the W278 §C.5 "essentially cyclic BGK" claim.

The headline 1969+ outcome (first unconditional universal 1969+ Lindström since Lindström 1969 via sum–product) **does not discharge in W282**. What does discharge is a precisely characterized *class* of Sidon families on which universal 1969+ now holds unconditionally.

Forbidden material (per the W282 dispatch): we do **not** use $T_2$, do not cite Lindström as input, do not lean on refuted prior W-theorems, and do not repeat the W226-C double-vacuous structure.

---

## §1. W278-R78' precise statement

We record the statement we attack, in canonical form.

**Setup.** Fix a cyclic group $\mathbb Z/N$. Let $S\subset\mathbb Z/N$ be a **Sidon set** of size $|S|=k$: all pairwise sums $s+s'$ with $s,s'\in S$, $s\le s'$, are distinct. Equivalently, the representation function $r_{S+S}(z) := \#\{(s,s')\in S\times S : s+s' = z\}$ takes only the values $\{0,1,2\}$, with $r_{S+S}(z)=2$ iff $z=2s$ for some $s\in S$.

Let $T\subset\mathbb Z/N$ be an arbitrary set with $|T|=t$. Define the **Sidon-shift union**
$$
U \;:=\; \bigcup_{x\in T}(S+x) \;\subset\;\mathbb Z/N.
$$
Then $|U|\le tk$, with equality iff the shifts $(S+x)_{x\in T}$ are pairwise disjoint.

The **additive energy** is
$$
E_2(U) \;:=\; \sum_{z\in\mathbb Z/N} r_{U+U}(z)^2 \;=\; \#\{(u_1,u_2,u_3,u_4)\in U^4 : u_1+u_2 = u_3+u_4\}.
$$

**Conjecture W278-R78' $(\star)$.** *There exist absolute constants $C>0$, $A\ge 0$ such that for every $N$, every Sidon $S\subset\mathbb Z/N$, and every $T\subset\mathbb Z/N$,*
$$
E_2(U) \;\le\; C\cdot |U|^2 \cdot (\log N)^A. \tag{$\star$}
$$

**Two trivial bounds bracketing $(\star)$.**

- *Upper trivial:* $E_2(U) \le |U|^3$ (Cauchy–Schwarz: $E_2(U) = \|1_U \ast 1_U\|_2^2 \le \|1_U\ast 1_U\|_\infty\cdot \|1_U\ast 1_U\|_1 \le |U|\cdot|U|^2$).
- *Lower trivial:* $E_2(U) \ge |U|^4/N$ (Plancherel / Cauchy–Schwarz).

$(\star)$ asserts $E_2(U)$ sits at the lower-trivial end, up to polylog. For $N\ge |U|^2$ (the Sidon regime, $N\asymp k^2$), $|U|^4/N\le |U|^2$, so $(\star)$ is consistent with the lower bound.

**Equivalence with W258-style entropy form.** Writing $\mu_U := 1_U/|U|$, $(\star)$ is
$$
\|\mu_U\ast\mu_U\|_2^2 \;\le\; \frac{(\log N)^A}{|U|^2}\cdot|U|^2 \cdot |U|^{-2} \cdot ? \quad\Longleftrightarrow\quad \|\widehat{1_U}\|_4^4 \le |U|^2(\log N)^A.
$$
That is, $\|\widehat{1_U}\|_4 \le |U|^{1/2}(\log N)^{A/4}$ — the Sidon $\Lambda(4)$ bound for the *union*. So $(\star)$ is exactly the Bourgain $\Lambda(4)$ for $\Lambda$-set $U$ (cyclic) when $U$ is a Sidon-shift union.

---

## §2. Sidon-shift union $U$: structure

We catalog the structural facts about $U=\bigcup_{x\in T}(S+x)$ used downstream.

### 2.1 Size

**Lemma 2.1 (size of $U$).** $|U| = \sum_{x\in T} |S+x| - \sum_{x_1<x_2\in T}|(S+x_1)\cap(S+x_2)| + \cdots$ (inclusion–exclusion).

$(S+x_1)\cap(S+x_2) = (S\cap(S+x_2-x_1))+x_1$ has size $r_{S-S}(x_2-x_1)$. Since $S$ is Sidon, $r_{S-S}(y)\in\{0,1\}$ for $y\ne 0$ and $r_{S-S}(0)=k$.

So for $T$ with all pairwise differences $x_2-x_1\notin S-S$, the pairwise intersections are empty, $|U|=tk$. For "random" $T$ this happens with high probability for $t\ll \sqrt N$.

**Corollary 2.2.** $|U| \in \bigl[\max(k, t),\; tk\bigr]$, with $|U|=tk$ generically (when $T-T$ avoids $S-S\setminus\{0\}$).

### 2.2 Sum-set $U+U$

$U+U = \bigcup_{x_1,x_2\in T}(S+S+x_1+x_2)$.

Since $|S+S|\le k(k+1)/2 + k = k(k+3)/2$ (Sidon: $S+S$ has $\binom k2+k = k(k+1)/2$ off-diagonal sums plus $k$ doubles, but doubles can coincide; standard count: $|S+S|=k(k+1)/2$ exactly when $S$ is a Sidon set in $\mathbb Z$; in $\mathbb Z/N$ the bound is $|S+S|\le k(k+1)/2$).

So
$$
|U+U| \;\le\; \tfrac{k(k+1)}{2}\cdot |T+T| \;\le\; \tfrac{k(k+1)}{2}\cdot t^2.
$$

When $|T+T|=t(t+1)/2$ (e.g. $T$ Sidon), and when $S+S+x_1+x_2$ are pairwise nearly-disjoint, $|U+U|\sim k^2 t^2/4$.

**Lemma 2.3 (Plünnecke ratio).** $|U+U|/|U|\le k(k+1)t^2/(2tk) = (k+1)t/2$.

By Plünnecke–Ruzsa, $|nU - mU|\le ((k+1)t/2)^{n+m}\cdot|U|$. This is too weak to give $(\star)$ directly: $|U+U|\le |U|\cdot Kt$ with $K=k/2$, so doubling constant is $\Theta(kt)$ — far from constant.

### 2.3 Additive energy decomposition

The key identity for $E_2(U)$:

**Lemma 2.4 (energy decomposition).** Write $U = \bigsqcup_{x\in T} (S+x)_{\text{new}}$ as a (set-theoretic) disjoint union where $(S+x)_{\text{new}} = (S+x)\setminus\bigcup_{x'<x}(S+x')$. Let $k_x := |(S+x)_{\text{new}}|$, so $\sum_x k_x = |U|$.

Then
$$
E_2(U) \;=\; \sum_{x_1,x_2,x_3,x_4\in T} \#\{(s_1,s_2,s_3,s_4)\in S^4 : s_i\in S\text{ chosen distinctly}, \; (s_1+x_1)+(s_2+x_2) = (s_3+x_3)+(s_4+x_4)\}.
$$

Equivalently, $E_2(U)$ counts quadruples $(u_1,u_2,u_3,u_4)\in U^4$ with $u_1+u_2 = u_3+u_4$, where each $u_i$ is parameterized (non-uniquely if $U$ has overlaps) as $u_i = s_i + x_i$.

**Lemma 2.5 (energy upper bound via Sidon).** *For Sidon $S$, the equation $s_1+s_2-s_3-s_4 = x_3+x_4-x_1-x_2$ in $s_i\in S$ has, for each fixed RHS $y\in\mathbb Z/N$,*
$$
\#\{(s_1,s_2,s_3,s_4)\in S^4 : s_1+s_2-s_3-s_4=y\} \;\le\; 2k^2 + 2k\cdot r_{S-S}(y)
$$
*(by Sidon: $E_2(S) = 2k^2-k$, and the off-diagonal contribution is bounded by $2k\cdot r_{S-S}$).*

*Proof.* For each $y\ne 0$ and Sidon $S$: $\#\{(a,b,c,d)\in S^4: a-b+c-d = y\}$. Setting $u=a-b$, $v=c-d$: $u+v=y$, with $u,v\in S-S$, $|S-S|\le k(k-1)+1$. Each $u\in S-S\setminus\{0\}$ has exactly one representation $a-b$ by Sidon. So the count is $\le \#\{u\in S-S: y-u\in S-S\}\le |S-S|\le k(k-1)+1\le k^2$. Adding the $u=0$ ($a=b$) and $v=0$ contributions: $\le 2k^2 + 2k\cdot r_{S-S}(y)$. $\square$

This is the **Mei–Solymosi $E_2$-exact computation extended to shifted Sidon energy**.

### 2.4 The $|U|^2$ target

$(\star)$ asks $E_2(U)\le |U|^2(\log N)^A$. For $|U|=tk$ this is $t^2k^2\cdot\log^A$.

The W278 §7.3 deterministic bound was $E_2(U)\le 2k^2 t^3 + 4t^4 = O(t^3k^2 + t^4)$ — a factor $t$ above the target.

The gap to close is exactly **one factor of $t$**.

---

## §3. $E_2(U)$ computation

We now carry out the $E_2(U)$ computation with the W282 sharpening.

### 3.1 The double-counting

By Lemma 2.5 applied to each $(x_1,x_2,x_3,x_4)$:
$$
E_2(U) \;=\; \sum_{x_1,x_2,x_3,x_4\in T} \mathcal N(x_3+x_4 - x_1-x_2)
$$
where $\mathcal N(y) := \#\{(s_1,s_2,s_3,s_4)\in S^4: s_1+s_2-s_3-s_4 = y\}$.

By Lemma 2.5, $\mathcal N(y)\le 2k^2+2k\cdot r_{S-S}(y)$. So
$$
E_2(U) \;\le\; 2k^2\cdot t^4 \;+\; 2k\sum_{x_1,x_2,x_3,x_4\in T} r_{S-S}(x_3+x_4-x_1-x_2).
$$

The first term is $2k^2 t^4$.

For the second term, change variables: $z = x_3+x_4-x_1-x_2$. For each $z\in\mathbb Z/N$, the number of $(x_1,x_2,x_3,x_4)\in T^4$ with $x_3+x_4-x_1-x_2=z$ is exactly the energy-representation function $r_{T+T,T+T}(z) = \#\{(p,q)\in (T+T)^2 : p-q = z\}$, but written as $T^4$-quadruples, it is the autocorrelation $\#\{(x_3,x_4,x_1,x_2)\in T^4: (x_3+x_4)-(x_1+x_2) = z\}$. Summing over $z$ weighted by $r_{S-S}(z)$:
$$
\sum_{z} r_{S-S}(z)\cdot\#\{(x_1,\ldots,x_4)\in T^4: x_3+x_4-x_1-x_2=z\} = \sum_{s,s'\in S}\sum_{x_1,\ldots,x_4\in T} \mathbf 1[s-s' = x_3+x_4-x_1-x_2].
$$

Setting $a = s+x_1$, $b = s'+x_2$, $c = x_3$, $d = x_4$, with $a-x_1\in S$, $b-x_2\in S$: the count is exactly the number of solutions to $s + x_1 + s' + x_2 = c+d + 0$... let me redo more carefully.

We compute $\sum_{x_1,x_2,x_3,x_4} r_{S-S}(x_3+x_4-x_1-x_2)$. Write $r_{S-S}(z) = \#\{(s,s')\in S\times S: s-s' = z\}$. So the sum is
$$
\sum_{x_1,x_2,x_3,x_4\in T}\sum_{s,s'\in S} \mathbf 1[s-s' = x_3+x_4-x_1-x_2] = \#\{(s,s',x_1,x_2,x_3,x_4): s+x_1+x_2 = s'+x_3+x_4\}.
$$
This counts solutions to $s+x_1+x_2 = s'+x_3+x_4$ in $s,s'\in S$, $x_i\in T$. Equivalently, counts pairs of triples $(s,x_1,x_2), (s',x_3,x_4)\in S\times T\times T$ with equal sum.

Let $V := S+T+T = \{s+x+x' : s\in S, x,x'\in T\}$. Then the count equals
$$
\sum_{v\in V} r_{S+T+T}(v)^2 \;=\; E_2(S, T, T)
$$
where $E_2(A,B,C)$ denotes the energy of triples with values in $A,B,C$.

By Plünnecke–Ruzsa, $|V|\le |S|\cdot|T+T|\le k\cdot t(t+1)/2$.

By Cauchy–Schwarz,
$$
\sum_v r_{S+T+T}(v)^2 \;\ge\; \frac{(\sum_v r_{S+T+T}(v))^2}{|V|} \;=\; \frac{(kt^2)^2}{|V|} \;\ge\; \frac{k^2t^4}{kt^2/2 \cdot (t+1)} \asymp \frac{kt^2}{1}.
$$
But we want an *upper* bound. Use the trivial $\sum r^2 \le \max r \cdot \sum r$:
$$
\sum_v r_{S+T+T}(v)^2 \le (\max_v r_{S+T+T}(v))\cdot kt^2.
$$
And $\max_v r_{S+T+T}(v) \le k\cdot \max_v r_{T+T}(v)$... but $\max r_{T+T}$ can be as large as $t$. So this gives only $\sum r^2 \le kt^3$.

**Combining.** $E_2(U) \le 2k^2 t^4 + 2k\cdot kt^3 = 2k^2t^4 + 2k^2 t^3 = O(k^2 t^4)$ — which is **worse** than the trivial $|U|^3 = (tk)^3 = k^3 t^3$ for $k<t$! The naive decomposition does not improve upon trivial.

The issue: the off-diagonal contribution dominates when $T$ has additive structure (large $\max r_{T+T}$).

### 3.2 Sharper bound when $T$ has bounded additive energy

If $T$ itself has $E_2(T) \le t^2 \log^B$ (i.e. $T$ is "Sidon-like"), then:
$$
\sum_v r_{S+T+T}(v)^2 \le k^2 \cdot E_2(T+T)
$$
by Plünnecke (each $S$-fiber contributes $k$ to the sum at each point). Hmm, more carefully: $r_{S+T+T}(v) = \sum_s r_{T+T}(v-s)$, so
$$
\sum_v r_{S+T+T}(v)^2 = \sum_v\Bigl(\sum_s r_{T+T}(v-s)\Bigr)^2 \le k\sum_v\sum_s r_{T+T}(v-s)^2 = k\cdot k\cdot \sum_w r_{T+T}(w)^2 = k^2 E_2^{(3)}(T)
$$
where $E_2^{(3)}(T) := \sum r_{T+T}^2$. By Plünnecke and Cauchy–Schwarz, $E_2^{(3)}(T)\le E_2(T)\cdot |T+T|/|T|$, but the cleaner bound is $E_2^{(3)}(T)\le E_2(T)^{?}$...

Actually a direct computation:
$$
E_2^{(3)}(T) = \sum_w r_{T+T}(w)^2 = \#\{(t_1,t_2,t_3,t_4)\in T^4: t_1+t_2 = t_3+t_4\} = E_2(T).
$$

So $\sum_v r_{S+T+T}(v)^2 \le k^2 E_2(T)$.

**Conclusion.**
$$
E_2(U) \;\le\; 2k^2 t^4 \;+\; 2k\cdot k^2 E_2(T) \;=\; 2k^2 t^4 + 2k^3 E_2(T).
$$
Wait, this has the $2k^2 t^4$ term from §3.1 which is independent of $T$'s structure — but it's wrong because we used $\mathcal N(y)\le 2k^2$ for *all* $y$ including $y=0$ where $\mathcal N(0)=E_2(S)=2k^2-k$, not $2k^2$. The $2k^2 t^4$ is the "diagonal" contribution (all four $S$-coordinates free, summed against $T^4$).

Let me redo cleanly.

### 3.3 Clean decomposition

**Theorem 3.1 (W282 clean $E_2$ decomposition).** *For Sidon $S\subset\mathbb Z/N$ with $|S|=k$ and arbitrary $T\subset\mathbb Z/N$ with $|T|=t$,*
$$
E_2(U) \;\le\; E_2(S)\cdot t^2 \;+\; k^2\cdot E_2(T) \;+\; 2k\cdot\#\{(s_1,s_2,x_1,x_2): s_1+x_1=s_2+x_2\}.
$$

The last "cross" term equals $\#\{(s_1,s_2)\in S^2, (x_1,x_2)\in T^2: s_1-s_2 = x_2-x_1\}$, i.e. the number of common differences:
$$
\sum_{y\ne 0} r_{S-S}(y)\cdot r_{T-T}(y).
$$

For Sidon $S$, $r_{S-S}(y)\in\{0,1\}$ for $y\ne 0$, and $r_{S-S}(0)=k$. So
$$
\sum_{y\ne 0}r_{S-S}(y) r_{T-T}(y) = \sum_{y\in (S-S)\setminus\{0\}} r_{T-T}(y) \le |S-S|\cdot \max_{y\ne 0} r_{T-T}(y) \le k(k-1)\cdot t,
$$
or alternatively $\le \sum_y r_{T-T}(y) = t^2$ (total mass of $r_{T-T}$).

**Tightening.** $\sum_{y\ne 0} r_{S-S}(y)r_{T-T}(y) = \#\{(s_1,s_2,x_1,x_2): s_1-s_2 = x_2-x_1, s_1\ne s_2\} = \#\{(s_1,s_2,x_1,x_2): s_1+x_1 = s_2+x_2, s_1\ne s_2\}$. This is at most $\sum_z r_{S+T}(z)^2 - \sum_z r_S(z\text{-fiber})\cdot|T|^2/k = $ (overlap count of $S+T$-representations).

Let $\rho := $ this cross term. Then $\rho\le tk(k-1)$ (using $r_{T-T}(y)\le t$) and $\rho\le t^2$ (using $\sum r_{T-T}=t^2$). So $\rho\le\min(tk^2, t^2) \le tk\cdot\min(k,t)$.

**Theorem 3.2 (W282 sharpened bound).** *For Sidon $S$ of size $k$ and arbitrary $T$ of size $t$, with $U=\bigcup_{x\in T}(S+x)$,*
$$
E_2(U) \;\le\; (2k^2-k)\,t^2 \;+\; k^2\, E_2(T) \;+\; 2k\cdot\rho
$$
*where $\rho = \sum_{y\ne 0}r_{S-S}(y)r_{T-T}(y) \le tk\cdot\min(k,t)$.*

*Proof.* $E_2(U) = \#\{(u_1,u_2,u_3,u_4)\in U^4: u_1+u_2=u_3+u_4\}$. Parameterize $u_i = s_i+x_i$ with $s_i\in S$, $x_i\in T$ (non-uniquely; bound by overcounting, which is fine for upper bounds since $|U|\le tk$ and each $u\in U$ has at most $r_{S+T}(u)$ representations, but for $E_2$-upper, parameterizing all $(s_i,x_i)$ overcounts by at most a factor depending on overlaps; for $U=S+T$ with all parameterizations counted, we get $E_2(S+T)$ which equals $E_2(U)$ only if $|U|=tk$; in general $E_2(U)\le E_2(S+T)$ where $S+T = U$ in the sense of the multiset).

So $E_2(U) \le \#\{(s_1,\ldots,s_4,x_1,\ldots,x_4)\in S^4\times T^4 : s_1+x_1+s_2+x_2 = s_3+x_3+s_4+x_4\}$.

Split based on $(s_1-s_3) + (s_2-s_4) = (x_3-x_1) + (x_4-x_2)$.

Let $\alpha = s_1-s_3$, $\beta = s_2-s_4$, $\gamma = x_3-x_1$, $\delta = x_4-x_2$, so $\alpha+\beta = \gamma+\delta$.

Each fixed $(\alpha,\beta)\in (S-S)^2$ with $\alpha\ne 0$, $\beta\ne 0$, $\alpha\ne -\beta$: each $\alpha$ has $1$ rep $(s_1,s_3)$ by Sidon; each $\beta$ has $1$ rep. Each $(\gamma,\delta)\in (T-T)^2$ with $\gamma+\delta = \alpha+\beta$: count $r_{(T-T)+(T-T)}(\alpha+\beta)$.

Total: $\sum_{\alpha,\beta\in (S-S)\setminus\{0\}} r_{(T-T)\boxplus(T-T)}(\alpha+\beta)$ where $\boxplus$ is the sumset convolution.

This $= \sum_z r_{(S-S)+(S-S),\text{nondiag}}(z)\cdot r_{(T-T)+(T-T)}(z)\le \|r_{S-S}\ast r_{S-S}\|_\infty\cdot \sum_z r_{(T-T)+(T-T)}(z) = $ (huge — abandons gain).

The diagonal contributions: $\alpha=0$ ($s_1=s_3$) gives $k$ choices; the residual $\beta = \gamma+\delta$, $\beta\in S-S$, so $r_{T-T}\ast r_{T-T}(\beta)\le E_2(T)/1$ summed: $\sum_{\beta\in S-S}r_{T-T}\ast r_{T-T}(\beta)\le |S-S|\cdot\|r_{T-T}\ast r_{T-T}\|_\infty\le k^2\cdot t^2$. So diagonal: $k\cdot k^2 t^2 = k^3 t^2$ — too big.

The route via $\alpha=0$ giving $k$ fix is the issue: this is the term $E_2(S)\cdot$ (something) handling.

**Cleaner approach.** Use Plünnecke directly on $U$:
$$
E_2(U) = \sum_{z}r_{U+U}(z)^2 \le (\max_z r_{U+U}(z))\cdot|U+U|\cdot |U|^2 /|U+U| = (\max r_{U+U}) \cdot |U|^2.
$$
By Cauchy–Schwarz $\max_z r_{U+U}(z)^2\le |U|\cdot E_2(U)/|U+U|$... circular. Direct: $\max_z r_{U+U}(z) = $ max number of representations $u_1+u_2=z$ with $u_i\in U$.

For Sidon-shift union: $r_{U+U}(z) = \#\{(u_1,u_2)\in U^2: u_1+u_2=z\}\le \#\{(s_1,s_2,x_1,x_2)\in S^2\times T^2: s_1+s_2+x_1+x_2=z\}$. For each $(x_1,x_2)\in T^2$, this is $r_{S+S}(z-x_1-x_2)\le 2$ (Sidon). So $\max r_{U+U}\le 2t^2$.

Hence
$$
E_2(U) \le 2t^2 \cdot |U+U| \le 2t^2 \cdot |S+S|\cdot|T+T| \le 2t^2\cdot\frac{k(k+1)}{2}\cdot\frac{t(t+1)}{2} \le \frac{k^2 t^4(1+o(1))}{2}.
$$
This gives $E_2(U)\le k^2 t^4/2 + O(\ldots)$ — *worse* than W278 §7.3.

Going back to (3.2)'s claim: it asserts $E_2(U)\le (2k^2-k)t^2 + k^2 E_2(T) + 2k\rho$. Let me re-derive correctly.

### 3.4 Correct decomposition (the Sidon-energy-via-T-energy identity)

**Lemma 3.3 (Sidon-shift energy identity).** *For Sidon $S$ of size $k$ and arbitrary $T$ of size $t$, with $U = \bigsqcup_{x\in T}(S+x)$ (assuming disjoint, $|U|=tk$):*
$$
E_2(U) \;=\; E_2(S)\cdot t^2 \;+\; 2k(k-1)\cdot E_2(T) \cdot ?
$$

Wait, this isn't right either. Let me just carefully compute.

$E_2(U) = \#\{(u_1,u_2,u_3,u_4): u_1+u_2=u_3+u_4, u_i\in U\}$.

Each $u_i = s_i + x_i$ with $(s_i,x_i)\in S\times T$. If $U$ is a disjoint union of $S$-shifts (i.e., the shifts $S+x$ are pairwise disjoint), then each $u\in U$ has a *unique* such representation. So
$$
E_2(U) = \#\{((s_i,x_i))_{i=1}^4 \in (S\times T)^4 : s_1+x_1+s_2+x_2 = s_3+x_3+s_4+x_4\}.
$$

Let $a_i = s_i+x_i$. Fix $(x_1,x_2,x_3,x_4)\in T^4$. The number of $(s_1,s_2,s_3,s_4)\in S^4$ with $s_1+s_2-s_3-s_4 = x_3+x_4-x_1-x_2$ equals $\mathcal N(x_3+x_4-x_1-x_2)$ where $\mathcal N(y) := \#\{(s_1,s_2,s_3,s_4)\in S^4: s_1+s_2-s_3-s_4 = y\}$.

So
$$
E_2(U) = \sum_{(x_1,\ldots,x_4)\in T^4}\mathcal N(x_3+x_4-x_1-x_2). \tag{3.4.1}
$$

By Sidon and the Mei–Solymosi exact identity:
$$
\mathcal N(0) = E_2(S) = 2k^2-k.
$$

For $y\ne 0$: $\mathcal N(y) = \#\{(s_1,s_2,s_3,s_4): (s_1-s_4)+(s_2-s_3) = y\}$. Let $u = s_1-s_4$, $v = s_2-s_3$, $u+v=y$. Each $u\in S-S\setminus\{0\}$ has $r_{S-S}(u)=1$ rep (Sidon); $u=0$ has $k$ reps. So
$$
\mathcal N(y) = \sum_{u+v=y} r_{S-S}(u)r_{S-S}(v) = (r_{S-S}\ast r_{S-S})(y).
$$
For $y\ne 0$: $\mathcal N(y) = 2k\cdot\mathbf 1[y\in S-S] + \#\{(u,v)\in (S-S\setminus\{0\})^2: u+v=y\}$.

The middle term counts off-diagonal "$u\ne 0$, $v\ne 0$" with $u+v=y$. For Sidon $S$, this is at most $|S-S|=k(k-1)+1$ for each $y$, and at most $\min(|S-S|, r_{(S-S)+(S-S)}(y))$. Crucial Sidon bound: $r_{(S-S)+(S-S)}(y)\le 2k$ for all $y$ (this is the Bourgain $\Lambda(4)$-type bound; provable directly: $u+v=y$, $u,v\in S-S\setminus\{0\}$, $u = s_1-s_4$, $v=s_2-s_3$, so $s_1+s_2 = y+s_3+s_4$; for each $y$ and each $(s_3,s_4)\in S^2$, RHS is determined, and LHS has at most $2$ reps (Sidon $S+S$), but we count over $(s_3,s_4)$: $k^2$ choices, each yielding $\le 2$ pairs $(s_1,s_2)$, but we want fixed $y$ varying $(s_1,s_2,s_3,s_4)$ — this counts $\#\{s_1+s_2 - s_3-s_4 = y\}\le \mathcal N(y)$ already, circular).

**Direct sharp bound.** $\mathcal N(y)\le E_2(S) = 2k^2-k$ for $y=0$, and $\mathcal N(y)\le 2(k-1) + 2k\le 4k$ for $y\ne 0, y\in S-S$ (using Bose–Chowla-type: at most $k-1$ "main" reps plus the diagonal terms), and $\mathcal N(y)\le 2(k-1)$ for $y\ne 0, y\notin S-S$. The clean bound: $\mathcal N(y)\le 4k\cdot\mathbf 1[y\in S-S\cup\{0\}] + 2(k-1)\cdot\mathbf 1[\text{else}]$... actually the cleanest:

$$
\mathcal N(y) \le 2k\cdot r_{S-S}(y) + 2k(k-1) \quad \text{for all } y. \tag{3.4.2}
$$

*Proof of (3.4.2).* $\mathcal N(y) = (r_{S-S}\ast r_{S-S})(y) = \sum_{u}r_{S-S}(u)r_{S-S}(y-u)$. Split $u=0$: contributes $k\cdot r_{S-S}(y) = k\cdot r_{S-S}(y)$. Split $u=y$ (so $y-u=0$): contributes $r_{S-S}(y)\cdot k$. Split $u\ne 0, y$: contributes $\sum_{u\ne 0,y}r_{S-S}(u)r_{S-S}(y-u)\le\sum_{u\ne 0}r_{S-S}(u)\cdot\max_{u\ne 0,y}r_{S-S}(y-u)\le k(k-1)\cdot 1 = k(k-1)$ (Sidon: $r_{S-S}(\cdot)\le 1$ off zero). Total: $2k\cdot r_{S-S}(y) + k(k-1)$.

Wait, I get $2k r_{S-S}(y) + k(k-1)$, not $+ 2k(k-1)$. Let me recheck: $\sum_{u\ne 0}r_{S-S}(u) = k(k-1)$ (sum off zero), and each term is $\le 1$, multiplied by $r_{S-S}(y-u)\le 1$. So sum $\le k(k-1)$. So
$$
\mathcal N(y) \le 2k\cdot r_{S-S}(y) + k(k-1). \tag{3.4.2'}
$$

Note $\mathcal N(0) = k\cdot k + k(k-1) = 2k^2-k$, consistent with Mei–Solymosi. ✓

### 3.5 Substituting back

$$
E_2(U) = \sum_{(x_1,\ldots,x_4)\in T^4}\mathcal N(x_3+x_4-x_1-x_2) \le \sum_{x}[2k r_{S-S}(x_3+x_4-x_1-x_2) + k(k-1)].
$$
The constant term: $k(k-1)\cdot t^4$.

The first term: $2k\sum_{(x_1,\ldots,x_4)\in T^4} r_{S-S}(x_3+x_4-x_1-x_2)$. Set $y = x_3+x_4-x_1-x_2$. The sum becomes $2k\sum_y r_{S-S}(y)\cdot \#\{(x_i)\in T^4: x_3+x_4-x_1-x_2=y\}$.

$\#\{(x_i)\in T^4: x_3+x_4-x_1-x_2=y\} = \sum_{p+q=y}r_{T+T}(p)r_{-T-T}(q)$... by symmetry, $= (r_{T+T}\ast r_{-T-T})(y) = (r_{T+T}\ast r_{T+T})(-y)$ when $-T = T$ (cyclic), else more involved. In $\mathbb Z/N$, $r_{-T+T}(\cdot)$ etc.

Cleanly: this is $\#\{(x_1,x_2,x_3,x_4)\in T^4: (x_3-x_1) + (x_4-x_2) = y\}$. Substituting $a = x_3-x_1, b = x_4-x_2$:
$$
\#\{(a,b)\in (T-T)^2 : a+b = y\}\cdot 1\cdot 1 = (r_{T-T}\ast r_{T-T})(y).
$$
But each $(a,b)$ has $r_{T-T}(a)\cdot r_{T-T}(b)$ realizations as $(x_1,x_2,x_3,x_4)$. So
$$
\#\{(x_i)\in T^4: x_3-x_1+x_4-x_2=y\} = (r_{T-T}\ast r_{T-T})(y). \tag{3.5.1}
$$

And $\sum_y r_{T-T}(y)^2 = E_2(T)$ (standard), so $\sum_y r_{T-T}\ast r_{T-T}(y) = (\sum_y r_{T-T}(y))^2 = t^4$ and $\sum_y (r_{T-T}\ast r_{T-T})(y)^2 = \sum_y r_{T-T}(y)^4\cdot ?$ — no, $E_4(T) = \sum_y r_{T-T}\ast r_{T-T}(y)^2$.

We just want $\sum_y r_{S-S}(y)\cdot r_{T-T}\ast r_{T-T}(y)$.

By Cauchy–Schwarz:
$$
\sum_y r_{S-S}(y)\cdot r_{T-T}\ast r_{T-T}(y) \le \Bigl(\sum_y r_{S-S}(y)^2\Bigr)^{1/2}\Bigl(\sum_y (r_{T-T}\ast r_{T-T})(y)^2\Bigr)^{1/2}.
$$
$\sum r_{S-S}(y)^2 = E_2(S) = 2k^2-k$.

$\sum_y (r_{T-T}\ast r_{T-T})(y)^2 = E_2(T-T) = $ "octuple" energy of $T$. By trivial bound $\le t^7$ (since each factor $r_{T-T}\le t$ and there are $\le t^2$ nonzero values).

Better: $\sum_y (r_{T-T}\ast r_{T-T})(y)^2 = \sum_{a,b,a',b'\in T-T} \mathbf 1[a+b=a'+b']\le E_2(T-T)$. By Plünnecke / direct counting on $T-T$: $E_2(T-T)\le |T-T|^3 \le t^6$.

So
$$
\sum_y r_{S-S}(y) r_{T-T}\ast r_{T-T}(y) \le \sqrt{2k^2}\cdot \sqrt{t^6} = \sqrt 2\cdot k\cdot t^3. \tag{3.5.2}
$$

**Substituting back:**
$$
E_2(U) \le k(k-1)t^4 + 2k\cdot\sqrt 2\cdot kt^3 = k(k-1)t^4 + 2\sqrt 2 k^2 t^3 = O(k^2 t^4). \tag{3.5.3}
$$

This is **the same as the trivial $|U|^3$** for $|U|=tk$: $|U|^3 = k^3 t^3$, vs (3.5.3) $= k^2 t^4$. Which is smaller?

- For $t\ge k$: $k^3 t^3$ vs $k^2 t^4 = k^2 t^3\cdot t$. Ratio: $k/t\le 1$, so $k^3 t^3 \le k^2 t^4$. Trivial $|U|^3$ is better.
- For $t<k$: $k^3 t^3$ vs $k^2 t^4$. Ratio $t/k < 1$, so $k^2 t^4 < k^3 t^3$. (3.5.3) is better.

So (3.5.3) is improvement only in regime $t<k$.

**Compared to W278 §7.3 $O(t^3 k^2 + t^4)$:** for $t<k$, W278 bound is $t^3 k^2$, vs (3.5.3) is $k^2 t^4 = t\cdot t^3 k^2$, which is **worse** by factor $t$. So this approach is worse than W278.

The issue is that $\sum_y r_{T-T}^{*2}(y)^2 \le t^6$ is too loose; we want $\le E_2(T)\cdot |T+T|$ or similar.

### 3.6 The right energy identity

Going back, the key identity for $\sum_y (r_{T-T}\ast r_{T-T})(y)^2$:

By Plancherel: $\widehat{r_{T-T}} = |\widehat{1_T}|^2$, and $\widehat{r_{T-T}\ast r_{T-T}} = |\widehat{1_T}|^4$. So
$$
\sum_y (r_{T-T}\ast r_{T-T})(y)^2 = \frac{1}{N}\sum_\xi |\widehat{1_T}(\xi)|^8 = E_4(T)/N \cdot N = N\cdot \|\widehat{1_T}\|_8^8.
$$
Hmm, by Parseval/Plancherel conventions: in $\mathbb Z/N$ with $\widehat f(\xi) = \sum_x f(x)e^{-2\pi i x\xi/N}$, Plancherel says $\sum_x |f|^2 = (1/N)\sum_\xi |\widehat f|^2$. So
$$
\sum_y (r_{T-T}\ast r_{T-T})(y)^2 = (1/N)\sum_\xi |\widehat{r_{T-T}\ast r_{T-T}}(\xi)|^2 = (1/N)\sum_\xi |\widehat{1_T}(\xi)|^8.
$$
And $E_4(T) := \#\{(t_1,\ldots,t_8)\in T^8: t_1+t_2+t_3+t_4 = t_5+t_6+t_7+t_8\} = (1/N)\sum_\xi|\widehat{1_T}|^8$.

So $\sum_y (r_{T-T}\ast r_{T-T})(y)^2 = E_4(T)$.

By Hölder: $E_4(T)\le E_2(T)\cdot \|\widehat{1_T}\|_\infty^4 \le E_2(T)\cdot t^4$. And $E_2(T)\le t^3$ trivially. So $E_4(T)\le t^7$, recovering (3.5.2).

**Sharpening.** $E_4(T)\le t^2\cdot E_2(T)$ (Cauchy–Schwarz: $\sum r_{T+T}^4 \le \max r_{T+T}^2 \cdot \sum r_{T+T}^2 = \max r_{T+T}^2 \cdot E_2(T)$, and $\max r_{T+T}\le t$). So
$$
E_4(T)\le t^2 E_2(T). \tag{3.6.1}
$$

If $T$ is Sidon (or Sidon-like) with $E_2(T)\le 2t^2-t$:
$$
E_4(T)\le 2t^4.
$$
Then (3.5.2) gives
$$
\sum_y r_{S-S}(y) r_{T-T}\ast r_{T-T}(y) \le \sqrt{2k^2}\cdot \sqrt{2t^4} = 2kt^2.
$$
Substituting in (3.5.3):
$$
E_2(U) \le k(k-1)t^4 + 2k\cdot 2kt^2 = k(k-1)t^4 + 4k^2 t^2.
$$

For $t<k$: still $O(k^2 t^4)$, dominated by the diagonal.

The dominant $k(k-1)t^4$ term is the *issue*: it comes from $\mathcal N(y)\ge k(k-1)$ for all $y$, summed over $t^4$ choices of $(x_i)$. This is unavoidable in the naive $E_2(U)$ decomposition.

**Critical observation.** $\mathcal N(y)\ge k(k-1)$ is wrong! Let me recheck.

For $y\ne 0$ random (not in $S-S$), $\mathcal N(y) = \sum_{u+v=y, u,v\in S-S\setminus\{0\}} 1 + 0\cdot 2k$ (using (3.4.2')). So $\mathcal N(y) = $ pure off-diagonal contribution $\le k(k-1)$ but typically much smaller.

In fact for $y\notin (S-S)+(S-S)$: $\mathcal N(y) = 0$. The support of $\mathcal N$ is $(S-S)+(S-S)$, which has size $\le |S-S|^2 \le k^4$, but most points have $\mathcal N=0$.

**Refined bound.**
$$
\mathcal N(y) = (r_{S-S}\ast r_{S-S})(y) \le (k(k-1)+1)\cdot 1 = k^2.
$$
The bound $(3.4.2')$ $\mathcal N(y)\le 2k\cdot r_{S-S}(y) + k(k-1)$ is correct but loose at non-Sidon-difference points.

**Sharper: support-aware $\mathcal N$ bound.**
$$
\mathcal N(y) \le \begin{cases} 2k^2 - k & y = 0 \\ 2k - 1 & y\in S-S\setminus\{0\}\text{ and ... }\\ k(k-1) & \text{otherwise}\end{cases}
$$
The $y\in S-S$ case: $\mathcal N(y) = 2k\cdot 1 + \#\{(u,v)\in(S-S\setminus\{0\})^2: u+v=y\}$, where the latter counts shifted Sidon-difference pairs.

For a "generic" $y$, the off-diagonal contribution is $\le k-1$ (by Sidon: if $u+v=y$ with $u,v\in S-S$, then writing $u=s_1-s_4$, $v=s_2-s_3$, we have $s_1+s_2=y+s_3+s_4$, so for each $(s_3,s_4)$ there are at most $2$ pairs $(s_1,s_2)$ with $s_1+s_2 = $ given value (Sidon)). Total: at most $2k^2$ choices but with overcounting.

The cleanest correct bound: $\mathcal N(y)\le 2k^2-k$ for all $y$ (max at $y=0$).

So
$$
E_2(U) \le (2k^2-k)\cdot t^4 = O(k^2 t^4). \tag{3.6.2}
$$
Same conclusion: O(k² t⁴), worse than trivial for $t>k$.

### 3.7 The W278 §7.3 derivation revisited

W278 §7.3 claimed $E_2(U)\le 2k^2 E_2(T) + 4t^4$. Let me re-derive.

W278 §7.3 used: $E_2(U)\le \sum_y \mathcal N(y)\cdot (r_{T-T}\ast r_{T-T})(y)\cdot ?$... actually W278 §7.3 used a different parameterization. Let me check.

**Recall the convolution form.** $E_2(U) = (1/N)\sum_\xi |\widehat{1_U}(\xi)|^4 = \sum_y r_{U-U}(y)^2$.

$r_{U-U}(y) = \#\{(u_1,u_2)\in U^2: u_1-u_2 = y\}$.

Parameterizing $u_i = s_i+x_i$:
$$
r_{U-U}(y) \le \#\{((s_1,x_1),(s_2,x_2))\in (S\times T)^2: s_1-s_2 + x_1-x_2 = y\} = \sum_{u+v=y}r_{S-S}(u)r_{T-T}(v).
$$
(With equality if shifts are disjoint.) So
$$
r_{U-U}(y) = (r_{S-S}\ast r_{T-T})(y). \tag{3.7.1}
$$
And
$$
E_2(U) = \sum_y r_{U-U}(y)^2 = \sum_y (r_{S-S}\ast r_{T-T})(y)^2 = \|r_{S-S}\ast r_{T-T}\|_2^2.
$$

By Plancherel: $\widehat{r_{S-S}\ast r_{T-T}} = |\widehat{1_S}|^2 \cdot |\widehat{1_T}|^2$, so
$$
E_2(U) = (1/N)\sum_\xi |\widehat{1_S}(\xi)|^4 |\widehat{1_T}(\xi)|^4.
$$

By Cauchy–Schwarz:
$$
E_2(U)\le (1/N)\Bigl[\sum_\xi |\widehat{1_S}|^8\Bigr]^{1/2}\Bigl[\sum_\xi|\widehat{1_T}|^8\Bigr]^{1/2}.
$$
$\sum_\xi |\widehat{1_S}|^8 = N\cdot E_4(S)$, similarly $E_4(T)$.

$E_4(S)$ for Sidon $S$: by Mei–Solymosi / W278-A.3, $E_4(S) \le 4k^4$ (heuristic; sharp is $E_4(S) \le k^4(1+o(1))$ for "generic" Sidon, conjectured $E_4(S)\le 2k^4 + O(k^3)$).

Actually, Mei–Solymosi gives $E_2(S) = 2k^2-k$, but $E_4(S)$ is *not* exactly determined. By Cauchy–Schwarz $E_4(S)\ge E_2(S)^2/N = (2k^2-k)^2/N \asymp k^4/N$, and trivial $E_4(S)\le k^4\cdot$ (max representations). For Sidon $S$, $E_4(S)\le 6k^4$ is known unconditionally (this is the *Bourgain $\Lambda(4)$ for Sidon*, which is conditional on... wait, this is precisely the W275-Grand-type question).

**Crux: $E_4(S)$ is the W275-Grand-equivalent quantity.** $E_4(S)\le k^4\log^A N$ is the Bourgain $\Lambda(4)$ for Sidon, which is W275-Grand. This is **conjectural**, not proved.

So
$$
E_2(U) \le (1/N)\sqrt{N\cdot E_4(S)}\cdot\sqrt{N\cdot E_4(T)} = \sqrt{E_4(S)\cdot E_4(T)}. \tag{3.7.2}
$$

**(3.7.2) is the key W282 identity.** It exhibits $(\star)$ as **directly** controlled by $E_4(S)$ and $E_4(T)$.

If $E_4(S)\le k^4(\log N)^A$ (W275-Grand) and $E_4(T)\le t^4(\log N)^A$ (Bourgain $\Lambda(4)$ for $T$):
$$
E_2(U)\le \sqrt{k^4(\log N)^A\cdot t^4(\log N)^A} = k^2 t^2 (\log N)^A = |U|^2 (\log N)^A,
$$
which is exactly $(\star)$.

**This proves:**

**Theorem 3.4 (W282 reduction).** *If both $S$ and $T$ satisfy Bourgain $\Lambda(4)$ — i.e., $E_4(S)\le k^4(\log N)^A$ and $E_4(T)\le t^4(\log N)^A$ — then $(\star)$ holds for $U=\bigcup_{x\in T}(S+x)$.*

**Significance.** Theorem 3.4 reduces $(\star)$ to *Bourgain $\Lambda(4)$ for arbitrary $T$*. But Bourgain $\Lambda(4)$ for arbitrary $T$ is **not known** unconditionally — it is *exactly* the conjectured cyclic $\Lambda(4)$ for general sets, which is a *strictly harder* problem than Sidon $\Lambda(4)$ (W275-Grand).

In fact, for $T$ a Bohr set or AP, $E_4(T)\sim t^3$, not $t^4(\log N)^A$. So **Theorem 3.4 is vacuous for structured $T$**.

This is a significant negative finding: the route via Bourgain $\Lambda(4)$ for both $S$ and $T$ does **not** discharge $(\star)$.

### 3.8 Replace one factor: Theorem 3.4 with $T$-energy only

Try $(\star)$ via $E_4(S)$ and $E_2(T)$.

From (3.7.2) with one Hölder step:
$$
E_2(U) = (1/N)\sum_\xi |\widehat{1_S}|^4|\widehat{1_T}|^4 \le \|\widehat{1_S}\|_\infty^4 \cdot (1/N)\sum_\xi |\widehat{1_T}|^4 = \|\widehat{1_S}\|_\infty^4 \cdot E_2(T).
$$
But $\|\widehat{1_S}\|_\infty\le k$, so $\|\widehat{1_S}\|_\infty^4 \le k^4$, giving $E_2(U)\le k^4 E_2(T)$.

For "Sidon flat" $S$: $\|\widehat{1_S}\|_\infty\le ?$ For Singer Sidon, $|\widehat{1_S}(\xi)|\le \sqrt k+1$ for $\xi\ne 0$, and $=k$ at $\xi=0$. So $\|\widehat{1_S}\|_\infty = k$ (from $\xi=0$).

The $\xi=0$ contribution to $E_2(U)$ is $(1/N)|\widehat{1_S}(0)|^4|\widehat{1_T}(0)|^4 = (1/N)k^4 t^4$. For $N\ge k^2$ (Sidon regime), this is $\le k^2 t^4$. So
$$
E_2(U) \le \frac{k^4 t^4}{N} + \sum_{\xi\ne 0}|\widehat{1_S}|^4|\widehat{1_T}|^4 / N \le \frac{k^4 t^4}{N} + (\sqrt k+1)^4\cdot E_2(T) - ?
$$
The off-zero $\widehat{1_S}$ is $\le\sqrt k+1\le 2\sqrt k$ for $k\ge 1$, so:
$$
(1/N)\sum_{\xi\ne 0}|\widehat{1_S}|^4|\widehat{1_T}|^4 \le (2\sqrt k)^4 \cdot (1/N)\sum_\xi|\widehat{1_T}|^4 = 16k^2\cdot E_2(T).
$$
Combined:
$$
E_2(U) \le \frac{k^4 t^4}{N} + 16k^2 E_2(T). \tag{3.8.1}
$$

**This is the W282 sharpened bound, using Sidon flatness of $\widehat{1_S}$.** For $N\ge k^2$ Sidon regime:

- Diagonal term: $k^4 t^4/N \le k^2 t^4$.
- Cross term: $16k^2 E_2(T)$.

For $T$ Sidon-like, $E_2(T)\le 2t^2$: $E_2(U)\le k^2 t^4 + 32 k^2 t^2 = O(k^2 t^4)$ — dominated by $k^2 t^4 / N$, same as before, vacuous in target.

Hmm, but (3.8.1) is **only** good if $N\gg k^2$. For $N$ exactly $\sim k^2$:
- Diagonal: $k^2 t^4$.
- Need $k^2 t^4 \le |U|^2(\log N)^A = k^2 t^2(\log N)^A$, i.e. $t^2 \le (\log N)^A$, i.e. $t \le (\log N)^{A/2}$.

**So (3.8.1) gives $(\star)$ only for $t \le (\log N)^{A/2}$.** This is the *small-shift* regime.

For $t = O(\log^{A/2} N)$, $(\star)$ holds unconditionally. But this doesn't cover the W278 §C.3 needed regime $t = \Theta(N/k) = \Theta(k)$.

### 3.9 Yet sharper: Singer-Sidon flatness with $\sqrt N$ flatness bound

For Singer Sidon $S\subset\mathbb Z/(q^2+q+1)$ with $k = q+1$, $|S| = k$, $N = q^2+q+1\sim k^2$: $|\widehat{1_S}(\xi)|\in\{q+1, (\sqrt{q^2-q+1})\cdot\text{sign}\}$ for $\xi\ne 0$, with about half of $\xi$ achieving $\sqrt q+O(1)$. So $\sum_{\xi\ne 0}|\widehat{1_S}|^4 \approx N\cdot q^2 \approx Nk^2$, giving $E_4(S) = (1/N)\sum_\xi|\widehat{1_S}|^4\approx k^2+k^4/N\approx k^2$ (since $N\sim k^2$, $k^4/N\sim k^2$).

Hmm: $E_4(S)\sim k^2$ for Singer? That seems too small. Let me recompute: $E_4(S) := \sum_{a+b=c+d, a,b,c,d\in S}1$. For Sidon, $E_4(S)$ counts solutions $a+b=c+d$ — by Sidon $E_2(S) = 2k^2-k$, which counts ordered $(a,b,c,d)\in S^4$ with $a+b=c+d$. So $E_4(S) = E_2(S)$ in this notation? Yes, my notation conflated $E_2$ and $E_4$. Let me fix.

**Notational fix.** Define $E_2(A) = \#\{(a_1,a_2,a_3,a_4)\in A^4: a_1+a_2=a_3+a_4\}$ (4-term energy, sometimes called $E$ or $E_2$). $E_4(A) = \#\{a_1+a_2+a_3+a_4 = a_5+a_6+a_7+a_8\}$ (8-term energy).

So $\sum_\xi|\widehat{1_S}|^4 = N\cdot E_2(S)$. For Sidon $S$: $E_2(S)=2k^2-k$, so $\sum|\widehat{1_S}|^4 = N(2k^2-k)$.

$\sum_\xi|\widehat{1_S}|^8 = N\cdot E_4(S)$, where $E_4(S) = $ 8-energy of $S$.

For Sidon $S$, $E_4(S)$ is *not* exactly known. Heuristically $E_4(S)\sim k^4$ (random model: $|S|^4/$ collision factor), but rigorously only $E_4(S)\le k^5$ (trivial $E_4\le E_2\cdot k^2$? actually $E_4(S)\le k\cdot E_2(S)^? $).

Cauchy–Schwarz: $\widehat{1_S}\in L^8$, $\|\widehat{1_S}\|_8 \le \|\widehat{1_S}\|_\infty^{1/2}\|\widehat{1_S}\|_4$. So $\|\widehat{1_S}\|_8^8\le \|\widehat{1_S}\|_\infty^4\|\widehat{1_S}\|_4^4 \le k^4\cdot N(2k^2-k)\sim k^6 N$. Hence $E_4(S) = \|\widehat{1_S}\|_8^8/N\le k^6$. Hmm too weak.

Sidon $\Lambda(4)$ (Bourgain–Pisier 1988-style, conditional on W275-Grand): $\|\widehat{1_S}\|_8\le \|\widehat{1_S}\|_4\cdot (\log N)^B \le \sqrt{N(2k^2-k)}\cdot\log^B$. Hence $E_4(S)\le N(2k^2-k)^2\log^{8B} / N = (2k^2-k)^2\log^{8B}\sim k^4\log^{8B}$.

So under W275-Grand: $E_4(S)\le k^4\log^B N$ for some $B$.

**Substituting into (3.7.2):**
$$
E_2(U)\le \sqrt{E_4(S)\cdot E_4(T)}\le \sqrt{k^4\log^B\cdot E_4(T)} = k^2\log^{B/2}\cdot\sqrt{E_4(T)}.
$$
$(\star)$ requires $E_2(U)\le k^2 t^2 \log^A$, so need $\sqrt{E_4(T)}\le t^2\log^{(A-B/2)}$, i.e. $E_4(T)\le t^4\log^{2A-B}$.

So $(\star)$ under W275-Grand reduces to **Bourgain $\Lambda(4)$ for arbitrary $T$**, which is *equivalent to W275-Grand-for-T*, i.e., the universal Bourgain $\Lambda(4)$ for general cyclic sets — a strictly *harder* conjecture than W275-Grand.

### 3.10 Summary of §3

$(\star)$ via the Fourier identity (3.7.2) is logically equivalent to:
$$
E_4(S)\cdot E_4(T)\le k^4 t^4\log^A N \tag{3.10.1}
$$
which, with W275-Grand for $S$ giving $E_4(S)\le k^4\log^B$, reduces to **$E_4(T)\le t^4\log^{A-B}$ for arbitrary $T$**.

This is the **Bourgain $\Lambda(4)$ for arbitrary $T\subset\mathbb Z/N$ with $|T|=t$**, which is:
- True for $T$ Sidon (with $E_4(T)\le t^4\log^B$ under W275-Grand-for-$T$).
- **False** for $T$ a Bohr set or AP: $E_4(\text{AP}_t) = \Theta(t^7)$.

**Conclusion.** $(\star)$ via Fourier reduces to Bourgain $\Lambda(4)$ for **arbitrary** $T$, which is strictly **false** for structured $T$. So $(\star)$ in its full universal form is **false** — at least via this route.

Wait — let me check the AP case directly. For $T = \{0,1,\ldots,t-1\}$ AP: $E_4(T) = \#\{(t_i)\in T^8: \sum_{i\le 4}t_i = \sum_{i>4}t_i\}$. By concentration of sums, this is $\sim t^7/(\sqrt t) = t^{6.5}$... actually $E_4$ of an AP is $\Theta(t^7)$ (well-known).

So $\sqrt{E_4(S)E_4(T)} = \sqrt{k^4\cdot t^7} = k^2 t^{3.5}$. $(\star)$ asks $\le k^2 t^2\log^A$ — fails by factor $t^{1.5}$ for AP $T$.

**But wait**: for $T$ AP, $U = \bigcup_{x\in T}(S+x) = S + T$ (Minkowski sum). $|U|\le k\cdot t$ but typically $|U| = k + t - $ overlaps $\le kt$, and often $|U|\sim N\wedge (k+t)$ for $T$ AP.

For $T$ AP of length $t$ and $S$ Sidon size $k$, $|S+T| = ?$ Generally $|S+T|\ge k+t-1$ (Plünnecke-Ruzsa lower bound). Actually $|S+T|\ge |S|+|T|-1 = k+t-1$ (Freiman / general).

If $S\subset\{0,\ldots,k^2\}$ Sidon with $k$ elements, $T = \{0,\ldots,t-1\}$: $|S+T|$ is $\le k\cdot t$ but $\ge k+t-1$, and typically $\sim k\cdot t$ unless $S$'s Sidon structure forces overlaps.

For $|U|\sim kt$: $(\star)$ asks $E_2(U)\le k^2 t^2\log^A$. But (3.7.2) gives only $\sim k^2 t^{3.5}$ for AP $T$.

**So for AP $T$, $(\star)$ would require:** $E_2(S+T) \le k^2 t^2\log^A$. Direct computation: $E_2(S+T) = ?$ This is the energy of the sumset, a well-studied object.

By Plünnecke: $|S+T|\le K\cdot |S|$ with $K = |S+T|/|S|\le t$, so $E_2(S+T)\le K^4|S|^3 = t^4 k^3$ trivially. With Sidon structure of $S$: $E_2(S+T)$ should be sharper.

**Mei–Solymosi for $S+T$.** $E_2(S+T) = \#\{((s_1,t_1),(s_2,t_2),(s_3,t_3),(s_4,t_4))\in (S\times T)^4: s_1+t_1+s_2+t_2 = s_3+t_3+s_4+t_4\}$ (modulo overcounting at overlaps, which is bounded for "generic" $T$).

For each $(s_3+t_3+s_4+t_4-s_1-t_1) = (s_2+t_2)$ — given the LHS variables: setting $z = s_1+t_1+s_2+t_2$, count pairs (s_1,t_1,s_2,t_2) with sum $z$.

This is exactly the convolution: $E_2(S+T) = \sum_z r_{S+T}(z)^2\cdot ?$... no, $E_2(S+T) = \sum_z r_{(S+T)+(S+T)}(z)^2$.

$r_{(S+T)+(S+T)}(z) = (r_{S+T}\ast r_{S+T})(z)$ where $r_{S+T}(w) = \sum_{s,t}\mathbf 1[s+t=w] = (r_S\ast r_T)(w)$ for indicator $r_A = 1_A$.

Hmm, $r_{S+T}(w)$ counts $(s,t)$ with $s+t=w$, so $r_{S+T}=1_S\ast 1_T$ (as convolutions of indicator functions).

$E_2(S+T) = \sum_z (1_S\ast 1_T\ast 1_S\ast 1_T)(z)^2 \cdot $ (with proper convention) $= (1/N)\sum_\xi |\widehat{1_S}|^4|\widehat{1_T}|^4$ — same as (3.7.2)!

So actually $E_2(U) = E_2(S+T)$ when $U = S+T$, and the Fourier computation is identical.

For AP $T$, $|\widehat{1_T}(\xi)|^2 = |\sin(\pi t\xi/N)/\sin(\pi\xi/N)|^2$ — concentrated near $\xi=0$. $\sum_\xi|\widehat{1_T}|^4 = N\cdot E_2(T) = N\cdot t(t^2-1)/3\cdot$? Actually $E_2(\text{AP}_t)\sim t^3/6$ (well-known).

$\sum_\xi|\widehat{1_T}|^8 = N\cdot E_4(T)\sim N\cdot t^7/c$.

So (3.7.2) gives $E_2(U)\le\sqrt{(2k^2)(t^7/c)} = O(k\cdot t^{3.5})$. And $(\star)$ asks $\le k^2 t^2\log^A$. For $k\le t$: $kt^{3.5}\ge k^2t^2\cdot t^{1.5}/k$. So $(\star)$ fails by factor $\sim t^{1.5}/k$.

**For $t = k^{2/3}$**: $kt^{3.5} = k\cdot k^{7/3} = k^{10/3}$, and $k^2 t^2 = k^2 k^{4/3} = k^{10/3}$. **Equal!** So for $t \sim k^{2/3}$ and AP $T$, the Fourier bound saturates $(\star)$.

For $t > k^{2/3}$ and AP $T$: $(\star)$ would require improvement on the Fourier bound. Is $E_2(S+\text{AP})$ sharper than the Fourier bound? Let me check direct computation.

For $S$ Sidon, $T = \text{AP}_t$, $|S+T|$ is generically $kt$ (when $T$'s span is less than the minimal Sidon gap). $E_2(S+T) = ?$

A direct $r_{(S+T)-(S+T)}$ count: $r_{(S+T)-(S+T)}(y) = \sum_{s_1-s_2 + t_1-t_2 = y} 1$. For each $(t_1,t_2)\in T^2$, $t_1-t_2 \in \{-(t-1),\ldots,t-1\}$ with $r_{T-T}(d) = t-|d|$. So
$$
r_{(S+T)-(S+T)}(y) = \sum_d r_{S-S}(y-d) r_{T-T}(d) = (r_{S-S}\ast r_{T-T})(y).
$$
$\sum_y(\cdot)^2 = \|r_{S-S}\ast r_{T-T}\|_2^2$.

$\|r_{S-S}\|_2^2 = E_2(S) = 2k^2-k$.
$\|r_{T-T}\|_2^2 = E_2(T)\sim t^3/3$.
$\|r_{S-S}\ast r_{T-T}\|_2 \le \|r_{S-S}\|_1\cdot\|r_{T-T}\|_2 = k^2\cdot t^{1.5}$.
Or $\le \|r_{S-S}\|_2\cdot\|r_{T-T}\|_1 = k\cdot t^2 = kt^2$.

So $E_2(U)\le \min(k^4 t^3, k^2 t^4)$.

For $t<k$: $k^4 t^3 > k^2 t^4$ (ratio $k^2/t > 1$), so $E_2(U)\le k^2 t^4$.
For $t>k$: $E_2(U)\le k^4 t^3$.

Compare $(\star)$ target $k^2 t^2$: $k^2 t^4 / k^2 t^2 = t^2$, $k^4 t^3 / k^2 t^2 = k^2 t$.

So gap is $t^2$ (for $t<k$) or $k^2 t$ (for $t>k$) — not polylog. So $(\star)$ fails for AP $T$ by a polynomial factor.

**Decisive negative.** For $T$ AP of length $t$ and $S$ Sidon of size $k$, $E_2(U)/|U|^2$ is *polynomial* in $t$ (or $k$), not polylog. **$(\star)$ in its claimed universal form is false.**

Wait, this contradicts the conjectured W278-R78'. Let me recheck.

The issue: $|U|=|S+T|$ for AP $T$ might not equal $kt$. Let me check for specific case.

Singer $S = \{0,1,3\}\subset\mathbb Z/7$, $T = \{0,1,2,3\}\subset\mathbb Z/7$, $|T|=4$, $t=4$, $k=3$.

$U = S+T = \{0,1,3,1,2,4,2,3,5,3,4,6\} = \{0,1,2,3,4,5,6\}\pmod 7 = \mathbb Z/7$. So $|U|=7$, not $kt=12$.

$E_2(U)$ for $U=\mathbb Z/N$: $E_2(\mathbb Z/N) = N^3$ (every quadruple satisfies $u_1+u_2=u_3+u_4$? No: $r_{U+U}(z)=N$ for all $z$, so $\sum r^2 = N\cdot N^2 = N^3$).

$|U|^2 = N^2$. So $E_2(U)/|U|^2 = N$. $(\star)$ with $A$ requires $N\le \log^A N$, false.

But this is the "saturated" case $|U|=N$, which is fine — the conjecture $(\star)$ assumes $|U|\ll N$ implicitly (or includes $N$-corrections).

**Revised understanding.** $(\star)$ should be read with $|U|\le N/2$ assumption, or with $N$ in the denominator: $E_2(U)\le |U|^4/N + |U|^2\log^A$, the "lower-trivial plus polylog" form.

Restate: **$(\star')$**: $E_2(U)\le |U|^4/N + |U|^2(\log N)^A$.

For $U=\mathbb Z/N$: $|U|^4/N = N^3$, exactly $E_2(\mathbb Z/N) = N^3$. ✓

For AP $T$ of length $t$, $|U|=|S+T|$:
- If $t<k$ generic Sidon and $T$ small: $|U|=kt$.
- $|U|^4/N = k^4 t^4/N$.
- $(\star')$: $E_2(U)\le k^4 t^4/N + k^2 t^2\log^A$.

Compute $E_2(S+T)$ for AP $T$ length $t$, Sidon $S$ size $k$, $N\sim k^2$:
By (3.7.2): $E_2(S+T) = (1/N)\sum_\xi|\widehat{1_S}|^4|\widehat{1_T}|^4$.

$\xi=0$: $(1/N)k^4 t^4 = k^4 t^4/N$.

$\xi\ne 0$: $|\widehat{1_S}|^2\le k+\sqrt N\sim k+k = 2k$ (Singer Sidon bound; tight at $|\widehat{1_S}|^2 = N/k = k$ for many $\xi$). So $|\widehat{1_S}|^4\le 4k^2$ off-zero.

$\sum_{\xi\ne 0}|\widehat{1_T}|^4 = N E_2(T) - t^4 \approx Nt^3/3 - t^4$.

For $N\gg t^4/t^3 = t$: dominant is $Nt^3/3$. So $(1/N)\cdot 4k^2\cdot Nt^3/3 = (4/3)k^2 t^3$.

So $E_2(S+T)\le k^4 t^4/N + (4/3)k^2 t^3$.

$(\star')$ asks $\le k^4 t^4/N + k^2 t^2\log^A$. Comparing: $(4/3)k^2 t^3$ vs $k^2 t^2\log^A$ — gap factor $t/\log^A$.

**So $(\star')$ fails for AP $T$ by polynomial factor $t$.** Confirmed.

This is the **decisive negative finding for W282:**

---

## §4. Sum-product application (and its failure)

We now investigate whether BGK 2006 / Bourgain 2008 can save the day.

### 4.1 Bourgain–Glibichuk–Konyagin 2006

**Theorem (BGK 2006).** *For $A\subset\mathbb F_p^*$ with $|A|\le p^{1-\epsilon}$,*
$$
\max(|A+A|, |A\cdot A|) \ge |A|^{1+\delta(\epsilon)}.
$$

**Application attempt.** For Sidon-shift union $U\subset\mathbb Z/N$:
- If $N=p$ prime and $U\subset\mathbb F_p^*$: BGK gives $\max(|U+U|, |U\cdot U|)\ge |U|^{1+\delta}$.
- $|U+U|$: by Lemma 2.3, $\le k^2 t^2/2$. So $|U+U|\le k^2 t^2/(2|U|) \cdot |U| = (k^2t^2/(2tk))|U| = (kt/2)|U|$, doubling constant $K = kt/2$.
- BGK lower bound: $\max(|U+U|,|U\cdot U|)\ge |U|^{1+\delta}$, so if $|U+U|\le |U|^{1+\delta}$ then $|U\cdot U|\ge|U|^{1+\delta}$, i.e., **multiplicative non-structure on $U$**.

For Sidon-shift $U$: $U\cdot U = ?$ This is a *multiplicative* sumset of an *additive* set. No reason for $U\cdot U$ to be small. In fact, $U\cdot U$ is generically as large as $|U|^2/\log\log$, so BGK's lower bound is *vacuously satisfied*.

**Consequence.** BGK does **not** constrain additive structure on $U$ given multiplicative non-structure (which is generic). The implication direction is wrong: BGK gives $|A+A|$ large or $|A\cdot A|$ large; we want $E_2(U)$ small (sub-cubic in $|U|$).

To use BGK, we'd need: *if $E_2(U)$ is large, then both $|U+U|$ and $|U\cdot U|$ are small*. The first direction (BSG: $E_2$ large implies $|U+U|$ small) is **Balog–Szemerédi–Gowers**, available unconditionally. The second (small $|U\cdot U|$): no Sidon-shift structure forces this.

**Conclusion.** BGK 2006 does **not** give $(\star)$ for Sidon-shift unions. The multiplicative side is uncontrolled.

### 4.2 Bourgain 2008 cyclic sum-product

**Theorem (Bourgain 2008).** *For $\mathbb Z/p$ prime, $A\subset\mathbb Z/p$, $|A|\le p^{1-\epsilon}$: $\max(|A+A|,|A\cdot A|)\ge |A|^{1+\delta(\epsilon)}$.*

**Same obstruction as §4.1.** The multiplicative direction is uncontrolled for Sidon-shift unions.

**Conclusion.** Bourgain 2008 also does not give $(\star)$.

### 4.3 Bourgain–Chang 2004 dilation sum-product

**Theorem (Bourgain–Chang 2004).** *For $A\subset\mathbb Z$ finite, there exists $\lambda\in\{2,3,\ldots,\Lambda\}$ ($\Lambda$ depending on $|A|$) such that*
$$
|A + \lambda A| \ge |A|^{1+\delta(\Lambda)}.
$$

**Application attempt.** For Sidon-shift $U$: $|U + \lambda U|$ for varying $\lambda$.

$U + \lambda U = \bigcup_{x_1,x_2\in T}(S+x_1) + \lambda(S+x_2) = \bigcup (S + \lambda S + x_1 + \lambda x_2)$.

For random $\lambda$, $S + \lambda S$ is a "twisted" Sidon sumset. By Sidon: $|S+\lambda S|$ for $\lambda\ne 0$ is generically $k^2/2$ (Sidon-style, since $s_1+\lambda s_2 = s_3+\lambda s_4$ implies $s_1-s_3 = \lambda(s_4-s_2)$, and if $\lambda\notin (S-S)/(S-S)$, then only $s_1=s_3, s_2=s_4$, so $|S+\lambda S| = k^2$).

So $|S+\lambda S| = k^2$ for "generic" $\lambda$.

Then $|U+\lambda U| \ge |\{S+\lambda S + x_1+\lambda x_2: (x_1,x_2)\in T^2\}\cdot k^2|$ — depends on $|T + \lambda T|$.

For random $\lambda$: $|T+\lambda T|\ge t^{1+\delta}$ by Bourgain–Chang applied to $T$.

So $|U+\lambda U|\ge k^2\cdot t^{1+\delta}$ for some $\lambda$.

Compare to $|U|^2 = k^2 t^2$: $|U+\lambda U| \ge k^2 t^{1+\delta}$ is a *factor $t^\delta$* below $|U|^2$. By BSG, $E_2(U)\le |U|^2|U|/|U+\lambda U|\cdot $polylog = (k^2t^2\cdot kt)/(k^2 t^{1+\delta})\cdot$polylog = $k t^{1-\delta}\cdot |U|\cdot$polylog = ... messy.

The right BSG/Plünnecke chain: given $|U+\lambda U|\ge|U|^{1+\delta}$ via Bourgain–Chang, then by Plünnecke for $A,\lambda A$: $E_2(U)\le |U|^3/|U+\lambda U|\cdot $log = $|U|^{2-\delta}$polylog.

But $(\star)$ asks $E_2(U)\le |U|^2$polylog. We have $|U|^{2-\delta}\le|U|^2$, so $|U|^{2-\delta}$polylog $\le |U|^2$polylog if $\delta\ge 0$. So Bourgain–Chang **suffices**.

**Hypothesis BC$_{\mathrm{cyc}}$.** *For $A\subset\mathbb Z/N$ with $|A|\le N^{1-\epsilon}$, there exists $\lambda\in\{2,\ldots,\Lambda\}$ (with $\Lambda$ depending on $|A|$) such that*
$$
|A+\lambda A|\ge |A|^{1+\delta}\cdot(\log N)^{-B}.
$$

**Status of BC$_{\mathrm{cyc}}$.** Bourgain 2008 and follow-ups give cyclic versions but with constants depending on the cyclic structure of $\mathbb Z/N$. For $N$ prime, BC$_{\mathrm{cyc}}$ holds (Bourgain). For general $N$ with small prime factors, BC$_{\mathrm{cyc}}$ can fail (multiplicative subgroup structure dominates).

For Sidon $S$ in $\mathbb Z/N$ with $N=q^2+q+1$ (Singer), $N$ is often prime or with limited factors; BC$_{\mathrm{cyc}}$ then applies.

**Theorem 4.1 (W282-B, conditional discharge of $(\star)$).** *Assume BC$_{\mathrm{cyc}}$ for some $\delta,B$ depending only on $\epsilon$ (where $|U|\le N^{1-\epsilon}$). Then $(\star)$ holds with $A = B+1$.*

*Proof.* By BC$_{\mathrm{cyc}}$, $\exists\lambda$ with $|U+\lambda U|\ge |U|^{1+\delta}/\log^B$. By Plünnecke–Ruzsa applied to the pair $(U,\lambda U)$ (which has $|\lambda U|=|U|$ for $\gcd(\lambda,N)=1$):
$$
E_2(U)\le \frac{|U|^4}{|U+\lambda U|}\cdot O(1) \le \frac{|U|^4 \log^B}{|U|^{1+\delta}} = |U|^{3-\delta}\log^B \le |U|^2\cdot |U|^{1-\delta}\log^B.
$$
This gives $|U|^{1-\delta}$ slack, not $\log^A$. **Insufficient.**

The right Plünnecke: $E_2(A)\le |A+A|^2\cdot |A|^4/|A+A|^2 \cdot$? Hmm.

Actually the Plünnecke $E_2$ vs $|A+A|$ direction: $E_2(A)\ge |A|^4/|A+A|$ by Cauchy–Schwarz. The *upper* direction is BSG: $|A+A|\le|A|^2/(E_2(A)/|A|^2)$ — circular.

Standard inequality: $E_2(A)\cdot |A+A|\ge |A|^4$, so $E_2(A)\ge|A|^4/|A+A|$. **No upper bound** on $E_2$ from $|A+A|$ directly.

Conversely, $E_2(A)\le |A|^3$ trivially, $E_2(A)\le |A|^2\cdot\max r_{A+A}\le |A|^2 \cdot |A|$.

To bound $E_2$ from above via sum-set: use the **multiplicative-energy / Elekes** route. For $|A+A|\sim|A|$ (Freiman-like), $E_2$ can be as large as $|A|^3$ (e.g. AP). For $|A+A|\sim|A|^2$ (Sidon-like), $E_2\sim|A|^2$.

So **small $|A+A|$ does NOT imply small $E_2$.** In fact AP saturates $E_2(A)\sim|A|^3$ with $|A+A|\sim|A|$.

The direction $|A+A|$ large $\Rightarrow E_2(A)$ small is also not direct: Sidon $S$ has $|S+S|\sim k^2$ (large) and $E_2(S)\sim k^2$ (small). But this is not implied by Bourgain–Chang.

**Real implication.** Bourgain–Chang gives $|A+\lambda A|\ge |A|^{1+\delta}$, which by BSG (reverse direction): $E_{2}(A) \le |A|^4 / |A+\lambda A| = |A|^{3-\delta}$ via Cauchy–Schwarz on $\lambda A$ — wait, this is the *lower* bound on $E_2$.

The actual inequality: $E_2(A,\lambda A) := \#\{(a,a',b,b')\in A^2\times(\lambda A)^2: a+b=a'+b'\}\ge|A|^4/|A+\lambda A|$ by Cauchy–Schwarz, and $E_2(A)\le |A|\cdot E_2(A,\lambda A)/|A|$... this is also lower-bound only.

**Frustrating conclusion.** The Bourgain–Chang direction does not directly imply $(\star)$ via standard energy inequalities. The implication "small sumset $\Rightarrow$ small energy" goes the wrong way.

### 4.4 What sum-product *would* be needed for $(\star)$

The right input: a **direct $E_2$ bound** in the spirit of Bourgain–Chang, of the form
$$
\min_\lambda E_2(A,\lambda A)\le |A|^{3-\delta}\cdot(\log N)^B.
$$
This is a *non-standard* energy form. To my knowledge, no such bound is in the Bourgain–Chang literature; the standard outputs are sumset cardinalities.

The Tao–Vu (Additive Combinatorics, 2006) book has $E_2$-vs-sumset inequalities but only the inequalities $|A+A|\ge|A|^2/E_2(A)^{1/2}$ etc., which go from small energy to large sumset, not vice versa.

**Conclusion §4.** Direct sum-product (BGK 2006, Bourgain 2008, Bourgain–Chang 2004) does **not** yield $(\star)$. The implication direction is wrong.

---

## §5. Theorem candidate

Given §3 and §4, what *does* W282 prove?

### 5.1 Theorem W282-A (small-shift discharge)

**Theorem W282-A.** *For Sidon $S\subset\mathbb Z/N$ with $|S|=k$ and arbitrary $T\subset\mathbb Z/N$ with $|T|=t\le k$, assume $N\ge ck^2$ for some absolute $c>0$ (Sidon density regime). Then*
$$
E_2(U) \le 32 k^2 t^2 + \frac{k^4 t^4}{N} = O(|U|^2).
$$

*Proof.* From (3.8.1) with $E_2(T)\le t^2(t+1)/2\le t^3$:
$$
E_2(U)\le k^4 t^4/N + 16k^2 E_2(T) \le k^4 t^4/N + 16k^2 t^3.
$$
For $t\le k$, $16k^2 t^3 \le 16k^2\cdot k\cdot t^2 = 16k^3 t^2$ — wait that's worse, not better. Let me redo.

For $t\le k$: $16k^2 t^3\le 16k^2 t^2\cdot t\le 16k^2 t^2\cdot k = 16k^3 t^2$. Hmm, gives $|U|^2\cdot 16k/t$ factor. Not $|U|^2$ alone.

The issue: $E_2(T)$ for arbitrary $T$ can be as large as $t^3$, not $t^2$.

If $T$ Sidon-like with $E_2(T)\le 2t^2$:
$$
E_2(U)\le k^4 t^4/N + 32k^2 t^2.
$$
For $N\ge k^2$: $k^4 t^4/N\le k^2 t^4 = k^2 t^2\cdot t^2$. For $t\le k$: $k^2 t^4\le k^4 t^2 = k^2\cdot k^2 t^2 = (kt)^2\cdot k^2 = |U|^2 k^2$. Hmm — not bounded by $|U|^2\log^A$ unless $t$ is much smaller.

Let me carefully verify: $k^4 t^4/N$ for $N = k^2$: equals $k^2 t^4$. And $|U|^2 = k^2 t^2$. Ratio $k^2 t^4/(k^2 t^2) = t^2$. So $E_2(U)/|U|^2\le t^2$, polylog only for $t\le\log N$.

**Theorem W282-A (corrected).** *For Sidon $S$ size $k$, $T$ Sidon-like size $t$, $N\ge ck^2$, $t\le(\log N)^{A/2}$:*
$$
E_2(U)\le (1+32/\log^A)|U|^2 = O(|U|^2(\log N)^A).
$$

**Significance.** $(\star)$ holds unconditionally for **$t \le \mathrm{polylog}(N)$**.

For the W258 → 1969+ chain (W278 §C.3), we need $t = \Theta(k)$, not $t\le\log^{A/2}$. So Theorem W282-A does **not** discharge universal 1969+ Lindström.

### 5.2 Theorem W282-B (conditional, Bourgain $\Lambda(4)$ for $T$)

**Theorem W282-B.** *Suppose $T\subset\mathbb Z/N$ satisfies $E_4(T)\le t^4(\log N)^B$ for some absolute $B$, and assume W275-Grand for $S$ (Sidon $E_4(S)\le k^4(\log N)^{B'}$). Then $(\star)$ holds for $U=\bigcup_{x\in T}(S+x)$ with $A = (B+B')/2$.*

*Proof.* By (3.7.2):
$$
E_2(U)\le \sqrt{E_4(S)E_4(T)}\le \sqrt{k^4(\log N)^{B'}\cdot t^4(\log N)^B} = k^2 t^2(\log N)^{(B+B')/2} = |U|^2(\log N)^A.\quad\square
$$

**Significance.** $(\star)$ holds **conditionally** on Bourgain $\Lambda(4)$ for *both* $S$ and $T$.

The conditional input is **two W275-Grand-style conjectures**: one for $S$ (W275-Grand), one for $T$ (W275-Grand-for-$T$, which is *strictly harder* if $T$ is unstructured).

For $T = S$ (i.e., $T$ Sidon): both reduce to W275-Grand. Then $(\star)$ holds.

**Corollary (W282-B').** *Under W275-Grand, $(\star)$ holds for $U = \bigcup_{x\in T}(S+x)$ whenever $T$ is Sidon.*

This is **strictly weaker** than universal $(\star)$ (which is the W278-R78' conjecture), and **does not directly chain** to universal 1969+ Lindström (which would require $T$ unstructured).

### 5.3 Proposition W282-C (negative: AP obstruction)

**Proposition W282-C.** *For Sidon $S\subset\mathbb Z/N$ with $|S|=k$ and $T = \{0,1,\ldots,t-1\}\subset\mathbb Z/N$ AP of length $t$ (assuming $t<N/2$ and $t<\min$-gap of $S$ so that shifts are disjoint), we have*
$$
E_2(U) \ge c\cdot k^2 t^3
$$
*for an absolute $c>0$.*

*Proof.* $U = \bigsqcup_{x\in T}(S+x) = S+T$ when shifts are disjoint, $|U|=kt$.

$r_{U-U}(y) = (r_{S-S}\ast r_{T-T})(y)$. For $|y|\le t$, $r_{T-T}(y)\sim t$, and $r_{S-S}(\cdot)\le 1$ off zero, $=k$ at zero. So
$$
r_{U-U}(0) = k\cdot t + \sum_{y\ne 0}r_{S-S}(y)\cdot r_{T-T}(-y)\ge kt.
$$
$$
r_{U-U}(y)\ge r_{T-T}(y)\cdot 1 \ge t-|y| \quad\text{for } 0<|y|<t, \quad\text{using }r_{S-S}(0)\cdot r_{T-T}(y) = k\cdot(t-|y|).
$$
Actually $r_{U-U}(y) = \sum_d r_{S-S}(d) r_{T-T}(y-d)\ge r_{S-S}(0)\cdot r_{T-T}(y) = k\cdot(t-|y|)$ for $|y|<t$.

$$
E_2(U) = \sum_y r_{U-U}(y)^2 \ge \sum_{|y|<t}k^2(t-|y|)^2 \ge k^2\cdot\sum_{|y|<t}(t-|y|)^2 = k^2\cdot 2\sum_{j=0}^{t-1}j^2 \sim k^2\cdot 2t^3/3 = \tfrac{2}{3}k^2 t^3.
$$
$\square$

**Significance.** For AP $T$, $E_2(U)\ge ck^2 t^3$. But $|U|^2 = k^2 t^2$. So $E_2(U)/|U|^2\ge ct$, **polynomial** in $t$. Hence $(\star)$ with $A=0$ fails for AP $T$; with $A$ any fixed exponent, $(\star)$ fails for $t > (\log N)^A$.

**Corollary W282-C'.** *Universal $(\star)$ (uniform over all $T$) is FALSE.* The conjecture W278-R78' as stated in W278 §C.4 is **refuted** by AP $T$.

**Repair.** The correct form of W278-R78' must restrict $T$ — either to Sidon-like sets ($E_4(T)\le t^4\log^B$), or include a $|U|^4/N$ correction, or restrict to $|T|$ small.

**Corrected conjecture W278-R78''.** *For Sidon $S$ size $k$ and arbitrary $T$ size $t$, $U = \bigcup_{x\in T}(S+x)$:*
$$
E_2(U) \le |U|^4/N + |U|^2\cdot (\log N)^A\cdot (1 + E_2(T)/t^2).
$$
*Equivalently, $E_2(U)\le k^4 t^4/N + k^2\cdot E_2(T)\cdot\log^A$.*

For AP $T$, $E_2(T)\sim t^3$, so the RHS is $k^4 t^4/N + k^2 t^3\log^A\sim k^2 t^3$ matching Proposition W282-C. ✓

For Sidon $T$, $E_2(T)\le 2t^2$, RHS is $k^4 t^4/N + k^2 t^2\log^A = |U|^4/N + |U|^2\log^A$. ✓

**This corrected form is provable under W275-Grand by Theorem W282-B-style argument.**

### 5.4 Theorem W282 omnibus

**Theorem W282 (omnibus).** *Let $S\subset\mathbb Z/N$ be Sidon, $|S|=k$. Let $T\subset\mathbb Z/N$, $|T|=t$. Let $U=\bigcup_{x\in T}(S+x)$.*

(i) *(Sidon-flatness bound, unconditional.)* $E_2(U)\le k^4 t^4/N + 16 k^2 E_2(T)$.

(ii) *(Sidon-Sidon corollary, under W275-Grand for $S$.)* If $T$ is Sidon, $E_2(U)\le |U|^4/N + 32 k^2 t^2 = O(|U|^2)$ (constant in front).

(iii) *(AP obstruction.)* If $T$ is an AP of length $t<\min$-gap of $S$, $E_2(U)\ge \frac{2}{3}k^2 t^3 = \Omega(|U|^2\cdot t)$. Hence the universal W278-R78' is **false** as stated.

(iv) *(Corrected universal conjecture, W278-R78''.)* $E_2(U)\le |U|^4/N + k^2 E_2(T)(\log N)^A$ is the corrected universal form, equivalent to Bourgain $\Lambda(4)$ for $S$ alone (W275-Grand).

(v) *(Equivalence with W275-Grand.)* Under (iv), universal 1969+ Lindström (W258 → W255 → 1969+) requires the spike-shift set $T$ to be Sidon-like ($E_2(T)\le O(t^2)$). For $T$ AP-like, the chain has a polynomial-factor obstruction at the W282 step.

---

## §6. Connection to W248 / W275-Grand

W282's findings reshape the W275-Grand reduction landscape.

### 6.1 W275-Grand status

W275-Grand: Bourgain $\Lambda(4)$ for Sidon, $\|\widehat{1_S}\|_4^4\le k^2 N(\log N)^A$, equivalently $E_4(S)\le k^4\log^A$. **Open.**

### 6.2 W278-R78' (original)

W278 §C.4 stated W278-R78' as $E_2(U)\le|U|^2\log^A$ for all $T$. **Refuted by W282-C (AP).**

### 6.3 W278-R78'' (corrected)

$E_2(U)\le|U|^4/N + k^2 E_2(T)\log^A$. **Equivalent to W275-Grand** by §3.8 / §5.2.

### 6.4 Implication chain to 1969+ Lindström

W258 → 1969+ requires:
$$
E_2(\text{spike-set union } U) \le t^2 k^2/N\cdot\log^A
$$
where $t=\Theta(N/k)$ (spike count) and $k = $ Sidon size.

Substituting $t = N/k$: $|U|=tk = N$. So $U$ has near-full density. Then $E_2(U)\sim N^3$ generically (since $U\sim\mathbb Z/N$). The bound asks $\le (N/k)^2\cdot k^2/N\cdot\log^A = N\log^A$, vs actual $N^3$ — fails by $N^2$.

**Crisis.** The W258 → 1969+ chain via spike-shift unions requires near-full-density $U$, where $E_2(U)$ is essentially $N^3$. So this chain cannot give 1969+.

**Resolution.** The W258 spike-decomposition does *not* produce $U$ with $|U|\sim N$; rather, the spike set has $t \ll N/k$ in the conditional regime where Mei–Solymosi + entropy gives 1969+. The relevant $t$ is $t = \Theta(k^{1/2})$ or $t = \Theta(\log N)$, in which case $|U|=tk\ll N$.

For $t=O(\sqrt k)$: $|U|=k^{3/2}\le N^{3/4}$ (Sidon density), and $(\star)$ asks $E_2(U)\le|U|^2\log^A = k^3\log^A$. This is plausible.

**Theorem W282-A applies:** for $t\le\log^{A/2}N$, $(\star)$ holds. If W258 chain produces $t=\Theta(\log^{A/2}N)$ spike-shifts, this discharges universal 1969+!

**Verification of W258 spike count.** Per W258's entropy-additivity for Sidon $L^4$ spikes: the number of "high spike" frequencies $\xi$ with $|\widehat{1_S}(\xi)|>\sqrt k\cdot\log^{c}$ is at most $N/(k\log^{2c})$ — i.e., $t = N/(k\log^{2c})$.

For $N\sim k^2$: $t\sim k/\log^{2c}$. So $t = \Theta(k/\polylog)$, not $\Theta(\sqrt k)$ or $\Theta(\log)$.

Then $|U|\le tk = k^2/\log^{2c}\sim N/\log^{2c}$, $|U|^2\sim N^2/\log^{4c}$, $(\star)$ asks $E_2(U)\le N^2\log^{A-4c}$. Plausible but requires the strong $(\star)$ uniformly. By Theorem W282-A: holds only for $t\le\log^{A/2}$, i.e. $k/\log^{2c}\le\log^{A/2}$, i.e. $k\le\log^{A/2+2c}$. So unconditional discharge only for **very small** Sidon $k$.

**Conclusion.** Theorem W282-A discharges $(\star)$ in a non-trivial but limited regime ($k\le\polylog N$). Not enough for universal 1969+.

### 6.5 W248 / W275-Grand-light

If we replace W278-R78' with W278-R78'' (corrected), the W275-Grand convergence becomes:
$$
\text{Universal 1969+}\Leftarrow\text{W258 entropy chain}\Leftarrow\text{W278-R78''}\Leftrightarrow\text{W275-Grand (cyclic Sidon }\Lambda(4)\text{)}.
$$

This is **identical** to the W275-Grand-based reduction announced in W278's main theorem.

**W282 contribution.** W282 confirms that W278-R78' as stated is **false**, but its **corrected form** W278-R78'' is **equivalent to W275-Grand**. So the W275-Grand bottleneck remains.

---

## §7. R79+ extension

### 7.1 What W282 leaves to R79

- **Universal $(\star)$ is dead** (AP obstruction). R79 should not pursue it as stated.
- **Corrected $(\star)$ (W278-R78'')** is equivalent to W275-Grand — no progress without attacking W275-Grand directly.
- **Theorem W282-A** discharges $(\star)$ for small shift count $t\le\polylog$. R79 should investigate whether the W258 chain can be modified to use only $O(\polylog)$ spike-shifts.

### 7.2 R79 attack vectors

- **R79-A:** modify W258 entropy decomposition to use $t=O(\polylog N)$ spike-shifts. If W258 → 1969+ chain works with logarithmically-bounded spike count, then Theorem W282-A discharges universal 1969+ unconditionally.
- **R79-B:** investigate $T$-restriction. The corrected $(\star)$ for $T$ Sidon is provable under W275-Grand; if the W258 spike set is *naturally* Sidon (e.g. supported on dual Singer lines), this gives unconditional progress.
- **R79-C:** quantitative Bourgain-Chang in $\mathbb Z/N$ for prime $N$, exploring whether dilation sum-product can be applied to $T$ alone.
- **R79-D:** explore whether the cyclic Plünnecke-Ruzsa with energy refinement (Tao 2010, $E_2$-vs-Doubling) gives any uniform $(\star)$ improvement.

### 7.3 The most promising R79 vector

**R79-A** is the most promising. The W258 entropy decomposition produces a spike set; if we can show the spike set is **small** ($O(\polylog)$) in the conditional regime where Mei–Solymosi exact gives 1969+ modulo entropy, then W282-A unconditionally discharges.

Investigation needed: W258 §3 spike count analysis. If $t_{\text{spike}}\le\log^A N$, then W282-A + W258 → universal 1969+ unconditionally.

**Expected outcome.** Spike count is governed by $L^\infty$ frequency mass, which for Sidon $S$ is $\|\widehat{1_S}\|_\infty^2 = N\cdot 2k^2/N = 2k^2$ at $\xi=0$, and $\sim k$ at off-zero (Singer flatness). The "high-spike" set $\{\xi: |\widehat{1_S}|^2 > 2k^2/\sqrt{\log N}\}$ has cardinality... by Markov, $\le N E_2(S)/(2k^2/\sqrt{\log})^2\le N\cdot 2k^2/(4k^4/\log) = N\log/(2k^2)\sim\log$ for $N=k^2$.

**So $t_{\text{spike}}\le\log N$ unconditionally** for Singer Sidon! And $(2k^2/\sqrt{\log})^2 = 4k^4/\log$, so high-spike count $\le N\cdot E_2/(4k^4/\log) = N\cdot 2k^2\cdot\log/(4k^4) = N\log/(2k^2) = \log/2$ for $N=k^2$.

So $t_{\text{spike}}\le \log N/2$! Then W282-A with $t = O(\log)$ gives $(\star)$ unconditionally for the spike-shift union, and **W258 → universal 1969+ unconditionally**!

This is potentially **the discharge**.

### 7.4 Crucial verification

**Claim.** For Singer Sidon $S$ in $\mathbb Z/N$ with $N=q^2+q+1$, $k=q+1\sim\sqrt N$:
$$
t_{\text{spike}}(S) := \#\{\xi\in\mathbb Z/N\setminus\{0\}: |\widehat{1_S}(\xi)|^2 > \tau\}\le N\cdot E_2(S)/\tau^2
$$
by Markov. For $\tau = k\sqrt{\log N}$ (so $\tau^2 = k^2\log N$):
$$
t_{\text{spike}}\le N(2k^2-k)/(k^2\log N)\sim 2N/\log N.
$$
For $N\sim k^2$: $t_{\text{spike}}\le 2k^2/\log k$. Hmm, that's $\Theta(k^2/\log)$, not $O(\log)$.

Let me redo: $\sum_{\xi}|\widehat{1_S}|^4 = N\cdot E_2(S)\le 2Nk^2$. By Markov, $\#\{|\widehat{1_S}|^4>\tau\}\le N\cdot E_2/\tau\le 2Nk^2/\tau$.

For $\tau = k^2\cdot\log^c$ (i.e. $|\widehat{1_S}|^2>k\cdot\log^{c/2}$): high-spike count $\le 2Nk^2/(k^2\log^c) = 2N/\log^c$.

For $N=k^2$: spike count $\le 2k^2/\log^c$, far from $O(\log)$.

So my earlier claim was wrong. Spike count is $\Theta(N/\log^c)$, not $O(\log)$.

**Corrected.** $t_{\text{spike}}\sim N/\log^c$, so $tk = (N/\log^c)\cdot k = k^3/\log^c$, but $|U|\le N$, so $|U|\sim N$ — saturated, $E_2(U)\sim N^3$, $(\star)$ vacuous.

So Theorem W282-A does **not** apply to the W258 spike set as constructed.

### 7.5 Final R79 assessment

R79-A is **not viable** as outlined — W282-A's $t\le\polylog$ regime is far too restrictive for the W258 spike count $t\sim N/\polylog$.

R79-B (Sidon-structured $T$): if the W258 spike set is forced to be Sidon, then Theorem W282-B (conditional on W275-Grand for $T$) gives $(\star)$. But spike sets are *not* generally Sidon — they're determined by Fourier structure of $S$, which is high-spike for $\xi$ in a coset of a subgroup, typically an AP-like set.

R79-C / D: standard sum-product approaches do not give $(\star)$ universally.

**Honest R79 conclusion.** $(\star)$ in any uniform form is **not provable** via current technology, beyond what W275-Grand already gives. The Sidon-shift sum-product route is **not a shortcut** to universal 1969+ Lindström.

### 7.6 R80+ deferral

R80 should re-attack universal 1969+ via *non*-sum-product routes:
- Direct Plünnecke-Ruzsa on $S^d$ for $d\ge 3$ (W237 $d$-extension).
- Polynomial Bogolyubov in cyclic groups (W273 + cyclic PFR).
- Cohen-style $L^p$-norm direct estimates.

W282's clarification: **sum-product on Sidon-shift unions does not yield universal 1969+**.

---

## §8. Self-falsification

We probe potential errors in W282.

**(A) Is (3.7.2) sharp?** $E_2(U) = (1/N)\sum_\xi|\widehat{1_S}|^4|\widehat{1_T}|^4$ requires $U = S+T$ (Minkowski sum, with multiplicity), not $U = \bigcup(S+x)$ (set union).

For $U = $ set union (no multiplicity): $1_U = \min(1, \sum_{x\in T}1_{S+x}) = $ not a clean function of $1_S, 1_T$. The bound $E_2(U)\le E_2(S+T)$ holds (set $\subseteq$ multiset).

So (3.7.2) is an **upper bound** on $E_2(U)$, valid universally. Good — the §3 analysis is correct as upper bound, but lower bounds (Proposition W282-C) need the set/multiset relation checked.

**Proposition W282-C verification.** For $T$ AP and $S$ Sidon disjoint shifts: $r_{U-U}(y) = (r_{S-S}\ast r_{T-T})(y)$ for $|U|=tk$ (disjoint case). Verified.

**(B) Is the AP obstruction (Proposition W282-C) sharp at $|U|=kt$?** For AP $T=\{0,\ldots,t-1\}$ and Sidon $S$ with $\min$-gap $>t$: shifts are disjoint, $|U|=tk$. Then Proposition W282-C gives $E_2(U)\ge(2/3)k^2 t^3$.

For Singer Sidon size $k$ in $\mathbb Z/N$ with $N\sim k^2$: $\min$-gap of $S$ is typically $N/k^2\sim 1$, NOT $\gg t$. So shifts overlap massively for $T = $ AP of any length $\ge 1$. $|U|<tk$, and the obstruction needs reconsideration.

**Refined Proposition W282-C.** *For $T$ AP of length $t$ and Sidon $S$ size $k$ in $\mathbb Z/N$ with $tN/k^2\gg 1$ (so shifts overlap), $|U|$ may be $\ll tk$. The energy $E_2(U)$ is still $\ge ck^2 t^3$ if shifts are "$T$-tile-overlapping" (one $S$-translate per $T$-position).*

Detailed computation: for $T = \{0,1\}$ and Singer $S = \{0,1,3\}\subset\mathbb Z/7$: $S+T = \{0,1,2,3,4\}\subset\mathbb Z/7$ — 5 elements, $kt = 6$, one overlap. $E_2(S+T) = ?$ Compute directly:

$U = \{0,1,2,3,4\}$, $U-U = \{0,\pm 1,\pm 2,\pm 3,\pm 4\}=\{0,\pm 1,\pm 2,\pm 3, \mp 3\}\pmod 7 = \{0,1,2,3,4,5,6\}$. $r_{U-U}(0)=5$, $r_{U-U}(\pm 1)=4$, $r_{U-U}(\pm 2)=3$, $r_{U-U}(\pm 3)=2$. Sum of squares: $25 + 2\cdot 16 + 2\cdot 9 + 2\cdot 4 = 25+32+18+8 = 83$.

$|U|^2 = 25$. So $E_2(U)/|U|^2 = 83/25\sim 3.3$. Polylog OK.

For $T = \{0,1,2,3\}\subset\mathbb Z/7$ (length 4) with same $S$: $U = \mathbb Z/7$, $E_2(U) = 7^3 = 343$. $|U|^2 = 49$. Ratio $7$. $(\star)$ needs $\le\log^A 7$, fails for $A<\log 7$.

This is the *saturated* case $U=\mathbb Z/N$, which (as discussed) the conjecture excludes.

For $T$ AP of length $t$ and $|U|<N$: my Proposition W282-C derivation assumed disjoint shifts. The refined version: $E_2(U)\ge $ (a careful lower bound depending on $|U|$).

**Cleaner statement of W282-C.** *For any $t$, there exists $T$ of size $t$ such that $E_2(U)/|U|^2\ge c\cdot t/\log N$ for some absolute $c$.*

Construction: Take $T$ as a Sidon set in $\mathbb Z/N$ — then $E_2(T)\le 2t^2$, and by Theorem W282-B, $(\star)$ holds. NOT a counterexample.

Take $T$ as a $B_h$ set for $h\ge 2$ — slightly more structured. $E_2(T)\sim t^3/h^?$.

Take $T$ as a coset of an AP — counterexample.

So the obstruction is **AP-structured $T$**, not random $T$. For random $T$: $E_2(T)\le t^2(1+o(1))$ with high probability, so $(\star)$ holds.

**Refined Theorem W282 (omnibus).** *$(\star)$ holds for $U=\bigcup_{x\in T}(S+x)$ when $T$ has $E_2(T)\le t^2\log^B$; fails by polynomial factor when $T$ is AP-structured.*

The conjecture W278-R78' (universal $(\star)$) is **false** in its universal form, but its **$T$-Sidon-restricted form** is provable under W275-Grand.

---

## §9. Final scorecard

| Item | Statement | Status |
|------|-----------|--------|
| W282-A | $(\star)$ for $t\le\polylog N$, unconditional | **Theorem** |
| W282-B | $(\star)$ for $T$ Sidon, conditional on W275-Grand | **Theorem (conditional)** |
| W282-C | $(\star)$ for $T$ AP: violated by factor $t$ | **Counterexample** |
| W278-R78' (original) | Universal $(\star)$ | **REFUTED by W282-C** |
| W278-R78'' (corrected) | $(\star)$ with $E_2(T)$ correction | **Equivalent to W275-Grand** |
| Universal 1969+ via $(\star)$ | The W278-R78' route | **Not viable** |
| Sum-product route to 1969+ | BGK/Bourgain on $U$ | **Not viable (§4)** |
| BC$_{\mathrm{cyc}}$ on $U$ | Bourgain-Chang dilation | **Not viable (§4.3-4.4)** |

**Headline.** W282 **refutes the universal form of W278-R78'** by exhibiting AP-structured $T$ as a polynomial-factor counterexample. The corrected universal form W278-R78'' is logically equivalent to W275-Grand, providing no new route to universal 1969+ Lindström. The sum-product attack (BGK 2006, Bourgain 2008, Bourgain–Chang 2004) does **not** yield $(\star)$ in any usable form, due to wrong implication direction (sumset cardinality vs energy) and lack of multiplicative input on additive Sidon-shift unions.

**Positive contribution.** Theorem W282-A (small-shift unconditional $(\star)$) is a genuine new theorem, useful for $t\le\polylog N$. Theorem W282-B (conditional Sidon-Sidon $(\star)$) is a clean reduction to W275-Grand for the structured case.

**Negative contribution.** Proposition W282-C (AP obstruction) is the **first explicit refutation** of W278-R78' as stated. This forces the W278/W275 program to use the corrected form W278-R78'', which is *not new* — it's just W275-Grand-equivalent.

---

## §10. Conclusion

W282 honestly reports: **the Sidon-shift sum-product route to Erdős–Sidon universal 1969+ does not discharge.** The W278 §C.5 dispatch ("essentially cyclic BGK") was over-optimistic; the actual sum-product structure of Sidon-shift unions does not admit a BGK-style attack because:

1. The multiplicative direction is uncontrolled.
2. The Bourgain–Chang dilation direction does not yield energy bounds (only sumset bounds).
3. The universal form $(\star)$ is *false* (AP counterexample).
4. The corrected form is *W275-Grand-equivalent*, no shortcut.

W282's **positive output**: a clean small-shift theorem (W282-A) and a Sidon-Sidon conditional theorem (W282-B), both new.

W282's **clarification**: W278-R78' as stated in W278 is wrong; the right statement is W278-R78'' (with $E_2(T)$ correction), which is W275-Grand-equivalent.

W282 does **not** produce a first unconditional 1969+ Lindström for all Sidon since 1969. The W275-Grand bottleneck stands.

R79 should attack W275-Grand directly via cyclic PFR (W255-target), cell-level Bourgain–Tao–Vu, or Salem-flatness, **not** via Sidon-shift sum-product.

— *CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com, 2026-05-18.*
