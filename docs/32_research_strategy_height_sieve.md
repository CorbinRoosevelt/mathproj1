# Research decision: bounded height-sieve audit versus global cuboid obstruction

**Date:** 2026-12-08  
**Decision:** continue the height-sieve audit, but cap it as a validation sprint. Do not treat it as the principal global-conjecture route.

## Why this is worth doing

The uniform p-adic tail estimate is load-bearing in the published elimination of a substantial subset of the 968 residual fibers. The paper itself says the result, combined with Peschmann's, covers the admissible fibers only in the bounded range \(m\le100\), not the unrestricted perfect-cuboid problem. Thus an audit has a concrete, falsifiable output: either independently justify the tail lemma on a representative terminal fiber, or locate a defect and identify the affected sieve cases.

The prior-art result of Naskręcki–Verzobio is genuinely relevant: it supplies exact cancellation/local-height identities for division polynomials. It does not, by itself, yield the coefficientwise bound for an analytic family \(P(T)\). The missing analytic bridge is a real mathematical question, not a matter of running more finite checks.

## Why this is not the main global route

Even a successful audit would validate a bounded theorem, not create an obstruction for arbitrary master parameters. The tail lemma is likely reusable in arithmetic geometry, but there is no established implication from proving it to excluding all possible cuboids. Therefore it should not displace work on structural, parameter-uniform obstructions.

## Time-box and stop rule

1. First obtain/reconstruct the actual derivation in proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md from the advertised companion package; do not attempt to infer its contents from the machine-generated Pith review.
2. For (38,29), write the explicit p=11,13 local chart expansions for E_UV and E_UW, with all normalizations and correction terms.
3. Independently derive the coefficient recurrence/formula and prove the valuation estimate for all N. A computation through N=50 is only a falsification test.
4. If the derivation is valid and clean, record a reusable lemma and sample proof. Then stop unless the method yields a uniform theorem relevant beyond the bounded list.
5. If a counterexample or missing hypothesis appears, map exactly which of the 52 height-sieve fibers use the affected lemma before making any claim about the 968-fiber result.
6. If the companion proof cannot be reconstructed from the accessible artifacts, do not spend the sprint reverse-engineering the entire archive. Record the access limitation and pivot to a more global structural route.

## Repository availability observation

At the current research branch head, the project repository contains the audit note and the height-method survey, but not the companion file PROOF_UNIFORM_HEIGHT_UPGRADES.md itself. The advertised 968-fiber package is a separate ZIP repository artifact. This is an access/layout fact only; it is not evidence that the companion proof is absent from that ZIP or incorrect.

## Status labels

- Conditional tail truncation arithmetic: proved.
- All-order coefficient estimate: not independently derived here.
- Uniformity over every accepted chart: open audit obligation.
- 968-fiber theorem: neither disproved nor independently certified by this audit.
- Global perfect-cuboid nonexistence: open.


## Update: preferred local-height route (Dec 8, 2026)

The exact equation (9) in Cipollini's paper shows that \(\rho\) is a difference of two elliptic local \(p\)-adic heights plus two squared elliptic logarithms. The preferred next proof attempt is now the sigma/division-polynomial normal form from Bianchi, not a generic reconstruction of the height expression from first principles.

For (38,29), the finite-field hypotheses have been checked completely at \(p=11,13\): the genus-five curve has good reduction; every affine residue point and its two quotient images have been enumerated; all reduction orders are 2 or 4, hence prime to \(p\). The eight points at infinity admit a separate cancellation of the two local-height singularities by the ratio of their elliptic formal parameters.

The next sprint is deliberately narrow:
1. Obtain and certify the exact normalization-aware valuations of \(\alpha_{UV},\alpha_{UW}\) at \(p=11,13\).
2. Verify the sigma/division-polynomial unit identity in the exact local-height normalization used in the package.
3. Close the infinity-chart ratio with the package's exact quotient-pair signs.
4. If these checks pass, write the all-order coefficient proof and compare it to the companion statement. If any fails, isolate the exact failed scalar or chart rather than widening the project.

The finite/branch disk work is no longer a reason to inspect every branch series separately: the quotient maps are integral on the finite affine model, so the elliptic local unit pulls back integrally even at ramification points. Do not move to the other seven terminal fibers until the (38,29) scalar and infinity checks are complete. See docs/34 and docs/31.


## Further refinement: exact disk identity, not just formal-group sigma (Dec 8, 2026)

Bianchi §4.1, equation (11), provides the local-height expression on an arbitrary residue disk:
\[
\lambda_p(Q)=-\frac{2}{m^2}\log_p
\left(\frac{\sigma_p^{(\gamma)}(mQ)}{f_m(Q)}\right),
\quad m=\operatorname{ord}(\overline Q),\quad p\nmid m.
\]
The matching simple zeros make the quotient analytic throughout the disk. This is the precise theorem to invoke for finite charts; it avoids treating a point outside the formal group as if it were already in it. Our \((38,29)\) enumeration supplies \(m=2\) on all finite disks at 11, and \(m=2,4\) at 13.

The local-height summands in Cipollini's equation (9) are therefore logarithms of analytic units. The remaining terms are the explicit global rank-one corrections \(\alpha_i L_i^2\), whose sufficient scalar condition is \(v_p(\alpha_i)\ge-4\). Do not confuse the \(\gamma\) defining Bianchi's local sigma function with Cipollini's \(\alpha_i\): they arise from different parts of the height decomposition. See docs/34 §7.


## All-order estimate reduced to exact scalar checks (Dec 8, 2026)

The coefficient-growth part is now proved conditionally in docs/34 §8. The remaining arithmetic is narrowly defined:
- certify \(v_{11}(\alpha_{UV}),v_{11}(\alpha_{UW}),v_{13}(\alpha_{UV}),v_{13}(\alpha_{UW})\ge-4\) in the package's exact height/log normalization;
- verify that the cancelled sigma/division-polynomial quotients are integral units in the minimal good ordinary models;
- close the infinity sigma ratio with the exact signs.

The first item cannot be inferred merely from rank one: \(\alpha_i=h_p(G_i)/\log_p(G_i)^2\), and the p-adic valuation of the generator's logarithm matters. The package's actual generators are necessary. No more finite coefficient experiments are warranted until those exact scalars are checked; a computation to degree 50 would not replace the all-order lemma now proved.
