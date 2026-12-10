# Seven new closures in the \(p^2q\) body-diagonal orbit frontier

**Date:** 2026-12-09  
**Status:** hand proof in the stated seven-state model; exact symbolic identities and finite-field counts checked by verify_p2q_discriminant_obstructions.py.  
**Scope:** the 22 open conjugation-orbits in AMRAL's 2026-11-08 \(g=p^2q\) seven-state reduction. This does not exclude all \(p^2q\) body diagonals and does not solve the perfect-cuboid problem.

## 1. Result

The AMRAL crystallization preprint, [Which body diagonals a perfect cuboid can have: prime powers, products of two primes, and the 22 open orbits of \(p^2q\)](https://amral.evemisslab.com/zh/perfect-cuboid/papers/body-diagonal-factorization/files/body-diagonal-factorization-v0.1.md), lists 22 open orbits under conjugation of the \(q\)-Gaussian prime. It is used here as the source of the seven-state parametrization and frontier list, not as a peer-reviewed theorem. A relation and its conjugate are distinct conditions; both must be excluded to close an orbit.

A new discriminant argument closes **seven** of those 22 orbits:

| Open-orbit representative | Conjugate relation | Obstruction |
|---|---|---|
| \(A+C=F\) | \(A+C=G\) | rank-zero quartic \(V^2=T^4-3T^2+1\) |
| \(A+F=C\) | \(A+G=C\) | same rank-zero quartic |
| \(B+F=G\) | \(B+G=F\) | same rank-zero quartic |
| \(D+F=E\) | \(E+G=D\) | \(D>E\), then \(3-\xi^2\) square would make \(3\) a sum of two rational squares |
| \(C+D=G\) | \(C+E=F\) | same \(3-\xi^2\) obstruction |
| \(D+G=C\) | \(E+F=C\) | \(3\xi^2-1\) square would make \(3\) a sum of two rational squares |
| \(D+G=E\) | \(E+F=D\) | \(D>E\), then same \(3\xi^2-1\) obstruction |

Thus the stated 22-orbit frontier is reduced to **15 remaining orbits**, conditional only on the seven-state parametrization and its stated rational parameter domain. No assumption about primality beyond that parametrization is used in the exclusions.

## 2. Parameter and discriminant setup

Use the notation of the external seven-state reduction:
\[
t=m/n,\quad s=u/v\in\mathbb Q\cap(0,1),\qquad
\alpha=2\arctan t,\quad\beta=2\arctan s.
\]
The seven even-leg states are \(g|\sin\theta_J|\), with
\[
\theta_A=\alpha,\ \theta_B=2\alpha,\ \theta_C=\beta,\ 
\theta_D=\alpha+\beta,\ \theta_E=\alpha-\beta,\ 
\theta_F=2\alpha+\beta,\ \theta_G=2\alpha-\beta.
\]
Put
\[
\xi=\tan\alpha=\frac{2t}{1-t^2},\qquad
\eta=\tan\beta=\frac{2s}{1-s^2}.
\]
Then \(\xi,\eta\in\mathbb Q_{>0}\), and the crucial extra square condition is
\[
1+\xi^2=\sec^2\alpha
=\left(\frac{1+t^2}{1-t^2}\right)^2\in(\mathbb Q^\times)^2.
\tag{2.1}
\]
Likewise \(1+\eta^2\) is a rational square, although the closures below only need (2.1).

For a relation \(J+K=L\), the required equation is
\[
\sin^2\theta_J+\sin^2\theta_K=\sin^2\theta_L.
\]
The squared sines are rational functions of \(\xi,\eta\):
\[
\begin{aligned}
A&=\frac{\xi^2}{1+\xi^2},&
B&=\frac{4\xi^2}{(1+\xi^2)^2},&
C&=\frac{\eta^2}{1+\eta^2},\\
D&=\frac{(\xi+\eta)^2}{(1+\xi^2)(1+\eta^2)},&
E&=\frac{(\xi-\eta)^2}{(1+\xi^2)(1+\eta^2)},\\
F&=\frac{(2\xi+(1-\xi^2)\eta)^2}{(1+\xi^2)^2(1+\eta^2)},&
G&=\frac{(2\xi-(1-\xi^2)\eta)^2}{(1+\xi^2)^2(1+\eta^2)}.
\end{aligned}
\tag{2.2}
\]
From this point on, \(A,\ldots,G\) denote the normalized **squared** state lengths in (2.2), not the unsquared leg lengths \(g|\sin\theta_J|\). Thus the paper's orbit label \(A+C=F\) means the squared Pythagorean relation \(\sin^2\theta_A+\sin^2\theta_C=\sin^2\theta_F\); the common factor \(g^2\) has been divided out.

Every one of the 22 relations is at most quadratic in \(\eta\) after removing factors known to be nonzero on the nondegenerate \(p\ne q\) domain: \(\xi,\eta>0\) and \(\xi\ne\eta\), so \(\xi,\eta,\xi+\eta,\xi-\eta\) are nonzero. A rational solution therefore forces its quadratic discriminant to be a rational square. This is the key compression: a two-parameter orbit equation yields a one-variable necessary condition in \(\xi\).

## 3. The rank-zero quartic

The central curve is
\[
\mathcal C:\quad V^2=T^4-3T^2+1.
\tag{3.1}
\]

### 3.1 Birational elliptic model

For \(T\ne0\), put
\[
U=\frac{V+1}{T^2},\qquad W=T(U^2-1),\qquad
X=2U-3,\qquad Y=2W.
\]
Using (3.1), direct substitution gives
\[
Y^2=X(X+1)(X+5)=X^3+6X^2+5X.
\tag{3.2}
\]
The inverse rational map on a dense open set is
\[
U=\frac{X+3}{2},\qquad
T=\frac{Y}{2(U^2-1)},\qquad V=UT^2-1.
\]
Thus the smooth projective genus-one model of \(\mathcal C\) is isomorphic over \(\mathbb Q\) to
\[
E:\quad Y^2=X^3+6X^2+5X.
\]

### 3.2 Rank-zero 2-isogeny descent

The curve \(E\) has the rational 2-isogenous curve
\[
E':\quad Y^2=X^3-12X^2+16X.
\]
For \(E:y^2=x^3+ax^2+bx\), the standard 2-isogeny descent map has image in the squareclasses represented by signed squarefree divisors of \(b\). Here \(b=5\), so the only possible classes are
\[
\{1,-1,5,-5\}.
\]
All four occur on \(E\): the identity gives \(1\), and the rational 2-torsion points
\[
(0,0),\ (-1,0),\ (-5,0)
\]
give \(5,-1,-5\), respectively. Hence \(|\alpha(E)|=4\).

For \(E'\), \(b'=16\), so the only possible classes are \(\{\pm1\}\). Every real point of \(E'\) has \(X\ge0\), because \(X^2-12X+16>0\) for \(X<0\), making \(X(X^2-12X+16)<0\). Thus the negative class cannot occur and \(|\alpha(E')|=1\).

