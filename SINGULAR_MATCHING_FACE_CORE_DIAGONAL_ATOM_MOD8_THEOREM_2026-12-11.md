# Singular matching/face core forces the diagonal-atom residues modulo 8

**Date:** 2026-12-11  
**Claim:** M-137  
**Status:** exact hand-proved necessary-condition theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It refines the singular Smith-core classification M-134 by translating it through the primitive face triangles into congruences for the physical diagonal gcd atoms. It is not an elimination theorem.

## 1. Setup

Let \(A\) be the odd edge and \(B,C\) the even edges of a hypothetical primitive perfect cuboid. Write
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
Put
\[
b=v_2(B),\qquad c=v_2(C),\qquad \delta_2=|b-c|,
\]
and define the six physical gcd atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
The three normalized face-diagonal hypotenuses are
\[
P_A=G/e,\qquad P_B=F/u,\qquad P_C=E/v.
\]
Using M-116/M-124 notation, put
\[
x_E=\frac{E}{vq_C},\qquad x_F=\frac{F}{uq_B},\qquad
x_G=\frac{G}{eq_A}.
\]
Thus
\[
P_A=q_Ax_G,\qquad P_B=q_Bx_F,\qquad P_C=q_Cx_E.
\]
Let \(C_{MF}\) denote the M-124 matching/face gcd matrix, and let
\(\epsilon_E,\epsilon_F,\epsilon_G\) be its three residual coordinates.

## 2. Theorem (M-137)

If \(C_{MF}\) is singular, then
\[
\boxed{q_A\equiv1\pmod8,}
\]
and the other two diagonal atoms are determined exactly by the 2-adic valuations of the even edges:
\[
\boxed{
q_C\equiv
\begin{cases}
5\pmod8,&v_2(B)=2,\\
1\pmod8,&v_2(B)\ge3,
\end{cases}
\qquad
q_B\equiv
\begin{cases}
5\pmod8,&v_2(C)=2,\\
1\pmod8,&v_2(C)\ge3.
\end{cases}}
\tag{1}
\]
In particular, \(q_B,q_C\) are never both \(5\bmod8\). More precisely,
\[
\boxed{
q_Bq_C\equiv
\begin{cases}
5\pmod8,&\min\{v_2(B),v_2(C)\}=2,\\
1\pmod8,&\min\{v_2(B),v_2(C)\}\ge3.
\end{cases}}
\tag{2}
\]
The atom carrying residue \(5\bmod8\), when it exists, is the one opposite the even edge whose 2-adic valuation is exactly \(2\).

This statement is unconditional within the primitive perfect-cuboid hypotheses; it does not assume the all-odd Kummer-\(T\) branch or E1.

## 3. Proof

The atoms \(u,v,q_A,q_B,q_C\) are odd, since each is a gcd with one of the odd integers \(A,E,F,G\). The atom \(e=\gcd(B,C)\) is even in general, and
\[
v_2(e)=\min\{b,c\}.
\]
Thus division by \(u,v,q_A,q_B,q_C\) does not change 2-adic valuations.

By M-134, singularity of \(C_{MF}\) gives the following exact residual-coordinate alternatives:
\[
\begin{array}{c|c}
\delta_2&(\epsilon_E,\epsilon_F,\epsilon_G)\pmod8\\ \hline
2&(1,1,5)\\
\ge3&(1,1,1).
\end{array}
\tag{3}
\]
By M-133, every prime divisor of \(r_{EF},r_{EG},r_{FG}\) is \(1\bmod8\), so each of these overlap factors is itself \(1\bmod8\). Since
\[
x_E=r_{EF}r_{EG}\epsilon_E,\quad
x_F=r_{EF}r_{FG}\epsilon_F,\quad
x_G=r_{EG}r_{FG}\epsilon_G,
\]
equation (3) yields
\[
x_E\equiv x_F\equiv1\pmod8,\qquad
x_G\equiv
\begin{cases}
5\pmod8,&\delta_2=2,\\
1\pmod8,&\delta_2\ge3.
\end{cases}
\tag{4}
\]

