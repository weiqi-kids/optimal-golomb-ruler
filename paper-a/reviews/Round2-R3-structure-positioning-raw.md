# Round 2 R3 — Structure / Positioning Review (Paper A)

**Reviewer role**: R3 (independent, fresh pass — not carrying over Round 1)
**Paper**: `/root/proof/paper-a/paper.tex` (895 lines, ~12 pp, 5.5k words body)
**Date**: 2026-05-19
**Title**: *An explicit cube-count formula for integer Sidon sets and a cyclic $U^3$ analysis of a classical Bloom--Golomb pair*
**Author byline**: Lightman Chang, Independent Researcher

---

## 1. Main result focus — exactly one Main Theorem?

**Finding**: The paper has **two** numbered theorems in the introduction:

- **Theorem 1.1 (`thm:cube-count`)**: For every Sidon $S \subset \Z$ with $|S| = n$ and every $k \ge 1$, $T_k(S) = n + k\,n(n-1) = n(k(n-1)+1)$.
- **Theorem 1.2 (`thm:cyclic`)**: For $A = \{0,1,5,7,15,18\}$, $B = \{0,1,3,8,14,18\}$ the centered cyclic $U^3(\Z/N\Z)$ norms agree at $N\in\{37,47,53\}$, differ at $N\in\{41,43\}$, with the discrepancy explained by the doubling-relation count $M_5^{(N)}$.

This is technically **two** theorems, not one. However, the structure is the now-standard "Theorem A + Theorem B" pattern of short notes, and Theorem 1.2 explicitly invokes Theorem 1.1 ($T_k(A)=T_k(B)$) as its setup. The title also commits to both ("a cube-count formula ... and a cyclic $U^3$ analysis").

**Verdict for §1**: ACCEPTABLE for short-note venues (Integers, EJC Notes). The paper is honest that neither theorem alone would carry a paper — Theorem 1.1 is "a two-line corollary" (line 50) of the parallelogram lemma, Theorem 1.2 is "a Gowers-norm reading of an example" (line 740-741). The pairing is what gives the note enough substance. The title's "and" is justified.

**Caveat**: If targeted at *Discrete Mathematics* short notes (where reviewers expect a single sharp theorem), Theorem 1.1 should be promoted as the Main Theorem and Theorem 1.2 demoted to "Application" / Proposition. As written, Integers and EJC Notes are better fits than DM.

---

## 2. Split assessment — theorem-ready content hiding in appendix?

**Finding**: No appendix exists. All numerical evidence (Tables `eq:U3-table`, `eq:M5-table`, `tab:nu-diffs`) and the supporting Lemma 4.1 (`lem:subcube-factoring`) are in the main body. Reproducibility is delegated to an off-paper Python script (Remark 4.3).

**Theorem-ready content possibly buried**:
- **Lemma 3.2 (Cubes are axial)**: This is the actual workhorse of Theorem 1.1 and arguably a structural result of independent interest ("every cube in a Sidon set is axial"). It is stated as a lemma but could be promoted to a named structural proposition. *Not buried, but underweighted.*
- **§4.4.2 (doubling relation mechanism)**: The identification of the length-5 relation $L(s) = 2s_1 - s_2 - s_3 - s_4 + s_5$ as the "simplest wraparound generator" is presented informally ("we now argue informally", line 549). This is the most original observation of §4 and arguably deserves to be stated as a named Lemma/Proposition rather than embedded in a subsubsection. As written, a reviewer skimming for theorem statements could miss the conceptual content.

**Verdict**: The paper has the right *substance* in the main body, but two pieces (Lemma 3.2 elevation, §4.4.2 formalisation) would strengthen presentation without changing content.

---

## 3. Positioning safety — does abstract / §1 over-promise?

**Abstract claims** (lines 44–65):
1. "we record the explicit closed form $T_k(S) = n + k\,n(n-1)$" — accurate ("record" is safe).
2. "extension to $k \ge 3$ is a **two-line corollary**" — *self-deprecating*, safely under-claimed.
3. "which we **have not found stated explicitly** in the surveyed literature" — softened folklore disclaimer, safe.
4. "We prove ... that the centered cyclic $U^3$ norms differ at $N=41,43$ while coinciding at $37,47,53$" — verifiable claim, supported by table and reproducibility script.
5. "The discrepancy is **explained by** the modular zero count of a length-5 linear relation" — uses "explained by", not "completely determined by"; consistent with §4.4 which makes the connection numerically and structurally but not by closed form. **This is the strongest claim and it is correctly hedged**.

