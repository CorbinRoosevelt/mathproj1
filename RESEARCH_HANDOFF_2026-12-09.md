# Research handoff — perfect cuboid project

Last updated: 2026-12-09

This file is the durable continuation point for the ongoing research conversation. It records established algebra, literature checks, corrections to earlier exploratory claims, and the next concrete tasks. It is **not** a proof of the perfect-cuboid conjecture.

## 0. Global status and scope

The perfect-cuboid problem remains open. The current repository's `PROOF.txt` documents unconditional exclusions of the two individual fibers `(80,33)` and `(94,93)`; it does not establish exhaustion over all coprime opposite-parity `(m,n)). The repository's `METHOD.json` describes those two fibers. Do not describe these computations as a global proof.

The literature contains substantial recent bounded-fiber work:
- René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328 (2026): genus-three reduction and elliptic-quotient 2-descent; explicitly does not close the global problem.
- René Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks*, arXiv:2605.00573 (2026): master-hit quartics, their elliptic model and a rational function recovering (t^2); verifies a blocker phenomenon on a large finite collection.
- René Peschmann, *A torsion-intersection proof ... on 1,072 explicit master-tuple fibers*, arXiv:2604.28072 (2026): claims unconditional exclusions on 1,072 explicit fibers, with (max(m,n)le100).
- Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers ...*, arXiv:2609.14526 (2026): claims elimination of the remaining fibers in the (max(m,n)le100) range. This is still bounded-fiber work; its p-adic height-tail argument and companion proof require independent audit before relying on it.
- John Ramsden and Ruslan Sharipov, *Two and three descent for elliptic curves associated with perfect cuboids*, arXiv:1303.0765 (2013): earlier descent methods on elliptic curves arising from cuboid equations. This is relevant prior art and its full text should be read before claiming novelty for any elliptic descent on the present family.

Primary references:
- https://arxiv.org/abs/2604.09328
- https://arxiv.org/abs/2605.00573
- https://arxiv.org/abs/2604.28072
- https://arxiv.org/abs/2609.14526
- https://arxiv.org/abs/1303.0765

## 1. Standard master-hit notation

For coprime opposite-parity Euclid parameters (a>b>0) and (m>n>0), write
[
U_1=a^2-b^2,quad V_1=2ab,quad W_1=a^2+b^2,
]
[
U_2=m^2-n^2,quad V_2=2mn,quad W_2=m^2+n^2.
]
The three body edges in the standard master-hit parametrisation are (U_1U_2,V_1U_2,U_1V_2). The two relevant square conditions are
[
M=(V_1U_2)^2+(U_1V_2)^2=Q^2
]
(master condition) and
[
F=(W_1U_2)^2+(U_1V_2)^2=D^2
]
(space-diagonal condition).

The exponent-one paper explicitly warns that its master-hit parametrisation is not, by itself, asserted to parametrise every body cuboid. The separate torsion-intersection paper claims a structural classification of primitive Euler bricks; keep those logical scopes distinct.

## 2. GCD normalization identities (algebraically checked; proof should be written cleanly)

Set
[
g=gcd(U_1,U_2),quad h=gcd(W_1,V_2),quad k=gcd(ab,mn).
]
For the standard primitive opposite-parity Euclid pairs, the working identities are
[
gcd(W_1U_2,U_1V_2)=gh,
qquad
gcd(V_1U_2,U_1V_2)=2gk.
]
Also (g,h,k) are pairwise coprime; (g,h) are odd. These identities passed brute checks over small admissible parameter ranges, but the proof is the intended basis, not the finite checks.

Thus the two primitive Pythagorean pairs (when their corresponding square conditions hold) are
[
left(W_1U_2/(gh),,U_1V_2/(gh)ight)
]
and
[
left(V_1U_2/(2gk),,U_1V_2/(2gk)ight).
]
Use these exact gcds when discussing local parity or primitive triples.

### A necessary 2-adic master-hit restriction

Put (alpha=v_2(ab)), (eta=v_2(mn)). Since (U_1,U_2,g) are odd, the two primitive master legs have 2-adic valuations
[
alpha-min(alpha,eta),qquad
eta-min(alpha,eta).
]
A primitive Pythagorean pair cannot have both legs odd, and its even leg is divisible by (4). Therefore every master hit satisfies
[
oxed{|v_2(ab)-v_2(mn)|ge2.}
]
This is a necessary elementary filter, not a contradiction and not a global obstruction.

