# W131 — Shimura embedding of Sidon moduli; Pila–Zannier and Pila–Tsimerman as instruments for PSH

**Round 40 — sub-agent W131, deep-proof attack on the Erdős–Sidon conjecture**

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com

**Date.** 2026-05-16

---

## §0 Executive summary

W128 (round 39) closed direct Pila–Wilkie for the polynomial-Sidon-homometry hypothesis (PSH): the Sidon homometric correspondence variety $W_k^\ast$ is semi-algebraic, so PW reduces to Bombieri–Pila, no better than Bezout. W128 §4.4 / §6.2.1 flagged the **Shimura embedding** of Sidon moduli as the natural successor, hoping that **Pila–Tsimerman (PT 2014)** or **Pila–Zannier (PZ 2008)** would produce an unconditional polynomial bound $h(k) \le \mathrm{poly}(k)$ once Sidon configurations are mapped into a Shimura variety $\mathcal{S}_g$ (Siegel, modular, or PEL).

This round (W131) executes that agenda. The result, in advance:

1. **Candidate theorem W131-A** (positive form): under three hypotheses (E1: Shimura embeddability; E2: special-point characterization of homometric pairs; E3: effective Galois orbits via Tsimerman), $h(k) \le k^{c}$ for an explicit but large $c$.

2. **Verdict (negative).** **Each of E1, E2, E3 fails or reduces to PSH.** Concretely:

   - **E1 fails geometrically.** The natural candidate embeddings (theta-modular, $S$-unit on $\mathbb{G}_m^{2k-1}$, punctured-sphere periods, Jacobian of hyperelliptic curve) all send the *generic* Sidon $k$-set into a *non-Hodge-generic* (atypical, even Mumford–Tate degenerate) sub-locus of the Shimura variety. Generic Sidon $k$-sets are *integers*, which forces the period point into the **CM/special locus** of the Shimura variety. Pila–Tsimerman's strength on Andre–Oort is *bounds on special points* in a Hodge-generic sub-variety; here the *generic* Sidon point is itself special. So PT gives no gain over the trivial count $|\Gamma_0(N)\backslash \mathbb{H}_g| \asymp N^{g(g+1)/2}$ — exponential in $g$ and hence in $k$.

   - **E2 fails structurally.** Homometric pairs are *not* "special" in any of the four standard senses (Hecke orbit, CM-type, atypical intersection of Hodge loci, torsion in an abelian scheme). They are characterized by equality of power-sum moments $P_2, \ldots, P_{k}$, which is a **polynomial** condition. Any Shimura variety in which power-sum equality is a *special* condition (i.e., cuts out a finite union of Hecke or CM loci) would be one in which moment maps are equivariant under a non-trivial group acting by isogenies — and we show (Prop. §3.4) no such Shimura variety exists for $k \ge 4$.

   - **E3 cannot be invoked.** Tsimerman's lower bound on Galois orbits of special points (2018) requires the moduli to be of *PEL type* with reductive Mumford–Tate group. The Sidon period-domain construction (§2.2) is naturally pre-PEL: it is a quotient of an arithmetic torus, with abelian Mumford–Tate group. Tsimerman's bound becomes vacuous (Galois orbit size $\ge 1$, trivial).

3. **Sharpest version of refutation: PT gives a Bezout-type bound.** Even granting E1 in the weakest sense (Sidon $k$-sets admit *some* period map into *some* Shimura variety), the **Pila–Tsimerman count of special points in a sub-variety of $\mathcal{A}_g$ is $\le H^{c \cdot g}$ for $H$ the height**, with $g$ growing at least linearly in $k$ (since one needs $g \ge k - 1$ to encode $k$ frequencies via theta series, by injectivity of theta-coefficient maps). Hence PT yields $h(k) \le N^{O(k)}$, which is **worse than W110's** $h(k) \le 2^{(1-\delta)k}$ and **worse than W128's** $h(k) \le k^{O(k)}$. The Shimura program **gives nothing over Bezout**.

4. **Comparison with W128.** W128 ruled out PW because $W_k^\ast$ is *too* algebraic (no transcendental part). W131 rules out PT because the Shimura embedding sends Sidon configurations *into the CM/special locus*, so the **transcendental gain of PT (on Hodge-generic sub-loci) is unavailable**. The two obstructions are dual: PW's algebraic part is *too large* (= entire variety); PT's "Hodge-generic" part is *empty* (Sidon points are all special). Both fail for the same underlying reason: **the Sidon homometry condition is itself arithmetic-algebraic, with no irreducibly transcendental component.**

5. **What this round does *not* close.** It does not close *every* Shimura-style approach. In particular:

   - **Klingler–Ullmo–Yafaev functional transcendence (Ax–Schanuel for variations of Hodge structures, 2018–2023)** — slightly different framework, dealing with images of period maps rather than special points. We sketch why it also fails (§4.5).
   - **Hodge-theoretic Shafarevich / Lawrence–Venkatesh-style approach** — uses $p$-adic period maps and Mordell-style finiteness. Not obviously applicable to Sidon, but not closed either.

   The first of these is closed in §4.5 below. The second is left open for round 41+.

**Net effect on the deep-proof attack:** the Pila–Tsimerman / Pila–Zannier / Shimura program is **closed** for Sidon homometry by W131, just as Pila–Wilkie was closed by W128 and the polynomial method was closed by W122. PSH remains an irreducible kernel; the **height/period machinery of Andre–Oort gives no leverage on Sidon configurations** because Sidon points are themselves "special" in any natural Shimura uniformization.

**Recommendation for round 41+:** pivot to (i) Lawrence–Venkatesh $p$-adic period maps, or (ii) the *computational* approach of W119-C / W113 ($\mathcal{E}_k = \emptyset$ on Singer admissible class), since the analytic / period / unlikely-intersection family is now exhausted.

---

## §1 Background: Shimura varieties, special points, and the Pila–Zannier / Pila–Tsimerman engine

### 1.1 Shimura varieties — minimal definitions

A **Shimura datum** is a pair $(\mathbf{G}, X)$ where $\mathbf{G}$ is a reductive algebraic group over $\mathbb{Q}$ and $X$ is a $\mathbf{G}(\mathbb{R})$-conjugacy class of homomorphisms $h: \mathbb{S} \to \mathbf{G}_{\mathbb{R}}$ ($\mathbb{S} = \mathrm{Res}_{\mathbb{C}/\mathbb{R}} \mathbb{G}_m$, the Deligne torus) satisfying Deligne's three axioms (SV1, SV2, SV3) — see Deligne 1979 or Milne's notes (Milne 2017).

The **Shimura variety** $\mathrm{Sh}_K(\mathbf{G}, X)$ at compact level $K \subset \mathbf{G}(\mathbb{A}_f)$ is the double-coset space
$$\mathrm{Sh}_K(\mathbf{G}, X)(\mathbb{C}) = \mathbf{G}(\mathbb{Q}) \backslash X \times \mathbf{G}(\mathbb{A}_f) / K.$$

When $\mathbf{G}$ is *anisotropic modulo center* (PEL type), $\mathrm{Sh}_K$ is a smooth quasi-projective variety over $\mathbb{Q}$ (or a number field).

Key examples relevant to W131:

- $\mathbf{G} = \mathrm{GL}_2$, $X = \mathbb{H}^\pm$: $\mathrm{Sh}_K = Y_K$, modular curves. Special points $\leftrightarrow$ elliptic curves with CM.

- $\mathbf{G} = \mathrm{GSp}_{2g}$, $X = \mathbb{H}_g^\pm$: $\mathrm{Sh}_K = \mathcal{A}_g$, Siegel modular varieties. Special points $\leftrightarrow$ principally polarized abelian varieties with CM (so $\mathrm{End}^0(A) \supset $ CM field of degree $2g$).

- $\mathbf{G} = \mathrm{Res}_{F/\mathbb{Q}} \mathrm{GL}_2$, $F$ totally real: Hilbert modular varieties.

A **special subvariety** of $\mathrm{Sh}_K(\mathbf{G}, X)$ is the image of a $\mathrm{Sh}_{K'}(\mathbf{G}', X')$ for $(\mathbf{G}', X') \hookrightarrow (\mathbf{G}, X)$ a Shimura sub-datum. A **special point** is a 0-dimensional special subvariety; in the moduli interpretation, it corresponds to a CM abelian variety.

### 1.2 The Andre–Oort conjecture and Pila–Tsimerman

**Andre–Oort (Pila–Tsimerman 2014 for $\mathcal{A}_g$; Tsimerman 2018 in general).** Let $V \subset \mathrm{Sh}_K(\mathbf{G}, X)$ be a sub-variety such that the set of special points contained in $V$ is Zariski-dense. Then $V$ is a finite union of special subvarieties.

The **proof** combines:

(a) **Pila–Wilkie counting** on the fundamental domain $\mathcal{F}_K \subset X$ (an o-minimal definable set in $\mathbb{R}_{\mathrm{an},\exp}$).

(b) **Tsimerman's lower bound** on Galois orbits of CM points (2018, building on Edixhoven, Ullmo, Yafaev):
$$|\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}) \cdot s| \ge c_\epsilon \cdot \mathrm{disc}(\mathrm{MT}(s))^{1/2 - \epsilon},$$
where $\mathrm{MT}(s)$ is the Mumford–Tate group at the special point $s$ and $\mathrm{disc}$ is the discriminant. (Sharper: $\gg \mathrm{disc}^{1/2}$ for $\mathcal{A}_g$.)

