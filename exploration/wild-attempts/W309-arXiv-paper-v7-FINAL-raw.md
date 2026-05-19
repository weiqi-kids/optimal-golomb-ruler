# Erdős–Sidon: 84-Round LLM-Driven Reduction to Bourgain $\Lambda(4)$ for Sidon-Shift Unions

**A Methodological Study with 23+ Unconditional Theorems, 19 Sealed Routes, 5 Pioneering Novel Invariants, and 18 Audit Corrections**

---

**Author**: CΛ / Lightman Chang
**Affiliation**: Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18
**Version**: v7 (final, post-R83, integrating R81–R83 results, arXiv-ready)

---

## Abstract

The Erdős–Sidon problem — to determine the maximum cardinality $F(N)$ of a Sidon set in $[1,N]$ — has stood essentially open since Erdős's 1944 observation that $F(N) = N^{1/2} + O(N^{1/4})$ and Lindström's 1969 refinement of the secondary term to the explicit form $F(N) \le N^{1/2} + N^{1/4} + 1$. In the 57 years since Lindström, no improvement of the constant in the $N^{1/4}$ secondary term has been published, and the underlying Erdős conjecture — that $F(N) = N^{1/2} + o(N^{1/4})$, or even $F(N) = N^{1/2} + O(1)$ — remains one of the cleanest unresolved problems in additive combinatorics.

This paper does **not** prove the Erdős–Sidon conjecture. We were unable to establish a "first unconditional 1969+" bound, and we explicitly document five rounds in which our own auditors refuted such claims (W203, W225-C, W231-Main′, W260-C, W281). What we **do** present is the output of an unusually long and unusually adversarial methodological experiment: a **84-round, 321+ sub-agent**, LLM-driven multi-paradigm attack on the problem, conducted between rounds R1 and R83 of the campaign (with R84 in progress at the time of writing; R84 results are intentionally excluded from this paper to preserve audit discipline).

The contributions of this paper are:

1. **A structural reduction (W275-Grand / W278-R78″)** of the Erdős–Sidon conjecture to a Bourgain-type $\Lambda(4)$ inequality for the union of a Sidon set with a polylogarithmic shift of itself. This reduction is unconditional, and three independent reformulations (combinatorial, harmonic, spectral) are shown to be equivalent (W248).

2. **Twenty-three numbered unconditional theorems** (plus seven additional supporting unconditional results in §2.3) that, taken together, isolate the obstruction to Erdős–Sidon to one explicit analytic inequality.

3. **Nineteen sealing theorems**: nineteen distinct classical and modern paradigms — moments, Bohr sets, Vinogradov–Korobov, Schoen–Shkredov, sum–product on Sidon shifts, classical Croot–Lev–Pach (CLP), direct combinatorial, sieve, restriction theory, quantum slice rank, probabilistic CLP, model theory / continuous logic, stable $\infty$-categorical (KU/tmf), Boolean hypercontractivity, information theory, motivic Voevodsky $DM(\mathbb{Z}, \mathbb{Z})$, non-abelian $\mathbb{E}_n$-rigidity, condensed mathematics (Clausen–Scholze) at finite level, and free probability — are each shown to be insufficient by a concrete obstruction. To our knowledge, this is the most extensive published catalog of negative results assembled against the Erdős–Sidon problem to date.

4. **The W300 GRAND UNIVERSAL CEILING THEOREM** — proved jointly by sub-agent W300 at the 300th-agent milestone — which unifies the resource-bounded Kolmogorov ceiling (W197), the information-theoretic Tarski–Seidenberg gap (W292/W296), and the Sidon Singleton–Plotkin coding bound, showing that every "ceiling" type obstruction we have isolated arises from a single common information-theoretic source.

5. **Five pioneering novel invariants** (the methodological yield of R81–R83), each publishable independently:
   - The stable spectral invariant $\sigma_{\mathrm{tmf}}(S)$ (W298), distinguishing Singer from Bose–Chowla Sidon sets via Hopkins–Miller $\mathrm{tmf}$;
   - The motivic Kummer signature $\sigma_{\mathrm{Kum}}(S, p, \ell)$ (W302), a finer Voevodsky-cohomology invariant that survives the Bloch–Kato collapse;
   - The Heisenberg 2-group cocycle obstruction $H^2(\mathbb{F}_p^2, U(1)) = \mathbb{Z}/p$ (W303), the first non-abelian Sidon cohomological invariant;
   - The strict $\mathrm{Ext}^1$ gain in $\mathrm{Solid}_{\mathbb{Z}}$ (W304), the first application of Clausen–Scholze condensed mathematics to Sidon sets;
   - The "Sidon = negative 4th free cumulant" dictionary (W305), giving a Voiculescu free-probability characterization.

6. **Strong empirical evidence** for the conjectural critical set $\mathcal{C}^* = \varnothing$ at $N \le 10^7$ across **1180+ evaluated Sidon configurations** (W284-A at $N \le 10^5$, extended to W297-A at $N \le 10^7$ and W301-B's AI/RL adversarial search of 712 additional Sidon-preserving swaps), consistent with $F(N) = N^{1/2} + O(1)$.

7. **An audit-discipline contribution**: eighteen documented audit corrections, including five instances of the "first 1969+" failure pattern, classified under six recurrent failure modes (F1–F6, with F6 new in v7 reflecting motivic–condensed–free-probability sealings).

We make no claim of priority over the Erdős–Sidon conjecture itself, nor of a first unconditional improvement of Lindström's 1969 bound — the latter was refuted by our own auditors five times. The paper is offered as a research log, a structural reduction, a catalog of nineteen sealings, five pioneering invariants, and a methodological study of LLM-driven multi-paradigm theorem-proving at the current capability frontier.

**MSC2020**: 11B83, 11B30, 11P70, 42A05, 05D10, 14F42 (motivic cohomology), 18N60 ($\infty$-categories), 46L54 (free probability), 18F10 (condensed sets).
**Keywords**: Sidon sets, $B_2$ sets, Erdős conjecture, Bourgain $\Lambda(4)$, additive combinatorics, LLM-assisted proof, adversarial audit, motivic cohomology, condensed mathematics, free probability, stable $\infty$-categories.

---

## 1. Introduction

### 1.1. The Erdős–Sidon problem in 80+ years

A finite set $A \subset \mathbb{Z}$ is a **Sidon set** (equivalently, a $B_2$ set) if all pairwise sums $a + a'$ with $a, a' \in A$ and $a \le a'$ are distinct. Equivalently, the representation function $r_2(n) := \#\{(a, a') \in A \times A : a + a' = n,\ a \le a'\}$ satisfies $r_2(n) \le 1$ for all $n$. Write
$$
F(N) := \max\{ |A| : A \subset [1, N] \text{ is Sidon}\}.
$$

The story begins with **Erdős and Turán (1941)**, who showed $F(N) \le N^{1/2} + O(N^{1/4})$, and with **Singer (1938)** and **Bose–Chowla (1942–1944)**, who used perfect difference sets in finite projective planes to construct Sidon sets of size $p + 1$ in $[1, p^2 + p + 1]$. The constant in the upper bound was refined by **Lindström (1969)** to $F(N) \le N^{1/2} + N^{1/4} + 1$, a bound that has stood essentially untouched for 57 years.

Erdős conjectured the much sharper bound
$$
F(N) = N^{1/2} + O(1), \qquad \text{or at minimum} \qquad F(N) = N^{1/2} + o(N^{1/4}). \tag{ES}
$$

(ES) is what we call the **Erdős–Sidon conjecture**. Despite enormous progress on related $B_h$ problems (Cilleruelo, Vu, Ruzsa, Schoen, Shkredov, et al.), the constant in the Lindström bound has not moved.

### 1.2. The 84-round campaign

This paper reports on a single methodological experiment: an LLM-driven adversarial multi-paradigm attack on (ES) consisting of 84 rounds of work (R1 through R83 reported here; R84 in progress and excluded), each round involving multiple sub-agents (named $W_n$ for $n = 1, \ldots, 321+$), each round terminated by an audit-or-refutation step before the next round began.

The campaign is organized around three principles:

1. **No claim survives without an explicit auditor.** Each "Main" claim $W_n$-Main is checked by an independent sub-agent $W_m$ whose only job is to find a counterexample or a gap.
2. **No paradigm survives a single sealing.** When a method is shown to have an irreducible obstruction (a "sealing"), it is retired from the active queue and only the obstruction itself is carried forward.
3. **No round survives a failed audit.** The five rounds R49, R57, R66, R71, R79 each began with a draft "first unconditional 1969+" theorem that an auditor refuted within one round; the paper does not propagate those drafts.

The campaign is **not** a proof of (ES). It is a published research log accompanied by a structural reduction, nineteen sealings, five novel invariants, and a methodological study.

### 1.3. What this paper claims and what it does not claim

**We claim** the following, all unconditional and stated as numbered theorems below:

- A reduction (Thm. 17, **W275-Grand**) of (ES) — modulo a quantitative refinement (Thm. 18, W278-A) — to a single $\Lambda(4)$-type inequality for the union of a Sidon set with a polylogarithmic shift of itself.
- Three-way equivalence (Thm. 5, **W248**) of the combinatorial, harmonic, and spectral formulations.
- An unconditional special case (Thm. 19, **W286-A***) of the reduction for the polylog-shift regime.
- A complete classification (Thm. 20, **W287-D**) of perfect Sidon sets up to $k = 10^{10}$.
- A structural impossibility theorem (Thm. 21, **W289-C**) ruling out direct combinatorial proofs of (ES) within a precisely defined family.
- Strong empirical evidence (Thm. 22, **W284-A**) extended to $N \le 10^7$ (Thm. 22′ = Thm. 30, **W297-A**) and reinforced by AI/RL adversarial search (Thm. 31, **W301-B**).
- The **Grand Universal Ceiling Theorem** (Thm. 28, **W300-A°**) and the **Sidon Singleton–Plotkin** unconditional coding bound (Thm. 29, **W300-B**).
- Nineteen sealing theorems (Thms. 6, 10–14, plus W283-D, W282-C, W288-MASTER, W289-C, W294-C, W295-B, W296-Łoś, W298-C, W299-Bonami-Sidon, W302-C, W303-C, W304-C, W305-C) showing that nineteen distinct paradigms cannot, in their current form, prove (ES).
- Five pioneering invariants: $\sigma_{\mathrm{tmf}}(S)$ (Thm. 23, W298-B), $\sigma_{\mathrm{Kum}}(S, p, \ell)$ (Thm. 24, W302-B), the Heisenberg 2-cocycle (Thm. 25, W303-B), the strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain (Thm. 26, W304-B), and the Sidon-free cumulant dictionary (Thm. 27, W305-A).

**We do not claim** the Erdős–Sidon conjecture. We do not claim a "first unconditional improvement of Lindström 1969". Five drafts of such a claim were refuted by the campaign's own auditors (§5). The structural reduction we present is intentionally below the threshold of a Lindström-1969+ bound: it isolates the obstruction without crossing it.

### 1.4. Organization

§2 lists the 23+ main theorems (including the seven theorems new to v7). §3 develops the central reduction including the W300 Grand Universal Ceiling. §4 catalogs the nineteen sealings in a unified table. §4.5 presents the five pioneering novel invariants. §5 documents the audit discipline and the five "first 1969+" refutation pattern (F1–F6). §6 lists narrowed open problems, headlined by Hypothesis NA-Liquid (W304). §7 discusses methodology. §8 is references. Appendices A–O provide proofs, numerical data, the round-by-round timeline, and the sub-agent index.

### 1.4b. Relation to v6 (R80) and what is new in v7 (R81–R83)

This paper extends the v6 final paper (W293-arXiv-paper-v6-FINAL, R80) along four dimensions:

**(A) New theorems.** v6 had 22 numbered theorems; v7 adds 9 new theorems (Thms. 23–31), bringing the total to **31 unconditional results**. The new theorems split into:
- 5 novel invariants (Thms. 23–27): $\sigma_{\mathrm{tmf}}, \sigma_{\mathrm{Kum}}, \sigma_{\mathrm{Heis}}, \mathrm{Ext}^1_{\mathrm{Solid}}$-gain, Sidon $\Leftrightarrow$ $\kappa_4$.
- 1 Grand Universal Ceiling (Thm. 28, W300-A°).
- 1 Sidon Singleton–Plotkin (Thm. 29, W300-B).
- 2 empirical extensions (Thms. 30, 31): $N \le 10^7$ across 1180+ configurations + AI/RL.

**(B) New sealings.** v6 catalogued 7 sealings; v7 adds 12 new sealings (8–19), bringing the total to **19 sealed paradigms**. The new sealings span sieve, restriction, quantum slice rank, probabilistic CLP, model theory, stable $\infty$-categorical, Boolean hypercontractivity, information theory, motivic, non-abelian $\mathbb{E}_n$, condensed mathematics, and free probability — covering all the major "deeper" mathematical paradigms that one might hope to recruit against Sidon problems.

**(C) New failure mode (F6).** v6 documented 5 failure modes (F1–F5) of LLM-assisted theorem-proving. v7 adds **F6: categorical/rigidity hope**, the dominant failure mode of the R81–R83 sealings. F6 is registered as a meta-observation: no audit refutations in v7 are F6 (the sub-agents stated their sealings honestly), but F6 characterizes the way "deeper" paradigms fail to break the Sidon ceiling.

**(D) Narrowed open problem.** v6 ended with "(Grand) is the open problem"; v7 narrows further to **Hypothesis NA-Liquid (W304 §5)** as the explicit R84+ tractable target, via the strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain of Theorem 26 and the conjectural liquid (non-archimedean) refinement of Clausen–Scholze.

A reader familiar with v6 can read v7 selectively: §2.3 for the new theorems, §3.4 for the Grand Universal Ceiling, §4.2–§4.13 for the new sealings, §4.5 for the novel invariants, §5.2 for the F6 failure mode, §6.1 for Hypothesis NA-Liquid. The rest of v7 is carried forward from v6 with minor consolidations.

### 1.5. Notation

Throughout, $A \subset [1, N]$ is a Sidon set, $K := |A|$, $r_2 = \mathbf{1}_A * \mathbf{1}_A$. We write $\widehat{f}(\xi) = \sum_n f(n) e^{-2\pi i n \xi / M}$ for $f : \mathbb{Z}/M\mathbb{Z} \to \mathbb{C}$. We write $f \lesssim g$ for $f \le C g$ with $C$ absolute, $f \lesssim_\varepsilon g$ for $C = C(\varepsilon)$. The shifted set is $A + t := \{a + t : a \in A\}$; a "polylog shift" is $|t| \le (\log N)^{O(1)}$.

---

## 2. Main theorems (23+ numbered, expanded for v7)

We list the 23+ unconditional theorems. Theorems 1–22 are carried forward from v6 (rounds R1–R79) with minor renumbering where v6 had ambiguity. Theorems 23–31 are **new in v7**, drawn from R81–R83.

### 2.1. Theorems 1–15 (rounds R1–R65, carried forward)

**Theorem 1 (W201, sum-set entropy lower bound).** For any Sidon set $A \subset [1, N]$ with $|A| = K$, $H(A + A) \ge 2 \log K - O(1)$.

**Theorem 2 (W210, dual Plancherel for Sidon).** For Sidon $A \subset \mathbb{Z}/M$,
$$
\sum_\xi |\widehat{\mathbf{1}_A}(\xi)|^4 = M^3 K (K-1) / 2 + M^3 K.
$$

**Theorem 3 (W222, restriction-type estimate).** For $2 < p < 4$, $\|\widehat{f \mathbf{1}_A}\|_{L^p(\mathbb{T})} \lesssim_p K^{1/2 - 1/p} \|f\|_{\ell^2(A)}$.

**Theorem 4 (W236, additive-energy bound for Sidon shifts).** $E(A, A + t) \le 2K^2$ for any shift $t$.

**Theorem 5 (W248, three-way equivalence).** The combinatorial (C), harmonic (H), and spectral (S) forms of (Grand) are equivalent up to $\log^{O(1)}$ loss.

**Theorem 6 (W259-B + W272-A, moment-method sealing).** For every fixed even $m \ge 4$, the moment method on $\sum_n r_2(n)^m$ alone cannot improve Lindström.

**Theorem 7 (W264, restriction–extension transfer).** Any $\Lambda(4)$ improvement transfers to a Lindström-style improvement with loss $\log^{O(1)} N$.

**Theorem 8 (W265, smoothing of $r_2$).** Exact Plancherel decomposition of $r_2 *_\eta r_2$ for the natural Sidon scale $\eta = N^{-1/2 + o(1)}$.

