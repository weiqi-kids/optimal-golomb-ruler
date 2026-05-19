# W354 — Literature Check: Integer $2^k$-Cube Count on Sidon Sets

**CΛ / Lightman Chang**
Round R95, Erdős-Sidon Attack Campaign
Date: 2026-05-19

---

## §1. Mission and method

### 1.1 The exact claim being checked

W352 (Theorem 1.1) asserts:

> For every integer Sidon set $S \subset \mathbb{Z}$ with $|S| = n$ and every $k \ge 1$,
> the **integer $2^k$-cube count**
> $$ T_k(S) \;:=\; \#\{(x; h_1, \dots, h_k) \in \mathbb{Z}^{k+1} : x + \omega\cdot h \in S \text{ for every } \omega \in \{0,1\}^k\} $$
> equals
> $$ T_k(S) \;=\; n + k \cdot n(n-1) \;=\; n\bigl(k(n-1) + 1\bigr). $$

In words: every Sidon set of cardinality $n$ has the **same** integer Gowers
$U^k$-cube count, depending only on $n$ — not on the arithmetic structure of
$S$, not on its autocorrelation $r_{S-S}$, and not on $k$ in any non-trivial
way beyond the explicit linear dependence.

Numerical sanity:
- $k=1$: $T_1(S) = n + n(n-1) = n^2$. ✓ (Just $\#\{(x, h) : x, x+h \in S\} = |S|^2$.)
- $k=2$: $T_2(S) = n + 2n(n-1) = n(2n-1) = 2n^2 - n$. ✓ (Classical additive
  energy $E(S,S) = 2n^2 - n$ for a Sidon set, in every additive
  combinatorics textbook.)
- $k=3,4,\ldots$: $T_k(S)$ grows **linearly** in $k$ — extremely small
  compared to $n^{k+1}$ baseline.

W352 verified the formula on six Sidon sets at four values of $k$ ($24/24$
exact matches).

### 1.2 What "novel" means here

The $k=2$ case ($T_2 = n(2n-1)$, equivalent to "additive energy of a Sidon
set is $2n^2-n$") is **classical folklore**, due ultimately to Sidon's 1932
paper and tucked into every modern treatment (Tao-Vu, Kowalski, etc.).

The question is whether the **higher** $k \ge 3$ cases are written down
explicitly anywhere — either as a stand-alone formula
$T_k = n + k\cdot n(n-1)$, or as a corollary in disguise, or as an exercise
in a textbook.

A subtle point: there is a **different** $T_k(A)$ used by Shkredov and the
additive-combinatorics community, namely
$$ T_k^{\text{Shk}}(A) \;:=\; \#\{(a_1, \ldots, a_k, a_1', \ldots, a_k') : a_1 + \cdots + a_k = a_1' + \cdots + a_k'\}. $$
This is **NOT** the same as W352's $T_k$: Shkredov's counts $k$-fold sum
collisions (related to $\|f\|_{\ell^{2k}}^{2k}$ of $\widehat{1_A}$), whereas
W352's counts $2^k$-cubes ($\|f\|_{U^k}^{2^k}$, a Gowers-norm quantity).
For $k=2$ both reduce to additive energy, but they diverge for $k \ge 3$.
The literature check must distinguish these notations carefully — and a
"naive" search for "$T_k$ Sidon" returns hits on Shkredov's quantity, not
W352's.

### 1.3 Sources surveyed

| # | Source | Year | Access |
|---|--------|------|--------|
| 1 | Tao-Vu, "Additive Combinatorics", Cambridge UP | 2006 | PDF extracted, §11.1 read in full |
| 2 | O'Bryant, "Complete annotated bibliography of work related to Sidon sequences", arXiv:math/0407117 | 2004 | PDF extracted, full survey scanned |
| 3 | Bloom-Sisask, "Breaking the logarithmic barrier in Roth's theorem", arXiv:2007.03528 | 2020 | Abstract + introduction read |
| 4 | Ortega-Prendiville, "Extremal Sidon sets are Fourier uniform", arXiv:2110.13447 | 2021 | PDF extracted, full paper scanned |
| 5 | Shkredov, "On an application of higher energies to Sidon sets", arXiv:2103.14670 | 2021 | PDF extracted, $T_k$ definition examined |
| 6 | Shkredov, "Energies and structure of additive sets", arXiv:1405.3132 | 2014 | PDF extracted, $T_k$ + cube definitions read |
| 7 | Kowalski, "Introduction to Additive Combinatorics" (ETHZ lecture notes) | 2025 | PDF extracted, §2.3 (Sidon) + §4.4 (Gowers) read |
| 8 | Eberhard-Manners, "The apparent structure of dense Sidon sets" | 2023 | PDF extracted, full paper scanned |
| 9 | Ben Green, "100 Open Problems" | 2024 | PDF extracted, Sidon and Gowers sections scanned |
| 10 | Gowers's 2012 blog post "What are dense Sidon subsets of $\{1,\ldots,n\}$ like?" | 2012 | Fetched + summarized |
| 11 | Tao's 2021 blog post on $U^3$ inverse theorem | 2021 | Searched |
| 12 | Classical sources: Sidon 1932, Erdős-Turán 1941, Singer 1938, Bose-Chowla 1962, Lindström 1969 | various | Standard references; no Gowers content in the era |

### 1.4 Method

For each source: (i) targeted keyword search using `grep` on extracted
text, (ii) read every paragraph mentioning "Sidon" or "$T_k$" or "cube" or
"$U^d$" or "$U^k$" or "parallelepiped", (iii) note the verbatim definition
used, (iv) check whether the **explicit closed form**
$T_k = n + k\cdot n(n-1)$ for $k \ge 3$ appears.

Quotation policy: where the source's content is decisive, the exact
formula or theorem statement is reproduced inline.

---

## §2. Source-by-source report

### 2.1 Tao-Vu, *Additive Combinatorics* (Cambridge UP 2006)

**Sections examined:** §1.7.1 ($B_h$ sets), §2.2 (Sidon sets, brief),
§4.5 ($\Lambda(p)$ constants, $B_h[g]$ sets, dissociated sets — main
treatment), §6.2.3 (Sidon sets, density), §11.1 (Gowers uniformity norms).

**Definition 11.2** (verbatim, p.418):
> Let $f : Z \to \mathbb{C}$ and $d \ge 1$. Then the Gowers uniformity
> norm $\|f\|_{U^d(Z)}$ of order $d$ is defined recursively by
> $\|f\|_{U^1(Z)} := |\mathbb{E}_Z(f)|$;
> $\|f\|_{U^{d+1}(Z)} := \bigl(\mathbb{E}_{h \in Z} \|T^h f \cdot \overline{f}\|_{U^d(Z)}^{2^d}\bigr)^{1/2^{d+1}}$.

**Equation (11.1)** (p.418):
$$ \|f\|_{U^d(Z)} = \Bigl(\mathbb{E}_{x, h_1, \ldots, h_d \in Z} \prod_{\omega \in \{0,1\}^d} C^{|\omega|} f(x + \omega\cdot h)\Bigr)^{1/2^d}. $$

**Equation (11.2)** (p.418, indicator-function case):
$$ \|1_A\|_{U^d(Z)}^{2^d} = \mathbb{P}_{x, h_1, \ldots, h_d \in Z}\bigl(x + [0,1]^d \cdot (h_1, \ldots, h_d) \subset A\bigr); $$
> thus $\|1_A\|_{U^d(Z)}$ is a normalized measure of how many
> $d$-dimensional cubes are contained in $A$. In particular, we have the
> identity
> $$ \|1_A\|_{U^2(Z)}^4 = E(A, A)/|Z|^3 $$
> which relates the $U^2$ norm of $1_A$ to the additive energy of $A$,
> defined in Definition 2.8. (p.419)

**Tao-Vu's Sidon material (§4.5).** Proposition 4.29 (p.173) gives
$$ \|S\|_{\Lambda(4)} \ge \Bigl(2 - \frac{1}{|S|}\Bigr)^{1/4}, $$
with **equality iff $S$ is a Sidon set**. The proof reads, verbatim:
> $\bigl|\{(\xi_1, \xi_2, \eta_1, \eta_2) \in S : \xi_1 + \xi_2 = \eta_1 + \eta_2\}\bigr| \ge \sum_{\{\xi_1, \xi_2\} = \{\eta_1, \eta_2\}} 1 = |S|(|S|-1) \cdot 2 + |S| = \Bigl(2 - \frac{1}{|S|}\Bigr)|S|^2.$

This **is** the $k=2$ formula: $T_2(S) = 2n^2 - n = n + 2n(n-1)$, in the
guise of the $\Lambda(4)$ extremality identity.

Tao-Vu's $B_h$ generalization (also Prop. 4.29):
> if $h \ge 1$, then there exists a number $1 \le \alpha(h, |S|) < (h!)^{1/2h}$ depending on $h$ and $|S|$ such that $\|S\|_{\Lambda(2h)} = \alpha(h, |S|)$ when $S$ is a $B_h$ set, and $\|S\|_{\Lambda(2h)} > \alpha(h, |S|)$ otherwise.

This says: $T_h^{\text{Shk}}(S)$ (the $h$-fold representation function
sum-of-squares) is a function of $|S|$ alone — **on $B_h$ sets**. Crucially,
a Sidon set ($B_2$ set) is **not** automatically $B_h$ for $h \ge 3$ (e.g.,
a 4-element Sidon set $\{0,1,3,7\}$ has $0+1+3 = 4 = 1+3+0$ — wait, that
is a trivial permutation; but $\{0,1,3,7\}$ has $0+1+7 = 1+7+0$, again
permutation. Actually $1+3+3 = 7$ but elements repeated. In fact every
3-element Sidon-set sum has the form $a+b+c$, and the Sidon condition
controls only $a+b$. So $\{a,b,c,d\}$ Sidon does **not** imply $B_3$.) So
Tao-Vu's $h$-dependent $\alpha(h, |S|)$ formula does **not** apply to W352's
question for $k \ge 3$ on a Sidon ($B_2$) set.

**§11.1: cubes and Gowers norms.** Tao-Vu state that
$\|1_A\|_{U^d(Z)}^{2^d}$ counts $d$-dimensional cubes in $A$, give the
$d=2$ identity with additive energy, and then proceed to general
Cauchy-Schwarz machinery and the generalized von Neumann theorem. **They
do NOT compute $\|1_S\|_{U^d}^{2^d}$ in closed form for Sidon $S$ at any
$d \ge 3$.**

**Indexed entries** (book index): "Sidon set" appears in the book
(verified by grep). No index entry like "Sidon set, $U^k$ norm of", "cube
count of Sidon set", or "$T_k$ formula" exists.

**Exercises in §11.1** examine $U^d$-norms for polynomial phase functions
($e(P(x)/N)$) and Freiman isomorphism invariance — never for Sidon sets.

**Verdict:** **NOTHING FOUND** for the explicit formula at $k \ge 3$. The
$k=2$ case is embedded in Proposition 4.29 and Equation (11.2) together,
but the leap to higher $k$ on Sidon sets is not made.

---

### 2.2 O'Bryant, *Complete annotated bibliography of work related to Sidon sequences* (2004)

**Sections examined:** Full survey (Sections 1–9 + ~150-paper annotated
bibliography). The survey is **focused entirely on $B_h^*[g]$ extremal
density questions**, i.e., bounds on $R_h(g, n)$ = max size of a
$B_h^*[g]$ set in $[1,n]$.

**Grep findings:**
- "cube" — 0 occurrences.
- "Gowers" — 0 occurrences.
- "parallelepiped" — 0 occurrences.
- "$U^k$" / "$U^d$" / "uniformity norm" — 0 occurrences.
- "$T_k$" — 0 occurrences.
- "energy" — 0 occurrences.
- "moment" — 1 occurrence ("we present momentarily") — not the math sense.

**Why this is decisive.** O'Bryant's 2004 survey predates the systematic
introduction of Gowers norms to Sidon-set extremal questions (Gowers's
2012 blog post was the first sustained discussion; Ortega-Prendiville's
2021 paper was the first published proof using these methods). The survey
is **comprehensive for the questions it covers** — sumset bounds,
constructions (Singer, Bose, Chowla, Erdős-Turán, Lindström, Cilleruelo,
Ruzsa), $B_h[g]$ density, infinite Sidon sequences — but Gowers norms
literally do not appear.

**Verdict:** **NOTHING FOUND.** A definitive negative: this is *the*
comprehensive Sidon survey of its era, and the topic is simply absent.

---

### 2.3 Bloom-Sisask, *Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions* (arXiv:2007.03528, 2020)

**Abstract verbatim:**
> We show that if $A \subset \{1, \ldots, N\}$ contains no non-trivial
> three-term arithmetic progressions then $|A| \ll N/(\log N)^{1+c}$
> for some absolute constant $c > 0$.

The paper is about **Roth's theorem**, not Sidon sets per se. Methods are
almost-periodicity and Fourier analysis; the paper does not invoke Gowers
$U^k$ norms for $k \ge 3$ in any substantive way (the result is at the
$U^2$ level conceptually).

**Grep on Sidon:** 0 occurrences (verified via WebFetch).
**Grep on "cube":** appears only in the "discrete cubes" sense not relevant
to W352.

**Verdict:** **NOTHING FOUND.** Bloom-Sisask is not about Sidon sets or
higher-order Gowers norms in the W352 sense.

---

### 2.4 Ortega-Prendiville, *Extremal Sidon sets are Fourier uniform* (arXiv:2110.13447, 2021)

**Title:** "Extremal Sidon sets are Fourier uniform, with applications
to partition regularity."

**Main result (Theorem 1.1, paraphrased):** Extremal Sidon sets (size
close to $\sqrt{N}$) are *Fourier uniform* — i.e., the normalized
indicator function has small $\widehat{f}(\xi)$ for $\xi \ne 0$.

**Key technical lemma (in essence):** They use $f_1(x) f_1(x+h) = 1_{S \cap (S - h)}(x)$,
which is the $k=2$ Sidon parallelogram fact (each nonzero $h$ has at most
one $x$ with $x, x+h \in S$).

**Grep findings:**
- "cube": 0 substantive occurrences (appears once in a non-Gowers context).
- "Gowers": 3 occurrences — all in references to other Gowers-type
  almost-periodicity tools (CG16 = Conlon-Gowers, Gow12 = blog post).
- "$U^k$" or "uniformity norm": 0 occurrences in the body.
- "$T_k$": 0 occurrences.

The paper is **entirely a $U^2$ / Fourier-level result**. They do not
discuss $U^k$ for $k \ge 3$ on Sidon sets.

**Verdict:** **NOTHING FOUND** for the $T_k$ formula. Ortega-Prendiville
established Fourier ($U^2$) pseudorandomness of extremal Sidon sets; the
*W352 contribution* of computing the $U^k$ count exactly for **all** $k$
and **all** Sidon sets (not just extremal ones) is a different, stronger,
and cleaner statement.

---

### 2.5 Shkredov, *On an application of higher energies to Sidon sets* (arXiv:2103.14670, 2021)

**Notation alert:** Shkredov uses $T_k(A)$ for a **different** object than
W352. Shkredov's:
$$ T_k^{\text{Shk}}(A) := \#\{a_1 + \cdots + a_k = a_1' + \cdots + a_k' : a_i, a_i' \in A\}. $$
This is the **$\ell^{2k}$ moment** of the convolution, or
$\sum_x r_{kA}(x)^2$ where $r_{kA}(x) = \#\{(a_1, \ldots, a_k) \in A^k : a_1 + \cdots + a_k = x\}$.

This is NOT W352's $T_k$. W352's is the **Gowers cube count**,
$\sum_{x, h_1, \ldots, h_k} \prod_{\omega} 1_S(x + \omega\cdot h)$, which on
$\mathbb{Z}/N$ would equal $N^{k+1} \|1_S\|_{U^k}^{2^k}$.

For $k = 2$ both reduce to additive energy $E(A)$, hence both equal
$2n^2 - n$ on Sidon sets. For $k \ge 3$ they diverge.

**Searched grep on Shkredov's paper:**
- "T_k" / "Tk" appears extensively, always in Shkredov's sense.
- "cube" — 0 occurrences in the W352 sense.
- "Gowers norm" — 0 occurrences.
- "parallelepiped" — 0 occurrences.

Shkredov's main theorem is a **non-trivial upper bound**
$E_k(A) \ll |A|^{k + \varepsilon}$ for sets $A$ without large additive
or multiplicative subset structure — quite far from W352's question, which
is about the **exact value** of a Gowers-cube count on a Sidon set.

**Verdict:** **NOTHING FOUND** for W352's specific formula. Shkredov's
notion of $T_k$ is different and the paper does not compute it in closed
form on Sidon sets.

---

### 2.6 Shkredov, *Energies and structure of additive sets* (arXiv:1405.3132, 2014)

This is Shkredov's foundational paper on higher energies. It defines $T_k$
and $E_k$ thoroughly and develops the duality between them.

**Definition (in the paper, around line 318 of extracted text):**
$$ T_k(A) := \#\{a_1 + \cdots + a_k = a_1' + \cdots + a_k' : a_i, a_i' \in A\}. $$

The paper also defines cubes (line 2574+ of extracted text):
> "Let $\{0,1\}^d$ be the ordinary $d$-dimensional cube. ... A sequence of
> $2^d$ points $\vec{x}_\omega \in G^d$, $\omega \in \{0,1\}^d$ is called a
> $d$-dimensional cube in $G^d$..."

So Shkredov is aware of $d$-cubes and Gowers norms (he has a Section 7
titled "On Gowers norms"). But the paper's focus is on **inequalities**
between $T_k$, $E_k$, $U^k$ norms (with examples showing tightness on
sum-sets, generalized arithmetic progressions, etc.) — **not** on
specializing to Sidon sets.

**Grep "Sidon" in this paper:** 0 occurrences.

**Verdict:** **RELATED RESULT APPEARS** in that the same conceptual
machinery (cubes, $U^d$ norms, $T_k$) is in play, but Shkredov never
restricts to Sidon sets and so never derives W352's explicit
$n + k\cdot n(n-1)$ formula. **NOTHING FOUND for the specific Sidon
restriction**.

---

### 2.7 Kowalski, *Introduction to Additive Combinatorics* (ETH lecture notes, 2025)

**Sections examined:** §2.3 (Sidon sets, p.25+) and §4.4 (Gowers norms,
p.119+).

**§2.3 Sidon material.** Standard definition + classical examples (prime
powers in $\mathbb{Q}^\times$, geometric progressions). Proposition 2.3.7
gives the $L^4$ identity (the $k=2$ case in disguise):
> Let $A \subset \mathbb{Z}$ be a finite Sidon set. For any family
> $(\lambda_a)_{a \in A}$,
> $\int_0^1 |\sum_a \lambda_a e(at)|^4 dt = 2(\sum_a |\lambda_a|^2)^2 - \sum_a |\lambda_a|^4$.

Setting $\lambda_a = 1$ recovers $T_2(S) = 2n^2 - n$. No higher-$k$
analogue is given.

**§4.4 Gowers norms.** Definition 4.4.2 gives the standard $U^k$ norms,
identical to Tao-Vu's. Example 4.4.10 (polynomial phases): for
$f(x) = e(P(x)/N)$ with $\deg P = d$, we have $\|f\|_{(k)} = 1$ for
$k \ge d+1$. No Sidon-restricted computation.

**Indexed:** Kowalski's "Sidon sets" section (§2.3) and "Gowers norms"
section (§4.4) **never cross-reference each other**. The book's structure
treats Sidon sets as a topic in extremal set theory and Gowers norms as a
topic in higher-order Fourier analysis — they are not unified in this
text.

**Verdict:** **NOTHING FOUND** for $k \ge 3$. $k = 2$ is present as the
classical $L^4$ identity.

---

### 2.8 Eberhard-Manners, *The apparent structure of dense Sidon sets* (Electronic J. Combin. 2023)

Examined full PDF text (928 lines extracted).

**Grep findings:**
- "Gowers": only as reference to "Gow12" (Gowers's 2012 blog).
- "cube": appears once ("cube-root density") — not in the W352 sense.
- "$U^k$" / "uniformity norm" / "$T_k$": 0 occurrences each.

The paper's content is about Fourier-analytic and finite-projective-plane
descriptions of extremal Sidon sets. No $U^k$ cube counting.

**Verdict:** **NOTHING FOUND.**

---

### 2.9 Ben Green, *100 Open Problems* (2024 lecture notes / problem list)

Examined full PDF text (2912 lines extracted).

**Sidon material (§4):** Problems 31–34 on extremal $F(N)$ density, plus
bonus problems about additive/multiplicative Sidon subsets (Shkredov).

**Gowers norms appear** in problems about inverse theorems (Problem 56:
"Bounds for the inverse theorem for Gowers norms") and Polynomial Gowers
Inverse Conjecture. **None of these are about Sidon sets.**

**Grep:**
- "Sidon" + "cube" in same paragraph: 0.
- "Sidon" + "$U^k$" / "Gowers norm" in same paragraph: 0.

**Verdict:** **NOTHING FOUND.** Notably, if W352's formula were known
folklore, Green's "100 Open Problems" would be the natural place for a
remark — but no such remark exists.

---

### 2.10 Gowers, *What are dense Sidon subsets of $\{1,\ldots,n\}$ like?* (2012 blog post)

WebFetched and summarized. The post discusses:
- Definition of Sidon sets.
- Constructions (Singer, Erdős-Turán, logarithms of primes).
- Conjectures about structure of extremal Sidon sets.

**No Gowers uniformity norm material** despite the post being by Gowers
himself. The post is about combinatorial structure questions, not
higher-order Fourier analysis.

**Verdict:** **NOTHING FOUND.**

---

### 2.11 Tao's 2021 blog post on $U^3$ inverse theorem

This is about the **inverse theorem** for $U^3$ (when does $\|f\|_{U^3}$
being large force structure?). The post does not specialize to Sidon sets
and does not compute $\|1_S\|_{U^3}^8$ for Sidon $S$.

**Verdict:** **NOTHING FOUND.**

---

### 2.12 Classical sources: Sidon 1932, Erdős-Turán 1941, Singer 1938, Bose-Chowla 1962, Lindström 1969, Erdős-Ko 1955

These predate Gowers norms (introduced by Gowers in 1998 for $U^3$ and
2001 for general $U^k$). By construction, none of them can state W352's
formula in $U^k$ language for $k \ge 3$.

What they **do** contain:
- Sidon 1932: original definition, $L^4$-type estimates on
  trigonometric polynomials.
- Erdős-Turán 1941: $|S| \le \sqrt{N} + O(N^{1/4})$ upper bound.
- Singer 1938: $\sqrt{p^2 + p + 1}$ construction.
- Bose-Chowla 1962: finite-field construction.
- Lindström 1969: refined upper bound.

None compute $T_k$ for $k \ge 3$ explicitly.

**Verdict:** **NOTHING FOUND.** (As expected — anachronistic to expect
Gowers $U^k$ content here.)

---

## §3. Comparative analysis

### 3.1 What appears in the literature

**Case $k = 2$**: The formula $T_2(S) = 2n^2 - n = n + 2n(n-1)$ is
**classical folklore**. Equivalent forms:
- $E(S, S) = 2|S|^2 - |S|$ (additive energy of a Sidon set).
- $\|1_S\|_{U^2(\mathbb{Z}/N)}^4 = (2n^2 - n)/N^3$.
- $\int |\widehat{1_S}|^4 = 2n^2 - n$ on $\mathbb{Z}/N$, $n = |S|$.
- $\|S\|_{\Lambda(4)}^4 = (2n^2 - n)/n^2 = 2 - 1/n$.

This formula appears in Tao-Vu (Prop. 4.29 + Eq. 11.2), Kowalski (Prop.
2.3.7), and is folkloric across additive combinatorics.

**Case $k \ge 3$**: No source surveyed states $T_k(S) = n + k\cdot n(n-1)$
or any equivalent. The closest analogues are:

| Source | What appears | Gap to W352 |
|--------|--------------|-------------|
| Tao-Vu §11.1 | General defn of $U^d$ cube count | Never specialized to Sidon |
| Tao-Vu §4.5 Prop. 4.29 | $\Lambda(2h)$ identity on $B_h$ sets | $B_h$ ≠ Sidon for $h \ge 3$ |
| Shkredov 2014 | $T_k^{\text{Shk}}$ machinery + bounds | Different $T_k$ + general sets, not Sidon |
| Shkredov 2021 | $E_k(A) \le |A|^{k+\varepsilon}$ unless structured | Bound, not equality, and not for Sidon |
| Ortega-Prendiville | Extremal Sidon ⇒ Fourier ($U^2$) uniform | Only $U^2$; only extremal Sidon |
| Kowalski Prop. 2.3.7 | $L^4$ Sidon identity | $k = 2$ only |

### 3.2 The crucial conceptual gap

Tao-Vu Section 11.1 has all the **ingredients** for W352's theorem:
1. The $U^d$ cube count definition (Eq. 11.2).
2. The additive-energy identity $\|1_A\|_{U^2}^4 = E(A,A)/|Z|^3$.
3. The Sidon energy fact $E(S,S) = 2n^2 - n$ (Prop. 4.29 in §4.5).

A reader could *in principle* combine these and ask "what about $U^3$?",
but no source surveyed actually does this. The reason is plausible:
the focus in additive combinatorics has been on **upper bounds** for
Gowers norms (since smallness ⇒ pseudorandomness ⇒ counting AP-type
patterns) rather than **exact values** of Gowers norms for sets with
explicit combinatorial structure.

### 3.3 Why might the formula not be common knowledge?

Reasons the explicit closed form may have escaped notice:
1. **Standard practice is to bound $\|f\|_{U^k}$, not compute it.** For an
   indicator function, $\|1_S\|_{U^k}^{2^k}$ at the $\sqrt{N}$-density Sidon
   set is $O(N^{k+1} / N^{2k}) = O(N^{-(k-1)})$ — extremely small, which
   is the main qualitative point ("Sidon ⇒ Gowers-uniform"). The exact
   value $n + k\cdot n(n-1)$ doesn't change the asymptotic; thus there's
   no extrinsic incentive to compute it.
2. **The proof is essentially a 2-line consequence of the Sidon
   parallelogram property** — Sidon excludes non-axial cubes, leaving
   only axial ones, count is $n + k\cdot n(n-1)$. A reader who would
   write this down is the same reader who would consider it obvious and
   skip publication.
3. **The interesting object on Sidon sets has been $T_k^{\text{Shk}}$
   (Shkredov's higher-order moment), not the Gowers $U^k$ cube
   count.** Different name + different question = literature gap.

### 3.4 Implication for novelty status

The W352 formula is **on the boundary** between folklore and novelty:
- The $k = 2$ case is unambiguously folklore.
- The $k \ge 3$ case is **derivable in 2 lines** from the Sidon
  parallelogram exclusion (the W352 proof), and yet **no source
  surveyed states it explicitly**.

This is the prototypical "folklore-adjacent" situation: an "obvious"
generalization that nobody has bothered to record because it has no
known consequence. W352's observation that this gives a **homometry
invariant strictly stronger than $r_{S-S}$ agreement** is the part that
gives the formula its first (modest) application.

---

## §4. Verdict

**GENERALIZATION OF FOLKLORE.**

More precisely:
- The $k = 2$ case is **classical folklore** (additive energy of a
  Sidon set), appearing explicitly in Tao-Vu Prop. 4.29 and Kowalski
  Prop. 2.3.7.
- The $k \ge 3$ case is **not stated explicitly in any source surveyed**.
  Despite 6+ comprehensive sources (Tao-Vu, O'Bryant, Bloom-Sisask,
  Ortega-Prendiville, Shkredov ×2, Kowalski, Eberhard-Manners,
  Green) the explicit formula $T_k(S) = n + k\cdot n(n-1)$ for integer
  Sidon $S$ does not appear.
- The formula is **trivially derivable** from Sidon parallelogram
  exclusion (W352's 2-line proof), so it is not a deep theorem — but
  it is **a genuine first written record** of an explicit closed form.

**Confidence calibration:**
- Probability the formula is in some unread source (not surveyed): ~15%.
  Possible candidates: an obscure Shkredov section, a Russian-language
  paper not indexed, an exercise in a niche textbook (Nathanson? Ruzsa
  lecture notes?), a thesis. The formula is so direct that an isolated
  appearance somewhere is plausible.
- Probability it's genuinely first stated by W352: ~75%.
- Probability of major over-citation gap (i.e., the formula appears in
  a heavily cited source I missed): ~10%.

**Why this verdict and not GENUINELY NEW:** The formula reduces to the
classical $k=2$ identity by Sidon parallelogram exclusion. Calling this
"new" overstates the contribution. Calling it "folklore" overstates the
prior art (no source states it). The honest description is "trivial
generalization of folklore that nobody bothered to write down."

**Why this verdict and not FOLKLORE:** Folklore status would require a
verifiable explicit statement somewhere. The literature check shows
none — and the comprehensiveness of the sources surveyed (especially
O'Bryant 2004 + Tao-Vu 2006 + Kowalski 2025) makes it implausible that
the formula is "well-known" in any operational sense.

---

## §5. Recommendations for W352 publication

### 5.1 The reframing

The W352 paper **should not** claim "T_k is unknown" or "first
computation of $U^k$ on Sidon sets". Both overstate; both are subject
to easy refutation.

The paper **should** claim:

> 1. **The $k=2$ case is the classical Sidon additive energy identity
>    $E(S,S) = 2n^2 - n$, due to (folklore — Sidon 1932, Erdős-Turán
>    1941).**
> 2. **The $k \ge 3$ generalization $T_k(S) = n + k\cdot n(n-1)$ does
>    not appear explicitly in standard references (Tao-Vu, O'Bryant,
>    Shkredov, Kowalski, ...). This paper records it together with the
>    short proof.**
> 3. **The main content is the application:** Sidon sets have
>    homometric invariants strictly stronger than $r_{S-S}$, giving a
>    new test for distinguishing homometric Sidon pairs.
> 4. **The cyclic counterexample is the actual novel observation:** the
>    formula fails on $\mathbb{Z}/N$ in a controlled way, and $f_A, f_B$
>    on $\mathbb{Z}/41$ exhibit a non-Sidon doubling that produces
>    different $U^3$ counts despite identical $r_{S-S}$.

### 5.2 Where to publish

- **Not as a major paper.** Too thin: a 2-line proof of a "should be
  known" formula plus one numerical counterexample.
- **As a note / short paper** in a venue that publishes elegant
  observations: *Electronic Journal of Combinatorics* (note),
  *Integers* (note), or as a blog post / arXiv preprint cited as
  technical reference.
- **As a section of a larger paper** combining the formula with the
  cyclic counterexample and the W353 "M2 / Bose-Chowla attack" attempts —
  i.e., a survey-style technical paper on "what invariants of integer
  Sidon sets are determined by $|S|$ alone."

### 5.3 Specific citation list for W352 to add

The paper must cite, at minimum:
1. **Tao-Vu** Equation (11.2) and Proposition 4.29 — for the $k=2$ case
   and the general $U^d$-cube count framework.
2. **Sidon 1932** — for the original parallelogram-exclusion property.
3. **Erdős-Turán 1941** — for the classical additive energy bound.
4. **Shkredov 2014 (arXiv:1405.3132)** — for the $T_k$/$E_k$/$U^k$
   conceptual machinery, noting the **notational distinction** between
   Shkredov's $T_k$ and the Gowers $U^k$ cube count used here.
5. **Ortega-Prendiville 2021** — for the recent state-of-the-art on
   Gowers/Fourier uniformity of extremal Sidon sets (related but
   strictly weaker: they prove $U^2$ smallness, W352 computes $U^k$
   exactly).
6. **O'Bryant 2004** — as the comprehensive Sidon survey of record.

### 5.4 Honest framing of the contribution

Recommended abstract sentence:

> *We observe that the integer Gowers $U^k$-cube count of a Sidon set
> $S \subset \mathbb{Z}$ depends only on $|S|$, with explicit closed
> form $T_k(S) = n + k\cdot n(n-1)$. The $k = 2$ case is the classical
> additive-energy identity for Sidon sets; we record the higher-$k$
> generalization (which does not appear to have been written down
> elsewhere) and exhibit a cyclic-group counterexample showing the
> identity fails in $\mathbb{Z}/N$ in a controlled way governed by
> non-Sidon doubling.*

### 5.5 Estimated publication probability

- Single paper, well-framed: **40-60%** acceptance probability in
  a second-tier combinatorics journal.
- As part of a larger survey of homometry invariants for Sidon sets:
  **higher**, contingent on the W353 / cyclic-counterexample material
  reaching maturity.

---

**Status:** W354 literature check completed. R95 may proceed to W355
which should re-audit W352 with the precise framing above.

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