## 3. Fixed-(m,n) genus-one quartic and elliptic model

For fixed coprime opposite-parity ((m,n)), put (U=U_2=m^2-n^2), (V=V_2=2mn). The master-hit fiber is
[
H_{m,n}:quad s^2=V^2t^4+(4U^2-2V^2)t^2+V^2.
]
This quartic and the elliptic fibration are already in Peschmann arXiv:2605.00573; do not claim the construction itself as new.

Write (B=4U^2-2V^2). On the nonexceptional locus the birational transformation
[
X=2V(s+V)/t^2,qquad
Y=(X^2-4V^4)t/(2V)
]
gives
[
oxed{E_{m,n}:quad Y^2=(X^2-4V^4)(X+B).}
]
The inverse expression is
[
oxed{t^2=4V^2(X+B)/(X^2-4V^4).}
]
A rational point of (E_{m,n}) is relevant to a master-hit lift only if this expression is a positive rational square (with exceptional points treated separately).

The cubic roots are (2V^2,-2V^2,-B). Its discriminant and (c_4) are
[
Delta=2^{16}U^4V^4(U^2-V^2)^2,
qquad
c_4=16(B^2+12V^4).
]
These formulas were re-derived directly from the displayed Weierstrass model.

## 4. Discriminant factors and odd-prime reduction

Factor
[
U^2-V^2=P_-P_+,
quad P_-=m^2-2mn-n^2,quad P_+=m^2+2mn-n^2.
]
For admissible coprime ((m,n)):
- (gcd(P_-,P_+)=1);
- each is a norm in (mathbb Z[sqrt2]):
  (P_-=N(m-n+nsqrt2)), (P_+=N(m+n+nsqrt2));
- any odd prime dividing either is (1) or (7mod8);
- these primes do not divide (UV).

For an odd prime (pmid P_-P_+), let (e=v_p(P_-P_+)). Then (p
mid UV), (U^2equiv V^2mod p), and (c_4
otequiv0mod p). The displayed integral model is minimal at (p), with multiplicative reduction (I_{2e}). The colliding roots are (-2V^2) and (-B), since their difference is (B-2V^2=4(U^2-V^2)). The tangent cone at the node has coefficient (-4V^2). Hence the reduction is split for (pequiv1mod8) and nonsplit for (pequiv7mod8). The corresponding Tamagawa numbers are (2e) and (2), respectively.

At odd (pmid U), the quartic reduction is (s^2=V^2(t^2-1)^2); at odd (pmid V), it degenerates to (s^2=4U^2t^2) in the affine chart. Treat the projective quartic and its points at infinity carefully if using these observations in a descent.

These are local reduction facts, not yet a Selmer obstruction.

## 5. Full local Kummer image: open task

For the full-rational-2-torsion model
[
E:y^2=(x-e_1)(x-e_2)(x-e_3),
quad (e_1,e_2,e_3)=(2V^2,-2V^2,-B),
]
the usual 2-descent Kummer map away from 2-torsion is represented by
[
P=(x,y)longmapsto (x-e_1,x-e_2,x-e_3)
quad	ext{in }(mathbb Q_p^*/mathbb Q_p^{*2})^3,
]
with product square. At (pmid P_-P_+), the colliding roots are (e_2,e_3); (e_1) remains distinct.

For odd (p), (E(mathbb Q_p)/2E(mathbb Q_p)) has dimension 2 when all three roots are rational. But the image of rational 2-torsion can have dimension only 1 here: (T=(e_1,0)) is divisible by 2 over (mathbb Q), because (e_1-e_2=4V^2) and (e_1-e_3=4U^2) are squares; the other two nonzero 2-torsion points have the same image since their sum is (T). Thus one local Kummer direction is not accounted for by rational 2-torsion.

**Do not replace the full local Kummer image by the rational 2-torsion image.** Determine the missing class explicitly, separately for split and nonsplit multiplicative reduction, and verify its dependence on the Tate parameter/unit squareclass. The split/nonsplit and Tamagawa computations above are only input data.

