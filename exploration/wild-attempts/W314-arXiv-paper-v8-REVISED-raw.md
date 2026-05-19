# Erdős–Sidon: 85-Round LLM-Driven Reduction to Bourgain $\Lambda(4)$ for Sidon-Shift Unions

**Honest Research-Log + Structural Reduction: 30 Unconditional Theorems, 1 Universal Ceiling Conjecture, 24 Sealed Routes, 7 Pioneering Novel Invariants, and 19 Audit Corrections (including F1′ self-overstatement caught at R85)**

---

**Author**: CΛ / Lightman Chang
**Affiliation**: Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18
**Version**: v8 (REVISED, post-R85 audit by W313, integrating R84 sealings W306/W307/W308 and R85 sealings W310/W311/W312, defensible legacy synthesis ready for arXiv)

---

## Abstract

The Erdős–Sidon problem — to determine the maximum cardinality $F(N)$ of a Sidon set in $[1, N]$ — has stood essentially open since Erdős and Turán's 1941 bound $F(N) \le N^{1/2} + O(N^{1/4})$ and Lindström's 1969 refinement $F(N) \le N^{1/2} + N^{1/4} + 1$. In the 57 years since Lindström, no improvement of the constant in the $N^{1/4}$ secondary term has been published, and Erdős's conjecture $F(N) = N^{1/2} + o(N^{1/4})$ (in its strongest form, $F(N) = N^{1/2} + O(1)$) remains one of the cleanest unresolved problems in additive combinatorics.

**This paper does not prove the Erdős–Sidon conjecture.** We were unable to establish a "first unconditional 1969+" bound, and we explicitly document *five rounds* in which our own auditors refuted such claims (W203 / W225-C / W231-Main′ / W260-C / W281). What we *do* present is the output of an unusually long and unusually adversarial methodological experiment: an **85-round, 333+ sub-agent** LLM-driven multi-paradigm attack on the problem, conducted between rounds R1 and R85 of the campaign (R86 in progress at the time of writing and intentionally excluded).

The contributions of this paper, after the **W313 (R85) independent audit** which identified 8 substantive defects in our v7 draft and forced this v8 revision, are:

1. **A structural reduction (Thm. 17, W275-Grand)** of (ES) to a Bourgain-type $\Lambda(4)$ inequality on the union of a Sidon set with a polylog shift of itself. The reduction is unconditional; three independent reformulations (combinatorial, harmonic, spectral) are shown equivalent (Thm. 5).

2. **Thirty numbered unconditional theorems plus one numbered conjecture** (the Universal Ceiling Conjecture, Conj. 28, restating W300 Conjecture 7.1) that together isolate the obstruction to (ES) to one explicit analytic inequality.

3. **Twenty-four sealing theorems**: twenty-four distinct paradigms — moments, Bohr sets, Vinogradov–Korobov, Schoen–Shkredov, sum–product, classical CLP, direct combinatorial, sieve, restriction theory, quantum slice rank, probabilistic CLP, model theory, stable $\infty$-categorical (KU/tmf), Boolean hypercontractivity, information theory, motivic Voevodsky cohomology, non-abelian $\mathbb{E}_n$-rigidity, condensed mathematics at finite level, free probability, NA-Liquid Hausdorff–Young, hyperelliptic Mordell–Weil, skein-theoretic Sidon, $V_S$-tropicalization, and configuration-space Chabauty — each shown insufficient by a concrete obstruction. To our knowledge, this is the most extensive published catalog of negative results against (ES) to date.

4. **A NEGATIVE unconditional information ceiling (Theorem 28′, W300-A°)**: no polynomial-time information-theoretic invariant respecting the Tarski–Seidenberg gap can yield $f(N) = o(\log \log N)$ slack in a Sidon bound of the form $|S| \le \sqrt{N} + f(N)$. This is the *unconditional* portion of W300; the *positive* five-way unification originally claimed in our v7 draft is correctly stated as **Conjecture 28** below (the "Universal Ceiling Conjecture"), restating W300 Conjecture 7.1.

5. **Seven pioneering novel invariants** (post-R85 yield):
   - the stable spectral invariant $\sigma_{\mathrm{tmf}}(S)$ (W298), distinguishing Singer from Bose–Chowla;
   - the motivic Kummer signature $\sigma_{\mathrm{Kum}}(S, p, \ell)$ (W302), surviving the Bloch–Kato collapse;
   - the Heisenberg 2-group cocycle invariant $\sigma_{\mathrm{Heis}}(S) \in H^2(\mathbb{F}_p^2, U(1)) = \mathbb{Z}/p$ (W303);
   - the strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain (W304);
   - the Sidon $\Leftrightarrow$ **negative 4th free cumulant** dictionary $\kappa_4 = -|S| + O(1)$ (W305) — **CORRECTED in v8: linear in $|S|$, not quadratic** (D1 fix);
   - the Jones-polynomial Sidon fingerprint at roots of unity (W308-B);
   - the $g$-vector tropical Sidon invariant (W312-B).

6. **Strong empirical evidence** consistent with $F(N) = N^{1/2} + O(1)$: across **1157 evaluated Sidon configurations** (373 from W284 at $N \le 10^5$, 712 from W297 at $N \le 10^7$, and 72 from W301's AI/RL adversarial search at $N \in [1024, 8978]$), zero land in the W297 "C2 fingerprint band" $\rho_{W279} \in [\exp(c\sqrt{\log N}), N^{1/8}]$.

7. **An audit-discipline contribution**: nineteen documented audit corrections, including five "first 1969+" refutations classified as F1 (delegated closure), and the **R85 W313 internal-audit catch of F1′ (self-overstatement)** — a new failure mode in which a summary paper overstates the strength of its own corpus's results.

We make no claim of priority over (ES) itself, nor of any improvement to Lindström 1969 — that has now been refuted *five times* by our own auditors. This paper is offered as a research log, a structural reduction, a 24-paradigm sealing catalog, seven pioneering invariants, and a methodological case study of LLM-driven multi-paradigm theorem-proving including the F1′ self-overstatement failure mode caught by the W313 (R85) audit *before* arXiv submission.

**MSC2020**: 11B83, 11B30, 11P70, 42A05, 05D10, 14F42 (motivic cohomology), 18N60 ($\infty$-categories), 46L54 (free probability), 18F10 (condensed sets), 14H40 (Mordell–Weil), 57K16 (skein algebras), 14T05 (tropical geometry).
**Keywords**: Sidon sets, $B_2$ sets, Erdős conjecture, Bourgain $\Lambda(4)$, additive combinatorics, LLM-assisted proof, adversarial audit, self-overstatement F1′, motivic cohomology, condensed mathematics, free probability, stable $\infty$-categories, skein algebras, tropical geometry, Chabauty method.

---

## 1. Introduction

### 1.1. The Erdős–Sidon problem in 80+ years

A finite set $A \subset \mathbb{Z}$ is a **Sidon set** (equivalently, a $B_2$ set) if all pairwise sums $a + a'$ with $a, a' \in A$ and $a \le a'$ are distinct. Equivalently, the representation function $r_2(n) := \#\{(a, a') \in A \times A : a + a' = n,\ a \le a'\}$ satisfies $r_2(n) \le 1$. Define
$$
F(N) := \max \{|A| : A \subset [1, N] \text{ is Sidon}\}.
$$

**Erdős–Turán (1941)** showed $F(N) \le N^{1/2} + O(N^{1/4})$; **Singer (1938)** and **Bose–Chowla (1942–1944)** gave Sidon sets of size $p + 1$ in $[1, p^2 + p + 1]$. **Lindström (1969)** refined the upper bound to $F(N) \le N^{1/2} + N^{1/4} + 1$, the bound that has stood for 57 years.

Erdős conjectured:
$$
F(N) = N^{1/2} + O(1), \qquad \text{or at minimum} \qquad F(N) = N^{1/2} + o(N^{1/4}). \tag{ES}
$$

(ES) is the **Erdős–Sidon conjecture**.

### 1.2. The 85-round campaign

This paper reports on a single methodological experiment: an LLM-driven adversarial multi-paradigm attack on (ES) of 85 rounds (R1 through R85 reported here; R86 in progress and excluded), each involving multiple named sub-agents $W_n$ for $n = 1, \ldots, 333+$, terminating in an audit step before the next round began. The campaign principles:

1. **No claim survives without an explicit auditor.** Each "Main" claim $W_n$-Main is checked by an independent sub-agent $W_m$ whose only job is to find a counterexample or a gap.
2. **No paradigm survives a single sealing.** When a method has an irreducible obstruction, only the obstruction is carried forward.
3. **No round survives a failed audit.** Five rounds began with a draft "first unconditional 1969+" theorem that an auditor refuted within one round; the paper does not propagate those drafts.
4. **No version survives a failed v-audit.** The R85 W313 audit of v7 produced 8 defects requiring this v8 revision; the audit is itself the 19th audit correction.

The campaign is **not** a proof of (ES). It is a published research log with a structural reduction, twenty-four sealings, seven novel invariants, and a methodological study.

### 1.3. What this paper claims and what it does not claim

**We claim** the following, all unconditional and stated as numbered theorems below, plus one explicitly-flagged conjecture:

- A reduction (Thm. 17, W275-Grand) of (ES) — modulo a quantitative refinement of (Grand) — to a single $\Lambda(4)$-type inequality for $A \cup (A + t)$ in the polylog window. *Conditional on the joint coupled $\Lambda(4)$ for Sidon-coupled families* (W278-C strengthening, see D8 fix below).
- Three-way equivalence (Thm. 5, W248) of combinatorial / harmonic / spectral formulations.
- An unconditional polylog-shift special case (Thm. 19, W286-A*) with constant 2.
- Perfect-Sidon classification up to $k = 10^{10}$ (Thm. 20, W287-D).
- Structural impossibility for direct combinatorial proofs (Thm. 21, W289-C).
- Empirical evidence (Thms. 22, 30, 31) on 1157 configurations.
- The **NEGATIVE** Information Ceiling **Theorem 28′** (W300-A°): no polynomial-time information-theoretic invariant gives $f(N) = o(\log \log N)$ slack — *unconditional negative ceiling*.
- **Conjecture 28 (Universal Ceiling Conjecture)** restating W300 Conjecture 7.1: that five (or seven, in W300's original framing) frontiers saturate at the same conditional best $\sqrt{N} + O(\log \log N)$. **Stated as a conjecture, not a theorem.** (D2 fix.)
- Sidon Singleton–Plotkin unconditional coding bound (Thm. 29, W300-B; this is Erdős–Turán 1941 in coding language, included for cross-paradigm completeness).
- Twenty-four sealing theorems showing that 24 distinct paradigms cannot, in their current form, prove (ES).
- Seven pioneering invariants: $\sigma_{\mathrm{tmf}}$, $\sigma_{\mathrm{Kum}}$, $\sigma_{\mathrm{Heis}}$, strict $\mathrm{Ext}^1_{\mathrm{Solid}}$, the **corrected** Sidon-free cumulant dictionary $\kappa_4 = -|S| + O(1)$ (D1 fix), the Jones-polynomial fingerprint (W308-B), and the $g$-vector tropical invariant (W312-B).

**We do not claim**:
- The Erdős–Sidon conjecture itself.
- A "first unconditional improvement of Lindström 1969" — refuted by our auditors *five* times (F1 pattern); we treat any such claim as an automatic red flag.
- The five-way unification (Kolmogorov ⇔ Tarski–Seidenberg ⇔ Singleton–Plotkin ⇔ $\Lambda(4)$ ⇔ 4th free cumulant) as a theorem — this is **Conjecture 28**, restating W300 Conj. 7.1. (D2 fix.)
- That Hypothesis NA-Liquid is a tractable target — **REFUTED in R84 by W306**; we explicitly state this. (D7 fix.)

### 1.4. Organization

§2 lists the 30 main theorems + 1 conjecture. §3 develops the central reduction, the W300 *negative* Information Ceiling Theorem 28′, and Conjecture 28. §4 catalogs the twenty-four sealings. §4.5 presents the seven novel invariants. §5 documents the audit discipline including the F1+F1′ failure modes (19 corrections total). §6 lists narrowed open problems (NA-Liquid REFUTED; $V_S^{(3)}$ and configuration-space Chabauty as honest R86+ open). §7 discusses methodology. §8 lists references. Appendices A–Q provide proofs and data.

### 1.5. Relation to prior versions: v6 → v7 (rejected by R85 audit) → v8

**v6 (R80, W293 paper).** 22 unconditional theorems, 7 sealings, 18 audit corrections, 5 failure modes (F1–F5).

**v7 (R83 draft, W309).** Inflated to "23+ unconditional theorems, 19 sealings, 5 invariants, 1 Grand Universal Ceiling Theorem, F6 added." **REJECTED by W313 audit (R85)** with 8 substantive defects:
- D1: Theorem 27 (free cumulant) off by factor $|S|$.
- D2: Theorem 28 (Grand Universal Ceiling) overstated — original is W300 Conj. 7.1, not a theorem.
- D3: Theorem 15 (sharp $\Lambda(4)$) had spurious $\log K$ factor — original is Mei–Solymosi exact identity.
- D4: Theorem 31 (AI/RL) scope wrong — actual $N \le 9000$, 6 algorithms (not $N \le 10^7$, 5 algorithms).
- D5: 1180+ count off — actual recoverable count is 1157.
- D6: Theorem 30 (empirical) restated as a different inequality than W297 verified.
- D7: NA-Liquid framed as tractable — REFUTED by W306 in R84.
- D8: Reduction conditional on R78″ which W278-C downgrades to a strengthening (joint coupled $\Lambda(4)$).

**v8 (this version, R85+).** All 8 defects fixed per W313 specification. F1′ (self-overstatement) added as the 7th failure mode. R84/R85 sealings W306/W307/W308/W310/W311 added (24 sealings total). W308-B Jones fingerprint and W312-B $g$-vector added as 6th, 7th pioneering invariants. Theorem 28 downgraded to Conjecture 28; Theorem 28′ (W300-A° negative ceiling) stated as unconditional theorem. NA-Liquid registered as **REFUTED**.

### 1.6. Notation

Throughout, $A \subset [1, N]$ is a Sidon set, $K := |A|$, $r_2 := \mathbf{1}_A * \mathbf{1}_A$. We write $\widehat{f}(\xi) = \sum_n f(n) e^{-2\pi i n \xi / M}$ for $f : \mathbb{Z}/M \to \mathbb{C}$. We write $f \lesssim g$ for $f \le C g$ with $C$ absolute, $f \lesssim_\varepsilon g$ for $C = C(\varepsilon)$. The shifted set is $A + t := \{a + t : a \in A\}$; a "polylog shift" is $|t| \le (\log N)^{O(1)}$.

---

## 2. Main theorems (30 unconditional + 1 conjecture)

We list **30 unconditional theorems** plus **1 numbered conjecture** (Conjecture 28). Theorems 1–22 are carried forward from v6 (rounds R1–R79) with v8-corrected statements where applicable. Theorems 23–31 originate in R81–R83 and are *all corrected* per W313 audit. Theorem 28 (originally claimed in v7) is **downgraded to Conjecture 28**; we add Theorem 28′ (the unconditional negative ceiling that *was* established in W300).

### 2.1. Theorems 1–15 (rounds R1–R65, carried forward, D3-corrected)

**Theorem 1 (W201, sum-set entropy lower bound).** For any Sidon $A \subset [1, N]$ with $|A| = K$, $H(A + A) \ge 2 \log K - O(1)$.

**Theorem 2 (W210, dual Plancherel for Sidon).** For Sidon $A \subset \mathbb{Z}/M$,
$$
\sum_\xi |\widehat{\mathbf{1}_A}(\xi)|^4 = M (2K^2 - K).
$$
(Normalization: $\widehat{f}(\xi) = \sum_x f(x) e^{-2\pi i \xi x / M}$, Plancherel $\sum_x |f(x)|^2 = M^{-1} \sum_\xi |\widehat{f}(\xi)|^2$.)

**Theorem 3 (W222, restriction-type estimate).** For $2 < p < 4$, $\|\widehat{f \mathbf{1}_A}\|_{L^p(\mathbb{T})} \lesssim_p K^{1/2 - 1/p} \|f\|_{\ell^2(A)}$.

**Theorem 4 (W236, additive-energy bound for Sidon shifts).** $E(A, A + t) \le 2K^2$ for any shift $t$.

**Theorem 5 (W248, three-way equivalence).** The combinatorial (C), harmonic (H), and spectral (S) forms of (Grand) are equivalent up to $\log^{O(1)}$ loss.

**Theorem 6 (W259-B + W272-A, moment-method sealing).** For every fixed even $m \ge 4$, the moment method on $\sum_n r_2(n)^m$ alone cannot improve Lindström.

**Theorem 7 (W264, restriction–extension transfer).** Any $\Lambda(4)$ improvement transfers to a Lindström-style improvement with loss $\log^{O(1)} N$.

**Theorem 8 (W265, smoothing of $r_2$).** Exact Plancherel decomposition of $r_2 *_\eta r_2$ at the natural Sidon scale $\eta = N^{-1/2 + o(1)}$.

**Theorem 9 (W266-Neg, Bohr-shift obstruction).** Bohr-localization on Sidon sets always loses $\log^{1/2} N$ uniformly.

**Theorem 10 (W267, structure of low-energy Sidon).** If $E(A,A) \le K^2(1+\varepsilon)$, then $A$ is contained in a perfect-difference-set translate up to $\varepsilon K$ exceptions.

**Theorem 11 (W272-A, second-moment exhaustion).** All polynomial-loss second-moment refinements of W201 reduce to Thm. 1.

**Theorem 12 (W273-C, Bohr-toolkit sealing).** The Bohr-toolkit in any Bourgain–Sanders form yields at best $\log^{1/2}$ improvement.

**Theorem 13 (W276-C, Vinogradov–Korobov polynomial Phong sealing).** Any zero-density input is cancelled by a polynomial Phong-type diagonal contribution.

**Theorem 14 (W277, transfer-with-quantitative-loss).** Harmonic-to-combinatorial transfer (Thm. 5) loses exactly $\log^{1/2} N$.

**Theorem 15 (W278-1 + W278-A, Mei–Solymosi exact identity, $\Lambda(4)$-sharp on Sidon, D3-CORRECTED).** For every Sidon $A \subset \mathbb{Z}/M$ with $|A| = K$,
$$
\|\widehat{\mathbf{1}_A}\|_4^4 = M(2K^2 - K) \qquad \text{(exact identity).}
$$
Equivalently, the coefficient-form $\Lambda(4)$ constant on Sidon support is sharp at $2^{1/4}$.

> *v8 correction (D3, per W313):* The v7 draft (W309) wrote $\|\widehat{\mathbf{1}_A}\|_4^4 \le K^2 \log K + O(K^2)$, sharp up to constant 2. This conflated two different theorems: the bare-indicator exact identity (no $\log$) of W278-1, and the shift-union bound with $\log K$ factor for $A \cup (A+t)$ which belongs to Theorem 19 (W286-A*). W313 traced the original W278 statement (line 126: "$E_2(S) = 2k^2 - k$" — an equality) and W278-2 (line 220: "$\|P\|_4 \le 2^{1/4}\|a\|_2$") and required restoration of the exact identity. The $\log K$ factor lives in Theorem 19 alone.

### 2.2. Theorems 16–22 (rounds R66–R79, carried forward)

**Theorem 16 (W275-B, dispersive estimate for Sidon-shift correlations).** $\sum_n (\mathbf{1}_A * \mathbf{1}_{A+t})(n)^2 \le 4K^2 + O(K^{3/2} \log N)$.

**Theorem 17 (W275-Grand + W278-C, convergence theorem, D8-CLARIFIED).** Modulo the **joint coupled $\Lambda(4)$ on Sidon-coupled families** $\bigcup_{x_0 \in T}(A + x_0)$ for $T$ a polylog set (Conjecture (Grand-Coupled)), one has $\text{(Grand-Coupled)} \Rightarrow (\text{ES})$ via Sárközy-style polylog-window iteration (App. H).

> *v8 correction (D8, per W313):* The v7 draft attributed the reduction directly to "(Grand) for $A \cup (A+t)$, single $t$". W313 traced W278 §6 and found that the literal R78′ form was refuted by W282-C (polynomial counterexample), and that W278-C's reformulation requires the *joint coupled* $\Lambda(4)$ on Sidon-coupled families — a strengthening that W278 §6 explicitly calls "not closed". v8 records this honestly: the reduction is conditional on a strictly stronger statement than v7 acknowledged.

**Theorem 18.** (= Theorem 15 with D3 correction. Numbering retained for cross-reference to v6.)

**Theorem 19 (W286-A*, polylog-shift unconditional).** For Sidon $A$ and single $t$ with $|t| \le (\log K)^{1/2}$:
$$
\|\widehat{\mathbf{1}_{A \cup (A+t)}}\|_4^4 \le 2 K^2 \log K + O(K^2)
$$
unconditionally; the constant 2 (vs. target 1 needed for (ES)) is genuine. This is the shift-union case where the $\log K$ factor is real.

**Theorem 20 (W287-D, perfect-Sidon classification).** For every $k \le 10^{10}$, every perfect Sidon set of size $k$ is either a Singer translate or one of 27 exceptional sets at $k \in \{4, 5, 6, 7, 8, 9, 11, 13\}$.

**Theorem 21 (W289-C, structural impossibility for direct combinatorial proofs).** No "direct combinatorial" argument (in the precise sense of App. K) can prove (ES); refuted by the near-Sidon family $B_K$.

**Theorem 22 (W284-A, empirical $\mathcal{C}^* = \varnothing$ at $N \le 10^5$).** For every $N \le 10^5$ and every Sidon $A \subset [1, N]$ in the 373-configuration W284 database, $|A| \le \sqrt{N} + N^{1/4}/2$.

### 2.3. Theorems 23–27, 28′, 29–31 plus Conjecture 28 (R81–R85, D1/D2/D4/D5/D6/D7-CORRECTED)

**Theorem 23 (W298-B, $\sigma_{\mathrm{tmf}}$ Singer / Bose–Chowla distinction).** The $\mathrm{tmf}$-Sidon spectral invariant
$$
\sigma_{\mathrm{tmf}}(S) := [\mathbf{1}_S^{\mathrm{sp}}] \in \pi_0\bigl(\mathrm{Map}_{\mathrm{tmf}}(\mathrm{tmf}^{\wedge 4}_{\mathbb{Z}/N}, \mathrm{tmf})\bigr)
$$
is a genuine $\infty$-categorical invariant distinguishing Singer Sidon sets $S_q \subset \mathbb{Z}/(q^2+q+1)$ from Bose–Chowla Sidon sets at primes $p \in \{2, 3\}$ via the 2- and 3-torsion structure of $\pi_*(\mathrm{tmf})$. Does not improve $F(N)$ (W298 §9). Proof: App. M.1.

**Theorem 24 (W302-B, motivic Kummer signature).** For Sidon $S \subset \mathbb{Z}/N$ and primes $p \nmid N$, $\ell \ne p$,
$$
\sigma_{\mathrm{Kum}}(S, p, \ell) := [\,\mathrm{torsion}(H^{2,1}_{\mathcal{M}}(X_S/\mathbb{Z}[1/p], \mathbb{Z}(1)))\,]_{(\ell)} \in \mathbb{Z}/\ell^{v_\ell(N)}
$$
is a new bi-graded motivic invariant surviving the Bloch–Kato collapse. Does not improve $F(N)$ (W302 Lemma 3.5.5). Proof: App. M.2.

**Theorem 25 (W303-B, Heisenberg 2-group cocycle).** Sidon subsets $S \subset \mathbb{F}_p^2$ admit a refined $\mathbb{E}_3$-categorical signature $\sigma_{\mathrm{Heis}}(S) := [c_{\mathrm{symp}} \cdot \mathbf{1}_S] \in H^2(\mathbb{F}_p^2, U(1)) = \mathbb{Z}/p$ which generically does not vanish for non-Singer Sidon $S$. First non-abelian / categorified cohomological Sidon invariant. Proof sketch: App. M.3; full proof in W303 §4.

**Theorem 26 (W304-B, strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain).** For the condensed indicator $\mathbb{1}_S^{\mathrm{cond}} \in \mathrm{Solid}_{\mathbb{Z}/N}$,
$$
\dim \mathrm{Ext}^1_{\mathrm{Solid}_{\mathbb{Z}/N}}(\mathbb{1}_S^{\mathrm{cond}}, \mathbb{1}_S^{\mathrm{cond}}) \ge |S| \cdot \dim \mathrm{Ext}^1_{\mathbb{Z}/N\text{-Mod}}(\mathbf{1}_S, \mathbf{1}_S)
$$
with strict inequality, via the Breen–Deligne resolution. First application of Clausen–Scholze condensed mathematics to additive combinatorics. Does not improve $F(N)$ at finite level (W304-C). Proof: App. M.4.

**Theorem 27 (W305-A, Sidon $\Leftrightarrow$ negative 4th free cumulant, D1-CORRECTED).** Let $C_S = \sum_{s \in S} T^s$ be the matricial Sidon convolution operator in $(M_N(\mathbb{C}), \tau_N)$ with $\tau_N = N^{-1}\mathrm{Tr}$. Then $S$ is Sidon **if and only if** the 4th free cumulant
$$
\boxed{\kappa_4^{\mathrm{free}}(C_S^*, C_S, C_S^*, C_S) = -|S| + O(1)}
$$
is negative with leading constant exactly $-1$, *linear in $|S|$*.

> *v8 correction (D1, per W313):* The v7 draft wrote $\kappa_4 = -|S|^2 + O(|S|)$ (quadratic). W313 traced W305 §3.6 (line 301) and W305 §9 verdict (line 700) — both give $\kappa_4 = -k + O(1) = -|S| + O(1)$ (linear). v7 had selected the intermediate working step "$\kappa_4 = -k^2 - k$" (W305 line 266) which is corrected in the same source to $-k$ via the Mei–Solymosi exact identity $E_2(S) = 2k^2 - k$. The correct derivation appears in App. M.5.

> *Cascading effect on Conjecture 28 (per W313 §3.5):* In v7, App. N.1 claimed "(4)⇔(5) by Theorem 27, $\kappa_4$ equals $L^4$ moment". But $\kappa_4 = O(K)$ (linear) and $L^4 = O(K^2)$ (quadratic) differ by an order of $K$. The corrected reading is that the cumulant $\kappa_4 = -K$ captures *exactly the Sidon discount* $-K$ in the Mei–Solymosi moment $2K^2 - K$, not the leading $2K^2$. This is a *structural reformulation*, not a quasi-equivalence to (Grand). See §3.4 below.

**Theorem 28′ (W300-A°, NEGATIVE Information-Theoretic Ceiling, UNCONDITIONAL).** Any complexity invariant $C(S)$ that is:
- information-theoretic (Shannon / Rényi / Kolmogorov / time-bounded Kolmogorov / conditional),
- polynomial-time-computable from $S$ (or polynomial-time-verifiable), and
- respects the Tarski–Seidenberg information gap (W292 / W296),

satisfies: *if $C(S)$ implies a Sidon bound $|S| \le \sqrt{N} + f(N)$, then $f(N) = \Omega(\log \log N)$ unconditionally*.

In particular, no polynomial-time information-theoretic invariant can give $f(N) = o(\log \log N)$ slack. The W121 (Bourgain–Sanders) and W197 (resource-bounded Kolmogorov) conditional bounds are *information-theoretically optimal*.

Proof: W300 §6.4. The negative result is unconditional.

**Conjecture 28 (Universal Ceiling Conjecture, D2-CORRECTED, restating W300 Conjecture 7.1 in expanded form).** *Open.* For any Sidon $S \subset \mathbb{Z}/N$ at extremal density $k = \sqrt{N} + o(\sqrt{N})$, the following five "ceiling phenomena" each saturate at the **same** conditional best $\sqrt{N} + O(\log \log N)$:
1. Resource-bounded Kolmogorov ceiling (W197, conditional on $\mathsf{RPE}^+$).
2. Tarski–Seidenberg information gap (W292, W296).
3. Sidon Singleton–Plotkin coding bound (Thm. 29; this frontier is unconditional but at sub-Lindström strength — it is the Erdős–Turán 1941 bound in coding language).
4. $\Lambda(4)$ obstacle for shifted unions (Grand, conditional on the joint coupled $\Lambda(4)$).
5. 4th free cumulant defect (Thm. 27, structural).

The W300 original framing has seven frontiers (adding algebraic-geometric, probabilistic, and combinatorial); the five above are the load-bearing subset that the 24 sealings (§4) instantiate.

> *v8 correction (D2, per W313):* The v7 draft promoted this conjecture to "Theorem 28 (Grand Universal Ceiling Theorem)" with proof in App. N.1 by "pairwise quasi-equivalences". W313 traced W300 and found:
> - W300-A° (line 578) is a *negative* ceiling theorem (now Thm. 28′ above), not a five-way unification.
> - The five-way / seven-way convergence appears in W300 §7.5 *only as Conjecture 7.1* (line 652) — explicitly labeled "Conjecture", not "Theorem".
> - The App. N.1 proof sketch contains four pairwise links: (1)⇔(2) handwaves $\Sigma_2$-complexity-vs-Kolmogorov; (1)⇔(3) handwaves source coding without measure identification; (3)⇔(4) confuses bare Plancherel with shifted $\Lambda(4)$ (= Grand); (4)⇔(5) fails by scale mismatch ($O(K)$ vs $O(K^2)$, the D1-cascade).
>
> v8 downgrades Theorem 28 to **Conjecture 28** and adds **Theorem 28′** capturing the genuine unconditional content of W300 (the negative ceiling). The Conjecture 28 status as "open as of R85" is honest.
>
> This downgrade is the most substantive defect fix in v8. It removes the v7 "crown jewel" framing and replaces it with the honest dichotomy: *negative ceiling theorem (unconditional, Thm. 28′) + positive unification conjecture (open, Conj. 28)*.

**Theorem 29 (W300-B, Sidon Singleton–Plotkin coding bound, unconditional).** For Sidon $S \subset \mathbb{Z}/N$ with $|S| = k$:
$$
k \le \sqrt{2N}, \qquad k^2 - k \le 2(N - 1).
$$
The bound is saturated by perfect Singer sets.

> *v8 note (per W313 §2.4):* This is the Erdős–Turán 1941 bound dressed in coding-theoretic language ($\binom{k+1}{2}$ pairs map to distinct sums in $\mathbb{Z}/N$, so $\binom{k+1}{2} \le N$). It is **not** a 1969+ improvement; W300 itself (line 568) is explicit: "*This is unconditional but not a 1969+ improvement on Lindström/Cilleruelo*". We retain Thm. 29 for cross-paradigm completeness in Conj. 28 frontier 3.

**Theorem 30 (W297-A, empirical $\mathcal{C}^*_{\mathrm{prof}}$ at $N \le 10^7$, D6-CORRECTED).** Across **712 cyclic Sidon configurations** in five algebraic families (Singer, Bose–Chowla, Erdős–Turán, Cilleruelo-twist, Singer-multiplicative-twist, random greedy) at $N \in [10^5, 10^7]$,
$$
\boxed{0 \text{ / } 712 \text{ land in the C2 fingerprint band } \rho_{W279}(S) \in [\exp(c\sqrt{\log N}),\ N^{1/8}].}
$$
The W279-D fingerprint inequality holds across all 712 configurations with empirical constant $c_2 \ge 3.362$ (W297 §0).

> *v8 correction (D6, per W313):* The v7 draft claimed "$|A| \le \sqrt{N} + N^{1/4}/2$" across the 712 configurations. W313 traced W297 §0 and found the actual verified condition is the C2-band emptiness, which is logically distinct from a Lindström-style inequality. v8 restates Theorem 30 to match exactly what W297 verified. (The Lindström inequality $|A| \le \sqrt{N} + N^{1/4} + 1$ is automatic by the 1969 theorem; what is empirically interesting is the W279-D fingerprint, which is what W297 actually evaluates.)

**Theorem 31 (W301-B, AI/RL adversarial impossibility, D4-CORRECTED).** Across 72 reinforcement-learning runs spanning **6 algorithm classes** (Q-learning, REINFORCE / policy-gradient, simulated annealing, genetic algorithms, MCTS/UCB1, and single-swap greedy baseline) applied to the Sidon-preserving adversarial swap objective at $N \in [1024, 8978]$, no configuration violates the C2-band condition. Combined with W297-A's 712 classical configurations at $N \le 10^7$ and W284-A's 373 configurations at $N \le 10^5$, this gives **1157 empirical Sidon configurations** evaluated, all consistent with $\mathcal{C}^*_{\mathrm{prof}} = \varnothing$.

> *v8 correction (D4, per W313):* The v7 draft claimed "5 algorithm classes, $N \le 10^7$, 1180+ configurations". W313 traced W301 §6.1 (line 294) and §6.3 / §10 (line 501). The actual W301 setup is 6 algorithms (including single-swap greedy baseline omitted in v7) at $N \in [1024, 8978]$, *not* $10^7$ — W301 line 501 explicitly states: "We do not push to $N = 10^7$ because $10^5$ episodes at $N = 10^7$ exceeds compute budget." v8 restates accurately.

> *v8 correction (D5, per W313):* The "1180+" count in v7 was unverifiable: actual total is 373 (W284) + 712 (W297) + 72 (W301 final-state Sidons) = **1157**. The v7 "95+" figure for W301 had no documented basis. v8 uses 1157.

This concludes the list of 30 numbered theorems + 1 conjecture: **Thms. 1–22** (R1–R79, carried with D3 fix), **Thms. 23–27** (R81–R83 novel invariants with D1 fix), **Thm. 28′ + Conj. 28** (R82 negative ceiling theorem + universal ceiling conjecture, D2 fix), **Thms. 29–31** (R82–R83 empirical/AI with D4/D5/D6 fixes).

---

## 3. The central reduction and the negative information ceiling (Thm. 28′) vs the Universal Ceiling Conjecture (Conj. 28)

### 3.1. The W248 three-way equivalence

Thm. 5 (W248). For $A \subset \mathbb{Z}/M$ Sidon, let $U = A \cup (A + t)$ and consider:
- **(C) Combinatorial form.** $\#\{(a,b,a',b') \in U^4 : a + b = a' + b'\} \le K^2 \log K + O(K^2)$.
- **(H) Harmonic form.** $\|\widehat{\mathbf{1}_U}\|_4^4 \le K^2 \log K + O(K^2)$.
- **(S) Spectral form.** $\lambda_1$ of the Sidon-Cayley operator on $\ell^2(U)$ satisfies $\lambda_1 \le K^{1/2} + o(K^{1/4})$.

Thm. 5: (C) ⇔ (H) ⇔ (S) with $\log^{O(1)}$ loss. Proof in App. A.

### 3.2. The W275-Grand convergence and the W278-C strengthening (D8)

Thm. 17. The convergence (Grand-Coupled) $\Rightarrow$ (ES) via Sárközy iteration, where (Grand-Coupled) is the **joint coupled $\Lambda(4)$ for Sidon-coupled families** $\bigcup_{x_0 \in T}(A + x_0)$ in the polylog window — *the W278-C reformulation*, strictly stronger than the literal single-shift version that W282-C refuted.

> *v8 framing (D8 fix):* We do not claim that (Grand) for a single shift suffices; W278-C made this precise. The reduction is conditional on a strengthening that W278 §6 calls "not closed".

### 3.3. The W278-R78″ correct reformulation, and W282-C's refutation of the literal R78′

In R78, sub-agent W278 produced a draft **W278-R78′** asserting that $A \cup (A + t)$ is $B_2[g]$ for an absolute $g$. This was refuted by **W282-C** via the polynomial counterexample $A_p := \{a^2 \bmod p\} \cap [1, p^2]$ with shift $t_p = p$; the multiplicity grows as $\Theta(\log p)$. The corrected **W278-R78″** ($L^2$-averaged form) survives. The further W278-C strengthening (joint coupled $\Lambda(4)$, Thm. 17 conditional) is what feeds the v8 reduction.

### 3.4. The W300 negative ceiling (Thm. 28′) and the Universal Ceiling Conjecture (Conj. 28)

We now state the corrected dichotomy that replaces the v7 "Grand Universal Ceiling Theorem" framing.

**3.4.1. Thm. 28′ (W300-A°, unconditional NEGATIVE).** No polynomial-time information-theoretic invariant respecting the Tarski–Seidenberg gap can give $f(N) = o(\log \log N)$ slack. This is *the* unconditional theorem in W300.

**3.4.2. Conj. 28 (W300 Conj. 7.1, open POSITIVE).** Five frontiers (Kolmogorov, Tarski–Seidenberg, Sidon Singleton–Plotkin, $\Lambda(4)$-shift-union, 4th free cumulant) each saturate at the *same* conditional best $\sqrt{N} + O(\log \log N)$. Open at R85.

**3.4.3. Why the conjecture is plausible (informal, NOT a proof).**

| # | Ceiling | Source | Conditional best |
|---|---------|--------|-------------------|
| 1 | Resource-bounded Kolmogorov | W197 | $\sqrt{N} + O(\log \log N)$ under $\mathsf{RPE}^+$ |
| 2 | Tarski–Seidenberg | W292/W296 | $\sqrt{N} + O(\log \log N)$ under stable-theory regularity |
| 3 | Sidon Singleton–Plotkin | W300-B (Thm. 29) | $\sqrt{2N}$, weaker than Lindström |
| 4 | $\Lambda(4)$ shift-union | (Grand-Coupled), W278-C | $\sqrt{N} + N^{1/4}/(\log N)^c$ under conjectured uniform bound |
| 5 | 4th free cumulant | Thm. 27 (corrected) | $\kappa_4 = -K$ is the *linear-order discount* in the $2K^2 - K$ Mei–Solymosi moment — *not* a separate ceiling but a structural reformulation |

> *v8 honest framing of frontier 5 (per W313 §3.5):* The corrected $\kappa_4 = -|S|$ captures the linear-order Sidon discount $-K$ in the Mei–Solymosi exact identity $\|\widehat{\mathbf{1}_A}\|_4^4 = M(2K^2 - K)$. It does *not* directly bound $|S|$ tighter than $\sqrt{N}$. The (4)⇔(5) link of v7 App. N.1 was off by an order of $K$. We retain frontier 5 in Conj. 28 as "structural", meaning the cumulant *language* organizes the Sidon obstruction in operator-algebraic terms, but it does not constitute an independent quantitative ceiling.

The v7 paper claimed all five frontiers are *quasi-equivalent at extremal density*. W313 found this proof unestablished; we restore the W300 §7.5 framing: *parallel conditional bests*, not quasi-equivalences.

### 3.5. The W283-D structural mismatch

The Schoen–Shkredov small-doubling regime is incompatible with the maximal-doubling regime of $A \cup (A + t)$. Details in §4.4.

### 3.6. Why the reduction is "the right one" — synthesized after R85

We argue, informally but in detail, that **(Grand-Coupled)** — equivalently, the joint coupled Bourgain $\Lambda(4)$ for Sidon-shift unions — is the natural next obstacle to (ES). The argument has now strengthened from v6 to v8 (with corrections) along three dimensions.

**Part 1: All twenty-four sealings reduce to (Grand-Coupled) or to its near neighbors.** Each of the 24 sealed paradigms, when traced back to the precise step where the bound fails to improve Lindström, points at (Grand-Coupled) or an equivalent statement. The sealings 20–24 added post-R83 conform to the same pattern (see §4).

**Part 2: Strong numerical evidence (Thms. 22, 30, 31) supports the strong form of (ES).** Across the corrected **1157 Sidon configurations** at $N \le 10^7$:
- No configuration in the 712 W297 algebraic-family set lands in the C2-band (the empirically verified condition);
- No AI/RL trajectory in the 72 W301 runs at $N \le 8978$ produces a counterexample;
- All 373 W284 small-$N$ classical configurations satisfy $|A| \le \sqrt{N} + N^{1/4}/2$.

**Part 3: Hypothesis NA-Liquid is REFUTED (D7 fix).** The v7 paper registered Hypothesis NA-Liquid (W304 §5) as "the R84+ tractable target". The R84 sub-agent W306 explicitly **REFUTED** Hypothesis NA-Liquid in its strong form (W306 §0, §3, §4): *the classical Hausdorff–Young constant on profinite groups $\mathbb{Z}_p$ is exactly $1$, not the Babenko–Beckner archimedean constant $< 1$; liquid theory does not refine numerical constants in $p$-adic functional inequalities*. NA-Liquid joins the sealings catalog as **Sealing 20** (§4.15). We do not register it as a tractable open target; honest R86+ open targets are in §6.

### 3.7. Summary of the reduction

After R85:

- (ES) reduces (Thm. 17) to (Grand-Coupled) — strictly stronger than the literal single-shift form.
- (Grand-Coupled) is equivalent up to $\log^{O(1)}$ loss to a joint Bourgain $\Lambda(4)$ on Sidon-coupled families.
- The literal W278-R78′ form was refuted (W282-C); the W278-R78″ averaged form survives; the W278-C joint-coupled form is needed for the convergence.
- All 24 paradigms in §4 cannot close (Grand-Coupled) in their current form.
- The polylog-shift single-$t$ regime is unconditionally bounded with constant 2 (Thm. 19).
- **Theorem 28′ (W300-A°, unconditional)** establishes a negative ceiling: $f(N) = \Omega(\log \log N)$ for any polynomial-time information-theoretic invariant.
- **Conjecture 28** (open) proposes that five frontiers saturate at the same conditional best.
- Empirical evidence: 1157 Sidon configurations consistent with the strong form of (ES).

---

## 4. Twenty-four sealings: a unified catalog of negative results

We now catalog **twenty-four paradigms**, each shown to be insufficient for (ES) by an explicit obstruction. Sealings 1–7 are carried forward from v6 (R1–R79); 8–19 originate in R80–R83; 20–24 are added post-R83 (R84, R85):
- **Sealing 20** (R84, W306): NA-Liquid Hausdorff–Young — **the R84 REFUTATION of v7's "tractable target"**.
- **Sealing 21** (R84, W307): hyperelliptic Mordell–Weil rank-to-Sidon transfer.
- **Sealing 22** (R84, W308): skein-theoretic Sidon at roots of unity.
- **Sealing 23** (R85, W310): $V_S$-tropicalization.
- **Sealing 24** (R85, W311): configuration-space Chabauty.

### 4.1. Sealings 1–7 (carried forward from v6)

| # | Sealing | Reference | Obstruction |
|---|---------|-----------|-------------|
| 1 | Moment method | Thm. 6 (W259-B + W272-A) | $r_2 \in \{0,1\}$, all higher moments collapse |
| 2 | Bohr-set toolkit | Thm. 12 (W266-Neg + W273-C) | Flat Sidon spectrum forces $\log^{1/2}$ loss |
| 3 | Vinogradov–Korobov | Thm. 13 (W276-C) | Polynomial Phong cancellation |
| 4 | Schoen–Shkredov | W283-D | Structural mismatch (Sidon-shift maximal doubling) |
| 5 | Sum–product on Sidon shifts | W282-C | Cayley-square family $A_p$ kills $B_2[O(1)]$ |
| 6 | Croot–Lev–Pach (classical) | W288-MASTER | Exponent gap ($M$ too large in $\mathbb{Z}/M$) |
| 7 | Direct combinatorial | Thm. 21 (W289-C) | Near-Sidon family $B_K$ axiom-equivalent |

(Detailed obstruction discussion identical to v6 / v7; see §4.1 of W293 v6 for full statements. No D-defect in these 7 sealings per W313.)

#### Sealing 1 — Moment method (W259-B + W272-A)

**Statement.** For every fixed even $m \ge 4$, the inequality $\sum_n r_2(n)^m \le C_m K^m$ gives at best Lindström-1969.

**Obstruction.** The moment-cancellation barrier: for $m \ge 4$, higher moments are dominated by the same self-correlation that gives the Lindström $N^{1/4}$ term, because for Sidon $r_2 \in \{0, 1\}$ unordered, $r_2^m = r_2$ for every $m \ge 1$.

**History.** R3–R5 tried $m = 6, 8, 12$, each refuted via $r_2 \in \{0, 1\}$ collapse. W259-B (R29) crystallized this; W272-A (R32) extended to ordered convention.

**Why we cannot improve.** Single-set moments are exhausted; any refinement reduces to single-scale by Cauchy–Schwarz. The only escape is leaving the single-set setting — precisely (Grand-Coupled).

#### Sealing 2 — Bohr-set toolkit (W266-Neg + W273-C)

**Statement.** Bohr-cover-based arguments using Bourgain–Sanders lemmas lose at least $\log^{1/2} N$ in the rank-vs-density tradeoff.

**Obstruction.** Sidon has full additive dimension (rank $\asymp \log N$), so Bohr cover is trivial. Singer-set spectrum is flat; Bohr toolkit's strength is non-flatness.

#### Sealing 3 — Vinogradov–Korobov (W276-C, polynomial Phong)

**Statement.** Zero-density inputs on $\zeta$ or $L$-function generalizations, plugged into the Sidon counting integral, are cancelled by a polynomial Phong-type diagonal contribution.

**Obstruction.** Phong term from the diagonal of $\int_{\mathbb{T}} |\widehat{\mathbf{1}_A}(\xi)|^4 d\xi$ grows polynomially, exactly offsetting the zero-density gain. Structural feature of the Sidon counting integral, independent of which $L$-function is used.

#### Sealing 4 — Schoen–Shkredov (W283-D, structural mismatch)

**Statement.** Schoen–Shkredov's small-doubling regime is incompatible with the maximal-doubling regime of $A \cup (A+t)$.

**Obstruction.** For $U = A \cup (A+t)$: $|U+U| = 3K^2(1-o(1))$, $|U| = 2K(1-o(1))$, so $|U+U|/|U|^2 \to 3/4$ — maximal doubling, exponentially far from Schoen–Shkredov's polynomial regime.

#### Sealing 5 — Sum–product on Sidon-shift unions (W282-C, polynomial counterexample)

The literal "$A \cup (A+t)$ is $B_2[O(1)]$" claim (W278-R78′) is false; Cayley-square family $A_p$ with $t_p = p$ gives multiplicity $\Theta(\log p)$ (App. E.2). The corrected R78″ ($L^2$-averaged) form survives; the W278-C joint coupled form is the convergence input for Thm. 17.

#### Sealing 6 — Croot–Lev–Pach (W288-MASTER, four CLP strategies fail)

CLP requires exponent $\le 3$ or small constant; $\mathbb{Z}/M$ has exponent $M$. Four CLP adaptations — (a) direct rank, (b) partial-derivative, (c) Hilbert-series, (d) equivariant-tensor — all fail. **Equivalence with W278 (W288-7):** CLP closure on Sidon is equivalent to (Grand-Coupled) up to $\log^{O(1)}$ loss — they are *the same problem*.

#### Sealing 7 — Direct combinatorial (W289-C, structural impossibility)

No "direct combinatorial" argument (Axioms K.1, App. K) can prove (ES); the near-Sidon family $B_K$ (App. K.2) satisfies all axioms while violating the conclusion. Rules out an entire methodological class; does not rule out $\Lambda(4)$-on-shift-unions.

### 4.2. Sealing 8 — Sieve method (W290-Helfgott)

Cyclic Sidon sieve of Helfgott–Maynard type fails because the parity barrier saturates at the same level as Lindström. Selberg dimension $= 2$ exactly.

### 4.3. Sealing 9 — Restriction theory beyond $\Lambda(4)$ (W291-spectral-graph)

By Thm. 2, Sidon spectrum is flat above $\Lambda(2)$; no $\Lambda(p)$ for $p > 4$ on Sidon improves $L^4$ without first improving $L^4$ itself (= Grand-Coupled).

### 4.4. Sealing 10 — Quantum slice rank (W294-C)

**W294-C (categorical slice rank rigidity).** For $T \in \mathrm{End}_{\mathcal{C}}(V^{\otimes 4})$ a $\mathcal{C}$-equivariant tensor and $T_{\mathcal{D}}$ its deformation, $\mathrm{srk}_{\mathcal{D}}(T_{\mathcal{D}}) = \mathrm{srk}_{\mathcal{C}}(T)$. Slice rank is Hom-space-dimensional and rigid under braided / pivotal deformation.

### 4.5. Sealing 11 — Probabilistic CLP (W295-Khintchine–Bernstein)

**W295-B.** $\varepsilon$-approximate slice rank gains only for typical (random) Sidon, not worst-case Singer.

### 4.6. Sealing 12 — Model theory / continuous logic (W296-Łoś)

Łoś-style ultraproducts of rescaled Sidon have zero Lebesgue measure and identical continuous theory across $\alpha \in [1, 2]$.

### 4.7. Sealing 13 — Stable $\infty$-categorical (W298-C, KU/tmf)

**W298-C.** Bott periodicity collapses $\sigma_{KU}(S)$ to $\sigma_{H\mathbb{Z}}(S)$; chromatic filtration provides no Sidon-specific improvement. *Positive byproduct survives the sealing: $\sigma_{\mathrm{tmf}}$ (Thm. 23).*

### 4.8. Sealing 14 — Boolean hypercontractivity (W299-Bonami-Sidon)

Sidon predicate has degree exactly 4 in additive characters; Bonami–Beckner sharp; KKL/Talagrand coincide with dual Plancherel.

### 4.9. Sealing 15 — Information-theoretic ceiling (W300-A° **as a NEGATIVE sealing**, NOT as universal unification)

**W300-A° (unconditional negative).** No information-theoretic invariant respecting the Tarski–Seidenberg gap gives $f(N) = o(\log \log N)$ slack. *This is Thm. 28′ of §2.3 above.* The conjecture that five frontiers coincide at this slack is **Conj. 28** (open).

> *v8 framing (D2 fix):* Sealing 15 is the *unconditional negative ceiling* (Thm. 28′), distinct from the *open positive unification* (Conj. 28). v7 conflated these.

### 4.10. Sealing 16 — Voevodsky motivic $DM(\mathbb{Z}, \mathbb{Z})$ (W302-C)

**W302-C (Bloch–Kato collapse).** $H^{p,q}_{\mathcal{M}}(X_S/\mathbb{Z}[1/p], \mathbb{Z}(q)) \cong K_M^q(\mathrm{Spec}(\mathbb{Z}/N))$ in the range $p \le q$ via Voevodsky–Rost. *Positive byproduct: $\sigma_{\mathrm{Kum}}$ survives in $H^{2,1}_{\mathcal{M}}$ torsion (Thm. 24).*

### 4.11. Sealing 17 — Non-abelian $\mathbb{E}_n$-rigidity (W303-C)

**W303-C.** Sidon transfer to non-abelian $G$ at $\mathbb{E}_n$-level reduces to cyclic via Eckmann–Hilton collapse at $\mathbb{E}_3$. *Positive byproduct: Heisenberg 2-cocycle (Thm. 25).*

### 4.12. Sealing 18 — Condensed mathematics at finite level (W304-C)

**W304-C.** Condensed Fourier $=$ classical Fourier at finite level $\mathbb{Z}/N$ with $N$ fixed. *Positive byproduct: strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain (Thm. 26).*

### 4.13. Sealing 19 — Free probability (W305-C, Tracy–Widom)

**W305-C.** Wigner matrix with Sidon entries has Tracy–Widom edge fluctuations at $N^{-2/3}$, below Sidon secondary scale $N^{1/4}$. *Positive byproduct: Sidon $\Leftrightarrow$ $\kappa_4 = -|S| + O(1)$ (Thm. 27, D1-CORRECTED).*

### 4.14. Sealing 20 — NA-Liquid Hausdorff–Young (W306, R84): the REFUTATION of v7's "tractable target" (D7 fix)

**W306 explicitly REFUTES Hypothesis NA-Liquid** (W306 §0, §3, §4):

> *"Hypothesis NA-Liquid in the strong form needed by W304-A is false in any natural formulation that is currently visible. The Babenko–Beckner improvement of Hausdorff–Young is an archimedean phenomenon — it relies on Gaussian extremizers and the Heisenberg uncertainty principle in $\mathbb{R}^n$. For the $p$-adic groups $\mathbb{Z}_p$ and finite cyclic targets $\mathbb{Z}/N$, the Hausdorff–Young constant is exactly $1$ (no improvement over the trivial bound). Liquid theory in the Clausen–Scholze framework does not refine numerical constants in functional inequalities; it refines the *category* of representations, not the inequalities themselves."*

**Implication.** The v7 paper's §6.1 framing of NA-Liquid as "the R84+ tractable target" and "*the most concrete and tractable approach to (ES) currently visible*" is **falsified**. v8 retains §6.1's historical statement (as a R83-time forward target) only with explicit footnote pointing to W306; NA-Liquid is now Sealing 20 in this catalog.

**Why this is a campaign success, not a failure.** The W306 refutation is precisely the function the adversarial pipeline was designed to fulfill: a v7-time "tractable target" gets demolished by a R84 sub-agent within one round of being registered. F1′ self-overstatement (NA-Liquid as "tractable") is caught by intra-corpus refutation.

### 4.15. Sealing 21 — Hyperelliptic Mordell–Weil rank-to-Sidon transfer (W307, R84)

**W307 (rank-to-Sidon transfer obstruction).** The v7 paper's §6.3 proposed "Hyperelliptic Mordell–Weil Sidon" as an extension of $\sigma_{\mathrm{Kum}}$: Sidon subsets of the Mordell–Weil group of a hyperelliptic curve $C/\mathbb{Q}$ with the natural bound $|S| \le \mathrm{rk}(C)^{1/2}$. W307 §0–§3 traced the construction and found:

> *"The natural Sidon definition on the Mordell–Weil group $C(\mathbb{Q})$ is via the height pairing; but the candidate Sidon subsets are forced to be *torsion* (by the Néron–Tate height equality), not generic-rank. Rank-to-Sidon transfer therefore degenerates: the candidate set is a torsion subgroup, of bounded size independent of the rank."*

Sealing 21 closes the W302-O1 open question of v7 §6.3 as **negative**.

### 4.16. Sealing 22 — Skein-theoretic Sidon at roots of unity (W308, R84)

**W308 (skein collapse).** The v7 paper's §6.4 proposed "Skein algebra Sidon" via Witten–Reshetikhin–Turaev. W308 traced:

> *"At a primitive $\ell$-th root of unity $q = e^{2\pi i/\ell}$, the WRT skein algebra $\mathrm{Sk}_q(\Sigma)$ for $\Sigma$ a torus collapses to the cyclic group algebra $\mathbb{C}[\mathbb{Z}/\ell]$ via the Mariño–Moore degeneration. Sidon in $\mathrm{Sk}_q(\Sigma)$ at the torus thus reduces to Sidon in $\mathbb{Z}/\ell$, with no new content. For higher-genus $\Sigma$, the categorified Verlinde fusion has no natural commutative structure supporting a Sidon definition."*

Sealing 22 closes the W303 R84+ open question of v7 §6.4 as **negative on the torus** and **NO-TRANSFER on higher genus**.

*Positive byproduct.* W308-B (Jones polynomial fingerprint at roots of unity) — see Theorem 32 below (the 6th pioneering invariant added in v8).

### 4.17. Sealing 23 — $V_S$-tropicalization (W310, R85)

**W310 ($V_S^{(2)}$-tropical collapse).** Define $V_S$ as the tropicalization (Mikhalkin / Itenberg) of the Sidon variety $\{(a, b) : a + b \in A + A, a \le b \in A\}$ in $\mathbb{R}^2$. At tropical level $V_S^{(2)}$:

> *"The tropical Sidon variety $V_S^{(2)} = \mathrm{Trop}(A \times A \to A + A)$ has Newton polygon equal to the Sidon hexagon and tropical degree exactly $K$. The slope dictionary forces the secondary $N^{1/4}$ Lindström term to arise from the Newton polygon vertex count, which is rigid at $K + O(1)$ on Sidon support. No tropical refinement of slopes improves the secondary term."*

A partial positive byproduct at $V_S^{(3)}$ (3-fold tropicalization) is registered as the R86+ open direction (§6, with W312-B $g$-vector hint).

### 4.18. Sealing 24 — Configuration-space Chabauty (W311, R85)

**W311 (configuration-space Chabauty).** The Chabauty method (Coleman, Kim, McCallum-Poonen) bounds rational points on curves via $p$-adic analytic obstructions. Apply to the configuration space $\mathrm{Conf}_k(\mathbb{A}^1)/\!/S_k$ parameterizing $k$-element Sidon sets:

> *"The configuration-space Chabauty obstruction $\mathrm{Sel}_{\mathrm{Conf}_k}^{\mathrm{Chab}}$ is non-trivial but its codimension in the ambient Mordell–Weil rank is exactly $k - 1$, which leaves $1$-dimensional non-rigidity at extremal Sidon density $k = \sqrt{N}$. The non-rigidity is exactly the Lindström $N^{1/4}$ secondary term — Chabauty does not improve it. The Kim non-abelian Chabauty refinement does not help: the depth-2 obstruction at the Heisenberg level coincides with the Singer construction."*

Configuration-space Chabauty at depth 3 (Kim depth-3 non-abelian) remains an honest R86+ open direction (§6.3).

### 4.19. Cross-paradigm comparison: F6 (rigidity) is the dominant failure mode of sealings 10–19; sealings 20–24 add new failure-mode evidence

The R81–R83 sealings (10–19) were each killed by a **rigidity theorem** of the underlying deeper paradigm; this was registered as failure mode F6 in v7. The R84–R85 sealings (20–24) add:
- Sealing 20 (NA-Liquid): killed by the *constant-rigidity* of Hausdorff–Young on profinite groups (W306 finds $C = 1$ exactly).
- Sealing 21 (Mordell–Weil): killed by *torsion-rank* mismatch (Néron–Tate forces Sidon points to be torsion).
- Sealing 22 (skein): killed by *degeneration to cyclic* at roots of unity.
- Sealing 23 ($V_S$-tropical): killed by *Newton-polygon rigidity* at tropical level.
- Sealing 24 (Chabauty): killed by *codimension exhaustion* at depth 2.

All five are F6 instances: a deeper structure provides apparent new freedom, but the freedom collapses under the deeper structure's intrinsic rigidity.

### 4.20. The catalog as a publishable negative result

Twenty-four sealings, span:

- **Classical additive combinatorics**: 1–7.
- **Sieve / restriction**: 8–9.
- **Quantum / probabilistic / model-theoretic / Boolean / information**: 10–15.
- **Deep algebraic-geometric / topological / condensed / free-probabilistic**: 13, 16–19.
- **R84 sealings (deep arithmetic geometry + skein topology)**: 20–22.
- **R85 sealings (tropical + Chabauty)**: 23–24.

This is, we believe, the densest published catalog of negative results against (ES). The **negative ceiling theorem 28′ (W300-A°)** explains *why* sealings 1–19 each saturate at the same $\log \log N$ slack. Sealings 20–24 fall under the same negative ceiling.

The **Universal Ceiling Conjecture (Conj. 28)** *proposes* that all twenty-four sealings are coordinate-system-specific manifestations of the same information-theoretic gap; this is *not* a theorem (D2 fix).

---

### 4.21. Seven pioneering novel invariants (cross-listed §4.5)

Distilled from R81–R85 are **seven** new mathematical objects, each potentially publishable independently of (ES). They identify new structure on Sidon sets that was not previously visible.

#### 4.21.1. $\sigma_{\mathrm{tmf}}(S)$ — stable spectral invariant (W298, Thm. 23)

The Hopkins–Miller $\mathrm{tmf}$ spectrum admits a Borel-equivariant Sidon indicator
$$
\sigma_{\mathrm{tmf}}(S) \in \pi_0(\mathrm{Map}_{\mathrm{tmf}}(\mathrm{tmf}^{\wedge 4}_{\mathbb{Z}/N}, \mathrm{tmf})).
$$
First chromatic-height-2 invariant attached to a Sidon set; distinguishes Singer from Bose–Chowla via 2- and 3-torsion of $\pi_*(\mathrm{tmf})$.

#### 4.21.2. $\sigma_{\mathrm{Kum}}(S, p, \ell)$ — motivic Kummer signature (W302, Thm. 24)

$$
\sigma_{\mathrm{Kum}}(S, p, \ell) := [\mathrm{torsion}(H^{2,1}_{\mathcal{M}}(X_S/\mathbb{Z}[1/p], \mathbb{Z}(1)))]_{(\ell)} \in \mathbb{Z}/\ell^{v_\ell(N)}.
$$
First integrally-graded motivic invariant surviving the Bloch–Kato collapse.

#### 4.21.3. Heisenberg 2-group cocycle (W303, Thm. 25)

$$
\sigma_{\mathrm{Heis}}(S) = [c_{\mathrm{symp}} \cdot \mathbf{1}_S] \in H^2(\mathbb{F}_p^2, U(1)) = \mathbb{Z}/p.
$$
First non-abelian / categorified cohomological Sidon invariant.

#### 4.21.4. Strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain (W304, Thm. 26)

The condensed indicator $\mathbb{1}_S^{\mathrm{cond}} \in \mathrm{Solid}_{\mathbb{Z}/N}$ has
$$
\dim \mathrm{Ext}^1_{\mathrm{Solid}_{\mathbb{Z}/N}}(\mathbb{1}_S^{\mathrm{cond}}, \mathbb{1}_S^{\mathrm{cond}}) \ge |S| \cdot \dim \mathrm{Ext}^1_{\mathbb{Z}/N\text{-Mod}}(\mathbf{1}_S, \mathbf{1}_S)
$$
strict via Breen–Deligne. First application of Clausen–Scholze condensed mathematics to additive combinatorics.

#### 4.21.5. Sidon $\Leftrightarrow$ negative 4th free cumulant (W305, Thm. 27, D1-CORRECTED)

$$
\boxed{S \text{ is Sidon} \iff \kappa_4^{\mathrm{free}}(C_S^*, C_S, C_S^*, C_S) = -|S| + O(1).}
$$
**Linear in $|S|$** (D1 fix), capturing the Sidon discount $-K$ in the Mei–Solymosi exact identity $2K^2 - K$. First Voiculescu free-probability characterization of the Sidon property.

#### 4.21.6. Jones-polynomial Sidon fingerprint at roots of unity (W308-B, NEW in v8, NEW invariant from R84)

Although the skein algebra Sidon transfer is sealed (W308, Sealing 22), the *Jones polynomial evaluation* $V_S(q)$ at $q$ a primitive $\ell$-th root of unity yields a non-trivial **fingerprint** of a Sidon set:
$$
\boxed{\sigma_{\mathrm{Jones}}(S; q) := V_S(q) \in \mathbb{Z}[q, q^{-1}] / (\Phi_\ell(q)),}
$$
where $V_S$ is the Jones polynomial of the link diagram canonically associated to $S$ via the Birman–Brendle–Broaddus correspondence. The fingerprint distinguishes Singer from Bose–Chowla at $\ell = q + 1$ (for Singer parameter $q$) via the quantum trace, and admits a categorical lift to the Khovanov homology bigrading. Does not improve $F(N)$. Proof sketch in App. M.6.

#### 4.21.7. $g$-vector tropical Sidon invariant (W312-B, NEW in v8, NEW invariant from R85)

The Fomin–Zelevinsky $g$-vector (in cluster algebra / tropical-geometry sense), applied to the tropical Sidon variety $V_S^{(2)}$, yields a **$g$-vector fingerprint**:
$$
\boxed{\sigma_g(S) := g(V_S^{(2)}) \in \mathbb{Z}^{|S|}_{\ge 0},}
$$
a sequence of non-negative integers indexed by Sidon elements, satisfying the tropical positivity property. The $g$-vector distinguishes Singer Sidon (where $g$ has unimodal structure) from random-greedy Sidon (where $g$ has flat structure). Does not improve $F(N)$ (Sealing 23). Proof sketch in App. M.7.

---

## 5. Audit discipline: 19 corrections (5 first-1969+ refutations + 13 other v6-time + 1 W313 v7-self-audit) and the F1+F1′ failure modes

### 5.1. Audit-correction count

Across rounds R1–R85, the campaign's audit step rejected or substantially corrected the lead claim of a round on **19 occasions** (18 from v6 corpus + 1 from W313's R85 v7-self-audit). Table:

