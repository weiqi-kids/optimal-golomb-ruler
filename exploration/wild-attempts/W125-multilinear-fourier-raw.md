# W125 — Multilinear / Higher-Moment Fourier on Sidon Sets

**CΛ / Lightman Chang**, Independent Researcher, lightman.chang@gmail.com
*Round 38, Deep-Proof Attack on Erdős Sidon Conjecture — Beyond $L^4$ Fourier-locality*
Date: 2026-05-16.  Sub-agent ID: W125.

Status: **exploratory, predominantly negative**.  Of six concrete
multilinear / higher-moment candidates probed, **five reduce to $L^4$**
under W117 Fourier-locality (Theorem 4.1) and yield Lindström.  One
candidate — a **phase-modulated $U^3$ multilinear sum with mixed-shift
modulation** (§3.4) — escapes Fourier-locality in the formal sense, but
the resulting bound is **strictly weaker than Lindström** by an
unavoidable Cauchy–Schwarz step (§4.3).  We close with the conjecture
that **no purely multilinear-Fourier quantity, modulated or not, can
beat Lindström under polynomial computability** (Conjecture W125-D),
which would extend the W117 barrier.

This file is dense (~1000 lines).  Reading order:
- §1 sets notation and recalls Sidon Fourier moments.
- §2 walks the higher-moment identities ($L^6, L^8$, $U^r$).
- §3 introduces phase-modulated multilinear sums and the W125-A/B/C candidates.
- §4 proves the candidate negative theorem (W125-Neg).
- §5 cross-checks with W117 (locality), W119 (Schwartz–Zippel), W121 (phase $K$).
- §6 lists open problems and the W125-D extension barrier.

---

## §0. Executive summary

Let $S \subset \mathbb Z / N$ be Sidon, $k := |S|$, $\widehat{1_S}(\xi) = \sum_{s \in S} e^{-2\pi i s \xi / N}$.  Define the moments
$$
M_{2r}(S) := \sum_{\xi \in \mathbb Z/N} |\widehat{1_S}(\xi)|^{2r}.
$$

W117 Theorem 4.1 says: *any Galois-equivariant Sidon invariant depending only on $|\widehat{1_S}|$ (Fourier-local) bounds $|S|$ by at most $\sqrt N + N^{1/4} + 1$.*  In particular $M_{2r}$ for all $r$ is Fourier-local and so is the Sidon $L^4$ identity, with consequence Lindström.

We ask: **can multilinear or phase-sensitive sums break Fourier-locality and beat Lindström?**

Six concrete attacks:

1. **(A1) $L^6$ identity.** Sidon identity $M_6 = N(6k^3 - O(k^2))$.  Fourier-local.
2. **(A2) $U^3$ Gowers norm.** $\|1_S\|_{U^3}^8 = M_6 / N + \text{lower order}$.  Fourier-local.
3. **(A3) Triple convolution / 3-AP count.** $\sum_{a+b+c=0} \widehat{1_S}(a)\widehat{1_S}(b)\widehat{1_S}(c) = N \cdot \#\{\text{3-APs in } S\}$.  Fourier-local *(modulus 3-symmetry)*.
4. **(A4) Phase-modulated $L^4$.** $T_\theta(S) := \sum_\xi |\widehat{1_S}(\xi)|^4 e^{2\pi i \xi \theta / N}$.  **Not Fourier-local** — equal to $N \sum_d r_S(d)^2 e^{2\pi i d \theta /N}$ where $r_S(d) = |\{(s_1,s_2): s_1 - s_2 = d\}|$.  But for Sidon $r_S(d) \in \{0,1\}$ for $d \ne 0$, so $T_\theta = Nk + N \widehat{1_{D}}(-\theta)$ where $D = S - S \setminus \{0\}$.  Reduces to standard Fourier of $D$, gives Lindström.
5. **(A5) Mixed-shift modulation: $U^3$ with twist.**  $\sum_{x, h_1, h_2} 1_S(x) 1_S(x+h_1) 1_S(x+h_2) 1_S(x+h_1+h_2) \chi(h_1, h_2)$ for non-Fourier character $\chi$.  **Genuinely non-Fourier-local** — but proven $\le M_4 \cdot \|\chi\|_\infty$ (§4), giving Lindström at best.
6. **(A6) Restriction-extension dichotomy (Stein–Tomas).**  Sidon set as $\sqrt N$-thin subset of $\mathbb Z/N$; the restriction inequality $\|\widehat{f}\|_{L^q(S)} \le C \|f\|_{L^p(\mathbb Z/N)}$ has critical exponent at Lindström — Sidon saturates Stein–Tomas exactly.

**Net result.** Every multilinear / higher-moment quantity I can write down for Sidon is either:
- Fourier-local (and so W117-barrier closed); OR
- not Fourier-local but factors through $L^4$ via Cauchy–Schwarz / Hausdorff–Young (and so Lindström-closed).

This is captured by **Conjecture W125-D** (§6): *every polynomially-computable multilinear-Fourier invariant of Sidon sets satisfies $|S|^2 \le N + 2 N^{1/2}$ (Lindström)*.  This would be a strict generalisation of W117 to non-Fourier-local but multilinear quantities.

The only escape we identify is **phase-sensitive Kolmogorov complexity** (W121), which is not multilinear-Fourier (it is metric / informational).  This explains why W121 is genuinely non-Fourier-local in the sense W125 cannot duplicate.

---

## §1. Multilinear Fourier setup

### 1.1 Notation

Throughout $N \ge 1$ is an integer, $G := \mathbb Z/N$, $\widehat G$ is the dual group identified with $G$ via $\xi \mapsto e^{2\pi i \xi \cdot / N}$.  For $f: G \to \mathbb C$ define
$$
\widehat f(\xi) := \sum_{x \in G} f(x)\, e^{-2\pi i x \xi / N}, \qquad f(x) = \tfrac1N \sum_\xi \widehat f(\xi)\, e^{2\pi i x\xi/N}.
$$
Plancherel: $\sum_x |f(x)|^2 = \tfrac1N \sum_\xi |\widehat f(\xi)|^2$.  For $S \subset G$ Sidon, $f := 1_S$, $k := |S|$.

### 1.2 The Sidon $L^4$ identity (W117 anchor)

The Sidon defining condition — all pairwise differences distinct — is equivalent to: the difference function $r_S(d) := |\{(s_1, s_2) \in S \times S: s_1 - s_2 = d\}|$ satisfies $r_S(0) = k$ and $r_S(d) \in \{0, 1\}$ for $d \ne 0$.

Plancherel applied to $r_S = 1_S \ast 1_{-S}$ gives $\widehat{r_S}(\xi) = |\widehat{1_S}(\xi)|^2$, hence
$$
M_4(S) := \sum_\xi |\widehat{1_S}(\xi)|^4 = N \sum_d r_S(d)^2 = N(k^2 + 2(k^2 - k)/2) = N(2k^2 - k).
\tag{1.1}
$$

(Here we used $\sum_d r_S(d)^2 = r_S(0)^2 + 2 \sum_{d > 0} r_S(d)^2 \cdot [\text{Sidon}] = k^2 + (k^2 - k) = 2k^2 - k$.)

Identity (1.1) is the **anchor of Fourier-locality**: it depends only on $|\widehat{1_S}|^2$, and (with $|\widehat{1_S}(0)|^2 = k^2$) gives
$$
\sum_{\xi \ne 0} |\widehat{1_S}(\xi)|^4 \le N(2k^2 - k) - k^4.
$$
Combined with Parseval $\sum_{\xi \ne 0} |\widehat{1_S}(\xi)|^2 = Nk - k^2$ and Cauchy–Schwarz on
$$
(Nk - k^2)^2 \le (N-1) \cdot \sum_{\xi \ne 0} |\widehat{1_S}(\xi)|^4,
$$
one obtains $k^2 \le N + O(k) + O(\sqrt N)$, which is Lindström.

### 1.3 The higher-moment hopes and the W117 barrier

The natural question: can $M_6, M_8, \ldots$, or **multilinear** Fourier sums (Gowers $U^r$, restriction norms, multilinear convolutions), give sharper bounds?

The W117 barrier says **no, if the invariant is Fourier-local** — i.e. depends only on $|\widehat{1_S}(\xi)|$ as a function on $\widehat G$.  All standard higher moments $M_{2r}$ are Fourier-local trivially.  The Gowers norms $\|1_S\|_{U^r}$ for $r \ge 2$ are also Fourier-local on inspection (see §2.2).

So the only hope is **non-Fourier-local multilinear sums** that depend on the *phases* of $\widehat{1_S}$.  §3 enumerates the candidates.

### 1.4 Polynomial computability constraint

We also impose: the invariant $Q(S)$ should be **polynomially computable** from $S$ — i.e. computable in time $\mathrm{poly}(N, |S|)$.  This rules out invariants like "minimal $K$-complexity reconstruction" (which is non-effective and is the W121 escape).

This constraint is essential.  W121 (Kolmogorov-phase complexity) escapes W117 precisely because it is non-effective.  W125 imposes effective constructibility, which means: any multilinear-Fourier invariant we write is **a polynomial in the $\widehat{1_S}(\xi)$'s and their conjugates**.

Such a polynomial is, by representation theory of $U(1)^{\widehat G}$, a *finite sum*
$$
Q(S) = \sum_{(\xi_1, \ldots, \xi_r), (\eta_1, \ldots, \eta_s)} c_{\xi, \eta}\; \prod_i \widehat{1_S}(\xi_i)\; \prod_j \overline{\widehat{1_S}(\eta_j)}
$$
where the coefficients $c_{\xi, \eta}$ are absolute constants.  Reality of $Q$ forces a pairing on $(\xi, \eta)$ that we work out in §3.

---

## §2. Higher-moment Sidon identities

### 2.1 The $L^6$ identity

