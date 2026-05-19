# W6 Raw：Spectral + Concentration 攻擊下界 — Negative Result

sub-agent ID: a934b38f5aa40edee
自評：完成度 90%、可信度 高、是否突破 **否**

## 主要 negative result

**Theorem (W6-Barrier)**：對 Sidon set，spectral 對偶
$$ \sum_\xi |\hat{1}_S(\xi)|^{2k} = M(n^k + n^2 - n), \quad k \ge 2 $$
**僅依賴 Sidon 條件 + $|S| = n$**，與 $S$ 具體結構無關。故任何 polynomial-in-spectral-moments inequality **必然 cap at Lindström** $n \le \sqrt{M} + O(M^{1/4})$。

## 推導要點

1. Path A (Cayley graph spectral): $L^4$ Fourier moment 給 Cauchy-Schwarz $(\sum |\hat{1}_S|^4) \cdot M \ge (\sum |\hat{1}_S|^2)^2$ 之**反向**不等式，但 $\sum |\hat{1}_S|^4 = M(2n^2 - n)$ 為等式，**無 improvement margin**。

2. Path B (Concentration): Talagrand 不適用 deterministic max；Bourgain-Tzafriri 在 Sidon DFT 退化；RIP 不約束 $|S|$；EML 退化平凡；Schur 不適用 $B_2$；$\Lambda(4)$ 給平凡。

3. **核心結論**：突破 Lindström 必需以下**之一**：
   - (I) Sidon 之 $L^\infty$ Fourier bound（generic 無 $\le n$ bound）
   - (II) Non-spectral structural input
   - (III) Algebraic-geometric tool
   - (IV) New combinatorial identity 超越 Theorem 11.5

## 對 deep-proof 流程之 contribution

- **Negative finding 為 contribution**：精確 identify 所有 spectral 路徑之 obstacle
- 為其他 sub-agents 提供**消除證據**——不要在 spectral 路徑重複嘗試
- 識別突破必需之工具 (I)-(IV) 為**未來研究方向之 explicit target**
