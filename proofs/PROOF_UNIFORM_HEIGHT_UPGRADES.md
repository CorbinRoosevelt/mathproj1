# Unconditional replacement proofs for eight formerly GRH-conditional fibers

The eight fibers are (38,29), (41,18), (64,49), (64,55), (73,64), (74,3),
(92,13), and (100,59). For each, the conclusion is CLOSED_UNCONDITIONAL.
No GRH, BSD, finiteness of Sha, analytic-rank conjecture, or global height-search
bound is a premise. The same reduction also supplies the first stage for (71,64).

## 1. Exact necessary curve and the original master-tuple map

Put U=m^2-n^2, V=2mn, W=m^2+n^2, with the exact positive integers in
FIBER_DATA_AND_CERTIFICATE_INDEX.md. Consider the smooth projective curve C whose
affine equations are

    y_U^2=t^2+U^2, y_V^2=t^2+V^2, y_W^2=t^2+W^2.

The distinct nonzero values U^2,V^2,W^2 give six distinct branch points over the
algebraic closure. The degree-eight cover of the t-line has total ramification
contribution 24, hence 2g-2=-16+24=8 and genus g=5. Its normalization has eight
rational points above infinity, distinguished by y_i/t=+1 or -1. At t=0 it has
eight rational points, y_i=+d_i or -d_i. No branch point is rational, because
t^2=-d_i^2 with d_i nonzero has no rational solution.

For the original other Pythagorean tuple set U1=a^2-b^2>0, V1=2ab>0,
W1=a^2+b^2, with a>b>0. The original fiber's required square quantities include

    M=(V1 U)^2+(U1 V)^2,
    F=(W1 U)^2+(U1 V)^2.

When M,F are squares, the exact forward map is

    t=U V1/U1, y_U=U W1/U1,
    y_V=sqrt(M)/U1, y_W=sqrt(F)/U1.

The last equality uses U^2+V^2=W^2 and W1^2=U1^2+V1^2. Choose positive square
roots; then all four coordinates are positive. The denominator U1 is nonzero.
This map is also derived in the preserved note
../solo_two_hours_20260909/DIRECT_MASTER_MAP_FINAL_AUDIT.md. Only this forward
implication is needed; no unproved inverse-map surjectivity is used. The t=0 and
infinity points cannot be images of positive tuples. Conversely, a rational C
point with finite t nonzero can be moved by the sign involutions to t,y_i>0,
so excluding this positive region classifies C(Q) as the sixteen boundary points.

## 2. Four elliptic quotients and explicit rational halves

Use labels E_UV,E_UW,E_VW for

    E_ij: Y^2=X(X+d_i^2)(X+d_j^2),
    P_ij=(t^2,t y_i y_j),

and Eplus (also written E_A) for

    E_A: Y^2=(X+U^2)(X+V^2)(X+W^2),
    P_A=(t^2,y_U y_V y_W).

All raw a1=a3=0. These polynomial maps extend on the smooth projective models.
They send the eight infinity points to the elliptic origin. At each such point
X=t^2 has a double pole, so each pullback of the origin is the same divisor,
the sum of the eight infinity points. There are no finite poles or omitted
singular points. At finite t=0 the pair maps land at (0,0); this is retained.

For t,y_i>0 define

    Q_ij=((t+y_i)(t+y_j), (t+y_i)(t+y_j)(y_i+y_j)),
    Q_A=(t^2+y_U y_V+y_U y_W+y_V y_W,
         (y_U+y_V)(y_U+y_W)(y_V+y_W)).

Direct substitution and the duplication formula give 2Q_ij=P_ij and 2Q_A=P_A.
The separate script audit_half_identities.py proves these identities over a
rational function field, including the Y coordinates. All displayed factors and
the duplication denominators 2Y(Q) are positive, so no zero-factor exception
occurs for a target point. Sign choices at local places are all retained below.

For a split cubic with roots e1,e2,e3, use the standard full-2 Kummer map
delta(Q)=(X(Q)-e1,X(Q)-e2,X(Q)-e3) modulo rational squares. At a root replace
the zero difference by the product of the other root differences; at O use
(1,1,1). In bit encoding the identity is (0,0,0). The root order for E_ij is
(0,-d_i^2,-d_j^2), and for E_A it is (-U^2,-V^2,-W^2).

Writing a_i=t+y_i and b_ij=y_i+y_j gives

    delta(Q_ij)=(a_i a_j, a_i b_ij, a_j b_ij),
    delta(Q_A)=(b_UV b_UW, b_UV b_VW, b_UW b_VW).

Every class here is positive. The three first pair-coordinates multiply to a
square. Moreover delta(Q_A)_i equals the product of the two corresponding
i-root coordinates on the pairs containing i. Their ratio is the explicit
square a_i^2. These exact cross-quotient restrictions, when both quotients are
included, are necessary, not an assumption that every compatible state lifts.

## 3. Algebraic ranks and exactly the subgroup information required

