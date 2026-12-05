# Round 2: the Adleman–Heath-Brown–Fouvry (AHBF) route, and why it stalls

Source: Adleman–Heath-Brown, Invent. Math. 79 (1985) 409–416. I read the original via the GDZ
OCR, PPN356556735_0079, pages 415–422. Fouvry's paper is in the same volume, pp. 383–407.

## The mechanism (exact)
- **Lemma 1** (Wendt/Germain type, using Furtwängler). Let q = 2kp+1 be prime. If the first
  case fails for p, then p | k or q | x^p + y^p + z^p with q ∤ xyz.
- **Lemma 2.** Let N_k = ∏_{a,b mod 2k} (1 + ζ^a + ζ^b), with ζ a primitive 2k-th root of
  unity.
  - If 2kp+1 = q is prime and the first case fails for p, then p | k or q | N_k.
  - N_k ≠ 0 when 3 ∤ k, and |N_k| ≤ 3^{4k²}.
  - So the exceptional set T_k = {p : 2kp+1 prime, p ∉ S} has #T_k = O(k²).
  - The authors: "It would be nice to reduce the exponent of k here, but the crude estimate
    (2) is the best we can do."
- **Hypothesis 1** (π*(x;p) ~ Li(x)/(2(p−1)) on average over p ∈ (x^θ, x], θ > 2/3) gives the
  first case for almost all p. It is Elliott–Halberstam-type and **open**.
- **Hypothesis 2** (a lower-bound version, θ > 2/3) is Fouvry's theorem with θ = 0.6687.
  It gives the first case for a set of primes of positive logarithmic density
  (AHBF, Theorem 3).

## My analysis of whether the k² can be improved, and whether it would matter
1. **Heuristic true size.** p ∈ T_k ⇔ the subgroup H_k ⊂ F_q^* of order 2k contains
   u, v with 1 + u + v = 0. The expected number of such pairs is ≈ 4k²/q = 2k/p. So
   #(T_k ∩ (y, 2y]) ≈ k/log² for k ≈ y, and ≈ (k/y)·k/log² below that. The true exponent
   is about 1, not 2.
2. **What an optimal bound would buy.** With #(T_k ∩ (y,2y]) ≪ k^{1+ε}, the threshold
   θ > 2/3 drops to θ > 1/2 + ε.
   - "Almost all p" would then need the least prime q ≡ 1 (mod p) to satisfy q ≤ p^{2−δ}
     for almost all p.
   - Known: q ≤ p² for almost all moduli (Bombieri–Friedlander–Iwaniec 1989). That is
     exactly the boundary, and at the boundary the heuristic count of bad pairs is a
     *constant fraction*.
   - So even an optimal T_k bound does not give "almost all p" unconditionally.
3. **Why proving a better T_k bound is out of reach anyway.**
   - Counting prime factors q ∈ [Y, 2Y] of the norms N(1+ζ^a+ζ^b) needs equidistribution of
     Jacobi sums J(χ, ψ) (order-p characters) over primes q ≡ 1 (mod p).
   - These are Hecke Grössencharacters of ℚ(ζ_p), with conductor about p^p. No effective
     prime number theorem is available in that range.
   - Mahler-measure refinements (m(1+x+y) ≈ 0.323) improve only the constant in Krasner's
     q > 3^{φ(2k)}, not the exponent.

## Verdict
This is barrier 2 of the brief (counting/statistical): any version proves the first case for
a density-type set of p, never for all p > P₀. AHB say the same: "We know of no plausible
conjecture on the distribution of primes which would yield the first case … for all
sufficiently large primes." **Closed.** Lesson for the loop: screen every idea against the
brief's barrier map *before* doing the reading.
