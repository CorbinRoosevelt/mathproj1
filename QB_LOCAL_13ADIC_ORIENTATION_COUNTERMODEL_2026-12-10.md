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

## 7. Crosslinks

- M-51: QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md.
- M-50: SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md.
- M-40: THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md.
- M-48/M-49: support-stratified E1 content and complete physical-atom support.
