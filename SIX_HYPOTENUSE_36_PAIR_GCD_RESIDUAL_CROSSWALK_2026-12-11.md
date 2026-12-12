# Six-hypotenuse product versus the 36-pair gcd energy: residual body-content crosswalk

**Date:** 2026-12-11  
**Type:** cross-theorem scan across the physical-atom, Gaussian activation, six-hypotenuse, and nine-hypotenuse gcd-energy families.  
**Status:** exact hand-proved identity and primewise classification. No new M-number; no E1 or perfect-cuboid nonexistence conclusion. Literature check is targeted, not exhaustive.

## 1. Pattern and question

The early physical-atom and derived-triangle results are consolidated in M-75–M-79. The later Gaussian and hypotenuse network results then produce two different global measurements of body-diagonal prime content:

- **M-118:** the product of the six primitive body/matching hypotenuses has squareclass exactly ([T]), where (T) is the common gcd of the three primitive body hypotenuses.
- **M-125:** the product of all 36 pairwise gcds among the nine primitive face/body/matching hypotenuses is ((DZ)^3R^4Delta), where (Delta=gcd(Q,T)).

This raises a question not answered merely by either theorem separately:

> **Question.** After normalizing the 36-pair gcd energy by the six-hypotenuse product and the nine-hypotenuse LCM (DZ), what part of the triple body-hypotenuse overlap remains? Does the quotient see all of (T), or only the part not already shared with the diagonal-atom content (Q)?

**Answer.** It sees exactly the residual integer (T/Delta), up to a rational square. Primewise, this is a stricter threshold than merely (pmid T): on a diagonal atom (XD) with (d=v_p(D)>x=v_p(X)), it survives only when (d>2x), with exact exponent (d-2x). Singleton-(D) primes survive with exponent (d).

## 2. Notation and source identities

Use the physical atoms and products
[
Q=q_Aq_Bq_C,qquad T=rac DQ=gcd(H_A,H_B,H_C),
]
[
Z=x_Ex_Fx_G,qquad
R=gcd(h_A,h_B,h_C),qquad
Delta=gcd(Q,T),
]
where
[
H_X=D/q_X,qquad
h_A=x_Ex_F,quad h_B=x_Ex_G,quad h_C=x_Fx_G.
]
Write
[
mathcal H_6=h_Ah_Bh_CH_AH_BH_C
]
for the product of the six primitive matching/body hypotenuses, and
[
mathfrak G_9=prod_{{U,V}subsetmathcal H_9, U
e V}gcd(U,V)
]
for the product of the 36 unordered pairwise gcds among the nine primitive face/body/matching hypotenuses.

The established inputs are:

- M-118:
[
oxed{mathcal H_6=(DZ)^2T.}	ag{1}
]
- M-125:
[
oxed{mathfrak G_9=(DZ)^3R^4Delta.}	ag{2}
]
- M-117/M-119: (T=D/Q), and the primewise support/valuation activation rules for the body hypotenuses.
- M-123: (Delta) is the product of the diagonal entries' common residual content in the face/body gcd matrix.

In particular, (Deltamid T), so (T/Delta) is a positive integer.

## 3. Exact normalized quotient

Dividing (2) by ((DZ)) times (1) gives the exact rational identity
[
oxed{
rac{mathfrak G_9}{(DZ)mathcal H_6}
=rac{R^4Delta}{T}
=rac{R^4}{T/Delta}.
}	ag{3}
]
Since (R^4) is a square, inversion does not change a squareclass, and (T/Delta) is integral,
[
oxed{
left[rac{mathfrak G_9}{(DZ)mathcal H_6}ight]
=left[rac{T}{Delta}ight]
quad	ext{in }mathbb Q_{>0}^{*}/mathbb Q_{>0}^{*2}.
}	ag{4}
]

Thus the normalized 36-pair energy does not simply repeat M-118's full triple-overlap class ([T]). The extra normalization by (DZ) removes the common LCM scale, while (Delta) removes the part of (T) already shared with (Q). What remains is precisely the residual (T/Delta).

An equivalent consistency form is
[
[mathfrak G_9]=[DZ],[mathcal H_6],[T/Delta].
]
Using ([mathcal H_6]=[T]), this reduces to the M-125 class ([DZDelta]), since ([T]^2=[1],[Delta],[T/Delta]) in the squareclass group.

## 4. Primewise classification: the (2x) threshold

Fix an odd prime (p). Write
[
d=v_p(D),quad x=v_p(X),quad
t=v_p(T),quad delta=v_p(Delta).
]
The exponent in the residual integer is
[
v_p(T/Delta)=t-delta.
]

The physical-support theorem M-75 and the body activation theorem M-117/M-119 give the exhaustive cases.

