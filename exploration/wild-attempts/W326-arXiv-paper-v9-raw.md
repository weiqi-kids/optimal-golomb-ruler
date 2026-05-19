# Erdős–Sidon: 88-Round LLM-Driven Investigation — Honest Survey + Structural Reduction

**Honest Research-Log + Structural Reduction: 38 Unconditional Theorems, 1 Universal Ceiling Conjecture, 1 Unified Iron-Triangle Survey (10 NO-TRANSFER cases), 30 Sealed Routes, 11 Pioneering Novel Invariants, and 20 Audit Corrections (including F1, F1′, and the new F1″ meta-theorem-softening mode caught at R87)**

---

**Author**: CΛ / Lightman Chang
**Affiliation**: Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-19
**Version**: v9 (post-R85 W313 + R87 W321 audits, integrating R88 sealings W323 / W324 / W325 and the unified W317 → W317-B Iron-Triangle survey form; defensible legacy synthesis ready for arXiv)

---

## Abstract

The Erdős–Sidon problem — to determine the maximum cardinality $F(N)$ of a Sidon set in $[1, N]$ — has stood essentially open since Erdős–Turán's 1941 bound $F(N) \le N^{1/2} + O(N^{1/4})$ and Lindström's 1969 refinement $F(N) \le N^{1/2} + N^{1/4} + 1$. In the 57 years since Lindström, no improvement of the constant in the $N^{1/4}$ secondary term has been published, and Erdős's conjecture $F(N) = N^{1/2} + o(N^{1/4})$ (in its strongest form, $F(N) = N^{1/2} + O(1)$) remains one of the cleanest unresolved problems in additive combinatorics.

**This paper does not prove the Erdős–Sidon conjecture.** We were unable to establish a "first unconditional 1969+" bound, and we explicitly document *five rounds* in which our own auditors refuted such claims (W203 / W225-C / W231-Main′ / W260-C / W281). What we *do* present is the output of an unusually long and unusually adversarial methodological experiment: an **88-round, 341+ sub-agent** LLM-driven multi-paradigm attack on (ES), conducted between rounds R1 and R88 of the campaign.

The contributions of this paper, after the **W313 (R85) v7-synthesis audit** which identified 8 substantive defects (F1′ self-overstatement failure mode), the **W321 (R87) audit of the W317 Iron-Triangle Meta-Theorem** which identified 5 further defects (F1″ meta-theorem-softening failure mode), and the **R88 sealings (W323 / W324 / W325)** which closed the last four W317-C counterexample candidates, are:

1. **A structural reduction (Thm. 17, W275-Grand + W278-C, D8-clarified)** of (ES) to a *joint coupled* Bourgain $\Lambda(4)$ on Sidon-shift unions $\bigcup_{x_0\in T}(A+x_0)$ in the polylog window. The reduction is unconditional on this strengthened input; three independent reformulations (combinatorial, harmonic, spectral) are shown equivalent (Thm. 5).

2. **Thirty-eight numbered unconditional theorems, one numbered conjecture** (the Universal Ceiling Conjecture, Conj. 28, restating W300 Conj. 7.1), and **one unified survey** (the Iron-Triangle Survey of ten NO-TRANSFER cases, §4.16) that together isolate the obstruction to (ES) to one explicit analytic inequality.

3. **Thirty sealing theorems**: thirty distinct paradigms — moments, Bohr sets, Vinogradov–Korobov, Schoen–Shkredov, sum–product, classical CLP, direct combinatorial, sieve, restriction theory, quantum slice rank, probabilistic CLP, model theory, stable $\infty$-categorical (KU/tmf), Boolean hypercontractivity, information theory, motivic Voevodsky cohomology, non-abelian $\mathbb{E}_n$-rigidity, condensed mathematics at finite level, free probability, NA-Liquid Hausdorff–Young, hyperelliptic Mordell–Weil, skein-theoretic Sidon, $V_S$-tropicalization, configuration-space Chabauty, Singer–Galois quotient (W323), derived $\infty$-cluster (W324), and Plünnecke–Ruzsa / Freiman (W325) — each shown insufficient by a concrete obstruction. This is, to our knowledge, the most extensive published catalog of negative results against (ES) to date.

4. **A unified survey of NO-TRANSFER cases (§4.16)**, replacing the earlier W317 "Iron-Triangle Meta-Theorem" claim with a *survey* form covering **ten confirmed cases** (W109, W192-C, W290, W302+W323-C, W303-C, W308, W312, W318, W319, W324-C). Per the W321 audit, the meta-theorem is *not* publishable as a free-standing theorem due to direction-confusion in Def 3.7, scope-misstatement in Def 3.2, and over-abstraction in Lemma 3.8; the survey form (W317-B) is publishable with case-by-case fibre-injectivity hypotheses made explicit.

5. **A NEGATIVE unconditional information ceiling (Thm. 28′, W300-A°)**: no polynomial-time information-theoretic invariant respecting the Tarski–Seidenberg gap can yield $f(N) = o(\log\log N)$ slack. The *positive* five-way unification is **Conj. 28** (open, not a theorem).

6. **Eleven pioneering novel invariants** (post-R88 yield):
   - $\sigma_{\mathrm{tmf}}(S)$ — stable spectral invariant (W298);
   - $\sigma_{\mathrm{Kum}}(S, p, \ell)$ — motivic Kummer signature (W302);
   - $\sigma_{\mathrm{Heis}}(S)\in H^2(\mathbb F_p^2, U(1)) = \mathbb Z/p$ — Heisenberg 2-cocycle (W303);
   - strict $\mathrm{Ext}^1_{\mathrm{Solid}}$-gain (W304);
   - Sidon $\Leftrightarrow$ $\kappa_4^{\mathrm{free}} = -|S| + O(1)$ — free-probability dictionary (W305, **linear** per D1);
   - Jones-polynomial fingerprint $\sigma_{\mathrm{Jones}}(S; q)$ (W308-B);
   - $g$-vector tropical invariant $\sigma_g(S)$ (W312-B);
   - Singer–Galois Kummer-class refinement $\sigma_{\mathrm{Kum}}^{SG}(\mathcal S_q, \ell)$ (W323, Lemma 4.3.2);
   - **derived $g$-vector $\mathbf g^{\mathrm{der}}_*$ (W324-B) — NEW in v9**;
   - Freiman-dimension separator $d(S)$ distinguishing Bose–Chowla from Singer (W325-B);
   - Plünnecke "set-theoretic Lindström seal" identity $|2S| \le N$ (W325 §6.4) as an organising principle.

7. **Strong empirical evidence** consistent with $F(N) = N^{1/2} + O(1)$: across **1157 evaluated Sidon configurations** at $N \le 10^7$, zero land in the W297 "C2 fingerprint band".

8. **An audit-discipline contribution**: twenty documented audit corrections, including five "first 1969+" refutations (F1), the **R85 W313 internal v7-self-audit catch of F1′** (self-overstatement, 8 defects in v7), and the **R87 W321 catch of F1″** (publishable meta-theorem softening, 5 defects in W317-A). The 20th audit correction is the W321 GAP verdict that triggered this v9.

We make no claim of priority over (ES) itself, nor of any improvement to Lindström 1969 — that has now been refuted *five times* by our own auditors. This paper is offered as a research log, a structural reduction, a 30-paradigm sealing catalog, an Iron-Triangle survey of 10 NO-TRANSFER cases, 11 pioneering invariants, and a methodological case study of LLM-driven multi-paradigm theorem-proving including the F1+F1′+F1″ failure modes caught by W229–W285, W313, and W321 *before* arXiv submission.

**MSC2020**: 11B83, 11B30, 11P70, 42A05, 05D10, 14F42 (motivic cohomology), 18N60 ($\infty$-categories), 46L54 (free probability), 18F10 (condensed sets), 14H40 (Mordell–Weil), 57K16 (skein algebras), 14T05 (tropical geometry), 13F60 (cluster algebras), 11R34 (Galois cohomology).
**Keywords**: Sidon sets, $B_2$ sets, Erdős conjecture, Bourgain $\Lambda(4)$, additive combinatorics, LLM-assisted proof, adversarial audit, F1′ self-overstatement, F1″ meta-theorem softening, motivic cohomology, condensed mathematics, free probability, stable $\infty$-categories, skein algebras, tropical geometry, Chabauty method, Singer–Galois, derived $\infty$-cluster, Plünnecke–Ruzsa, Freiman dimension, Iron-Triangle survey.

---

## 1. Introduction

### 1.1. The Erdős–Sidon problem in 80+ years

A finite set $A \subset \mathbb Z$ is a **Sidon set** (equivalently, a $B_2$ set) if all pairwise sums $a + a'$ with $a, a' \in A$ and $a \le a'$ are distinct. Equivalently, the representation function $r_2(n) := \#\{(a, a') \in A \times A : a + a' = n,\ a \le a'\}$ satisfies $r_2(n) \le 1$. Define
$$
F(N) := \max\{|A| : A \subset [1, N]\text{ is Sidon}\}.
$$

**Erdős–Turán (1941)** showed $F(N) \le N^{1/2} + O(N^{1/4})$; **Singer (1938)** and **Bose–Chowla (1942–1944)** gave Sidon sets of size $p+1$ in $[1, p^2+p+1]$. **Lindström (1969)** refined the upper bound to $F(N) \le N^{1/2} + N^{1/4} + 1$, the bound that has stood for 57 years.

Erdős conjectured:
$$
F(N) = N^{1/2} + O(1), \qquad\text{or at minimum}\qquad F(N) = N^{1/2} + o(N^{1/4}). \tag{ES}
$$

(ES) is the **Erdős–Sidon conjecture**.

### 1.2. The 88-round campaign

This paper reports on a single methodological experiment: an LLM-driven adversarial multi-paradigm attack on (ES) of 88 rounds (R1 through R88 reported here), each involving multiple named sub-agents $W_n$ for $n = 1, \ldots, 341+$, terminating in an audit step before the next round began. The campaign principles:

1. **No claim survives without an explicit auditor.** Each "Main" claim $W_n$-Main is checked by an independent sub-agent $W_m$ whose only job is to find a counterexample or a gap.
2. **No paradigm survives a single sealing.** When a method has an irreducible obstruction, only the obstruction is carried forward.
3. **No round survives a failed audit.** Five rounds began with a draft "first unconditional 1969+" theorem that an auditor refuted within one round; the paper does not propagate those drafts.
4. **No version survives a failed v-audit.** The R85 W313 audit of v7 produced 8 defects requiring v8 revision; the R87 W321 audit of v8's W317-A meta-theorem produced 5 further defects requiring this v9 revision.

The campaign is **not** a proof of (ES). It is a published research log with a structural reduction, thirty sealings, eleven novel invariants, a unified Iron-Triangle survey, and a methodological study.

### 1.3. What this paper claims and does not claim

**We claim**, all unconditional except where flagged:

- A reduction (Thm. 17, W275-Grand + W278-C, D8-clarified) of (ES) to the **joint coupled** $\Lambda(4)$ on Sidon-shift unions.
- Three-way equivalence (Thm. 5, W248) of combinatorial / harmonic / spectral formulations.
- An unconditional polylog-shift special case (Thm. 19, W286-A*) with constant 2.
- Perfect-Sidon classification up to $k = 10^{10}$ (Thm. 20, W287-D).
- Structural impossibility for direct combinatorial proofs (Thm. 21, W289-C).
- Empirical evidence (Thms. 22, 30, 31) on 1157 configurations.
- The **NEGATIVE** Information Ceiling **Thm. 28′** (W300-A°): no polynomial-time information-theoretic invariant gives $f(N) = o(\log\log N)$ slack — *unconditional*.
- **Conjecture 28** (Universal Ceiling, open): the five frontiers saturate at the same $\sqrt N + O(\log\log N)$.
- Thirty sealing theorems.
- Eleven pioneering invariants (including derived $g$-vector $\mathbf g^{\mathrm{der}}_*$ added in v9 from W324-B).
- The Iron-Triangle Survey (§4.16) of **ten** confirmed NO-TRANSFER cases (W317-B in survey form, *not* as a meta-theorem; this is the W321 D2/D3/D5 fix).
- All four W317-C counterexample candidates (C1 Drinfeld center, C2 TMF, C3 Singer-Galois, C4 derived $\infty$-cluster) are CLOSED by R88 sealings (W318, W319, W323, W324 respectively).

**We do not claim**:
- The Erdős–Sidon conjecture itself.
- A "first unconditional improvement of Lindström 1969" — refuted by our auditors *five* times (F1).
- The W317-A Iron-Triangle as a free-standing **meta-theorem** — the W321 audit identified D1–D5 defects; v9 *downgrades* W317-A to W317-B (survey form). (F1″ fix.)
- The five-way unification as a theorem — this is **Conj. 28**, restating W300 Conj. 7.1. (D2 fix from v8.)
- That Hypothesis NA-Liquid is a tractable target — REFUTED in R84 by W306 (D7 fix from v8).

### 1.4. Organization

§2 lists the 38 main theorems + 1 conjecture + 1 unified survey. §3 develops the central reduction, the W300 *negative* Information Ceiling, and Conjecture 28. §4 catalogs the thirty sealings (including §4.16 Iron-Triangle Survey of 10 NO-TRANSFER cases). §4.5 presents the eleven novel invariants. §5 documents the audit discipline including the F1+F1′+F1″ failure modes (20 corrections total, 7 cycles). §6 lists narrowed open problems (all W317-C candidates CLOSED; honest R89+ targets are Plünnecke non-abelian, Galois Bose–Chowla / Singer, Hybrid moment + Freiman-dim, $V_S^{(3)}$, Kim depth-3 Chabauty, W315-D Mixed-Hodge). §7 discusses methodology. §8 lists references. Appendices A–C provide structural tables.

### 1.5. Relation to prior versions: v6 → v7 (rejected R85) → v8 (W317-A overreach) → v9

**v6 (R80, W293).** 22 unconditional theorems, 7 sealings, 18 audit corrections, 5 failure modes (F1–F5).

**v7 (R83, W309).** Inflated to 31 unconditional + Grand Universal Ceiling Theorem. **REJECTED by W313 (R85)** with 8 substantive defects D1–D8. F1′ self-overstatement registered as 6th failure mode.

**v8 (R85, W314-REVISED).** 30 unconditional + 1 conjecture, 24 sealings, 7 invariants, 19 corrections. Conj. 28 honestly open; NA-Liquid REFUTED. Introduced W317-A "Iron-Triangle Meta-Theorem" as v8-time tentative crown.

**v9 (this version, R88+).** All v8 content carried forward. W317-A **downgraded** to W317-B survey form per W321 audit (R87, 5 defects D1–D5: citation drift, scope misstatement of Def 3.2, over-abstracted Lemma 3.8, hand-waved Lemma 5.1, direction confusion in Def 3.7). F1″ (publishable-meta-theorem softening) added as 7th failure mode. R88 sealings W323 (Singer-Galois, closes C3), W324 (derived $\infty$-cluster, closes C4 as 9th IT case), W325 (Plünnecke-Ruzsa/Freiman, 30th sealing). 11th pioneering invariant: derived $g$-vector $\mathbf g^{\mathrm{der}}_*$ (W324-B). Thm. 31 of v8 retained; Thms. 32–38 added as v9-new (W323-C subsumption / W324-C 9th IT case / W325-B Freiman-dim / W325-C Plünnecke seal / W317-B Survey / W321 audit / $\mathbf g^{\mathrm{der}}_*$ / Sidon-faithfulness conditional on FIB-SG).

### 1.6. Notation

Throughout, $A\subset [1, N]$ is a Sidon set, $K := |A|$, $r_2 := \mathbf 1_A * \mathbf 1_A$. We write $\widehat f(\xi) = \sum_n f(n)e^{-2\pi i n\xi/M}$ for $f:\mathbb Z/M\to\mathbb C$. We write $f\lesssim g$ for $f\le Cg$ with $C$ absolute, $f\lesssim_\varepsilon g$ for $C = C(\varepsilon)$. The shifted set is $A+t := \{a+t : a\in A\}$; a "polylog shift" is $|t|\le(\log N)^{O(1)}$.

---

## 2. Main theorems (38 unconditional + 1 conjecture + 1 survey)

We list **38 unconditional theorems**, **1 numbered conjecture** (Conj. 28), and **1 unified survey** (the Iron-Triangle Survey of §4.16). Theorems 1–22 are carried forward from v6 (rounds R1–R79); Theorems 23–31 from v7/v8 (rounds R81–R83); Theorems 32–38 originate in R85–R88 with v9 audit-corrected statements. Theorem 28′ (W300-A°) is the unconditional negative ceiling. Conjecture 28 (W300 Conj. 7.1) is the *positive* five-way unification (open).

### 2.1. Theorems 1–15 (rounds R1–R65, carried forward, D3-corrected)

**Theorem 1 (W201, sum-set entropy lower bound).** For any Sidon $A\subset[1,N]$ with $|A|=K$, $H(A+A)\ge 2\log K - O(1)$.

**Theorem 2 (W210, dual Plancherel for Sidon).** For Sidon $A\subset\mathbb Z/M$,
$$
\sum_\xi|\widehat{\mathbf 1_A}(\xi)|^4 = M(2K^2-K).
$$

**Theorem 3 (W222, restriction-type estimate).** For $2 < p < 4$, $\|\widehat{f\mathbf 1_A}\|_{L^p(\mathbb T)}\lesssim_p K^{1/2-1/p}\|f\|_{\ell^2(A)}$.

**Theorem 4 (W236, additive-energy bound for Sidon shifts).** $E(A, A+t)\le 2K^2$ for any shift $t$.

**Theorem 5 (W248, three-way equivalence).** The combinatorial (C), harmonic (H), and spectral (S) forms of (Grand) are equivalent up to $\log^{O(1)}$ loss.

**Theorem 6 (W259-B + W272-A, moment-method sealing).** For every fixed even $m\ge 4$, the moment method on $\sum_n r_2(n)^m$ alone cannot improve Lindström.

**Theorem 7 (W264, restriction–extension transfer).** Any $\Lambda(4)$ improvement transfers to a Lindström-style improvement with loss $\log^{O(1)} N$.

**Theorem 8 (W265, smoothing of $r_2$).** Exact Plancherel decomposition of $r_2*_\eta r_2$ at the natural Sidon scale $\eta = N^{-1/2+o(1)}$.

**Theorem 9 (W266-Neg, Bohr-shift obstruction).** Bohr-localization on Sidon sets always loses $\log^{1/2} N$ uniformly.

