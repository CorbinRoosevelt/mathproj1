# Literature follow-up: atom matrices, genus-five halves, and valuation/Kummer interfaces

**Date:** 2026-12-10  
**Branch:** `research/internet-update-2026-12-09`  
**Scope:** follow-up search using the repository's newly formed atom-incidence, minimal-observation, dual-`K_4`, and weighted torsion/Kummer concepts. This is a literature and source-audit note, not a new perfect-cuboid obstruction.

## 1. Search vocabulary actually tested

The search extended the prior 2026-12-10 keyword sweep with:

- "gcd atoms", "gcd graph", "K4 edge/vertex incidence", "cut space", "cycle space", and "parity reconstruction";
- "opposite edge" gcds, square-class quotients, and pairwise gcd support;
- valuation/incidence matrices, valuation support strata, and divisor/Kummer pullbacks;
- half-angle points, correlated elliptic halves, 2-Kummer images, 4-torsion characters, and local Selmer conditions;
- master-tuple fibers, genus-five curves, p-adic height/Kummer sieves, and exact torsion/lift counts.

The searches recovered the same central cuboid papers already in the source registry. No exact established cuboid-literature terminology matching "six gcd atoms", "minimal six-observation atom reconstruction", or a "K4 gcd-atom cut-space decoder" was found in this targeted pass. This is only a bounded negative search result: it is not a proof of novelty, since equivalent constructions may be described in other language or broader arithmetic-geometry literature.

## 2. Primary-source result: Cipollini's genus-five method

**Ricky Cipollini, arXiv:2609.14526v1**, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem* (13 September 2026), was read directly from the arXiv PDF.

The paper states that Peschmann's 1,072 fibers and its complementary 968 fibers cover all 2,040 coprime opposite-parity `(m,n)` pairs with `2 <= m <= 100`. For each fixed fiber, `(a,b)` remains unbounded, so these are infinite-in-`(a,b)` fiber exclusions, not merely finite edge searches. They do not cover fibers with `m > 100`; the unrestricted perfect-cuboid problem remains open.

The paper's direct genus-five curve is
```
y_U^2 = T^2 + U^2
y_V^2 = T^2 + V^2
y_W^2 = T^2 + W^2
```
and has four split elliptic quotients. The three pairwise quotients carry points `P_ij=(T^2,T y_i y_j)`; the fourth carries `P_A=(T^2,y_U y_V y_W)`. On the positive chart the paper writes explicit halves `Q_ij` and `Q_A`, with `2Q=P`. These halves have correlated 2-Kummer classes because they arise from the same genus-five point.

The repository already has the exact physical-coordinate map
```
T = U B/A,   y_U = U E/A,   y_V = U G/A,   y_W = U D/A,
```
and has computed the Kummer classes of the halves as pairwise products of six linear forms on the second/sum `K_4`:
```
B+E, B+G, B+D, E+G, E+D, G+D.
```
The resulting rank-two pairwise-product matrix is structurally the same matrix as the opposite-edge square-class quotient, but the underlying classes are not identified. The second `K_4` is not the physical gcd `K_4`; it is the incidence graph of the six sum factors controlling Kummer images of the halves. This distinction is central and should be retained in future searches.

## 3. Important exact scope of the Kummer argument

Cipollini's Lemma 4 gives the split-cubic 2-Kummer homomorphism and the fact that a doubled point has trivial Kummer image (with the standard exceptional conventions). The paper then uses a subgroup containing full torsion and of finite odd index. Its conclusion is specifically that the subgroup has the same image in the finite **2-primary** quotient and the 2-primary component-group projection.

The paper explicitly cautions that this does **not** imply saturation at every odd prime. Compatible odd-component corrections are retained separately in the p-adic height calculation. This prevents an easy but invalid overextension: a finite odd-index Mordell-Weil subgroup is enough for the stated 2-primary Kummer projection, not a certificate of full Mordell-Weil saturation.

For the last 120 fibers, the paper's height/Kummer sieve requires exact component images, complete bad-prime target sets, and an all-order tail estimate for the local power series. It states
```
v_p(c_N) >= -4 - 2 floor(log_p(N+1))
```
and refers to the companion package file `proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md` for its derivation. The present repository has not independently inspected or replayed that package proof. Record the 968-fiber result as an external bounded theorem claim with a clearly identified reproducibility dependency, not as a locally verified theorem.

