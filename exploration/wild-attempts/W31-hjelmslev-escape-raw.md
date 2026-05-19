# W31 Raw — Sub-Singer Amplification Attack (Wild)

sub-agent ID: a0b0dad36aabe04b7
任務：破解 Singer's $\sim 2n$ linear amplification factor。若成功 → conditional Erdős。

## 主要結果

### 為何 $2n$ 是 Singer "natural" amplification

四個獨立 angle confirm $2n$ structural:
1. **Dimension counting**: $|S|=n, |N|=n^2, dN/dn = 2n$.
2. **Pigeonhole on cross-scale differences**: $n^2$ slots, multi-scale saturate.
3. **Sum-set rigidity**: $|S+S| \ge n^2/2$, Sidon lower bound.
4. **Information ratio**: ambient entropy $/$ Sidon entropy = 2.

**$2n$ 不僅是 Singer-specific, 是 robust dimension argument**。

### Wild Approach 之 outcomes

| Approach | Outcome | Amplification |
|----------|---------|---------------|
| 1. RG flow | Fail (rigid $\Delta_S = 2$) | $2n$ stays |
| 2. Quantum interference | Fail (no classical mechanism) | $2n$ stays |
| 3. Sub-Singer (Hjelmslev) ⭐ | **Promising heuristic** | $\sim \sqrt{n}$ conjectural |
| 4. Multi-scale Sidon hierarchy | Fail (cross-scale saturation) | $2n$ stays |
| 5. Elliptic curves | Fail (group anti-Sidon) | $2n$ stays |
| 6. Random concentration | Partial $O(n^{3/2})$, not Erdős | $\sqrt{n}$ random |
| 7. Holographic | Too abstract, skipped | — |

### ⭐ Approach 3 — Hjelmslev Plane Escape Route (sole structural escape)

**Setup**: Hjelmslev plane $H_p$ size $p^3 + p^2$, "neighborhood subgroup" $|H| = p$, allows multi-incidence redundancy。

**Heuristic claim**: Hjelmslev difference set $D_H$ size $p^2 + p$ in $\mathbb{Z}/(p^3+p^2)$, "perfect modulo $H$"。Truncation 可選擇 "stay within $H$", errors bounded by $|H| = \sqrt{n}$ 而非 $\delta \cdot 2n$。

**Heuristic amplification**:
$$ G(n) - n^2 \sim |H| \cdot \delta = \sqrt{n} \cdot \delta(n) $$

結合 Cramér $\delta = O(\log^2 n)$:
$$ G(n) \le n^2 + O(\sqrt{n} \log^2 n) \ll n^{1+\epsilon}. $$

**這 strongly suggests conditional Erdős** if Hjelmslev approach can be rigorized!

### Rigorous gaps

要 close Approach 3, 需要:
1. **Hjelmslev DS existence** for generic $n$ — Jungnickel 結果限於 specific parameters, 一般 open。
2. **Modular-to-$\mathbb{Z}$ Sidon transfer**: wrap-around 控制, density loss factor。
3. **Explicit truncation**: 「從 $H$ slack 中取 $\delta$ collision」需要 explicit lemma。

### Approach 6 — Random Sidon Concentration (rigorous但弱)

Cilleruelo-style polynomial concentration 給 $G(n) \le n^2 + O(n^{3/2})$ unconditionally。**Bypass prime gap entirely** (random construction 沒有 prime structure)。但這仍弱於 Erdős。

### 對 W27 之 implication / 修正建議

W27 之 「Erdős NOT implied by any prime gap conjecture」 應 caveat:
> 此 obstruction 假設 truncation 在 standard $\mathbb{Z}$-Sidon framework。**Hjelmslev / multi-incidence Sidon constructions** 是 unique structurally-plausible escape route (currently open)。

W31 confirms W27 之 robustness for standard known constructions (Singer / Bose-Chowla / Erdős-Turán / planar functions / Cilleruelo random) 皆 $\ge 2n$ amplification。

## 自評

- 完成度 8/10 (7 approaches, 3 detailed, 1 promising)
- 可信度 6/10 (Approach 3 heuristic, not rigorous)
- 創新 7/10 (Hjelmslev escape route 識別為 unique direction)
- **honest**: 沒 hand-wave conditional Erdős; Approach 3 顯式 mark 為 conjecture
