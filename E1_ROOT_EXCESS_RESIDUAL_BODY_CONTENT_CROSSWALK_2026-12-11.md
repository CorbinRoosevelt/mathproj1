# E1 square-root excess and the residual body-content threshold

**Date:** 2026-12-11  
**Type:** cross-theorem derivation and proof-boundary audit.  
**Status:** exact for the (q_B,q_C) atoms; exact identification of the (q_A) blind spot. No new M-number, no E1 proof, and no perfect-cuboid nonexistence result.

## 1. Question

The six-hypotenuse / 36-pair gcd-energy crosswalk isolates
[
T/Delta,qquad Delta=gcd(Q,T),quad Q=q_Aq_Bq_C,quad T=D/Q.
]
M-141 and M-147 allocate physical diagonal-atom prime powers to the two coprime E1 roots
[
R/H=r_+^2,qquad L/H=r_-^2,qquad H=q_Bq_C.
]
This suggests the question:

> **Does the residual exponent (v_p(T/Delta)) measure excess (p)-adic valuation in the E1 root that receives the physical atom, beyond the exponent already present in that atom? Does this hold for all three atoms?**

The answer is **yes for (q_B,q_C)**, with an exact formula; **not as stated for (q_A)**, because its root allocation has a different baseline and the aggregate gcd records all of (q_A).

## 2. Exact result on the (q_B,q_C) atoms

Let (Xin{B,C}), let (pmid q_X), and put
[
x=v_p(q_X),qquad d=v_p(D).
]
Pairwise coprimality of the six physical atoms gives (p
mid g) and (p
mid q_Y) for (Y
e X). M-141 gives
[
v_p(r_+r_-)=v_p(S/H)=d-x.
	ag{1}
]
Since (gcd(r_+,r_-)=1), exactly one root contains (p). Call it (r_{epsilon(p)}). Then
[
v_p(r_{epsilon(p)})=d-x,qquad
v_p(r_{-epsilon(p)})=0.
	ag{2}
]
M-141 also gives
[
v_p(Delta_X)=v_p(gcd(q_X,T))=min(x,d-x).
	ag{3}
]
The (p)-exponent in the residual (T/Delta) is therefore
[
egin{aligned}
v_p(T/Delta)
&=d-x-min(x,d-x)\
&=max(d-2x,0)\
&=maxigl(v_p(r_{epsilon(p)})-v_p(q_X),0igr).
end{aligned}
	ag{4}
]
This proves the exact **E1-root excess formula**
[
oxed{
v_p(T/Delta)=
max{v_p(r_{epsilon(p)})-v_p(q_X),0},
quad pmid q_X, X=B,C.
}
	ag{5}
]

There are three regimes:

- (dle x): (T) has no (p)-content, and neither does the residual.
- (x<dle2x): the root contains exponent (d-xle x), so it does not exceed the atom; (p) is in (T) but disappears from (T/Delta).
- (d>2x): the root contains the full atom exponent (x) plus an excess (d-2x); precisely this excess survives in (T/Delta).

The side (epsilon(p)) is determined by the E1 root allocation in M-141 (and, on its Smith-resonance subset, by the M-54 orientation selector). The formula does not require knowing which side in advance.

## 3. Why (q_A) is different

M-147 gives
[
gcd(q_A,r_-)=q_A^{++},qquad
gcd(q_A,r_+)=q_A^{+-}q_A^{-+},
]
where
[
q_A=q_A^{++}q_A^{+-}q_A^{-+}.
]
Thus every prime power of (q_A) is allocated to one E1 root according to its signed Gaussian channel. But M-147 also gives
[
gcd(q_A,r_+r_-)=q_A,
	ag{6}
]
whereas the (q_B,q_C) root gcds are only (Delta_B,Delta_C).

For (pmid q_A), with (x=v_p(q_A)), the residual exponent is still
[
v_p(T/Delta)=max(d-2x,0)
]
on a D-leading diagonal atom. However, (6) only says that the receiving root has valuation at least (x); it does not give its exact valuation. In fact,
[
r_+r_-=gq_AT,
]
so the total root valuation also contains the signed master-gcd contribution (v_p(g)). The current M-147 allocation records which root receives (q_A), but does not separate the part of that root valuation attributable to (T) from the part attributable to (g).

Therefore the formula (5) has **not** been proved for (q_A). It would be incorrect to assert that the residual (q_A)-exponent is simply the root valuation minus (x). A further signed-channel valuation identity would be needed to subtract the (g)-contribution and isolate the (T)-contribution.

This is the precise asymmetry: M-141 measures (q_B,q_C) against (S/H) with (p
mid g), while M-147 places (q_A) inside (g) and its signed factors.

## 4. What this says about E1—and what it does not

The residual squareclass from the six-versus-nine network comparison has a direct E1 interpretation on two of the three diagonal atoms:

- on (q_B,q_C), it is the positive excess of the unique E1 root valuation over the physical atom valuation;
- on (q_A), the existing theorem records root placement but not the excess after separating the master-gcd contribution.

This is a genuine compatibility identity. It is not yet a contradiction. In particular, the condition (d>2x) merely says that the receiving E1 root is more highly divisible by (p) than the (q_B) or (q_C) atom. The current square-root allocation theorem permits that situation; it does not rule it out.

Nor does a squareclass identity force the individual exponents in (T/Delta) to be even. To prove E1 from this route one would need an additional global relation forcing even valuation of the root-excess product (and resolving the (q_A) signed-channel contribution), or a global master-tuple argument excluding the excess pattern.

## 5. Literature check

The targeted search looked for a published identity connecting the normalized body-content quotient (T/gcd(Q,T)) to the excess valuation of one of the two coprime Brahmagupta square roots over a physical diagonal atom.

Peschmann's *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* gives the master-tuple norm, the two Brahmagupta factors, and Gaussian prime-exponent asymmetry; it also formulates the universal exponent-one blocker as a conjecture and reports bounded computational verification. The inspected abstract and indexed source material do not state the physical-atom root-excess identity (5). [Primary source](https://arxiv.org/abs/2605.00573). `【turn918413academia28】`

Peschmann's torsion-intersection paper, arXiv:2604.28072, is the relevant source for the two signed Gaussian gcd channels and their square divisibilities; the repository's M-141/M-147 add the physical (q_X,T) allocation. No equivalent normalized residual-root-excess formula was located in the targeted search. The novelty assessment is limited to these inspected sources, not an exhaustive priority search.

**Literature answer:** no external published answer was found. The (q_B,q_C) identity is proved directly from M-141 and the residual crosswalk; the (q_A) limitation is an exact diagnosis of what M-147 does and does not provide.

## 6. Dependencies and proof boundary

- M-118 and M-125: six-hypotenuse product and 36-pair gcd-energy product.
- M-117/M-119/M-123: (T), diagonal support, and (Delta).
- M-141: (q_B,q_C) E1-root gcd allocation.
- M-147: signed-channel allocation of (q_A) and complete physical-atom/root incidence.
- The six-hypotenuse / 36-pair residual crosswalk note: ([T/Delta]).

**Proved:** (1)–(5) for (pmid q_Bq_C), and the (q_A) root-placement/blind-spot statements in §3.

**Not proved:** the analogous exact root-excess formula for (q_A); evenness of (v_p(T/Delta)); E1; or perfect-cuboid nonexistence.

The next sharply posed problem is: **can the signed (d_{++},d_{+-},d_{-+}) valuation formulas in the master tuple refine M-147 enough to separate the (q_A)-root valuation into its (g)-part and (T)-part, thereby giving a uniform three-atom root-excess formula?**
