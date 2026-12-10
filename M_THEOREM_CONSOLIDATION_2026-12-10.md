# M-theorem consolidation and lossless argument map

**Date:** 2026-12-10  
**Branch:** `research/internet-update-2026-12-09`

## Result

The active M-claim registry is consolidated from **54 component claims to 12 theorem-family claims** (M-55–M-66). This is a logical packaging and dependency clarification, not twelve new independent discoveries. The old M-01–M-54 records are preserved verbatim in `archive/M_CLAIMS_PRECONSOLIDATION_2026-12-10.json`. Every old ID is assigned exactly once below; all source notes and audit scripts remain untouched.

## 1. Exact legacy-to-family map

| Active ID | Consolidated family | Legacy component IDs |
|---|---|---|
| M-55 | Master-tuple gcd, 2-adic, and cross-normalization structure | M-01, M-02, M-03, M-04, M-05 |
| M-56 | Six-atom physical support and squarefree-invariant theorem | M-06, M-07, M-08, M-09, M-14, M-18, M-43 |
| M-57 | Three derived triangles and congruent-number squareclass package | M-10, M-12, M-13, M-15, M-17, M-20 |
| M-58 | F2 incidence, observability, and minimal atom reconstruction theorem | M-16, M-19, M-21, M-22 |
| M-59 | Odd-prime torsion support, index, magnitude, and sign theorem | M-23, M-24, M-25, M-32, M-35, M-36, M-37, M-38 |
| M-60 | Genus-five four-quotient Kummer graph theorem | M-26, M-27, M-28, M-29, M-30, M-31, M-34, M-46 |
| M-61 | Three/six Gaussian triangle normalization and side-gluing theorem | M-39, M-40, M-50 |
| M-62 | Signed Gaussian channels and physical-atom-to-E1 allocation theorem | M-41, M-42, M-47, M-49 |
| M-63 | E1 Brahmagupta common-content and coprime-square descent theorem | M-44, M-45, M-48, M-53 |
| M-64 | q_B/q_C residual orientation and local compatibility theorem | M-51, M-52, M-54 |
| M-65 | External edge prime-factor lower bound | M-11 |
| M-66 | Gaussian Picard lattice and orbifold-volume consistency check | M-33 |

Coverage audit: 54 legacy IDs assigned; 0 missing; 0 duplicate assignments. The archive retains each original statement, status, scope, evidence, dependencies, source files, and gaps.

## 2. The common structure discovered

The strongest shared structure is a chain of coordinate descriptions of the same odd-prime local data:

[
	ext{physical gcd atoms}
	o 	ext{torsion index, valuation magnitude and sign}
	o 	ext{genus-five Kummer support}
	o 	ext{master Gaussian channels}
	o 	ext{E1 common content and two coprime square tests}.
]

The six-atom F2 matrices are the projection/decoder layer across this chain. The primitive Gaussian triangle network is the geometric glue between physical coordinates and master-tuple coordinates.

### Layer A — physical support (M-56)

The six pairwise-coprime atoms (u,v,e,q_A,q_B,q_C) encode the six pairwise gcds of (A,B,C,D). Their incidence describes divisibility of the four lengths. Product-only complementary gcds impose the one-partial-coordinate rule. For odd p, the valuation gap in an atom determines whether p enters (N=\operatorname{sf}(ABCD/2)); a singleton prime is controlled by its lone valuation. The 5-adic theorem says exactly one atom contains 5 and gives its E1 normalization signature. These are support and valuation constraints, not a global exclusion.

### Layer B — torsion coordinates (M-59)

In the all-odd rank-two Kummer-T branch, the physical support stratum selects the unique nonunit (t_i). Ordinary-edge atoms select the endpoint with larger valuation; diagonal atoms (q_A,q_B,q_C) select (t_1,t_2,t_3); singleton (A,B,C) support selects its corresponding index; D-only support is impossible. The exact magnitude is an endpoint gap, endpoint sum, or singleton valuation. The residue character (ho_i) determines the sign. The Q5 and master-parameter involution examples show both signs occur locally: support and magnitude do not determine sign.

### Layer C — genus-five Kummer observations (M-60)

The six pair sums form the edge set of a K4. The four elliptic quotient half-points observe pairwise products on its faces. The full 12-by-6 F2 map has rank five and common all-six-edge twist kernel. The physical local image is sparse (zero or one nonzero edge), so the map becomes injective on its seven allowed states. A nonzero edge affects exactly its two incident faces. This is a local encoding theorem, not a Selmer contradiction.

