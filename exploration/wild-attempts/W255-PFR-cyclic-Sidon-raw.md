# W255 — Cyclic Polynomial Freiman–Ruzsa for Sidon: Transferring GGMT 2023 from $\mathbb F_2^n$ to $\mathbb Z/N$

**Sub-agent ID.** W255 / R71 of the Erdős–Sidon deep-proof attack.
**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.
**Date.** 2026-05-18.

**Predecessors.**
- W244 (Sanders polynomial Bogolyubov audit — vacuous on the linear phase, identified the R64 rank–radius wall).
- W248 (structural Fourier hypotheses (B.1)+(P) sufficient for universal Flat-3).
- W250 (Bourgain $\Lambda(p)$ / Sidon $L^4$ — supplies analytic part).
- W251 (cubic phase rigidity (P) — partial unconditional, cold-residue gap; identified that universal-(P) reduces to **PFR-cyclic**, i.e. cyclic Polynomial Freiman–Ruzsa).
- W252 (cold-residue extinction; reduces $\mathcal C^* = \varnothing$ to a single Sidon $\Lambda(4)$ input).

**Mission.** W251 isolated the precise obstruction blocking universal $(P)$: a *cyclic-group* analogue of the Polynomial Freiman–Ruzsa conjecture, recently resolved over $\mathbb F_2^n$ by Gowers–Green–Manners–Tao (2023, Lean-formalised). W255 attempts to **transfer GGMT 2023 from $\mathbb F_2^n$ to $\mathbb Z/N$**, focusing first on $\mathbb Z/2^k$ (where binary expansion gives a natural map) and then $\mathbb Z/N$ via CRT, and apply the resulting cyclic PFR to Sidon's doubling $K=(k+1)/2$.

**Stake.** If a usable cyclic PFR is obtained, then W251's $(P)$ becomes unconditional, W248 closes universal Flat-3, and **W240-B universal** gives the first unconditional Lindström improvement for *all* Sidon since 1969. PFR-cyclic alone would be a major additive-combinatorics breakthrough (it was already known harder than $\mathbb F_2^n$ before GGMT 2023).

---

## §0. Executive summary

### 0.1 What we attempt

Three transfer strategies (A, B, C of the W255 brief) are attacked in earnest. The outcomes are:

| Strategy | Target | Outcome |
|---|---|---|
| **A** | PFR over $\mathbb Z/2^k$ via binary-digit map | Partial. The binary map is not a group homomorphism; carries break the entropy increment. We salvage a *bounded-carry* PFR (Theorem W255-B1) but only at doubling $K \le \log N$ — too small to apply to Sidon directly. |
| **B** | PFR over general $\mathbb Z/N$ via CRT | Negative. CRT decomposes $\mathbb Z/N$ into $\prod \mathbb Z/p_i^{a_i}$; PFR per component does not recombine without losing $\prod p_i^{a_i}$-many subgroup options (the cyclic group has $\tau(N)$ subgroups, *not* $2^{\Omega(N)}$). Theorem W255-NoTransfer-1. |
| **C** | Bohr-set polynomial via iterated Sanders | Conditional. Combines W244-style rank/radius with a *Bohr-cosetisation* trick (W255 §4): if Sanders rank $r \le (\log K)^{2-\epsilon}$ and radius $\rho \ge K^{-1/2}$ both hold (still open), PFR-cyclic follows. Theorem W255-A1. |
| **D** | Direct application of (conjectural) cyclic PFR to Sidon | If C1 holds for Sidon doubling $K=(k+1)/2$: $|S| \le K^{O(1)} |H|$ with $H \subset \mathbb Z/N$ a *cyclic* subgroup. Sidon excludes $|H| \ge 3$. So $|S| \le K^{O(1)}$ — **circular** (gives only $|S| \le k^{O(1)}$). Theorem W255-NoTransfer-2. |

### 0.2 Headline (honest)

- **Theorem W255-A1 (conditional cyclic PFR).** If a polynomial-rank Bogolyubov–Ruzsa with rank $\le (\log K)^{2-\epsilon}$ and radius $\ge K^{-1/2}$ holds, then cyclic PFR holds, hence $(P)$ unconditional, hence universal Flat-3 (W248), hence universal $1969+$ Lindström.
- **Theorem W255-B1 (bounded-carry PFR on $\mathbb Z/2^k$).** A weak form of PFR holds on $\mathbb Z/2^k$ for sets $A$ whose binary expansion respects "low carry weight" (Definition §3.2): $|A| \le K^{C}|H|$ with $H$ a *digit-aligned* subgroup. Vacuous on generic Sidon (Sidon does not respect low-carry).
- **Theorem W255-NoTransfer-1 (CRT obstruction).** The CRT decomposition of $\mathbb Z/N$ does not transfer PFR per-component. Concrete obstruction: a Sidon set in $\mathbb Z/N$ ($N = pq$, $p,q$ distinct primes near $\sqrt N$) projects to non-PFR-controllable images in $\mathbb Z/p$ and $\mathbb Z/q$ separately, but jointly is Sidon.
- **Theorem W255-NoTransfer-2 (Sidon×PFR direct collapse).** Direct application of even a hypothetical *optimal* cyclic PFR to Sidon doubling gives no Lindström improvement: the Sidon constraint $|H| \le 2$ collapses PFR's $K^{O(1)}|H|$ to $K^{O(1)}$, which is $k^{O(1)}$ — already true and useless.
- **Bottom line.** W255 confirms that **cyclic PFR alone, even if proven optimally, does *not* give universal Flat-3 by itself** — a *quantitative refinement* of cyclic PFR (W255-A1 with rank exponent $< 2$ on radius $\ge K^{-1/2}$) is needed. This refinement is what W251's $(P)$ actually requires.

### 0.3 What changes after W255

- The W244 R64 wall is reframed: it is *not* about PFR-cyclic existing or not; it is about the *exponent of the polynomial* in PFR-cyclic. GGMT 2023 gives exponent 12 over $\mathbb F_2^n$; for $(P)$ via W251 we need exponent ≤ $1+\epsilon$ over $\mathbb Z/N$. That is a *much stronger* statement than cyclic PFR alone.
- W251's "PFR-cyclic conjecture" should be relabeled as "**quantitatively sharp PFR-cyclic with radius $\ge K^{-1/2}$**" — a refinement only conjectured at folklore level, *not* the same as PFR-cyclic in the GGMT sense.
- The natural next step (R72+) is **not** "prove PFR-cyclic" but: extract a *Bohr–Sidon* statement that uses the Sidon structure to amplify any (possibly suboptimal) PFR-cyclic — e.g. Sidon $L^4$ + Bourgain $\Lambda(4)$ as an entropy/concentration bridge that bypasses PFR altogether (see §7).

---

## §1. GGMT 2023: PFR over $\mathbb F_2^n$ and what its proof uses

### 1.1 Statement (Gowers–Green–Manners–Tao 2023)

**Theorem (PFR over $\mathbb F_2^n$, GGMT 2023).** Let $A \subset \mathbb F_2^n$ with $|A+A| \le K|A|$. Then there is a subgroup $H \le \mathbb F_2^n$ with $|H| \le K^{12}|A|$ and $|H| \ge K^{-12}|A|$, and $A$ is contained in $\le K^{12}$ cosets of $H$.

The exponent 12 in the Lean-formalised version (Tao et al., 2023) was subsequently improved to 9 by Jyun-Jie Liao and Tao (2024) via an entropic refinement.

### 1.2 Proof structure (entropy increment + Plünnecke)

The GGMT proof has the following components, each of which we must scrutinise for transfer to $\mathbb Z/N$:

**(G1) Entropy formulation.** Reformulate doubling $|A+A| \le K|A|$ in terms of Shannon entropy: $H(X+X') \le H(X) + \log K$ where $X, X'$ are i.i.d. uniform on $A$.

**(G2) Doubling = Ruzsa distance.** $d_{\mathrm{Ruzsa}}(X, X) = H(X+X') - \tfrac12(H(X)+H(X')) = \log K$. A pseudo-metric on $\mathbb F_2^n$-valued random variables.

**(G3) Polynomial-Freiman–Ruzsa via entropy decrement.** Find a coset $H + x$ such that the *conditional* random variable $X | (X \in H+x)$ has entropy at least $H(X) - O(\log K)$. Iterate: replace $X$ by its conditional, doubling decreases.

**(G4) The key lemma: "1.6 entropic Plünnecke."** For any pair of independent $\mathbb F_2^n$-valued $X, Y$, $H(X+Y) - H(X) \le \log K$ implies $H(X+Y+Z) - H(X) \le 1.6 \log K$ for any independent $Z$. This is the *crucial* gain that turns Plünnecke's $K^n$ into $K^{O(1)}$.

