# Completing the diagonal-atom to torsion-index map

**Date:** 2026-12-10  
**Claim:** M-25  
**Status:** exact local theorem in the all-odd rank-two Kummer-\(T\) branch. Together with M-24 and the support lemma M-23, this completes the prime-support-to-index classification for every odd \(p\mid N\). It is not a global cuboid obstruction.

## 1. Setup and exact identities

Let
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2,
\]
and
\[
t_1=\frac{AD}{EF+BC}=\frac{EF-BC}{AD},\quad
t_2=\frac{BD}{EG+AC}=\frac{EG-AC}{BD},\quad
t_3=\frac{CD}{FG+AB}=\frac{FG-AB}{CD}.
\]
The product-difference identities are
\[
(EF+BC)(EF-BC)=A^2D^2,
\]
\[
(EG+AC)(EG-AC)=B^2D^2,
\]
\[
(FG+AB)(FG-AB)=C^2D^2.
\]
In the all-odd rank-two Kummer-\(T\) branch, every odd prime \(p\mid N\) has exactly one nonunit among \(t_1,t_2,t_3\) (K-02).

The six pairwise gcd atoms are
\[
u=(A,C),\quad v=(A,B),\quad e=(B,C),\quad
q_A=(A,D),\quad q_B=(B,D),\quad q_C=(C,D).
\]
Here \(q_A=\gcd(A,G)\), \(q_B=\gcd(B,F)\), and \(q_C=\gcd(C,E)\) by the right-triangle gcd identities.

## 2. The diagonal-atom theorem

**Theorem.** Let \(p\) be an odd prime dividing \(N\).

- If \(p\mid q_A\), then \(t_1\) is nonunit; hence it is the unique nonunit.
- If \(p\mid q_B\), then \(t_2\) is the unique nonunit.
- If \(p\mid q_C\), then \(t_3\) is the unique nonunit.

**Proof for \(q_A\).** Put
\[
a=v_p(A)>0,\qquad d=v_p(D)>0.
\]
Primitivity and pairwise coprimality of the six atoms imply \(p\nmid B C\). Hence \(E,F\) are also \(p\)-units, and so is \(BC\).

The two integers \(EF+BC\) and \(EF-BC\) cannot both be divisible by the odd prime \(p\): their sum is \(2EF\), a unit. Their product has valuation
\[
v_p((EF+BC)(EF-BC))=v_p(A^2D^2)=2(a+d)>0.
\]
Therefore one factor has valuation zero and the other has valuation exactly \(2(a+d)\). Using the rationalized expression,
\[
v_p(t_1)=v_p(EF-BC)-v_p(AD)
\in\{-(a+d),\, +(a+d)\}.
\]
In particular \(t_1\) is nonunit. K-02 says exactly one \(t_i\) is nonunit, so \(t_2,t_3\) are units. This proves the \(q_A\) case. The cyclic permutations prove the \(q_B\) and \(q_C\) cases. \(\square\)

This proof does not need to resolve cancellation in \(EF\pm BC\): the product identity and oddness of \(p\) force the two valuations to be \(0\) and \(2(a+d)\), in some order.

## 3. The D-only stratum is impossible in this branch

Suppose \(p\mid D\) but \(p\nmid ABC\). Write \(d=v_p(D)>0\). For each \(i\), the corresponding two factors in the product-difference identity have product valuation \(2d\). For example, \(BC\) is a \(p\)-unit; if \(EF\) were divisible by \(p\), then \((EF+BC)(EF-BC)\equiv-(BC)^2\not\equiv0\pmod p\), a contradiction. Thus \(EF\) is a unit, and the same argument shows \(EG\) and \(FG\) are units. Since \(p\) is odd, exactly one factor in each sum/difference pair has valuation zero and the other has valuation \(2d\). Thus
\[
v_p(t_1),\ v_p(t_2),\ v_p(t_3)\in\{-d,+d\}.
\]
All three torsion parameters would be nonunits, contradicting K-02.

Therefore:
\[
\boxed{\text{In the all-odd rank-two T branch, no odd }p\mid N
\text{ can divide only }D.}
\]
This is a branch-specific exclusion of a prime-support stratum, not an exclusion of the branch itself.

## 4. Complete index classification by physical support

Combining M-23, M-24, and the diagonal theorem gives the following complete table for odd \(p\mid N\) in the all-odd rank-two T branch.

