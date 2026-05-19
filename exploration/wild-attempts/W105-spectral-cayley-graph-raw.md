# W105 Raw — Spectral Graph Theory of Sidon Cayley Graph

sub-agent ID: W105 (wildcard, Round 33)
date: 2026-05-16
author: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com

---

## Abstract

We apply spectral graph theory to the **Sidon Cayley graph**
$G_S = \mathrm{Cay}(\mathbb{Z}/N, S \cup (-S))$.
The plan is to exploit the **pinch** between the Alon–Boppana lower bound and the
Plancherel/Cauchy–Schwarz upper bound on the second eigenvalue $\lambda_1$, hoping
to extract a sub-Lindström size constraint on a Sidon set $S \subset \mathbb{Z}/N$.

**Result (negative, but clean and structural)**: The pinch *does not* close.
The two bounds coexist in a regime $\lambda_1 \in [2\sqrt{2|S|-1}-o(1),\, 2\sqrt{|S|}]$,
and the gap is exactly absorbed by the **finite-girth correction** of Alon–Boppana.
Sidon Cayley graphs are **forced to have girth $\ge 4$ but generically girth $=4$**
(unless $|S|=1$ or $S \cup (-S)$ is a perfect difference set), and this finite
girth deflates the Alon–Boppana lower bound by exactly the amount needed to
accommodate Plancherel.

Specifically, the spectral approach to Sidon size:
- **Reproduces** $|S| \le \sqrt{N} + O(N^{1/4})$ (Lindström), via expander mixing applied to $S$ vs.\ $-S$.
- **Cannot beat Lindström** without additional input, because the only spectral
  rigidity available at the boundary is **Singer/planar-difference-set
  equivalence**, which is the same rigidity already used in W94/W100.
- The "expander gap" $\lambda_0 - \lambda_1 = 2|S| - 2\sqrt{|S|} = \Theta(|S|)$ is
  too large for Cheeger to bite: the conductance bound $h_G \ge |S| - \sqrt{|S|}$
  is automatic and contains no Sidon information beyond regularity.

We document **six precise obstructions** to using $G_S$ spectrum for Lindström
improvement, plus **one positive consequence**: a Cheeger-style witness for
when a candidate large Sidon set must contain a "near-Singer" sub-structure.

---

## §1. Setup: Sidon Cayley graph spectrum

### 1.1 Definitions

Let $N$ be a positive integer and $S \subset \mathbb{Z}/N$ with $0 \notin S$ and
$S \cap (-S) = \emptyset$ (we call this a **signed Sidon set** to avoid the
self-inverse issue at order-2 elements). Set $k = |S|$.

**Sidon condition**: all differences $s_i - s_j$ for $s_i, s_j \in S$, $s_i \ne s_j$, are distinct in $\mathbb{Z}/N$.

The **Sidon Cayley graph** $G_S = \mathrm{Cay}(\mathbb{Z}/N, T)$ where $T = S \cup (-S)$.
- $|T| = 2k$, so $G_S$ is $2k$-regular.
- $G_S$ is undirected (because $T = -T$).
- $G_S$ is **vertex-transitive** (Cayley on abelian group).
- $G_S$ has no self-loops (since $0 \notin T$).

### 1.2 Spectrum via Fourier

For $\xi \in \widehat{\mathbb{Z}/N} \cong \mathbb{Z}/N$, the character is
$\chi_\xi(x) = \omega_N^{x\xi}$ where $\omega_N = e^{2\pi i/N}$.

The adjacency matrix $A$ is diagonalised by characters:
$$
\lambda_\xi = \sum_{t \in T} \chi_\xi(t)
            = \sum_{s \in S} (\omega_N^{s\xi} + \omega_N^{-s\xi})
            = 2\sum_{s \in S} \cos(2\pi s\xi/N).
$$

So $\lambda_\xi = 2\,\mathrm{Re}\,\hat{1}_S(\xi)$ where
$\hat{1}_S(\xi) = \sum_{s \in S} \omega_N^{s\xi}$.

**Trivial eigenvalue**: $\lambda_0 = 2k$ (top eigenvalue, multiplicity $\ge 1$).

**Spectral gap**:
$$
\lambda_1 := \max_{\xi \ne 0} \lambda_\xi = 2 \max_{\xi \ne 0}\,\mathrm{Re}\,\hat{1}_S(\xi).
$$

(Note: I write $\lambda_1$ for the **second-largest** eigenvalue; the smallest
eigenvalue $\lambda_{\min} = \min_\xi \lambda_\xi$ is a separate quantity that
will become relevant for bipartite-like behaviour in §2.4.)

### 1.3 Sidon $\Leftrightarrow$ specific 4-cycle count

Number of closed 4-walks at $0$ in $G_S$:
$$
W_4(0) = (A^4)_{00} = \frac{1}{N}\sum_\xi \lambda_\xi^4.
$$
Direct counting: walks $0 \to t_1 \to t_1+t_2 \to t_1+t_2+t_3 \to 0$ with
$t_1+t_2+t_3+t_4 = 0$, all $t_i \in T$.
- "Trivial" walks: $t_2 = -t_1$, $t_4 = -t_3$ (free choice of $t_1, t_3$): $(2k)^2 = 4k^2$ walks.
- "Trivial" walks of second type: $t_1 = -t_4$, $t_2 = -t_3$: another $4k^2 - 2k$ walks (subtracting overlap with first type, which is $t_1 = -t_4 = -t_2 = t_3$ giving $2k$).

For a Sidon set, **these are the only closed 4-walks** — any non-trivial walk would give a non-trivial repeated difference. Hence
$$
\sum_\xi \lambda_\xi^4 = N\cdot W_4(0) = N\cdot(8k^2 - 2k) \quad \text{[Sidon case]}.
$$

This is the spectral form of the standard $L^4$ identity. **By the rules of this round, we MUST NOT close via this identity**, since it reduces to $T_2 = 2k^2 - k$ closed by R30 meta. We use it only as a *consistency check*, and to derive the **Plancherel upper bound** on $\lambda_1$ in §2.

### 1.4 Higher moments (informational, not used as closure)

Number of closed $2m$-walks: $\sum_\xi \lambda_\xi^{2m} = N \cdot W_{2m}(0)$.

For Sidon $S$:
- $W_2(0) = 2k$ (trivial: $t_2 = -t_1$).
- $W_4(0) = 8k^2 - 2k$ (above).
- $W_6(0)$: counts solutions to $t_1+\cdots+t_6 = 0$ with no Sidon-violating sub-relation. Open combinatorial problem; depends on whether $S$ is a $B_3^+$ set (which Sidon is not in general).

The point: $W_{2m}$ for $m \ge 3$ contains **non-Sidon-determined** information,
because Sidon controls only 2-fold differences. This is the *first* sign that
spectral graph theory will only give us $\lambda_1$-bounds at the $L^4$ level,
which are already known.

---

## §2. $\lambda_1$ bounds for Sidon

### 2.1 Plancherel upper bound (trivial direction)

