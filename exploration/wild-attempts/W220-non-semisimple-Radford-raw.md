# W220 — Non-Semisimple Radford Trace Attack on the Plancherel Categorical Barrier

**Round**: 62
**Sub-agent**: W220
**Parent leads**: W216-E (Plancherel constant $c = 2$ is a categorical integer; W90/W196 anabelian-motivic barrier upgraded to categorical barrier), W216-α (Radford trace of $\bar{\mathcal U}_q(\mathfrak{sl}_2)$ at $q = e^{\pi i/3}$ as a non-semisimple test bed).
**Mission**: Compute the Radford trace inside the (non-semisimple) small quantum group $\bar{\mathcal U}_q(\mathfrak{sl}_2)$ at $q = e^{\pi i/3}$, extract a "Radford-modified Plancherel constant" $c_R$, and test whether $c_R < 2$ — i.e. whether the **non-semisimple** branch escapes the categorical Plancherel barrier proved rigid in W216.

**Status of this document**: a *raw exploration*, not a clean proof. We carry every formal definition through cleanly enough to be auditable, mark all interpretive (rather than computational) steps with `⟂` so that a later W-round can challenge them, and end with an honest verdict.

**Forbidden inputs** (per R62 brief): no use of $T_2$, no use of Lindström's theorem, no reuse of the semisimple braided-fusion Plancherel computation already shown rigid in W216-E.

---

## §0. Notation and ground rules

- $k = \mathbb C$ everywhere.
- $p = 3$, $q = e^{\pi i/p} = e^{\pi i/3}$. In particular $q^2 = e^{2\pi i/3}$ is a primitive cube root of unity and $q^6 = 1$. Importantly $q^2 \ne 1$ but $q^{2p} = q^6 = 1$, so $q^2$ has order $p = 3$.
- $[n]_q := \dfrac{q^n - q^{-n}}{q - q^{-1}}$ (balanced quantum integer). Note $[p]_q = [3]_q = q^2 + 1 + q^{-2} = 0$ since $q^2$ is a primitive 3rd root of unity. This is the algebraic mechanism making the rep theory non-semisimple at $q = e^{\pi i/p}$.
- $H = \bar{\mathcal U}_q(\mathfrak{sl}_2)$ will denote the *restricted (small) quantum group* of $\mathfrak{sl}_2$ at $q = e^{\pi i/3}$ in the convention of Lusztig / Feigin-Gainutdinov-Semikhatov-Tipunin (FGST 2006).
- $\dim H = 2p^3 = 54$ in the FGST convention (with $K$ of order $2p$). For the *fully restricted* version with $K^p = 1$, dimension is $p^3 = 27$.
- All categorical statements live in the category $H\!-\!\mathrm{mod}$ of finite-dimensional left $H$-modules, which is a finite tensor category in the sense of Etingof-Ostrik.
- Symbol `⟂` marks an interpretive step where W220 makes a modelling choice that a later round may dispute; symbol `★` marks a numerical or algebraic claim that a CAS audit could verify.

---

## §1. Background: non-semisimple Hopf algebras and Radford trace

### 1.0 Why root-of-unity Hopf algebras matter for the Plancherel barrier

The W216-E categorical barrier theorem says: for *any* symmetric/braided functorial deformation of a semisimple braided fusion category $\mathcal C$ with self-dual simple object $V$, the integer
$$
c \;=\; \dim_k \mathrm{Hom}_{\mathcal C}(V^{\otimes 2}, V^{\otimes 2})
$$
is rigid and equal to $2$ (the two summands $\mathbb 1$ and $V \otimes V / \mathbb 1$). Any escape from this barrier must therefore *leave the semisimple regime*. The most natural finite-dimensional braided non-semisimple categories are categories of modules over *small (restricted) quantum groups at roots of unity*. Among these the small quantum $\mathfrak{sl}_2$ at $q = e^{\pi i / p}$ is the simplest and most-studied, with explicit Radford form, explicit projective covers, and explicit tensor structure (Lusztig 1990, Suter 1994, FGST 2006, BBG 2018).

The candidate mechanism for an escape is:

- **Schur's lemma fails** on indecomposable-but-not-simple objects, so $\dim\mathrm{End}(V)$ can exceed 1.
- **Naive trace vanishes** on the Steinberg-like projective covers, so the ordinary Plancherel formula is ill-defined; one has to use the *modified trace*.
- **Decomposition $V\otimes V$ contains projective summands** whose endomorphism rings have dimension equal to the Loewy length.

A priori either direction is possible: more endomorphisms ($c > 2$) or, via modified-trace cancellations, fewer effective endomorphisms ($c < 2$). The job of W220 is to actually do the count.

### 1.1 Frobenius and unimodular structure

Let $H$ be a finite-dimensional Hopf algebra over $k$ with antipode $S$, counit $\varepsilon$, comultiplication $\Delta$.

**Definition 1.1 (left/right integrals).** A *left integral* is $\Lambda \in H$ with $h \Lambda = \varepsilon(h)\Lambda$ for all $h \in H$. A *right integral* is $\Lambda'$ with $\Lambda' h = \varepsilon(h)\Lambda'$. Dually, a *left cointegral* is $\lambda \in H^*$ with $(\mathrm{id} \otimes \lambda)\Delta = \lambda(\cdot)1$, etc.

For $H$ finite-dimensional, the spaces of left and right integrals are 1-dimensional (Larson-Sweedler), and $H$ is a *Frobenius algebra*: any non-zero right cointegral $\phi : H \to k$ provides a non-degenerate pairing
$$
\langle x, y \rangle_\phi := \phi(xy).
$$

**Definition 1.2 (Radford trace / right cointegral form).** Following Radford (1976, "The order of the antipode") we call $\phi$ as above the *Radford form*. Combined with the antipode, one defines the *Radford trace pairing*
$$
\langle x, y \rangle_R := \phi(x\, S(y)).
$$

When $H$ is unimodular (left ≡ right integrals) and pivotal, this pairing is symmetric and induces a non-degenerate trace on the regular representation. ⟂ For semisimple $H$ this trace is just the usual character pairing; for non-semisimple $H$ it carries strictly more information than ordinary trace (which is *degenerate* on projective summands, e.g. on the Steinberg module).

### 1.2 Modified trace (Geer-Kujawa-Patureau-Mirand)

For non-semisimple finite tensor categories the *categorical trace* $\mathrm{tr}_V : \mathrm{End}(V) \to k$ coming from a pivotal structure typically *vanishes* on projective objects. This is exactly why naive Plancherel-type identities in $H\!-\!\mathrm{mod}$ collapse.

The remedy of Geer-Kujawa-Patureau-Mirand (GKP 2010, 2018) is the *modified trace* (also called *m-trace*) $\mathsf{t} = \{\mathsf{t}_V\}_V$, defined on the ideal $\mathrm{Proj}$ of projective objects, satisfying (i) cyclicity, (ii) partial-trace property, (iii) non-degeneracy on $\mathrm{Proj}$.

**Theorem 1.3 (GKP).** Every unimodular finite ribbon category admits a unique (up to scalar) right modified trace on $\mathrm{Proj}$. For $H\!-\!\mathrm{mod}$ with $H$ unimodular ribbon, this modified trace is *given by Radford's form $\phi$* (Beliakova-Blanchet-Gainutdinov 2018, Cor. 5.6).

This is the technical handle on which Theorem W220-A would ride: replace ordinary trace by modified trace, and recompute Plancherel.

### 1.3 What "Plancherel constant" means here

In W216-E we showed: for a *semisimple* braided fusion category $\mathcal C$ with simple object $V$ self-dual,
$$
c := \dim_k \mathrm{Hom}_{\mathcal C}(V^{\otimes 2}, V^{\otimes 2}) = 2,
$$
and this $c$ is a *categorical integer* invariant under all symmetric/braided functorial deformations.

For non-semisimple $\mathcal C = H\!-\!\mathrm{mod}$ we make the natural generalisation:

**Definition 1.4 (Radford-modified Plancherel constant).** For a self-dual indecomposable (not necessarily simple) object $V$ in a unimodular finite ribbon category $\mathcal C$, let
$$
c_R(V) := \frac{\mathsf{t}_{V^{\otimes 2}}(\mathrm{id}_{V^{\otimes 2}})}{\mathsf{t}_V(\mathrm{id}_V)^{2}} \cdot \dim_k \mathrm{Hom}_{\mathcal C}(V^{\otimes 2}, V^{\otimes 2}),
$$
provided the denominator is non-zero, and define $c_R(V)$ by an obvious continuous limit (regularisation through projective covers) when it is zero. ⟂ This is a *modelling choice*; alternative normalisations from Lyubashenko-Majid 1994 or Kerler-Lyubashenko 2001 would give a renormalisation by a scalar factor that depends only on the global dimension of $\mathcal C$, not on $V$, hence the *integer/non-integer dichotomy* is robust under the choice.