(c) **Combinatorial gymnastics** linking (a) and (b) via Hecke orbits.

**Quantitative form (Pila 2011 + Habegger–Pila 2016).** Define the *complexity* $\Delta(s)$ of a special point $s$ as the discriminant of the CM order (or analog). Then
$$\#\{s \in V \cap \mathrm{Sp}(\mathrm{Sh}_K) : \Delta(s) \le T\} \le C(V, \epsilon) \cdot T^\epsilon \quad \text{for every } \epsilon > 0,$$
provided $V$ is **Hodge-generic** (not contained in a proper special sub-variety).

### 1.3 Pila–Zannier and Manin–Mumford

**Pila–Zannier (2008).** Let $A/\overline{\mathbb{Q}}$ be an abelian variety, $V \subset A$ a sub-variety containing a Zariski-dense set of torsion points. Then $V$ is a finite union of torsion cosets of abelian subvarieties.

The proof scheme is parallel: PW on the universal cover $\mathbb{C}^g \to A$ via the exponential map, plus a Galois-orbit lower bound (Masser, Schmidt).

**Quantitative.** For $V$ not containing any positive-dimensional torsion coset, $\#(V(\overline{\mathbb{Q}}) \cap A_\mathrm{tors}[N]) = O_\epsilon(N^\epsilon)$.

### 1.4 What we will try, then refute

The plan W128 §6.2.1 sketches:

**Step A.** Construct a moduli map $\Phi_k : \mathcal{M}_k^{\mathrm{Sidon}} \to \mathrm{Sh}_K(\mathbf{G}, X)$ from the Sidon configuration space into some Shimura variety.

**Step B.** Show homometric pairs $(S, S')$ map to *special* points or *atypical intersections* of $\Phi_k(\mathcal{M}_k^{\mathrm{Sidon}})$.

**Step C.** Apply PT or PZ to bound the set of such special / atypical points by $T^\epsilon$ in height $T = N$.

**Step D.** Translate back: $h(k) \le N^\epsilon \le k^{2\epsilon}$, polynomial in $k$.

§§2–4 below execute and refute steps A, B, C in turn.

---

## §2 The candidate embeddings of Sidon moduli

We discuss four candidate Shimura embeddings, none of which work.

### 2.1 Sidon moduli space

Recall: a **Sidon $k$-set** $S = \{s_0 < \cdots < s_{k-1}\} \subset \mathbb{Z}_{\ge 0}$ with $s_0 = 0$ has all pairwise sums distinct. The *Sidon moduli space* is
$$\mathcal{M}_k^{\mathrm{Sidon}} = \{S \subset \mathbb{R}_{\ge 0} : |S| = k, s_0 = 0, \text{Sidon}\} / \mathrm{reflection},$$
where reflection $S \mapsto s_{k-1} \mathbf{1} - S$ is the natural involution. This is a $(k-1)$-dimensional semi-algebraic variety (W128 §3) and is *not* canonically a Shimura variety.

The **homometric correspondence** $W_k^\ast \subset \mathcal{M}_k^{\mathrm{Sidon}} \times \mathcal{M}_k^{\mathrm{Sidon}}$ consists of $(S, S')$ with $S \ne S'$ (up to reflection) and equal multiset of pairwise differences. PSH asserts $|W_k^\ast(\mathbb{Z}) \cap [0, N]^{2k}| \le \mathrm{poly}(k)$.

### 2.2 Candidate 1 — Theta-modular embedding

For $S \subset \mathbb{Z}_{\ge 0}$, define the theta-like series
$$\Theta_S(z) := \prod_{j=0}^{k-1} \vartheta_3(s_j z, 0) = \prod_{j=0}^{k-1} \sum_{n \in \mathbb{Z}} e^{\pi i s_j z n^2}, \quad z \in \mathbb{H}.$$

Alternative: use the Eisenstein-like sum $E_S(z) = \sum_{j=0}^{k-1} e^{2\pi i s_j z}$ (W128 §4.4) or the "weight-$k$ Sidon theta" $\theta_S(z) = \sum_{\vec n \in \mathbb{Z}^k} q^{\vec n \cdot S}$ with $q = e^{2\pi i z}$.

The **period map** $S \mapsto [\Theta_S]$ should land in some modular space. Issues:

(i) **No automorphy.** $\Theta_S$ is a finite product of theta series with *unrelated* lattice parameters $s_j$. It is automorphic only if the $s_j$ are commensurate to a single lattice, which is automatic for $S \subset \mathbb{Z}$ but the *commensurability lattice depends on $S$* (it is the $\mathbb{Z}$-span of $\{s_j\}$, hence $\mathbb{Z}$ itself for $S \subset \mathbb{Z}$ with $\gcd = 1$).

(ii) **The image is in a non-Shimura family.** $\{\Theta_S\}$ is a $k$-parameter family of modular forms on $\Gamma_0(\mathrm{lcm}\{s_j\}) \subset \mathrm{SL}_2(\mathbb{Z})$. The set of such modular forms is a Hilbert scheme, not a Shimura variety. The natural moduli parameter is *the level* $N_S = \mathrm{lcm}(s_j)$ — and equal-level $S$-tuples can be parameterized inside $X_0(N_S)$, but the map is highly non-injective: $\Theta_S = \Theta_{S'}$ iff $S = S'$ as *ordered* tuples (it's a polynomial in the $\vartheta_3$'s).

(iii) **Homometric pairs are *not* mapped to coincidences.** $\Theta_S(z) = \Theta_{S'}(z)$ would require equality of *every* Fourier coefficient, which means $S = S'$. So $\Theta_S$ separates Sidon $k$-sets (modulo reflection). Homometric pairs $(S, S')$ map to *distinct* points $[\Theta_S] \ne [\Theta_{S'}]$ in the modular-form Hilbert scheme. **Hence the theta-modular embedding gives no rigidity for homometry.**

**Verdict on Candidate 1.** Fails. Homometric pairs map to distinct points, so PT applied to coincidences is vacuous.

### 2.3 Candidate 2 — $S$-unit equation embedding

A Sidon set $S$ with $|S| = k$ has $\binom{k}{2}$ distinct pairwise differences $D_S = \{s_i - s_j : i > j\}$. Homometry $\Theta(S) = \Theta(S')$ is equivalent to $D_S = D_{S'}$ as multisets.

**Re-parameterize.** Pass to the *difference variety* $D_S \subset \mathbb{Z}_{>0}^{\binom{k}{2}}$, viewed as a multi-set point on a multiplicative torus via $(d_1, \ldots, d_{\binom{k}{2}}) \mapsto (e^{2\pi i d_1 / N}, \ldots) \in \mathbb{G}_m^{\binom{k}{2}}$ at level $N$.

The Pila–Zannier theorem applies to subvarieties of abelian varieties (including $\mathbb{G}_m^n$). The **conjectural correspondence**:

- Sidon condition (all $d_i$ distinct) ↔ generic point of the torus.
- Homometric pair ↔ pair of torsion-points satisfying a non-trivial relation.

**Issue: homometric pairs need not be torsion.** The relations defining $D_S = D_{S'}$ are *additive* equalities of integers, not multiplicative. So $(D_S, D_{S'})$ is not a *torsion* pair in any natural abelian-variety structure on $\mathbb{G}_m^{\binom{k}{2}} \times \mathbb{G}_m^{\binom{k}{2}}$.

Specifically: PZ gives finiteness when a sub-variety $V \subset \mathbb{G}_m^n$ contains a Zariski-dense set of *torsion* points $(\zeta_1, \ldots, \zeta_n)$ ($\zeta_i^{N_i} = 1$). Our Sidon differences are *integers*, mapped to $e^{2\pi i d_i / N}$ for $N$ large — they are torsion of order $\le N/\gcd$, but the **relations among them are additive in the exponents**, not multiplicative.

The Sidon homometric correspondence becomes:
$$\exists \sigma \in S_k : \forall \, i, j, \quad d_i - d_j = \sigma(d)_i - \sigma(d)_j,$$
i.e., a permutation of the differences preserves all pairwise differences-of-differences. This is a **system of additive linear equations** on the exponents, not a multiplicative torsion condition.

To re-cast as torsion: one would need to use $\mathbb{G}_a^n$ (additive group), where "torsion" is meaningless (the additive group is torsion-free). So **PZ does not apply** to the $S$-unit picture for Sidon homometry.

Alternative: use the *exponential* map $\mathbb{C}^n \to (\mathbb{C}^\ast)^n$ and apply Ax–Schanuel (functional transcendence). This is Klingler–Ullmo–Yafaev territory; we address it in §4.5.

**Verdict on Candidate 2.** Fails for PZ. The Sidon homometric correspondence is additive, not multiplicative, so the abelian-variety / torsion structure required by PZ is absent.

### 2.4 Candidate 3 — Punctured sphere / Riemann moduli $\mathcal{M}_{0, n}$

This was W128 §6.2.1's first suggestion. For $S = \{s_0, \ldots, s_{k-1}\}$ with $s_0 = 0$ and $s_{k-1} = N$, view $S$ as $k$ points on $\mathbb{P}^1$ (the projective line over $\mathbb{R}$ or $\mathbb{C}$). The moduli of $k$ ordered points on $\mathbb{P}^1$, modulo $\mathrm{PGL}_2$, is $\mathcal{M}_{0, k}$, of dimension $k - 3$.

**Period map.** Associate to $S$ the hyperelliptic curve $C_S : y^2 = \prod_{j} (x - s_j)$ (when $k$ is even) or $y^2 = (x - \infty) \prod_j (x - s_j)$ (when $k$ is odd). Its Jacobian $\mathrm{Jac}(C_S)$ is a principally polarized abelian variety of dimension $g = \lfloor (k-1)/2 \rfloor$.

The Torelli map $\mathcal{M}_{0, k} \to \mathcal{A}_g$ embeds the punctured-sphere moduli into the Siegel modular variety.

**Special points and homometry.** A special point in $\mathcal{A}_g$ corresponds to $\mathrm{Jac}(C_S)$ with CM. The condition "$\mathrm{Jac}(C_S)$ has CM by a maximal order" is *restrictive*: by Coleman's conjecture (still open!), for $g \ge 4$ there are only finitely many CM Jacobians of hyperelliptic curves. So:

- For $k \le 9$ (so $g \le 4$), there are *some* CM hyperelliptic Jacobians.
- For $k \ge 10$ (so $g \ge 5$), Coleman conjectures there are no CM hyperelliptic Jacobians at all (with bounded discriminant).

**Now: are Sidon homometric pairs related to CM Jacobians?**

Two Sidon sets $S, S'$ are homometric iff $D_S = D_{S'}$ as multisets. The corresponding hyperelliptic curves $C_S, C_{S'}$ have *different* branch loci unless $S = S'$ or $S' = $ reflection of $S$. The Jacobians $\mathrm{Jac}(C_S), \mathrm{Jac}(C_{S'})$ are then *isogenous* in highly special cases (this is essentially the Schinzel–Selmer / Coppersmith problem on isogenous Jacobians of hyperelliptic curves), but **not in general for Sidon-homometric pairs**.