Every used quotient's rank upper bound is computed algebraically by PARI
ellrank(2), with proof.all(True), factor_proven=1 and seed 1. A separate public
Magma run confirms each of the 27 bounds using rational 2-isogeny descents;
verify_magma_ranks.json binds each transcript to its exact raw coefficients.
All cubics split over Q, and all relevant rational 2-torsion is explicit. These
computations do not infer a rank from L-values or a conditional class group.

The exact rational points are listed in the JSON curve-component certificates.
Let H be the group they generate together with the complete rational torsion
group. We test every nonzero coefficient parity and every torsion translate.
For each such point at least one of its three root differences is a rational
nonsquare. By the full-2 Kummer criterion, no tested point lies in 2E(Q).
Any detected rational half is first used as a basis replacement; each replacement
identity 2H=Q+T is checked and saved, and the finite procedure must terminate
with all parity tests passing. These tests prove independence and finite odd
index once the rank upper bound agrees with the number of points. They also
prove that the certified group maps onto every finite 2-primary quotient of
E(Q). They do not claim full saturation at odd primes, which is not needed.

At the selected common bad primes q, each component group has 2-power order,
and the raw-to-minimal transformation X_raw=u^2 X_min+r has q-unit u and integral r.
The joint image of

    Q -> (delta(Q), components of 2Q at all selected q)

is therefore exhausted by H. The SAME integer coefficient vector and torsion
point are used across every prime. The local correction is evaluated on these
component images afterwards; it is not itself asserted to be a homomorphism.

If M kills all selected component groups, the coefficient modulus
L=lcm(2,M/gcd(M,2)) suffices: L is even and M divides 2L. Adding LG leaves
both delta and the component of the double unchanged. The independent audit
uses actual shifted points (k+L)G+T, direct root differences, and exact division
polynomials, and agrees with every joint record. This is the rigorous reason
the faster audit replaces the initially oversized enumeration.

## 4. Exact local-height target set Omega

Normalize a finite local coefficient as ell_q(P)=d_q(P)+gamma_q(P), where
d_q=max(0,-v_q(X_min(P))) and gamma is the bounded component correction, zero
on the identity component. Let h kill the component group. Exact coprime
division polynomials Psi_h^2 and Phi_h (X(hP)=Phi_h/Psi_h^2) give

    ell_q(P)=-min(v_q(Psi_h^2(X)),v_q(Phi_h(X)))/h^2.

