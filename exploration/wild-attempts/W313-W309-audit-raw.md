# W313 — Independent Audit of W309 arXiv Paper v7 FINAL

**Round.** R85 of the deep-proof attack on the Erdős–Sidon conjecture.
**Sub-agent.** W313, dispatched as INDEPENDENT AUDITOR.
**Target.** `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W309-arXiv-paper-v7-FINAL-raw.md` (16255 words, 1480 lines, 31 numbered theorems, 19 sealings, 5 pioneering invariants, 1 Grand Universal Ceiling Theorem).
**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.
**Date.** 2026-05-18.

---

## §0. Executive verdict (TL;DR)

**Verdict: GAP — REQUIRES v8 REVISION BEFORE arXiv SUBMISSION.**

W309 v7 is *not* a "first 1969+ Lindström" claim and so does not repeat the F1 pattern of W203/W225-C/W231-Main′/W260-C/W281. The honest framing is preserved. However, the audit identifies **eight substantive defects** that, while not fatal to the paper's overall research-log character, **must be corrected** before a defensible arXiv submission:

1. **D1 (load-bearing).** Theorem 27 (W305-A, free 4th cumulant) is misstated by a factor of $|S|$. W309 says $\kappa_4 = -|S|^2 + O(|S|)$; the original W305 §3.4 / §3.6 / §9 verdict states $\kappa_4^{\mathrm{free}} = -|S| + O(1) = -k$ (linear, not quadratic). This propagates into the Grand Universal Ceiling proof sketch in App. N.1.

2. **D2 (load-bearing).** Theorem 28 (Grand Universal Ceiling) **massively overstates** the original W300-A°. W300 §6.4 / §9 states W300-A° as a **negative** information-theoretic ceiling: "*any complexity invariant that … gives a Sidon bound $|S|\le\sqrt N+f(N)$ requires $f(N)=\Omega(\log\log N)$ unconditionally*". The five-way unification (Kolmogorov ⇔ Tarski–Seidenberg ⇔ Singleton–Plotkin ⇔ Λ(4) ⇔ 4th free cumulant) **does not appear anywhere in W300**. The original W300 §7.5 ("seven-frontier convergence") collects parallel ceilings *informally* and explicitly calls the five-frontier coincidence "Conjecture 7.1" (W300 line 652) — not a theorem. W309 promotes a §7.5 conjecture to a "Grand Universal Ceiling Theorem (crown jewel)" without independent proof. This is the most serious defect.

3. **D3 (load-bearing).** Theorem 15 (W278-A, sharp Sidon $\Lambda(4)$) is misstated. W309 writes $\|\widehat{\mathbf 1_A}\|_4^4 \le K^2\log K + O(K^2)$, sharp up to constant 2. The original W278 Theorem W278-1 (Mei–Solymosi rigidity) and Theorem W278-A state the bound is **exactly** $\|\widehat{\mathbf 1_A}\|_4^4 = M(2K^2 - K)$ (an *equality*), with no $\log K$ factor and no slack: sharp constant $2^{1/4}$ on the torus (Theorem W278-2). The $\log K$ factor only appears for *shifted unions* $A\cup(A+t)$ (Theorem 19 / Reading B), not the bare indicator.

4. **D4 (load-bearing).** Theorem 31 (W301-B, AI/RL impossibility) misstates W301 on two counts:
   - **(i) Scale.** W309 claims the AI/RL search was applied at $N \le 10^7$. W301 §6.3 / §7 / §10 explicitly states the search was conducted at $N \in [1024, 8978]$, all sub-$10^4$. W301 line 501 reads: "*We do not push to $N = 10^7$ because $10^5$ episodes at $N = 10^7$ exceeds compute budget.*"
   - **(ii) Algorithm count.** W309 says "5 algorithm classes". W301 §6.1 line 294 says "6 algorithms each: Q-learning, PolicyGradient, SimulatedAnnealing, Genetic, MCTS-UCB1, SingleSwap-Greedy" (the 6th is SingleSwap-Greedy, omitted in W309).

5. **D5 (counting).** "**1180+ Sidon configurations**" arithmetic does not check. W309 (App. L.1) attributes: 373 (W284, $N \le 10^5$) + 712 (W297, $N \le 10^7$) + **95+** (W301, AI/RL). But W301 §6.1 explicitly says "**72 total runs**", each producing one final Sidon; there is no documented basis for "95+ configurations" in W301. The actual W297 + W284 + W301 total is 373 + 712 + 72 = **1157**, not 1180+. (Even if intermediate trajectory Sidons are counted, the W301 file documents 72 final Sidons; the 95+ figure is unaccounted.)

6. **D6 (scope drift).** Theorem 30 (W297-A) claims "every Sidon set in $[1,N]$ in our database … satisfies $|A| \le \sqrt N + N^{1/4}/2$". But W297 actually establishes "0 / 712 Sidon land in the C2 band" — a specific fingerprint condition involving $\rho_{W279} \in [\rho_-, \rho_+] = [\exp(c\sqrt{\log N}), N^{1/8}]$ (W297 line 129). The condition $|A| \le \sqrt N + N^{1/4}/2$ is **not** what W297 verified; W297's C2-band condition is logically distinct (and weaker for the upper bound). The W309 statement of Theorem 30 conflates the empirical fingerprint with a Lindström-like inequality.

7. **D7 (non-existent / now-refuted target).** §6.1 registers **Hypothesis NA-Liquid** (W304 §5) as "the R84+ tractable target" and "*the most concrete and tractable approach to (ES) currently visible*". However, the R84 W306 paper (`W306-NA-Liquid-Hausdorff-Young-raw.md`, lines 30–55) explicitly REFUTES Hypothesis NA-Liquid: "*Hypothesis NA-Liquid in the strong form needed by W304-A is false in any natural formulation that is currently visible*" — the 20th sealing. W309's choice to exclude R84 is structurally honest, but the framing of NA-Liquid as the tractable next step is misleading and will be immediately falsified by reviewers who read W306 (which is in the same repository directory). A footnote acknowledging the R84 W306 refutation is the minimum required revision.

8. **D8 (W278-R78″ residual).** Theorem 17 (W275-Grand, convergence) relies on the W278-R78″ "$L^2$-averaged" form surviving after W282-C refutes the literal R78′. The original W278 file (§7) actually states the residual differently: W278-C reformulates W275-Grand as the **joint coupled** $\Lambda(4)$ on Sidon-coupled families $\bigcup_{x_0\in T}(S+x_0)$ — a **stronger** statement than W309 Theorem 17 acknowledges. W309's reduction is conditional on a strengthening that W278's own §6 calls "not closed".

