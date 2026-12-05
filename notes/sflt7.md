# Strong Fermat at p = 7: literature status and a local reduction

**STATUS.** SFLT₇ is *not* proved. This note records (i) what the literature says and
(ii) a computer-verified reduction of SFLT₇ to three explicit "global" problems. Each of the
three has a known trivial point, so local methods cannot finish it.

## The equation
SFLT₇ (Gras–Quême, Conj. 2.4): if x, y are coprime and (x⁷+y⁷)/(x+y) = 7ᵉ·z⁷, then
x + yζ ∈ {±1, ±ζ, ±(1+ζ), ±(1−ζ)}. Here ζ = ζ₇.

Equivalently, write N(x+yζ) = H₇(x,y) := (x⁷+y⁷)/(x+y), with δ = 1 iff 7 | x+y.

## Literature (checked 2026-12)
- **Gras–Quême 2012** (Publ. Math. Besançon): SFLT is unknown for p > 3. Their trivial
  solutions are the ones listed above.
- **Dahmen–Siksek, arXiv:1309.4030**: solve x⁵+y⁵ = zˡ (l = 7, 19) and x⁷+y⁷ = z⁵. Both
  proofs first force x + y to be an l-th power, using H·(x+y) = zˡ. SFLT has no such
  constraint on x + y, so their work does not cover SFLT₇.
- **Freitas (arXiv:1203.3371) and Billerey–Chen–Dieulefait–Freitas**: these use Frey curves
  (elliptic) for x^r + y^r = C·zᵖ.
- **Mihăilescu, arXiv:2509.18275** ("Strong Fermat–Catalan", q ≠ p): its Lemma 5 has the
  same gap as Bartolomé–Mihăilescu (see fermat-desert-review.md, Addendum). The paper does
  not treat q = p.
- No source found that settles H₇(x,y) = 7ᵉz⁷.

## Descent (classical)
ℤ[ζ₇] has class number 1 (certified with `bnfcertify`). The ideals (x + yζⁱ) are pairwise
coprime away from λ = 1 − ζ. Hence

  x + yζ = μ · λ^δ · γ⁷,  with γ ∈ ℤ[ζ] and μ ∈ U/U⁷ ≅ (ℤ/7)³ = ⟨−ζ, e₁, e₂⟩.

This gives 686 twist classes.

## Result (computation, `scripts/sflt7sieve.gp`, `scripts/sflt7sieve7.gp`)
**Local sieve at every prime q ≤ 200, q ≠ 7.** A twist survives q if its 7th-power-residue
symbol vector at the primes Q | q matches the symbol vector of x + yζ for some
(x, y) mod q.
- The test is conservative: a prime Q dividing x + yζ is treated as unconstrained.
- Every residue field of ℚ(ζ₇) away from 7 has 7 | N(Q) − 1, so every q gives a condition.
- 8 classes survive.

**7-adic test.** In ℚ₇(ζ), U₁⁷ = U₈ and μ₆ ⊂ U⁷. So a unit a is a 7th power iff
a⁶ ≡ 1 (mod λ⁸), and this is checked over (x, y) mod 49. It kills the remaining 4 classes.

**Exactly 4 classes remain:** μλ^δ ∈ {1, ζ, 1+ζ, 1−ζ}. Each contains a trivial solution:
(1,0), (0,1), (1,1) and (1,−1).

So the following statement holds unconditionally, given the certified units and the finite
computation:

> Any coprime solution of H₇(x,y) = 7ᵉz⁷ satisfies x + yζ ≡ x₀ + y₀ζ (mod (ℚ(ζ)^*)⁷) for
> some trivial solution (x₀, y₀).

The swap x ↔ y sends the class of μ to ζ·σ₋₁(μ), which identifies 1 with ζ. So SFLT₇ is
equivalent to the three problems:

- **(A)** x + yζ = γ⁷ ⇒ y = 0.
- **(B)** x + yζ = (1+ζ)γ⁷ ⇒ x = y.
- **(C)** x + yζ = (1−ζ)γ⁷ ⇒ x = −y.

Each of these is a curve: γ⁷ must lie in ℚ + ℚζ, which is 4 septic equations in γ ∈ ℙ⁵. Each
is an étale cover of the stacky curve, it has a rational point, and so it has no local
obstruction anywhere.

## Novelty / traps
- The method (Kummer descent plus a local sieve) is classical. Only the *outcome* at p = 7
  (the Selmer set equals the classes of the trivial points) is the computed fact. I have not
  seen it stated, but it is the kind of routine computation that may well be in the
  literature or in folklore.
- This step is **expected** to succeed and **cannot** finish the proof: trivial points
  exist in every surviving class. The remaining work is global.
- Possible global tools (none tried yet): Chabauty–Coleman on (A)–(C), or on their
  quotients over ℚ(ζ₇)⁺. One such quotient is H₇ = F(P,Q) with P = xy, Q = x²+xy+y², and
  F(P,Q) = P³+3P²Q−4PQ²+Q³, the norm form of ℚ(ζ₇)⁺. These would need Jacobian rank
  bounds. PARI cannot do those, and this environment has no Magma.

## Round 1 of the autonomous loop: p = 11, and why the pattern is not deep
`scripts/sfltsel.py` is a generic version of the sieve. The twist → residue-symbol map is
linear, so the sieve is a matrix computation.
- It reproduces p = 7 exactly.
- For p = 11 (h = 1, 2·11⁵ = 322,102 twists, q ≤ 400): after the q-sieve 8 classes remain.
  The p-adic test kills 4 of them, and the survivors are again exactly 1, ζ, 1+ζ and 1−ζ.
  (bnfinit with flag 1; not certified for p = 11.)

**Why it happens.** P¹(F₂) = {(1:0), (0:1), (1:1)} and P¹(F₃) = P¹(F₂) ∪ {(1:−1)}. Modulo 2
and modulo 3, every (x, y) reduces to a trivial point. The residue-symbol conditions at the
primes above 2 and 3 therefore force μ to agree with trivial classes t₂ and t₃ on the
respective symbol kernels. The impostor survivors look like mismatched pairs t₂ ≠ t₃, and the
p-adic (Kummer-congruence) condition kills them.

Whether this pins μ down for general p depends on whether U/U^p injects into the residue
symbols at the primes above {2, 3, …}. That is a question of the Kummer–Vandiver–Furtwängler
type about power residues of units, and it is not uniform in p.

**Verdict (decision).** This track does not lead to a uniform proof.
1. The local part is the classical local theory in modern "Selmer set" language. Its uniform
   version is a known-hard question about units.
2. The global part, (A)–(C), is a separate Chabauty problem for each p. That would be a
   case-by-case proof of an infinite family, which we excluded.
3. FLT₇ (indeed FLT for every regular p) already has an elliptic-free proof (Kummer). So
   SFLT₇ alone adds nothing to FLT.

SFLT₇ is parked. It is a fine standalone Diophantine target, but not on the path to FLT.
