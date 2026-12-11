# 64. First independent audit of the eight rank-one height/Kummer fibers

Date: 2026-12-09

## Scope and epistemic status

This note records a first-pass audit of the current `968-fibers-(Cipollini)`
branch, specifically `14_RANK_ONE_HEIGHT_KUMMER` and
`proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md`.

It distinguishes:
- exact arithmetic checks independently performed from the visible branch files;
- computations whose submitted transcripts are present but were not re-executed;
- claims in the proof note whose decisive scripts/certificates are not present
  in the current Git tree.

No claim here upgrades the eight fibers to independently proved closures.
The result remains a bounded-fiber theorem, not the unrestricted
perfect-cuboid conjecture.

## 1. What the current branch actually exposes

At branch head `00ed220872bb2083c0d9c29f7e4a35717d9f5387`
(tree `6d92d72dfc9e89752a98eb82f22dd495472bc88b`), the method folder
contains:
- `PROOF.txt`, `METHOD.json`, `fibers.csv`, and `ARTIFACT_INDEX.json`;
- eight independent `independent_omega_*.json` records and their short logs;
- eight Magma rank-audit input scripts, transcripts, submission metadata,
  and XML outputs.

The folder's fiber list is exactly
`(38,29), (41,18), (64,49), (64,55), (73,64), (74,3), (92,13), (100,59)`.

## 2. Exact rational-point equation checks: PASS

I parsed the 27 quotient-curve blocks and their 35 displayed rational points
from `14_RANK_ONE_HEIGHT_KUMMER/PROOF.txt`. For every point I independently
checked the exact raw Weierstrass equation
`y^2 = x^3 + a2*x^2 + a4*x + a6` using integer cross-multiplication of
the displayed rational coordinates.

Result:
- 27 curve blocks checked;
- 35 rational points checked;
- all 35 satisfy their stated raw curve equations;
- no arithmetic failures.

This verifies point membership only. It does not prove independence,
2-saturation, completeness of the torsion group, or the rank upper bounds.

## 3. Magma rank input/transcript consistency: PASS, with a lower-bound distinction

I parsed all eight visible `magma_rank_audit_*.m` files and their matching
`.txt` transcripts.

- All 27 raw coefficient tuples in the Magma scripts match the corresponding
  raw a-invariants in `PROOF.txt`.
- Each script maps the raw curve to a minimal model, specifies a rational
  2-torsion point, and calls
  `TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=...,MaxSteps:=6)`.
- Each transcript contains the expected rank upper bound, matching the
  rank asserted in the proof notes: all 27 `RANK_CHECK` upper bounds agree.
- No transcript contains a visible FAIL/ERROR marker.

Important: the final integer printed by each script's `RANK_CHECK` line is
a hard-coded target rank, not a separately computed lower bound. The descent
intrinsic supplies the upper bound. The matching lower bound must come from
the listed rational points and their certified independence. For rank-two
and rank-three quotients, the point-independence/Kummer-parity certificates
are therefore essential; point membership alone is not enough.

The Magma jobs were not re-executed in this environment. This is an input /
transcript consistency audit, not an independent rerun.

## 4. Explicit half-point identities: independent symbolic check

I independently verified the displayed half-point formulas over the rational
function fields with the defining quadratic relations imposed.

For a pair quotient, with
`x_Q=(t+y_i)(t+y_j)` and
`Y_Q=(t+y_i)(t+y_j)(y_i+y_j)`, reduction modulo
`y_i^2=t^2+d_i^2` and `y_j^2=t^2+d_j^2` gives:
- `Q` lies on `Y^2=X(X+d_i^2)(X+d_j^2)`;
- the elliptic duplication formula gives `x(2Q)=t^2`;
- it gives `y(2Q)=t y_i y_j`.

For the three-factor quotient, with
`X_Q=t^2+y_Uy_V+y_Uy_W+y_Vy_W` and
`Y_Q=(y_U+y_V)(y_U+y_W)(y_V+y_W)`, reduction modulo
`y_i^2=t^2+d_i^2` gives:
- `Q` lies on `Y^2=(X+U^2)(X+V^2)(X+W^2)`;
- duplication gives `x(2Q)=t^2`;
- duplication gives `y(2Q)=y_Uy_Vy_W`.

Thus the two families of explicit halves and the Kummer-coordinate formulas
in the earlier structural note are algebraically consistent. This check is
symbolic algebra on the displayed formulas; it does not replace the missing
fiber-specific sign, local-disk, or terminal-state certificates.

## 5. Torsion and full-2 Kummer parity checks: PASS

I reconstructed the full rational torsion subgroup for each of the 25 quotient
curves represented in these eight fibers, then independently repeated the
parity tests described in the proof note.