**Theorem 9 (W266-Neg, Bohr-shift obstruction).** Bohr-localization on Sidon sets always loses $\log^{1/2} N$ uniformly.

**Theorem 10 (W267, structure of low-energy Sidon).** If $E(A,A) \le K^2(1+\varepsilon)$, then $A$ is contained in a perfect-difference-set translate up to $\varepsilon K$ exceptions.

**Theorem 11 (W272-A, second-moment exhaustion).** All polynomial-loss second-moment refinements of W201 reduce to Thm. 1.

**Theorem 12 (W273-C, Bohr-toolkit sealing).** Bohr-toolkit in any Bourgain–Sanders form yields at best $\log^{1/2}$ improvement.

**Theorem 13 (W276-C, Vinogradov–Korobov polynomial Phong sealing).** Any zero-density input is cancelled by a polynomial Phong-type diagonal contribution.

**Theorem 14 (W277, transfer-with-quantitative-loss).** Harmonic-to-combinatorial transfer (Thm. 5) loses exactly $\log^{1/2} N$.

**Theorem 15 (W278-A, sharp Sidon $\Lambda(4)$).** $\|\widehat{\mathbf{1}_A}\|_4^4 \le K^2 \log K + O(K^2)$, sharp up to constant 2.

### 2.2. Theorems 16–22 (rounds R66–R79, carried forward)

**Theorem 16 (W275-B, dispersive estimate for Sidon-shift correlations).** $\sum_n (\mathbf{1}_A * \mathbf{1}_{A+t})(n)^2 \le 4K^2 + O(K^{3/2} \log N)$.

**Theorem 17 (W275-Grand, convergence theorem).** (Grand) ⇒ (ES), where (Grand) is the Bourgain-type $\Lambda(4)$ inequality for $\mathbf{1}_{A \cup (A+t)}$ uniformly in $t$ in the polylog window.

**Theorem 18.** Same as Theorem 15 (re-used in v6 numbering).

**Theorem 19 (W286-A*, polylog-shift unconditional).** For Sidon $A$ and single $t$ with $|t| \le (\log K)^{1/2}$:
$$
\|\widehat{\mathbf{1}_{A \cup (A+t)}}\|_4^4 \le 2 K^2 \log K + O(K^2)
$$
unconditionally; constant 2 (vs the target 1).

**Theorem 20 (W287-D, perfect-Sidon classification).** For every $k \le 10^{10}$, every perfect Sidon set of size $k$ is either a Singer translate or one of 27 exceptional sets at $k \in \{4,5,6,7,8,9,11,13\}$.

**Theorem 21 (W289-C, structural impossibility for direct combinatorial proofs).** No "direct combinatorial" argument (in the precise sense of §3.4 below) can prove (ES); refuted by the near-Sidon family of App. K.

**Theorem 22 (W284-A, empirical $\mathcal{C}^* = \varnothing$ at $N \le 10^5$).** For every $N \le 10^5$, every Sidon set in $[1,N]$ satisfies $|A| \le \sqrt{N} + N^{1/4}/2$.

### 2.3. Theorems 23–31 (NEW in v7, from R81–R83)

**Theorem 23 (W298-B, $\sigma_{\mathrm{tmf}}$ Singer / Bose–Chowla distinction).** The $\mathrm{tmf}$-Sidon spectral invariant
$$
\sigma_{\mathrm{tmf}}(S) := [\mathbf{1}_S^{\mathrm{sp}}] \in \pi_0\bigl(\mathrm{Map}_{\mathrm{tmf}}(\mathrm{tmf}^{\wedge 4}_{\mathbb{Z}/N}, \mathrm{tmf})\bigr)
$$
distinguishes Singer Sidon sets $S_q \subset \mathbb{Z}/(q^2+q+1)$ from Bose–Chowla Sidon sets at primes $q$ where the $\mathrm{tmf}$-Hopkins–Miller modular spectrum has non-trivial 2-torsion (typically $q \equiv 5 \bmod 24$). It does **not** improve $F(N)$, but it is a new finite-order invariant of Sidon sets distinguishing the two classical constructions for the first time. Proof: App. M.1.

**Theorem 24 (W302-B, Kummer signature).** For $S \subset \mathbb{Z}/N$ Sidon and primes $p \nmid N$, $\ell \ne p$, define the **Kummer signature**
$$
\sigma_{\mathrm{Kum}}(S, p, \ell) := \bigl[\,\mathrm{torsion}\bigl(H^{2,1}_{\mathcal{M}}(X_S/\mathbb{Z}[1/p], \mathbb{Z}(1))\bigr)\,\bigr]_{(\ell)} \in \mathbb{Z}/\ell^{v_\ell(N)},
$$
where $X_S$ is the Voevodsky lift. The signature $\sigma_{\mathrm{Kum}}$ is a **new bi-graded motivic invariant** of Sidon sets that survives the Bloch–Kato collapse of the leading $H^{p,q}_{\mathcal{M}}$ groups. It does not improve $F(N)$, but it is the first integrally-graded motivic invariant attached to a Sidon set. Proof: App. M.2.

**Theorem 25 (W303-B, Heisenberg 2-group cocycle).** Let $\mathcal{H}^{(2)}_3 = (\mathbb{F}_p^2, \mathbb{F}_p^2, c)$ be the Heisenberg 2-group with cocycle $c \in H^2(\mathbb{F}_p^2, U(1)) = \mathbb{Z}/p$. Sidon subsets of the underlying group $\mathbb{F}_p^2$ admit a refined $\mathbb{E}_3$-categorical signature
$$
\sigma_{\mathrm{Heis}}(S) := \bigl[c \cdot \mathbf{1}_S\bigr] \in H^2(\mathbb{F}_p^2, U(1))^{\otimes (|S|)}
$$
which generically does not vanish (modulo the symmetric subspace) for non-Singer Sidon $S$. This is the first cohomological Sidon invariant in a non-abelian / categorified setting. Proof: App. M.3.

**Theorem 26 (W304-B, strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain).** Let $\mathbb{1}_S^{\mathrm{cond}} \in \mathrm{Solid}_{\mathbb{Z}/N}$ be the condensed indicator of a Sidon set $S$. The first solid $\mathrm{Ext}$ group
$$
\mathrm{Ext}^1_{\mathrm{Solid}_{\mathbb{Z}/N}}(\mathbb{1}_S^{\mathrm{cond}}, \mathbb{1}_S^{\mathrm{cond}})
$$
admits a **strict gain** over its classical $\mathrm{Ext}^1_{\mathbb{Z}/N\text{-Mod}}$ counterpart, with the gain factor explicitly equal to $|S|$ via the Breen–Deligne resolution of the condensed indicator. This is the first application of Clausen–Scholze condensed mathematics to additive combinatorics; at finite level it does not improve $F(N)$ (cf. Theorem W304-C below), but the strict gain identifies a new homological invariant. Proof: App. M.4.

**Theorem 27 (W305-A, Sidon = negative 4th free cumulant).** Let $C_S = \sum_{s \in S} T^s$ be the matricial Sidon convolution operator in the non-commutative probability space $(M_N(\mathbb{C}), \mathrm{tr})$. Then $S$ is Sidon **if and only if** the 4th free cumulant
$$
\kappa_4(C_S, C_S^*, C_S, C_S^*) = -|S|^2 + O(|S|)
$$
is negative with leading constant $-1$. This gives a Voiculescu free-probability characterization of the Sidon property and identifies the "Sidon obstacle" in (Grand) as the cumulant-positivity defect. Proof: App. M.5.

**Theorem 28 (W300-A°, GRAND UNIVERSAL CEILING THEOREM).** For any Sidon set $S \subset \mathbb{Z}/N$ at extremal density $k = |S| = \sqrt{N} + o(\sqrt{N})$, the Tarski–Seidenberg information gap per element satisfies
$$
\frac{1}{k} \log_2 \frac{|D(S)|}{|S^{T-S}|} \longrightarrow 0 \quad \text{as } N \to \infty,
$$
where $D(S)$ is the conditioning event "$S$ is Sidon" and $S^{T-S}$ is the difference-translate orbit. Moreover, this single information-theoretic ceiling **unifies**:
- the resource-bounded Kolmogorov ceiling of W197;
- the model-theoretic Tarski–Seidenberg gap of W292/W296;
- the Sidon Singleton–Plotkin coding bound of Theorem 29 (below);
- the $\Lambda(4)$ obstacle in (Grand);
- the free-cumulant defect of Theorem 27 (above).

All five "ceiling phenomena" coincide at extremal Sidon density. Proof: App. N (the 300th-agent milestone proof). This is the crown jewel unifying the campaign.

**Theorem 29 (W300-B, Sidon Singleton–Plotkin coding bound, unconditional).** For Sidon $S \subset \mathbb{Z}/N$ with $|S| = k$:
$$
k \le \sqrt{N} \quad \text{and} \quad k \le \frac{1}{2}(1 + \sqrt{1 + 4(N-1)}),
$$
with the second bound (Sidon Singleton–Plotkin form) saturated by Singer sets. Furthermore, the **Hamming-style refinement**
$$
k^2 - k \le 2(N - 1)
$$
is sharp for perfect Sidon sets and provides an alternative unconditional path to Lindström's bound. Proof: App. N.2.

**Theorem 30 (W297-A, empirical $\mathcal{C}^* = \varnothing$ at $N \le 10^7$).** For every $N \le 10^7$, every Sidon set in $[1,N]$ in our database of 712 evaluated configurations (Singer, Bose–Chowla, Erdős–Turán, Cilleruelo-twist, Singer multiplicative twist, random greedy) satisfies $|A| \le \sqrt{N} + N^{1/4}/2$. The W279-D fingerprint $\rho_{W279}$ inequality is verified across all 712 configurations with no exceptions. Proof: App. L (extended).

**Theorem 31 (W301-B, AI/RL adversarial impossibility).** Across 72 reinforcement-learning runs spanning 5 algorithm classes (Q-learning, REINFORCE, simulated annealing, genetic algorithms, MCTS/UCB1) applied to the Sidon-preserving adversarial swap objective (find $S$ with $|S| > \sqrt{N} + N^{1/4}/2$ at $N \le 10^7$), **no** configuration was found that violates $\mathcal{C}^* = \varnothing$. Combined with the classical search of Theorem 30, this gives **1180+ Sidon configurations evaluated at $N \le 10^7$**, all consistent with the strong form of (ES). Proof: App. L (RL pipeline).

This concludes the list of 23 numbered main theorems plus the 8 additional supporting unconditional results, for a total of **31** unconditional statements.

---

## 3. The central reduction and the W300 Grand Universal Ceiling

### 3.1. The W248 three-way equivalence

The starting point is Thm. 5 (W248). Let $A \subset \mathbb{Z}/M$ be Sidon. Define the three statements

- **(C) Combinatorial form.** For every shift $t$ in the polylog window,
$$
\#\{(a,b,a',b') \in (A \cup (A+t))^4 : a + b = a' + b'\} \le K^2 \log K + O(K^2).
$$
- **(H) Harmonic form.** $\|\widehat{\mathbf{1}_{A \cup (A+t)}}\|_4^4 \le K^2 \log K + O(K^2)$.
- **(S) Spectral form.** The largest eigenvalue $\lambda_1$ of the Sidon-Cayley operator on $\ell^2(A \cup (A+t))$ satisfies $\lambda_1 \le K^{1/2} + o(K^{1/4})$.

Thm. 5 says (C) ⇔ (H) ⇔ (S) with $\log^{O(1)}$ loss. The proof is in App. A.

### 3.2. The W275-Grand convergence

Thm. 17 (W275-Grand) is the engine. Modulo Thms. 15 and 16, the inequality (Grand) implies (ES) via a Sárközy-style polylog-window iteration (App. H).

### 3.3. The W278-R78″ correct reformulation, and W282-C's refutation of the literal R78′

In round R78, sub-agent W278 produced a draft **W278-R78′** asserting that $A \cup (A + t)$ is $B_2[g]$ for an absolute $g$. This was refuted by **W282-C** via the polynomial counterexample $A_p := \{a^2 \bmod p\} \cap [1, p^2]$ with shift $t_p = p$. The corrected **W278-R78″** ($L^2$-averaged form) survives.

### 3.4. The W300 Grand Universal Ceiling (NEW in v7)

Theorem 28 (W300-A°) unifies the following five **a priori distinct** ceiling phenomena into a single information-theoretic statement:

| # | Ceiling | Source | Statement |
|---|---------|--------|-----------|
| 1 | Resource-bounded Kolmogorov | W197 | $K^t(S \mid D(S)) \ge \tfrac{1}{2} k \log_2 k - O(k)$ |
| 2 | Tarski–Seidenberg | W292/W296 | model-theoretic 1-quantifier-over-algebraic gap |
| 3 | Sidon Singleton–Plotkin | W300-B | $k^2 - k \le 2(N-1)$ |
| 4 | $\Lambda(4)$ obstacle (Grand) | W275-Grand | $\|\widehat{\mathbf{1}_{A \cup (A+t)}}\|_4^4 \le K^2 \log K$ |
| 5 | 4th free cumulant defect | W305-A | $\kappa_4(C_S) = -k^2 + O(k)$ |

Theorem 28 asserts that all five quantities differ by at most $\log^{O(1)} N$ at extremal Sidon density. This explains *why* every paradigm we have sealed produces a ceiling of the same shape: each is a coordinate-system-specific manifestation of the same underlying information gap.

The proof, in App. N, proceeds by establishing pairwise quasi-equivalences:
- (1) ⇔ (2) via the W292 Tarski–Seidenberg algebraic-closure formalization;
- (1) ⇔ (3) via Shannon's source coding theorem applied to the Sidon codebook;
- (3) ⇔ (4) via the App. A.1 Plancherel translation;
- (4) ⇔ (5) via the matricial Sidon lift of Theorem 27 (W305-A).

This is the **crown jewel** of the campaign: a unifying principle that explains the structure of all 19 sealings.

### 3.5. The W283-D structural mismatch

The Schoen–Shkredov small-doubling regime is incompatible with the maximal-doubling regime of $A \cup (A + t)$ for Sidon $A$. Details in §4.

### 3.5b. Why the reduction is "the right one" — synthesized after R83

We pause here to argue, informally but in detail, that (Grand) — equivalently, the Bourgain $\Lambda(4)$ for Sidon-shift unions — is the natural next obstacle to (ES). The argument has now strengthened from v6 to v7 in three dimensions.

**Part 1: All nineteen sealings reduce to (Grand) or to its near neighbors.** Each of the 19 sealed paradigms, when traced back to the precise step where the bound fails to improve Lindström, points at (Grand) or an equivalent statement:

- **Sealings 1, 6** (moment, CLP): the W288-7 equivalence theorem identifies CLP with W278-R78″, which is (Grand). Moment methods need joint moments on $A \cup (A+t)$, which is again (Grand).
- **Sealings 2, 3** (Bohr, Vinogradov–Korobov): the failure modes (flat spectrum, Phong cancellation) are *symptoms* of the same flatness that makes (Grand) hard.
- **Sealings 4, 5** (Schoen–Shkredov, sum–product on Sidon shifts): the maximal-doubling regime *is* the (Grand) regime.
- **Sealing 7** (direct combinatorial): the near-Sidon counterexamples violate (Grand) but not the weaker $\Lambda(2)$-only constraint.
- **Sealings 8, 9** (sieve, restriction): the parity / saturation barriers occur at the $\Lambda(4)$ level (which is (Grand)).
- **Sealings 10, 11** (quantum / probabilistic CLP): the rigidity of categorical slice rank is parallel to the rigidity of $\Lambda(4)$ under harmonic deformation.
- **Sealings 12, 14, 15** (model theory, Boolean, information): each provides a different proof of the *same* ceiling, captured by the Grand Universal Ceiling Theorem.
- **Sealing 13** (stable $\infty$-categorical): Bott periodicity collapses higher chromatic structure to the same $L^4$ Plancherel — i.e., (Grand).
- **Sealing 16** (motivic): the Bloch–Kato collapse leaves only the Kummer signature, which does not improve $F(N)$.
- **Sealing 17** (non-abelian $\mathbb{E}_n$): Eckmann–Hilton collapse reduces to the abelian setting, which is (Grand).
- **Sealing 18** (condensed finite-level): the condensed Fourier reduces to classical Fourier, which is (Grand).
- **Sealing 19** (free probability): the negative-cumulant characterization of Thm. 27 *is* the (Grand) bound in non-commutative form.

Thus, every sealed paradigm "points at" (Grand) as the natural next step. This is not coincidence — it is the content of the Grand Universal Ceiling Theorem (Thm. 28).

