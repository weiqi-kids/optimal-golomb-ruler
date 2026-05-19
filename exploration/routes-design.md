# Phase 3a-v2：路線設計藍圖（重設計，新穎方法）

> **背景**：第一輪三條路線（Erdős–Turán 二階動量、Singer/Bose-Chowla、奇偶性窮舉）被用戶 redirect，認為是教科書三件套，違反規約「不給保守教科書答案」。第一輪輸出保留於 `rejected-classical/` 作為 baseline 對照。

## §1. 設計原則

- **每條路線禁用一份明確的「經典手法清單」**，sub-agent 不得換皮使用
- 即使結論相同（畢竟 G(n) ~ n² 是已證事實），**證明路徑必須非標準**
- 「換符號叫法」（如把 r_S(k) 改叫 d_S(k) 或 Fourier 變換）不算新方法 —— 必須**核心推理工具**不同
- 仍要互補：分別攻擊下界、上界、結構，組合給完整答案

## §2. 三條新路線

### Route 1：**熵下界**（Entropy / Information-Theoretic Lower Bound）

**核心新方法**：Shannon entropy + 子模性 + Shearer's lemma + entropy power inequality (EPI)。

**核心推理鏈構想**：
1. 取 X 為 S 上之 uniform 隨機變數（H(X) = log n）
2. 取 Y 為 S 上獨立同分布之 uniform RV
3. **Sidon 性質的熵刻畫**：S 為 Sidon ⟺ X + Y 在「無序對 + 對角」之 support 上之熵達到 log(C(n,2) + n) ≈ 2 log n - O(1)
4. **Shearer's lemma 應用**：將 [0, N] 切成 dyadic 視窗或 mod-p 桶；每個桶內 S 的熵投影受 cardinality 限制；組合不等式給 F(N) 的熵上界
5. **EPI 或 Plünnecke-Ruzsa 經由熵**（Tao-Vu 風格）：H(X+Y) ≤ (3/2) H(X) for sumsets with bounded doubling；用 Sidon 之強條件（doubling = (n+1)/2 ≈ n/2）

**目標下界**：能否經由熵方法得到 F(N) ≤ √N + O(N^{1/4})？若達不到，給出能達到的最佳階。

**禁用清單**：
- ❌ Cauchy-Schwarz on Σ f(x)² where f(x) = |S ∩ [x, x+u)|
- ❌ 第二動量 / variance 計算
- ❌ Fourier coefficients of 1_S evaluated at roots of unity（這實質是二階動量的對偶）
- ❌ 直接計數差數 r(k)

**允許**：Shannon entropy、conditional entropy、Shearer lemma、submodularity、entropy power inequality、relative entropy、Kullback-Leibler。

**預期失敗模式**：熵方法可能只給較弱的 F(N) ≤ √(N log N) 等次優界；若如此，需誠實標明「方法天花板」並對比經典結果。

### Route 2：**機率上界 + Local Modification**（Probabilistic Construction with Lovász Local Lemma）

**核心新方法**：隨機構造 + Lovász Local Lemma（LLL）+ 變量修補（alteration / deletion） + 顯式 derandomization。

**核心推理鏈構想**：
1. **隨機 ruler**：對 p ∈ (0, 1) 待定，獨立每個 i ∈ [0, N] 以機率 p 加入 S
2. **Bad event**：對每個 (a, b, c, d) ∈ [0, N]^4 滿足 a + b = c + d 且 {a, b} ≠ {c, d}，定義 E_{abcd} = "a, b, c, d 皆在 S"
3. **LLL 不等式**：若 Pr(E_{abcd}) ≤ p̃ 且 max dependency degree ≤ D，當 e · p̃ · (D + 1) ≤ 1 ⟹ 存在 S 全避所有 bad events
4. **Alteration 變形**：取隨機 S，刪除每個 bad event 至少一個元素，得 Sidon set；分析 E[|S| - deletions]
5. **Derandomization**：用 method of conditional expectations 把上述隨機構造變顯式 polynomial-time algorithm

**目標上界**：能否經由 LLL + alterations 得到 F(N) ≥ Ω(√N)？若需要 log 因子，明確標出（如 F(N) ≥ √N / log N）。

**禁用清單**：
- ❌ Singer projective plane PG(2, q)
- ❌ Bose-Chowla finite field 𝔽_{q²}
- ❌ Erdős-Turán quadratic residue {2pi + (i² mod p)}
- ❌ 任何依賴有限域代數結構的構造
- ❌ Perfect difference set 的 Singer cycle 推理

