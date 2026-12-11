# M-143 — nine-triangle area–hypotenuse cross-gcd energy theorem

**Date:** 2026-12-11  
**Claim:** M-143  
**Status:** exact hand-proved cross-network theorem for every hypothetical primitive positive perfect cuboid with integral face and body diagonals. Candidate-new synthesis relative to the inspected literature; not an absolute priority claim. No E1 or Kummer-rank hypothesis is used.

## 1. The two nine-element networks

Let (A,B,C) be the primitive edges, (E,F,G) the face diagonals, and (D) the space diagonal:
[
E^2=A^2+B^2,quad F^2=A^2+C^2,quad
G^2=B^2+C^2,quad D^2=A^2+B^2+C^2.
]
Use the pairwise-coprime physical atoms
[
u=gcd(A,C),quad v=gcd(A,B),quad e=gcd(B,C),
]
[
q_A=gcd(A,G),quad q_B=gcd(B,F),quad q_C=gcd(C,E),
]
and put
[
Q=q_Aq_Bq_C,qquad T=D/Q.
]
The nine primitive triangles are the three face triangles, three body-diagonal triangles, and three matching-derived triangles. Their hypotenuses, in a fixed order, are
[
mathcal H_9=(F_A,F_B,F_C,H_A,H_B,H_C,h_A,h_B,h_C),
]
where
[
F_A=G/e,quad F_B=F/u,quad F_C=E/v,
qquad H_X=D/q_X,
]
[
h_A=rac{EF}{uvq_Bq_C},quad
h_B=rac{EG}{veq_Aq_C},quad
h_C=rac{FG}{ueq_Aq_B}.
]
Let (mathcal A_9=(mathcal F_{AB},mathcal F_{AC},mathcal F_{BC},
mathcal B_A,mathcal B_B,mathcal B_C,
mathcal M_A,mathcal M_B,mathcal M_C)) be their corresponding primitive integer areas:
[
egin{aligned}
mathcal F_{AB}&=AB/(2v^2),&
mathcal F_{AC}&=AC/(2u^2),&
mathcal F_{BC}&=BC/(2e^2),\
mathcal B_A&=AG/(2q_A^2),&
mathcal B_B&=BF/(2q_B^2),&
mathcal B_C&=CE/(2q_C^2),\
mathcal M_A&=ABCD/(2K_A^2),&
mathcal M_B&=ABCD/(2K_B^2),&
mathcal M_C&=ABCD/(2K_C^2),
end{aligned}
]
with (K_A=uvq_Bq_C, K_B=veq_Aq_C, K_C=ueq_Aq_B).

Define the matching common content
[
R=gcd(h_A,h_B,h_C),
]
the D-leading diagonal overlap
[
Delta=gcd(Q,T),
]
and the edge-leading diagonal overlap
[
Omega=prod_{Xin{A,B,C}}gcd!left(q_X,rac{X}{q_X}ight).
]
All are positive integers. In particular, (q_Xmid X), (Qmid D), and (Rmid Z), where
[
Z=rac{EFG}{uveQ}
]
is the M-116 matching square root and (gcd(D,Z)=1).

## 2. Theorem (M-143)

Form the product of all 81 cross-network gcds, retaining the nine positions in each network:
[
mathscr C
=prod_{i=1}^{9}prod_{j=1}^{9}
gcd(mathcal A_i,mathcal H_j).
]
Then
[
oxed{displaystyle
mathscr C=D^9,Omega^9,Delta^4,Z^3,R^4.}
	ag{1}
]
Moreover,
[
oxed{gcd(Omega,Delta)=1,qquad
gcd(OmegaDelta,ZR)=1.}
	ag{2}
]
Thus the 81-entry cross-network gcd energy separates into four arithmetically disjoint channels: the body-diagonal scale (D), the edge-leading diagonal overlap (Omega), the D-leading diagonal overlap (Delta), and the matching-side pair ((Z,R)).

This theorem is unconditional within the stated hypothetical primitive-perfect-cuboid setting. It does not prove E1, eliminate a valuation stratum, or prove nonexistence.

## 3. Primewise proof

For a prime (p), write
[
c_p=sum_{i,j}min{v_p(mathcal A_i),v_p(mathcal H_j)}.
]
This is exactly (v_p(mathscr C)). We classify all possible supports.

### 3.1 The prime 2

Every primitive Pythagorean hypotenuse is odd. Hence every (mathcal H_j) is odd and (c_2=0). The right side of (1) is also odd: (D,Q,T,Z,R,Omega,Delta) are odd in a primitive perfect cuboid.

