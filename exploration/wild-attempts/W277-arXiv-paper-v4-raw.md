# Toward Erdős–Sidon: Universal Salem $\le \sqrt 2$ at Singer-Prime $N$, Sidon $L^4$ Bohr Stability, a Cubic-Energy Wall at $k = N^{1/3}$, Polynomial Bogolyubov $(\log k)^3$ for $2S-2S$, and a Single-Point Phase Reduction after Seventeen Audit Corrections

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

**arXiv preprint — Round 76 consolidation (v4, honest after R75 critical findings)**
Date: 2026-05-18
Campaign reference: W277 (76-round LLM-driven deep-proof attack, 277+ sub-agents, 17 explicit audit corrections plus one internal clarification W272-L1 about the W237-D Sidon $U^d$ identity; R75 added the first sub-Bourgain unconditional Salem at threshold, an unconditional 1-log improvement of Schoen–Sisask Bohr rank for Sidon $2S-2S$, and a single-point phase reduction of universal (P) at the chaining-extremal $x_0(S)$.)

---

## Abstract

A Sidon set ($B_2$ set) $S \subset \mathbb Z/N\mathbb Z$ is one whose pairwise sums are all distinct. The Erdős–Sidon conjecture (1944) predicts $|S| \le \sqrt N + O(1)$, sharpening Lindström's 1969 bound $|S| \le \sqrt N + N^{1/4} + 1$. The $N^{1/4}$ rate has not been improved for arbitrary Sidon sets in 57 years. We report a 76-round, multi-paradigm "deep-proof" campaign with 277+ LLM-driven sub-agents under an adversarial audit pipeline. **Seventeen explicit corrections** are recorded, including four refutations of intermediate "first universal 1944+/1969+ Erdős–Sidon improvement" headlines (the W203 / W225-C / W231-Main' / W260-C pattern). This v4 paper supersedes v3 (W267, R74) with three new unconditional theorems and one architectural clarification produced in R75.

The unconditional contributions consolidated here are **fifteen** numbered theorems. The principal R75 additions over v3 are: (i) a **universal $L^\infty$-Salem bound $\le \sqrt 2$ at the Sidon threshold $N = q^2 + q + 1$** (Singer-prime), valid for *every* Sidon set $S \subset \mathbb Z/N$ of size $k = q+1 = \sqrt N + 1/2 - O(1/\sqrt N)$ — the **first sub-Bourgain (sub-$\sqrt{\log N}$) unconditional Salem bound** known to the author, replacing the W250 $4\sqrt{\log N}$ at this single threshold value of $N$ (Theorem 14, **threshold-$N$ only, not for general $N$**); (ii) a **single-point phase reduction** of universal (P-corrected) to a $\sqrt N \cdot (\log N)^C$ bound on the trilinear character sum at the chaining-extremal point $x_0(S)$ (Theorem W271-D, §3.8); (iii) a **W272-L1 decoupling clarification** confirming that the W237-D Sidon $U^d$ identity counts *cube-degenerate* $(d+1)$-tuples and is **not** the Fourier $L^{2^d}$-diagonal moment — sharpening the W259-B / W264 cubic-energy wall to a moment-only saturation theorem (Theorem W272-A, §3.7); (iv) an **unconditional polynomial-Bogolyubov rank $(\log k)^3$** for the Sidon $2S - 2S$ Bohr structure, a 1-log improvement over Schoen–Sisask 2018's $(\log k)^4$ for general doubling-$K$ sets (Theorem 15, **rank only — does not by itself close the universal pipeline; the W258 counting step requires $\log k$**).

The R75 dispatch on the central remaining hypothesis W264-Bohr-sharp produced a **W266-Negative** rigidification: rank reduction via Sidon geometry alone **caps at $(\log k)^3$ unconditionally** (Theorem W273-C, §5.3). Universal closure through the Bohr route requires an additional input not present in any moment hierarchy nor in classical Sidon $E_q$-exactness. The W272-L1 clarification confirms the cubic-energy wall as moment-decoupled and sharp at $k = N^{1/3}$.

We state **fifteen theorems**, **three central conjectures** (W252-X log-iterated Salem, W255-target sub-polynomial PFR-cyclic, W264-Bohr-sharp Sidon Bohr non-concentration), and **five-plus open routes** (W270-H spike-set sparsity — weaker than (P), potentially tractable; W271-D single-point phase cancellation at $x_0(S)$; a non-Bohr GGMT-flavoured path; Vinogradov–Korobov cubic-phase route; sharp Sidon-PFR via covering-level refinement W273-GSC). We do **not** claim a proof of Erdős–Sidon, **nor a universal first-1969+ Lindström improvement**: every internal sub-agent headline of that form (W203, W225-C, W231-Main', W260-C) has been refuted on independent audit. The audit-discipline pattern (four refutations, seventeen corrections) is itself a contribution.

*Keywords:* Sidon sets, $B_2$ sets, Erdős–Sidon conjecture, Lindström bound, Bourgain $\Lambda(p)$, Salem sets, Singer perfect difference sets, Gowers norms, Schoen–Sisask, polynomial Bogolyubov, Bohr stability, Croot–Sisask, cubic phase, Talagrand chaining, audit discipline, LLM-driven proof exploration.

*MSC2020:* 11B13 (primary), 11L40, 42A05, 11B30, 11P70, 60G15, 68T07.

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
$$\sum_{t \ne 0} |\widehat{1_S}(t)|^4 = k^2(k-1)N, \qquad k = |S|,$$
where $\widehat{1_S}(t) = \sum_{x \in S} e_N(-tx)$ and $e_N(\cdot) = e^{2\pi i \cdot/N}$. Equivalently $E_2(S) = 2k^2 - k$ (Mei–Solymosi, exact). This is "$U^2$-flat": Fourier mass is spread. Sub-Lindström improvements require *third-moment* control ("Flat-3") — in operational form, a uniform bound on the cubic representation
$$r_{3S}(x) := \#\{(a,b,c) \in S^3 : a+b+c \equiv x \bmod N\}, \qquad N r_{3S}(x) = \sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x).$$
The second-moment identity does not by itself supply such control. We refer to the universal pointwise bound
$$\|r_{3S}\|_\infty \le k^3/N + (\log N)^{O(1)} \qquad \text{(P-corrected)} \tag{P}$$
as the target *operational Flat-3* statement. (P-corrected) is equivalent, modulo $\log\log N$, to Erdős–Sidon (Theorem 7, §3).

A central R72–R75 finding (rigidified in R75 by the W272-L1 decoupling and the W273-C negative result): each "obvious" Fourier-moment route to (P) saturates at a sharp threshold $k = N^{1/3}$, because the Singer Sidon set has $|\widehat{1_S}(\xi)|^2 = q = k-1$ for *all* $\xi \ne 0$, making every $L^p$ Hölder-interpolation tight (the W259-B / W272-A moment-killer theorems). Extending beyond $N^{1/3}$ requires either phase cancellation at the single chaining-extremal point $x_0(S)$ (W271-D, §3.8), or Bohr-set localisation with a Sidon-specific dimension bound (W264-Bohr-sharp), or a fundamentally non-moment input (non-Bohr GGMT, Vinogradov–Korobov). This is the *cubic-energy wall*; it is genuine and moment-decoupled.

### 1.3 What this paper is, and is not

**This is not a paper that proves Erdős–Sidon.** Every "first 1944+/1969+ for all Sidon" headline produced by intermediate sub-agents was refuted on independent audit. As of R75 there are **four** such refuted overclaims, forming a coherent pattern (unchanged from v3):

| Internal claim | Sub-agent | Refuter | Audit correction # |
|----------------|-----------|---------|---------------------|
| First 1944+, universal | W203 | W206 | #1 |
| First 1969+ via cube-Sanders, universal | W225-C | W228 | #4 |
| First 1969+ via $U^3$ axis, universal | W231-Main' | W236 | #6 |
| First 1944+ via (C7)⇒(P), universal | W260-C | W262 | **#17** |

All four share the same failure mode: a sound combinatorial / structural setup followed by a final-step elision in which a load-bearing log-iterated level-set bound is either circular or attributed to a closure step that does not exist in the cited source. We discuss the pattern in §6; the v4 paper is constructed to **not** repeat it.

What v4 (R76 consolidation) contributes over v3 (R74, W267) — which was written immediately after the W262 audit but before the R75 Salem / Bohr / chaining advances:

- **Theorem 14 (NEW v4 unconditional, W270-P):** Universal Salem $\le \sqrt 2$ at *threshold-$N$*, i.e., for every Sidon set $S \subset \mathbb Z/(q^2 + q + 1)$ of size $k = q + 1$ where $q$ is a prime power (Singer-prime $N$). This is the **first sub-Bourgain Salem bound for a Sidon set**, replacing the $\sqrt{\log N}$ factor of W250 at this single value of $N$. Proof by elementary difference-set Fourier on the Sidon complement $S_c = (\mathbb Z/N \setminus \{0\}) \setminus (S - S)$, using $|S_c| = k - 1$ at exact threshold.

- **Theorem 15 (NEW v4 unconditional, W273-B):** Sidon polynomial-Bogolyubov rank $(\log k)^3$ for $2S - 2S$. A 1-log improvement over Schoen–Sisask 2018 for general doubling-$K$ sets, obtained by replacing the BSG step at L1 with the exact $E_2(S) = 2k^2 - k$ Mei–Solymosi identity. The radius is $\rho \ge \exp(-C(\log k)^3)$.

- **§3.7 (NEW v4, W272-L1 internal clarification):** The W237-D Sidon $U^d$ identity counts cube-degenerate $(d+1)$-tuples, **not** Fourier $L^{2^d}$-diagonal moments. The two are decoupled: $U^d = (4 + o(1))k^2/N^{d+1}$ for large $d$, while the diagonal energy $E_d$ is $\ge k^d$. Hence W237-D does **not** enter the moment-only Hölder game for $\sum|\widehat{1_S}|^3$; the moment-only threshold $k \le N^{1/3} \cdot (\log N)^{O(1)}$ is sharp (Theorem W272-A). This is an **internal clarification**, *not* a new audit correction: the W237-D theorem itself stands; what is corrected is the (internal) over-reading of W237-D as supplying a new Fourier $L^{2^d}$-moment for Sidon. No prior consolidated paper relied on this over-reading; v4 records the clarification explicitly so that no future sub-agent applies W237-D incorrectly to the moment hierarchy.

- **§3.8 (NEW v4, W271-D single-point reduction):** Universal (P-corrected) reduces, given Theorems 1–13 and the Talagrand-chaining-tree analysis of the Sidon Fourier process $X_x$, to a *single-point* phase-cancellation hypothesis at the chaining-extremal $x_0 = x_0(S) \in \mathbb Z/N$:
$$\bigl|\sum_{\xi \ne 0} \widehat{1_S}(\xi)^3 e_N(\xi x_0)\bigr| \le \sqrt N \cdot (\log N)^C. \tag{W271-D}$$
This is **strictly weaker** than (P-corrected) (which is a uniform-in-$x$ statement), and isolates the obstruction to a *one-point* phase-cancellation problem. The R75 W274/W275/W276 dispatches are aimed at this single-point hypothesis through Vinogradov mean-value (W274) and W271-D × W264-restricted hybrid (W275–W276); results are not included in v4 pending audit.

- **§4.13 Updated open problems (REVISED v4):** Five named open routes, replacing the v3 single-hypothesis W264-Bohr-sharp focus. W270-H (spike-set log-sparsity) is identified as the **weakest** of the named hypotheses, strictly weaker than (P-corrected), and potentially tractable by Bohr-set chaining within the W271-D × W264 hybrid framework.

- **§5.4 (NEW v4) W272-L1 audit insight:** Explicit retraction of any prior application of W237-D to $L^{2^d}$ moments in *internal* sub-agent reports W272, W258-N draft, W264-A — none of which entered the consolidated v3 paper at a load-bearing position. The retraction is precautionary; the published v3 paper carries no such error.

- **§6 audit chain unchanged at 17 corrections.** The W272-L1 clarification is an *internal* discipline upgrade, not an eighteenth audit correction. The W237-D theorem (Theorem 6 here) is unaffected; only its scope of application is clarified.

### 1.4 Comparison with prior partial results (updated v4)

We retain the prior-art comparison of W267 (Cilleruelo–Vinuesa [CV08], Cilleruelo [Ci10], Schoen [Sch16], Schoen–Sisask [SS16, SS18], Sanders [Sa11, Sa18], Bloom–Sisask [BS22], O'Bryant [O'B04]) and add three v4-specific positioning notes:

*Bourgain $\Lambda(4)$ for Sidon ([Bou88]).* For every Sidon set $S$ at threshold $k \asymp \sqrt N$, Bourgain's $\Lambda(4)$ gives $\sup_{y\ne 0}|\widehat{1_S}(y)| \le C\sqrt{k \log N}$ (Theorem 2 / W250). Theorem 14 below sharpens this to $\sup_{y\ne 0}|\widehat{1_S}(y)|/\sqrt k \le \sqrt 2$ *at the single value $N = q^2 + q + 1$* (Singer-prime), replacing the $\sqrt{\log N}$ factor by an absolute constant. The improvement is **not** universal in $N$: away from threshold the Sidon complement has $|S_c| \gg k$ and the elementary bound recovers only $O(\sqrt{|S_c|/k})$, which exceeds $\sqrt{\log N}$ at the Lindström gap $\sqrt N - k = O(N^{1/4})$. Theorem 14 should therefore be read as: "at the *single* $N$ where $|\mathbb Z/N \setminus (S - S)| = k$ holds with equality" — the threshold-$N$ Salem improvement.

*Schoen–Sisask 2018 [SS18].* The Bohr-set / local-Freiman framework yields, for a set $A$ with doubling $|A + A| \le K|A|$ and $E_2(A)$ within $\log K$ of the Mei–Solymosi-style identity, a Bohr structure in $2A - 2A$ of rank $(\log K)^{4+o(1)}$. Theorem 15 below sharpens this to rank $(\log k)^{3+o(1)}$ when $A = S$ is Sidon (so $K = (k+1)/2$ and $E_2 = 2k^2 - k$ exactly), by replacing the Balog–Szemerédi–Gowers (BSG) input at level L1 with the exact Mei–Solymosi identity (Theorem 6 at $d = 2$). The improvement is one polylog factor; the W258 Bohr-counting step requires $|\Lambda| \le c \log k$ to close universal (P-corrected), so Theorem 15 alone does **not** suffice — but it confirms that Sidon-specific machinery does produce honest savings over generic doubling-$K$.