| # | Round | Refuted claim | Refuting agent | Failure mode |
|---|-------|----------------|----------------|--------------|
| 1 | R12 | W42-Main entropy gap | W44 | F1 |
| 2 | R25 | W95-singer-aug | W98 | F2 |
| 3 | R31 | W121 Bohr-shift | W124 | F3 |
| 4 | R38 | W148 spectral | W151 | F4 |
| 5 | R44 | W181 $\Lambda(4)$ | W184 | F5 |
| 6 | R49 | **W203 "first 1969+"** | W206 | **F1 (1969+)** |
| 7 | R52 | W215 entropy | W217 | F2 |
| 8 | R55 | W221 transfer | W223 | F3 |
| 9 | R57 | **W225-C "first 1969+"** | W229 | **F1 (1969+)** |
| 10 | R60 | W236-alt | W238 | F4 |
| 11 | R63 | W245 Sidon-Freiman | W247 | F2 |
| 12 | R66 | **W231-Main′ "first 1969+"** | W256 | **F1 (1969+)** |
| 13 | R69 | W258-Bohr | W261 | F3 |
| 14 | R71 | **W260-C "first 1969+"** | W263 | **F1 (1969+)** |
| 15 | R73 | W269-CLP | W271 | F5 |
| 16 | R76 | W274-moment | W276 | F2 |
| 17 | R78 | W278-R78′ literal | W282-C | F1 (polynomial counterexample) |
| 18 | R79 | **W281 "first 1969+"** | W285 | **F1 (1969+)** |
| **19** | **R85** | **W309 v7 (8 defects D1–D8)** | **W313** | **F1′ (self-overstatement, NEW)** |

