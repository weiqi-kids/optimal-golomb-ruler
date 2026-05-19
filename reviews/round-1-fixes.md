# Round 1 Fixes

## Issue 1（blocking）: 摘要對下界證明手段誤導
**原始 issue**：摘要稱「透過 Shannon entropy 之子模性」得 G(n) ≥ n(n-1)/2，但實際 §5.1 Step 3 為純鴿籠論證；Step 4 之熵論證給較弱結果。
**修正方式**：摘要改為「透過差集 cardinality 之鴿籠論證（並輔以熵語言之等價刻畫）」。明示熵之貢獻在於「揭示 Sidon set 之新等價條件」而非「強化下界本身」。
**驗證**：表述與 §5.1 實際證明結構一致
**連帶影響章節**：摘要、§5.1 Step 4-5

## Issue 2（blocking）: Bad pattern 計數 B ≤ N³/12 之獨立推導缺失
**原始 issue**：計數論證實質與 Erdős-Turán 二階動量同源，禁用清單合規性可疑
**修正方式**：
- §5.2 Step 3 給出完整推導：兩段積分 ∫_0^{N+1} s²/8 ds ≈ N³/24 各段
- 明示「組合計數 vs 第二動量 + Cauchy-Schwarz」之區分：前者為基本計數（容許），後者為 ET 之特定下界推導路徑（禁用）
- 在摘要「方法論貢獻」段補「重要區分」框，說明此邊界
**驗證**：B ≤ N³/12 之推導自含；禁用清單合規性明確
**連帶影響章節**：摘要、§5.2 Step 3-4

## Issue 3（blocking）: 「正確漸近指數」表述模糊
**原始 issue**：「指數」可能被誤讀為「常數正確」
**修正方式**：通篇將「正確漸近指數」改為「正確 polynomial order（指數 2）」；明確區分 order vs constant
**驗證**：表述精確，常數 8√e ≈ 13.19 vs Singer 之 1 之差距獨立明示
**連帶影響章節**：摘要、§5.4、§6.2

## Nice-to-have 處理

- N1（13.22 → 8√e ≈ 13.19）：通篇修正為精確值 $8\sqrt{e}$，數值 13.189
- N2（Step 6 sketch）：標明「依賴 HSS 2011 distributional LLL」之外部 lemma
- N3（D ≤ 4N² 推導）：§5.2 Step 4 補完整計數推導
- N4（「條件性 gap」用詞）：§9.6 改為「文獻依賴 / 外部 lemma」
- N5（(★★) novelty 降級）：摘要與 §5.3 明示「為 autocorrelation 之 polynomial 形式重寫，novelty 在於形式陳述」
- N6（「機率方法固有極限」斷言弱化）：§6.2 改為「LLL 框架達不到常數 1 為標準觀察；變體之能力為開放問題」
- N7（cyclotomic 等價聲明弱化）：§9.6 補「等價聲明僅在數值代入之意義下成立；是否存在 norm 變形避開此退化為開放」

## Optional 處理

- O1（Step 5 熵等價刻畫）：在推論 5.1.1 中已陳述
- O2（常數比較表）：留至日後增補
- O3（熵改進空間）：§6.1 註記「混合方法為開放」

## 整體驗證

- proof.md 從 draft → reviewed-round1
- 3 blocking 全修，7 nice-to-have 大部分修，3 optional 部分修
- 為 Round 2 fresh-eyes sanity check 之輸入
