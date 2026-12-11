# Formula-level literature audit of M-75, M-78, and M-79

**Date:** 2026-12-10  
**Purpose:** direct comparison of the repository's current six-atom, genus-five Kummer, and E1 residual-orientation claims with the closest primary literature. This is a priority-boundary review, not a claim that the underlying cuboid problem is solved.

## 1. M-75: the unique 5-atom and the E1 normalization signature

### 1.1 What the older literature already proves

**Roberts / yachi Lean formalization.** The known result that every Euler brick has an edge divisible by 5 is prior art. The public yachi Lean playground records a theorem IsEulerBrick.five_dvd; its broader cuboid library also formalizes the body-diagonal prime-divisor restriction p≡1 mod 4, Korec's prime-power/two-prime diagonal exclusion, and other classical divisibility facts. This is formalized prior art for the existence of a 5-divisible edge, not for the six-atom E1 signature.

**Thomas Plick (2017), “A New Constraint on Perfect Cuboids,” INTEGERS 17, A3.** Theorem 1 proves that among the seven segment lengths, one is divisible by 25, and among the other six either one more is divisible by 25 or two are divisible by 5. Equivalently, the product of all seven lengths has 5-adic valuation at least four. The proof is a modulo-125 case split on the four square equations. This is prior art for the 5^4 product budget and its seven-length distribution.

Plick's theorem is for a **perfect cuboid** and does not identify which of the six physical gcd atoms carries the 5. The elementary unique-atom statement in the repository is for every **primitive Euler brick**, without requiring an integer body diagonal.

### 1.2 What the repository proves beyond those statements

The six atoms
\[
u=(A,C),\ v=(A,B),\ e=(B,C),\
q_A=(A,D),\ q_B=(B,D),\ q_C=(C,D)
\]
are pairwise coprime. Exactly one contains 5. Its corresponding Pythagorean triple is respectively
\[
(A,C,F), (A,B,E), (B,C,G), (A,G,D), (B,F,D), (C,E,D).
\]
Thus the 5-divisible segment support is localized to one of six triples, not merely to an unspecified edge or a collection of seven lengths.

For the three E1 normalization gcds
\[
h_A=gq_A,\quad h_B=gq_B,\quad h_C=gq_C,
\]
the unique-atom theorem and q_A|g, gcd(g,q_B)=gcd(g,q_C)=1 yield exactly four possible 5-adic support patterns:
\[
\boxed{000,\quad010,\quad001,\quad111.}
\]
When all three are divisible, the equal-valuation case corresponds to a 5 in u,v,e, while v_5(h_A)>v_5(h_B)=v_5(h_C) corresponds to a 5 in q_A. This exact E1-coordinate signature is not stated in Plick or in the yachi result summary reviewed here.

### 1.3 Correct novelty boundary

- Do **not** claim a new theorem that some edge of every Euler brick is divisible by 5.
- Do **not** claim the 5^4 product constraint or its modulo-125 proof.
- Do **not** claim merely that a 5-divisible Pythagorean triple is selected; that is the elementary localization behind the edge-divisibility result.
- The candidate refinement is the exact six-atom support localization and its pullback to the three E1 normalization gcds h_A,h_B,h_C, including the four-pattern signature.
- Plick's theorem can be combined with the unique-atom result: for a hypothetical perfect cuboid, the unique 5-selected triple must carry the entire Plick 5^4 budget. This is a useful consequence, not an independent proof of a new 5-adic obstruction.

## 2. M-78: the physical atom to genus-five Kummer map

### 2.1 What Cipollini already supplies

Cipollini (arXiv:2609.14526) supplies the genus-five master-fibre curve
\[
C_{U,V,W}:\quad y_U^2=T^2+U^2,\quad
y_V^2=T^2+V^2,\quad y_W^2=T^2+W^2,
\]
its four elliptic quotients, explicit correlated half-points, and the Kummer parity lemma. The repository's master-coordinate substitution into this curve and its elliptic quotients is therefore not a new curve construction or a new doubling theorem.

### 2.2 What Korec (1992) adds to the prior-art boundary

Korec's Theorems 3.1–3.3 already factor a selected prime of the common body diagonal in all three body-diagonal right triangles at once and impose a shared quadratic compatibility relation on the three Gaussian allocations. This is direct prior art for simultaneous local Gaussian data on the three body-diagonal triangles.

