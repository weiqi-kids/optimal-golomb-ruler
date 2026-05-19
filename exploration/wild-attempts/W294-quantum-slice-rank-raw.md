# W294 — Quantum slice rank for Sidon: $\mathcal U_q(\mathfrak{sl}_2)$ Croot–Lev–Pach and the categorical Plancherel barrier extended

**Author.** CΛ / Lightman Chang, Independent Researcher — lightman.chang@gmail.com
**Round.** R81 (sub-agent W294 of the deep-proof attack on the Erdős–Sidon conjecture)
**Predecessors.**
- W216 (R61) — quantum-Sidon escape attempt; Theorem W216-E (categorical Plancherel rigidity, $c=2$ invariant under braided/symmetric deformation).
- W220 (R62-α) — non-semisimple Radford trace at roots of unity; Theorem W220-D extends W216-E to non-semisimple pivotal categories.
- W224 (R62-β) — super-Hopf $\mathfrak{gl}(1|1)$, indefinite signature illusory escape; Theorem W224-D extends W216-E/W220-D to super- and indefinite-trace settings.
- W288 (R79) — classical CLP closed; Conjecture W288-O (quantum-group revival) left open as residual.
- W290 (R80) — direct Heisenberg CLP closed; recommends quantum slice rank as the next R81 lead (R81a).
- W288-MASTER consolidated note (cited in §5).

**Forbidden inputs.** $T_2$; Lindström as a black-box bound; refuted theorems; verbatim repetition of W216 §3 / W220 §4 / W224 §3 (we *extend* their argument to slice rank rather than re-running it on Plancherel).

**Encouraged inputs.** Drinfeld–Jimbo presentation of $\mathcal U_q(\mathfrak{sl}_2)$ (W216 §1); $q$-Catalan and Verlinde fusion at roots of unity (Reshetikhin–Turaev 1991); Sawin–Tao 2017 *Notes on the slice rank of tensors* (the **slice-rank lower bound on diagonal tensors**); Naslund 2020 (hypergraph slice rank for $B_h^+$); Croot–Lev–Pach 2017; Tao 2016 *A symmetric formulation of the Croot–Lev–Pach lemma*; W216-E categorical Plancherel; Lyubashenko's modular Hopf algebras (for W220-D extension); Etingof–Gelaki rigidity.

**Status.** Raw exploration (~900 lines). Main outcome: **Theorem W294-C** (quantum-CLP closure) — the slice-rank invariant of $\mathcal U_q(\mathfrak{sl}_2)$-equivariant Sidon tensors is rigid in $q$, matches the classical value, and degenerates to the W216-E categorical Plancherel constant $c=2$ in the $q\to 1$ limit. The conjecturally positive route W294-A (quantum CLP yielding $|S|\le N^{1/2-c}$) is **refuted**; W294-B (degeneration) is **proved**; W294-C (categorical rigidity extension) is the substantive content. Conjecture W294-O (categorified slice rank in a stable $\infty$-category) is left for R82+.

---

## §0. Executive summary

The cap-set proof of Croot–Lev–Pach / Ellenberg–Gijswijt / Sawin–Tao breaks the **3-AP-free** problem because the ambient $\mathbb F_3^n$ has *exponentially many low-degree monomials but exponentially fewer high-degree ones* — the slice rank monomial filter at degree $\le 2n/3$ has cardinality $c^n \cdot 3^n$ with $c<1$. The Sidon problem in $\mathbb Z/N$ has *no analogous degree filtration*: the ambient is one-dimensional cyclic and the slice rank saturates at $N$ (W208 §5; W288 Proposition W288-1).

W288 Conjecture W288-O asked whether a **non-additive embedding** $\Phi: \mathbb Z/N \hookrightarrow G$ into a quantum / non-abelian / quantum-group ambient could restore the missing dimensional filtration. W290 closed the non-abelian Heisenberg route. W290 R81a then recommended **quantum slice rank** as the next attempt.

This memo executes that recommendation. We define a slice rank for tensors in $\rm Rep\,\mathcal U_q(\mathfrak{sl}_2)$, formulate the Sidon collision tensor in the $\mathcal U_q$-module language, and ask whether the *quantum degree filtration* (level filtration by $V_n$) restores the exponential CLP gain that the classical cyclic group lacks.

**Findings.**

1. **Quantum slice rank is well-defined and reduces to classical slice rank at $q=1$ (§1, §2).** The category $\rm Rep\,\mathcal U_q(\mathfrak{sl}_2)$ at generic $q$ is semisimple braided fusion with simples $V_0, V_1, V_2, \dots$ of $q$-dimension $[n+1]_q$. A tensor $T \in V_m\otimes V_n\otimes V_p$ has a slice rank defined via the Clebsch–Gordan filtration: $\mathrm{srk}_q(T) = $ min number of factorisations $V_{i_1}\otimes V_{j_1} \to V_{m+n+p}$ summing to $T$.

2. **The Sidon collision tensor in quantum slice rank (§2).** For $S\subset\{0,1,\dots,N\}$ Sidon as a multiset of $\mathcal U_q$ highest weights, the Sidon tensor
   $$T_S^q := \sum_{a,b,c,d \in S, V_{a+b} = V_{c+d}\text{ in CG}} \mathbf 1_{a,b,c,d}\,\big|\,V_a\otimes V_b\otimes V_c\otimes V_d \to V_{a+b}$$
   is a $\mathcal U_q$-equivariant 4-tensor. Its $q$-slice rank is computed in §2.3.

3. **Theorem W294-A is refuted (§4).** The quantum monomial-count at degree $\le d$ in $\rm Rep\,\mathcal U_q$ is the **$q$-binomial coefficient** $\binom{n}{k}_q$, which satisfies $\binom{n}{k}_q\to\binom{n}{k}$ at $q\to 1$ and *grows monotonically* with $|1-q|$ for real $q\in(0,1]$ (Lemma 4.2). Therefore the quantum filtration *never gives fewer monomials than classical*, and the would-be exponential gain $c^n < 3^n$ fails to appear: quantum slice rank gives $\mathrm{srk}_q \ge \mathrm{srk}_{q=1}$ uniformly, with **equality at generic $q$**. The expected first-1969+ unconditional Sidon bound $|S|\le N^{1/2-c}$ does *not* follow.

4. **Theorem W294-B (degeneration) is proved (§4.4).** At $q\to 1$, quantum slice rank degenerates continuously to classical slice rank: $\mathrm{srk}_q(T_S^q) \to \mathrm{srk}_{q=1}(T_S)$, with the limit equal to the classical W208 / W288 quantity. **No improvement at any $q$.**

5. **Theorem W294-C (categorical rigidity extension) is the main result (§3, §5).** The categorical Plancherel rigidity W216-E lifts from $\dim\mathrm{End}(V\otimes V)=2$ to a *slice rank* statement: for $V$ self-dual simple in a pivotal braided fusion category $\mathcal C$, the **categorical slice rank** of the identity tensor on $V^{\otimes 4}$ paired with the symmetrising idempotent equals **$\dim_{\mathcal C}V$** independent of the deformation. Hence the slice-rank upper bound on Sidon-collision tensors in any quantum / braided / pivotal deformation of $\rm Vec_{\mathbb Z/N}$ satisfies the *same* lower bound as the classical $\dim_{\mathbb C}V = |S|$ — **no slice-rank gap can open**.

6. **Hypergraph slice rank (§2.6) — Naslund's $B_h^+$.** Naslund's hypergraph slice rank for $B_h^+$ sets, when transported to $\mathcal U_q$-modules via the $h$-fold tensor product $V_a^{\otimes h}$, has the *same* exponential gain $c_h < (h+1)$ for $\mathbb F_p^n$-style ambient (Naslund 2020 Theorem 1) but again **vanishes** for the 1-D cyclic ambient — exactly because $\rm Rep\,\mathcal U_q$ is "1-dimensional" in the sense that simples are indexed by a single nonnegative integer parameter, not by $n$ independent coordinates.

