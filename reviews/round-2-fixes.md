# Round 2 Fixes

## Issue B1（blocking）: 定理 5.4 之 liminf/limsup 表述
**原始 issue**：「同界於 $[1/2, 8\sqrt{e}]$」誤導讀者以為 $\liminf = \limsup$ 已知。
**修正方式**：
- 摘要改為「$1/2 \le \liminf \le \limsup \le 8\sqrt{e}$」並明示「$\liminf = \limsup$ 之命題為本文未證之問題」
- 定理 5.4 重寫，明示 (a) liminf ≥ 1/2、(b) limsup ≤ 8√e、(c) 兩者相等性未證
**驗證**：表述精確且誠實，不再隱含「兩者已知具體值」
**連帶影響章節**：摘要、§5.4、§7.1（已調整）

## Issue B2（blocking）: 上界 conditional 性質未在主定理陳述明示
**原始 issue**：HSS 2011 為外部 lemma，但定理 5.2/5.4 陳述未冠以「conditional on」標記。
**修正方式**：
- 定理 5.2 標題加「conditional on Haeupler-Saha-Srinivasan 2011 distributional LLL」
- 定理 5.4 標題加「上界 conditional on HSS 2011」
- 摘要明示「下界完全自含 vs 上界 conditional」之不對稱
- 在 §5.2 主定理後段補「本文之自含內容」清單與「未在本文重證」之說明
**驗證**：讀者可清楚識別 conditional 範圍
**連帶影響章節**：摘要、§5.2、§5.4

## Issue B3（blocking）: §6.3 polynomial method 斷言過強
**原始 issue**：未系統檢視 polynomial method 各變形即宣稱「基本失效」。
**修正方式**：
- 摘要降級為「本文嘗試之 polynomial method 路徑未突破」
- §4.3、§6.3 改為「本文嘗試之兩條 polynomial method 路徑」+「polynomial method 之全域變體未窮舉」+「Lindström 1969 用初等不等式達到 O(n^{3/2}) 為反例」
- 明示「精細精度必須來自算術結構」之強斷言**不成立**
**驗證**：表述限定於「本文嘗試之路徑」，不過度推廣
**連帶影響章節**：摘要、§4.3、§6.3、§9.4

## Nice-to-have 處理摘要

- N1（B = N³/12 vs N³/3 之疑慮）：主 agent 重驗 reviewer 漏算 C(k,2) ≈ k²/2 之 1/2 因子；N³/12 正確，**無需修正**
- N2-N6：在 B1-B3 之修正中已隱含處理或標明，**保留不修**作為「已知可改進處」記於 §9.6
- O1-O3：optional，**不修**

## 整體驗證

- 全文已從第 1 輪 reviewed-round1 → reviewed-round2
- 三條 blocking 全修
- nice-to-have 主要保留標明於 §9.6
- 不引入新依賴，不破壞既有推導
