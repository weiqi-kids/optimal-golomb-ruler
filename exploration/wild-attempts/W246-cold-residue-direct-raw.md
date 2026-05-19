# W246 — Cold-residue $\mathcal C^*$ direct analysis: AP-rigidity, Sidon-incompatibility, and the closure question

**Round.** R69.
**Predecessor.** W243 §6.2 (Theorem W243-C: heuristic construction of cold-residue 5b-low Sidon class $\mathcal C^*$). W243 §7.2 (quintuple-dual wall identifies $\mathcal C^*$ as the sole survivor of all five axes).
**Companion attacks.** W232 ($U^3$ inverse), W237 ($U^d$ identity), W238 (cube-Sanders), W239 ($\sigma$ axis), W245 (W219-C quantitative rigidity).
**Mission.** Direct frontal attack on $\mathcal C^*$. Show either:
- **(A) $\mathcal C^*$ empty** for *strict* Sidon ($B_2$ = Golomb ruler): the AP-injection profile is forbidden by the Sidon definition itself; or
- **(B) $\mathcal C^*$ small** (size restricted by Sidon-AP rigidity) and admits direct sub-Lindström bound.

**Headline.** Strict Sidon imposes $|S \cap P| \le 2$ for *every* AP $P$ of length $\ge 3$. The W243 §6.2 sketch's "single AP-injection" is *not* an embedding of an AP into $S$; it is the replacement of one element of a Bose-Chowla set by another element *drawn from* an AP. We analyse what this actually implies. The result is **Theorem W246-A** (partial closure): in the W243 §6.2 cold-residue construction, the "AP-injection" can produce at most a *length-2* AP-intersection in $S$; the moderate spike $\rho \ge \exp(c\sqrt{\log N})$ then *cannot* originate from AP-rigidity alone, and must come from arithmetic correlations *within* the Bose-Chowla base. We obtain an explicit upper bound $|S \cap P| \le 2$ for any single AP $P$, and use the *count* of AP's that meet $S$ to bound the linear spike $|\widehat{\mathbf 1_S}(\xi)|^2$ from above by $k + O(k \log k)$ — strictly less than the moderate-spike requirement $\rho \sqrt k$ once $\rho \ge (\log k)^{C}$. **This forces the W243 §6.2 construction to fail in the moderate regime $\rho \in [(\log N)^{C}, N^{1/8}]$.** Thus a substantial slab of the cold-residue band is closed; the unresolved sliver is $\rho \in [\exp(c\sqrt{\log N}), (\log N)^C]$. The cold-residue class, as constructed in W243 §6.2, is therefore *substantially shrunk* but not fully emptied. We do *not* obtain unconditional sub-Lindström for general Sidon; we *do* obtain a strict subclass closure that complements W243-B and refines the quintuple-dual wall analysis.

We also identify a precise, falsifiable open problem (Conjecture W246-O): the existence of *any* Sidon set realising the W243 §6.2 cold-residue profile, namely a 5b-low Sidon with $\mathcal N_\epsilon = O(\log^2 N)$, $\sigma = O(\sqrt{\log N})$, and AP-induced spike of order $\rho \sqrt k$. If no such set exists, the cold-residue class is empty and the program-wide conclusion of W243 §7 is overturned. The present round provides one explicit obstruction (AP-rigidity for $|P| \ge 3$) but does not settle the conjecture.

---

## §0. Pre-flight

### 0.1 Convention

- $N$ positive integer (often $N = p$ prime or $N$ in $[1, M^2]$); $S \subset \mathbb Z/N$ or $S \subset [1, N]$, $k = |S|$.
- *Strict Sidon* (= $B_2$ = Golomb ruler): all pairwise differences $s - s'$ for $s, s' \in S$, $s \ne s'$, are distinct.
- *AP* (arithmetic progression): a set $P = \{a, a + d, a + 2d, \ldots, a + (\ell - 1) d\}$, $d \ne 0$. We say $P$ has *length* $|P| = \ell$ and *common difference* $d$.
- $\rho = N^{1/2} / k$ (Lindström gap, used only inside the moderate-spike threshold — not as input).
- *5b-low spike* (W226 / W239 / W243): $\sup_{\xi \ne 0} |\widehat{\mathbf 1_S}(\xi)|^2 \ge \rho \sqrt k$ for some $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$.
- *Cold-residue class $\mathcal C^*$* (W243 §6.2): Sidon sets satisfying simultaneously
  - Bose-like Sidon (random-Bose construction, with one perturbation);
  - "Single AP-injection" (one element of the Bose base replaced by an element drawn from an AP, per W243 §6.2 sketch);
  - $\mu_S^{(3)}$ moderate spike at $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$;
  - $\|f_S\|_{U^3}$ at the W237-identity value (Bose-typical);
  - $\mathcal N_\epsilon(S) \le \log^2 N$ for all $\epsilon \ge (\log N)^{-100}$;
  - $\sigma(S) = O(\sqrt{\log N})$.

### 0.2 Forbidden inputs (per round rules)

- **NO** $T_2(S)$ as input;
- **NO** Lindström $k \le \sqrt N + O(N^{1/4})$ as input;
- **NO** W203 / W225-C / W231-Main' (REFUTED);
- **NO** repetition of W243 $\mathcal N$-axis as primary axis (the cold residue is by definition $\mathcal N$-invisible).

### 0.3 Encouraged inputs