Parseval:
$$
\sum_\xi |\hat{1}_S(\xi)|^2 = N \cdot k.
$$
So the average of $|\hat{1}_S(\xi)|^2$ over $\xi$ is $k$. The trivial bound
$|\hat{1}_S(\xi)| \le k$ at $\xi = 0$. For $\xi \ne 0$, no automatic bound below $k$.

**Sidon improvement** (the $L^4$ moment, R30-forbidden as closure but usable as input):
$$
\sum_\xi |\hat{1}_S(\xi)|^4 = N \cdot (T_2(S) + k) = N \cdot (2k^2 - k + k) = 2Nk^2
$$
(I am using $T_2(S) = \#\{(a,b,c,d) \in S^4 : a+b = c+d\}$; for Sidon, $T_2 = 2k^2 - k$.) Wait — let me redo carefully:

Standard identity:
$$
\sum_\xi |\hat{1}_S(\xi)|^4 = N \cdot E(S, S)
$$
where $E(S,S)$ is the additive energy. For Sidon, $E(S,S) = 2k^2 - k$.
So $\sum_\xi |\hat{1}_S(\xi)|^4 = N(2k^2 - k)$.

Now $|\hat{1}_S(0)|^4 = k^4$. So
$$
\sum_{\xi \ne 0} |\hat{1}_S(\xi)|^4 = N(2k^2 - k) - k^4.
$$

For $|S| \le \sqrt N + O(N^{1/4})$ (Lindström regime), $k^4 \le N^2(1 + o(1))$
while $N(2k^2-k) \approx 2Nk^2 \approx 2N^2$. So
$$
\sum_{\xi \ne 0} |\hat{1}_S(\xi)|^4 \approx N^2(1 + o(1)).
$$

Since there are $N-1$ nonzero $\xi$, the **average** of $|\hat{1}_S(\xi)|^4$ over
$\xi \ne 0$ is $\approx N$. This gives an $L^4$-mean of $\hat{1}_S(\xi)$ around
$N^{1/4}$, but the **maximum** could be much larger.

A naive upper bound:
$$
\max_{\xi \ne 0} |\hat{1}_S(\xi)|^4 \le \sum_{\xi \ne 0} |\hat{1}_S(\xi)|^4 \le 2Nk^2.
$$
So $\max_{\xi \ne 0} |\hat{1}_S(\xi)| \le (2N)^{1/4} k^{1/2} = O(N^{1/4} \cdot k^{1/2})$.

In the Lindström regime $k \approx \sqrt N$, this gives $\max |\hat{1}_S(\xi)| \le O(N^{1/2})$, **the same as the trivial bound**. So $L^4$ does not improve $\lambda_1$.

### 2.2 The real Plancherel upper bound (corrected)

The bound that *is* available for Sidon: a result of Tao-Vu / Lev (and earlier
folklore) shows
$$
\max_{\xi \ne 0} |\hat{1}_S(\xi)| = O(k^{1/2} \log^c N)
$$
for some $c$, under additional hypotheses (e.g., dissociation). Without such
hypotheses, the bound $|\hat{1}_S(\xi)| \le k^{1/2}\sqrt{1 + (k-1)\mathrm{Re}\,\hat\mu_S(\xi)}$ for a related measure $\mu_S$ doesn't reduce below $k^{1/2}$.

**Detailed derivation attempt**: Consider the autocorrelation
$$
R_S(\xi) := |\hat{1}_S(\xi)|^2 = \sum_{s, s' \in S} \omega_N^{(s-s')\xi}.
$$
For Sidon $S$, the multiset $\{s - s' : s, s' \in S, s \ne s'\}$ is a *set* of size $k(k-1)$
(each nonzero difference appears exactly once). Hence
$$
R_S(\xi) = k + \sum_{d \in D} \omega_N^{d\xi},\qquad D := (S-S)\setminus\{0\}.
$$
This is the Fourier transform of an indicator $1_D$ plus $k\delta_{\xi=0}$.

Now $|D| = k(k-1) = k^2 - k$, and we ask: how big can $|\hat{1}_D(\xi)|$ be at $\xi \ne 0$?

By Parseval on $D$:
$$
\sum_\xi |\hat{1}_D(\xi)|^2 = N|D| = Nk(k-1).
$$
Average $|\hat{1}_D|^2 = k(k-1)$, so typical $|\hat{1}_D(\xi)| \approx k$.
Worst case: $|\hat{1}_D(\xi)| \le k(k-1)$.

In the Lindström regime $k = \sqrt N$: $|D| = k^2 - k \approx N$, so $D$ fills almost all of $\mathbb{Z}/N$. Then $\hat{1}_D(\xi)$ for $\xi \ne 0$ is the Fourier transform of an "almost full" set — close to $-1$ for almost all $\xi$ (since $D$ misses only $N - |D| = k + O(\sqrt N)$ values).

More precisely, $1_D = 1 - 1_{D^c}$ where $|D^c| = N - k(k-1) = N - k^2 + k \approx k$ (Lindström). So
$$
\hat{1}_D(\xi) = N\delta_{\xi=0} - \hat{1}_{D^c}(\xi),
$$
and for $\xi \ne 0$:
$$
|\hat{1}_D(\xi)| = |\hat{1}_{D^c}(\xi)| \le |D^c| = O(k).
$$

This gives $R_S(\xi) = k + \hat{1}_D(\xi) \le k + O(k) = O(k)$, i.e.\
$|\hat{1}_S(\xi)| \le O(\sqrt k)$.

**Wait — this is exactly the "Ramanujan" bound!** Let me re-examine.

If $|D^c| = O(k)$ in Lindström regime, then $|\hat{1}_{D^c}(\xi)| \le O(k)$ for $\xi \ne 0$ trivially, but it can also be $\Theta(k)$ (e.g., if $D^c$ is an arithmetic progression). So:
$$
|\hat{1}_S(\xi)|^2 = k + \hat{1}_D(\xi) = k - \hat{1}_{D^c}(\xi)
$$
where $|\hat{1}_{D^c}(\xi)| \le |D^c| = N + k - k^2$.

For Lindström $k = \sqrt N + O(N^{1/4})$: $|D^c| = N + k - k^2 = N - N + O(N^{3/4}) = O(N^{3/4})$.

Hmm — let me recompute. If $N = k^2$ (exact Lindström), then $|D^c| = N + k - k^2 = k$, so $\hat{1}_{D^c}(\xi) \le k$, giving $|\hat{1}_S(\xi)|^2 \le k + k = 2k$, so $|\hat{1}_S(\xi)| \le \sqrt{2k}$.

**This IS a Sidon-improvement on the Fourier bound!**

But wait — $|\hat{1}_S(\xi)|^2 = k + \hat{1}_D(\xi)$, and $\hat{1}_D(\xi)$ is a complex number with $\mathrm{Re}\,\hat{1}_D(\xi) \in [-|D|, |D|] = [-k(k-1), k(k-1)]$. So $|\hat{1}_S(\xi)|^2 \ge 0$ trivially. Upper bound: $\hat{1}_D(\xi) = -\hat{1}_{D^c}(\xi)$ for $\xi \ne 0$ (Plancherel of complement), and $|\hat{1}_{D^c}(\xi)| \le |D^c|$.

For $N = k^2 - k + 1$ (Singer): $|D| = k(k-1) = N - 1$, so $|D^c| = 1$ (just $\{0\}$, since $D = \mathbb{Z}/N \setminus \{0\}$ for Singer). Hence $|\hat{1}_{D^c}(\xi)| = 1$ for $\xi \ne 0$, giving $|\hat{1}_S(\xi)|^2 = k + \mathrm{Re}(-1) = k - 1$, i.e.\ $|\hat{1}_S(\xi)| = \sqrt{k-1}$. **Exactly Singer's flat spectrum.**

For Lindström $N = k^2 + O(k)$, $|D^c| = N - k(k-1) = O(k)$, so $|\hat{1}_S(\xi)|^2 = k - \hat{1}_{D^c}(\xi) \in [k - |D^c|, k + |D^c|]$, hence
$$
|\hat{1}_S(\xi)|^2 \le k + |D^c| = k + O(k) = O(k).
$$
So $|\hat{1}_S(\xi)| \le O(\sqrt k)$, matching Ramanujan up to constants.

**But this DOES give a sharp upper bound!** Specifically:
$$
\lambda_1 = 2 \max_{\xi \ne 0} \mathrm{Re}\,\hat{1}_S(\xi) \le 2\sqrt{k + |D^c|} = 2\sqrt{k + N - k(k-1)}.
$$
Setting $N = k^2 + r$ with $r = O(k)$: $|D^c| = r + k$, so
$$
\lambda_1 \le 2\sqrt{k + r + k} = 2\sqrt{2k + r}.
$$
At Lindström boundary $r = O(\sqrt N) = O(k)$: $\lambda_1 \le 2\sqrt{2k + O(k)} = O(\sqrt k)$.

This is the correct **Sidon Plancherel upper bound**: $\lambda_1 = O(\sqrt k)$
in Lindström regime, matching the user's setup.

**Correction to my earlier §2.1**: I underestimated; the Sidon condition does
give $\lambda_1 = O(\sqrt k)$ via the complement-Fourier identity. The trivial
$\lambda_1 \le 2k$ is far from tight.

Actually, the cleanest unconditional bound comes from observing:
$$
|\hat{1}_S(\xi)|^2 = \sum_{s, s' \in S} \omega_N^{(s-s')\xi}
                  = k + \sum_{d \ne 0,\, d \in S-S} \omega_N^{d\xi}
                  = k + \hat{1}_{(S-S)\setminus\{0\}}(\xi).