**允許**：iid 隨機選擇、union bound、second moment alteration、Lovász Local Lemma（symmetric/asymmetric/lopsided 皆可）、Beck-Fiala / Spencer 之 partial coloring、algorithmic LLL (Moser-Tardos)。

**預期失敗模式**：LLL 通常只給弱常數因子（如 F(N) ≥ (1/4)√N），達不到 √N + N^{1/4} 之精細上界。誠實標明常數差距。

### Route 3：**多項式 / 生成函數方法**（Polynomial Method on Generating Functions）

**核心新方法**：將 ruler 視為多項式 p_S(z) = Σ_{a ∈ S} z^a，分析其代數性質（不是 Fourier 取單位根 — 因為那實質等於第二動量）；改採 polynomial degree、coefficient bounds、resultant、或 Tao-style slice rank。

**核心推理鏈構想**：

**3A (Lower bound via polynomial)**：
1. p_S(z) · p_S(z⁻¹) = Σ_d r_S(d) z^d
2. **不取 |z| = 1**（那是 Fourier，禁用）；改取 **z 為符號變量**，分析 polynomial p_S(z) · p_S(z⁻¹) 之**最低次與最高次項**
3. **多項式除法 / GCD 結構**：若 S 為 Sidon set，則 p_S(z) · p_S(z⁻¹) 的 Laurent 多項式只有 0/1 係數（除常數項）
4. 用 polynomial degree / coefficient counting / 形變參數 (z = 1 + t, Taylor 展開) 推 |S| 之上界

**3B (Upper bound via constructive polynomial)**：
1. 用 Combinatorial Nullstellensatz 或 polynomial method 證明存在 large Sidon set
2. 例如：取 polynomial f(x) of degree d，定義 S = {f(0), f(1), …, f(k)} ⊂ ℤ，分析 f 之選擇使 S 為 Sidon

**3C (Perfect ruler 不存在 via polynomial)**：
1. 若 perfect ruler 存在於 [0, L]，則 p_S(z) p_S(z⁻¹) - n = Σ_{d=1}^{L} (z^d + z^{-d})
2. RHS 之 polynomial factorization 為 (z^{L+1} - z^{-L})/(z - 1) - 1 之類顯式表達
3. 用 cyclotomic polynomial / Mahler measure 推 p_S(z) 之代數約束，導出 n 之限制

**目標**：
- (a) 從第一原理重新證 G(n) ≥ n² - O(n^{某指數})，不通過 Fourier / 第二動量
- (b) 或：證明 perfect Golomb ruler 對 n ≥ 5 不存在，不通過 mod-p 案例分析

**禁用清單**：
- ❌ 取 z = e^{iθ} 或 z = ω（單位根），那實質是 Fourier / 二階動量
- ❌ |p(ω)|² 之 Parseval-Plancherel 計算
- ❌ Mod-p 奇偶性 / 二次餘數案例分析
- ❌ 第二動量 / variance 估計

**允許**：polynomial degree、polynomial coefficient counting、cyclotomic factorization、resultant、Mahler measure、Combinatorial Nullstellensatz、slice rank (Tao)、polynomial method à la Croot-Lev-Pach、Schwartz-Zippel。

**預期失敗模式**：polynomial method 對 Sidon 問題尚未有突破性應用（截至 cutoff），可能只能給弱結果或部分定理。誠實標明。

## §3. 互補型態（重定）

**結構互補（structural complementarity）**：三條路線分別處理「下界」「上界」「結構/不存在性」，組合是唯一合理解。即使每條都用新方法，三者缺一無法完整回答原問題。Checkpoint 2 走「自動組合」分支。

| 路線 | 新方法 | 目標 | 對比經典 |
|------|--------|------|----------|
| R1 | 熵 + Shearer + EPI | 下界 F(N) = O(√N + ...?) | 取代 Erdős–Turán 二階動量 |
| R2 | 隨機 + LLL + 修補 | 上界 F(N) = Ω(√N) | 取代 Singer / Bose-Chowla |
| R3 | 多項式 / 生成函數（**非** Fourier） | 結構不存在性 + 漸近 | 取代 mod-p 案例分析 |

## §4. 對 sub-agent 之明確契約

每路 sub-agent 收到：
1. 完整 attack-spec.md + formalization.md 內容（同前）
2. 該路新方法的核心推理鏈構想（§2 對應段）
3. **顯式禁用清單**（黑名單）
4. **顯式允許工具**（白名單）
5. 「即使結論較弱也誠實標明，比換皮重複經典手法更有價值」之指引
6. 「若新方法達不到漸近最佳結果，**完整證明所能達到的最強結果** + 明確標出『方法天花板與經典手法之差距』」
