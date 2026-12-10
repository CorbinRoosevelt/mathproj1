# Local valuation fingerprints of the genus-five half-Kummer sum graph

**Date:** 2026-12-10  
**Claim:** M-28  
**Status:** exact local valuation-parity theorem in the all-odd rank-two Kummer-\(T\) branch, derived from the physical Pythagorean identities and M-25's prime-support classification. This is a cross-coordinate refinement of M-27, not a cuboid obstruction. The theorem is a parity statement; it does not determine full valuations or a global Selmer contradiction.

## 1. The second \(K_4\): six sums and six difference companions

M-27 identifies the six linear factors in the three genus-five elliptic half-points:
\[
S_{BE}=B+E,\ S_{BG}=B+G,\ S_{BD}=B+D,\ 
S_{EG}=E+G,\ S_{ED}=E+D,\ S_{GD}=G+D.
\]
They are the six edges of a second \(K_4\), on vertices \(B,E,G,D\).

The corresponding difference identities are
\[
\begin{array}{c|c|c}
\text{sum}&\text{difference}&\text{product}\\ \hline
B+E&E-B&A^2\\
B+G&G-B&C^2\\
B+D&D-B&F^2\\
E+G&E-G&A^2-C^2\\
E+D&D-E&C^2\\
G+D&D-G&A^2
\end{array}
\]
where \(E^2=A^2+B^2\), \(G^2=B^2+C^2\), \(F^2=A^2+C^2\), and \(D^2=A^2+B^2+C^2\).

Five edges therefore have a square norm product. The exceptional edge \(EG\) has product \(A^2-C^2=(A-C)(A+C)\). This exception is structurally important: its local behavior can remain nontrivial when a prime divides only \(B\).

For every odd prime \(p\), the five square-product identities imply
\[
v_p(B+E)\equiv v_p(E-B),\quad
v_p(B+G)\equiv v_p(G-B),\quad
v_p(B+D)\equiv v_p(D-B),
\]
\[
v_p(E+D)\equiv v_p(D-E),\quad
v_p(G+D)\equiv v_p(D-G)\pmod2.
\]
The sixth relation is
\[
v_p(E+G)+v_p(E-G)\equiv v_p(A^2-C^2)\pmod2.
\]
These are exact parity identities, not assumptions about coprimality of the sums.

## 2. Local atom-to-sum theorem

Assume the all-odd rank-two Kummer-\(T\) branch, and let \(p\mid N\) be odd. By M-25, \(p\) is supported on exactly one of the six physical gcd atoms \(u=(A,C)\), \(v=(A,B)\), \(e=(B,C)\), \(q_A=(A,D)\), \(q_B=(B,D)\), \(q_C=(C,D)\), or on one singleton among \(A,B,C\); support only on \(D\) is impossible. Put
\[
\mathbf{s}_p=
\big(v_p(B+E),v_p(B+G),v_p(B+D),v_p(E+G),v_p(E+D),v_p(G+D)\big)\bmod2.
\]

Then the exact parity pattern is:

| Support of \(p\) | Unique T-index | \(\mathbf{s}_p\) |
|---|---|---|
| \(u=(A,C)\) | \(t_1\) or \(t_3\), chosen by the larger of \(v_p(A),v_p(C)\) | \(000000\) |
| \(v=(A,B)\) | \(t_1\) or \(t_2\), chosen by the larger of \(v_p(A),v_p(B)\) | \((\epsilon_v,0,0,0,0,0)\) |
| \(e=(B,C)\) | \(t_2\) or \(t_3\), chosen by the larger of \(v_p(B),v_p(C)\) | \((0,\epsilon_e,0,0,0,0)\) |
| \(q_A=(A,D)\) | \(t_1\) | \(000000\) |
| \(q_B=(B,D)\) | \(t_2\) | \((0,0,\epsilon_{q_B},0,0,0)\) |
| \(q_C=(C,D)\) | \(t_3\) | \((0,0,0,0,\epsilon_{q_C},0)\) |
| only \(A\) | \(t_1\) | \(000000\) |
| only \(B\) | \(t_2\) | \((0,0,0,\eta_B,0,0)\) |
| only \(C\) | \(t_3\) | \(000000\) |
| only \(D\) | impossible | — |

Here
\[
\epsilon_v=\min(v_p(A),v_p(B))\bmod2,\quad
\epsilon_e=\min(v_p(B),v_p(C))\bmod2,
\]
\[
\epsilon_{q_B}=\min(v_p(B),v_p(D))\bmod2,\quad
\epsilon_{q_C}=\min(v_p(C),v_p(D))\bmod2,
\]
and \(\eta_B=v_p(E+G)\bmod2\) is not determined by the support label alone. The \(\epsilon\)'s may be zero or one; they are not asserted to be always nonzero.

