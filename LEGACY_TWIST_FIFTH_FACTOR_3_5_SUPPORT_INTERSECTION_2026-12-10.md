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

M-92 proves that every odd prime \(p\) dividing either fifth-factor weighted sum
\[
K_{UV}^{\pm}=VE\pm UG
\]
satisfies \(p\mid B\) or \(p\equiv1,7\pmod8\). In particular, for \(p=3\) or \(5\), divisibility of either weighted sum forces \(p\mid B\). The physical atom incidence on \(B\) is
\[
B\supseteq v e q_B,
\]
so the possible atom support window is
\[
\{v,e,q_B\}.
\]

The two windows intersect in exactly one atom:
\[
\boxed{\{e,q_A\}\cap\{v,e,q_B\}=\{e\}.}
\tag{1}
\]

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

Every prime dividing \(q_A,q_B,q_C\) is \(1\bmod4\), so \(3\nmid q_Aq_Bq_C\). Consequently, if \(3\) occurs in \(c_1\), M-95 forces it to occur through \(e\). M-92 also forces any 3 dividing \(K_{UV}^{\pm}\) to divide \(B\), whose only possible 3-atoms are \(v,e\) because \(q_B\) is a unit at 3. Their intersection with the \(c_1\) support is again \(e\).

Hence the same unique overlap atom \(e\) controls both exceptional primes \(3\) and \(5\), although their global support theorems are different.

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