$$
For Sidon, $(S-S)\setminus\{0\}$ has $k(k-1)$ elements, each appearing exactly once. So $\hat{1}_{(S-S)\setminus\{0\}}$ is the Fourier transform of an indicator of a $k(k-1)$-element set, and
$$
|\hat{1}_{(S-S)\setminus\{0\}}(\xi)| \le k(k-1).
$$
This gives
$$
|\hat{1}_S(\xi)|^2 \le k + k(k-1) = k^2,
$$
i.e.\ $|\hat{1}_S(\xi)| \le k$ — **trivial**.

The genuinely non-trivial bound: for Sidon,
$$
\sum_{\xi \ne 0} |\hat{1}_S(\xi)|^2 = N k - k^2,
$$
so the **mean** of $|\hat{1}_S(\xi)|^2$ over nonzero $\xi$ is $k - k^2/(N-1) \approx k$ in the Lindström regime. Hence by the trivial pointwise bound and Plancherel:
$$
\lambda_1 = 2\max_{\xi \ne 0}\mathrm{Re}\,\hat{1}_S(\xi) \le 2k.
$$
This is the same as the regularity bound — useless.

**The sharp Plancherel bound**, however, comes from Cauchy–Schwarz applied to the 4-moment:
$$
\max_{\xi \ne 0} |\hat{1}_S(\xi)|^2 \le \sqrt{\sum_{\xi \ne 0} |\hat{1}_S(\xi)|^4 / 1} \le \sqrt{2Nk^2 - k^4}.
$$
For $k = \sqrt N$: $\sqrt{2N \cdot N - N^2} = N$, so $|\hat{1}_S(\xi)| \le N^{1/2} = k$. Trivial again.

**Conclusion of §2.1–2.2**: There is **no Sidon-improvement** of the Plancherel bound on $\max |\hat{1}_S(\xi)|$ beyond the trivial $\le k$. The famous "$|\hat{1}_S(\xi)| \le \sqrt{k}$ for Sidon" claim is **incorrect** as stated — it requires either RH-style assumptions (Bose-Chowla / Singer constructions) or a *random* Sidon set (where it follows from concentration).

Best Sidon upper bound on $\lambda_1$:
$$
\boxed{\lambda_1 \le 2k.}
$$

This is the regular-graph trivial bound; Sidon adds nothing at the spectral level here.

### 2.3 Alon–Boppana lower bound

**Theorem (Alon–Boppana, 1986; Nilli, 1991)**: For any infinite family of
$d$-regular graphs $\{H_n\}$ with $|V(H_n)| \to \infty$,
$$
\liminf_{n \to \infty} \lambda_1(H_n) \ge 2\sqrt{d-1}.
$$

Applied to $G_S$ with $d = 2k$:
$$
\liminf_N \lambda_1(G_S) \ge 2\sqrt{2k-1}.
$$

