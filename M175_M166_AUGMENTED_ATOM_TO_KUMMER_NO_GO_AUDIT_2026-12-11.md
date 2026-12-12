# Cross-theorem audit: M-175 does not repair the M-166 atom-to-Kummer no-go

**Date:** 2026-12-11  
**Classification:** exact local-data no-go / cross-era false-positive audit. This is not a new M-theorem, not a claim about global realizability of either local state, and not an E1 or nonexistence result.

## 1. Pattern noticed across early and late theorem families

The early Kummer work (M-27–M-29, consolidated in M-78) records the six second-`K_4` sum forms
[
\mathbf S=(B+E,B+G,B+D,E+G,E+D,G+D)
]
and their six parity coordinates. M-166 proves that the six physical gcd-atom parities alone cannot uniformly recover these six sum parities: in singleton-(B) support all six atoms are invisible, while the (E+G) sum can carry an independent bit (eta_B).

A later cross-network theorem, M-175, adds a global quotient
[
\left[\frac{L_6}{\Pi_A}\right]=[NPDZ],
]
whose odd-prime parity is (1) on singleton-edge support. This appears to supply precisely the support bit missing from the atom vector.

**Question.** Does adjoining the M-175 quotient parity to the six M-77 physical-atom parities repair M-166's no-go and determine the six M-78 sum-form parities?

**Answer: no.** It distinguishes singleton-edge support from zero support, but it does not distinguish the two allowed values of the independent singleton-(B) cancellation character (eta_B).

## 2. Exact local obstruction

Work at an odd prime (p) in the M-28/M-166 all-odd rank-two Kummer-(T) local table, with singleton-(B) physical support:
[
p\mid B,\qquad p\nmid ACD.
]
M-166 records
[
v_p(u,v,e,q_A,q_B,q_C)\equiv(0,0,0,0,0,0)\pmod2,
]
but
[
v_p(\mathbf S)\equiv(0,0,0,\eta_B,0,0)\pmod2,
\qquad
\eta_B=v_p(E+G)\pmod2.
]
The local table leaves (eta_B) as a free bit; it does not establish that both values occur on a global perfect cuboid.

M-175's exact quotient table says that for every singleton-edge support prime with odd endpoint valuation,
[
v_p(L_6/\Pi_A)\equiv1\pmod2.
]
Singleton-(B) is one such support type. Crucially, this value is independent of (eta_B): changing the local cancellation bit does not change the physical support, the six atom parities, or the M-175 singleton-edge quotient parity.

Thus the two local rows admitted by the existing local data have identical augmented input
[
\big(v_p(u,v,e,q_A,q_B,q_C),\ v_p(L_6/\Pi_A)\big)
=((0,0,0,0,0,0),1),
]
but different target vectors when (eta_B) changes:
[
(0,0,0,0,0,0)\quad\hbox{or}\quad(0,0,0,1,0,0).
]
Therefore **no function at all** of the six atom parities and the M-175 quotient parity can recover the six sum parities on the full local table. In particular, no linear decoder on these seven bits exists.

This strengthens M-166's atom-only linear no-go: the M-175 quotient adds a useful support/orientation character, but it does not encode the exceptional (E+G) cancellation bit.

## 3. Why this is a real pattern, but not a global counterexample

The pattern is genuine at the level of the theorem tables:

- M-77's six-observation map is injective on the six physical atom-parity coordinates.
- M-78's Kummer observation map has a one-dimensional all-six common-twist kernel.
- M-166 identifies a separate atom-invisible singleton-(B) sum character (eta_B).
- M-175 supplies a new global squareclass quotient whose singleton-edge local parity is fixed at (1).

The last item does not close the gap in the third. It records the support stratum, not the local cancellation within (E+G).

The conclusion is deliberately limited. The local table permits (eta_B=0,1), but no claim is made that either or both values occur on a hypothetical global perfect cuboid after all global equations and Kummer conditions are imposed. A global arithmetic relation could still constrain (eta_B); it simply cannot be read off from the augmented seven-bit data considered here.

## 4. Literature check

A targeted search looked for a published local rule identifying the singleton-edge (E+G) valuation/cancellation bit with a physical gcd-atom class or with a normalized matching-leg/area quotient.

The inspected literature supplies adjacent but different structures:

- Peschmann's genus-five/master-tuple programme uses correlated elliptic Kummer images, explicit halves, and height/Kummer constraints on fibers; the inspected summary does not identify the singleton-(B) (E+G) cancellation bit with a physical atom or the M-175 quotient. See [the 968-fiber elimination paper](https://pith.science/paper/2609.14526).
- Peschmann's earlier quartic/genus-three work studies Kummer characters and squareclass obstructions for the master-tuple quartic pair, not this six-sum-form versus physical-atom/area quotient comparison. See [the quartic reduction paper](https://pith.science/paper/2604.09328).
- Colman's Gaussian-integer cuboid parametrization is relevant Gaussian prior art, but the inspected source does not give this local sum-form cancellation bridge. See [Colman, *A Perfect Cuboid in Gaussian Integers*](https://www.fq.math.ca/Scanned/32-3/colman.pdf).

No exact published answer to this cross-coordinate question was located. This is a targeted search, not an exhaustive priority search. The negative answer above is internal and elementary once the M-166 and M-175 local tables are combined.

## 5. Consequence and next precise target

The seeming repair is a **false positive**. The M-175 quotient is an additional global squareclass coordinate, but on singleton-(B) support it is constant across the unresolved (eta_B) alternatives. To go further, one needs an independent arithmetic identity controlling
[
v_p(E+G)\pmod2
]
in the singleton-(B) stratum, or a global argument proving that the (eta_B=1) local alternative cannot occur on a rational point of the genus-five curve.

A suitable next question is:

> Can the correlated halves on the four elliptic quotients impose a global restriction on the singleton-(B) character (eta_B), beyond the atom, support, and M-175 quotient data?

No E1 proof, global Selmer obstruction, perfect-cuboid construction, or nonexistence theorem follows from this audit.

## 6. Crosslinks

- M-27–M-29 / M-78: six sum-form Kummer map and common all-six kernel.
- M-77: injective six-observation physical atom decoder.
- M-166: atom-to-sum primewise linear no-go and singleton-(B) character (eta_B).
- M-175: ([L_6/\Pi_A]=[NPDZ]) and singleton-edge quotient parity.
