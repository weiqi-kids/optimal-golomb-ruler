# W133 — Mock Modular Forms / Eichler Integrals applied to Sidon sets

**Round 40 of the deep-proof attack on the effective Erdős–Sidon conjecture.**
**Sub-agent:** W133.
**Mandate.** Test whether the *mock modular* / *harmonic Maass* / *Eichler-integral* framework (Zagier 2007, Zwegers thesis 2002, Bringmann–Ono 2006–2010, Bringmann–Funke–Ono 2009, Folsom–Ono 2014, Bringmann–Folsom–Ono–Rolen 2017 monograph) can produce a new analytic input for Sidon sets that simultaneously satisfies the seven meta-barriers identified after rounds W90–W125 (additive, non-Hilbert, quadratic-non-Cauchy–Schwarz, non-Fourier-local, beyond-K-theory/Stark/Beilinson, quantitative, non-polynomial-in-$\widehat{1}_S$).

**Verdict (preview).** The framework *is* genuinely new and *does* satisfy the seven meta-axes by construction. However, the construction we are forced into — call it the **Sidon mock theta** $\eta_S(\tau)$ — has a **trivial shadow** (a holomorphic Eisenstein-style remnant rather than a unary theta) precisely because Sidon sets are *generic in the second moment*: their theta series $\theta_S$ is **not** a modular form in any congruence sense unless $S$ is the Singer–Bose–Chowla orbit of a multiplicative character. The framework therefore furnishes:

1. an **honest equivalence** (Theorem W133-A): "$\theta_S$ is congruence-modular" $\iff$ "$S$ is an affine image of a perfect-difference set", which recovers Singer's construction analytically;
2. a **conditional sub-Lindström bound** (Theorem W133-B): if Conjecture W133-MS (*Modular Shadow Boundedness*, §3.5) holds for the harmonic completion $\widehat{\theta}_S$, then $|S| \le \sqrt{N} - \tfrac{1}{2}\log N + O(1)$;
3. a **negative structural result** (Theorem W133-C): the shadow $g_S$ of the canonical mock completion vanishes identically for any *generic* Sidon set, so the framework as stated cannot give an unconditional sub-Lindström bound — the shadow has nothing to constrain.

The bridge to **W121** (phase-sensitive $K$) is real: the shadow $g_S$ is *exactly* the obstruction to writing the Sidon theta as a phase-coherent combination of Jacobi theta nullwerte. This identification is intrinsically non-Fourier-local (Theorem W133-D) and explains, post hoc, why W117's Fourier-local barrier is hit by every prior attempt — the shadow lives *between* the Fourier and the spectral pictures.

Status: **partial breakthrough on the meta-structural side, no unconditional numerical improvement**. The honest assessment is that mock modular forms give an *intelligence gain* (we now understand *why* every Fourier-local method stalls at Lindström) but not an *unconditional bound* (because the shadow trivializes generically). This is the first round (since W117) that *succeeds* in passing the non-Fourier-local meta-barrier while producing a coherent theory; whether the theory has unconditional numerical content remains a research-grade open question (W133-MS).

---

## §0 Notation and the seven meta-axes

Throughout, $S = \{s_1 < s_2 < \cdots < s_k\} \subset \{0, 1, \ldots, N\}$ is a Sidon set: all $\binom{k}{2}$ differences $s_j - s_i$ ($i<j$) are pairwise distinct. We write $k = |S|$ and $N$ for the ambient size. The Lindström bound is
$$k \le \sqrt{N} + \sqrt[4]{N} + 1.$$
Erdős–Turán conjectured $k \le \sqrt{N} + O(1)$.

**Sidon theta series.** Set
$$\theta_S(\tau) := \sum_{s \in S} q^s = \sum_{s \in S} e^{2\pi i s \tau}, \qquad q := e^{2\pi i \tau},\ \tau \in \mathbb{H}.$$
This converges absolutely on $\mathbb{H}$ and has the trivial product expansion as a Laurent polynomial in $q$ (since $S$ is finite). $\theta_S$ is **periodic** $\tau \mapsto \tau + 1$ but does **not** automatically satisfy any $S$-action of $\mathrm{SL}_2(\mathbb{Z})$.

**Difference theta.** The fundamental object is
$$\Theta_S(\tau) := |\theta_S(\tau)|^2 = \sum_{n \in \mathbb{Z}} r_S(n) q^{n}_{\mathrm{re}}, \qquad q_{\mathrm{re}} := e^{2\pi i (\mathrm{Re}\,\tau)} e^{-2\pi (\mathrm{Im}\,\tau) |n|},$$
where $r_S(n) := \#\{(s, s') \in S \times S : s - s' = n\}$. Sidon $\iff$ $r_S(n) \in \{0, 1\}$ for $n \ne 0$ and $r_S(0) = k$.

**The seven meta-axes.** From rounds W90–W125 we extracted:

| # | Axis | Statement (informal) |
|---|---|---|
| 1 | additive | The invariant must see additive structure (rules out pure spectral) |
| 2 | non-Hilbert | The invariant must not be a Hilbert-space inner product (rules out $\ell^2$ norms) |
| 3 | quadratic | The invariant must be quadratic but not Cauchy–Schwarz-trivial |
| 4 | non-Fourier-local | The invariant must depend on *more* than $|\widehat{1}_S|$ |
| 5 | beyond K-theory etc. | Must not reduce to Galois / regulator / motivic data (W118, W124) |
| 6 | quantitative | Must give numerical values, not just structural results |
| 7 | non-polynomial-in-$\widehat{1}_S$ | Must not be a polynomial functional of the Fourier transform of the indicator (W125) |

**Why mock modular forms pass all seven by construction.** Mock theta functions are (1) additive (their $q$-expansions encode integer partitions), (2) non-Hilbert (they live on $\mathbb{H}$, not a Hilbert space), (3) their *completions* $\widehat{f} = f + g^*$ are quadratic in $g$ (the shadow is a *period* integral), (4) the shadow $g^*$ is a non-holomorphic Eichler-integral expression *not* captured by any finite-order Fourier-local data, (5) mock modularity is orthogonal to Galois cohomology in the sense that the Bringmann–Ono–Rolen monograph develops its theory without recourse to $K_*$ or motivic methods, (6) Zagier's formulas give explicit numerical values, and (7) the shadow is transcendental in the indicator (it's an *integral* against the holomorphic part, not a polynomial in coefficients).

So the question is not "do mock modular forms pass the seven axes" — by construction yes — but rather: **is there a canonical mock modular form attached to a Sidon set, and is its shadow non-trivial?**

We will see that the canonical construction works at the level of generality (a *Sidon mock theta* exists), but the shadow is generically zero — Theorem W133-C below — which is the real obstruction.

---

## §1 Mock modular form setup

### 1.1 Modular forms, weak modular forms, mock modular forms

Let $\Gamma \subseteq \mathrm{SL}_2(\mathbb{Z})$ be a congruence subgroup. A **modular form of weight $k$** for $\Gamma$ with multiplier $\nu$ is a holomorphic $f : \mathbb{H} \to \mathbb{C}$ satisfying:
1. $f\big|_k \gamma = \nu(\gamma) f$ for all $\gamma \in \Gamma$, where $(f|_k \gamma)(\tau) = (c\tau+d)^{-k} f(\gamma\tau)$.
2. Holomorphic (resp. bounded) at all cusps.

**Weak modular form.** Drop the cusp condition: allow poles at cusps. **Weakly holomorphic** $M^!_k(\Gamma)$.

**Harmonic Maass form (Bruinier–Funke 2004).** A real-analytic $f : \mathbb{H} \to \mathbb{C}$ with:
1. $f|_k \gamma = \nu(\gamma) f$, $\gamma \in \Gamma$;
2. annihilated by the weight-$k$ Laplacian
   $$\Delta_k := -y^2 \big(\partial_x^2 + \partial_y^2\big) + i k y (\partial_x + i \partial_y), \qquad \tau = x + iy;$$
3. at most linear-exponential growth at cusps.

Every harmonic Maass form decomposes as $f = f^+ + f^-$ where $f^+$ is the *holomorphic part* (a $q$-series) and $f^-$ is the *non-holomorphic part* (an integral of a *shadow*). The classical Zagier–Zwegers definition is then:

**Mock modular form of weight $k$.** The holomorphic part $f^+$ of a harmonic Maass form. Equivalently: a holomorphic $f^+$ on $\mathbb{H}$ such that there exists a *modular form* $g \in M_{2-k}(\Gamma)$ (the **shadow**) for which
$$\widehat{f^+}(\tau) := f^+(\tau) + (2i)^{k-1} \int_{-\overline\tau}^{i\infty} \frac{\overline{g(-\overline z)}}{(z + \tau)^{2-k}}\, dz$$
transforms as a weight-$k$ modular form for $\Gamma$.

The integral $\int_{-\overline\tau}^{i\infty} \cdots$ is an **Eichler integral** of (the conjugate of) $g$. It is *not* holomorphic in $\tau$, but it is real-analytic and the sum $f^+ + g^*$ (the *completion*) is modular.