**Torsion groups.**
- For each pair quotient
  `E_ij: y^2=x(x+d_i^2)(x+d_j^2)`, the point
  `P=(d_i*d_j, d_i*d_j*(d_i+d_j))` doubles to `(0,0)`.
  Together with the independent 2-torsion point `(-d_i^2,0)`, it generates
  eight distinct rational torsion points.
- For each `Eplus/E_A`, the three nonzero rational 2-torsion points have
  nontrivial full-2 Kummer classes, so none is divisible by 2 over Q; hence
  there is no rational 4-torsion.
- I counted `#E(F_p)` at 18--23 good primes `p>8` for each curve. The gcd
  of the orders is 8 and remains 8 after omitting any one tested prime. The
  standard reduction bound therefore bounds rational torsion by 8. Combined
  with the explicit order-8 subgroup on pair quotients, and the absence of
  4-torsion plus full rational 2-torsion on `Eplus`, this gives the exact
  torsion orders stated in the proof notes: 8 for pair quotients and 4 for
  `Eplus`.

**Parity enumeration.** For each curve I used the exact group law on its raw
Weierstrass model. For every nonzero coefficient vector
`(epsilon_1,...,epsilon_r) in {0,1}^r` and every rational torsion translate
`T`, I computed the full-2 Kummer class of
`epsilon_1*G_1+...+epsilon_r*G_r+T`. At a 2-torsion root I used the standard
product-of-the-other-two-root-differences convention; at O the class is
identity. A class was declared nontrivial whenever at least one coordinate
was not a rational square.

Result:
- 25 quotient curves;
- 300 parity/torsion-translate tests;
- zero trivial classes among the tested nonzero parity vectors.

The test counts agree exactly with the proof note's per-curve counts:
`(2^r-1)*|E(Q)_tors|`. In particular the rank-three quotient for `(41,18)`
has 56 tests; the rank-two quotients have 12 or 24 according to torsion order;
rank-one pair quotients have 8; rank-one `Eplus` quotients have 4.

Consequently, for these 25 curves the displayed point sets are independent
modulo torsion and generate a subgroup that is 2-saturated in E(Q), assuming
the stated full rational torsion groups. Together with the matching Magma
rank upper bounds, this establishes the finite-odd-index subgroup property
needed by the height/Kummer argument. This is a substantial independent
reconstruction of the proof note's Kummer-parity step; it does not certify
the p-adic analytic sieve or its final empty-state outputs.

## 6. Independent local-Omega records: structurally consistent

All eight `independent_omega_*.json` files report:
- status `PASS_INDEPENDENT_EXHAUSTIVE_OMEGA_OVERAPPROXIMATION`;
- `all_integral_and_negative_valuations_covered = true`;
- `no_depth_limit_exclusions = true`;
- an empty `assumptions` array;
- between 10 and 12 support-prime records per fiber;
- `safe_subset_of_primary = true` for every prime record.

Across the eight fibers, the records retain 16--34 square-unknown cells
per fiber rather than treating an undecided square test as a rejection.
The `(41,18)` record has two `unmatched_unknown_cells_refined` events at
one prime; these are recorded as refinements, not as a depth-limit exclusion.
All eight records explicitly say that integral and negative valuations are
covered and that no depth-limit exclusion is used.

I also independently recomputed the expected bad-support set as the prime
divisors of
`2*U*V*W*(U^2-V^2)*(U^2-W^2)*(V^2-W^2)`.
For each of the eight fibers, that prime set (ignoring the sign) matches
exactly the `q`-list in its independent Omega JSON. This checks that the
visible local records use the full elementary root-difference support.

This is favorable evidence for the local-Omega overapproximation. It is not
a proof of the final sieve: these JSON files record the resulting local
vectors and coverage flags, but the executable producer/checker and the
terminal p-adic root-solver certificates are not exposed as ordinary files
in this method folder.

## 7. The p-adic tail arithmetic is correct conditional on the coefficient bound

The proof claims
`v_p([u^N] rho) >= -4 - 2 floor(log_p(N+1))`.
With `u=pz` and multiplication by `p^3`, the omitted degree-`N` term
has valuation at least
`N - 1 - 2 floor(log_p(N+1))`.
For `p >= 11` and `N >= 23`, this is at least 20. The first omitted
degree gives equality at `N=23,p=11`; subsequent lower bounds do not
decrease below 20.

Thus the truncation arithmetic to obtain a congruence modulo `p^20`
checks out **if** the all-order coefficient estimate and the retained
coefficient precision are established.

## 8. Remaining analytic proof obligations