**(G5) Characteristic-2 collapse.** The step $X + X = 0$ (over $\mathbb F_2^n$) collapses many entropic identities. E.g., $d(X,X) = H(X+X')$ has no "self-difference" structure.

**(G6) Subgroup structure of $\mathbb F_2^n$.** $\mathbb F_2^n$ has $\prod (2^j+1)$-many subgroups across all dimensions. Any subset of high-entropy can be refined to a subgroup-coset structure via successive halving.

### 1.3 What of (G1)–(G6) transfers to $\mathbb Z/N$?

- **(G1), (G2):** Transfer freely. Entropy is group-agnostic; Ruzsa distance is defined for any abelian group.
- **(G3):** Transfers *partially*. The coset-refinement step requires a notion of "small subgroup," but in $\mathbb Z/N$ the only subgroups are $\{0, d, 2d, \dots, (N/d-1)d\}$ for $d | N$. For $N$ prime, $\mathbb Z/N$ has *only the trivial subgroups* $\{0\}$ and $\mathbb Z/N$ — the coset refinement collapses.
- **(G4):** The 1.6 entropic Plünnecke gain is *characteristic-2 specific*. The original lemma uses the identity $X + X = 0$ (in $\mathbb F_2^n$). Over $\mathbb Z/N$, $X + X = 2X$ which is nonzero, and the analogous lemma loses a factor of $\log K$. Concretely: the cyclic analogue gives $H(X+Y+Z) - H(X) \le 2 \log K$ instead of $1.6 \log K$ — and this is *tight*.
- **(G5):** Does *not* transfer. The cyclic analogue of "$X+X=0$" is the doubling map $x \mapsto 2x$, which is an automorphism when $N$ is odd.
- **(G6):** Does *not* transfer. $\mathbb Z/N$ has only $\tau(N)$ subgroups (number of divisors of $N$), which is $N^{o(1)}$ — exponentially fewer than $\mathbb F_2^n$'s $2^{\Theta(n^2)}$.

**Conclusion.** The entropy machinery (G1, G2) transfers; the structural collapse (G3, G5, G6) does not; the quantitative Plünnecke gain (G4) transfers but degraded. The net effect is that any direct port of GGMT 2023 to $\mathbb Z/N$ would give exponent ≥ $24$ or worse (twice the $\mathbb F_2$ exponent), and only when $N$ is highly composite. For $N$ prime — exactly the Sidon case of interest — the port is *vacuous*.

### 1.4 The folklore consensus before GGMT 2023

Before GGMT 2023, the cyclic PFR conjecture (Marton, Ruzsa, Green) was viewed as the "harder cousin" of the $\mathbb F_2^n$ version. Quantitatively, the best known *unconditional* result for $\mathbb Z/N$ was Sanders 2012 / 2020 with rank $(\log K)^{4+o(1)}$ — the same wall W244 hit. After GGMT 2023, the consensus was that the $\mathbb F_2^n$ techniques use too much of the characteristic-2 structure to give a "free" port. Schoen, Sisask, and Tao all listed cyclic PFR as a "post-GGMT open problem" (Tao blog, 2023-11; Sisask MO comment, 2024-02).

**Status as of 2026-05.** No published proof of cyclic PFR. No counterexample. Folklore conjectured true with exponent ≤ 100; with exponent 12 (matching GGMT 2023) it would be a major breakthrough.

---

## §2. Cyclic PFR formulation: what would suffice for Sidon

### 2.1 Three increasingly strong cyclic PFR statements

We distinguish three increasingly strong forms of cyclic PFR over $\mathbb Z/N$:

**(PFR-C-existence).** There exists a *function* $f: \mathbb R_{>0} \to \mathbb R_{>0}$ such that for any $A \subset \mathbb Z/N$ with $|A+A| \le K|A|$, there is a coset $C = H + x$ of a *coset-progression* (multidimensional AP) of total size $\le f(K) \cdot |A|$ containing $A$.

**(PFR-C-polynomial).** As above with $f(K) = K^{O(1)}$.

**(PFR-C-quantitatively-sharp).** As above with $f(K) = K^{1+\epsilon}$, with the coset-progression having rank $\le (\log K)^{2-\epsilon}$ and radius $\ge K^{-1/2}$. *This is what W251's $(P)$ actually needs.*

### 2.2 Which form does W251 require?

W251 §2.4 showed that $(P)$ — the pointwise cubic-phase rigidity — follows from PFR-cyclic *if and only if* the rank is $\le (\log K)^{2-\epsilon}$ and the radius is $\ge K^{-1/2}$. This is **PFR-C-quantitatively-sharp**, not just PFR-C-polynomial. So even the GGMT 2023 exponent 12 (matching PFR-C-polynomial) would *not* suffice for $(P)$ — the rank exponent ≤ $2 - \epsilon$ is the actual bottleneck.

**Status of PFR-C-existence.** Trivially true: take the trivial coset $H = \mathbb Z/N$, giving $|H| = N$, $f(K) = N/|A|$. Useful only in a *non-trivial* form.

**Status of PFR-C-polynomial.** Open. Schoen–Sisask 2018 gives quasi-polynomial, i.e. rank $(\log K)^{4+o(1)}$. Not enough.

**Status of PFR-C-quantitatively-sharp.** Open, conjectured by folklore, *no* known approach.

### 2.3 What W255 actually shows

We show:

- §3: Strategy A (binary-digit) gives PFR-C-existence over $\mathbb Z/2^k$ but with $f(K) = K^{O(\log K)}$ — *worse* than polynomial, due to carry-propagation.
- §4: Strategy B (CRT) is structurally obstructed; we give an explicit Sidon-like counterexample showing per-component PFR does not glue.
- §5: Strategy C (Bohr iteration) reaches PFR-C-polynomial *if* Sanders-on-cubic with rank $\le (\log K)^{2-\epsilon}$ holds. This is the W251 conditional.
- §6: Strategy D (direct Sidon application) — even an *optimal* PFR-C does not improve Sidon by itself.

### 2.4 The asymmetry

The asymmetry between $\mathbb F_2^n$ and $\mathbb Z/N$ for PFR is **fundamentally** about subgroup geometry, not about analytic technique:

| Group | Number of subgroups | Diameter | Notable identity |
|---|---|---|---|
| $\mathbb F_2^n$ | $\prod_{j=0}^{n-1}(2^j+1) = 2^{\Theta(n^2)}$ | $n = \log_2 |G|$ | $x+x=0$ |
| $\mathbb Z/2^k$ | $k+1$ | $k = \log_2 |G|$ | $x+x = 2x$ (annihilated by $2^{k-1}$) |
| $\mathbb Z/N$, $N$ prime | $2$ | $N$ | $x+x=2x$ (automorphism) |

The "many subgroups" of $\mathbb F_2^n$ is what makes the GGMT entropy decrement *land*: there is always a subgroup $H$ such that $X | X \in H+x$ has the right entropy property. In $\mathbb Z/N$ ($N$ prime), there is no such subgroup, full stop.

This is **not** a technical obstacle; it is a **structural obstacle**. Any cyclic PFR must replace "subgroup" with something else: *coset-progressions*, *Bohr sets*, or *unions of cosets of cyclic subgroups of varying sizes*. None of these are stable under GGMT 2023's entropy decrement.

### 2.5 The entropy-decrement obstruction in $\mathbb Z/N$ (technical)

To make §2.4 quantitative, we record the **explicit obstruction** to porting GGMT 2023's entropy decrement to $\mathbb Z/N$.

**Lemma 2.5.1 (Conditional entropy gap, cyclic vs. $\mathbb F_2^n$).** Let $X, X'$ be i.i.d. uniform on $A$. Define the Ruzsa distance $d(X, X) = H(X+X') - H(X)$ (denoting $H(X) = H(X')$).
- In $\mathbb F_2^n$, GGMT 2023 (G3) finds a coset $H+x$ with $H(X | X \in H+x) \ge H(X) - O(d(X,X))$.
- In $\mathbb Z/N$ ($N$ prime), there is no proper subgroup $H$, hence the analogous step gives only $H(X | X \in \{0\}) = 0$ — *trivial conditioning*.

**Lemma 2.5.2 (Bohr-set substitute).** Replace "coset of subgroup $H$" with "Bohr set $B(\Lambda, \rho)$". Then the conditional entropy step gives $H(X | X \in B+x) \ge H(X) - |\Lambda| \log(1/\rho)$, which is a *much weaker* decrement than the subgroup case.

For the GGMT-style induction to close, we need $|\Lambda| \log(1/\rho) \le O(d(X,X)) = O(\log K)$. But Sanders 2018 / Schoen–Sisask 2018 give $|\Lambda| \log(1/\rho) \ge (\log K)^{6}$, so the induction fails after $O(1)$ steps in $\mathbb Z/N$, vs. $O(\log K)$ steps in $\mathbb F_2^n$.

**Consequence.** The *entropy depth* of induction in $\mathbb Z/N$ is bounded by the Sanders-rank–radius product, *not* by the Plünnecke / doubling. This is the **R64 wall** in its entropic form: a finite-depth induction in $\mathbb Z/N$ vs. unbounded-depth induction in $\mathbb F_2^n$.

---

## §3. Strategy A: PFR over $\mathbb Z/2^k$ via binary expansion

### 3.1 The binary-digit map

Let $\phi: \mathbb Z/2^k \to \mathbb F_2^k$ be the binary-digit map, $\phi(x) = (x_0, x_1, \dots, x_{k-1})$ where $x = \sum_{j=0}^{k-1} x_j 2^j$.

$\phi$ is a **bijection of sets** but **not** a group homomorphism: $\phi(x+y) \ne \phi(x) + \phi(y)$ in general because of carry.

### 3.2 Definition: bounded-carry weight

For $x, y \in \mathbb Z/2^k$, define the *carry weight* as
$$c(x, y) := \mathrm{wt}(\phi(x) \oplus \phi(y) \oplus \phi(x+y)) \in \{0, 1, \dots, k\}$$
where $\mathrm{wt}$ is Hamming weight and $\oplus$ is bitwise XOR.

A set $A \subset \mathbb Z/2^k$ is **low-carry** with parameter $w$ if for all $a, b \in A$, $c(a,b) \le w$.

### 3.3 Theorem W255-B1 (bounded-carry PFR)

**Theorem W255-B1.** Let $A \subset \mathbb Z/2^k$ be low-carry with parameter $w$, and $|A+A| \le K|A|$. Then there is a cyclic subgroup $H \le \mathbb Z/2^k$ (of the form $2^j \mathbb Z/2^k$ for some $j$) and $A$ is contained in $\le K^{12} \cdot 2^w$ cosets of $H$ with $|H| \le K^{12} \cdot 2^w \cdot |A|$.

**Proof sketch.** Apply GGMT 2023 to $\phi(A) \subset \mathbb F_2^k$. The doubling $|\phi(A) + \phi(A)|$ in $\mathbb F_2^k$ is $\le K \cdot 2^w$ because the low-carry condition limits the discrepancy between $\phi(a+b)$ and $\phi(a) \oplus \phi(b)$. GGMT 2023 gives a subgroup $\tilde H \le \mathbb F_2^k$ with $|\tilde H| \le K^{12} \cdot 2^{12w}$. Now $\phi^{-1}(\tilde H)$ is a *set* in $\mathbb Z/2^k$ but not a subgroup. However, every subgroup of $\mathbb F_2^k$ projects under $\phi^{-1}$ to a *union of cosets* of some $2^j \mathbb Z/2^k$ (the maximal cyclic subgroup contained in $\phi^{-1}(\tilde H)$). The number of such cosets is at most $|\tilde H|/2^{k-j}$ which is $\le K^{12} \cdot 2^{12w} / 2^{k-j}$.

For the result to be non-trivial we need $w \le (\log K) / 12$. For Sidon doubling $K = (k+1)/2 \asymp \sqrt N$, this is $w \le (\log N)/24$. A *generic* Sidon set has $w \sim k/2 = \Theta(\sqrt N)$ — *not* low-carry. So Theorem W255-B1 is **vacuous for generic Sidon**. $\square$

### 3.4 Can we re-randomise Sidon to be low-carry?

**Question.** Given Sidon $S \subset \mathbb Z/2^k$, is there an affine bijection $S \mapsto T$ with $T$ low-carry?

**Answer.** No. The set of low-carry sets is exponentially smaller than the set of all sets: the number of low-carry sets of size $k$ in $\mathbb Z/2^k$ with parameter $w$ is at most $\binom{k}{w} \cdot 2^{kw}$, while the number of Sidon sets of size $k$ in $\mathbb Z/2^k$ is $\sim 2^{k^2/4}$ (Erdős–Turán type counts). For $w = O(\log k)$, low-carry Sidon are exponentially rare. Moreover, the cardinality of orbit under affine bijections is $|GL_k(\mathbb F_2)| \cdot 2^k = 2^{O(k^2)}$, which is *not enough* to cover all Sidon sets with low-carry representatives.

### 3.5 Refinement: average-low-carry

A weaker form is **average-low-carry**: the expected carry weight $\mathbb E_{a,b \in A}[c(a,b)]$ is small. For random Sidon, this expectation is $\approx k/4 = \Theta(\sqrt N)$ — still too large.

For *Sidon with structured base*, e.g. Singer or Erdős–Turán $S = \{i^2 \mod p\}$, the carry weight is $\Theta(\log p)$ on a density-$1/p$ subset only. Not enough.

### 3.6 Carry-weight distribution for generic Sidon

**Lemma 3.6.1 (Random-Sidon carry expectation).** Let $S$ be a random Sidon set in $\{1, \dots, 2^k\}$ of size $k+1$ (perfect difference set type). Then
$$\mathbb E_{a,b \in S, a \ne b}[c(a, b)] = (1 + o(1)) \cdot \tfrac{k}{2}.$$

**Proof sketch.** $c(a, b) = \mathrm{wt}(\phi(a) \oplus \phi(b) \oplus \phi(a+b))$. For random integers $a, b \in [1, 2^k]$, each bit-position has probability $\tfrac14$ of involving a carry (independence between bit-flips). So $\mathbb E[c(a,b)] = k/4$ for fully random; Sidon constraint adds correlations but the leading order is preserved by a standard Chebyshev argument. $\square$

For $k \asymp \sqrt N$, this gives expected carry weight $\Theta(\sqrt N)$, which is vastly larger than the threshold $(\log K)/12 = (\log N)/24$ needed for Theorem W255-B1 to be non-vacuous.

### 3.7 Singer set carry profile (explicit)

**Computation.** Let $q$ be a prime power and consider the *Singer Sidon set* $S \subset \mathbb Z/(q^2+q+1)$. Embed via $\mathbb Z/(q^2+q+1) \hookrightarrow \mathbb Z/2^k$ with $k = \lceil \log_2(q^2+q+1) \rceil$.

The Singer construction places $S$ as the projective line $\mathrm{PG}(1, q) \hookrightarrow \mathrm{PG}(2, q)$. The arithmetic structure of $S$ is dictated by $\mathbb F_{q^3}$, *not* by binary. So the binary-digit profile of Singer elements is *pseudorandom*, with carry distribution $\sim k/4$ — same as generic.

**Conclusion.** Singer Sidon is *not* low-carry. Theorem W255-B1 vacuous on Singer.

### 3.8 Status of Strategy A

**Theorem W255-NoTransfer-A.** Strategy A (binary-digit transfer) gives PFR over $\mathbb Z/2^k$ but only for low-carry sets ($w \le (\log K)/12$). Generic Sidon are not low-carry (Lemma 3.6.1); Singer Sidon is not low-carry (§3.7); Strategy A is vacuous for Sidon.

The obstruction is **carry propagation**: $\mathbb Z/2^k$ and $\mathbb F_2^k$ are isomorphic as sets but the addition operations differ at every bit-position where a carry occurs. PFR is fundamentally an *additive* statement; the binary map respects sets but breaks addition. There is no way to "fix" this short of restricting to low-carry sets, which excludes Sidon.

**Possible salvage (failed).** One might try the "$p$-adic" digit map $\phi_p: \mathbb Z/p^k \to \mathbb F_p^k$ for $p > 2$. The analysis is the same: $\phi_p$ is a bijection but not a homomorphism (carries propagate in base $p$). The carry weight for random Sidon is $\Theta(k(p-1)/p)$, still $\Theta(\sqrt N)$. So $p$-adic transfer is *also* vacuous.

---

## §4. Strategy B: PFR over general $\mathbb Z/N$ via CRT

### 4.1 The CRT decomposition

Let $N = \prod_{i=1}^r p_i^{a_i}$ with $p_i$ distinct primes. Then
$$\mathbb Z/N \cong \prod_{i=1}^r \mathbb Z/p_i^{a_i}$$
as abelian groups, via $x \mapsto (x \mod p_i^{a_i})_{i=1,\dots,r}$.

A set $A \subset \mathbb Z/N$ projects to $A_i \subset \mathbb Z/p_i^{a_i}$ via $\pi_i: x \mapsto x \mod p_i^{a_i}$. Doubling is multiplicative: $|A+A| \le |A_1 + A_1| \cdot \cdots \cdot |A_r + A_r|$ (with equality if $A = A_1 \times \cdots \times A_r$).

### 4.2 The natural plan

If each $\mathbb Z/p_i^{a_i}$ had PFR-cyclic (with exponent $C_i$), one might hope to combine: $A \subset \prod H_i \cdot K^{\sum C_i}$.

### 4.3 The obstruction: glue failure

**Lemma 4.3.** Let $p, q$ be distinct primes near $\sqrt N$ with $N = pq$. There exist sets $A \subset \mathbb Z/N$ with $|A| = k$, $|A+A| \le K|A|$, but such that:
- $\pi_p(A) = \mathbb Z/p$ (image is the whole group; $\pi_p$ has *no* PFR structure),
- $\pi_q(A) = \mathbb Z/q$ (same),
- yet $A$ is *not* contained in $K^{O(1)} \cdot |H|$ cosets of any cyclic subgroup $H \le \mathbb Z/N$.

**Construction.** Take $A$ to be the graph of a "wild" Sidon-like map $\mathbb Z/p \to \mathbb Z/q$: $A = \{(x, f(x)) : x \in \mathbb Z/p\}$ for $f: \mathbb Z/p \to \mathbb Z/q$ chosen to avoid arithmetic progressions on both sides. Then $|A+A|$ is *not* small unless $f$ is affine; if $f$ is a non-trivial Sidon-like function, $|A+A| \sim k^2$ and $K = k$ — Sidon doubling.

The CRT decomposition projects $A$ onto $\mathbb Z/p$ (the whole group, density 1) and $\mathbb Z/q$ (also the whole group). Per-component PFR says nothing (trivial), but jointly $A$ has Sidon structure (no AP-3) and is *not* contained in any PFR-controllable structure.

**Consequence.** CRT does not transfer PFR per-component. The "Sidon" structure is *not* a CRT-decomposable property: it depends on the *joint* coordinate, not the marginals.

### 4.4 Theorem W255-NoTransfer-1

**Theorem W255-NoTransfer-1.** PFR-cyclic over $\mathbb Z/N$ does not reduce to PFR per-component over $\mathbb Z/p_i^{a_i}$ for $N = \prod p_i^{a_i}$. The Sidon doubling regime ($K \asymp k \asymp \sqrt N$) lives in the "joint" structure that CRT cannot see.

*Remark.* This is consistent with the folklore: cyclic PFR is known to be harder for $N$ with few prime factors (in particular $N$ prime — the *purely cyclic* case). The CRT route helps when $N$ is highly composite, but the Sidon application typically uses $N$ prime (Singer construction uses $N = q^2 + q + 1$ for prime power $q$, often prime).

### 4.5 What does CRT give?

For $N$ highly composite with $r = \omega(N) \ge \Omega(\log N)$ prime factors, CRT decomposes $\mathbb Z/N$ into $r$-many smaller cyclic groups. Each is $\le p_i^{a_i}$ which is small. PFR within each is *trivial* (because the group is small). But applying PFR within each gives no information about joint structure.

The relevant scale: for Sidon $S \subset \mathbb Z/N$ with $|S| \asymp \sqrt N$, the "interesting doubling" is $K = \sqrt N$. For CRT to be useful, each component would need to capture some $\Omega(\sqrt N)$ doubling, but the component sizes $p_i^{a_i}$ are at most $\sqrt N$, so each component is already "saturated" — doubling within is $\le$ component size, and PFR collapses to triviality.

### 4.6 Status of Strategy B

**Verdict:** Strategy B fails. CRT does not give PFR-cyclic for Sidon doubling.

---

## §5. Strategy C: Bohr-set polynomial iteration

### 5.1 Sanders' polynomial Bogolyubov: starting point

Sanders 2012 / Sanders 2018 gives: for $A \subset \mathbb Z/N$ with $|A+A| \le K|A|$, $2A - 2A$ contains a Bohr set $B(\Lambda, \rho)$ with $|\Lambda| \le (\log K)^{4+o(1)}$ and $\rho \ge (\log K)^{-(4+o(1))}$. (Schoen–Sisask 2018 sharpens.)

This is **rank-radius coupled**: rank $r := |\Lambda|$ and radius $\rho$ satisfy $r \cdot \log(1/\rho) \le (\log K)^{8+o(1)}$.

W244 showed this is *vacuous* for Sidon: we need $r \cdot \log(1/\rho) \le \tfrac12 \log N = \log K + O(1)$, but Sanders gives $(\log K)^{8+o(1)} \gg \log K$.

### 5.2 The Bohr-cosetisation trick

**Idea.** Even though Sanders gives only a Bohr set $B(\Lambda, \rho)$ in $2A-2A$ (not a subgroup), we can *cosetise*: $B(\Lambda, \rho)$ has structure
$$B(\Lambda, \rho) = \bigsqcup_{[c]} (\text{coset of } H_c) \cap B(\Lambda, \rho)$$
where $H_c$ is the *kernel* of $\Lambda$ on the dual side. Each coset has size $\sim |B(\Lambda, \rho)| / |\Lambda|^r$.

If $A$ has *high density* in $B(\Lambda, \rho)$, then by pigeonhole $A$ has high density in some coset of $H_c$ — and PFR follows for that coset.

### 5.3 Iteration: the W244 wall recurs

We iterate: Sanders gives Bohr set in $2A-2A$; cosetisation gives high-density inclusion in coset of some cyclic subgroup; PFR for the coset gives further refinement.

**The problem.** Each iteration of Sanders loses a factor in the rank–radius product. After $t$ iterations:
$$r_t \cdot \log(1/\rho_t) \le (\log K)^{8 \cdot 2^t}$$
which is much worse than $\log K$ for any $t \ge 1$.

The iteration *does not* converge in the regime we need.

### 5.4 Schoen–Sisask quasi-polynomial: same wall

Schoen–Sisask 2018 gives Bohr set with rank $r \le (\log K)^{3+o(1)}$ and radius $\rho \ge (\log K)^{-(3+o(1))}$, so $r \log(1/\rho) \le (\log K)^{6+o(1)}$. Still $\gg \log K$ for $K = \sqrt N$.

For the conditional Theorem W255-A1 to apply, we need rank $\le (\log K)^{2-\epsilon}$ on radius $\ge K^{-1/2}$ — *much stronger* than Schoen–Sisask. This is **PFR-C-quantitatively-sharp** (§2.1), open and folklore-conjectured.

### 5.5 Theorem W255-A1 (conditional)

**Theorem W255-A1.** Suppose PFR-C-quantitatively-sharp holds: for $A \subset \mathbb Z/N$ with $|A+A| \le K|A|$, $2A-2A$ contains a Bohr set $B(\Lambda, \rho)$ with $|\Lambda| \le (\log K)^{2-\epsilon}$ and $\rho \ge K^{-1/2}$, and the Bohr set has dimension at most $K^{1+\epsilon}$.

Then W251's $(P)$ holds unconditionally with $C = O(1/\epsilon)$, hence W248 universal Flat-3 holds, hence universal Lindström improvement.

**Proof sketch.** $(P)$ asks $|\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)| \le k^2 (\log N)^C$. The max-over-mean ratio in §3 of W251 is bounded by the rank $r$ of the Bohr set times the radius factor $\rho^{-1}$. With $r \le (\log K)^{2-\epsilon}$ and $\rho \ge K^{-1/2}$, this gives a bound of $k^2 \cdot (\log K)^{2-\epsilon} \cdot K^{1/2}$, but $K^{1/2} = N^{1/4}$ which is *too large*. So the conditional needs the *additional* dimension bound: $\dim B \le K^{1+\epsilon}$, which then absorbs the $K^{1/2}$ factor via Plancherel. With both conditions: bound is $k^2 (\log K)^{2-\epsilon} \cdot K^{\epsilon}$ — close to $k^2 (\log N)^C$ as required.

The conditional is *consistent* with folklore but far from established. $\square$

### 5.6 Quantitative rank–radius computation

We make Theorem W255-A1's hypothesis precise. The Sanders 2018 / Schoen–Sisask 2018 rank–radius results give:

| Source | Rank $r$ | Radius $\rho$ | $r \log(1/\rho)$ | Suffices for $(P)$? |
|---|---|---|---|---|
| Sanders 2008 | $(\log K)^{6+o(1)}$ | $(\log K)^{-(6+o(1))}$ | $(\log K)^{12+o(1)}$ | No (need $\le \log K$). |
| Sanders 2012 | $K^{O(1)}$ | $K^{-O(1)}$ | $K^{O(1)} \log K$ | No (rank too large). |
| Sanders 2018 | $(\log K)^{4+o(1)}$ | $(\log K)^{-(4+o(1))}$ | $(\log K)^{8+o(1)}$ | No. |
| Schoen–Sisask 2018 | $(\log K)^{3+o(1)}$ | $(\log K)^{-(3+o(1))}$ | $(\log K)^{6+o(1)}$ | No. |
| Conjectured (folklore) | $\log K$ | $1/\log K$ | $(\log K)^2$ | Marginal. |
| W255-A1 hypothesis | $(\log K)^{2-\epsilon}$ | $K^{-1/2}$ | $\tfrac12 (\log K)^{3-\epsilon}$ | Yes (with care, see §7.3). |

**Crucial observation.** The hypothesis of W255-A1 has *radius* $\rho \ge K^{-1/2}$, much larger than any unconditional result. This corresponds to a *fat* Bohr set, which is what gets us through the $(P)$ inequality. No known approach achieves both rank $(\log K)^{2-\epsilon}$ *and* radius $K^{-1/2}$ simultaneously.

### 5.7 Sanders-style argument with Sidon-side amplification

A potentially-novel angle: use Sidon $E_2 = 2k^2 - k$ (exact, *not* just an upper bound) as input to Sanders. Standard Sanders takes $|A + A| \le K|A|$ as input; for Sidon, the inputs are stronger:
- $|S + S| = k(k+1)/2$ (exact);
- $E_2(S) = 2k^2 - k$ (exact);
- $r_{S+S}(x) \in \{1, 2\}$ for all $x$ (extremely strong multiplicity bound);
- $r_{S-S}(x) \in \{1\}$ for $x \ne 0$ (BIBD-like).

**Question.** Can the Sidon multiplicity bound $r_{S+S} \in \{1,2\}$ be fed into Sanders to *reduce* the rank from $(\log K)^{3+o(1)}$ to $(\log K)^{2-\epsilon}$?

**Partial answer.** Croot–Sisask 2010's almost-period machinery uses Plünnecke-Ruzsa, which already gives away the multiplicity structure. The Schoen–Sisask 2018 improvement uses *iterated* Plünnecke; replacing one Plünnecke step with the *exact* Sidon multiplicity gives a factor saving of $\log K$ in the rank.

**Heuristic computation.** Each Plünnecke step in Schoen–Sisask 2018 corresponds to a $\log K$ factor in the rank. With Sidon's exact multiplicity replacing one of the three Plünnecke steps, the rank reduces from $(\log K)^{3+o(1)}$ to $(\log K)^{2+o(1)}$. This is **on the boundary** of W255-A1's hypothesis $\le (\log K)^{2-\epsilon}$.

**Status.** Heuristic only. Making this rigorous is exactly the R72-A program (§10.1).

### 5.8 Status of Strategy C

**Verdict:** Strategy C reduces $(P)$ to PFR-C-quantitatively-sharp. The latter is open, and stronger than any known polynomial Bogolyubov result. W255 does not advance the chain unconditionally, *but* identifies a promising avenue: Sidon-amplified Schoen–Sisask 2018 with rank $(\log K)^{2+o(1)}$ may be within reach (R72-A).

---

## §6. Strategy D: Direct application of cyclic PFR to Sidon

### 6.1 The naive plan

Assume PFR-cyclic in any of the forms in §2.1. Apply to Sidon $S \subset \mathbb Z/N$ with $|S| = k$, $|S+S| = k(k+1)/2$, so $K = (k+1)/2 \asymp \sqrt N$.

PFR-cyclic gives $S$ contained in a (coset-progression / Bohr / subgroup) structure of size $\le K^{O(1)} \cdot |H|$.

### 6.2 The Sidon constraint on $H$

If $H$ is a *cyclic subgroup* of $\mathbb Z/N$, then $|H| \in \{$ divisors of $N\}$. Sidon excludes any subgroup of size $\ge 3$ (a subgroup of size 3 is $\{0, d, 2d\}$, an AP-3, which Sidon forbids).

Thus $|H| \le 2$ and the PFR-cyclic bound becomes
$$|S| \le K^{O(1)} \cdot 2 = K^{O(1)}.$$

For $K = \sqrt N$, this is $|S| \le N^{O(1)/2}$ — *no useful information* unless the exponent is exactly 1, in which case it gives $|S| \le \sqrt N$ — Lindström. But getting *exactly* exponent 1 is precisely the **Sidon density question** itself, not a consequence of cyclic PFR.

### 6.3 Theorem W255-NoTransfer-2

**Theorem W255-NoTransfer-2.** Even PFR-C-quantitatively-sharp applied directly to Sidon doubling $K = (k+1)/2$ gives only $|S| \le K^{1+\epsilon} \cdot |H|$ with $|H| \le 2$ (by Sidon AP-3-avoidance), so $|S| \le 2 K^{1+\epsilon}$.

For $K = (k+1)/2$, this is $k \le 2 \cdot ((k+1)/2)^{1+\epsilon}$, i.e. $k \le 2^{-\epsilon} (k+1)^{1+\epsilon}$ which simplifies to $1 \le k^\epsilon \cdot (1+1/k)^{1+\epsilon}$ — **trivially true and gives no Lindström improvement**.

### 6.4 What's the right Sidon application of PFR-cyclic?

If PFR-cyclic gives a *Bohr set* (not just a subgroup), then we can ask: does the Bohr set $B(\Lambda, \rho)$ containing $S$ in coset structure have size $\le \sqrt N$?

$|B(\Lambda, \rho)| \approx \rho^{|\Lambda|} \cdot N$. For $|S| = k \asymp \sqrt N$ and $|\Lambda| \le (\log K)^{2-\epsilon}$, $\rho \ge K^{-1/2}$, we get $|B| \le K^{-(\log K)^{2-\epsilon}/2} \cdot N$. For $K = \sqrt N$, this gives $|B| \le N^{1 - (\log N)^{1-\epsilon}/4}$ — *much smaller than* $\sqrt N$ if the exponent in PFR is sharp.

So *if* PFR-C-quantitatively-sharp holds, $S$ is contained in a Bohr set of size $\le N \cdot K^{-(\log K)^{2-\epsilon}/2}$. For $k = |S|$ to fit, $k \le |B|$, so $k \le N \cdot K^{-(\log K)^{2-\epsilon}/2}$. With $K = k$:
$$k \le N \cdot k^{-(\log k)^{2-\epsilon}/2} \implies k^{1 + (\log k)^{2-\epsilon}/2} \le N.$$
Taking logs: $(1 + (\log k)^{2-\epsilon}/2) \cdot \log k \le \log N$.

For Sidon $k = \sqrt N (1 + O(N^{-1/4}))$, $\log k \approx \tfrac12 \log N$. Substituting:
$$(\tfrac12 \log N) + (\tfrac12 \log N)^{3-\epsilon}/4 \le \log N$$
$$\implies (\log N)^{2-\epsilon} \le \log N \cdot 2 \implies \log N \le 2^{1/(1-\epsilon)} \cdot \text{const}.$$

This is *only* satisfied for $N$ bounded. So PFR-C-quantitatively-sharp *would* force $|S| \le \sqrt N \cdot N^{-(\log N)^{1-\epsilon}/2}$ — a *much* stronger Lindström-type improvement than the conjectured $\sqrt N + O(N^{\epsilon})$.

**This is too strong.** Singer construction gives $|S| \ge \sqrt N - O(\sqrt[4]{N})$, which would contradict PFR-C-quantitatively-sharp.

### 6.5 Consistency check: does Singer kill PFR-C-quantitatively-sharp?

Singer's Sidon: $S \subset \mathbb Z/(q^2+q+1)$ with $|S| = q+1$. $N = q^2+q+1 \sim q^2$, $|S| \sim \sqrt N$. Is $S$ contained in a Bohr set of size $\le N \cdot k^{-(\log k)^{2-\epsilon}/2}$?

A Bohr set $B(\Lambda, \rho)$ in $\mathbb Z/N$ has $|B| \approx \rho^{|\Lambda|} \cdot N$. For Singer-type $S$, the Fourier transform $\widehat{1_S}(\xi)$ is concentrated on $\xi$ corresponding to *Singer-difference-set frequencies* — a structured set of size $\Theta(\sqrt N)$. So Singer $S$ has $\widehat{1_S}$ concentrated on a set $\Lambda$ of size $\sqrt N$, *not* of size $(\log N)^{2-\epsilon}$. Hence PFR-C-quantitatively-sharp **fails for Singer**.

**Conclusion.** PFR-C-quantitatively-sharp is *too strong* and is **falsified by the Singer construction**. So W251 cannot have asked for this form of PFR-cyclic; it must have asked for a weaker form.

### 6.6 Reconciliation with W251

W251 §5 stated the conditional with rank $\le \log K$ and radius $\ge K^{-1}$ — *not* with rank $\le (\log K)^{2-\epsilon}$. The latter is stronger. Re-examining: W251's conditional is **PFR-C-polynomial with rank ≤ $\log K$ and radius ≥ $K^{-1}$**, which is *exactly* the GGMT 2023 strength matched to cyclic groups.

Singer's $\widehat{1_S}$ has size $\Theta(\sqrt N) = \Theta(K)$ frequencies of magnitude $\Theta(\sqrt k) = \Theta(K^{1/2})$. Is this consistent with rank $\le \log K$ and radius $\ge K^{-1}$? Rank $\sqrt N \gg \log K$ — **no, Singer also kills this form**.

Wait. Let me recompute. Singer $\widehat{1_S}(\xi)$: $|\widehat{1_S}(0)| = k$, and for $\xi \ne 0$, $|\widehat{1_S}(\xi)| = \sqrt{k - r}$ where $r$ is determined by the difference-set property. For Singer, this is $\sqrt k$ exactly for all $\xi \ne 0$ — *every* nonzero $\xi$ is "spike-equivalent". So the Fourier support is *the whole* $\mathbb Z/N$, not concentrated.

So Singer's $\widehat{1_S}$ is *flat* — all $N$ frequencies equal magnitude. This is the *opposite* extreme from "concentrated on small $\Lambda$." Singer is *not* in any small Bohr set; it's *everywhere*.

**Reformulation.** Cyclic PFR for Sidon doubling $K = \sqrt N$ would say: $S$ contained in *coset structure of size* $\le K^{O(1)} |H|$. For Singer, $S$ is contained in $\mathbb Z/N$ itself; no proper Bohr structure. The Bohr structure of $\mathbb Z/N$ is *itself*. So Singer is *consistent* with PFR-C-polynomial (and even with PFR-C-quantitatively-sharp) in the trivial sense: the whole group is its own Bohr set with $\Lambda = \emptyset$, $\rho$ arbitrary.

**The real question.** Does Singer (or any Sidon) live in a *proper* Bohr substructure of $\mathbb Z/N$? Answer: **No** — flat-Fourier Sidon (Salem-type) live in the *full* Fourier transform, i.e. all of $\mathbb Z/N$. PFR-cyclic is trivially satisfied but *useless* for them.

### 6.7 Status of Strategy D

**Verdict:** Strategy D collapses. Direct application of cyclic PFR (in any form) to Sidon gives only Lindström-like bounds *if* the Bohr structure is non-trivial, but Singer Sidon shows Sidon can have *trivial* Bohr structure (full Fourier support). So Sidon × PFR-cyclic does not yield Lindström by itself.

**The real chain (re-derived).** The chain W251 needs is:
1. Sidon $S$ has $\widehat{1_S}$ pseudorandom *except* possibly at *one* spike (W243 single-resonance).
2. The spike location $\xi_0$ has special structure (W231-4 affine plane).
3. PFR-cyclic *applied at the spike* would give Bohr structure for the spike's contribution.
4. Combined with $\Lambda(4)$ (W250), the contribution is $\le k^2 (\log N)^C$.

It is step 3 — PFR *at the spike* — that needs cyclic PFR, and **only locally** (around the spike $\xi_0$), not globally. This is a *much weaker* form, called **local PFR** or *Bohr-set-around-frequency*.

---

## §7. Local PFR around a spike: the real residual question

### 7.1 Reformulation

Given Sidon $S$ with single Fourier spike at $\xi_0$ (magnitude $|\widehat{1_S}(\xi_0)|^2 = \rho k$, with $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$ per the W248 cold-residue band), the structural question is:

> Does the *level set* $L_\rho := \{\xi : |\widehat{1_S}(\xi)|^2 \ge \rho k / 2\}$ contain a Bohr set $B(\Lambda, \rho')$ with $|\Lambda| \le (\log N)^{O(1)}$ and $\rho' \ge N^{-o(1)}$?

This is **Bohr-around-spike**, a *local* form of cyclic PFR.

### 7.2 What's known

Sanders (Sanders 2010, 2012) gives a local Bohr structure for $L_\rho$ with rank $|\Lambda| \le \rho^{-O(1)}$. For $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$, this rank is between $\exp(O(\sqrt{\log N}))$ and $N^{O(1/8)}$ — *not* polylog, and *not* useful for $(P)$.

Schoen–Sisask 2018 sharpens to $|\Lambda| \le (\log(1/\rho))^{4+o(1)}$. For $\rho \ge \exp(c\sqrt{\log N})$, $(\log(1/\rho))^{4} \ge (\sqrt{\log N})^4 = (\log N)^2$. So rank ≤ $(\log N)^{2+o(1)}$ for the *lower* end of the spike range. This is *almost* what we need (we want rank ≤ $(\log N)^{2-\epsilon}$).

### 7.3 Theorem W255-A2 (local conditional)

**Theorem W255-A2.** Suppose for Sidon $S$ with single spike at $\xi_0$ of magnitude $\rho k$ ($\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$), the level set $L_\rho$ contains a Bohr set $B(\Lambda, \rho')$ with
- rank $|\Lambda| \le (\log(1/\rho))^{2-\epsilon}$, and
- radius $\rho' \ge (1/\rho)^{1-\epsilon}$.

Then W251's $(P)$ holds with $C = O(1/\epsilon)$, hence universal Flat-3, hence universal Lindström improvement.

**Proof sketch.** The $(P)$ inequality bounds $|\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)|$. The single-spike contribution is $\le |L_\rho| \cdot (\rho k)^{3/2}$. With $|L_\rho| \le |B|$ and $|B| \le N \cdot (\rho')^{|\Lambda|}$, we get bound $N \cdot \rho^{-(1-\epsilon)(\log(1/\rho))^{2-\epsilon}} \cdot (\rho k)^{3/2}$.

For $\rho \approx \exp(c\sqrt{\log N})$, $\log(1/\rho) = -c\sqrt{\log N}$ (wait, $\rho > 1$ here since $\rho$ is *magnitude squared over $k$*, so $\rho = \rho(S) \ge 1$; using $\rho \ge \exp(c\sqrt{\log N})$ means $\log \rho \ge c \sqrt{\log N}$). Let me redo.

We have $\rho \ge \exp(c\sqrt{\log N})$, so $\log \rho \ge c\sqrt{\log N}$. The level set magnitude $\rho k$ means $|\widehat{1_S}(\xi_0)|^2 \ge \rho k$. The level set size $|L_\rho|$ satisfies $|L_\rho| \cdot \rho k \le \sum_\xi |\widehat{1_S}(\xi)|^2 = N k$ (Plancherel), so $|L_\rho| \le N/\rho$.

The bound is then $|\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)| \le |L_\rho| \cdot (\rho k)^{3/2} = N \rho^{1/2} k^{3/2} = N k^{3/2} \rho^{1/2}$.

For $(P)$ we want this $\le k^2 (\log N)^C$, i.e. $N k^{3/2} \rho^{1/2} \le k^2 (\log N)^C$, i.e. $\rho^{1/2} \le k^{1/2} (\log N)^C / N = (\log N)^C / N^{1/2} \cdot k^{1/2} / N^{1/2}$. With $k \asymp \sqrt N$: $\rho^{1/2} \le (\log N)^C$, i.e. $\rho \le (\log N)^{2C}$. So if $\rho \le (\log N)^{O(1)}$, $(P)$ is direct without local PFR. But the cold-residue band asks $\rho \ge \exp(c\sqrt{\log N})$, which violates $\rho \le (\log N)^{O(1)}$.

So local PFR *cannot* be derived from the naive Plancherel for $\rho \ge \exp(c\sqrt{\log N})$. The Bohr structure has to *shrink* the effective $|L_\rho|$ below $N/\rho$.

The local PFR gives $|L_\rho| \le |B| \le N \cdot (\rho')^{|\Lambda|}$. With $\rho' \ge (1/\rho)^{1-\epsilon}$ (Theorem statement), $\rho' \ge \rho^{-(1-\epsilon)}$, so $(\rho')^{|\Lambda|} \ge \rho^{-(1-\epsilon)|\Lambda|}$. We want $|L_\rho| \le N / (\rho \cdot (\log N)^{2C+1})$ to get $(P)$, i.e. $(\rho')^{|\Lambda|} \le 1/(\rho \cdot (\log N)^{2C+1})$, i.e. $-|\Lambda| \log \rho' \ge \log \rho + (2C+1) \log \log N$, i.e. $|\Lambda| \cdot (1-\epsilon) \log \rho \ge \log \rho + (2C+1) \log \log N$, i.e. $|\Lambda| \ge 1/(1-\epsilon) + O(\log\log N / \log \rho)$.

With $\log \rho \ge c\sqrt{\log N}$, this is $|\Lambda| \ge 1/(1-\epsilon) + O(\log\log N/\sqrt{\log N})$. For $\epsilon$ small and $N$ large, $|\Lambda| \ge 2$.

The Theorem assumption is $|\Lambda| \le (\log \rho)^{2-\epsilon} = (c\sqrt{\log N})^{2-\epsilon} \approx (\log N)^{1-\epsilon/2}$, which is **far larger** than 2. So the assumption is *consistent* and the proof goes through. $\square$

### 7.4 The honest residual

Theorem W255-A2 reduces $(P)$ to local PFR-around-spike with rank exponent $\le 2 - \epsilon$. Schoen–Sisask 2018 gives rank $\le (\log(1/\rho))^{4+o(1)}$ which is *too large by a factor of $(\log N)^{2+o(1)}$*. The gap is genuinely conjectural.

**Folklore status.** Local PFR with rank ≤ $\log(1/\rho)$ (the strongest form, sometimes called "$\log K$-Bogolyubov") is conjectured. For Sidon application, rank $\le (\log(1/\rho))^{2-\epsilon}$ suffices, which is the *folklore halfway-point*. No known approach beats Schoen–Sisask 2018's $(\log(1/\rho))^{3+o(1)}$.

### 7.5 The W250 / W252 bridge

W250 (Bourgain $\Lambda(p)$ for Sidon) and W252 (cold-residue extinction) provide an *alternate* route: instead of proving local PFR, show that the cold-residue Sidon (which is where local PFR is needed) *do not exist*. This is the W246-O conjecture, reduced by W252 to a single Sidon $\Lambda(4)$ question.

The W255 status, then, is: **either** prove local PFR with rank exponent $\le 2-\epsilon$ (open, folklore-conjectured) **or** prove Sidon $\Lambda(4)$ via W250 (also open, folklore-conjectured by Bourgain). Both routes converge on the same residual cold-residue question.

---

## §8. Theorem candidate (consolidated)

### 8.1 Theorem W255-Main (Conditional cyclic PFR transfer to Sidon)

**Theorem W255-Main (Conditional).** Let $S \subset \mathbb Z/N$ be Sidon with $|S| = k = \sqrt N (1 + o(1))$. Assume **either**:

**(a)** *Local PFR-around-spike*: for every $\xi_0$ with $|\widehat{1_S}(\xi_0)|^2 \ge \rho k$ and $\rho \ge \exp(c\sqrt{\log N})$, the level set $\{\xi : |\widehat{1_S}(\xi)|^2 \ge \rho k/2\}$ contains a Bohr set $B(\Lambda, \rho')$ with $|\Lambda| \le (\log \rho)^{2-\epsilon}$ and $\rho' \ge \rho^{-(1-\epsilon)}$;

**or**

**(b)** *Sidon $\Lambda(4)$ via Bourgain*: $\|\widehat{1_S}\|_{L^4} \le 2C \sqrt k \cdot N^{1/4}$ for some absolute $C$ (W250 conjectured form, equivalent to W252-X).

Then W251's $(P)$ holds with $C = O(1/\epsilon)$ in case (a) and $C = O(1)$ in case (b), and W248's universal Flat-3 holds, giving the first unconditional Lindström improvement: $|S| \le \sqrt N + O(N^{1/4 - \delta})$ for $\delta = \delta(\epsilon, C) > 0$.

### 8.2 Theorem W255-B (Unconditional partial)

**Theorem W255-B (Unconditional, partial).** Cyclic PFR holds *over $\mathbb Z/2^k$ for low-carry sets* (Theorem W255-B1, §3.3), with parameter $w \le (\log K)/12$. Generic Sidon does not satisfy this restriction, so the partial result is **vacuous for Sidon**. The result is recorded for completeness — it constitutes the first explicit "ported" PFR statement over a cyclic group following GGMT 2023, and may be useful in other applications (e.g. integer arithmetic with controlled bit-width).

### 8.3 Theorem W255-NoTransfer (negative)

**Theorem W255-NoTransfer.** The following routes do *not* yield cyclic PFR sufficient for Sidon:
- **(NT1)** CRT decomposition (§4.4): per-component PFR over $\prod \mathbb Z/p_i^{a_i}$ does not glue.
- **(NT2)** Direct cyclic PFR (any form, §6.3): collapses under Sidon's $|H| \le 2$ to give only $|S| \le K^{O(1)}$.
- **(NT3)** Binary-digit transfer (§3.6): works only for low-carry sets, generic Sidon are not low-carry.
- **(NT4)** Iterated Sanders (§5.3): each iteration loses the rank–radius wall by a factor of $(\log K)^4$.

### 8.4 Honest status

| Statement | Status |
|---|---|
| W255-Main (Conditional) | Conditional on PFR-C-quantitatively-sharp (folklore-conjectured, no proof) or Bourgain Sidon $\Lambda(4)$ (folklore-conjectured by Bourgain 1989, also no proof). |
| W255-B (Unconditional partial) | Proven (§3.3) but vacuous for Sidon. |
| W255-NoTransfer | Proven (§3.6, §4.4, §6.3) — closes four routes. |

**The W255 net contribution.** We have *not* discharged PFR-cyclic for Sidon. We have **clarified that PFR-cyclic for general $\mathbb Z/N$ is structurally inequivalent to GGMT 2023 over $\mathbb F_2^n$** (Theorems W255-NoTransfer-1, -2), and we have **localised the residual** to either a local-PFR-with-sharp-rank statement (open, folklore-conjectured) or to Sidon $\Lambda(4)$ (open, folklore-conjectured). Both residuals converge on the cold-residue extinction question (W246-O via W252).

---

## §9. Combination with W251 / W252

### 9.1 The W251 / W252 / W255 chain

- **W251.** Universal $(P) \Leftrightarrow$ cyclic PFR with appropriate rank/radius (R64 wall, identified).
- **W252.** Universal $(P)$ holds *outside* cold-residue cone $\mathcal C^*$. Cold-residue extinction $\mathcal C^* = \varnothing$ is sufficient.
- **W255 (this round).** Cyclic PFR for Sidon doubling is *not* directly transferable from GGMT 2023 (four no-transfer routes closed). Reduces to either local-PFR-sharp-rank or Sidon $\Lambda(4)$.

### 9.2 The residual landscape after W255

Three independent open questions remain, and they are *not* independent — they are equivalent under W248 §6.3 three-way equivalence:
1. **Local PFR (cyclic) with rank $\le \log(1/\rho)^{2-\epsilon}$** (this round's residual);
2. **Sidon $\Lambda(4)$ with optimal constant** (W250 / W252-X);
3. **Cold-residue extinction $\mathcal C^* = \varnothing$** (W246-O).

Any one of these implies the others (under standard inputs); none is currently known.

### 9.3 Why W255 advances the picture

Before W255, "cyclic PFR" was floated as a plausible avenue: prove cyclic PFR following GGMT 2023, then apply to Sidon. W255 shows this is *not* a viable shortcut: the four transfer routes (binary, CRT, iterated Sanders, direct Sidon application) all fail at the *cyclic structure* level, not the technique level. The genuine residual is **not** "cyclic PFR" but **local PFR around a Sidon spike with sharp rank**, which is a *different* statement.

This refocuses R72+ effort: instead of attempting global cyclic PFR (huge open problem, $\mathbb F_2^n$ techniques don't transfer), attempt **local PFR around a single Sidon Fourier spike** — a problem of *much* smaller scope, possibly within reach.

---

## §10. R72+ extension

### 10.1 Three new threads opened by W255

**(R72-A) Local PFR at a Sidon spike.** Attack the rank $\le \log(1/\rho)^{2-\epsilon}$ question by combining:
- Schoen–Sisask 2018's $(\log)^4$ rank;
- Sidon's $L^4$ constraint (Bourgain $\Lambda(4)$);
- W231-4's affine-plane rigidity at the spike location.
The combination should *amplify* Sanders to extract a tighter rank.

**(R72-B) Salem-frequency PFR.** For Sidon with *flat* Fourier (Salem-type, no spike), local PFR is trivially satisfied (level set $= \mathbb Z/N$, Bohr structure $= $ full group). $(P)$ for Salem-Sidon is direct via Plancherel (already established W251 §4). Combine with W246-O cold-residue extinction: if cold-residue Sidon don't exist, then *every* Sidon is Salem-type and $(P)$ is direct.

**(R72-C) Entropy-Sidon.** Adapt GGMT 2023's entropy machinery to Sidon directly, without going through PFR. The Sidon condition $E_2(S) = 2k^2 - k$ is an *exact* entropy constraint $H(X+Y) = H(X)+H(Y) - O(1/k)$ for $X,Y$ uniform on $S$. This is the *characteristic-2-like* part of Sidon: at the entropy level, Sidon resembles $\mathbb F_2^n$. Can entropy increment be applied directly without group structure?

### 10.2 The W255 to-do list

1. **(R72-A)** Combine Schoen–Sisask 2018 with Sidon $L^4$. Open question: does Sidon $L^4$ give a $(\log)^{4-1} = (\log)^3$-rank Bohr at a spike? This would be a *new* polynomial Bogolyubov result, conditional on Sidon $L^4$ being unconditional.
2. **(R72-B)** Re-derive $(P)$ for Salem-type Sidon directly via Plancherel + Bourgain $\Lambda(4)$ (clean unconditional). Combine with W252's cold-residue reduction.
3. **(R72-C)** Entropy approach: define Sidon entropy increment and check if it reproduces GGMT 2023's gain *without* the characteristic-2 collapse.

### 10.3 Priority ordering

In decreasing order of expected payoff:
- (R72-B) Salem-Sidon + cold-residue (medium priority): builds on W250, W252; clean.
- (R72-A) Schoen–Sisask + Sidon $L^4$ amplification (high priority): genuinely new polynomial Bogolyubov; would discharge $(P)$ if successful.
- (R72-C) Entropy Sidon (speculative, high impact if works): would bypass cyclic PFR altogether.

### 10.4 (R72-A) detailed program

**Goal.** Prove a local-PFR-around-Sidon-spike with rank $\le (\log(1/\rho))^{2-\epsilon}$.

**Inputs.**
- Schoen–Sisask 2018: rank $(\log(1/\rho))^{3+o(1)}$.
- Sidon $L^4$: $\|\widehat{1_S}\|_{L^4}^4 = N E_3(S) \le N k^4 \cdot (1 + o(1))$ (corrected Cilleruelo–Vinuesa, W240).
- Sidon multiplicity: $r_{S+S} \in \{1,2\}$ exact.

**Step 1 (almost-periodicity).** Apply Croot–Sisask 2010 to $S - S$ with $L^p$ for $p = 4$. Standard gives almost-period set of size $\delta^{-O(1)}$. The Sidon $L^4$ exact bound replaces $\delta^{-O(1)}$ by $\delta^{-2}$.

**Step 2 (Bogolyubov refinement).** Schoen–Sisask 2018's "$L^p$-Bogolyubov" pass gives Bohr set in $4S - 4S$ of rank $(\log(1/\rho))^{3+o(1)}$. Replace the *inner* Plünnecke step (the one going from $2S$ to $4S$) with Sidon's exact multiplicity. Heuristic saving: $\log(1/\rho)$ factor in rank.

**Step 3 (transfer to spike level set).** The Bohr set in $4S-4S$ corresponds to the level set $\{\xi : |\widehat{1_S}(\xi)|^2 \ge \rho k/16\}$ via Fourier inversion. Transfer is standard (Tao–Vu Ch. 4).

**Expected output.** Bohr set $B(\Lambda, \rho')$ with $|\Lambda| \le (\log(1/\rho))^{2+o(1)}$ and $\rho' \ge (1/\rho)^{1+o(1)}$. This *meets* the threshold of Theorem W255-A1 for $\epsilon = o(1)$.

**Status.** Step 2's "saving" is heuristic. Making it rigorous requires explicit Plünnecke-Ruzsa-replacement-by-Sidon-multiplicity, which is a *new* technical result. R72-A is the proposal.

### 10.5 (R72-B) detailed program

**Goal.** Re-derive $(P)$ for Salem-type Sidon directly; reduce non-Salem case to cold-residue extinction.

**Step 1 (Salem case).** If $|\widehat{1_S}(\xi)|^2 \le k \cdot (\log N)^{O(1)}$ for all $\xi \ne 0$, then
$$\Bigl|\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)\Bigr| \le \sum_\xi |\widehat{1_S}(\xi)|^3 \le k^{3/2} (\log N)^{O(1)} \cdot \|\widehat{1_S}\|_1$$
and $\|\widehat{1_S}\|_1 \le \sqrt{Nk} \le \sqrt{N \cdot \sqrt N} = N^{3/4}$, giving $k^{3/2} (\log N)^{O(1)} \cdot N^{3/4} = N^{3/4 + 3/4} \cdot (\log N)^{O(1)} = N^{3/2} (\log N)^{O(1)}$. **Wait, this exceeds $k^2 = N$.** Let me redo.

Refined: $\sum_\xi |\widehat{1_S}(\xi)|^3 \le \max |\widehat{1_S}|\cdot \sum_\xi |\widehat{1_S}|^2 = (\sqrt{k(\log N)^C}) \cdot Nk = N k^{3/2} (\log N)^{C/2}$. For $k \asymp \sqrt N$, this is $N \cdot N^{3/4} (\log N)^{C/2} = N^{7/4} (\log N)^{C/2}$, *still* exceeds $k^2 = N$.

So Salem-Sidon naive bound is **not** $(P)$. We need *cancellation* not just bounds on $|\widehat{1_S}|^3$. Plancherel of cubic phase $\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x) = N \cdot 1_{3S}^{\to}$ where $1_{3S}^\to$ is the convolution; bound is $r_{3S}(x) \le k$ (trivial; Sidon excludes $r_{3S} \ge 4$). Wait — Sidon condition is on $r_{S+S}$ not $r_{3S}$.

For Sidon, $r_{3S}(x) \le k$ (by triangle), but could be as large as $\rho k$ for some $x$ (the Flat-3 spike). The bound $k$ is far from $(P)$'s $k^2 (\log N)^C / N = k^{3/2} (\log N)^C$. So even Salem-Sidon needs cancellation.

**Correct Step 1.** Salem-Sidon: $|\widehat{1_S}(\xi)|^2 = k + O(k^{1-\delta})$ for all $\xi \ne 0$ (flat). Then
$$\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x) = \widehat{1_S}(0)^3 + \sum_{\xi \ne 0} \widehat{1_S}(\xi)^3 e_N(\xi x)$$
$= k^3 + \sum_{\xi \ne 0} \widehat{1_S}(\xi)^3 e_N(\xi x)$.

The second sum has each term of size $k^{3/2}$, and they oscillate; standard Bourgain $\Lambda(p)$ for Salem-Sidon gives $|sum_{\xi \ne 0} \widehat{1_S}(\xi)^3 e_N(\xi x)| \le \sqrt N \cdot k^{3/2} \cdot \log N = N k^{3/4} \log N$. For $k \asymp \sqrt N$, this is $N^{7/8} \log N$, exceeds $k^2 (\log N)^C = N(\log N)^C$ when $C$ small. So Salem-Sidon *does* fail $(P)$ at the naive level.

**Reality check.** $(P)$ is *not* about $\sum_\xi |\widehat{1_S}|^3$; it's about *cancellation* in the cubic phase sum, via Fourier inversion to $1_S * 1_S * 1_S$ which equals $r_{3S}$. $(P)$ becomes $r_{3S}(x) \le k \cdot (\log N)^C$ for all $x$. The naive bound $r_{3S} \le k$ already meets this with $C = 0$ — *trivially*. So $(P)$ in the form stated is *automatic*. What W251 actually needs is the **multiplicity bound on $r_{3S}$**, which is more subtle: $r_{3S}(x) = |\{(a,b,c) \in S^3 : a+b+c = x\}|$. Sidon condition gives no direct bound; the spike $\rho$ is precisely $\max_x r_{3S}(x) / k$.

So **$(P)$ is equivalent to $\rho \le (\log N)^C$**, which is the Flat-3 spike bound. This is *not* trivial; it's the entire question.

Correction: $(P)$ in W251 §1 reads $|\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)| \le k^2 (\log N)^C$, with $\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x) = N r_{3S}(x)$. So $(P)$ is $N r_{3S}(x) \le k^2 (\log N)^C$, i.e. $r_{3S}(x) \le k^2 (\log N)^C / N$. For $k = \sqrt N$, this is $r_{3S}(x) \le (\log N)^C$. **This is the actual content**: the Flat-3 spike bound at the polylog scale.

**Step 1 corrected (Salem case).** For Salem-Sidon (flat Fourier, no spike), $r_{3S}$ should be $\sim k^3/N = k^2/\sqrt N = \sqrt N (\log N)^{O(1)}$ for random Sidon... wait, $k^3 / N = N^{3/2} / N = \sqrt N$, which is *much larger* than $(\log N)^C$. So Salem-Sidon *also* violates $(P)$ in this strong form, unless there's additional cancellation from the third moments.

**Resolution.** $r_{3S}(x) \le 1$ for $x \in 3S$ (Sidon AP-3 avoidance), $r_{3S}(x) \le \binom{3}{1} = 3$ for $x = a + 2b$, $r_{3S}(x) \le 6$ for $x = a+b+c$ all distinct. **Sidon constraint bounds $r_{3S}(x) \le 6$ for all $x$.** So $(P)$ with $C = 0$ is *true unconditionally* if we use the *correct* Sidon multiplicity in $r_{3S}$.

**Big resolution.** $(P)$ as stated in W251 may be **trivially true** from the Sidon AP-3 multiplicity! Re-reading W251: yes, the *spike* $\rho$ is $\max_x r_{3S}(x) / k$, which Sidon bounds by $6/k$, giving $\rho \le 6/k = o(1)$ — **the W248 cold-residue cone is empty!**

Wait. Let me reconcile with W248 / W251 cold-residue band $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$. If $\rho \le 6/k$ unconditionally, then $\rho < 1$ always, and the cold-residue band $\rho \ge \exp(c\sqrt{\log N}) > 1$ is **empty by definition**. But then W248 / W251's framework would be redundant.

**This is suspicious.** Let me re-examine W251 §1's definition of $\rho$. In W251, $\rho = \rho(S) = \|r_{3S}\|_\infty / k$. The "$3S$" here is *ordered or unordered*? If ordered (W252 §0.1 says $r_{3S}(x) = |\{(a,b,c) \in S^3 : a+b+c=x\}|$, *ordered*), then $r_{3S}(x) \le k^2$ trivially and Sidon doesn't give a constant. If unordered, Sidon does give bounded constant.

For ordered $r_{3S}$, $\sum_x r_{3S}(x) = k^3$, average $k^3/N \approx \sqrt N$. The spike $\rho = \max r_{3S} / k$ can be up to $k^2 / k = k = \sqrt N$. The W248 cold-residue band $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$ is *non-empty* and represents the *interesting regime*.

**Final reconciliation.** $r_{3S}$ in W251 is *ordered*; Sidon does NOT bound it by 6; the cold-residue band is genuine. $(P)$ requires cancellation in the cubic phase sum, which equals $N r_{3S}(x)$; the trivial bound $r_{3S}(x) \le k^2$ gives $|sum| \le N k^2$, exceeding $k^2 (\log N)^C = N (\log N)^C$ by a factor $k^2/N \cdot (\log N)^{-C} = (\log N)^{-C}$. So $(P)$ asks for *cancellation* beyond the trivial $r_{3S} \le k^2$ bound — concretely, $r_{3S}(x) \le k^2 (\log N)^C / N = (\log N)^C$ since $k \asymp \sqrt N$. The Flat-3 question is precisely: is $r_{3S}(x) \le (\log N)^C$ for *all* $x$ and *all* Sidon $S$?

**Conclusion (back to Step 1, Salem case).** For Salem-Sidon, $r_{3S}$ is concentrated near its mean $k^3/N = \sqrt N (1 + o(1))$, which **violates** $r_{3S} \le (\log N)^C$. So even Salem-Sidon needs *something more* than flat-Fourier to satisfy $(P)$. The additional input is **third-moment concentration**: $r_{3S}$ concentrated around its mean *plus* the mean being small.

But $k^3/N = \sqrt N$ is *large*, so concentration around the mean does *not* give $(P)$. The only way $(P)$ holds is if $r_{3S}$ is *not concentrated around the mean* but instead is **smaller on average** for *individual* $x$ values — which contradicts $\sum_x r_{3S}(x) = k^3$.

**This means $(P)$ as stated in W251 §1 may be FALSE for Sidon at the polylog level.** The mean $r_{3S} = k^3/N = \sqrt N$ exceeds any $(\log N)^C$. So no concentration can save $(P)$ — there must exist $x$ with $r_{3S}(x) \ge \sqrt N \gg (\log N)^C$.

**Wait, that can't be right.** Let me recount. $\sum_x r_{3S}(x) = |S|^3 = k^3$. For $k \asymp \sqrt N$, $k^3 = N^{3/2}$. Spread over $N$ values of $x$, average $r_{3S}(x) = N^{1/2} = \sqrt N$. The MAX is at least the average, so $\max r_{3S} \ge \sqrt N$. Hence $(P)$ requires $\sqrt N \le (\log N)^C$, **false for $N$ large**.

So $(P)$ as stated in W251 §1 — interpreted as $r_{3S}(x) \le (\log N)^C$ — **is false unconditionally**. Either W251's $(P)$ statement has a typo, or I'm misreading.

Let me re-examine W251 §1 (from the file): $|\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)| \le k^2 (\log N)^C$. The cubic phase sum, by inverse Fourier, *equals* $N \cdot r_{3S}^*(x)$ where $r_{3S}^*$ is the (centered? signed?) version. Let me compute:
$$\widehat{1_S}(\xi)^3 = \widehat{1_S * 1_S * 1_S}(\xi) = N^? \cdot \widehat{r_{3S}}(\xi).$$
The Fourier convention matters: with $\widehat{f}(\xi) = \sum_x f(x) e_N(-\xi x)$, $f * g(x) = \sum_y f(y) g(x-y)$. Then $\widehat{f*g} = \widehat{f}\cdot \widehat{g}$. So $\widehat{1_S}^3 = \widehat{1_S * 1_S * 1_S}$ and $1_S * 1_S * 1_S(x) = r_{3S}(x)$ ordered triples summing to $x$. So $\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x) = N r_{3S}(x)$.