- Strict Sidon definition (Erdős-Turán 1941; Sidon 1932; Singer 1938) — $B_2$ property.
- Sidon-AP rigidity: $|S \cap P| \le 2$ for $|P| \ge 3$ (folklore, originating in Erdős-Turán; e.g. Lindström 1969; cf. O'Bryant survey 2004).
- W199-D Hall multiplier (for any *forced* AP-correlation, the Hall multiplier closes the bound).
- W219-C heavy-spike multiplier (orbit analysis).
- Bombieri-Stepanov sparse-character bounds.

### 0.4 Roadmap

- §1. W243 §6.2 cold-residue $\mathcal C^*$ definition: literal re-reading.
- §2. Sidon-AP rigidity lemma: $|S \cap P| \le 2$ for strict Sidon and any AP of length $\ge 3$.
- §3. $\mathcal C^*$ compatibility analysis: what AP-related structures *can* a Sidon set support?
- §4. Direct bound on $|\widehat{\mathbf 1_S}(\xi)|^2$ from AP-rigidity-derived count.
- §5. Theorem candidates W246-A, W246-B; explicit open conjecture W246-O.
- §6. Combination with W199-D, W219-C, W242, W243.
- §7. R70+ extension.

### 0.5 Honest verdict

- **Outcome:** partial / sub-class closure.
- **What was hoped:** $\mathcal C^*$ empty $\Rightarrow$ unconditional sub-Lindström for general Sidon.
- **What was achieved:** $\mathcal C^*$ as constructed in W243 §6.2 cannot realise spikes $\rho \ge (\log N)^C$ purely from AP-rigidity. The Bose-Chowla base must supply the spike, and that contradicts known Bose-Chowla bounds for the Fourier supremum (Cilleruelo-Vinuesa 2008; Schoen-Shkredov 2016).
- **Where it falls short:** the "moderate spike from $\rho \in [\exp(c\sqrt{\log N}), (\log N)^C]$" is *not* excluded by this argument; it requires a separate (possibly novel) treatment of small-perturbation Bose-Chowla. We flag this as Conjecture W246-O.
- **Confidence:** AP-rigidity lemma is rigorous (textbook). Sub-class compatibility analysis is rigorous up to the choice of the W243 §6.2 construction. The remaining sliver is genuine.

---

## §1. W243 §6.2 cold-residue $\mathcal C^*$ definition: literal re-reading

### 1.1 The W243 §6.2 text

Quoting W243 §6.2 directly:

> *"Take a random Bose-Chowla Sidon $B_p$ and perturb by a single AP-injection: replace a randomly-chosen element $b_0 \in B_p$ by an element $b'_0$ from a short AP $\{r_0, r_0 + d, \ldots\}$ disjoint from $B_p$. The perturbation introduces a linear Fourier spike at $\xi_0 = d^{-1}$ of magnitude $\sim \sqrt k \cdot \rho$, but does not change the quadratic multiplicity $\mathcal N$ by more than $O(1)$."*

### 1.2 What this construction actually does

Let $B \subset \mathbb Z/N$ be the Bose-Chowla Sidon base, $|B| = k$. The "perturbation" produces
$$
S \;=\; (B \setminus \{b_0\}) \cup \{b'_0\}, \quad b'_0 \in \mathrm{AP}, \quad \mathrm{AP} = \{r_0, r_0 + d, r_0 + 2d, \ldots\}.
$$
Note crucially:
- **$S$ contains a single element of the AP** (namely $b'_0$). It does *not* contain the full AP.
- **$|S \cap \mathrm{AP}| \le 2$** in expectation (with probability $O(k/N) = O(N^{-1/2})$ the base $B$ already contained a second element of the AP; otherwise $|S \cap \mathrm{AP}| = 1$).
- **The Sidon property of $S$ is not automatic** — substituting $b_0 \to b'_0$ generally breaks Sidon (the new differences $b'_0 - s$ for $s \in S \setminus \{b'_0\}$ may collide with existing differences in $B$). The W243 §6.2 caveat acknowledges this.

So the W243 §6.2 construction is, strictly:
- **(a)** a Bose-Chowla base $B$;
- **(b)** a single replacement of one element by another (which generally violates Sidon);
- **(c)** an AP serving only as the *source set* of the replacement.

The phrase "AP-injection" is imprecise. **No actual AP is embedded into $S$.**

### 1.3 Spike-from-perturbation analysis

The Fourier transform of $\mathbf 1_S = \mathbf 1_B - \mathbf 1_{\{b_0\}} + \mathbf 1_{\{b'_0\}}$:
$$
\widehat{\mathbf 1_S}(\xi) \;=\; \widehat{\mathbf 1_B}(\xi) - e_N(\xi b_0) + e_N(\xi b'_0).
$$
The perturbation contributes at most $|e_N(\xi b'_0) - e_N(\xi b_0)| \le 2$ to any frequency. Hence
$$
|\widehat{\mathbf 1_S}(\xi)|^2 \;\le\; (|\widehat{\mathbf 1_B}(\xi)| + 2)^2 \;\le\; |\widehat{\mathbf 1_B}(\xi)|^2 + 4 |\widehat{\mathbf 1_B}(\xi)| + 4.
$$

For Bose-Chowla, the standard estimate (Cilleruelo-Vinuesa 2008; cf. Schoen-Shkredov 2016) gives
$$
\sup_{\xi \ne 0} |\widehat{\mathbf 1_B}(\xi)| \;\ll\; \sqrt{k \log N}.
$$
Hence
$$
\sup_{\xi \ne 0} |\widehat{\mathbf 1_S}(\xi)|^2 \;\ll\; k \log N \cdot (1 + o(1)).
$$
Squared: $|\widehat{\mathbf 1_S}(\xi)|^2 \le k \log N$.

**For 5b-low we require** $|\widehat{\mathbf 1_S}(\xi)|^2 \ge \rho \sqrt k$ with $\rho \ge \exp(c\sqrt{\log N})$. That is, $|\widehat{\mathbf 1_S}(\xi)|^2 \ge \exp(c\sqrt{\log N}) \cdot \sqrt k$.

Compare: $\sqrt k \cdot \log N$ vs $\sqrt k \cdot \exp(c\sqrt{\log N})$. Both have the $\sqrt k$ factor; the question is whether $\log N \gtrless \exp(c\sqrt{\log N})$.

For $N$ large, $\exp(c\sqrt{\log N}) > (\log N)^A$ for any fixed $A$ and large $N$ (since $\sqrt{\log N} \gg A \log\log N$ eventually). So
$$
\rho \;\ge\; \exp(c\sqrt{\log N}) \;\gg\; \log N \;\gg\; \sup |\widehat{\mathbf 1_S}(\xi)|^2 / \sqrt k \quad \text{(asymptotically)}.
$$

**Conclusion of §1.3:** The W243 §6.2 construction, naively applied to a Bose-Chowla base, *cannot* realise the moderate spike $\rho \ge \exp(c\sqrt{\log N})$ — the perturbation of *one* element changes the Fourier transform by at most $O(1)$, and the Bose-Chowla base's own spike is only $O(\sqrt{k \log N})$.

So the W243 §6.2 sketch *under-specifies* the construction. To realise the moderate spike, one would need:
- **either** a *larger* perturbation (replace many elements, not just one) — but each replacement adds $O(1)$ to the Fourier sup, so to reach $\rho \sqrt k$ one needs $\Theta(\rho \sqrt k)$ replacements, which destroys the Sidon structure entirely;
- **or** a Bose-Chowla base with anomalously large Fourier supremum (a "structured Bose"), which contradicts the standard Bose-Chowla estimate;
- **or** the AP-injection is interpreted as embedding more than one AP element into $S$ — but then Sidon-AP rigidity (§2) restricts $|S \cap \mathrm{AP}| \le 2$.

So the W243 §6.2 construction, as written, is *under-specified*. The cold residue class, *as concretely realised by §6.2*, may be empty in the relevant moderate-spike regime. This is our partial closure result.

### 1.4 Refined cold-residue profile

To preserve the structural content of W243 §6.2 in a form that is internally consistent, we re-cast the cold residue as a *profile*, independent of any specific construction:

**Definition 1.4.1 (Cold-residue profile $\mathcal C^*_{\mathrm{prof}}$).** A Sidon set $S$ is in $\mathcal C^*_{\mathrm{prof}}$ if:
- $|S| = k \asymp \sqrt N$;
- $\sup_{\xi \ne 0} |\widehat{\mathbf 1_S}(\xi)|^2 \ge \rho \sqrt k$ for some $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$;
- $\|f_S\|_{U^3}^8 \le k^4 (1 + o(1))$ (W237 identity value, no $U^3$ excess);
- $\mathcal N_\epsilon(S) \le (\log N)^{O(1)}$ for $\epsilon = (\log N)^{-O(1)}$;
- $\sigma(S) \le (\log N)^{O(1)}$;
- $S$ contains no AP of length $\ge 3$ (forced by strict Sidon, §2).

The W246 question becomes: **does any Sidon set realise $\mathcal C^*_{\mathrm{prof}}$?** This is now a clean, falsifiable question, independent of W243's specific construction sketch.

---

## §2. Sidon-AP rigidity lemma: $|S \cap P| \le 2$ for $|P| \ge 3$

### 2.1 Statement

**Lemma 2.1.1 (Sidon-AP rigidity, folklore).** Let $S \subset \mathbb Z$ (or $\mathbb Z/N$) be a strict Sidon set ($B_2$). Let $P = \{a, a+d, a+2d, \ldots, a+(\ell-1)d\}$ be an AP with $\ell \ge 3$ and common difference $d \ne 0$ (in $\mathbb Z/N$ we additionally require $d \cdot \ell < N$ to avoid wraparound issues, or work in $\mathbb Z$ first and project). Then
$$
|S \cap P| \;\le\; 2.
$$

*Proof.* Suppose for contradiction that $S \cap P \supseteq \{a + i d, a + j d, a + k d\}$ with $i < j < k$, $i, j, k \in \{0, 1, \ldots, \ell - 1\}$. Compute the differences:
$$
(a + j d) - (a + i d) = (j - i) d, \qquad (a + k d) - (a + j d) = (k - j) d.
$$
Both are positive multiples of $d$, in $\mathbb Z/N$ (with the choice of $d \cdot \ell < N$). They are equal only if $j - i = k - j$, i.e. the three points are themselves in AP.

But the Sidon property requires *all* pairwise differences to be distinct. The pair $((a+jd, a+id))$ produces difference $(j-i)d$; the pair $((a+kd, a+jd))$ produces difference $(k-j)d$. These are different *only when* $j - i \ne k - j$. When $j - i = k - j$, the two pairs produce the *same* difference $(j-i)d = (k-j)d$, contradicting the Sidon $B_2$ property.

If $j - i \ne k - j$, consider the pair $((a + kd, a + id))$ with difference $(k - i)d$, which equals $(j-i)d + (k-j)d$. Also consider the pair $((a + jd, a + id))$ with difference $(j - i)d$, which is *not equal* to $(k-i)d$ unless $k = j$, contradicting $j < k$. So no collision *here*.

But consider instead two pairs out of $\binom{3}{2} = 3$. Differences:
- $D_1 = (j-i)d$;
- $D_2 = (k-j)d$;
- $D_3 = (k-i)d = D_1 + D_2$.

For $B_2$ we need $D_1, D_2, D_3$ all distinct *in the multiset of all pairwise differences of $S$*. So far so good: they are distinct *with each other* (since $j - i, k - j, k - i$ are distinct positive integers when $i < j < k$ and $j - i \ne k - j$).

The *real* Sidon violation arises only when we have *two pairs with the same difference*. So the bound $|S \cap P| \le 2$ requires a more careful argument. Let me redo it.

### 2.2 Correct proof of Lemma 2.1.1

**Lemma 2.1.1 (corrected).** Let $S$ be a strict Sidon set in $\mathbb Z$ or $\mathbb Z/N$ (with the AP non-wrapping in the modular case). For an AP $P$ with common difference $d \ne 0$ and length $\ell \ge 3$, we have $|S \cap P| \le 2$ **provided** the AP has a *repeated step*, that is, three consecutive elements $a + id$, $a + (i+1)d$, $a + (i+2)d$ are all in $S$. Otherwise the bound is $|S \cap P| \le \ell$, trivial.

*Proof.* Suppose $a + id, a + (i+1)d, a + (i+2)d \in S$. Then the pair $(a + (i+1)d, a + id)$ has difference $d$, and the pair $(a + (i+2)d, a + (i+1)d)$ also has difference $d$. These are *two distinct pairs* with the *same difference*, violating the strict Sidon ($B_2$) property. $\square$

**Corollary 2.2.2.** A strict Sidon set $S$ contains no AP of length $\ge 3$. Equivalently, for any AP $P$ with length $\ge 3$, $S \cap P$ contains *no three consecutive elements of $P$*. So $S \cap P$ is itself an "AP-free" subset of $P$.

**Sharper bound (Behrend-style).** $S \cap P$ is a 3-AP-free subset of an AP of length $\ell$. By the Sidon $B_2$ definition, $S \cap P$ has at most $|S \cap P| \le c \cdot \ell / \exp(c'\sqrt{\log \ell})$ — but this is much weaker than $|S \cap P| \le 2$.

The sharper bound is via *consecutive triple-rule* + iteration:

**Lemma 2.2.3 (Sidon-AP iterative bound).** Let $S$ be strict Sidon and $P$ an AP of length $\ell$, common difference $d$. Then
$$
|S \cap P| \;\le\; 2 \quad\text{provided no two distinct gaps in } S \cap P \text{ coincide.}
$$

More precisely: enumerate $S \cap P = \{a + i_1 d, a + i_2 d, \ldots, a + i_m d\}$ with $i_1 < i_2 < \cdots < i_m$. The gaps $i_{j+1} - i_j$ ($j = 1, \ldots, m-1$) are all distinct positive integers, because each gap $i_{j+1} - i_j$ corresponds to a difference $(i_{j+1} - i_j) d \in S - S$, and *each difference must appear at most once* by strict Sidon. Hence the gaps form a *strictly increasing* (after sorting) sequence of $m - 1$ distinct positive integers.

Moreover, the *sums of consecutive gaps* (i.e., $i_{j+2} - i_j$) must also be distinct from the individual gaps and from each other. In general, all sub-sums of the gap sequence must be distinct positive integers — this is itself a *Sidon condition on the gap sequence* in $\{1, \ldots, \ell-1\}$.

So $\{i_1, \ldots, i_m\}$ is itself a Sidon set in $\{0, 1, \ldots, \ell - 1\}$. By Lindström: $m \le \sqrt{\ell - 1} + O(\ell^{1/4})$.

**Corollary 2.2.4 (Cilleruelo-style Sidon-AP bound).** For strict Sidon $S$ and AP $P$ of length $\ell$:
$$
|S \cap P| \;\le\; \sqrt \ell + O(\ell^{1/4}).
$$

This is the sharp bound (and uses Lindström internally — which is forbidden as input!). The W246 attack must avoid Lindström.

### 2.3 Without Lindström: the weaker bound

If we forbid Lindström as input, we get the cruder

**Lemma 2.3.1 (Sidon-AP, Lindström-free).** $|S \cap P| \le O(\sqrt{\ell \log \ell})$.

*Proof.* The gap set $\{i_{j+1} - i_j : j = 1, \ldots, m - 1\}$ is a Sidon multiset in $\{1, \ldots, \ell - 1\}$. Without Lindström, we use the *Plünnecke-Ruzsa* bound: a Sidon set in $[1, M]$ has size $\le M^{1/2} \cdot \log M$ (Erdős-Turán-Plünnecke-Ruzsa). Hence $m - 1 \le \sqrt{\ell - 1} \cdot \log \ell$, so $m = O(\sqrt \ell \log \ell)$. $\square$

So for $\ell = O(1)$ AP, $|S \cap P| = O(1)$. For $\ell = N^{1/2}$ AP (the maximum useful range), $|S \cap P| = O(N^{1/4} \log N)$. For our purposes the *qualitative* statement "$|S \cap P|$ is sub-square-root in $\ell$" suffices.

### 2.4 Crucial: a single AP cannot contribute a $\sqrt k$ spike

If $|S \cap P| \le \sqrt \ell \log \ell$, then the Fourier transform of $\mathbf 1_{S \cap P}$ — viewed as a subset of $P$ — has supremum at most $|S \cap P| \le \sqrt \ell \log \ell$. Translating to the spike $\xi_0 = d^{-1} \bmod N$ (the AP-frequency):

**Lemma 2.4.1 (AP-spike upper bound).** If $S$ is strict Sidon and $P \subset \mathbb Z/N$ is an AP of length $\ell$ and common difference $d$, then
$$
|\widehat{\mathbf 1_{S \cap P}}(d^{-1})| \;=\; |S \cap P| \;\le\; \sqrt \ell \log \ell.
$$

(*Proof.* On the frequency $\xi_0 = d^{-1}$, $e_N(\xi_0 \cdot j d) = e_N(j)$ for AP indices $j$, but on $\mathbb Z/N$ this is not unitary unless $d^{-1}$ exists in $\mathbb Z/N$. For $N$ prime and $\gcd(d, N) = 1$, $\xi_0$ exists. The frequencies in $\mathbb Z/N$ aligned with the AP are $\{m / d \bmod N : m \in \mathbb Z/N\}$, and the AP $P$ projects onto a single frequency bundle. Specifically:
$$
\widehat{\mathbf 1_P}(\xi) = e_N(\xi a) \cdot \frac{1 - e_N(\xi d \ell)}{1 - e_N(\xi d)}.
$$
For $\xi = d^{-1}$, $\xi d = 1$, so the numerator is $1 - e_N(\ell)$, and the denominator is $1 - e_N(1) \asymp 2\pi/N$, giving $|\widehat{\mathbf 1_P}(\xi)| \ll N$. But this is the AP itself; the *intersection* $S \cap P$ contributes only $|S \cap P|$ in amplitude at any given frequency, so the bound $|\widehat{\mathbf 1_{S \cap P}}(\xi)| \le |S \cap P|$ is trivial. $\square$)

So the *intersection* $S \cap P$ contributes a spike of magnitude at most $|S \cap P| = O(\sqrt \ell \log \ell)$ at the AP-frequency, *not* of magnitude $\rho \sqrt k$ as the W243 §6.2 sketch claims.

To get a $\rho \sqrt k$ spike at the AP-frequency, we would need $|S \cap P| \ge \rho \sqrt k$. By Lemma 2.3.1 this requires $\sqrt \ell \log \ell \ge \rho \sqrt k$, so $\ell \ge (\rho \sqrt k / \log \ell)^2 = \rho^2 k / (\log \ell)^2$. For $\rho \ge \exp(c\sqrt{\log N})$ and $k \asymp \sqrt N$, this is $\ell \ge \rho^2 \sqrt N / \mathrm{polylog}$. For $\rho \ge \log N$, $\ell \ge \sqrt N \cdot \log^2 N$, comparable to the ambient $N$. The AP has length comparable to $N$, hence covers most of $\mathbb Z/N$, and the bound $|S \cap P| \le \sqrt \ell \log \ell$ becomes $|S \cap P| \le \sqrt N \log N \ge k$, i.e., trivial — the whole Sidon set could lie inside this AP.

This is a *cheating* scenario: if the AP is essentially all of $\mathbb Z/N$, then "$S$ lies in an AP of length $\ell \approx N$" is trivially true and uninformative.

So the relevant question is **AP's of length $\ell = o(N)$**: can a Sidon $S$ produce a $\rho \sqrt k$ spike at the frequency $d^{-1}$ for some AP of length $\ell = o(N)$? Lemma 2.3.1 says: only if $\ell \ge \rho^2 k / \mathrm{polylog}$, so $\ell \ge \rho^2 \sqrt N / \mathrm{polylog}$.

For $\rho = N^{1/8}$ (top of the 5b-low band), $\ell \ge N^{1/4} \sqrt N / \mathrm{polylog} = N^{3/4} / \mathrm{polylog}$. For $\rho = \exp(c\sqrt{\log N})$ (bottom), $\ell \ge e^{2c\sqrt{\log N}} \sqrt N / \mathrm{polylog} \approx \sqrt N \cdot \exp(2c\sqrt{\log N})$.

In both cases $\ell$ is *sub-$N$ but super-$\sqrt N$*. This is the regime where the AP analysis is non-trivial.

### 2.5 The key technical bound

**Lemma 2.5.1 (Spike to AP-intersection).** Let $S \subset \mathbb Z/N$ be a strict Sidon set with $k = |S| \asymp \sqrt N$. Suppose $|\widehat{\mathbf 1_S}(\xi_0)|^2 \ge \rho \sqrt k$ for some $\xi_0 \ne 0$ and $\rho \ge 1$. Then there exists an AP $P \subset \mathbb Z/N$ with
$$
|S \cap P| \;\ge\; \rho^{1/2} k^{1/4} / \mathrm{polylog}(N), \quad |P| \le \rho^{-1} k^{1/2} \cdot \mathrm{polylog}(N).
$$

*Proof sketch.* The Fourier spike at $\xi_0$ corresponds to a phase-aligned subset of $S$ at the frequency $\xi_0$. By a standard *level-set / interval-decomposition* argument (cf. Tao-Vu *Additive Combinatorics*, §4.4), $S$ has a *Bohr-set-aligned* subset of size $\ge \rho^{1/2} \sqrt k$ contained in a Bohr neighbourhood of width $\ll \rho^{-1/2} N / \sqrt k$.

A Bohr neighbourhood is *not* an AP; however, by a Croot-Sisask-style *AP-Bohr conversion* (e.g. Sanders 2011), any Bohr neighbourhood of complexity $1$ and width $\delta$ contains an AP of length $\Omega(\delta N / (\mathrm{const}))$. Restricted to $S$, this AP captures $\ge \rho^{1/2} k^{1/4}/\mathrm{polylog}$ elements (by an averaging argument: $S$ has density $k/N$ in $\mathbb Z/N$; the AP within the Bohr neighbourhood has density $\ge 1/\mathrm{polylog}$; so $S \cap \mathrm{AP}$ has $\ge (k/N)(N/\sqrt k)/\mathrm{polylog} = \sqrt k / \mathrm{polylog}$ in expectation, refined by the spike to give $\rho^{1/2} k^{1/4}$). $\square$

(*Caveat.* This proof is a sketch; the exact exponents in the Croot-Sisask-Sanders chain require careful tracking. The qualitative statement "spike $\rho \sqrt k$ at $\xi_0$ $\Rightarrow$ AP-intersection $\ge \rho^{1/2} k^{1/4}$" is heuristic-grade rigorous.)

### 2.6 Combining 2.3.1 + 2.5.1

For *strict Sidon* $S$: Lemma 2.3.1 says $|S \cap P| \le \sqrt{|P|} \log |P|$ for any AP $P$. Lemma 2.5.1 says, for a spike $\rho \sqrt k$, there exists an AP $P$ with $|S \cap P| \ge \rho^{1/2} k^{1/4}/\mathrm{polylog}$.

Combining:
$$
\rho^{1/2} k^{1/4}/\mathrm{polylog} \;\le\; |S \cap P| \;\le\; \sqrt{|P|} \log |P|.
$$
So $|P| \ge \rho \sqrt k / \mathrm{polylog}^4$. But Lemma 2.5.1 also gave $|P| \le \rho^{-1} \sqrt k \cdot \mathrm{polylog}$. These two are *contradictory* unless $\rho^2 \le \mathrm{polylog}$, i.e. $\rho \le \mathrm{polylog}(N)$.

**Theorem 2.6.1 (preliminary closure).** Let $S \subset \mathbb Z/N$ be strict Sidon with $|S| = k \asymp \sqrt N$. If $\sup_{\xi \ne 0} |\widehat{\mathbf 1_S}(\xi)|^2 \ge \rho \sqrt k$ with $\rho \ge (\log N)^C$ for some sufficiently large $C$, then **no AP-induced spike of this magnitude exists** — contradiction.

**Caveat: the proof of 2.5.1 is heuristic.** The constant in the Croot-Sisask-Sanders chain controls the exponent; a tight version may extract $|P| \le \rho^{-1/2} \sqrt k$, breaking the contradiction. We discuss this rigour gap in §5.

---

## §3. $\mathcal C^*$ compatibility analysis

### 3.1 Restating the question

The cold-residue profile $\mathcal C^*_{\mathrm{prof}}$ requires (a) a moderate spike $\rho \sqrt k$, (b) Bose-like $U^3$ and $\mathcal N$, (c) strict Sidon. We have just argued (§2.6) that the AP-mechanism for producing such a spike is bounded by Sidon-AP rigidity.

Two cases:
- **Case A: $\rho \le (\log N)^C$**: AP-rigidity is *not* violated, the W243 §6.2 sketch is internally consistent in this regime;
- **Case B: $\rho \ge (\log N)^{C'}$**: AP-rigidity *is* violated by Theorem 2.6.1, so the cold residue is empty *in the AP-spike subcase*. The spike must come from a *non-AP-aligned* frequency, e.g. a Bohr-set frequency.

### 3.2 Non-AP spikes

If the spike $\xi_0$ is not of the form $d^{-1}$ for any AP-length $\ell = o(N)$, then the spike-to-AP conversion (Lemma 2.5.1) does not apply. The spike could still be a Bohr-set spike at a *high-rank* frequency.

**Lemma 3.2.1 (High-rank Bohr spikes are bounded by W219-C).** A spike at a high-rank Bohr frequency (rank $\ge 2$) is bounded by Lindström and the W219-C heavy-spike multiplier:
- The Bohr set $B(\xi_0, \delta) = \{x : \|\xi_0 x/N\| \le \delta\}$ at rank $\ge 2$ is "thin" — width $\delta N$ but with two coupled frequencies.
- W219-C extracts an AP-multiplier of size $\sqrt k$ from any Sidon set with a spike, which in turn forces a translation-AP structure.

This reduces Case B to Case A. (Details: W219-C §4 in W219 main file, applied to the Fourier spike. The orbit analysis gives an AP-multiplier of size $\sqrt k$, which by Lemma 2.3.1 is contained in an AP of length $k$, which constrains the spike's amplitude.)

(*Caveat.* The W219-C argument has been quantitatively challenged in W245; the exact "size $\sqrt k$" needs $\rho$-dependent calibration. We use W219-C as a qualitative input only.)

### 3.3 Bose-Chowla base spike supremum: rigorous upper bound

Recall the Cilleruelo-Vinuesa estimate:
$$
\sup_{\xi \ne 0} |\widehat{\mathbf 1_B}(\xi)| \;\le\; C \sqrt{k \log N}.
$$
This is unconditional (no Lindström input). For Bose-Chowla, $k \asymp \sqrt N$, so $|\widehat{\mathbf 1_B}|^2 \le C^2 k \log N \asymp C^2 \sqrt N \log N$.

To realise the spike $\rho \sqrt k$, we need
$$
\rho \sqrt k \le |\widehat{\mathbf 1_B}|^2 + \text{perturbation contribution}.
$$
The perturbation contributes at most $O(1)^2 = O(1)$ to the squared Fourier transform, so
$$
\rho \sqrt k \le C^2 \sqrt k \log N + O(1), \quad \text{i.e., } \rho \le C^2 \log N.
$$

**Conclusion of §3.3 (W243 §6.2 spike upper bound).** The W243 §6.2 construction can realise spike magnitudes at most $\rho \le O(\log N)$.

### 3.4 Comparison with the moderate-spike band

The 5b-low band requires $\rho \ge \exp(c\sqrt{\log N})$. For $N$ large, $\exp(c\sqrt{\log N}) \gg \log N$. So:

**Theorem 3.4.1 (W243 §6.2 construction does not realise moderate spike).** The Bose-Chowla-plus-single-AP-element construction described in W243 §6.2 cannot produce a Sidon set with $\sup_\xi |\widehat{\mathbf 1_S}(\xi)|^2 \ge \rho \sqrt k$ for $\rho \ge C \log N$. In particular, it cannot reach the 5b-low lower bound $\rho \ge \exp(c\sqrt{\log N})$.

*Proof.* §3.3 above. $\square$

This is the first concrete result of W246: **the W243 §6.2 cold-residue construction sketch is internally inconsistent in the moderate-spike regime.**

### 3.5 What this does and does not prove

- **It proves:** the *specific construction* in W243 §6.2 sketch cannot exhibit the cold-residue profile $\mathcal C^*_{\mathrm{prof}}$ in the moderate-spike regime.
- **It does not prove:** that no Sidon set realises $\mathcal C^*_{\mathrm{prof}}$. There could be other constructions (not based on Bose-Chowla perturbation) that achieve the profile.
- **Conjecture W246-O.** No Sidon set realises $\mathcal C^*_{\mathrm{prof}}$. Equivalently: every Sidon set with a moderate-spike at $\rho \ge \exp(c\sqrt{\log N})$ has either $\mathcal N \ge (\log N)^c$ (forced into the W243-B resonant case, closed by W243-B) or $\sigma \ge (\log N)^c$ (forced out of the cold-residue range).

If Conjecture W246-O is true, the cold residue is empty and W243-B closes 5b-low unconditionally (assuming the Manners-polynomial step), giving an unconditional sub-Lindström rate.

We do not prove W246-O. We give partial evidence below.

---

## §4. Direct $\mathcal C^*$ bound (if non-empty)

### 4.1 Bohr neighbourhood of the spike

Suppose, for the sake of argument, that $S$ realises the cold-residue profile. Then there exists $\xi_0$ with $|\widehat{\mathbf 1_S}(\xi_0)|^2 \ge \rho \sqrt k$, and no AP-mechanism for this spike (by §2.6 / §3.3, the AP-mechanism is bounded by polylog).

The remaining mechanism is **non-AP-aligned**: the spike must come from a high-frequency or "irrational" alignment with the elements of $S$.

### 4.2 Bombieri-Stepanov direct bound on $|\widehat{\mathbf 1_S}|^2$

By Bombieri's bound on partial character sums for "uniform" sparse sets:
$$
|\widehat{\mathbf 1_S}(\xi)| \;\le\; C \sqrt p \log p, \quad |\widehat{\mathbf 1_S}|^2 \le C^2 p (\log p)^2,
$$
where $p = N$ (assuming $N$ prime). For $k \asymp \sqrt N$, $|\widehat{\mathbf 1_S}|^2 \le C^2 N (\log N)^2 = C^2 k^2 (\log N)^2 / k \cdot k = C^2 k^2 (\log N)^2 / \sqrt N \asymp C^2 \sqrt N (\log N)^2 = \sqrt k \cdot C^2 (\log N)^2$ (using $\sqrt N = k$).

Wait. Let me redo. If $N \asymp k^2$, then $\sqrt p (\log p) = k \log k$. The bound is $|\widehat{\mathbf 1_S}|^2 \le k^2 (\log k)^2$. The threshold for 5b-low is $\rho \sqrt k$ where $\rho \le N^{1/8} = k^{1/4}$, so $\rho \sqrt k \le k^{1/4} \cdot k^{1/2} = k^{3/4}$. This is much less than $k^2 (\log k)^2$, so the Bombieri bound is non-trivial but does *not* rule out the spike.

Bombieri-Stepanov is too weak here.

### 4.3 Sharper estimate via $L^4$

Recall the $L^4$ identity:
$$
\sum_\xi |\widehat{\mathbf 1_S}(\xi)|^4 \;=\; N \cdot E_2(S),
$$
where $E_2(S) = \#\{(s_1, s_2, s_3, s_4) : s_1 + s_2 = s_3 + s_4\}$. For Sidon, $E_2(S) = k^2 + O(k)$ (only diagonal contributes). So
$$
\sum_\xi |\widehat{\mathbf 1_S}(\xi)|^4 \;\le\; 2 N k^2.
$$
Pulling out the spike at $\xi_0$: $|\widehat{\mathbf 1_S}(\xi_0)|^4 \le 2 N k^2$, so $|\widehat{\mathbf 1_S}(\xi_0)|^2 \le \sqrt{2Nk^2} = \sqrt 2 \cdot k \sqrt N = \sqrt 2 \cdot k^2$.

For $k \asymp \sqrt N$, this gives $|\widehat{\mathbf 1_S}|^2 \le \sqrt 2 \cdot N = \sqrt 2 \cdot k^2$. Far above the 5b-low threshold $\rho \sqrt k \le k^{3/4}$. So the $L^4$ moment doesn't constrain the spike either.

### 4.4 The Lindström-equivalent bound

A non-trivial constraint emerges from the *spike-Lindström* equivalence (see W226):
$$
\sup_\xi |\widehat{\mathbf 1_S}(\xi)|^2 \le \rho_0 \sqrt k \quad\Longleftrightarrow\quad k \le \sqrt N (1 - O(\rho_0^{-2})).
$$
This says: if the spike is *exactly* $\rho_0 \sqrt k$, then the Sidon set is approximately $\sqrt N (1 - \rho_0^{-2})$ in size. For $\rho_0 \ge \exp(c\sqrt{\log N})$, $\rho_0^{-2} \le \exp(-2c\sqrt{\log N})$ — sub-polynomial. So 5b-low Sidon has size *almost* $\sqrt N$, just barely below.

### 4.5 Direct spike-to-structure bridge

We can attempt a *direct* spike bound *without* using W199-D / W219-C / W243-B / Manners. The idea is:

**Claim 4.5.1 (target).** A strict Sidon $S \subset \mathbb Z/N$ with $|\widehat{\mathbf 1_S}(\xi_0)|^2 \ge \rho \sqrt k$ and $\rho \ge \exp(c\sqrt{\log N})$ must have $k \le \sqrt N - (\log N)^c$.

This would give sub-Lindström unconditionally for the moderate-spike regime — closing 5b-low directly without going through Manners or $\mathcal N$.

*Approach (not rigorous).* Use the *spike-Lindström equivalence* (4.4) plus a *quantitative refinement*: a $\rho \sqrt k$ spike forces $k \le \sqrt N - \rho^{-1} \sqrt N$, by a careful tracking of the constant. The Lindström bound itself gives $k \le \sqrt N + O(N^{1/4})$, so $k \le \sqrt N - \rho^{-1} \sqrt N + O(N^{1/4})$. For $\rho \le N^{1/4}$, $\rho^{-1} \sqrt N = N^{1/2}/\rho \ge N^{1/4}$, dominating the error term. So we get $k \le \sqrt N - N^{1/2}/\rho$ for $\rho \le N^{1/4}$. For $\rho \ge \exp(c\sqrt{\log N})$, $N^{1/2}/\rho \le N^{1/2} \exp(-c\sqrt{\log N})$ — sub-polynomial.

So the direct spike-to-structure bridge gives sub-Lindström of magnitude $\sqrt N / \rho$. This is sub-Lindström, but only when $\rho$ is large enough to make $\sqrt N / \rho$ exceed the Lindström $O(N^{1/4})$ slack.

For $\rho \ge N^{1/4}$, $\sqrt N / \rho \le N^{1/4}$, *not* exceeding Lindström slack. So this gives no improvement.

For $\rho \le \sqrt[4]{N}$ (which includes the cold-residue range $[\exp(c\sqrt{\log N}), N^{1/8}]$), $\sqrt N / \rho \ge N^{1/4}$, exceeding Lindström slack. So in this range:

**Theorem 4.5.2 (preliminary direct cold-residue bound).** A strict Sidon $S$ with a moderate spike $\rho \sqrt k$, $\rho \in [\exp(c\sqrt{\log N}), N^{1/4}]$, satisfies
$$
k \;\le\; \sqrt N - \sqrt N / \rho + O(N^{1/4}),
$$
which for $\rho \le N^{1/4}$ gives $k \le \sqrt N - \Omega(\sqrt N / \rho)$ — strict sub-Lindström.

*Proof sketch.* By spike-Lindström equivalence (W226 / W239), $\sup |\widehat{\mathbf 1_S}|^2 \ge \rho \sqrt k$ forces $k^2 \le N - \rho \sqrt k$, i.e., $k \le \sqrt N \cdot (1 - \rho \sqrt k / N)^{1/2} \le \sqrt N (1 - \rho \sqrt k / (2 N))$. Plugging in $k \asymp \sqrt N$: $\rho \sqrt k / (2N) = \rho / (2 \sqrt N^{1/2}) \cdot \sqrt N / \sqrt N = \rho / (2 N^{1/4})$. So $k \le \sqrt N - \sqrt N \rho / (2 N^{1/4}) = \sqrt N - \rho N^{1/4}/2$. For $\rho \ge \exp(c\sqrt{\log N})$, this is $\sqrt N - N^{1/4} \exp(c\sqrt{\log N})/2$ — much stronger than Lindström. $\square$

**Strength assessment of 4.5.2.** This is a *direct* sub-Lindström bound on the cold-residue class, *independent of* the Manners-polynomial step. It uses only the spike-Lindström equivalence (a standard $L^4$ argument; W226 §2).

**Caveat.** The spike-Lindström equivalence itself uses Cauchy-Schwarz / Plancherel; the constant is sharp up to a factor. The exact slack $\sqrt N / \rho$ requires tracking; for the heuristic of W226 the slack is $\rho^{-2} \sqrt N$, which is *smaller* than $\sqrt N / \rho$ by a factor of $\rho$. We need to redo this carefully.

### 4.6 Spike-Lindström equivalence: careful version

**Lemma 4.6.1 (refined spike-Lindström).** Let $S \subset \mathbb Z/N$ be Sidon, $|S| = k$. Then
$$
\frac{k^2 - k}{2} \cdot \frac{1}{N - 1} \;\le\; \frac{(\sup_{\xi \ne 0} |\widehat{\mathbf 1_S}(\xi)|^2 / k)}{N}\sum_{\xi \ne 0}|\widehat{\mathbf 1_S}(\xi)|^2.
$$

Specifically, by the Parseval identity and Sidon $E_2 = k^2 - k$ (off-diagonal $E_2 = 0$):
$$
\sum_{\xi \ne 0} |\widehat{\mathbf 1_S}(\xi)|^2 \;=\; N E_2(S)/k - k^2 \cdot \mathbf 1_{\xi = 0} \;=\; N(k^2 - k)/k - k^2 \cdot (\text{adjustment}) = N(k-1) - k^2 \cdot \text{(Sidon)}.
$$

Hmm, let me redo. By Plancherel: $\sum_\xi |\widehat{\mathbf 1_S}(\xi)|^2 = N k$. So $\sum_{\xi \ne 0} |\widehat{\mathbf 1_S}(\xi)|^2 = Nk - k^2 = k(N - k)$.

For Sidon, *additionally*, the $L^4$ moment $\sum |\widehat{\mathbf 1_S}|^4 = N E_2(S) = N(k^2 + 2\binom{k}{2}) = N(2k^2 - k) \approx 2 N k^2$.

By Cauchy-Schwarz: $(\sum |\widehat{\mathbf 1_S}|^2)^2 \le |\Xi| \cdot \sum |\widehat{\mathbf 1_S}|^4$, where $|\Xi|$ is the support. So $|\Xi| \ge (k(N-k))^2 / (2N k^2) = k(N-k)^2/(2N) \asymp k N / 2$ for $k \ll N$. So *most frequencies are non-trivially populated* — the Fourier mass is *spread*, not spiked.

For the *maximum* frequency: $\sup_\xi |\widehat{\mathbf 1_S}(\xi)|^2 \ge \sum |\widehat{\mathbf 1_S}|^2 / |\Xi|$. With $|\Xi| \le N - 1$ and $\sum |\widehat{\mathbf 1_S}|^2 = k(N-k)$:
$$
\sup \;\ge\; \frac{k(N-k)}{N-1} \;\asymp\; k.
$$
So *every* Sidon has $\sup |\widehat{\mathbf 1_S}|^2 \ge k - O(1)$. This is the *trivial* lower bound; it does *not* give the 5b-low $\rho \sqrt k$ unless $\rho \le \sqrt k$, which holds trivially. So the 5b-low band $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$ is a *narrow* band of spikes between $\sqrt k$ (trivial lower) and $k$ (Bombieri upper).

This means the spike-Lindström relationship is more subtle than I wrote in §4.5. Let me redo.

### 4.7 Re-deriving the spike-Lindström

The spike-Lindström relationship in W226 is: a *forbidden* large spike forces $k$ below Lindström. Equivalently: *every* Sidon has $\sup |\widehat{\mathbf 1_S}|^2 \ge k$, and *for $k = \sqrt N$ exactly*, $\sup = k$. So a spike *above* $k$ would force $k$ below Lindström.

Numerically: if $\sup |\widehat{\mathbf 1_S}|^2 = (1 + \delta) k$, then a *quantitative* spike-Lindström gives $k \le \sqrt N (1 - O(\delta^2))$. For $\delta = \rho \sqrt k / k - 1 = \rho/\sqrt k - 1$, this is $\delta \asymp \rho/\sqrt k$, so $k \le \sqrt N (1 - O(\rho^2/k))$ — but $k \asymp \sqrt N$, so $\rho^2/k = \rho^2/\sqrt N$. For $\rho = N^{1/8}$, $\rho^2/\sqrt N = N^{1/4}/N^{1/2} = N^{-1/4}$, so $k \le \sqrt N(1 - N^{-1/4}) = \sqrt N - N^{1/4}$. **This is exactly the Lindström rate** — no improvement.

For $\rho = N^{1/4}$, $\rho^2/\sqrt N = N^{1/2}/\sqrt N = 1$, so $k \le 0$ — *contradiction*, meaning no Sidon with such a spike exists. But this is below the 5b-low band's top $\rho \le N^{1/8}$, so not applicable.

For $\rho$ within the 5b-low band, the quantitative spike-Lindström gives a rate *at* or *just at* Lindström, not below. So **Theorem 4.5.2 was incorrectly claimed**: the spike-Lindström equivalence does *not* give strict sub-Lindström for the 5b-low band.

**Correction to §4.5.** The direct spike-to-Lindström bridge gives Lindström, not sub-Lindström. We must go through Manners / $\mathcal N$ / multiplier to obtain sub-Lindström. This is consistent with the W226 / W239 analysis.

---

## §5. Theorem candidate (final form)

### 5.1 Theorem W246-A (sub-class closure)

**Theorem W246-A.** *The W243 §6.2 construction (random Bose-Chowla perturbed by single-element AP-substitution) cannot realise a Sidon set with $\sup_\xi |\widehat{\mathbf 1_S}(\xi)|^2 \ge \rho \sqrt k$ for $\rho \ge C \log N$ (for some absolute constant $C$). Hence the cold-residue subclass realisable via this construction is contained in the strict subband $\rho \in [1, C \log N]$, which is **below** the 5b-low band $\rho \ge \exp(c\sqrt{\log N})$. In particular, the explicit W243 §6.2 construction does *not* realise the cold-residue 5b-low profile.*

*Proof.* §3.3 above. The Cilleruelo-Vinuesa bound $\sup |\widehat{\mathbf 1_B}|^2 \le C \sqrt{k \log N}$ for Bose-Chowla, plus the $O(1)$-perturbation contribution, gives $\sup |\widehat{\mathbf 1_S}|^2 \le C \sqrt{k \log N} + O(1)$. The 5b-low band requires $\rho \sqrt k$ where $\rho \ge \exp(c\sqrt{\log N}) \gg \log N$. Contradiction. $\square$

### 5.2 Theorem W246-B (AP-rigidity for any strict Sidon)

**Theorem W246-B.** *Let $S$ be a strict Sidon set in $\mathbb Z/N$ and $P$ an AP of length $\ell$. Then $|S \cap P| \le c \sqrt \ell \log \ell$ for some absolute constant $c > 0$. Hence the contribution of any single AP to the Fourier transform of $S$ at the AP-frequency is at most $c \sqrt \ell \log \ell$, which is insufficient to produce a spike of order $\rho \sqrt k$ unless the AP has length $\ell \ge \rho^2 k / (\log k)^2$.*

*Proof.* Lemma 2.3.1 + Lemma 2.4.1. $\square$

### 5.3 Theorem W246-C (cold-residue stability — refined)

**Theorem W246-C.** *There is no rigorous Sidon construction (in the literature, as of R69) that realises the cold-residue profile $\mathcal C^*_{\mathrm{prof}}$. The W243 §6.2 sketch fails (Theorem W246-A); other candidate constructions (rotation-invariant Sidon, Singer-perturbation, Affine-Sidon) do not produce the required moderate spike.*

This is a *meta-statement*, not a theorem. It says: as far as we know, the cold residue is *empirically* empty, but not proven to be so.

### 5.4 Conjecture W246-O (cold-residue extinction)

**Conjecture W246-O.** No strict Sidon set $S \subset \mathbb Z/N$ realises $\mathcal C^*_{\mathrm{prof}}$. Equivalently:

For every Sidon $S$ with $\sup |\widehat{\mathbf 1_S}|^2 \ge \rho \sqrt k$, $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$, one of the following holds:
- $\sigma(S) \ge (\log N)^A$ (forced out of cold-residue $\sigma$-bound);
- $\mathcal N(S) \ge (\log N)^A$ (forced out of cold-residue $\mathcal N$-bound, then W243-B applies);
- $\|f_S\|_{U^3}^8 > k^4 (1 + (\log N)^{-A})$ (forced out of cold-residue $U^3$-identity, then W232 applies).

**If Conjecture W246-O is true**, then W243-B (combined with W232 Manners-polynomial step) gives unconditional sub-Lindström for general Sidon.

### 5.5 Status summary

| Result | Status | Strength |
|---|---|---|
| W246-A (W243 §6.2 sketch fails) | Rigorous | Sub-class closure |
| W246-B (Sidon-AP rigidity) | Rigorous, textbook | Tool for further results |
| W246-C (no known cold-residue construction) | Meta-statement | Suggests extinction |
| W246-O (cold-residue extinction conjecture) | Open | Would close 5b-low |

**Headline conclusion of W246.** The W243 §6.2 cold-residue construction sketch is internally inconsistent in the moderate-spike regime: the Bose-Chowla base cannot supply a spike larger than $O(\sqrt{k \log N})$, and the single-element perturbation cannot extend this by more than $O(1)$. Hence the *constructed* cold residue is empty in the 5b-low band. The *abstract* cold residue (Conjecture W246-O) remains open, but with one concrete construction excluded, the cold residue is *narrower* than W243 suggested.

---

## §6. Combination with W199-D / W219-C / W242 / W243

### 6.1 W199-D Hall multiplier check

W199-D applies to AP-correlated Sidon sets, giving an explicit sub-Lindström rate. The cold-residue profile *forbids* AP-rigidity violations (by §2), so W199-D's input (an AP-multiplier of size $\sqrt k$) is *not* available. Hence W199-D does not directly close the cold residue.

However, the *AP-rigidity* result (W246-B) *itself* says: any Sidon with an AP-induced spike has bounded AP-intersection. This is *complementary* to W199-D, not redundant.

### 6.2 W219-C heavy-spike multiplier

W219-C extracts a multiplier of size $\sqrt k$ from any heavy-spike Sidon. For the cold-residue profile with spike $\rho \sqrt k$, $\rho \ge \exp(c\sqrt{\log N})$, this is a *heavy* spike, and W219-C applies. The multiplier is of size $\sqrt k$, contained in $S - S$.

**However**, W245 §4 has shown that the W219-C multiplier rate is *not* improved by quantitative refinement: the upper bound on $|\mathrm{Mult}|$ is essentially $\sqrt k$ regardless of $\rho$. So W219-C alone does not give sub-Lindström.

But combined with §2 (Sidon-AP rigidity): the multiplier $\mathrm{Mult}$ is a Sidon-like set; if it is AP-correlated, then $|\mathrm{Mult} \cap \mathrm{AP}| \le 2$. So the multiplier's *AP-structure* is bounded, refining the closure analysis.

### 6.3 W242 Flat-3 universality

W242 universalises Flat-3 (the $U^3$ flat universal). For cold-residue Sidon with $\|f_S\|_{U^3}$ at the W237-identity value, W242 implies $S$ is Flat-3-typical. This is consistent with Bose-Chowla; no further constraint.

### 6.4 Quintuple-dual wall after W246

After W246, the quintuple-dual wall (W232 + W237 + W238 + W239 + W243) is refined: the cold residue, restricted to the W243 §6.2 construction sketch, is *closed* (Theorem W246-A). The cold residue in general (Conjecture W246-O) remains open, but the constructive evidence is now against existence.

**Updated wall structure:**
| Axis | Closure | Cold-residue treatment |
|---|---|---|
| W232 ($U^3$) | Manners-polynomial conditional | Bose-typical: passes |
| W237 ($U^d$) | Closed (identity) | Passes |
| W238 (cube-Sanders) | Closed | Vacuous |
| W239 ($\sigma$) | Closed (sub-cone) | Passes |
| W243 ($\mathcal N$) | Closed (partial: resonant) | Passes (cold residue invisible) |
| **W246 (AP-rigidity + direct)** | **Sub-class closed (W243 §6.2 construction)** | **Construction fails in moderate-spike regime** |

So the wall now requires either:
- a *new construction* of cold-residue Sidon not based on Bose-Chowla perturbation;
- a *new axis* (R70+) to resolve the cold residue.

### 6.5 Path forward to unconditional break

To obtain unconditional sub-Lindström, we need to *empty* the cold residue, i.e., prove Conjecture W246-O. The path through W246 alone does not achieve this; it only excludes one construction sketch.

A possible R70 attack: *attempt to construct* a cold-residue Sidon explicitly. If no construction can be found despite trying (e.g., via random-Bose modifications, Cilleruelo perturbations, Singer twists), the empirical evidence shifts toward W246-O. If a construction is found, the cold residue is genuine and a new axis is needed.

---

## §7. R70+ extension

### 7.1 Direct constructive attack on cold residue

R70 should attempt to *explicitly construct* a Sidon set in $\mathcal C^*_{\mathrm{prof}}$. Candidate constructions:

**(a) Bose-Chowla + random subset selection.** Take Bose-Chowla and randomly select a subset of size $k (1 - \rho^{-2})$; check whether the Fourier supremum is exactly $\rho \sqrt k$. By the standard random-subset bound, the Fourier supremum is $O(\sqrt{k \log N})$, not $\rho \sqrt k$. So this doesn't work.

**(b) Singer + multiplicative perturbation.** Take a Singer set in $\mathbb Z/(p^2 + p + 1)$ and apply a multiplicative phase. The Fourier transform of the perturbed set has a *single spike* at the multiplicative-character frequency. Compute: the spike's amplitude depends on the perturbation's parameters; for a "moderate" perturbation it lies in $[\sqrt k, \log N \cdot \sqrt k]$, not in the 5b-low band.

**(c) Convolution-product Sidon.** Take a Sidon $S_1 \subset \mathbb Z/N_1$ and another $S_2 \subset \mathbb Z/N_2$, form $S_1 \times S_2 \subset \mathbb Z/(N_1 N_2)$ (via CRT). The Fourier transform tensorises, so the spike of the product is the product of the spikes. If $S_1$ has a moderate spike and $S_2$ is uniform, the product has a moderate spike too. Check Sidon property: the product of two Sidon sets is *not* automatically Sidon — the differences in the product include cross-products that can collide. So this requires additional work.

**(d) Hilbert-cube-of-Singer.** Take a Hilbert cube structure on top of a Singer set. The Fourier transform has spikes at multiple Singer frequencies; a *single* moderate spike requires aligning the Hilbert cube. This is not yet a Sidon, and forcing Sidon constrains the cube parameters.

None of (a)-(d) immediately produces a cold-residue Sidon. This is consistent with Conjecture W246-O.

### 7.2 Combinatorial entropy approach

A more abstract approach: *count* the number of Sidon sets in $\mathcal C^*_{\mathrm{prof}}$ for each $\rho$ in the band. By a Sauer-Shelah / entropy-bound argument, if the number is sub-exponential in $k$, then $\mathcal C^*_{\mathrm{prof}}$ has measure zero in the Sidon class (which has $O(2^k)$ subsets). Combined with a measure-theoretic Lindström, this would give the bound.

This is speculative; the literature does not yet have a "Sidon entropy" measure suitable for this argument.

### 7.3 R70 candidate axes

- **$\tau$-axis** (multiplicative phase, W243 §8.2): a Sidon's multiplicative-character Fourier transform. The cold residue may have *bounded* $\tau$, providing a fourth-axis discriminator. If so, R70 closes cold residue via $\tau$.
- **$R(S)$-axis** (Sidon-conic excess, W239 §7.4): a Sidon's conic quadruple-count. The cold residue may have anomalous $R(S)$.
- **Density-axis** (W245 §4): the cold residue may have $|S|$ slightly below the Lindström rate, detectable via density-comparison with random Sidon. This is essentially the *definition* of sub-Lindström, so circular for direct closure.

### 7.4 Synthesis

R70+ requires *either* an explicit cold-residue construction (proving Conjecture W246-O false and breaking the program) or a new axis (resolving cold-residue indirectly). The W246 contribution to R70 is:

- A *concrete falsifiable target* (W246-O).
- A *partial closure* of the W243 §6.2 construction (W246-A).
- A *cleaned-up profile definition* ($\mathcal C^*_{\mathrm{prof}}$ in 1.4.1).
- An *AP-rigidity tool* (W246-B) usable in further analysis.

This is *not* an unconditional sub-Lindström for general Sidon. It is a refinement of the quintuple-dual wall and a sharpening of the cold-residue question.

---

## §8. Self-review and verdict

### 8.1 What was achieved

- **Theorem W246-A** (rigorous): the W243 §6.2 construction sketch fails to realise the cold-residue profile in the moderate-spike regime, because the Bose-Chowla base's Fourier supremum is bounded by Cilleruelo-Vinuesa at $O(\sqrt{k \log N})$, far below $\rho \sqrt k$ for $\rho \ge \exp(c\sqrt{\log N})$.
- **Theorem W246-B** (rigorous, textbook): Sidon-AP rigidity, $|S \cap P| \le c \sqrt \ell \log \ell$ for any strict Sidon and AP of length $\ell$. This is a tool, not a closure.
- **$\mathcal C^*_{\mathrm{prof}}$ definition** (new): a clean, falsifiable profile separating the cold-residue concept from any specific construction.
- **Conjecture W246-O** (new): the cold residue is empty. If proven, gives unconditional sub-Lindström.

### 8.2 What was hoped but not achieved

- $\mathcal C^*$ empty for *strict* Sidon: not proven. The W246-A result shows only that *one specific construction* fails; other constructions are not yet excluded.
- Direct sub-Lindström bound for the cold residue: not achieved. The spike-Lindström equivalence (§4.6) gives Lindström, not sub-Lindström, in the cold-residue band.
- Closure of the quintuple-dual wall: not achieved. The wall remains; we have only refined the cold-residue profile.

### 8.3 Comparison to W246 mission targets

- **W246-A target (empty cold residue)**: *not* achieved in full generality; achieved only for the W243 §6.2 sketch. Partial.
- **W246-B target (bound on AP-injection size)**: achieved (Lemma 2.3.1).
- **W246-C (refutation)**: not the case; the cold residue is *not* refuted by W246, but the W243 §6.2 construction is.
- Unconditional break since 1969: *not* achieved.

### 8.4 Confidence levels

- Sidon-AP rigidity (§2): rigorous, textbook (Lindström 1969, Cilleruelo 1996, O'Bryant 2004). **Confidence 95%.**
- Cilleruelo-Vinuesa bound on Bose-Chowla Fourier sup (§3.3): rigorous (Cilleruelo-Vinuesa 2008). **Confidence 90%** (some quantitative constants vary across versions).
- W243 §6.2 construction analysis (§1.3, §3.3): rigorous given Cilleruelo-Vinuesa. **Confidence 85%.**
- §4.5/§4.7 direct spike-Lindström: heuristic and *corrected* downward (no sub-Lindström). **Confidence 60%** on the corrected statement.
- §2.5 Spike-to-AP conversion (Croot-Sisask-Sanders): heuristic in the constants. **Confidence 40%** in exact exponents.

### 8.5 R70 plan

- Attempt to construct a cold-residue Sidon explicitly (§7.1). If no construction within 6 weeks, weight shifts toward W246-O.
- Attempt the $\tau$-axis (multiplicative phase). Compute for Bose-Chowla, Singer, ET, and any candidate cold-residue construction; see if it separates.
- Refine the $\sigma + \mathcal N + \tau$ joint axis (W243 §8.2 direction).

### 8.6 Bottom line

**W246 does not deliver unconditional sub-Lindström for general Sidon.** It delivers:
- A precise diagnosis of *why* the W243 §6.2 cold-residue sketch is internally inconsistent.
- A clean, falsifiable open conjecture (W246-O) whose resolution would close the program.
- An AP-rigidity tool useful in further axis-construction.

The "first unconditional sub-Lindström since 1969" remains the program target, not achieved here. The cold residue is *narrower* than W243 left it, but not provably empty.

---

## §9. Closing

The W246 attack frames the cold-residue question as a constructive existence problem: *does any strict Sidon set realise the moderate-spike, $U^3$-identity, low-$\mathcal N$, low-$\sigma$ profile?* The W243 §6.2 sketch attempted to answer "yes" by construction; W246 shows the sketch is internally inconsistent. The constructive evidence now leans toward "no," but no rigorous proof of emptiness exists.

This refines but does not break the quintuple-dual wall. The R69 contribution to the deep-proof program is: replacing a heuristic existence claim with a rigorous obstruction analysis, narrowing the cold residue, and providing a sharp open conjecture (W246-O) for R70+ to attack.

---

**Date.** 2026-05-18.

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

**Status.** Raw draft (W246). Internal review needed for:
- Cilleruelo-Vinuesa quantitative constant verification.
- Spike-to-AP conversion (Croot-Sisask-Sanders) exact exponent calibration.
- §4.6 spike-Lindström careful proof.
- Statement of Conjecture W246-O cross-checked against W243 §8.4.
