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

This does **not** rule out a stronger theorem for actual integer master tuples. The model is 13-adic and local; it is not asserted to arise from global integer parameters \((a,b,m,n)\).

## 5. Next discriminating question

The next useful test is not to keep trying to prove \(\theta_B(K/T)=1\). Instead, derive the q_B and q_C normalized Gaussian-square parameters and ask whether the *three body representations of the same D* impose a relation on their residue classes that is absent from the six raw Pythagorean equations. In particular, the local model should be lifted to the full master-coordinate equations and checked against the Euclid-parameter square conditions.

No global obstruction, construction, or absolute novelty claim is made.

## 6. Crosslinks

- M-51: QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md.
- M-50: SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md.
- M-40: THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md.
- M-48/M-49: support-stratified E1 content and complete physical-atom support.