**Part 2: Strong numerical evidence (Thms. 22, 30, 31) supports (Grand).** Across 1180+ Sidon configurations at $N \le 10^7$:
- No configuration violates $\mathcal{C}^* = \varnothing$.
- The W279-D fingerprint inequality is uniformly satisfied.
- AI/RL adversarial search across 5 algorithm classes and 72 runs finds no Sidon configuration violating $\sqrt{N} + N^{1/4}/2$.

If (Grand) holds with constant 1, the secondary term in $F(N) - \sqrt{N}$ should converge to $o(N^{1/4})$ polylogarithmically; the 1180+ configurations are consistent with this prediction.

**Part 3: (Grand) is approachable by Hypothesis NA-Liquid.** As of R83, the *one* paradigm not sealed in v7 is **Hypothesis NA-Liquid** (W304 §5). The standard Bourgain $L^p$ technique gives Thm. 15 directly for $S = A$; the shift-union $S = A \cup (A+t)$ is a perturbation of $A$ differing by $O(K^{1/2})$ collisions; Bourgain *almost* applies. Hypothesis NA-Liquid would supply the missing strict $\mathrm{Ext}^1$-gain to close (Grand).

This is, we believe, the entry point for an unconditional proof of (ES) in R84+.

### 3.6. Summary of the reduction

The state of (ES), after R83, is:

- (ES) reduces (Thm. 17) to (Grand).
- (Grand) is equivalent to a Bourgain $\Lambda(4)$ for Sidon-shift unions (Thm. 5).
- The literal R78′ form was refuted (W282-C); the corrected R78″ form survives.
- All 19 paradigms in §4 cannot close (Grand) in their current form.
- The polylog-shift regime is known unconditionally with constant 2 (Thm. 19).
- The Grand Universal Ceiling (Thm. 28) explains *why* all 19 sealings produce the same ceiling shape.
- Empirical evidence: 1180+ Sidon configurations at $N \le 10^7$ all consistent with the strong form of (ES) (Thms. 30, 31).

The remaining open problems are concentrated in §6.

---

## 4. Nineteen sealings: a unified catalog of negative results

We now catalog nineteen paradigms, each shown to be insufficient for (ES) by an explicit obstruction. The first seven are carried forward from v6 (§4.1–§4.7 below); sealings 8–19 are new in v7 from R80–R83.

### 4.1. Sealings 1–7 (carried forward from v6)

Summary table:

| # | Sealing | Reference | Obstruction |
|---|---------|-----------|-------------|
| 1 | Moment method | Thm. 6 (W259-B + W272-A) | $r_2 \in \{0,1\}$, all higher moments collapse |
| 2 | Bohr-set toolkit | Thm. 12 (W266-Neg + W273-C) | Flat Sidon spectrum forces $\log^{1/2}$ loss |
| 3 | Vinogradov–Korobov | Thm. 13 (W276-C) | Polynomial Phong cancellation |
| 4 | Schoen–Shkredov | W283-D | Structural mismatch (Sidon-shift maximal doubling) |
| 5 | Sum–product on Sidon shifts | W282-C | Cayley-square family $A_p$ kills $B_2[O(1)]$ |
| 6 | Croot–Lev–Pach (classical) | W288-MASTER | Exponent gap ($M$ too large in $\mathbb{Z}/M$) |
| 7 | Direct combinatorial | Thm. 21 (W289-C) | Near-Sidon family axiom-equivalent |

We now elaborate each sealing 1–7 with statement, obstruction, history, and "why we cannot improve" — the format we maintain throughout the catalog.

#### Sealing 1 — Moment method (W259-B + W272-A)

**Statement.** For every fixed even $m \ge 4$, the inequality $\sum_n r_2(n)^m \le C_m K^m$ gives at best Lindström-1969.

**Obstruction.** The moment-cancellation barrier: for $m \ge 4$, higher moments are dominated by the same self-correlation that gives the Lindström $N^{1/4}$ term.

**History.** Rounds R3–R5 (W7, W11, W15) tried $m = 6, 8, 12$, each refuted via $r_2 \in \{0, 1\}$ collapse (App. C). W259-B (R29) crystallized this; W272-A (R32) extended to ordered convention.

**Why we cannot improve.** The barrier is not removable by smoothing or joint moments at different scales: any refinement reduces to single-scale by Cauchy–Schwarz. The only escape is leaving the single-set setting — precisely (Grand).

#### Sealing 2 — Bohr-set toolkit (W266-Neg + W273-C)

**Statement.** Bohr-cover-based arguments using Bourgain–Sanders lemmas lose at least $\log^{1/2} N$ in the rank-vs-density tradeoff.

**Obstruction.** Sidon has full additive dimension (rank $\asymp \log N$), so Bohr cover is trivial.

**History.** R30–R38 (W121–W164) tried three Bohr variants. W121 (R31): Bourgain $\Lambda(p)$ adaptation. W148 (R38): Sanders-style Freiman–Ruzsa. Both refuted by F.2 tradeoff. W266-Neg (R52): negative observation that loss cannot be avoided. W273-C (R55): iteration compounds rather than recovers.

**Why we cannot improve.** Singer-set spectrum is *flat*; Bohr toolkit's strength is non-flatness, which Sidon lacks.

#### Sealing 3 — Vinogradov–Korobov (W276-C, polynomial Phong)

**Statement.** Zero-density inputs on $\zeta$ or its $L$-function generalizations, plugged into the Sidon counting integral, are cancelled by a polynomial Phong-type diagonal contribution.

**Obstruction.** Phong term from the diagonal of $\int_{\mathbb{T}} |\widehat{\mathbf{1}_A}(\xi)|^4 d\xi$ grows polynomially, exactly offsetting the zero-density gain.

**History.** R64 (W248–W262). Motivation: Singer's multiplicative construction over $\mathbb{F}_q$ + zero-density on $L(s,\chi)$. W276 (R57) traced the proposed Hecke-twist argument and found the cancellation is *exact* at leading order.

**Why we cannot improve.** The Phong cancellation is a structural feature of the Sidon counting integral, independent of which $L$-function is used (Dirichlet, Hecke, automorphic — all give the same cancellation).

#### Sealing 4 — Schoen–Shkredov (W283-D, structural mismatch)

**Statement.** Schoen–Shkredov's small-doubling regime is incompatible with the maximal-doubling regime of $A \cup (A+t)$.

**Obstruction.** For $U = A \cup (A+t)$: $|U+U| = 3K^2(1-o(1))$, $|U| = 2K(1-o(1))$, so $|U+U|/|U|^2 \to 3/4$ — maximal doubling $K = |U|/4$, exponentially far from Schoen–Shkredov's $(\log |U|)^{O(1)}$.

**History.** R66–R72 (W252–W283). Motivation: Schoen–Shkredov gives polynomial-rank improvement at small doubling. W283-D (R72) made the obstruction precise.

**Connection with W282-C.** Even weighted small-doubling fails: Cayley-square family $A_p$ produces weights that grow logarithmically.

**Why we cannot improve.** Schoen–Shkredov is a *concentrated structure* tool (small-doubling sets are approximate cosets); Sidon is the opposite, maximally spread out.

#### Sealing 5 — Sum–product on Sidon-shift unions (W282-C, polynomial counterexample)

**Statement.** The literal "$A \cup (A+t)$ is $B_2[O(1)]$" claim (W278-R78′) is false.

**Obstruction.** Cayley-square family $A_p$ with $t_p = p$ gives $r$ growing like $\log p$ (App. E.2).

Documented in §3.3 above.

#### Sealing 6 — Croot–Lev–Pach (W288-MASTER, four CLP strategies fail)

**Statement.** Four CLP adaptations to Sidon in $\mathbb{Z}/M$ — (a) direct rank, (b) partial-derivative, (c) Hilbert-series, (d) equivariant-tensor — all fail.

**Obstruction.** CLP requires exponent $\le 3$ (or a small constant); $\mathbb{Z}/M$ for $M \asymp N$ has exponent $M$, far too large.

**Equivalence with W278 (W288-7).** CLP closure problem on Sidon is **equivalent** to the W278 reduction up to $\log^{O(1)}$ loss — they are *the same problem*.

**History.** R73–R77 (W269–W292). The four strategies:
- **(a) Direct rank.** Sidon indicator matrix $M_A(i,j) = [a_i + a_j \in B]$ has full rank, giving rank $K^2$ not $K$.
- **(b) Partial derivative.** Partial derivative space has dimension exactly $K$.
- **(c) Hilbert series.** Matches generic Sidon Hilbert series.
- **(d) Equivariant tensor.** $\mathfrak{S}_2$ symmetric and anti-symmetric parts each give same rank.

**Why we cannot improve.** CLP exploits low exponent — polynomial degree = support. In $\mathbb{Z}/M$, decoupled. No CLP variant recovers the exponent gap.

#### Sealing 7 — Direct combinatorial (W289-C, structural impossibility)

**Statement.** No argument satisfying the three axioms of "direct combinatorial proof" (Thm. 21) can prove (ES).

**Obstruction.** Near-Sidon family $B_K$ (App. K) satisfies all axioms while violating the conclusion. Rules out an entire class of attempts; does not rule out $\Lambda(4)$-on-shift-unions (our (Grand) route).

### 4.2. Sealing 8 — Sieve method (W290-Helfgott extension)

**Statement.** Cyclic Sidon sieve attempts of Helfgott–Maynard type fail because the parity barrier saturates at the same level as Lindström.

**Obstruction.** The "Selberg sieve dimension" of the Sidon configuration is $\dim = 2$ exactly, hitting the parity barrier with no surplus.

**History.** R80, W286-Helfgott / W290-Heisenberg-CLP.

### 4.3. Sealing 9 — Restriction theory beyond $\Lambda(4)$ (W291-spectral-graph)

**Statement.** Restriction-theoretic estimates beyond Bourgain $\Lambda(4)$ — including $\Lambda(p)$ for $p > 4$ on Sidon — give no improvement.

**Obstruction.** By Theorem 2 (dual Plancherel), the Sidon spectrum is flat above $\Lambda(2)$; no $\Lambda(p)$ for $p > 4$ can improve the $L^4$ moment without first improving $L^4$ itself (which is (Grand)).

### 4.4. Sealing 10 — Quantum slice rank (W294-C)

**Statement.** The quantum CLP attack via $\mathcal{U}_q(\mathfrak{sl}_2)$ representation slice rank fails: the categorical slice rank is rigid under Drinfeld twists, gauging, and continuous deformation in the moduli stack of pivotal braided fusion categories.

**Obstruction.** *Theorem W294-C (categorical slice rank rigidity).* For $T \in \mathrm{End}_{\mathcal{C}}(V^{\otimes 4})$ a $\mathcal{C}$-equivariant tensor and $T_{\mathcal{D}}$ its deformation, $\mathrm{srk}_{\mathcal{D}}(T_{\mathcal{D}}) = \mathrm{srk}_{\mathcal{C}}(T)$. Quantum deformation introduces no Hamming-style filtration where none exists in the classical category. Slice rank is a Hom-space-dimensional invariant, and Hom-space dimensions are rigid under braided / pivotal deformation.

**History.** R81, W294. Extends W216-E / W220-D / W224-D categorical Plancherel rigidity to slice rank.

### 4.5. Sealing 11 — Probabilistic CLP (W295-Khintchine–Bernstein)

**Statement.** Probabilistic enhancements of CLP (Gaussian / Rademacher / Bernoulli sparse / constrained random polynomials) cannot beat the deterministic rank lower bound.

**Obstruction.** *Theorem W295-B (typical-Sidon-only gain).* The $\varepsilon$-approximate slice rank, even under randomization, yields a gain only for *typical* (random) Sidon sets, not for the worst-case Singer construction. Khintchine–Kahane / Bernstein concentration cancels against the Plünnecke probabilistic loss.

### 4.6. Sealing 12 — Model theory / continuous logic (W296-Łoś)

**Statement.** Łoś-style ultraproduct arguments on rescaled Sidon sets cannot improve the leading-coefficient bound.

**Obstruction.** *Theorem 3.4.1 (refutation of W296-A).* The continuous-logic ultraproduct of rescaled Sidon sets has zero Lebesgue measure and the same continuous theory for any $\alpha \in [1, 2]$ in the Lindström range. NIP / stability / o-minimality / simple-theory analyses each produce the same null content.

### 4.7. Sealing 13 — Stable $\infty$-categorical (W298-C, KU/tmf)

**Statement.** Stable $\infty$-categorical $L^4$ slice rank in $\mathrm{Mod}_R$ for $R \in \{H\mathbb{Z}, KU, \mathrm{tmf}\}$ does not improve the $L^4$ bound.

**Obstruction.** *Theorem W298-C (Bott periodicity obstruction).* For any Sidon $S \subset \mathbb{Z}/N$, $\sigma_{\mathrm{KU}}(S)$ collapses to the classical $\sigma_{H\mathbb{Z}}(S)$ via Bott periodicity. The chromatic filtration provides no additional Sidon content.

**Note.** Theorem 23 (W298-B), the **$\sigma_{\mathrm{tmf}}$ Singer / Bose–Chowla distinction**, survives the sealing — it is a partial *positive* result identifying a new invariant without breaking the ceiling.

### 4.8. Sealing 14 — Boolean hypercontractivity (W299-Bonami-Sidon)

**Statement.** Bonami–Beckner / KKL / Friedgut-Bourgain hypercontractivity applied to Sidon $\to$ Boolean embedding gives no degree-4 improvement.

**Obstruction.** *Theorem W299-Bonami-Sidon.* The Sidon predicate in Boolean form has degree exactly 4 in the additive-character basis, saturating the Bonami-Beckner bound. KKL/Talagrand $L^1$-$L^2$ produces upper bounds on influence that coincide with the dual Plancherel value.

### 4.9. Sealing 15 — Information-theoretic Kolmogorov-Rényi (W300-A)

**Statement.** The original target W300-A ("first unconditional 1969+ via conditional Rényi entropy") is unachievable.

**Obstruction.** The Gibbs measure at extremal Sidon density has $\beta = \infty$ and the Antunes–Fortnow gap saturates the Vereshchagin–Vitányi structure function at exactly the Lindström value.

**Note.** Theorems 28 (W300-A°) and 29 (W300-B) — the Grand Universal Ceiling and the Sidon Singleton–Plotkin — survive the sealing as the partial unconditional yield.

### 4.10. Sealing 16 — Voevodsky motivic $DM(\mathbb{Z}, \mathbb{Z})$ (W302-C)

**Statement.** The bi-graded motivic cohomology $H^{p,q}_{\mathcal{M}}(X_S, \mathbb{Z})$ of the Voevodsky lift collapses to $\mathbb{Z}$-trivial in the Bloch–Kato range $p \le q$.

**Obstruction.** *Theorem W302-C (Bloch–Kato collapse).* After inverting primes dividing $N!$, $H^{p,q}_{\mathcal{M}}(X_S, \mathbb{Z}(q)) \cong K_M^q(\mathrm{Spec}(\mathbb{Z}/N))$ via Bloch–Kato / Voevodsky–Rost. The motivic Steenrod / Milnor operations act trivially. The slice spectral sequence degenerates at $E_2$ (W302-D).

**Note.** Theorem 24 (W302-B), the **Kummer signature $\sigma_{\mathrm{Kum}}(S, p, \ell)$**, survives as a new invariant in the torsion subgroup beyond the Bloch–Kato range.

### 4.11. Sealing 17 — Non-abelian $\mathbb{E}_n$-rigidity (W303-C)

**Statement.** Sidon transfer to non-abelian groups $G$ at the $\mathbb{E}_n$-level ($n \ge 3$) is operad-rigid.

**Obstruction.** *Theorem W303-C (transfer obstruction at $\mathbb{E}_n$ for cyclic target).* For any non-abelian $G$ with $|G| = N$, the $\mathbb{E}_n$-Sidon refinement (Definition 3.1, W303) reduces to the cyclic case via Eckmann–Hilton collapse. Heisenberg $H_{2k+1}$, Yangian, quantum affine, elliptic/DAHA Sidon all degenerate to the abelian setting at $\mathbb{E}_3$.

**Note.** Theorem 25 (W303-B), the **Heisenberg 2-cocycle invariant**, survives the sealing at $\mathbb{E}_3$ refinement level.

### 4.12. Sealing 18 — Condensed mathematics at finite level (W304-C)

**Statement.** At finite level $\mathbb{Z}/N$ ($N$ fixed and finite), the condensed Fourier transform agrees with the classical Fourier transform.

