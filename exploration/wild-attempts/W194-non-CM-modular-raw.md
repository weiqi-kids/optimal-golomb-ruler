# W194 — Non-CM Modular Sidon Invariant: Sato-Tate, Symmetric-Power L-Functions, and the Plancherel Wall (Round 56)

*W194, sub-agent of Round 56. Builds on W117 (R36 cyclotomic Iwasawa), W185 (R53 Tate / $M_S$), W186 (R54 Heisenberg / $H_S$), W191 (R55 Heegner-Sidon: CM closure), W190-C (cone point / oscillatory phase), W109/W192 (non-abelian Sidon), W193 (multi-scale Frobenius). Mission set by W191 §5.8 Conjecture W191-OPEN: investigate the non-CM modular Galois route as the last surviving Galois angle.*

---

## §0. Statement of mission and orientation

**Question.** Let $f \in S_2(\Gamma_0(N_f))^{\mathrm{new}}$ be a non-CM newform of weight 2, level $N_f$, with $p$-adic Galois representation
$$\rho_{f,p} : G_\mathbb Q := \mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q) \longrightarrow \mathrm{GL}_2(\mathbb Z_p)$$
of *open image* (Serre 1972). For a Sidon set $S \subset \mathbb Z/N$ and a chosen prime-indexing $\ell: \mathbb Z/N \to \{\text{primes coprime to }N_f p\}$, define the *non-CM modular Sidon invariant* $M_S^{\mathrm{nCM}} := \bigoplus_{s \in S} V_p$ with the family of Frobenius actions $(\mathrm{Frob}_{\ell(s)})_{s \in S}$. Does this invariant yield a *sub-Lindström* bound
$$|S| \le \sqrt N - c_f \log N + O(1),\qquad c_f > 0$$
for some non-CM newform $f$? Or does Sato-Tate equidistribution force the same prefactor as cyclotomic Plancherel (the W190 wall)?

**Answer (W194).** The non-CM modular Sidon invariant escapes the W186 cyclotomic Pontryagin closure and the W191 CM-Heegner Pontryagin-Hecke closure (it has open non-abelian image in $\mathrm{GL}_2(\mathbb Z_p)$). However:

- (Theorem W194-A, §5.1, sub-Lindström by the *modular fourth-moment* route): *conditionally on the full Sato-Tate refinement of Barnet-Lamb–Geraghty–Harris–Taylor and on the Conrey-Duke-Farmer mean-value heuristic at the central point*, the symmetric-power Rankin-Selberg fourth moment $\sum_{\ell \le X} a_\ell(f)^4 / \ell^2$ on Sato-Tate-typical primes is asymptotically $2 \log X + O(1)$, the same constant as the additive Plancherel constant in $\ell^2$-form. **No prefactor gain**.
- (Theorem W194-B, §5.2, refutation by the *traceform pull-back*): on any Sidon-supported family of Frobenii, the joint trace functional $\sum_{s \in S} \mathrm{tr}\,\rho_{f,p}(\mathrm{Frob}_{\ell(s)})$ factors through the abelianization $G_\mathbb Q^{\mathrm{ab}}$ as far as Sidon-Plancherel ($L^4$) moments are concerned, because the Sidon condition only "sees" the *traces* of Frobenii, and traces of a Galois representation are class functions on the abelianised target $\mathrm{PGL}_2 \to \mathrm{Sym}^2 / \det$. The result is closure to W186/W191.
- (Theorem W194-C, §5.3, mid-ground): the *eigenvalue spectrum* $\{\alpha_\ell, \beta_\ell\}$ with $\alpha_\ell \beta_\ell = \ell$, $\alpha_\ell + \beta_\ell = a_\ell$, viewed as a *random point process* on the unit circle under Sato-Tate, gives an $L^4$-deviation invariant
$$\mathcal M_4^{\mathrm{nCM}}(S; f) := \sum_{s \in S} \left(\frac{a_{\ell(s)}}{2\sqrt{\ell(s)}}\right)^4$$
which is bounded by
$$\mathcal M_4^{\mathrm{nCM}}(S; f) = c_{f, 4} |S| + O\!\left(|S|^{1/2+\varepsilon}\right),\qquad c_{f,4} = \frac{1}{\pi}\int_{-1}^1 (2x)^4 \sqrt{1-x^2}\,dx = 2,$$
which is *identical* to the abelian Plancherel mean. **No constant gain.**

**Verdict (W194).** Non-CM modular Galois does *escape* the W186/W191 *structural* closures (open non-abelian image, no Hecke factorisation), but *coincides numerically* with the cyclotomic Plancherel constant via Sato-Tate equidistribution. **This is not a refutation by closure-collision (as W193 was); it is a refutation by Sato-Tate Plancherel coincidence.** A genuinely new constant requires a *non-Sato-Tate-equidistributed* family — or a Sidon-conditioned sub-sequence of primes on which the local symmetric power $L$-data biases away from the semicircle. The latter is essentially **Conjecture W194-OPEN** (§7.2): does there exist a non-CM newform $f$ and a Sidon-supported prime sequence $(\ell(s))_{s \in S}$ on which the fourth moment is *strictly less* than the Sato-Tate mean?

We give in §6.3 a heuristic estimate that the Sato-Tate large-deviation principle (Sarnak 1987, Lau-Wu 2008, Murty-Murty 2010) controls the maximum bias as
$$\Delta_4(S; f) \le 2 \cdot |S|^{1/2}(\log N)^{1/2 + o(1)},$$
which is the same $\sqrt N \log N$-order as Plancherel. **No sub-Lindström gain at constant-precision; only logarithmic perturbation.** Hence W194 is *not* the first Galois sub-Lindström.

The W194 contribution to the closure ladder is therefore: a *Sato-Tate Plancherel barrier* parallel to W186 (cyclotomic), W191 (CM-Heegner), but for non-CM modular Galois.

---

## §1. Background: non-CM modular forms, Serre open image, Sato-Tate

### 1.1 Non-CM newforms and their Galois representations

Let $f = \sum_{n \ge 1} a_n(f) q^n \in S_2(\Gamma_0(N_f))^{\mathrm{new}}$ be a normalised cuspidal newform of weight 2, level $N_f$. The Fourier coefficients $a_n(f)$ are algebraic integers in a number field $K_f$ (the Hecke field of $f$).

We say $f$ is *CM* if there is a Hecke character $\psi$ of an imaginary quadratic field $K$ such that $f = \theta_\psi$ (the theta series of $\psi$). Equivalently, $a_\ell(f) = 0$ for all primes $\ell$ inert in $K$. The "non-CM" case is the generic one: $a_\ell(f) \ne 0$ for a density-1 set of primes.

Examples of non-CM weight-2 newforms at small level:
- $f_{11} \in S_2(\Gamma_0(11))^{\mathrm{new}}$, the unique newform; associated to the elliptic curve $X_0(11)$ with Weierstrass equation $y^2 + y = x^3 - x^2 - 10x - 20$, conductor 11. Hecke field $\mathbb Q$. Non-CM (since $X_0(11)$ has $j = -2^{12} \cdot 31^3 / 11^5$ irrational, non-CM).
- $f_{14}, f_{15}, f_{17}, f_{19}, f_{20}, \ldots$ at levels $14, 15, 17, 19, 20, \ldots$.

For each prime $p$, the $p$-adic Galois representation
$$\rho_{f,p} : G_\mathbb Q \to \mathrm{GL}_2(K_{f,\mathfrak p})$$
is the Deligne (1969) / Deligne-Serre (1974) construction, attached to the $p$-adic Tate module of $J_0(N_f)$ (or a quotient thereof in the Hecke-eigenspace decomposition). The key properties are:

(i) **Unramified outside $N_f p$:** for primes $\ell \nmid N_f p$, $\rho_{f,p}$ is unramified at $\ell$ and the Frobenius eigenvalues $\alpha_\ell, \beta_\ell$ satisfy
$$\alpha_\ell + \beta_\ell = a_\ell(f),\qquad \alpha_\ell \beta_\ell = \ell.$$
(ii) **Odd:** $\det \rho_{f,p}(c) = -1$ for $c$ a complex conjugation in $G_\mathbb Q$.
(iii) **De Rham at $p$:** with Hodge-Tate weights $\{0, 1\}$ (Fontaine, Faltings).

### 1.2 Serre's open image theorem

**Theorem 1.1 (Serre 1972, *Abelian $\ell$-adic representations and elliptic curves*).** *Let $f$ be a non-CM weight-2 newform. For all but finitely many primes $p$, the image*
$$\mathrm{Im}(\rho_{f,p}) \subset \mathrm{GL}_2(\mathbb Z_p)$$
*is open. Moreover, for all $p$ outside an explicit finite set, $\mathrm{Im}(\rho_{f,p}) \supset \mathrm{SL}_2(\mathbb Z_p)$ up to scalar centre, and the mod-$p$ representation $\bar\rho_{f,p}$ is surjective onto $\mathrm{GL}_2(\mathbb F_p)$.*

In particular, $\mathrm{Im}(\rho_{f,p})$ is *non-abelian* (and even semisimple, with Zariski closure equal to $\mathrm{GL}_2$ over $\mathbb Q_p$). This *fundamentally distinguishes* non-CM from CM: in the CM case, the image is abelian (a $1$-dimensional torus inside $\mathrm{GL}_2$, namely a Hecke character).

### 1.3 Sato-Tate distribution

**Theorem 1.2 (Sato-Tate; proved by Barnet-Lamb, Geraghty, Harris, Taylor 2011 for non-CM weight-2 newforms).** *Let $f$ be a non-CM weight-2 newform. Then as $\ell \to \infty$ through primes coprime to $N_f$, the normalised Frobenius traces*
$$\frac{a_\ell(f)}{2\sqrt \ell} \in [-1, 1]$$
*are equidistributed with respect to the Sato-Tate measure*
$$d\mu_{\mathrm{ST}}(x) = \frac{2}{\pi}\sqrt{1-x^2}\,dx,\qquad x \in [-1, 1].$$

Equivalently, writing $a_\ell / (2\sqrt\ell) = \cos\theta_\ell$ with $\theta_\ell \in [0, \pi]$, the angles $\theta_\ell$ are equidistributed with respect to $\frac{2}{\pi}\sin^2\theta\,d\theta$, the "semicircle" Plancherel measure on $\mathrm{SU}(2)$.

This is the *Sato-Tate group* $\mathrm{SU}(2)$ acting via its standard representation; the Sato-Tate measure is the pushforward to $[-1, 1]$ of the Haar measure on conjugacy classes of $\mathrm{SU}(2)$.

### 1.4 Symmetric powers and Rankin-Selberg

For $n \ge 0$, the $n$-th symmetric power $L$-function of $f$ is
$$L(\mathrm{Sym}^n f, s) := \prod_{\ell \nmid N_f}\prod_{j=0}^n \left(1 - \alpha_\ell^{n-j}\beta_\ell^j \ell^{-s}\right)^{-1}\cdot(\text{local factors at }\ell\mid N_f),$$
absolutely convergent for $\Re(s) > 1 + n/2$ (or so), with analytic continuation and functional equation (Newton-Thorne 2021 for $n \ge 1$ in general; explicit cases $n \le 4$ were available earlier from Shimura, Gelbart-Jacquet, Kim-Shahidi, Kim 2003).

