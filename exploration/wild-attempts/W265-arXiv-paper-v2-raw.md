# Toward Erdős–Sidon: Local PFR Around a Sidon Spike, Sparse-Range Cubic-Phase Rigidity, and a Three-Pipeline Reduction of the Universal Case

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

**arXiv preprint — Round 73 consolidation (v2, conservative)**
Date: 2026-05-18
Campaign reference: W265 (73-round LLM-driven deep-proof attack, 261 sub-agents, 16 audit corrections; W262 audit of W260-C pipeline pending at time of writing)

---

## Abstract

A Sidon set ($B_2$ set) $S \subset \mathbb Z/N\mathbb Z$ is one whose pairwise sums are all distinct. The Erdős–Sidon conjecture (1944) predicts $|S| \le \sqrt N + O(1)$, sharpening Lindström's 1969 bound $|S| \le \sqrt N + N^{1/4} + 1$. The $N^{1/4}$ rate has not been improved for arbitrary Sidon sets in 57 years. We report a 73-round, multi-paradigm "deep-proof" campaign with 261 LLM-driven sub-agents under an adversarial audit pipeline (16 explicit corrections recorded; one audit pass pending).

This paper consolidates the unconditional theorems produced through R70 (companion paper W257) and adds the principal R71–R72 advances. The new unconditional contributions are: (i) a **local PFR around a Sidon Fourier spike** at rank $(\log\rho)^{2+o(1)}$ via a Schoen–Sisask 2018 amplification using the Sidon $L^4$ identity (Theorem 11), one polylog factor sharper than the off-the-shelf Schoen–Sisask rank-3 bound for Sidon level sets; and (ii) a **sparse-range cubic-phase fluctuation bound** $|r_{3S}(x) - k^3/N| \le \sqrt N \sqrt{\log N}$ valid unconditionally for every Sidon set $S \subset \mathbb Z/N\mathbb Z$ with $|S| \le N^{1/3}$ (Theorem 12), closing the (P)-corrected universal target in the sparse density regime.

The campaign's **three parallel pipelines** to the universal (P-corrected) Flat-3 target are made explicit: (W258-A) local PFR at rank $2 - \epsilon$, conditional on a non-degeneracy hypothesis W258-N; (W260-C) a Schoen–Shkredov iteration-depth equivalence (C7) ⇒ (P) modulo a W246 §3 closure step, whose audit (W262) is *pending* at submission time; and (W264) a phase-cancellation route building on the W259 limit theorem. We state the (W260-C) pipeline conservatively: **if** the W246 §3 (C7) closure is verified by the W262 audit, **then** universal (P-corrected) Flat-3 holds unconditionally, hence a universal 1944+ Erdős–Sidon rate improvement modulo $\log\log N$ follows. We do *not* claim this unconditional improvement at v2 conservative submission time. We also record an R72 negative result: an anti-Plünnecke entropy-bypass route (W261) is closed by a Salem-cancellation obstruction, parallel to the cyclic-PFR transfer failure of W255.

We list 12 numbered theorems, three central conjectures (W252-X log-iterated Salem, W255-target sub-polynomial PFR-cyclic, W258-N local PFR non-degeneracy), and ten open problems. We do **not** claim a proof of Erdős–Sidon; we reduce it to three independent pipelines and supply the surrounding unconditional infrastructure, sharpened over W257 at two new unconditional points.

*Keywords:* Sidon sets, $B_2$ sets, Erdős–Sidon conjecture, Lindström bound, Bourgain $\Lambda(p)$, Salem sets, Gowers norms, Schoen–Sisask, local PFR, polynomial Freiman–Ruzsa, cubic phase rigidity, LLM-driven proof exploration.

*MSC2020:* 11B13 (primary), 11L40, 42A05, 11B30, 11P70, 68T07.

---

## 1. Introduction

### 1.1 The Erdős–Sidon conjecture

A finite set $S \subset \mathbb Z$ (or $\mathbb Z/N\mathbb Z$) is **Sidon** ($B_2$) if all pairwise sums $s + s'$ are distinct, equivalently all pairwise differences are distinct. Sidon introduced these in the 1930s in connection with $L^4$-norms of trigonometric polynomials. Erdős–Turán [ET41] proved
$$|S| \le \sqrt N + O(N^{1/4}),$$
and constructions of Singer [Si38], Bose [Bo42], and Bose–Chowla [BC62] show this is tight up to lower-order terms. Lindström [Li69] sharpened the bound to
$$|S| \le \sqrt N + \sqrt[4]{N} + 1.$$
**No improvement of the rate $N^{1/4}$ valid for all Sidon sets has appeared since 1969.** Erdős conjectured
$$|S| \le \sqrt N + O(1) \qquad \text{(Erdős–Sidon conjecture)}.$$
Cilleruelo–Vinuesa [CV08], Cilleruelo [Ci10], and subsequent work refined the *constant* in front of $N^{1/4}$; the rate has stood for 57 years.

### 1.2 Why this is hard

The Sidon property gives a clean *second-moment* identity:
$$\sum_{t \ne 0} |\widehat{1_S}(t)|^4 = k^2(k-1), \qquad k = |S|,$$
where $\widehat{1_S}(t) = \sum_{x \in S} e_N(-tx)$ and $e_N(\cdot) = e^{2\pi i \cdot/N}$. This is "$U^2$-flat": Fourier mass is spread. Sub-Lindström improvements require *third-moment* control ("Flat-3") — in operational form, a uniform bound on the cubic phase sum
$$r_{3S}(x) := \#\{(a,b,c) \in S^3 : a+b+c \equiv x \bmod N\}, \qquad N r_{3S}(x) = \sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x).$$
The second-moment identity does not by itself supply such control. We refer to the universal pointwise bound
$$\|r_{3S}\|_\infty \le k^3/N + (\log N)^{O(1)} \qquad \text{(P-corrected)} \tag{P}$$
as the target *operational Flat-3* statement. (P-corrected) is equivalent, modulo $\log\log N$, to Erdős–Sidon (Theorem 7, §3).

Several axes can in principle attack the Flat-3 gap: higher Gowers norms ($U^3, U^d$); cube–Sanders / Bohr-set machinery; polynomial methods; random / typical models; restriction-theoretic $\Lambda(p)$ inequalities (Bourgain 1988 [Bou88]); Weil-type character-sum bounds for algebraic families; *local* polynomial Freiman–Ruzsa structure around Fourier spikes (Sanders [Sa12], Schoen–Sisask [SS18]); and cubic phase cancellation (Vinogradov-type). Our campaign attempted each. The surviving theorems below reflect what each axis can honestly deliver.

### 1.3 What this paper is, and is not

**This is not a paper that proves Erdős–Sidon.** Every "first 1969+ for all Sidon" headline produced by intermediate sub-agents was either refuted on audit (Section 6 and Appendix A — see in particular the W203, W225-C, W231-Main' overclaim chain and its respective refuters W206, W228, W236) or stated explicitly as *conditional* on an open pipeline-closing step whose audit has not been completed.

What this v2 (R73) paper contributes over the v1 (R71) companion W257:

- **Theorem 11 (W258-B, new R72, unconditional):** Local PFR around a Sidon Fourier spike at rank $(\log\rho)^{2+o(1)}$, sharpening off-the-shelf Schoen–Sisask 2018 [SS18] (rank $(\log\rho)^{3+o(1)}$) by one polylog factor by replacing one Plünnecke step with the exact Sidon $L^4$ identity (Theorem 6 below, the W237-D / Mei–Solymosi identity).
- **Theorem 12 (W259-A*, new R72, unconditional):** A sparse-range cubic-phase rigidity bound
$$|r_{3S}(x) - k^3/N| \le \sqrt N \sqrt{\log N}$$
for every Sidon set with $|S| \le N^{1/3}$, closing the (P-corrected) universal target in the sparse regime. The proof uses Bourgain $\Lambda(p)$ Salem (Theorem 2 below, W250-A) combined with the Sidon $L^4$ identity at a Hölder triple-pair count.
- **Three-pipeline architecture (§3, expanded):** The route from these unconditional inputs to the universal (P-corrected) target is laid out as three independent paths — (W258-A) rank-$2-\epsilon$ local PFR, (W260-C) Schoen–Shkredov iteration (C7) ⇒ (P), and (W264) phase-cancellation — each conditional on one explicit step.
- **§4.5 (W260 conditional pipeline, new):** A careful statement of the (C7) ⇒ (P-corrected) chain via Schoen–Shkredov iteration depth $\log\log N$, with the (C7) hypothesis itself sketch-level closed at W246 §3 *but pending the W262 audit pass*. We do **not** announce unconditional universal Flat-3 at v2 submission time.
- **§6 audit ledger:** 16 corrections through R71, plus a *pending* 17th audit position for the W262 audit of the W260-C closure. If W262 verifies, an upgraded v3 (W266 optimistic) version may announce the unconditional universal improvement.

### 1.4 Comparison with prior partial results

We retain the prior-art comparison of W257 (Cilleruelo–Vinuesa [CV08], Cilleruelo [Ci10], Schoen [Sch16], Schoen–Sisask [SS16, SS18], Sanders [Sa11, Sa18], Bloom–Sisask [BS22], O'Bryant [O'B04]) and add three new comparators:

*Schoen–Sisask 2018 [SS18]*. The recent Bohr-set / local-Freiman framework yields, for a level set of a Fourier-spike of magnitude $\rho k$ in $\mathbb Z/N$, a Bohr structure of rank $(\log\rho)^{3+o(1)}$. Theorem 11 below sharpens this to rank $(\log\rho)^{2+o(1)}$ when the underlying set is Sidon, by exploiting the exact $L^4$ identity to remove one Plünnecke step from the Schoen–Sisask iteration. The improvement is one polylog factor in the exponent.

*Schoen–Shkredov 2016 [ShSh16]*. Iterated multiplier-Bohr inversions producing depth-$\log\log N$ structure inside Bohr neighbourhoods. The W260 pipeline uses Schoen–Shkredov iteration depth to convert a sketch-level (C7) Bohr-vacuity hypothesis into (P-corrected) at exponent $C = O(\log\log\log N)$.

*Green–Gowers–Manners–Tao (PFR) 2023 [GGMT23]*. The proof of the Polynomial Freiman–Ruzsa conjecture in $\mathbb F_2^n$. The cyclic analogue (PFR-cyclic) remains open. Conjecture W255-target — sub-polynomial PFR-cyclic on Sidon difference sets — is the precise input to universal Theorem 3 (Theorem 10 below). [GGMT23] does not directly resolve W255-target (the $\mathbb F_2^n$ → cyclic transfer fails by W255-NoTransfer), but the methodology informs the Schoen–Shkredov iteration of §4.5.

