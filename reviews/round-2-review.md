# Round 2 Review — Fresh-eyes Sanity Check（sub-agent ad167c2d8b53a757c, opus）

## 7 維度評估摘要

1. 邏輯正確性：需修改（liminf/limsup 表述）
2. 數學嚴謹性：需修改（HSS 2011 引用之 conditional 性質）
3. 結構與流暢度：通過
4. 表述精確性：**有嚴重問題**（B2、B3）
5. 完整性：需修改
6. 讀者友好性：通過
7. 潛在問題：**有嚴重問題**（B1、B3）

## Blocking Issues（3 個）

**B1**: 定理 5.4 之 「$\liminf$ 與 $\limsup$ 同界於 $[1/2, 8\sqrt{e}]$」誤導讀者以為兩者已知落在此區間之具體位置。正確表述應為 $1/2 \le \liminf \le \limsup \le 8\sqrt{e}$，且 $\liminf = \limsup$ 是否成立（Erdős-Turán 猜想 $\lim G(n)/n^2 = 1$）為開放問題。

**B2**: 上界 $G(n) \le 8\sqrt{e} n^2 (1+o(1))$ 依賴 Haeupler-Saha-Srinivasan 2011 之 distributional LLL 為外部 lemma，但主定理陳述（定理 5.2、5.4）未明示此 conditional 性質。下界自含 vs 上界 conditional 之不對稱必須明示。

**B3**: §6.3 與摘要之「polynomial method 對 Sidon 基本失效」斷言過強。未系統檢視 polynomial method 各變形（slice rank、Croot-Lev-Pach、Stepanov、Guth-Katz）對 Sidon 之適用性即下結論。需降級為「本文未發現直接應用」+「是否存在達到自含證明之 polynomial method 變形仍開放」。

## Nice-to-have（6 個）

N1: Bad pattern 計數 N³/12 需驗算（reviewer 質疑為 N³/3，主 agent 重驗結論：N³/12 正確；reviewer 漏算 C(k,2) ≈ k²/2 之 1/2 因子）

N2: §5.1 Step 4-5 熵詮釋之冗餘性明示

N3: 與 Lindström 1969 之比較（其用初等不等式達 $G(n) \le n^2 + O(n^{3/2})$，這對「精細精度需要算術結構」之主題提供反例）

N4: (★★) 恆等式定位（補一句「為 autocorrelation 之直接展開，非獨立 lemma」）

N5: $o(1)$ 之收斂速率明示

N6: C1 之精確表述（區分 ET 第二動量「下界推導」vs 本文 bad pattern「LLL 結構分析」）

## Optional（3 個）

O1: §5.2 self-contained 補述
O2: §6 量化非算術 vs 算術之代價
O3: 摘要降低 novelty 預期
