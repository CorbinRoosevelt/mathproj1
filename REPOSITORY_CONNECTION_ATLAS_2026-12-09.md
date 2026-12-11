# Repository connection atlas and cross-program research agenda

**Snapshot reviewed:** `research/internet-update-2026-12-09`, commit `f106b84c835bb51a1c5285ddf9020c8cd764a3ba`  
**Purpose:** connect the repository's mathematical data, claims, scripts, literature and proof dependencies. This is a synthesis and question-generation document, not a new proof of perfect-cuboid nonexistence.

## 1. Scope and evidence discipline

The current indexed snapshot contains 126 tracked files: 79 research notes, 28 computational scripts, 11 structured-data files, 3 transcript/legacy files, and 5 governance files. The machine-readable registries contain 99 unique source records and 61 claims. Claim statuses include 28 hand proofs in scope, 5 externally reported theorems, 4 external formalization sources inspected but not built locally, 4 identified proof gaps, and conditional, conjectural, computational, bounded, withdrawn, and unverified claims. The original 119-file/87-source/57-claim figures below are historical and are retained only in prior snapshot discussion.

The inventory and the claim registry were parsed and cross-checked:
- all 61 claims' listed `source_files` exist in the 126-entry repository index;
- all 99 source IDs are unique;
- the index's 126-entry count agrees with its actual entry list;
- the index's recorded snapshot commit is `f88e479d48035e14ebeee34ff7751126247f38e1`, while the branch head inspected is `f106b84c835bb51a1c5285ddf9020c8cd764a3ba`. The latter commit finalized updates to the index and selected metadata files; do not mistake the index's snapshot marker for the branch head.

A metadata drift was found: the literature-update paragraph in `research/STATUS.md` says the source registry has 44 records, whereas `research/sources.json`, `research/FILE_CATALOG.md`, and the parsed registry all show 87. The 44-record statement was stale in the earlier snapshot and should be read as historical; the current source registry has 99 records. The global status remains open.

Evidence rules for this atlas:
1. An identity proved in a note is not promoted merely because several scripts reproduce it.
2. A bounded computation is not a universal theorem.
3. External Lean source inspection is not a local kernel-checked result.
4. A conditional abc/Vojta consequence remains conditional.
5. Different geometric models (full box surface, K3 quotient, product-only K3 double cover, semi-perfect surfaces) are not interchangeable without explicit maps and hypotheses.
6. The derived-cuboid operation is classical prior art; only precise new gcd, valuation, or square-class refinements can be claimed as new.

## 2. The common arithmetic substrate: six gcd atoms

For a primitive cuboid with odd edge (A), even edges (B,C), face diagonals (E,F,G), and space diagonal (D), set
[
u=gcd(A,C),quad v=gcd(A,B),quad e=gcd(B,C),
]
[
q_A=gcd(A,G),quad q_B=gcd(B,F),quad q_C=gcd(C,E).
]
The repository proves that these six integers are pairwise coprime. The incidence pattern is

| Length | Gcd atoms forced to divide it |
|---|---|
| (A) | (u,v,q_A) |
| (B) | (v,e,q_B) |
| (C) | (u,e,q_C) |
| (D) | (q_A,q_B,q_C) |

Equivalently,
[
uvq_Amid A,quad veq_Bmid B,quad ueq_Cmid C,quad q_Aq_Bq_Cmid D.
]
Every prime in any (q)-atom is (1\bmod4). Pairwise coprimality makes the six atoms a disjoint prime-support decomposition, not just six unrelated gcds.

### 2.1 The derived-triangle gcds are the complementary four-atom characters

The three derived right triangles are
[
(AD,BC,EF),quad (BD,AC,EG),quad (CD,AB,FG).
]
Their leg-pair gcds are
[
K_A=uvq_Bq_C,quad K_B=veq_Aq_C,quad K_C=ueq_Aq_B.
]
Thus each (K_i) is a four-atom character, complementary to the edge/diagonal incidence in a very specific way.

In the square-class group ( mathbb Q^*/mathbb Q^{*2}), write (k_i=[K_i]). Then
[
k_A+k_B+k_C=0
]
in additive (mathbb F_2)-notation, since every one of the six atoms occurs exactly twice in (K_AK_BK_C). The three classes are pairwise distinct and nonzero under the externally source-inspected yachi/Beauville results; hence they are exactly the three nonzero elements of a two-dimensional (mathbb F_2)-subspace. This is the precise algebraic meaning of the “three-character” pattern in the repository.

The quarter-character theorem further allocates which derived triangle's gcd class is a square versus twice a square according to the 2-adic ordering of the even edges. This connects a global (mathbb F_2) character relation to a local 2-adic orientation. The arithmetic identity is recorded in `DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md`; the quarter-character input is external source inspection, not a locally rebuilt Lean theorem.

### 2.1.1 Exact \(\mathbb F_2\) incidence-matrix calculation

Order the six atoms as \((u,v,e,q_A,q_B,q_C)\). The edge/diagonal incidence matrix is
\[
M=\begin{pmatrix}
1&1&0&1&0&0\\
0&1&1&0&1&0\\
1&0&1&0&0&1\\
0&0&0&1&1&1
\end{pmatrix},
\]
with rows \(A,B,C,D\). Its rank over \(\mathbb F_2\) is exactly 3. The derived-triangle character matrix is
\[
T=\begin{pmatrix}
1&1&0&0&1&1\\
0&1&1&1&0&1\\
1&0&1&1&1&0
\end{pmatrix}.
\]
A direct row calculation gives
\[
T_A=M_A+M_D,\quad T_B=M_B+M_D,\quad T_C=M_C+M_D.
\]
Thus the derived-triangle character rows add **no new row-space dimension** beyond the physical edge/diagonal incidence matrix. The rank of \(T\) is 2, because \(T_A+T_B+T_C=0\), and the stacked matrix \(\binom MT\) still has rank 3.

The kernel of \(M\) has dimension 3, with basis
\[
(1,0,0,1,0,1),\quad(0,1,0,1,1,0),\quad(0,0,1,0,1,1).
\]
In atom language, these are the three square-class relations
\[
[uq_Aq_C],\quad[vq_Aq_B],\quad[eq_Bq_C]
\]
that are invisible to all four length-incidence parities. This calculation separates what is forced by the incidence skeleton from what comes from extra arithmetic: pairwise coprimality, the \(1\bmod4\) support of q-primes, the quarter-character theorem, and the Beauville non-\(2^k\)-square statements are additional information, not consequences of matrix rank alone.

An immediate consequence is a useful interpretation of the derived-triangle gcds:
\[
[K_A]=[AD],\quad[K_B]=[BD],\quad[K_C]=[CD]
\]
in \(\mathbb Q^*/\mathbb Q^{*2}\), because \(K_A=uvq_Bq_C\) and \(AD\) has the same squarefree atom support; similarly for the other two orientations. This is a concise square-class crosswalk between physical lengths and derived-triangle leg-pair gcds.

### 2.2 The half-angle product is the same invariant viewed through elliptic curves