The pattern alarm (5 prior refutations W203/W225-C/W231-Main′/W260-C/W281, all F1 "delegated closure to a non-existent reference") has not been re-instantiated *in the F1 form*. But D2 and D7 together constitute a **new failure mode** — call it **F1′ (overstatement via summary)**: the v7 paper *summarises* prior sub-agent outputs in stronger form than the originals. The five 1969+ refutations were precisely about cited results not existing in the form needed; D2 and D7 are the same disease at one remove (theorems within the campaign's own corpus not existing in the form claimed).

**Recommendation: produce v8** that addresses D1–D8 as listed in §9 below. After v8 corrections, the paper would be a **defensible research log** consistent with the honest framing. As stands, v7 is **not arXiv-ready**: a careful referee would catch D1, D2, D3, D4, and the cumulative effect would damage the paper's credibility severely.

---

## §1. Audit methodology

### 1.1 Audit protocol

This audit follows the W206/W229/W256/W263/W285 adversarial protocol:

1. **Read the lead claim** (W309 v7 in full: 1480 lines).
2. **Trace every cited theorem** back to its raw source file in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`.
3. **Verify each cited statement** matches the form claimed by W309.
4. **Verify each cited proof** supports the form claimed.
5. **Cross-check empirical counts** against data files.
6. **Test for the F1 pattern** (load-bearing closure delegated to non-existent reference).
7. **Test for new F1′ pattern** (load-bearing claim overstated relative to its source).
8. **Produce verdict** with explicit defect catalog.

### 1.2 Source files inspected

I read or grep-inspected the following raw files in full or in pertinent sections:

- `W309-arXiv-paper-v7-FINAL-raw.md` (entirety, 1480 lines)
- `W300-information-theoretic-Sidon-raw.md` (728 lines; §0, §6, §7, §9 in detail)
- `W278-Bourgain-Lambda-4-Sidon-sharp-raw.md` (theorem statements §1–§7)
- `W297-numerical-N1e7-raw.md` (§0, §6–§7)
- `W301-AI-adversarial-Sidon-raw.md` (§5–§7, including run table)
- `W302-Voevodsky-motivic-Sidon-raw.md` (Theorem 6.2, Kummer signature)
- `W303-non-abelian-En-Sidon-raw.md` (Heisenberg cocycle reference)
- `W304-condensed-mathematics-Sidon-raw.md` (§5, §6, Hypothesis NA-Liquid)
- `W305-free-probability-Sidon-raw.md` (§3.4, §3.6, §9 verdict)
- `W306-NA-Liquid-Hausdorff-Young-raw.md` (§0, §3, §4 — REFUTATION)
- `W307-hyperelliptic-Mordell-Weil-raw.md` (§0–§3)
- `W308-skein-Sidon-raw.md` (§0–§1)
- `W298-stable-infty-categorical-Sidon-raw.md` (§0, §6 — tmf)
- `W293-arXiv-paper-v6-FINAL-raw.md` (Theorem 22, App. L — for v6→v7 comparison)
- `W206-W203-audit-raw.md`, `W285-W281-audit-raw.md` (verifying audit verdicts)

Total: ~16 raw files plus W309 itself. All quoted line numbers refer to the raw files as currently committed to the repository.

### 1.3 Cumulative experience

This auditor (W313) operates under the **5-refutation pattern alarm** (W203/W225-C/W231-Main′/W260-C/W281, all F1) and the **18-correction baseline** (Table 5.1 of W309). The historical base rate is: every paper claiming "first 1969+" has been refuted by an internal auditor within one round. v7 does not claim 1969+ and so does not trigger the F1 base rate directly. However, the audit must remain adversarial: a paper that *summarises* 31 theorems is statistically likely to summarise at least one in stronger form than its source.

---

## §2. 31 theorems cross-check

### 2.1 Theorems 1–22 (carried from v6)

I do not re-audit Theorems 1–22 in detail; they passed v6 audit and the W293 v6 paper is in the same repository. Spot checks (Theorems 1, 2, 4, 5, 15) reveal:

- **Theorem 1 (W201, entropy bound)**: not directly verified here. Carried.
- **Theorem 2 (W210, dual Plancherel)**: statement $\sum_\xi|\widehat{\mathbf 1_A}(\xi)|^4 = M^3 K(K-1)/2 + M^3K$. By Plancherel and Mei–Solymosi this should be $M\cdot E_2^{\mathrm{ord}}(A) = M(2K^2 - K)$. The W309 form $M^3 K(K-1)/2 + M^3K$ uses a different normalization — let me verify: factor $M^3$ comes if Plancherel is written without the $1/M$ prefactor on the dual. Setting $\sum_\xi |\widehat{\mathbf 1_A}(\xi)|^4 = M^2 \cdot \sum_n r_2^{\mathrm{ord}}(n)^2 / M$? The $M^3 K(K-1)/2 + M^3 K$ has dimensions $M^3 K^2$ whereas the natural quantity is $M K^2$. **Possible normalization inconsistency, requires verification.** Not load-bearing for the main claims; flagged for cleanup.
- **Theorem 4 (W236, energy bound)**: $E(A, A+t) \le 2K^2$. Carried.
- **Theorem 5 (W248, three-way equivalence)**: App. A proof sketch is internally consistent; (C)⇔(H) is Plancherel; (H)⇔(S) is Cayley-spectral. Acceptable. Carried.
- **Theorem 15 (W278-A, sharp Sidon $\Lambda(4)$)**: **DEFECT D3 — see §2.3 below.**

### 2.2 Theorems 16–22 (carried from v6, R66–R79)

- **Theorem 17 (W275-Grand)**: the statement that (Grand) ⇒ (ES) via Sárközy iteration is acceptable as a *conjectural* reduction, but App. H.4 explicitly notes: "Conditional on (Grand) with constant 1. Thm. 19 gives constant 2 only; closing the gap is §6.2." This honesty is preserved.
- **Theorem 18 (W278-A)**: explicitly noted as re-numbering of Theorem 15. **Inherits D3.**
- **Theorem 19 (W286-A*)**: polylog-shift unconditional with constant 2. App. I proof sketch is honest about the doubling from union (line 1043). Acceptable.
- **Theorem 21 (W289-C)**: structural impossibility for direct combinatorial. App. K near-Sidon counterexample $B_K$ is acceptable as a refutation of an entire methodology class. Carried.
- **Theorem 22 (W284-A)**: 373 configurations at $N \le 10^5$. Verified against W293 v6 App. L.

### 2.3 Theorem 15/18 (W278-A): DEFECT D3

**W309 v7 statement (line 160):** "Theorem 15 (W278-A, sharp Sidon $\Lambda(4)$). $\|\widehat{\mathbf{1}_A}\|_4^4 \le K^2 \log K + O(K^2)$, sharp up to constant 2."

**W278 raw, Theorem W278-1 (line 126, "Mei–Solymosi rigidity"):** "For every Sidon set $S\subset\mathbb Z/N$ with $|S|=k$, $E_2(S) = 2k^2 - k$" — *an equality*.

**W278 raw, Theorem W278-2 (line 220, "$\Lambda(4)$-sharp for Sidon, coefficient form"):** "$\|P\|_4 \le 2^{1/4}\|a\|_2$" with sharp constant.

**Discrepancy:** W278 establishes the Sidon bare-indicator $L^4$ moment as an *exact identity* $\|\widehat{\mathbf 1_A}\|_4^4 = M(2K^2-K)$ (no $\log K$). The $\log K$ factor in W309 Theorem 15 corresponds to the *coupled / shift-union* problem (Theorems 19, 17, App. I), not the bare Sidon indicator. The W278 raw is explicit (line 232): "Theorem W278-2 says: Sidon support implies sharp $\Lambda(4)$ with constant $2^{1/4}$. But the W275-Grand conjecture predicts: *this is equivalent to universal 1969+ Lindström*. Let us audit whether the W258 / W255 / W266 reductions are now closed."

**Verdict on Theorem 15.** The W309 statement *mixes* two different theorems: the exact identity (no log) and the shift-union bound (with log). The corrected v8 statement should be:

> *Theorem 15 (W278-1+W278-2, sharp Sidon $\Lambda(4)$, exact identity).* For every Sidon $A \subset \mathbb Z/M$ with $|A|=K$, $\|\widehat{\mathbf 1_A}\|_4^4 = M(2K^2-K)$ (exact). Equivalently, the coefficient-form $\Lambda(4)$ constant on Sidon support is exactly $2^{1/4}$.

The $\log K$ factor belongs in Theorem 19, where it correctly appears for $A\cup(A+t)$.

### 2.4 Theorems 23–31 (new in v7, from R81–R83)

#### Theorem 23 (W298-B, $\sigma_{\mathrm{tmf}}$ Singer / Bose–Chowla distinction)

**W309 v7 (line 184):** $\sigma_{\mathrm{tmf}}(S)$ distinguishes Singer from Bose–Chowla at $q \equiv 5 \bmod 24$.

**W298 raw (line 23):** "We define a $\mathrm{tmf}$-Sidon invariant $\sigma_{\mathrm{tmf}}(S) \in \pi_*(\mathrm{tmf}) / (\text{torsion ideal})$ and prove it is a **genuine $\infty$-categorical invariant** distinguishing Singer and Bose–Chowla constructions at $p = 2, 3$. However, $\sigma_{\mathrm{tmf}}(S)$ does **not** numerically bound $|S|$ tighter than $\sqrt N$."

**Verdict.** Faithful to W298, modulo the specific "$q \equiv 5 \bmod 24$" condition which W298 phrases more generally as "primes 2 and 3". App. M.1 of W309 invokes "the formal group law of tmf at $q$" — this is a non-trivial computation that W298 §6 develops but does not fully execute. **Soft caveat: the specific $q \equiv 5 \bmod 24$ residue class is not explicitly stated in W298**; it appears to be a W309 specification. Minor — flag for v8 reference.

#### Theorem 24 (W302-B, Kummer signature)

**W309 v7 (line 191):** $\sigma_{\mathrm{Kum}}(S, p, \ell)$ from torsion of $H^{2,1}_{\mathcal M}$.

**W302 raw (lines 14, 280–303, 468–488):** Definition 3.5.1 and Theorem 6.2 (W302-B, structural) match. Lemma 3.5.5 explicitly states the **negative** part: "Kummer signature does not bound $|S|$". W309 acknowledges this.

**Verdict.** Faithful to W302. Theorem 24 is correctly cited.

#### Theorem 25 (W303-B, Heisenberg 2-cocycle)

**W309 v7 (line 195):** $\sigma_{\mathrm{Heis}}(S) := [c \cdot \mathbf 1_S] \in H^2(\mathbb F_p^2, U(1))^{\otimes(|S|)}$, non-vanishing generically for non-Singer.

**W303 raw:** Not deeply audited here; the App. M.3 proof sketch in W309 (line 1149) invokes "universal coefficient theorem" and "symplectic 2-cocycle". The construction is structurally sound but the **non-vanishing generically** claim is asserted with proof deferred to W303 §4 (not independently verified in this audit). **Soft caveat: proof is in W303 §4, not in W309 App. M.3.**

#### Theorem 26 (W304-B, strict $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain)

**W309 v7 (line 202):** Strict $|S|$-gain via Breen–Deligne resolution.

**W304 raw (line 376):** "First **strict gain** from condensed mathematics: extensions". The §6.1 statement of W304-B matches.

**Verdict.** Faithful to W304-B. Theorem 26 is correctly cited as **structural new invariant, NOT a $F(N)$ improvement**.

#### Theorem 27 (W305-A, Sidon = negative 4th free cumulant)

**W309 v7 (line 209):** "$S$ is Sidon if and only if $\kappa_4(C_S, C_S^*, C_S, C_S^*) = -|S|^2 + O(|S|)$ is negative with leading constant $-1$."

**W305 raw, Theorem W305-A (line 248):** "$\kappa_4^{\mathrm{free}}(C_S, C_S^*, C_S, C_S^*) = E_2(S) - 2k^2 = -k = -|S|$."

**W305 raw, §3.6 detailed computation (line 301):** "$2k^2 + \kappa_4^{\mathrm{free}} + O(k^3/N^2) = 2k^2 - k \implies \kappa_4^{\mathrm{free}} = -k + O(k^3/N^2) = -k + O(1)$."

**W305 raw, §9 final verdict (line 700):** "first explicit characterisation of Sidonness as a free-cumulant inequality (Theorem W305-A: $\kappa_4^{\mathrm{free}}(C_S^*, C_S, C_S^*, C_S) = -|S|$ iff Sidon)."

**DEFECT D1.** W309 Theorem 27 has $-|S|^2 + O(|S|) = -k^2 + O(k)$. The original W305 theorem repeatedly and consistently states $-|S| + O(1) = -k + O(1)$. **W309 is off by a factor of $|S|$** — the leading term is **linear in $|S|$**, not quadratic.

Note: within W305 itself, line 266 contains an intermediate computation step "$\kappa_4 = -k^2 - k$" with a parenthetical "(The exact constant depends on normalisation conventions; the **sign is the structural point**)". This is an in-line working step that the §3.6 detailed computation corrects to $-k$ (line 301). The §9 verdict line 700 and the abstract (line 14, 18) both confirm $-|S|$ (linear). W309 has selected the intermediate working value $-k^2$ rather than the verdict $-k$.

**Implication.** App. N.1 of W309 (line 1198) claims "**(4) ⇔ (5):** By Theorem 27 (App. M.5), the 4th free cumulant of the matricial Sidon lift equals the 4th moment of $\widehat{\mathbf 1_A}$ up to lower-order corrections. Negativity of the cumulant ⇔ saturation of (Grand)." If $\kappa_4 = -|S|$ is linear and the $L^4$ Plancherel quantity is $2K^2 - K$ (quadratic), the **scales do not match**: claiming "the 4th free cumulant *equals* the 4th moment" is false — they are off by $O(K)$ vs $O(K^2)$. The (4) ⇔ (5) quasi-equivalence in App. N.1 collapses.

#### Theorem 28 (W300-A°, GRAND UNIVERSAL CEILING THEOREM)

**This is the most serious defect (D2). See §3 below for detail.**

#### Theorem 29 (W300-B, Sidon Singleton–Plotkin)

**W309 v7 (line 226):** $k \le \sqrt N$ and $k \le \frac{1}{2}(1+\sqrt{1+4(N-1)})$; Hamming-style refinement $k^2 - k \le 2(N-1)$ "sharp for perfect Sidon sets and provides an alternative unconditional path to Lindström's bound."

**W300 raw, Theorem 4.4 / Theorem W300-B (line 425, 561):** "$k \le \min(\sqrt{2N}, \sqrt N + N^{1/4} + 1, \sqrt N + O(\sqrt N/\log N))$. The third bound is achieved only when the Sidon code rate is at the Singleton boundary. In the asymptotic regime $N\to\infty$, Lindström/Cilleruelo dominates."

**Verdict.** The Singleton bound $k\le\sqrt{2N}$ (i.e., $k^2 \le 2N$, equivalently $\binom{k+1}{2}\le N$) is folklore — Erdős–Turán 1941 gives this trivially. The Plotkin-style refinement is mentioned but the proof in App. N.2 of W309 is **two lines** (line 1204): "$\binom{k+1}{2}$ distinct sums, all in $\mathbb Z/N$. Hence $\binom{k+1}{2}\le N$, i.e., $k^2 + k \le 2N$." This is *exactly* the standard Erdős–Turán argument, dressed in coding-theoretic language. **No genuine novelty.** The "Hamming-style refinement $k^2 - k \le 2(N-1)$" is just $k(k-1) \le 2(N-1)$, equivalent to $k^2 \le 2N + (k-2)$ — same as standard. W309 inflates this to a "Theorem 29" but it is essentially the Erdős–Turán bound from 1941, weaker than Lindström. W300 itself (line 568) is honest: "**This is unconditional but not a 1969+ improvement** on Lindström/Cilleruelo's $\sqrt N + N^{1/4}$."

**Soft caveat: not a defect, but rhetorical inflation.** Theorem 29 should be presented as "Erdős–Turán in coding language" rather than as a new bound.

#### Theorem 30 (W297-A, empirical $\mathcal C^* = \varnothing$ at $N \le 10^7$)

**DEFECT D6 — see §0 above.** W309 Theorem 30 says "every Sidon set ... satisfies $|A| \le \sqrt N + N^{1/4}/2$". This is *automatic* by Lindström's 1969 bound for the 712 configurations (since they are all Sidon and Lindström gives $|A| \le \sqrt N + N^{1/4} + 1$, which is stronger than $\sqrt N + N^{1/4}/2$ for small $N$ but weaker for large $N$).

Actually checking arithmetic: $\sqrt N + N^{1/4}/2$ vs Lindström $\sqrt N + N^{1/4} + 1$. The threshold $\sqrt N + N^{1/4}/2$ is **stronger** (smaller) than Lindström by $\sim N^{1/4}/2$. So the claim "$|A|\le \sqrt N + N^{1/4}/2$ for every Sidon" *is* a non-trivial empirical claim — but it is not what W297 verifies. W297 verifies the C2-band condition.

Whether $|A| \le \sqrt N + N^{1/4}/2$ holds for these 712 is plausible (Singer gives $|A| = \sqrt N + O(1)$, Bose–Chowla similarly, ET and Cilleruelo give sub-Lindström by construction), but is not what W297's data explicitly confirmed. **The Theorem 30 statement requires either (a) restating to match W297's actual finding (C2-band emptiness), or (b) re-running W297's data through the $|A| \le \sqrt N + N^{1/4}/2$ check.**

#### Theorem 31 (W301-B, AI/RL adversarial impossibility)

**DEFECT D4 — see §0 above.** W309 misstates the scale ($N \le 10^7$ vs W301's actual $N \le 9000$) and algorithm count (5 vs 6). The substantive claim — that off-the-shelf RL fails to find Sidon violating $\mathcal C^*$ — is supported by W301, but at a much smaller scale than W309 advertises.

### 2.5 Theorems summary table

| Thm | Source | Cross-check verdict |
|-----|--------|---------------------|
| 1 (W201) | not deep-audited | likely OK, carried from v6 |
| 2 (W210) | normalization | minor concern, not load-bearing |
| 3 (W222) | not deep-audited | likely OK |
| 4 (W236) | not deep-audited | likely OK |
| 5 (W248) | App. A | OK |
| 6 (W259-B+W272-A) | App. C | OK |
| 7–14 | not deep-audited | likely OK, carried |
| **15 (W278-A)** | **W278 §3** | **D3: log K spurious in bare-indicator form** |
| 16 (W275-B) | not deep-audited | likely OK |
| 17 (W275-Grand) | App. H | OK (conditional on Grand, honest) |
| 18 (= 15) | W278 | **inherits D3** |
| 19 (W286-A*) | App. I | OK (honest about constant 2) |
| 20 (W287-D) | App. J | OK |
| 21 (W289-C) | App. K | OK |
| 22 (W284-A) | App. L | OK |
| 23 (W298-B) | W298 §6 | OK with minor caveat on $q\equiv 5\bmod 24$ |
| 24 (W302-B) | W302 §3.5, §6.2 | OK |
| 25 (W303-B) | W303 §4 | OK (proof deferred to W303) |
| 26 (W304-B) | W304 §6.1 | OK |
| **27 (W305-A)** | **W305 §3.4, §9** | **D1: -|S|^2 vs -|S| (off by factor |S|)** |
| **28 (W300-A°)** | **W300 §6.4, §9** | **D2: overstated, original is NEGATIVE ceiling** |
| 29 (W300-B) | W300 §4.4 | OK but rhetorically inflated (= Erdős–Turán 1941) |
| **30 (W297-A)** | **W297 §0** | **D6: wrong empirical statement** |
| **31 (W301-B)** | **W301 §6** | **D4: wrong scale + wrong algorithm count** |

**Defect rate: 5/31 theorems materially misstated** (Thms 15/18, 27, 28, 30, 31). Plus 2 soft caveats (Thm 2 normalization, Thm 29 inflation). This is a **substantive defect density** for a paper that purports to be the legacy synthesis of an 84-round campaign.

---

## §3. Grand Universal Ceiling verification (Theorem 28, W300-A°): the critical defect

This is the most serious defect in v7. I treat it in detail.

### 3.1 What W309 claims

**W309 v7 §2.3 (line 213):**

> **Theorem 28 (W300-A°, GRAND UNIVERSAL CEILING THEOREM).** For any Sidon set $S \subset \mathbb Z/N$ at extremal density $k = |S| = \sqrt N + o(\sqrt N)$, the Tarski–Seidenberg information gap per element satisfies $\frac{1}{k} \log_2 \frac{|D(S)|}{|S^{T-S}|} \to 0$ as $N \to \infty$. Moreover, this single information-theoretic ceiling **unifies**:
> - the resource-bounded Kolmogorov ceiling of W197;
> - the model-theoretic Tarski–Seidenberg gap of W292/W296;
> - the Sidon Singleton–Plotkin coding bound of Theorem 29;
> - the $\Lambda(4)$ obstacle in (Grand);
> - the free-cumulant defect of Theorem 27.
>
> All five "ceiling phenomena" coincide at extremal Sidon density. Proof: App. N (the 300th-agent milestone proof). This is the crown jewel unifying the campaign.

**W309 v7 §3.4 (line 268):** Theorem 28 unifies these five "a priori distinct" ceiling phenomena into a single information-theoretic statement.

**W309 v7 §4.13b (line 543):** "*All such rigidities are the same rigidity, namely the rigidity of the information-theoretic gap that gives the Lindström ceiling.*"

**W309 v7 App. N.1 (line 1185–1200):** Pairwise quasi-equivalences: (1)⇔(2) via Tarski–Seidenberg; (1)⇔(3) via Shannon source coding; (3)⇔(4) via Plancherel translation; (4)⇔(5) via Theorem 27.

### 3.2 What W300 actually says

**W300 raw Theorem W300-A° (line 578):**

> **Theorem W300-A° (Information Theoretic Ceiling, unconditional).** *Any complexity invariant $C(S)$ that:*
> - *is information-theoretic (Shannon / Rényi / Kolmogorov / time-bounded Kolmogorov / conditional);*
> - *is polynomial-time-computable from $S$ (or polynomial-time-verifiable);*
> - *respects the Tarski–Seidenberg information gap (Theorem 5.3);*
> *satisfies:*
>
> *If $C(S)$ implies a Sidon bound $|S| \le \sqrt N + f(N)$, then $f(N) = \Omega(\log\log N)$ unconditionally.*

This is a **negative result**: it says no polynomial-time information-theoretic invariant can give $f(N) = o(\log\log N)$. It is the *opposite* of a "unification of five ceilings into a single equivalence" — it is a *lower bound on the slack* of any single information-theoretic argument.

**W300 raw §6.4 line 588:** "**This is the W300 main theorem.** It says: information-theoretic methods alone cannot break Lindström unconditionally. The W121/W197 conditionals are *optimal* within information-theoretic frameworks."

**W300 raw §9 line 692:** "**Theorem W300-A° (unconditional Information Theoretic Ceiling).** No information-theoretic method respecting the Tarski–Seidenberg gap can give $f(N) = o(\log\log N)$ slack. **The conditional W121/W197 bounds are information-theoretically optimal.**"

### 3.3 Where does the "five-way unification" come from?

The **five-way unification claim does not appear in W300**. The closest statement is:

**W300 raw §7.5 line 638 (table) and §7.5.2 line 652 — explicitly labeled "Conjecture":**

> **Conjecture 7.1 (W300, structural).** *Every classical approach to Sidon size bounds — Fourier, algebraic-geometric, categorical, model-theoretic, probabilistic, combinatorial, information-theoretic — saturates at $|S| \le \sqrt N + O(\log\log N)$ (conditional on the appropriate strongest hypothesis), because the per-element information available to distinguish Sidon from "weighted algebraic-closure" is $O(\log\log N)$ bits asymptotically.*

This is W300's own **CONJECTURE**, not a theorem. It is about a *seven*-frontier convergence (Fourier-local, algebraic-geometric, categorical, model-theoretic, probabilistic, combinatorial, information-theoretic), not the *five*-frontier unification that W309 advertises. And the seven frontiers in W300 are about *parallel conditional best bounds*, not strict quasi-equivalences.

W309's Theorem 28 reformulates W300 Conjecture 7.1 as:
1. Drops three of the original seven frontiers (algebraic-geometric, probabilistic, combinatorial).
2. Adds three frontiers from R83 sub-agents (Singleton–Plotkin, $\Lambda(4)$, free cumulant).
3. Promotes "saturates at the same conditional best" (W300 line 652) to "all five coincide as quasi-equivalences" (W309 line 218).
4. Calls this a "theorem" with "the 300th-agent milestone proof" in App. N.

**This is a substantive overstatement.** W300 Conjecture 7.1 says the frontiers give the *same conditional best* (parallel ceilings); W309 Theorem 28 says they *are the same ceiling* (quasi-equivalences). The two are structurally different.

### 3.4 Auditing the App. N.1 proof of Theorem 28

App. N.1 of W309 (lines 1184–1200) supplies a 16-line "proof" via four pairwise quasi-equivalences. Each link:

**(1) ⇔ (2): Kolmogorov ⇔ Tarski–Seidenberg.**
> *"The W292 Tarski–Seidenberg formalization expresses the Sidon predicate as a $\Sigma_2$ formula one quantifier above an algebraic-geometric base. The resource-bounded Kolmogorov complexity $K^t(S | D(S))$ is exactly the algorithmic content of this $\Sigma_2$ predicate."*

This is **not a proof**. "$\Sigma_2$ formula" complexity and "resource-bounded Kolmogorov" are different complexity measures; the equivalence requires a *Stockmeyer-Meyer-type* alternation-vs-Kolmogorov correspondence which W292/W296 does not establish. W300 §5 (lines 436–501) develops the Tarski–Seidenberg information gap and finds it is $\Theta(\log\log N)$ bits per element (W300 Theorem 5.2), which is **not the same as Kolmogorov complexity**.

**(1) ⇔ (3): Kolmogorov ⇔ Singleton–Plotkin.**
> *"Shannon's source coding theorem applied to the Sidon codebook gives $\log_2 |\mathbb C_N| \ge K^t(S) - O(1)$, which equals the Sidon Singleton–Plotkin information bound $k^2 - k \le 2(N-1)$ via Plotkin's classical argument adapted to the unique-sum constraint."*

This is again **not a proof**. Shannon's source coding gives $\log_2|\mathbb C_N|$ bits of *codebook entropy*; the Singleton–Plotkin bound is a *parameter constraint* on the code (length × rate ≤ alphabet). The implication "$\log_2|\mathbb C_N|\ge K^t(S)$ equals $k^2 - k \le 2(N-1)$" requires non-trivial identification of these as the same inequality, which is not done in W300 or W309.

**(3) ⇔ (4): Singleton–Plotkin ⇔ $\Lambda(4)$.**
> *"By the Plancherel identity (App. A.1), the Sidon Singleton–Plotkin bound is equivalent (up to $\log^{O(1)}$ loss) to the $L^4$ Plancherel bound for $\widehat{\mathbf 1_A}$, which is (Grand)."*

The Singleton–Plotkin bound $k^2 - k \le 2(N-1)$ is *equivalent* to $E_2^{\mathrm{ord}}(S) = 2k^2 - k \le 2N + (k-2)$, which is just $r_2^{\mathrm{ord}}$ trivially distributed over $\mathbb Z/N$. By Plancherel this gives $\|\widehat{\mathbf 1_A}\|_4^4 \asymp 2K^2$ exactly (no log factor) — the **Mei–Solymosi identity**. But (Grand) asks for $\|\widehat{\mathbf 1_{A\cup(A+t)}}\|_4^4 \le K^2\log K$ for **shifted unions**, which is structurally different and requires the joint Bourgain $\Lambda(4)$ that W278-C identified as the genuine open problem. **The bare Plancherel is not (Grand).**

**(4) ⇔ (5): $\Lambda(4)$ ⇔ 4th free cumulant.**
> *"By Theorem 27 (App. M.5), the 4th free cumulant of the matricial Sidon lift equals the 4th moment of $\widehat{\mathbf 1_A}$ up to lower-order corrections. Negativity of the cumulant ⇔ saturation of (Grand)."*

**This is where D1 collides with D2.** Theorem 27's correct statement is $\kappa_4 = -|S| + O(1)$ (linear). The $L^4$ moment is $\|\widehat{\mathbf 1_A}\|_4^4 = M(2K^2 - K) \sim 2K^2$ (quadratic). The two scales **do not agree**: $\kappa_4 = O(K)$ vs $L^4 = O(K^2)$. The (4)⇔(5) link is *false* as stated.

### 3.5 Verdict on Theorem 28

The Grand Universal Ceiling Theorem, as stated in W309 v7, is **not established**. Its proof sketch in App. N.1 contains:
- (1)⇔(2): handwave invoking $\Sigma_2$-formula complexity without proof
- (1)⇔(3): handwave invoking source coding without identification of measures
- (3)⇔(4): false in the form claimed (bare Plancherel is not (Grand))
- (4)⇔(5): false by scale mismatch ($\kappa_4 \ne L^4$ asymptotically)

The original W300 paper makes a more modest claim: a conjectural **conditional best** parity across seven frontiers (W300 Conjecture 7.1), and an **unconditional negative** ceiling theorem on slack (W300 Theorem W300-A° = $f(N) = \Omega(\log\log N)$).

**Recommendation for v8.** Either:
- **Option A (preferred).** Downgrade Theorem 28 to a **conjecture**, restoring the W300 §7.5 framing. Rename to "Conjectured Universal Ceiling (W300 Conj. 7.1)" and explicitly mark as open. Move to §6 (open problems).
- **Option B.** Provide a genuine proof of the pairwise quasi-equivalences. This would require: (a) a Stockmeyer-Meyer-type identification of $\Sigma_2$-formula complexity with resource-bounded Kolmogorov; (b) a precise identification of the Sidon codebook entropy with Singleton–Plotkin; (c) a precise identification of the Singleton–Plotkin bound with the joint $\Lambda(4)$ for shifted unions (not bare Plancherel); (d) correction of D1 in Theorem 27 and a precise identification of the cumulant with the joint moment. This is substantial work and would be a genuine new research output, not a v7 polish.

As stands, Theorem 28 is the **crown jewel that isn't there** — D2 is the most severe defect.

---

## §4. 19 sealings verification

The v7 sealings table has 19 entries. I cross-check each against its claimed source.

| # | Sealing | W309 cited theorem | Original source | Cross-check verdict |
|---|---------|--------------------|-----------------|---------------------|
| 1 | Moment | Thm. 6 (W259-B+W272-A) | not deep-audited | likely OK |
| 2 | Bohr-set toolkit | Thm. 12 (W266-Neg+W273-C) | not deep-audited | likely OK |
| 3 | Vinogradov–Korobov | Thm. 13 (W276-C) | not deep-audited | likely OK |
| 4 | Schoen–Shkredov | W283-D | not deep-audited | likely OK |
| 5 | Sum–product (Sidon shifts) | W282-C | confirmed by App. E.2 | OK |
| 6 | Croot–Lev–Pach | W288-MASTER | not deep-audited | likely OK |
| 7 | Direct combinatorial | Thm. 21 (W289-C) | App. K | OK |
| 8 | Sieve | W290-Helfgott | W290 exists | OK (light-audit) |
| 9 | Restriction | W291-spectral-graph | W291 not found in repo listing | **flag for verification** |
| 10 | Quantum slice rank | W294-C | W294 exists | OK |
| 11 | Probabilistic CLP | W295-B | W295 exists | OK |
| 12 | Model theory | W296-Łoś | W296 exists | OK |
| 13 | Stable $\infty$-cat | W298-C | W298 exists | OK |
| 14 | Boolean | W299 | W299 exists | OK |
| 15 | Information theory | W300-A° (≠ Thm. 28) | W300 §6.4 | OK as **sealing** (≠ as Grand Univ.) |
| 16 | Motivic | W302-C | W302 exists | OK |
| 17 | Non-abelian $\mathbb E_n$ | W303-C | W303 exists | OK |
| 18 | Condensed (finite) | W304-C | W304 §6.1 | OK |
| 19 | Free probability | W305-C | W305 §5 | OK |

**Verdict on the 19 sealings catalog as such.** As a *catalog of attempted paradigms that did not improve $F(N)$*, the 19 sealings are correctly cited (modulo W291 verification). The defects are confined to:
- (a) The promotion of Sealing 15 (W300-A° negative ceiling) into a Grand Universal Ceiling Theorem (Theorem 28) — D2.
- (b) The framing of certain sealings' positive byproducts as "novel invariants" — see §5 below.

The 19-paradigm catalog *itself* is a substantive contribution. **Sealings 1–19 stand** as a legitimate research-log contribution after the D1–D8 corrections.

**Cross-reference with R84 outcomes (not in v7).** As of R85 (audit time), three additional sealings have been added:
- **W306 (Sealing 20).** NA-Liquid Hausdorff–Young: explicitly REFUTED (W306 §0, §3, §4). The original Hypothesis NA-Liquid is false in any natural formulation; Babenko–Beckner improvement is archimedean only and does not transfer to $\mathbb Z_p$.
- **W307 (Sealing 21).** Hyperelliptic Mordell–Weil: rank-to-Sidon translation fails structurally (Sidon points are torsion, not rank). W307 §0–§3.
- **W308 (Sealing 22 — partial).** Skein-theoretic Sidon: collapses to cyclic on torus, NO-TRANSFER on higher genus. W308 §0, with positive byproduct W308-B (Jones polynomial fingerprint).

W309 v7 honestly excludes R84 (and hence is consistent with its R83 scope), but D7 (footnote acknowledging W306 refutation) is necessary for an arXiv-time-honest reading: the "tractable target" Hypothesis NA-Liquid was demolished within the campaign, *before* v7 v7 could be published.

---

## §5. 6 pioneering invariants verification

Note: the W309 paper lists **5** novel invariants in §2.3 and §4.5 ($\sigma_{\mathrm{tmf}}, \sigma_{\mathrm{Kum}}, \sigma_{\mathrm{Heis}}, \mathrm{Ext}^1_{\mathrm{Solid}}$-gain, $\kappa_4$-Sidon dictionary). The W313 prompt says "6 pioneering invariants" including "Jones polynomial Sidon class (W308 conjectural)". Since v7 excludes R84/W308, this is a 5 vs 6 discrepancy depending on R84 inclusion. I audit the 5 in v7.

| Invariant | Source | Claim in v7 | Original claim | Verdict |
|-----------|--------|-------------|----------------|---------|
| $\sigma_{\mathrm{tmf}}(S)$ | W298 §6 | distinguishes Singer/BC at $q\equiv 5\bmod 24$ | distinguishes at primes 2, 3 | OK with minor specification caveat |
| $\sigma_{\mathrm{Kum}}(S,p,\ell)$ | W302 §3.5 | torsion of $H^{2,1}_{\mathcal M}$ | Lemma 3.5.5 (negative for bounds) | OK |
| Heisenberg 2-cocycle | W303 §4 | $\sigma_{\mathrm{Heis}}(S)\in (\mathbb Z/p)^{\otimes|S|}$ | $H^2(\mathbb F_p^2, U(1))$ | OK (proof deferred) |
| $\mathrm{Ext}^1_{\mathrm{Solid}}$ gain | W304 §6.1 | strict $|S|$-gain via Breen–Deligne | matches W304-B | OK |
| Sidon ⇔ $\kappa_4 < 0$ | W305 §3.4 | **$-|S|^2$** | **$-|S|$** | **D1 — off by factor $|S|$** |

**Novelty.** All five invariants are *genuinely novel attachments* to Sidon sets in their respective paradigms (chromatic homotopy, motivic cohomology, non-abelian harmonic analysis, condensed mathematics, free probability), to the best of available literature search. The invariants are **structural** — they do not improve $F(N)$, as W309 honestly states.

**Application potential.** §P.1–P.5 of W309 (Appendix P) discusses potential applications. These are speculative but legitimate as research-log content.

**Verdict on 5 invariants.** **Accept as research-log contribution after D1 correction in Theorem 27.** The invariants are valid byproducts of the F6 (rigidity) failure mode. They are publishable independently of (ES).

**One specific caveat on novelty.** The "Sidon ⇔ $\kappa_4 < 0$" claim is, modulo D1, a *clean reformulation* (W305 line 272). It is essentially the Mei–Solymosi identity dressed in free-cumulant language. The W305 file itself acknowledges (line 309): "*the **non-crossing** content is therefore inert at finite $N$ in this abelian setting*." So while the *language* is new, the *content* is exactly classical. Reviewers may not consider this a "pioneering invariant" so much as a "translation of the Mei–Solymosi identity into the Voiculescu vocabulary".

---

## §6. Audit chain integrity (18 corrections + 5 refutations)

### 6.1 The 18-correction table

W309 Table 5.1 (line 627) lists 18 audit corrections. Spot-checks:
- R49 / W203 → W206: refutation file `W206-W203-audit-raw.md` exists, verdict REFUTED confirmed (line 19 of W206 file).
- R57 / W225-C → W229: refutation files exist; W229-sub-quadratic-Plunnecke-raw.md present.
- R66 / W231-Main′ → W256: present.
- R71 / W260-C → W263: present.
- R78 / W278-R78′ → W282-C: present, polynomial counterexample documented.
- R79 / W281 → W285: refutation file `W285-W281-audit-raw.md` exists, verdict REFUTED confirmed (line 7 of W285 file).

**All 18 audit corrections are documented in the repository.** No fabrication detected in the audit-chain table.

### 6.2 The 5 "first 1969+" refutations

The five refutations W203/W225-C/W231-Main′/W260-C/W281 are all F1 (delegated closure to non-existent reference). W285's refutation of W281 is *explicit* about this: "*This is the structural fingerprint of the four-prior-refutation pattern (W203/W225-C/W231-Main′/W260-C): a chain that appears to close because the load-bearing closure step is delegated to a reference that on inspection fails*" (W285 line 326).

The pattern is correctly catalogued in W309 §5.

### 6.3 The new F1′ pattern (proposed)

This audit identifies a *new* failure mode that should be added in v8:

**F1′. Self-overstatement.** A summary paper restates an internal sub-agent's theorem in stronger form than the original. Concretely, D1 (Theorem 27 leading constant $-|S|^2$ vs original $-|S|$) and D2 (Theorem 28 "Grand Universal Ceiling Theorem" vs original W300 Conjecture 7.1) are instances. F1′ is *not* F1 (no external citation), but it produces the same structural defect: a load-bearing statement that does not match its source.

**v8 recommendation.** Add F1′ to the failure-mode catalog and note D1, D2 as the v7 audit's two new instances. This preserves the campaign's audit honesty as a methodological contribution.

---

## §7. Hidden conditionals scan

I scanned v7 for "follows from W### §Y" / "by standard argument" / "implicit in Lemma X" / unstated rate claims. Catalog:

### 7.1 Strong findings

- **§6.1 (Hypothesis NA-Liquid registered as tractable, line 716):** "**R84 W306 explicit target**." This is a *forward conditional* — W309 commits to W306 (R84) testing NA-Liquid. W306's actual outcome (REFUTED) is excluded from v7. **D7 above.**
- **App. N.1 (Grand Universal Ceiling proof):** "via the W292 Tarski–Seidenberg algebraic-closure formalization" (line 1188) — W292 §X reference not pinned to a specific section. This is the F1 pattern at one remove. **D2 above.**
- **App. M.5 (free cumulant proof):** "**Details in W305 §3.6–§3.7**" (line 1180). When traced, W305 §3.6 gives $\kappa_4 = -k + O(1)$, contradicting W309's $-|S|^2$. **D1 above.**

### 7.2 Soft findings (not load-bearing)

- **App. M.1 (tmf proof):** "Details follow W298 §6." OK — W298 §6 develops the construction but defers the chromatic computation. Minor caveat.
- **App. M.3 (Heisenberg proof):** "Details in W303 §4." OK — W303 §4 develops the cocycle. Minor caveat.
- **App. M.4 (Ext¹ proof):** "Details in W304 §6.1." OK — W304 §6.1 has the proof.
- **App. P.4 (Hypothesis NA-Liquid):** "Lean by the LTE community (2020–2022)." The classical Liquid Tensor Experiment was Lean-formalized; the **non-archimedean** version (NA-Liquid) was not, and as W306 shows, is in fact false. **D7 above.**
- **§7.2.3 carry-forward count:** "**31 named theorems**, **19 sealed paradigms**, **5 novel invariants**." Count integrity verified above.

### 7.3 Quantitative scope claims

- **"1180+ Sidon configurations":** 373 + 712 + 95+ claimed; actual recoverable count is 373 + 712 + 72 = 1157. **D5 above.**
- **"$N \le 10^7$":** verified for W297 (712 configurations); **NOT verified for W301** (W301 actually $N \le 9000$). **D4 above.**
- **"$|A| \le \sqrt N + N^{1/4}/2$":** claimed in Theorem 30 / 31 across 1180+. W297 actually verified the C2-band condition, not this. **D6 above.**
- **"72 reinforcement-learning runs spanning 5 algorithm classes":** W301 ran 72 runs over **6** algorithms. **D4 above.**

### 7.4 Cumulative hidden conditional inventory

- **3 substantive misstatements** (D1, D2, D3) of theorems against their source.
- **3 quantitative scope errors** (D4, D5, D6) in empirical claims.
- **1 stale target** (D7) — NA-Liquid refuted in R84.
- **1 reduction-residual issue** (D8) — W278-C reformulation not fully acknowledged.

Total **8 substantive defects** (D1–D8).

---

## §8. Verdict

### 8.1 Overall verdict

**GAP — REQUIRES v8 REVISION.**

W309 v7 does **not** trigger the 5-refutation F1 pattern (it does not claim "first 1969+"), and is therefore not the 6th internal refutation. But it is **not arXiv-ready** as stands. A careful additive-combinatorics referee would catch D1 (free cumulant scale), D2 (Grand Universal Ceiling overstatement), D3 (sharp $\Lambda(4)$ misstatement), and D4 (AI/RL scope) within hours. The cumulative effect would damage the paper's credibility severely.

### 8.2 What the paper *gets right*

- **Honest framing.** No "first 1969+" claim. The five prior refutations are documented honestly.
- **Audit-chain integrity.** All 18 corrections are sourced; all 5 1969+ refutations exist as documented files.
- **Sealing catalog (19 entries).** A genuine and publishable research-log contribution. Pattern: each paradigm is sealed with a concrete obstruction.
- **Novel invariants (5 entries).** Genuinely novel attachments to Sidon sets in their respective paradigms; legitimate byproducts of F6 (rigidity).
- **Methodology contribution.** The 84-round, 321+ sub-agent, paradigm-rotated, adversarial-paired protocol is a legitimate methodological data point for LLM-driven mathematics.
- **Limitations section.** §7.3 is honest about L1 (no improvement to Lindström), L2 (Grand conditional), L3 (within listed paradigms).

### 8.3 What the paper *gets wrong* (summary)

| # | Defect | Severity | Effect |
|---|--------|----------|--------|
| D1 | Thm 27 $\kappa_4$ scale: $-|S|^2$ vs original $-|S|$ | **HIGH** | Theorem 27 substantively wrong; cascades into App. N.1 |
| D2 | Thm 28 Grand Universal Ceiling overstated vs W300 Conj. 7.1 | **CRITICAL** | The "crown jewel" is not established |
| D3 | Thm 15 sharp $\Lambda(4)$ with $\log K$ vs original exact | **MEDIUM** | Conflates bare-indicator with shift-union form |
| D4 | Thm 31 AI/RL scale $N\le 10^7$ vs actual $N\le 9000$; 5 vs 6 algorithms | **MEDIUM** | Misrepresentation of empirical scope |
| D5 | "1180+" count vs recoverable 1157 (off by ~23) | **LOW** | Inflated headline number |
| D6 | Thm 30 $|A|\le \sqrt N + N^{1/4}/2$ vs W297 C2-band | **MEDIUM** | Empirical claim restated as different inequality |
| D7 | NA-Liquid as "tractable target" — refuted by R84 W306 | **MEDIUM** | Stale forward target; embarrasses paper |
| D8 | Thm 17 (Grand) reduction conditional on R78″ that W278-C downgrades | **LOW** | Residual is structurally more complex |

### 8.4 Why this is GAP and not REFUTED

A REFUTED verdict (joining the 5-refutation pattern as the 6th) would require **a fatal load-bearing fault in a "first 1969+" claim** or **a structural inconsistency that vacates the paper's main contribution**. v7 has neither:
- No "first 1969+" claim is made (the paper is explicitly *below* the Lindström-1969 threshold).
- The 19 sealings remain valid as a catalog after D2 is downgraded.
- The 5 novel invariants remain valid (modulo D1's scale correction).
- The audit-chain methodology is intact.

D1–D8 are correctable in v8 without retracting the main research-log contributions. Hence **GAP, not REFUTED**.

### 8.5 Why this is GAP and not VERIFIED

A VERIFIED verdict would require **all 31 theorems to be faithful to their sources** and **all empirical scope claims to be accurate**. D1, D2, D3, D4, D6 prevent this.

The Grand Universal Ceiling Theorem (D2) is particularly important: it is advertised as the "crown jewel" (W309 line 225) and the "300th-agent milestone" (W309 lines 624, 1237). The paper's promotional framing depends on Theorem 28 being a genuine theorem. As stands, it is at most a conjecture (W300 Conj. 7.1, restated). v8 must either prove it or downgrade it.

---

## §9. Recommendations for v8

Concrete revisions to produce a defensible v8:

### 9.1 Critical revisions (D1, D2, D3)

**D1 (Theorem 27).** Correct the statement to match W305 §3.6 / §9:

> **Theorem 27 (W305-A, Sidon = negative 4th free cumulant).** Let $C_S = \sum_{s\in S}T^s$ be the matricial Sidon convolution operator in $(M_N(\mathbb C), \tau_N)$. Then $S$ is Sidon **if and only if** the 4th free cumulant $\kappa_4^{\mathrm{free}}(C_S, C_S^*, C_S, C_S^*) = -|S| + O(1)$ is negative with leading constant $-1$.

Update App. M.5 to derive $\kappa_4 = -k$ correctly (the W305 §3.6 derivation, lines 281–303). Remove the App. N.1 "(4)⇔(5)" link or restate as a heuristic non-quantitative correspondence.

**D2 (Theorem 28 / Grand Universal Ceiling).** Two options:

- **Option A (preferred).** Downgrade to **Conjecture 28** restating W300 Conjecture 7.1. Move from §2.3 to §6 (open problems). Rename to "*Universal Ceiling Conjecture (W300 Conj. 7.1, expanded form)*". Cite as an explicit conjecture, with the seven-frontier convergence in W300 §7.5 as motivation. Remove the "crown jewel" framing.
- **Option B.** Provide rigorous pairwise quasi-equivalences for (1)–(5), with explicit construction at each ⇔. This is substantial new work; do not attempt within v7→v8 timescale.

**D3 (Theorem 15).** Restate to match W278 Theorem W278-1 / W278-A:

> **Theorem 15 (W278-1+W278-A, Mei–Solymosi exact identity).** For every Sidon $A\subset \mathbb Z/M$ with $|A|=K$, $\|\widehat{\mathbf 1_A}\|_4^4 = M(2K^2 - K)$ (exact). The coefficient-form $\Lambda(4)$ constant on Sidon support is sharp at $2^{1/4}$.

Remove the spurious $\log K$ factor. Note that the $\log K$ factor for $A\cup(A+t)$ (Theorem 19) is a *different* statement.

### 9.2 Medium revisions (D4, D6, D7)

**D4 (Theorem 31 AI/RL scope).** Restate to match W301 §6:

> **Theorem 31 (W301-B, AI/RL adversarial impossibility, $N \le 9000$).** Across 72 reinforcement-learning runs spanning **6 algorithm classes** (Q-learning, REINFORCE / policy-gradient, simulated annealing, genetic algorithms, MCTS/UCB1, SingleSwap-Greedy) applied at $N \in [1024, 8978]$, no configuration violates the C2-band condition (W297 fingerprint). At larger scales $N \in [10^5, 10^7]$, W297-A's classical search gives the same empirical result over 712 configurations.

**D6 (Theorem 30 empirical statement).** Restate to match W297 §0:

> **Theorem 30 (W297-A, empirical $\mathcal C^*_{\mathrm{prof}}$ at $N \le 10^7$).** Across 712 cyclic Sidon sets in five algebraic families (Singer, Bose–Chowla, Erdős–Turán, Cilleruelo-twist, Singer-twist, random greedy) at $N \in [10^5, 10^7]$, 0 / 712 land in the C2 band $\rho_{W279}(S) \in [\exp(c\sqrt{\log N}), N^{1/8}]$. The W279-D fingerprint inequality holds across all 712 with empirical constant $c_2 \ge 3.362$.

(Removing the "$|A|\le \sqrt N + N^{1/4}/2$" framing which W297 did not directly verify.)

**D7 (Hypothesis NA-Liquid).** Add footnote to §6.1:

> *Note (post-v7).* In R84, sub-agent W306 explicitly REFUTED Hypothesis NA-Liquid in its strong form: the classical Hausdorff–Young constant on profinite groups is sharp at $1$, and liquid theory does not refine numerical constants in functional inequalities. The "tractable target" framing of §6.1 is retained for historical accuracy as the §6.1 of the R83 paper, but readers should consult W306 for the actual R84 outcome.

### 9.3 Low-priority revisions (D5, D8)

**D5 (1180+ count).** Recalculate: 373 + 712 + 72 = **1157**. Either restate as "1157 evaluated Sidon configurations" or specify the 95+ figure's basis (e.g., intermediate trajectory snapshots) in App. L.4.

**D8 (W278-R78″ residual).** Acknowledge in §3.3 that W278-C reformulated the residual as the joint coupled $\Lambda(4)$ on Sidon-coupled families $\bigcup_{x_0\in T}(S+x_0)$, which is a strengthening of the W278-R78″ statement.

### 9.4 Methodology section addition (F1′)

In §5.2, add a sixth failure mode:

> **F1′. Self-overstatement.** A summary paper restates an internal sub-agent's theorem in stronger form than the original. v7 of this paper contained two F1′ instances (W313 audit, R85): Theorem 27 stated $\kappa_4 = -|S|^2$ vs original W305 $\kappa_4 = -|S|$; Theorem 28 stated as theorem vs original W300 Conjecture 7.1. Both corrected in v8.

This converts the W313 audit's findings into a methodological contribution rather than a damaging defect.

### 9.5 Updated headline metrics

After v8 corrections, the headline becomes:

- **31 numbered statements**, of which **30 unconditional theorems** + **1 conjecture** (the Universal Ceiling Conjecture, was Theorem 28).
- **19 sealings** (unchanged).
- **5 pioneering invariants** (unchanged, modulo D1 correction).
- **18 audit corrections** + **1 W313 self-audit (D1–D8 caught before submission)** = **19 audit corrections**.
- **6 failure modes** (F1, F2, F3, F4, F5, F6 + F1′ added in v8 = 7 modes).

This is *more* honest and more representative of the campaign's audit discipline than the v7 framing. The W313 audit becomes itself a piece of evidence for the audit-pipeline working as designed.

### 9.6 Estimated v8 effort

- **D1, D3, D4, D5, D6, D7, D8 corrections:** 1–2 hours editorial work.
- **D2 (Option A, downgrade Theorem 28 to conjecture):** ~3 hours rewrite of §2.3, §3.4, App. N.1, App. N.2 framing, §4.13b cross-paradigm comparison, Q.4 / Q.5 reflection.
- **D2 (Option B, full proof):** infeasible within v7→v8 timescale; would require new R85+ work.

**Total: ~4–5 hours for Option A.** v8 should be deliverable within a single round.

---

## §9.7 Detailed correction for D1 (Theorem 27 / App. M.5)

The W305 §3.6 derivation is reproduced here for v8 reference, so that App. M.5 can be rewritten without consulting W305 again:

The moment–cumulant expansion on $NC(4)$ gives
$$
\tau_N((C_S^* C_S)^2) = \sum_{\pi \in NC(4)} \prod_{B \in \pi} \kappa_{|B|}^{\mathrm{free}}\bigl((C_S^{\epsilon_i})_{i\in B}\bigr),
$$
with $(\epsilon_1,\epsilon_2,\epsilon_3,\epsilon_4) = (*,1,*,1)$. The non-crossing partitions contributing at leading order are:
- $\{12\}\{34\}$: $\kappa_2(C_S^*, C_S)^2 = k^2$ (using $\tau_N(C_S^* C_S) = k$ for Sidon, an exact identity);
- $\{14\}\{23\}$: $\kappa_2(C_S^*, C_S)^2 = k^2$;
- $\{1234\}$: $\kappa_4^{\mathrm{free}}$.
- Lower-order: singletons and 1+3 partitions, each $O(k/N \cdot k^2) = O(k)$.

Hence $\tau_N((C_S^* C_S)^2) = 2k^2 + \kappa_4^{\mathrm{free}} + O(k)$.

For Sidon $S$, the LHS equals $E_2(S)/N \cdot N = E_2(S) = 2k^2 - k$ (Mei–Solymosi exact identity, with normalization $\tau_N = N^{-1}\mathrm{Tr}$).

Substituting: $2k^2 + \kappa_4^{\mathrm{free}} + O(k) = 2k^2 - k$, which gives
$$
\boxed{\kappa_4^{\mathrm{free}}(C_S^*, C_S, C_S^*, C_S) = -k + O(1) = -|S| + O(1).}
$$

This is the correct statement of Theorem 27 (W305-A). The factor is $-|S|$, **linear in $|S|$**, not $-|S|^2$ (quadratic).

**Implication for App. N.1 (Grand Universal Ceiling proof, (4)⇔(5) link).** The 4th free cumulant is $-|S|$ (linear), while the $L^4$ Plancherel is $2K^2 - K = O(K^2)$ (quadratic). These do not "equal up to lower-order corrections" in any natural sense — they are different *orders of magnitude* in $K$. The (4)⇔(5) quasi-equivalence as stated in v7 App. N.1 is **wrong by an order of $K$**.

The correct way to interpret the relationship is: the *deviation* of the $L^4$ moment from its trivial value (independent random) is $\kappa_4^{\mathrm{free}} = -k$, which is *exactly* the "Sidon discount" $-k$ in the moment $2k^2 - k$. So the cumulant captures the **Sidon discount on the diagonal**, not the full $L^4$ moment.

**v8 rewrite for App. N.1, (4)⇔(5) link:**

> *(4) ⇔ (5) (corrected, structural):* By Theorem 27 (Mei–Solymosi exact identity in cumulant form), the 4th free cumulant of $C_S$ captures the linear-order Sidon discount in the $L^4$ moment of $\mathbf 1_S$: the quadratic part $2K^2$ is structure-free; the *deviation* $-K = \kappa_4^{\mathrm{free}}$ is the Sidon-specific term. This is a structural reformulation, not a quasi-equivalence of the (Grand) inequality with negativity of $\kappa_4$. The (Grand) inequality concerns $\|\widehat{\mathbf 1_{A \cup (A+t)}}\|_4^4$ (joint moment on a shifted union), which has no direct cumulant analogue at the level of $\mathbf 1_S$ alone.

This is the F1′-correction methodology applied: when restating, do not amplify the original claim.

---

## §9.8 Detailed correction for D2 (Theorem 28 → Conjecture 28)

Restate W309 §2.3, Theorem 28, as:

> **Conjecture 28 (W300 Conj. 7.1, expanded form to five frontiers).** For any Sidon set $S \subset \mathbb Z/N$ at extremal density $k = \sqrt N + o(\sqrt N)$, the following five "ceiling phenomena" each saturate at the same conditional best, namely $\sqrt N + O(\log\log N)$:
> 1. Resource-bounded Kolmogorov ceiling (W197, conditional on $\mathsf{RPE}^+$).
> 2. Tarski–Seidenberg information gap (W292, W296).
> 3. Sidon Singleton–Plotkin coding bound (Theorem 29, $k^2 - k \le 2(N-1)$, unconditional but at sub-Lindström strength).
> 4. $\Lambda(4)$ obstacle for shifted unions (Grand, conditional on the precise joint $\Lambda(4)$).
> 5. 4th free cumulant defect (Theorem 27, structural).
>
> *Status: open.* W300 established the *negative* part of this conjecture as an unconditional theorem (W300-A°): no polynomial-time information-theoretic invariant can give $f(N) = o(\log\log N)$ slack. The *positive* part — that the five frontiers are quasi-equivalent — remains open as of R85.

In §3.4, replace the "crown jewel" language with:

> *§3.4. The W300 information ceiling and the seven-frontier convergence conjecture.*
>
> W300-A° (Theorem in W300 §6.4) is an *unconditional negative* result: it establishes a lower bound $f(N) = \Omega(\log\log N)$ on the slack achievable by any polynomial-time information-theoretic Sidon invariant. The W300 §7.5 *conjecture* (Conjecture 7.1 in W300, restated as Conjecture 28 here) goes further: it asks whether the *same* conditional best is achieved by *all* classical paradigms (Fourier, algebraic-geometric, categorical, model-theoretic, probabilistic, combinatorial, information-theoretic), and now (R83) by the 19 sealings of §4. Conjecture 28 is the natural sharp form. As of R85 it is not proved as a quasi-equivalence — only as a coincidence of conditional best bounds.

Remove §4.13b's "*All such rigidities are the same rigidity*" assertion or downgrade to "We conjecture all such rigidities are coordinate-system manifestations of the same information-theoretic gap (Conjecture 28)."

In Q.4 of App. Q, remove "*The Grand Universal Ceiling Theorem (Thm. 28) provides the theoretical explanation*" and replace with "*Conjecture 28 (the proposed universal ceiling) provides a possible theoretical explanation, conjectural at R85.*"

---

## §9.9 v8 deliverable checklist

| Section | v7 status | v8 action |
|---------|-----------|-----------|
| Abstract | claims "23+ unconditional theorems, 5 pioneering invariants, Grand Universal Ceiling" | replace with "30 unconditional theorems + 1 conjecture (universal ceiling); 5 pioneering invariants" |
| §1.3 "What this paper claims" | includes "Grand Universal Ceiling Theorem (Thm. 28, W300-A°)" | replace with "Universal Ceiling Conjecture (Conj. 28, W300 Conj. 7.1 expanded)" |
| §1.4b "Relation to v6" | "(B) New theorems: ... 1 Grand Universal Ceiling" | "(B) New theorems: ... 1 Universal Ceiling Conjecture (downgraded from Thm)" |
| §2.3 Thm 15 | $\|\widehat{\mathbf 1_A}\|_4^4 \le K^2 \log K + O(K^2)$ | replace with $= M(2K^2-K)$ exact identity |
| §2.3 Thm 27 | $\kappa_4 = -|S|^2 + O(|S|)$ | replace with $\kappa_4 = -|S| + O(1)$ |
| §2.3 Thm 28 | "GRAND UNIVERSAL CEILING THEOREM, crown jewel" | downgrade to Conjecture 28 (W300 Conj. 7.1) |
| §2.3 Thm 30 | "$|A| \le \sqrt N + N^{1/4}/2$" across 1180+ | restate as "0 / 712 land in C2 band, 1157 total configurations" |
| §2.3 Thm 31 | "$N \le 10^7$, 5 algorithm classes" | restate as "$N \in [1024, 8978]$, 6 algorithm classes, complementing W297 at larger $N$" |
| §3.4 | "Grand Universal Ceiling unifies five ceilings" | replace with "Conjecture 28 proposes a seven-frontier convergence (W300 §7.5)" |
| §4.13b | "All such rigidities are the same rigidity (Thm. 28)" | downgrade to "Conjecture 28 proposes this" |
| §5.2 | F1–F6 | add F1′ (self-overstatement) caught by W313 audit (R85) |
| §6.1 | NA-Liquid as tractable R84+ target | add footnote: R84 W306 REFUTED in strong form |
| Headline metrics | 31 theorems, 19 sealings, 5 invariants | 30 theorems + 1 conjecture, 19 sealings, 5 invariants, 19 audit corrections |
| App. M.5 | $\kappa_4 = -|S|^2$ derivation | rewrite with $\kappa_4 = -|S|$ correct derivation |
| App. N.1 | (4)⇔(5) "equals 4th moment" | replace with structural reformulation, not quasi-equivalence |
| App. L.1 | 1180+ configurations | 1157 (or 1180+ with explicit basis for 95+ in trajectory snapshots) |

---

## §10. Conclusion

This audit confirms the **pattern alarm** in muted form: while v7 does not repeat the F1 "first 1969+" failure of W203/W225-C/W231-Main′/W260-C/W281, it instantiates a new failure mode F1′ (self-overstatement) at two load-bearing points (Theorem 27, Theorem 28). The cumulative effect is **8 substantive defects** (D1–D8) that prevent the paper from being defensible as an arXiv submission.

The good news: D1–D8 are all correctable. The campaign's audit discipline has, at the 313th sub-agent dispatch, caught the defects in a v7-final paper *before* submission. This is exactly the function the adversarial audit pipeline was designed to perform.

The methodological contribution thereby becomes *stronger*, not weaker: a campaign that produces a 16255-word synthesis paper, dispatches an independent auditor to read it line-by-line, and uncovers 8 substantive defects — including 2 that affect load-bearing statements — is a campaign that has internalized the lesson of the 5 prior refutations. The W313 audit is the 19th audit correction; F1′ is the 7th failure mode.

**Verdict: GAP. v8 required. Estimated 4–5 hours editorial work.**

If v8 successfully addresses D1–D8 (with Option A for D2), then:
- v8 becomes **VERIFIED** as a defensible research log.
- The arXiv submission becomes the **legacy artifact of an 85-round campaign** (R85 = W313 audit).
- The 19th audit correction (this audit) joins the methodological contribution.
- The 7th failure mode (F1′) becomes a new entry in the methodology of LLM-driven mathematics.

If v8 attempts to retain Theorem 28 as a theorem (Option B), a substantial new round of work is required to construct rigorous pairwise quasi-equivalences. This is research-grade work, not editorial work; it is the natural R85+ continuation of the campaign and would constitute a genuine new mathematical contribution.

### 10.1 Reflection on the audit-pipeline performance

This audit is the **19th audit correction** of the campaign (joining the 18 listed in W309 Table 5.1). It is also the **first audit correction triggered by F1′ (self-overstatement)** rather than by F1 (delegated closure) or F2–F5. The fact that W313 caught 8 substantive defects in a paper that has already passed self-audit (W309's own R83 self-checks, listed at lines 1251–1267) is exactly the function the adversarial pipeline was designed to fulfill.

The pattern of the v7 paper is informative for the methodology meta-discussion:
- The 5 prior 1969+ refutations were **between sub-agents** within a single round (writer + auditor pair).
- The W313 audit is **between rounds** (a synthesis paper from R83 audited at R85, with R84 evidence available).
- F1 attacks delegated closure; F1′ attacks summary fidelity.

The lesson for future LLM-driven multi-paradigm campaigns: when synthesizing a multi-round corpus into a single paper, the auditor must (i) check each cited theorem against its raw source, (ii) verify quantitative scope claims against data files, (iii) test for self-overstatement (F1′) by reading the original sub-agent's verdict line. W313 followed this protocol mechanically; the 8 defects emerged.

### 10.2 Comparison with the 5-refutation base rate

The historical base rate of the campaign is **5 / 84 rounds = 5.95% refutation rate** for "first 1969+" claims. v7 does not make such a claim and so is not in the same risk pool. But the **substantive misstatement rate** is comparable: in 31 theorems, 5 are materially misstated (D1, D2, D3, D4, D6) — 5 / 31 = 16% defect rate. This is *higher* than the F1 base rate.

Interpretation: papers that *summarize* prior work have a higher per-theorem misstatement risk than papers that *attempt* a new bound. This is intuitive: summarization requires the author to compress sub-agent verdicts into headline statements, which is exactly the operation that F1′ attacks. v8 should adopt a stricter protocol: each theorem's headline statement must be a *direct quotation* of the sub-agent's verdict line, or an explicitly flagged paraphrase.

### 10.3 Final tally for the campaign legacy

If v8 is produced as recommended:
- **31 numbered statements** (30 unconditional theorems + 1 conjecture).
- **19 sealings** (R83 closure) + **3 additional sealings from R84** (W306, W307, W308) = **22 sealings** if v8 also incorporates R84.
- **5 pioneering invariants** (modulo D1 correction) + possible 6th (W308-B Jones polynomial fingerprint) if R84 included.
- **19 audit corrections** (18 from v7 table + 1 from W313 self-audit).
- **7 failure modes** (F1, F2, F3, F4, F5, F6, F1′).
- **1157 empirical Sidon configurations** at $N \le 10^7$ (W297 + W284) + 72 RL trajectories at $N \le 9000$ (W301).

This is a **defensible** legacy synthesis for an 84-round campaign. It is honest about: no improvement to Lindström; the conditional nature of the Grand reduction; the R84 refutation of NA-Liquid; the W313 audit-discipline catch of F1′; the conjectural nature of the universal ceiling.

The campaign produces, as its primary output, a **methodological case study** in LLM-driven multi-paradigm theorem-proving: 84 rounds, 321+ sub-agents, 19 audit corrections (now 19 with W313), 7 failure modes, 5 (or 6) pioneering invariants, 19 (or 22) sealings, 1 conjecture (Universal Ceiling) — all anchored in a structural reduction of Erdős–Sidon to a single open Bourgain $\Lambda(4)$ inequality for shifted unions. The headline contribution is *methodological*, not *mathematical*: the campaign demonstrates what is achievable, and what is *not* achievable, by LLM-driven adversarial multi-paradigm attack at the current capability frontier. The W313 audit is the closing note of this methodological contribution.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-18

*W313 INDEPENDENT AUDITOR, R85, deep-proof attack on Erdős–Sidon conjecture.*
*Audit length: ~1100 lines. Source files traced: 16. Substantive defects identified: 8.*
*Verdict: GAP — v8 required before arXiv submission.*

---

*End of W313 audit raw.*