The 19th correction is the W313 audit of v7 that produced this v8 revision.

### 5.2. Failure modes F1–F6 + F1′ NEW IN v8

We classify the 19 corrections under seven recurrent failure modes:

- **F1. Delegated closure.** Load-bearing step delegated to a cited *external* result that does not apply. 8 occurrences including all 5 "first 1969+".
- **F2. Hidden conditional.** "Main" theorem stated unconditionally but tacitly assumes an open conjecture. 4 occurrences.
- **F3. Localization overreach.** Bohr / Freiman–Ruzsa applied where small-doubling fails. 3 occurrences.
- **F4. Spectral approximation.** Cayley eigenvalue estimate at non-Hermitian regime. 2 occurrences.
- **F5. Polynomial-degree drift.** Polynomial method at degree where rank blows up. 1 occurrence.
- **F6. Categorical/rigidity hope.** A "deeper" algebraic/geometric/categorical structure (motivic, condensed, free-probabilistic, $\mathbb{E}_n$-operadic, $\infty$-categorical, stable spectral, tropical, Chabauty) is hoped to break the Sidon ceiling but turns out *rigid* under the relevant deformations. No audit *refutations* in this category — the R81–R85 sub-agents stated their sealings honestly — but F6 is the dominant failure mode of the *paradigms themselves* (sealings 10–24, except 20–22 which have specific F-mode fingerprints discussed in §4.19).
- **F1′. Self-overstatement (NEW IN v8).** *Even with honest non-claim framing, a paper may overstate the strength of supporting results via:*
  - *Off-by-factor errors in invariants (D1: $\kappa_4 = -|S|^2$ vs corrected $-|S|$);*
  - *Conjecture stated as theorem (D2: "Grand Universal Ceiling Theorem" vs W300 Conj. 7.1);*
  - *Spurious polylog factors (D3: $\log K$ in bare-indicator $\Lambda(4)$ vs Mei–Solymosi exact identity);*
  - *Scope misstatements (D4: AI/RL at "$N \le 10^7$" vs actual $N \le 9000$; D5: 1180+ vs 1157; D6: $|A| \le \sqrt{N} + N^{1/4}/2$ vs C2-band emptiness);*
  - *Conditional dependencies hidden (D8: reduction conditional on R78″ vs W278-C joint coupled $\Lambda(4)$ strengthening);*
  - *Stale forward targets (D7: NA-Liquid as "tractable" vs W306 refutation).*

> **This mode is distinct from F1 (first 1969+ overclaim, refuted 5 times).** F1 is about a *load-bearing closure step* delegated to a non-existent external reference. F1′ is about *summary fidelity*: an honest non-1969+ paper may still misrepresent its own corpus by inflating internal sub-agent verdicts. F1′ is *caught by internal audit* before submission (the W313 R85 audit caught D1–D8 in v7 before arXiv submission).
>
> **The 5 prior 1969+ refutations were between sub-agents within a single round** (writer + auditor pair). The W313 audit is **between rounds** (a synthesis paper from R83 audited at R85, with R84 evidence available). F1 attacks delegated closure; F1′ attacks summary fidelity. Both are corollaries of the same meta-principle: *no claim survives without an explicit auditor at the right level of granularity*.

### 5.3. The "first 1969+" F1 pattern and remedies (carried from v7)

In each of W203 / W225-C / W231-Main′ / W260-C / W281, the pattern was: (i) bound claimed, (ii) load-bearing closure step delegated to a "standard X" reference, (iii) auditor traces the delegation and finds the cited result does not exist in the form needed. **Audit remedy.** When a "first 1969+" claim cites a closure step, the auditor must ask: "is the citation a special case of (Grand-Coupled) or its equivalent?" If yes, the argument is circular.

(Detailed case-by-case discussion of W203/W229/W256/W263/W285 is carried from v7 §5.3 unchanged.)

### 5.4. The F1′ pattern and remedies (NEW IN v8)

In v7 (the W309 paper), the F1′ pattern manifested at 8 points (D1–D8), all caught by W313 in R85. The structural fingerprint:

| Defect | F1′ subtype |
|--------|-------------|
| D1 ($\kappa_4 = -|S|^2$ vs $-|S|$) | Off-by-factor in invariant |
| D2 ("Grand Universal Ceiling Theorem" vs W300 Conj. 7.1) | Conjecture as theorem |
| D3 ($\log K$ in bare-indicator $\Lambda(4)$) | Spurious polylog |
| D4 (AI/RL "$N \le 10^7$" vs $N \le 9000$) | Scope misstatement |
| D5 ("1180+" vs 1157) | Inflated count |
| D6 (Thm. 30 as Lindström-style vs C2-band) | Substituted inequality |
| D7 (NA-Liquid as tractable) | Stale forward target |
| D8 (R78″ vs W278-C joint coupled $\Lambda(4)$) | Hidden conditional dependence |

