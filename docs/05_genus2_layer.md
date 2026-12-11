# The genus-2 quotient of D_c: a pruned path

Status: **computed, negative**. Recorded so that nobody repeats it. Code: `cuboid/qsqrt2.py`, `scripts/genus2_layer.py`.

## Idea
- The Fermat layer uses the three genus-1 quotients of D_c. D_c also has a genus-2 quotient,
  C_d : d Y² = s⁵ − s with d = c1 c2 c3 and Y = ABC.
- If C_d maps onto an elliptic curve of rank 0, then C_d(K) is finite and the class can be checked directly, as in the Fermat layer.

## Facts established
1. **The involutions need √2.** The non-hyperelliptic involutions of y² = x⁵ − x are all defined over Q(√2) or Q(ζ8), never over K = Q(i) (`g2inv` search: 6 Möbius involutions, each lift carrying 2√2 or (1±i)/√2).
2. **The quotient over Q(√2).** For ι : x ↦ (1−x)/(1+x), Y ↦ 2√2 Y/(−x−1)³, the quotient is
   E_d : d w² = u(u−1)(u − (2√2 − 2)), with u = s + (1−s)/(1+s).
   E_d has full 2-torsion over Q(√2). Its bad places are only (√2) and the primes dividing d, because λ' − 1 = 2√2 − 3 is a unit.
3. **The j-invariant and twist.** j(E_d) = 8000, so E_d has CM by √−2, and E_d = E0^(dδ) with E0 : y² = x³ + 4x² + 2x and δ = 1 − √2/2.
   - δ is not a rational times a square in Q(ζ8), so E_d is not a base change from Q.
   - No twist of E0 matches its Frobenius traces.
4. **Reduction to Q(√2).** Over Q(√2), −1 ≡ −2 mod squares, and E^(−2) is 2-isogenous to E (CM by √−2). So rank E_d(Q(ζ8)) = 2 rank E_d(Q(√2)).
   - By Coates–Wiles and Arthaud, finiteness would follow from L ≠ 0. But L-values are infeasible for large d, since the conductor grows like d⁴.
5. **Complete 2-descent over Q(√2)** (`cuboid/qsqrt2.selmer2`). It is validated on 12 base-changed curves y² = x(x−a)(x−b): Selmer rank = rank E(Q) + rank E^(2)(Q) in every case.

## Result
2-Selmer ranks of E_d over Q(√2) for the 14 open orbits:

| class | d | Selmer rank |
|---|---|---|
| 1,17,15 | 255 | 2 |
| 1,82,5 | 410 | 2 |
| 1,97,65 | 6305 | 4 |
| 14,33,65 | 30030 | 4 |
| 15,11,61 | 10065 | 4 |
| 3,35,37 | 3885 | 2 |
| 31,82,59 | 149978 | 2 |
| 31,82,83 | 210986 | 4 |
| 37,38,77 | 108262 | 4 |
| 37,65,33 | 79365 | 6 |
| 87,83,13 | 93873 | 4 |
| 15,91,109 | 148785 | 4 |
| 31,82,115 | 292330 | 4 |
| 41,62,127 | 322834 | 2 |

**Every Selmer rank is even and ≥ 2, so no open class is killed.**

## Why the ranks are even (explanation, to be written out fully)
δ·δ^σ = N(δ) = 1/2, which is a square in Q(√2). So E_d is isomorphic to its Galois conjugate, through an isomorphism ψ with ψ^σ ψ = −1 (it cannot be +1, since E_d is not a base change).
- Then ψ induces an endomorphism of Res_{Q(√2)/Q} E_d of square −1.
- So E_d(Q(√2)) ⊗ Q is a Q(i)-vector space, and the rank is even.
- The same holds for the Selmer group, through the action on the 2-Selmer group, modulo the usual caveats.
- **Consequence:** this layer can only kill classes with Selmer rank exactly 0.

## Also recorded: rank budget for Chabauty on D_c
Siksek-style Chabauty on D_c over K needs rank J(D_c)(K) ≤ 2(g − 1) = 8.
- The three j = 1728 pieces alone have K-rank 6 for (31,82,59) and (31,82,83), 8 for five of the 14 orbits, and 10–12 for the other seven (`scripts/diagnose_open.py` and the run notes).
- The genus-2 part adds more, so classical Chabauty on D_c is out of reach for the open classes.
