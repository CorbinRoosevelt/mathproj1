# M-166 — the atom-to-sum squareclass map: an explicit local obstruction to a primewise homomorphism

**Date:** 2026-12-11  
**Classification:** exact negative result / coordinate-map audit. The Kummer map and the local valuation table are proved in the stated hypotheses. The conclusion rules out a primewise F2-linear map from the six atom-parity coordinates to the six sum-parity coordinates that works uniformly on the full local support table. It does not rule out a more elaborate map using endpoint valuations, unit data, or a global curve point.

## 1. The construction attempt

The second (K_4) has six positive linear forms
[
mathbf S=(B+E, B+G, B+D, E+G, E+D, G+D).
]
M-27 gives the exact four-quotient Kummer observation map
[
kappa:mathbb F_2^6longrightarrowmathbb F_2^{12},
]
obtained by applying the pairwise-sum map
[
H_3(x,y,z)=(x+y,x+z,y+z)
]
on each triangular face of the sum-(K_4). M-29 proves
[
operatorname{rank}kappa=5,qquad
kerkappa=langle(1,1,1,1,1,1)angle.
]
Thus the four elliptic Kummer images recover the six sum squareclasses only modulo one common squareclass.

The proposed source coordinates are the six physical gcd atoms
[
oldsymbolomega=(u,v,e,q_A,q_B,q_C),quad
u=(A,C), v=(A,B), e=(B,C),q_A=(A,G), q_B=(B,F), q_C=(C,E).
]
The question is whether there is a primewise F2-linear map
[
L:mathbb F_2^6_{m atoms}longrightarrow
mathbb F_2^6_{m sums}
]
such that, for every odd prime in the M-28 all-odd rank-two Kummer-(T) branch,
[
v_p(mathbf S)mod2=Lig(v_p(oldsymbolomega)mod2ig).
]

## 2. The answer: no such map works on the full local table

M-28 gives the following exact singleton-(B) row. If (p) divides (B) but none of the other physical lengths (A,C,D), then (p) divides none of the six gcd atoms:
[
v_p(oldsymbolomega)=(0,0,0,0,0,0).
]
However, the sum-parity vector is
[
v_p(mathbf S)equiv(0,0,0,eta_B,0,0)pmod2,
qquad
eta_B=v_p(E+G)mod2.
]
The five other sum valuations are even (indeed units in the singleton-(B) stratum); the exceptional (E+G) bit is not determined by the support label alone.

If (eta_B=1), then
[
L(0)=0
e(0,0,0,1,0,0),
]
contradicting linearity. Therefore:

**Theorem (primewise atom-only no-go).** No F2-linear map of the six physical atom-parity coordinates alone can reproduce all six sum-parity coordinates on the full M-28 local table if the singleton-(B), odd-(E+G) local state is admitted.

This is a precise failure mode, not an assertion that a global perfect cuboid realizes that local state. M-28 records (eta_B) as a free local bit; it does not prove global realizability of (eta_B=1) on a hypothetical perfect cuboid. Consequently this theorem rules out the proposed *uniform primewise linear decoder* at the level of the stated local data, but does not prove that no global arithmetic correspondence can exist after imposing further global conditions.

## 3. The richer local map that does exist

The M-28 table does give a deterministic map once the missing valuation information is retained. In the order
[
(BE,BG,BD,EG,ED,GD),
]
the local parity vector is:
[
egin{array}{c|c}
	ext{physical support}&v_p(mathbf S)mod2\ hline
u&(0,0,0,0,0,0)\
v&(min(v_p(A),v_p(B)),0,0,0,0,0)mod2\
e&(0,min(v_p(B),v_p(C)),0,0,0,0)mod2\
q_A&(0,0,0,0,0,min(v_p(A),v_p(D)))mod2\
q_B&(0,0,min(v_p(B),v_p(D)),0,0,0)mod2\
q_C&(0,0,0,0,min(v_p(C),v_p(D)),0)mod2\
	ext{singleton }A&(0,0,0,0,0,0)\
	ext{singleton }B&(0,0,0,eta_B,0,0)\
	ext{singleton }C&(0,0,0,0,0,0).
end{array}
]
The atom support vector tells which row is relevant, but it does not supply the minimum-valuation bits or (eta_B). This explains exactly what extra data the attempted map was missing. For the ordinary-edge and diagonal-edge rows, endpoint valuation magnitudes are required; for singleton (B), a separate sum/difference cancellation character is required.

