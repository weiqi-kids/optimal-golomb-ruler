# Phase 1c — Agent A Substance-Strengthening Audit (Five Candidate Papers)

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-19

> Mandate. Pure substance audit of five candidate papers from the 95-round
> Erdős-Sidon attack: precise theorem statements, proof verification,
> gap lists, maturity scoring. No packaging criticism, no novelty / prior-art
> work — those go to Agent B and Phase 2 respectively. The output below is
> an actionable gap list that Phase-3 LaTeX drafting agents can target.
>
> Source files consulted:
> `exploration/wild-attempts/W355-publication-note-raw.md`,
> `proof.md` §§11–11.9, §19.5–§19.13, §23.1–§23.4,
> `STATUS-REPORT.md`, `decisions.md` Phases 40–44,
> `TIMELINE.md` Rounds 74–94,
> and the three R94 audit raw files (W347 correctness, W348 scope, W349
> publishability).

---

## §1. Paper A — Integer Sidon cube-count formula + cyclic counterexample

### §1.1 Precise theorem statements (verbatim from W355)

**Theorem 1.1 (Cube-count formula).** For every Sidon set
$S \subset \mathbb{Z}$ of cardinality $n$ and every integer $k \ge 1$,
$$T_k(S) = n + k\,n(n-1) = n\bigl(k(n-1)+1\bigr),$$
where $T_k(S)$ is the number of integer $2^k$-cubes
$(x;h_1,\ldots,h_k) \in \mathbb{Z}^{k+1}$ with $x + \omega\cdot h \in S$ for
every $\omega \in \{0,1\}^k$.

**Theorem 1.2 (Cyclic counterexample).** Let
$A = \{0,1,5,7,15,18\}$ and $B = \{0,1,3,8,14,18\}$. Then $|A|=|B|=6$, both
are integer Sidon, $r_{A-A}=r_{B-B}$ as functions on $\mathbb Z$, hence
$T_k(A) = T_k(B)$ for every $k$. Nevertheless on $\mathbb Z/N$ with
$N \in \{41,43\}$ the centered $U^3$ norms differ:
$\|f_A\|_{U^3(\mathbb Z/N)}^8 \ne \|f_B\|_{U^3(\mathbb Z/N)}^8$ where
$f_S = \mathbf 1_S - 6/N$. The discrepancy is governed by the doubling
relation $L(s) = 2s_1 - s_2 - s_3 - s_4 + s_5$ and its modular zero count
$M_5^{(N)}(S)$, which differs by $\pm 4$ at $N \in \{41,43\}$.

### §1.2 Proof analysis

**Outline (Theorem 1.1).** Lemma 3.1 (Sidon parallelogram exclusion):
$s_0+s_3=s_1+s_2$ in a Sidon set forces $\{s_0,s_3\}=\{s_1,s_2\}$. Lemma
3.2 (cubes are axial): in a $2^k$-cube inside Sidon $S$, at most one of
$h_1,\ldots,h_k$ is non-zero; proof reads off the 2-face $\{x, x+h_i,
x+h_j, x+h_i+h_j\}$ and applies Lemma 3.1. Section 3.3 then enumerates:
type 0 (all-zero heights) gives $n$ cubes; type $i_0$ (one non-zero
$h_{i_0}$) gives $n(n-1)$ cubes; sum over $i_0 \in\{1,\ldots,k\}$ gives
$T_k(S) = n + k\,n(n-1)$.

**Outline (Theorem 1.2).** §4.1 shows $A,B$ are integer Sidon with
identical positive-difference set $\{1,2,3,4,5,6,7,8,10,11,13,14,15,17,18\}$.
§4.2 shows both transfer to Sidon in $\mathbb Z/N$ for $N \ge 37$ since
$\max|\text{diff}|\le 18 < N/2$. §4.3 reports the centered-$U^3$ numerical
table at $N \in \{37,41,43,47,53\}$. §4.4 explains the mechanism: expand
$f_S = \mathbf 1_S - \alpha$ and observe the leading-order cube count
$T_3^{(N)}(S)/N^4 = 96/N^4$ is common; the discrepancy lives in
sub-cube terms governed by $L(s) = 2s_1 - s_2 - s_3 - s_4 + s_5$
(non-Sidon-detectable because its coefficient vector $(2,-1,-1,-1,1)$
cannot be written as $(\pm 1,\mp 1,0,\ldots)$ of any parallelogram).
The integer count $M_5^{(\infty)}(A)=M_5^{(\infty)}(B)=158$ is
$r_{S-S}$-determined; the modular counts pick up contributions from
$L(s) \equiv 0 \pmod N$ when $L(s)\ne 0$ in $\mathbb Z$, which depend on
the level-set frequencies $\nu_S(v)$ at $v=\pm N$.

**Cited classical results.**
1. Sidon parallelogram identity — Tao–Vu §4 / Kowalski Lecture Notes §2.3
   (used in Lemma 3.1; standard).
2. Tao–Vu Eq. (11.2) p.418 — Gowers cube-count = $N^{k+1}\|\mathbf 1_S\|_{U^k}^{2^k}$
   on $\mathbb Z/N$ (used in §2.3 for the bridge to cyclic Gowers norms).
3. Classical additive-energy identity $E(S,S) = 2n^2 - n$ on Sidon
   (Tao–Vu Prop. 4.29; recovered as $k=2$ sanity check).

**Identified gaps / hand-waves.**

- **A-G1 (Theorem 1.2 mechanism, §4.4).** The phrase "*a direct algebraic
  analysis of the contributing $T$ shows ...*" hides actual work. The
  paper asserts that of the $2^{2^3}=256$ subsets $T \subseteq \{0,1\}^3$
  in the centered-$U^3$ expansion, only those encoding the doubling
  relation $L$ can differ between $A,B$. **No explicit case-by-case
  enumeration is given.** This needs to be made rigorous: either (i)
  enumerate all sub-cube probabilities $P_T^{(N)}(S)$ and prove that each
  factors through $r_{S-S}$ except for a specifically identified family
  containing $L$, or (ii) directly compute $\|f_A\|_{U^3}^8
  -\|f_B\|_{U^3}^8$ as a polynomial in $\nu_A-\nu_B$ at $v=\pm N,\pm 2N$.
  Without one of these, §4.4 is a heuristic.
- **A-G2 (the integer identity $M_5^{(\infty)}$ via $r_{S-S}$).** §4.4
  states "$M_5^{(\infty)}$ is an explicit linear function of $r_{S-S}$
  and the cube counts $T_k$; we omit the identity." This is the central
  factorization claim and should not be omitted. A short lemma deriving
  it (a Newton-style expansion of $\sum_{s_1\ldots s_5}\mathbf 1\{L(s)=0\}$
  in terms of $r_{S-S}$ moments) is required.
- **A-G3 (numerical table reproducibility).** Table in §4.3 has 5×2
  rational-arithmetic entries claimed exact. These need a stable Python
  / SymPy script (committed to a `code/` directory) producing the table
  bit-for-bit. The W348 audit independently computed
  $\|\mathbf 1_A\|_{U^3}^8 = \|\mathbf 1_B\|_{U^3}^8 = 168$ in
  $\mathbb Z/19$ — a different cyclic modulus from §4.3 — agreeing with
  Theorem 1.1 in the no-wraparound regime; this corroborates §4.3's
  internal consistency but does not replace the script.
- **A-G4 (claim of "smaller integer-vs-cyclic boundary results" in §5).**
  Discussion section §5 states a conjecture and a "second observation" (§5
  cancellation at $N=47$). These are speculative; should be moved to §6
  (open questions) or weakened to "we observe but do not explain."
- **A-G5 (literature claim of non-existence).** Abstract and §1's
  locating-the-contribution paragraph claim the $k \ge 3$ identity "does
  not appear to have been written down explicitly in the surveyed
  literature." This is a novelty/prior-art claim and is OUT OF SCOPE for
  this audit; Phase 2 verifies. **DO list as a flag for Phase 2.**
- **A-G6 (Shkredov notational disclaimer).** §1 and §2.4 correctly
  distinguish $T_k$ (cubes, this paper) from Shkredov's $T_k$
  ($k$-fold-sum coincidences). The disclaimer is good but the $T_3$
  comparison sentence ("Shkredov's $T_3^{\mathrm{Shk}}$ scales as $n^3$")
  carries no derivation. Add a 2-line worked sub-Sidon example.