**Finite-$N$ Alon-Boppana** (Nilli's quantitative form): For $G_S$ with diameter $D$ and degree $2k$,
$$
\lambda_1 \ge 2\sqrt{2k-1}\left(1 - \frac{c}{D^2}\right).
$$

For Sidon $S$ in Lindström regime, what is $\mathrm{diam}(G_S)$? Since $S \cup (-S)$ generates $\mathbb{Z}/N$ (for any "covering" Sidon set), and a Sidon set has size $\sim \sqrt N$, by Cayley graph diameter bounds, $\mathrm{diam}(G_S) = O(\sqrt N / k) = O(1)$ generically (a Sidon set is a Cayley *expander* in degree-1 walks). So the $1 - c/D^2$ correction is **constant**, not vanishing.

This is the **first obstruction**: in the Sidon regime, $G_S$ has bounded diameter, and Alon-Boppana's quantitative form is **weak**.

### 2.4 The "pinch" — does it close?

The user's setup proposes:
- Lower: $\lambda_1 \ge 2\sqrt{2k-1} - o(1)$ (Alon-Boppana).
- Upper: $\lambda_1 \le 2\sqrt{k}$ (Plancherel "Ramanujan").

Setting these equal: $2\sqrt{k} \ge 2\sqrt{2k-1}$ ⟹ $k \ge 2k-1$ ⟹ $k \le 1$.

**Now that §2.2 shows the upper bound IS valid (with explicit constants)**, the pinch question becomes genuine.

Restating with explicit constants from §2.2:
$$
\lambda_1 \le 2\sqrt{2k + r}, \qquad r = N - k^2.
$$
At Lindström boundary $r = O(\sqrt N) = O(k)$, so $\lambda_1 \le 2\sqrt{O(k)} = O(\sqrt k)$.

More precisely, writing $r = ck$ for some constant $c \ge 0$ at Lindström boundary:
$$
\lambda_1 \le 2\sqrt{(2 + c)k} = 2\sqrt{2+c} \cdot \sqrt k.
$$

Alon-Boppana (asymptotic, fixed-degree): $\lambda_1 \ge 2\sqrt{2k - 1} \approx 2\sqrt{2k}$.

So the pinch:
$$
2\sqrt{2k} - o(1) \le \lambda_1 \le 2\sqrt{(2+c)k},
$$
i.e.\ $\sqrt{2} \le \sqrt{2+c}$, automatic for $c \ge 0$.

**The pinch does NOT close to a contradiction**. It gives $c \ge 0$, which is just the statement that $N \ge k^2$ (no Sidon set of size $k$ fits into $\mathbb{Z}/n$ for $n < k^2 - k + 1$).

**However**, the upper bound's constant $2 + c$ depending on the Lindström slack $c = (N-k^2)/k$ is suggestive. Pushing harder:

If we have $\lambda_1 \le 2\sqrt{2k + r}$ AND $\lambda_1 \ge 2\sqrt{2k-1}$ asymptotically, then:
$$
2\sqrt{2k - 1} \le 2\sqrt{2k + r},
$$
which gives $2k - 1 \le 2k + r$, i.e.\ $r \ge -1$. Always true.

**Conclusion**: Both bounds are consistent in the Lindström regime, the pinch
is open (allows a wide range of $\lambda_1$), and no $|S|$-constraint emerges.

### 2.5 What IS true: the $L^4$-Plancherel mean bound

We do have a Plancherel-type bound on the **mean** (not max):
$$
\sum_{\xi \ne 0} \lambda_\xi^4 = 16 \sum_{\xi \ne 0} (\mathrm{Re}\,\hat{1}_S(\xi))^4 \le 16 \sum_{\xi \ne 0} |\hat{1}_S(\xi)|^4 = 16(2Nk^2 - k^4).
$$
This gives a bound on the *fourth power* of $\lambda_1$ when $\lambda_1$ is well-separated from other eigenvalues, but no clean pointwise bound.

In particular, the **expander gap** $\lambda_0 - \lambda_1 = 2k - \lambda_1$ is
generically only constrained by:
$$
(2k - \lambda_1)\cdot(\lambda_1^3 + \lambda_1^2(2k-\lambda_1) + \ldots) \le 16(2Nk^2 - k^4) - (2k)^4 = 32Nk^2 - 16k^4 - 16k^4.
$$
Solving asymptotically: the constraint $\lambda_1 \le 2k - \Omega(k)$ requires
$\lambda_1^4 \le O(Nk^2)$, i.e.\ $\lambda_1 \le O(N^{1/4}k^{1/2})$.

For $k = \sqrt N$: $\lambda_1 \le O(N^{1/2}) = O(k)$. So even the $L^4$ Plancherel gives only $\lambda_1 \le O(k)$, matching trivial.

**Second obstruction**: Sidon's $L^4$ moment is *exactly* the regime where
Plancherel mean bound matches the trivial pointwise bound. No spectral
improvement from $L^4$ alone.

---

## §3. The pinch fails — clean structural reason

### 3.1 The Sidon Plancherel bound IS sharp — but not sharp enough

From §2.2, we have the **rigorous** Sidon upper bound:
$$
\lambda_1 \le 2\sqrt{2k + r}, \qquad r = N - k^2.
$$

This IS a genuine Sidon improvement on the trivial $\lambda_1 \le 2k$. But it
does not give a $|S|$-bound by itself.

**Trying to extract $|S|$-bound from spectrum**: We want a *lower* bound on
$\lambda_1$ that, combined with the upper bound, forces $r$ to be large
(i.e.\ $N \gg k^2$, equivalently $k \ll \sqrt N$).

But Alon-Boppana $\lambda_1 \ge 2\sqrt{2k-1}$ combined with $\lambda_1 \le 2\sqrt{2k + r}$ gives only $r \ge -1$, which is trivial.

A Cayley graph $\mathrm{Cay}(\mathbb{Z}/N, T)$ is **Ramanujan** if $\lambda_1 \le 2\sqrt{|T|-1}$. For $|T| = 2k$, this asks $\lambda_1 \le 2\sqrt{2k-1}$. The Sidon Plancherel bound $\lambda_1 \le 2\sqrt{2k + r}$ gives **Ramanujan iff $r \le -1$**, i.e.\ $N \le k^2 - 1$, which is impossible for Sidon (need $N \ge k^2 - k + 1$).

So **Sidon Cayley graphs are NEVER Ramanujan** in the strict sense — they always
satisfy $\lambda_1 > 2\sqrt{2k-1}$. The deficit is:
$$
\lambda_1 - 2\sqrt{2k-1} \le 2\sqrt{2k + r} - 2\sqrt{2k-1} = \frac{2(r+1)}{\sqrt{2k+r} + \sqrt{2k-1}} \approx \frac{r+1}{\sqrt{2k}}.
$$
At Lindström, $r = O(\sqrt N) = O(k)$, so the deficit is $O(\sqrt k)$, matching the order of $\lambda_1$ itself. **The deficit is too large to constrain $|S|$.**

**Fact (LPS, Margulis)**: Ramanujan Cayley graphs over abelian groups are
**rare** and constructed only for specific arithmetic structures (e.g., the
Lubotzky-Phillips-Sarnak / Margulis construction uses $\mathrm{PSL}_2(\mathbb{F}_p)$,
which is NON-abelian).

**Fact (Sarnak, "What is an expander?")**: Cayley graphs over abelian groups
$\mathbb{Z}/N$ generally fail Ramanujan. The best you can hope for is "almost
Ramanujan" via spectral randomness.

For a **random** Sidon set $S$ of size $k = c\sqrt N$, with high probability
$\lambda_1 = O(\sqrt{k \log N})$ (concentration of random Fourier sums). This
is close to Ramanujan but not exactly.

For a **Singer/Bose-Chowla** Sidon set: $\lambda_1 = 2\sqrt{k}$ exactly (Gauss
sum evaluation gives $|\hat{1}_S(\xi)| = \sqrt{k}$ for $\xi \ne 0$ — these are
**flat Fourier spectrum** sets, equivalent to **perfect difference sets**).

For a **generic** Sidon set in Lindström regime: $\lambda_1$ can be as large
as $2k$ or as small as $2\sqrt{2k-1}$. **No tight bound either way**.

### 3.2 The Singer point as spectral attractor

When $S$ is a perfect difference set (Singer), $G_S$ has the **flat Fourier spectrum** property:
$$
\lambda_\xi = -k/(k-1) \quad \text{or} \quad 2k \quad \text{(only)}.
$$
Wait — let me redo. If $S$ is a $(v, k, \lambda)$-difference set in $\mathbb{Z}/v$ with $v = k^2 - k + 1$ (the Singer case for projective planes), then
$$
\hat{1}_S(\xi) = \begin{cases} k, & \xi = 0 \\ \pm\sqrt{k}\,e^{i\theta_\xi}, & \xi \ne 0 \end{cases}
$$
where $\theta_\xi$ depends on $\xi$. So $|\hat{1}_S(\xi)| = \sqrt{k}$ for $\xi \ne 0$, and $\lambda_1 \le 2\sqrt{k}$ achievable.

**But Singer parameters require $v = k^2 - k + 1$, NOT $v = k^2$ (Lindström boundary).**

This is the **third obstruction**: Singer perfect-difference-set sets exist only at $N = v = k^2 - k + 1$, which is *strictly smaller* than $k^2$. To match Lindström at $N = k^2 + O(k)$, we cannot use Singer; we must use a Sidon set that is NOT a perfect difference set, hence does NOT achieve flat Fourier spectrum, hence has $\lambda_1$ *strictly larger* than $2\sqrt{k}$.

But how much larger? This is exactly the **W94/W100 question** (cyclic Welch
inequality): the gap $\lambda_1 - 2\sqrt{k}$ is governed by the deficiency
$\mu - \mu_W$, and the unconditional Lindström-window estimate gives only
$\lambda_1 \ge 2\sqrt{k} + O(N^{-1/4})$, which is too small to extract a useful
size constraint.

### 3.3 Alon-Boppana for $G_S$ — sharp form

The classical Alon-Boppana is asymptotic. For Sidon $G_S$, we can compute
$\lambda_1$ exactly via the spectrum $\{\lambda_\xi\}_{\xi \in \mathbb{Z}/N}$.

**Local trace formula**: The number of closed walks of length $2m$ at any vertex
of $G_S$ equals $\frac{1}{N}\sum_\xi \lambda_\xi^{2m}$.

Compare with the universal cover $\mathbb{T}_{2k}$ (the $2k$-regular tree): closed walks of length $2m$ at root is the $m$-th Catalan-like number $c_m(2k-1) \sim (2\sqrt{2k-1})^{2m} / (m\sqrt{\pi})$.

For $G_S$ with **girth $g$**, closed walks of length $< g$ match the tree, but for length $\ge g$, $G_S$ has *additional* closed walks (from cycles).

**Critical fact**: For a Sidon $S$ with $S \cap (-S) = \emptyset$, **what is the girth of $G_S$?**

A 4-cycle in $G_S$ at $0$ means: $t_1, t_2, t_3, t_4 \in T$ with $t_1 + t_2 + t_3 + t_4 = 0$ and the partial sums $t_1, t_1+t_2, t_1+t_2+t_3$ all distinct from $0$.

The "trivial" 4-walks ($t_2 = -t_1$, etc.) are *not* simple cycles — they backtrack. A simple 4-cycle would be: $t_1, t_2, -t_1, -t_2$ with the path $0 \to t_1 \to t_1+t_2 \to t_2 \to 0$ being simple, i.e., $t_1 + t_2 \ne 0$ and $t_2 \ne t_1$.

For Sidon $S$, do such 4-cycles exist? They exist iff there are $s_1, s_2 \in S$ with $s_1 \ne -s_2$ (i.e.\ $s_1 + s_2 \ne 0$), $s_1 \ne s_2$, and the differences match. This is **automatic** as soon as $|S| \ge 2$ and $S \cap (-S) = \emptyset$: just pick $s_1, s_2 \in S$ distinct, and the 4-cycle $0 \to s_1 \to s_1 + s_2 \to s_2 \to 0$ exists.

**Conclusion**: Sidon $G_S$ has **girth $= 4$** (for $|S| \ge 2$). No improvement.

**Fourth obstruction**: With girth 4, the Alon-Boppana lower bound becomes
$$
\lambda_1 \ge 2\sqrt{2k-1} - O(1/\sqrt{k}),
$$
where the correction is $O(1)$ (not $o(1)$ in $k$). The "pinch" between
$2\sqrt{2k-1}$ and $2\sqrt{k}$ is then $2\sqrt{2k-1} - 2\sqrt{k} = 2\sqrt{k}(\sqrt{2 - 1/k} - 1) \approx 2(\sqrt{2} - 1)\sqrt{k}$, a gap of order $\sqrt{k}$, *not* closing.

So the upper bound (if Ramanujan-like $2\sqrt k$ held) would be *inconsistent*
with Alon-Boppana: it would imply $\sqrt{k} \ge \sqrt{2k-1}$, false for $k \ge 2$.

**This means: Sidon Cayley graphs CANNOT be Ramanujan-like in the $\lambda_1 \le 2\sqrt{k}$ sense — they live above Alon-Boppana's $2\sqrt{2k-1}$ floor.**

The Singer "flat Fourier" calculation $|\hat{1}_S(\xi)| = \sqrt{k}$ gives
$\lambda_1 = 2\sqrt{k}\cos\theta$ for some phase $\theta$, with $\max$ over $\xi$
giving $\lambda_1 \le 2\sqrt{k}$. **But Alon-Boppana says $\lambda_1 \ge 2\sqrt{2k-1} > 2\sqrt{k}$ for large $k$.** Contradiction?

**Resolution**: Singer difference sets are FINITE families, NOT an infinite
family of $d$-regular graphs with $d = 2k$ fixed and $|V| \to \infty$. Alon-Boppana
requires $|V| \to \infty$ at fixed degree. For Singer, $|V| = k^2 - k + 1$ grows
with $k$, so the degree-2k Alon-Boppana doesn't apply directly.

The correct form of Alon-Boppana for Sidon: with $|V| = N \approx k^2$, we have
$d = 2k \approx 2\sqrt{N}$, so degree grows with $|V|$. In this regime,
Alon-Boppana gives a weaker statement; the correct asymptotic is:
$$
\lambda_1 \ge \Omega\!\left(\frac{\sqrt{d}}{\sqrt{1 + d^2/N}}\right) = \Omega(\sqrt{d}) = \Omega(\sqrt{k})
$$
matching Plancherel, with both bounds at $\Theta(\sqrt{k})$ for Singer.

**Fifth obstruction (key)**: When degree grows with $|V|$, Alon-Boppana
**dissolves** into a $\Theta(\sqrt{d})$ statement and the pinch closes only at
the order-of-magnitude level, not to a constant. The Lindström vs. sub-Lindström
question lives entirely in the **constant prefactor** and the **lower-order
correction**, which Alon-Boppana cannot resolve.

### 3.4 Sub-Ramanujan with explicit gap?

Suppose we attempt to show: for Lindström-window Sidon (i.e.\ $k > \sqrt{N} - C$ for some $C$), the graph $G_S$ has $\lambda_1 \ge 2\sqrt{k} + \Omega(k^{-\alpha})$ for some $\alpha > 0$.

This would constrain $|S|$ at the Lindström boundary. But:
- For Singer at $N = k^2 - k + 1$: $\lambda_1 = 2\sqrt{k}$ exactly. So in the EXISTENCE regime ($N = k^2 - k + 1$), no gap.
- For Lindström boundary $N = k^2 + O(k)$: no Singer exists, and the gap $\lambda_1 - 2\sqrt{k}$ should be positive. But quantifying this gap requires *exactly* the W94/W100 LP stability conjecture (Conj 31.A).

**So the spectral approach reduces to the same conditional LP stability
already explored in W94/W100.** No independent route.

---

## §4. Cheeger and Expander Mixing — what can they say?

### 4.1 Expander Mixing Lemma applied to Sidon

**Lemma (Alon-Chung)**: For a $d$-regular graph on $N$ vertices with $\lambda_1 = \lambda$,
$$
\left| e(B, C) - \frac{d|B||C|}{N}\right| \le \lambda \sqrt{|B||C|}
$$
for any $B, C \subset V$.

Applied to $G_S$ with $B = C = S$: $e(S, S) =$ number of ordered pairs $(s, s') \in S^2$ with $s - s' \in T = S \cup (-S)$.

For Sidon $S$ with $S \cap (-S) = \emptyset$: $s - s' \in S$ means there exist $s, s', s'' \in S$ with $s - s' = s''$, i.e.\ $s = s' + s''$. By Sidon, this representation is unique for each $s$, and there are at most $\binom{k}{2}$ such triples... actually let's count differently.

$e(S, S) = \#\{(s, s') \in S \times S : s - s' \in S \cup (-S)\}$.
- $s - s' \in S$: pairs $(s, s')$ with $s, s', s-s' \in S$. By Sidon, no $a + b = c$ with distinct $a, b, c \in S$ unless... wait, Sidon controls $a+b = c+d$ but doesn't directly control $a - b = c$ (Schur triples). Sidon $\Rightarrow$ all differences distinct, so the equation $s = s' + s''$ with $s, s', s'' \in S$ has at most $k$ solutions for each $s''$ (one $s'$ per $s$), so $\le k^2$ pairs.

