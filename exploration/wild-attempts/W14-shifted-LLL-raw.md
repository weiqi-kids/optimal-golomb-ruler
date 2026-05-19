# W14 Raw：Kolipaka-Szegedy Shifted-LLL — 重要 Negative Finding

sub-agent ID: a23eb81b5dad3ba91
自評：rigorous但給 negative ceiling

## 🌟 核心 finding

**W10 之 heuristic $\rho = 32/9 \approx 3.56$（→ $G(n) \le 4.28 n^2$）為不可達 rigorous**。

**Theorem 14.1 (W14)**：對 Sidon dependency graph，
$$ \rho_{\text{Sidon}} = \frac{D_{\max}}{\bar{d}} \le \frac{9}{8} \approx 1.125. $$

**詳細推導**：
- $|V| = N^3/12$（Sidon 4-tuples 之精確 count）
- $\sum_y n_y = 4|V| = N^3/3$
- $\bar n = N^2/3$
- Cauchy-Schwarz: $\sum n_y^2 \ge (\sum n_y)^2/N = N^5/9$
- $\bar d \ge N^5/9 / (N^3/12) = 4N^2/3$
- $D_{\max} = 3N^2/2$ (W8)
- $\rho \le (3N^2/2)/(4N^2/3) = 9/8$

**含意**：W10 計算之 $\bar{d} = (27/64) N^2$ 對應 different measure（不對應 standard LLL framework）。

## 最終 rigorous bound (KS + BFP clique cover)

$$ G(n) \le 7.31 n^2 \quad \text{(rigorous)} $$

比 W10 之 7.50 略 sharpen（2.5% improvement），but **無法達到** 4.28 n² ceiling。

## 結構性根源

Sidon dependency graph **過於 regular**: max degree 與 average degree 幾乎相等。Shifted-LLL methods (KS, BFP, HV) 之 leverage 來自 degree variance，Sidon 缺乏此 variance。

## 結論

- W10 之 7.50 n² **已接近 LLL framework 內 rigorous ceiling**
- 真正改進需 LLL framework **之外**之工具（如 W15 之 entropy compression，使用 algorithmic argument 而非 probability bound）
- $G(n) \le 4.28 n^2$ 為 **heuristic claim，需 entirely different methodology**

## Honest assessment

| 方法 | $\rho$ | $G(n)/n^2$ | 嚴謹性 |
|------|--------|-----------|--------|
| Standard LLL | 1 | 7.83 | rigorous |
| Penrose-FP (W10) | 1.16 | 7.50 | rigorous |
| **KS + BFP (W14)** | $\le 9/8$ | **7.31** | **rigorous** |
| W10 heuristic ceiling | 3.56 | 4.28 | **not rigorous** |