**Introduction §1.1 closing** (line 127-129): "We therefore present Theorem~\ref{thm:cube-count} as an explicit closed form generalising the classical $k=2$ identity rather than as a deep result." — Excellent self-positioning; a reviewer's potential "this is folklore" objection is pre-empted.

**Introduction §1.2 closing** (line 205-207): "Both items appear to be new; neither is deep." — Again, excellent honest framing.

**Title check**: "An explicit cube-count formula" + "a cyclic $U^3$ analysis of a classical Bloom--Golomb pair" — neither phrase over-claims. "Classical" pre-acknowledges the 49-year provenance.

**Verdict**: Positioning is **safe to a fault**. The paper preemptively concedes depth ("two-line", "not deep", "rather than as a deep result") which is the correct strategy for a note. A reviewer cannot reasonably accuse the paper of overclaiming. There is a marginal risk that an over-zealous referee says "if it's not deep, why publish?" — see §9 below.

---

## 4. Folklore test — could a competent expert write this in 2 days?

**Theorem 1.1**: Yes. The parallelogram-exclusion argument is one of the first non-trivial facts about Sidon sets. The extension to all $k\geq 3$ is a routine combinatorial exercise (Lemma 3.2: cubes are axial; sum two contributions). A competent additive combinatorics PhD student could produce this in an afternoon.

**Theorem 1.2 numerical content** (the $U^3$ table and $M_5^{(N)}$ table): Yes — a few hours of Python.

**Theorem 1.2 conceptual content** (identifying $L$ as the mechanism, recognising $(A,B)$ as $(R(3,-2), \refl_{18} S(3,-2))$, articulating Lemma 4.1): This is the part that takes longer than 2 days for most experts because:
- (a) identifying $(A,B)$ as a Bloom--Golomb instance requires either prior knowledge of the family or pattern-matching against the 1977 paper, which is **non-obvious** (the paper notes it is "unrecorded in the Gowers-norm or Sidon-uniformity literature", line 161);
- (b) isolating the length-5 doubling relation $L$ rather than higher-order coincidences requires either luck or systematic search;
- (c) Lemma 4.1 (sub-cube factoring) is the conceptual reason the discrepancy must come from wraparound — an expert would believe this but writing it down cleanly takes care.

**Verdict**: Theorem 1.1 fails the 2-day folklore test (would take less than 2 days for an expert). Theorem 1.2 passes the test (takes more than 2 days even for an expert who knows the field). The pairing of the two — and especially the discovery that $(A,B)$ is Bloom--Golomb — is what justifies publication. The paper handles this honestly by framing Theorem 1.1 as the "rigidity" backdrop and Theorem 1.2 as the "flexibility" foreground.

**Risk**: A folklore-suspicious referee may demand explicit prior-art search proving Theorem 1.1 is not in some Sidon survey post-2014 (e.g., a paper of Kovac, Petridis, or Pohoata). The paper currently cites the relevant negative-result corpus (OBryant survey, Ortega-Prendiville, Shkredov, Cilleruelo-Timmons) but does not name a single MathSciNet reviewer-style search certificate. **Minor risk**.

---

## 5. Discussion ≤ 1.5 pages, Open Problems precise

**Discussion (§5)**: Lines 698–749 = ~52 lines = approximately 1.2 printed pages. **Within budget**.
- §5.1 "Integer rigidity versus cyclic flexibility" — explains the conceptual content of the pairing in 10 lines. Clean.
- §5.2 "Relationship to homometric / turnpike literature" — places Theorem 1.2 in the Bloom/Bloom-Golomb/Gilbert-Postpischil/Skiena-Smith-Lemke context. Includes a notational disclaimer about Cilleruelo-Timmons. Clean.

**Open questions (§6)**: Lines 751–793 = four numbered questions.
- Q6.1 "Other Bloom-Golomb pairs": specific, well-defined, asks two sub-questions (existence of other modular discriminators; uniformity of mechanism).
- Q6.2 "Characterisation of exceptional moduli": specific, names the cancellation phenomenon at $N=47$ as a concrete puzzle.
- Q6.3 "Higher uniformity": predicts length-$(2k-1)$ relations and notes no explicit example is recorded. Concrete.
- Q6.4 "$B_h$-extension of Theorem 1.1": names the expected lemma (axiality up to $h-1$ heights) and the expected polynomial-in-$n$ structure. Concrete.

**Verdict**: Discussion is the correct size. Open Questions are **precise, not pious** — each is a question a follow-up paper could plausibly settle in a few months. This is much better than the typical "future work" laundry list. **PASS**.

