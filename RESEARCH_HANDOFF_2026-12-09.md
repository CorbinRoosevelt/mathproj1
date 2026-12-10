> **ARCHIVAL NOTICE (2026-12-09):** This file is a chronological, append-only research record, not the current status authority. It contains superseded priorities, corrected derivations, and historical claims. Start with [research/STATUS.md](research/STATUS.md), then use [research/CLAIM_LEDGER.md](research/CLAIM_LEDGER.md) and [research/DEPENDENCY_MAP.md](research/DEPENDENCY_MAP.md). Do not infer current priority from the latest numbered section alone.

# Research handoff — perfect cuboid project

**Standing conditional assumptions (added 2026-12-09):** the user authorizes assuming both the standard abc conjecture over Q and full Vojta for algebraic points over number fields. These are working hypotheses, not unconditional theorems. Every dependent result must be labelled conditional; Vojta's exceptional set and the exact height setup must be handled. See [CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md](CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md) and [ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md](ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md).

Last updated: 2026-12-09

This is the chronological continuation record for the research. It preserves derivations, literature checks, corrections, and historical next tasks. It is not the current status authority and is not a proof of the perfect-cuboid conjecture.

**Historical priority at the time of protocol v1.2 (superseded):** continue the three-parameter product-only normal form and its corrected \\(h_1,h_0,s_0\\) support analysis. The current priority integrates the master-tuple E1 target with the product-only normal form; see [research/STATUS.md](research/STATUS.md). The old crosswalk and its corrected hypotheses remain recorded below for provenance, but should not be treated as the current research queue.

The public yachi/lean-playground formalization and the rank-two Kummer relation remain useful parallel work, especially for understanding the congruent-number obstruction. See RANK_TWO_KUMMER_RESEARCH_2026-12-09.md for formulas and caveats. Do not let that branch displace the product-only primary target. The fixed-fiber descent remains a supporting computational branch.

Latest literature audit: see [LITERATURE_AUDIT_2026-12-09.md](LITERATURE_AUDIT_2026-12-09.md). In particular, Asiryan's October 2026 paper proves that the three congruent-number-curve points associated with any positive cuboid configuration generate a subgroup of rank at least two; this is a necessary condition, not a nonexistence proof. Yelle's January 2026 paper is explicitly exploratory and does not claim a definitive impossibility result. The new audit is based on the primary arXiv texts.

Editorial caution: the earlier section titled “CRITICAL AUDIT ERRATUM” contains a withdrawn false diagnosis of the Kummer-coordinate ordering. The correction later in this file is authoritative: the original class (-1,-d,d) is correct. Do not use the false erratum as a mathematical claim.

## 0. Global status and scope

The perfect-cuboid problem remains open. The repository's PROOF.txt documents unconditional exclusions of the two individual fibers (80,33) and (94,93); it does not establish exhaustion over all coprime opposite-parity (m,n). METHOD.json describes those two fibers. Do not describe these computations as a global proof.

Recent literature:
- René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328 (2026): genus-three reduction and elliptic-quotient 2-descent; explicitly does not close the global problem.
- René Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks*, arXiv:2605.00573 (2026): master-hit quartics, elliptic model and rational function recovering t^2; verifies a blocker phenomenon on a large finite collection.
- René Peschmann, *A torsion-intersection proof ... on 1,072 explicit master-tuple fibers*, arXiv:2604.28072 (2026): claims unconditional exclusions on 1,072 explicit fibers, with max(m,n) <= 100.
- Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers ...*, arXiv:2609.14526 (2026): claims elimination of the remaining fibers in the max(m,n) <= 100 range. This remains bounded-fiber work; its p-adic height-tail argument and companion proof require independent audit before relying on it.
- John Ramsden and Ruslan Sharipov, *Two and three descent for elliptic curves associated with perfect cuboids*, arXiv:1303.0765 (2013): earlier descent methods on elliptic curves arising from cuboid equations. This is relevant prior art; read the full text before claiming novelty for an elliptic descent on the present family.

Primary references:
- https://arxiv.org/abs/2604.09328
- https://arxiv.org/abs/2605.00573
- https://arxiv.org/abs/2604.28072
- https://arxiv.org/abs/2609.14526
- https://arxiv.org/abs/1303.0765

## 1. Standard master-hit notation

For coprime opposite-parity Euclid parameters a>b>0 and m>n>0, write

    U1 = a^2-b^2,  V1 = 2ab,  W1 = a^2+b^2
    U2 = m^2-n^2,  V2 = 2mn,  W2 = m^2+n^2.

The three body edges in the standard master-hit parametrisation are U1*U2, V1*U2, U1*V2. The two relevant square conditions are

    M = (V1*U2)^2 + (U1*V2)^2 = Q^2       (master condition)
    F = (W1*U2)^2 + (U1*V2)^2 = D^2       (space-diagonal condition).

The exponent-one paper explicitly warns that its master-hit parametrisation is not, by itself, asserted to parametrise every body cuboid. The separate torsion-intersection paper claims a structural classification of primitive Euler bricks; keep those logical scopes distinct.

## 2. GCD normalization identities

Set

    g = gcd(U1,U2),  h = gcd(W1,V2),  k = gcd(ab,mn).

For the standard primitive opposite-parity Euclid pairs, the working identities are

    gcd(W1*U2, U1*V2) = g*h
    gcd(V1*U2, U1*V2) = 2*g*k.

Also g,h,k are pairwise coprime; g,h are odd. These identities passed brute checks over small admissible parameter ranges, but finite checks are not proof. Write and retain the valuation proof.

Thus the two primitive Pythagorean pairs (when their corresponding square conditions hold) are

    (W1*U2/(g*h), U1*V2/(g*h))
    (V1*U2/(2*g*k), U1*V2/(2*g*k)).

Use these exact gcds when discussing local parity or primitive triples.

### Necessary 2-adic master-hit restriction

Put alpha=v2(ab), beta=v2(mn). Since U1,U2,g are odd, the two primitive master legs have 2-adic valuations

    alpha-min(alpha,beta), beta-min(alpha,beta).

A primitive Pythagorean pair cannot have both legs odd, and its even leg is divisible by 4. Therefore every master hit satisfies

    |v2(ab)-v2(mn)| >= 2.

This is a necessary elementary filter, not a contradiction and not a global obstruction.

## 3. Fixed-(m,n) genus-one quartic and elliptic model

For fixed coprime opposite-parity (m,n), put U=U2=m^2-n^2, V=V2=2mn. The master-hit fiber is

    H_(m,n): s^2 = V^2*t^4 + (4*U^2-2*V^2)*t^2 + V^2.

This quartic and elliptic fibration are already in Peschmann arXiv:2605.00573; do not claim the construction itself as new.

Write B=4*U^2-2*V^2. On the nonexceptional locus the birational transformation

    X = 2*V*(s+V)/t^2
    Y = (X^2-4*V^4)*t/(2*V)

gives

    E_(m,n): Y^2 = (X^2-4*V^4)*(X+B).

The inverse expression is

    t^2 = 4*V^2*(X+B)/(X^2-4*V^4).

A rational point of E_(m,n) is relevant to a master-hit lift only if this expression is a positive rational square, with exceptional points treated separately.

The cubic roots are 2*V^2, -2*V^2, -B. Its discriminant and c4 are

    Delta = 2^16 * U^4 * V^4 * (U^2-V^2)^2
    c4    = 16 * (B^2+12*V^4).

These formulas were re-derived directly from the displayed Weierstrass model.

## 4. Discriminant factors and odd-prime reduction

Factor

    U^2-V^2 = P_-*P_+
    P_- = m^2-2*m*n-n^2
    P_+ = m^2+2*m*n-n^2.

For admissible coprime (m,n):
- gcd(P_-,P_+)=1;
- P_- = Norm(m-n+n*sqrt(2)), P_+ = Norm(m+n+n*sqrt(2));
- any odd prime dividing either is 1 or 7 mod 8;
- these primes do not divide U*V.

For an odd prime p dividing P_-*P_+, let e=v_p(P_-*P_+). Then p does not divide U*V, U^2 = V^2 mod p, and c4 is nonzero mod p. The displayed integral model is minimal at p, with multiplicative reduction I_(2e). The colliding roots are -2*V^2 and -B, since their difference is B-2*V^2=4*(U^2-V^2). The tangent cone at the node has coefficient -4*V^2. Hence the reduction is split for p=1 mod 8 and nonsplit for p=7 mod 8. The corresponding Tamagawa numbers are 2e and 2, respectively.

At odd p dividing U, the quartic reduction is s^2=V^2*(t^2-1)^2; at odd p dividing V, it degenerates to s^2=4*U^2*t^2 in the affine chart. Treat the projective quartic and its points at infinity carefully if using these observations in a descent.

These are local reduction facts, not yet a Selmer obstruction.

## 5. Full local Kummer image: open task

For the full-rational-2-torsion model

    E: y^2=(x-e1)*(x-e2)*(x-e3)
    (e1,e2,e3)=(2*V^2,-2*V^2,-B),

the usual 2-descent Kummer map away from 2-torsion is represented by

    P=(x,y) -> (x-e1,x-e2,x-e3)
    in (Q_p^*/Q_p^{*2})^3,

with product square. At p dividing P_-*P_+, the colliding roots are e2,e3; e1 remains distinct.

For odd p, E(Q_p)/2E(Q_p) has dimension 2 when all three roots are rational. But the image of rational 2-torsion can have dimension only 1 here: T=(e1,0) is divisible by 2 over Q, because e1-e2=4*V^2 and e1-e3=4*U^2 are squares; the other two nonzero 2-torsion points have the same image since their sum is T. Thus one local Kummer direction is not accounted for by rational 2-torsion.

**Do not replace the full local Kummer image by the rational 2-torsion image.** Determine the missing class explicitly, separately for split and nonsplit multiplicative reduction, and verify its dependence on the Tate parameter/unit squareclass. The split/nonsplit and Tamagawa computations above are only input data.

Important correction to an earlier conversational claim: Peschmann arXiv:2604.09328, Proposition 6.4, concerns a different elliptic quotient E'_A of the genus-three curve. It says primes dividing its parameter c(s) do not enlarge that quotient's 2-Selmer group. It does **not** settle the local Kummer image for the present fixed-fiber curve E_(m,n). Although the polynomial factors are related, the elliptic curves are not interchangeable. Therefore the proposed local calculation for E_(m,n) remains open pending direct literature review.

## 6. Corrections: discard the false common-gcd identity and its consequences

An earlier exploratory message asserted

    gcd(U1*U2,Q)=g,
    Q^2=(V1*U2)^2+(U1*V2)^2.

This is false. Counterexample:

    (a,b,m,n) = (13,2,32,13)
    (U1,V1,U2,V2) = (165,52,855,832)
    Q = 144300
    gcd(U1,U2) = 15
    gcd(U1*U2,Q) = 75.

The master condition is satisfied exactly. The proposed third-Pythagorean-triple descent and any equations deduced from that false gcd identity are withdrawn. Do not reuse them.

The counterexample was checked with exact integer arithmetic:

    Q^2 = (52*855)^2 + (165*832)^2 = 20,822,490,000.

## 7. Literature cautions / novelty checks

- Peschmann's E1 conjecture in arXiv:2605.00573 is the canonical-pair/exponent-one strengthening discussed in the earlier conversation; it is not a new conjecture from this project. The paper itself says its attempted proof reaches simultaneous Gaussian-square identities and then stalls at a height/discriminant estimate.
- The Q(sqrt(2)) norm factorization of P_-,P_+ is already pointed to in Peschmann arXiv:2604.09328. Our split/nonsplit reduction refinement should not be advertised as a new use of that field without a stronger theorem.
- The 2013 Ramsden-Sharipov paper already studies 2- and 3-descent on cuboid-associated elliptic curves. Read its full text and compare its families and local conditions before claiming novelty for a descent approach.
- The Ando perfect-cuboid-chabauty repository's claimed Selmer calculations should not be relied on without auditing the local Kummer conditions. In particular, a rational 2-torsion-only local image is generally insufficient for a genus-2 Jacobian 2-descent.

## 8. Next work plan (ordered)

1. Read the full Ramsden-Sharipov 2013 paper and identify whether its elliptic families include E_(m,n) or a birationally equivalent curve. Make a comparison table of models, maps, and descent conditions.
2. Derive the local Kummer image at p dividing P_-*P_+ for E_(m,n). Use split/nonsplit multiplicative classification and an explicit local parameter/Tate uniformization or direct Hensel analysis. Find a representative of the second local class and state the condition in terms of valuations and unit squareclasses.
3. Do the same at p=2, where the model is nonminimal and root differences have large powers of 2. Minimize first and check all exceptional parameter parities.
4. Assemble a genuine 2-Selmer computation for sample (m,n), compare against Magma/Sage, and test whether the extra local conditions ever constrain the t^2-square lifting condition.
5. If local conditions are uniformly too flexible, stop pursuing this route and move to a global covering/height argument. Do not assume rank zero for every fiber; positive-rank fibers must be handled.
6. Separately audit the repository's two existing unconditional fiber certificates and their replay dependencies before using them as a theorem beyond the stated fibers.

## 9. Current proof-status vocabulary

- **Proved algebraically:** displayed transformations, discriminant identities, norm factorization, reduction type, and the elementary 2-adic master-hit restriction, subject to writing/retaining the elementary gcd proofs.
- **Experimentally checked only:** small-parameter brute checks of gcd identities.
- **Literature result:** Peschmann's bounded-fiber results and cited descent propositions, within their exact hypotheses and curves.
- **Open:** explicit full local Kummer image for E_(m,n), global Selmer consequence, and global exhaustion of all parameter pairs.
- **Withdrawn:** the claimed identity gcd(U1*U2,Q)=g and all deductions from it.


## 10. 2013 Ramsden–Sharipov prior-art comparison (full paper inspected)

The full 37-page paper arXiv:1303.0765 has now been inspected. It studies two cuboid-associated parameter families of curves

    2*(w^2-1) = P_i * alpha^3,  i=1,2,

where P_i are rational functions of two parameters b,c (paper §1, pp. 1–2). After a change of variables these become

    y^2 = x^3 + 16*R^4*N^2,

a j=0 family (paper §2, p. 3). Its §6 develops a standard 2-isogeny descent for curves with one rational point of order 2, and later sections develop 3-descent for curves with rational 3-torsion. The paper's own conclusion describes rank computation as a first step toward rational-point searches.

This is genuine prior art for descent on cuboid-related elliptic curves, but it is not the same fixed-(m,n) curve E_(m,n) above:
- The Ramsden–Sharipov Weierstrass curves have j=0.
- Our E_(m,n) has
      j = 256*(U^4-U^2*V^2+V^4)^3 /
          (U^4*V^4*(U^2-V^2)^2),
  which is strictly positive for the admissible nonzero U,V with U^2 != V^2. In particular j != 0.
- Their §6 descent is a 2-isogeny descent for a curve with one rational 2-torsion point; our E_(m,n) has full rational 2-torsion.

Thus there is no direct Q-isomorphism between the generic models. This does not rule out a more indirect relation (for example, a relation between the underlying cuboid surfaces or an isogeny after specialization), but it means the 2013 paper does not already compute the full local Kummer image for E_(m,n). It should be cited as historical/methodological prior art, not as a solution of our local problem.

Primary full text: https://arxiv.org/abs/1303.0765 and PDF https://pdfs.assets.alphaxiv.org/1303.0765v1.pdf.


## 11. Explicit local Kummer image at every odd p dividing U^2-V^2

This is a new family-specific calculation in the present work. It is a local statement only; it does not yet imply a global Selmer obstruction.

Let p be an odd prime dividing d=U^2-V^2, put e=v_p(d), and let epsilon be any nonsquare unit class in Q_p^*/Q_p^{*2}. Since p divides P_-P_+, the established facts give p>=7, p does not divide U*V, and p is 1 or 7 mod 8. Write the Kummer map in coordinate order (e1,e2,e3)=(2V^2,-2V^2,-B):

    delta(P) = (x-e1, x-e2, x-e3) mod squares.

The local image has dimension 2 over F_2: E[2] is fully rational, and for p odd local Tate duality gives dim H^1(Q_p,E[2])=4 with the Kummer image a maximal isotropic subspace of dimension 2.

Define

    C = (1, epsilon, epsilon)
    T = delta((-2*V^2,0)) = (-1, -d, d),

where entries are squareclasses. The formula for T follows from
e2-e1=-4*V^2, e2-e3=4*d.

**Claim.** The full local Kummer image is:
- span{T,C} if p=7 mod 8;
- span{T,C} if p=1 mod 8 and e is odd;
- span{C,D} if p=1 mod 8 and e is even, where D=(1,p,p).

Here is a direct construction of C. Put c=4*V^2 mod p, a nonzero square. There exists z in F_p with z nonsquare and z-c nonzero square. Indeed, if chi is the quadratic character, the number of such z is

    N = 1/4 * sum_{z notin {0,c}} (1-chi(z))*(1+chi(z-c))
      = (p-chi(-1))/4 > 0.

Choose an integer lift z0. Take x=e2+z0. Then x-e1=z0-4*V^2 is a square unit by Hensel, x-e2=z0 is a nonsquare unit, and

    (x-e3)/(x-e2) = 1 + 4*d/z0

is a square since it is 1 mod p. Hence the product (x-e1)(x-e2)(x-e3) is a square in Q_p, so this x gives a point P in E(Q_p) with delta(P)=C.

For p=1 mod 8 and e even, construct D by taking x=e2+p. Since -1 is a square modulo p, x-e1=p-4*V^2 is a square unit by Hensel. Also

    (x-e3)/(x-e2) = 1 + 4*d/p

is a square because v_p(4*d/p)=e-1>=1. Thus delta(P)=D=(1,p,p).

Independence:
- If p=7 mod 8, the first coordinate of T is the nonsquare class [-1], while C has first coordinate 1.
- If p=1 mod 8 and e is odd, T has odd valuation in its second and third coordinates, while C has only unit coordinates.
- If p=1 mod 8 and e is even, C and D are independent because their second coordinates represent the independent unit-nonsquare and uniformizer classes epsilon and p.

In each case we have two independent classes in the two-dimensional local Kummer image, so they span it. This gives the complete local condition at every odd prime dividing P_-P_+ for this E_(m,n) model.

Caution: the statement uses the usual full 2-descent Kummer map and local Tate duality. A formal write-up should state the local-duality theorem being invoked and check the coordinate convention for the Kummer map at 2-torsion. The direct point constructions above establish membership of C and D without relying on a computer algebra system.

### Consequence and limitation

The missing local direction is now explicit:
- at p=7 mod 8, and at p=1 mod 8 with e odd, it is represented by C alongside the 2-torsion class T;
- at p=1 mod 8 with e even, C and D span the entire local image.

This is not yet a global obstruction. The next step is to insert these local subspaces into a correct global full-2-Selmer computation, including all bad primes dividing 2*U*V*d and the real place, and test whether the resulting global squareclass restrictions interact with the lifting condition

    t^2 = 4*V^2*(X+B)/(X^2-4*V^4).

Do not infer that local conditions at p|d alone reduce the rank or exclude master-hit points.


## 12. Explicit rational 4-torsion on E_(m,n)

The divisibility of T1=(e1,0) by 2 is not merely an abstract square-difference criterion: an explicit rational half is

    R4 = (2*V^2 + 4*U*V, 8*U*V*(U+V)).

Indeed, set r=2*V and s=2*U. Then e1-e2=r^2 and e1-e3=s^2, and

    R4 = (e1+r*s, r*s*(r+s)).

For a curve y^2=(x-e1)(x-e2)(x-e3), direct use of the tangent slope gives 2*R4=(e1,0)=T1. Thus E_(m,n)(Q) contains a rational point of order 4 (provided the curve is nonsingular, as it is for admissible m,n with U,V nonzero and U^2 != V^2).

Consequently the image of E(Q)[2] in E(Q_p)/2E(Q_p) is generated by at most the class of T2: T1 maps to zero and T3=T1-T2 has the same Kummer class as T2. This justifies the statement that the locally constructed second independent class is genuinely outside the image of rational 2-torsion. The local Kummer-image theorem in §11 itself does not depend on this observation.


## 13. Extension: explicit local Kummer images at odd primes dividing U or V

The same method handles the other odd bad primes of E_(m,n). Since gcd(U,V)=1 and gcd(d,U*V)=1, every odd prime dividing the discriminant lies in exactly one of U, V, d.

### Primes p dividing U