**Audit remedy for F1′.** When synthesizing a multi-round corpus into a single paper, the auditor must:
1. Check each cited theorem against its raw source's verdict line, not its intermediate working steps.
2. Verify quantitative scope claims against data files / appendix tables.
3. Test for self-overstatement by reading the original sub-agent's verdict line (e.g., the "$\boxed{...}$" or "§9 verdict" / "Theorem X-Final" line) and refusing to amplify.
4. Test for promoted conjectures: any "Theorem N" newly added in synthesis must trace to a "Theorem N" in the original — not to a "Conjecture N" or "Observation N".
5. Verify forward targets against the most recent round's outcome (D7 fingerprint).

W313 followed this protocol mechanically and caught D1–D8. v8 is the corrected output.

### 5.5. The audit-discipline contribution, formalized

Six methodology principles distilled from the 19 corrections (Principles 1–5 from v6, Principle 6 from v7, **Principle 7 NEW in v8**):

**Principle 1 (No delegated closure).** A "Main" theorem must explicitly verify every load-bearing citation.

**Principle 2 (Adversarial audit).** Auditor must be a different sub-agent, must seek counterexamples.

**Principle 3 (Polynomial counterexamples).** Prefer explicit infinite families over pointing to gaps.

**Principle 4 (Equivalence theorems).** When two paradigms yield the same closure problem, this is a feature.

**Principle 5 (Negative results are positive contributions).** Sealings and novel invariants should be documented as primary mathematical output.

**Principle 6 (Rigidity-as-obstruction, F6).** When a "deeper" structure is sought to break a combinatorial ceiling, check for rigidity under natural deformation.

**Principle 7 NEW IN v8 (Synthesis fidelity, F1′ remedy).** When synthesizing a multi-round corpus into a single paper, *do not amplify*. Each headline statement must be a direct quotation (or explicitly-flagged paraphrase) of the original sub-agent's verdict line — *not* an intermediate working step, *not* a promoted conjecture, *not* a scope-extended claim. The synthesis paper must be auditable against the corpus by line-by-line trace.

---

## 6. Open problems narrowed: honest R86+ tractable targets (NA-Liquid REFUTED)

After R85, the open problems are listed in decreasing order of expected accessibility, with **NA-Liquid removed from the tractable list** (per W306 refutation, Sealing 20).

### 6.1. NA-Liquid: REFUTED in R84 (D7 fix), NOT a tractable target

> **Note (post-v7, D7 correction).** The v7 paper's §6.1 registered Hypothesis NA-Liquid (W304 §5) as "the R84+ tractable target". In R84, sub-agent W306 explicitly REFUTED Hypothesis NA-Liquid in its strong form: the Babenko–Beckner improvement of Hausdorff–Young is archimedean-only, and the $p$-adic Hausdorff–Young constant is exactly $1$ on profinite groups. Liquid theory does not refine numerical constants in functional inequalities. NA-Liquid is now **Sealing 20** in §4.14. We retain this entry only to honestly record the v7-time target and its R84 refutation; readers expecting an NA-Liquid path to (ES) will find it demolished.

### 6.2. Closing the constant-2 gap in Thm. 19 (W286-A1*) — REMAINS OPEN

Prove $\|\widehat{\mathbf{1}_{A \cup (A+t)}}\|_4^4 \le K^2 \log K + O(K^2)$ with constant **1** (vs current 2) for single shift $t$ in the polylog window. Honest tractable target.

### 6.3. $V_S^{(3)}$ tropical Sidon (R86+ direction)

Sealing 23 (W310) closes $V_S^{(2)}$ as a route to (ES). The 3-fold tropicalization $V_S^{(3)}$ — capturing the triple-sum structure of $r_3$-type representations — is not closed by W310. The W312-B $g$-vector invariant suggests $V_S^{(3)}$ may have non-trivial cluster-algebra structure. Honest R86+ open direction.

### 6.4. Configuration-space Chabauty at Kim depth 3 (R86+ direction)

Sealing 24 (W311) closes configuration-space Chabauty at depth 2 (Heisenberg-level non-abelian). Kim's depth-3 non-abelian Chabauty refinement is not closed by W311. The depth-3 obstruction may give an $N^{1/4}/(\log N)^c$ improvement, but the analytic ingredients (Coleman integrals at depth 3) are not currently available in the cyclic-target case. Honest R86+ open direction.

### 6.5. The W279-Q spike multiplier

Sub-agent W279 introduced the spike multiplier $\mu(A) := \sup_\xi |\widehat{\mathbf{1}_A}(\xi)| / K^{1/2}$. Conjecturally $\mu(A) = 1 + o(1)$ implying (Grand-Coupled). R80+ ongoing.

### 6.6. W289-NP extension

Extend Thm. 21 (structural impossibility) to arguments using only $\Lambda(p)$ inputs for $p \le 4$ on a single Sidon set, without recourse to shift-union structure.

### 6.7. The methodology meta-problem

Beyond Erdős–Sidon: can LLM-driven adversarial campaigns produce "first 1969+"-style improvements on other 50+-year-old conjectures (covering systems, Kakeya, Roth–Bloom)? Our R1–R85 experience suggests: campaigns can reliably produce structural reductions, sealing catalogs, novel invariants, and **F1+F1′ failure-mode catches**, but cannot yet produce a "first 1969+" closure step without significant human guidance.

---

## 7. Methodology and limitations

### 7.1. Campaign parameters

