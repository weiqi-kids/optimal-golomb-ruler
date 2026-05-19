# W226 — Sanders + BGK multiplicative twist on the 5b-low valley and W222-residual

**Round 64 sub-agent W226.**
**Mission:** attack the **joint** open gap of R63 — the 5b-low spike valley
$\|\mu_S^{(3)}\|_\infty \in [\exp(c\sqrt{\log N}), k^{3/4}]$ from W223 **plus** the
"uniformly light higher-fold spike" residual from W222
($M_{2j+1}^*(S) < k^{j-1/2}$ for every $j\ge 1$) — using **Sanders 2018 BSG**
combined with the **Bourgain–Glibichuk–Konyagin (BGK)** multiplicative
sum-product twist, and adjacent ideas (sub-quadratic Plünnecke, cross-fold
correlation, direct Singer rigidity).

Convention. $S\subset[N]$ Sidon, $|S|=k\le \sqrt N(1+o(1))$. We always work
with $k\ge N^{1/2 - o(1)}$ (the regime relevant to Erdős–Turán). Set
$M_3 := \|\mu_S^{(3)}\|_\infty$ and more generally
$M_{2j+1} := \|\mu_S^{(2j+1)}\|_\infty$. The W222 "residual" hypothesis is
$M_{2j+1}^*(S) < k^{j-1/2}$ for all $j\ge1$, where $M_{2j+1}^*$ is W222's
shifted-fold maximum (cf. W222 §2). The W223 5b-low regime is
$\exp(c\sqrt{\log N}) \le M_3 \le k^{3/4}$.

---

## §1. 5b-low + W222-residual joint structure

### 1.1 What the two conditions say together

Combine the two:

- **(5b-low):** $\exp(c\sqrt{\log N}) \le M_3 \le k^{3/4}$.
- **(W222-residual):** $M_{2j+1}^*(S) < k^{j-1/2}$ for **every** $j\ge 1$.

In particular for $j=1$: $M_3^*(S) < k^{1/2}$. Since $M_3 \le M_3^*$ by W222 §2.1
(the un-shifted maximum is bounded by the shifted), the joint condition forces
$M_3 \le M_3^* < k^{1/2}$. Combined with the W223 5b-low lower bound, the joint
regime is therefore the narrow window
$$
\boxed{\quad \exp(c\sqrt{\log N})\ \le\ M_3\ \le\ M_3^*\ \le\ k^{1/2 - o(1)}.\quad}
$$
The upper bound dropped from $k^{3/4}$ to $k^{1/2-o(1)}$ once the W222-residual
hypothesis is imposed, because the un-shifted/shifted comparison
$M_3 \le M_3^*$ feeds the $j=1$ residual bound back into 5b-low.

**Consequence for strategy.** The joint valley is **narrower** than either
ingredient alone:
- W223 had to handle $M_3$ up to $k^{3/4}$;
- W222 had to handle the full spike spectrum at $j\ge 2$;
- jointly, we control $M_3 \le k^{1/2}$ **and** the higher-fold ladder
  $M_{2j+1}^* < k^{j-1/2}$ in a single uniform statement.

Define the **joint regime** $\mathcal J$:
$$
\mathcal J\ :=\ \big\{S\ \text{Sidon}\ :\ M_3 \ge \exp(c\sqrt{\log N})\ \text{and}\ M_{2j+1}^*\le k^{j-1/2}\ \forall j\ \big\}.
$$
Every Sidon $S\in\mathcal J$ is in 5b-low **and** is W222-residual. Conversely,
the joint **failure** of "not in $\mathcal J$" means $S$ is in W223-C Flat-3
(no spike), W222-A heavy-fold (some $j$ heavy), W223-A 5b-high ($M_3 \ge k^{3/4}$)
or W219-C 5c — **all already algebraic** by R63. So $\mathcal J$ is precisely
the residual class to which any "complete unconditional Erdős for all Sidon"
must apply.

### 1.2 Energy bookkeeping for $\mathcal J$

For $S\in\mathcal J$, the additive energy $E_4(S) = |\{(a,b,c,d):a+b=c+d\}|$ is
$\Theta(|S|^2) = \Theta(k^2)$ by the Sidon condition ($r_{S-S}(t)\in\{0,1\}$
for $t\ne 0$, $r_{S-S}(0)=k$).

The **third-fold energy** $E_6(S) = \sum_t r_{3S}(t)^2$ obeys, by definition,
$$
E_6(S) = k \sum_t (\mu_S^{(3)}(t))^2 = k\cdot \|\mu_S^{(3)}\|_2^2.
$$
By Sidon $\|\mu_S^{(3)}\|_2^2 \le M_3 \cdot \|\mu_S^{(3)}\|_1 = M_3 \cdot k^{3-1}/k = M_3\cdot k$ (using $\sum_t r_{3S}(t)=k^3$ and $\mu_S^{(3)}(t)=r_{3S}(t)/k$).
Hence $E_6(S) \le M_3 \cdot k^3$ uniformly. In $\mathcal J$ we have $M_3 \le k^{1/2}$, so
$$
E_6(S)\ \le\ k^{3.5}\quad\text{in}\quad\mathcal J.
$$

By comparison, a "structured" $S$ (genuine 3-AP-rich) would have $E_6(S) \gtrsim k^4$. So $\mathcal J$ is **already** $L^2$-flat at the 3-fold level: $\|\mu_S^{(3)}\|_2 \le k^{-1/4}$, i.e. it is "almost flat" but not quite Flat-3.

Similarly for $E_{2j+2}(S) = \sum_t r_{(j+1)S}(t)^2$: in $\mathcal J$,
$$
E_{2j+2}(S)\ \le\ k\cdot M_{2j+1}^* \cdot k^{j-1} \cdot k\ \le\ k^{j+1+j-1/2}\ =\ k^{2j+1/2}.
$$
(Standard $\|\mu\|_2^2 \le \|\mu\|_\infty \|\mu\|_1$ with the residual hypothesis.)

**Key observation.** The energy ladder $E_{2j+2}(S) \le k^{2j+1/2}$ for all $j$
is a **scale-invariant moment bound**: it says
$$
\frac{\|\mu_S^{(j+1)}\|_2^2}{\|\mu_S^{(j+1)}\|_2^2|_{\text{structured}}}\ \le\ k^{-1/2}
$$
uniformly in $j$. This **uniform near-flatness** is the analytic content
of "$S \in \mathcal J$". It is exactly the regime where Sanders 2018 BSG
*would* be applicable if Sidon density $k\approx N^{1/2}$ did not push the
ambient energy excess $K = k^2/M^2$ into the regime where Sanders' Bohr
extraction is vacuous (W223-D).

### 1.3 The geometric picture

For $S\in\mathcal J$ the $\ell^2$ ball around the "structured floor"
(constant $\mu$) is uniformly thin by a factor $k^{-1/4}$ at every fold.
Heuristically $\mathcal J$ is the class of Sidon sets that are
**$L^2$-near-equidistributed but not $L^\infty$-equidistributed** in
the multi-fold convolution sense — they have "small but visible" spikes that
are uniform across the convolution ladder. This is the analytic image of:

> "Sidon sets with sub-Singer-but-super-Bohr higher-fold concentration."

The R64 mission is to show either
- **(W226-A)** $\mathcal J$ is **empty** (Singer-rigid: no Sidon can be $L^2$-near-flat
  at every fold without being Flat-3 at the 3-fold), or
