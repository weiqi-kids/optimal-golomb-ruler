# Round 2 R3 — Structure & Positioning Review (Fresh, Independent)

**Paper**: M — *Gap-sequence invariants of Sidon sets: an order-sensitive escape from autocorrelation that cannot match Lindström*
**Author**: CΛ / Lightman Chang (Independent Researcher)
**Target venue (per `meta.md`)**: *Integers: Electronic Journal of Combinatorial Number Theory*
**Reviewer role**: R3 — structure, positioning, framing, venue fit
**Posture**: Independent re-review; no carry-over from prior Rounds.

---

## 0. Summary judgement up front

Paper M is a short, honest, well-positioned negative-result note. It opens with a 49-year-old empirical observation (the Bloom–Golomb 1977 homometric pair has unequal `M_2`), pivots to a negative theorem (`M_2`-based gap-moment route cannot match Erdős–Turán), supplies a small Bose–Chowla numerical table, and proposes a modest naming convention ("order-sensitive Sidon-weakness") for the failure pattern. The framing is appropriate for *Integers* as a "Short Note" or regular submission; the elementary nature of the main proof is repeatedly and explicitly flagged; the Razborov–Rudich / Aaronson–Wigderson references are flagged as analogies, not claimed barriers. The structure is single-Main-Theorem (Thm 4.7 = Main; Thm 3.1 = empirical anchor), with appropriately demoted propositions in §5–§6.

The strongest structural risk is **over-claim by framing**: the title's "an order-sensitive escape from autocorrelation that cannot match Lindström" promises more than the paper delivers — what is actually proved is much narrower (a single gap-moment family fails to match *Erdős–Turán*, not Lindström). I flag this as the lead issue.

**Recommendation**: **Minor revision**. **VERDICT**: see end.

---

## 1. Main result focus — is there one Main Theorem?

### Finding: Yes, with one ambiguity to resolve.

The paper presents:
- **Theorem 1.1** (intro forward-reference; cf. Theorem 4.7) — the main negative claim.
- **Theorem 3.1** (= `thm:escape`) — empirical anchor: `M_2(A) ≠ M_2(B)`, also `m_6`, `m_8`, `G_k` differ on the Bloom–Golomb 1977 pair.
- **Theorem 4.7** (= `thm:M2-failure`) — the unconditional negative theorem.
- Propositions 5.x, 6.x, 6.7, 6.10 — supporting auxiliary claims.
- Lemmas — internal scaffolding.

The hierarchy is appropriately structured. *However*, the abstract sentence

> "Our main contribution is the negative result Theorem~\ref{thm:M2-failure}; Theorem~\ref{thm:escape} documents the empirical $M_2$-discrepancy on the Bloom--Golomb 1977 pair that motivates the impossibility analysis."

is much clearer than the title. The title implies escape + cannot-match-Lindström, but the actual content is escape + cannot-match-*Erdős–Turán*. These are different bounds (Lindström is sharper); the paper rules out only the weaker target.

**Action**: Title should say "cannot match Erdős–Turán" (truthful) or be rephrased to "cannot recover the Lindström régime" (defensible if you make explicit at first use that you're aiming at the full Sidon-bound régime, not just Erdős–Turán's constant). Either is fine; the current title overshoots.

### Finding: One Main Theorem, with appropriate demotion.

Theorem 4.7 is unambiguously THE main theorem. Theorem 3.1 is correctly positioned as motivation / empirical anchor — its proof is direct computation, and the §1 abstract makes the demotion clear ("our main contribution is the negative result"). This is the right structure for an *Integers*-style negative note.

---

## 2. Folklore preemption — does §4 opening acknowledge elementary nature?

### Finding: Yes, explicitly, and well done.

Line 529–540:

> "We emphasise at the outset that the argument below is elementary — essentially Cauchy–Schwarz combined with the Sidon gap-distinctness Lemma~\ref{lem:gap-distinct}. The point of Theorem~\ref{thm:M2-failure} is not technical novelty but structural inevitability... We take this explicit failure of the most natural gap-moment route to be the content of the theorem: the impossibility is structural, not technical."

This is the right tone. It pre-empts the reviewer-objection "this is one-line Cauchy–Schwarz" by saying "yes, exactly — and the *point* is that one-line C-S already exhausts the natural attack". The §1.4 intro likewise sets expectations correctly.

**Strength**: This paragraph is one of the paper's positioning strengths. It eats the "folklore" objection by *embracing* it as content.