The three derived triangles have common area (ABCD/2). Their half-angle parameters (t_1,t_2,t_3) satisfy
[
Neta_i^2=t_i(1-t_i^2),qquad
t_1t_2+t_1t_3+t_2t_3=1,
]
and the repository proves
[
[t_1t_2t_3]=[ABCD/2]=[N].
]
This square-class identity is the bridge from the six-atom arithmetic to Asiryan's congruent-number invariant. It immediately clarifies one Kummer branch: the all-three-odd O-target product-square condition forces (N=1), which is then excluded by rank zero of (E_1:y^2=x^3-x). The all-three-odd T-target product condition is automatic and therefore cannot be advertised as an obstruction.

The key connection is not merely that “cuboids give three congruent-number points.” It is that the product of the three positive half-angle coordinates has a *known square class*, fixed by the physical volume/diagonal invariant. Any future Kummer argument should normalize every subset-product condition using this identity before doing a parity case split.

### 2.3 The cross-gcd trident is the master-tuple realization of the same six atoms

In the Peschmann master tuple,
[
U_1=a^2-b^2, V_1=2ab, W_1=a^2+b^2,
]
[
U_2=m_0^2-n^2, V_2=2m_0n, W_2=m_0^2+n^2,
]
[
g=gcd(U_1,U_2),quad A=guv,quad B=vV_1,quad C=uV_2.
]
The three E1 normalization gcds are
[
gq_A,quad gq_B,quad gq_C.
]
Since the (q)'s are pairwise coprime, every pair of these three normalization gcds has gcd exactly (g). Further,
[
q_Amid g,qquad gcd(q_B,g)=gcd(q_C,g)=1.
]
The first orientation is internal to the master gcd; the other two are external cross-factors. This asymmetry is a useful invariant to track when comparing the three E1 equations.

The separate master-tuple factorization
[
g_0=delta c,quad
delta=gcd(U_1,U_2),quad c=gcd(W_1,V_2)
]
has (gcd(delta,c)=1) and every prime dividing (c) is (1\bmod4). It gives an explicit Gaussian-split component of the E1 normalization. The open issue is to connect (c) to the signed gcd factors and the physical (q_A,q_B,q_C) orientation strongly enough to force an impossible square or valuation.

### 2.4 Product-only variables are a valuation shadow of the same incidence matrix

Set (x=E-B, y=F-C, z=D-G), with complements (\bar x=E+B,\bar y=F+C,\bar z=D+G). Then
[
x\bar x=y\bar y=z\bar z=A^2,
]
and
[
gcd(x,\bar x)=v,quad
gcd(y,\bar y)=u,quad
gcd(z,\bar z)=q_A.
]
Because (u,v,q_A) are pairwise coprime, for every prime (pmid A), at most one of (v_p(x),v_p(y),v_p(z)) is strictly between (0) and (2v_p(A)). The atom carrying the prime identifies which coordinate can be partial: (v) for (x), (u) for (y), and (q_A) for (z).

The six signed master gcd factors (d_{++},d_{--},d_{+-},d_{-+}) refine this further. In particular (q_A) is coprime to (d_{--}), because that signed class would force the prime into both (x) and (y), contradicting (gcd(x,y,z)=1). Thus a (q_A)-prime can only occupy (d_{++},d_{+-},d_{-+}), with the (z)-coordinate the unique possible partial coordinate. This is a concrete three-way bridge among physical gcds, master-tuple signs, and product-only valuations.

## 3. The key cross-program dependency graph

The following graph records the actual implication structure. A solid arrow means the target follows if the source theorem and its hypotheses are established; a dotted/open arrow is a research gap.

```mermaid
flowchart TD
  A[Primitive perfect cuboid] --> B[Primitive Euler brick]
  B --> C[Peschmann master tuple]
  C --> D[Master square condition]
  D --> E[Additional space-diagonal square condition]
  E --> F[E1 primitive pair has square sum]
  G[Universal E1 blocker] -. would contradict .-> F
  C --> H[Six gcd atoms and signed gcd split]
  H --> I[Three E1 normalization gcds g q_A, g q_B, g q_C]
  H --> J[Product-only one-partial-coordinate rule]
  H --> K[Three derived-triangle Kummer characters]
  K --> L[Half-angle product square class = N]
  L --> M[Rank-two Kummer branches]
  J --> N[Corrected h_1,h_0,s_0 normalization]
  N --> O[ABC radical inequalities]
  O -. missing radical bounds .-> P[Potential contradiction]
  Q[Full box surface] --> R[K3 quotient / Picard-Galois data]
  R -. explicit arithmetic map missing .-> J
  S[Sharipov degree-12 polynomial] --> T[Q_2 factorization and linear-root sieve]
  T -. arithmetic bridge missing .-> C
```

Important distinctions:
- The master-tuple E1 route is a direct global route, conditional only on proving its universal blocker after the external parametrization theorem.
- The product-only route is an independent exhaustive normal form, but the converse's no-bad-prime condition must remain attached.
- Asiryan's fixed-(N) finiteness theorem is not a rank-two-only theorem. The Kummer parity table is rank-exactly-two; rank three is a separate unresolved branch.
- The Sharipov polynomial route targets a rational root, not full irreducibility. The local root sieve has positive CRT survivor density, so finitely many local tests alone cannot finish it.
- The K3/Vojta route currently yields conditional non-density, not nonexistence; all relevant low-genus curves have not been classified.

## 4. Prime-local information that should be fused

### 4.1 The prime 5 is an orientation label, not just a divisibility fact

The repository's exact mod-5 lemma says
[
\\(5\\mid D\\iff 5\\mid q_A\\text{ or }5\\mid q_B\\text{ or }5\\mid q_C\\).
]
Since the (q)'s are pairwise coprime, the orientation is unique. The six atoms plus the known Euler-brick theorem that some segment length is divisible by 5 imply exactly one of the six atoms contains 5. Consequently the three E1 normalization gcds have only the support patterns
[
000,quad010,quad001,quad111
]
in the recorded ordering. Plick's modulo-125 result imposes a stronger seven-length valuation distribution, and the local census confirms the stated alternatives for 2,113 admissible squared-edge triples modulo 125.

New question: can the (5^4)-divisibility of the product of all seven lengths, combined with the unique atom location and the E1 gcd valuations, force a restriction on the *exponents* in the signed factors (d_{pmpm}), rather than merely on which orientation contains 5? The current four support patterns are only zero/nonzero data. An exponent-level refinement could interact with the 15 remaining (p^2q) body-diagonal orbits.

### 4.2 The (1\bmod4) support and the (1\bmod3) support may form a useful local intersection

Every (q_A,q_B,q_C) prime and every prime in the master cross-factor (c) is (1\bmod4). Separately, a prime dividing (gcd(s_0,t)) in the corrected product-only normalization must be (1\bmod3), and must satisfy ((-k/p)=1). A prime in both kinds of support is therefore (1\bmod12) (for odd primes).

New question: is there a proved containment of any nontrivial part of (gcd(s_0,t)) in (q_Aq_Bq_Cc), or do these supports remain disjoint in the actual cuboid configuration? If a containment exists, the (1\bmod12) restriction may be useful. Do not infer this containment from the existing notes; it is precisely the missing statement to investigate.

### 4.3 The 2-adic orientation should be treated as a global label in every model

The odd edge is unique, the two even edges have unequal 2-adic valuations, and the quarter-character theorem assigns the square/twice-square status of the derived-triangle gcd classes according to which even edge has the larger valuation. The M-13 half-angle product identity fixes the total square class. The rank-two Kummer table then allocates prime valuations among the three parameters.