The standard rank identity for a rational 2-isogeny is \(2^{r+2}=|\operatorname{Im}(\alpha_E)|\,|\operatorname{Im}(\alpha_{E'})|\); see Dixit–Murty–Pathak, [A Function Related to the Mordell-Weil Rank of Elliptic Curves, §2](https://www.imsc.res.in/~anupdixit/rankproblem.pdf). It gives
\[
2^{\operatorname{rank}E(\mathbb Q)}
=\frac{|\alpha(E)|\,|\alpha(E')|}{4}
=\frac{4\cdot1}{4}=1.
\]
Therefore \(\operatorname{rank}E(\mathbb Q)=0\).

The discriminant of \(E\) is \(6400\), so it has good reduction at 3 and 7. Direct counts give
\[
\#E(\mathbb F_3)=4,\qquad \#E(\mathbb F_7)=4.
\]
Reduction at these two distinct good primes bounds the full rational torsion subgroup by order 4 (for each primary component, use a reduction prime different from that component's characteristic). Since \(E\) already has four rational 2-torsion points, \(E(\mathbb Q)\) consists exactly of
\[
O,\ (0,0),\ (-1,0),\ (-5,0).
\]
The quartic \(\mathcal C\) has four rational points already: \((T,V)=(0,\pm1)\) and its two rational points at infinity. Hence these are all its rational points. In particular,
\[
\boxed{\mathcal C(\mathbb Q)\text{ has no finite point with }T\ne0.}
\tag{3.3}
\]

This is a proof, not a bounded search. The accompanying script checks the birational identity and the finite-field point counts; the rank conclusion comes from the written 2-isogeny descent.

## 4. The elementary \(3\)-sum-of-two-squares obstruction

There are no \(a,b\in\mathbb Q\) with \(a^2+b^2=3\). Indeed, clearing denominators and taking a primitive integer triple gives
\[
A^2+B^2=3C^2.
\]
Modulo 3, the only way two squares sum to 0 is \(A\equiv B\equiv0\pmod3\). Then \(3\mid A,B\), and the equation forces \(3\mid C\), contradicting primitivity.

Consequently neither of the following can be a rational square:
\[
3-\xi^2,\qquad 3\xi^2-1.
\tag{4.1}
\]
For the first, a square \(r^2=3-\xi^2\) gives \(3=\xi^2+r^2\). For the second, \(r^2=3\xi^2-1\) gives
\[
3=(1/\xi)^2+(r/\xi)^2.
\]

## 5. The seven orbit closures

### 5.1 Three orbits closed by the rank-zero quartic

For \(A+C=F\) and its conjugate \(A+C=G\), remove the nonzero common factor \(\xi\) from the cleared equation. The resulting quadratic in \(\eta\) has discriminant
\[
\Delta_\eta=4(4-\xi^2)(1+\xi^2)^2.
\]
By (2.1), rationality of \(\eta\) forces \(4-\xi^2\) to be a rational square. Substituting \(\xi=2t/(1-t^2)\) gives
\[
4-\xi^2
=\frac{4(t^4-3t^2+1)}{(1-t^2)^2}.
\]
Thus \(t\) would be a finite nonzero rational point on (3.1), impossible by (3.3). This closes the orbit represented by \(A+C=F\).

The same discriminant occurs for \(A+F=C\) and its conjugate \(A+G=C\), so the orbit represented by \(A+F=C\) also closes.

For \(B+F=G\) and its conjugate \(B+G=F\), the reduced quadratic discriminant is
\[
\Delta_\eta=4(\xi^4-3\xi^2+1).
\]
A rational solution would give a finite nonzero rational point \((T,V)=(\xi,\sqrt{\xi^4-3\xi^2+1})\) on (3.1), again impossible. This closes the orbit represented by \(B+F=G\).

### 5.2 Four orbits closed by \(3\notin\mathbb Q^2+\mathbb Q^2\)

The reduced quadratic discriminants for the following relations are:
\[
\begin{array}{c|c}
\text{relation}&\Delta_\eta\\ \hline
E+G=D&16\xi^2(3-\xi^2)(1+\xi^2)\\
C+D=G&16\xi^2(3-\xi^2)(1+\xi^2)\\
C+E=F&16\xi^2(3-\xi^2)(1+\xi^2)\\
D+G=C&16\xi^2(3\xi^2-1)(1+\xi^2)\\
E+F=C&16\xi^2(3\xi^2-1)(1+\xi^2)\\
E+F=D&16\xi^2(3\xi^2-1)(1+\xi^2).
\end{array}
\]
Since \(\xi\ne0\) and \(1+\xi^2\) is a rational square, the first three force \(3-\xi^2\) square and the last three force \(3\xi^2-1\) square. Both are impossible by §4.

The remaining relations in two of these orbits are \(D+F=E\) and \(D+G=E\). They are excluded directly because
\[
\sin^2(\alpha+\beta)-\sin^2(\alpha-\beta)
=\sin(2\alpha)\sin(2\beta)>0,
\]
so \(D>E\); a Pythagorean relation with \(E\) as hypotenuse cannot have \(D\) as one of its legs. Thus:
- the orbit represented by \(D+F=E\) is closed together with its conjugate \(E+G=D\);
- the orbit represented by \(D+G=E\) is closed together with its conjugate \(E+F=D\).

The two remaining pairs are excluded in both orientations by the discriminant conditions:
- \(C+D=G\) and \(C+E=F\);
- \(D+G=C\) and \(E+F=C\).

### 5.3 Exact scope

The six displayed discriminant conditions and the two strict inequalities account for the four sum-of-two-squares orbits. Together with the three rank-zero quartic orbits, this closes seven of the 22 listed orbits. Fifteen remain.

The exclusions do **not** prove that all \(p^2q\) body diagonals are impossible. The other 15 orbit equations may have rational solutions or may be excluded by further arithmetic; neither possibility is established here.

## 6. Full discriminant map for the 22 listed representatives

For continued work, the 22 representatives reduce to the following one-variable square conditions (after removing only factors nonzero on the open domain). This is a useful map of the frontier:

| Representative | Necessary square condition from \(\Delta_\eta\) | Current disposition |
|---|---|---|
| \(A+C=F\) | \(4-\xi^2\) | closed by §3 |
| \(A+D=G\) | \(9-7\xi^2\) | open |
| \(A+F=C\) | \(4-\xi^2\) | closed by §3 |
| \(A+F=E\) | \(9-7\xi^2\) | open |
| \(A+F=G\) | \(-(\xi^3-4\xi^2+\xi+4)(\xi^3+4\xi^2+\xi-4)\) | open |
| \(B+C=D\) | \(\xi^6+3\xi^4-13\xi^2+1\) | open |
| \(B+D=C\) | same sextic | open |
| \(B+D=F\) | same sextic | open |
| \(B+D=G\) | \(\xi^6-5\xi^4-13\xi^2+9\) | open |
| \(B+F=D\) | first sextic | open |
| \(B+F=E\) | second sextic | open |
| \(B+F=G\) | \(\xi^4-3\xi^2+1\) | closed by §3 |
| \(C+D=F\) | discriminant \(1\) after removing a nonzero factor | open |
| \(C+D=G\) | \(3-\xi^2\) | closed by §4 |
| \(C+F=G\) | discriminant \(1\) after removing a nonzero factor | open |
| \(D+F=C\) | discriminant \(1\) after removing a nonzero factor | open |
| \(D+F=E\) | \(3-\xi^2\) for its conjugate; \(D>E\) directly | closed |
| \(D+F=G\) | \(2(\xi^2-1)(\xi^2-3)\) | open |
| \(D+G=A\) | \(9\xi^2-7\) | open |
| \(D+G=C\) | \(3\xi^2-1\) | closed by §4 |
| \(D+G=E\) | \(3\xi^2-1\) for its conjugate; \(D>E\) directly | closed |
| \(D+G=F\) | \(2(\xi^2-1)(3\xi^2-1)\) | open |

The conjugate of a representative is obtained by \(D\leftrightarrow E\), \(F\leftrightarrow G\), with \(A,B,C\) fixed. The exact discriminant identities for the closed orbits are checked by the companion script.

## 7. Verification and limitations

Run:
    python verify_p2q_discriminant_obstructions.py

The script uses SymPy exact rational functions to verify the raw discriminant map for all 22 frontier representatives, the 14 representative/conjugate discriminants used in the seven closures, the birational identity (3.2), and the finite-field point counts. It does not prove the 2-isogeny rank formula; that argument is written in §3.2.

The proof assumes the seven-state model and the parameter domain \(t,s\in\mathbb Q\cap(0,1)\) exactly as stated in the external paper. It does not assume that every prime pair in the scan is represented, nor does it use the paper's bounded search as proof.

## 8. Consequence for repository priorities

The common-hypotenuse route should no longer be described as wholly paused due to overlap. Its broad framework overlaps prior work, but this is a specific new rational-discriminant refinement of the 22-orbit frontier. The immediate next target is the 15 remaining discriminant classes in §6, especially the two sextic families and the two quartic products. The master-tuple E1 route remains the strongest direct global target; this \(p^2q\) result is a bounded factorization subproblem, not a replacement.


## Cross-program links (second-generation)

UNRESTRICTED_COMMON_HYPOTENUSE_REDUCTION_2026-12-09.md supplies the seven-state setup; verify_p2q_discriminant_obstructions.py is the exact algebraic regression; E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md and ATOM_VISIBILITY_MATRIX_2026-12-09.md suggest possible 5-adic annotations on the 15 remaining orbits, but the map from orbit labels to physical gcd atoms is not known.