### 3.2 Primes dividing neither D nor Z

By the nine-hypotenuse support theorem (M-139), every prime divisor of a member of (mathcal H_9) divides (DZ). Thus if (p
mid DZ), all nine hypotenuses are p-units and (c_p=0).

### 3.3 The D-side: singleton support

Suppose (pmid D), and put (d=v_p(D)). The physical six-atom support theorem says that (p) has either singleton support ({D}) or diagonal support (XD) for exactly one edge (X).

If the support is ({D}), all edges, face diagonals, and six physical gcd atoms are p-units. The three face areas and three body areas are p-units; each matching area has valuation (d). Among the nine hypotenuses, exactly (H_A,H_B,H_C) have valuation (d). Therefore precisely (3cdot3) area/hypotenuse pairs contribute (d), and
[
c_p=9d.
]
Here (p
midOmegaDelta), so this is the exponent supplied by (D^9).

### 3.4 The D-side: diagonal-atom support

Suppose the support is (AD); the other two cases follow by cyclic permutation. Write
[
a=v_p(A),qquad d=v_p(D),qquad x=min(a,d).
]
The support-parity theorem gives (a+d) odd, so (a
e d). The unequal-valuation identity (G^2=D^2-A^2) gives
[
v_p(G)=v_p(q_A)=x.
]
All other physical gcd atoms are p-units. Directly from the nine area and hypotenuse formulas, the valuation vectors in the orders fixed in §1 are
[
egin{aligned}
mathbf a_p&=(a,a,0, a-x,0,0, a+d, a+d-2x, a+d-2x),\
mathbf h_p&=(x,0,0, d-x,d,d, 0,0,0).
end{aligned}
	ag{3}
]
The cross-energy exponent is the sum of the minima of these two vectors over all 81 pairs. Only four hypotenuse coordinates are nonzero, so this is a short calculation.

If (a>d), then (x=d), and the three nonzero hypotenuse valuations are (d,d,d). Summing the nine area-coordinate minima against these three entries gives
[
c_p=9d+9min(d,a-d).
	ag{4}
]
At this prime,
[
v_p(Omega)=min(d,a-d),qquad v_p(Delta)=0.
]
Indeed (v_p(q_A)=d), (v_p(A/q_A)=a-d), and (p
mid T).

If (d>a), then (x=a). The nonzero hypotenuse valuations are (a,d-a,d,d), and the same minimum-sum calculation gives
[
c_p=9d+4min(a,d-a).
	ag{5}
]
At this prime,
[
v_p(Omega)=0,qquad v_p(Delta)=min(a,d-a),
]
because (v_p(q_A)=a) and (v_p(T)=d-a).

Equations (4) and (5) are exactly the p-adic exponents of (D^9Omega^9Delta^4). Notice that the strict valuation inequality forces the prime into exactly one of (Omega,Delta).

### 3.5 The Z-side: matching-square-root support

Now suppose (pmid Z). Since (gcd(D,Z)=1) and (Qmid D), all physical atoms and (D) are p-units. Put
[
alpha=v_p(x_E),quadeta=v_p(x_F),quadgamma=v_p(x_G),
quad z=alpha+eta+gamma.
]
M-124 gives (gcd(x_E,x_F,x_G)=1), so at least one of (alpha,eta,gamma) is zero.

The area and hypotenuse valuation vectors are
[
egin{aligned}
mathbf a_p&=(0,0,0, gamma,eta,alpha, 0,0,0),\
mathbf h_p&=(gamma,eta,alpha, 0,0,0,alpha+eta,alpha+gamma,eta+gamma).
end{aligned}
	ag{6}
]
The body-area coordinates are the only possibly nonzero area coordinates; the face and matching hypotenuse coordinates are the only possibly nonzero hypotenuse coordinates.

If exactly one of (alpha,eta,gamma) is positive, the cross-energy exponent is (3z), and
[
v_p(R)=min(alpha+eta,alpha+gamma,eta+gamma)=0.
]
If exactly two are positive, say (alpha,eta>0,gamma=0), direct summation gives
[
c_p=3(alpha+eta)+4min(alpha,eta).
]
In this case
[
v_p(Z)=alpha+eta,qquad
v_p(R)=min(alpha,eta).
]
The other two cases are cyclic. Thus in all Z-support cases
[
c_p=3v_p(Z)+4v_p(R),
	ag{7}
]
which is precisely the p-adic exponent of (Z^3R^4).

### 3.6 Completion and coprimality