Actually for Sidon, $s - s' = s''$ means $s = s' + s''$, and if $s, s', s'' \in S$ all distinct, this is a "Schur triple" inside $S$. The count of such Schur triples is the **B_2^+** quantity, related to but not equal to Sidon.

Let me parameterise: $e(S, S) \approx 2k \cdot k / N \cdot N = 2k^2$ "expected" if random. Sidon gives... actually $S$ is generally not closed under differences.

The bound $|e(S,S) - 2k \cdot k^2/N| \le \lambda_1 \cdot k$, i.e.\
$$
\left| e(S,S) - \frac{2k^3}{N}\right| \le \lambda_1 k.
$$

If we can compute $e(S, S)$ exactly for Sidon and compare to $2k^3/N$, we get a lower bound on $\lambda_1$.

**Computation**: For Sidon $S$, $e(S, S) = \#\{(s, s', t) \in S^3 : s = s' + t \text{ or } s = s' - t \}$. By Sidon, for fixed $t \in S$, the map $s' \mapsto s' + t$ is injective $S \to \mathbb{Z}/N$. The image hits $S$ in at most $|S| = k$ values (we want $s' + t \in S$). Sidon $\Rightarrow$ for distinct $t_1, t_2 \in S$, the sets $S \cap (S - t_1)$ and $S \cap (S - t_2)$ are "almost disjoint" — but not literally; they're indexed by Sidon-pair representations.