Important correction to an earlier conversational claim: Peschmann arXiv:2604.09328, Proposition 6.4, concerns a *different elliptic quotient* (E'_A) of the genus-three curve. It says primes dividing its parameter (c(s)) do not enlarge that quotient's 2-Selmer group. It does **not** settle the local Kummer image for the present fixed-fiber curve (E_{m,n}). Although the polynomial factors are related, the elliptic curves are not interchangeable. Therefore the proposed local calculation for (E_{m,n}) remains open pending direct literature review.

## 6. Corrections: discard the false common-gcd identity and its consequences

An earlier exploratory message asserted
[
gcd(U_1U_2,Q)=g,qquad Q^2=(V_1U_2)^2+(U_1V_2)^2.
]
This is false. Counterexample:
[
(a,b,m,n)=(13,2,32,13),
]
giving
[
(U_1,V_1,U_2,V_2)=(165,52,855,832),
quad Q=144300,
]
with
[
gcd(U_1,U_2)=15,qquad gcd(U_1U_2,Q)=75.
]
The master condition is satisfied exactly. The proposed third-Pythagorean-triple descent and any equations deduced from that false gcd identity are withdrawn. Do not reuse them.

The counterexample was checked with exact integer arithmetic:
(Q^2=(52cdot855)^2+(165cdot832)^2=20,822,490,000).

## 7. Literature cautions / novelty checks

- Peschmann's E1 conjecture in arXiv:2605.00573 is the canonical-pair/exponent-one strengthening discussed in the earlier conversation; it is not a new conjecture from this project. The paper itself says its attempted proof reaches simultaneous Gaussian-square identities and then stalls at a height/discriminant estimate.
- The (mathbb Q(sqrt2)) norm factorization of (P_pm) is already pointed to in Peschmann arXiv:2604.09328. Our split/nonsplit reduction refinement should not be advertised as a new use of that field without a stronger theorem.
- The 2013 Ramsden–Sharipov paper already studies 2- and 3-descent on cuboid-associated elliptic curves. Read its full text and compare its families and local conditions before claiming novelty for a descent approach.
- The Ando `perfect-cuboid-chabauty` repository's claimed Selmer calculations should not be relied on without auditing the local Kummer conditions. In particular, a rational 2-torsion-only local image is generally insufficient for a genus-2 Jacobian 2-descent.

## 8. Next work plan (ordered)

1. **Read the full Ramsden–Sharipov 2013 paper** and identify whether its elliptic families include (E_{m,n}) or a birationally equivalent curve. Make a comparison table of models, maps, and descent conditions.
2. **Derive the local Kummer image at (pmid P_-P_+)** for (E_{m,n}). Use the split/nonsplit multiplicative classification and an explicit local parameter/Tate uniformization or direct Hensel analysis. Find a representative of the second local class and state the condition in terms of valuations and unit squareclasses.
3. Do the same at (p=2), where the model is nonminimal and the root differences have large powers of 2. Minimize first and check all exceptional parameter parities.
4. Assemble a genuine 2-Selmer computation for sample ((m,n)), compare against Magma/Sage, and test whether the extra local conditions ever constrain the (t^2)-square lifting condition.
5. If the local conditions are uniformly too flexible, stop pursuing this route and move to a global covering/height argument. In particular, do not assume rank zero for every fiber; positive-rank fibers are expected and need to be handled.
6. Separately audit the repository's two existing unconditional fiber certificates and their replay dependencies before using them as a theorem beyond the stated fibers.

## 9. Current proof-status vocabulary

- **Proved algebraically:** displayed transformations, discriminant identities, norm factorization, reduction type, and the elementary 2-adic master-hit restriction, subject to writing/retaining the elementary gcd proofs.
- **Experimentally checked only:** small-parameter brute checks of gcd identities.
- **Literature result:** Peschmann's bounded-fiber results and the cited descent propositions, within their own exact hypotheses and curves.
- **Open:** explicit full local Kummer image for (E_{m,n}), global Selmer consequence, and global exhaustion of all parameter pairs.
- **Withdrawn:** the claimed identity (gcd(U_1U_2,Q)=g) and all deductions from it.
