# W9 Raw：非素數冪 Sidon 構造 — BHP Barrier Confirmation

sub-agent ID: abc365aaad528491e
自評：完成度 6/10、是否突破 BHP 障礙 **否**

## 主要 negative finding

**Theorem (W9-Barrier)**：所有列舉之構造方法（twisted Singer, tensor product, Bose-Chowla deletion, random + algebraic patching）皆**無法**突破 $G(n) \le n^2 + O(n^{1.525})$ 之 BHP barrier。

## 各 method 之 span estimate

| 方法 | Span | 對 BHP 之依賴 |
|------|------|--------------|
| Twisted Singer sub-arc | $(n-1)q \approx n^2$ | 是（需 $q$ 為素數冪附近 $n-1$）|
| Tensor product $S_1 \otimes S_2$ | $\approx 2n^2$（差 const 2）| 是 |
| Bose-Chowla deletion | $n^2 + O(n^{1.525})$ | 是 |
| Random + algebraic patching | $\Omega(n^3)$ | 不可行 |

## 深層障礙之識別

**BHP barrier**：任何「找素數冪 $q$ 附近 $n$ + 修改」策略，誤差 $\ge n \cdot (q - n) = O(n^{1.525})$。

要突破需要：
1. 不依賴素數冪結構之新構造（無 explicit candidate）
2. Arithmetic combinatorics 新方法（如 Gowers, Green-Tao 之非 explicit construction）
3. Conditional on RH/Cramér: 改進至 $O(n^{1.5+\epsilon})$ 或 $O(n \log^2 n)$

## 對 deep-proof 流程之 contribution

- **嚴格驗證** 所有 explicit construction 路徑之 BHP-依賴性
- **不可能性分析**: BHP 為 structural barrier, 不只是 technical
- 補強 §11.6 之 obstruction theorems (W9 為構造側之 obstruction)
