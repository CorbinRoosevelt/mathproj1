# Singleton-B signed routing into the fifth-half weighted Kummer pair

**Date:** 2026-12-11  
**Claim:** M-180  
**Status:** exact prime-local crosswalk between M-179's \([E+G]\) character and M-90's exceptional weighted pair \(VE\pm UG\). It refines the local character data but does not produce a global E1 obstruction.

## 1. Setup

Assume the physical right-triangle relations of a hypothetical primitive cuboid:
\[
E^2=A^2+B^2,\qquad G^2=B^2+C^2.
\]
Let
\[
u=\gcd(A,C),\qquad U=A/u,\qquad V=C/u,
\]
and define the fifth-half weighted forms
\[
K_+=VE+UG,\qquad K_-=VE-UG.
\]
The exact M-90 product identity is
\[
\boxed{K_+K_-=(V^2-U^2)B^2
=\frac{C^2-A^2}{u^2}B^2.}
\tag{1}
\]

Take an odd prime satisfying the unit-support hypotheses
\[
p\nmid ACEG,\qquad p\mid A^2-C^2.
\tag{2}
\]
Then \(p\nmid uAC\), and \(E,G\) are p-adic units. Singleton-B primes from M-179, where additionally \(p\mid B\) and \(p\nmid D\), are an important special case; the signed routing itself does not require \(p\mid B\) or \(p\nmid D\).

## 2. The signed selector theorem

**Theorem (M-180).** For every odd prime with \(p\nmid ACEG\) and \(p\mid A^2-C^2\), There are unique signs
\[
\kappa,\sigma\in\{+1,-1\}
\]
such that
\[
A\equiv\kappa C\pmod p,\qquad
\begin{cases}
E\equiv-G\pmod p,&\sigma=+1,\\
E\equiv G\pmod p,&\sigma=-1.
\end{cases}
\]
Exactly one of \(E+G,E-G\) is divisible by \(p\), and exactly one of \(K_+,K_-\) is divisible by \(p\). The selector is
\[
\boxed{
\begin{array}{c|cc}
& p\mid E+G\ (\sigma=+1)&p\mid E-G\ (\sigma=-1)\\ \hline
p\mid A-C\ (\kappa=+1)&K_+&K_-\\
p\mid A+C\ (\kappa=-1)&K_-&K_+
\end{array}}
\tag{3}
\]
The selected weighted factor carries the entire p-adic valuation in (1):
\[
\boxed{
v_p(K_{\mathrm{sel}})
=2v_p(B)+v_p(V^2-U^2)
=2v_p(B)+v_p(E+G)+v_p(E-G).
}
\tag{4}
\]
The unselected weighted factor is a p-unit. In particular, the parity of the selected weighted factor is the parity of the *signed sum/difference pair* \((E+G)(E-G)\), not just the M-179 coordinate \(E+G\).

**Proof.** Since \(p\mid A^2-C^2\), and \(p\nmid AC\) with p odd, exactly one of \(A-C,A+C\) is divisible by p; this defines \(\kappa\). Also
\[
(E+G)(E-G)=E^2-G^2=A^2-C^2,
\]
and \(E,G\) are units, so exactly one of \(E+G,E-G\) is divisible by p; this defines \(\sigma\). Write
\[
E\equiv\epsilon A,\qquad G\equiv\eta C\pmod p,
\qquad \epsilon,\eta\in\{\pm1\},
\]
using the fact that \(E,G\) are p-units and \(E\equiv\pm G\pmod p\). The selected signed branch gives
\[
\epsilon\kappa=-\sigma\eta.
\]
Consequently
\[
K_+\equiv\frac{AC}{u}\eta(1-\sigma\kappa),\qquad
K_-\equiv-\frac{AC}{u}\eta(1+\sigma\kappa)\pmod p.
\]
Thus \(K_+\) is divisible exactly when \(\sigma\kappa=+1\), and \(K_-\) exactly when \(\sigma\kappa=-1\), giving (3). This argument uses only \(p\nmid ACEG\), not the singleton-B support label. Since the other factor is a unit, taking valuations in (1) gives
\[
v_p(K_{\mathrm{sel}})=v_p(V^2-U^2)+2v_p(B).
\]
As p is coprime to u, \(v_p(V^2-U^2)=v_p(A^2-C^2)\), and the product identity for \(E\pm G\) gives (4). \(\square\)

