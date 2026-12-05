# Literature check (arXiv, December 2026)

Recent work on perfect cuboids that bears on this project. None of it uses the
Q(i) twist-class funnel of `01_verification_report.md`.

| arXiv | Author | Content | Relation to this project |
|---|---|---|---|
| 2604.09328, 2604.28072 | R. Peschmann | genus-3 reduction C_A: w^2 = l^8 + A l^4 + 1; nonexistence on 1,072 "master-tuple" fibres (m, n <= 100) by rank-0 + torsion intersection | **Exists** (the prior document's reference is genuine). Different parametrisation (Euler-brick fibres) |
| 2609.14526 | R. Cipollini | eliminates the other 968 fibres: all 2,040 admissible fibres with m <= 100 are closed | bounded-fibre theorem, Euclid-pair parametrisation |
| 2605.00573 | R. Peschmann | "exponent-one blockers", Mordell-Weil generation of 1.28M Euler bricks | data / heuristics |
| 2609.38650 | V. Asiryan | for each squarefree N = sf(abcg/2), finitely many cuboids, <= C_0^{1+rank E_N}, E_N: y^2 = x^3 - N^2 x; density zero on average | per-square-class finiteness via quantitative Mordell-Lang (our per-c finiteness is just Faltings on D_c) |
| 2610.10643 | V. Asiryan | repairs Paulsen-West: the 3 points of a cuboid configuration on E_N generate rank >= 2 | possible extra filter if N can be tied to our classes (it cannot directly: N is not a function of c) |
| 2510.11768, 2610.25319 | V. Asiryan | irreducibility of Sharipov's cuboid polynomials (Chabauty-Coleman) | Sharipov's programme |
| 1009.0388 | Stoll-Testa | the cuboid surface; known low-genus curves | section 8 |
| 1303.6495 | Freitag-Salvati Manni | box variety via theta functions | section 8 |
| 2401.06784 | de Grey-Gibbs-Helm | fast searches, excluded aspect ratios | search side |

Takeaways:
- Bounded-family eliminations are where the field currently is; ours (twist classes with
  c_j <= B) is a different, complementary family.
- Our "Fermat layer" uses the same congruent-number curves E_n that Paulsen-West use, but
  with n = 2c1c2, c1c3, c2c3 instead of N = sf(abcg/2).
