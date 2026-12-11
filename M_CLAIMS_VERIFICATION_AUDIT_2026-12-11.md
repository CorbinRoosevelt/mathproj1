# M-claim verification audit — 2026-12-11

> **Registry correction (M-171, 2026-12-11).** The claim registry has since grown beyond the 66-claim snapshot audited below. M-171 adds the balanced ordinary-edge correction to the 81-entry area–hypotenuse cross-gcd energy. The original universal M-143 and M-144 assertions are now marked open/conditional in `research/claims.json`: M-143 is recovered when the correction factor \(\mathcal B=1\), and M-144's row/column formulas require the local balanced-prime corrections in M-171 §6. M-171's corrected aggregate identity is recorded as a hand proof; it does not establish that \(\mathcal B\) is nontrivial or trivial for any genuine perfect cuboid.


## Scope and standard

This audit covers all 66 M-claims currently present in `research/claims.json` on `main`. “Verified” here means the proof/evidence status is supported at the level stated in the claim record: a hand proof is checked as a proof, a Lean theorem is supported by a successful build of the importing project, and finite scripts are treated only as finite audits. It does **not** mean that every candidate novelty claim has received an exhaustive bibliographic priority search, nor that any result proves perfect-cuboid nonexistence.

## Main result: the M-80 dependency is now closed

M-80 was previously marked “source inspected, not built.” I traced the exact source history and found the theorem-introducing commit:

- Project: https://github.com/yachi/lean-playground
- Commit: https://github.com/yachi/lean-playground/commit/95cb89a92ff74695c987e0c2c5db9268f9b89344
- Theorem module: `LeanPlayground/PerfectCuboid/EdgeTwoPrimes.lean`
- Imported dependency: `LeanPlayground/PerfectCuboid/EdgePrimePower.lean`
- Root import: `LeanPlayground.lean` imports `LeanPlayground.PerfectCuboid.EdgeTwoPrimes`.
- GitHub Actions run: https://github.com/yachi/lean-playground/actions/runs/41217189652
- Core job: `124584077187`; its `lake build` step completed successfully. The separate documentation job failed/cancelled, but that is not the Lean core build.

The theorem source states, without a primitivity hypothesis, that no edge equals (p^kq^\ell) for distinct primes (p,q) and arbitrary nonnegative exponents. It derives:
[
3\le \#\{p:p\mid A\},\quad
3\le \#\{p:p\mid B\},\quad
3\le \#\{p:p\mid C\},
]
and at least two odd prime factors on each edge; an odd edge has at least three odd prime factors. The theorem and its direct dependency contain no `sorry`, `admit`, or `axiom` tokens. Because the root imports the module and the core `lake build` succeeded at this commit, this is stronger than a source-only inspection. I did not perform a local Lean build in this environment.

## Conditional descendants now upgraded

With M-80 verified, its dependent repository deductions no longer need to remain marked conditional:

### M-108 — four-prime incidence bound

The proof is the seven-incidence count (3+2+2=7), with each odd prime supported on at most two of the three edges by primitivity. Thus (\omega(N_{\rm odd})\ge4). I independently replayed the finite audit: all 258 assignments of at most three nonempty edge-prime supports of size at most two fail the degree requirements, and the four-support witness ((AB,AC,BC,A)) has degree vector ((3,2,2)). This script is a finite combinatorial check; the incidence proof is universal.

### M-109 — four-prime equality rigidity

Assuming (\omega(N_{\rm odd})=4), the edge-prime incidence total forces exactly four edge-supported primes, with exactly one singleton edge support. Since every prime of (D) must be one of these and a prime dividing (D) can divide at most one edge, (D) is a power of that unique singleton prime. The other three primes are pair-supported. Independent enumeration of all (6^4=1296) ordered assignments of four distinct prime labels to the six possible singleton/pair supports leaves 48 admissible ordered assignments and exactly the three canonical patterns in the theorem (up to (B\leftrightarrow C)):
[
(A,AB,AC,BC),\quad (AB,AC,AC,B),\quad (AB,AB,AC,C).
]
The finite enumeration checks the combinatorial classification; the valuation and cuboid implications are proved in the text.

### M-110 — five-prime bound

Korec's primary paper was opened directly: Ivan Korec, “Lower bounds for perfect rational cuboids,” *Mathematica Slovaca* 42 (1992), 565–582. Theorem 5.1 on p. 579 explicitly states that the body diagonal is neither a prime power nor a product of two primes. Since M-109 forces a prime-power body diagonal in the four-prime equality case, that case is impossible. Therefore (\omega(N_{\rm odd})\ge5). The cited theorem is prior art; the five-prime squarefree-area-class consequence is the repository composition.

### M-113 and M-115

M-113 follows by pigeonhole from five distinct primes distributed among four pairwise-coprime leader factors, followed by the exact global star-divisor gcd identity. M-115 follows by transporting (N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D)) through M-114. Both are now hand-proof-in-scope rather than conditional on an unbuilt external result.

## M-81 — local part verified; external geometry remains unverified

The exact local calculation in `picard_lattice_volume_crosscheck.py` was independently replayed:
[
P^T H_{\rm Stover}P=H_{\rm Sato},\qquad
\det P=1,\qquad
1536\cdot\frac1{32}=48.
]
So the integral basis change and numerical covering-degree consistency are verified. The Sato-reported index, ball uniformization, and curve classification are not proved by these calculations and remain unverified external inputs. M-81 therefore remains conditional and must not be used as an established geometric theorem.

## Registry disposition

The registry contains 66 M-claims. After this audit:

- 62 are marked `hand_proof_in_scope` (including M-108, M-109, M-110, M-113, M-115 after resolving their M-80 dependency).
- M-80 is marked `external_formalization_ci_build_verified`.
- M-81 remains `conditional`, with its local matrix/volume calculation verified but its external geometric premise unresolved.
- M-104 remains `proved_information_content_audit`.
- M-105 remains `proved_exact_integer_identity`.

No M-claim is marked as a proof of perfect-cuboid nonexistence. The 57 pre-existing hand-proof claims were not all re-derived from first principles in this audit; their recorded status remains the repository's hand-proof classification. This audit specifically closes the previously unresolved external M-80 build dependency, checks the M-108/M-109 finite combinatorial audits independently, verifies the Korec input used by M-110, and isolates the still-open external dependency in M-81.

## Reproducibility notes

- M-108 audit logic was independently replayed: 258 support assignments checked.
- M-109 audit logic was independently replayed: 48 admissible ordered assignments, three canonical patterns.
- M-81 local matrix and volume identities were independently replayed.
- M-80 Lean core build was verified from the public GitHub Actions job at the exact theorem-introducing commit.
- Korec Theorem 5.1 was checked in the primary PDF, p. 579.