A Pith page surfaced a machine-generated review questioning the self-contained presentation of this tail bound. That review itself says the paper was not fully checked and is not a human referee report. It is therefore **not** evidence that the bound is false. It merely reinforces the already-known audit task: independently inspect the companion derivation and replay the exact disk/series certificates before relying on them internally.

## 4. Source correction discovered in the primary PDF

Cipollini explicitly notes that the resultant printed in Peschmann's 1,072-fiber paper for the two quadratic polynomials in the genus-three fiber model is mistyped: the correct resultant is `16 U^8`, not `256 U^4 V^4`. The correction is on Cipollini PDF pp. 1–2 (arXiv:2609.14526v1, lines 108–120 in the extracted text). Cipollini states that the typo does not affect nonvanishing, smoothness, or the genus-three conclusion.

This is a bibliographic/source-quality correction, not a flaw in the genus-three argument and not a new repository theorem. Future notes reproducing that resultant should use `16 U^8` and cite the correction. The repository has not independently recomputed the resultant in this literature pass.

## 5. What the search did and did not match

| Repository concept | Literature match | Assessment |
|---|---|---|
| Six physical gcd atoms and M-22 decoder | No exact cuboid-literature analogue located by these terms | Internal incidence/linear-algebra construction; no priority claim |
| Original physical `K_4` and cycle/cut constraints | General graph-incidence language is available, but no direct cuboid theorem matching this atom factorization was found | Keep the elementary graph identity separate from arithmetic realizability |
| Opposite-edge square-class quotient | Same rank-two pairwise-product matrix reappears in the genus-five half-Kummer calculation | Exact matrix reuse; not an identification of the square classes |
| Second/sum `K_4` on `B,E,G,D` | Cipollini supplies the four correlated elliptic halves; repository computes their six sum-factor Kummer matrix | Strong cross-coordinate synthesis; atom-to-sum valuation map remains the bottleneck |
| Weighted torsion index valuation | Cipollini uses local division-polynomial valuations and p-adic heights | Complementary methods; no direct published identification of repository's `t_i` valuation magnitudes/signs with the four quotient half-Kummer classes |
| Minimal six-observation reconstruction | No exact phrase or named cuboid construction found | M-22 remains a self-contained F2 linear-algebra theorem, not a global cuboid obstruction |

## 6. Prioritized follow-up questions

1. **Complete the signed atom-to-sum map.** For each prime support stratum and each signed channel, derive the six valuations of `B+E,B+G,B+D,E+G,E+D,G+D`, including leading-unit signs. Compare with the exact M-32 magnitudes and M-35 signed residue character.
2. **Pull back divisors, not just parity vectors.** On a suitable integral model of the genus-five curve, compute divisors of the six sum factors and the physical gcd-support functions. This is the geometric bridge needed before comparing atom support with a Picard/Galois character.
3. **Audit the p-adic height tail.** Retrieve the exact companion file named by Cipollini, independently derive the coefficient bound, and replay the eight listed rank-one height/Kummer fibers before using the method as a proof ingredient.
4. **Use the bounded-fiber ledger as a test bed only.** Any proposed atom/Kummer local criterion should first be checked on the explicit `m <= 100` fibers, but a finite check must not be presented as a theorem for `m > 100`.
5. **Search outside cuboid terminology.** The next broad search should target arithmetic matroids, divisor-incidence maps, Selmer structures on fiber products of double covers, and Galois modules of boundary divisors. The goal is to locate general theory that could formalize the two-`K_4` architecture, not to claim that the graph analogy alone creates an obstruction.

## 7. Sources

- Cipollini, arXiv:2609.14526v1, primary PDF: https://arxiv.org/pdf/2609.14526
- Peschmann, arXiv:2604.28072: https://arxiv.org/abs/2604.28072
- Peschmann, arXiv:2604.09328: https://arxiv.org/abs/2604.09328
- Peschmann, arXiv:2605.00573: https://arxiv.org/abs/2605.00573
- Horie–Yamauchi, arXiv:2512.22520: https://arxiv.org/abs/2512.22520

**Status:** literature crosslink and primary-source correction only. No claim-ledger entry is added; no new cuboid obstruction or global nonexistence result is asserted.
