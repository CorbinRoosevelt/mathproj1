# Barrier atlas: every route tried in this project

The barrier labels come from §2 of the research brief:
- 1 local; 2 counting/statistical; 3 real/analytic only; 4 restatement;
- 5a cyclotomic descent (Kummer/Bernoulli); 5b abc-type; 5c modularity (banned).

"Per-p" means the route can only work one prime at a time: a case-by-case proof of an
infinite family, which is excluded.

| # | Route | Exact failure point | Label | Note |
|---|---|---|---|---|
| 1 | Hurwitz–Klein quotient + Zhang rank 0 (the brief's main line) | J₀(ℚ) is infinite for p ≡ 1 mod 3, p ∉ {7, 13, 37}: the 6th-root-of-unity points have infinite order. Gross–Rohrlich 1978, Thm 2.1 (rediscovered here) | vacuous | rank-positive.md |
| 2 | Generic Fermat quotients, rank 0 via root numbers | W(1,1) = (q₂/p): about half of all p have W = −1 in every class; the remaining class (1,1) is expected to have positive rank (Gross–Rohrlich) | 5a/analytic, per-p | generic-quotients.md |
| 3 | Descent on Fermat Jacobians | Large Sha[p^∞] (McCallum–Tzermias) | 5a | verification-log.md |
| 4 | Cross-field "unexplained similarities" | All explained; Buium's p-derivations reduce to Cauchy–Mirimanoff/Wieferich | 5a / 4 | cross-field-sweep.md |
| 5 | Bartolomé–Mihăilescu v4 (cyclotomic, SFLT) | Lemma 5 infers lcm from two divisibilities without coprimality; at p = 7 it is equivalent to SFLT₇ | gap | fermat-desert-review.md |
| 6 | Mihăilescu 2025, Strong Fermat–Catalan (q ≠ p) | Same Lemma 5 gap; the statement admits (1,1,1) | gap | fermat-desert-review.md (addendum) |
| 7 | SFLT₇ by Kummer descent + local sieve | Selmer set = the classes of the 4 trivial points (computed, certified); the global step is Chabauty, per-p; SFLT is not needed for regular p | 1 + per-p | sflt7.md |
| 8 | Same sieve at p = 11 | Same pattern, explained by P¹(F₂) and P¹(F₃) consisting only of trivial points | 1 / 5a | sflt7.md |
| 9 | Adleman–Heath-Brown–Fouvry density | Exceptional set bound O(k²); even an optimal bound stalls at the Bombieri–Friedlander–Iwaniec level; Jacobi-sum equidistribution with conductor ~p^p is out of reach | 2 | ahbf-frontier.md |
| 10 | Fontaine–Schoof–Odlyzko nonexistence | ℚ(ζ_p) ⊂ field, so rd ~ p, while Odlyzko's bounds are constant: small p only | per-p | round3-fontaine-mccallum.md |
| 11 | McCallum–Chabauty (second case) | Needs saturation; the obstruction lies in the ω^{t_j} eigenspaces of Cl, with t_j = Mordell–Weil lattice twists (circular) | 5a | round3, round4.md |
| 12 | McCallum–Chabauty (first case) | ≤ 2 points per first-case class only | 2 | round3 |
| 13 | Faltings height / averaged Colmez | Needs a point-dependent family, so a height-vs-conductor inequality | 5b | round4.md |
| 14 | "Specific to ℤ": H¹(ℤ, μ_p) = 0 | Fully used by Barlow–Abel; the next level (group schemes over ℤ) is either small-p or Serre level-1 (modularity) | per-p / 5c | round4.md §C |
| 15 | Mihăilescu's Catalan method → FLT | Needs q ≠ p (unramified; root count p−1 > q−1) and Runge smallness |t| < (cp)^{−p/2}; FLT is wild and balanced | 5a + no archimedean smallness | round5-catalan-transfer.md |
| 16 | Kummer–Mirimanoff count N(t) > i(p) (first case) | Needs, for every t, that ≥ p/4 incomplete Gauss-type sums Σ k^{−2n} t^k are nonzero mod p (sparsity of the polynomial interpolating k ↦ t^k). Known sparsity bounds are around √p at best; no bound on N(t) at all is known. A Quême equivalence identifies N(t) with the degree of a Galois minimal polynomial on one ideal class, which is again the class-group eigenspace structure | 5a (pointwise mod-p nonvanishing) | eichler-gap.md |

## The pattern
Every route that is uniform in p and elliptic-free lands in one of two places:
- **(5a) the p-part of Cl(ℚ(ζ_p)) and its eigenspaces**, which is the irregular-prime
  obstruction Kummer already met; or
- **(2) counting/density.**

The only ℤ-specific tools beyond Barlow–Abel either (i) work for small p only (discriminant
bounds), or (ii) are equivalent to modularity. The one structural escape seen, archimedean
smallness (Catalan/Runge), is not available for balanced Fermat solutions.

## What would change the picture
Any of the following would be needed. None is in sight.
- An elliptic-free argument controlling the *relevant eigenspaces* of Cl(ℚ(ζ_p))[p] for
  all p simultaneously. It would have to be stronger than Vandiver's conjecture, since
  irregular eigenspaces exist.
- A source of archimedean smallness for balanced solutions.
- A ℤ-specific nonexistence theorem for finite flat group schemes of exponent p over
  ℤ[1/2] that holds uniformly in p without modularity.
