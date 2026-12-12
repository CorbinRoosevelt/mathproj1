# Singleton-B Kummer character: what the four correlated halves actually prove

**Date:** 2026-12-11  
**Classification:** exact local arithmetic refinement and global-obstruction boundary. This is not a new M-number, not a proof that the exceptional state occurs globally, and not an E1 or nonexistence result.

## 1. Question

Can the four correlated elliptic halves on the genus-five curve force the singleton-(B) character
[
\eta_B=v_p(E+G)\pmod2
]
to vanish, beyond the physical gcd-atom data and the M-175 quotient?

**Answer:** the four halves detect (eta_B) exactly on the admissible local image, but their incidence/Kummer compatibility does not force it to vanish. The odd state has a specific two-quotient signature, and the existing Kummer matrix admits that signature. A further global Selmer/height calculation would be needed to exclude it on rational points.

## 2. The exceptional bit is a signed edge-difference valuation

The physical face equations give
[
E^2=A^2+B^2,\
G^2=B^2+C^2,
]
hence
[
\boxed{(E+G)(E-G)=E^2-G^2=A^2-C^2=(A-C)(A+C).}
\tag{1}
]

Now take an odd prime in the singleton-(B) stratum:
[
p\mid B,\qquad p\nmid ACD.
]
Then (E,G) are (p)-adic units. If (p\mid E+G), we have (E\equiv-G\pmod p), so (E-G\equiv-2G\not\equiv0\pmod p). Therefore
[
v_p(E+G)=v_p(A^2-C^2)
=v_p(A-C)+v_p(A+C).
\tag{2}
]
Because (p) is odd and (p\nmid AC), at most one of (A-C,A+C) is divisible by (p). Thus
[
\eta_B=1
\quad\Longrightarrow\quad
p\mid B\ \,\text{and}\ \,p\mid(A-C)\text{ or }p\mid(A+C),
]
with the parity of the relevant difference valuation giving (eta_B).

More precisely, the congruence (E\equiv-G\pmod p) selects the (E+G) branch; if instead (E\equiv G\pmod p), then (E-G) is divisible and (E+G) is a unit. So the exceptional datum consists of a signed square-root branch together with the valuation of the corresponding factor of (A^2-C^2). It is not a free independent variable once the full signed coordinate data are retained.

This refines M-28's phrase “not determined by the support label”: the six gcd atoms record common divisors of pairs of physical lengths, whereas this character can be supported on a prime dividing (B) and one of the *sum/difference* factors (A\pm C), neither of which is one of those six atoms.

## 3. What the four correlated halves do with it

M-28 gives, in singleton-(B) support,
[
s_p=(0,0,0,\eta_B,0,0)
]
in the ordered six sum classes
[
(B+E,B+G,B+D,E+G,E+D,G+D).
]

The four quotient faces are
[
egin{array}{c|c}
Q_{UV}&(BE,BG,EG)\
Q_{UW}&(BE,BD,ED)\
Q_{VW}&(BG,BD,GD)\
Q_\Sigma&(EG,ED,GD).
end{array}
]
Consequently:
- if (eta_B=0), all four local Kummer vectors are trivial;
- if (eta_B=1), exactly (Q_{UV}) and (Q_\Sigma) have nontrivial Kummer vectors, each with exactly two nonzero coordinates; (Q_{UW}) and (Q_{VW}) remain trivial.

This is precisely M-30's two-face rule. M-46 proves that the stacked four-quotient Kummer map is injective on the seven admissible sparse local states
[
0,e_{BE},e_{BG},e_{BD},e_{EG},e_{ED},e_{GD}.
]
So the correlated halves **do recover** (eta_B); they do not erase it behind the ambient all-six common-twist kernel.

But this is a detector, not an exclusion. The (eta_B=1) state is one of the six explicitly admissible one-edge inputs to the M-29 Kummer incidence map. The two-face output is algebraically consistent with all four quotient formulas. The matrix identity alone supplies no contradiction and no equation forcing (eta_B=0).

## 4. Why no global Selmer conclusion follows yet

For a hypothetical rational genus-five point, the four (Q)'s are rational points on their elliptic quotients. Their Kummer classes necessarily lie in the corresponding global Kummer images, and hence in the relevant 2-Selmer groups. To rule out (eta_B=1), one would need to prove that the simultaneous two-face class
[
(Q_{UV},Q_\Sigma)\ne(0,0),\qquad
(Q_{UW},Q_{VW})=(0,0)
]
cannot arise from a common rational point on the genus-five curve, or that its required global squareclass lift violates a further relation.

The existing four-quotient incidence matrix is not that relation: it is the explicit map from the six sum classes to the four Kummer observations. Once the sum classes are specified, its output is forced. A global obstruction would need additional arithmetic input, for example:
1. an explicit computation of the simultaneous image of (J(C)(\mathbb Q)/2J(C)(\mathbb Q)) in the product of the four elliptic Kummer groups;
2. a relation among the four Selmer classes beyond the shared-point incidence identities; or
3. a uniform height/local-height inequality excluding the (eta_B=1) branch.

The literature confirms that correlated Kummer and height arguments are used on fixed master-tuple fibers, but not that a parameter-uniform restriction on this singleton-(B) character is known. Cipollini's genus-five elimination paper explicitly uses correlated halves and a height/Kummer sieve for its bounded (m\le100) fiber family, while describing genuinely uniform arithmetic beyond that range as new work. See [Cipollini, arXiv:2609.14526](https://pith.science/paper/2609.14526). Peschmann's genus-three quartic paper likewise presents a residual descent class and genus-five covering/height methods as open directions, rather than a universal singleton-(B) sign rule: [arXiv:2604.09328](https://pith.science/paper/2604.09328).

## 5. Finding

The proposed global restriction is **not obtained from the four correlated halves alone**. The strongest exact result from the present data is:

- (eta_B) is the parity of a selected factor valuation in (A^2-C^2), with the (E+G) versus (E-G) branch selecting the sign;
- (eta_B=1) has a unique sparse four-quotient signature, supported on (Q_{UV}) and (Q_\Sigma);
- M-46 makes that signature distinguishable, but does not forbid it;
- the existing literature uses deeper fiberwise Selmer/height machinery but supplies no uniform theorem forcing this character to be even.

Thus the original global question remains open, but the next target is now concrete: control the odd valuations of (A-C) or (A+C) at singleton-(B) primes in the selected (E+G) branch, using a global relation not already contained in the four-quotient incidence matrix.

No global realization of (eta_B=1), E1 proof, perfect-cuboid construction, or nonexistence theorem is claimed.

## 6. Dependencies

- M-27–M-29: explicit four elliptic halves and their Kummer incidence matrix.
- M-28: singleton-(B) local character (eta_B).
- M-30: two-face support rule.
- M-46: injectivity on the sparse local image.
- M-166: atom-to-sum primewise no-go.
- M-175: six-leg/nine-area quotient; it is constant on the two (eta_B) alternatives.
