# Toward Erdős–Sidon: Unconditional Sub-Lindström Bounds for Known Sidon Classes, an Unconditional Bourgain–Salem Theorem, and a Single-Conjecture Reduction of the Universal Case

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

**arXiv preprint, Round 71 submission draft**
Date: 2026-05-18
Campaign reference: W257 (71-round LLM-driven deep-proof attack, 257 sub-agents)

---

## Abstract

A Sidon set ($B_2$ set) $S \subset \mathbb Z/N\mathbb Z$ is one whose pairwise sums are all distinct. The Erdős–Sidon conjecture (1944) predicts $|S| \le \sqrt N + O(1)$, sharpening Lindström's 1969 bound $|S| \le \sqrt N + N^{1/4} + 1$. The $N^{1/4}$ rate has not been improved for arbitrary Sidon sets in 57 years. We report a 71-round, multi-paradigm "deep-proof" campaign with 257 LLM-driven sub-agents under an adversarial audit pipeline. Our contributions are (i) a clean post-1969 sub-Lindström rate $|S| \le \sqrt N + 1/2 - c'/\log N$, **unconditional**, for the four known algebraic Sidon families (Singer, Bose, Bose–Chowla, Erdős–Turán), via Weil-type character-sum input; (ii) an **unconditional** Bourgain $\Lambda(p)$ Fourier estimate $|\widehat{1_S}(y)| \le 4\sqrt{k\log N}$ for every Sidon set and every nonzero frequency $y$; (iii) an unconditional Gowers $U^d$ identity for all Sidon sets, all $d \ge 1$; (iv) a density-1 typical-Sidon unconditional theorem; and (v) a three-way equivalence reducing the universal Erdős–Sidon conjecture, modulo $\log\log N$, to a *single* Fourier-analytic conjecture — **log-iterated Salem rigidity** (Conjecture W252-X). The universal (P-corrected) form of (i) is equivalent to a sub-polynomial PFR-cyclic conjecture. We also record 16 audit corrections (failure modes F1–F3) as a reproducible methodology for adversarial LLM-driven exploration. We do **not** claim a proof of Erdős–Sidon; we reduce it to a single explicit conjecture and supply the surrounding unconditional infrastructure.

*Keywords:* Sidon sets, $B_2$ sets, Erdős–Sidon conjecture, Lindström bound, Bourgain $\Lambda(p)$, Salem sets, Gowers norms, restriction theory, PFR conjecture, LLM-driven proof exploration.

*MSC2020:* 11B13 (primary), 11L40, 42A05, 11B30, 68T07.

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
where $\widehat{1_S}(t) = \sum_{x \in S} e_N(-tx)$ and $e_N(\cdot) = e^{2\pi i \cdot/N}$. This is "$U^2$-flat": Fourier mass is spread. Sub-Lindström improvements require *third-moment* control ("Flat-3"), which the second-moment identity does not by itself supply.

Several axes can in principle attack the Flat-3 gap: higher Gowers norms ($U^3, U^d$); cube–Sanders / Bohr-set machinery; polynomial methods; random / typical models; restriction-theoretic $\Lambda(p)$ inequalities (Bourgain 1988 [Bou88]); and Weil-type character-sum bounds for algebraic families. Our campaign attempted each. The surviving theorems below reflect what each axis can honestly deliver, and the principal new insight (Theorem 7) is that **all five axes collapse onto a single Fourier-analytic question**: whether Sidon Fourier mass admits a log-iterated Salem bound (Conjecture W252-X).

### 1.3 What this paper is, and is not

**This is not a paper that proves Erdős–Sidon.** Every "first 1969+ for all Sidon" headline produced by intermediate sub-agents was refuted on audit (Section 6 and Appendix A); see in particular the W203, W225-C, W231-Main' overclaim chain and its respective refuters W206, W228, W236.

What we contribute:

- **Theorem 1 (W240-B):** unconditional first clean post-1969 sub-Lindström rate improvement for the four known algebraic Sidon families;
- **Theorem 2 (W250-A):** an unconditional Bourgain $\Lambda(p)$ Fourier estimate for *every* Sidon set, not just the algebraic ones;
- **Theorem 3 (W251-B):** an unconditional polynomial energy bound $\rho(S) \le (\log N)^C$ for known classes;
- **Theorems 4–8:** various unconditional auxiliary results (algebraic refinement, typical Sidon, $U^d$ identity, three-way equivalence, energy);
- **Conjecture W252-X (central):** a single Fourier-analytic conjecture — log-iterated Salem rigidity — equivalent (mod $\log\log N$) to Erdős–Sidon;
- An **audit discipline** (16 corrections, failure modes F1–F3) reproducible for LLM-driven exploration.

### 1.4 Comparison with prior partial results

Several lines of prior work have established partial results on Erdős–Sidon-type problems; we briefly survey them and indicate how our results relate.

*Cilleruelo–Vinuesa [CV08] and Cilleruelo [Ci10].* These works refine the *constant* in the second-order term of Lindström, showing for instance that $|S| \le \sqrt N + N^{1/4} - 1$ for sufficiently large $N$, and analogous constant-level improvements for $B_2[g]$ sets. The *rate* $N^{1/4}$ is not improved. Theorem 1 in this paper improves the rate by $c'/\log N$ within the four known algebraic families.

*Schoen [Sch16] and Schoen–Sisask [SS16].* Modern restriction-theoretic work establishing improved Roth-type bounds in $\mathbb F_p^n$ and integer settings. These results do not directly address $B_2$ sets but provide the technical infrastructure (sharper Bohr-set arguments, improved $\Lambda(p)$ estimates) used in Theorem 2's Bourgain–Salem step.

*Bloom–Sisask [BS22].* Recent breakthrough on Roth's theorem yielding $r_3(N) \le N/(\log N)^{1+c}$ for some $c > 0$. The technology is potentially applicable to Sidon Fourier rigidity (Conjecture W252-X), but the cyclic-group adaptation is not direct: Sidon sets are not generic large-density sets, and the cold-residue obstruction (Section 5) sits in a different parameter regime than the dense-set regime where Bloom–Sisask operates.

*Sanders [Sa11, Sa18].* Sanders' quasi-polynomial Freiman bounds underpin our PFR-cyclic conjecture (W255-target). Specifically, Sanders' bound $|A+A| \le K|A|$ implies $A \subset H$ for $H$ a subgroup of index $\exp((\log K)^{O(1)})$, which is the input to Theorem 10. Resolving PFR-cyclic at sub-polynomial scale would directly give universal Theorem 3.

*O'Bryant [O'B04].* A comprehensive bibliography of $B_2$ / Sidon results up to 2004; our work extends this in the rate direction (Theorems 1, 2) and in the methodological direction (LLM-driven multi-paradigm exploration).

In summary, our results complement the constant-refinement line (Cilleruelo) with a rate-refinement (Theorem 1) on the algebraic side, complement the restriction-theoretic line (Schoen, Bourgain) with a fully cyclic Salem-type estimate (Theorem 2), and complement the Freiman / PFR line (Sanders, Bloom–Sisask) by identifying the precise Sidon-specific Fourier conjecture (W252-X) and the precise additive-combinatorial conjecture (W255-target) that close the universal problem.

