# What would the most elementary proof of FLT take? (reflection, 2026-12-05)

## 1. "Elementary" has two different meanings
- **Logical strength.** FLT is a Π⁰₁ statement. McLarty showed Wiles's proof needs nothing like Grothendieck
  universes: finite-order arithmetic suffices. Friedman conjectures that it is provable in EFA (exponential
  function arithmetic). Buzzard's Lean project aims to reduce it to results known by the 1980s.
  So a "logically elementary" proof very likely exists. It would be the Wiles–Taylor proof *unwound*, not a short idea.
- **Conceptual simplicity.** A proof a strong undergraduate could check, with no modular forms, Galois
  representations or elliptic curves. This is the sense meant here, and it is where everything below applies.

## 2. Hard constraints any elementary proof must satisfy (these are theorems, not opinions)
1. **No congruence-only proof.** By Schur (1916), for every n and every sufficiently large prime q,
   x^n + y^n ≡ z^n (mod q) has nontrivial solutions. Every finite set of local conditions is satisfiable
   (barrier 1). The proof must use global information that no finite set of congruences sees.
2. **No real-size-only proof.** Real solutions exist, and Fermat solutions are "balanced"
   (notes/resolution.md): there is no archimedean smallness to exploit in the Runge/Catalan style.
3. **It must distinguish Fermat from nearby solvable equations.** Variants such as x^n + y^n = 2z^n,
   Ax^p + By^p = Cz^p for suitable A, B, C, and Fermat's equation over many number fields all have nontrivial solutions.
   Any argument that is insensitive to the coefficients or to the ring ℤ proves a false statement.
4. **No counting/density proof.** Showing that solutions are rare (Faltings, Heath-Brown, AHB–Fouvry) never gives zero
   (barrier 2). Exceptions: when the expected number of "accidents" is o(1) *in total*, a deterministic counting bound
   can suffice. Our generic-orbit case (G) is such a situation.
5. **Uniformity in p.** There are infinitely many exponents, so no case-by-case argument works. The argument must
   control an infinite family of fields ℚ(ζ_p), or avoid them entirely.

## 3. What every known successful proof actually uses
| case | global input | why it is "elementary" |
|---|---|---|
| n = 4 (Fermat) | infinite descent on heights over ℤ | rank 0 and trivial Sha for the relevant curve, visible by hand |
| n = 3 (Euler/Gauss) | unique factorization in ℤ[ω] | class number 1 |
| regular p (Kummer) | p ∤ h(ℚ(ζ_p)) plus Kummer's lemma on units | class-group control |
| Catalan (Mihăilescu) | Thaine's theorem (an Euler system of cyclotomic units) plus **Runge smallness** | elementary in tools, deep in organization |
| all n (Wiles–Taylor, after Frey–Serre–Ribet) | modularity lifting, then "no weight-2 forms of level 2" | the last step is trivial (a dimension count); the lifting step is the whole difficulty |

**Pattern:** every elementary success has *either* a trivial class group (or a trivial relevant eigenspace) *or* an
archimedean smallness input. FLT for irregular p has neither, and that is exactly barrier 5a.

## 4. Candidate architectures, with their exact missing piece
**A. Kummer/Mirimanoff (cyclotomic, our main line).**
- First case: Kummer's congruences at the six orbit points reduce everything (notes/orbit-decomposition.md) to
  (i) orders 3, 4, 6: *proved*; (ii) generic orbits: T₂(p) = o(p), a counting bound on common roots of the
  Fubini polynomial and its reciprocal; (iii) x ≡ y mod p: p divides fewer than about p/4 of the Fubini numbers.
- Missing piece: a principle that **mod-p accidents cannot conspire**. Every statistic we measured is i.i.d.-like with rate 1/p.
  Proving "not too many accidents" pointwise is Vandiver-strength; no such tool exists.
- The second case is harder still (Vandiver-type congruences, with p | z).
- Verdict: elementary in statement, but needs an equidistribution theorem mod p of a kind never proved for such families.