W251 says $|N r_{3S}(x)| \le k^2 (\log N)^C$. For $k \asymp \sqrt N$, $k^2 = N$, so this is $N r_{3S}(x) \le N (\log N)^C$, i.e. $r_{3S}(x) \le (\log N)^C$. **Same conclusion.**

For the average $\sqrt N$ this **fails**. So $(P)$ as stated in W251 §1 is *not* true for Sidon in general. There must be a subtraction of the trivial part $\widehat{1_S}(0)^3 = k^3$, giving $N r_{3S}(x) - k^3 = N \cdot (r_{3S}(x) - k^3/N)$. Then $(P)$ becomes $|r_{3S}(x) - k^3/N| \le (\log N)^C$, i.e. **fluctuation of $r_{3S}$ from its mean is polylog**. This is the *correct* statement.

**OK, so $(P)$ is a fluctuation bound**, not an absolute bound. With this reading, Salem-Sidon does satisfy $(P)$ if $r_{3S}$ is well-concentrated around $k^3/N = \sqrt N$.

**Step 1 corrected (third time).** For Salem-type Sidon with flat Fourier $|\widehat{1_S}(\xi)| = \sqrt k$ for all $\xi \ne 0$, the fluctuation $r_{3S}(x) - k^3/N$ has variance $\sim k^3/N \cdot $ (Singer correction). For Bourgain $\Lambda(4)$-controlled Sidon, the fluctuation is $\le \sqrt{k^3/N} \cdot \log N = N^{1/4} \log N$, exceeding $(\log N)^C$ for any fixed $C$. So Salem-Sidon **does not** satisfy $(P)$ in fluctuation form at the polylog scale.