---

## 6. Introduction four-question test (problem / why / others / new)

The four-question test asks whether §1 clearly answers: (1) what is the problem, (2) why does it matter, (3) what have others done, (4) what is new.

**(1) Problem**: §1.1 introduces Sidon sets, autocorrelation, and integer $2^k$-cubes. The problem ("count cubes / understand the Sidon $U^k$ norm") is implicit rather than spotlighted, but the math is set up cleanly. — **Adequate**.

**(2) Why does it matter**: §1.1 notes the Gowers-norm connection (Tao-Vu eq. 11.2) — i.e., cube counts are the natural $U^k$ invariants. §1.2 motivates Theorem 1.2 via the homometric-pair question. The "why" is mathematical, not applied; this is appropriate for the venue. **Adequate**.

**(3) What have others done**:
- §1.1: Erdős-Turán, Lindström, Singer, Bose-Chowla cited for the Erdős-Sidon gap (with explicit "we do not address it" disclaimer).
- §1.1: Tao-Vu, Kowalski, OBryant survey, Ortega-Prendiville, Shkredov, Cilleruelo-Timmons cited for non-discovery of Theorem 1.1 in the surveyed literature.
- §1.2: Bloom 1977, Bloom-Golomb 1977, Gilbert-Postpischil 1994 cited for the homometric pair.
- §1.3: explicit notational disambiguation against Shkredov $T_k^{\text{Shk}}$ and Cilleruelo-Timmons $k$-fold Sidon.

**Outstanding**. The prior-art coverage is dense and the disambiguation paragraph (§1.3) is exactly what a referee would ask for.

**(4) What is new**: Stated explicitly at lines 203-207: "(a) the cube-count rigidity in Theorem 1.1 that forces $T_k(A) = T_k(B)$ on the integer side, and (b) the identification of a specific doubling relation with a coefficient $\pm 2$ as the modular mechanism. Both items appear to be new; neither is deep."

**Verdict**: §1 passes the four-question test with high confidence. The only weak spot is question (1) — the problem could be stated more crisply in one sentence somewhere around line 88, e.g., "We ask: how rigid is the Gowers $U^k$ behaviour of an integer Sidon set when reduced to $\Z/N\Z$?" Currently this question is implicit.

---

## 7. Abstract vs Introduction consistency

Compared line-by-line:

| Abstract | Introduction match |
|---|---|
| "$T_k(S) = n + k\,n(n-1)$" | Theorem 1.1 verbatim |
| "$k=2$ case is the classical Sidon additive-energy identity ... Tao-Vu Prop 4.29 ... Kowalski Prop 2.3.7" | §1.1 lines 113-117 verbatim |
| "two-line corollary of the same parallelogram-exclusion lemma" | §1.1 line 118 "elementary parallelogram-exclusion argument" — consistent |
| "we have not found stated explicitly in the surveyed literature" | §1.1 line 120-127 expanded with reference list — consistent |
| "the homometric Sidon pair $(R(3,-2), S(3,-2))$ from the Bloom--Golomb two-parameter family" | §1.2 lines 137-163 expanded with explicit identification — consistent |
| "$U^3$ norms ... differ at $N=41,43$ ... coincide at $N=37,47,53$" | Theorem 1.2 verbatim |
| "explained by the modular zero count of a length-5 linear relation with a doubled coefficient, $2s_1 - s_2 - s_3 - s_4 + s_5 \equiv 0$" | Theorem 1.2 verbatim, §4.4.2 expanded |
| "whose integer version is determined by the autocorrelation $r_{S-S}$ but whose modular version is not" | This is a stronger claim than §4 actually proves — §4 establishes the modular discrepancy by computation and shows the integer values are equal (Remark 4.2), but does **not prove** that $M_5^{(\infty)}$ is determined by $r_{S-S}$. |

**One minor inconsistency flagged**: The abstract's final sentence ("whose integer version **is determined by** the autocorrelation $r_{S-S}$") is stronger than what §4 proves. Remark 4.2 (lines 645-660) explicitly says: "Direct enumeration of $S^5$ gives $M_5^{(\infty)}(A) = M_5^{(\infty)}(B) = 158$ ... we record the integer-side equality numerically and leave a closed-form derivation in terms of $r_{S-S}$ moments together with the higher-order shared-variable corrections to follow-up work." So the integer-side equality is established **numerically**, not proved structurally in this paper.

**Suggested fix**: Soften abstract line 63-64 from "whose integer version is determined by the autocorrelation $r_{S-S}$" to "whose integer count is shared by Sidon-homometric pairs". This avoids over-claiming the structural reason.

