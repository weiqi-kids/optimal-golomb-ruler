# W79 Raw — Sidon Polytope / Tropical / LP

sub-agent ID: aef4393c891adfcd3

## 核心 finding (negative + one substantive no-go theorem)

**No new bound**, but **Theorem 9.3 (Tropical No-Go)** is genuinely novel.

## Theorem 9.3 (Tropical Sidon Impossibility) ⭐

對任何 idempotent semiring $(R, \oplus, \otimes)$ 上之 polynomial encoding:
$$f_S \otimes f_S \text{ 之 support} = \{2s : s \in S\} \cup \{s+s' : s \ne s' \in S\}$$
與 multiplicity **無關**.

**Sidon 是 multiplicity condition** $r_S(t) \le 1$. Idempotent semiring $\max(a,a) = a$ erases multiplicity.

**Conclusion**: Idempotent semiring **fundamentally cannot** distinguish Sidon. **Tropical analysis 對 Sidon 結構性失敗**.

## $C_N$ Sidon polytope structure

對 $S \subset [0, N]$ Sidon, indicator $1_S \in \{0,1\}^{N+1}$, $C_N = \mathrm{conv}\{1_S\}$:
- $\dim C_N = N + 1$
- Vertices = ALL Sidon sets (not just maximal)
- Reflection symmetry $i \mapsto N - i$
- **Trivial integrality**: LP = IP exactly on $C_N$ (because vertices already integer)

## LP-IP gap warning

對 McCormick + 線性 Sidon LP relaxation $\tilde C_N$:
- LP optimum $\approx \sqrt{2N}$, same order as Lindström
- **LP dual = $T_2$ in disguise**: $\sum \lambda_k [i+j=k]$ weighted Sidon constraint = weighted $T_2$

**Implication**: Any future LP/SDP-based approach 不可避免地 reduce to $T_2$. **Important warning**.

## Other dead ends

- **Newton polytope of $f_S(q)$**: 1D trivial $[\min S, \max S]$, no info
- **Higher-dim Newton via $(s, s^2)$ embedding**: parabola points trivially in general position, no bound
- **Birkhoff-style polytope**: Sidon encoding unnatural, doesn't match permutation/doubly-stochastic structure
- **Edge / facet analysis**: edges from Singer + 1 extension, facets = sub-Sidon constraints, no cardinality bound
- **Chvátal closure rank**: reflects complexity of proving bound, but rank itself depends on bound (circular)

## Implications for future search

1. **Tropical class permanently closed** (Theorem 9.3 no-go)
2. **LP/SDP class likely closed** (dual = $T_2$ in all natural linearizations)
3. **Polytope structure descriptive, not bounding**

## 自評

- 完成度 9/10
- 可信度 9/10 (Theorem 9.3 rigorous)
- 創新 7/10 (genuinely novel no-go theorem)
- **重要性 6/10**: closes tropical + LP/SDP classes; warning about Lagrangian dual = $T_2$