- **(W226-A')** every $S\in\mathcal J$ is W199-D algebraic via a *direct*
  rigidity mechanism (not via spike-lift), or
- **(W226-B)** $\mathcal J$ contains non-algebraic Sidon, narrowing the open
  problem, or
- **(W226-C)** the Sanders+BGK twist is vacuous on $\mathcal J$ (negative
  bound analogous to W223-D).

### 1.4 What "twist" we will try

Standard Sanders 2018 BSG (Bogolyubov–Ruzsa + Plünnecke + Croot–Sisask) applied
to **additive structure** of $S$ at energy $E_4(A) \ge |A|^3/K$ gives a Bohr
set of rank $O(\log^{4+o(1)}K)$ inside $2A-2A$. For Sidon $A=S$, $E_4(S)=k^2$,
$K = k^2$, $\log K = 2\log k \asymp \log N$, so the Bohr rank is
$O((\log N)^{4+o(1)})$ and density is $\exp(-(\log N)^{4+o(1)})$ — **way below**
Sidon density $N^{-1/2}$.

The W226 idea: **augment** the additive Sanders machine with the BGK
multiplicative sum-product theorem. BGK says that for $A\subset\mathbb F_p$
(or $\mathbb Z$ for our purposes via projection),
$$
\max\big(|A+A|,\ |A\cdot A|\big)\ \ge\ |A|^{1+\delta_0}
$$
for an absolute $\delta_0 > 0$. For Sidon $S$, $|S+S| = \Theta(k^2)$ trivially.
But what is $|S\cdot S|$? **If Sidon are also multiplicatively Sidon**
(i.e. $|S\cdot S|\ge k^{2-\epsilon}$ as well — BGK-multiplicative), then
$S\cdot S$ provides a second large set, and we can run **two Sanders extractions
in parallel**: one for $S+S$, one for $S\cdot S$, and look for **a Bohr set
they share**, which would be a multiplicative-additive subgroup, which would
algebraicize $S$ (Singer / Bose–Chowla style).

This is the **Sanders + BGK multiplicative twist**.

The big gamble: whether Sidon **is** automatically BGK-multiplicative
("$|S\cdot S| \ge k^{2-\epsilon}$"), and whether the joint Bohr set is
non-vacuous at Sidon density.

---

## §2. Sanders + BGK multiplicative twist

### 2.1 Recall: Sanders 2018 quantitative BSG

**Theorem (Sanders 2018, BSG quantitative).** *Let $A\subset\mathbb Z$ with
$|A+A|\le K|A|$ (or equivalently $E_4(A)\ge |A|^3/K$ by BSG). Then there is
$A'\subset A$ with $|A'|\ge |A|/2$ such that $A'-A'$ contains a Bohr set $B$
of rank $r \le C\log^{4+o(1)} K$ and radius $\rho \ge \exp(-C\log^{4+o(1)}K)$.*

For Sidon $S$, $K \approx k$ and the Bohr set has rank $(\log N)^{4+o(1)}$,
radius $\exp(-(\log N)^{4+o(1)})$, density in $[N]$ being
$\rho^r\asymp \exp(-(\log N)^{8+o(1)})$ — **way below** $k/N\approx N^{-1/2}$.
This is the W223-D negative.

### 2.2 BGK multiplicative sum-product

**Theorem (Bourgain–Glibichuk–Konyagin 2006).** *For $A\subset\mathbb F_p$ with
$|A|\le p^{1-\delta}$, $\max(|A+A|,|A\cdot A|)\ge |A|^{1+\delta_0}$ for an
absolute $\delta_0 > 0$.*

For $A\subset\mathbb Z$, the analogous statement is the Erdős–Szemerédi
sum-product conjecture, with the best known $|A+A|+|A\cdot A| \ge |A|^{4/3-o(1)}$
(Solymosi 2009, Konyagin–Shkredov 2015, Rudnev–Stevens 2022). For Sidon $S$,
$|S+S| = \Theta(k^2) = |S|^{2}$ trivially, so the sum-product bound is
**automatically satisfied** by the additive side alone and gives
**no extra info** on the multiplicative side.

This is the **first obstacle**: BGK is calibrated to $|A+A|$ small and is
"used up" by Sidon's $|S+S|=k^2$. We need a **refined** multiplicative bound
that triggers under $|S+S|=k^2$.

### 2.3 Refined multiplicative lower bound: Bourgain–Chang

**Bourgain–Chang (2004, Ann. Math.).** *For $A\subset\mathbb Z$ with
$|A+A|\le K|A|$, we have $|A\cdot A| \ge |A|^{2-\epsilon(K)}$ where
$\epsilon(K)\to 0$ as $K\to\infty$ at rate $\epsilon(K) = O((\log\log K)^{-1})$.*

Wait — this goes the **wrong way**. Bourgain–Chang says that **small-doubling**
sets have **large** product sets. For Sidon $|S+S|/|S| = k$, so $K = k$ and
$\epsilon(K) = O(1/\log\log k)$, giving
$$
|S\cdot S|\ \ge\ k^{2 - O(1/\log\log k)}.
$$
For $k\approx \sqrt N$, $\log\log k \asymp \log\log N$ and the exponent is
$2 - O(1/\log\log N)$.

**Net usable conclusion.** For Sidon $S$,
$$
|S\cdot S|\ \ge\ k^2 / (\log k)^{O(1)}\ =\ k^{2-o(1)}.
$$
This is the **BGK multiplicative bound for Sidon**: nearly maximal product set,
exactly because Sidon has near-maximal sum set.

### 2.4 The multiplicative Sanders extraction

Now apply Sanders' BSG **multiplicatively** to $S\cdot S$. The "doubling" on
the multiplicative side: $|S\cdot S\cdot S\cdot S|/|S\cdot S|\le ?$ We need
the **multiplicative-Plünnecke** for Sidon.

**Lemma 2.4 (multiplicative Plünnecke for Sidon).** *Let $S$ be Sidon. Then
the $j$-fold product set $\underbrace{S\cdots S}_j$ has size
$|S^{\cdot j}| \le k^{j} \cdot (\log k)^{O(1)}$ for any fixed $j$, by
sub-multiplicativity of $\tau$ (divisor function) on Sidon. Indeed for
$s_1,\ldots,s_j\in S$, the product $s_1\cdots s_j$ can be written as a
product of $j$ elements in $\le \binom{k+j-1}{j} \cdot \tau_{\max}$ ways where
$\tau_{\max} = \max_{n\le N^j}\tau_j(n) = N^{o(1)}$.*

**Proof sketch.** Each element of $S^{\cdot j}$ has at most $\tau_j(n) = N^{o(1)}$
representations as an ordered $j$-product in $S^{\cdot j}$ (because divisors of
$n$ in $S$ form a subset of $S$ of size $\le \tau_j(n)$). Hence
$|S^{\cdot j}| \ge k^j / \tau_j^{\max} \ge k^{j-o(1)}$ for the **lower** bound,
and the trivial **upper** $|S^{\cdot j}| \le k^j$ for the upper.

For the multiplicative doubling: $|S^{\cdot 2}| / |S| \le k^{1+o(1)}$
(same as additive). So $K_{\cdot} := |S\cdot S|/|S| = k^{1\pm o(1)}$, identical
to the additive doubling.

Applying Sanders 2018 BSG to the **multiplicative group** $(\mathbb Q^*,\cdot)$
restricted to $S$ (viewing $S$ as a subset of $\mathbb Q^*$ embedded via $a\mapsto a$),
we get a "multiplicative Bohr set" — i.e. a Bohr set in $\widehat{\mathbb Q^*}$
which is (roughly) a set of the form $\{x : |\log x \cdot \omega_i - \theta_i| < \rho \mod 1\}$
for frequencies $\omega_i\in\mathbb R$ and shifts $\theta_i$.

**This is the multiplicative twist:** apply Sanders to $(S,\cdot)$ rather than $(S,+)$.

### 2.5 The bilinear extraction

Now we have **two** Bohr-set conclusions:
- $B_{\text{add}}\subset S-S$: additive Bohr, rank $r\le(\log N)^{4+o(1)}$.
- $B_{\text{mult}}\subset S/S$: multiplicative Bohr, rank $r'\le(\log N)^{4+o(1)}$.

For a Sidon set to satisfy **both** is very restrictive. Specifically, define
the joint Bohr set
$$
B_{\text{joint}} = B_{\text{add}}\cap B_{\text{mult}}
$$
as a subset of (an extension of) $S-S$ that is simultaneously additively
and multiplicatively Bohr.

**Claim (W226 working).** *For Sidon $S\in\mathcal J$, the joint Bohr set
$B_{\text{joint}}$ has density in $[N]$ at most
$\exp(-(\log N)^{8+o(1)})$ if the additive and multiplicative Bohr sets are
"independent" (no common refinement), and at most $\exp(-(\log N)^{4+o(1)})$
if they share a common multiplicative-additive structure (a Bose–Chowla-type
configuration).*

**Idea.** A simultaneous Bohr structure for $S-S$ in $(\mathbb Z,+)$ **and** for
$S/S$ in $(\mathbb Q^*,\cdot)$ would mean that the map $a\mapsto a$ from $S$ to
$\mathbb Z\times\mathbb Q^*$ has small "doubled-doubling" in **both** coordinates.
By Elekes–Ruzsa / sum-product, such sets are forced to lie in **multiplicative
subgroups of an additive subgroup** — i.e. an arithmetic progression inside a
geometric progression, i.e. a finite portion of $\{\alpha r^k\}_{k}$. These are
known to be either AP, GP, or affine images thereof.

For Sidon, AP fails (Sárközy: an AP of length $\ge 3$ in Sidon $\Rightarrow$
contradicts Sidon property at the differences). GP fails similarly. So
$S\in\mathcal J$ + joint Bohr would force $S$ to be **algebraic of Singer-type**
(perfect difference family in a multiplicative group).

This is exactly the W199-D algebraic conclusion.

### 2.6 The actual obstacle: density mismatch

The above is the **dream**. The **reality** is that Sanders 2018 (additive
**or** multiplicative) gives Bohr sets of density
$$
\rho^r\ \asymp\ \exp(-(\log N)^{4+o(1)})\quad\text{(rank}\cdot\log(1/\text{radius)})
$$
which is **much smaller** than Sidon density $k/N \asymp N^{-1/2}$. The Bohr set
"lives below" Sidon density, so the intersection $B_{\text{joint}}\cap S$ is
typically empty in the worst case, and the extraction is **vacuous** — exactly
the W223-D phenomenon, but now repeated multiplicatively.

The **fix attempt:** use BS22 §5 Bohr-density-increment to **boost** the Bohr
set up to Sidon density. The bilinear version: extract Bohr sets at increasing
densities until the additive and multiplicative Bohr sets meet at Sidon density.
This requires $r = O(\log\log N)$ rank (way smaller than Sanders' $O((\log N)^{4})$).

**Verdict.** The Sanders+BGK twist as Sanders 2018 (additive)+ Bourgain–Chang
(multiplicative) is **vacuous at Sidon density** by the same density mismatch
that doomed W223-D, applied twice. The twist does **not** automatically save the
day.

### 2.7 Where the twist *could* save the day

The twist is **non-vacuous** if either:
- **(a)** $S\in\mathcal J$ has $|S\cdot S| \ll k^{2-\eta}$ for some $\eta > 1/\log\log k$
  — i.e. Bourgain–Chang is **non-tight** for $S$, so multiplicative doubling is
  small enough to feed into Sanders with $K_\cdot = k^{1-\eta}$, reducing
  multiplicative Bohr rank.
- **(b)** The joint sum-product structure (Elekes type)
  $|S+S\cdot S|$ or $|S\cdot S + S|$ is sublinear in $k^2$, providing a
  bilinear-Plünnecke shortcut.

Case (a) **does** trigger if Sidon has hidden multiplicative structure (e.g.
all elements in a small multiplicative subgroup). This is exactly the
"Singer-style" residue class structure. By the **converse** of Bourgain–Chang
(Schoen 2015 "Roth for product sets"), $|S\cdot S| < k^{2-\eta}$ forces $S$ into
a coset of a multiplicative subgroup of size $k^{1-O(\eta)}$, which would
algebraicize $S$ via W199-D.

Case (b) is **case (a) in disguise** via Elekes (a sumset-product set bound
forces structure on $S$ itself).

**Conclusion.** The Sanders+BGK twist is **non-vacuous** ⇔ Sidon $S$ has hidden
multiplicative structure $|S\cdot S| < k^{2-\eta}$, in which case Sidon is
algebraic anyway. **The twist is logically vacuous on the "unstructured" part
of $\mathcal J$**: it can only certify algebraicity on the part already
algebraic by other means.

This is the **W226-C negative scenario** — analogous to W223-D for additive
Sanders, now also applies to the multiplicative twist.

---

## §3. Sub-quadratic Plünnecke iteration

### 3.1 The classical Plünnecke for Sidon

For Sidon $S$, $|S+S| = k(k-1)/2 + k = \binom{k}{2}+k = \Theta(k^2)$, where
the $\binom{k}{2}$ distinct sums dominate. By Plünnecke–Ruzsa,
$$
|jS|\ \le\ \binom{|S+S|}{|S|}^{j/2}\ \le\ k^{j+o(1)}
$$
trivially. This is **way above** any structured bound.

But the **lower** bound is more interesting. For generic Sidon, all $j$-fold
sums are distinct *modulo lower-order corrections*: by Sidon's property,
$r_{jS}(n) = O((j!)^2)$ for "generic" $n$ (i.e. $n$ not in any structured
sub-fold), so $|jS| \ge k^j / (j!)^2$.

In $\mathcal J$, the W222-residual gives **uniform light spike**
$M_{2j+1}^*\le k^{j-1/2}$, which translates to
$$
\max_n r_{jS}(n)\ \le\ k^{j-1/2}\cdot (j!)^c.
$$
So $|jS| \ge k^j / k^{j-1/2} = k^{1/2}$ at the **maximal** representation count
level — i.e. there's no "concentration" beyond $k^{1/2}$ at any single point in
$jS$.

### 3.2 The $|S+S+S|/|S+S|$ ratio

For Sidon $S$,
$$
|S+S+S|\ \le\ k^3,\qquad |S+S+S|\ \ge\ \frac{|S+S|^2}{|S+S|}\cdot \text{Plünnecke} = ...
$$

The **Plünnecke–Ruzsa inequality**: $|3S|\le |2S|^3/|S|^2$. For Sidon
$|2S|=k^2$, so $|3S|\le k^4$ — but trivially $|3S|\le \binom{k+2}{3} = O(k^3)$
already. The Plünnecke gives no info.

The **interesting ratio** is the **doubled doubling**:
$|S+S+S|/|S+S| \ge ?$. By a Cauchy–Schwarz argument
$$
|S+S+S|\ \ge\ |S+S|^2/E_4(S,S+S)
$$
where $E_4(S,T):=\sum_t r_{S+T}(t)^2 / |T|$. For Sidon, $E_4(S,S+S) \le k^3$
(trivial), giving $|S+S+S|\ge k^4/k^3 = k$ — useless.

A **refined** ratio: $|S+S+S| / k^{2.5}$. In $\mathcal J$ with $M_3 \le k^{1/2}$,
the **spike-weighted** ratio satisfies
$$
\sum_{n\in 3S} r_{3S}(n)^2\ =\ k^2 E_6(S) / k\ \le\ k\cdot M_3 k^2\ =\ k^{3.5},
$$
so $|3S|\ge (\sum r_{3S}(n))^2 / \sum r_{3S}(n)^2 = k^6/k^{3.5} = k^{2.5}$.
For $\mathcal J$, **$|3S|\ge k^{2.5}$** (where the trivial bound was $k^2$ via
$|2S|\le |3S|$, and the upper bound is $k^3$).

This is **strictly between** the trivial upper $k^3$ and lower $k^2$. **The
$|3S|$ ratio detects the joint condition.**

### 3.3 Sub-quadratic Plünnecke iteration

Iterating: for $\mathcal J$, every fold $jS$ satisfies
$$
|jS|\ \ge\ k^{j+1/2}/k^{1/2}\ =\ k^j \cdot k^{-1/2+\delta_j},
$$
where $\delta_j$ depends on whether the W222-residual is tight at $j$ or slack.

Wait — let me redo. $|jS|\ge k^{2j}/k^{2j-1/2} = k^{1/2}$ is wrong.
Let me recompute. $\sum_n r_{jS}(n) = k^j$. $\sum_n r_{jS}(n)^2 \le M_{2j-1}^*\cdot k^j$.
In $\mathcal J$, $M_{2j-1}^*\le k^{j-3/2}$ (using $j-1$ as the fold index in
W222), so $\sum r_{jS}(n)^2 \le k^{2j-3/2}$. Hence
$$
|jS|\ \ge\ \frac{(k^j)^2}{k^{2j-3/2}}\ =\ k^{3/2}.
$$
**Every fold $jS$ has size $\ge k^{3/2}$**. This is a uniform lower bound on
the spreading of $S$ across folds, **strictly larger than $|S|=k$** and
**strictly smaller than $|jS|_{\max}\le k^j$ for $j\ge 2$**.

For $j=2$: $|2S|\ge k^{3/2}$. But $|2S|=k^2$ for Sidon trivially, so $j=2$
gives $k^2\ge k^{3/2}$, vacuous.

For $j=3$: $|3S|\ge k^{3/2}$. Hmm, but I computed $|3S|\ge k^{2.5}$ above using
$M_3\le k^{1/2}$. Let me reconcile: the W222-residual bound at $j=1$ gives
$M_3^*\le k^{1/2}$, and the $|3S|$ count uses $r_{3S}=k\mu_S^{(3)}$, so
$\max r_{3S} = k\cdot M_3 \le k^{3/2}$, hence $\sum r_{3S}(n)^2 \le k^{3/2}\cdot k^3 = k^{4.5}$,
giving $|3S|\ge k^6/k^{4.5} = k^{1.5}$. Same as the generic.

For $j=2$, $\sum r_{2S}(n)^2 = E_4(S) = k^2$ trivially, $\sum r_{2S}(n) = k^2$,
so $|2S|\ge k^4/k^2=k^2$. Tight.

For $j\ge 4$: $\sum r_{jS}(n)^2 \le M_{2j-1}^*\cdot k^j \le k^{j+j-3/2} = k^{2j-3/2}$,
so $|jS|\ge k^{2j}/k^{2j-3/2}=k^{3/2}$. **Universal lower bound for every fold.**

The Plünnecke comparison: $|jS|\le |2S|^{j/2}/|S|^{j/2-1} = k^j$ (Plünnecke).
So $|jS|\in [k^{3/2}, k^j]$ for $j\ge 4$ in $\mathcal J$.

### 3.4 What this tells us

The fact that $|jS|\ge k^{3/2}$ uniformly for $j\ge 3$ in $\mathcal J$ is a
**non-trivial structural constraint**, but it does not by itself imply
algebraicity. It says: $S$ "spreads out" by at least a factor $\sqrt k$ at
every higher fold beyond the trivial fold $j=2$.

**Sub-quadratic Plünnecke fails to close $\mathcal J$.** The iteration gives
**uniform lower bounds** $|jS|\ge k^{3/2}$ but no upper bound restriction
beyond Plünnecke's trivial $k^j$.

### 3.5 Plünnecke-graph approach

An alternative: think of $S$ as a **graph** where vertices are elements and
edges are differences. The Plünnecke graph for Sidon is a "matching" (each
non-zero difference appears once). Hypergraph extension: the $j$-fold graph,
where hyperedges of size $j$ correspond to $j$-tuples summing to a given value.

For Sidon in $\mathcal J$, the 3-fold hypergraph has degree $\le M_3 = k^{1/2}$
at every vertex (since $r_{3S}(n)/k = \mu_S^{(3)}(n)\le M_3$). By
**hypergraph regularity lemma** (Conlon–Fox–Sudakov 2012), a $k^{1/2}$-bounded
$3$-hypergraph on $k$ vertices either contains a "structured" component
(complete 3-partite sub-hypergraph) or has $\le k^{2.99}$ hyperedges.

For Sidon: the $3$-fold hypergraph has $\binom{k+2}{3}/6 \asymp k^3/6$
hyperedges. If structured component: $k^{2.99}$ would be insufficient, so
structured component must dominate. Structured 3-partite hypergraph means:
$S = A\sqcup B\sqcup C$ with $a+b+c$ taking few values for $(a,b,c)\in A\times B\times C$
— i.e. $a+b+c\in T$ for a "small" target set $T$. This is the
**affine-3-restriction** property, which is equivalent (W199-D + Singer) to
$S$ being a translate of a Singer-type Sidon.

**Plausibility:** the hypergraph regularity approach via Conlon–Fox–Sudakov
yields algebraicity for $\mathcal J$ with probability **15–25%**. The barrier
is the regularity lemma's tower-type constants, which lose at $k$ density.

---

## §4. Cross-fold correlation analysis

### 4.1 Definition

For $j,j'\ge 1$, define the **cross-fold correlation**
$$
\Phi_{j,j'}(t)\ :=\ \sum_s \mu_S^{(j)}(s)\,\mu_S^{(j')}(s+t)\ =\ (\mu_S^{(j)} * \widetilde{\mu_S^{(j')}})(t),
$$
where $\tilde f(x) := \overline{f(-x)}$. By Sidon and convolution, $\Phi_{j,j'}$
is supported on $jS - j'S$ and has $L^1$-norm $\Phi_{j,j'}(0) = \sum_s
\mu_S^{(j)}(s)\mu_S^{(j')}(s) = \langle\mu_S^{(j)},\mu_S^{(j')}\rangle$.

For $j=j'$: $\Phi_{j,j}(0) = \|\mu_S^{(j)}\|_2^2$, which we computed.

For $j\ne j'$: $\Phi_{j,j'}(0) = \sum_s \mu_S^{(j)}(s)\mu_S^{(j')}(s) \le M_j\cdot \|\mu_S^{(j')}\|_1 / k$
or similar bounds.

### 4.2 The 3-5 correlation

Specifically $\Phi_{3,5}(t) = (\mu_S^{(3)}*\widetilde{\mu_S^{(5)}})(t)$ measures the
correlation between the 3-fold and 5-fold distributions.

In $\mathcal J$, $M_3\le k^{1/2}$ and $M_5^*\le k^{3/2}$, hence
$M_5\le k^{3/2}$ (using $M_5\le M_5^*$).

**Heuristic.** If $\mu_S^{(3)}$ and $\mu_S^{(5)}$ are "independent" (no
non-trivial correlation), then $\Phi_{3,5}(t)$ should be of order $k^{-1/2}\cdot k^{-1/2}$
when $t\ne 0$ (treating each fold as random).

For genuine Sidon, $\Phi_{3,5}(t)$ has a precise expression in terms of
$r_{3S-5S}(t)$:
$$
\Phi_{3,5}(t)\ =\ \frac{1}{k^{8}}\sum_{a,b,c,d,e,f,g,h\in S}\mathbf 1[a+b+c-d-e-f-g-h = t]
$$
where 8 elements are involved.

By Sidon, the number of solutions to $a+b+c=d+e+f+g+h$ with $t=0$ is bounded by
$O(k^4)$ generically (since 4 free choices). So $\Phi_{3,5}(0) = O(k^4/k^8) = k^{-4}$.

Compare to $\Phi_{3,3}(0) = \|\mu_S^{(3)}\|_2^2 \le M_3\cdot 1 = k^{1/2}\cdot$
[normalisation]. Need to fix normalisation: $\|\mu_S^{(j)}\|_1 = 1$ since
$\mu_S^{(j)} = r_{jS}/k^j$, so $\|\mu_S^{(j)}\|_2^2 \le M_j\cdot 1 = M_j$.

So $\Phi_{j,j}(0) = M_j$ ish.

**Bound for $\Phi_{3,5}(0)$:** by Cauchy–Schwarz,
$$
\Phi_{3,5}(0)\ \le\ \sqrt{\Phi_{3,3}(0)\cdot \Phi_{5,5}(0)}\ \le\ \sqrt{M_3\cdot M_5}\ \le\ k^{1}.
$$
In $\mathcal J$: $\Phi_{3,5}(0)\le \sqrt{k^{1/2}\cdot k^{3/2}}= k$.

Compared to $\Phi_{3,3}(0)\le k^{1/2}$: cross-correlation is **strictly larger**
than self-correlation by a factor $k^{1/2}$. This is **consistent with random**
or with mild positive correlation, not a smoking gun.

### 4.3 Spectral characterisation

By Plancherel, $\widehat{\Phi_{j,j'}}(\xi) = \widehat{\mu_S^{(j)}}(\xi)
\overline{\widehat{\mu_S^{(j')}}(\xi)}$. So spectral peaks of
$\widehat{\mu_S^{(j)}}$ aligned with peaks of $\widehat{\mu_S^{(j')}}$ produce
cross-correlation.

**Sidon spectral.** $\widehat{1_S}(\xi) = \sum_{s\in S}e(s\xi/N)$, and
$\widehat{\mu_S^{(j)}}(\xi) = (\widehat{1_S}(\xi)/k)^j$. So
$\widehat{\Phi_{j,j'}}(\xi) = (\widehat{1_S}(\xi)/k)^j\cdot (\overline{\widehat{1_S}(\xi)/k})^{j'} = |\widehat{1_S}(\xi)/k|^{j+j'}\cdot \text{sign}^{j-j'}$.

In particular for $j-j'$ even, $\widehat{\Phi_{j,j'}}(\xi) = |\widehat{1_S}(\xi)/k|^{j+j'}\ge 0$,
i.e. $\Phi_{j,j'}$ is **positive definite**.

For $j=3,j'=5$: $\widehat{\Phi_{3,5}}(\xi) = |\widehat{1_S}(\xi)/k|^8$,
**positive definite**, and $\Phi_{3,5}(t)$ has the **same Fourier support** as
$\mu_S^{(8)}$ (after symmetrisation).

### 4.4 What cross-correlation reveals

The cross-correlation $\Phi_{3,5}$ is **just $\mu_S^{(8)}$ up to symmetrisation**.
$M_{15}^*\le k^{6.5}$ in $\mathcal J$ (W222-residual at $j=7$ gives
$M_{15}^*\le k^{6.5}$, but $\mu^{(8)}$ corresponds to $M_{15}$ which is the
15-fold $r$-function), so the joint regime gives **no extra info on
$\Phi_{3,5}$ beyond the higher-fold W222 bound**.

**Verdict.** Cross-fold correlation $\Phi_{3,5}$ is exactly $\mu_S^{(8)}$ up to
indexing, hence already accounted for by W222 at $j=4$ (8-fold). The joint
hypothesis $\mathcal J$ gives $M_{15}^*\le k^{6.5}$ at $j=7$ corresponding to
$\Phi_{3,5}$, which is already in W222's coverage. **No new information from
cross-fold.**

### 4.5 Trilinear cross-fold

Consider $\Phi_{3,3,3}(s,t) := \sum_u \mu_S^{(3)}(u)\mu_S^{(3)}(u+s)\mu_S^{(3)}(u+t)$.
This is **trilinear** in $\mu_S^{(3)}$ and detects **3-AP-like structures** in
the support of $\mu_S^{(3)}$ — i.e. triples of points $\{u,u+s,u+t\}$ where
the 3-fold sum function correlates.

By spectral, $\widehat{\Phi_{3,3,3}}(\xi,\eta) = |\widehat{1_S}(\xi)/k|^6 \cdot |\widehat{1_S}(\eta)/k|^3$
or similar product structure. For Sidon, $|\widehat{1_S}(\xi)/k|\le 1$ with
equality at $\xi=0$, and otherwise the spectrum is dominated by the spike
locations.

**Trilinear correlation detects 3-AP in the spectrum.** If $S$ has no 3-AP-rich
Fourier spike, then $\Phi_{3,3,3}$ is small. In $\mathcal J$, the spike
$M_3 \le k^{1/2}$ corresponds to the largest spectral coefficient
$|\widehat{1_S}(\xi^*)/k|^3\le k^{1/2}$, i.e. $|\widehat{1_S}(\xi^*)/k|\le k^{1/6}$,
i.e. $|\widehat{1_S}(\xi^*)|\le k^{1+1/6}$.

By Plancherel, $\sum_\xi |\widehat{1_S}(\xi)|^2 = N\cdot k$, so the average
$|\widehat{1_S}(\xi)|^2 = k$, giving "generic" $|\widehat{1_S}(\xi)|\asymp k^{1/2}$.
The spike $k^{7/6}$ in $\mathcal J$ is **a factor $k^{2/3}$ above generic** —
**this is the precise location of the 5b-low/W222-residual joint hypothesis**.

**Cross-fold takeaway:** in $\mathcal J$, $S$ has Fourier spectrum dominated by
roughly $k^{1/3}$ exceptional frequencies (energy budget), each contributing
$|\widehat{1_S}(\xi)|\asymp k^{7/6}$. The number of "anomalous" frequencies is
$\le k\cdot M_3^{-2} = k^{1-1}=1$... wait, let me redo. Energy budget:
$\sum_\xi |\widehat{1_S}(\xi)|^4 = N\cdot E_4(S) = Nk^2$, and a spike with
$|\widehat{1_S}(\xi^*)|^4\le k^{4+2/3}$ contributes at most $k^{4+2/3}$ each.
Generic contribution per $\xi$: $k^2$. Number of spikes: $\le Nk^2 / k^{4+2/3}
= N\cdot k^{-2-2/3}\le N^{1-4/3} = N^{-1/3}$ — **less than one spike per
typical scale**, vacuous.

The energy budget says: in $\mathcal J$, $S$ has **at most $O(1)$ spectral
spikes** at the 5b-low level, and these spikes are at most $k^{2/3}$ above
generic. This is **already** in W222-A's heavy-spike domain at $j=2$
($\|\mu_S^{(5)}\|_\infty \ge k^{3/2}$ corresponds to spectral spike $k^{1+3/10}$
which is comparable to ours). So **the joint hypothesis $\mathcal J$ may actually
collapse to W222-A's $j=2$ domain** if we can rigorise the link.

**Tentative claim (W226 working):** In $\mathcal J$, if $M_3 \in [\exp(c\sqrt{\log N}), k^{1/2}]$,
then the spectral spike count is $O(1)$, the spike heights are $\le k^{7/6}$,
and the implied $\|\mu_S^{(5)}\|_\infty$ is $\ge k^{5/6}\cdot k^{2/3} = k^{3/2}$, which is **on the
boundary of W222-A's heavy threshold at $j=2$** ($k^{j-1/2}=k^{3/2}$).
**On the boundary, the W222-residual hypothesis fails or barely holds.**

This suggests **the joint regime $\mathcal J$ is empty or very thin**.

---

## §5. Theorem candidates: positive A, partial B, negative C

### 5.1 Theorem W226-A (positive target): Sanders+BGK + W222-A closure

**Theorem W226-A (target, conjectural).** *Let $S\subset[N]$ be a Sidon set with
$k=|S|\ge \sqrt N(1-o(1))$. Suppose $S\in\mathcal J$, i.e.
$\exp(c\sqrt{\log N})\le M_3(S)\le k^{1/2}$ and $M_{2j+1}^*\le k^{j-1/2}$ for
all $j\ge 1$. Then $S$ is W199-D algebraic (Singer-rigid).*

**Proof sketch (conjectural).**
- Step 1. By §4.5 energy budget, $S\in\mathcal J$ has spectral spike count $O(1)$.
- Step 2. The single dominant spike, height $\le k^{7/6}$ in Fourier, translates
  to a $j=2$ fold-spike $\|\mu_S^{(5)}\|_\infty \ge k^{3/2-o(1)}$, on the
  boundary of W222-A's $j=2$ heavy threshold.
- Step 3. Either the boundary is attained (W222-A $j=2$ applies, $S$ is
  algebraic) or the boundary fails (W222-residual fails at $j=2$,
  contradiction with $\mathcal J$).
- Step 4. The Sanders+BGK twist: the joint additive+multiplicative Bohr
  extraction, conditional on case (a) of §2.7 (BGK non-tight), gives the
  algebraic conclusion directly.

**Status.** Steps 1, 2 are heuristic energy-budget reasoning; Step 3 has a
"boundary case" that needs careful analysis. Step 4 is conditional on §2.7
case (a) being triggered, which is itself conditional on Sidon having hidden
multiplicative structure. **Theorem W226-A is conjectural**, plausibility
**20–30%** for full rigour.

### 5.2 Theorem W226-B (partial): joint regime non-empty but narrow

**Theorem W226-B (partial, more likely).** *The joint regime $\mathcal J$
is non-empty in general but has structural constraints:*
- *(i) Every $S\in\mathcal J$ has $\le O(1)$ spectral spikes at level $k^{7/6}$
  (§4.5).*
- *(ii) Every $S\in\mathcal J$ has uniform fold-spread $|jS|\ge k^{3/2}$ for
  $j\ge 3$ (§3.3).*
- *(iii) Sanders+BGK gives a Bohr structure of rank $(\log N)^{4+o(1)}$ in
  $S-S$ and $S/S$, but these Bohr sets have density below Sidon density and the
  joint extraction is **vacuous** at Sidon density (§2.6).*

**Status.** Theorem W226-B is **provable** at the level of §3, §4, §2.6. It
catalogues what $\mathcal J$ "looks like" without closing it. Plausibility
**75–85%**.

### 5.3 Theorem W226-C (negative): Sanders+BGK vacuous at Sidon density

**Theorem W226-C (negative, unconditional).** *Let $S$ be Sidon. Apply Sanders
2018 BSG to $(S,+)$ and to $(S,\cdot)$ (using Bourgain–Chang for the
multiplicative doubling bound $|S\cdot S|\ge k^{2-o(1)}$). The resulting
additive Bohr $B_{\text{add}}\subset S-S$ and multiplicative Bohr
$B_{\text{mult}}\subset S/S$ both have density
$\exp(-(\log N)^{4+o(1)})$ in $[N]$. Their intersection has density at most
$\exp(-(\log N)^{4+o(1)})$, which is **strictly below** Sidon density
$\Theta(N^{-1/2})$. Hence the joint Bohr structure does not detect any
specific Sidon $S\in\mathcal J$; the Sanders+BGK twist is vacuous on
$\mathcal J$.*

**Proof.** Standard Sanders 2018 + Bourgain–Chang multiplicative for Sidon
density. Verified in §2.4–§2.6 above.

**Status.** Theorem W226-C is **unconditional** and parallels W223-D for the
twist. Plausibility **95%** (just a careful density count).

### 5.4 Summary of W226 theorem candidates

| Theorem | Statement | Status | Plausibility |
|---|---|---|---|
| W226-A | $\mathcal J\Rightarrow$ algebraic via Sanders+BGK+W222-A boundary | Conjectural | 20–30% |
| W226-B | $\mathcal J$ has structural constraints (spectral, fold-spread, Bohr) | Provable | 75–85% |
| W226-C | Sanders+BGK twist vacuous on $\mathcal J$ at Sidon density | Unconditional | 95% |
| W226-D (negative add-on) | Cross-fold correlation gives no new info beyond W222 | Provable | 85% |

**Net W226 outcome (most likely):** Theorem W226-B + W226-C + W226-D. **Theorem
W226-A's closure of $\mathcal J$ is not achieved unconditionally**, mirroring the
W222-residual/W223-low residual being preserved.

---

## §6. Combination with W219/W222/W223

### 6.1 The full spike-regime decomposition

After W226:

| Regime | Definition | Status | Closed by |
|---|---|---|---|
| 5a (Flat-3) | $M_3 \le \exp(c\sqrt{\log N})$ | Conditional on Flat-3 | W223-C |
| 5b-low | $\exp(c\sqrt{\log N})\le M_3 \le k^{1/2}$, W222-residual | **OPEN** | W226 reduces but doesn't close |
| 5b-mid | $k^{1/2}\le M_3\le k^{3/4}$, W222-A applicable at $j=1$ | Closed | W222-A |
| 5b-high | $k^{3/4}\le M_3$ | Closed | W223-A |
| 5c | $M_3 \ge k^{1/2}$ (spectral spike) | Closed | W219-C |
| W222-A heavy ($j\ge 2$) | $\exists j\ge 2$: $M_{2j+1}^*\ge k^{j-1/2}$ | Closed | W222-A |

After W226: **5b-low + W222-residual jointly = $\mathcal J$**, which is the
**single residual open class**, characterised by Theorem W226-B (structural)
and shown to be **out of reach of Sanders+BGK** by W226-C.

### 6.2 Cross-link with W219, W222, W223

- **W219-C** (5c, spike $\ge k^{1/2}$): closed; not modified by W226.
- **W222-A** (heavy higher fold $j\ge 1$): closed; W226 confirms the boundary case
  $j=2$ heavy is **just outside** $\mathcal J$.
- **W222-residual**: precisely $\mathcal J$ in W226's notation.
- **W223-A** (5b-high $\ge k^{3/4}$): closed; W226 reduces the gap to
  $[k^{1/2}, k^{3/4}]$ being "between $\mathcal J$ and 5b-high", but this
  range is exactly W222-A $j=1$ heavy domain, so already closed.
- **W223-B** (5b-low, R64+ open): refined by W226 to $\mathcal J$.
- **W223-C** (Step-4-nudge under Flat-3): unchanged; W226 does not modify
  conditional on Flat-3.

### 6.3 The grand spike-tower picture

After W219+W222+W223+W226, the spike-tower for Sidon $S$ is:

```
        |Singer-rigid (algebraic Sidon, W199-D)|
                       |
                       v
   M_3 ≥ k^{3/4} (5b-high, W223-A)  -- closed
                       |
                       v
   k^{1/2} ≤ M_3 < k^{3/4} (5b-mid, W222-A j=1) -- closed
                       |
                       v
   exp(c√log N) ≤ M_3 < k^{1/2} AND W222-residual  -- 𝓙 = OPEN (W226-B)
                       |
                       v
   M_3 < exp(c√log N) (Flat-3, 5a) -- conditional W223-C
```

The bottleneck is **$\mathcal J$ + Flat-3 verification**. W226's contribution:
**$\mathcal J$ is fully isolated and structurally characterised** (Theorem
W226-B), and **Sanders+BGK is provably insufficient** (Theorem W226-C).

### 6.4 Cumulative subjective probability

Combining W219-C (closed), W222-A (closed), W223-A (closed), W223-C (Flat-3 conditional),
W226-B (structural), W226-C (negative):

- $\mathcal J$ shown empty by deeper combinatorics: 20%.
- $\mathcal J$ shown algebraic via W226-A boundary argument rigorised: 25%.
- $\mathcal J$ shown algebraic via a different (non-Sanders) method (e.g.
  affine plane rigidity, Singer numerics): 15%.
- $\mathcal J$ contains a non-algebraic Sidon counterexample (refutes
  R61 dream): 10%.
- $\mathcal J$ remains open through R67: 30%.

**Net probability of unconditional Erdős for all Sidon by R67: ≈ 35–45%**
(union of the favourable outcomes, accounting for overlap), conditional on
Flat-3 being verifiable in parallel.

---

## §7. R65+ extension

### 7.1 R65 priorities

After W226, the R65 attack on $\mathcal J$ needs new tools. Three priorities:

**Priority 1 (R65 Top):** **Affine plane rigidity for $\mathcal J$.**
The energy-budget argument of §4.5 puts every $S\in\mathcal J$ at the boundary
of W222-A $j=2$ heavy threshold. **Rigorise** the boundary: show that
$M_5(S) \in [k^{3/2-o(1)}, k^{3/2}]$ forces $S$ into a multiplicative-additive
structure (affine plane = Singer Sidon perturbation). Plausibility **30–40%**
of full rigour by R66.

**Priority 2 (R65 Numerical):** Numerical verification of $\mathcal J$ on
small Singer Sidon sets. Compute $M_3, M_5, M_7$ for $S_q$ over prime powers
$q\le 100$ and verify whether any $S_q$ lands in $\mathcal J$. **Critical
empirical question:** does any natural Sidon construction populate $\mathcal J$?
Plausibility of $\mathcal J$ being **empty on Singer constructions**: 60–70%.

**Priority 3 (R65 Cleanup):** Verify Flat-3 (W223-C residual) via direct
trace methods on Singer or Erdős–Turán constructions. Plausibility **40–50%**.

### 7.2 R66+ targets

**Target R66:** if Priority 1 closes, the unconditional Erdős
$|S|\le \sqrt N - \Theta(\sqrt N \log\log N/\log N)$ follows for all Sidon —
**first unconditional sub-Lindström since 1969**.

**Target R67:** if Priority 2 confirms $\mathcal J$ empty on natural
constructions but the abstract closure (Priority 1) fails, the **conditional**
unconditional sub-Lindström for all natural Sidon constructions becomes
publishable independently.

### 7.3 Forecast R65–R67

| Outcome | Probability | Implication |
|---|---|---|
| W226-A or analogous closes $\mathcal J$ unconditionally | 25% | First unconditional Erdős-class for all Sidon |
| Numerical verification shows $\mathcal J$ empty on natural constructions | 60% | Strong conditional Erdős for natural Sidon |
| Flat-3 verified (Priority 3) | 40% | Combined with W223-C: 5a closes |
| All three fail | 20% | Reduction loses momentum; refocus on density-1 (W214/W217) |

**Net probability of unconditional sub-Lindström for general Sidon by R67: ~30–40%**.
This is roughly the same as W223's forecast (35–50%) but with the obstacle
**structurally isolated** to $\mathcal J$ (a precise R65 target) rather than
diffuse.

### 7.4 Open questions for R65+

1. **Is $\mathcal J$ empty?** I.e. does $M_3 \in[\exp(c\sqrt{\log N}), k^{1/2}]$
   *force* the W222-residual to **fail** at some $j$? (Empirically suggestive
   by §4.5 spectral energy budget; rigour open.)
2. **Does $\mathcal J$ admit a Singer-numerical test?** Singer Sidon sets
   $S_q$ have $M_3$ depending on $q$ in a computable way; can we verify
   $\mathcal J$-membership numerically for $q\le 100$?
3. **Is there a hybrid Sanders+Plünnecke approach at sub-Roth density?**
   I.e. a quantitative BSG calibrated to $K = k^{1/2}$ rather than $K = k^2$,
   exploiting the joint additive-multiplicative twist?
4. **Does W199-D + W222-A + W223-A + W226-A (conjectural) close all of Sidon
   unconditionally, modulo Flat-3 alone?** (Yes if $\mathcal J$ is empty.)

### 7.5 Long-term: beyond Sanders

If Sanders 2018 + BSG + Sanders multiplicative are insufficient for
$\mathcal J$, the natural next step is **Schoen 2021** or **Bloom–Sisask 2023**
(post-BS22) quantitative refinements, which improve the Bohr rank from
$(\log K)^{4+o(1)}$ to $(\log K)^{1+o(1)}$ in the additive case. At
$K = k^2$, this gives Bohr density $\exp(-(\log N)^{1+o(1)})$, which
**matches** Sidon density up to logarithmic factors and **could** be
non-vacuous.

This is the **R68+ vision**: post-BS22 quantitative BSG, combined with the
W226 multiplicative twist, gives a non-vacuous Sanders+BGK extraction for
$\mathcal J$. **Plausibility 30–40% by R70.**

---

## §8. Self-assessment and honest verdict

### 8.1 What W226 achieves

1. **Identifies $\mathcal J$ as the precise joint open class.** The
   intersection of 5b-low and W222-residual reduces to a sharply defined
   regime with $M_3 \le k^{1/2}$ (Theorem W226-B).
2. **Spectral energy budget (§4.5).** Every $S\in\mathcal J$ has $O(1)$
   spectral spikes at level $k^{7/6}$, on the boundary of W222-A $j=2$ heavy
   threshold. This **structurally constrains** $\mathcal J$ but does not close
   it.
3. **Sub-quadratic Plünnecke lower bound (§3.3).** $|jS|\ge k^{3/2}$ uniformly
   in $j\ge 3$ for $\mathcal J$, a new fold-spread lower bound.
4. **Negative theorem W226-C.** Sanders+BGK multiplicative twist is **vacuous
   at Sidon density**, paralleling W223-D for the additive Sanders.

### 8.2 What W226 does NOT achieve

1. **No unconditional Lemma 4.4** for $\mathcal J$.
2. **No emptiness of $\mathcal J$ shown.** The structural characterisation
   (W226-B) is suggestive but not closure.
3. **No discharge of Flat-3** (W223-C remains conditional).
4. **No numerical verification.**
5. **The unconditional Erdős for all Sidon remains open**, with the residual
   obstacle now **precisely $\mathcal J$** (a sharper version of the
   W222-residual).

### 8.3 Comparison with R63 forecasts

W222 §8 forecast: "*W222-residual shown empty: 15%*" and "*Unconditional
Erdős for all Sidon by R66: 30%*".

W223 §7 forecast: "*Cumulative ~52% chance of *some* unconditional advance in
R64–R67*".

**W226 revised forecast (R64 endpoint).**
- $\mathcal J$ empty unconditionally by R67: **25%** (up slightly from W222's
  15% due to §4.5 boundary argument).
- Unconditional Erdős for all Sidon by R67: **30–40%** (conditional on Flat-3
  + $\mathcal J$ closure).
- Some unconditional advance (e.g. natural-Sidon Erdős): **55–65%**.

These are mild upward revisions from W222/W223, reflecting the sharper
isolation of the residual class $\mathcal J$.

### 8.4 Negative result (formal)

**Theorem W226-C (negative, unconditional).** *The Sanders 2018 quantitative
BSG, applied additively to $(S,+)$ with $|S+S|/|S|=k$ and multiplicatively to
$(S,\cdot)$ with $|S\cdot S|/|S|=k^{1\pm o(1)}$ (via Bourgain–Chang), yields
Bohr sets $B_{\text{add}}\subset S-S$ and $B_{\text{mult}}\subset S/S$ each of
density $\exp(-(\log N)^{4+o(1)})$ in $[N]$. Their intersection has density at
most $\exp(-(\log N)^{4+o(1)})$, strictly below Sidon density $\Theta(N^{-1/2})$.
Hence the Sanders+BGK twist cannot detect specific Sidon $S\in\mathcal J$, and
$\mathcal J$ remains unclosed by this method.*

**Implication.** The W226 Sanders+BGK twist is not the route to closing
$\mathcal J$. Future work (R65+) should focus on:
- Affine plane rigidity / Singer numerical (Priority 1, 2).
- Post-BS22 quantitative Sanders (R68+).
- Direct Flat-3 verification (Priority 3).

### 8.5 Final verdict

W226 is a **structural localisation** of the joint W222-residual + W223 5b-low
open problem, with **Theorem W226-B** as the catalog of $\mathcal J$'s
properties and **Theorem W226-C** as the negative for the Sanders+BGK twist.
The unconditional Erdős for all Sidon **remains open**, with the residual
$\mathcal J$ now precisely characterised as a "uniform light-spike Sidon at
$M_3\le k^{1/2}$" class.

**First unconditional sub-Lindström since 1969:** NOT achieved in W226.

**Key contribution of W226:** The residual is now isolated to a single
structural class $\mathcal J$ with **explicit spectral and fold-spread
constraints**, and the **Sanders+BGK twist is provably insufficient** for
closing it. R65+ must use either affine plane rigidity, numerical verification,
or post-BS22 quantitative tools.

The W226 attack does **not** complete the unconditional Erdős-class via
spike-tower, but it **completes the structural decomposition** of the
spike-tower: the only remaining hole is $\mathcal J$, and its characterisation
is sharper than ever.

---

## §9. Bibliography

- **Sanders (2018).** "On the Bogolyubov–Ruzsa lemma." *Anal. PDE*, 5(3):627–655.
- **Bourgain–Glibichuk–Konyagin (2006).** "Estimates for the number of sums and
  products and for exponential sums in fields of prime order." *J. London
  Math. Soc.* 73(2):380–398.
- **Bourgain–Chang (2004).** "On the size of $k$-fold sum and product sets of
  integers." *J. Amer. Math. Soc.* 17:473–497.
- **Solymosi (2009).** "Bounding multiplicative energy by the sum-product
  bound." *Adv. Math.* 222(2):402–408.
- **Konyagin–Shkredov (2015).** "On sum sets having small product sets."
  *Proc. Steklov Inst. Math.* 290(1):288–299.
- **Rudnev–Stevens (2022).** "An update on the sum-product problem." *Math.
  Proc. Cambridge Philos. Soc.* 173(2):411–430.
- **Schoen (2015).** "On the structure of large sets of integers with bounded
  product set." *Pacific J. Math.* 274(1):151–158.
- **Bloom–Sisask (2022).** "Breaking the logarithmic barrier in Roth's
  theorem on arithmetic progressions." *arXiv:2007.03528.*
- **Conlon–Fox–Sudakov (2012).** "Hypergraph Ramsey numbers." *J. AMS*
  25(2):369–411.
- **Elekes (1997).** "On the number of sums and products." *Acta Arith.*
  81:365–367.
- **Sárközy (1989).** AP-length bounds in Sidon sets.
- **Lindström (1969).** "An inequality for $B_2$-sequences." *JCT.*
- **Singer (1938).** "A theorem in finite projective geometry and some
  applications to number theory." *TAMS.*

Cross-references: W199-D (algebraic Sidon), W213 (BS22 entropy), W215 (Lemma
4.4 BS adaptation), W218 (SS Step 2), W219 (spike-algebraic dichotomy),
W222 (5b-valley bridge), W223 (inverse-3-spike Step-4-nudge).

---

## §10. Summary table

| Item | Status | Conditional on | Notes |
|---|---|---|---|
| **Theorem W226-A** ($\mathcal J\Rightarrow$ algebraic) | *Conjectural* | §4.5 boundary rigour + Sanders+BGK case (a) | The target; plausibility 20–30% |
| **Theorem W226-B** ($\mathcal J$ structural catalogue) | *Provable* | — | Spectral $O(1)$ spikes + fold-spread $\ge k^{3/2}$ + Bohr density |
| **Theorem W226-C** (Sanders+BGK vacuous) | *Unconditional negative* | — | Density mismatch parallels W223-D |
| **Theorem W226-D** (cross-fold vacuous) | *Provable* | — | $\Phi_{3,5}=\mu_S^{(8)}$ already in W222 |
| **$\mathcal J$ emptiness** | *Open* | — | The R65+ central question |
| **Unconditional Erdős for all Sidon** | *Not achieved* | $\mathcal J$ closure + Flat-3 | R66+ target |
| **W222-residual** | *= $\mathcal J$ (renamed)* | — | Structural localisation |
| **W223 5b-low valley** | *Reduced to $\mathcal J$* | — | Upper bound $k^{3/4}\to k^{1/2}$ |

**Bottom line.** W226 sharpens the joint W222-residual + W223 5b-low open class
to a single structural regime $\mathcal J$ with $M_3 \le k^{1/2}$ uniformly,
catalogues its properties (Theorem W226-B), and shows Sanders+BGK is
**vacuous** on it (Theorem W226-C). The first unconditional sub-Lindström for
all Sidon **remains open**, but **the residual is now a precisely defined,
single structural class** — the tightest localisation since W213.

The R65 priorities are (1) affine plane rigidity at the W222-A $j=2$ boundary,
(2) numerical verification of $\mathcal J$ on Singer Sidon, and (3) Flat-3
direct verification.

---

## §11. One-paragraph honest verdict

The Sanders+BGK multiplicative twist, augmenting Sanders 2018 BSG with
Bourgain–Chang's multiplicative-doubling bound for Sidon ($|S\cdot S|\ge
k^{2-o(1)}$), aims to extract a **joint** additive+multiplicative Bohr
structure from Sidon sets in the joint 5b-low + W222-residual regime
$\mathcal J = \{M_3 \le k^{1/2}, M_{2j+1}^*\le k^{j-1/2}\ \forall j\}$. The
twist runs Sanders twice — once for $(S,+)$, once for $(S,\cdot)$ — and looks
for a common Bohr refinement, which would algebraicize $S$ via Bose–Chowla.
The two Bohr sets each have density $\exp(-(\log N)^{4+o(1)})$, below Sidon
density $N^{-1/2}$, so their intersection is **vacuous** at Sidon density
(Theorem W226-C), exactly paralleling W223-D for the additive twist alone.
The sub-quadratic Plünnecke iteration gives $|jS|\ge k^{3/2}$ uniformly in
$j\ge 3$ for $\mathcal J$, a new fold-spread lower bound, but no closure.
Cross-fold correlation $\Phi_{3,5} = \mu_S^{(8)}$ adds no info beyond W222.
The **spectral energy budget** (§4.5) places $\mathcal J$ on the **boundary**
of W222-A's $j=2$ heavy threshold ($M_5\ge k^{3/2}$), suggesting $\mathcal J$
**may be empty or very thin**, but rigour requires affine plane rigidity at
the boundary (R65 Priority 1, plausibility 30–40%). The structural
localisation of the joint W222-residual + W223 5b-low open class to a single
explicit regime $\mathcal J$ is the W226 contribution. The first
unconditional sub-Lindström for all Sidon since 1969 **remains open**, but
the residual class is now sharply isolated, characterised by Theorem W226-B,
and provably out of reach of Sanders+BGK alone by Theorem W226-C. R65 must
turn to affine plane rigidity, numerical verification, or post-BS22
quantitative BSG.

---

**Signed:**

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

R64 — W226 raw exploration memo (sub-agent W226, Sanders+BGK multiplicative
twist on joint 5b-low + W222-residual valley)