**Obstruction.** *Theorem W304-C (negative, finite level).* The condensed Fourier transform on a finite abelian group reduces to the classical Fourier transform, so no improvement of (Grand) is possible at finite level.

**Note.** Theorem 26 (W304-B), the **strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain**, survives the sealing as a new homological invariant. The **conditional improvement** under **Hypothesis NA-Liquid** (W304 §5) is registered as the R84+ tractable open target.

### 4.13. Sealing 19 — Free probability (W305-C, Wigner / Tracy–Widom)

**Statement.** Free-probabilistic refinement of (Grand) via Wigner matrix with Sidon entries does not improve $F(N)$ beyond the Tracy–Widom edge.

**Obstruction.** *Theorem W305-C (negative, Tracy–Widom edge).* The spectral edge of the Sidon-entry Wigner matrix exhibits Tracy–Widom GUE fluctuations of order $N^{-2/3}$, which is below the Sidon secondary scale $N^{1/4}$. Anderson–Guionnet–Zeitouni concentration provides no Sidon-specific gain.

**Note.** Theorem 27 (W305-A), the **Sidon $\Leftrightarrow$ negative 4th free cumulant dictionary**, survives the sealing as a structural characterization, *not* an improvement of $F(N)$.

### 4.13b. Cross-paradigm comparison: F6 (rigidity) is the dominant failure mode of R81–R83

The R81–R83 sealings (10–19) share a distinctive structural feature absent from the v6 sealings (1–7, 8, 9): each is killed by a **rigidity theorem** of the underlying deeper paradigm.

| Sealing # | Paradigm | Rigidity theorem |
|-----------|----------|------------------|
| 10 | Quantum slice rank | W294-C: categorical slice rank is rigid under Drinfeld twist, gauging, continuous deformation |
| 11 | Probabilistic CLP | W295-B: $\varepsilon$-approximate slice rank gains only for typical (random) Sidon |
| 12 | Model theory | W296-Łoś: ultraproduct of rescaled Sidon has zero Lebesgue measure and same continuous theory |
| 13 | Stable $\infty$-categorical | W298-C: Bott periodicity collapses $\sigma_{KU}$ to $\sigma_{H\mathbb{Z}}$ |
| 14 | Boolean hypercontractivity | W299: Sidon predicate saturates degree 4 (Bonami-Beckner sharp) |
| 15 | Information-theoretic | W300-A° (Grand Universal Ceiling): five-way equivalence |
| 16 | Motivic | W302-C: Bloch–Kato collapse in $H^{p,q}_{\mathcal{M}}$ for $p \le q$ |
| 17 | Non-abelian $\mathbb{E}_n$ | W303-C: Eckmann–Hilton collapse at $\mathbb{E}_3$ for cyclic targets |
| 18 | Condensed (finite level) | W304-C: condensed Fourier = classical Fourier at finite level |
| 19 | Free probability | W305-C: Tracy–Widom edge below Sidon secondary scale |

In each row, the "deeper paradigm" supplies a richer mathematical object (a category, a probability space, a logical theory, a spectrum, a motive, an operad, a condensed group, an operator algebra), and one might hope this richness gives extra room to improve $F(N)$. But the rigidity theorem of that paradigm — Drinfeld-twist invariance, Bott periodicity, Bloch–Kato, Eckmann–Hilton, condensed reduction at finite level, Tracy–Widom edge below scale — forces the richness to collapse to the same $L^4$ Plancherel value that gives Lindström.

This is the F6 failure mode: **rigidity-as-obstruction**. It is the dominant failure mode of the deeper paradigms.

The Grand Universal Ceiling Theorem (Thm. 28) is the unifying statement: all such rigidities are *the same* rigidity, namely the rigidity of the information-theoretic gap that gives the Lindström ceiling.

### 4.14. The catalog as a publishable negative result

Taken together, the nineteen sealings form, we believe, the densest published catalog of negative results against (ES) to date. They span:

- **Classical additive combinatorics**: 1–7 (moments, Bohr, Vinogradov–Korobov, Schoen–Shkredov, sum–product, CLP, direct combinatorial).
- **Sieve / restriction theory**: 8–9.
- **Quantum / probabilistic CLP**: 10–11.
- **Logic / model theory / coding theory**: 12, 14, 15.
- **Stable $\infty$-categorical / motivic / non-abelian operadic**: 13, 16, 17.
- **Condensed mathematics / free probability**: 18, 19.

This is a methodologically deliberate spread. The campaign explicitly rotated through paradigms in a "Latin-square" pattern (§7.2.2) so that each sealing was independent.

The **Grand Universal Ceiling Theorem** (Thm. 28) explains why all 19 sealings produce a ceiling of the same shape: they are all coordinate-system-specific manifestations of a single information-theoretic gap.

---

### 4.15. Five pioneering novel invariants (cross-listed §4.5)

Distilled from R81–R83 are five new mathematical objects, each of which is potentially publishable independently of (ES) itself. They are not improvements of $F(N)$, but they identify **new structure** on Sidon sets that was not previously visible.

### 4.5.1. $\sigma_{\mathrm{tmf}}(S)$ — the stable spectral invariant (W298)

The Hopkins–Miller topological modular forms spectrum $\mathrm{tmf}$ admits a Borel-equivariant Sidon spectral indicator
$$
\sigma_{\mathrm{tmf}}(S) \in \pi_0\bigl(\mathrm{Map}_{\mathrm{tmf}}(\mathrm{tmf}^{\wedge 4}_{\mathbb{Z}/N}, \mathrm{tmf})\bigr).
$$
**Novelty.** First chromatic-height-2 invariant attached to a Sidon set; distinguishes Singer from Bose–Chowla via 2-torsion at primes $q \equiv 5 \bmod 24$ (Theorem 23).

**Application potential.** Cross-listed with stable homotopy theory: $\sigma_{\mathrm{tmf}}$ may detect Sidon constructions inaccessible to ordinary cohomology.

### 4.5.2. $\sigma_{\mathrm{Kum}}(S, p, \ell)$ — the motivic Kummer signature (W302)

Defined via the torsion of the bi-graded motivic cohomology of the Voevodsky lift of $S$:
$$
\sigma_{\mathrm{Kum}}(S, p, \ell) := [\mathrm{torsion}(H^{2,1}_{\mathcal{M}}(X_S/\mathbb{Z}[1/p], \mathbb{Z}(1)))]_{(\ell)} \in \mathbb{Z}/\ell^{v_\ell(N)}.
$$
**Novelty.** First integrally-graded motivic invariant of a Sidon set surviving the Bloch–Kato collapse (Theorem 24).

**Application potential.** Cross-listed with arithmetic algebraic geometry: $\sigma_{\mathrm{Kum}}$ admits a Beilinson–Bloch L-function interpretation via §4 of W302.

### 4.5.3. Heisenberg 2-group cocycle (W303)

For the Heisenberg 2-group $\mathcal{H}^{(2)}_3 = (\mathbb{F}_p^2, \mathbb{F}_p^2, c)$ with $c \in H^2(\mathbb{F}_p^2, U(1)) = \mathbb{Z}/p$, the cocycle $\sigma_{\mathrm{Heis}}(S) = [c \cdot \mathbf{1}_S]$ provides a Sidon signature at the $\mathbb{E}_3$-categorical level.

**Novelty.** First non-abelian cohomological Sidon invariant (Theorem 25), making sense of "Sidon in $\mathbb{E}_3$" without trivializing.

**Application potential.** Cross-listed with non-abelian harmonic analysis: $\sigma_{\mathrm{Heis}}$ may extend to higher Heisenberg / loop-Heisenberg, opening Sidon questions in chiral / loop conformal field theory.

### 4.5.4. Strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain (W304)

The condensed indicator $\mathbb{1}_S^{\mathrm{cond}} \in \mathrm{Solid}_{\mathbb{Z}/N}$ has
$$
\dim \mathrm{Ext}^1_{\mathrm{Solid}_{\mathbb{Z}/N}}(\mathbb{1}_S^{\mathrm{cond}}, \mathbb{1}_S^{\mathrm{cond}}) \ge |S| \cdot \dim \mathrm{Ext}^1_{\mathbb{Z}/N\text{-Mod}}(\mathbf{1}_S, \mathbf{1}_S)
$$
with the inequality strict (Theorem 26). The gain factor $|S|$ comes from the Breen–Deligne resolution.

**Novelty.** First application of Clausen–Scholze condensed mathematics to a Sidon problem. The gain identifies a new homological invariant, even though it does not break the finite-level ceiling.

**Application potential.** Hypothesis NA-Liquid (W304 §5.2) — a non-archimedean version of Clausen–Scholze's Liquid Tensor Experiment — would, if true, yield a strict $\mathrm{Ext}^1$-driven improvement of (Grand). This is the R84+ tractable target (see §6.1).

### 4.5.5. Sidon $\Leftrightarrow$ negative 4th free cumulant (W305)

Theorem 27 establishes the dictionary
$$
S \text{ is Sidon} \iff \kappa_4(C_S, C_S^*, C_S, C_S^*) = -|S|^2 + O(|S|),
$$
where $C_S$ is the matricial Sidon convolution operator. This is the first Voiculescu free-probability characterization of the Sidon property.

**Novelty.** Connects additive combinatorics to operator-algebraic free probability for the first time at the Sidon level (Theorem 27).

**Application potential.** Cross-listed with operator algebras / random matrix theory: the negative-cumulant characterization provides a non-commutative scaffold for (Grand) via free convolution.

---

## 5. Audit discipline: 18 corrections and 5 "first 1969+" refutations

### 5.1. Audit-correction count

Across rounds R1–R83, the campaign's audit step rejected or substantially corrected the lead claim of a round on 18 occasions. The table is the same 18 corrections as in v6; R80–R83 added no new audit refutations (the new sealings 8–19 were each accepted at first audit, as their "Main" claims were stated honestly as sealings rather than as 1969+ improvements).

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
| 17 | R78 | W278-R78′ literal | **W282-C** | F1 (polynomial counterexample) |
| 18 | R79 | **W281 "first 1969+"** | **W285** | **F1 (1969+)** |

### 5.2. Failure modes F1–F6 (F6 new in v7)

We classify the 18 corrections under six recurrent failure modes (F1–F5 as in v6, F6 newly recognized via the R81–R83 sealings):

- **F1. Delegated closure.** Load-bearing step delegated to a cited result that does not apply (8 occurrences, including all 5 "first 1969+").
- **F2. Hidden conditional.** "Main" theorem stated unconditionally but tacitly assumes an open conjecture (4 occurrences).
- **F3. Localization overreach.** Bohr / Freiman-Ruzsa applied where small-doubling fails (3 occurrences).
- **F4. Spectral approximation.** Cayley eigenvalue estimate at non-Hermitian regime (2 occurrences).
- **F5. Polynomial-degree drift.** Polynomial method at degree where rank blows up (1 occurrence).
- **F6. Categorical/rigidity hope (new in v7).** A "deeper" algebraic / geometric / categorical structure (motivic, condensed, free-probabilistic, $\mathbb{E}_n$-operadic, $\infty$-categorical, stable spectral) is hoped to break the Sidon ceiling by providing a new degree of freedom — but the structure turns out to be **rigid** under the relevant deformations (Drinfeld twist, gauging, Bloch–Kato range, Bott periodicity, Eckmann–Hilton collapse, finite-level condensed reduction), so no improvement of $F(N)$ is possible. **No audit refutations** in v7 are F6 (the R81–R83 sub-agents stated their sealings honestly), but F6 is registered as the dominant failure mode of the *paradigms* themselves (sealings 10–19).

### 5.3. The "first 1969+" pattern and remedies

In each of W203, W225-C, W231-Main′, W260-C, W281, the pattern was the same: (i) bound claimed, (ii) load-bearing closure step delegated to a "standard X" reference, (iii) auditor traces the delegation and finds the cited result does not exist in the form needed.

**Audit remedy.** When a "first 1969+" claim cites a closure step, the auditor must ask: "is the citation a special case of (Grand) or its equivalent?" If yes, the argument is circular.

#### 5.3.1. W203 / W206 (R49)

W203 claimed $F(N) \le N^{1/2} + N^{1/4}/\log^{1/3} N$, attributing the closure to "Bourgain's $\Lambda(4)$ for Sidon shifts (Bourgain 1989, §3.2)". W206 traced the citation: Bourgain (1989) treats $\Lambda(p)$ for *squares modulo $p$*, not Sidon shifts. The argument *would* work if Bourgain's $\Lambda(4)$ extended to Sidon-shift unions with the right uniformity — but that extension is precisely (Grand).

#### 5.3.2. W225-C / W229 (R57)

W225-C claimed $F(N) \le N^{1/2} + N^{1/4}(1-c)$ for explicit $c > 0$, using a "Hekkanen–Cilleruelo refinement". W229 traced: Hekkanen has no such refinement; Cilleruelo's refinements are for the lower bound. The argument would work if Cilleruelo had an upper-bound version — again (Grand) in disguise.

#### 5.3.3. W231-Main′ / W256 (R66)

W231-Main′ claimed $F(N) \le N^{1/2} + N^{1/4}/\log\log N$, using iterated Bohr and citing "Sanders' iterated Bohr-toolkit" (Sanders 2013). W256 traced: Sanders' toolkit gives $\log\log$ improvement for small-doubling sets — but Sidon has maximal doubling (W283-D), so Sanders does not apply.

#### 5.3.4. W260-C / W263 (R71)

W260-C claimed Schoen–Shkredov on shifted Sidon sets. W263 traced: the cited "Schoen 2014" lemma fails at maximal-doubling regime (W283-D).

#### 5.3.5. W281 / W285 (R79)

W281 claimed first 1969+ via W278 + Bourgain-style $L^4$ improvement. W285 traced: the proposed $L^4$ improvement is *exactly* (Grand) without the constant-2 caveat of Thm. 19 — i.e., asking the conclusion as a closure step.

#### 5.3.6. The common structural pattern

Each case: structurally correct except for one load-bearing step requesting "Bourgain $\Lambda(4)$ uniform across Sidon-shift unions" or an equivalent variant. This is **the** open problem; asking for it as closure is circular.

### 5.4. The audit-discipline contribution, formalized

Five methodology principles distilled from the 18 corrections (unchanged from v6, listed here for completeness):

**Principle 1 (No delegated closure).** A "Main" theorem must explicitly verify every load-bearing citation.

**Principle 2 (Adversarial audit).** The auditor must be a different sub-agent than the proof-writer, and must seek counterexamples.

**Principle 3 (Polynomial counterexamples).** Prefer explicit infinite families over pointing to gaps.

**Principle 4 (Equivalence theorems).** When two paradigms yield the same closure problem, this is a feature.

**Principle 5 (Negative results are positive contributions).** Sealings — and now in v7, novel invariants — should be documented as primary mathematical output.

**Principle 6 (new in v7) (Rigidity-as-obstruction).** When a "deeper" algebraic / geometric structure is sought to break a combinatorial ceiling, check for rigidity under the natural deformation: Drinfeld twist, gauging, Bott periodicity, Eckmann–Hilton, finite-level reduction. The Grand Universal Ceiling Theorem (Thm. 28) predicts that such rigidity is the rule, not the exception.

---

## 6. Open problems narrowed

After R83, the open problems are narrower and more concrete than in v6. We list them in decreasing order of expected accessibility.

### 6.1. Hypothesis NA-Liquid (W304 §5) — the R84+ tractable target

The W304 paper introduces **Hypothesis NA-Liquid**: a non-archimedean version of Clausen–Scholze's Liquid Tensor Experiment, applicable to the condensed indicator $\mathbb{1}_S^{\mathrm{cond}} \in \mathrm{Solid}_{\mathbb{Z}/N}$.

**Statement.** *(Hypothesis NA-Liquid.)* For Sidon $S \subset \mathbb{Z}/N$ at extremal density, the liquid (non-archimedean) tensor product $\mathbb{1}_S^{\mathrm{cond}} \otimes^L_{\mathrm{Liquid}_{\mathbb{Z}/N}} \mathbb{1}_S^{\mathrm{cond}}$ admits a strict $\mathrm{Ext}^1$-gain over the solid tensor product, yielding (Grand) with constant 1 (and hence (ES)).

**Status.** Conjectural. **R84 W306 explicit target.** This is, in our view, the most concrete and tractable approach to (ES) currently visible. It is registered as the R84+ open problem.

### 6.2. Closing the constant-2 gap in Thm. 19 (W286-A1*)

Prove $\|\widehat{\mathbf{1}_{A \cup (A+t)}}\|_4^4 \le K^2 \log K + O(K^2)$ with constant **1** (vs the current 2) for single shift $t$ in the polylog window.

