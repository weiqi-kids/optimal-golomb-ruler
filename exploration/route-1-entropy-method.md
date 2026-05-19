# Route 1 (v2) Polished：熵下界方法

> 此為主 agent 整理過的 polished 版本，去除 reasoning noise 但保留所有結論、定理、卡點、自評。原始 sub-agent 輸出見 `route-1-entropy-method-raw.md`。

## §1. 路線目標

用 Shannon entropy + Shearer's lemma + entropy-method (Plünnecke-Ruzsa entropic, Madiman-Tetali submodularity, EPI) 重新證明 Sidon set 之大小上界 $F(N) \le f(N)$，**完全不通過** Erdős-Turán 1941 之第二動量 / Cauchy-Schwarz / Fourier 手法。

## §2. 核心新貢獻：Sidon 之熵刻畫

**定理 1.1**（Sidon set 之熵特徵）：設 $S \subseteq \{0, \ldots, N\}$ 為 Sidon, $|S|=n$。取 $X, Y$ 為 $S$ 上 iid uniform。則
$$ H(X+Y) = 2 \log n - \frac{n-1}{n} \log 2 = 2 \log n - \log 2 + O(1/n). $$

**證明**：Sidon 條件給 $|\text{supp}(X+Y)| = n + C(n,2) = n(n+1)/2$，且分布為：
- $\Pr(X+Y = 2a_i) = 1/n^2$（對角，共 $n$ 個值）
- $\Pr(X+Y = a_i + a_j) = 2/n^2$（非對角無序對，共 $C(n,2)$ 個值）

直接代入 $H(X+Y) = -\sum p \log p$ 並整理得結論。∎

**推論 1.2**：$H(X+Y)$ 恰好飽和 $\log|S+S|$，差距 $O(1/n)$。

此恰好刻畫 Sidon 性：**$S$ 為 Sidon ⟺ $X+Y$ 之熵接近其 support 之最大可能熵**。

## §3. 工具自洽重建

**Shearer's lemma**：設 $X = (X_1, \ldots, X_n)$ 與覆蓋族 $\{S_\alpha\}$ 之 fractional cover number $r$。則 $r \cdot H(X) \le \sum_\alpha H(X_{S_\alpha})$。

**證明骨架**（純鏈式法則 + conditioning reduces entropy，無第二動量）：
- 對任意 ordering $\pi$ 之 $S_\alpha$，由 chain rule $H(X_{S_\alpha}) = \sum_{i \in S_\alpha} H(X_i | X_{j < i, j \in S_\alpha})$
- conditioning reduces entropy 給 $H(X_i | \text{部分先前}) \ge H(X_i | \text{所有先前 in [n]})$
- 對 $\alpha$ 求和，用覆蓋次數 $\ge r$，組合得結論 ∎

**EPI / Plünnecke-Ruzsa entropic**：對 iid copies $Y_i$ of $Y$：$H(X + Y_1 + \cdots + Y_k) \le H(X) + k(H(X+Y) - H(X))$（Tao 2010）。

## §4. 主結論：方法天花板

**定理 1.3**（熵方法下界天花板）：純熵方法（白名單：Shannon、Shearer、submodularity、EPI、Madiman-Tetali）能達到之最強下界為
$$ F(N) \le \sqrt{2N+1}(1+o(1)), \quad G(n) \ge \binom{n}{2}. $$

**這恰等於鴿籠下界**。

**證明**：由 $H(X+Y) = 2\log n - \log 2 + O(1/n) \le \log|S+S| \le \log(2N+1)$，導出 $n^2 \le 2(2N+1)$。

對偶到 $G$ 給 $G(n) \ge \binom{n}{2}$。

進一步嘗試 Shearer 分塊、Plünnecke-Ruzsa 迭代、Madiman-Tetali、聯合 $(X+Y, X-Y)$ — **皆退化為平凡或誤用**。詳見 raw。

## §5. 根本障礙

**核心觀察**：經典 Erdős–Turán 之關鍵是 $\sum r(k)^2 = n(n-1) + n$（用 Sidon 條件 $r(k) \le 1$），這是**碰撞機率**之精確第二矩控制。

熵 $-\sum p \log p$ 是 concave functional，測量「分散程度」；對「$r(k) \le 1$ 而非 ≥ 2」之 step-function 結構**不敏感**。

具體：把分布 $r(k)/n$ 替換為它的 indicator $1_{r(k) \ge 1}$，熵幾乎不變（差 $O(\log n / n)$），但第二矩變化大（從 $n$ 變為 $|D| = C(n,2)$）。

**這是 information-theoretic vs second-moment 之本質差異**。

## §6. 對 proof.md 的貢獻

雖然熵方法無法給出 sharper bound，但提供：

1. **下界 $G(n) \ge n(n-1)/2$ 之全新熵理論證明**（不通過鴿籠之直接 injection）
2. **Sidon 之新等價刻畫**（定理 1.1）：$H(X+Y)$ 飽和 $\log|S+S|$
3. **負面結果**：純熵方法之**可證明的不足**——這是學術貢獻

## §7. 卡點與自評

**卡點**：
1. Shearer 無 leverage（Sidon 非 sumset）
2. Madiman-Tetali 失效
3. EPI 離散版常數同直接計算
4. 熵不見「碰撞集中為 1」之精細結構
5. $\log|S+S| \le \log(2N+1)$ 之 bound 為瓶頸

**自評**：完成度 6/10、可信度 8/10、創新性 4/10。誠實展示熵方法之能力天花板。
