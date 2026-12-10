# A 13-adic local model separating the q_B torsion sign from the E1 residual selector

**Date:** 2026-12-10  
**Claim:** M-52  
**Status:** exact local countermodel to a proposed first-order compatibility identity. It is not a global integer cuboid and does not disprove a global compatibility theorem.

## 1. The proposed identity under test

M-51 gives, on the equal-valuation q_B stratum,
\[
\lambda_p=\rho_2(p)\,\theta_B(p)\,\frac{K}{T},
\qquad
\theta_B=\frac{F/p^h}{B/p^h},\quad
\frac KT=\frac AG.
\]
A tempting strengthening was
\[
\theta_B(K/T)=1,
\]
which would make \(\lambda_p=\rho_2\). The following exact \(\mathbb Z_{13}\)-model shows that the six Pythagorean equations and shared space diagonal do not force this identity at the first local level.

## 2. Exact construction in the 13-adic integers

Set
\[
A=1,\quad B=13,\quad F=52,
\]
and define \(C,E,G,D\in\mathbb Z_{13}\) by
\[
C^2=F^2-A^2=2703,\quad C\equiv5\pmod {13},
\]
\[
E^2=A^2+B^2=170,\quad E\equiv1\pmod {13},
\]
\[
G^2=B^2+C^2=2872,\quad G\equiv5\pmod {13},
\]
\[
D^2=F^2+B^2=2873,\quad D=13\delta,\quad
\delta^2=17,\quad\delta\equiv2\pmod {13}.
\]
These roots exist uniquely with the specified residues by Hensel's lemma: the four defining square roots have nonzero residues \(12,1,12,4\) modulo 13, all squares, and their derivatives are units.

The six cuboid Pythagorean equations now hold **exactly** in \(\mathbb Z_{13}\):
\[
A^2+B^2=E^2,\qquad A^2+C^2=F^2,\qquad
B^2+C^2=G^2,
\]
\[
A^2+G^2=D^2,\qquad B^2+F^2=D^2,\qquad
C^2+E^2=D^2.
\]
For the last three equalities, note
\[
A^2+G^2=1+2872=2873,
\quad
C^2+E^2=2703+170=2873,
\]
and \(B^2+F^2=169+2704=2873\).

## 3. Local atom support and orientations

At 13,
\[
v_{13}(B)=v_{13}(F)=v_{13}(D)=1,
\]
while \(A,C,E,G\) are units. Thus the local gcd support is exactly the q_B-type support: 13 divides \(B,F,D\), but not the other five physical atom channels. In particular the normalized q_B body triangle has
\[
B/13\equiv1,\qquad F/13\equiv4,\qquad D/13=\delta\equiv2\pmod {13},
\]
and indeed
\[
1^2+4^2=2^2\pmod {13}.
\]

Choose the indicated roots \(C\equiv G\equiv5\) and \(E\equiv A\equiv1\). Then the q_B torsion character from M-51 is
\[
\rho_2=\frac EA\frac GC\equiv1\cdot1=1\pmod {13}.
\]
The body-triangle orientation and common master factor are
\[
\theta_B=\frac{F/13}{B/13}\equiv4,
\qquad
\frac KT=\frac AG\equiv5^{-1}\equiv8\pmod {13}.
\]
Therefore
\[
\boxed{\theta_B(K/T)\equiv4\cdot8=6\not\equiv1\pmod {13},}
\]
and M-51 gives
\[
\boxed{\lambda_{13}\equiv\rho_2\theta_B(K/T)
\equiv6\not\equiv\rho_2\pmod {13}.}
\]
Since \(6\notin\{1,-1\}\pmod {13}\), neither \(R=X+Y\) nor \(L=X-Y\) receives extra cancellation at this first normalized level in this local model.

## 4. Interpretation: what has been ruled out

This is a local model satisfying all six right-triangle equations with a shared D, not an integer perfect cuboid. It establishes:

1. The shared-D equations alone do not force \(\theta_B(K/T)=1\).
2. The face signs inside \(\rho_2\) do not determine the q_B body-triangle orientation.
3. The q_B residual selector can be a third residue-field value, not merely \(+1\) or \(-1\). Thus the common-content layer is not naturally a binary side-choice at every prime.
4. Any global theorem identifying \(\lambda_p\) with \(\rho_2\) must use more than the six Pythagorean equations modulo p: it would need higher global arithmetic, the integral master parametrization, or simultaneous constraints from the other Gaussian factorizations.

