# W38 Raw — Reg Bridge Upper Bound Sidon-Specific Search (DEMOLITION)

sub-agent ID: a4e4cc7c3de5ff1af

## 核心 finding

**Sidon mnf size universally bounded by 4**:

$$ m(N) \le 4 \quad \forall N \ge 1 $$

**Proof**: For $G$ of size $\ge 5$ to be minimal non-face, all $(|G|-1)$-subsets Sidon (no collision), but $G$ non-Sidon ⟹ collision involving $\le 4$ elements. Those $\le 4$ elements in some $(|G|-1)$-subset, which must be Sidon — contradiction.

## 重大 implication

**W35's claim $m(N) = B(N)$ for $N \ge 7$ is WRONG** (also $N \ge 11$):
- $B(11) = 5$, but $m(11) \le 4$
- $B(13) = 5$, but $m(13) \le 4$
- $B(21) = 6$, but $m(21) \le 4$

對 $N \ge 12$ (即 $B(N) \ge 5$):
- $m(N) - 1 \le 3$
- 但 lower bound from $W = [N]$ top-dim homology gives $\mathrm{reg} \ge B(N)$ if $\tilde{H}_{B(N)-1}(\Delta_{[N]}) \ne 0$
- $B(N) \ge 5 > m(N) - 1 + 1 = 4$
- **Inconsistent unless top-dim homology vanishes**

## $N = 13$ specific:
- W25 claimed $\mathrm{reg}(N=13) = 4$ (without explicit proof — assumed $\mathrm{reg} = \dim \Delta = B(N) - 1$)
- $m(13) \le 4$ (proved), so $m(13) - 1 \le 3$
- If W25's claim correct: $\mathrm{reg} = 4 \ne 3 = m(N) - 1$. **Reg Bridge as $m(N) - 1$ FAILS**.
- If $\mathrm{reg} = 3$ actually: then top-dim homology vanishes, $\mathrm{reg} = m(N) - 1$ holds.

**Without explicit computation, status unclear**.

## $N = 6$ explicit verification

$B(6) = 3$, dim $\Delta = 2$. $\dim \le 2$ so top-dim homology in degree $\le 2$. Dimensional bound gives $\mathrm{reg} \le B_2(6) = 3$. Combined with lower bound from size-4 mnf $\{1,2,4,5\}$ giving $\mathrm{reg} \ge 3$. So $\mathrm{reg} = 3 = m(6) - 1$. ✓

## $N = 8$ critical: candidate counterexample

$B(8) = 4$, dim $\Delta = 3$. $m(8) = 4$ (size-4 mnf $\{1,2,4,5\}$ exists in $[8]$). $m(8) - 1 = 3$.

**Critical**: Is $\tilde{H}_3(\Delta_{\text{Sidon}}([8])) = 0$?
- If yes: $\mathrm{reg} \le 3$, conjecture holds
- If no: $\mathrm{reg} \ge 4$, conjecture FAILS

Cannot resolve without explicit computation.

## Disjoint mnf pair analysis

Two disjoint AP-3 in $[6]$: $\{1,2,3\}, \{4,5,6\}$. Naive join structure gives $\Delta_W = S^3$, but real $\Delta_W$ has additional mnf inside $W$ destroying clean join. Detailed analysis shows $\tilde{H}_3$ contributions are obscured.

## 對 paper 之 implication

**Reg Bridge corrected statement should be downgraded to**:
$$ m(N) - 1 \le \mathrm{reg}(k[\Delta_{\text{Sidon}}([N])]) \le B(N) - 1 $$

(W36 proves lower; upper from dimensional bound).

**Universal $\mathrm{reg} = m(N) - 1$ likely FALSE for $N \ge 8$**, dependent on Sidon-specific top-dim homology vanishing which has no known proof.

## 自評

- 完成度 8/10 (key lemma proved, $N = 6$ verified, $N = 8$ critical question identified)
- 可信度 9/10 (mnf bound argument rigorous)
- 創新 7/10 (correction to W35's misunderstanding)
- **重要性 10/10**: prevents major over-claim of Reg Bridge upper bound
