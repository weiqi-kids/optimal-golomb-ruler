# W36 Raw — Reg Bridge 嚴格證明嘗試 (corrected conjecture)

sub-agent ID: a5734e63d4aaf48f0

## 核心結論

**Lower bound $\mathrm{reg}(k[\Delta_{\text{Sidon}}([N])]) \ge m(N) - 1$ RIGOROUSLY PROVED.**

**Upper bound $\mathrm{reg} \le m(N) - 1$ UNPROVED**, multiple attack routes have gaps.

## Lower bound proof (rigorous, complete)

**Proposition (Hochster + sphere)**: 取 minimal non-face $F$ size $m$. $\Delta|_F = \partial \Delta^{m-1} \cong S^{m-2}$. $\tilde{H}_{m-2}(\Delta|_F; k) = k \ne 0$. 由 Hochster's formula, $\beta_{1, m}(k[\Delta]) \ne 0$, 故 $\mathrm{reg} \ge m - 1$. 取 $m = m(N)$. $\square$

## Upper bound attack attempts (all fail)

### Attack A — Mayer-Vietoris on mnf

要證 $\forall W \subseteq [N]$, $\tilde{H}_r(\Delta_W; k) = 0$ for $r \ge m(N) - 1$. **未完成**.

### Attack B — Taylor bound (CRITICAL FINDING)

**Conjecture "$\mathrm{reg} = m - 1$" 不是 general property of monomial ideals**.

**Explicit counterexample**: $I = (xy, zw) \subset k[x, y, z, w]$.
- $m = 2$ (each generator degree 2)
- $\Delta$ corresponds: faces = sets not containing $\{x, y\}$ or $\{z, w\}$. 即 $K_{2,2}$ clique complex (4-cycle).
- $\tilde{H}_1(\Delta) = k$ (since 4-cycle is $S^1$).
- $\mathrm{reg}(k[\Delta]) = 2$
- **$m - 1 = 1 \ne 2 = \mathrm{reg}$**

So Sidon-specific structure must rule this out. **Sidon complex 需要某 special property** (e.g., no two disjoint minimal non-faces, or specific shellability).

### Attack C — Sidon-specific argument

需要 vertex decomposability or Hà-Van Tuyl splitting. **Neither has been proven for general N**.

W19 finding: Sidon complex $N=7$ is **non-CM**, so not shellable in pure sense (but possibly sequentially CM — unknown).

### Attack D — Singer-form $N = q^2 + q + 1$

For $N$ of Singer form (prime power $q$), Sidon complex 可能 has extra structure from projective plane $\mathrm{PG}(2, q)$. **Unexplored**.

## Convention 澄清

W36 用 "differences distinct" convention (W32 之 strong convention 等價). 在此 convention 下:
- size-3 mnf = AP-3 (差 $b-a = c-b$)
- size-4 mnf = AP-3-free Schur quadruple ($a + d = b + c$ 但 $\{a,b,c,d\}$ 不含 AP-3 子集)

對 $N = 7$: $m(7) = 4$, $\mathrm{reg} = 3$ predicted, **與 W22 一致**.

(W32 之 prediction "$\mathrm{reg}(N=7) = 4$ ≠ W22's 3" 是 W32 reasoning error.)

## W29 之 10 issues 之 status

| W29 claim | Resolved? |
|-----------|-----------|
| Conjecture statement $\mathrm{reg} = B(N) - 1$ | ✓ Corrected to $\mathrm{reg} = m(N) - 1$ |
| Shedding vertex definition | ✗ W29 之 definition incorrect, no proof Sidon complex has shedding vertex |
| Deletion-link equality | ✗ Standard refs give only inequality |
| Sidon complex sCM | ✗ Unknown for general N |
| Induction direction | ✗ Depends on unproven splitting |
| Lower bound proof | ✓ Rigorous via Hochster |
| Upper bound proof | ✗ All 4 attacks have gaps |
| Anchored complex construction | ✗ Not needed for lower; doesn't help upper |
| Ordinal $\omega^2$ well-ordering | ✗ Over-engineering, not the bottleneck |
| Closure identity | ✓ Trivial combinatorial |

**Resolved**: 2/10. **Unresolved**: 8/10.

## 建議

1. Conjecture $\mathrm{reg} = m(N) - 1$ **honest status**: "Lower bound proven, upper bound conjectural for $N \ge 5$"
2. Computer algebra verification (Macaulay2) for $N \le 11$ recommended
3. Search Sidon-specific shellability conditions (when does Sidon complex admit a shedding vertex?)
4. Singer-form $N$ might be special case where upper bound provable

## 自評

- 完成度 7/10 (rigorous lower bound, honest unresolved upper)
- 可信度 9/10
- 創新 6/10 (find counterexample to general "$\mathrm{reg} = m - 1$" claim, identify Sidon-specific gap)
- **重要性 9/10**: prevents over-claim of universal Reg Bridge proof