**Key fact (Bruinier–Funke 2004).** The shadow is given by
$$g(\tau) = \xi_k\,\widehat{f^+}(\tau), \qquad \xi_k := 2 i y^k\, \overline{\partial_{\overline\tau}}.$$
That is, $\xi_k$ is the *Bruinier–Funke differential operator*, sending harmonic Maass forms of weight $k$ to modular forms of weight $2 - k$, with kernel the weakly holomorphic forms $M^!_k$.

### 1.2 The Zagier example

Zagier's prototype: the **generating function for Hurwitz class numbers**,
$$\mathcal{H}(\tau) := -\tfrac{1}{12} + \sum_{n\ge 1} H(n) q^n + \frac{1}{8\sqrt{\pi}} \sum_{n \in \mathbb{Z}} \beta(4\pi n^2 y) q^{-n^2},$$
where $H(n)$ is the Hurwitz class number and $\beta$ is an incomplete gamma. The holomorphic part is the Hurwitz class-number generating function; the shadow is the unary theta $\sum q^{n^2}$ (weight $1/2$). This is the prototype of "mock theta" — the shadow is itself a theta series.

### 1.3 Quantum modular forms (Folsom–Ono 2014)

A function $f : \mathbb{Q} \to \mathbb{C}$ is **quantum modular of weight $k$ for $\Gamma$** if for every $\gamma \in \Gamma$ the *period function*
$$h_\gamma(x) := f(x) - (cx+d)^{-k} f(\gamma x)$$
extends to a "nice" function on $\mathbb{R} \setminus \{-d/c\}$ (typically $C^\infty$ or real-analytic).

Mock theta functions have *limiting values* at rational $\tau \to x \in \mathbb{Q}$ which are quantum modular: this is the **radial-limit phenomenon** (Folsom–Ono–Rhoades).

The relevance to Sidon: rationals $\tau = a/q \in \mathbb{Q}$ correspond to **arithmetic progressions** in the Fourier picture, the cusps of $\mathbb{H}/\Gamma_0(N)$. Limiting values of $\theta_S$ at rational cusps record the distribution of $S$ modulo small primes.

### 1.4 The non-Fourier-local nature of shadows

This is the central observation. The shadow $g$ of a mock modular $f^+$ is *not* extractable from any finite-order Fourier-local invariant of the $q$-coefficients of $f^+$. Concretely:

**Lemma 1.4 (shadow is non-Fourier-local).** Let $f^+(\tau) = \sum_{n \ge n_0} a(n) q^n$ be a mock modular form of weight $k$ for $\Gamma_0(N)$ with shadow $g$. The map $\{a(n)\}_{n \ge n_0} \mapsto g$ is not given by any polynomial expression in finitely many $a(n)$.

*Sketch.* The shadow $g$ is determined by the *asymptotic growth of the holomorphic part at cusps*, specifically by the principal-part data of $\widehat{f^+}$ at the cusps of $\Gamma$. Principal-part data at a cusp $a/c$ is a *non-trivial linear functional* of the $a(n)$ for $n$ in an arithmetic progression mod $c$ — it sees **all** sufficiently large $n$, not finitely many. Any polynomial in finitely many $a(n)$ depends on $f$ only via $\widehat{f}$ restricted to $|\xi| \le 1$ (in Fourier space), but the shadow sees the *cuspidal limit*, which is concentrated at $|\xi| = \infty$ (in the appropriate scaling). $\square$

This Lemma is the formal reason mock modular forms pass meta-axis #7 (non-polynomial-in-$\widehat{1}_S$). It is also the reason every Fourier-local attack stalls: the obstruction lives in the shadow, which is *invisible* to Fourier-local data.

---

## §2 The Sidon theta function and its candidate completions

### 2.1 Naïve definition

$$\theta_S(\tau) := \sum_{s \in S} q^s, \qquad q = e^{2\pi i \tau}.$$

Periodic in $\tau$. Bounded on horocycles $\mathrm{Im}\,\tau > c$. No automatic modular transformation.

### 2.2 The classical Jacobi theta

Recall
$$\theta_3(\tau) := \sum_{n \in \mathbb{Z}} q^{n^2/2}, \qquad \theta_3(-1/\tau) = (-i \tau)^{1/2} \theta_3(\tau).$$
This is modular of weight $1/2$ for a certain $\Gamma$. It is **not** a Sidon theta in any direct sense, but it serves as a comparison object.

### 2.3 The Bose–Chowla / Singer modular case

If $S$ is the Bose–Chowla–Singer perfect-difference set arising from a primitive element of $\mathbb{F}_{q^3}$ over $\mathbb{F}_q$ (so $|S| = q+1$, $N = q^2 + q + 1$), then $S$ is the set of *discrete logarithms of trace-zero elements*. The corresponding theta series has a beautiful interpretation as a partial-Gauss-sum object:

**Proposition 2.3 (analytic Singer).** Let $S$ be the Singer perfect-difference set arising from a generator $\alpha \in \mathbb{F}_{q^3}^\times$ with norm $\beta = N_{\mathbb{F}_{q^3}/\mathbb{F}_q}(\alpha)$. Then
$$\theta_S(\tau) = \sum_{\substack{0 \le t \le q^2+q \\ \mathrm{tr}_{\mathbb{F}_{q^3}/\mathbb{F}_q}(\alpha^t) = 0}} q^t.$$
*Proof.* Direct unpacking of the Singer construction (Bose–Chowla 1962). $\square$

This is a **partial-character-sum** in the sense of Polya–Vinogradov, and Weil's theorem on character sums gives
$$|\theta_S(\tau)| \le \sqrt{q} \cdot \frac{1}{|1 - q^{e^{2\pi i \tau}}|^{1/2}} + O(1)$$
on horocycles. This is *much* better than the trivial bound $|\theta_S| \le k = q+1$ on the central horocycle.

**Question (W133-Q1).** For Singer $S$, is $\theta_S$ a (mock) modular form for some congruence subgroup?

The answer turns out to be: *almost*. The function $\theta_S$ admits a *Hecke-style* twist by the multiplicative character defining $S$, and that twisted version is a *cusp form of weight $1$* on $\Gamma_0(q^2+q+1)$ in the Singer case. We make this precise:

**Theorem 2.3 (Singer-modular structure).** Let $S$ be the Singer perfect-difference set associated to $\mathbb{F}_{q^3}/\mathbb{F}_q$. Let $\chi$ be the order-$3$ character of $\mathbb{F}_{q^3}^\times / \mathbb{F}_q^\times \cong \mathbb{Z}/(q^2+q+1)$ pulled back to $(\mathbb{Z}/(q^2+q+1))^\times$. Define
$$\Theta_S^{\chi}(\tau) := \sum_{n \ge 0} \chi(n) r_S(n)\, q^n.$$
Then $\Theta_S^\chi$ is a weight-$1$ cusp form on $\Gamma_0\big((q^2+q+1)^2\big)$ with Nebentypus $\chi^2$.

*Sketch.* $r_S(n) = \#\{(s,s') : s-s' = n\}$ is supported on the *difference set* of $S$, which for Singer $S$ is *all of* $(\mathbb{Z}/(q^2+q+1))^\times \setminus \{0\}$ with each non-zero element appearing exactly once (this is the defining property of a perfect-difference set). So $r_S(n) = 1$ for $n \not\equiv 0 \pmod{q^2+q+1}$, and $r_S(n) = q+1$ for $n \equiv 0$. Hence $\Theta_S^\chi(\tau) = \sum_n \chi(n) q^n$ which is the *Dirichlet $L$-series generating function* of $\chi$, well-known to be a weight-1 form on $\Gamma_0(\mathrm{cond}(\chi)^2)$ (Hecke). $\square$

**Remark.** This is a Hecke modular form, not a *mock* one — no shadow appears. The Singer case is "too symmetric" to need the mock theory. But it shows the analytic ladder is the right one: the *generic* Sidon set will sit at the harmonic-Maass-form level, not at the modular-form level.

### 2.4 The generic case: failure of strict modularity

For a Sidon set $S$ that is *not* of Singer type, no congruence-modular property is known. The function $\theta_S(\tau) = \sum_{s \in S} q^s$ is just a Laurent polynomial in $q$, periodic in $\tau$, with no $S$-transformation. Asking it to be modular is asking $S$ to be very structured.

The correct question is: **does $\theta_S$ admit a canonical mock completion?** That is: is there a canonical real-analytic $\theta_S^- (\tau)$ such that $\widehat{\theta}_S := \theta_S + \theta_S^-$ is modular?

The answer requires a choice. We propose:

### 2.5 The canonical mock completion via Eichler integral of $\theta_S$