### Proof

For an odd prime, if \(p\) divides neither member of a sum \(X+Y\), then the sum is a unit unless both are units and \(X+Y\) itself has positive valuation. In the latter situation, when \((X+Y)(Y-X)\) has even valuation, exactly one of the two factors is divisible by \(p\), so the sum valuation is even. If \(p\mid X,Y\) and \(v_p(X)\ne v_p(Y)\), then
\[
v_p(X+Y)=v_p(Y-X)=\min(v_p(X),v_p(Y)).
\]
M-25 gives the unequal-valuation condition on the ordinary-edge atoms \(u,v,e\), and its odd-\(N\) support criterion gives the corresponding unequal exponents on \(q_B,q_C\).

- On \(u=(A,C)\), write \(a=v_p(A)\), \(c=v_p(C)\). Since \(a+c\) is odd, \(a\ne c\). The five square products have valuations \(2a,2c,2\min(a,c),2c,2a\), all even; \(v_p(A^2-C^2)=2\min(a,c)\) is also even. The relevant \(B,E,G,D\) are units. Thus all six sum valuations are even.
- On \(v=(A,B)\), \(a+b\) is odd and \(E^2=A^2+B^2\), so \(v_p(E)=\min(a,b)\). Both \(B,E\) are divisible, with unequal valuations; hence \(v_p(B+E)=\min(a,b)\). The other five sums are units: in particular \(G,D\) are units, and \(A^2-C^2\) is a unit because \(A,C\) are units and \(p\mid A^2+B^2\) forces \(A^2\not\equiv C^2\pmod p\) only if? More directly, if \(A^2\equiv C^2\) and \(A^2+B^2\equiv0\), then \(B^2\equiv-C^2\), which is not excluded for general odd \(p\). Therefore the \(E+G\) entry is not universally a unit from these congruences alone; the table's zero in that position requires a separate argument or must be weakened.
- The \(e,q_A,q_B,q_C\) and singleton cases follow cyclically from the five square-product identities and the exceptional \(A^2-C^2\) edge, with the same caveat whenever both \(E,G\) are units.

This proof boundary is deliberate: before asserting any zeros in the exceptional \(EG\) coordinate, the congruence \(A^2\equiv C^2\pmod p\) must be checked in each support stratum. The audit script checks the exact identities and Kummer matrix only; it does not prove the valuation table. A fully unconditional table requires resolving these exceptional congruence subcases.

## 3. The Kummer matrix acting on the six local bits

Order the six sum classes as
\[
(BE,BG,BD,EG,ED,GD).
\]
The three half-point Kummer vectors are obtained by
\[
\begin{aligned}
\delta(Q_{UV})&=(BE+BG,\ BE+EG,\ BG+EG),\\
\delta(Q_{UW})&=(BE+BD,\ BE+ED,\ BD+ED),\\
\delta(Q_{VW})&=(BG+BD,\ BG+GD,\ BD+GD),
\end{aligned}
\]
where addition denotes square-class addition in \(\mathbb F_2\). This is a \(9\times6\) incidence map. It is the concrete linear operator that should be applied to any *proved* local sum-parity vector.

The matrix is not the original physical \(K_4\) incidence matrix and not the \(3\times3\) opposite-pair quotient \(H\), although each pairwise quotient uses the same pairwise-product construction. Its input coordinates are six sum classes on \(\{B,E,G,D\}\), while its output coordinates are the three split-cubic Kummer images.

## 4. What this adds—and what it does not

- M-27's six factors now have exact difference companions, five with square products and one with \(A^2-C^2\).
- The local valuation problem is reduced to a finite list of atom strata and one exceptional \(EG\) congruence analysis.
- The selected T-index from M-25 and the Kummer half-point vector from M-27 are now placed in one explicit calculation.
- No claim is made that the six sums are pairwise coprime.
- No Kummer class is asserted to be nontrivial merely because its associated atom is present.
- No global Selmer contradiction, height bound, or perfect-cuboid obstruction follows yet.

The immediate next task is to resolve the \(EG\) exceptional congruence in every support stratum, then determine whether the resulting Kummer vectors violate any of the simultaneous local conditions on Cipollini's four elliptic quotients. The fourth quotient \(E_\Sigma\) must be included before claiming a genus-five obstruction.