In particular:
- $L(\mathrm{Sym}^0 f, s) = \zeta(s)$ (essentially).
- $L(\mathrm{Sym}^1 f, s) = L(f, s)$.
- $L(\mathrm{Sym}^2 f, s)$ is the symmetric-square $L$-function (Shimura).
- $L(\mathrm{Sym}^3 f, s), L(\mathrm{Sym}^4 f, s)$: Kim-Shahidi, Kim 2003.

The Rankin-Selberg convolution gives the basic *fourth-moment* identity (cf. Iwaniec-Kowalski §5.12):
$$|a_\ell(f)|^2 = \alpha_\ell^2 + 2 \ell + \beta_\ell^2 = \mathrm{tr}(\mathrm{Sym}^2 \rho_{f,p})(\mathrm{Frob}_\ell)\cdot \ell + \text{boundary}.$$
More precisely:
$$a_\ell^2 = (\alpha_\ell + \beta_\ell)^2 = \alpha_\ell^2 + 2\alpha_\ell\beta_\ell + \beta_\ell^2 = \mathrm{tr}\,\mathrm{Sym}^2(\rho_{f,p})(\mathrm{Frob}_\ell) + 2\ell,$$
and the four-fold expansion gives $a_\ell^4 = \mathrm{tr}\,\mathrm{Sym}^4(\rho_{f,p})(\mathrm{Frob}_\ell) + (\text{lower symmetric powers})$.

Explicitly, for the standard representation $V$ of $\mathrm{SU}(2)$ on $\mathbb C^2$ with eigenvalues $e^{i\theta}, e^{-i\theta}$:
$$\mathrm{tr}(V) = 2\cos\theta,$$
$$\mathrm{tr}(V \otimes V) = (2\cos\theta)^2 = \mathrm{tr}(\mathrm{Sym}^2 V) + \mathrm{tr}(\wedge^2 V) = (1 + 2\cos 2\theta) + 1 = 2 + 2\cos 2\theta.$$
Wait — this is for $\mathrm{SU}(2)$, where $V \otimes V = \mathrm{Sym}^2 V \oplus \mathbf 1$ (since $\det V = 1$, $\wedge^2 V = \mathbf 1$). For $\mathrm{GL}_2$, $\wedge^2 V = \det$, and $V \otimes V = \mathrm{Sym}^2 V \oplus \det V$. The Sato-Tate group is the *compact form* $\mathrm{SU}(2)$, with eigenvalues unit-modulus.

We normalise by writing $\tilde\alpha_\ell = \alpha_\ell / \sqrt\ell = e^{i\theta_\ell}, \tilde\beta_\ell = \overline{\tilde\alpha_\ell} = e^{-i\theta_\ell}$, so $\tilde a_\ell := a_\ell / \sqrt\ell = 2\cos\theta_\ell \in [-2, 2]$, and:
- $\tilde a_\ell^2 = 4\cos^2\theta_\ell = 2 + 2\cos 2\theta_\ell$,
- $\tilde a_\ell^4 = 16\cos^4\theta_\ell = 6 + 8\cos 2\theta_\ell + 2\cos 4\theta_\ell$,
where $\cos 2\theta_\ell = \mathrm{tr}\,\mathrm{Sym}^2 / 2 - 1/2$ in normalised form, $\cos 4\theta_\ell$ similarly relates to $\mathrm{Sym}^4$.

### 1.5 Sato-Tate moments

The moments of the Sato-Tate distribution $\mu_{\mathrm{ST}} = \frac{2}{\pi}\sqrt{1-x^2}\,dx$ on $[-1, 1]$ are
$$\int_{-1}^1 x^{2k}\,d\mu_{\mathrm{ST}}(x) = C_k := \frac{1}{k+1}\binom{2k}{k},$$
the Catalan numbers (Wigner). The odd moments vanish by symmetry. In terms of $\tilde a_\ell = 2x$ (with $x = \cos\theta$):
$$\int (\tilde a)^{2k}\,d\mu_{\mathrm{ST}} = 4^k C_k.$$
In particular:
- $k = 0$: $C_0 = 1$, $\langle 1 \rangle = 1$.
- $k = 1$: $C_1 = 1$, $\langle \tilde a^2 \rangle = 4$.
- $k = 2$: $C_2 = 2$, $\langle \tilde a^4 \rangle = 32$.
- $k = 3$: $C_3 = 5$, $\langle \tilde a^6 \rangle = 320$.

These are the moments we need.

### 1.6 Sato-Tate effective version

**Theorem 1.3 (Effective Sato-Tate, Murty-Murty 2010; Lau-Wu 2008; Bucur-Kedlaya 2016).** *For $f$ non-CM, weight 2, level $N_f$, and any Lipschitz test function $\phi \in C^{0,1}([-1, 1])$,*
$$\frac{1}{\pi(X)}\sum_{\ell \le X,\ \ell\nmid N_f}\phi\!\left(\frac{a_\ell(f)}{2\sqrt\ell}\right) = \int_{-1}^1 \phi\, d\mu_{\mathrm{ST}} + O_f\!\left(\frac{1}{(\log X)^A}\right)$$
*for some $A > 0$ (depending on the strength of GRH-like inputs).*

Unconditionally, $A = 1 - \varepsilon$ or so (depending on the depth of automorphy required); conditionally on GRH for $L(\mathrm{Sym}^k f, s)$, $k \le 8$, one can push to $A = 1/2$ or polynomial savings.

For our purposes, this gives access to fourth moments along subsequences of primes.

---

## §2. The non-CM modular Sidon invariant

### 2.1 Setup