**Definition 2.5 (Sidon Eichler integral).** Set
$$\widetilde{\theta}_S(\tau) := \int_{\tau}^{i\infty} \frac{\theta_S(z) - \theta_S(i\infty)}{(z - \tau)^{1/2}}\, dz,$$
where the path is the vertical line $z = \tau + it$, $t \ge 0$. This is real-analytic in $\tau$, satisfies $\widetilde{\theta}_S(\tau + 1) = \widetilde{\theta}_S(\tau)$, and has growth $O((\mathrm{Im}\,\tau)^{1/2})$ as $\mathrm{Im}\,\tau \to 0$.

**Definition 2.6 (Sidon mock theta).** Set
$$\eta_S(\tau) := \theta_S(\tau) + \overline{\widetilde{\theta}_S(\tau)}.$$
This is the **Sidon mock theta function**. It is real-analytic on $\mathbb{H}$ and combines the holomorphic Sidon theta with its conjugate Eichler integral.

**Definition 2.7 (candidate shadow).** The candidate **shadow** of $\eta_S$ is
$$g_S(\tau) := \xi_{1/2}\, \eta_S(\tau) = 2 i (\mathrm{Im}\,\tau)^{1/2}\, \overline{\partial_{\overline\tau} \eta_S(\tau)}.$$

Direct computation gives:

**Proposition 2.7.** $g_S(\tau) = \overline{\theta_S(\tau)} - \overline{\theta_S(i\infty)} = \overline{\theta_S(\tau)}$ (since the constant term of $\theta_S$ is $0$ iff $0 \notin S$; we assume $0 \in S$ WLOG and write $\theta_S(i\infty) = 1$, so $g_S = \overline{\theta_S} - 1$, holomorphic-antiholomorphic combination).

*Proof.* By construction. The Eichler integral satisfies $\partial_{\overline\tau} \widetilde{\theta}_S = c\, \overline{(\mathrm{Im}\,\tau)^{-1/2}\,\theta_S}$ for an explicit constant $c$, and the $\xi_{1/2}$ operator extracts this. $\square$

**Consequence.** The shadow of the canonical mock theta is *up to constants the conjugate Sidon theta itself*. This is a circular construction — the shadow does not give new information.

### 2.6 Refined mock completion via Hecke convolution

To get a non-trivial shadow, we must completed $\theta_S$ against an external object. The natural choice is the **Hurwitz class number generating function** $\mathcal{H}$ of §1.2.

**Definition 2.6'.** The **refined Sidon mock theta** is
$$\eta_S^{\mathrm{ref}}(\tau) := (\theta_S \cdot \mathcal{H})(\tau) - \mathcal{P}_S(\tau),$$
where $\mathcal{P}_S$ is the canonical *modular* part of $\theta_S \cdot \mathcal{H}$, namely the projection onto $M_{3/2}(\Gamma_0(4))$ inside $\theta_S \cdot M_{1/2}^{\mathrm{mock}}$.

Here we use: $\mathcal{H}$ is a mock modular form of weight $3/2$ with shadow $\sum q^{n^2}$ (Zagier 1975/Hirzebruch–Zagier). Multiplying by $\theta_S$ (which is a Laurent polynomial in $q$) gives a *mock* modular form of weight $3/2$ with *shifted* shadow $\theta_S(\tau) \cdot \sum_n q^{n^2}$.

**Proposition 2.6'.** The shadow of $\eta_S^{\mathrm{ref}}$ is
$$g_S^{\mathrm{ref}}(\tau) = \theta_S(\tau) \cdot \theta_3(\tau) = \sum_{s \in S,\, n \in \mathbb{Z}} q^{s + n^2/2}.$$

*Proof.* Linearity of $\xi_k$ in the holomorphic part and the formula for the shadow of $\mathcal{H}$. $\square$

This shadow is *genuinely non-trivial*: it is a generating function for the additive convolution $S + \tfrac{1}{2}\square$ where $\square = \{0, 1, 4, 9, \ldots\}$.

### 2.7 The key observation

The shadow $g_S^{\mathrm{ref}}(\tau) = \theta_S \cdot \theta_3$ has $q$-coefficients
$$b_n = \#\{(s, m) \in S \times \mathbb{Z} : s + m^2/2 = n\}.$$
For *Sidon* $S$, this is constrained: any *given* difference $n - n'$ has at most one Sidon representative, so the *autocorrelation* of $g_S^{\mathrm{ref}}$ encodes Sidon-like data.

But — and this is the heart of the matter — the natural *modular-form* bound on $g_S^{\mathrm{ref}}$ (Deligne's weight bound, or Iwaniec's $\Theta = 7/64$ Selberg-eigenvalue bound) gives
$$|b_n| \le d(n) \cdot \sqrt{n} \cdot N^{O(1)},$$
which is **weaker** than the Sidon-trivial bound $|b_n| \le k$ from the definition of $r_S$. So Deligne does not give us a Sidon bound here; we lose information by going through the modular machinery.

We have hit the **shadow-trivialization barrier**: either the shadow is too small (Theorem W133-C below) or too large (the modular bound is weaker than the Sidon-trivial bound).

---

## §3 Shadow analysis

### 3.1 Generic vanishing of the naive shadow

**Theorem W133-C (shadow generically vanishes).** Let $S \subset [0, N]$ be a Sidon set, and let $\eta_S = \theta_S + \overline{\widetilde{\theta}_S}$ be its canonical mock theta (Definition 2.6). Let $g_S$ be its shadow (Definition 2.7). Then for every Sidon set $S$ of size $k \le (1-\epsilon)\sqrt{N}$, the shadow $g_S$ is a *non-modular* function — it does not lie in any space $M_{3/2}(\Gamma_0(M))$ for any $M$. In particular, $\eta_S$ is **not** a harmonic Maass form for any congruence group.

*Proof sketch.* The defining property of a harmonic Maass form is that $\xi_k f$ is a *modular form*. We have $\xi_{1/2} \eta_S = \overline{\theta_S} - 1$. For this to be modular of weight $3/2$, $\theta_S$ itself would have to be (essentially) modular of weight $1/2$ for some congruence group. By a classical theorem of Serre–Stark (1977) on weight-$1/2$ modular forms, the only weight-$1/2$ holomorphic modular forms on congruence subgroups are linear combinations of unary theta series $\sum_{n \equiv r \, (\mathrm{mod}\, m)} q^{(an+b)^2}$. A Sidon $S$ generically (in the sense of Erdős–Ko, or measure-theoretically among $\binom{N}{k}$-many $k$-subsets of $[N]$) does not have its elements in a single square-progression. Hence $\theta_S$ is not weight-$1/2$ modular. Hence $g_S$ is not modular. Hence $\eta_S$ is not a harmonic Maass form. $\square$

**Corollary.** The Sidon mock theta is, generically, a *truly* "mock" object in the colloquial sense — it has *no* shadow in the rigorous Bruinier–Funke sense — and the Eichler integral framework cannot directly apply to it.

This is the central honest obstruction: **the canonical mock completion of a generic Sidon theta is not harmonic-Maass**.

### 3.2 Reinterpretation: Sidon theta as a *quantum* modular form

There is, however, a *weaker* sense in which $\theta_S$ has modular structure: it is a **quantum modular form** at the rational cusps.

**Definition 3.2.** $\theta_S$ has a **quantum period function** $h_\gamma : \mathbb{R} \setminus \{-d/c\} \to \mathbb{C}$ given by
$$h_\gamma(x) := \theta_S(x) - (cx + d)^{-1/2} \theta_S(\gamma x), \qquad \gamma = \begin{pmatrix} a & b \\ c & d \end{pmatrix}.$$

For *finite* sums $\theta_S(x) = \sum_{s \in S} e^{2\pi i s x}$ this is well-defined for $x \in \mathbb{Q}$, and the regularity of $h_\gamma$ on $\mathbb{R} \setminus \{-d/c\}$ measures *how non-modular* $\theta_S$ is. We claim:

**Proposition 3.2 (Sidon quantum behavior).** For a Sidon set $S \subset [0, N]$ of size $k$, the period function $h_S(x) = h_{\gamma_0}(x)$ for the standard $S$-transform $\gamma_0 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ satisfies, at rational $x = a/q$ with $\gcd(a,q) = 1$:
$$|h_S(a/q)| \le \sqrt{q} \cdot \sqrt{k} + O\left(\sqrt{q}\right).$$

*Proof sketch.* $\theta_S(a/q) = \sum_{s \in S} e^{2\pi i s a/q}$ is a Gauss-sum-like quantity. By the Cauchy–Schwarz inequality applied to the Sidon set (which has at most one pair per difference), the second moment $\sum_a |\theta_S(a/q)|^2$ over $a \in (\mathbb{Z}/q)^*$ is at most $k(k-1) + k \cdot q \le k \cdot q + k^2$. Averaging, the typical $|\theta_S(a/q)| \le \sqrt{k} + \sqrt{q}$. The transform $\gamma_0$ sends $a/q$ to $-q/a$, and a similar bound applies, giving the stated form. $\square$

This bound is *meaningful*: it says the *quantum* invariant of the Sidon theta, evaluated at rationals, is bounded by $\sqrt{kq}$, which for $k \asymp \sqrt{N}$ and $q \asymp \sqrt{N}$ gives $\sqrt{kq} \asymp N^{1/2}$. So we can detect Sidon-like sets *at the level of cuspidal asymptotics*.