It does **not** give:
- the genus-five curve or its four elliptic quotients;
- the six half-point sum classes (B+E,B+G,B+D,E+G,E+D,G+D);
- the rank-five Kummer matrix and common-twist kernel;
- the mapping from the six physical gcd atoms to the two-face Kummer support fingerprint.

### 2.3 Current exact contribution and boundary

The repository's M-25/M-28/M-30/M-31 results compose the physical support classification with the genus-five six-sum graph and four elliptic-half Kummer maps. In the stated all-odd rank-two T branch, a physical atom/singleton support determines the unique nonunit t_i, its exact valuation magnitude, and a sparse local sum-Kummer support vector; the full half-Kummer map has a common all-six-edge twist kernel and is injective on the admissible zero-or-one-edge image.

Korec 1992 Theorem 3.1 simultaneously parameterizes the three body-diagonal Gaussian factorizations, which is prior art for that parameterization. A direct page-image check of Theorem 3.2 shows its Q_1+Q_2−Q_3=0 is exactly the existing face equation B^2+C^2=G^2, not an independent three-body compatibility law. The corrected physical indexing is (x_1,y_1)=(B,F), (x_2,y_2)=(C,E), (x_3,y_3)=(A,G), so k_i=0 correspond to q_B,q_C,q_A. The repository's candidate contribution remains the atom-indexed map into Cipollini's specific genus-five half-Kummer coordinates, not a new Gaussian compatibility law.

No local Kummer contradiction follows: the common-twist kernel and zero-vector cases remain, and the theorem is branch-specific.

## 3. M-79: E1 Brahmagupta factors, common content, and signed residual orientation

### 3.1 Exact prior art from Peschmann 2604.28072

Peschmann's Theorem 2.1 proves the two signed Gaussian gcds
\[
g_+=\gcd(am+bn,an+bm),\quad
g_-=\gcd(am-bn,an-bm)
\]
are coprime and satisfy g_+g_-=g=gcd(U_1,U_2), with g_±²|f_1.

Peschmann's Theorem 2.2 proves
\[
f_1=RL,\quad
R=W_1W_2+V_1V_2=(am+bn)^2+(an+bm)^2,
\]
\[
L=W_1W_2-V_1V_2=(am-bn)^2+(an-bm)^2,
\]
and Corollary 2.3 places g_+²|R, g_-²|L. Thus the E1 norm, its Brahmagupta factorization, the two signed Gaussian gcd channels, their disjointness, and their square extraction are all prior art.

### 3.2 Exact prior art from Peschmann 2605.00573

Peschmann's Lemma 4.13 extracts
\[
f_1=g_0^2(\xi^2+\eta^2),\quad
g_0=\gcd(W_1U_2,U_1V_2),\quad (\xi,\eta)=1.
\]
Conjecture 4.14 is E1. Proposition 4.21 proves that the prime supports of the two Gaussian gcds
\[
G_+=\gcd(am+bn,an+bm),\quad
G_-=\gcd(am-bn,an-bm)
\]
are disjoint. These facts must not be claimed as new, and E1 remains a conjecture in that paper.

### 3.3 The exact additional gcd in the repository

The repository identifies
\[
\boxed{H=\gcd(R,L)=q_Bq_C.}
\]
This is a different gcd from Peschmann's g_+,g_- or G_+,G_-. It is the **common content of the two Brahmagupta norm factors**, and it is the product of the two physical cross-atoms q_B,q_C. The proof uses
\[
R+L=2W_1W_2,\quad R-L=2V_1V_2,
\]
together with the primitive-triple gcd exclusions
\[
\gcd(W_1,V_1)=1,\quad\gcd(W_2,V_2)=1,
\]
and the exact physical identifications
\[
q_B=\gcd(W_2,V_1),\quad q_C=\gcd(W_1,V_2).
\]
The cited Peschmann theorems state f_1=RL, the g_± divisibilities, and disjointness of the signed channels; they do not state this physical identity gcd(R,L)=q_Bq_C. It is a genuine extra physical/master-coordinate gcd crosswalk, albeit an elementary one once the six-atom dictionary is known.

