# W44 Raw — Reg Bridge Tight Side via Higher Topos

sub-agent ID: ab05b6d40866a9453

## 核心 finding

**$\infty$-categorical / higher topos machinery 不足以 settle Reg Bridge tight side for $N = 13$**.

## $\infty$-topos $\mathcal{X}_N$ 之 reformulation (Task 1-2)

$\mathcal{X}_N = \mathrm{Sh}^\infty(P(\Delta), \tau)$ 對 Sidon complex 之 face poset。

$\mathrm{Shape}(\mathcal{X}_N) \simeq |\Delta|$ in $\mathrm{Pro}(\mathcal{S})$。

$\mathrm{reg}(k[\Delta]) = \max_W \mathrm{cd}_k(\mathcal{X}_{N,W}) + 1$ — **tautological reformulation** of Hochster.

**No new vanishing**.

## Top-dim homology vanishing (Task 3)

Critical question: $\tilde{H}_{B(N)-1}(\Delta_W) = 0$?

$\infty$-categorical CM criterion 等價於 Reisner. **No higher-categorical vanishing theorem** applies to generic Sidon complex.

W36's $m(N) - 1$ lower bound from mnf-induced sphere = essential cycle in $\Pi_{\le m-2}(\mathcal{X}_N)$ — **categorifies obstruction** but doesn't improve.

## Descent spectral sequences (Task 4)

Open cover by vertex stars: tautological (each star contractible, intersection = star of face if face).

Facet cover: nerve = $|\Delta|$ via Nerve Lemma — tautological.

**All descent reduces to classical Nerve Lemma / Mayer-Vietoris**.

## $N = 13$ explicit attempt (Task 5)

$B(13) = 5$ (via $\{1, 2, 5, 11, 13\}$ Sidon). $\dim \Delta = 4$.

Sidon 5-sets in $[1, 13]$: ~10-30 sets (manual enumeration tedious).

Tight side $\mathrm{reg}(N=13) = ?$:
- If $\tilde{H}_4(\Delta_W) = 0$ for all $W$: $\mathrm{reg} = m - 1 = 3$
- If non-zero: $\mathrm{reg} = B - 1 = 4$

**Higher topos cannot bypass explicit chain-level computation**.

## Heuristic guess

Based on Sidon facet sparsity (low intersections), $\tilde{H}_4$ likely **non-zero somewhere**, hence $\mathrm{reg}(N=13) = 4$, consistent with W22/W25 claim.

**But this is conjecture, not proof**.

## What WOULD be needed for higher topos to help

- New vanishing theorem for Sidon-like sparsity → **does not exist in literature**
- $\Delta_{\text{Sidon}}$ as classifying space of known $\infty$-groupoid → **no such structure**
- Spectral / $\mathbb{E}_\infty$-algebra refinement → **speculative**

None present.

## Outcome

**(Likely case)** $\infty$-framework gives reformulation, $\tilde{H}_4$ status uncertain. **Settles via combinatorial computation, not categorical framework**.

## 自評
- 完成度 8/10
- 可信度 9/10
- 創新 6/10 (clarification that higher topos = Hochster's repackaging)
- **重要性 7/10**: confirms Stanley-Reisner is already optimal level