Let epsilon be a nonsquare unit class. Here e1 and e3 collide, because e1-e3=4*U^2, while e2 remains distinct. Define

    C_U = (epsilon,1,epsilon)
    D_U = (p,1,p)
    T   = (-1,-d,d).

If p=1 mod 4, then C_U exists by choosing z nonsquare with z+4*V^2 square modulo p. The number of such z is (p-1)/4. For an integer lift z0, take x=e1+z0. Then x-e1=z0 is nonsquare, x-e2=z0+4*V^2 is square, and (x-e3)/(x-e1)=1+4*U^2/z0 is square. Thus delta(P)=C_U.

For every odd p dividing U, D_U is obtained by taking x=e1+p: x-e1=p, x-e2=p+4*V^2 is a square unit, and (x-e3)/(x-e1)=1+4*U^2/p is square because v_p(4*U^2/p)>=1.

If p=3 mod 4, then d=U^2-V^2 is congruent to -V^2, so T=(-1,-d,d)=(epsilon,1,epsilon) in squareclasses. This is independent of D_U. If p=1 mod 4, C_U and D_U are independent. In either case these two classes span the two-dimensional local Kummer image.

### Primes p dividing V

Now e1 and e2 collide, because e1-e2=4*V^2, while e3 remains distinct. Define

    C_V = (epsilon,epsilon,1)
    D_V = (p,p,1).

If p=1 mod 4, C_V exists by choosing z nonsquare with z+4*U^2 square modulo p; again the number of such z is (p-1)/4. For x=e1+z0, x-e1=z0 is nonsquare, (x-e2)/(x-e1)=1+4*V^2/z0 is square, and x-e3=z0+4*U^2 is square. Thus delta(P)=C_V.

For every odd p dividing V, D_V is obtained from x=e1+p: x-e1=p, (x-e2)/(x-e1)=1+4*V^2/p is square, and x-e3=p+4*U^2 is a square unit.

If p=3 mod 4, then d=U^2-V^2 is congruent to U^2, so T=(-1,-d,d)=(epsilon,epsilon,1). This is independent of D_V. If p=1 mod 4, C_V and D_V are independent. Again these span the full local Kummer image.

### Reduction types at these primes

At p dividing U, the discriminant valuation is 4*v_p(U), the colliding-root difference is 4*U^2, and the reduction is split multiplicative I_(4*v_p(U)); the Tamagawa number is 4*v_p(U).

At p dividing V, the analogous statements hold with v_p(V): split multiplicative I_(4*v_p(V)) and Tamagawa number 4*v_p(V).

Together with §11, this now gives an explicit basis for the full local Kummer image at **every odd prime dividing the discriminant** of E_(m,n). The prime 2 remains to be treated separately. These local bases do not, by themselves, yield a global Selmer bound.


## 14. First 2-adic reduction of the fixed-fiber model (not yet the full local image)

Shift x=e1+z, where e1=2*V^2. The curve becomes

    y^2 = z*(z+4*V^2)*(z+4*U^2).

For admissible (m,n), U is odd and V is even. Therefore

    4*V^2 = 0 mod 8
    4*U^2 = 4 mod 8.

If z is odd, then

    z*(z+4*V^2)*(z+4*U^2) = z^2*(z+4) mod 8.

An odd 2-adic square is 1 mod 8, so every Q_2-point with odd z must satisfy

    z = 5 mod 8.

Conversely, if z is any odd integer congruent to 5 mod 8, the product is 1 mod 8 and hence is a square in Q_2, so this gives a Q_2-point. Its Kummer class is (5,5,1) in the shifted-root coordinate order (z,z+4*V^2,z+4*U^2).

This is only one class and one necessary condition. The full local Kummer image at 2 has dimension 3 and still needs to be computed, with separate treatment of even z and the cases v_2(V)=1 versus v_2(V)>=2. Do not treat this preliminary congruence as a complete 2-adic descent.


## 15. Complete explicit 2-adic Kummer image

This completes the local Kummer calculation at the remaining bad prime 2.

Let q=v_2(V)>=1, U odd, d=U^2-V^2. Translate x=e1+z, so

    E: y^2 = z*(z+4*V^2)*(z+4*U^2).

Use squareclass triples in the coordinate order (z,z+4*V^2,z+4*U^2), with odd 2-adic unit classes represented by residues 1,3,5,7 mod 8. The Kummer class of T2=(-2*V^2,0) is

    T = (-1,d,d).

Since U is odd:
- if q=1, d=U^2-V^2 = 5 mod 8, so T=(7,5,5);
- if q>=2, d=1 mod 8, so T=(7,1,1).

Two further classes come from explicit local points.

First, z=5 gives a Q_2-point, because

    z = 5 mod 8,
    z+4*V^2 = 5 mod 8,
    z+4*U^2 = 1 mod 8.

The product is an odd 2-adic unit congruent to 1 mod 8, hence a square. Its Kummer class is

    C = (5,5,1).

For the third class, distinguish the two possible valuation regimes.

### Case q=1

Take

    z = 4*(20-U^2).

Then

    z = 4*(20-U^2),
    z+4*V^2 = 4*(20-d),
    z+4*U^2 = 80.

The three squareclasses are respectively 3, 7, 5 modulo 8, so

    D = (3,7,5).

To verify that this is a point, the product is

    z*(z+4*V^2)*(z+4*U^2)
      = 64*20*(20-U^2)*(20-d).

The odd unit factor has residue 5*3*7 = 105 = 1 mod 8, while 64*20 has even valuation. Thus the product is a square in Q_2.

### Case q>=2

Take

    z = 4*(16-U^2).

Then

    z = 4*(16-U^2),
    z+4*V^2 = 4*(16-d),
    z+4*U^2 = 64,

so the Kummer class is

    D = (7,7,1).

The product is

    64*16*(16-U^2)*(16-d).
The two odd factors are both 7 mod 8, so their product is 1 mod 8; the remaining factor 64*16 is a square. Hence this is a Q_2-point.

### Completeness

For q=1 the three classes are

    T=(7,5,5), C=(5,5,1), D=(3,7,5).

For q>=2 they are

    T=(7,1,1), C=(5,5,1), D=(7,7,1).

In either case they are independent in the product of the three Q_2 squareclass groups (direct multiplication gives eight distinct combinations).

Since E[2] is constant over Q_2, H^1(Q_2,E[2]) has dimension 6 over F_2: each of the two independent coordinates is a class in Q_2^*/Q_2^{*2}, which has dimension 3. The local Tate pairing induced by the Weil pairing is nondegenerate, and the Kummer image E(Q_2)/2E(Q_2) is its own orthogonal complement. Therefore its dimension is 3. The three explicit independent classes above consequently form the **entire** local Kummer image.

Thus, for every admissible coprime opposite-parity (m,n), the full local Kummer image is now explicitly determined at 2 as well as at every odd prime dividing the discriminant.

Caution: this is only the local part of the global 2-descent. The global Selmer group still requires assembling compatible global squareclasses supported on the finite bad-prime set, and imposing the real local condition. It remains to compute that global group and test the t^2-square lifting condition. This result alone does not exclude any master-hit fiber.

For the standard local-duality background, see Bjorn Poonen, *The Selmer Group, the Shafarevich-Tate Group, and the Weak Mordell-Weil Theorem*, especially the discussion of Tate local duality and Selmer local conditions: https://math.mit.edu/~poonen/f01/weakmw.pdf.


## 16. Erratum and corrected complete 2-adic Kummer basis

**This section supersedes the incorrect 2-adic generator formula in §15.** The Kummer class of T2=(-2*V^2,0) is

    T = (-1,-d,d),  d=U^2-V^2,

not (-1,d,d). The sign in the second coordinate is essential.

Let q=v_2(V)>=1. For the admissible coprime opposite-parity parameters (m,n), one of m,n is even, so V=2mn is divisible by 4 and in fact q>=2; the q=1 case below is included only to describe the slightly larger family with V merely even. The complete local Kummer image at 2 has the following three generators, in shifted coordinate order (z,z+4*V^2,z+4*U^2):

- q=1:
      T = (7,3,5),  C = (5,5,1),  D = (2,6,3).
  The third class comes from z=8. Indeed
      z*(z+4*V^2)*(z+4*U^2)
        = 256*(1+2*(V/2)^2)*(U^2+2),
  and the two odd factors are both 3 mod 8, so their product is 1 mod 8. The three coordinate squareclasses are 2, 6, 3.

- q=2:
      T = (7,7,1),  C = (5,5,1),  D = (1,5,5).
  The third class comes from z=16. Since V=4w with w odd,
      z+4*V^2 = 16*(1+4*w^2),
      z+4*U^2 = 4*(4+U^2).
  Both parenthesized odd units are 5 mod 8, so the product is a square. The coordinate classes are 1, 5, 5.

- q>=3:
      T = (7,7,1),  C = (5,5,1),  D = (2,2,1).
  The third class comes from z=32. Here 4*V^2/32 has valuation at least 3, so (z+4*V^2)/z is a square unit; also z+4*U^2=4*(8+U^2) is a square because U^2+8 is 1 mod 8. Thus the coordinate classes are 2, 2, 1.

In all three cases the displayed generators are independent and generate eight classes. Since E[2] is constant over Q_2, H^1(Q_2,E[2]) has dimension 6; the local Tate pairing makes the Kummer image a maximal isotropic subspace of dimension 3. Hence these three classes give the full local Kummer image.

The common class C=(5,5,1) comes from z=5 in every case. The T formulas above use the standard special-point definition of the Kummer map at T2.

## 17. First global full-2-Selmer prototype

A standard full 2-descent for E_(m,n) has global squareclass triples (b1,b2,b3) with product square. Outside the primes dividing 2*U*V*d, the good-reduction local condition forces even valuations; hence each coordinate is represented by a squareclass supported on -1 and the finite bad-prime set. The local conditions at the bad primes are the explicit bases in §§11, 13, and 16. At the real place, since the cubic has three real roots, the local image has two classes: the identity and the class of T2. In sign coordinates this is (1,1,1) together with (-1,-1,1) when d>0, or (-1,1,-1) when d<0.

The script local_2selmer_experiment.py has two implementations: exhaustive enumeration of the finite global squareclass space, and a separate F_2 linear-algebra computation using annihilators of the local Kummer subspaces. The rank-zero sample checks assert agreement between these two implementations. It uses only the Python standard library. Its current sample output is:

    (m,n)   U    V    d       bad primes                 dim Sel_2
    (3,2)    5    12   -119   2,3,5,7,17                 2
    (4,1)    15   8    161    2,3,5,7,23                 2
    (5,2)    21   20   41     2,3,5,7,41                 3
    (5,4)    9    40   -1519  2,3,5,7,31                 2
    (7,2)    45   28   1241   2,3,5,7,17,73              2
    (7,4)    33   56   -2047  2,3,7,11,23,89             2

These are exploratory computations, not certified Selmer outputs yet. The next verification is to independently reproduce them in Magma or Sage, checking every local basis and the real-place condition. In particular:
- the script assumes the local basis theorems in §§11, 13, and 16;
- the support restriction at good primes must be stated using the standard unramified Kummer condition;
- an independent implementation should compare the actual 2-Selmer group, not merely rank estimates or a rational-point search.

The dimensions are consistent with the unavoidable rational 2-torsion image: T1 is divisible by 2, while T2 and T3 have the same nonzero class in E(Q)/2E(Q). A Selmer dimension of 2 or 3 is not itself a rank determination, since nontrivial Sha[2] may contribute. No nonexistence conclusion follows from this table.

Primary reference for the general Selmer/local-duality framework: Bjorn Poonen, *The Selmer Group, the Shafarevich-Tate Group, and the Weak Mordell-Weil Theorem*, https://math.mit.edu/~poonen/f01/weakmw.pdf.


### Squareclass representatives for independent reimplementation

The script's current global Selmer elements, represented by triples (b1,b2,b3) modulo coordinatewise rational squares, are:

- (m,n)=(3,2), dimension 2:
      (1,1,1), (-15,21,-315), (15,51,765), (-1,119,-119).
- (m,n)=(4,1), dimension 2:
      (1,1,1), (-30,-14,420), (30,46,1380), (-1,-161,161).
- (m,n)=(5,2), dimension 3:
      (1,1,1), (21,1,21), (-5,-5,25), (-105,-5,525),
      (-1,-41,41), (-21,-41,861), (5,205,1025), (105,205,21525).
- (m,n)=(5,4), dimension 2:
      (1,1,1), (10,10,100), (-1,31,-31), (-10,310,-3100).

These are finite squareclass representatives from the prototype, not claimed rational points. An independent Magma/Sage implementation should reproduce the same subspaces (up to changing representatives by squares) before we rely on the dimensions.


## 18. Important correction: the quartic and elliptic curve are birational

An earlier note in §3 incorrectly suggested that a rational point on E_(m,n) needs an extra squareclass test before it yields a rational point on the quartic. This is false: the square formula for t^2 is automatically the square of a rational expression involving Y.

For t!=0 and away from the exceptional points, the inverse map is

    t = 2*V*Y/(X^2-4*V^4)
    s = X*t^2/(2*V)-V.

Indeed, the Weierstrass equation gives

    t^2 = 4*V^2*(X+B)/(X^2-4*V^4)
        = (2*V*Y/(X^2-4*V^4))^2.

Thus the quartic H_(m,n) and E_(m,n) are birational over Q. Every nonexceptional rational point on E gives a rational point (t,s) on the quartic; no additional square test is required. The exceptional points must be checked separately, as usual for a birational map.

In the original Euclid parametrization t=a/b, so the relevant master-hit parameters satisfy t>1. This makes the torsion points particularly easy to handle.

## 19. Rank-zero sample fibers from the Selmer prototype

The Selmer dimensions 2 in the sample table have a strong interpretation that was not recorded correctly in §17.

First, E_(m,n)(Q) contains a subgroup Z/4 x Z/2. The point

    R = (2*V^2+4*U*V, 8*U*V*(U+V))

has order 4, with 2R=T1=(2*V^2,0), and T2=(-2*V^2,0) is an independent point of order 2. Therefore

    |E_(m,n)(Q)/2E_(m,n)(Q)| >= 4*2^rank(E_(m,n)(Q)).

If the full 2-Selmer group has dimension 2 (order 4), then the injection
E(Q)/2E(Q) -> Sel_2(E/Q) forces rank(E/Q)=0 and equality of these two groups.

For the following three sample fibers, the prototype gives dimension 2 and the four global Selmer classes are exactly the classes generated by T2 and R:

- (m,n)=(3,2): Selmer classes
      (1,1,1), (-1,119,-119), (15,51,765), (-15,21,-315).
  Here (U,V,d)=(5,12,-119).
- (m,n)=(4,1): Selmer classes
      (1,1,1), (-1,-161,161), (30,46,1380), (-30,-14,420).
  Here (U,V,d)=(15,8,161).
- (m,n)=(5,4): Selmer classes
      (1,1,1), (-1,31,-31), (10,10,1), (-10,310,-3100).
  Here (U,V,d)=(9,40,-1519).

The class of R under the Kummer map is

    delta(R) = (U*V, V*(U+V), U*(U+V))

modulo coordinatewise squares. The T2 class is (-1,-d,d). The listed four classes are precisely 1, delta(T2), delta(R), and their product.

To conclude that these fibers have no admissible t>1, we also need to show the rational torsion is exactly the visible subgroup of order 8. This follows from reduction at 11 and 13:

    (m,n)       #E(F_11)   #E(F_13)   gcd
    (3,2)           8          8       8
    (4,1)           8         16       8
    (5,4)           8         16       8

Both primes are of good reduction in each case. The prime-to-p torsion injectivity theorem, applied at both distinct good primes, bounds the full rational torsion order by the gcd; since the subgroup Z/4 x Z/2 already has order 8, the torsion group is exactly that subgroup.

The eight torsion points are O, T1, T2, T3, R, -R, T2+R, T2-R. Under the birational correspondence:
- O and T3 are the two points above t=0;
- T1 and T2 are the two points at t=infinity;
- R and T2+R map to t=1;
- -R and T2-R map to t=-1.

For verification, T2+R has coordinates

    (2*V*(V-2*U), 8*U*V*(U-V))

and its inverse-map parameter is t=1; changing the sign of Y gives t=-1. The points R and -R likewise give t=1 and t=-1. None of these values satisfies t>1.

**Conditional proof-status statement:** if the local Kummer bases and the resulting Selmer enumeration in local_2selmer_experiment.py are independently verified, the three fibers (3,2), (4,1), and (5,4) are unconditionally excluded from master hits by a rank-zero 2-descent plus the torsion calculation above. Until an independent Magma/Sage reproduction is recorded, treat this as a strong computationally supported result, not yet a certified theorem.

The earlier sentence in §17 saying the dimension-2 cases merely leave rank at most 1 was wrong: it overlooked the rational point of order 4. Also, the earlier “extra square test” in §3 is withdrawn as explained in §18.


## 20. The published tau-square filter is automatic on the Cassels model

The corrected birational map also explains a subtle point in Peschmann's Section 3.1. The paper defines the same Cassels model

    E: Y^2 = (X+B)(X-2*gamma^2)(X+2*gamma^2)
         = (X+B)(X^2-4*gamma^4)

and the rational function

    tau(X) = 4*gamma^2*(X+B)/(X^2-4*gamma^4).

With the correct Y-coordinate

    Y = (X^2-4*gamma^4)*t/(2*gamma),

the inverse is

    t = 2*gamma*Y/(X^2-4*gamma^4),

and therefore, on every rational point P=(X,Y) away from the two poles,

    tau(P) = (2*gamma*Y/(X^2-4*gamma^4))^2.

Thus tau(P) is automatically a rational square. It is positive whenever it is nonzero; tau(P)=0 occurs at the third 2-torsion point X=-B, which corresponds to t=0 and is not an admissible Euclid parameter. Consequently the paper's positive-square lifting filter is redundant for the displayed Cassels Weierstrass model once the correct Y-coordinate is used. The only exceptional points are the two poles X=±2*gamma^2 and the zero point X=-B, all corresponding to boundary values t=0 or t=infinity.

This does not invalidate the master-hit construction: it simplifies it. It means every nonexceptional rational point of this E gives a rational quartic point, and the remaining Master-Hit conditions are the arithmetic conditions |t|>1, reduced numerator/denominator coprime (automatic in lowest terms), and opposite parity. The sign t -> -t does not matter for the Master-Hit.

The arXiv paper states the Cassels curve, X-map and tau function, and formulates the positive-square test in Lemma 3.1: https://arxiv.org/abs/2605.00573 (see §3.1). A separate Lean formalization repository records the corrected Y-coordinate and an explicit counterexample to the paper-printed auxiliary Y-expression: https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2605.00573. We independently obtain the same corrected Y-coordinate from the inverse formula above.

This observation is why the rank-zero argument in §19 applies directly to the quartic: there is no hidden squareclass obstruction left between E(Q) and H_(m,n)(Q), away from the listed boundary points.


### Comparison with the two repository's existing hard fibers

The linear-algebra implementation also gives preliminary dimensions for the two fibers already treated in PROOF.txt:

- (80,33): dim Sel_2 = 3, hence rank upper bound 1 using the visible Z/4 x Z/2 subgroup.
- (94,93): dim Sel_2 = 4, hence rank upper bound 2.

These are only outputs of the current prototype and have not been independently checked in Magma/Sage. In any event, these bounds are not enough to replace the repository's existing higher 2-power isogeny descents for those fibers. This is consistent with the distinction between our new local full-2-descent setup and the stronger certificates already recorded there.


# CRITICAL AUDIT ERRATUM — 2026-12-09 (supersedes §§15–20 and prior Selmer claims)

The preceding exploratory 2-descent work contains a coordinate-order error and must not be used as a proof or as a source of numerical Selmer dimensions.

For the ordered roots

    e1 =  2*V^2,
    e2 = -2*V^2,
    e3 = -B,       B=4*U^2-2*V^2,

the standard full-2-torsion Kummer map at the point T2=(e2,0) is

    delta(T2) = ((e2-e1)*(e2-e3), e2-e1, e2-e3)
              = (-d, -1, d),

where d=U^2-V^2. It is NOT (-1,-d,d), which appeared throughout the earlier notes and in the initial Python prototype. The latter incorrectly swaps the first two coordinates.

After translating X=e1+z, the three Kummer coordinates are ordered as

    (z, z+4*V^2, z+4*U^2),

so this ordering is exactly (e1,e2,e3), and the corrected torsion class remains (-d,-1,d).