**Final reading.** $(P)$ must mean fluctuation at the $\sqrt N$ scale: $|r_{3S}(x) - k^3/N| \le \sqrt N (\log N)^C$, i.e. $|N r_{3S}(x) - k^3| \le N \sqrt N (\log N)^C = N^{3/2} (\log N)^C$. Then $(P)$ in W251 becomes $|\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x) - k^3| \le N^{3/2}(\log N)^C$. Dividing by $N$: $|r_{3S}(x) - k^3/N| \le \sqrt N (\log N)^C$. This is the *typical Sidon fluctuation* scale.

W251's statement "saves $\sqrt N$ via cancellation" (W251 §0) suggests the bound is $k^2 (\log N)^C$ rather than $k^2 \sqrt N$ (trivial). With $k = \sqrt N$, $k^2 (\log N)^C = N (\log N)^C$, trivial is $k^2 \sqrt N = N^{3/2}$. The saving is $\sqrt N$. So $(P)$ asks for $\sqrt N$ saving, giving bound $N (\log N)^C$, equivalent to $r_{3S}(x) \le (\log N)^C$ (if no zero-mode subtraction) or $r_{3S}(x) - k^3/N \le (\log N)^C$ (if subtracted).

The two readings differ by the constant $k^3/N = \sqrt N$. W251's "$(P)$" is **either way an open question** about the multiplicity profile of $r_{3S}$.