The visible `PROOF_UNIFORM_HEIGHT_UPGRADES.md` is a substantive mathematical
summary, but its all-order bridge is still stated more than demonstrated.
It asserts that algebraic square-root series, formal logarithms, local sigma
identities, and exact scalar valuations imply the coefficient bound on every
accepted chart. It also refers to `audit_half_identities.py` for the power-block inequality
check. The explicit duplication identities have now been independently
verified symbolically in section 4 above.

The current recursive Git tree does not expose that script or the full
chart-by-chart p-adic expansion/terminal-solver source and outputs. The
visible proof note does not itself give the coefficient recurrence or a
complete chartwise majorant that can be checked line by line. The earlier
research notes `docs/43_all_order_tail_sigma_bridge.md`,
`docs/50_independent_tail_arithmetic_and_scope_check.md`, and
`docs/59_branch_chart_torsion_center_classification.md` correctly identify
the main issues:
1. integrality and coefficient bounds for the local-height/sigma quotient
   on each accepted chart, including mixed torsion/non-torsion branch charts;
2. exact valuation bounds for each `alpha` scalar;
3. finite-precision propagation for the retained coefficients;
4. exact vanishing before the boundary `z^2` factor is removed;
5. independent terminal root-solver certificates showing the final state
   sets are empty.

### A conditional all-order coefficient lemma

The claimed tail exponent has a short formal-series derivation once the
chartwise integrality inputs are proved. On one accepted chart, suppose:
1. the chart parameter is `s), the formal-group argument has the form
   `u(s) in p*Z_p + s*Z_p[[s]]), and the formal logarithm has integral
   coefficients `sum b_n*u^n/n`, with `b_n in Z_p`;
2. the centered local logarithm is `L(s)=L_0+I_0(s)), with
   `v_p(L_0)>=-1`, and `I_0=integral(omega)`;
3. `omega` and `X*omega` have integral power-series coefficients in
   `Z_p[[s]] ds`, `I_1=integral(X*omega)`, and the local-height identity is
   `lambda=lambda_0+c_2*I_0^2+2*integral(omega*I_1)+K*I_0`, with
   `c_2,K in Z_p`;
4. the exact scalar has `v_p(alpha)>=-3`.

Then for every positive degree N,
`v_p([s^N]lambda) >= -2*floor(log_p(N+1))`.
Indeed, each formal integration divides the coefficient of degree n by
n+1, losing at most `floor(log_p(n+1))`; the two-integral term loses at
most twice this amount. The same estimate holds for `I_0^2).

For the composed formal logarithm, the coefficient of degree N in
`u(s)^n` is integral when n<=N. When n>N, at least n-N factors must
come from the constant term of u, which is p-divisible. After division
by n, the valuation is at least `n-N-v_p(n)`, which is no smaller than
`-floor(log_p(N+1)`. Thus
`v_p([s^N]I_0)>=-floor(log_p(N+1))`. The positive-degree coefficients
of `alpha*L(s)^2` are consequently bounded below by
`-4-2*floor(log_p(N+1))` under the stated `L_0) and alpha bounds.
Combining the local-height and squared-log terms gives the claimed
`-4-2*floor(log_p(N+1))` lower bound for `rho).

This is a conditional lemma, not a claim that the current package has
verified its hypotheses on every chart. It isolates the genuine work:
prove integrality of the pulled-back differentials and sigma/local-height
unit on every ordinary, branch, zero, two-torsion, and infinity chart;
certify `v_p(L_0)>=-1`, `c_2,K in Z_p`, and
`v_p(alpha)>=-3` exactly; then verify the retained-coefficient precision.
The finite tail arithmetic checked in section 7 follows from this lemma
once those hypotheses are instantiated.

The eight Omega files are not the terminal root-solver certificates. The
proof's table of empty final state sets remains a source assertion until the
corresponding per-prime series, precision, and root-exclusion outputs are
available and mechanically bound to these eight fiber inputs.

## 9. Current conclusion

The following parts now have meaningful independent support:
- genus-five curve and forward map: previously checked in
  `docs/40_structural_checks_unconditional_eight_fibers.md`;
- displayed quotient points: 35/35 exact equation checks pass;
- Magma raw inputs and rank-bound transcript targets: 27/27 match;
- full rational torsion and Kummer parity: 25 curves / 300 tests pass;
- local-Omega records: all eight report complete valuation coverage and
  no depth-limit exclusions;
- final tail inequality arithmetic: correct conditional on the claimed
  all-order coefficient estimate.

The eight unconditional exclusions are **not yet independently closed**.
The remaining decisive gap is the all-order p-adic analytic bridge together
with the bound-to-terminal-state certificate chain. The common full-five
2-descent remains a separate, higher-level gate for the entire 968-fiber
theorem; closing these eight rows would not by itself close all 968.

Do not conflate any of these bounded-fiber conclusions with a proof of the
unrestricted perfect-cuboid conjecture.