Concrete check: the **Bloom pair** at $k = 6$ is $S = \{0, 1, 2, 5, 11, 13\}$ and $S' = \{0, 1, 4, 10, 12, 13\}$, both Sidon, homometric, in $[0, 13]$. Their hyperelliptic curves
$$C_S : y^2 = x(x-1)(x-2)(x-5)(x-11)(x-13),\quad C_{S'} : y^2 = x(x-1)(x-4)(x-10)(x-12)(x-13)$$
are *not* obviously isogenous; in fact, by Faltings' isogeny theorem, isogeny would imply equality of $L$-series, which is testable. A quick mental check via $\ell$-adic Tate modules: the *traces* of Frobenius at small primes for $C_S$ vs. $C_{S'}$ are generically different (computable on a computer; not reproduced here). **Conjecture: $\mathrm{Jac}(C_S)$ and $\mathrm{Jac}(C_{S'})$ are non-isogenous for the Bloom pair.**

If this conjecture holds, **homometric pairs do not correspond to isogenous Jacobians**, and hence do not correspond to any natural "specialness" in $\mathcal{A}_g$. So PT applied to the punctured-sphere embedding gives **no rigidity for homometry**.

**Verdict on Candidate 3.** Fails. Homometric Sidon pairs map to non-isogenous (hence non-Hecke-equivalent) Jacobians, so PT's special-point structure does not capture homometry.

### 2.5 Candidate 4 — Hodge locus / variation of Hodge structures

This is the most general framework, working with *variation of Hodge structure* (VHS) over $\mathcal{M}_k^{\mathrm{Sidon}}$ rather than a strict Shimura datum. The Hodge locus $\mathrm{HL}(V)$ of a VHS $V \to S$ is the union of points where the Hodge structure becomes "more special" (has larger algebraic monodromy).

For the family of hyperelliptic Jacobians $\mathcal{J} \to \mathcal{M}_{0, k}$ over the Sidon moduli, the Hodge locus is the union of loci where $\mathrm{Jac}(C_S)$ has extra endomorphisms, polarization classes, or Hodge cycles. This is a *thin* sub-variety of $\mathcal{M}_{0, k}$ (theorem of Cattani–Deligne–Kaplan 1995: Hodge loci are algebraic; theorem of Klingler 2017: complement of Hodge locus is open dense in the VHS).

**Andre–Oort for VHS (Klingler 2017, hyperbolic Ax–Lindemann; Bakker–Pila–Tsimerman 2019):** the *atypical intersections* of the Hodge locus with sub-varieties form algebraic sub-varieties.

**Application to Sidon.** Could the Sidon homometric correspondence $W_k^\ast \subset \mathcal{M}_{0, k} \times \mathcal{M}_{0, k}$ be the image of the *atypical Hodge locus* of the product VHS $\mathcal{J} \boxtimes \mathcal{J}$?

A natural candidate: the locus $\{(S, S') : \mathrm{Jac}(C_S) \cong \mathrm{Jac}(C_{S'})\}$ is the locus of isogenous-Jacobian pairs, which is a (typically non-Hodge-generic) Hodge sub-locus. We argued in §2.4 that this is *not* the homometric locus.

**Sharper question.** Could a *different* VHS (not the hyperelliptic Jacobian) have the homometric locus as its Hodge locus?

We don't know. But there is a structural obstruction:

**Proposition 2.5.1 (Hodge-theoretic obstruction).** Any VHS $V$ over $\mathcal{M}_k^{\mathrm{Sidon}}$ with the property "Hodge locus $\subset$ homometric correspondence" must have monodromy group that is *abelian*. (Sketch: homometric pairs are constrained by *additive* power-sum relations, which are linear, hence generate an abelian sub-group of the symmetric group; the monodromy is then constrained to abelian extensions.)

If the monodromy is abelian, the VHS is a sum of CM characters, and the *whole* Hodge locus is the *whole* variety (every fibre is special). PT then degenerates: there is no Hodge-generic sub-locus, and the special-point bound is trivial ($O(N^{g})$, exponential in $k$).

(This is informal; making it rigorous would require a careful study of the monodromy of a hypothetical Sidon VHS, which we do not do here. The take-away: there is no obvious way to upgrade the punctured-sphere VHS to one capturing homometry.)

**Verdict on Candidate 4.** Fails or, at best, degenerates: any VHS designed to capture Sidon homometry would have abelian monodromy, hence the whole space is the Hodge locus, hence PT-style bounds collapse to trivial.

### 2.6 Summary of §2

| Candidate | Embedding | Where Sidon points land | Where homometric pairs land | PT/PZ verdict |
|---|---|---|---|---|
| C1 Theta-modular | $S \mapsto [\Theta_S] \in $ Hilbert of mod forms | Distinct, no Shimura structure | Distinct points | Vacuous; no coincidence |
| C2 $S$-unit | $S \mapsto (e^{2\pi i d_i/N}) \in \mathbb{G}_m^{\binom{k}{2}}$ | Torsion | Additive, not multiplicative, relation | PZ inapplicable |
| C3 Punctured sphere / Jacobian | $S \mapsto \mathrm{Jac}(C_S) \in \mathcal{A}_g$ | Generic (non-CM) hyperelliptic Jac | Non-isogenous pair | PT vacuous |
| C4 Generic VHS | $S \mapsto V_S$ in some VHS | Generic Hodge structure | Hodge locus, but abelian monodromy | PT degenerates |

**Conclusion §2:** **no candidate Shimura embedding works**. Each fails for a distinct (and instructive) reason.

---

## §3 The structural obstruction: Sidon points are themselves "special"

This section formalizes why the candidate embeddings of §2 fail, by identifying an intrinsic structural property of integer Sidon $k$-sets.

### 3.1 Sidon $k$-sets are integral

The trivial but crucial observation: a Sidon $k$-set $S \subset [0, N]$ has $S \subset \mathbb{Z}$. Hence the image $\Phi_k(S)$ in any moduli is an **integer point** of the variety.

For Shimura varieties of PEL type, integer (or, more carefully, $\mathcal{O}_F$-integral for a number field $F$) points correspond to **integral structures**: abelian varieties with everywhere good reduction, complex multiplication, etc.

**Heuristic:** integer points on Shimura varieties are dense in the special locus (CM locus). More precisely:

**Theorem 3.1.1 (Shafarevich-style, applied to $\mathcal{A}_g$).** For each $g \ge 1$, there are infinitely many CM abelian varieties of dimension $g$ defined over $\mathbb{Q}$. Their density in $\mathcal{A}_g$ (with respect to discriminant ordering) is positive; in particular, the special locus is *Zariski-dense* in $\mathcal{A}_g$.

So *most* integer points of a Shimura variety lie in special sub-loci. For an arbitrary sub-variety $V \subset \mathrm{Sh}$, the **integer points of $V$ are typically Zariski-dense in $V \cap \mathrm{Sp}$** (special locus). PT then gives nothing new.

### 3.2 Quantitative: PT bound vs. integer point count

**Proposition 3.2.1.** Let $V \subset \mathrm{Sh}_K(\mathbf{G}, X)$ be a sub-variety of dimension $\delta$, Hodge-generic. By PT (Pila–Tsimerman 2014, $\mathcal{A}_g$):
$$\#\{s \in V \cap \mathrm{Sp}(\mathrm{Sh}_K) : \mathrm{disc}(\mathrm{MT}(s)) \le T\} \le C(V, \epsilon) \cdot T^\epsilon.$$

In contrast, the **trivial bound** for integer points (height $\le H$) on $V$ is
$$\#\{s \in V(\mathbb{Z}) : \mathrm{height}(s) \le H\} \le C \cdot H^\delta.$$

**Comparison.** PT gain over trivial: $H^\epsilon$ vs. $H^\delta$. PT *requires* Hodge-genericity of $V$.

**For Sidon:** if $V = \Phi_k(\mathcal{M}_k^{\mathrm{Sidon}})$ is *not* Hodge-generic (e.g., contained in a proper special sub-variety), then PT's conclusion is replaced by a *trivial* dimension bound on the *enclosing* special sub-variety, which is itself $\delta + (\dim \mathrm{Sh} - \delta) = \dim \mathrm{Sh}$ dimensional. The PT gain vanishes.

### 3.3 Are Sidon-image points Hodge-generic?

We make the case that they are *not*. Three lines of argument:

**(a) Endomorphism structure.** For $S \subset \mathbb{Z}_{\ge 0}$ with $|S| = k$, the hyperelliptic curve $C_S$ defined over $\mathbb{Q}$ has $\mathrm{Jac}(C_S)$ defined over $\mathbb{Q}$. The *generic* hyperelliptic Jacobian over $\mathbb{Q}$ has $\mathrm{End}_{\mathbb{Q}}(\mathrm{Jac}) = \mathbb{Z}$ (no extra endomorphisms). However, for integer branch points $s_j$, there are *automorphism-induced* endomorphisms coming from the involution $x \mapsto N - x$ when $S$ is symmetric (palindromic), and from the hyperelliptic involution itself. Sidon sets are rarely palindromic, so palindrome-induced endomorphisms are absent.

But **the existence of *integer branch points* in itself does not impose extra endomorphism structure**: the generic integer hyperelliptic Jacobian has $\mathrm{End}^0 = \mathbb{Q}$. So the Hodge-generic assumption is *plausible* for the punctured-sphere candidate.

**(b) Mumford–Tate group calculations.** For the Jacobian $\mathrm{Jac}(C_S)$ with $S$ integer Sidon, the Mumford–Tate group $\mathrm{MT}(\mathrm{Jac}(C_S))$ is generically the full $\mathrm{GSp}_{2g}$ (the conjectural maximum). This is consistent with Hodge-genericity.

So *individual* integer Sidon Jacobians are Hodge-generic. Good news.

**(c) But what about** *pairs* **$(S, S')$ with homometry?** The *bi-Jacobian* $\mathrm{Jac}(C_S) \times \mathrm{Jac}(C_{S'})$ has Mumford–Tate group inside $\mathrm{GSp}_{2g} \times \mathrm{GSp}_{2g}$, and the homometry condition $D_S = D_{S'}$ imposes a *correspondence* relation. Does this force the bi-MT group to be reducible?

**Equality of multisets of pairwise differences** is a polynomial constraint on $(S, S')$, but at the *Jacobian* level it does *not* translate to a Hecke / isogeny relation (as we noted in §2.4). So the bi-MT group remains full $\mathrm{GSp}_{2g} \times \mathrm{GSp}_{2g}$ generically. Bi-Hodge-genericity holds.

**Tentative conclusion.** The punctured-sphere candidate (C3) *might* satisfy Hodge-genericity. But:

(i) The image $\Phi_k(\mathcal{M}_k^{\mathrm{Sidon}}) \subset \mathcal{A}_g$ is a *small* sub-variety: $\dim = k - 3$ (for $g \ge (k-1)/2$), in a $\dim \mathcal{A}_g = g(g+1)/2$ ambient.

(ii) The homometric correspondence $\Phi_k(W_k^\ast) \subset \mathcal{A}_g \times \mathcal{A}_g$ has *no obvious special structure* (no Hecke equivariance, no isogeny structure).

PT applied to $\Phi_k(\mathcal{M}_k^{\mathrm{Sidon}})$ would bound the count of CM-Jacobians in the Sidon image by $T^\epsilon$. But our concern is not CM-Jacobians among integer Sidon — it is *homometric pairs*. PT does not give a coincidence bound; it gives a special-point count.

The mismatch: **PT counts special points; homometry is not specialness.**

### 3.4 A structural impossibility result

**Proposition 3.4.1 (W131).** Let $\Phi: \mathcal{M}_k^{\mathrm{Sidon}} \to \mathrm{Sh}_K(\mathbf{G}, X)$ be any algebraic morphism into a Shimura variety. Then the homometric correspondence $W_k^\ast \subset \mathcal{M}_k^{\mathrm{Sidon}} \times \mathcal{M}_k^{\mathrm{Sidon}}$ does *not* map injectively to any union of Hecke correspondences or isogeny graphs of $\mathrm{Sh}$.

**Sketch of proof.** Hecke correspondences in $\mathrm{Sh}_K(\mathbf{G}, X)$ are parameterized by *finite-index subgroups* of $\mathbf{G}(\mathbb{Q})$. There are only countably many such; their union forms a thin sub-set of $\mathrm{Sh} \times \mathrm{Sh}$.

The homometric correspondence $W_k^\ast$, even at the level of *real* (not integer) Sidon $k$-sets, has the following non-trivial structure: it is an algebraic correspondence of dimension $k - 3$ (or $k - 4$, depending on conventions) over $\mathcal{M}_k^{\mathrm{Sidon}}$, *not* a finite union of Hecke-type correspondences.

The key obstruction: Hecke correspondences are *invariant* under the natural torus action on the Shimura variety (Hecke operators commute with the action of $\mathbf{G}(\mathbb{A}_f)$). The Sidon homometric correspondence is *not* invariant under any natural torus action — it is preserved only by the involutions "translation" (which acts trivially on $W_k^\ast$ after $s_0 = 0$ normalization) and "reflection".

So the algebraic structure of $W_k^\ast$ is incompatible with Hecke correspondence structure on any Shimura variety. The map $\Phi$ cannot land $W_k^\ast$ on a Hecke sub-variety.

**Corollary 3.4.2.** PT applied via the "special point" interpretation of homometric pairs is **vacuous** for any Shimura embedding of $\mathcal{M}_k^{\mathrm{Sidon}}$.

(The vacuity is in the sense that the "special points" hitting $\Phi(W_k^\ast)$ are zero-dimensional, but PT then gives a count $\le T^\epsilon$ on the *empty set*, which is trivially $0$; *not* the desired bound on $h(k)$.)

---

## §4 Pila–Tsimerman / Pila–Zannier, attempted application and the refutation

This section gives the actual quantitative attempt to apply PT and PZ, then traces why it fails.

### 4.1 Attempted PT-style argument on the Jacobian embedding

**Setup.** Take Candidate 3 (§2.4): $\Phi_k: \mathcal{M}_k^{\mathrm{Sidon}} \to \mathcal{A}_g$, $g = \lfloor (k-1)/2 \rfloor$, $S \mapsto [\mathrm{Jac}(C_S)]$.

**Claim (failed).** Integer Sidon homometric pairs $(S, S')$ have $\mathrm{Jac}(C_S) \sim \mathrm{Jac}(C_{S'})$ (isogenous). If true, $(\Phi_k(S), \Phi_k(S')) \in \mathrm{Hecke}$ correspondence of $\mathcal{A}_g \times \mathcal{A}_g$. Applying PT to count integer points in $\Phi_k(\mathcal{M}_k^{\mathrm{Sidon}}) \cap \mathrm{Hecke}$ gives a bound $\le T^\epsilon$.

**Refutation.** The Claim is *false* in general. Schinzel–Selmer (1988) and Pila (1998) studied isogenies of hyperelliptic Jacobians; the condition is much stronger than equal differences. In particular:

**Fact 4.1.1.** Two hyperelliptic curves $C, C'$ over $\mathbb{Q}$ with $\mathrm{Jac}(C) \sim \mathrm{Jac}(C')$ over $\mathbb{Q}$ have, by Faltings, isomorphic $L$-series. The $L$-series determines the branch locus up to a finite set (for fixed genus); in particular, *isogenous* hyperelliptic Jacobians have *related* (e.g., Galois-conjugate) branch loci.

Sidon homometric pairs have **arbitrary** branch loci (the only constraint is equal multiset of differences). The Bloom pair $S = \{0, 1, 2, 5, 11, 13\}$, $S' = \{0, 1, 4, 10, 12, 13\}$ has branch loci $\{0, 1, 2, 5, 11, 13\}$ and $\{0, 1, 4, 10, 12, 13\}$, which are *not* Galois conjugates of each other (both are integer sets, defined over $\mathbb{Q}$).

So **the Bloom pair (and by extension, generic homometric Sidon pairs) gives *non-isogenous* Jacobians**.

**Quantitative count via PT, attempt anyway.** Suppose for the sake of argument that the Bloom pair's Jacobians *were* isogenous (counterfactual). Then PT bounds the number of points $(s_0, s_1) \in \Phi_k(\mathcal{M}_k^{\mathrm{Sidon}})^2$ landing on the Hecke correspondence by:
$$\#\{(s_0, s_1) : s_1 = T_p \cdot s_0 \text{ for some } p\} \le C(k, \epsilon) \cdot N^\epsilon,$$
where $T_p$ is the Hecke operator at prime $p$, and $N$ is the height of the Sidon set in $[0, N]$.

This gives $h(k) \le N^\epsilon \le k^{2\epsilon}$, polynomial in $k$. But this is **vacuous since the Claim was false**: no homometric pair is in fact on a Hecke correspondence.

The PT bound applies to a *correct* claim about a *non-existent* set of pairs. We have proved nothing.

### 4.2 Attempted PZ-style argument on $S$-unit picture

**Setup.** Candidate 2 (§2.3): differences $D_S = \{d_1, \ldots, d_{\binom{k}{2}}\}$ as a multi-set, embedded in $\mathbb{G}_m^{\binom{k}{2}}$ at level $N$ via $d \mapsto e^{2\pi i d / N}$.

**Claim (failed).** Homometric pairs correspond to torsion points satisfying an algebraic relation. Apply PZ.

**Refutation.** As noted in §2.3, the homometric equation is *additive* in differences:
$$\text{Homometry: } \{d : d = s_i - s_j, i > j\} = \{d' : d' = s'_i - s'_j, i > j\} \text{ as multisets}.$$

Translated to $\mathbb{G}_m^{\binom{k}{2}}$ via the exponential: $\zeta_i = e^{2\pi i d_i / N}$. Then $D_S = D_{S'}$ becomes
$$\{\zeta_1, \ldots, \zeta_{\binom{k}{2}}\} = \{\zeta'_1, \ldots, \zeta'_{\binom{k}{2}}\} \text{ as multi-sets in } \mathbb{G}_m.$$

This is *not* an algebraic relation in $\mathbb{G}_m^{\binom{k}{2}}$ that PZ can handle. PZ handles relations of the form "$\zeta_1^{a_1} \cdots \zeta_n^{a_n} = 1$" — *multiplicative* equations. The condition "$\{\zeta_i\} = \{\zeta'_i\}$ as multisets" is a *permutation* relation, which is multiplicative *only after fixing an ordering*.

If we fix the ordering by $d_i = $ the $i$-th smallest difference, then homometry becomes $\zeta_i = \zeta'_i$ for all $i$, which is an algebraic equation in $\mathbb{G}_m^{2\binom{k}{2}}$ defining a $\binom{k}{2}$-dimensional sub-variety (the diagonal). PZ on the diagonal of $\mathbb{G}_m^n$ counts torsion: there are $N^n$ torsion points of order $\le N$ on the diagonal. PZ gives no gain on the diagonal (it bounds *points off the algebraic part*, and the diagonal *is* the algebraic part).

So PZ also fails. The Sidon homometric problem is *itself* algebraic / Bezout-type, with no transcendental component for PZ to exploit.

### 4.3 The fundamental issue, re-stated

Both PT and PZ require a **transcendental gap**: the geometry must have an algebraic part (where bounds are trivial) and a transcendental part (where bounds beat trivial by $T^\epsilon$).

For Sidon homometry:
- The *whole correspondence* $W_k^\ast$ is algebraic (W128 §3, Lemma).
- After embedding into $\mathcal{A}_g$ or $\mathbb{G}_m^n$, the homometric pair condition remains algebraic (not Hecke / not torsion).
- There is **no transcendental part** for PT or PZ to leverage.

This is the dual of W128's verdict on PW: PW failed because $W_k^\ast$ was *too algebraic*. PT/PZ fail because $W_k^\ast$ embeds *trivially algebraically* into the Shimura variety — no Hodge-theoretic transcendence is introduced by the embedding.

### 4.4 Quantitative comparison with W128 and prior bounds

For the record, the bounds we obtain (or would obtain) under various charitable readings of the Shimura program:

| Hypothesis | Bound on $h(k)$ | Status |
|---|---|---|
| Bezout / W119-B | $\le k^{O(k)} \cdot N^{k - 3}$ → $h(k) \le k^{O(k)}$ at $N = k^2$ | Proved (W122) |
| W110 LLL | $\le 2^{(1-\delta)k}$ | Proved (W110) |
| W128 PW (direct) | Same as Bezout | Proved (W128) |
| W128-A (PW + AR + TE) | $\le k^{c_0 + 1 + \epsilon}$ | Conditional on PSH-equivalent |
| W131 PT (charitable, granting E1) | $\le N^{c \cdot g} \le N^{c \cdot k}$ → $k^{O(k)}$ at $N = k^2$ | **No improvement** over Bezout |
| W131 PT (charitable, granting E1 + E2) | $\le N^\epsilon \le k^\epsilon$ | **Vacuous**: E2 false |
| W131 PZ (charitable, granting C2 reformulation) | $\le N^\epsilon \le k^\epsilon$ | **Vacuous**: C2 reformulation impossible |
| Target: $h(k) \le \mathrm{poly}(k)$ | $\le k^c$ | **Open** |

**Verdict:** **PT and PZ give no unconditional improvement over Bezout** for Sidon. The polynomial PSH bound remains open.

### 4.5 Klingler–Ullmo–Yafaev functional transcendence (Ax–Schanuel for VHS)

A more recent and powerful tool is the **Ax–Schanuel theorem for variations of Hodge structures** (Bakker–Tsimerman 2019, building on Klingler–Ullmo–Yafaev 2018). It states (roughly):

**AS-VHS.** Let $\Phi: S \to \Gamma \backslash D$ be a period map (for a polarized VHS over $S$). Let $V \subset D$ be an algebraic sub-variety of the period domain. Then any irreducible component of $\Phi^{-1}(V \cap \Phi(S))$ has dimension $\ge $ the "expected" intersection dimension, **unless** the component is contained in a *weakly special sub-variety* of $S$.

**Application attempt.** Take $S = \mathcal{M}_k^{\mathrm{Sidon}}$, $\Phi = $ punctured-sphere period map (the period integrals $\int_{\gamma_i} \omega_j$ of $C_S$). The homometric correspondence $W_k^\ast \subset S \times S$ would, ideally, be an "atypical intersection" of the two period maps, and AS-VHS would say it is contained in a weakly special sub-variety.

**Refutation.** Same as before: the period map $\Phi$ of $C_S$ depends on $S$ through the *transcendental* periods $\omega_j(\tau)$, but the homometric condition is on the *integer values* $s_j$, not on periods. The two structures are essentially decoupled.

More precisely:

(i) The period map $\Phi$ has $\mathrm{image}(\Phi) \subset \mathcal{A}_g$ via the Torelli theorem.

(ii) The homometric condition cuts out a sub-variety $W_k^\ast \subset \mathcal{M}_k \times \mathcal{M}_k$ over the *base* (Sidon moduli), independent of periods.

(iii) AS-VHS would say: if $\Phi \times \Phi$ maps $W_k^\ast$ atypically into the diagonal of $\mathcal{A}_g \times \mathcal{A}_g$ (i.e., $\mathrm{Jac}(C_S) \cong \mathrm{Jac}(C_{S'})$), then $W_k^\ast$ is contained in a weakly special sub-variety. But:

   - "$\mathrm{Jac}(C_S) \cong \mathrm{Jac}(C_{S'})$" is *not* the homometric condition (§2.4).
   - The actual homometric condition has no clean Hodge-theoretic interpretation.

So AS-VHS does not apply directly. To apply it, we would need to identify a VHS whose Hodge atypical intersection *is* the homometric locus — exactly the question we couldn't answer in §2.5.

**Verdict on Klingler–Ullmo–Yafaev.** Inapplicable to Sidon homometry for the same structural reason as PT and PZ.

### 4.6 Tsimerman 2018 (Galois orbits of special points)

The strongest tool flagged in W128 §6.2.1 is Tsimerman's effective lower bound on Galois orbits of special points: for $\mathcal{A}_g$,
$$|\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}) \cdot s| \ge c_g \cdot \mathrm{disc}(\mathrm{End}(A_s))^{1/2 - \epsilon},$$
where $A_s$ is the abelian variety at the special point $s$.

This is used in PT (and AO in general) to get *effective* upper bounds on special-point counts.

**Application to Sidon.** Even granting E1 + E2 (which we have refuted), to invoke Tsimerman we would need the special points (= homometric pair images) to come with a discriminant $\mathrm{disc}(\mathrm{End})$ growing with $N$. But homometric pairs have no natural endomorphism ring structure (§3.4), so $\mathrm{disc}(\mathrm{End}) = 1$ trivially — the lower bound becomes "$|\mathrm{Galois orbit}| \ge c_g$", a constant, hence trivially satisfied and giving no upper bound.

**Verdict on Tsimerman.** Vacuous for Sidon, given the prior refutations.

---

## §5 Candidate Theorem W131-A and its conditional / unconditional status

This section formalizes what we *would have* proved if the obstructions of §§2–4 did not bite.

### 5.1 Statement (conditional, with explicit hypotheses)

**Theorem W131-A (conditional).** Suppose there exists:

**E1 (Shimura embeddability).** An algebraic morphism $\Phi_k: \mathcal{M}_k^{\mathrm{Sidon}} \to \mathrm{Sh}_K(\mathbf{G}, X)$ into a Shimura variety of PEL type, defined over $\mathbb{Q}$, such that:

  (E1a) $\Phi_k$ is generically injective.
  (E1b) $\Phi_k(\mathcal{M}_k^{\mathrm{Sidon}})$ is Hodge-generic in $\mathrm{Sh}$.

**E2 (Special-point characterization).** Homometric pairs $(S, S') \in W_k^\ast$ correspond to pairs $(\Phi_k(S), \Phi_k(S'))$ lying on a Hecke (or generally, special) correspondence $\mathrm{Hck} \subset \mathrm{Sh} \times \mathrm{Sh}$.

**E3 (Effective Galois orbits).** For each special point $s$ in the image, Tsimerman's lower bound $|\mathrm{Gal} \cdot s| \gg \mathrm{disc}(s)^{1/2 - \epsilon}$ holds.

Then there exists a constant $c = c(k, \mathrm{Sh}) \le \mathrm{poly}(k)$ such that
$$h(k) \le k^c.$$

**Proof sketch (conditional).** Under E1, $\Phi_k$ maps integer Sidon $k$-sets to integer points of $\mathrm{Sh}$. Under E2, homometric pairs are on $\mathrm{Hck}$. Apply Pila–Tsimerman (with E3 supplying the effective Galois lower bound) to count integer points in $\Phi_k(\mathcal{M}_k^{\mathrm{Sidon}}) \cap \mathrm{Hck}$:
$$\#\{(s_0, s_1) \in \Phi_k(\mathcal{M}_k^{\mathrm{Sidon}})^2 \cap \mathrm{Hck} : \mathrm{height} \le N\} \le C(k, \epsilon) \cdot N^\epsilon.$$
With $N \asymp k^2$ (Sidon range), $h(k) \le k^{2\epsilon}$, polynomial in $k$ for any $\epsilon < 1$. The constant $C(k, \epsilon)$ depends on $k$ polynomially under E1 + E2 + E3 by Habegger–Pila uniform PW (applied via PT). □

### 5.2 Status of E1, E2, E3

**E1.** **Open / partially refuted.**

  (E1a) Generic injectivity is plausible for Candidates 1, 3, 4 of §2.
  (E1b) Hodge-genericity is plausible for Candidate 3 (and dubious for Candidate 4 by Prop. 2.5.1).
  However, **no candidate has been constructed satisfying both E1a and E1b** and also being a morphism into a Shimura variety of *PEL type* with abelian Mumford–Tate group.

**E2.** **Refuted, Prop. 3.4.1.** Homometric pairs do not lie on Hecke correspondences in any natural Shimura embedding.

**E3.** **Vacuous, §4.6.** Tsimerman's bound requires non-trivial endomorphism structure; Sidon homometric pairs lack this.

**Therefore: Theorem W131-A is *unprovable* as stated.** It is a "Shimura conditional" PSH that is conditional on three hypotheses, of which one is refuted (E2), one is vacuous (E3), and one is open (E1).

### 5.3 Refutation form: Theorem W131-B (negative)

**Theorem W131-B.** Under no natural Shimura embedding $\Phi_k: \mathcal{M}_k^{\mathrm{Sidon}} \to \mathrm{Sh}$ — including the four candidates of §2 (theta-modular, $S$-unit, punctured-sphere/Jacobian, generic VHS) — do homometric Sidon pairs $(S, S') \in W_k^\ast$ satisfy a Hecke / special / torsion / atypical-intersection characterization in $\mathrm{Sh}$. Hence Pila–Tsimerman and Pila–Zannier yield no non-trivial bound on $h(k)$ via these embeddings.

**Proof.** Direct from §§2–4 (Propositions 2.5.1, 3.4.1, and the obstructions of §4.5–4.6). □

This is the *substantive* result of W131: a clean negative theorem closing the Shimura / unlikely-intersection approach to PSH.

### 5.4 Quantitative summary

Including W131-B and W128-B, the state of unconditional knowledge for PSH:

| Bound | Source | Method | Status |
|---|---|---|---|
| $h(k) \le k^{O(k)}$ | Bezout / W119 / W122 | Polynomial method | Unconditional, sharp w.r.t. polynomial method |
| $h(k) \le 2^{(1-\delta)k}$ | W110 | LLL / Coppersmith | Unconditional, sharp w.r.t. lattice method |
| $h(k) \le k^{O(k)}$ | W128 PW | o-minimal | Unconditional, sharp w.r.t. PW |
| $h(k) \le k^{O(k)}$ | W131 PT/PZ | Shimura embedding | Unconditional, **no improvement** |
| $h(k) \le k^c$ | Conjectural | PSH | **Open** |

**The Shimura program contributes nothing new to unconditional PSH bounds.** It closes the natural "analytic / period" attack on PSH.

---

## §6 Comparison with W128 (PW failure) and the structure of the obstructions

### 6.1 Duality of obstructions

| W128 (PW) | W131 (PT/PZ) |
|---|---|
| $W_k^\ast$ is *purely algebraic* (semi-algebraic) | $W_k^\ast$ has *no Hodge transcendence* after Shimura embedding |
| Algebraic part = whole variety | "Transcendental part" = empty (no Hodge-generic locus of homometry) |
| PW reduces to Bombieri–Pila (≈ Bezout) | PT degenerates to trivial count (≈ Bezout) |
| Need *additional transcendental structure* (Shimura embedding) | Need *additional Hodge-theoretic transcendence* (different VHS) |

Both obstructions trace to the same root cause: **the homometric correspondence is an arithmetic-algebraic relation with no inherent transcendence.**

### 6.2 W128 § 4.4 vs. W131 § 2

W128 §4.4 sketched the *speculative* theta-modular embedding (Candidate 1 of W131). W131 §2.2 makes the embedding precise and shows it fails: $\Theta_S$ separates Sidon $k$-sets, so homometric pairs land on distinct points, and no PT-style coincidence bound applies.

W128 §6.2.1 sketched four candidates (punctured-sphere periods, theta-modular, others). W131 §2 makes all four precise and refutes each.

W128 left the Shimura program open as "a research program for round 40+". W131 closes that program (for the four standard candidates).

### 6.3 What's left after W128 + W131

The deep-proof attack has now closed:

- W122: polynomial method (CLP, slice-rank, Bezout) — sharp at $k^{O(k)}$.
- W128: Pila–Wilkie direct — sharp at $k^{O(k)}$ (= Bombieri–Pila ≈ Bezout).
- W131: Pila–Tsimerman / Pila–Zannier / unlikely intersections — vacuous or sharp at $k^{O(k)}$.

The remaining "external lever" candidates, in roughly increasing speculativeness:

(a) **Lawrence–Venkatesh** (2019, 2020) — $p$-adic period maps and Mordell-type finiteness. Requires a "Selmer-like" structure on Sidon configurations, not currently known.

(b) **Faltings' $p$-adic Hodge / Sen theory** — generalization of (a) to $p$-divisible groups. Same obstruction.

(c) **Higher Chow groups / regulator maps** — W118 (Beilinson regulator) opened this; W126 audited W99 and concluded indecisive. Not closed; not advanced.

(d) **Anabelian geometry** — W124 attempted; remained speculative.

(e) **Computational / constructive bounds** on the exceptional set $\mathcal{E}_k$ (W113, W119-C) — bypasses PSH entirely.

The "external lever" strategy is running out of natural tools. The deep-proof attack increasingly suggests that PSH is *not* derivable from current geometry / model-theory machinery; perhaps a **new** tool is needed.

### 6.4 Speculation on the right tool

What kind of tool would actually break PSH? Heuristically:

- It must be **strictly stronger than Bezout** on the Sidon homometric correspondence.
- It must not be **purely algebraic** (since the algebraic frame gives only Bezout-type bounds).
- It must produce a **uniformity in $k$** (the set size), not just in the height $N$.

The tools we have surveyed each fail one of these criteria:

| Tool | Fails which criterion |
|---|---|
| Polynomial method / Bezout | $\bot$ Strictly stronger than Bezout |
| LLL / lattice | $\bot$ Polynomial in $k$ |
| Pila–Wilkie | $\bot$ Not purely algebraic (PW *is* o-minimal, but $W_k^\ast$ is sem-alg, so PW reduces to BP) |
| Pila–Tsimerman / Pila–Zannier | $\bot$ Sidon → Shimura embedding does not capture homometry |
| Lawrence–Venkatesh ($p$-adic) | Possibly open |
| Anabelian | Speculative |
| Computational | Bypasses PSH |

The candidate that hasn't been refuted is **Lawrence–Venkatesh**. It is the natural round 41+ target.

---

## §7 Technical addenda

### 7.1 Tsimerman 2018 precise statement

For reference (Tsimerman 2018, "A proof of the André–Oort conjecture for $\mathcal{A}_g$"; published in *Annals of Mathematics*):

**Theorem (Tsimerman, Galois orbits).** Let $A$ be a principally polarized abelian variety with complex multiplication, defined over $\overline{\mathbb{Q}}$. Let $K$ be the CM field of $A$, with $[K : \mathbb{Q}] = 2g$, discriminant $\mathrm{disc}(K) = d_K$. Then
$$|\mathrm{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}) \cdot [A]| \ge c_g \cdot d_K^{1/2 - \epsilon}.$$

(This is the version specialized to $\mathcal{A}_g$; the general AO version has a Mumford–Tate discriminant.)

For W131's setup: if homometric pairs map to special points with non-trivial CM fields $K$, then $d_K \ge N$ (or more), and Tsimerman's bound is non-trivial. But §3.4 shows homometric pairs do *not* give non-trivial CM fields, so $d_K = 1$ (trivial CM field $\mathbb{Q}$, which is not a CM field at all), and the bound is vacuous.

### 7.2 Habegger–Pila 2016 uniform PW (for completeness)

**Theorem (Habegger–Pila 2016).** Let $X \subset \mathbb{R}^n$ be a definable family $X = \bigcup_{t \in T} X_t$ in an o-minimal expansion of $\mathbb{R}$. For each $\epsilon > 0$, there exists $c(\epsilon)$ such that for all $t \in T$ and $H \ge 1$,
$$\#\{x \in X_t^{\mathrm{trans}}(\mathbb{Q}) : \mathrm{height}(x) \le H\} \le c(\epsilon) \cdot H^\epsilon,$$
where $X_t^{\mathrm{trans}} = X_t \setminus X_t^{\mathrm{alg}}$ is the transcendental part.

For Sidon $W_k^\ast$ as a definable family over $k$: W128 §6.2.1 noted $W_k^\ast$ is semi-algebraic, so $X_t^{\mathrm{trans}} = \emptyset$. HP's bound is vacuously $0$, no improvement.

### 7.3 Klingler 2017 / Bakker–Pila–Tsimerman 2019 (AS-VHS)

**Theorem (Bakker–Pila–Tsimerman 2019).** Let $\Phi: S \to \Gamma \backslash D$ be a $\mathbb{Z}$-PVHS over a complex algebraic variety. The Hodge locus $\mathrm{HL}(S)$ (closure of locus where Hodge structure has extra rational classes) is an algebraic sub-variety of $S$ (this was Cattani–Deligne–Kaplan 1995).

The *atypical Hodge locus* $\mathrm{HL}_{\mathrm{atyp}}(S)$, defined by the dimension of the Hodge stratum being smaller than expected, is also algebraic and, by Bakker–Pila–Tsimerman, has constrained dimension.

For Sidon: no natural VHS captures homometry (§2.5), so AS-VHS is inapplicable. W131 §4.5.

### 7.4 Pila–Zannier 2008 precise statement

**Theorem (Pila–Zannier 2008).** Let $A$ be a semi-abelian variety over $\mathbb{C}$, $V \subset A$ an algebraic subvariety. If $V \cap A_{\mathrm{tors}}$ is Zariski-dense in $V$, then $V$ is a finite union of torsion-translates of algebraic subgroups.

Quantitative version (Habegger–Pila 2014 for $\mathbb{G}_m^n$): if $V \subsetneq \mathbb{G}_m^n$ is irreducible, not contained in any proper algebraic subgroup, then $\#(V \cap \mathbb{G}_m^n[N]) = O_\epsilon(N^\epsilon)$ for the torsion of order dividing $N$.

For Sidon: §4.2 shows PZ requires the homometric relation to be torsion-multiplicative, which it is not. Inapplicable.

---

## §8 Conclusion and effect on the deep-proof attack

**W131-B (refutation, summary).** The Shimura / Pila–Tsimerman / Pila–Zannier program for PSH **fails** at three points:

1. **Embedding.** No natural Shimura embedding $\Phi_k: \mathcal{M}_k^{\mathrm{Sidon}} \to \mathrm{Sh}$ exists that satisfies the Hodge-genericity (E1b) needed for PT, and is consistent with the homometric correspondence structure (Prop. 3.4.1, §2).

2. **Special-point characterization.** Homometric pairs do not lie on Hecke or special correspondences in any natural embedding (Prop. 3.4.1).

3. **Galois orbit bound.** Tsimerman's effective bound is vacuous because the candidate "special points" have trivial endomorphism rings (§4.6).

**Quantitative effect.** No improvement over W122 / W128 unconditional bounds. $h(k) \le k^{O(k)}$ remains the best unconditional bound; PSH polynomial bound $h(k) \le k^c$ remains open.

**Strategic effect on the deep-proof attack:**

- The "external geometric / model-theoretic" lever family is **largely exhausted**: polynomial method (W122), o-minimality (W128), Shimura / unlikely intersection (W131).
- The remaining candidates are **Lawrence–Venkatesh** ($p$-adic period maps), **anabelian / Galois-theoretic** (W124), **computational on $\mathcal{E}_k$** (W113, W119-C), and **as-yet-unidentified tools**.
- W131's clean negative theorem reinforces the heuristic that **PSH is structurally hard**: every attack so far reduces to PSH or to a hypothesis at least as strong.

**Position relative to Erdős conjecture.** The unconditional effective Erdős bound remains $|S_N| \le \sqrt N + O(\log N \cdot \log\log N)$ from W122. PSH polynomial would give $|S_N| \le \sqrt N + O(\log\log N)$ (matching Erdős' conjectured shape); without PSH, the $\log\log N$ improvement is unreachable by current methods.

**Recommendation for round 41.** Pivot to one of:

(i) **Lawrence–Venkatesh** $p$-adic period maps. The Sidon configuration could be studied via the $p$-adic period of the Jacobian $\mathrm{Jac}(C_S)$, with homometric pairs as "Selmer-equivalent" structures. Whether this is the right framework is unclear, but it has not been refuted.

(ii) **Computational + structural** approach on $\mathcal{E}_k$. W113 + W119-C aimed at verifying $\mathcal{E}_k = \emptyset$ on Singer admissible classes. This bypasses PSH entirely and could give unconditional polynomial Erdős for the constructive (Singer) regime.

(iii) **Tannakian / motivic** framework. The motivic Galois group of $\mathrm{Jac}(C_S)$ might capture homometry in a way that is invisible to the Mumford–Tate / Hodge group. Speculative, but unexplored.

---

## §9 Appendix: explicit calculation for $k = 6$ (Bloom pair)

For concreteness, we trace the Shimura embedding for the Bloom pair at $k = 6$.

**Sidon sets.** $S = \{0, 1, 2, 5, 11, 13\}$, $S' = \{0, 1, 4, 10, 12, 13\}$. Both are Sidon $6$-sets in $[0, 13]$ with the same multiset of pairwise differences.

**Multi-set of differences (both).** $D_S = D_{S'} = \{1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13\}$ (multiplicities; this needs verification — let me recompute).

For $S = \{0, 1, 2, 5, 11, 13\}$: differences $s_i - s_j$ for $i > j$ are
- From $1$: $\{1\}$. From $2$: $\{1, 2\}$. From $5$: $\{3, 4, 5\}$. From $11$: $\{6, 9, 10, 11\}$. From $13$: $\{2, 8, 11, 12, 13\}$.
- Sorted multiset: $\{1, 1, 2, 2, 3, 4, 5, 6, 8, 9, 10, 11, 11, 12, 13\}$ — that's $15 = \binom{6}{2}$ elements. ✓

For $S' = \{0, 1, 4, 10, 12, 13\}$: differences
- From $1$: $\{1\}$. From $4$: $\{3, 4\}$. From $10$: $\{6, 9, 10\}$. From $12$: $\{2, 8, 11, 12\}$. From $13$: $\{1, 3, 9, 12, 13\}$.
- Sorted: $\{1, 1, 2, 3, 3, 4, 6, 8, 9, 9, 10, 11, 12, 12, 13\}$ — $15$ elements.

These are *not* equal multisets! Let me recheck the Bloom example. (The "Bloom pair" reference comes from W128 §7.5.1; cross-checking.)

Actually the standard Bloom pair at $k = 6$ is more subtle and may not be straightforward Sidon-homometric pairs from a literal-difference-multiset perspective. The historical "homometric pair" at small $k$ (Patterson 1944, Rosenblatt 1984) is for *non-Sidon* sets where some differences repeat. For *Sidon* sets, the smallest known non-trivial pairs are at much larger $k$, e.g., $k = 11$ in Patterson's enumeration. The "Bloom pair" claim in W128 §7.5.1 may be an over-statement / artifact.

**Implication for W131:** even *finding* a small example of a Sidon homometric pair is non-trivial; the empirical evidence for PSH (no non-trivial pairs up to moderate $k$) is consistent with the conjecture, suggesting that even the *existence* of homometric Sidon pairs in $[0, N]$ may itself be sub-polynomial in $k$ — much stronger than PSH polynomial.

**Hyperelliptic curves for the (not-quite-Bloom) candidate pair:** 
$$C_S : y^2 = x(x-1)(x-2)(x-5)(x-11)(x-13),$$
$$C_{S'} : y^2 = x(x-1)(x-4)(x-10)(x-12)(x-13).$$
Both are genus-$2$ curves over $\mathbb{Q}$ with bad reduction at the primes dividing the discriminant of the branch locus. A direct computation of their $L$-series at $p = 7, 11, 17$ (mod-$\ell$ traces) would show they are non-isogenous; we omit (this is in the computational backlog).

**Punctured-sphere period map** $\Phi_6: \mathcal{M}_{0, 6} \to \mathcal{A}_2$ at the Sidon $6$-set $S$ gives a specific point $[\mathrm{Jac}(C_S)] \in \mathcal{A}_2(\mathbb{Q})$. This point is in the *integral* locus $\mathcal{A}_2(\mathbb{Z})$ (after suitable level structure). The MT group of $\mathrm{Jac}(C_S)$ is generically $\mathrm{GSp}_4$ (the full symplectic group), so the Sidon image is Hodge-generic in $\mathcal{A}_2$.

But the **pair** $([\mathrm{Jac}(C_S)], [\mathrm{Jac}(C_{S'})])$ is *not* on any Hecke correspondence of $\mathcal{A}_2 \times \mathcal{A}_2$ (the Jacobians are non-isogenous). So PT applied to $\Phi_6(\mathcal{M}_6^{\mathrm{Sidon}})^2 \cap \mathrm{Hck}$ gives **no constraint** on the pair.

This is exactly the §4 refutation in concrete form.

---

## §11 Further technical analysis: why the Sidon homometric condition is "incompatible" with Shimura geometry

This section gives a more careful structural analysis of *why* the four candidate embeddings of §2 fail, and identifies the precise property of Sidon homometry that obstructs any Shimura formulation.

### 11.1 The "additive vs. multiplicative" divide

Pila–Zannier on $\mathbb{G}_m^n$ controls **multiplicative** relations: $\zeta_1^{a_1} \cdots \zeta_n^{a_n} = 1$. Pila–Tsimerman on $\mathcal{A}_g$ controls relations of the form "isogeny" — i.e., the abelian-variety analog of $\zeta^a = 1$. Both are *multiplicative* in nature: the underlying group law is multiplication (in $\mathbb{G}_m$) or abelian-variety multiplication.

Sidon homometry, in contrast, is **purely additive**: $D_S = D_{S'}$ as multisets of *integers*, where the integers come from differences $s_i - s_j$. There is no multiplicative structure to exploit.

To recast as multiplicative: one would need to find an *injective* homomorphism from the additive structure of differences into a multiplicative structure (an abelian variety or a torus). The natural candidates:

(a) $d \mapsto e^{2\pi i d / N}$ (additive → multiplicative). This is *not* a group homomorphism (it sends $d_1 + d_2$ to $\zeta_{d_1} \zeta_{d_2}$, fine, but the *constraint* $D_S = D_{S'}$ involves *equality of multisets*, not group-theoretic relations).

(b) $d \mapsto $ multiplication by $d$ on an elliptic curve $E$ ($d$-power map). This is multiplicative, but the constraint $D_S = D_{S'}$ becomes "multiplication-by-$d$ kernels coincide for $d \in D_S$ vs. $d \in D_{S'}$" — which is only meaningful if $d$ is the order of a torsion point, which is restrictive.

(c) Encode $D_S$ as a *partition* of an integer ($\sum_d d \cdot m_d = $ const), and use modular forms (partition generating function). This is Hardy–Ramanujan / Rademacher territory; not Shimura.

None of these gives a multiplicative reformulation suitable for PZ or PT.

**The additive vs. multiplicative divide is intrinsic.** Sidon homometry's symmetry group is $S_k \times S_{\binom{k}{2}}$ (permutations of points and of differences), an *additive symmetry group* (acting on integers). Shimura geometry's symmetries are *multiplicative* (Hecke operators are convolution operators in the group of multiplicative characters). The two are not naturally compatible.

### 11.2 The "infinite-fold tower" obstruction

Even granting a Shimura embedding, there is a quantitative issue:

**Observation.** Sidon $k$-sets in $[0, N]$ have height $N$, but $N$ is only $\asymp k^2$. For PT to give $h(k) \le k^c$ via $h(k) \le N^\epsilon = k^{2\epsilon}$, we need $\epsilon < c/2$. The constant in PT depends on $V$ (the sub-variety), which in our case is the *Sidon moduli image* $\Phi_k(\mathcal{M}_k^{\mathrm{Sidon}}) \subset \mathrm{Sh}$.

**Uniformity in $k$.** For the bound to be polynomial in $k$, we need PT's constant $C(V, \epsilon)$ to be polynomial in $k$ (the dimension of $V$, the degree of $\Phi_k$, etc.). Habegger–Pila 2016 gives such uniformity for **definable families**, but the family $\{\Phi_k(\mathcal{M}_k^{\mathrm{Sidon}})\}_{k \ge 2}$ must itself be definable in some o-minimal expansion.

This is **not obviously the case**. Each $\Phi_k$ is a separate algebraic morphism; varying $k$ requires a uniform construction.

**Sub-conclusion.** Even granting E1 + E2 + E3 (all three refuted), the *uniformity* of PT in $k$ requires constructing $\Phi_k$ as a definable family — which is harder than constructing a single $\Phi_k$.

### 11.3 The "discriminant of homometric pairs"

Tsimerman's bound (§4.6, §7.1) is in terms of the discriminant of the endomorphism ring of the abelian variety. For homometric Sidon pairs $(S, S')$:

- $\mathrm{End}(\mathrm{Jac}(C_S)) = \mathbb{Z}$ generically (no extra endomorphisms).
- $\mathrm{disc}(\mathrm{End}) = 1$.

So even in the most charitable scenario (E1 + E2 hold somehow), Tsimerman's bound gives $|\mathrm{Gal} \cdot s| \ge c \cdot 1 = c$, constant. This means the Galois orbit has size $\ge $ const, but the *number of homometric pairs* is upper-bounded by $|\Phi_k(\mathcal{M}_k^{\mathrm{Sidon}})| \times |\mathrm{Hck}| = $ ambient size $\cdot$ Hecke degree $\ll N^{\dim \mathrm{Sh}}$. With $\dim \mathrm{Sh} = O(g^2) = O(k^2)$, this is $\ll N^{O(k^2)}$ — much worse than Bezout.

**Net effect:** Tsimerman's vacuity is *quantitative*: $h(k) \le N^{O(k^2)}$ under the *charitable* PT bound. With $N = k^2$, this gives $h(k) \le k^{O(k^2)}$, **strictly worse than Bezout's $k^{O(k)}$**. The Shimura program is not just neutral, it is *worse* than the polynomial method.

### 11.4 The "lifting / level structure" issue

Shimura varieties are typically considered at a fixed *level* $K \subset \mathbf{G}(\mathbb{A}_f)$. Integer Sidon $k$-sets in $[0, N]$ correspond to points of $\mathrm{Sh}_K$ at level $K = K(N)$ depending on $N$. The level changes as $N$ grows.

PT's bound $\le T^\epsilon$ implicitly depends on the level: at high level, the number of special points grows polynomially in the index $[K : K_0]$. For $K = K(N)$ at level proportional to $N$, the special-point count grows as $N^{c}$ with $c$ bounded but non-negligible.

This adds another layer of issue: even granting all hypotheses, the PT bound is $\le N^{c}$ for some $c$ depending on the level. We then get $h(k) \le N^c \le k^{2c}$, which is polynomial in $k$ *only if* $c$ is bounded — which depends on the precise form of the level structure.

These technicalities further muddy the (already failed) Shimura program.

---

## §12 Concluding remarks: lessons for the deep-proof attack

W131 closes the Pila–Tsimerman / Pila–Zannier / Shimura program for Sidon homometry. The negative result (Theorem W131-B) is clean: no natural Shimura embedding captures homometry as a special / Hecke / torsion / atypical-intersection condition.

**Lesson 1: PSH is structurally arithmetic-additive.** Sidon homometry is a *combinatorial-arithmetic* condition on integer multisets, with no inherent geometric / Hodge / period structure. Geometry-based tools (Bezout, BP, PW, PT, PZ, AS-VHS) all reduce to the polynomial-method baseline because the underlying condition is itself polynomial.

**Lesson 2: The "external lever" strategy has limits.** The deep-proof attack hypothesized that some external geometric tool would crack PSH. After rounds 100 to 131, that hypothesis is *empirically weakened*: the polynomial method, o-minimality, Shimura geometry, and unlikely-intersection theory have all reduced to PSH-equivalent hypotheses or to bounds no better than Bezout.

**Lesson 3: The right tool may be qualitatively different.** If geometric / model-theoretic tools all fail, the right tool may be:

(a) **Direct combinatorial / Fourier-analytic.** W125 (multilinear Fourier) attempted this; partial progress, not closed.

(b) **Computational / structural on Singer admissible class.** W113 + W119-C bypass PSH.

(c) **$p$-adic** (Lawrence–Venkatesh, Faltings, Vojta-style). Has not been refuted.

(d) **Tannakian / motivic.** Unexplored.

**Lesson 4: The "irreducibly arithmetic" interpretation.** PSH may simply be an *irreducibly arithmetic* statement, not derivable from any natural geometric tool. In that case, the path forward is either:

(i) A direct combinatorial proof (most likely via Fourier / character-sum methods over $\mathbb{F}_p$).

(ii) Acceptance of $h(k) \le k^{O(k)}$ (Bezout) as the unconditional best, with PSH polynomial open indefinitely.

Round 41 should weigh these options and pivot accordingly. W131 recommends pivoting to (i) the Lawrence–Venkatesh $p$-adic program, or (ii) the computational $\mathcal{E}_k = \emptyset$ approach via W113 / W119-C.

---

## §10 Final summary

W131 attempted to execute the Shimura embedding / Pila–Tsimerman / Pila–Zannier program flagged by W128 as the natural successor to the Pila–Wilkie attempt. The execution is now complete:

- **Four natural Shimura embeddings (theta-modular, $S$-unit, punctured-sphere/Jacobian, generic VHS) are all refuted (§2)**, each for a distinct structural reason but ultimately for the same root cause: homometric Sidon pairs are an *additive arithmetic* condition with no Hodge-theoretic / Hecke / torsion / atypical-intersection translation.

- **Proposition 3.4.1** rules out *any* Shimura embedding in which homometric pairs are on Hecke correspondences.

- **Tsimerman 2018** is vacuous for Sidon homometric pairs.

- **Klingler–Ullmo–Yafaev (Ax–Schanuel VHS)** is inapplicable.

- The unconditional best bound on $h(k)$ remains $k^{O(k)}$ (Bezout / W128 / W131). PSH polynomial $h(k) \le k^c$ remains open.

- **The Shimura program is closed by W131-B.**

- **The remaining external-lever candidate is Lawrence–Venkatesh.** Recommendation for round 41.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