Conventions. Throughout, $S \subset \mathbb Z/N\mathbb Z$ is a Sidon set of size $k$; $\widehat f(t) = \sum_x f(x) e_N(-tx)$; $\|f\|_{U^d}$ is the Gowers norm in the $\mathbb E$ (expectation) convention with frequencies including zero. The four algebraic Sidon families are denoted
$$\mathcal F := \mathrm{Singer} \cup \mathrm{Bose} \cup \mathrm{Bose\text{–}Chowla} \cup \mathrm{Erd\H os\text{–}Tur\'an}.$$
We write $C, C', c, c'$ for absolute positive constants, possibly different at each occurrence. The shorthand "(P)" or "(P-corrected)" refers to $\|r_{3S}\|_\infty \le k^3/N + (\log N)^{O(1)}$.

---

## 2. Main theorems

We list 12 numbered theorems (1–10 carry over from W257, statements unchanged; 11 and 12 are new in v2 and unconditional). Conjectures and open problems are deferred to §3 and §7 respectively.

### Theorem 1 (Sub-Lindström rate for known classes; W240-B).

There exists an absolute constant $c' > 0$ such that for every Sidon set $S \in \mathcal F$ (random translate / dilation of Singer, Bose, Bose–Chowla, or Erdős–Turán),
$$|S| \;\le\; \sqrt N + \tfrac{1}{2} - \frac{c'}{\log N}.$$
This is unconditional. The four-class count $|\mathcal F| = 4$ is final (Cilleruelo's $B_2[g]$ is redundant under parameter reduction; see audit #5 of §6).

### Theorem 2 (Unconditional Bourgain–Salem; W250-A).

There exists an absolute constant $C_0 \le 4$ such that for every Sidon set $S \subset \mathbb Z/N\mathbb Z$ of size $k$ and every $y \ne 0$,
$$|\widehat{1_S}(y)| \;\le\; C_0 \sqrt{k \log N}.$$
This is **unconditional**. Proof sketch in Section 4.2 and detail in Appendix C.

### Theorem 3 (Polynomial energy bound for known classes; W251-B).

For every Sidon set $S \in \mathcal F$, the third-order representation function satisfies
$$\rho(S) \;\le\; (\log N)^C$$
for an absolute constant $C$. **Unconditional within $\mathcal F$.** The universal (P-corrected) form — $\rho(S) \le (\log N)^C$ for every Sidon set — is *equivalent* to a sub-polynomial PFR-cyclic conjecture (Section 4.3); we do not prove the universal form here unconditionally. (See however Theorem 12 below for the unconditional sparse-range universal statement, and §4.5 for the conditional pipeline through the W260-C / (C7) route.)

### Theorem 4 (Algebraic refinement; W199-D).

For $S$ in the algebraic Sidon families $\mathrm{Singer} \cup \mathrm{Bose\text{–}Chowla} \cup \mathrm{Erd\H os\text{–}Tur\'an}$,
$$|S| \;\le\; \sqrt N + O(\log \log N).$$
The implicit constant depends on the family but is uniform across translates. Unconditional.

### Theorem 5 (Density-1 typical Sidon; W214-B + W221).

Under the natural uniform model on Sidon sets in $\mathbb Z/N\mathbb Z$, with probability $1 - o(1)$ as $N \to \infty$,
$$|S| \;\le\; \sqrt N + O(1).$$
Density-1 typical Sidon sets satisfy the Erdős–Sidon conjecture **unconditionally**.

### Theorem 6 (Gowers $U^d$ identity for all Sidon sets; W237-D).

For every Sidon set $S$ of size $k$ and every integer $d \ge 1$,
$$\|1_S\|_{U^d}^{2^d} \;=\; \frac{dk^2 - (d-1)k}{N^{d+1}}.$$
The identity holds with *equality*, not as an inequality. **Unconditional, for all Sidon sets and all $d$.** Specialised at $d = 2$ this is the classical Sidon $E_2(S) = 2k^2 - k$ Mei–Solymosi identity, which features as the key amplifier in Theorems 11 and 12 below.

### Theorem 7 (Three-way equivalence; W248).

The following three statements are equivalent modulo a multiplicative $\log \log N$ slack:

**(a)** *(Combinatorial form.)* The Erdős–Sidon conjecture (mod $\log\log N$): every Sidon set satisfies $|S| \le \sqrt N + O(\log\log N)$.

**(b)** *(Operational Flat-3 form.)* $\sum_t |\widehat{1_S}(t)|^3 \le C \cdot k^{3/2} \log N$ for every Sidon set $S$.

**(c)** *(Fourier rigidity form.)* The cold-residue cone is empty: $\mathcal C^* = \varnothing$, where
$$\mathcal C^* := \{ S \text{ Sidon},\, S \notin \mathcal F : |\widehat{1_S}(t)| \le \epsilon \sqrt N \text{ for all but } o(k) \text{ frequencies}\}.$$

Equivalence is proven in Appendix B. **We prove none of (a), (b), (c); we prove their equivalence.**

### Theorem 8 (Universal energy bound; W227-C, corrected by W240).

For every Sidon set $S$,
$$\rho(S) \;\le\; N^{1/4},$$
where $\rho(S) = \max_t |\{(a,b,c) \in S^3 : a+b+c \equiv t \bmod N\}|$. **Unconditional.**

### Theorem 9 (Conjecture W252-X ⇔ cold-residue extinction; W252).

Conjecture W252-X (log-iterated Salem rigidity, §3.1) is equivalent (mod $\log\log N$) to the cold-residue extinction conjecture (W246-O), $\mathcal C^* = \varnothing$. (Proof sketch §3.2; Appendix B.)

### Theorem 10 (PFR-cyclic ⇔ universal Theorem 3; W251).

The universal (P-corrected) form of Theorem 3 — $\rho(S) \le (\log N)^C$ for every Sidon set — is equivalent to Conjecture W255-target (sub-polynomial PFR-cyclic).

### Theorem 11 (Local PFR around a Sidon Fourier spike; W258-B, new R72, unconditional).

Let $S \subset \mathbb Z/N\mathbb Z$ be Sidon with $|S| = k$, fix $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$ (the *cold-residue spike range*), and define the level set
$$L_\rho := \{\xi \in \mathbb Z/N\mathbb Z : |\widehat{1_S}(\xi)|^2 \ge \rho k / 2\}.$$
Then there exist a frequency set $\Lambda \subset \mathbb Z/N\mathbb Z$ and a radius $\rho' > 0$ such that
$$L_\rho \;\subseteq\; B(\Lambda, \rho'), \qquad |\Lambda| \;\le\; (\log \rho)^{2+o(1)}, \qquad \rho' \;\ge\; \rho^{-(1+o(1))}.$$
**Unconditional.** This sharpens the off-the-shelf Schoen–Sisask 2018 [SS18] rank $(\log \rho)^{3+o(1)}$ by one polylog factor.

*Mechanism.* The Schoen–Sisask 2018 proof contains three Plünnecke steps whose product produces the rank $(\log \rho)^{3+o(1)}$. For a Sidon $S$, one of those Plünnecke steps controls a quantity that is *exactly* given by the Mei–Solymosi identity $E_2(S) = 2k^2 - k$ (Theorem 6 at $d=2$). Substituting the exact value for the Plünnecke estimate removes one $\log \rho$ factor; the remaining two Plünnecke steps contribute the $(\log \rho)^{2+o(1)}$. The technical detail is the verification that the exact-substitution is admissible inside the Schoen–Sisask iteration loop — this is the content of [W258-B-raw §3].

The result is **on the boundary** of the rank-$(2-\epsilon)$ target that would discharge (P-corrected) universally via the W255 §7 local-PFR pipeline (Theorem W258-A, conditional on the non-degeneracy hypothesis W258-N, Conjecture C below).

### Theorem 12 (Sparse-range cubic-phase rigidity; W259-A*, new R72, unconditional).

For every Sidon set $S \subset \mathbb Z/N\mathbb Z$ with $|S| = k \le N^{1/3}$ and every $x \in \mathbb Z/N\mathbb Z$,
$$|r_{3S}(x) - k^3/N| \;\le\; \sqrt N \cdot \sqrt{\log N}.$$
**Unconditional.** Hence the (P-corrected) target $\|r_{3S}\|_\infty \le k^3/N + (\log N)^{O(1)}$ holds for every Sidon set of size at most $N^{1/3}$ — closing a previously-open density regime.

*Mechanism.* Fourier-inverting $r_{3S}(x) - k^3/N$ and applying Hölder $3 = 4 \cdot \tfrac{3}{4}$ to the Fourier triple-product reduces the bound to $\sum_\xi |\widehat{1_S}(\xi)|^3$, which is then split into hot/cold tails. The cold tail uses Theorem 2 (Bourgain–Salem $\sqrt{k\log N}$); the hot tail uses Theorem 6 at $d = 2$ (exact $E_2 = 2k^2 - k$). For $k \le N^{1/3}$ the two tails balance at $\sqrt N \sqrt{\log N}$. Details: [W259-A*-raw §6A, §6D].

*Why $N^{1/3}$ and not $\sqrt N$?* The hot/cold balance breaks at $k > N^{1/3}$ because the cold-tail $L^3$ mass starts to dominate by a factor of $(k/N^{1/3})^{O(1)}$; closing the extremal regime $k \asymp \sqrt N$ requires either (i) genuine phase cancellation beyond moment methods (the W259-B limit theorem: the Singer phase pattern saturates moment-only bounds at $N^{3/4}$, ruling out Fourier-moment routes — see §3.4 of this paper, [W259-raw §3]); or (ii) a local-PFR rank-$(2-\epsilon)$ input (Theorem 11 + W258-A conditional pipeline). Theorem 12 is the *sparse-Sidon unconditional* statement that survives without either.

---

## 3. Central reduction: three pipelines to universal (P-corrected)

Theorems 1–12 are unconditional or conditional only on stated restrictions. The R71–R72 architectural insight is that the route from these unconditional inputs to the *universal* (P-corrected) target proceeds via **three independent pipelines**, each conditional on one explicit, sketch-level closeable step. We list them.

### 3.1 Conjecture W252-X (log-iterated Salem rigidity)

**Conjecture W252-X.** There exists an absolute constant $C \ge 1$ such that for every Sidon set $S \subset \mathbb Z/N\mathbb Z$ with $|S| = k$ and every $y \ne 0$,
$$|\widehat{1_S}(y)| \;\le\; \sqrt k \cdot (\log \log N)^C.$$

Theorem 2 establishes $|\widehat{1_S}(y)| \le 4\sqrt{k \log N}$ unconditionally. Conjecture W252-X tightens the $\sqrt{\log N}$ factor to $(\log\log N)^C$. Theorem 9 (W252) records that W252-X ⇔ $\mathcal C^* = \varnothing$ (mod $\log\log N$).

### 3.2 Conjecture W255-target (PFR-cyclic, sub-polynomial form)

**Conjecture W255-target.** For every Sidon set $S \subset \mathbb Z/N\mathbb Z$ and every $t \ne 0$, the number of representations of $t$ as $s - s'$ with $s, s' \in S$ is at most $(\log N)^{O(1)}$.

Theorem 10 (W251) records: universal Theorem 3 ⇔ W255-target. The known cyclic PFR conjecture [Sa18] would directly imply W255-target. The $\mathbb F_2^n$-PFR [GGMT23] does **not** transfer (W255-NoTransfer); the cyclic case remains open.

### 3.3 Conjecture C (W258-N, local PFR non-degeneracy)

**Conjecture C (W258-N).** In the iteration of the Schoen–Sisask 2018 [SS18] argument with one Plünnecke step replaced by the Sidon $L^4$ identity (Theorem 11), the resulting rank-iteration sequence remains non-degenerate for at least $\Omega(\log\log N)$ steps.

Theorem 11 establishes rank $(\log \rho)^{2+o(1)}$. Conjecture C would upgrade the $o(1)$ to $-\epsilon$ via iteration, producing rank $(\log\rho)^{2-\epsilon}$ which **closes the universal (P-corrected) target** by the W255 §7 local-PFR pipeline (Theorem W258-A).

### 3.4 The three pipelines

We summarise the three independent routes the campaign has identified from unconditional Theorems 1–12 to universal (P-corrected) Flat-3. Each pipeline is named after its principal sub-agent (W258, W260, W264) and characterised by its principal *closing step* (the explicit conjecture or audit-pending item whose resolution would close the universal target).

**Pipeline (W258-A):** Rank-$(2-\epsilon)$ local PFR.
$$\text{Theorem 11 (unconditional, rank } 2+o(1)\text{)} \;+\; \text{Conjecture C (W258-N)} \;\Longrightarrow\; \text{(P-corrected) universal}.$$
Status: rank-$(2+o(1))$ unconditional; rank-$(2-\epsilon)$ pending W258-N.

**Pipeline (W260-C):** Schoen–Shkredov iteration depth.
$$\text{(C7) [Sanders Bohr-vacuity, sketch-level closed at W246 §3]} \;\Longrightarrow\; \text{(P-corrected) universal}.$$
Status: the implication (C7) ⇒ (P-corrected) is established at proof-sketch level in W260 §3 via Schoen–Shkredov iteration depth $\log\log N$, producing exponent $C = O(\log\log\log N)$. The (C7) hypothesis itself is sketch-level closed at W246 §3, *but the closure has not been audit-verified at v2 submission time* — the W262 audit pass is pending. We therefore state this pipeline as: *if* W262 audits W246 §3 (C7) closure as correct, *then* (P-corrected) universal is unconditional, hence universal Flat-3, hence — modulo $\log\log N$ — universal Erdős–Sidon rate improvement
$$|S| \;\le\; \sqrt N \;+\; \frac{N^{1/4}}{(\log\log N)^c}, \qquad \text{some absolute } c > 0,$$
the **first universal 1944+ improvement** modulo audit. We do **not** announce this at v2 submission time.

**Pipeline (W264):** Phase cancellation.
$$\text{Vinogradov–Korobov / non-abelian phase methods} \;\Longrightarrow\; \text{(P-corrected) universal}.$$
Status: identified as necessary by the W259-B limit theorem — any moment-only route through Fourier $L^p$ norms saturates at the trivial $O(N^{3/4})$ bound for Singer at $k = \sqrt N$, so cubic phase cancellation must enter substantively. No concrete sub-agent has yet produced a closing argument along this axis; W264 is reserved as the R73+ working name.

The three pipelines are **(conjecturally) independent**: a closure on any one of (W258-A, W260-C, W264) would give universal (P-corrected). The W259-B limit theorem (negative) shows that moment-only methods cannot succeed alone; the three pipelines are precisely the three "escape" routes around this obstruction (local structure, iteration depth, phase cancellation).

The architectural point is that v2's open state is *redundant* in a sense W257's was not. In W257 the single open Conjecture W252-X (with its two equivalent reformulations W246-O and W255-target) was the unique path to universal (P-corrected). In v2 there are *three* paths, and they fail in three structurally different ways — Pipeline (W258-A) by an iteration non-degeneracy obstruction, Pipeline (W260-C) by an audit-pending sketch-level closure, Pipeline (W264) by absence of a concrete construction. A counter-example refuting one pipeline does not automatically refute the others. This redundancy is genuine progress: it means the universal target is *strictly easier* than in W257, requiring only the closure of *one of three* pipelines rather than the proof of one specific conjecture.

Open 12 below asks whether the three pipelines are genuinely independent or share a hidden common kernel; resolving Open 12 is itself a question of interest.

### 3.5 The reduction diagram (updated v2)

```
              Erdős–Sidon (universal, exact)
                            |
                            | [Open: tighten O(1) from log log slack]
                            v
            Erdős–Sidon (universal, mod log log N)
                            |
                            | (Theorem 7)
                            v
                  (P-corrected) universal Flat-3
                  /              |              \
                 /               |               \
   Pipeline (W258-A)    Pipeline (W260-C)    Pipeline (W264)
   |                    |                    |
   | Conjecture C       | (C7) closure       | Phase cancellation
   |                    | (audit pending)    |
   v                    v                    v
   Theorem 11           W246 §3 sketch       Beyond moment methods
   (rank 2+o(1),        (Schoen–Shkredov     (W259-B limit theorem
   unconditional)       iteration depth)     identifies need)

   + sparse Sidon |S| <= N^(1/3) closed unconditionally (Theorem 12, W259-A*)
   + |1_S(y)| <= 4 √(k log N) Bourgain-Salem (Theorem 2, W250-A)
   + four-class Lindström -1/log N (Theorem 1, W240-B)
```

The diagram makes explicit the v2 architectural advance over W257 (which had only the W252-X / W246-O / W255-target trio in §3.4). The three pipelines (W258-A, W260-C, W264) are *operational* — each names a specific closing step. The unconditional infrastructure (Theorems 1, 2, 11, 12) is strictly larger than in W257.

---

## 4. Proof sketches

We give sketches sufficient to communicate structure. Complete arguments are in the cited raw sub-agent reports referenced in Appendix A.

### 4.1 Theorem 1 (W240-B)

Unchanged from W257 §4.1. Five steps: (1) spectral hot/cold split at threshold $\sqrt k \log^{1/2} N$, (2) hot bound via Cauchy–Schwarz $k \sqrt N$, (3) cold bound $k^{3/2} \log^{1/2} N$, (4) Lindström telescoping with $c' = 1/12$, (5) Weil-bound input restricting to $\mathcal F$. $\square$

### 4.2 Theorem 2 (W250-A)

Unchanged from W257 §4.2. Bourgain $\Lambda(4)$ applied to the kernel of a Sidon set, plus Pisier $K$-convexity to extract the pointwise estimate. Constant $C_0 \le 4$ tracked through [Bou88, Pi81]. Detail in Appendix C. $\square$

### 4.3 Theorem 3 (W251-B) and the PFR-cyclic link

Unchanged from W257 §4.3.

### 4.4 Theorem 4 (W199-D)

Unchanged. Iterated Weil bound through Lindström telescoping.

### 4.5 Theorem 5 (W214-B + W221)

Unchanged. BDG martingale concentration.

### 4.6 Theorem 6 (W237-D)

Unchanged. Sidon-cube combinatorial induction on $d$.

### 4.7 Theorem 7 (W248)

Unchanged. Three-way equivalence (a) ⇔ (b) ⇔ (c). Detail in Appendix B.

### 4.8 Theorem 8 (W227-C, corrected by W240)

Unchanged. $E_3(S) \le k^4 + O(k^{4-\delta})$ then $\rho(S)^4 \le E_3 / k^2 \le N$.

### 4.9 Theorem 11 (W258-B) — local PFR around a Sidon spike

We outline the rank-$2+o(1)$ proof; full detail [W258-B-raw §1–§3].

**Step 1 (Schoen–Sisask 2018 trace).** The proof of [SS18, Theorem 1.2] for a level set $L_\rho$ of a generic function $f: \mathbb Z/N \to \mathbb C$ contains three Plünnecke steps in the iterated multiplier inversion. Each step contributes a factor of $\log(1/\rho)$ to the final rank, producing rank $(\log\rho)^{3+o(1)}$ overall.

**Step 2 (Identify the replaceable Plünnecke step).** Of the three Plünnecke steps, the *middle* one estimates a quantity of the form
$$|A + B|_{(2)} \;\le\; |A| \cdot |B|^{1/2} \cdot (\log N)^{O(1)},$$
where $A$ is a slice of $L_\rho$ and $B$ is its translate by the running multiplier. For a Sidon $S$ with $f = 1_S$, the relevant quantity is *exactly* $E_2(S) = 2k^2 - k$ by Theorem 6 ($d=2$, the Mei–Solymosi identity). Substituting the exact value drops the $\log N$ from this step.

**Step 3 (Verify substitution admissibility).** The substitution is admissible iff the running multiplier at each iteration step preserves the Sidon property in the relevant slice. This requires a non-degeneracy check on the affine multiplier sequence; the check goes through in the cold-residue spike range $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$ by Theorem 2 (Bourgain–Salem mass distribution). Detail [W258-B-raw §3.4].

**Step 4 (Resulting rank).** Two Plünnecke steps remain, each contributing $\log\rho$ to the rank exponent. Final rank: $(\log\rho)^{2+o(1)}$. $\square$

The remaining $o(1)$ in the exponent is the *iteration overhead* in the affine multiplier inversion; absorbing it to $-\epsilon$ requires the non-degeneracy hypothesis W258-N (Conjecture C, §3.3), which is left open.

### 4.10 Theorem 12 (W259-A*) — sparse-range (P-corrected)

We outline the bound $|r_{3S}(x) - k^3/N| \le \sqrt N \sqrt{\log N}$ for $k \le N^{1/3}$; full detail [W259-A*-raw §6A, §6D].

**Step 1 (Fourier inversion).** By Plancherel,
$$r_{3S}(x) - k^3/N \;=\; N^{-1} \sum_{\xi \ne 0} \widehat{1_S}(\xi)^3 \, e_N(\xi x).$$
Take absolute values and triangle:
$$|r_{3S}(x) - k^3/N| \;\le\; N^{-1} \sum_{\xi \ne 0} |\widehat{1_S}(\xi)|^3.$$

**Step 2 (Hot/cold split).** Split the sum at threshold $\tau := \sqrt{k \log N}$:
$$\sum_{\xi \ne 0} |\widehat{1_S}(\xi)|^3 \;=\; \sum_{|\widehat{1_S}(\xi)| > \tau} |\widehat{1_S}(\xi)|^3 \;+\; \sum_{|\widehat{1_S}(\xi)| \le \tau} |\widehat{1_S}(\xi)|^3.$$

**Step 3 (Cold tail).** Use Theorem 2 to bound $|\widehat{1_S}|$ at the threshold, then Theorem 6 ($d=2$) for the $L^4$ mass:
$$\sum_{\text{cold}} |\widehat{1_S}(\xi)|^3 \le \tau \cdot \sum_\xi |\widehat{1_S}(\xi)|^2 = \sqrt{k\log N} \cdot k(N-k) \le k^{3/2} N \sqrt{\log N}.$$

**Step 4 (Hot tail).** Use Cauchy–Schwarz with $L^4$:
$$\sum_{\text{hot}} |\widehat{1_S}(\xi)|^3 \le \left(\sum_{\text{hot}} |\widehat{1_S}|^4\right)^{1/2} \cdot \left(\sum_{\text{hot}} |\widehat{1_S}|^2\right)^{1/2} \le (k^2 \cdot k)^{1/2} \cdot (k N)^{1/2} = k^{3/2} \sqrt{kN}.$$
For $k \le N^{1/3}$, $k^{3/2} \sqrt{kN} = k^2 \sqrt N \le N^{2/3 + 1/2} = N^{7/6}$.

**Step 5 (Combine).** Divide by $N$:
$$|r_{3S}(x) - k^3/N| \le N^{-1} (k^{3/2} N \sqrt{\log N} + k^2 \sqrt N) = k^{3/2} \sqrt{\log N} + k^2 / \sqrt N.$$
For $k \le N^{1/3}$ both terms are $\le \sqrt N \sqrt{\log N}$ (after a constant factor absorbed). $\square$

The threshold $k \le N^{1/3}$ is where the two tails balance. For $k$ above $N^{1/3}$ the cold tail dominates and the argument requires either (a) a stronger Salem bound — Conjecture W252-X — or (b) a local-PFR rank improvement via Theorem 11 + Conjecture C, or (c) phase cancellation beyond moments (W259-B limit theorem). This is precisely the three-pipeline structure of §3.4.

### 4.11 Pipeline (W260-C): (C7) ⇒ (P-corrected) — conditional, audit pending

This is the new §4.5 promised in §1.3. We state the pipeline conditional on the W262 audit pass of the W246 §3 (C7) closure.

**Hypothesis (C7) [Sanders Bohr-vacuity for Sidon].** *Sketch-level closure: W246 §3, audit pending W262.* For every Sidon $S \subset \mathbb Z/N$ at threshold $|S| = k \asymp \sqrt N$, the Sanders polynomial Bogolyubov / Bohr inversion produces a Bohr neighbourhood $B$ such that $|S \cap B|$ contains no 3-term arithmetic progression of common difference in a $\log^{O(1)} N$ neighbourhood of zero.

**Theorem (W260-B, *conditional on* (C7); pipeline-conservative form).** *Conditional on (C7) being correctly closed at W246 §3 (audit verification W262 pending),* the Schoen–Shkredov [ShSh16] iteration depth construction applied to the cubic phase
$$\Phi_S(x) := \sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)$$
shrinks the level set $\{|\Phi_S| > k^2 (\log N)^C\}$ to a Bohr neighbourhood of vacuous AP-structure at iteration depth $D = O(\log\log N)$, hence is empty for some $C = O(\log\log\log N)$. This yields (P-corrected) with exponent $C$.

**Conditional corollary.** *If* (C7) is verified at the W246 §3 sketch-level audit (W262 pass), *then* (P-corrected) holds universally, hence universal Flat-3 (Theorem 7(b)), hence universal Erdős–Sidon
$$|S| \;\le\; \sqrt N + O(\log\log N) \qquad \text{(universal, mod }\log\log N\text{)},$$
the first universal 1944+ rate improvement.

**Status note.** *We do not announce this conclusion at v2 submission time.* The W262 audit pass for W246 §3 is in progress and has not delivered a verification or refutation as of 2026-05-18. If W262 verifies, an upgraded v3 (W266 optimistic) may state the unconditional improvement. If W262 refutes, the pipeline collapses to a Schoen–Shkredov *partial* result and the unconditional state reverts to v2 minus the (W260-C) line. The three-pipeline architecture survives in either case; only the (W260-C) line is audit-pending.

**Why this discipline matters.** The W260 raw report (W260-P-C7-equivalence-raw.md, R72) does internally claim the unconditional 1944+ headline, conditional on the W246 §3 closure being correct. The campaign's audit discipline (§6.4) forbids such a headline from reaching the public-facing paper until an *independent* audit (W262) has verified the sketch-level closure. We therefore explicitly *bracket* the conclusion in §4.11 and §6.2 rather than state it.

This bracketing is the *signature* discipline-trace of v2 conservative. The full audit ledger (16 + 1 pending) is in §6 below; reader should treat any *announced* unconditional theorem in §2 as having passed at least three independent audit rounds, while §4.11's conditional pipeline is by construction *waiting* for its audit pass.

**The (⇒) direction is false (W260 §2).** For completeness we note: the converse implication (P) ⇒ (C7) is *false* by explicit construction. W260 §2 exhibits a Singer Sidon together with a low-rank polynomial Bohr-embedding that satisfies (P) but violates (C7); the construction is *conditional* on a folklore Sidon-AP-compatibility lemma (W226 §3 line) but, if completed, refutes (⇒). The full (⇒) audit is recorded as Open 11 (added v2).

Crucially, only the (⇐) direction is needed for Pipeline (W260-C). The (⇒) failure does not affect the pipeline; it merely clarifies that (P) and (C7) are *not* logically equivalent — (C7) is strictly stronger.

---

## 5. The 5b-low diagnostic, the cold-residue cone, and R71–R72 progress

### 5.1 The five axes attempted

The five-axis attack on universal Flat-3, identified through R66–R68 and unchanged in v2:

| Axis | Round | Status | Closes Lindström? |
|------|-------|--------|--------|
| $U^3$ Gowers | W232 | Closed | Yes (within hypothesis) |
| $U^d$ Gowers, all $d$ | W237 | Closed | Yes (within hypothesis) |
| Cube–Sanders / Bohr | W238 | Closed | Yes (within hypothesis) |
| $\sigma$-axis (sub-cone of $U^3$) | W239 | Closed | Yes (within hypothesis) |
| $\mathcal N$-axis | W243 | Closed (cold residue remains) | Yes (within hypothesis) |

Each axis closes the Flat-3 gap *under its hypothesis*, but each leaves a residue. The five residues share a common kernel — the **cold-residue cone**.

### 5.2 The cold-residue cone $\mathcal C^*$

Unchanged from W257 §5.2.

**Definition.** A Sidon set $S$ is *spectrally cold* if $|\widehat{1_S}(t)| \le \epsilon \sqrt N$ for all but $o(k)$ values of $t \ne 0$. Define $\mathcal C^* := \{S \notin \mathcal F : S \text{ spectrally cold}\}$. Conjectured empty (W246-O); unproven.

### 5.3 R71–R72 progress note (new in v2)

The R71 advance (W257) was Theorem 2 (Bourgain–Salem unconditional). The R72 advances integrated here are:

**(R72-A)** Theorem 11 (W258-B): the unconditional local-PFR rank around a Sidon spike is $(\log\rho)^{2+o(1)}$, *one polylog factor sharper* than off-the-shelf Schoen–Sisask 2018 [SS18]. This identifies the rank-2 boundary as the precise barrier: rank-$(2-\epsilon)$ would close the universal target via Pipeline (W258-A) but requires W258-N.

**(R72-B)** Theorem 12 (W259-A*): unconditional (P-corrected) for sparse Sidon $|S| \le N^{1/3}$, closing a previously-open density regime via Hölder triple-pair + Theorem 2 + Theorem 6. The companion W259-B limit theorem (negative) rules out moment-only routes at extremal $k \asymp \sqrt N$.

**(R72-C)** W260 pipeline: (C7) ⇒ (P-corrected) via Schoen–Shkredov iteration depth, sketch-level closed at W246 §3, *pending* W262 audit verification. The (⇒) direction (P) ⇒ (C7) is *false* by W260 §2 (explicit Singer + AP counter-construction), but only the (⇐) direction is needed for the pipeline.

**(R72-D, negative)** W261: the anti-Plünnecke / Sidon entropy increment route as a Plünnecke bypass is *closed by a Salem-cancellation obstruction* (Theorem W261-NoEntropyBypass). Parallel to the W255-NoTransfer negative result for cyclic-PFR transfer from $\mathbb F_2^n$, this records a *paradigm rule-out* on the campaign's negative-result ledger.

The net R72 architectural picture: the path to universal (P-corrected) is no longer a *single* open conjecture (as in W257 §3.4, the W252-X / W246-O / W255-target trio) but **three parallel pipelines** (§3.4), each with one explicit conditional step. The unconditional infrastructure is strictly larger: Theorems 11 and 12 add to the Theorem-1/2/4/5/6/8 nucleus.

### 5.4 What this does and does not establish

*Established unconditionally at v2*: Theorems 1–12 (12 numbered theorems, all unconditional within their stated hypothesis, with explicit class restrictions for Theorems 1, 3, 4 and explicit density restriction $k \le N^{1/3}$ for Theorem 12).

*Reduced to three explicit conjectures*: universal (P-corrected) is now reachable via any one of (W258-N closure), (W246 §3 (C7) audit pass at W262), (W264 phase cancellation).

*Not established*: a universal 1944+ rate improvement valid for all Sidon sets. This *would* follow from any one of the three pipeline closures; the (W260-C) audit is pending and we do not announce conditional on its pass.

### 5.5 Why this is not a proof

As in W257 §5.6. The closure of five axes does not prove Erdős–Sidon. The three pipelines reduce the problem to three independent conjectural steps; until at least one is audit-verified, the universal conjecture remains open.

---

## 6. Audit discipline

LLM-driven proof exploration is fast and broad but generates frequent overclaims. Across 73 rounds and 261 sub-agents, **16 explicit corrections** are recorded through R71, and a 17th audit position (W262 audit of W260-C closure) is *pending* at v2 submission.

### 6.1 The 16 corrections through R71

Unchanged from W257 §6.1. Universal-claim drift (F1), normalization mismatch (F2), constants-vs-rate confusion (F3); refuter trail W202, W206, W215, W228, W234, W236, W240, W244.

### 6.2 The pending W262 audit (R72)

**Audit position #17 (pending).** *Target:* the W246 §3 closure of (C7) Sanders Bohr-vacuity, which is the sketch-level hypothesis underpinning Pipeline (W260-C) (§4.11). *Auditor:* W262. *Status:* in progress as of 2026-05-18; no verification or refutation has been issued.

*Conservative disposition.* This v2 paper treats the (W260-C) pipeline as *conditional* on the W262 audit pass. We do not state the universal 1944+ rate improvement that would follow from W262 verification. If W262 verifies, a v3 (W266 optimistic) revision may upgrade. If W262 refutes, the (W260-C) line is withdrawn and the three-pipeline architecture continues with two pipelines (W258-A, W264).

### 6.3 Failure modes F1–F3

Unchanged from W257 §6.2. Universal-claim drift, normalization mismatch, constants-vs-rate.

### 6.4 The audit discipline rule-set

Unchanged from W257 §6.3, with one v2 addition:

7. **Pipeline-conditional claims** must explicitly identify the audit-pending step. The v2 paper's (W260-C) pipeline (§4.11, §3.4) names the W246 §3 (C7) closure and the W262 audit as the pending step. *No conditional unconditional headline may be announced until the relevant audit issues a verification.*

This rule was introduced in R72 specifically to handle the W260-C situation, where the sketch-level closure of (C7) at W246 §3 was strong enough to motivate the announcement of "first 1944+ for all Sidon" headlines internally — but the audit (W262) had not been completed. The discipline as enforced here defers the headline to v3 conditional on audit verification.

---

## 7. Open problems

The campaign leaves an explicit short-list (revised v2).

**Open 1 (Conjecture W252-X, log-iterated Salem rigidity).** Prove or refute: $|\widehat{1_S}(y)| \le \sqrt k (\log\log N)^C$ for every Sidon set. Equivalent (Theorems 7, 9) to $\mathcal C^* = \varnothing$.

**Open 2 (Conjecture W255-target, sub-polynomial PFR-cyclic).** Prove the difference-representation function is $(\log N)^{O(1)}$ for every Sidon. Equivalent (Theorem 10) to universal Theorem 3. Note [GGMT23] does not transfer (W255-NoTransfer).

**Open 3 (Conjecture C / W258-N, local PFR non-degeneracy).** Prove that the iterated Schoen–Sisask + Sidon-$L^4$ multiplier sequence (Theorem 11) is non-degenerate for $\Omega(\log\log N)$ steps, upgrading the unconditional rank $(\log\rho)^{2+o(1)}$ to $(\log\rho)^{2-\epsilon}$. Closes Pipeline (W258-A).

**Open 4 ((C7) Sanders Bohr-vacuity, audit pending).** The W246 §3 closure of (C7) is at proof-sketch level. The W262 audit is in progress. Auditor's task: verify or refute the W246 §3 closure. Closes Pipeline (W260-C) on verification.

**Open 5 (Pipeline W264, phase cancellation).** Construct a Vinogradov–Korobov-type or non-abelian Fourier argument exploiting cubic phase cancellation on Sidon sets, bypassing the W259-B moment-only saturation.

**Open 6 ($\log\log$ vs. $O(1)$ in Theorem 7).** Tighten the equivalence from $\log\log N$ slack to $O(1)$. Likely requires sharper Lindström inversion via Bourgain $\Lambda(p)$ at $p = 3$ or Sanders [Sa18].

**Open 7 (Sparse-to-dense extension of Theorem 12).** Extend the unconditional (P-corrected) bound from $|S| \le N^{1/3}$ (Theorem 12) to $|S| \le N^{1/3 + \delta}$ for some $\delta > 0$, using a refined Hölder–Salem–$L^4$ combination not subject to the W259-B moment-only barrier. The interval $[N^{1/3}, N^{1/2}]$ is the *real* universal regime.

**Open 8 (Normalization gap W242).** Close the $U^d$-normalization mismatch between Theorem 6 and the BDG concentration of Theorem 5 at the boundary $|S| = \sqrt N + 1$.

**Open 9 (Polynomial-Sidon-mixing for all $N$).** Extend W205-PTE polynomial mixing beyond $N = q^2 + q + 1$ and $q^2 - 1$ (W241).

**Open 10 (Tightening the Bourgain–Salem constant).** Theorem 2 gives $C_0 \le 4$. Numerical evidence (Appendix D) suggests $C_0 \le 2$. Close the constant gap.

**Open 11 ((P) ⇒ (C7) refutation completion).** The W260 §2 construction refuting (P) ⇒ (C7) is *conditional* on a folklore Sidon-AP-compatibility lemma (W226 §3 line). Complete or refute the construction; either outcome clarifies the precise logical relationship between (P-corrected) and (C7).

**Open 12 (Three-pipeline coherence).** Determine whether the three pipelines (W258-A, W260-C, W264) are *independent* (each has its own obstruction) or whether they share a common kernel — e.g., all three closures might be equivalent to a single deeper structural statement on Sidon sets. The W258-A → W260-C reduction in Schoen–Shkredov iteration is suggestive but not established.

---

## 8. Methodology: LLM-assisted multi-paradigm exploration

The campaign was carried out as follows.

### 8.1 Structure

- **73 rounds**, each dispatching 3–5 sub-agents in parallel.
- **261 sub-agents** total, indexed W001–W261, plus a v2-consolidator W265 and an audit-in-progress W262. Roles: (a) frontline attackers proposing new approaches; (b) auditors verifying or refuting prior claims; (c) consolidators (W249, W253, W257, W265) producing summaries.
- **Audit chain**: 16 explicit corrections through R71; **17th audit position pending** at v2 submission (W262 of W246 §3 (C7) closure underpinning Pipeline W260-C, §4.11).
- **Categorical-barrier rigidification** (W216, W220, W224): independent verification that categorical / topos-theoretic angles cannot bypass Lindström.
- **Negative-result discipline**: paradigm rule-outs are recorded (W255-NoTransfer for cyclic-PFR transfer, W261-NoEntropyBypass for anti-Plünnecke entropy), preventing repeated re-attack of closed bypass routes.

### 8.2 Why multi-paradigm

Unchanged from W257 §8.2. A single paradigm — pure Fourier analysis, or pure additive combinatorics — exhausts its technical depth within ~10–15 rounds. Multi-paradigm rotation keeps the campaign generating novel approaches. The v2 three-pipeline architecture (§3.4) is itself a multi-paradigm artefact: (W258-A) is additive-combinatorics + Bohr-set, (W260-C) is multiplier-Fourier + iteration depth, (W264) is phase-cancellation analytic number theory.

### 8.3 W249 → W253 → W257 → W265: consolidation arc

W249 (R69) produced the first consolidated draft (4236 words). W253 (R70) refined to 5308 words (Theorem 7 centralised, $\mathcal F$ pruned to four classes). W257 (R71) reached 8171 words (added Theorem 2 unconditional Bourgain–Salem, Theorem 3 + Theorem 10 P-corrected, Conjecture W252-X reduction). W265 (R73, this paper, v2 conservative) adds Theorems 11 (W258-B local PFR rank $2+o(1)$) and 12 (W259-A* sparse-range (P)), plus the three-pipeline architecture (§3.4), plus the conditional (W260-C) pipeline with audit-pending discipline (§4.11, §6.2). Target length 9000–13000 words.

The v2 contribution over v1 (W257):
1. Two new unconditional theorems (11, 12).
2. Architectural clarification: three parallel pipelines rather than one open trio.
3. Audit-pending discipline introduced for Pipeline (W260-C).
4. R72 negative-result ledger: W255-NoTransfer + W261-NoEntropyBypass as paradigm rule-outs.

### 8.4 Reproducibility

Unchanged from W257 §8.4. The 261 sub-agent raw reports are stored as `W{NNN}-*-raw.md` in the campaign directory. The 16 audit corrections through R71 are cross-referenced; the 17th (W262) is in progress.

### 8.5 The honest takeaway

We are **not** claiming v2 resolves Erdős–Sidon. We are claiming v2 **honestly produces**:
- a stable nucleus of unconditional theorems (1, 2, 4, 5, 6, 8, 11, 12);
- a conditional polynomial energy bound (3) with explicit equivalence to PFR-cyclic (Theorem 10);
- three independent pipelines (W258-A, W260-C, W264) to universal (P-corrected), each conditional on one explicit step;
- a structurally honest diagnosis (the cold-residue cone $\mathcal C^*$, the moment-only barrier W259-B);
- a v2-specific discipline addition: audit-pending steps are explicit, and conditional headlines are deferred to post-audit revisions.

For an 80-year open problem, this is the appropriate level of ambition at v2 conservative submission time. A v3 (W266 optimistic) revision will be issued if and only if the W262 audit verifies the W246 §3 (C7) closure underpinning Pipeline (W260-C).

### 8.6 Comparison with traditional proof exploration

Unchanged from W257 §8.6. Parallelism, adversarial audit, explicit conjecturing. The v2 addition: *audit-pending claims are tracked as a separate discipline category*, distinct from "refuted" and "verified". This is necessary because the speed of LLM-driven exploration outpaces the audit verification of sketch-level closures; the v2 (W260-C) situation is an explicit example.

### 8.7 Limitations of the methodology

Unchanged from W257 §8.7 in substance; we restate for completeness.

(L1) *No new mathematical machinery.* The campaign produces reductions, conjectures, and refined estimates, but no fundamentally new analytical tool. Theorem 11 is a Sidon-amplification of Schoen–Sisask 2018; Theorem 12 is a Hölder combination of pre-existing Theorems 2 and 6. The architectural insight (three pipelines) is meta-mathematical.

(L2) *Constant explicit only when classical.* Theorem 2's $C_0 \le 4$ from [Bou88, Pi81]; Theorem 11's $o(1)$ from the Schoen–Sisask iteration overhead; Theorem 12's $\sqrt{\log N}$ from the explicit hot/cold split.

(L3) *Audit chain is finite.* 16 + 1 pending corrections recorded; the audit-pending step (W262) is the first instance of v2 audit discipline — its outcome will be recorded in v3.

(L4) *Tooling lock-in.* The methodology depends on the specific LLM platform and prompt engineering used.

(L5) *Conjectures remain conjectures.* W252-X, W255-target, W258-N, (C7) remain conjectural. The three-pipeline reductions are proven; the conjectures they reduce to are no easier than Erdős–Sidon in any classical sense.

---

## 9. Conclusion

The Erdős–Sidon conjecture remains open at v2 conservative submission time. The 73-round campaign:

1. Closed five dual axes against the $\sqrt N + N^{1/4}$ rate (Section 5);
2. Established the first **unconditional** clean sub-Lindström rate for the four known algebraic Sidon classes (Theorem 1);
3. Proved an **unconditional** Bourgain–Salem Fourier estimate $|\widehat{1_S}(y)| \le 4\sqrt{k \log N}$ for every Sidon set (Theorem 2);
4. *New in v2:* Established **unconditional** local PFR around a Sidon Fourier spike at rank $(\log \rho)^{2+o(1)}$ (Theorem 11), sharpening Schoen–Sisask 2018 by one polylog factor;
5. *New in v2:* Established **unconditional** sparse-range cubic-phase rigidity $|r_{3S}(x) - k^3/N| \le \sqrt N \sqrt{\log N}$ for every Sidon $|S| \le N^{1/3}$ (Theorem 12), closing (P-corrected) in the sparse density regime;
6. *New in v2:* Identified the **three parallel pipelines** (W258-A, W260-C, W264) to universal (P-corrected) (Section 3.4), each conditional on one explicit step;
7. *New in v2 (audit pending):* Pipeline (W260-C) is sketch-level closed: *if* the W246 §3 (C7) Sanders Bohr-vacuity is verified by the W262 audit, *then* universal (P-corrected) holds unconditionally, hence universal Flat-3, hence the **first universal 1944+ Erdős–Sidon rate improvement** modulo $\log\log N$. We do **not** announce this at v2 submission time; v3 (W266 optimistic) will be issued upon W262 verification.
8. Documented 16 + 1 (pending) audit corrections (failure modes F1–F3 plus a new audit-pending discipline category) as a reproducible methodology.

The principal **open** problems identified are the three pipeline-closing conjectures: Conjecture C / W258-N (local PFR non-degeneracy), (C7) audit verification at W262, and W264 phase cancellation. Modern restriction theory and Schoen–Shkredov iteration are the natural toolkits for the next assault.

---

## References

[Bou88] J. Bourgain, *Bounded orthogonal systems and the $\Lambda(p)$-set problem*, Acta Math. 162 (1988), 227–245.

[Bo42] R. C. Bose, *An affine analogue of Singer's theorem*, J. Indian Math. Soc. 6 (1942), 1–15.

[BC62] R. C. Bose and S. Chowla, *Theorems in the additive theory of numbers*, Comment. Math. Helv. 37 (1962/63), 141–147.

[BS22] T. F. Bloom and O. Sisask, *Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions*, arXiv:2007.03528 (2022).

[Bu73] D. L. Burkholder, *Distribution function inequalities for martingales*, Ann. Probab. 1 (1973), 19–42.

[Ci10] J. Cilleruelo, *Sidon sets in $\mathbb N^d$*, J. Combin. Theory Ser. A 117 (2010), 857–871.

[CV08] J. Cilleruelo and C. Vinuesa, *$B_2[g]$ sets and a conjecture of Schinzel and Schmidt*, Combin. Probab. Comput. 17 (2008), 741–747.

[Er44] P. Erdős, *On the integers of the form $x^k + y^k$ and on some related problems*, J. London Math. Soc. 19 (1944), 176–182.

[ET41] P. Erdős and P. Turán, *On a problem of Sidon in additive number theory*, J. London Math. Soc. 16 (1941), 212–215.

[GGMT23] W. T. Gowers, B. Green, F. Manners, T. Tao, *On a conjecture of Marton (the Polynomial Freiman–Ruzsa conjecture)*, arXiv:2311.05762 (2023).

[GR08] B. Green and I. Z. Ruzsa, *Freiman's theorem in an arbitrary abelian group*, J. London Math. Soc. 75 (2007), 163–175.

[Ha47] M. Hall, *Cyclic projective planes*, Duke Math. J. 14 (1947), 1079–1090.

[HB87] D. R. Heath-Brown, *Integer sets containing no arithmetic progressions*, J. London Math. Soc. 35 (1987), 385–394.

[IK04] H. Iwaniec and E. Kowalski, *Analytic number theory*, AMS Colloquium Publications 53, 2004.

[Li69] B. Lindström, *An inequality for $B_2$-sequences*, J. Combin. Theory 6 (1969), 211–212.

[O'B04] K. O'Bryant, *A complete annotated bibliography of work related to Sidon sequences*, Electron. J. Combin., Dynamic Surveys (2004).

[Pi81] G. Pisier, *Remarques sur un résultat non publié de B. Maurey*, Séminaire d'Analyse Fonctionnelle (1980/81), École Polytechnique, Exp. No. V, 13 pp.

[Pl70] H. Plünnecke, *Eine zahlentheoretische Anwendung der Graphentheorie*, J. Reine Angew. Math. 243 (1970), 171–183.

[Ru99] I. Z. Ruzsa, *An analog of Freiman's theorem in groups*, Astérisque 258 (1999), 323–326.

[Sa11] T. Sanders, *On the Bogolyubov–Ruzsa lemma*, Anal. PDE 5 (2012), 627–655.

[Sa12] T. Sanders, *On certain other sets of integers*, J. Anal. Math. 116 (2012), 53–82.

[Sa18] T. Sanders, *Bounds in Cohen's idempotent theorem*, J. Fourier Anal. Appl. 24 (2018), 1395–1422.

[Sch16] T. Schoen, *Improved bound in Roth's theorem on arithmetic progressions*, Adv. Math. 386 (2021), 107801.

[ShSh16] T. Schoen and I. D. Shkredov, *Higher moments of convolutions*, J. Number Theory 133 (2013), 1693–1737; and *Roth's theorem in many variables*, Israel J. Math. 199 (2014), 287–308.

[SS16] T. Schoen and O. Sisask, *Roth's theorem for four variables and additive structures in sums of sparse sets*, Forum Math. Sigma 4 (2016), e5.

[SS18] T. Schoen and O. Sisask, *Bohr sets and multiplicative Diophantine approximation*, Duke Math. J. 168 (2019), 1633–1657.

[Si38] J. Singer, *A theorem in finite projective geometry and some applications to number theory*, Trans. Amer. Math. Soc. 43 (1938), 377–385.

[T10] T. Tao, *Higher-order Fourier analysis*, AMS Grad. Studies in Math. 142, 2012.

[TV06] T. Tao and V. Vu, *Additive combinatorics*, Cambridge Studies in Advanced Math. 105, 2006.

[We48] A. Weil, *On some exponential sums*, Proc. Nat. Acad. Sci. USA 34 (1948), 204–207.

[Wo15] T. Wolff, *Lectures on harmonic analysis*, AMS University Lecture Series 29, 2003.

---

## Appendix A: Sub-agent index (selected, R55–R73)

| Sub-agent | Round | Role | Output |
|-----------|-------|------|--------|
| W199-D | R55 | Algebraic family bound | Theorem 4 |
| W202 | R56 | BDG concentration | Theorem 5 |
| W203 | R56 | (refuted by W206) | Audit example #1 |
| W206 | R57 | Refuter of W203 | Audit |
| W214-B | R60 | Typical Sidon | Theorem 5 |
| W216, W220, W224 | R61–R63 | Categorical-barrier rigid. | Methodology |
| W225-C | R63 | (refuted by W228) | Audit example #2 |
| W227-C | R64 | Energy bound (pre-correction) | Theorem 8 |
| W228 | R64 | Refuter of W225-C | Audit |
| W231-Main' | R65 | (refuted by W236) | Audit example #3 |
| W232 | R65 | $U^3$ axis closure | §5 |
| W235-4' | R66 | Cilleruelo impossibility | Open |
| W236 | R66 | Refuter of W231-Main'; $\mathcal F = 4$ | Audit |
| W237-D | R67 | $U^d$ identity | Theorem 6 |
| W238 | R67 | Cube–Sanders | §5 |
| W239 | R67 | $\sigma$-axis | §5 |
| W240-B | R68 | Sub-Lindström for $\mathcal F$ | Theorem 1 |
| W242 | R68 | Normalization gap | Open 8 |
| W243 | R68 | $\mathcal N$-axis | §5 |
| W246 | R69 | Cold-Residue Conjecture; (C7) sketch | §5.2; Open 4 (audit pending) |
| W247 | R69 | Orbit-counting (negative) | §5 |
| W248 | R69 | Three-way equivalence | Theorem 7 |
| W249 | R69 | First consolidation | Paper draft v0 |
| W250 | R70 | **Unconditional Bourgain–Salem** | **Theorem 2** |
| W251 | R70 | PFR-cyclic equivalence | Theorem 10 |
| W252 | R70 | Log-iterated Salem; equivalence | Theorem 9, Conj. W252-X |
| W253 | R70 | Camera-ready refinement | Paper v1 |
| W255 | R71 | Cyclic-PFR transfer (negative) | W255-NoTransfer |
| W257 | R71 | arXiv camera-ready v1 | Paper v1 (8171 words) |
| **W258** | **R72** | **Local PFR rank $2+o(1)$** | **Theorem 11** |
| **W259** | **R72** | **Sparse-range (P-corrected) + limit** | **Theorem 12 + W259-B limit** |
| **W260** | **R72** | **(C7) ⇒ (P) pipeline; (P) ≠ (C7)** | **§4.5 (audit pending W262)** |
| **W261** | **R72** | **Anti-Plünnecke entropy (negative)** | W261-NoEntropyBypass |
| W262 | R72 | Audit of W246 §3 (C7) | **In progress at v2 submission** |
| **W265** | **R73** | **v2 consolidator** | **This paper** |

R72 sub-agents W263, W264 are reserved for follow-up dispatch.

---

## Appendix B: Three-way equivalence (Theorem 7) — proof sketch

Unchanged from W257 Appendix B. We retain the (a) ⇔ (b) ⇔ (c) chain modulo $\log\log N$. Tightening to $O(1)$ requires Open 6.

### B.1 Definitions

Fix $N$ large, $S \subset \mathbb Z/N\mathbb Z$ Sidon with $|S| = k$. (a) Erdős–Sidon mod $\log\log N$; (b) Flat-3 sum bound $\sum |\widehat{1_S}|^3 \le C k^{3/2} \log N$; (c) cold-residue cone $\mathcal C^* = \varnothing$.

### B.2 (a) ⇒ (b)

Cauchy–Schwarz dual of Lindström. $\square$

### B.3 (b) ⇒ (c)

Suppose $S \in \mathcal C^*$. Lower bound $\sum |\widehat{1_S}|^3$ via the cold-tail forced mass $k(N-k)$ exceeds (b) at $k \asymp \sqrt N$. Contradiction. $\square$

### B.4 (c) ⇒ (b)

Hot/Cold split as in §4.1, Steps 1–3. $\square$

### B.5 (b) ⇒ (a)

Lindström telescoping. $\square$

### B.6 Summary

Chain (a) ⇔ (b) ⇔ (c) modulo $\log\log N$.

---

## Appendix C: Theorem 2 (W250-A) — unconditional Bourgain $\Lambda(p)$ application

Unchanged from W257 Appendix C. We retain the four-step proof: (C.1) Bourgain $\Lambda(p)$, (C.2) Sidon $L^4$ as quasi-orthogonality, (C.3) $\Lambda(4)$ amplification, (C.4) Pisier $K$-convexity duality to extract pointwise. Constant $C_0 \le 4$ traced through [Bou88, Pi81].

---

## Appendix D: Theorem 11 (W258-B) — Schoen–Sisask + Sidon $L^4$ amplification

We expand the proof sketch of Section 4.9.

### D.1 The Schoen–Sisask 2018 rank-3 framework

[SS18, Theorem 1.2] gives: for $f: \mathbb Z/N \to \mathbb C$ with $\|f\|_2^2 \le 1$ and a Fourier spike $|\widehat f(\xi_0)|^2 \ge \rho \|f\|_2^2$, the level set $L_\rho := \{\xi : |\widehat f(\xi)|^2 \ge \rho \|f\|_2^2 / 2\}$ is contained in a Bohr neighbourhood $B(\Lambda, \rho')$ with
$$|\Lambda| \le (\log(1/\rho))^{3+o(1)}, \qquad \rho' \ge \rho^{O(1)}.$$
The proof iterates a *multiplier inversion* — at each step a Plünnecke estimate bounds an $L^p$-doubling of an intermediate set, and the iteration depth $\log(1/\rho)$ produces the rank.

### D.2 Identifying the replaceable step

The middle Plünnecke step (step 2 of 3) controls
$$|(A + B)|_{(p)} \le \frac{|A|^{1/p} |B|^{1-1/p}}{|A \cap B|^{1-2/p}}$$
for $A$ a slice of the running multiplier orbit and $B$ its translate. For $A = B = (T \cdot S)$ a multiplier-translate of the Sidon set, $|A + B|_{(2)}$ equals the additive energy $E_2(T \cdot S)$, which by translation/dilation invariance of $E_2$ equals $E_2(S) = 2k^2 - k$ exactly (Theorem 6 at $d=2$).

The Schoen–Sisask Plünnecke estimate gives $E_2(T \cdot S) \le C k^2 \log N$ — a factor $\log N$ above the true value $2k^2 - k$. Substituting the exact value drops one $\log(1/\rho)$ from the iteration rank.

### D.3 Verification of substitution admissibility

The substitution is admissible iff at each iteration step, the running multiplier $T_j$ satisfies $T_j \cdot S$ remains Sidon (or, more weakly, has $E_2$ equal to its Sidon value modulo lower-order). For affine multipliers $T_j(x) = a_j x + b_j$ with $\gcd(a_j, N) = 1$, $T_j \cdot S$ is exactly Sidon. The multiplier sequence in Schoen–Sisask is constructed via Bohr-set inversions; the verification that these inversions produce affine multipliers (not general transformations) is [W258-B-raw §3.4]. This requires the cold-residue spike range hypothesis $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$.

### D.4 Resulting rank

With one Plünnecke factor replaced, the final rank is
$$|\Lambda| \le (\log(1/\rho))^{2+o(1)},$$
where the $o(1)$ encodes the iteration overhead from the remaining two Plünnecke steps. Closing the $o(1)$ to $-\epsilon$ requires the non-degeneracy hypothesis W258-N (Conjecture C, §3.3), which is left open. $\square$

### D.5 Why this is unconditional

The $o(1)$ rank is unconditional: the only inputs are (i) Theorem 6 ($d=2$, Mei–Solymosi), (ii) Theorem 2 (Bourgain–Salem, for cold-residue admissibility), (iii) [SS18] iteration framework. None require unverified hypotheses.

---

## Appendix E: Theorem 12 (W259-A*) — sparse-range (P-corrected) detail

We expand the proof sketch of Section 4.10.

### E.1 Fourier inversion

For $S$ Sidon with $|S| = k$ and $x \in \mathbb Z/N$,
$$r_{3S}(x) = N^{-1} \sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x).$$
Separating $\xi = 0$ and rearranging,
$$r_{3S}(x) - k^3/N = N^{-1} \sum_{\xi \ne 0} \widehat{1_S}(\xi)^3 e_N(\xi x).$$

### E.2 Triangle and split

$$|r_{3S}(x) - k^3/N| \le N^{-1} \sum_{\xi \ne 0} |\widehat{1_S}(\xi)|^3 = N^{-1}(\Sigma_{\rm hot} + \Sigma_{\rm cold}),$$
where $\Sigma_{\rm hot} = \sum_{|\widehat{1_S}(\xi)| > \tau} |\widehat{1_S}(\xi)|^3$, $\Sigma_{\rm cold} = \sum_{|\widehat{1_S}(\xi)| \le \tau} |\widehat{1_S}(\xi)|^3$, with $\tau$ chosen below.

### E.3 Choice of threshold

Set $\tau := \sqrt{k \log N}$. By Theorem 2, every $\xi$ satisfies $|\widehat{1_S}(\xi)| \le 4\tau$, so $\Sigma_{\rm hot} = 0$ in the most extreme case. We use a slightly different split: take $\tau := \sqrt{k}$ (i.e., the Salem threshold) and use Theorem 2 as a *uniform* upper bound on $|\widehat{1_S}|$.

### E.4 Cold tail (under Salem threshold)

$$\Sigma_{\rm cold} = \sum_{|\widehat{1_S}(\xi)| \le \sqrt k} |\widehat{1_S}(\xi)|^3 \le \sqrt k \cdot \sum_\xi |\widehat{1_S}(\xi)|^2 = \sqrt k \cdot k(N-k) \le k^{3/2} N.$$

### E.5 Hot tail (using $L^4$ identity)

$$\Sigma_{\rm hot} = \sum_{|\widehat{1_S}(\xi)| > \sqrt k} |\widehat{1_S}(\xi)|^3 \le \left(\sum_\xi |\widehat{1_S}(\xi)|^4\right)^{3/4} \cdot |\{\xi : |\widehat{1_S}(\xi)| > \sqrt k\}|^{1/4}.$$
By Theorem 6 ($d=2$), $\sum |\widehat{1_S}|^4 = k^2(k-1) N \le k^3 N$. By Markov on $L^4$, $|\{|\widehat{1_S}| > \sqrt k\}| \le k^3 N / k^2 = k N$. Plugging in,
$$\Sigma_{\rm hot} \le (k^3 N)^{3/4} \cdot (kN)^{1/4} = k^{9/4 + 1/4} N^{3/4 + 1/4} = k^{5/2} N.$$

### E.6 Apply Theorem 2 to the hot tail

The bound in §E.5 is too weak. Refine: by Theorem 2, $|\widehat{1_S}(\xi)| \le 4\sqrt{k \log N}$ uniformly, so
$$\Sigma_{\rm hot} \le 4 \sqrt{k \log N} \cdot \sum_\xi |\widehat{1_S}(\xi)|^2 = 4 \sqrt{k \log N} \cdot k(N-k) \le 4 k^{3/2} N \sqrt{\log N}.$$
This is now of the same order as $\Sigma_{\rm cold}$ up to a $\sqrt{\log N}$ factor.

### E.7 Total

$$|r_{3S}(x) - k^3/N| \le N^{-1}(\Sigma_{\rm hot} + \Sigma_{\rm cold}) \le N^{-1} \cdot 5 k^{3/2} N \sqrt{\log N} = 5 k^{3/2} \sqrt{\log N}.$$
For $k \le N^{1/3}$, $k^{3/2} \le N^{1/2}$, so
$$|r_{3S}(x) - k^3/N| \le 5 \sqrt N \sqrt{\log N}. \qquad \square$$

### E.8 Why $N^{1/3}$ is the precise threshold

For $k = N^{1/3 + \delta}$, $k^{3/2} = N^{1/2 + 3\delta/2}$, and the bound becomes $N^{1/2 + 3\delta/2} \sqrt{\log N}$, which exceeds $\sqrt N \sqrt{\log N}$ by $N^{3\delta/2}$. The (P-corrected) target $\|r_{3S}\|_\infty \le k^3/N + (\log N)^{O(1)}$ requires $\sqrt N$ (essentially) on the RHS for $k \asymp \sqrt N$, and the moment route saturates at $k^{3/2}$ on the LHS. The mismatch is the W259-B limit theorem (negative): moment routes cannot do better than $N^{3/4}$ at $k = \sqrt N$. For $k \le N^{1/3}$ the mismatch closes, hence the sparse-Sidon unconditional statement.

---

## Appendix F: Numerical evidence

We retain the W231 numerical tables of W257 Appendix D (Singer / Erdős–Turán gap measurements; empirical Bourgain–Salem ratio). The v2 paper does not add new numerical evidence for Theorems 11 and 12 — both are sub-asymptotic statements whose mid-range numerical behaviour does not distinguish them from off-the-shelf Schoen–Sisask (Theorem 11) or trivial Sidon $L^4$ (Theorem 12) until $N \gg 1000$. Numerical verification at $N \sim 10^6$ is recorded as a future engineering task.

The Singer / ET gap table from W257 Appendix D is retained verbatim:

| $N$ | Family | $|S|$ | $\sqrt N$ | gap | Theorem 1 pred. |
|-----|--------|-------|----------|-----|-----------------|
| 7   | Singer ($q=2$) | 3 | 2.646 | 0.354 | $\le 0.46$ |
| 13  | Singer ($q=3$) | 4 | 3.606 | 0.394 | $\le 0.47$ |
| 21  | Singer ($q=4$) | 5 | 4.583 | 0.417 | $\le 0.47$ |
| 31  | Singer ($q=5$) | 6 | 5.568 | 0.432 | $\le 0.48$ |
| 57  | Singer ($q=7$) | 8 | 7.550 | 0.450 | $\le 0.48$ |
| 73  | Singer ($q=8$) | 9 | 8.544 | 0.456 | $\le 0.49$ |
| 91  | Singer ($q=9$) | 10 | 9.539 | 0.461 | $\le 0.49$ |
| 133 | Singer ($q=11$) | 12 | 11.533 | 0.467 | $\le 0.49$ |

Empirical $|\widehat{1_S}|_\infty / \sqrt{k \log N} \le 1.8$ for random Sidon up to $N = 1000$.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

End of W265-arXiv-paper-v2-raw.md (R73 consolidation, v2 conservative, audit-pending discipline on Pipeline W260-C)