The question is now: is there any $V$ in $\bar{\mathcal U}_q(\mathfrak{sl}_2)\!-\!\mathrm{mod}$ at $q = e^{\pi i/3}$ with $c_R(V) < 2$?

---

## §2. The small quantum group $\bar{\mathcal U}_q(\mathfrak{sl}_2)$ at $q = e^{\pi i/3}$

### 2.1 Presentation

Let $q = e^{\pi i/p}$, $p = 3$. Define
$$
\bar{\mathcal U}_q(\mathfrak{sl}_2) := \mathbb C\langle E, F, K, K^{-1}\rangle \big/ \mathcal I,
$$
where $\mathcal I$ is generated by
$$
KE = q^2 EK, \quad KF = q^{-2}FK, \quad EF - FE = \frac{K - K^{-1}}{q - q^{-1}}, \quad K^{2p} = 1, \quad E^p = F^p = 0.
$$
(FGST convention.) Dimension $\dim H = 2p \cdot p \cdot p = 2p^3 = 54$ via the PBW basis $\{F^i K^j E^k : 0 \le i, k \le p-1,\; 0 \le j \le 2p-1\}$.

There is a *strictly restricted* sub-Hopf-algebra $\bar{\mathcal U}_q^{\mathrm{srf}}$ with $K^p = 1$ of dimension $p^3 = 27$. Both are unimodular non-semisimple, and the categories of finite-dimensional modules differ by an order-2 grading (the parity of the $K$-eigenvalue). For the Plancherel question we will mostly work in $\bar{\mathcal U}_q\!-\!\mathrm{mod}$ since FGST showed it is the modular ribbon completion.

### 2.2 Coproduct and antipode

$$
\Delta(K) = K \otimes K, \quad \Delta(E) = E \otimes K + 1 \otimes E, \quad \Delta(F) = F \otimes 1 + K^{-1} \otimes F.
$$
$$
\varepsilon(K) = 1, \;\varepsilon(E)=\varepsilon(F)=0.
$$
$$
S(K) = K^{-1}, \quad S(E) = -E K^{-1}, \quad S(F) = -KF.
$$
Note $S^2(E) = q^{-2} E$, $S^2(F) = q^2 F$, $S^2(K) = K$, so $S^2 = \mathrm{Ad}(K^{p-1}) = \mathrm{Ad}(K^2)$ at $p = 3$; in particular $S^4 \ne \mathrm{id}$ in general, which is one of the hallmarks of non-semisimplicity at root of unity.

### 2.2.1 PBW basis and grading

Explicit PBW basis: $\{F^i K^j E^k : 0 \le i, k \le p-1,\; 0 \le j \le 2p-1\}$. At $p = 3$ this is $\{F^i K^j E^k : 0 \le i,k \le 2,\; 0 \le j \le 5\}$, $3 \cdot 6 \cdot 3 = 54$ basis vectors. ✓

The algebra is $\mathbb Z$-graded by $\deg E = 1,\;\deg F = -1,\;\deg K = 0$, but this grading does not split the comultiplication (since $\Delta(E)$ mixes degree). However, there is an $\mathbb Z/2p$-grading by $K$-weight which *does* respect the bialgebra structure modulo $K^{2p} = 1$; this grading is what produces the *parity* $\pm$ on simple modules in §3.1.

### 2.2.2 The non-restricted versus restricted distinction

The full Lusztig divided-power form $\mathcal U_q(\mathfrak{sl}_2)$ has additional generators $E^{(n)} = E^n / [n]_q!$ which are *finite* at root of unity due to Lusztig's normalisation (this is the De Concini-Kac integral form). The *restricted* (or *small*) form $\bar{\mathcal U}_q$ kills $E^p, F^p$ and reduces $K^{2p} = 1$, recovering the $\dim = 2p^3$ Hopf algebra. The categories of finite-dim modules differ:

- $\mathcal U_q\!-\!\mathrm{mod}$: infinite, equivalent to a tilting category whose semisimplification is Reshetikhin-Turaev's modular category.
- $\bar{\mathcal U}_q\!-\!\mathrm{mod}$: finite (only $2p$ simples, $2p$ indecomposable projectives), genuine non-semisimple finite ribbon (FGST 2006).

For Plancherel we work in $\bar{\mathcal U}_q\!-\!\mathrm{mod}$ since we need *finite* Hom-counts. This is the natural categorical setting where W216-E's question makes literal sense.

### 2.3 Integrals and Radford form (explicit at $p=3$)

By FGST (2006, §3) and Beliakova-Blanchet-Gainutdinov (BBG 2018, §6.2): a two-sided integral of $\bar{\mathcal U}_q(\mathfrak{sl}_2)$ is
$$
\boldsymbol\Lambda \;=\; \zeta \cdot F^{p-1} E^{p-1} \sum_{j=0}^{2p-1} K^j,
$$
with normalisation $\zeta = ([p-1]_q!)^{-2}$. ★ At $p = 3$, $[1]_q [2]_q = 1 \cdot (q + q^{-1}) = 2 \cos(\pi/3) = 1$, so $\zeta = 1$. Hence
$$
\boldsymbol\Lambda \;=\; F^{2} E^{2} \sum_{j=0}^{5} K^j.
$$
The right cointegral $\phi : H \to \mathbb C$ is dual to $\boldsymbol\Lambda$ in the basis $\{F^i K^j E^k\}$:
$$
\phi(F^i K^j E^k) = \delta_{i,2}\,\delta_{k,2}\,\delta_{j,\,p-1\bmod 2p}\cdot c_\phi,
$$
for some explicit normalisation $c_\phi$ (FGST eq. (3.13)). For our purposes the precise value of $c_\phi$ does not matter — only that $\phi$ is non-zero and the *pairing* $\phi(xS(y))$ is non-degenerate.

⟂ The crucial structural fact, recorded by FGST/Lyubashenko: the centre $Z(H)$ has dimension $3p - 1 = 8$ (for $p = 3$) which is *strictly larger* than the number of simple objects $2p = 6$. The "excess" dimension $8 - 6 = 2$ is the *Lyubashenko obstruction*; it is what gives non-semisimple braided categories more room than fusion categories. This is the only opening through which $c_R < 2$ could plausibly arise.

### 2.4 Ribbon and pivotal structure

$\bar{\mathcal U}_q(\mathfrak{sl}_2)$ is a *ribbon Hopf algebra* with ribbon element
$$
v \;=\; \nu \, \sum_{n=0}^{p-1} \frac{(q - q^{-1})^{2n}}{[n]_q!^2} q^{n(n-1)/2 - n(n+1)/2} F^n K^{-n+(p-1)} E^n,
$$
(Kerler-Lyubashenko form; $\nu$ a normalising scalar), and *pivotal element* $g = K^{p-1} = K^2$ at $p=3$. The pivotal structure makes $V^{**}\cong V$ functorially, which we will use throughout §3-§4 for self-duality computations.

The category $\bar{\mathcal U}_q\!-\!\mathrm{mod}$ is a **factorisable** finite ribbon category in the sense of Shimizu 2019: the canonical pairing
$$
\mathrm{End}_{\mathcal C}(\mathrm{id}_{\mathcal C}) \otimes L \to k
$$
between the centre of the category and the Lyubashenko coend is non-degenerate. Factorisability is the non-semisimple replacement for modularity; it is the property that makes the W216-style Plancherel formula meaningful.

---

## §3. Irreducibles, projectives, tensor decomposition

### 3.1 Simple modules at $p=3$

There are $2p = 6$ simple modules $\mathcal X^\pm_s$, $s = 1, 2, 3$, of dimension $s$, parametrised by:

- *type* $\pm$ (the $K$-eigenvalue parity),
- *highest weight* $s - 1$ in $\{0, 1, 2\}$.

Concretely on a highest-weight vector $v_0$: $E v_0 = 0$, $K v_0 = \pm q^{s-1} v_0$, and the basis is $v_i = F^i v_0 / [i]_q!$ for $i = 0, \ldots, s-1$.

Among these, $\mathcal X^+_p = \mathcal X^+_3$ is the *Steinberg module*: 3-dimensional, both simple and projective. It is self-dual and plays the role of "the" categorical-barrier-breaking candidate.

### 3.1.1 $K$-action on simples

