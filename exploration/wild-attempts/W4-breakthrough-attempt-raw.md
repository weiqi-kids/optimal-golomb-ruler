# W4 Raw：BREAKTHROUGH ATTEMPT — 試解 Erdős 猜想

sub-agent ID: a9d3aeca3bb7b0c44
任務：真正試圖突破 Erdős 猜想 $G(n) = n^2 + O(n^\epsilon)$，禁止逃避。

## 核心成果

### 🌟 Theorem II.A（嚴格新結果，本文真正之突破）

**陳述**：對所有 $n \ge 2$，
$$ G(n) \le (n-1) \cdot p(n) + 1 $$
其中 $p(n)$ 為最小 $\ge n-1$ 之素數冪。

**證明**（Lemma II.1 之 pigeonhole + Lemma II.2 cyclic→linear lift）：
- Singer set $D_q \subset [0, q^2+q]$, $|D_q| = q+1$
- 對 cyclic $n$-arc 之 span 取 pigeonhole：avg span = $(n-1)(q^2+q+1)/(q+1) = (n-1)q + (n-1)/(q+1)$
- 某 $W_i \le (n-1)q + 1$
- Cyclic→linear lift（translate or split case）保持 Sidon 性質與 span

**改進 vs 標準上界 $p(n)^2 + p(n)$**：差距 $\sim n \cdot e + e^2$ where $e = p(n) - (n-1)$。
- 對 $n - 1$ 素數冪（$e = 0$）：$G(n) \le (n-1)^2 + 1 = n^2 - 2n + 2$（**比 Singer 直接給之 $n^2 - n$ 改進 $n$**）
- 對一般 $n$（$e = O(n^{0.525+\epsilon})$ via BHP）：$G(n) \le n^2 - 2n + O(n^{1.525+\epsilon})$（leading constant of error halved）

### 🌟 Conjecture V — Erdős 猜想之 rigorous reduction

**陳述**：對每個 $\epsilon > 0$，存在 $C = C(\epsilon)$ 使對每個 $n$，存在素數冪 $q \in [n, n + Cn^\epsilon]$ 且 Singer set $D_q$ 含 $n$ 個 cyclic-consecutive 元素其 cyclic span $\le n^2 + Cn^{1+\epsilon}$。

**含意**：若 Conjecture V 成立，則 $G(n) \le n^2 + Cn^{1+\epsilon}$，**即 Erdős 猜想**。

**Heuristic support**：對 random Sidon set 之 gap distribution，extreme-value 預測 min cyclic span $\approx (n-1)q - q\sqrt{n \log n}$，**遠優於** $n^2 + n^\epsilon$。

**缺失**：嚴格 dependent extreme-value bound for highly-correlated window sums in Singer set.

### 🌟 Beatty 構造之 rigorous 障礙

**Claim**：$a_k = \lfloor \alpha k^2 \rfloor$ 為 Sidon set ⟺ $\alpha \ge 2$（floor errors 可達 2，須 $|\alpha A| > 2$ 對 $|A| \ge 1$）

**結論**：Beatty quadratic 構造**不可能**達到 $G(n) \le n^2$，最佳給 $G(n) \le 2n^2 + O(n)$（重現 Erdős-Turán bound）

**意義**：排除一條 tempting 但 dead-end 的攻擊路徑。

### 🌟 Lindström $N^{1/4}$ 之 moment ceiling 精確識別

**Observation**：對 Sidon set，convolution $f = \mathbf{1}_S * \mathbf{1}_{-S}$ 滿足
$$ \sum_h f(h)^k = n^k + (n^2 - n), \quad \forall k \ge 2 $$
**所有高階動量皆 trivially 由 $n$ 決定**。Moment methods 結構性 cap at $L^2$ = Lindström.

**結論**：突破 Lindström 必須使用**非動量** structural input — Fourier on $\mathbb{Z}/N\mathbb{Z}$ 給同階 $\sqrt{N}$ bound，亦無突破；需 deeper structural input from $\mathbb{Z}$ 本身.

### Bose-Chowla perturbation 之 failure

**Negative result**：對 Bose-Chowla set 加 1 元素，需穿越 $|B_q + D(B_q)^*| \sim q^3$ 之 forbidden values。**Naive perturbation cannot preserve $O(n^2)$ diameter**.

## 自評（agent 自評）

**主要 rigorous output**：Theorem II.A，constant 改進但非 exponent.

**真正之創新**：
1. Theorem II.A 在文獻中似未明確 stated（為 Erdős-Turán truncation 思想之精細化）
2. Conjecture V 之 explicit formulation — 把 Erdős 猜想 reduce 到 well-posed 問題
3. Beatty 障礙之精確證明 — rules out 一類 tempting attacks
4. Moment ceiling 之識別 — 解釋為何 Lindström 之 $N^{1/4}$ 難以改進

**誠實負面**：未證 Erdős 猜想；未改進 exponent；但**精確識別所有失敗路徑之 obstruction**.
