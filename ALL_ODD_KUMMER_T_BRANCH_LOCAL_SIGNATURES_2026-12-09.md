# Local valuation signatures for the remaining all-odd Kummer target

**Date:** 2026-12-09  
**Scope:** the all-odd coefficient pattern in the corrected rank-two Kummer reduction.  
**Status:** exact local necessary conditions; no elimination of the remaining target.

## 1. Setup

Let \(N\) be squarefree and let
\[
N\eta_i^2=t_i(1-t_i^2),\qquad 0<t_i<1,
\]
with
\[
t_1t_2+t_1t_3+t_2t_3=1.
\]
For a prime \(p\mid N\), write \(e_i=v_p(t_i)\). Since \(v_p(N)=1\), the curve equations give
\[
e_i+v_p(1-t_i^2)-1=2v_p(\eta_i).
\tag{1}
\]
Thus:
- if \(e_i>0\), then \(v_p(1-t_i^2)=0\), and \(e_i\) is odd;
- if \(e_i<0\), then \(v_p(1-t_i^2)=2e_i\), and \(3e_i-1\) is even, so \(e_i\) is odd;
- if \(e_i=0\), then \(v_p(1-t_i^2)\) is a positive odd integer.

A valuation argument already established in the all-odd O-branch note shows that exactly two of \(e_1,e_2,e_3\) cannot be nonzero: if, say, \(e_3=0\), the three summands in the compatibility equation have valuations \(e_1+e_2,e_1,e_2\), and in every sign configuration with \(e_1,e_2\ne0\) there is a unique minimum (or all terms have positive valuation). The sum therefore cannot be 1.

## 2. New consequence for the all-odd T-target

In the corrected positive-coordinate Kummer convention, a primitive relation with all three coefficients odd has torsion target either \(O\) or \(T=(N,0)\). The O-target gives
\[
[t_1t_2t_3]=1,
\]
and was excluded in ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md.

For target T, the exact Kummer conditions include
\[
[t_1t_2t_3]=[N].
\]
Consequently, for every prime \(p\mid N\),
\[
e_1+e_2+e_3\equiv1\pmod2.
\tag{2}
\]
Every nonzero \(e_i\) is odd by (1), so (2) says that the number of nonzero valuations is odd. Combining this with the exclusion of exactly two nonzero valuations initially leaves one or three. The second Kummer condition eliminates the three case, as follows.

Assume all three \(e_i\ne0\), and sort them as \(e_1\le e_2\le e_3\). The compatibility equation's unique-minimum argument leaves only \(e_1<e_2=e_3\) or \(e_1=e_2=e_3\). In the strict pattern, if \(e_2>0\), then all three pair products have positive valuation, impossible; hence either exactly one of the \(e_i\) is negative (when \(e_1<0<e_2=e_3\)) or all three are negative (when \(e_1<e_2=e_3<0\)). In the equal pattern, positivity of the compatibility equation forces \(e_1=e_2=e_3<0\). Thus the number of negative \(e_i\) is odd in every possible three-nonzero pattern.

But if \(e_i<0\), then \(v_p(1-t_i)=e_i\), while if \(e_i>0\), then \(v_p(1-t_i)=0\). Hence
\[
v_p\!\left(\prod_i(1-t_i)\right)=\sum_{e_i<0}e_i
\]
is odd. This contradicts the second Kummer condition \(\prod_i(1-t_i)\in\mathbb Q^{\times2}\), whose valuation at every prime must be even. Therefore the three-nonzero case is impossible.

