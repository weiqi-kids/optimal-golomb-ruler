# W7 Raw：Singer Variance + Conjecture 11.2 Partial Proof

sub-agent ID: a8a72af650561a0bb
自評：完成度 部分、可信度 中、是否改進 Thm 11.7 **否**

## 主要 negative findings

1. **Task A 修正**：原 Task 之 $\sigma_W^2 \ge c q^2 (n-1)$ 過強。正確版本：
   - **嚴格** (互異性 only): $\sigma_W^2 \ge q(q+2)/12$
   - **Heuristic**: $\sigma_W^2 \approx \Theta((n-1) q)$
   - **不是** $\Theta((n-1)q^2)$（差 $q$ 倍）

2. **Task B (Bhatia-Davis)**：在 $\ell = n-1$, $q = n-1$ 邊界情形，$X_{\max} - \mu = O(1)$ 太小，$\mu - X_{\min}$ 之下界塌縮。**未改進 Theorem 11.7**。

3. **Task C (Conjecture 11.2 partial)**：嚴格證明 $G(n) \le n^2 + O(n^{1.525})$ 透過 BHP + Singer，**但這是標準結果**，未改進 Lindström。

## Conditional 結果（RH / Cramér 下）

- **Theorem (W7-conditional, RH)**：$G(n) \le n^2 + O(n^{1.5} \log n)$
- **Theorem (W7-conditional, Cramér)**：$G(n) \le n^2 + O(n \log^2 n)$

## 對 deep-proof 流程之 contribution

- 修正原 task 之常數錯誤
- 識別 Bhatia-Davis 在邊界塌縮為主要 obstacle
- 條件式結論列出 RH / Cramér 之 implications

## 改進方向（未來工作）

1. 採用 $\ell = \alpha q$ for $\alpha \in (0,1)$ 而非 $\ell = q$ 邊界
2. Multi-step span 之 telescoping analysis
3. Direct character sum bound for $W^{(n-1)}$ via Weil