## 3. Relation to the M-179 exceptional character

M-179's singleton-B character is
\[
\eta_B(p)=v_p(E+G)\pmod2.
\]
M-180 sharpens its interpretation:

- On the \(E+G\) branch, \(\eta_B(p)\) is the parity of \(K_+\) if \(A\equiv C\pmod p\), and of \(K_-\) if \(A\equiv-C\pmod p\).
- On the complementary \(E-G\) branch, \(\eta_B(p)=0\), but the selected weighted factor can still have odd valuation. Thus M-90's weighted pair records the combined parity of \(E+G\) and \(E-G\), while M-179 singles out only the plus branch.
- If \(p\nmid A^2-C^2\), then (1) still shows that exactly one of \(K_+,K_-\) has valuation \(2v_p(B)\); its parity is even. The signed selector in (3) is only needed on the exceptional support \(p\mid A^2-C^2\).

Since p divides \(V^2-U^2\), the Euclid identity \(W^2=U^2+V^2\) gives
\[
W^2\equiv2U^2\pmod p,
\]
so \((2/p)=1\) and \(p\equiv1,7\pmod8\), in agreement with M-90/M-111.

## 4. Local controls for both selector branches

Both entries in the first column of (3) occur in p-adic singleton-B data with the primitive cuboid parity pattern. At p=7:

| Data | \(A\equiv C\) branch | \(A\equiv-C\) branch |
|---|---:|---:|
| \((A,B,C)\) | \((1,14,8)\) | \((1,14,6)\) |
| \((E^2,F^2,G^2,D^2)\bmod7\) | \((1,2,1,2)\) | \((1,2,1,2)\) |
| chosen \((E,G)\bmod7\) | \((1,-1)\) | \((1,-1)\) |
| selected factor | \(K_+\) | \(K_-\) |

All displayed radicands are nonzero squares modulo 7, so their roots lift by Hensel's lemma. In both columns \(p\mid E+G\), hence \(\eta_B=1\); the weighted factor carrying the odd valuation changes with \(A/C\). These are local controls, not global integer cuboids.

## 5. What this does and does not add to the E1 program

The theorem gives a signed routing of the exceptional \(E+G\) sum/difference support into the fifth-half weighted pair; singleton-B is the M-179 application. It is a genuine crosswalk between M-179's \(E+G\) edge and M-90's \(VE\pm UG\) pair. It does **not** add an independent Kummer rank: M-91 already proves that the fifth elliptic Kummer vector is an affine function of the four earlier quotient vectors, with the common all-six twist still in its kernel.

The remaining global target is sharper than before: control, across all odd primes dividing \(V^2-U^2\) at which \(A,C,E,G\) are units, the signed allocation between \(E+G\) and \(E-G\), together with the \(A-C\) versus \(A+C\) selector. M-111 controls the aggregate \(7\bmod8\) parity of the full exceptional weighted product, but does not isolate the singleton-B plus branch. No theorem currently forces that branch to vanish or makes the two signed allocations globally incompatible with the E1 root squares.

No E1 proof, perfect-cuboid construction, or nonexistence theorem is claimed.

## 6. Dependencies

- M-90: fifth elliptic half and weighted identities \((VE\pm UG)(VE\mp UG)=(V^2-U^2)B^2\).
- M-91: affine gluing of the fifth Kummer vector to the four earlier quotient vectors.
- M-111: inert-prime parity for the exceptional \(V^2-U^2\) weighted pair.
- M-179: universal five-atom squareclasses and the singleton-B exceptional \([E+G]\) coordinate.
- SINGLETON_B_CORRELATED_HALVES_GLOBAL_CHARACTER_AUDIT_2026-12-11.md: four-quotient detection of \(\eta_B\), without global exclusion.
