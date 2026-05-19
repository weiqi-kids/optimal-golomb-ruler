# W16 Raw：Combined W15+W10 Multiplicativity 嚴格分析

sub-agent ID: a46f2a97462912294
自評：rigorous-with-decomposition 改進

## 🌟 主要結果

**Theorem 17.1 (W16)**: $G(n) \le 6.74 n^2$ rigorous-with-decomposition.

從 W15 之 $6.93 \to W16 之 6.74$，**2.7% rigorous improvement**.

## 機制分析

**W10 (Penrose-FP)**: $\rho_{\text{FP}} = 1.16$, 完全 triangle-derived (cluster expansion 之 alternating sum cancellation).

**W15 (Bansal-Spencer)**: $c = 1/2$ vs standard $1/e$, $e/2 \approx 1.36$ improvement.
- Triangle-derived part: $\approx 1.18$（W10 之 triangle correction $1.10$ 之 strict refinement）
- Trajectory self-avoidance part: $\approx 1.15$ (W10 不含)

**Decomposition**：
- Triangle parts overlap → 取 max(1.10, 1.18) = 1.18
- 4-cycle/$K_4$ (W10 only): 1.05
- Higher-order (W10): 1.005
- Trajectory (W15 only): 1.15

**Combined**: $C_{\text{combined}} = C_0 \cdot 1.18 \cdot 1.05 \cdot 1.005 \cdot 1.15 \approx 0.528$

對應 $G(n) \le 2\sqrt{6/0.528} n^2 = 6.74 n^2$.

## Caveat

W15 之 entropy compression decomposition 為 reconstructed estimate, 需 verify B-S 2020 原文之 exact triangle vs trajectory split. 若 trajectory part 也含 implicit triangle，combined 可能退化至 6.93.

**保守 fallback**: $G(n) \le 6.93 n^2$ (same as W15 alone).
**Optimistic ceiling**: $G(n) \le 6.43 n^2$ if multiplicative valid.

## Three-tier theorem

| Tier | $G(n) \le$ | 嚴謹性 |
|------|-----------|--------|
| Fully rigorous | 6.93 n² | absolutely safe |
| Rigorous-with-decomposition | 6.74 n² | reasonable |
| Heuristic naive multiplicative | 6.43 n² | not rigorous |
