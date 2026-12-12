# Balanced cross-gcd correction versus secondary Euclid valuation: a false-positive audit

**Date:** 2026-12-11  
**Type:** cross-era theorem scan and exact algebraic dependency audit.  
**Status:** hand proof of the displayed squareclass formula; local parameter-profile examples; no global perfect-cuboid realization claim.

## 1. Why this question appeared in the full M-series scan

The main-branch scan was deliberately not restricted to the newest theorem family. The early layers M-75–M-79 establish the physical six-atom support, derived-triangle squareclasses, the F2 observation system, the Kummer layer, and the Gaussian/E1 channels. M-83–M-107 refine those data into valuation stars, Euclid-factor placement, and matching-leg support. M-139–M-156 then introduce the nine-hypotenuse and area networks, the 81-entry cross-gcd energy, and the balanced-prime secondary-Euclid sign transfer. M-164 and M-171 make the balanced state visible in still more networks.

One seam looked potentially stronger than the individual theorems state:

- M-156 says a balanced prime on either ordinary atom incident to the odd edge A (the \(v,x_E\) or symmetric \(u,x_F\) stratum) is carried to exactly one of the secondary Euclid factors \(r'-s'\) and \(r'+s'\), with valuation exactly \(c\); the sign selects which factor. The third balanced atom \(e,x_G\) is not in this secondary pair because \((r'-s')(r'+s')=A/q_A\) and \(p\nmid A\) there.
- M-171 says the same prime contributes an extra exponent
  \[
  e_{\mathcal B}(p)=12\min(c,\alpha)+3\min(2c,\alpha)
  \]
  to the 81-entry area–hypotenuse gcd correction, where \(\alpha\) is its valuation in the corresponding normalized face hypotenuse.
- M-164 says the displayed \(v,x_E\) balanced prime is absent from both E1 Brahmagupta roots, but present in one secondary Euclid factor and in three primitive hypotenuses. The E1-root blindness extends to the full balanced set; the secondary-factor visibility does not extend to \(e,x_G\).

This suggests the question:

> **Question.** Is the squareclass of M-171's balanced correction factor \(\mathcal B\) determined by the M-156 secondary Euclid factor (or by its sign selector)? In other words, does the prime-power transfer to one of \(r'\pm s'\) already encode the parity of its contribution to the 81-entry cross-gcd energy?

**Answer:** the proposed identification is not a consequence of the stated local theorems. The secondary factor valuation is \(c\), while the correction parity depends on the overlap valuation \(\alpha\), with a threshold at \(2c\). Moreover, M-154's local roots can be independently sign-changed, so the local sign \(\eta\) can be normalized to the same value in the two profiles below. Thus neither the secondary magnitude nor the local sign selector forces the correction parity. A relation on *positive global integer roots* could still synchronize them on genuine perfect cuboids; none of the scanned theorems proves or disproves that stronger global possibility.

## 2. Exact calculation

For a balanced prime, write
\[
c=v_p(v)>0,\qquad \alpha=v_p(x_E)>0
\]
in the \(p\mid v,x_E\) case; the \(u,x_F\) case follows by swapping the two primitive Euclid pairs. The \(e,x_G\) case is not part of M-156's secondary pair, since \(p\nmid A/q_A\). M-156 identifies \(c=v_p(U_2)\) and \(\alpha=v_p(W_1)\) in the displayed master-tuple orientation.

M-171's correction exponent is
\[
e_{\mathcal B}(p)=12\min(c,\alpha)+3\min(2c,\alpha).
\]
The first summand is even, so
\[
\boxed{v_p(\mathcal B)\equiv\min(2c,\alpha)\pmod 2.}
\]
Equivalently,
\[
\boxed{
p\text{ contributes to }\operatorname{sf}(\mathcal B)
\iff \alpha<2c\text{ and }\alpha\text{ is odd}.
}
\tag{1}
\]

By contrast, M-156 proves, for the two A-incident balanced strata, conditional on the global primitive secondary Pythagorean triple existing, that exactly one of \(r'-s'\) and \(r'+s'\) has valuation \(c\), and the other is a \(p\)-unit:
\[
\boxed{\{v_p(r'-s'),v_p(r'+s')\}=\{c,0\}.}
\]
The sign \(\eta\) selects which factor has valuation \(c\). M-154 defines \(\eta=\delta\epsilon\) from the two local root signs, but gives no formula tying it to \(\alpha\). Since either local square root may be replaced by its negative, \(\eta\) is not a canonical local invariant; fixing \(\eta\) does not constrain \(\alpha\) in the local solubility theorem.

Thus the two outputs use different data:
\[
\text{secondary Euclid magnitude}=c,\qquad
\text{cross-gcd correction parity}=\min(2c,\alpha)\bmod2.
\]
There is no algebraic identity equating them.

## 3. A fixed-\(c\) profile check

Take the second primitive Euclid pair \((m,n)=(3,2)\), so
\[
(U_2,V_2,W_2)=(5,12,13),\qquad v_5(U_2)=1.
\]
Two admissible first primitive Euclid pairs give different \(W_1\)-valuations while preserving the balanced-prime hypotheses \(5\mid U_2W_1\) and \(5\nmid U_1V_1V_2\):

| \((a,b)\) | \((U_1,V_1,W_1)\) | \(c=v_5(U_2)\) | \(\alpha=v_5(W_1)\) | \(v_5(\mathcal B)\) |
|---|---|---:|---:|---:|
| \((3,1)\) | \((8,6,10)\) | 1 | 1 | \(12+3=15\), odd |
| \((7,24)\) | \((-527,336,625)\) | 1 | 4 | \(12+6=18\), even |