The repository further proves that the two coprime quotients R/H,L/H are both squares exactly when the perfect-cuboid condition f_1 is a square. This is the square condition whose failure Peschmann's Conjecture E1 predicts; do not confuse the name of that conjecture with the positive square condition. The q_B/q_C primes are common-content primes, absent from the exclusive G_± channels. They are therefore categorically different from the q_A and g-internal primes, whose torsion sign selects one exclusive E1 side.

### 3.4 The q_B/q_C composition selector is not the residual-side selector

Wongpradit–Sangwisut's Gaussian composition theorem is prior art for the conjugate/direct composition dichotomy. The repository's M-53 translates that theorem to the two E1 representations and identifies q_B/q_C common-content allocation. But M-51's residual selector
\[
\lambda_p=\overline{(W_1W_2/p^h)/(V_1V_2/p^h)}
\]
is not determined by that composition branch. M-54 rewrites it as the physical ratio (EF/BC) reduced after common p-adic normalization on the equal-valuation strata; M-52 gives a 13-adic local countermodel to the tempting equality lambda_p=rho_i.

### 3.5 Correct novelty boundary

- E1, f_1=g_0²(xi²+eta²), f_1=RL, g_±, and the disjoint Gaussian channels are prior art.
- The exact common-content identity H=gcd(R,L)=q_Bq_C, its physical six-atom placement, and the q_B/q_C body-triangle normalizers are the candidate refinement.
- The exact M-41/M-42/M-49 map from q_A/g torsion-sign characters to Peschmann's G_± channels is a separate cross-coordinate refinement.
- The q_B/q_C residual leading-unit ratio lambda_p remains unresolved; neither Peschmann's composition selector nor Korec's abstract k_i labels may be substituted for it without an explicit formula.
- Korec's Theorem 3.2 has now been checked against the primary page image: Q_1+Q_2−Q_3=0 is exactly B^2+C^2=G^2, so it adds no lambda restriction. Theorem 3.1 still gives explicit simultaneous Gaussian parameterizations of the body-triangle slopes; the residual lambda remains lambda=theta_B theta_C and the local 13-adic countermodel survives the Korec congruences.

## 4. Consolidated status

| Repository result | Established prior art | Remaining candidate refinement |
|---|---|---|
| Unique 5-atom | edge divisible by 5; Plick's 5^4 product constraint; local mod-5/mod-125 methods | six-atom identity and exact h_A,h_B,h_C signature |
| Three body-diagonal Gaussian allocations | Korec 1992, Theorems 3.1–3.3 | exact physical q-atom/master/E1/Kummer pullback |
| Genus-five Kummer curve and halves | Cipollini 2026 | atom-indexed local half-Kummer map |
| E1 norm and signed channels | Peschmann 2604.28072/2605.00573 | H=q_Bq_C physical common-content split and torsion-to-channel map |
| q_B/q_C composition | Wongpradit–Sangwisut 2023; translated in M-53 | residual lambda_p orientation/cancellation compatibility |

## 5. Primary-source references

- Korec 1992, full PDF: https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Plick 2017, full PDF: https://math.colgate.edu/~integers/r3/r3.pdf
- Peschmann 2604.28072, full PDF: https://arxiv.org/pdf/2604.28072
- Peschmann 2605.00573, full HTML: https://arxiv.org/html/2605.00573
- Cipollini 2609.14526: https://arxiv.org/abs/2609.14526
- yachi Lean playground: https://github.com/yachi/lean-playground

Primary-source checks in this pass:
- Korec 1992: Lemma 2.2, Theorems 3.1–3.3, Theorem 5.1.
- Plick 2017: abstract, theorem statement, and modulo-125 proof.
- Peschmann 2604.28072: Theorems 2.1–2.2 and Corollary 2.3.
- Peschmann 2605.00573: Proposition 4.10, Lemma 4.13, Conjecture 4.14, Proposition 4.21.
- yachi: repository theorem index for IsEulerBrick.five_dvd and IsPerfectCuboid.prime_dvd_space_diagonal; the underlying Lean source was not independently rebuilt in this review.


## M-82 update to the M-79 boundary

The q_B/q_C residual *orientation* remains open, but the parity part is no longer open: the residual exponents after removing H are 0 or twice the excess p-valuation of D. In the all-odd rank-two T branch they are zero for p|N. The remaining global E1 blocker search should therefore focus on primes outside H. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.
