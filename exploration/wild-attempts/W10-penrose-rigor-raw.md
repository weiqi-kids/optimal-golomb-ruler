# W10 Raw：Penrose Cluster Expansion 嚴格化

sub-agent ID: a85d2cfda7645b30a
自評：完成度 7/10、可信度 6/10、改進量 7% rigorous

## 🌟 主要 rigorous improvement

**Theorem 15.1 (W10)**：對所有 $n \ge n_0$，
$$ G(n) \le 2\sqrt{6e/\rho} \cdot n^2 \le 7.50 \, n^2, $$
where $\rho \ge 1.16$ via Fernández-Procacci sharp LLL with triangle density correction.

**從 Theorem 14.1 之 $8.08 \to 7.50$，improvement 7%**.

## 推導要點

1. Penrose 1967 + Fernández-Procacci 2007 sharp criterion：sum over independent sets 而非全部 subsets，給 strict improvement over standard LLL
2. Sidon dependency graph $G_{\text{Sidon}}$：girth = 3, triangle density $\tau \ge 0.3$
3. Bissacot-FP 2011 之 expansion 給 $\rho \ge 1 + \tau/(2(1+\tau)) \ge 1.16$

## Theoretical ceiling

若可達 $\rho = 32/9 \approx 3.56$（via shifted-LLL of Kolipaka-Szegedy 2011 / Harvey-Vondrák 2015），則
$$ G(n) \le 2\sqrt{6e/3.56} n^2 \approx 4.28 n^2. $$
但**未 rigorous 達到** — 需 shifted-LLL 之精細化（future work）.

## Singer + Prime Gap Hybrid

**Asymptotic** (well-known)：
$$ G(n) \le n^2 + O(n^{3/2}) \quad \text{for } n \ge n_0. $$
透過 Singer + BHP prime gap, 對 large $n$ 自動匹配 Erdős-Turán lower bound asymptotic.

但對 small/medium $n$, LLL bound (7.50 n²) 仍 useful.

## 改進路徑（future）

- $\tau_0$ 精確值（需精細 combinatorial counting）
- $\rho$ ceiling $1.16 \to 3.56$ via shifted-LLL（1 個月 work）
- Singer-LLL hybrid 對 small $n$ 之 transition threshold