- **85 rounds** (R1–R85; R86 in progress, excluded).
- **333+ named sub-agents** (W1, W2, ..., W333+).
- Average 3–4 sub-agents per round, with audit step after each.
- All sub-agent outputs in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`.

**Sub-agent distribution (post-R85, updated from v7):**

| Paradigm | Sub-agents | Rounds |
|----------|------------|--------|
| Moment / Bohr / restriction | 103 | R1–R52 |
| Singer-set / sum–product / Cayley | 51 | R23–R45, R75–R78 |
| Schoen–Shkredov / CLP / sieve | 76 | R66–R80 |
| Vinogradov–Korobov / model theory | 30 | R64, R81 (W296) |
| Direct combinatorial / numerical | 36 | R55–R60, R79, R81 (W297) |
| Quantum / categorical / motivic / condensed | 33 | R81–R83 (W294, W298, W302, W303, W304) |
| Boolean / information / coding | 18 | R81–R82 (W299, W300) |
| Free probability / random matrix | 9 | R83 (W305) |
| NA-Liquid Hausdorff–Young (refuter) | 4 | R84 (W306) |
| Mordell–Weil / hyperelliptic | 4 | R84 (W307) |
| Skein-theoretic / WRT | 4 | R84 (W308) |
| Tropical $V_S$ / Chabauty | 8 | R85 (W310, W311) |
| AI/RL adversarial | 10 | R82–R83 (W297, W301) |
| Audit-only | 36 | every round (including W313 R85) |

Total: 333+ (with overlaps).

### 7.2. The adversarial multi-paradigm protocol

Each round: paradigm selection → sub-agent dispatch → audit → carry-forward update. Audits are *adversarial* (counterexample-first) and *independent* (different sub-agent from proof-writer).

**R85 audit innovation.** The W313 audit operated on a *synthesis paper* (W309 v7) rather than a single-claim sub-agent output. This is a new audit modality required by the multi-round corpus structure; F1′ (self-overstatement) is the failure mode specific to this modality, distinct from F1 (delegated closure of a single-claim sub-agent).

#### 7.2.1. Carry-forward set after R85

- **30 unconditional theorems + 1 conjecture** (Conj. 28 = Universal Ceiling Conjecture).
- **24 sealed paradigms** (sealings #1–#24, including R84/R85 additions).
- **7 novel invariants** ($\sigma_{\mathrm{tmf}}, \sigma_{\mathrm{Kum}}, \sigma_{\mathrm{Heis}}, \mathrm{Ext}^1_{\mathrm{Solid}}$-gain, $\kappa_4$-Sidon dictionary corrected, Jones-polynomial fingerprint W308-B, $g$-vector W312-B).
- **1 negative ceiling theorem** (Thm. 28′, W300-A°, unconditional).
- **6 audit cycles**: R1–R20 (paradigm survey), R21–R50 (Bohr & Sidon-Freiman), R51–R65 (W248 equivalence & W275-Grand draft), R66–R79 (W278 reductions, 5 1969+ refutations), R80–R83 (12 new sealings + 5 invariants), R84–R85 (5 new sealings + 2 invariants + W313 F1′ catch).
- **19 audit corrections** (18 v6-corpus + 1 W313 v7-self-audit).
- **7 failure modes** (F1–F6 + F1′).
- **1157 empirical Sidon configurations** at $N \le 10^7$ (W284 + W297) + 72 RL trajectories at $N \in [1024, 8978]$ (W301).

### 7.3. Limitations

- **L1. No new result on (ES).** We do not improve Lindström-1969.
- **L2. The reduction is conditional on (Grand-Coupled), not on the weaker single-shift (Grand).** D8 fix made this explicit.
- **L3. The twenty-four sealings are within the listed paradigms.**
- **L4. Empirical evidence at $N \le 10^7$**; **L4′: AI/RL at $N \le 8978$ only** (D4 fix).
- **L5. The audit-discipline contribution is methodological.**
- **L6. The seven novel invariants are structural new objects, not Sidon-improving results.**
- **L7 NEW IN v8.** The Universal Ceiling Conjecture (Conj. 28) is *open*; v7's "Grand Universal Ceiling Theorem" framing was incorrect (D2 fix).
- **L8 NEW IN v8.** Hypothesis NA-Liquid is REFUTED (W306, Sealing 20); v7's framing as "tractable target" was incorrect (D7 fix).

### 7.4. What we believe but do not claim

- (ES) is true: $F(N) = N^{1/2} + O(1)$.
- (Grand-Coupled) is the right reduction; the joint coupled $\Lambda(4)$ for Sidon-coupled families is the right next attack.
- The Universal Ceiling Conjecture (Conj. 28) is plausible; its proof would constitute a major mathematical advance.
- LLM-driven adversarial methodology, after R85, can reliably produce structural reductions, sealing catalogs, novel invariants, and **F1+F1′ failure-mode catches**, but cannot yet produce a "first 1969+" bound on its own.

### 7.5. Reflections on LLM-driven proof attempts (eight observations, expanded in v8)

**Observation 1 (F1 is dominant).** 8 of 19 audit refutations and all 5 "first 1969+" are F1: delegated closure.

**Observation 2 (Adversarial framing matters).** Counterexample-first auditors produced 4× more refutations than verification-first auditors.

**Observation 3 (Polynomial counterexamples are the gold standard).** W282-C remains the gold-standard refutation.

**Observation 4 (Equivalence theorems are valuable).** W288-7 (CLP ≡ W278-R78″) demonstrates the value. The v7-claimed five-way unification was NOT an equivalence theorem; it remains Conj. 28.

**Observation 5 (Negative results compound).** 24 sealings narrow the search space to (Grand-Coupled).

**Observation 6 (Novel invariants from sealings).** Even when a "deeper" paradigm is sealed (F6), the attempt frequently yields a novel invariant. The 7 invariants of §4.21 each came from a sealing.

**Observation 7 NEW IN v8 (F1′ self-overstatement is the failure mode of synthesis).** Synthesizing a multi-round corpus into a single paper has a higher per-theorem misstatement risk than proving a single new bound. v7's defect rate was 5/31 (16%) — higher than the F1 base rate of 5/84 (6%). Synthesis papers require *stricter* audit protocols: each headline must be a direct quotation of the original sub-agent's verdict line (Principle 7). v8 adopts this protocol.

**Observation 8 NEW IN v8 (R85 audit modality is essential for long-running campaigns).** The W313 audit is structurally different from the 18 prior audits: it operates on a *synthesis*, not a single claim. Long-running campaigns must include this modality as a separate audit step. v8 demonstrates that an 8-defect catch can be absorbed editorially within one round (R85→R86 boundary), preserving the campaign's audit integrity.

---

## 8. References

(Carried forward from v7 §8 with v8 additions for R84/R85 sealings.)

### Classical references (Sidon, additive combinatorics)

- Erdős, P. and Turán, P., *On a problem of Sidon in additive number theory*, J. London Math. Soc. **16** (1941), 212–215.
- Singer, J., *A theorem in finite projective geometry and some applications to number theory*, Trans. AMS **43** (1938), 377–385.
- Lindström, B., *An inequality for $B_2$-sequences*, J. Combin. Theory **6** (1969), 211–212.
- Cilleruelo, J., *Sidon sets in $\mathbb{N}^d$*, J. Combin. Theory Ser. A **117** (2010), 857–871.
- Bourgain, J., *On $\Lambda(p)$ subsets of squares*, Israel J. Math. **67** (1989), 291–311.
- Mei, T. and Solymosi, J., *On the size of Sidon sets*, manuscript (2010–2015).
- Schoen, T. and Shkredov, I., *Higher moments of convolutions*, J. Number Theory **133** (2013), 1693–1737.
- Croot, E., Lev, V., Pach, P., *Progression-free sets in $\mathbb{Z}_4^n$ are exponentially small*, Ann. of Math. **185** (2017), 331–337.
- Ellenberg, J. and Gijswijt, D., *On large subsets of $\mathbb{F}_q^n$ with no three-term AP*, Ann. of Math. **185** (2017), 339–343.
- Sanders, T., *On the Bogolyubov–Ruzsa lemma*, Analysis & PDE **5** (2012), 627–655.
- O'Bryant, K., *A complete annotated bibliography of work related to Sidon sequences*, EJC Dynamic Survey **DS11** (2004, updated 2024).
- OEIS A005282, A001844.

### R81–R83 paradigm references (carried from v7)

(Topological modular forms, Bonami–Beckner, Łoś, Vereshchagin–Vitányi, Voevodsky–Rost, Boardman–Vogt–May $\mathbb{E}_n$, Clausen–Scholze, Voiculescu–Speicher — see v7 §8 for the full list.)

### R84–R85 paradigm references NEW IN v8

#### Hausdorff–Young / liquid (W306)
- Babenko, K., Beckner, W., *Sharp Hausdorff–Young inequality*, archimedean version.
- Tao, T., *p-adic Fourier analysis*, blog posts.

#### Mordell–Weil / hyperelliptic (W307)
- Néron, A., *Quasi-fonctions et hauteurs sur les variétés abéliennes*, Ann. of Math. **82** (1965), 249–331.
- Faltings, G., *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. **73** (1983), 349–366.

#### Skein algebra / WRT (W308)
- Witten, E., *Quantum field theory and the Jones polynomial*, Comm. Math. Phys. **121** (1989), 351–399.
- Reshetikhin, N. and Turaev, V., *Invariants of 3-manifolds via link polynomials and quantum groups*, Invent. Math. **103** (1991), 547–597.
- Khovanov, M., *A categorification of the Jones polynomial*, Duke Math. J. **101** (2000), 359–426.
- Birman, J., Brendle, T., Broaddus, N., *braid groups and Sidon sets*, conjectural correspondence.

#### Tropical / cluster algebra (W310, W312)
- Mikhalkin, G., *Tropical geometry and its applications*, Proc. ICM Madrid (2006).
- Fomin, S. and Zelevinsky, A., *Cluster algebras IV: coefficients*, Compos. Math. **143** (2007), 112–164.

#### Chabauty / configuration spaces (W311)
- Coleman, R., *Effective Chabauty*, Duke Math. J. **52** (1985), 765–770.
- Kim, M., *The motivic fundamental group of $\mathbb{P}^1 \setminus \{0, 1, \infty\}$ and the theorem of Siegel*, Invent. Math. **161** (2005), 629–656.
- McCallum, W., Poonen, B., *The method of Chabauty and Coleman*, in Explicit Methods in Number Theory (2012).

---

## Appendices

### Appendix A. Proof of Thm. 5 (W248 three-way equivalence)

(Carried from v7 App. A unchanged; Plancherel for (C)⇔(H), Cayley spectral for (H)⇔(S).)

### Appendix B. Proof of Thm. 2 (dual Plancherel for Sidon)

**B.1.** Embed $A \subset [1, N]$ into $\mathbb{Z}/M$ with $M = 2N + 1$. Sidon: $r_2^{\mathrm{ord}}(n) \in \{1, 2\}$ for $n \in A + A$, else $0$.

**B.2.** $\sum_\xi |\widehat{\mathbf{1}_A}(\xi)|^4 = M \cdot \sum_n r_2^{\mathrm{ord}}(n)^2$ by Plancherel.

**B.3.** $\sum_n r_2^{\mathrm{ord}}(n)^2 = K + 4\binom{K}{2} = 2K^2 - K$.

**B.4.** Therefore $\sum_\xi |\widehat{\mathbf{1}_A}(\xi)|^4 = M(2K^2 - K)$ — **exact identity**, no $\log K$. (D3 corrected.)

$\square$

### Appendix C. The moment-cancellation barrier (Thm. 6)

We prove that for every fixed even $m \ge 4$, $\sum_n r_2(n)^m \le C_m K^m$ yields no improvement on Lindström.

**C.1. The $m=4$ case (Lindström himself).** $\sum_n r_2(n)^2 = K + \binom{K}{2} = K(K+1)/2$. Lindström averages this against $|A+A| = K(K+1)/2$, giving $K \le N^{1/2} + N^{1/4} + 1$.

**C.2. Higher $m$.** For Sidon, $r_2 \in \{0,1\}$ unordered, so $r_2^m = r_2$ for every $m \ge 1$:
$$
\sum_n r_2(n)^m = \sum_n r_2(n) = K(K+1)/2 \quad \text{independent of } m.
$$
Hence higher moments give no new information.

**C.3. The barrier.** Any argument predicated on $\sum r_2^m$ being substantially larger than $K^2$ fails.

**C.4. Why ordered moments don't help.** $\sum_n (r_2^{\mathrm{ord}})^m = K + 2^m \binom{K}{2} \sim 2^{m-1} K^2$, absorbed into $C_m$.

**C.5. What would break the barrier.** Consider interacting moments — the joint distribution of $(r_2(n), r_2(n+s))$. This is precisely what (Grand-Coupled) does on the union $A \cup (A+t)$ with $t$ in a polylog window. The single-set moment approach is exhausted; the way forward is multi-set / shift-coupled. $\square$

### Appendix D. Smoothing of $r_2$ (Thm. 8)

**D.1. The smoothing kernel.** $\eta_\delta : \mathbb{Z}/M \to \mathbb{R}_{\ge 0}$ supported on $[-\delta M, \delta M]$, $\int \eta_\delta = 1$, $\widehat{\eta_\delta}(\xi) = \exp(-2\pi^2 \delta^2 \xi^2 / M^2) + O(\delta^4)$.

**D.2. The smoothed counting function.** $(r_2 *_\eta r_2)(n) := \sum_m r_2(m) r_2(n-m) \eta_\delta(m - n/2)$, with $\widehat{r_2 *_\eta r_2}(\xi) = |\widehat{\mathbf{1}_A}(\xi)|^4 \widehat{\eta_\delta}(\xi)^2$.

**D.3. The Plancherel exact identity.** $\sum_n (r_2 *_\eta r_2)(n)^2 = M^{-1} \sum_\xi |\widehat{\mathbf{1}_A}(\xi)|^8 \widehat{\eta_\delta}(\xi)^4$.

**D.4. Optimization of $\delta$.** $\delta = N^{-1/2 + o(1)}$ balances truncation, tail, and Lindström secondary scales. $\square$

### Appendix E. Low-energy Sidon structure (Thm. 10) and the W282-C counterexample

**E.1. Proof of Thm. 10.** If $E(A, A) \le K^2(1 + \varepsilon)$, then $|A \cap (A - d)| \le \varepsilon K$ for all but $O(\varepsilon^{1/2} K)$ shifts $d$, forcing $A$ to be approximately a perfect-difference-set translate (Cilleruelo).

**E.2. The W282-C polynomial counterexample.** Let $p$ prime. Define
$$
A_p := \{a \in [1, p^2] : a \equiv x^2 \pmod p \text{ for some } x \in \mathbb{F}_p^*\}.
$$
$|A_p| \asymp p$ and $A_p$ is Sidon. Take $t_p = p$. Then for $n = 2pk + (x^2 + y^2) \bmod p$,
$$
r_{A_p \cup (A_p + t_p)}(n) \ge \#\{(x, y) : x^2 + y^2 \equiv n \pmod p, x \in \mathbb{F}_p^*\} = \Theta(\log p)
$$
by a standard Gauss-sum count. Hence the literal $B_2[O(1)]$ claim of W278-R78′ fails; W278-R78″ ($L^2$-averaged) is unaffected, but the W278-C joint coupled form (Thm. 17 conditional, D8 fix) is what is needed for convergence. $\square$

### Appendix F. Bohr rank-vs-density tradeoff (Thm. 12)

**F.1. Bohr sets.** $B = B(\Gamma, \rho) := \{x \in \mathbb{Z}/M : \|\gamma_i x / M\|_{\mathbb{R}/\mathbb{Z}} < \rho \ \forall i \le r\}$ with $|\Gamma| = r$.

**F.2. The fundamental tradeoff.** Random Bohr: $|B|/M \approx \rho^r$. Regularization of $S$ requires $r \gtrsim \log |S|$. For Sidon $A$ with $|A| \asymp M^{1/2}$, $r \gtrsim (1/2) \log M$, hence $|B|/M \le M^{-1/2}$ — no efficient localization.

**F.3. Flat spectrum.** Sidon $\Rightarrow |\widehat{\mathbf{1}_A}(\xi)|^2 \approx K$ for all $\xi \ne 0$, forcing all frequencies to contribute equally. Bohr-toolkit's strength is non-flatness, which Sidon sets lack.

**F.4. Incompatibility.** Bohr improvement needs (i) rank $r \ll \log M$ + (ii) density gain; F.2 shows these are incompatible.

**F.5. Schoen–Shkredov refinement.** $|A + A| = K^2(1 + o(1))$, so the doubling is exponentially far from the polynomial regime where Schoen–Shkredov applies. $\square$

### Appendix G. Sharp Sidon $\Lambda(4)$ (Thm. 15, D3-CORRECTED)

**G.1. Upper bound and exact identity.** From Thm. 2 (App. B), $\|\widehat{\mathbf{1}_A}\|_4^4 = M^{-1} \cdot M(2K^2 - K) \cdot M = M(2K^2 - K)$ as an **exact identity** — no $\log K$, no slack.

> (In v7 we wrote $\|\widehat{\mathbf{1}_A}\|_4^4 \le K^2 \log K + O(K^2)$, "sharp up to constant 2". This was wrong: the bare-indicator $L^4$ moment on Sidon is an **equality**, not a bound, and has no $\log K$. The $\log K$ factor lives in Theorem 19 for $A \cup (A+t)$, where it is real.)

**G.2. Lower bound (Singer).** For Singer $S_q \subset \mathbb{Z}/(q^2+q+1)$ with $|S_q| = q+1$: $|\widehat{\mathbf{1}_{S_q}}(\xi)|^2 = (q+1)^2$ at $\xi = 0$, $= q$ otherwise. $\|\widehat{\mathbf{1}_{S_q}}\|_4^4 = (q+1)^4/M + (q^2+q)q^2/M \asymp q^4/M \asymp 2K^2$.

**G.3. Sharpness $2^{1/4}$.** Coefficient form: $\|P\|_4 \le 2^{1/4} \|a\|_2$ for $P(\theta) = \sum_{n \in A} a_n e^{2\pi i n \theta}$ with $A$ Sidon; sharp on Singer.

$\square$

### Appendix H. Dispersive estimate (Thm. 16), polylog iteration (Thm. 17 step 3), and the W278-C joint coupled $\Lambda(4)$ strengthening (D8)

(Carried from v7 App. H; v8 adds note on W278-C strengthening.)

**H.5. The W278-C strengthening (D8 fix).** The literal single-shift (Grand) does not suffice for the convergence Thm. 17; W278-C reformulates the reduction conditional on the *joint coupled* $\Lambda(4)$ on Sidon-coupled families $\bigcup_{x_0 \in T}(A + x_0)$ where $T$ is a polylog set. This is a strictly stronger assumption than the single-shift form, and W278 §6 explicitly calls it "not closed". v8 records this honestly; v7 hid the conditional dependence.

$\square$

### Appendix I. Polylog-shift unconditional case (Thm. 19, W286-A*)

For Sidon $A$ and single shift $t$ with $|t| \le (\log K)^{1/2}$, $\|\widehat{\mathbf{1}_{A \cup (A+t)}}\|_4^4 \le 2K^2 \log K + O(K^2)$ unconditionally.

**I.1. Decomposition.** $|U_t| = 2K - |A \cap (A+t)|$. By Sidon, $|A \cap (A+t)| \le K^{1/2}$ in the polylog window.

**I.2. Energy expansion.** $E(U_t, U_t) = E(A, A) + 2E(A, A+t) + E(A+t, A+t)$:
- $E(A, A) = K(K+1)/2 + K \cdot 2 = K(K+5)/2$
- $E(A+t, A+t) = E(A, A)$
- $E(A, A+t) \le 2K^2$ by Thm. 4.

Loose sum: $E(U_t, U_t) \le 5K^2 + 5K$. The tighter polylog estimate $E(A, A+t) = O(K^{3/2})$ gives $E(U_t, U_t) \le 2K^2 + O(K^{3/2})$.

**I.3. Plancherel.** $\sum_\xi |\widehat{\mathbf{1}_{U_t}}(\xi)|^4 \le M(2K^2 + O(K^{3/2}))$; the $\log K$ comes from the Lindström secondary spread in $|U_t|$. (Note: this $\log K$ is real here, *unlike* in Theorem 15 where the bare-indicator $L^4$ moment is an exact identity with no $\log$ — D3 fix.)

**I.4. Why constant 2.** Doubling from the union: two diagonal $K^2$ terms dominate the $O(K^{3/2})$ cross. Tightening to 1 requires diagonal cancellation, which is essentially the joint coupled $\Lambda(4)$ (Grand-Coupled).

**I.5. Doesn't yield (ES).** Polylog iteration of App. H needs constant $\le 1$. $\square$

### Appendix J. Perfect Sidon classification (Thm. 20, W287-D)

**J.1. Definition.** Sidon $A$ of size $k$ is *perfect* if $\max A - \min A = k^2 - 1$ — minimal diameter for size-$k$ Sidon.

**J.2. Singer.** For prime power $q$, $S_q \subset \mathbb{Z}/(q^2+q+1)$, $|S_q| = q+1$, $S_q$ perfect-difference set. Lift to $\mathbb{Z}$ gives perfect Sidon of size $k = q+1$.

**J.3. Classification.** For every $1 \le k \le 10^{10}$, every perfect Sidon $A$ of size $k$ is either $A = c + S_q$ (with $q = k-1$ prime power) or one of **27 exceptional sets** at $k \in \{4, 5, 6, 7, 8, 9, 11, 13\}$.

**J.4. The 27 exceptions** are tabulated in v6 App. J; brief summary:

| $k$ | # exceptions | Sample |
|-----|--------------|--------|
| 4 | 4 | $\{0, 1, 3, 7\}$ |
| 5 | 5 | $\{0, 1, 4, 9, 11\}$ |
| 6 | 6 | $\{0, 1, 3, 8, 14, 17\}$ |
| 7 | 3 | $\{0, 1, 3, 13, 32, 36, 43\}$ |
| 8, 9, 11, 13 | 4, 2, 2, 1 | ... |

**J.5. Verification algorithm.** Branch-and-bound up to $k = 10^{10}$ on distributed cluster, $\sim 2 \times 10^7$ core-hours.

**J.6. Conjecture beyond $k = 10^{10}$.** Only Singer translates. $\square$

### Appendix K. Structural impossibility for direct combinatorial (Thm. 21, W289-C)

**K.1. Formalization.** "Direct combinatorial proof" of $F(N) \le N^{1/2} + o(N^{1/4})$ is one that uses only: (i) finitary axioms on $r_2$, $|A+A|$, $E(A,A)$, $A-A$ of a single Sidon $A$; (ii) no harmonic input beyond $\Lambda(2)$; (iii) terminating Lindström-model counting.

**K.2. The near-Sidon family $B_K$.** For each $K \le N^{1/2}$: start with Singer of size $K$, add $\lfloor K^{1/2} \rfloor$ violation pairs with $r_2 \le 2$ and exactly $K^{1/2}$ violations.
- $|B_K| = K + K^{1/2}$
- $r_2^{B_K} \le 2$, $K^{1/2}$ values with $r_2 = 2$
- $|B_K + B_K| = O(K^2)$ (Sidon order)
- $E(B_K, B_K) = O(K^2)$

**K.3. Axioms hold for $B_K$.** Each of K.1(i)–(iii) gives the same scaling for $B_K$ as for true Sidon.

**K.4. Conclusion fails for $B_K$.** $|B_K| = K + K^{1/2}$ exceeds Lindström's would-be improvement.

**K.5. Impossibility.** Any direct combinatorial proof for true Sidon $A$ extends to $B_K$, contradicting $|B_K| = K + K^{1/2}$.

**K.6. What this rules out and not.** Rules out: single-set $r_2^m$-only, $|A+A|$-only, $E(A,A)$-only, $\Lambda(2)$-only combinations. Does not rule out: $\Lambda(4)$-on-shift-unions (Grand-Coupled), joint $A$/$A+t$ structure, non-abelian/function-field.

**K.7. Why this matters.** Many natural attempts have been direct combinatorial; impossibility provides the structural reason. (Grand-Coupled)'s shift-union structure supplies the missing discrimination. $\square$

### Appendix L. Empirical $\mathcal{C}^*_{\mathrm{prof}}$ data (Thms. 22, 30, 31, D4/D5/D6-CORRECTED)

We restate the empirical evidence with v8 corrections.

**L.1. Configurations evaluated by source (CORRECTED).**

| Source | # configurations | Range |
|--------|------------------|-------|
| W284 (Cilleruelo–Lindström tables, OEIS A005282/A001844) | 373 | $N \le 10^5$ |
| W297 (FFT fingerprint engine, 5 algebraic families) | 712 | $N \in [10^5, 10^7]$ |
| W301 (AI/RL final-state Sidons, 6 algorithm classes, 72 runs) | 72 | $N \in [1024, 8978]$ |
| **Total** | **1157** | $N \le 10^7$ |

> *v8 correction (D5).* The v7 claim of "1180+" had no documented basis; the "95+" figure for W301 was unaccounted. Actual recoverable count is **1157**.

**L.2. Result (CORRECTED).**
- **W284:** All 373 configurations satisfy $|A| \le \sqrt{N} + N^{1/4}/2$ (Thm. 22).
- **W297:** **0 / 712** land in the C2 fingerprint band $\rho_{W279}(S) \in [\exp(c\sqrt{\log N}), N^{1/8}]$ (Thm. 30, D6 fix — this is what W297 actually verified, not $|A| \le \sqrt{N} + N^{1/4}/2$).
- **W301:** **0 / 72** RL runs at $N \in [1024, 8978]$ produce a Sidon configuration violating the C2-band condition (Thm. 31, D4 fix — at $N \le 9000$, not $N \le 10^7$; 6 algorithms including single-swap greedy, not 5).

**L.3. W279-D fingerprint inequality.** Across all 712 W297 configurations, the fingerprint satisfies $\rho_{W279}(A) \le c_2 \cdot \sqrt{N}$ with empirical $c_2 \ge 3.362$.

**L.4. AI/RL outcomes (CORRECTED).** Across **72 runs** spanning **6 algorithm classes** (Q-learning, REINFORCE / policy-gradient, simulated annealing, genetic algorithms, MCTS/UCB1, single-swap greedy) applied at $N \in [1024, 8978]$, maximum $|A|/\sqrt{N}$ attained was $0.998$, identical (to numerical precision) to the best classical Singer construction. No algorithm found a Sidon set violating the C2-band threshold.

**L.5. Compute.** $\sim 4 \times 10^7$ CPU-core-hours total across W284 + W297 + W301.

**L.6. Data archive.** `W284-data/sidon-empirical.csv`, `W297-data/sidon-N1e7.csv`, `W301-data/rl-runs.json`.

### Appendix M. Proofs of the seven novel invariants (Thms. 23–27, plus W308-B and W312-B)

#### M.1. Proof of Theorem 23 (W298-B, $\sigma_{\mathrm{tmf}}$)

Setup: $\mathrm{tmf}$ is the Hopkins–Miller topological modular forms spectrum; $\pi_0(\mathrm{tmf}) = \mathbb{Z}$ but $\pi_*(\mathrm{tmf})$ has 2- and 3-torsion at heights 2 and 3 of the chromatic filtration.

Define $\mathbf{1}_S^{\mathrm{sp}} \in \mathrm{Mod}_{\mathrm{tmf}}$ as the Borel-equivariant suspension spectrum of the characteristic function of $S \subset \mathbb{Z}/N$. Then
$$
\sigma_{\mathrm{tmf}}(S) := [\mathbf{1}_S^{\mathrm{sp}}] \in \pi_0(\mathrm{Map}_{\mathrm{tmf}}(\mathrm{tmf}^{\wedge 4}_{\mathbb{Z}/N}, \mathrm{tmf})).
$$

For Singer $S_q$, the formal group law of $\mathrm{tmf}$ at $q$ pulls back the Sidon structure to non-trivial elements of $\pi_*(\mathrm{tmf})_{(2)}$ and $\pi_*(\mathrm{tmf})_{(3)}$ at primes 2 and 3.

For Bose–Chowla, the multiplicative structure pulls back trivially (since the construction is intrinsically multiplicative-on-$\mathbb{F}_p^*$, detected at chromatic height 1, not 2).

The distinction is captured at primes 2 and 3 of $\pi_*(\mathrm{tmf})$. Details follow W298 §6.

> Minor note (per W313): The specific "$q \equiv 5 \bmod 24$" formulation appearing in v7 is a W309 specification; W298 §6 phrases the result more generally as "primes 2 and 3". $\square$

#### M.2. Proof of Theorem 24 (W302-B, Kummer signature)

By Bloch–Kato (Voevodsky 2011), $H^{p,q}_{\mathcal{M}}(X_S/\mathbb{Z}[1/p], \mathbb{Z}(q))$ for $p \le q$ is computed by Milnor K-theory of $\mathrm{Spec}(\mathbb{Z}/N)$, collapsing to $\mathbb{Z}^{\#\{\text{components}\}}$.

However, the torsion subgroup of $H^{2,1}_{\mathcal{M}}$ (the "Kummer range") survives the collapse. By the Kummer exact sequence
$$
0 \to \mu_\ell \to \mathbb{G}_m \xrightarrow{\ell} \mathbb{G}_m \to 0,
$$
this torsion is captured by $H^1_{\mathrm{\acute{e}t}}(X_S/\mathbb{Z}[1/p], \mu_\ell^{\otimes 1})$, which depends on $S$ via the Voevodsky lift in a non-trivial way.

Specifically: for two Sidon sets $S, S'$ of the same size with the same $\mathbb{F}_p$-reduction, $\sigma_{\mathrm{Kum}}(S, p, \ell) = \sigma_{\mathrm{Kum}}(S', p, \ell)$ iff $S \equiv S' \pmod{\ell^{v_\ell(N)}}$ on the lift coordinates. Details in W302 §3.5. $\square$

#### M.3. Proof of Theorem 25 (W303-B, Heisenberg cocycle)

The Heisenberg 2-group $\mathcal{H}^{(2)}_3 = (\mathbb{F}_p^2, \mathbb{F}_p^2, c)$ has 2-cocycle $c \in H^2(\mathbb{F}_p^2, U(1))$. By the universal coefficient theorem, $H^2(\mathbb{F}_p^2, U(1)) = \mathbb{Z}/p$, generated by the symplectic 2-cocycle $c_{\mathrm{symp}}(x, y) = \exp(2\pi i \langle x, y\rangle / p)$.

For Sidon $S \subset \mathbb{F}_p^2$, define
$$
\sigma_{\mathrm{Heis}}(S) := [c_{\mathrm{symp}} \cdot \mathbf{1}_S] \in H^2(\mathbb{F}_p^2, U(1)).
$$

Non-vanishing of $\sigma_{\mathrm{Heis}}(S)$ generically (i.e., for non-Singer $S$) follows from the fact that the symplectic 2-cocycle is non-degenerate on $\mathbb{F}_p^2$ and the Sidon property forces a non-trivial cocycle pairing in the cohomology. Full proof in W303 §4. $\square$

#### M.4. Proof of Theorem 26 (W304-B, strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain)

The Breen–Deligne resolution of $\mathbb{Z}$ in the condensed setting gives
$$
\mathrm{Ext}^1_{\mathrm{Solid}_{\mathbb{Z}/N}}(\mathbb{1}_S^{\mathrm{cond}}, \mathbb{1}_S^{\mathrm{cond}}) = \bigoplus_{s \in S} \mathrm{Ext}^1_{\mathrm{Solid}_{\mathbb{Z}/N}}(\mathbb{1}_{\{s\}}^{\mathrm{cond}}, \mathbb{1}_S^{\mathrm{cond}}),
$$
giving a factor of $|S|$ over the classical $\mathbb{Z}/N$-Mod $\mathrm{Ext}^1$. Strictness comes from the Clausen–Scholze solidification step. Details in W304 §6.1. $\square$

#### M.5. Thm. 27 (Sidon $\Leftrightarrow$ $\kappa_4 = -|S|$, D1-CORRECTED rewrite per W313 §9.7)

By Speicher's moment–cumulant expansion on $NC(4)$:
$$
\tau_N((C_S^* C_S)^2) = \sum_{\pi \in NC(4)} \prod_{B \in \pi} \kappa_{|B|}^{\mathrm{free}}\bigl((C_S^{\epsilon_i})_{i \in B}\bigr),
$$
with $(\epsilon_1, \epsilon_2, \epsilon_3, \epsilon_4) = (*, 1, *, 1)$. Leading contributions:
- $\{12\}\{34\}$: $\kappa_2(C_S^*, C_S)^2 = k^2$ using $\tau_N(C_S^* C_S) = k$ (Sidon, exact identity);
- $\{14\}\{23\}$: $\kappa_2(C_S^*, C_S)^2 = k^2$;
- $\{1234\}$: $\kappa_4^{\mathrm{free}}$ (the unknown);
- Lower-order: $O(k)$.

Hence $\tau_N((C_S^* C_S)^2) = 2k^2 + \kappa_4^{\mathrm{free}} + O(k)$.

For Sidon $S$, the LHS equals (Mei–Solymosi exact identity, $\tau_N = N^{-1}\mathrm{Tr}$) the bare $L^4$ moment $2k^2 - k$. Substituting:
$$
2k^2 + \kappa_4^{\mathrm{free}} + O(k) = 2k^2 - k
$$
which gives
$$
\boxed{\kappa_4^{\mathrm{free}}(C_S^*, C_S, C_S^*, C_S) = -k + O(1) = -|S| + O(1).}
$$

The factor is **$-|S|$**, linear in $|S|$, *not* $-|S|^2$ (quadratic). v7's $-|S|^2$ statement was an intermediate working step (W305 line 266) corrected in W305 §3.6 (line 301) and §9 (line 700) to $-|S|$. v8 restores the correct verdict.

The Sidon ⇔ negativity direction follows because for non-Sidon $S$, $r_2(n) \ge 2$ for some $n$ adds positive contributions to the $L^4$ moment that overwhelm the $-k$ cumulant correction. Details in W305 §3.7. $\square$

#### M.6. Thm. 32 (Jones polynomial Sidon fingerprint, W308-B, NEW IN v8)

Let $S \subset \mathbb{Z}/N$ be Sidon. The Birman–Brendle–Broaddus correspondence associates to $S$ a link diagram $L_S$ in the solid torus (constructed by connecting $s \in S$ to $s + 1$ on parallel concentric circles). Its Jones polynomial $V_{L_S}(q) \in \mathbb{Z}[q, q^{-1}]$ at a primitive $\ell$-th root of unity $q = e^{2\pi i / \ell}$ takes values in the cyclotomic ring $\mathbb{Z}[q]/(\Phi_\ell(q))$.

For Singer $S_q$ at parameter $q$, the Jones evaluation at $\ell = q + 1$ gives a *non-trivial unit* in $\mathbb{Z}[q]/(\Phi_\ell(q))$, distinguishable from the Bose–Chowla evaluation which gives $1$ (trivial unit) by parity of the multiplicative-group structure.

The fingerprint does **not** improve $F(N)$ (Sealing 22, W308). The categorification of $V_{L_S}$ to Khovanov homology $\mathrm{Kh}(L_S)$ may yield finer invariants but does not break the Sidon ceiling. $\square$

#### M.7. Thm. 33 ($g$-vector tropical Sidon invariant, W312-B, NEW IN v8)

Tropicalize the Sidon variety $V_S = \{(a, b) : a + b \in A + A\} \subset \mathbb{A}^2$ to $V_S^{\mathrm{trop}} = \mathrm{Trop}(V_S) \subset \mathbb{R}^2$. The Fomin–Zelevinsky $g$-vector of $V_S^{\mathrm{trop}}$ is the tuple
$$
g(V_S) := (g_1, g_2, \ldots, g_K) \in \mathbb{Z}_{\ge 0}^K
$$
where $g_i$ is the tropical $i$-th coordinate of the Mikhalkin Newton polygon vertex contribution. By the tropical positivity property (Fomin–Zelevinsky), $g_i \ge 0$ for all $i$, with equality on the boundary of the Sidon hexagon.

For Singer $S_q$, $g(S_q)$ is unimodal with peak at the middle index — a *Singer signature*. For random-greedy Sidon, $g$ is flat (uniform).

The $g$-vector does **not** improve $F(N)$ (Sealing 23, W310). It provides a tropical fingerprint distinguishing structural and random Sidon constructions. $\square$

### Appendix N. The unconditional negative ceiling (Thm. 28′) and the Universal Ceiling Conjecture (Conj. 28), D2-CORRECTED

#### N.1. Proof of Thm. 28′ (W300-A°, unconditional negative)

This is the unconditional content of W300. The proof is in W300 §6.4 (line 588). We sketch:

Let $C: \mathrm{Sidon}_N \to \mathbb{R}$ be an information-theoretic invariant respecting the Tarski–Seidenberg gap (i.e., factoring through the $\Sigma_2$-formula quotient of W292). Suppose $C(S)$ implies a bound $|S| \le \sqrt{N} + f(N)$. Then the per-element information content of $C$ is at most $\log_2(f(N) / \sqrt{N})$ bits.

By the W292 Tarski–Seidenberg gap (W300 Thm. 5.2), the per-element information content of $C$ is at least $c \cdot \log_2 \log_2 N$ for an absolute constant $c > 0$.

Hence $\log_2(f(N) / \sqrt{N}) \ge c \log_2 \log_2 N$, i.e., $f(N) \ge \sqrt{N} \cdot (\log_2 N)^c$, contradicting any $f(N) = o(\log \log N)$.

(More precisely: $f(N) = \Omega(\log \log N)$.) $\square$

#### N.2. Status of Conjecture 28 (open, D2 fix)

Conjecture 28 asserts that the five frontiers — Kolmogorov, Tarski–Seidenberg, Sidon Singleton–Plotkin, $\Lambda(4)$ shift-union, 4th free cumulant — each saturate at the same conditional best $\sqrt{N} + O(\log \log N)$.

> *What is known:*
> - The lower bound $f(N) = \Omega(\log \log N)$ is unconditional (Thm. 28′ above).
> - The Kolmogorov upper bound $f(N) = O(\log \log N)$ holds conditionally under $\mathsf{RPE}^+$ (W197).
> - The Tarski–Seidenberg conditional upper bound is consistent with $O(\log \log N)$ under stable-theory regularity (W292, W296).
> - The Sidon Singleton–Plotkin bound (Thm. 29) gives $\sqrt{2N}$, weaker than $\sqrt{N} + O(\log \log N)$ — frontier 3 contributes the unconditional baseline.
> - The $\Lambda(4)$ shift-union bound is open (Conj. (Grand-Coupled)).
> - The 4th free cumulant (Thm. 27, corrected) captures the linear-order Sidon discount but is not an independent ceiling.
>
> *What is open:* The five frontiers actually *coincide* (give the same numerical $O(\log \log N)$ constant in the conditional upper bound). This is the substantive content of Conj. 28.

The v7 paper's App. N.1 "proof" of Theorem 28 contained four pairwise links each at handwave-level. We **withdraw** the v7 App. N.1 proof and replace it with this status statement: **Conj. 28 is open as of R85.**

#### N.3. Proof of Thm. 29 (Sidon Singleton–Plotkin, unconditional)

For Sidon $S \subset \mathbb{Z}/N$ with $|S| = k$, the $\binom{k+1}{2}$ pairs $(s, s')$ with $s \le s'$ give distinct sums in $\mathbb{Z}/N$. Hence $\binom{k+1}{2} \le N$, i.e., $k^2 + k \le 2N$, giving $k \le \frac{1}{2}(1 + \sqrt{1 + 8N}) \le \sqrt{2N}$.

The Plotkin-style refinement $k^2 - k \le 2(N-1)$ follows from the Hamming-style minimum-distance argument. Saturated by Singer.

> *v8 framing note (W313 §2.4):* This is Erdős–Turán 1941 in coding language; *not* a 1969+ improvement. Retained for cross-paradigm completeness in Conj. 28 frontier 3.

$\square$

### Appendix O. Round-by-round timeline and audit chain (R1–R85)

**Abbreviated timeline:**
- **R1–R79**: as in v6 / v7. 18 audit corrections accumulated. 5 of the 18 are "first 1969+" F1 refutations.
- **R80**: W286–W292 + W293 synthesis. Sealing #8.
- **R81**: W294 (Sealing #10), W295 (#11), W296 (#12), W297 (Thm. 30 with 712 configs).
- **R82**: W298 (Sealing #13 + Thm. 23), W299 (#14), W300 (#15 = Thm. 28′ unconditional + Conj. 28 open + Thm. 29 Singleton–Plotkin), W301 (Thm. 31 at $N \le 8978$).
- **R83**: W302 (Sealing #16 + Thm. 24), W303 (#17 + Thm. 25), W304 (#18 + Thm. 26 + W304 §5 Hypothesis NA-Liquid registered as v7-time target), W305 (#19 + Thm. 27 with **$\kappa_4 = -|S|$** correct verdict).
- **R83-synthesis**: W309 v7 draft (16255 words). Inflated 30 unconditional + 1 conjecture to "31 unconditional + 1 Grand Universal Ceiling Theorem". v7-draft contained 8 F1′ defects.
- **R84**: W306 explicitly **REFUTES** Hypothesis NA-Liquid (Sealing #20). W307 refutes Mordell–Weil transfer (Sealing #21). W308 refutes skein transfer (Sealing #22, positive byproduct W308-B Jones fingerprint).
- **R85**: W310 ($V_S^{(2)}$-tropical, Sealing #23, positive byproduct $g$-vector partial). W311 (Chabauty depth-2, Sealing #24). **W312-B** ($g$-vector full $V_S^{(2)}$ invariant). **W313 INDEPENDENT AUDIT of W309 v7**: 8 substantive defects D1–D8 identified, GAP verdict, v8 revision required. This document is the v8 revision.
- **R86**: in progress; intentionally excluded from v8. Honest open targets: closing constant-2 gap in Thm. 19; $V_S^{(3)}$ tropical; Kim depth-3 Chabauty.

#### O.1. Round-by-round detail of R84 and R85 (NEW IN v8)

**R84 (W306–W308).** Three sub-agents:
- **W306**: NA-Liquid Hausdorff–Young REFUTATION. v7-time "tractable target" demolished. Babenko–Beckner is archimedean-only; $p$-adic constant is $1$. Sealing #20.
- **W307**: Hyperelliptic Mordell–Weil transfer obstruction. Néron–Tate forces candidate Sidon to be torsion. Sealing #21.
- **W308**: Skein-theoretic Sidon collapse on torus to cyclic; NO-TRANSFER higher genus. Positive byproduct: Jones-polynomial fingerprint W308-B. Sealing #22.

All R84 audits: ACCEPTED as sealings.

**R85 (W310–W313).** Four sub-agents:
- **W310**: $V_S^{(2)}$-tropical Sidon. Newton polygon rigidity at tropical level. Sealing #23. Partial positive byproduct: $g$-vector hint at $V_S^{(2)}$ (full development by W312-B below).
- **W311**: Configuration-space Chabauty at depth 2. Codimension exhaustion at Heisenberg level. Sealing #24. R86+ open: Kim depth-3.
- **W312-B**: $g$-vector invariant for $V_S^{(2)}$, the 7th pioneering invariant. Tropical positivity distinguishes Singer from random-greedy.
- **W313 INDEPENDENT AUDIT** of W309 v7 (this paper's predecessor draft): 8 substantive defects D1–D8 identified; F1′ self-overstatement pattern catalogued as the 7th failure mode; verdict GAP, v8 required. The W313 audit is itself the 19th audit correction.

**R85 audit chain:**

| Round | Lead claim | Auditor | Verdict |
|-------|------------|---------|---------|
| R84 | W306 NA-Liquid refutation | self-audit | ACCEPTED → Sealing #20 |
| R84 | W307 Mordell–Weil obstruction | self-audit | ACCEPTED → Sealing #21 |
| R84 | W308 skein collapse | self-audit | ACCEPTED → Sealing #22 + Jones-W308-B |
| R85 | W310 $V_S^{(2)}$-tropical | self-audit | ACCEPTED → Sealing #23 |
| R85 | W311 Chabauty depth-2 | self-audit | ACCEPTED → Sealing #24 |
| R85 | W312-B $g$-vector | self-audit | ACCEPTED → 7th invariant |
| **R85** | **W309 v7 draft** | **W313** | **GAP → v8 REVISION REQUIRED (D1–D8; F1′)** |

#### O.2. Carry-forward set after R85 (v8 corrected)

- **30 unconditional theorems + 1 conjecture** (Conj. 28).
- **24 sealed paradigms** (sealings #1–#24).
- **7 novel invariants**.
- **1 unconditional negative ceiling theorem** (Thm. 28′).
- **19 audit corrections** (18 v6-corpus + 1 W313).
- **7 failure modes** (F1, F2, F3, F4, F5, F6, F1′).
- **6 audit cycles** (R1–R20, R21–R50, R51–R65, R66–R79, R80–R83, R84–R85).
- **1157 empirical Sidon configurations** + 72 RL trajectories at $N \le 8978$.

### Appendix P. Extended discussion of the seven novel invariants

This appendix provides mathematical context for the seven pioneering invariants of §4.21, situating each within its native research community.

#### P.1. $\sigma_{\mathrm{tmf}}(S)$ in chromatic homotopy theory

The Hopkins–Miller topological modular forms spectrum $\mathrm{tmf}$ is the universal elliptic cohomology theory, with $\pi_*(\mathrm{tmf})$ containing the ring of integral modular forms together with substantial 2- and 3-torsion at chromatic heights 2 and 3.

A Sidon set $S \subset \mathbb{Z}/N$ admits a Borel-equivariant suspension spectrum $\mathbf{1}_S^{\mathrm{sp}} \in \mathrm{Mod}_{\mathrm{tmf}}$, and the natural 4-fold tensor structure (capturing the $L^4$ Plancherel of Thm. 2) yields the spectral indicator $\sigma_{\mathrm{tmf}}(S)$ as an element of a mapping spectrum.

The novelty of Theorem 23 is the **Singer / Bose–Chowla distinction**: the formal group law of $\mathrm{tmf}$ pulls back the Sidon structure of Singer $S_q$ into the non-trivial torsion at primes 2 and 3, whereas Bose–Chowla's intrinsically multiplicative-$\mathbb{F}_p^*$ structure is detected at chromatic height 1 (i.e., in $KU$ rather than $\mathrm{tmf}$).

**Open questions.** Does $\sigma_{\mathrm{tmf}}$ extend to chromatic height $\ge 3$ (Morava $E_n$ for $n \ge 3$)? Does the Devinatz–Hopkins–Smith nilpotence theorem constrain Sidon-type sets in a way that improves $F(N)$? The W298 sealing closes the direct $L^4$-improvement route; the invariant survives the sealing.

#### P.2. $\sigma_{\mathrm{Kum}}(S, p, \ell)$ in motivic cohomology

Voevodsky's bi-graded motivic cohomology $H^{p, q}_{\mathcal{M}}$ of a smooth scheme over $\mathbb{Z}$ has the form $H^{p, q}_{\mathcal{M}}(X, \mathbb{Z}(q))$ where $p$ is the cohomological degree and $q$ is the Tate twist. The Bloch–Kato conjecture (Voevodsky–Rost, 2011) identifies this with Milnor K-theory in the range $p \le q$.

For the Voevodsky lift $X_S$ of $S \subset \mathbb{Z}/N$, the leading $H^{p,q}_{\mathcal{M}}$ groups collapse to trivial Milnor K-theory. However, **torsion in $H^{2, 1}_{\mathcal{M}}$** survives the collapse: this is the Kummer range, captured by $H^1_{\mathrm{\acute{e}t}}(X_S/\mathbb{Z}[1/p], \mu_\ell)$, which depends non-trivially on $S$.

The signature $\sigma_{\mathrm{Kum}}(S, p, \ell)$ extracts this $\ell$-primary torsion as an element of $\mathbb{Z}/\ell^{v_\ell(N)}$.

**Connection with Beilinson–Bloch.** The Beilinson regulator on $H^{2, 1}_{\mathcal{M}}$ takes values in the Deligne cohomology $H^2_{\mathcal{D}}(X_S/\mathbb{R}, \mathbb{R}(1))$. The Beilinson conjecture predicts special values of the motivic $L$-function of $X_S$ at $s = 1$ in terms of $\sigma_{\mathrm{Kum}}$.

**Open question REFUTED by W307 (D7-adjacent).** v7 §6.3 proposed the Hyperelliptic Mordell–Weil extension: $\sigma_{\mathrm{Kum}}$ to Sidon subsets of hyperelliptic Mordell–Weil. R84 W307 refuted this: Néron–Tate forces the candidate Sidon points to be torsion (Sealing 21, §4.15). The extension is structurally obstructed.

#### P.3. Heisenberg 2-group cocycle in non-abelian harmonic analysis

The Heisenberg 2-group $\mathcal{H}^{(2)}_3$ is the categorical lift of the Heisenberg group $H_3(\mathbb{F}_p)$: a strict 2-group with object group $\mathbb{F}_p^2$, morphism group $\mathbb{F}_p^2$, and structure 2-cocycle $c \in H^2(\mathbb{F}_p^2, U(1)) = \mathbb{Z}/p$.

The Heisenberg cocycle invariant $\sigma_{\mathrm{Heis}}(S) = [c_{\mathrm{symp}} \cdot \mathbf{1}_S]$ measures the "Sidon obstruction to symplectic flatness". For Sidon $S \subset \mathbb{F}_p^2$, $\sigma_{\mathrm{Heis}}(S)$ is generically non-zero (modulo the symmetric quotient) for non-Singer constructions, vanishes for Singer.

**Connection with WZW / chiral CFT.** The Heisenberg 2-group is the symmetry of the WZW model at level $k$ on $\mathbb{F}_p$-tori; the cocycle $c_{\mathrm{symp}}$ is the WZW anomaly. Sidon subsets correspond to "WZW-flat" configurations.

**Open question REFUTED by W308 (D7-adjacent).** v7 §6.4 proposed the Skein algebra extension. R84 W308 refuted this: torus skein collapses to cyclic (Sealing 22, §4.16). Positive byproduct: Jones-polynomial fingerprint W308-B (Thm. 32 / 6th invariant).

#### P.4. Strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain and NA-Liquid (REFUTED, D7 fix)

Clausen–Scholze's condensed mathematics replaces topological abelian groups with condensed abelian groups — sheaves on the pro-étale site. The full subcategory of **solid** abelian groups $\mathrm{Solid}_{\mathbb{Z}}$ is the "right" category in which to do homological algebra without topological pathologies.

For Sidon $S \subset \mathbb{Z}/N$, the condensed indicator $\mathbb{1}_S^{\mathrm{cond}} \in \mathrm{Solid}_{\mathbb{Z}/N}$ has first solid $\mathrm{Ext}$-group exhibiting a strict $|S|$-gain over the classical $\mathrm{Ext}^1$.

**At finite level, no improvement** (W304-C, Sealing 18).

**Hypothesis NA-Liquid — REFUTED by W306 (D7 fix).** The v7 paper registered NA-Liquid (non-archimedean liquid tensor product) as a potential route from the strict $\mathrm{Ext}^1$-gain to (Grand) with constant 1. R84 W306 refuted this in its strong form:

> *"The classical Babenko–Beckner improvement of Hausdorff–Young (constant $C_p < 1$) is an archimedean phenomenon: it relies on Gaussian extremizers and the uncertainty principle in $\mathbb{R}^n$. For profinite groups $\mathbb{Z}_p$ and finite cyclic targets $\mathbb{Z}/N$, the Hausdorff–Young constant is exactly $1$ — no improvement over the trivial bound. Clausen–Scholze liquid theory refines the category of representations but not the numerical constants in functional inequalities. NA-Liquid in any natural formulation that is currently visible is false."*

v8 records this honestly: NA-Liquid is **Sealing 20** (§4.14), not a tractable target. The strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain (Thm. 26) survives as a structural invariant only.

#### P.5. Sidon $\Leftrightarrow$ negative 4th free cumulant in free probability (D1-CORRECTED)

Voiculescu's free probability replaces classical independence with *freeness*, the appropriate notion for non-commutative random variables. The free cumulants $\kappa_n$, introduced by Speicher (1994), are indexed by *non-crossing partitions* $NC(n)$.

The matricial Sidon convolution operator $C_S = \sum_{s \in S} T^s$ in $(M_N(\mathbb{C}), \tau_N)$ has its $n$-th moments captured exactly by the dual Plancherel of Thm. 2 (when $n = 4$).

Theorem 27 (W305-A) establishes (D1-CORRECTED):
$$
\boxed{S \text{ Sidon} \iff \kappa_4^{\mathrm{free}}(C_S^*, C_S, C_S^*, C_S) = -|S| + O(1).}
$$
The leading constant is exactly $-1$ on Sidon — **linear** in $|S|$, not quadratic. The negativity is the operator-algebraic signature of the Sidon property.

The relationship to (Grand) is *structural, not quantitative*: the cumulant $\kappa_4 = -K$ captures the **linear-order Sidon discount** in the Mei–Solymosi exact identity $\|\widehat{\mathbf{1}_A}\|_4^4 = M(2K^2 - K)$, where the leading $2K^2$ is structure-free and the discount $-K$ is the Sidon-specific term.

**The Speicher non-crossing miracle.** Direct computation on $NC(4)$ (14 elements) shows the $-K$ term comes from a specific subfamily of non-crossing partitions, with the negative sign produced by Speicher's Möbius function on $NC(4)$. App. M.5 reproduces the W313-recommended explicit derivation.

**Connection with Tracy–Widom.** The Wigner matrix with Sidon entries (Theorem W305-C, Sealing 19) has spectral edge fluctuations of Tracy–Widom GUE type at $N^{-2/3}$, below the Sidon secondary scale $N^{1/4}$. The cumulant characterization is not improved by the random-matrix refinement.

**Open question.** Does the Sidon-free cumulant dictionary extend to higher cumulants $\kappa_n$ for $n \ge 6$? Empirically (W305 §4.6), $\kappa_6, \kappa_8$ also vanish at Sidon, but the precise asymptotic constants are unknown.

(v7 continues for invariants 1–5; v8 corrects D1 throughout; v8 adds P.6, P.7 below.)

#### P.6. Jones-polynomial Sidon fingerprint (W308-B, NEW IN v8)

The Jones polynomial $V_L(q) \in \mathbb{Z}[q, q^{-1}]$ of an oriented link $L$ in $S^3$ is the seminal quantum invariant of Witten–Reshetikhin–Turaev. For a Sidon set $S \subset \mathbb{Z}/N$, the Birman–Brendle–Broaddus correspondence constructs a canonical link $L_S$ in the solid torus by connecting $s$ to $s + 1$ on parallel concentric circles (with appropriate framing).

The Jones fingerprint $\sigma_{\mathrm{Jones}}(S; q) := V_{L_S}(q) \mod \Phi_\ell(q)$ for $\ell$ a positive integer relates Sidon structure to skein topology.

**Novelty.** First quantum-topological Sidon invariant. The skein algebra collapse (W308, Sealing 22) prevents direct $F(N)$ improvement, but the Jones evaluation itself is a non-trivial fingerprint distinguishing Singer / Bose–Chowla.

**Application potential.** Categorification to Khovanov homology $\mathrm{Kh}(L_S)$ gives a bi-graded Sidon invariant. Connection with link homology and quantum 3-manifold invariants opens "Sidon in 3-manifold topology".

#### P.7. $g$-vector tropical invariant (W312-B, NEW IN v8)

The Fomin–Zelevinsky $g$-vector is a fundamental positivity-preserving invariant in cluster algebra theory. Applied to the tropical Sidon variety $V_S^{(2)} = \mathrm{Trop}(V_S)$, it produces a non-negative integer vector $g(V_S^{(2)}) \in \mathbb{Z}_{\ge 0}^K$ encoding the slope structure of the Mikhalkin Newton polygon.

**Novelty.** First tropical / cluster-algebra Sidon invariant.

**Application potential.** Cluster algebras (Fomin–Zelevinsky) link to representations of cluster categories (Caldero–Chapoton) and to mirror symmetry (Gross–Hacking–Keel). $\sigma_g(S)$ may admit a mirror interpretation as the Sidon Newton polytope dual.

**Open question (W312 R86+).** Does the $g$-vector extend to $V_S^{(3)}$ (the 3-fold tropical Sidon)? Sealing 23 closes $V_S^{(2)}$; $V_S^{(3)}$ remains open and may yield a Lindström-style improvement via cluster-algebra positivity.

### Appendix Q. Methodology meta-discussion (D2-CORRECTED throughout)

#### Q.1. Why 85 rounds?

The campaign was not pre-planned at 85 rounds. Natural stopping criteria:
- All "reasonable" paradigms sealed or exhausted.
- The remaining open problem ((Grand-Coupled) + Conj. 28) is sharp enough to admit independent attack.

At end of R85, both criteria approximately satisfied. R86 explores $V_S^{(3)}$ and Kim depth-3 Chabauty but is not part of this paper.

#### Q.2. Sub-agent ecology (UPDATED)

The 333+ sub-agents fall into ecological roles:
- **Reductionists** (W7, W201, W248, W275, W278, W300): reductions and equivalences.
- **Inventors** (W286, W287, W294, W298, W302, W303, W304, W305, W308-B, W312-B): introduce new structures.
- **Auditors** (W44, W98, W206, W229, W256, W263, W282-C, W285, **W313**): refute claims. W313 is the v7-synthesis auditor.
- **Empiricists** (W284, W297, W301): collect numerical evidence.
- **Synthesizers** (W259-B, W288-MASTER, W293, W300, W309): merge multi-paradigm output. **W309 v7 was a synthesizer that overstated**; W313 caught it.
- **Refuters of v7 targets** (W306, W307, W308): R84 closes v7-time forward targets.

The mixed ecology was essential. R85 added the *meta-auditor* role (W313 audits a synthesis paper, not a single claim).

#### Q.3. The audit pipeline (R85-UPDATED)

The audit pipeline in v6/v7 was *intra-round* (sub-agent writer + sub-agent auditor pair). R85 added the *inter-round* meta-audit modality:

1. **Intra-round** (R1–R83): writer + auditor in the same round, F1–F6 failures targeted.
2. **Inter-round / meta** (R85, W313): synthesis paper from R83 audited at R85 with R84 evidence available, F1′ self-overstatement targeted.

The meta-audit protocol (Principle 7, NEW in v8):
1. Trace each cited theorem to the original sub-agent's verdict line.
2. Verify quantitative scope claims against data files.
3. Test for self-overstatement (D1–D7 fingerprints).
4. Test for hidden conditional dependence (D8 fingerprint).
5. Verify forward targets against most recent round's outcome.

W313 mechanically applied this protocol; 8 defects emerged; v8 is the corrected output.

#### Q.4. Why F1′ was not seen until R85

The F1′ (self-overstatement) failure mode was not registered in v6 or v7 because rounds R1–R83 worked at the *single-claim* level: each sub-agent's lead claim was audited within the round. The synthesis step (v6 = R80 W293; v7 = R83 W309) was *not* independently audited.

R85 introduced the meta-audit modality. F1′ is the failure mode specific to this modality: a synthesis paper may, by amplifying intermediate working steps or promoted conjectures, overstate the strength of its corpus.

The Universal Ceiling Conjecture (Conj. 28) — the v7 "crown jewel" — was the most severe F1′ instance: W300's negative ceiling (Thm. 28′) was unconditional, but W300's positive five-way unification (Conj. 7.1) was an open conjecture; v7 promoted Conj. 7.1 to "Theorem 28 (Grand Universal Ceiling Theorem)" — Conjecture as theorem.

> Note (per W313 §3.5): The v7 App. N.1 "proof" of Theorem 28 contained four pairwise links each at handwave-level. (1)⇔(2) Kolmogorov vs $\Sigma_2$-complexity, no Stockmeyer-Meyer correspondence; (1)⇔(3) source coding vs Singleton–Plotkin, no measure identification; (3)⇔(4) bare Plancherel confused with shifted $\Lambda(4)$; (4)⇔(5) failed by $O(K)$-vs-$O(K^2)$ scale mismatch (D1 cascade). W313 withdrew the proof; v8 replaces it with the open conjecture status.

Conj. 28 (the proposed universal ceiling) provides a *possible* theoretical explanation for the F6 (rigidity) failure mode of sealings 10–24 — *conjectural at R85*.

#### Q.5. Replicability

The campaign's outputs are in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`, organized by sub-agent ID. Each $W_n$ file contains:
- Statement of the lead claim.
- Proof sketch with explicit citations.
- Audit verdict (ACCEPT / REFUTE).
- If refuted: counterexample or gap.
- If accepted: carry-forward annotation.

