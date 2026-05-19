# Paper G: 94-Round LLM-Driven Attack on Erdős–Sidon — Case Study

## Title

Adversarial Audit on an LLM-Driven Attack on Erdős–Sidon: A 94-Round Case
Study, Frame-Replication Traps, and Audit-to-Quiescence Failure

## Author

CΛ / Lightman Chang (Independent Researcher, lightman.chang@gmail.com)

## Type

**E** — case study / methodology field report.

This paper is **not** a mathematical research paper. It is an AI4Math case
study reporting one specific 94-round LLM-driven campaign on the
Erdős–Sidon conjecture, the failure modes that the campaign's audit chain
surfaced, and the contrarian position the campaign occupies against the
dominant late-2025 "AlphaEvolve solved 100+ Erdős problems" narrative.

The paper claims **no** mathematical theorem. It claims two named failure
modes (F1'' meta-overcategorization, F1''' frame-replication trap) as
genuinely novel namings within the existing AI4Math failure-mode taxonomy
literature, plus an empirical observation that 24 audit cycles failed to
reach quiescence on an open-conjecture campaign.

## Target Venues (priority order)

1. **arXiv cs.AI + math.HO** (immediate) — claim priority on F1'' and F1'''
   naming before the late-2025 AI4Math methodology wave consolidates.
2. **NeurIPS 2026 MATH-AI workshop** (~September 2026 deadline) — primary
   refereed venue, direct fit alongside BrokenMath, RFMDataset, Hard2Verify.
3. **AITP 2027** (Conference on AI and Theorem Proving) — secondary venue,
   audience overlaps with Buzzard/Lean/mathlib community; paper functions
   as a cautionary tale for that audience.
4. **AAAI 2027 Math Reasoning workshop** — backup venue with broader
   symbolic-reasoning audience.

Not recommended: math venues (Combinatorica, JCTA, Discrete Analysis would
desk-reject — the paper has no theorem); general-AI venues (NeurIPS/ICLR
main track) which would demand quantitative ablation that an n=1 study
cannot supply.

## Submission Strategy

- **Step 1 (NOW):** arXiv preprint within 2 weeks. cs.AI primary, math.HO
  cross-listing. Purpose: claim priority on F1'' / F1''' / audit-to-
  quiescence-failure naming.
- **Step 2:** Monitor 2026 H2 for adjacent case studies and methodology
  papers; incorporate any preempting work into a v2 revision.
- **Step 3:** Submit revised draft to NeurIPS MATH-AI 2026 workshop.
- **Step 4 (optional):** Repackage philosophical content for Synthese or
  Studia Logica if AI4Math venues are saturated.

## Phase 2 Audit Status

- **Phase 2 Novelty Assessment**: ~50% case-study-is-contribution / 35%
  specific failure-mode novel (F1''/F1''' + audit-to-quiescence) / 25%
  AI4Math overlap with Tao AlphaEvolve, BrokenMath, RFMDataset / minimal
  fully-preempted material.
- **Phase 1c-A Substance**: 40% maturity (rich raw artifact, light
  synthesis); this draft is the synthesis.
- **Phase 1c-B Packaging**: implements the RE-FRAME recommendation
  (case study, not framework paper).

## Required Citations (all present in current bibliography)

- Tao AlphaEvolve (arXiv:2511.02864) + Nov/Dec 2025 blog
- AlphaProof Nature
- Davies–Velickovic Nature 2021
- Frieder et al NeurIPS 2023 (arXiv:2301.13867)
- BrokenMath (arXiv:2510.04721)
- Snowballing (arXiv:2305.13534)
- RFMDataset (arXiv:2506.17114)
- Hard2Verify (arXiv:2510.13744)
- CounterMATH (arXiv:2502.10454)
- IterativeAudit (arXiv:2605.12280)
- Vibe-proving (arXiv:2602.18918)
- Lakatos 1976
- Bloom–Golomb 1977
- Bloom–Sisask 2020 (arXiv:2007.03528)
- Razborov–Rudich, Aaronson–Wigderson (the F1'' comparison targets)
- Multi-agent debate (Du et al, arXiv:2305.14325)
- Erdős–Turán 1941, Lindström 1969 (Sidon problem foundations)

