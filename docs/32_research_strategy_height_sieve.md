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
