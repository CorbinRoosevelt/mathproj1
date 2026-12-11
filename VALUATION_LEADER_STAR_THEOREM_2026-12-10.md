# The valuation-leader star theorem for the three matching triangles

**Date:** 2026-12-10  
**Status:** exact geometric theorem for every hypothetical primitive perfect cuboid; its torsion-index interpretation is restricted to the all-odd rank-two Kummer-\(T\) branch. This is a cross-family synthesis of the matching-triangle normalizers, the physical \(K_4\) atom decomposition, and the T-branch index table. It is not a global obstruction or an absolute literature-priority claim.

## 1. Statement

Let \(A,B,C,D\) be the positive integer edges and space diagonal of a primitive perfect cuboid, and let
\[
K_A=uvq_Bq_C,\qquad K_B=veq_Aq_C,\qquad K_C=ueq_Aq_B
\]
be the three exact gcd normalizers. The three primitive Pythagorean triangles are
\[
T_A=(AD/K_A,\,BC/K_A,\,EF/K_A),
\]
\[
T_B=(BD/K_B,\,AC/K_B,\,EG/K_B),\qquad
T_C=(CD/K_C,\,AB/K_C,\,FG/K_C).
\]
For an odd prime \(p\mid N=\operatorname{sf}(ABCD/2)\), put
\[
(a,b,c,d)=(v_p(A),v_p(B),v_p(C),v_p(D)).
\]

**Theorem (valuation-leader star).** Exactly one of the four valuations \(a,b,c,d\) is strictly largest. In each of \(T_A,T_B,T_C\), exactly one of its two legs is divisible by \(p\). The three \(p\)-divisible normalized legs are precisely the three physical \(K_4\) edges incident to the unique vertex with largest \(p\)-adic valuation.

With the six leg coordinates ordered as
\[
(AD/K_A,\,BC/K_A,\,BD/K_B,\,AC/K_B,\,CD/K_C,\,AB/K_C),
\]
the resulting vector is one of the four vertex-star codewords
\[
\begin{aligned}
S_A&=(1,0,0,1,0,1),\\
S_B&=(0,1,1,0,0,1),\\
S_C&=(0,1,0,1,1,0),\\
S_D&=(1,0,1,0,1,0).
\end{aligned}
\]
Here a 1 means that the corresponding normalized leg is divisible by \(p\).

### Three-bit odd-parity selector

In each triangle, encode the choice of its first leg by 1 and its second leg by 0. The four possible selector words, in the order \((T_A,T_B,T_C)\), are
\[
A:100,\qquad B:010,\qquad C:001,\qquad D:111.
\]
Consequently the three selectors always have odd total parity:
\[
\boxed{x_A+x_B+x_C=1\pmod2.}
\]
Equivalently, exactly one or all three of the first legs
\[
AD/K_A,\qquad BD/K_B,\qquad CD/K_C
\]
are divisible by \(p\). This is the four-word odd-parity code of length three (the odd coset of the even-weight subspace). A singleton 1 identifies A, B, or C, while 111 identifies D. In the T branch, the three singleton words correspond to \(t_1,t_2,t_3\) respectively, and 111 is the D-centered \(t_1\) case.

**T-branch corollary.** If, in addition, the all-odd rank-two Kummer-\(T\) hypotheses hold, the star center determines the unique nonunit half-angle index:
\[
A\text{- or }D\text{-star}\Longleftrightarrow t_1,\qquad
B\text{-star}\Longleftrightarrow t_2,\qquad
C\text{-star}\Longleftrightarrow t_3.
\]
The D-only singleton support is then excluded by M-25, but a D-centered star can still arise from the diagonal atom \(q_A=(A,D)\) when \(v_p(D)>v_p(A)\).

## 2. Why the largest valuation is unique

For a primitive Euler brick, the six pairwise gcd atoms
\[
u=(A,C),\quad v=(A,B),\quad e=(B,C),\quad
q_A=(A,D),\quad q_B=(B,D),\quad q_C=(C,D)
\]
are pairwise coprime. Hence an odd prime can divide at most one of these six atoms. Thus its support among \(A,B,C,D\) is either a singleton or one pair.

Because \(p\mid N=\operatorname{sf}(ABCD/2)\) and \(p\) is odd,
\[
a+b+c+d\equiv1\pmod2.
\]
If the support is a singleton, its one positive valuation is the unique maximum. If the support is a pair, the two positive endpoint valuations have odd sum, so they are unequal; the larger is the unique maximum. In particular, this argument also permits singleton \(D\) in the unrestricted geometric theorem.

## 3. Exact valuation calculation

The six unnormalized leg valuations, in the displayed order, are
\[
a+d,\quad b+c,\quad b+d,\quad a+c,\quad c+d,\quad a+b.
\]
The three normalizer valuations are
\[
\begin{aligned}
v_p(K_A)&=\min(a+d,b+c),\\
v_p(K_B)&=\min(b+d,a+c),\\
v_p(K_C)&=\min(c+d,a+b).
\end{aligned}
\]
Therefore the normalized-leg valuations are
\[
\begin{aligned}
\ell_1&=\max(a+d-b-c,0),&
\ell_2&=\max(b+c-a-d,0),\\
\ell_3&=\max(b+d-a-c,0),&
\ell_4&=\max(a+c-b-d,0),\\
\ell_5&=\max(c+d-a-b,0),&
\ell_6&=\max(a+b-c-d,0).
\end{aligned}
\]
For a singleton support at vertex \(X\), these expressions are positive exactly on the three edges incident to \(X\).

