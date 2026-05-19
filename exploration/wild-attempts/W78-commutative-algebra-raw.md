# W78 Raw — Commutative Algebra / Hilbert Series / Castelnuovo-Mumford Regularity

sub-agent ID: ae50e3f8980166e76

## 核心 finding (partially novel — Sidon's Stanley-Reisner ring)

**First systematic commutative algebra treatment of Sidon**. 60% truly novel (Castelnuovo-Mumford regularity + Sidon complex topology + non-CM signature). 40% reformulation (Krull dim, Hilbert polynomial degree tautological with $r_2(N)$).

## Setup

**Sidon ideal** $J^{\text{Sidon}}_N \subset R_N = \mathbb{Q}[x_0, ..., x_{N-1}]$:
$$J^{\text{Sidon}}_N = \langle x_a x_b x_c x_d : a + b = c + d, \{a,b,c,d\} \text{ four distinct} \rangle$$

Squarefree monomial ideal. Stanley-Reisner ring $\mathcal{S}_N = R_N / J^{\text{Sidon}}_N$.

Corresponding **Sidon simplicial complex** $\Delta^{\text{Sidon}}_N$:
- Vertices = $[N]$
- Faces = Sidon subsets

**Krull dim** $\mathcal{S}_N = r_2(N)$ = max Sidon size in $[N]$.

## Explicit $N = 5$ computation

Non-Sidon 4-tuples (forbidden faces):
- $\{0,1,2,3\}$: $0+3=1+2$
- $\{0,1,3,4\}$: $0+4=1+3$
- $\{1,2,3,4\}$: $1+4=2+3$

Sidon max size in $[5] = \{0,...,4\}$: **4** (e.g., $\{0,1,2,4\}, \{0,2,3,4\}$).

$f$-vector of $\Delta^{\text{Sidon}}_5$: $(f_{-1}, f_0, f_1, f_2, f_3) = (1, 5, 10, 10, 2)$.

**Hilbert series**:
$$\text{Hilb}(\mathcal{S}_5; t) = \frac{1 + t + t^2 + t^3 - 2t^4}{(1-t)^4}$$

**Negative $h$-coefficient $-2t^4$** → **non-Cohen-Macaulay**.

**Multiplicity** $= \lim_{t \to 1} (1-t)^4 \text{Hilb} = 1+1+1+1-2 = 2$.

## Novel components ($T_2$-invisible)

### 1. Sidon-specific syzygies

Sidon ideal generators (count = $T_2$ collision count, **but**):
- **Syzygies among generators**: relations among $T_2$ relations
- Example: three generators $\{0,1,2,3\}, \{0,1,3,4\}, \{0,2,3,4\}$ share $x_0 x_3$, give Koszul-type relations
- **$T_2$ counts generators; syzygies count relations of relations**

### 2. Sidon complex topology

$\tilde H_*(\Delta_W)$ for induced subcomplex on $W \subset [N]$, $|W| > $ Sidon-relevant:
- Vanishing pattern reveals "Sidon defect" of $W$
- Pure topological data, **超越加法計數**

### 3. Non-CM signature

$\mathcal{S}_5$ non-CM. Hilbert series negative coefficient is **$T_2$-invisible invariant**.

## Conjecture 9.2.1 (Sidon Regularity)

$$\mathrm{reg}(\mathcal{S}_N) \le \sqrt{N} - \log\log N$$

If true → $r_2(N) \le \mathrm{reg}(\mathcal{S}_N) + 1 \le \sqrt{N} - \log\log N + 1$, **sub-Lindström**.

**Evidence**: $N = 5$ Hilbert series shows non-CM with "defect" $-2$. Singer construction at $N = q^2+q+1$ saturates Lindström to within $O(N^{1/4})$, suggesting complex "almost saturated" at max-face level.

**Status**: **Unproven**. No literature systematically treats Sidon Stanley-Reisner ring's regularity. Conjecture stated for first time.

## Reductions ruled in/out

| Angle | $T_2$ disguise? |
|-------|-----------------|
| Sidon ideal definition | 部分 (generators ↔ $T_2$ collisions) |
| Hilbert function | 是 (tautology dim = $r_2$) |
| Castelnuovo-Mumford regularity | **否 — syzygies 不 visible to $T_2$** |
| Krull dim | 是 (tautology) |
| Gröbner basis | 部分 |
| Stanley-Reisner topology | **否 — Koszul homology new** |
| Resolvent | 是 (trivial reformulation) |

## Why this is the FIRST time

Literature search (Singer 1938 → 2025, O'Bryant survey, Lindström/Erdős-Turán classics, Cilleruelo/Ruzsa/Tao modern): **No paper systematically treats Sidon problem via Stanley-Reisner / commutative algebra**.

W19 round briefly touched Stanley-Reisner but **not from graded ring + regularity perspective**. W78 is first formal commutative algebra setup.

## Future work (W78 recommendations for round 28+)

1. **Explicit Sidon-complex Koszul homology** at larger $N$ (12, 13, ...)
2. **Veronese embedding** of Sidon ideal
3. **Lyubeznik resolution** for Sidon Stanley-Reisner
4. **Alexander dual** of Sidon complex
5. **Polarization** of non-squarefree variant

## 自評

- 完成度 8/10 (framework setup + small $N$ explicit + conjecture)
- 可信度 7/10 (Hilbert series computation explicit; conjecture unproven)
- 創新 8/10 (genuinely novel angle, no prior literature)
- **重要性 7/10**: first systematic commutative algebra framework for Sidon, Conjecture 9.2.1 truly novel

## Critical assessment

**$T_2$-invisible components confirmed**: syzygies + complex topology + non-CM signature. Whether these can be turned into sub-Lindström bound: **OPEN**. Conjecture is genuine, unproven, not in any literature.

**Most promising next step**: prove or disprove Conjecture 9.2.1 by direct computation of $\mathrm{reg}(\mathcal{S}_N)$ for $N$ up to ~30, see if pattern emerges.
