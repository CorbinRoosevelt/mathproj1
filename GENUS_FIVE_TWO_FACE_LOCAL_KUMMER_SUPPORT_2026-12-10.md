# Two-face support of the four genus-five half-Kummer images

**Date:** 2026-12-10  
**Claim:** M-30  
**Status:** exact corollary of the M-28 local sum-parity table and the M-29 four-quotient Kummer incidence matrix. It is a local support theorem in the all-odd rank-two Kummer-\(T\) branch, not a global obstruction.

## 1. The two-face rule

The four elliptic quotients correspond to the four triangular faces of the sum-\(K_4\) on vertices \(\{B,E,G,D\}\):
\[
\begin{array}{c|c}
\text{quotient}&\text{face edges}\\ \hline
E_{UV}&BE,\ BG,\ EG\\
E_{UW}&BE,\ BD,\ ED\\
E_{VW}&BG,\ BD,\ GD\\
E_\Sigma&EG,\ ED,\ GD
\end{array}
\]
Each quotient's Kummer vector is the pairwise-sum image of the three square classes on its face.

If the local parity vector of the six sum classes has exactly one nonzero edge coordinate, then:
- the two quotient faces containing that edge have nontrivial Kummer vectors;
- the other two quotient faces have trivial Kummer vectors;
- each of the two nontrivial three-coordinate Kummer vectors has exactly two nonzero entries.

This follows immediately because a single nonzero edge class occurs in exactly two of the three pairwise products on each incident face.

## 2. The physical support-to-face table

M-28 shows that, for odd \(p\mid N\) in the all-odd rank-two T branch, at most one of the six sum classes has odd valuation. If that bit is nonzero, the support and affected quotient halves are:

| Physical support of \(p\) | Potentially odd sum | Quotient halves with nontrivial Kummer vector |
|---|---|---|
| \(v=(A,B)\) | \(B+E\) | \(Q_{UV},Q_{UW}\) |
| \(e=(B,C)\) | \(B+G\) | \(Q_{UV},Q_{VW}\) |
| \(q_A=(A,D)\) | \(G+D\) | \(Q_{VW},Q_\Sigma\) |
| \(q_B=(B,D)\) | \(B+D\) | \(Q_{UW},Q_{VW}\) |
| \(q_C=(C,D)\) | \(E+D\) | \(Q_{UW},Q_\Sigma\) |
| only \(B\) | \(E+G\) | \(Q_{UV},Q_\Sigma\) |

The parity bit in each row may be zero; the table says which two quotients become nontrivial **if** that bit is one. For \(u=(A,C)\) and singleton support only on \(A\) or \(C\), all six sum valuations are even, so all four half-point Kummer vectors are locally trivial. Support only on \(D\) is impossible in this branch by M-25.

Thus the six possible nonzero edge states each select exactly the two faces incident to that edge. The physical atoms \(v,e,q_A,q_B,q_C\) and singleton \(B\) cover five of the six sum edges; the \(u\), singleton-A, and singleton-C strata produce the zero state.

## 3. Why this is more than a rank count

M-29 proves that the four quotient maps together still have rank 5 and common-twist kernel. M-30 identifies the *shape* of each local image arising from a physical prime: it is supported on the two faces adjacent to one sum edge. The missing common twist does not erase this support pattern, because adding the all-one vector changes no pairwise Kummer coordinate.

The resulting local picture is:
\[
\text{physical atom}
\longrightarrow
\text{one sum edge (or zero)}
\longrightarrow
\text{the two incident elliptic faces}.
\]
This is a precise incidence statement between the original physical gcd graph and the second genus-five sum graph.

## 4. Scope and next question

- M-30 uses only M-28's local parity table and M-29's exact four-quotient matrix.
- It does not assert that the potentially odd parity bit is always nonzero.
- It does not determine the common square-class twist, full valuation magnitudes, or signs of \(v_p(t_i)\).
- It does not establish local Selmer incompatibility or global perfect-cuboid nonexistence.

The next arithmetic question is whether the two-face Kummer pattern, together with the M-25 selected T-index and the sign of the relevant sum/difference factor, is compatible with the local Kummer images of all four elliptic curves simultaneously.


## M-31 dual-K4 interpretation

The two-face support rule is equivalently a single-edge state in the dual K4 on quotient vertices `(Q_UV,Q_UW,Q_VW,Q_Sigma)`. M-31 records the bijection from `v,e,q_A,q_B,q_C` and singleton-B support to its six dual edges. See `PHYSICAL_SUPPORT_TO_DUAL_GENUS_FIVE_K4_2026-12-10.md`.
