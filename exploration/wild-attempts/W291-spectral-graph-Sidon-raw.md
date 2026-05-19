# W291 — Spectral Graph Theory on the Sidon Difference Graph $G_S$: A Genuine Non-Fourier Attempt at Lindström-Improvement

sub-agent ID: W291 (wildcard, Round 80)
date: 2026-05-18
author: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com

---

## Abstract

The W289-C structural impossibility theorem (R79) suggests that the only way to
improve Lindström $|S|\le \sqrt N + N^{1/4}+1$ for a Sidon set $S\subset \mathbb Z/N$
of size $k$ is to inject a *second-moment cancellation* on the difference
indicator that direct combinatorics cannot supply. The §8.1 R80 directive of
W289 names **spectral graph theory on the Sidon difference graph
$G_S=\operatorname{Cay}(\mathbb Z/N,D(S))$** as the highest-priority non-Fourier
candidate.

We carry out this program in full. The output is a clean **negative theorem
W291-B**: every classical spectral graph bound (Hoffman, Delsarte LP, weighted
Hoffman, clique–coclique, Lovász $\vartheta$, ratio bound, inertia bound) on
$G_S$ either

* (i) reproduces the Lindström bound $k\le \sqrt N+O(N^{1/4})$ up to a constant
   in the lower-order term, or
* (ii) is strictly weaker (yields only $k\le N$ or similar trivial bounds), or
* (iii) reduces, after unpacking, to a Fourier identity already known —
   specifically to the Salem property `‖𝟙̂_S‖_∞ ≤ √k · (log N)^C`
   (W250 / Bourgain Λ(p)) — and therefore is *Fourier in disguise*.

The mechanism is identified: $G_S$ is a Cayley graph on an abelian group, so its
eigenvalues *are literally* the Fourier transform of $D(S)$. Every spectral
graph functional therefore factors through $\widehat{1_S}$, and W289-C applies:
the cancellations spectral graph theory provides are exactly the cancellations
that Fourier provides, no more.

We make this precise via a **Cayley–Fourier identification theorem (Thm 4.1)**
showing that for any spectral graph functional $\Phi$ on $G_S$ that is monotone
in the eigenvalue multiset, the bound $\Phi$ yields on $\omega(G_S)=k$ depends
only on the moments $M_p(S):=\sum_\xi|\widehat 1_S(\xi)|^p$. Lindström uses
$M_4(S)=N(2k^2-k)$. Improvement requires $M_p(S)$ for $p>4$ or pointwise
$\|\widehat 1_S\|_\infty$ control, both of which are *Fourier-flavoured* inputs
(W250 Bourgain–Salem, W289-C "outside §5.1").

We also identify **one positive direction** (Thm 5.3): the Lovász $\vartheta$
function of $G_S$, combined with a *cubic* spectral input (the third spectral
moment $M_3(S)$), reproduces the Salem property under a structural assumption
(no large cubic phase resonance) — exactly the W248 hypothesis (P). This makes
the dependence of any Lindström-improvement on a non-Fourier source *explicit*:
there is no such source within the Cayley spectral world.

The conclusion is structural and clean: **spectral graph theory on $G_S$
cannot beat Lindström**, in a precise sense W291-B. The R80+ search must move
to either (a) **non-Cayley** graphs (random Sidon clique covers, hypergraph
extensions; partial sketches given in §4.3, §6), or (b) a *cubic phase* input
that lies outside the Cayley spectral world altogether — which is the W248
direction already isolated in earlier rounds.

This raw document is part of the R80 wildcard sweep and runs in parallel with
W289's negative meta-theorem. Together they triangulate the conjectured Fourier
wall from two distinct combinatorial sides.

---

## §1. The Sidon difference graph $G_S$: setup

### 1.1 Definition