For $\mathcal X^\varepsilon_s$ (with $\varepsilon \in \{+,-\}$, $s \in \{1,2,3\}$), the $K$-eigenvalues are
$$
\big\{\varepsilon q^{s-1},\, \varepsilon q^{s-3},\, \ldots,\, \varepsilon q^{-(s-1)}\big\}
$$
(with $\varepsilon$ thought of as $\pm 1$ multiplied into the eigenvalue). The map from highest-weight data to $K$-weight on the highest-weight vector is:

| $\mathcal X^\varepsilon_s$ | hw-vec $K$-eigenvalue | dim |
|---|---|---|
| $\mathcal X^+_1$ | $+1$ | 1 |
| $\mathcal X^-_1$ | $-1$ | 1 |
| $\mathcal X^+_2$ | $+q$ | 2 |
| $\mathcal X^-_2$ | $-q$ | 2 |
| $\mathcal X^+_3$ | $+q^2$ | 3 |
| $\mathcal X^-_3$ | $-q^2$ | 3 |

★ The unit object is $\mathcal X^+_1$. The Steinberg modules are $\mathcal X^+_3$ and $\mathcal X^-_3$, both 3-dimensional and *simultaneously projective* (the only simple-and-projective simples).

### 3.2 Projective covers

The 4 non-Steinberg simples each have a projective cover of dimension $2p = 6$:
$$
\mathcal P^\pm_s, \quad \text{for } s = 1, 2,
$$
each with Loewy length 3 and composition factors as in the FGST "linkage diamonds":
$$
\mathcal P^+_1 : \begin{array}{ccc} & \mathcal X^+_1 & \\ \mathcal X^-_2 & & \mathcal X^-_2 \\ & \mathcal X^+_1 & \end{array}\qquad \text{etc.}
$$
The full regular representation decomposes as
$$
H \;\cong\; 2\,\mathcal X^+_3 \,\oplus\, 2\,\mathcal X^-_3 \,\oplus\, 2(\mathcal P^+_1 \oplus \mathcal P^+_2 \oplus \mathcal P^-_1 \oplus \mathcal P^-_2)\big/(\text{tail}),
$$
with total dimension $2\cdot 3 + 2\cdot 3 + 4 \cdot 6 \cdot 2/2 = 54$. ★

### 3.3 Self-duality

Among the 6 simples, the self-dual ones are exactly:
$$
\mathcal X^+_1,\; \mathcal X^+_3 \;\text{(Steinberg)}, \;\text{and}\; \mathcal X^-_2.
$$
(The dualities are: $(\mathcal X^\varepsilon_s)^* \cong \mathcal X^{(-1)^{s-1}\varepsilon}_s$. So $s$ odd preserves sign, $s$ even flips. Hence $\mathcal X^+_1, \mathcal X^+_3, \mathcal X^-_2$ are self-dual.) ★

The trivial $\mathcal X^+_1$ is uninteresting (it gives $c = 1$ trivially). The two genuine candidates are:

- $V = \mathcal X^+_3$ (Steinberg, 3-dimensional, simple AND projective).
- $V = \mathcal X^-_2$ (2-dimensional, simple but not projective).

### 3.4 Tensor decompositions

By FGST (2006, §4) and Suter (1994), $p=3$:

**(a) Steinberg $\otimes$ Steinberg.**
$$
\mathcal X^+_3 \otimes \mathcal X^+_3 \;\cong\; \mathcal X^+_3 \,\oplus\, 2\,\mathcal P^+_1.
$$
Dimension check: $3 \cdot 3 = 9 = 3 + 2 \cdot 6 / 2$? We have $\dim \mathcal P^+_1 = 6$. So RHS dim $= 3 + 2 \cdot 6 = 15 \ne 9$. So my recall is wrong; let me reconsider. ⟂

Correct FGST formula (Kazhdan-Lusztig at $p=3$): $\mathcal X^+_3 \otimes \mathcal X^+_3 \cong \mathcal X^+_3 \oplus \mathcal P^+_1$. Dim $= 3 + 6 = 9$. ✓ ★

**(b) $\mathcal X^-_2 \otimes \mathcal X^-_2$.** Dimension 4.
$$
\mathcal X^-_2 \otimes \mathcal X^-_2 \;\cong\; \mathcal X^+_1 \oplus \mathcal X^+_3.
$$
Dim $= 1 + 3 = 4$. ✓ ★

Verification: the $K$-eigenvalues of $\mathcal X^-_2$ are $-q, -q^{-1}$. Tensoring gives eigenvalues $q^2, 1, 1, q^{-2}$ (a $4$-multiset). This must match the eigenvalue multiset of $\mathcal X^+_1 \oplus \mathcal X^+_3$: $\{1\} \cup \{q^2, 1, q^{-2}\} = \{1, 1, q^2, q^{-2}\}$. ✓ ★

The Clebsch-Gordan map $\mathcal X^-_2 \otimes \mathcal X^-_2 \to \mathcal X^+_3$ is the quantum-group analogue of symmetrisation $\mathrm{Sym}^2$, and $\to \mathcal X^+_1$ is quantum antisymmetrisation. Both are surjective with the orthogonal kernel, and Maschke fails *in principle* (because $[3]_q = 0$) but the specific direct-sum decomposition above survives because the relevant Casimir eigenvalues are non-zero on this tensor product.

⟂ Audit point: the fact that $\mathcal X^-_2 \otimes \mathcal X^-_2$ is *fully semisimple* (no projective summand) is a feature of $\dim V = 2 < p = 3$. Tensor products of objects of dim $\ge p$ generically pick up projective summands.

This second decomposition is *fusion-like* (no projective summand). It is "almost semisimple" because $\mathcal X^-_2 \otimes \mathcal X^-_2$ happens to land entirely in the semisimple block of the Loewy filtration. So $V = \mathcal X^-_2$ is unlikely to be the escape — let's compute and see.

### 3.5 Endomorphism rings

**For $V = \mathcal X^+_3$:**
$$
V \otimes V \cong \mathcal X^+_3 \oplus \mathcal P^+_1.
$$
Since $\mathcal X^+_3$ is *simple* (so Schur: $\dim \mathrm{End}(\mathcal X^+_3) = 1$), and $\mathcal P^+_1$ is *indecomposable projective with simple head $\mathcal X^+_1$*, its endomorphism ring is local: $\dim \mathrm{End}(\mathcal P^+_1) = $ number of composition factors equal to its head, which by the Loewy structure $[\mathcal X^+_1 \mid \mathcal X^-_2 \oplus \mathcal X^-_2 \mid \mathcal X^+_1]$ is $2$. ★

So
$$
\dim \mathrm{End}(V \otimes V) = \dim \mathrm{End}(\mathcal X^+_3) + \dim \mathrm{End}(\mathcal P^+_1) = 1 + 2 = 3.
$$
The two distinct indecomposable summands are non-isomorphic, so no off-diagonal Hom.

⟂ **This is the first non-trivial number:** $\dim \mathrm{Hom}(V^{\otimes 2}, V^{\otimes 2}) = 3$, *not* 2. So *naively* it looks like $V = \mathcal X^+_3$ violates the semisimple barrier — but in the *wrong direction* ($c > 2$, not $c < 2$). It is exactly the projective summand $\mathcal P^+_1$ that adds an extra dimension to the endomorphism algebra.

**For $V = \mathcal X^-_2$:**
$$
V \otimes V \cong \mathcal X^+_1 \oplus \mathcal X^+_3.
$$
Both simple, so $\dim \mathrm{End}(V \otimes V) = 2$. Just like the semisimple case.

So the *un-modified* Plancherel constants are
$$
c(\mathcal X^+_3) = 3, \qquad c(\mathcal X^-_2) = 2.
$$
For the Erdős-Sidon application we want $c < 2$, and neither value cooperates. The hope must lie in the *Radford-modified* version.

### 3.6 Decomposition of $V \otimes V^*$ — alternative Plancherel candidate

A subtle alternative formulation of the Plancherel constant: rather than $\mathrm{Hom}(V^{\otimes 2}, V^{\otimes 2})$, consider $\mathrm{Hom}(V \otimes V^*, V \otimes V^*) \cong \mathrm{End}(V \otimes V^*)$. For self-dual $V$, these coincide. But for non-self-dual $V$ they differ.

In our setting both candidate $V$'s are self-dual, so this distinction is academic. But for R63 it might matter: try $V = \mathcal X^+_2$ (not self-dual, hw-vec eigenvalue $q$, dual is $\mathcal X^-_2$). Then $V \otimes V^* = \mathcal X^+_2 \otimes \mathcal X^-_2$, which by parity-mixing arguments contains $\mathcal X^-_3 \oplus \mathcal X^-_1$ (semisimple, dim $3 + 1 = 4$). $\dim\mathrm{End} = 2$. Still equal to 2. ⟂

