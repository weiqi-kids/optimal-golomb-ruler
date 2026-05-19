# W21 Raw：Singer-BHP Explicit — 重要 校正

sub-agent ID: a4fc50c0779e38555

## 🌟 重要校正

**Theorem 18.1 (CΛ-W21)**: 對所有 $n \ge 2$,
$$ G(n) \le n^2 - \frac{5n}{2} + \frac{3}{2} + \delta(n) \cdot (n - \frac{3}{2}) $$
其中 $\delta(n) = \text{nextpp}(n-1) - (n-1)$ 為 prime power gap.

**Crossover analysis**: Theorem 11.7 (Singer truncation) 對**所有 $n \ge 2$** rigorously dominate LLL bound $6.74 n^2$.

| $n$ | Singer (Thm 11.7) | LLL (W16) | Ratio |
|-----|-------------------|-----------|-------|
| 10 | 77 | 674 | 8.75× |
| 100 | 9,949 | 67,400 | 6.78× |
| 1000 | 1,007,487 | 6,740,000 | 6.69× |
| $10^6$ | $\sim 10^{12}$ | $6.74 \times 10^{12}$ | 6.74× |

**所有 LLL family 改進 (W8, W10, W14, W15, W16, W17)** 其實**都被 Theorem 11.7 alone dominate**.

## $n \to \infty$ asymptotic

- $G(n) \le 2 n^2$ for all $n \ge 2$ rigorous（透過 Rosser-Schoenfeld $\delta(n) \le (n-1)/(2\log n) + 1$）
- $G(n)/n^2 \to 1$ from above（leading constant = 1）

## LLL value (constructive method)

LLL 之 contribution 不在數值優越，而在於：
- Random construction 之 existence proof
- Non-algebraic / non-Singer Sidon set 之證明
- Constant $6.74$ 為 random ensemble 之 upper bound on length

但對 explicit Sidon ruler bounds, **Singer construction 永遠 dominate**.
