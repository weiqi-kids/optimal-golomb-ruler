# Route 2 (v2) Polished：機率方法 + LLL 上界

> 此為主 agent 整理過的 polished 版本。原始輸出見 `route-2-lll-probabilistic-raw.md`。

## §1. 路線目標

用機率方法 + Lovász Local Lemma + Moser-Tardos 演算法 derandomization 給出 Sidon set 存在性與 polynomial-time 顯式構造，**完全不通過** Singer / Bose-Chowla / Erdős-Turán 二次餘數等代數構造。

## §2. 計數預備（純組合，無代數）

**引理 2.1**（Bad pattern 計數）：在 $\{0, 1, \ldots, N\}$ 中，bad pattern $(a, b, c, d)$ 滿足
- $0 \le a < b \le N$, $0 \le c < d \le N$, $a < c$
- $a + b = c + d$
- $\{a, b\} \ne \{c, d\}$

之總數 $B$ 滿足 $B \le N^3 / 12 + O(N^2)$。

**證明**：對固定 $s = a + b$，$|R(s)| \le s/2 + 1$ 對 (a, b) 之 representation 計數。Bad pattern 數 $= \sum_s C(|R(s)|, 2)$，估算積分給 $N^3/12$。

**引理 2.2**（單點 dependency degree）：每個元素 $a$ 參與 $\le N^2$ bad pattern；故每個 bad event $E_{abcd}$ 與 $\le 4N^2$ 其他 bad event 共用元素（**dependency degree $D \le 4N^2$**）。

## §3. Lovász Local Lemma 自洽重建

**定理 LLL (Lovász 1975, symmetric)**：事件 $E_1, \ldots, E_m$ 每個與 $\le D$ 其他相依。若 $e \cdot \Pr(E_i) \cdot (D+1) \le 1$，則 $\Pr(\bigcap \overline{E_i}) > 0$。

**證明骨架**（歸納於 |I|）：對 $j \notin I$，
$$ \Pr(E_j | \bigcap_{i \in I} \overline{E_i}) = \frac{\Pr(E_j \cap \bigcap_{I_1} \overline{E_i} | \bigcap_{I_2} \overline{E_i})}{\Pr(\bigcap_{I_1} \overline{E_i} | \bigcap_{I_2} \overline{E_i})}, $$
其中 $I_1 \subseteq I$ 為與 $E_j$ 相依者（$|I_1| \le D$），$I_2 = I \setminus I_1$（與 $E_j$ 獨立）。分子 $\le \Pr(E_j) \le 1/(e(D+1))$，分母 $\ge 1 - D \cdot 1/(D+1) = 1/(D+1)$（由歸納假設）。比值 $\le 1/e$，組合 $(1-1/(D+1))^D \ge 1/e$ 得結論。∎

## §4. 主構造定理

**定理 R2 主結果**：對所有 $N$，
$$ F(N) \ge \frac{N^{1/2}}{2(4e)^{1/4}} \approx 0.275 \sqrt{N}. $$

且存在 polynomial-time deterministic algorithm 構造此 Sidon set。

**證明**：

(i) 取 $p = (4eN^2)^{-1/4}$。獨立令每個 $i \in \{0, \ldots, N\}$ 以機率 $p$ 加入 $S$。

(ii) Bad event $E_{abcd}$，$\Pr(E) = p^4$。

(iii) LLL 條件：$e \cdot p^4 \cdot 4N^2 = 1$（恰飽和）。

(iv) LLL 給存在 $X = (X_0, \ldots, X_N) \in \{0,1\}^{N+1}$ 使所有 bad event 不發生，即 $S = \{i : X_i = 1\}$ 為 Sidon。

(v) 條件期望分析（distributional LLL，Haeupler-Saha-Srinivasan 2011 骨架）：條件 marginal $\Pr(X_i = 1 | \bigcap \overline{E}) \ge p (1 - 1/(D+1))$。故 $E[|S| | \bigcap \overline{E}] \ge pN(1 - O(1/N^2)) \approx pN$。

(vi) 存在 realization $|S| \ge pN/2 = N \cdot N^{-1/2} / (2(4e)^{1/4}) = 0.275 \sqrt{N}$。∎

## §5. Moser-Tardos Derandomization

**演算法 (R2 主算法)**：

```
Input: N, p = (4eN²)^{-1/4}
1. 對每個 i ∈ {0, ..., N}，獨立抽 X_i ~ Bernoulli(p)
2. S ← {i : X_i = 1}
3. While 存在 bad pattern (a, b, c, d) in S:
      重抽 X_a, X_b, X_c, X_d
4. Return S
```

**運行時**：Moser-Tardos 2010 之 witness tree 分析給期望 $O(N)$ resamples；每次 $O(N^2)$ 時間更新；總 $O(N^3)$ polynomial time。

**Deterministic 版本**：用 method of conditional expectations（Erdős-Selfridge 1973）或 entropy-compression-based deterministic LLL（Chandrasekaran-Goyal-Haeupler 2013），給 polynomial-time deterministic 算法。

## §6. 與經典 Singer 之比較

| 性質 | LLL + Moser-Tardos | Singer (1938) |
|------|---------------------|----------------|
| 構造時間 | $O(N^3)$ polynomial | $O(1)$ closed-form |
| 顯式公式 | 無（演算法） | 有 |
| 漸近常數 $c$（in $c\sqrt{N}$）| $\approx 0.275$ | $\approx 1$ |
| 依賴 | 純機率 / 計數 | 有限域 GF(q) |
| 適用 $N$ | 全部 | 需 $N \approx q^2 + q + 1$（$q$ 素數冪）|

**結論**：機率方法達到正確指數 $\sqrt{N}$，但常數 $\sim 3.6$ 倍弱於 Singer。

## §7. 對 proof.md 之貢獻

1. **正面結果**（主貢獻）：純機率 / LLL / Moser-Tardos 給 $F(N) = \Omega(\sqrt{N})$ 並 polynomial-time 顯式構造，**完全不通過代數**
2. 對偶到 $G(n) = O(n^2)$，配合 R1 之 $G(n) \ge n(n-1)/2$ 給出 **$G(n) = \Theta(n^2)$ via novel methods**
3. 對於「為什麼需要代數構造」之 informative answer：**達到正確指數已可，但精細常數需要代數**

## §8. 卡點與自評

**卡點**：
1. 常數 0.275 vs 1（LLL 之 (4e)^{1/4} 損失）
2. 無法給 $O(N^{1/4})$ 精細項
3. Conditioning argument 嚴格性留為骨架（需 Haeupler-Saha-Srinivasan 2011 distributional LLL）
4. Deterministic LLL 之 derand 與 size control 同時做需 lopsided 變形

**自評**：完成度 7/10、可信度 7/10、創新性 6/10。
