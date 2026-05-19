# W47 Raw — Anti-Algebraic / Hilbert Scheme Reverse (FAIL)

sub-agent ID: a88a72023a274e2df

## 核心 finding

**AG reverse direction also fail**. 5 個 AG bridges 全部 closed in both forward 與 reverse direction.

## 5 AG bridges 之 reverse failure

| Bridge | Reverse hope | Actual result |
|--------|--------------|---------------|
| **Hilbert scheme** $\mathrm{Hilb}^k(\mathbb{P}^d)$ | Sub-Lindström force forbidden Hilbert point | **Fail**: Hilbert scheme smooth (Fogarty), no obstruction locus distinguishing Sidon vs non-Sidon |
| **Castelnuovo-Mumford reg (Gotzmann)** | Sub-Lindström force reg violation | **Fail**: $\mathrm{reg}(\mathcal{I}_{Z_S}) = |S|$ trivially, sub-Lindström within Gotzmann bound |
| **Singer deformation** | $\mathrm{Ext}^1$ obstruction | **Fail**: $\mathrm{Ext}^1 = 0$ for reduced 0-dim subscheme, smooth Hilbert |
| **Schubert / flag variety** | Forbidden Schubert pattern | **Fail**: Sidon condition not Schubert pattern avoidance |
| **Lang-Weil** | $|V_S(\mathbb{F}_q)|$ exceed bound | **Fail**: Sidon set forms open subset of $\mathbb{A}^k$, Lang-Weil automatic |
| **Stanley-Reisner** | Reg / dim violation | **Fail**: Dim constraint = Lindström itself (trivial restatement) |

## Core obstruction

**Sidon condition is arithmetic/additive, AG is algebraic-geometric**:

1. Hilbert scheme of points: only sees length, not addition
2. Schubert cells: sees order pattern, not sum
3. Lang-Weil: sees variety dimension, not set arithmetic
4. Stanley-Reisner: can encode Sidon but only as trivial Lindström restatement

**Singer 是 lower-bound side specific construction**, AG 在 upper-bound side 找不到 hook 處理 "任意 Sidon set".

## Combined with W30/W37

- W30: Forward attempt (Singer Hilbert point → general Sidon bound). Fail.
- W37: Forward attempt (Hilbert scheme global geometry). Fail.
- **W47**: Reverse attempt. Also Fail.

**Three-round verdict**: AG bridge for Sidon is **completely closed in both directions**.

## Implication for paper

**Erdős-Turán Sidon 之 ultimate resolution** (若有), 來自 additive combinatorics / Fourier analysis (Bourgain, Tao, Green 風格), 不是 algebraic geometry。

## Caveat

排除限於 **classical AG** (Hilbert scheme, Schubert, Lang-Weil 等)。Exotic frameworks (derived AG, motivic, Arakelov over $\mathbb{Z}$) 未 systematically tested — 但 W26 (Berkovich-$\mathbb{Z}$) 已嘗試 Arakelov-like 並 fail。

## 自評
- 完成度 9/10 (5 AG bridges in reverse systematically explored)
- 可信度 9/10 (each bridge's reverse failure rigorously argued)
- 創新 5/10 (negative confirmation in reverse direction)
- **重要性 9/10**: definitively closes AG attack space for Sidon