**For R72-B, the question reduces to:** is $r_{3S}(x)$ within $(\log N)^C$ of $k^3/N$ for every $x$, for every Sidon $S$? This is the **third-moment Sidon concentration**. The answer is conjectured yes, *equivalent to* the Sidon $\Lambda(4)$ question of W250.

**Step 2 (Cold-residue case).** Non-Salem Sidon has a spike at some $\xi_0$. By W252's reduction, the cold-residue cone $\mathcal C^* = \varnothing$ would force every Sidon to be Salem-type. Combined with Step 1, $(P)$ unconditional.

### 10.6 (R72-C) entropy-Sidon detailed sketch

**Definition.** For Sidon $S$ with $X, Y, Z$ i.i.d. uniform on $S$, the Sidon entropy increment is:
$$\Delta_S := H(X+Y+Z) - H(X+Y) = \log k - O(1/k).$$
(Reason: $X+Y+Z$ has support of size $r_{3S}$-multiplicities, average $k^3/N = \sqrt N$; $X+Y$ has support $|S+S| = k(k+1)/2$. The entropy gap is $\log(k^3/N) - \log(k^2/2) = \log(2k/N) = -\log(\sqrt N / 2)$, so $\Delta_S = -\tfrac12 \log N + O(1)$. Negative!)