The script local_2selmer_experiment.py has therefore been quarantined: the Selmer functions now raise RuntimeError rather than emit misleading dimensions. Its prior output table, squareclass lists, and the purported rank-zero exclusions for (3,2), (4,1), and (5,4) are withdrawn. The finite-field point counts themselves are independent arithmetic counts, but they do not rescue the rank-zero claims without a valid Selmer calculation.

The explicit 2-adic and odd-prime local bases in §§11, 13, 15, and 16 were derived using the incorrect torsion coordinate order in some cases and have not been independently rederived. They are also quarantined pending a fresh derivation from the standard Kummer map. In particular, do not use the previous assertion that the listed three classes are the full 2-adic image.

The structural formulas that do not depend on this Kummer-coordinate error remain useful as separate algebraic statements, subject to their own proof checks:
- the elliptic model E: Y^2=(X+B)(X^2-4V^4);
- the birational inverse t=2*V*Y/(X^2-4*V^4), away from exceptional points;
- the rational 2-torsion points at the three roots;
- the order-four point R=(2*V^2+4*U*V, 8*U*V*(U+V)), whose double is (2*V^2,0), subject to direct group-law verification in each model.

The standard Kummer formula and finite bad-prime support are given in Poonen, *The Selmer Group, the Shafarevich-Tate Group, and the Weak Mordell-Weil Theorem*, §10:
https://math.mit.edu/~poonen/f01/weakmw.pdf
In particular, §10 states that for y^2=(x-e1)(x-e2)(x-e3), a non-2-torsion point maps to (x-e1,x-e2,x-e3), and at a torsion point the missing coordinate is determined by the product-one condition and the two nonzero differences. This is the source to follow in rebuilding the local computations.

Next work must start from scratch at the Kummer-map layer:
1. Freeze the root order (e1,e2,e3) in code and in every derivation.
2. Derive the special-point classes for all three rational 2-torsion points from the formula above.
3. Re-derive each odd-prime local image, with explicit points and a dimension/completeness argument.
4. Re-derive Q_2 images, including all valuation regimes that actually occur (for admissible m,n, v2(V)>=2).
5. Only then rebuild the global Selmer matrix and independently compare it with Magma/Sage.

No statement in the earlier Selmer sections that depended on the old bases should be promoted to PROOF.txt.


# CORRECTION TO THE AUDIT ERRATUM ABOVE — 2026-12-09

The preceding “CRITICAL AUDIT ERRATUM” incorrectly diagnosed a coordinate-order error. That diagnosis was itself wrong and is withdrawn.

For the standard ordered Kummer triple

    delta(P) = (x-e1, x-e2, x-e3)

away from 2-torsion, the special-point rule at T_i=(e_i,0) is:
- coordinate i is (e_i-e_j)(e_i-e_k);
- coordinate j is e_i-e_j;
- coordinate k is e_i-e_k.

For T2=(e2,0), with roots e1=2V^2, e2=-2V^2, e3=-B, we have

    e2-e1 = -4V^2  ~ -1,
    e2-e3 =  4(U^2-V^2) ~ d,
    (e2-e1)(e2-e3) ~ -d.

Thus in coordinate order (e1,e2,e3),

    delta(T2) = (-1,-d,d).

The first coordinate is the difference e2-e1; the second coordinate (the i=2 coordinate) is the product. This is exactly the convention used by the original script. Similarly delta(T3)=(-1,-d,d), consistent with T2+T3=T1 and T1=2R.

Therefore the claimed coordinate swap in the preceding erratum did not occur. The script has been restored to its original torsion triple and is no longer disabled. The prior Selmer dimensions are not withdrawn on account of that alleged coordinate error.

However, the original caution still stands for a different reason: the local bases and the global computation have not yet been independently verified against Magma/Sage, and a separate line-by-line audit of every local generator and the real condition is still required. Treat all sample dimensions and rank-zero fiber claims as provisional until that work is completed. The preceding false erratum should be disregarded in full except for its sensible recommendation to audit the local calculations from the standard Kummer map.


## 21. Post-audit sanity checks and current status

After correcting the false coordinate-order audit in the preceding section, I reimplemented the finite squareclass intersection in a fresh Python notebook and checked it against the handoff's exhaustive enumeration and F_2-linear formulation. For these eight fibers, the dimensions agree:

    (m,n)       dim Sel_2 (prototype)
    (3,2)             2
    (4,1)             2
    (5,2)             3
    (5,4)             2
    (7,2)             2
    (7,4)             2
    (80,33)           3
    (94,93)           4

I also rechecked the explicit local generators in the following finite sample:
- At 2, the three listed classes are independent (span size 8) for q=2,3,4,5 and have coordinatewise product square.
- At odd primes, the listed bases span dimension 2 and have coordinatewise product square in sample cases p|U, p|V, and p|d.
- The torsion class at T2 was checked directly from the special-point Kummer formula and is indeed (-1,-d,d) in the fixed coordinate order (e1,e2,e3).

These checks catch elementary coding and coordinate mistakes, but they do **not** independently prove the local-basis classification for all primes or replace a CAS implementation of the global Selmer group. The local basis derivations in §§11, 13, and 16 are supported by explicit Hensel-point constructions and local-dimension arguments; a formal proof should still audit the finite-field character counts and all valuation cases carefully.

A regression test file has been added:

    python -m unittest test_local_2selmer_experiment.py

It checks:
- special-point Kummer coordinates from root differences;
- independence and norm-one condition for the 2-adic generators;
- dimensions and norm-one condition for representative odd-prime local bases;
- agreement of brute-force and F_2-linear Selmer calculations on six small fibers and the two historical hard fibers;
- the stated finite-field point counts at 11 and 13 for the three rank-zero candidates.

The regression suite is not an independent implementation of the local mathematics: it tests internal consistency of the current prototype. The key remaining verification is an independent Magma/Sage computation of Sel_2 for (3,2), then (4,1) and (5,4), with exact local images or explicit covering curves. Until that is done, the three rank-zero exclusions remain conditional computational candidates and should not be promoted to PROOF.txt.

The earlier quarantine was itself based on an incorrect reading of the special-point Kummer formula. The correct formula and restoration are documented in the correction immediately above. The prototype is active again, but its output status remains provisional.


## 24. Full rank-two Kummer parity audit (2026-12-09)

The seven-pattern argument in `RANK_TWO_KUMMER_RESEARCH_2026-12-09.md` has now been expanded and checked against the exact Kummer formulas in the external Lean project `yachi/lean-playground`. See [RANK_TWO_PARITY_AUDIT_2026-12-09.md](RANK_TWO_PARITY_AUDIT_2026-12-09.md).

The first-coordinate torsion table (1,-1,N,-N) is correct: at (S=(0,0)), the first special Kummer coordinate is ((0-N)(0+N)=-N^2), hence class (-1). (An in-session attempted correction of this sign was itself incorrect and has been withdrawn.)

For rank exactly two, the kernel of (mathbb Z^3	olangle Q_1,Q_2,Q_3angle/mathrm{tors}) is saturated of rank one, so it has a primitive generator and gives one of seven nonzero parity patterns. The sign filter leaves:
- one odd coefficient: torsion sum (S) or (U);
- two odd coefficients: (O) or (T);
- all three odd: (S), using (-x_1x_2x_3) square and squarefree (N>1).

The audit writes the full square conditions in both (x_i) and (t_i=-x_i/N) coordinates. In particular, the all-odd relation requires (prod(1+t_i)) and (prod(1-t_i)) both square; their product is already square from the configuration equations, so this is one remaining squareclass condition. No parity pattern has yet been excluded.

A further literature/formalization audit of `yachi/lean-playground` shows the external project contains more relevant results than the quarter-point note alone: `KummerAddition.lean` proves a sharp rank-one dichotomy, `TwistClass.lean` proves the twist-class identity, and `GaussianQuartic.lean` / `BeauvilleCharacters.lean` give further squareclass restrictions. These are rank-one/global cuboid constraints, not a rank-two or rank-three exclusion. Source text has been inspected; we have not independently cloned or built the project.

**Updated priority:** test the (S)-single, (O/T)-pair, and all-odd square systems against derived-triangle and Gaussian-character identities. Rank three remains separate and is not addressed by this relation method.


## 25. External 91-fiber descent and fifth elliptic quotient (2026-12-09)

A source audit of `yachi/lean-playground` found 91 unconditional master-tuple fiber exclusions in its `FiberList.lean`. The generic method uses all three pair curves for (U=m^2-n^2,V=2mn,W=m^2+n^2); a perfect cuboid on a fiber gives a solution for all three pairs, so one certified pair descent suffices. The finite descent certificates are replayed in Lean. The PARI/GP rank computations guide which pair to try but, according to `FiberDescent.lean`, are not hypotheses of those finite certificate proofs.

This covers all three small rank-zero candidates from our `local_2selmer_experiment.py`: ((3,2),(4,1),(5,4)). Do not describe their exclusion as a new result of our Selmer prototype. The external list does not include our earlier ((80,33)) and ((94,93)) fibers.

The same external project has a fifth elliptic quotient
[
E'':Y^2=(X+V^2W^2)(X+U^2W^2)(X+U^2V^2).
]
A cuboid gives a positive-(X) point in (2E''(mathbb Q)) with all four relevant square coordinates. The curve has visible torsion (mathbb Z/2	imesmathbb Z/8), and the project proves no positive-(X) torsion point is twice a rational point: the only positive torsion abscissas are (pm P_8), and (X(P_8)+U^2V^2=(2m(m+n))^2mn(m^2-n^2)), with the last factor nonsquare by Fermat's right-triangle theorem. Hence rank zero of (E'') conditionally excludes any fiber. The same curve and its 2-isogenous pair curve are used in additional unconditional certificate exclusions.

See [EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md](EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md) for source links and scope distinctions. We inspected the external source but have not cloned or built it independently.

**Revised practical priority:** for any new fiber, investigate all three pair curves and (E'') in parallel. Do not duplicate the 91 listed fibers. The global obstacle remains unchanged: no known uniform theorem covers every admissible ((m,n)).


## 26. Clarification of external descent hypotheses

The external `FiberList.lean` README contains the sentence that the descent can only work on a pair whose curve has rank zero and (Sha[2]=0). However, the actual generic theorem `Descent.not_isSol` assumes only the elementary pair data and a finite `Covered` certificate; it has no rank or (Sha) hypothesis. `FiberDescent.lean` likewise says PARI/GP ranks only motivate the search and are not proof dependencies. Therefore the 91 Lean fiber theorems are unconditional as stated, with kernel-replayed finite certificates. Rank/Sha calculations are selection heuristics, not theorem hypotheses. The external README wording is imprecise/inconsistent; see §5 of `EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md`.


## 27. Broad GitHub project sweep (2026-12-09)

See [GITHUB_LANDSCAPE_AUDIT_2026-12-09.md](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md) for a detailed source audit of `yachi/lean-playground`, `Kantharr/PerfectCuboidResearch`, `weiqi-kids/perfect-cuboid-problem`, Michael Stoll's Lean elliptic-curve library, and several computational/formal projects.

The most important new direction is Kantharr/PerfectCuboidResearch's three-parameter reduction. In its formalized normal form, a hypothetical cuboid yields odd (x>y>z>0), (m=xyz), (S=x^2+y^2-z^2), (Q=x^2z^2+y^2z^2-x^2y^2), and
[
R=(x^2+y^2)(x^2-z^2)(y^2-z^2)=\kappa^2,quad
0<\kappa<m,quad A^2(m-\kappa)=mS,quad Q>0.
]
The subfamily (y^2=xz) is eliminated by an elementary infinite descent in its Lean source. The remaining product-only branch (y^2\ne xz) is searched via squarefree kernel decomposition and elliptic fibers, but remains open. The associated paper is described as not yet submitted and is not present in the repository; audit the formal source and converse theorem independently before relying on every paper-level claim.

The yachi project contributes 91 finite fiber certificates, rank-one/Kummer and quarter-triangle formalizations, prime-power and prime-support restrictions, and the fifth elliptic quotient (E''). Our three small Selmer candidates are already among the 91. Michael Stoll's separate Lean library provides a potentially useful sorry-free formal foundation for general Mordell–Weil/2-descent/local Selmer theory.

The weiqi-kids archive independently confirms two strategic warnings: its Pick 9 report finds rank-three fibers, so no uniform rank-(le2) assumption is tenable; its consolidated status retracts a false Pila–Zannier finiteness inference. Its 4-descent and height-bound notes also clearly label unresolved/conditional steps.

**Revised priority:** reconstruct and audit the three-parameter product-only reduction and its exact converse, then seek uniform restrictions on the squarefree kernel triple ((\alpha,\beta,\gamma)) and the bad-prime conditions. Keep formalized fiber descents and the global Kummer route as supporting lines. No complete proof has been found.


## 28. Further GitHub finds: base census and Peschmann's code archive (2026-12-09)

