# 56. Applying the transition criterion to the stated chart families

Date: 2026-12-08

## Novelty gate

- **Prior art:** docs/53 records the missing row-by-row map; docs/54 proves zero-centred and p-divisible-center composition criteria; docs/55 sets the claim-provenance protocol.
- **Delta:** Apply those criteria to the chart families named in the supplied proof summary, distinguishing chart families that can inherit a bound from those requiring direct all-order estimates.
- **Value:** Turns “check all accepted charts” into a finite, explicit burden of proof. This is an audit matrix, not verification that the companion proof meets the burden.
- **Pruning:** Do not attempt numerical coefficient sampling for these chart classes; it cannot prove the all-order bound. Reopen only with the companion proof's exact expansions or chart definitions.
- **Evidence classes:** Paper-source stated for generic chart coverage; user-supplied for the detailed chart-family inventory; independently proved for the transition criteria in docs/54.

## Chart-family burden matrix

The supplied proof summary lists ordinary finite charts \(t=b+u\), branch charts \(u=y_i\), the zero chart \(t=u\), and infinity \(u=1/t\). The paper body independently says the terminal estimate is intended on every accepted chart, including branch and infinity charts, but does not print the per-chart transformations.

| Chart family | Local center/transition | Can inherit the generic bound by composition alone? | Required evidence |
|---|---|---|---|
| Zero chart | \(t=u\) | Yes, if the bound is known in the \(t\)-series at zero | Verify integral coefficients and that no extra scalar normalization worsens the bound |
| Ordinary finite, center \(b\in p^2\mathbb Z_p\) | \(t=b+u\) | Yes, same bound | Verify the center and integral translation |
| Ordinary finite, center \(b\in p\mathbb Z_p\setminus p^2\mathbb Z_p\) | \(t=b+u\) | Yes, with at most one unit of loss | Verify the center and that the available precision has one spare unit |
| Ordinary finite, unit center \(b\in\mathbb Z_p^\times\) | \(t=b+u\) | No | Direct centered expansion and all-order coefficient estimate |
| Branch chart | \(u=y_i\), with \(t\) expanded around a nonzero branch value | No, not from a series at \(t=0\) or a unit-centered ordinary chart | Direct expansion in the branch parameter, including the square-root/implicit-function coefficients and every denominator |
| Infinity chart | \(u=1/t\) | No | Direct Laurent-to-power-series expansion, including cancellation, normalization, and coefficient valuations |

### Why the branch center is nonzero in the good-reduction situation

The branch locus for \(y_i^2=t^2+d_i^2\) has \(t_0^2=-d_i^2\). At a prime where the curve has good reduction and the branch points remain distinct, \(d_i\) is a unit; hence any finite branch value \(t_0\) is nonzero modulo \(p\), and therefore a unit in the corresponding unramified residue extension. The local parameter \(u=y_i\) is not an integral zero-centered reparametrization of the original \(t\)-series: it changes the center to \(t_0\) and introduces an implicit square-root expansion. This chart must be controlled directly unless the companion proof gives a separate theorem for that transformation.

## Consequence for the current audit

The user-supplied summary says the branch square roots and nonzero denominators were checked, and that the all-order coefficient estimate is obtained from algebraic square-root series and formal logarithms. That is meaningful evidence of the intended calculation, but it does not disclose the coefficient-by-coefficient valuation argument or prove that every branch and infinity normalization preserves the claimed constant \(-4\).

Thus the remaining high-value question is now sharply stated:

> Does the companion proof establish the coefficient lower bound directly in each unit-centered ordinary chart, each branch parameter, and the infinity parameter, with the exact scalar normalization used by the corresponding \(\rho\)-series?

A “yes” requires explicit all-order lemmas or a uniform formal-series argument whose hypotheses are checked for these three families. A finite list of 64-digit or 100-digit expansions is not enough.

## Epistemic status

- **Paper-source stated:** all accepted charts, including branch and infinity charts, are claimed covered by the tail estimate.
- **User-supplied:** the chart families and claimed square-root/nonzero-denominator checks.
- **Independently proved:** zero-centered composition and the p-divisible-center translation bounds in docs/54.
- **Unresolved:** direct all-order coverage of unit-centered, branch, and infinity charts in the companion proof.
- **Not claimed:** that any chart is actually missing or that the paper's proof is invalid.
