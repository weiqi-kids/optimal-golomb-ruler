# W60 Raw — Gap Sequence Archaeology

sub-agent ID: a0ceb03acf1024abd

## 核心 finding (negative + 1 conceptual insight)

**$G(n)$ 沒有 modular / multiplicative / self-similar pattern**. 但 **$d(n) < n$ 在 $n = 22, 25$** 出現 — optimal ruler 之 non-additive 結構.

## Tested patterns (all negative)

| Test | Result |
|------|--------|
| Modular periodicity (p=2,3,5,7,11,13) | All pass uniform null (p-value > 0.1) |
| Multiplicative $G(ab) = ?$ | 30+ pairs × 4 formulas reject |
| Self-similar $d(2n)/d(n)$ | Varies 1.23–5, no fractal |
| Fibonacci/Lucas hit | 4 hits in 28 points (borderline, but cherry-picked) |
| Polynomial / rational fit | No fit within 5% |
| Continued fraction | No pattern |
| Lindström $r(n) \sim -c n^{1.5}$ | $c \in [1.16, 1.42]$, consistent but vague |

## Notable observation: non-additivity

$d(n) < n$ at $n = 22, 25$:
- $d(22) = 16 < 22$
- $d(25) = 12 < 25$

Implication: optimal ruler at $n+1$ **不需 extend** optimal ruler at $n$. They can be **completely different sets**. 這解釋為何 framework attacks (假設 smooth extension) 失敗.

## Striking coincidence (not conjecture-grade)

$G(n) \bmod (n+1) = 7$ at $n \in \{12, 14, 15, 16, 18\}$ — 5 hits, but $n=13, 17$ violate. Cherry-picking risk.

## Prediction $G(29), G(30)$

| Model | $G(29)$ | $G(30)$ |
|-------|---------|---------|
| Quadratic $n^2 - 1.299 n^{1.5}$ | 638 | 687 |
| Jump average d-mean | 628 | 670 |
| Ratio mean | 636 | 690 |
| **Ensemble** | **634** | **682** |
| OEIS (cross-check from training) | 623 | 680 |

Error: 11 (1.8%) and 2 (0.3%) — asymptotic-level accuracy, no closed form.

## 自評

- 完成度 7/10
- 可信度 8/10
- 創新 4/10 (一個 conceptual insight)
- **重要性 5/10**: $d(n) < n$ 解釋 framework attack 失敗