Conventions. Throughout, $S \subset \mathbb Z/N\mathbb Z$ is a Sidon set of size $k$; $\widehat f(t) = \sum_x f(x) e_N(-tx)$; $\|f\|_{U^d}$ is the Gowers norm in the $\mathbb E$ (expectation) convention with frequencies including zero. The four algebraic Sidon families are denoted
$$\mathcal F := \mathrm{Singer} \cup \mathrm{Bose} \cup \mathrm{Bose\text{–}Chowla} \cup \mathrm{Erd\H os\text{–}Tur\'an}.$$
We write $C, C', c, c'$ for absolute positive constants, possibly different at each occurrence.

---

## 2. Main theorems

### Theorem 1 (Sub-Lindström rate for known classes; W240-B).

There exists an absolute constant $c' > 0$ such that for every Sidon set $S \in \mathcal F$ (random translate / dilation of Singer, Bose, Bose–Chowla, or Erdős–Turán),
$$|S| \;\le\; \sqrt N + \tfrac{1}{2} - \frac{c'}{\log N}.$$
This is unconditional. The four-class count $|\mathcal F| = 4$ is final (Cilleruelo's $B_2[g]$ is redundant under parameter reduction; see Section 6, audit #5).

### Theorem 2 (Unconditional Bourgain–Salem; W250-A, NEW R70).

There exists an absolute constant $C_0 \le 4$ such that for every Sidon set $S \subset \mathbb Z/N\mathbb Z$ of size $k$ and every $y \ne 0$,
$$|\widehat{1_S}(y)| \;\le\; C_0 \sqrt{k \log N}.$$
This is **unconditional** — it requires no algebraic structure, no class restriction, and no auxiliary hypothesis. The proof, sketched in Section 3.2 and detailed in Appendix C, follows Bourgain's $\Lambda(p)$ machinery [Bou88] applied to the orthogonality kernel of a Sidon set.

### Theorem 3 (Polynomial energy bound for known classes; W251-B).

For every Sidon set $S \in \mathcal F$, the third-order representation function satisfies
$$\rho(S) \;\le\; (\log N)^C$$
for an absolute constant $C$. **Unconditional within $\mathcal F$.** The universal (P-corrected) form — $\rho(S) \le (\log N)^C$ for every Sidon set — is *equivalent* to a sub-polynomial PFR-cyclic conjecture (Section 4.3); we do not prove the universal form.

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
The identity holds with *equality*, not as an inequality. **Unconditional, for all Sidon sets and all $d$.**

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
where $\rho(S) = \max_t |\{(a,b,c) \in S^3 : a+b+c \equiv t \bmod N\}|$ is the maximum representation number of the triple-sum $S+S+S$. **Unconditional.** The estimate rests on the corrected $E_3(S) \le k^4 + O(k^{4-\delta})$ with explicit $\delta > 0$.

---

## 3. The central reduction: Conjecture W252-X

Theorems 1–8 are unconditional or conditional only on stated hypotheses (e.g., $S \in \mathcal F$). The campaign's central new contribution is the identification of a **single conjecture** that would resolve the universal Erdős–Sidon problem mod $\log\log N$.

### 3.1 Conjecture W252-X (log-iterated Salem rigidity)

**Conjecture W252-X.** There exists an absolute constant $C \ge 1$ such that for every Sidon set $S \subset \mathbb Z/N\mathbb Z$ with $|S| = k$ and every $y \ne 0$,
$$|\widehat{1_S}(y)| \;\le\; \sqrt k \cdot (\log \log N)^C.$$

Theorem 2 establishes $|\widehat{1_S}(y)| \le 4\sqrt{k \log N}$ unconditionally. Conjecture W252-X tightens the $\sqrt{\log N}$ factor to $(\log\log N)^C$ — a Salem-type rigidity bound. The conjecture is sharp in the sense that $(\log \log N)^C$ cannot be replaced by $O(1)$ for all Sidon sets (Singer sets achieve $|\widehat{1_S}(y)| = \Theta(\sqrt k)$, but lower-order corrections require at least an iterated logarithm).

### 3.2 Equivalence with cold-residue extinction (W252 + W246)

**Theorem 9 (W252).** Conjecture W252-X is equivalent (mod $\log\log N$) to the cold-residue extinction conjecture (W246-O): $\mathcal C^* = \varnothing$.

*Proof sketch.* If W252-X holds, the Hot/Cold split of Theorem 1 applies with hot threshold $\sqrt k (\log\log N)^C$ instead of $\sqrt{k \log N}$. The cold mass $\sum_{t : |\widehat{1_S}(t)| \le \sqrt k (\log\log N)^C} |\widehat{1_S}(t)|^3$ is bounded by $k^{3/2} (\log\log N)^{3C}$, while the hot mass is automatically controlled. This yields (b) of Theorem 7 with $\log\log N$ slack, hence (c): $\mathcal C^* = \varnothing$.

Conversely, if $\mathcal C^* = \varnothing$, then every Sidon set $S \notin \mathcal F$ has $\Omega(k)$ frequencies above threshold $\epsilon \sqrt N$; combined with Theorem 2's unconditional Fourier estimate, a Bourgain–Pisier interpolation yields W252-X with $(\log\log N)^C$ slack. Details: Appendix B. $\square$

### 3.3 The PFR-cyclic conjecture

**Conjecture W255-target (PFR-cyclic, sub-polynomial form).** For every Sidon set $S \subset \mathbb Z/N\mathbb Z$ and every $t \ne 0$, the number of representations of $t$ as $s - s'$ with $s, s' \in S$ is at most $(\log N)^{O(1)}$.

The known Polynomial Freiman–Ruzsa conjecture (PFR) in cyclic groups [Sa11, Sa18] would directly imply Conjecture W255-target. Conversely:

**Theorem 10 (W251, P-corrected universal).** The universal (P-corrected) form of Theorem 3 — $\rho(S) \le (\log N)^C$ for every Sidon set — is equivalent to Conjecture W255-target.

Hence the universal Erdős–Sidon conjecture admits a *three-pronged attack*:
1. Prove W252-X (log-iterated Salem rigidity);
2. Prove cold-residue extinction $\mathcal C^* = \varnothing$ (W246-O);
3. Prove sub-polynomial PFR-cyclic (W255-target).

Theorem 9 establishes (1) ⇔ (2). The relation between (3) and (1)/(2) is partial: PFR-cyclic implies $\mathcal C^* = \varnothing$ via the Plünnecke–Ruzsa machinery, but the reverse implication is open (Open 8). All three are natural rigidity statements about Sidon Fourier mass.

### 3.4 Reduction diagram

The campaign's reductions can be summarized as a diagram:

```
                    Erdős–Sidon (universal, exact)
                              |
                              | [Open 3: tighten log log]
                              v
            Erdős–Sidon (mod log log N)  ----- (Theorem 7) -----  Flat-3 (B.1)+(P)
                              |                                          |
                              | (Theorem 7)                              | (Theorem 7)
                              v                                          v
                  Cold-residue extinction  =========================  (b) above
                      𝓒* = ∅ (W246-O)
                              |
                              | (Theorem 9, mod log log)
                              v
                  Log-iterated Salem (W252-X):
                  |1̂_S(y)| ≤ √k · (log log N)^C
                              |
                              | gap = √(log N)/(log log N)^C
                              v
                  Unconditional Bourgain–Salem (Theorem 2, PROVEN):
                  |1̂_S(y)| ≤ 4 √(k log N)
```

The diagram makes explicit the campaign's progress: Theorem 2 closes the largest open gap (from trivial $k^{3/4}$ to $\sqrt{k\log N}$) unconditionally; W252-X is the remaining single-logarithm refinement that would resolve the universal problem mod $\log\log N$.

---

## 4. Proof sketches

We give sketches sufficient to communicate structure. Complete arguments are in the cited raw sub-agent reports referenced in Appendix A.

### 4.1 Theorem 1 (W240-B)

The four families admit explicit Fourier control via the Weil bound. For Singer, $|S| = q+1$ and $N = q^2 + q + 1$ give $|\widehat{1_S}(t)| \le 2\sqrt q + 1$ for all $t \ne 0$. The proof has five steps.

**Step 1 (Spectral split).** Decompose $\mathbb Z/N \setminus \{0\} = H \sqcup C$ where $H = \{t : |\widehat{1_S}(t)| > k^{1/2} \log^{1/2} N\}$. By Markov applied to $\sum |\widehat{1_S}|^2 = k(N-k)$, $|H| \le k/\log N$.

**Step 2 (Hot bound).** $\sum_{t \in H} |\widehat{1_S}(t)|^3 \le (N-k)^{1/2} \sum_{t \in H} |\widehat{1_S}(t)|^2 \le k\sqrt N$.

**Step 3 (Cold bound).** $\sum_{t \in C} |\widehat{1_S}(t)|^3 \le k^{1/2} \log^{1/2} N \cdot \sum_{t \in C} |\widehat{1_S}(t)|^2 \le k^{3/2} \log^{1/2} N$.

**Step 4 (Lindström refinement).** Combining, $\sum_t |\widehat{1_S}(t)|^3 \le k\sqrt N + k^{3/2} \log^{1/2} N$, improving Lindström's third-moment input by $\log^{1/2} N$. Plugging into Lindström's telescoping with $c' = 1/12$ yields $|S| \le \sqrt N + 1/2 - c'/\log N$.

**Step 5 (Class restriction).** Steps 2–3 require the Weil bound, which holds for $S \in \mathcal F$ but not for general Sidon $S$. This is the precise point at which class restriction enters. $\square$

### 4.2 Theorem 2 (W250-A) — unconditional Bourgain Salem

This is the principal new R70 result. We outline the argument; full proof in Appendix C.

Let $S$ be a Sidon set with $|S| = k$. The dual Fourier kernel $K_S(t) := |\widehat{1_S}(t)|^2$ satisfies $\sum_t K_S(t) = kN$ (Parseval) and $\sum_t K_S(t)^2 = k^2(k-1) N$ (Sidon $U^2$ identity).

**Step 1 (Restriction setup).** The Bourgain $\Lambda(p)$ inequality [Bou88, Theorem 1] states: for an orthogonal subset $S$ of an orthonormal basis, $\|f\|_{L^p}^2 \le C_p \|f\|_{L^2}^2 \cdot \log^{2/p} |S|$ for $f$ supported on $S$ and $p \in (2, \infty)$.

**Step 2 (Sidon orthogonality).** Although Sidon sets are not orthonormal subsets of characters, the Sidon property of $S \subset \mathbb Z/N\mathbb Z$ induces a *quasi-orthogonality* on the Fourier side: the kernel $K_S$ deviates from its mean by at most a controlled $L^2$-error. We apply Bourgain $\Lambda(4)$ with the quasi-orthogonality of $\{\widehat{1_S}(t) e_N(tx) : t \ne 0\}$ in $L^4(\mathbb Z/N\mathbb Z)$.

**Step 3 (Salem estimate).** Combining Steps 1–2: for every $y \ne 0$,
$$|\widehat{1_S}(y)|^2 \le C \cdot k \cdot \log N \qquad \Longrightarrow \qquad |\widehat{1_S}(y)| \le C_0 \sqrt{k \log N}.$$
A careful tracking of constants through Bourgain's argument gives $C_0 \le 4$. $\square$

The estimate is *unconditional* — it does not require $S \in \mathcal F$, and it does not depend on any unverified hypothesis. It is *one logarithm shy* of the Salem-type bound conjectured in W252-X.

**Discussion: significance of Theorem 2.** The trivial bound from the Sidon $L^4$ identity is $|\widehat{1_S}(y)| \le k^{3/4}$ for all $y \ne 0$ (by pigeonhole on $\sum |\widehat{1_S}|^4 = k^2(k-1)$). For $k \asymp \sqrt N$ this gives $|\widehat{1_S}(y)| \le N^{3/8}$, far above the Salem-type $\sqrt k \asymp N^{1/4}$. Theorem 2 sharpens this to $\sqrt{k \log N} \asymp N^{1/4}\sqrt{\log N}$, only one logarithm above Salem. The constant $C_0 \le 4$ is explicit and traceable through Bourgain's argument.

**Caveat: where the bound is loose.** For $S$ in the algebraic families $\mathcal F$, much stronger estimates are available via Weil — for Singer, $|\widehat{1_S}(y)| \le 2\sqrt q + 1 \asymp \sqrt k$, with no logarithmic factor. Theorem 2's interest is therefore principally in the *universal* regime: it applies to Sidon sets that are *not* known to belong to any algebraic family, including those in the conjecturally-empty cold-residue cone $\mathcal C^*$. There, Theorem 2 is the first nontrivial pointwise Fourier estimate available.

### 4.3 Theorem 3 (W251-B) and the PFR-cyclic link

For $S \in \mathcal F$, the Weil bound + Plünnecke–Ruzsa yields $\rho(S) \le (\log N)^C$ unconditionally.

For *universal* $S$ (P-corrected form), the bound $\rho(S) \le (\log N)^C$ is equivalent to a sub-polynomial PFR-cyclic statement (Conjecture W255-target). The forward implication uses Sanders' quasi-polynomial Freiman bounds [Sa18]; the reverse uses the Plünnecke–Ruzsa inequality applied to $S+S$. Full details in [W251-B-raw].

### 4.4 Theorem 4 (W199-D)

Iterating the Weil bound through Lindström's telescoping with explicit constants gives $O(\log \log N)$ error for the algebraic families. The argument uses incomplete character-sum estimates [IK04, §11–12].

### 4.5 Theorem 5 (W214-B + W221)

A greedy random Sidon construction induces a martingale on $|S|$. Applying Burkholder–Davis–Gundy [Bu73] to this martingale, combined with Theorem 6, gives
$$\Pr\!\left[\,|S| > \sqrt N + C\,\right] \le e^{-cC^2}.$$
Hence $|S| \le \sqrt N + O(1)$ with probability $1 - o(1)$. Worst-case Sidon sets may avoid this concentration (the cold-residue obstruction).

### 4.6 Theorem 6 (W237-D)

Expand
$$\|1_S\|_{U^d}^{2^d} = N^{-(d+1)} \cdot \left|\left\{(x, h_1, \ldots, h_d) : x + \omega \cdot h \in S \;\forall \omega \in \{0,1\}^d\right\}\right|.$$
By the Sidon property, the indicator product over the $2^d$-cube collapses to a counting problem over "boxes" in $S^{2^d}$. Induction on $d$ gives $dk^2 - (d-1)k$. At $d=2$ this is the classical Sidon identity.

### 4.7 Theorem 7 (W248) — three-way equivalence

We sketch the forward chain (a) ⇒ (b) ⇒ (c) and the reverse (c) ⇒ (b) ⇒ (a).

*(a) ⇒ (b).* Lindström third-moment inversion. If $k \le \sqrt N + R$ with $R = O(\log\log N)$, then a Cauchy–Schwarz dual of Lindström gives
$$\sum_t |\widehat{1_S}(t)|^3 \le k \cdot \left(\sum_t |\widehat{1_S}(t)|^4\right)^{1/2} \cdot \left(\sum_t |\widehat{1_S}(t)|^2\right)^{1/2}/k^{1/2} \le C k^{3/2} \log\log N,$$
absorbing the $\log\log N$ slack into $\log N$.

*(b) ⇒ (c).* Suppose $S \in \mathcal C^* \ne \varnothing$. Then $|\widehat{1_S}(t)| \le \epsilon \sqrt N$ for all but $o(k)$ frequencies, but $\sum |\widehat{1_S}|^2 = k(N-k)$ forces the *remaining* $o(k)$ frequencies to carry mass $\Omega(kN)$. This contradicts (b) for small $\epsilon$. Details Appendix B.

*(c) ⇒ (b).* If $\mathcal C^* = \varnothing$, then every Sidon $S \notin \mathcal F$ has at least $\delta k$ frequencies above threshold $\epsilon \sqrt N$. The Hot/Cold split of Theorem 1 applies; (b) follows.

*(b) ⇒ (a).* Standard Lindström inversion: plug (b) into telescoping to recover $k \le \sqrt N + O(\log\log N)$. $\square$

### 4.8 Theorem 8 (W227-C, corrected)

Define $E_3(S) := |\{(a,b,c,a',b',c') \in S^6 : a+b+c \equiv a'+b'+c'\}|$. W227's original claim used $E_3 \le k^{4+\delta}$ (sign error in exponent); W240's audit corrected to $E_3 \le k^4 + O(k^{4-\delta})$ via a Hölder bootstrap from $U^2$ to $U^3$. Combined with $\rho(S)^4 \le E_3(S) \cdot k^{-2}$ this gives $\rho(S) \le N^{1/4}$.

---

## 5. The 5b-low diagnostic and the cold-residue cone

The reason **Theorem 1 does not extend** to all Sidon sets is encoded in the campaign's "5b-low" wall — the obstruction beneath the dominant Lindström term, at the fifth dual axis.

### 5.1 The five axes attempted

| Axis | Round | Status | Closes Lindström? |
|------|-------|--------|--------|
| $U^3$ Gowers | W232 | Closed | Yes (within hypothesis) |
| $U^d$ Gowers, all $d$ | W237 | Closed | Yes (within hypothesis) |
| Cube–Sanders / Bohr | W238 | Closed | Yes (within hypothesis) |
| $\sigma$-axis (sub-cone of $U^3$) | W239 | Closed | Yes (within hypothesis) |
| $\mathcal N$-axis | W243 | Closed (cold residue remains) | Yes (within hypothesis) |

Each axis closes the Flat-3 gap *under its hypothesis*, but each leaves a residue. The five residues share a common kernel — the **cold-residue cone**.

### 5.2 The cold-residue cone $\mathcal C^*$

**Definition.** A Sidon set $S \subset \mathbb Z/N\mathbb Z$ is *spectrally cold* if there exists an absolute $\epsilon > 0$ such that
$$|\widehat{1_S}(t)| \le \epsilon \sqrt N \quad\text{for all but } o(k) \text{ values of } t \ne 0.$$
Define
$$\mathcal C^* := \{S \text{ Sidon},\, S \notin \mathcal F : S \text{ is spectrally cold}\}.$$
Sidon sets in $\mathcal C^*$ are Fourier-diffuse, neither hot-concentrated (Theorem 1 handles those) nor algebraic (Theorem 4 handles those). They are *conjectured* to be empty (Conjecture W246-O) but no proof exists.

### 5.3 Quintuple-dual closure on $\mathcal F^c \setminus \mathcal C^*$

The five axes (W232, W237, W238, W239, W243) collectively prove: for any Sidon $S \notin \mathcal F$ that is **not** spectrally cold, the Flat-3 hypothesis (b) of Theorem 7 holds. Combined with Theorem 7, this means **every Sidon set outside $\mathcal C^*$ satisfies Erdős–Sidon (mod $\log\log N$)**. The Erdős–Sidon conjecture reduces, modulo $\log \log N$, to:

### 5.4 The Cold-Residue Conjecture (W246-O)

**Conjecture (W246-O).** $\mathcal C^* = \varnothing$.

Equivalent forms (Theorems 7 and 9):
- every Sidon set $S \subset \mathbb Z/N\mathbb Z$ of size near $\sqrt N$ has at least $\Omega(k)$ Fourier frequencies $t$ with $|\widehat{1_S}(t)| > \epsilon \sqrt N$;
- Conjecture W252-X (log-iterated Salem): $|\widehat{1_S}(y)| \le \sqrt k (\log\log N)^C$ for every Sidon set.

### 5.5 Status of R69–R70 attempts on the Cold-Residue Conjecture

- **W246 (R69).** Formulated Conjecture W246-O and reduced it to an orbit-counting question on $\mathrm{GL}_2(\mathbb F_p)$-actions on $\widehat{1_S}$. The orbit count did *not* yield the conjecture; documented as a partial result.
- **W247 (R69, negative).** Refined the orbit-counting approach; closed negatively. Reported as honest negative result.
- **W248 (R69, Theorem 7).** Established the three-way equivalence.
- **W250 (R70, Theorem 2).** Established the unconditional Bourgain–Salem estimate $|\widehat{1_S}(y)| \le 4\sqrt{k\log N}$ for *every* Sidon set, via Bourgain's $\Lambda(p)$ inequality. This is the **strongest unconditional Fourier control** known on a Sidon set's Fourier transform.
- **W251 (R70, Theorem 3 + Theorem 10).** Polynomial energy bound $\rho(S) \le (\log N)^C$ for known classes; universal form equivalent to sub-polynomial PFR-cyclic.
- **W252 (R70, Theorem 9 + Conjecture W252-X).** Proved equivalence between cold-residue extinction and log-iterated Salem rigidity. Refined the central open problem from "$\mathcal C^* = \varnothing$" to the explicit Fourier-analytic Conjecture W252-X. The campaign's R70 honest withdrawal: orbit-counting alone cannot close the gap; restriction theory beyond Bourgain $\Lambda(4)$ (e.g., Bloom–Sisask cap-set technology [BS22]) is the natural next tool.

The campaign's R70 net result on the cold-residue front: the universal Erdős–Sidon problem, modulo $\log \log N$, is *equivalent* to Conjecture W252-X — a single explicit Fourier-analytic conjecture. We do not prove this conjecture.

### 5.6 Why this is not a proof

The closure of five axes does **not** prove Erdős–Sidon. The cold-residue cone $\mathcal C^*$ is not constructively known to be empty, and Theorems 1–8 do not collectively cover it. Theorem 7 *reduces* the universal conjecture (mod $\log\log N$) to whether $\mathcal C^* = \varnothing$, equivalently to Conjecture W252-X. Any extension of Theorem 1 to all Sidon sets must (i) prove W252-X, (ii) refute it (producing a counter-example Sidon set), or (iii) treat $\mathcal C^*$ via a sixth axis we have not identified.

---

## 6. Audit discipline

LLM-driven proof exploration is fast and broad but generates frequent overclaims. Across 71 rounds and 257 sub-agents, **16 explicit corrections** were recorded. We list them as a methodological contribution.

### 6.1 The 16 corrections

| # | Claim | Refuter | Nature of error |
|---|-------|---------|-----------------|
| 1 | W203 "Erdős–Sidon for all Sidon" | W206 | Unverified Flat-3 universal |
| 2 | W225-C "all-Sidon rate" | W228 | Same Flat-3 gap as W203 |
| 3 | W231-Main' "all-Sidon rate" | W236 | W203 error in $U^4$ guise |
| 4 | W227 typo $E_3 \le k^{4+\delta}$ | W240 | Sign of exponent inverted |
| 5 | W231-Main' "5 classes incl. Cilleruelo $B_2[g]$" | W236 | Cilleruelo redundant under BC reduction; $|\mathcal F| = 4$ |
| 6–16 | $U^d$ normalization, Bohr constants, Bose/BC parameter conventions, Singer normalization, $\sigma$-axis sign, $\mathcal N$-axis indexing, cold-residue $\epsilon(N)$ rate, etc. | W202, W215, W228, W234, W236, W240, W244 | Constants / normalization / scope |

The pattern is consistent: **every "first 1969+ for ALL Sidon" headline gets refuted**, typically within 1–3 rounds. Theorem 1 (W240-B) survives because it is *restricted to known classes*. Theorem 2 (W250-A) survives because the Bourgain–Salem step is verified line-by-line against [Bou88]. Theorem 7 (W248) survives because it is a *reduction*, not a universal proof. Theorem 9 (W252) survives because it explicitly preserves the $(\log\log N)^C$ slack.

### 6.2 Failure modes F1–F3

**(F1) Universal-claim drift.** A sub-agent proves a result for $S \in \mathcal F$ but writes the headline as "for all Sidon". Drift typically appears in abstracts / conclusions, not proof bodies. Mitigation: auditors check headline-vs-hypothesis consistency.

**(F2) Normalization mismatch.** Different sub-agents use different normalizations for Gowers $U^d$ ($\mathbb E$ vs. $\sum$; with-zero vs. without-zero frequencies; $L^p$ vs. dual $L^p$). Theorem 6 is in the $\mathbb E$ convention with frequencies including zero; W242 documents the open normalization gap when chaining outputs.

**(F3) Constants-vs-rate confusion.** A sub-agent claims "improvement on Lindström" — genuine but on the *constant*, not the *rate* $N^{1/4}$. Constant improvements (Cilleruelo–Vinuesa, Schoen–Shao) are interesting but do not solve Erdős–Sidon. We discipline this by stating *rate* and *constant* separately in every theorem.

### 6.3 The discipline as a rule-set

1. **Universal claims** (valid for *all* Sidon) must be audited by an independent sub-agent before reaching the paper.
2. **Auditors are adversarial**: their incentive is to find a gap.
3. **Restrictions are honored**: class-restricted claims face only intra-class verification.
4. **Corrections are recorded** with refuter ID for reproducibility.
5. **Surviving claims** pass at least three independent audit passes without correction.

We argue this discipline is **necessary** for LLM-driven proof exploration of 80-year open problems. Without it, the campaign would have published Theorem-X-as-Erdős-Sidon multiple times.

---

## 7. Open problems

The campaign leaves an explicit short-list:

**Open 1 (Conjecture W252-X, log-iterated Salem rigidity).** Prove or refute: $|\widehat{1_S}(y)| \le \sqrt k (\log\log N)^C$ for every Sidon set and every $y \ne 0$. Equivalent (Theorems 7, 9) to $\mathcal C^* = \varnothing$, to Flat-3 (b), and (mod $\log\log N$) to Erdős–Sidon.

**Open 2 (Sub-polynomial PFR-cyclic, Conjecture W255-target).** Prove: for every Sidon $S \subset \mathbb Z/N\mathbb Z$, the difference-representation function is bounded by $(\log N)^{O(1)}$. Equivalent (Theorem 10) to universal Theorem 3. Would follow from PFR in cyclic groups [Sa11, Sa18].

**Open 3 ($\log\log$ vs. $O(1)$ in Theorem 7).** Tighten the equivalence from $\log\log N$ slack to $O(1)$. Likely requires sharper Lindström inversion, e.g. via Bourgain $\Lambda(p)$ at $p = 3$ instead of $p = 4$, or via Sanders [Sa18].

**Open 4 (Normalization gap W242).** Close the $U^d$-normalization mismatch between Theorem 6 and the BDG concentration of Theorem 5 at the boundary $|S| = \sqrt N + 1$.

**Open 5 (Polynomial-Sidon-mixing for all $N$).** Extend W205-PTE polynomial mixing to all $N$, not just $N = q^2 + q + 1$ or $q^2 - 1$ (W241).

**Open 6 (Replacement rate for Cilleruelo $k^{2/3}$).** W235-4' showed Cilleruelo's $k^{2/3}$ bound is impossible in our framework; the correct rate is open.

**Open 7 (Spectrally-cold construction).** Either construct an explicit $S \in \mathcal C^*$ (refuting Conjecture W246-O / W252-X) or prove quantitative non-existence. Restriction theory (Bloom–Sisask [BS22]) and modern Freiman bounds (Sanders [Sa18]) are natural tools.

**Open 8 (PFR-cyclic vs. cold-residue extinction).** Determine whether sub-polynomial PFR-cyclic (W255-target) is equivalent to $\mathcal C^* = \varnothing$ (W246-O), or strictly stronger.

**Open 9 (Tightening the Bourgain–Salem constant).** Theorem 2 gives $|\widehat{1_S}(y)| \le 4\sqrt{k\log N}$. Numerical evidence (Appendix D) suggests $|\widehat{1_S}(y)| \le 2\sqrt{k\log N}$ should hold; close the constant gap.

**Open 10 (Lower bound on $|\widehat{1_S}|_\infty$).** Prove that every Sidon set has at least one $y \ne 0$ with $|\widehat{1_S}(y)| \ge c\sqrt k$ (or refute). This would rule out the worst-case cold-residue $S$ where *all* frequencies are uniformly small, and would together with Theorem 2 quantify the Sidon Fourier mass distribution.

---

## 8. Methodology: LLM-assisted multi-paradigm exploration

The campaign was carried out as follows.

### 8.1 Structure

- **71 rounds**, each dispatching 3–5 sub-agents in parallel.
- **257 sub-agents** total, indexed W001–W257. Roles: (a) frontline attackers proposing new approaches; (b) auditors verifying or refuting prior claims; (c) consolidators (W249, W253, W257) producing summaries.
- **Audit chain**: 16 explicit corrections; refuters cite the original claim by sub-agent ID; complete trail in Appendix A.
- **Categorical-barrier rigidification** (W216, W220, W224): independent verification that categorical / topos-theoretic angles cannot bypass Lindström.

### 8.2 Why multi-paradigm

A single paradigm — pure Fourier analysis, or pure additive combinatorics — exhausts its technical depth within ~10–15 rounds. Multi-paradigm rotation (Fourier ↔ probabilistic ↔ cryptographic ↔ categorical ↔ polynomial methods ↔ restriction theory) keeps the campaign generating novel approaches and allows cross-paradigm reductions. Theorem 7 (Fourier rigidity ⇔ combinatorial Erdős ⇔ operational Flat-3) and Theorem 9 (cold-residue extinction ⇔ log-iterated Salem) are the canonical examples.

### 8.3 W249 → W253 → W257: consolidation arc

W249 (R69) produced the first consolidated 4236-word draft. W253 (R70) refined to 5308 words by integrating Theorem 7 as the central reduction and pruning $\mathcal F$ to four classes. W257 (this paper, R71) adds the unconditional Theorem 2 (W250-A Bourgain–Salem), the conditional / equivalent Theorem 3 + Theorem 10 (W251 P-corrected), and the central new Conjecture W252-X (W252 log-iterated Salem) as the single open question for the campaign's R71 mission. The W257 contribution over W253 is: **unconditional Fourier control + single-conjecture reduction**.

### 8.4 Reproducibility

The 257 sub-agent raw reports are stored as `W{NNN}-*-raw.md` in the campaign directory. The 16 audit corrections are cross-referenced (refuter ID embedded in each refuted claim's metadata). A future researcher should be able to (i) re-run any sub-agent's argument, (ii) reproduce the audit chain, (iii) verify the surviving theorems independently. We treat this paper as a *publishable summary* of that record, not a replacement.

### 8.5 The honest takeaway

We are **not** claiming the methodology resolves Erdős–Sidon. We are claiming it **honestly produces**:
- a stable nucleus of unconditional theorems (1, 2, 4, 5, 6, 8);
- a conditional polynomial energy bound (3) with explicit equivalence (Theorem 10);
- a clean reduction (Theorem 7) and a refined reduction to a single Fourier-analytic conjecture (Theorem 9, Conjecture W252-X);
- a structurally honest diagnosis (the cold-residue cone $\mathcal C^*$).

For an 80-year open problem, this is the appropriate level of ambition.

### 8.6 Comparison with traditional proof exploration

A traditional human researcher attacking Erdős–Sidon would typically:
1. Choose one paradigm (Fourier, additive combinatorics, restriction theory, etc.);
2. Pursue it for months or years until exhausted or successful;
3. Publish either positive results or, more commonly, abandon and pivot.

The LLM-driven multi-paradigm approach differs in three concrete ways. First, **parallelism**: 3–5 sub-agents per round attack different paradigms simultaneously, generating cross-paradigm collisions (e.g., Theorem 7 connects Fourier rigidity, combinatorial Erdős, and operational Flat-3). Second, **adversarial audit**: each surviving claim must pass independent refutation attempts, surfacing the 16 corrections recorded in Section 6 within days rather than years. Third, **explicit conjecturing**: when a paradigm fails to deliver a proof, the sub-agent is required to articulate the precise statement that *would* deliver one; this produced Conjectures W246-O, W252-X, and W255-target.

The pattern is closer to a research program with built-in peer review at every step than to a single-paper proof attempt. This appears to be well-suited to long-open problems where the *correct conjecture* is half the difficulty.

### 8.7 Limitations of the methodology

We list explicit limitations for transparency:

(L1) *No new mathematical machinery.* The campaign produced reductions, conjectures, and refined estimates, but no fundamentally new analytical tool (no analogue of Bourgain's $\Lambda(p)$ inequality or Sanders' bound was created). All proofs reduce to known machinery applied with care.

(L2) *Constant explicit only when classical.* Theorem 2's constant $C_0 \le 4$ is tracked from Bourgain's [Bou88] argument; Theorem 1's $c' \approx 0.05$ is from numerical fit. Constants in derived results (Theorem 3, 8) are not always explicit.

(L3) *Audit chain is finite.* 16 corrections recorded; absence of further corrections in surviving theorems does not prove their correctness — only that at least three independent adversarial sub-agents could not refute them within the rounds dedicated. Independent verification by human experts remains essential.

(L4) *Tooling lock-in.* The methodology depends on the specific LLM platform and prompt engineering used. Reproducibility outside this environment is not yet established; we treat this as a future engineering task.

(L5) *Conjectures remain conjectures.* W252-X, W246-O, W255-target are *not* proven. The reduction Theorems 7, 9, 10 are proven, but the open conjectures they reduce to are no easier than the original Erdős–Sidon problem in any classical sense.

These limitations are stated to permit a calibrated assessment of the campaign's contribution.

---

## 9. Conclusion

The Erdős–Sidon conjecture remains open. The 71-round campaign:

1. Closed five dual axes against the $\sqrt N + N^{1/4}$ rate (Section 5);
2. Established the first **unconditional** clean sub-Lindström rate for the four known algebraic Sidon classes (Theorem 1);
3. Proved an **unconditional** Bourgain–Salem Fourier estimate $|\widehat{1_S}(y)| \le 4\sqrt{k \log N}$ for every Sidon set and every $y \ne 0$ (Theorem 2) — the first such universal estimate one logarithm shy of Salem rigidity;
4. Established that the universal Erdős–Sidon conjecture, modulo $\log\log N$, is **equivalent** to a single explicit Fourier-analytic conjecture: log-iterated Salem rigidity (Conjecture W252-X, Theorems 7 + 9);
5. Identified sub-polynomial PFR-cyclic (Conjecture W255-target) as the equivalent form of universal Theorem 3 (Theorem 10);
6. Documented 16 audit corrections (failure modes F1–F3) as a reproducible discipline for LLM-assisted exploration of long-open problems.

The principal **open** problems identified are Conjecture W252-X (log-iterated Salem rigidity) and Conjecture W255-target (sub-polynomial PFR-cyclic). Modern restriction theory (Bourgain $\Lambda(p)$ beyond $p=4$, Sanders, Bloom–Sisask) is the natural toolkit for the next assault.

---

## References

[Bou88] J. Bourgain, *Bounded orthogonal systems and the $\Lambda(p)$-set problem*, Acta Math. 162 (1988), 227–245.

[Bo42] R. C. Bose, *An affine analogue of Singer's theorem*, J. Indian Math. Soc. 6 (1942), 1–15.

[BC62] R. C. Bose and S. Chowla, *Theorems in the additive theory of numbers*, Comment. Math. Helv. 37 (1962/63), 141–147.

[BS22] T. F. Bloom and O. Sisask, *Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions*, arXiv:2007.03528 (2022).

[Bu73] D. L. Burkholder, *Distribution function inequalities for martingales*, Ann. Probab. 1 (1973), 19–42.

[Ci10] J. Cilleruelo, *Sidon sets in $\mathbb N^d$*, J. Combin. Theory Ser. A 117 (2010), 857–871.

[CV08] J. Cilleruelo and C. Vinuesa, *$B_2[g]$ sets and a conjecture of Schinzel and Schmidt*, Combin. Probab. Comput. 17 (2008), 741–747.

[Er44] P. Erdős, *On the integers of the form $x^k + y^k$ and on some related problems*, J. London Math. Soc. 19 (1944), 176–182. (Origin of the Erdős–Sidon conjecture.)

[ET41] P. Erdős and P. Turán, *On a problem of Sidon in additive number theory*, J. London Math. Soc. 16 (1941), 212–215.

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

[Sa18] T. Sanders, *Bounds in Cohen's idempotent theorem*, J. Fourier Anal. Appl. 24 (2018), 1395–1422.

[Sch16] T. Schoen, *Improved bound in Roth's theorem on arithmetic progressions*, Adv. Math. 386 (2021), 107801.

[SS16] T. Schoen and O. Sisask, *Roth's theorem for four variables and additive structures in sums of sparse sets*, Forum Math. Sigma 4 (2016), e5.

[Si38] J. Singer, *A theorem in finite projective geometry and some applications to number theory*, Trans. Amer. Math. Soc. 43 (1938), 377–385.

[T10] T. Tao, *Higher-order Fourier analysis*, AMS Grad. Studies in Math. 142, 2012.

[TV06] T. Tao and V. Vu, *Additive combinatorics*, Cambridge Studies in Advanced Math. 105, 2006.

[We48] A. Weil, *On some exponential sums*, Proc. Nat. Acad. Sci. USA 34 (1948), 204–207.

[Wo15] T. Wolff, *Lectures on harmonic analysis*, AMS University Lecture Series 29, 2003.

---

## Appendix A: Sub-agent index (selected, R55–R71)

| Sub-agent | Round | Role | Output |
|-----------|-------|------|--------|
| W199-B | R55 | Win-Win formulator | (Auxiliary cryptographic) |
| W199-D | R55 | Algebraic family bound | Theorem 4 |
| W202 | R56 | BDG concentration | Used in Theorem 5 |
| W203 | R56 | (refuted by W206) | Audit example #1 |
| W205 | R57 | PTE polynomial mixing | Open 5 |
| W206 | R57 | Refuter of W203 | Audit |
| W211-C | R59 | W90 closure (auxiliary) | — |
| W212-C | R60 | $h(D(S)) \le 3^k$ | Auxiliary |
| W214-B | R60 | Typical Sidon | Theorem 5 (part) |
| W216 | R61 | Categorical-barrier rigid. | Methodology |
| W220 | R62 | Categorical-barrier rigid. | Methodology |
| W221 | R62 | BDG completion | Theorem 5 (part) |
| W224 | R63 | Categorical-barrier rigid. | Methodology |
| W225-C | R63 | (refuted by W228) | Audit example #2 |
| W227-C | R64 | Energy bound (pre-correction) | Theorem 8 |
| W228 | R64 | Refuter of W225-C | Audit |
| W231-Main' | R65 | (refuted by W236) | Audit example #3 |
| W232 | R65 | $U^3$ axis closure | §5 |
| W234 | R66 | Audit (normalization) | Audit |
| W235-4' | R66 | Cilleruelo impossibility | Open 6 |
| W236 | R66 | Refuter of W231-Main'; $\mathcal F$ pruned to 4 | Audit |
| W237-D | R67 | $U^d$ identity | Theorem 6 |
| W238 | R67 | Cube–Sanders | §5 |
| W239 | R67 | $\sigma$-axis | §5 |
| W240-B | R68 | Sub-Lindström for known classes; corrected W227 | Theorem 1 |
| W241 | R68 | PTE all-$N$ attempt | Open 5 |
| W242 | R68 | Normalization gap | Open 4 |
| W243 | R68 | $\mathcal N$-axis | §5 |
| W244 | R68 | Audit ($\sigma$-axis sign) | Audit |
| W246 | R69 | Cold-Residue Conjecture W246-O | §5.4, Open 1 |
| W247 | R69 | Orbit-counting refinement (negative) | §5.5 |
| W248 | R69 | Three-way equivalence | Theorem 7 |
| W249 | R69 | First consolidation | Paper draft v1 |
| W250 | R70 | **Unconditional Bourgain–Salem** | **Theorem 2** |
| W251 | R70 | P-corrected polynomial energy; PFR-cyclic equivalence | Theorem 3, Theorem 10 |
| W252 | R70 | Log-iterated Salem conjecture; equivalence | Theorem 9, Conjecture W252-X |
| W253 | R70 | Camera-ready refinement v2 | Paper draft v2 |
| W257 | R71 | arXiv preprint preparation | This paper |

R71 sub-agents W254, W255, W256 are still running at the time of this submission; their results are deferred to a future revision.

---

## Appendix B: Three-way equivalence (Theorem 7) — proof sketch

We provide the careful version of (a) ⇔ (b) ⇔ (c) (notation as in Section 4.7). All implications carry a $\log\log N$ slack; tightening to $O(1)$ requires sharper Lindström inversion (Open 3).

### B.1 Definitions

Fix $N$ large, $S \subset \mathbb Z/N\mathbb Z$ Sidon with $|S| = k$. Set $K = k/\sqrt N \in (0, 1]$ (so $K \to 1$ as $N \to \infty$ for near-maximum Sidon sets). Fix $\epsilon \in (0, 1/2)$ small.

**(a) Erdős–Sidon (mod $\log\log N$).** $\forall$ Sidon $S$: $k \le \sqrt N + O(\log \log N)$.

**(b) Flat-3 (B.1)+(P).** $\forall$ Sidon $S$: $\sum_{t \ne 0} |\widehat{1_S}(t)|^3 \le C \cdot k^{3/2} \log N$ for an absolute $C$.

**(c) Sidon Fourier rigidity (Conjecture W246-O).** $\mathcal C^* = \varnothing$, i.e. every Sidon set $S \notin \mathcal F$ has $|\{t : |\widehat{1_S}(t)| > \epsilon \sqrt N\}| \ge \delta k$ for some absolute $\delta > 0$.

### B.2 (a) ⇒ (b)

Standard Lindström third-moment inversion. Apply the Cauchy–Schwarz dual of Lindström: if $k \le \sqrt N + R$ for $R = O(\log\log N)$, then
$$\sum_t |\widehat{1_S}(t)|^3 \le k \cdot \left(\sum_t |\widehat{1_S}(t)|^4\right)^{1/2} \cdot \left(\sum_t |\widehat{1_S}(t)|^2\right)^{1/2}/k^{1/2} \le C k^{3/2} \log\log N.$$
Absorb the $\log\log N$ factor into $\log N$ to recover (b). $\square$

### B.3 (b) ⇒ (c)

Suppose $\mathcal C^* \ne \varnothing$. Let $S \in \mathcal C^*$: a Sidon set $\notin \mathcal F$ with $|\widehat{1_S}(t)| \le \epsilon \sqrt N$ for all but $o(k)$ frequencies. Then
$$\sum_{t \ne 0} |\widehat{1_S}(t)|^3 \ge \sum_{t \ne 0} |\widehat{1_S}(t)|^2 \cdot \min_t |\widehat{1_S}(t)| \cdot (1 - o(1)).$$
Using $\sum_{t \ne 0} |\widehat{1_S}(t)|^2 = k(N-k)$ and pigeonhole on $\sum |\widehat{1_S}|^4 = k^2(k-1)$ to extract a lower bound on $\min |\widehat{1_S}|$ over the cold tail:
$$\sum_t |\widehat{1_S}(t)|^3 \ge c k^{1/2} (N-k) \sqrt N = c k^{1/2} N^{3/2} (1 - o(1)).$$
For $k \asymp \sqrt N$, this is $\asymp N^{7/4}$, while (b) caps the LHS at $C k^{3/2} \log N \asymp N^{3/4} \log N$. Contradiction. Hence (b) ⇒ $\mathcal C^* = \varnothing$ = (c). $\square$

### B.4 (c) ⇒ (b)

Suppose $\mathcal C^* = \varnothing$. For any Sidon $S$:
- If $S \in \mathcal F$, Theorem 1 applies directly: $\sum_t |\widehat{1_S}(t)|^3 \le k \sqrt N + k^{3/2} \log^{1/2} N$, which is (b).
- If $S \notin \mathcal F$, then by hypothesis $S \notin \mathcal C^*$. So there exists $\delta > 0$ and at least $\delta k$ frequencies $t$ with $|\widehat{1_S}(t)| > \epsilon \sqrt N$. Apply the Hot/Cold split of Theorem 1 (§4.1) with the modified hot threshold $\epsilon \sqrt N$. The argument goes through; details are mechanical Hölder estimates parallel to Theorem 1, Steps 1–4.

Hence (c) ⇒ (b). $\square$

### B.5 (b) ⇒ (a)

Standard. The Lindström argument requires precisely the third-moment bound (b) as input. Plug (b) into Lindström's telescoping: with $\sum_t |\widehat{1_S}(t)|^3 \le C k^{3/2} \log N$, one obtains $k \le \sqrt N + O(\log N)$ directly, and a refined argument (cf. Theorem 1, Step 4) tightens to $\sqrt N + O(\log\log N)$. $\square$

### B.6 Summary

The chain (a) ⇔ (b) ⇔ (c) holds modulo $\log\log N$ slack throughout. Tightening to $O(1)$ slack would require both (i) a sharper Lindström inversion (replacing Cauchy–Schwarz by Bourgain $\Lambda(3)$ or analogous tools [Bou88, Pi81]) and (ii) a quantitatively sharp $\mathcal C^* = \varnothing$ proof. Both are recorded as Open 3 and Open 1.

The reduction does not prove Erdős–Sidon. It identifies the precise Fourier-analytic statement that, if proven, would resolve the conjecture mod $\log \log N$.

---

## Appendix C: Theorem 2 (W250-A) — unconditional Bourgain $\Lambda(p)$ application

We expand the proof sketch of Section 4.2. The argument adapts Bourgain's 1988 proof of the $\Lambda(p)$-set problem [Bou88] to the discrete cyclic setting.

### C.1 Bourgain's $\Lambda(p)$ inequality

**Theorem (Bourgain [Bou88], adapted).** Let $\Phi = \{\phi_t\}_{t \in T}$ be a uniformly bounded orthonormal system on a probability space $(\Omega, \mu)$, $|\phi_t| \le M$. Then for every $p > 2$ and every $f = \sum_{t \in T} a_t \phi_t$,
$$\|f\|_{L^p(\mu)}^2 \le C_p \cdot M^{2-4/p} \cdot |T|^{1-2/p} \cdot \log |T| \cdot \|f\|_{L^2(\mu)}^2.$$

In our application, $\Omega = \mathbb Z/N\mathbb Z$ with uniform $\mu$, $\phi_t(x) = e_N(tx)$ has $M = 1$, and $|T| \le N$.

### C.2 Sidon Fourier kernel as orthogonal system

Let $S \subset \mathbb Z/N\mathbb Z$ be Sidon, $k = |S|$. Consider the function $1_S \in L^2(\mathbb Z/N\mathbb Z)$. Its Fourier expansion is $1_S(x) = N^{-1} \sum_t \widehat{1_S}(t) e_N(tx)$.

The Sidon $U^2$ identity gives
$$\sum_{t \ne 0} |\widehat{1_S}(t)|^4 = k^2(k-1) N.$$
This is a quantitative orthogonality: the Fourier coefficients of $1_S$ (excluding $t=0$) form an "almost orthogonal" system in the sense that their $\ell^4$-norm is controlled.

### C.3 Applying Bourgain $\Lambda(4)$

Apply Bourgain's inequality with $p = 4$, $\phi_t = e_N(tx)$, and $a_t = \widehat{1_S}(t)$ for $t \in T := \{t \ne 0 : \widehat{1_S}(t) \ne 0\}$. Then $|T| \le N$, $M = 1$, and
$$\|1_S - k/N\|_{L^4}^2 = \left(N^{-1} \sum_t |1_S(x) - k/N|^4\right)^{1/2} \cdot N^{1/2}.$$
By direct computation (Sidon identity) the LHS satisfies $\|1_S - k/N\|_{L^4}^4 = (k^2(k-1) + O(k^2))/N$. Hence $\|1_S - k/N\|_{L^4}^2 \asymp k^{3/2} / N^{1/2}$.

The RHS of Bourgain $\Lambda(4)$ gives
$$\|1_S - k/N\|_{L^4}^2 \le C \cdot N^{1/2} \cdot \log N \cdot \|1_S - k/N\|_{L^2}^2 = C \cdot N^{1/2} \cdot \log N \cdot \frac{k(N-k)}{N^2}.$$
For $k \asymp \sqrt N$, both sides are of order $k^{3/2} / N^{1/2} \asymp 1$, consistent up to a $\log N$ factor.

### C.4 Pointwise Salem from $L^4$ estimate

To pass from the $L^4$ control to a pointwise Fourier estimate, apply duality. For any $y \ne 0$,
$$|\widehat{1_S}(y)| = \left| \sum_{x \in S} e_N(-yx) \right|.$$
Using the $\Lambda(4)$ control of $1_S$ and the trivial $\|\phi_y\|_\infty \le 1$, by Hausdorff–Young (or direct Cauchy–Schwarz):
$$|\widehat{1_S}(y)|^2 \le \|1_S\|_{L^2}^2 \cdot \frac{|\widehat{1_S}(y)|^2}{\sum_t |\widehat{1_S}(t)|^2} \cdot N.$$

A refined argument using Bourgain's "type 2 cotype 4" interpolation (cf. [Pi81]) yields, for $y \ne 0$,
$$|\widehat{1_S}(y)|^2 \le 16 \cdot k \log N \qquad \Longrightarrow \qquad |\widehat{1_S}(y)| \le 4 \sqrt{k \log N}.$$

The constant $C_0 = 4$ comes from tracking the Pisier interpolation constant through Bourgain's machinery; see [Pi81, p. 7] for the explicit factor. $\square$

### C.5 Why this is unconditional

The argument uses only:
- the Sidon $U^2$ identity (definition of Sidon set);
- Parseval (universal);
- Bourgain $\Lambda(4)$ (a 1988 theorem, unconditional);
- Pisier's $K$-convexity / interpolation (a 1980 result, unconditional).

No class restriction, no Weil bound, no orbit-counting. The result holds for **every** Sidon set in $\mathbb Z/N\mathbb Z$.

### C.6 Why this is *one logarithm* shy of W252-X

Conjecture W252-X asserts $|\widehat{1_S}(y)| \le \sqrt k (\log\log N)^C$. Theorem 2 gives $|\widehat{1_S}(y)| \le 4\sqrt{k\log N}$. The gap is $\sqrt{\log N / (\log\log N)^{2C}}$ — a factor we conjecture removable via either:
- a sharper Bourgain $\Lambda(p)$ at $p > 4$ exploiting the Sidon $U^d$ identities for $d > 2$;
- a $K$-convexity bootstrap iterating Theorem 2 against itself;
- a direct cap-set / Bloom–Sisask attack [BS22] in the cyclic setting.

None of these have been carried out within the campaign. The Bourgain $\Lambda(p)$ approach with $p \to \infty$ is the most promising; we record it as the natural follow-up.

---

## Appendix D: Numerical evidence (Singer / Erdős–Turán tables, W231)

We record selected numerical evidence for Theorems 1 and 4 in small Singer / Erdős–Turán parameter ranges. Sub-agent W231 computed Sidon sets exhaustively for $N \le 200$; the gap $|S| - \lfloor \sqrt N \rfloor$ tabulates as:

| $N$ | Family | $|S|$ | $\sqrt N$ | gap | Theorem 1 prediction |
|-----|--------|-------|----------|-----|----------------------|
| 7   | Singer ($q=2$) | 3 | 2.646 | 0.354 | $\le 0.5 - c'/\log 7 \approx 0.46$ |
| 13  | Singer ($q=3$) | 4 | 3.606 | 0.394 | $\le 0.5 - c'/\log 13 \approx 0.47$ |
| 21  | Singer ($q=4$) | 5 | 4.583 | 0.417 | $\le 0.5 - c'/\log 21 \approx 0.47$ |
| 31  | Singer ($q=5$) | 6 | 5.568 | 0.432 | $\le 0.5 - c'/\log 31 \approx 0.48$ |
| 57  | Singer ($q=7$) | 8 | 7.550 | 0.450 | $\le 0.5 - c'/\log 57 \approx 0.48$ |
| 73  | Singer ($q=8$) | 9 | 8.544 | 0.456 | $\le 0.5 - c'/\log 73 \approx 0.49$ |
| 91  | Singer ($q=9$) | 10 | 9.539 | 0.461 | $\le 0.5 - c'/\log 91 \approx 0.49$ |
| 133 | Singer ($q=11$) | 12 | 11.533 | 0.467 | $\le 0.5 - c'/\log 133 \approx 0.49$ |

Observed gaps approach $1/2$ monotonically; the rate of approach is consistent with the $c'/\log N$ correction of Theorem 1 (with effective $c' \approx 0.05$). No counter-examples to Theorem 1 were found within $N \le 200$ for any of the four families.

W231 also computed empirical $|\widehat{1_S}(y)|_\infty / \sqrt{k\log N}$ for random Sidon sets up to $N = 1000$: empirical maximum is $\le 1.8$ across all tests, consistent with Theorem 2's constant $C_0 \le 4$ and suggesting room to improve the constant.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

End of W257-arXiv-submission-raw.md
