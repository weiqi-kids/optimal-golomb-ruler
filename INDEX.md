---
title: "Optimal Golomb Ruler — Document Index"
date: 2026-05-15
---

# Document Index

## Top-level summaries

- **`STATUS-REPORT.md`** — 16+ rounds 之 honest summary, 包含 key meta-finding (Theorem 26.1: Lindström = Weil bound)
- **`TIMELINE.md`** — Round-by-round timeline with sub-agent IDs and net results
- **`proof.md`** — Main paper (3143+ lines), §1-§26 cumulative content
- **`decisions.md`** — Decision log with user redirects

## Key sections in proof.md

| Section | Content | Rounds |
|---------|---------|--------|
| §1-§10 | Initial framing, classical bounds | 1-3 |
| §11 | **Theorem 11.7 (Singer truncation explicit)** ⭐ | 2 |
| §12 | Cumulative rigorous statements | 3 |
| §13-§14 | LLL family work | 4-5 |
| §14.2-§14.3 | **Structural barriers** ⭐ | 4 |
| §17.5 | **AG barrier (Theorem 17.5)** ⭐ | 8 |
| §18.x | Singer dominance, tropical fail | 8 |
| §19.6-§19.8 | **Erdős NOT from prime gap; Cramér lower bound** ⭐ | 9 |
| §20-§22 | Reg Bridge framework | 10-12 |
| §22.4 | **Reg Bridge lower bound rigorous** ⭐ | 12 |
| §23.1 | **Sidon mnf size $\le 4$ universal** ⭐ | 13 |
| §23.4 | Reg Bridge sandwich | 13 |
| §24-§25 | Forward + reverse direction stuck pattern | 14-15 |
| **§26.1** | **🌟 Lindström = Weil bound (function field RH)** | **16** |
| §26.2 | Erdős is $\Pi^0_3$ $\mathrm{ACA}_0$-level | 16 |

## R92-R93 wild-attempt files (W339-W346)

