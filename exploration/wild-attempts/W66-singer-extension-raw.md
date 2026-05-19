# W66 Raw — Singer Modular Extension Rigorization

sub-agent ID: a1c863ca850852536

## 核心 finding (negative — 但 explicit data 有 value)

**W63 之 50% density barrier 在 modular world 嚴格 true, 在 integer world 不 binding**.

## Singer $S_7$ explicit (q=7)

$S_7 = \{0, 1, 3, 13, 32, 36, 43, 52\}$ in $[0, 56]$, $|D^+(S_7)| = 28$ (density 53.85%).

### Explicit $D^+(S_7)$

$\{1, 2, 3, 4, 7, 9, 10, 11, 12, 13, 16, 19, 20, 23, 29, 30, 31, 32, 33, 35, 36, 39, 40, 42, 43, 49, 51, 52\}$

### Integer extension test $a \in [53, 80]$

Successful $a$: $\{57, 58, 60, 70, 77, 80\}$ — 共 6 個 (out of 28 candidates ≈ 21%).
**First $a^* = 57$, gap = 5**.

Heuristic predicted $\sqrt{56} \approx 7.5$, observed 5. Close magnitude but no rigorous theorem.

## Gap pattern for general $q$

| $q$ | $N = q^2 + q$ | Singer $a^*$ | gap |
|-----|----|-------|-----|
| 2 | 6 | 7 | 1 |
| 3 | 12 | 13 | 1 |
| 4 | 20 | 21 | 1 |
| 5 | 30 | 31 | 1 |
| 7 | 56 | 57 | **5** |

**No $\Omega(\sqrt q)$ asymptotic. No monotone pattern.** $q = 7$ is outlier.

## Key insight: Singer extension is "almost trivial" in integer

對 $q = 2, 3, 4, 5$, $a^* = q^2 + q + 1$ — immediately extendable.

This confirms **Singer 不是 optimal Sidon family** in integer regime (consistent with W61's paradigm shift finding):
- Singer $S_7 \cup \{57\}$ size 9 has length 57
- Optimal $G(9) = 44$ has length 44
- **Singer wastes 13 units of length**

## Why modular vs integer differ

Modular: $S_q - S_q = \mathbb{Z}/(q^2+q+1) \setminus \{0\}$ — fully saturated.
Integer: $D^+(S_q)$ only 50% of $[1, q^2+q]$; remaining 50% allows extension.

**50% density barrier 是 modular artifact, not integer binding**.

## Generalization fails

W66 試 conjecture: 對 near-Lindström Sidon, extension require $\Delta N \ge \sqrt N$.
**Counterexample**: $S_7$ near-Lindström (size 8 in $[0, 56]$, $\sqrt{56} \approx 7.48$), extension gap = 5 < $\sqrt{56}$. Conjecture **false**.

## Bose-Chowla / Erdős-Turán

- Bose-Chowla density $1/q \to 0$, extension trivial
- Erdős-Turán density $\sim 0.71$, extension easy

No general Sidon-family extension barrier theorem.

## 對 Erdős conjecture attack 之 implication

Singer-specific approach **fail to give substantive theorem beyond Lindström**. 

Plan I dead end confirmed at Singer angle (combined with W65's general F(S) angle).

## 自評

- 完成度 8/10 (Tasks 1-3 完整; Tasks 4-6 negative)
- 可信度 9/10 (explicit computation verified)
- 創新 4/10 (negative result, 但 explicit gap data 有 value)
- **重要性 5/10**: 證實 W63 之 heuristic 在 integer 不 substantive; 配合 W61, optimal Sidon ≠ Singer family