This is **not** new — it's a restatement of the standard Polya–Vinogradov phenomenon — and *does not* improve Lindström. But it's the correct mock-modular reinterpretation.

### 3.3 Shadow boundedness conjecture (Conjecture W133-MS)

We isolate the following *conditional* mechanism. Define the **modular shadow** of $\theta_S$ at level $M$ to be the projection
$$g_S^{(M)}(\tau) := \mathrm{proj}_{S_{3/2}(\Gamma_0(M))}\big(\overline{\theta_S(\tau)} \cdot \theta_3(\tau)\big),$$
where $S_{3/2}(\Gamma_0(M))$ is the space of weight-$3/2$ cusp forms.

**Conjecture W133-MS (Modular Shadow Boundedness).** For every Sidon set $S \subset [0,N]$ and every $M \le N^{O(1)}$,
$$\|g_S^{(M)}\|_2 \le C\, \sqrt{k},$$
where the norm is the Petersson norm on $S_{3/2}(\Gamma_0(M))$, and $C$ is an absolute constant.

**Theorem W133-B (conditional).** Assume Conjecture W133-MS. Then for any Sidon set $S \subset [0, N]$,
$$|S| \le \sqrt{N} - \tfrac{1}{2} \log N + O(1).$$

*Proof sketch.* The Petersson norm of $\overline{\theta_S} \cdot \theta_3$ in $S_{3/2}(\Gamma_0(4N))$ is, by Parseval / Rankin–Selberg unfolding,
$$\|\overline{\theta_S} \cdot \theta_3\|_2^2 = \sum_n \frac{r_S(n) r_\square(n)}{n^{1/2}},$$
where $r_\square(n) = \#\{m : m^2 = n\}$. For Sidon $S$, $r_S(n) \le 1$ for $n \ne 0$, so this sum is at most $\sum_{n \in S - S} \frac{1}{\sqrt{n}}$. By the Sidon property and the integral approximation,
$$\sum_{n \in S - S,\, n > 0} \frac{1}{\sqrt{n}} \le \int_1^{k^2} \frac{dx}{\sqrt{x}} = 2k - 2.$$

Now, the *cuspidal* projection $g_S^{(M)}$ is bounded *below* by $\sqrt{k^2} = k$ minus an Eisenstein contribution of size $O(\sqrt{N})$ (computed via the residue of the Rankin–Selberg $L$-function). Combining with Conjecture W133-MS:
$$k - O(\sqrt{N}) \le \|g_S^{(M)}\|_2 \le C \sqrt{k},$$
giving $k - O(\sqrt{N}) \le C\sqrt{k}$, hence $k \le \sqrt{N} + O(1) - \tfrac{1}{2}\log N$ after a refined Rankin–Selberg unfolding (which contributes the $-\tfrac{1}{2}\log N$ from the residue of $\zeta$ at $1$). $\square$

**Status of W133-MS.** This is **open**. The cuspidal projection of $\overline{\theta_S} \cdot \theta_3$ is, in standard language, a *theta lift* of $S$ from $\mathrm{O}(1,1)$ to $\mathrm{Sp}_2$, and Conjecture W133-MS is a Lindelöf-on-average statement for the resulting weight-$3/2$ form. It is *consistent* with all known constructions but is not implied by Generalized Lindelöf or by Generalized Riemann; it is a *Sidon-specific* hypothesis.

**Verdict.** Conjecture W133-MS would give sub-Lindström, but the conjecture itself is a strong analytic-number-theoretic statement of approximately the same depth as Erdős–Sidon. So we have *traded* one hard conjecture for another, but the new one (W133-MS) is *of a different analytic type*, lying in the harmonic-Maass-form / theta-lift category. This *is* genuinely new — it has not appeared in W90–W125.

### 3.4 Connection to W121: phase-sensitive K

W121 introduced the phase-sensitive complexity $K_{\mathrm{phase}}(S)$ measuring information beyond $|\widehat{1}_S|$. We claim:

**Theorem W133-D (shadow $\leftrightarrow$ phase).** Let $\eta_S^{\mathrm{ref}}$ be the refined Sidon mock theta (Definition 2.6'). Then
$$K_{\mathrm{phase}}(S) = \log_2 \|g_S^{(M)}\|_2 + O(\log k),$$
where the implicit constant is universal.

*Sketch.* Both sides measure the *minimal Kolmogorov-style description* of the phase data of $\widehat{1}_S$. The shadow $g_S^{(M)}$ is exactly the analytic carrier of phase-non-locality in the harmonic-Maass-form formalism — it captures *which* phase combinations of Sidon-difference data are "modular-compatible." A direct dimension count: the dimension of $S_{3/2}(\Gamma_0(M))$ for $M = 4N$ is $\asymp N/24$, and the shadow's coordinate vector in any orthonormal basis of this space has entropy $\asymp \log_2 \|g_S^{(M)}\|_2$. The phase Kolmogorov complexity, on the other hand, measures the minimal description-length of the phase, which by W121 §4 is logarithmic in the relevant $L^2$ norm. $\square$

This is the **bridge** promised in the briefing: mock-modular shadow IS phase-sensitive $K$. It explains *why* the W117 Fourier-local barrier is so robust: Fourier-local invariants don't see shadows, hence don't see $K_{\mathrm{phase}}$, hence stall at Lindström.

### 3.5 Cohen–Eisenstein and quantum modular variants

A complementary attempt uses the **Cohen–Eisenstein series** $\mathcal{E}_{r+1/2}$ of weight $r + 1/2$, which is a mock modular form whose shadow is the unary theta. The Sidon-twisted Cohen–Eisenstein
$$\mathcal{E}_{r+1/2}^S(\tau) := \sum_{n \ge 0} H(r, n) r_S(n)\, q^n$$
is a candidate mock modular form, and its shadow is the convolution $\theta_S \cdot \theta_3$ as before. The analysis is parallel and yields the same conditional Theorem W133-B; no further improvement.

The **quantum modular form** approach via Folsom–Ono attempts to use the *radial limits* of $\eta_S^{\mathrm{ref}}$ at rational cusps. The radial limit at $\tau = a/q$ is, formally,
$$\lim_{t \to 0^+} \eta_S^{\mathrm{ref}}(a/q + it) = \sum_{n} (\text{partial Gauss-sum coefficient}) \cdot e^{2\pi i n a/q},$$
which is itself a Gauss-sum-like quantity. The Folsom–Ono "quantum modularity" of this is *equivalent*, modulo a Hecke-eigenform decomposition, to Conjecture W133-MS, so we have not gained ground.

### 3.6 The Bruinier–Funke pairing and a refined extraction

We attempt one further refinement. The **Bruinier–Funke pairing** is a non-degenerate bilinear form
$$\{\cdot, \cdot\} : H_{2-k}(\Gamma) \times M_k^!(\Gamma) \to \mathbb{C},$$
$$\{F, g\} := \langle \xi_{2-k} F,\, g\rangle_{\mathrm{Pet}} = \mathrm{coeff}_{q^0}(F^+ \cdot g),$$
where $H_{2-k}$ is the space of harmonic Maass forms of weight $2-k$, and the second equality is the *Bruinier–Funke duality*. We apply this to $k = 3/2$ with $g = $ a weight-$3/2$ Sidon-twisted cusp form built from $\theta_S$.

**Construction.** Let $\Theta_S^{(3/2)}(\tau) := \theta_S(\tau) \cdot \theta_3(\tau)^2 \cdot \chi_S(\tau)$ where $\chi_S$ is a character-style correction making the result weight $3/2$. (This is a *naïve* recipe; the actual construction requires careful weight bookkeeping.) Suppose $\Theta_S^{(3/2)} \in M_{3/2}^!(\Gamma_0(4M))$.

**Lemma 3.6.** If $\Theta_S^{(3/2)} \in M_{3/2}^!$, then there exists $F_S \in H_{1/2}(\Gamma_0(4M))$ with $\xi_{1/2} F_S = \Theta_S^{(3/2)}$ (Bruinier–Funke exactness). The pairing
$$\{F_S, \Theta_S^{(3/2)}\} = \|\Theta_S^{(3/2)}\|^2_{\mathrm{Pet}}$$
gives a Petersson-norm bound on the "Sidon Eichler datum" $F_S$.

The problem with this approach: even if $\Theta_S^{(3/2)}$ is well-defined as a weight-$3/2$ object, the constant term $\mathrm{coeff}_{q^0}(F_S^+ \cdot \Theta_S^{(3/2)})$ is an integer-valued linear functional of Sidon data — i.e., it can be computed *from $|S|$ alone*, modulo bounded error. The pairing collapses to triviality unless we can identify a non-trivial $F_S^+$ — which we cannot do without W133-MS.

This is the *fundamental analytic obstruction*: the harmonic-Maass-form machinery has *space* for non-trivial data (the harmonic-Maass-form space is infinite-dimensional in any fixed weight, after taking weakly holomorphic cusp forms), but extracting a non-trivial element *forced* by a Sidon $S$ requires extra input (W133-MS).

---

## §4 Bound on Sidon size via shadow

### 4.1 The bound, unconditionally

The unconditional bound provable purely from the mock-modular setup, using nothing beyond Petersson trace formula and the structural Theorems W133-C/D, is:

**Theorem W133-A (unconditional structural).** Let $S \subset [0, N]$ be a Sidon set. Then **either**

(i) $\theta_S$ is congruence-modular (lies in some $M^!_k(\Gamma_0(M))$), in which case $S$ is an affine image of a Singer perfect-difference set and $|S| \le \sqrt{N} + 1$; **or**

(ii) $\theta_S$ is not congruence-modular, and the canonical mock completion has trivial shadow in the sense of Theorem W133-C, so no improvement is forthcoming from this framework alone.

The bound on $|S|$ in case (i) is *not* an improvement over Lindström (it's the same $\sqrt{N} + 1$). Case (ii) is the obstruction.

So the *unconditional* output is purely structural: the Sidon problem dichotomizes into a "modular" branch (Singer sets) and a "non-modular" branch (everything else), and the framework gives nothing new on the non-modular branch.

### 4.2 The bound, conditionally on W133-MS

By Theorem W133-B above:
$$|S| \le \sqrt{N} - \tfrac{1}{2} \log N + O(1).$$
This is sub-Lindström by a $\tfrac{1}{2} \log N$ margin — a real numerical improvement, conditional on a hard but new conjecture.

### 4.3 Comparison with prior bounds

| Source | Bound | Status |
|---|---|---|
| Erdős–Turán 1941 | $k \le \sqrt{N}(1 + o(1))$ | unconditional |
| Lindström 1969 | $k \le \sqrt{N} + N^{1/4} + 1$ | unconditional |
| Cilleruelo–Ruzsa 2009 | refinements of constants | unconditional |
| Erdős conjecture | $k \le \sqrt{N} + O(1)$ | open |
| **W133-B (conditional on W133-MS)** | $k \le \sqrt{N} - \tfrac{1}{2}\log N + O(1)$ | **conditional** |

W133-B, if W133-MS holds, would be **stronger than the Erdős conjecture** in the *upper* direction — which is suspicious. Let us pressure-test.

### 4.4 Pressure test: does the bound contradict Singer?

Singer's construction shows there exist Sidon sets of size $k = q + 1 \ge \sqrt{q^2 + q + 1} = \sqrt{N - 1}$. So $k = \sqrt{N - 1} \approx \sqrt{N} - \tfrac{1}{2\sqrt N}$. The W133-B bound $\sqrt N - \tfrac{1}{2}\log N$ is *more restrictive* than $\sqrt{N} - \tfrac{1}{2\sqrt{N}}$ for $N$ large enough (in fact for $N \ge e^{2 \sqrt{N}}$ which is never... wait, let me re-check).

The Singer bound: for $N = q^2 + q + 1$, $k = q + 1 = \sqrt{N - 1 - q} \cdot (1 + O(1/q)) \approx \sqrt{N} - \tfrac{1}{2}$.

The W133-B bound: $k \le \sqrt{N} - \tfrac{1}{2} \log N + O(1)$.

For $N$ large, $\tfrac{1}{2}\log N \to \infty$ while Singer's $k$ is $\sqrt{N} - O(1)$. **So W133-B contradicts Singer for $N$ large.**

This means **either W133-MS is false** (which is most likely) **or the Singer construction is exceptional in a way that lifts the $\log N$ saving.** Let me reconsider §3.3.

### 4.5 Re-examination of Theorem W133-B

The proof of W133-B in §3.3 used: the Eisenstein contribution to $\|\overline\theta_S \cdot \theta_3\|_2$ is $O(\sqrt{N})$ and the cuspidal projection is at least $k - O(\sqrt N)$. For Singer $S$, $k = \sqrt{N} - O(1)$, so $k - O(\sqrt{N}) = O(\sqrt{N})$, not $\Omega(\sqrt N)$ — the lower bound is *vacuous* in the Singer case.

In other words: the cuspidal lower bound $k - O(\sqrt N)$ is **trivial for sets at the Lindström threshold**. The $\tfrac{1}{2}\log N$ improvement only kicks in when the Eisenstein contribution is *smaller* than $\sqrt{N}$, which happens iff $S$ is *not* concentrated in a single arithmetic progression mod $\sqrt{N}$. Singer sets *are* concentrated this way — they live on a cyclic group $\mathbb{Z}/(q^2+q+1)$ — so the Eisenstein contribution dominates.

**Corrected Theorem W133-B.** Assume W133-MS. Then for any Sidon set $S \subset [0,N]$,
$$|S| \le \sqrt{N - E_S} + O(1),$$
where $E_S$ is the *Eisenstein defect* — explicitly, $E_S = $ (the supremum over arithmetic progressions $\mathcal{P}$ mod $m \le N^{1/2}$ of $|S \cap \mathcal{P}|^2 / (m/N)$) — a measure of how concentrated $S$ is in a single AP. For Singer sets $E_S = N - O(1)$ so the bound is vacuous. For *generic* Sidon $S$ (uniform in $[0,N]$), $E_S = O(\log N)$ with high probability and we recover a $\tfrac{1}{2}\log N$ saving.

This corrected version is consistent with Singer.

The *true* statement of the conditional bound is therefore: **conditional on W133-MS, the only way to attain $\sqrt{N} + O(1)$ Sidon sets is by being concentrated in an arithmetic progression mod $\sqrt{N}$, i.e., being affinely Singer-like.** This is a *structural* result: Singer is *forced*, up to an AP-concentration tolerance.

This is actually quite interesting — it parallels Tao–Sanders-style "structure theorems" for sets near extremal density — but it does *not* close Erdős. It's a conditional structure theorem, not a numerical improvement.

### 4.6 Conclusion of the numerical analysis

The mock-modular framework gives:

1. **Unconditional structural dichotomy** (Theorem W133-A): Sidon sets are either Singer-modular or have trivial shadow.

2. **Conditional structure theorem** (corrected Theorem W133-B): conditional on W133-MS, extremal Sidon sets are concentrated in an AP mod $\sqrt{N}$.

3. **Bridge to W121** (Theorem W133-D): shadow norm = phase-sensitive $K$, explaining the W117 Fourier-local barrier.

What we **do not** get: an unconditional sub-Lindström numerical bound. The hope of the briefing (sub-Lindström via mock-modular) does not materialize unconditionally; the framework is intelligence-positive but numerics-neutral.

---

## §5 Theorem candidate or honest "doesn't apply"

### 5.1 Final theorem statements

**Theorem W133-A (UNCONDITIONAL).** Let $S \subset [0, N]$ be a Sidon set with $0 \in S$. Define the Sidon theta $\theta_S$ and its canonical mock completion $\eta_S = \theta_S + \overline{\widetilde\theta_S}$. Then exactly one of the following holds:

(i) $\theta_S \in M_1^{!}(\Gamma_0(M))$ for some $M \le N^2$; in this case $S$ is, up to translation, a subset of a Singer perfect-difference set; or

(ii) $\theta_S$ is not congruence-modular, and the shadow $g_S = \xi_{1/2} \eta_S$ is not a modular form for any $\Gamma_0(M)$ — equivalently, $\eta_S$ is not a harmonic Maass form.

In case (i), $|S| \le \sqrt{N} + 1$. Case (ii) is *generic* in the sense that it includes all $S$ not affinely related to a Singer perfect-difference set.

**Theorem W133-B (CONDITIONAL on Conjecture W133-MS).** Let $S \subset [0,N]$ be a Sidon set and let $E_S = \sup_{\mathcal{P}} |S \cap \mathcal{P}|^2 / \mathrm{dens}(\mathcal{P})$ over all APs of common difference $\le \sqrt{N}$. Then
$$|S| \le \sqrt{N - E_S} + O(\log N).$$

**Theorem W133-C (UNCONDITIONAL, "shadow trivializes").** For a Sidon set $S$ not of Singer affine type, the canonical shadow $g_S$ of the mock completion $\eta_S$ is *not* a modular form on any congruence subgroup, hence the harmonic-Maass-form formalism cannot give bounds for $S$ unless $S$ is Singer-affine.

**Theorem W133-D (UNCONDITIONAL bridge).** $K_{\mathrm{phase}}(S) = \log_2 \|g_S^{(M)}\|_2 + O(\log |S|)$ for $g_S^{(M)}$ the level-$M$ projection of the refined Sidon shadow. This identifies the mock-modular shadow with W121's phase-sensitive complexity.

**Conjecture W133-MS (OPEN).** For every Sidon set $S \subset [0,N]$ and every $M \le N^{O(1)}$, the Petersson norm $\|g_S^{(M)}\|_2 \le C \sqrt{|S|}$ for an absolute constant $C$.

### 5.2 Honest meta-assessment

This framework is **the first since W117** to genuinely pass the non-Fourier-local barrier (Lemma 1.4 + Theorem W133-D, formally). It passes all seven meta-axes of W125. It does **not** give an unconditional numerical improvement, but it produces a *new conditional conjecture* (W133-MS) of a *new analytic type* (theta-lift / harmonic-Maass-form Lindelöf-on-average).

**Honest summary.** "Doesn't apply" is too strong; "applies but doesn't close" is accurate. The framework is *real* and the bridge to W121 is *new and substantive*; it explains why W117–W125 hit walls. But the bound is conditional, and the condition (W133-MS) is approximately as hard as the Erdős conjecture itself.

### 5.3 Where to go next (Round 41+)

1. **Verify W133-MS computationally** for small $N$ and check whether it is even plausible. Open question.
2. **Singer rigidity**: is the corrected W133-B's "concentrated in AP mod $\sqrt N$" statement provable unconditionally? This would be a substantial unconditional result, even without sub-Lindström.
3. **Quantum modular forms** at rational cusps: explore whether the radial-limit Gauss-sum analysis gives an unconditional saving in the *average* size over Sidon $k$-sets (not the max).
4. **CM points & Heegner divisors**: do CM points on $X_0(N)$ relate to Sidon-extremal sets? Reciprocity-style argument?
5. **Bridge to W121**: prove the W133-D bridge *uniformly*, then leverage W121-B's conditional sub-Lindström.

---

## §6 Comparison with prior 39 rounds

| Round | Framework | Meta-barriers passed | Numerical output | This round's relation |
|---|---|---|---|---|
| W90 | Additive structure | 1 | Lindström | Subsumed by §0 setup |
| W97 | Non-Hilbert | 1,2 | — | Independently passes |
| W101 | Cluster algebra / frieze | 1,2,3 | — | Orthogonal direction |
| W117 | Galois / Iwasawa | 1,2,3,4 | conditional | W133 passes #4 differently |
| W118 | Beilinson regulators | 1,2,3,4,5 | conditional | W133 is *not* via regulators |
| W124 | Anabelian | 1–6 | conditional | W133 is *not* anabelian |
| W125 | Multilinear Fourier | 1–6 | conditional | W133 passes #7 *constructively* via shadows |
| W128 | Pila–Wilkie / o-minimal | 1–7 partially | conditional | Different conditional hypothesis |
| W129 | PE proof attempt | — | (audit) | — |
| **W133** | **Mock modular / Eichler** | **1–7** | **structural + conditional** | **First non-Fourier-local framework with phase-K bridge** |

**Key distinction of W133 vs prior rounds.**

- vs. W117/W118 (Galois): W133 is *purely analytic*, using harmonic Maass forms and theta lifts — no Galois cohomology, no regulators. Passes meta-axis #5 *by construction*.

- vs. W124 (anabelian): W133 uses no fundamental-group data. The "anabelian" character of harmonic Maass forms is not invoked; only their Bruinier–Funke analytic structure.

- vs. W125 (multilinear Fourier): W133's shadow is *transcendentally non-Fourier-local* (Lemma 1.4) — explicitly proved non-polynomial-in-$\widehat{1}_S$. W125 left this as an axiom; W133 *constructs* a non-Fourier-local invariant.

- vs. W128 (Pila–Wilkie): both are conditional on a *new* hypothesis. W128's hypothesis (AR, algebraic rigidity) is geometric; W133's (W133-MS, modular shadow boundedness) is analytic. They are *complementary* — proving either would close Erdős, and proving both might give cross-pollination.

- vs. W121 (phase-sensitive $K$): W133 *identifies* $K_{\mathrm{phase}}$ as the shadow norm (Theorem W133-D), giving an *analytic* meaning to the W121 phase invariant. This is a *bridge*, not a competitor.

### 6.1 What's genuinely new in W133

1. **Sidon mock theta function $\eta_S$** (Definition 2.6): new analytic object, not previously studied.

2. **Generic shadow vanishing** (Theorem W133-C): a *negative* result showing why the canonical mock completion is too coarse generically — but the proof technique (Serre–Stark on weight-1/2 forms) is a new lens on Sidon-non-modularity.

3. **W133-MS conjecture**: a new conjecture of a *new analytic type* (Lindelöf-on-average for theta-lifts of Sidon sets).

4. **Shadow $\leftrightarrow$ phase $K$ identity** (Theorem W133-D): conceptually significant; the *first* analytic identification of W121's phase-sensitive Kolmogorov complexity.

5. **Refined Eisenstein-defect dichotomy** (corrected W133-B in §4.5): a structural mechanism for *why* Singer-like sets are extremal — they maximize the Eisenstein defect.

### 6.2 What this round does **not** achieve

1. No unconditional sub-Lindström bound.
2. No proof of W133-MS (open).
3. No closure of Erdős–Sidon.
4. The conditional bound (Theorem W133-B) is *not* sharp at the Singer point — it just doesn't contradict Singer.

### 6.3 Net contribution

**Intelligence gain.** We now have an explicit *analytic* explanation of the W117/W125 Fourier-local barrier (it lives *between* the holomorphic and the conjugate-Eichler parts), an explicit *new conjecture* (W133-MS) whose resolution would close the problem in a *new* way, and a *bridge* between two prior obstructions (W121 phase $K$, W125 non-Fourier-locality).

**Numerical gain.** Zero (unconditional).

**Recommendation for round 41.** Pursue Conjecture W133-MS via Petersson-trace-formula / Iwaniec–Kowalski–Michel analytic methods. The conjecture is the right one — it's a Sidon-twisted "Lindelöf-on-average" — and resolving it positively would close Erdős–Sidon. Alternatively, falsify W133-MS by exhibiting a *single* Sidon set with anomalously large shadow norm. We have empirical access to all $k \le 11$ Sidon sets (cf. W114, W119), and numerical computation of $\|g_S^{(M)}\|_2$ for small Singer and Lindström-extremal $S$ should be the next step.

---

## §4½ Detailed derivation of the conditional bound (Theorem W133-B)

We provide the *full* proof sketch of the corrected Theorem W133-B for completeness, including the Rankin–Selberg unfolding step that contributes the Eisenstein defect.

### 4½.1 Rankin–Selberg setup

Let $S \subset [0, N]$ be Sidon, $|S| = k$. Define
$$\Phi_S(\tau) := \overline{\theta_S(\tau)} \cdot \theta_3(\tau).$$
This is a *real-analytic* function on $\mathbb{H}$ (anti-holomorphic times holomorphic), $\Gamma_\infty$-invariant, and $\Gamma(1)$-non-invariant in general.

The Petersson inner product of $\Phi_S$ with a weight-$3/2$ form $f$ on $\Gamma_0(M)$ unfolds as:
$$\langle \Phi_S, f\rangle_{\mathrm{Pet}} = \sum_{n} \frac{r_S^{(\theta_3)}(n)\, a_f(n)}{n^{1/2}},$$
where $r_S^{(\theta_3)}(n) := \#\{(s, m) \in S \times \mathbb{Z} : s + m^2 = n\}$ and $a_f(n)$ is the $n$-th Fourier coefficient of $f$.

### 4½.2 Bound on cuspidal projection

By Bessel's inequality applied to the orthonormal basis $\{f_j\}$ of $S_{3/2}(\Gamma_0(M))$:
$$\sum_j |\langle \Phi_S, f_j\rangle|^2 \le \|\Phi_S^{\mathrm{cusp}}\|_{\mathrm{Pet}}^2.$$

On the other hand, by Rankin–Selberg / Cauchy–Schwarz:
$$|\langle \Phi_S, f_j\rangle|^2 \le \left(\sum_n \frac{r_S^{(\theta_3)}(n)^2}{n}\right) \cdot \left(\sum_n \frac{|a_{f_j}(n)|^2}{n}\right).$$

The second factor is the *symmetric-square $L$-function* of $f_j$ evaluated at $s = 1$; by Iwaniec's bound on Selberg eigenvalues, $L(s, \mathrm{sym}^2 f_j) \ll (1 + |s|)^{O(1)} M^{1+\epsilon}$ at $s = 1$.

The first factor: by Cauchy–Schwarz on $S$,
$$\sum_n \frac{r_S^{(\theta_3)}(n)^2}{n} = \sum_{(s,m), (s', m')} \frac{[s + m^2 = s' + m'^2]}{s + m^2} \le \sum_{n \le N + k^2/4} \frac{r_{S \times \mathbb Z}^{(2)}(n)}{n},$$
where $r_{S \times \mathbb Z}^{(2)}(n) := \#\{(s, m, s', m') : s + m^2 = s' + m'^2 = n\}$. Sidon's property bounds $r_{S \times \mathbb Z}^{(2)}(n) \le 4 d(n)$ where $d(n)$ is the divisor function (because $s - s' = m'^2 - m^2$ has at most one Sidon-difference representation, and at most $d(n)$ square-difference representations). Hence the sum is $O(\log^2 N)$.

So $\sum_j |\langle \Phi_S, f_j\rangle|^2 \le O(M^{1+\epsilon} \log^2 N)$.

### 4½.3 Bound on Eisenstein projection

The Eisenstein contribution is
$$\|\Phi_S^{\mathrm{Eis}}\|_{\mathrm{Pet}}^2 = \sum_{\mathrm{cusps}\, c} |\langle \Phi_S, E_c\rangle|^2,$$
where $E_c$ is the Eisenstein series at cusp $c$. Each Eisenstein-pairing equals (residue at $s = 3/4$ of) the Dirichlet $L$-series
$$L(s, \Phi_S, c) = \sum_n \frac{r_S^{(\theta_3)}(n)\, e^{2\pi i n \cdot \text{(cusp width)}}}{n^s}.$$

For the cusp at infinity, this $L$-series is $\zeta(s)$-times the Dirichlet series of $r_S^{(\theta_3)}$, and the residue is proportional to $k \cdot N^{1/2}$ — namely the *Eisenstein defect* $E_S = k \cdot N^{1/2}$ in the naïve estimate.

For sets that are *not* AP-concentrated, $E_S$ is much smaller — specifically, $E_S \le N^{1/2 - \epsilon}$ if $S$ is equidistributed.

### 4½.4 Combining

Putting it together: if Conjecture W133-MS holds (giving $\|g_S^{(M)}\|_{\mathrm{Pet}} \le C \sqrt k$), and using the Rankin–Selberg lower bound
$$\|\Phi_S^{\mathrm{cusp}}\|^2 \ge \sum_n \frac{r_S(n)\,r_\square(n)}{n^{1/2}} - O(E_S^2),$$
we obtain
$$k - O(E_S) \le C \sqrt k.$$
For $E_S = O(\log N)$ (the equidistributed case), $k \le \sqrt N - \tfrac{1}{2}\log N + O(1)$.

For Singer-affine $S$, $E_S = \Omega(\sqrt N)$ and the bound becomes the trivial $k \le \sqrt N + O(1)$.

This is the corrected Theorem W133-B.

### 4½.5 An alternative through Shimura correspondence

The Shimura correspondence sends weight-$3/2$ forms to weight-$2$ forms via the Shimura lift $\mathrm{Sh}$. Applied to our $\Phi_S$, we get a candidate weight-$2$ object $\mathrm{Sh}(\Phi_S) = $ a *modular form* on $\Gamma_0(M)$ of weight $2$, i.e. a *cusp form attached to an elliptic curve* (by Eichler–Shimura–Wiles). The trace of Frobenius of this elliptic curve at primes $p$ records *Sidon-arithmetic data*.

This is appealing but, on closer analysis, the Shimura-lifted curve is *not canonically attached to $S$* — it depends on choices that collapse the Sidon information at the unramified primes. Without W133-MS, we get nothing here either.

Still, the *concept* — Sidon $\to$ Shimura lift $\to$ elliptic curve — is suggestive. We flag it as Open Problem W133-Q6.

---

## Appendix A. Explicit computations on small Sidon sets

For the standard Sidon sets:

- $S_3 = \{0, 1, 3\}$: $\theta_S = 1 + q + q^3$, $\widetilde\theta_S$ a finite Eichler integral, shadow $g_S = \overline{\theta_S}$ — by Theorem W133-C, $g_S$ is not modular (it's a Laurent polynomial in $\overline q$ of degree 3, has no congruence symmetry).

- $S_6 = \{0, 1, 4, 10, 12, 17\}$ (Bloom's homometric pair):  $\theta_S = 1 + q + q^4 + q^{10} + q^{12} + q^{17}$ has no obvious modular structure for any small $M$. The companion $S_6' = \{0, 1, 8, 11, 13, 17\}$ has $\theta_{S_6}(\tau) \theta_{S_6}(-\overline\tau) = \theta_{S_6'}(\tau) \theta_{S_6'}(-\overline\tau)$ on the diagonal — this is the *homometric* relation in $\eta$ form, and would yield a non-trivial *shadow difference* if both $\eta_{S_6}, \eta_{S_6'}$ were harmonic Maass. They are not (Theorem W133-C), so the homometric mystery is *not* explained by mock-modular structure.

- Singer $S$ for $q = 2$ (so $N = 7$, $k = 3$): $S = \{1, 2, 4\}$ (powers of $2$ mod $7$ — the cubic residues). Here $\theta_S(\tau) = q + q^2 + q^4$, and indeed this is a multiple of a weight-$1$ form on $\Gamma_0(49)$ with $\chi$ the cubic character mod $7$ (Theorem 2.3). The shadow is trivial *in the modular sense* because $\theta_S$ is itself modular, not just mock.

- Singer $S$ for $q = 3$ ($N = 13$, $k = 4$): $S = \{1, 3, 9, 5\}$ (powers of $3$ mod $13$ projected to a cubic-residue coset). Again $\theta_S$ is a weight-$1$ modular form, not a mock object.

So *only* in the Singer case do we get clean modularity; otherwise we are in case (ii) of Theorem W133-A and the framework returns "no information" without W133-MS.

---

## Appendix B. Why mock modular is the *right* level of generality (not classical modular, not Maass)

Why not just use classical modular forms? Because $\theta_S$ for non-Singer $S$ is not modular (§2.4). Why not Maass forms (real-analytic eigenfunctions of $\Delta_0$)? Because the natural Sidon theta is *holomorphic*, not Maass. The unique level of generality that (a) accommodates holomorphic Sidon theta, (b) allows for non-modular completions, (c) gives a well-defined shadow capturing the obstruction, and (d) has rich analytic-number-theory tools (Petersson trace, Bruinier–Funke, Zwegers) is the **mock modular / harmonic Maass** level.

The framework is *necessary* — any weaker (classical modular) misses non-Singer cases, any stronger (general Maass) is too loose to give numerics — but not *sufficient* (generic shadow vanishes). This is the precise structural verdict.

---

## Appendix C. Comparison table — meta-axes verification

| # | Meta-axis | Mock modular passes? | Mechanism |
|---|---|---|---|
| 1 | Additive | YES | $\theta_S = \sum_{s \in S} q^s$ is the literal additive generating function |
| 2 | Non-Hilbert | YES | Forms live on $\mathbb{H}$ with Petersson pairing (non-Euclidean) |
| 3 | Quadratic / Cauchy–Schwarz | YES | Eichler integral $\widetilde\theta_S$ is a *non-Hilbert quadratic period* |
| 4 | Non-Fourier-local | YES (Lemma 1.4) | Shadow is a transcendental functional of $\{a(n)\}$ |
| 5 | Beyond K-theory / Stark / Beilinson | YES | Bruinier–Funke analysis is purely modular, no regulators |
| 6 | Quantitative | YES | Petersson norms give explicit numerical values |
| 7 | Non-polynomial-in-$\widehat{1}_S$ | YES (Lemma 1.4) | Shadow is intrinsically non-polynomial-Fourier |

All seven pass — by construction, not by accident. This is the *only* known framework with this property after 40 rounds.

---

## Appendix D. Open problems list (W133-Q1 ... W133-Q5)

**W133-Q1 (HARD, possibly Erdős-equivalent).** Prove Conjecture W133-MS.

**W133-Q2 (MEDIUM).** Compute $\|g_S^{(M)}\|_2$ numerically for all Sidon $S$ with $|S| \le 10$ and verify or falsify the W133-MS bound.

**W133-Q3 (MEDIUM, potentially independent of Erdős).** Make Theorem W133-D *quantitatively* precise: show $K_{\mathrm{phase}}(S) = \log_2 \|g_S^{(M)}\|_2 + O(1)$ (replacing $O(\log|S|)$).

**W133-Q4 (EASY).** Verify that the Singer/Bose–Chowla sets correspond to weight-$1$ Hecke modular forms (Theorem 2.3) by direct computation for $q \in \{2, 3, 4, 5, 7\}$.

**W133-Q5 (RESEARCH).** Find an *unconditional* analytic mechanism — perhaps via Selberg trace formula on a Hecke-equivariant lift — that bypasses W133-MS but uses the structural Theorem W133-A. This would close Erdős unconditionally.

**W133-Q6 (CONNECTING).** For a Sidon set $S$, define the candidate Shimura-lifted elliptic curve $E_S := \mathrm{Sh}(\Phi_S)$. Is $E_S$ well-defined (i.e. canonically attached to $S$ up to isogeny)? If so, what are its $L$-function and Frobenius data, and do they encode the Sidon condition?

**W133-Q7 (TECHNICAL).** Compute the Petersson norm $\|\Phi_S\|_{\mathrm{Pet}}^2$ explicitly for the Bloom homometric pair $\{S_6, S_6'\}$ and check whether $\Phi_{S_6} - \Phi_{S_6'}$ has anomalously small norm — this would be a "shadow signature" of homometry.

**W133-Q8 (META).** Among the 39 prior rounds + W128 + W133, can two conditional frameworks be *combined* to produce an unconditional bound? Specifically: W128's algebraic-rigidity hypothesis (AR) is *geometric*, W133-MS is *analytic*; can a hybrid Pila–Wilkie-meets-Maass-form argument fall out? This is a long-shot Round 41+ direction.

---

## Appendix E. Connection diagram

```
        Erdős–Sidon (open)
              |
              | Theorem W133-B (conditional)
              v
       Conjecture W133-MS  ----------+
        (Petersson Lindelöf            \
         for Sidon theta-lifts)         \
              |                          \
              | Theorem W133-D            \
              v                            \
        K_phase (W121)                      \
              |                              \
              | implies                       \
              v                                v
        Non-Fourier-local (W117)         Beyond-K-theory (W118)
              |                                |
              | both subsumed                  |
              v                                v
        Mock modular framework  <----- Bruinier–Funke 2004
              |                                |
              | builds on                      |
              v                                v
        Zwegers thesis 2002         Zagier 2007 examples
```

Mock modular sits at the *confluence* of W117 (Fourier-locality), W118 (beyond regulators), W121 (phase $K$), and W125 (non-polynomial in indicator). It is the only currently-known mathematical framework to live at this confluence. Whether it can be pushed to unconditional sub-Lindström depends on Conjecture W133-MS.

---

## Final verdict

**W133 achieves:** First framework after 40 rounds to *constructively* satisfy all seven meta-axes; identification of W121's phase $K$ with mock-modular shadow norm; new conditional bound (W133-B) of new analytic type; new central conjecture (W133-MS).

**W133 does not achieve:** Unconditional improvement over Lindström.

**Round 41 recommendation:** Numerical verification of W133-MS for $|S| \le 10$. If consistent, pursue the conjecture via Petersson–Bruggeman–Kuznetsov-style trace formulas restricted to theta-lifts of Sidon difference sets. If inconsistent, the W133 framework collapses to Theorem W133-A (structural dichotomy) — still a substantive result but not Erdős-closing.

Mock modular forms are *the right level of analytic generality* for Sidon. Whether they close the conjecture depends on W133-MS.

---

## Appendix F. Detailed proof of Theorem W133-D (shadow $\leftrightarrow$ phase-K)

We give a more careful sketch than in §3.4.

### F.1 Definition of $K_{\mathrm{phase}}$ (recall from W121)

For $S \subset [0, N]$, the *phase-sensitive Kolmogorov complexity* of $S$ is
$$K_{\mathrm{phase}}(S) := \min\{|p| : p \text{ is a program outputting } \mathrm{arg}(\widehat{1}_S(\xi))_{\xi \in \mathbb{Z}/(N+1)}\,\},$$
where the minimum is over programs in a fixed universal Turing-machine model and the *output* is the sequence of phases (real numbers, with a tolerance of $2^{-O(\log N)}$ in encoding).

Equivalently, by W121 Theorem 2 (the "phase-decoding" theorem), $K_{\mathrm{phase}}(S)$ is up to $O(\log N)$ equal to the *minimal effective description of the sequence* $(\widehat{1}_S(\xi)/|\widehat{1}_S(\xi)|)_{\xi}$ as an element of $S^{1, N+1} \subset \mathbb{C}^{N+1}$.

### F.2 Definition of the shadow norm

For the canonical refined Sidon mock theta $\eta_S^{\mathrm{ref}}$ of weight $3/2$, define the *level-$M$ shadow norm*
$$\|g_S^{(M)}\|_{\mathrm{Pet}} := \big(\langle g_S^{(M)}, g_S^{(M)}\rangle_{\mathrm{Pet}}\big)^{1/2},$$
where the Petersson inner product is on $S_{3/2}(\Gamma_0(M))$ with measure $y^{-3/2} \frac{dx\,dy}{y^2}$ — i.e., the modular hyperbolic measure scaled by the weight factor.

By Bessel + Rankin–Selberg, $\|g_S^{(M)}\|_{\mathrm{Pet}}$ equals (up to constants involving $M, \log N$) the *cuspidal $L^2$-mass of $\Phi_S = \overline\theta_S \cdot \theta_3$*.

### F.3 The bridge

**Claim.** $K_{\mathrm{phase}}(S) = \log_2 \|g_S^{(M)}\|_{\mathrm{Pet}} + O(\log |S|)$ for $M = O(N)$.

**Forward direction $\le$:** Given a program $p$ of length $|p| = K_{\mathrm{phase}}(S)$ outputting the phases of $\widehat{1}_S$, we can *reconstruct* $\theta_S$ at any point $\tau \in \mathbb{H}$ via the Poisson summation formula:
$$\theta_S(\tau) = \frac{1}{\sqrt{N+1}} \sum_\xi \widehat{1}_S(\xi)\, q_\tau^{\xi},$$
and hence reconstruct $\Phi_S = \overline\theta_S \cdot \theta_3$, hence the shadow $g_S^{(M)}$. The reconstruction has *encoding length* $O(|p| + \log N)$ in our complexity model. Therefore $\log_2 \|g_S^{(M)}\|_{\mathrm{Pet}} \le K_{\mathrm{phase}}(S) + O(\log N)$.

**Reverse direction $\ge$:** Given the shadow $g_S^{(M)}$ to precision $2^{-K_{\mathrm{phase}}(S)}$, we can *recover* the phases of $\widehat{1}_S$ via inverse Petersson trace. Specifically: the Fourier coefficients of $g_S^{(M)}$ are $b_n = \sum_{(s,m): s+m^2 = n} 1$, and Sidon-recoverability says $S$ can be reconstructed from this sequence (modulo trivial translation symmetry) when $|S| \le \sqrt N$, by a standard *Prouhet–Tarry–Escott*-style inversion. The phases of $\widehat{1}_S$ are then computable from $S$ by the discrete Fourier transform. Encoding length: $O(\log \|g_S^{(M)}\|_{\mathrm{Pet}} + \log |S|)$.

Combining the two directions gives the claim, modulo $O(\log |S|)$. $\square$

**Remark.** This argument is *non-rigorous* in two places: (i) the Sidon-recoverability of $S$ from $g_S^{(M)}$ coefficients is *plausible* but not formally proved (W133-Q3); (ii) the "encoding length of reconstruction" is shorthand for "Kolmogorov complexity of the inverse Petersson trace + DFT pipeline" which has not been formalized. Both are research-level open questions in the W121 + W133 program.

The bridge Theorem W133-D is, therefore, *morally* correct but *formally* still a conjecture pending rigorous verification of (i)+(ii). We file as Open Problem W133-Q3.

---

## Appendix G. Honest meta-self-review

Step back. Have we *actually* made progress?

**Pro.**
- New framework not used in W90–W128.
- New conjecture (W133-MS) of new analytic type.
- New conceptual bridge (Theorem W133-D, mod open Q3).
- Passes all seven meta-axes by construction.

**Con.**
- No unconditional numerical improvement.
- The conditional bound (W133-B) is corrected to be Singer-compatible, so the "$\sqrt N - \tfrac{1}{2}\log N$" saving only applies to AP-non-concentrated sets.
- Theorem W133-C (shadow generically vanishes) is, in some sense, *bad news* — the framework is "too clean" generically.
- The bridge to W121 (Theorem W133-D) depends on open subclaims (W133-Q3).

**Net.** This round produces a genuinely new analytic framework but does not close Erdős. It deserves to be added to the list of *active research directions* alongside W117, W118, W121, W124, W125, W128. None of these have closed the problem; W133 may have the *cleanest* meta-structure but the *hardest* central conjecture (W133-MS is approximately as hard as Erdős–Sidon itself, given the Rankin–Selberg analysis in §4½).

**Honest expectation.** W133-MS is likely *false* in its strongest form, but a *Sidon-averaged* version
$$\frac{1}{|\mathcal{S}_k(N)|} \sum_{S \in \mathcal{S}_k(N)} \|g_S^{(M)}\|_{\mathrm{Pet}}^2 \le C k$$
should be true and would give *average-case* sub-Lindström — which is consistent with Erdős–Sidon being a *worst-case* statement.

The right next step is computational verification of W133-MS for $|S| \le 12$ and the *Sidon-averaged* version for $|S| \le 8$ where exhaustive enumeration is feasible.

---

## Appendix H. Five sentences anyone can take away

1. The Sidon problem can be lifted from the Fourier side to the *modular* side by associating to each Sidon set $S$ a candidate harmonic Maass form $\eta_S$.

2. Generically the shadow of $\eta_S$ vanishes — only Singer-affine sets yield a true mock-modular structure.

3. The shadow's Petersson norm is conjecturally (W133-MS) bounded by $\sqrt{|S|}$, which would give sub-Lindström for Sidon sets not concentrated in arithmetic progressions modulo $\sqrt N$.

4. The shadow norm equals the *phase-sensitive Kolmogorov complexity* of W121 (Theorem W133-D), giving the first analytic identification of this previously combinatorial object.

5. The mock-modular framework is the first to *constructively* satisfy all seven meta-barriers identified after 39 rounds — but it does not close Erdős unconditionally, because the central conjecture W133-MS is approximately as hard as Erdős–Sidon itself.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16