We conclude the stronger statement
\[
\boxed{\#\{i:e_i\ne0\}=1\quad\text{for every }p\mid N.}
\]
Every prime dividing N occurs with odd valuation in exactly one of the three parameters and with valuation zero in the other two.

## 3. Refined shape of the one-nonzero case

Suppose \(e_1\ne0\) and \(e_2=e_3=0\). Since \(t_2,t_3\) are p-adic units and \(v_p(1-t_j^2)>0\), for odd p they reduce to signs \(\epsilon_2,\epsilon_3\in\{\pm1\}\).

- If \(e_1>0\), the term \(t_2t_3\) is the unique unit-valuation term in the compatibility equation. Hence
  \[
  \epsilon_2\epsilon_3=1,\qquad \epsilon_2=\epsilon_3.
  \]
- If \(e_1<0\), the two terms \(t_1t_2,t_1t_3\) initially have valuation \(e_1\), while \(t_2t_3\) has valuation zero. They must cancel enough that
  \[
  v_p(t_2+t_3)\ge -e_1.
  \]
  In particular \(\epsilon_2+\epsilon_3=0\), so \(\epsilon_2=-\epsilon_3\). If equality holds in the valuation bound, the resulting unit from \(t_1(t_2+t_3)\) must add to the unit \(t_2t_3\) to give 1 modulo \(p\); if the inequality is strict, then \(t_2t_3\equiv1\pmod p\).

These are exact residue restrictions, not contradictions. For p=2, the residue signs coalesce; the compatibility equation instead gives the corresponding valuation condition on \(t_2+t_3\).

## 4. Why the three-nonzero case is now fully superseded

The intermediate pair-sum analysis shows that, if all three valuations are nonzero, the only patterns not immediately ruled out by a unique least-valuation summand are
\[
e_1<e_2=e_3
\quad\text{or}\quad
e_1=e_2=e_3.
\]
In the first pattern, compatibility rules out all-positive valuations, leaving either exactly one negative valuation or three negative valuations. In the equal pattern, compatibility forces the common valuation to be negative. Thus every surviving three-nonzero pattern has an odd number of negative \(e_i\).

But \(v_p(1-t_i)=e_i\) when \(e_i<0\), and \(v_p(1-t_i)=0\) when \(e_i>0\). The valuation of \(\prod_i(1-t_i)\) is therefore odd, contradicting its square condition. This is the complete elimination; no separate cancellation classification is needed for the current argument.

## 5. The prime 2

The three-nonzero case is already excluded at every prime, including \(p=2\), by the squareclass argument in §2. The earlier observation that the equal three-nonzero pattern is separately impossible at \(p=2\) is therefore redundant. At \(p=2\), the only surviving local possibility is exactly one nonzero \(e_i\). The two unit parameters are odd 2-adic rationals, and the compatibility equation imposes a high-order condition on their sum if the nonzero valuation is negative; this has not yet yielded a contradiction.

## 6. What remains

For every p dividing N, exactly one e_i is nonzero. Thus the primes dividing N are partitioned into three pairwise-coprime squarefree factors N_1,N_2,N_3, where p|N_i precisely when v_p(t_i) is odd and the other two valuations vanish. The one-nonzero residue-sign restrictions above remain as local compatibility conditions.

This is a substantial local reduction, but it does not yet eliminate the T-branch: the surviving pattern is compatible with the local valuation and residue conditions. The global problem is now to use the disjoint prime partition of N, together with the rational squareclass conditions, to rule out the one-nonzero pattern or derive a contradiction.

The next meaningful target is to combine these valuation signatures at all primes dividing N with the second Kummer condition for target T,
\[
\prod_{i=1}^3(1-t_i)\in\mathbb Q^{\times2},
\]
and with the exact Euclidean square conditions \(N\eta_i^2=t_i(1-t_i)(1+t_i)\). A proof must rule out the one-nonzero and two-level patterns, not merely restate them.

## Audit note

The one-nonzero residue signs and the three-nonzero pair-sum ordering have been derived directly from the nonarchimedean triangle inequality. The special p=2 equal-pattern exclusion uses only oddness of the three unit parts. No finite prime scan is being substituted for the missing global argument.


## 7. A further symmetric-square consequence

The three curve equations and the Kummer class \([t_1t_2t_3]=[N]\) imply
\[
\prod_{i=1}^3(1-t_i^2)\in\mathbb Q^{\times2}.
\]
Indeed, multiplying \(N\eta_i^2=t_i(1-t_i^2)\) over \(i\) gives
\[
[N]^3=[t_1t_2t_3]\left[\prod_i(1-t_i^2)\right]
\]
in \(\mathbb Q^\times/\mathbb Q^{\times2}\). Since \([N]^3=[N]=[t_1t_2t_3]\), the remaining product has trivial squareclass. The second Kummer condition already says \(\prod_i(1-t_i)\) is a square, so it follows that
\[
\prod_i(1+t_i)\in\mathbb Q^{\times2}
\]
as well.

Let \(s=t_1+t_2+t_3\) and \(q=t_1t_2t_3\). The compatibility relation says \(t_1t_2+t_1t_3+t_2t_3=1\), whence
\[
\prod_i(1-t_i)=2-s-q,\qquad
\prod_i(1+t_i)=2+s+q.
\]
Consequently there are positive rationals \(A,B\) with
\[
A^2=2-s-q,\qquad B^2=2+s+q,
\]
and therefore
\[
\boxed{A^2+B^2=4.}
\]
Thus the all-odd T-branch forces a rational Pythagorean point on the circle of radius 2, simultaneously with \(q=N r^2\) for some rational \(r\ne0\), and with \(t_1,t_2,t_3\) the three rational roots of
\[
X^3-sX^2+X-q.
\]
This is an exact symmetric reformulation. The circle has rational points, so it is not itself a contradiction; the hard condition is the simultaneous rational splitting of this cubic with \(q\) in squareclass \(N\) and all three roots in \((0,1)\).



The individual curve equations also give a stronger coordinatewise squareclass identity. Since
\[
[t_i(1-t_i^2)]=[N]=[q],
\]
we may divide by \([t_i]\) and obtain, for each permutation \(\{i,j,k\}=\{1,2,3\}\),
\[
\boxed{[1-t_i^2]=[t_jt_k].}
\]
Equivalently, there are positive rationals \(\rho_i\) such that
\[
1-t_i^2=\rho_i^2t_jt_k.
\]
Using \(t_jt_k=1-t_i(t_j+t_k)\), this can also be written
\[
\rho_i^2=\frac{1-t_i^2}{1-s t_i+t_i^2},
\qquad s=t_1+t_2+t_3.
\]
These three simultaneous square conditions are a coordinatewise restatement of the original elliptic-curve equations once ([q]=[N]) is imposed; they are not independent extra restrictions. Their value is to display the three equations in a form that can be combined with the transformed cubic and the prime-support partition.


## 8. A Markov-Hurwitz-type transform of the residual system

Set
\[
v_i=\frac{1+t_i}{1-t_i}>1.
\]
The compatibility equation is equivalent, after clearing the positive denominator \(\prod_i(v_i+1)\), to
\[
\boxed{v_1v_2v_3+1
=v_1v_2+v_1v_3+v_2v_3+v_1+v_2+v_3.}
\tag{3}
\]
This is a symmetric Markov-Hurwitz-type cubic surface.

The two product-square conditions give
\[
\prod_i v_i
=\frac{\prod_i(1+t_i)}{\prod_i(1-t_i)}
\in\mathbb Q^{\times2}.
\]
Write \(\prod_i v_i=W^2\), with \(W>0\). Since
\[
\prod_i(v_i+1)=2\left(\prod_i v_i+1\right),
\]
and \(\prod_i(1-t_i)=8/\prod_i(v_i+1)\) is a rational square, we also obtain
\[
W^2+1=Z^2
\]
for some positive rational \(Z\). In fact
\[
A=\sqrt{\prod_i(1-t_i)}=\frac{2}{Z},\qquad
B=\sqrt{\prod_i(1+t_i)}=\frac{2W}{Z}.
\]

Let \(\sigma_1=v_1+v_2+v_3\), \(\sigma_2=v_1v_2+v_1v_3+v_2v_3\), and \(\sigma_3=W^2\). Equation (3) says \(\sigma_1+\sigma_2=\sigma_3+1\). Also
\[
q=t_1t_2t_3
=\frac{\prod_i(v_i-1)}{\prod_i(v_i+1)}
=\frac{\sigma_1-1}{W^2+1}.
\]
Since \([q]=[N]\), write \(q=Nr^2\). Then
\[
\sigma_1=1+Nr^2(W^2+1),\qquad
\sigma_2=W^2-Nr^2(W^2+1).
\]
Thus \(v_1,v_2,v_3\) must be the three rational roots \(>1\) of the explicit cubic
\[
\boxed{
X^3-\bigl(1+Nr^2(W^2+1)\bigr)X^2
+\bigl(W^2-Nr^2(W^2+1)\bigr)X-W^2=0,
}
\]
where \(W,Z,r\in\mathbb Q_{>0}\), \(Z^2-W^2=1\).

This is an exact reformulation of the all-odd T residual problem. The Markov-Hurwitz equation and the square-product condition \(\prod v_i=W^2\) alone are not enough: rational examples exist for those weaker conditions. The extra hyperbola condition \(W^2+1=Z^2\), the squareclass \(q=Nr^2\), and especially the three coordinatewise square conditions from §7 must all be retained. No Vieta-jumping descent or impossibility theorem has yet been obtained from (3).


## 9. Independence audit of the coordinatewise square conditions

The identities in §7 must not be overcounted as new independent conditions. Indeed
\[
\frac{1-t_i^2}{t_jt_k}
=\frac{N\eta_i^2/t_i}{q/t_i}
=\frac{\eta_i^2}{r^2}
\]
when \(q=Nr^2\). Thus \(\rho_i=\eta_i/r\); the square condition is exactly the original curve equation after using the product squareclass. It is a useful reformulation, not an extra descent.

In the \(v_i=(1+t_i)/(1-t_i)\) coordinates, the same condition is
\[
Nw_i^2=\frac{v_i(v_i-1)}{v_i+1},
\qquad
w_i=\frac{r\rho_i(v_i+1)}{2}.
\]
Setting \(x_i=Nv_i\) and \(y_i=N^2w_i(v_i+1)\) gives
\[
y_i^2=x_i^3-N^2x_i.
\]
So the three rational roots \(v_i>1\) of the Markov-Hurwitz cubic are precisely three positive-region points on the same congruent-number curve, as expected. The remaining content is their simultaneous cubic compatibility and the all-odd Kummer relation; the coordinatewise identities do not independently solve that problem.


## 10. Physical denominator and Euclid-factor divisibility crosswalk

The hyperbola coordinate in §8 is \(W^2=\prod_i v_i\), where \(v_i=(1+t_i)/(1-t_i)\), and \(Z^2=1+W^2\). The identities already proved there give
\[
\prod_i(1-t_i)=\frac4{Z^2}.
\]
For the three derived cuboid triangles, the independent half-angle identity gives
\[
\prod_i(1-t_i)=
\frac{8A^2B^2C^2}
{P},\qquad
P=(EF+AD+BC)(EG+BD+AC)(FG+CD+AB).
\]
Equating these expressions yields
\[
\boxed{P=2(ABC\,Z)^2.}
\]
Each factor of \(P\) is even, so \(P/2\in\mathbb Z\). Since \(ABC\,Z\) is rational and its square is the integer \(P/2\), it follows that
\[
\boxed{ABC\,Z\in\mathbb Z.}
\]
Thus the denominator of \(Z\) in lowest terms divides the physical edge product \(ABC\). This is an arithmetic denominator restriction on the existing hyperbola \(Z^2-W^2=1\), not a new independent Kummer condition.

For the three primitive derived triangles, let \((m_i,n_i)\) be Euclid parameters and let \(K_0=uveq_Aq_Bq_C\), so \(K_AK_BK_C=K_0^2\). Then
\[
P=8K_0^2\prod_i m_i(m_i+n_i).
\]
Combining with \(P=2(ABC\,Z)^2\) gives the exact identity
\[
\boxed{
\prod_i m_i(m_i+n_i)
=\left(\frac{ABC\,Z}{2K_0}\right)^2.
}
\]
The left side is an integer, so the rational square root is an integer:
\[
\boxed{2K_0\mid ABC\,Z.}
\]
No pairwise-coprimality assertion between Euclid factors belonging to different triangles is implied. The unresolved task is to determine their cross-triangle prime support and compare it with the six gcd atoms.

This is a translation and sharpening of the already-existing T-target condition \(\prod_i(1-t_i)\in\mathbb Q^{\times2}\); it is not a second independent descent obstruction. Full derivation and literature comparison are in THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md.


## Cross-program links (second-generation)

Cross-program links: CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md shows [t_1t_2t_3]=[N] is automatic for a cuboid; TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md records the full prime allocation; TORSION_T_BRANCH_3_ADIC_ASYMMETRY_2026-12-09.md isolates the special 3-adic pattern; ATOM_VISIBILITY_MATRIX_2026-12-09.md identifies the physical residual atom class but does not yet determine i(p) or the sign of v_p(t_i).


## Physical support completion (M-25)

The exact-one theorem in this note is now combined with the six physical gcd atoms. M-24 determines the index for \(u,v,e\); M-25 proves \(q_A,q_B,q_C\) force \(t_1,t_2,t_3\) and rules out a prime supported only on \(D\). Thus every odd prime of \(N\) divides at least one of \(A,B,C\), and \(N_{\rm odd}\mid\operatorname{rad}(ABC)\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md.
