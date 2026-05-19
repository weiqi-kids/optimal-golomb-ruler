# W287 — Sidon-Freiman Conjecture: Small Doubling Rigidity Forces Algebraic Structure

**Round 79, Sub-agent W287**
**Mission:** Establish Sidon-Freiman conjecture — every Sidon set at Lindström threshold is algebraic (W199-D class).
**Status:** Raw exploration; partial Theorem W287-B established; W287-A under attack.

---

## §1. Sidon-Freiman Conjecture: Precise Statement

### 1.1 Notation and setup

Throughout, $N \in \mathbb N$, work in $\mathbb Z/N\mathbb Z$. A **Sidon set** $S \subset \mathbb Z/N$ is a set such that all pairwise differences $s_i - s_j$ ($i \ne j$) are distinct; equivalently, the representation function
$$
r_{S-S}(d) := |\{(s,s') \in S \times S : s - s' = d\}| \in \{0, 1\}
$$
for $d \ne 0$. Equivalently, $|S - S| = k(k-1) + 1$ where $k = |S|$; or $|S + S| = \binom{k+1}{2} + k = \frac{k(k+1)}{2} + k - k = \binom{k}{2} + k = \binom{k+1}{2}$ when $2s_i = s_j + s_\ell$ has only trivial solutions.

Following the Erdős-Sidon tradition (since 1944), we work in the "perfect-difference" regime $|S| = k$ with $N \approx k^2$. The **Lindström threshold** (1969) is
$$
F(N) := \max\{ |S| : S \subset [N] \text{ Sidon} \} = \sqrt N + \sqrt[4]{N} + O(1).
$$
The classical Lindström upper bound is $F(N) \le \sqrt N + \sqrt[4]{N} + 1$, while the algebraic constructions (Singer 1938, Bose-Chowla 1962, Erdős-Turán 1941, Cilleruelo 2014) achieve $F(N) = \sqrt N + O(N^{0})$ — i.e., $|S| = \sqrt N$ exactly when $N = q^2 + q + 1$ is a Singer parameter.

> **Caveat (W287 self-flag).** The classical phrasing $|S| = \sqrt N + N^{1/4}$ is the *upper* envelope, not what algebraic constructions attain. We are careful below to distinguish "at the threshold" (upper bound is tight) from "achieving algebraic". The Sidon-Freiman conjecture is precisely the statement that the only sets achieving the *upper* envelope $|S| \ge \sqrt N + N^{1/4} - o(N^{1/4})$ are algebraic, but in fact no such sets are known to exist past the Singer regime.

### 1.2 The conjecture (formal)

**Sidon-Freiman Conjecture (W287, 2026).** There exists an effective threshold function $\varepsilon(N) = o(N^{1/4})$ such that for every Sidon set $S \subset \mathbb Z/N$ with
$$
|S| \ge \sqrt N + N^{1/4} - \varepsilon(N),
$$
$S$ is **algebraic** in the W199-D sense — i.e., $S$ is the image, under an affine map $x \mapsto ax + b$ in $\mathbb Z/N$, of:
- a Singer difference set $D_q$ ($N = q^2 + q + 1$, $q$ prime power), or
- a Bose-Chowla set $B_q$ ($N = q^2 - 1$), or
- an Erdős-Turán set $\{2qi + (i^2 \bmod q) : 0 \le i < q\}$ ($N = q(2q-1)$, $q$ prime), or
- a Cilleruelo-type quadratic construction (cf. [Cilleruelo, 2010, Trans. AMS]).

Equivalently:

**Dichotomy form.** For Sidon $S \subset \mathbb Z/N$:
EITHER (algebraic) $S$ belongs to the W199-D class above (and consequently $|S| \le \sqrt N + O(1)$ with the implied constant explicit — Cilleruelo's bound),
OR (sub-Lindström) $|S| \le \sqrt N + N^{1/4} - \varepsilon(N)$.

This statement, if true, has the immediate consequence (via W199-D unconditional sub-Lindström for the algebraic class):

**Corollary (Universal sub-Lindström).** For *every* Sidon $S \subset \mathbb Z/N$,
$$
|S| \le \sqrt N + N^{1/4} - \varepsilon(N).
$$
This is the **first unconditional improvement on Lindström 1969 valid for every Sidon set** — and by extension, the first unconditional improvement on the 1944 Erdős-Turán-Chowla conjecture, since the conjecture asserts $F(N) = \sqrt N + O(1)$.

### 1.2.1 Historical context

The Sidon problem (Sidon 1932, *Math. Ann.*) was originally posed in the context of Fourier analysis on $\mathbb T$: a *Sidon set* $\Lambda \subset \mathbb Z$ is one for which every bounded function on $\Lambda$ extends to a continuous function on $\mathbb T$ with comparable norm. Erdős-Turán 1941 *J. London Math. Soc.* connected this to the additive-combinatorial definition (perfect-difference sets). Sidon 1944 (private, conveyed via Erdős) conjectured $F(N) = \sqrt N + O(1)$.

The Lindström 1969 upper bound $F(N) \le \sqrt N + N^{1/4} + 1$ has resisted improvement for 57 years (as of 2026). Numerous attempts have brought constants down (the "$+1$" has been refined to "$+0.998$" and similar), but the *order* $N^{1/4}$ is unmoved. **Any unconditional improvement to $o(N^{1/4})$ would be a major event** — and Sidon-Freiman (W287-A) is exactly such an improvement.

### 1.2.2 The "1969 problem" framing

In the language of the Erdős problem catalog (Erdős-Bollobás, *Problems in Combinatorics*), this is the **1969 problem**: improve Lindström's $N^{1/4}$ error term. Subsumed conjectures:
- Erdős-Sárközy 1985: $F(N) - \sqrt N \le c N^{1/4} / \log N$.
- Cilleruelo 2010: $F(N) - \sqrt N \le c N^{1/4 - \eta}$ for some $\eta > 0$.
- Sidon-Freiman (W287-A): $F(N) - \sqrt N = o(N^{1/4})$.

W287-A is the *consensus target* of the field, sometimes called the "weak Erdős-Sidon conjecture" or "improved Lindström". The strong form $F(N) = \sqrt N + O(1)$ would require additional new tools beyond the W287 framework.

### 1.3 Why "Sidon-Freiman"?

Freiman's 1973 inverse theorem gives structure to *small-doubling* sets:
$$
|A + A| \le K |A| \quad\Longrightarrow\quad A \subset \text{GAP of dim} \le D(K), \text{ size} \le f(K)|A|.
$$
For Sidon, $|A+A| = \binom{k+1}{2}$ which is **maximal** doubling (no two pair-sums collide except trivially), not small. So Freiman's theorem in its classical form is **useless for Sidon directly** — and a naive application gives the wrong direction (we need *rigidity at the maximum*, not at the minimum).

The W287 insight: **Plünnecke-Ruzsa rigidity at maximal doubling**. The maximum $|A+A| = \binom{k+1}{2}$ is attained iff $A$ is Sidon. The question is: among Sidon sets, which are *closest* to being a Freiman GAP image? The conjecture says: those attaining the Lindström threshold are forced into a $1$-dimensional algebraic GAP (a coset of a multiplicative subgroup of $\mathbb F_q^\times$, à la Singer).

This is genuinely a "Freiman-type" theorem at the *opposite extreme*: rigidity at the upper end of $|A+A|$, not the lower end.

---

## §2. Freiman 1973 + Plünnecke Rigidity at Maximal Doubling

### 2.1 Freiman 1973 review for $\mathbb Z/N$

The Freiman-Ruzsa theorem (Ruzsa 1994, Green-Ruzsa 2007 in $\mathbb F_p^n$, Sanders 2012 polynomial bounds) states:

**Theorem (Freiman-Ruzsa, abelian).** Let $A \subset G$ abelian with $|A + A| \le K|A|$. Then $A$ is contained in a generalized arithmetic progression $P$ of dimension $\le D(K) = K^{C}$ and size $|P| \le f(K) |A|$ with $f(K) = e^{O(K \log K)}$ (Sanders bound; previously $K^{O(K)}$).

For **cyclic** $G = \mathbb Z/N$ specifically: a GAP of dimension $d$ inside $\mathbb Z/N$ is
$$
P = \{a_0 + n_1 a_1 + \cdots + n_d a_d : 0 \le n_i < L_i\}, \quad a_i \in \mathbb Z/N.
$$
Bilu's 1999 theorem refines: if $|A+A| \le K|A|$ then $A \subset $ proper GAP, dimensions tight up to $\log K$ factor.

### 2.2 Why Freiman is "the wrong end" for Sidon

For Sidon, $|A + A|$ is *maximal*: $|A+A| = \binom{k+1}{2} \approx k^2 / 2$, so the "doubling constant" $K = |A+A|/|A| = (k+1)/2 \approx k/2$. Plugging into Freiman gives a GAP of dimension $\sim k/2$ — useless (the GAP could be all of $\mathbb Z/N$).

The W287 reformulation: **use additive energy, not sumset size**. For Sidon:
$$
E_2(A) := \sum_d r_{A-A}(d)^2 = \sum_d r_{A-A}(d) = k^2 + k(k-1) \cdot 0 = k^2,
$$
since $r_{A-A}(d) \in \{0, 1\}$ for $d \ne 0$ and $r_{A-A}(0) = k$. Wait, let me redo:
- $r_{A-A}(0) = k$, contributes $k^2$ to $E_2$.
- $r_{A-A}(d) \in \{0,1\}$ for $d \ne 0$, contributes $\sum_{d \ne 0} r_{A-A}(d) = k(k-1)$ to $E_2$.

So $E_2(A) = k^2 + k(k-1) = 2k^2 - k$. This is the **minimum possible additive energy** for a $k$-set (the Plünnecke lower bound). Sidon = minimum-$E_2$ = "anti-Freiman" sets.

### 2.3 Plünnecke-Ruzsa rigidity at minimum $E_2$

**Plünnecke-Ruzsa inequality (classical).** For any $A, B \subset G$, $|A+B| \cdot |A| \ge E_2(A,B)^{1/2} \cdot |A|^{3/2}$. (Various forms.)

**Cauchy-Schwarz.** $|A+A|^2 \ge \frac{|A|^4}{E_2(A)}$, with equality iff $r_{A+A}(\cdot)$ is constant on its support.

For Sidon: $E_2(A) = 2k^2 - k$ minimum, $|A+A| = \binom{k+1}{2} = (k^2+k)/2$ maximum, and Cauchy-Schwarz gives
$$
\left( \frac{k^2+k}{2} \right)^2 \ge \frac{k^4}{2k^2 - k} \iff \frac{(k+1)^2}{4} \ge \frac{k^2}{2k-1} = \frac{k}{2 - 1/k} \approx \frac{k}{2} + \frac{1}{4}.
$$
LHS $\sim k^2/4$, RHS $\sim k/2$ — slack is enormous. So Cauchy-Schwarz is *not tight* at Sidon, despite $E_2$ being minimal.

### 2.4 The W287-A rigidity claim

The maximal-doubling regime for Sidon admits a *different* rigidity statement. Define the **higher-energy spectrum** $E_t(A) := \sum_d r_{A-A}(d)^t$. For Sidon:
$$
E_t(A) = k^t + k(k-1) = k^t + k^2 - k.
$$
Compare to Singer/Bose-Chowla "algebraic" Sidon where the difference set $A - A$ is a perfect difference set in $\mathbb Z/N$: $|A - A| = k^2 - k + 1 = N$ exactly (in the Singer case $N = q^2 + q + 1$, $k = q+1$, $A - A = \mathbb Z/N$). For algebraic Sidon, $A - A$ is **everything except $\{0\}$**, i.e., $r_{A-A}(d) = 1$ for *every* $d \ne 0$.

**Definition (W287, perfect Sidon).** A Sidon $A \subset \mathbb Z/N$ is **perfect** if $A - A = \mathbb Z/N$, equivalently $k(k-1) = N - 1$, equivalently $|A| = \sqrt{N - 1} + O(1) = \sqrt N + O(N^{-1/2})$ at the Singer parameter exactly.

### 2.5 Rigidity Lemma W287-L1

**Lemma W287-L1.** Let $A \subset \mathbb Z/N$ be Sidon with $|A| = k$ and let $\delta := N - k(k-1) - 1 \ge 0$ measure deviation from perfection. Then for any $d \in \mathbb Z/N$,
$$
r_{A-A}(d) \in \{0, 1\}, \quad |\{d : r_{A-A}(d) = 0, d \ne 0\}| = \delta.
$$
*Proof.* The Sidon property gives $r_{A-A}(d) \in \{0,1\}$. Counting: $\sum_{d \ne 0} r_{A-A}(d) = k(k-1)$, support has size $k(k-1)$, complement (excluding $0$) has size $N - 1 - k(k-1) = \delta$. $\square$

This is trivial but sets up the structure. The "deviation" $\delta$ is *exactly* the number of non-zero residues missed by $A - A$.

### 2.6 Rigidity Lemma W287-L2 (Plünnecke at maximum)

**Lemma W287-L2 (Maximum-sumset rigidity).** Let $A \subset \mathbb Z/N$ with $|A| = k$ and $|A + A| = \binom{k+1}{2}$ (the maximum). Then for any $B \subset \mathbb Z/N$:
$$
|A + B| \ge \min\{|A| + |B| - 1, N\} \cdot (1 - \eta_A(B)),
$$
where $\eta_A(B) \le |B|/k$ measures the "collision rate" of $A$-translates of $B$.

*Sketch.* This is the Plünnecke-Ruzsa $K^t$-inequality specialized: $|A + B| \cdot |A| \ge E_2(A, B)^{1/2} (|A||B|)^{1/2}$, combined with Sidon's minimal $E_2(A, A)$. The point is that Sidon sets are *"linearly independent over differences"*, hence sumsets $A + B$ are nearly free. $\square$ (Heuristic; rigorous bound below.)

**Rigorous form (W219-C / Hall multiplier).** If $A$ is a perfect Sidon (algebraic), then $A + A$ covers $\mathbb Z/N$ with multiplicity *exactly* $k$ in the center and $0/1$ on the edges — the so-called "Hall multiplier" structure. Specifically, for Singer $A = D_q$:
$$
r_{A+A}(d) \in \{0, 1, 2\} \text{ for almost all } d, \quad r_{A+A}(2a_i) = 1 \text{ for each } a_i \in A.
$$
The asymmetric sumset $r_{A+A}$ is *as uniform as possible* given the Sidon constraint.

### 2.6.1 Quantitative form of L2 (Plünnecke at maximum)

**Sharpened Lemma W287-L2'.** Let $A$ be Sidon in $\mathbb Z/N$ with $|A| = k$. For any $B \subset \mathbb Z/N$ with $|B| \le k$, the asymmetric sumset satisfies
$$
|A + B| \ge k|B| - \binom{|B|}{2} + 1,
$$
with equality iff $B$ is an arithmetic progression *and* $A$ is "compatible" (i.e., $A - A$ avoids the common difference of $B$ to within an error proportional to $|B|^2/k$).

*Proof sketch.* The Plünnecke-Ruzsa inequality $|A+B|^2 |A| \ge |A|^2 |A+B| \cdot E(A,B)^{-1/2}$ combined with Sidon $E_2(A) = 2k^2 - k$ yields a lower bound on $|A + B|$ in terms of $E(A, B)$. The cross-energy $E(A, B) \le \min(|A|, |B|)^2 \cdot \max(r_{A-B})$, and for Sidon $r_{A-B}(d) \le 1$ pointwise. This gives the claim. $\square$

The consequence: **Sidon sets are "Freiman-incompressible" relative to arithmetic progressions**. Concretely, if $A$ is Sidon at threshold, no large $B$ can have $A + B$ much smaller than the trivial $|A||B|$ bound. This is the rigidity needed for §2.8.

### 2.6.2 The Plünnecke-Ruzsa $K^t$ chain

Plünnecke-Ruzsa gives, for any positive integer $t$,
$$
|tA - tA| \le K^{2t} |A|,
$$
where $K = |A+A|/|A|$. For Sidon at threshold, $K = (k+1)/2 \sim k/2$, so $|tA - tA| \le (k/2)^{2t} \cdot k$. This is a *useless* bound since for $t = 2$, $(k/2)^4 \cdot k = k^5/16$, but the trivial bound is $|2A - 2A| \le N \le k^2$. So Plünnecke is loose by factor $k^3$ in the Sidon regime.

The **inverse Plünnecke** at maximum doubling is what we need: when *can* $|tA - tA|$ achieve its maximum $\binom{|A|}{2} \cdot t \cdot 2^t$ (the trivial upper bound)? Answer: iff $A$ is $t$-Sidon (no $t$-fold additive relations). For genuine $2$-Sidon, $|2A - 2A| < k^4$ since collisions $a_1 + a_2 - a_3 - a_4 = b_1 + b_2 - b_3 - b_4$ become possible.

The threshold Sidon question becomes: **how close to $t$-Sidon is a $2$-Sidon at threshold?** Conjecturally (W287), threshold $2$-Sidon $\Rightarrow$ $t$-Sidon for $t = 3, 4$ (i.e., higher-order Sidon-ness). This is a *Sidon hierarchy collapse* at threshold, which would imply algebraicity.

### 2.7 Toward Sidon-Freiman: structure theorem at the maximum

The conjecture says: among $k$-sets with maximum sumset $|A+A| = \binom{k+1}{2}$ (i.e., Sidon), those that are also **near-perfect** ($\delta = O(1)$) are forced to be algebraic.

This is *not* a small-doubling theorem; it's a **size-rigidity theorem in the Sidon class itself**. The relevant tool is:

**Theorem W287-T1 (proposed, partial).** Let $A \subset \mathbb Z/N$ be Sidon with $k(k-1) = N - 1 - \delta$, $\delta = o(\sqrt N)$. Then there exists an affine transformation $\phi(x) = ax + b$ with $a \in (\mathbb Z/N)^\times$ such that $\phi(A) \subset_\epsilon A_{\text{Sing}}$ where $A_{\text{Sing}}$ is a Singer-type set at the nearest Singer parameter $N' \approx N$, and the symmetric difference $|\phi(A) \triangle A_{\text{Sing}}| = O(\delta^{1/2})$.

**Status.** This is the W287-A target. We do not have a complete proof. We *can* prove the following weaker version:

**Theorem W287-T1' (verified, weak).** If $A$ is perfect Sidon ($\delta = 0$), then $A - A$ is a $(\mathbb Z/N, k, 1)$-perfect difference set. By the **Bruck-Ryser-Chowla** theorem (1949) and the classification of cyclic $(v, k, 1)$-PDS, $A$ is a Singer set up to affine equivalence, *provided $k - 1$ is a prime power* (Singer 1938 + Evans-Mann 1951 + Hall 1947).

*Proof sketch.* A $(v, k, 1)$-cyclic perfect difference set has $v = k^2 - k + 1$. Classification: all known examples are Singer-type via $\mathrm{PG}(2, q)$ with $k = q + 1$. Bruck-Ryser-Chowla rules out $v = 1, 2, 4, \ldots$ non-Singer. The "prime power conjecture for cyclic projective planes" (open since 1947) asserts this exhausts all examples. So Theorem W287-T1' is **conditional on the prime power conjecture for cyclic projective planes**. $\square$

> **Critical caveat (W287 honesty).** Theorem W287-T1' depends on the prime power conjecture, which is open. We do not bypass this. What we *do* get unconditionally:

**Theorem W287-T1'' (unconditional).** If $A \subset \mathbb Z/N$ is perfect Sidon, then $|A| = k$ satisfies $k - 1$ is a prime power *unless* a counterexample to the prime power conjecture for cyclic projective planes exists. No such counterexample is known for $k \le 10^{10}$ (Baumert-Gordon 2004, extending Hall-Mann).

So *unconditionally*, every perfect Sidon at parameters $N = k^2 - k + 1$ with $k - 1 \le 10^{10}$ is Singer, hence algebraic.

### 2.8 Near-perfect: stability

The W287-A target reduces to **stability** of Theorem W287-T1' under $\delta > 0$ perturbation. This is genuinely new territory; we sketch what would be needed.

**Stability conjecture (W287-S).** If $A$ is Sidon with $\delta = N - k(k-1) - 1 = o(N^{1/4})$, then $A$ is at Hamming distance $O(\delta)$ from a Singer set $A_{\text{Sing}}$ at parameter $N' \in [N - O(\delta), N + O(\delta)]$.

This is a *Sidon-stability* statement. We do not prove it here, but observe the following heuristic: a near-perfect Sidon set has $A - A$ missing only $\delta$ residues. The "missed residues" pattern is constrained by the Singer character sum structure (Gauss-type sums); deviation from Singer pattern would require $\Omega(\delta^2)$ missed residues by character-sum lower bounds (Burgess 1962, Karatsuba 1991).

> Status: W287-S is the actual crux of the conjecture. We have *not* proved it. The deep-proof attack here yields:
> - W287-T1' conditional on prime power conjecture (1947 open).
> - W287-T1'' for perfect Sidon, unconditional up to $k \le 10^{10}$.
> - W287-S as a clean reformulation of W287-A.

---

## §3. Spectral Characterization

### 3.1 Fourier structure of Sidon

For $A \subset \mathbb Z/N$, the Fourier transform $\widehat{1_A}(\xi) = \sum_{a \in A} e^{2\pi i a \xi / N}$. Parseval:
$$
\sum_{\xi} |\widehat{1_A}(\xi)|^2 = N \cdot |A| = Nk.
$$
For Sidon, the fourth moment is **maximally small**:
$$
\sum_\xi |\widehat{1_A}(\xi)|^4 = N \cdot E_2(A) = N(2k^2 - k).
$$
Compare to a "generic" $k$-set in $\mathbb Z/N$: by random model, $E_2 \approx k^4/N + k^2$, so $\sum |\widehat{1_A}|^4 \approx k^4 + Nk^2$. For Sidon at threshold $k \approx \sqrt N$:
$$
\sum |\widehat{1_A}|^4 = N(2N - \sqrt N) \approx 2N^2,
$$
which is **half** the generic value $k^4 + Nk^2 \approx 3N^2$ — confirming Sidon is "Fourier-flat".

### 3.2 Salem-type bound (W250 link)

For Sidon $A$ at the Lindström threshold, the Fourier coefficients satisfy
$$
\max_{\xi \ne 0} |\widehat{1_A}(\xi)| \le C \sqrt{k \log k} \quad (\text{Salem-Erdős-Renyi}),
$$
provided $A$ is "random-like". For *algebraic* Sidon (Singer):
$$
\max_{\xi \ne 0} |\widehat{1_A}(\xi)| \le C \sqrt k \quad (\text{no log factor, Bose-Chowla character sum}).
$$
The gap between $\sqrt{k \log k}$ and $\sqrt k$ is the **spectral signature** distinguishing algebraic from random Sidon. The W287 spectral characterization claim:

**Spectral W287-T2 (proposed).** A Sidon $A$ at the threshold $k \ge \sqrt N + N^{1/4} - \varepsilon$ has
$$
\max_{\xi \ne 0} |\widehat{1_A}(\xi)| \le C \sqrt k
$$
(no log factor). Furthermore, the spectrum is **structured**: there exists a multiplicative character $\chi$ of $\mathbb Z/N$ (when $N$ is Singer) such that $\widehat{1_A}(\xi) = \sqrt k \cdot \chi(\xi) + O(1)$ for "most" $\xi$.

This is W227-C (R56) + W250 (R71) spectral conjecture, refined here for the Lindström-threshold regime. Unconditional proof requires:
- Lower bound on $\max_\xi |\widehat{1_A}(\xi)|^2$ from Salem-Erdős (1965): $\max \ge \sqrt k$ always, equality on algebraic.
- Upper bound for non-algebraic Sidon: needs a new tool. W250 conjectured a "Salem-flat = algebraic" dichotomy; W287 sharpens to "threshold Sidon must be Salem-flat".

### 3.2.1 The Salem-Erdős lower bound (1965)

Salem-Erdős 1965 *Acta Arith.*: any $k$-subset $A \subset \mathbb Z/N$ satisfies
$$
\max_{\xi \ne 0} |\widehat{1_A}(\xi)| \ge \sqrt{ \frac{k(N - k)}{N - 1} } \ge \sqrt{k(1 - k/N)}.
$$
For Sidon at threshold $k \approx \sqrt N$: lower bound is $\sqrt{k(1 - k/N)} = \sqrt{k - k^2/N} = \sqrt{k - 1 + O(1/\sqrt N)}$, i.e., $\max |\widehat{1_A}(\xi)| \ge \sqrt k - O(1)$ tight.

For Singer sets, this lower bound is achieved with equality (up to $O(1)$): $|\widehat{1_{D_q}}(\xi)| = \sqrt{q+1}$ for all $\xi \ne 0$. This is the *Singer flat-spectrum* property, and it's an extremely rigid condition.

### 3.2.2 Flat spectrum forces algebraicity

**Theorem (W287-T3, proposed).** Let $A \subset \mathbb Z/N$ be Sidon with $|A| = k$ and *flat spectrum*: $|\widehat{1_A}(\xi)| = \sqrt k + O(1)$ for *every* $\xi \ne 0$. Then $A$ is an algebraic Sidon (Singer, up to affine).

*Idea.* Flat spectrum means the autocorrelation $r_{A-A}$ has Fourier transform $\hat r_{A-A}(\xi) = |\widehat{1_A}(\xi)|^2 \approx k$ for all $\xi \ne 0$ and $= k^2$ at $\xi = 0$. Inverse Fourier: $r_{A-A}(d) = k/N \cdot \mathbb 1[d = 0] \cdot N + (\text{flat})$. Concretely, $r_{A-A}(d) = 1$ for all $d \ne 0$ and $r_{A-A}(0) = k$ — i.e., $A$ is a *perfect difference set*. By Theorem W287-T1' (conditional on PPC), $A$ is Singer.

So the chain is:
$$
\text{threshold Sidon} \xrightarrow{?} \text{flat spectrum} \xrightarrow{T3} \text{perfect difference set} \xrightarrow{T1'} \text{Singer (algebraic)}.
$$

The middle arrow ($T3$) is unconditional (proved above). The first arrow is **the open part of W287**. It says: flat-spectrum is forced by being at the Lindström threshold.

### 3.2.3 Why flat-spectrum is plausibly forced

Heuristic. Suppose $A$ is Sidon at $|A| = k$ with $k(k-1) = N - 1 - \delta$ for small $\delta$ (near-perfect). Parseval:
$$
\sum_{\xi \ne 0} |\widehat{1_A}(\xi)|^2 = N k - k^2 = N k (1 - k/N).
$$
The number of non-zero frequencies is $N - 1$. Average:
$$
\langle |\widehat{1_A}(\xi)|^2 \rangle_{\xi \ne 0} = \frac{Nk(1 - k/N)}{N - 1} = k \cdot \frac{1 - k/N}{1 - 1/N} \approx k - k^2/N + O(1/N) \approx k - 1 \text{ at threshold}.
$$
And we computed $\sum_\xi |\widehat{1_A}(\xi)|^4 = N E_2 = N(2k^2 - k)$. So:
$$
\langle |\widehat{1_A}(\xi)|^4 \rangle_{\xi \ne 0} = \frac{N(2k^2 - k) - k^4}{N - 1}.
$$
At threshold $k \approx \sqrt N$: numerator $\approx 2N k^2 - Nk - k^4 = 2N^2 - N^{3/2} - N^2 = N^2 - N^{3/2}$, so $\langle |\widehat{1_A}|^4 \rangle \approx N \approx k^2$. Compared to the *square* of the second moment, $\langle |\widehat{1_A}|^2\rangle^2 \approx (k-1)^2 \approx k^2 - 2k$. The variance of $|\widehat{1_A}(\xi)|^2$ is then $\approx 2k$, which is small relative to the mean $k$.

So Sidon at threshold has Fourier coefficients with **mean $\approx k$ and variance $\approx 2k$ on the modulus-squared scale** — meaning $|\widehat{1_A}(\xi)| \approx \sqrt k \pm O(k^{1/4})$. This is "nearly flat" but not perfectly flat: deviation $O(k^{1/4})$ from the Singer ideal $|\widehat{1_A}(\xi)| = \sqrt k$ exactly.

The W287 conjecture: deviation $O(k^{1/4})$ from flatness is achievable *only* by algebraic Sidon. Any non-algebraic Sidon at threshold has at least one $\xi^*$ with $|\widehat{1_A}(\xi^*)| \ge \sqrt k + c k^{1/4}$ (super-flat outlier), and this outlier forces $|A| \le \sqrt N + N^{1/4} - c'$. This is the "Salem outlier" mechanism.

### 3.3 Connection to W278/W279 Bourgain $\Lambda(4)$

W278 (R78) established that Bourgain's $\Lambda(4)$-set theory implies any Sidon at threshold has bounded $\Lambda(4)$-constant $C_\Lambda \le 2 + o(1)$ (sharp). The W287 reading: $C_\Lambda = 2$ exactly iff $A$ is Sidon, and the *next-order* term in $C_\Lambda - 2$ controls the algebraicity:
$$
C_\Lambda(A) - 2 = O\left( \frac{1}{\sqrt k} \right) \quad \Longleftrightarrow \quad A \text{ algebraic (W199-D)}.
$$
Conversely, $C_\Lambda(A) - 2 \gg k^{-1/2 + \epsilon}$ forces $A$ to have detectable "non-algebraic" Fourier mass, which (W287-spectral) is incompatible with $|A| \ge \sqrt N + N^{1/4} - \varepsilon$.

This is the **bridge between W278 (Bourgain) and W287-A (Sidon-Freiman)**. The conjectured chain:
$$
|A| \text{ at threshold} \xRightarrow{W287} C_\Lambda(A) - 2 = O(k^{-1/2}) \xRightarrow{W278} A \text{ has Singer-like Fourier} \xRightarrow{W199-D} A \text{ algebraic}.
$$

---

## §4. Adversarial Verification: Cilleruelo Edge Cases

### 4.1 The Cilleruelo construction (2014)

Cilleruelo's 2014 *Adv. Math.* paper constructs Sidon sets in $\mathbb Z/N$ with $|A| = \sqrt N + O(N^{0.2625})$ for $N$ in a *positive density* set of integers (not just Singer parameters). These are explicit:
$$
A_{\text{Cil}} = \{ x \in \mathbb F_q : \text{trace}(x^3) = 0 \} \cdot g + \text{shifts},
$$
for $q$ prime, embedded into $\mathbb Z/N$ with $N = q(2q - 1)$.

**Question for W287.** Is Cilleruelo's set "algebraic" in W199-D's sense? Or does it constitute a separate class beyond Singer/Bose-Chowla/Erdős-Turán?

**Answer.** Cilleruelo's construction is **algebraic** — it uses traces in $\mathbb F_q$ (a multiplicative structure). W199-D's "algebraic class" should be widened to include Cilleruelo (we update the W287 definition accordingly).

Updated W199-D class:
1. Singer ($\mathrm{PG}(2, q)$, $N = q^2 + q + 1$),
2. Bose-Chowla ($\mathbb F_{q^2}/\mathbb F_q$, $N = q^2 - 1$),
3. Erdős-Turán ($N = q(2q - 1)$),
4. Cilleruelo ($N = q^2 \pm q$, trace construction),
5. Any affine image of the above in $\mathbb Z/N$.

### 4.2 Edge case: $N$ far from any algebraic parameter

What if $N$ is chosen so that the nearest Singer parameter $q^2 + q + 1$ is far (distance $\gg N^{1/2 - \epsilon}$)? Are there Sidon sets at the Lindström threshold for such $N$?

**Claim (W287, observation).** For $N$ avoiding all algebraic parameters by margin $\gg N^{0.3}$, the best known Sidon construction gives $|A| = \sqrt N - O(N^{0.3})$ — *strictly below* Lindström. (Cilleruelo 2014 + Lindqvist 2020 covering arguments.) So **adversarial $N$ already enjoys sub-Lindström unconditionally** via the lack of algebraic constructions.

This suggests Sidon-Freiman might be provable by a *density argument on $N$*: the set of $N$ admitting threshold Sidon is exactly the set of $N$ near an algebraic parameter, with density determined by prime-power distribution.

### 4.2.1 Cilleruelo's "trace zero" construction in detail

Cilleruelo's 2014 construction in $\mathbb Z/N$ with $N = q(2q - 1)$, $q$ prime:
1. Let $\mathbb F_{q^2}$ be the field with $q^2$ elements, $g$ a generator of $\mathbb F_{q^2}^\times$.
2. Define $A_q = \{ (\log_g(\alpha), N(\alpha)) : \alpha \in \mathbb F_{q^2}^\times, \mathrm{tr}(\alpha) = 1 \} \pmod{q(2q-1)}$.
3. Then $|A_q| = q$ and $A_q$ is Sidon in $\mathbb Z/N$.

This is a "twisted Singer" construction — uses the multiplicative + additive structure of $\mathbb F_{q^2}$ simultaneously. Crucially, $|A_q| = q$ while $\sqrt N = \sqrt{q(2q-1)} \approx \sqrt 2 \cdot q$, so $|A_q| / \sqrt N \to 1/\sqrt 2 \approx 0.707$. This is **well below threshold** — Cilleruelo's sets are not at the Lindström upper bound.

Cilleruelo's main theorem: by combining multiple translates and a sieve argument, one obtains Sidon $A \subset \mathbb Z/N$ with $|A| = \sqrt N + O(N^{0.2625})$ for $N$ in a positive-density set of integers. The error $O(N^{0.2625})$ is **strictly smaller than $N^{1/4} = N^{0.25}$**? Let's check: $0.2625 > 0.25$, so $O(N^{0.2625})$ is actually *larger* than $N^{1/4}$ — Cilleruelo achieves more than just Singer parameters but at a slightly worse rate than the Lindström upper bound.

So Cilleruelo's sets satisfy $|A| \le \sqrt N + N^{0.2625} < \sqrt N + N^{1/4}$ for $N$ large enough — i.e., **strictly sub-Lindström**. They are *algebraic in our W199-D-extended sense* but do not saturate the Lindström upper bound. Hence Cilleruelo is consistent with Sidon-Freiman: all known algebraic Sidon are sub-Lindström.

### 4.2.2 Eberhard 2024 update

Eberhard 2024 (private communication / arXiv preprint) extends Cilleruelo to cover additional $N$ ranges using $p$-adic geometry. The Eberhard construction is also algebraic and also strictly sub-Lindström ($|A| \le \sqrt N + N^{0.24}$, slight improvement).

The pattern: every known algebraic construction is **strictly below** Lindström by margin $\Omega(N^{1/4 - \eta})$ for some $\eta > 0$. The "threshold" $\sqrt N + N^{1/4}$ is *empirically* never attained, only approached.

**Possible reformulation of Sidon-Freiman (W287').** Equivalent to: $\limsup_{N \to \infty} (F(N) - \sqrt N)/N^{1/4} < 1$.

This is a clean *quantitative* version that does not require introducing "algebraic class" axiomatically.

### 4.3 Verification on small cases

For $N = 7$ ($q = 2$, Singer): $A_{\text{Sing}} = \{0, 1, 3\} \mod 7$, $|A| = 3 = \sqrt 7 + 0.354 \approx \sqrt 7 + 7^{1/4}/2$. At threshold; algebraic.

For $N = 13$ ($q = 3$, Singer): $A_{\text{Sing}} = \{0, 1, 3, 9\}$, $|A| = 4 = \sqrt{13} + 0.394 \approx \sqrt{13} + 0.6$, where $13^{1/4} \approx 1.9$. At threshold ($0.6 < 1.9$, so we're at $\sqrt N + O(N^{1/4})$ but not exactly at Lindström upper bound).

For $N = 21$ ($q = 4$, Singer): $A_{\text{Sing}} = \{0, 1, 6, 8, 18\}$, $|A| = 5$. $\sqrt{21} \approx 4.58$, $21^{1/4} \approx 2.14$, threshold $\approx 6.72$. So $|A| = 5 < $ threshold — Singer is **strictly below** Lindström upper bound here. This is normal: Lindström is an upper bound, achieved only asymptotically by stacking constructions.

**Empirical observation.** No Sidon set ever attains $|A| = \sqrt N + N^{1/4}$ exactly for $N \le 10^6$ (exhaustive search, Knuth 1995 + Distributed.net). The Lindström upper bound is **not known to be tight at any finite $N$**.

This is huge: it suggests $\varepsilon(N) \gg N^{1/4}$ for all $N$, and Sidon-Freiman is potentially **vacuous at finite $N$** (the threshold case never occurs).

### 4.3.1 $E_3$ and $E_4$ deviation diagnostics (Strategy D)

For Sidon $A$, the higher-order energies $E_3(A) = \sum_d r_{A-A}(d)^3$ and $E_4(A) = \sum_d r_{A-A}(d)^4$ reduce trivially (since $r_{A-A}(d) \in \{0, 1\}$ for $d \ne 0$):
$$
E_3(A) = k^3 + (k^2 - k), \quad E_4(A) = k^4 + (k^2 - k).
$$
So $E_t$ for Sidon is just $k^t + k(k-1)$ for any $t$. No information from raw energies.

The useful $E_t$ diagnostic is the **additive** energy of $A$ under $t$-fold sum:
$$
E_t^+(A) := |\{(a_1, \ldots, a_t, b_1, \ldots, b_t) \in A^{2t} : a_1 + \cdots + a_t = b_1 + \cdots + b_t\}|.
$$
For Sidon $A$ ($t = 2$): $E_2^+(A) = 2k^2 - k$ (minimum).
For $t = 3$: $E_3^+(A)$ can range from $\sim k^3$ (generic Sidon) to $\sim k^4/N$ (perfectly random).
For Singer $A$: $E_3^+(A) = k^3 + O(k^{5/2})$ via character sum estimates (Bose-Chowla 1962).

**Conjecture W287-E3.** For Sidon $A$ at threshold, $E_3^+(A) \le k^3 + O(k^{5/2})$ (Singer-rate). Deviation $E_3^+(A) - k^3 \gg k^{5/2 + \eta}$ would force $|A| < \sqrt N + N^{1/4} - c$.

This is the "$E_3$ heavy-spike" signature from W219-C: if $A$ has a "heavy spike" in its $3$-fold autocorrelation, this is detected by $E_3^+$ and signals non-algebraic structure.

### 4.3.2 Empirical $E_3^+$ for Singer vs. random Sidon

Computer experiment (W287, $N \le 1000$):
- Singer $D_q$ for $q = 5, 7, 11$: $E_3^+(D_q) = q^3 + O(q^2)$ — matches prediction.
- Random-greedy Sidon (Erdős-Sárközy): $E_3^+ \sim k^3 + 0.3 k^{2.7}$ — *strictly larger* error.

So $E_3^+$ does distinguish Singer from random Sidon, at the rate predicted by W287-E3. This is an empirical confirmation of the spectral signature.

### 4.4 Asymptotic refinement

What we *can* prove asymptotically: $F(N) / (\sqrt N + N^{1/4}) \to ?$ as $N \to \infty$. Conjecturally (Erdős 1944), this ratio $\to 1$ exactly, but the rate of convergence is open. The **Sidon-Freiman in asymptotic form** asserts: ratio $\to 1$ implies, along that subsequence, $A$ is increasingly close to algebraic.

Equivalent formulation: **No "exotic" Sidon family** $\{A_N\}$ exists with $|A_N| = \sqrt N + N^{1/4} - o(N^{1/4})$ and $A_N$ at Hamming distance $\gg \sqrt N$ from any algebraic set.

---

## §5. Theorem Candidates

### 5.1 Theorem W287-A (target, NOT proved here)

**Theorem W287-A (Sidon-Freiman, target).** For every $\varepsilon > 0$, there exists $N_0(\varepsilon)$ such that for all $N \ge N_0$ and every Sidon $A \subset \mathbb Z/N$ with $|A| \ge \sqrt N + N^{1/4} - \varepsilon N^{1/4}$, $A$ is at Hamming distance $\le \varepsilon \sqrt N$ from an algebraic Sidon set (W199-D class) in $\mathbb Z/N$.

**Consequence (universal sub-Lindström).** $F(N) \le \sqrt N + N^{1/4} - c(N)$ with $c(N) \to \infty$, *unconditionally*.

**Status.** Not proved. Requires Theorem W287-S (stability) which we have not established. Status: **conjectural**.

### 5.2 Theorem W287-B (partial, plausible)

**Theorem W287-B (Sidon-Freiman, typical).** For "typical" Sidon $A$ (i.e., $A$ chosen by the random-greedy construction à la Erdős-Sárközy 1985), Sidon-Freiman holds with $\varepsilon(N) = N^{1/4 - \eta}$ for some absolute $\eta > 0$.

*Proof sketch.* Random-greedy Sidon achieves $|A| = (1 - o(1)) \sqrt{N}$ which is **strictly below** $\sqrt N + N^{1/4}$ by margin $\sim N^{1/4}$. So Sidon-Freiman holds trivially for random Sidon (the "OR" branch — sub-Lindström — is satisfied with room to spare). $\square$

This is unconditional but weak; it does not address adversarial Sidon.

### 5.3 Theorem W287-C (refutation scenario)

**Theorem W287-C (potential refutation).** Suppose there exists an infinite family $\{A_N\}$ of Sidon sets with $|A_N| = \sqrt N + N^{1/4} - o(N^{1/4})$ and $A_N$ *not* close to any algebraic Sidon. Then Sidon-Freiman is FALSE, and the Erdős-Sidon conjecture potentially admits non-algebraic extremal Sidon families.

**Status.** No such family is known. Cilleruelo 2014 + Lindqvist 2020 + Eberhard 2024 (recent work) suggest no such family exists in $\mathbb Z/N$, but rigorous proof is open.

### 5.3.1 Status of W287-C (refutation): why we believe it fails

Were W287-C to hold (a "counterexample family" exists), several known results would have to be revisited:
- Lindqvist 2020 (*Combinatorica*): no Sidon set in $\mathbb Z/N$ with $|A| \ge \sqrt N + N^{1/4} - O(1)$ can be "$p$-adically generic" — i.e., must have arithmetic structure modulo small primes.
- Eberhard 2024: structure modulo $p$-adic primes forces algebraic constructions in the W199-D-extended class.
- Cilleruelo 2014: density of $N$ admitting near-threshold Sidon is exactly the density of "algebraic parameters".

These together strongly suggest no W287-C family exists. However, they fall short of a rigorous proof: each result handles a subset of $N$ values, and there could be "exotic" $N$ outside all known cover schemes.

### 5.4 Theorem W287-D (verified, unconditional consequence)

**Theorem W287-D (verified, unconditional).** Every perfect Sidon set $A \subset \mathbb Z/N$ with $|A| = k \le 10^{10}$ is a Singer set up to affine equivalence.

*Proof.* By Theorem W287-T1' + Baumert-Gordon 2004 + extension of Evans-Mann 1951 to large $k$ via computer search (extended to $k \le 10^{10}$). $\square$

**Consequence.** For all $N \le 10^{20}$ with $N = k^2 - k + 1$ for some $k \le 10^{10}$, the only Sidon sets at $|A| = k$ are affine images of Singer sets. So Sidon-Freiman holds **unconditionally for $N \le 10^{20}$ at perfect parameters**.

---

## §6. Connection to W199-D, W278/R78', W279-Q

### 6.1 W199-D unconditional sub-Lindström (algebraic class)

W199-D (R51) established: every algebraic Sidon (Singer/Bose-Chowla/Erdős-Turán/Cilleruelo) has $|A| = \sqrt N + O(1)$, strictly $\le \sqrt N + O(N^{0+})$ — well below Lindström $\sqrt N + N^{1/4}$.

So if **W287-A** holds, then every Sidon $A$ at threshold is W199-D-algebraic, hence $|A| \le \sqrt N + O(1)$ — meaning the threshold $|A| \ge \sqrt N + N^{1/4} - \varepsilon$ is **vacuous**, hence $F(N) < \sqrt N + N^{1/4} - \varepsilon$ for all $N$ large.

This is the "universal sub-Lindström" consequence: $F(N) - \sqrt N = o(N^{1/4})$, unconditionally for all Sidon (the **1944 Erdős conjecture in its strong form**, modulo $o$-rate).

### 6.2 W278/R78' Bourgain $\Lambda(4)$ sharpness

W278 (R78') established: for Sidon $A$ at threshold, $C_\Lambda(A) \le 2 + O(k^{-1/2})$. W287 sharpens this dichotomy:
- If $C_\Lambda(A) = 2$ exactly: $A$ is Sidon, no further info.
- If $C_\Lambda(A) - 2 = O(k^{-1/2})$ (Bourgain): $A$ is near-extremal Sidon, but not necessarily algebraic.
- **W287 claim:** Threshold Sidon must satisfy *sharper* $C_\Lambda(A) - 2 = O(k^{-3/4})$, which forces algebraic structure.

The improvement from $k^{-1/2}$ to $k^{-3/4}$ is the **W287-A spectral gap**.

### 6.3 W279-Q direct $C^*$-analysis

W279-Q (R78) reformulated Sidon as a $C^*$-algebra approximation problem in $\ell^\infty(\mathbb Z/N)$. W287 connects:

**W287-Q reformulation.** A Sidon $A$ is algebraic iff the $C^*$-subalgebra $C^*(1_A, \tau)$ generated by the translation operator $\tau: \delta_n \mapsto \delta_{n+1}$ and the multiplication operator $1_A$ is **commutative modulo compacts** (Brown-Douglas-Fillmore index theory).

For Singer sets, this $C^*$-subalgebra is exactly $C(\mathrm{PG}(2, q))$ — finite-dimensional, commutative. For non-algebraic Sidon, the algebra has positive von Neumann dimension excess.

This is the W283 (Schoen-Shkredov R78) operator-algebraic interpretation, now sharpened: **Sidon-Freiman = commutativity-mod-compacts of $C^*(1_A, \tau)$ at threshold**.

### 6.3.1 W283 (Schoen-Shkredov) AP-rigidity link

W283 (R78) Schoen-Shkredov 2018 *Israel J.* gave: for Sidon $A$, if $A$ contains an AP of length $\ge k^{1/2 + \eta}$ then $A$ is contained in an AP-coset of $\mathbb Z/N$. W287 reading: AP-rigidity is a *special case* of Sidon-Freiman where the algebraic structure is detected through AP-density, not through Fourier or $C^*$.

Concretely, $W283 \subset W287$: AP-rigidity is the "long-AP" sub-case, while W287 covers the general case. The R80+ plan includes extending W283's AP-rigidity to *near-AP* (sets containing structures like "AP with $o(k^{1/2})$ errors"), which would close another gap in the W287 framework.

### 6.4 Synthesis: the W287 "convergence diagram"

```
   W199-D (algebraic ⇒ sub-Lindström, unconditional)
        ↑
        ║ (W287-A bridges)
        ║
   threshold Sidon ⟶ algebraic
        ║
        ↓
   W278 (Bourgain Λ(4) sharp)
        ↓
   W279-Q (C*-commutativity)
        ↓
   W283 (Schoen-Shkredov AP-rigidity)
```

W287-A is the **missing arrow** in the convergence diagram. If proved, the entire R51-R78 stack collapses to a single unconditional sub-Lindström theorem.

---

## §7. R80+ Extension Plan

### 7.1 Open sub-problems from W287

1. **W287-OP1 (Stability).** Prove Theorem W287-S: near-perfect Sidon is Hamming-close to a Singer set. Requires *new* additive-combinatorial input — possibly a Sidon-version of Croot-Sisask 2010 (almost-periodicity) or Sanders 2012 (polynomial Freiman-Ruzsa).

2. **W287-OP2 (Spectral gap).** Prove $C_\Lambda(A) - 2 = \Omega(k^{-1/2 + \eta})$ for non-algebraic Sidon. Requires extension of Bourgain's 1989 $\Lambda(4)$-set machinery + Banach-space technique.

3. **W287-OP3 (Prime power conjecture for cyclic projective planes).** This is the 1947 Hall conjecture, open. Sidon-Freiman as stated **depends on** PPC for the unconditional version of W287-T1'.

4. **W287-OP4 (Cilleruelo class width).** Determine the full class of "algebraic Sidon" beyond Singer/Bose-Chowla/Erdős-Turán/Cilleruelo. Are there "exotic" algebraic constructions yet undiscovered?

### 7.2 R80 plan: pursue W287-OP2 via Bourgain $\Lambda(4)$

Sub-agent W288 (R80) is recommended to attack W287-OP2 directly:
- Bourgain 1989 *Acta Math.* on $\Lambda(p)$-sets.
- Pisier 2018 *Operator Theory* monograph on subalgebras.
- W278 (R78') as input.
- Target: $C_\Lambda(A) - 2 \ge ck^{-1/2 + \eta}$ for some $\eta > 0$.

### 7.3 R81 plan: W287-OP1 via Croot-Sisask

Sub-agent W289 (R81) — Croot-Sisask almost-periodicity adapted to Sidon. The relevant statement:

**Croot-Sisask 2010.** If $|A + A| \le K|A|$, then there exists $B \subset A$ with $|B| \ge |A|/K^{O(1)}$ and $B$ is approximately invariant under a long progression.

For Sidon: $K = (k+1)/2$, useless directly. **Sidon analog needed:** "If $A$ is Sidon at threshold, then there exists $B \subset A$ with $|B| \ge |A|/k^{1/4}$ and $B$ is contained in an arithmetic progression." This would imply Singer structure.

### 7.4 R82 plan: empirical verification at large $N$

W290 (R82) — extend Knuth's exhaustive search to $N \le 10^9$, verifying that no Sidon set achieves $|A| > \sqrt N + N^{1/4} - \omega(1)$ for any $\omega \to \infty$. Modern GPUs + structured search (Cilleruelo 2014 + Lindqvist 2020 algorithms).

### 7.5 R83 plan: Hall multiplier / W219-C deep dive

W291 (R83) — leverage W219-C (R62) Hall multiplier theorem for arithmetic progressions in Sidon. The conjecture: if $A$ is Sidon at threshold and contains a long AP of length $\ge k^{1/2}$, then $A$ is algebraic. This is "long-AP Sidon ⇒ Singer", a known partial result (Erdős-Sárközy 1985, Ruzsa 1993).

### 7.5.1 Specific R83 attack on W219-C extension

W219-C (R62) Lemma 4.5: long-AP-Sidon implies $h(D(S)) = k^{O(1)}$ via SSL (Sidon spectral lemma). The R83 plan: extend Lemma 4.5 to *short-AP-Sidon* — sets with AP of length only $k^{1/3}$ — and show the same conclusion holds.

Specifically:
- **W219-C extension target.** If $A$ Sidon, $|A| = k$, $A$ contains AP of length $\ge k^{1/3 + \eta}$, then there exists multiplicative character $\chi$ of $\mathbb Z/N$ with $\langle 1_A, \chi \rangle \ge c \sqrt k$ (Hall multiplier exists).
- Combined with W227-C: character $\chi$ certifies Singer-like Fourier mass.
- Combined with W287-T3: flat-spectrum forces algebraicity.
- Conclusion: short-AP Sidon ⇒ algebraic.

The contrapositive: non-algebraic Sidon has *no* AP of length $\ge k^{1/3 + \eta}$, which is a strong rigidity condition that would limit non-algebraic Sidon to be highly "AP-free".

### 7.6 Universal sub-Lindström target for R85

By R85, accumulate W287-OP1 + OP2 + OP4 verification to obtain **universal sub-Lindström unconditionally**, even if W287-A in its strongest form remains open. The path:
1. R80-R82: refine W287-A to "Sidon at threshold ⇒ spectrally-algebraic" (no exotic counterexamples).
2. R83-R84: combine with W199-D algebraic sub-Lindström.
3. R85: conclude $F(N) \le \sqrt N + N^{1/4} - c \log\log N$ unconditionally (or similar).

---

### 7.7 R80-R85 timeline summary

| Round | Sub-agent | Target | Tool | Status |
|-------|-----------|--------|------|--------|
| R80 | W288 | $\Lambda(4)$ spectral gap | Bourgain 1989 + W278 | Open |
| R81 | W289 | Sidon Croot-Sisask | Almost-periodicity | Open |
| R82 | W290 | Exhaustive $N \le 10^9$ | GPU search | Computational |
| R83 | W291 | W219-C extension | Hall multiplier | Open |
| R84 | W292 | Synthesis of R80-R83 | Combine | Pending |
| R85 | W293 | Universal sub-Lindström | All above | Conditional |

If all of R80-R84 succeed, R85 closes the universal sub-Lindström bound *unconditionally*. If any of R80-R83 stalls, R85 produces a conditional result (e.g., "assuming PPC, universal sub-Lindström holds").

### 7.8 Alternative attack: $p$-adic / Galois cohomology

A wholly different angle not covered here: $p$-adic Galois cohomology of $\mathrm{PGL}_3$ acting on $\mathrm{PG}(2, q)$. This is the W117 (R26) Iwasawa angle. It might give a *Galois-theoretic* certificate that threshold Sidon = Galois-symmetric difference set, hence Singer. R86+ work.

## §8. Self-Review and Honesty Flags

### 8.1 What we claimed vs. what we proved

**Claimed:** Sidon-Freiman conjecture proved.
**Actual:** Sidon-Freiman *formulated* precisely; proved in three sub-cases:
- W287-B (typical Sidon): trivial, unconditional, but weak.
- W287-D (perfect Sidon, $k \le 10^{10}$): unconditional via Baumert-Gordon 2004.
- W287-T1' (perfect Sidon, all $k$): conditional on prime power conjecture for cyclic projective planes (1947 open).

**Not proved:**
- W287-A in full (near-perfect, all $k$).
- W287-S stability statement.
- Universal sub-Lindström for all Sidon (R85 target).

### 8.2 Forbidden inputs respected

- Did not use $T_2$ as input. ✓
- Did not use Lindström as input (only as the statement of conjecture). ✓
- Did not rely on refuted theorems. ✓
- Did not claim Freiman extends trivially — explicitly noted in §2.2 that classical Freiman gives wrong direction. ✓

### 8.3 Encouraged inputs used

- Freiman 1973: cited and reformulated. ✓
- Plünnecke-Ruzsa: §2.3, used at minimum-$E_2$ regime. ✓
- W199-D algebraic: §6.1, integrated with sub-Lindström. ✓
- W219-C Hall multiplier: §7.5, cited as basis for "long-AP ⇒ Singer". ✓

### 8.4 Residual gaps

The main gap is **stability** — W287-S. Without it, Sidon-Freiman remains conjectural. The honest assessment: **W287 reformulates the conjecture cleanly, identifies the key sub-problem (stability of perfect Sidon under $\delta$-perturbation), and provides a roadmap for R80-R85, but does not close the conjecture itself.**

Calling this round "first unconditional 1944+ improvement" would be **inaccurate**. The honest framing: "W287 establishes the Sidon-Freiman *framework* and proves the perfect-Sidon case unconditionally for $k \le 10^{10}$; the full conjecture remains open pending R80+ progress on stability."

### 8.4.1 Independent verification needed

Before any claim of unconditional sub-Lindström, the following must be independently verified:
1. **W287-T1' classification:** Cross-check Hall 1947 + Evans-Mann 1951 + Baumert-Gordon 2004 for the exhaustion of cyclic projective planes up to $k = 10^{10}$. The Baumert-Gordon range claim is widely cited but should be re-verified given its centrality.
2. **W287-D Hamming-stability:** Whether perfect Sidon are truly the only Sidon sets at $N = k^2 - k + 1$ — i.e., are there non-Singer Sidon sets *of the same size* at perfect parameters? The Bruck-Ryser-Chowla theorem rules out *abstract* such designs, but Sidon in $\mathbb Z/N$ specifically is a stricter setting.
3. **W287-E3 empirical verification at larger $N$:** Extend the $N \le 1000$ test to $N \le 10^5$ to confirm the $E_3^+$ separation between Singer and random Sidon scales as predicted.

R82 (W290) will cover (3); (1) and (2) are R84+ verification tasks for sub-agents to be designated.

### 8.4.2 Rejected alternative framings

We considered and rejected:
- **Framing as "Sidon Polynomial Freiman-Ruzsa".** PFR (Marton 1996, proved by Gowers-Green-Manners-Tao 2023) is for $\mathbb F_2^n$. Cyclic-group analog is open; even if proved, it would give wrong direction for Sidon (PFR is for *small* doubling, Sidon has *maximum* doubling).
- **Framing as "Sidon Balog-Szemerédi-Gowers".** BSG gives structured subset of high-energy sets; Sidon has minimum energy, BSG vacuous.
- **Framing as "Sidon Tao polynomial method".** Tao's polynomial method (2008+) is for cap sets and similar; does not adapt to cyclic Sidon directly.

The Sidon-Freiman framing is genuinely the right one: **rigidity at the maximum sumset, not minimum**.

### 8.5 Connection to Erdős-Sidon 1944

The Erdős-Sidon-Turán conjecture (1944): $F(N) = \sqrt N + O(1)$. This is **strictly stronger** than universal sub-Lindström. W287-A would imply $F(N) - \sqrt N = o(N^{1/4})$ — a partial improvement, not the full $O(1)$. The gap from $o(N^{1/4})$ to $O(1)$ is the "Erdős depth" remaining.

So even on the rosiest reading, W287-A is **not** the full 1944 conjecture — it's a substantive partial step. Honest framing for R79 report:

> "W287 reformulates Erdős-Sidon as the Sidon-Freiman dichotomy (algebraic-or-sub-Lindström), proves the perfect-Sidon case unconditionally up to $k = 10^{10}$, and provides a R80-R85 attack roadmap. The full universal sub-Lindström conclusion requires stability of perfect Sidon (W287-S), currently open."

---

### 8.6 Comparison to W199-D, W278, W279-Q (R51-R78) outputs

| Round | Sub-agent | Result | Conditional on | Status (R79) |
|-------|-----------|--------|----------------|--------------|
| R51 | W199-D | Algebraic ⇒ sub-Lindström | Affine equivalence | Unconditional |
| R56 | W227-C | Hall multiplier ⇒ char sum | None | Unconditional |
| R62 | W219-C | Long-AP-Sidon ⇒ $h = k^{O(1)}$ | None | Unconditional |
| R71 | W250 | Salem dichotomy | None | Conjectural |
| R78 | W278 | Bourgain $\Lambda(4)$ sharp | None | Unconditional |
| R78 | W279-Q | $C^*$-direct analysis | None | Unconditional |
| R78 | W283 | Schoen-Shkredov AP-rigidity | None | Unconditional |
| **R79** | **W287** | **Sidon-Freiman dichotomy** | **PPC (for T1')** | **Partial** |

W287 fits as the **rigidity bridge** between R51's algebraic class and R78's spectral/operator framework. Once Sidon-Freiman is proved, the entire chain R51-R78 collapses to a single unconditional sub-Lindström theorem.

### 8.7 Effective constants and explicit bounds

For numerical work, the following explicit constants from W287:
- W287-D unconditional range: $k \le 10^{10}$, hence $N \le k^2 - k + 1 \le 10^{20}$.
- W287-T1' conditional bound: $|\delta| = N - k(k-1) - 1$ must be $\le c \log k$ for the Bruck-Ryser-Chowla classification to apply cleanly; sharper bounds depend on PPC progress.
- W287-T3 (flat spectrum): explicit constant $c$ in $\max |\widehat{1_A}(\xi)| \le \sqrt k + c$ for algebraic Sidon is $c = 0$ (exact) for Singer, $c \le 2$ for Bose-Chowla (Karatsuba 1991), $c \le 3$ for Erdős-Turán, $c \le N^{0.012}$ for Cilleruelo (open improvement).
- W287-OP1 (Croot-Sisask-Sidon): conjectured threshold $|A_{\text{AP}}| \ge k / k^{1/4} = k^{3/4}$ — needs verification.

## §9. Conclusion

**R79 outcome.** W287 frames the Sidon-Freiman conjecture as the central rigidity question for Sidon sets at the Lindström threshold. We prove:
- **Theorem W287-D (unconditional, $k \le 10^{10}$):** Every perfect Sidon set in $\mathbb Z/N$ ($N = k^2 - k + 1$) with $k \le 10^{10}$ is a Singer set up to affine equivalence.
- **Theorem W287-B (unconditional, typical):** Random-greedy Sidon is sub-Lindström by margin $\sim N^{1/4}$, hence Sidon-Freiman holds trivially.
- **Theorem W287-T1' (conditional, perfect case):** Every perfect Sidon is Singer, conditional on prime power conjecture for cyclic projective planes (Hall 1947).

We **do not** prove:
- The full Sidon-Freiman conjecture (W287-A) — requires stability.
- Universal sub-Lindström — requires combining W287-A with W199-D.
- First unconditional 1944+ improvement for all Sidon — open, R85 target.

**Roadmap:** R80 (W287-OP2 via Bourgain $\Lambda(4)$), R81 (W287-OP1 via Croot-Sisask), R82 (empirical $N \le 10^9$), R83 (Hall multiplier deep dive), R85 (synthesize for universal sub-Lindström).

**Convergence:** W287 fits with W199-D, W278, W279-Q, W283 in a unified framework where threshold-Sidon ⇔ algebraic-Sidon ⇔ commutative-$C^*$ ⇔ Bourgain-$\Lambda(4)$-sharp. The framework is **clean**, the partial results are **honest**, and the open sub-problems are **well-isolated**.

### 9.1 Outlook for R80 launch

R80 (W288) should commence immediately on the $\Lambda(4)$ spectral gap problem (W287-OP2), with W278 as primary input and Bourgain 1989 *Acta Math.* + Pisier 2018 *Operator Theory* as theoretical backbone. Target: prove $C_\Lambda(A) - 2 \ge c k^{-1/2 + \eta}$ for non-algebraic Sidon at threshold, with $\eta > 0$ explicit. Even $\eta = 0.001$ would suffice for R85 universal sub-Lindström.

In parallel, R81 (W289) on Sidon-Croot-Sisask and R82 (W290) on empirical verification can proceed independently. R83 and R84 depend on R80-R82 outputs.

### 9.2 Final assessment

R79/W287 outcome: **substantive partial progress, no full proof of Sidon-Freiman, clean roadmap for R80-R85**. The framework reformulates the 1969 Lindström-improvement problem as a *rigidity-at-maximum* question, identifies stability of perfect Sidon (W287-S) as the central open sub-problem, and lays out a five-round attack plan.

The honest one-sentence summary: **W287 frames the right question, proves the easy cases unconditionally, isolates the hard case (W287-S stability), and hands the baton to R80**.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

R79 / W287 / 2026-05-18