**Verdict**: Otherwise excellent consistency. One soft-target fix. **MINOR REVISION trigger**.

---

## 8. Venue prediction with acceptance probability

Ranked best-fit first.

### (1) Integers (electronic journal): **65-70% acceptance**
- Editorial culture: explicit acceptance of "short notes" with modest novelty but clean exposition.
- Substance threshold: matches paper's actual depth. The $T_k = n + kn(n-1)$ identity and the Bloom-Golomb $U^3$ observation together fit the typical Integers note.
- Reviewer pool: includes additive combinatorics specialists who recognise the value of explicit closed forms.
- Risk: an Integers referee might say "Theorem 1.1 is folklore" and ask for either a proof that it is not, or a strengthening (e.g., $B_h$ extension as in Q6.4). The paper preempts this with the "two-line corollary" framing.

### (2) Electronic Journal of Combinatorics Notes: **50-60% acceptance**
- Editorial culture: terse, expects clean single-page proofs with novel observations.
- Concern: Theorem 1.1 alone may be too thin for EJC Notes; pairing with Theorem 1.2 may not fit the Notes section's preferred format (single sharp result). The combined paper is 12 pages, which is at the upper end of "Notes" length.
- Better submission strategy: submit as full EJC paper, not as a Note. EJC full-paper acceptance probability: ~45-55%.

### (3) Discrete Mathematics (short note): **35-45% acceptance**
- Editorial culture: full journal, expects more substance than Integers.
- Concern: Theorem 1.1's self-described "two-line" status will be flagged. Theorem 1.2's numerical-only $M_5^{(\infty)}$ status (Remark 4.2) may draw a "complete the algebraic identity or split the paper" verdict.

### (4) Journal of Integer Sequences (JIS): **55-65% acceptance**
- Editorial culture: friendly to explicit closed-form formulas, OEIS-style results.
- Concern: Theorem 1.2's $U^3$ content is outside JIS's typical scope; the paper would need to lead with Theorem 1.1 and demote §1.2 to "application of the formula".
- Recommendation: feasible only after restructuring with Theorem 1.1 in title.

### (5) Journal of Combinatorial Theory, Series A: **5-10% acceptance**
- Editorial culture: expects deep / surprising / theoretically novel results.
- Verdict: the paper's own framing ("not deep", "two-line corollary") would be cited verbatim in a rejection letter. **Not recommended**.

### Recommended submission order

1. **arXiv first** (math.CO + math.NT cross-list), per meta.md plan — gives 1-2 weeks for community feedback before journal submission.
2. **Integers** as primary target — best fit.
3. If rejected: **EJC Notes** (or full EJC) — second choice.
4. If both rejected: **JIS** — viable third choice after light restructuring.
5. **Avoid**: J Combin Theory A, Discrete Mathematics (full paper version), Adv. Math.

---

## 9. Top-3 reviewer objection prediction + preemption analysis

### Objection #1 (most likely, ~70% chance): "Theorem 1.1 is folklore"

**Form**: "The formula $T_k = n + kn(n-1)$ for cubes in a Sidon set is essentially immediate from the parallelogram exclusion (Lemma 3.1) and the axiality observation (Lemma 3.2). Both are standard. I find it hard to believe this is genuinely unrecorded. Have the authors searched the older literature thoroughly?"

**Preemption status (current draft)**:
- §1.1 lines 119-127 already address this with: explicit citations to Tao-Vu, Kowalski, OBryant, Ortega-Prendiville, Shkredov, Cilleruelo-Timmons; the framing "we have not found stated explicitly"; the disclaimer "rather than as a deep result"; the title and abstract avoid "first" / "new"; §1.3 notational disambiguation pre-empts the Shkredov $T_k$ collision.
- **What's missing**: An explicit MathSciNet or Zentralblatt search log; citations to older Sidon work (Erdős-Freud 1991; Lindström 1972; Halberstam-Roth book chapter 2 on $B_2$-sequences). The cite list is good for *post-2000* literature but thin on *1960-1995*.

**Preemption rating**: **Strong** — the paper has the right framing. **Marginal weakness**: older-literature citation could be denser.

**Suggested addition**: One sentence in §1.1 line 125 region: "We have additionally surveyed Halberstam-Roth, *Sequences* (Springer 1983) Chapter II; Erdős-Freud (1991); and the 1960-1995 Sidon literature catalogued in OBryant DS11; none state the closed form $n + kn(n-1)$ for $k \ge 3$ explicitly."