| File | Sub-agent | Round | One-line description |
|------|-----------|-------|----------------------|
| `exploration/wild-attempts/W339-origin-sensitive-Sidon-raw.md` | W339 | R92 | SEAL #38: multiplicative energy, discrepancy, anti-decoupling rigidity all collapse to W336-D $O(\log\log N)$ barrier; first W336-D-predicted sealing |
| `exploration/wild-attempts/W340-W336D-theorem-raw.md` | W340 | R92 | Theorem W340 (v11 Thm 1.2 candidate, 709 lines): every shift-invariant Sidon invariant factors through $r_{S-S}$ up to $\exp(O(\log\log N))$; 37/37 prior sealings verified |
| `exploration/wild-attempts/W341-Host-Kra-higher-step-Sidon-raw.md` | W341 | R92 | SEAL #39: Gowers $U^m$ for all $m\ge 2$ factors through $r_{S-S}$ via cube expansion; Lemma 5.2 EXACT no slack |
| `exploration/wild-attempts/W342-o-minimal-distal-Sidon-raw.md` | W342 | R92 | SEAL #40 + Iron Triangle Vertex #12: o-minimal/distal-NIP invariants factor through $r_{S-S}$; order-sensitive $M_2$ escapes Fourier kernel but only matches Lindström |
| `exploration/wild-attempts/W343-continuous-Sidon-raw.md` | W343 | R93 | SEAL #43: continuous Sidon (fractal, Riesz-Fourier, Brownian, turnpike transfer) collapses to discrete W340 via $\epsilon$-discretization; 60%-escape candidate FAILED |
| `exploration/wild-attempts/W344-Kolmogorov-Sidon-raw.md` | W344 | R93 | SEAL #41 + IT Vertex #14 hinge: resource-bounded $K^t$ factors through $r_{S-S}$ up to $O(\log\log N)$; W340 upgraded to W340'; hinge = Bloom-Sisask Conjecture B |
| `exploration/wild-attempts/W345-quantum-coherence-Sidon-raw.md` | W345 | R93 | SEAL #42: quantum Welch/Wigner/incidence invariants factor through $r_{S-S}$ via state-from-set bottleneck; W340 upgraded to W340-Q |
| `exploration/wild-attempts/W346-v11-errata-patch-raw.md` | W346 | R93 | v11 errata patch (4954 words): barrier-trilogy framing §1.4, Theorem 1.2 (W340), Lemma 5.2 (W341 collapse), Conjecture 6.3 (W339' info-budget program); 36 unconditional theorems |

## R94 audit entries (W347-W351 and pending W352-W353)

| File | Sub-agent | Round | One-line description |
|------|-----------|-------|----------------------|
| `exploration/wild-attempts/W347-W340-audit-correctness-raw.md` | W347 | R94 | Audit #22 (mathematical correctness): 3 BLOCKING + 5 MAJOR defects; Bloom-Sisask transfer fabricated; non-Sidon example; $c_1$ constants unsupported; posterior 0.05/0.40/0.55 |
| `exploration/wild-attempts/W348-W340-audit-scope-raw.md` | W348 | R94 | Audit #23 (scope): EMPIRICAL COUNTEREXAMPLE $A=\{0,1,5,7,15,18\}$, $B=\{0,1,3,8,14,18\}$; $M_2(A)\ne M_2(B)$ refutes W340 literal factorization; Table B.1 rows 5 (W272) and 17 (W336) FAIL; Vertex #12 reopened as genuine escape |
| `exploration/wild-attempts/W349-W340-audit-publishability-raw.md` | W349 | R94 | Audit #24 (publishability): Ortega-Prendiville 2021 (arXiv:2110.13447) uncited prior art covers qualitative content; trilogy framing is marketing inflation; only Lemma 5.2 (W341) is genuinely novel |
| `exploration/wild-attempts/W351-R94-audit-consolidation-raw.md` | W351 | R94 | Audit consolidation: faithful transfer of W347/W348/W349 findings into TIMELINE.md, decisions.md, proof.md, STATUS-REPORT.md, INDEX.md; no new mathematics |
| `exploration/wild-attempts/W352-Lemma52-focused-paper-raw.md` | W352 | R94 | (PENDING) Focused short paper on Lemma 5.2 Host-Kra collapse via parallelogram exclusion; target Discrete Analysis or Annals of Combinatorics |
| `exploration/wild-attempts/W353-R94A-M2-Bose-Chowla-raw.md` | W353 | R94 | (PENDING) R94-A attack: $M_2$ and $m_8$ saturation on Bose-Chowla constructions; test whether Vertex #12 invariants can beat Lindström |

## Exploration artifacts

- `exploration/routes-design.md` — Phase 3a route design
- `exploration/route-N-*.md` — Phase 3c per-route findings
- `exploration/wild-attempts/W1-W50.md` — 16+ rounds' sub-agent raw outputs
- `exploration/selection.md` — Phase 3c integration

## Reviews

- `reviews/round-1-theorem-20.1-review.md` — Reviewer rejection of W29's overclaim

## Gap attacks

- `gap-attacks/summary.md` — Index of gap closure attempts

## Reading order (for new reader)

1. **STATUS-REPORT.md** — 5-min summary
2. **TIMELINE.md** — round-by-round overview
3. **proof.md §1-§10** — problem framing, classical bounds
4. **proof.md §11.7** — best rigorous theorem
5. **proof.md §19.6, §19.8** — conditional results
6. **proof.md §26.1** — key meta-finding (Lindström = Weil)
7. **proof.md §26.5-§26.6** — pivot recommendations

## Files NOT yet implemented (future work)

- `EXECUTIVE_SUMMARY.md` — Polished abstract for submission
- `FUTURE_WORK.md` — Specific open problems identified
- `BIBLIOGRAPHY.md` — Detailed reference list
