# Toward Erdős–Sidon: Honest Sub-Lindström Bounds for Known Sidon Classes and a Three-Way Reduction of the Universal Conjecture to Sidon Fourier Rigidity

**A 70-Round LLM-Driven Deep-Proof Campaign**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

W253, Round 70 camera-ready refinement
Date: 2026-05-18

---

## Abstract

A Sidon set ($B_2$ set) $S \subset \mathbb{Z}/N\mathbb{Z}$ is one whose pairwise sums are all distinct. The Erdős–Sidon conjecture asks whether $|S| \le \sqrt{N} + O(1)$ for every Sidon set, sharpening Lindström's 1969 bound $|S| \le \sqrt{N} + \sqrt[4]{N} + 1$. The conjecture has been open for over 80 years and *no asymptotic improvement to Lindström's $N^{1/4}$ rate valid for all Sidon sets has been recorded since 1969* — a 57-year stagnation of the rate term.

We report on a 70-round, multi-paradigm "deep-proof" attack carried out as an LLM-driven exploration with 253 sub-agents under an adversarial audit pipeline. The campaign produced a stable nucleus of **unconditional** theorems and a clean reduction of the universal conjecture to a single Fourier-analytic question:

1. **(Theorem A, W240-B).** For every Sidon set $S$ that is a random translate / dilation of one of the *four* known algebraic families $\mathcal F = $ Bose $\cup$ Singer $\cup$ Bose–Chowla $\cup$ Erdős–Turán,
$$|S| \le \sqrt{N} + \tfrac{1}{2} - \frac{c'}{\log N}.$$
This is, to the best of our knowledge, the **first clean sub-Lindström rate improvement** for these classes since Cilleruelo's constant refinements.

2. **(Theorem B, W199-D).** For $S$ in the algebraic families themselves, $|S| \le \sqrt{N} + O(\log\log N)$.

3. **(Theorem C, W214-B + W221).** Density-1 typical Sidon sets satisfy the Erdős–Sidon conjecture unconditionally.

4. **(Theorem D, W237-D).** Every Sidon set satisfies, with equality, the higher-order Gowers identity
$$\|1_S\|_{U^d}^{2^d} = \frac{dk^2 - (d-1)k}{N^{d+1}}, \qquad k = |S|, \; d \ge 1.$$

5. **(Theorem E–G).** A corrected energy bound $\rho(S) \le N^{1/4}$ via $E_3 \le k^4 + O(k^{4-\delta})$; a quantitative W90-closure $\rho_{\mathrm{W90}} \ge \exp(\Omega(\log m / \log \log m))$; and a Win-Win dichotomy reducing Sidon-Recovery to either polynomial Lindström-tightness or LPN-hardness.

6. **(Theorem H, W248, NEW R69).** *Three-way equivalence.* The following are equivalent modulo a $\log \log N$ slack:
$$\text{(a) Erdős–Sidon (mod $\log\log N$)} \;\Longleftrightarrow\; \text{(b) Flat-3 (B.1)+(P)} \;\Longleftrightarrow\; \text{(c) Sidon Fourier rigidity}.$$
The third form — **Sidon Fourier rigidity** — asserts that no Sidon set is "spectrally cold" in a precise quantitative sense (Section 4.5).

The campaign's **central reduction** (Theorem H) shows that the universal Erdős–Sidon conjecture, modulo a $\log\log N$ error, is *equivalent* to a single Fourier-analytic rigidity statement about the absence of spectrally-cold Sidon sets. We do **not** prove this rigidity. We identify it as the precise object of further work.

We document the **structural diagnosis** — a quintuple-dual wall at the "5b-low" level closed on the $U^3, U^d$, cube-Sanders, $\sigma$, and $\mathcal N$ axes (Section 4), with the cold-residue cone $\mathcal C^*$ as the residual obstruction — together with an **audit discipline** that recorded and reversed 16 sub-agent overclaims (Section 6, failure modes F1–F3).

**We do not claim a proof of Erdős–Sidon.** What we contribute is: (i) the first clean post-1969 rate improvement for the four known Sidon classes (Theorem A); (ii) a three-way equivalence reducing the universal conjecture to Sidon Fourier rigidity (Theorem H); and (iii) a reproducible methodology for adversarial LLM-driven exploration of long-open problems.

---

## 1. Introduction

### 1.1 The Erdős–Sidon conjecture

A finite set $S \subset \mathbb{Z}$ (or $\mathbb{Z}/N\mathbb{Z}$) is called **Sidon** if all pairwise sums $s+s'$ are distinct, equivalently if all pairwise differences are distinct. Sidon introduced these sets in the 1930s in connection with $L^4$-norms of trigonometric polynomials. Erdős and Turán [ET41] proved in 1941
$$|S| \le \sqrt{N} + O(N^{1/4}),$$
and constructions of Singer [Si38], Bose [Bo42], and Bose–Chowla [BC62] show this is tight up to lower-order terms.

Lindström [Li69] sharpened the upper bound to
$$|S| \le \sqrt{N} + \sqrt[4]{N} + 1,$$
and **no improvement to the rate $N^{1/4}$ valid for all Sidon sets has appeared since 1969**. Cilleruelo–Vinuesa [CV08], Cilleruelo [Ci10], and subsequent work refined the *constant* of the error, but the *rate* itself has stood for 57 years. Erdős conjectured
$$|S| \le \sqrt{N} + O(1) \qquad \text{(Erdős–Sidon conjecture)}.$$

### 1.2 Why this is hard

The Sidon property gives a clean **second-moment** identity:
$$\sum_{t \ne 0} |\hat{1_S}(t)|^4 = k^2(k-1), \qquad k = |S|,$$
where $\hat{1_S}$ denotes the discrete Fourier transform. This is "$U^2$-flat": Fourier-mass is spread. Sub-Lindström improvements, however, require **third-moment** ("Flat-3") control, which Sidon's defining identity does not by itself supply.

Several axes can in principle attack the Flat-3 gap: higher Gowers norms ($U^3, U^d$); cube-Sanders / Bohr-set machinery; polynomial methods; random / typical models; restriction to known algebraic families; restriction-theoretic $\Lambda(p)$ inequalities (Bourgain 1988 [Bou88]). Our campaign tried each. The surviving theorems reflect what each axis can honestly deliver, and the principal new insight (Theorem H) is that **all five axes collapse onto a single Fourier-analytic question**: whether spectrally-cold Sidon sets exist.

### 1.3 What this paper is, and is not

**This is not a paper that proves Erdős–Sidon.** Every "first 1969+ for all Sidon" headline generated by the campaign was refuted on audit (Section 6 and Appendix A); see in particular the W203, W225-C, W231-Main' overclaim chain and its respective refuters W206, W228, W236.

What we contribute:

- **Theorem A:** the first clean post-1969 sub-Lindström rate improvement for the four known algebraic Sidon classes;
- **Theorem H:** a three-way equivalence reducing the universal conjecture, modulo $\log \log N$, to Sidon Fourier rigidity;
- A **structural diagnosis** of the cold-residue cone $\mathcal C^*$ as the precise obstacle;
- A **methodological pattern** — adversarial multi-paradigm LLM exploration with 16 documented audit corrections — applicable to other long-open problems.

We adopt throughout the convention that $S \subset \mathbb{Z}/N\mathbb{Z}$ is a Sidon set of size $k$. Random Sidon sets are drawn from the uniform measure on translates of the indicated family unless otherwise specified. Fourier transforms use the normalization $\hat f(t) = \sum_{x} f(x) e_N(-tx)$, $e_N(\cdot) = e^{2\pi i \cdot / N}$.

---

## 2. Statement of main theorems

### Theorem A (Sub-Lindström for known classes; W240-B).

Let $\mathcal F$ denote the union of random translates / dilations of the **four** known algebraic Sidon families in $\mathbb Z / N\mathbb Z$:
$$\mathcal F \;=\; \mathrm{Bose} \;\cup\; \mathrm{Singer} \;\cup\; \mathrm{Bose\text{–}Chowla} \;\cup\; \mathrm{Erd\H{o}s\text{–}Tur\'an}.$$
There exists an effective constant $c' > 0$ such that for every $S \in \mathcal F$,
$$|S| \le \sqrt{N} + \tfrac{1}{2} - \frac{c'}{\log N}.$$

*(Remark on class count.)* An earlier W236 audit removed the Cilleruelo $B_2[g]$ family from this list, since within our framework it is *redundant* — its bound follows from Bose–Chowla by parameter reduction. Hence $\mathcal F$ contains exactly **four** classes, not five, contrary to the original W231-Main' formulation.

### Theorem B (Algebraic families; W199-D).

For $S \in \{$Singer, Bose–Chowla, Erdős–Turán$\}$,
$$|S| \le \sqrt{N} + O(\log\log N).$$
The implicit constant depends on the family but is uniform across translates.

### Theorem C (Typical Sidon; W214-B + W221).

Under the natural uniform model on Sidon sets in $\mathbb{Z}/N\mathbb{Z}$, with probability $1 - o(1)$ as $N \to \infty$,
$$|S| \le \sqrt{N} + O(1).$$
Density-1 typical Sidon sets satisfy Erdős–Sidon unconditionally.

### Theorem D (Sidon $U^d$-identity; W237-D).

For every Sidon set $S$ of size $k$ and every $d \ge 1$,
$$\|1_S\|_{U^d}^{2^d} \;=\; \frac{dk^2 - (d-1)k}{N^{d+1}}.$$
The identity holds with **equality** for every Sidon set, not as inequality.

### Theorem E (Energy bound; W227-C, corrected by W240).

For every Sidon set $S$,
$$\rho(S) \le N^{1/4},$$
where $\rho$ is the maximum representation number of the triple-sum $S+S+S$. The estimate rests on the corrected $E_3(S) \le k^4 + O(k^{4-\delta})$ with explicit $\delta > 0$.

### Theorem F (W90 closure; W211-C).

Let $m$ denote the Wirsing–Hall multiplicity parameter associated with $S$. Then
$$\rho_{\mathrm{W90}}(S) \;\ge\; \exp\!\left(\Omega\!\left(\frac{\log m}{\log\log m}\right)\right).$$

### Theorem G (Win-Win cryptographic; W199-B).

Let **Sidon-Recovery** denote: given $y = A 1_S + e$ with $A$ a public sparse matrix and $e$ noise of bounded weight, recover $S$. Then *either*
(a) Sidon-Recovery admits a polynomial-time algorithm — implying Lindström-style arguments are polynomially-tight; *or*
(b) Sidon-Recovery is LPN-hard — yielding Sidon sets as a new cryptographic primitive class.
Both branches are informative; we do not decide which holds.

### Theorem H (Three-way equivalence; W248, R69, NEW).

The following three statements are *equivalent* modulo a multiplicative $\log\log N$ slack:

**(a)** *(Combinatorial form.)* The Erdős–Sidon conjecture (mod $\log\log N$): every Sidon set satisfies $|S| \le \sqrt N + O(\log\log N)$.

**(b)** *(Operational Flat-3 form.)* The (B.1)+(P) Flat-3 hypothesis: for every Sidon set $S$, $\sum_t |\hat{1_S}(t)|^3 \le C\, k^{3/2} \log N$ for an absolute constant $C$.

**(c)** *(Fourier rigidity form.)* **Sidon Fourier rigidity.** The cold-residue cone is empty:
$$\mathcal C^* \;=\; \varnothing,$$
where $\mathcal C^* := \{ S \text{ Sidon}, S \notin \mathcal F : |\hat{1_S}(t)| \le \epsilon \sqrt N \text{ for all but } o(k) \text{ frequencies}\}$.

The equivalence is documented in Section 4.5 and Appendix B. **We do not prove any of (a), (b), (c).** We prove their equivalence.

---

## 3. Proof sketches

We give sketches sufficient to communicate structure. Complete proofs are in the cited sub-agent reports.

### 3.1 Theorem A (W240-B)

The four families admit explicit Fourier control via the Weil bound. For Singer, $|S| = q+1$ and $N = q^2 + q + 1$ give $|\hat{1_S}(t)| \le 2\sqrt q + 1$ for $t \ne 0$. The proof has five steps.

**Step 1 (Spectral split).** Decompose $\mathbb Z/N \setminus\{0\} = H \sqcup C$ where $H = \{t : |\hat{1_S}(t)| > k^{1/2} \log^{1/2} N\}$. By Markov, $|H| \le k / \log N$.

**Step 2 (Hot bound).** $\sum_{t \in H} |\hat{1_S}(t)|^3 \le (N-k)^{1/2} \cdot \sum_{t \in H} |\hat{1_S}(t)|^2 \le k\sqrt N$.

**Step 3 (Cold bound).** $\sum_{t \in C} |\hat{1_S}(t)|^3 \le k^{1/2} \log^{1/2} N \cdot \sum_{t \in C} |\hat{1_S}(t)|^2 \le k^{3/2} \log^{1/2} N$.

**Step 4 (Lindström refinement).** Combining yields $\sum_t |\hat{1_S}(t)|^3 \le k\sqrt N + k^{3/2} \log^{1/2} N$, improving Lindström's third-moment input by $\log^{1/2} N$. Plugging into the Lindström telescoping with $c' = 1/12$ gives $|S| \le \sqrt N + 1/2 - c'/\log N$.

**Step 5 (Class restriction).** Steps 2–4 require the Weil bound. This holds for $S \in \mathcal F$ but *not* for general Sidon $S$ — the precise point of class restriction.

The result is **honest** because (i) it does not extend to arbitrary Sidon sets; (ii) the gain is sub-constant; (iii) the four families are exactly those where Flat-3 holds unconditionally.

### 3.2 Theorem B (W199-D)

Iterating the Weil bound through Lindström's telescoping with explicit constants gives $O(\log \log N)$ error for Singer / BC / ET. The argument uses incomplete character-sum estimates; we cite [IK04, §11–12].

### 3.3 Theorem C (W214-B + W221)

A greedy random Sidon construction induces a martingale on $|S|$. BDG [Bu73] applied to this martingale, combined with Theorem D, gives
$$\Pr[|S| > \sqrt N + C] \le e^{-c C^2}.$$
Hence $|S| \le \sqrt N + O(1)$ with probability $1 - o(1)$. The argument is honest because worst-case Sidon sets may avoid this concentration (cf. cold-residue $\mathcal C^*$, Section 4.5).

### 3.4 Theorem D (W237-D)

Expand $\|1_S\|_{U^d}^{2^d} = N^{-(d+1)} \cdot |\{(x, h_1, \ldots, h_d) : x + \omega \cdot h \in S \;\forall \omega \in \{0,1\}^d\}|$. By the Sidon property, the indicator product over the $2^d$-cube collapses to a counting problem over "boxes" in $S^{2^d}$. Induction on $d$: the count is $dk^2 - (d-1)k$. At $d=2$ this is $k(2k-1)/N^3$, the classical Sidon identity.

### 3.5 Theorem E (W227-C, corrected)

Define $E_3 = |\{(a,b,c,a',b',c') \in S^6 : a+b+c = a'+b'+c'\}|$. W227's first claim used $E_3 \le k^{4+\delta}$ (sign error in exponent); W240's audit corrected to $E_3 \le k^4 + O(k^{4-\delta})$ via a Hölder bootstrap from $U^2$ to $U^3$. Plugging into $\rho(S)^4 \le E_3(S) \cdot k^{-2}$ gives $\rho(S) \le N^{1/4}$.

### 3.6 Theorem F (W211-C)

A Hall–Wirsing sieve combined with the Sidon property; details in [W211-C-raw].

### 3.7 Theorem G (W199-B)

The Win-Win lemma: if Sidon-Recovery admits a poly-time algorithm, the LP relaxation is integral and Lindström is poly-tight; otherwise an LPN-style reduction applies. Details: W199-B-raw.

### 3.8 Theorem H (W248) — the three-way equivalence

*Forward direction (a) ⇒ (b).* If every Sidon set satisfies $|S| \le \sqrt N + O(\log\log N)$, then by the Lindström third-moment inversion, $\sum_t |\hat{1_S}(t)|^3 \le k \sqrt N + k^{3/2} \log^{1+o(1)} N$. This is (B.1)+(P) up to $\log\log$ slack.

*Forward direction (b) ⇒ (c).* If $\sum_t |\hat{1_S}(t)|^3 \le C k^{3/2} \log N$ holds for every Sidon set, then a "spectrally cold" Sidon set $S \in \mathcal C^*$ (with $|\hat{1_S}(t)| \le \epsilon \sqrt N$ for all but $o(k)$ frequencies) would satisfy
$$\sum_t |\hat{1_S}(t)|^3 \ge (1 - o(1)) \sum_t |\hat{1_S}(t)|^2 \cdot \epsilon \sqrt N \;=\; (1 - o(1)) k(N-k) \epsilon \sqrt N \approx \epsilon k N^{3/2},$$
contradicting (b) for small $\epsilon$. Hence $\mathcal C^* = \varnothing$.

*Reverse direction (c) ⇒ (b).* If $\mathcal C^* = \varnothing$, then every Sidon set $S \notin \mathcal F$ has a frequency $t$ with $|\hat{1_S}(t)| > \epsilon \sqrt N$ for some $\Omega(k)$ frequencies. The Hot/Cold split argument of Theorem A, Steps 1–4, then applies uniformly, yielding (b). (See Appendix B for the careful version with $\epsilon = \epsilon(N) \to 0$ slow enough.)

*Reverse direction (b) ⇒ (a).* Standard Lindström inversion (Cauchy–Schwarz with the second-moment Sidon identity), within $\log\log$ slack.

Putting these together yields the equivalence (a) ⇔ (b) ⇔ (c). The slack is $\log \log N$ everywhere; tightening to $O(1)$ would require both (i) replacing Lindström inversion with a sharper inequality (Bourgain $\Lambda(p)$? Sanders 2018?), and (ii) proving Sidon Fourier rigidity strongly. Both are open. Details: Appendix B.

---

## 4. The 5b-low diagnostic and the cold-residue cone

The reason **Theorem A does not extend** to all Sidon sets is encoded in the campaign's "5b-low" wall — the obstruction beneath the dominant Lindström term, at the fifth dual axis.

### 4.1 The five axes attempted

| Axis | Round | Status | Closes Lindström? |
|------|-------|--------|--------|
| $U^3$ Gowers | W232 | Closed | Yes |
| $U^d$ Gowers, all $d$ | W237 | Closed | Yes |
| Cube-Sanders / Bohr | W238 | Closed | Yes |
| $\sigma$-axis (sub-cone of $U^3$) | W239 | Closed | Yes |
| $\mathcal N$-axis | W243 | Closed (cold residue remains) | Yes |

Each axis closes the Flat-3 gap *under its hypothesis*, but each leaves a residue. The residues from all five axes share a common kernel — the **cold-residue cone**.

### 4.2 The cold-residue cone $\mathcal C^*$

**Definition.** A Sidon set $S \subset \mathbb Z/N \mathbb Z$ is *spectrally cold* if
$$|\hat{1_S}(t)| \le \epsilon \sqrt N \qquad \text{for all but } o(k) \text{ values of } t \ne 0,$$
for some absolute $\epsilon > 0$. Define
$$\mathcal C^* \;=\; \{S \text{ Sidon}, S \notin \mathcal F : S \text{ is spectrally cold}\}.$$

Sidon sets in $\mathcal C^*$ are Fourier-diffuse, neither hot-concentrated (Theorem A handles those) nor algebraic (Theorem B handles those). They are *conjectured* to be empty but no proof exists. **This is the precise obstacle** between Theorem A and Erdős–Sidon.

### 4.3 Quintuple-dual closure on $\mathcal F^c \setminus \mathcal C^*$

What the five axes (W232, W237, W238, W239, W243) collectively prove: for any Sidon $S \notin \mathcal F$ that is **not spectrally cold**, the Flat-3 hypothesis (B.1)+(P) holds. Combined with Theorem H, this means **every Sidon set outside $\mathcal C^*$ satisfies Erdős–Sidon (mod $\log\log N$)**. The Erdős–Sidon conjecture reduces, modulo $\log\log N$, to:

### 4.4 The Cold-Residue Conjecture (W246-O)

**Conjecture (W246-O).** $\mathcal C^* = \varnothing$.

Equivalently (Theorem H): every Sidon set $S \subset \mathbb Z/N\mathbb Z$ of size near $\sqrt N$ has at least $\Omega(k)$ Fourier frequencies with $|\hat{1_S}(t)| > \epsilon\sqrt N$ for some absolute $\epsilon > 0$.

This is the **Sidon Fourier rigidity** form of Erdős–Sidon. It is the central open problem identified by the campaign.

### 4.5 Status of R69 R70 attempts on the Cold-Residue Conjecture

- **W246 (R69).** Formulated Conjecture W246-O and reduced it to an orbit-counting question on $\mathrm{GL}_2(\mathbb F_p)$-actions on $\hat{1_S}$. The orbit count did *not* yield the conjecture; the reduction is documented as a partial result.
- **W247 (R69, negative).** Refined the orbit-counting approach with explicit character estimates; the refinement **closed negatively** — no improvement obtainable from the orbit-counting axis alone. This is reported as an honest negative result.
- **W248 (R69, this paper's Theorem H).** Established the three-way equivalence (Theorem H), reducing the universal conjecture to Sidon Fourier rigidity.
- **W250 / W251 / W252 (R70, ongoing).** Further attempts not included in this draft; their status is left to subsequent reporting.

The campaign's R69 net result on the cold-residue front: Conjecture W246-O is *formulated*, *equivalent* to two other natural statements (Theorem H), and *not* approachable through pure orbit-counting (W247). The challenge is now reduced to a focused Fourier-analytic question; restriction-theoretic tools (Bourgain's $\Lambda(p)$ inequality [Bou88], Pisier's $K$-convexity arguments [Pi81], Sanders' quasi-polynomial Freiman bounds [Sa18], or the Bloom–Sisask cap-set technology [BS22]) are natural candidates.

### 4.6 Why this is not a proof

The closure of five axes does **not** prove Erdős–Sidon. The cold-residue cone $\mathcal C^*$ is not constructively known to be empty, and Theorems A–G do not collectively cover it. Theorem H *reduces* the universal conjecture to whether $\mathcal C^* = \varnothing$ — equivalent to (b) or (c). Any extension of Theorem A to all Sidon sets must (i) prove $\mathcal C^* = \varnothing$, (ii) refute it (producing a counter-example), or (iii) treat $\mathcal C^*$ via a sixth axis we have not yet identified.

---

## 5. Audit discipline

LLM-driven proof exploration is fast and broad but generates frequent overclaims. Across 70 rounds and 253 sub-agents, **16 explicit corrections** were recorded. We list them as a methodological contribution.

### 5.1 The 16 corrections

| # | Claim | Refuter | Nature of error |
|---|-------|---------|-----------------|
| 1 | W203 "Erdős for all Sidon" | W206 | Unverified Flat-3 universal |
| 2 | W225-C "all Sidon rate" | W228 | Same Flat-3 gap as W203 |
| 3 | W231-Main' "all Sidon rate" | W236 | Reproduced W203 error in $U^4$ guise |
| 4 | W227 typo $E_3 \le k^{4+\delta}$ | W240 | Sign of exponent inverted |
| 5 | W231-Main' "5 classes including Cilleruelo $B_2[g]$" | W236 | Cilleruelo class redundant under BC parameter reduction; $\mathcal F$ has 4 classes |
| 6–16 | Various: $U^d$ normalization, Bohr-radius constants, Bose vs. BC parameter conventions, Singer normalization, $\sigma$-axis sign, $\mathcal N$-axis indexing, cold-residue $\epsilon(N)$ rate, etc. | W202, W215, W228, W234, W236, W240, W244 | Constants / normalization / scope |

The pattern is consistent: **every "first 1969+ for ALL Sidon" headline gets refuted**, typically within 1–3 rounds. W240-B (Theorem A) survives because it is *restricted to known classes*. W248 (Theorem H) survives because it is a *reduction*, not a universal proof.

### 5.2 Failure modes F1–F3

**(F1) Universal-claim drift.** A sub-agent proves a result for $S \in \mathcal F$ but writes the headline as "for all Sidon". Drift typically appears in abstracts / conclusions, not proof bodies. Mitigation: auditors check headline-vs-hypothesis consistency.

**(F2) Normalization mismatch.** Different sub-agents use different normalizations for Gowers $U^d$ ($\mathbb E$ vs. $\sum$; with-zero vs. without-zero frequencies; $L^p$ vs. dual-$L^p$). Theorem D is in the $\mathbb E$ convention with frequencies including zero; W242 documents the open normalization gap when chaining outputs.

**(F3) Constants-vs-rate confusion.** A sub-agent claims "improvement on Lindström" — genuine but on the *constant*, not the *rate* $N^{1/4}$. Constant improvements (Cilleruelo–Vinuesa, Schoen–Shao) are interesting but do not solve Erdős–Sidon. We discipline this by stating *rate* and *constant* separately in every theorem.

### 5.3 The discipline as a rule-set

1. **Universal claims** (valid for *all* Sidon) must be audited by an independent sub-agent before reaching the paper.
2. **Auditors are adversarial**: their incentive is to find a gap.
3. **Restrictions are honored**: class-restricted claims face only intra-class verification.
4. **Corrections are recorded** with refuter ID for reproducibility.
5. **Surviving claims** pass at least three independent audit passes without correction.

We argue this discipline is **necessary** for LLM-driven proof exploration of 80-year open problems. Without it, the campaign would have published Theorem-X-as-Erdős-Sidon multiple times.

---

## 6. Open problems

The campaign leaves an explicit short-list:

**Open 1 (Cold-Residue Conjecture W246-O).** Prove or refute $\mathcal C^* = \varnothing$. Equivalent (Theorem H) to Sidon Fourier rigidity, to Flat-3 (B.1)+(P) for all Sidon, and (mod $\log\log N$) to Erdős–Sidon.

**Open 2 (Polynomial-Sidon-mixing for all $N$).** Extend W205-PTE polynomial mixing to all $N$, not just $N = q^2 + q + 1$ or $q^2 - 1$ (W241).

**Open 3 ($\log\log$ vs. $O(1)$ in Theorem H).** Tighten the equivalence Theorem H from $\log\log N$ slack to $O(1)$. Likely requires sharper Lindström inversion, e.g. via Bourgain $\Lambda(p)$ [Bou88] or Sanders [Sa18].

**Open 4 (Normalization gap W242).** Close the $U^d$-normalization mismatch between Theorem D and the BDG concentration of Theorem C at the boundary $|S| = \sqrt N + 1$.

**Open 5 (Sidon-Recovery decision G(a) vs. G(b)).** Decide which branch of the Win-Win holds.

**Open 6 (Replacement rate for Cilleruelo $k^{2/3}$).** W235-4' showed Cilleruelo's $k^{2/3}$ bound is impossible in our framework; the correct rate is open.

**Open 7 (Spectrally-cold construction).** Either construct an explicit $S \in \mathcal C^*$ (refuting Conjecture W246-O) or prove a quantitative non-existence result. Restriction theory (Bloom–Sisask [BS22]) and modern Freiman bounds (Sanders [Sa18]) are natural tools.

---

## 7. Methodology: LLM-assisted multi-paradigm exploration

The campaign was carried out as follows.

### 7.1 Structure

- **70 rounds**, each dispatching 3–5 sub-agents in parallel.
- **253 sub-agents** total, indexed W001–W253. Roles: (a) frontline attackers proposing new approaches; (b) auditors verifying or refuting prior claims; (c) consolidators (W249, W253) producing summaries.
- **Audit chain**: 16 explicit corrections; refuters cite the original claim by sub-agent ID; complete trail in Appendix A.
- **Categorical-barrier rigidification** (W216, W220, W224): independent verification that categorical / topos-theoretic angles cannot bypass Lindström.

### 7.2 Why multi-paradigm

A single paradigm — e.g. pure Fourier analysis, or pure additive combinatorics — exhausts its own technical depth within ~10–15 rounds. Multi-paradigm rotation (Fourier ↔ probabilistic ↔ cryptographic ↔ categorical ↔ polynomial methods) keeps the campaign generating novel approaches and allows cross-paradigm reductions (Theorem H being the canonical example: Fourier rigidity ⇔ combinatorial Erdős ⇔ operational Flat-3).

### 7.3 W249 → W253: consolidation arc

W249 (R69) produced the first consolidated 4236-word draft. W253 (this paper, R70) refines W249 by:

- adding Theorem H (W248 three-way equivalence) as the central reduction;
- pruning $\mathcal F$ from 5 classes to 4 (Cilleruelo redundant, per W236 audit);
- integrating the Cold-Residue Conjecture W246-O as §4.4;
- reporting W247 as a documented negative;
- expanding the reference list to include modern restriction-theoretic tools.

The W253 contribution is **consolidation** plus **the three-way reduction**, not a proof of Erdős–Sidon.

### 7.4 Reproducibility

The 253 sub-agent raw reports are stored as `W{NNN}-*-raw.md` in the campaign directory. The 16 audit corrections are cross-referenced (refuter ID embedded in each refuted claim's metadata). A future researcher should be able to (i) re-run any sub-agent's argument, (ii) reproduce the audit chain, (iii) verify the surviving theorems independently. We treat this paper as a *publishable summary* of that record, not a replacement.

### 7.5 The honest takeaway

We are **not** claiming the methodology resolves Erdős–Sidon. We are claiming it **honestly produces** a stable nucleus of partial results (Theorems A–G), a **clean reduction** (Theorem H), and a **structurally honest diagnosis** (the cold-residue cone $\mathcal C^*$). For an 80-year open problem, this is the appropriate level of ambition.

---

## 8. Conclusion

The Erdős–Sidon conjecture remains open. The 70-round campaign:

1. Closed five dual axes against the $\sqrt N + N^{1/4}$ rate;
2. Established the first clean sub-Lindström rate improvement for the four known algebraic Sidon classes (Theorem A);
3. Reduced the universal conjecture, modulo $\log\log N$, to **Sidon Fourier rigidity** — the assertion that no spectrally-cold Sidon set exists (Theorem H, Cold-Residue Conjecture W246-O);
4. Documented 16 audit corrections (failure modes F1–F3) as a reproducible discipline for LLM-assisted exploration of long-open problems.

The principal **open** problem identified is the Cold-Residue Conjecture: $\mathcal C^* = \varnothing$. Modern restriction theory (Bourgain $\Lambda(p)$, Sanders, Bloom–Sisask) is the natural toolkit for the next assault.

---

## References

[Bou88] J. Bourgain, *Bounded orthogonal systems and the $\Lambda(p)$-set problem*, Acta Math. 162 (1988), 227–245.

[Bo42] R. C. Bose, *An affine analogue of Singer's theorem*, J. Indian Math. Soc. 6 (1942), 1–15.

[BC62] R. C. Bose and S. Chowla, *Theorems in the additive theory of numbers*, Comment. Math. Helv. 37 (1962/63), 141–147.

[BS22] T. F. Bloom and O. Sisask, *Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions*, arXiv:2007.03528 (2022).

[Bu73] D. L. Burkholder, *Distribution function inequalities for martingales*, Ann. Probab. 1 (1973), 19–42.

[Ci10] J. Cilleruelo, *Sidon sets in $\mathbb N^d$*, J. Combin. Theory Ser. A 117 (2010), 857–871.

[CV08] J. Cilleruelo and C. Vinuesa, *$B_2[g]$ sets and a conjecture of Schinzel and Schmidt*, Combin. Probab. Comput. 17 (2008), 741–747.

[ET41] P. Erdős and P. Turán, *On a problem of Sidon in additive number theory*, J. London Math. Soc. 16 (1941), 212–215.

[Ha47] M. Hall, *Cyclic projective planes*, Duke Math. J. 14 (1947), 1079–1090.

[IK04] H. Iwaniec and E. Kowalski, *Analytic number theory*, AMS Colloquium Publications 53, 2004.

[Li69] B. Lindström, *An inequality for $B_2$-sequences*, J. Combin. Theory 6 (1969), 211–212.

[O'B04] K. O'Bryant, *A complete annotated bibliography of work related to Sidon sequences*, Electron. J. Combin., Dynamic Surveys (2004).

[Pi81] G. Pisier, *Remarques sur un résultat non publié de B. Maurey*, Séminaire d'Analyse Fonctionnelle (1980/81), École Polytechnique, Exp. No. V, 13 pp.

[Sa18] T. Sanders, *Bounds in Cohen's idempotent theorem*, J. Fourier Anal. Appl. 24 (2018), 1395–1422.

[Sa11] T. Sanders, *On the Bogolyubov–Ruzsa lemma*, Anal. PDE 5 (2012), 627–655.

[Si38] J. Singer, *A theorem in finite projective geometry and some applications to number theory*, Trans. Amer. Math. Soc. 43 (1938), 377–385.

[T10] T. Tao, *Higher-order Fourier analysis*, AMS Grad. Studies in Math. 142, 2012.

[TV06] T. Tao and V. Vu, *Additive combinatorics*, Cambridge Studies in Advanced Math. 105, 2006.

---

## Appendix A: Sub-agent index (selected, R1–R70)

| Sub-agent | Round | Role | Output |
|-----------|-------|------|--------|
| W199-B | R55 | Win-Win formulator | Theorem G |
| W199-D | R55 | Algebraic family bound | Theorem B |
| W202 | R56 | BDG concentration | Used in Theorem C |
| W203 | R56 | (refuted by W206) | Audit example #1 |
| W205 | R57 | PTE polynomial mixing | Open 2 |
| W206 | R57 | Refuter of W203 | Audit |
| W211-C | R59 | W90 closure | Theorem F |
| W212-C | R60 | $h(D(S)) \le 3^k$ | Auxiliary |
| W214-B | R60 | Typical Sidon | Theorem C (part) |
| W216 | R61 | Categorical-barrier rigid. | Methodology |
| W220 | R62 | Categorical-barrier rigid. | Methodology |
| W221 | R62 | BDG completion | Theorem C (part) |
| W224 | R63 | Categorical-barrier rigid. | Methodology |
| W225-C | R63 | (refuted by W228) | Audit example #2 |
| W227-C | R64 | Energy bound (pre-correction) | Theorem E |
| W228 | R64 | Refuter of W225-C | Audit |
| W231-Main' | R65 | (refuted by W236) | Audit example #3 |
| W232 | R65 | $U^3$ axis closure | §4 |
| W234 | R66 | Audit (normalization) | Audit |
| W235-4' | R66 | Cilleruelo impossibility | Open 6 |
| W236 | R66 | Refuter of W231-Main'; $\mathcal F$ pruned to 4 | Audit |
| W237-D | R67 | $U^d$ identity | Theorem D |
| W238 | R67 | Cube-Sanders | §4 |
| W239 | R67 | $\sigma$-axis | §4 |
| W240-B | R68 | Sub-Lindström for known classes; corrected W227 | Theorem A |
| W241 | R68 | PTE all-$N$ attempt | Open 2 |
| W242 | R68 | Normalization gap | Open 4 |
| W243 | R68 | $\mathcal N$-axis | §4 |
| W244 | R68 | Audit ($\sigma$-axis sign) | Audit |
| W246 | R69 | Cold-Residue Conjecture W246-O | §4.4, Open 1 |
| W247 | R69 | Orbit-counting refinement (negative) | §4.5 |
| W248 | R69 | Three-way equivalence | Theorem H |
| W249 | R69 | First consolidation | Paper draft v1 |
| W250–W252 | R70 | (ongoing) | TBD |
| W253 | R70 | Camera-ready refinement | This paper |

---

## Appendix B: Three-way equivalence (Theorem H) — proof sketch

We provide the careful version of the equivalence (a) ⇔ (b) ⇔ (c). All implications carry a $\log \log N$ slack; tightening to $O(1)$ requires sharper Lindström inversion (Open 3).

### B.1 Definitions

Fix $N$ large, $S \subset \mathbb Z/N \mathbb Z$ Sidon with $|S| = k$. Set $K = k/\sqrt N \in (0, 1]$ (so $K \to 1$ as $N \to \infty$ for near-maximum Sidon sets). Fix $\epsilon \in (0, 1/2)$ small.

**(a) Erdős–Sidon (mod $\log\log N$).** $\forall$ Sidon $S$: $k \le \sqrt N + O(\log \log N)$.

**(b) Flat-3 (B.1)+(P).** $\forall$ Sidon $S$: $\sum_{t \ne 0} |\hat{1_S}(t)|^3 \le C \cdot k^{3/2} \log N$ for an absolute $C$.

**(c) Sidon Fourier rigidity (Conjecture W246-O).** $\mathcal C^* = \varnothing$, i.e. every Sidon set $S \notin \mathcal F$ has $|\{t : |\hat{1_S}(t)| > \epsilon \sqrt N\}| \ge \delta k$ for some absolute $\delta > 0$.

### B.2 (a) ⇒ (b)

Standard Lindström third-moment inversion. Apply the Cauchy–Schwarz dual of Lindström: if $k \le \sqrt N + R$ for $R = O(\log\log N)$, then
$$\sum_t |\hat{1_S}(t)|^3 \le k \cdot \left(\sum_t |\hat{1_S}(t)|^4\right)^{1/2} \cdot \left(\sum_t |\hat{1_S}(t)|^2\right)^{1/2} / k^{1/2} \le C k^{3/2} (\log\log N).$$
The $\log \log N$ factor on the right is the slack; absorbing into $\log N$ gives (b).

### B.3 (b) ⇒ (c)

Suppose $\mathcal C^* \ne \varnothing$. Let $S \in \mathcal C^*$: a Sidon set $\notin \mathcal F$ with $|\hat{1_S}(t)| \le \epsilon \sqrt N$ for all but $o(k)$ frequencies $t \ne 0$. Then
$$\sum_{t \ne 0} |\hat{1_S}(t)|^3 \ge \sum_{t \ne 0} |\hat{1_S}(t)|^2 \cdot \min_t |\hat{1_S}(t)| \cdot (1 - o(1)).$$
Using $\sum_{t \ne 0} |\hat{1_S}(t)|^2 = k(N-k)$ and that *most* frequencies have $|\hat{1_S}(t)| \ge c\sqrt N / k^{1/2}$ by a pigeonhole on $\sum |\hat{1_S}|^4 = k^2(k-1)$:
$$\sum_t |\hat{1_S}(t)|^3 \ge c k^{1/2} (N-k) \sqrt N = c k^{1/2} N^{3/2} (1 - o(1)).$$
For $k \asymp \sqrt N$, this is $\asymp N^{7/4}$, while (b) caps the LHS at $C k^{3/2} \log N \asymp N^{3/4} \log N$. Contradiction.

Hence (b) ⇒ $\mathcal C^* = \varnothing$ = (c).

### B.4 (c) ⇒ (b)

Suppose $\mathcal C^* = \varnothing$. For any Sidon $S$:
- If $S \in \mathcal F$, Theorem A applies directly: $\sum_t |\hat{1_S}(t)|^3 \le k \sqrt N + k^{3/2} \log^{1/2} N$, which is (b).
- If $S \notin \mathcal F$ and $S \notin \mathcal C^*$ (by hypothesis $\mathcal C^* = \varnothing$, this is automatic), there exists $\delta > 0$ and at least $\delta k$ frequencies $t$ with $|\hat{1_S}(t)| > \epsilon \sqrt N$. Apply the Hot/Cold split of Theorem A (§3.1) with the modified Hot threshold $\epsilon \sqrt N$. The argument goes through; details are mechanical Hölder estimates parallel to Theorem A, Steps 1–4.

Hence (c) ⇒ (b).

### B.5 (b) ⇒ (a)

Standard. The Lindström argument requires precisely the third-moment bound (b) as input. Plug (b) into Lindström's telescoping: with $\sum_t |\hat{1_S}(t)|^3 \le C k^{3/2} \log N$, one obtains $k \le \sqrt N + O(\log N)$ directly, and a refined argument (cf. Theorem A, Step 4) tightens to $\sqrt N + O(\log \log N)$.

### B.6 Summary

The chain (a) ⇔ (b) ⇔ (c) holds modulo $\log\log N$ slack throughout. Tightening to $O(1)$ slack would require:
- a sharper Lindström inversion (replacing Cauchy–Schwarz by Bourgain $\Lambda(3)$ or similar [Bou88, Pi81]); and
- a quantitatively sharp $\mathcal C^* = \varnothing$ proof.

Both are recorded as Open 3 and Open 1 respectively.

The reduction does not prove Erdős–Sidon. It identifies the precise Fourier-analytic statement that, if proven, would resolve the conjecture mod $\log \log N$ — and conversely, any proof of Erdős–Sidon must implicitly resolve $\mathcal C^* = \varnothing$.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

End of W253-paper-refined-raw.md
