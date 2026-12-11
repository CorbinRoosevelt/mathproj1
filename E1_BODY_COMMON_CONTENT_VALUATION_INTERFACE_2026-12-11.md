# E1–body common-content interface: exact valuation boundary

**Date:** 2026-12-11  
**Status:** research crosswalk derived from M-117, M-118, and the E1 parameter-product gcd law. This note records exactly what the existing theorems do and do not connect. It is not a new obstruction.

## 1. Notation

For a hypothetical primitive perfect cuboid with integral body diagonal, write
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\quad Q=q_Aq_Bq_C,
\]
\[
H=q_Bq_C,\qquad
H_A=D/q_A,\ H_B=D/q_B,\ H_C=D/q_C,
\qquad T=\gcd(H_A,H_B,H_C)=D/Q.
\]
In the standard master-tuple normalization let
\[
R=(W_1U_2)^2+(U_1V_2)^2+2W_1U_2U_1V_2,
\quad
L=(W_1U_2)^2+(U_1V_2)^2-2W_1U_2U_1V_2,
\]
equivalently \(R=(W_1U_2+U_1V_2)^2\) and \(L=(W_1U_2-U_1V_2)^2\) only when written in the corresponding Brahmagupta factorization convention. More directly, retain the canonical E1 factors from M-44:
\[
R=(W_1W_2+V_1V_2),\qquad L=(W_1W_2-V_1V_2),
\]
so \(RL=f_1=S^2\) on a Master-Hit.

## 2. Exact E1 constraints

The E1 common-content theorem gives
\[
\gcd(R,L)=H=q_Bq_C.
\]
The E1 square condition is equivalent to
\[
R/H=x^2,\qquad L/H=y^2,\qquad \gcd(x,y)=1.
\]
The parameter-product gcd theorem gives
\[
\gcd(S,abmn)=H.
\]
The complementary odd-leg channel gives
\[
\gcd(S,U_1U_2)=gq_A.
\]
Thus E1 has two disjoint root-gcd channels: \(q_Bq_C\) on the even Euclid-parameter product and \(gq_A\) on the odd-leg product. These statements control exact intersections with the master parameters; they do not mention \(T\).

## 3. Exact body-side valuation formula

For an odd prime \(p\), put \(d=v_p(D)\). The M-117 activation theorem gives
\[
t:=v_p(T)=d-v_p(q_Aq_Bq_C).
\]
Because the physical diagonal atoms are pairwise coprime, at most one of \(q_A,q_B,q_C\) has positive p-valuation. The complete support formula is therefore:
- singleton support \(\{D\}\): \(t=d\);
- diagonal atom support \(XD\), with \(x=v_p(X)\): \(t=\max(d-x,0)\);
- singleton edge/vertex support not involving D, or an ordinary edge: \(t=0\).

Equivalently, \(p\mid T\) exactly when p is active in all three primitive body Gaussian representations. On a diagonal atom \(XD\), this occurs precisely when D is the valuation-leading endpoint; on singleton-D support it always occurs.

## 4. The precise interface—and the missing implication

For p on q_B or q_C, E1 puts p in the common-content divisor H and requires both normalized factors R/H and L/H to have even p-valuations. For p on q_A, E1 places p in the exclusive signed Gaussian channel. The body-side exponent is nevertheless
\[
v_p(T)=\max(v_p(D)-v_p(B),0)\quad(p\mid q_B),
\]
\[
v_p(T)=\max(v_p(D)-v_p(C),0)\quad(p\mid q_C),
\]
\[
v_p(T)=\max(v_p(D)-v_p(A),0)\quad(p\mid q_A).
\]
The existing E1 gcd and square-factor statements do not determine the parity of these valuation gaps. In particular, the fact that p divides H does not by itself imply that p occurs to even exponent in T; nor does the q_A signed-channel selector determine the parity of the q_A-to-D gap.

This is a logical boundary, not a counterexample to E1: the displayed valuations are constrained simultaneously by the original cuboid equations and by all three body Gaussian representations. No hypothetical cuboid realizing an arbitrary valuation assignment is asserted.

## 5. What M-118 adds

M-118 states
\[
h_Ah_Bh_CH_AH_BH_C=(DZ)^2T,
\qquad \gcd(Z,D)=1.
\]
Therefore the squareclass of the product of all six primitive hypotenuses is exactly \(\operatorname{sf}(T)\). Combining this with E1 does not yet make that product a square: E1 supplies square conditions on R/H and L/H, while M-118 leaves the squareclass \(\operatorname{sf}(T)\) as the residual body-network contribution.

A sufficient bridge would be a theorem deriving
\[
v_p(D)-v_p(X)\equiv0\pmod2
\]
for every diagonal-atom prime with D the valuation-leading endpoint, together with even valuation on singleton-D support. Such a statement would force T to be a square and hence make the six-hypotenuse product a square. No such theorem is currently established, and it is not known whether E1 plus the full simultaneous Gaussian system implies it.

## 6. Next exact target

Do not try to prove the parity of \(T\) from the E1 gcd identities alone. Instead, formulate the three body Gaussian representations
\[
(G+iA)/q_A,\quad(F+iB)/q_B,\quad(E+iC)/q_C
\]
as three primitive representations of the same \(D^2\)-norm, and compare their split-prime exponents and conjugate orientations at a prime p for which \(v_p(D)>v_p(X)\). The desired new input must use the shared face/edge coordinates across the three representations; one-triangle Gaussian UFD only gives the individual exponent \(2v_p(D/q_X)\), already accounted for by M-117.

**Boundary:** no proof of E1, no proof that T is a square, and no proof of perfect-cuboid nonexistence is claimed.
