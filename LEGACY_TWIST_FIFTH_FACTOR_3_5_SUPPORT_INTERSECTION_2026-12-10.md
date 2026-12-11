# The BC atom is the only possible shared 3/5 support channel for the legacy c1 coordinate

**Claim:** M-96  
**Date:** 2026-12-10  
**Status:** exact support-intersection corollary of M-75, M-92, and M-95. It is a cross-system localization, not a new local obstruction. The conclusion is only a statement about where a shared prime may occur; divisibility in either weighted sum is not automatic.

## 1. The two support windows

M-95 gives the legacy Gaussian twist class
\[
c_1=[s]=[2^\epsilon e q_A],\qquad
e=\gcd(B,C),\quad q_A=\gcd(A,G),
\]
for a parity bit \(\epsilon\in\{0,1\}\). For odd primes, its support is contained in the physical atom support
\[
\{e,q_A\}.
\]

M-92 proves that if \(p=3\) or \(5\) divides either fifth-factor weighted sum
\[
K_{UV}^{\pm}=VE\pm UG,
\]
then \(p\mid B\). For \(p=5\), M-75's unique-5-atom theorem implies that the atom containing 5 must be one of the B-star atoms \(\{v,e,q_B\}\). For \(p=3\), there is no corresponding unique-atom statement for every divisor of \(B\), so do not treat \(\{v,e,q_B\}\) as an exhaustive support window for all 3-divisors.

For the \(c_1\) overlap, no exhaustive factorization of \(B\) is needed: if \(p\) occurs in \(c_1\), M-95 puts it in \(e\) or \(q_A\). If it also divides a weighted sum, then \(p\mid B\). The \(q_A\) alternative would make \(p\mid A\) and \(p\mid B\), hence \(p\mid v=\gcd(A,B)\), contradicting pairwise coprimality of \(q_A\) and \(v\). Thus only \(e\) remains.

Therefore:

> If \(p\in\{3,5\}\) occurs in the squareclass \(c_1\) and divides either fifth-factor weighted sum \(K_{UV}^{+}\) or \(K_{UV}^{-}\), then \(p\mid e=\gcd(B,C)\).

This is the unique possible common physical support channel.

## 2. The 5-adic atom table

M-75 states that exactly one of the six pairwise-coprime physical atoms contains \(5\). Combining that one-atom localization with (1) gives the following table. “Possible” means the atom is in the relevant support window; it does not assert that the prime exponent in the squareclass or weighted sum is odd.

| Unique atom containing 5 | \(c_1\) support window \(\{e,q_A\}\) | M-92 weighted-sum window \(\{v,e,q_B\}\) | Common channel |
|---|---:|---:|---|
| \(u\) | no | no | none |
| \(v\) | no | yes | none |
| \(e\) | yes | yes | \(e\) only |
| \(q_A\) | yes | no | none |
| \(q_B\) | no | yes | none |
| \(q_C\) | no | no | none |

Thus \(e\) is the only one-atom 5-state that can feed both the legacy \(c_1\) coordinate and the fifth-factor weighted-sum support. If the unique 5-atom is \(e\), the actual parity \(v_5(e)\bmod2\) and the actual valuations of \(K_{UV}^{\pm}\) still have to be computed; M-75/M-92/M-95 do not force 5 to occur in either weighted sum.

## 3. The 3-adic refinement

Every prime dividing \(q_A,q_B,q_C\) is \(1\bmod4\), so \(3\nmid q_Aq_Bq_C\). Consequently, if \(3\) occurs in \(c_1\), it must occur through \(e\). If this same 3 divides either weighted sum, M-92 forces \(3\mid B\), which is consistent with \(e\mid B\). This is the \(c_1\)-specific overlap; M-96 makes no claim that every 3-divisor of a weighted sum lies in a gcd atom.

## 4. Why this is useful and what it does not say

This gives a precise target for local calculations: the only physical atom where a \(3\)- or \(5\)-adic prime can simultaneously be visible to the legacy \(Q(i)\)-twist \(c_1\) and to the fifth elliptic quotient's weighted Kummer factors is \(e=BC\).

A future argument may combine:
- M-83's weighted K4-star valuation profile at the B-vertex;
- M-92's exceptional weighted-sum support and split/inert restriction;
- M-95's exact \(c_1\) squareclass and 2-adic unit orientation;
- M-78's unique Kummer-T index and torsion sign.

But no such valuation-to-Kummer identity is proved here. In particular, the table does not force 3 or 5 to divide \(K_{UV}^{\pm}\) when it lies in \(e\), does not determine the sign of a torsion coordinate, and does not close E1.

## 5. Crosslinks

- M-75: physical atom support and unique 5-atom theorem.
- M-78: Kummer-T selected index and sign.
- M-83: weighted K4-star valuation profile.
- M-92: fifth-factor weighted-sum exceptional-prime support.
- M-95: exact legacy Gaussian twist class \(c_1=[2^\epsilon e q_A]\).
- research/claims.json: machine-readable claim M-96.


## Later full-triple refinement

M-97 subsequently identifies \(c_2=[vq_C]\) and \(c_3=[uq_B]\) as well. M-96 is specifically the \(c_1\) subcase: its unique shared atom is \(e\). The full three-coordinate support transversal is M-98, where \(c_2\) shares through \(v\) and \(c_3\) through \(q_B\).