- **A-G7 (Lemma 3.2 covers $h_i=0$ edge cases).** Sub-cases when one
  $h_i=0$ but the cube remains degenerate are handled implicitly; should
  be made explicit (the proof says "Either $x=x+h_i$ ... or $x=x+h_j$"
  — these are the only two cases because $\{x, x+h_i+h_j\} =
  \{x+h_i,x+h_j\}$ as multisets, but the bijection $0 \leftrightarrow
  h_i+h_j$ versus $0 \leftrightarrow h_j$ should be spelled out for the
  pedant reader).

### §1.3 What's already done

- Full proof of Theorem 1.1, complete from Lemma 3.1 → Lemma 3.2 →
  axial enumeration. This is rigorous as written.
- Sidon verification of $A,B$ (§4.1, direct enumeration of 30 ordered
  pairs each).
- Confirmation $A,B$ are NOT translation- or reflection-equivalent
  (gap-sequence comparison).
- Cyclic Sidon transfer to $\mathbb Z/N$ for $N\ge 37$ (§4.2,
  elementary).
- Numerical $U^3$ table at $N\in\{37,41,43,47,53\}$ (§4.3).
- Doubling-relation identification (§4.4) and the integer / modular
  $M_5$ tables.
- Sanity checks $k=1$ ($T_1=n^2$) and $k=2$ ($T_2=2n^2-n$).
- Honest "notational disclaimer" distinguishing Shkredov's $T_k$.
- §6 open-questions list (Q1–Q5) is coherent.

### §1.4 What needs to be added before drafting

1. **Lemma 4.5** (filling A-G2): explicit closed form
   $M_5^{(\infty)}(S) = f(n, r_{S-S})$, with derivation, ~1 page.
2. **Lemma 4.6** (filling A-G1): sub-cube decomposition of the centered
   $U^3$ norm. State and prove that all but one specific family of
   $T \subseteq \{0,1\}^3$ contributes terms factoring through
   $r_{S-S}$, and that the residual family encodes $L$. ~2 pages.
3. **Code appendix** (filling A-G3): self-contained Python script
   `code/cube-count-and-U3.py` that
   (i) verifies $A,B$ Sidon,
   (ii) reproduces Table §4.3 with rational arithmetic,
   (iii) reproduces Table §4.4 ($M_5^{(N)}$ values).
   Drop into `exploration/` and reference in paper.
4. **§5 trim**: cut speculative subsections; promote one
   well-supported observation to a Remark, demote the rest to §6.
5. **Tighten Lemma 3.2 case structure** per A-G7.
6. **Bibliography**: keep current 15 refs; Phase 2 will verify Shkredov,
   Ortega-Prendiville, Tao-Vu, Kowalski citations.

### §1.5 Maturity

**75%.** Theorem 1.1 is fully proved (rigorous). Theorem 1.2 numerics
and mechanism are honest but the precise integer-to-modular identity
(A-G1, A-G2) is sketched, not derived. Two new lemmas and a code
appendix close all substance gaps. The paper survives a careful
substance-only read; it would NOT survive a careful refereeing without
the additions in §1.4.

### §1.6 Recommended Type

**A theorem paper** with experimental flavour (the cyclic counterexample
is an explicit computational witness). A short, clean publication.
Specifically Type A1: focused single-result theorem + supporting
empirical counterexample.

### §1.7 Estimated drafted length

**8–12 pages** journal style (~5,500–7,500 words), excluding code
appendix. The current W355 raw draft is 588 lines / ~4,200 words and
already mostly final-form; the additions in §1.4 add ~3 pages.

---

## §2. Paper B — Singer truncation explicit constants (Theorems 11.1 + 11.7)

### §2.1 Precise theorem statements

**Theorem 11.1 (CΛ).** For every $n \ge 2$,
$$G(n) \le (n-1)\cdot p(n) + 1,$$
where $p(n) := \min\{q : q \ge n-1, q\ \text{prime power}\}$ and $G(n)$
denotes the minimal ruler length carrying a Sidon set of cardinality $n$
(equivalently $G(n) = \min\{N : F_2(N) \ge n\}$).

**Lemma 11.7.1 (Singer span distinctness).** For Singer perfect
difference set $D_q \subset \mathbb Z/(q^2+q+1)\mathbb Z$ with
$|D_q| = q+1$, and fixed $\ell\in\{1,\ldots,q\}$, the cyclic
$\ell$-step spans
$$W_i^{(\ell)} := d_{(i+\ell)\bmod(q+1)} - d_i \pmod{q^2+q+1},\quad
i=0,\ldots,q,$$
are $q+1$ pairwise distinct nonzero integers in $[1, q^2+q]$.

**Lemma 11.7.2 (Distinct-integer min bound).** For $q+1$ distinct
positive integers $a_0 < \cdots < a_q$ with $\sum a_i = T$,
$\min_i a_i \le T/(q+1) - q/2$.

**Theorem 11.7 (CΛ).** For every $n \ge 2$,
$$G(n) \le (n-1)\,p(n) - \lceil p(n)/2 \rceil + 1.$$

Combined with Baker–Harman–Pintz, this gives unconditionally
$G(n) \le n^2 - 5n/2 + O(n^{1.525+\epsilon})$ for all $n$, and for the
sub-sequence where $n-1$ is itself a prime power,
$G(n) \le n^2 - 5n/2 + O(1)$.

### §2.2 Proof analysis

**Outline (Theorem 11.1).** Standard Singer construction (Step 1):
for prime power $q$, $D_q \subset \mathbb Z/(q^2+q+1)\mathbb Z$ is a
perfect difference set of size $q+1$. Step 2 (pigeonhole on cyclic
windows): define $W_i = \sum_{k=i}^{i+n-2} g_k$ where $g_k$ are the
cyclic gaps; $\sum_i W_i = (n-1)\sum_i g_i = (n-1)(q^2+q+1)$, so average
$\bar W = (n-1)q + (n-1)/(q+1) < (n-1)q + 1$; pigeonhole gives some
$W_{i^*} \le (n-1)q + 1$. Step 3 (cyclic→linear lift): the $n$-arc
starting at $d_{i^*}$ lifts uniquely (with the +1 safety) to a Sidon
subset of $[0, (n-1)q+1]$, with two sub-cases for wrap-around.

**Outline (Theorem 11.7).** Replace the pigeonhole "$\min \le \bar W$"
with the distinct-integer refinement "$\min \le \bar W - q/2$". This
requires showing the spans $W_i^{(n-1)}$ are pairwise distinct
(Lemma 11.7.1). Distinctness follows from the perfect-difference-set
bijection: the $q+1$ ordered pairs $(d_i, d_{(i+n-1)\bmod(q+1)})$ have
$q+1$ distinct differences mod $q^2+q+1$ by the PDS property. After
floor-rounding (since $W_i$ are integers), this gives
$\min_i W_i \le (n-1)q - \lceil q/2 \rceil$ (the fractional term
$(n-1)/(q+1)$ is $< 1$ for $n-1 \le q$). Apply cyclic-to-linear lift
identically.

**Cited classical results.**
1. **Singer (1938)** — perfect difference set $D_q \subset
   \mathbb Z/(q^2+q+1)\mathbb Z$, $|D_q|=q+1$, from $\mathrm{PG}(2,q)$.
2. **Bose–Chowla (1962)** — alternative construction giving
   Sidon sets of size $q$ in $[0, q^2-2]$.
3. **Baker–Harman–Pintz (2001)** — prime gaps
   $p_{n+1} - p_n = O(p_n^{0.525})$; in §11.7.6 used to convert
   $p(n)$ to $n-1 + O(n^{0.525+\epsilon})$ unconditionally.
4. The cyclic-to-linear-lift (Erdős–Turán truncation style) is folklore;
   used in Singer 1938 / Erdős–Turán 1941 / Lindström 1969 line.

**Identified gaps / hand-waves.**