## What User Must Decide Before arXiv Submission

- **Artifact release**: full vs anonymised 363-sub-agent transcript.
  Current draft promises release; need decision on level of detail and
  on whether to anonymise the specific sub-agent identifiers.
- **Artifact license**: CC-BY-4.0 recommended.
- **arXiv ID verification**: several cited arXiv IDs are 2026-dated
  (IterativeAudit 2605.12280, Vibe-proving 2602.18918, ReasoningFailures
  2602.06176, SpecGamingLLMs 2604.15149, Hulak–Ramos 2605.03274). User
  should confirm these IDs against arXiv at submission time.
- **Institutional affiliation**: currently "Independent Researcher".
  Adjust if user has affiliation to disclose.
- **Acknowledgements**: currently a placeholder; edit to name actual
  reviewers and correspondents who provided early feedback.

## Sections That Need User Attention

- **§7.4 (Contrarian position)**: verify Tao's Carter-Hunter-O'Bryant
  constant values match the AlphaEvolve paper exactly (1.96365 → 1.952659…).
  These specific numbers are load-bearing for the contrarian framing.
- **§4 ((A,B) counterexample)**: verify the Sidon property and the M_2
  values directly; the §4 verification examples are short and easy to
  re-check, but user should confirm before submission.
- **§3.4 (F1''' frame-replication)**: the seven-sub-agent count
  (W339–W345) is from the campaign log. If the artifact release does
  not include those specific W-files, the citation pattern needs
  adjusting.
- **Bibliography format**: currently \\bibitem-based; some target venues
  (NeurIPS MATH-AI in particular) may require BibTeX with a specific
  .bst style. Convert before submission.

## Compilation

- Compiles cleanly with pdflatex (TeX Live 2023): two passes for cross-
  references.
- Required packages: amsmath, amssymb, amsthm, xcolor, hyperref, geometry,
  url, listings, enumitem. All standard.
- Two minor hyperref Unicode warnings on the Erdős-containing section
  bookmarks; cosmetic only, no impact on PDF rendering.

## PDF Page Count

**15 pages** single-column at 11pt, 1-inch margins. Within the 10–15
page workshop format range.

## Word Count

**~6,218 words** (LaTeX-stripped). Within the 6000–9000 target window
for workshop submissions.

## PDF Size

**281,526 bytes** (~275 KiB).

## Key Novel Contributions Emphasised

1. **F1'' meta-overcategorization** as a named failure mode (with W340
   "third structural barrier" example).
2. **F1''' frame-replication trap** as a named failure mode (with the
   seven-sub-agent O(log log N) Bloom–Sisask fabrication example).
3. **Audit-to-quiescence failure conjecture** for open-conjecture
   LLM-driven campaigns (with the campaign's 24-audit-cycle non-decay
   as the case-study evidence).
4. **Contrarian position vs Tao AlphaEvolve** narrative (with the
   different-Sidon-sub-problems and absence-of-verifier asymmetry
   arguments).
5. **The 363-sub-agent transcript itself** as the irreducible artifact
   contribution.

## What This Paper Does NOT Claim

- No new theorem about Erdős–Sidon.
- No improvement on Lindström 1969.
- No general "rule" about LLM-driven mathematics (the 9/9 prior-downgrade
  ratio is reported as a within-campaign empirical observation, not as
  a rule).
- No claim that 14 explored frameworks are exhaustive ("Sidon's 50-year
  inaccessibility is structurally justified" framing was explicitly
  dropped during reframe).
- No comparison-controlled study of audit protocols.

## Compilation Test

Verified two-pass pdflatex compilation:
```
cd /root/proof/paper-g && pdflatex paper.tex && pdflatex paper.tex
```
Output: paper.pdf, 15 pages, 281526 bytes.