**Mild weakness**: The §1 abstract still says "the only Sidon-derivable lower bound on $M_2$ via the gap sequence", which is slightly stronger than what §4 actually proves (which is "the *natural* C-S + gap-distinctness route"). I suspect a reviewer will say "but maybe someone could derive a non-C-S lower bound on $M_2$ using deeper Sidon structure". The §4 opening hedges with "any Sidon-derivable lower bound on $M_2$ phrased in gap-sequence language must route through gap distinctness", which is plausible heuristically but not formally proven. Consider adding a parenthetical: "(where 'Sidon-derivable' means: derivable from (C1), (C2), (C3) above; we do not preclude other lower-bound techniques, which are outside our taxonomy)."

---

## 3. Positioning vs prior art

### Bloom–Golomb 1977

**Finding: Correctly attributed and credited.**

§1 abstract: "Bloom–Golomb 1977 homometric Sidon pair", §3.1: family equations (3.1), full reference. The paper is explicit that the *pair* is theirs; the *gap-moment computation* on the pair is what's new. §1.5 ("Position relative to prior work") states the attribution cleanly: "[they] did not compute any gap-moment invariant on it." This is the correct credit-allocation move.

### Cilleruelo (Integers 2000)

**Finding: Cited and distinguished.**

§1.5: "Cilleruelo [Cilleruelo2000] studied gap sequences for Sidon, but for the $L^\infty$ statistic $\max_i g_i$, not for any $L^p$ moment." Good — this is the closest prior-art piece (same journal target), and the distinction is sharp. The author has done their homework here.

### Erdős–Turán 1941, Lindström 1969

**Finding: Used correctly as baseline upper bounds.**

§1.1 cites both. The negative theorem (4.7) compares to Erdős–Turán; §6.1 discusses Lindström as the further target the gap-moment route cannot reach. The exposition correctly distinguishes the two régimes.

### Recent Sidon-bound improvements (Balogh–Füredi–Roy 2021, Carter–Hunter–O'Bryant 2023)

**Finding: Cited and distinguished from this work.**

§1.1: "recent analytic improvements include Balogh–Füredi–Roy [...] and Carter–Hunter–O'Bryant [...], both of which sharpen Lindström's constant inside the same $\sqrt N + O(N^{1/4})$ scale and stay within the autocorrelation / Fourier kernel."

§1.5: "The post-2020 Sidon-bound work of Balogh–Füredi–Roy [...] and Carter–Hunter–O'Bryant [...] sharpens Lindström's Fourier argument within the $\rss$-kernel, and so does not address gap moments as $|S|$-controllers."

Good — the recent work is acknowledged, and the position is clear: those papers tighten the *Fourier* route, this paper analyses a *different* (gap) route and shows it cannot match even the older bound.

**Mild weakness**: The Carter–Hunter–O'Bryant title (arXiv 2310.20032) is "On the diameter of finite Sidon sets" — diameter / span is in fact a *gap-related* quantity (it's `s_k - s_1 = σ`). The paper should explicitly distinguish "diameter as analysed in [CarterHunterOBryant2023]" from "gap moments". Currently the paper says "stay within the autocorrelation / Fourier kernel", which may be a slight overreach — diameter results often use Fourier *but* are statements about an order-sensitive quantity. A reviewer familiar with the CHO paper may object. Suggest adding one sentence: "Their diameter / span analysis uses Fourier energies of $\widehat{1_S}$ rather than gap-sequence statistics directly; the gap-moment quantity $M_2$ studied here does not appear in [CHO]."

### Sidon (1932) and Bose–Chowla (1962), Singer (1938)

**Finding: All present and used at the right level (foundational citations).**

### Tao–Vu 2006, Bloom–Sisask 2020, Ortega–Prendiville 2021

**Finding: All cited correctly as autocorrelation-kernel references contrasted with the gap-moment object.**

§3.4 explicitly does the comparison: equation (3.6) (`eq:two-moments`) writes side-by-side the autocorrelation moment and the gap moment, with the explicit inequality between them. This is the right move and forecloses the "you're just rediscovering $\sum_d r(d) d^{2r}$" objection.

### Skiena–Smith–Lemke 1990, Grimm–Baake 2007 (turnpike / crystallography)

**Finding: Cited as related-but-distinct (algorithmic, not invariant-construction).**

§1.5 distinguishes the turnpike / homometric-pair literature ("concerned with the *algorithmic* ambiguity inherent in $\rss$, not with positive distinguishing invariants of the order-sensitive type considered here.") Good — this pre-empts the most likely "crystallography people already knew this" critique.