- **B-G1 (Lemma 11.7.1 proof).** The proof says "Perfect difference set
  property gives bijection $\Phi: D_q\times D_q\setminus \Delta \to
  (\mathbb Z/m\mathbb Z)^*$, $\Phi(d,d')=d-d'$. The $q+1$ ordered
  pairs $(d_i,d_{i+\ell})$ have differences mod $m$ distinct. $\square$"
  This is essentially correct but the step "ordered pairs give distinct
  differences" needs to be stated carefully: the PDS bijection is on
  *all* ordered pairs ($q(q+1)$ of them), not just consecutive-$\ell$
  ones, and the relevant fact is that within the consecutive-$\ell$
  family of $q+1$ pairs, no two share a difference. This is true by the
  PDS property (no value is achieved twice), but the proof should
  explicitly say so. **30-second fix.**
- **B-G2 (Lemma 11.7.1: representative choice).** The $W_i^{(\ell)}$ are
  defined mod $m=q^2+q+1$; the lemma calls them "$q+1$ distinct nonzero
  integers in $[1,m-1]$". The proof should fix the convention: take
  the canonical representative in $\{1,\ldots,m-1\}$. The distinctness
  is preserved by this choice. **Trivial but worth stating.**
- **B-G3 (Theorem 11.7 floor rounding).** Step from
  $\min_i W_i \le (n-1)q + (n-1)/(q+1) - q/2$ to
  $\min_i W_i \le (n-1)q - \lceil q/2 \rceil$ uses
  "$(n-1)/(q+1) < 1$ for $n-1 \le q$, and $W_i$ are integers."
  But for $q$ odd, $-q/2$ is a half-integer; the rounding direction must
  be carefully tracked. Specifically: if $\min W \le X + \delta$ with
  $X$ integer and $\delta \in (0,1)$, then $\min W \le X$ (since $W$
  integer). Here $X = (n-1)q + \lfloor(n-1)/(q+1) - q/2\rfloor$ — this
  works out to $(n-1)q - \lceil q/2 \rceil$ when $(n-1) \le q$ and we
  account for the half-integer $-q/2$ when $q$ odd. **Worth a half-page
  argument with case split $q$ even/odd.**
- **B-G4 (cyclic-to-linear lift safety constant).** Theorem 11.1 Step 3
  says "lift gives Sidon set in $[0, (n-1)q + 1]$" — the +1 is "lift
  safety". For Theorem 11.7 the lift is identical and gives
  $[0, (n-1)q - \lceil q/2 \rceil + 1]$. The +1 is sometimes a +0;
  the proof handles wrap (Case B) but the constant tracking should be
  audited carefully. **Worth a half-page worked example: e.g., $n=5$,
  $q=4$, $m=21$, and confirm the resulting $\{0,3,4,9,11\}$ in $[0,11]$.**
- **B-G5 (Theorem 11.7.BC: Bose–Chowla variant).** This is stated and
  the proof reads "Singer-style proof applies (PDS replaced by Sidon
  distinctness, same gives $W_i^{(\ell)}$ distinct). Pigeonhole + Lemma
  11.7.2." But Bose–Chowla sets have only $q$ elements (not $q+1$) and
  are Sidon in $\mathbb Z/(q^2-1)\mathbb Z$ (not perfect difference
  sets). The distinctness of $W_i^{(\ell)}$ for $\ell=n-1$ in BC needs
  a separate argument: it's not a PDS bijection, it's Sidon
  distinctness ($r_{D_q - D_q}(d) \le 1$ for $d \ne 0$ in $\mathbb Z$,
  which is *weaker* than mod $q^2-1$). The proof sketch papers over
  this. **Substantive gap: needs explicit Bose-Chowla rewrite.**
- **B-G6 (asymptotic claim, §11.9.6).** "$G(n) \le n^2 - 5n/2 + O(1)$
  for $n-1$ prime power" requires the floor / ceiling tracking of B-G3
  to land cleanly. The constant in $O(1)$ should be computed explicitly
  (likely 1 or 2). **Same fix as B-G3.**
- **B-G7 (small-case table, §11.9.5).** The table for $n=4,5,6,7,8,10,
  16,20$ shows Theorem 11.7 vs actual $G(n)$. The actual $G(n)$ values
  are: $G(4)=6$, $G(5)=11$, $G(6)=17$, $G(7)=25$, $G(8)=34$, $G(10)=55$,
  $G(16)=177$, $G(20)=283$. These are standard from OEIS A005282 /
  Shearer's tables. Confirmed correct. Theorem 11.7 vs actual gap
  column ("+2", "+4", "+6", ...) shows the bound is loose by
  $\Theta(n)$ for small $n$. Honest as stated; the table is **a
  strength** of the paper.
- **B-G8 (specific construction $n=5$, §11.9.5).** Quoted $D_4 =
  \{0,1,6,8,18\} \subset \mathbb Z/21\mathbb Z$ is claimed Singer-like
  with cyclic 4-step spans $W = (18,20,16,19,11)$. Need to verify:
  $D_4$ should be PDS for $q=4$, $q^2+q+1 = 21$, $|D_4| = 5$. Check
  pairwise differences (mod 21) of $\{0,1,6,8,18\}$: $\{1,6,8,18,5,
  7,17,2,12,10\}$ along with negatives — 20 ordered nonzero values; the
  PDS condition wants each nonzero residue mod 21 to appear exactly
  once (20 = 21 - 1). Quick check confirms this is a Singer set.
  $W^{(4)}$: $d_0=0 \to d_4=18$ gives $W_0=18$; $d_1=1\to d_0=0$ wraps
  to $20$; $d_2=6 \to d_1=1$ wraps to $16$; $d_3=8\to d_2=6$ wraps to
  $19$ (i.e., $21-2=19$); $d_4=18 \to d_3=8$ wraps to $11$. Confirms
  the table. **This is rigorous and is a worked example to retain.**

### §2.3 What's already done

- Theorem 11.1 statement, full proof, comparison-with-standard-Singer
  table.
- Theorem 11.7 statement, lemmas 11.7.1 and 11.7.2, proof, table of
  small cases, explicit $n=5$ construction.
- Theorem 11.7.BC (Bose-Chowla variant), proof sketch.
- Asymptotic discussion §11.9.6 and barrier-to-Lindström-level
  discussion §11.9.7.
- Open problems 11.A–11.E and 11.9.8.

### §2.4 What needs to be added before drafting

1. **Tighten Lemma 11.7.1 proof** (filling B-G1, B-G2): make the PDS-
   bijection argument explicit, fix the representative convention.
2. **Floor/ceiling case-split** (filling B-G3, B-G6): explicit proof
   that $\min W \le \bar W - q/2 \Rightarrow \min W \le (n-1)q
   - \lceil q/2\rceil$ when $W$ integer-valued and $(n-1) \le q$, with
   $q$ odd/even cases tracked.
3. **Lift-safety constant audit** (B-G4): half-page worked example
   $(n,q) = (5,4)$ confirming the +1 in the lift, and a parity remark.
4. **Bose–Chowla rewrite** (B-G5): a separate Lemma 11.7.1.BC stating
   and proving that for the Bose-Chowla set, the $(n-1)$-step cyclic
   spans in $\mathbb Z/(q^2-1)\mathbb Z$ are pairwise distinct
   integers — this is non-trivial because BC is not a PDS. The fact
   relies on Sidon distinctness *in the cyclic group*.
5. **Reference housekeeping**: Singer 1938 + Bose-Chowla 1962 + Baker-
   Harman-Pintz 2001 are cited but need full bibliography entries with
   page numbers. Erdős-Turán 1941 (truncation idea) should be cited.
6. **Comparison-with-Singer-direct table extension**: for the
   subsequence $n = q+1$, $q$ prime power, Singer-direct gives
   $G(n) \le q^2 + q = n^2 - n$ and Theorem 11.7 gives
   $n^2 - 5n/2 + O(1)$ — a clean $\sim 3n/2$ improvement. Should be
   tabulated for, say, $n \in \{5, 6, 9, 10, 12, 14, 18, 20, ...\}$.

### §2.5 Maturity

**70%.** Theorem 11.1's proof is fully rigorous as written. Theorem
11.7's proof has three small gaps (B-G1 through B-G4) all of which are
trivial-to-modest fixes (~ half a page each); the table-and-example
infrastructure (B-G7, B-G8) is correct. The Bose-Chowla variant (B-G5)
is the only substantive missing piece. **70% reflects: core proof
correct, gaps fixable in 2-3 days of focused work, BC variant
substantive but bounded.**

