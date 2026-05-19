# Round 1 Review — Fresh-eyes（sub-agent ad7928f598d6190a7, opus）

## 7 維度評估摘要

1. 邏輯正確性：**有嚴重問題**（下界證明手段與摘要不符；bad pattern 計數實質與 ET 二階動量同源）
2. 數學嚴謹性：**需修改**（13.22 vs 13.19 數值差；Step 6 黑盒過度；B、D 推導未給）
3. 結構與流暢度：通過
4. 表述精確性：**有嚴重問題**（摘要誇大）
5. 完整性：需修改
6. 讀者友好性：通過
7. 潛在問題：**有嚴重問題**（P7 禁用清單合規性；P3 (★★) novelty 高估；P4 過強斷言；P5 cyclotomic 等價過武斷）

## Blocking Issues

1. **摘要對下界證明描述誤導**（P1）：摘要稱「透過 Shannon entropy 之子模性」但實際下界 G(n) ≥ n(n-1)/2 來自 §5.1 Step 3 純鴿籠論證；Step 4 熵論證給較弱結果 (L ≥ n^{2-1/n}/2)。修正方向：摘要改為「透過差集計數論證並輔以熵語言之詮釋」。

2. **Bad pattern 計數 B ≤ N³/12 之獨立推導缺失，且與 ET 二階動量同源**（P7）：計數加法四元組之核心步驟（Σ C(|R(s)|,2)）與 Erdős-Turán 之 Σr(s)² 為同一數學內核；禁用清單合規性可疑。修正方向：(a) 給完整推導；(b) 明確區分「組合計數 vs 第二動量 + Cauchy-Schwarz」（前者為基本計數，後者為禁用之 ET 技術）；(c) 調整禁用清單表述。

3. **「正確漸近指數」表述模糊**（P6）：「指數」可能被誤讀為「常數正確」；實際只證 G(n) = O(n²) 之 order。修正方向：改為「正確 polynomial order」並明確區分 order vs constant。

## Nice-to-have（7 個）

1. 13.22 vs 13.189 = 8√e 之數值來源（修正為 8√e）
2. Step 6 黑盒過度，補 1-2 頁 sketch 或明確 cite Lemma 編號
3. Dependency degree D ≤ 4N²-1 推導
4. 「條件性 gap」用詞改為「文獻依賴 / 外部引理」
5. (★★) novelty 表述降級
6. 「機率方法固有極限」斷言弱化
7. §6.3 cyclotomic ≡ mod-d 等價聲明弱化

## Optional（3 個）

1. Step 5 Sidon 熵等價刻畫具體陳述
2. 常數比較表
3. 熵方法改進空間（Loomis-Whitney / Shearer）

## 總評

Major Revision。核心數學骨架正確，但表述精確性與禁用清單合規性需大幅調整。