## 4. The exact map that can be constructed: sums to Kummer images

There is a clean homomorphism in the opposite direction. Write
[
s=(s_{BE},s_{BG},s_{BD},s_{EG},s_{ED},s_{GD})^T.
]
The three pairwise quotient Kummer maps are
[
egin{aligned}
delta_{UV}&=(s_{BE}+s_{BG},s_{BE}+s_{EG},s_{BG}+s_{EG}),\
delta_{UW}&=(s_{BE}+s_{BD},s_{BE}+s_{ED},s_{BD}+s_{ED}),\
delta_{VW}&=(s_{BG}+s_{BD},s_{BG}+s_{GD},s_{BD}+s_{GD}),
end{aligned}
]
and the fourth quotient supplies the remaining (EG,ED,GD) face. This is M-27/M-29. The kernel is the common all-six twist. Thus a Kummer image determines the six sum classes up to a common factor, but the physical atom classes do not provide that factor by any primewise linear rule established in M-18–M-30.

## 5. Why the obvious global squareclass product does not repair the map

M-100 gives the legacy quarter-character product
[
[W_AW_BW_C]=[2].
]
M-160 gives
[
left[rac{Pi_{mathcal A},mathfrak G_3}
{W_AW_BW_C}ight]=[P],
qquad P=uveq_Aq_Bq_C.
]
These are exact cross-network identities, but neither identifies the common twist of the six sum forms. M-160 involves the three quarter-character products (W_A,W_B,W_C), the nine triangle areas, and the nine-hypotenuse gcd energy; it is not a formula for (prodmathbf S). Replacing the missing six-sum common twist by ([P]) would therefore be an unsupported identification.

## 6. Literature check

The targeted search found the established genus-five/Kummer framework and adjacent Gaussian-integer cuboid work, but no published primewise homomorphism from the six physical gcd atoms to the six specific half-Kummer sum forms:
- Peschmann's genus-five/master-fibre work uses correlated elliptic Kummer images and local/global height information, but the inspected source does not give this atom-to-sum map. [Peschmann, arXiv:2609.14526](https://pith.science/paper/2609.14526).
- Colman's Gaussian-integer cuboid parametrization studies Gaussian representations of the cuboid equations, not the six-sum Kummer coordinate map. [Colman, *A Perfect Cuboid in Gaussian Integers*](https://www.fq.math.ca/Scanned/32-3/colman.pdf).
- The general genus-five/Kummer descent machinery is standard context; it does not imply a homomorphism between these two distinct lists of arithmetic functions.

This is a targeted search, not an exhaustive priority search. The negative conclusion above is internal: it follows from the M-28 singleton-(B) row and linearity, not from absence in the literature.

## 7. Conclusion and the next viable lift

The attempted map cannot be built from the six atom squareclasses alone as a uniform primewise F2-linear decoder. The precise obstruction is the atom-invisible singleton-(B) character (eta_B), alongside the endpoint-minimum bits in the other nonzero rows.

The next viable object is not a six-by-six constant matrix. It is a **weighted, support-stratified map**
[
(	ext{atom support}, 	ext{endpoint valuations}, eta_B)
longmapsto v_p(mathbf S)mod2,
]
followed by the global Kummer condition on the simultaneous four-quotient image. A genuinely new obstruction would have to constrain the extra (eta_B) character globally or show that its odd value is incompatible with the global point. M-28 does not yet do that.

No E1 result, Selmer obstruction, or perfect-cuboid nonexistence claim follows.
