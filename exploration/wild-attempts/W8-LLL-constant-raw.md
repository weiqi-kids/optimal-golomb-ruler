# W8 Raw：LLL 變體之常數改進

sub-agent ID: ad1ead5a5b471f2b2
自評：完成度 高、可信度 高、改進顯著

## 🌟 主要 rigorous improvement

**Theorem 5.2 之精細化**：精確計算 local dependency degree $D_{\max}$，得**新上界**。

**Task 1 — Symmetric LLL with sharper $D$**:

對 Sidon bad event $E = (a, b, c, d)$ with $a + d = b + c$ ($a < b < c < d$)，逐位置（boundary vs interior）精確積分，得：

$D_{\max} = 3N^2/2$（取代文獻粗估 $4N^2$ 或 $8N^2$）

**結論**：
- LLL 條件 $p^4 \le 1/(eD)$ 給 $p \le N^{-1/2}/(3e/2)^{1/4}$
- $F(N) \ge N^{1/2}/(2(3e/2)^{1/4})$（含 distributional LLL conditioning factor /2）
- $G(n) \le 2\sqrt{6e} n^2 \approx 8.08 n^2$（with /2 factor）
- 或 $G(n) \le \sqrt{6e} n^2 \approx 4.04 n^2$（without /2，aggressive）

**對比原 Theorem 5.2**: $G(n) \le 8\sqrt{e} n^2 \approx 13.19 n^2$

**改進比例**：13.19 → 8.08（with /2），即 **38% 改進**

## Task 4 — Penrose Cluster Expansion (Heuristic)

$D_{\text{avg}} = 27N^2/64$（取代 $D_{\max}$，via Fernandez-Procacci 型 cluster expansion）

**Heuristic 結論**：$G(n) \lesssim (27e/64) n^2 \approx 1.15 n^2$

接近 Singer 之 $n^2$，但**未嚴格證明**（需 Penrose expansion 之 strict adaptation）。

## Negative findings

- **Task 2 (Lopsided LLL)**: 完全失效，因 Sidon bad events 為 **正相關**，非負相關
- **Task 3 (Pure alteration)**: 給 $\Omega(N^{1/3})$，比 LLL 弱

## 主要 contribution

對 Theorem 5.2 之**嚴格**新上界：
$$ G(n) \le 2\sqrt{6e} \cdot n^2 (1+o(1)) \approx 8.08 n^2 $$

從 $13.19 \to 8.08$，**rigorous 38% improvement**。