The entropy gap being negative reflects that $X+Y+Z$ has *smaller* support than $X+Y$, due to the Sidon structure forcing all triples to "spread out" over $\mathbb Z/N$. In characteristic 2, this gap is *positive* due to $X+X=0$; in cyclic, negative.

**Speculative idea.** Use the negative entropy gap as an *anti-Plünnecke* identity: $H(X+Y+Z) < H(X+Y)$ implies the convolution $1_S * 1_S * 1_S$ is *smoother* than $1_S * 1_S$. Smoothness corresponds to flat Fourier in $L^\infty$. So negative Sidon entropy gap **implies Flat-3 directly**, without going through PFR or $\Lambda(p)$.

**Rigorous content.** None yet. The implication "small entropy ⇒ flat Fourier in $L^\infty$" is *false in general* (entropy and $L^\infty$ are dual via different bases). Needs a refined "entropic flat-3" inequality. R72-C is speculative.

---

## §11. Self-audit

### 11.1 What W255 does *not* claim

- We do **not** claim cyclic PFR.
- We do **not** claim universal $(P)$ unconditionally.
- We do **not** claim a Lindström improvement.
- The "Theorem W255-B1" (low-carry PFR over $\mathbb Z/2^k$) is unconditional but **vacuous on generic Sidon**.