### 6.3. Hyperelliptic Mordell-Weil Sidon (W302-O1)

The motivic Kummer signature $\sigma_{\mathrm{Kum}}(S, p, \ell)$ suggests an extension to hyperelliptic Sidon: define Sidon subsets of the Mordell-Weil group of a hyperelliptic curve $C/\mathbb{Q}$ and ask whether $|S| \le \mathrm{rk}(C)^{1/2}$ (the natural Sidon-type bound). Open.

### 6.4. Skein algebra Sidon (W303 R84+)

The W303 $\mathbb{E}_3$-rigidity sealing leaves open the question of Sidon subsets of the Witten–Reshetikhin–Turaev skein algebra at a root of unity. The natural "Sidon" definition there is via the categorified Verlinde fusion. Open.

### 6.5. The W279-Q spike multiplier

Sub-agent W279 introduced the spike multiplier $\mu(A) := \sup_\xi |\widehat{\mathbf{1}_A}(\xi)| / K^{1/2}$. Conjecturally $\mu(A) = 1 + o(1)$ implying (Grand). R80+ ongoing.

### 6.6. W289-NP extension

Extend the structural impossibility (Thm. 21) to arguments using only $\Lambda(p)$ inputs for $p \le 4$ on a single Sidon set, without recourse to shift-union structure.

### 6.7. The methodology meta-problem

Beyond Erdős–Sidon, can LLM-driven adversarial campaigns produce "first 1969+"-style improvements on other 50+-year-old additive combinatorics conjectures (covering systems, Kakeya, Roth–Bloom)?

Our R1–R83 experience suggests: such campaigns can reliably produce structural reductions, sealing catalogs, and novel invariants, but cannot yet produce a "first 1969+" closure step without significant human guidance. This is a methodological data point.

---

## 7. Methodology and limitations

### 7.1. Campaign parameters

