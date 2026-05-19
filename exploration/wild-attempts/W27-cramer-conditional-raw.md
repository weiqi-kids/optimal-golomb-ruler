# W27 Raw — Conditional Sidon bounds（prime gap conjectures）

sub-agent ID: a731391631fda1094
任務：分析各 prime gap conjecture 對 $G(n)$ 之 conditional bound 含意。

## 主要結果

### Conditional bound 表

| 猜想 | $\delta(n)$ | $G(n) \le$ |
|------|-------------|------------|
| (a) BHP 2001 (unconditional) | $O(n^{0.525})$ | $n^2 + O(n^{1.525})$ |
| (b) RH | $O(\sqrt{n}\log n)$ | $n^2 + O(n^{3/2}\log n)$ |
| (c) Cramér | $O(\log^2 n)$ | $n^2 + O(n\log^2 n)$ |
| (d) Granville | $(2/e^\gamma)\log^2 n$ | $n^2 + (2/e^\gamma) n\log^2 n$ |
| (e) Maier-Pomerance | $\frac{\log n \log\log\log n}{(\log\log n)^2}$ | sub-$\log^2 n$ |

### 關鍵 amplification factor

Singer truncation 之結構：error $\delta(n) \to$ Sidon error $\sim 2n \cdot \delta(n)$. **Linear amplification factor $\sim 2n$**.

### Erdős conjecture 不可從 prime gap 單獨推出

Erdős: $G(n) = n^2 + O(n^\epsilon)$. Singer + Cramér 給 $G(n) = n^2 + O(n \log^2 n)$, 即 $O(n^{1+\epsilon})$ for any $\epsilon$. 但 Erdős 要 $O(n^\epsilon)$ 之 error term, 不是 $O(n^{1+\epsilon})$.

要 $n \cdot \delta(n) = O(n^\epsilon)$ 需 $\delta(n) = O(n^{\epsilon-1}) \to 0$, 但 $\delta(n) \ge \log n$ infinitely often (Erdős 1940), 矛盾.

**結論**: **不存在 pure prime gap conjecture** sufficient for Erdős. 需 Singer construction 範式之 fundamental shift.

### Prime power gap

Prime power 包含 primes, 故 prime power gap $\le$ prime gap. 漸近 same asymptotic order. Singer construction 結構性要求 prime power (有限投影平面之 Bruck-Ryser-Chowla), 不可替換為更密序列.

### Lindström 下界 unconditional

$G(n) \ge n^2 - O(n^{3/2})$ purely combinatorial, **無 prime gap dependence**. Cilleruelo, Ruzsa 改進皆 unconditional.

### Implication chain

```
Erdős → ??? (not implied by prime gap alone)
Strong Cramér ($\log^c n$) → $G(n) = n^2 + O(n\log^c n)$
Cramér ($\log^2 n$) → $G(n) = n^2 + O(n\log^2 n)$  
RH → $G(n) = n^2 + O(n^{3/2}\log n)$
BHP → $G(n) = n^2 + O(n^{1.525})$  [current unconditional best]
Lindström → $G(n) \ge n^2 - O(n^{3/2})$  [unconditional]
```

### 建議

(a) Paper 應明確列 conditional table.
(b) Erdős 之證明 **不應** 從 prime gap 著手, 應尋求 Singer/Bose-Chowla 之 fundamental refinement.
(c) Lindström 下界 unconditional 性質為 paper structural strength.

## 自評

- 完成度 9/10
- 可信度 9/10 (推導 standard)
- 創新 3/10 (整理 + clear implication chain)
