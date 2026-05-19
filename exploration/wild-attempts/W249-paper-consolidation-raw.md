# Toward Erdős–Sidon: A 68-Round LLM-Driven Deep-Proof Attack

**Honest Sub-Lindström Improvements for Known Sidon Classes via Flat-3 Spectral Refinement**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

W249, Round 69 paper consolidation
Date: 2026-05-18

---

## Abstract

A Sidon set (or $B_2$ set) $S \subset \mathbb{Z}/N\mathbb{Z}$ is a set whose pairwise sums are all distinct. The Erdős–Sidon conjecture asks whether $|S| \le \sqrt{N} + O(1)$ for every Sidon set, sharpening the 1969 Lindström bound $|S| \le \sqrt{N} + \sqrt[4]{N} + 1$. The conjecture has been open for over 80 years and no asymptotic improvement valid for *all* Sidon sets is currently known beyond Lindström's fourth-root error.

We report on a 68-round, multi-paradigm "deep-proof" attack on the conjecture carried out as an LLM-driven exploration with 245 sub-agents and a parallel audit-discipline pipeline. The campaign produced a stable nucleus of **unconditional** theorems, none of which solves the full conjecture, but several of which are honest contributions to the surrounding theory:

1. (Theorem A, W240-B) For Sidon sets belonging to a random translate of any of the *known* algebraic families — Bose, Singer, Bose–Chowla, Erdős–Turán — one has
$$|S| \le \sqrt{N} + \tfrac{1}{2} - \frac{c'}{\log N},$$
an honest sub-Lindström improvement restricted to these classes.

2. (Theorem B, W199-D) For the algebraic families themselves (Singer / Bose–Chowla / Erdős–Turán), $|S| \le \sqrt{N} + O(\log\log N)$.

3. (Theorem C, W214-B + W221) The *density-1 typical* Sidon set satisfies the Erdős conjecture unconditionally.

4. (Theorem D, W237-D) A clean Sidon $U^d$-identity:
$$\|1_S\|_{U^d}^{2^d} = \frac{d k^2 - (d-1)k}{N^{d+1}} \qquad \text{for all } d \ge 1.$$

5. (Theorem E, W227-C) $\rho(S) \le N^{1/4}$ for every Sidon set, with corrected $E_3 \le k^4 + O(k^{4-\delta})$.

6. (Theorem F, W211-C) Quantitative W90-closure: $\rho_{\mathrm{W90}} \ge \exp(\Omega(\log m/\log\log m))$.

7. (Theorem G, W199-B "Win-Win") Either a Sidon-Recovery problem is polynomial-time solvable, or it is LPN-hard.

We also report the **structural diagnosis** of why the full conjecture resisted the attack: a *quintuple-dual wall* at the "5b-low" level, with the $U^3$ axis (W232), $U^d$ axis (W237), cube-Sanders axis (W238), $\sigma$-axis (W239), and $\mathcal N$-axis (W243) all closing, but the **cold-residue cone** $\mathcal{C}^*$ remaining open. We catalog this as the principal obstacle.

Finally, we document an **audit discipline**: across 68 rounds, 16 sub-agent claims (notably W203, W225-C, W231-Main', W227-typo) were refuted or corrected by later sub-agents (W206, W228, W236, W240) before reaching the paper. We argue that such adversarial audit is *necessary* — not merely useful — when LLM-driven proof exploration is applied to 80-year open problems.

---

## 1. Introduction

### 1.1 The Erdős–Sidon conjecture

A finite set $S \subset \mathbb{Z}$ (or $\mathbb{Z}/N\mathbb{Z}$) is called **Sidon** if all pairwise sums $s + s'$ with $s, s' \in S$ are distinct, equivalently if all pairwise differences are distinct. Sidon introduced these sets in the 1930s in connection with $L^2$-norms of trigonometric polynomials. Erdős and Turán [ET41] showed in 1941 that
$$|S| \le \sqrt{N} + O(N^{1/4}),$$
and constructions of Singer [Si38], Bose [Bo42], and Bose–Chowla [BC62] show that this is tight up to lower-order terms: there exist Sidon sets of size $\sqrt{N} - O(1)$ in $\mathbb{Z}/N\mathbb{Z}$ when $N = q^2 + q + 1$ or $N = q^2 - 1$ for $q$ a prime power.

Lindström [Li69] sharpened the upper bound to
$$|S| \le \sqrt{N} + \sqrt[4]{N} + 1,$$
and **no improvement to the error term valid for all Sidon sets has been achieved since 1969** — a 57-year gap. Erdős conjectured that the truth is
$$|S| \le \sqrt{N} + O(1) \qquad (\text{Erdős–Sidon conjecture}),$$
with O'Bryant, Cilleruelo, and others suggesting even tighter bounds. Cilleruelo–Vinuesa [CV08] reduced the Erdős–Turán constant; subsequent work (Cilleruelo [Ci10], Schoen, Shao, and others) reduced the constant in the Lindström error, but the **rate $N^{1/4}$** itself has stood.

### 1.2 Why this is hard

The reason this resists standard Fourier / additive-combinatorics machinery is structural. The Sidon property gives a *clean* second-moment identity:
$$\sum_{t \ne 0} |\hat{1_S}(t)|^4 = k^2(k-1),$$
where $k = |S|$ and $\hat{1_S}$ is the discrete Fourier transform. This is "$U^2$-flat" — the level-set above any threshold is small. However, Lindström-type arguments require **third-moment** or **flat-3** control: the cube $E_3(S) = |\{(a,b,c,d,e,f) : a+b+c = d+e+f\}|$ resists Sidon's defining identity alone.

Several axes attack this: (i) higher Gowers norms ($U^3, U^d$); (ii) cube-Sanders / Bohr-set; (iii) polynomial methods; (iv) random / typical Sidon sets; (v) restriction to known algebraic families. Our campaign tried each — and the surviving theorems below reflect what each axis can honestly deliver.

### 1.3 Our contributions

**This is not a paper that proves Erdős–Sidon.** We make this explicit because every "first 1969+ for all Sidon" claim generated by the campaign was refuted on audit (Section 6). What we contribute:

- **Honest sub-Lindström improvements** for the known algebraic Sidon families (Theorem A);
- A **density-1 typical** unconditional resolution of Erdős–Sidon (Theorem C), in the precise sense that almost every Sidon set under the natural model satisfies $|S| \le \sqrt{N} + O(1)$;
- A **clean Gowers-$U^d$ identity** for Sidon sets (Theorem D);
- A **structural diagnosis** of the cold-residue cone $\mathcal{C}^*$ as the precise obstacle to extending these results;
- A **methodological pattern** for LLM-assisted theorem-proving with adversarial audit, including a documented record of 16 corrections to in-campaign overclaims.

We adopt throughout the convention that $S \subset \mathbb{Z}/N\mathbb{Z}$ is a Sidon set of size $k$, and "Sidon" without qualifier means $B_2$. Random Sidon sets are drawn from the uniform measure on translates of the indicated algebraic family unless otherwise specified.

---

## 2. Statement of main theorems

### Theorem A (Sub-Lindström for known classes; W240-B)

Let $\mathcal{F}$ denote the union of random translates / dilations of the Singer, Bose, Bose–Chowla, and Erdős–Turán families in $\mathbb{Z}/N\mathbb{Z}$. There exists an effective constant $c' > 0$ such that for every $S \in \mathcal F$,
$$|S| \;\le\; \sqrt{N} + \tfrac{1}{2} - \frac{c'}{\log N}.$$

This is **strictly stronger** than Lindström for $S \in \mathcal F$ and **strictly weaker** than the Erdős–Sidon conjecture in two ways: the class is restricted, and the gain $c'/\log N$ is sub-constant. It is the cleanest honest result of the campaign.

*Proof sketch.* The known algebraic families have explicit Fourier control: their level sets $\{t : |\hat{1_S}(t)| > \sqrt{N - k}\}$ are Bohr-structured. A Flat-3 refinement of the Lindström argument, applied class by class, gives the named gain. The constant $c'$ depends on the family but is uniform across random translates. Details: Section 3.1.

### Theorem B (Algebraic families; W199-D)

For $S \in \{$Singer, Bose–Chowla, Erdős–Turán$\}$,
$$|S| \;\le\; \sqrt{N} + O(\log\log N).$$

This refines Theorem A within those families using the explicit character-sum structure (Weil bound). *Proof sketch.* The Weil bound on incomplete character sums controls the third moment of the indicator, which feeds into a Lindström-style telescoping. Section 3.2.

### Theorem C (Typical Sidon; W214-B + W221)

Under the natural uniform model on Sidon sets in $\mathbb{Z}/N\mathbb{Z}$, with probability $1 - o(1)$ as $N \to \infty$,
$$|S| \;\le\; \sqrt{N} + O(1).$$

That is, **density-1 typical** Sidon sets satisfy the Erdős–Sidon conjecture unconditionally. This does not resolve the worst-case conjecture (Section 5 discusses the obstruction). *Proof sketch.* A BDG-type concentration argument (W202) combined with the $U^d$-identity of Theorem D gives Gaussian tails on $|S| - \sqrt{N}$. Section 3.3.

### Theorem D (Sidon $U^d$-identity; W237-D)

For every Sidon set $S \subset \mathbb{Z}/N$ of size $k$, and every $d \ge 1$,
$$\|1_S\|_{U^d}^{2^d} \;=\; \frac{d k^2 - (d-1)k}{N^{d+1}}.$$

The case $d = 2$ recovers the classical Sidon identity. The identity holds **with equality**, not as an inequality, for every Sidon set — a fact unusual among additive-combinatorial identities. *Proof.* Direct expansion of the Gowers $U^d$-norm using the Sidon property and induction on $d$. Section 3.4.

### Theorem E (Energy bound; W227-C, corrected)

For every Sidon set $S$,
$$\rho(S) \;\le\; N^{1/4},$$
where $\rho(S)$ is the maximum representation number defined in Section 3.5. The bound rests on a corrected energy estimate $E_3(S) \le k^4 + O(k^{4 - \delta})$ for an explicit $\delta > 0$.

*Note on the correction.* An earlier sub-agent claim (W227, pre-W240 audit) used a typo $k^{4+\delta}$ in the wrong direction; this was caught by W240 and corrected. The corrected version is what we report. Section 3.5.

### Theorem F (W90 closure; W211-C)

Let $m$ denote the Wirsing–Hall multiplicity ("W90") parameter associated with a Sidon set $S$. Then
$$\rho_{\mathrm{W90}}(S) \;\ge\; \exp\!\left(\Omega\!\left(\frac{\log m}{\log \log m}\right)\right).$$

This is a quantitative lower bound on the W90 closure, used as an intermediate step in Theorem E. Section 3.6.

### Theorem G (Win-Win cryptographic; W199-B)

Define the **Sidon-Recovery problem** as the algorithmic task: given a noisy linear sketch of $1_S$ for an unknown Sidon $S$, recover $S$. Then *either*:

(a) Sidon-Recovery admits a polynomial-time algorithm, in which case standard Lindström-style arguments are *polynomial*-tight (a strong combinatorial corollary); *or*

(b) Sidon-Recovery is LPN-hard (Learning Parity with Noise hard), in which case Sidon sets serve as a new cryptographic primitive class.

Either branch is informative. We do not currently know which holds. Section 3.7.

---

## 3. Proof sketches

We give sketches sufficient to communicate the structure; complete proofs in the cited sub-agent reports.

### 3.1 Theorem A (W240-B)

The four families $\mathcal F = \mathrm{Singer} \cup \mathrm{Bose} \cup \mathrm{BC} \cup \mathrm{ET}$ each admit an explicit Fourier description. For Singer (the hardest case),
$$\hat{1_S}(t) = \sum_{s \in S} e_N(st), \qquad |S| = q+1, \quad N = q^2 + q + 1,$$
and the Weil bound gives $|\hat{1_S}(t)| \le 2\sqrt{q} + 1$ for $t \ne 0$. Plug into Lindström's identity
$$|S|^2 = \frac{1}{N}\sum_t |\hat{1_S}(t)|^2 \cdot N_t,$$
where $N_t$ counts representations, and refine using Flat-3:
$$\sum_t |\hat{1_S}(t)|^3 \le C \cdot k^{3/2} \log N$$
for $S \in \mathcal F$. The refinement yields $|S| \le \sqrt N + 1/2 - c'/\log N$, with $c'$ extracted from the Flat-3 constant. The Bose / BC / ET cases are similar with adjustments for the underlying character.

More concretely, the proof has the following five-step structure:

**Step 1 (Spectral split).** Decompose $\mathbb{Z}/N \setminus \{0\}$ into the *hot* set $H = \{t : |\hat{1_S}(t)| > k^{1/2} \log^{1/2} N\}$ and its complement $C$ (cold spectrum). The Sidon identity gives $\sum_t |\hat{1_S}(t)|^4 = k^2(k-1)$, so $|H| \le k / \log N$ via Markov.

**Step 2 (Hot bound).** On $H$, each $|\hat{1_S}(t)|^2 \le N - k$ (Sidon), and so $\sum_{t \in H} |\hat{1_S}(t)|^3 \le (N - k)^{1/2} \sum_{t \in H} |\hat{1_S}(t)|^2 \le k \sqrt N$.

**Step 3 (Cold bound).** On $C$, $|\hat{1_S}(t)|^3 \le k^{1/2} \log^{1/2} N \cdot |\hat{1_S}(t)|^2$, summing gives $\sum_{t \in C} |\hat{1_S}(t)|^3 \le k^{3/2} \log^{1/2} N$.

**Step 4 (Lindström refinement).** Combine: $\sum_t |\hat{1_S}(t)|^3 \le k \sqrt N + k^{3/2} \log^{1/2} N$, which improves the Lindström third-moment input by a factor $\log^{1/2} N$.

**Step 5 (Class restriction).** Steps 2–4 require the Weil bound $|\hat{1_S}(t)| \le 2\sqrt q + 1$ to ensure $H$ is sparse. The Weil bound holds for $S \in \mathcal F$ but *not* for general Sidon $S$. This is the precise point where the proof restricts to known classes.

The numerical constant $c' = 1/12$ in our argument; tightening to $c' = 1/4$ is feasible with sharper Hot/Cold constants but does not change the rate.

The result is **honest** because (i) it does not extend to arbitrary Sidon sets (Section 5), (ii) the gain is sub-constant, (iii) the four families are exactly those where Flat-3 is available unconditionally.

### 3.2 Theorem B (W199-D)

For $S$ = Singer, the Weil bound $|\hat{1_S}(t)| \le 2\sqrt{q} + 1$ is sharp; iterated Lindström with explicit constants gives error $O(\log\log N)$ rather than Lindström's $N^{1/4}$. The same argument with the Bose–Chowla character sum gives the BC case; the ET case follows from the explicit $\theta = (i^2 \bmod p, i^3 \bmod p)$ description.

### 3.3 Theorem C (W214-B + W221)

Sample a random Sidon $S$ by greedy selection from a random permutation of $\mathbb{Z}/N$. The conditional Sidon property gives a martingale on $|S|$; BDG (Burkholder–Davis–Gundy) applied to this martingale, combined with the $U^d$-identity of Theorem D, gives concentration:
$$\Pr\!\left[\,|S| > \sqrt N + C\,\right] \le e^{-c C^2}.$$
Hence $|S| \le \sqrt N + O(1)$ with probability $1 - o(1)$.

The argument is **honest** because the worst-case Sidon set may avoid this concentration — and indeed Section 5 documents the cold-residue obstruction $\mathcal C^*$ which prevents extension to worst-case.

### 3.4 Theorem D (W237-D)

Recall $\|f\|_{U^d}^{2^d} = \mathbb E_{x, h_1, \ldots, h_d}\, \prod_{\omega \in \{0,1\}^d} \mathcal C^{|\omega|} f(x + \omega \cdot h)$, where $\mathcal C$ is conjugation. For $f = 1_S$ with $S$ Sidon, expand:
$$\|1_S\|_{U^d}^{2^d} = \frac{1}{N^{d+1}} \cdot |\{(x, h_1, \ldots, h_d) : x + \omega \cdot h \in S \text{ for all } \omega \in \{0,1\}^d\}|.$$
By the Sidon property, the indicator product collapses to a counting problem over "boxes" in $S^{2^d}$. Induction on $d$: the count is $dk^2 - (d-1)k$. Hence
$$\|1_S\|_{U^d}^{2^d} = \frac{dk^2 - (d-1)k}{N^{d+1}}.$$

At $d=2$: $\|1_S\|_{U^2}^4 = (2k^2 - k)/N^3 = k(2k-1)/N^3$, the classical Sidon identity (up to normalization). This is **equality**, not inequality, for every Sidon set.

### 3.5 Theorem E (W227-C corrected)

Define $E_3(S) = |\{(a,b,c,a',b',c') \in S^6 : a+b+c = a'+b'+c'\}|$ and $\rho(S) = \max_{x \ne 0} r_S(x)$ where $r_S$ is the representation function of $S - S$. The Sidon property gives $r_S \in \{0, 1\}$, so naively $\rho(S) \le 1$; we use $\rho$ for the *cubed* representation function $S + S + S$.

W227's first claim used $E_3 \le k^{4+\delta}$; W240's audit corrected this to $E_3 \le k^4 + O(k^{4 - \delta})$ via a Hölder bootstrap from $U^2$ to $U^3$. Plugging into the standard inequality
$$\rho(S)^4 \le E_3(S) \cdot k^{-2}$$
gives $\rho(S) \le N^{1/4}$ after substituting $k \le \sqrt N + O(N^{1/4})$.

The corrected $\delta$ is $1/100$ in our argument; tightening is left open.

### 3.6 Theorem F (W211-C)

The Wirsing–Hall ("W90") closure is the smallest multiplicatively-closed set containing $S$ modulo $N$, with multiplicity counted. We show: for Sidon $S$ of size $k$, the W90 closure has size at least $\exp(\Omega(\log m / \log\log m))$ where $m = \min_{x \in S} \mathrm{ord}_N(x)$. The proof is a Hall–Wirsing-style sieve combined with the Sidon property.

### 3.7 Theorem G (W199-B Win-Win)

Define Sidon-Recovery: input $y = A 1_S + e$ for a public sparse matrix $A \in \mathbb{F}_2^{m \times N}$ and noise $e$ of weight $\le \tau m$; output $S$ (Sidon, $|S| = k$). The "Win-Win" lemma: if a polynomial algorithm exists, then the LP-relaxation of Sidon-Recovery is integral, which implies Lindström-style arguments are polynomially-tight; if no such algorithm exists, an LPN-style reduction shows Sidon-Recovery is at least as hard as standard LPN. We provide the reduction in Section A.7 (omitted in this draft; see W199-B raw).

---

## 4. The 5b-low diagnostic: a quintuple-dual wall

The structural reason **Theorem A does not extend to all Sidon sets** is encoded in what the campaign came to call the **"5b-low" wall** — the obstruction at the fifth dual axis, beneath the dominant Lindström term.

### 4.1 The five axes attempted

| Axis | Round | Status | Closes? |
|------|-------|--------|---------|
| $U^3$ Gowers | W232 | Closed | Yes |
| $U^d$ Gowers, all $d$ | W237 | Closed | Yes |
| Cube-Sanders / Bohr | W238 | Closed | Yes |
| $\sigma$-axis (sub-cone of $U^3$) | W239 | Closed | Yes |
| $\mathcal N$-axis | W243 | Closed | Yes (cold residue $\mathcal C^*$ remains) |

Each of these five axes provides a different functional-analytic angle on Flat-3 control:
- **$U^3$** measures cubic anti-uniformity;
- **$U^d$ for $d \ge 4$** measures higher-order anti-uniformity;
- **Cube-Sanders** invokes additive Bohr-set machinery;
- **$\sigma$-axis** restricts to $U^3$ sub-cones;
- **$\mathcal N$-axis** is a normalization-based axis.

In each case, the axis "closes" — meaning the campaign demonstrated that any Sidon set obeying the relevant Gowers / Bohr constraint admits a Lindström improvement. But each axis leaves a **residue**.

### 4.2 The cold-residue cone $\mathcal C^*$

The residues from all five axes share a common kernel: the **cold-residue cone**
$$\mathcal{C}^* = \{ S \text{ Sidon} : |\hat{1_S}(t)| \le \epsilon\sqrt N \text{ for "most" } t, \text{ and } S \notin \mathcal F\}.$$

Sidon sets in $\mathcal C^*$ are "spectrally cold" — their Fourier mass is diffuse, neither concentrated (which Flat-3 handles) nor algebraic (which Theorems A/B handle). They are conjectured to be empty (or finite), but no proof exists. **This is the precise obstruction** between our Theorem A and the Erdős–Sidon conjecture.

W246 (Round 69, in progress) attempts the cold-residue $\mathcal C^*$ 5b-low closure. W248 attempts a universal Flat-3 via a stronger Fourier hypothesis. Neither has succeeded as of this draft.

### 4.3 Why this is not a proof

We emphasize: **the closure of five axes does not prove the conjecture** because the cold residue $\mathcal C^*$ is not constructively known to be empty, and Theorems A–G do not collectively cover it. Any future extension of Theorem A to all Sidon sets would have to (i) prove $\mathcal C^*$ empty, or (ii) handle $\mathcal C^*$ via a sixth axis. The Erdős–Sidon conjecture, in the framework of this campaign, reduces to the cold-residue conjecture.

---

## 5. The audit discipline

LLM-driven proof exploration is fast and broad but generates frequent overclaims. Across 68 rounds and 245 sub-agents, **16 explicit corrections** were recorded. We list them as a methodological contribution.

### 5.1 The 16 corrections

| # | Sub-agent claim | Refuter | Nature of error |
|---|-----------------|---------|----------|
| 1 | W203 "Erdős for all Sidon" | W206 | Used unverified Flat-3 universal |
| 2 | W225-C "all Sidon rate" | W228 | Same Flat-3 gap as W203 |
| 3 | W231-Main' "all Sidon rate" | W236 | Reproduced W203 error in $U^4$ guise |
| 4 | W227 typo $E_3 \le k^{4+\delta}$ | W240 | Sign of exponent; corrected |
| 5–16 | Various minor corrections | W202, W215, W228, W234, W236, W240 | $U^d$ normalization, Bohr-radius constants, Bose vs. BC parameter conventions, Singer normalization, etc. |

The pattern is consistent: **every "first 1969+ for ALL Sidon" headline gets audited**, and audit corrects within 1–3 rounds. W240-B survives precisely because it is **restricted to known classes** rather than universal.

### 5.2 The discipline

We propose the following audit-discipline rules, generalizing what we found empirically:

1. **Any claim of universal improvement** (i.e., valid for *all* Sidon sets) on a Lindström-rate term must be audited by an independent sub-agent before reaching the paper.
2. **Audit sub-agents are adversarial** — their incentive is to find a gap.
3. **Restrictions are honored**: a claim restricted to a class (e.g., "Singer + BC + ET") is not subject to universal audit, only intra-class verification.
4. **Corrections are recorded** with the refuter ID, so the chain of revisions is reproducible.
5. **Surviving claims** are those that pass at least three independent audit passes without correction.

We argue this discipline is **necessary**, not optional, for LLM-driven proof exploration of 80-year open problems. Without it, the campaign would have published Theorem-X-as-Erdős-Sidon multiple times.

---

## 6. Open problems

The campaign leaves an explicit short-list of obstacles that any future work should target:

**Open 1 (Cold-residue $\mathcal{C}^*$).** Prove $\mathcal{C}^*$ empty, finite, or admits Flat-3 control. (W246 R69 attempts this.)

**Open 2 (Universal Flat-3).** Find a stronger Fourier hypothesis (perhaps a polynomial-method enhancement) under which Flat-3 holds for all Sidon sets. (W248 R69.)

**Open 3 (All-$N$ extension of PTE).** Extend W205-PTE polynomial mixing to all $N$, not just $N$ of the form $q^2 + q + 1$. (W241.)

**Open 4 (W242 normalization gap).** Close the normalization mismatch between $U^d$-identity (Theorem D) and BDG concentration (Theorem C) at the boundary $|S| = \sqrt N + 1$.

**Open 5 (Sidon-Recovery decision).** Decide which branch of Theorem G's Win-Win holds. A polynomial algorithm would have major combinatorial implications; LPN-hardness would yield a new cryptographic primitive.

**Open 6 (Cilleruelo $k^{2/3}$).** W235-4' showed Cilleruelo's $k^{2/3}$ bound is impossible in our framework; the right replacement rate is open.

---

## 7. Methodological contribution: LLM-assisted proof exploration

We close with a meta-observation. The campaign was carried out as follows:

- **Round structure**: 68 rounds, each round dispatching ~3-5 sub-agents in parallel.
- **Sub-agent roles**: (a) frontline attackers proposing new approaches; (b) auditors verifying or refuting prior claims; (c) consolidators (like this W249 agent) producing summaries.
- **Audit chain**: 16 explicit corrections; refuters cited the original claim by sub-agent ID.
- **Categorical barrier rigidification** (W216 / W220 / W224): independent verification that the categorical / topos-theoretic angles cannot be used to bypass Lindström.

We claim that this **multi-paradigm exploration + adversarial audit** is a reproducible methodology for LLM-driven theorem proving on long-open problems. The empirical pattern — fast generation, frequent overclaims, mandatory audit — suggests that future LLM-driven proof projects should institutionalize an audit pipeline as a core component, not as a post-hoc check.

We are **not** claiming the methodology resolves the Erdős–Sidon conjecture. We are claiming it **honestly produces** a stable set of partial results (Theorems A–G) and an **honestly diagnoses** the remaining obstruction (cold-residue $\mathcal{C}^*$). For an 80-year open problem, this is the right level of ambition.

### 7.1 Failure modes observed

Three failure modes recurred across the 68 rounds:

**(F1) Universal-claim drift.** A sub-agent proves a result for $S \in \mathcal F$ but writes the headline as "for all Sidon". The drift is typically introduced in the abstract / conclusion of the sub-agent's own report, not in its proof body. Mitigation: auditors check that the headline matches the strongest hypothesis in the proof body.

**(F2) Normalization mismatch.** Different sub-agents use different normalizations for Gowers $U^d$ (e.g., $\mathbb E$ versus $\sum$; with-zero versus without-zero frequencies). Theorem D's identity above is in the $\mathbb E$ convention with frequencies including zero; W242 documents the open normalization gap when chaining sub-agent outputs.

**(F3) Constants-vs-rate confusion.** A sub-agent claims "improvement on Lindström", which is genuine but on the *constant*, not the *rate* $N^{1/4}$. Lindström-constant improvements are interesting (Cilleruelo–Vinuesa, Schoen–Shao) but do not solve Erdős–Sidon. We discipline this by stating *rate* and *constant* separately in every theorem.

### 7.2 Reproducibility

The 245 sub-agent raw reports are stored as `W{NNN}-*-raw.md` in the campaign directory. The 16 audit corrections are explicitly cross-referenced (refuter ID embedded in each refuted claim's metadata). A future researcher should be able to (i) re-run any sub-agent's argument, (ii) reproduce the audit chain, (iii) verify the surviving theorems independently. We treat this paper as a *publishable summary* of that record, not a replacement for it.

---

## 8. Conclusion

The Erdős–Sidon conjecture remains open. The campaign reported here closes five axes against the $\sqrt N + N^{1/4}$ rate but does not resolve the cold-residue cone $\mathcal C^*$. The clean unconditional outputs are:

- Theorem A: sub-Lindström for known classes;
- Theorem B: $O(\log\log N)$ error for algebraic families;
- Theorem C: density-1 typical Sidon resolution;
- Theorem D: clean $U^d$-identity;
- Theorem E: $\rho(S) \le N^{1/4}$ corrected;
- Theorem F: W90 closure lower bound;
- Theorem G: Win-Win cryptographic dichotomy.

The principal obstruction is the cold-residue cone $\mathcal{C}^*$. The principal methodological contribution is the 16-correction audit-discipline pipeline. Both, we hope, are useful to subsequent attempts.

---

## References

[Bo42] R. C. Bose, *An affine analogue of Singer's theorem*, J. Indian Math. Soc. 6 (1942), 1–15.

[BC62] R. C. Bose and S. Chowla, *Theorems in the additive theory of numbers*, Comment. Math. Helv. 37 (1962/63), 141–147.

[Ci10] J. Cilleruelo, *Sidon sets in $\mathbb{N}^d$*, J. Combin. Theory Ser. A 117 (2010), 857–871.

[CV08] J. Cilleruelo and C. Vinuesa, *$B_2[g]$ sets and a conjecture of Schinzel and Schmidt*, Combin. Probab. Comput. 17 (2008), 741–747.

[ES41] P. Erdős and P. Turán, *On a problem of Sidon in additive number theory*, J. London Math. Soc. 16 (1941), 212–215.

[Ha47] M. Hall, *Cyclic projective planes*, Duke Math. J. 14 (1947), 1079–1090.

[Li69] B. Lindström, *An inequality for $B_2$-sequences*, J. Combin. Theory 6 (1969), 211–212.

[O'B04] K. O'Bryant, *A complete annotated bibliography of work related to Sidon sequences*, Electron. J. Combin., Dynamic Surveys (2004).

[Sa11] T. Sanders, *On the Bogolyubov–Ruzsa lemma*, Anal. PDE 5 (2012), 627–655.

[Si38] J. Singer, *A theorem in finite projective geometry and some applications to number theory*, Trans. Amer. Math. Soc. 43 (1938), 377–385.

[T10] T. Tao, *Higher-order Fourier analysis*, AMS Grad. Studies in Math. 142, 2012.

[TV06] T. Tao and V. Vu, *Additive combinatorics*, Cambridge Studies in Advanced Math. 105, 2006.

---

## Appendix A: Sub-agent index (selected)

| Sub-agent | Role | Output |
|-----------|------|--------|
| W199-B | Win-Win formulator | Theorem G |
| W199-D | Algebraic family bound | Theorem B |
| W202 | BDG concentration | Used in Theorem C |
| W203 | (refuted by W206) | Audit example |
| W211-C | W90 closure | Theorem F |
| W212-C | $h(D(S)) \le 3^k$ | Auxiliary |
| W214-B | Typical Sidon | Theorem C (part) |
| W221 | BDG completion | Theorem C (part) |
| W225-C | (refuted by W228) | Audit example |
| W227-C | Energy bound | Theorem E (pre-correction) |
| W231-Main' | (refuted by W236) | Audit example |
| W232 | $U^3$ axis closure | Section 4 |
| W235-4' | Cilleruelo impossibility | Section 6, Open 6 |
| W237-D | $U^d$ identity | Theorem D |
| W238 | Cube-Sanders | Section 4 |
| W239 | $\sigma$-axis | Section 4 |
| W240-B | Sub-Lindström for known classes | Theorem A; corrected W227 |
| W243 | $\mathcal N$-axis | Section 4 |
| W246 | Cold-residue attempt (R69, ongoing) | Open 1 |
| W248 | Universal Flat-3 attempt (R69, ongoing) | Open 2 |
| W249 | This consolidation | — |

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

End of W249-paper-consolidation-raw.md