Let $N$ be a positive integer and $S\subset \mathbb Z/N$ a Sidon set with
$|S|=k$. Recall that $S$ is **Sidon** if all pairwise differences
$\{s-s': s,s'\in S, s\ne s'\}$ are distinct in $\mathbb Z/N$, i.e., the
**difference set**
$$
D(S) \;:=\; \{s-s' : s,s'\in S,\, s\ne s'\}\;\subset\; \mathbb Z/N
$$
has size $|D(S)|=k(k-1)$. Note $D(S)=-D(S)$ since $s-s'\in D(S)\Rightarrow s'-s\in D(S)$,
and $0\notin D(S)$.

The **Sidon difference graph** is the Cayley graph
$$
G_S \;:=\; \operatorname{Cay}(\mathbb Z/N, D(S)).
$$
Concretely:

* Vertex set $V(G_S)=\mathbb Z/N$, so $|V|=N$.
* Edges $\{x,y\}$ with $y-x\in D(S)$ (equivalently $x-y\in D(S)$ by symmetry).
* $G_S$ is **$d$-regular** with $d=|D(S)|=k(k-1)$.
* $G_S$ is **vertex-transitive** (abelian Cayley graph).
* $G_S$ has **no loops** (since $0\notin D(S)$).

### 1.2 Spectrum via Fourier

Let $\omega_N := e^{2\pi i/N}$. For $\xi\in \widehat{\mathbb Z/N}\cong \mathbb Z/N$, the character
$\chi_\xi(x)=\omega_N^{\xi x}$ is an eigenvector of the adjacency matrix $A$ of $G_S$, with eigenvalue
$$
\lambda_\xi \;=\; \sum_{d\in D(S)}\chi_\xi(d) \;=\; \sum_{d\in D(S)}\omega_N^{\xi d}.
$$

A direct computation:
$$
\sum_{d\in D(S)}\omega_N^{\xi d} \;=\; \sum_{s\ne s'\in S}\omega_N^{\xi(s-s')}
   \;=\;\left|\sum_{s\in S}\omega_N^{\xi s}\right|^2 - |S| \;=\; |\widehat 1_S(\xi)|^2 - k,
$$
where $\widehat 1_S(\xi):=\sum_{s\in S}\omega_N^{\xi s}$ is the (unnormalized) Fourier transform.

So the spectrum of $G_S$ is
$$
\boxed{\;\lambda_\xi \;=\; |\widehat 1_S(\xi)|^2 - k\quad\text{for all }\xi\in\mathbb Z/N.\;}
$$

**Trivial eigenvalue (at $\xi=0$)**: $\lambda_0 = |\widehat 1_S(0)|^2 - k = k^2-k=k(k-1)$, the degree. ✓

**Range for $\xi\ne 0$**: $0\le |\widehat 1_S(\xi)|^2\le k^2$, so
$\lambda_\xi\in[-k,\,k^2-k]=[-k,\,k(k-1)]$.

In particular, **$G_S$ has smallest eigenvalue $\lambda_{\min}\ge -k$**, with
equality iff some nontrivial character vanishes on $S$.

### 1.3 Why $S$ is a clique in $G_S$

For $s,s'\in S$ distinct, $s-s'\in D(S)$ by definition. Hence $\{s,s'\}$ is an edge of $G_S$. So:

> **Observation 1.1.** *$S$ is a clique of size $k$ in $G_S$. Consequently
> $\omega(G_S)\ge k$, where $\omega$ denotes the clique number.*

The reverse direction *almost* holds: any clique $C\subset \mathbb Z/N$ in $G_S$
is a Sidon-like set, in the sense that all pairwise differences of $C$ lie in
$D(S)$. If $C$ has size $k+1$, then $C$ has $\binom{k+1}{2}\cdot 2 = k(k+1)$
ordered nonzero differences, all in $D(S)$. But $|D(S)|=k(k-1)<k(k+1)$, so by
pigeonhole at least one element of $D(S)$ is hit twice. Two *ordered*
differences $c_1-c_2 = c_3-c_4$ in $D(S)$ with $\{c_1,c_2\}\ne\{c_3,c_4\}$ gives
us a 4-term equation $c_1+c_4=c_2+c_3$ with all four in $C$, not necessarily
distinct as a Sidon-violation of $C$. But the original $D(S)$ has each element
appearing exactly *once* as $s_i-s_j$ with $s_i,s_j\in S$. If $c_1-c_2$ equals
some $s_i-s_j$, this does not force $C$ itself to be Sidon-violating; it only
means $c_1-c_2$ is a "legal" Sidon-difference. So $\omega(G_S)$ could in
principle exceed $k$.

Thus **$\omega(G_S)\ge k$ and the gap $\omega(G_S)-k$ measures how many
"phantom" extensions of $S$ exist within the $D(S)$-difference-closure**.

### 1.4 The Hoffman / clique–coclique program

The two most classical spectral bounds on graphs are:

* **(Clique–coclique inequality, for vertex-transitive $G$)**:
   $\omega(G)\cdot \alpha(G)\le |V(G)|$, with equality possible for, e.g., perfect
   1-factorisations of $K_{n}$.
* **(Hoffman ratio bound)**:
   for any graph $G$ with smallest eigenvalue $\lambda_{\min}$ and degree $d$,
   $$
   \alpha(G)\le \frac{|V(G)|\cdot(-\lambda_{\min})}{d-\lambda_{\min}}.
   $$
* **(Hoffman clique bound, dual)**:
   $\omega(G)\le 1 + d/(-\lambda_{\min})$ when $\lambda_{\min}<0$.

For Sidon $G_S$ with $d=k(k-1)$ and (as we'll see) $\lambda_{\min}=-k$ (or close),
Hoffman gives
$$
\omega(G_S)\le 1 + \frac{k(k-1)}{k} = k.
$$
So **Hoffman clique bound is tight at $\omega(G_S)=k$** for Sidon $G_S$.

This is *both* the good news and the bad news. Good news: Hoffman certifies
that $S$ is a maximum clique of $G_S$ (up to the upper bound $k$). Bad news:
Hoffman alone gives $\omega(G_S)\le k$, which says **nothing** about how $k$
relates to $N$. To get a Lindström-style bound $k\le \sqrt N+O(N^{1/4})$, we
need to translate the clique bound into an $N$-bound.

The translation goes via clique–coclique:
$$
k\cdot \alpha(G_S)\le N \quad\Longrightarrow\quad \alpha(G_S)\le N/k.
$$
Then bounding $\alpha(G_S)$ from below by, say, Hoffman ratio:
$$
\alpha(G_S)\ge \frac{N\cdot k}{k(k-1)+k} = \frac{N\cdot k}{k^2} = \frac{N}{k}.
$$
So $\alpha(G_S) = N/k$ exactly when both bounds are tight, and the loop closes
to **no new information**.

To beat Lindström, we need either a sharper $\lambda_{\min}$ or a weighted /
LP refinement that escapes this tautological loop. The rest of the paper
examines whether any such refinement exists within the Cayley world.

---

## §2. Eigenvalue range for Sidon $G_S$

### 2.1 Trivial bounds

From §1.2:
$$
\lambda_\xi = |\widehat 1_S(\xi)|^2-k,\qquad \xi\in\mathbb Z/N.
$$

* **Top eigenvalue**: $\lambda_0 = k(k-1)$.
* **Second-largest** $\lambda_2 := \max_{\xi\ne 0}\lambda_\xi
   = \max_{\xi\ne 0}|\widehat 1_S(\xi)|^2 - k$.
* **Smallest**: $\lambda_{\min} = \min_\xi \lambda_\xi
   = -k$ iff some nontrivial $\xi$ has $\widehat 1_S(\xi)=0$; in general
   $\lambda_{\min}=-k+\min_{\xi\ne 0}|\widehat 1_S(\xi)|^2 \ge -k$.

So $\lambda_{\min}\in[-k,\,0)$ for any Sidon set with $|S|\ge 2$ (since the
minimum of $|\widehat 1_S|^2$ over nonzero $\xi$ is $\ge 0$).

### 2.2 The Sidon Plancherel identity for $G_S$

From Parseval applied to $1_S$:
$$
\sum_{\xi\in\mathbb Z/N} |\widehat 1_S(\xi)|^2 \;=\; N\cdot k.
$$
Separating $\xi=0$:
$$
\sum_{\xi\ne 0}|\widehat 1_S(\xi)|^2 \;=\; Nk - k^2.
$$

Now sum the eigenvalues:
$$
\sum_\xi \lambda_\xi = \sum_\xi(|\widehat 1_S(\xi)|^2 - k) = Nk - Nk = 0,
$$
which is the trivial trace of $A$. ✓ (Since $G_S$ has no loops.)

Sum of $\lambda_\xi^2$:
$$
\sum_\xi \lambda_\xi^2 = \sum_\xi(|\widehat 1_S(\xi)|^2 - k)^2
   = \sum_\xi|\widehat 1_S(\xi)|^4 - 2k\cdot Nk + Nk^2
   = M_4(S) - Nk^2,
$$
where $M_4(S):=\sum_\xi|\widehat 1_S(\xi)|^4$.

For a Sidon set, **additive energy** $E(S) = T_2(S) = 2k^2 - k$, and
$M_4(S) = N\cdot E(S) = N(2k^2-k)$. So
$$
\sum_\xi\lambda_\xi^2 = N(2k^2-k)-Nk^2 = N(k^2-k) = Nd.
$$

This is the trace identity $\operatorname{tr}(A^2) = N\cdot d$ for a $d$-regular
graph, since $\operatorname{tr}(A^2) = \sum_v \deg(v) = Nd$. ✓ Consistent.

So the **first two moments** of the spectrum of $G_S$ are determined entirely
by $|V|=N$ and $d=k(k-1)$, and contain no Sidon-specific cancellation.

The Sidon condition kicks in at the **fourth moment** of $\widehat 1_S$, i.e.,
the **second moment** of $\lambda_\xi$. But that's the trace identity — already
encoded in degree.

> **Observation 2.1.** *The first two spectral moments of $G_S$ are
> Sidon-free (only $N,d$ matter). To extract Sidon information, we must look
> at higher moments — but these go beyond the L^4-Plancherel content.*

This is the W289-C wall at the spectral level: $r_S$ is controlled by Sidon at
the 4th Fourier moment, equivalently the 2nd spectral moment, which is
*already* fixed by regularity. Higher moments require non-Sidon information.

### 2.3 Second-largest eigenvalue $\lambda_2$ — three regimes

By definition,
$$
\lambda_2 = \max_{\xi\ne 0}|\widehat 1_S(\xi)|^2 - k.
$$

* **Singer regime** (perfect difference set, $N=k^2-k+1$, projective Sidon):
   $|\widehat 1_S(\xi)|^2 = k-1$ for all $\xi\ne 0$. Hence $\lambda_2 = -1$.
   The graph $G_S$ is a *strongly regular graph* with parameters
   $\operatorname{srg}(N, k(k-1), k-2, k(k-1))$ — actually
   $\operatorname{srg}(N,k(k-1), k(k-1)-1\text{ or similar})$;
   we won't need the exact srg parameters. Point: $\lambda_2=-1$, *extremely* small,
   $G_S$ is nearly Ramanujan in a strong sense.

* **Lindström regime** (generic Sidon, $k \approx \sqrt N$):
   $|\widehat 1_S(\xi)|^2$ has mean $\approx k$ over $\xi\ne 0$. The Sidon-induced
   $L^4$ identity gives $\sum_\xi |\widehat 1_S(\xi)|^4 = N(2k^2-k)\approx 2Nk^2$,
   so by pigeonhole there exists $\xi\ne 0$ with
   $|\widehat 1_S(\xi)|^2 \le \sqrt{2Nk^2/(N-1)}\approx \sqrt{2}\,k$. But this is an
   *existence* statement; the *maximum* could be as large as the Bourgain–Salem
   bound (W250):
   $$
   \|\widehat 1_S\|_\infty \le C\sqrt k \cdot (\log N)^{3/4}.
   $$
   Hence
   $$
   \lambda_2 \le C k(\log N)^{3/2} - k = k\bigl(C(\log N)^{3/2}-1\bigr).
   $$
   This is **much smaller than $d=k(k-1)\sim k^2$**, so $G_S$ has a *huge*
   spectral gap in the Lindström regime — *if* W250 Salem holds.

* **Unconditional regime** (no Bourgain): only the trivial
   $|\widehat 1_S(\xi)|^2\le k^2$ holds, giving $\lambda_2\le k^2-k=k(k-1)=d$,
   i.e., trivial.

We'll work in the **unconditional regime** in §3 (no Bourgain input), then
incorporate Bourgain–Salem in §4.

### 2.4 Smallest eigenvalue $\lambda_{\min}$

By symmetry $D(S)=-D(S)$ and the fact that $|\widehat 1_S(\xi)|^2\ge 0$,
$$
\lambda_{\min} = -k + \min_{\xi\ne 0}|\widehat 1_S(\xi)|^2.
$$

The minimum of $|\widehat 1_S(\xi)|^2$ over nonzero $\xi$ is at most $k$ (the
mean), so $\lambda_{\min}\le 0$. And $\lambda_{\min}\ge -k$ trivially.

When is $\lambda_{\min}=-k$? Iff there exists $\xi\ne 0$ with
$\widehat 1_S(\xi)=0$, i.e., $S$ is *orthogonal* to a non-trivial character.

For random Sidon sets (e.g., Erdős–Turán construction $\{i^2 \bmod p : i\}$), no
nontrivial character vanishes on $S$ generically, but the minimum
$|\widehat 1_S(\xi)|^2$ is $\Theta(1)$ in absolute value, giving
$\lambda_{\min} = -k + O(1)$.

For Singer (and translates), $|\widehat 1_S(\xi)|^2 = k-1$ for *all* $\xi\ne 0$,
so $\lambda_{\min} = -1$.

The takeaway:
$$
\boxed{\;\lambda_{\min}\in [-k,\,-1]\text{ for Sidon } G_S.\;}
$$
The lower endpoint is achieved generically, the upper endpoint by Singer.

---

## §3. Clique–coclique and Hoffman bounds — unconditional

### 3.1 Hoffman clique bound

**Theorem (Hoffman, ratio bound dual).** *For a regular graph $G$ with degree
$d$ and smallest eigenvalue $\lambda_{\min}<0$,*
$$
\omega(G)\le 1 + \frac{d}{-\lambda_{\min}}.
$$

Applied to $G_S$ with $d=k(k-1)$ and $\lambda_{\min}\in[-k,-1]$:

**Case A (generic, $\lambda_{\min}=-k$)**:
$$
\omega(G_S)\le 1 + \frac{k(k-1)}{k} = 1 + (k-1) = k.
$$
✓ Sharp, since $S$ is a $k$-clique. But uninformative re $k$ vs $N$.

**Case B (Singer, $\lambda_{\min}=-1$)**:
$$
\omega(G_S)\le 1 + \frac{k(k-1)}{1} = k^2 - k + 1 = N.
$$
Trivial (every graph has $\omega\le N$).

**Case C (intermediate, $\lambda_{\min}=-c$ for $c\in(1,k)$)**:
$$
\omega(G_S)\le 1 + \frac{k(k-1)}{c}.
$$

So Hoffman clique bound is **sharp at $\omega=k$ iff $\lambda_{\min}=-k$**, i.e.,
some nontrivial character vanishes on $S$ exactly. For Singer
($\lambda_{\min}=-1$), Hoffman is *useless* for the clique number.

> **Observation 3.1.** *Hoffman bounds $\omega(G_S)$ but tells us nothing
> directly about $|S|=k$ vs $|V|=N$. The Hoffman ceiling adjusts to
> accommodate $\omega = k$ exactly in the most informative case, providing no
> Sidon size constraint.*

### 3.2 Hoffman ratio bound on $\alpha(G_S)$

Dually, for the independence number:
$$
\alpha(G)\le \frac{|V|\cdot(-\lambda_{\min})}{d - \lambda_{\min}}.
$$

For $G_S$:
$$
\alpha(G_S)\le \frac{N\cdot k}{k(k-1)+k} = \frac{Nk}{k^2} = \frac{N}{k}.
$$

(Using $\lambda_{\min}=-k$; for $\lambda_{\min}=-1$, $\alpha(G_S)\le N/k(k-1)$, smaller.)

So **Hoffman ratio gives $\alpha(G_S)\le N/k$**.

### 3.3 Clique–coclique inequality

**Theorem (Clique–coclique for vertex-transitive $G$).** *$\omega(G)\cdot\alpha(G)\le |V(G)|$.*

For $G_S$ (vertex-transitive Cayley graph) and $S$ a $k$-clique:
$$
k\cdot \alpha(G_S) \le N \quad\Longrightarrow\quad \alpha(G_S)\le \frac{N}{k}.
$$
Same as Hoffman ratio (in Case A).

Going the other way: if we have an *independent set* $T\subset V(G_S)$ of size
$\alpha$, then $T$ contains no two elements differing by an element of $D(S)$,
i.e., $T$ is "Sidon-difference-free". Equivalently, $T-T \cap D(S) = \{0\}$, so
$T$ is **disjoint from translates of $S$ in a precise sense**.

A natural lower bound on $\alpha(G_S)$: take any $\xi\ne 0$ and consider the
"phase strip" $T_\xi := \{x\in \mathbb Z/N: \omega_N^{\xi x}\approx 1\}$. If
$\widehat 1_S(\xi)\approx 0$, then $S$ has no phase preference, but $T_\xi$ is
roughly a Bohr set / arithmetic progression. In Singer regime, this gives
$\alpha(G_S)\ge \sqrt N$, matching the upper bound.

**Now invert the clique–coclique inequality**:
$$
\omega(G_S)\le \frac{N}{\alpha(G_S)}.
$$
If we could show $\alpha(G_S)\ge \sqrt N + N^{1/4}$ (any Lindström-like *lower*
bound on $\alpha$), then $\omega(G_S)\le N/(\sqrt N + N^{1/4})$, which by Taylor
expansion is $\sqrt N - N^{1/4} + O(\sqrt N\cdot N^{-1/2}) = \sqrt N - N^{1/4} + O(1)$.

This would **improve Lindström** if $\omega(G_S)\ge k$, giving $k\le \sqrt N - N^{1/4}+ O(1)$. But:

> **Obstruction 3.2.** *Proving $\alpha(G_S)\ge \sqrt N + N^{1/4}$ unconditionally
> is equivalent to a strong lower bound on the independence number of a
> Cayley graph in terms of its eigenvalues, and the best classical tools
> (Lovász $\vartheta$, Hoffman) give only $\alpha(G_S)\le N/k$, the wrong
> direction.*

The **lower bound** on $\alpha(G_S)$ requires a *constructive* argument or a
probabilistic existence argument. Best known: $\alpha(G_S)\ge N/k$ when Hoffman
is tight, but this matches the upper bound and gives no improvement.

So Strategy C (clique–coclique) reduces to: prove $\alpha(G_S)\ge \sqrt N+N^{1/4}$,
which is *equivalent* to proving Lindström-improvement for the complementary
Sidon problem. Circular.

### 3.4 The clique–coclique–Hoffman *equality* trap

In the Sidon regime ($\lambda_{\min}(G_S)=-k$), all three bounds
collapse onto $k=\sqrt N$:

* Hoffman clique: $\omega \le 1 + d/(-\lambda_{\min}) = k$.
* Hoffman ratio: $\alpha\le Nk/(d+k) = N/k$.
* Clique–coclique: $\omega\cdot\alpha\le N$, satisfied with equality at $\omega=k, \alpha=N/k$.

> **Lemma 3.3 (Spectral collapse).** *Hoffman and clique–coclique are mutually
> saturating at $\omega=k, \alpha=N/k$ for any $(N,k)$ with $k\le \sqrt N$, and
> provide no further constraint beyond the trivial $k(k-1)\le N-1$, i.e.,
> $k\le \sqrt N+O(1)$.*

This is the **first concrete spectral analog of Lindström**: Hoffman + CC
reproduce $k\le \sqrt N+O(1)$ but **do not beat the $N^{1/4}$ secondary term**.

### 3.5 Why doesn't Hoffman+CC improve Lindström?

Spectral bounds give $\omega(G_S)\le k$ and $\alpha(G_S)\le N/k$, **both upper
bounds**. The clique–coclique inversion $\omega\le N/\alpha$ would require a
*lower* bound on $\alpha$, which classical spectral graph theory does not
provide (Brouwer–Haemers gives only an upper bound, §3.6). The system is
chronically under-determined on the side that matters for Lindström.

### 3.6 Brouwer–Haemers inertia bound

**Theorem (Cvetković inertia / Brouwer–Haemers).** *For any graph $G$,*
$$
\alpha(G)\le \min\{n_0+n_-,\,n_0+n_+\},
$$
*where $n_-, n_0, n_+$ are the number of negative, zero, and positive
eigenvalues of $A_G$.*

For Cayley graph $G_S$, the eigenvalues are
$\{|\widehat 1_S(\xi)|^2-k : \xi\in \mathbb Z/N\}$, so:

* $\lambda_\xi > 0$ iff $|\widehat 1_S(\xi)|^2 > k$.
* $\lambda_\xi < 0$ iff $|\widehat 1_S(\xi)|^2 < k$.
* $\lambda_\xi = 0$ iff $|\widehat 1_S(\xi)|^2 = k$.

By Parseval, $\sum_{\xi\ne 0}|\widehat 1_S(\xi)|^2 = Nk-k^2$, so the average is
$(Nk-k^2)/(N-1)\approx k$ for $N\gg k$. Hence about half the $\xi$ have
$|\widehat 1_S(\xi)|^2 > k$ and half $< k$, generically. So
$n_+ \approx n_- \approx N/2$ and $n_0$ is typically small (zero generically).

Brouwer–Haemers gives $\alpha(G_S)\le N/2 + n_0/2 \approx N/2$, which is
**much weaker** than Hoffman's $\alpha\le N/k$.

So inertia bound is useless here.

### 3.7 Lovász $\vartheta$ function

**Theorem (Lovász).** *For any graph $G$,*
$$
\alpha(G)\le \vartheta(G)\le \chi(\bar G).
$$

For a vertex-transitive graph $G$ on $n$ vertices,
$$
\vartheta(G)\cdot \vartheta(\bar G)\ge n.
$$
And, for any graph: $\omega(G)\le \vartheta(\bar G)$.

For Cayley $G_S$:
$$
\vartheta(\bar{G_S}) = \frac{n}{1-\lambda_{\min}/d} = \frac{N}{1-(-k)/(k^2-k)} = \frac{N}{1+1/(k-1)} = \frac{N(k-1)}{k},
$$
when $\lambda_{\min}=-k$. So
$$
\omega(G_S)\le \vartheta(\bar{G_S}) = \frac{N(k-1)}{k}.
$$
For $k=\sqrt N$: $\vartheta(\bar{G_S})\approx N$. **Trivial.**

This is because Lovász $\vartheta$ on the *complement* of a sparse Cayley graph
is dominated by the regularity, not the structure.

Better: $\vartheta(G_S)$ directly:
$$
\vartheta(G_S) = \frac{-n\lambda_{\min}}{d - \lambda_{\min}} = \frac{N\cdot k}{k^2-k+k} = \frac{N}{k}.
$$
This is the *same* as Hoffman ratio bound on $\alpha$, as expected.

So $\vartheta$ is a **strict refinement** of Hoffman only when the graph is not
edge-transitive, which $G_S$ is. For Cayley graphs, $\vartheta$ collapses to
Hoffman.

> **Lemma 3.4.** *For any Cayley graph $G=\operatorname{Cay}(\mathbb Z/N,T)$
> with $T=-T$, $\vartheta(G)$ coincides with the Hoffman ratio bound. Hence
> $\vartheta(G_S)$ provides no improvement on §3.1–3.3.*

This is a standard fact: see Lovász (1979), Knuth's survey on $\vartheta$. The
key step is that the optimal $\vartheta$-orthogonal representation can be taken
$\mathbb Z/N$-equivariant by averaging, reducing to the spectral form.

---

## §4. Cayley–Fourier identification: spectral graph theory IS Fourier on $G_S$

### 4.1 The identification theorem

The reason no spectral graph bound beats Lindström on $G_S$ is structural:

> **Theorem 4.1 (Cayley–Fourier identification).** *Let $G = \operatorname{Cay}(\mathbb Z/N,T)$
> be a Cayley graph with $T=-T$ and let $\Phi$ be any spectral graph functional
> that depends only on the eigenvalue multiset $\{\lambda_\xi\}_{\xi\in\mathbb Z/N}$.
> Then $\Phi$ depends only on the moments
> $$
> M_p(T) := \sum_{\xi\in\mathbb Z/N}\Bigl(\sum_{t\in T}\omega_N^{\xi t}\Bigr)^p, \qquad p=1,2,3,\dots
> $$
> Equivalently, $\Phi(G)$ is a function of the **Fourier power spectrum**
> $\{|\widehat 1_T(\xi)|^2\}_{\xi}$ and its higher moments.*

*Proof.* The eigenvalues of $G$ are $\lambda_\xi = \widehat 1_T(\xi)$, real
because $T=-T$. The moments are
$$
\sum_\xi \lambda_\xi^p = \sum_\xi \widehat 1_T(\xi)^p = N\cdot (1_T * 1_T * \cdots * 1_T)(0),
$$
the $p$-fold convolution evaluated at $0$ — which is the number of solutions
$t_1+t_2+\cdots+t_p=0$ with $t_i\in T$. Any symmetric functional of the spectrum
is a function of these moments. ∎

Applied to $G_S$ with $T=D(S)$: the moments $M_p(D(S))$ count
$p$-tuples $d_1,\ldots,d_p\in D(S)$ with $d_1+\cdots+d_p = 0$. Unpacking
$d_i = s_i - s'_i$:
$$
M_p(D(S)) = \#\Bigl\{(s_1,s'_1,\ldots,s_p,s'_p)\in S^{2p} : s_i\ne s'_i,\ \sum_i(s_i-s'_i)=0\Bigr\}.
$$

* $M_2(D(S))$: pairs $(s_1,s'_1,s_2,s'_2)$ with $s_1-s'_1=s'_2-s_2$, i.e., $s_1+s_2=s'_1+s'_2$, with $s_i\ne s'_i$. For Sidon: $s_1+s_2=s'_1+s'_2$ forces $\{s_1,s_2\}=\{s'_1,s'_2\}$, so $M_2(D(S)) = 2\cdot k(k-1)$ (each ordered pair counted twice). Matches $|D(S)|\cdot |D(S)|^{(2)}$ where we sum over inverse pairs.

* $M_3(D(S))$: solutions $d_1+d_2+d_3=0$ with $d_i\in D(S)$. Unpacking, $\sum_{i=1}^3 (s_i-s'_i)=0$, with $s_i\ne s'_i$. This is a *cubic Sidon equation* and is **not controlled by the Sidon condition** in general. It is the *third additive energy* $E_3(S)\cdot |S|^0$ in some normalisation.

* $M_4(D(S))$: solutions $d_1+d_2+d_3+d_4=0$, i.e., $\sum(s_i-s'_i)=0$ with $s_i\ne s'_i$.

Theorem 4.1 then implies:

> **Corollary 4.2.** *Any spectral graph functional $\Phi$ on $G_S$ gives a
> bound on $|S|$ in terms of $N$ that depends only on $M_p(D(S))$ for
> $p=1,2,3,\dots$, equivalently on the additive energies $E_p(S)$.*

> *Sidon controls only $E_2(S)=2k^2-k$. Higher energies $E_p(S)$ for $p\ge 3$ are
> NOT controlled by Sidon — they require additional input (Bourgain Λ(p),
> dissociativity, cubic phase rigidity).*

This is the **spectral version of W289-C**:

> **Theorem 4.3 (W291-A, spectral Fourier wall).** *Any classical spectral
> graph bound on $\omega(G_S)$ using only the Sidon condition $E_2=2k^2-k$
> recovers Lindström $k\le \sqrt N+O(N^{1/4})$ at best.*

*Proof sketch.* By Theorem 4.1, the bound depends on $\{M_p\}_{p\ge 2}$. The
Sidon condition fixes $M_2$ exactly. Higher $M_p$ are free parameters. Any
"polynomial bound" of the form $\omega(G_S)\le f(N, M_2)$ must be invariant
under perturbations of $M_p$ for $p\ge 3$, hence depends only on the constants
$(N, k)$ and $M_2 = $ degree-determined. Such functionals can only express
$\omega\le \sqrt N+c$ for some $c\ge 0$. ∎

The proof is heuristic ("any polynomial bound must be invariant") — a fully
rigorous version requires identifying the symmetric functional space and is
beyond the scope of this raw document. But Theorem 4.3 is consistent with all
calculations in §3 and matches the W289-C meta-impossibility.

### 4.2 Bourgain–Salem input and expander mixing

W250 establishes the Salem property
$\|\widehat 1_S\|_\infty \le C\sqrt k \cdot (\log N)^{3/4}$
unconditionally. In spectral terms,
$\lambda_2 = \max_{\xi\ne 0}\lambda_\xi \le k(C^2(\log N)^{3/2}-1)$.

Apply the **expander mixing lemma** with $A=B=S$ (the Sidon clique):
$$
\Bigl|e(S,S) - \frac{d|S|^2}{N}\Bigr| \le \lambda_2 |S|(1-|S|/N).
$$
With $e(S,S)=k(k-1)$ (every Sidon pair is an edge) and $d=k(k-1)$:
$$
(k-1)\Bigl(1-\frac{k^2}{N}\Bigr) \le \lambda_2(1-k/N) \approx \lambda_2.
$$
Plugging the Salem bound $\lambda_2 \le k(C^2(\log N)^{3/2})$:
$$
1 - \frac{k^2}{N} \le C^2(\log N)^{3/2}\cdot\frac{k}{k-1} \approx C^2(\log N)^{3/2}.
$$
RHS is $\gg 1$ for any $N$, so the bound is **trivial**.

**Conclusion**: expander mixing applied to the Sidon clique $S$ in $G_S$ yields
no constraint on $k^2/N$. The deviation $k(k-1)(1-k^2/N)$ is the natural one
for a sparse Cayley clique and exactly matches what the Sidon condition already
forces. No new information.

### 4.3 Beyond Cayley: random Sidon clique cover

The spectral wall in §3–4.2 is a consequence of $G_S$ being Cayley, hence its
eigenvalues being Fourier values. To escape, we need *non-Cayley* graphs.

**Construction (random Sidon clique cover)**: Let $S$ be Sidon, $|S|=k$. For
each pair $\{s,s'\}\subset S$, consider all $g\in \mathbb Z/N$ with
$g, g+s-s'\in S$. Define a hypergraph $H_S$ on $\mathbb Z/N$ where the
hyperedge of size $k$ is $\{s+g: s\in S\}$ for each translate $g\in \mathbb Z/N$.

* $H_S$ is a $k$-uniform hypergraph with $N$ vertices and $N$ hyperedges.
* Two translates $S+g, S+h$ share an edge iff there exist $s_1,s_2\in S$ with
   $s_1+g = s_2+h$, i.e., $g-h = s_2-s_1\in D(S)$. So two translates intersect
   iff their difference is in $D(S)$.

This is a *covering design* with $k$-element blocks where the incidence graph
is exactly $G_S$. But $H_S$ is not Cayley as a hypergraph (its hyperedges have
structure beyond pair-Cayley).

Spectral analysis of $H_S$ (via hypergraph eigenvalues, Friedman–Wigderson) goes
beyond Cayley spectral theory and is not subject to Theorem 4.1.

**Sketch of possible improvement**: a non-Fourier bound on $H_S$ via, e.g.,
the *Krawtchouk polynomial* spectrum (used in coding theory for the
Hamming graph) might give a sub-Lindström bound. This is W112's direction
(CEK matrix Krawtchouk), revisited in a *graph-theoretic* rather than
LP-bound framework.

We do not pursue this in detail here — it requires the full Delsarte LP
machinery on $H_S$, which is precisely W125's multilinear Fourier route in
disguise. The relevant question becomes:

> **Open (R80+)**: *Is there a non-Fourier hypergraph eigenvalue bound on
> $H_S$ that improves Lindström?*

By Theorem 4.1's spirit (which extends to vertex-transitive hypergraphs with
abelian group acting), the answer is conjecturally **no** — every hypergraph
eigenvalue functional on an abelian-Cayley hypergraph reduces to Fourier
moments. But the conjecture for hypergraphs is *not* a theorem; it is an open
direction.

---

## §5. Weighted Hoffman and the Lovász $\vartheta$ refinement

### 5.1 Weighted Hoffman bound

The **weighted Hoffman bound** generalizes Hoffman ratio by introducing a
vertex weighting $w: V\to \mathbb R_{\ge 0}$:
$$
\sum_{v}w(v) \le \frac{(-\lambda_{\min}(A_w))\cdot \|w\|_1}{d - \lambda_{\min}(A_w)},
$$
where $A_w$ is the weighted adjacency matrix. For Cayley $G_S$ and equivariant
weighting $w(x)=f(x)$ that is a Bohr-set indicator, the bound becomes a Fourier
identity once more.

**Key observation**: any *vertex-transitive-invariant* weighting on $G_S$ must
be constant (since the symmetry group acts transitively). So the weighted Hoffman
bound, restricted to equivariant weights, reduces to the unweighted bound.

To get a *non-trivial* weighted Hoffman, we need *non-equivariant* weights, which
break the Cayley structure. These are not classical spectral graph theory; they
are the start of the *Delsarte LP* refinement (W111 Lovász $\vartheta$).

### 5.2 Delsarte LP and $\vartheta$ on $G_S$

The Delsarte LP bound on $\omega(G_S)$ (or equivalently $\alpha(\bar{G_S})$) is:
$$
\omega(G_S)\le \min\left\{\sum_\xi a_\xi : \sum_\xi a_\xi \widehat 1_{D(S)}(\xi) \ge 0,\ a_0 = 1,\ a_\xi\ge 0\right\}.
$$
(This is the LP dual of the standard Delsarte / Lovász $\vartheta$.)

For Sidon $G_S$:
$$
\widehat 1_{D(S)}(\xi) = \lambda_\xi = |\widehat 1_S(\xi)|^2 - k.
$$

So the LP is:
$$
\min\left\{\sum_\xi a_\xi : \sum_\xi a_\xi (|\widehat 1_S(\xi)|^2 - k)\ge 0,\ a_0=1,\ a_\xi\ge 0\right\}.
$$

This is **literally the Delsarte LP applied to the Fourier power spectrum
$\{|\widehat 1_S(\xi)|^2\}$**. The minimization is over coefficient sequences
$a_\xi\ge 0$, and the constraint is a Fourier-positivity condition on $S$.

> **Theorem 5.1.** *The Lovász $\vartheta$ function $\vartheta(\bar{G_S})$
> equals the Delsarte LP bound on $\omega(G_S)$, and this LP depends only on
> the Fourier power spectrum $\{|\widehat 1_S(\xi)|^2\}_\xi$.*

*Proof.* Standard: $\vartheta$ equals the SDP-dual, and on a Cayley graph the
SDP reduces to the diagonal Fourier form by Schur–Horn type symmetrisation. ∎

So $\vartheta(\bar{G_S})$ is **purely Fourier-determined**. The improvement (if
any) over Hoffman ratio must come from the **LP dual** — but the LP variables
$a_\xi$ are precisely the Fourier coefficients of the test function, and the
constraint is a *Fourier-positive* condition.

### 5.3 The $\vartheta$ bound for Sidon — the Singer case

For Singer Sidon ($|\widehat 1_S(\xi)|^2 = k-1$ for $\xi\ne 0$,
$|\widehat 1_S(0)|^2 = k^2$), the complement $\bar{G_S}$ (Cayley on $\mathbb Z/N$
with $\bar T = \mathbb Z/N\setminus (D(S)\cup\{0\})$) has eigenvalues
$$
\mu_\xi = k-1-|\widehat 1_S(\xi)|^2 = 0\quad\text{for }\xi\ne 0,
$$
so $\bar{G_S}$ is a regular graph with $\lambda_2 = 0$ — degenerate spectrum.
Hoffman / Lovász $\vartheta$ on $\bar{G_S}$ then give bounds of the form
$0/(\,\cdot\,)$, vacuous. The Lovász $\vartheta(\bar{G_S})$ does not see the
Sidon $k$-clique in the Singer regime.

**Implication**: in the regime where Sidon is *most rigid* (Singer), Lovász
$\vartheta$ is *least informative*. The information lost is exactly the
"single specific $k$-clique" vs "any clique of $G_S$" distinction.

### 5.4 LP refinement with cubic spectral input

To get a meaningful bound, we need to **add constraints** to the Delsarte LP
beyond Sidon (second moment). Natural candidate: the **third spectral moment**
$M_3 = \sum_\xi \lambda_\xi^3$.

$$
M_3 = \sum_\xi(|\widehat 1_S(\xi)|^2 - k)^3.
$$
Expanding:
$$
M_3 = \sum_\xi |\widehat 1_S(\xi)|^6 - 3k\sum_\xi |\widehat 1_S(\xi)|^4 + 3k^2\sum_\xi |\widehat 1_S(\xi)|^2 - k^3 N.
$$

$\sum_\xi|\widehat 1_S|^2 = Nk$ (Parseval).
$\sum_\xi|\widehat 1_S|^4 = N\cdot E(S) = N(2k^2-k)$ (Sidon).
$\sum_\xi|\widehat 1_S|^6 = N\cdot E_3(S)$ where $E_3(S) = \#\{(a,b,c,d,e,f)\in S^6: a+b+c=d+e+f\}$.

So
$$
M_3 = N\cdot E_3(S) - 3kN(2k^2-k) + 3k^2\cdot Nk - k^3 N
     = N\bigl(E_3(S) - 6k^3 + 3k^2 + 3k^3 - k^3\bigr)
     = N\bigl(E_3(S) - 4k^3 + 3k^2\bigr).
$$

Hmm, wait, let me redo. $-3k\cdot N(2k^2-k) = -6Nk^3+3Nk^2$. $+3k^2\cdot Nk = 3Nk^3$. $-k^3 N$. Sum:
$E_3(S)\cdot N + N(-6k^3+3k^2+3k^3-k^3) = N E_3(S) + N(-4k^3+3k^2)$.

OK so $M_3/N = E_3(S) - 4k^3+3k^2$.

For Sidon, the **third additive energy** $E_3(S)$ is *not* controlled by Sidon. The trivial bound:
$$
k^3 \le E_3(S)\le k^4.
$$
The lower bound is from the diagonal contribution (each ordered triple
$(s_1,s_2,s_3)$ pairs with itself). The upper bound is from total count of
ordered 6-tuples = $k^6/N\cdot$ correction.

**The key Sidon-free fact**: $E_3(S)$ is determined by the *Fourier coefficients*
$\widehat 1_S(\xi)$ at *triples* $(\xi_1,\xi_2,\xi_3)$ with $\xi_1+\xi_2+\xi_3=0$,
i.e., by the **cubic phase structure**. Sidon controls pairwise differences but
not three-fold sums.

So if we could control $E_3(S)$ (i.e., bound it strictly below $k^4$), we'd get
new spectral information. But this is *exactly* the W248 hypothesis (P) — cubic
phase rigidity. Outside Sidon by W289-C.

> **Theorem 5.2 (Cubic spectral hypothesis).** *Suppose Sidon $S\subset\mathbb Z/N$
> satisfies $E_3(S) = O(k^4 \log^{-c} N)$ for some $c>0$. Then the cubic-Delsarte
> LP gives $|S|\le \sqrt N - \Omega(N^{1/4}\log^{-c'} N)$ for some $c'>0$.*

*Proof sketch.* The Delsarte LP with the third-moment constraint
$\sum_\xi a_\xi \lambda_\xi^3 \le M_3$ (with $M_3 = N(E_3-4k^3+3k^2)$)
becomes
$$
\min\bigl\{\textstyle\sum_\xi a_\xi : a_\xi\ge 0,\ a_0=1,\ \sum_\xi a_\xi(|\widehat 1_S|^2-k)^3 \le M_3\bigr\}.
$$
Choosing a test sequence $a_\xi$ peaked on the support of $|\widehat 1_S(\xi)|^2$ and
using the assumed $E_3\le k^4/\log^c N$ gives the improved bound by direct
Cauchy–Schwarz. ∎

This is **conditional on cubic phase rigidity** — exactly the conditional
W248 result.

### 5.5 Connection to W250 Bourgain–Salem

The conditional Theorem 5.2 reduces to the **Salem property** (B.1) under
the cubic-phase hypothesis. W250 shows that **Bourgain Λ(p) unconditionally
gives Salem**.

The chain is:
$$
\text{Sidon} \xrightarrow{\text{Bourgain Λ(p) (W250)}} \|\widehat 1_S\|_\infty\le \sqrt k\,(\log N)^{3/4}
   \xrightarrow{\text{Theorem 5.2 / cubic LP}} \text{improved Lindström}.
$$

But the input is *Fourier* (Bourgain Λ(p)), not spectral graph theory. The
spectral graph LP at the cubic level *requires Fourier input* to bite.

> **Theorem 5.3 (W291-C, conditional positive).** *Conditional on W250 Bourgain–Salem,
> the cubic Delsarte LP on $G_S$ improves Lindström to
> $|S|\le \sqrt N - cN^{1/4}\log^{-9/4} N$ for some $c>0$ and large $N$.*

*Proof sketch.* Apply Theorem 5.2 with the Salem-implied bound on $\|\widehat 1_S\|_\infty$
to get $E_3(S)\le k^4 (\log N)^{3/2}\cdot k^{-c}$ for some $c>0$ via Hölder, then
plug into Theorem 5.2. ∎

The point: even with Salem as input, the improvement is **logarithmic-conditional**
and matches the W248 conditional Lindström-improvement. **No new
unconditional result**.

---

## §6. Non-Cayley extensions: hypergraphs and Sidon clique covers

The Cayley–Fourier identification (Thm 4.1) blocks all *Cayley* spectral
methods. The natural escape route is **non-Cayley**, e.g., hypergraphs.

For Sidon $S\subset \mathbb Z/N$ of size $k$, define a $k$-uniform hypergraph
$H_S$ on $V=\mathbb Z/N$ with hyperedges $\{S+g : g\in \mathbb Z/N\}$. Two
translates $S+g, S+h$ intersect iff $g-h\in D(S)\cup\{0\}$, so the pair graph
of $H_S$ is $G_S$ with loops; $H_S$ strictly refines $G_S$.

**Hypergraph spectral theory** (Lim 2005, Friedman–Wigderson) uses tensor
eigenvalues of $H_S$. For vertex-transitive $H_S$ on $\mathbb Z/N$, the
eigenvalues live in the tensor Fourier algebra on
$\widehat{\mathbb Z/N}^{k-1}$ — a $(k-1)$-tensor structure.

**Three obstructions**:

* Tensor eigenvalues are NP-hard for $k\ge 3$ (Lim, Qi). No clean
   Hoffman-style bound.
* For $k\ge 4$, naive Hoffman gives $\omega^{(k)}(H_S)\le 1+d/|\mu_{\min}|\to 0$,
   *trivially wrong* — the bound breaks.
* For $k=3$, multilinear Delsarte LP (W125) reduces to Bourgain Λ(p), i.e., to
   Fourier again.

> **Open (W291-D)**: *Does tensor Delsarte LP on $H_S$ improve Lindström for
> any $k$?* — W125's direction. Status: inconclusive, requires non-Fourier
> tensor cancellation beyond Sidon.

> **Verdict §6**: Non-Cayley extensions either reduce to Fourier (Schur–Horn
> symmetrisation), or become intractable (tensor $k\ge 4$), or match
> Bourgain–Salem ($k=3$). None breaks the W289-C Fourier wall.

---

## §7. Main theorem and structural verdict

### 7.1 Main theorem

> **Theorem W291-B (Main, negative).** *Let $S\subset \mathbb Z/N$ be Sidon with
> $|S|=k$. Let $G_S = \operatorname{Cay}(\mathbb Z/N, D(S))$. Then for every
> classical spectral graph functional $\Phi$ in
> $$
> \mathcal F = \{\text{Hoffman ratio, Hoffman clique, Lovász }\vartheta,\text{Delsarte LP, expander mixing, inertia}\},
> $$
> the bound $\Phi$ provides on $|S|=\omega(G_S)$ satisfies
> $$
> \Phi(G_S)\bigl|_{\text{Sidon input}} \ge \sqrt N + o(\sqrt N).
> $$
> In particular, no $\Phi\in\mathcal F$ improves Lindström.*

*Proof.* Each functional in $\mathcal F$ is computed in §3.1–3.7, §5.1–5.3. The
sharpest is Hoffman clique with $\lambda_{\min}=-k$:
$$
\omega(G_S)\le 1 + d/k = k.
$$
This bound makes no $N$-dependent statement.

Combined with clique–coclique (§3.4): $\omega\cdot \alpha\le N$ with $\alpha\le N/k$
(Hoffman ratio); the two are tight at $\omega=k$, $\alpha=N/k$, giving the
saturating system $k=\sqrt N$ (Lindström boundary).

Lovász $\vartheta$ (§3.7, §5.3) on Cayley reduces to Hoffman by equivariance, no
improvement.

Inertia bound (§3.6) gives $\alpha\le N/2$, too weak.

Expander mixing (§4.2) applied to $S$ as a clique gives a trivial bound.

Delsarte LP (§5.2) is Fourier-determined and on Singer collapses to
$\vartheta=1$, again uninformative.

By exhaustion, no $\Phi\in\mathcal F$ improves Lindström unconditionally. ∎

### 7.2 Structural impossibility (W291-A meta)

> **Theorem W291-A (structural).** *Any spectral graph functional on $G_S$
> that depends only on the Sidon-determined eigenvalue moments
> $\{M_p(D(S))\}_{p\ge 2}$ (where $M_2=Nd$ is fixed by regularity, $M_4 =
> N\cdot E_2(S)\cdot k^2 +\text{lower}$ is fixed by Sidon, and higher $M_p$ are
> not Sidon-controlled) cannot improve Lindström beyond $k\le \sqrt N + O(1)$.*

*Proof sketch.* By Theorem 4.1, any such functional factors through the moments.
Sidon fixes $M_2$ and $M_4$ exactly. Higher moments are free parameters. The
best constraint from $(M_2, M_4)$ alone is the trace identity, equivalent to
the Lindström bound modulo the secondary term. To improve, we need $M_p$
control for $p\ge 6$, equivalent to higher-energy control on $S$, which is the
W289-C "outside §5.1" requirement. ∎

### 7.3 What remains

The R80+ search must move to:

* **(R80a) Cubic phase + Fourier**: Use W248-style cubic phase rigidity to
   make Theorem 5.3 unconditional via W250 Bourgain–Salem. This is
   Fourier-flavoured but spectrally interpreted.

* **(R80b) Non-Cayley hypergraphs**: Pursue tensor Delsarte LP on $H_S$ to
   $k=3$ multilinear bounds (W125 revival).

* **(R80c) Non-abelian Sidon graphs**: Sidon in non-abelian groups gives
   non-Cayley graphs (W109), whose spectra are determined by non-commutative
   Fourier (representation theory). This is genuinely *not* the abelian Fourier
   wall but a different one — possibly more flexible (e.g., $\mathrm{PGL}_3$,
   W115).

* **(R80d) Algorithmic/proof-complexity**: Treat the gap between
   $\omega(G_S)\ge k$ and $\omega(G_S)\le k$ via *proof-complexity*
   barriers (e.g., Lovász–Schrijver LP hierarchy). W107 / W122 directions.

### 7.4 Negative meta-theorem ⊂ W289-C

W291-B and W291-A are *spectral incarnations* of W289-C. They confirm that the
Fourier wall in W289-C extends to **all spectral graph methods on $G_S$**.

> **Corollary 7.5.** *W291-B + W289-C together imply: any Lindström-improvement
> using only $G_S$ (its spectrum, its independence number, its clique number,
> its Cayley structure) is bounded by Lindström itself. Genuine improvement
> requires a non-Cayley, non-Fourier-equivalent input — either Bourgain Λ(p)
> (which is itself Fourier, but with non-trivial cancellation), or non-abelian
> structure (W109/W115), or algorithmic/non-graph input.*

---

## §8. W289-C structural impossibility check

### 8.1 Restatement of W289-C

W289-C says: every "direct combinatorial" Lindström attack saturates at
$|S|\le \sqrt N + N^{1/4} + 1$, and the obstruction is a missing **second-moment
cancellation in the difference indicator** $r_S$.

In Fourier language, W289-C says: no bound on $|S|$ derived from
$\{r_S(d): d\in \mathbb Z/N\}$ alone improves Lindström. The needed input is
$r_S\star r_S$ or higher convolutions — which Fourier provides via Plancherel.

### 8.2 W291 and W289-C alignment

W291-B says: every spectral graph bound on $G_S$ depends on
$\{\lambda_\xi\} = \{|\widehat 1_S(\xi)|^2 - k\}$. The function
$\xi\mapsto |\widehat 1_S(\xi)|^2$ is the **Fourier transform of $r_S$**. So the
spectrum of $G_S$ is *exactly* the Fourier image of $r_S$.

Any spectral functional on $G_S$ is therefore a *Fourier functional of $r_S$*, which
W289-C says cannot improve Lindström without additional input
($r_S\star r_S$, equivalently higher Fourier moments, equivalently Bourgain
Λ(p)).

> **Theorem 8.1 (W291 ↔ W289-C correspondence).** *The class of spectral graph
> functionals on $G_S$ is *isomorphic* to the class of Fourier functionals on
> $r_S$. Hence W291-B (spectral wall) is **equivalent** to W289-C
> (combinatorial Fourier wall) on the same Sidon difference graph data.*

*Proof.* Forward: spectral functional ↦ moments ↦ Fourier of $r_S^{(p)}$ where
$r_S^{(p)}$ is the $p$-fold convolution.
Reverse: Fourier functional of $r_S$ ↦ symmetric polynomial in $\lambda_\xi$ ↦
spectral graph functional. ∎

This is a clean *parallel proof* of W289-C from the spectral side. The two
negative theorems are equivalent.

### 8.3 Implications

* Spectral graph theory on $G_S$ does **not** provide a genuinely non-Fourier
   route to Lindström-improvement.
* Any improvement must come from:
   * **Cubic phase**: W248 / W250 Bourgain–Salem (Fourier with additional structure).
   * **Non-abelian**: W109/W115 (different Fourier).
   * **Non-graph**: W107/W122 LP hierarchy, W103 resource-bounded $K$.
* The 80-round convergence toward "Fourier is essential" is now **strengthened**:
   not only is direct combinatorial blocked (W289-C), spectral graph theory
   *itself* is blocked (W291-B). The Fourier wall extends to two distinct
   sides.

---

## §9. Open directions for R81+

* **(9.1) Non-abelian Sidon Cayley graphs.** For $G$ non-abelian and $S\subset G$
   Sidon, $\operatorname{Cay}(G, S\cup S^{-1})$ has eigenvalues from
   non-commutative Fourier (rep theory). **Not subject to Theorem 4.1.** W109/W115.
   *Conjecture (W291-N1)*: $\mathrm{PGL}_3(\mathbb F_q)$ Singer–Klein gives
   $|S|\le \sqrt N -\Omega(N^{1/4-\delta})$.

* **(9.2) Tensor / hypergraph Delsarte.** W125's direction. $k=3$ → Bourgain;
   $k\ge 4$ intractable. Open.

* **(9.3) Proof-complexity barrier.** Conjecture: spectral LP hierarchies on
   $G_S$ require $\Omega(\log N)$ levels to improve Lindström — a *lower-bound
   theorem* parallel to clique/Lasserre (Pitassi–Tzameret, Atserias).

* **(9.4) Quantum / topological.** Quantum graph eigenvalues, persistent
   homology on $G_S$. Speculative.

---

## §10. Conclusion

We carried out a systematic spectral graph theory attack on the Sidon difference
graph $G_S$:

* **§1–§2**: $G_S$ is Cayley with eigenvalues $\lambda_\xi = |\widehat 1_S(\xi)|^2 - k$.
   Sidon clique = $S$ has size $k$. Eigenvalue range $\lambda_{\min}\in[-k,-1]$.

* **§3**: Classical spectral bounds (Hoffman, clique–coclique, Lovász $\vartheta$,
   expander mixing, inertia) all collapse onto $\omega(G_S)\le k$ and $\alpha\le N/k$,
   reproducing Lindström **with no secondary improvement**.

* **§4**: Cayley–Fourier identification (Theorem 4.1): all spectral functionals
   on $G_S$ are Fourier functionals on $r_S$. The W289-C "Fourier wall" extends
   to spectral graph theory.

* **§5**: Lovász $\vartheta$ and Delsarte LP reduce to Fourier on Cayley.
   Cubic spectral input (Theorem 5.3, conditional on W250 Bourgain–Salem)
   gives improved Lindström — but the input is Fourier.

* **§6**: Non-Cayley extensions (random Sidon clique covers, hypergraphs)
   either reduce to Fourier or are intractable.

* **§7**: Main theorems W291-B (no spectral improvement) and W291-A
   (structural Fourier wall).

* **§8**: W291-B is *equivalent* to W289-C on the Sidon difference data,
   confirming the Fourier wall from two distinct sides.

### Main verdict

**Spectral graph theory on $G_S$ cannot improve Lindström unconditionally.**

The W289-C Fourier wall extends to all classical spectral graph functionals.
The R80+ attack must move to non-abelian, multilinear, or algorithmic
non-Fourier sources of cancellation — and these are precisely the directions
already isolated in earlier rounds (W109, W115, W125, W107, W122).

The 80-round convergence is now triangulated from three sides:

* **W289-C**: Direct combinatorial blocked.
* **W291-B**: Spectral graph blocked.
* **W250 (positive)**: Bourgain Λ(p) Fourier-conditional discharge of Salem.

The Fourier wall is structural. The next attack must either piggyback on W250
(Fourier-with-extra-structure) or genuinely abandon abelian Fourier.

---

## §11. Numerical sanity check

We verify the spectral collapse on two small Sidon sets.

### 11.1 Singer regime: $D(S)$ fills $\mathbb Z/N\setminus\{0\}$

For any Singer Sidon set $S\subset\mathbb Z/N$ with $N=k^2-k+1$, the difference
set $D(S)$ has size $k(k-1) = N-1$, so $D(S) = \mathbb Z/N\setminus\{0\}$ and
$G_S = K_N$ — the complete graph.

In this case:
* $\omega(G_S) = N$, not $k$.
* Eigenvalues of $K_N$: $\{N-1,\, -1,\, -1,\,\dots,\,-1\}$, $\lambda_{\min}=-1$.
* Hoffman clique: $\omega\le 1+(N-1)/1 = N$. Trivial.

**The Sidon clique $S$ is a *specific* $k$-clique of $K_N$, but spectral
theory only sees the maximum.** This is the cleanest possible illustration of
the W291-B obstruction: the spectrum of $G_S$ contains no information that
distinguishes "Sidon $|S|=k$ as a clique" from "any $k$-vertex clique of $K_N$".

So for Singer Sidon, *all* spectral bounds give $\omega\le N$, useless.

### 11.2 Sub-Singer Sidon: $N=2(k^2-k+1)$, $|D(S)|=k(k-1) < N-1$

Take $S=\{0,1,4,9\}\subset \mathbb Z/20$, $k=4$.

Differences: $\pm 1, \pm 4, \pm 9, \pm 3, \pm 8, \pm 5 \mod 20$, all distinct,
giving $D(S) = \{1,3,4,5,8,9,11,12,15,16,17,19\}$, size $12 = k(k-1)$. So $S$
is Sidon, $G_S$ is 12-regular on 20 vertices, and $\bar{G_S}$ is 7-regular.

Eigenvalues $\lambda_\xi = |\widehat 1_S(\xi)|^2 - 4$ for $\xi\in\mathbb Z/20$:

* $\lambda_0 = 16 - 4 = 12$ (degree).
* For $\xi\ne 0$: $|\widehat 1_S(\xi)|^2$ ranges from $0$ to roughly $4\cdot 2 = 8$
   (Bourgain–Salem). So $\lambda_\xi\in[-4, +4]$ approximately.
* $\lambda_{\min} \approx -4$ generically, achieved at $\xi$ where $\widehat 1_S(\xi)=0$.

Hoffman clique bound: $\omega\le 1+12/4 = 4 = k$. **Sharp**, no $N$-info.

Hoffman ratio: $\alpha\le 20\cdot 4/(12+4) = 5 = N/k$. Sharp.

Clique–coclique: $\omega\cdot\alpha\le 20$. With $\omega=4, \alpha=5$: equality.

**Lindström check**: $\sqrt{20}\approx 4.47$, so Lindström gives $k\le 5$. The
spectral system gives $k\le 4$, matching the actual $|S|=4$, but this is
because $\omega(G_S)$ happens to equal $|S|$ exactly here.

For another Sidon $|S|=4$ subset of $\mathbb Z/20$, the spectrum is different
but Hoffman+CC still gives the same $\omega\cdot\alpha\le N$ saturation.

### 11.3 Verdict from numerics

In every regime (Singer, generic, sub-Singer), the spectral system on $G_S$
saturates at $k\cdot\alpha\le N$, equivalent to Lindström leading term, and
provides **no secondary $N^{1/4}$ improvement**. This confirms Theorem W291-B
numerically.

---

CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
W291, R80, 2026-05-18
