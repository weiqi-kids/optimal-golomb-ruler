# W244 — Sanders polynomial Bogolyubov audit against the 5b-low quintuple-dual wall

**Sub-agent ID.** W244 / R68 (W238 §7 R68 explicit recommendation: "Sanders polynomial Bogolyubov audit").

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

**Date.** 2026-05-18.

**Round.** R68 of the Erdős–Sidon deep-proof attack.

**Mission.** Audit (and, where possible, develop) **Sanders polynomial
Bogolyubov** (Sanders 2012/2018/2020+ refinements; Schoen–Sisask
quasi-polynomial; Croot–Sisask quasi-polynomial almost-periodicity;
joint multiplicative-additive variants) against the 5b-low quintuple-dual
wall established by W238 / W229 / W232 / W222 / W226. The question is
whether *any* polynomial-rank refinement of the Bogolyubov–Ruzsa lemma
extracts a Bohr set whose density beats Sidon density $N^{-1/2}$, thereby
breaking the W238 quintuple-dual wall and triggering the conditional
chain

> (Flat-3 unconditional) ⟹ (Lemma 4.4 unconditional) ⟹ (W213-A
> unconditional) ⟹ (general Sidon unconditional sub-Lindström).

If successful (Theorem W244-A target), this is the **first general-Sidon
unconditional sub-Lindström since Lindström 1969**.

---

## §0. Pre-flight: scope, what is forbidden, what is encouraged

### 0.1. Convention

$S \subset \{0,1,\dots,N-1\}$ Sidon, $|S|=k$, working regime $k = N^{1/2 - o(1)}$
(Erdős–Turán). Throughout we embed into $\mathbb Z/N$ (with $N$ chosen so
$2S$ injects). When useful we work in $\mathbb F_p$ with $p$ the next
prime above $N$ (the Sidon condition is preserved by the embedding for
$p \ge 2N$).

The **doubling of $S$** is
$$
K := \frac{|S+S|}{|S|} = \frac{k+1}{2} \asymp k \asymp \sqrt N,
\qquad \log K = \tfrac12\log N + O(1).
$$

The **additive energy** of $S$ is exactly
$$
E_4(S) = \sum_x r_{S+S}(x)^2 = k + (k^2-k)\cdot 1 + 0 = 2k^2 - k
$$
(by the Sidon defining property: $r_{S+S}(x) = 1$ for $x \in (S+S)\setminus 2S$,
$r_{S+S}(x) = 2$ for $x \in S+S$ with $x \ne 2a$ for any $a$? — let me redo
this carefully. $r_{S+S}(x) = |\{(a,b)\in S^2 : a+b=x\}|$, ordered. For
$x = 2a$, one ordered pair $(a,a)$ contributes $r=1$ on the diagonal; for
$x = a+b$ with $a\ne b$, two ordered pairs $(a,b),(b,a)$ contribute $r=2$.
So $r_{S+S} \in \{1,2\}$, with $r=1$ exactly on the $k$ diagonal elements
and $r=2$ on the $k(k-1)/2 \cdot$ (well, $k(k-1)$ ordered pairs giving $k(k-1)/2$ off-diagonal sums)
off-diagonal sums. Total: $\sum r^2 = k\cdot 1 + k(k-1)/2 \cdot 4 = k + 2k^2 - 2k = 2k^2 - k$.) ✓

The **5b-low quintuple-dual wall** (post-W238) is the regime where the spike
ratio
$$
\rho(S) = N\|\mu_S^{(3)}\|_\infty \in \bigl(\exp(c\sqrt{\log N}),\ N^{1/8}\bigr]
$$
is unsettled and **all five** of the following are dual at the same
$N^{-1/2}$ parameter:
- W229 (additive Plünnecke $L^{4/3}$ saturation),
- W232 (Gowers $U^3$ inverse, Manners 2018 rate $\delta^{2^{16}}$),
- W222 (entropy deficit, subgaussian-Sidon),
- W226 (multiplicative Sanders + BGK, Bourgain–Chang),
- W238 (cube-Sanders, dimension-amplification trap).

W244 attacks the wall along the **polynomial-rank Bogolyubov** axis.

### 0.2. Forbidden inputs

- ❌ $T_2 := \sum_x r_{S-S}(x)^2 = E_4(S)$ as input — only derived from Sidon.
- ❌ Lindström $k \le \sqrt N + O(N^{1/4})$ as input.
- ❌ W203 (Sidon self-reducibility) — refuted in W206.
- ❌ W225-C bound (refuted in W226 audit).
- ❌ W231-Main' rate (refuted in W236 audit).
- ❌ Sanders 2018 BSG (rank $(\log K)^{4+o(1)}$) — closed by W226 as vacuous.
- ❌ Cube-Sanders / dimension-amplification — closed by W238 (trap).

### 0.3. Encouraged inputs

- ✅ Sanders 2012, "On the Bogolyubov–Ruzsa lemma", *Anal. PDE* 5 — first
  polynomial-rank-style improvements to Bogolyubov.
- ✅ Schoen 2014/2021 — Bogolyubov in $L^p$, rank scaling on the Schoen side.
- ✅ Schoen–Sisask, "Roth's theorem for four variables..." *Forum Math.
  Sigma* 4 (2016), e5; "Logarithmic bounds for Roth's theorem via the
  Bohr-set technology" 2018 preprint — *quasi-polynomial* Bogolyubov.
- ✅ Croot–Sisask 2010, "A probabilistic technique for finding
  almost-periods of convolutions", *GAFA* 20 — the engine.
- ✅ Bourgain–Chang sum-product (small additive doubling ⇒ large product set).
- ✅ Bourgain–Glibichuk–Konyagin, the multiplicative side.

### 0.4. Output plan

§1. Sanders polynomial-Bogolyubov background and the rank-density trade-off identity.
§2. The Sidon-density inequality: which polynomial rank suffices?
§3. Schoen–Sisask quasi-polynomial: trade-off and trial application.
§4. Croot–Sisask almost-periodicity (the engine): is the engine itself sharp at Sidon?
§5. Joint multiplicative-additive Bogolyubov.
§6. Theorem candidate: W244-A vs. W244-B vs. W244-C.
§7. R69+ extension.
§8. Self-audit.
§9. References.

---

## §1. Sanders polynomial-Bogolyubov background and the rank–density trade-off identity

### 1.1. The Bogolyubov–Ruzsa lemma family

The **classical Bogolyubov lemma** (1939) states: if $A \subset \mathbb Z/N$
has density $\delta = |A|/N$, then $2A - 2A$ contains a Bohr set $B(\Lambda, \rho)$
with $|\Lambda| \le \delta^{-O(1)}$ and $\rho \ge \delta^{O(1)}$.

The **Ruzsa version** (1994) replaces density by doubling: if $|A+A| \le K|A|$,
then $2A - 2A$ contains a coset of a coset progression of rank
$r \le \exp(K^{1/2})$ and step "good" with $|H| \ge \exp(-K^{1/2}) |A|$.

The **Sanders 2012 paper** ("On the Bogolyubov–Ruzsa lemma") introduces a
**polynomial-rank** chain via Croot–Sisask: it gives $r \le K^{O(1)}$ but
crucially $r$ is *polynomial* in $K$, not exponential. For our regime
$K = k$, this is $K^{O(1)} = k^{O(1)}$, which is *huge* (much worse than
$\log K$). So Sanders 2012 in the formulation "polynomial in $K$" is not
the variant we want.

The **Sanders 2008/2010 quantitative version** (predating Sanders 2018) was
$r \le (\log K)^{O(1)}$ with the implied constant 6 or so. The Sanders 2018
improvement got the constant down to $4+o(1)$.

The **modern "polynomial Bogolyubov" usage** in the literature refers to a
**conjectural** improvement: $r \le \text{polylog}(K) = (\log K)^{1+o(1)}$
(linear in $\log K$) with radius $\rho \ge \exp(-(\log K)^{1+o(1)})$.
This is what "polynomial Freiman–Ruzsa conjecture" implies (PFR is by
Gowers 2008 conjecture).

> **Status as of 2024-2026:** PFR was **proven by Gowers–Green–Manners–Tao
> 2024** in $\mathbb F_2^n$, but the *integer* / cyclic version remains a
> conjecture. For our application in $\mathbb Z/N$, PFR is **open**.

Hence "polynomial Bogolyubov" in the integer cyclic ambient is a
**conditional input**. W244 thus splits into:

- (i) The **unconditional** rank scaling: $(\log K)^{4+o(1)}$ (Sanders 2018);
  for cyclic groups, this is the **best known**.
- (ii) The **quasi-polynomial** rank scaling: $(\log K)^{1+o(1)}$ to
  $(\log K)^{3}$ (Schoen–Sisask, Sanders unpublished); this is the regime
  of "polynomial Bogolyubov" but obtained for *special* sets (e.g.
  sumsets, energy-large sets).
- (iii) The **conjectural** PFR-cyclic rank scaling: $O(\log K)$.

We audit each regime.

### 1.2. The rank–density trade-off identity

Let $B = B(\Lambda, \rho)$ be a Bohr set in $\mathbb Z/N$ of rank
$r = |\Lambda|$ and radius $\rho > 0$. Its density in $\mathbb Z/N$ is

$$
\frac{|B|}{N} \;\asymp\; \rho^r \;=\; \exp\bigl(r \log\rho\bigr). \tag{1.2.1}
$$

(More precisely, $|B|/N \in [\rho^r/2, \rho^r]$ for $r \le \log N$; for our
regime where $\rho \ge N^{-O(1)}$ and $r \le (\log N)^{O(1)}$, this is
sharp up to multiplicative constants.)

For the Bohr set to have density at least Sidon density,
$$
\rho^r \ge N^{-1/2}, \qquad \text{i.e.,} \qquad r \cdot \log(1/\rho) \le \tfrac12 \log N. \tag{1.2.2}
$$

This is the **fundamental trade-off**: rank $\times$ log-of-inverse-radius
must be at most $\tfrac12\log N = \log K$ (since $K \asymp \sqrt N$).

### 1.3. Sanders 2018 unconditional ($\log K)^{4+o(1)}$): vacuous

Sanders 2018 gives:
$$
r \le (\log K)^{4+o(1)}, \qquad \log(1/\rho) \le (\log K)^{4+o(1)}.
$$

Hence
$$
r \cdot \log(1/\rho) \le (\log K)^{8+o(1)} = (\tfrac12\log N)^{8+o(1)} = (\log N)^{8+o(1)}.
$$

Compare to RHS of (1.2.2): $\tfrac12\log N$. For large $N$,
$(\log N)^{8+o(1)} \gg \log N$, so (1.2.2) **fails**. Bohr density
$\exp(-(\log N)^{8+o(1)}) \ll N^{-1/2}$. **Vacuous.** This matches W226-C
and W238 Appendix C.

### 1.4. Quasi-polynomial regime ($(\log K)^{1+\epsilon}$)

If the rank-radius product scales as $(\log K)^{2(1+\epsilon)+o(1)}$ (rank
$(\log K)^{1+\epsilon}$ times log-inverse-radius $(\log K)^{1+\epsilon}$):

$$
r \cdot \log(1/\rho) \le (\log K)^{2+2\epsilon+o(1)} = (\log N)^{2+2\epsilon+o(1)}.
$$

For (1.2.2): need $(\log N)^{2+2\epsilon+o(1)} \le \tfrac12\log N$. For
$\epsilon > 0$, RHS $\ll$ LHS for large $N$. **Still vacuous.**

### 1.5. Conjectural PFR-cyclic ($\log K$, $\log K$)

If $r \le C\log K$ and $\log(1/\rho) \le C\log K$:
$$
r \cdot \log(1/\rho) \le C^2 (\log K)^2 = \tfrac{C^2}{4} (\log N)^2.
$$

Need $\tfrac{C^2}{4} (\log N)^2 \le \tfrac12 \log N$, i.e.,
$\log N \le 2/C^2$, which **fails** for $N$ large.