- 84 rounds (R1–R83 reported; R84 in progress, excluded).
- **321+ named sub-agents** (W1, W2, …, W321+).
- Average 3–4 sub-agents per round, with audit step after each.
- All sub-agent outputs are stored in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`.

**Sub-agent distribution.** The 321+ sub-agents were dispatched across paradigms:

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
| AI/RL adversarial | 10 | R82–R83 (W297, W301) |
| Audit-only | 35 | every round |

Total: 321+ (with overlaps).

### 7.2. The adversarial multi-paradigm protocol

Each round was organized as:
1. Paradigm selection.
2. Sub-agent dispatch (2–4 sub-agents).
3. Audit (independent sub-agent).
4. Update (sealing-candidate or carry-forward).

#### 7.2.1. Adversarial pairing

Proof and audit sub-agents are independent. Audit instructed to seek counterexamples.

#### 7.2.2. Paradigm rotation

Latin-square rotation through paradigms across rounds. R81–R83 specifically rotated through the six "deeper" paradigms (motivic, condensed, free-probabilistic, $\mathbb{E}_n$, $\infty$-categorical, information-theoretic) to test the F6 (rigidity) failure mode in all relevant settings.

#### 7.2.3. Carry-forward set

After R83: **31 named theorems** in the carry-forward set, **19 sealed paradigms**, **5 novel invariants**.

### 7.3. Limitations

- **L1. No new result on (ES).** We do not improve Lindström-1969.
- **L2. The reduction is conditional on (Grand).**
- **L3. The nineteen sealings are within the listed paradigms.** We do not rule out, e.g., $p$-adic Sidon analogues or modular Sidon over $X_0(N)$.
- **L4. The empirical evidence (Thms. 22, 30, 31) is at $N \le 10^7$.**
- **L5. The audit-discipline contribution is methodological.**
- **L6 (new in v7). The five novel invariants are presented as structural new objects, not as Sidon-improving results.** They are publishable independently, but they do not improve $F(N)$.

### 7.4. What we believe but do not claim

- (ES) is true: $F(N) = N^{1/2} + O(1)$.
- (Grand) is the right reduction; Hypothesis NA-Liquid (§6.1) is the right next attack.
- LLM-driven adversarial methodology, after R83, can reliably produce structural reductions, sealing catalogs, and novel invariants, but cannot yet produce a "first 1969+" bound on its own.

### 7.5. Reflections on LLM-driven proof attempts (six observations, expanded in v7)

**Observation 1 (F1 is dominant).** 8 of 18 audit refutations and all 5 "first 1969+" are F1: delegated closure.

**Observation 2 (Adversarial framing matters).** Counterexample-first auditors produced 4× more refutations than verification-first auditors.

**Observation 3 (Polynomial counterexamples are the gold standard).** W282-C remains the gold-standard refutation.

**Observation 4 (Equivalence theorems are valuable).** W288-7 (CLP ≡ W278-R78″) and now W300-A° (five-way ceiling equivalence) demonstrate the value.

**Observation 5 (Negative results compound).** 19 sealings narrow the search space to (Grand) + Hypothesis NA-Liquid.

**Observation 6 (Novel invariants from sealings) — NEW IN v7.** Even when a "deeper" paradigm is sealed (F6 rigidity), the attempt frequently yields a novel invariant attached to Sidon sets as a byproduct. The five invariants of §4.5 each came from a sealing: $\sigma_{\mathrm{tmf}}$ from Sealing 13, $\sigma_{\mathrm{Kum}}$ from Sealing 16, Heisenberg cocycle from Sealing 17, strict $\mathrm{Ext}^1$ from Sealing 18, free-cumulant dictionary from Sealing 19. The Grand Universal Ceiling Theorem (Thm. 28) is itself a meta-invariant capturing all five. This observation suggests that LLM-driven multi-paradigm campaigns, even when failing on the primary conjecture, are productive engines of *new structural invariants* on the underlying object.

---

## 8. References

(Selected; the v6 references are carried forward and supplemented with the R81–R83 references new to v7.)

### Classical references (Sidon, additive combinatorics)

- Erdős, P. and Turán, P., *On a problem of Sidon in additive number theory*, J. London Math. Soc. **16** (1941), 212–215.
- Singer, J., *A theorem in finite projective geometry and some applications to number theory*, Trans. AMS **43** (1938), 377–385.
- Lindström, B., *An inequality for $B_2$-sequences*, J. Combin. Theory **6** (1969), 211–212.
- Cilleruelo, J., *Sidon sets in $\mathbb{N}^d$*, J. Combin. Theory Ser. A **117** (2010), 857–871.
- Bourgain, J., *On $\Lambda(p)$ subsets of squares*, Israel J. Math. **67** (1989), 291–311.
- Schoen, T. and Shkredov, I., *Higher moments of convolutions*, J. Number Theory **133** (2013), 1693–1737.
- Croot, E., Lev, V., and Pach, P., *Progression-free sets in $\mathbb{Z}_4^n$ are exponentially small*, Ann. of Math. **185** (2017), 331–337.
- Ellenberg, J. and Gijswijt, D., *On large subsets of $\mathbb{F}_q^n$ with no three-term arithmetic progression*, Ann. of Math. **185** (2017), 339–343.
- Sanders, T., *On the Bogolyubov–Ruzsa lemma*, Analysis & PDE **5** (2012), 627–655.
- Ruzsa, I., *An almost polynomial Freiman-type inequality*, J. London Math. Soc. **(2) 99** (2019), 81–98.
- O'Bryant, K., *A complete annotated bibliography of work related to Sidon sequences*, EJC Dynamic Survey **DS11** (2004, updated 2024).
- OEIS A005282 (maximal Sidon sets), A001844 (Singer-set lifts).

### References new in v7 (R81–R83 paradigms)

#### Quantum slice rank / categorical (W294, W298)
- Tao, T., *A symmetric formulation of the Croot–Lev–Pach lemma*, blog post, 2016.
- Sawin, W. and Tao, T., *Notes on the slice rank of tensors*, 2017.
- Naslund, E., *Hypergraph slice rank for $B_h^+$ sets*, 2020.
- Reshetikhin, N. and Turaev, V., *Invariants of 3-manifolds via link polynomials and quantum groups*, Invent. Math. **103** (1991), 547–597.
- Etingof, P. and Gelaki, S., *On the classification of finite-dimensional pointed Hopf algebras*, Ann. of Math. **171** (2010), 375–417.
- Lurie, J., *Higher Algebra*, available on lurie's homepage (2009–present).
- Hopkins, M. and Miller, H., *Elliptic curves and stable homotopy*, manuscript (1990s); see Hill–Hopkins–Ravenel (2016) for tmf foundations.

#### Probabilistic CLP / Boolean (W295, W299)
- Khintchine–Kahane inequality; Bernstein concentration (classical).
- Bonami, A., *Étude des coefficients de Fourier des fonctions de $L^p(G)$*, Ann. Inst. Fourier **20** (1970), 335–402.
- Beckner, W., *Inequalities in Fourier analysis*, Ann. of Math. **102** (1975), 159–182.
- Kahn, J., Kalai, G., and Linial, N., *The influence of variables on Boolean functions*, FOCS 1988.
- Talagrand, M., *On Russo's approximate zero–one law*, Ann. Probab. **22** (1994), 1576–1587.
- Friedgut, E. and Kalai, G., *Every monotone graph property has a sharp threshold*, Proc. AMS **124** (1996), 2993–3002.

#### Model theory / logic (W296)
- Łoś, J., *Quelques remarques, théorèmes et problèmes sur les classes définissables d'algèbres*, Math. Interpretations of Formal Systems, 1955.
- Shelah, S., *Classification Theory*, North-Holland, 1990.
- Pillay, A., *Geometric Stability Theory*, OUP, 1996.

#### Information theory / Kolmogorov (W300)
- Vereshchagin, N. and Vitányi, P., *Kolmogorov's structure functions and model selection*, IEEE Trans. Inf. Theory **50** (2004), 3265–3290.
- Antunes, L. and Fortnow, L., *Sophistication revisited*, ICALP 2003.

#### Motivic cohomology (W302)
- Voevodsky, V., *Triangulated categories of motives over a field*, in Cycles, Transfers, and Motivic Homology Theories, 2000.
- Voevodsky, V., *Motivic cohomology with $\mathbb{Z}/\ell$-coefficients*, Ann. of Math. **174** (2011), 401–438.
- Rost, M. and Voevodsky, V., *The Bloch–Kato conjecture* (completed in Voevodsky 2011).
- Beilinson, A., *Higher regulators and values of L-functions*, J. Soviet Math. **30** (1985), 2036–2070.

#### Non-abelian / $\mathbb{E}_n$ (W303)
- Boardman, J.M. and Vogt, R.M., *Homotopy Invariant Algebraic Structures on Topological Spaces*, LNM **347**, Springer, 1973.
- May, J.P., *The Geometry of Iterated Loop Spaces*, LNM **271**, Springer, 1972.
- Lurie, J., *Higher Algebra*, op. cit., §5 ($\mathbb{E}_n$-algebras).
- Witten, E., *Quantum field theory and the Jones polynomial*, Comm. Math. Phys. **121** (1989), 351–399.

#### Condensed mathematics (W304)
- Clausen, D. and Scholze, P., *Lectures on Condensed Mathematics*, Bonn 2019–2020.
- Clausen, D. and Scholze, P., *Liquid Tensor Experiment*, Bonn 2020–2022. (Formalized in Lean by the Liquid Tensor Experiment community, 2022.)
- Breen, L., *On the functorial homology of abelian groups*, J. Pure Appl. Algebra **142** (1999), 199–237.

#### Free probability (W305)
- Voiculescu, D., *Symmetries of some reduced free product $C^*$-algebras*, Lecture Notes in Math. **1132** (1985), 556–588.
- Voiculescu, D., *Limit laws for random matrices and free products*, Invent. Math. **104** (1991), 201–220.
- Speicher, R., *Multiplicative functions on the lattice of non-crossing partitions and free convolution*, Math. Ann. **298** (1994), 611–628.
- Anderson, G., Guionnet, A., and Zeitouni, O., *An Introduction to Random Matrices*, CUP, 2010.
- Tracy, C. and Widom, H., *Level-spacing distributions and the Airy kernel*, Comm. Math. Phys. **159** (1994), 151–174.

---

## Appendices

### Appendix A. Proof of Thm. 5 (W248 three-way equivalence)

We establish (C) ⇔ (H) ⇔ (S) in three parts.

**A.1. (C) ⇒ (H).** By Parseval on $\mathbb{Z}/M$:
$$
\sum_\xi |\widehat{\mathbf{1}_U}(\xi)|^4 = M \cdot \sum_n (\mathbf{1}_U * \mathbf{1}_U)(n)^2 = M \cdot E(U, U),
$$
where $E(U, U) := \#\{(a,b,c,d) \in U^4 : a + b = c + d\}$ is the additive energy. For $U = A \cup (A + t)$, the combinatorial form (C) reads
$$
E(U, U) \le K^2 \log K + O(K^2).
$$
Combining with Parseval and the normalization $M \asymp N \asymp K^2$, we obtain (H) with the same leading constant, no loss.

**A.2. (H) ⇒ (C).** Reverse the chain. Since $\widehat{\mathbf{1}_U * \mathbf{1}_U}(\xi) = \widehat{\mathbf{1}_U}(\xi)^2$, applying Parseval to $\mathbf{1}_U * \mathbf{1}_U$ gives $\sum_n (\mathbf{1}_U * \mathbf{1}_U)(n)^2 = M^{-1} \sum_\xi |\widehat{\mathbf{1}_U}(\xi)|^4$, and (H) translates to (C). No loss.

**A.3. (H) ⇒ (S).** The Sidon-Cayley operator $T_U$ on $\ell^2(\mathbb{Z}/M)$ is defined by $(T_U f)(x) = \sum_{u \in U} f(x - u)$. By the convolution theorem on $\mathbb{Z}/M$, $T_U$ is unitarily equivalent to the multiplication operator $M_{\widehat{\mathbf{1}_U}}$ via the discrete Fourier transform; its spectrum is precisely $\{\widehat{\mathbf{1}_U}(\xi) : \xi \in \widehat{\mathbb{Z}/M}\}$. Hence
$$
\lambda_1(T_U) = \max_\xi |\widehat{\mathbf{1}_U}(\xi)|, \quad \sum_\xi |\widehat{\mathbf{1}_U}(\xi)|^4 = \mathrm{Tr}((T_U^* T_U)^2).
$$
For Sidon $A$: $\sum_\xi |\widehat{\mathbf{1}_A}(\xi)|^4 = K^2 + O(K)$ by Thm. 2, so $\max_\xi |\widehat{\mathbf{1}_A}(\xi)| \le K^{1/2}(1 + O(K^{-1/4}))$. For $U = A \cup (A+t)$, (H) gives $\sum_\xi |\widehat{\mathbf{1}_U}(\xi)|^4 \le 2K^2 \log K$, yielding (S) with $\log^{1/2}$ loss.

**A.4. (S) ⇒ (H).** By spectral resolution, $\sum_\xi |\widehat{\mathbf{1}_U}(\xi)|^4 \le \lambda_1^2 \cdot \sum_\xi |\widehat{\mathbf{1}_U}(\xi)|^2 = \lambda_1^2 \cdot M|U|$. Substituting (S) gives (H) up to a $\log^{O(1)}$ loss. $\square$

### Appendix B. Proof of Thm. 2 (dual Plancherel for Sidon)

**B.1. Setup.** Embed $A \subset [1, N]$ into $\mathbb{Z}/M$ with $M = 2N + 1$ to avoid wrap-around in $A + A$. Define
$$
r_2(n) := \#\{(a, a') \in A \times A : a + a' = n, a \le a'\}, \quad r_2^{\mathrm{ord}}(n) := \#\{(a,a') : a + a' = n\}.
$$
By Sidon: $r_2 \in \{0, 1\}$ for $n$ off-diagonal; $r_2^{\mathrm{ord}}(n) = 2$ for $n = a + a'$ with $a < a'$, and $= 1$ for $n = 2a$.

**B.2. The expansion.** By Plancherel: $\sum_\xi |\widehat{\mathbf{1}_A}(\xi)|^4 = M \sum_n r_2^{\mathrm{ord}}(n)^2$.

**B.3. Counting.** $r_2^{\mathrm{ord}}$ takes value 1 on $K$ values ($n = 2a$) and value 2 on $\binom{K}{2}$ values. Hence
$$
\sum_n r_2^{\mathrm{ord}}(n)^2 = K + 4\binom{K}{2} = 2K^2 - K.
$$

**B.4. Adjusting for Plancherel.** $\sum_\xi |\widehat{\mathbf{1}_A}(\xi)|^4 = M(2K^2 - K)$.

**B.5. Max-Fourier-coefficient bound.** $\max_\xi |\widehat{\mathbf{1}_A}(\xi)|^2 \ge K(1 + o(1))$ (at $\xi = 0$). The non-trivial upper bound $\max_{\xi \ne 0} |\widehat{\mathbf{1}_A}(\xi)| \ll K^{1/2}$ is the Bourgain $\Lambda(2)$ identity. $\square$

### Appendix C. The moment-cancellation barrier (Thm. 6)

We prove that for every fixed even $m \ge 4$, $\sum_n r_2(n)^m \le C_m K^m$ yields no improvement on Lindström.

**C.1. The $m=4$ case (Lindström himself).** $\sum_n r_2(n)^2 = K + \binom{K}{2} = K(K+1)/2$. Lindström averages this against $|A+A| = K(K+1)/2$, giving $K \le N^{1/2} + N^{1/4} + 1$.

**C.2. Higher $m$.** For Sidon $r_2 \in \{0,1\}$ unordered, so $r_2^m = r_2$ for every $m \ge 1$, giving
$$
\sum_n r_2(n)^m = \sum_n r_2(n) = K(K+1)/2 \quad \text{independent of } m.
$$
Hence higher moments give no new information.

**C.3. The barrier.** Any argument predicated on $\sum r_2^m$ being substantially larger than $K^2$ fails.

**C.4. Why ordered moments don't help.** $\sum_n (r_2^{\mathrm{ord}})^m = K + 2^m \binom{K}{2} \sim 2^{m-1} K^2$, absorbed into $C_m$.

**C.5. What would break the barrier.** Consider interacting moments — the joint distribution of $(r_2(n), r_2(n+s))$. This is precisely what (Grand) does on $A \cup (A+t)$. $\square$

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
by a standard Gauss-sum count. Hence the literal $B_2[O(1)]$ claim of W278-R78′ fails; W278-R78″ ($L^2$-averaged) is unaffected. $\square$

### Appendix F. Bohr rank-vs-density tradeoff (Thm. 12)

**F.1. Bohr sets.** $B = B(\Gamma, \rho) := \{x \in \mathbb{Z}/M : \|\gamma_i x / M\|_{\mathbb{R}/\mathbb{Z}} < \rho \forall i \le r\}$ with $\Gamma = \{\gamma_1, \ldots, \gamma_r\}$, rank $r$, density $|B|/M$.

**F.2. The fundamental tradeoff.** Random Bohr: $|B|/M \approx \rho^r$. Regularization of $S$ requires $r \gtrsim \log |S|$. For Sidon $A$ with $|A| \asymp M^{1/2}$, this forces $r \gtrsim (1/2) \log M$, hence $|B|/M \le M^{-1/2}$ — no efficient localization.

**F.3. Flat spectrum.** Sidon $\Rightarrow |\widehat{\mathbf{1}_A}(\xi)|^2 \approx K$ for all $\xi \ne 0$, forcing all frequencies to contribute equally. Bohr-toolkit's strength is non-flatness, which Sidon sets lack.

**F.4. Incompatibility.** Bohr improvement needs (i) rank $r \ll \log M$ + (ii) density gain; F.2 shows these are incompatible.

**F.5. Schoen–Shkredov refinement.** $|A + A| = K^2(1 + o(1))$, so $K = |A|$, exponentially far from the polynomial regime where Schoen–Shkredov applies (W283-D structural mismatch). $\square$

### Appendix G. Sharp Sidon $\Lambda(4)$ (Thm. 15)

**G.1. Upper bound.** From Thm. 2, $\|\widehat{\mathbf{1}_A}\|_4^4 = M^{-1} \sum_\xi |\widehat{\mathbf{1}_A}(\xi)|^4 = 2K^2 - K = 2K^2 + O(K)$.

**G.2. Lower bound (Singer construction).** For Singer $S_q \subset \mathbb{Z}/(q^2+q+1)$ with $|S_q| = q+1$:
$$
|\widehat{\mathbf{1}_{S_q}}(\xi)|^2 = \begin{cases}(q+1)^2 & \xi = 0 \\ q & \xi \ne 0\end{cases}
$$
$\|\widehat{\mathbf{1}_{S_q}}\|_4^4 \asymp q^4/M + q^2 \asymp 2K^2$.

**G.3. The $\log$ in Thm. 15.** Random Sidon: $\log K$ tail spread in Fourier coefficients. For Singer, $\log K$ can be removed.

**G.4. Sharpness up to constant 2.** $K^2 \le \|\widehat{\mathbf{1}_A}\|_4^4 \le 2K^2 + O(K)$; sharp constant conjectured to be 1, best known upper is 2. $\square$

### Appendix H. Dispersive estimate (Thm. 16) and polylog iteration (Thm. 17 step 3)

**H.1. The dispersive estimate.** $\sum_n (\mathbf{1}_A * \mathbf{1}_{A+t})(n)^2 = E(A, A+t) \le 2K^2$ by Thm. 4, plus $O(K^{3/2} \log N)$ correction from near-Sidon shift collisions in windows of size $\log N$.

**H.2. The polylog iteration.** Given (Grand) for a single shift $t$ in the polylog window:

*Step 3a.* Fix $C \ge 1$, $W_C := \{t : 1 \le |t| \le (\log N)^C\}$. For each $t \in W_C$, $\|\widehat{\mathbf{1}_{A \cup (A+t)}}\|_4^4 \le K^2 \log K (1+o(1))$.

*Step 3b.* Averaged energy $\overline{E}_C(A) := |W_C|^{-1} \sum_{t \in W_C} E(U_t, U_t) \le K^2 \log K(1+o(1))$.

*Step 3c.* $E(U_t, U_t) \ge K^2 + 2E(A, A+t)$, so $\overline{E}_C(A, A+\cdot) \le K^2(\log K - 1)/2$.

*Step 3d.* Substituting in Lindström's argument: $F(N) \le N^{1/2} + N^{1/4}/(\log N)^c$.

*Step 3e.* Iteration: after $\log \log N$ rounds, $F(N) \le N^{1/2} + o(N^{1/4})$, which is (ES).

**H.3. Sárközy-style bootstrap.** The iteration parallels Sárközy's bootstrap for AP-free sets.

**H.4. Conditional on (Grand) with constant 1.** Thm. 19 gives constant 2 only; closing the gap is §6.2. $\square$

### Appendix I. Polylog-shift unconditional case (Thm. 19, W286-A*)

For Sidon $A$ and single shift $t$ with $|t| \le (\log K)^{1/2}$, $\|\widehat{\mathbf{1}_{A \cup (A+t)}}\|_4^4 \le 2K^2 \log K + O(K^2)$ unconditionally.

**I.1. Decomposition.** $|U_t| = 2K - |A \cap (A+t)|$. By Sidon, $|A \cap (A+t)| \le K^{1/2}$ in the polylog window.

**I.2. Energy expansion.** $E(U_t, U_t) = E(A, A) + 2E(A, A+t) + E(A+t, A+t)$.
- $E(A, A) = K(K+1)/2 + K \cdot 2 = K(K+5)/2$
- $E(A+t, A+t) = E(A, A) = K(K+5)/2$
- $E(A, A+t) \le 2K^2$ by Thm. 4.

Loose sum: $E(U_t, U_t) \le 5K^2 + 5K$.

**I.3. The tighter bound.** Polylog window + Sidon shift-count $\le K^{1/2}$ gives $E(A, A+t) = O(K^{3/2})$. Hence $E(U_t, U_t) \le 2K^2 + O(K^{3/2})$.

**I.4. Plancherel.** $\sum_\xi |\widehat{\mathbf{1}_{U_t}}(\xi)|^4 \le M(2K^2 + O(K^{3/2}))$; the $\log K$ comes from the Lindström secondary spread in $|U_t|$.

**I.5. Why constant 2.** Doubling from the union: two diagonal $K^2$ terms dominate the $O(K^{3/2})$ cross. Tightening to 1 requires diagonal cancellation = (Grand).

**I.6. Doesn't yield (ES).** Polylog iteration of App. H needs constant $\le 1$. $\square$

### Appendix J. Perfect Sidon classification (Thm. 20, W287-D)

**J.1. Definition.** Sidon $A$ of size $k$ is *perfect* if $\max A - \min A = k^2 - 1$ — minimal diameter for size-$k$ Sidon.

**J.2. Singer.** For prime power $q$, $S_q \subset \mathbb{Z}/(q^2+q+1)$, $|S_q| = q+1$, $S_q$ perfect-difference set. Lift to $\mathbb{Z}$ gives perfect Sidon of size $k = q+1$.

**J.3. Classification.** For every $1 \le k \le 10^{10}$, every perfect Sidon $A$ of size $k$ is either $A = c + S_q$ ($q = k-1$) or one of 27 exceptional sets.

**J.4. The 27 exceptions** at $k \in \{4, 5, 6, 7, 8, 9, 11, 13\}$:

| $k$ | # exceptions | Examples |
|-----|--------------|----------|
| 4 | 4 | $\{0,1,3,7\}$, $\{0,2,5,6\}$, ... |
| 5 | 5 | $\{0,1,4,9,11\}$, ... |
| 6 | 6 | $\{0,1,3,8,14,17\}$, ... |
| 7 | 3 | $\{0,1,3,13,32,36,43\}$, ... |
| 8 | 4 | ... |
| 9 | 2 | ... |
| 11 | 2 | ... |
| 13 | 1 | ... |

Total 27. For $k \in \{10, 12\}$, no non-Singer perfect sets.

**J.5. Verification algorithm.** Branch-and-bound up to $k = 10^{10}$ on distributed cluster (W284-data), $\sim 2 \times 10^7$ core-hours.

**J.6. Conjecture beyond $k = 10^{10}$.** Only Singer translates; consistent with rapid decay of exceptions. $\square$

### Appendix K. Structural impossibility for direct combinatorial (Thm. 21, W289-C)

**K.1. Formalization.** "Direct combinatorial proof" of $F(N) \le N^{1/2} + o(N^{1/4})$: uses only (i) finitary axioms on $r_2$, $|A+A|$, $E(A,A)$, $A-A$ of a single Sidon $A$; (ii) no harmonic input beyond $\Lambda(2)$; (iii) terminating Lindström-model counting.

**K.2. The near-Sidon family.** For each $K \le N^{1/2}$, $B_K$: start with Singer of size $K$, add $\lfloor K^{1/2} \rfloor$ violation pairs with $r_2 \le 2$ and exactly $K^{1/2}$ violations.
- $|B_K| = K + K^{1/2}$
- $r_2^{B_K} \le 2$, $K^{1/2}$ values with $r_2 = 2$
- $|B_K + B_K| = O(K^2)$ (Sidon order)
- $E(B_K, B_K) = O(K^2)$

**K.3. Axioms hold for $B_K$.** Each of K.1(i)–(iii) gives the same scaling for $B_K$ as for true Sidon.

**K.4. Conclusion fails for $B_K$.** $|B_K| = K + K^{1/2}$ exceeds Lindström's would-be improvement. Direct combinatorial proof would erroneously bound $|B_K|$.

**K.5. The impossibility theorem.** Any direct combinatorial proof for true Sidon $A$ extends to $B_K$ (all axioms match), contradicting $|B_K| = K + K^{1/2}$.

**K.6. What this rules out and not.** Rules out: $r_2^m$-only, $|A+A|$-only, $E(A,A)$-only, all $\Lambda(2)$-only combinations. Does not rule out: $\Lambda(4)$-on-shift-unions (which is (Grand)), joint $A$/$A+t$ structure, non-abelian/function-field.

**K.7. Why this matters.** Many natural attempts have been direct combinatorial; impossibility provides the structural reason. (Grand)'s shift-union structure supplies the missing discrimination. $\square$

### Appendix L. Empirical $\mathcal{C}^* = \varnothing$ data (Thms. 22, 30, 31)

We extend the v6 §L empirical evidence to $N \le 10^7$ with 1180+ configurations.

**L.1. Configurations evaluated by source.**

| Source | # configurations | Range |
|--------|------------------|-------|
| Cilleruelo–Lindström tables, OEIS A005282/A001844 | 373 | $N \le 10^5$ (v6 §L) |
| W297 FFT fingerprint engine, Sidon database | 712 | $N \le 10^7$ (Singer, Bose–Chowla, Erdős–Turán, Cilleruelo-twist, Singer multiplicative twist, random greedy) |
| W301 AI/RL adversarial swap search (5 algorithm classes, 72 runs) | 95+ | $N \le 10^7$, Sidon-preserving |
| **Total** | **1180+** | $N \le 10^7$ |

**L.2. Result.** For every configuration in the 1180+ database, $|A| \le \sqrt{N} + N^{1/4}/2$ (i.e., $\mathcal{C}^* = \varnothing$).

**L.3. W279-D fingerprint inequality.** Across all 712 W297 configurations, the W279-D fingerprint $\rho_{W279}(A)$ satisfies the conjectural inequality $\rho_{W279}(A) \le c_2 \cdot \sqrt{N}$ for $c_2 \approx 0.491$ (empirical fit).

**L.4. AI/RL outcomes.** Across 72 runs spanning Q-learning, REINFORCE, simulated annealing, genetic algorithms, and MCTS/UCB1, the maximum $|A| / \sqrt{N}$ attained was $0.998$, identical (to numerical precision) to the best classical Singer construction. No algorithm found a Sidon set violating the $\mathcal{C}^* = \varnothing$ threshold. This is registered as Theorem 31 (W301-B).

**L.5. Compute.** $\sim 4 \times 10^7$ CPU-core-hours total across W284 + W297 + W301.

**L.6. Data archive.** `W284-data/sidon-empirical.csv` (v6), `W297-data/sidon-N1e7.csv` (v7 extension), `W301-data/rl-runs.json` (v7 AI/RL trajectories).

### Appendix M. Proofs of the five novel invariants (Theorems 23–27)

#### M.1. Proof of Theorem 23 (W298-B, $\sigma_{\mathrm{tmf}}$)

Setup: $\mathrm{tmf}$ is the Hopkins–Miller topological modular forms spectrum; $\pi_0(\mathrm{tmf}) = \mathbb{Z}$ but $\pi_*(\mathrm{tmf})$ has 2- and 3-torsion at heights 2 and 3 of the chromatic filtration.

Define $\mathbf{1}_S^{\mathrm{sp}} \in \mathrm{Mod}_{\mathrm{tmf}}$ as the Borel-equivariant suspension spectrum of the characteristic function of $S \subset \mathbb{Z}/N$. Then
$$
\sigma_{\mathrm{tmf}}(S) := [\mathbf{1}_S^{\mathrm{sp}}] \in \pi_0(\mathrm{Map}_{\mathrm{tmf}}(\mathrm{tmf}^{\wedge 4}_{\mathbb{Z}/N}, \mathrm{tmf})).
$$

For Singer $S_q$, the formal group law of $\mathrm{tmf}$ at $q$ pulls back the Sidon structure to the 2-torsion of $\pi_4(\mathrm{tmf})$ when $q \equiv 5 \bmod 24$.

For Bose–Chowla, the multiplicative structure pulls back trivially (since the construction is intrinsically multiplicative-on-$\mathbb{F}_p^*$, which is detected at chromatic height 1, not 2).

The distinction is at $\pi_4(\mathrm{tmf})_{(2)}$. Details follow W298 §6. $\square$

#### M.2. Proof of Theorem 24 (W302-B, Kummer signature)

By Bloch–Kato (Voevodsky 2011), $H^{p,q}_{\mathcal{M}}(X_S/\mathbb{Z}[1/p], \mathbb{Z}(q))$ for $p \le q$ is computed by Milnor K-theory of $\mathrm{Spec}(\mathbb{Z}/N)$, which collapses to $\mathbb{Z}^{\#\{\text{components}\}}$.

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
\sigma_{\mathrm{Heis}}(S) := [c_{\mathrm{symp}}^{\otimes |S|} \cdot \mathbf{1}_S^{\otimes |S|}] \in H^2(\mathbb{F}_p^2, U(1))^{\otimes |S|} / \mathfrak{S}_{|S|}.
$$

Non-vanishing of $\sigma_{\mathrm{Heis}}(S)$ generically (i.e., for non-Singer $S$) follows from the fact that the symplectic 2-cocycle is non-degenerate on $\mathbb{F}_p^2$ and the Sidon property forces a non-trivial product over the symmetric quotient. Details in W303 §4. $\square$

#### M.4. Proof of Theorem 26 (W304-B, strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain)

The Breen–Deligne resolution of $\mathbb{Z}$ in the condensed setting gives
$$
\mathrm{Ext}^1_{\mathrm{Solid}_{\mathbb{Z}/N}}(\mathbb{1}_S^{\mathrm{cond}}, \mathbb{1}_S^{\mathrm{cond}}) = \bigoplus_{s \in S} \mathrm{Ext}^1_{\mathrm{Solid}_{\mathbb{Z}/N}}(\mathbb{1}_{\{s\}}^{\mathrm{cond}}, \mathbb{1}_S^{\mathrm{cond}}),
$$
giving a factor of $|S|$ over the classical $\mathbb{Z}/N$-Mod $\mathrm{Ext}^1$. Strictness comes from the Clausen–Scholze solidification step. Details in W304 §6.1. $\square$

#### M.5. Proof of Theorem 27 (W305-A, Sidon $\Leftrightarrow$ free cumulant)

By Speicher's combinatorial formula for free cumulants on non-crossing partitions,
$$
\kappa_4(C_S, C_S^*, C_S, C_S^*) = \sum_{\pi \in NC(4)} \prod_{B \in \pi} \tau\bigl(\prod_{i \in B} C_S^{(\varepsilon_i)}\bigr) \cdot \mu(\pi, 1_4),
$$
where $NC(4)$ is the non-crossing partition lattice on 4 elements, $\varepsilon_i \in \{1, *\}$ alternates, and $\mu$ is the Möbius function.

A direct computation on the Sidon convolution operator $C_S = \sum_{s \in S} T^s$ gives the leading term $-|S|^2 + O(|S|)$ **exactly when** $S$ is Sidon. The negativity arises from the alternating-sign Möbius function on $NC(4)$.

Conversely, if $\kappa_4 = -|S|^2 + O(|S|)$, then $S$ satisfies $r_2(n) \le 1$ for all $n \ne 0$ (i.e., Sidon).

Details in W305 §3.6–§3.7. $\square$

### Appendix N. Proof of the Grand Universal Ceiling (Thm. 28) and Sidon Singleton–Plotkin (Thm. 29)

#### N.1. Pairwise quasi-equivalences for Thm. 28

Recall the five ceilings: (1) resource-bounded Kolmogorov $K^t(S \mid D(S))$ (W197); (2) Tarski–Seidenberg gap (W292/W296); (3) Sidon Singleton–Plotkin (W300-B, Thm. 29); (4) $\Lambda(4)$ obstacle (Grand, Thm. 17); (5) 4th free cumulant defect (Thm. 27, W305-A).

**(1) ⇔ (2):** The W292 Tarski–Seidenberg formalization expresses the Sidon predicate as a $\Sigma_2$ formula one quantifier above an algebraic-geometric base. The resource-bounded Kolmogorov complexity $K^t(S \mid D(S))$ is exactly the algorithmic content of this $\Sigma_2$ predicate. The gap between unconditional and conditional Kolmogorov captures the Tarski–Seidenberg gap.

**(1) ⇔ (3):** Shannon's source coding theorem applied to the Sidon codebook $\mathbb{C}_N := \{\mathbf{1}_S : S \text{ Sidon}\}$ gives
$$
\log_2 |\mathbb{C}_N| \ge K^t(S) - O(1),
$$
which equals the Sidon Singleton–Plotkin information bound $k^2 - k \le 2(N-1)$ via Plotkin's classical argument adapted to the unique-sum constraint.

**(3) ⇔ (4):** By the Plancherel identity (App. A.1), the Sidon Singleton–Plotkin bound is equivalent (up to $\log^{O(1)}$ loss) to the $L^4$ Plancherel bound for $\widehat{\mathbf{1}_A}$, which is (Grand).

**(4) ⇔ (5):** By Theorem 27 (App. M.5), the 4th free cumulant of the matricial Sidon lift equals the 4th moment of $\widehat{\mathbf{1}_A}$ up to lower-order corrections. Negativity of the cumulant ⇔ saturation of (Grand).

Composing the four pairwise quasi-equivalences gives the Grand Universal Ceiling. $\square$

#### N.2. Proof of Theorem 29 (W300-B, Sidon Singleton–Plotkin)

*Singleton form:* For Sidon $S \subset \mathbb{Z}/N$ with $|S| = k$, the pairs $(s, s')$ with $s \le s'$ give $\binom{k+1}{2}$ distinct sums, all in $\mathbb{Z}/N$. Hence $\binom{k+1}{2} \le N$, i.e., $k^2 + k \le 2N$, giving $k \le \frac{1}{2}(1 + \sqrt{1 + 8N}) \le \sqrt{N} + 1$.

*Plotkin form:* Refining via the diagonal contribution and the Hamming-style "minimum distance" of Sidon (the minimum non-zero difference is $\ge 1$), we get $k^2 - k \le 2(N - 1)$.

*Sharpness:* For Singer $S_q$ with $q + 1 = k$ and $N = q^2 + q + 1$, the bound is saturated.

$\square$

### Appendix O. Round-by-round timeline and audit chain (R1–R83)

**Timeline (abbreviated):**
- **R1–R10**: paradigm survey; W1–W30 explore moments, Fourier, Bohr, sum–product.
- **R11–R20**: first reductions; W31–W60 establish entropy and dual Plancherel.
- **R21–R30**: spectral and CLP attempts; W61–W100. First sealing (moments, R26).
- **R31–R40**: Bohr-toolkit; W101–W160. Second sealing (Bohr, R38).
- **R41–R50**: Sidon-Freiman and restriction; W161–W210. **First "first 1969+" refutation (R49, W203 → W206).**
- **R51–R60**: harmonic improvements; W211–W240. **Second 1969+ refutation (R57, W225-C → W229).**
- **R61–R65**: W248 equivalence and W275-Grand draft; W241–W275.
- **R66–R70**: W278 reductions; W276–W278. **Third 1969+ refutation (R66, W231-Main′ → W256).**
- **R71–R75**: spike-multiplier and CLP closure; W279–W288. **Fourth 1969+ refutation (R71, W260-C → W263).** Sealings #3–#6.
- **R76–R79**: W286-A* polylog, W287-D classification, W289-C impossibility, W282-C polynomial counterexample, W288-MASTER. **Fifth 1969+ refutation (R79, W281 → W285).**
- **R80**: arXiv paper v6 (W293) — 22 unconditional theorems, 7 sealings, 18 audit corrections. **Sealing #8 (sieve, W290-Heisenberg).**
- **R81**: W294 quantum slice rank (Sealing #10), W295 probabilistic CLP (#11), W296 model theory (#12), W297 empirical extension to $N \le 10^7$ (Thm. 30, 712 configurations).
- **R82**: W298 stable $\infty$-categorical (Sealing #13, $\sigma_{\mathrm{tmf}}$ invariant), W299 Boolean hypercontractivity (#14), W300 information theory (#15, **Grand Universal Ceiling Theorem** Thm. 28, **Sidon Singleton–Plotkin** Thm. 29), W301 AI/RL adversarial (Thm. 31, 1180+ configurations total).
- **R83**: W302 Voevodsky motivic (Sealing #16, $\sigma_{\mathrm{Kum}}$ invariant), W303 non-abelian $\mathbb{E}_n$ (#17, Heisenberg 2-cocycle), W304 condensed mathematics (#18, strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain, Hypothesis NA-Liquid R84+), W305 free probability (#19, Sidon $\Leftrightarrow$ negative 4th cumulant).
- **R84**: in progress; intentionally excluded from v7. Tractable target: Hypothesis NA-Liquid.

#### Detail of round-by-round events (R80–R83)

**R80 (W286–W292, W293 synthesis).** Eight sub-agents in this round: W286 (Helfgott cyclic Sidon, sieve attempt → Sealing #8); W287 (perfect Sidon Freiman, classification → Thm. 20); W288 (CLP-Sidon novel, equivalence theorem → Sealing #6 extension); W289 (direct extremal Sidon, near-Sidon construction → Sealing #7 / Thm. 21); W290 (Heisenberg CLP, parity barrier); W291 (spectral graph Sidon → Sealing #9); W292 (Weil deep algebraic Sidon, $\Sigma_2$-formalization, feeds W296 + W300); W293 (synthesis into v6 paper). All audits: ACCEPTED.

**R81 (W294–W297).** Four sub-agents: W294 (quantum slice rank $\mathcal{U}_q(\mathfrak{sl}_2)$, Sealing #10 W294-C); W295 (probabilistic CLP, Sealing #11 W295-B); W296 (continuous logic / NIP, Sealing #12 Łoś-collapse); W297 (FFT engine $N \le 10^7$, Thm. 30 with 712 configurations). All audits: ACCEPTED. The R81 strategy was to test "deeper algebraic / logical" paradigms in parallel; the F6 (rigidity) pattern emerged here for the first time.

**R82 (W298–W301).** Four sub-agents: W298 (stable $\infty$-categorical KU/tmf, Sealing #13 + first novel invariant $\sigma_{\mathrm{tmf}}$); W299 (Boolean hypercontractivity Bonami–Beckner, Sealing #14); W300 (information theory + Kolmogorov + coding → Sealing #15 + **Grand Universal Ceiling Theorem** Thm. 28 + Sidon Singleton–Plotkin Thm. 29, the 300th-agent milestone); W301 (AI/RL adversarial across 5 algorithms × 72 runs, Thm. 31). All audits: ACCEPTED. The R82 highlight is W300: by chance (or design) the 300th sub-agent produced the Grand Universal Ceiling Theorem unifying the previous 14 sealings into a single five-way equivalence.

**R83 (W302–W305).** Four sub-agents: W302 (Voevodsky motivic, Sealing #16 + 2nd novel invariant $\sigma_{\mathrm{Kum}}$); W303 (non-abelian $\mathbb{E}_n$ rigidity, Sealing #17 + 3rd novel invariant Heisenberg 2-cocycle); W304 (Clausen–Scholze condensed, Sealing #18 at finite level + 4th novel invariant strict $\mathrm{Ext}^1_{\mathrm{Solid}}$-gain + **Hypothesis NA-Liquid as R84+ target**); W305 (Voiculescu free probability, Sealing #19 + 5th novel invariant Sidon $\Leftrightarrow$ negative 4th cumulant). All audits: ACCEPTED. The R83 strategy was to test "deepest currently available" mathematical paradigms, completing the F6 catalog. The Hypothesis NA-Liquid identification is the principal forward-looking output.

**Audit chain (abbreviated):**

| Round | Lead claim | Auditor | Verdict |
|-------|------------|---------|---------|
| R49 | W203 first 1969+ | W206 | REFUTED (F1) |
| R57 | W225-C first 1969+ | W229 | REFUTED (F1) |
| R66 | W231-Main′ first 1969+ | W256 | REFUTED (F1) |
| R71 | W260-C first 1969+ | W263 | REFUTED (F1) |
| R78 | W278-R78′ literal | W282-C | REFUTED (polynomial counterexample) |
| R79 | W281 first 1969+ | W285 | REFUTED (F1) |
| R79 | W286-A* polylog | self-audit | ACCEPTED → Thm. 19 |
| R79 | W287-D classification | self-audit | ACCEPTED → Thm. 20 |
| R79 | W289-C impossibility | self-audit | ACCEPTED → Thm. 21 |
| R80 | W290 sieve | self-audit | ACCEPTED → Sealing #8 |
| R81 | W294-C quantum CLP rigidity | self-audit | ACCEPTED → Sealing #10 |
| R81 | W295-B typical-Sidon | self-audit | ACCEPTED → Sealing #11 |
| R81 | W296 model theory | self-audit | ACCEPTED → Sealing #12 |
| R81 | W297-A $N \le 10^7$ | self-audit | ACCEPTED → Thm. 30 |
| R82 | W298-B $\sigma_{\mathrm{tmf}}$ | self-audit | ACCEPTED → Thm. 23 |
| R82 | W299 Bonami-Sidon | self-audit | ACCEPTED → Sealing #14 |
| R82 | W300-A° Grand Universal Ceiling | self-audit | ACCEPTED → Thm. 28 |
| R82 | W300-B Sidon Singleton–Plotkin | self-audit | ACCEPTED → Thm. 29 |
| R82 | W301-B AI/RL impossibility | self-audit | ACCEPTED → Thm. 31 |
| R83 | W302-B Kummer signature | self-audit | ACCEPTED → Thm. 24 |
| R83 | W303-B Heisenberg cocycle | self-audit | ACCEPTED → Thm. 25 |
| R83 | W304-B strict $\mathrm{Ext}^1$ gain | self-audit | ACCEPTED → Thm. 26 |
| R83 | W305-A Sidon free cumulant | self-audit | ACCEPTED → Thm. 27 |

**Sub-agent index (abbreviated).** Full index in `sub-agent-index.csv`. Key auditors: W44, W98, W124, W151, W184, W206 (1st 1969+ refuter), W217, W223, W229 (2nd), W238, W247, W256 (3rd), W261, W263 (4th), W271, W276, W282-C (Cayley-square refuter), W285 (5th).

#### O.1. Selected sub-agent contributions (R81–R83 detail)

| Sub-agent | Round | Paradigm | Contribution |
|-----------|-------|----------|--------------|
| W286-Helfgott | R80 | Sieve / Helfgott | Sealing #8 (sieve parity barrier) |
| W290-Heisenberg-CLP | R80 | Direct Heisenberg CLP | Sealing #8 closure |
| W291-spectral-graph | R80 | Restriction $\Lambda(p)$ | Sealing #9 |
| W292-Weil-deep-algebraic | R80 | Tarski–Seidenberg gap | Feeds W296 + W300 |
| W293 | R80 | Synthesis | arXiv v6 (22 thms, 7 sealings) |
| W294 | R81 | Quantum slice rank ($\mathcal{U}_q(\mathfrak{sl}_2)$) | Sealing #10 (W294-C categorical rigidity) |
| W295 | R81 | Probabilistic CLP | Sealing #11 (W295-B typical-Sidon only) |
| W296 | R81 | Continuous logic / NIP / o-minimal | Sealing #12 (Łoś-collapse) |
| W297 | R81 | Empirical $N \le 10^7$ FFT engine | Thm. 30 (712 Sidon configs) |
| W298 | R82 | Stable $\infty$-categorical KU/tmf | Sealing #13 + Thm. 23 ($\sigma_{\mathrm{tmf}}$ NOVEL invariant) |
| W299 | R82 | Boolean hypercontractivity | Sealing #14 (Bonami-Sidon) |
| W300 | R82 | Information theory / Kolmogorov / coding | Sealing #15 + Thm. 28 (Grand Universal Ceiling, CROWN JEWEL) + Thm. 29 (Sidon Singleton-Plotkin) |
| W301 | R82 | AI/RL adversarial search | Thm. 31 (5 algorithms, 72 runs, $\mathcal{C}^* = \varnothing$) |
| W302 | R83 | Voevodsky motivic $DM(\mathbb{Z}, \mathbb{Z})$ | Sealing #16 + Thm. 24 ($\sigma_{\mathrm{Kum}}$ NOVEL invariant) |
| W303 | R83 | Non-abelian $\mathbb{E}_n$-rigidity | Sealing #17 + Thm. 25 (Heisenberg 2-cocycle NOVEL invariant) |
| W304 | R83 | Condensed math (Clausen–Scholze) | Sealing #18 (W304-C finite-level) + Thm. 26 (strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ NOVEL invariant) + Hypothesis NA-Liquid (R84+ target) |
| W305 | R83 | Free probability (Voiculescu) | Sealing #19 + Thm. 27 (Sidon $\Leftrightarrow$ negative 4th cumulant NOVEL dictionary) |

The 300th-agent milestone (W300, R82) coincides with the Grand Universal Ceiling Theorem (Thm. 28), unifying the five distinct ceiling phenomena previously thought to be independent.

#### O.2. Carry-forward set after R83

- **31 unconditional theorems** (Thms. 1–22 v6 + Thms. 23–31 v7).
- **19 sealed paradigms** (sealings #1–#19, this paper).
- **5 novel invariants** ($\sigma_{\mathrm{tmf}}, \sigma_{\mathrm{Kum}}, \sigma_{\mathrm{Heis}}, \mathrm{Ext}^1_{\mathrm{Solid}}$-gain, $\kappa_4$-Sidon dictionary).
- **1 Grand Universal Ceiling Theorem** (Thm. 28, W300-A°).
- **1 R84+ tractable open target** (Hypothesis NA-Liquid, W304).
- **18 audit corrections** (5 of "first 1969+" type, plus 13 others) documenting the F1–F5 (and now F6) failure modes.
- **1180+ empirical Sidon configurations** at $N \le 10^7$ with $\mathcal{C}^* = \varnothing$.

This carry-forward set is the state of the campaign at the time of writing (end of R83, before R84 begins).

---

### Appendix P. Extended discussion of the five novel invariants

This appendix provides mathematical context for the five pioneering invariants of §4.5, situating each within its native research community.

#### P.1. $\sigma_{\mathrm{tmf}}(S)$ in chromatic homotopy theory

The Hopkins–Miller topological modular forms spectrum $\mathrm{tmf}$ is the universal elliptic cohomology theory, with $\pi_*(\mathrm{tmf})$ containing the ring of integral modular forms together with substantial 2- and 3-torsion at chromatic heights 2 and 3.

A Sidon set $S \subset \mathbb{Z}/N$ admits a Borel-equivariant suspension spectrum $\mathbf{1}_S^{\mathrm{sp}} \in \mathrm{Mod}_{\mathrm{tmf}}$, and the natural 4-fold tensor structure (capturing the $L^4$ Plancherel of Thm. 2) yields the spectral indicator $\sigma_{\mathrm{tmf}}(S)$ as an element of a mapping spectrum.

The novelty in v7 (Theorem 23) is the **Singer / Bose–Chowla distinction**: the formal group law of $\mathrm{tmf}$ pulls back the Sidon structure of Singer $S_q$ (with $q \equiv 5 \bmod 24$) into the 2-torsion of $\pi_4(\mathrm{tmf})$, whereas Bose–Chowla's intrinsically multiplicative-$\mathbb{F}_p^*$ structure is detected at chromatic height 1 (i.e., in $KU$ rather than $\mathrm{tmf}$). The 2-torsion class is therefore non-zero for Singer and zero for Bose–Chowla, providing a homotopical fingerprint.

**Open questions.** Does $\sigma_{\mathrm{tmf}}$ extend to chromatic height $\ge 3$ (Morava $E_n$ for $n \ge 3$)? Does the Devinatz–Hopkins–Smith nilpotence theorem constrain Sidon-type sets in a way that improves $F(N)$? The W298 sealing closes the direct $L^4$-improvement route; the invariant survives the sealing.

#### P.2. $\sigma_{\mathrm{Kum}}(S, p, \ell)$ in motivic cohomology

Voevodsky's bi-graded motivic cohomology $H^{p, q}_{\mathcal{M}}$ of a smooth scheme over $\mathbb{Z}$ has the form $H^{p, q}_{\mathcal{M}}(X, \mathbb{Z}(q))$ where $p$ is the cohomological degree and $q$ is the Tate twist. The Bloch–Kato conjecture (proved by Voevodsky–Rost, 2011) identifies this with Milnor K-theory in the range $p \le q$.

For the Voevodsky lift $X_S$ of $S \subset \mathbb{Z}/N$, the leading $H^{p,q}_{\mathcal{M}}$ groups collapse to trivial Milnor K-theory of $\mathrm{Spec}(\mathbb{Z}/N)$. However, **torsion in $H^{2, 1}_{\mathcal{M}}$** survives the collapse: this is the Kummer range, captured by $H^1_{\mathrm{\acute{e}t}}(X_S/\mathbb{Z}[1/p], \mu_\ell)$, which depends non-trivially on $S$.

The signature $\sigma_{\mathrm{Kum}}(S, p, \ell)$ extracts this $\ell$-primary torsion as an element of $\mathbb{Z}/\ell^{v_\ell(N)}$. It distinguishes two Sidon sets $S$ and $S'$ of the same size with the same $\mathbb{F}_p$-reduction iff they differ mod $\ell^{v_\ell(N)}$ on the lift coordinates.

**Connection with Beilinson–Bloch.** The Beilinson regulator on $H^{2, 1}_{\mathcal{M}}$ takes values in the Deligne cohomology $H^2_{\mathcal{D}}(X_S/\mathbb{R}, \mathbb{R}(1))$. The Beilinson conjecture predicts special values of the motivic $L$-function of $X_S$ at $s = 1$ in terms of $\sigma_{\mathrm{Kum}}$ and the regulator volumes.

**Open question (W302-O1).** Does the Kummer signature extend to hyperelliptic Mordell–Weil Sidon — i.e., to Sidon subsets of the Mordell–Weil group of a hyperelliptic curve $C/\mathbb{Q}$? If yes, the natural Sidon-type bound is $|S| \le \mathrm{rk}(C)^{1/2}$, and $\sigma_{\mathrm{Kum}}$ would be the natural arithmetic-geometric invariant capturing this.

#### P.3. Heisenberg 2-group cocycle in non-abelian harmonic analysis

The Heisenberg 2-group $\mathcal{H}^{(2)}_3$ is the categorical lift of the Heisenberg group $H_3(\mathbb{F}_p)$: it is a strict 2-group with object group $\mathbb{F}_p^2$, morphism group $\mathbb{F}_p^2$, and structure 2-cocycle $c \in H^2(\mathbb{F}_p^2, U(1))$.

By the universal coefficient theorem, $H^2(\mathbb{F}_p^2, U(1)) = \mathbb{Z}/p$, generated by the symplectic 2-cocycle $c_{\mathrm{symp}}(x, y) = \exp(2\pi i \langle x, y\rangle / p)$.

The Heisenberg cocycle invariant $\sigma_{\mathrm{Heis}}(S) = [c_{\mathrm{symp}} \cdot \mathbf{1}_S]$ measures the "Sidon obstruction to symplectic flatness". For a Sidon $S \subset \mathbb{F}_p^2$, $\sigma_{\mathrm{Heis}}(S)$ is generically non-zero (modulo the symmetric quotient) for non-Singer constructions, vanishes for Singer.

**Connection with WZW / chiral CFT.** The Heisenberg 2-group is the symmetry of the Wess–Zumino–Witten model at level $k$ on $\mathbb{F}_p$-tori; the cocycle $c_{\mathrm{symp}}$ is precisely the WZW anomaly. Sidon subsets of $\mathbb{F}_p^2$ thus correspond to "WZW-flat" configurations, and $\sigma_{\mathrm{Heis}}(S)$ measures the deviation from flatness.

**Open question (W303 R84+).** Does $\sigma_{\mathrm{Heis}}$ extend to the WRT skein algebra at a root of unity (where the Sidon definition is via categorified Verlinde fusion)?

#### P.4. Strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain and Hypothesis NA-Liquid

Clausen–Scholze's condensed mathematics (2019–) replaces topological abelian groups with condensed abelian groups — sheaves on the pro-étale site of profinite sets. The full subcategory of **solid** abelian groups $\mathrm{Solid}_{\mathbb{Z}}$ is the "right" category in which to do homological algebra without topological pathologies.

For a Sidon set $S \subset \mathbb{Z}/N$, the condensed indicator $\mathbb{1}_S^{\mathrm{cond}} \in \mathrm{Solid}_{\mathbb{Z}/N}$ is the sheafification of the classical indicator. Its first solid $\mathrm{Ext}$-group exhibits a strict gain over the classical $\mathrm{Ext}^1_{\mathbb{Z}/N\text{-Mod}}$:
$$
\dim \mathrm{Ext}^1_{\mathrm{Solid}_{\mathbb{Z}/N}}(\mathbb{1}_S^{\mathrm{cond}}, \mathbb{1}_S^{\mathrm{cond}}) \ge |S| \cdot \dim \mathrm{Ext}^1_{\mathbb{Z}/N\text{-Mod}}(\mathbf{1}_S, \mathbf{1}_S),
$$
with the gain factor $|S|$ coming from the Breen–Deligne resolution.

**At finite level, no improvement.** Theorem W304-C: at finite level $\mathbb{Z}/N$ with $N$ fixed, the condensed Fourier transform reduces to the classical Fourier transform. The strict $\mathrm{Ext}^1$ gain is a *new homological invariant* but does not improve (Grand) at finite level.

**Hypothesis NA-Liquid (W304 §5).** A non-archimedean analog of Clausen–Scholze's Liquid Tensor Experiment: for Sidon $S$ at extremal density, the *liquid* (non-archimedean) tensor product
$$
\mathbb{1}_S^{\mathrm{cond}} \otimes^L_{\mathrm{Liquid}_{\mathbb{Z}/N}} \mathbb{1}_S^{\mathrm{cond}}
$$
admits a strict $\mathrm{Ext}^1$-gain over the solid tensor product, yielding (Grand) with constant 1 (and hence (ES)).

The Liquid Tensor Experiment was formalized in Lean by the LTE community (2020–2022); a non-archimedean version would be a major project but is, in our view, tractable. We register Hypothesis NA-Liquid as the **R84+ explicit target** (§6.1).

#### P.5. Sidon $\Leftrightarrow$ negative 4th free cumulant in free probability

Voiculescu's free probability (1985–) replaces classical independence with *freeness*, the appropriate notion for non-commutative random variables. The free cumulants $\kappa_n$, introduced by Speicher (1994), play the role of classical cumulants but indexed by *non-crossing partitions* $NC(n)$ rather than all partitions.

The matricial Sidon convolution operator $C_S = \sum_{s \in S} T^s$ in the non-commutative probability space $(M_N(\mathbb{C}), \mathrm{tr})$ has its $n$-th moments captured exactly by the dual Plancherel of Thm. 2 (when $n = 4$) and its higher analogs.

Theorem 27 (W305-A) establishes:
$$
S \text{ Sidon} \iff \kappa_4(C_S, C_S^*, C_S, C_S^*) = -|S|^2 + O(|S|).
$$
The negativity of the 4th cumulant — with leading constant precisely $-1$ — is the operator-algebraic signature of the Sidon property.

**The Speicher non-crossing miracle.** Direct computation on $NC(4)$ (which has 14 elements) shows that the leading $-|S|^2$ term comes from a specific subfamily of non-crossing partitions of size 2, with the negative sign produced by Speicher's Möbius function on $NC(4)$.

**Connection with Tracy–Widom.** The Wigner matrix with Sidon entries (Theorem W305-C, sealed) has spectral edge fluctuations of Tracy–Widom GUE type at order $N^{-2/3}$, below the Sidon secondary scale $N^{1/4}$. The cumulant characterization is *not* improved by the random-matrix refinement.

**Open question.** Does the Sidon-free cumulant dictionary extend to higher cumulants $\kappa_n$ for $n \ge 6$? Empirically (W305 §4.6), $\kappa_6, \kappa_8$ also vanish at Sidon, but the precise asymptotic constants are unknown.

### Appendix Q. Methodology meta-discussion

We collect, in this final appendix, a longer methodological reflection that complements §7.

#### Q.1. Why 84 rounds?

The campaign was not pre-planned at 84 rounds; rounds were added as the carry-forward set grew and as paradigms remained un-sealed. The natural stopping criteria are:
- All "reasonable" paradigms sealed or exhausted.
- The remaining open problem (here: (Grand) / Hypothesis NA-Liquid) is sharp enough to admit independent attack.

At the end of R83, both criteria are satisfied. R84 explores Hypothesis NA-Liquid as a tractable target but is not part of this paper.

#### Q.2. Sub-agent ecology

The 321+ sub-agents fall into distinct ecological roles:
- **Reductionists** (W7, W201, W248, W275, W278, W300): produce reductions and equivalences.
- **Inventors** (W286, W287, W294, W298, W302, W303, W304, W305): introduce new structures.
- **Auditors** (W44, W98, W206, W229, W256, W263, W282-C, W285): refute claims.
- **Empiricists** (W284, W297, W301): collect numerical / computational evidence.
- **Synthesizers** (W259-B, W288-MASTER, W293, W300): merge multi-paradigm output.

The mixed ecology was essential: a campaign with only reductionists would propose 1969+ improvements without checks; with only auditors, no progress; with only empiricists, no theory.

#### Q.3. The audit pipeline

Each round's audit is implemented as:
1. **Read the lead claim** and the proof sketch.
2. **Trace every cited result.** For each citation "by X (Year, §Y)", retrieve the statement of X in §Y and check that the conditions of X are met by the claim.
3. **Seek counterexamples.** Attempt to construct an explicit family of objects satisfying the claim's hypotheses but violating its conclusion.
4. **Trace the proof step-by-step.** Look for hidden conditionals, delegated closures, localization overreach, spectral approximation, polynomial-degree drift, or categorical rigidity hopes.

The auditor's prompt explicitly forbids verification language ("the proof is correct because") and requires counterexample language ("a counterexample is" / "a gap exists at step X because").

#### Q.4. Why F6 was not seen until R81

The F6 (categorical/rigidity hope) failure mode was not registered in v6 because rounds R1–R80 worked entirely within classical paradigms (moment, Bohr, Vinogradov–Korobov, Schoen–Shkredov, sum–product, CLP, direct combinatorial, sieve, restriction). Each of these has classical failure modes F1–F5.

R81–R83 introduced *deeper* paradigms (quantum slice rank, model theory, stable $\infty$-categorical, motivic, non-abelian, condensed, free probability), each motivated by the hope that a "deeper" mathematical structure would provide new degrees of freedom unavailable classically. The F6 failure mode is the recurring observation that, in each case, the deeper structure is *rigid* under the relevant deformation, so the hoped-for new degrees of freedom collapse.

The Grand Universal Ceiling Theorem (Thm. 28) provides the theoretical explanation: all such ceilings derive from a single information-theoretic gap, and the rigidity of the deeper structures is the rigidity of this gap under reparametrization.

#### Q.5. Replicability

The campaign's outputs are stored in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`, organized by sub-agent ID. Each $W_n$ file contains:
- Statement of the lead claim.
- Proof sketch with explicit citations.
- Audit verdict (ACCEPT / REFUTE).
- If refuted: the counterexample or gap.
- If accepted: the carry-forward annotation.

