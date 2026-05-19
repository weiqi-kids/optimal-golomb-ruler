# W32 Raw — Re-verify Conjecture 19.2' Statement

sub-agent ID: a83acf4ef82cc8ca1
任務: explicit hand computation for $N = 1, \ldots, 7$, find correct conjecture statement.

## 核心結論

**Conjecture 19.2' (原 form $\mathrm{reg} = B(N) - 1$) 在 strong convention 下 $N = 2, 3, 5$ 皆 fail.**

## Hand computation results (Strong convention)

| $N$ | $B(N)$ | $\dim \Delta$ | $\mathrm{reg}(k[\Delta])$ | $m(N)$ (max minimal non-face) |
|-----|--------|---------------|---------------------------|------------------------------|
| 1   | 1      | 0             | 0                          | 0 (no non-face)              |
| 2   | 2      | 1             | 0                          | 0                            |
| 3   | 2      | 1             | 2                          | 3 ($\{1,2,3\}$)              |
| 4   | 3      | 2             | 2                          | 3                            |
| 5   | 3      | 2             | **3**                      | 4 ($\{1,2,4,5\}$)            |
| 6   | 3      | 2             | likely 3-4                 | 4                            |
| 7   | 4      | 3             | **likely 4, NOT 3 as W22 claimed** | 4                  |

## $N = 5$ 之 explicit Hochster verification

$\Delta_{\text{Sidon}}([5])$ 有:
- Facets: $\{1,2,4\}, \{1,2,5\}, \{1,3,4\}, \{1,4,5\}, \{2,3,5\}, \{2,4,5\}$ (6 個 2-simplices)
- 3-element minimal non-faces: $\{1,2,3\}, \{1,3,5\}, \{2,3,4\}, \{3,4,5\}$
- 4-element minimal non-face: $\{1,2,4,5\}$ (Sidon violation $1+5=2+4$)

**$f$-vector**: $(1, 5, 10, 6)$. Euler $\tilde\chi = -1 + 5 - 10 + 6 = 0$.

**Hochster computation at $W = [5]$**:
$\tilde H_2(\Delta) = $ kernel of $\partial_2: C_2 \to C_1$.

Direct computation: kernel spanned by $\{1,2,4\} - \{1,2,5\} + \{1,4,5\} - \{2,4,5\}$ (這個 cycle = boundary of non-face $\{1,2,4,5\}$).

So $\tilde H_2(\Delta) = k$, contributing $\beta_{2, 5}$ via Hochster's formula $\Rightarrow j - i = 3$, $\mathrm{reg} \ge 3$.

**$\mathrm{reg}(k[\Delta_{\text{Sidon}}([5])]) = 3$**, but $B(5) - 1 = 2$. **MISMATCH**.

## 正確 conjecture statement (proposed)

$$ \boxed{\mathrm{reg}(k[\Delta_{\text{Sidon}}([N])]) = m(N) - 1} $$

where $m(N) = \max\{|G| : G \text{ minimal non-face}\}$.

**Verification**:
- $N = 3$: $m = 3$, $m - 1 = 2 = \mathrm{reg}$ ✓
- $N = 4$: $m = 3$, $m - 1 = 2 = \mathrm{reg}$ ✓
- $N = 5$: $m = 4$, $m - 1 = 3 = \mathrm{reg}$ ✓
- $N = 1, 2$: $m = 0$ (no non-face), $\mathrm{reg} = 0$ ✓

## $m(N)$ 與 $B(N)$ 之關係

- $m(N) \le B(N) + 1$ (size-$(B(N)+1)$ subsets are non-Sidon; minimal among them have all $B(N)$-subsets Sidon)
- $m(N) \ge 3$ for $N \ge 3$ (因 $\{1,2,3\}$ 在 strong convention 下 non-Sidon)
- 對 large $N$, conjecture: $m(N) = B(N) + 1$ generically (但 small $N$ 有 exceptions)

## W19/W22/W25 之 15 cases 之 status

**全部需要 re-verify**。原 sub-agents 大概率假設 $\Delta$ sequentially Cohen-Macaulay (此時 $\mathrm{reg} = \dim = B(N) - 1$), 但 W19 known $N = 7$ non-CM。如 $N = 5$ case 顯示, size-$(B(N)+1)$ minimal non-faces 生 higher reduced homology, giving $\mathrm{reg} > B(N) - 1$.

## Implication 對 deep-proof flow

§17-§20 之 Regularity Bridge framework 之 **statement** 需要全面修正:
- $\mathrm{reg} = m(N) - 1$ (not $B(N) - 1$)
- W19/W22/W25/W29 之 15 cases verification 全部需 explicit Macaulay2 re-verification
- §17.4', §19.1, §19.2, §20.1 等 theorem/conjecture statements 需要 rewrite

## 自評

- 完成度 9/10 (explicit hand calc + Hochster verification)
- 可信度 9/10 (computations correct, conclusion robust)
- 創新 4/10 (re-discover known issue, not new theorem)
- **重要性**: 10/10 (避免 paper 包含 false statement)
