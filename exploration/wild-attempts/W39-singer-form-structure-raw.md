# W39 Raw — Singer-form N = q²+q+1 Structure Analysis

sub-agent ID: adfacf20b117672a6

## 核心 finding

Singer-form $N = q^2 + q + 1$ 之 Sidon complex 對稱性**只 apply 到 cyclic version** $\Delta^{\text{cyc}}_{\text{Sidon}}$, **不 apply 到 linear version** $\Delta^{\mathbb{Z}}_{\text{Sidon}}$ (which is the target of Reg Bridge conjecture).

## 關鍵區分

| Version | Symmetry | Reg Bridge target? |
|---------|----------|--------------------|
| $\Delta^{\mathbb{Z}}_{\text{Sidon}}$ (差 in $\mathbb{Z}$ distinct) | Reflection only | YES |
| $\Delta^{\text{cyc}}_{\text{Sidon}}$ (差 mod $N$ distinct) | $\mathrm{PGL}(3, q) \ni \mathbb{Z}/N \rtimes \mathbb{Z}/3$ | NO |

$\Delta^{\text{cyc}} \subsetneq \Delta^{\mathbb{Z}}$, 兩者 differ by wrap-around Schur quadruples.

For $N = 7$:
- $\Delta^{\text{cyc}}_{\text{Sidon}}$ has 14 size-3 facets (2 $C_7$-orbits)
- $\Delta^{\mathbb{Z}}_{\text{Sidon}}$ has 26 size-3 facets (35 - 9 AP-3 mnf)

## Cyclic version 之豐富結構

$\Delta^{\text{cyc}}$ at Singer-$N$ has:
- $\mathbb{Z}/N$-symmetry (free action on vertices)
- $\mathrm{Stab}_{\mathrm{PGL}}(\text{point}) = \mathrm{AGL}(2, q)$ on link complex
- Frobenius $\langle \times q \rangle$ acts as cyclic group of order 3

## Shellability test at $N = 7$

14 facets in $\Delta^{\text{cyc}}_{\text{Sidon}}([7])$. Singer facets pairwise intersect in $\le 1$ point, so cannot shelling直接 by Singer orbit alone. Need mix with reflection orbit. Possible but non-trivial.

## 對 universal proof of Reg Bridge 之 implication

**Singer symmetry 在 cyclic version 上, 但 Reg Bridge for linear version**. 故 Singer 對稱不 directly yield Reg Bridge proof.

**Three potential paths** (all currently open):
1. Adapt Reg Bridge to cyclic version
2. Prove $\mathrm{reg}(\Delta^{\mathbb{Z}}) = \mathrm{reg}(\Delta^{\text{cyc}})$ at Singer-$N$
3. Use Frobenius descent

## 自評

- 完成度 7/10
- 可信度 8/10
- 創新 6/10 (identify symmetry mismatch as fundamental issue)
- **重要性 8/10**: corrects misunderstanding that Singer form simplifies Reg Bridge

## 結論

**Likely case**: Singer-form 有豐富結構但不直接 yield universal proof. Symmetry mismatch is fundamental obstacle.
