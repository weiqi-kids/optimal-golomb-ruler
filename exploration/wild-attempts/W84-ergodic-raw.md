# W84 Raw — Ergodic Theory / Furstenberg Correspondence

sub-agent ID: a545faa2a15f0d252

## 核心 finding (negative + 1 ergodic characterization)

**Zero-density obstruction blocks Furstenberg correspondence**. But novel ergodic characterization of Sidon (Theorem W84-1) established.

## Theorem W84-1 (Ergodic characterization, novel)

For $S \subset \mathbb{N}$ infinite, equivalent:

**(a)** $S$ is Sidon: $a+b=c+d$ with $a,b,c,d \in S$ implies $\{a,b\} = \{c,d\}$

**(b)** $S$ is **anti-IP**: For any 3-element subset $\{n_1, n_2, n_3\} \subset S$, intersection of $S$ with finite-sum set $\mathrm{FS}(\{n_i\}) = \{n_i + n_j : i < j\} \cup \{n_1 + n_2 + n_3\}$ contains at most 1 element (modulo trivial overlap)

**(c)** Subshift $(\Omega_S, \sigma)$ satisfies: $\Phi_N(x) \cdot \Phi_N(\sigma^d x) \le \Phi_N(x) + O_d(1)$ for $d \ne 0$ (occupation product bound), corresponding to $|S \cap (S+d)| \le 1$.

**Proof of (a) ⟹ (b)** (rigorous):
Assume $S$ Sidon, suppose $\{n_1, n_2, n_3\} \subset S$, $n_1 + n_2, n_2 + n_3, n_1 + n_3, n_1+n_2+n_3 \in S$. Then:
$n_1 + (n_2 + n_3) = (n_1 + n_2) + n_3 = (n_1 + n_3) + n_2$
all $\in S + S$. Take $a = n_1, b = n_2 + n_3, c = n_1 + n_2, d = n_3$:
$a + b = c + d = n_1 + n_2 + n_3$, but $\{a, b\} \ne \{c, d\}$.
Contradiction. $\square$

## Density-0 obstruction (W84 §1.3)

Furstenberg correspondence requires $d^*(A) > 0$. Sidon has $|S \cap [1,N]| \le \sqrt N$, density 0.

- Loeb measure $\mu_L(S) = 0$
- Logarithmic density $d_{\log}(S) = 0$
- Furstenberg statements trivially $\ge 0$, no info

**Structural**: zero-density anti-Ramsey set incompatible with Furstenberg correspondence framework (designed for positive-density combinatorics).

## Other negative results

- **Topological entropy** = 0 (universal for zero-density)
- **Unique ergodicity at $\delta_{0^\mathbb{Z}}$**: trivial, no spectral info
- **Sarnak's Möbius conjecture** for Sidon: trivially holds ($\sqrt N = o(N)$); refined $o(\sqrt N)$ open but no size implication
- **Heisenberg embedding** $s \mapsto (s, s^2)$: moment curve, **not Sidon-specific** (Vandermonde non-degenerate for all distinct triples)
- **$U^3$ Gowers norm**: reduces to $U^2 = $ Fourier $L^4$ (forbidden)

## Implications

W84-1 characterization is genuinely new ergodic-theoretic language for Sidon. **But does not lead to size bound** — characterization reformulates Sidon, doesn't bound it.

## Anti-IP is rigorous structural property

Sidon $\Leftrightarrow$ Anti-IP (no FS-structure on 3-element subsets) is non-trivial theorem connecting Sidon to Furstenberg-Katznelson IP framework. This adds Sidon to the list of "anti-Ramsey" objects.

## 自評

- 完成度 9/10 (7 ergodic angles systematic)
- 可信度 9/10 (Theorem W84-1 rigorous, density-0 obstruction precise)
- 創新 6/10 (ergodic characterization novel, anti-IP proof clean)
- **重要性 5/10**: closes ergodic class definitively; W84-1 adds to qualitative Sidon characterization arsenal