New question: can the three-way quarter-character orientation be translated into an explicit parity condition on the three Kummer coordinates (eta_i) or on their denominator square classes? A successful translation could remove redundant parity cases or expose a rank-two contradiction. It must be derived, not inferred from matching labels.

## 5. Crosswalk to other independent programs

### 5.1 Sharipov polynomial and Peschmann master tuple

Sharipov's third polynomial gives an equivalent rational-root problem in positive coprime parameters ((a,b,u)); its even degree-12 polynomial is monic, so a rational root is an integer. The repository's modular linear-root sieve gives necessary local residue conditions and a positive, very small CRT survivor density. Peschmann's master tuple instead expresses the primitive Euler brick through two Euclid triples and asks for two simultaneous square conditions.

Questions:
1. Can the Sharipov ((a,b,u,t)) be expressed rationally in terms of ((a,b,m_0,n)), or vice versa, on the common dense open locus?
2. If not birational, is there a finite correspondence or common invariant (e.g. a ratio of edge products, a discriminant, or a square class)?
3. Does the Sharipov linear-root condition imply a local condition on (q_A,q_B,q_C), the master gcd (g), or the cross-factor (c)?
4. Can the finite local sieve be strengthened using the *cuboid-specific* gcd incidence data, rather than more primes alone? This is the plausible way around the positive CRT survivor density.

Do not claim a map exists until explicit formulae and inverse/hypothesis checks are written.

### 5.2 Full box surface, theta parametrization, K3 quotient, and product-only K3

The full rational box surface records all seven lengths (three edges, three face diagonals, space diagonal). Stoll–Testa determine its Picard group/Galois action and classify integral curves of degree at most six. Freitag–Salvati Manni give a theta-function parametrization of the box variety. The repository's product-only K3 is a double cover of a plane branched over six lines; the conditional Vojta construction is a further double cover of that K3-related model.

These are not the same surface. The important missing bridge is an explicit rational map from the full box surface (or its theta model) to the product-only ((x,y,z,kappa)) model, including:
- exceptional divisors and boundary components;
- degree and generic fibre;
- behaviour at the 48 singular points of the full box surface;
- action of the relevant automorphism and Galois groups;
- images/preimages of the six split lines and rational pencils already studied;
- whether the map preserves the positive real cuboid region.

Questions:
1. Does the pairwise-difference map ((E-B,F-C,D-G)) extend to a morphism after resolving the full box surface?
2. Which Picard classes map to the six branch lines of the product-only K3?
3. Can Stoll–Testa's low-degree curve classification exclude any of the Vojta exceptional curves after pullback/pushforward?
4. Does the theta parametrization make the master-tuple square conditions into modular forms or theta constants with a usable vanishing theorem?

This is a high-value bridge because it could turn the repository's limited line-pencil analysis into a curve classification inherited from a surface with known Picard data.

### 5.3 Fixed-(N) finiteness, rank obstruction, and the half-angle product identity

Asiryan's fixed-(N) theorem gives finitely many similarity classes for each squarefree (N), with a rank-dependent quantitative bound; the separate rank theorem forces the three cuboid points to generate rank at least two. The half-angle identity ([t_1t_2t_3]=[N]) refines the Kummer bookkeeping but does not bound (N).

Questions:
1. Can the six-atom character subspace force (N) into a restricted family of square classes or congruence classes?
2. Can the three points' rank-two subgroup be shown to have a special saturation index or height pairing forced by the common-area identity?
3. Can the compatibility surface's positive region yield a lower bound on canonical height that conflicts with the quantitative Mordell–Lang upper bound for some (N)?
4. Does the density-zero theorem combine with an independent lower bound on the number of candidate (N)'s to prove an effective finite range? At present no such lower bound is in the repository.

Do not confuse density zero with emptiness, or fixed-(N) finiteness with global finiteness.

### 5.4 abc/Vojta and the corrected support split

The corrected normalization is
[
m=h_1h_0r^2,quad kappa=h_1h_0k,quad
S=(r^2-k)h_1^2s_0^2,quad h_0^2(r^2+k)=s_0^2Q,
]
with (h_0=gcd(x,y)gcd(x,z)gcd(y,z)), (gcd(h_0,s_0)=1), and (t=(r^2+k)/s_0^2). It gives (gcd(t,m)=gcd(t,r)=gcd(t,k)=gcd(t,r^2-k)=1), (tequiv1\bmod8), and the conditional abc triples already recorded.

The one-partial-coordinate theorem suggests a more precise radical decomposition than the current global (operatorname{rad}(m)) bounds: partition primes into one-coordinate and two-coordinate supports, then distinguish the unique partial coordinate. The three pairwise gcds in (h_0) are pairwise coprime, so their radicals are disjoint.

Questions:
1. Can the radical of (m), (r^2-k), or (r^2+k) be expressed as a disjoint product of atom-labelled pieces with controlled exponents?
2. Can the abc triples be chosen separately on the three coordinate supports, giving a product of inequalities rather than one coarse inequality?
3. Does the exact (q_0mid z s_0) correction imply a useful radical bound after taking squarefree parts?
4. Which exceptional curves from the Vojta step can be shown to avoid the positive real region, not merely to be finite in number?

All uses of abc and Vojta remain conditional. No uniform number-field abc or effective Vojta statement is assumed.

### 5.5 Common-hypotenuse (p^2q) orbits and the 5-adic trident

The existing exact discriminant argument closes seven of the 22 externally listed conjugation orbits and leaves 15. The unique 5-atom orientation is a natural additional invariant on this finite frontier.

Question: for each of the 15 representatives, does the associated physical orientation force a 5-adic signature incompatible with Plick's modulo-125 alternatives or with the E1 normalization gcds? This should be a small exact table, not a fresh broad search. First verify that the orbit parametrization retains enough information to identify (q_A,q_B,q_C); if it forgets orientation, refine the orbit action accordingly.

### 5.6 Derived-cuboid prior art and exact novelty boundary

The pairwise-product transform ((A,B,C)mapsto(BC,CA,AB)) and the derived Eulerian-cuboid literature are classical. The repository's possible new contribution is not that transform. The defensible new content lies in:
- exact pairwise-coprime six-atom decomposition;
- three E1 normalization gcds with common gcd exactly (g);
- the one-partial-coordinate theorem and its signed-gcd refinement;
- the derived-triangle four-atom character formulas;
- the total half-angle product square class ([N]);
- the exact 5-adic support signatures.

Each should be stated with its hypotheses and proof status, and novelty claims should be checked against Spohn, Chein, Lagrange, Leech, Paulsen–West, Asiryan, and Stoll–Testa.

## 6. New research questions generated by the combined data

The following are deliberately exploratory. They are questions, not claims of novelty or results.

### Q1. Is there a finite-state local automaton for each prime?

For each prime (p), record:
- its six-atom location (at most one atom, by pairwise coprimality);
- its four signed-gcd location;
- its E1 normalization pattern;
- its valuations in (x,y,z,\bar x,\bar y,\bar z);
- its valuations in (m,kappa,h_0,h_1,s_0,t);
- its derived-triangle Kummer character;
- its local residue class modulo 8, 12, 16, 5, 25, or 125 when relevant.

