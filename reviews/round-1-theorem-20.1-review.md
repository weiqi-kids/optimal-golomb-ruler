# Round 1 Review — Theorem 20.1 (W29 Conjecture 19.2' Proof Claim)

**Reviewer**: independent sub-agent (agentId: a63d94814a0fe23b2)
**Date**: 2026-05-14
**Verdict**: **REJECT — proof claim unsubstantiated**

## Critical Findings (BLOCKING)

### 1. Meta: W29 raw 文件僅 9 lines proof outline, 不是 proof
W29 raw 之 strategy outline 不夠 substantiate "Tentative status: PROVED" 聲明。

### 2. Shedding vertex definition mis-stated (§1.1)
W29 outline 之 shedding condition「every face of link extends to facet containing $N$」**對任何 simplicial complex trivially true**, no content。標準 Provan-Billera / Björner-Wachs / Woodroofe 定義需要更強 condition。

### 3. Deletion-link "equality" unfounded (§1.2, §2.1)
標準引用 (Hà-Van Tuyl 2008 Thm 4.7, Conca-Herzog-Hibi) 給的是 **inequality**:
$$ \mathrm{reg}(k[\Delta]) \le \max(\mathrm{reg}(k[\Delta \setminus v]), \mathrm{reg}(k[\mathrm{link}(v)]) + 1) $$
Equality 需 Betti splitting (Eliahou-Kervaire / Francisco-Hà-Van Tuyl) 或 vertex decomposability — W29 **未驗證**。

### 4. Sidon complex 之 sCM / vertex-decomposability status 未證 (§2.2, §7.3)
W19 verified Sidon complex 非 CM at $N=7$. 一般也非 shellable / vertex-decomposable。Non-pure 情形下 sCM 弱於 CM，但 W29 沒 verify Sidon 是否 sCM。**這是整個 W29 之死穴**。

### 5. Induction direction incoherent (§2.4, §4)
W29 stated "outer induction on $|A|$ descending from $|A| = N$" 與 deletion/link operations 之 effect on $|A|$ 不一致。正確 induction 應在 $|S| = N - |A|$ 上 single $\omega$-induction。

### 6. Strengthened conjecture **off-by-one at base case** (§3.2)
$\mathcal{D} = \{\emptyset\}$ (only empty face) gives $\mathrm{reg}(k) = 0$, but $B(N, A) - 1 = -1$. **Mismatch**.

### 7. CRITICAL — Conjecture 19.2' **appears FALSE at $N = 2, 3$** (§5.1)
Reviewer 之 explicit computation:
- $N = 2$: $\Delta_{\text{Sidon}}([2]) = 2^{\{1,2\}}$ (full simplex since $\{1,2\}$ Sidon). $k[\Delta] = k[x_1, x_2]$. $\mathrm{reg} = 0$. $B(2) - 1 = 1$. **Mismatch by 1**.
- $N = 3$: $\{1,2,3\}$ non-Sidon ($1+3 = 2+2 = 4$). $I = (x_1 x_2 x_3)$, $k[\Delta] = k[x_1,x_2,x_3]/(x_1 x_2 x_3)$. Minimal free resolution $0 \to S(-3) \to S \to S/I \to 0$. $\mathrm{reg}(S/I) = 2$. $B(3) - 1 = 1$. **Mismatch by 1**.

這 imply 要麼:
- (a) Conjecture 19.2' 之 statement 有誤 (perhaps $\mathrm{reg} \le B(N) - 1$ but not equality, or only valid for $N$ large);
- (b) $B(N)$ 之 definition 與 reviewer 理解不同;
- (c) W22 / W25 之 verified cases ($N = 7, 10, 13, ..., 25$) 之 computation 有誤。

**這是 most severe blocking issue** — conjecture 本身需要 re-verify 在進入 proof review 之前。

### 8. Shedding vertex Sidon-specific verification absent (§7.2)
即使 conjecture 修正後, $v = N$ being shedding for Sidon complex 仍需 explicit verification (W29 沒做)。Reviewer's $N = 5$ partial 驗證 confirms 對 $F = \{1, 2\}$ extension to $\{1, 2, 4\}$ avoiding 5 works, 但 not exhaustive。

## Nice-to-have / Optional

9. Ordinal $\omega^2$ over-engineering, $\omega$ suffices (§1.3).
10. Expand outline to full paper (§6).
11. Provide Macaulay2 verification scripts.
12. Cross-reference W19 / W22 explicitly.

## Reviewer 對 W29 self-evaluation 之 critique

W29 self-rated productivity 9/10. Reviewer 評: actual completeness ~ 2/10 (strategy yes, proof no). **Over-optimism — outline mistaken for proof**.

## 後續 steps for W29 author

1. **First**: Verify Conjecture 19.2' against original W19 source. Hand-compute $\mathrm{reg}$ and $B(N)$ for $N = 1, 2, 3, 4, 5$. **Confirm or correct conjecture statement**.
2. **Second**: Verify Sidon complex is vertex-decomposable (or at least sequentially CM with splitting) for $N \le 13$ via Macaulay2.
3. **Third**: Write **full** proofs of (i) shedding vertex property, (ii) deletion-link equality (citing precise splitting theorem + verifying its hypothesis), (iii) induction termination.
4. **Fourth**: Resolve base case off-by-one.

## Final Verdict

**REJECT W29's "Tentative status: PROVED" claim**. Theorem 20.1 應 demote 至 **Conjecture 20.1 with proof sketch having blocking issues**. Proof attempt revealed conjecture statement 本身需 re-verification — 這是 deeper finding than 預期。
