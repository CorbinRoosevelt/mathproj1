# Derived-triangle gcds, Beauville characters, and the quarter-character identity

**Status:** exact hand-derived gcd identities; exact consequence of the externally formalized quarter-character theorem; structural synthesis, not a cuboid exclusion. Novelty of the combined presentation is provisional.

## 1. Setup

Let a primitive perfect cuboid have odd edge \(A\), even edges \(B,C\), face diagonals
\[
E^2=A^2+B^2,\qquad F^2=A^2+C^2,\qquad G^2=B^2+C^2,
\]
and space diagonal
\[
D^2=A^2+B^2+C^2.
\]
Use the six pairwise-coprime gcd atoms from the cross-gcd trident:
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
The three q's are pairwise coprime, every prime dividing them is \(1\bmod4\), and all six atoms \(u,v,e,q_A,q_B,q_C\) are pairwise coprime.

There are three derived right triangles:
\[
(AD,BC,EF),\qquad (BD,AC,EG),\qquad (CD,AB,FG).
\]
For example,
\[
(AD)^2+(BC)^2=(A^2+B^2)(A^2+C^2)=(EF)^2.
\]

## 2. Exact gcd decomposition

Define
\[
K_A=\gcd(AD,BC),\quad K_B=\gcd(BD,AC),\quad K_C=\gcd(CD,AB).
\]
Then
\[
\boxed{K_A=uvq_Bq_C,\qquad
K_B=veq_Aq_C,\qquad
K_C=ueq_Aq_B.}
\]

**Proof of the first identity (prime-by-prime).** Fix a prime \(p\). Since \(\gcd(A,B,C)=1\), at most two of the three edges are divisible by \(p\).

- If \(p\mid A,B\), then \(p\nmid C\), and \(D^2=A^2+B^2+C^2\) gives \(p\nmid D\). Thus the p-valuation in \(\gcd(AD,BC)\) is \(\min(v_p(A),v_p(B))=v_p(v)\).
- If \(p\mid A,C\), the contribution is exactly \(v_p(u)\), by symmetry.
- If \(p\mid B\) but \(p\nmid A,C\), then \(p\nmid A\), and \(D^2=B^2+F^2\) shows \(p\mid D\) exactly when \(p\mid F\). The contribution to \(\gcd(AD,BC)\) is \(\min(v_p(D),v_p(B))=\min(v_p(F),v_p(B))=v_p(q_B)\). The valuation equality follows from \(D^2=B^2+F^2\): if the two summand valuations differ, the valuation of \(D\) is their minimum; if they tie at \(t\), then \(v_p(D)\ge t\), so taking the minimum with \(v_p(B)=t\) still gives \(t\).
- If \(p\mid C\) but \(p\nmid A,B\), the contribution is exactly \(v_p(q_C)\), using \(D^2=C^2+E^2\).
- If \(p\mid B,C\) but \(p\nmid A\), then \(D^2\equiv A^2\not\equiv0\pmod p\), so the contribution is zero.
- All other cases contribute zero.

The pairwise-coprimality of the six atoms prevents overlap between these contributions. This proves \(K_A=uvq_Bq_C\). Cyclic permutation gives the other two identities.

Equivalently, the three gcds of the derived-triangle legs are exactly the three four-atom products already appearing as the Beauville character classes:
\[
[K_A]=[uvq_Bq_C],\quad [K_B]=[veq_Aq_C],\quad [K_C]=[ueq_Aq_B]
\quad\text{in }\mathbb Q^\*/\mathbb Q^{\*2}.
\]
Their product is a square:
\[
K_AK_BK_C=(uveq_Aq_Bq_C)^2.
\]
The three classes are therefore the same three nonzero classes in the two-dimensional square-class plane recorded in the cross-gcd trident note.

## 3. Pulling in the quarter-character theorem

The external Lean project yachi/lean-playground, file LeanPlayground/PerfectCuboid/QuarterCharacters.lean, proves the following for a body cuboid with one chosen edge \(a\), the other edges \(b,c\), corresponding face diagonals \(d,e\), and space diagonal \(g\). With
\[
k=\gcd(ag,bc),\qquad
W=(e+a)(g+e)(d+a)(g+d),
\]
it proves that \(kW\) is a square when \(ag/k\) is odd, and \(2kW\) is a square when \(ag/k\) is even. It derives this from a Gaussian-integer identity and Euclid's parametrization of the primitive derived triangle. The result is formalized externally; the source was inspected, not rebuilt in this repository.