The existing notes give many pairwise projections of this state. The new task is to enumerate the *joint* state space symbolically and identify forbidden combinations. A finite-state classification may expose an inconsistency invisible in any single projection. Start with (p=2,3,5), then split primes (pequiv1\bmod4), inert primes (pequiv3\bmod4), and primes (pmidgcd(s_0,t)).

### Q2. Is the six-atom incidence matrix a complete invariant of the square-class part?

The (4\times6) edge/diagonal incidence matrix and the (3\times6) derived-triangle character matrix are both over (mathbb F_2). Compute their ranks, kernels, row spaces, and orthogonal complements. Determine exactly which square-class relations are forced by geometry alone and which require the quarter-character theorem, positivity, or the master tuple. This prevents accidental use of a relation that is only true after importing an external theorem.

### Q3. Can the E1 three-orientation system be reduced to two independent equations plus a norm condition?

The three normalization gcds share exactly (g), while (q_Amid g) and (q_B,q_Cperp g). The three physical E1 right triangles are coupled by the same (A,B,C,D). Seek an exact relation among their primitive legs after removing (g) and the (q_i). The target is a two-equation system whose third equation follows from a norm identity—or, alternatively, a proof that no such reduction is possible.

### Q4. Does the (1\bmod4) support admit a Gaussian ideal factorization compatible across all three orientations?

Each (q_i)-prime splits in (mathbb Z[i]). The same prime is represented by a ratio of the other two edges modulo (p), but the three ratios are cyclically coupled by (B^2+C^2=G^2), (A^2+C^2=F^2), (A^2+B^2=E^2). Can these three Gaussian factorizations be multiplied to give a unit or norm equation whose only solutions violate positivity or primitivity? The master cross-factor (c) is a natural first test.

### Q5. Can the prime 5 be upgraded from an orientation marker to a descent prime?

Plick gives a valuation budget across seven lengths; the trident gives a unique atom. Ask whether the unique 5-atom must be in a particular one of the four signed gcd classes, or whether each class forces a different residue of the Euclid parameters modulo (5^k). A descent would require showing that every admissible case forces a strictly stronger 5-adic divisibility on a smaller parameter tuple.

### Q6. Is there a universal height inequality from the product-only (tequiv1\bmod8) condition?

The corrected normalization gives (t=U^2+V^2-W^2), (gcd(t,UVW)=1), and (tequiv1\bmod8). The shared-prime condition (pmidgcd(s_0,t)Rightarrow pequiv1\bmod3) adds a split-prime filter. Can the simultaneous conditions force a lower bound on the radical of (t) relative to (U,V,W), suitable for abc? Avoid assuming that (s_0) is coprime to (m); that stronger claim is withdrawn.

### Q7. Can the rank-three case be attacked using the three nonzero Beauville characters?

The current Kummer method only treats generated rank two. The three character classes span a two-dimensional (mathbb F_2)-space, independent of Mordell–Weil rank. Can they define a canonical 2-descent pairing or a subgroup of the Kummer image whose dimension bounds the rank-three configuration? The aim is not to force rank exactly two, but to derive an obstruction valid when the three points generate rank three.

### Q8. Does the full box surface's Picard lattice control the product-only K3 branch arrangement?

Use Stoll–Testa's Picard/Galois data and Freitag–Salvati Manni's theta parametrization to identify the images of the six branch lines and the coordinate-node pencils. A lattice calculation might show that every rational low-genus curve meeting the positive region belongs to a finite automorphism orbit. That would be a major step toward making the Vojta exceptional set explicit.

### Q9. Can the Sharipov local-root sieve be conditioned on six-atom support?

The modular sieve currently treats arbitrary parameter residues. A perfect cuboid parameter tuple is not arbitrary: it satisfies coprimality, parity, two Pythagorean parametrizations, and the six-atom incidence restrictions. Build the joint local density on the constrained parameter variety, not on all (mathbb F_p^3). It may happen that a prime has a nonempty root-allowing set in the ambient parameter space but an empty intersection with the cuboid locus.

### Q10. Is there a canonical common quotient of the master-tuple, product-only, and theta parametrizations?

Instead of trying to find direct inverse formulae, search for a common invariant variety: perhaps the moduli of the three pairwise right triangles with shared area, together with their square-class character. Construct maps from each parameter space to this moduli object and compare fibres. This could reveal that apparently separate reductions are different covers of one lower-dimensional arithmetic surface.

## 7. Priority order for actual work

1. **Build the prime-local joint-state table** for (p=2,3,5), then symbolic odd-prime classes. This is the fastest path to finding a genuine contradiction or a clean proof of compatibility.
2. **Compute the (mathbb F_2) linear algebra** of the incidence and character matrices, then add only the extra relations supplied by quarter-character and M-13. This will clarify exactly what is geometry versus imported arithmetic.
3. **Crosswalk the 15 (p^2q) orbits with the unique 5-atom orientation**; the search frontier is already finite.
4. **Find an explicit map from the full box surface/theta model to product-only coordinates** and track Picard classes and branch curves.
5. **Attempt the constrained local density for Sharipov's polynomial** using the cuboid-specific parameter equations.
6. **Translate the three quarter-character orientations into Kummer denominator parity**, then reopen the rank-two cases and separately formulate a rank-three descent.
7. **Refine abc radicals by the one-partial-coordinate support decomposition**; do not spend effort on a global inequality before proving the necessary support partition.

## 8. Immediate repository corrections and safeguards