### O'Bryant 2004 annotated bibliography

**Finding: Cited as the standard survey.**

Good — this is the obligatory reference for Sidon-area papers and shows the author is in dialogue with the literature.

### Overall positioning verdict

Positioning is well-executed. The paper carefully distinguishes:
1. **What's old**: the pair (A, B) — Bloom–Golomb 1977.
2. **What's new on it**: the $M_2$ / $m_6$ / $m_8$ / $G_k$ discrepancy computation.
3. **What's elementary**: the negative theorem's proof (one-line C-S + gap distinctness).
4. **What's the contribution**: the *combination* — escape from autocorrelation **paired with** structural weakness, plus the proposed naming.

This is honest positioning. The only structural risk is the title's overstated reach (Lindström vs. Erdős–Turán), which I flag in §1 above.

---

## 4. Razborov–Rudich / Aaronson–Wigderson framing — appropriate?

### Finding: Appropriately modest, but the comparison still risks distraction.

§1.6 (line 256–264):

> "The naming is modest: we do *not* claim a Razborov–Rudich-style barrier in the sense of [RazborovRudich1997] or the relativisation surveys of Aaronson–Wigderson [AaronsonWigderson2008]. We claim only that the structure of Sidon's $B_2$ condition, when transferred into gap-sequence language, is too weak to give upper bounds matching even Erdős–Turán..."

§6.2 (line 1051–1059):

> "We propose this naming modestly. The failure mode is *not* a Razborov–Rudich-style structural barrier [RazborovRudich1997] in the complexity-theoretic sense: it does not assert that all techniques in some natural class must fail, only that a specific and natural family of inequalities does. Compared with the relativisation surveys of Aaronson–Wigderson [AaronsonWigderson2008], the analogy is at most that both record a class of proof techniques whose limitations are intrinsic to the language they use, rather than to the underlying conjecture's difficulty."

The disclaimers are appropriately strong. The framing is no longer overreaching.

**Mild concern**: An *Integers* reviewer is unlikely to know the Razborov–Rudich / relativization literature in detail, and the analogy may feel like decoration rather than content. The Aaronson–Wigderson citation in particular pulls the reader into complexity theory for a Sidon-set paper, which is jarring.

**Suggestion**: Consider whether the Razborov–Rudich / Aaronson–Wigderson paragraph in §6.2 adds value. The paper's content is fully Sidon-area; the cross-disciplinary comparison risks being filed under "decorative analogy from a different field." If retained, keep both disclaimers (you have them — good). If trimmed, drop Aaronson–Wigderson first (it's a stretch; Razborov–Rudich is the closer analogy and is cited fairly).

**Tactical**: For an *Integers* submission, I would *retain* both as written. The disclaimers do real work — they pre-empt the predictable "are you claiming a barrier?" objection. The Razborov–Rudich comparison is rhetorically useful even if not technically deep.

---

## 5. Bose–Chowla numerics — illustration vs. contribution?

### Finding: Correctly positioned as illustration, not contribution.

§5 ("Bose–Chowla numerics") opens at line 760 and runs to ~894. The framing:

- Table 1 (`tab:BC-M2`) is captioned as numerical computation.
- Proposition 5.5 (`prop:asymptotic-regime`) explicitly states the regime is "consistent with the heuristic $M_2 = \Theta(N^{3/2})$ with constant in $[1, 2]$" — heuristic, not theorem.
- The Remark following (line 875) clarifies: "We emphasise that Proposition~\ref{prop:asymptotic-regime} is specific to Bose–Chowla. ... the Bose–Chowla regime $M_2 \asymp N^{3/2}$ is *not* a Sidon-universal upper bound and cannot be used as the (U)-input in Theorem~\ref{thm:M2-failure}."