Apply it in the three orientations. Put
\[
W_A=(A+F)(D+F)(A+E)(D+E),
\]
\[
W_B=(B+G)(D+G)(B+E)(D+E),
\]
\[
W_C=(C+G)(D+G)(C+F)(D+F).
\]
Then each \(K_iW_i\) or \(2K_iW_i\) is a square, with the choice determined by the parity of the corresponding quotient (edge times \(D\))/\(K_i\).

For the odd edge \(A\), both \(A\) and \(D\) are odd, and \(K_A\mid AD\); hence \(AD/K_A\) is odd. Therefore
\[
\boxed{K_AW_A\in\mathbb Z^2.}
\]
In particular \([W_A]=[K_A]=[uvq_Bq_C]\). This identifies the odd-edge Beauville character simultaneously as (i) the gcd class of the derived triangle \((AD,BC,EF)\), and (ii) the square class of the four shifted sums in \(W_A\).

## 4. A 2-adic orientation refinement

Because \(A,D,E,F\) are odd, \(u,v,q_A,q_B,q_C\) are odd. The only even atom among the six is \(e=\gcd(B,C)\). Write
\[
\beta=v_2(B),\qquad \gamma=v_2(C).
\]
The gcd decompositions give
\[
v_2(K_B)=v_2(e)=\min(\beta,\gamma),\qquad
v_2(K_C)=v_2(e)=\min(\beta,\gamma).
\]
Since \(D\) is odd,
\[
v_2(BD/K_B)=\beta-\min(\beta,\gamma),\qquad
v_2(CD/K_C)=\gamma-\min(\beta,\gamma).
\]
Consequently the external quarter-character theorem specializes to the exact orientation rule:
- \(K_BW_B\) is a square if \(\beta\le\gamma\), and \(2K_BW_B\) is a square if \(\beta>\gamma\);
- \(K_CW_C\) is a square if \(\gamma\le\beta\), and \(2K_CW_C\) is a square if \(\gamma>\beta\).

Thus:
- if \(v_2(B)=v_2(C)\), all three \(K_iW_i\) are squares;
- if \(v_2(B)\ne v_2(C)\), exactly two of the three \(K_iW_i\) are squares and the one attached to the even edge with larger 2-adic valuation is twice a square.

This is a precise synchronization of the 2-adic branch in the Gaussian quarter-character identity with the unique even atom \(e\) in the six-gcd incidence pattern.

## 5. Literature and novelty assessment

The ingredients are not new:
- the six gcd atoms and their Beauville character products are recorded in this repository's cross-gcd trident note;
- the three nontrivial/pairwise-distinct Beauville character classes and their congruent-number interpretation are in yachi's BeauvilleCharacters.lean and CongruentCharacters.lean;
- the identity \(kW\) or \(2kW\) square is in yachi's QuarterCharacters.lean;
- the modular \(X(8)\)/Beauville framework and the quotient of \(X(8)\times X(8)\) underlying these characters are in Stoll–Testa, The surface parametrizing cuboids, §4.

The crosswalk \(K_A=uvq_Bq_C\), etc., and the resulting explicit allocation of the quarter-character parity branch by \(v_2(B)-v_2(C)\) were not stated in the inspected repository notes or in the source summaries. Exact phrase searches did not locate the combined statement. This supports a **provisional new synthesis**, not a claim of priority or a new nonexistence theorem. The result is a necessary structural identity and does not eliminate any cuboid branch.

The external source also proves a useful methodological limitation: for every modulus \(m>0\), \((m,3,4)\) satisfies all four cuboid equations modulo \(m\), because it reduces to the degenerate box \((0,3,4)\). Thus no single-modulus congruence obstruction can prove nonexistence. This explains why the repository's modulo-125 census is a consistency/crosswalk tool, not a route to a contradiction by itself.

## 6. Next mathematical test

The next useful step is to pull the three \(W_i\) factors back into the master-tuple coordinates and compare their prime valuations with:
\[
gq_A,\quad gq_B,\quad gq_C
\]
(the three E1 normalization gcds), and with the four signed factors \(d_{++},d_{--},d_{+-},d_{-+}\). The immediate target is not another congruence sieve: it is a prime-by-prime compatibility theorem linking the three derived-triangle gcd classes to the E1 Gaussian blocker valuations. Until that is proved, this crosswalk remains structural rather than eliminative.


