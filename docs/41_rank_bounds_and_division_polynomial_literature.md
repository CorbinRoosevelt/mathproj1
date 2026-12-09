# Literature check: unconditional rank bounds and division-polynomial local heights

Date: 2026-12-08

## 1. PARI/GP ellrank really does provide an unconditional upper bound

The current PARI/GP elliptic-curves manual documents

  ellrank(E, {effort = 0}, {points})

with output [r1,r2,s,L] and the unconditional inequality

  r1 <= rank E(Q) <= r2.

The technical description says the algorithm computes the 2-Selmer rank C,
the rank T of E[2], and the even rank s of Sha[2]/2Sha[4], then sets
r2 = C - T - s. The documented inequality r2 >= rank E(Q) is unconditional.
BSD is mentioned only as a separate optional method for determining the
actual rank when the 2-descent interval does not close.

Sources:
- PARI/GP manual, Elliptic Curves, ellrank:
  https://pari.math.u-bordeaux1.fr/dochtml/html/Elliptic_curves.html
- PARI/GP 2.17.1 User's Guide, section 3.15.72:
  https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.17.1/users.pdf
- PARI source documentation, version 2.19.0:
  https://sources.debian.org/src/pari/2.19.0-1/src/functions/elliptic_curves/ellrank

Audit consequence: inspect every saved transcript and verify that the claimed
upper bound is the SECOND returned entry r2, not r1 or the list length. Verify
that the point list has the required number of independent non-torsion points.
If r2 equals that number, the rank is pinned down without BSD, GRH, or Sha
finiteness. The effort parameter controls point search; it is not a conjectural
rank input.

This resolves a key concern in the supplied architecture: PARI ellrank is a
credible unconditional rank-upper-bound source when its upper-bound component
is used correctly.

## 2. Magma cross-check needs exact routine provenance

The Magma Handbook for elliptic curves over Q lists distinct mechanisms:
ordinary rank bounds, 2-descent, and higher 2-power isogeny descent. The
release notes explain that rational-curve rank routines may combine descent
methods with analytic rank and Heegner methods when appropriate. Therefore a
statement that "Magma confirms the bounds" is not by itself enough to establish
unconditionality.

For the claimed independent Magma audit, inspect the exact called intrinsic,
all options, proof settings, and transcript. In particular, establish that the
reported upper bound is from the rational 2-isogeny descent computation and
not an analytic-rank/BSD branch. A proof.all(true) setting and proven
factorization are useful only when tied to the exact operations whose
certificates depend on them.

References:
- Magma Handbook, elliptic curves over Q and number fields:
  https://magma.maths.usyd.edu.au/magma/handbook/elliptic_curves_over_q_and_number_fields
- Magma 2.21 release notes (descent machinery and optional analytic methods):
  https://magma.maths.usyd.edu.au/magma/releasenotes/2/21/

## 3. Division-polynomial local-height identity: source checked

Naskręcki and Verzobio, "Common valuations of division polynomials",
Proceedings of the Royal Society of Edinburgh A 155 (2025), 1646-1660,
DOI 10.1017/prm.2024.7, define

  k_{v,n}(P) = min(v(psi_n(P)^2), v(phi_n(P))).

Their Theorem 1.1 gives an exact formula for this cancellation exponent in
terms of the local intersection/correction data. Their preliminary identities
include x(nP)=phi_n(P)/psi_n(P)^2, and Remark 2.6 explicitly covers nP=O
under the convention v(O)=infinity. Their Lemma 3.1 records that the Neron
local height is constant on a fixed component of the special fiber.

Sources:
- https://doi.org/10.1017/prm.2024.7
- Full paper PDF:
  https://www.cambridge.org/core/services/aop-cambridge-core/content/view/69F41BF04CC012D5B264F7CD9BEA45C4/S0308210524000076a.pdf

Audit consequence: this is the right literature source for the division
polynomial cancellation and component-constancy ingredients in the claimed
Omega computation. It does not, on its own, validate the package's chosen sign
normalization, raw-to-minimal scale conversion, component correction gamma,
or its implementation for all selected primes. Those still require checking
against the actual formulas and code.

## 4. Status

The unconditional PARI rank-upper-bound premise is supported by the software's
documented algorithm, subject to checking the saved output fields.
The Magma independence claim and the package-specific local-height/Omega
implementation remain unverified until their exact transcripts and source are
available. No one of the eight terminal exclusions is certified by this
literature check alone.