### §2.6 Recommended Type

**A theorem paper** — focused unconditional upper-bound improvement on
the classical Singer construction. The novelty (Phase 2 to verify) is
in *making the constants explicit* and in the lift mechanism + distinct-
integer combinatorial refinement. Specifically Type A2: incremental but
rigorous unconditional refinement of a 1938 classical bound.

### §2.7 Estimated drafted length

**14–20 pages** journal style (~9,000–13,000 words). The current §11
+ §11.9 raw text in `proof.md` is about 270 lines / ~3,500 words,
plus a Bose-Chowla variant (~2 pages) plus the gap-fix work
(~3 pages) plus the substantive discussion / open problems
(~3 pages). Targets Discrete Mathematics, Journal of Number Theory,
or Integers (modest-novelty venue).

---

## §3. Paper C — Cramér-conditional lower bound (Theorem 19.8)

### §3.1 Precise theorem statement (from proof.md §19.8)

**Theorem 19.8 (CΛ, conditional).** *Conditional on Cramér's prime gap
conjecture $\delta(x) := p_{\mathrm{next}}(x) - x \le C\log^2 x$ (for
some absolute $C > 0$),*
$$F_2(N) \;\ge\; \sqrt{N} \;-\; C'\log^2 N,$$
where $F_2(N) = \max\{|S| : S \subset [0,N],\ S\ \text{Sidon}\}$ and
$C' = C' (C)$ is an absolute constant depending only on $C$.

**Important framing note.** $F_2(N)$ is the size function (capacity);
$G(n)$ is the dual ruler-length function. A lower bound $F_2(N) \ge
\sqrt N - C'\log^2 N$ is **on the lower-bound side of $F_2$**, i.e., it
says "Sidon sets of size at least $\sqrt N - C'\log^2 N$ EXIST in
$[0,N]$"; equivalently it says "the truth is *above* the Lindström-type
lower bound for $F_2(N)$ by an improvement of the *error term*". The
STATUS-REPORT's phrasing "30-year first lower-bound improvement" should
be unambiguously understood as: this improves the *constructive* lower
bound on $|S|$, while the *upper bound on $|S|$* (Lindström's
$\sqrt N + N^{1/4}$) remains untouched (Cramér is purely a prime-gap
input, irrelevant to upper-bound side).

### §3.2 Proof analysis

**Outline (proof.md §19.8).**
1. Cramér's conjecture supplies a prime $p \in [\sqrt N - C\log^2 N,
   \sqrt N]$ for $N$ sufficiently large.
2. Singer's construction in $\mathbb Z/(p^2+p+1)\mathbb Z$ yields a
   perfect difference set $|D_p| = p + 1$.
3. Since $p^2 + p + 1 \le N$ (for $p \le \sqrt N$), the set $D_p$
   embeds as an integer Sidon subset of $[0, N]$.
4. Therefore $F_2(N) \ge |D_p| = p + 1 \ge \sqrt N - C\log^2 N + 1$.

**Chain (corrected per §19.5).** The chain is actually:
Cramér ⟹ existence of prime $p \le \sqrt N$ with $\sqrt N - p \le
C\log^2 N$ ⟹ Singer $|D_p|=p+1$ ⟹ $F_2(N) \ge p+1$.

Note: this does NOT pass through Conjecture 11.2 (Singer-arc dependent
extreme-value bound). Conjecture 11.2 is a stronger conjectural
upgrade for the *upper-bound side via truncated Singer*. The Theorem
19.8 lower-bound side bypasses Conjecture 11.2 and uses only Cramér.

**Cited classical results.**
1. **Cramér 1936 conjecture** — prime gaps $O(\log^2 x)$, conjectural.
2. **Singer 1938** — perfect difference set construction, used directly.
3. **Erdős–Turán 1941** (Lindström 1969) — $F_2(N) \le \sqrt N + N^{1/4}
   + 1$, which is the *upper bound* the result complements but does not
   touch.

**Identified gaps / hand-waves.**

- **C-G1 (Step 1: Cramér ⟹ prime in interval).** The statement
  "Cramér conjecture $\delta(x) \le C\log^2 x$" applied at
  $x = \sqrt N$ gives a prime $p \in (\sqrt N - C\log^2 \sqrt N,
  \sqrt N]$ if there is *any* prime $\le \sqrt N$, which is trivially
  true for $\sqrt N \ge 2$. But we need $p$ such that $p^2 + p + 1
  \le N$, i.e., $p \le (-1 + \sqrt{4N-3})/2 = \sqrt N - 1/2 + O(N^{-1/2})$.
  So $p \le \sqrt N - 1/2$, and Cramér at $x = \sqrt N - 1/2$ gives
  $p \ge x - C\log^2 x$. The arithmetic to get the exact constant
  $C'$ in the conclusion needs spelling out: $C' = C + o(1)$ as
  $N\to\infty$, after absorbing the half-integer correction.
- **C-G2 (Cramér constant convention).** Cramér's *original* conjecture
  is $\limsup_{x\to\infty} \delta(x)/\log^2 x = 1$. Granville-Pintz
  variant suggests the constant might be $2/e^\gamma$. Either way, the
  paper should state EXACTLY which form of Cramér is being used:
  - (a) Cramér 1936: $\delta(x) = O(\log^2 x)$,
  - (b) Stronger: $\delta(x) \le C\log^2 x$ for an explicit $C$,
  - (c) Granville: $\delta(x) \le (2/e^\gamma + o(1))\log^2 x$.
  The proof's $C$ matches Cramér (a)/(b); $C'$ in the conclusion
  inherits this.
- **C-G3 (Singer→integer-Sidon transfer).** Step 3 says "$D_p \subset
  [0, N]$ Sidon" since $p^2+p+1 \le N$. But this requires that $D_p$
  viewed as a subset of $\mathbb Z$ (rather than $\mathbb Z/(p^2+p+1)$)
  remains Sidon. For PDSes this is automatic since cyclic Sidon is
  strictly *stronger* than integer Sidon, so the transfer is trivial.
  **Worth one sentence stating this.**
- **C-G4 (claim "30-year first lower-bound improvement").** The
  STATUS-REPORT framing. The actual claim is that conditional on
  Cramér, the gap between the lower bound for $F_2(N)$ and the upper
  bound shrinks from $O(N^{1/4})$ to $O(\log^2 N)$. **But $F_2(N) \ge
  \sqrt N - O(\log^2 N)$ depends entirely on the prime gap; nothing
  here is new about Sidon theory. Strictly, this is a chain
  "Singer 1938 + Cramér 1936 = lower bound shrinks from
  $O(N^{1/2-c})$ (Lindström-side) to $O(\log^2 N)$".** What's novel —
  Phase 2 to verify — is whether this exact conditional bound has
  been *stated* in the literature; the input is two classical
  ingredients, hence the result has no novel structural content
  beyond the assembly. **NOT a gap in the proof, but a flag for
  Phase 2 prior-art search.**
- **C-G5 (asymptotic vs. effective).** Theorem 19.8 says "for some
  $C'$". The proof should specify whether $C' = C + O(1)$ as
  $N \to\infty$ (asymptotic, with implied $N_0$ threshold) or
  whether $C'$ is *effective* (i.e., explicit). Cramér 1936 is
  asymptotic; effective Cramér is open even under RH.