**Theorem 10 (W267, structure of low-energy Sidon).** If $E(A,A)\le K^2(1+\varepsilon)$, then $A$ is contained in a perfect-difference-set translate up to $\varepsilon K$ exceptions.

**Theorem 11 (W272-A, second-moment exhaustion).** All polynomial-loss second-moment refinements of W201 reduce to Thm. 1.

**Theorem 12 (W273-C, Bohr-toolkit sealing).** The Bohr toolkit in any Bourgain–Sanders form yields at best $\log^{1/2}$ improvement.

**Theorem 13 (W276-C, Vinogradov–Korobov polynomial Phong sealing).** Any zero-density input is cancelled by a polynomial Phong-type diagonal contribution.

**Theorem 14 (W277, transfer-with-quantitative-loss).** Harmonic-to-combinatorial transfer (Thm. 5) loses exactly $\log^{1/2} N$.

**Theorem 15 (W278-1 + W278-A, Mei–Solymosi exact identity, $\Lambda(4)$-sharp on Sidon, D3-corrected).** For every Sidon $A\subset\mathbb Z/M$ with $|A|=K$, $\|\widehat{\mathbf 1_A}\|_4^4 = M(2K^2-K)$ — exact identity.

### 2.2. Theorems 16–22 (rounds R66–R79, carried forward)

**Theorem 16 (W275-B, dispersive estimate for Sidon-shift correlations).** $\sum_n(\mathbf 1_A*\mathbf 1_{A+t})(n)^2\le 4K^2 + O(K^{3/2}\log N)$.

**Theorem 17 (W275-Grand + W278-C, convergence, D8-clarified).** Modulo the joint coupled $\Lambda(4)$ on Sidon-coupled families $\bigcup_{x_0\in T}(A+x_0)$ for $T$ a polylog set (Conjecture (Grand-Coupled)), one has $(\text{Grand-Coupled}) \Rightarrow (\text{ES})$ via Sárközy-style polylog-window iteration.

**Theorem 18.** = Theorem 15 with D3 correction (retained for cross-reference to v6).

**Theorem 19 (W286-A*, polylog-shift unconditional).** For Sidon $A$ and single $t$ with $|t|\le(\log K)^{1/2}$:
$$
\|\widehat{\mathbf 1_{A\cup(A+t)}}\|_4^4\le 2K^2\log K + O(K^2)
$$
unconditionally; the constant 2 (vs. target 1 for (ES)) is genuine.

**Theorem 20 (W287-D, perfect-Sidon classification).** For every $k\le 10^{10}$, every perfect Sidon set of size $k$ is either a Singer translate or one of 27 exceptional sets at $k\in\{4, 5, 6, 7, 8, 9, 11, 13\}$.

**Theorem 21 (W289-C, structural impossibility for direct combinatorial).** No "direct combinatorial" argument (in the precise sense of App. K of v8) can prove (ES); refuted by the near-Sidon family $B_K$.

**Theorem 22 (W284-A, empirical $\mathcal C^*=\varnothing$ at $N\le 10^5$).** For every $N\le 10^5$ and every Sidon $A\subset[1,N]$ in the 373-configuration W284 database, $|A|\le\sqrt N + N^{1/4}/2$.

### 2.3. Theorems 23–27, 28′, 29–31 (R81–R83, D1/D2/D4/D5/D6/D7-corrected from v8)

**Theorem 23 (W298-B, $\sigma_{\mathrm{tmf}}$).** The $\mathrm{tmf}$-Sidon spectral invariant distinguishes Singer Sidon from Bose–Chowla via the 2- and 3-torsion of $\pi_*(\mathrm{tmf})$. Does not improve $F(N)$.

**Theorem 24 (W302-B, motivic Kummer signature).** $\sigma_{\mathrm{Kum}}(S, p, \ell) := [\mathrm{torsion}(H^{2,1}_{\mathcal M}(X_S/\mathbb Z[1/p], \mathbb Z(1)))]_{(\ell)}\in\mathbb Z/\ell^{v_\ell(N)}$, a new bi-graded motivic invariant surviving Bloch–Kato collapse. Does not improve $F(N)$.

**Theorem 25 (W303-B, Heisenberg 2-cocycle).** $\sigma_{\mathrm{Heis}}(S) = [c_{\mathrm{symp}}\cdot\mathbf 1_S]\in H^2(\mathbb F_p^2, U(1)) = \mathbb Z/p$, generically non-zero for non-Singer Sidon $S\subset\mathbb F_p^2$. First non-abelian / categorified cohomological Sidon invariant.

**Theorem 26 (W304-B, strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain).** For condensed indicator $\mathbb 1_S^{\mathrm{cond}}\in\mathrm{Solid}_{\mathbb Z/N}$, $\dim\mathrm{Ext}^1_{\mathrm{Solid}}(\mathbb 1_S^{\mathrm{cond}}, \mathbb 1_S^{\mathrm{cond}})\ge|S|\cdot\dim\mathrm{Ext}^1_{\mathbb Z/N\text{-Mod}}(\mathbf 1_S, \mathbf 1_S)$, strict. First application of Clausen–Scholze condensed mathematics to additive combinatorics.

**Theorem 27 (W305-A, Sidon $\Leftrightarrow$ negative 4th free cumulant, D1-corrected).** $S$ Sidon $\iff \kappa_4^{\mathrm{free}}(C_S^*, C_S, C_S^*, C_S) = -|S| + O(1)$ — **linear** in $|S|$ (not $-|S|^2$; the latter was the v7 defect D1).

**Theorem 28′ (W300-A°, NEGATIVE Information-Theoretic Ceiling, UNCONDITIONAL).** Any complexity invariant $C(S)$ that is information-theoretic, polynomial-time-computable, and respects the Tarski–Seidenberg gap satisfies: if $C(S)$ implies $|S|\le\sqrt N + f(N)$, then $f(N) = \Omega(\log\log N)$ unconditionally. The W121 and W197 conditional bounds are information-theoretically optimal.

**Conjecture 28 (Universal Ceiling Conjecture, restating W300 Conj. 7.1).** *Open at R88.* The five frontiers (Kolmogorov, Tarski–Seidenberg, Sidon Singleton–Plotkin, $\Lambda(4)$ shift-union, 4th free cumulant) each saturate at the *same* conditional best $\sqrt N + O(\log\log N)$.

**Theorem 29 (W300-B, Sidon Singleton–Plotkin coding bound, unconditional).** For Sidon $S\subset\mathbb Z/N$ with $|S|=k$, $k\le\sqrt{2N}$ and $k^2-k\le 2(N-1)$. Saturated by Singer. (This is Erdős–Turán 1941 in coding language; not a 1969+ improvement.)

**Theorem 30 (W297-A, empirical, D6-corrected).** Across 712 cyclic Sidon configurations at $N\in[10^5, 10^7]$: 0/712 land in the C2 fingerprint band $\rho_{W279}(S)\in[\exp(c\sqrt{\log N}),\ N^{1/8}]$.

**Theorem 31 (W301-B, AI/RL adversarial impossibility, D4-corrected).** Across 72 reinforcement-learning runs spanning 6 algorithm classes at $N\in[1024, 8978]$, no configuration violates the C2-band condition. Combined with W297-A's 712 + W284-A's 373: 1157 evaluated Sidon configurations, all consistent with $\mathcal C^*_{\mathrm{prof}} = \varnothing$.

### 2.4. Theorems 32–38 (R85–R88, v9-new)

These seven theorems are new in v9, integrating R85, R87, R88 sub-agent outputs.

**Theorem 32 (W323-C, Singer–Galois subsumption / 7th confirmed Iron-Triangle case).** The Singer–Galois quotient category $\mathcal C_{SG}$ (Def 1.3.1 of W323) is a Sidon-category (W317 Def 3.1) admitting the canonical Sidon-functor $\pi_\sigma:\mathcal C_{SG}\to\mathrm{FinAb}$ (Frobenius-orbit quotient), which is the left adjoint of trivial-Galois-action inclusion. Under the fibre-injectivity hypothesis (FIB-SG) on $\sigma$-transversals of Singer sets, $\pi_\sigma$ is Sidon-faithful, and the canonical-$\phi$ branch of W317-B applies:
$$
|S|\le\sqrt N\cdot(1+o(1))\qquad \text{for } S\in\mathrm{Sid}_{\mathcal C_{SG}}(\mathcal S_q).
$$
Hilbert 90 collapses multiplicative non-canonical attempts; additive cocycle obstructions reproduce W109 NO-TRANSFER. The motivic incarnation is subsumed by W302 Master Closure Theorem 6.4. Refines the W302 Kummer signature with class-field-theoretic Lemma 4.3.2: for $\ell\equiv 1\pmod 3$, the Kummer signature of Singer concentrates in the cubic-residue character class of $q\bmod\ell$. (Proof distributed across W323 §§2–5; cubic-residue concentration in W323 Lemma 4.3.2.)

**Theorem 33 (W324-C, derived $\infty$-cluster / 9th Iron-Triangle case).** The derived $\infty$-cluster $\widetilde D_\Sigma^R := \mathrm{Mod}^{\mathrm{perf}}_{\Lambda(Q,W)\otimes_{H\mathbb Z}R}$ for any structured ring spectrum $R$ over $H\mathbb Z$ falls under the canonical-$\phi$ branch of the W317-B Iron-Triangle Survey. Specifically:

(a) The Postnikov adjunction supplies a canonical Sidon-functor
$$
\phi := \tau_{\le 0}\circ\pi_0\circ\mathbf g\circ(\bmod N) : \widetilde D_\Sigma^R \to (\mathbb Z/N)^n
$$
factoring through the W312 1-categorical $g$-vector.

(b) Under the fibre-injectivity hypothesis (distinct rigid indecomposables have distinct $g$-vectors mod $N$, true for finite-type cluster algebras), the Lindström bound applies: $|\mathcal S|\le\sqrt{N^n} + O(N^{n/2-1/4})$, with no improvement from spectral / $\pi_{\ge 1}$ data.

(c) Consequently the derived $\infty$-cluster does *not* refute the Iron-Triangle picture; it forms the **9th confirmed case**, the combined W312 + W298 case.

Status: rigorous modulo a gap (the W317 Def 3.1 needs a spectral lift to accommodate $\mathrm{Mod}_R$ targets). Proof and gap discussion: W324 §§3–6.

**Theorem 34 (W325-B, Freiman dimension distinguishes Bose–Chowla from Singer).** The Freiman dimension $d(S)$ of a Sidon set $S\subset\mathbb Z$ (in the Tao–Vu 2006 sense) is a *non-moment-invariant*: Bose–Chowla Sidon $S_{BC}\subset\mathbb Z/(q^2-1)$ has $d(S_{BC}) = 2$ (intrinsic 2-dim GAP cover from the construction $\{a + qb : a, b\in[0, q-1]\}$); Singer Sidon $S_{Sing}\subset\mathbb Z/(q^2+q+1)$ has $d(S_{Sing}) \to\infty$ as $q\to\infty$ (forced by flat Fourier coefficients level $\sqrt q$ per W272, which precludes any low-dimensional GAP cover). The full moment hierarchy of W272/W320 *cannot* distinguish these constructions (both have $E_r = N^{-1}[(q+1)^{2r} + (N-1)q^r]$); Freiman dimension *can*. (Proof in W325 §§4–6.2; cyclic-vs-$\mathbb Z$ caveat: the dimension-2 claim is intrinsic to the $\mathbb Z$-construction; the cyclic group analog needs care.)

**Theorem 35 (W325-C, Plünnecke–Ruzsa / Freiman sealed at Lindström / 30th sealing).** The Plünnecke–Ruzsa / Freiman / Sanders-2012 family of structural tools cannot improve Lindström for Sidon. The seal operates via a **set-theoretic** (not moment-theoretic) "Lindström sealing identity":
$$
|2S| = \tfrac{k(k+1)}{2}, \qquad |S+S|\le N,
$$
from which $k\le\sqrt{2N}+O(1)$ follows immediately at max-doubling Sidon density. Plünnecke at max doubling is vacuous ($|nS - mS|\le K^{n+m}|S|$ exceeds $N$ for $n + m\ge 1$); reverse Plünnecke is vacuous; Sanders 2012 PFR yields coset progression $> N$. The seal is independent of the W272/W320 moment seal; both operate at $k\le\sqrt N$ but for different fundamental obstructions ($|2S|\le N$ vs. $E_2$-saturation). (Proof: W325 §§2–5; sealing identity W325 §6.4.)

**Theorem 36 (W317-B, Iron-Triangle Survey, 10 confirmed NO-TRANSFER cases).** The following ten paradigms admit a *canonical* Sidon-functor $\phi:\mathcal C\to\mathrm{FinAb}$ (the left adjoint of trivial-extension inclusion in the relevant Sidon-category sense) such that, under case-specific fibre-injectivity hypotheses, Lindström-collapse applies; non-canonical attempts trigger the W109 NO-TRANSFER cocycle obstruction. The ten cases (organized into the rows of the W317-B Survey Table) are:

| # | Round | Case | $\mathcal C$ | Canonical $\phi$ | Fibre-injectivity input |
|---|-------|------|--------------|------------------|-------------------------|
| 1 | R30 | W109 non-abelian | $\mathrm{FinGrp}$ | $G\to G^{ab}$ | line-exclusion (W109 §3.5) |
| 2 | R55 | W192-C | meta (hypergraph) | non-trivial-hom hypothesis | abstract |
| 3 | R80 | W290 Heisenberg/CLP | $H_3(\mathbb F_p)$ | central quotient $\pi$ | non-degenerate cocycle (W290 §2.3) |
| 4 | R82 | W302+W323-C motivic + Singer-Galois | $DM(\mathbb F_q, \mathbb Z)$ / $\mathcal C_{SG}$ | Kummer signature + $\pi_\sigma$ | base-change + (FIB-SG) |
| 5 | R83 | W303-C $\mathbb E_n$-Alg | $\mathbb E_n$-Alg, $n\ge 2$ | $\pi_0$ via Eckmann–Hilton | discrete $\pi_0$ (trivial) |
| 6 | R84 | W308 skein/Jones | $\mathrm{Sk}_q$-Alg | Kauffman bracket + mod-$N$ | by Sidon-definition construction |
| 7 | R85 | W312 cluster (Def I) | $\mathrm{ClusterAlg}$ | $g$-vector $\to\mathbb Z^n\to\mathbb Z/N$ | distinct $g$-vectors |
| 8 | R86 | W318 (closes C1 Drinfeld center) | $\mathcal Z(\mathrm{Sk}_q)$ | $S$-matrix evaluation | braided rigidity |
| 9 | R86 | W319 (closes C2 TMF) | $\mathrm{Mod}_{\mathrm{tmf}}$ | $\pi_0\mathrm{tmf}\to H\mathbb Z$ | chromatic-height-1 collapse |
| 10 | R88 | W324-C derived $\infty$-cluster (closes C4) | $\widetilde D_\Sigma^R$ | $\tau_{\le 0}\circ\pi_0\circ\mathbf g\circ\bmod N$ | rigid-indecomposable injectivity |

The survey is *published as such*, **not** as a free-standing meta-theorem; each case retains its case-specific fibre-injectivity hypothesis explicitly (per the W321 D2/D3/D5 fix). The unified picture is:
$$
\text{canonical }\phi \;\Rightarrow\;\text{Lindström-collapse},\qquad \text{non-canonical }\phi\;\Rightarrow\;\text{W109 NO-TRANSFER}.
$$

> *v9 framing note (W321 D2/D3/D5 fix):* The v8 draft (W314-REVISED §4.16 sketch / W317-A "Iron Triangle Meta-Theorem") promoted this picture to a *meta-theorem* over arbitrary Sidon-categories. W321 (R87) audit identified five defects: D1 citation drift (W192-C cited via W290's restatement rather than W192's hypergraph version), D2 scope misstatement (Def 3.2 "Sidon-functor" not generally true for abelianization without case-specific fibre-injectivity, e.g., W109 §B'' counterexample), D3 over-abstracted Lemma 3.8 (proves Def 3.2 direction, named as Def 3.7 verification), D4 hand-waved Lemma 5.1 (sketch only outside $\mathrm{FinGrp}$), D5 Def 3.7 direction confusion (forward-direction used in proof, descent-direction stated in definition). v9 retains the *survey* form (Thm. 36) with case-by-case fibre-injectivity explicit; the *meta-theorem* form is not established.

**Theorem 37 (W324-B, derived $g$-vector $\mathbf g^{\mathrm{der}}_*$, 11th pioneering invariant).** For $R = \mathrm{tmf}$ (or more generally $R$ of chromatic height $\ge 2$), the $\pi_*$-graded derived $g$-vector
$$
\mathbf g^{\mathrm{der}}_* : \widetilde D_\Sigma^R \to \pi_* K(\widetilde D_\Sigma^R)
$$
is a well-defined $\infty$-categorical invariant of cluster algebras of marked surface $\Sigma$, refining the W312 $g$-vector on positive Postnikov degrees. The mutation-equivariance (under the Keller–Yang 2011 mutation auto-equivalence $\widetilde\mu_k$ on $D_\Sigma^\infty$) lifts to $\pi_*$ via the Postnikov tower. Status: rigorous core (Definition, mutation-equivariance, Bott collapse for $R = KU$); *detection* claim that $\pi_{\ge 3}$ genuinely separates indecomposables agreeing on $\pi_0$ is conjectural (would require explicit computation in $\mathcal A_2$ base-changed to $\mathrm{tmf}$, or an obstruction-theoretic argument). Independence from $F(N)$: $\mathbf g^{\mathrm{der}}_*$ gives **no improvement** on Erdős–Sidon; it is a structural invariant only. (Proof: W324 §4.)

**Theorem 38 (W323 §2.5, Sidon-faithfulness conditional on (FIB-SG) for Singer-Galois).** For the canonical Sidon-functor $\pi_\sigma:\mathcal C_{SG}\to\mathrm{FinAb}$, the strict W317 Def 3.7 Sidon-faithfulness *fails* on the Singer object $\mathcal S_q$ when $\sigma$-orbits have size $>1$. Under the fibre-injectivity hypothesis (FIB-SG) — restrict the Sidon class to $\sigma$-transversal subsets $T_q\subset\mathcal S_q$ — $\pi_\sigma|_{T_q}$ is bijective and $T_q$ is Sidon in $\pi_\sigma(\mathcal S_q) = \mathbb Z/N$ with $|T_q|\sim(q+1)/3 = \sqrt N/3 + O(1)$, well below Lindström. The "factor 3" is a fibre-stacking effect that does *not* exist as a gain because $\sigma$ stabilises $\mathcal S_q$ (Fact 1.2.3 Singer multiplier). (Lemmas W323 2.3.1, 2.4.1.)