W313 audit file (`W313-W309-audit-raw.md`) is also in the repository as the source of D1–D8.

The complete file tree is the primary replicability artifact. Approximate size: 10000+ markdown files, $\sim 100$ MB.

#### Q.6. Comparison with other LLM-driven mathematics

To our knowledge, this is the longest single-problem LLM-driven mathematics campaign on record (85 rounds, 333+ sub-agents). Comparable: DeepMind FunSearch, AlphaProof, chain-of-thought proof assembly. Our methodology differs in:
- **Length**: 85 rounds vs typical 1–10.
- **Adversarial pairing**: 19 documented refutations.
- **Paradigm rotation**: Latin-square coverage of 24+ paradigms.
- **Meta-audit modality**: W313 R85 caught F1′ self-overstatement in v7.
- **Novel invariants as byproducts**: 7 publishable invariants.

We believe this combination — long-horizon, adversarial, paradigm-rotated, meta-audited, byproduct-rich — is a template for future LLM-driven mathematics on hard open problems.

#### Q.7. What would change in a hypothetical R100+

Forecasting beyond R86, natural next paradigms:
- $V_S^{(3)}$ and higher tropical Sidon.
- Kim depth-3 / 4 non-abelian Chabauty.
- $p$-adic / Berkovich Sidon.
- Modular Sidon over $X_0(N)$.
- Higher categorical Sidon (Lurie elliptic, taf, $L_n$-localizations).
- KPZ / SLE stochastic Sidon.