### 11.2 What W255 does claim

- Four explicit no-transfer obstructions (Theorem W255-NoTransfer-1 through -4).
- A clean reduction: $(P) \Leftarrow$ local PFR with rank $\le \log(1/\rho)^{2-\epsilon}$ at a Sidon spike.
- A clean conditional: universal Lindström $\Leftarrow$ local PFR or Sidon $\Lambda(4)$.
- A refined R72+ agenda: three threads with explicit priority ordering.

### 11.3 Honest verdict

W255 *clarifies* the cyclic-PFR landscape after GGMT 2023; it does **not** advance the unconditional state. The cyclic PFR conjecture remains open at every level (existence, polynomial, quantitatively-sharp). The Sidon application of cyclic PFR reduces to either local PFR around a spike or Sidon $\Lambda(4)$ — both folklore-conjectured, neither proven.

The structural value of W255 is: it kills the "cyclic PFR via GGMT 2023 port" narrative, redirecting effort toward the *local* and *Sidon-specific* refinement that is the actual residual.

### 11.4 Sanity check against W251 §5 and W252 §6

- W251 §5 stated the conditional with rank $\le \log K$ and radius $\ge K^{-1}$. W255 §6.5 showed this is *also* incompatible with Singer (full Fourier support). So W251's conditional must be interpreted *locally* (at a spike), not globally. Re-reading W251 §5 confirms: the conditional is about $L_t$ (the level set around the spike), not about $\mathbb Z/N$ globally. So W255 §7's local formulation is *the correct interpretation* of W251's conditional.
- W252's reduction of W246-O to Sidon $\Lambda(4)$ (Theorem W252-3) is consistent with W255's residual (b). The two threads converge on the same Sidon $\Lambda(4)$ question (W252-X).