**B. Thaine/Euler systems plus a new smallness input (the Catalan template).**
- Thaine-type annihilation of the relevant eigenspaces of Cl(ℚ(ζ_p)) is elementary (cyclotomic units, Chebotarev).
  Mihăilescu showed that it can replace Herbrand–Ribet-type input.
- Missing piece: Catalan closes with Runge, because x^p − 1 = y^q forces a *tiny* conjugate. FLT has no tiny conjugate.
  One would need a different way to convert "the Fermat cocycle lies in a Thaine-annihilated eigenspace" into a contradiction:
  for instance a p-adic or archimedean height inequality for the Kummer class of x + ζy.
- Verdict: **the most plausible genuinely elementary route.** It needs one new idea: a substitute for Runge.

**C. Integer analogue of Mason–Stothers (abc).**
- Over k[t], FLT follows in a few lines from Mason–Stothers, whose proof uses only the derivative d/dt (a Wronskian).
- An explicit abc inequality c < K·rad(abc)^{2} (or any exponent < 3, with explicit K) plus a finite check would give FLT,
  because rad(xyz)^p … ≤ (xyz) and so z^p < K·(xyz)^{e} ≤ K·z^{3e}.
- Missing piece: ℤ has no derivation. Every "arithmetic derivative" or F₁ idea so far fails to give a Wronskian
  inequality. (Mochizuki's IUT claims abc; it is disputed, and it is in no sense elementary.)
- Verdict: if an elementary Wronskian for ℤ existed, it would be the shortest conceivable proof. Nobody knows one.

**D. Elementary modularity for semistable Frey curves.**
- The endgame (level 2 has no cusp forms) is trivial. Everything rests on modularity lifting
  (Taylor–Wiles patching, R = T).
- Missing piece: an elementary R = T. Simplifications have come (Diamond, Kisin, Calegari–Geraghty), but none is elementary.
- Verdict: excluded by the brief, and not elementary in any case.

**E. Descent on the Fermat curve's Jacobian (Chabauty/McCallum, Gross–Rohrlich).**
- Missing piece: rank and Sha control for the Jacobi-sum quotients, uniformly in p. This is BSD-type, and it is again
  governed by the class-group eigenspaces (barrier 5a).

## 5. What the most elementary proof would therefore look like
A conjectural *shape*, consistent with all the constraints:
1. Kummer factorization in ℤ[ζ_p] (elementary).
2. Thaine/Euler-system control of the minus-part eigenspaces that the Fermat cocycle lands in (elementary, as in Catalan).
3. **One new global inequality** that is sensitive to ℤ, to the coefficients 1, 1, 1, and to the balance of the solution,
   and that turns the eigenspace information into a contradiction. It would play Runge's role for balanced solutions.
4. No congruence-only step, no counting step, no modular forms.

Step 3 is the whole problem. Constraint 3 of §2 says it must fail for x^p + y^p = 2z^p (solution (1, 1, 1)) and for
twisted variants. That is a strong test for any candidate inequality: one should first check candidates against these
solvable cousins. That test is cheap, and it would have filtered out most published false proofs.

## 6. What our own work adds to this picture
- The first case is now reduced to two "accident-counting" statements, (G) and (F), plus a proved small-order part.
  The data shows no structure beyond what is proved. So route A needs a genuinely new equidistribution principle.
- The φ(d) ≤ 2 barrier (notes/smallorder-theorem.md) shows exactly where class-number counting stops: it needs Galois-closed
  products, and a Fermat solution supplies information about only one Galois conjugate.
- Practical recommendation: **pursue route B.** Concretely, study whether Thaine's annihilators, applied to the Kummer class
  of x + ζy, together with an explicit Faltings/Colmez height of the associated CM abelian variety (Fermat Jacobian quotients
  are CM, and allowed by the brief), give an inequality violated by balanced solutions but satisfied by (1, 1, 1) for
  x^p + y^p = 2z^p. This is speculative, but it is the only route where every component except one already exists in
  elementary form.
