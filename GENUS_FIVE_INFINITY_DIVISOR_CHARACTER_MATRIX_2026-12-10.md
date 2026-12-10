# The genus-five infinity divisor matrix is the seven-character Hadamard table

**Date:** 2026-12-10  
**Status:** exact divisor calculation on the smooth genus-five model and exact finite character-matrix identity. This is a structural crosslink, not a new Selmer obstruction or a reconstruction of the full-five descent.

## 1. Eight rational points at infinity and the sign group

Let
\[
C:\quad y_U^2=\tau^2+U^2,\quad
y_V^2=\tau^2+V^2,\quad
y_W^2=\tau^2+W^2,
\]
with nonzero, pairwise distinct \(U^2,V^2,W^2\). Its degree-eight map to the \(\tau\)-line has eight rational points at infinity, indexed by
\[
\epsilon=(\epsilon_U,\epsilon_V,\epsilon_W)\in\{\pm1\}^3,
\qquad
y_i/\tau\longrightarrow\epsilon_i.
\]
The deck group \(G=(\mathbb Z/2)^3\) changes the three signs independently and acts regularly on these eight points.

Use the six Kummer half-functions
\[
L_U=\tau+y_U,\quad L_V=\tau+y_V,\quad L_W=\tau+y_W,
\]
\[
S_{UV}=y_U+y_V,\quad S_{UW}=y_U+y_W,\quad S_{VW}=y_V+y_W.
\]
They have no zeros on the affine chart: \(L_i=0\) would imply \(U_i^2=0\), while \(S_{ij}=0\) would imply \(d_i^2=d_j^2\). Their divisors are therefore supported entirely at infinity.

## 2. Exact divisor orders

Put \(s=1/\tau\). At the point \(P_\epsilon\),
\[
y_i=\epsilon_i s^{-1}\left(1+\frac{d_i^2}{2}s^2+O(s^4)\right).
\]
For \(L_i=s^{-1}(1+\epsilon_i\sqrt{1+d_i^2s^2})\):
- if \(\epsilon_i=+1\), the leading term is \(2s^{-1}\), a simple pole;
- if \(\epsilon_i=-1\), the leading term is \(-d_i^2s/2\), a simple zero.

For \(S_{ij}\), equal signs give a simple pole; opposite signs cancel the \(s^{-1}\) term and leave a nonzero multiple of \(s\), a simple zero. Thus
\[
\boxed{
\operatorname{ord}_{P_\epsilon}(L_i)=-\epsilon_i,\qquad
\operatorname{ord}_{P_\epsilon}(S_{ij})=-\epsilon_i\epsilon_j.
}
\]
The six divisor coefficient vectors are exactly the negatives of the six nontrivial characters
\[
\chi_U,\chi_V,\chi_W,\chi_{UV},\chi_{UW},\chi_{VW}
\]
of weights one and two in \(\widehat G\cong\mathbb F_2^3\).

## 3. The 8-by-8 Hadamard character matrix

Order the infinity points as
\[
+++,\ ++-,\ +-+,\ +--,\ -++,\ -+-,\ --+,\ ---,
\]
and the characters as
\[
1,\ \chi_U,\chi_V,\chi_W,\chi_{UV},\chi_{UW},\chi_{VW},\chi_{UVW}.
\]
Their evaluation matrix is
\[
\mathcal H_8=
\begin{pmatrix}
1&1&1&1&1&1&1&1\\
1&1&1&-1&1&-1&-1&-1\\
1&1&-1&1&-1&1&-1&-1\\
1&1&-1&-1&-1&-1&1&1\\
1&-1&1&1&-1&-1&1&-1\\
1&-1&1&-1&-1&1&-1&1\\
1&-1&-1&1&1&-1&-1&1\\
1&-1&-1&-1&1&1&1&-1
\end{pmatrix},
\qquad
\mathcal H_8^T\mathcal H_8=8I_8.
\]
The six divisor vectors of \(L_i,S_{ij}\) are the negatives of columns 2 through 7. The constant character is the trivial column. The only nontrivial character not represented by the six Kummer half-functions is
\[
\chi_{UVW}=\chi_U\chi_V\chi_W.
\]

This is a divisor-level matrix representation of the genus-five half-coordinate data: the six Kummer linear forms see precisely the weight-one and weight-two characters, while the weight-three character is the unique missing column.

## 4. The second K4 is the six weight-one/weight-two character labels