The support cases above exhaust all primes that can divide a hypotenuse, and all remaining primes contribute zero. Equations (4), (5), and (7), together with the singleton-D calculation, prove (1) prime by prime.

For (2), a prime dividing (Omega) lies on a diagonal atom (q_X) with (v_p(X)>v_p(D)), whereas a prime dividing (Delta) lies on a diagonal atom with (v_p(D)>v_p(X)). Equality is excluded by the support-parity theorem. Hence (gcd(Omega,Delta)=1). Finally (OmegaDeltamid Qmid D), while (Rmid Z) and (gcd(D,Z)=1), so (gcd(OmegaDelta,ZR)=1). (square)

## 4. Why this is a cross-network theorem

M-139 classifies the prime valuations of the nine hypotenuses, and M-142 determines the common content and reduced product of the nine areas. Neither theorem computes the 81 pairwise area–hypotenuse gcds. M-143 combines their prime-support decompositions with the *individual* area valuations on diagonal-atom and matching-square-root strata.

The two diagonal correction factors have different origins and different exponents:
- (Omega) records the edge-leading case (v_p(X)>v_p(D)), where the excess edge valuation overlaps the physical atom (q_X);
- (Delta) records the D-leading case (v_p(D)>v_p(X)), where the residual body content (T) overlaps (q_X).

The matching-side term (Z^3R^4) is controlled by whether the prime divides one or two of (x_E,x_F,x_G). The exponent 4 on (R) is the same matching-overlap invariant that appears in M-140's higher gcd-energy spectrum, but here it arises from cross-gcds with the area network.

This is a structural identity, not a contradiction. It supplies a common numerical invariant for the area and hypotenuse networks and may be useful in a later E1 or descent argument, but no such implication is asserted here.

## 5. Literature and novelty boundary

The literature check searched for the exact 81-term cross-gcd product and for equivalent nine-primitive-triangle area/hypotenuse overlap laws. The inspected sources were:

- Dragan, “Notes on a Particular Class of Perfect Cuboids,” *WSEAS Transactions on Mathematics* 13 (2014), 811–819. The paper studies relations among cuboid Pythagorean triangles and a three-triangle common-hypotenuse arrangement, using Euclid parameters not assumed coprime; it does not state a nine-primitive-area by nine-primitive-hypotenuse gcd energy. Primary text: https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf.
- Plick, “A New Constraint on Perfect Cuboids,” *Integers* 17 (2017), A3. The paper proves a modulo-125 divisibility constraint and a product divisibility corollary for the seven original segment lengths; it does not form the nine primitive triangle areas/hypotenuses or their 81 cross-gcd product. Primary text: https://math.colgate.edu/~integers/r3/r3.pdf.
- AMRAL, FTR–AREA R01 (2026-11-23), develops four-triangle area coordinates and a three-face area reparametrization, while explicitly separating equivalent reformulation from a new arithmetic obstruction. Its inspected R01 text does not state the nine primitive-triangle cross-gcd identity. https://amral.evemisslab.com/en/research-packages/ftr-area/FTR_AREA_R01_20261123/.
- The AMRAL PC–GSC line and the standard Gaussian/common-hypotenuse literature concern shared-hypotenuse representations and square relations; no exact area–hypotenuse 81-gcd product was located in the inspected material. https://amral.evemisslab.com/en/research-packages/pc-gsc/.

The result is therefore a **candidate-new synthesis relative to the inspected corpus**, not an absolute priority certificate. A broader MathSciNet/zbMATH, dissertation, and multilingual search remains outstanding. The individual Pythagorean, Gaussian, support, and gcd ingredients are not claimed as new.

## 6. Dependencies, scope, and evidence

- M-75 and the six-atom support theorem: pairwise-coprime physical gcd atoms and singleton/two-vertex prime support.
- M-116: matching normalizers, (Z), (Qmid D), and (gcd(D,Z)=1).
- M-121/M-139: nine primitive hypotenuses and their complete D/Z prime-support profiles.
- M-124: (gcd(x_E,x_F,x_G)=1) and (R=gcd(h_A,h_B,h_C)).
- M-142: nine primitive area formulas and area-side normalization.
- M-140: matching common-content (R) as part of the nine-hypotenuse gcd-energy spectrum.

The proof is by exact integer valuations and is complete in the stated scope. The companion script `nine_triangle_area_hypotenuse_cross_gcd_audit.py` checks the local valuation-table arithmetic over bounded exponent ranges; it is a regression audit, not a substitute for the hand proof. No Lean formalization is claimed.

The unrestricted perfect-cuboid problem remains open. M-143 neither proves E1 nor proves nonexistence.

\square
