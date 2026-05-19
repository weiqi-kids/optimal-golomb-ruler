# W5 Raw：Singer Cyclic Span Distinctness 之 Distinct-Integer Refinement

sub-agent ID: a3e85c9244dcab3ef
任務：用 second moment / Cantelli 推進 Theorem 11.1

## 核心新成果

### Theorem 11.7 (CΛ-refined)

$$ G(n) \le (n-1) p(n) - \lceil p(n)/2 \rceil + 1 $$

**嚴格改進** Theorem 11.1 之 $(n-1) p(n) + 1$ 共 $\lceil p(n)/2 \rceil$。

### 關鍵推理鏈

1. **Lemma 11.7.1**：Singer perfect DS 之 cyclic $(n-1)$-step spans $W_i^{(n-1)} = d_{(i+n-1) \mod (q+1)} - d_i \pmod m$ 為 $q+1$ 個**互異**正整數。從 perfect DS 之 bijection 性質直接推出。

2. **Lemma 11.7.2**：互異正整數 $a_0 < a_1 < \cdots < a_q$ 與 $\sum a_i = T$ 之 minimum 滿足 $a_0 \le T/(q+1) - q/2$。Elementary：$a_k \ge a_0 + k$ + 加總。

3. **應用**：$\bar W = (n-1)q + (n-1)/(q+1)$，故 $\min W \le \bar W - q/2$，給 $G(n) \le (n-1)q - \lceil q/2 \rceil + 1$ 後 lift。

### 重要 negative finding

**Cantelli inequality 之原訂應用 fails**：
- Cantelli + Samuelson 給 $\min X_i \ge \mu - \sqrt{N-1}\sigma$（**下界 of min**，wrong direction）
- 要得 $\min$ 之 upper bound 需 distinct-integer argument 或 additional structure

**Variance 路徑 fails for this problem**。Distinct-integer 為最佳 elementary tool.

### 小情況驗證

$n = 5$, $q = 4$, Singer-like $D_4 = \{0, 1, 6, 8, 18\}$ in $\mathbb{Z}/21$:
- $W = (18, 20, 16, 19, 11)$，互異 ✓
- $\sum W = 84 = 4 \cdot 21$ ✓
- $\min W = 11$ at $i = 4$
- 對應 arc $\{18, 0, 1, 6, 8\}$ (cyclic)
- Shift $-18 \pmod{21}$ 給 $\{0, 3, 4, 9, 11\}$
- **Sidon set with length 11 — matches $G(5) = 11$**！

### 漸近

- Theorem 11.1: $G(n) \le n^2 - 2n + O(n^{0.525})$
- Theorem 11.7: $G(n) \le n^2 - 5n/2 + O(n^{0.525})$
- 改進 $n/2$ in sublinear order

### Open Problem 11.E

若能嚴格證明 Singer cyclic span variance $\sigma_W^2 \ge c q^2 n$（無 Fourier），則經 Cantelli 之 reverse 可得 $G(n) \le n^2 - O(n^{1.5})$，**匹配 Lindström lower bound 同階**。

## 自評

- 完成度：6/10
- 可信度：7/10
- 創新性：5/10

主要 contribution: distinct-integer argument 連結 Singer perfect DS bijection 給嚴格 sublinear 改進。Cantelli 之 negative finding (wrong direction) 為 informative。