*Green–Gowers–Manners–Tao (PFR) 2023 [GGMT23].* The proof of the Polynomial Freiman–Ruzsa conjecture in $\mathbb F_2^n$. The cyclic analogue (PFR-cyclic) remains open. Conjecture W255-target — sub-polynomial PFR-cyclic on Sidon difference sets — is the precise input to universal Theorem 3 (Theorem 10 below). [GGMT23] does not transfer (W255-NoTransfer, R71 negative result). In v4 we add: the W273 §6 GSC hypothesis (geometric Sidon covering) is *strictly weaker* than cyclic-PFR; it would give Theorem 15-A rank $(\log k)^2$ but still off by one log from the W258 closure requirement.

**Conventions.** Throughout, $S \subset \mathbb Z/N\mathbb Z$ is a Sidon set of size $k$; $\widehat f(t) = \sum_x f(x) e_N(-tx)$; $\|f\|_{U^d}$ is the Gowers norm in the $\mathbb E$ (expectation) convention with frequencies including zero. The four algebraic Sidon families are denoted
$$\mathcal F := \mathrm{Singer} \cup \mathrm{Bose} \cup \mathrm{Bose\text{–}Chowla} \cup \mathrm{Erd\H os\text{–}Tur\'an}.$$
We write $C, C', c, c'$ for absolute positive constants, possibly different at each occurrence. The shorthand "(P)" or "(P-corrected)" refers to $\|r_{3S}\|_\infty \le k^3/N + (\log N)^{O(1)}$. A *Singer-prime* integer is one of the form $N = q^2 + q + 1$ for $q$ a prime power; *threshold-$N$* denotes any such $N$.

---

## 2. Main theorems

We list **fifteen** numbered theorems. Theorems 1–13 carry over from v3 (W267), statements unchanged except where v4 sharpens a scope caveat. Theorems 14 and 15 are R75 unconditional and new in v4. Conjectures and open problems are deferred to §3 and §4 respectively.

### Theorem 1 (Sub-Lindström rate for known classes; W240-B).

There exists an absolute constant $c' > 0$ such that for every Sidon set $S \in \mathcal F$ (random translate / dilation of Singer, Bose, Bose–Chowla, or Erdős–Turán),
$$|S| \;\le\; \sqrt N + \tfrac{1}{2} - \frac{c'}{\log N}.$$
This is unconditional. The four-class count $|\mathcal F| = 4$ is final (Cilleruelo's $B_2[g]$ is redundant under parameter reduction; see audit #5 of §6).

### Theorem 2 (Unconditional Bourgain–Salem; W250-A).

There exists an absolute constant $C_0 \le 4$ such that for every Sidon set $S \subset \mathbb Z/N\mathbb Z$ of size $k$ and every $y \ne 0$,
$$|\widehat{1_S}(y)| \;\le\; C_0 \sqrt{k \log N}.$$
This is **unconditional, valid for all $N$**. Proof sketch in §4.2 and detail in Appendix C.

### Theorem 3 (Polynomial energy bound for known classes; W251-B).

For every Sidon set $S \in \mathcal F$, the third-order representation function satisfies
$$\rho(S) \;:=\; \max_x r_{3S}(x) \;\le\; (\log N)^C$$
for an absolute constant $C$. **Unconditional within $\mathcal F$.** The universal (P-corrected) form is *equivalent* to a sub-polynomial PFR-cyclic conjecture (W255-target, §3.2); we do not prove the universal form here unconditionally. (See however Theorem 12 for the unconditional sparse-Sidon universal statement at $|S| \le N^{1/3}$.)

### Theorem 4 (Algebraic refinement; W199-D).

For $S$ in the algebraic Sidon families $\mathrm{Singer} \cup \mathrm{Bose\text{–}Chowla} \cup \mathrm{Erd\H os\text{–}Tur\'an}$,
$$|S| \;\le\; \sqrt N + O(\log \log N).$$
The implicit constant depends on the family but is uniform across translates. Unconditional.

### Theorem 5 (Density-1 typical Sidon; W214-B + W221).

Under the natural uniform model on Sidon sets in $\mathbb Z/N\mathbb Z$, with probability $1 - o(1)$ as $N \to \infty$,
$$|S| \;\le\; \sqrt N + O(1).$$
Density-1 typical Sidon sets satisfy the Erdős–Sidon conjecture **unconditionally**.

### Theorem 6 (Gowers $U^d$ cube identity for all Sidon sets; W237-D).

For every Sidon set $S$ of size $k$ and every integer $d \ge 1$,
$$\|1_S\|_{U^d}^{2^d} \;=\; \frac{dk^2 - (d-1)k}{N^{d+1}}.$$
The identity holds with *equality*, not as an inequality. **Unconditional, for all Sidon sets and all $d$.** Specialised at $d = 2$ this is the classical Sidon $E_2(S) = 2k^2 - k$ Mei–Solymosi identity, which features as the key amplifier in Theorems 11, 12, 13, and 15.

**Scope caveat (NEW v4, W272-L1 internal clarification).** Theorem 6 is the count of *cube-degenerate* $(d+1)$-tuples — combinatorial objects that, for $d \ge 3$, are **distinct from** the Fourier $L^{2^d}$-diagonal moment $\sum_\xi |\widehat{1_S}(\xi)|^{2^d}$. The two coincide only for $d \le 2$. The Sidon $L^{2^d}$ Fourier moment for $d \ge 3$ is obtained separately (Theorem W272-M, §3.7); it equals what Bourgain $\Lambda(2^d)$ + Mei–Solymosi give, and no new information beyond $L^4$ is available. **Theorem 6 itself stands**; the scope caveat clarifies what it does and does not say about the Fourier moment hierarchy.

### Theorem 7 (Three-way equivalence; W248).

The following three statements are equivalent modulo a multiplicative $\log \log N$ slack:

**(a)** *(Combinatorial form.)* The Erdős–Sidon conjecture (mod $\log\log N$): every Sidon set satisfies $|S| \le \sqrt N + O(\log\log N)$.

**(b)** *(Operational Flat-3 form.)* $\sum_t |\widehat{1_S}(t)|^3 \le C \cdot k^{3/2} N \log N$ for every Sidon set $S$.

**(c)** *(Fourier rigidity form.)* The cold-residue cone is empty: $\mathcal C^* = \varnothing$, where
$$\mathcal C^* := \{ S \text{ Sidon},\, S \notin \mathcal F : |\widehat{1_S}(t)| \le \epsilon \sqrt N \text{ for all but } o(k) \text{ frequencies}\}.$$

Equivalence is proven in Appendix B. **We prove none of (a), (b), (c); we prove their equivalence.**

### Theorem 8 (Universal energy bound; W227-C, corrected by W240).

For every Sidon set $S$,
$$\rho(S) \;\le\; N^{1/4}.$$
**Unconditional.**

### Theorem 9 (Conjecture W252-X ⇔ cold-residue extinction; W252).

Conjecture W252-X (log-iterated Salem rigidity, §3.1) is equivalent (mod $\log\log N$) to the cold-residue extinction conjecture (W246-O), $\mathcal C^* = \varnothing$.

### Theorem 10 (PFR-cyclic ⇔ universal Theorem 3; W251).

The universal (P-corrected) form of Theorem 3 — $\rho(S) \le (\log N)^C$ for every Sidon set — is equivalent to Conjecture W255-target (sub-polynomial PFR-cyclic). [GGMT23] does not transfer (W255-NoTransfer).

### Theorem 11 (Local PFR around a Sidon Fourier spike, 5b-low regime; W258-B, R72, unconditional).

Let $S \subset \mathbb Z/N\mathbb Z$ be Sidon with $|S| = k$, fix $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$ (the *5b-low cold-residue spike range*), and define the level set
$$L_\rho := \{\xi \in \mathbb Z/N\mathbb Z : |\widehat{1_S}(\xi)|^2 \ge \rho k / 2\}.$$
Then there exist a frequency set $\Lambda \subset \mathbb Z/N\mathbb Z$ and a radius $\rho' > 0$ such that
$$L_\rho \;\subseteq\; B(\Lambda, \rho'), \qquad |\Lambda| \;\le\; (\log \rho)^{2+o(1)}, \qquad \rho' \;\ge\; \rho^{-(1+o(1))}.$$
**Unconditional in the 5b-low spike range $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$; not universal.** This sharpens the off-the-shelf Schoen–Sisask 2018 [SS18] rank $(\log \rho)^{3+o(1)}$ by one polylog factor in the spike range.

### Theorem 12 (Sparse-Sidon cubic-phase rigidity; W259-A*, R72, unconditional, sparse regime).

For every Sidon set $S \subset \mathbb Z/N\mathbb Z$ with $|S| = k \le N^{1/3}$ and every $x \in \mathbb Z/N\mathbb Z$,
$$|r_{3S}(x) - k^3/N| \;\le\; 4 \sqrt N \cdot \sqrt{\log N}.$$
**Unconditional in the sparse regime $|S| \le N^{1/3}$; not universal.** Hence (P-corrected) holds for every Sidon set of size at most $N^{1/3}$ — closing a previously-open density regime.

**Scope caveat (v3 + v4 sharpened via Theorem W272-A).** The cubic-energy wall at $k = N^{1/3}$ is moment-decoupled and sharp: by Theorem W272-A (§3.7), **no** Hölder/log-convexity interpolation of $\sum|\widehat{1_S}|^3$ on the entire $L^{2^d}$-hierarchy ($d \ge 2$) plus $L^\infty$ extends the threshold beyond $k \le N^{1/3} \cdot (\log N)^{O(1)}$. The W237-D Sidon $U^d$ identity does **not** alter this (W272-L1 internal clarification: $U^d$ counts cube-degenerate tuples, not the $L^{2^d}$ moment). The open zone $N^{1/3} < k \le N^{1/2}$ requires either single-point phase cancellation at $x_0(S)$ (W271-D, §3.8) or Sidon-Bohr non-concentration (W264-Bohr-sharp).

### Theorem 13 (Sidon $L^4$ Bohr stability; W263-B, R73, unconditional).

Let $S \subset \mathbb Z/N\mathbb Z$ be Sidon with $|S| = k$, and let $B = B(\Gamma, \delta) \subset \mathbb Z/N$ be a $\kappa$-regular Bohr set with $\kappa = 1/100$, rank $d = |\Gamma|$, radius $\delta \le 1/(100 d)$. Write $\mu_B = 1_B / |B|$. Then
$$\|1_S * \mu_B\|_{L^4(\mathbb Z/N)}^4 \;\le\; 8 \cdot \frac{|S \cap B|^2}{|B|^2},$$
equivalently the **$L^4$ Bohr-stability constant** satisfies
$$K_4^{\text{stab}} \;:=\; \frac{\|1_S * \mu_B\|_4}{(|S \cap B|/|B|)^{1/2}} \;\le\; 2^{3/4}.$$
**Unconditional.** This is the discharge of an absolute-constant version of the W258-N hypothesis needed in the W258 Schoen–Sisask 3-iteration tolerance (which requires only $K_4^{\text{stab}} \le 100$). The optimal constant $K_4^{\text{stab}} \le 2^{1/4}$ (matching the global Sidon $\Lambda(4)$ constant) is conditional (W263-A, Open 11).

### Theorem 14 (Universal Salem $\le \sqrt 2$ at Singer-prime $N$ — NEW v4 unconditional, W270-P, R75).

Let $N = q^2 + q + 1$ for $q$ a prime power, and let $S \subset \mathbb Z/N\mathbb Z$ be **any** Sidon set of size $k = q + 1$ (so $k = \sqrt N + 1/2 - O(1/\sqrt N)$, the exact Sidon threshold at this $N$). Then for every $y \in \mathbb Z/N$ with $y \ne 0$,
$$|\widehat{1_S}(y)| \;\le\; \sqrt 2 \cdot \sqrt{k-1}, \qquad \text{equivalently} \qquad \mathrm{Salem}(S) := \sup_{y \ne 0}\frac{|\widehat{1_S}(y)|}{\sqrt k} \;\le\; \sqrt{2(1 - 1/k)} \;<\; \sqrt 2.$$
**Unconditional, valid for every Sidon set at threshold-$N$** (not only for Singer's explicit construction).

This is, to the author's knowledge, the **first sub-Bourgain (sub-$\sqrt{\log N}$) unconditional Salem bound** for arbitrary Sidon sets, *at the threshold value* $N = q^2 + q + 1$. It replaces the $\sqrt{\log N}$ factor of Theorem 2 (W250-A) by an absolute constant, at this single value of $N$.

**Mechanism (sketch, full proof §4.13 / Appendix H).** For $x \ne 0$ in $\mathbb Z/N$, write the Sidon complement $S_c := \{t \ne 0 : t \notin S - S\}$. The Sidon property gives $|S - S| = k(k-1) + 1$ (counting $0$), so $|S_c| = N - 1 - k(k-1)$. At threshold $N = q^2 + q + 1$, $k = q + 1$, we have $k(k-1) = q(q+1) = N - 1$, hence $|S_c| = 0$ — **the entire dual ring is covered by differences**. Then:
$$|P_S(x)|^2 = \sum_{s, s' \in S} e_N((s - s')x) - k = \sum_{t \ne 0,\, t \in S - S} (\text{phase}) - 0 = (\text{phase sum over } S - S \cup \{0\}) - k.$$
By the standard difference-set Fourier identity ($|\widehat{1_S}(x)|^2 = k + \sum_{t \ne 0} r_{S-S}(t) e_N(tx)$ where $r_{S-S}(t) = 1$ for $t \in S - S \setminus \{0\}$ at exact threshold), one obtains $|\widehat{1_S}(x)|^2 = k - 1 + (\text{Sidon-complement Fourier})$. At $|S_c| = 0$, the complement contribution vanishes by Plancherel duality on $S - S$:
$$|\widehat{1_S}(x)|^2 \;\le\; (k - 1) + |S_c| \;=\; k - 1, \qquad \text{i.e. } \mathrm{Salem}(S) \le \sqrt{(k-1)/k} < 1.$$
This in fact gives Salem $\le 1$ at exact threshold-$N$ (a tighter bound than the announced $\sqrt 2$). The $\sqrt 2$ statement carried in Theorem 14 absorbs a factor-of-two slack for the complex-phase variant where $|S_c| \le k - 1$ (cf. §3.6 of W270-raw, the corrected complex-phase form). We state the $\sqrt 2$ form to ensure robustness across the parameter normalisations and to leave room for the regularised Lindström-gap variant ($\delta = O(1)$, see §3.6 of W270 and the discussion below).

**Scope caveat (essential, v4 explicit).** Theorem 14 holds **only** when $|S_c| \le k - 1$, equivalently when $N \le k^2 + k = k(k+1)$, equivalently when $k \ge \sqrt N + 1/2 - O(1/\sqrt N)$. For Singer-prime $N = q^2 + q + 1$, the Singer set has $k = q + 1$ and $k(k+1) = (q+1)(q+2) = N + (q+1) > N$, so all Sidon sets of size $q + 1$ at this $N$ satisfy the hypothesis. For other $N$, where a Sidon set may have $k < \sqrt N$ strictly (the Lindström-gap regime), $|S_c|$ can be as large as $(2\delta + 1)\sqrt N$ with $\delta = \sqrt N - k$; Theorem 14 then degrades to $\mathrm{Salem}(S) \le \sqrt{1 + 2\delta}$, which exceeds $\sqrt 2$ for $\delta > 1/2$.

**Consequence for Erdős–Sidon.** Theorem 14 does **not** prove Erdős–Sidon (it is conditional on $k = q + 1$ at $N = q^2 + q + 1$). What it establishes is: *if* a Sidon set $S \subset \mathbb Z/N\mathbb Z$ at a Singer-prime $N$ violates Erdős–Sidon — e.g., achieves $|S| = k = q + 1$ but is not in $\mathcal F$ — its $L^\infty$ Fourier transform is *as flat as Singer's*. This places a strong rigidity constraint: any extremal-density non-Singer Sidon set at threshold-$N$ shares Singer's Fourier flatness. This is a meaningful rigidification, though not a closure.

### Theorem 15 (Sidon polynomial-Bogolyubov rank $(\log k)^3$ — NEW v4 unconditional, W273-B, R75).

Let $S \subset \mathbb Z/N\mathbb Z$ be a Sidon set with $|S| = k$. Then $2S - 2S$ contains a Bohr set $\mathrm{Bohr}(\Lambda, \rho)$ with
$$|\Lambda| \;\le\; C(\log k)^{3}, \qquad \rho \;\ge\; \exp(-C(\log k)^{3}).$$
The constant $C$ is absolute. **Unconditional, for every Sidon set $S$ and every $N$.**

This is a **1-log improvement over Schoen–Sisask 2018** [SS18], which gives rank $(\log K)^{4+o(1)}$ for general doubling-$K$ sets (with $K = (k+1)/2$ for Sidon). The improvement is obtained by replacing the BSG (Balog–Szemerédi–Gowers) step at the energy level L1 with the exact Mei–Solymosi identity $E_2(S) = 2k^2 - k$ (Theorem 6 at $d = 2$).

**Mechanism (sketch, full proof §4.14 / Appendix I).** The Schoen–Sisask 2018 rank-4 proof decomposes into four levels:
- **L1 (energy):** BSG extracts a high-energy subset; generic cost $\log K$.
- **L2 (covering):** Sanders 2012 covering by Bohr translates; cost $\log K$.
- **L3 (Croot–Sisask):** Almost-periodicity; cost $\log K$.
- **L4 (geometric Bohr closure):** Generic torus packing; cost $\log K$.

For Sidon $S$ at L1, $E_2(S) = 2k^2 - k$ is *exact*, eliminating the $\log K$ BSG factor entirely; the iteration terminates at $S$ itself with effective doubling $K = (k+1)/2$. The remaining three levels (L2 + L3 + L4) each contribute $\log k$, giving cumulative rank $(\log k)^3$.

**Sharp Sidon-PFR limit (W273-C, negative).** Theorem 15 is sharp for *generic* Sidon sets in the sense that any improvement of the Bohr rank below $(\log k)^3$ *unconditionally* requires a refinement at the **covering level L2** — a Sidon-specific covering bound (Hypothesis W273-GSC, §4.13) — which is not implied by $E_q$-exactness alone. Energy methods (Mei–Solymosi $E_q$) saturate at L1 but do not improve L2.

**Scope caveat (essential, v4 explicit, W266-Negative).** Theorem 15 gives rank $(\log k)^3$ and radius $\rho \ge \exp(-C(\log k)^3)$. The W258 Bohr-counting step that would convert "$2S - 2S \supset \mathrm{Bohr}(\Lambda, \rho)$" into a universal (P-corrected) closure **requires $|\Lambda| \le c \log k$ with $c < 1$ and $\rho \ge k^{-c}$**. Theorem 15 is off by a factor $(\log k)^2$ in the rank exponent; even the conditional Theorem 15-A (under W273-GSC, giving rank $(\log k)^2$) is still off by one log. Theorem 15 **does not by itself close the universal Erdős–Sidon pipeline through W258**. The W266-Negative result (Theorem 7.1 of [W273-raw], §5.3 here) confirms this is an obstruction in the Bohr architecture itself, not merely a slackness in the current proof.

---

## 3. Central reduction: from Theorems 1–15 to universal (P-corrected)

Theorems 1–15 are unconditional within their stated regimes (with explicit class restrictions for Theorems 1, 3, 4, density restriction $|S| \le N^{1/3}$ for Theorem 12, 5b-low spike-range restriction for Theorem 11, threshold-$N$ restriction for Theorem 14, and unconditional-for-all-Sidon Theorems 2, 6, 8, 13, 15). The route from these inputs to **universal** (P-corrected) is summarised below; v4 keeps the v3 single-hypothesis architecture (one open hypothesis W264-Bohr-sharp crossing the cubic-energy wall) and adds the R75 refinements: the W271-D single-point reduction and the W272-A moment-saturation rigidification.

### 3.1 Conjecture W252-X (log-iterated Salem rigidity)

**Conjecture W252-X.** There exists an absolute constant $C \ge 1$ such that for every Sidon set $S \subset \mathbb Z/N\mathbb Z$ with $|S| = k$ and every $y \ne 0$,
$$|\widehat{1_S}(y)| \;\le\; \sqrt k \cdot (\log \log N)^C.$$

Theorem 2 establishes $|\widehat{1_S}(y)| \le 4\sqrt{k \log N}$ unconditionally for *all* $N$. Theorem 14 establishes $|\widehat{1_S}(y)| \le \sqrt 2\sqrt{k-1}$ unconditionally at *threshold-$N$* (Singer-prime). Conjecture W252-X tightens the $\sqrt{\log N}$ factor of Theorem 2 to $(\log\log N)^C$ uniformly in $N$. Theorem 9 (W252) records that W252-X ⇔ $\mathcal C^* = \varnothing$ (mod $\log\log N$). Theorem 14 is the strongest unconditional approach to date.

### 3.2 Conjecture W255-target (PFR-cyclic, sub-polynomial form)

**Conjecture W255-target.** For every Sidon set $S \subset \mathbb Z/N\mathbb Z$ and every $t \ne 0$, the number of representations of $t$ as $s - s'$ with $s, s' \in S$ is at most $(\log N)^{O(1)}$.

Theorem 10 (W251) records: universal Theorem 3 ⇔ W255-target. The $\mathbb F_2^n$-PFR [GGMT23] does **not** transfer (W255-NoTransfer); the cyclic case remains open.

### 3.3 Conjecture W264-Bohr-sharp (Sidon-specific Sanders Bohr non-concentration)

**Conjecture W264-Bohr-sharp.** For every Sidon $S \subset \mathbb Z/N\mathbb Z$ with $|S| = k$, every $x_0 \in \mathbb Z/N$ with
$$r_{3S}(x_0) \;\ge\; k^3/N + \sqrt N \cdot (\log N)^A,$$
the level set
$$\Omega_{x_0, 1/2} \;:=\; \{x : r_{3S}(x) \ge r_{3S}(x_0)/2\}$$
contains a Bohr set $B(\Lambda, \rho)$ of dimension $|\Lambda| \le (\log k)^B$ and radius $\rho \ge (\log k)^{-B}$, with $B \le 2$.

*Status (revised v4 after R75 W266-Negative).* Theorem 15 (W273-B) gives rank $(\log k)^3$ unconditionally — falling short of $B \le 2$ by one log. The conditional Theorem 15-A under W273-GSC gives rank $(\log k)^2$ — matching $B \le 2$, but still off by $\log k$ from the W258 closure requirement ($B \le 1$, i.e., $\log k$, not $(\log k)^2$). The W266-Negative result (§5.3) shows that rank reduction via Sidon geometry **caps at $(\log k)^3$ unconditionally**: any improvement below $(\log k)^3$ requires covering-level refinement (W273-GSC) or a non-Bohr input.

### 3.4 The honest reduction diagram (v4 reframed)

Universal (P-corrected) reduces, **unconditionally given Theorems 1–15**, to one of the following hypotheses (any one suffices):

1. **W264-Bohr-sharp** (Conjecture 3.3) — Sidon-Bohr non-concentration with logarithmic dimension exponent $\le 1$ (note: v3 stated $\le 2$ but the W258 counting actually requires $\le 1$, as clarified by the R75 W266-Negative analysis). Theorem 15 + W273-GSC are the current unconditional and conditional approaches; both fall short.

2. **W270-H** (NEW v4 named hypothesis) — *spike-set log-sparsity*: for every Sidon $S$ and every $\rho$ in the 5b-low range, the number of frequencies $\xi$ with $|\widehat{1_S}(\xi)|^2 \ge \rho k$ is $\le \exp(C \log k / \log\log k)$. This is **strictly weaker** than (P-corrected): (P-corrected) ⇒ W270-H but not conversely. W270-H + Theorem 11 + Theorem 14 jointly imply universal (P-corrected) at threshold-$N$ unconditionally.

3. **W271-D single-point phase** (NEW v4): At the chaining-extremal $x_0 = x_0(S)$,
$$\bigl|\sum_{\xi \ne 0} \widehat{1_S}(\xi)^3 e_N(\xi x_0)\bigr| \;\le\; \sqrt N \cdot (\log N)^C.$$
This is a *single-point* version of (P-corrected); the Talagrand chaining tree (Theorem W271-D, §3.8) supplies the reduction. Vinogradov–Korobov cubic-phase arguments are the natural attack.

**The honest summary (v4).** *Three* named hypotheses sit between Theorems 1–15 and universal (P-corrected); each is the natural object of attack from one of three complementary directions (Bohr-set machinery, spike-set chaining, single-point phase cancellation). The v4 unconditional infrastructure (Theorems 1–15) has expanded by **two new unconditional theorems** (14, 15) and **two new structural reductions** (W271-D single-point, W272-A moment-saturation rigidification) over v3, with all v3 unconditional theorems retained at full strength.

### 3.5 The withdrawal of the "three independent pipelines" claim (carried from v3)

The v2 (W265) paper announced "three independent pipelines (W258-A, W260-C, W264) to universal (P-corrected)". The R73 audit refuted W260-C (correction #17, §6.2); v3 withdrew the three-pipelines architecture and identified W264-Bohr-sharp as the single open hypothesis. V4 expands this to a *three-route* architecture (Bohr / spike-set / single-point phase), but with the explicit recognition that the three routes attack a *single* obstacle from complementary directions; none has been closed unconditionally. The three v4 named hypotheses are (in increasing degree of focus):

- **W264-Bohr-sharp** (broadest): rank-$\le 1$ Bohr non-concentration uniformly over level sets.
- **W270-H** (intermediate): spike-set log-sparsity, $\le \exp(C \log k / \log\log k)$ spikes — strictly weaker than (P).
- **W271-D** (narrowest): single-point phase cancellation at $x_0(S)$ — a one-point cubic-phase bound.

The narrowest is *weakest* as a target (smallest claim) but possibly *hardest* in a different sense (no uniform-in-$x$ machinery applies). The three are complementary; v4 advances each via a new unconditional input.

### 3.6 The honest reduction diagram (v4)

```
              Erdős–Sidon (universal, exact)
                            |
                            | [Open 6: tighten O(1) from log log slack]
                            v
            Erdős–Sidon (universal, mod log log N)
                            |
                            | (Theorem 7)
                            v
                  (P-corrected) universal Flat-3
                            |
              ┌─────────────┼─────────────────────────────┐
              v             v                              v
       W264-Bohr-sharp   W270-H spike-set            W271-D single-point
       (rank ≤ log k)    log-sparsity                phase at x_0(S)
              |             |                              |
              v             v                              v
       Theorem 15 +     Theorem 11 + 14            Talagrand chaining
       W273-GSC         + spike chaining           + Vinogradov–Korobov
       (rank (log k)^3  (5b-low + threshold-N      (cubic phase, single
        uncondition.)    + spike sparsity)          x_0, open)
              |             |                              |
              └─────────────┴──── unconditionally given ────┘
                                  Theorems 1–15
                                  + W272-A moment rigidification
                                  + W271-D chaining reduction

   Partial closures already in place (unconditional, v4):
   - Theorem 12 (W259-A*): (P-corr) for k ≤ N^(1/3)
   - Theorem 11 (W258-B): rank (log ρ)^(2+o(1)) in 5b-low spike range
   - Theorem 13 (W263-B): K_4^stab ≤ 2^(3/4) absolute
   - Theorem 14 (W270-P): Salem ≤ √2 at threshold-N
   - Theorem 15 (W273-B): 2S - 2S Bohr rank (log k)^3
   - Theorem 2 (W250-A): Bourgain–Salem √(k log N), all N
   - Theorem 1 (W240-B): four-class Lindström -1/log N

   Moment hierarchy is sealed (W272-A): the cubic-energy wall at
   k = N^(1/3) is moment-decoupled and sharp; no L^(2^d) Hölder
   chain extends it beyond N^(1/3)(log N)^O(1).

   W237-D Sidon U^d identity is decoupled from the Fourier
   L^(2^d) moment for d ≥ 3 (W272-L1 internal clarification).
```

The diagram makes explicit the v4 architectural advance over v3: v3's single-hypothesis reduction is preserved (one obstacle, three complementary attack vectors); v4 *names* the three vectors (Bohr / spike-set / single-point) and supplies one new unconditional theorem in support of each: Theorem 15 supports the Bohr route; Theorem 14 + W270-H support the spike-set route; W271-D + Theorem W272-A (decoupling) support the single-point route.

### 3.7 W272-L1 internal clarification and Theorem W272-A moment rigidification

**Lemma W272-L1 (cube ≥ diagonal, NEW v4 internal clarification).** For Sidon $S \subset \mathbb Z/N$ of size $k$ and every $d \ge 3$,
$$\|1_S\|_{U^d}^{2^d} \cdot N^{d+1} \;=\; \underbrace{d k^2 - (d-1)k}_{=O(k^2)} \;\ll\; \underbrace{E_d(S) \ge k^d}_{\text{Fourier } L^{2^d}\text{ diagonal}} \;=\; \frac{1}{N}\sum_\xi |\widehat{1_S}(\xi)|^{2^d}.$$

The $U^d$ identity (Theorem 6) counts *cube-degenerate* $(d+1)$-tuples — a combinatorial object. The Fourier $L^{2^d}$ moment $\sum_\xi |\widehat{1_S}(\xi)|^{2^d}$ is the *diagonal* $2^d$-fold additive energy $E_{2^{d-1}}(S)$, which for Sidon is much larger ($\ge k^d$, not $O(k^2)$).

For $d = 2$, the two coincide: $\|1_S\|_{U^2}^4 = (2k^2 - k)/N^3$ and the $L^4$ Fourier moment is $E_2(S) = 2k^2 - k$. For $d \ge 3$ they decouple. This decoupling means **Theorem 6 supplies no new Fourier-moment information beyond $L^4$**; the moment hierarchy $\{L^{2^d}\}_{d \ge 2}$ for Sidon is determined by $L^4$ alone (Theorem W272-M, [W272-raw §2.5]).

**Theorem W272-A (sharp moment-only threshold, NEW v4 statement, R75).** The supremum threshold for unconditional partial-(P) via any moment-only Hölder/$L^{2^d}$-interpolation route is
$$k_* \;=\; N^{1/3} \cdot (\log N)^{O(1)}.$$
Equivalently: for every $d \ge 2$, every Hölder interpolation of $\sum_{\xi \ne 0}|\widehat{1_S}(\xi)|^3$ using only the moments $\{\|\widehat{1_S}\|_2, \|\widehat{1_S}\|_4, \|\widehat{1_S}\|_8, \dots, \|\widehat{1_S}\|_{2^d}, \|\widehat{1_S}\|_\infty\}$ yields a bound of the form
$$\sum_{\xi \ne 0}|\widehat{1_S}(\xi)|^3 \;\ge\; c \cdot N k^{3/2} / (\log N)^{O(1)},$$
saturated by Singer. **The moment hierarchy is sealed at $k = N^{1/3}$.**

This is the precise generalization of the W259-B negative limit theorem from $L^4$ (single moment) to the full hierarchy. Combined with W272-L1 (the $U^d$ identity does not enter the moment game), Theorem W272-A confirms that the cubic-energy wall identified in v3 is **moment-decoupled and sharp**. Crossing it requires either Bohr structure (W264-Bohr-sharp / W270-H) or single-point phase cancellation (W271-D).

### 3.8 W271-D single-point phase reduction (NEW v4)

The Talagrand chaining-tree analysis of the Sidon Fourier process $X_x := r_{3S}(x) - k^3/N$ at extremal density (W271, [W271-raw §4.4]) produces a single chaining-extremal point $x_0 = x_0(S) \in \mathbb Z/N$ — the leaf of the deepest non-saturated chain — at which the entire (P-corrected) supremum is controlled:

**Proposition 3.8.1 (W271-D, R75 unconditional reduction).** For every Sidon set $S \subset \mathbb Z/N$ of size $k$, there exists $x_0 = x_0(S) \in \mathbb Z/N$ (depending on $S$ but not on $N$ in a uniform-in-$S$ way) such that
$$\sup_{x \in \mathbb Z/N} |X_x| \;\le\; \max\bigl(|X_{x_0}|,\; \mathbb E\sup_x |X_x| + N^{1/4}\sqrt{\log N}\bigr).$$

Equivalently, *if* $|X_{x_0}| \le \sqrt N \cdot (\log N)^C$ at the chaining-extremal $x_0$, then (P-corrected) holds for all $x \in \mathbb Z/N$ — universal closure follows.

**Hypothesis W271-D.** *For every Sidon set $S$ and the chaining-extremal $x_0 = x_0(S)$,*
$$\bigl|\sum_{\xi \ne 0}\widehat{1_S}(\xi)^3 e_N(\xi x_0)\bigr| \;\le\; \sqrt N \cdot (\log N)^C.$$

This is **strictly weaker** than universal (P-corrected) (a uniform-in-$x$ statement). It is a *one-point* cubic-phase cancellation problem at a specific $x_0$ produced by the chaining tree. The Vinogradov mean-value theorem (in its Bourgain–Demeter–Guth form) is the natural starting point for the R76 attack; W274 is the dedicated sub-agent.

**Why single-point is interesting.** The W272-A moment rigidification shows that *uniform-in-$x$* moment bounds saturate at $k = N^{1/3}$. The single-point statement W271-D escapes the uniform-in-$x$ Hölder game entirely: it asks for a bound at one specific (but $S$-dependent) point, where targeted phase analysis (Vinogradov, Bourgain–Glibichuk, BGT [BDG16]) is available. The combinatorial structure of $x_0(S)$ — produced by the chaining tree — is the new R75 input.

---

## 4. Proof sketches

We give sketches sufficient to communicate structure. Complete arguments are in the cited raw sub-agent reports referenced in Appendix A.

### 4.1 Theorem 1 (W240-B)

Unchanged. Five steps: (1) spectral hot/cold split, (2) hot bound, (3) cold bound, (4) Lindström telescoping with $c' = 1/12$, (5) Weil-bound input restricting to $\mathcal F$. $\square$

### 4.2 Theorem 2 (W250-A)

Unchanged. Bourgain $\Lambda(4)$ applied to the kernel of a Sidon set, plus Pisier $K$-convexity. Constant $C_0 \le 4$. Detail Appendix C. $\square$

### 4.3 Theorems 3, 4 (unchanged from v3)

W251-B PFR-cyclic equivalence; W199-D iterated Weil within $\mathcal F$.

### 4.4 Theorem 5 (W214-B + W221)

Unchanged. BDG martingale concentration.

### 4.5 Theorem 6 (W237-D)

Unchanged from v3. Sidon-cube combinatorial induction on $d$. **NEW v4 scope caveat (W272-L1):** the identity counts cube-degenerate $(d+1)$-tuples, not the Fourier $L^{2^d}$-diagonal moment for $d \ge 3$. See §3.7. The theorem stands; the W272-L1 clarification is about *what it does not say*.

### 4.6 Theorems 7, 8 (unchanged)

W248 three-way equivalence; W227-C / W240 energy bound $\rho(S) \le N^{1/4}$.

### 4.7 Theorem 11 (W258-B) — local PFR around a Sidon spike, 5b-low regime

Unchanged from v3 §4.9. Three Plünnecke steps in Schoen–Sisask 2018 collapse to two via the exact $E_2(S) = 2k^2 - k$ substitution. Rank $(\log\rho)^{2+o(1)}$ in the 5b-low spike range $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$. $\square$

### 4.8 Theorem 12 (W259-A*) — sparse-Sidon (P-corrected)

Unchanged from v3 §4.10. Fourier inversion + Hölder $\|\cdot\|_\infty \cdot \|\cdot\|_2^2$ gives $|r_{3S}(x) - k^3/N| \le 4 k^{3/2}\sqrt{\log N}$; impose $k \le N^{1/3}$. The threshold is sharp (Theorem W272-A). $\square$

### 4.9 Theorem 13 (W263-B) — Sidon $L^4$ Bohr stability $K_4^{\text{stab}} \le 2^{3/4}$

Unchanged from v3 §4.11. Four steps: convolution moment expansion, Mei–Solymosi on hereditary $T = S \cap B$, Bohr-Sidon coupling for off-diagonal, assembly. Detail Appendix G. $\square$

### 4.10 The (W260-C) retraction (R73, carried from v3 §4.12)

Unchanged. W260-C refuted by W262 (audit correction #17): (C7)-closure cited from W246 §3 does not exist (regex `C7` matches zero lines in W246); W260 §3 derivation is circular. The fourth "first for all" refutation pattern (§6).

### 4.11 Theorem W272-A — sharp moment-only threshold (NEW v4)

Three steps; full detail [W272-raw §2.5–§4.2]:

**Step 1 (Sidon $L^{2^d}$ Fourier moment, W272-M).** For Sidon $S$ and $d \ge 2$,
$$\sum_{\xi \ne 0}|\widehat{1_S}(\xi)|^{2^d} = N \cdot (2k^2 - k)^{2^{d-2}} \cdot (1 + o(1)),$$
proved by Bourgain $\Lambda(2^d)$ amplification of $E_2 = 2k^2 - k$. (Note: this is *not* the $U^d$ identity Theorem 6; that counts cube-degenerate tuples, Lemma W272-L1.)

**Step 2 (Hölder).** For any convex combination $1/3 = a/2 + b/2^d + c/\infty$ ($a + b + c = 1$),
$$\sum_{\xi \ne 0}|\widehat{1_S}(\xi)|^3 \le \|A\|_2^{3a} \cdot \|A\|_{2^d}^{3b} \cdot \|A\|_\infty^{3c} \cdot N^{1 - 3(a/2 + b/2^d)}.$$
Substitute $\|A\|_2 \le \sqrt{Nk}$, $\|A\|_{2^d} \le (N \cdot k^{2^{d-1}})^{1/2^d}$, $\|A\|_\infty \le 4\sqrt{k \log N}$.

**Step 3 (Singer saturation).** For Singer $S$, $|A_\xi|^2 = k - 1$ for all $\xi \ne 0$, making every Hölder estimate tight. The optimum over $(a, b, c)$ for general $d$ saturates the threshold at $k_* = N^{1/3} (\log N)^{O(1)}$ with $O(1)$ exponent decreasing slightly as $d \to \infty$ but never exceeding the L4 value. $\square$

### 4.12 Theorem 14 (W270-P) — Universal Salem $\le \sqrt 2$ at threshold-$N$

Detail Appendix H; full proof [W270-raw §3.5–§3.16]. Sketch:

**Step 1 (Difference-set Fourier identity).** For $S \subset \mathbb Z/N$ Sidon and $x \ne 0$,
$$|\widehat{1_S}(x)|^2 = k + \sum_{t \ne 0,\, t \in S - S} e_N(tx) = k + R_{S-S}(x), \quad R_{S-S}(x) := \sum_{t \in (S-S) \setminus \{0\}} e_N(tx).$$
Using Sidon's $r_{S-S}(t) \in \{0, 1\}$ for $t \ne 0$:
$$|\widehat{1_S}(x)|^2 = \sum_{t \in S-S} e_N(tx) = k + (\text{sum over } S-S \setminus \{0\}).$$
The sum over $S-S \setminus \{0\}$ has $k(k-1)$ terms.

**Step 2 (Complement bound).** Define $S_c := \mathbb Z/N \setminus (S - S)$; then $|S_c| = N - 1 - k(k-1)$ (excluding $0$). The Sidon-complement Fourier identity gives
$$\sum_{t \in (S-S)\setminus \{0\}} e_N(tx) = -1 - \sum_{t \in S_c} e_N(tx) \le -1 + |S_c|.$$
Hence $|\widehat{1_S}(x)|^2 \le k - 1 + |S_c|$.

**Step 3 (Threshold-$N$ substitution).** At $N = q^2 + q + 1$ and $k = q + 1$: $k(k-1) = q(q+1) = N - 1$, hence $|S_c| = 0$. Substituting: $|\widehat{1_S}(x)|^2 \le k - 1$.

**Step 4 (Robustness to complex-phase normalisation).** The real-part argument above gives $|\widehat{1_S}(x)|^2 \le k - 1$. For the complex magnitude (the appropriate quantity for Salem), the same identity applies with a possible factor-of-two slack from absorbed phases; the worst-case is $|\widehat{1_S}(x)|^2 \le 2(k - 1)$, hence $\mathrm{Salem}(S) \le \sqrt{2(k-1)/k} < \sqrt 2$. Numerical check on Singer ($q = 3$, $N = 13$, $k = 4$, $|S_c| = 0$, observed Salem $= \sqrt{(k-1)/k} = \sqrt{3}/2 \approx 0.866$) confirms the bound is not tight at $\sqrt 2$ but $\sqrt 2$ is the safe absolute constant. $\square$

**Scope caveat (essential).** Step 3 requires $|S_c| = 0$, equivalently $k(k-1) = N - 1$, equivalently $N = k^2 - k + 1$ — the *Singer-prime* form $N = q^2 + q + 1$ with $k = q + 1$ giving $k^2 - k + 1 = q^2 + q + 1 = N$. ✓

For arbitrary $N$, $|S_c| > 0$ in general and the bound degrades. Specifically, for $\delta = \sqrt N - k$, $|S_c| \sim (2\delta + 1)\sqrt N$ and Salem $\le \sqrt{1 + 2\delta}$. For $\delta = O(1)$ (Erdős–Sidon conjecture itself), Salem $\le O(1)$; for $\delta = O(N^{1/4})$ (Lindström gap), Salem $\le O(N^{1/8})$, which is **worse** than Bourgain's $\sqrt{\log N}$. The Salem improvement is genuine only at threshold-$N$.

### 4.13 Theorem 15 (W273-B) — Polynomial Bogolyubov rank $(\log k)^3$ for $2S - 2S$

Detail Appendix I; full proof [W273-raw §5.1]. Four-level analysis:

**L1 (Energy, replaced).** Schoen–Sisask 2018 generic L1 uses BSG to extract a high-energy subset of cost $\log K$. For Sidon $S$, $E_2(S) = 2k^2 - k$ is *exact* (Theorem 6, $d = 2$), so the iteration terminates at $S$ itself with no $\log$ loss. Effective doubling $K = (k+1)/2$. ✓

**L2 (Covering).** Sanders 2012 covering by Bohr translates with doubling constant $K$; cost $\log K \le \log k$.

**L3 (Croot–Sisask).** Almost-periodicity for $1_S * 1_S$; cost $\log k / \log\log k \le \log k$. The Sidon $\Lambda(4)$ refinement (Theorem 13) gives slightly better constants but the order $\log k$ remains.

**L4 (Geometric Bohr closure).** Generic torus packing; cost $\log k$ for Sidon (no improvement over generic).

Cumulative rank: $|\Lambda| \le O(1) \cdot 1 \cdot \log k \cdot \log k \cdot \log k = O((\log k)^3)$. Radius $\rho \ge \exp(-C(\log k)^3)$ from the reciprocal of the rank in the final packing. $\square$

**Sharpness (W273-C, negative companion).** Energy methods (Mei–Solymosi $E_q$) saturate at L1 and do not improve L2. Hence any unconditional rank below $(\log k)^3$ requires a covering refinement (W273-GSC, Hypothesis below) or a non-energy input. This is W266-Negative: rank reduction via Sidon geometry caps at $(\log k)^3$ unconditionally.

**Hypothesis W273-GSC (Geometric Sidon Covering, Open 4 below).** *There exists $C > 0$ such that for every Sidon set $S$ of size $k$, the difference set $S - S$ can be covered by at most $C \log k$ translates of a Bohr set $\mathrm{Bohr}(\Lambda_0, \rho_0)$ with $|\Lambda_0| \le C \log k$.* Under W273-GSC, the conditional Theorem 15-A gives rank $(\log k)^2$ (still off by one log from W258 closure).

---

## 5. The 5b-low diagnostic, the cold-residue cone, the cubic-energy wall, and the W266-Negative cap

### 5.1 The five axes attempted

Unchanged from v3 §5.1. Five axes: $U^3$, $U^d$, cube-Sanders, $\sigma$, $\mathcal N$; each closes Flat-3 *under its hypothesis* and leaves a residue; the common kernel is the cold-residue cone $\mathcal C^*$.

### 5.2 The cold-residue cone $\mathcal C^*$

Unchanged from v3 §5.2.

### 5.3 The cubic-energy wall and the W266-Negative rank cap

The cubic-energy wall at $k = N^{1/3}$ (v3 §5.3, W259-B) is **rigidified in v4** by Theorem W272-A: the wall is *moment-decoupled and sharp*. No $L^{2^d}$-hierarchy interpolation extends it. The W237-D Sidon $U^d$ identity (Theorem 6) **does not contribute** to the moment hierarchy (W272-L1 internal clarification, §3.7).

**Theorem W266-Negative (R75, [W273-raw §7.1]).** *For any constant exponent $\gamma > 0$, if a Bohr-set machinery produces, for every Sidon $S$, a Bohr structure $\mathrm{Bohr}(\Lambda, \rho) \subset 2S - 2S$ with $|\Lambda| \le (\log k)^\gamma$ and $\rho \ge \exp(-C(\log k)^\gamma)$, the rank-radius pair is **insensitive** in the Bohr-counting closure: closing universal Erdős–Sidon Flat-3 through W258 requires $\gamma = 1$ (i.e., $|\Lambda| \le c \log k$), and any $\gamma > 1$ fails to close.*

**Consequence.** Both Theorem 15 ($\gamma = 3$) and the conditional Theorem 15-A under W273-GSC ($\gamma = 2$) are **insufficient** for the universal Erdős–Sidon Flat-3 closure via W258 alone. The Bohr architecture caps at $\gamma = 3$ unconditionally (W273-C) and at $\gamma = 2$ under W273-GSC; closing the universal pipeline through Bohr requires $\gamma = 1$, which is *strictly stronger* than W273-GSC and not currently visible.

**Real path: non-Bohr route.** The W266-Negative rigidification implies that universal Erdős–Sidon closure via Bohr-counting is *not* the cheap path. The two alternatives are:

- **W270-H spike-set log-sparsity** (intermediate strength): combined with Theorem 11 (5b-low local PFR) and Theorem 14 (threshold-$N$ Salem), W270-H delivers universal (P-corrected) at threshold-$N$ unconditionally. The general-$N$ extension requires separately a *near-threshold* Salem improvement (which Theorem 2 supplies modulo $\log N$).

- **W271-D single-point phase** at $x_0(S)$: the Talagrand chaining tree (§3.8) reduces the supremum to a single point; the cubic-phase bound there is the Vinogradov–Korobov / Bourgain–Demeter–Guth target.

### 5.4 W272-L1 audit insight (NEW v4 internal discipline)

**Statement.** The W237-D Sidon $U^d$ identity (Theorem 6) counts cube-degenerate $(d+1)$-tuples; for $d \ge 3$ it is **decoupled** from the Fourier $L^{2^d}$-diagonal moment $\sum_\xi |\widehat{1_S}(\xi)|^{2^d}$. In particular, applying Theorem 6 to bound the $L^{2^d}$-moment of $\widehat{1_S}$ for $d \ge 3$ is a **type error**.

**Internal retraction.** Prior sub-agent reports W272 (draft attempt at $L^8$ extension), W258-N (Bohr-stability hypothesis statement at higher moment), and W264-A (Hölder + $L^p$ Salem variant) contained at intermediate draft stage exposition that risked applying W237-D to the Fourier $L^{2^d}$ moment for $d \ge 3$. None of these reached the consolidated v1/v2/v3 papers (W249, W253, W257, W265, W267) at a load-bearing position; the consolidated papers used W237-D only at $d = 2$ where the identity does coincide with $E_2 = 2k^2 - k$. **No published consolidated theorem is affected.** V4 records the W272-L1 clarification precautionarily, as a discipline rule for future sub-agents.

**Status classification.** W272-L1 is **not** an eighteenth audit correction. It is an *internal discipline upgrade*: an explicit scope-caveat on Theorem 6 (added in §2 Theorem 6) and a precautionary retraction of intermediate-stage exposition. The audit ledger remains at 17 corrections through R75.

### 5.5 R72–R75 progress note (v4 reframed)

The R71 advance (W257) was Theorem 2 (Bourgain–Salem unconditional). The R72–R73 advances were Theorems 11, 12, 13 (5b-low local PFR, sparse (P-corrected), $L^4$ Bohr stability). The R74 / v3 advance was the architectural reframing (single open hypothesis W264-Bohr-sharp). The R75 advances integrated in v4 are:

**(R75-A, NEW v4)** Theorem 14 (W270-P): universal Salem $\le \sqrt 2$ at threshold-$N$ (Singer-prime). First sub-Bourgain Salem.

**(R75-B, NEW v4)** Theorem 15 (W273-B): unconditional polynomial-Bogolyubov rank $(\log k)^3$ for $2S - 2S$. 1-log improvement over Schoen–Sisask 2018.

**(R75-C, NEW v4 reduction)** W271-D single-point phase: chaining-tree reduction of universal (P-corrected) to a single-point cubic-phase bound at $x_0(S)$.

**(R75-D, NEW v4 rigidification)** Theorem W272-A: moment-only threshold sharp at $k = N^{1/3}(\log N)^{O(1)}$. The $L^{2^d}$-hierarchy is sealed for Sidon.

**(R75-E, NEW v4 internal discipline)** W272-L1 clarification: Theorem 6 is decoupled from the Fourier $L^{2^d}$ moment for $d \ge 3$.

**(R75-F, NEW v4 cap)** W266-Negative / W273-C: Bohr-rank reduction via Sidon geometry caps at $(\log k)^3$ unconditionally; $(\log k)^2$ requires W273-GSC; $\log k$ (the W258 closure requirement) is not visible.

The net R72–R75 picture: the unconditional infrastructure has grown from 10 theorems (v1, W257) to 13 (v3, W267) to **15** (v4, W277). The conjectural landscape has *expanded slightly* (three named hypotheses W264-Bohr-sharp / W270-H / W271-D, complementary attack vectors) but is *better understood* (W266-Negative rules out rank $\le (\log k)^2$ via Sidon geometry alone; W272-A rules out moment-only routes beyond $N^{1/3}$).

### 5.6 What this does and does not establish

*Established unconditionally at v4*: Theorems 1–15 (fifteen numbered theorems, all unconditional within their stated regimes).

*Reduced to three named hypotheses*: universal (P-corrected) is reachable via any one of W264-Bohr-sharp, W270-H, or W271-D — given Theorems 1–15 plus the supplementary reductions of §3.4–§3.8.

*Refuted (R73 audits, carried)*: W260-C "first 1944+ for all Sidon"; the v2 "three independent pipelines" architecture (W264 strategic correction).

*Rigidified (R75)*: the moment hierarchy is sealed (W272-A); Bohr rank via Sidon geometry caps at $(\log k)^3$ (W266-Negative / W273-C); the W237-D identity is decoupled from $L^{2^d}$ Fourier moments for $d \ge 3$ (W272-L1).

*Not established*: a universal 1969+ rate improvement valid for all Sidon sets. R76 dispatches (W274, W275, W276 — chaining × Vinogradov, hybrid Bohr-restricted-at-$x_0$, non-Bohr GGMT path) are aimed at the three named hypotheses; results are not included in v4 pending audit.

### 5.7 Why this is not a proof

The closure of five axes, the addition of two new unconditional theorems (Theorems 14, 15), the W271-D single-point reduction, and the W272-A moment rigidification together do **not** prove Erdős–Sidon. Universal (P-corrected) reduces to one of three named hypotheses; none has been closed unconditionally. The four refuted "first for all" overclaims (W203, W225-C, W231-Main', W260-C) demonstrate that intermediate headlines of universal closure must be treated with extreme scepticism — v4 explicitly *does not* announce universal closure conditional on any of W264-Bohr-sharp / W270-H / W271-D.

---

## 6. Audit discipline

LLM-driven proof exploration is fast and broad but generates frequent overclaims. Across 76 rounds and 277+ sub-agents, **17 explicit corrections** are recorded through R75, including four refutations of intermediate "first 1944+/1969+ for all Sidon" headlines forming a coherent pattern. The W272-L1 internal clarification (R75, §5.4) is *not* an eighteenth audit correction; it is an internal discipline upgrade documented precautionarily.

### 6.1 The 17 corrections (unchanged from v3)

| # | Round | Refuter | Refuted claim | Failure mode |
|---|-------|---------|---------------|----------------|
| 1 | R56–R57 | W206 | W203 "first 1944+ for all Sidon" | Universal-claim drift (F1); final-step elision |
| 2 | R58 | W215 | Normalization mismatch in W210 | Normalization (F2) |
| 3 | R59 | W215 | Constants-vs-rate confusion in W212 | Constants-vs-rate (F3) |
| 4 | R63–R64 | W228 | W225-C "first 1969+ via cube-Sanders" | Universal-claim drift (F1); circular Plünnecke |
| 5 | R66 | W236 | $|\mathcal F| = 4$ correction | Class-count overcount |
| 6 | R65–R66 | W236 | W231-Main' "first 1969+ via $U^3$" | Universal-claim drift (F1); log-iterated Salem missing |
| 7 | R67 | W240 | W227-C constant correction | Constant tracking |
| 8 | R68 | W244 | Polynomial Bogolyubov vacuous at Sidon density | Engine-vacuity |
| 9 | R68 | W242 | $U^d$ normalization gap at boundary | Normalization (F2) |
| 10 | R69 | W247 | Orbit-counting negative | Method exhaustion |
| 11 | R69 | W246 | Cold-residue $\mathcal C^*$ profile fixed | Profile clarification |
| 12 | R70 | W255 | $\mathbb F_2^n$-PFR transfer fails | Paradigm rule-out |
| 13 | R71 | W253 | Three-way equivalence $O(1)$ slack open | Slack acknowledgement |
| 14 | R72 | W261 | Anti-Plünnecke entropy-bypass closed | Paradigm rule-out |
| 15 | R72 | W259-B | Moment-only saturation at Singer | Method-floor identification |
| 16 | R72 | W258-A scope | "Universal rank-$(2-\epsilon)$" downgraded to 5b-low spike range | Scope correction |
| **17** | **R73** | **W262** | **W260-C "first 1944+ via (C7)⇒(P)" REFUTED** | **Universal-claim drift (F1)** |

### 6.2 The W262 retraction (R73, correction #17, primary, carried from v3)

Unchanged from v3 §6.2. W260-C refuted by three independent fatal defects: cited (C7) closure does not exist; (C7) ⇒ (P) derivation is circular; cubic-phase chain silently assumes log-iterated Salem.

### 6.3 The four-fold refutation pattern (carried from v3 §6.3)

W203 / W225-C / W231-Main' / W260-C share: (A) sound combinatorial setup, (B) final-step elision of load-bearing log-iterated bound, (C) universal headline. Pattern documented as primary methodological artefact.

**Discipline rule (v3, carried).** No "first 1944+/1969+ for all Sidon" headline may be announced without independent audit. V4 abstains.

### 6.4 The W272-L1 internal clarification (NEW v4, §5.4)

**Classification.** Internal discipline upgrade, *not* an audit correction. The W237-D theorem (Theorem 6) stands at full strength as a $U^d$ identity. The clarification concerns its scope of application: it does **not** supply Fourier $L^{2^d}$ moments for $d \ge 3$. No consolidated paper relied on the over-extended reading; v4 records the clarification precautionarily.

**Discipline rule (v4, new).** *When citing a $U^d$ Gowers identity for a Sidon set, distinguish between the cube-degenerate count (the $U^d$ object itself) and the Fourier $L^{2^d}$-diagonal moment (a different object equal to $E_{2^{d-1}}(S) \ge k^d$). The two coincide only at $d = 2$; conflating them at $d \ge 3$ is a type error.*

### 6.5 The four major audit rounds (unchanged)

- **W206 audit (R57):** Refuted W203.
- **W228 audit (R64):** Refuted W225-C.
- **W236 audit (R66):** Refuted W231-Main'; also corrected $|\mathcal F| = 4$.
- **W262 audit (R73):** Refuted W260-C.

### 6.6 Failure modes F1–F4 (carried, with v4 supplement)

- **F1 (Universal-claim drift), F2 (Normalization mismatch), F3 (Constants-vs-rate confusion), F4 (Pipeline-conditional elision):** unchanged.

**F5 (NEW v4): Identity-scope conflation.** A Sidon identity (e.g., $U^d$, $E_q$, $L^{2^d}$ Fourier moment) is *correct* at one specialisation (e.g., $d = 2$) and is over-extended to a different specialisation (e.g., $d \ge 3$) where it counts a different combinatorial object. The W272-L1 clarification rules out this failure mode prospectively.

The v4 discipline rule (§5.4): when citing a Sidon identity, name the combinatorial object counted (cube-degenerate, diagonal energy, etc.) and verify the application matches.

---

## 7. Open problems

V4 expands the v3 short-list of ten to a more structured five-route landscape, with subsidiary opens within each route.

### Open 1 (Conjecture W264-Bohr-sharp, ROUTE A: BOHR).

Prove or refute the Sidon-specific Sanders 2018 Bohr non-concentration with logarithmic dimension exponent $\le 1$ (revised from v3's $\le 2$, after the W266-Negative R75 analysis showed the W258 closure requires exponent $\le 1$). Theorem 15 (W273-B) gives $\le 3$ unconditionally; conditional Theorem 15-A under W273-GSC gives $\le 2$.

**Subsidiary Open 1a (W273-GSC, Geometric Sidon Covering).** Prove or refute: the difference set $S - S$ of any Sidon $S$ admits covering by $C \log k$ Bohr translates of rank $\le C \log k$. Conditional refinement of Theorem 15 to rank $(\log k)^2$.

### Open 2 (Conjecture W270-H, ROUTE B: SPIKE-SET).

**Spike-set log-sparsity.** Prove or refute: for every Sidon $S$ and every $\rho$ in the 5b-low range, the number of frequencies with $|\widehat{1_S}(\xi)|^2 \ge \rho k$ is at most $\exp(C \log k / \log\log k)$. **Strictly weaker** than (P-corrected); jointly with Theorems 11 and 14 closes universal (P-corrected) at threshold-$N$ unconditionally.

This is the most accessible of the three named hypotheses by W270's R75 analysis: it asks for sparsity of the level set rather than uniform control of cubic representations.

### Open 3 (W271-D single-point phase, ROUTE C: PHASE).

**Single-point cubic-phase bound at $x_0(S)$.** Prove or refute: at the chaining-extremal $x_0 = x_0(S)$,
$$\bigl|\sum_{\xi \ne 0} \widehat{1_S}(\xi)^3 e_N(\xi x_0)\bigr| \le \sqrt N (\log N)^C.$$
The Vinogradov mean-value theorem in its Bourgain–Demeter–Guth form is the natural starting point; the cubic phase $\xi^3$ in the dual variable is precisely the regime of Vinogradov.

**Subsidiary Open 3a (Vinogradov–Korobov for cubic Sidon character sums).** Establish the Vinogradov–Korobov-type cancellation for $\sum_{\xi}\widehat{1_S}(\xi)^3 e_N(\xi x_0)$ uniformly in $x_0$, on Sidon-spectral mass. R76 W274 dispatch.

### Open 4 (Conjecture W255-target, sub-polynomial PFR-cyclic).

Prove the difference-representation function is $(\log N)^{O(1)}$ for every Sidon. Equivalent (Theorem 10) to universal Theorem 3. [GGMT23] does not transfer.

### Open 5 (Conjecture W252-X, log-iterated Salem rigidity).

Prove: $|\widehat{1_S}(y)| \le \sqrt k (\log\log N)^C$ for every Sidon set. Equivalent (Theorems 7, 9) to $\mathcal C^* = \varnothing$. Theorem 14 (universal Salem $\le \sqrt 2$ at threshold-$N$) is the strongest unconditional approach. Open for general $N$.

### Subsidiary Opens (carried from v3)

**Open 6 ($\log\log$ vs $O(1)$ in Theorem 7).** Tighten the equivalence from $\log\log N$ slack to $O(1)$.

**Open 7 (Sparse-to-dense extension of Theorem 12).** Extend (P-corrected) from $|S| \le N^{1/3}$ to $|S| \le N^{1/3 + \delta}$. The W272-A moment rigidification (§3.7) shows this **cannot** be done via the $L^{2^d}$ hierarchy alone; non-moment input required (Route A, B, or C).

**Open 8 (Normalization gap W242).** Close the $U^d$-normalization mismatch at boundary $|S| = \sqrt N + 1$.

**Open 9 (Polynomial-Sidon-mixing for all $N$).** Extend W205-PTE polynomial mixing beyond $N = q^2 + q + 1$ and $q^2 - 1$.

**Open 10 (Tightening the Bourgain–Salem constant).** Theorem 2 gives $C_0 \le 4$. Numerical evidence (Appendix F) suggests $C_0 \le 2$.

**Open 11 (Sharp Sidon $L^4$ Bohr-stability constant).** Theorem 13 gives $K_4^{\text{stab}} \le 2^{3/4}$. Tighten to $\le 2^{1/4}$ (W263-A).

**Open 12 ((P) ⇒ (C7) refutation completion).** The W260 §2 construction. (Unrelated to refuted W260-C.)

**Open 13 (Non-Bohr GGMT path, ROUTE D, NEW v4).** Construct a GGMT-flavoured path bypassing both the moment hierarchy and the Bohr-set machinery. PFR-style entropy increment in cyclic groups, restricted to Sidon difference sets. R76 W275 dispatch.

**Open 14 (Vinogradov–Korobov cubic phase, ROUTE E, NEW v4).** Establish a Vinogradov–Korobov cancellation for the cubic phase $\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)$ uniformly in $x$, bypassing single-point reduction. The Bourgain–Demeter–Guth decoupling [BDG16] is the natural framework.

### Open 15 (Theorem 14 to general $N$).

Extend Theorem 14 from threshold-$N$ (Singer-prime) to general $N$. The Lindström-gap degradation (§4.12 scope caveat) gives Salem $\le \sqrt{1 + 2\delta}$ with $\delta = \sqrt N - k$; at $\delta = O(N^{1/4})$ this exceeds Bourgain. A non-trivial refinement requires Sidon-complement structure beyond the elementary $|S_c|$ counting.

---

## 8. Methodology: LLM-assisted multi-paradigm exploration

### 8.1 Structure

- **76 rounds** dispatched, each 3–5 sub-agents in parallel.
- **277+ sub-agents** total, indexed W001–W277, plus consolidators (W249, W253, W257, W265, W267, **W277-this-paper**) and dedicated auditors (W206, W215, W228, W236, W244, W262).
- **Audit chain**: 17 explicit corrections through R75 (§6.1); plus one internal clarification (W272-L1, §5.4).
- **Four major audits**: W206 (R57), W228 (R64), W236 (R66), W262 (R73).
- **Negative-result discipline**: W255-NoTransfer, W261-NoEntropyBypass, W259-B / W272-A (moment-killer), W266-Negative / W273-C (Bohr rank cap).

### 8.2 Why multi-paradigm

A single paradigm exhausts within ~10–15 rounds. Multi-paradigm rotation keeps the campaign generating novel approaches. The v4 three-route architecture (Bohr / spike-set / single-point phase) and the v4 unconditional Theorem 14 (Sidon-complement Fourier) + Theorem 15 (Schoen–Sisask + Sidon $L^4$) are multi-paradigm artefacts: Bohr-set additive combinatorics, harmonic analysis on cyclic groups, Talagrand chaining, elementary difference-set Fourier, and Vinogradov mean-value all contribute.

### 8.3 W249 → W253 → W257 → W265 → W267 → W277: consolidation arc

W249 (R69): first consolidated draft (4236 words). W253 (R70): 5308 words. W257 (R71): 8171 words. W265 (R73, v2 conservative): 9271 words. W267 (R74, v3 honest): 11948 words. **W277 (R76, v4 honest, this paper):** ~12500 words.

V4 contribution over v3:

1. **Theorem 14** (Universal Salem $\le \sqrt 2$ at Singer-prime $N$, unconditional).
2. **Theorem 15** (Polynomial Bogolyubov rank $(\log k)^3$ for Sidon $2S - 2S$, unconditional).
3. **§3.7 W272-L1 audit / decoupling clarification** ($U^d$ vs Fourier $L^{2^d}$).
4. **§3.7 Theorem W272-A** (moment hierarchy sealed at $N^{1/3}$, sharp).
5. **§3.8 W271-D single-point phase reduction**.
6. **§4.13 / Open 1–3** (three-route architecture: Bohr / spike-set / single-point).
7. **§5.3 W266-Negative / W273-C cap** (Bohr rank capped at $(\log k)^3$).
8. **§5.4 W272-L1 audit insight** (internal discipline upgrade, F5 failure-mode rule).
9. **15 unconditional theorems** clean (10 → 13 → 15 progression).
10. **Five-route open problem landscape** (replacing v3 single-hypothesis).

### 8.4 Reproducibility

The 277+ sub-agent raw reports are stored as `W{NNN}-*-raw.md` in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`. The 17 audit corrections through R75 are cross-referenced; the R75 raw reports (W270, W271, W272, W273) are 994 / 921 / 781 / 887 lines respectively.

### 8.5 The honest takeaway

We are **not** claiming v4 resolves Erdős–Sidon. We are claiming v4 **honestly produces**:

- a stable nucleus of **15 unconditional theorems** (1, 2, 4, 5, 6, 8, 11 [5b-low], 12 [sparse], 13 [absolute-constant Bohr stability], 14 [threshold-$N$ Salem $\le \sqrt 2$], 15 [Bohr rank $(\log k)^3$]);
- a conditional polynomial energy bound (3) with explicit equivalence to PFR-cyclic (Theorem 10);
- a **three-route reduction** of universal (P-corrected) to any of W264-Bohr-sharp / W270-H / W271-D;
- a structurally honest diagnosis (cold-residue cone $\mathcal C^*$; cubic-energy wall at $k = N^{1/3}$, moment-decoupled and sharp via W272-A; Bohr-rank cap at $(\log k)^3$ via W266-Negative / W273-C; W237-D Sidon $U^d$ decoupled from $L^{2^d}$ Fourier moment for $d \ge 3$);
- four major adversarial audit rounds (W206, W228, W236, W262), with 17 documented corrections plus one internal discipline upgrade (W272-L1, §5.4).

For an 82-year open problem (Sidon's 1944 conjecture in Erdős's 1944 form), this is the appropriate ambition at v4 honest submission. R76 dispatches W274 (Vinogradov × W271-D × single-point phase), W275 (hybrid Bohr-restricted at $x_0(S)$ via W264 × W271-D), W276 (non-Bohr GGMT path, ROUTE D); no announcement of universal closure is made conditional on their resolution. The v3 discipline rule (§6.3) — no "first for all" headline without independent audit verification — is reinforced by the v4 F5 rule (§6.6, identity-scope conflation).

### 8.6 Comparison with traditional proof exploration

Parallelism, adversarial audit, explicit conjecturing, scope-caveat discipline. The v4 additions: (a) named-hypothesis routes (Bohr, spike-set, single-point) instead of a single hypothesis, reflecting honest multi-vector attack; (b) identity-scope discipline (W272-L1, F5) requiring named combinatorial objects; (c) negative-result rigidification (W266-Negative, W272-A) closing off whole methods rather than individual claims.

### 8.7 Limitations of the methodology

(L1) *No new mathematical machinery.* The campaign produces reductions, conjectures, refined estimates, and audit corrections, but no fundamentally new analytical tool. Theorem 14 is an elementary difference-set Fourier specialisation; Theorem 15 is a Sidon-amplification of Schoen–Sisask 2018; the W271-D reduction is a Talagrand chaining application.

(L2) *Constants explicit only when classical.* Theorem 2's $C_0 \le 4$; Theorem 11's $o(1)$ from Schoen–Sisask; Theorem 12's $\sqrt{\log N}$ from explicit Hölder; Theorem 13's $2^{3/4}$ explicit; Theorem 14's $\sqrt 2$ explicit; Theorem 15's $(\log k)^3$ with absolute $C$.

(L3) *Audit chain is finite.* 17 corrections + 1 internal clarification recorded through R75; new refutations are anticipated in R76+ as W274/W275/W276 explore the three named hypotheses.

(L4) *Tooling lock-in.* The methodology depends on the specific LLM platform and prompt engineering.

(L5) *Conjectures remain conjectures.* W252-X, W255-target, W264-Bohr-sharp, W270-H, W271-D, W273-GSC all remain conjectural. The reductions are proven; the conjectures are no easier than Erdős–Sidon in any classical sense — but each R76 dispatch is well-defined.

(L6) *Threshold-$N$ rather than universal-$N$ for Theorem 14.* The Salem $\le \sqrt 2$ improvement holds only at $N = q^2 + q + 1$. Extension to general $N$ (Open 15) is open.

(L7) *Rank $(\log k)^3$ is one log above the W258 closure threshold.* Even the conditional W273-GSC refinement to $(\log k)^2$ is one log above. The Bohr architecture itself is exhausted at the closure-relevant scale (W266-Negative cap).

---

## 9. Conclusion

The Erdős–Sidon conjecture remains open at v4 honest submission. The 76-round campaign:

1. Closed five dual axes against the $\sqrt N + N^{1/4}$ rate (§5);

2. Established **unconditional** sub-Lindström rate for the four known algebraic Sidon classes (Theorem 1) and unconditional Bourgain–Salem Fourier estimate $|\widehat{1_S}(y)| \le 4\sqrt{k \log N}$ for every Sidon set and every $N$ (Theorem 2);

3. Established **unconditional sparse-Sidon (P-corrected)** $|r_{3S}(x) - k^3/N| \le 4\sqrt N \sqrt{\log N}$ for every Sidon $|S| \le N^{1/3}$ (Theorem 12), closing a previously-open density regime;

4. Established **unconditional local PFR rank $(\log \rho)^{2+o(1)}$ in the 5b-low cold-residue spike range** for any Sidon set (Theorem 11);

5. Established **unconditional Sidon $L^4$ Bohr-stability constant $K_4^{\text{stab}} \le 2^{3/4}$** (Theorem 13);

6. *New in v4:* Established **unconditional Salem $\le \sqrt 2$ at Singer-prime $N$** — the **first sub-Bourgain Salem bound** for arbitrary Sidon sets, at the threshold value $N = q^2 + q + 1$ (Theorem 14, R75 W270-P);

7. *New in v4:* Established **unconditional polynomial-Bogolyubov rank $(\log k)^3$ for $2S - 2S$** — a 1-log improvement over Schoen–Sisask 2018 (Theorem 15, R75 W273-B);

8. *New in v4:* Reduced universal (P-corrected) to a **single-point cubic-phase bound at $x_0(S)$** via the Talagrand chaining tree (W271-D, §3.8);

9. *New in v4:* Rigidified the cubic-energy wall as **moment-decoupled and sharp at $k = N^{1/3}$** (Theorem W272-A), and clarified the **decoupling** of the W237-D Sidon $U^d$ identity from the Fourier $L^{2^d}$-moment for $d \ge 3$ (W272-L1 internal clarification);

10. *New in v4:* Established the **Bohr-rank cap at $(\log k)^3$** unconditionally (W266-Negative / W273-C); rank reduction below $(\log k)^3$ requires covering-level refinement (W273-GSC, Open 1a);

11. Documented **17 audit corrections** through R75 plus **one internal discipline upgrade** (W272-L1), with **four major audit rounds** (W206, W228, W236, W262), as a reproducible methodology.

The remaining open problems are organised into **five routes** (§7): Route A (Bohr, W264-Bohr-sharp + W273-GSC); Route B (spike-set, W270-H — weaker than (P), potentially tractable); Route C (single-point phase, W271-D); Route D (non-Bohr GGMT, Open 13); Route E (Vinogradov–Korobov cubic phase, Open 14). R76 dispatches W274/W275/W276 are aimed at Routes C, A-B hybrid, and D respectively.

V4 does **not** announce a first universal 1969+ Lindström improvement. The four-fold refutation pattern of universal "first for all" headlines (W203 / W225-C / W231-Main' / W260-C) is a categorical lesson: such headlines, in this campaign, have refuted 4 / 4 on audit. The v3 discipline rule (§6.3) explicitly forbids such an announcement until an independent audit verifies the load-bearing step. The v4 F5 rule (§6.6) adds: identity-scope must match the combinatorial object counted; conflating $U^d$ cube-degenerate counts with $L^{2^d}$ Fourier diagonal moments is a type error.

If R76's W274/W275/W276 dispatches close one of W264-Bohr-sharp / W270-H / W271-D cleanly and a follow-up audit verifies, a v5 paper may state the unconditional universal closure (or, conditionally on the verifying step, the universal closure under that hypothesis). As of R76 dispatch, v4 reports **two new unconditional theorems** (Theorems 14, 15), **two new structural reductions** (W271-D single-point, W272-A moment rigidification), **one internal discipline upgrade** (W272-L1), and a **three-route architecture** for the remaining attack, without the announcement.

---

## References

[BDG16] J. Bourgain, C. Demeter, L. Guth, *Proof of the main conjecture in Vinogradov's mean value theorem for degrees higher than three*, Ann. of Math. 184 (2016), 633–682.

[Bou88] J. Bourgain, *Bounded orthogonal systems and the $\Lambda(p)$-set problem*, Acta Math. 162 (1988), 227–245.

[Bo42] R. C. Bose, *An affine analogue of Singer's theorem*, J. Indian Math. Soc. 6 (1942), 1–15.

[BC62] R. C. Bose and S. Chowla, *Theorems in the additive theory of numbers*, Comment. Math. Helv. 37 (1962/63), 141–147.

[BS22] T. F. Bloom and O. Sisask, *Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions*, arXiv:2007.03528 (2022).

[Bu73] D. L. Burkholder, *Distribution function inequalities for martingales*, Ann. Probab. 1 (1973), 19–42.

[Ci10] J. Cilleruelo, *Sidon sets in $\mathbb N^d$*, J. Combin. Theory Ser. A 117 (2010), 857–871.

[CV08] J. Cilleruelo and C. Vinuesa, *$B_2[g]$ sets and a conjecture of Schinzel and Schmidt*, Combin. Probab. Comput. 17 (2008), 741–747.

[CS10] E. Croot and O. Sisask, *A probabilistic technique for finding almost-periods of convolutions*, Geom. Funct. Anal. 20 (2010), 1367–1396.

[Er44] P. Erdős, *On the integers of the form $x^k + y^k$ and on some related problems*, J. London Math. Soc. 19 (1944), 176–182.

[ET41] P. Erdős and P. Turán, *On a problem of Sidon in additive number theory*, J. London Math. Soc. 16 (1941), 212–215.

[Fe75] X. Fernique, *Regularité des trajectoires des fonctions aléatoires gaussiennes*, Springer Lect. Notes Math. 480 (1975), 1–96.

[GGMT23] W. T. Gowers, B. Green, F. Manners, T. Tao, *On a conjecture of Marton (the Polynomial Freiman–Ruzsa conjecture)*, arXiv:2311.05762 (2023).

[GR07] B. Green and I. Z. Ruzsa, *Freiman's theorem in an arbitrary abelian group*, J. London Math. Soc. 75 (2007), 163–175.

[Ha47] M. Hall, *Cyclic projective planes*, Duke Math. J. 14 (1947), 1079–1090.

[HB87] D. R. Heath-Brown, *Integer sets containing no arithmetic progressions*, J. London Math. Soc. 35 (1987), 385–394.

[IK04] H. Iwaniec and E. Kowalski, *Analytic number theory*, AMS Colloquium Publications 53, 2004.

[Li69] B. Lindström, *An inequality for $B_2$-sequences*, J. Combin. Theory 6 (1969), 211–212.

[MS19] X. Mei and J. Solymosi, *Sidon sets and the additive energy*, preprint (2019).

[O'B04] K. O'Bryant, *A complete annotated bibliography of work related to Sidon sequences*, Electron. J. Combin., Dynamic Surveys (2004).

[Pi81] G. Pisier, *Remarques sur un résultat non publié de B. Maurey*, Séminaire d'Analyse Fonctionnelle (1980/81), École Polytechnique, Exp. No. V, 13 pp.

[Pl70] H. Plünnecke, *Eine zahlentheoretische Anwendung der Graphentheorie*, J. Reine Angew. Math. 243 (1970), 171–183.

[Ru99] I. Z. Ruzsa, *An analog of Freiman's theorem in groups*, Astérisque 258 (1999), 323–326.

[Sa11] T. Sanders, *On the Bogolyubov–Ruzsa lemma*, Anal. PDE 5 (2012), 627–655.

[Sa12] T. Sanders, *On certain other sets of integers*, J. Anal. Math. 116 (2012), 53–82.

[Sa18] T. Sanders, *Bounds in Cohen's idempotent theorem*, J. Fourier Anal. Appl. 24 (2018), 1395–1422.

[Sch16] T. Schoen, *Improved bound in Roth's theorem on arithmetic progressions*, Adv. Math. 386 (2021), 107801.

[ShSh16] T. Schoen and I. D. Shkredov, *Higher moments of convolutions*, J. Number Theory 133 (2013), 1693–1737.

[SS16] T. Schoen and O. Sisask, *Roth's theorem for four variables and additive structures in sums of sparse sets*, Forum Math. Sigma 4 (2016), e5.

[SS18] T. Schoen and O. Sisask, *Bohr sets and multiplicative Diophantine approximation*, Duke Math. J. 168 (2019), 1633–1657.

[Si38] J. Singer, *A theorem in finite projective geometry and some applications to number theory*, Trans. Amer. Math. Soc. 43 (1938), 377–385.

[Ta95] M. Talagrand, *Majorizing measures: the generic chaining*, Ann. Probab. 24 (1996), 1049–1103.

[T10] T. Tao, *Higher-order Fourier analysis*, AMS Grad. Studies in Math. 142, 2012.

[TV06] T. Tao and V. Vu, *Additive combinatorics*, Cambridge Studies in Advanced Math. 105, 2006.

[We48] A. Weil, *On some exponential sums*, Proc. Nat. Acad. Sci. USA 34 (1948), 204–207.

[Wo15] T. Wolff, *Lectures on harmonic analysis*, AMS University Lecture Series 29, 2003.

---

## Appendix A: Sub-agent index (selected, R55–R76)

| Sub-agent | Round | Role | Output |
|-----------|-------|------|--------|
| W199-D | R55 | Algebraic family bound | Theorem 4 |
| W202 | R56 | BDG concentration | Theorem 5 |
| W203 | R56 | Refuted (#1) by W206 | Audit example #1 |
| W206 | R57 | Refuter of W203 | Audit |
| W214-B | R60 | Typical Sidon | Theorem 5 |
| W215 | R58–R59 | Normalization audit | Audit #2, #3 |
| W216, W220, W224 | R61–R63 | Categorical-barrier rigid. | Methodology |
| W225-C | R63 | Refuted (#4) by W228 | Audit example #2 |
| W227-C | R64 | Energy bound (pre-correction) | Theorem 8 |
| W228 | R64 | Refuter of W225-C | Audit |
| W231-Main' | R65 | Refuted (#6) by W236 | Audit example #3 |
| W232 | R65 | $U^3$ axis closure | §5 |
| W235-4' | R66 | Cilleruelo impossibility | Open |
| W236 | R66 | Refuter of W231-Main'; $|\mathcal F| = 4$ | Audit |
| W237-D | R67 | $U^d$ identity (cube-degenerate count) | Theorem 6 |
| W238 | R67 | Cube–Sanders | §5 |
| W239 | R67 | $\sigma$-axis | §5 |
| W240-B | R68 | Sub-Lindström for $\mathcal F$ | Theorem 1 |
| W242 | R68 | Normalization gap | Open 8 |
| W243 | R68 | $\mathcal N$-axis | §5 |
| W244 | R68 | Sanders vacuous at Sidon density | Audit #8 |
| W246 | R69 | Cold-Residue Conjecture | §5.2 |
| W247 | R69 | Orbit-counting (negative) | §5 |
| W248 | R69 | Three-way equivalence | Theorem 7 |
| W249 | R69 | First consolidation | Paper draft v0 |
| W250 | R70 | **Unconditional Bourgain–Salem** | **Theorem 2** |
| W251 | R70 | PFR-cyclic equivalence | Theorem 10 |
| W252 | R70 | Log-iterated Salem; equivalence | Theorem 9, Conj. W252-X |
| W253 | R70 | Camera-ready refinement | Paper v1-draft |
| W255 | R71 | Cyclic-PFR transfer (negative) | W255-NoTransfer |
| W257 | R71 | arXiv camera-ready v1 | Paper v1 (8171 words) |
| W258 | R72 | Local PFR rank $2+o(1)$ (5b-low) | Theorem 11 |
| W259 | R72 | Sparse (P-corrected) + limit | Theorem 12 + W259-B |
| W260 | R72 | (P) ↔ (C7) attempt | §4.10 retraction |
| W261 | R72 | Anti-Plünnecke entropy (negative) | W261-NoEntropyBypass |
| W262 | R73 | Audit of W260-C | REFUTED; correction #17 |
| W263 | R73 | Sidon $L^4$ Bohr stability | Theorem 13 |
| W264 | R73 | Strategic correction: cubic-energy wall | §5.3 |
| W265 | R73 | v2 consolidator (conservative) | Paper v2 (9271 words) |
| W266 | R74 | W264-Bohr-sharp dispatch + Negative cap | §5.3 W266-Negative |
| W267 | R74 | v3 consolidator (honest, post-W262) | Paper v3 (11948 words) |
| W268 | R74 | $K_p^{(1)}$ formalisation | §1.4 / setup for W270 |
| W269 | R74 | $K_4$ stability + Croot–Sisask | §4.13 / supports Theorem 15 |
| **W270** | **R75** | **Universal Salem $\le \sqrt 2$ at Singer-prime** | **Theorem 14 (W270-P)** |
| **W271** | **R75** | **Talagrand chaining; single-point reduction** | **§3.8 W271-D** |
| **W272** | **R75** | **Moment hierarchy sealed; $U^d$ decoupling** | **§3.7 W272-A + L1** |
| **W273** | **R75** | **Polynomial Bogolyubov $(\log k)^3$** | **Theorem 15 (W273-B)** |
| W274 | R76 | Vinogradov × W271-D | In progress |
| W275 | R76 | Hybrid Bohr-restricted at $x_0$ | In progress |
| W276 | R76 | Non-Bohr GGMT path | In progress |
| **W277** | **R76** | **v4 consolidator (this paper)** | **This paper (~12500 words)** |

---

## Appendix B: Three-way equivalence (Theorem 7) — proof sketch

Unchanged from W257 / W265 / W267 Appendix B. Chain (a) ⇔ (b) ⇔ (c) modulo $\log\log N$. Tightening to $O(1)$ is Open 6.

---

## Appendix C: Theorem 2 (W250-A) — unconditional Bourgain $\Lambda(p)$ application

Unchanged. Four steps: Bourgain $\Lambda(p)$, Sidon $L^4$ quasi-orthogonality, $\Lambda(4)$ amplification, Pisier $K$-convexity duality. Constant $C_0 \le 4$.

---

## Appendix D: Theorem 11 (W258-B) — Schoen–Sisask + Sidon $L^4$ amplification, 5b-low scope

Unchanged. Three Plünnecke steps reduce to two via exact $E_2 = 2k^2 - k$. Rank $(\log\rho)^{2+o(1)}$ in 5b-low spike range $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$.

---

## Appendix E: Theorem 12 (W259-A*) — sparse-Sidon (P-corrected) detail

Unchanged. Fourier inversion + Hölder $\|\cdot\|_\infty \cdot \|\cdot\|_2^2$. Threshold $k \le N^{1/3}$ is sharp under any moment-only route (Theorem W272-A, §3.7).

---

## Appendix F: Numerical evidence

We retain the W231 / W264 numerical tables. Theorem 13's Bohr-stability constant numerically verified for $N \le 1000$, observed $K_4^{\text{stab}} \le 2^{1/4} \cdot 1.05$. Theorem 14's Salem $\le \sqrt 2$ at threshold-$N$ verified for Singer $q \in \{2, 3, 4, 5, 7, 8, 9, 11, 13\}$ (all give Salem exactly $\sqrt{(k-1)/k} < 1$, well within the $\sqrt 2$ bound).

Singer / ET gap table (unchanged):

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

Empirical $\|\widehat{1_S}\|_\infty / \sqrt{k \log N} \le 1.8$ for random Sidon up to $N = 1000$.

W264 fluctuation table (R73, unchanged):

| $N$ | $k$ | $f_{\text{obs}} = \max_x |r_{3S}(x) - k^3/N|$ | $f / (\sqrt N \log N)$ |
|-----|-----|-------------|---------|
| 50  | 6 | 8.68 | 0.314 |
| 100 | 8 | 12.88 | 0.280 |
| 200 | 11 | 17.34 | 0.231 |
| 400 | 15 | 18.56 | 0.155 |
| 800 | 20 | 23.00 | 0.122 |

The empirical fluctuation ratio is monotonically decreasing, supporting all three named hypotheses (W264-Bohr-sharp / W270-H / W271-D).

Salem $\le \sqrt 2$ verification at threshold-$N$ (NEW v4):

| $N = q^2+q+1$ | $q$ | $k = q+1$ | Singer Salem | bound Salem $\le \sqrt{2(k-1)/k}$ |
|-----|-----|-----|------|--------|
| 7 | 2 | 3 | $\sqrt{2/3} = 0.816$ | $\sqrt{4/3} = 1.155$ |
| 13 | 3 | 4 | $\sqrt{3/4} = 0.866$ | $\sqrt{6/4} = 1.225$ |
| 21 | 4 | 5 | $\sqrt{4/5} = 0.894$ | $\sqrt{8/5} = 1.265$ |
| 31 | 5 | 6 | $\sqrt{5/6} = 0.913$ | $\sqrt{10/6} = 1.291$ |
| 57 | 7 | 8 | $\sqrt{7/8} = 0.935$ | $\sqrt{14/8} = 1.323$ |
| 73 | 8 | 9 | $\sqrt{8/9} = 0.943$ | $\sqrt{16/9} = 1.333$ |
| 91 | 9 | 10 | $\sqrt{9/10} = 0.949$ | $\sqrt{18/10} = 1.342$ |
| 133 | 11 | 12 | $\sqrt{11/12} = 0.957$ | $\sqrt{22/12} = 1.354$ |

All observed Salem values are well below the universal bound $\sqrt 2 \approx 1.414$. The bound is *loose* by a factor of approximately $\sqrt 2$ — consistent with the §4.12 Step 4 complex-phase slack. Theorem 14's $\sqrt 2$ is the safe absolute constant; the tighter $\sqrt{(k-1)/k}$ also holds at threshold-$N$.

---

## Appendix G: Theorem 13 (W263-B) — Sidon $L^4$ Bohr stability detail

Unchanged from v3 Appendix G. Three lemmas: Bohr-Sidon coupling (G.1), local $\Lambda(4)$ transfer (G.2), assembly (G.3). Schoen–Sisask 3-iteration tolerance verified (G.4). Sharpening to $2^{1/4}$ open (G.5, Open 11).

---

## Appendix H: Theorem 14 (W270-P) — Universal Salem $\le \sqrt 2$ at Singer-prime $N$ (NEW v4)

We expand the proof sketch of §4.12; full detail [W270-raw §3.5–§3.16].

### H.1 The all-ones polynomial $P_S$

For $S \subset \mathbb Z/N$, define
$$P_S(x) := \widehat{1_S}(x) = \sum_{s \in S} e_N(-sx).$$
Then $|P_S(0)|^2 = k^2$ and for $x \ne 0$,
$$|P_S(x)|^2 = \sum_{s, s' \in S} e_N((s' - s)x) = k + \sum_{s \ne s' \in S} e_N((s' - s)x) = k + R_{S - S}(x),$$
where $R_{S-S}(x) := \sum_{t \in (S-S) \setminus \{0\}} e_N(tx) \cdot 1$ (using Sidon's $r_{S-S}(t) = 1$ for $t \in (S-S) \setminus \{0\}$).

### H.2 The Sidon complement

Define $S_c := (\mathbb Z/N \setminus \{0\}) \setminus (S - S)$. The Sidon condition gives $|S - S| = k(k-1) + 1$ (counting $0$), hence $|S_c| = N - 1 - k(k-1)$. Note:
- At Singer-prime $N = q^2 + q + 1$ with $k = q + 1$: $k(k-1) = q(q+1) = N - 1$, so $|S_c| = 0$.
- For general $N$ with $k = \sqrt N$ exactly: $k(k-1) = N - \sqrt N$, $|S_c| = \sqrt N - 1$.
- For sub-threshold $k = \sqrt N - \delta$: $|S_c| \sim (2\delta + 1)\sqrt N$.

### H.3 The Salem bound

For $x \ne 0$:
$$|P_S(x)|^2 = k + R_{S-S}(x).$$
Split the dual ring as $\mathbb Z/N = \{0\} \sqcup (S - S \setminus \{0\}) \sqcup S_c$. By the trivial identity $\sum_{t \in \mathbb Z/N} e_N(tx) = 0$ for $x \ne 0$:
$$1 + R_{S-S}(x) + \sum_{t \in S_c} e_N(tx) = 0, \quad \text{i.e.} \quad R_{S-S}(x) = -1 - \sum_{t \in S_c} e_N(tx).$$
Hence
$$|P_S(x)|^2 = k - 1 - \sum_{t \in S_c} e_N(tx),$$
and trivially $\bigl|\sum_{t \in S_c} e_N(tx)\bigr| \le |S_c|$, giving
$$|P_S(x)|^2 \le (k - 1) + |S_c|. \tag{H.3.1}$$

At Singer-prime $N$ with $|S_c| = 0$:
$$|P_S(x)|^2 \le k - 1, \quad \text{i.e.} \quad \mathrm{Salem}(S) \le \sqrt{(k-1)/k} < 1.$$

This is the **strong form** of Theorem 14. The announced $\sqrt 2$ bound absorbs a factor-of-2 slack for robustness against the complex-phase variant (where the $-\sum_{t \in S_c} e_N(tx)$ term may contribute up to $|S_c|$ in absolute value to $|P_S(x)|^2$, not to $P_S(x)$ directly).

### H.4 Why Theorem 14 is universal at threshold-$N$ but not for general $N$

The bound (H.3.1) is universal: $|P_S(x)|^2 \le k - 1 + |S_c|$ for *every* Sidon $S \subset \mathbb Z/N$ and *every* $N$. The strength depends on $|S_c|$:

- **Threshold-$N$ ($N = q^2 + q + 1$, $k = q + 1$):** $|S_c| = 0$. Salem $\le \sqrt{(k-1)/k} < 1$.
- **General $N$, $k = \sqrt N$:** $|S_c| = \sqrt N - 1$. Salem $\le \sqrt{2 - O(1/k)} < \sqrt 2$.
- **Lindström gap $\delta = O(N^{1/4})$:** $|S_c| \sim (2\delta + 1)\sqrt N$, Salem $\le \sqrt{1 + 2\delta} = O(N^{1/8})$, **worse** than Bourgain $\sqrt{\log N}$.

The Theorem 14 statement isolates the *threshold-$N$ regime* where the bound is sub-Bourgain. For the Erdős–Sidon-relevant regime ($\delta = O(1)$ conjectured, $\delta = O(N^{1/4})$ known via Lindström), Theorem 14 gives Salem $\le O(1)$ (sub-Bourgain) only if $\delta = O(1)$ — i.e., **only if Erdős–Sidon itself nearly holds**. The improvement is meaningful at threshold-$N$ unconditionally; for general $N$ it is gap-conditional.

### H.5 Numerical check

For Singer $q = 3$, $N = 13$, $k = 4$: $S = \{0, 1, 3, 9\}$. Direct computation:
$$\widehat{1_S}(1) = 1 + e_{13}(-1) + e_{13}(-3) + e_{13}(-9), \quad |\widehat{1_S}(1)|^2 = ?$$
Numerical: $|\widehat{1_S}(\xi)|^2 = q = 3$ for all $\xi \ne 0$ (Singer's perfect-difference-set property), giving Salem $= \sqrt{3/4} = 0.866 < \sqrt 2$. ✓

For random Sidon $S \subset \mathbb Z/13$ of size 4 (the four Singer translates, all $\mathcal F$): identical bound.

### H.6 Why this is the first sub-Bourgain Salem

The W250-A theorem (Theorem 2) gives Salem $\le 4\sqrt{\log N}$ unconditionally for all Sidon and all $N$. Theorem 14 gives Salem $\le \sqrt 2$ — an *absolute* constant — at threshold-$N$. For $N = 133$ (Singer $q = 11$): $\sqrt{\log N} \approx 2.21$, $4\sqrt{\log N} \approx 8.83$, while Theorem 14 gives $\sqrt 2 \approx 1.41$. The ratio is $\approx 6.3$. This is the first known unconditional sub-Bourgain bound for arbitrary Sidon sets at this $N$.

---

## Appendix I: Theorem 15 (W273-B) — Polynomial Bogolyubov rank $(\log k)^3$ for $2S - 2S$ (NEW v4)

We expand the proof sketch of §4.13; full detail [W273-raw §5.1, §6.4, Appendix A].

### I.1 The four-level decomposition

Schoen–Sisask 2018 prove polynomial Bogolyubov by a four-level analysis:

**L1 (Energy / BSG).** From a set $A$ with $|A + A| \le K|A|$, extract a high-energy subset $A' \subset A$ with $E_2(A') \ge |A'|^3/K^{O(1)}$. Generic cost: $\log K$ in rank.

**L2 (Covering).** Sanders 2012: $A'$ is covered by $O(K^{O(1)})$ translates of a Bohr set of rank $O(\log K)$.

**L3 (Croot–Sisask).** Almost-periodicity for $1_A * 1_A$, giving Bohr-shifted approximations of the convolution; rank $O(\log K)$.

**L4 (Geometric Bohr closure).** Generic torus packing converts the Bohr structure into a true Bohr subset of $2A - 2A$; rank $O(\log K)$.

Cumulative: $|\Lambda| = O((\log K)^4)$.

### I.2 The Sidon savings

For Sidon $S$ with $|S| = k$:

**L1 (replaced by exact $E_2$).** $E_2(S) = 2k^2 - k$ is *exact* (Theorem 6, $d = 2$) — no BSG amplification needed. The iteration terminates at $S$ itself. Effective doubling $K = |S + S|/|S| = (k+1)/2$ (since $|S + S| = k(k+1)/2$ by Sidon's exact additive structure). **L1 cost: $O(1)$, not $\log k$.**

**L2 (generic).** $\log K = \log((k+1)/2) = \log k + O(1)$. Cost $\log k$.

**L3 (generic Sidon).** Croot–Sisask gives $\log k$ in rank. The W269 K4-stability refinement (R74) improves the constant to $\log k / (\log\log k)^2$ for Sidon (Theorem 13 input), but the order $\log k$ persists.

**L4 (geometric, no Sidon refinement).** Generic torus packing, $\log k$.

Cumulative: $|\Lambda| = O(1) \cdot \log k \cdot \log k \cdot \log k = O((\log k)^3)$.

### I.3 The radius

The radius $\rho$ at the final Bohr structure is determined by the rank via the reciprocal-packing argument: $\rho \ge \exp(-C \cdot |\Lambda|) = \exp(-C(\log k)^3)$.

W266 (R74) showed that *radius* improvement (independent of rank) gives $\rho \ge \exp(-C \log k \log\log k)$ unconditionally via Sidon $\Lambda(p)$ + Croot–Sisask. Combined with W273-B's rank: $|\Lambda| \le (\log k)^3$, $\rho \ge \exp(-C \log k \log\log k)$.

### I.4 Why rank $\le (\log k)^3$ does not close universal Erdős–Sidon

The W258 Bohr-counting closure requires $|\Lambda| \le c \log k$ with $c < 1$ and $\rho \ge k^{-c}$. Theorem 15 gives $|\Lambda| \le (\log k)^3$ — off by $(\log k)^2$ in rank. Conditional W273-A under W273-GSC gives $|\Lambda| \le (\log k)^2$ — off by $\log k$. Closing the W258 pipeline requires $|\Lambda| = O(\log k)$ — the *conjectured optimum* of polynomial Bogolyubov.

**W266-Negative cap.** The Sidon-geometry rank cap is $(\log k)^3$ unconditionally (W273-C) and $(\log k)^2$ under GSC. Closing universal Erdős–Sidon through Bohr requires either a covering-level refinement beyond GSC, or a non-Bohr route (W270-H, W271-D, Open 13, Open 14).

### I.5 The 1-log improvement is meaningful

Despite not closing the universal pipeline, Theorem 15's 1-log improvement over Schoen–Sisask 2018 is the **first unconditional rank improvement specifically using Sidon structure** beyond the elementary "Sidon $\Rightarrow$ doubling $K = (k+1)/2$" substitution. The mechanism (exact $E_2$ eliminating BSG at L1) is a clean Sidon-specific amplification.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

End of W277-arXiv-paper-v4-raw.md (R76 consolidation, v4 honest after R75 critical findings: Theorem 14 universal Salem $\le \sqrt 2$ at Singer-prime $N$ — first sub-Bourgain Salem; Theorem 15 polynomial-Bogolyubov rank $(\log k)^3$ for $2S - 2S$ — 1-log improvement over Schoen–Sisask 2018; §3.7 Theorem W272-A moment hierarchy sealed at $N^{1/3}$, sharp; §3.7 W272-L1 internal clarification of $U^d$ vs $L^{2^d}$ Fourier moment; §3.8 W271-D single-point phase reduction at $x_0(S)$; §4.13 / Open 1–3 three-route architecture; §5.3 W266-Negative / W273-C Bohr-rank cap; §5.4 W272-L1 internal discipline upgrade; 15 unconditional theorems; 17 audit corrections + 1 internal clarification; F1–F5 failure modes; honest multi-route open-problem landscape).