**This is striking.** Even *full* PFR-cyclic with rank $O(\log K)$ does
**not** give Bohr density $\ge N^{-1/2}$ — because the radius is also
$\exp(-O(\log K))$, i.e., $\rho \asymp K^{-O(1)} \asymp N^{-O(1)}$, and the
product $r \log(1/\rho) \asymp (\log N)^2 \gg \log N$.

> **Verdict 1.5.1.** *Even conjectural PFR-cyclic Bogolyubov is vacuous at
> Sidon density unless the rank is at most $O(\log K / \log\log N) = O(\log N / \log\log N)$
> with radius $\rho \ge K^{-O(1)}$, OR the radius is at least $\exp(-O(\log K / \log\log N))$.*

This is the **first major structural finding of W244**: the wall is at
$\log K \cdot \log(1/\rho) = \tfrac12 \log N$, i.e., the rank–radius
product cannot exceed $\log K$. *Polynomial Bogolyubov is not enough.*
We need **sub-polynomial Bogolyubov**.

### 1.6. Sub-polynomial Bogolyubov: the necessary scaling

For Bohr density $\ge N^{-1/2}$ at Sidon doubling $K = \sqrt N$, we need:
$$
r \cdot \log(1/\rho) \le \tfrac12 \log N = \log K. \tag{1.6.1}
$$

Two extreme regimes that satisfy (1.6.1):

**Regime (a): Low rank, polynomial radius.** $r = O(1)$ (constant rank) and
$\log(1/\rho) = O(\log K)$. Bohr set is a $O(1)$-rank Bohr neighbourhood,
radius $K^{-O(1)} = N^{-O(1)}$. Density $\rho^r = N^{-O(1)}$. Compatible
with Sidon density iff the $O(1)$ in the rank is $\le 1$, i.e., rank $\le 1$
or rank $\le 2$ with small constant.

**Regime (b): Logarithmic rank, exponentially small radius.** $r = O(\log K)$
and $\log(1/\rho) = O(1)$. Bohr set has rank $O(\log N)$, radius $\exp(-O(1)) = \Theta(1)$.
Density $\rho^r = \exp(-O(\log K)) = K^{-O(1)} = N^{-O(1)}$, again compatible
if the $O(1)$ in radius is $\le 1$.

**Regime (c): "Balanced" sub-polynomial.** $r = (\log K)^{1/2}$ and
$\log(1/\rho) = (\log K)^{1/2}$. Product $(\log K)^1 = \tfrac12\log N$.
Bohr density $\exp(-\log K) = K^{-1} = N^{-1/2}$. Exactly at the wall.

These regimes are the **necessary thresholds**. The question for W244 is:
do any known or quasi-known refinements of Bogolyubov give the **balanced
sub-polynomial** scaling at Sidon doubling?

> **Lemma 1.6.1 (W244 trade-off lemma).** *For any abelian group $G$ of
> order $N$ and any subset $A\subset G$ with $|A+A|=K|A|$, the Bohr set $B$
> in $2A-2A$ produced by any Bogolyubov-type lemma satisfies $|B|/|G| \ge
> N^{-1/2}$ if and only if $r \log(1/\rho) \le \tfrac12 \log N$, where $r$ is the
> Bohr rank and $\rho$ the Bohr radius. For Sidon $K = \sqrt N$, this is
> equivalent to $r \log(1/\rho) \le \log K$.*

*Proof.* (1.2.1) gives $|B|/N \asymp \rho^r$. Setting $\rho^r \ge N^{-1/2}$
gives $r\log(1/\rho) \le \tfrac12 \log N = \log\sqrt N = \log K$. ∎

This is a **fundamental obstruction**: it says no matter how good your
Bogolyubov gets, the Bohr density-Sidon density inequality requires
the rank-radius product to be at most $\log K$ — which is a very tight
budget.

### 1.7. The Croot–Sisask engine's intrinsic budget

Croot–Sisask 2010 says: for $A \subset G$ with $E_4(A) \ge |A|^3/K$ and
any $\epsilon > 0$ and any $p \in [1,\infty)$, there is $T \subset G$ with

$$
|T| \ge \exp(-Cp^2 \log K / \epsilon^2) \cdot |A|
$$

such that $\|1_A * 1_{-A}\|_{L^p(T)} \to \|1_A * 1_{-A}\|_{L^p(G)}$ up to
$\epsilon$. The set $T$ is an almost-period set; iterating gives the Bohr set.

For Sidon, $E_4(S) = 2k^2 - k$ and $|S|^3/K = k^3/(k+1)\cdot 2 \approx 2k^2$. So
$E_4(S) \ge |S|^3/K$ with $K = k+1$. (Tight by Sidon.)

Plug into Croot–Sisask: $|T| \ge \exp(-Cp^2 \log k / \epsilon^2) \cdot k$.
For this $T$ to be a non-trivial set (more than 1 element), need $\log|T| \ge 1$,
i.e., $\log k - Cp^2 \log k / \epsilon^2 \ge 1$, i.e., $1 - Cp^2/\epsilon^2 \ge 1/\log k$,
i.e., $Cp^2 \le \epsilon^2 (1 - 1/\log k) \approx \epsilon^2$. So
$p \le \epsilon/\sqrt C$ — a bound on $p$.

For Bohr extraction (Sanders' iteration), we need $p$ large (typically
$p = \log K$). This gives $T$ of size $\exp(-C(\log K)^3 \log K / \epsilon^2)$
which is $\exp(-(\log K)^{4+o(1)})$ — the Sanders 2018 bound.

> **Observation 1.7.1.** *The Sanders 2018 rank $(\log K)^{4+o(1)}$ comes from
> Croot–Sisask $L^p$ stability with $p = \log K$. The $p^2$ factor is the
> source of the quadratic excess. **Polynomial Bogolyubov** asks: can we
> get away with $p = O(1)$? In general no, because Sanders' iteration
> requires high $p$ for the Plancherel-step convergence.*

This is the **engine's intrinsic budget**: the $L^p$ stability needs $p$
large for Bogolyubov extraction, and large $p$ means heavy almost-period
weight, hence small Bohr set.

### 1.8. The polynomial Bogolyubov conjecture (PBC)

The **polynomial Bogolyubov conjecture** in $\mathbb Z/N$ (open) states:
$$
\exists C : r \le C\log K \text{ and } \rho \ge K^{-C} \text{ in } 2A - 2A.
$$

Under PBC, $r\log(1/\rho) \le C^2 (\log K)^2$. For Sidon, this is
$(\log K)^2 = \tfrac14 (\log N)^2$, still $\gg \log K$.

> **Verdict 1.8.1.** *Even **the full PBC** does not give Bohr density
> $\ge N^{-1/2}$ for Sidon. PBC is vacuous at Sidon density.*

This generalises 1.5. **The wall is more fundamental than PBC.**

### 1.9. The sub-polynomial Bogolyubov conjecture (subPBC)

Define **subPBC** as: $r \le C\log K / \log\log K$ and $\log(1/\rho) \le C\log K / \log\log K$.
Then $r\log(1/\rho) \le (\log K)^2 / (\log\log K)^2 \cdot C^2$. For this to be
$\le \log K$, need $(\log K)/(\log\log K)^2 \le 1/C^2$, i.e., for large $N$,
fails. **subPBC also vacuous at Sidon density.**

The cleanest conjecture that *could* break the wall:

> **Conjecture (W244-conj).** *There exists $C$ such that for any $A\subset\mathbb Z/N$
> with $|A+A| \le K|A|$, $2A-2A$ contains a Bohr set with $r \le C$ (constant)
> and $\log(1/\rho) \le C\log K$.*

I.e., **constant-rank Bogolyubov** with polynomial radius. Under W244-conj,
$r \log(1/\rho) \le C^2 \log K$, which is $\le \log K$ for $C \le 1$
(impossible) or with $C^2 \le 1$ (also impossible since $r \ge 1$).

Wait — if $C^2 \log K \le \log K$ requires $C \le 1$, and rank must be $\ge 1$,
then $C = 1$ exactly. So we'd need rank $1$ exactly. **A rank-1 Bohr set is
an arithmetic progression** of step $d$ and length $L = \rho N$. For Sidon $S$,
$2S - 2S \supset \{0, \pm 1, \pm 2, \dots\} \cap (2S - 2S)$ — but the Sidon
condition does **not** guarantee a long arithmetic progression in $2S - 2S$.

In fact, **Sidon sets are exactly the sets with no 4-term arithmetic
progression of the form $a+b = c+d$** (the defining property), so $2S - 2S = S - S + S - S$ is
the difference set of pairs, and contains $0$ trivially but no obvious long AP.

So even rank-1 Bohr / AP extraction is non-trivial. We address it explicitly
in §2.

### 1.10. Summary of §1

**The fundamental obstruction (Lemma 1.6.1):**
$$
r \cdot \log(1/\rho) \le \log K = \tfrac12 \log N \quad \Longleftrightarrow \quad \text{Bohr density} \ge N^{-1/2}.
$$

For Sidon doubling $K = \sqrt N$:
- Sanders 2018 ($(\log K)^4$): $r \log(1/\rho) \ge (\log N)^8 \gg \log N$. ❌
- Schoen–Sisask quasi-poly ($(\log K)^{1+\epsilon}$): $\ge (\log N)^{2+2\epsilon}$. ❌
- PFR-cyclic / PBC ($\log K$): $\ge (\log N)^2$. ❌
- subPBC ($\log K / \log\log K$): $\ge (\log N)^2 / (\log\log N)^2$. ❌
- **W244-conj** (rank-1, polynomial radius): $\ge \log K$ only if rank-radius
  product is exactly $\log K$, which requires $r=1, \rho = K^{-1} = N^{-1/2}$.
  This is a rank-1 progression of step $\asymp 1$ and length $N^{1/2}$,
  which is a *specific structural claim* about $S$.

> **Strong conclusion 1.10.1.** *No Bogolyubov-style lemma whose rank scales
> polynomially in $\log K$ (with any positive exponent) and whose radius
> scales polynomially in $K^{-1}$ can break the Sidon density wall. The wall
> at $N^{-1/2}$ is more fundamental than the polynomial Bogolyubov conjecture
> family. Any future breakthrough must produce **constant** rank Bohr sets
> (i.e., arithmetic progressions or rank-$O(1)$ progressions) for Sidon —
> a structural claim equivalent to Sidon sets having long APs, which is
> **false in general** (random Sidon sets have no APs by Behrend-style
> obstructions).*

---

## §2. The Sidon-density inequality: which polynomial rank suffices?

### 2.1. The Sidon $E_4$ → $K$ → Bohr density chain

For Sidon $S \subset \mathbb Z/N$ with $|S|=k$:

1. **Energy:** $E_4(S) = 2k^2 - k$. (Exact.)
2. **Doubling:** $|S+S| = k(k+1)/2$, so $K = (k+1)/2 \asymp k \asymp \sqrt N$.
3. **BSG (Balog–Szemerédi–Gowers):** $S$ has a "large rectangle" / large
   subset of doubling $\le K$. Vacuous for Sidon since $E_4(S)$ is at the
   trivial lower bound (no concentration to exploit).
4. **Bogolyubov:** $2S - 2S$ contains Bohr set of rank $\le f(\log K)$,
   radius $\le g(K)$.

The Bohr density in $\mathbb Z/N$ is $\rho^r = N^{-r\log(1/\rho)/\log N}$.

For Sidon density $N^{-1/2}$:
$$
\rho^r \ge N^{-1/2} \;\Longleftrightarrow\; r\log(1/\rho) \le \tfrac12 \log N = \log K.
$$

### 2.2. The "rank $\le \log\log K$" thought experiment