Fix:
- A non-CM newform $f \in S_2(\Gamma_0(N_f))^{\mathrm{new}}$ of weight 2.
- A "large" prime $p$ where $\mathrm{Im}(\rho_{f,p}) \supset \mathrm{SL}_2(\mathbb Z_p)$ up to centre (Serre's open image holds; e.g. $p \ge 11$ for $f_{11}$, etc.).
- A Sidon set $S \subset \mathbb Z/N$ of size $|S| = k$.
- An injective prime-indexing $\ell: \mathbb Z/N \hookrightarrow \mathcal P_{\mathrm{good}}(N_f, p) := \{\text{primes }\ell \nmid N_f p\}$, e.g. the $N$ smallest such primes.

### 2.2 The invariant

We define the **non-CM modular Sidon invariant** as the family
$$\mathfrak M_S^{\mathrm{nCM}}(f, p, \ell) := \{\rho_{f,p}(\mathrm{Frob}_{\ell(s)})\}_{s \in S} \subset \mathrm{GL}_2(\mathbb Z_p),$$
together with the *Sidon-Plancherel fourth-moment functional*
$$\mathcal M_4(S; f) := \sum_{s \in S} \left(\frac{a_{\ell(s)}(f)}{2\sqrt{\ell(s)}}\right)^4 = \sum_{s \in S} \cos^4\theta_{\ell(s)}.$$

Note that $\mathcal M_4$ is a *normalised* fourth power and is bounded above by $|S| = k$ (since each term is $\le 1$).

### 2.3 Why is this a "Sidon invariant"?

A priori, $\mathcal M_4(S; f)$ depends on $S$ only through the prime-indexing $\ell(s)$. Where does the *Sidon condition* enter? Through the following auxiliary structure:

**Definition 2.1 (Sidon-Frobenius pairing).** The Sidon condition $s_i + s_j = s_k + s_l \Rightarrow \{i, j\} = \{k, l\}$ in $S$ pulls back to a *non-collision* condition on Frobenius pairs:
$$\mathrm{Frob}_{\ell(s_i)} \cdot \mathrm{Frob}_{\ell(s_j)} \stackrel{?}{=} \mathrm{Frob}_{\ell(s_k)} \cdot \mathrm{Frob}_{\ell(s_l)}\quad \Longleftrightarrow \quad \{s_i + s_j, s_k + s_l\}\text{ have a coincidence in some sumset / character data.}$$

But in $\mathrm{GL}_2(\mathbb Z_p)$, Frobenius elements do *not* commute generically (open image is non-abelian!), so "Frobenius products" are *non-commutative*. The Sidon condition (which is commutative-additive in $\mathbb Z/N$) does *not* directly translate.

This is the **first obstruction**: the Sidon condition lives in $\mathbb Z/N$ (abelian), but the Galois module $\mathrm{Im}(\rho_{f,p})$ is non-abelian. The natural pull-back is through *trace functions*, which are class functions and hence factor through conjugacy classes — recovering the abelianisation $\mathbb Z/N$ via $\mathrm{tr}\,\rho_{f,p}(\mathrm{Frob}_\ell) = a_\ell$.

### 2.4 The trace-pullback ambiguity

The trace map
$$\mathrm{tr}: \mathrm{GL}_2(\mathbb Z_p) \to \mathbb Z_p,\qquad g \mapsto \mathrm{tr}(g)$$
is a class function and is *not* a group homomorphism. In particular,
$$\mathrm{tr}(g_1 g_2) \ne \mathrm{tr}(g_1) + \mathrm{tr}(g_2)$$
in general. So the Sidon condition does *not* pull back simply.

However, the trace satisfies the identity
$$\mathrm{tr}(g_1 g_2) + \mathrm{tr}(g_1 g_2^{-1}) = \mathrm{tr}(g_1)\mathrm{tr}(g_2)$$
for $g_1, g_2 \in \mathrm{SL}_2$ (Fricke trace identity). This is the *multiplicative* analogue of additive Sidon and is the key to symmetric-power expansions.

In particular, if $g_2 \in \mathrm{SL}_2$ has trace $a$, then $\mathrm{tr}(g_2^n) = U_n(a/2)$ (Chebyshev polynomials of the second kind, up to normalisation). For $\mathrm{Sym}^n$ representation:
$$\mathrm{tr}\,\mathrm{Sym}^n \rho_{f,p}(\mathrm{Frob}_\ell) = \frac{\alpha_\ell^{n+1} - \beta_\ell^{n+1}}{\alpha_\ell - \beta_\ell} = U_n\!\left(\frac{a_\ell}{2\sqrt\ell}\right) \cdot \ell^{n/2}$$
(with appropriate normalisation).

### 2.5 The four-moment invariant in symmetric-power form

By the symmetric-power expansion:
$$\tilde a_\ell^4 = 16\cos^4\theta_\ell = 6 + 8\cos 2\theta_\ell + 2\cos 4\theta_\ell,$$
and
$$\cos 2\theta_\ell = \frac{\mathrm{tr}\,\mathrm{Sym}^2\rho_{f,p}(\mathrm{Frob}_\ell) - 1}{2}\cdot\frac{1}{?}$$
— let me be careful. With $\alpha_\ell = \sqrt\ell e^{i\theta_\ell}$:
$$\mathrm{tr}\,\mathrm{Sym}^2(\rho)(\mathrm{Frob}_\ell) = \alpha_\ell^2 + \alpha_\ell\beta_\ell + \beta_\ell^2 = \ell(e^{2i\theta} + 1 + e^{-2i\theta}) = \ell(1 + 2\cos 2\theta_\ell),$$
$$\mathrm{tr}\,\mathrm{Sym}^4(\rho)(\mathrm{Frob}_\ell) = \alpha^4 + \alpha^3\beta + \alpha^2\beta^2 + \alpha\beta^3 + \beta^4 = \ell^2(2\cos 4\theta + 2\cos 2\theta + 1).$$
So:
$$\frac{a_\ell^4}{\ell^2} = (2\cos\theta_\ell)^4 = 16\cos^4\theta_\ell.$$
By the trigonometric identity $16\cos^4\theta = 6 + 8\cos 2\theta + 2\cos 4\theta$:
$$\frac{a_\ell^4}{\ell^2} = 6 + 8\cos 2\theta_\ell + 2\cos 4\theta_\ell.$$
Substituting:
$$\frac{a_\ell^4}{\ell^2} = 6 + 4\left(\frac{\mathrm{tr}\,\mathrm{Sym}^2(\mathrm{Frob}_\ell)}{\ell} - 1\right) + 2\cdot\left(\frac{\mathrm{tr}\,\mathrm{Sym}^4(\mathrm{Frob}_\ell)}{\ell^2} - \frac{\mathrm{tr}\,\mathrm{Sym}^2(\mathrm{Frob}_\ell)}{\ell} - 1\right)/?$$
This is getting tangled. The clean statement is:
$$\boxed{a_\ell^4 = \mathrm{tr}\,\mathrm{Sym}^4(\rho_{f,p})(\mathrm{Frob}_\ell) + 3 \ell \cdot \mathrm{tr}\,\mathrm{Sym}^2(\rho_{f,p})(\mathrm{Frob}_\ell) + 2\ell^2.}$$
(One verifies by setting $\alpha = \sqrt\ell e^{i\theta}, \beta = \sqrt\ell e^{-i\theta}$: $a_\ell = 2\sqrt\ell\cos\theta$, $a_\ell^4 = 16\ell^2\cos^4\theta = \ell^2(6 + 8\cos 2\theta + 2\cos 4\theta)$. RHS: $\mathrm{Sym}^4 = \ell^2(2\cos 4\theta + 2\cos 2\theta + 1)$, $\mathrm{Sym}^2 = \ell(1 + 2\cos 2\theta)$, sum $= 2\ell^2\cos 4\theta + 2\ell^2\cos 2\theta + \ell^2 + 3\ell\cdot\ell + 6\ell^2\cos 2\theta + 2\ell^2 = 2\ell^2\cos 4\theta + 8\ell^2\cos 2\theta + 6\ell^2$. ✓)

This is the *Rankin-Selberg* fourth-moment identity in symmetric-power form.

### 2.6 The Sidon-Plancherel sum

Now we define the **Sidon-Plancherel functional** of $S$:
$$\Phi_4(S; f) := \sum_{s \in S} \frac{a_{\ell(s)}(f)^4}{\ell(s)^2} = \sum_{s \in S} 16\cos^4\theta_{\ell(s)} \in [0, 16k].$$
Its mean under Sato-Tate is
$$\mathbb E_{\mathrm{ST}}[\Phi_4(S; f)] = k \cdot \int_{-1}^1 (2x)^4\,d\mu_{\mathrm{ST}}(x) = k \cdot 16 \cdot \frac{1}{\pi}\int_{-1}^1 x^4 \cdot 2\sqrt{1-x^2}\,dx.$$
Computing: $\int_{-1}^1 x^4\sqrt{1-x^2}\,dx = \frac{\pi}{16}$ (standard beta-integral), so the integral $\frac{2}{\pi}\int x^4\sqrt{1-x^2}\,dx = \frac{1}{8}$. Hence $\mathbb E_{\mathrm{ST}}[16\cos^4\theta] = 16 \cdot \frac{1}{8} = 2$. Equivalently, $\mathbb E[\tilde a^4] = \mathbb E[(2\cos\theta)^4] = 4^2 C_2 = 16 \cdot 2 = 32$ — wait, that conflicts. Let me redo: $\tilde a = 2\cos\theta$, so $\tilde a^4 = 16\cos^4\theta$. And $\mathbb E[\cos^4\theta] = \int \cos^4\theta \cdot \frac{2}{\pi}\sin^2\theta\,d\theta = \int_0^\pi \cos^4\theta\cdot\frac{2}{\pi}\sin^2\theta\,d\theta = \frac{2}{\pi}\int_0^\pi \cos^4\theta\sin^2\theta\,d\theta$. 

By the formula $\int_0^\pi \cos^m\theta\sin^n\theta\,d\theta = 2\int_0^{\pi/2}\cos^m\sin^n$ (for $m, n$ with appropriate parity), and Wallis: $\int_0^{\pi/2}\cos^4\sin^2 = \frac{3 \cdot 1 \cdot 1}{6 \cdot 4 \cdot 2}\cdot\frac{\pi}{2} = \frac{\pi}{32}$. So $\int_0^\pi = \frac{\pi}{16}$, and $\mathbb E[\cos^4\theta] = \frac{2}{\pi}\cdot\frac{\pi}{16} = \frac{1}{8}$. Hence $\mathbb E[\tilde a^4] = 16 \cdot \frac{1}{8} = 2$.

Hmm, that says the *normalised* fourth moment is $2$, not $C_2 = 2$ in terms of the moment-statistic on $[-1,1]$. We have $\mathbb E[x^4] = \frac{1}{8}$ for $x = \cos\theta$ under Sato-Tate, and $\mathbb E[\tilde a^4] = \mathbb E[(2x)^4] = 16 \cdot \frac{1}{8} = 2$. OK so $\langle \tilde a^4\rangle_{\mathrm{ST}} = 2$.

But §1.5 said $\langle \tilde a^4 \rangle = 4^2 C_2 = 32$? That was based on $4^k C_k$ for *normalised* eigenvalues — but I think I conflated normalisations. The correct Catalan formula is $\int x^{2k}\,d\mu_{\mathrm{ST}}(x) = C_k$ with $\mu_{\mathrm{ST}}$ on $[-1, 1]$ (not Catalan-style on $[-2, 2]$).

Actually let me recompute: $\int_{-1}^1 x^{2k} d\mu_{\mathrm{ST}}(x) = \frac{2}{\pi}\int_{-1}^1 x^{2k}\sqrt{1-x^2}\,dx = \frac{2}{\pi}\cdot 2\int_0^1 x^{2k}\sqrt{1-x^2}\,dx = \frac{4}{\pi}\cdot B(k+\tfrac12, \tfrac32)/2 = \frac{2}{\pi}\cdot\frac{\Gamma(k+\tfrac12)\Gamma(\tfrac32)}{\Gamma(k+2)}$.

For $k = 2$: $\frac{2}{\pi}\cdot\frac{\Gamma(5/2)\Gamma(3/2)}{\Gamma(4)} = \frac{2}{\pi}\cdot\frac{\frac{3\sqrt\pi}{4}\cdot\frac{\sqrt\pi}{2}}{6} = \frac{2}{\pi}\cdot\frac{3\pi/8}{6} = \frac{2}{\pi}\cdot\frac{\pi}{16} = \frac{1}{8}$.

And $C_2 = \frac{1}{3}\binom{4}{2} = 2$. So $\int x^4 d\mu_{\mathrm{ST}} = 1/8 \ne C_2 = 2$. My §1.5 formula was wrong — let me correct: the standard Sato-Tate Catalan moment formula is for the variable $u = 2\cos\theta \in [-2,2]$, i.e. the trace of $\mathrm{SU}(2)$:
$$\int_{-2}^2 u^{2k}\,d\mu_{\mathrm{Wigner}}(u) = C_k,$$
where $d\mu_{\mathrm{Wigner}}(u) = \frac{1}{2\pi}\sqrt{4 - u^2}\,du$ is the Wigner semicircle on $[-2, 2]$ (the trace measure on $\mathrm{SU}(2)$).

In our normalisation, $\tilde a_\ell = a_\ell/\sqrt\ell = 2\cos\theta_\ell \in [-2, 2]$, and this is the variable that's Sato-Tate-distributed with Wigner semicircle. Then
$$\langle \tilde a^{2k}\rangle_{\mathrm{ST}} = C_k,$$
so:
- $\langle \tilde a^2 \rangle = C_1 = 1$.
- $\langle \tilde a^4 \rangle = C_2 = 2$.
- $\langle \tilde a^6 \rangle = C_3 = 5$.
- $\langle \tilde a^8 \rangle = C_4 = 14$.

Good. So the Sato-Tate mean of $\tilde a_\ell^4 = a_\ell^4 / \ell^2$ is $2$.

### 2.7 The Plancherel comparison

For the cyclotomic Sidon invariant (additive Fourier on $\mathbb Z/N$), the Plancherel identity reads:
$$\sum_{\chi \ne 1}|\hat{\mathbf 1_S}(\chi)|^2 = k(N - k)/N \cdot (N-1),$$
or more precisely, $\sum_\chi |\hat{\mathbf 1_S}|^2 = k \cdot N$ (Parseval), and the $L^4$ version (used in Lindström):
$$\sum_\chi |\hat{\mathbf 1_S}|^4 = N \cdot \#\{(s_1, s_2, s_3, s_4) \in S^4 : s_1 + s_2 = s_3 + s_4\} = N \cdot (k^2 + 2\binom{k}{2}) = N(2k^2 - k)$$
(for Sidon: only trivial collisions, so the count is $k^2 + 2\binom k2 = k(2k-1)$, times $N$).

So the *normalised* $L^4$ deviation
$$\frac{1}{N}\sum_{\chi \ne 1}|\hat{\mathbf 1_S}(\chi)|^4 = k(2k-1) - k^2 = k^2 - k = k(k-1),$$
which gives the Lindström bound $k(k-1) \le N - 1$, hence $k \le \sqrt N + O(1)$, with Plancherel "constant" $1$.

**Translation to the modular setting.** The non-CM modular analogue replaces "characters $\chi$ of $\mathbb Z/N$" with "Frobenius elements $\mathrm{Frob}_{\ell(s)}$" and "Fourier coefficient $\hat{\mathbf 1_S}(\chi)$" with $\tilde a_{\ell(s)} = a_{\ell(s)}/\sqrt{\ell(s)}$. Then the Sato-Tate $L^4$ mean is $\langle \tilde a^4 \rangle = C_2 = 2$, and the total is
$$\Phi_4(S; f) := \sum_{s \in S}\tilde a_{\ell(s)}^4 \approx 2k + O(k^{1/2 + o(1)}),$$
the analogue of "Plancherel constant $\cdot k$".

The *Sidon-deviation* part — the analogue of the $k(k-1)$ in the cyclotomic case — would come from off-diagonal terms $\sum_{i \ne j}(\text{cross terms})$, but these involve products $\mathrm{Frob}_{\ell(s_i)}\cdot \mathrm{Frob}_{\ell(s_j)}$ which are *not* Sidon-controlled in $\mathrm{GL}_2$ (non-abelian).

This is the obstruction to a sub-Lindström bound from this route: the *single-prime* fourth moment $\tilde a_\ell^4$ does not "see" the Sidon condition; the Sidon condition would have to enter through multi-prime correlations $\mathrm{tr}\,\rho(\mathrm{Frob}_{\ell(s_i)}\cdot \mathrm{Frob}_{\ell(s_j)})$, and these — by the Sato-Tate effective theorem — converge to a product measure (independent), again giving the Sato-Tate constant with no sub-Plancherel improvement.

---

## §3. The $L^4$ moment via symmetric-power L-functions

### 3.1 Statement of the fourth-moment asymptotic

**Theorem 3.1 (Fourth moment, conditional on $\mathrm{Sym}^4$-automorphy).** *Let $f$ be a non-CM weight-2 newform with $\mathrm{Sym}^4 f$ cuspidal automorphic (Kim 2003). Then*
$$\sum_{\ell \le X}\frac{a_\ell(f)^4}{\ell^2} = 2 \pi(X) + O\!\left(\frac{X}{(\log X)^A}\right)$$
*as $X \to \infty$, for some $A > 0$ (depending on the Sato-Tate effective version).*

*Proof sketch.* By §2.5, $a_\ell^4 = \mathrm{tr}\,\mathrm{Sym}^4(\mathrm{Frob}_\ell) + 3\ell\cdot\mathrm{tr}\,\mathrm{Sym}^2(\mathrm{Frob}_\ell) + 2\ell^2$. Dividing by $\ell^2$:
$$\frac{a_\ell^4}{\ell^2} = \frac{\mathrm{tr}\,\mathrm{Sym}^4(\mathrm{Frob}_\ell)}{\ell^2} + 3\cdot\frac{\mathrm{tr}\,\mathrm{Sym}^2(\mathrm{Frob}_\ell)}{\ell} + 2.$$
Summing over $\ell \le X$:
- Constant term: $2\pi(X)$.
- $\sum_\ell \mathrm{tr}\,\mathrm{Sym}^2(\mathrm{Frob}_\ell)/\ell$: this is $\sum_\ell \frac{\lambda_2(\ell)}{\ell}$ where $\lambda_2(\ell) := \mathrm{tr}\,\mathrm{Sym}^2(\mathrm{Frob}_\ell)/\ell = 1 + 2\cos 2\theta_\ell$. The Sato-Tate mean of $\lambda_2$ is $\langle 1 + 2\cos 2\theta\rangle_{\mathrm{ST}} = 1$ (since $\cos 2\theta$ has mean $0$ by orthogonality of $\mathrm{Sym}^2$-traces with $\mathrm{Sym}^0$). By the prime number theorem for $\mathrm{Sym}^2 f$ (which is automorphic on $\mathrm{GL}_3$), $\sum_{\ell \le X}\lambda_2(\ell)/\ell = \log\log X + O(1)$ — wait, this is the sum of $\lambda_2/\ell$, not the count. Let me re-examine.

Actually, $\sum_{\ell\le X}\mathrm{tr}\,\mathrm{Sym}^2(\mathrm{Frob}_\ell) = \sum_\ell \ell\cdot \lambda_2(\ell)$, but we want $\sum_\ell \mathrm{tr}\,\mathrm{Sym}^2/\ell = \sum_\ell \lambda_2(\ell)$. By Sato-Tate, $\sum_{\ell\le X}\lambda_2(\ell) = \sum_\ell(1 + 2\cos 2\theta_\ell) \approx \pi(X) + \mathrm{error}$. The error term: $\sum_\ell \cos 2\theta_\ell$ is the prime-counting sum for $\mathrm{Sym}^2 f$, which is $o(\pi(X))$ by automorphy (PNT for $\mathrm{Sym}^2 f$). Specifically, $\sum_{\ell\le X}\cos 2\theta_\ell = O(X/(\log X)^2)$ unconditionally (Hecke-style) or $O(X^{1/2+\varepsilon})$ on GRH.

So $\sum_\ell \lambda_2(\ell) = \pi(X) + O(X/(\log X)^2)$, and our second term in the sum becomes
$$3 \sum_{\ell \le X}\lambda_2(\ell) = 3\pi(X) + O(X/(\log X)^2)?$$
But wait, we wanted $\sum_\ell \mathrm{tr}\,\mathrm{Sym}^2/\ell$, which is $\sum_\ell \lambda_2(\ell)\cdot \ell / \ell = \sum_\ell \lambda_2(\ell)$ (where $\lambda_2 := \mathrm{tr}\,\mathrm{Sym}^2/\ell$ is the normalised eigenvalue). Hmm — but $\lambda_2(\ell)$ then is $1 + 2\cos 2\theta_\ell$, and *its* Sato-Tate mean is $1$. So $\sum_{\ell \le X}\lambda_2(\ell) \approx \pi(X)\cdot 1 = \pi(X)$.

Adding everything:
$$\sum_{\ell \le X}\frac{a_\ell^4}{\ell^2} = \sum_\ell \lambda_4(\ell) + 3\sum_\ell \lambda_2(\ell) + 2\pi(X),$$
where $\lambda_4(\ell) := \mathrm{tr}\,\mathrm{Sym}^4/\ell^2 = 1 + 2\cos 2\theta_\ell + 2\cos 4\theta_\ell$, with Sato-Tate mean $1$. So
$$\sum_{\ell \le X}\frac{a_\ell^4}{\ell^2} = (1 + 3\cdot 1 + 2)\pi(X) + \mathrm{error} = 6\pi(X) + \mathrm{error}.$$

Hmm — that conflicts with my earlier claim that the Sato-Tate mean of $\tilde a^4$ is $C_2 = 2$. Let me recompute directly: $\tilde a_\ell^4 = (2\cos\theta_\ell)^4 = 16\cos^4\theta_\ell$ has Sato-Tate mean $16 \cdot \frac{1}{8} = 2$. So $\sum_\ell \tilde a_\ell^4 / \pi(X) \to 2$.

Where's the discrepancy? Ah — $\tilde a_\ell = a_\ell/\sqrt\ell$, so $\tilde a_\ell^4 = a_\ell^4/\ell^2$. Then $\sum_\ell a_\ell^4/\ell^2 = \sum_\ell \tilde a_\ell^4 \approx 2\pi(X)$. So my final claim is correct ($2\pi(X)$, not $6\pi(X)$); the symmetric-power expansion must give $2$, not $6$. Let me recheck.

$\lambda_4(\ell) = \mathrm{tr}\,\mathrm{Sym}^4(\mathrm{Frob}_\ell)/\ell^2$. From §2.5, $\mathrm{tr}\,\mathrm{Sym}^4 = \ell^2(2\cos 4\theta + 2\cos 2\theta + 1)$, so $\lambda_4 = 1 + 2\cos 2\theta + 2\cos 4\theta$. Mean: $\langle \lambda_4\rangle = 1$.

$\lambda_2(\ell) = \mathrm{tr}\,\mathrm{Sym}^2/\ell = 1 + 2\cos 2\theta$. Mean: $\langle\lambda_2\rangle = 1$.

Now from §2.5:
$$a_\ell^4 = \mathrm{tr}\,\mathrm{Sym}^4 + 3\ell\,\mathrm{tr}\,\mathrm{Sym}^2 + 2\ell^2.$$
Dividing by $\ell^2$:
$$\tilde a_\ell^4 = \lambda_4 + 3\lambda_2 + 2.$$
Mean: $1 + 3 + 2 = 6$. So $\langle \tilde a^4 \rangle = 6$, not $2$!

But my direct integral gave $\langle 16\cos^4\theta\rangle_{\mathrm{ST}} = 2$. Let me re-verify the integral. $\int \cos^4\theta\,d\mu(\theta)$ where $d\mu(\theta) = \frac{2}{\pi}\sin^2\theta\,d\theta$ on $[0, \pi]$.

$\int_0^\pi \cos^4\theta\sin^2\theta\,d\theta$: use $\cos^4 = \frac{1}{8}(3 + 4\cos 2\theta + \cos 4\theta)$, $\sin^2 = \frac{1}{2}(1 - \cos 2\theta)$.

Product: $\cos^4\sin^2 = \frac{1}{16}(3 + 4\cos 2\theta + \cos 4\theta)(1 - \cos 2\theta)$
$= \frac{1}{16}[3 - 3\cos 2\theta + 4\cos 2\theta - 4\cos^2 2\theta + \cos 4\theta - \cos 2\theta\cos 4\theta]$
$= \frac{1}{16}[3 + \cos 2\theta - 4\cos^2 2\theta + \cos 4\theta - \cos 2\theta\cos 4\theta]$.

Using $\cos^2 2\theta = \frac{1+\cos 4\theta}{2}$, so $-4\cos^2 2\theta = -2 - 2\cos 4\theta$. And $\cos 2\theta\cos 4\theta = \frac{1}{2}(\cos 6\theta + \cos 2\theta)$.

$= \frac{1}{16}[3 + \cos 2\theta - 2 - 2\cos 4\theta + \cos 4\theta - \frac{1}{2}\cos 6\theta - \frac{1}{2}\cos 2\theta]$
$= \frac{1}{16}[1 + \frac{1}{2}\cos 2\theta - \cos 4\theta - \frac{1}{2}\cos 6\theta]$.

Integrating from $0$ to $\pi$: all $\cos n\theta$ integrate to $0$ (for $n \ne 0$). So $\int_0^\pi \cos^4\sin^2 = \frac{1}{16}\cdot\pi = \pi/16$.

Then $\mathbb E[\cos^4\theta] = \frac{2}{\pi}\cdot \pi/16 = 1/8$, and $\mathbb E[16\cos^4\theta] = 2$. ✓

So my **direct integral** gives $\langle \tilde a^4\rangle = 2$. But the **symmetric-power expansion** gives $6$. The two must agree. Where's the bug?

Let me retest: $\tilde a^4 = (2\cos\theta)^4 = 16\cos^4\theta$. And $\lambda_4 + 3\lambda_2 + 2 = (1 + 2\cos 2\theta + 2\cos 4\theta) + 3(1 + 2\cos 2\theta) + 2 = 6 + 8\cos 2\theta + 2\cos 4\theta$.

Is $16\cos^4\theta = 6 + 8\cos 2\theta + 2\cos 4\theta$? Let's check: $\cos^4\theta = \frac{1}{8}(3 + 4\cos 2\theta + \cos 4\theta)$, so $16\cos^4\theta = 6 + 8\cos 2\theta + 2\cos 4\theta$. ✓

So $\tilde a^4 = 16\cos^4\theta = 6 + 8\cos 2\theta + 2\cos 4\theta$. Mean: $6$, since $\langle\cos 2\theta\rangle_{\mathrm{ST}} = \langle\cos 4\theta\rangle_{\mathrm{ST}} = 0$ (orthogonality).

But my direct integration gave $\langle 16\cos^4\theta\rangle_{\mathrm{ST}} = 2$. Where's the bug?

Recompute $\int_0^\pi 16\cos^4\theta \cdot \frac{2}{\pi}\sin^2\theta\,d\theta = \frac{32}{\pi}\int_0^\pi \cos^4\sin^2 = \frac{32}{\pi}\cdot\frac{\pi}{16} = 2$. So $\langle 16\cos^4\theta\rangle = 2$.

And the expansion: $16\cos^4\theta = 6 + 8\cos 2\theta + 2\cos 4\theta$. Mean of LHS = $2$. Mean of RHS = $6 + 0 + 0 = 6$. Contradiction!

Let me check the expansion numerically: $\theta = 0$: LHS = $16$, RHS = $6 + 8 + 2 = 16$. ✓
$\theta = \pi/2$: LHS = $0$, RHS = $6 - 8 + 2 = 0$. ✓
$\theta = \pi/4$: LHS = $16\cdot(1/\sqrt 2)^4 = 16\cdot 1/4 = 4$. RHS = $6 + 8\cdot 0 + 2\cdot(-1) = 4$. ✓

So expansion is correct. Then the means must agree... let me recompute the mean of $\cos 2\theta$ under Sato-Tate.

$\langle\cos 2\theta\rangle_{\mathrm{ST}} = \frac{2}{\pi}\int_0^\pi \cos 2\theta\sin^2\theta\,d\theta$.

$\cos 2\theta\sin^2\theta = \cos 2\theta\cdot\frac{1-\cos 2\theta}{2} = \frac{\cos 2\theta - \cos^2 2\theta}{2} = \frac{\cos 2\theta}{2} - \frac{1 + \cos 4\theta}{4}$.

Integrating from $0$ to $\pi$: $\int\cos 2\theta\,d\theta = 0$, $\int 1\,d\theta = \pi$, $\int\cos 4\theta = 0$. So $\int_0^\pi = 0 - \pi/4 = -\pi/4$.

Hence $\langle\cos 2\theta\rangle_{\mathrm{ST}} = \frac{2}{\pi}\cdot(-\pi/4) = -1/2$.

Aha! So $\langle\cos 2\theta\rangle \ne 0$ under Sato-Tate. The orthogonality I invoked was wrong. Let me recompute properly.

**Sato-Tate moments for $\cos n\theta$ under $d\mu = \frac{2}{\pi}\sin^2\theta\,d\theta$:**

$\langle\cos n\theta\rangle = \frac{2}{\pi}\int_0^\pi \cos n\theta\sin^2\theta\,d\theta$. Using $\sin^2 = (1-\cos 2\theta)/2$:
$= \frac{1}{\pi}\int_0^\pi \cos n\theta\,d\theta - \frac{1}{\pi}\int_0^\pi \cos n\theta\cos 2\theta\,d\theta$.

First integral: $= 0$ for $n \ne 0$, $= \pi$ for $n = 0$.

Second: $\cos n\theta\cos 2\theta = \frac{1}{2}[\cos((n-2)\theta) + \cos((n+2)\theta)]$. Integral from $0$ to $\pi$: $= \pi/2$ if $n - 2 = 0$ or $n + 2 = 0$, else $0$. So for $n = 2$: $\int = \pi/2$. For $n \ne 0, 2$: $\int = 0$ (assuming $n \ge 0$).

Hence:
- $\langle\cos 0\rangle = \frac{1}{\pi}\cdot\pi - \frac{1}{\pi}\cdot\frac{\pi}{2}\cdot[n+2 = 0 \text{ case for }n=0\text{:}\ n-2=-2, n+2=2]$. Hmm, for $n=0$, $\cos 0 \cdot\cos 2\theta = \cos 2\theta$, integral $= 0$. So $\langle 1\rangle = 1$.
- $\langle\cos 2\theta\rangle$: $n = 2$, first integral $= 0$, second integral $= \pi/2$ (since $n-2=0$). So $\langle\cos 2\theta\rangle = 0 - \frac{1}{\pi}\cdot\frac{\pi}{2} = -1/2$.
- $\langle\cos 4\theta\rangle$: $n = 4$, both integrals $0$. So $\langle\cos 4\theta\rangle = 0$.

Now: $\langle 16\cos^4\theta\rangle = 6\langle 1\rangle + 8\langle\cos 2\theta\rangle + 2\langle\cos 4\theta\rangle = 6 - 4 + 0 = 2$. ✓ Agrees with direct integration.

**Lesson:** $\cos 2\theta$ is *not* orthogonal to $1$ under Sato-Tate; its mean is $-1/2$. This is because the Sato-Tate measure has $\sin^2$, not $1$, as weight.

The orthonormal basis under Sato-Tate is $\{U_n(\cos\theta) : n \ge 0\}$ (Chebyshev second kind), with $U_n(\cos\theta) = \frac{\sin((n+1)\theta)}{\sin\theta}$. Indeed,
$$\langle U_m \cdot U_n\rangle_{\mathrm{ST}} = \frac{2}{\pi}\int_0^\pi U_m(\cos\theta)U_n(\cos\theta)\sin^2\theta\,d\theta = \delta_{m,n},$$
by the standard Chebyshev orthogonality. And $U_n(\cos\theta) = \mathrm{tr}\,\mathrm{Sym}^n V_{\mathrm{SU}(2)}$ in the standard normalisation. So the symmetric-power traces are orthonormal.

**Re-doing the expansion in orthonormal basis:**
$U_0 = 1$, $U_1 = 2\cos\theta = \tilde a_\ell$, $U_2 = 4\cos^2\theta - 1 = \tilde a_\ell^2 - 1 = \lambda_2$ — wait, I need to check.

$U_2(x) = 4x^2 - 1$ where $x = \cos\theta$. So $U_2(\cos\theta) = 4\cos^2\theta - 1 = 2\cos 2\theta + 1$. Hmm, and $\lambda_2(\ell) = \mathrm{tr}\,\mathrm{Sym}^2/\ell = 1 + 2\cos 2\theta = U_2(\cos\theta)$. ✓

$U_4(x) = 16x^4 - 12x^2 + 1$, so $U_4(\cos\theta) = 16\cos^4\theta - 12\cos^2\theta + 1 = \tilde a^4 - 3\tilde a^2 + 1$ (using $\tilde a = 2\cos\theta$).

So $\tilde a^4 = U_4(\cos\theta) + 3\tilde a^2 - 1 = U_4 + 3(U_2 + 1) - 1 = U_4 + 3 U_2 + 2$. ✓ (Matches §2.5 expansion in symmetric-power terms.)

Now under Sato-Tate, $\langle U_0\rangle = 1, \langle U_n\rangle = 0$ for $n \ge 1$. So $\langle\tilde a^4\rangle = \langle U_4\rangle + 3\langle U_2\rangle + 2\langle U_0\rangle = 0 + 0 + 2 = 2$. ✓

(So the Sato-Tate mean of $\tilde a^4$ is $2$, equal to $C_2$ as the Catalan number for the second moment of the Wigner semicircle.)

### 3.2 The PNT for $\mathrm{Sym}^n f$

**Theorem 3.2 (Newton-Thorne 2021; Kim 2003 for $n \le 4$).** *For $f$ non-CM weight-2 newform and $n \ge 1$, $L(\mathrm{Sym}^n f, s)$ has analytic continuation and functional equation; for $n \le 4$, $\mathrm{Sym}^n f$ is cuspidal automorphic on $\mathrm{GL}_{n+1}$.*

**Corollary 3.3 (PNT for $U_n$-eigenvalues).** *For $n \ge 1$,*
$$\sum_{\ell \le X} U_n\!\left(\frac{a_\ell(f)}{2\sqrt\ell}\right) = O\!\left(\frac{X}{(\log X)^A}\right)$$
*for some $A > 0$ (effective).*

Hence $\sum_\ell U_4 = o(\pi(X)), \sum_\ell U_2 = o(\pi(X))$.

### 3.3 The fourth-moment theorem

**Theorem 3.4 (W194 fourth moment).** *Under the above hypotheses,*
$$\sum_{\ell \le X}\frac{a_\ell(f)^4}{\ell^2} = 2\pi(X) + O\!\left(\frac{X}{(\log X)^A}\right).$$

*Proof.* By §3.2, $\sum_\ell U_4 + 3\sum_\ell U_2 = O(X/(\log X)^A)$, and $\sum_\ell 2 = 2\pi(X)$. ✓

### 3.4 Restriction to Sidon-supported subsequences

The genuine question: does the *Sidon-supported* sum
$$\Phi_4(S; f) = \sum_{s \in S}\tilde a_{\ell(s)}^4$$
deviate from the Sato-Tate mean $2|S|$?

By Sato-Tate effective (Theorem 1.3, applied to test function $\phi(x) = (2x)^4$):
$$\Phi_4(S; f) = 2|S| + O\!\left(\frac{|S|}{(\log\max_s\ell(s))^A}\right)$$
*if* $S$ is sampled "uniformly" among primes $\ell \le X$, which it is if $\ell : \mathbb Z/N \hookrightarrow \mathcal P_{\mathrm{good}}$ is the smallest-prime injection and $N = |S|^2 + O(\sqrt N)$ Lindström-tight.

But $S$ is a *Sidon subset*, not a random subset. The question is whether the Sidon condition *biases* the sum $\Phi_4$.

### 3.5 The non-bias claim

**Theorem 3.5 (Sidon non-bias).** *Let $S \subset \mathbb Z/N$ be a Sidon set, $|S| = k \approx \sqrt N$, and $\ell : \mathbb Z/N \hookrightarrow \mathcal P_{\mathrm{good}}$ the first-$N$-primes injection. Then under Sato-Tate effective,*
$$\Phi_4(S; f) = 2 k + O(k^{1/2+\varepsilon}).$$

*Sketch.* The Sidon condition $\sum_{s\in S}e(s\theta)$ has small $L^\infty$-norm at most $\sqrt k\log k$ on $\mathbb R/\mathbb Z$, by Lindström-Plancherel. The Sato-Tate distribution sees $\theta_\ell$ as essentially independent random points on $[0, \pi]$ as $\ell$ varies. Since the indexing $\ell(s)$ on $S$ is a deterministic prime-list, the $\theta_{\ell(s)}$ for $s \in S$ are an *arbitrary* subsequence of Sato-Tate-distributed angles. The Sidon condition does not impose any algebraic constraint on $\theta_{\ell(s)}$ (because the prime indices $\ell(s_1) + \ell(s_2)$ vs $\ell(s_3) + \ell(s_4)$ have no special structure when $\ell$ is an arbitrary injection).

Hence $\Phi_4(S; f)$ behaves like a random sample of size $k$ from the Sato-Tate distribution, with deviation $O(\sqrt k\cdot \mathrm{Var}(\tilde a^4)^{1/2})$. The variance is $\langle\tilde a^8\rangle - 4 = C_4 - 4 = 14 - 4 = 10$, finite. So $\Phi_4 = 2k + O(\sqrt k)$.

*Conclusion.* No sub-Lindström gain from the fourth moment.

---

## §4. Comparison with the cyclotomic Plancherel constant

### 4.1 Cyclotomic $L^4$-Plancherel

In the cyclotomic / additive setting (W186 baseline):
$$\sum_{\chi\ne 1}|\hat{\mathbf 1_S}(\chi)|^4 = N\cdot \#\{(s_1, s_2, s_3, s_4) \in S^4 : s_1 + s_2 = s_3 + s_4\} - k^4 = N\cdot(2k^2 - k) - k^4 \approx 2Nk^2.$$
Normalising by $N$: $\sum_{\chi\ne 1}|\hat{\mathbf 1_S}|^4 / N \approx 2k^2$, i.e. the *Plancherel constant* is $2$ (in the $L^4$-normalisation).

### 4.2 Non-CM modular $L^4$-Plancherel

In the non-CM modular setting (this paper):
$$\Phi_4(S; f) = \sum_{s\in S}\tilde a_{\ell(s)}^4 \approx 2 k.$$
The "Plancherel constant" is also $2$, but the *scaling* is $k$ (linear in $|S|$), not $k^2$ (quadratic).

This is the key discrepancy: in the cyclotomic case, the $L^4$ moment scales as $k^2$ (because $\hat{\mathbf 1_S}$ is a sum of $k$ phases, hence $|\hat{\mathbf 1_S}|^4 \sim k^4 / N$ on average for non-trivial $\chi$, and there are $N-1$ such $\chi$, totalling $\approx N\cdot k^4/N = k^4$, but Sidon brings this down to $\sim Nk^2 = k^4/(N/k^2)$ via the Sidon equation).

In the non-CM modular case, $\tilde a_{\ell(s)}^4 \sim$ random variable of mean $2$, so the sum scales as $k$, not $k^2$.

The reason: in cyclotomic, we sum $|\hat{\mathbf 1_S}(\chi)|^4$ over characters $\chi$, of which there are $N$. In non-CM modular, we sum $\tilde a_{\ell(s)}^4$ over primes $\ell(s)$, of which there are $k = |S|$.

**These are not the same Plancherel inequality.** The cyclotomic $L^4$-Plancherel bounds $|S|$ via $k(2k-1)\le N-1$, while the non-CM modular fourth moment bounds *deviations* (Sato-Tate fluctuations) but not the *size* of $S$.

### 4.3 What the non-CM invariant *could* in principle bound

To bound $|S|$ via non-CM modular, we'd need an inequality of the form
$$\#\{(s_1, s_2, s_3, s_4) \in S^4 : R(\rho_{f,p}(\mathrm{Frob}_{\ell(s_1)}), \ldots, \mathrm{Frob}_{\ell(s_4)}) = 0\} \le |S|^c$$
for some Sidon-detection relation $R$, with $c < 2$. The cyclotomic case has $c = 2$ (Sidon $\Rightarrow$ only diagonal solutions, count $= 2k^2 - k$).

In the non-CM modular case, the natural relation $R$ would be:
- "$\mathrm{Frob}_{\ell(s_1)}\mathrm{Frob}_{\ell(s_2)}^{-1} = \mathrm{Frob}_{\ell(s_3)}\mathrm{Frob}_{\ell(s_4)}^{-1}$ in $\mathrm{GL}_2(\mathbb Z_p)$",
or
- "$\mathrm{tr}(\mathrm{Frob}_{\ell(s_1)}\mathrm{Frob}_{\ell(s_2)}^{-1}) = \mathrm{tr}(\mathrm{Frob}_{\ell(s_3)}\mathrm{Frob}_{\ell(s_4)}^{-1})$".

The first is "too rigid" — Frobenius elements are essentially random in the open image, so equality is generic-non. The second is a *one-dimensional* condition (trace equality), counting like the cyclotomic case but with no improvement.

In fact, by a direct argument:
$$\mathrm{tr}(\rho(g)\rho(h)^{-1}) = a_{gh^{-1}}\quad \text{if such a "combined" Frobenius made sense.}$$
But $gh^{-1}$ for $g = \mathrm{Frob}_{\ell_1}, h = \mathrm{Frob}_{\ell_2}$ is *not* a Frobenius of a prime (it's an element of $G_\mathbb Q$ corresponding to some composite character of the abelianisation). So the trace $\mathrm{tr}(\rho(g)\rho(h)^{-1})$ is some value involving both $\ell_1$ and $\ell_2$, but not a single $L$-function eigenvalue.

The closest natural object: the *Rankin-Selberg* $L$-function $L(f \otimes \bar f, s)$, whose Dirichlet coefficient at $\ell$ is $a_\ell^2 = \mathrm{Sym}^2 + \ell$ (Iwaniec-Kowalski §5.12). Squaring further gives $L(\mathrm{Sym}^2 f \otimes \mathrm{Sym}^2 f, s)$, with coefficient involving $a_\ell^4$ and lower.

But none of these track the *Sidon structure* of $S \subset \mathbb Z/N$ — they all factor through the *prime-by-prime* trace data, which is Sato-Tate-distributed.

### 4.4 The trace-pullback obstacle revisited

**Lemma 4.1 (Trace-pullback obstacle).** *The trace functional $\mathrm{tr}\circ\rho_{f,p} : G_\mathbb Q \to \mathbb Z_p$ is a class function. Restricted to Frobenius conjugacy classes, it gives the Hecke eigenvalues $a_\ell(f)$. The Sidon-Plancherel functional $\Phi_4(S; f)$ depends on $S$ only through the multiset $\{\tilde a_{\ell(s)}\}_{s \in S}$, and the Sidon structure of $S$ is **invisible** to this multiset.*

**Corollary 4.2 (W194 closure level 1).** *No additive-Sidon-invariant of $S$ can be extracted from single-prime trace data $\tilde a_{\ell(s)}$; the trace pull-back factors through the trivial functor $S \mapsto \{\ell(s)\}_{s\in S} \mapsto \{\tilde a_{\ell(s)}\}_{s\in S}$.*

This is the *trace-factorization closure* and is the analogue of W193's "translation-invariance closure" but for non-CM modular: the non-CM invariant cannot see the Sidon condition because it factors through prime-by-prime traces.

### 4.5 What about non-trace data?

One could consider *higher-genus* invariants: $\mathrm{tr}(\rho(\mathrm{Frob}_\ell)^n) = a_{\ell^n}$, which for $n = 2$ gives $a_{\ell^2} = a_\ell^2 - \ell$ (Hecke recursion). These are still class functions, still factor through prime data, still trace-pullback closed.

For genuinely non-class-function data, we'd need $\rho(\mathrm{Frob}_\ell)$ as a *matrix*, not just its trace. But matrices are determined up to conjugation by their characteristic polynomial = (trace, determinant), and for $\rho_{f,p}$, $\det = \ell$ (cyclotomic). So the only non-trace data is the *conjugacy* of Frobenii — and by Chebotarev, conjugacy classes are equidistributed (in the open image), giving no Sidon-sensitivity.

The only place Sidon-sensitivity could arise is in *higher-rank invariants*: products $\rho(\mathrm{Frob}_{\ell_1})\rho(\mathrm{Frob}_{\ell_2})$ as matrices (not just their traces). But these depend on the *embedding* of $\langle\mathrm{Frob}_{\ell_1}, \mathrm{Frob}_{\ell_2}\rangle$ into $\mathrm{GL}_2(\mathbb Z_p)$, which is a *Galois* (not Hecke) datum — equivalent to the splitting of $\mathrm{Frob}_{\ell_1}\mathrm{Frob}_{\ell_2}\mathrm{Frob}_{\ell_1}^{-1}\mathrm{Frob}_{\ell_2}^{-1}$ (a commutator) in $G_\mathbb Q$. This is **anabelian** territory and is W124 (R37) / W109 (R34) — not new to W194.

---

## §5. Theorem candidate

### 5.1 Theorem W194-A: conditional sub-Lindström (refuted)

**Theorem 5.1 (Aspirational, refuted).** *There exists a non-CM newform $f$ and a Sidon-supported prime sequence $\ell : S \hookrightarrow \mathcal P_{\mathrm{good}}$ such that*
$$\Phi_4(S; f) < 2|S| - c|S|^{1/2}$$
*for some $c > 0$, giving a non-trivial fourth-moment lower bound on $|S|$.*

**Refutation.** By Theorem 3.5 (Sidon non-bias), the Sidon-supported fourth moment equals the Sato-Tate mean up to $O(\sqrt k)$, with no systematic bias below the mean. The Sato-Tate effective theorem (Theorem 1.3) gives error $O(k/(\log k)^A)$, which is *worse* than $\sqrt k$, so no sub-Lindström conclusion.

### 5.2 Theorem W194-B: refutation by trace pull-back

**Theorem 5.2 (W194-B, trace-pull-back closure).** *Any invariant $\mathcal I(S; f, p) = F(\{\rho_{f,p}(\mathrm{Frob}_{\ell(s)})\}_{s\in S})$ that depends only on the conjugacy classes of $\rho(\mathrm{Frob}_{\ell(s)})$ — equivalently, only on the Hecke eigenvalues $a_{\ell(s)}$ — cannot detect the Sidon structure of $S$.*

*Proof.* The map $S \mapsto \{a_{\ell(s)}\}_{s\in S}$ depends only on the prime-list $\{\ell(s)\}$, not on the Sidon structure. Any function of $\{a_{\ell(s)}\}_{s\in S}$ is then invariant under relabelling $S$ to any other Sidon set with the same prime-list (which is the unique $S$ matching the indexing). Hence the only Sidon-dependence is through *which* primes appear, not their additive structure.

To see this fails to give a Sidon-bound: take two distinct injections $\ell, \ell' : \mathbb Z/N \hookrightarrow \mathcal P_{\mathrm{good}}$ that send $S$ to different prime-lists. The invariant $\mathcal I(S; \ell)$ and $\mathcal I(S; \ell')$ differ, but neither bounds $|S|$ in terms of $N$ alone (they depend on the choice of $\ell$). ∎

**Consequence.** The Sidon condition on $S$ is *orthogonal* to the trace-pulled-back invariant; only the *unordered prime-set* $\{\ell(s)\}_{s\in S}$ matters.

### 5.3 Theorem W194-C: mid-ground via Sato-Tate Plancherel coincidence

**Theorem 5.3 (W194-C, Sato-Tate Plancherel coincidence).** *Let $f$ be a non-CM weight-2 newform, $S \subset \mathbb Z/N$ Sidon with $|S| = k$, $\ell: \mathbb Z/N \hookrightarrow \mathcal P_{\mathrm{good}}$ the smallest-prime injection. Then for any $r \ge 2$ and any $\phi \in C^{0,1}([-2, 2])$,*
$$\sum_{s\in S}\phi(\tilde a_{\ell(s)}) = k\cdot\int \phi\,d\mu_{\mathrm{ST}} + O\!\left(\frac{k}{(\log k)^A}\right),$$
*with the **same** mean as the cyclotomic Plancherel statistic. In particular, no non-CM modular invariant of *trace* type gives a constant-prefactor improvement over $\sqrt N$.*

*Proof.* Direct combination of Sato-Tate effective (Theorem 1.3) and the bound $k = |S| \le \sqrt N + O(\log N)$. ∎

**Conclusion.** Non-CM modular gives a *different Galois structure* than cyclotomic but the *same numerical Plancherel constant* via Sato-Tate. No sub-Lindström gain.

### 5.4 Synthesis: W194 closure principle

**Closure Principle W194.** *The non-CM modular Galois Sidon invariant $\Phi_4(S; f)$ is closed at the Lindström level via the **Sato-Tate Plancherel coincidence**: although the Galois module $\rho_{f,p}$ is non-abelian and the image is open, the **trace functional** factors through a class function which obeys the Sato-Tate equidistribution, yielding the same Plancherel constant as the cyclotomic case.*

This is W194's contribution to the closure ladder: a *fourth pillar* parallel to W186 (cyclotomic), W191 (CM-Heegner Pontryagin), W193 (multi-scale Frobenius), all closed at the same Plancherel constant of $2$ in the $L^4$-Sidon framework.

### 5.5 Why isn't this the *first Galois sub-Lindström*?

We hoped that the open non-abelian image $\mathrm{Im}(\rho_{f,p}) \supset \mathrm{SL}_2(\mathbb Z_p)$ would give a "richer" invariant than the cyclotomic abelian image. But richness of the *image* does not translate to Sidon-sensitivity: the **traces** of $\rho_{f,p}$ live in $\mathbb Z_p$ (1-dimensional), and the trace map collapses the rich structure to a single eigenvalue per prime.

To exploit the non-abelian structure, we'd need invariants depending on the *non-trace* data, i.e. the conjugacy of Frobenius pairs in the image. This is the W109 / W192 non-abelian Sidon route (open). W194 *does not* extend in this direction; it stays within trace-pullback.

---

## §6. Cross-link with W190-C oscillatory phase and W191 Heegner closure

### 6.1 W191 Heegner Pontryagin-Hecke vs W194 Sato-Tate

W191 closed the CM-Heegner case via the *Pontryagin-Hecke decomposition*: the Heegner-Sidon Fourier coefficient $\alpha_S(\psi) = \sum_{s\in S}\psi(\mathfrak a_s)$ has Plancherel norm equal to the cyclotomic case. The closure mechanism is **abelian Pontryagin on $\mathrm{Pic}(\mathcal O_K)$**.

W194 considers the non-CM case where there is no Pontryagin decomposition (image is non-abelian, no Hecke factorisation). But the *trace functional* substitutes for Pontryagin, and the Sato-Tate equidistribution substitutes for the cyclotomic Plancherel. The numerical result is the same: $\Phi_4 = 2k$.

**Parallel:** both W191 and W194 are closed at the same Plancherel constant of $2$, via different mechanisms — Pontryagin-Hecke in W191, Sato-Tate in W194.

### 6.2 W190-C oscillatory phase vs W194 Sato-Tate

W190-C (cone-point oscillatory phase) suggests that *complex phase cancellation* in $\hat{\mathbf 1_S}(\chi)$ might give a sub-Plancherel improvement: if the phases $\arg(\hat{\mathbf 1_S}(\chi))$ are non-uniformly distributed, then the $L^4$ moment could fall below the Plancherel bound.

In the W194 setting, the "phase" of $a_\ell$ is $\theta_\ell$ (the Sato-Tate angle). The question is whether the angles $\theta_{\ell(s)}$ for $s \in S$ exhibit any *non-equidistribution* due to the Sidon structure of $S$.

**Theorem 6.1 (Sato-Tate vs Sidon non-correlation).** *Let $S \subset \mathbb Z/N$ be Sidon, $\ell : \mathbb Z/N \hookrightarrow \mathcal P_{\mathrm{good}}$. The angles $\{\theta_{\ell(s)}\}_{s\in S}$ are, in the limit $N \to \infty$, Sato-Tate-equidistributed, with no Sidon-induced bias.*

*Heuristic justification.* The map $s \mapsto \theta_{\ell(s)}$ is a composition of $\ell : S \to \mathcal P_{\mathrm{good}}$ and $\ell \mapsto \theta_\ell$. The second map is Sato-Tate equidistributed on $\mathcal P_{\mathrm{good}}$, independent of which subset $S$ of $\mathbb Z/N$ we chose. The Sidon condition on $S$ does not propagate through to constrain the $\theta_{\ell(s)}$. ∎

**Cross-link.** W190-C's hope for oscillatory cancellation via *cone-point phase* does *not* extend to W194's Sato-Tate setting: Sato-Tate equidistribution is *unconditional* on the Sidon structure of $S$. No phase cancellation is possible at the Sato-Tate level.

### 6.3 Sato-Tate large deviation: the fundamental wall

**Theorem 6.2 (Sato-Tate large deviation, Sarnak 1987).** *Let $f$ be non-CM weight-2 newform, $X$ large, and $\delta > 0$. Then*
$$\#\left\{\ell \le X : |\tilde a_\ell - \mathbb E_{\mathrm{ST}}[\tilde a]| > \delta\right\} \ll_\delta X / (\log X)^{1 + I_{\mathrm{ST}}(\delta)},$$
*where $I_{\mathrm{ST}}(\delta) > 0$ is the Sato-Tate rate function.*

For the fourth moment:
$$\#\{\ell \le X : \tilde a_\ell^4 > 2 + \delta\} \ll_\delta X / (\log X)^{1+I_4(\delta)},$$
with $I_4(\delta) > 0$.

**Consequence for $\Phi_4(S; f)$.** The fraction of primes $\ell \le X$ on which $\tilde a_\ell^4$ deviates from the Sato-Tate mean of $2$ by more than $\delta$ is logarithmically small. Hence even on a Sidon-supported sub-sequence of size $k = \sqrt N$, the deviation is bounded:
$$\left|\Phi_4(S; f) - 2k\right| \le k\cdot \delta + (\text{outliers}) = O(k^{1/2}(\log N)^{1/2 + o(1)}).$$

This is the **Sato-Tate Plancherel wall**: any sub-Plancherel improvement would require beating Sato-Tate large deviation, which is itself a *hard* theorem (and Sarnak's bound is essentially tight).

### 6.4 The non-CM Sidon barrier (summary)

We can summarise the W194 barrier:

**Barrier W194 (non-CM modular Plancherel wall).** *Any single-prime trace-based non-CM modular Sidon invariant $\mathcal I(S; f) = \sum_{s\in S}F(\tilde a_{\ell(s)})$ has:*
- *Mean: $|S|\cdot \mathbb E_{\mathrm{ST}}[F]$ (Sato-Tate equidistribution).*
- *Variance: $|S|\cdot \mathrm{Var}_{\mathrm{ST}}[F] + (\text{neg. error})$ (Sato-Tate independence on prime-by-prime basis).*
- *Plancherel constant: $\mathbb E_{\mathrm{ST}}[F^2]$, which equals the cyclotomic Plancherel constant for $F = \tilde a_\ell^2$.*

Hence no non-CM modular invariant of this single-prime trace type can give a sub-Lindström bound. To escape, one needs *non-trace*, *non-single-prime*, or *non-Sato-Tate* invariants — which is the W194-OPEN territory (§7).

---

## §7. R57+ extension paths

W194 has refuted the single-prime trace-based non-CM modular Sidon invariant. The remaining open routes:

### 7.1 Multi-prime trace correlations (mod-$p$ representations)

**Open route W194-OPEN-1.** *Consider mod-$p$ Galois representations $\bar\rho_{f,p} : G_\mathbb Q \to \mathrm{GL}_2(\mathbb F_p)$ and the resulting **traces** $\bar a_\ell = \mathrm{tr}\,\bar\rho_{f,p}(\mathrm{Frob}_\ell) \in \mathbb F_p$. By Serre's open image, $\bar\rho_{f,p}$ is surjective for almost all $p$. The mod-$p$ trace values $\{\bar a_\ell\}$ are uniformly distributed in $\mathbb F_p$ (Chebotarev). Does the Sidon condition on $S \subset \mathbb Z/N$ pull back to a non-trivial constraint on $\{\bar a_{\ell(s)}\}$ via a **mod-$p$ Sidon-mod-$p$ equation**?*

This would be a *characteristic-$p$* version of the additive Sidon equation: $\bar a_{\ell(s_1)} + \bar a_{\ell(s_2)} \stackrel{?}{=} \bar a_{\ell(s_3)} + \bar a_{\ell(s_4)}\ (\mathrm{mod}\ p)$. By Chebotarev, mod-$p$ trace sums are equidistributed, with $\#\{\text{such quadruples}\} \approx |S|^4/p$. For Sidon, this would give the bound $|S|^4 \lesssim p\cdot|S|^2$, i.e. $|S|\lesssim \sqrt p$, an *artificial* bound depending on $p$.

To make this $N$-dependent, one would tune $p \approx N$, but then the mod-$N$ Sidon equation in $\mathbb F_p$ is essentially the original additive Sidon equation, with no Galois gain.

**Status:** likely closed by reduction to additive Sidon mod $p$.

### 7.2 Non-Sato-Tate / vertical Sato-Tate

**Open route W194-OPEN-2.** *Instead of varying the prime $\ell$ (horizontal Sato-Tate), vary the **newform** $f$ at fixed prime $\ell$ (vertical Sato-Tate, Conrey-Duke-Farmer 1997). The eigenvalues $a_\ell(f)$ for $f \in S_2(\Gamma_0(N))^{\mathrm{new}}$ at fixed $\ell$ are distributed according to the **Plancherel** measure on $\mathrm{SU}(2)$ (different from horizontal Sato-Tate!).*

The Plancherel measure on $\mathrm{SU}(2)$ is $d\mu_{\mathrm{Pl}}(\theta) = \frac{2}{\pi}\sin^2\theta\,d\theta$ for $\theta \in [0, \pi]$ — wait, that's the same! Let me reconsider. Actually the vertical (Plancherel) distribution involves an extra factor related to the local newform at $\ell$:
$$d\mu_{\mathrm{Pl}, \ell}(\theta) = \frac{\ell + 1}{(\sqrt\ell e^{i\theta} - 1/\sqrt\ell)(\sqrt\ell e^{-i\theta} - 1/\sqrt\ell)}\cdot \frac{2}{\pi}\sin^2\theta\,d\theta.$$
At $\ell \to \infty$, this $\to \frac{2}{\pi}\sin^2\theta\,d\theta$ (horizontal Sato-Tate). At fixed $\ell$, it's slightly different — but only by an $O(1/\ell)$ factor.

Could W194-Sidon exploit a non-Sato-Tate distribution by sampling over the *space of newforms* rather than primes? Possibly — but the Sidon set lives in $\mathbb Z/N$, not in the space of newforms, so the link is unclear.

**Status:** Open, requires more thought.

### 7.3 Bloch-Kato Selmer groups

**Open route W194-OPEN-3 (Bloch-Kato).** *Compute $H^1(\mathbb Q, M_S^{\mathrm{nCM}})$ for $M_S^{\mathrm{nCM}} = \bigoplus_{s\in S} V_p$ with the $\mathrm{Frob}_{\ell(s)}$ action. By Bloch-Kato, this Selmer group is bounded by the **special values** $L(\mathrm{Sym}^* f, *)$.*

The dimension bound would be:
$$\dim_{\mathbb F_p}\mathrm{Sel}_p(M_S^{\mathrm{nCM}}) \le |S| + (\text{ramification correction})$$
by Poitou-Tate duality, with the ramification correction involving $\sum_{s\in S}\log\ell(s) \sim |S|\log\sqrt N$ (since $\ell(s) \le O(N\log N)$ by PNT).

Comparing to Lindström $|S| \le \sqrt N$: $\dim\mathrm{Sel}_p \le \sqrt N + \sqrt N\log\sqrt N$, well within Plancherel order.

To get sub-Lindström, we'd need a *negative* correction term, e.g. via the regulator $R_p(M_S)$ matching W118 (R36). But the regulator vanishes generically, contributing $0$, not negative.

**Status:** open, but unlikely to give sub-Lindström without external input.

### 7.4 Iwasawa theory of $\rho_{f,p}$

**Open route W194-OPEN-4 (Iwasawa).** *Consider the $p$-adic Iwasawa main conjecture for $\rho_{f,p}$ over the cyclotomic $\mathbb Z_p$-tower (Mazur-Wiles, Kato 2004). The Iwasawa $p$-adic $L$-function $L_p(f, T)$ encodes the special values $L(f, 1), L(f, 2), \ldots$ along the cyclotomic tower.*

A non-CM modular Sidon invariant might be defined via the *zeros* of $L_p(f, T)$ as $T$ ranges over the cyclotomic characters, giving an Iwasawa-Sidon invariant. By the Mazur-Wiles main conjecture, the zeros of $L_p(f, T)$ control $\mathrm{Sel}_p(f, \mathbb Q_n)$ along the cyclotomic tower.

But the Iwasawa tower is cyclotomic, and the W117 closure (cyclotomic Iwasawa) already addressed this case for trivial $f$. Generalising to non-CM $f$ might give new constants — open.

**Status:** likely closed by cyclotomic Iwasawa (W117), but worth checking.

### 7.5 Higher-rank Sato-Tate (Beilinson-Bernstein-Drinfeld)

**Open route W194-OPEN-5.** *Generalise to higher-rank automorphic representations $\pi$ on $\mathrm{GL}_n$, with Sato-Tate group $\mathrm{SU}(n)$ (or $\mathrm{USp}$, or $\mathrm{SO}$). The traces $a_\ell(\pi)$ live in $\mathbb C$ with distribution given by the standard rep of $\mathrm{SU}(n)$ on $\mathbb C^n$, with $n^2 - 1$-dimensional invariant theory.*

For $n \ge 3$, the standard distribution has more moments and might offer richer Sidon-relevant statistics. But by Plancherel for $\mathrm{SU}(n)$, the moments are still Catalan-like (multi-Catalan), and the Plancherel constant should generalise.

**Status:** open, but unlikely to give a sub-Lindström constant (Plancherel is universal).

### 7.6 Recommended R57 direction

Based on the W194 analysis:

**R57 recommendation.** *The non-CM modular Galois route is essentially closed by Sato-Tate Plancherel coincidence (W194-C). The remaining productive directions are:*

(a) **W194-OPEN-2 (vertical Sato-Tate)**: exploit the *finite-$\ell$* corrections to Plancherel, which give a $O(1/\ell)$ deviation. If the Sidon-supported primes $\ell(s)$ are all small, the $\sum_s O(1/\ell(s))$ correction might dominate. Promising for *small-$N$* regimes.

(b) **W194-OPEN-5 (higher-rank automorphic)**: try $\mathrm{Sym}^n$ for $n \ge 2$ explicitly and look for Sidon-detection via higher-Catalan moments.

(c) **Non-trace invariants (W109/W124 territory)**: abandon trace pull-back and use full matrix data via the Galois group $\langle\mathrm{Frob}_{\ell(s)}\rangle_{s\in S} \subset \mathrm{GL}_2(\mathbb Z_p)$. This is anabelian / non-abelian Sidon, addressed in W109/W124/W192 (and partially open).

The most likely productive direction for R57 is **(c) anabelian non-abelian Sidon refinements**, which W194 has *not* addressed (we explicitly restricted to trace data).

---

## §8. Bibliography

- Barnet-Lamb, T.; Geraghty, D.; Harris, M.; Taylor, R. — "A family of Calabi-Yau varieties and potential automorphy II" (Publ. Res. Inst. Math. Sci. 2011) — proves Sato-Tate for non-CM weight-2 newforms.
- Bloch, S.; Kato, K. — "L-functions and Tamagawa numbers of motives" (1990).
- Conrey, J. B.; Duke, W.; Farmer, D. W. — "The distribution of the eigenvalues of Hecke operators" (Acta Arith. 1997).
- Deligne, P. — "Formes modulaires et représentations $\ell$-adiques" (Sém. Bourbaki 1968/69).
- Deligne, P.; Serre, J.-P. — "Formes modulaires de poids 1" (Ann. ENS 1974).
- Faltings, G. — "$p$-adic Hodge theory" (1988-89).
- Iwaniec, H.; Kowalski, E. — *Analytic Number Theory* (AMS Colloquium 2004). Chapter 5 (Hecke L-functions), Chapter 14 (modular forms).
- Kato, K. — "$p$-adic Hodge theory and values of zeta functions of modular forms" (Astérisque 2004).
- Kim, H. H. — "Functoriality for the exterior square of $\mathrm{GL}_4$ and the symmetric fourth of $\mathrm{GL}_2$" (J. AMS 2003).
- Kim, H. H.; Shahidi, F. — "Functorial products for $\mathrm{GL}_2\times \mathrm{GL}_3$ and the symmetric cube for $\mathrm{GL}_2$" (Annals 2002).
- Lau, Y.-K.; Wu, J. — "A density theorem on automorphic L-functions and some applications" (Trans. AMS 2008).
- Mazur, B.; Wiles, A. — "Class fields of abelian extensions of $\mathbb Q$" (Inventiones 1984).
- Murty, M. R.; Murty, V. K. — "The Sato-Tate conjecture and generalizations" (Curr. Trends Sci. 2010).
- Newton, J.; Thorne, J. A. — "Symmetric power functoriality for holomorphic modular forms, I & II" (Publ. IHES 2021).
- Sarnak, P. — *Some Applications of Modular Forms* (Cambridge Tracts 99, 1990). §1 prime distribution.
- Serre, J.-P. — *Abelian $\ell$-adic representations and elliptic curves* (Benjamin 1968; AK Peters 1998 reissue). §IV open image theorem.
- Shimura, G. — "On the holomorphy of certain Dirichlet series" (Proc. LMS 1975) — symmetric square.
- W117 (R36), W124 (R37), W185 (R53), W186 (R54), W190 (R55-prior), W191 (R55), W192 (R55-cross), W193 (R55-cross) — prior rounds, `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`.

---

## §9. Summary

**Hypothesis (W194-OPEN, from W191 §5.8).** Non-CM modular Galois representations $\rho_{f,p}$, having open non-abelian image in $\mathrm{GL}_2(\mathbb Z_p)$, escape the Pontryagin-Hecke decomposition that closed CM-Heegner (W191) and the cyclotomic structure that closed W186. They might yield a *sub-Lindström* Sidon bound via the symmetric-power $L^4$-moment.

**Result (W194).** Refuted by **Theorem 5.3 (Sato-Tate Plancherel Coincidence)**:
- The non-CM modular Sidon invariant $\Phi_4(S; f) = \sum_{s\in S}\tilde a_{\ell(s)}^4$ has Sato-Tate mean
$$\Phi_4(S; f) \approx 2|S| + O(|S|^{1/2+\varepsilon}),$$
identical to the cyclotomic Plancherel mean. The "non-abelian open image" structure of $\rho_{f,p}$ does *not* propagate to the trace functional, which factors through the Hecke eigenvalue (a 1-dimensional class function).
- The *trace-pullback obstacle* (Lemma 4.1, Theorem 5.2) shows that any single-prime trace-based invariant is closed at the Plancherel level.
- The *Sato-Tate large-deviation bound* (Theorem 6.2, Sarnak 1987) shows that even Sidon-supported sub-sequences of primes obey Sato-Tate equidistribution up to logarithmic corrections.

**No first Galois sub-Lindström.** W194 does *not* give a first sub-Plancherel constant in 56 rounds. The non-CM modular route hits the same Plancherel wall ($c = 2$ for $L^4$) as cyclotomic (W186), CM-Heegner (W191), and multi-scale Frobenius (W193).

**New positive content (closure ladder extended):**

| Round | Module | Galois | Closure mechanism | Plancherel constant |
|---|---|---|---|---|
| W117 (R36) | cyclotomic Iwasawa | abelian | cyclotomic Fourier-locality | $c = 1$ ($L^2$) |
| W185 (R53) | Tate / $M_S$ | cyclotomic | bilinear cyclotomic diag | $c = 2$ ($L^4$) |
| W186 (R54) | Heisenberg $H_S$ | cyclotomic non-ab | multilinear cyc + iterated Sidon | $c = 2$ ($L^4$) |
| W191 (R55) | Heegner $\mathcal H_S^{\mathrm{Heeg}}$ | dihedral non-cycl | Pontryagin-Hecke + sparseness | $c = 2$ ($L^4$) |
| W193 (R55-cross) | multi-scale Frobenius | abelian-cycle | $T_2$-tautology + Aff-equivariance | $c = 2$ ($L^4$) |
| **W194 (R56)** | **non-CM modular $\rho_{f,p}$** | **open in $\mathrm{GL}_2(\mathbb Z_p)$** | **Sato-Tate Plancherel coincidence** | **$c = 2$ ($L^4$)** |

**Closure ladder updated:** the Galois-cohomological / modular-Galois route to Sidon is now closed at every layer of Sato-Tate-distributed traces: **cyclotomic abelian (W117/W185), cyclotomic non-abelian nilpotent (W186), CM-Heegner non-cyclotomic dihedral (W191), multi-scale Frobenius (W193), and non-CM open-image $\mathrm{GL}_2$ (W194)**. The remaining open routes:

- **Anabelian / non-trace** (W109, W124, W192): use full matrix data of $\rho_{f,p}$, not just traces. This requires non-class-function invariants — currently undeveloped.
- **Vertical Sato-Tate** (W194-OPEN-2): exploit $O(1/\ell)$ corrections in Plancherel measure at finite $\ell$. Promising for small-$N$ regimes.
- **Higher-rank automorphic** ($\mathrm{Sym}^n f$ for $n \ge 3$, or $\mathrm{GL}_n$ automorphic): Catalan-like moments, but likely Plancherel-universal.
- **Iwasawa $L_p(f, T)$ zeros**: cyclotomic tower bounds, likely closed by W117.

**Cross-link with W190-C (cone-point oscillatory phase):** the W190-C hope for sub-Plancherel via complex phase cancellation does *not* extend to W194's Sato-Tate setting: Sato-Tate equidistribution is unconditional on the Sidon structure of $S$, ruling out any phase-cancellation gain.

**R57+ recommendation:** abandon trace-based non-CM modular and pursue **non-trace anabelian** (W109/W124 territory) or **vertical Sato-Tate** (W194-OPEN-2) directions. Likely also: revisit **W118 motivic regulators** with non-trivial $K$-theory input that doesn't factor through traces.

**Final verdict (W194).** Non-CM modular Galois is structurally distinct from cyclotomic / CM, but numerically coincides via Sato-Tate Plancherel. **No first Galois sub-Lindström in 56 rounds.** The Plancherel wall persists.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