This does **not** rule out a stronger theorem for actual integer master tuples. The example does, however, lift to the full Euclid/master parametrization over \(\mathbb Z_{13}\), not just to the six physical equations. It is still only a local point: it does not assert that \(a,b,m,n\) are ordinary integers satisfying the global primitive/opposite-parity conditions.

## 5. Explicit lift to the Euclid/master coordinates

The local model has a full Euclid-parameter realization. Put
\[
t_1=\frac{2}{E+1},\quad a=1,\quad b=\frac{13}{E+1},
\qquad
t_2=\frac{2}{53},\quad m=1,\quad n=\frac{C}{53}.
\]
All four parameters are in \(\mathbb Z_{13}\), since the denominators are 13-adic units. Direct calculation using \(E^2=170\), \(C^2=2703=52^2-1\) gives
\[
(a^2-b^2,2ab,a^2+b^2)=t_1(1,13,E),
\]
\[
(m^2-n^2,2mn,m^2+n^2)=t_2(1,C,52).
\]
Thus take
\[
(U_1,V_1,W_1)=t_1(1,13,E),\quad
(U_2,V_2,W_2)=t_2(1,C,52),\quad g=t_1t_2.
\]
The master dictionary then gives
\[
A=1,\ B=13,\ C=C,\ E=E,\ F=52,
\]
and
\[
T^2=(13)^2+C^2=G^2,\qquad G=T/g.
\]
Also
\[
\frac{W_1W_2}{V_1V_2}
=\frac{4E}{C}\equiv 6\pmod {13},
\]
so the residual selector is computed directly from the master Brahmagupta summands and agrees with the M-51 factorization.

This closes the local master-coordinate gap. The remaining gap is global: the local parameters do not establish ordinary integer parameters with the required parity, gcd, positivity, and simultaneous global square conditions. The next discriminating question is whether the *integral* Euclid parameter conditions and all three body-Gaussian square representations constrain this local freedom globally.

No global obstruction, construction, or absolute novelty claim is made.

## 6. Symmetric q_C model

Interchange the two Euclid pairs, equivalently exchange the physical labels
\[
B\longleftrightarrow C,\qquad E\longleftrightarrow F,
\]
while fixing \(A,G,D\). The resulting exact \(\mathbb Z_{13}\)-point has
\[
A=1,\quad C=13,\quad B=C_0,\quad E=52,\quad F=E_0,
\]
where \(C_0^2=2703,\ C_0\equiv5\pmod {13}\), and
\(E_0^2=170,\ E_0\equiv1\pmod {13}\); \(G,D\) are the same Hensel roots as above. It has q_C-type support:
\[
v_{13}(C)=v_{13}(E)=v_{13}(D)=1,
\]
and \(A,B,F,G\) are units. Its torsion sign is
\[
\rho_3=(F/A)(G/B)\equiv1,
\]
while
\[
\theta_C=(E/13)/(C/13)\equiv4,\qquad K/T=A/G\equiv8.
\]
Hence
\[
\lambda_{13}=\rho_3\theta_C(K/T)\equiv6\pmod {13}.
\]
The master lift is obtained by exchanging \((a,b,t_1)\) and \((m,n,t_2)\) in Section 5. Thus the same local separation occurs on both common-content atoms q_B and q_C.

## 7. The six normalized Gaussian squares also exist locally

This local point does not merely have six Pythagorean equations. All six normalized Gaussian integers are squares up to a Gaussian unit in \(\mathbb Z_{13}[i]\).

Since \(-1\) is a square modulo 13, choose \(j\in\mathbb Z_{13}\) with \(j^2=-1\) and \(j\equiv5\pmod {13}\). The split map
\[
\mathbb Z_{13}[i]\longrightarrow\mathbb Z_{13}\times\mathbb Z_{13},
\qquad z(i)\longmapsto (z(j),z(-j))
\]
reduces square testing to the two components. The six normalized Gaussian integers are
\[
1+13i,\quad 1+iC,\quad 13+iC,\quad
G+i,\quad 4+i,\quad E+iC,
\]
corresponding respectively to \(\alpha_v,\alpha_u,\alpha_e,\alpha_{q_A},\alpha_{q_B},\alpha_{q_C}\).

For \(1+13i\), both components are units congruent to 1, hence squares. For \(13+iC\), the two components are units congruent to 12 and 1, both quadratic residues. For \(4+i\), the components are congruent to 9 and 12, both quadratic residues.