### Layer D — master Gaussian channels (M-62)

The four signed master gcd channels factor (G_+=d_{+-}d_{-+}) and (G_-=d_{++}d_{--}). For q_A primes, the torsion sign selects one of these Gaussian gcd channels and hence the E1 side receiving its square-extracted factor. The full support table separates q_A/g signed-channel primes, q_B/q_C common-content primes, and the remaining physical supports. Square extraction gives divisibility by a square, not even residual exponent parity.

### Layer E — E1 norm and residual orientation (M-63/M-64)

With
[
R=(am+bn)^2+(an+bm)^2,quad L=(am-bn)^2+(an-bm)^2,
]
one has (f_1=RL) and exact common content (H=\gcd(R,L)=q_Bq_C). Hence E1 is equivalent to (R/H) and (L/H) each being squares. Equivalently,
[
H(r^2+s^2)=W_1W_2,qquad Hrs=2abmn,
]
with coprime opposite-parity (r,s); the even member has exact valuation (1+v_2(abmn)). q_B/q_C primes are common-content primes, not (G_\pm) primes. Their Gaussian composition allocation is known, but the residual leading-unit selector remains separate. The 13-adic countermodels show no local orientation rigidity; the physical ratio only gives the compatibility (lambda_p^2-1) square mod p.

## 3. The F2 results are one reconstruction problem (M-58)

The physical incidence rows, product-only selectors, opposite-edge pairings, and derived-triangle character rows observe the same six atom bits. The derived-triangle character rows lie in the physical incidence row space. The opposite-edge quotient loses a common twist, recovered by the total atom class. The explicit six-observation decoder is dimension-minimal. Thus M-16/M-19/M-21/M-22 should not be counted as four independent arithmetic restrictions; they are row-space, kernel, and decoder theorems for one binary observation system.

## 4. Gaussian triangle glue (M-61)

The normalized master and E1 Gaussian integers are physical primitive triangle representations after division by their exact atom gcds. The nested norm identity yields a primitive Pythagorean triple and a Gaussian-square condition. The six physical atoms are the leg-gcd normalizers of the six face/body right triangles. Their shared sides produce exact gluing equations. No incompatibility among those equations has been proved.

## 5. What the consolidation does NOT assert

- It does not prove E1 universally or exclude a perfect cuboid.
- It does not extend the all-odd rank-two T conclusions to O-targets or generated rank three.
- Local Q5/Q13 models are not global positive integer cuboids.
- The q_A sign chooses a Gaussian channel but both signs occur.
- q_B/q_C common-content allocation does not determine residual R-versus-L cancellation.
- The unrestricted genus-five Kummer map has a genuine common-twist kernel; injectivity is only on the proved sparse seven-state image.
- The external yachi Lean results remain source-inspected/not rebuilt.
- M-66 is an unrelated conditional Picard-lattice consistency check.

## 6. New research questions exposed by the merged structure

1. **Weighted atom-to-genus-five map:** Can endpoint valuation gaps/sums and torsion signs be lifted from the six physical atoms to full valuations of the six genus-five pair sums, rather than just parity?
2. **q_B/q_C residual square selector:** Can the physical ratio (lambda_p=(EF/p^h)/(BC/p^h)), satisfying (lambda_p^2-1) square mod p, be coupled to the Master-Hit quartic to force residual exponent parity on (R/H) or (L/H)?
3. **q_A Gaussian residual parity:** After the torsion sign selects (G_+) or (G_-), can the remaining conjugate Gaussian-prime contribution be controlled so both normalized Brahmagupta factors are impossible squares?
4. **Gaussian triangle network:** Can the six primitive Gaussian triangle representations and their shared-side gluing equations be combined with the signed channel table into a single compatibility identity?
5. **Unified 2-adic closure:** Can the master 2-adic gap and the exact even-member valuation in the E1 coprime descent be expressed in one Euclid coordinate system without discarding the Master-Hit quartic?
6. **Rank extension:** Which atom-to-torsion statements survive beyond rank-two T, and what new state variables are needed for generated rank three?

## 7. Lossless preservation

- Original registry snapshot: `archive/M_CLAIMS_PRECONSOLIDATION_2026-12-10.json`.
- Every old ID appears in exactly one `legacy_component_ids` array in `research/claims.json`.
- Each consolidated claim unions the component source-file and source-ID lists.
- Original research notes, scripts, transcripts, and audit artifacts are neither deleted nor renamed.