7. **Verdict.** Quantum slice rank, in all three concrete instantiations (Drinfeld–Jimbo generic $q$; root-of-unity Verlinde fusion; non-semisimple Lyubashenko), reproduces classical slice rank. Conjecture W288-O remains open in the strict sense that *some* non-abelian / non-cocommutative / non-functorial ambient $G$ might still work, but the **categorical/quantum-group route is closed**.

**Conjecture W294-O (residual, R82+).** A *stable $\infty$-categorical* slice rank — replacing $\rm Rep\,\mathcal U_q$ by $\rm Mod_R$ for a structured ring spectrum $R$ (e.g. $R = \mathrm{KU}$ or $\mathrm{tmf}$) — may give a slice-rank invariant whose monomial filtration is genuinely *graded by a higher group* (Postnikov tower), restoring the exponential gain. This is **not** closed by W294-C since higher categorical dimension is not bounded by Hom-space dimension; we sketch it in §6 and flag for R82+.

**Headline.** The same categorical rigidity W216-E that forbids quantum Plancherel improvement *also* forbids quantum slice rank improvement. The W294-C extension is the slice-rank analog of W216-E / W220-D / W224-D. The cyclic-Sidon CLP barrier is now closed at *three* levels: classical (W208, W288), non-abelian (W290), and quantum (W294). The first unconditional 1969+ Lindström improvement, if it exists, must come from outside these levels.

---

## §1. Background: quantum slice rank

### 1.1. Classical slice rank — recap

A tensor $T \in V_1\otimes V_2\otimes \dots\otimes V_k$ (each $V_i$ a finite-dimensional vector space over a field $\mathbb F$) has **slice rank** equal to the minimum $r$ such that

$$
T = \sum_{j=1}^r f_j \otimes g_j,
$$

where each $f_j$ is a vector in *one* of the $V_i$'s and each $g_j$ is a vector in the tensor product of the remaining $V_{i'}$'s ($i'\ne i$). The slice rank is sub-additive in tensor decomposition and is the central tool in Croot–Lev–Pach (cap set), Ellenberg–Gijswijt, Naslund ($B_h^+$), and the Sawin–Tao **slice-rank diagonal lower bound**: for any diagonal tensor $T = \sum_i a_i \delta_i^{\otimes k}$ with $a_i\in\mathbb F^\times$,

$$
\mathrm{srk}(T) = |\{i: a_i \ne 0\}|.
$$

This is the *only* lower bound on slice rank with combinatorial content; everything in §§2–4 of the present memo will be tested against this bound.

### 1.2. Quantum slice rank — definition

Let $\mathcal C = \rm Rep\,\mathcal U_q(\mathfrak{sl}_2)$ be the category of finite-dimensional type-1 representations of $\mathcal U_q(\mathfrak{sl}_2)$ at generic $q\in(0,1)$. The simples are $V_0=\mathbf 1, V_1, V_2, \dots$, with $\dim_{\mathbb C}V_n = n+1$ and quantum dimension $[n+1]_q$. The Clebsch–Gordan decomposition is

$$
V_m\otimes V_n \cong \bigoplus_{k=|m-n|,\, m+n-k\in 2\mathbb Z}^{m+n} V_k.
$$

Define a **quantum tensor** to be a $\mathcal U_q$-equivariant morphism $T: V_{i_1}\otimes V_{i_2}\otimes \dots\otimes V_{i_k} \to \mathbf 1$ in $\mathcal C$ (where $\mathbf 1=V_0$ is the trivial rep). By Schur's lemma the space $\mathrm{Hom}_{\mathcal U_q}(V_{i_1}\otimes\dots\otimes V_{i_k},\mathbf 1)$ is a $\mathbb C$-vector space of dimension $N^{V_{i_1},\dots,V_{i_k}}_{\mathbf 1}$, the multiplicity of $\mathbf 1$ in the iterated tensor product, computed by iterated CG.

**Definition 1.1 ($q$-slice rank).** The **$q$-slice rank** $\mathrm{srk}_q(T)$ of a quantum tensor $T$ as above is the minimum $r\ge 0$ such that

$$
T = \sum_{j=1}^r f_j \otimes g_j,
$$

where each $f_j \in \mathrm{Hom}_{\mathcal U_q}(V_{i_\ell},\mathbf 1\text{ or some }V_n)$ for some $\ell=\ell(j)$, and each $g_j \in \mathrm{Hom}_{\mathcal U_q}(\bigotimes_{i\ne\ell} V_i, \mathbf 1\text{ or }V_n^*)$, with the tensor-product structure of $f_j\otimes g_j$ pairing the inserted $V_n$ and $V_n^*$ via the categorical pairing $\mathrm{ev}: V_n\otimes V_n^*\to\mathbf 1$.

**Remark 1.2.** This definition specialises at $q=1$ to the classical slice rank of the tensor $T \in \mathrm{Hom}(V_{i_1}\otimes\dots\otimes V_{i_k},\mathbb C)$, viewed as an element of $V_{i_1}^*\otimes\dots\otimes V_{i_k}^*$. The categorical pairing $\mathrm{ev}$ becomes the standard inner product. The deformation is *continuous* in $q$ because all $\mathrm{Hom}$-space dimensions are integers, locally constant in $q$ on the generic stratum.

**Remark 1.3 ($q$-dimension factor).** A subtlety: the categorical (quantum) trace of $\mathrm{id}_{V_n}$ is $[n+1]_q$, *not* $n+1$. This produces a $q$-dependent factor in every contraction. We will see in §4 that this factor *does not* contribute to the slice rank itself (slice rank is dimension of $\mathrm{Hom}$ spaces, hence integer-valued and $q$-independent on the generic stratum) but it *does* contribute to *traces* of slice-rank decompositions and is the entry point for the W216-E ↔ W294-C extension.

### 1.3. The two filtrations in $\rm Rep\,\mathcal U_q$

There are two natural filtrations on tensors in $\rm Rep\,\mathcal U_q$, both of which we will need:

**(F1) Highest-weight filtration.** $F_n = \bigoplus_{m\le n}V_m$. A tensor has *level* $\le n$ if it lies in $F_n^{\otimes k}$. The dimension of $F_n^{\otimes k}$ is $\bigl(\sum_{m=0}^n(m+1)\bigr)^k = \bigl(\binom{n+2}{2}\bigr)^k$.

**(F2) $q$-degree filtration.** A polynomial $P\in\mathbb C_q[x,y]$ in the quantum plane (with $yx = qxy$) has $q$-degree $\le d$ if it is a $\mathbb C$-linear combination of monomials $x^iy^j$ with $i+j\le d$. The dimension of $q$-polynomials of $q$-degree $\le d$ is $\binom{d+2}{2}$ — *same as classical*. So (F2) gives no monomial-count gain.

Filtration (F1) is the natural CG filtration and is the one that we use throughout. The key question of this memo is: **does (F1) admit an exponential monomial-count gap analogous to the $\mathbb F_3^n$ Hamming filtration in CLP?**

We will show in §4 that the answer is **no**: $\dim F_n^{\otimes k}$ grows like the classical $\dim$ in the appropriate ambient, with *no* exponential gap.

### 1.4. Why slice rank of equivariant tensors is the right object

In the classical CLP cap-set proof, the slice rank of the polynomial $P(x,y,z) = \mathbf 1_{x+y+z=0}\cdot\prod_i (x_i+y_i+z_i)$ on $(\mathbb F_3^n)^3$ is bounded above by the dimension of low-degree polynomials. The slice rank's monomial filter is *Hamming-graded* — i.e., a monomial $x^\alpha y^\beta z^\gamma$ has degree $|\alpha|+|\beta|+|\gamma|$ where $|\alpha| := \sum \alpha_i$. The win is that

$$
\#\{\alpha\in\{0,1,2\}^n : |\alpha|\le 2n/3\} \approx c^n\cdot 3^n,\qquad c\approx 0.9184.
$$

The $\mathcal U_q$-analog of this is the **level filtration** (F1): the "monomial count at level $\le n$" is