This is the right framing: the numerics *illustrate* the régime, they do *not* contribute to the negative theorem (which is unconditional and doesn't need them). The Mian–Chowla-plus-outlier construction in Lemma 4.6 is what supplies the negative-theorem teeth; Bose–Chowla supplies the "what does it look like on the standard construction" illustration.

**Mild structural concern**: Table 1's data shows the ratio $M_2 / N^{3/2}$ fluctuating in $[0.68, 1.77]$ — a 2.6x spread over 10 primes. This is described as "no monotone trend" and "rough working value of $1.6$ for $p \ge 11$". An honest reviewer may find the "$1.6$" in the title of §5 a bit aggressive given the spread:

> "Bose–Chowla numerics: $M_2$ saturates at $\asymp 1.6\,N^{3/2}$"

The fluctuation $[0.68, 1.77]$ does not robustly support "$\asymp 1.6$" as a section title. I'd weaken to "Bose–Chowla numerics: $M_2 = \Theta(N^{3/2})$" or to "Bose–Chowla numerics: $M_2$ scales as $N^{3/2}$" and put the "$1.6$" only in the body where the fluctuation is honestly discussed.

**Action**: Adjust §5 title to reflect the actual confidence in the constant.

---

## 6. Discussion ≤ 1.5 pages?

### Finding: Borderline — measured by source lines, OK; measured by what's said, slightly long.

§6 (Discussion) runs from line 991 to ~1102 in source = ~111 lines (~8.8% of 1261 total lines). PDF is 17 pages. Discussion is ~1.5 pages — *at* the limit, not over it.

**Content audit of §6**:
- §6.1 (What the theorem says / does not say) — necessary, 32 lines of source, ~0.5 pages. Keep.
- §6.2 (Order-sensitive failure mode + naming + Razborov–Rudich) — substantive, 40 lines, ~0.6 pages. Keep.
- §6.3 (Generalisation beyond $M_2$, including Conjecture 6.10) — 35 lines, ~0.5 pages. *This is borderline*: it discusses three further invariants ($D(S)$, $G_k$, $R(S)$) that the paper explicitly *has not analysed*, and floats a conjecture about polynomial-in-gap invariants. The conjecture is the paper's outward-looking statement, so it has value, but it could be tightened.

**Suggestion**: Tighten §6.3. Currently it lists three unanalysed invariants in two sentences, then states the conjecture. The list of three doesn't earn its keep — drop "the gap distribution $G_k$ itself, and the order-rank $R(S) := \sum_i i\,s_i$" and keep only $D(S)$ (the discrepancy), which is the most natural extension. This saves ~5 lines and tightens the section.

**Verdict on length**: ≤ 1.5 pages is achievable; with the §6.3 trim, comfortably ≤ 1.5 pages.

---

## 7. Open questions — precise (not pious)?

### Finding: Mostly precise; one is borderline pious.

§7 contains four questions:

- **Question 7.1** (`q:joint`): "Can a combined size bound using both $M_2$ and $\rss$ ... yield $|S| \le \sqrt N + o(N^{1/4})$?" — Precise target. Good.
- **Question 7.2** (`q:other-BG`): "For other choices of $(u, v)$ giving Sidon pairs, how does the $M_2$ discrepancy $|M_2(R(u, v)) - M_2(S(u, v))|$ scale, and does it ever vanish?" — Precise, computable, well-posed. Good.
- **Question 7.3** (`q:BC-constant`): "Does $M_2(S_{\mathrm{BC}}(p)) / N^{3/2}$ converge to a specific constant as $p \to \infty$?" — Precise. Good.
- **Question 7.4** (`q:conjecture-formal`): "Is Conjecture~\ref{conj:order-sensitive-failure} provable, perhaps under a precise formalisation of 'polynomial-in-gap-sequence Sidon invariant' or 'without joint use of $\rss$'?" — **This is the borderline-pious one**. It's asking the reader to first formalise the question and then prove the conjecture. That's two open questions stacked. The conjecture itself is loose ("polynomial in the gap sequence ... with coefficients independent of the enumeration"), and the question acknowledges this.

**Suggestion**: Tighten Question 7.4 to one of:
(a) A precise sub-question: "Does the polynomial-in-gaps Sidon-invariant family of degree at most $D$ admit a size bound matching Lindström's $\sqrt N + O(N^{1/4})$ for any fixed $D$?"
(b) A formalisation challenge alone: "Formulate Conjecture 6.10 in a sufficiently precise way (e.g., via a fixed inequality template) that the rejection of all bounds in that template can be proved or disproved by polynomial computation."

Either is more precise than the current ask. Currently the question reads as "is there a way to make this rigorous, and if so, can you do it?" which is the pious form.

**Strength**: Questions 7.1–7.3 are excellent — concrete, computable, each comes with a heuristic prediction the author has thought through. The paper passes the "would-I-pursue-this" test on those.

---

## 8. Submission venue

### Recommended: **Integers** (Electronic Journal of Combinatorial Number Theory)

`meta.md` recommends Integers; I concur. Reasons:

1. **Precedent**: Cilleruelo's "Gaps in dense Sidon sets" (*Integers* 0 (2000), A11) is the closest prior-art paper, same journal. Symmetry.
2. **Length**: 17 pages is a comfortable *Integers* fit; the journal accepts short notes and longer pieces.
3. **Editorial culture**: *Integers* welcomes negative results and "structural exposition" papers; this paper is both.
4. **Audience**: The MSC codes 11B83 / 11B30 / 11N69 align with the *Integers* readership.

### Backup venues, in order:

1. **Electronic J. Combinatorics (EJC)** — competitive but feasible. EJC tends to want a sharper positive result; this paper's negative result + naming-convention angle is a soft fit.
2. **Discrete Mathematics** — possible but slow; the paper's modest length and elementary proof may make it feel under-substantial to DM referees.
3. **Australasian J. Combinatorics or J. Integer Seq.** — fallback options if both above reject.

**Do not target**: *Combinatorica*, *J. London Math. Soc.*, *Adv. Math.* — the elementary nature and modest contribution would not survive their bar.

**Submission strategy**: As `meta.md` says, arXiv preprint first (math.CO + math.NT cross-list), then *Integers*. Strong fit.

---

## 9. Top-3 reviewer objections and preemption analysis

### Objection #1: "This is folklore / one-line Cauchy–Schwarz, not a research contribution."

**Likelihood**: High. Every *Integers* referee will sniff at this.

**Current preemption**:
- §4 opening (line 529–540) explicitly says "the argument is elementary ... the point of Theorem 4.7 is not technical novelty but structural inevitability."
- §1 abstract closes with "diagnostic label for the systematic exploration of additive-combinatorial invariants on Sidon sets" — naming the contribution explicitly.
- §6.2 frames the proposed name modestly.

**Quality of preemption**: Good. The author has done the work — they eat the criticism head-on and reframe it as the content.

**Residual risk**: A hard-nosed referee may still say "naming a known folklore observation does not constitute a publication." The defence relies on:
(a) the first explicit *computation* of $M_2$, $m_6$, $m_8$ on the Bloom–Golomb pair (Theorem 3.1) being non-trivial in attribution-credit terms;
(b) the negative theorem (4.7) being unconditional and addressing the natural follow-up to the gap-discrepancy observation;
(c) the named failure mode being a useful diagnostic.

Items (a) and (b) are real. Item (c) is a matter of taste. The paper's survival rate depends on (a)+(b) being sufficient for the referee.

**Suggested additional preemption**: In §1.4 or in the abstract, explicitly say something like "We are not aware of any prior publication that records the $M_2$ discrepancy on a homometric Sidon pair." This is a stronger novelty claim than the current "appears never to have been recorded" (line 137), and it makes the attribution-credit point sharper.

### Objection #2: "The negative theorem proves only weaker-than-Erdős–Turán; what about the Lindström régime, which is the actual frontier?"

**Likelihood**: High. The title invites this question.

**Current preemption**:
- §1.4 (the negative theorem statement) is honest: "yields at best $k \le (3N^2)^{1/3} = O(N^{2/3})$, strictly weaker than the Erdős–Turán bound."
- §6.1 acknowledges that the theorem is narrow: "It does not preclude: joint use of $M_2$ and $\rss$ ... construction-dependent bounds ... refined Fourier methods."
- Question 7.1 explicitly asks whether joint $M_2 + \rss$ can reach Lindström.

**Quality of preemption**: Decent on substance, but the **title misleads**. "cannot match Lindström" suggests the theorem proves *can-not-match-Lindström*, when in fact what's proved is *cannot-match-Erdős–Turán-via-pure-gap-moments* (which is a stronger / different statement). A referee will catch this.

**Action**: Title change. Either:
- "an order-sensitive escape from autocorrelation that does not match Erdős–Turán"
- "an order-sensitive escape from autocorrelation that cannot recover Erdős–Turán"

The current title is the second-most-common gloss "cannot match Lindström" which is the **upper-bound frontier of the area**, not what's proved. Fixing this avoids 80% of this objection.

### Objection #3: "The Bose–Chowla constant $\approx 1.6$ is not robust — the table shows $[0.68, 1.77]$ fluctuation. Are you over-claiming a constant?"

**Likelihood**: Medium. A numerically-attentive referee will notice the spread.

**Current preemption**:
- §5.3 (line 833–847) honestly discusses the fluctuation: "the empirical ratio $M_2 / N^{3/2}$ fluctuates in the range $[0.68, 1.77]$ over the surveyed primes, with no monotone trend."
- The mean is given (1.32), and the "$1.6$" is qualified as a "rough working value ... for the primes $p \ge 11$".
- Proposition 5.5 phrases the asymptotic regime carefully as "consistent with the heuristic $M_2 = \Theta(N^{3/2})$ with constant in $[1, 2]$" — bracketed, not pinpointed.
- Question 7.3 explicitly leaves the convergence question open.

**Quality of preemption**: Good in body; the title of §5 is too aggressive.

**Action**: Soften §5 section title from "$M_2$ saturates at $\asymp 1.6\,N^{3/2}$" to "$M_2$ scales as $N^{3/2}$" or "$M_2 = \Theta(N^{3/2})$" (avoid the specific constant in the section header).

---

## 10. Misc. structural observations

- **Title length**: Current title ("Gap-sequence invariants of Sidon sets: an order-sensitive escape from autocorrelation that cannot match Lindström") is 16 words / 102 chars. *Integers* tolerates long titles. Fine, modulo the Lindström/Erdős–Turán issue.
- **Abstract length**: ~340 words. On the long side for *Integers*; could be trimmed to ~250 by combining the "first contribution" and "second contribution" sentences. Not blocking.
- **§1 has 8 subsections**. This is a lot for an introduction of a 17-page paper. The §1.6 "Order-sensitive failure mode" + §1.5 "Position relative to prior work" + §1.7 "Structure" overlap with §6 (Discussion) and could be condensed. Consider merging §1.5 and §1.6.
- **Companion-paper reference `[PaperA]`**: Cited (lines 240–246, 506–513). The `meta.md` notes this needs verification before submission. The reference reads as "manuscript in preparation" — *Integers* allows this, but the editor may ask for an arXiv identifier if Paper A is available.
- **Reproducibility**: §3.2 proof (Remark 5.7, `rem:reproducibility`) says the script is "available from the author". For modern *Integers* practice, including it as supplementary materials or an arXiv ancillary file is now standard. Worth adding.
- **Bibliography**: 18 entries. Three are preprints (arXiv numbers given). Good practice; replace with journal references where the preprints have been published since (Balogh–Füredi–Roy may now be in JCTA or similar — worth a quick check).

---

## 11. Specific structural micro-recommendations

1. **Title**: Change "cannot match Lindström" → "cannot match Erdős–Turán" (or "cannot recover Erdős–Turán" or "yields $O(N^{2/3})$").
2. **§5 title**: Drop "$\asymp 1.6$" — replace with "$\Theta(N^{3/2})$" or "scales as $N^{3/2}$".
3. **§6.3**: Trim from three further invariants ($D(S)$, $G_k$, $R(S)$) to one ($D(S)$).
4. **Question 7.4**: Sharpen to one precise sub-question or formalisation challenge.
5. **§1 abstract**: Add explicit novelty claim sentence: "We are not aware of any prior publication recording an $M_2$ (or $m_{2r}$ for $r \ge 3$) discrepancy on a homometric Sidon pair."
6. **§1.5 vs §1.6**: Consider merging "Position relative to prior work" and "An order-sensitive failure mode" — they overlap.
7. **CHO 2023 distinction**: Add one sentence distinguishing diameter (CHO) from gap-moments (this paper).
8. **Reproducibility**: Either include `verify_numerics.py` as Appendix A or commit to providing it as arXiv ancillary file.

---

## 12. What is NOT in scope for this review

- Mathematical correctness of proofs (R1's domain).
- Format / terminology / LaTeX issues (R2's domain).
- Reference / strategic choice (R4's domain), except where positioning crosses with reference choice.

---

## Recommendation

**Minor revision.**

Structural soundness is strong. The seven micro-recommendations above are quick fixes (mostly a paragraph or sentence each); after addressing them, the paper is ready for *Integers* submission. The single most-important fix is the **title's Lindström → Erdős–Turán correction** — this is a truth-in-advertising issue that any careful referee will catch and that takes one sentence to fix.

The contribution is real (first explicit $M_2$/$m_6$/$m_8$ computation on a 49-year-old pair; unconditional negative theorem; useful diagnostic naming); the framing is honest; the venue fit is good; the prior-art positioning is careful; the folklore preemption is well-executed.

---

## VERDICT

**Minor revision** — recommend acceptance at *Integers* after the seven micro-fixes (notably the title correction and §5 section-title softening). Structure, positioning, and framing all pass. The paper is well-aimed and well-bounded for its target venue.