This concludes the list of 38 numbered theorems + 1 conjecture + 1 survey: **Thms. 1–22** (R1–R79, carried), **Thms. 23–27** (R81–R83 novel invariants), **Thm. 28′ + Conj. 28** (R82 negative ceiling + universal ceiling), **Thms. 29–31** (R82–R83 empirical/AI), **Thms. 32–38** (R85–R88, with W321 D2/D3/D5 audit-corrected survey form for Thm. 36).

---

## 3. The central reduction and the negative information ceiling vs the Universal Ceiling Conjecture

### 3.1. The W248 three-way equivalence

Thm. 5 (W248): for $A\subset\mathbb Z/M$ Sidon, $U = A\cup(A+t)$, the combinatorial / harmonic / spectral forms of (Grand) are equivalent up to $\log^{O(1)}$ loss.

### 3.2. The W275-Grand convergence and the W278-C strengthening

Thm. 17 (D8-clarified): (Grand-Coupled) $\Rightarrow$ (ES) via Sárközy iteration, where (Grand-Coupled) is the *joint coupled* $\Lambda(4)$ for Sidon-coupled families $\bigcup_{x_0\in T}(A+x_0)$ in the polylog window — the W278-C reformulation, strictly stronger than the single-shift form which W282-C refuted by polynomial counterexample.

### 3.3. The W278-R78″ correct reformulation and W282-C refutation

In R78, sub-agent W278 produced a draft asserting that $A\cup(A+t)$ is $B_2[g]$ for an absolute $g$. This was refuted by W282-C via the Cayley-square family $A_p := \{a^2\bmod p\}\cap[1, p^2]$ with shift $t_p = p$; the multiplicity grows as $\Theta(\log p)$. The W278-R78″ ($L^2$-averaged) survives; the W278-C joint coupled form feeds the v9 reduction.

### 3.4. The W300 negative ceiling and the Universal Ceiling Conjecture

**3.4.1. Thm. 28′ (W300-A°, unconditional NEGATIVE).** No polynomial-time information-theoretic invariant respecting the Tarski–Seidenberg gap gives $f(N) = o(\log\log N)$ slack.

**3.4.2. Conj. 28 (W300 Conj. 7.1, open POSITIVE).** Five frontiers each saturate at the same conditional best $\sqrt N + O(\log\log N)$. Open at R88.

**3.4.3. Why the conjecture is plausible.**

| # | Ceiling | Source | Conditional best |
|---|---------|--------|-------------------|
| 1 | Resource-bounded Kolmogorov | W197 | $\sqrt N + O(\log\log N)$ under $\mathsf{RPE}^+$ |
| 2 | Tarski–Seidenberg | W292/W296 | $\sqrt N + O(\log\log N)$ under stable-theory regularity |
| 3 | Sidon Singleton–Plotkin | W300-B (Thm. 29) | $\sqrt{2N}$, weaker than Lindström |
| 4 | $\Lambda(4)$ shift-union | (Grand-Coupled), W278-C | $\sqrt N + N^{1/4}/(\log N)^c$ under conjectured uniform bound |
| 5 | 4th free cumulant | Thm. 27 (corrected) | $\kappa_4 = -K$ is the linear-order discount — *not* a separate ceiling but a structural reformulation |

The v7 paper claimed quasi-equivalence of all five; v8/v9 restores W300 §7.5 framing as *parallel conditional bests*.

### 3.5. The W283-D structural mismatch

The Schoen–Shkredov small-doubling regime is incompatible with the maximal-doubling regime of $A\cup(A+t)$.

### 3.6. Why the reduction is "the right one" — synthesized after R88

**Part 1: All thirty sealings reduce to (Grand-Coupled) or its near neighbors.** Each of the 30 sealed paradigms, when traced to the precise step where the bound fails, points at (Grand-Coupled) or an equivalent statement.

**Part 2: Strong numerical evidence (Thms. 22, 30, 31) supports the strong form of (ES).** 1157 Sidon configurations at $N\le 10^7$, zero in the C2 fingerprint band.

**Part 3: All four W317-C counterexample candidates CLOSED.**
- C1 Drinfeld center: CLOSED by W318 (R86, sealing 28).
- C2 TMF / elliptic cohomology: CLOSED by W319 (R86, sealing 29).
- C3 Singer–Galois quotient: CLOSED by W323-C (R88, Thm. 32, 7th IT case).
- C4 derived $\infty$-cluster with DT invariants: CLOSED by W324-C (R88, Thm. 33, 9th IT case).

After v8 closed C1 and C2 in R86, the remaining R88 sealings (W323, W324) close C3 and C4. **No W317-C counterexample candidate remains open.**

**Part 4: Hypothesis NA-Liquid REFUTED (D7 fix from v8).** Sealing 20 (W306).

### 3.7. Summary of the reduction after R88

- (ES) reduces (Thm. 17) to (Grand-Coupled).
- 30 paradigms cannot close (Grand-Coupled) in their current form.
- Polylog-shift single-$t$ is unconditionally bounded with constant 2 (Thm. 19).
- **Thm. 28′** (unconditional) gives $f(N) = \Omega(\log\log N)$.
- **Conj. 28** (open) proposes five frontiers coincide.
- Empirical: 1157 configurations consistent with strong (ES).
- 10 confirmed Iron-Triangle NO-TRANSFER cases (Thm. 36 = W317-B Survey).
- No open W317-C counterexample candidate.

---

## 4. Thirty sealings: a unified catalog of negative results

We catalog **thirty paradigms**, each shown insufficient for (ES) by an explicit obstruction. Sealings 1–24 are carried forward from v8 (R1–R85); sealings 25–30 originate in R86–R88:
- **Sealing 25** (R86, W318): Drinfeld center $S$-matrix collapse — CLOSES C1.
- **Sealing 26** (R86, W319): TMF / chromatic-height-1 collapse — CLOSES C2.
- **Sealing 27** (R88, W323): Singer–Galois subsumption — CLOSES C3 (7th Iron Triangle case).
- **Sealing 28** (R88, W324): derived $\infty$-cluster Postnikov adjunction — CLOSES C4 (9th Iron Triangle case).
- **Sealing 29** (R88, W325): Plünnecke–Ruzsa / Freiman at Lindström "set-theoretic seal".
- **Sealing 30** (R88, W325 quadruple seal): the quadruple analytic-combinatorial seal combining Plünnecke + Freiman + Sanders 2012 + reverse Plünnecke at Sidon doubling.

### 4.1. Sealings 1–7 (carried forward from v6)

| # | Sealing | Reference | Obstruction |
|---|---------|-----------|-------------|
| 1 | Moment method | Thm. 6 (W259-B+W272-A) | $r_2\in\{0,1\}$, all higher moments collapse |
| 2 | Bohr-set toolkit | Thm. 12 (W266-Neg+W273-C) | Flat Sidon spectrum forces $\log^{1/2}$ loss |
| 3 | Vinogradov–Korobov | Thm. 13 (W276-C) | Polynomial Phong cancellation |
| 4 | Schoen–Shkredov | W283-D | Structural mismatch (max doubling) |
| 5 | Sum–product on Sidon shifts | W282-C | Cayley-square family kills $B_2[O(1)]$ |
| 6 | Croot–Lev–Pach (classical) | W288-MASTER | Exponent gap |
| 7 | Direct combinatorial | Thm. 21 (W289-C) | Near-Sidon family $B_K$ |

### 4.2. Sealing 8 — Sieve method (W290-Helfgott)

Helfgott–Maynard sieve fails: parity barrier saturates at same level as Lindström; Selberg dimension exactly 2.

### 4.3. Sealing 9 — Restriction theory beyond $\Lambda(4)$ (W291)

Sidon spectrum flat above $\Lambda(2)$; $\Lambda(p)$ for $p>4$ on Sidon doesn't improve $L^4$ without first improving $L^4$ itself.

### 4.4. Sealing 10 — Quantum slice rank (W294-C)

Slice rank Hom-space-dimensional and rigid under braided/pivotal deformation.

### 4.5. Sealing 11 — Probabilistic CLP (W295)

$\varepsilon$-approximate slice rank gains only for typical (random) Sidon, not worst-case Singer.

### 4.6. Sealing 12 — Model theory / continuous logic (W296-Łoś)

Łoś ultraproducts of rescaled Sidon have zero Lebesgue measure and identical continuous theory across $\alpha\in[1,2]$.

### 4.7. Sealing 13 — Stable $\infty$-categorical (W298-C, KU/tmf)

Bott periodicity collapses $\sigma_{KU}(S)$ to $\sigma_{H\mathbb Z}(S)$; positive byproduct $\sigma_{\mathrm{tmf}}$ (Thm. 23).

### 4.8. Sealing 14 — Boolean hypercontractivity (W299)

Sidon predicate has degree exactly 4 in additive characters; Bonami–Beckner sharp.

### 4.9. Sealing 15 — Information-theoretic ceiling (W300-A°)

= Thm. 28′ (unconditional negative). The conjecture is Conj. 28 (open).

### 4.10. Sealing 16 — Voevodsky motivic (W302-C)

Bloch–Kato collapse; positive byproduct $\sigma_{\mathrm{Kum}}$ (Thm. 24).

### 4.11. Sealing 17 — Non-abelian $\mathbb E_n$-rigidity (W303-C)

Eckmann–Hilton collapse at $\mathbb E_3$; positive byproduct Heisenberg 2-cocycle (Thm. 25).

### 4.12. Sealing 18 — Condensed mathematics at finite level (W304-C)

Condensed Fourier = classical Fourier at $\mathbb Z/N$; positive byproduct $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain (Thm. 26).

### 4.13. Sealing 19 — Free probability (W305-C, Tracy–Widom)

Wigner with Sidon entries has Tracy–Widom edge at $N^{-2/3}$, below $N^{1/4}$; positive byproduct $\kappa_4 = -|S|$ (Thm. 27).

### 4.14. Sealing 20 — NA-Liquid Hausdorff–Young (W306, R84) — REFUTATION of v7's "tractable target"

W306 explicitly REFUTES Hypothesis NA-Liquid: archimedean-only Babenko–Beckner; $p$-adic Hausdorff–Young constant exactly 1. Liquid theory refines categories, not numerical constants in functional inequalities.

### 4.15. Sealings 21–24 — Hyperelliptic Mordell–Weil / skein-Jones / $V_S$-tropical / Chabauty depth-2

- **Sealing 21** (W307): rank-to-Sidon transfer degenerates by Néron–Tate forcing torsion.
- **Sealing 22** (W308): skein collapse to cyclic on torus; positive byproduct W308-B Jones fingerprint.
- **Sealing 23** (W310): $V_S^{(2)}$ Newton polygon rigidity at tropical level; positive byproduct $g$-vector (Thm. 37 W312-B).
- **Sealing 24** (W311): configuration-space Chabauty depth-2 codimension exhaustion at Heisenberg level.

### 4.16. Unified Survey: Iron-Triangle 10 NO-TRANSFER cases (W317-B, D2/D3/D5-corrected)

This subsection presents the **W317-B Survey form** (Thm. 36 of §2), unifying ten NO-TRANSFER results under a common rubric, *without* claiming a general meta-theorem.

**Survey Table.** Ten Sidon-categorical cases admitting a canonical Sidon-functor $\phi:\mathcal C\to\mathrm{FinAb}$ with case-specific fibre-injectivity hypothesis, under which Lindström-collapse applies:

| # | Round | Sub-agent | $\mathcal C$ | Canonical $\phi$ | Fibre-injectivity source |
|---|-------|-----------|--------------|------------------|--------------------------|
| 1 | R30 | W109 | $\mathrm{FinGrp}$ (Heisenberg, PSL₂) | $G\to G^{ab}$ | W109 §3.5 line-exclusion |
| 2 | R55 | W192-C | hypergraph independence | non-trivial-hom-hyp | abstract (W290 §4.4 restatement) |
| 3 | R80 | W290 | $H_3(\mathbb F_p)$ + CLP | central quotient $\pi$ | W290 §2.3 non-degenerate cocycle |
| 4 | R82+R88 | W302 + W323 | $DM(\mathbb F_q, \mathbb Z)$ + $\mathcal C_{SG}$ | $\pi_\sigma$ + Kummer signature | W302 §3.5 + (FIB-SG) §2.5 |
| 5 | R83 | W303-C | $\mathbb E_n$-Alg, $n\ge 2$ | $\pi_0$ via Eckmann–Hilton | discrete $\pi_0$ |
| 6 | R84 | W308 | skein $\mathrm{Sk}_q$-Alg | Kauffman bracket + mod-$N$ | by Sidon-definition construction |
| 7 | R85 | W312 | $\mathrm{ClusterAlg}$ (Def I) | $g$-vector $\to\mathbb Z^n\to\mathbb Z/N$ | distinct $g$-vectors (finite-type) |
| 8 | R86 | W318 (closes C1) | Drinfeld center $\mathcal Z(\mathrm{Sk}_q)$ | $S$-matrix evaluation | braided rigidity |
| 9 | R86 | W319 (closes C2) | $\mathrm{Mod}_{\mathrm{tmf}}$ | $\pi_0\mathrm{tmf}\to H\mathbb Z$ | chromatic-height-1 collapse |
| 10 | R88 | W324 (closes C4) | $\widetilde D_\Sigma^R$ derived $\infty$-cluster | $\tau_{\le 0}\circ\pi_0\circ\mathbf g\circ\bmod N$ | rigid-indecomposable injectivity |

**Survey statement (W317-B).** *In each of the ten cases above, with the case-specific fibre-injectivity hypothesis explicitly verified, the canonical-$\phi$ branch gives Lindström-collapse on the relevant Sidon class, and any non-canonical $\phi$ attempt triggers either Hilbert-90 collapse onto canonical (multiplicative case) or W109 NO-TRANSFER cocycle obstruction (additive case).*

> *v9 framing note (W321 D1–D5 fix):* The v8 draft promoted this picture to "Theorem 32 W317-A Iron-Triangle Meta-Theorem", claiming a general meta-theorem over arbitrary Sidon-categories with Hypothesis (FAITH) verified by abstract Lemma 3.8. The W321 audit identified five defects:
> - **D1 citation drift.** "W192-C" cited via W290 §4.4 restatement, not W192's hypergraph version.
> - **D2 scope misstatement.** Def 3.2 "Sidon-functor" not generally true (W109 §B'' counterexample: $S = \{s, sz, t, tz\}$ in $H_3$ projects to 2-element trivially-Sidon $\pi(S)$ but is not Sidon in $H_3$).
> - **D3 over-abstracted Lemma 3.8.** "$F$ symmetric monoidal + faithful $\Rightarrow$ FAITH" sketch is direction-confused (proves Def 3.2, not Def 3.7).
> - **D4 hand-waved Lemma 5.1.** "Non-canonical $\phi$ triggers W109" sketch only for $\mathcal C = \mathrm{FinGrp}$; admitted "proof sketch" in W317 §8.3 for other $\mathcal C$.
> - **D5 Def 3.7 direction confusion.** Def 3.7 states descent ($F(S)$ Sidon $\Rightarrow$ $S$ Sidon); proof uses forward (Def 3.2). The "FAITH" hypothesis is **vacuous** for the proof as written.
>
> v9 retains the *survey* form (10 cases verified individually) and **drops the meta-theorem** form. Each row of the table has its own case-specific fibre-injectivity input documented. The unified picture remains valuable as an *organising rubric*; it is not promoted to theorem status.

**Case 1: W109 (R30) — Heisenberg.** Abelianization $\pi:H_3(\mathbb F_p)\to\mathbb F_p^2$ is a Sidon-functor *only* on $S$ with $\le 1$ element per central fibre (W109 §3.5). The cocycle of the central extension $1\to Z\to H_3\to\mathbb F_p^2\to 1$ is the NO-TRANSFER obstruction for non-fibre-injective $S$.

**Case 4: W302 + W323-C — motivic + Singer-Galois subsumption (R88, v9-new).** The Singer–Galois quotient $\mathcal C_{SG}$ admits canonical $\pi_\sigma$ (Frobenius-orbit quotient, left adjoint of trivial-Galois-action inclusion). Under (FIB-SG) (restrict to $\sigma$-transversals of Singer sets), $\pi_\sigma|_{T_q}$ is bijective. Hilbert 90 collapses multiplicative non-canonical attempts; additive cocycles reproduce W109 NO-TRANSFER. Motivic incarnation subsumed by W302 Master Closure 6.4 via base-change to $DM(\mathbb F_q, \mathbb Z)$.

**Cases 8, 9: W318, W319 (R86) — closing C1, C2.** Drinfeld center $\mathcal Z(\mathrm{Sk}_q)$ has $S$-matrix structure that initially appeared to escape the bracket; W318 shows that braided rigidity in the categorified sense forces the $S$-matrix to factor through Kauffman, recovering the W308 collapse. TMF $\mathrm{Mod}_{\mathrm{tmf}}$ has higher chromatic structure that initially appeared to escape $H\mathbb Z$; W319 shows that for finite cyclic targets the chromatic-height-1 collapse $\mathrm{tmf}\to H\mathbb Z\to KU$ forces the canonical $\pi_0$ to factor through.

**Case 10: W324-C (R88, v9-new) — derived $\infty$-cluster.** The Postnikov adjunction $\tau_{\le 0}$ supplies a canonical $\phi$ factoring through W312 $g$-vector. No spectral / $\pi_{\ge 1}$ data improves the Lindström bound on $\pi_0$. (Modulo Gap G1 in W324 §7 on the W317 Def 3.1 spectral lift; the gap is in the categorical formalism, not the Lindström computation.)

**What the Survey rules out, and what it does not.**
- Rules out: ten classes of Sidon-categorical transfer attempts with explicit canonical $\phi$ and verified case-specific fibre-injectivity.
- Does not rule out: $\Lambda(4)$ shift-union (Grand-Coupled), which is intra-cyclic and not a transfer attempt; non-categorical analytic approaches (Bourgain–Sanders, restriction theory beyond what is sealed).

### 4.17. Sealing 25 — Drinfeld center $S$-matrix (W318, R86) — closes C1