### (a) Singleton body-diagonal support

Here (pmid D) but (p
mid Q). Thus (t=d) and (delta=0), so
[
oxed{v_p(T/Delta)=d.}
]

### (b) Diagonal atom support (XD)

Here (pmid q_X) and (v_p(q_X)=min(x,d)).

- If (x>d), then (t=0), so (v_p(T/Delta)=0).
- If (d>x), then (t=d-x) and
[
delta=min{x,d-x}.
]
Therefore
[
oxed{
v_p(T/Delta)
=d-x-min(x,d-x)
=max(d-2x,0).
}	ag{5}
]

Consequently a D-leading diagonal-atom prime contributes to (T) as soon as (d>x), but contributes to (T/Delta) only if
[
oxed{d>2x.}
]
At the boundary (d=2x), the entire (T)-exponent is absorbed into (Delta). For (x<d<2x), (pmid T) but (p
mid T/Delta).

### (c) All other physical support types

For singleton edge support or an ordinary edge atom, (p
mid D), so (t=delta=0). If (p
mid D) and is outside the physical support, it also contributes zero. Thus there are no further cases.

Combining them,
[
oxed{
v_p(T/Delta)=
egin{cases}
v_p(D),&p	ext{ has singleton-}D	ext{ support},\
v_p(D)-2v_p(X),&p	ext{ has support }XD, v_p(D)>2v_p(X),\
0,&	ext{otherwise}.
end{cases}
}	ag{6}
]
This is the exact residual valuation law.

## 5. Interpretation across the theorem families

The pattern is a three-stage filtration of body-diagonal prime content:

1. **(T): triple occupancy.** By M-119, (pmid T) exactly when (pmid D) is active in all three primitive body Gaussian representations. On a diagonal atom (XD), this requires (d>x).
2. **(Delta=gcd(Q,T)): first overlap with the diagonal atom.** By M-123/M-125, its exponent on (XD) is (min(x,d-x)).
3. **(T/Delta): excess common body content.** The quotient retains only (d-2x) when positive. It detects a D-leading endpoint whose body-diagonal valuation exceeds twice the physical-edge valuation, as well as all singleton-(D) content.

The distinction matters: M-118 alone sees the full triple-overlap (T); M-125's normalized pairwise gcd energy sees the overlap correction (Delta); their cross-ratio isolates the part of the triple overlap left after the diagonal atom has been counted once. This is a real exact pattern, but it is a **derived crosswalk**, not an independent new obstruction. In particular, it does not imply (T/Delta) is square or nonsquare.

## 6. Literature check

The targeted search asked whether the perfect-cuboid literature contains the normalized comparison of (i) the product of the six primitive body/matching hypotenuses and (ii) the 36-pair gcd energy of the nine primitive hypotenuses, or an equivalent (d>2x) residual-overlap law.

The inspected sources supply adjacent components but no equivalent statement:

- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), proves that every prime factor of the primitive space diagonal is (1mod4), together with restrictions on the seven segment lengths. It does not define these six- and nine-hypotenuse gcd-energy networks. https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Korec, *Lower Bounds for Perfect Rational Cuboids* (1992), gives body-diagonal prime-factor restrictions, but the inspected theorem statements do not form the six-hypotenuse/36-pair gcd quotient. https://dml.cz/handle/10338.dmlcz/132903
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), develops Gaussian-integer parametrizations of cuboid coordinates, not this aggregate gcd-energy comparison. https://www.fq.math.ca/Scanned/32-3/colman.pdf
- The 2026 AMRAL common-hypotenuse programme studies body-diagonal Gaussian prime support and bounded exclusions, but its inspected papers do not state the quotient (3) or the residual threshold (5). https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

**Literature answer:** no equivalent published formula was found in this targeted search. The mathematical answer is supplied by the exact composition of M-118 and M-125, with M-117/M-119/M-123 supplying the primewise interpretation. This is a candidate repository-level synthesis relative to the inspected corpus, not an absolute priority claim. The general Gaussian and Pythagorean ingredients are prior art.

## 7. Scope and next question

- **Proved:** equations (3)–(6), conditional only on a hypothetical primitive perfect cuboid with integral face and body diagonals.
- **Not proved:** that (T/Delta) is a square, is nonsquare, or is nontrivial for every hypothetical cuboid.
- **Not proved:** E1, a perfect-cuboid construction, or nonexistence.
- **No new M-number:** the note is indexed as a cross-theorem audit, not an independent theorem family.

A natural next arithmetic question is whether the E1 root allocations on (q_A,q_B,q_C) (M-141/M-147/M-148) can constrain the residual (T/Delta) on the D-leading diagonal strata where (d>2x), rather than merely recording the absorbed exponent (x).
