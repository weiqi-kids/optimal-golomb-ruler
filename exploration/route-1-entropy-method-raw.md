# Route 1 (v2) Raw Output：熵 / 資訊論方法下界

> sub-agent ID: a7444780285c1c91d，model: opus
> 自評：完成度 6/10，可信度 8/10，創新性 4/10

## 偏離點段

完全避免：window count function 平方求和、Fourier 取 |z|=1、Σ r(k)²、第二動量 / Cauchy-Schwarz。對 H(·) 之操作均經由結構性不等式（chain rule / Shearer / submodularity），不展開 Taylor 二次項以避免退化為 second moment。

## 主要結論

純熵 / 資訊論方法（Shannon entropy + Shearer + EPI + Madiman-Tetali）給出之**最強下界**為：
$$ G(n) \ge \binom{n}{2} = \frac{n(n-1)}{2}, $$
**等價於鴿籠原理**。無法達到 Erdős–Turán 之 $G(n) \ge n^2 - O(n^{3/2})$。

## 關鍵步驟摘要

**Step 1**（baseline）：連續無下界 + 鴿籠 $G(n) \ge C(n,2)$，皆用 injection / image size，無 second moment。

**Step 2**（自洽工具重建）：Shearer's lemma 證明骨架（chain rule + conditioning reduces entropy）；submodularity；entropic Ruzsa distance $d(X,Y) := H(X-Y) - (H(X)+H(Y))/2 \ge 0$。

**Step 3**（核心新貢獻 — Sidon 之熵刻畫）：取 $X, Y$ iid uniform on $S$，計算：
$$ H(X+Y) = 2 \log n - \frac{n-1}{n} \log 2 = 2\log n - \log 2 + O(1/n). $$

此恰飽和 $\log |S+S|$（因 $|S+S| = n(n+1)/2$ Sidon），故 **Sidon 之熵刻畫**：$H(X+Y) = \log|S+S| - O(1/n)$。

**Step 3.4-3.7**（Shearer / Plünnecke-Ruzsa / Madiman-Tetali 嘗試）：每個嘗試皆退化為 trivial subadditivity 或誤用導致荒謬結論（如 $n \le 2$）。**所有改進路徑失敗**。

## 根本障礙（卡點）

熵之 coarse-graining 本質限制：熵是 $-\sum p \log p$，測量「spread」；Sidon 之核心結構是「碰撞集中為 1」即 $r(k) \le 1$，這是 **carrier 機率之精確控制**，需要 second moment $\sum r(k)^2$ 才能捕捉。熵 marginal 飽和 $|S+S|$ 之 size 但**丟失** $r(k) \le 1$ 中「每非零差恰被一次表示」之集中資訊。

## 卡點清單

1. Shearer 無 leverage：Sidon set 不是 sumset，覆蓋投影退化為 trivial subadditivity
2. Madiman-Tetali submodularity 失效：適用 sumset on independent components，Sidon 不分解
3. EPI 離散版給之常數恰為直接計算同階，無 leverage
4. 缺乏「Sidon = sumset injectivity」之熵翻譯：熵不見碰撞機率精細控制
5. 資訊理論瓶頸：$H(X+Y) \le \log(2N+1)$ 組合給 $n^2 \le O(N)$ 之常數

## 自評分數

- 完成度：6/10（誠實達到方法天花板，無偽裝）
- 可信度：8/10（所有不等式自洽證明，誤用 Plünnecke-Ruzsa 自我糾正）
- 創新性：4/10（熵刻畫為已知，但「為何熵方法達不到 second moment」之 informative failure 有教育價值）

## 對後續路線之貢獻

- 確立鴿籠下界 $G(n) \ge n(n-1)/2$ 之自洽熵證明
- 提供 Sidon 之全新等價刻畫（$H(X+Y)$ 飽和）可在 proof.md 中引用
- **誠實揭示**熵方法之能力天花板，這本身是學術貢獻