- Correct the stale 44-source count in `research/STATUS.md` to 87.
- Keep `research/repository_index.json` as an exact tracked-file inventory; update its entry count, hashes, sizes, and snapshot marker whenever the indexed files change.
- Add no claim to `research/claims.json` merely for an exploratory question. Add a claim only when it has a precise truth value, scope, evidence, dependencies, and gap.
- Keep all new hypotheses and possible discoveries in this atlas until a proof note exists.
- Retain the correction warning in `PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md`: the old `smid g), (gcd(s,m)=1), (q_0^2mid z), and ((g/s)^2mid m) claims are withdrawn. Use only the corrected (sigma,s_0) statements.
- Never merge the research branch into `main` without explicit authorization.

## 9. Sources anchoring the crosswalk

Core primary and method references already registered in `research/sources.json`:
- Spohn (1974), Chein (1977), Lagrange (1979), Leech (1981): derived-cuboid prior art.
- Paulsen–West (2022): common-area derived triangles and congruent-number elliptic curves.
- Peschmann (2026): standard master tuple, genus-three quartic reductions, E1 conjecture, bounded fibers.
- Cipollini (2026): remaining bounded master-tuple fibers; the p-adic tail package still needs independent audit.
- Asiryan (2026): rank-at-least-two theorem and fixed-(N) finiteness/zero-density results.
- Stoll–Testa (2026): full box surface Picard/Galois structure and low-degree integral curves.
- Freitag–Salvati Manni (2016): theta-function parametrization of the box variety.
- Top–Yui (2008): congruent-number/cuboid survey and historical geometric crosswalk.
- Sharipov (2011): degree-12 polynomial equivalence.
- Plick: modulo-125 divisibility theorem.
- yachi Lean project: Beauville characters and quarter-character theorem, source-inspected but not rebuilt locally.
- Kantharr Lean project: product-only normal form, source-inspected but not rebuilt locally.

External literature status is not upgraded by this atlas. The global perfect-cuboid problem remains open.


## 10. Second-pass connection: torsion-T primes, physical atoms, and Euclid factors

The note TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md joins three previously separate records:
- the all-odd and two-odd Kummer-T exact-one prime allocation for \(p\mid N\);
- the six physical gcd atoms and the four-pattern 5-adic E1 trident;
- the all-odd T identity \(\prod_i m_i(m_i+n_i)=w^2\).

For each odd \(p\mid N\), the unique nonunit half-angle coordinate \(t_i\) and the sign of its valuation select a labelled factor
\[
\Delta_i^-=b_jb_k-a_ja_k\quad\text{or}\quad
\Delta_i^+=b_jb_k+a_ja_k.
\]
The physical six-atom decomposition determines the parity of the total valuation of \(ABCD\), but the atom exponent records only a minimum, not the residual excess parity. The missing incidence theorem is an explicit \(p\)-adic map from atom label and residual exponents to the half-angle index and sign. The apparent six-to-six match between physical atoms and signed pair factors is only a research prompt, not a bijection theorem.

A useful refinement is now proved in the new crosswalk: the six atoms are exactly the six pairwise gcds of \(A,B,C,D\). If \(p\) belongs to \(\lambda=\gcd(L_r,L_s)\), then
\[
v_p(ABCD)=2v_p(\lambda)+|v_p(L_r)-v_p(L_s)|,
\]
so \(p\mid N\) precisely when the two physical valuations differ in parity. If \(p\) belongs to no atom, it divides at most one of the four lengths, and its single valuation decides membership in \(N\).

In the all-odd T case, label the unique even numerator-leg triangle by \(k=3\). The two odd-numerator half-angle fractions are \((m_i-n_i)/(m_i+n_i)\), while the even-numerator fraction is \(n_3/m_3\). Combining the exact denominator identity \(H a_1a_2a_3=N\ell^2\) with M-15's Euclid-factor square gives
\[
[N]=[m_1(m_1-n_1)m_2(m_2-n_2)n_3(m_3+n_3)].
\]
This is an equivalent coordinate expression, not a new obstruction. It identifies the complementary factors whose cross-triangle gcds should be compared with the six physical atoms.

The prime 3 supplies a model local refinement: if \(3\mid N\), the two unit half-angle coordinates have positive odd valuations of \(1-t_j^2\), exactly one equal to the absolute valuation of the exceptional coordinate and the other strictly larger. The note records the atom-to-index and 5-adic versions as open bridge questions.


## 10. Second-generation incidence synthesis: the atom-visibility matrix (2026-12-09)

The new note `ATOM_VISIBILITY_MATRIX_2026-12-09.md` adds a product-only partial-coordinate selector P to the existing six-atom physical incidence matrix M. With columns (u,v,e,q_A,q_B,q_C), P selects v for x, u for y, and q_A for z. These are the only atoms that can support an intermediate valuation in the corresponding product-only coordinate.

The exact F2 calculation is:
\[
\operatorname{rank}(M)=3,\quad \operatorname{rank}(T)=2,\quad
\operatorname{rank}\binom MT=3,\quad
\operatorname{rank}\begin{pmatrix}M\\P\end{pmatrix}=5.
\]
A basis of ker(M) is k_1=(1,0,0,1,0,1), k_2=(0,1,0,1,1,0), k_3=(0,0,1,0,1,1). The selector maps k_1 to (0,1,1), k_2 to (1,0,1), and k_3 to zero. Hence the augmented kernel is exactly the line generated by k_3, i.e. the formal square-class direction [e q_B q_C].

This gives a sharper formulation of the remaining incidence gap: after physical length support and product-only partial-coordinate labels are both recorded, the only undetected formal atom direction is the even-edge common atom multiplied by the two even-edge E1 cross-gcds. The E1 gcds, Kummer signed factors, 5-adic signature, and modular/Picard data are natural sources of additional information capable of detecting this direction, but no such implication is proved yet.

The current indexed snapshot had 124 files before this addition; the index will be refreshed to include the new note and all updated metadata. The earlier 119-file counts above are historical snapshot counts, not current inventory claims.


### E1 completion of the atom-visibility matrix

The E1 normalization identities \(h_i=gq_i\), together with \(q_A\mid g\) and \(q_B,q_C\perp g\), show that the remaining formal kernel direction \([e q_B q_C]\) is detected by either even-edge ratio \(h_B/g=q_B\) or \(h_C/g=q_C\). Over \(\mathbb F_2\), adding the \(q_B\) or \(q_C\) selector to \([M;P]\) raises rank 5 to 6; adding \(q_A\) does not. Thus one even-edge E1 orientation is enough to complete the six-atom support reconstruction. This is a precise cross-program visibility theorem, not an E1 obstruction: the square-sum condition itself remains unresolved.


The residual class has two useful local fingerprints: since all q-primes are 1 mod 4, its 3-adic exponent is nonzero exactly when 3|e; and by the unique-5-atom theorem its 5-adic exponent is odd exactly for the atom orientations e,q_B,q_C. In particular, it separates e from u,v within the equal E1 signatures (000 or equal-valuation 111). See §5.1 of `ATOM_VISIBILITY_MATRIX_2026-12-09.md`.


## 11. Second-generation crosslink expansion

The expanded cross-program navigation and file routing are now maintained in SECOND_GENERATION_CROSSLINK_MATRIX_2026-12-09.md. It adds explicit edges among the product-only m_1 square theorem, the Kummer-T symmetric-square and denominator identities, the master-tuple E1 gcd factorization, the unique-5-atom signature, rank-two split-cubic/Mordell-Weil work, the p^2q orbit frontier, finite-prime sieve limitation, and auxiliary K3 low-genus curve audits. It also records the script/data evidence boundary for each cluster. The central unsolved edge remains physical atom -> half-angle index/sign -> signed Delta factor.


## 12. Third-generation graph interpretation: the six atoms are K4 edges

See `K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md`. The four physical lengths (A,B,C,D) are vertices of (K_4), and the six pairwise gcd atoms are its six edges. The physical incidence matrix (M) is exactly the binary vertex-edge incidence matrix. Its rank 3 and 3-dimensional kernel are therefore the connected-graph rank theorem and the cycle space of (K_4). The three invisible classes ([uq_Aq_C]), ([vq_Aq_B]), ([eq_Bq_C]) are the three triangles through (D). The derived-triangle character rows are cuts (four-edge cuts, also 4-cycles in (K_4)); they lie in the cut space/row space of (M). The product-only selector (P) is the star at the odd vertex (A), leaving exactly the opposite triangle (BCD). Either E1 edge (q_B=BD) or (q_C=CD) detects that last cycle and completes rank six. This explains the existing matrix theorem graph-theoretically; it does not obstruct the E1 square sum.

The graph model also sharpens the prime-local question: each prime is either attached to one edge (a gcd atom) or at most one vertex; when attached to an edge, its contribution to (N) is the parity of the valuation difference across that edge. The remaining open map is a signed colouring from this weighted (K_4) prime state to the unique nonunit half-angle coordinate (t_i) and the selected (Delta_i^\pm).


## 10. Opposite-edge quotient of the derived-triangle character plane (M-20)

The six K4 atoms form three opposite-edge pairs: (u,q_B), (v,q_C), (e,q_A). Set X=[u q_B], Y=[v q_C], Z=[e q_A]. Then K_A=XY, K_B=YZ, K_C=XZ. The 3x3 map H=[[1,1,0],[0,1,1],[1,0,1]] has rank 2 and kernel <(1,1,1)>, so the derived-triangle character plane is the quotient of the three opposite-pair classes by a common twist. This is distinct from the K4 cycle-space kernel and from the M-19 residual class [e q_B q_C]. Full derivation and prime-local target: OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md.


## 11. Joint reconstruction from physical, product-only, and opposite-edge views (M-21)

The six atom coordinates have three complementary projections: physical K4 vertex-edge incidence M, product-only partial-coordinate selector P, and opposite-edge pairing O. The exact joint matrix has rank six and trivial kernel over F2. In fact, only two of the three O rows are needed after M and P. The earlier M+P kernel is precisely the B-C-D triangle, while M+O alone has a two-dimensional kernel. Thus these projections are complementary: neither the opposite-pair quotient nor the product-only selector alone reconstructs all six atom parities, but together with physical incidence they do.

This is the strongest matrix-level reconstruction presently in the repository. It is still only a parity statement. The next step is a weighted lift: retain the full v_p exponents on K4 edges and vertex weights, then derive the valuation of each t_i from the exact rational half-angle formulas. The required cancellation analysis is not done. See JOINT_INCIDENCE_OPPOSITE_PAIR_RECONSTRUCTION_2026-12-09.md, joint_incidence_opposite_pair_audit.py, and claim M-21.


## 12. Minimal six-observation decoder (M-22)

The full M-21 observation stack admits a six-row basis with an explicit inverse: physical incidence of A,B,C; product-only selectors u,v; and the opposite-edge class u q_B. The decoder recovers q_B from (u q_B)/u, then q_A from A, e from B, and q_C from C. This is a useful data-compression result: it identifies the minimal information needed to reconstruct the formal atom-parity vector. It does not show that the decoded parity pattern controls the Kummer-T allocation. The weighted p-adic lift remains the principal bridge. See MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md.


## New bridge: atom support constrains the torsion index (M-23, 2026-12-10)

The exact identities (EF+BC)(EF−BC)=A²D², (EG+AC)(EG−AC)=B²D², and (FG+AB)(FG−AB)=C²D² give t1=(EF−BC)/(AD), t2=(EG−AC)/(BD), and t3=(FG−AB)/(CD). For every prime p, a nonzero valuation of t_i therefore forces p to divide the corresponding endpoint pair. Thus atom u=(A,C) forces t2 to be a p-unit; v=(A,B) forces t3 a unit; e=(B,C) forces t1 a unit. The q-atoms, all incident to D, do not distinguish the three indices by this coarse support test. This is a necessary incidence filter, not a deterministic atom-to-index map. The full valuation balance shows that the remaining information is the imbalance between the sum and difference factors. See TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md.


## Weighted atom-to-torsion index refinement (M-24)

The M-23 endpoint-support filter is now sharpened on the three ordinary-edge atoms. If p|N lies in u=(A,C), v=(A,B), or e=(B,C), the two endpoint valuations have opposite parity by M-18 and are therefore unequal. The endpoint with larger p-adic valuation selects the unique nonunit t-coordinate: A selects t1, B selects t2, C selects t3. This is proved by comparing valuations in EF+BC, EG+AC, FG+AB, with possible cancellation controlled in the denominator of the selected coordinate. See ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md (M-24).

This is the first deterministic part of the six-atom-to-index map. The diagonal atoms q_A,q_B,q_C and primes supported only on D remain open; M-23 alone gives only coarse support there. Do not extrapolate the M-24 rule to q-atoms, O-targets, or rank-three branches.


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## 2026-12-10 literature synthesis crosslink

The new primary-source synthesis is in LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md. It connects Peschmann's genus-three Kummer character and 2-descent to our atom valuation matrix; the bounded master-tuple fiber theorem to the existing E1 parameterization; the conjectural exponent-one Gaussian blocker to the M-25 prime partition; and Sharipov's S3 action to the M-22 decoder. Top–Yui's semi-perfect surfaces and Tou's rational-cuboid parameterizations are explicitly kept separate from the full perfect-cuboid surface.


## 2026-12-10: S3 orbit of M-22 decoder

Added `s3_equivariant_atom_decoder_audit.py`. The six permutations of (A,B,C) transport the M-22 six-row observation basis to six full-rank bases; exhaustive verification checks all 384 permutation/vector pairs. This borrows Sharipov's S3 viewpoint and removes the apparent dependence on the A-star coordinate choice at the level of linear reconstruction.


## Genus-five / correlated Kummer crosslink (M-26)

Cipollini's direct genus-five curve is now tied exactly to the physical and master-tuple coordinates:
\[
(\tau,y_U,y_V,y_W)=(UB/A,UE/A,UG/A,UD/A).
\]
Its four elliptic quotient points are explicit doubles with correlated halves, hence have trivial 2-Kummer classes simultaneously. M-25 translates into \(N_1\mid U_1U/g,\ N_2\mid V_1U/g,\ N_3\mid U_1V/g\). The unresolved bridge is the pullback of the six physical atom divisors to the genus-five curve and their valuations on the four halves. See GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md.


## M-27: second K4 and repeated pairwise-product quotient

The genus-five pairwise elliptic halves give a second (K_4) on the four labels (B,E,G,D), with edge forms (B+E,B+G,B+D,E+G,E+D,G+D). Each quotient half's Kummer vector is the pairwise-product image of three forms, using the same rank-two (H)-matrix and diagonal kernel as the opposite-edge squareclass quotient. The two (K_4) structures are not identified: the first records gcd atoms on ({A,B,C,D}), the second records linear sums on ({B,E,G,D}). M-25 supplies the physical prime-to-T-index map; the missing edge is a valuation-incidence map from original gcd atoms/signed (Δ_i^±) to the six sum forms. See GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md.


## M-28 second-layer incidence map

The original physical gcd K4 and the genus-five sum K4 are now linked locally for odd `p|N` in the all-odd rank-two T branch. M-28 gives a finite atom-to-six-sum parity table and the rank-5 `9×6` map from sum classes to the three elliptic-half Kummer images. Its kernel is the common six-edge twist. The exceptional singleton-B support can contribute only through `E+G`; the other atom strata have at most one explicitly identified potentially odd sum coordinate. No full valuation lift or global obstruction is claimed.


## M-29: four elliptic quotients complete the second K4

M-29 factors the fourth Cipollini half `Q_Sigma` into pairwise products of `(E+G,E+D,G+D)`, the missing face of the sum K4. All four quotient halves together give a `12×6` Kummer incidence map, still rank 5 with the common all-six-edge twist as kernel. The fourth quotient is therefore a consistency face, not an independent linear observation. This completes the square-class incidence architecture but not the local Selmer analysis.


## M-30 two-face local support

For every odd `p|N` in the all-odd rank-two T branch, M-28 gives at most one odd sum-edge parity bit. If nonzero, M-29's four-quotient map places nontrivial half-Kummer vectors on exactly the two triangular faces incident to that edge. The atom-to-edge map is `v→BE`, `e→BG`, `q_A→GD`, `q_B→BD`, `q_C→ED`, singleton `B→EG`; `u` and singleton `A,C` give zero. See `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md`.


## M-32 — exact valuation magnitudes and sign ambiguity

M-23–M-25 identify the unique torsion index from the physical prime-support stratum. M-32 completes the weighted valuation layer: for ordinary-edge atoms the selected |v_p(t_i)| is the endpoint valuation gap; for diagonal atoms it is the endpoint valuation sum; for singleton A/B/C support it is the lone vertex valuation. The sign is not fixed by support or by the valuation leader; it is determined by whether the sum or difference factor carries the high valuation. This corrects the earlier positivity overclaim in the M-24 proof without changing its index classification. The result composes with M-22's atom decoder and M-28–M-31's dual-genus-five-K4 local Kummer support map. See `EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md`.


## Literature archive sweep: Gaussian channels, divisor chart, and global surface

The 2026-12-10 keyword-guided sweep found three useful structural directions. First, Peschmann's E1 paper's Lemma 4.13 is the exact source for the canonical \(g_0\) squareful/squarefree split; repository M-04 refines it into two coprime gcd factors. His Proposition 4.21 supplies two disjoint Gaussian gcd channels that could augment the master-tuple incidence matrix, while leaving residual exponent-two primes not visible to those gcds. Second, Solovyov's archive manuscript supplies a common-odd-leg divisor chart \(X_i=(h^2-f_i^2)/(2f_i)\), but its two proof gaps prevent importing its claimed exclusions; the exact divisor-to-atom map is open. Third, Sato's global cuboid-surface manuscript is geometrically distinct from Cipollini's genus-five master-tuple fibre and remains unverified (AI-generated record and a 92-versus-140 curve-count discrepancy). Details and evidence grades: LITERATURE_ARCHIVE_SWEEP_MATRIX_KUMMER_DIVISOR_2026-12-10.md.


### M-34: prime-local bridge from physical K4 to genus-five quotient faces

The physical gcd-atom support, torsion valuation weight, and second sum-K4 Kummer face support are now combined in `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md`. This is a branch-specific local dictionary, not an identification of the two K4 graphs. The key separation: torsion index/magnitude may be nontrivial while the genus-five half-Kummer parity image is zero. The unresolved variable is the sign/sum-versus-difference factor.


## M-41 Gaussian signed-channel crosslink (2026-12-10)

The q_A torsion sign rho_1 is now identified with Peschmann's Gaussian gcd bundle: rho_1=+1 iff p divides G_-=gcd(am-bn,an-bm)=d_{++}d_{--}, and rho_1=-1 iff p divides G_+=gcd(am+bn,an+bm)=d_{+-}d_{-+}. Peschmann 2604.28072 Theorem 2.1 already gives the disjoint product g_+g_-=g; M-41 resolves the four signed subchannels and links them to M-38. Since G_±²|f1, q_A primes have f1 valuation at least two and cannot be generic exponent-one blockers. See GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md.


## New K4 cut-space bridge from torsion indices

The star-code note `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md` adds a second prime-local K4 vector to the repository atlas. The original six-bit atom vector records the gcd edge supporting p; the new six-bit vector records the normalized leg positions occupied by p across the three primitive matching triangles. In the all-odd rank-two T branch, this second vector is always one of the four vertex-star cut vectors. Its span is the K4 cut space, orthogonal to the cycle space already present in the atom-graph analysis. This is a distinct encoding, not an identification of atom support with leg support.


## M-92 cross-program edge: fifth elliptic weighted sums and the B-star

The fifth elliptic quotient's exceptional weighted pair has product (VE+UG)(VE−UG)=(V²−U²)B². Its odd prime support is now crosslinked to the physical K4: a prime p≡3 or 5 (mod 8) in either weighted form must divide the physical edge B, and in particular a 5-divisor must lie in one of the B-incident gcd atoms v,e,q_B by the one-atom 5-support law. These are exactly the three atoms defining the genus-five B-star cover. The exceptional factor's primes are 1 or 7 mod 8; the former split and the latter remain inert in Q(i). This does not force a 5-divisor to occur and does not add Kummer rank, since the fifth-factor map is affine-dependent by M-91. See WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md.


## M-93 character-theoretic explanation of the fifth-factor opposite-edge collapse

M-89's six half-function divisor characters are the six nonzero vectors of \(\mathbb F_2^3\) other than \(\chi_{UVW}\). Adding the omitted character pairs them as \((\chi_U,\chi_{VW})\), \((\chi_V,\chi_{UW})\), \((\chi_W,\chi_{UV})\). By M-88's physical linear-form map these are exactly the opposite edges \(BE/GD\), \(BG/ED\), \(BD/EG\) of the second K4. M-91's fifth-factor Kummer map collapses exactly these pairs on the sparse one-hot local image. The stabilizer of the omitted character in \(GL(3,2)\) is \(S_4\), acting on the six retained characters as the K4 edge action. This is an exact finite-group crosslink, not an identification of the character data with the physical atom data. See GENUS_FIVE_CHARACTER_K4_OPPOSITE_EDGE_S4_CROSSLINK_2026-12-10.md.


## 11. Main-branch update: a common K3 incidence code (M-94)

The physical opposite-edge compression \(O\) sends the six atom parities to the three perfect-matching classes \(X=[uq_B]\), \(Y=[vq_C]\), \(Z=[eq_A]\). The derived-triangle character map is \(T=HO\). Independently, the genus-five character involution pairs the six sum-K4 edges into \((BG,ED),(BD,EG),(BE,GD)\); the corresponding pair-parity compression is \(\Pi\), and the fifth elliptic quotient's linear Kummer map is \(\Phi=H\Pi\). The shared matrix
\[
H=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}
\]
is the incidence map from the three vertices of \(K_3\) to its three edges. It has rank two and diagonal common-twist kernel. With the explicit matching alignment in M-94, the physical outputs \(K_A,K_B,K_C\) correspond coordinatewise to the three fifth-factor outputs.

This is the most direct algebraic commonality found between the physical atom K4 and the genus-five sum K4: both reduce to the same triangle code after quotienting opposite edges. It does not identify their arithmetic inputs. The next theorem must relate \(Ox\) to \(\Pi s\) prime-by-prime, including valuations and cancellation, rather than infer it from the abstract S4 edge-module equivalence.

See:
- [M-94 matrix derivation](PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md)
- [M-93 character pairing](GENUS_FIVE_CHARACTER_K4_OPPOSITE_EDGE_S4_CROSSLINK_2026-12-10.md)
- [M-84 physical S4 action](S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md)
- [M-20 opposite-edge quotient](OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md)
- [M-91 fifth-factor Kummer map](FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md)
- [M-88 genus-five B-star](GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md)
- [M-83 weighted star](WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md)


## 12. Main-branch update: the legacy Gaussian twist is a physical matching class (M-95)

The consolidated Python package's Gaussian parameter is \(s=(B+iC)/(D-A)\), with rational twist coordinate \(c_1=[s]\). The older docs/20 recorded only that its prime support is contained in the support of \(2\gcd(A,D)\gcd(B,C)\). The physical K4 model identifies \(e=\gcd(B,C)\) and \(q_A=\gcd(A,G)=\gcd(A,D)\). Using \(\gcd(D+A,D-A)=2q_A\), the coprime-square decomposition of \(D\pm A\), and the two Gaussian square orientations of the primitive triangle \((B/e,C/e,G/e)\), one obtains the exact formula
\[
c_1=
\begin{cases}
[2eq_A],&v_2(B)<v_2(C),\\
[eq_A],&v_2(C)<v_2(B).
\end{cases}
\]
So \(c_1\) is the physical opposite-edge class \(Z=[eq_A]\), with a 2-adic correction determined by which of \(B,C\) has smaller 2-adic valuation. This is a concrete bridge between the old \(Q(i)\)-twist project and the six-atom K4 framework. It does not yet identify \(c_2,c_3\), nor does it identify the old genus-17 Selmer descent with the newer genus-five Kummer system.

See [M-95](LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md), its [finite audit](legacy_gaussian_twist_atom_crosswalk_audit.py), and the source definitions in [cuboid/model.py](cuboid/model.py).


## 13. Main-branch update: the BC atom is the only shared 3/5 support channel (M-96)

M-95 gives the legacy Gaussian twist support window \(\{e,q_A\}\). M-92 says a 3- or 5-divisor of the fifth-factor weighted sums \(VE\pm UG\) must divide the physical edge \(B\), whose atom support is \(\{v,e,q_B\}\). The two windows intersect only in \(e=\gcd(B,C)\). For 5, M-75's unique-atom theorem gives the full six-atom possibility table; for 3, the q-atoms are units. This is a precise local-support alignment, not a theorem that 3 or 5 actually divides the weighted sums when it occurs in \(e\).

See [M-96](LEGACY_TWIST_FIFTH_FACTOR_3_5_SUPPORT_INTERSECTION_2026-12-10.md), [M-95](LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md), and [M-92](WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md).


## 14. Main-branch update: the legacy Gaussian twist triple is the physical matching triple (M-97)

The old package's three rational twist classes are not independent of the modern six-atom K4. With \(X=[uq_B]\), \(Y=[vq_C]\), \(Z=[eq_A]\), the exact dictionary is
\[
(c_1,c_2,c_3)=(2^\epsilon Z,Y,X),\qquad
\epsilon=1\iff v_2(B)<v_2(C).
\]
The \(c_1\) coordinate is M-95. The other two follow from the exact norm-square identities for \(E^2+AD-iBC\) and \(F^2+AD+iBC\), with prime-by-prime gcd support \([g_2]_{\rm odd}=[vq_C]\) and \([g_3]_{\rm odd}=[uq_B]\). This puts the legacy \(Q(i)\)-twist model and the physical opposite-edge quotient on a common squareclass input layer. It does not identify their covering curves or Selmer groups.

See [M-97](LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md), [its symbolic audit](legacy_gaussian_full_twist_opposite_edge_audit.py), and [M-94's common K3 incidence operator](PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md).


## 15. Main-branch update: the B-star is a transversal of the legacy twist matchings (M-98)

M-97 identifies the legacy twist supports with the physical opposite-edge pairs:
\[
c_1\sim(e,q_A),\quad c_2\sim(v,q_C),\quad c_3\sim(u,q_B).
\]
For \(p=5\), M-92 and M-75 confine weighted-sum support to the B-star \(\{v,e,q_B\}\), which selects one atom from each pair: \(e\) for \(c_1\), \(v\) for \(c_2\), and \(q_B\) for \(c_3\). At \(p=3\), M-92 only forces \(3\mid B\); the possible overlaps are \(c_1/e\) and \(c_2/v\), with \(c_3\) excluded. This is a precise support alignment, not a valuation equality or Kummer-sign relation.

See [M-98](LEGACY_TWIST_BSTAR_OPPOSITE_MATCHING_TRANSVERSAL_2026-12-10.md), [M-97](LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md), and [M-92](WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md).

## 16. Main-branch update: a three-way common K3 interface (M-99)

M-94's physical derived-triangle map \(T=HO\) and genus-five fifth-factor map \(\Phi=H\Pi\) share the same \(K_3\) incidence operator \(H\). M-97 identifies the legacy Gaussian twist triple with the matching-character vector by
\[
(X,Y,Z)=(c_3,c_2,2^\epsilon c_1).
\]
The older \(Q(i)\) twist coordinates are therefore a third chart on the same three-coordinate squareclass interface. This does not identify the two M-94 precompressions or the underlying covering curves/Selmer groups.

See [M-99](LEGACY_TWIST_COMMON_K3_MATCHING_INTERFACE_2026-12-10.md), [M-94](PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md), and [M-97](LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md).


## 17. Main-branch update: quarter-character normal form in legacy twist coordinates (M-100)

M-97's full twist dictionary and the three derived-triangle quarter-character rules combine to give
\[
([W_A],[W_B],[W_C])=(c_2c_3,2c_1c_2,c_1c_3).
\]
The branch-dependent 2-adic factors cancel, leaving a fixed factor 2 in the middle coordinate; the product is always \([2]\). Removing that middle factor recovers the same M-20 \(K_3\) pairwise-product operator. This is a new exact coordinate synthesis, not an obstruction.

See [M-100](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md), [M-97](LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md), and the [derived-triangle quarter-character crosswalk](DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md).


## 18. Main-branch update: legacy Gaussian and modular \(X(8)\) parameters coincide (M-101)

The exact cuboid identity
\[
\frac{B+iC}{D-A}=\frac{A+D}{B-iC}
\]
shows that the legacy Gaussian parameter is precisely the modular \(X(8)\) parameter \(\xi\). Their twist classes satisfy \((d_1,d_2,d_3)=(2c_1,c_3,c_2)=(2^{1+\epsilon}Z,X,Y)\). In the modular chart, M-100's quarter-character triple is \((d_2d_3,d_1d_3,2d_1d_2)\). This is a squareclass-level bridge, not an equivalence of the covering curves.

See [M-101](LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md), [M-100](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md), and [the X(8) literature crosswalk](LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md).


## 19. Main-branch update: exceptional primes in modular twist coordinates (M-102)

M-101 identifies the modular twist windows as \(d_1\sim\{e,q_A\}\), \(d_2\sim\{u,q_B\}\), and \(d_3\sim\{v,q_C\}\). If 5 divides a fifth-factor weighted sum, M-92 and M-75 select exactly one of \(e,q_B,v\), hence exactly one modular twist and two quarter-character \(W\)-classes. At 3, only the \(d_1/e\) and \(d_3/v\) channels can be shared with a weighted sum; \(d_2/u\) is excluded.

See [M-102](LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md), [M-101](LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md), and [M-100](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md).


## 20. Main-branch update: E1 normalization signatures through modular exceptional-prime channels (M-103)

For 5 dividing a fifth-factor weighted sum, the B-star leaves atoms \(e,q_B,v\), corresponding to modular twists \(d_1,d_2,d_3\). Their E1 normalization support is \(000/111,010,000/111\), respectively; only \(000,010,111\) can occur. At 3, all E1 normalization gcds have equal valuation because the q-atoms are 3-units.

See [M-103](LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md), [M-102](LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md), and [the E1 5-adic signature](E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md).