| Prime support | Unique nonunit parameter | Reason |
|---|---|---|
| \(u=(A,C)\) | \(t_1\) if \(v_p(A)>v_p(C)\); \(t_3\) if \(v_p(C)>v_p(A)\) | M-24 |
| \(v=(A,B)\) | \(t_1\) if \(v_p(A)>v_p(B)\); \(t_2\) if \(v_p(B)>v_p(A)\) | M-24 |
| \(e=(B,C)\) | \(t_2\) if \(v_p(B)>v_p(C)\); \(t_3\) if \(v_p(C)>v_p(B)\) | M-24 |
| \(q_A=(A,D)\) | \(t_1\) | M-25 diagonal theorem |
| \(q_B=(B,D)\) | \(t_2\) | M-25 diagonal theorem |
| \(q_C=(C,D)\) | \(t_3\) | M-25 diagonal theorem |
| only \(A\) | \(t_1\) | M-23; neither \(BD\) nor \(CD\) contains \(p\) |
| only \(B\) | \(t_2\) | M-23; neither \(AD\) nor \(CD\) contains \(p\) |
| only \(C\) | \(t_3\) | M-23; neither \(AD\) nor \(BD\) contains \(p\) |
| only \(D\) | impossible | all three \(t_i\) would be nonunits |

For an ordinary-edge atom, the two endpoint valuations are unequal because \(p\mid N\) makes their sum odd. The larger endpoint valuation chooses the index corresponding to that endpoint among \(A,B,C\). For a diagonal atom, the index is simply the physical endpoint \(A,B,C\) shared with \(D\).

Thus the atom-to-index map is no longer open on any of the six atom strata. The only no-atom supports are singleton vertices; three force their matching index and the \(D\)-only case is impossible.

## 5. Signed factor selection: what is and is not resolved

The crosswalk note shows that \(v_p(t_i)>0\) selects \(\Delta_i^-\), while \(v_p(t_i)<0\) selects \(\Delta_i^+\).

- On \(u,v,e\), M-24 proves the selected valuation is positive. Hence the selected factor is \(\Delta_i^-\).
- On \(q_A\), the sign is positive exactly when \(p\mid EF-BC\), and negative exactly when \(p\mid EF+BC\). The \(q_B,q_C\) cases are cyclic.
- On singleton \(A,B,C\), the same sum/difference dichotomy determines the sign in the corresponding index.
- The \(D\)-only stratum is absent.

So the **index** is completely classified by support plus, on ordinary edges, the valuation leader. The signed \(\Delta\)-factor is also explicitly determined by which member of the corresponding sum/difference pair carries \(p\), but that sign is not yet a function of the atom label alone. No unproved sign rule is asserted.

## 6. Interaction with the six-observation matrix

M-22 reconstructs the six atom parities from six observations:
\[
(a,b,c,U,V,X)\mapsto
(u,v,e,q_A,q_B,q_C)
=(U,V,b+V+X+U,a+U+V,X+U,c+b+V+X).
\]
For a prime \(p\mid N\) that lies in one of the six atoms, this identifies its support edge. M-24/M-25 then turn that edge into the unique T-index, using the valuation leader only on \(u,v,e\). The decoder remains an \(\mathbb F_2\) support decoder; it does not recover the endpoint valuation magnitudes needed for M-24 or the sign needed for \(\Delta_i^\pm\).

The K4 graph now carries a natural prime-dependent orientation: orient each ordinary edge \(AB,AC,BC\) toward the endpoint with larger \(p\)-adic valuation, and orient each diagonal edge \(AD,BD,CD\) toward \(A,B,C\), respectively. The D-only vertex support is forbidden. The selected endpoint is exactly the torsion index \(1,2,3\). Thus the physical support graph plus one edge-weight comparison on the ordinary triangle gives the prime's T-index. This is a weighted orientation, not something recoverable from the F2 parity matrix alone.

The resulting layered map is:
\[
\text{six parity observations}
\to\text{K}_4\text{ atom}
\to\text{T-index}
\to\text{signed }\Delta_i^\pm\text{ via sum/difference valuation}.
\]
The last arrow still requires the sum-versus-difference valuation choice.

## 7. Exceptional-prime consequences and limits

- At \(p=5\), exactly one physical atom contains 5 for every primitive Euler brick. If \(5\mid N\) and the all-odd T branch holds, M-24/M-25 identify its unique nonunit \(t_i\). This strengthens the earlier E1 normalization signature by connecting the unique physical 5-atom to a definite torsion index, though the sign still depends on the relevant sum/difference factor.
- At \(p=3\), the atom must be one of \(u,v,e\) if it is an atom prime, because \(3\nmid q_Aq_Bq_C\). M-24 therefore identifies the unique nonunit index from the larger endpoint valuation. The previously proved unequal defect orders of the other two unit \(t\)-coordinates remain an additional local constraint, not a consequence of M-24.
- The theorem is restricted to odd \(p\mid N\) and the all-odd rank-two T target. It does not extend automatically to O-targets, rank-three configurations, or arbitrary torsion branches.
- It supplies no height bound, no contradiction for the remaining T branch, and no proof that any formal local support pattern is globally realized by a perfect cuboid.

## 8. Crosslinks