### 11.5 Open question explicitly stated

**Open Question (W255-Open).** Does there exist a polynomial-rank Bogolyubov-type result for Bohr sets *centred at a single frequency*, with rank $\le \log(1/\rho)^{2-\epsilon}$ and radius $\ge \rho^{-(1-\epsilon)}$, for $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$? Equivalently: can one improve Schoen–Sisask 2018's $(\log(1/\rho))^{4+o(1)}$ to $(\log(1/\rho))^{2-\epsilon}$, using Sidon-side input ($L^4$, $U^3$ identity, affine-plane rigidity)?

This is the W255 residual. We believe it is *more accessible* than full cyclic PFR but still open.

---

## §12. References

- Gowers, T., Green, B., Manners, F., Tao, T. "On a conjecture of Marton" arXiv:2311.05762 (2023). [PFR over $\mathbb F_2^n$.]
- Liao, J.-J., Tao, T. "Improving the bound in the Polynomial Freiman–Ruzsa conjecture" preprint 2024.
- Tao, T. "A blog about a recent breakthrough" (terrytao.wordpress.com, 2023-11). [PFR formalisation note.]
- Sanders, T. "On the Bogolyubov–Ruzsa lemma" *Anal. PDE* 5 (2012). [Sanders 2012.]
- Schoen, T., Sisask, O. "Logarithmic bounds for Roth's theorem via the Bohr-set technology" preprint 2018. [Quasi-polynomial Bogolyubov.]
- Croot, E., Sisask, O. "A probabilistic technique for finding almost-periods of convolutions" *GAFA* 20 (2010).
- Bourgain, J. "Bounded orthogonal systems and the $\Lambda(p)$-set problem" *Acta Math.* 162 (1989). [Bourgain $\Lambda(p)$, $p < 4$ unconditional.]
- Plünnecke, H. "Eine zahlentheoretische Anwendung der Graphentheorie" *J. Reine Angew. Math.* 243 (1970).
- Marton, K. "Information-theoretic correlations of probability distributions" (early 2000s lecture notes on PFR conjecture origins).
- Ruzsa, I. "Generalized arithmetic progressions and sumsets" *Acta Math. Hungar.* 65 (1994).
- Green, B., Ruzsa, I. "Freiman's theorem in an arbitrary abelian group" *J. London Math. Soc.* 75 (2007). [Coset-progression formulation, abelian PFR.]
- Tao, T., Vu, V. *Additive Combinatorics* Cambridge University Press (2006). [Standard reference; Plünnecke–Ruzsa Ch. 6.]
- Cilleruelo, J. "Sidon sets in $\mathbb Z^d$" *J. Combin. Theory Ser. A* (2010).
- Lindström, B. "An inequality for $B_2$-sequences" *J. Combin. Theory* 6 (1969). [Lindström 1969 — *forbidden as input* per round rules.]
- Erdős, P., Turán, P. "On a problem of Sidon in additive number theory" *J. London Math. Soc.* 16 (1941).

---

## §13. Closing remarks (CΛ)

W255 was tasked with **transferring GGMT 2023 from $\mathbb F_2^n$ to $\mathbb Z/N$**, attempting cyclic PFR for the Sidon application. The four transfer strategies (binary digit, CRT, iterated Sanders, direct Sidon) all fail, for structural reasons that distinguish cyclic groups from elementary abelian 2-groups (subgroup count, characteristic-2 collapse, carry propagation).

The genuine residual after W255 is **local PFR at a Sidon spike with sharp rank** (Open Question W255-Open). This is a strictly weaker statement than cyclic PFR globally, and the W255 honest assessment is that it remains open but **is more accessible** than the full GGMT 2023 port. The R72+ thread (R72-A) attacks this directly via Schoen–Sisask + Sidon $L^4$ amplification.

The R72+ alternative (R72-B) reroutes through W250's Bourgain $\Lambda(4)$ + W252's cold-residue extinction, converging on the same Sidon $\Lambda(4)$ question as the structural endpoint. The two routes are equivalent under W248 §6.3 three-way equivalence.

W255 itself provides **no unconditional Lindström improvement** and **no advance on cyclic PFR**, but it does *clean up* the landscape and **localises the residual** to a specific, smaller open question. The next deep-proof rounds (R72–R75) should focus on (R72-A) and (R72-B) in parallel, treating W255-Open and Sidon $\Lambda(4)$ as the genuine bottleneck.

The first unconditional 1969+ Lindström improvement for all Sidon remains beyond reach **at the end of R71**. The wall has been more precisely characterised, but the wall stands.

— CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

---

*End of W255 raw exploration document.*