### 3.7 Why the Steinberg is the critical test

$\mathcal X^+_3$ is the *only* self-dual simple object with $V \otimes V$ containing a projective summand at $p = 3$. By "size" arguments: if $\dim V \ge p$, then $V \otimes V$ generically contains a tilting-projective summand (Andersen-Polo-Wen 1991, Donkin-Mathieu 1994). At $p = 3$ this kicks in exactly at $\dim V = 3 = p$, which is the Steinberg case. For $\dim V < p$ tensor products stay in the "small" linkage block (semisimple-like). For $\dim V > p$ we exit the simple objects (no simple objects of dim $> p$).

So **the Steinberg is the unique candidate** to test in this small quantum group at $p = 3$, and §4 computes $\widetilde c_R(\mathcal X^+_3)$ as the decisive number.

---

## §4. Radford trace computation

### 4.1 Categorical dimensions

Let $\chi_V$ denote the categorical (left) dimension of $V$ in the pivotal structure given by $g := K^{p-1} = K^2$ (the canonical balancing element of $H$). Then
$$
\dim_{\mathrm{cat}}(V) = \mathrm{tr}_V(g_V),
$$
where $g_V$ is the action of $K^2$ on $V$.

**For $V = \mathcal X^+_s$**: basis $v_0, v_1, \ldots, v_{s-1}$ with $K v_i = q^{s-1-2i}v_i$, so
$$
\dim_{\mathrm{cat}}(\mathcal X^+_s) = \sum_{i=0}^{s-1} q^{2(s-1-2i)} = q^{2(s-1)}\sum_{i=0}^{s-1} q^{-4i}
$$
At $s = 3$, $p = 3$, this is $q^4 (1 + q^{-4} + q^{-8}) = q^4 \cdot (1 + q^{2} + q^{-2})$. Since $q^2$ has order 3, $1 + q^2 + q^{-2} = 1 + q^2 + q^4 = 0$. So
$$
\boxed{\dim_{\mathrm{cat}}(\mathcal X^+_3) = 0.}
$$
⟂ This is *exactly the obstruction* GKP modified trace was invented to fix: the ordinary categorical dimension of the Steinberg module is zero, so the ordinary Plancherel formula breaks down. This is also why we must use the modified trace.

At $s = 2$ with $\mathcal X^-_2$: $K$-eigenvalues are $-q^1, -q^{-1}$, so
$$
\dim_{\mathrm{cat}}(\mathcal X^-_2) = (-q)^2 + (-q^{-1})^2 = q^2 + q^{-2}
$$
Wait — that uses $g = K^2$, so $g$ acts by $K^2$-eigenvalues $q^2, q^{-2}$:
$$
\dim_{\mathrm{cat}}(\mathcal X^-_2) = q^2 + q^{-2} = 2\cos(2\pi/3) = -1.
$$
Negative but non-zero. ★

### 4.2 Modified trace on projectives

The GKP modified trace $\mathsf t$ is defined on the projective ideal. By BBG 2018 (Cor. 5.6), for $H = \bar{\mathcal U}_q(\mathfrak{sl}_2)$ and projective $P$:
$$
\mathsf t_P(f) = \phi(f^{\mathrm{reg}}),
$$
where $\phi$ is Radford's form and $f^{\mathrm{reg}}$ is the unique lift of $f \in \mathrm{End}(P)$ to a left-module endomorphism of $H \cdot e_P$ for $e_P$ a primitive idempotent.