Both pairs are coprime and of opposite parity. In both rows, \(5\nmid U_1V_1V_2\). Hence the balanced local square-solubility theorem M-154 applies. The two profiles have the same \(c=1\), so if completed to a global cuboid the M-156 secondary factor would carry \(5^1\) in one of its two signs in either case; nevertheless the M-171 correction has opposite squareclass parity. M-154 supplies local roots in both cases. By changing the sign of one local root if necessary, the local selector \(\eta\) can be made the same in both cases. Thus even the local signed-root datum does not force the correction parity.

**Scope of this check:** these are primitive Euclid-parameter profiles satisfying the balanced local hypotheses, not Master-Hits certified to have both required *global integer* square roots, and certainly not perfect cuboids. They disprove a formal/local deduction of the correction parity from the secondary valuation \(c\), even after fixing the freely choosable local sign \(\eta\). They do not disprove a possible extra relation among the *positive global integer roots* on the globally realizable perfect-cuboid locus.

## 4. What the existing theorems do and do not synchronize

The full cross-era comparison gives the following division of labor:

- **M-153:** proves that the ordinary atom / normalized-face-hypotenuse overlap can occur in an Euler brick; it identifies the missing support case in the original 81-entry argument.
- **M-154:** proves both relevant square radicands are locally soluble over \(\mathbb Z_p\) at such a balanced prime, and gives the signed-root congruence. It therefore blocks a one-prime local contradiction.
- **M-156:** transfers the signed-root selector to exactly one secondary Euclid factor \(r'\pm s'\), with full valuation \(c\), on the two A-incident balanced atoms \(v,x_E\) and \(u,x_F\); the balanced \(e,x_G\) atom is absent from this secondary pair.
- **M-164:** places the prime in one normalized matching leg and exactly three primitive hypotenuses; it is invisible to \(N_{\rm odd}\) and absent from both E1 roots.
- **M-171:** computes the 81-entry correction, whose squareclass depends on (1).
- **M-172/M-173:** concern the eighteen-triangle aggregate and the six-leg/eighteen-network quotient on their stated support domains; they do not add a relation between \(\alpha\) and the M-156 sign.

The apparent bridge fails at a precise point: M-156 records which *signed factor* contains \(p^c\), whereas M-171 counts gcd overlap against the normalized face hypotenuse and so needs \(\alpha\). The local secondary sign is not a substitute for that overlap magnitude. This does not rule out a global relation involving positivity and integrality of the roots.

This is also consistent with the early M-75–M-79 architecture: physical atom support, F2 squareclass observations, Kummer sum-edge observations, and Gaussian/E1 channels are distinct coordinate systems. The early decoder and Kummer maps do not by themselves lift support bits to all endpoint valuation magnitudes. The later balanced-prime results are a concrete instance of that limitation, not a contradiction to the early support theorems.

## 5. Literature search

The search targeted the exact connection between (i) balanced ordinary-atom / normalized-hypotenuse overlap, (ii) the signed secondary Euclid factors in the master/space-diagonal Pythagorean triple, and (iii) squareclasses of products of gcds among primitive triangle areas and hypotenuses.

Relevant inspected sources provide adjacent ingredients:

- René Peschmann, [*Exponent-one blockers and a Mordell-Weil construction of Euler bricks*](https://arxiv.org/abs/2605.00573), gives the master-tuple norm, the simultaneous space-diagonal square condition, and the exponent-one blocker programme. Its p-adic norm results are relevant background, but the inspected paper does not state the M-156 secondary-factor / M-171 cross-gcd correction relation.
- The AMRAL [body-diagonal factorization programme](https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/) studies Gaussian-prime support and common-hypotenuse constraints. The inspected summary does not contain this balanced ordinary-atom correction or its secondary-Euclid comparison.
- Colman, [*A Perfect Cuboid in Gaussian Integers*](https://www.fq.math.ca/Scanned/32-3/colman.pdf), supplies Gaussian-integer cuboid parametrization background, not this nine-area/nine-hypotenuse gcd-energy correction.
- The standard primitive Pythagorean Euclid parametrization gives
  \[
  (r'^2+s'^2)\pm2r's'=(r'\pm s')^2;
  \]
  this is classical and is not claimed as new.

**Literature answer:** no equivalent statement connecting these three specific valuation channels was found in the targeted search. The formula in (1) is an internal exact deduction from M-171; the distinction from M-156 is an exact comparison of the two theorem statements. This is a focused literature check, not an exhaustive MathSciNet/zbMATH or multilingual priority search.

## 6. Final disposition and next arithmetic question

This is a **false positive as a forced local bridge**, not a dead end and not a global counterexample. The correction factor is not determined by the secondary Euclid valuation/sign using the currently established local theorems. The unresolved possibility is that the full global Master-Hit quartic or the other two body-Gaussian representations impose an additional relation on \(\alpha\).

A sharper next question is:

> **On a genuine global perfect-cuboid specialization, can the simultaneous three-body Gaussian gluing equations force a relation between \(\min(2c,\alpha)\) and the secondary factor at the two A-incident balanced atoms, while separately constraining the \(e,x_G\) correction primes that are invisible to this secondary pair?**

No such synchronization theorem is established here. In particular, this note proves neither E1 nor perfect-cuboid nonexistence, and it does not claim that either local profile in §3 occurs on a global perfect cuboid.

\(\square\)