For a two-vertex support \(\{X,Y\}\), write the positive valuations as \(r_X,r_Y\). Their sum is odd, so they differ. Substitution into the six expressions shows that the positive normalized-leg positions are exactly the three edges incident to the endpoint with larger valuation. For example, if the support is \(\{A,D\}\), then:
- \(a>d\) gives \(AD,AC,AB\), the A-star;
- \(d>a\) gives \(AD,BD,CD\), the D-star.
The other five edge cases follow by the same explicit permutation of vertex labels. This proves the theorem.

The proof uses only the three exact matching-triangle gcd normalizers and the primitive six-atom support theorem. It does not use the Kummer-\(T\) branch.

## 4. The star code is the \(K_4\) cut code

The four displayed star vectors are the rows of the vertex-edge incidence matrix of \(K_4\), in the chosen edge order. Every row has weight three, and
\[
S_A+S_B+S_C+S_D=0\quad\text{in }\mathbb F_2^6.
\]
The row space has dimension three and is the cut space of \(K_4\); its orthogonal complement is the cycle space.

The geometric theorem says more than the abstract cut-space observation: for each odd \(p\mid N\), the six normalized-leg parity bits are not an arbitrary cut vector. They are one of the four vertex stars, selected by the valuation leader. Thus the prime-local data have a two-stage structure:
\[
\text{physical support (singleton or \(K_4\) edge)}
\;+\;\text{valuation leader}
\longrightarrow
\text{one of four star codewords}.
\]
For an atom-supported prime, the six-atom parity vector is one-hot, but the atom label alone does not select an endpoint. The valuation comparison supplies exactly the missing orientation bit. For singleton support, the atom vector is zero and the vertex support must be read separately; M-22's atom decoder alone does not distinguish the four singleton cases.

## 5. Composition with the torsion and Kummer fingerprints

In the all-odd rank-two Kummer-\(T\) branch, the M-23–M-25 support/index theorem identifies the torsion index from the same valuation leader:
- a largest vertex A or D selects \(t_1\);
- a largest vertex B selects \(t_2\);
- a largest vertex C selects \(t_3\).

The star code therefore gives a geometric encoding of the torsion index across all three derived triangles, while also resolving the A/D ambiguity left by looking at \(T_A\) alone.

This is complementary to the genus-five sum-\(K_4\) Kummer fingerprint. That second \(K_4\) records parity of the six sums \((BE,BG,BD,EG,ED,GD)\); the star code records divisibility of the six normalized legs in the three matching triangles. They are different six-bit spaces. The crossed-visibility table maps physical support to the possible sum-edge and E1 layer; the present theorem adds a branch-independent geometric star code and, in the T branch, a torsion label. No identification of the two \(K_4\) edge spaces is asserted.

## 6. Scope and non-results

- The valuation-leader star theorem holds for odd \(p\mid N\) in any hypothetical primitive perfect cuboid with integral \(D\); it does not require rank two or a T target.
- The torsion-index corollary requires the all-odd rank-two Kummer-\(T\) branch.
- Singleton-D support is allowed by the geometric theorem and gives the D-star; it is excluded only after imposing the T-branch theorem.
- The result gives no sign of \(v_p(t_i)\), no E1 side selector, no Selmer obstruction, and no global contradiction.
- It does not claim arbitrary cut-space vectors are realizable; only the four stars occur in this construction.
- The theorem is a cross-family synthesis. External priority has not been exhaustively searched.

## 7. Crosslinks

- \`THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md\` — earlier T-branch star-code statement; this note removes the T-branch hypothesis from its geometric part.
- \`THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md\` — exact three matching normalizers and their F2 observation rows.
- \`CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md\` — physical atom, sum-Kummer, and E1 crossed-visibility table.
- \`UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md\` — support, torsion magnitude, and genus-five face fingerprint.
- \`K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md\` — physical atom graph and cut/cycle spaces.
- \`DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md\` — T-branch diagonal-atom index classification.
- \`QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md\` — q_B/q_C valuation equality used by the earlier T-branch star proof.



## Global star-divisor corollary

Grouping the odd primes of (N) by their unique leader vertex yields four pairwise-coprime squarefree factors (N_A,N_B,N_C,N_D). For every physical edge (XY), the corresponding normalized matching-triangle leg has exact (N)-supported part \(\gcd(N_{\\mathrm{odd}},L_{XY})=N_XN_Y\). Any two incident legs recover the factor of their common vertex; disjoint legs have coprime (N)-parts. The full statement and proof are in `GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md`.


## Weighted valuation refinement (M-83)

The six exact normalized-leg valuation formulas have a stronger weighted consequence: on every two-vertex atom support with endpoint valuations r,s, the three positive star-leg valuations are (r+s, |r-s|, |r-s|), and the unique sum is on the normalized leg corresponding to the supporting physical atom. Singleton support gives (r,r,r). Thus the weighted star identifies the atom and recovers both endpoint valuations. See WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md and its 480-pattern audit. M-32's T-branch torsion magnitude is an independent check: gap for ordinary atoms, sum for diagonal atoms.