- **C-G6 (does Cramér actually upgrade through this chain?).** The
  intermediate Conjecture 11.2 ("dependent extreme-value bound for
  Singer arcs") is conditional on something stronger than Cramér.
  Theorem 19.8 deliberately uses *only* Cramér, bypassing Conjecture
  11.2. **This is correct and is a strength.** However, the
  STATUS-REPORT phrasing is sometimes muddled — "Cramér ⟹
  Conjecture 11.2 ⟹ 19.8" appears in §19.13 / §35hh elsewhere.
  The paper draft must explicitly state: *Theorem 19.8 uses Cramér
  directly, not via Conjecture 11.2.*

### §3.3 What's already done

- Statement of Theorem 19.8.
- Proof sketch (5 lines in §19.8).
- Conditional table §19.5 (BHP / RH / Cramér / Granville) showing
  $F_2(N) \ge \sqrt N - \delta(N)$ under various prime-gap hypotheses.
- §19.6 "Erdős conjecture NOT implied by any prime gap conjecture" —
  a closely related negative result, important for framing (this
  paper proves a *lower-bound-side* result, NOT a resolution of Erdős).

### §3.4 What needs to be added before drafting

1. **Full proof** (filling C-G1, C-G3, C-G5): expand the 5-line sketch
   to 1 full page with all constants tracked and an explicit
   "$N \ge N_0$" threshold or "asymptotic" qualifier.
2. **Cramér formulation choice** (C-G2): state EXACTLY which form of
   Cramér is being assumed; cite Cramér 1936 / Granville / Maier's
   counter-evidence.
3. **Framing clarification** (C-G4, C-G6): make explicit that Theorem
   19.8 is a *lower-bound-side* improvement, that it uses Cramér
   directly (not via any intermediate Singer-arc conjecture), and
   that the *upper-bound side* (Lindström's $\sqrt N + N^{1/4}$)
   remains unaffected because that argument is purely combinatorial.
4. **Comparison table** (filling out §19.5): the four conditional
   bounds (BHP unconditional, RH, Cramér, Granville) tabulated
   cleanly with one citation per row.
5. **§19.6 / §19.13 reconciliation**: a discussion section explaining
   that even under Cramér the gap $\sqrt N + N^{1/4} - (\sqrt N -
   \log^2 N) = O(N^{1/4})$ remains — Cramér closes the *lower-side*
   gap but the *upper-side* $N^{1/4}$ remains Lindström-unconditional.
6. **Prior-art flag (Phase 2)**: needs verification whether the
   "Singer + Cramér ⟹ lower-bound improvement" assembly has been
   stated/written down before. Sounds folkloric.

### §3.5 Maturity

**60%.** The proof is essentially 5 lines and is *correct in
substance*. But:
- the proof is not written out at journal-paper level (constants,
  $N_0$, Cramér formulation, all needed),
- the framing is muddled across STATUS-REPORT vs proof.md vs §19.13,
- there is genuine ambiguity about whether this is a NEW result vs
  a folkloric corollary (Phase 2 problem).

If Phase 2 confirms novelty, this paper is 80% mature (the proof is
short and clean). If Phase 2 finds the bound stated explicitly in
prior literature, the paper has to be reframed as an exposition or
withdrawn. **60% reflects the substance gap (proof needs expanding)
plus the framing risk.**

### §3.6 Recommended Type

**A theorem paper, short** — perhaps Type A3: conditional improvement
on a classical bound, assembling two known ingredients (Singer +
Cramér). Could also be cast as Type D (meta / framing note) given
the assembly nature, but the *cleanest* presentation is as a 4-page
research note titled e.g. "A conditional Cramér-driven lower bound
for the Sidon size function." Target: Bull. London Math. Soc., or
Integers, or a Math. Comp. note. Phase 2 will determine.

### §3.7 Estimated drafted length

**4–8 pages**. Very short. The proof itself is half a page; what
takes the space is the framing (lower-bound vs upper-bound side,
Cramér variant choice, comparison with §19.6 negative result).

---

## §4. Paper D — Sidon "mnf size ≤ 4" universal (Theorem 23.1)

### §4.1 Precise theorem statement (proof.md §23.1)

**Theorem 23.1 (CΛ, rigorous).** For every $N \ge 1$,
$$m(N) := \max\{|G| : G \subseteq [N]\ \text{is a minimal non-face of}\
  \Delta_{\mathrm{Sidon}}([N])\} \;\le\; 4.$$

Here $\Delta_{\mathrm{Sidon}}([N])$ is the **Stanley–Reisner / abstract
simplicial complex on the ground set $[N] = \{1, 2, \ldots, N\}$ whose
faces are the Sidon subsets**. A **minimal non-face (mnf)** of an
abstract simplicial complex $\Delta$ is a subset $G \subseteq [N]$ that
is not a face of $\Delta$ but every proper subset of $G$ is a face.

**Definition cross-check.** "mnf" is standard Stanley–Reisner /
commutative-algebra terminology, not a CΛ-specific notion:
- A simplicial complex is determined by its mnf list (Stanley–Reisner).
- The Stanley–Reisner ideal $I_\Delta = \langle \prod_{i \in G} x_i :
  G\ \mathrm{mnf}\rangle$ generates $\Delta$.
- For $\Delta = \Delta_{\mathrm{Sidon}}([N])$, the mnfs are the
  minimal Sidon-violating subsets of $[N]$.

This is therefore a **standard combinatorial-commutative-algebra
definition**, NOT a CΛ-invented term. The STATUS-REPORT's hedge
"likely new combinatorial lemma" refers to the *content* of the
universal bound, not to the *definition* of mnf. (Phase 2 will check
whether the bound itself has been recorded.)

### §4.2 Proof analysis

**Outline.** Suppose $G \subseteq [N]$ has $|G| = k \ge 5$ and is a
minimal non-face of $\Delta_{\mathrm{Sidon}}([N])$. Then:
- $G$ is not Sidon (non-face), so there exist $a,b,c,d \in G$ (not
  necessarily distinct) with $a + b = c + d$ and $\{a,b\}\ne\{c,d\}$.
- A Sidon-violating quadruple uses at most 4 distinct elements
  $\{a,b,c,d\} \subseteq G$.
- Since $|G| = k \ge 5$, there exists $e \in G \setminus \{a,b,c,d\}$.
- The subset $G \setminus \{e\}$ has size $k - 1$ and still contains
  $\{a,b,c,d\}$, hence is still non-Sidon.
- This contradicts the minimality of $G$ (since $G \setminus \{e\}$
  is a proper subset that should be a face = Sidon).

Therefore $k \le 4$. $\square$

**Cited classical results.**
- **Stanley–Reisner machinery** (Stanley 1996 *Combinatorics and
  Commutative Algebra* §II): definition of mnf, $I_\Delta$, etc.
  Used only for terminology and context (not in the proof).
- The proof itself uses ONLY the definitions of Sidon (4-element
  parallelogram-equation) and minimal non-face. No further
  classical result.

**Identified gaps / hand-waves.**

- **D-G1 (Sidon-violating quadruple has $\le 4$ distinct elements).**
  A Sidon violation is $a+b=c+d$ with $\{a,b\}\ne\{c,d\}$ as multisets.
  In *integer* (linear) Sidon, the elements $a,b,c,d$ are
  unordered-pair-distinct, but they can have coincidences: e.g.,
  $a+b = a + c$ would force $b = c$, contradicting distinctness;
  $a+a = b+c$ is possible if $a$ is a non-trivial repeat, but since
  $a\in [N]$ and we count *distinct* elements of $[N]$, this case
  is $|\{a,b,c\}|=3$ distinct. Generic case: $|\{a,b,c,d\}|=4$
  distinct. The proof says "involving $\le 4$ distinct elements" —
  this covers both the 3-element and 4-element cases. **Worth a
  sentence in the paper: "The collision $a+b=c+d$ involves at most 4
  distinct elements (3 if $a = c$ or similar repeats, 4 generically).
  In either case $|\{a,b,c,d\}_{\mathrm{set}}| \le 4$."**
- **D-G2 (existence of $e$).** Proof: "Removing any $e \notin
  \{a,b,c,d\}$ (exists since $|G| \ge 5$)" — true: if
  $|\{a,b,c,d\}_{\mathrm{set}}| \le 4$ and $|G| = k \ge 5$, then
  $|G \setminus \{a,b,c,d\}_{\mathrm{set}}| \ge k - 4 \ge 1$, so
  $e$ exists. **Trivial.**
- **D-G3 (linear vs cyclic Sidon).** The proof works verbatim for
  $\Delta_{\mathrm{Sidon}}^{\mathbb Z}([N])$ (linear Sidon, integer
  collisions). For the cyclic version $\Delta_{\mathrm{Sidon}}^{\mathrm{cyc}}([N])$
  (collisions modulo $N$), the same proof works because a cyclic
  Sidon violation also uses $\le 4$ distinct elements. **The
  universality is therefore robust to the linear/cyclic distinction,
  but the paper should state both versions.**
- **D-G4 (small-$N$ sanity check).** What does $m(N) = 4$ vs $m(N) \le
  3$ look like in concrete cases?
  - $N = 3$: $[3] = \{1,2,3\}$. The unique Sidon-violation: any 3-set
    with $a + c = 2b$? Wait — $\{1,2,3\}$: $1+3 = 2+2$, but $2+2$ uses
    $2$ twice, multiset $\{2,2\} \ne \{1,3\}$. Is this a Sidon
    violation? Standard convention: yes, $1+3 = 2+2$ is a non-Sidon
    relation. So $\{1,2,3\}$ is non-Sidon; the proper subsets
    $\{1,2\}, \{1,3\}, \{2,3\}$ are Sidon. Hence $\{1,2,3\}$ is an mnf
    of size 3, so $m(3) \ge 3$, and by Theorem 23.1, $m(3) \le 4$.
  - $N = 4$: $\{1,2,3,4\}$ contains $1+4 = 2+3$, so 4-set non-Sidon.
    Is it a *minimal* non-face? Its proper subsets: $\{1,2,3\}$
    (non-Sidon: $1+3=2+2$), so NOT all proper subsets are Sidon ⟹
    $\{1,2,3,4\}$ is NOT minimal. Minimal non-faces for $N=4$ are
    therefore the size-3 set $\{1,2,3\}$ and similar, giving $m(4)=3$.
  - For larger $N$, mnfs of size 4 do arise (e.g., $\{0,1,3,4\}$ has
    $0+4=1+3$ and is minimal because all 3-subsets are Sidon-checkable
    by hand). So $m(N)$ stabilizes at 4 for $N$ large.
  These checks confirm Theorem 23.1 is **tight** (achieved by 4-element
  mnfs) for $N$ large enough.
- **D-G5 (consequence for Regularity Bridge).** Theorem 23.1 + Hochster
  (W36 Theorem 22.4) gives $\mathrm{reg}(k[\Delta_{\mathrm{Sidon}}([N])])
  \ge m(N) - 1 \le 3$ (lower bound). This is a small number, in
  contrast to $B(N) - 1$ (which is the maximum Sidon size $-1$,
  approximately $\sqrt N$). The Reg Bridge in its naive form
  $\mathrm{reg} = m(N) - 1$ thus claims $\mathrm{reg}$ is universally
  $\le 3$, which conflicts with W25's claimed $\mathrm{reg}(N=13) = 4$.
  **This contradiction is exactly what §23.3 / §23.4 address,
  yielding the corrected statement: $m(N)-1 \le \mathrm{reg} \le B(N)-1$.**
  Theorem 23.1 is the rigorous **lower-bound side** of this sandwich.
  The paper should make clear that Theorem 23.1 is a stand-alone
  combinatorial lemma; its connection to Reg Bridge is a downstream
  application.
- **D-G6 (Theorem 23.1's distinctness from Reg Bridge).** Critical
  framing: Theorem 23.1 does NOT require *any* commutative-algebra
  machinery to state or prove. It is purely combinatorial:
  "minimal Sidon-violating subset has size at most 4." The
  Stanley-Reisner / mnf vocabulary is *helpful for context* but not
  *essential to the proof*. A draft can choose either:
  - (a) Combinatorial framing: "We bound the size of the smallest
    Sidon-violating subset that does not contain another Sidon-
    violating subset" — accessible to combinatorialists with no
    commutative algebra.
  - (b) Stanley-Reisner framing: "We bound $m(N)$ for the Sidon
    simplicial complex" — accessible to commutative-algebra
    audiences.
  Both framings are valid; (a) is more self-contained, (b) is
  appropriate if the paper includes the Reg Bridge discussion.

### §4.3 What's already done

- Theorem 23.1 statement.
- Proof (5 lines, complete and rigorous).
- §23.2: identification that this CONTRADICTS the W35 / W22 earlier
  claim $m(N) = B(N)$ for $N \ge 7$ (which is the F1' synthesis
  failure noted in TIMELINE).
- §23.3: re-evaluation of the $N = 13$ test case (status: still
  undetermined absent Macaulay2 computation).
- §23.4: corrected Reg Bridge sandwich $m(N)-1 \le \mathrm{reg} \le
  B(N)-1$.
- §23.5: Singer symmetry mismatch (linear vs cyclic version of
  $\Delta$).
- §23.6, §23.7: closing-route comparison tables.

### §4.4 What needs to be added before drafting

1. **Tighten the proof** (D-G1, D-G2): spell out the 3-vs-4-distinct-
   elements case and the existence of $e$. Currently 5 lines; could
   stand as 8-10 lines.
2. **Small-case verification table** (D-G4): tabulate $m(N)$ for $N
   \in [1, 20]$ explicitly with one example mnf each. Useful for
   the reader and confirms tightness.
3. **Linear vs cyclic statement** (D-G3): state Theorem 23.1 for
   both $\Delta^{\mathbb Z}_{\mathrm{Sidon}}$ and
   $\Delta^{\mathrm{cyc}}_{\mathrm{Sidon}}$, since the proof works
   for both.
4. **Framing decision** (D-G6): pick (a) pure combinatorial or
   (b) Stanley-Reisner framing. Recommendation: (a), and mention
   the Reg Bridge connection in a Discussion section as motivation /
   downstream application.
5. **Reg Bridge sandwich** (D-G5): include §23.4 as a follow-up
   theorem (or as the main paper if the framing is (b)).
6. **References**: Stanley 1996, Hochster's formula reference,
   citations for $B(N)$, OEIS A005282 for $B(N)$ table.

### §4.5 Maturity

**85%.** This is the most rigorous and self-contained of the five
candidates. The proof is 5 lines, has zero substantive gaps, and is
publishable as-is in a 3-page combinatorics note. The remaining 15%
is framing / context / Reg Bridge sandwich discussion.

The "likely genuinely new combinatorial lemma" hedge in STATUS-REPORT
is a Phase-2 prior-art question. **Substance-wise this paper is the
strongest candidate.**

### §4.6 Recommended Type

**A theorem paper, very short**. Type A1: focused single-result
combinatorial lemma. Could be:
- (a) 3-page note in Electronic J. Combinatorics, or
- (b) 6-8 page paper including the Reg Bridge sandwich (Theorem 23.4)
  and the $N \le 20$ verification table — targeting Discrete
  Mathematics or Annals of Combinatorics.

Recommendation: (b), because the Reg Bridge sandwich adds substantive
content and connects the lemma to a richer commutative-algebra
program. If Phase 2 finds Theorem 23.1 is folklore, then (b) is the
way to extract publishable content (the sandwich Theorem 23.4 is the
genuinely-new compound).

### §4.7 Estimated drafted length

**3–8 pages** depending on framing decision. Option (a): 3-page note.
Option (b): 6–8 pages.

---

## §5. Paper G — Methodology paper on 95-round LLM-driven attack

### §5.1 Precise claim / scope

**Core claim (to be made precise in drafting).** A 94-round
LLM-driven attack on the Erdős-Sidon conjecture produced 0
unconditional Lindström improvements, but yielded:
- 35 audit-verified independent sealings at the Lindström wall (out
  of 42-43 declared sealings),
- 12 Iron Triangle vertices identifying non-sealable structural
  escape axes (Vertex #12 confirmed genuine via empirical
  counterexample),
- 4 confirmed audit failure modes (F1, F1', F1'', F1''') with
  empirical examples,
- a campaign-wide 8/8 prior-downgrade rule for "publishable
  standalone" claims (every such claim has been audit-downgraded),
- one primary novel structural finding W340 (turnpike-uniqueness
  bound, $O(\log\log N)$ preimage count) which itself was downgraded
  from Theorem to Proposition after triple-audit (W347/W348/W349).

This is a **methodology paper**, not a mathematical paper. Target
audience: AI4Math / LLM-for-mathematics research community
(ICML / NeurIPS workshops, AI4Math conferences). NOT pure
math reviewers.

### §5.2 Concrete quantitative claims and their audit status

| Claim | As declared | After triple-audit | Survives? |
|---|---|---|---|
| Rounds | 94 (95 if W352-W353 count) | 94 confirmed | ✓ |
| Sub-agents | 361 cumulative | 361 confirmed | ✓ |
| Declared sealings | 42-43 | only 35 audit-verified; remainder sample-extrapolated | **PARTIAL** |
| Audit cycles | 24 | confirmed | ✓ |
| Iron Triangle vertices | 12 | 12 confirmed + Vertex #12 escape genuine | ✓ |
| Unconditional theorems | 36 | 35 (W340 withdrawn from unconditional) | **DOWNGRADE −1** |
| Unconditional Lindström improvements | 0 | 0 | ✓ (null result robust) |
| W340 as "third structural barrier" | Yes | Withdrawn (D1 Bloom-Sisask transfer fabricated; D2 cited example not Sidon) | **WITHDRAWN** |
| Empirical counterexample $(A, B)$ | Discovered at R94 | Confirmed independently in W348 | ✓ |
| $O(\log\log N)$ turnpike branching | Conjectural with $c_1 \le 12$, $c_1 \le 4$ | Constants unsupported; bound retained as conjecture with $c_1 = O(1)$ unspecified absolute | **RECASTED** |

**Survives strongly:** the round count, sub-agent count, audit cycle
count, sealings-but-with-honest-undercount (35 audit-verified, not
42), the empirical counterexample finding, and the **methodological
finding** that LLM-driven mathematical research has an 8/8 prior-
downgrade rule.

**Does NOT survive:** the "third structural barrier" framing,
unconditional theorem count of 36 (now 35), and explicit constants
in W340.

**Anecdotal but defensible:** the "frame-replication trap of
$O(\log\log N)$" observation (decisions.md Phase 43 / 44), the
characterization of F1/F1'/F1''/F1''' failure modes.

### §5.3 The four failure modes (with examples)

These are listed across decisions.md Phase 40-44 and TIMELINE.md
Rounds 84-94. Concretized:

- **F1 (single-claim defect).** A specific theorem statement contains
  a step that is wrong on its own. Example: W272 row-5 verification
  in W340 §4 falsely claimed centered $m_8$ factors through
  $r_{S-S}$; refuted empirically by W348 with $m_8(A) \ne m_8(B)$
  for the homometric Sidon pair. **F1 is the "your specific claim is
  false" failure mode.**

- **F1' (publishable overstatement / synthesis-overstatement).** A
  paper that aggregates many results overstates the strength of the
  aggregate. Examples: W309 paper v7 (claimed 8 theorems, only 5
  unconditional); W326 paper v9 (claimed 38 unconditional theorems,
  actually 35; claimed 30 sealings, actually 29); W346 v11 errata
  patch (claimed "all 37 sealings verified", actually 7 sampled).
  **F1' is the "your paper-level claim is more than the sum of
  individual claims justifies" failure mode.**

- **F1'' (meta-theorem softening).** A paper claims a "meta-theorem"
  unifying many cases, but the meta-theorem is only verified
  empirically on the cases, not proved abstractly. Example: W317-A
  Iron Triangle Meta-Theorem — claimed across 8 confirmed cases,
  but the abstract statement was never proved, only verified case-
  by-case. W321 audit downgraded W317-A to W317-B survey form.
  W327 D6 demoted F1'' to "F1' at meta-granularity" — i.e., F1''
  is structurally the same as F1' but at a coarser level. **F1'' is
  the "your meta-claim is empirical, not proved" failure mode.**

- **F1''' (frame-replication trap, $O(\log\log N)$).** A specific
  *new* failure mode identified at R93-R94: a result is asserted with
  a quantitative constant (here $O(\log\log N)$ branching slack)
  that *plays the same role across multiple framings* (W340, W340',
  W340-Q, W341, W344, W345). When the underlying lemma (Bloom-Sisask
  transfer) is fabricated, the SAME $O(\log\log N)$ slack appears in
  multiple downstream theorems via implicit citation chains, so a
  defect in ONE place propagates to a *family* of theorems. This is
  not the same as F1' synthesis-overstatement: F1' is about
  aggregating counts, F1''' is about a *single quantitative
  parameter replicating across multiple framings of the same
  underlying construction*.
  **F1''' is the "your constant is the same constant in 5 places
  because they're really one place" failure mode.**
  Note: F1''' is the most novel and is genuinely new at R94.

### §5.4 Other methodology findings (proof.md / TIMELINE / decisions)

- **8/8 prior-downgrade rule.** Every "publishable standalone" claim
  in audit cycles 14-21 has been downgraded by independent audit.
  Empirical rate: 8/8 = 100%. Suggests: "Treat every novel-looking
  result with prior P(BLOCKING defect) ≥ 0.5".
- **9/N audit prior-downgrade rule.** Stated in the task prompt; I
  read this as: among 9 audits of 9 distinct papers, all were
  downgraded. The N here is "9 audits" and the rule is the same
  as 8/8 with extended sample.
- **Empirical counterexample > theoretical construction.** The
  homometric Sidon pair $(A, B)$ was found by *brute-force search*
  in $[0, 25]$, not by theoretical construction. W348's audit
  rediscovered the same pair *independently*, validating both the
  finding and the methodology of "search first, theorize after".
  This is a positive finding: **brute-force empirical search is a
  better attack tool than theoretical construction for finding
  counterexamples in additive combinatorics.**
- **$L^4$ universal recurrence.** §35hh / §29 in proof.md
  documents that all 14 rounds of multi-paradigm attacks converged
  to the same $L^4$ moment identity. This is an additional
  methodology finding: when many different attack frameworks
  produce the same wall, the wall is *intrinsic* to the problem
  (not framework-dependent).
- **Sealing inflation vs honest count.** W340 (37) → W341 (38) →
  W346 (42) → MEMORY (43) → audit-verified 35 — the same campaign
  produced 5 different sealing counts because of citation drift.
  This is itself a methodology lesson.

### §5.5 Identified gaps / hand-waves (substance-only, for Paper G)

- **G-G1 (definitions of sealing, audit, IT vertex).** A methodology
  paper requires precise operational definitions:
  - *Sealing*: an obstruction theorem demonstrating that a specific
    attack framework (e.g., spectral, ergodic, motivic) cannot
    improve Lindström's bound.
  - *Audit*: an adversarial independent sub-agent dispatched to
    find defects in a claimed result.
  - *Iron Triangle vertex*: an attack axis identified as
    non-sealable in the current campaign's framework.
  These are used informally across STATUS-REPORT and decisions; a
  methodology paper needs a formal §2 with one paragraph each.

- **G-G2 (which sealings are audit-verified vs sample-extrapolated).**
  Of the declared 42-43 sealings, only 7 were sample-verified per
  W347 §4 sampling. The paper must state this honestly. Repeated
  W340 / W341 / W346 boasted "verified all 37/42/43" but never
  did the work.

- **G-G3 (the homometric Sidon pair: methodological status).**
  Discovered at R94 (W342, then independently rediscovered by W348).
  Methodologically: was the discovery a "fluke" of the LLM driver
  or systematic? Hypothesis: systematic (the search was *prompted*
  by the audit's adversarial mandate). Worth one §5 paragraph.

- **G-G4 ("treated as fact" vs "needs proof" boundary).** At several
  points in the campaign (e.g., Phase 43.1 promoting W340 from
  Conjecture to Theorem), a result was promoted prematurely. The
  audit-triggered downgrade pattern (Phase 44 retraction)
  demonstrates this. A methodology paper should propose an explicit
  *promotion rule*: e.g., "no Conjecture is promoted to Theorem
  without 2 of 3 independent audits passing."

- **G-G5 (LLM-specific vs methodology-general).** Some findings
  (8/8 prior-downgrade rule, F1/F1'/F1'' failure modes) appear
  specific to LLM-driven research (where many sub-agents produce
  claims that need adversarial cross-checking). Other findings
  (empirical counterexample > theoretical construction; $L^4$
  universal recurrence) are mathematics-side observations that
  could apply to human-driven research too. The paper should
  separate these clearly: §6 "LLM-specific lessons" vs §7
  "Mathematical findings from the campaign".

- **G-G6 (positive vs negative framing).** The campaign produced
  ZERO unconditional Lindström improvements. This is a *null
  result*. A methodology paper must frame the null result
  positively: e.g., "we systematically demonstrate the structural
  rigidity of the Lindström wall via 35 independent sealings, plus
  1 empirically-verified escape axis (Vertex #12)." This is
  honest; the alternative ("we tried hard and failed") is
  defeatist and AI4Math reviewers will reject.

- **G-G7 (reproducibility / artifact submission).** AI4Math papers
  typically require an accompanying GitHub repo with code, logs,
  and audit chains. The campaign's `decisions.md` (1855 lines) and
  `TIMELINE.md` (683 lines) and `proof.md` (>10K lines) already
  serve as logs but need cleanup for public release. A
  reproducibility appendix is essential.

### §5.6 What's already done

- 94 rounds of attacks fully logged in decisions.md / TIMELINE.md
  / proof.md §35hh-§35iii.
- 24 audit cycles, all logged, all with audit raw files in
  `exploration/wild-attempts/`.
- Empirical counterexample $(A, B)$ confirmed twice (W342, W348).
- 4 failure modes (F1, F1', F1'', F1''') catalogued with specific
  examples.
- STATUS-REPORT exists as a near-publication-ready summary.

### §5.7 What needs to be added before drafting

1. **Formal definitions §2** (G-G1): sealing, audit, IT vertex,
   failure mode, prior-downgrade rule.
2. **Honest sealing accounting §3** (G-G2): table of 35
   audit-verified vs 7 sample-verified vs 33 unaudited-
   extrapolated; explicit "claim-versus-audit" diff per claim.
3. **Counterexample methodology §4** (G-G3): how was $(A, B)$
   found? what role did the audit mandate play in the search?
4. **Promotion rule §5** (G-G4): proposed rule for "when does a
   Conjecture become a Theorem in an LLM-driven campaign?" — e.g.,
   "after $\ge 2$ independent audits pass and a $\ge$ 3-round
   stability check."
5. **Failure mode catalog §6** (G-G5): one subsection per F1, F1',
   F1'', F1''' with 2-3 concrete examples each.
6. **Mathematical findings §7** (G-G5): the homometric Sidon pair,
   the $L^4$ universal recurrence, the Vertex #12 escape, the
   doubling-relation invariant. These are the *mathematical*
   outputs of the methodology.
7. **Null-result reframing §8** (G-G6): the structural rigidity of
   the Lindström wall, framed as a *certificate* rather than as a
   *failure to break*.
8. **Reproducibility appendix** (G-G7): how to navigate
   `decisions.md`, `TIMELINE.md`, the 360+ raw files; a GitHub
   release plan.
9. **Citations**: the 8/8 prior-downgrade rule should be compared
   with similar findings in mathematical-software audit literature
   (e.g., Coq/Lean proof checking, formal-methods CI). This is a
   Phase-2 problem.

### §5.8 Maturity

**40%.** The campaign artifacts (proof.md, decisions.md,
TIMELINE.md, 360+ raw files) are extensive and detailed but they
are *logs*, not a *paper*. The 4 failure modes are catalogued
informally but not formally defined. The audit-verification
accounting is honest but scattered across W347/W348/W349/W351.
A methodology paper requires substantial *new writing*: formal
definitions, structural narrative, honest accounting tables,
proposed protocols. The raw material is rich; the synthesis is
absent.

**40% reflects:** raw material substantial (more than enough
content for a paper); written-form synthesis minimal. The paper is
**ready to be drafted** but is NOT in any sense "drafted yet."

### §5.9 Recommended Type

**D methodology / meta paper**. Target venue: an AI4Math workshop
(NeurIPS AI4Math, AAAI Math-AI), or a dedicated section of
*Communications of the ACM* if framed as "LLM-driven mathematical
research: lessons from a 94-round campaign." This is NOT a math
paper; reviewers will not check theorem proofs. They will check:
(a) does the campaign produce non-trivial mathematical findings?
(yes, even with W340 downgraded); (b) are the methodological
claims operationalized? (need work, G-G1, G-G4); (c) are the
results reproducible? (need work, G-G7).

### §5.10 Estimated drafted length

**12–20 pages** workshop / conference style, plus a
reproducibility appendix (5+ pages). The raw input material is
already > 100,000 words across decisions.md / TIMELINE.md / raw
files; the methodology paper is a 10× compression with new
synthesis.

---

## §6. Cross-paper summary

| Paper | Theorem | Source | Maturity | Type | Length | Substance gaps |
|---|---|---|---|---|---|---|
| A | $T_k(S) = n(k(n-1)+1)$ + cyclic counterexample | W355 raw 588 lines | 75% | A theorem | 8–12pp | 2 lemmas, 1 code appendix |
| B | $G(n) \le (n-1)p(n) - \lceil p(n)/2\rceil + 1$ | proof.md §11.1 + §11.7 | 70% | A theorem | 14–20pp | Floor/ceiling tracking, BC variant rewrite |
| C | $F_2(N) \ge \sqrt N - O(\log^2 N)$ Cramér-cond. | proof.md §19.8 | 60% | A short | 4–8pp | Full proof expansion, Cramér variant choice, framing |
| D | Sidon mnf size $\le 4$ | proof.md §23.1 | 85% | A short | 3–8pp | Linear/cyclic statement, $N\le 20$ table, framing decision |
| G | 94-round LLM-driven campaign | STATUS-REPORT + decisions + TIMELINE | 40% | D methodology | 12–20pp | Formal defs, accounting tables, promotion rule, F1-F1''' catalog |

**Recommended drafting priority**: D → A → B → C → G. D is fastest
to ship (85% mature, 3-page note in worst case). A is well-drafted
already. B requires 2-3 days of focused gap-fixing. C is short but
needs honest framing work. G is the most ambitious and the most
material-rich; drafting last to ensure other papers' findings are
fully integrated.

**Cross-paper dependencies.**

- Paper A's homometric Sidon pair $(A,B)$ is referenced as
  empirical evidence in Paper G §7 (mathematical findings).
- Paper D's mnf bound is referenced in Paper B's §11.7 as a
  side-input for understanding the Reg Bridge.
- Paper C's Cramér-conditional bound is comparable with
  Paper B's BHP-unconditional bound; the comparison goes in
  Paper B's discussion or Paper C's framing.
- Paper G references all four other papers as "campaign products."
  No mathematical content of A/B/C/D depends on G.

**Risk register.**

- **Paper A — A-G1, A-G2** are the highest-stakes substance gaps.
  If the doubling-relation mechanism cannot be derived cleanly,
  Theorem 1.2 collapses to "computer-checked empirical
  observation" — still valid but less crisp.
- **Paper B — B-G5** (Bose-Chowla variant) is the substantive gap.
  If $W_i^{(\ell)}$ pairwise distinctness fails for BC sets, the
  Theorem 11.7.BC variant doesn't hold. Recommend re-deriving
  before drafting.
- **Paper C — C-G4, C-G6** are framing risks more than substance
  risks. Substance is one Singer construction + Cramér; that
  works. The risk is Phase 2 finding the chain stated explicitly
  in prior literature (Cilleruelo lectures? Erdős surveys?).
- **Paper D — D-G6** is a framing decision, not a substance gap.
  Choose (a) or (b) and commit.
- **Paper G — G-G2, G-G6** are existential risks. If the
  honest sealing count (35 vs declared 42) is too embarrassing,
  the paper has no leg to stand on. The honest framing per W351
  rescues this: present 35 audit-verified as the *finding*, not
  as a defect.

---

## §7. Closing note

This audit is **substance-only**. Five separate substance audits are
required to take these candidates to LaTeX drafting:

1. Paper A — substance ~75% complete, 2 lemmas + 1 code appendix.
2. Paper B — substance ~70% complete, 1 substantive BC variant
   rewrite + 3 small gaps.
3. Paper C — substance ~60% complete, proof needs expansion + framing
   clarification.
4. Paper D — substance ~85% complete, 1 framing decision + table.
5. Paper G — substance ~40% complete, large synthesis-and-formal-
   definitions task.

**Cumulative substance-gap-fix work**: roughly **2 person-weeks** for
A–D combined, plus **2-3 weeks** for G (the methodology paper is the
largest single drafting task).

Of the five, **Paper D is closest to a clean publication**, **Paper A
is the most novel-feeling**, and **Paper G is the most
methodologically interesting but the most labor-intensive.** Papers B
and C are bread-and-butter conditional / unconditional analytic-number-
theory notes.

This concludes Phase 1c — Agent A substance-strengthening audit. The
companion Agent B packaging audit and Phase 2 novelty / prior-art
audits remain pending.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-19