Identify four vertices of a tetrahedron with
\[
0,\ e_U,\ e_V,\ e_W\in\mathbb F_2^3.
\]
Label each edge by the sum of its endpoint vectors. The six edge labels are
\[
e_U,\ e_V,\ e_W,\ e_U+e_V,\ e_U+e_W,\ e_V+e_W.
\]
Under the physical B-star map, these are exactly the six second-K4 sums
\[
B+E,\ B+G,\ B+D,\ E+G,\ E+D,\ G+D,
\]
up to the common scale \(U/A\). Thus the second K4 is not only a list of six Kummer sums: its edge labels are the six weight-one and weight-two characters in the Hadamard table.

The missing vector \(e_U+e_V+e_W\) is the weight-three character. It is not an edge of this tetrahedron; it is the unique nonzero character omitted by the six Kummer linear forms.

## 5. Why the missing character is the genus-two quotient in the five-factor decomposition

The quotient of \(C\) associated with \(\chi_{UVW}\) has function field
\[
\mathbb Q(\tau,z),\qquad
z=y_Uy_Vy_W,\qquad
z^2=(\tau^2+U^2)(\tau^2+V^2)(\tau^2+W^2),
\]
which is a genus-two curve (six distinct branch points). Its Jacobian splits into the two elliptic factors \(E_\Sigma\) and \(E_B\) in the imported five-factor decomposition. The three weight-two characters give the three pairwise elliptic quotients \(E_{UV},E_{UW},E_{VW}\). Consequently the character decomposition organizes the five factors as
\[
\operatorname{Jac}(C)\sim
E_{UV}\times E_{UW}\times E_{VW}\times E_\Sigma\times E_B.
\]
The three weight-one characters give genus-zero quotients and contribute no Jacobian factors.

This explains the count \(3+2=5\) in the five-factor Jacobian decomposition: three pair-character elliptic quotients, plus two elliptic factors inside the unique triple-character genus-two quotient. It also identifies exactly what the six Kummer half-functions omit: the triple-character quotient, whose two elliptic factors complete the five-factor geometry.

**Important boundary:** this character decomposition is geometric. It does not imply that Cipollini's phrase full-five 2-descent is five independent elliptic descents. The descent object, kernel, gluing, and local conditions still require the independent audit recorded in the 968-fiber branch.

## 6. Relation to the pairwise-product matrix and torsion orientation

For a fixed pair \(i,j\), the half-point Kummer map is the pairwise-product map on \((L_i,L_j,S_{ij})\), with matrix
\[
H_3=
\begin{pmatrix}
0&1&1\\1&0&1\\1&1&0
\end{pmatrix}.
\]
It has rank two and common-flip kernel. M-88 identifies the same rank-two pairwise-sum operator as the linear part of the affine torsion-orientation matrix O2, up to output-row permutation. The present 8-point character table explains the natural source of the six linear forms and the missing triple character, but it still does not identify Kummer squareclass inputs with Gaussian orientation inputs.

The divisor calculation also does not create a new arithmetic restriction by itself: each divisor displayed is principal, being the divisor of its named function. Its value is in organizing the functions by the deck-group character table and isolating the triple-character genus-two quotient.

## 7. Scope, prior art, and next step

- The genus-five curve, its four explicit elliptic halves, and its five-factor Jacobian decomposition are imported from Cipollini and the existing crosswalk.
- The six physical sums and second K4 are M-27/M-29; the B-star identification is M-88.
- The local expansions and the 8-by-8 character/divisor matrix are derived here.
- No external novelty claim is made; the character table itself is standard finite-group Fourier analysis.
- No new Selmer obstruction, height bound, full-five algorithm, or unrestricted nonexistence theorem follows.

Next useful target: pull the triple-character genus-two quotient and the six principal divisors to a common integral model, then compare their vertical components at primes dividing the B-star atoms \(v,e,q_B\). The only useful output is a nontrivial local condition on the five-factor descent; reproducing the already-known parity tables is not enough.

## 8. Crosslinks

- GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md — B-star physical K4 and the second Kummer-sum K4 (M-88).
- GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md — explicit half Kummer images (M-27).
- GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md — fourth quotient and full 12-by-6 Kummer matrix (M-29).
- GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md — physical-coordinate map to Cipollini's curve (M-26).
- COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md — Gaussian orientation matrix O2.
- S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md — original physical K4 and M-22 star incidence (M-84).
- 968-fibers-(Cipollini)/docs/61_common_full_five_descent_global_gate.md — separate proof-audit gate for the full-five descent.


## Fifth elliptic factor completion (M-90)

The omitted triple character is now followed through to both elliptic quotients of its genus-two curve. The complementary factor E_B has a rational point with trivial Kummer image and an explicit half Q_B; its Kummer coordinates again use H3, but on the weighted sums (VE+UG,WE+UD,WG+VD). See GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md. This does not define the full-five descent.
