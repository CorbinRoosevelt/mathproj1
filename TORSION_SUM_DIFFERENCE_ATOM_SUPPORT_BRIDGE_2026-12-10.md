# Sum–difference factorization and a support constraint on torsion allocation

**Date:** 2026-12-10  
**Status:** exact identities and a proved necessary support restriction. This is a bridge lemma, not a complete atom-to-half-angle map and not a perfect-cuboid obstruction.

## 1. The three rationalized torsion parameters

Use the physical notation
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
The torsion parameters are
\[
t_1=\frac{AD}{EF+BC},\quad
t_2=\frac{BD}{EG+AC},\quad
t_3=\frac{CD}{FG+AB}.
\]

The complementary products factor:
\[
\begin{aligned}
(EF+BC)(EF-BC)
&=(A^2+B^2)(A^2+C^2)-B^2C^2=A^2D^2,\\
(EG+AC)(EG-AC)
&=(A^2+B^2)(B^2+C^2)-A^2C^2=B^2D^2,\\
(FG+AB)(FG-AB)
&=(A^2+C^2)(B^2+C^2)-A^2B^2=C^2D^2.
\end{aligned}
\]
Consequently
\[
\boxed{
t_1=\frac{EF-BC}{AD},\quad
t_2=\frac{EG-AC}{BD},\quad
t_3=\frac{FG-AB}{CD}.}
\]
These are exact rational identities. They are the rationalized forms of the original expressions, not new assumptions.

## 2. Full valuation balance

For any prime p, write
\[
\begin{array}{lll}
\lambda_1=v_p(A)+v_p(D),&
s_1=v_p(EF+BC),&r_1=v_p(EF-BC),\\
\lambda_2=v_p(B)+v_p(D),&
s_2=v_p(EG+AC),&r_2=v_p(EG-AC),\\
\lambda_3=v_p(C)+v_p(D),&
s_3=v_p(FG+AB),&r_3=v_p(FG-AB).
\end{array}
\]
Then
\[
\boxed{r_i+s_i=2\lambda_i,\qquad
v_p(t_i)=\lambda_i-s_i=r_i-\lambda_i.}
\]
In particular:
- t_i is a p-adic unit exactly when r_i=s_i=\lambda_i;
- v_p(t_i)>0 exactly when s_i<\lambda_i (equivalently r_i>\lambda_i);
- v_p(t_i)<0 exactly when s_i>\lambda_i (equivalently r_i<\lambda_i).

Thus the sign of the nonzero torsion valuation is the direction in which the valuation of the product \(A^2D^2\), \(B^2D^2\), or \(C^2D^2\) is unbalanced between its sum and difference factors. This gives an explicit arithmetic variable for the sign-sensitive \(\Delta_i^- / \Delta_i^+\) selection in TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md.

## 3. A new support constraint: the half-angle index must meet a physical endpoint

If p divides neither A nor D, then \(\lambda_1=0\). Since r_1,s_1 are nonnegative integers and r_1+s_1=0, both are zero, so \(v_p(t_1)=0\). Cyclically,
\[
\boxed{
p\nmid AD\Rightarrow v_p(t_1)=0,\quad
p\nmid BD\Rightarrow v_p(t_2)=0,\quad
p\nmid CD\Rightarrow v_p(t_3)=0.}
\]
Equivalently, if \(v_p(t_i)\ne0\), then p divides at least one of the two physical lengths in the corresponding endpoint pair:
\[
\boxed{
i=1\Rightarrow p\mid A D,\quad
i=2\Rightarrow p\mid B D,\quad
i=3\Rightarrow p\mid C D.}
\]
This is a genuine necessary incidence condition, obtained without assuming a Kummer target.

In a rank-two Kummer-T branch where an odd p|N has exactly one nonunit t_i, it restricts the possible index from the physical support of p. For a prime in one of the six gcd atoms, the allowed indices are:

| Physical atom | Lengths divisible by p | T indices not ruled out |
|---|---|---|
| u= gcd(A,C) | A,C | 1 or 3 |
| v= gcd(A,B) | A,B | 1 or 2 |
| e= gcd(B,C) | B,C | 2 or 3 |
| q_A= gcd(A,D) | A,D | 1, 2, or 3 |
| q_B= gcd(B,D) | B,D | 1, 2, or 3 |
| q_C= gcd(C,D) | C,D | 1, 2, or 3 |
| no atom; p divides only A | A | 1 only |
| no atom; p divides only B | B | 2 only |
| no atom; p divides only C | C | 3 only |
| no atom; p divides only D | D | 1, 2, or 3 |

“Not ruled out” is deliberate: divisibility of an endpoint product is necessary, not sufficient. For an atom joining two of A,B,C, the third corresponding t-coordinate is forced to be a p-unit. For an atom incident to D, all three numerators contain D, so this coarse support test does not distinguish the index.

## 4. Exceptional-prime consequences

- **p=3:** Since 3 cannot divide q_A,q_B,q_C, if 3 lies in u, v, or e, the table rules out respectively t_2, t_3, or t_1. Combined with the all-odd T result that exactly one t_i is nonunit, this narrows the already unique index to a two-element set. If 3 divides no atom and divides only one of A,B,C, the index is forced. If it divides only D, this support lemma alone gives no index.
- **p=5:** The unique-5-atom theorem means the table applies to exactly one of u,v,e,q_A,q_B,q_C. If the 5-atom is u,v,e, one T index is excluded. If it is q_A,q_B,q_C, this coarse endpoint test leaves all three indices possible. The E1 signature and Plick valuation budget remain additional independent constraints.

This is a strict improvement over treating the atom label and T index as wholly unrelated: they are not yet identified, but three of the six atom types exclude one index outright.

## 5. Relation to the six-observation decoder and opposite-pair quotient

M-22 reconstructs the full atom parity vector from six observations. The present lemma is a downstream incidence filter: once the atom containing p is known, it supplies a set of allowed T indices. The opposite-edge pair classes \([u q_B],[v q_C],[e q_A]\) compress the atom data, but do not encode the valuation split \(r_i-s_i\). The new balance equations identify exactly what weighted data are still needed.

The combined pipeline is therefore:
\[
\text{six observations}\to\text{atom parity/support}
\to\text{allowed T-index set}
\to(r_i,s_i)\to\operatorname{sgn}v_p(t_i)
\to\Delta_i^\pm.
\]
The first arrow is M-22; the second is the endpoint-incidence theorem here; the last two use the exact valuation balance above and the existing signed-factor lemma.

## 6. Proof boundary and next questions

The proof uses only the Pythagorean identities and nonnegativity of valuations of integer sums/differences. It does not prove:
- that every allowed index occurs;
- that the index is a deterministic function of the atom;
- a formula for r_i or s_i from the six atom exponents alone;
- an obstruction for any prime or any perfect cuboid.

The main next target is now sharply weighted: in each atom stratum, compute the valuations of \(EF\pm BC\), \(EG\pm AC\), and \(FG\pm AB\), including the cancellation cases. The p=3 and p=5 branches are the first test cases. In particular, an atom label gives the support restriction above, while the valuation *imbalance* \(r_i-s_i\) controls the T sign and the selected signed pair factor.


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## M-28 crosslink — local sum-Kummer fingerprints

The sum–difference identities for `(B+E,B+G,B+D,E+G,E+D,G+D)` give M-28's local valuation-parity table from the physical atom strata. The table refines the endpoint-support condition here and M-24/M-25's unique-index classification, while preserving the distinction between the T-index and the sign of `v_p(t_i)`. See `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md`.