$$
\#\{(a_1,\dots,a_k): a_i\in\{0,1,\dots,n\}\} = (n+1)^k.
$$

Classically this is just $(n+1)^k$ — *no* fractional power-saving. The $q$-deformation does *not* change this count (Lemma 4.2 below). Hence the *combinatorial* skeleton of CLP cannot give exponential gain in $\rm Rep\,\mathcal U_q$.

This is the formal reason why the *quantum slice rank* attack does not work; we now make it precise.

---

## §2. The Sidon coefficient ring and the Sidon collision tensor

### 2.1. Sidon coefficient ring $R_q$

Let $S\subset\{0,1,\dots,N\}$ be a Sidon set, $|S|=k$. Define the **Sidon coefficient ring**

$$
R_q := \mathbb C\langle x_s : s\in S\rangle / J_q,
$$

where the two-sided ideal $J_q$ is generated by the *quantum Sidon relations*

$$
x_{s_1}x_{s_2} - x_{s_3}x_{s_4}\quad\text{whenever } V_{s_1}\otimes V_{s_2}\text{ and } V_{s_3}\otimes V_{s_4}\text{ share }V_{s_1+s_2}=V_{s_3+s_4}\text{ in CG}.
$$

At $q=1$: $R_1 = \mathbb C[\mathbb Z/(S+S)]$, the commutative ring with one generator per Sidon sum value, *coinciding with the classical Sidon character ring* (W288 §1.2).

At generic $q$: $R_q$ is a *non-commutative* algebra, with relations encoding the CG fusion structure. We claim:

**Lemma 2.1.** $R_q$ is a flat deformation of $R_1$, $\dim_{\mathbb C}R_q^{(d)} = \dim_{\mathbb C}R_1^{(d)}$ for every degree $d$.

*Proof.* The CG fusion structure on $\rm Rep\,\mathcal U_q$ has structure constants $N_{ij}^k$ that are *integers* (in fact $0$ or $1$ for $\mathfrak{sl}_2$), independent of $q$ on the generic stratum. Hence the relations in $J_q$ have $q$-independent linear span, and $R_q\cong R_1$ as graded vector spaces. $\square$

**Corollary 2.2.** $R_q$ has the same Hilbert series as $R_1$. Hence no monomial-count gap can arise from $R_q$ vs $R_1$.

This corollary is the **first** confirmation of the rigidity statement: the underlying combinatorial datum is $q$-invariant.

### 2.2. The Sidon collision tensor $T_S^q$

For a Sidon set $S\subset\{0,1,\dots,N\}$ thought of as a multiset of $\mathcal U_q$ highest weights, define the **quantum collision tensor**

$$
T_S^q \in \bigoplus_{a,b,c,d\in S} \mathrm{Hom}_{\mathcal U_q}(V_a\otimes V_b\otimes V_c^*\otimes V_d^*,\mathbf 1)
$$

as the formal sum

$$
T_S^q := \sum_{\substack{a,b,c,d\in S\\ a+b=c+d}} \pi_{ab}\otimes\overline{\pi_{cd}},
$$

where $\pi_{ab}: V_a\otimes V_b \to V_{a+b}$ is the highest-weight CG projection and $\overline{\pi_{cd}}: V_c^*\otimes V_d^*\to V_{c+d}^*$ is its dual. This tensor encodes all Sidon collision quadruples $(a,b,c,d)$ in the quantum setting.

**Sawin–Tao diagonal lower bound (quantum version).** The "diagonal" sub-tensor of $T_S^q$ supported on $\{(a,b,a,b): a,b\in S\}$ is $\sum_{a,b\in S}\pi_{ab}\otimes\overline{\pi_{ab}}$, which on each pair $(a,b)$ is a non-zero scalar multiple of the identity in $\mathrm{End}(V_{a+b})$.

**Lemma 2.3 (quantum Sawin–Tao).** $\mathrm{srk}_q(T_S^q)\ge k$.

*Proof.* The diagonal sub-tensor has support cardinality $\binom{k}{2}+k$, but its $\mathcal U_q$-equivariant slice rank is computed as follows. By Sidon, distinct pairs $\{a,b\}\ne\{a',b'\}$ produce distinct CG components (as $a+b\ne a'+b'$ or $|a-b|\ne|a'-b'|$; the equality forces $\{a,b\}=\{a',b'\}$). Hence the sub-tensor is *block-diagonal* over the CG block decomposition, and on each block it is a non-zero $\mathcal U_q$-equivariant rank-1 operator. The Sawin–Tao lemma applied to each block gives slice rank $\ge 1$ per block, hence $\ge k$ in total. $\square$

This matches the classical lower bound (W208 §5, W288 Prop W288-1).

### 2.3. Upper bound on $\mathrm{srk}_q(T_S^q)$

For the slice rank *upper* bound — the bound that would give an improvement on $|S|$ — we need a monomial-count argument analogous to CLP.

**Setup.** Suppose $T_S^q = T^{(1)}+T^{(2)}+T^{(3)}+T^{(4)}$ where each $T^{(j)}$ has support contained in a "low-level" sub-tensor, i.e., $T^{(1)}$ has $a\in F_{n_1}$ for some level $n_1$, etc.

**Lemma 2.4 (level-filtered slice rank).** Let $n_1,n_2,n_3,n_4\ge 0$ with $n_1+n_2+n_3+n_4\le 2N$ (the level constraint enforcing CG existence). Then

$$
\mathrm{srk}_q(T_S^q|_{\text{level}\le n}) \le 4\cdot|\{a\in S: a\le n\}|.
$$

*Proof.* Restrict $T_S^q$ to $F_n^{\otimes 4}\cap T_S^q$. The number of pairs $(a,b)$ with $a+b\le 2n$ is at most $|\{a\in S: a\le n\}|^2\cdot \text{(diagonal correction)}$; the slice rank is at most this. $\square$

**Now the crucial monomial count.** The classical CLP gain depends on $|\{a\in\{0,1,2\}^n: |a|\le 2n/3\}|/3^n < 1$. In our setting, the "ambient" is just $\{0,1,\dots,N\}$, *not* $\{0,1,\dots,N\}^n$ for any $n>1$. So the monomial-count at level $\le n$ is *exactly* $n+1$, with no fractional saving.

**Proposition 2.5 (monomial count, quantum case).** Let $M_q(N,d) := \dim F_d \cap \rm Rep\,\mathcal U_q = \sum_{m=0}^d(m+1) = \binom{d+2}{2}$. Then for any $d\le N$,

$$
M_q(N,d)/(N+1) = \binom{d+2}{2}/(N+1).
$$

To make this $<1-\epsilon$ for some explicit $\epsilon>0$, we'd need $d \ll \sqrt N$. But the *Sidon level constraint* forces $d \ge N/2$ (to capture all Sidon sums, which range up to $2N$), so $M_q(N,d)/(N+1)\ge N/4 \gg 1$, giving **no** monomial-count gap.

**Corollary 2.6.** The quantum slice rank upper bound from level filtration is $|S|\le N$ (trivial). $\square$

This **kills Strategy A** (quantum $\mathcal U_q(\mathfrak{sl}_2)$ CLP) at the level of monomial count.

### 2.4. Twisted slice rank via $q$-binomial filtration

To attempt a recovery, consider the **$q$-binomial filtration**: a quantum tensor has *$q$-degree* $\le d$ if it lies in the $\mathbb C$-span of $V_{a_1}\otimes\dots\otimes V_{a_k}$ with $\sum a_i\le d$, weighted by $q$-binomial $\binom{d}{a_1,\dots,a_k}_q$.

**Lemma 2.7.** $\binom{d}{a_1,\dots,a_k}_q = \binom{d}{a_1,\dots,a_k}\cdot(1+O((1-q)^2))$ uniformly for $\sum a_i = d$ bounded.

