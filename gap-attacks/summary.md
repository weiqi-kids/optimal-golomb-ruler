# Phase 4 間隙攻擊總結

## §1. 全間隙索引表

| 編號 | 名稱 | 嚴重度 | 最終狀態 | 影響的定理 | 攻擊輪數 |
|------|------|--------|----------|-----------|---------|
| 001 | 定理 5.1 Step 4 之 H(X+Y) → H(X-Y) 過渡邏輯不清 | blocking | 主 agent 直接修補 | 定理 5.1 | 0 |
| 002 | 定理 5.2 Step 6 之 conditional argument 依賴 distributional LLL（外部結果） | technical | 條件性封閉 + 明示 | 定理 5.2 | 0 |
| 003 | (★★) 之意義與 perfect ruler 非存在性連結說明不足 | trivial | 主 agent 自處理 | 定理 5.3 | 0 |
| 004 | 詞句/格式微調 | trivial | 主 agent 自處理 | 全文 | 0 |

**所有 blocking/technical 間隙以主 agent 直接修補處理**——因為：
- 001 為**邏輯重組**而非新數學工作
- 002 為**標準引用**之明示化（distributional LLL 為 Haeupler-Saha-Srinivasan 2011 之標準結果，不依賴本問題之 Sidon 結構，故引用合法）
- 003, 004 為 trivial

**故 Phase 4 結尾**：proof.md draft 完整，無需派遣 sub-agent 進行間隙攻擊。直接進入 Phase 5 審查。

## §2. Trivial 間隙自處理紀錄

### 003: (★★) 意義說明
原本對 (★★) 之表述未充分連結到「為何 perfect ruler 在 polynomial method 下無解」。在 proof.md §5.3 與 §6.3 補充：(★★) 為 perfect ruler 之完整 polynomial 刻畫，但其係數對任何 perfect ruler 自動相容，故純係數對比無法產生矛盾。此 informative observation 即為 (★★) 之主要貢獻。

### 004: 詞句格式
- 統一「Lovász Local Lemma」之書寫
- 統一「Erdős-Turán」之拼寫（連字符版）
- 統一 G(n), F(N) 之 italic / 非 italic 使用

## §3. 條件性封閉之 blocking/technical 間隙

### 002: Conditional argument

定理 5.2 Step 6 之 conditional argument「在 $\bigcap \overline{E}$ 條件下 $E[|S|]$ 接近 $pN$」依賴 distributional LLL（Haeupler-Saha-Srinivasan 2011），這是**獨立**於本問題的 LLL 文獻成果。

**處置**：
- 在 proof.md §5.2.2 Step 6 明示「by distributional LLL (Haeupler-Saha-Srinivasan 2011)」
- 在 §9.6「已知可改進處」標明此為條件性結果
- 在 §5.2 之定理 5.2 不重新陳述為「無條件」，而保留「依賴標準 distributional LLL 機制」之語氣

此處不視為 blocking 因為：
1. Haeupler-Saha-Srinivasan 2011 為**標準工具**，不依賴 Sidon 結構，引用合法
2. 完整證明可從 algorithmic LLL (Moser-Tardos 2010) 之分析中蘊含，本文之 polynomial-time algorithm 已給出 explicit derandomization

## §4. Phase 5 審查 prompt 之指引

派遣審查 sub-agent 時應**明確告知**：
- 002 為條件性技術 gap，已標明
- 003, 004 已自處理
- 重點審查：
  - 定理 5.1 之熵論證是否真為「新角度」還是仍偽裝為 second moment
  - 定理 5.2 之 LLL 推導是否嚴格（dependency degree、bad pattern 計數）
  - 定理 5.3 之 (★★) 是否為真新觀察還是已知 Fourier identity 之偽裝
  - §6 之 informative failure 分析是否誠實精確
  - 全文是否真避開了 R1/R2/R3 之禁用清單