For non-torsion P this is equivalently
(d_q(hP)-2v_q(Psi_h(P)))/h^2. Coprimality handles a zero numerator or denominator
without losing torsion cases; P=O is handled separately. The formula and sign
normalization follow the local division-polynomial identity and component
constancy in Naskrecki-Verzobio, Theorem 1.1, Remarks 2.4 and 2.6 and Lemma 3.3.
[Paper](https://arxiv.org/html/2203.02015v3).

The supplied generic exact Omega program applies this to X_raw=t^2 on all four
models, including each raw-to-local-minimal transformation. A valuation tree
covers all integral t; each split refines all q residue classes. Failed necessary
square tests may discard a cell, while an undecided square test RETAINS it.
For negative v_q(t), exact leading-term dominance proves the terminal infinite
tail; the remaining finitely many annuli are included. The final audit requires
unresolved_nodes=0 and infinity_tail_stable=true at EVERY support prime.
Thus there is no depth-bound assertion of emptiness. The independent polynomial
and boundary probes check all multiplication-polynomial identities and boundary
values. Raw/minimal scale differences are included in the tree.

Store v_ij=ell_A-ell_ij, v_A=0. Their full joint local vectors, then their
Cartesian product across primes, give a finite overapproximation Omega.
Primes outside the certified discriminant/root-difference support contribute
zero differences because the raw X coordinate is common. Unknown square cells
can only enlarge Omega. At the common component primes, equal raw denominators
and integral unit transformations make denominator terms cancel. Intersecting
Omega with the diagonal component/Kummer images gives the global states.

## 5. Rank-one height equality and certified analytic functions

For each fiber the ordered pair B,C in the table has algebraic rank one. If G
is any non-torsion rational point, L its p-adic elliptic logarithm and h_p its
global p-adic height, put alpha=h_p(G)/L(G)^2. L(G) is certified nonzero. Rank one
and quadraticity imply h_p(P)=alpha L(P)^2 on all E(Q), independent of the odd
index of the chosen point. Neither a full integral basis nor nondegeneracy of
a rank-two regulator is required. Other rank-two or rank-three quotients are
used only for their certified finite group images.

At a good ordinary prime p define

    rho= lambda_B(P_B)-lambda_C(P_C)
         -alpha_B L(P_B)^2+alpha_C L(P_C)^2.

The global sum of local heights, with the same ordinary splitting, gives the
necessary identity rho=-sum_q (v_C(q)-v_B(q)) log_p(q). Sign changes of Y do not
alter lambda or L^2. The logarithm branch is log_p(p)=0. The local-height
normalization on a raw model includes -2log_p(u) for its map to the global
minimal model. The standard local/global normalization and sigma description
are as in Bianchi, sections 2.1-2.2 and Proposition 2.5.
[Paper](https://arxiv.org/pdf/1904.04622). We use these height identities, not a
genus-two rational-point theorem whose hypotheses would fail on genus five.

Primary expansions use 64 p-adic digits and series degree 24, retaining degrees
0 through 22. Independent expansions use 100 digits and degree 38, direct
multiplication rational functions and sigma/formal-log composition. They
reconstruct global heights including primes in point denominators and agree
with Sage's minimal-model p-adic height to at least 85 digits, alpha to 55 digits,
and the local rho coefficients to 40 digits. Every chosen prime is checked good
and ordinary on both curves. Every reduction multiplier is prime to p.

Charts are t=b+u at ordinary finite points, u=y_i at branch points, t=u at zero,
and u=1/t at infinity. The branch square roots and nonzero denominators are
verified. Actual finite-field point enumeration includes every sign choice and
all eight infinity points; it independently agrees with the chart-orbit counts.
At non-torsion centers the all-order differential equation has the form

    lambda=lambda(0)+c2 I0^2+2 integral(omega I1)+K I0,
    I0=integral(omega), I1=integral(X omega),
    c2=(4a2-E2)/12.

The arithmetic verifies that c2,K are integral, the leading I0 coefficient is a
unit, the formal center has valuation one, and the differential identity agrees
through the retained terms with precision at least 70. Algebraic square-root
series and formal logarithms give an all-order lower bound

    v_p(coefficient of u^N in rho) >= -4-2 floor(log_p(N+1)).

This conservative bound covers alpha of valuation at least -3 and the two
integrations; at origin/two-torsion charts the formal sigma identities give at
least the same bound. The finite precision of the initial sigma evaluation is
separately bounded using its weighted coefficient precision, including the
nonzero formal center. After multiplication by p^3 and u=pz, every omitted
N>=23 term has valuation at least N-1-2 floor(log_p(N+1))>=20 for every prime
used. audit_half_identities.py proves this inequality through the first complete
power block and proves subsequent block minima increase. Thus the retained
polynomial is a rigorous congruence modulo p^20, not a numerical approximation
used as equality.

At t=0 or infinity, when the EXACT scalar target vector equals the known
boundary target, global height identities make the constant term exactly zero,
and the sign involution makes the linear term zero. Only there is z^2 factored
out. This removes the known center while retaining every other point in its
disk. Since the division is by z^2, not by p^2 z^2, the tail still has valuation
at least 20 on z in Z_p. Other centers or other targets are never discarded.

The terminal solver recursively enumerates every root residue of the resulting
integer polynomial, subdividing as needed. A zero polynomial, precision limit
or depth limit is retained as unresolved. A disk is discarded only when the
enumeration proves it has no root. A second integer-only depth-first solver,
fed by the independent series, agrees on every exclusion flag. Finally a global
state must have its Kummer character and its height condition on the SAME
actual local disk. Keeping the two conditions on different disks would be
invalid; both the primary and target-first independent reconstruction enforce
their intersection before removing a state.

## 6. Decisive finite state counts

The initial count counts a joint Omega target plus Kummer state, not rational
points. Every target rational point supplies at least one state. Extra compatible
states need not lift, which makes the exclusion conservative.

| Fiber | Rank-one equality pair B,C | Initial states | Successive prime:states |
|---|---|---:|---|
| (38,29) | E_UV,E_UW | 4 | 11:1, 13:0 |
| (41,18) | E_UW,E_VW | 8 | 11:1, 13:0 |
| (64,49) | E_UV,E_VW | 144 | 11:0 |
| (64,55) | E_UV,E_A | 24 | 13:6, 19:0 |
| (73,64) | E_UV,E_A | 24 | 11:8, 17:4, 19:2, 37:2, 41:2, 43:0 |
| (74,3) | E_UV,E_VW | 4 | 13:0 |
| (92,13) | E_UW,E_VW | 64 | 11:24, 17:4, 19:0 |
| (100,59) | E_UW,E_VW | 32 | 11:10, 19:0 |

All eight independent final state sets are empty. For (73,64) the decisive
source is solo_grh_alt73_20260910; the earlier E_UV,E_VW experiment under the main
directory is NOT its proof. For (41,18) and (74,3), exact rational points were
recovered through four-cover searches, then independently verified on the raw
curves. Only their existence is used; the finite search bound is not claimed
exhaustive. The (64,49) proof deliberately needs only E_UV and E_VW, so its
unfinished or unused points on other quotients are irrelevant.

The absence of target states excludes all t>0,y_i>0, hence all finite nonzero
rational t, proving the claimed sixteen-point classification and the eight
unconditional fiber closures. See the fresh certificate index and final audit
for exact file hashes, commands, rank data and per-prime terminal outputs.