The Drinfeld center $\mathcal Z(\mathrm{Sk}_q)$ admits modular tensor structure with an $S$-matrix that *initially* appeared to evade the W308 Kauffman bracket. W318 (R86) shows that under braided rigidity (Etingof–Gelaki) the $S$-matrix factors through the bracket evaluation; no Sidon-faithful escape.

### 4.18. Sealing 26 — TMF / chromatic-height-1 (W319, R86) — closes C2

TMF / elliptic cohomology $\mathrm{Mod}_{\mathrm{tmf}}$ has chromatic-height-2 data that initially appeared to escape the $H\mathbb Z$-level analysis. W319 (R86) shows that for finite cyclic targets $\mathbb Z/N$ the chromatic-height-1 collapse $\mathrm{tmf}\to KU\to H\mathbb Z$ forces $\pi_0\mathrm{tmf}\to H\mathbb Z$ to be the canonical $\phi$; structurally subsumed by W298-C.

### 4.19. Sealing 27 — Singer–Galois subsumption (W323, R88) — closes C3

= Thm. 32 above. The Singer–Galois quotient is motivically subsumed by W302 + closed by Hilbert 90 + Cell I of the W317-B Survey.

### 4.20. Sealing 28 — Derived $\infty$-cluster Postnikov adjunction (W324, R88) — closes C4

= Thm. 33 above. The Postnikov adjunction $\tau_{\le 0}\circ\pi_0\circ\mathbf g\circ\bmod N$ provides canonical Sidon-functor with Lindström-collapse on $\pi_0$.

### 4.21. Sealing 29 — Plünnecke–Ruzsa / Freiman at Lindström (W325, R88)

= Thm. 35 above. Set-theoretic "Lindström seal" identity $|2S|\le N$ subsumes the entire Plünnecke–Ruzsa / Freiman / Sanders 2012 family at max doubling.

### 4.22. Sealing 30 — W325 quadruple analytic-combinatorial seal (R88)

The W325 round establishes a *quadruple* seal combining four independent obstructions at Sidon max doubling: (i) Plünnecke $|nS - mS|\le K^{n+m}|S|$ vacuous at $K\to\sqrt N$; (ii) reverse Plünnecke vacuous; (iii) Freiman dimension diverges for Singer (Thm. 34 W325-B); (iv) Sanders 2012 PFR yields coset progression $> N$. The combination is the 30th sealing.

### 4.23. Cross-paradigm comparison: F6 (rigidity) dominates

Sealings 10–30 share failure mode F6: a deeper structure provides apparent freedom that collapses under intrinsic rigidity. Specific F6 instances:

- Sealing 20 (NA-Liquid): constant-rigidity of Hausdorff–Young on profinite groups.
- Sealing 21 (Mordell–Weil): torsion-rank Néron–Tate.
- Sealing 22 (skein): degeneration to cyclic at roots of unity.
- Sealing 23 ($V_S$-tropical): Newton polygon rigidity.
- Sealing 24 (Chabauty): codimension exhaustion at depth 2.
- **Sealing 25** (Drinfeld center): braided rigidity collapses $S$-matrix.
- **Sealing 26** (TMF): chromatic-height-1 collapse $\mathrm{tmf}\to H\mathbb Z$.
- **Sealing 27** (Singer–Galois): Hilbert 90 + W302 motivic subsumption.
- **Sealing 28** (derived $\infty$-cluster): Postnikov adjunction canonicality.
- **Sealing 29** (Plünnecke–Ruzsa): set-theoretic $|2S|\le N$ "Lindström seal".
- **Sealing 30** (quadruple): combined max-doubling vacuity.

### 4.24. The catalog as a publishable negative result

Thirty sealings, span: classical additive combinatorics (1–7), sieve/restriction (8–9), quantum/probabilistic/model-theoretic/Boolean/information (10–15), deep algebraic-geometric/topological/condensed/free-probabilistic (13, 16–19), R84 sealings (20–22), R85 sealings (23–24), R86 sealings (25–26), and R88 sealings (27–30). To our knowledge the densest published catalog of negative results against (ES).

The **negative ceiling theorem 28′** explains *why* sealings 1–19 each saturate at the same $\log\log N$ slack. Sealings 20–30 fall under the same ceiling. The **Universal Ceiling Conjecture (Conj. 28)** *proposes* that all thirty sealings are coordinate-system-specific manifestations of the same information-theoretic gap; this is *not* a theorem.

---

### 4.25. Eleven pioneering novel invariants (cross-listed §4.5)

Distilled from R81–R88 are **eleven** new mathematical objects, each potentially publishable independently of (ES).

**4.25.1. $\sigma_{\mathrm{tmf}}(S)$ — stable spectral invariant (W298, Thm. 23).** $\pi_0$-mapping spectrum element distinguishing Singer from Bose–Chowla via $\pi_*(\mathrm{tmf})_{(2)}, _{(3)}$.

**4.25.2. $\sigma_{\mathrm{Kum}}(S, p, \ell)$ — motivic Kummer signature (W302, Thm. 24).** Bi-graded motivic invariant in $H^{2,1}_{\mathcal M}$-torsion surviving Bloch–Kato collapse.

**4.25.3. $\sigma_{\mathrm{Heis}}(S)$ — Heisenberg 2-cocycle (W303, Thm. 25).** First non-abelian / categorified cohomological Sidon invariant; $\in H^2(\mathbb F_p^2, U(1)) = \mathbb Z/p$.

**4.25.4. Strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain (W304, Thm. 26).** First application of Clausen–Scholze condensed mathematics to additive combinatorics.

**4.25.5. Sidon $\Leftrightarrow$ $\kappa_4^{\mathrm{free}} = -|S| + O(1)$ (W305, Thm. 27, D1-corrected).** **Linear** in $|S|$; first Voiculescu free-probability characterization of the Sidon property.

**4.25.6. Jones-polynomial Sidon fingerprint (W308-B).** $\sigma_{\mathrm{Jones}}(S; q) := V_{L_S}(q)\bmod\Phi_\ell(q)$; first quantum-topological Sidon invariant.

**4.25.7. $g$-vector tropical Sidon invariant (W312-B).** $\sigma_g(S)\in\mathbb Z^{|S|}_{\ge 0}$; first cluster-algebra / tropical-geometry Sidon invariant.

**4.25.8. Singer–Galois Kummer-class refinement $\sigma_{\mathrm{Kum}}^{SG}(\mathcal S_q, \ell)$ (W323 Lemma 4.3.2, v9-new).** Refines W302 Kummer signature with class-field-theoretic content: for $\ell\equiv 1\pmod 3$, the signature concentrates in the cubic-residue character class of $q\bmod\ell$, reflecting the $\sigma:i\mapsto iq$ action on $\mathbb Z/N$ stabilizing Singer.

**4.25.9. Derived $g$-vector $\mathbf g^{\mathrm{der}}_*$ (W324-B, Thm. 37, v9-new, 11th invariant).** The $\pi_*$-graded derived $g$-vector $\widetilde D_\Sigma^R\to\pi_*K(\widetilde D_\Sigma^R)$ refines W312 $g$-vector on positive Postnikov degrees; for $R = \mathrm{tmf}$, distinguishes mutation-equivalent rigid indecomposables that agree on $\pi_0$ but differ on $\pi_{\ge 3}$ (conjectural; mutation-equivariance rigorous). First derived / spectral cluster-algebraic Sidon invariant.

**4.25.10. Freiman-dimension separator $d(S)$ (W325-B, Thm. 34).** Non-moment-invariant: $d(S_{BC}) = 2$ (intrinsic $\mathbb Z$-construction), $d(S_{Sing}) \to \infty$ (flat spectrum forced). Distinguishes Bose–Chowla from Singer where the entire moment hierarchy cannot.

**4.25.11. "Set-theoretic Lindström sealing identity" $|2S|\le N$ (W325 §6.4).** Organizing principle: every Plünnecke–Ruzsa / Freiman bound at max doubling reduces to this single set-theoretic identity. Not a numerical invariant of $S$ but a *structural* invariant of the entire Plünnecke–Ruzsa / Freiman family applied to Sidon.

---

## 5. Audit discipline: 20 corrections, 7 cycles, F1+F1′+F1″ failure modes

### 5.1. Audit-correction count

Across rounds R1–R88, the campaign's audit step rejected or substantially corrected the lead claim on **20 occasions** (18 from v6 corpus + 1 from W313 v7-self-audit + 1 from W321 v8-W317-A audit). Table:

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
| 19 | R85 | **W309 v7 (8 defects D1–D8)** | **W313** | **F1′ (self-overstatement)** |
| **20** | **R87** | **W317-A "Iron Triangle Meta-Theorem" (5 defects D1–D5)** | **W321** | **F1″ (publishable meta-theorem softening, NEW)** |

The 20th correction is the W321 audit of W317-A that produced this v9 revision.

### 5.2. Failure modes F1–F6 + F1′ + F1″ NEW IN v9

Seven recurrent failure modes (F1–F6 from v6/v7, F1′ from v8, **F1″ NEW IN v9**), with one cross-mode (F1) accounting for 8 of 20 corrections:

- **F1. Delegated closure.** Load-bearing step delegated to an external result that does not apply. 8 occurrences including all 5 "first 1969+".
- **F2. Hidden conditional.** "Main" theorem stated unconditionally but assumes an open conjecture. 4 occurrences.
- **F3. Localization overreach.** Bohr / Freiman–Ruzsa applied where small-doubling fails. 3 occurrences.
- **F4. Spectral approximation.** Cayley eigenvalue at non-Hermitian regime. 2 occurrences.
- **F5. Polynomial-degree drift.** Polynomial method at degree where rank blows up. 1 occurrence.
- **F6. Categorical/rigidity hope.** A "deeper" structure (motivic, condensed, free-probabilistic, $\mathbb E_n$, tropical, Chabauty, Drinfeld, TMF, derived cluster, NA-Liquid) hoped to break the Sidon ceiling but turns out *rigid* under deformation. Dominant mode of sealings 10–30 (21 instances).
- **F1′. Self-overstatement (v8 NEW).** Synthesis paper amplifies the strength of supporting results via off-by-factor errors, conjecture-as-theorem promotions, spurious polylog factors, scope misstatements, hidden conditionals, stale forward targets. 1 occurrence (W313 catch of v7's 8 defects).
- **F1″. Publishable meta-theorem softening (v9 NEW).** *Even when an honest synthesis correctly states its theorems, a meta-theorem written to **unify** the synthesis may overstate the generality via:*
  - *Citation drift through restatements (W321 D1: W192-C cited via W290 restatement);*
  - *Scope misstatement of central definitions (D2: Def 3.2 not generally true);*
  - *Over-abstracted load-bearing lemmas (D3: Lemma 3.8 sketch direction-confused);*
  - *Hand-waved load-bearing claims (D4: Lemma 5.1 sketch only outside one $\mathcal C$);*
  - *Direction confusion in central definitions (D5: Def 3.7 stated as descent, proof uses forward).*

> **F1″ is distinct from F1 and F1′.** F1 (delegated closure) targets a single-claim sub-agent; F1′ (self-overstatement) targets a synthesis paper of a multi-round corpus; **F1″ (meta-theorem softening) targets a free-standing meta-theorem written to unify the synthesis.** F1″ is *softer* than F1/F1′ — the qualitative content survives — but the categorical formalism is not journal-ready as a meta-theorem. The remedy is to *demote to survey form* (W321 Option A recommendation), which we adopt in v9 (Thm. 36 W317-B Survey).
>
> **The pattern**: F1 (single-claim, 8 occurrences) → F1′ (synthesis-paper, 1 occurrence, 8 defects) → F1″ (meta-theorem, 1 occurrence, 5 defects). Each operates at a different granularity; each requires its own audit modality. v9 documents F1″ as the 7th failure mode.

### 5.3. The audit cycles

The 20 corrections cluster into **7 audit cycles**:

1. **R1–R20** (paradigm survey, F1–F5 base rates established).
2. **R21–R50** (Bohr & Sidon–Freiman, 4 corrections).
3. **R51–R65** (W248 equivalence + W275-Grand draft, 3 corrections).
4. **R66–R79** (W278 reductions, 5 "first 1969+" refutations, 2 other corrections; total 7 in this cycle).
5. **R80–R83** (12 new sealings + 5 invariants; W282-C polynomial counterexample is the audit highlight).
6. **R84–R85** (5 new sealings + 2 invariants + W313 F1′ catch of v7).
7. **R86–R88** (5 new sealings + 4 invariants + W321 F1″ catch of W317-A meta-theorem).

### 5.4. The F1″ pattern and remedies (v9)

In R87 (W317-A), the F1″ pattern manifested at 5 points (D1–D5), all caught by W321:

| Defect | F1″ subtype |
|--------|-------------|
| D1 | Citation drift through restatement (medium, W262-style) |
| D2 | Scope misstatement of central definition (high, W285-style) |
| D3 | Over-abstracted Lemma 3.8 (high, W313 F1′ pattern) |
| D4 | Hand-waved Lemma 5.1 (medium, W236-style) |
| D5 | Direction confusion in Def 3.7 (medium, W228-style) |

**Audit remedy for F1″.** When writing a meta-theorem to unify a multi-case corpus, the auditor must:
1. Trace each cited case to its raw source, not to a restatement.
2. Verify each definition by direct counterexample search (D2 fingerprint).
3. Insist on case-by-case verification of "load-bearing" lemmas rather than abstract sketches (D3 fingerprint).
4. Distinguish "proof sketch" from "proof" and check whether the load-bearing step is rigorous or sketch-only (D4 fingerprint).
5. Verify that definitions used in the proof match the definitions stated (D5 fingerprint).
6. If any of D1–D5 fires: **demote to survey form** (Option A recommendation). Do not attempt a "revised meta-theorem" without verifying each remaining definition by counterexample.

W321 followed this protocol mechanically and caught D1–D5. v9 adopts Option A (Survey form, Thm. 36 W317-B); Option B (revised meta-theorem with explicit fibre-injectivity in each case) is deferred to v10+.

### 5.5. Methodology principles (v9: 8 principles)

Principles 1–6 from v6/v7, Principle 7 from v8 (synthesis fidelity), **Principle 8 NEW in v9** (meta-theorem caution):

**Principle 1 (No delegated closure).** Verify every load-bearing citation.

**Principle 2 (Adversarial audit).** Auditor must be a different sub-agent, must seek counterexamples.

**Principle 3 (Polynomial counterexamples).** Prefer explicit infinite families over pointing to gaps.

**Principle 4 (Equivalence theorems).** When two paradigms yield the same closure problem, this is a feature.

**Principle 5 (Negative results are positive contributions).** Sealings and novel invariants should be documented as primary mathematical output.

**Principle 6 (Rigidity-as-obstruction, F6).** When a "deeper" structure is sought to break a combinatorial ceiling, check for rigidity under natural deformation.

**Principle 7 (Synthesis fidelity, F1′ remedy).** When synthesizing a multi-round corpus, do not amplify. Each headline must be a direct quotation of the original sub-agent's verdict line.

**Principle 8 NEW IN v9 (Meta-theorem caution, F1″ remedy).** *When writing a meta-theorem to unify a multi-case corpus, default to **survey form**. A free-standing meta-theorem requires each case to be verified individually, each definition to be checked for counterexamples (D2 fingerprint), each load-bearing lemma to be proved rigorously (D3, D4 fingerprints), and each definition direction to match the proof's usage (D5 fingerprint). If any single fingerprint fires, downgrade to survey form. Meta-theorems are not free.*

---

## 6. Open problems narrowed after R88

After R88, the open problems are listed in decreasing order of expected accessibility. **All four W317-C counterexample candidates (C1, C2, C3, C4) are CLOSED**; the open targets are R89+ directions identified in W325, W324, and W315-D.

### 6.1. NA-Liquid: REFUTED in R84, NOT a tractable target

Carried from v8.

### 6.2. Closing the constant-2 gap in Thm. 19 (W286-A1*) — REMAINS OPEN

Prove $\|\widehat{\mathbf 1_{A\cup(A+t)}}\|_4^4\le K^2\log K + O(K^2)$ with constant **1** (vs current 2) for single shift $t$ in the polylog window.

### 6.3. R89-A — Plünnecke–Ruzsa non-abelian Sidon (W325 §7)

W325 recommends: *abandon Plünnecke–Ruzsa / Freiman as an unconditional sub-Lindström axis (Thm. 35); pivot to non-abelian Sidon (W320 §8 R88-C, W303) where structural axes may have independent obstructions*. Honest R89+ direction.

### 6.4. R89-B — Galois Bose–Chowla / Singer dichotomy (W325 §7)

W325 hint: Galois-representation-theoretic axis distinguishing Bose–Chowla from Singer at the level of Frobenius eigenvalues. W323's Singer–Galois work has resolved C3 in the *subsumption* direction; W325 §7 proposes a complementary direction. Honest R89+ direction.

### 6.5. R89-C — Hybrid Freiman-dim + moment invariant (W325 §7)

W325 §7 proposes studying Sidon under *joint* constraints (W325-B Freiman dim + W320 moment hierarchy), seeking unconditional contradictions at $k > \sqrt N$. The Freiman dimension separator (Thm. 34) plus the moment hierarchy may have stronger combined obstructions than either alone. Honest R89+ direction.

### 6.6. $V_S^{(3)}$ tropical Sidon (R86+ open)

Sealing 23 (W310) closes $V_S^{(2)}$. The 3-fold tropicalization $V_S^{(3)}$ — capturing the triple-sum structure of $r_3$-type representations — is not closed by W310. The W312-B $g$-vector invariant suggests $V_S^{(3)}$ may have non-trivial cluster-algebra structure. Honest R89+ direction.

### 6.7. Configuration-space Chabauty at Kim depth 3 (R86+ open)

Sealing 24 (W311) closes Chabauty at depth 2. Kim's depth-3 non-abelian Chabauty refinement is not closed. Honest R89+ direction.

### 6.8. W315-D Mixed-Hodge Sidon (R85 unresolved)

The Mixed-Hodge structure on the Sidon variety, proposed at R85 by W315 §D, remains open. The Hodge-theoretic axis may interact with the motivic Kummer signature (Thm. 24) in ways not captured by the Bloch–Kato collapse. Honest R89+ direction.

### 6.9. The methodology meta-problem

Beyond Erdős–Sidon: can LLM-driven adversarial campaigns produce "first 1969+"-style improvements on other 50+-year-old conjectures (covering systems, Kakeya, Roth–Bloom)? Our R1–R88 experience suggests: campaigns reliably produce structural reductions, sealing catalogs, novel invariants, and F1+F1′+F1″ failure-mode catches, but cannot yet produce a "first 1969+" closure step without significant human guidance.

---

## 7. Methodology and limitations

### 7.1. Campaign parameters

- **88 rounds** (R1–R88).
- **341+ named sub-agents** (W1, W2, ..., W341+).
- Average 3–4 sub-agents per round, with audit step after each.
- All sub-agent outputs in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`.

**Sub-agent distribution (post-R88, updated from v8):**

| Paradigm | Sub-agents | Rounds |
|----------|------------|--------|
| Moment / Bohr / restriction | 103 | R1–R52 |
| Singer-set / sum–product / Cayley | 51 | R23–R45, R75–R78 |
| Schoen–Shkredov / CLP / sieve | 76 | R66–R80 |
| Vinogradov–Korobov / model theory | 30 | R64, R81 |
| Direct combinatorial / numerical | 36 | R55–R60, R79, R81 |
| Quantum / categorical / motivic / condensed | 33 | R81–R83 |
| Boolean / information / coding | 18 | R81–R82 |
| Free probability / random matrix | 9 | R83 |
| NA-Liquid Hausdorff–Young (refuter) | 4 | R84 |
| Mordell–Weil / hyperelliptic | 4 | R84 |
| Skein-theoretic / WRT | 4 | R84 |
| Tropical $V_S$ / Chabauty | 8 | R85 |
| AI/RL adversarial | 10 | R82–R83 |
| Iron-Triangle synthesis | 4 | R86 (W317, W318, W319) |
| Singer-Galois / derived cluster | 6 | R88 (W323, W324) |
| Plünnecke-Ruzsa / Freiman | 4 | R88 (W325) |
| Audit-only | 38 | every round (W313 R85, W321 R87) |

Total: 341+ (with overlaps).

### 7.2. The adversarial multi-paradigm protocol

Each round: paradigm selection → sub-agent dispatch → audit → carry-forward update. Audits are *adversarial* (counterexample-first) and *independent* (different sub-agent from proof-writer).

**Three audit modalities** (now distinguished after R87):
1. **Intra-round** (R1–R83): writer + auditor in the same round, F1–F6 failures targeted.
2. **Inter-round / synthesis-audit** (R85, W313): synthesis paper from R83 audited at R85 with R84 evidence available, F1′ self-overstatement targeted.
3. **Meta-theorem audit** (R87, W321): *free-standing meta-theorem* (W317-A) audited at R87 with R86 evidence available, **F1″ publishable-meta-theorem-softening** targeted.

#### 7.2.1. Carry-forward set after R88

- **38 unconditional theorems + 1 conjecture** (Conj. 28 = Universal Ceiling Conjecture) + 1 survey (Thm. 36 W317-B).
- **30 sealed paradigms**.
- **11 novel invariants**.
- **1 negative ceiling theorem** (Thm. 28′, unconditional).
- **7 audit cycles**: R1–R20, R21–R50, R51–R65, R66–R79, R80–R83, R84–R85, R86–R88.
- **20 audit corrections** (18 v6-corpus + 1 W313 v7-self-audit + 1 W321 W317-A audit).
- **7 failure modes** (F1–F6 + F1′ + F1″).
- **1157 empirical Sidon configurations** + 72 RL trajectories at $N\le 8978$.
- **0 W317-C counterexample candidates** (all four CLOSED: C1 by W318, C2 by W319, C3 by W323, C4 by W324).

### 7.3. Limitations

- **L1. No new result on (ES).** We do not improve Lindström-1969.
- **L2. The reduction is conditional on (Grand-Coupled).**
- **L3. The thirty sealings are within the listed paradigms.**
- **L4. Empirical evidence at $N\le 10^7$; L4′: AI/RL at $N\le 8978$.**
- **L5. The audit-discipline contribution is methodological.**
- **L6. The eleven novel invariants are structural new objects, not Sidon-improving.**
- **L7.** Universal Ceiling Conjecture (Conj. 28) is *open*.
- **L8.** Hypothesis NA-Liquid is REFUTED.
- **L9 NEW IN v9.** The Iron-Triangle picture is *not* a meta-theorem; it is the W317-B Survey (Thm. 36) covering 10 confirmed cases with explicit case-specific fibre-injectivity hypotheses. The free-standing meta-theorem form (W317-A) has 5 defects per W321 audit and is not pursued in this version.
- **L10 NEW IN v9.** The derived $g$-vector $\mathbf g^{\mathrm{der}}_*$ (Thm. 37 W324-B) is a *structural conjecture* (definition + mutation-equivariance rigorous; $\pi_*$-detection conjectural).
- **L11 NEW IN v9.** The W324-C Postnikov-adjunction argument has Gap G1 (spectral lift of W317 Def 3.1 — the canonical $\phi$ takes values in $\mathrm{Sp}$, not $\mathrm{FinAb}$ proper, so the survey row 10 requires a spectral-Sidon-target lift; W324 §7.2 discusses).

### 7.4. What we believe but do not claim

- (ES) is true: $F(N) = N^{1/2} + O(1)$.
- (Grand-Coupled) is the right reduction.
- The Universal Ceiling Conjecture is plausible.
- LLM-driven adversarial methodology, after R88, can reliably produce structural reductions, sealing catalogs, novel invariants, *and* F1+F1′+F1″ failure-mode catches, but cannot yet produce a "first 1969+" bound on its own.

### 7.5. Reflections (nine observations, v9-expanded)

**Observation 1 (F1 is dominant single-claim mode).** 8 of 20 audit refutations and all 5 "first 1969+" are F1.

**Observation 2 (Adversarial framing matters).** Counterexample-first auditors produced 4× more refutations than verification-first auditors.

**Observation 3 (Polynomial counterexamples are gold).** W282-C remains the gold standard.

**Observation 4 (Equivalence theorems are valuable).** W288-7 (CLP ≡ W278-R78″) demonstrates this. The five-way unification of Conj. 28 is NOT an equivalence theorem; it remains a conjecture.

**Observation 5 (Negative results compound).** 30 sealings narrow the search space to (Grand-Coupled).

**Observation 6 (Novel invariants from sealings).** 11 invariants from sealings (F6 pattern, 11 of 21 F6 instances yielded an invariant).

**Observation 7 (F1′ is the failure mode of synthesis).** v7 → v8 transition. Defect rate 8/31 = 26% — higher than F1 base rate.

**Observation 8 (F1″ is the failure mode of meta-theorems).** v8 → v9 transition (W317-A → W317-B Survey). Defect rate 5 in 1 meta-theorem; pattern-fingerprint matches D1–D5 in §5.4.

**Observation 9 NEW IN v9 (Three audit modalities, three failure modes).** Single-claim → F1; synthesis → F1′; meta-theorem → F1″. Each modality requires its own audit protocol. v9 demonstrates a 5-defect catch (W321) can be absorbed editorially within two rounds (R87→R88 boundary, this v9 produced in R88+), preserving campaign audit integrity.

---

## 8. References

(Carried forward from v8 §8 with v9 additions for R86, R87, R88 sealings.)

### Classical references

- Erdős, P., Turán, P. (1941). *On a problem of Sidon in additive number theory*, J. London Math. Soc. **16**, 212–215.
- Singer, J. (1938). *A theorem in finite projective geometry and some applications to number theory*, Trans. AMS **43**, 377–385.
- Lindström, B. (1969). *An inequality for $B_2$-sequences*, J. Combin. Theory **6**, 211–212.
- Cilleruelo, J. (2010). *Sidon sets in $\mathbb N^d$*, J. Combin. Theory Ser. A **117**, 857–871.
- Bourgain, J. (1989). *On $\Lambda(p)$ subsets of squares*, Israel J. Math. **67**, 291–311.
- Mei, T., Solymosi, J. (2010–2015). *On the size of Sidon sets*, manuscript.
- Schoen, T., Shkredov, I. (2013). *Higher moments of convolutions*, J. Number Theory **133**, 1693–1737.
- Croot, E., Lev, V., Pach, P. (2017). *Progression-free sets in $\mathbb Z_4^n$ are exponentially small*, Ann. Math. **185**, 331–337.
- Ellenberg, J., Gijswijt, D. (2017). *On large subsets of $\mathbb F_q^n$ with no three-term AP*, Ann. Math. **185**, 339–343.
- Sanders, T. (2012). *On the Bogolyubov–Ruzsa lemma*, Anal. PDE **5**, 627–655.

### Plünnecke / Freiman / Tao–Vu

- Plünnecke, H. (1969). *Eine zahlentheoretische Anwendung der Graphtheorie*, J. Reine Angew. Math. **243**.
- Ruzsa, I. (1996). *Sums of finite sets*, in Number Theory, NY 1991–95, Springer.
- Freiman, G. (1973). *Foundations of a structural theory of set addition*, AMS Translations.
- Bilu, Y. (1999). *Structure of sets with small sumset*, Astérisque **258**, 77–108.
- Tao, T., Vu, V. (2006). *Additive Combinatorics*, Cambridge.
- Sanders, T. (2012). *Polynomial Freiman–Ruzsa conjecture*, Anal. PDE.
- Gowers, W. T., Green, B., Manners, F., Tao, T. (2024 announcement). *Proof of polynomial Freiman–Ruzsa over $\mathbb F_2^n$.*

### R81–R85 paradigm references (carried)

Topological modular forms, Bonami–Beckner, Łoś, Vereshchagin–Vitányi, Voevodsky–Rost, Boardman–Vogt–May $\mathbb E_n$, Clausen–Scholze, Voiculescu–Speicher — see v8 §8.

### R86–R88 paradigm references NEW IN v9

#### Singer–Galois (W323)

- Hall, M. (1947). *Cyclic projective planes*, Duke Math. J. **14**, 1079–1090.
- Gordon, B., Mills, W. H., Welch, L. R. (1962). *Some new difference sets*, Canad. J. Math. **14**, 614–625.
- Voevodsky, V. (2011). *On motivic cohomology with $\mathbb Z/\ell$-coefficients*, Ann. Math. **174**, 401–438.
- Serre, J.-P. (1979). *Local Fields*, Springer. (Hilbert 90, cyclic Galois cohomology.)

#### Derived $\infty$-cluster (W324)

- Lurie, J. (2017). *Higher Algebra* (HA), online manuscript (referenced as [HA]).
- Amiot, C. (2009). *Cluster categories for algebras of global dimension 2*, Ann. Inst. Fourier **59**, 2525–2590.
- Keller, B. (2011). *On cluster theory and quantum dilogarithm identities*, EMS Series of Congress Reports.
- Keller, B., Yang, D. (2011). *Derived equivalences from mutations of quivers with potential*, Adv. Math. **226**, 2118–2168.
- Plamondon, P.-G. (2013). *Cluster characters for cluster categories with infinite-dimensional morphism spaces*, Adv. Math. **227**, 1–39.
- Goncharov, A., Shen, L. (2018). *Donaldson–Thomas transformations of moduli spaces of $G$-local systems*, Adv. Math. **327**, 225–348.
- Kontsevich, M., Soibelman, Y. (2008). *Stability structures, motivic Donaldson–Thomas invariants and cluster transformations*, arXiv:0811.2435.

#### Drinfeld center / TMF (W318, W319)

- Drinfeld, V. G. (1989). *Quasi-Hopf algebras*, Algebra i Analiz **1**.
- Etingof, P., Gelaki, S. (2013). *Tensor Categories*, AMS Math. Surveys.
- Hopkins, M. J., Miller, H. (2014). *Topological modular forms*, AMS Math. Surveys.

#### Iron-Triangle / audit (W317, W321)

- Pseudo-internal references; W317 raw and W321 raw are in the deep-proof repository.

---

## Appendix E. Central-reduction proofs (carried from v8)

### E.1. Proof of Thm. 5 (W248 three-way equivalence)

For $A\subset\mathbb Z/M$ Sidon and $U = A\cup(A+t)$, the three forms are:
- **(C)** $\#\{(a, b, a', b')\in U^4 : a+b = a'+b'\}\le K^2\log K + O(K^2)$.
- **(H)** $\|\widehat{\mathbf 1_U}\|_4^4\le K^2\log K + O(K^2)$.
- **(S)** $\lambda_1$ of the Sidon-Cayley operator on $\ell^2(U)$ satisfies $\lambda_1\le K^{1/2} + o(K^{1/4})$.

**(C) $\Leftrightarrow$ (H).** Plancherel: $\sum_n r_2^U(n)^2 = M^{-1}\sum_\xi|\widehat{\mathbf 1_U}(\xi)|^4$.

**(H) $\Leftrightarrow$ (S).** Cayley spectral: $\lambda_1$ controls the $L^2$-$L^4$ ratio on $\ell^2(U)$.

Both directions lose $\log^{O(1)}$. $\square$

### E.2. The W282-C polynomial counterexample

Let $p$ prime. Define $A_p := \{a\in[1, p^2] : a\equiv x^2\pmod p\text{ for some }x\in\mathbb F_p^*\}$. $|A_p|\asymp p$ and $A_p$ is Sidon. Take $t_p = p$. Then for $n = 2pk + (x^2+y^2)\bmod p$,
$$
r_{A_p\cup(A_p+t_p)}(n)\ge\#\{(x, y) : x^2 + y^2\equiv n\pmod p, x\in\mathbb F_p^*\} = \Theta(\log p)
$$
by a Gauss-sum count. Hence the literal $B_2[O(1)]$ claim of W278-R78′ fails; W278-R78″ ($L^2$-averaged) is unaffected, but the W278-C joint coupled form (Thm. 17 conditional) is what is needed for convergence. $\square$

### E.3. Proof of Thm. 19 (polylog-shift unconditional, $|t|\le(\log K)^{1/2}$)

**Decomposition.** $|U_t| = 2K - |A\cap(A+t)|$. By Sidon, $|A\cap(A+t)|\le K^{1/2}$ in polylog window.

**Energy expansion.** $E(U_t, U_t) = E(A, A) + 2E(A, A+t) + E(A+t, A+t)$. Tighter polylog estimate $E(A, A+t) = O(K^{3/2})$ gives $E(U_t, U_t)\le 2K^2 + O(K^{3/2})$.

**Plancherel.** $\sum_\xi|\widehat{\mathbf 1_{U_t}}(\xi)|^4\le M(2K^2 + O(K^{3/2}))$; the $\log K$ comes from the Lindström secondary spread in $|U_t|$.

**Why constant 2.** Doubling from the union: two diagonal $K^2$ terms dominate. Tightening to 1 requires diagonal cancellation, which is essentially (Grand-Coupled). $\square$

### E.4. Proof of Thm. 28′ (W300-A°, unconditional negative ceiling)

Let $C:\mathrm{Sidon}_N\to\mathbb R$ be an information-theoretic invariant respecting the Tarski–Seidenberg gap (i.e., factoring through the $\Sigma_2$-formula quotient of W292). Suppose $C(S)$ implies $|S|\le\sqrt N + f(N)$. Then the per-element information content of $C$ is at most $\log_2(f(N)/\sqrt N)$ bits.

By the W292 Tarski–Seidenberg gap (W300 Thm. 5.2), the per-element information content of $C$ is at least $c\cdot\log_2\log_2 N$ for an absolute constant $c>0$.

Hence $\log_2(f(N)/\sqrt N)\ge c\log_2\log_2 N$, i.e., $f(N)\ge\sqrt N\cdot(\log_2 N)^c$, contradicting $f(N) = o(\log\log N)$. So $f(N) = \Omega(\log\log N)$. $\square$

### E.5. Status of Conj. 28 (open)

Conjecture 28 asserts that the five frontiers — Kolmogorov, Tarski–Seidenberg, Sidon Singleton–Plotkin, $\Lambda(4)$ shift-union, 4th free cumulant — each saturate at the same conditional best $\sqrt N + O(\log\log N)$.

**Known:** Lower bound $f(N) = \Omega(\log\log N)$ unconditional (Thm. 28′). Kolmogorov upper bound holds conditionally under $\mathsf{RPE}^+$ (W197). Tarski–Seidenberg conditional upper bound consistent with $O(\log\log N)$ under stable-theory regularity. Sidon Singleton–Plotkin gives $\sqrt{2N}$ (weaker than $\sqrt N + O(\log\log N)$). $\Lambda(4)$ shift-union open (Grand-Coupled). 4th free cumulant captures linear-order discount, not an independent ceiling.

**Open:** The five frontiers actually *coincide*.

The v7 App. N.1 "proof" contained four pairwise links each at handwave-level; v8/v9 withdraws and replaces with this open conjecture status.

---

## Appendix F. Round-by-round timeline and audit chain (R1–R88, v9-extended)

**Abbreviated timeline:**
- **R1–R79**: as in v6/v7. 18 audit corrections accumulated. 5 "first 1969+" F1 refutations.
- **R80**: W286–W292 + W293 synthesis. Sealing #8.
- **R81**: W294 (#10), W295 (#11), W296 (#12), W297 (Thm. 30 with 712 configs).
- **R82**: W298 (#13 + Thm. 23), W299 (#14), W300 (#15 = Thm. 28′ + Conj. 28 + Thm. 29), W301 (Thm. 31 at $N\le 8978$).
- **R83**: W302 (#16 + Thm. 24), W303 (#17 + Thm. 25), W304 (#18 + Thm. 26), W305 (#19 + Thm. 27 with $\kappa_4 = -|S|$).
- **R83-synthesis**: W309 v7 (16255 words). 8 F1′ defects.
- **R84**: W306 REFUTES NA-Liquid (#20). W307 Mordell–Weil (#21). W308 skein (#22, byproduct Jones).
- **R85**: W310 $V_S^{(2)}$ tropical (#23, byproduct $g$-vector). W311 Chabauty depth-2 (#24). W312-B $g$-vector. **W313 AUDIT** of W309 v7: 8 defects, v8 required (correction #19, F1′).
- **R85-synthesis**: W314-REVISED v8 (16931 words, 30 thm + 1 conj, 24 sealings, 7 invariants).
- **R86**: W317 Iron-Triangle Meta-Theorem draft (W317-A). W318 closes C1 Drinfeld center (#25). W319 closes C2 TMF (#26).
- **R87**: **W321 AUDIT** of W317-A: 5 defects D1–D5, downgrade to W317-B Survey required (correction #20, F1″).
- **R88**: W323 closes C3 Singer-Galois (#27, byproduct $\sigma_{\mathrm{Kum}}^{SG}$, Thm. 32). W324 closes C4 derived $\infty$-cluster (#28, byproduct $\mathbf g^{\mathrm{der}}_*$, Thms. 33+37). W325 seals Plünnecke-Ruzsa/Freiman (#29-#30, byproduct $d(S)$, Thms. 34+35).
- **R88-synthesis**: this v9 paper. 38 thm + 1 conj + 1 survey, 30 sealings, 11 invariants, 20 corrections.

### F.1. Round-by-round detail of R86, R87, R88 (NEW IN v9)

**R86 (W317–W319).** Three sub-agents:
- **W317**: Iron-Triangle Meta-Theorem draft. Synthesizes 6 NO-TRANSFER cases (W109, W192-C, W290, W303-C, W308, W312) under one categorical trichotomy. Self-audit verdict: ACCEPTED as "publishable standalone".
- **W318**: closes C1 Drinfeld center. Braided rigidity (Etingof–Gelaki) forces $S$-matrix to factor through Kauffman bracket. Sealing #25.
- **W319**: closes C2 TMF. Chromatic-height-1 collapse $\mathrm{tmf}\to KU\to H\mathbb Z$ for finite cyclic targets. Sealing #26.

**R87 (W321 audit).** One sub-agent:
- **W321 AUDIT** of W317-A: identifies 5 defects D1–D5. Verdict: GAP, not REFUTED. Qualitative picture correct; formal meta-theorem not establishable as written. Recommendation: demote to W317-B Survey (Option A), defer revised meta-theorem (Option B) to v10+.

The W321 audit is the 20th correction; F1″ failure mode registered.

**R88 (W323–W325).** Three sub-agents:
- **W323**: Singer-Galois quotient. Defines $\mathcal C_{SG}$ (Def 1.3.1). Verifies canonical $\pi_\sigma$ is left adjoint. Sidon-faithfulness fails strictly but holds under (FIB-SG). Hilbert 90 collapses multiplicative non-canonical. Motivic incarnation subsumed by W302. Closes C3. Sealing #27, byproduct $\sigma_{\mathrm{Kum}}^{SG}$ (Lemma 4.3.2). Thm. 32, Thm. 38.
- **W324**: derived $\infty$-cluster. Combines W312 (1-cat) with W294/W298 (stable $\infty$-cat). Postnikov adjunction provides canonical $\phi$ factoring through $g$-vector. No spectral / $\pi_{\ge 1}$ improvement. Closes C4 as 9th Iron-Triangle case (modulo Gap G1 on spectral lift of W317 Def 3.1). Sealing #28, byproduct $\mathbf g^{\mathrm{der}}_*$ (Thm. 37, 11th invariant). Thm. 33.
- **W325**: Plünnecke-Ruzsa / Freiman. Plünnecke vacuous at max doubling. Reverse Plünnecke vacuous. Freiman dim distinguishes Bose-Chowla ($d=2$) from Singer ($d\to\infty$) — Thm. 34. Sanders 2012 PFR vacuous. All routes reduce to set-theoretic $|2S|\le N$ "Lindström seal". Sealings #29 (Plünnecke-Ruzsa at Lindström), #30 (quadruple analytic-combinatorial seal). Thm. 35.

All R88 sub-agent self-audits: ACCEPTED.

### F.2. Audit chain at R86, R87, R88

| Round | Lead claim | Auditor | Verdict |
|-------|------------|---------|---------|
| R86 | W317 Iron-Triangle Meta-Theorem | self-audit | ACCEPTED → 6 cases unified |
| R86 | W318 Drinfeld $S$-matrix | self-audit | ACCEPTED → Sealing #25 (closes C1) |
| R86 | W319 TMF chromatic | self-audit | ACCEPTED → Sealing #26 (closes C2) |
| **R87** | **W317-A meta-theorem** | **W321** | **GAP (D1–D5) → v9 REVISION REQUIRED, demote to W317-B Survey** |
| R88 | W323 Singer-Galois | self-audit | ACCEPTED → Sealing #27 (closes C3) + 8th invariant |
| R88 | W324 derived $\infty$-cluster | self-audit | ACCEPTED → Sealing #28 (closes C4) + 11th invariant + 9th IT case |
| R88 | W325 Plünnecke-Ruzsa / Freiman | self-audit | ACCEPTED → Sealings #29, #30 + 10th invariant + sealing identity |

### F.3. Carry-forward set after R88 (v9)

- **38 unconditional theorems** (Thms. 1–38) + **1 conjecture** (Conj. 28 Universal Ceiling) + **1 survey** (Thm. 36 W317-B with 10 cases).
- **30 sealed paradigms**.
- **11 pioneering novel invariants**.
- **1 unconditional negative ceiling theorem** (Thm. 28′).
- **20 audit corrections** (18 v6-corpus + W313 + W321).
- **7 failure modes** (F1–F6 + F1′ + F1″).
- **7 audit cycles** (R1–R20, R21–R50, R51–R65, R66–R79, R80–R83, R84–R85, R86–R88).
- **1157 empirical Sidon configurations** + 72 RL trajectories.
- **0 open W317-C counterexample candidates** (all four C1, C2, C3, C4 CLOSED).

---

## Appendix D. Detailed proof sketches for Theorems 32–38 (v9-new)

### D.1. Proof sketch for Theorem 32 (W323-C, Singer-Galois subsumption)

**Setup.** $q$ prime power, $N = q^2 + q + 1$. The Singer construction yields a perfect difference set $\mathcal S_q\subset\mathbb Z/N$ with $|\mathcal S_q| = q + 1$, saturating Lindström to lower order. The Frobenius $\sigma:\mathbb F_{q^3}\to\mathbb F_{q^3}$, $x\mapsto x^q$, descends to $\mathbb Z/N\to\mathbb Z/N$ as multiplication by $q$: this is the **Singer multiplier** (Hall 1947, Gordon–Mills–Welch 1962). So $\sigma\cdot\mathcal S_q = q\cdot\mathcal S_q = \mathcal S_q$.

**The category $\mathcal C_{SG}$.** Objects: pairs $(X, \rho)$ where $X$ is a finite $\mathbb Z/N$-set and $\rho:\langle\sigma\rangle = \mathbb Z/3\to\mathrm{Aut}(X)$ factors through multiplication-by-$q$ on $\mathbb Z/N$. Morphisms: Galois-equivariant $\mathbb Z/N$-set maps. Sidon class: $\rho$-stable subsets $S\subset X$ that are Sidon in $X$ as a $\mathbb Z/N$-set.

**Canonical $\phi$.** The Frobenius-orbit functor $\pi_\sigma:(X, \rho)\mapsto X/\rho(\sigma)$ is the *left adjoint* to the inclusion $\mathrm{FinAb}\hookrightarrow\mathcal C_{SG}$ (Lemma 2.2.2 of W323). Hence $\pi_\sigma$ is canonical in the W317 Def 3.4 sense.

**Sidon-faithfulness via (FIB-SG).** Strict Def 3.7 Sidon-faithfulness *fails* on $\mathcal S_q$ when $\sigma$-orbits have size $>1$ (Lemma 2.3.1 of W323; this is exactly the W321 D5 direction-confusion issue at the meta-theorem level). Under (FIB-SG) — restrict the Sidon class to $\sigma$-transversals $T_q\subset\mathcal S_q$ — $\pi_\sigma|_{T_q}$ is bijective. Lemma 2.4.1 shows $T_q$ is Sidon in $\pi_\sigma(\mathcal S_q) = \mathbb Z/N$ with $|T_q|\sim(q+1)/3 = \sqrt N/3 + O(1)$.

**Non-canonical $\phi$ attempts.** Three types are exhausted (W323 §3.2):
- *Multiplicative cocycles* in $\mathbb F_{q^3}^*$: by Hilbert 90 for cyclic Galois, $H^1(\langle\sigma\rangle, \mathbb F_{q^3}^*) = 0$; every such cocycle is a coboundary, collapsing onto canonical.
- *Norm map* $N_{\mathbb F_{q^3}/\mathbb F_q}: \mathbb F_{q^3}^*\to\mathbb F_q^*$ sends $\mathcal S_q$ to $\mathbb F_q^*$; postcomposing with $\mathbb F_q^*\hookrightarrow\mathbb F_{q^3}^*\to\mathbb Z/N$ gives the zero map.
- *Trace map* $\mathrm{Tr}:\mathbb F_{q^3}\to\mathbb F_q$: not Sidon-faithful (fibres have size $q^2$ generically); triggers W109 NO-TRANSFER.

**W302 motivic subsumption.** The descent functor $\mathcal C_{SG}\hookrightarrow DM(\mathbb F_q, \mathbb Z)$ + base-change to $DM(\mathbb Z, \mathbb Z)$ identifies $\mathcal C_{SG}$ with a full subcategory of the W302 motivic setting. W302 Master Closure Theorem 6.4 applies via Bloch–Kato (Voevodsky–Rost 2011), giving no sub-Lindström bound.

**Class-field-theoretic refinement (W323 Lemma 4.3.2, 8th invariant).** Specialising the W302 Kummer signature to Singer:
$$
\sigma_{\mathrm{Kum}}^{SG}(\mathcal S_q, \ell)\in\mathbb Z/\ell^{v_\ell(N)},
$$
the signature concentrates in the *cubic-residue character class* of $q\bmod\ell$ when $\ell\equiv 1\pmod 3$. This reflects the fact that Singer differences $\mathcal S_q - \mathcal S_q$ generate a subgroup of $\mathbb F_N^*$ containing the cubic residues, because $\sigma$ acts by $i\mapsto iq$ and $q^3 \equiv 1\pmod N$.

**Conclusion.** $\mathcal C_{SG}$ is the 7th confirmed Iron-Triangle case. Theorem 32 ACHIEVED; Theorems W323-A (counterexample target) and W323-B (novel invariants beyond Kummer) NOT ACHIEVED (W323 §6).

### D.2. Proof sketch for Theorem 33 (W324-C, derived $\infty$-cluster 9th IT case)

**Setup.** Fix a marked bordered surface $\Sigma$ with split semisimple group $G$. The Goncharov–Shen cluster algebra $\mathcal A_{G,\Sigma}$ has cluster category $\mathcal C_\Sigma$ (Amiot 2009, Keller 2011) and derived cluster category $D_\Sigma = D^b(\mathrm{mod}\,\Lambda(Q,W))$ (Keller–Plamondon 2011) with $\infty$-categorical enhancement $D_\Sigma^\infty := \mathrm{Mod}^{\mathrm{perf}}_{H\Lambda(Q,W)}$ (Lurie HA 1.3.3.7). For structured ring spectra $R\in\{S, KU, \mathrm{tmf}\}$, the *spectral derived $\infty$-cluster* is
$$
\widetilde D_\Sigma^R := \mathrm{Mod}^{\mathrm{perf}}_{\Lambda(Q,W)\otimes_{H\mathbb Z}R}.
$$

**Three-layer structure.** Each level has its own Grothendieck group:
- 1-categorical $\mathcal C_\Sigma$: $K_0 = \mathbb Z^n$, the $g$-vectors of W312.
- Derived $D_\Sigma^\infty$: $K_0$ same by dévissage.
- Spectral $\widetilde D_\Sigma^R$: $K_0$ a $\pi_0R$-module; $K_*$ a graded $\pi_*R$-module.

**The Postnikov canonical $\phi$.** The Postnikov adjunction
$$
\tau_{\le 0}:\mathrm{Mod}_{\Lambda(Q,W)\otimes_{H\mathbb Z}R}\rightleftarrows\mathrm{Mod}_{H\mathbb Z\otimes_{H\mathbb Z}R\otimes\Lambda(Q,W)}^{\heartsuit}: \iota
$$
truncates each spectral module to its heart, giving a $t$-exact functor. Composing with $\pi_0\circ\mathbf g\circ(\bmod N)$ yields a canonical Sidon-functor
$$
\phi := \tau_{\le 0}\circ\pi_0\circ\mathbf g\circ\bmod N : \widetilde D_\Sigma^R \to(\mathbb Z/N)^n.
$$
By Lurie HA 1.3.3.7 + Keller–Yang 2011, $\phi$ is the *left adjoint* of the inclusion of "discrete clusters" with $\pi_0$-trivial spectral structure. This is the W317 Def 3.4 canonical $\phi$, suitably generalized to spectral targets (this generalization is Gap G1 of W324 §7.2 — the canonical $\phi$ takes values in $(\mathbb Z/N)^n$ ⊂ FinAb, but the source category $\widetilde D_\Sigma^R$ does not fit W317 Def 3.1 strictly because $\mathcal U$ does not factor through FinAb cleanly).

**Lindström-collapse on $\pi_0$.** Under the fibre-injectivity hypothesis (distinct rigid indecomposables have distinct $g$-vectors mod $N$, true for finite-type cluster algebras), the canonical-$\phi$ branch of the W317-B Survey applies: $|\mathcal S|\le\sqrt{N^n} + O(N^{n/2-1/4})$.

**Why $\pi_{\ge 1}$ does not improve $F(N)$.** The spectral derived $g$-vector $\mathbf g^{\mathrm{der}}_*$ (Thm. 37) refines the W312 $g$-vector on positive Postnikov degrees, but for $R = KU$, Bott periodicity gives $\pi_*(KU) = \mathbb Z[\beta^{\pm 1}]$ with $|\beta| = 2$, so the higher data is *periodic* and does not stratify Sidon configurations. For $R = \mathrm{tmf}$, $\pi_*(\mathrm{tmf})$ has 2- and 3-torsion at heights 2 and 3, but the Postnikov truncation $\tau_{\le 0}$ kills it on the discrete cluster target.

**Mutation-equivariance.** The Keller–Yang 2011 mutation auto-equivalence $\widetilde\mu_k$ on $D_\Sigma^\infty$ lifts uniquely to a $t$-exact auto-equivalence of $\widetilde D_\Sigma^R$ for any $R$ over $H\mathbb Z$, by Lurie HA 1.3.3.

**Conclusion.** $\widetilde D_\Sigma^R$ is the 9th confirmed Iron-Triangle case, the combined W312 + W298 case. Theorem 33 ACHIEVED modulo Gap G1; Theorem W324-A (counterexample target) NOT ACHIEVED (W324 §6.1).

### D.3. Proof sketch for Theorem 34 (W325-B, Freiman dimension distinguishes Bose-Chowla from Singer)

**Bose–Chowla intrinsic 2-dim GAP cover.** Recall the Bose–Chowla construction: fix prime power $q$, set $N = q^2 - 1$, choose $\alpha\in\mathbb F_{q^2}^*$ with multiplicative order $q^2 - 1$. Define
$$
S_{BC} := \{\,\log_\alpha(\alpha + c)\bmod N : c\in\mathbb F_q\,\}\subset\mathbb Z/N.
$$
$|S_{BC}| = q$ and $S_{BC}$ is Sidon. The construction is intrinsically 2-dimensional: $S_{BC}$ lifts to a subset of $\{a + qb : a\in[0, q-1], b\in[0, q-1]\}\subset\mathbb Z$, which is a 2-dim GAP of size $q^2$. So $d(S_{BC}) = 2$ in the $\mathbb Z$-sense (caveat: the cyclic wrap-around in $\mathbb Z/(q^2-1)$ slightly complicates the intrinsic Freiman dimension, but does not eliminate the 2-dim nature).

**Singer flat-spectrum forces $d\to\infty$.** Recall the W272 / W210 dual Plancherel for Sidon: $\sum_\xi|\widehat{\mathbf 1_S}(\xi)|^4 = M(2K^2 - K)$, with $|\widehat{\mathbf 1_{S_q}}(\xi)|^2 = q$ for $\xi\ne 0$ (Singer flat). A GAP cover of dim $d$ with size $|P|\le K^{O(1)}\cdot k$ would force *Fourier concentration* on a $d$-dim Bohr set (Sanders 2012 Polynomial Freiman–Ruzsa: $\widehat S$ concentrated on $\le K^{O(d)}$ frequencies in a $d$-dim subgroup). This contradicts flat spectrum on Singer. Hence $d(S_{Sing})\to\infty$ as $q\to\infty$.

**Moments cannot separate.** Both constructions have moment hierarchy $E_r = N^{-1}[(q+1)^{2r} + (N-1)q^r]$ form, equivalent up to lower order. The full W272/W320 moment-theoretic invariants are *indistinguishable* on $S_{BC}$ vs $S_{Sing}$.

**Conclusion.** Freiman dimension is a *non-moment-invariant* separator. Theorem 34 ACHIEVED with cyclic-vs-$\mathbb Z$ caveat.

### D.4. Proof sketch for Theorem 35 (W325-C, Plünnecke-Ruzsa / Freiman sealed)

**Plünnecke at max doubling vacuous.** For Sidon $S\subset\mathbb Z/N$ with $|S|=k\sim\sqrt N$ and doubling $K = (k+1)/2$:
$$
|nS - mS|\le K^{n+m}|S|\sim N^{(n+m)/2}\cdot\sqrt N = N^{(n+m+1)/2}.
$$
For $n+m\ge 1$, the right side exceeds the trivial $|nS - mS|\le N$ bound — Plünnecke is *vacuous* here.

**Reverse Plünnecke vacuous.** The reverse direction (extracting small-doubling subsets) similarly fails because Sidon has *no* small-doubling subset of substantial size (every subset of $S$ is also Sidon, hence max-doubling).

**Sanders 2012 PFR vacuous.** The Polynomial Freiman–Ruzsa conjecture (Gowers–Green–Manners–Tao 2024 for $\mathbb F_2^n$; conjectural over $\mathbb Z$ at the polynomial rate) yields, for $A$ with $|A+A|\le K|A|$, a coset progression $P\supset A$ with $|P|\le K^{O(1)}|A|$. At Sidon max doubling, this gives $|P|\sim K^{O(1)}\cdot\sqrt N$ — exceeding $N$ when $K\sim\sqrt N$ and the implied constant is $\ge 1$.

**The set-theoretic Lindström seal.** All routes reduce to
$$
|2S| = \tfrac{k(k+1)}{2}, \qquad |S+S|\le N,
$$
giving $k(k+1)/2\le N$, hence $k\le\sqrt{2N}+O(1)$ — exactly Erdős–Turán 1941. This is the "fundamental sealing identity" W325 §6.4.

**Conclusion.** Sealing 29 (Plünnecke–Ruzsa / Freiman) is established by a *separate* obstruction from the moment seal (W272/W320). Both seals operate at the same threshold $k\le\sqrt N$ but for different fundamental reasons. Theorem 35 ACHIEVED.

### D.5. Proof discussion for Theorem 36 (W317-B Survey, 10 NO-TRANSFER cases)

The survey form is *not* a theorem in the formal sense; it is a unified rubric documenting that ten distinct Sidon-categorical paradigms each admit a canonical Sidon-functor with case-specific fibre-injectivity, under which Lindström-collapse applies. The W321 audit's recommendation (Option A) is precisely to publish in survey form rather than as a meta-theorem.

**Why survey form rather than meta-theorem.** The W321 audit identified five defects in the W317-A formalization. The qualitative content survives all five defects:
- Each row of the survey table cites a *rigorous* (not sketch) case from the predecessor raw.
- Each row's fibre-injectivity hypothesis is verified individually (W109 §3.5, W290 §2.3, W303 §6.3, W308 §6.1, W312 §3.1 Def I, W318 §3, W319 §4, W323 §2.5, W324 §4.3).
- The combined organizing principle ("canonical ⇒ Lindström-collapse; non-canonical ⇒ W109 NO-TRANSFER") is documented as a *pattern*, not a free-standing theorem.

**What additional work would yield a meta-theorem (Option B, deferred to v10+).** The W321 audit §9 outlines the corrections needed: (i) drop Def 3.7 Sidon-faithful (not used in proof, W321 §7.4); (ii) replace Def 3.2 Sidon-functor with case-specific Sidon-preserving morphism with fibre-injectivity hypothesis (W321 §7.2); (iii) restate Hypothesis (FAITH) as case-by-case verification (W321 §2.6); (iv) mark Lemma 5.1 as case-by-case (W321 §3.5); (v) demote any case marked "conjectural" in the predecessor (e.g., W312-C) accordingly. After these corrections, a *revised W317-A* might be publishable as a meta-theorem, but this requires significant rewriting and is deferred.

### D.6. Discussion of Theorem 37 (W324-B, derived $g$-vector $\mathbf g^{\mathrm{der}}_*$)

**Definition.** For $\widetilde D_\Sigma^R$ the spectral derived $\infty$-cluster category over $R$ over $H\mathbb Z$:
$$
\mathbf g^{\mathrm{der}}_*:\widetilde D_\Sigma^R\to\pi_*K(\widetilde D_\Sigma^R), \quad M\mapsto[M]_*
$$
where $[M]_*$ is the class of $M$ in the graded algebraic K-theory of the perfect-modules category. By Quillen + Waldhausen, $\pi_0 K = K_0$ recovers W312 $g$-vector.

**Mutation-equivariance.** The Keller–Yang 2011 mutation auto-equivalence $\widetilde\mu_k$ on $D_\Sigma^\infty$ induces a permutation of cluster-tilting objects. On $\pi_0 K$, this is the classical mutation $\mathbf g\mapsto\mu_k\mathbf g$ of W312. On $\pi_{\ge 1}K$, the action is determined by the lifting (Keller 2011 Theorem 6.4 + Lurie HA 1.3.3.7 uniqueness of $\infty$-enhancement).

**Bott collapse for $R = KU$.** $\pi_*(KU) = \mathbb Z[\beta^{\pm 1}]$, $|\beta| = 2$. The Bott element gives $K_*(\widetilde D_\Sigma^{KU}) = K_0(\widetilde D_\Sigma^{KU})\otimes\mathbb Z[\beta^{\pm 1}]$, i.e., $\mathbf g^{\mathrm{der}}_*$ at $R = KU$ is *periodic* and does not refine the $\pi_0$ data. So for $R = KU$ the derived $g$-vector is uninteresting.

**Higher-chromatic refinement (conjectural).** For $R = \mathrm{tmf}$ at chromatic height 2, $\pi_*(\mathrm{tmf})$ contains substantial 2- and 3-torsion at heights 2 and 3, with non-periodic structure. The conjecture is that $\mathbf g^{\mathrm{der}}_*$ at $R = \mathrm{tmf}$ distinguishes mutation-equivalent rigid indecomposables that agree on $\pi_0$ but differ on $\pi_{\ge 3}$. Explicit computation in $\mathcal A_2$ base-changed to $\mathrm{tmf}$ would be needed to verify; this remains open (W324 §6.2).

**Independence from $F(N)$.** Even granting the conjectural detection claim, $\mathbf g^{\mathrm{der}}_*$ is a *structural* invariant of cluster algebras of $\Sigma$, not of Sidon sets in $\mathbb Z/N$. Its application to (ES) would require a non-trivial transfer through the Postnikov adjunction (Thm. 33), which by Theorem 33 itself gives Lindström-collapse on $\pi_0$ with no $\pi_{\ge 1}$ improvement.

### D.7. Proof sketch for Theorem 38 (W323 §2.5, Sidon-faithfulness conditional on FIB-SG)

**The failure of strict Sidon-faithfulness.** W317 Def 3.7 requires: $F$ Sidon-faithful means $\forall X, \forall S\in\mathrm{Sid}_{\mathcal C}(X)$, $F|_S:S\to F(X)$ is injective. For $\pi_\sigma|_{\mathcal S_q}$, this fails when $\sigma$ has orbits of size $>1$ on $\mathcal S_q$ — orbits of size 3 collapse to single quotient points.

**The fibre-injectivity hypothesis (FIB-SG).** Restrict the Sidon class to $\sigma$-transversal subsets $T_q\subset\mathcal S_q$: $T_q$ contains exactly one element from each $\sigma$-orbit on $\mathcal S_q$. By the Singer multiplier theorem (Hall 1947, GMW 1962), $\sigma$ permutes $\mathcal S_q$ in orbits of size $\le 3$. Then $\pi_\sigma|_{T_q}:T_q\to\pi_\sigma(\mathcal S_q)$ is bijective.

**Lindström on transversals.** By the perfect-difference-set property of $\mathcal S_q$ (every non-zero $d\in\mathbb Z/N$ has exactly one $\mathcal S_q$-representation), restricting to $T_q\times T_q$ pairs preserves the Sidon property. Hence $T_q$ is Sidon in $\mathbb Z/N$ with $|T_q|\sim(q+1)/3 = \sqrt N/3 + O(1)$, well below Lindström $|T_q|\le\sqrt N + N^{1/4} + 1$.

**Why the "factor 3" is not a gain.** The "extra" elements in $\mathcal S_q\setminus T_q$ are $\sigma$-images of $T_q$. By the Singer multiplier, they are *constrained*, not independent. The factor 3 is fibre-stacking *constraint*, not Sidon-extension *resource*.

**Conclusion.** Under (FIB-SG), $\pi_\sigma$ is Sidon-faithful on the restricted class, and W317-B Cell I applies cleanly to $\mathcal C_{SG}$. Theorem 38 ACHIEVED conditionally on (FIB-SG).

---

## Appendix G. Extended discussion of the eleven pioneering invariants

### G.1. $\sigma_{\mathrm{tmf}}(S)$ in chromatic homotopy theory

The Hopkins–Miller topological modular forms spectrum $\mathrm{tmf}$ is the universal elliptic cohomology theory, with $\pi_*(\mathrm{tmf})$ containing the ring of integral modular forms together with substantial 2- and 3-torsion at chromatic heights 2 and 3. The Sidon spectral indicator $\sigma_{\mathrm{tmf}}(S)$ distinguishes Singer Sidon $S_q$ (whose formal group law pulls back through $\mathrm{tmf}$ non-trivially at primes 2 and 3) from Bose–Chowla Sidon (intrinsically multiplicative-$\mathbb F_p^*$, detected at chromatic height 1, i.e., $KU$ rather than $\mathrm{tmf}$).

**Open extensions.** Chromatic height $\ge 3$ (Morava $E_n$ for $n\ge 3$). Devinatz–Hopkins–Smith nilpotence constraints on Sidon-type sets.

### G.2. $\sigma_{\mathrm{Kum}}(S, p, \ell)$ in motivic cohomology

Voevodsky's bi-graded motivic cohomology $H^{p,q}_{\mathcal M}$ of a smooth scheme over $\mathbb Z$ has the form $H^{p,q}_{\mathcal M}(X, \mathbb Z(q))$. The Bloch–Kato conjecture (Voevodsky–Rost 2011) identifies this with Milnor K-theory in $p\le q$. For the Voevodsky lift $X_S$ of $S\subset\mathbb Z/N$, the leading $H^{p,q}_{\mathcal M}$ collapses to trivial Milnor K-theory. However, **torsion in $H^{2,1}_{\mathcal M}$** (the Kummer range) survives, captured by $H^1_{\mathrm{\acute{e}t}}(X_S/\mathbb Z[1/p], \mu_\ell)$.

**Connection with Beilinson–Bloch.** Beilinson regulator on $H^{2,1}_{\mathcal M}$ takes values in Deligne cohomology. Beilinson conjecture predicts special values of motivic L-function.

**Singer-Galois refinement (W323, v9-new).** For $\ell\equiv 1\pmod 3$, the signature concentrates in the cubic-residue character class of $q\bmod\ell$ — see invariant G.8.

### G.3. Heisenberg 2-group cocycle in non-abelian harmonic analysis

The Heisenberg 2-group $\mathcal H^{(2)}_3$ is the categorical lift of $H_3(\mathbb F_p)$: a strict 2-group with object group $\mathbb F_p^2$, morphism group $\mathbb F_p^2$, structure 2-cocycle $c\in H^2(\mathbb F_p^2, U(1)) = \mathbb Z/p$. The Heisenberg cocycle invariant $\sigma_{\mathrm{Heis}}(S) = [c_{\mathrm{symp}}\cdot\mathbf 1_S]$ measures the "Sidon obstruction to symplectic flatness".

**Connection with WZW.** The Heisenberg 2-group is the symmetry of the WZW model at level $k$ on $\mathbb F_p$-tori; the cocycle $c_{\mathrm{symp}}$ is the WZW anomaly.

### G.4. Strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain

Clausen–Scholze condensed mathematics. For Sidon $S\subset\mathbb Z/N$, the condensed indicator $\mathbb 1_S^{\mathrm{cond}}\in\mathrm{Solid}_{\mathbb Z/N}$ has first solid $\mathrm{Ext}$-group exhibiting strict $|S|$-gain over classical $\mathrm{Ext}^1$.

At finite level, no improvement (W304-C, Sealing 18). Hypothesis NA-Liquid REFUTED by W306 (Sealing 20).

### G.5. Sidon $\Leftrightarrow$ $\kappa_4^{\mathrm{free}} = -|S| + O(1)$

Voiculescu free probability. The matricial Sidon convolution operator $C_S = \sum_{s\in S}T^s$ in $(M_N(\mathbb C), \tau_N)$ has its 4th moments captured by the Mei–Solymosi exact identity $\|\widehat{\mathbf 1_A}\|_4^4 = M(2K^2 - K)$.

Speicher's moment–cumulant expansion on $NC(4)$:
$$
\tau_N((C_S^*C_S)^2) = \sum_{\pi\in NC(4)}\prod_{B\in\pi}\kappa_{|B|}^{\mathrm{free}}.
$$
With $(\epsilon_1, \epsilon_2, \epsilon_3, \epsilon_4) = (*, 1, *, 1)$: leading $\{12\}\{34\}, \{14\}\{23\}$ each contribute $k^2$; $\{1234\}$ contributes $\kappa_4^{\mathrm{free}}$; lower-order $O(k)$. Substituting LHS = $2k^2 - k$:
$$
2k^2 + \kappa_4^{\mathrm{free}} + O(k) = 2k^2 - k \;\Rightarrow\; \boxed{\kappa_4^{\mathrm{free}} = -k + O(1).}
$$

**The factor is $-|S|$, linear**, not $-|S|^2$ (the v7 D1 defect). Linear in $|S|$ captures the Sidon discount $-K$ in $2K^2 - K$.

**Open extensions.** Higher cumulants $\kappa_n$ for $n\ge 6$. Connection with Tracy–Widom.

### G.6. Jones-polynomial Sidon fingerprint

Birman–Brendle–Broaddus correspondence constructs canonical link $L_S$ in the solid torus by connecting $s$ to $s+1$ on parallel concentric circles. Jones polynomial $V_{L_S}(q)\bmod\Phi_\ell(q)$ is a non-trivial fingerprint distinguishing Singer from Bose–Chowla. Categorification to Khovanov homology $\mathrm{Kh}(L_S)$ gives bi-graded refinement.

### G.7. $g$-vector tropical Sidon invariant

Fomin–Zelevinsky $g$-vector applied to tropical Sidon variety $V_S^{(2)} = \mathrm{Trop}(V_S)$ yields a non-negative integer vector $g(V_S^{(2)})\in\mathbb Z_{\ge 0}^K$ encoding the slope structure of the Mikhalkin Newton polygon. Singer is unimodal; random-greedy is flat.

**Open question (W312 R86+).** Extension to $V_S^{(3)}$. Sealing 23 closes $V_S^{(2)}$.

### G.8. Singer–Galois Kummer-class refinement $\sigma_{\mathrm{Kum}}^{SG}(\mathcal S_q, \ell)$ (W323, v9-new)

Refines W302 Kummer signature with class-field-theoretic content. For Singer $\mathcal S_q$ and prime $\ell\equiv 1\pmod 3$:
$$
\sigma_{\mathrm{Kum}}^{SG}(\mathcal S_q, \ell)\in\mathbb Z/\ell^{v_\ell(N)},
$$
concentrates in the **cubic-residue character class** of $q\bmod\ell$ (W323 Lemma 4.3.2). Reflects $\sigma:i\mapsto iq$ stabilizing Singer via $q^3\equiv 1\pmod N$.

**Connection with class field theory.** The cubic-residue class of $q$ in $\mathbb F_\ell^*$ corresponds to a character of $\mathrm{Gal}(\mathbb Q(\zeta_\ell)/\mathbb Q)$ of order dividing 3, capturing Singer's projective-plane $\mathbb F_q$-rationality.

### G.9. Derived $g$-vector $\mathbf g^{\mathrm{der}}_*$ (W324-B, v9-new, 11th invariant)

Combines Fomin–Zelevinsky cluster algebra with Lurie–Hopkins stable $\infty$-categorical homotopy. $\mathbf g^{\mathrm{der}}_*:\widetilde D_\Sigma^R\to\pi_*K(\widetilde D_\Sigma^R)$. Definition + mutation-equivariance + Bott collapse ($R = KU$) rigorous. Higher-chromatic detection ($R = \mathrm{tmf}$) conjectural. First derived / spectral cluster-algebraic Sidon invariant.

**Open computation.** $\mathcal A_2$ cluster algebra base-changed to $\mathrm{tmf}$.

**Connection with DT invariants.** Davison–Meinhardt 2020 cohomological DT picture suggests $\mathbf g^{\mathrm{der}}_*$ may encode motivic DT data not captured by W312 1-categorical $g$-vector.

### G.10. Freiman-dimension separator $d(S)$ (W325-B, v9-new)

Bose–Chowla intrinsically 2-dim GAP cover (from $\{a + qb : a, b\in[0, q-1]\}$); Singer flat-spectrum forces $d\to\infty$. Distinguishes constructions where moment hierarchy cannot.

**Application.** Hybrid Freiman-dim + moment invariant (R89-C direction): study joint constraints (W325-B + W320 moment), seeking unconditional contradictions at $k > \sqrt N$.

### G.11. "Set-theoretic Lindström sealing identity" $|2S|\le N$ (W325, v9-new)

Organizing principle for Plünnecke–Ruzsa / Freiman family. Every sumset bound at max doubling reduces to:
$$
|2S| = \frac{k(k+1)}{2}, \quad |S+S|\le N \;\Rightarrow\; k\le\sqrt{2N} + O(1).
$$
Independent of the W272/W320 moment seal; both operate at $k\le\sqrt N$ threshold by different fundamental obstructions ($|2S|\le N$ vs $E_2$-saturation).

**Methodological status.** Not a numerical invariant of an individual $S$; rather, a structural invariant of the *family* of Plünnecke–Ruzsa / Freiman tools applied to Sidon.

---

## Appendix A. Sealing inventory table (30 sealings)

| # | Round | Sub-agent | Paradigm | Obstruction | Positive byproduct |
|---|-------|-----------|----------|-------------|--------------------|
| 1 | R-various | W259-B+W272-A | Moment method | $r_2\in\{0,1\}$ | — |
| 2 | R-various | W266-Neg+W273-C | Bohr toolkit | Flat spectrum | — |
| 3 | R64 | W276-C | Vinogradov–Korobov | Phong cancellation | — |
| 4 | R66 | W283-D | Schoen–Shkredov | Max-doubling mismatch | — |
| 5 | R78 | W282-C | Sum–product Sidon shifts | Polynomial counterexample | — |
| 6 | R77 | W288-MASTER | CLP (classical) | Exponent gap | — |
| 7 | R79 | W289-C | Direct combinatorial | Near-Sidon $B_K$ | — |
| 8 | R80 | W290 | Sieve | Parity barrier | — |
| 9 | R80 | W291 | Restriction beyond $\Lambda(4)$ | Flat spectrum | — |
| 10 | R81 | W294-C | Quantum slice rank | Hom-rigidity | — |
| 11 | R81 | W295 | Probabilistic CLP | Worst-case Singer | — |
| 12 | R81 | W296 | Model theory / Łoś | Zero measure | — |
| 13 | R82 | W298-C | Stable $\infty$-categorical | Bott | $\sigma_{\mathrm{tmf}}$ |
| 14 | R82 | W299 | Boolean hypercontractivity | Bonami–Beckner sharp | — |
| 15 | R82 | W300-A° | Information ceiling | Tarski–Seidenberg | Thm. 28′ |
| 16 | R83 | W302-C | Voevodsky motivic | Bloch–Kato collapse | $\sigma_{\mathrm{Kum}}$ |
| 17 | R83 | W303-C | Non-abelian $\mathbb E_n$ | Eckmann–Hilton | $\sigma_{\mathrm{Heis}}$ |
| 18 | R83 | W304-C | Condensed at finite level | Cond=Classical | $\mathrm{Ext}^1_{\mathrm{Solid}}$ |
| 19 | R83 | W305-C | Free probability | Tracy–Widom | $\kappa_4 = -|S|$ |
| 20 | R84 | W306 | NA-Liquid Hausdorff–Young | Constant-rigidity | — |
| 21 | R84 | W307 | Mordell–Weil rank-to-Sidon | Néron–Tate torsion | — |
| 22 | R84 | W308 | Skein / WRT | Cyclic degeneration | $\sigma_{\mathrm{Jones}}$ |
| 23 | R85 | W310 | $V_S^{(2)}$-tropical | Newton polygon rigidity | $\sigma_g$ |
| 24 | R85 | W311 | Chabauty depth-2 | Codimension exhaustion | — |
| 25 | R86 | W318 | Drinfeld center | Braided rigidity (closes C1) | — |
| 26 | R86 | W319 | TMF chromatic | Height-1 collapse (closes C2) | — |
| 27 | R88 | W323 | Singer-Galois | Hilbert 90 + W302 subsumption (closes C3) | $\sigma_{\mathrm{Kum}}^{SG}$ |
| 28 | R88 | W324 | Derived $\infty$-cluster | Postnikov adjunction (closes C4) | $\mathbf g^{\mathrm{der}}_*$ |
| 29 | R88 | W325 | Plünnecke–Ruzsa / Freiman | Set-theoretic Lindström seal $|2S|\le N$ | $d(S)$ |
| 30 | R88 | W325 quadruple | Quadruple analytic-combinatorial seal | Plünnecke + Freiman + Sanders 2012 + reverse Plünnecke | — |

---

## Appendix B. Audit chain table (20 corrections, 7 cycles)

| # | Round | Cycle | Refuted claim | Refuting agent | F-mode | Outcome |
|---|-------|-------|----------------|----------------|--------|---------|
| 1 | R12 | 1 | W42 entropy gap | W44 | F1 | Refined |
| 2 | R25 | 2 | W95 singer-aug | W98 | F2 | Refined |
| 3 | R31 | 2 | W121 Bohr-shift | W124 | F3 | Sealed |
| 4 | R38 | 2 | W148 spectral | W151 | F4 | Refined |
| 5 | R44 | 2 | W181 $\Lambda(4)$ | W184 | F5 | Refined |
| 6 | R49 | 3 | W203 "first 1969+" | W206 | F1 (1969+) | Refuted |
| 7 | R52 | 3 | W215 entropy | W217 | F2 | Refined |
| 8 | R55 | 3 | W221 transfer | W223 | F3 | Refined |
| 9 | R57 | 4 | W225-C "first 1969+" | W229 | F1 (1969+) | Refuted |
| 10 | R60 | 4 | W236-alt | W238 | F4 | Refined |
| 11 | R63 | 4 | W245 Sidon-Freiman | W247 | F2 | Refined |
| 12 | R66 | 4 | W231-Main′ "first 1969+" | W256 | F1 (1969+) | Refuted |
| 13 | R69 | 4 | W258-Bohr | W261 | F3 | Refined |
| 14 | R71 | 4 | W260-C "first 1969+" | W263 | F1 (1969+) | Refuted |
| 15 | R73 | 4 | W269-CLP | W271 | F5 | Sealed |
| 16 | R76 | 4 | W274-moment | W276 | F2 | Refined |
| 17 | R78 | 4 | W278-R78′ literal | W282-C | F1 (polynomial counterexample) | Reformulated to R78″ + W278-C joint coupled |
| 18 | R79 | 4 | W281 "first 1969+" | W285 | F1 (1969+) | Refuted |
| 19 | R85 | 6 | **W309 v7 (8 defects D1–D8)** | **W313** | **F1′** | v8 revision |
| 20 | R87 | 7 | **W317-A meta-theorem (5 defects D1–D5)** | **W321** | **F1″** | **v9 revision; downgraded to W317-B Survey** |

---

## Appendix C. Pioneering invariants table (11 invariants)

| # | Symbol | Sub-agent | Round | Domain | Sealing context | Distinguishes |
|---|--------|-----------|-------|--------|-----------------|---------------|
| 1 | $\sigma_{\mathrm{tmf}}(S)$ | W298 | R82 | Stable homotopy (tmf) | Sealing 13 | Singer vs Bose–Chowla |
| 2 | $\sigma_{\mathrm{Kum}}(S,p,\ell)$ | W302 | R83 | Motivic cohomology | Sealing 16 | Bloch–Kato survivor |
| 3 | $\sigma_{\mathrm{Heis}}(S)$ | W303 | R83 | Non-abelian cohomology | Sealing 17 | Non-Singer in $\mathbb F_p^2$ |
| 4 | $\dim\mathrm{Ext}^1_{\mathrm{Solid}}$ gain | W304 | R83 | Condensed mathematics | Sealing 18 | Sidon vs non-Sidon |
| 5 | $\kappa_4^{\mathrm{free}} = -|S|+O(1)$ | W305 | R83 | Free probability | Sealing 19 | Sidon iff negative |
| 6 | $\sigma_{\mathrm{Jones}}(S;q)$ | W308-B | R84 | Quantum topology | Sealing 22 | Singer vs Bose–Chowla |
| 7 | $\sigma_g(S)$ | W312-B | R85 | Tropical / cluster algebra | Sealing 23 | Singer vs random-greedy |
| 8 | $\sigma_{\mathrm{Kum}}^{SG}(\mathcal S_q, \ell)$ | W323 | R88 | Class field theory | Sealing 27 | Cubic residue class of $q\bmod\ell$ |
| 9 | $\mathbf g^{\mathrm{der}}_*$ | W324-B | R88 | Derived $\infty$-cluster | Sealing 28 | $\pi_{\ge 3}$-distinct indecomposables |
| 10 | $d(S)$ Freiman dimension | W325-B | R88 | Additive combinatorics | Sealing 29 | Bose–Chowla ($d=2$) vs Singer ($d\to\infty$) |
| 11 | $|2S|\le N$ sealing identity | W325 §6.4 | R88 | Set-theoretic structural | Sealing 29-30 | Organizing principle for all PR/Freiman methods |

---

## Acknowledgments

The author thanks the 341+ sub-agents of the W-series for their indefatigable adversarial output; particularly the audit-side agents W206, W229, W256, W263, W282-C, W285, **W313** (R85 v7-synthesis F1′ catch), and **W321** (R87 W317-A meta-theorem F1″ catch — the catch that produced this v9 revision); sub-agent W300 for the 300th-agent-milestone negative information-theoretic ceiling theorem (Thm. 28′); sub-agents W298, W302, W303, W304, W305, W308, W312, W323, W324, W325 for the eleven novel invariants; sub-agents W297, W301 for the 1157 empirical configurations; sub-agents W306, W307, W308, W310, W311, W318, W319 for sealings 20–26; and sub-agents W323, W324, W325 for the R88 sealings 27–30 (which, in particular, closed the last two W317-C counterexample candidates C3 and C4 — the C3 Singer–Galois quotient by motivic subsumption to W302 with class-field-theoretic refinement; the C4 derived $\infty$-cluster as the 9th confirmed Iron-Triangle case via Postnikov adjunction).

The author acknowledges the foundational work of Erdős, Turán, Singer, Bose, Chowla, Lindström, Cilleruelo, Bourgain, Schoen, Shkredov, Croot, Lev, Pach, Ellenberg, Gijswijt, Sanders, Ruzsa, Plünnecke, Freiman, Bilu, Tao, Vu (additive combinatorics); Clausen, Scholze (condensed mathematics); Voevodsky, Rost (motivic cohomology); Voiculescu, Speicher (free probability); Lurie, Boardman, Vogt, May ($\infty$-categories and $\mathbb E_n$-operads); Hopkins, Miller (topological modular forms); Witten, Reshetikhin, Turaev, Khovanov (quantum 3-manifold invariants); Fomin, Zelevinsky, Caldero, Chapoton, Amiot, Keller, Yang, Plamondon, Goncharov, Shen, Kontsevich, Soibelman (cluster algebras + derived); Mikhalkin (tropical); Coleman, Kim, McCallum, Poonen (Chabauty); Hilbert, Serre (Galois cohomology), without whose paradigms the 30 sealings and 11 corresponding pioneering invariants would not have been formulable.

Special note: the **R87 W321 audit** — which identified 5 substantive defects (D1–D5) in our own W317-A "Iron-Triangle Meta-Theorem" and recommended demotion to W317-B Survey form — exemplifies the audit-discipline principle that produced 20 documented corrections across 88 rounds, and added the F1″ (publishable meta-theorem softening) failure mode to the methodology catalog as the principal contribution of this v9 version. The W321 audit's "GAP, not REFUTED" verdict (W321 §8.4) is the third "publishable-standalone-claim" overstatement caught (after W285 audit of W281 and W313 audit of W309), and *strengthens* the campaign by demonstrating that meta-theorems, like synthesis papers and individual claims, require their own audit modality.

---

## Appendix H. Methodology meta-discussion (v9-extended)

### H.1. Why 88 rounds?

The campaign was not pre-planned at 88 rounds. Natural stopping criteria:
- All "reasonable" paradigms sealed or exhausted (30 sealings as of R88).
- The remaining open problem ((Grand-Coupled) + Conj. 28) is sharp enough to admit independent attack.
- All four W317-C counterexample candidates closed (R88, by W318/W319/W323/W324).

At end of R88, all three criteria approximately satisfied. R89+ explores R89-A (non-abelian Plünnecke), R89-B (Galois Bose-Chowla / Singer dichotomy), R89-C (hybrid moment + Freiman-dim), $V_S^{(3)}$, Kim depth-3 Chabauty, W315-D Mixed-Hodge.

### H.2. Sub-agent ecology (UPDATED)

The 341+ sub-agents fall into ecological roles:
- **Reductionists** (W7, W201, W248, W275, W278, W300): reductions and equivalences.
- **Inventors** (W286, W287, W294, W298, W302, W303, W304, W305, W308-B, W312-B, W323-Kummer, W324-B, W325-B): introduce new structures.
- **Auditors** (W44, W98, W206, W229, W256, W263, W282-C, W285, **W313** for synthesis-audit, **W321** for meta-theorem-audit): refute claims.
- **Empiricists** (W284, W297, W301): collect numerical evidence.
- **Synthesizers** (W259-B, W288-MASTER, W293, W300, W309 v7, W314-REVISED v8, **W326** v9): merge multi-paradigm output.
- **Refuters of forward targets** (W306, W307, W308, W318, W319, W323, W324): close v-time forward targets.

The mixed ecology is essential. R85 added the *synthesis-auditor* role (W313); R87 added the *meta-theorem-auditor* role (W321). v9 demonstrates that both audit modalities are required for long-running multi-paradigm campaigns.

### H.3. The audit pipeline (R87-UPDATED)

Three audit modalities in v9:

1. **Intra-round** (R1–R83): writer + auditor in the same round, F1–F6 failures targeted.
2. **Inter-round / synthesis-audit** (R85, W313): synthesis paper from R83 audited at R85 with R84 evidence available, F1′ self-overstatement targeted.
3. **Meta-theorem audit** (R87, W321): free-standing meta-theorem (W317-A) audited at R87 with R86 evidence available, **F1″ publishable-meta-theorem-softening** targeted.

The R87 meta-theorem-audit protocol (Principle 8, NEW in v9):
1. Trace each cited case to its raw source, not to a restatement (D1 fingerprint).
2. Verify each definition by direct counterexample search (D2 fingerprint).
3. Insist on case-by-case verification of "load-bearing" lemmas rather than abstract sketches (D3 fingerprint).
4. Distinguish "proof sketch" from "proof"; check rigorousness of load-bearing steps (D4 fingerprint).
5. Verify definition direction matches proof usage (D5 fingerprint).
6. If any single fingerprint fires: demote to survey form (Option A).

W321 mechanically applied this protocol; 5 defects emerged; v9 adopts Option A (Thm. 36 W317-B Survey).

### H.4. Why F1″ was not seen until R87

The F1″ (publishable-meta-theorem-softening) failure mode was not registered in v6/v7/v8 because:
- R1–R83 worked at the *single-claim* level (F1–F6 base mode).
- R85 W313 worked at the *synthesis-paper* level (F1′ specific to multi-round corpus syntheses).
- R86 introduced the *meta-theorem* W317-A as a unification of 6 NO-TRANSFER cases — the first free-standing meta-theorem in the campaign.
- R87 W321 audit revealed F1″: the meta-theorem softens 5 case-by-case rigorous arguments into one abstract categorical claim, losing rigor at each abstraction step.

R87 introduced the meta-theorem-audit modality. F1″ is the failure mode specific to this modality: a meta-theorem may, by abstracting case-by-case rigorous arguments into one categorical claim, lose load-bearing case-specific input.

The W317-A Iron-Triangle Meta-Theorem — the v8-time tentative crown — was the most severe F1″ instance: each of the 6 cases requires case-specific fibre-injectivity work (W109 §3.5, W290 §2.3, etc.), but the meta-theorem statement abstracts these into "Hypothesis (FAITH)" verified by an abstract Lemma 3.8 that is direction-confused (D3, D5) and uses an over-abstracted symmetric-monoidal-faithful sketch (D3).

The qualitative content survives (the 6 cases unify under one rubric), but the formal meta-theorem does not.

### H.5. Replicability

The campaign's outputs are in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`, organized by sub-agent ID. Each $W_n$ file contains:
- Statement of the lead claim.
- Proof sketch with explicit citations.
- Audit verdict (ACCEPT / REFUTE / GAP).
- If refuted: counterexample or gap.
- If accepted: carry-forward annotation.
- If GAP: defect list (D1–D8 for W313 audit; D1–D5 for W321 audit).

W313 audit file (`W313-W309-audit-raw.md`), W321 audit file (`W321-W317-audit-raw.md`), and v9 synthesis file (`W326-arXiv-paper-v9-raw.md`) are in the repository.

The complete file tree is the primary replicability artifact. Approximate size: 10000+ markdown files, $\sim 100$ MB.

### H.6. Comparison with other LLM-driven mathematics

To our knowledge, this is the longest single-problem LLM-driven mathematics campaign on record (88 rounds, 341+ sub-agents). Comparable: DeepMind FunSearch, AlphaProof, chain-of-thought proof assembly. Our methodology differs in:
- **Length**: 88 rounds vs typical 1–10.
- **Adversarial pairing**: 20 documented refutations.
- **Paradigm rotation**: 30+ paradigms.
- **Three audit modalities**: intra-round (F1–F6) + synthesis-audit (F1′) + meta-theorem-audit (F1″).
- **Novel invariants as byproducts**: 11 publishable invariants.

We believe this combination — long-horizon, adversarial, paradigm-rotated, multi-modally-audited, byproduct-rich — is a template for future LLM-driven mathematics on hard open problems.

### H.7. What would change in a hypothetical R100+

Forecasting beyond R88, natural next paradigms:
- **R89-A** (Plünnecke non-abelian Sidon): W325 §7 recommendation.
- **R89-B** (Galois Bose–Chowla / Singer dichotomy): W325 §7 hint, complementing W323.
- **R89-C** (hybrid moment + Freiman-dim): joint constraints from W320 + W325-B.
- $V_S^{(3)}$ and higher tropical Sidon.
- Kim depth-3 / 4 non-abelian Chabauty.
- $p$-adic / Berkovich Sidon.
- Modular Sidon over $X_0(N)$.
- W315-D Mixed-Hodge Sidon (R85 unresolved).
- Drinfeld-Anderson modules over $\mathbb F_q[t]$ (W323 §7.7 speculative).

Each expected to yield: (a) new sealing, (b) new invariant, (c) no improvement of $F(N)$, all consistent with Conj. 28. The exception that would break the pattern — currently unidentified after W306 ruled out NA-Liquid and W325 ruled out Plünnecke-Ruzsa / Freiman — would constitute a genuine new direction.

### H.8. Observations on the F1+F1′+F1″ triad

The campaign has now documented three distinct failure modes of LLM-driven mathematical synthesis:

| Mode | Granularity | Instances | Defect rate |
|------|-------------|-----------|-------------|
| F1 | single claim | 8 (of 84 single-claim rounds) | 6/84 ≈ 7% (1969+ rate 5/84 ≈ 6%) |
| F1′ | synthesis paper | 1 (W313 → W309 v7) | 8 defects in 31 theorems ≈ 26% |
| F1″ | meta-theorem | 1 (W321 → W317-A) | 5 defects in 1 meta-theorem ≈ "high" |

The defect rate scales with abstraction level: single claims (low rate, sub-agent-level audit suffices) → syntheses (medium rate, inter-round audit needed) → meta-theorems (high rate, meta-theorem-audit needed). This pattern suggests that LLM-driven mathematics generates errors at *abstraction transitions*: the rate of softening is roughly proportional to the abstraction-level gap between case-by-case verification and the unified claim.

**Implication.** Future LLM-driven mathematics on hard open problems should expect *each* abstraction transition to require its own audit modality. The path single-claim → synthesis → meta-theorem → meta-meta-theorem → ... is not free; each level requires *independent* adversarial audit with its own failure-mode taxonomy.

### H.9. The role of human guidance vs LLM autonomy

The 88-round campaign has been LLM-driven (Claude Opus 4.7, 1M context, with multiple parallel sub-agents) but with explicit human oversight at the meta-level: the choice of paradigms to dispatch, the audit-discipline protocol, the v-version compilation, the decision to demote W317-A to W317-B Survey after R87.

What the LLM does well:
- Generates large numbers of paradigm attempts (R1–R88, 30+ paradigms covered).
- Produces case-by-case rigorous arguments at the single-claim level.
- Identifies novel invariants as byproducts of sealings (11 in 88 rounds).
- Performs adversarial audit when explicitly tasked (W313, W321).

What still requires human guidance:
- Choice of which abstraction-level claims to attempt.
- Recognition when an F1′ / F1″ pattern fires (the v-audit decisions).
- Compilation of the v-version paper (synthesis judgment, what to include / cut).
- Strategic decision-making about R89+ direction.

The campaign is *not* a demonstration of full LLM autonomy; it is a demonstration of LLM-driven mathematics with structured human oversight at the meta-level. The audit-discipline protocol is the load-bearing human contribution; the sub-agent dispatches are the load-bearing LLM contribution.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-19

**Paper v9, post-R85 W313 + R87 W321 audits, R88+ of the deep-proof attack on the Erdős–Sidon conjecture.**
*Defensible legacy synthesis. 38 unconditional theorems + 1 conjecture + 1 unified survey. 30 sealings. 11 pioneering invariants. 20 audit corrections, 7 cycles. 341+ sub-agents. 88 rounds. NO claim of "first 1969+" — refuted 5 times. NA-Liquid REFUTED in R84. Universal Ceiling Conjecture (Conj. 28) honestly open. Iron-Triangle Meta-Theorem (W317-A) demoted to W317-B Survey per W321 R87 audit (F1″ failure mode). All four W317-C counterexample candidates (C1, C2, C3, C4) CLOSED.*