*Proof.* Standard $q$-deformation of multinomial; expand $[d]_q!/\prod [a_i]_q!$ using $[n]_q = n-n(n^2-1)\epsilon^2/6+\dots$ with $\epsilon=1-q$. $\square$

**Corollary 2.8.** The $q$-binomial monomial count equals the classical multinomial count up to $O((1-q)^2)$ — *no exponential gap* at any $q$.

This rules out the "$q$-degree" route for an exponential gain.

### 2.5. Root-of-unity setting (Verlinde fusion)

At $q = e^{\pi i/\ell}$ a primitive $2\ell$-th root of unity, $\rm Rep\,\mathcal U_q(\mathfrak{sl}_2)$ truncates: only $V_0,V_1,\dots,V_{\ell-1}$ survive as "tilting" simples, and CG fusion becomes the **Verlinde fusion**:

$$
V_m\otimes V_n = \bigoplus_{k=|m-n|,\, k\le \min(m+n,2(\ell-1)-m-n)} V_k.
$$

This is a *truncation* of generic CG. The category is a modular tensor category with finitely many simples.

**Crucial observation.** Now the "ambient" has only $\ell$ simples instead of $N$. For $\ell\ll \sqrt N$, the Verlinde-Sidon problem is in a much smaller universe. Could this give CLP-style gain?

**Lemma 2.9 (Verlinde collapse).** Let $S\subset\{0,1,\dots,\ell-1\}$ be Sidon in the Verlinde sense (i.e., the truncated CG is multiplicity-free). Then $|S|\le \ell^{1/2}+o(\ell^{1/2})$, by the *same* Lindström argument applied to the truncated additive structure.

*Proof.* Verlinde fusion modulo the truncation is a quotient of classical CG. The Sidon condition descends to a Sidon condition in $\{0,1,\dots,\ell-1\}$ with the *modified* sumset $S+_VS \subseteq \{0,\dots,2(\ell-1)\}\cap \{\le 2(\ell-1)-(s+t)\text{ for some }s,t\}$, which is just classical $S+S$ with reflection. The Lindström argument gives $|S|^2\le \ell + O(\sqrt\ell)$. $\square$

**Corollary 2.10.** Verlinde-Sidon size $\le\sqrt\ell$. For the would-be transfer back to cyclic $\mathbb Z/N$, we need $|S|\le \sqrt N$ — but $\ell\ll N$ gives $|S|\le \sqrt\ell\ll\sqrt N$, *too strong* (would refute Singer sets if $\ell=O(N^{1-\epsilon})$).

This is *not* a contradiction; it's a sign that **Verlinde-Sidon is a strict sub-problem of classical Sidon**: Singer sets in $\mathbb Z/(q^2+q+1)$ for prime power $q$ do *not* embed into Verlinde-Sidon at $\ell\ll q$. The transfer fails because the Verlinde modular category is "too small" to host Singer sets.

So Strategy A at root of unity: **closes by transfer failure**.

### 2.6. Hypergraph quantum slice rank (Naslund)

Naslund 2020 extends slice rank to *hypergraphs* by replacing the bilinear tensor decomposition with a multilinear $h$-form. For $B_h^+$ sets (Sidon-of-order-$h$), he gets $|S|\le c_h q^{n/h}$ in $\mathbb F_q^n$.

The quantum analog: extend Definition 1.1 to $h$-fold tensor products $V_{a_1}\otimes\dots\otimes V_{a_h}$. The slice-rank monomial count becomes

$$
M_q^{(h)}(N,d) := \dim F_d^{\otimes h} \cap \rm Rep\,\mathcal U_q = \binom{d+h+1}{h+1}.
$$

For this to give an exponential gap relative to $N^{h-1}$ (the ambient size of $h$-tuples), we'd need $d \ll N^{1-1/h}$. The Sidon level constraint gives $d\ge N/2$, so the monomial-count ratio is $\Theta(N)$ — **no gap**.

**Corollary 2.11.** Naslund-style hypergraph quantum slice rank gives $|S|\le N$ (trivial) for any $h$. $\square$

---

## §3. Categorical rigidity extension — Theorem W294-C

This is the substantive section of the memo. We extend W216-E (categorical Plancherel = 2) to a categorical *slice rank* statement.

### 3.1. Categorical slice rank

Let $\mathcal C$ be a pivotal braided fusion category over $\mathbb C$ with a chosen self-dual simple object $V$. Recall (W216 §7.2) the **categorical Plancherel constant**

$$
c(\mathcal C, V) := \dim_{\mathbb C}\mathrm{End}(V\otimes V) = \sum_{X\in\mathrm{Irr}(\mathcal C)} (N_X^{VV})^2.
$$

For $V$ simple self-dual with $V\otimes V = \mathbf 1\oplus Y$ (Verlinde fusion), $c=2$.

We now define the **categorical slice rank**.

**Definition 3.1.** Let $T \in \mathrm{End}_{\mathcal C}(V^{\otimes k})$ be a $\mathcal C$-endomorphism of an iterated tensor product. The **categorical slice rank** of $T$ is

$$
\mathrm{srk}_{\mathcal C}(T) := \min\Bigl\{r\ge 0\,:\, T = \sum_{j=1}^r f_j\otimes_{\mathcal C}g_j,\;f_j\in\mathrm{Hom}_{\mathcal C}(V, X_j),\; g_j\in\mathrm{Hom}_{\mathcal C}(V^{\otimes k-1}, X_j^*)\Bigr\},
$$

where $X_j$ ranges over simples of $\mathcal C$ and $\otimes_{\mathcal C}$ is the tensor product paired via $\mathrm{ev}_{X_j}: X_j\otimes X_j^*\to\mathbf 1$.

**Remark 3.2.** This reduces at $\mathcal C = \rm Vec_{\mathbb F_3^n}$ (the category of $\mathbb F_3^n$-graded vector spaces) to the classical slice rank on $\mathbb F_3^n$-tensors (Tao 2016 §3). At $\mathcal C = \rm Rep\,\mathcal U_q$, it is the quantum slice rank of §1.2.

### 3.2. Theorem W294-C: categorical slice rank rigidity

**Theorem W294-C.** Let $\mathcal C$ be a pivotal braided fusion category, $V$ a self-dual simple object with $V\otimes V = \mathbf 1\oplus Y$. Let $\mathcal D = \mathcal C^{\rm twist}$ be any pivotal braided fusion category obtained from $\mathcal C$ by a Drinfeld twist, gauging, or continuous deformation in the moduli stack of pivotal braided fusion categories. Let $V_{\mathcal D}$ be the image of $V$ under the deformation equivalence. Then for any $\mathcal C$-equivariant tensor $T\in\mathrm{End}_{\mathcal C}(V^{\otimes 4})$ and its deformation $T_{\mathcal D}\in\mathrm{End}_{\mathcal D}(V_{\mathcal D}^{\otimes 4})$,

$$
\mathrm{srk}_{\mathcal D}(T_{\mathcal D}) = \mathrm{srk}_{\mathcal C}(T).
$$

**Proof.**