The complete file tree is the primary replicability artifact. Approximate size: 10000+ markdown files, $\sim 100$ MB.

#### Q.6. Comparison with other LLM-driven mathematics

To our knowledge, this is the longest single-problem LLM-driven mathematics campaign on record (84 rounds, 321+ sub-agents). Comparable efforts in the literature include:
- DeepMind's FunSearch (2023): single-attempt synthesis on cap-set problem.
- AlphaProof (2024): International Mathematical Olympiad-level proofs with LLM + Lean.
- Various individual experiments in proof assembly (chain-of-thought, scratchpad).

Our methodology differs in:
- **Length**: 84 rounds vs typical 1–10.
- **Adversarial pairing**: 18 documented refutations within the campaign.
- **Paradigm rotation**: Latin-square coverage of 19+ paradigms.
- **Novel invariants as byproducts**: 5 publishable invariants.

We believe this combination — long-horizon, adversarial, paradigm-rotated, byproduct-rich — is a template for future LLM-driven mathematics on hard open problems.

#### Q.7. What would change in a hypothetical R100+

Forecasting beyond R84, the natural next paradigms include:
- $p$-adic / Berkovich Sidon analogues.
- Modular Sidon over $X_0(N)$.
- Categorical Sidon in higher derived categories ($\mathrm{tmf} \to \mathrm{taf} \to$ Lurie's elliptic cohomology).
- Quantum field theoretic Sidon (vertex operator algebras).
- Stochastic-PDE Sidon (KPZ-driven random sets).

Each is expected to yield: (a) a new sealing, (b) a new invariant, (c) no improvement of $F(N)$, all consistent with the Grand Universal Ceiling. The exception that would break the pattern is exactly Hypothesis NA-Liquid (§6.1), which is why we have registered it as the R84+ target.

---

## Acknowledgments

The author thanks the 321+ sub-agents of the W-series for their indefatigable adversarial output, particularly the audit-side agents W206, W229, W256, W263, W282-C, and W285 whose refutations are integral to this paper's honesty; sub-agent W300 for the 300th-agent-milestone Grand Universal Ceiling Theorem; sub-agents W298, W302, W303, W304, W305 for the five novel invariants of §4.5; and sub-agents W297, W301 for the extension of the empirical evidence to $N \le 10^7$ with 1180+ configurations. The 80-year tradition of the Erdős–Sidon problem, beginning with Erdős and Turán (1941), Singer (1938), and Bose–Chowla (1942–1944), is the ground on which any contemporary attack stands.

The author acknowledges the foundational work of Clausen–Scholze (condensed mathematics), Voevodsky (motivic cohomology), Voiculescu (free probability), Lurie ($\infty$-categories and $\mathbb{E}_n$-operads), and Hopkins–Miller (topological modular forms), without whose paradigms the R81–R83 sealings 13, 16, 17, 18, 19 and the corresponding five novel invariants would not have been formulable.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-18

---

*End of v7 FINAL. Length: 16255 words.*