- M-22: MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md
- M-23: TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md
- M-24: ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md
- Physical graph model: K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md
- Prime and E1 data: E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md
- Local 3-adic refinement: TORSION_T_BRANCH_3_ADIC_ASYMMETRY_2026-12-09.md

The arithmetic identities used here are exact. The matrix-to-index composition is a cross-program synthesis; it does not turn the parity decoder into a valuation decoder or solve the perfect-cuboid problem.


### Corollary: the odd part of N splits across the three physical edges

For each odd prime \(p\mid N\), let \(i(p)\in\{1,2,3\}\) be the unique index of the nonunit torsion parameter. Define the pairwise-coprime squarefree factors
\[
N_i:=\prod_{\substack{p\mid N,\ p\text{ odd}\\ i(p)=i}}p.
\]
The complete support table shows that \(p\mid A\) whenever \(i(p)=1\), \(p\mid B\) whenever \(i(p)=2\), and \(p\mid C\) whenever \(i(p)=3\). Indeed, this is immediate for \(q_A,q_B,q_C\) and singleton \(A,B,C\); for \(u,v,e\) it follows because M-24 selects the endpoint with larger valuation; singleton \(D\) is impossible. Consequently
\[
\boxed{N_{\mathrm{odd}}=N_1N_2N_3,\qquad
\gcd(N_i,N_j)=1\ (i\ne j),\qquad
N_1\mid A,\ N_2\mid B,\ N_3\mid C.}
\]
In particular \(N_{\mathrm{odd}}\mid\operatorname{rad}(ABC)\mid ABC\). This is a global necessary divisibility condition in the all-odd rank-two T branch, not a bound on \(N\), since \(A,B,C\) vary with the cuboid.


## Exact congruent-curve identification (Asiryan rank theorem)

Asiryan's \(D_N:N\eta^2=t-t^3\) has three positive rational points with first coordinates
\[
\frac{AD}{EF+BC},\quad \frac{BD}{EG+AC},\quad \frac{CD}{FG+AB},
\]
which are exactly the \(t_1,t_2,t_3\) used here. Thus M-25 is not merely an analogous allocation: it says that, in the all-odd rank-two T branch, each odd prime \(p\mid N\) is nonunit in exactly one of Asiryan's three point coordinates, and the index selects \(N_i\mid A,B,C\). Asiryan's corrected rank theorem proves that these three points generate a subgroup of rank at least two. The same paper repairs a parity gap in the original Paulsen–West rank-one proof; cite Asiryan for the corrected result. See LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md.


## Genus-five half-point target (M-27)

The completed physical atom-to-T-index map now has a candidate downstream interface: the three elliptic half-points have Kummer coordinates built from the six sums (B+E,B+G,B+D,E+G,E+D,G+D). Determining how the M-25 selected signed factor controls valuations of these sums is the next open bridge; M-27 supplies the exact Kummer factorization, not the valuation theorem. See GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md.


## M-28 crosslink — local valuation fingerprints of the half-Kummer sum graph

`GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md` derives the six sum–difference identities for the second K4 on `(B,E,G,D)`, gives the atom-stratum parity vectors for odd `p|N` in the all-odd rank-two T branch, and computes the stacked `9×6` half-Kummer map. Its rank is 5 with common-twist kernel `(1,1,1,1,1,1)`. The local vectors depend on minimum endpoint valuations in `v,e,q_B,q_C`; singleton `B` retains the exceptional `E+G` bit. The companion audit checks identities and all 64 matrix inputs, not the hand valuation proof. This is not a cuboid obstruction.


## M-32 exact magnitude crosslink

The diagonal-atom proof already gives |v_p(t_1)|=v_p(A)+v_p(D) on q_A, with cyclic analogues for q_B and q_C. M-32 places this alongside the ordinary-edge gap law and singleton-support law, and emphasizes that the sign is not determined by the support atom. See `EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md`.


## M-36 coupled 5-adic sign test
The sign is not selected even after imposing all four coupled Pythagorean square equations in the q_A stratum at p=5. The local example A=25,B=1,C=32 has E²=626,F²=1649,G²=1025,D²=1650, all square in Q_5; the two E-root branches reverse rho_1 and v_5(t_1)=±3 while t_2,t_3 remain units. See `Q_A_5ADIC_TORSION_SIGN_LOCAL_FIBER_2026-12-10.md` (M-36). This does not establish a global integer lift.


## M-82 crosslink: q_B/q_C residuals are automatic

The M-82 common-content theorem sharpens the q_B/q_C rows above. For p|N in the all-odd rank-two T branch, if p lies in q_B or q_C, then the corresponding diagonal atom is the unique torsion index (t_2 or t_3). Any excess v_p(D)>v_p(q_i) would also make t_1 nonunit through the product-diagonal identity, contradicting the exact-one theorem. Hence v_p(D)=v_p(q_i), and both E1 residual valuations are zero. For q_B/q_C primes outside N, the general M-82 formula still makes the residual exponents even. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.