We use the standard primitive-Pythagorean-triangle residue fact: if the even leg has 2-adic valuation exactly \(2\), the odd hypotenuse is \(5\bmod8\); if the even leg is divisible by \(8\), the odd hypotenuse is \(1\bmod8\).

The triples
\[
(A/u,C/u,P_B),\qquad (A/v,B/v,P_C)
\]
are primitive Pythagorean triples. Since \(u,v\) are odd, the even legs have valuations \(c\) and \(b\), respectively. Hence
\[
P_B\equiv
\begin{cases}5\pmod8,&c=2,\\1\pmod8,&c\ge3,\end{cases}
\quad
P_C\equiv
\begin{cases}5\pmod8,&b=2,\\1\pmod8,&b\ge3.\end{cases}
\tag{5}
\]
Using \(P_B=q_Bx_F\), \(P_C=q_Cx_E\) and (4), we obtain the asserted formulas for \(q_B,q_C\).

Finally, \((B/e,C/e,P_A)\) is also a primitive Pythagorean triple. Exactly one of \(B/e,C/e\) is even, and its 2-adic valuation is \(|b-c|=\delta_2\). Therefore
\[
P_A\equiv
\begin{cases}5\pmod8,&\delta_2=2,\\1\pmod8,&\delta_2\ge3.\end{cases}
\tag{6}
\]
Comparing (6) with \(P_A=q_Ax_G\) and (4) gives \(q_A\equiv1\pmod8\) in both cases. Since \(b,c\ge2\) and \(\delta_2\ge2\), at most one of \(b,c\) equals \(2\); this proves (2) and completes the proof. \(\square\)

## 4. What the theorem adds to the existing two-adic classification

M-134/M-135 determine the residual matching/face coordinates on the singular stratum. M-133 determines the overlap factors \(r_{EF},r_{EG},r_{FG}\) modulo \(8\). M-137 transports those restrictions through the three primitive face triangles and identifies the residue class of each *physical* diagonal gcd atom. In particular, the \(q_A\)-atom is forced into the \(1\bmod8\) class throughout the singular stratum, while \(q_B,q_C\) record which even edge has valuation exactly \(2\).

The theorem is a local arithmetic refinement of the surviving singular stratum. It does not show that the stratum is empty, and it does not by itself force any \(q\)-atom to be \(1\) as an integer.

## 5. Prior-art boundary

Targeted primary-source checks:
- Tim S. Roberts, “Some constraints on the existence of a perfect cuboid” (2010), especially Theorem 3. It proves that every prime factor of the body diagonal is \(1\bmod4\), and gives edge-divisibility constraints, but does not state the singular matching/face Smith condition or the atom-by-atom \(q_A,q_B,q_C\bmod8\) allocation.
- Thomas A. Plick, “A New Constraint on Perfect Cuboids,” *INTEGERS* 17 (2017), A3. It proves a modulo-\(125\) divisibility constraint on the seven segment lengths, but does not state this gcd-atom classification.
- The exact M-133/M-134 residual-coordinate statements are the internal inputs, not prior-art evidence for the new atom-level conclusion.

No exact statement of (1)–(2) was located in these targeted primary sources or in searches for the physical \(q\)-atoms and the singular matching/face condition. This is a candidate novel synthesis relative to the inspected corpus, not an absolute priority certificate. The standard Pythagorean hypotenuse residues used in the proof are classical.

## 6. Dependencies and limitations

- M-133: pairwise face-diagonal overlap primes are \(1\bmod8\).
- M-134: singular matching/face core two-adic rigidity.
- M-124/M-121: normalized face-diagonal and primitive-triangle identities.
- Hypotheses: primitive perfect cuboid with integral body diagonal; \(C_{MF}\) singular.
- No E1 assumption, no Kummer-branch assumption, and no computational evidence is needed.
- Does not prove E1, eliminate the singular core, or prove perfect-cuboid nonexistence.
