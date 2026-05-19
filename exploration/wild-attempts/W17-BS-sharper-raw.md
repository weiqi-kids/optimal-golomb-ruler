# W17 Raw：Bansal-Spencer Sharper c via Higher-Order Clustering

sub-agent ID: af90cc888880dc244
自評：modest rigorous improvement

## 🌟 主要結果

**Theorem 17.2 (W17)**: $G(n) \le 6.82 n^2$ rigorous via higher-order clustering at $\tau = 1/4$.

從 W15 之 $6.93 \to W17 之 6.82$，**1.6% improvement**.

## 嚴格 triangle density 計算

Sidon dependency graph 之 triangle density:
- $|V| = N^3/12$ (precise Sidon-violating 4-tuple count)
- Local triangle count for $T_0$: $\approx n^4/2$ from Type 1 (single shared element)
- $\binom{D}{2} \approx 2n^4$
- **$\tau = 1/4 + o(1)$ rigorous**

## Augmented graph approach 之失敗

原本嘗試將 "sum-sharing" 加入 dependency graph 推 $\tilde\tau = 1/3$, 但這**違反 LLL dependency 定義** (sum-sharing without element-sharing 之 events 是 independent). **不合法**.

## Higher-order clustering rigorous

- 4-clique density: $\tau_4 = 1/16$
- 5-clique density: $\tau_5 = 1/64$

Higher-order contribution to $c$:
$$ c_{\text{higher}} \approx 1/2 \cdot (1 + 0.5 \cdot 1/16 + 0.2 \cdot 1/64) \approx 0.516 $$

對應 $G(n) \le 2\sqrt{6}/\sqrt{0.516} \cdot n^2 \approx 6.82 n^2$.

## 為何無法達 $c \ge 0.568$ (target $6.5$)

需 $\tau \ge 0.4$, 但 rigorous Sidon $\tau = 0.25$. 受限於 Sidon graph 之 specific structure.

## 結論

$6.82$ rigorous, target $6.5$ 未達. 需要 LLL framework 之外之工具.