The continuing sweep found [drew2apps/perfect-cuboid-census](https://github.com/drew2apps/perfect-cuboid-census), started in November 2026. It fixes each primitive Pythagorean base ((a,b,d)) and uses four elliptic curves (three pair curves plus a quartic/Jacobian) to exclude a base whenever one curve has rank zero and no torsion point with nonzero square abscissa. This is a valid fixed-base criterion. The project reports 1,629 of the 2,040 bases with (m\le100) closed by this criterion. Its additional Gaussian-norm two-step descent reports 274 more, but the README explicitly says the two programs have not been reviewed; treat those 274 as experimental until audited. The rank-one Mordell–Weil sieve on 369 bases only checks (|k|\le10^6), with no proven upper bound, and is explicitly not a closure.

The census compares its data with Peschmann's 1,072-fiber list and reports 1,917 of 2,040 bases closed by one or the other, with 123 open in both. This is a finite comparison, not a global theorem.

Also inspected [renpe/euler-brick-obstructions](https://github.com/renpe/euler-brick-obstructions), the public script archive for Peschmann's three papers. Paper 3's README describes 117 rank-zero/torsion-4 fibers at (M_{\max}=50), with additional inconclusive rank/torsion groups requiring further work. Its Sage/PARI scripts and CSV are useful for reproducibility and coverage comparisons; we have not rerun them.

See §6–7 of [GITHUB_LANDSCAPE_AUDIT_2026-12-09.md](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md). The base-census route is a useful complementary fixed-base filter; the Gaussian two-step experiment is a potentially interesting new method but must be independently audited before use.


## §29. Broad search expansion (2026-12-09)

Expanded beyond repositories titled “perfect cuboid” to include Euler bricks, Pythagorean boxes, Sharipov's three cuboid polynomials, Chabauty, Selmer groups, Gaussian norms, prime-power congruences, and large research archives. The detailed inventory is in [GITHUB_LANDSCAPE_AUDIT_2026-12-09.md](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md), §§9–14.

The most important new formal candidate is Rfishmio/perfect-cuboid-p2q-p3q, whose Lean source claims to exclude space diagonals p^2 q and p^3 q. Its own build/replay logs report success and no project-specific axioms; we have not independently replayed it. Compare the seven/ten finite candidate classifications against AMRAL's p^2q/p^3q orbit tables before adopting it.

A new modular local path is GrubGrubgit/cuboid-search: the general p^3 [0,0,1] valuation theorem says that when exactly one edge has p-adic valuation one and the other two are units, the total square condition is automatic unless the sum of the two unit-edge squares is divisible by p^2; in that exceptional case a simple ratio r+1 squareclass condition decides whether the lift is stuck. This may combine with global prime support and the Kantharr kernel factorisation.

Other valuable but incomplete paths: EgbertRijke/ai-cuboids (genus-3 two-cover descent and exponent-one blocker conjecture), nkc-daiki/perfect-cuboid-chabauty (genus-2 Prym/Chabauty, fixed fibres through 500, uniform rank gap), and heya1234/perfect-cuboid-study (literature archive; do not trust its single-coordinate Kummer-to-rank argument without full 2-descent).

The third Sharipov polynomial remains a direct global bridge. yachi/lean-playground's rational-root descent forces any nonzero root to be ± a square, but does not exclude the positive-square root that corresponds to a cuboid. The mod-77 irreducibility family and the 54/76 factor-pattern sieve are complementary partial restrictions only.

## §30. New archive and formalisation leads

- AnanasClassic/cuboid-2: complete Lean proof of Sharipov's second cuboid conjecture; overlaps Asiryan 2610.25319 and does not settle PCP.
- fizawa460-bit/perfect-cuboid-game: huge staged archive; StageA2 closes a published Hilbert-cube subfamily, Stage34/35 contain Peschmann fibre work, Stage38 contains Cassels–Tate material. Every closure is explicitly family/fibre-scoped.
- AMRAL archive: preserve GSC-02 p^2q and GSC-03 p^3q candidate classifications and their earlier open-orbit ledgers.
- paulklemstine/Lean: Berggren-tree/Saunderson family obstruction, not a universal Euler-brick parametrisation.
- profzivkovic/EulerBrickResearch and Sunrise689/math-cluster-verification: finite enumeration datasets useful for testing conjectured prime-support rules.
- lefttosolve2/open-math-agents and calr3/tinycryptids: formal implications/search-machine equivalences, not nonexistence proofs.
- JAgbanwa/Perfect-Cuboid-Lean-Proof: conditional theorem's extra valuation hypothesis appears impossible for a sum of two nonzero squares at a prime 3 mod 4; quarantine as vacuous pending a parameter audit.

## §31. Literature and archive status

The aiXiv perfect-cuboid index (https://aixiv.online/problems/perfect-cuboid-problem) continues to mark the global problem unresolved. Newly indexed partials include:
- 2612.00398 prime–cofactor bound on edge factors (written, AI-reviewed, no Lean, no human peer review);
- 2612.00435 mod-77 family for the third cuboid polynomial;
- 2611.01009 excluding 54 of 76 factorisation degree patterns;
- 2610.25319 Asiryan's rank-one Chabauty proof of the second cuboid conjecture.
The original Paulsen–West proof's torsion-translation step is invalid, but Asiryan arXiv:2610.10643 repairs the argument and proves the rank≥2 obstruction by a different division-polynomial / primitive-divisor route. Retain the rank≥2 conclusion as a necessary condition; do not reuse the original proof.

## §32. Immediate next tasks

1. Independently compile and audit Rfishmio's p^2q/p^3q Lean theorem; compare its candidate classes to AMRAL.
2. Derive an integer-level corollary from GrubGrub's p^3 ratio lemma and test its interaction with Kantharr's squarefree kernels.
3. Audit the genus-3 distinguished cover in EgbertRijke's archive for uniformity and exceptional loci.
4. Audit the nkc local 2-Selmer computation; find a true uniform rank argument rather than extrapolating from finite specialisations.
5. Work on the positive-square root gap in Sharipov's third polynomial, not the already-handled negative-square/type-A branch.


## §33. AMRAL PC–NTC archive and Sharipov third-polynomial target

A second AMRAL line, PC–NTC, contains 64 rounds R01–R63 dated 2026-11-23 through 2026-12-06. The archive explicitly says it has not rerun them, most code is not public, and the status labels are inferred rather than reviewed. Preserve the title-level method index (Gaussian p^2q/p^3q, five elliptic quotients, 2-isogeny/Cassels pairings, quadratic-field descent, Chabauty, quotient projections, height rigidity, torsion translation, higher 2-adic descent) as leads only. See audit §15.

Asiryan arXiv:2611.10012 gives a uniform normal form for the third degree-12 cuboid polynomial and excludes 54/76 nontrivial complete factorisation patterns, leaving 22 necessary patterns. This is now the most concrete finite target on the Sharipov third-conjecture route. See audit §16 and https://arxiv.org/abs/2611.10012.

Correction to the earlier rank-condition note: Paulsen–West's original torsion-translation step has a gap, but Asiryan arXiv:2610.10643 proves the rank≥2 obstruction by a different argument using division polynomials and Ingram's primitive-divisor theorem. This remains a useful global necessary condition, not a nonexistence theorem. See audit §17 and https://arxiv.org/abs/2610.10643.

## §34. Immediate third-polynomial work

Map the 22 retained degree patterns from arXiv:2611.10012 against yachi's residue classes and the mod-77 family. For each retained pattern, identify which even factor or reflected pair would have to exist, then derive a genus-one/genus-two quotient or local obstruction. Do not spend more time on the 54 already-excluded patterns unless checking a dependency.


## §35. PCP-specific target inside the third-conjecture factor patterns

The third polynomial route can be narrowed further. A hypothetical perfect cuboid gives a positive rational root r of the third sextic. The yachi descent forces r to be a rational square, not a nonsquare. Hence the degree-12 polynomial has a reflected pair of rational linear factors (X-m)(X+m). This does not force the remaining degree-10 quotient to be irreducible: the PCP-relevant subset of Asiryan's 22 retained patterns consists of all retained patterns containing a paired degree-1 factor. The simplest case is 10+1+1, when the quotient is irreducible. In that case the normal-form sign equation forces the degree-10 even factor's constant term to be a **negative** rational square (H has degree 1), not a positive square.

Prioritize 10+1+1, then the other retained patterns with a paired linear factor. Derive exact coefficient and signed-constant conditions and test them against the rational-root map, modular residue sieve, p^2q/p^3q restrictions, and the prime–cofactor edge bound. The negative-square/type-A branch is not the PCP-relevant branch.


## §36. Correction: rational root means a linear-pair subfamily, not necessarily only 10+1+1

The positive rational root forces a reflected linear pair, but the remaining degree-10 quotient may factor. Thus the PCP-relevant target is every retained degree pattern containing a paired degree-1 factor. The 10+1+1 pattern is only the simplest case. In that case H has degree one and the even degree-10 factor has negative square constant term by the sign equation. Do not use a positive-square constant for this case.


## §37. Explicit 12-pattern PCP-relevant subset

The 22 retained patterns from Asiryan's normal form reduce to 12 that contain a paired linear factor and hence can encode a rational root:
10+1+1;
8+2+1+1, 8+1^4;
6+4+1+1, 6+2+2+1+1, 6+2+1^4, 6+1^6;
4+4+2+1+1, 4+4+1^4, 4+2^2+1^4, 4+3^2+1^2, 4+1^8.
The other ten retained patterns have no linear factor and cannot encode a rational root. Use the sign equation product(epsilon_j)=(-1)^m pattern-by-pattern; 10+1+1 has m=1 and a negative-square constant for its sole degree-10 even factor.


## §38. Rfishmio p^2q/p^3q result: stronger verification status

A source-level audit confirms the theorem is stated for all integral cuboids (the proof internally reduces to the standard primitive core). The Lean build log reports 2020 successful jobs, the fresh theorem replay exits 0, and the axiom audit lists only propext, Classical.choice, and Quot.sound for both forbidden-diagonal theorems. The cuboid structure includes all three face-diagonal equations and the body-diagonal equation, so its statement matches the standard PCP definition.

This is a genuine formal partial exclusion if the public source and logs correspond. We have not independently rerun the pinned toolchain. Priority is now to understand/generalise its Gaussian even-leg classification and compare it against AMRAL's p^2q/p^3q orbit work, rather than treating the result as mere computational evidence.


## §39. Cipollini 968-fiber package and finite-base cross-check

Cipollini arXiv:2609.14526 claims to eliminate all 968 fibers complementary to Peschmann's 1,072, giving all 2,040 admissible fibers with m≤100. The paper counts 585 rank-zero/concordant/infinity-class closures, 263 further covering/trace/Chabauty/Gaussian/CRT closures, and 120 final higher-descent/height-sieve cases.

The companion repository is mrricky22/968-fibers and contains a 90,276,716-byte ZIP. The paper defers its all-order p-adic height-series tail estimate to proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md. A Pith AI review flags this as a potentially load-bearing gap affecting 52 fibers, but the review did not independently verify its objection. Treat it as the first file to audit, not as a proven error. We have not extracted the ZIP.

Compare the 2,040 parameter pairs with Drew Carlson's 2,040-base census for m≤100. The counts appear to match the same finite set; verify exact conventions and raw lists before claiming identity. See audit §22.


## §40. Fresh internet research update (2026-12-09)

A further literature and archive sweep is recorded in [INTERNET_RESEARCH_UPDATE_2026-12-09.md](INTERNET_RESEARCH_UPDATE_2026-12-09.md). This memo adds:
- Yi Yu's 2026-12-01 AI-assisted prime–cofactor edge bound (p\le m^2), and the special exclusion of edges (4p^k) for (p\ge5). The paper is not Lean-formalized or human peer-reviewed, and its PDF/proof was not independently checked; treat it as a lead only.
- Yi Yu's 2026-11-30 AI-derived mod-77 irreducibility family for Sharipov's third polynomial. It is family-specific and not human peer-reviewed; audit before use.
- A full-PDF check of Asiryan arXiv:2611.10012: the normal form excludes 54/76 nontrivial degree patterns but explicitly does not exclude rational roots. With the cuboid rational-root/square condition, the relevant retained target is the 12 patterns already listed in §§35–37.
- A deeper AMRAL crystallization cross-check: for (g=p^2q), 105 relations fall into 57 Gaussian-conjugation orbits; 15 are closed elementarily, 20 via a 2-adic gate, and 22 remain open. Closure requires both conjugate relations. Three one-conjugate proof obligations were corrected in the recomputation. The paper explicitly does not close (p^2q).
- XDG-12's claimed (q\le9p^8) necessary condition and nine fixed-prime subfamilies, marked as not independently rerun.
- PITC's 54 packages, whose own index says some Lean candidates were not kernel-compiled, some files are withheld, and the archive did not rerun/review packages individually. Do not count those as verified theorems.
- A conditional Lean framework `umpolungfish/perfect_cuboid` with three explicit descent axioms; not a proof.

**Current priority refinement:** (1) make the 12-pattern rational-root matrix for the third cuboid polynomial; (2) independently audit the prime–cofactor paper before integrating it with the existing edge prime-support theorem; (3) crosswalk AMRAL's 22 open (p^2q) orbits against Rfishmio's formal (p^2q/p^3q) exclusions and XDG-12 without assuming the parameter spaces coincide; (4) continue rank-two Kummer patterns while preserving the separate rank-three case.

The internet update was committed on the non-main branch `research/internet-update-2026-12-09`; no existing branch was overwritten.


Further cross-checks in the internet update: the AtomGit `perfect-cuboid-study` mirror explicitly leaves the O0 octic Jacobian rank (the universal 8-torsion obstruction) unresolved despite a 127,998-parameter torsion scan; this remains numerical evidence only. The separate PC–NTC archive has 64 rounds, was not rerun by its host, and is a lead index rather than an independently verified proof line. See §§9.1–9.2 of the internet update.


## §41. Final sweep: Sharipov frontier and claimed global proof audit

The final internet sweep and source-level checks are in §§10.1–10.7 of [INTERNET_RESEARCH_UPDATE_2026-12-09.md](INTERNET_RESEARCH_UPDATE_2026-12-09.md). Key strategic update:

- Sharipov's **first** degree-8 polynomial conjecture is formally proved in Lean 4 in Google DeepMind's `formal-conjectures` project (2026-08-20).
- Asiryan's **second** degree-10 polynomial conjecture is claimed proved for all coprime positive (p\ne q) in arXiv:2610.25319 (2026-10-18), using a genus-2 rank-one Chabauty–Coleman argument. It is a substantial, certificate-backed preprint but was not independently replayed in this audit.
- The **third** degree-12 conjecture remains open. The current yachi Lean source has a many-prime modular criterion with 4,880 kernel-checked table entries over 17 primes and approximately 94.7728% residue-class coverage. This is a new concrete target to intersect with the 12 rational-root-compatible patterns left by Asiryan's 54/76 normal-form theorem.

A public Zenodo/GitHub claim of a Lean proof of global nonexistence was inspected at source level and rejected: its final theorem assumes the key torsion classification and a hand-defined perfection equation, while its parity lemma assumes a particular mod-8 residue pattern. The file does not define a cuboid structure or prove any bridge from the cuboid equations to those assumptions. Do not cite it as a proof. Yelle's January 2026 paper likewise explicitly says it does not claim to resolve the problem.

**Updated top priority:** the PCP-relevant intersection of the third-polynomial 12-pattern list with the 94.7728% Lean modular sieve; then independent reproduction of Asiryan's second-conjecture Magma/3-adic certificates. Full global Kummer work remains important, including rank three. The unrestricted perfect-cuboid problem remains open.


## §42. Rational-root-specific modular sieve for the third cuboid polynomial

A new computation supersedes the immediate priority of crossing all 12 PCP-compatible factorization patterns with the irreducibility sieve. Sharipov's Theorem 4.1 (arXiv:1108.5348) says a perfect cuboid yields positive coprime parameters (a,b,u) and a rational root t of the monic integer polynomial P_{a,b,u}; hence t is an integer and the reduction has a linear factor modulo every prime. Here u is the third parameter c of cuboidThreePoly, not a cuboid edge.

The new script THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py computes exactly, for each prime p≤127, the number of triples (a,b,u) mod p for which P has at least one root mod p. For 13≤p≤79 the counts match the degree-one possibility extracted from yachi's Lean-certified factorization tables; the script also reproduces the 94.7727673507% many-prime irreducibility coverage when full subset-sum sets are intersected. Direct exhaustive counts at 7,11,83,89,97,101,103,107,109,113,127 extend the root-only sieve but are not yet kernel-certified.

CRT over all primes p≤127 leaves exactly the fraction
249363848231057807818302960922816129435827070560709028268171008792869695887107962896293214079028125 / 319146931220379356409311612904875455466584771988968236005754779580884490194584013578152376734515840932067389
(about 7.81345×10⁻¹⁰, or 0.0000000781345%) of parameter residue triples root-possible at every tested prime. The 17 Lean-table primes 13≤p≤79 alone leave about 2.92109×10⁻⁶. This is a necessary sieve only; each local allowed set is nonempty, so CRT leaves infinitely many integer parameter triples. A test triple (7,280,285) survives the 17-prime sieve and Sharipov's inequalities can be met at t=293, but it is not a root (all admissible integer t=286,...,293 were checked).

Formalization target: if t is an integer root, use the monic divisor X-C(t) and natDegree_mem_lookupSums to prove 1 belongs to every prime's lookupSums. A missing 1 at any prime rules out rational roots. Then formalize the finite root tables, and combine the thin residue condition with Sharipov's inequalities and the global Diophantine constraints. Full details are in THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md.

Priority update: formalize this rational-root criterion first; only return to the 12-pattern intersection if it yields additional information beyond the linear-root sieve.


Formal API check: the target Lean source has natDegree_mem_lookupSums; Mathlib has Polynomial.dvd_iff_isRoot, Polynomial.monic_X_sub_C, and Polynomial.exists_integer_of_is_root_of_monic. Thus the core local proof is to take X - C t as the monic degree-one divisor of a root and apply natDegree_mem_lookupSums. A rational root is first converted to an integer root by the integral-root theorem. A concrete uncompiled proof skeleton is in THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md.


## §43. Why no fixed finite-prime root sieve can finish

A further exact construction is documented in [FINITE_PRIME_ROOT_SIEVE_LIMITATION_2026-12-09.md](FINITE_PRIME_ROOT_SIEVE_LIMITATION_2026-12-09.md).

For any finite set of primes S, choose N>4 divisible by every p in S and set
(a,b,u,t)=(N,N+3,N+4,2N). Then gcd(a,b,u)=1; the parameters are positive, distinct and non-exceptional; t>a,b,u; and
((a+t)(b+t)-2t²)=N²+9N>0. For each p in S, (a,b,u,t)≡(0,3,4,0) mod p, so P_{a,b,u}(t)≡P_{0,3,4}(0)=0 mod p. Yet exact expansion gives

P_{N,N+3,N+4}(2N)=N⁴(5625N⁸+43500N⁷+152750N⁶+195980N⁵+207041N⁴+118992N³+299232N²+435456N+186624)>0.

Thus even a *common integer candidate root* can satisfy every root-mod-p test in any preselected finite prime set, as well as Sharipov's elementary inequalities and gcd condition, without being an actual root. This is a precise obstruction to finishing by merely adding more fixed primes. It does not undermine the sieve's value as a necessary filter; it says the next step must use additional global arithmetic, such as the full parametrization identities, root-height constraints, or descent.


## §44. Audit of the 17-prime Lean table entry count

A source-level audit found a documentation mismatch in yachi/lean-playground. `ThirdConjectureMulti.lean` says the 17 imported tables contain 4,880 entries, but the generated headers and actual top-level entry counts in T13, T17, …, T79 sum to **3,861**:
9, 17, 33, 41, 70, 85, 129, 141, 172, 193, 259, 332, 358, 439, 472, 525, 586.
Independent SymPy factorization enumeration recovers the same per-prime counts. This is a documentation mismatch, not a theorem failure: the imported entries are still checked by `certTables_ok`. The reported many-prime irreducibility coverage is independently reproduced at 94.7727673507%. Full audit: [LEAN_TABLE_COUNT_AUDIT_2026-12-09.md](LEAN_TABLE_COUNT_AUDIT_2026-12-09.md).

Research consequences:
- Do not repeat 4,880 as the current count without qualification; use 3,861 entries present in the current imported table files and note the stale source comment.
- The root-specific sieve counts for p=13,…,79 independently agree with the table-derived degree-one condition.
- Continue toward global arithmetic/parametrization constraints; the fixed finite-prime root tests have the exact limitation in §43.


## 8. Updated strategy after the October 2026 rank theorem and pair-O reduction

The primary text of Valery Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643, has been read through its proof. It proves that the three points attached to any positive cuboid configuration generate a subgroup of rank at least two, not merely that the ambient curve has rank at least two. The proof repairs a parity gap in Paulsen–West using a geometric signed-sum lemma and Ingram primitive divisors. This is a necessary condition, not a nonexistence result. It fully closes rank zero and rank one, so no further research effort should be spent reproving those cases.

The rank-two Kummer parity audit is the relevant next line. Its seven mod-2 patterns are already classified as necessary squareclass conditions, and the external Lean formalization covers the basic Kummer addition identities. A new consequence has now been added in §8 of RANK_TWO_PARITY_AUDIT_2026-12-09.md: in a two-odd, torsion-O pattern, using that both points lie on the same curve forces each of
\[
1-t_i^2\quad\text{and}\quad t_i/N
\]
to be rational squares. Hence each selected point gives a positive rational point on the genus-one quartic
\[
v^2=1-N^2u^4,
\]
birational to \(Y^2=X^3+4N^2X\). This is an exact strengthening of the pair-O branch, but not yet a contradiction; the third point and compatibility equation remain essential. The torsion-T pair branch is different and does not yield the same individual-square conclusion.

### Research process rules

1. **Literature before novelty claims.** Search for the exact reduction, not only broad keywords; inspect primary texts and state what is already established.
2. **Partition the logical cases.** Keep generated rank two and generated rank three separate. The seven Kummer parity patterns cover rank two only.
3. **One bottleneck at a time.** Derive a concrete lemma for a named parity branch, then test whether it actually excludes anything. Do not expand a sieve or parameter search without a mechanism that could prove a universal statement.
4. **Independent verification.** Use symbolic algebra and exact rational calculations to catch sign/normalization errors, then prove the resulting identities on paper. External Lean results are references until independently built and audited.
5. **A useful negative result must change the plan.** If a local condition is compatible or merely repackages known data, record that and stop repeating it.
6. **No global overclaim.** Fixed-parameter finiteness, density zero, finite searches, and rank lower bounds are all compatible with the existence of an isolated perfect cuboid.

### Current priority

The best immediate target is the two-odd, torsion-O branch: combine its new quartic points with the formula
\[
t_3=\frac{1-t_1t_2}{t_1+t_2}
\]
and the same-curve condition \(N\eta_3^2=t_3(1-t_3^2)\). Determine whether this creates a genus-one or higher-genus covering with a tractable descent. In parallel, keep the torsion-T and all-odd branches open. The generated-rank-three case remains a separate global intersection problem on the compatibility surface in \(E_N^3\); no rank-two Kummer relation applies there.


## §45. Rank-two relation correction and quarter-triangle valuation filter

The pair-O quartic is a standard 2-isogenous reformulation, not a new obstruction; see §8.1 of RANK_TWO_PARITY_AUDIT_2026-12-09.md. The exact rank-two relation also has arbitrary odd coefficients in its odd positions. In particular, a pair-O pattern gives
[
r_1Q_1+r_2Q_2+2kQ_3=O,qquad r_1,r_2	ext{ odd},
]
not generally (Q_1+Q_2+2kQ_3=O). Writing (r_1=2u+1,r_2=2v+1) yields (Q_1+Q_2in2H), with (H=langle Q_1,Q_2,Q_3angle); it does not identify the half as a multiple of (Q_3). This correction and the general subset formula are in §9 of RANK_TWO_PARITY_AUDIT_2026-12-09.md. No useful bound on the odd coefficients has been found, so do not continue the EDS idea by treating them as 1.

A separate, concrete conditional filter has been derived from the open quarter-triangle branch in the external yachi Lean project. If (T_1=(ag,bc,de)) is a quarter triangle and (k=gcd(ag,bc)), then (ag/k) is a square. For each prime (pmid a), with (A=v_p(a),B=v_p(b),C=v_p(c),G=v_p(g)), primitivity (gcd(a,b,c)=1) gives the exact necessary conditions:
- if (pmid b), then (p
mid c,g) and (A-min(A,B)) is even;
- if (pmid c), then (p
mid b,g) and (A-min(A,C)) is even;
- if (p
mid bc), then (A+G) is even; in particular, odd (A) forces (pmid g,f).

The full derivation and limitations are in QUARTER_TRIANGLE_PRIME_SUPPORT_AUDIT_2026-12-09.md. This is only a conditional valuation filter; it does not contradict known prime-support results or prove Theorem K. It must not be described as a new global obstruction.

**Priority change:** deprioritize pair-O unless the paired quartic points and the third-point condition yield a descent beyond the standard 2-isogeny. For the quarter-triangle route, seek an independent global restriction on the indicated common prime support/valuation patterns, not another restatement of the quartic or Gaussian identities. Keep rank three separate and preserve the open status of the perfect-cuboid problem.


## §46. Research-procedure audit and corrective protocol (2026-12-09)

The continuation immediately preceding this section did **not** meet the project's own research-process rules. The failure is procedural, not a claim that the local mathematics is false:

1. It pursued a narrow 3-adic refinement in the all-odd torsion-(T) rank-two branch without first reconciling the README's active unrestricted common-hypotenuse line with the later rank-two task notes.
2. It did not first state the global coverage gap: generated rank three is untouched by rank-two Kummer relations, and most rank-two parity/target cases remain open.
3. It added a local necessary condition and local examples, but did not perform a targeted prior-art search before recording it. Novelty is therefore unassessed.
4. At the time this audit was first written, it had corrected a structural assertion in `torsion_t_branch_real_component_audit.py` but had **not yet** executed the repository script. The conversational statement that the polynomial identities and mod-7 audit had already been independently rechecked was too strong. This verification gap was subsequently closed by executing the fetched source contents, as recorded under "Verification status after the procedure correction" below; that execution is still not an independent Magma/Sage/Lean proof check.
5. It treated persistence as a reason to keep extending the current branch rather than applying the handoff's stopping rule and asking whether the work changed the unrestricted problem.

The 3-adic asymmetry note is retained as a **strict local necessary condition** with exact local examples. It is not a branch elimination, its novelty is not established, and it should not displace the unrestricted line.

### Corrective action

`RESEARCH_PROTOCOL.md` is now the governing procedure. The README links it. At the time §46 was first written, it selected the unrestricted common-hypotenuse system as the default target. That choice was premature: it did not reconcile the prior-art audit in §§16–17 of the common-hypotenuse note with the broader product-only reduction in handoff §27 and GITHUB_LANDSCAPE_AUDIT §§2–2.4. Section §47 supersedes that priority.

### Verification status after the procedure correction

The exact source contents of both `torsion_t_branch_3adic_asymmetry_audit.py` and the corrected `torsion_t_branch_real_component_audit.py` were executed in a fresh Python kernel after being fetched from this branch. Both passed:
- the 3-adic examples satisfy exact rational compatibility, even valuations and square unit residues for the individual curve terms and the three product squareclasses;
- the real-component audit's polynomial identities, halving quartic identity, mod-7 nonroot check, nonsingular specialization discriminant factorization, and endpoint inequality all passed.

This is an execution of the fetched source contents, not an independent Magma/Sage/Lean verification of the mathematical proofs. The 3-adic asymmetry still has no targeted prior-art search, so no novelty claim is warranted. Do not continue this local branch unless it combines with global denominator/height information or eliminates a genuine case.

No complete proof has been obtained. This section records a process correction, not mathematical progress toward nonexistence.


## §47. Priority arbitration and first audit of the product-only branch (2026-12-09)

### 47.1 Reconcile the contradictory priorities

A fresh repository-wide read found a contradiction that the previous procedure correction had failed to resolve:
- README and protocol §9 named the common-hypotenuse line as primary.
- The common-hypotenuse note §§16–17 explicitly says its Gaussian-state, common-hypotenuse and basic 2-adic mechanisms substantially overlap the AMRAL (p^2q) orbit programme, and should be paused unless a named open orbit is resolved or a factorization-uniform theorem is obtained.
- GITHUB_LANDSCAPE_AUDIT §§2–2.4 and handoff §27 identify the Kantharr three-parameter product-only reduction as the primary new global-facing line, with an exhaustive normal form and a concrete unresolved branch.
- DIRECTION_REVIEW §6 recommends the congruent-number compatibility surface as a separate global line; its rank-two/rank-three distinction remains important, but it does not erase the later product-only reduction.

The earlier §46 decision to make common-hypotenuse the default was therefore not adequately justified. The current primary line is now the **three-parameter product-only reduction**. The common-hypotenuse formulation is retained as a supporting equivalence but paused because its central mechanism is already developed in prior work. This is a priority choice based on coverage, specificity of the residual problem, and novelty leverage—not a theorem that the product-only route will succeed.

### 47.2 Target card

**Universal target:** prove that no primitive perfect cuboid exists.

**Exhaustive reduction being audited:** the external Kantharr Lean source normalizes every cuboid to (x>y>z>0), (x,y,z) odd and primitive; proves the (y^2=xz) subfamily impossible by an elementary quartic descent; and reduces every remaining hypothetical cuboid to the product-only case (y^2\ne xz), with
[
R=(x^2+y^2)(x^2-z^2)(y^2-z^2)=\kappa^2,\quad
Q=x^2z^2+y^2z^2-x^2y^2>0,
]
and the branch equation
[
A^2(xyz-\kappa)=xyz(x^2+y^2-z^2).
]
Its `ConverseFull.lean` gives an exact no-bad-prime criterion for integrality. The source files `Master.lean`, `Quartic.lean`, `Converse.lean`, `Valuation.lean`, `ConverseFull.lean`, and `Kernels.lean` were inspected. This remains a source-level audit; the external Lean project has not been built independently here.

**Remaining bottleneck:** exclude the product-only configurations satisfying the square-radicand, positive-branch, integer-square, and no-bad-prime conditions. The Route F code's relevant candidate variables are
[
h=\gcd(m,\kappa),\quad m_1=m/h,\quad k_1=\kappa/h,\quad d=m_1-k_1,\quad e=S/d.
]
A hypothetical cuboid forces (d\mid S), (A^2=m_1e), and the square conditions on (m_1,e). The unresolved task is to prove that no product-only triple satisfies all these constraints, not merely to find more local filters.

**Falsifier:** any exact product-only triple with (R=\kappa^2), (Q>0), (d\mid S), both (m_1) and (e) squares, and no bad prime would refute the proposed exclusion. A local residue class alone is not a counterexample; it must satisfy the exact global integer conditions.

### 47.3 Exact valuation synthesis: every hypothetical cuboid has (m_1) square

Let (m=xyz), (S=x^2+y^2-z^2), (h=\gcd(m,\kappa)), and (m_1=m/h). The following is a hand-proved corollary of the external source's existing identities and valuation lemmas; novelty is **not established**.

For a hypothetical cuboid, (A^2Q=m(m+\kappa)), (A^2(m-\kappa)=mS), and (\kappa^2=R).

For a prime (p\mid m), primitivity means that (p) divides exactly one or exactly two of (x,y,z).

- If (p\mid x) and (p\nmid yz), then (Q\equiv y^2z^2\not\equiv0\pmod p). Put (a=v_p(x)), (b=v_p(\kappa)). Then
  [
  v_p(m_1)=\max(a-b,0).
  ]
  If (b<a), the identity (A^2Q=m(m+\kappa)) gives (v_p(A^2)=a+b), which has the same parity as (a-b). If (b\ge a), (v_p(m_1)=0). Thus (v_p(m_1)) is even because (A^2) is a square. The cases where the unique variable is (y) or (z) follow from (Q\equiv x^2z^2) or (Q\equiv -x^2y^2\pmod p).

- If (p\mid x,y) and (p\nmid z), then (S\not\equiv0\pmod p) and (U=(x^2-z^2)(y^2-z^2)\not\equiv0\pmod p). If (a=v_p(x)\ne b=v_p(y)), then (v_p(\kappa)=\min(a,b)); the branch equation gives (v_p(A^2)=\max(a,b)), which is also (v_p(m_1)). If (a=b=e_0), write (x=p^{e_0}x_0), (y=p^{e_0}y_0). If (p\mid x_0^2+y_0^2), the source's `pair_bad` lemma contradicts the cuboid divisibility (p^{e_0}\mid A^2). Otherwise (v_p(\kappa)=e_0) and (v_p(A^2)=v_p(m_1)=e_0). Hence this exponent is even. The pairs ((x,z)) and ((y,z)) use the same argument with the minus sign and the corresponding unit factor.

Therefore every prime exponent in (m_1) is even:
[
\boxed{m_1\text{ is a perfect square}.}
]
Since (d=m_1-k_1), (gcd(m_1,k_1)=1), and (A^2d=m_1S), one gets (d\mid S) and (A^2=m_1e) with (e=S/d). Thus (e) is also a perfect square.

This does **not** eliminate the product-only branch. It makes precise why both square tests are necessary. It also shows that an odd-exponent prime of (m_1) supported on two variables is not an automatic escape: unequal exponents give the exact maximum-exponent valuation; equal exponents are either the bad-prime exclusion or the good exact-valuation case.

### 47.4 Exact computational audit

The first execution attempt timed out because the script factored every coordinate inside the innermost cubic loop. That was a genuine audit-script performance defect; the script was corrected to factor coordinates only after the exact (R=\kappa^2), (Q>0) filters pass. The corrected fetched source was then executed in a fresh Python kernel. It passed for (x\le1500), with:
- 20 product-only primitive (R)-square triples having (Q>0);
- 82 prime-coordinate incidences checked;
- 51 one-coordinate cases with (v_p(\kappa)<v_p(x_i));
- 4 one-coordinate cases with (v_p(\kappa)\ge v_p(x_i));
- 13 two-coordinate unequal-exponent cases;
- 13 two-coordinate equal-exponent good cases;
- 1 two-coordinate equal-exponent bad case.

All exact rational valuation assertions and both branch identities passed. This is a finite consistency audit, not a proof and not an independent formal verification. The script's current SHA on the research branch is `bdcee221158ce2b5599e7fcdf78e4013da0fde7f`.

### 47.5 Scope and next step

The result above is a synthesis of the source's `A_sq_mul_Q`, `onevar`, `twovar_lt`, `twovar_eq_good`, and `twovar_eq_bad` mechanisms. It may overlap the unpublished Odom paper's Route F / Proposition 6.1 work; no novelty claim is made. The immediate research task is to derive a genuinely new global restriction on the simultaneous square conditions (m_1=r^2), (e=s^2), the squarefree kernels ((\alpha,\beta,\gamma)), and the no-bad-prime condition. Do not merely rerun a larger bounded scan or repeat the local valuation bookkeeping.

A useful exact repackaging of this remaining system is obtained by writing (m_1=r^2), (e=s^2), (k_1=k), (d=r^2-k). Then
[
m=xyz=hr^2,quad \kappa=hk,quad S=(r^2-k)s^2,
]
and the identity (m^2-\kappa^2=SQ) gives
[
\boxed{h^2(r^2+k)=s^2Q.}
]
Here (0<k<r^2), (gcd(r,k)=1), (r,s) are odd, and (k) is divisible by (16) (since (v_2(R)\ge8), (h) is odd, and (kappa^2=R)). From the kernel decomposition (R=(\alpha\beta u_1^2)(\alpha\gamma u_2^2)(\beta\gamma u_3^2)), with (\gcd(\alpha\beta\gamma,m)=1), one has (\alpha\beta\gamma\mid k), because (h\mid u_1u_2u_3). This is a concrete coupled Diophantine system to attack; no contradiction has been derived from it yet.


## §48. Prime-support split in the coupled square system (2026-12-09)

A further hand deduction from the coupled system in §47.5 is recorded in `PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md`.

For every hypothetical product-only cuboid, with
\[
m=hr^2,\quad \kappa=hk,\quad S=(r^2-k)s^2,\quad
h^2(r^2+k)=s^2Q,
\]
primes dividing exactly one coordinate satisfy (v_p(s)\ge v_p(h)); primes dividing exactly two coordinates with unequal coordinate valuations satisfy (v_p(s)=0); equal-valuation two-coordinate primes satisfy (v_p(Q)=2v_p(h)) and (v_p(r^2+k)=2v_p(s)) in the good-pair case. Thus the part (h_1) of (h) supported on one-coordinate primes divides (s).

This is a genuine structural refinement of the square-system bookkeeping, but **not** a global obstruction: it neither bounds (h_1) nor eliminates equal-valuation two-coordinate support. No novelty claim is made. The exact note includes the proof and the remaining gap.

A separate enumeration through (x\le1500) found 20 primitive product-only triples with (R) square and (Q>0), but none had (m/h) square. This is a bounded observation only; it is not used to establish §48 and must not be presented as a global result.

**Next target:** turn (h_1\mid s) into a size/divisibility contradiction using the explicit coordinate expressions for (S) and (Q), or prove that the equal-valuation two-coordinate primes cannot supply the missing support. If neither yields a global inequality or descent, do not keep extending the local classification.


The note also records a coordinate-difference corollary. If (h_1=H_xH_yH_z) groups the one-coordinate prime powers according to which coordinate they divide, then
\[
H_x^2\mid y^2-z^2,\qquad
H_y^2\mid x^2-z^2,\qquad
H_z^2\mid x^2+y^2.
\]
This follows from (h_1\mid s), hence (h_1^2\mid S), and subtracting the square of the coordinate divisible by the relevant prime power. It gives simultaneous divisibility constraints on the three factors of (R), but no contradiction has yet been extracted.


### Notation clarification
The factors previously denoted (H_x,H_y,H_z) in the coordinate-difference corollary are renamed (D_x,D_y,D_z). They are ordinary positive-integer prime-support factors, not generalized harmonic numbers. Accordingly, the divisibilities are (D_x^2\mid y^2-z^2), (D_y^2\mid x^2-z^2), and (D_z^2\mid x^2+y^2). The dedicated note has been corrected to use only (D_x,D_y,D_z).


### §48 correction and strengthening (same date)
A careful recheck of the equal-valuation two-coordinate case found and corrected a mistake in the first version of the support-split note. If (p^a) divides exactly two coordinates in the good-pair case, then (v_p(m)=2a), (v_p(h)=a), and (v_p(m_1)=a). Since (m_1=r^2), (a) is even and (v_p(r)=a/2>0); meanwhile (p\nmid k). Thus (r^2+k) is a p-adic unit, and the coupled equation forces (v_p(s)=0). The earlier statement that (r,k) were both units and that equal-support primes might divide (s) was wrong.

The corrected exact support statement is therefore
\[
\boxed{\gcd(h,s)=h_1},
\]
where (h_1) is the part of (h) supported on primes dividing exactly one coordinate. Every two-coordinate prime is absent from (s), whether its coordinate valuations are unequal or equal (the bad equal case is impossible). The note was corrected and now uses (D_x,D_y,D_z), not (H_x,H_y,H_z), for the coordinate-support factors. This is a structural sharpening, still not a global contradiction.


## §49. Full coprimality and common quotient (2026-12-09)

A further recheck uses the actual defining product
(R=(x^2+y^2)(x^2-z^2)(y^2-z^2)=\kappa^2), not just the branch equation.

If (p) divides exactly one coordinate, all three factors of (R) are p-adic units. Hence (p\nmid\kappa), (p\nmid h), and the square condition (m/h=r^2) gives (p\mid r). Also (Q) is a p-adic unit and (r^2+k) is a unit, so (h^2(r^2+k)=s^2Q) forces (p\nmid s). For primes dividing exactly two coordinates, the unequal-valuation case and the good equal-valuation case both force (p\nmid s); the bad equal case is impossible. Therefore
[
\boxed{\gcd(s,m)=1}.
]
In particular (gcd(s,h)=gcd(s,r)=1).

It follows from (h^2(r^2+k)=s^2Q) and (gcd(s,h)=1) that (s^2\mid r^2+k). Defining (t=(r^2+k)/s^2), the same equation yields the common-quotient system
[
\boxed{r^2+k=t s^2,\qquad Q=t h^2,\qquad S=(r^2-k)s^2.}
]
Also (gcd(s,k)=1), since (gcd(s,r)=1) and the first equation precludes a prime dividing both (s,k).

This supersedes the tentative nontrivial (h_1,D_x,D_y,D_z) line: the one-coordinate part of (h) is actually empty, so those factors are all 1. The corrected proof and common-quotient reformulation are in `PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md`. Still no contradiction has been derived; the next question is whether (Q=t h^2) and (r^2+k=t s^2), with the coordinate definitions of (Q,S), force a global obstruction.


## §50. The common quotient avoids every coordinate prime (2026-12-09)

The common quotient in §49 satisfies the additional exact restriction
\[
\boxed{\gcd(t,xyz)=1.}
\]
For a prime dividing exactly one coordinate, all three factors of \(R\) and the value of \(Q\) are p-adic units, so \(p\nmid hQ\), and \(Q=t h^2\) gives \(p\nmid t\). If a prime divides exactly two coordinates with unequal valuations \(a\ne b\), the unique lowest-valuation term of \(Q\) has valuation \(2\min(a,b)\), while the factors of \(R\) give \(v_p(h)=\min(a,b)\). In the equal-valuation good-pair case, the normalized pair factor is a unit, giving the same equality \(v_p(Q)=2v_p(h)\); the equal bad-pair case is already excluded by the pair-bad lemma. Thus \(v_p(t)=0\) in every case.

This proof is recorded in PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md, now updated on the research branch. Together with §49:
\[
\gcd(s,m)=\gcd(t,m)=1,\quad
r^2+k=t s^2,\quad Q=t h^2,\quad S=(r^2-k)s^2.
\]
This is a useful support separation, but not yet a global obstruction. Do not claim that it proves nonexistence or that the resulting system has no integer solutions without the remaining coordinate compatibility conditions.


## §51. Coprimality among the reduced parameters (2026-12-09)

From §50 and \(r^2+k=t s^2\), one also gets
\[
\gcd(t,k)=\gcd(t,r^2-k)=1.
\]
For the first identity, a common prime divisor of t and k would divide r², contradicting \(\gcd(t,r)=1\). For the second, a common prime divisor of t and r²−k also divides r²+k, hence 2r²; since t is odd and coprime to r, this is impossible. Thus t is coprime to \(r k(r^2-k)h\). This remains a necessary-condition package, not an obstruction; primes common to t and s remain possible.


## §52. Quartic support for primes shared by s and t (2026-12-09)

The residual overlap \(\gcd(s,t)\) has a stronger exact constraint. With
\[
r^2+k=ts^2,\quad Q=th^2,\quad S=(r^2-k)s^2,
\]
we have \(\gcd(t,r^2-k)=\gcd(t,h)=1\). The identity
\[
F(x,y):=x^4+x^2y^2+y^4=Q+S(x^2+y^2)
\]
therefore yields, prime by prime,
\[
\boxed{\gcd(s^2,t)\mid F(x,y).}
\]
Indeed, for \(p\mid\gcd(s^2,t)\), if \(a=v_p(s)\) and \(b=v_p(t)\), then \(v_p(S)=2a\), \(v_p(Q)=b\), and hence \(v_p(F)\geq\min(2a,b)\).

The factorization
\[
F(x,y)=(x^2+xy+y^2)(x^2-xy+y^2)
\]
shows that each prime in this overlap is allocated to one of the two Eisenstein norm factors. From the preceding modular argument, every such prime is \(1\pmod3\), and it is coprime to \(xyz\); hence it cannot divide both factors, whose difference is \(2xy\).

This sharpens the remaining overlap condition but does not prove \(\gcd(s,t)=1\). It is a divisor constraint, not a contradiction.


## §53. Shared-prime refinement with the corrected quotient

Use the corrected normalization
\[
h=h_1h_0,\qquad s=h_1s_0,\qquad
r^2+k=ts_0^2,\qquad Q=th_0^2,
\]
where \(h_1\) is the part of \(h\) supported on one-coordinate primes, \(h_0\) is the product of the three pairwise coordinate gcds, and \(\gcd(h_0,s_0)=1\). If \(p\mid\gcd(s_0,t)\), then \(p\nmid m\), \(p\) is odd, \(p^3\mid r^2+k\), and \(p\mid S,Q\). The resulting roots of \(u^2\pm u+1=0\) give
\[
\boxed{p\equiv1\pmod3,\qquad \left(\frac{-k}{p}\right)=1.}
\]
Do not use the old \(p\equiv1\pmod{12}\) claim or the old unnormalized quotient \((r^2+k)/s^2\). Full proof: PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md.

## §54. Correct p-adic package at a shared prime

For \(p\mid\gcd(s_0,t)\), put \(a=v_p(s_0)\), \(b=v_p(t)\). Then
\[
v_p(r^2+k)=b+2a,\quad p^{b+2a}\mid r^2+k,\quad
p^{2a}\mid S,\quad p^b\mid Q.
\]
The valid residue conditions are \(p\equiv1\pmod3\) and \((-k/p)=1\). There is no unconditional conclusion \(p\equiv1\pmod{12}\) or \((k/p)=1\).

## §55. Correct prime-support and gcd identities

Let \(h_1\) be the one-coordinate prime-power part of \(h\), and \(h_0=h/h_1\). Then
\[
\boxed{\gcd(h,s)=\gcd(s,m)=h_1,\qquad
h_0=\gcd(x,y)\gcd(x,z)\gcd(y,z).}
\]
Consequently
\[
\boxed{h_0^2\mid m,\quad h_0\mid r^2,\quad
\operatorname{rad}(m)\mid r h_1,\quad
\gcd(Q,m)=h_0^2.}
\]
The earlier claims \(\gcd(h,s)=1\), \(\gcd(s,m)=1\), \(\operatorname{rad}(m)\mid r\), \(h^2\mid m\), and \(\gcd(Q,m)=h^2\) are withdrawn. See the correction note for the one-coordinate equality case.

## §56. Correct LCM formulation

The pairwise gcd product is \(h_0\), not necessarily \(h\). Thus
\[
\boxed{\operatorname{lcm}(x,y,z)=m/h_0=h_1r^2.}
\]
The earlier formula \(\operatorname{lcm}(x,y,z)=r^2\) is withdrawn unless a separate proof establishes \(h_1=1\).

## §57. Correct primitive difference-of-three-squares representation

Define
\[
U=xz/h_0,\quad V=yz/h_0,\quad W=xy/h_0.
\]
Then
\[
\boxed{t=U^2+V^2-W^2,\quad
\gcd(U,V,W)=\gcd(t,UVW)=1,\quad U,V,W\text{ odd}.}
\]
The old definitions with denominator \(h\) and the old quotient \(Q=th^2\) are withdrawn. The corrected proof is in PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md.

## §58. Master-tuple literature crosswalk and correction (2026-12-09)

Peschmann arXiv:2604.28072 §2.1–2.2 proves the master-tuple gcd splitting \(g_+g_- = \gcd(U_1,U_2)\), \(\gcd(g_+,g_-)=1\), where \(g_+=\gcd(am+bn,an+bm)\), \(g_- = \gcd(am-bn,an-bm)\), and factors the space-diagonal expression into the product of two sums of squares. This is strong methodological prior art for valuation splitting, though not the same literal formula as our \(h=\gcd(x,y)\gcd(x,z)\gcd(y,z)\). Peschmann Theorem 1.2 classifies every primitive Euler brick by a master tuple; our all-odd \(x,y,z\) are not the physical edges (which have exactly one odd member), and an explicit map from Kantharr's three-parameter normal form to Peschmann's \((a,b,m,n)\) remains to be derived. Full comparison and correction are in PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md.

Correction: the earlier chat's claim \(p\equiv1\pmod{12}\) for \(p\mid\gcd(s,t)\) was overstated. The proof gives \(p\equiv1\pmod3\), with both classes 1 and 7 mod 12 possible. The valid additional condition is \((-k/p)=1\), from \(p^3\mid r^2+k\), not \((k/p)=1\) unconditionally. The p=3 case is excluded by \(S\not\equiv0\pmod3\).

## §59. Corrected master-tuple crosswalk

The direct Peschmann identities
\[
x=v(a-b)^2,\qquad y=u(m_0-n)^2,\qquad A=guv
\]
remain valid, as does the product-only identity \(A=rs\). Hence \(rs=guv\). However, the old inference \(s\mid g\) is not justified.

Define \(\sigma\) to be the part of \(s\) supported on primes outside \(m=xyz\):
\[
\sigma=\prod_{p\nmid m}p^{v_p(s)}.
\]
Since \(r^2\mid m\), \(u\mid y\), and \(v\mid x\), the equation \(rs=guv\) shows that \(\sigma\) is exactly the part of \(g\) supported outside \(m\). For \(p\mid\sigma\), \(p\nmid uv(a-b)(m_0-n)\) and \(p\mid U_1,U_2\), hence \(p\mid a+b,m_0+n\). Therefore
\[
\boxed{\sigma\mid d_{++}:=\gcd(a+b,m_0+n),\quad
\sigma\mid g_-,\quad \sigma^2\mid L.}
\]
Also the direct cross-factor divisibilities
\[
d_{--}^2\mid\gcd(x,y),\qquad d_{+-}^2\mid y,\qquad d_{-+}^2\mid x
\]
remain valid. The old claims \(s\mid g\), \(s\mid d_{++}\), and \(s\mid g_-\) are withdrawn; replace \(s\) by \(\sigma\) only for the outside-\(m\) part.

## §60. Residual master-gcd factor: corrected partial bounds

Write \(d_{++}=\sigma q_0\), where \(q_0\) is supported on primes dividing \(m\). The old proof of \(q_0^2\mid z\) used \(\gcd(s,m)=1\), which is false in the one-coordinate equality case. That stronger conclusion is withdrawn.

A corrected prime-by-prime analysis gives
\[
\boxed{q_0\mid z s_0,\qquad q_0^2\mid z s^2.}
\]
Together with \(d_0^2\mid xy\), where \(d_0=d_{--}d_{+-}d_{-+}\), this yields
\[
\boxed{(g/\sigma)^2\mid xyz\,s^2=m s^2.}
\]
For \(p^e\Vert q_0\), put \(\alpha=v_p(a+b)\), \(\gamma=v_p(m_0+n)\), \(e=\min(\alpha,\gamma)\), \(M=\max(\alpha,\gamma)\), and \(d=|\alpha-\gamma|\). If \(d>0\), either \(p\mid z\) with \(v_p(z)=2M\), or \(p\nmid z\) with \(v_p(\kappa)=v_p(m)=d\), \(v_p(s)=M\), and \(v_p(s_0)=e\). If \(d=0\), then \(p\mid z\) only; the three cases \(b=v_p(\kappa)<,>,=c=v_p(z)\) give the exact allocations recorded in the correction note.

Full proof and local table: PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md. Do not strengthen this to \(q_0^2\mid z\) or \((g/\sigma)^2\mid m\) without a new argument.

**Next target:** exploit the exact local allocation of \(q_0\)-primes, especially the \(d>0,p\nmid z\) case where the entire \(p^e\) contribution moves into \(s_0\).

## §61. Parallel line: all-odd Kummer-T prime allocation

This is a supporting congruent-number/Kummer branch, not the primary product-only direction. In the all-odd Kummer target \(T=(N,0)\) case, the corrected Kummer conditions give
\[
[q]=[N],\qquad A_t=\prod_i(1+t_i)\in\mathbb Q^{*2},\qquad
B_t=\prod_i(1-t_i)\in\mathbb Q^{*2}.
\]
For every prime \(p\mid N\), exactly one of \(v_p(t_1),v_p(t_2),v_p(t_3)\) is nonzero, and that valuation is odd. For reduced fractions \(t_i=a_i/b_i\), this gives \(N\mid\prod_iD_iS_i\), where \(D_i=b_jb_k-a_ja_k\), \(S_i=b_jb_k+a_ja_k\). Full proof: TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md. This is not a cuboid nonexistence result.

## §62. Audit of Asiryan's fixed-N real-coset lemma

The v2 primary text of Asiryan arXiv:2609.38650 was checked directly. The apparent gap in the three-nonconstant-projection case of Lemma 2 is not present: with \(A_i\) the inverse image of \(T_+=(N,0)\) and \(Z_i\) the inverse image of \(O\), the angle identity gives \(A_i\subseteq Z_j\cap Z_k\), and the \(A_i\) are pairwise disjoint. For fixed \(j\), \(A_i,A_k\subset Z_j\) therefore give \(n_j\ge n_i+n_k\), cyclically, an impossibility. The constant-projection case and rational-coset reduction were also checked. See ASIRYAN_FIXED_N_REAL_COSET_AUDIT_2026-12-09.md. This audit resolves that specific review concern; it does not independently reprove the cited quantitative Mordell–Lang theorem. The fixed-N conclusion remains finiteness, not emptiness.

## §63. Parallel-line denominator-height corollary

In the all-odd Kummer-T branch, with \(H=b_1b_2b_3\) and \(q=t_1t_2t_3\), the local allocation and \(q/N\) squareclass give \(N\mid qH^2\). Compatibility gives \(q<1/(3\sqrt3)\), hence
\[
\boxed{H^2>3\sqrt3\,N.}
\]
This is only a denominator-height lower bound in the parallel congruent-number branch. It does not replace or advance the primary product-only target. Full derivation is in TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md.



## §64. Critical one-coordinate support correction and next primary target

A direct audit of PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md found that its later claim “one-coordinate p implies p divides none of the factors of R” is false. A prime dividing exactly one coordinate can divide the sum/difference of squares of the other two unit coordinates. Diagnostic witness:
\[
(x,y,z;p)=(355,331,325;13),\quad
v_{13}(x^2+y^2)=2,\quad v_{13}(\kappa)=v_{13}(m)=1.
\]
This witness satisfies the odd/ordered/primitive, \(R\)-square, \(Q>0\), and \(m>\kappa\) candidate conditions, but its branch value \(A^2=mS/(m-\kappa)\) is not a rational square; it is a counterexample to the factor-unit inference, not a cuboid.

The fetched product-only audit script was executed in Python through \(x\le1500\); it passed its assertions and returned:
- 20 \(R\)-square, \(Q>0\) candidates;
- 51 one-coordinate cases with \(v_p(\kappa)<v_p(m)\);
- 4 one-coordinate cases with \(v_p(\kappa)\ge v_p(m)\);
- 13 two-coordinate unequal cases;
- 13 two-coordinate equal-good cases;
- 1 two-coordinate equal-bad case;
- 82 prime instances total.

The original support-split lemma remains valid. Its correct consequence is
\[
h_1=\text{the one-coordinate prime-power part of }h,\quad
h_0=h/h_1,\quad s_0=s/h_1,
\]
\[
\gcd(h,s)=\gcd(s,m)=h_1,\qquad \gcd(h_0,s_0)=1.
\]
The normalized equations are
\[
m=h_1h_0r^2,\quad \kappa=h_1h_0k,\quad
S=(r^2-k)h_1^2s_0^2,\quad
h_0^2(r^2+k)=s_0^2Q.
\]
Thus \(t=(r^2+k)/s_0^2\) is an integer and \(Q=th_0^2\), with \(\gcd(t,m)=1\). Do **not** infer \(\gcd(s_0,m)=1\); at a one-coordinate prime with \(a=v_p(m)\), \(b=v_p(\kappa)\), one has \(v_p(s_0)=0\) if \(b\ne a\), while for \(b=a\), \(v_p(s_0)=\tfrac12v_p(r^2+k)\), which can be positive.

The correct pairwise-gcd and LCM identities are
\[
h_0=\gcd(x,y)\gcd(x,z)\gcd(y,z),\qquad
\operatorname{lcm}(x,y,z)=h_1r^2.
\]
The primitive difference-of-three-squares variables are \(U=xz/h_0,V=yz/h_0,W=xy/h_0\), giving \(t=U^2+V^2-W^2\). The old claims \(h_1=1\), \(\gcd(s,m)=1\), \(\operatorname{rad}(m)\mid r\), \(h^2\mid m\), \(Q=th^2\), and the old \(q^2\mid z\) master-tuple conclusion are withdrawn.

Full proof and corrected master-tuple scope: PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md. The original support-split note now has a warning and its invalid continuation has been removed.

****Next primary task:** combine the exact \(h_1\)-placement in §65 with the local \(q_0\)-allocation in §60 to obtain a global divisibility or contradiction. Do not assume \(h_1=1\), and do not restore the residual \(q_0^2\mid z\) claim.



## §65. One-coordinate h_1 placement in the master tuple

A further prime-by-prime comparison of the direct formulas
\[
x=v(a-b)^2,\quad y=u(m_0-n)^2,\quad A=guv=rs
\]
with the corrected one-coordinate valuation table proves
\[
h_1=h_{1,x}h_{1,y}h_{1,z},\quad
h_{1,x}=\gcd(h_1,v),\quad
h_{1,y}=\gcd(h_1,u),\quad h_{1,z}\mid d_{++},
\]
with pairwise-coprime factors. At x-only primes \(v_p(h_1)=v_p(v)\); at y-only primes \(v_p(h_1)=v_p(u)\); at z-only primes \(v_p(h_1)\le v_p(g)\). Consequently
\[
\boxed{h_1\mid guv,\qquad r s_0=\frac{guv}{h_1}.}
\]
Put
\[
s^\sharp=s_0h_{1,z}=\frac{s}{h_{1,x}h_{1,y}}.
\]
Then
\[
\boxed{s^\sharp=\gcd(s,d_{++})=\gcd(s,g_-),\qquad
q_1=\frac{d_{++}}{s^\sharp}=\gcd(r,d_{++}),\quad q_1^2\mid z.}
\]
Equivalently \(g_-=\gcd(s,g_-)\gcd(r,g_-)\), and \(\gcd(r,g)=g_+\gcd(r,g_-)\). The two gcd factors multiplying to \(g_-\) need not be coprime.
Since \(g=d_0d_{++}\), the exact r-factorization becomes
\[
\boxed{r=d_0q_1\left(\frac{u}{h_{1,y}}\right)
\left(\frac{v}{h_{1,x}}\right).}
Equivalently,
\[
\boxed{\frac{r}{\gcd(r,g)}
=\frac{u}{h_{1,y}}\frac{v}{h_{1,x}},\qquad
\gcd\!\left(\frac{u}{h_{1,y}},\frac{v}{h_{1,x}}\right)=1.}
\]
The two factors divide y and x respectively.
\]
In particular
\[
\boxed{\frac{g}{\gcd(s,g_-)}=d_0q_1\mid r,\qquad
\left(\frac{g}{\gcd(s,g_-)}\right)^2\mid m/h.}
\]
Since \(d_0=d_{--}g_+\), \(g_+=d_{+-}d_{-+}\), and \(g_-=d_{--}d_{++}\), this also gives
\[
\boxed{g_+\mid r,\qquad
\frac{g_-}{\gcd(s,g_-)}=d_{--}q_1\mid\frac{r}{g_+}.}
\]
This is the clean corrected replacement for the withdrawn \((g/s)^2\mid m\) claim. Full prime-by-prime proof is in PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md, §§5–6.

The residual \(d_{++}\)-part has the corrected support bounds \(q_0\mid z s_0\) and \(q_0^2\mid z s^2\), not \(q_0^2\mid z\). The next target is to exploit the trimmed square divisor \(g/\gcd(s,d_{++})\mid r\) together with the primitive representation \(t=U^2+V^2-W^2\) and the pairwise-coprime Peschmann factors, to obtain a global obstruction or a sharper divisibility.



## §66. User-authorized abc and Vojta assumptions; first conditional applications

The user has explicitly authorized assuming both abc over \(\mathbb Q\) and full Vojta for algebraic points over number fields. These are standing conditional axioms for this project, not unconditional proof claims. The exact scope and restrictions are in CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md; the protocol is updated in §11.

The corrected normalized equations give two primitive abc triples:
\[
(r^2-k)+k=r^2,
\]
\[
(r^2-k)+2k=r^2+k=t s_0^2.
\]
Both are pairwise coprime under \(r\) odd, \(16\mid k\), \(\gcd(r,k)=1\), \(\gcd(r,s_0)=\gcd(k,s_0)=1\), and \(\gcd(t,m)=1\). Consequently, conditional on abc,
\[
r^2\le C_\epsilon\operatorname{rad}(r(r^2-k)k)^{1+\epsilon},
\]
\[
r^2+k\le C_\epsilon\operatorname{rad}(2k(r^2-k)t s_0)^{1+\epsilon}.
\]
These are genuine conditional necessary inequalities, but no sufficiently strong upper bound on the radicals has been found. They do not eliminate the product-only branch.

A Vojta model was also identified. In weighted projective coordinates \((x:y:z:A:\kappa)\) of weights \((1,1,1,1,3)\), the equations \(F_1=\kappa^2-R=0\), \(F_2=A^2(m-\kappa)-mS=0\) have degrees \(6,5\). The polynomial \(R\) is squarefree in \(\mathbb Q[x,y,z]\), so \(F_1\) is irreducible; \(F_2\) has degree one in \(\kappa\), hence the pair is a regular sequence. The weighted projective complete intersection avoids the ambient singular vertex and adjunction gives
\[
\omega_X=\mathcal O_X(6+5-7)=\mathcal O_X(4).
\]
This is a positive canonical-class calculation for the full scheme, but the scheme is reducible: it contains the two-dimensional degenerate component \(S=0,\kappa=m\), with \(A\) free, since \(R-m^2=S(x^2y^2-x^2z^2-y^2z^2)\). The cuboid branch lies on residual component(s) with \(m-\kappa\ne0\). To use Vojta, compute their normalization and conductor, then show the resulting log-canonical divisor is big. At every actual cuboid point, the Jacobian minor in the \(A,\kappa\) columns is \(-4A\kappa(m-\kappa)\ne0\), so the branch variety is smooth there.

On the intersection with the degenerate component, the residual relation \(F_3=A^2Q-m(m+\kappa)=0\) gives \(S=0,\kappa=m,A^2Q=2m^2\). On \(z\ne0\), setting \(u=x/z,v=y/z,a=A/z\) gives \(u^2+v^2=1\), \(a^2(1-u^2v^2)=2u^2v^2\). The standard conic parameterization yields the genus-three hyperelliptic model
\[
W^2=2(t^4-2t^3+2t^2+2t+1)(t^4+2t^3+2t^2-2t+1).
\]
The quartic factors are coprime and each has discriminant \(2304\), so the degree-eight polynomial is squarefree. Faltings therefore gives finitely many rational points on this candidate intersection curve. Equality with the full conductor remains to be checked; other exceptional curves on the residual surface are uncontrolled.

**Next target:** saturate \((F_1,F_2)\) by \(m-\kappa\) (and the other cuboid-open factors as needed), identify the residual projective component(s), compute their normalization and conductor, resolve the boundary, and determine whether the resulting log-canonical divisor is big. Then apply Vojta and analyze every exceptional curve. In parallel, seek radical upper bounds for the two abc inequalities from the four master-tuple gcd factors. Full derivation and caveats are in ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md.


## §67. K3 double-cover model for the Vojta application

The product-only branch has a second, more intrinsic geometric model. The surface \(Y:\kappa^2=R\) in \(\mathbb P(1,1,1,3)\) is a double cover of \(\mathbb P^2\) branched along six lines over \(\overline{\mathbb Q}\):
\[
x\pm iy=0,\quad x\pm z=0,\quad y\pm z=0.
\]
The six lines have no triple intersection, so the fifteen pairwise intersections give fifteen \(A_1\) singularities. The minimal resolution of \(Y\) is a K3 surface.

On \(Y\), write \(S_\pm,Q_\pm\) for the components of \(S=0,Q=0\) distinguished by \(\kappa=\pm m\). The identity \((m-\kappa)(m+\kappa)=SQ\) gives
\[
\operatorname{div}(m-\kappa)=S_++Q_+,\quad
\operatorname{div}(m+\kappa)=S_-+Q_-.
\]
For \(f=mS/(m-\kappa)\), the divisor is
\[
\operatorname{div}(f)=D_m+S_--Q_+\sim2H,
\]
where \(D_m=\operatorname{div}(xyz)\) and \(H\) is the pullback of a line. Thus the odd branch divisor of the double cover \(A^2=f\) is
\[
B=D_m+S_-+Q_+\sim2(H+Q_+).
\]
The candidate double-cover line bundle \(L=H+Q_+\) is big, since \(H\) is ample on the finite double-cover model and \(Q_+\) is effective. With \(K_Y=0\), the canonical formula predicts \(K_{X'}=\rho^*(H+Q_+)\), hence a surface of general type.

The full resolution audit is recorded in §68 and ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md, §8. It identifies the three exceptional branch curves, verifies the branch divisor is SNC by local tangent directions, and proves the canonical divisor on the double-cover resolution is big. Assuming Vojta, rational points on the residual surface are therefore not Zariski dense; hypothetical cuboids lie in a proper union of curves and points. This does not eliminate them. The genus-three candidate intersection curve in §66 has finitely many rational points by Faltings and lies on the excluded degenerate boundary \(m=\kappa\); all other possible exceptional curves remain open. Full derivation is in ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md, §§7–8.


## §68. Conditional Vojta non-density reduction on a general-type surface

The branch-resolution audit is complete at the level of explicit algebraic derivation. On the minimal K3 resolution \(\widetilde Y\), the branch divisor for \(A^2=mS/(m-\kappa)\) is
\[
B'=\widetilde D_m+\widetilde S_-+\widetilde Q_+
+E_{[0:0:1]}+E_{[0:1:0]}+E_{[1:0:0]}.
\]
At the three coordinate A1 points the exceptional valuation of \(f=mS/(m-\kappa)\) is one; at the other twelve it is zero. The local tangent directions at each coordinate exceptional curve are pairwise distinct, and the remaining six branch intersections \((x=0,y=\pm z),(y=0,x=\pm z),(z=0,x=\pm iy)\) are transverse. Thus \(B'\) is SNC. The divisor calculation gives
\[
B'\sim2(H+\widetilde Q_+),
\]
where \(H^2=2\) is nef and big and \(\widetilde Q_+\) is effective. The double-cover line bundle is big, the cover has only A1 singularities, and its smooth projective resolution is a surface of general type.

**Assuming Vojta**, rational points on this surface are not Zariski dense. Every hypothetical product-only cuboid gives a rational point on its smooth open, so all such cuboids lie in a proper algebraic subset, a finite union of curves and points. This is a substantial conditional reduction, not nonexistence.

The exact local checks were executed in SymPy using verify_vojta_k3_double_cover.py; output: exact K3 branch-geometry checks passed; branch nodes: 15; coordinate nodes: 3. This is an audited computational cross-check, not formal verification or independent expert review.

**Next bottleneck:** classify curves on the general-type surface that could contain rational cuboid points. The candidate conductor curve from §66 has genus three and hence finitely many rational points by Faltings. The other possible curves, especially rational and elliptic curves meeting the cuboid open, are not yet controlled. The Vojta exceptional set is not effective, so do not assume it consists only of the known boundary curves.


## §69. Riemann–Hurwitz filter for Vojta exceptional curves

For an irreducible curve \(D\subset\widetilde Y\) not contained in \(B'\), let \(b(D)\) count the points on its normalization where the branch divisor has odd intersection multiplicity. The induced double cover of the normalization has, when connected and branched,
\[
g(\bar C)=2g(\bar D)-1+\frac{b(D)}2.
\]
If \(b(D)=0\), it is étale: over \(\mathbb P^1\) it splits, and over genus one it is split or genus-one étale.

Thus non-boundary rational/elliptic curves on \(\widetilde X\) can only lie over:
\[
\boxed{\text{rational }D\text{ with }b(D)=0,2,4,\quad
\text{or elliptic }D\text{ with }b(D)=0.}
\]
Every other lifted curve has genus at least two and hence finitely many rational points by Faltings. The twelve unbranched exceptional curves of \(\widetilde Y\) are over the singular boundary of the original \(Y\), which cuboid points avoid; ramification curves are also avoided by the cuboid inequalities. The next task is to classify these low-odd-intersection curves on the specific K3 surface. Full statement is in ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md, §9.


## §70. Exact audit of the six split plane lines on the K3 base

Let the six branch lines of $Y\to\mathbb P^2$ be $x\pm iy=0$, $x\pm z=0$, and $y\pm z=0$. A plane line not equal to a branch line splits in the first double cover exactly when its six intersections with these lines pair at three nodes. There are 15 perfect matchings of six labels; exact determinant checking leaves exactly six collinear triples, giving the six split lines
$$
x-y=0,\quad x+y=0,\quad y-iz=0,\quad y+iz=0,\quad x-iz=0,\quad x+iz=0.
$$
Each has two rational components on $Y_{\overline{\mathbb Q}}$.

For $f=mS/(m-\kappa)$, direct parametrization of each component gives a rational function on $\mathbb P^1$ with exactly four odd places after cancellation: two simple zeros, one finite simple pole, and a simple pole at infinity. Hence $b(D)=4$ for each component, and the second double cover has genus one. The exact formulas and six parameterizations are in [SIX_SPLIT_LINE_CURVES_K3_AUDIT_2026-12-09.md](SIX_SPLIT_LINE_CURVES_K3_AUDIT_2026-12-09.md).

None of these lines meets the cuboid open: $x=y$ and $x=-y$ contradict $x>y>0$, while the other four are not defined over $\mathbb Q$ and cannot contain a rational point with nonzero coordinates. Thus this complete split-line calculation removes one natural family of candidate exceptional curves, but does not classify nonsplit lines, higher-degree rational curves, or elliptic curves on the K3 base.

Regression script: [verify_split_line_curves.py](verify_split_line_curves.py). It was executed with exact SymPy algebra and returned: `exact split-line checks passed`, 15 perfect matchings, six collinear matchings, six split lines, and $b(D)=4$. The first draft of the script failed because of a sign-normalization expectation and then a denominator-sign mismatch; both were corrected, and the corrected script was rerun successfully. This is a regression check, not formal proof assistant verification or an independent review.


## §71. Rational coordinate-node pencil has residual branch count eight

For a cuboid, set $c=y/x\in\mathbb Q$ and $t=z/x$. Since $x>y>z>0$, $0<c<1$. The point $[x:y:z]$ lies on the rational line $y=cx$ through $P_z=[0:0:1]$. Its normalization on the K3 double plane is the genus-one curve
```
E_c: kappa^2 = (1+c^2)(1-t^2)(c^2-t^2).
```
On it, $m=ct$, $S=1+c^2-t^2$, $Q=(1+c^2)t^2-c^2$, and $m^2-kappa^2=SQ$.

The restricted function $f=mS/(m-kappa)$ has exactly eight odd places: two simple zeros over $t=0$; one odd place over each of the two roots of $S=0$; one odd place over each of the two roots of $Q=0$; and two simple poles over $t=\infty$. The complementary factors are nonzero because $c^4+c^2+1>0$ for real $c$. At the four first-cover branch points $t=\pm1,\pm c$, $f$ is a unit. The infinity chart $u=1/t$, $kappa=lambda/u^2$, gives $lambda^2=(1+c^2)(u^2-1)(c^2u^2-1)$ and a simple pole at each of the two points at infinity.

Thus $b(E_c)=8$ and the second-cover lift has genus $2\cdot1-1+8/2=5$. This proves that every fixed rational-slope fiber through $P_z$ lifts to a genus-five curve. Faltings gives finitely many rational points on each fixed fiber, but the slope $c$ varies through infinitely many rationals, so this is not global finiteness. It also does not classify horizontal exceptional curves. Full derivation: [RATIONAL_LINE_PENCIL_BRANCH_COUNT_2026-12-09.md](RATIONAL_LINE_PENCIL_BRANCH_COUNT_2026-12-09.md); regression: [verify_rational_line_pencil_branch_count.py](verify_rational_line_pencil_branch_count.py).

The exact SymPy regression was run after correcting three overly strict structural-expression comparisons to algebraic simplification checks; it returned `exact rational-pencil branch-count identities passed`. This remains an algebraic regression check, not formal proof-assistant verification.


## §72. Direct cuboid-surface genus-≤1 classification lead (future-dated; not adopted)

A web search surfaced Shuma Sato, *Curves of Genus at Most One on the Perfect Cuboid Surface*, manuscript 2612.00964v1, PDF https://hexagonmath.org/pdf/2612.00964v1 and computation repository https://github.com/aomussi/perfect-cuboid-curves/tree/v1.0.0. **The manuscript is dated 2026-12-10, one day after this handoff's project date, 2026-12-09.** Record it as a future-dated external lead; do not silently cite it as an established result or import its theorem into the proven ledger.

It claims that all geometric-genus-at-most-one irreducible curves on the original cuboid surface \(\bar S\subset\mathbb P^6\) are exactly 92: 32 boundary conics, 12 degree-four genus-one curves in \(b_k=0\), and 48 degree-four genus-one curves in \(a_j=\pm a_k\) or \(a_j=\pm ic\). The proof uses a Picard-ball quotient, a Gauss–Bonnet genus inequality, and a classification of totally geodesic curves through the seven-line plane quotient. The theorem and its proof outline are in PDF Theorem 2 / §§4–6.

If correct, the manuscript's Corollary 3 gives a much more direct route than the project's auxiliary K3: Bombieri–Lang implies nondegenerate rational points on \(\bar S\) are finite over \(\mathbb Q\). Under the standing full Vojta assumption, the standard general-type non-density consequence supplies the Bombieri–Lang input. The curve exclusion is elementary once the claimed classification is accepted: boundary conics and \(b_k=0\) are degenerate; a nondegenerate point on \(a_j=\pm a_l\) forces \(\sqrt2\in\mathbb Q\); a nondegenerate point on \(a_j=\pm ic\) forces \(i\in\mathbb Q\). This is **conditional finiteness, not nonexistence**.

Important model distinction: Sato's quotient coordinates are \((a_1^2:a_2^2:a_3^2)\) on the original seven-coordinate cuboid surface, with four weight-four lines and three weight-two diagonals. The project's K3 model \(\kappa^2=(x^2+y^2)(x^2-z^2)(y^2-z^2)\) uses product-only variables \(x=E-B,y=F-C,z=D-G\) and a different six-line arrangement. Do not conflate the two.

The manuscript names an exact computational repository and tag. Its README says `sh run_all.sh` reproduces Appendix A using Python 3 standard library, with A.5 computations serving as consistency checks rather than proof inputs. We have inspected the README, runner, `prop32/checks.py`, and `prop32/mirrors.py`; **we have not run the full script suite**. The critical independent audit tasks are: uniformization/congruence subgroup; Lemma 3.7 area identity; all local terms in Proposition 4.1; the arithmeticity of geodesic normal vectors; and the Proposition 5.3 intersection count. Full status and exact citations are in [EXTERNAL_DIRECT_SURFACE_CURVE_CLASSIFICATION_LEAD_2026-12-09.md](EXTERNAL_DIRECT_SURFACE_CURVE_CLASSIFICATION_LEAD_2026-12-09.md).


## §73. Sato manuscript provenance correction and local Gauss–Bonnet audit (2026-12-09)

**Identifier correction:** the cuboid PDF filename contains `2612.00964v1`, but this is not its arXiv identifier. The real arXiv:2612.00964 is Nathan Vander Werf's unrelated quantum-algebra paper *Generators and relations for (O_n^circ(V))*. Exact-title searches in this pass found the Sato cuboid manuscript only on Hexagon, where it is dated December 10, 2026. Treat it as a future-dated, unverified external manuscript, not an arXiv preprint or established theorem. The source repository named in it is useful for reproducibility but does not independently establish publication status.

**Independent Proposition 4.1 local-term audit:** the global constants check: Lemma 3.7 gives ((2pi)^{-1}int
u^*omega=3N), and (h=(2/3)
u^*omega) therefore has area (4pi N), so ((2pi)^{-1}int h=2N). Gauss–Bonnet and (K(h)leq-1) give (2Nleq2g-2+sumho_q). The four local estimates are:
- interior ramification: (ho_q=-kleq0);
- on (Lsetminus E): (ho_q=max(1-m,1-b_q/2)leq b_q/2), equality only for (b_q=1);
- on (Esetminus L): (ho_q=1leq a_q), equality only for (a_q=1);
- on (Ecap L): (ho_q=1leq a_q+b_q/2), strictly, since (a_q,b_qgeq1).

Summing gives (sumho_qleq(E+L/2)cdot C=2N), hence (ggeq1). The equality case forces the stated transversality, avoidance of (Ecap L), immersion away from the boundary, and total geodesy. I found no arithmetic/sign inconsistency in these local estimates. This is not a proof of the global analytic area lemma or of the ball-quotient uniformization on which it relies.

The external tagged repository README lists finite computations for the group and stabilizer data; it explicitly describes the A.5 sweeps as consistency checks not used in the proofs. There is no `prop41/` script suite. I have not run the complete `run_all.sh` in this pass.

**Current status:** local Proposition 4.1 calculation: internally audited, no error found. Uniformization, cusp/toroidal area identity, and arithmetic stabilizer classification: still not independently verified. If the claimed classification is true, the user's standing Vojta hypothesis would imply conditional finiteness of rational perfect cuboids up to scaling, not nonexistence. See `EXTERNAL_DIRECT_SURFACE_CURVE_CLASSIFICATION_LEAD_2026-12-09.md` for the complete audit and provenance references.


## §74. Cusp normalization check and remaining finiteness barrier (2026-12-09)

A further check of Sato Lemma 3.7 found a mismatch in its displayed cusp constants. From (u=exp(2pi x_e/sigma)) and (ho=-2operatorname{Re}x_e-|x_g|^2), the formulas should read
[
|dx_e|=rac{sigma}{2pi}|u|^{-1}|du|,
qquad
ho=-rac{sigma}{pi}log|u|-|v|^{2/m}.
]
The paper instead prints (2/pi) and (pi/2), respectively. Those printed constants are incompatible with the stated variable (sigma). This appears harmless for the Stokes argument: only (hoasymp|log|u||) is used to obtain (rpartial_rPhi=O(1/|log r|)), so the boundary term still vanishes. Record as a normalization correction, **not** as a fatal counterexample.

Even if the external Theorems 1 and 2 are fully correct, Vojta/Bombieri–Lang yields only finitely many nondegenerate rational points on the cuboid surface. It does not rule out isolated rational points. Standard qualitative abc/Vojta as assumed here does not automatically give an effective height bound or show that this finite set is empty. The remaining decisive target is therefore an arithmetic exclusion of isolated nondegenerate rational points (or an effective height bound plus certified exhaustive check), not another unrestricted search. No fatal gap in Lemma 3.7 or Proposition 4.1 has been established in this pass. See the external lead note for the derivation.


## §75. Remaining all-odd Kummer T-branch valuation filter (2026-12-09)

The corrected rank-two Kummer reduction leaves an all-three-odd coefficient relation with torsion target \(T=(N,0)\), characterized in part by
\[
[t_1t_2t_3]=[N],\qquad \prod_i(1-t_i)\in\mathbb Q^{\times2}.
\]
The all-odd \(O\)-target was eliminated in ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md; do not confuse it with this remaining \(T\)-target.

For \(p\mid N\), let \(e_i=v_p(t_i)\). The curve equations \(N\eta_i^2=t_i(1-t_i^2)\) show every nonzero \(e_i\) is odd. The compatibility equation \(t_1t_2+t_1t_3+t_2t_3=1\) rules out exactly two nonzero \(e_i\), since then the three summands have a unique least valuation (or all positive valuation). The Kummer condition \([t_1t_2t_3]=[N]\) says \(\sum e_i\) is odd. Therefore the exact local count is
\[
\#\{i:e_i\ne0\}\in\{1,3\}.
\]

If exactly one valuation is nonzero, say \(e_1\), then for odd \(p\) the unit parameters \(t_2,t_3\) reduce to signs. If \(e_1>0\), the compatibility equation forces the signs equal. If \(e_1<0\), it forces them opposite and the stronger condition \(v_p(t_2+t_3)\ge-e_1\).

If all three valuations are nonzero, sort \(e_1\le e_2\le e_3\). The unique-minimum argument leaves only \(e_1<e_2=e_3\) or \(e_1=e_2=e_3\). In the strict two-level case put \(a=e_1+v_p(t_2+t_3)\), \(b=2e_2\); the equation \(t_1(t_2+t_3)+t_2t_3=1\) forces either \(a=0<b\), \(a=b=0\) with noncancelling unit residues, or \(a=b<0\) with cancellation to valuation zero. The equal case requires \(e<0\) and a sum of three unit products divisible by \(p\).

At \(p=2\), the equal three-nonzero case is impossible: three odd unit products sum to an odd number, so after factoring \(2^{2e}\) the left side has valuation \(2e\ne0\), not the valuation of 1. Thus only the one-nonzero and strict two-level patterns remain at 2.

Full derivation and caveats are in ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md. This is a new exact local filter, not an elimination of the T-target. The next step is to combine the local signatures at all \(p\mid N\) with the second Kummer squareclass condition and the three curve equations. No global contradiction has been obtained.


## §76. Correction and strengthening: the all-odd T-branch has exactly one nonzero valuation (2026-12-09)

This supersedes the weaker §75 statement that one or three nonzero valuations might remain. The second Kummer square condition eliminates the three case at every prime, including 2.

For \(p\mid N\), let \(e_i=v_p(t_i)\). The curve equation implies every nonzero \(e_i\) is odd; the compatibility equation excludes exactly two nonzero valuations. The Kummer target \(T\) gives \(\sum e_i\) odd, so initially one or three are possible. If all three are nonzero, the pair-sum valuation comparison leaves only \(e_1<e_2=e_3\) or \(e_1=e_2=e_3\). Compatibility then forces an odd number of the \(e_i\) to be negative: either one or three. But \(v_p(1-t_i)=e_i\) for negative \(e_i\), and is zero for positive \(e_i\). Hence \(v_p(\prod_i(1-t_i))\) is odd, contradicting the T-target condition \(\prod_i(1-t_i)\in\mathbb Q^{\times2}\).

Therefore
\[
\boxed{\#\{i:v_p(t_i)\ne0\}=1\quad\text{for every }p\mid N.}
\]
The primes of squarefree \(N\) are partitioned into three disjoint sets according to which \(t_i\) has the odd valuation. For odd p, if the nonzero valuation is positive, the other two \(t_j\) reduce to the same sign modulo p; if it is negative, they reduce to opposite signs, with \(v_p(t_j+t_k)\ge -v_p(t_i)\).

A further symmetric consequence: multiplying the three elliptic curve equations and using \([t_1t_2t_3]=[N]\) gives \(\prod_i(1-t_i^2)\) a squareclass of 1. Since the second Kummer condition already makes \(\prod_i(1-t_i)\) a square, \(\prod_i(1+t_i)\) is also a square. Writing \(s=t_1+t_2+t_3\), \(q=t_1t_2t_3\), and the pairwise sum as 1, we obtain positive rationals \(A,B\) such that
\[
A^2=2-s-q,\quad B^2=2+s+q,\quad A^2+B^2=4.
\]
The three \(t_i\) are rational roots of \(X^3-sX^2+X-q\), and \([q]=[N]\). This is an exact symmetric reformulation, not yet a contradiction.

The complete derivation and the supersession of the earlier weaker local statement are recorded in ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md. This still does not eliminate the all-odd T-target: exactly-one-nonzero local valuations remain possible, and a global argument coupling the three disjoint prime supports is needed.


## §77. Coordinatewise squareclasses in the all-odd T-target (2026-12-09)

A further consequence of the all-odd T-target is
\[
[t_i(1-t_i^2)]=[N]=[t_1t_2t_3].
\]
Dividing by \([t_i]\) gives the three simultaneous identities
\[
\boxed{[1-t_i^2]=[t_jt_k]\quad(\{i,j,k\}=\{1,2,3\}).}
\]
Thus there are positive rationals \(\rho_i\) such that
\[
1-t_i^2=\rho_i^2t_jt_k.
\]
Using \(t_jt_k=1-t_i(t_j+t_k)\), this is
\[
\rho_i^2=\frac{1-t_i^2}{1-s t_i+t_i^2},\quad s=t_1+t_2+t_3.
\]
These coordinatewise square conditions, the prime partition \(N=N_1N_2N_3\), and the symmetric rational-circle condition \(A^2+B^2=4\) are now the exact residual arithmetic package for the all-odd T-target. No contradiction has yet been extracted from their simultaneous rational solvability. See ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md.


## §78. Markov-Hurwitz reformulation of the all-odd T residual system (2026-12-09)

Set \(v_i=(1+t_i)/(1-t_i)>1\). The compatibility equation becomes
\[
v_1v_2v_3+1=\sum_{i<j}v_iv_j+\sum_i v_i.
\]
The two Kummer product squares imply \(\prod v_i=W^2\) and \(W^2+1=Z^2\) for positive rationals \(W,Z\). Writing \(q=t_1t_2t_3=Nr^2\), the elementary symmetric sums of the \(v_i\) are
\[
\sigma_1=1+Nr^2(W^2+1),\quad
\sigma_2=W^2-Nr^2(W^2+1),\quad
\sigma_3=W^2.
\]
Thus the \(v_i>1\) must be the three rational roots of
\[
X^3-\bigl(1+Nr^2(W^2+1)\bigr)X^2
+\bigl(W^2-Nr^2(W^2+1)\bigr)X-W^2.
\]
This is an exact Markov-Hurwitz-type reformulation. The cubic surface and square product alone have rational examples; the extra hyperbola, q-squareclass, and coordinatewise square conditions are essential. No Vieta-jumping descent has been found. Full derivation in ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md, §8.


**§77 clarification:** the coordinatewise identities \([1-t_i^2]=[t_jt_k]\) are not independent extra restrictions. Since \(q=Nr^2\), they follow directly from \(N\eta_i^2=t_i(1-t_i^2)\), with \((1-t_i^2)/(t_jt_k)=(\eta_i/r)^2\). In \(v_i=(1+t_i)/(1-t_i)\) coordinates they simply restate that \(x_i=Nv_i\) lies on \(E_N\). Retain them as a convenient form, not as an additional descent condition. The detailed audit is §9 of ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md.


## §79. Scope correction and expansion across rank-two parity branches (2026-12-09)

The all-odd T exact-one valuation conclusion is **not** a theorem about every cuboid. It applies to a specific primitive rank-two Kummer relation with odd-index set \(\{1,2,3\}\) and target \(T=(N,0)\). Correction to the immediately preceding user-facing wording: the all-odd T exact-one result was already established in the earlier repository file TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md; it was not newly discovered in the preceding turn.

A new organized local audit across the rank-two parity cases is in RANK_TWO_KUMMER_ALL_PARITY_LOCAL_AUDIT_2026-12-09.md. In particular:
- two-odd T also forces, for every p|N, exactly one nonzero valuation among all three t_i, and its index lies in the odd set;
- one-odd T forces the selected t_i valuation positive; locally either it is the only nonzero valuation, or it equals a second positive valuation while the remaining coordinate has negative valuation;
- one- and two-odd O cases retain local alternatives and are not eliminated here;
- three-odd O was already excluded;
- generated rank three is outside the primitive-relation/Kummer method.

This expands the local method to more of the rank-two parity tree, but does not produce an all-cuboid valuation law.

## §80. Asiryan's fixed-N theorem: borrowed method and independent geometry audit (2026-12-09)

A full-text audit of Valery Asiryan, arXiv:2609.38650, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, confirms a much broader existing theorem: for every fixed squarefree cuboid invariant N, there are finitely many rational cuboid similarity classes with that N, with a theoretical bound exponential in rank. The set of N admitting any cuboid has relative density zero. Neither result proves nonexistence, finiteness of the total set over all N, or a global height bound.

The method applies to all positive cuboids at fixed N, not just rank two: embed their three positive points in the compatibility surface S_N⊂E_N^3; use the real angle identity θ_1+θ_2+θ_3=π to exclude positive-dimensional real abelian cosets; then use Mordell–Lang and the fact each geometric coset contains at most one positive rational point. The quantitative version uses David–Nakamaye–Philippon; the weighted density step additionally uses Smith's twist-family rank statistics.

The angle identity and the two cases of the no-coset proof were independently reconstructed in ASIRYAN_FIXED_N_FINITE_FIBER_METHOD_AUDIT_2026-12-09.md. This is a proof-architecture audit and a borrowing of established literature, not a new theorem. Future work should target emptiness of the finite fibers or a global height/parameter bound, not reprove fixed-N finiteness.


## §81. Literature sweep and the Peschmann E1 gcd bridge (2026-12-09)

A new literature-first sweep is recorded in LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md. Key reusable results:
- Peschmann arXiv:2604.28072, Theorem 2.4, proves every primitive Euler brick comes from a unique standard master tuple. Theorem 4.5 eliminates 1,072 fibers with max(m,n)≤100.
- Cipollini arXiv:2609.14526 eliminates the other 968 admissible fibers in that same bounded range; all 2,040 fibers with max(m,n)≤100 are therefore covered.
- Peschmann arXiv:2604.09328 gives the genus-three curve, its Klein-four elliptic quotient decomposition, Kummer-character obstruction, and 2-descent exclusions.
- Peschmann arXiv:2605.00573 formulates the universal exponent-one blocker as Conjecture 4.1 and the equivalent primitive sum-of-two-squares obstruction E1 as Conjecture 4.14. It is verified on 151,575 fully factored Master-Hits, not proved universally. Because the April reduction theorem covers all primitive Euler bricks, E1 for all Master-Hits would settle the full problem.
- Asiryan arXiv:2610.25319 supplies a reusable rank-one Chabauty–Coleman method on a fixed genus-two curve, including horizontal conjugate-pair handling; arXiv:2510.11768 proves the first Sharipov polynomial irreducibility conjecture; arXiv:2611.01009 excludes 54/76 factorization patterns for the third polynomial but leaves 22.
- Stoll–Testa (Math. Comp. 2026, DOI 10.1090/mcom/4238) determine the full Picard group and classify integral curves of degree at most six on the cuboid surface.
- AMRAL/PITC packages, Yelle's exploratory preprint, and the AI-assisted prime-cofactor note are catalogued as unverified/exploratory, not treated as established theorems.

New exact gcd bridge in the master tuple notation:
\[
U_1=a^2-b^2,\ V_1=2ab,\ W_1=a^2+b^2,\quad
U_2=m^2-n^2,\ V_2=2mn,\ W_2=m^2+n^2,
\]
\[
g=\gcd(U_1,U_2),\quad u=U_1/g,\quad v=U_2/g,
\]
\[
d=\gcd(W_1,V_2),\qquad e=\gcd(V_1,V_2)=2\gcd(ab,mn).
\]
Then
\[
\gcd(W_1U_2,U_1V_2)=gd,\qquad
\gcd(V_1U_2,U_1V_2)=ge.
\]
Moreover g,d,e are pairwise coprime; d is odd, d|mn, and every prime p|d satisfies p≡1 mod 4; e is even; and de|V_2.

Consequently the primitive pair for Peschmann's E1 condition is
\[
\xi=W_1v/d,\qquad \eta=uV_2/d,
\]
while the primitive pair for the master condition is
\[
\mu=V_1v/e,\qquad \nu=uV_2/e.
\]
Thus the master square is μ²+ν² square, while the perfect-cuboid square is ξ²+η² square. If both hold, then
\[
(V_1v)^2+(uV_2)^2=(eM_0)^2,\quad
(W_1v)^2+(uV_2)^2=(dD_0)^2,
\]
and subtraction gives the third Pythagorean equation
\[
(eM_0)^2+(U_1v)^2=(dD_0)^2.
\]
This is an exact three-right-triangle chain, not a contradiction. The elementary proof and a 10,000-case exact integer regression are in the literature-sweep note.

Priority is now to attack E1 using this g,d,e split, the known g=g_+g_- decomposition, and the simultaneous primitive Pythagorean parametrizations. Do not promote the exponent-one blocker from conjecture to theorem. The rank-two Kummer work remains a complementary filter, not a replacement for the master-tuple route.


### §81 continuation: crossed Pythagorean triples and the two-adic gap

With the same d,e as above, put α=W_1/d, β=V_1/e, q=uV_2/(de). Then
\[
(\xi,\eta)=(\alpha v,eq),\qquad(\mu,\nu)=(\beta v,dq),
\]
and the original first Euclid triple is (gu,eβ,dα). If both square conditions hold, the three primitive Pythagorean triples are
\[
(gu,e\beta,d\alpha),\quad(\beta v,dq,M_0),\quad(\alpha v,eq,D_0).
\]
This is the crossed-Pythagorean system recorded in the literature-sweep note.

The same gcd bridge gives an elementary derivation of the R26 two-adic separation: V_1,V_2 are both divisible by 4, and e=gcd(V_1,V_2). Since (μ,ν) is a primitive Pythagorean pair under the master condition, exactly one of μ,ν is even and its 2-adic valuation is at least 2. Since u,v are odd,
\[
|v_2(V_1)-v_2(V_2)|\ge2.
\]
As Y=vV_1 and Z=uV_2, this gives 4|Y, 4|Z and |v_2(Y)-v_2(Z)|≥2; in particular at least one even edge is divisible by 16. The result is a direct elementary consequence of the master condition and primitive Pythagorean triples, not a reliance on the AMRAL package (whose Lean files are uncompiled and whose own README says it is not a nonexistence proof).


### §82 literature-first \(p^2q\) orbit discriminant refinement

Reviewed the AMRAL 2026-11-08 seven-state paper, “Which body diagonals a perfect cuboid can have: prime powers, products of two primes, and the 22 open orbits of \(p^2q\).” Its \(p^2q\) section lists 22 open conjugation-orbits. The paper is an external preprint/frontier source, not treated as a peer-reviewed theorem. The source is registered as SRC-AMRAL-P2Q-ORBIT.

A new independent reduction closes seven of those 22 orbits. Put \(t=m/n,s=u/v\in\mathbb Q\cap(0,1)\), \(\alpha=2\arctan t,\beta=2\arctan s\), \(\xi=\tan\alpha=2t/(1-t^2)\), \(\eta=\tan\beta=2s/(1-s^2)\). Then \(\xi,\eta\in\mathbb Q_{>0}\) and \(1+\xi^2=\sec^2\alpha\) is a rational square. Every seven-state Pythagorean relation is quadratic in \(\eta\); its rationality forces the discriminant to be a square.

The key genus-one curve is
\[
V^2=T^4-3T^2+1.
\]
It is birational over \(\mathbb Q\) to
\[
E:\ Y^2=X(X+1)(X+5)=X^3+6X^2+5X.
\]
The rational 2-isogenous curve is \(E':Y^2=X^3-12X^2+16X\). The 2-isogeny descent images have sizes \(|\alpha(E)|=4\), \(|\alpha(E')|=1\), so rank \(E(\mathbb Q)=0\). Since \(E\) has full rational 2-torsion and \(\#E(\mathbb F_3)=\#E(\mathbb F_7)=4\), its rational group has exactly four points. The quartic therefore has only its two affine points at \(T=0\) and its two points at infinity; no finite nonzero rational \(T\) occurs.

The other obstruction is \(3\notin\mathbb Q^2+\mathbb Q^2\). Since \(1+\xi^2\) is a square, a square discriminant containing \((3-\xi^2)(1+\xi^2)\) or \((3\xi^2-1)(1+\xi^2)\) would force \(3\) to be a sum of two rational squares.

The seven closed orbit representatives are:
- \(A+C=F\), \(A+F=C\), \(B+F=G\), via the rank-zero quartic;
- \(D+F=E\), \(C+D=G\), via \(3-\xi^2\) and, where applicable, the strict inequality \(D>E\);
- \(D+G=C\), \(D+G=E\), via \(3\xi^2-1\) and, where applicable, \(D>E\).

Both orientations under \(D\leftrightarrow E,\ F\leftrightarrow G\) have been checked. Thus 15 of the 22 remain. This is only the \(g=p^2q\) factorization slice and does not prove all \(p^2q\) body diagonals impossible.

The exact identities, quartic birational map, and finite-field counts are checked by verify_p2q_discriminant_obstructions.py; it passes 14 closure/conjugate discriminant checks and verifies all 22 frontier representatives. The hand 2-isogeny descent is in AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md. Repository status, claim ledger, dependency map, computation status, source registry, and indexes were updated. Next target: the 15 remaining discriminant classes, especially the two sextic families and the remaining quartic products. Keep the Peschmann E1 master-tuple route as the primary global target.


### §83 literature sweep and E1 gcd normalization update

A fresh literature-first sweep is recorded in \`LITERATURE_SWEEP_2026-12-09.md\`. The source registry now has 36 records and the claim database has 52 entries. New entries include:
- Asiryan's third-polynomial paper, correctly identified as arXiv:2611.10012 (the former registry ID 2611.01009 was wrong); its \(2\)-adic factorization normal form excludes 54/76 nontrivial complete-factorization degree patterns, leaving 22, but does not exclude rational roots.
- Weilun Da's unreviewed Gaussian criterion \(N(t),N(t^2-1),N(t^2+1)\in\mathbb Q^2\), a potential coordinate bridge to E1 and the product-only Gaussian formulation.
- AMRAL's 448:1073 fixed-ratio genus-two/Mordell–Weil sieve/quadratic-Chabauty claim and its bounded \(g\le10^{12}\) search; both are explicitly limited in scope. The fixed-slice proof's p-adic series/subdivision were not independently recomputed by its proof-side reviewer.
- Daiki Ando's genus-five-to-genus-two Prym/Chabauty repository; its finite integer parameter range may be useful, but its generic-rank inference from finitely many specializations is invalid as written.
- yachi's formalized quarter-triangle Kummer route, 91 finite fiber certificates, and prime-support results.
- Tou's rational-cuboid parameterization survey, Paulsen–West, Matson and Rathbun search sources.

A new elementary E1 normalization identity was derived and proved. With \(\delta=\gcd(U_1,U_2)\) and \(c=\gcd(W_1,V_2)=\gcd(W_1,2mn)=\gcd(a^2+b^2,mn)\),
\[
g_0=\gcd(W_1U_2,U_1V_2)=\delta c,\qquad \gcd(\delta,c)=1.
\]
Every prime dividing \(c\) is \(1\bmod4\). Therefore
\[
(\xi,\eta)=((W_1/c)(U_2/\delta),(U_1/\delta)(V_2/c)).
\]
The physical interpretation is \((\xi,\eta)=(d_{XY}/c,Z/c)\), the primitive legs of the space-diagonal triangle formed by one face diagonal and the opposite edge. This is a normalization/gcd refinement, not an E1 contradiction. The proof and 1,442,000-case exact regression are in \`MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md\` and \`verify_e1_gcd_factor_split.py\`.

Canonical status, dependency map, claim ledger, computation status, file catalog, README, and source/claim JSON registries were updated. The global problem remains open; E1 remains conjectural. Next work is to combine \(c\)'s \(1\bmod4\) support with the four signed master gcd factors and the product-only support split, not to claim that the gcd identity itself closes E1.


The Plick crosswalk was extended with an exact modulo-5 placement lemma: \(5\mid D\) iff at least one of the three gcds between an edge and its opposite face diagonal is divisible by 5. Thus if \(5\nmid D\), all three E1 cross-gcds are 5-units; if \(5\mid D\), at least one contains 5. The exhaustive mod-125 script checks 53 square residues and 2,113 admissible ordered squared-edge triples, and records all three E1 pair patterns. It is a local census only. The yachi Lean divisor-form equivalence was also added to the literature map:
\[
x_1^2+x_2^2=x_3^2,\qquad x_i^2+4\in\mathbb Q^2\quad(i=1,2,3).
\]
This is an exact alternative global formulation, not a new obstruction.


A deeper source-level audit of Ando's revised \`PROOF_FINAL.md\` found two explicit proof gaps, now recorded as claims L-11 and L-12. First, its §6.2 treats \(f(u)\equiv0\pmod5\) as if \(u\) were an exact rational root/Weierstrass point; this is only a valuation statement and does not exclude a square value. Its claimed \(15\mid Q\) Theorem C is therefore not proved as written. Second, §§4.1–4.2 use finitely many rank-zero specializations to infer generic rank zero, while §4.2 itself correctly warns that specialization gives only a lower bound; §16 nevertheless labels generic rank zero proven. The no-sections Theorem B depends on this invalid inference. The finite integer slice \(r=2,\ldots,500\) is logically separate and may still stand if its individual Selmer/Chabauty certificates are correct; we have not reproduced the Magma computations.


## Cross-gcd trident and product-only valuation refinement (2026-12-09)

New note: CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md; exact regression: cross_gcd_trident_census.py.

For a primitive cuboid with odd edge A, even edges B,C, face diagonals E,F,G, and space diagonal D, define
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
These three opposite-edge/face-diagonal gcds are pairwise coprime and every prime divisor is 1 mod 4. For a perfect cuboid, \(q_Aq_Bq_C\mid D\). In the Peschmann master tuple,
\[
q_A\mid g,\qquad \gcd(q_B,g)=\gcd(q_C,g)=1,
\]
and the three polynomial E1 normalization gcds are \(gq_A,gq_B,gq_C\), whose pairwise gcds are all exactly g.

The product-only variables \(x=E-B,y=F-C,z=D-G\) satisfy
\[
\gcd(x,A^2/x)=v,\quad \gcd(y,A^2/y)=u,\quad
\gcd(z,A^2/z)=q_A,
\]
with \(u,v,q_A\) pairwise coprime. Hence for every p|A at most one of x,y,z can have an intermediate valuation strictly between 0 and \(2v_p(A)\). The partial coordinate, if any, is identified by p|v, p|u, or p|q_A. This is a new synthesis of the common-odd-leg divisor form, Kantharr's product-only support split, and Peschmann's master tuple.

The exact script enumerates all primitive Euler bricks with odd edge A<=100,000, without bounding the even edges. It found 120; all passed the trident, prime-residue, q_A|g, q_B,q_C coprimality, and first two complementary-gcd tests. q_A,q_B,q_C were nontrivial in 17,20,24 cases respectively. This is a finite regression, not a proof of the theorem; the theorem is proved directly in the note.

The new literature audit also checked Solovyov's AX-136694 common-odd-leg divisor manuscript. Its f_i variables are exactly x,y,z, and its bounds overlap existing product-only consequences. Its line 159 inequality used to force the denominator Z negative is reversed: it requires f2^2>2f1^2, contrary to the paper's own f2/f1<sqrt(2). Thus its selected single-root formula is not established as written. The source is an archive preprint that explicitly disclaims peer review. This audit is recorded as L-13.

The canonical database now has 36 source records and 47 claims. The new trident and valuation results are claims M-06 and M-07.


A second independent Solovyov gap is now registered as L-14. The claimed map from the complete-splitting branch to \(E_1:y^2=X^3-X\) is incorrect: with the manuscript's own variables \(X=z^2\), \(Y=z(x_2^2-x_1^2)/2\), and \(u=x_1x_2\), the identity is \(Y^2=X^3-u^2X\), not \(X^3-X\). Since \(x_1,x_2>1\), \(u>1\); the fixed \(E_1\) rank-zero argument does not apply. The variable curve \(E_u\) is a congruent-number curve and requires separate analysis.


The trident was then cross-walked against the four signed gcd factors. Since \(p\mid d_{--}=\gcd(a-b,m_0-n)\) forces \(p\mid x,y\), while \(p\mid q_A\) forces \(p\mid z\), the primitive condition \(\gcd(x,y,z)=1\) gives
\[
\gcd(q_A,d_{--})=1,\qquad q_A\mid d_{++}d_{+-}d_{-+}.
\]
For a \(q_A\)-prime, z is the partial coordinate; the prime is either z-only, paired with a full x, or paired with a full y. This is registered as M-08 and is now part of the primary E1 priority.


## Six-gcd orthogonality and Beauville character bridge (2026-12-09)

Set \(u=\gcd(A,C)\), \(v=\gcd(A,B)\), \(e=\gcd(B,C)\), and retain \(q_A,q_B,q_C\). The six atoms \(u,v,e,q_A,q_B,q_C\) are pairwise coprime. They satisfy
\[
uvq_A\mid A,\quad veq_B\mid B,\quad ueq_C\mid C,\quad q_Aq_Bq_C\mid D.
\]
This gives a four-length incidence matrix and makes the Beauville gcd invariant a product of six disjoint prime supports.

The current yachi Lean main commit fa9f1abf44db835b54667120a3c545a7eb2c30e7 formally proves:
- \(uveq_Aq_Bq_C\) is never \(2^k m^2\);
- each of \(uvq_Bq_C,\ ueq_Aq_B,\ veq_Aq_C\) is never \(2^k m^2\), giving three pairwise-distinct Beauville square classes;
- the corresponding three diagonal-sum products are congruent numbers with local exclusions for \(p\equiv3\bmod8\) and \(2p\) with \(p\equiv5\bmod8\);
- every edge has at least three distinct prime factors, every edge has at least two odd prime factors, and the odd edge has at least three distinct odd prime factors.

These are external formalized results, source-inspected but not rebuilt in this run. The six-factor pairwise-coprime structure makes each four-factor character product a disjoint union of gcd-atom supports. At least two distinct atoms must have nontrivial odd squarefree part; if exactly two, they must lie in different pair-intersection classes \(\{u,q_B\},\{v,q_C\},\{e,q_A\}\).

The key next mathematical target is now clear: map the three distinct Beauville/congruent-number square classes into the local rank-two Kummer parity table, and see whether a primitive relation forces two of them to coincide or forces a forbidden local class. This is an open bridge, not yet a contradiction. In square-class notation their product is trivial, so they are the three nonzero elements of a two-dimensional F2-subspace of Q*/Q*²; because each atom appears in exactly two of the three four-atom subsets, at least two distinct gcd atoms must carry nontrivial odd squarefree parts.


## New crosswalk: total half-angle product square class (M-13)

A fresh synthesis of Asiryan's positive-coordinate model with the six-gcd derived-triangle decomposition proves
\[
[t_1t_2t_3]=[N],\qquad N=\operatorname{sf}(ABCD/2).
\]
For each of the three derived triangles, divide its legs by the corresponding gcd \(K_A,K_B,K_C\). The product \(K_AK_BK_C\) is the square \((uveq_Aq_Bq_C)^2\). In the first triangle the numerator \(AD/K_A\) is odd. Since the two even edges have distinct 2-adic valuations, exactly one of \(BD/K_B\), \(CD/K_C\) is even. Euclid's primitive Pythagorean parametrization says \(r/(h+s)\) has square class \([r]\) for odd numerator leg and \([r/2]\) for even numerator leg. Multiplying the three classes gives \([ABCD^3/(2K_AK_BK_C)]=[ABCD/2]\).

Consequences for rank-two Kummer bookkeeping:
- all-three-odd O target forces \(N=1\), ruled out by rank \(E_1=0\) and Asiryan's rank-at-least-two theorem; this independently recovers the already-recorded branch exclusion;
- all-three-odd T target has its product-\(t_i\) condition automatically satisfied, so only \(\prod_i(1-t_i)\) being a square remains;
- every subset product condition can be rewritten as the complementary-subset condition using total class \([N]\).

Literature comparison: Asiryan arXiv:2609.38650 §2 gives \(t_i,N\), yachi's QuarterCharacters/Beauville/CongruentCharacters files give the derived-triangle and gcd-squareclass inputs, and Peschmann/Stoll–Testa give the master/Beauville context. I searched the full Asiryan paper for \(t_1t_2t_3\) and inspected the relevant yachi files; the explicit product square-class statement and complement reformulation were not found stated there. This is a new explicit synthesis relative to those inspected sources, not an absolute-priority claim and not a cuboid exclusion. Full proof and limitations: CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md.


### Physical form of the remaining all-odd T Kummer condition

The identity
\[
1-\frac{U}{H+V}=\frac{2V}{H+U+V}
\]
on each derived right triangle gives
\[
\prod_i(1-t_i)=\frac{8A^2B^2C^2}{(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)}.
\]
Thus the all-three-odd T-target Kummer condition is equivalent to
\[
(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)=2s^2.
\]
For primitive Euclid parameters \((m_i,n_i)\) of the three derived triangles, each factor \(H_i+U_i+V_i\) equals \(2K_i m_i(m_i+n_i)\). Since \(K_AK_BK_C\) is square, this is equivalently
\[
\prod_i m_i(m_i+n_i)\text{ is a square}.
\]
This puts the remaining Kummer condition directly into the three-triangle Euclid parameter system. The next open question is the cross-triangle gcd pattern of the six factors \(m_i,m_i+n_i\); no pairwise coprimality across triangles is assumed.


## Handoff addendum — M-32 exact torsion valuation magnitudes (2026-12-10)

A re-audit corrected the positivity assertion in M-24. The endpoint-leader index assignment remains valid, but the selected valuation can have either sign. The exact magnitude is now proved: endpoint gap for u,v,e; endpoint sum for q_A,q_B,q_C; lone valuation for singleton A/B/C; D-only support is excluded in the all-odd rank-two T branch. See `EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md`. The signed Delta_i choice remains open and is the next local target. All affected claim, ledger, atlas, crosswalk, and index files have been updated.
