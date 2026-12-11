# Nine-area higher gcd-energy duality audit

**Date:** 2026-12-11  
**Type:** main-branch cross-theorem scan and false-positive audit; no new M-number.  
**Status:** exact local calculation. It rejects a proposed *content-only* dual to M-140, but does not rule out a richer higher-energy theorem for the nine areas. No claim is made that the local profiles below are realized by a perfect cuboid.

## 1. Scan question

The scan was deliberately not restricted to the latest theorem numbers. It compared the early physical-atom and matching-leg structure (M-75–M-83, M-107/M-112), the nine-hypotenuse product and higher gcd-energy spectrum (M-121/M-125/M-139/M-140), the nine-area content and product theorem (M-142), and the later area/hypotenuse incidence and correction results (M-143/M-144/M-153/M-171).

M-140 gives a complete spectrum
\[
\mathfrak G_k(\mathcal H_9)
=\prod_{|I|=k}\gcd(H_i:i\in I),\qquad 1\le k\le9,
\]
for the nine primitive hypotenuses. M-142 gives the common content \(\Gamma\) and an exact product formula for the nine primitive areas, but no analogous all-level spectrum.

This suggests the question:

> **Question.** Is there a direct area-side analogue of M-140 in which the higher gcd energies of the nine primitive areas are determined by their common content \(\Gamma\), just as the hypotenuse spectrum is controlled by its two content parameters \(R,\Delta\)?

**Answer: no, not if “determined by \(\Gamma\)” means that the local higher-energy contributions are functions of the common-content valuation alone.** The area network retains the endpoint-imbalance parameter of an ordinary physical atom even after its common content is fixed.

## 2. Exact local calculation on an unbalanced ordinary atom

Take an odd prime \(p\) on the ordinary atom \(v=\gcd(A,B)\), with
\[
r=v_p(A)>0,\qquad s=v_p(B)>0,\qquad r\ne s.
\]
Write
\[
h=\min(r,s),\qquad \delta=|r-s|>0.
\]
The M-142 nine-area valuation vector, in the order
\[
(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC};
\mathcal B_A,\mathcal B_B,\mathcal B_C;
\mathcal M_A,\mathcal M_B,\mathcal M_C),
\]
is
\[
\boxed{(\delta,r,s;\ r,s,h;\ \delta,\delta,r+s).}
\tag{1}
\]
The exponent of \(p\) in the common content \(\Gamma\) is
\[
\boxed{v_p(\Gamma)=\min(h,\delta).}
\tag{2}
\]
These are the M-142 local formulas; the point here is to compare what they retain.

For a nine-element valuation vector \(c=(c_1,\ldots,c_9)\), the local exponent in the pairwise gcd energy is
\[
v_p(\mathfrak G_2(\mathcal A_9))
=\sum_{i<j}\min(c_i,c_j).
\tag{3}
\]
Two admissible *local support profiles* with the same common-content exponent give different values:

- \((r,s)=(2,1)\): the vector is \((1,2,1;2,1,1;1,1,3)\). It has \(v_p(\Gamma)=1\), while (3) is \(39\).
- \((r,s)=(4,1)\): the vector is \((3,4,1;4,1,1;3,3,5)\). It again has \(v_p(\Gamma)=1\), while (3) is \(69\).

The calculations are direct: for the first vector the sorted valuations are \((1,1,1,1,1,1,2,2,3)\), giving pair-minimum sum 39; for the second they are \((1,1,1,3,3,3,4,4,5)\), giving 69.

Thus the same \(p\)-adic content in \(\Gamma\) is compatible with distinct pair-energy exponents already at the ordinary-atom local-profile level. The area product level also differs: the sums of the two valuation vectors are 13 and 25. So neither the first energy level nor the second is recoverable from \(v_p(\Gamma)\) alone.

This is a local-data obstruction to a **content-only** parallel spectrum. It is not a construction of two global perfect cuboids, nor a proof that both profiles occur in globally realizable cuboid data.

## 3. What survives of the apparent duality

The area and hypotenuse networks do share a useful architecture, but their controlling data differ.

- M-140's hypotenuse valuation vectors have highly constrained multiplicity patterns: the \(Z\)-side has three- or five-position profiles, and the \(D\)-side has three- or four-position profiles. This is why the entire higher gcd-energy spectrum collapses to \(R\) and \(\Delta\).
- M-142's area vector on an ordinary atom records both \(h\) and \(\delta\), and the common content only sees \(\min(h,\delta)\). The energy sum (3) sees the full ordered valuation multiset.
- M-171's balanced-prime correction is an additional area/hypotenuse incidence phenomenon. Balanced ordinary-atom primes have a different area vector, \((0,c,c;c,c,c+\alpha;0,0,2c)\), and are outside the odd physical squarefree support used by M-167. They further warn against extending an area-side spectrum using only \(\Gamma\) and the M-167 support cases.

The correct conclusion is therefore **not** “there is no area-side spectrum.” It is: any complete area-side spectrum must retain more local data than \(\Gamma\), at least the ordinary-atom endpoint pair (or equivalent parameters), and must separately handle balanced ordinary-atom overlaps and the diagonal/singleton support strata. M-142's global area-product formula remains valid and supplies the first-level aggregate; this audit only rejects the hoped-for compression to \(\Gamma\) alone.

## 4. Literature search and answer boundary

A targeted search was made for (i) perfect-cuboid area/hypotenuse gcd-energy spectra and (ii) higher-order subset-gcd products for the nine primitive cuboid areas.

The inspected general gcd-matrix literature establishes determinant factorizations, Smith-form methods, and related divisibility results, but it does not supply this cuboid-specific area valuation spectrum:

- Altınışık, Sagan, and Tuğlu, *GCD matrices, posets, and nonintersecting paths*, develops determinant factorizations for gcd matrices associated with finite posets: https://users.math.msu.edu/users/bsagan/Papers/Old/gcd.pdf
- Haukkanen, Wang, and Sillanpää, *On Smith's determinant*, surveys classical gcd-matrix determinant identities and generalizations: https://scispace.com/pdf/on-smith-s-determinant-2de2u8v60e.pdf
- Li, *The determinants of GCD matrices* (1990), is a standard determinant reference: https://doi.org/10.1016/0024-3795(90)90012-2

The perfect-cuboid sources found in the targeted search treat adjacent constraints and Pythagorean parametrizations, not the proposed nine-area subset-gcd spectrum:

- Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014): https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf
- Plick, *A New Constraint on Perfect Cuboids* (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf

No exact external answer to the proposed area-side spectrum was found in this targeted search. The mathematical answer above is instead a direct local counterexample to the **content-only** conjecture. This is a scoped negative literature result, not an exhaustive priority search.

## 5. Repository consequence

- No new M-number is assigned.
- M-140 and M-142 are unchanged.
- The candidate “area spectrum is controlled only by \(\Gamma\)” is rejected at the local-profile level.
- A future full area-side spectrum would need to be parameterized by the complete prime-local area valuation profiles, not just their common gcd. The balanced correction in M-171 must be included if the scope extends beyond \(N_{\rm odd}\).
- No E1 proof, perfect-cuboid construction, or nonexistence result follows.

\(\square\)