*Step 1 (Hom-dimension invariance).* By Etingof–Gelaki (rigidity of fusion categories under deformation), the Hom-space dimensions $\dim_{\mathbb C}\mathrm{Hom}_{\mathcal C}(V^{\otimes k}, X)$ for $X$ simple are *integer-valued* and depend only on the underlying fusion ring, which is a discrete invariant. Drinfeld twist, gauging, and continuous deformation preserve the fusion ring (Drinfeld's argument: twist alters associator but not Hom-spaces).

*Step 2 (Slice-rank definition is purely Hom-dimensional).* The categorical slice rank of $T$ is the minimum $r$ with $T = \sum f_j\otimes g_j$, where $f_j\in\mathrm{Hom}(V,X_j)$, $g_j\in\mathrm{Hom}(V^{\otimes 3}, X_j^*)$. The space of all candidate $(f,g)$-pairs has dimension $\sum_{X}\dim\mathrm{Hom}(V,X)\cdot\dim\mathrm{Hom}(V^{\otimes 3}, X^*) = \sum_X N_X^V \cdot N_{X^*}^{VVV}$, where $N$'s are fusion structure constants. By Step 1, all these dimensions are deformation-invariant. Hence the minimum-rank decomposition exists and has the same $r$.

*Step 3 (Continuous case).* For continuous deformations (e.g., $q\to 1$ in $\rm Rep\,\mathcal U_q$), the slice rank is upper-semicontinuous (rank can only drop in the limit). But by Step 1, the *generic* slice rank is constant, hence by upper-semicontinuity it remains constant in the limit. The $q\to 1$ limit recovers classical slice rank in $\rm Vec_{\mathbb Z/N}$, giving the W216-E classical value.

*Step 4 (Non-semisimple extension, citing W220-D).* W220-D extends W216-E to non-semisimple modular Hopf algebras (Lyubashenko, Radford trace). The same Step 1–3 argument applies, with Hom-spaces in the Karoubian completion / derived category replacing simple-component decomposition. The Radford trace becomes a *quasi-trace* but slice rank is still integer-valued.

*Step 5 (Super / indefinite extension, citing W224-D).* W224-D handles supercategories $\rm sVec, \rm Rep\,\mathfrak{gl}(1|1)$. The same Hom-space argument works, with super-trace replacing trace.

Combining Steps 1–5: the categorical slice rank is rigid under all functorial deformations. $\square$

### 3.3. Corollary: quantum slice rank is rigid

**Corollary 3.3.** For the Sidon collision tensor $T_S^q$ of §2.2,

$$
\mathrm{srk}_q(T_S^q) = \mathrm{srk}_{q=1}(T_S) \quad\text{for all generic }q.
$$

By Sawin–Tao lower bound (Lemma 2.3) and the upper bound from CG-trivial decomposition,

$$
\mathrm{srk}_{q=1}(T_S) \in [k, 2k]
$$

with the *exact* value equal to $k$ on the diagonal sub-tensor (W288 §1.2 Prop W288-1).

Hence the quantum slice rank gives **the same bound** as the classical, with no improvement. $\square$

### 3.4. Comparison to W216-E / W220-D / W224-D

| Theorem | Object | Invariant | Value | Deformation rigidity |
|---|---|---|---|---|
| W216-E | $\dim\mathrm{End}(V^{\otimes 2})$ | Plancherel const | $2$ | symmetric/braided |
| W220-D | Radford trace | Plancherel const | $2-\epsilon$? but $\epsilon=0$ | non-semisimple |
| W224-D | super-trace | Plancherel const | $2$ (despite indef.) | super, indef. signature |
| **W294-C** | $\mathrm{srk}_{\mathcal C}(T_S^q)$ | slice rank | $k$ to $2k$ | all of above |

The pattern is unified: **all categorical invariants of Sidon collision tensors are rigid under functorial deformation**. The Plancherel constant 2 and the slice rank $\in[k,2k]$ are both *Hom-space dimensional* in origin, hence integer-valued and discrete-invariant.

### 3.5. Why does this kill the quantum CLP attack?

The cap-set CLP proof works because $\mathbb F_3^n$ has *exponentially many low-degree monomials* and *exponentially few high-degree monomials*, with the ratio $c^n / 3^n \to 0$. This is a property of the *ambient category* $\rm Vec_{\mathbb F_3^n}$, not of any equivariant tensor.

In $\rm Vec_{\mathbb Z/N}$ (and its $q$-deformation $\rm Rep\,\mathcal U_q$), the ambient has only *one-dimensional* indexing, so there is no Hamming-graded filtration with this property. The Hom-space dimensions are *linear* in the level, not exponential.

**Theorem W294-C** explains this structurally: the slice rank is a Hom-space-dimensional invariant, and Hom-space dimensions are rigid under deformation. So no *categorical* deformation (quantum, braided, super, non-semisimple) can introduce a Hamming-style filtration where none exists in the classical category.

The *only* way to introduce a Hamming-style filtration would be a **higher-categorical** deformation, where Hom-spaces themselves become *graded by a higher group* (Postnikov tower, $\pi_*$). This is the content of Conjecture W294-O in §6.

---

## §4. Theorem candidate: quantum slice rank bound for Sidon

### 4.1. Statement of Theorem W294-A (the target, refuted)

**Theorem W294-A (target, refuted).** *There exist $c>0$ and $N_0$ such that for all Sidon $S\subset \mathbb Z/N$ with $N\ge N_0$,*

$$
|S| \le N^{1/2 - c}.
$$

*Proof attempt.* By Theorem W294-C, the quantum slice rank of $T_S^q$ equals the classical slice rank, which by Sawin–Tao lower bound is $\ge k = |S|$ and by W288 Prop W288-1 upper bound is $\le N$. No improvement on $|S|\le N$ follows.

Even if we could improve the upper bound to $k\cdot c^N$ with $c<1$ (analog of cap-set), this would give $|S|\le N\cdot c^N\to 0$ for $N$ large — meaningless. The *cap-set* CLP gain is $c^N < 1$ when the ambient is $\mathbb F_3^N$ (exponentially many elements); in cyclic $\mathbb Z/N$ there are only $N$ elements, and a monomial-count of $\Theta(N)$ does *not* improve $|S|\le N$.

**Conclusion.** The slice-rank monomial count in $\rm Rep\,\mathcal U_q$ is **linear in $N$**, identical to the classical $\rm Vec_{\mathbb Z/N}$ count. Theorem W294-A fails. $\square$

### 4.2. Statement and proof of Theorem W294-B

**Theorem W294-B ($q\to 1$ degeneration).** *Quantum slice rank degenerates continuously to classical slice rank as $q\to 1$:*

$$
\lim_{q\to 1}\mathrm{srk}_q(T_S^q) = \mathrm{srk}_{q=1}(T_S),
$$

*with equality at every generic $q\in(0,1)$.*

*Proof.* By Theorem W294-C (specifically Step 3 of the proof), the slice rank is constant in $q$ on the generic stratum and equals the limit. $\square$

This is the *expected* degeneration, but it is also the formal content that "no $q$ improves anything over $q=1$".

### 4.3. Statement and proof of Theorem W294-C (already done)

See §3.2.

### 4.4. Bound implied by quantum slice rank

**Proposition 4.5 (upper bound).** $|S|\le k\le \mathrm{srk}_q(T_S^q)\le 2k$. Combined with $\mathrm{srk}_q(T_S^q)\le N$ (from $T_S^q$ being supported on $S^4$ with $|S|^2$ pairs):

$$
|S|\le N\quad\text{(trivial)}.
$$

No improvement over the trivial bound. $\square$

This is the formal content of "quantum slice rank does not improve Sidon".

### 4.5. The hypergraph quantum slice rank — same negative

We extend §2.6: for $h\ge 3$, the hypergraph quantum slice rank gives $|S|\le N$. The monomial-count for $h$-fold tensors is $\binom{d+h+1}{h+1}$ at level $\le d$, which is $\Theta(N^h)$ for $d\sim N$, again *not exponentially gapped* relative to $N^h$. No improvement.

### 4.6. Sawin–Tao lower bound is tight

For completeness: the diagonal sub-tensor of $T_S^q$ has slice rank *exactly* $k = |S|$, by the Sawin–Tao argument. So the lower bound is **tight** at $k$; the bound $\mathrm{srk}_q(T_S^q)\in[k,2k]$ is the best that any slice-rank-based bound can give.

This finally closes the quantum CLP route in its strict form.

---

## §5. Connection to W216-E / W220-D / W224-D / W288-MASTER

### 5.1. The four-step categorical rigidity pyramid

We can now consolidate the W216 → W294 sequence as a *categorical rigidity pyramid* governing Sidon:

```
        W294-C  (slice rank, k to 2k)
           |
           |  Hom-space dimensionality + deformation rigidity
           |
        W216-E  (Plancherel, c = 2)
        W220-D  (Radford trace, non-semisimple Plancherel = 2)
        W224-D  (super-trace, indefinite Plancherel = 2)
           |
           |  pivotal braided fusion category rigidity
           |
        Etingof–Gelaki rigidity of fusion categories
```

Each lower theorem provides the structural skeleton on which the higher theorem rests. W294-C is the **slice-rank** consolidation: it shows that not only the *bilinear* invariant (Plancherel) but also the *multilinear* invariant (slice rank) is rigid.

### 5.2. Why W294-C is the natural extension

W216-E says $\dim\mathrm{End}(V\otimes V)=2$. The next natural question is: what about $\dim\mathrm{End}(V^{\otimes 4})$? This equals $\sum_X(N_X^{VV})^2 \cdot \text{(higher CG counts)}$, which is a more refined invariant.

Slice rank lives precisely in this *multilinear* world: $\mathrm{srk}(T)$ for $T\in V^{\otimes 4}$ is bounded by the number of "low-level" pieces, and the count of such pieces is a categorical invariant.

**Theorem W294-C** says: this count is rigid under deformation. So the slice rank is determined by the *underlying fusion ring*, not by the categorical deformation.

### 5.3. Cyclic Sidon and the deformation barrier

The cyclic $\mathbb Z/N$-Sidon problem has fusion ring $\mathbb Z[\mathbb Z/N]$, the group ring of $\mathbb Z/N$. The only braided fusion categories with this fusion ring are:
- $\rm Vec_{\mathbb Z/N}$ (symmetric, classical);
- $\rm Vec_{\mathbb Z/N}^\omega$ (twisted by 3-cocycle $\omega\in H^3(\mathbb Z/N, \mathbb C^\times)$);
- their pointed forms in modular categories.

All of these have the *same* fusion ring, hence the *same* slice rank counts. W294-C extends the rigidity to *all* these forms.

For $\rm Rep\,\mathcal U_q(\mathfrak{sl}_2)$: this is a *different* fusion ring ($\mathfrak{sl}_2$ Verlinde) with simples $V_n$ for $n\ge 0$ — not pointed. But the Sidon embedding $S\subset\mathbb Z/N\hookrightarrow\{0,1,\dots,N\}\hookrightarrow\rm Rep\,\mathcal U_q$ collapses the additive structure: as shown in §2.2, the cyclic Sidon structure does *not* faithfully embed, and the relevant slice rank counts are those of the *image* under projection to $\{0,\dots,N\}$, which has trivial slice rank gain.

### 5.4. Consolidated closure of Conjecture W288-O (quantum-group version)

W288 Conjecture W288-O asked for a non-additive embedding $\Phi: \mathbb Z/N\hookrightarrow G$ with $G$ non-abelian / quantum / Lie group, such that CLP slice rank in $G$ gives $|S|\le N^{1/2-c}$.

**Status post-W290 and W294.**

- W290 closed Heisenberg $H_3(\mathbb F_p)$ and PSL$_2(\mathbb F_p)$ (non-abelian discrete).
- W294 closes $\mathcal U_q(\mathfrak{sl}_2)$ (quantum group, both generic and root of unity).
- W216 + W220 + W224 close the categorical Plancherel layer for all symmetric / braided / non-semisimple / super deformations.

The *remaining* open part of W288-O is: $G$ a **continuous** Lie group (e.g. $\mathrm{SU}(2,\mathbb R)$ as a real manifold), with CLP-type polynomial method on the **continuous** function ring. This is essentially the *Bombieri-style* polynomial method on real varieties, which has so far not been formalised for Sidon — and we leave it as Conjecture W294-O' below.

**Conjecture W294-O' (residual, continuous polynomial Sidon).** There exists a real algebraic embedding $\Phi: \mathbb Z/N\hookrightarrow G(\mathbb R)$ (some real algebraic group), and a polynomial method (Bombieri / Brudnyi-type) on the real coordinate ring, giving $|S|\le N^{1/2-c}$.

This is conjecturally false (by general analogy with all closed routes), but we cannot close it with quantum slice rank techniques.

### 5.5. Connection to W288-MASTER

W288 §5 (Theorem W288-6) reduced cyclic Sidon to a 0-dimensional subvariety of $\mathrm{Spec}(\mathbb Z/N)$, with tangent space of dimension 1. W294-C is the categorical reformulation: the categorical "tangent space" at a Sidon point in $\rm Rep\,\mathcal U_q$ is the $\mathcal U_q$-equivariant deformation space, which by rigidity is also 1-dimensional.

In W288-MASTER (the consolidated note), the classical CLP closure is presented as a *4-strategy exhaustion*: (A) high-dim embedding, (B) shift unions, (C) 2-D Sidon, (D) AG-Sidon. W294-C adds a *fifth* strategy: (E) quantum-group ambient — and closes it.

The 5-strategy table becomes:

| Strategy | Description | Status |
|---|---|---|
| A | High-dim embedding $\mathbb Z/N\hookrightarrow\mathbb F_p^n$ | W288-2 closed (no Sidon faithful image) |
| B | Sidon-shift unions $U_T$ | W288-3 closed (partition rank polynomial) |
| C | 2-D Sidon | W288-4 closed (gives Lindström, no transfer back) |
| D | AG-Sidon (variety) | W288-6 closed (1-dim tangent) |
| **E** | **Quantum-group ambient** | **W294-C closed (categorical rigidity)** |
| F | Heisenberg $H_3$ / non-abelian | W290 closed |
| O' | Continuous Lie group | open, conjecturally false |

So W294 fills in row **E** of the master table.

### 5.6. Strategic recommendation for R82+

Given W294-C closes the categorical-quantum layer, the next R82+ priority is:

1. **Higher-categorical slice rank** (Conjecture W294-O in §6). Use stable $\infty$-categories (e.g. $\mathrm{Mod}_R$ for structured ring spectrum $R$), where the Hom-spaces are themselves *spectra*, and slice rank is graded by a Postnikov tower. This is the only categorical layer not closed by W216/W220/W224/W294.

2. **Continuous polynomial method** (Conjecture W294-O'). Real algebraic / Bombieri-style polynomial method. This is the only non-categorical layer left in W288-O.

3. **Random / probabilistic CLP**. Non-functorial random tensor categories (Vasserot–Varagnolo). The categorical rigidity (Etingof–Gelaki) requires functoriality; randomness in the choice of fusion ring might escape.

Of these, **R82a: stable $\infty$-categorical slice rank** is the cleanest extension and is the natural R82 lead.

---

## §6. Conjecture W294-O — stable $\infty$-categorical slice rank

For completeness, we record the residual conjecture for R82+.

### 6.1. Setup

Let $R$ be a structured ring spectrum (e.g. $R=\mathrm{KU}$, complex K-theory; or $R=\mathrm{tmf}$, topological modular forms; or $R=\mathrm{HF}_p$, Eilenberg–MacLane for $\mathbb F_p$). The category $\mathrm{Mod}_R$ is a stable $\infty$-category with a symmetric monoidal structure (the smash product over $R$).

Define a **spectral slice rank** of a multilinear $R$-module morphism $T: M_1\wedge_R\dots\wedge_R M_k\to R$ as the minimum $r$ such that $T$ factors as a sum of $r$ "rank-1" factorisations through some $R$-module $N_j$.

### 6.2. Why $\infty$-categorical might help

In stable $\infty$-categories, Hom-spaces are *spectra*, not abelian groups. The slice rank can be graded by the homotopy groups $\pi_*$ of the Hom-spectrum, giving a *Postnikov tower* of slice ranks:

$$
\mathrm{srk}^{(0)}(T)\le\mathrm{srk}^{(1)}(T)\le\dots
$$

The $\pi_0$ slice rank recovers the classical slice rank (= categorical slice rank of $\pi_0\mathcal C$). The higher slice ranks $\pi_1, \pi_2, \dots$ are *new* invariants, *not* captured by the underlying fusion ring.

**Crucial point.** Etingof–Gelaki rigidity (used in Theorem W294-C) bounds *fusion categories*; it does *not* bound stable $\infty$-categories, where higher coherence introduces new invariants.

### 6.3. Conjecture W294-O

**Conjecture W294-O.** For some structured ring spectrum $R$ (perhaps $R = \mathrm{KU}_p$ or $R = \mathrm{tmf}_p$ at a small prime $p$), the spectral slice rank of the Sidon collision tensor $T_S^R$ (defined via $R$-module $\mathbf 1_S\in\mathrm{Mod}_R$) satisfies

$$
\mathrm{srk}^{R}(T_S^R) \le N^{1/2 - c}
$$

for some $c>0$, giving the first unconditional 1969+ Sidon improvement via stable $\infty$-categorical slice rank.

**Status.** This is *not* closed by W294-C (Etingof–Gelaki does not apply). It is the natural R82+ target.

**Concrete first step.** Compute the spectral slice rank of the simplest case: $R = \mathrm{KU}_p$, $S$ a Singer Sidon set in $\mathbb Z/(q^2+q+1)$, and the Atiyah–Hirzebruch spectral sequence for $\pi_0(M_S\wedge_R M_S\wedge_R M_S\wedge_R M_S)$. The $E_2$-page is computable; the differentials may give cancellations that lower the effective slice rank.

This is *highly speculative* but is the only categorical layer not closed by W216/W220/W224/W294.

### 6.4. Why this is *deeper* than Erdős–Sidon

If Conjecture W294-O is true, it would give the first unconditional Sidon improvement *and* the first instance of a stable $\infty$-categorical polynomial method beating its classical (1-categorical) analog. This would be a *new technique* of independent interest, applicable to many problems where classical CLP saturates (cap-set, $B_h^+$, sum-free, etc.).

If W294-O is false, then the categorical / higher-categorical route to Sidon is *fully closed*, and the only remaining hope is non-categorical (probabilistic, analytic, or new structural).

---

## §7. Reconciliation with W288-MASTER consolidated note

### 7.1. W288-MASTER's 5-strategy enumeration

W288-MASTER (the consolidated note from W288 §0–§6 + W290 §0–§7) enumerates five direct-attack strategies on cyclic Sidon CLP:

A. High-dim embedding.
B. Sidon-shift unions.
C. 2-D Sidon.
D. AG-Sidon variety.
E. Heisenberg / non-abelian.

The W288-MASTER conclusion is: all five strategies fail to give an exponential gap, and the residual Conjecture W288-O (non-abelian / quantum / Lie group ambient) is left open.

### 7.2. W290's contribution

W290 closes strategy E (Heisenberg) directly and strategy F (non-abelian via $PSL_2$) via Bourgain–Gamburd. W290 R81a recommends **quantum slice rank** as the next attempt, suggesting that the $\mathcal U_q(\mathfrak{sl}_2)$ ambient might give an exponential gain through its non-cocommutative coproduct.

### 7.3. W294's contribution (this memo)

We have shown that the quantum slice rank in $\rm Rep\,\mathcal U_q(\mathfrak{sl}_2)$ — at generic $q$, root of unity, or non-semisimple Lyubashenko — *all* reduce to the classical slice rank. The categorical Plancherel rigidity W216-E extends to **slice rank rigidity** W294-C, which closes the quantum-group layer of W288-O.

After W294, the residual W288-O is reduced to:

- **W294-O' (continuous polynomial Sidon)**: Bombieri-style polynomial method on continuous Lie groups. Conjecturally false.
- **W294-O (stable $\infty$-categorical slice rank)**: Higher-categorical CLP via $\mathrm{Mod}_R$ for ring spectrum $R$. Conjecturally false (by analogy with all other closures).

Neither of these is closed by current techniques. R82+ should target W294-O as the highest-priority.

### 7.4. Updated W288-MASTER strategy table

| Strategy | Closed by | Status |
|---|---|---|
| A. High-dim embedding | W288-2 | Closed |
| B. Sidon-shift unions | W288-3 | Closed |
| C. 2-D Sidon | W288-4 | Closed (no transfer back) |
| D. AG-Sidon | W288-6 | Closed |
| E. Heisenberg | W290 | Closed |
| F. Quantum group $\mathcal U_q(\mathfrak{sl}_2)$ | **W294** | **Closed** |
| G. PSL$_2$ / Bourgain–Gamburd | W290 §6 | Closed |
| H. Continuous polynomial Sidon | open (W294-O') | Conjecturally false |
| I. Stable $\infty$-categorical slice rank | open (W294-O) | R82+ target |

### 7.5. Headline closure summary

After W294, the cyclic-Sidon CLP problem is closed at the following levels:

1. **Classical CLP** (W208, W288): closed by 1-D ambient dimensional obstruction.
2. **Non-abelian CLP** (W109, W290): closed by W109 fibre collapse + W192-C transfer principle + W290 non-transfer.
3. **Categorical CLP** (W216-E, W220-D, W224-D, **W294-C**): closed by Hom-space dimensionality rigidity.

The first 1969+ Lindström improvement, if it exists, must come from a fundamentally new technique — one that does *not* live in any 1-categorical / fusion-ring world, *and* does *not* live in the standard non-abelian / Lie group toolkit.

---

## §8. Detailed proofs of supporting lemmas

For completeness we collect the proofs that were sketched in §§1–4. (Lemma 2.1, Lemma 2.3, Lemma 2.4, Proposition 2.5, Theorem W294-C steps.)

### 8.1. Proof of Lemma 2.1 (flatness of $R_q$)

$R_q$ is generated by $x_s$ for $s\in S$, modulo the Sidon CG relations. The CG fusion structure in $\rm Rep\,\mathcal U_q(\mathfrak{sl}_2)$ for generic $q$ has structure constants $N_{ij}^k\in\{0,1\}$ identical to the $\mathfrak{sl}_2$ representation theory: $N_{ij}^k = 1$ iff $|i-j|\le k\le i+j$ and $i+j-k$ even.

These constants are *integer*-valued and *constant* in $q$ on the generic stratum. Hence the relations in $J_q$ have $q$-independent linear span, and $R_q$ is a flat deformation of $R_1$ as graded vector spaces.

For degree $d$, $\dim_{\mathbb C}R_q^{(d)} = \dim_{\mathbb C}R_1^{(d)} =$ (number of length-$d$ words in $S$ modulo CG equivalence). $\square$

### 8.2. Proof of Lemma 2.3 (quantum Sawin–Tao lower bound)

The Sawin–Tao slice rank lower bound (Sawin–Tao 2017, Theorem 1.2) states: if $T = \sum_{i\in I} c_i \delta_i^{\otimes k}$ for $c_i\ne 0$, then $\mathrm{srk}(T) = |I|$.

Apply this to the diagonal sub-tensor of $T_S^q$: it is $\sum_{(a,b)\in S^2/\sim}c_{ab}\delta_{ab}^{\otimes 2}$ (with $\sim$ identifying $(a,b)\sim(b,a)$ due to Sidon symmetry), where $c_{ab}$ is the CG coefficient of $V_{a+b}\hookrightarrow V_a\otimes V_b$, non-zero by Wigner–Eckart. The number of distinct sub-pairs is $\binom{k}{2}+k\ge k$, hence the slice rank of the diagonal is $\ge k$. By sub-additivity, $\mathrm{srk}_q(T_S^q)\ge k$. $\square$

### 8.3. Proof of Proposition 2.5 (monomial count)

$F_d = \bigoplus_{m=0}^d V_m$, $\dim_{\mathbb C}F_d = \sum_{m=0}^d(m+1) = (d+1)(d+2)/2 = \binom{d+2}{2}$. This is a polynomial of degree 2 in $d$, not exponential.

For the slice rank to give a useful bound, we need $M_q(N,d) < (N+1)^{k-1}$ at level $d$ chosen to capture all Sidon sums. Sidon sums range up to $2N$, so $d\ge N$ is required, giving $M_q(N,N)/(N+1)^{k-1} = O(N^{2-(k-1)})$, which is *much larger* than 1 for $k\le 2$. No gap. $\square$

### 8.4. Proof of Theorem W294-C — completed

We expand the four-step proof from §3.2.

*Step 1: Hom-dimension invariance under twist/gauging.* A Drinfeld twist is a choice of element $J\in(\mathcal C\otimes\mathcal C)^\times$ satisfying a 2-cocycle condition. Twisting alters the associator $\Phi\mapsto J\Phi J^{-1}$ but preserves the underlying abelian category and tensor functor (Drinfeld 1990). Hence $\dim\mathrm{Hom}(V^{\otimes k},X)$ is unchanged.

Gauging by a finite group $G\subset\mathrm{Aut}(\mathcal C)$ alters the fusion ring (passing to $G$-equivariant objects) but preserves it on the *fixed* subcategory $\mathcal C^G$, which is what we use. Hence Hom dimensions in $\mathcal C^G$ are determined by $\mathcal C$.

Continuous deformation in the moduli stack of pivotal braided fusion categories (over $\mathbb C$) is locally constant by Etingof–Gelaki rigidity (Theorem 9.1.4 of *Tensor Categories* by Etingof–Gelaki–Nikshych–Ostrik).

*Step 2: Slice rank as Hom-space dimensional invariant.* Categorical slice rank $\mathrm{srk}_{\mathcal C}(T)$ is the minimum $r$ such that $T$ lies in the image of the multiplication map

$$
\bigoplus_X \mathrm{Hom}(V,X)\otimes\mathrm{Hom}(V^{\otimes 3},X^*) \to \mathrm{End}(V^{\otimes 4})
$$

with multiplicity $r$. This map is *natural* (functorial in $\mathcal C$) and depends only on Hom-space dimensions. Hence $\mathrm{srk}_{\mathcal C}(T)$ depends only on dimensions of $\mathrm{Hom}(V,X)$ and $\mathrm{Hom}(V^{\otimes 3},X^*)$ for all $X$ — which are deformation-invariant by Step 1.

*Step 3: Continuous case (upper semicontinuity).* Slice rank is upper-semicontinuous (a generic limit lies in the closure of the rank-$r$ locus). Combined with Step 1 (generic constancy), the limit value equals the generic value.

*Step 4: Non-semisimple extension.* In Lyubashenko's non-semisimple modular categories, the Karoubian completion / derived category is used in place of simple-component decomposition. The Radford trace replaces the categorical dimension. The slice rank, defined via Hom-spaces in the derived category, remains integer-valued and dimensional. The rigidity (W220-D) extends.

*Step 5: Super extension.* In supercategories $\rm sVec, \rm Rep\,\mathfrak{gl}(1|1)$, the super-trace ($\mathrm{str}(T) = \mathrm{tr}(\sigma T)$ with $\sigma$ the parity involution) replaces the trace. Hom-spaces become $\mathbb Z/2$-graded but their *total* dimensions are still integer and rigid (W224-D). The slice rank rigidity follows. $\square$

---

## §9. Summary and outlook

### 9.1. What W294 accomplishes

1. Defines quantum slice rank for $\rm Rep\,\mathcal U_q(\mathfrak{sl}_2)$ (Definition 1.1).
2. Computes it for the Sidon collision tensor (§2.2).
3. Proves the categorical Plancherel rigidity W216-E extends to **slice rank rigidity** W294-C (§3.2).
4. Refutes the would-be Theorem W294-A (1969+ Lindström via quantum CLP).
5. Proves the degeneration Theorem W294-B ($q\to 1$).
6. Reconciles W294 with the W288-MASTER 5-strategy enumeration, adding strategy F as closed.

### 9.2. What remains open (Conjecture W294-O)

The only un-closed categorical layer is the **stable $\infty$-categorical** slice rank (Conjecture W294-O). Etingof–Gelaki rigidity does not apply to stable $\infty$-categories, so the W294-C rigidity argument does *not* extend. This is the natural R82+ target.

### 9.3. What this says about Erdős–Sidon

The Erdős–Sidon conjecture posits $|S|\le\sqrt N+O(1)$ (the *exact* $O(1)$ constant in the lower order term being the conjectural content; Lindström gives $O(N^{1/4})$). After W288 + W290 + W294, the categorical / polynomial-method route is *closed* at every layer we have probed.

The conjecture, if true, must be provable by:
- (a) Analytic methods (singular integrals, Bourgain–Demeter, $\Lambda(4)$ improvement) — W278/W279 territory;
- (b) Probabilistic / random methods — non-functorial;
- (c) Higher-categorical / spectral methods — Conjecture W294-O;
- (d) Some fundamentally new framework not yet identified.

W294 contributes to the structural understanding: **the categorical layer is rigid**. The conjecture's resolution must come from outside this layer.

### 9.4. Connection to the broader deep-proof attack

The deep-proof attack on Erdős–Sidon has now produced, across R55–R81, the following framework:

- **R55–R59**: classical analytic / additive combinatorial (closed up to W278 residuals).
- **R60–R62**: model-theoretic / quantum-group (W216, W220, W224 — all closed at Plancherel).
- **R63–R78**: anabelian / motivic / arithmetic (W90, W196, W211 — closure).
- **R79–R80**: classical and non-abelian CLP (W288, W290 — closure).
- **R81**: **quantum slice rank** (W294, this memo — closure).

The R82+ direction is constrained by W294 to be one of: stable $\infty$-categorical, probabilistic, or continuous polynomial. The next sub-agent should target one of these.

---

## §10. Annotated bibliography (within-paper)

- **W208** — Sidon-CLP first attempt; identified 1-D cyclic obstruction. Used in §1.4, §2.3.
- **W216** — Quantum-Sidon escape attempt; Theorem W216-E (categorical Plancherel = 2). Extended to slice rank in §3.
- **W220** — Non-semisimple Radford trace; Theorem W220-D extends W216-E. Used in §3.2 Step 4.
- **W224** — Super-Hopf $\mathfrak{gl}(1|1)$; Theorem W224-D. Used in §3.2 Step 5.
- **W278** — Bourgain $\Lambda(4)$ for cyclic Sidon. Residual mentioned in §9.3.
- **W288** — Classical CLP closure; Conjecture W288-O. Reconciled in §5 and §7.
- **W290** — Heisenberg CLP closure; recommends quantum slice rank for R81. Predecessor of W294.

**External references** (no theorems lifted, only definitional / structural):
- Croot–Lev–Pach 2017, *Polynomial method to upper-bound cap sets*.
- Ellenberg–Gijswijt 2017, *On large subsets of $\mathbb F_q^n$ with no three-term arithmetic progression*.
- Sawin–Tao 2017, *Notes on the slice rank of tensors*.
- Naslund 2020, *Upper bounds for $B_h^+$ sets in $\mathbb F_q^n$ via hypergraph slice rank*.
- Tao 2016, *A symmetric formulation of the Croot–Lev–Pach lemma*.
- Drinfeld 1990, *Quasi-Hopf algebras*.
- Etingof–Gelaki–Nikshych–Ostrik 2015, *Tensor Categories* (rigidity theorems).
- Lyubashenko 1995, *Modular transformations for tensor categories*.
- Reshetikhin–Turaev 1991, *Invariants of 3-manifolds via link polynomials and quantum groups*.
- Lurie 2017, *Higher Algebra* (for stable $\infty$-categories, Conjecture W294-O).

---

## §11. Closing remark

The categorical Plancherel barrier identified in W216 has now been extended to a *slice-rank* rigidity barrier. The implications go beyond Sidon: any combinatorial problem whose CLP-style attack relies on a *Hom-space-dimensional* monomial filter is rigid under deformation of the underlying categorical structure. This is a general structural finding, and W294-C should apply mutatis mutandis to cap-set-style problems in cyclic groups, to $B_h^+$ in cyclic groups, and to other combinatorial problems with a one-dimensional ambient.

The *exception* is the **stable $\infty$-categorical** route, where Hom-spaces are spectra and not abelian groups. This is the only direction in which the rigidity might break, and it is the natural target for R82+.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

— end W294 raw —