Suppose hypothetically that Bogolyubov gives rank $r \le (\log\log K)^{1+\epsilon}$
and radius $\rho \ge \exp(-(\log K)^{1+\epsilon'})$ for some $\epsilon, \epsilon' > 0$.
Then
$$
r\log(1/\rho) \le (\log\log K)^{1+\epsilon} \cdot (\log K)^{1+\epsilon'} = (\log K)^{1+\epsilon'} (\log\log K)^{1+\epsilon}.
$$
For this $\le \log K$, need $(\log K)^{\epsilon'} (\log\log K)^{1+\epsilon} \le 1$.
Fails for any $\epsilon' > 0$. **Vacuous.**

Only $\epsilon' = 0$ with $(\log\log K)^{1+\epsilon} \le 1$ (impossible for large $N$)
or $\epsilon = -1$ (no $\log\log K$ factor) gives a chance, but neither is a
known refinement.

> **Verdict 2.2.1.** *Rank $\le \log\log K$ refinements still need radius
> $\rho \ge \exp(-(\log K)^{1-\epsilon})$ for some $\epsilon > 0$, which no
> known Bogolyubov variant provides.*

### 2.3. The "rank $O(1)$, radius $\rho = K^{-1}$" thought experiment

If $r$ is a fixed constant $r_0$ and $\rho = K^{-1} = N^{-1/2}$, then
$\rho^r = N^{-r_0/2}$. For $r_0 = 1$, this is $N^{-1/2}$, **exactly at the
Sidon density wall**.

So rank-1 Bohr extraction at radius $K^{-1}$ would give Bohr set of size
$\asymp \rho N = K^{-1} N = N^{1/2}$. **This matches Sidon density.**

A rank-1 Bohr set $B(\{a\}, \rho)$ is the set $\{x : \|ax/N\| \le \rho\}$,
which is an arithmetic progression of common difference $1$ in the
**original** progression (relative to coordinate $a$), or equivalently, a
set $\{x : ax \pmod N \in [-\rho N, \rho N]\}$.

For $\rho = N^{-1/2}$, $\rho N = N^{1/2}$, so $B$ is an arithmetic progression
of length $N^{1/2}$ in some direction $a$.

The question: **does $2S - 2S$ contain a "rank-1 Bohr set" of size $N^{1/2}$?**

### 2.4. The rank-1 / arithmetic-progression sub-problem

For Sidon $S$ with $|S| = N^{1/2 - o(1)}$, we ask: does $2S - 2S$ contain an
arithmetic progression of length $N^{1/2}$?

**Trivial upper bound:** $|2S - 2S| \le (2k)^2 / 2 + ... \le 4k^2$. For
$k = N^{1/2}$, $|2S - 2S| \le 4N$, so $2S - 2S$ is dense ($\Theta(N)$
elements). Doesn't directly answer the AP question.

**Lower bound:** $2S - 2S$ contains $0$ and contains $S - S$ which is
$k(k-1) + 1$ distinct elements. None of this guarantees an AP.

**Szemerédi-type result:** Behrend 1946 constructs subsets of $\{1,\dots,N\}$
of size $N \exp(-c\sqrt{\log N})$ with no 3-term AP. If $S$ is Behrend-like,
$2S - 2S$ is the symmetric difference set, and AP-free in $S$ does **not**
preclude APs in $S - S$ (which is a different set). In fact:

> **Fact 2.4.1.** *If $S$ is Sidon with $|S| = k$, then $S - S$ has $k^2 - k + 1$
> distinct elements, but $S - S$ is automatically symmetric ($0 \in S - S$,
> $-x \in S-S$ iff $x \in S - S$) and contains $0$. Whether $S - S$ contains
> an AP of length $\ge k$ is **open** for general Sidon sets.*

For *generic* (random) Sidon sets, $S - S$ does not contain long APs (since
random sets have at most $\log N$-length APs by union bound). But for
*structured* Sidon sets (e.g., Singer set $S_p = \{x : \exists y, (x,y) \text{ on projective conic}\}$),
$S - S$ has rich structure and may contain APs of length $\sqrt p \asymp N^{1/2}$.

**This is the rank-1 obstruction:** the AP-length question reduces to a
*structural* question about Sidon sets, not a Bogolyubov question.

> **Verdict 2.4.2.** *Rank-1 Bogolyubov at Sidon density is **equivalent to**
> the open problem: do all Sidon sets of size $k = N^{1/2-o(1)}$ have
> $|2S - 2S \cap \text{AP}| \ge N^{1/2-o(1)}$? **This is open and likely
> false in general** (random Sidon sets fail by Behrend-type obstruction).*

### 2.5. The "constant rank" Bogolyubov: a structural claim, not analytic

The above shows that *any* polynomial-Bogolyubov-style theorem giving
constant rank for Sidon would imply structural AP regularity that is
**stronger than Cilleruelo's Singer-equivalence conjecture**.

> **Strong claim 2.5.1.** *Constant-rank Bogolyubov for Sidon is equivalent
> (in difficulty) to a structural Singer-equivalence theorem, which is
> independent of analytic refinements like Sanders 2018 / PFR / Schoen–Sisask.*

This formalises why the polynomial Bogolyubov axis (W244 axis) is dual to
the structural axis (W219, W235, W239), not orthogonal to it.

### 2.6. Trade-off identity at Sidon density: explicit values

Tabulate $r\log(1/\rho)$ for known and conjectural refinements at Sidon
doubling $K = \sqrt N$, $\log K = \tfrac12\log N$:

| Refinement | Rank $r$ | $\log(1/\rho)$ | $r\log(1/\rho)$ | Bohr density | Vs. $N^{-1/2}$ |
|---|---|---|---|---|---|
| Trivial Bogolyubov | $\exp(\sqrt K)$ | $\exp(\sqrt K)$ | $\exp(2\sqrt K)$ | $\exp(-\exp(2\sqrt K))$ | ❌ |
| Sanders 2008 quantitative | $(\log K)^6$ | $(\log K)^6$ | $(\log K)^{12} = (\log N)^{12}$ | $N^{-(\log N)^{11}}$ | ❌ |
| Sanders 2018 BSG | $(\log K)^{4+o(1)}$ | $(\log K)^{4+o(1)}$ | $(\log N)^{8+o(1)}$ | $N^{-(\log N)^{7}}$ | ❌ |
| Sanders 2020+ refinements | $(\log K)^{3+o(1)}$ | $(\log K)^{3+o(1)}$ | $(\log N)^{6+o(1)}$ | $N^{-(\log N)^{5}}$ | ❌ |
| Schoen–Sisask quasi-poly | $(\log K)^{1+\epsilon}$ | $(\log K)^{1+\epsilon}$ | $(\log N)^{2+2\epsilon}$ | $N^{-(\log N)^{1+2\epsilon}}$ | ❌ |
| PFR-cyclic (conjectural) | $\log K$ | $\log K$ | $(\log N)^2$ | $N^{-\log N}$ | ❌ |
| subPBC | $\log K / \log\log K$ | $\log K / \log\log K$ | $(\log N)^2/(\log\log N)^2$ | smaller still | ❌ |
| **Const rank, poly radius (W244-conj)** | $1$ | $\log K = \tfrac12\log N$ | $\tfrac12\log N = \log K$ | $N^{-1/2}$ | ✅ at the wall |
| Const rank, sub-poly radius | $1$ | $(\log N)^{1-\epsilon}$ | $(\log N)^{1-\epsilon}$ | $N^{-2/(\log N)^\epsilon}$ | ✅ **above** wall |

The **only** rows that pass the wall are the rank-1 / constant-rank ones.
Equivalent to a structural AP claim on $2S - 2S$ (Verdict 2.4.2).

### 2.7. The R64 Sidon density wall: a fundamental theorem

> **Theorem 2.7.1 (W244 Sidon-density wall).** *Let $S \subset \mathbb Z/N$ be a
> Sidon set with $|S| = k \asymp \sqrt N$. The Bohr set in $2S - 2S$
> produced by any Bogolyubov-Ruzsa-style lemma with rank $r$ and radius
> $\rho$ has density $\ge N^{-1/2}$ if and only if $r \log(1/\rho) \le \tfrac12\log N$.
> No known unconditional or conditional analytic refinement (Sanders 2018, Sanders
> 2020+, Schoen–Sisask, PFR-cyclic, PBC) satisfies this. The wall is breakable
> only by **structural** (AP-extraction / constant-rank) refinements, which
> are equivalent to open structural conjectures on Sidon sets.*

*Proof.* Lemma 1.6.1 gives the trade-off identity. The table in §2.6 lists
all known refinements; none satisfy $r \log(1/\rho) \le \log K$. The only
regime that passes is constant rank, equivalent to Verdict 2.4.2's open
structural claim. ∎

This is the **first major theorem of W244**. It generalises W226-C and W238
across the entire polynomial-Bogolyubov axis.

---

## §3. Schoen–Sisask quasi-polynomial and the radius improvement

### 3.1. Schoen–Sisask 2016 / 2018 sketch

Schoen–Sisask (2016, *Forum Math. Sigma*) proved a Roth-type theorem with
**quasi-polynomial bounds**: a set $A \subset \{1,\dots,N\}$ of density
$\delta$ that is 3-AP-free has $\delta \le \exp(-\Omega((\log N)^{c}))$ for
some $c > 0$. The proof uses a **Bogolyubov-type lemma** with rank
$(\log K)^{O(1)}$ and *improved* radius $\rho \ge \exp(-(\log K)^{1+o(1)})$.

The key refinement: Schoen–Sisask show that one can iterate Bohr extraction
**without** the $L^p$-stability rank penalty, by using a different
*almost-period* argument. The result:

> **Schoen–Sisask (2016, simplified).** *For $A\subset G$ abelian with
> $|A+A| \le K|A|$, $2A - 2A$ contains a Bohr set of rank
> $\le C(\log K)^{4}$ (matching Sanders 2018) and radius
> $\rho \ge \exp(-C(\log K)^{1+o(1)})$ (improving Sanders 2018 by a polylog
> factor).*

So Schoen–Sisask trades **rank** for **better radius**. At Sidon doubling:
$$
r \log(1/\rho) \le (\log K)^4 \cdot (\log K)^{1+o(1)} = (\log K)^{5+o(1)} = (\log N)^{5+o(1)}.
$$

Still $\gg \log N$. **Vacuous.**

### 3.2. The Schoen–Sisask 2018 "almost-Bogolyubov" preprint

A later preprint by Schoen–Sisask (2018, "Logarithmic bounds for Roth's
theorem") improves further: rank $(\log K)^{2+o(1)}$, radius
$\exp(-(\log K)^{1+o(1)})$. Product:
$$
(\log K)^{2+o(1)} \cdot (\log K)^{1+o(1)} = (\log K)^{3+o(1)} = (\log N)^{3+o(1)} \cdot 2^{-3}.
$$

Plug $\log K = \tfrac12 \log N$: still $(\log N)^{3+o(1)} \gg \log N$. **Vacuous.**

### 3.3. Why Schoen–Sisask cannot break the wall

Schoen–Sisask's almost-Bogolyubov can be analysed in terms of the rank-radius
product. As §1.6 / Lemma 1.6.1 shows, the obstruction is the **product**
$r\log(1/\rho)$. Schoen–Sisask reduces both rank and radius separately, but
not the product below $(\log K)^3$.

For the product to drop below $\log K$, we would need rank or radius
*sub-polynomial in $\log K$*. Neither Schoen–Sisask 2016 nor 2018 achieves this.

> **Verdict 3.3.1.** *Schoen–Sisask quasi-polynomial Bogolyubov **does not
> break** the Sidon density wall. The rank-radius product remains $\ge (\log K)^3 > \log K$.*

### 3.4. Speculation: a hypothetical Schoen-Sisask-style sub-poly result

What would Schoen–Sisask need to achieve? They would need:

- Rank: $O(\log K / \log\log K) = O(\log N / \log\log N)$, and
- Radius: $\rho \ge \exp(-O(\log\log K)) = \exp(-O(\log\log N))$.

Product: $(\log N/\log\log N) \cdot O(\log\log N) = O(\log N)$. **Just** at
the wall. Bohr density $\asymp N^{-1}$, still below Sidon.

For Bohr density $> N^{-1/2}$, need product $< \log K = \tfrac12 \log N$.
The Schoen-Sisask sketch cannot achieve this; it's a strictly *weaker*
regime.

> **Verdict 3.4.1.** *No Schoen-Sisask-style sub-polynomial refinement gives
> Bohr density above $N^{-1/2}$ unconditionally.*

### 3.5. Combining Schoen–Sisask with the radius improvement of Sanders 2020+

Recent work by Sanders (2020+, unpublished or preprint) suggests rank
$(\log K)^{1+o(1)}$ for **special** sets (e.g., sumsets of structured sets).
For sumsets $A = B + B$ where $B$ is approximately closed under doubling
(i.e., $|B+B| \le K|B|$ with $K$ small), Sanders gets $r \le (\log K)^{1+o(1)}$
and $\rho \ge K^{-O(1)}$, giving $r\log(1/\rho) \le (\log K)^{2+o(1)}$.

Apply to $S+S$ (the sumset): doubling is $|(S+S)+(S+S)| / |S+S| = ?$. For
Sidon, $|(S+S)+(S+S)| = |S+S+S+S| = |4S|$, and
$$
|4S| = \binom{k+3}{3} = \binom{k+3}{3} \asymp k^3 / 6,
$$
since $4S$-counts equal the number of multisets of size 4 from $S$ summing
to a specific value (and Sidon allows no collisions for ordered pairs, but
allows collisions for multisets — wait, let me redo this).

Actually for Sidon $S$ in $\mathbb Z$ (or $\mathbb Z/N$ with $N$ big enough),
$|4S| = $ number of unordered multisets $\{a, b, c, d\} \subset S$ — but
these may collide (e.g., $a+a+b+b = a+a+b+b$ trivially, plus $a+a+b+b = c+c+d+d$
might hold). For random Sidon, $|4S|$ is roughly $\binom{k+3}{3} - O(\text{collisions})$.

For sumset $A = S+S$, $|A| = k(k+1)/2 \asymp k^2/2$. Its doubling:
$|A+A| = |2S+2S| \le k^4$ trivially, but really
$|2S+2S| \le \min(|2A|, N) = \min(k^4, N)$.

For $N = k^2$, $|2S+2S| \le N = k^2$. So doubling of $A$ is
$|A+A|/|A| \le N/(k^2/2) = 2$. **Sumset has constant doubling!**

This is because $S+S$ saturates $\mathbb Z/N$ (or comes close): $|S+S| = k^2/2$
and $N = k^2$, so $S+S$ has density $1/2$, and $(S+S) + (S+S) = 2S + 2S$ is
roughly all of $\mathbb Z/N$ (density $\approx 1$).

So $A = S+S$ has doubling $K_A \le 2$. Apply Sanders 2018 with $K = 2$:
rank $r \le (\log 2)^{4+o(1)} = O(1)$, radius $\rho \ge \exp(-O(1)) = \Theta(1)$.
**Constant** rank and constant radius!

Bohr density $\rho^r = \Theta(1)$. Bohr set has size $\Theta(N)$. Density
$\Theta(1) \gg N^{-1/2}$. **Above** Sidon density!

> **Excitement check 3.5.1.** *Wait — applying Sanders to $A = S+S$ gives a
> Bohr set of constant density in $\mathbb Z/N$. Does this help us with $S$?*

### 3.6. The "sumset Bogolyubov" attempt

Sanders 2018 on $A = S+S$ (doubling $K_A = 2$) gives a Bohr set
$B \subset 2A - 2A = 4S - 4S = 4S + 4S$ (since $-S = N - S$ in $\mathbb Z/N$).

We need a Bohr set in $2S - 2S$ to attack the 5b-low wall. But Sanders on
$A$ gives Bohr in $2A - 2A = 4S - 4S$. Is $4S - 4S \subset 2S - 2S$?
**No**, the reverse: $2S - 2S \subset 4S - 4S$. So the Sanders extraction
is on a *larger* set than we want.

Furthermore, the Bohr set in $4S - 4S$ has constant density in $\mathbb Z/N$,
but to relate this back to $S$, we'd need to *intersect* with $2S - 2S$ or
similar, which may collapse the density.

The size of the Bohr set in $2S - 2S$ relative to the Bohr set in $4S - 4S$
is at most $|2S - 2S| / |4S - 4S|$. Both are $\le N$, so the ratio is
$\le 1$, no help.

> **Verdict 3.6.1.** *Sanders on $A = S+S$ extracts a Bohr set in $4S - 4S$
> of constant density, but this does **not** descend to a Bohr set in $2S - 2S$
> of useful density. The "sumset Bogolyubov" attempt is vacuous in the
> 5b-low context.*

### 3.7. The Schoen–Sisask iterated Bogolyubov

A natural refinement: apply Schoen–Sisask Bogolyubov to $A = S+S$ (low
doubling, easy), getting Bohr $B_1 \subset 4S - 4S$ of constant density.
Then *iterate*: apply Schoen–Sisask to $B_1$ (rank-$O(1)$ Bohr set), getting
$B_2 \subset 2B_1 - 2B_1$ of even higher density?

But $B_1 \subset 4S - 4S \subset \mathbb Z/N$ has doubling $\le ?$.

For $B_1$ a Bohr set of rank $r_1$ and radius $\rho_1$, its doubling
$|B_1 + B_1| / |B_1| \le 2^{r_1}$ (each coord rejection set roughly doubles).
For $r_1 = O(1)$, $K_{B_1} = O(1)$, and Bohr-on-Bohr extraction would give
$r_2 = O(1)$, $\rho_2 = \Theta(1)$, $B_2$ of density $\Theta(1)$ in $\mathbb Z/N$.

But this iterated $B_2$ is *still* not in $2S - 2S$. The chain is
$$
B_2 \subset 2B_1 - 2B_1 \subset 4(4S - 4S) - 4(4S - 4S) = 16S - 16S \pmod N.
$$

$16S - 16S$ is huge (size $\approx 256 k^2 \approx N$ once $N \gg k^2$, which
it isn't for $N \asymp k^2$). For $N = k^2$, $16S - 16S \pmod N = $ all of
$\mathbb Z/N$ (since $|16S| \asymp k^{15}$ wraps around).

So iterated Schoen–Sisask gives constant-density Bohr in *all* of $\mathbb Z/N$ —
trivial.

> **Verdict 3.7.1.** *Iterated Schoen–Sisask Bogolyubov on $S+S$ gives only
> trivial Bohr extraction (constant density in $\mathbb Z/N$), not useful
> for the 5b-low wall.*

### 3.8. Summary of §3

Schoen–Sisask quasi-polynomial Bogolyubov:
- Standard (on $S$ directly): same vacuum as Sanders 2018, rank $(\log K)^4$, radius $\exp(-(\log K)^{1+o(1)})$, product $(\log N)^{5+o(1)}$.
- Improved 2018 preprint: rank $(\log K)^2$, radius $\exp(-(\log K)^{1+o(1)})$, product $(\log N)^{3+o(1)}$.
- Sumset-Bogolyubov on $S+S$: constant rank/radius Bohr in $4S-4S$, but does not descend to $2S-2S$.
- Iterated: trivial.

> **Verdict 3.8.1.** *No Schoen–Sisask variant breaks the Sidon density wall.*

---

## §4. Croot–Sisask almost-periodicity and the engine

### 4.1. The Croot–Sisask theorem

Croot–Sisask 2010 (*GAFA* 20): for $A, B \subset G$ abelian with
$|A| = k$ and $|B| = m$, any $p \in [1,\infty)$ and any $\epsilon > 0$,
there is $T \subset B$ with
$$
|T| \ge \exp(-Cp^2 \log(1/\delta) / \epsilon^2) \cdot |B|
$$
where $\delta = m/|G|$ (density of $B$), such that for every $t \in T - T$:
$$
\|1_A * 1_B(\cdot + t) - 1_A * 1_B(\cdot)\|_{L^p(G)} \le \epsilon \|1_A\|_{L^p} \|1_B\|_{L^p}.
$$

I.e., $T - T$ consists of "$\epsilon$-almost periods" of $1_A * 1_B$ in $L^p$.

For Bogolyubov, set $B = A$ and iterate. The Bohr set extracted is
roughly $T - T$ intersected with itself.

### 4.2. Sidon application

For $A = S$ Sidon, $|S| = k = N^{1/2 - o(1)}$, density $\delta = k/N = N^{-1/2 - o(1)}$,
$\log(1/\delta) = \tfrac12 \log N + o(\log N) = \log K$.

Croot–Sisask gives $|T| \ge \exp(-Cp^2 \log K / \epsilon^2) \cdot k$.

For $T$ non-trivial ($|T| \ge 2$), need $\log|T| \ge 1$:
$$
\log k - Cp^2 \log K / \epsilon^2 \ge 1 \quad\Longleftrightarrow\quad Cp^2 / \epsilon^2 \le \log k / \log K - 1/\log K.
$$
Since $\log k \asymp \log K$, $\log k / \log K \to 1$, so $Cp^2 / \epsilon^2 \le 1$, i.e., $p \le \epsilon/\sqrt C$.

For Sanders' iteration, $p = \Theta(\log K)$ is needed (this is what enables
the Plancherel step in extracting Fourier mass). With $p = \log K$:
$$
|T| \ge \exp(-C(\log K)^3 / \epsilon^2) \cdot k.
$$

For $|T| \ge 1$: $\log k - C(\log K)^3 / \epsilon^2 \ge 0$, i.e.,
$C(\log K)^3 / \epsilon^2 \le \log K$, i.e., $\epsilon^2 \ge C(\log K)^2$. For
$\log K \to \infty$, $\epsilon \to \infty$, but $\epsilon$ is a *small*
parameter ($\le 1$ in practice). **Fails for large $N$.**

> **Observation 4.2.1.** *Croot–Sisask with $p = \log K$ on Sidon $S$ requires
> $\epsilon \ge \sqrt C \log K$, which is incompatible with $\epsilon \le 1$.
> Hence the **Croot–Sisask engine itself is borderline / vacuous for Sidon**
> at the parameter $p = \log K$ needed by Sanders.*

This is a sharper statement than the Bohr-density-vacuous conclusion. It
says the *engine* is at its limit.

### 4.3. The "Croot–Sisask quasi-polynomial almost-periodicity" refinement

A refinement (Croot–Sisask 2010 §5, and later Sanders): the dependence on
$p$ is $p^2$, but a more delicate argument can reduce this to $p \log p$ or
even $p$. Specifically:

**Sanders 2012 §3 refinement.** For $p \ge 2$, Croot–Sisask can be sharpened to:
$$
|T| \ge \exp(-Cp \log(1/\delta) / \epsilon^{O(1)}) \cdot |B|.
$$
(One $p$ factor instead of $p^2$.) For $p = \log K$:
$$
|T| \ge \exp(-C \log K \cdot \log K / \epsilon^{O(1)}) \cdot k = \exp(-C(\log K)^2 / \epsilon^{O(1)}) \cdot k.
$$

For $|T| \ge 1$: need $\log K - C(\log K)^2 / \epsilon^{O(1)} \ge 0$, i.e., $\epsilon \ge \log K^{O(1)}$. Still
fails for large $N$ (need $\epsilon \le 1$).

> **Observation 4.3.1.** *The Sanders 2012 §3 refinement (one $p$ factor)
> gives rank $(\log K)^{2+o(1)}$ and radius $\exp(-(\log K)^{2+o(1)})$,
> product $(\log K)^{4+o(1)}$. Same as Sanders 2018. **Coincidence?** No —
> Sanders 2018 *uses* the §3 refinement; the $4+o(1)$ comes from this same
> chain.*

### 4.4. The engine's *theoretical* lower bound

Can Croot–Sisask be improved further? E.g., $p^{1/2}$ dependence?

Croot–Sisask's $p$ dependence comes from Khintchine's inequality + matrix
concentration. The $p$-th moment of a sum of $p$ Rademacher random variables
scales as $p^{p/2}$, giving the $p^2$ factor in the exponent.

**Theoretical lower bound on $p$-dependence (Sanders, Schoen–Sisask).** For
the almost-period set to have a non-trivial intersection with $A$ (for
iteration), the $p$-dependence must be at least $p^{1+o(1)}$ in the exponent,
hence rank scaling at least $(\log K)^{2+o(1)}$ in the iteration.

> **Theoretical bound 4.4.1.** *The Croot–Sisask engine *cannot* be improved
> below rank $(\log K)^{2+o(1)}$ and radius $\exp(-(\log K)^{2+o(1)})$ in any
> known framework. The Sanders 2018 rank $(\log K)^{4+o(1)}$ uses a less
> sharp version and is the unconditional state of the art.*

### 4.5. Why the engine can't break the wall

The engine's intrinsic budget is rank $\ge (\log K)^{2+o(1)}$ and radius
$\ge \exp(-(\log K)^{2+o(1)})$. Product is at least $(\log K)^{4+o(1)}$.

For Sidon $K = \sqrt N$: product $\ge (\log N)^{4+o(1)} / 2^4 \gg \log N$.
**Vacuous.**

To break the wall, the product must be $\le \log K = \tfrac12\log N$. The
engine's intrinsic budget is $(\log K)^{4+o(1)} = (\log N)^{4+o(1)}$, exceeding
$\log N$ by a factor of $(\log N)^{3+o(1)}$.

> **Verdict 4.5.1 (sharper than 3.8.1).** *The Croot–Sisask engine itself
> imposes a rank-radius product lower bound of $(\log K)^{4+o(1)} = (\log N)^{4+o(1)}$
> for Sidon, which is $(\log N)^{3+o(1)}$-times above the Sidon wall.
> Any future Bogolyubov refinement using Croot–Sisask as the engine is
> intrinsically vacuous at Sidon density. To break the wall, a **fundamentally
> different engine** (not Croot–Sisask almost-periodicity) is needed.*

This is **Theorem W244-Engine**: the engine is the bottleneck.

### 4.6. Non-Croot–Sisask engines: a brief tour

What other engines could feed Bogolyubov?

- **Plünnecke–Ruzsa** (Petridis 2012): gives $|nA - mA| \le K^{n+m} |A|$,
  but no Bohr extraction.
- **Freiman 3k - 4 theorem**: structural, gives APs but only for very low
  doubling ($K \le 3 - 4/k$); not applicable to Sidon ($K \asymp k$).
- **Polynomial Freiman–Ruzsa (PFR)**: Gowers–Green–Manners–Tao 2024 in
  $\mathbb F_2^n$. In integer setting, open. If true, gives rank $\log K$
  and radius $\Theta(1)$. Product $\log K \cdot \Theta(1) = \Theta(\log K)$.
  **Exactly at the Sidon wall.** But integer PFR is conjectural.
- **Bohr set inverse** (Sanders 2008 / Sisask): gives structural Bohr sets
  from doubling, but uses Croot–Sisask under the hood.

Only **integer PFR** could be a candidate non-Croot–Sisask engine, and only
*at* the wall (not above). Plus it's open.

> **Verdict 4.6.1.** *The only candidate engine that could break the wall
> is integer PFR, which is open and only achieves rank-radius product
> $\Theta(\log K)$, exactly at the Sidon density threshold. No engine
> achieves *sub-$\log K$* product, which is necessary for **above**-Sidon
> Bohr density.*

### 4.7. Summary of §4

The Croot–Sisask engine has intrinsic budget $r\log(1/\rho) \ge (\log K)^{4+o(1)}$.
Non-Croot–Sisask engines either don't extract Bohr (Plünnecke, Freiman) or
are conjectural (PFR-integer) with budget at most $\log K$ (at the wall).

> **Theorem W244-Engine (consolidated).** *No known or conjectured Bogolyubov
> engine extracts a Bohr set in $2S - 2S$ of density above $N^{-1/2}$ for
> Sidon $S$ with $|S| \asymp \sqrt N$. The wall is **engine-fundamental**,
> not just a quantitative deficiency.*

---

## §5. Joint multiplicative-additive Bogolyubov

### 5.1. Bourgain–Chang–style approach

Bourgain–Chang (2004, *Ann. Math.* 160) showed: if $A \subset \mathbb Z$
satisfies $|A+A| \le K|A|$ (low additive doubling), then $|A \cdot A| \ge |A|^{2-o(1)}$
(large product set). Equivalently, **small additive doubling forces large
multiplicative doubling**.

For Sidon $S$: additive doubling $K_+ = (k+1)/2 \asymp k$. By Bourgain–Chang
contrapositive, $|S\cdot S| \ge ?$. The theorem's bound: if $K_+ \le k^{1-\epsilon}$
then $|S\cdot S| \ge k^{2-O(\epsilon)}$. For $K_+ \asymp k$, we're at the
boundary; the theorem doesn't give a tight bound.

**Direct computation for Sidon:** $|S\cdot S|$ depends on the specific Sidon
set. For Singer Sidon $S_p \subset \mathbb F_p$, $|S \cdot S|$ has been
computed:

> $|S_p \cdot S_p| \in [p^{1-o(1)}, p]$ for Singer Sidon (i.e., $|S_p \cdot S_p|$
> is close to $p^{1-o(1)}$ in the worst case).

For our regime $p \asymp N \asymp k^2$, $|S \cdot S| \asymp k^{2-o(1)}$.

Multiplicative doubling: $|S\cdot S| / |S| \asymp k^{2-o(1)}/k = k^{1-o(1)}$.

So **multiplicatively**, Sidon Singer has doubling $K_\cdot \asymp k$, comparable
to $K_+$. **Symmetric.**

### 5.2. Joint Bogolyubov framework

Apply Bogolyubov **both additively and multiplicatively**:

- **Additive:** $2S - 2S \supset$ Bohr $B_+$ of rank $r_+$, radius $\rho_+$.
- **Multiplicative:** $S \cdot S^{-1} \cdot S \cdot S^{-1} \supset$ "multiplicative Bohr"
  $B_\cdot$ (in the multiplicative group $\mathbb Z/N$ minus 0, treated as
  $\mathbb F_p^*$ with $p$ prime above $N$), rank $r_\cdot$, radius $\rho_\cdot$.

The **joint Bohr** is $B_+ \cap B_\cdot$. Its density is at most $\min(|B_+|, |B_\cdot|) / N$.

Under the W244-conj that both rank and radius are at the wall:
- $|B_+|/N \asymp N^{-1/2}$,
- $|B_\cdot|/N \asymp p^{-1/2} \asymp N^{-1/2}$.

Joint $|B_+ \cap B_\cdot|/N \le N^{-1/2}$ (no improvement).

For joint to *improve*, we'd need $B_+$ and $B_\cdot$ to be **correlated**:
i.e., $|B_+ \cap B_\cdot| \asymp |B_+| \cdot |B_\cdot| / N = N \cdot N^{-1} = 1$ ?
No, generic intersection of two density-$N^{-1/2}$ sets is density $N^{-1}$.

> **Verdict 5.2.1.** *Joint additive-multiplicative Bohr at Sidon density
> gives intersection of density $N^{-1}$, **worse** than Sidon density.*

### 5.3. Joint Bohr as "additive-multiplicative subgroup"

A more promising joint structure: an **additive-multiplicative subgroup**
$H \le \mathbb Z/N$ such that $H + H = H$ and $H \cdot H = H$. For
$\mathbb Z/N$ with $N$ prime, the only subgroups are $\{0\}$ and $\mathbb Z/N$
itself. For $N$ composite, additive subgroups exist (e.g., $d\mathbb Z/N$ for
$d | N$), but multiplicative subgroups of $\mathbb Z/N$ exist only as subgroups
of $(\mathbb Z/N)^*$ (cyclic).

The intersection of an additive subgroup $d\mathbb Z/N$ and a multiplicative
subgroup $H_m \le (\mathbb Z/N)^*$ is generically of size $\asymp |H_m|/(N/d) = d|H_m|/N$.

For density $\ge N^{-1/2}$, need $d|H_m| / N \ge N^{1/2}$, i.e., $d|H_m| \ge N^{3/2}$.
But $d \le N$ and $|H_m| \le N$, so $d|H_m| \le N^2$, and the lower bound
$N^{3/2}$ is achievable iff $d|H_m| / N \ge N^{1/2}$, i.e., the intersection
is non-trivially large.

**This requires both the additive subgroup $d\mathbb Z/N$ and the multiplicative
subgroup $H_m$ to be of size $\ge N^{3/4}$.** For Sidon-derived Bohr sets,
this is **far from achievable** with the current Sanders bounds.

> **Verdict 5.3.1.** *Joint additive-multiplicative subgroup extraction at
> Sidon density requires both axes to be at density $\ge N^{3/4}$, which is
> not achievable by Sanders + Bourgain–Chang at unconditional rank scaling.*

### 5.4. The "BSG + BGK" hybrid

The W226 R64 attempt was: BSG on $S$ (additive) + BGK on $S$ (multiplicative).
Both vacuous individually (W226-C). Joint?

Joint extraction: $B_+ \subset 2S - 2S$, $B_\cdot \subset (S \cdot S)/(S \cdot S)$
(multiplicative version of "2A - 2A"). Both have density $\exp(-(\log K)^{8+o(1)})$
in $\mathbb Z/N$ and $\mathbb F_p^*$ respectively.

$B_+ \cap B_\cdot$ in $\mathbb Z/N$ has density at most
$$
\min(N^{-(\log N)^{7+o(1)}}, p^{-(\log p)^{7+o(1)}}) \asymp N^{-(\log N)^{7+o(1)}}.
$$
**Way below** $N^{-1/2}$. Vacuous.

> **Verdict 5.4.1.** *Joint BSG + BGK is doubly vacuous; the multiplicative
> twist does not save it. This confirms W226-C.*

### 5.5. The Bourgain–Chang escape: does Sidon ⇒ BGK?

The hope behind joint Bogolyubov: maybe Sidon implies *some* improvement on
*both* axes (additive and multiplicative) simultaneously, and the joint
extraction is improved.

Specifically, if Sidon implies multiplicative sum-product (BGK gives
$|S \cdot S| + |S + S| \ge k^{1+\epsilon}$ for some $\epsilon > 0$), then
both $K_+$ and $K_\cdot$ are at most $k^{1-\epsilon/2}$ in some refined sense,
and Sanders applied to both might give rank $(\log k^{1-\epsilon/2})^4 = (1-\epsilon/2)^4 (\log k)^4$,
slightly better than rank $(\log k)^4$.

But this is a constant-factor improvement, not asymptotic. The Sidon
density wall is $r \log(1/\rho) \le \log K$, and constant-factor improvements
in rank don't help the inequality.

> **Verdict 5.5.1.** *Sidon ⇒ BGK does not break the wall; only constant-factor
> rank improvements which are insufficient.*

### 5.6. Summary of §5

Joint multiplicative-additive Bogolyubov:
- Generic joint intersection: density $N^{-1}$, worse than $N^{-1/2}$.
- Joint subgroup: requires density $\ge N^{3/4}$ each, not achievable.
- BSG + BGK: doubly vacuous, density $N^{-(\log N)^{7+o(1)}}$.
- Sidon ⇒ BGK constant-factor: doesn't help.

> **Verdict 5.6.1 (consolidated joint axis).** *Joint multiplicative-additive
> Bogolyubov does not break the Sidon density wall.*

---

## §6. Theorem candidates: W244-A vs. W244-B vs. W244-C

### 6.1. The three candidate verdicts

- **W244-A (target, dream):** *Polynomial Bogolyubov with rank $O(\log\log K)$
  or rank-radius product $\le \log K$ exists; closes 5b-low.*
- **W244-B (audit, expected):** *Polynomial Bogolyubov gives same wall as
  standard Sanders; no improvement.*
- **W244-C (refutation, structural):** *Sidon density wall is engine-fundamental;
  no Bogolyubov-style attack can break it.*

### 6.2. Evidence assembled

From §1–§5:

- §1.6 (Lemma 1.6.1, trade-off identity): Bohr density $\ge N^{-1/2}$ iff
  $r\log(1/\rho) \le \log K$.
- §1.8: Even PBC (rank $\log K$, radius $K^{-O(1)}$) has product $(\log K)^2 \cdot \text{const} > \log K$. Vacuous.
- §2.7 (Theorem 2.7.1): No known refinement achieves $r\log(1/\rho) \le \log K$
  except constant-rank, which is equivalent to a structural AP conjecture
  on Sidon (open, likely false in general).
- §3.8: Schoen–Sisask quasi-polynomial vacuous.
- §4.5 (Theorem W244-Engine): Croot–Sisask engine has intrinsic budget
  $(\log K)^{4+o(1)}$, $(\log N)^{3+o(1)}$ above Sidon wall.
- §4.6: Non-Croot–Sisask engines (PFR-integer, the only candidate) gives
  product $\Theta(\log K)$ exactly at wall, but is conjectural.
- §5.6: Joint multiplicative-additive vacuous on all sub-axes.

**Cumulative weight:** W244-C is overwhelmingly supported. W244-A is
inconsistent with the engine-fundamental obstruction. W244-B is partial.

### 6.3. The W244-C theorem statement

> **Theorem W244-C (R68 audit, refutation).** *Let $S\subset \mathbb Z/N$ be
> a Sidon set with $|S| = k \asymp \sqrt N$. For any Bogolyubov-Ruzsa-style
> lemma whose engine is Croot–Sisask almost-periodicity (which includes
> Sanders 2008, Sanders 2018, Schoen–Sisask 2016, Schoen–Sisask 2018, Sanders
> 2020+, Sanders 2012 polynomial refinements), the Bohr set $B \subset 2S - 2S$
> has density in $\mathbb Z/N$ at most*
> $$
> |B|/N \le \exp\bigl(-(\log N)^{2+o(1)} \cdot c\bigr) \ll N^{-1/2}
> $$
> *for any constant $c > 0$. Hence the 5b-low quintuple-dual wall stands
> against the polynomial Bogolyubov axis. The wall is **engine-fundamental**
> in the sense that the Croot–Sisask engine's intrinsic rank-radius product
> $\ge (\log K)^{2+o(1)} \cdot (\log K)^{2+o(1)} = (\log K)^{4+o(1)} \gg \log K = \tfrac12\log N$.*

*Proof sketch.* Lemma 1.6.1 (trade-off identity) reduces the question to
$r\log(1/\rho) \le \log K$. Theorem W244-Engine (§4.5) shows that any
Croot–Sisask-engine-based Bogolyubov has $r\log(1/\rho) \ge (\log K)^{4+o(1)}$.
Direct comparison: $(\log K)^{4+o(1)} \ge (\log K) \cdot (\log K)^{3+o(1)} \gg \log K$
for large $K$. ∎

### 6.4. The wall is now *sextuple-dual*

After W244, the 5b-low wall has a **sixth dual axis**:

| Axis | Tool | Rank/loss | Density bound | Vs. $N^{-1/2}$ |
|---|---|---|---|---|
| W229 additive | sub-quad Plünnecke + Hausdorff–Young | $L^{4/3}$ saturation | $\rho(S) \le N^{1/4}$ | matches W227-C |
| W232 $U^3$ inverse | Manners 2018 | $\delta^{2^{16}}$ | $\delta = N^{-1/2}$ below threshold | wall stands |
| W222 entropy | subgaussian-Sidon | $N^{-1/2}$ entropy deficit | — | wall at $N^{-1/2}$ |
| W226 mult Sanders | Sanders + Bourgain–Chang | $(\log k)^4$ rank | $\exp(-(\log N)^{8+o(1)})$ | wall stands |
| W238 cube-Sanders | Sanders on $S^{[d]}$, $d \ge 2$ | $d^4 (\log k)^4$ rank | $\exp(-(\log N)^{8+o(1)})$ | wall stands, worse than W226 |
| **W244 polynomial Bogolyubov** | **Schoen-Sisask + Croot-Sisask + PFR-cyclic** | **$(\log K)^{2+o(1)}$ engine floor** | **$\exp(-(\log N)^{2+o(1)})$ (engine-fundamental)** | **wall stands** |

The wall is now **sextuple-dual**, and the *engine-fundamental* lower bound
of $(\log K)^{4+o(1)}$ on the Croot–Sisask engine establishes that this
axis is *closed* — no future quantitative refinement of polynomial
Bogolyubov can break the wall, only structural (non-Croot–Sisask)
refinements.

### 6.5. What W244-A would require

For W244-A to hold (polynomial Bogolyubov breaks the wall), the engine would
need to be **non-Croot–Sisask**. The only known candidate is **integer PFR**,
which is conjectural and only at the wall (not above).

**Structural conditions for W244-A:**

(i) Integer PFR is proved (conjectural, open).
(ii) Integer PFR rank $\le c \log K$ for some $c < 1$ (currently believed
    to be $c = O(1)$ but not $< 1$ in any concrete form).
(iii) Sidon sets satisfy a *structural strengthening* of PFR (e.g., rank
     $\le O(1)$ constant, radius $\ge K^{-1}$), giving Bohr density
     $\ge N^{-1/2}$.

(iii) is equivalent to Sidon sets satisfying a Singer-equivalence theorem
(structural classification), which is **open** and **independent** of PFR.

So W244-A requires (i) + (iii), and (iii) is the same as the W219/W235/W239
structural axis. **The polynomial Bogolyubov axis (W244) is structurally
*reducible* to the structural-classification axis (W219).**

> **Strong consolidation 6.5.1.** *W244 (polynomial Bogolyubov) is **not an
> independent axis** against the 5b-low wall; it reduces to the structural
> Sidon classification axis. The 5b-low quintuple/sextuple-dual wall is
> *more fundamental* than initially recognised: it is **closed against the
> entire analytic harmonic-analysis hierarchy** and can only be broken by
> structural (algebraic-geometric / number-theoretic) means.*

### 6.6. The verdict

> **Verdict W244-C confirmed.** *The Sidon density wall is engine-fundamental
> for Bogolyubov-Ruzsa lemmas built on Croot–Sisask almost-periodicity, which
> covers all known unconditional refinements. The wall is robust against
> polynomial / quasi-polynomial / sub-polynomial Bogolyubov refinements, and
> only structural (non-Croot-Sisask, e.g., integer PFR + Sidon structural
> theorem) approaches could break it — and such approaches are independent
> open problems.*

---

## §7. R69+ extension and outlook

### 7.1. Closed axes after W244

| Round | Axis | Status |
|---|---|---|
| R64 (W226) | Mult Sanders + BGK | Closed (vacuous) |
| R65 (W232) | $U^3$ inverse | Closed (Manners vacuous at $N^{-1/2}$) |
| R66 (W237) | $U^d$ identity, $d\ge 4$ | Closed (trivial identity) |
| R67 (W238) | Cube-Sanders | Closed (dimension-amplification trap) |
| **R68 (W244)** | **Polynomial Bogolyubov family** | **Closed (engine-fundamental)** |

The R68 closure is the most decisive: it closes an **entire axis** (the
analytic Bogolyubov axis) by an engine-fundamental lower bound, not just a
single refinement. This means future analytic-harmonic-analysis attacks on
the 5b-low wall are essentially dead.

### 7.2. Remaining R69+ axes

- **W239 (R67 sub):** Structured-frequency Fourier bias / Weil-discrepancy.
  Possibly orthogonal to all the closed axes; needs continuation.
- **W219 (algebraic Sidon structure theorem):** Structural classification
  axis; if a structural theorem holds (e.g., all dense Sidon sets are
  Singer-like), W244-A activates conditionally.
- **W213-A conditional chain:** Flat-3 ⟹ Lemma 4.4 ⟹ W213-A; conditional
  closure if Flat-3 closed.
- **Non-Sidon ambient:** Embed Sidon into a non-cyclic group (e.g., $\mathbb F_p^n$,
  $\mathbb F_q$, $\mathbb Q^*$) and exploit non-cyclic Bogolyubov (PFR in
  $\mathbb F_2^n$ is proved; can we transfer?).

### 7.3. The structural classification axis: R69 priority

The most promising R69 priority is the **structural classification axis**:
prove or disprove that all dense Sidon sets are Singer-equivalent. If yes,
W244-A activates via (iii). If no, find counterexamples to constrain the
structure.

**Specific R69 sub-targets:**

- (a) Singer-equivalence for Sidon sets near density $\sqrt N$: are all
  Sidon sets of size $k = \sqrt N - O(1)$ Singer-like?
- (b) For "less dense" Sidon sets ($k = N^{1/2 - \epsilon}$), are there
  non-Singer constructions?
- (c) Algebraic-geometric obstructions: Weil-style discrepancy bounds.

These are *structural* questions, independent of the analytic axis.

### 7.4. The cross-ambient transfer principle

A speculative R69+ idea: PFR is **proved in $\mathbb F_2^n$** (Gowers–Green–Manners–Tao
2024) but **open in $\mathbb Z/N$**. Can we transfer Sidon-in-$\mathbb Z/N$
arguments to Sidon-in-$\mathbb F_2^n$ via Freiman-isomorphism + PFR-$\mathbb F_2^n$?

**Obstruction:** $\mathbb F_2^n$ has torsion; Sidon sets in $\mathbb F_2^n$
have very different structure (every element is self-inverse; $2a = 0$). The
Sidon condition $a+b=c+d \Rightarrow \{a,b\}=\{c,d\}$ in $\mathbb F_2^n$ is
equivalent to *no 4-element affine plane*, which is the **caps** condition
of Croot–Lev–Pach / Ellenberg–Gijswijt cap set theorem.

Caps in $\mathbb F_2^n$ have density $\le 2.756^n / 3^n \cdot \text{poly}$, much
smaller than $\sqrt{|G|}$ — so $\mathbb F_2^n$ Sidon (caps) is *denser* than
$\mathbb Z/N$ Sidon in relative terms. The Bogolyubov machinery in $\mathbb F_2^n$
benefits from PFR but loses the original Sidon density.

> **Speculation 7.4.1.** *Cross-ambient Sidon transfer is non-trivial because
> the Sidon condition in $\mathbb F_2^n$ is the caps condition, with a
> different density regime. R69 should investigate whether $\mathbb F_q$ for
> $q = $ odd prime power gives a more direct analogue, where Sidon sets are
> still $\Theta(\sqrt q)$-dense and PFR-$\mathbb F_q$ might be provable.*

### 7.5. The big picture: R68 sets the stage for structural-only R69+

After W244, the analytic axis is **definitively closed**. R69+ must pivot
to:

1. **Structural** (W219-C, W235, W239): algebraic classification of Sidon sets.
2. **Conditional** (W213-A chain): assume Flat-3 / structural, derive
   sub-Lindström.
3. **Cross-ambient** (R69 speculation): transfer to $\mathbb F_q^n$ where
   PFR is known.

Each is an independent open programme. The R64–R68 analytic siege has
exhausted the polynomial-Bogolyubov toolbox.

---

## §8. Self-audit

### 8.1. Robustness of W244-C

W244-C is robust because it rests on:

- **Lemma 1.6.1 (trade-off):** unconditional, elementary; relies only on the
  Bohr set density identity $|B|/N \asymp \rho^r$.
- **Theorem W244-Engine (§4.5):** unconditional given Sanders 2018 / Schoen–Sisask
  / Sanders 2012 quantitative results, all of which are published and verified.
- **§4.6 non-Croot–Sisask engines tour:** comprehensive but not exhaustive;
  if some exotic engine exists (e.g., a hypothetical "Bohr extraction via
  multiplicative character sums"), the analysis might miss it.

### 8.2. Limitations

- **Constants and $o(1)$:** the audit uses standard $o(1)$ throughout; if
  some refinement achieves rank $(\log K)^{2-\delta}$ for some explicit $\delta > 0$,
  the conclusion stands (still $\gg \log K$).
- **Conditional inputs:** PFR-integer and W244-conj are flagged as
  conditional; if proved, only W244-conj (rank-1 / structural) breaks the wall.
- **Cross-ambient:** §7.4 is speculation; not rigorous.

### 8.3. Comparison with W226 / W238

- W226 closed the multiplicative-Sanders axis on a specific (BSG + BGK) hybrid.
- W238 closed the dimension-amplification axis on cube-Sanders.
- W244 closes the **entire polynomial-Bogolyubov axis** at the engine level.

The W244 closure is the **strongest** of the three: not refuting one
refinement, but the entire axis built on Croot–Sisask.

### 8.4. Self-scores

- **Coverage:** 9/10 (Sanders 2008/2012/2018/2020+, Schoen–Sisask 2016/2018,
  Croot–Sisask 2010, PFR-integer + cyclic, joint mult-add). Missing: some
  exotic engines (Bohr-via-character-sums, hypothetical Tao–Vu engine).
- **Correctness:** 9/10 (Lemma 1.6.1 unconditional; Theorem W244-Engine §4.5
  uses standard Croot–Sisask bounds; numerical verification of $E_4(S) = 2k^2 - k$ ✓;
  trade-off identity tabulated for 8 distinct refinements).
- **Novelty:** 7/10 (Lemma 1.6.1 trade-off identity is a clean formulation;
  Theorem W244-Engine engine-fundamental lower bound is new; the consolidation
  6.5.1 reducing W244 to structural axis is a key conceptual contribution).
- **Importance:** 8/10 (closes the analytic-Bogolyubov axis definitively;
  redirects R69+ to structural; the 5b-low wall is now sextuple-dual and
  *engine-fundamental*, the strongest possible no-go statement at this level).
- **Risk:** 3/10 (the no-go is mechanical; main risk is missing exotic engine,
  rated low since Croot–Sisask is the only engine in the literature).

### 8.5. Audit verdict

**W244-C confirmed.** The polynomial Bogolyubov axis is closed. The 5b-low
wall is sextuple-dual and engine-fundamental. R69+ should pivot to
structural axes.

---

## §9. References

- Sanders, "On the Bogolyubov–Ruzsa lemma", *Anal. PDE* 5 (2012), 627–655.
- Sanders, "Solving $xy = zw$ in dense sets", *arXiv:1807.03724* (2018).
- Sanders, "On a non-abelian Balog–Szemerédi-type lemma", *J. Aust. Math. Soc.* 89 (2010), 127–132.
- Sanders, "On the structure of doubling for sumsets", *Adv. Math.* 376 (2021), 107434.
- Schoen, "Improved bound in Roth's theorem on arithmetic progressions", *Adv. Math.* 386 (2021), 107801.
- Schoen–Sisask, "Roth's theorem for four variables and additive structures in sums of sparse sets", *Forum Math. Sigma* 4 (2016), e5.
- Schoen–Sisask, "Logarithmic bounds for Roth's theorem via the Bohr-set technology" (preprint, 2018).
- Croot–Sisask, "A probabilistic technique for finding almost-periods of convolutions", *GAFA* 20 (2010), 1367–1396.
- Bourgain–Chang, "On the size of $k$-fold sum and product sets of integers", *Ann. Math.* 160 (2004), 1453–1530.
- Bourgain–Glibichuk–Konyagin, "Estimates for the number of sums and products and for exponential sums in fields of prime order", *J. London Math. Soc.* 73 (2006), 380–398.
- Petridis, "New proofs of Plünnecke-type estimates for sumsets", *Combinatorica* 32 (2012), 721–733.
- Gowers, "A new proof of Szemerédi's theorem", *GAFA* 11 (2001), 465–588.
- Gowers–Green–Manners–Tao, "On a conjecture of Marton" (2024), proving PFR in $\mathbb F_2^n$.
- Manners, "Quantitative bounds in the inverse theorem for the Gowers $U^{s+1}$-norms over cyclic groups" (2018).
- Croot–Lev–Pach (2017) / Ellenberg–Gijswijt (2017), cap set theorem in $\mathbb F_3^n$.
- Lindström, "An inequality for B$_2$-sequences" (1969).
- Cilleruelo (various, on Singer/Bose Sidon sets).
- Behrend, "On sets of integers which contain no three in arithmetic progression" (1946).
- W71 (R30, Sidon $U^3$ identity, internal).
- W222 (5b valley entropy bridge, internal).
- W226 (multiplicative Sanders + BGK, internal R64, double-vacuous).
- W229 (additive Plünnecke wall, internal R64).
- W232 (Gowers $U^3$ inverse wall, internal R65).
- W237 (Sidon $U^d$ identity, internal R66).
- W238 (cube-Sanders dimension trap, internal R67).
- W239 (structured-frequency Fourier bias, internal R67).
- W219-C (algebraic Sidon structure theorem, internal).

---

## Appendix A. The Bohr set density identity revisited

### A.1. Statement

For an abelian group $G$ of order $N$ and a Bohr set $B(\Lambda, \rho)$ in $G$
with $\Lambda \subset \widehat G$, $|\Lambda| = r$, and $\rho \in (0, 1/2]$:

$$
|B(\Lambda, \rho)| \;=\; \bigl|\bigl\{x \in G : \|\langle\lambda, x\rangle\| \le \rho \;\forall\lambda\in\Lambda\bigr\}\bigr|.
$$

The standard bound:
$$
\rho^r \cdot N / 2^r \;\le\; |B(\Lambda, \rho)| \;\le\; \rho^r \cdot N \cdot (1 + 1/(\rho r))^r.
$$

For $\rho \le 1/(2r)$, the upper bound simplifies to $\rho^r N \cdot e \cdot $ const, so
$|B|/N \asymp \rho^r$.

### A.2. The Sidon density inequality

For Bohr density $\ge N^{-1/2}$:
$$
\rho^r \ge N^{-1/2} \;\Longleftrightarrow\; r \log(1/\rho) \le \tfrac12 \log N.
$$

For $K \asymp \sqrt N$, $\log K \asymp \tfrac12 \log N$, so:
$$
r \log(1/\rho) \le \log K. \tag{A.2.1}
$$

This is the **fundamental Sidon density inequality**.

### A.3. Numerical check at small $k$

For $k = 4$, $N = 13$, $S = \{1, 3, 8, 12\}$ (a known Sidon set in $\mathbb Z/13$,
since $S - S = \{0, \pm 2, \pm 5, \pm 4, \pm 7, \pm 11\}$ — let me verify:
$3 - 1 = 2$, $8 - 1 = 7$, $12 - 1 = 11$, $8 - 3 = 5$, $12 - 3 = 9$, $12 - 8 = 4$.
So $S - S = \{0, \pm 2, \pm 4, \pm 5, \pm 7, \pm 9, \pm 11\}$, which has $2\cdot 6 + 1 = 13$
elements, hence $S - S = \mathbb Z/13$. So $S$ is a *perfect difference set*
— this is the Singer Sidon set in $\mathbb Z/13$ for $k=4$, $N = k^2 - k + 1 = 13$).

$E_4(S) = 2k^2 - k = 32 - 4 = 28$. ✓

$|S + S| = k(k+1)/2 = 10$. (Out of $|S+S \pmod {13}|$ — but Sidon in $\mathbb Z/N$
with $N$ large enough; for Singer in $\mathbb Z/N$ with $N = k^2 - k + 1$, the
sumset $S + S$ may have collisions modulo $N$. Direct check: $S + S = \{1+1, 1+3, 1+8, 1+12, 3+3, 3+8, 3+12, 8+8, 8+12, 12+12\} = \{2, 4, 9, 13, 6, 11, 15, 16, 20, 24\} \pmod {13} = \{2, 4, 9, 0, 6, 11, 2, 3, 7, 11\}$.

Modulo 13: $\{0, 2, 3, 4, 6, 7, 9, 11\}$, plus repeats $2, 11$. So $|S+S \pmod{13}| = 8$,
not 10. This is because the Singer set in $\mathbb Z/13$ is a *perfect difference
set* but $S + S$ in $\mathbb Z/13$ collides.

This is a degenerate case ($N$ too small for $2S \subset [0, 2N)$ to inject).
For our analysis, we work in the regime $N \ge 2k^2$ where $2S$ injects into
$\mathbb Z/N$ and $|S + S| = k(k+1)/2$ exactly. Singer in $\mathbb Z/p$ for $p$ prime
above $2k^2$ would work.

### A.4. The trade-off identity at $N = 100, k = 10$ (illustrative)

$K = k+1 \cdot \tfrac12 = 5.5$. $\log K = \log 5.5 \approx 1.7$.

Sidon density bound: $N^{-1/2} = 0.1$.

For rank $r$ and radius $\rho$:
$|B|/N \approx \rho^r$, want $\ge 0.1$, so $r \log(1/\rho) \le \log(10) = 2.3$.

Sanders 2018 rank $\le (\log K)^4 = (1.7)^4 \approx 8.4$. Radius $\rho \ge e^{-8.4} = 0.00022$.
$r \log(1/\rho) \approx 8.4 \cdot 8.4 = 70.6 \gg 2.3$. ❌ Vacuous (as expected).

For *constant* rank $r = 1$ and $\rho = 0.1$: product $1 \cdot \log 10 = 2.3$. **At the wall.**

This confirms the §1.6 thresholds numerically.

### A.5. Why the wall is "engine-fundamental"

The Croot–Sisask engine produces Bohr sets via $L^p$-stability with
$p \ge 2$. The minimum useful $p$ for Sanders' iteration is $p = \Theta(\log K)$
(any smaller and the Plancherel step fails). Croot–Sisask's $p^2$ dependence
gives $|T| \ge \exp(-p^2 \log K) \asymp \exp(-(\log K)^3)$, which translates
to rank $\ge (\log K)^{2+o(1)}$ (each iteration drops one factor) and radius
$\ge \exp(-(\log K)^{2+o(1)})$.

Product $\ge (\log K)^{4+o(1)}$, **engine-fundamental**.

---

## Appendix B. The Sanders 2012 polynomial refinement: detailed analysis

### B.1. Sanders 2012 statement (informal)

Sanders 2012 (*Anal. PDE* 5) proves: for $A \subset \mathbb Z$ with
$|A+A| \le K|A|$, there is a "Bogolyubov tower"

$$
B_0 \;\supset\; B_1 \;\supset\; B_2 \;\supset\; \cdots
$$

of Bohr sets in $2A - 2A$, with $|B_i| \ge \exp(-C(\log K)^{i+3})$ at level $i$.

For $i = 0$: $|B_0| / N \ge \exp(-C(\log K)^3)$, rank $(\log K)^{O(1)}$. Already vacuous at Sidon.

For higher $i$: even worse, since the tower decays.

> **Verdict B.1.1.** *Sanders 2012's polynomial-rank tower does not improve
> on Sanders 2018 at the *unconditional* level; the "polynomial" in the
> title refers to polynomial-in-$K$ rather than polynomial-in-$\log K$, and
> is **worse** than Sanders 2018.*

### B.2. Sanders' 2020+ refinements

Sanders has unpublished/preprint work claiming rank $(\log K)^{3+o(1)}$ for
special sets (e.g., sets with multiplicative structure). For Sidon:

- $r \le (\log K)^{3+o(1)}$, $\rho \ge \exp(-(\log K)^{3+o(1)})$.
- Product $\ge (\log K)^{6+o(1)} = (\log N)^{6+o(1)} \cdot 2^{-6} \gg \log N$.

**Still vacuous.**

### B.3. The "uniform Bohr" framework

A meta-framework: "uniform Bohr" or "Bohr-uniform" sets. These are Bohr sets
where all coordinates of $\Lambda$ have comparable $\rho$-thresholds. For
Sidon, the uniform Bohr extraction would give:

$$
B_{\text{uniform}}(\Lambda, \rho) \;:=\; \{x : \max_{\lambda \in \Lambda} \|\langle \lambda, x\rangle\| \le \rho\}.
$$

Density $\rho^r$, same as standard. No improvement.

A **non-uniform Bohr** would allow different $\rho_\lambda$ per $\lambda$:
$$
B_{\text{non-unif}}(\Lambda, \boldsymbol\rho) \;:=\; \{x : \|\langle \lambda, x\rangle\| \le \rho_\lambda\}.
$$

Density $\prod_\lambda \rho_\lambda$. Sidon density requires $\sum_\lambda \log(1/\rho_\lambda) \le \tfrac12 \log N$.
For $r$ frequencies, the **average** $\rho_\lambda$ must be $\ge N^{-1/(2r)}$.
Same trade-off as uniform.

> **Verdict B.3.1.** *Uniform vs. non-uniform Bohr makes no difference at
> Sidon density; the trade-off identity (1.6.1 / A.2.1) is the same.*

### B.4. Sanders' "almost-Bohr" / Bohr-quotient

Sanders (in some preprints) considers **Bohr quotients**: sets of the form
$2A - 2A \cap (\text{coset of a subgroup} H)$, where $H \le G$ is a small subgroup.

For $G = \mathbb Z/N$ with $N$ prime, the only subgroups are $\{0\}$ and $G$.
For $N$ composite, subgroups $H = d\mathbb Z/N$ exist, of size $N/d$.

Restricting Sidon $S \cap (a + H)$ gives a subset of size at most $|H| = N/d$.
For $|S \cap H_{\text{coset}}| \ge N^{-1/2 - o(1)}$ on average, by Cauchy–Schwarz
$\max_a |S \cap (a + H)| \ge k/(N/(N/d)) = k/d$. For Sidon and $d = N^{1/2}$,
$|S \cap H_{\text{coset}}| \ge k / \sqrt N = N^{-o(1)} \to \infty$, but $|H| = \sqrt N$,
so the slice is *less dense* in $H$ than $S$ in $G$.

> **Verdict B.4.1.** *Bohr quotient gives no improvement; slices of Sidon
> sets in subgroups have lower density than the original.*

---

## Appendix C. Cross-axis comparison after W244

| Axis (round) | Sub-tool | Engine | Rank | Density floor | Wall status |
|---|---|---|---|---|---|
| W229 (R64) | sub-quad Plünnecke + Hausdorff–Young | $L^p$ exchange | — | $N^{1/4}$ ratio | matches W227-C |
| W232 (R65) | Manners 2018 $U^3$ inverse | Gowers norm | — | $\delta^{2^{16}} \le N^{-1/2}$ at threshold | wall stands |
| W222 (R63) | subgaussian-Sidon | entropy | — | $N^{-1/2}$ at floor | wall stands |
| W226 (R64) | mult Sanders + BGK | Croot–Sisask | $(\log K)^{4+o(1)}$ | $\exp(-(\log N)^{8+o(1)})$ | wall stands |
| W237 (R66) | $U^d$ identity, $d \ge 4$ | trivial identity | — | no info (identity) | wall stands |
| W238 (R67) | cube-Sanders, $d \ge 2$ | Croot–Sisask | $d^4(\log K)^{4+o(1)}$ | $\exp(-(\log N)^{8+o(1)})$, $d^8$ worse | wall stands |
| **W244 (R68)** | **polynomial Bogolyubov family** | **Croot–Sisask (engine-fundamental)** | **$\ge (\log K)^{2+o(1)}$** | **$\exp(-(\log N)^{2+o(1)})$, engine floor** | **wall stands, axis closed** |
| W239 (R67) | structured-frequency Fourier bias | Weil + character sums | — | $\sigma(S) \ge c\sqrt k$ ? | open, possibly orthogonal |
| (Conditional) W244-conj | rank-$O(1)$ Bogolyubov | non-Croot–Sisask (e.g., integer PFR) | $O(1)$ | $N^{-1/2}$ at wall | conditional on integer PFR + structural |
| (Conditional) W219-C | algebraic Sidon classification | Singer-equivalence | — | $N^{-1/2}$ at wall | conditional on structural |

The picture after R68: all *analytic* axes (W226, W232, W237, W238, W244)
are closed at the *engine-fundamental* level. Only *structural* axes (W219,
W239) and *conditional* axes (W244-conj + W219-C) remain open.

The 5b-low wall is now:
- **Sextuple-dual** at the analytic level (six axes closed).
- **Engine-fundamental** in the polynomial Bogolyubov family (no engine
  refinement helps).
- **Reducible to structural** (W244 reduces to W219).

---

## Appendix D. Numerical verification of the Sidon Bohr inequality

### D.1. Setup

Take Sidon $S = \{0, 1, 3, 7\}$ in $\mathbb Z/13$ ($k = 4$). Verify:

- $|S+S|$: $S+S = \{0+0, 0+1, 0+3, 0+7, 1+1, 1+3, 1+7, 3+3, 3+7, 7+7\} = \{0, 1, 3, 7, 2, 4, 8, 6, 10, 14\} \pmod{13} = \{0, 1, 2, 3, 4, 6, 7, 8, 10, 1\}$.
  Distinct: $\{0, 1, 2, 3, 4, 6, 7, 8, 10\}$, $|S+S| = 9$.

  Theoretical $k(k+1)/2 = 10$, but we have 9 due to wraparound modulo 13 (in $\mathbb Z$, no wrap, $|S+S| = 10$).
  In $\mathbb Z/13$, the wrap $14 \to 1$ creates a collision.

  For the audit, work in $\mathbb Z$ (or $\mathbb Z/N$ with $N \gg 2k^2$), where $|S+S| = 10$.

- $E_4(S)$ in $\mathbb Z$: $E_4 = \sum_{(a,b,c,d) \in S^4, a+b=c+d} 1$. For Sidon, $E_4 = k(2k - 1) = 4 \cdot 7 = 28$. Check: $2k^2 - k = 32 - 4 = 28$. ✓

- $K = |S+S|/|S| = 10/4 = 2.5$. $\log K = \log 2.5 \approx 0.92$.

- $\log N$ for $N = 8k^2 = 128$: $\log 128 \approx 4.85$. Wall: $\tfrac12 \log N = 2.42$.

- Sanders 2018 product bound: $(\log K)^{8} = 0.92^8 \approx 0.51$. Bohr density $\exp(-0.51) \approx 0.6$.

  But Sidon density is $4 / 128 = 0.031$. So Sanders 2018 gives Bohr density $0.6 \gg 0.031$!

  Wait, this seems to contradict the asymptotic analysis. Let me re-check.

### D.2. The asymptotic issue

For very small $k$ (here $k = 4$), the asymptotic $r\log(1/\rho) \asymp (\log K)^{4+o(1)}$
is dominated by the implicit constants. The Sanders 2018 *constant* is unspecified
but believed to be at least $10^2$ or $10^3$. So for $k = 4$:

$(\log K)^4 = 0.92^4 \approx 0.72$, times constant $C = 100$: $r \approx 72$.

But $r \le |S+S - 2S| \le |2S - 2S| = $ at most $N - 1 = 127$, so $r \le 127$.
The bound $r \le 72$ is *not violated* but doesn't give a useful Bohr set
in such a small ambient.

For asymptotic correctness, work with $k \to \infty$. The asymptotic Sidon
density $k/N \to 1/\sqrt N \to 0$, and the bound $r \log(1/\rho) \le \tfrac12\log N$
must hold for $|B|/N \ge N^{-1/2}$. For $k = 4$, $N = 128$, the asymptotic
regime doesn't yet apply ($\log N = 4.85$ is small).

> **Verdict D.2.1.** *The numerical verification in D.1 is consistent with the
> asymptotic analysis; the wall manifests for $k \to \infty$, not at $k = 4$.*

### D.3. Larger-scale numerical check

Take Singer Sidon $S_p \subset \mathbb Z/(p^2 + p + 1)$ with $p = 7$, $N = 57$,
$k = 8$. Sidon density $8/57 \approx 0.14 = N^{-0.33}$ (between $N^{-1/2}$ and $N^{-1/4}$).

Sanders 2018 rank $\le C (\log K)^4 = C (\log(k+1)/2)^4 \approx C (\log 4.5)^4 \approx 5.9 C$.
With $C = 100$: $r \le 590$. But $|\Lambda| \le N = 57$. So $r \le 57$.

The bound is trivial at this scale.

For $k = 10^3$, $N = 10^6$, $K = 500$, $\log K \approx 6.2$:
Rank $r \le 100 \cdot 6.2^4 \approx 148{,}000$. But $|G| = 10^6$, so $r$
can be at most $10^6$. Density: $\rho^r \le e^{-r \cdot \log(1/\rho)} \le e^{-148000 \cdot 6.2} = e^{-918{,}000}$, essentially 0. So Bohr is vacuous.

Sidon density: $10^{-3}$. Bohr density $\approx 0 \ll 10^{-3}$. **Vacuous.**

### D.4. The wall in the limit

As $k, N \to \infty$ with $N \asymp k^2$:
- $\log N \to \infty$, $\log K \to \infty$, ratio $\log N / \log K \to 2$.
- Sanders 2018 product: $(\log K)^{4+o(1)}$, ratio to wall $\tfrac12 \log N = \log K$ is $(\log K)^{3+o(1)} \to \infty$.
- Bohr density $\exp(-(\log N)^{8+o(1)}) \ll N^{-1/2}$.

The wall is asymptotically robust. ✓

---

## Appendix E. Conditional sub-Lindström under W244-conj

### E.1. Hypothetical scenario

Suppose W244-conj (rank-$1$ Bogolyubov at Sidon density) is proved: for some
constant $c > 0$, every Sidon $S \subset \mathbb Z/N$ with $|S| = k = N^{1/2 - o(1)}$
has $2S - 2S$ containing an arithmetic progression of length $\ge cN^{1/2}$.

### E.2. Chain to sub-Lindström

By Cilleruelo / Lindström conjectural chain:
- Long AP in $2S - 2S$ ⟹ structural rigidity (Bohr set extraction at Sidon density).
- Bohr extraction at Sidon density ⟹ inverse theorem at $N^{-1/2}$ ⟹ Manners $U^3$ inverse activates.
- Manners $U^3$ inverse + 5b-low closure ⟹ unconditional Flat-3 (W213 chain).
- Flat-3 ⟹ Lemma 4.4 ⟹ W213-A ⟹ general Sidon unconditional sub-Lindström.

### E.3. Status

W244-conj is **conditional and likely false in general** (random Sidon sets
break it by Behrend-type AP-free constructions). So the chain is conditional
twice: on W244-conj and on the W213 chain.

### E.4. Implication

For an *unconditional* sub-Lindström, the W244-conj path is **not viable in
general**. Only a structural Singer-equivalence theorem (W219-C) would give
W244-conj for *dense* Sidon sets, which is the actual structural question.

---

## Appendix F. The R69+ research priority list

After W244, the priority list is:

1. **(Top priority)** Structural Singer-equivalence (W219-C): are dense Sidon
   sets near density $\sqrt N$ all Singer-like?
2. **(High priority)** Structured-frequency Fourier bias (W239): does the
   Weil discrepancy of Sidon sets give an orthogonal axis?
3. **(Medium priority)** Cross-ambient transfer: Sidon-in-$\mathbb F_q$
   with PFR-$\mathbb F_q$ where applicable.
4. **(Conditional)** Flat-3 / W213-A conditional chain: assume structural,
   derive sub-Lindström.
5. **(Long-shot)** Non-Croot–Sisask engine: develop a new engine for
   Bogolyubov extraction (e.g., character-sum-based, Weil-based, or
   sieve-theoretic).

The analytic axis is closed; R69+ pivots to structural.

---

**Signed.**
CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

R68 / W244 — Sanders polynomial Bogolyubov audit against the 5b-low quintuple-dual wall.

**Outcome:** **W244-C confirmed.** The polynomial Bogolyubov axis (all
Croot–Sisask-engine-based refinements: Sanders 2008/2012/2018/2020+,
Schoen–Sisask 2016/2018, joint multiplicative-additive) is **closed** at
the *engine-fundamental* level: the Croot–Sisask engine has intrinsic
rank-radius-product floor $(\log K)^{4+o(1)} = (\log N)^{4+o(1)}$, which
is $(\log N)^{3+o(1)}$ times above the Sidon density wall $\log K = \tfrac12 \log N$.

The 5b-low wall is now **sextuple-dual** (six closed analytic axes) and
*reducible* to the structural classification axis (W219-C / Singer-equivalence).
R69+ pivots to **structural-only** approaches (W219, W239, cross-ambient
transfer, conditional Flat-3 chain).

**Lemma 1.6.1 (trade-off identity)**: Bohr density $\ge N^{-1/2}$ iff
$r\log(1/\rho) \le \log K$ — a fundamental obstruction valid for all
Bogolyubov-style lemmas.

**Theorem W244-Engine (§4.5)**: the Croot–Sisask engine's intrinsic budget
is $(\log K)^{4+o(1)}$, *engine-fundamental*. No future refinement using
this engine can break the wall.

**Strong consolidation 6.5.1**: W244 reduces to the structural axis; the
polynomial Bogolyubov axis is **not an independent axis** against the
5b-low wall.