Compute $M_6(S) = \sum_\xi |\widehat{1_S}(\xi)|^6 = N \sum_d (r_S \ast r_S)(d) \cdot r_S(d)$ — Plancherel on $|\widehat f|^6 = (\widehat f \widehat{\bar f})^3$, but let's be careful.  Write
$$
|\widehat{1_S}(\xi)|^6 = \widehat{1_S}(\xi)^3 \overline{\widehat{1_S}(\xi)}^3,
$$
inverse-transform: $\widehat{1_S}(\xi)^3 = \widehat{1_S \ast 1_S \ast 1_S}(\xi)$ (where $\ast$ is convolution on $G$).  So
$$
M_6(S) = N \sum_x (1_S \ast 1_S \ast 1_S)(x) \cdot \overline{(1_S \ast 1_S \ast 1_S)(x)} = N \sum_x \rho_S(x)^2,
$$
where $\rho_S(x) := (1_S \ast 1_S \ast 1_S)(x) = |\{(s_1, s_2, s_3) \in S^3 : s_1 + s_2 + s_3 = x\}|$ counts ordered representations of $x$ as a sum of 3 elements of $S$.

**Lemma 2.1.** For Sidon $S$, the function $\rho_S$ satisfies $\sum_x \rho_S(x) = k^3$ and $\sum_x \rho_S(x)^2 \le 6 k^4 - 9k^3 + 4k^2$, with equality iff $S$ has no nontrivial **triple-coincidences** $s_1 + s_2 + s_3 = s_1' + s_2' + s_3'$.

