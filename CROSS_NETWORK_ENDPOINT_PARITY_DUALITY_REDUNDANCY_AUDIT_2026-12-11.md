# Cross-network endpoint-parity duality: genuine identity, redundant information

**Date:** 2026-12-11  
**Status:** exact hand-proved cross-theorem audit. This is a recorded pattern and a novelty-control note, not a new M-number. It connects the early M-75/M-83/M-107 layer to the later M-142/M-167/M-172 layer and the M-161/M-173 quotient. No E1 or nonexistence conclusion follows.

## 1. The question found by scanning across the theorem sequence

The early physical-support results and the later triangle-network results appear to give two different endpoint-parity detectors:

- M-172 says that the eighteen-object product (nine primitive areas times nine primitive hypotenuses) has valuation parity equal to the **smaller** endpoint valuation on a two-coordinate atom.
- M-173 says that the quotient of the six normalized matching legs by that eighteen-object product has valuation parity equal to the **larger** endpoint valuation.

This suggests the question:

> **Question.** Are these genuinely independent squareclass invariants, jointly recovering two endpoint bits that were not visible in the earlier physical-atom and matching-star theorems? Or are they a redundant repackaging of the weighted valuation-leader star?

**Answer.** The complementary-parity identity is real, but the suggestion of new independent arithmetic information is a false positive. The two squareclasses do encode the smaller- and larger-endpoint parity bits on the physical support. However, M-83's weighted star already recovers the two endpoint valuations exactly, not merely modulo two. The new comparison is a useful cross-network checksum, not a stronger invariant.

## 2. Exact prime-local calculation

Write
[
\mathcal L_6=\prod_{j=1}^6 L_j,\qquad
\Pi_{18}=\left(\prod_{i=1}^9 \mathcal A_i\right)
          \left(\prod_{k=1}^9 \mathcal H_k\right),
\]
where the (L_j) are the six normalized matching-triangle legs, and (mathcal A_i,mathcal H_k) are the nine primitive triangle areas and nine primitive triangle hypotenuses. Let (N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2))).

Fix (p\mid N_{\rm odd}). The M-75 support theorem says that the physical support is either a singleton or one two-coordinate atom.

### Two-coordinate atom

Let the positive endpoint valuations be (r,s), and put
[
M=\max(r,s),\qquad m=\min(r,s).
]
Because (p\mid N_{\rm odd}), (r+s) is odd. Hence (M,m) have opposite parity.

M-172 gives
[
v_p(\Pi_{18})=6M+m\equiv m\pmod2.
]
M-107 gives
[
v_p(\mathcal L_6)=3M-m.
]
Consequently
[
v_p(\mathcal L_6/\Pi_{18})
=(3M-m)-(6M+m)
\equiv M\pmod2.
]
Thus
[
oxed{
v_p(\Pi_{18})\equiv m,\qquad
v_p(\mathcal L_6/\Pi_{18})\equiv M,\qquad
m+M\equiv1\pmod2.
}
]

### Singleton support

If the unique positive physical valuation is (t), then M-172 gives
[
v_p(\Pi_{18})=6t\equiv0\pmod2,
]
while M-107 gives (v_p(\mathcal L_6)=3t), so
[
v_p(\mathcal L_6/\Pi_{18})\equiv t\pmod2.
]
Here (t) is odd because (p\mid N_{\rm odd}).

Therefore, after projecting squareclasses to the prime coordinates supported on (N_{\rm odd}), the two factors have complementary support:
[
\boxed{
[\Pi_{18}]_{N_{\rm odd}}=[N_{\rm min}],\qquad
[\mathcal L_6/\Pi_{18}]_{N_{\rm odd}}=[N_{\rm lead}],
}
]
where (N_{\rm min}) is the product of atom-supported primes whose smaller endpoint valuation is odd, and (N_{\rm lead}) is the product of atom-supported primes whose larger endpoint valuation is odd, together with singleton-supported primes. In particular,
[
\boxed{
[\Pi_{18}]_{N_{\rm odd}}
[\mathcal L_6/\Pi_{18}]_{N_{\rm odd}}
=[N_{\rm odd}].
}
]
This last identity is exactly the M-107 odd-total-valuation law, not an additional obstruction.

## 3. Why this is redundant with the earlier weighted star

M-83's weighted valuation-leader star gives, on a two-coordinate atom, the three positive normalized-leg valuations
[
(r+s,\ |r-s|,\ |r-s|),
]
with the sum (r+s) on the leg corresponding to the supporting physical atom. These values recover the unordered pair ({r,s}) exactly:
[
\max(r,s)=\frac{(r+s)+|r-s|}{2},\qquad
\min(r,s)=\frac{(r+s)-|r-s|}{2}.
]
On singleton support M-83 gives ((t,t,t)), again recovering (t).

So M-83 contains strictly more local information than the two parity bits from M-172/M-173. M-83 also identifies the valuation-leading vertex through its star support pattern. The later squareclass pair is therefore a lossy encoding of information already present in the early weighted-star theorem.

This does not make M-172 or M-173 false or useless: they compare different global arithmetic products and provide independent formula-level checks on the area/hypotenuse network. It does mean that their endpoint-parity interpretation should not be presented as a new recovery of endpoint data beyond M-83.

## 4. Literature check

A targeted web search used combinations of “perfect cuboid,” “valuation leader,” “normalized matching legs,” “primitive triangle areas,” “hypotenuse product,” and “endpoint valuation parity.” The results located adjacent literature, but no source stating this exact six-leg/eighteen-triangle quotient or its two endpoint-parity interpretation:

- Tim S. Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), gives elementary divisibility and body-diagonal prime restrictions, not these normalized triangle-network products: https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Ivan Korec, *Lower Bounds for Perfect Rational Cuboids* (1992), treats body-diagonal prime restrictions and lower bounds, not the displayed product quotient.
- René Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573, develops the master-tuple/Gaussian framework and E1 conjecture, but the targeted search did not locate this physical-valuation-star/18-object quotient.
- The recent AMRAL common-hypotenuse work studies Gaussian-prime support and bounded body-diagonal searches, but the inspected search result does not state this quotient law.

No published answer to the exact cross-network question was found in this targeted search. The mathematical answer is supplied by the exact M-107/M-172 valuation formulas, and the redundancy verdict follows from M-83. This is not an absolute priority claim; the search was not exhaustive across MathSciNet, zbMATH, dissertations, or multilingual sources.

## 5. Record of the finding and dependencies

- **M-75:** exhaustive singleton/two-coordinate physical support.
- **M-83:** weighted valuation-leader star; exact recovery of (r,s).
- **M-107:** six normalized matching-leg valuation law.
- **M-142/M-167:** nine-area product and support/valuation profile.
- **M-139/M-163:** nine-hypotenuse product and support profile.
- **M-172:** eighteen-triangle aggregate.
- **M-161/M-173:** six-leg/eighteen-triangle quotient squareclass and leader-parity interpretation.

**Classification:** real exact cross-network identity; false positive if interpreted as a new independent endpoint invariant. No new theorem number is assigned. No cuboid construction, E1 proof, or nonexistence result is claimed.