The remaining three have one component of valuation 2 and one unit component. Their norms are respectively \(F^2,G^2,D^2\), so the unit part of the valuation-2 component is determined by dividing the corresponding norm square by the other component. The resulting residue classes are:
- \(1+iC\): unit residues \(8\) (valuation-2 component after division by \(13^2\)) and \(2\) (unit component). Multiplication by \(i\), whose components are \(5,-5\), changes these to \(1,3\), both squares.
- \(G+i\): the unit component is \(10\), and the valuation-2 component has unit residue \(3\). Both are squares without changing the Gaussian unit.
- \(E+iC\): the unit residues are \(2\) and \(2\) (one is the valuation-2 component's unit after division by \(13^2\)); multiplication by \(i\) changes them to \(10,3\), both squares.

All listed residues are nonzero quadratic residues modulo 13. Hensel's lemma therefore supplies square roots in both split components. Hence each of the six Gaussian integers is a square up to a Gaussian unit in the local split algebra.

This is the sharper local conclusion: even imposing the six Gaussian-square conditions in addition to the shared-D equations and the local Euclid/master parametrization does not force \(\theta_B(K/T)=1\) or its q_C analogue. The obstruction, if one exists, must use genuinely global integral constraints or a subtler simultaneous prime-orientation condition than local squarehood at the common prime.

## 8. Crosslinks

- M-51: QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md.
- M-50: SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md.
- M-40: THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md.
- M-48/M-49: support-stratified E1 content and complete physical-atom support.


## 9. Korec 1992 parameter residue witness at the same prime

The corrected Korec indexing is (x_1,y_1)=(B,F), (x_2,y_2)=(C,E), (x_3,y_3)=(A,G). The q_B local model has the following residue-level realization of Theorem 3.1 at q=p=13. Use the unique prime representation
\[
13^2=5^2+16\cdot3^2,
\qquad (u,v)=(5,3),
\]
and take
\[
(k_1,k_2,k_3)=(0,2,2),\qquad
(a_1,b_1)=(4,10),\quad
(a_2,b_2)=(1,12),\quad
(a_3,b_3)=(1,12)
\quad\text{in }\mathbb F_{13}.
\]
The common n-part norm is
\[
a_i^2+16b_i^2\equiv4\pmod{13}
\quad(i=1,2,3).
\]
Theorem 3.1's formulas check directly:
- i=1, k_1=0: x_1/(4q)=b_1=10 and y_1/q=a_1=4, matching B/52=1/4=10 and F/13=4;
- i=2, k_2=2: x_2/4=b_2u+a_2v=63=11, matching C/4=5/4=11; y_2=a_2u-16b_2v=1, matching E=1;
- i=3, k_3=2: y_3/4=b_3u+a_3v=63=11, matching G/4=5/4=11; x_3=a_3u-16b_3v=1, matching A=1.

The corresponding Theorem 3.2 terms are
\[
Q_1=0,\qquad Q_2=4,\qquad Q_3=4\pmod{13},
\]
so Q_1+Q_2−Q_3=0 exactly as required. This is simply B²+C²=G² modulo 13. The residual selector remains
\[
\lambda_{13}=\theta_B\theta_C=4\cdot8=6\pmod{13},
\]
not ±1. Theorem 3.3's odd-prime discriminant test also passes: with
\[
(\alpha,\beta,\gamma)=(9,0,1),\qquad
\beta^2-\alpha\gamma=4=2^2\pmod{13},
\]
the alternative square test gives
\[
(4\alpha)^2+(\beta\pm2)^2=0\pmod{13},
\]
which is a square. Thus the relevant Korec parameter congruences through Theorem 3.3 do not eliminate the M-52 local residual value.

This is a residue-level witness, not a global integer parameter tuple: it does not assert the exact integer parity conditions (a_i) odd, (b_i) even, nor a common integer n. It shows that the mod-13 consequences of Korec's allocation/compatibility theorems do not force the residual selector to be ±1. The full ℤ_13 master lift and the six local Gaussian-square conditions are established in Sections 5 and 7 above.


## Product-diagonal consistency crosslink

The 13-adic value lambda_13=6 is compatible with the product-diagonal primitive-triangle law: lambda_13^2-1=9=3^2 mod 13. The new exact integer normalizer uvq_Bq_C is recorded in PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md; it does not remove the local freedom exhibited here.