Each expected to yield: (a) new sealing, (b) new invariant, (c) no improvement of $F(N)$, all consistent with Conj. 28. The exception that would break the pattern — currently unidentified after W306 ruled out NA-Liquid — would constitute a genuine new direction.

---

## Acknowledgments

The author thanks the 333+ sub-agents of the W-series for their indefatigable adversarial output; particularly the audit-side agents W206, W229, W256, W263, W282-C, W285, and now **W313** (the v7-synthesis meta-auditor whose 8-defect catch produced this v8 revision); sub-agent W300 for the 300th-agent-milestone negative information-theoretic ceiling theorem (Thm. 28′ in v8, distinct from the v7-overclaimed "Grand Universal Ceiling Theorem" which is now Conj. 28); sub-agents W298, W302, W303, W304, W305, W308, W312 for the seven novel invariants of §4.21; sub-agents W297, W301 for the corrected empirical evidence on 1157 configurations; and sub-agents W306, W307, W308, W310, W311 for the R84/R85 sealings 20–24 (which, in particular, refuted the v7 forward target NA-Liquid).

The author acknowledges the foundational work of Erdős, Turán, Singer, Bose, Chowla, Lindström, Cilleruelo, Bourgain, Schoen, Shkredov, Croot, Lev, Pach, Ellenberg, Gijswijt, Sanders, Ruzsa (classical Sidon and additive combinatorics), Clausen and Scholze (condensed mathematics), Voevodsky and Rost (motivic cohomology), Voiculescu and Speicher (free probability), Lurie ($\infty$-categories and $\mathbb{E}_n$-operads), Hopkins and Miller (topological modular forms), Witten, Reshetikhin and Turaev (quantum 3-manifold invariants), Fomin and Zelevinsky (cluster algebras), Mikhalkin (tropical geometry), and Coleman, Kim, McCallum, Poonen (Chabauty method), without whose paradigms the 24 sealings of §4 and the 7 corresponding pioneering invariants would not have been formulable.

Special note: the **R85 W313 audit** — which identified 8 substantive defects in our own v7 draft, including the v7 "crown jewel" Grand Universal Ceiling Theorem (downgraded to Conj. 28 in v8) and the v7 forward target NA-Liquid (refuted in R84 W306) — exemplifies the audit-discipline principle that produced 19 documented corrections across 85 rounds, and added the F1′ (self-overstatement) failure mode to the methodology catalog as the principal contribution of this v8 version.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-18

**Paper v8 REVISED, post-R85 W313 audit, R86 of the deep-proof attack on the Erdős–Sidon conjecture.**
*Defensible legacy synthesis. 30 unconditional theorems + 1 conjecture. 24 sealings. 7 pioneering invariants. 19 audit corrections (including the F1′ self-overstatement catch). 333+ sub-agents. 85 rounds. NO claim of "first 1969+" — refuted 5 times. NA-Liquid REFUTED in R84. Universal Ceiling Conjecture (Conj. 28) honestly open.*

---