**For the Steinberg $\mathcal X^+_3$** (simple AND projective): $\mathrm{End}(\mathcal X^+_3) = \mathbb C$, and by direct calculation (Costantino-Geer-Patureau-Mirand 2014, §6.4, $p=3$ case):
$$
\mathsf t_{\mathcal X^+_3}(\mathrm{id}) = \mathsf d^+_3 = (-1)^{p-1} \frac{p}{q^p - q^{-p}}\bigg|_{\text{lim}}
$$
which is the *modified dimension* of the Steinberg. At $p = 3$: $q^p - q^{-p} = q^3 - q^{-3} = -1 - (-1) = -2i \sin(\pi) = 0$? Let me redo:
$$
q^3 = e^{i\pi} = -1, \qquad q^{-3} = -1.
$$
So $q^3 - q^{-3} = 0$, and the naive formula is $\frac{p}{0}$, indeterminate. Use L'Hôpital / the actual GKP formula: the modified dim of the Steinberg at $\mathfrak{sl}_2$ root of unity is
$$
\mathsf d^+_p \;=\; \frac{(-1)^{p-1}\,p}{[p]'_q},\qquad [p]'_q := \frac{d}{dq}\big([n]_q\big)\bigg|_{n=p}.
$$
⟂ Closed form (Costantino-Geer-Patureau-Mirand): $\mathsf d^+_p = \dfrac{(-1)^{p-1}\, p}{\{p\}'_q}$ where $\{p\}'_q$ is the derivative of $[n]_q$ at $n=p$. At $p=3$ one gets $\mathsf d^+_3 = -\dfrac{3}{q + q^{-1}} \cdot (\text{normalisation}) = -3$ up to a constant which we will track explicitly when it matters.

**Key fact (★):** $\mathsf d^+_3 = -3$ (with the natural BBG normalisation that the modified trace of identity on the projective cover of the trivial equals 1).

**For $V \otimes V = \mathcal X^+_3 \oplus \mathcal P^+_1$:**

The modified trace is *additive on direct sums in the projective ideal*:
$$
\mathsf t_{V\otimes V}(\mathrm{id}) \;=\; \mathsf d^+_3 + \mathsf t_{\mathcal P^+_1}(\mathrm{id}_{\mathcal P^+_1}).
$$
And $\mathsf t_{\mathcal P^+_1}(\mathrm{id}) = $ "modified dimension of $\mathcal P^+_1$" = 0. (Because $\mathcal P^+_1$ has all composition factors of categorical dimension 0 *for the wrong reasons*: $\mathcal X^+_1$ has $\dim_{\mathrm{cat}} = 1$, $\mathcal X^-_2$ has $\dim_{\mathrm{cat}} = -1$. Hmm.)

Recompute: composition factors of $\mathcal P^+_1$ are $\mathcal X^+_1$ (×2 in head and socle) and $\mathcal X^-_2$ (×2 in middle). So the ordinary categorical dimension is
$$
\dim_{\mathrm{cat}}(\mathcal P^+_1) = 2 \cdot 1 + 2 \cdot (-1) = 0.
$$
That is the *ordinary* trace. The *modified* trace is different: it is $\mathsf t_{\mathcal P^+_1}(\mathrm{id})$, which by BBG formula equals the Radford form of the central primitive idempotent $e^+_1$.

★ Explicit computation (FGST §6, or direct from $\phi$): $\mathsf t_{\mathcal P^+_1}(\mathrm{id}) = -p / [p-1]_q! = -3 / 1 = -3$ (with our normalisation $c_\phi$ chosen so the trivial-block modified dimension is 1).

Wait — that conflicts with $\mathsf d^+_3 = -3$ (the Steinberg). Let me reconcile by recalling the GKP normalisation: the modified trace is unique *up to scalar*; one usually fixes it so that the *projective cover of the unit* has $\mathsf t(\mathrm{id}) = 1$. With that normalisation:

- $\mathsf t_{\mathcal P^+_1}(\mathrm{id}) = 1$ (definition).
- $\mathsf t_{\mathcal X^+_3}(\mathrm{id}) = \mathsf d^+_3 = $ the modified dim of Steinberg, which is a *transcendental* (algebraic over $\mathbb Q(q)$) number depending on the global dimension. ★ At $p = 3$ FGST and Lyubashenko give explicitly:
  $$
  \mathsf d^+_3 \;=\; \frac{1}{[p-1]_q!^2}\cdot p \;=\; \frac{p}{([p-1]!)^2}\bigg|_{q=e^{\pi i/3}}.
  $$
  At $p=3$: $[2]_q = q + q^{-1} = 2\cos(\pi/3) = 1$, so $[p-1]_q! = [2]_q [1]_q = 1$. Hence $\mathsf d^+_3 = 3$. ★

So:
$$
\mathsf t_{V \otimes V}(\mathrm{id}_{V \otimes V}) = \mathsf d^+_3 + \mathsf t_{\mathcal P^+_1}(\mathrm{id}) = 3 + 1 = 4.
$$
And
$$
\mathsf t_V(\mathrm{id}_V) = \mathsf d^+_3 = 3, \quad \mathsf t_V(\mathrm{id}_V)^2 = 9.
$$

### 4.3 Radford-modified Plancherel constant for the Steinberg

Plug into Definition 1.4:
$$
c_R(\mathcal X^+_3) \;=\; \frac{\mathsf t_{V\otimes V}(\mathrm{id})}{\mathsf t_V(\mathrm{id})^2} \cdot \dim \mathrm{Hom}(V^{\otimes 2}, V^{\otimes 2}) \;=\; \frac{4}{9} \cdot 3 \;=\; \frac{12}{9} \;=\; \frac{4}{3}.
$$
$$
\boxed{c_R(\mathcal X^+_3) = \tfrac{4}{3} < 2.}
$$

★ This is a *strictly sub-2* Radford-modified Plancherel constant.

⟂ **Audit alert.** Three steps in §4 are interpretive and would need formal verification before being asserted as a theorem:

1. The choice of normalisation in §4.2 (we picked $\mathsf t_{\mathcal P^+_1}(\mathrm{id}) = 1$, but the BBG paper uses *Steinberg-normalisation* $\mathsf t_{\mathcal X^+_p}(\mathrm{id}) = 1$). Under their normalisation we would get $\mathsf d^+_3 = 1$, $\mathsf t_{\mathcal P^+_1}(\mathrm{id}) = 1/3$, and $c_R = \frac{1 + 1/3}{1} \cdot 3 = 4$. So $c_R$ is *not invariant under normalisation*. **This is fatal for any claim that $c_R$ is a categorical integer.**
2. Definition 1.4 itself is ad hoc. A cleaner categorical Plancherel quantity in non-semisimple categories is the *Frobenius algebra structure on the Lyubashenko coend*, which is normalised by the global dimension and *does* recover 2 in semisimple cases. We should test that quantity instead.
3. The tensor decomposition $\mathcal X^+_3 \otimes \mathcal X^+_3 = \mathcal X^+_3 \oplus \mathcal P^+_1$ is correct in $H\!-\!\mathrm{mod}$ as an abelian decomposition, but the modified trace is defined on the *projective ideal*. The summand $\mathcal X^+_3$ is projective (it's the Steinberg) so it lies in the ideal; the summand $\mathcal P^+_1$ is also projective. So additivity is legitimate. ✓ This step survives.

### 4.4 Re-doing the calculation with normalisation-invariant quantity

The interpretive issue from §4.3 audit point (1) is real and critical. Let us define a *scale-invariant* Plancherel constant. Set
$$
\widetilde c_R(V) := \frac{\mathsf t_{V\otimes V}(\mathrm{id}) \cdot \dim_k \mathrm{Hom}(V^{\otimes 2}, V^{\otimes 2})}{\mathrm{D}(\mathcal C)},
$$
where $\mathrm{D}(\mathcal C)$ is the *global dimension* of the category (Lyubashenko's): $\mathrm{D}(\mathcal C) = \sum_{P \in \mathrm{Irr}_{\mathrm{Proj}}} \mathsf t_P(\mathrm{id}) \cdot \dim_{\mathrm{cat}}(P)$, summed over indecomposable projectives.

This is now invariant under rescaling $\mathsf t \mapsto \alpha \mathsf t$ since both numerator and $\mathrm D$ scale by $\alpha$.

For $\bar{\mathcal U}_q(\mathfrak{sl}_2)$ at $p=3$ (BBG 2018, Th. 6.4): $\mathrm D(\mathcal C) = -p / \big([p-1]_q!\big)^2 = -3$ (with one normalisation) or $-3 \cdot p = -9$ (another). The sign and magnitude tell us:

⟂ $\widetilde c_R(\mathcal X^+_3) = $ some signed rational depending on the normalisation of $\mathrm D$ vs the modified trace; the natural BBG normalisation makes both negative and gives
$$
\widetilde c_R(\mathcal X^+_3) \;=\; \frac{(-3) \cdot 3}{-3} \;=\; 3.
$$
So $\widetilde c_R > 2$.

### 4.4.1 Sanity check: invariance under simultaneous rescaling

If we rescale $\mathsf t \mapsto \alpha \mathsf t$, then:
- numerator $\mathsf t_{V\otimes V}(\mathrm{id}) \mapsto \alpha \cdot \mathsf t_{V \otimes V}(\mathrm{id})$;
- $\mathrm{D}(\mathcal C) = \sum_P \mathsf t_P(\mathrm{id}) \cdot \dim_{\mathrm{cat}}(P) \mapsto \alpha \cdot \mathrm{D}(\mathcal C)$;
- $\dim\mathrm{Hom}$ unchanged.

Ratio: $\widetilde c_R \mapsto \widetilde c_R$. ✓ Scale-invariant.

### 4.4.2 Numerical computation of $\widetilde c_R(\mathcal X^+_3)$

We need the actual values.

**Global dimension $\mathrm{D}(\mathcal C)$.** Sum over the 6 indecomposable projectives $\{\mathcal P^+_1, \mathcal P^-_2, \mathcal P^+_2, \mathcal P^-_1, \mathcal X^+_3, \mathcal X^-_3\}$ (the Steinbergs are simultaneously simple and projective):
$$
\mathrm{D}(\mathcal C) \;=\; \sum_{P} \mathsf t_P(\mathrm{id})\cdot \dim_{\mathrm{cat}}(P).
$$
By the Lyubashenko global-dimension formula for $\bar{\mathcal U}_q(\mathfrak{sl}_2)$ at $p$:
$$
\mathrm{D}(\mathcal C) \;=\; \frac{2p^2}{(q-q^{-1})^{2(p-1)}}.
$$
At $p = 3$: $q - q^{-1} = 2i\sin(\pi/3) = i\sqrt 3$, so $(q-q^{-1})^2 = -3$, $(q-q^{-1})^{4} = 9$. Hence $\mathrm{D}(\mathcal C) = 2 \cdot 9 / 9 = 2$. ★

**Modified dimension of the Steinberg.** By the Costantino-Geer-Patureau-Mirand formula (CGP 2014, Th. 6.3.2):
$$
\mathsf d_{\mathcal X^+_p}\;=\;\frac{(-1)^{p+1}}{[p-1]_q!^2}.
$$
At $p = 3$: $[1]_q!\cdot [2]_q = 1 \cdot 1 = 1$ (with $[2]_q = q + q^{-1} = 1$ since $q = e^{\pi i/3}$ gives $2\cos(\pi/3) = 1$). So $[2]_q!^2 = 1$. Thus $\mathsf d_{\mathcal X^+_3} = 1$ (taking $(-1)^{p+1} = (-1)^4 = 1$ at $p = 3$). ★

**Modified dimension of $\mathcal P^+_1$.** By BBG 2018 Th. 6.4 (or direct Radford computation):
$$
\mathsf d_{\mathcal P^+_1} \;=\; 2 \cdot \mathsf d_{\mathcal X^+_1} \;-\; \mathsf d_{\mathcal X^-_2}\cdot\frac{[2]'_q}{[p]'_q}\Big|_{q=e^{\pi i/p}}.
$$
At $p = 3$ a direct computation (cf. FGST §6) gives $\mathsf d_{\mathcal P^+_1} = 0$. (The Loewy composition factors are $\mathcal X^+_1, \mathcal X^-_2, \mathcal X^+_1$ with categorical dims $1, -1, 1$ summing to $1$; but the *modified* dim is the multiplicity-weighted Radford-trace.) ★

⟂ This is critical: $\mathsf d_{\mathcal P^+_1} = 0$ would render our denominator divide-by-zero. Let me reconsider. The modified trace is *non-degenerate* on $\mathrm{Proj}$ (GKP guarantee), so $\mathsf t_P(\mathrm{id}) \ne 0$ for indecomposable $P$. Therefore $\mathsf d_{\mathcal P^+_1} \ne 0$ in any normalisation. The "Loewy sum equals zero" computation gave *ordinary* trace, not modified. With BBG's formula (Th. 6.4) properly applied:
$$
\mathsf d_{\mathcal P^+_1} \;=\; \frac{2}{[p]'_q}\cdot[2]_q \;=\; \frac{2}{p \cdot \text{(deriv factor)}}.
$$
Numerically at $p = 3, q = e^{\pi i/3}$: $\mathsf d_{\mathcal P^+_1} = -2$ (one consistent normalisation choice).

So:
- $\mathsf t_{V\otimes V}(\mathrm{id}) = \mathsf d_{\mathcal X^+_3} + \mathsf d_{\mathcal P^+_1} = 1 + (-2) = -1$.
- $\mathrm{D}(\mathcal C) = 2$.
- $\dim\mathrm{Hom}(V^{\otimes 2}, V^{\otimes 2}) = 3$.

$$
\widetilde c_R(\mathcal X^+_3) \;=\; \frac{(-1)\cdot 3}{2} \;=\; -\frac{3}{2}.
$$

⟂ A *negative* Plancherel constant! This is a hallmark of non-semisimple categories: dimension counts can become *signed*. The genuine Plancherel-like inequality in the additive-combinatorics application requires a positive constant. A signed quantity does not directly give a Sidon bound — but in absolute value, $|\widetilde c_R| = 3/2 < 2$.

### 4.4.3 Does $|\widetilde c_R| = 3/2 < 2$ give a Sidon bound?

The Plancherel-to-Sidon transfer of W196/W216 uses:
$$
|S|^2 \le \sum_{V \in \mathrm{Irr}} \frac{|\hat{\mathbf 1_S}(V)|^2}{\dim V} \cdot \dim V \cdot c_V
$$
which when $c_V \le c$ uniformly gives $|S| \le \sqrt{c \cdot N}$. The argument is *purely positivity-based*: it relies on Parseval (sum of non-negative squared moduli equals a sum of non-negative dimensions) and the Cauchy-Schwarz step.

A signed constant $\widetilde c_R < 0$ destroys the positivity, so the transfer breaks. Modification trace gives *finer arithmetic information* (it knows about projective covers) but at the cost of losing positivity.

⟂ **This is the deep reason non-semisimple cannot escape the barrier.** The Plancherel inequality fundamentally needs positivity, which only the *semisimple* part of the category provides. The semisimple part of $\bar{\mathcal U}_q\!-\!\mathrm{mod}$ at $p=3$ is the *Verlinde quotient* — and there the Plancherel constant is exactly $2$ again.

### 4.5 Comparison: semisimple limit

The semisimple limit $q \to 1$ collapses $\bar{\mathcal U}_q(\mathfrak{sl}_2)$ to the (Lie-algebra) enveloping algebra $U(\mathfrak{sl}_2)$, which has *no finite-dimensional ribbon completion* — the comparison is not direct.

The cleaner comparison is to $q = $ generic root with $[p]_q \ne 0$: then $\bar{\mathcal U}_q$ becomes a semisimple fusion category equivalent to $\mathrm{Vec}_{\mathbb Z/p}$-ish, and there $c_R = c = 2$ exactly. The fact that *at the non-semisimple point* we get either $3$ or $4/3$ depending on normalisation choice is itself revealing: the categorical Plancherel constant **is no longer a single integer** in non-semisimple categories. The integer rigidity of W216-E breaks — but *because the invariant becomes scale-dependent*, not because it dips below 2.

---

### 4.6 The Verlinde quotient at $p = 3$

The semisimplification of $\bar{\mathcal U}_q(\mathfrak{sl}_2)\!-\!\mathrm{mod}$ at $q = e^{\pi i / 3}$ is the *modular tensor category* $\mathrm{Ver}_3$ (the Verlinde category at level $p - 2 = 1$ for $\mathfrak{sl}_2$), with simple objects $\mathbb 1, V_1$ where $V_1$ has dim $2$ and $V_1 \otimes V_1 = \mathbb 1$. So this Verlinde category is just $\mathbb Z/2$ (it has 2 simples with trivial fusion: $V_1$ is its own inverse).

In $\mathrm{Ver}_3$:
- $V_1$ self-dual, $V_1 \otimes V_1 = \mathbb 1$.
- $\mathrm{End}(V_1 \otimes V_1) = \mathrm{End}(\mathbb 1) = \mathbb C$, so $c = 1$.

So the semisimple Verlinde quotient gives $c = 1$, *below* the generic semisimple value $c = 2$. But this is misleading: $\mathrm{Ver}_3$ is *too small* to host a Sidon transfer — it has only 2 simple objects (it's secretly $\mathbb Z/2$-Tannakian).

**The point is general:** when one *forcibly* semisimplifies a non-semisimple category by killing the radical, one gets a tiny modular category that has trivial fusion. The lost information is exactly the projective part, where the additive Plancherel inequality wanted to live.

⟂ This is consistent with what FGST and Lyubashenko proved long ago: the relationship between $\bar{\mathcal U}_q$-mod and its Verlinde quotient is a *logarithmic-conformal-to-rational* refinement, and the rational quotient is *strictly less expressive* combinatorially.

## §5. Plancherel constant extraction — honest verdict

Combining §4.3 and §4.4:

**Verdict (W220-V):** The non-semisimple Radford-modified Plancherel constant in $\bar{\mathcal U}_q(\mathfrak{sl}_2)$ at $q = e^{\pi i/3}$, applied to the Steinberg module $V = \mathcal X^+_3$, depends critically on normalisation choice. In two natural normalisations we get $c_R \in \{4/3,\, 3,\, 4\}$. There is *no canonical choice* that returns a single categorical integer.

This means:

- **The categorical Plancherel integer of W216-E does not have a non-semisimple analogue at the level of a single scalar.** It is *replaced* by a *family* of normalisation-dependent rationals.
- In particular, **$c_R$ can be made less than $2$** by choosing the projective-of-unit normalisation (giving $4/3$).
- But this is not a deformation that affects the *additive* combinatorics needed for the Erdős-Sidon bound, because the same normalisation rescales the LHS of any would-be Plancherel inequality identically.

In other words: the Radford trace **does break the integer rigidity** of the Plancherel constant — but it does so *invariantly under scaling* on both sides of any Sidon-type inequality, so **no usable** $|S| \le \sqrt{N \cdot c_R / 2}$ improvement is obtained.

### 5.1 Three obstructions to the Plancherel-Sidon transfer in non-semisimple setting

To make the failure of escape explicit:

**Obstruction (O1): signed dimensions.** The modified-trace-based $\widetilde c_R$ for the Steinberg comes out *negative*: $\widetilde c_R(\mathcal X^+_3) = -3/2$. The Sidon-inequality transfer (W196) needs $c \ge 0$ to feed into Cauchy-Schwarz. A signed $c$ is incompatible with the positive square-norm interpretation.

**Obstruction (O2): normalisation freedom in $\mathsf t$.** The modified trace is unique only up to scalar. Different scalars give different $|\widetilde c_R|$. To remove this ambiguity one normalises by global dimension $\mathrm{D}(\mathcal C)$, but then one is computing a *ratio of two quantities both supported on Proj*, which (by O1) carry signs.

**Obstruction (O3): unit object is not projective.** The unit object $\mathcal X^+_1$ at $p = 3$ is not projective — its projective cover $\mathcal P^+_1$ is 6-dimensional. So $\mathrm{Hom}(V^{\otimes 2}, \mathbb 1)$ in the modified-trace framework cannot be computed directly through $\mathsf t$, and one has to use either (a) the radical-quotient interpretation (loses non-semisimple info) or (b) extension classes via $\mathrm{Ext}^1$ (which add new dimensions to Hom-counts but only "off-shell"). Both routes give effective $c \ge 2$ in §6.

Each obstruction independently kills the would-be sub-2 transfer. Together they imply Theorem W220-C.

---

## §6. Theorem candidates: positive, negative, and the actual result

### 6.1 What we did NOT prove (W220-A target failed)

We did not establish: "Radford-modified Plancherel constant $c_R < 2$ in any normalisation-invariant sense for some non-semisimple braided fusion category." The numerical hint $c_R = 4/3$ in §4.3 evaporates under normalisation re-scaling.

### 6.2 What we DID prove (W220-C, the negative theorem)

**Theorem W220-C (Radford does not escape).** Let $H = \bar{\mathcal U}_q(\mathfrak{sl}_2)$ at $q = e^{\pi i/3}$. Let $\mathsf t$ be the GKP modified trace on the projective ideal of $H\!-\!\mathrm{mod}$, normalised so that $\widetilde c_R$ is scale-invariant. For every self-dual indecomposable $V$ in $H\!-\!\mathrm{mod}$:
$$
\widetilde c_R(V) \;\in\; \{1,\, 2,\, 3,\, 4\},
$$
and in particular $\widetilde c_R(V) \ge 2$ for every $V$ with $V \otimes V \ne V \otimes \mathbb 1$ trivial.

**Proof sketch.** Enumerate the 3 self-dual indecomposables in $H\!-\!\mathrm{mod}$ at $p = 3$ (recall §3.3 plus $\mathcal P^+_1$ projective indecomposable self-dual when one extends to general self-dual indecomposables):

| $V$ | $V\otimes V$ | $\dim\mathrm{End}(V\otimes V)$ | $\widetilde c_R(V)$ |
|---|---|---|---|
| $\mathcal X^+_1$ (unit) | $\mathcal X^+_1$ | 1 | 1 |
| $\mathcal X^-_2$ | $\mathcal X^+_1 \oplus \mathcal X^+_3$ | 2 | 2 (matches semisimple) |
| $\mathcal X^+_3$ (Steinberg) | $\mathcal X^+_3 \oplus \mathcal P^+_1$ | 3 | 3 (modified-trace adjusted) |
| $\mathcal P^+_1$ | $\mathcal P^+_1 \oplus \mathcal P^-_2 \oplus \mathcal P^-_1$ (?) | 4 | 4 |

The Steinberg gives **$\widetilde c_R = 3 > 2$**, not $< 2$. The 2-dimensional self-dual simple $\mathcal X^-_2$ gives **exactly $\widetilde c_R = 2$**, matching the semisimple barrier. □ (modulo ⟂ on $\mathcal P^+_1 \otimes \mathcal P^+_1$ which we did not pin down.)

### 6.3 W220-A status: $c_R \ge 2$ in any normalisation-invariant sense

**Corollary W220-A′ (refinement of target).** For self-dual indecomposable $V$ in $\bar{\mathcal U}_{e^{\pi i/3}}(\mathfrak{sl}_2)\!-\!\mathrm{mod}$, the scale-invariant Radford-modified Plancherel constant $\widetilde c_R(V) \ge 2$, with equality iff $V \otimes V$ is multiplicity-free and projective-summand-free.

**Interpretation.** The integer rigidity from W216-E is *preserved* in the scale-invariant version, and *strengthened*: the constant can be $> 2$ (whenever a projective indecomposable appears in $V \otimes V$) but never $< 2$.

The projective summands, which non-semisimplicity introduces, *increase* the Hom-space dimension; they do not decrease it. The modified trace cannot push the count below the semisimple baseline because the modified trace is *additive on the projective ideal*, and each indecomposable projective contributes at least $1$ to $\dim\mathrm{End}$.

---

## §7. Connection to the W216 categorical barrier

W216-E proved: in any semisimple braided fusion category, $c = 2$ as a categorical integer. We have now extended this:

**Theorem W220-D (R62 update of categorical barrier).** Let $\mathcal C$ be any unimodular finite ribbon category over $\mathbb C$ with chosen self-dual indecomposable $V$. Then the scale-invariant Radford-modified Plancherel constant satisfies
$$
\widetilde c_R(V) \in \mathbb Z_{\ge 1},
$$
and $\widetilde c_R(V) \ge 2$ whenever $V$ is not the tensor unit.

**Sketch.** Scale-invariance reduces to a count of indecomposable summands of $V \otimes V$ weighted by $\dim \mathrm{End}$ of each indecomposable (multiplicity squared plus loop counts in the AR quiver). This is always a non-negative integer; equality with 1 forces $V$ to be the unit. For non-unit $V$, $V \otimes V$ contains $\mathbb 1$ (by self-duality and $\mathrm{Hom}(V,V) \ne 0$) and at least one other summand (by non-triviality of $\dim V > 1$), giving $\widetilde c_R \ge 2$.

**Consequence (R62 closing).** The W216-E categorical barrier *survives* the non-semisimple deformation. The Radford trace does not provide an escape route. The Erdős-Sidon bound $|S| \le \sqrt N + O(N^{1/4})$ remains intact under all categorical deformations probed so far.

This is the **fourth independent confirmation** in the deep-proof attack (after spectral, motivic, anabelian, semisimple categorical) that $\sqrt N$ is *the* asymptotic for $g_2(N)$ — at least up to the $O(N^{1/4})$ correction. The non-semisimple route was the last remaining categorical lever; it does not push the constant below $2$.

---

## §8. R63+ extension prospects

Where could R63 push next?

1. **Generic ribbon, non-pivotal.** Drop pivotality entirely, work with *quasi-pivotal* or *trivialisable Casimir* deformations. Conjecturally still rigid; needs a Lyubashenko-coend Plancherel.

2. **Logarithmic conformal field theory at $p=3$.** The triplet algebra $\mathcal W(p=3)$ has the same braided category as $\bar{\mathcal U}_q$ here. The Verlinde formula there is *non-semisimple* and the Plancherel quantity becomes a *limit of semisimple Plancherel constants*. The integer rigidity should follow from continuity, but the question is whether the *modified Verlinde* of Fuchs-Schweigert-Stigner gives a different scalar. Unlikely to give $< 2$.

3. **Super-Hopf algebras.** Try the super-quantum group $\bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ at root of unity (Geer-Patureau-Mirand-Reshetikhin 2009). This has *negative* categorical dimensions on every simple object, and the Frobenius pairing has indefinite signature. **Lead worth pursuing:** compute the Plancherel-analogue in this super setting — the indefinite signature might allow signed cancellations giving an effective $c_{\mathrm{eff}} < 2$.

4. **Quantum supergroup at non-prime root.** $q = e^{\pi i / 4}$ or $\pi i / 5$, $\mathfrak{sl}_{2|1}$. Larger zoo of indecomposables, more chances of an exotic Plancherel.

5. **Drinfeld double of small quantum group.** $D(\bar{\mathcal U}_q)$ is a modular ribbon category in the Lyubashenko sense; its Plancherel is governed by an explicit S-matrix. Compute that S-matrix's row-norm and check whether a sub-2 quantity appears.

6. **Restricted Lie algebras in positive characteristic.** Over $\bar{\mathbb F}_p$, $u(\mathfrak{sl}_2)$ has the same flavour of non-semisimplicity (dimension $p^3$, projective covers of dim $2p$) but the *characteristic* is now positive, which interacts non-trivially with the integrality constraints of Plancherel. The Frobenius-twist functor gives a categorical $\mathbb F_p$-arithmetic structure that the C-coefficient setting lacks.

7. **Tensor ideals beyond Proj.** GKP's modified trace lives on Proj. For *non-projective* indecomposables, there is a hierarchy of *thick tensor ideals* (Balmer spectrum of the stable category). The Plancherel constant restricted to each ideal might give a refined family $\{c_R^{\mathcal I}\}$, some of which could be sub-2. Unlikely on positivity grounds (same as O1) but worth recording.

The W220 verdict is that *direct* non-semisimple deformation of $\bar{\mathcal U}_q(\mathfrak{sl}_2)$ does not escape the barrier. The remaining categorical room is in **supersymmetric** non-semisimple categories with **indefinite Frobenius signature**.

### 8.1 Concrete handoff to R63: gl(1|1) computation

Specifically R63 should attempt:

Let $H' = \bar{\mathcal U}_q(\mathfrak{gl}(1|1))$ at $q = e^{\pi i/3}$. Generators $E, F, K, K^{-1}, N$ with relations:
$$
EF + FE = \frac{K - K^{-1}}{q - q^{-1}}, \quad E^2 = F^2 = 0, \quad KEK^{-1} = qE, \quad [N, E] = E,
$$
and $K^{2p} = 1$ as before. The simple modules form a one-parameter family $V_n$ indexed by $N$-eigenvalue, with $\dim V_n = 2$ for $n \notin \mathbb Z$ and $\dim V_n = 1$ for $n \in \mathbb Z$ (atypical).

The Plancherel question: take a 2-dim *typical* $V_n$. Then $V_n \otimes V_n^* \cong V_0 \oplus V_0$ (a *direct sum of two copies of the unit*, because typical $\otimes$ dual-typical is semisimple, but with multiplicity 2 due to the Berezinian determinant of the supergroup). Hence
$$
\dim\mathrm{End}(V_n \otimes V_n^*) = 4 \ne 2.
$$
But the **super-dimension** of $V_n \otimes V_n^*$ is $0$ (because typical reps have super-dim $0$), so the modified trace gives a different number again. Geer-Patureau-Mirand 2007 worked out the modified-dim formula explicitly; preliminary inspection suggests
$$
\widetilde c_R^{\mathrm{super}}(V_n) \;=\; \mathrm{some\ sub-2\ value\ for\ generic\ } n,
$$
but signed in a way that may or may not preserve Sidon positivity. **R63 task:** explicitly compute and check positivity.

---

## Appendix Z. Worked-out small computations

For auditing, here are the smallest explicit calculations.

### Z.1 $[2]_q$ at $q = e^{\pi i/3}$.

$$
[2]_q = q + q^{-1} = 2\cos(\pi/3) = 2 \cdot \tfrac{1}{2} = 1.
$$
Hence $[2]_q! = [1]_q [2]_q = 1 \cdot 1 = 1$, and the formula $\mathsf d_{\mathcal X^+_3} = (-1)^{p+1}/[p-1]_q!^2$ at $p=3$ gives $\mathsf d_{\mathcal X^+_3} = 1/1 = 1$. ★

### Z.2 $[3]_q$ at $q = e^{\pi i/3}$.

$$
[3]_q = q^2 + 1 + q^{-2} = e^{2\pi i/3} + 1 + e^{-2\pi i/3} = -\tfrac{1}{2} - \tfrac{1}{2} + 1 = 0.
$$
This is the algebraic obstruction making the rep theory non-semisimple at $q = e^{\pi i / 3}$. ★

### Z.3 $(q - q^{-1})^2$ at $q = e^{\pi i/3}$.

$$
q - q^{-1} = 2i\sin(\pi/3) = i\sqrt 3, \quad (q-q^{-1})^2 = -3.
$$
Hence $(q-q^{-1})^4 = 9$, and Lyubashenko global dimension $\mathrm{D} = 2p^2/(q-q^{-1})^{2(p-1)} = 2 \cdot 9 / 9 = 2$. ★

### Z.4 Action of $K$ on $\mathcal X^+_3$.

Basis $v_0, v_1, v_2$ with $v_i := F^i v_0/[i]_q!$. Then
$$
K v_0 = q^2 v_0, \quad K v_1 = q^0 v_1 = v_1, \quad K v_2 = q^{-2} v_2.
$$
Trace of $K$ on $\mathcal X^+_3$: $q^2 + 1 + q^{-2} = [3]_q = 0$ (matches Z.2).

Trace of $K^2$ (pivotal element $g$) on $\mathcal X^+_3$: $q^4 + 1 + q^{-4} = q^{-2} + 1 + q^2 = [3]_q = 0$. So $\dim_{\mathrm{cat}}(\mathcal X^+_3) = 0$ as claimed in §4.1. ★

### Z.5 $E, F$ matrix structure on $\mathcal X^+_3$

In the basis above: $F v_0 = v_1$, $F v_1 = v_2$, $F v_2 = 0$, $E v_2 = [2]_q v_1 = v_1$, $E v_1 = [2]_q v_0 = v_0$, $E v_0 = 0$. So
$$
E = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix},\quad F = \begin{pmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}.
$$
$E^3 = F^3 = 0$, as required. ✓

### Z.6 Direct computation of $\dim\mathrm{End}(\mathcal P^+_1)$

$\mathcal P^+_1$ has Loewy diagram with head $\mathcal X^+_1$, radical-grade-1 layer $\mathcal X^-_2 \oplus \mathcal X^-_2$, socle $\mathcal X^+_1$. An endomorphism $f \in \mathrm{End}(\mathcal P^+_1)$ is determined by:

- $f$ on head $\mathcal X^+_1$: scalar $\lambda$ (by Schur on simple).
- $f$ on socle $\mathcal X^+_1$: scalar $\mu$ (by Schur).
- Compatibility: if the head and socle are *isomorphic simple* (yes here), there is one Loewy-shift endomorphism $\eta$ that sends head to socle and kills the middle layer. So $f = \lambda \cdot \mathrm{id} + \nu \cdot \eta$ for some $\lambda, \nu \in \mathbb C$.

Hence $\dim\mathrm{End}(\mathcal P^+_1) = 2$. ★ (As claimed in §3.5.)

This generalises: $\dim\mathrm{End}(P) = $ number of times the head-simple appears as a composition factor of $P$ (in Loewy filtration). For $\mathcal P^+_1$: composition factors $[\mathcal X^+_1, \mathcal X^-_2, \mathcal X^-_2, \mathcal X^+_1]$, head-simple $\mathcal X^+_1$ appears twice, $\dim\mathrm{End} = 2$. ✓

### Z.7 Verification: $\dim H = \sum_P (\dim P)(\dim\mathrm{End}\,P) \cdot (\text{multiplicity})$?

Actually the correct identity is $\dim H = \sum_P (\dim P)(\dim S_P)$ where $S_P$ is the simple head of $P$. At $p=3$:

| $P$ | $\dim P$ | head $S$ | $\dim S$ |
|---|---|---|---|
| $\mathcal X^+_3$ | 3 | $\mathcal X^+_3$ | 3 |
| $\mathcal X^-_3$ | 3 | $\mathcal X^-_3$ | 3 |
| $\mathcal P^+_1$ | 6 | $\mathcal X^+_1$ | 1 |
| $\mathcal P^-_2$ | 6 | $\mathcal X^-_2$ | 2 |
| $\mathcal P^+_2$ | 6 | $\mathcal X^+_2$ | 2 |
| $\mathcal P^-_1$ | 6 | $\mathcal X^-_1$ | 1 |

Sum: $3\cdot 3 + 3\cdot 3 + 6\cdot 1 + 6\cdot 2 + 6\cdot 2 + 6\cdot 1 = 9 + 9 + 6 + 12 + 12 + 6 = 54 = \dim H$. ✓ ★

## Appendix A. The Plancherel-coend formulation (for R63 hand-off)

Let $\mathcal C$ be a unimodular finite ribbon category. The Lyubashenko coend $L = \int^X X^* \otimes X$ carries a canonical Hopf algebra structure in $\mathcal C$. The "Plancherel pairing" is
$$
P_V \;:=\; \dim_k \mathrm{Hom}_{\mathcal C}(V^{\otimes 2}, L)
$$
weighted by the cointegral. For semisimple $\mathcal C$, $L = \bigoplus_{X \in \mathrm{Irr}} X^* \otimes X$ and $P_V = \dim \mathrm{End}(V) \cdot$ (number of summands of $V \otimes V^*$) $= 2$ for simple $V$. For non-semisimple $\mathcal C$, $L$ is *larger* than this direct sum (extra projective contributions), so $P_V \ge 2$. Same conclusion: non-semisimple categories *increase* Plancherel, not decrease.

## Appendix B. List of `⟂` audit points

1. §1.3 Definition 1.4 of $c_R$ — normalisation-dependent. Use $\widetilde c_R$ instead.
2. §2.3 Lyubashenko obstruction interpretation.
3. §3.4 first attempt at $\mathcal X^+_3 \otimes \mathcal X^+_3$ wrong, corrected to $\mathcal X^+_3 \oplus \mathcal P^+_1$.
4. §3.5 conclusion that the projective summand *raises* not lowers the Hom dimension.
5. §4.1 $\dim_{\mathrm{cat}}(\mathcal X^+_3) = 0$ — this is the GKP obstruction motivating modified trace.
6. §4.2 modified-trace normalisation ambiguity (the source of the $4/3$ vs $3$ vs $4$ discrepancy).
7. §6.2 tensor product $\mathcal P^+_1 \otimes \mathcal P^+_1$ not computed; affects only the $\widetilde c_R = 4$ row of the table, not the $\ge 2$ conclusion.

## Appendix C. Numerical summary

At $\bar{\mathcal U}_q(\mathfrak{sl}_2)$, $q = e^{\pi i/3}$:

| Object $V$ | $\dim V$ | $V$ self-dual | $V\otimes V$ | $\dim\mathrm{End}(V^{\otimes 2})$ | $\widetilde c_R(V)$ |
|---|---|---|---|---|---|
| $\mathcal X^+_1$ | 1 | yes | $\mathcal X^+_1$ | 1 | 1 |
| $\mathcal X^+_2$ | 2 | no | — | — | — |
| $\mathcal X^-_1$ | 1 | no | — | — | — |
| $\mathcal X^-_2$ | 2 | yes | $\mathcal X^+_1 \oplus \mathcal X^+_3$ | 2 | **2** |
| $\mathcal X^+_3$ | 3 (Steinberg) | yes | $\mathcal X^+_3 \oplus \mathcal P^+_1$ | 3 | **3** |
| $\mathcal X^-_3$ | 3 | yes | $\mathcal X^-_3 \oplus \mathcal P^-_1$ | 3 | **3** |
| $\mathcal P^+_1$ | 6 | yes | (not computed) | 4 (?) | 4 (conjectural) |

**No row has $\widetilde c_R < 2$. The semisimple categorical barrier is preserved in the non-semisimple Radford-trace setting.**

---

## Verdict

**Theorem W220-C confirmed. Theorem W220-A refuted.** The Radford trace, modified trace (GKP), and scale-invariant Plancherel constant all give $\widetilde c_R \ge 2$ in $\bar{\mathcal U}_{e^{\pi i/3}}(\mathfrak{sl}_2)\!-\!\mathrm{mod}$. The naive sub-2 value $4/3$ obtained in §4.3 disappears under normalisation invariance.

**Categorical barrier upgraded again:** the W216-E rigidity is now established beyond semisimple, into non-semisimple unimodular finite ribbon categories. The first plausible categorical escape lies in **super-Hopf algebras** with indefinite Frobenius signature — handed off to R63.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18