## Cross-program links (second-generation)

Cross-program links: CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md uses the product K_A K_B K_C square to identify [t_1t_2t_3]=[N]; ATOM_VISIBILITY_MATRIX_2026-12-09.md explains why the character rows add no rank beyond physical incidence; QUARTER_TRIANGLE_PRIME_SUPPORT_AUDIT_2026-12-09.md records prime-local refinements. The Beauville/level-8 bridge to DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md still requires explicit divisor/Galois-coordinate maps.


## Modular X(8) and Gaussian-twist crosslink (2026-12-10)

The detailed literature audit is in LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md. Stoll–Testa identify the global cuboid surface as (X(8)×X(8))/G0 over Q(i); the yachi Lean identities give the three twist classes d1=[2ξ], d2=[ξ²−1], d3=[ξ²+1] and show that the derived-triangle gcd classes correspond to pairwise products d2d3, d1d3, d1d2, with the exact factor-2 correction in the even orientations. In the six-atom basis the three character rows have rank two and sum zero. This supplies the modular square-class interface, but not the still-missing pullback from the master-tuple fibre to X(8) or a prime-by-prime E1 valuation identity.

## Graph-theoretic crosslink

See [K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md](K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md): the six gcd atoms are the edges of (K_4). This note's incidence/character/selector data can be read as cycle-space, cut-space, star-at-(A), or residual-triangle data as specified there. The graph interpretation is support-level and does not upgrade this note's result into a global cuboid obstruction.


## M-82 E1 residual parity crosslink

For p|q_Bq_C, M-82 proves that the E1 residual valuations after removing H=q_Bq_C are {0,2v_p(AD/K_A)} on equal-valuation strata and {0,0} otherwise, with K_A=uvq_Bq_C. Thus the q_B/q_C local square-parity condition is automatic. In the all-odd rank-two T branch, if p|N as well, the exact-one torsion-index theorem forces v_p(D)=v_p(q_i), so the residual pair is zero and p lies in the primitive BC leg of (AD,BC,EF). See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.


## M-82 torsion-index support on the first derived triangle

For p|N in the all-odd rank-two T branch, the M-82 table shows that exactly one of the primitive first-derived-triangle legs AD/K_A and BC/K_A is divisible by p. It is AD/K_A precisely when t_1 is selected; it is BC/K_A when t_2 or t_3 is selected. This sharpens the gcd identity K_A=uvq_Bq_C by attaching the genus-five/Kummer torsion index to a specific leg of the congruent-number triangle. The p|q_B/q_C case uses v_p(D)=v_p(q_i), forced by M-25 plus M-82. No rank or Selmer contradiction follows.


## Perfect-matching organization of the three normalizers

The three gcd formulas \(K_A=uvq_Bq_C\), \(K_B=veq_Aq_C\), \(K_C=ueq_Aq_B\) are the complements of the three leg perfect matchings \((e,q_A)\), \((u,q_B)\), \((v,q_C)\) in the physical K4. Their pairwise gcds are exactly the third matching, and their F2 rows are \(b+c,a+c,a+b\). This makes the existing square-product identity \(K_AK_BK_C=(uveq_Aq_Bq_C)^2\) a K4 incidence identity. Full matrix and Kummer/E1 crosswalk: THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.


## 2026-12-10 crosslink to the legacy Gaussian twist coordinates (M-97)

Combining \(K_A=XY,\ K_B=YZ,\ K_C=XZ\) with M-97's \((c_1,c_2,c_3)=(2^\epsilon Z,Y,X)\) gives the explicit legacy-coordinate formulas
\[
[K_A]=c_2c_3,\qquad
[K_B]=2^\epsilon c_1c_2,\qquad
[K_C]=2^\epsilon c_1c_3.
\]
This expresses the physical derived-triangle squareclasses directly in the old \(Q(i)\)-twist coordinates, without identifying the underlying covering curves. See [M-97](LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md).


## Legacy twist normal form (M-100)

The M-97 Gaussian twist dictionary simplifies the three quarter-character products to
\[
([W_A],[W_B],[W_C])=(c_2c_3,2c_1c_2,c_1c_3),
\qquad [W_AW_BW_C]=[2].
\]
The orientation-dependent square/twice-square rules cancel the \(2^\epsilon\) in \(K_B,K_C\), leaving a fixed middle factor 2. See [LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md).
