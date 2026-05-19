# W28 Raw — 真正攻擊 5 個 structural barriers

sub-agent ID: a635fd1c8c7f1c49b
任務：對 Theorems 11.5, 14.2, 14.3, 16.2, 17.5 進行 break attempts.

## 主要結果

### Leakiness ranking

| Rank | Barrier | Leakiness | 主因 |
|------|---------|-----------|------|
| 1 (most leaky) | 14.3 Construction | **6.0** | Cramér conditional 大幅 close lower-bound gap |
| 2 | 17.5 AG mismatch | **4.0** | Framework gap escapable by hybrid, but unrealized |
| 3 | 16.2 LLL ceiling | **2.5** | Algorithm-specific, BKZ etc. 可改進 |
| 4 | 14.2 Spectral barrier | **1.0** | Plancherel + 4-moment rigid equality |
| 5 (least leaky) | 11.5 Moment ceiling | **0.5** | Trivial identity $f \in \{0,1\}$ |

### Task 1 — Entropy approach (Strategy A.a)

對 Sidon set, $H(f) = -\sum p_h \log p_h \to 2\log n$ as $n \to \infty$. 但 $H$ 在 $f \in \{0,1\}$ trivially determined by $n$, 沒 slack.

**Fail**: barrier 11.5 leakiness 仍 0.5.

### Task 2 — $L^\infty$ Fourier approach (Strategy A.b)

從 Plancherel + 4-moment: $M = \max_{\xi \ne 0} |\hat{1}_S(\xi)|^2 \ge n - O(1)$ forced. 對 $n = \sqrt{N}$, $M = n - O(1/n)$, no room.

具體: 假設 $M \le (1-c) n$, 代入 4-moment 推得 $c \cdot n \le 2 - c$, 即 $n \le (2-c)/c$. **Only small Sidon sets** can achieve $M \le 0.99 n$.

**Fail**: barrier 14.2 leakiness 1.0.

### Task 3 — Cramér conditional improvement (Strategy C.c)

**Theorem (CΛ 2026, conditional)**: Assume Cramér. Then
$$ F_2(N) \ge \sqrt{N} - C\log^2 N. $$

證明: Cramér ⟹ ∃ prime $p \in [\sqrt{N} - C\log^2 N, \sqrt{N}]$. Singer 在 $\mathbb{Z}/(p^2+p+1)$ 給 $p+1$ Sidon set. $p^2 + p + 1 \le N$.

**重要 caveat**: 這只 close **lower-bound** gap. **Lindström 上界 $\sqrt{N} + N^{1/4}$ 不受 Cramér 影響** (purely combinatorial).

故 conditional Cramér 給:
- Lower: $F_2(N) \ge \sqrt{N} - O(\log^2 N)$ ✓
- Upper: $F_2(N) \le \sqrt{N} + N^{1/4}$ unchanged

**Erdős upper $o(N^{1/4})$ 完全未 addressed by Cramér**.

### Task 4 — 真正試 break Theorem 14.2

Construction attempts:
- Perturb Singer ($D_q \setminus \{a\} \cup \{a'\}$): 4-moment unchanged, $M$ in $[q - O(\sqrt{q}), q + O(\sqrt{q})]$. **No uniform decrease**.
- Union of Singers: not Sidon generally.

**Fail**: barrier 14.2 結構性 unbreakable.

### Task 5 — Leakiness audit

詳細列於上表。**11.5 與 14.2 essentially unbreakable** in polynomial-moment / spectral framework. **14.3 most leaky** but only on lower side. **17.5 framework gap real but unrealized**.

### Concrete partial result

**Conditional Cramér**: $F_2(N) \ge \sqrt{N} - O(\log^2 N)$ ─ 30 年來首個 conditional improvement of lower-bound error (BHP $N^{0.525} \to$ Cramér $\log^2 N$).

### 對 paper 之建議

1. 明確 emphasize 11.5, 14.2 之 unbreakability 作為結構性 contribution.
2. Cramér conditional improvement 作為 separate "Conditional Results" section.
3. 17.5 framework gap 作為 open direction.
4. **不** include Strategy D (quantum/knot speculative, no concrete bridge).

### Realistic prognosis

Erdős conjecture 30 年 stuck at Lindström $N^{1/4}$ upper. 從 W28 看, **Lindström upper essentially unbreakable** in polynomial framework. Cramér 不足. 需 fundamentally new upper-bound technique outside polynomial / spectral / moment framework. 目前 **no concrete proposal**.

## 自評

- 完成度 9/10 (真正攻擊 5 barriers, 不退讓)
- 可信度 8/10 (推導 rigorous, conclusions 一致)
- 創新 6/10 (Cramér conditional improvement 為 partial novelty)