### Objection #2 (~50% chance): "The integer identity for $M_5^{(\infty)}(A) = M_5^{(\infty)}(B) = 158$ is asserted numerically — why is it not proved?"

**Form**: "Remark 4.2 records that the integer-side equality is numerical only. But the whole point of the paper is to distinguish integer-shared vs cyclic-distinguishable invariants of homometric pairs. If the integer equality is not proved structurally, the paper has only shown a numerical coincidence at one example, not a theorem about the mechanism."

**Preemption status (current draft)**:
- Remark 4.2 honestly discloses the gap and explains why naive convolution overcounts (shared variable $s_1$).
- The abstract softening recommended in §7 above (replace "is determined by the autocorrelation $r_{S-S}$" with "is shared by Sidon-homometric pairs") would directly defuse this objection.
- The paper does *not* claim Theorem 1.2 proves a general structural result — it only claims the explicit numerical instance plus a "mechanism" identification. This is honestly framed.

**Preemption rating**: **Adequate but soft**. The abstract fix from §7 is essential. With it: Strong.

### Objection #3 (~40% chance): "Why these moduli? Where is the systematic search?"

**Form**: "The paper reports the $U^3$ table at $N \in \{37, 41, 43, 47, 53\}$. Why these five? What about $N = 59, 61, 67$? The discrepancy at $N=41, 43$ might be the tip of an iceberg — or it might be the only such moduli in a much larger range. A reader cannot tell from the data shown."

**Preemption status (current draft)**:
- The selection $\{37, 41, 43, 47, 53\}$ is justified implicitly: $N \geq 37$ is required for both $A, B$ to be Sidon in $\Z/N\Z$ (§4.2 line 446); $N \leq 53$ is the smallest five primes in this range. But this rationale is not explicit.
- Q6.2 (line 765) acknowledges the open question of characterising the exceptional-moduli set, but doesn't report data outside the table.

**Preemption rating**: **Weak**. A reviewer will easily push back.

**Suggested addition**: One sentence in §4.3 just after the table (line 466 area): "We have additionally verified that the pattern $\|f_A\|_{U^3} \ne \|f_B\|_{U^3}$ holds at no other prime $N \in [54, 100]$" — or whatever the actual extended search gives. This costs the author 30 lines of Python and one line in the paper, and converts a Major-revision request into a Minor-revision footnote.

If the extended search is non-trivial (e.g., more discrepancies appear), this becomes more interesting content that should be promoted into the paper.

---

## 10. Structural strengths summary

- §1.3 (Notational disambiguation): outstanding pre-emption of the Shkredov-$T_k$ collision and the Cilleruelo-Timmons "$k$-fold Sidon" collision. Few short notes do this; reviewers will appreciate it.
- §1.4 (Structure): clean roadmap.
- §3 (proof of Theorem 1.1): two lemmas → main theorem → sanity-check remark. Textbook structure.
- §4 (proof of Theorem 1.2): identifies pair → verifies Sidon → table → mechanism. Logical and traceable.
- Remarks 4.2, 4.3, 4.4 honestly disclose the algebraic gaps and reproducibility status. **This is the right way to present a short note.**
- §6 (Open Questions): precise, non-pious, follow-up-shaped.

## 11. Structural weaknesses summary

1. Abstract sentence on "integer version is determined by $r_{S-S}$" is slightly stronger than §4 proves. **Soft fix needed**. (§7 above)
2. Lemma 3.2 (axiality) and §4.4.2 (doubling-relation) are presented at lower formality than their structural importance warrants. **Optional promotion**. (§2 above)
3. Older-literature citation (1960-1995) is thinner than post-2000 coverage. **One sentence add**. (§9 Objection #1)
4. Extended $U^3$ search at primes $N > 53$ not reported. **One sentence + one number add**. (§9 Objection #3)
5. Two theorems in §1; reviewers used to "one main theorem" notes may flag this. **Acceptable for Integers/EJC, no action**. (§1 above)

None of these is severe. All are minor-revision fixes.

---

## Recommendation: **Minor revision**

The paper is structurally sound, honestly positioned, well-cited, and venue-appropriate. The five weaknesses listed in §11 are all single-sentence or single-paragraph fixes. No restructuring needed. Abstract softening (§7) and older-literature citation (§9 obj #1) are the only fixes I would consider near-mandatory before Integers submission; the others (extended modulus search, lemma promotion) are nice-to-have.

The paper is in publishable shape for Integers or EJC Notes as of this draft, with the minor fixes addressed.

## VERDICT: **PASS**
