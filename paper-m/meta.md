# Paper M: Gap-sequence invariants of Sidon sets

**Title**: Gap-sequence invariants of Sidon sets: an order-sensitive escape from autocorrelation that cannot match Erdős–Turán

**Author**: CΛ / Lightman Chang (Independent Researcher, lightman.chang@gmail.com)

**Target venue (recommended)**: **Integers: Electronic Journal of Combinatorial Number Theory**
(Cilleruelo published "Gaps in Dense Sidon Sets" there as Integers 0 (2000), A11, which is the closest prior-art section type.)

**Backup venues**: Electronic Journal of Combinatorics (DS-track); Discrete Mathematics (if main theorem strengthens).

**MSC 2020**: 11B83 (Special sequences), 11B30 (Higher-degree arithmetic combinatorics), 11N69 (Distribution of integers in special arithmetic progressions)

**Submission strategy**: arXiv preprint (math.CO + math.NT cross-list) → Integers submission.

**Phase 2 novelty**: 80% publishable
- 20% folklore (Cauchy–Schwarz + trivial bound combination is elementary)
- 45% generalization-plus-example (Bose–Chowla M_2 numerical table + clean negative theorem)
- 35% genuinely novel (the "order-sensitive Sidon-weakness" framing as a named failure mode)

**Key contributions**:
1. First computation of M_2, m_6, m_8 discrepancy on the 49-year-old Bloom–Golomb 1977 homometric Sidon pair (Theorem 3.1).
2. Negative theorem (Theorem 4.7): gap-distinctness + trivial M_2 ≤ N^2 yields only k = O(N^{2/3}), strictly weaker than Erdős–Turán.
3. Empirical Bose–Chowla M_2 table for p = 3, 5, 7, 11, 13, 17, 19, 23, 29, 31 (Table 1) with saturation M_2 ≈ 1.6 N^{3/2}.
4. Conjecture 7.1 (order-sensitive Sidon-weakness): no polynomial-in-gap invariant alone can match Lindström.

**Theorem 4.7 status**: Fully proved (combining elementary Lemmas in Section 4).
The proof is short and uses only the Sidon distinctness constraint (C1), Cauchy–Schwarz, and an explicit Mian–Chowla-plus-outlier construction. No analytic gaps.

**Cross-references**:
- Shares the (A, B) pair with Paper A (which treats integer cube counts and cyclic U^3 norms — different invariants).
- The "named failure mode" framing aligns with Paper G (if extant) on m_4 factoring through r_{S-S}.

**Stats** (post-Round-2 patch):
- LaTeX file: ~7100 words (including markup)
- PDF: 17 pages, ~371 KB
- Sections: 7 + acknowledgments + bibliography (18 entries)
- Theorems/Propositions: 3 theorems (3.1 escape, 4.7 main, plus Thm 1.1 intro forward-ref), 4 propositions, 8 lemmas, 1 conjecture (7.1)
- Tables: 1 (Bose–Chowla M_2 numerics)
- Numerics verification script: verify_numerics.py (reproduces Theorem 3.1 and Table 1 in exact rational arithmetic)

**What user must add / verify before submission**:
- Decide whether to keep the explicit label "order-sensitive Sidon-weakness" or to use only the descriptive phrasing (matter of taste; Round 2 softened "named failure mode" → "diagnostic label").
- Reproducibility script: include verify_numerics.py inline as Appendix A or attach as supplementary materials.
- Decide whether to fully drop or sharpen the Razborov–Rudich / Aaronson–Wigderson position-comparison paragraph in §7 (currently very modest, as instructed).
- Verify the companion-paper reference (Paper A) is properly named once Paper A is finalised.
- Consider expanding §5.3 (discussion of the numerics) if reviewers ask for more analysis of the constant ≈ 1.6 fluctuation.

**Probability assessment**:
- 70% probability: clean publication-ready as-is (only minor citation polish needed)
- 25% probability: one revision pass needed (likely on the Erdős–Ko citation and/or the conjecture's formal statement)
- 5% probability: the Lemma 4.6 (Mian–Chowla-plus-outlier construction) construction needs an additional small-N check for the (1−o(1)) bound

**Reviewer-anticipated criticisms**:
- "This is folklore." Defence: §5 of the Phase 2 novelty audit; the 70-year tradition works in the autocorrelation kernel, gap moments are unexplored.
- "The conjecture is too strong / vague." Defence: the conjecture is labelled as such (Conjecture 6.1) and Question 7.4 explicitly asks for its formalisation.
- "Bose–Chowla is just one construction." Defence: §3.2 records that the negative theorem (4.4) is unconditional; the numerics only illustrate the regime.
