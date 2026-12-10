# mathproj

## GitHub configuration

To set up your new GitHub repository, follow these steps:

* Under your repository name, click **Settings**.
* In the **Actions** section of the sidebar, click "General".
* Check the box **Allow GitHub Actions to create and approve pull requests**.
* Click the **Pages** section of the settings sidebar.
* In the **Source** dropdown menu, select "GitHub Actions".

After following the steps above, you can remove this section from the README file.


## Research handoff

**Current strategic direction:** work on the global congruent-number configuration and its rank-two Kummer constraints. The rank-two relation and all seven parity patterns are audited in [RANK_TWO_PARITY_AUDIT_2026-12-09.md](RANK_TWO_PARITY_AUDIT_2026-12-09.md); the earlier formalization/quarter-abscissa context is in [RANK_TWO_KUMMER_RESEARCH_2026-12-09.md](RANK_TWO_KUMMER_RESEARCH_2026-12-09.md). The broader literature/pivot review is in [DIRECTION_REVIEW_2026-12-09.md](DIRECTION_REVIEW_2026-12-09.md). The fixed-(m,n) 2-Selmer work is a supporting branch.

A fresh primary-source literature check is in [LITERATURE_AUDIT_2026-12-09.md](LITERATURE_AUDIT_2026-12-09.md). It records the new rank-at-least-two obstruction, clarifies why it is not a complete proof, and flags a misleading search-index result.

The current mathematical research state, literature audit, explicit local Kummer-image calculations, open tasks, and retracted exploratory claims are recorded in [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md). The latest full rank-two parity audit is linked above. The external 91-fiber descent and the Kubert (E'') quotient are audited in [EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md](EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md). Start there when continuing the project.

The exploratory full-2-Selmer enumerator is [`local_2selmer_experiment.py`](local_2selmer_experiment.py); its assumptions and sample outputs are documented in the research handoff. It is not an independently verified proof certificate.


**Research status:** The initial quarantine of `local_2selmer_experiment.py` was reversed after rechecking the standard special-point Kummer formula; the original torsion triple was correctly ordered. Its outputs remain provisional pending independent Magma/Sage verification. See the latest correction at the end of [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md).

Regression checks for the exploratory descent are in [`test_local_2selmer_experiment.py`](test_local_2selmer_experiment.py) and can be run with `python -m unittest test_local_2selmer_experiment.py`. They test internal consistency only; independent Magma/Sage verification is still outstanding.


## Additional GitHub research landscape

The 2026-12-09 sweep of independent Lean, PARI/GP, SageMath, and C/C++ projects is summarized in [GITHUB_LANDSCAPE_AUDIT_2026-12-09.md](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md). The strongest new global lead is the three-parameter product-only reduction in `Kantharr/PerfectCuboidResearch`; the yachi Lean project supplies 91 finite fiber certificates and extensive prime-support/Kummer results; the weiqi-kids archive documents rank-three fibers and several important retractions. All are distinguished carefully from a complete proof.


## Broad GitHub and literature sweep

A second, broader search covered the Sharipov polynomial conjectures, prime-power local obstructions, genus-2/genus-3 coverings, and the AMRAL/fizawa research archives. New leads and explicit audit cautions are recorded in [GITHUB_LANDSCAPE_AUDIT_2026-12-09.md](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md), §§9–14, with a continuation summary in [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md), §§29–32. The strongest new formal candidate is the p^2q/p^3q space-diagonal exclusion in Rfishmio/perfect-cuboid-p2q-p3q; it still needs our independent replay and comparison with the AMRAL orbit ledgers.


## Additional archive and rank-curve leads

The expanded audit now includes the separate AMRAL PC–NTC line (64 rounds), Asiryan's 54/76 factor-pattern theorem for Sharipov's third polynomial, and the corrected Paulsen–West rank≥2 obstruction. See [GITHUB_LANDSCAPE_AUDIT_2026-12-09.md](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md), §§15–17, and [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md), §§33–34.


## Cross-branch genus-five / K4 synthesis

The master-tuple branch now records the exact identification of Cipollini's genus-five curve as the physical B-star cover, the (v,e,q_B) Gaussian-triangle interface, the second K4 of six Kummer sums, and the repeated rank-two three-bit matrix in Kummer and torsion-orientation maps: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md. The crosswalk is a structural synthesis only; the bounded 968-fiber claim and the unrestricted perfect-cuboid conjecture retain their separate scopes.


The genus-five branch now also has an exact infinity-divisor character table: six Kummer half-functions realize the weight-one/weight-two characters, and the missing triple character is the genus-two quotient supplying the last two elliptic factors. Full note and audit: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md.


The genus-five work now includes an explicit half on the complementary fifth elliptic factor E_B, adding a weighted-sum Kummer channel while preserving the separate full-five descent audit: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md.


The fifth elliptic factor's Kummer vector is now linked affinely to the other four quotient vectors; the five-factor observation matrix still has rank 5 and retains the common all-six twist. Full derivation: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md.


M-91 also composes this affine gluing with M-28's sparse local image: the fifth-factor map identifies opposite sum-K4 edges in three pairs, while the full four-quotient map remains injective on the seven admissible local states. This is a coarser fingerprint, not additional local discrimination. Details: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md.


Cross-branch scope and index caveats are documented in https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/BRANCH_REFRESH_AUDIT_2026-12-10.md.