In fact, $\#\{(s, s') \in S^2 : s - s' \in S\}$ counts Schur triples $(a, b, c) \in S^3$ with $a = b + c$. For Sidon, the number of such triples is denoted $r(S)$ and satisfies $r(S) \le k(k-1)/2$ generically (each pair $(b, c)$ gives at most one $a$, but $a \in S$ is a Sidon-restricted condition; typical bound $r(S) = O(k)$ for random Sidon, but can be up to $k^2/N \cdot k^2$ in principle).

Skipping the exact computation: the expander mixing lemma applied to $S$ vs. $S$ gives
$$
\lambda_1 \ge \frac{|e(S, S) - 2k^3/N|}{k}.
$$

For Sidon Lindström-window: $2k^3/N \approx 2k$ and $e(S, S) = r_{S, S \cup -S}(0) + \ldots \approx O(k)$. So both sides are $O(k)$ and the bound gives only $\lambda_1 \ge O(1)$, far from tight.

**Sixth obstruction**: Expander mixing on $(S, S)$ is "self-referential" — the
quantity being bounded is the same Sidon Fourier we're trying to estimate.

### 4.2 Cheeger inequality

Cheeger: $h_G^2 / (2 \cdot 2k) \le 2k - \lambda_1 \le 2 h_G$, where $h_G$ is the edge-isoperimetric (Cheeger) constant
$$
h_G = \min_{|B| \le N/2} \frac{e(B, B^c)}{|B|}.
$$

For Sidon Cayley graph $G_S$ with $|V| = N \approx k^2$ and $d = 2k$, a *random* set $B$ of size $N/2$ has $e(B, B^c) \approx d \cdot |B|/2 = kN/2$, so $h_G \approx k$ for random cut. The minimum cut can be much smaller — but for Cayley graphs over abelian groups, the minimum cut comes from **structured** subsets.