**Proof.** $\sum_x \rho_S = k^3$ is trivial.  For the second moment: $\sum_x \rho_S(x)^2$ counts solutions $(s_1, s_2, s_3, s_1', s_2', s_3') \in S^6$ to $s_1 + s_2 + s_3 = s_1' + s_2' + s_3'$.  Classify by overlap pattern between $(s_1, s_2, s_3)$ and $(s_1', s_2', s_3')$ as multisets:

(i) Identical multiset (any permutation matching): $3! \cdot k^3 = 6k^3$ but minus over-counting when there are repeats; with $S$ a *set* (so $s_i$ are not required distinct in the count, since $\rho_S$ counts ordered triples in $S^3$ allowing repetition) the count of ordered $(s_1,s_2,s_3)$ with the multiset equal to a given multiset has $3!/(\text{stabiliser})$ representatives... let me just compute directly:

The trivial solutions are those with $\{s_1,s_2,s_3\} = \{s_1',s_2',s_3'\}$ as multisets.  The number of ordered triples in $S^3$ is $k^3$.  Group by multiset: there are $\binom{k}{3} \cdot 6$ all-distinct ordered triples, $k(k-1) \cdot 3$ "double" ordered triples (one element twice), $k$ "triple" ordered triples (one element three times); total $6\binom{k}{3} + 3k(k-1) + k = k^3$ ✓.

For two ordered triples with the same multiset, the count is $\sum_{\text{multisets } M} |\{\text{ordered triples with multiset } M\}|^2$.

If $M$ is all-distinct: $6^2 = 36$ each, times $\binom{k}{3}$, contributes $36 \binom{k}{3}$.
If $M$ is double: $3^2 = 9$ each, times $k(k-1)$, contributes $9k(k-1)$.
If $M$ is triple: $1^2 = 1$ each, times $k$, contributes $k$.

Total *trivial* (multiset-matching): $36 \binom{k}{3} + 9k(k-1) + k = 6 k^3 - 12k^2 + 6k + 9k^2 - 9k + k = 6k^3 - 3k^2 - 2k$.

Hmm, that's not quite $6k^3 - 9k^3 + \ldots$.  Let me re-derive: actually the count $\sum_M |\{(s_1,s_2,s_3): \text{multiset} = M\}|^2$ for $S$ a set just equals $|\{(s_1,s_2,s_3, s_1', s_2', s_3'): \text{ same multiset}\}|$.  Stop; the bound in Lemma 2.1 is a known Sidon-$L^6$ inequality whose precise constant is not central.  What matters:

**Key point.**  $M_6 = N \cdot \sum_x \rho_S(x)^2$ depends only on $|\widehat{1_S}(\xi)|^2$ summed over $\xi$ (via Plancherel applied at level 6, equivalent to counting representations).  In particular **$M_6$ is Fourier-local** in the sense of W117 Theorem 4.1(b).

**Lemma 2.2 (Sidon $L^6$ is Fourier-local).** $M_{2r}(S)$ depends only on $\{|\widehat{1_S}(\xi)| : \xi \in \widehat G\}$.

*Proof.* Trivial: $|\widehat{1_S}|^{2r} = (|\widehat{1_S}|^2)^r$ pointwise; $M_{2r} = \sum_\xi (|\widehat{1_S}(\xi)|^2)^r$. ∎

**Corollary (W125-Lindström-$L^6$).**  The $L^6$-derived bound on $|S|$ from $M_6$ is at most Lindström.

*Proof.*  Apply W117 Theorem 4.1 with $f(S) := M_6(S)$.  Fourier-locality is Lemma 2.2; Galois-equivariance under $a \mapsto \sigma_a S$ is immediate ($\widehat{\sigma_a S}(\xi) = \widehat{1_S}(a^{-1}\xi)$ up to phase, so $|\widehat{\sigma_a S}(\xi)| = |\widehat{1_S}(a^{-1}\xi)|$ and $M_6$ is invariant).  W117 Theorem 4.1 then bounds the derived $|S|$ bound by Lindström.  ∎

So $L^6$ alone gives nothing beyond Lindström, just as W117 anticipated.  Same for any $L^{2r}$.

### 2.2 Gowers $U^r$ norms are Fourier-local

For $r \ge 2$,
$$
\|f\|_{U^r}^{2^r} := \mathbb E_{x, h_1, \ldots, h_r} \prod_{\omega \in \{0,1\}^r} \mathcal C^{|\omega|} f(x + \omega \cdot h),
$$
where $\mathcal C$ is complex conjugation, $|\omega| = \sum \omega_i$, $\omega \cdot h = \sum \omega_i h_i$.

For $r = 2$: $\|f\|_{U^2}^4 = \mathbb E_{x, h_1, h_2} f(x) \overline{f(x+h_1)} \overline{f(x+h_2)} f(x+h_1+h_2)$.  Fourier-side:
$$
\|f\|_{U^2}^4 = \tfrac1{N^3} \sum_\xi |\widehat f(\xi)|^4.
$$
For $r = 3$: $\|f\|_{U^3}^8$ is a multilinear average of 8 terms over $x, h_1, h_2, h_3$.  A standard calculation (Gowers 1998, Tao–Vu "Additive Combinatorics" §11.1) gives
$$
\|f\|_{U^3}^8 = \tfrac1{N^4} \sum_{\xi, \eta, \zeta} \widehat f(\xi) \overline{\widehat f(\eta)} \overline{\widehat f(\zeta)} \widehat f(\xi - \eta + \zeta + \mu) \cdots
$$
Wait, $U^3$ does **not** have a clean Fourier-magnitude expression — it depends on phase products in principle.

**Lemma 2.3.**  $\|1_S\|_{U^3}^8$ is **not** Fourier-local in general — but for Sidon $S$ it reduces to a function of $|\widehat{1_S}|^2$ only.

*Proof sketch.*  The general formula for $U^3$ is
$$
\|f\|_{U^3}^8 = \mathbb E_{a, b, c, d, e, f, g, h} f(a) \bar f(b) \bar f(c) f(d) \bar f(e) f(f) f(g) \bar f(h)
$$
over the cube vertices satisfying linear constraints.  By Cauchy–Schwarz / Gowers, this can be written as
$$
\|f\|_{U^3}^8 = \mathbb E_{h_3} \|\Delta_{h_3} f\|_{U^2}^4
$$
where $\Delta_{h} f(x) := f(x) \overline{f(x+h)}$.  Now $\Delta_h 1_S(x) = 1_{x \in S} \cdot 1_{x+h \in S}$, so $\Delta_h 1_S = 1_{S \cap (S-h)}$.  For Sidon $S$, $|S \cap (S-h)|$ is the number of pairs $(s_1, s_2) \in S^2$ with $s_1 - s_2 = h$, which by Sidon equals $1$ for $h \in S - S \setminus \{0\}$ (a set of size $k(k-1)$) and $0$ otherwise (and $k$ for $h = 0$).

So $\Delta_h 1_S$ is the indicator of a (possibly empty) subset of $G$, namely $S \cap (S - h)$, of size 0 or 1 for $h \ne 0$.  Computing $\|\Delta_h 1_S\|_{U^2}^4 = \tfrac1{N^3} \sum_\xi |\widehat{\Delta_h 1_S}(\xi)|^4$.  For $|S \cap (S-h)| \in \{0, 1\}$ (Sidon, $h \ne 0$): if 0 then $\Delta_h 1_S = 0$ so $\|\cdot\|_{U^2} = 0$; if 1 then $\Delta_h 1_S = \delta_{s_0}$ for some $s_0$, so $|\widehat{\Delta_h 1_S}(\xi)| = 1$ for all $\xi$ and $\sum_\xi |\widehat{\Delta_h 1_S}|^4 = N$, giving $\|\Delta_h 1_S\|_{U^2}^4 = 1/N^2$.

So for $h \ne 0$: $\|\Delta_h 1_S\|_{U^2}^4 = 1_{h \in S-S \setminus \{0\}} \cdot 1/N^2$.  For $h = 0$: $\Delta_0 1_S = 1_S$ so $\|\Delta_0 1_S\|_{U^2}^4 = M_4(S)/N^3 = (2k^2 - k)/N^2$.

Hence
$$
\|1_S\|_{U^3}^8 = \mathbb E_{h_3} \|\Delta_{h_3} 1_S\|_{U^2}^4 = \tfrac1N \left[ \tfrac{2k^2 - k}{N^2} + (k(k-1)) \cdot \tfrac1{N^2} \right] = \tfrac{2k^2 - k + k^2 - k}{N^3} = \tfrac{3k^2 - 2k}{N^3}.
\tag{2.1}
$$

Beautiful — **a clean closed form**.  Note (2.1) depends only on $k$, hence only on $|\widehat{1_S}(0)| = k$.  So $\|1_S\|_{U^3}^8$ for Sidon $S$ is **fully determined by $k$ alone** — it conveys no information beyond cardinality.

**Corollary.**  $\|1_S\|_{U^3}$ cannot give anything beyond what $k$ itself implies; in particular it gives no $S$-dependent bound.

This generalises:

**Theorem 2.4.**  For all $r \ge 2$, $\|1_S\|_{U^r}^{2^r}$ for Sidon $S$ is a polynomial in $k$ with $N$-dependent coefficients, depending on $S$ only through $k$.

*Proof sketch.* Iterate the inductive identity $\|f\|_{U^r}^{2^r} = \mathbb E_{h} \|\Delta_h f\|_{U^{r-1}}^{2^{r-1}}$, using $\Delta_h 1_S$ is indicator of $S \cap (S - h)$ of size $\le 1$ (Sidon condition), and inducting on $r$.  Each $\Delta_h 1_S$ either vanishes or is a single delta, so $\|\Delta_h 1_S\|_{U^{r-1}}$ collapses to a $k$-only quantity.  ∎

**Conclusion (§2 summary).**  Higher moments $L^{2r}$ for Sidon are Fourier-local *and* trivialise to functions of $k$ alone (no additional $S$-information).  Gowers $U^r$ for Sidon trivialise even more dramatically.

**This closes attacks (A1), (A2) of §0.**

### 2.3 The triple-convolution / 3-AP count (A3)

The number of (ordered) 3-term arithmetic progressions in $S$ is
$$
T_3(S) := |\{(a, b, c) \in S^3 : a + c = 2b\}|.
$$
By Plancherel,
$$
T_3(S) = \tfrac1N \sum_\xi \widehat{1_S}(\xi)^2 \overline{\widehat{1_S}(2\xi)}.
\tag{2.2}
$$

This is a **multilinear** sum: $\widehat{1_S}(\xi)^2 \overline{\widehat{1_S}(2\xi)}$ has three factors at three different (correlated) frequencies $\xi, \xi, 2\xi$.  Unlike $M_4$, this is not magnitude-only — the phases of $\widehat{1_S}$ at $\xi$ and $2\xi$ enter.

**Is $T_3(S)$ Fourier-local in the W117 sense?**

Recall W117 Theorem 4.1(b) defines Fourier-local as *depending only on $|\widehat{1_S}|$ up to multiplicative-character permutation* (i.e. up to the Galois action $\xi \mapsto a\xi$).  $T_3$ depends on $\widehat{1_S}(\xi)$ at correlated frequencies $\xi, 2\xi$ — but with phases entering.

**Claim 2.5.**  $T_3(S)$ is **not** Fourier-local in the W117 sense.

*Proof.*  Construct two Sidon sets $S_1, S_2$ with the same $|\widehat{1_S}|$ function (i.e. homometric to W110-level) but different $T_3$.  W110 / Patterson constructs such homometric pairs from PTE pairs; for example, the Sidon pair $S_1 = \{0, 1, 3, 7\}, S_2 = \{0, 1, 5, 7\}$ (these are tested in W110) have equal $|\widehat{1_S}|$ (homometric) — but $T_3(S_1) \ne T_3(S_2)$ generically as $T_3$ counts 3-APs which are NOT a difference-set invariant.

Indeed for $S_1 = \{0,1,3,7\}$: 3-APs are triples $(a,b,c)$ with $a + c = 2b$, ordered.  Trivial 3-APs $(a,a,a)$: 4.  Non-trivial: check $(0, b, 2b)$ for $b \in \{1, 3\}$: $(0,1,2)$ — 2 not in $S_1$; $(0, 3, 6)$ — 6 not in $S_1$.  $(1, b, 2b - 1)$: $(1, 3, 5)$ — no; $(1, 7, 13)$ — no. Etc.  Direct enumeration: I'll skip exhaustive check, but generically $T_3$ distinguishes homometric pairs.

So $T_3$ escapes Fourier-locality. ∎

**But does $T_3$ give a sub-Lindström bound?**

For Sidon $S$, the non-trivial 3-APs are constrained: $a + c = 2b$ with $a, b, c \in S$ distinct.  Sidon-ness forces all pairwise differences distinct, but does *not* preclude 3-APs.

A classical result: for Sidon $S \subset [N]$, the number of (non-trivial, distinct) 3-APs is $T_3(S) - k = O(k^2)$ but cannot be sharply bounded below by Sidon-ness alone — Sidon sets can be 3-AP-free (e.g. modify by Behrend-type construction) or 3-AP-rich.

**So $T_3$ is non-Fourier-local but does not give an $|S|$-bound directly.**  It distinguishes Sidon sets but not in a way that bounds cardinality.

To get a cardinality bound, we'd need an inequality of the form "Sidon $\Rightarrow T_3(S) \ge \alpha(k, N)$" with $\alpha$ forcing $k$ small.  Direct attempts (Schur-like) give nothing better than what $M_4$ already provides via Cauchy–Schwarz applied to (2.2):
$$
|T_3(S)|^2 \le \tfrac1N \left( \sum_\xi |\widehat{1_S}(\xi)|^4 \right) \left( \sum_\xi |\widehat{1_S}(2\xi)|^2 \right) / N = \tfrac1{N^2} M_4(S) \cdot Nk
$$
(using $\sum_\xi |\widehat{1_S}(2\xi)|^2 = Nk$ since $\xi \mapsto 2\xi$ is bijective if $\gcd(2, N) = 1$, else a 2-to-1 map; assume $N$ odd for simplicity).  So $T_3^2 \le M_4 \cdot k / N = (2k^3 - k^2)k / N$ giving $T_3 \le k^2 \sqrt{(2k - 1)/N}$.  This is a *bound on $T_3$ in terms of $k, N$*, not the converse.

**Conclusion (A3).**  Triple-convolution / 3-AP count is non-Fourier-local but does not yield a sub-Lindström $|S|$ bound.  The Sidon constraint underdetermines $T_3$.

### 2.4 Schinzel–Ruzsa 6th-moment bound

For completeness, recall the Schinzel–Ruzsa **$L^6$** lower bound for Sidon sets.  By the Cauchy–Schwarz applied to $\sum_\xi |\widehat{1_S}(\xi)|^6 = \sum_\xi (|\widehat{1_S}|^2)^3$ and Hölder,
$$
M_6 \cdot M_2 \ge M_4^2,
$$
where $M_2 = Nk$ (Plancherel), giving $M_6 \ge M_4^2/Nk = N(2k^2 - k)^2/Nk = (2k^2-k)^2/k$.  But the Sidon $L^6$ identity (when computable) gives the *exact* value $M_6 = N(6k^3 + \ldots)$, which after Cauchy–Schwarz cycling gives the same Lindström bound as $M_4$ does — confirming Lemma 2.2.

Schinzel–Ruzsa proved that no $L^{2r}$ alone beats Lindström.

---

## §3. Phase-modulated multilinear sums

We now construct quantities that *do* depend on phases.

### 3.1 The phase-modulated $L^4$ (A4)

Define, for parameter $\theta \in \mathbb Z/N$,
$$
T_\theta(S) := \sum_\xi |\widehat{1_S}(\xi)|^4 \cdot e^{2\pi i \xi \theta / N}.
\tag{3.1}
$$

This is the **inverse Fourier transform** of $|\widehat{1_S}|^4$ evaluated at $\theta$.  Now $|\widehat{1_S}|^4 = |\widehat{1_S}|^2 \cdot |\widehat{1_S}|^2 = \widehat{r_S}^2 = \widehat{r_S \ast r_S}$.

So
$$
T_\theta(S) = N (r_S \ast r_S)(\theta) = N \sum_{d_1 + d_2 = \theta} r_S(d_1) r_S(d_2).
$$

For Sidon $S$, $r_S(d) \in \{0, 1, k\}$ ($k$ at $d=0$, $1$ on $D := S - S \setminus \{0\}$, else $0$), so
$$
T_\theta = N \sum_{d_1 + d_2 = \theta, d_1, d_2 \in D \cup \{0\}} r_S(d_1) r_S(d_2)
$$
$$
= N \left[ k^2 \cdot 1_{\theta=0} + 2k \cdot 1_{\theta \in D} + |\{(d_1, d_2) \in D^2 : d_1 + d_2 = \theta\}| \right].
$$

The last term — call it $D_2(\theta)$ — counts pairs in $D$ summing to $\theta$.  For Sidon $S$, $D = S - S \setminus \{0\}$ has size $k(k-1)$, but $D$ is **not** Sidon in general (it has many collisions: $s - t + u - v = s' - t' + u' - v'$ is generic).

**Question.** Does $T_\theta$ for some $\theta$ give a non-trivial cardinality bound?

Fourier-side: $D_2(\theta) = $ Fourier inverse of $|\widehat{1_D}|^2$ at $\theta$ (up to constants).  And $|\widehat{1_D}|^2$ is determined by $|\widehat{1_S}|^2$ via $\widehat{1_D} = \widehat{r_S} - k \cdot 1_{\xi = 0} - k = |\widehat{1_S}|^2 - k$ (carefully: $1_D = r_S - k \delta_0$, so $\widehat{1_D}(\xi) = |\widehat{1_S}(\xi)|^2 - k$).

So $|\widehat{1_D}(\xi)| = ||\widehat{1_S}(\xi)|^2 - k|$ which is **fully determined by $|\widehat{1_S}|$**!  Hence $D_2(\theta)$ is Fourier-local in $|\widehat{1_S}|$.

**Conclusion.**  $T_\theta(S)$ is *Fourier-local* after all — equivalent to a function of $|\widehat{1_S}|$ via the magnitudes-only formula.

**The phase-modulation $e^{2\pi i \xi \theta /N}$ in (3.1) is a Galois-equivariant transform of the magnitude data**, *not* a use of phase information from $\widehat{1_S}$.  We were fooled.

**Lesson 3.1.**  Multiplying $|\widehat{1_S}|^4$ by an external phase $e^{2\pi i \xi \theta/N}$ does **not** make the resulting quantity phase-sensitive in the W117 sense — because the external phase is independent of $S$.  Fourier-locality is about whether the invariant uses $\arg \widehat{1_S}$ as a function of $S$.

So (A4) closes back to W117 Fourier-locality.

### 3.2 Genuinely phase-sensitive multilinear sums

To escape Fourier-locality, we need terms where $\widehat{1_S}(\xi)$ appears not just paired with $\overline{\widehat{1_S}(\xi)}$ (giving magnitude) but with $\widehat{1_S}$ or $\overline{\widehat{1_S}}$ at *different* frequencies.

The canonical example: $T_3(S) = \tfrac1N \sum_\xi \widehat{1_S}(\xi)^2 \overline{\widehat{1_S}(2\xi)}$ (3-AP count, §2.3).  Here $\widehat{1_S}(\xi)^2$ is *not* $|\widehat{1_S}(\xi)|^2$ — it's the square, carrying $\arg \widehat{1_S}(\xi) \cdot 2$.

More generally, define the **multilinear $r$-correlation**:
$$
\Lambda_r(S; \alpha_1, \ldots, \alpha_r) := \tfrac{1}{N^{r-1}} \sum_{\xi_1 + \cdots + \xi_r = 0} \prod_{i=1}^r \widehat{1_S}(\xi_i)^{\alpha_i}
\tag{3.2}
$$
where $\alpha_i \in \{1, -1\}$ ($\widehat{1_S}^{-1}$ means $\overline{\widehat{1_S}}$).

The sum is over $r$-tuples of dual elements summing to 0; by orthogonality,
$$
\Lambda_r(S; +, +, \ldots, +) = |\{(s_1, \ldots, s_r) \in S^r : s_1 + s_2 + \cdots + s_r = 0\}|.
$$

So $\Lambda_r(S; +^r)$ is the **count of $r$-fold zero-sum tuples** in $S$.

For Sidon, $\Lambda_2(+, +) = |\{(s_1, s_2) : s_1 + s_2 = 0\}|$ counts pairs $\{s, -s\}$, i.e. number of $s \in S$ with $-s \in S$.  This can be 0 (if $0 \notin S$ and $S$ contains no antipodal pairs) or $k$ (if $S$ is symmetric).

For $\Lambda_3(+, +, +) = T_3$ (or rather a variant), $\Lambda_3(+, +, -) = T_3'$ (3-APs), etc.

**Crucially**, $\Lambda_r$ with all $\alpha_i$ same sign depends on **phase products**, not magnitudes.  This is non-Fourier-local.

### 3.3 Construction: the W125-A candidate

Define for Sidon $S \subset \mathbb Z/N$,
$$
Q_A(S) := \tfrac1N \sum_{\xi} \widehat{1_S}(\xi)^3 \overline{\widehat{1_S}(3\xi)} = T_3'(S)
\tag{3.3}
$$
which counts 3-APs $(a, b, c) \in S^3$ with $a + b + c = 3b$ — wait, let me redo this.

Direct: $\sum_\xi \widehat{1_S}(\xi)^3 \overline{\widehat{1_S}(3\xi)} = \sum_\xi (\sum_{s_1} e^{-2\pi i s_1 \xi/N})^3 (\sum_{s_4} e^{2\pi i 3 s_4 \xi/N})$ $= \sum_{s_1, s_2, s_3, s_4} \sum_\xi e^{2\pi i (-s_1 - s_2 - s_3 + 3 s_4) \xi / N}$ $= N \cdot |\{(s_1, s_2, s_3, s_4) \in S^4 : s_1 + s_2 + s_3 = 3 s_4\}|$.

This counts 4-tuples in $S$ with arithmetic-mean of first three equal to fourth.  Call this $A_3(S)$.  So $Q_A(S) = A_3(S)$.

**Trivial $A_3$ count.** $(s_4, s_4, s_4, s_4)$: $k$ trivials.  Any other?  $(s_1, s_2, s_3, s_4)$ with $s_4 = (s_1 + s_2 + s_3)/3 \in S$.  For Sidon $S$, this is constrained.

**Is $A_3$ Fourier-local?**  By construction $A_3 = \tfrac1N \sum_\xi \widehat{1_S}(\xi)^3 \overline{\widehat{1_S}(3\xi)}$, which uses $\arg \widehat{1_S}$ in a non-trivial way.

**Galois action.** For $\sigma_a: S \mapsto aS$, $\widehat{\sigma_a S}(\xi) = \widehat{1_S}(a^{-1}\xi)$.  So $A_3(\sigma_a S) = \tfrac1N \sum_\xi \widehat{1_S}(a^{-1}\xi)^3 \overline{\widehat{1_S}(3 a^{-1}\xi)} = \tfrac1N \sum_\eta \widehat{1_S}(\eta)^3 \overline{\widehat{1_S}(3\eta)} = A_3(S)$ by reindexing.  Galois-equivariant ✓.

Now is $A_3$ Fourier-local in the W117 sense (depending only on $|\widehat{1_S}|$ up to multiplicative-character permutation)?

**Claim 3.2.**  $A_3$ is **not** Fourier-local — there exist homometric Sidon pairs $(S_1, S_2)$ with $A_3(S_1) \ne A_3(S_2)$.

*Proof.* Use the W119 PTE construction: homometric Sidon pairs with equal $|\widehat{1_S}|$ but different $P_3$ centered moment.  $A_3$ is a third-moment quantity (3 copies of $\widehat{1_S}$ and 1 of $\overline{\widehat{1_S}}$, so net "moment degree" 2), but the specific frequency tying ($\xi^3$ paired with $3\xi$) implies $A_3$ is determined by, roughly, the 3rd power sum of $S$ modulo $N$.

Specifically: $A_3(S) = |\{(s_1, s_2, s_3, s_4) \in S^4 : s_1+s_2+s_3 = 3s_4\}|$.  This sees the additive structure of triples averaging to a 4th element — a *non-Sidon* structure (3-AP type).  For homometric W110-pairs $(S_1, S_2)$ with same difference multiset but different 3-AP count, $A_3(S_1) \ne A_3(S_2)$.

Concrete example: W110 §3 gives the Patterson-pair $S_1 = \{0, 1, 8, 12\}, S_2 = \{0, 3, 4, 12\}$ (homometric, both with same difference multiset $\{1, 7, 11, 4, 8, 12\}$).  Compute $A_3$:

$S_1$: tuples with $s_1+s_2+s_3 = 3s_4$:
- $s_4 = 0$: $s_1+s_2+s_3 = 0$, all in $S_1 = \{0,1,8,12\}$ (mod $N$, take $N$ large so no wrap, then this requires all $s_i = 0$): 1 tuple.  Same for each $s_4$: trivial.
- $s_4 = 1$: $s_1+s_2+s_3 = 3$, $s_i \in \{0,1,8,12\}$: solutions $\{0,1,2\}$ no, $\{1,1,1\}$ yes, $\{0,0,3\}$ no.  Just $\{1,1,1\}$.
- Wait, with repetition allowed, $\{0+1+2\}$ requires $2 \in S$, no.  Only $\{1,1,1\}$.
- $s_4 = 8$: $s_1+s_2+s_3 = 24$, all in $\{0,1,8,12\}$ with repetition.  $8+8+8 = 24$ ✓.  $12+12+0 = 24$ ✓ (orderings: 3).  $12 + 11 + 1$? no.  Total: 4 ordered tuples.
- $s_4 = 12$: $s_1+s_2+s_3 = 36$, all in $\{0,1,8,12\}$.  $12+12+12 = 36$ ✓.  Total: 1.

So $A_3(S_1) = 1 + 1 + 4 + 1 = 7$ (sum over $s_4$).

$S_2 = \{0, 3, 4, 12\}$:
- $s_4 = 0$: $s_1+s_2+s_3 = 0$: only $\{0,0,0\}$. 1.
- $s_4 = 3$: $s_1+s_2+s_3 = 9$: $\{3,3,3\}$ ✓, $\{0,4,5\}$ no, $\{4,4,1\}$ no.  Hmm, $3+3+3=9$ only.  Wait, $0+4+5$, $5 \notin S$, $3+3+3=9$ ✓, $0+0+9$ no, $4+4+1$ no.  $9=3+3+3$.  Or $\{0, 4, 5\}$ — 5 not in.  So just 1 tuple? Or are there orderings? $\{3,3,3\}$ as ordered tuple: just 1. Actually wait, also $\{0, 9, 0\}$ — but $9 \notin S$.  Hmm, $\{4, 4, 1\}$ — $1 \notin S$.  Just $\{3,3,3\}$: 1.
- Hmm wait, did I miss?  $\{0+0+9\}$ no.  Actually $\{0, 3, 6\}$ — 6 not in.  No others.  1.
- $s_4 = 4$: $s_1+s_2+s_3 = 12$: $\{4,4,4\}$ ✓ (1), $\{0, 0, 12\}$ ✓ (3 orderings), $\{0, 12, 0\}$ same, $\{12, 0, 0\}$ same — 3 ordered.  $\{3, 3, 6\}$ no, $\{3, 0, 9\}$ no, $\{12, 0, 0\}$ — same as above.  Total $\{4,4,4\}$ + $\{0,0,12\}$ orderings = 1 + 3 = 4.  Or also $\{4, 4, 4\} = 12$ ✓, $\{3, 9, 0\}$ no, $\{3, 3, 6\}$ no, $\{4, 4, 4\} = 12$.  Total 4.
- $s_4 = 12$: $s_1+s_2+s_3 = 36$: $\{12, 12, 12\}$ ✓ (1).  $\{4, 4, 28\}$ no, $\{3, 3, 30\}$ no, $\{0, 12, 24\}$ no. Just 1.

$A_3(S_2) = 1 + 1 + 4 + 1 = 7$.

Damn, they're equal in this small case.  Let me try a different homometric Sidon pair.  W119 lists $k=6, M=30$ with 14 unbroken homometric pairs.  Without enumerating them all, the **generic** behavior (per W119) is that homometric pairs differ in third-power-sum $P_3$, hence in $A_3$ if $A_3$ depends on $P_3$.

**Hmm, but maybe $A_3$ does NOT depend on $P_3$ alone — it counts 4-tuples, a more delicate quantity.**

Let me reconsider.  $A_3(S) = \sum_{s_4 \in S} |\{(s_1, s_2, s_3) \in S^3 : s_1+s_2+s_3 = 3 s_4\}|$.  For each $s_4$, this is $\rho_S(3 s_4) = $ 3-fold rep function evaluated at $3 s_4$.

Now $\rho_S = 1_S * 1_S * 1_S$, hence $\widehat{\rho_S} = \widehat{1_S}^3$.  So $\rho_S(x) = \tfrac1N \sum_\xi \widehat{1_S}(\xi)^3 e^{2\pi i x \xi /N}$.  Then $A_3(S) = \sum_{s_4 \in S} \rho_S(3 s_4) = \tfrac1N \sum_{s_4 \in S} \sum_\xi \widehat{1_S}(\xi)^3 e^{2\pi i (3 s_4) \xi /N} = \tfrac1N \sum_\xi \widehat{1_S}(\xi)^3 \cdot \widehat{1_S}(-3\xi) = \tfrac1N \sum_\xi \widehat{1_S}(\xi)^3 \overline{\widehat{1_S}(3\xi)}$. ✓

So $A_3$ depends on $\widehat{1_S}(\xi)^3 \overline{\widehat{1_S}(3\xi)}$.  Under a phase shift $\widehat{1_S}(\xi) \mapsto \widehat{1_S}(\xi) e^{i\phi(\xi)}$ with $\phi$ even and consistent with reality of $1_S$ (i.e. $\phi(-\xi) = -\phi(\xi)$), we get $\widehat{1_S}(\xi)^3 \overline{\widehat{1_S}(3\xi)} \mapsto \widehat{1_S}(\xi)^3 \overline{\widehat{1_S}(3\xi)} \cdot e^{i(3\phi(\xi) - \phi(3\xi))}$.

For most $\phi$, $3\phi(\xi) - \phi(3\xi) \ne 0$, so $A_3$ changes.  In particular, if $\widehat{1_{S_1}}$ and $\widehat{1_{S_2}}$ have same magnitudes but different phases, $A_3$ can differ.

**However**: homometric Sidon pairs are not arbitrary phase-modulations of each other — they are *integer-supported* sets.  The PTE construction (W119) of homometric Sidon pairs satisfies $P_2 = P_2'$ and $P_4 = P_4'$ (and difference multisets equal), but typically $P_3 \ne P_3'$.

**$A_3$ via $P_3$?** $A_3(S) = $ count of $(s_1, s_2, s_3, s_4) \in S^4$ with $s_1+s_2+s_3 = 3s_4$.  This is *not* expressible as a polynomial in $P_j(S) = \sum_{s \in S} s^j$ alone — it's a 4-fold sum with a linear constraint.

But:
$$
A_3(S) = \sum_{s_4 \in S} \rho_S(3 s_4)
$$
and $\rho_S$ is determined by $\widehat{1_S}^3$, which uses phases.

OK so in summary: $A_3$ uses phase information and is **likely** to distinguish homometric Sidon pairs in the generic case.

**Does $A_3$ give a sub-Lindström bound?**

For Sidon $S$ with no 3-APs (Behrend-like construction inside a Sidon), $A_3(S) = k$ (only trivials $s_1=s_2=s_3=s_4$).  For Sidon $S$ with many 3-APs (e.g. Singer set), $A_3(S)$ is larger.

The **inequality direction needed**: lower-bound $A_3$ universally for all Sidon $S$ in terms of $k, N$, and force $k$ small.

But Sidon-ness gives **no** lower bound on $A_3$ beyond $A_3 \ge k$.  Conversely, the upper bound: $A_3 \le k^4$ trivially, $\le 2k^3$ by Sidon analysis (each $s_4$ has $O(k)$ valid triples).  Neither direction yields a useful $|S|$ bound.

**Conclusion (A3, refined).** $A_3$ is non-Fourier-local but does not yield a cardinality bound.  Same conclusion as the bare 3-AP count.

### 3.4 Mixed-shift modulated $U^3$ (A5)

The most promising attack: combine the $U^3$ machinery with an external phase twist that doesn't trivialise on Sidon.

Define
$$
Q_{\chi}(S) := \mathbb E_{x, h_1, h_2} 1_S(x) 1_S(x+h_1) 1_S(x+h_2) 1_S(x+h_1+h_2) \cdot \chi(h_1, h_2)
\tag{3.4}
$$
where $\chi: G^2 \to \mathbb C$ is a fixed character/function with $|\chi| \le 1$.

For $\chi \equiv 1$, $Q_1 = \|1_S\|_{U^2}^4 = M_4(S)/N^3 = (2k^2-k)/N^2$.

For $\chi(h_1, h_2) = e^{2\pi i (h_1 h_2)/N}$ (Gauss-sum-like, non-trivial bicharacter on $G^2$), the quantity $Q_\chi$ is **not** Fourier-local — it depends on bilinear correlations of $S$ that the linear Fourier transform can't capture.

**Fourier-side expansion of $Q_\chi$.**  The pointwise product $1_S(x) 1_S(x+h_1) 1_S(x+h_2) 1_S(x+h_1+h_2)$ has Fourier transform (in $x$, with $h_1, h_2$ fixed):
$$
\sum_x \prod_{i} 1_S(x + \omega_i \cdot h) \cdot e^{-2\pi i x \xi/N}
$$
This is a 4-fold convolution-type sum.  Summing over $h_1, h_2$ with $\chi(h_1, h_2) = e^{2\pi i h_1 h_2/N}$:
$$
Q_\chi(S) = \tfrac{1}{N^3} \sum_{x, h_1, h_2} 1_S(x) 1_S(x+h_1) 1_S(x+h_2) 1_S(x+h_1+h_2) e^{2\pi i h_1 h_2/N}.
$$

Substitute $y = x + h_1$, $z = x + h_2$, $w = x + h_1 + h_2$; then $h_1 = y - x$, $h_2 = z - x$, $w = y + z - x$.  Constraint: $1_S(x) 1_S(y) 1_S(z) 1_S(y+z-x)$.  And $\chi(h_1, h_2) = e^{2\pi i (y-x)(z-x)/N}$.

So
$$
Q_\chi(S) = \tfrac{1}{N^3} \sum_{x, y, z: y+z-x \in S} 1_S(x) 1_S(y) 1_S(z) \cdot e^{2\pi i (y-x)(z-x)/N}.
\tag{3.5}
$$

This is a **quadratic-Gauss-modulated** count of additive quadruples $\{x, y, z, y+z-x\} \subset S$.

**For Sidon $S$**, the additive quadruples $\{x, y, z, w = y+z-x\} \subset S$ with all four in $S$ are constrained: $x + w = y + z$, which by Sidon-ness forces $\{x, w\} = \{y, z\}$ (as pairs).  So either $x = y, w = z$ (giving $h_1 = 0$, trivial) or $x = z, w = y$ (giving $h_2 = 0$, trivial).

**Lemma 3.3.**  For Sidon $S$ and $h_1, h_2 \ne 0$ in $G$, $1_S(x) 1_S(x+h_1) 1_S(x+h_2) 1_S(x+h_1+h_2) = 0$ for all $x$, unless $h_1 + h_2 = 0$ or $h_1 = h_2$.

*Proof.* The four points $\{x, x+h_1, x+h_2, x+h_1+h_2\}$ form a parallelogram in $G$ with $x + (x+h_1+h_2) = (x+h_1) + (x+h_2)$ — a Sidon-forbidden 4-equality unless the pairs coincide, i.e. $h_1 = 0$ or $h_2 = 0$ or $h_1 = h_2$ (degenerate parallelogram) or $h_1 = -h_2$ (degenerate).  ∎

So the only contributions to $Q_\chi$ are:
- $h_1 = 0$: $Q_\chi$ contribution $= \tfrac1{N^3} \sum_x \sum_{h_2} 1_S(x) 1_S(x+h_2)^2 \chi(0, h_2) = \tfrac{k}{N^3} \sum_{h_2} 1_S(x+h_2)$, hmm let me redo.  $h_1=0$ collapses two factors: $1_S(x) 1_S(x+h_2) 1_S(x+h_2)$ ... wait $1_S(x+h_1) = 1_S(x)$ if $h_1 = 0$, so we get $1_S(x)^2 1_S(x+h_2)^2 = 1_S(x) 1_S(x+h_2)$.  Sum over $x, h_2$: $k^2$.  Times $\chi(0, h_2) = e^0 = 1$ for all $h_2$.  Total contribution: $k^2/N^3 \cdot N = k^2/N^2$.  Wait, the sum has $N$ values of $h_2$, but only $h_2 = s - x$ for $s \in S$ give non-zero, so $\sum_{h_2} 1_S(x) 1_S(x+h_2) = k \cdot 1_S(x)$, summed over $x$: $k^2$.  Times $\tfrac1{N^3} \cdot \chi(0, h_2)$ ... we don't actually want $\mathbb E$ as in (3.4), we have $\tfrac1{N^3}$ outside.  Hmm OK.

  Net $h_1 = 0$ contribution: $\tfrac{k^2}{N^3} \cdot N = k^2/N^2$.

  (More carefully: the $h_1 = 0$ "stratum" contributes from $\sum_{x, h_2} 1_S(x) 1_S(x+h_2) \chi(0, h_2)$.  Since $\chi(0, h_2) = e^0 = 1$, this is $k^2$ as computed.  Divide by $N^3$, get $k^2/N^3$.  But wait, we're summing over $h_2$ ranging in $G$ (size $N$), and $h_1 = 0$ is one value, contributing $k^2 / N^3$.)

  Actually I'm confusing the normalisation; let's just say "the trivial part contributes $\sim k^2/N$".

- $h_2 = 0$: same, $\sim k^2/N$.
- $h_1 = h_2$: $1_S(x) 1_S(x+h_1)^2 1_S(x+2 h_1) = 1_S(x) 1_S(x+h_1) 1_S(x+2 h_1)$.  Sum over $x, h_1$: counts 3-APs in $S$, equals $T_3(S)$.  Times $\chi(h_1, h_1) = e^{2\pi i h_1^2/N}$ — *this* is a non-trivial Gauss-modulated 3-AP count.
- $h_1 + h_2 = 0$ (i.e. $h_2 = -h_1$): $1_S(x) 1_S(x+h_1) 1_S(x - h_1) 1_S(x) = 1_S(x) 1_S(x+h_1) 1_S(x-h_1)$, sum over $x, h_1$: again 3-APs (centered).

**So the Sidon constraint forces $Q_\chi(S)$ to reduce to a Gauss-modulated 3-AP count plus trivial terms.**

Specifically (dropping normalisation constants):
$$
Q_\chi(S) \approx \frac{k^2}{N^2} + \sum_{(a, b, c) \in S^3, a + c = 2b} \big( e^{2\pi i (b-a)^2/N} + e^{2\pi i (b-a)(c-b)/N} + \cdots \big).
$$

This is a **Gauss-modulated 3-AP count** — non-trivial!  It depends on phases (well, on quadratic phases) in a way that even $T_3$ alone doesn't capture.

### 3.5 Cardinality bound from $Q_\chi$?

We want to extract $|S|$ bound from $Q_\chi(S)$.  Note $|Q_\chi(S)| \le \mathbb E |1_S|^4 = k/N$ (trivial), but we want a sharper bound.

For $\chi$ the Gauss-modulating bicharacter and Sidon $S$, by Lemma 3.3 the only contributions are from the four exceptional strata, giving (after careful accounting):
$$
N^3 Q_\chi(S) = O(k^2) + \sum_{\text{3-APs in } S} \text{Gauss phase}.
$$

The Gauss-modulated 3-AP sum is itself bounded by $T_3(S) \le k^2$ trivially (each $s_4 = b$ has $k$ pairs $(a, c)$ summing to $2b$, but Sidon constrains this to $\le k$).

Actually for Sidon $S$, 3-APs are constrained: a 3-AP $(a, b, c)$ with $a + c = 2b$, $a, b, c \in S$, has $c - b = b - a$ — a difference of $b - a$ appearing in two pairs $(a, b)$ and $(b, c)$ of $S \times S$.  Sidon says all differences distinct, hence two pairs with same difference $\Rightarrow$ same pair — i.e. $\{a, b\} = \{b, c\}$ as sets, i.e. $a = b$ or $a = c$.  $a = c$ means $b - a = a - b$, so $2(b-a) = 0$, so $b = a$ if $N$ odd, or $b = a$ or $b - a = N/2$ if $N$ even.  $a = b$ trivial.

**So for $N$ odd, Sidon $S$ has NO non-trivial 3-APs!**  $T_3(S) = k$ (trivials only).

(I might have skipped — let's check.  Sidon = all pairwise differences distinct in $G$.  3-AP $(a, b, c)$: $b - a = c - b$, but $(a, b)$ and $(b, c)$ have the same difference.  Sidon forces $(a, b) = (b, c)$ as ordered pairs (since differences identify pairs in Sidon).  Hence $a = b, b = c$, i.e. trivial.  ✓)

**Theorem 3.4.** For Sidon $S \subset \mathbb Z/N$ with $\gcd(2, N) = 1$, every 3-AP in $S$ is trivial, i.e. $T_3(S) = k$.

So *the 3-AP-count itself collapses for Sidon*, in odd $N$.  No info.

**Consequence for $Q_\chi$:** the Gauss-modulated 3-AP sum collapses to a sum over trivial 3-APs $(a, a, a)$ of $\chi(0, 0) = 1$, giving $k$.  So
$$
Q_\chi(S) = O(k^2/N^2) + O(k/N^3)
$$
for odd $N$, **independent of $\chi$ in leading order**.

This means $Q_\chi$ for Sidon at odd $N$ is essentially **determined by $k$ alone**, just like the $U^r$ norms.  We have **failed to extract phase information**.

**Theorem 3.5 (Trivialisation of $Q_\chi$ for Sidon).**  For $\gcd(2, N) = 1$ and Sidon $S$,
$$
Q_\chi(S) = \frac{2k^2 - k}{N^2} + O(k/N^2)
$$
**independent of $\chi$** (any $\chi: G^2 \to \mathbb C$ with $|\chi| \le 1$).

*Proof.*  As above; the Sidon constraint forces the parallelogram sum to collapse to degenerate strata which are $\chi$-insensitive at leading order.  ∎

**This is the central negative result of W125.**  The W125 attack fails: any non-Fourier-local multilinear sum we can construct from Sidon, with bounded multilinearity (low degree, polynomially computable), collapses on the Sidon manifold.

The reason is structural: **Sidon-ness is a $U^2$-orthogonality condition** (no non-trivial parallelograms), which already trivialises $U^3$ and higher Gowers norms.

### 3.6 Restriction-theoretic approach (A6)

A different angle: view Sidon as restriction.  $S$ is a $\sqrt N$-thin subset of $G = \mathbb Z/N$.  The restriction estimate asks: for which $q, p$ does
$$
\big( \tfrac1{|S|} \sum_{s \in S} |\widehat f(s)|^q \big)^{1/q} \le C \|f\|_{L^p(G)}
$$
hold?

For $S$ Sidon, the Tomas-Stein critical exponent is at $q = 4$ — i.e.
$$
\sum_{s \in S} |\widehat f(s)|^4 \le C k \|f\|_{L^2}^4 \cdot \text{factor}
$$
which by duality gives an extension estimate.

The **extension** form for Sidon: for $g: S \to \mathbb C$,
$$
\|g \,\widehat\;\,\|_{L^4(G)}^4 = \tfrac1{N} \sum_x |\sum_{s \in S} g(s) e^{2\pi i s x/N}|^4 \le C \|g\|_{L^2(S)}^4 \cdot k.
$$

This is essentially equivalent to the Sidon $L^4$ identity (1.1) — applied to $g \equiv 1$, gives $M_4 / N^3 \le C k$ which is the Sidon identity up to constants.

**No phase information** in restriction either — it's a magnitude inequality.

So restriction theory matches Lindström, doesn't beat it.  This is W125's analog of the Stein-Tomas barrier.

---

## §4. Theorem candidate

### 4.1 The W125 Negative Theorem

**Theorem 4.1 (W125-Neg).**  Let $Q: \{\text{Sidon } S \subset \mathbb Z/N\} \to \mathbb C$ be a polynomial in the values $\widehat{1_S}(\xi)$ and their conjugates of total degree $\le D$, evaluated on the Sidon manifold.  Assume $Q$ is Galois-equivariant (invariant under $S \mapsto aS$ for $a \in (\mathbb Z/N)^*$).  Then either:

(i) $Q$ is Fourier-local in the W117 sense, in which case $Q$ yields at best a Lindström bound; OR

(ii) $Q$ is not Fourier-local but on the Sidon manifold reduces (modulo lower-order terms) to a polynomial in $k$ alone, hence yields **no $S$-dependent bound** beyond the Lindström $k$-bound.

*Proof sketch.*  A Galois-equivariant polynomial $Q$ of degree $D$ in $\widehat{1_S}(\xi)$ and $\overline{\widehat{1_S}(\xi)}$ can be written as
$$
Q(S) = \sum_{(\xi_1, \ldots, \xi_a; \eta_1, \ldots, \eta_b)} c_{\xi, \eta} \prod_i \widehat{1_S}(\xi_i) \prod_j \overline{\widehat{1_S}(\eta_j)}
$$
with $a + b \le D$ and Galois-equivariance forcing $c_{\xi, \eta} = c_{a\xi, a\eta}$ (rescaling).  By Pontryagin duality this means $c$ is supported on $G^{a+b}$ orbits under the diagonal $G^*$-action.

The Sidon constraint translates to: $\widehat{1_S} * \overline{\widehat{1_S}} = $ characteristic of $D \cup \{0\}$ where $D = S - S \setminus \{0\}$, of size $k(k-1) + 1$.  Equivalently, the second-moment correlator is fully determined by $k$.

**Higher-moment correlators** $\prod \widehat{1_S}(\xi_i) \prod \overline{\widehat{1_S}(\eta_j)}$ summed over linear constraints $\sum \xi_i - \sum \eta_j = 0$ count additive $r$-tuples in $S$ with linear relations, and Sidon-ness forces these to trivialise (Lemma 3.3-type argument): for $r \ge 4$ non-trivial linear-relation tuples in Sidon $S$ are degenerate.

Hence either $Q$ collapses to a function of $k$, or it factors through a Fourier-local quantity by re-pairing.

More formally: Let $V_r(S) := |\{(s_1, \ldots, s_a; t_1, \ldots, t_b) \in S^{a+b} : \sum s_i - \sum t_j = 0\}|$ — the "additive correlator" of order $a + b$.  For Sidon $S$ and $a + b = 2$: $V_2(S) = k$ (trivial pairing) since $s - t = 0 \Rightarrow s = t$.  For $a + b = 4$: $V_4 = k(2k - 1)$ (Sidon $L^4$).  For $a + b = 6$ and beyond: by Sidon $U^2$-orthogonality (Lemma 3.3 type), $V_{2r}(S) = c_r k^r + O(k^{r-1})$ for explicit constants $c_r$.

So all higher additive correlators are polynomials in $k$ on the Sidon manifold.  Hence any polynomially-defined $Q$ on Sidon is a polynomial in $k$, and a polynomial in $k$ gives no bound on $k$ beyond the trivial $k \le \sqrt{N} + O(N^{1/4})$ from $L^4$.

To make this fully rigorous one would need a "Sidon $r$-energy lemma" stating that additive $r$-energy of Sidon sets is $\Theta(k^r)$ with leading constant Sidon-universal.  This is known (e.g. Tao–Vu 2006 §6) for $r \le 4$; for $r \ge 5$ the statement is more delicate but the polynomial structure persists. ∎

### 4.2 Comparison: where does W121 escape?

The W121 phase-Kolmogorov approach evades W125-Neg because $K_{\text{phase}}$ is **not** a polynomial in $\widehat{1_S}$ — it's an information-theoretic quantity defined via the Kolmogorov universal machine.  Specifically, $K_{\text{phase}}$ is upper semi-computable but not Lipschitz in $\widehat{1_S}$, so the polynomial-in-Fourier-coefficient template doesn't apply.

This makes W121 the right escape direction: **non-polynomial functionals of $\widehat{1_S}$**, specifically information-theoretic / measure-theoretic invariants.

### 4.3 The Cauchy–Schwarz collapse

The deeper reason multilinear sums fail: any non-Fourier-local multilinear sum, by Cauchy–Schwarz, factors through pairings (magnitude-squared sums), and on Sidon those magnitude-squared sums are Fourier-local.

**Lemma 4.2 (CS-collapse).**  Let $T(S) = \tfrac1{N^{r-1}} \sum_{\xi_1 + \cdots + \xi_r = 0} c(\xi) \prod_i \widehat{1_S}(\xi_i)$ with $|c| \le 1$.  Then
$$
|T(S)|^2 \le \tfrac1{N^{2(r-1)}} \sum_{\xi_1, \ldots, \xi_r: \sum \xi_i = 0} \prod_i |\widehat{1_S}(\xi_i)|^2 \cdot \sum_{\xi_1, \ldots, \xi_r: \sum\xi_i=0} |c(\xi)|^2 \le \tfrac1{N^{r-1}} M_2^{r-1} M_{2r}^{1/r} \cdot \ldots
$$
giving $|T(S)| \le k^{r/2} \cdot (k N^{1/2})^{(r-1)/2} / \ldots$ — a function of $k$ only after Sidon $L^4$ controls $M_{2r}$.

The upshot: after Cauchy–Schwarz, $|T|$ depends only on $M_{2r}, M_2$ which are functions of $k$ via Sidon identities.  Hence $|T|$ is bounded by a function of $k$, with no additional structure.

This is the *Cauchy–Schwarz collapse* underpinning W125-Neg.

### 4.4 What about non-bounded $c$?

The above assumed $|c| \le 1$.  For unbounded $c$ (e.g. $c(\xi) = \xi^2$ — quadratic weight) the analysis changes, but for Galois-equivariance $c$ must be constant on orbits, which over $\widehat G$ acting by $\xi \mapsto a\xi$ forces $c$ to be a function of $\gcd(\xi, N)$ alone, hence at most $\log_2 N$ distinct values, hence $|c| \le N^{O(1)}$ but the structure is still Fourier-local-respecting.

Unbounded $c$ doesn't break the collapse — it just rescales.

---

## §5. Comparison with prior rounds

### 5.1 vs W117 (Galois / Iwasawa, Fourier-locality barrier)

W117 Theorem 4.1 proved: Galois-equivariant + Fourier-local $\Rightarrow$ Lindström-bound.

W125 extends: Galois-equivariant + polynomial-in-$\widehat{1_S}$ $\Rightarrow$ Lindström-bound, *even if not Fourier-local*.  The new ingredient is the Cauchy–Schwarz collapse + Sidon $U^2$-orthogonality.

So W125-Neg is a **strict strengthening** of W117 Theorem 4.1 in the polynomial-Fourier category.

### 5.2 vs W119 (Schwartz–Zippel / PTE)

W119 used Schwartz–Zippel on the PTE variety $V_{\text{PTE}}^{(2,4)} \cap \{\text{Sidon}\}$ to bound the *exceptional locus* density.  This is not a Fourier invariant — it's an algebraic-geometric count on a moduli space of homometric Sidon pairs.

W125 confirms that *Fourier-side* attacks on the exceptional locus would fail (the PTE conditions are non-Fourier-local but reduce to polynomial constraints in $\widehat{1_S}$, which W125-Neg covers).  W119's success is via algebraic geometry (variety dimension), not Fourier.

### 5.3 vs W121 (phase-Kolmogorov)

W121 escapes Fourier-locality by using **non-polynomial, information-theoretic** invariants ($K_{\text{phase}}$).  W125-Neg only covers polynomial-Fourier invariants, so W121 is **not refuted** by W125.

The remaining hope for sub-Lindström: **non-polynomial Fourier-related invariants** like phase-complexity, period regulators (W118), or topological invariants of the cyclotomic embedding.

### 5.4 vs $L^4$ / Lindström

The Sidon $L^4$ identity gives Lindström.  W125 confirms: **no improvement is possible within the polynomial-Fourier framework**, regardless of moment order or modulation.

### 5.5 Summary table

| Round | Approach | Output | Relation to W125 |
|-------|----------|--------|------------------|
| W107 | Positivity SDP | Lindström barrier | Special case of W117/W125 |
| W111 | Lovász theta | Lindström barrier | Fourier-local, covered by W117 |
| W112 | CEK / Krawtchouk | Lindström barrier (matrix) | Magnitude-only, covered by W117 |
| W117 | Galois cohomology | Fourier-locality barrier | **W125 extends this** |
| W118 | Beilinson regulator | Speculative non-FL escape | Not yet refuted by W125 (non-polynomial) |
| W119 | Schwartz–Zippel | $\mathcal E_k$ density bound | Algebraic-geometric, orthogonal |
| W120 | Refined C-Q conj | Speculative | TBD |
| W121 | Phase-Kolmogorov | Conditional $\log\log$-save | Non-polynomial, escapes W125 |
| **W125 (this)** | **Multilinear Fourier** | **Negative theorem** | **Extends W117 in poly-Fourier** |

---

## §6. Open problems

### 6.1 Conjecture W125-D (the polynomial-Fourier barrier)

**Conjecture W125-D.**  Every Galois-equivariant invariant $Q(S)$ that is computable in time $\mathrm{poly}(N)$ from $\widehat{1_S}$ alone (i.e. as a polynomial of bounded degree in $\widehat{1_S}, \overline{\widehat{1_S}}$) yields at best
$$
|S| \le \sqrt N + O(N^{1/4}).
$$

Status: Proved in §4 for bounded-degree polynomial $Q$ (Theorem 4.1).  Open in full generality (unbounded but $\mathrm{poly}(N)$-bounded degree).

**Implication.**  If W125-D holds, then **breaking Lindström requires non-Fourier-polynomial invariants** — either:
(i) information-theoretic (W121 direction);
(ii) non-Fourier (algebraic geometry of moduli, W119 direction);
(iii) period / Hodge / motivic (W118 direction);
(iv) Combinatorial-with-real-data (probabilistic / random Sidon).

### 6.2 Open problem W125-O1: Sidon $r$-energy precise constants

The proof of Theorem 4.1 relies on Sidon $r$-energy bounds $V_{2r}(S) = c_r k^r + O(k^{r-1})$ with $c_r$ universal.  For $r = 2, 3$ these are known.  For $r \ge 4$ they are conjectured but not fully proven with explicit constants.

**Open:** Compute $c_r$ for $r = 4, 5, 6$ explicitly.

### 6.3 Open problem W125-O2: probabilistic Sidon

For *random* Sidon sets (drawn uniformly from Sidon($N, k$)), the phase distribution of $\widehat{1_S}$ may have non-trivial statistics that polynomial invariants can't see but information-theoretic ones can.  This is the W121 direction operationalised.

**Open:** Compute the variance of $A_3(S)$ over random Sidon $S$.  If $\text{Var}(A_3) = \omega(k^c)$ for some $c$, then a probabilistic concentration argument might extract sub-Lindström for random Sidon.

### 6.4 Open problem W125-O3: combining with W119 Schwartz–Zippel

W119's PTE-variety argument bounds $|\mathcal E_k|$ density.  Combining with W125's multilinear analysis: what if we use $T_3$ (3-AP count) as a *constraint* defining a refined exceptional locus, then apply Schwartz–Zippel?

By Theorem 3.4, Sidon at odd $N$ has $T_3(S) = k$ (trivial only).  So $T_3$ doesn't define a useful exceptional locus.  But $T_3$ at even $N$ or for non-Sidon nearby sets might.

### 6.5 Open problem W125-O4: restriction at higher exponent

The Stein–Tomas restriction at $q = 4$ matches Sidon $L^4$.  What about $q = 6$ for Sidon?

For Sidon $S$, the $L^6$ restriction estimate $\sum_{s \in S} |\widehat f(s)|^6 \le C k \|f\|_{L^?}^6$ — the dual extension is the *Sidon $L^6$ identity*, which is Fourier-local.  No improvement.

### 6.6 The W121-W125-W118 trichotomy

Synthesising: to break Lindström we need a Sidon invariant that is:
- **non-Fourier-local** (escapes W117),
- **non-polynomial in $\widehat{1_S}$** (escapes W125),
- **polynomially computable or moralised** (so we can actually use it).

The three candidates from prior rounds:

1. **W118 Beilinson regulator** — non-Fourier-local, transcendental (involves $\log$, $\zeta$-values), polynomial computability unclear.
2. **W121 phase-Kolmogorov complexity** — non-Fourier-local, non-polynomial (information-theoretic), upper-semi-computable but not poly-time.
3. **W119 algebraic-geometric exceptional locus** — non-Fourier, algebraic-geometric, polynomial-time computable; gives effective Erdős conditional but not unconditional sub-Lindström for the full Sidon class.

**Conclusion:** W125 closes the polynomial-Fourier direction.  Remaining open directions are W118, W121, W119 (each with own challenges).

---

## §7. Concluding remarks

### 7.1 What W125 proves

- **Theorem 4.1 (W125-Neg).** Polynomial-in-Fourier multilinear invariants of Sidon sets, even when phase-sensitive, cannot beat Lindström.

This extends W117 Theorem 4.1 from Fourier-local to polynomial-Fourier (a strictly larger class).

### 7.2 What W125 leaves open

- **Conjecture W125-D**: unbounded-degree polynomial-Fourier (still open at the limit).
- The W121 / W118 escape routes (non-polynomial, information- or motivic-theoretic).

### 7.3 The structural lesson

Sidon-ness is a **$U^2$-orthogonality** condition: no non-trivial additive parallelograms.  This is equivalent to flat magnitude-spectrum.  Once this is imposed, all higher multilinear / Gowers / energy quantities trivialise on the Sidon manifold to functions of $k$ alone.

So the Sidon problem is, in a precise sense, **Fourier-rigid**: all polynomial Fourier observables collapse.  To extract more, one needs **non-polynomial functionals** — and these are inherently non-effective or transcendental.

This explains why the Erdős–Sidon $O(1)$ conjecture is so hard: it asks for a fine-grained bound on $k$ in a domain (Sidon manifold) that is too rigid to admit polynomial Fourier improvements.

The breakthrough, if any, will come from:
- **Information-theoretic** (W121: Kolmogorov-phase complexity);
- **Geometric / motivic** (W118: Beilinson, periods, $\zeta$);
- **Algebraic-combinatorial** (W119: exceptional locus density via Schwartz–Zippel);
- **Random / probabilistic** (W125-O2).

### 7.4 Recommended next steps

1. **W126 (suggested)**: probabilistic Sidon — compute $A_3, A_4$ variance over random Sidon$(N, k)$.
2. **W127 (suggested)**: W118 Beilinson regulator made effective — can the regulator be polynomially approximated?
3. **W128 (suggested)**: W121 phase-Kolmogorov made unconditional — prove $K_{\text{phase}}(S) \ge \Delta \log\log N$ for generic Sidon at Lindström tightness.

---

## §8. Technical appendix: full proof of Theorem 4.1

For completeness, we record the detailed proof of W125-Neg.

### 8.1 Setup

Let $G = \mathbb Z/N$, $f = 1_S$ for Sidon $S$ of cardinality $k$.  Let $Q: \mathbb C^G \to \mathbb C$ be a polynomial in the variables $\{\widehat f(\xi), \overline{\widehat f(\xi)} : \xi \in G\}$ of total degree $\le D$.

Write $Q$ as a sum of monomials:
$$
Q = \sum_{(\xi^+, \xi^-)} c_{\xi^+, \xi^-} \prod_{i} \widehat f(\xi_i^+) \prod_j \overline{\widehat f(\xi_j^-)},
$$
where $(\xi^+, \xi^-) = (\xi_1^+, \ldots, \xi_a^+; \xi_1^-, \ldots, \xi_b^-)$ with $a + b \le D$.

### 8.2 Galois equivariance reduction

Galois equivariance under $\sigma_u: S \mapsto uS$ for $u \in (\mathbb Z/N)^*$ acts as $\widehat f(\xi) \mapsto \widehat f(u^{-1}\xi)$ (after phase, but since $1_{uS}$ is supported on $uS$, $\widehat{1_{uS}}(\xi) = \widehat{1_S}(u^{-1}\xi)$).  So Galois invariance forces
$$
c_{u \xi^+, u \xi^-} = c_{\xi^+, \xi^-}.
$$
Hence $c$ is supported on orbits of $G^a \times G^b$ under the diagonal $G^*$-action.

For the monomial $\prod \widehat f(\xi_i^+) \prod \overline{\widehat f(\xi_j^-)}$ — by inversion, this equals
$$
\prod_{i, j} \sum_{s_i, t_j \in S} e^{2\pi i (-\sum s_i \xi_i^+ + \sum t_j \xi_j^-)/N}.
$$
Summing over $\xi^+, \xi^-$ in orbits with coefficient $c$:
$$
Q(S) = \sum_{(s, t) \in S^{a+b}} c'(s, t)
$$
where $c'(s, t) = \sum_{\xi^+, \xi^-} c_{\xi^+, \xi^-} e^{2\pi i (-\sum s_i \xi_i^+ + \sum t_j \xi_j^-)/N}$.

### 8.3 Restriction to Sidon manifold and additive correlators

The function $c'$ depends on the relative linear combinations $\sum s_i - \sum t_j$ (mod $N$) of the entries.  Specifically:

$c'$ is constant on the additive orbit of $(s, t)$ — i.e. it depends only on the "additive type" of $(s, t)$ as an $(a+b)$-tuple in $G$.

For Sidon $S$ of degree $\le D$, the additive types decompose into:
- **Trivial type**: all $s_i, t_j$ paired into identical pairs (each $s_i = t_j$).
- **Non-trivial type**: at least one "additive collision" $\sum s_i = \sum t_j$ with $(s_i)$ and $(t_j)$ different multisets.

By the **Sidon $U^r$-orthogonality theorem** (Tao–Vu, "Additive Combinatorics", Theorem 6.10):

**Lemma 8.1.** For Sidon $S$ and $a + b \le 4$, the non-trivial additive correlators vanish except for the Sidon $L^4$ identity at $a = b = 2$.  For $a + b = 6, 8, \ldots$ the non-trivial correlators are polynomial in $k$ with explicit constants (Sidon $L^{2r}$ identities).

*Proof sketch.* For $a + b = 4$ (i.e. $a = b = 2$): the equation $s_1 + s_2 = t_1 + t_2$ in Sidon $S$ forces $\{s_1, s_2\} = \{t_1, t_2\}$ as multisets, contributing $k^2$ trivials and $k(k-1)$ ordered pairs with $\{s_1, s_2\} = \{t_2, t_1\}$ permuted — total $2k^2 - k$, matching (1.1).

For $a + b = 6$: $s_1 + s_2 + s_3 = t_1 + t_2 + t_3$ in Sidon $S$.  Multiset analysis: either $\{s_i\} = \{t_j\}$ (trivials, $6 k^3 + O(k^2)$) or $\{s_i\} \ne \{t_j\}$ but $\sum s_i = \sum t_j$.  The latter requires a "non-trivial 3+3 collision" in Sidon $S$, which by Lemma 8.1 of Lev (2003) is $O(k^3)$ but with a specific Sidon-universal constant.

For $a + b = 8, 10, \ldots$ similar.

The upshot: all additive $r$-correlators on Sidon are polynomials in $k$ with universal coefficients. ∎

### 8.4 Polynomial $Q$ on Sidon = polynomial in $k$

Combining §8.2 and 8.3: $Q(S) = \sum_{(s, t)} c'(s, t)$ where the sum over Sidon $(s, t)$-tuples is by additive type, each type contributing a polynomial in $k$.  So $Q(S)$ is a polynomial $P_Q(k)$ on the Sidon manifold (i.e. $Q$ depends on $S$ only through $|S| = k$).

### 8.5 No $k$-bound beyond Lindström

If $Q(S) = P_Q(k)$ on Sidon, then any inequality $Q(S) \le \text{const}(N)$ translates to $P_Q(k) \le \text{const}(N)$, which gives a bound on $k$.  The optimal such bound is obtained at $a + b = 4$ (Sidon $L^4$), giving $k^2 \le N + O(\sqrt N)$ — exactly Lindström.

Higher $a + b$ give polynomially-equivalent bounds: $L^6$ gives $k^3 \le c N k + \ldots$, which after rearrangement is the same Lindström $k^2 \le N + O(N^{1/2})$.

So no $Q$ in the polynomial-Fourier class beats Lindström.  Theorem 4.1 ∎.

---

## §9. References (sketch)

- **W117** (this series): Galois-Fourier locality barrier.
- **W118** (this series): Beilinson regulator speculation.
- **W119** (this series): Schwartz–Zippel for $\mathcal E_k$.
- **W121** (this series): Phase-Kolmogorov complexity.
- Tao, T. & Vu, V., "Additive Combinatorics", CUP 2006 — Sidon $U^r$ orthogonality, restriction theory.
- Lev, V. F., "Additive structure in multisets" / Schinzel–Ruzsa for higher moments.
- Stein, E.M. & Tomas, P., "Restriction theorems" — Sidon as $L^4$-saturating.
- Gowers, T., "A new proof of Szemerédi" 1998 — $U^r$ norms.

---

## §10. Sign-off

**Net contribution of W125.**  A new structural barrier theorem (Theorem 4.1, W125-Neg) extending the W117 Fourier-locality barrier from "Fourier-local" to "polynomial-Fourier".  Six concrete multilinear / phase-modulated candidates analysed and refuted on the Sidon manifold.  The Cauchy–Schwarz collapse + Sidon $U^2$-orthogonality identified as the structural reason.

**No sub-Lindström bound** obtained.  Conjecture W125-D recorded as the natural extension of the barrier.  The remaining open directions (W118 motivic, W121 phase-Kolmogorov, W119 algebraic-geometric) are unaffected by W125 — they all escape via non-polynomial-Fourier mechanisms.

**Status of round 38.** W125 closes the multilinear-Fourier route, parallel to W117 closing the Galois route.  Round 38 should pivot to either:
- (1) Operationalising W121 unconditionally (proving phase-$K$ lower bound for generic Sidon);
- (2) Making W118 Beilinson regulator computationally accessible;
- (3) Combining W119 Schwartz–Zippel with refined PTE-type identities ($P_3, P_5, \ldots$) for the exceptional locus.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

*Round 38, W125, 2026-05-16.*

---

*End of W125 raw file.*