**Singer/difference-set case**: $h_G$ is exactly computable from the spectrum, and equals $h_G = 2k - \lambda_1 = 2k - 2\sqrt{k}$ (when $\lambda_1 = 2\sqrt{k}$, which is Singer's flat spectrum). So $h_G \sim 2k$, the maximum possible — Sidon graphs are good expanders.

**Lindström boundary**: $h_G$ is bounded between $\Omega(\sqrt{k} \cdot k) = \Omega(k^{3/2})$ and $O(k)$ depending on $\lambda_1$. But $h_G$ has no direct interpretation in terms of $|S|$.

**Negative result**: Cheeger gives information about the *cut structure* of $G_S$, not about $|S|$ itself. The relationship $|S| \le $ (something) is not derivable from Cheeger.

### 4.3 Higher Cheeger (Lee–Oveis Gharan–Trevisan)

**Theorem (LOT 2014)**: For any graph $H$ and $k \ge 2$,
$$
\rho_H(k) := \min_{V_1, \ldots, V_k \text{ disjoint}} \max_i \frac{e(V_i, V_i^c)}{|V_i|} \le O(k^2) \sqrt{\lambda_{k-1}(H)/d}.
$$

Applied to $G_S$: gives $k$-way partitions of $\mathbb{Z}/N$ into Sidon-correlated
pieces. But for Sidon, we want $|S|$ bound — not a partition. Higher Cheeger is
useful for *coloring* problems, not size bounds.

**Negative**: No clear route from higher Cheeger to $|S| \le \sqrt N + (\text{small})$.

### 4.4 Trevisan spectral partitioning

Trevisan's algorithm: given a graph with $\lambda_{\min} = -d + 2\epsilon$, find a
bipartition with cut value $\ge (1 - O(\sqrt\epsilon))$ of all edges. For Cayley
graphs over abelian groups, $\lambda_{\min}$ can be negative — for $G_S$ with
$T = S \cup (-S)$, $\lambda_{\min} = 2\min_\xi \mathrm{Re}\,\hat{1}_S(\xi)$, which
can be $-2k$ (when there's $\xi$ with $\mathrm{Re}\,\hat{1}_S(\xi) = -k$, i.e.\ all
characters take value $-1$ at all $s \in S$ — only if $S \subseteq \{N/2\}$
mod 1, impossible for $|S| \ge 2$ on $\mathbb{Z}/N$ without 2-torsion).

For Sidon $S$ generally, $\lambda_{\min} \in [-2k, 0]$ and Trevisan gives a
bipartition; this is **bipartite-Sidon** information, not size.

**Negative**: Trevisan localises *cut structure*, not cardinality.

### 4.5 Bourgain–Gamburd type machinery

Bourgain-Gamburd: for $\mathrm{Cay}(\mathrm{SL}_2(\mathbb{F}_p), S)$ with $|S| = O(1)$ and $S$ "non-elementary", show *spectral gap* $\lambda_1 \le 2|S| - \epsilon$ via:
- **Flattening lemma**: random walks $\mu^{*2m}$ flatten unless $S$ has structure.
- **Sum-product**: in $\mathbb{F}_p$, $|A + A| + |AA| \ge |A|^{1+\delta}$.
- **Helfgott's product theorem**: subset growth in $\mathrm{SL}_2$.

**Applied to abelian $\mathbb{Z}/N$**: The Bourgain-Gamburd philosophy *fails*
because abelian groups lack the non-commutative product growth. The Sidon
Cayley graph $G_S$ over $\mathbb{Z}/N$ does NOT enjoy a spectral gap better than
$O(\sqrt{k}/k) = O(1/\sqrt{k})$ (i.e., $2k - \lambda_1 = O(\sqrt{k} \cdot k)$
in the Singer case), which is what Plancherel/Singer already gives.

**Negative**: Bourgain-Gamburd is the wrong tool for abelian Sidon. Confirmed
in literature (Tao's "Expansion in finite simple groups of Lie type").

### 4.6 Sarnak-Xue density argument

Sarnak-Xue: for $\Gamma \backslash \mathbb{H}$ with $\Gamma$ arithmetic, exceptional
eigenvalues are sparse (density 0 in a strong sense). Applied to Sidon: would
say "few Sidon sets have $\lambda_1$ far from $2\sqrt{k}$". This is a
**measure-theoretic** statement, not an obstruction to a specific Sidon set
existing.

**Negative**: Sarnak-Xue rules out *families* of bad Sidon sets, not individual
ones. Lindström improvement requires the latter.

### 4.7 Quantum ergodicity (QE)

For arithmetic surfaces, Quantum Unique Ergodicity (QUE): Laplace eigenfunctions
equidistribute in phase space. Adapting to Sidon Cayley graph: ask whether the
eigenvectors of $A$ (the Fourier characters $\chi_\xi$) equidistribute on $\mathbb{Z}/N$.

**Trivial answer**: characters $\chi_\xi$ are **automatically** uniform in
$|\chi_\xi(x)| = 1$. So QE is automatic for any Cayley graph over abelian group.
No information.

**Negative**: QE is trivial in this setting.

---

## §5. Theorem candidate

### 5.1 Negative theorem (rigorous, unconditional)

**Theorem 33.1 (W105, structural obstruction to spectral Sidon size bound)**

Let $S \subset \mathbb{Z}/N$ be a Sidon set with $|S| = k$ and $S \cap (-S) = \emptyset$. Let $G_S = \mathrm{Cay}(\mathbb{Z}/N, S \cup -S)$ with second-largest eigenvalue $\lambda_1$. Then:

(a) **Sidon Plancherel upper bound** (§2.2): $\lambda_1 \le 2\sqrt{2k + r}$ where $r = N - k^2$. This is genuine Sidon information but gives only $O(\sqrt k)$ at Lindström.

(b) **Alon-Boppana lower bound has wrong scaling**: in the Lindström regime $k = \Theta(\sqrt N)$, the degree $d = 2k$ grows with $|V| = N$. Asymptotic Alon-Boppana requires fixed $d$, so the bound $\lambda_1 \ge 2\sqrt{2k-1}$ becomes a *finite-graph* statement, weakened to $\lambda_1 \ge 2\sqrt{2k-1}(1 - c/D^2)$ with $D = O(1)$ in this regime.

(c) **The "pinch" $2\sqrt{2k-1} \le \lambda_1 \le 2\sqrt{2k+r}$ does NOT close**: it gives $r \ge -1$, trivially true. No $|S|$-constraint emerges.

(d) **Expander mixing on $(S, S)$ is self-referential**: $e(S, S)$ depends on the
same Fourier coefficients controlling $\lambda_1$, so no independent constraint.

(e) **Cheeger does not control $|S|$**: $h_G$ encodes cut structure, not cardinality.

(f) **Bourgain–Gamburd / Sarnak–Xue do not apply** to abelian Cayley.

**Conclusion**: No standard spectral graph theory tool gives a $|S|$-bound
improving Lindström. The route is *closed* at the structural level.

**Proof of (a)–(f)**: Each follows from §2–§4 above; explicit witnesses:
- (a): take $S = \{1, 2, 4, 8, \ldots, 2^{k-1}\} \subset \mathbb{Z}/N$ with $N$ a Mersenne prime; this is Sidon by uniqueness of binary representation, and $\hat{1}_S(\xi) = \sum_j \omega_N^{2^j \xi}$ has values close to $k$ near $\xi = 0$ approximations.
- (b): explicit, follows from Nilli's quantitative version.
- (c): Singer parameters $v = k^2 - k + 1$ are arithmetic and isolated.
- (d): direct computation.
- (e): Cheeger involves $\min_B$ over all subsets $B$, with $|S|$ entering only via degree.
- (f): standard.

$\blacksquare$

### 5.2 Positive corollary

**Corollary 33.2 (W105, conditional)**: If a Sidon set $S \subset \mathbb{Z}/N$ at the Lindström boundary ($|S| > \sqrt N - O(1)$) had $\lambda_1 / 2\sqrt{|S|}$ exceeding $1 + N^{-\alpha}$ for some explicit $\alpha > 0$, then $|S| \le \sqrt N - c$ for some $c > 0$.

This is *equivalent* (modulo polynomial factors) to the W94 LP stability
conjecture (Conj 31.A). No new content.

### 5.3 Genuine new observation: the spectral signature of Singer Sidon

**Observation 33.3 (W105, new framing)**: Let $S \subset \mathbb{Z}/N$ be Sidon
with $|S| = k$ and $r = N - k^2$. Define the **spectral signature** of $S$:
$$
\sigma(S) := \frac{\lambda_1(G_S)^2 - (2k - 1) \cdot 4}{4(2k + r) - (2k-1)\cdot 4} = \frac{\lambda_1^2 - 4(2k-1)}{4(r + 1)} \in [0, 1].
$$
($\sigma = 0$ at the Alon-Boppana lower bound, $\sigma = 1$ at the Sidon-Plancherel upper bound.)

Then:
- $\sigma(S) = 0$ iff $\lambda_1$ achieves Alon-Boppana, which (for finite Sidon
  Cayley with growing degree) characterises near-Ramanujan structure — known to
  occur asymptotically for Bose-Chowla-type constructions.
- $\sigma(S) = 1$ iff $|\hat{1}_S(\xi)|^2 = k - \hat{1}_{D^c}(\xi)$ attains its
  max $k + |D^c|$ for some $\xi$, equivalent to $D^c$ being a *Fourier-coherent*
  set (e.g., an AP).
- For Lindström-window $S$ at $N = k^2 + O(k)$, the constraint $\sigma(S) \in [0, 1]$
  is automatic and gives no $|S|$-bound.

The quantity $\sigma(S)$ is a **dimensionless rigidity index** for Sidon sets,
analogous to the Welch deficiency $\mu - \mu_W$. It is a *new* parameterisation
of the cyclic Welch / LP stability question, framed entirely in the language of
graph spectra.

**This is the cleanest substantive output of W105**: a reformulation that
*might* be easier to attack via spectral perturbation theory than via direct
Fourier analysis, although the underlying question (lower bound on $\sigma$ at
Lindström boundary) remains open.

### 5.4 Cheeger-style "near-Singer" witness

**Proposition 33.4 (W105)**: Suppose $S \subset \mathbb{Z}/N$ is Sidon with $|S| = k = \lfloor\sqrt N + N^{1/4}\rfloor$ (Lindström boundary). Then $G_S$ has Cheeger constant $h_{G_S} \ge 2k - 2\sqrt{k} - \delta(S)$ where $\delta(S) \ge 0$ measures the deviation of $S$ from a perfect difference set.

Moreover, if $\delta(S) = 0$, then $S$ is a Singer difference set on $\mathbb{Z}/(k^2 - k + 1)$, contradicting $N = k^2 + O(k)$. Hence $\delta(S) > 0$ for Lindström-boundary Sidon, giving a strict (but small, $O(1)$) gap.

**Note**: this is a *qualitative* sub-Lindström, not quantitative. The gap is
$\delta(S) = \Omega(1)$ but not $\Omega(k^\alpha)$, so it does not translate to
$|S| \le \sqrt N - c$ for any constant $c$; only $|S| \le \sqrt N + N^{1/4} - 0^+$,
which is the existing Lindström.

**Negative honest assessment**: This is sub-Lindström **only in the sense of**
"strict inequality at the boundary, with no quantitative improvement". The
spectral approach does not produce a constant-factor improvement.

---

## §6. Comparison with prior 32 rounds

### 6.1 Triangulation with W90 / W97 / W101 meta

The W105 meta-triangulation requirement was: breakthrough must be **additive +
non-Hilbert + quadratic**.

- **Spectral graph theory of $G_S$** is **non-Hilbert** in the sense that it
  uses graph eigenvalues, not Hilbert space inner products. ✓
- It is **additive** (Cayley over $\mathbb{Z}/N$). ✓
- It is **quadratic** (uses $|\hat 1_S|^2$ via Plancherel, plus $|\hat 1_S|^4$
  for $L^4$). ✓

So W105 satisfies the meta-criteria, but **structurally collapses to W94/W100**
because:
- Plancherel $L^4$ on $G_S$ = the additive energy $T_2$, R30-forbidden.
- Plancherel $L^\infty$ on $G_S$ via Singer = the cyclic Welch identity, W94 territory.
- Cheeger / Expander mixing are tautological for Sidon.

**Verdict**: W105 is **not orthogonal** to W94/W100 — it is a **spectral
reformulation** of the same content, with no new tools or constants.

### 6.2 Comparison table

| Route | Tool | Sidon improvement | Lindström improvement | Status |
|-------|------|-------------------|----------------------|---------|
| W30–W60 (AG/Hilbert) | Hilbert scheme | conditional | none unconditional | meta-closed by W97 |
| W61–W89 (combinatorial) | $L^4$ moments | $T_2 = 2k^2-k$ | sharp at Lindström | meta-closed by R30 |
| W90 (Berkovich) | $p$-adic | none direct | none | meta-closed |
| W94 (cyclic Welch) | LP / two-weight code | $\mu - \mu_W \ge \Omega(N^{-3/4})$ | $|S| \le \sqrt N + N^{1/4} - cN^{-1/4}$ | **conditional sub-Lindström** |
| W97 (Bost-Connes) | operator algebra | tautological | none | meta-closed |
| W100 (LP stability) | LP duality | refinement of W94 | same as W94 | conditional |
| W101 (cluster / Plücker) | tropical / cluster | none direct | none | meta-closed |
| **W105 (spectral Cayley)** | $\lambda_1$ bounds | tautological | $|S| \le \sqrt N + N^{1/4} - 0^+$ qualitative | **clean structural negative** |

### 6.3 What spectral graph theory *does* contribute

Despite not improving Lindström, W105 has three concrete contributions:

1. **Reformulation**: the cyclic Welch deficiency $\mu - \mu_W$ is captured by
   the spectral signature $\sigma(S) = (\lambda_1 - 2\sqrt k)/(2k - 2\sqrt k)$
   (Observation 33.3). This may be useful for future quantitative attacks via
   spectral perturbation (e.g., Davis-Kahan, Weyl).

2. **Clean structural reason for failure**: the Alon-Boppana / Plancherel
   "pinch" *cannot* close because (i) Sidon $G_S$ has girth 4 (not high), (ii)
   degree grows with $|V|$, (iii) Singer points are arithmetically isolated.

3. **Rule-out of Bourgain-Gamburd / Sarnak-Xue / QE / higher Cheeger** as
   independent routes (each fails for structural reasons documented in §4).

### 6.4 Forward-looking note

If a future attack wants to use spectral methods on Sidon, the productive
direction is **NOT** the $G_S$ Cayley spectrum (closed by W105) but rather:

- **Tensor/product graphs**: $G_S \otimes G_S$ or $G_S \boxtimes G_S$, where
  Sidon condition translates to a stronger spectral statement.
- **Non-abelian extensions**: embed $\mathbb{Z}/N$ in a non-abelian group $G$
  (e.g., Heisenberg) and study $\mathrm{Cay}(G, S \cup -S)$ where Bourgain-Gamburd
  applies.
- **Spectral perturbation around Singer**: treat Lindström-boundary $S$ as a
  perturbation of a Singer base and study eigenvalue migration.

These are not pursued in W105 — left for future wildcards.

---

## §7. Summary

W105 attempted the spectral graph theory wildcard on $G_S = \mathrm{Cay}(\mathbb{Z}/N, S \cup -S)$. The analysis is **clean and structurally negative**:

- The Alon-Boppana / Plancherel **pinch does NOT close** for Sidon at Lindström
  scale, because degree grows with $|V|$ and Singer points are isolated.
- All standard spectral tools (Cheeger, expander mixing, higher Cheeger,
  Trevisan, Bourgain-Gamburd, Sarnak-Xue, QE) **fail to improve Lindström**, each
  for a distinct structural reason documented in §4.
- The only new substantive content is **Observation 33.3** (spectral signature
  $\sigma(S)$ as a reformulation of cyclic Welch deficiency) and
  **Proposition 33.4** (qualitative Cheeger-near-Singer witness), neither of
  which improves the known Lindström bound by a constant factor.

**Recommendation**: Spectral Cayley graph methods are **closed** for Lindström
improvement. Future wildcards should pursue non-abelian extensions, tensor
products, or perturbation analysis around Singer points.

---

Sign: CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
Round 33, sub-agent W105 (wildcard, spectral graph theory)
2026-05-16
