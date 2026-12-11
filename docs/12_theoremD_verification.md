# 12. Independent verification of Theorem D (open question 4 of docs/09)

Date: Dec 6, 2026, about 1:30 PM MST (Idaho time).

**Scope.** This re-checks every computational step of Theorem D (docs/10) **without PARI**,
using sympy, pure-Python arithmetic over finite fields, and Cremona's published tables
(`ecdata/allcurves`, fetched from GitHub; LMFDB is not reachable from this environment).

Scripts:
- `scripts/verify/verify_theoremD.py`
- `scripts/verify/verify_l7_divisibility.py`

The logical steps (Step 0 and the published theorems for ℓ ≥ 11) were re-read rather than
recomputed. Notes on them are at the end.

**Checklist (CLAUDE.md).**
1. Literature: Cremona's tables are the reference data used.
2. This is a one-off check of a finished uniform theorem, not case-by-case work.
3. The uniform statement is Theorem D itself.

## ℓ = 3
For x = a + bi ∈ Z[i], the norm a² + b² has even 3-adic valuation, because 3 is inert. So
N(t) = 27 has no solution t ∈ Q(i).
- Checked numerically for |a|, |b| ≤ 60: no norm with odd 3-adic valuation.
- The proof itself is the one-line inertness argument.

## ℓ = 5
- **Quotient map** [sympy, exact]. With X = x + 1/x and Y = y(1 − x)/x², the expression
  Y² − (X − 2)(X³ − 4X² − 3X − 2) reduces to 0 modulo y² − f(x), where
  f = x⁶ − 4x⁵ − 10x³ − 4x + 1. Also ι : (x, y) ↦ (1/x, −y/x³) preserves the curve.
- **E′(Q) has exactly 5 points.**
  - #E′(F₃) = 5, so the torsion order divides 5 (gcd over 14 primes < 60 is 5).
  - The 5 points are (0, ±2), (2, 0) and the 2 points at infinity.
  - Rank 0: E′ has the same a_p as Cremona's 50b1 = [1,1,1,−3,1] for every p < 60,
    p ≠ 5. Cremona lists class 50b with rank 0, and rank is an isogeny invariant.
  - *Caveat:* the identification E′ ~ 50b uses a_p for p < 60. A fully rigorous proof
    would run Faltings–Serre–Livné for S = {2, 5}. Rank 0 was computed directly by PARI
    in docs/10, so two independent sources agree.
- **Jacobian of X₀(50).** a_p(X₀(50)) = a_p(E′)·(1 + (p/5)) for all p < 60, consistent with
  J₀(50) ~ 50a × 50b, where 50a is the twist of 50b by 5.
- **Fibres** [sympy, exact]. Z(Q) = {P ∈ X₀(50)(Q(i)) : P̄ = ι(P)} is computed over the
  5 points of E′(Q):
  - over X = 2: (1, ±4i);
  - over X = 0: (±i, …), four points;
  - over the points at infinity (x ∈ {0, ∞}): none, since ι swaps 0 and ∞ while
    conjugation fixes them.

  **Total: 6 points**, as in docs/10. The 6 CM points exhibited there exhaust Z(Q).

## ℓ = 7: a new, PARI-free proof
E = 49a1: y² + xy = x³ − x² − 2x − 1 (Cremona: rank 0, torsion Z/2), with
T = (2, −1) and G = (0, −i) ∈ E(K). Note Ḡ = (0, i) = −G.

**Inputs:**
- rank E^(−1)(Q) = 1. The −1 twist is 784h1: y² = x³ − 35x + 98, with j = −3375 and torsion
  Z/2. It has rank 1 in Cremona's table, and a_p(784h1) = (−1/p)·a_p(49a1) for p < 60.
- E(K)_tors = {O, T}, since gcd #E(F_p) over split p ∈ {13, 17, 29, 37, 41, 53} is 2.
- G ∉ 2E(K) and G + T ∉ 2E(K). Reduce at either prime above p = 29: neither is in 2E(F₂₉).

**Proof that no P ∈ E(K) has P + P̄ = T.**
1. **Set-up.** Suppose P + P̄ = T and put A = P − P̄, which is anti-invariant. Then 2P = T + A.
2. **Odd index.** The anti-invariant subgroup E(K)⁻ ≅ E^(−1)(Q) ≅ Z ⊕ Z/2 contains
   ⟨G, T⟩. G has infinite order, so ⟨G, T⟩ has finite index. That index is odd, because
   G and G + T are not in 2E(K) ⊇ 2E(K)⁻.
3. **Normalise.** Choose odd o with oA = nG + εT. Then P′ = oP still has P′ + P̄′ = T and
   2P′ = T + nG + εT. Replacing P′ by P′ − ⌊n/2⌋G keeps the trace equal to T (since
   G + Ḡ = O), so we may assume n ∈ {0, 1}.
4. **Cases.**
   - n = 0, ε = 1: 2P′ = O, so P′ ∈ {O, T}, whose trace is O ≠ T.
   - n = 0, ε = 0: 2P′ = T makes P′ a point of order 4, but the torsion is {O, T}.
   - n = 1: 2P′ ∈ {G, G + T}, contradicting the local check at 29. □

This is a cleaner, self-contained version of docs/10 Step 3. It needs no E(K)/2E(K)
computation.

## Step 0 and the published inputs (re-read)
- **Rational 2-torsion on E″₁.** E″₁[2] ≅ E_s[2] as G_K-modules (odd-degree isogeny), and
  E_s[2] is trivial as a G_K-module. So G_Q acts on E″₁[2] through Gal(K/Q), by an element
  of order ≤ 2 in GL₂(F₂) ≅ S₃. Such an element fixes a nonzero vector. ✓
- **Split Cartan point over K.** G_K fixes the ordered pair (C′[ℓ], σC′[ℓ]), and complex
  conjugation swaps it. So P ∈ X₀(ℓ²)(K) with P̄ = w_{ℓ²}(P). ✓
- **ℓ ≥ 11, ℓ ≠ 13.** Bilu–Parent–Rebolledo: X_sp⁺(ℓ)(Q) is cusps and CM points. The point
  is non-CM because E″₁ ~ E_s, which is non-CM. ✓
- **ℓ = 13.** Balakrishnan–Dogra–Müller–Tuitman–Vonk. ✓
- **ℓ = 7.** The cusps of X₀(49) rational over Q are 0 and ∞ (the cusps of denominator 7
  are defined over Q(ζ₇)). Their difference is the rational 2-torsion point T, and
  X₀⁺(49) has genus 0, so w₄₉(P) = T − P. ✓

## Verdict
Every computational input of Theorem D is reproduced by an independent method:
- **exactly:** ℓ = 3, the ℓ = 5 algebra and fibres, and the ℓ = 7 descent;
- **from Cremona's published tables:** the three ranks used, 50b = 0, 49a = 0 and
  784h = 1.

The only non-rigorous link is the identification E′ ~ 50b, which rests on matching
a_p for p < 60. PARI's direct rank computation for E′ covers it.

## Addendum (Dec 6, 2026, ~2:00 PM MST): Theorems A and B, and Lemma E

### Lemma 1 (3 is multiplicative) [re-checked]
- **The case analysis was re-read.** Pythagorean faces give 3 | ab, ac, bc. So in every case
  s ≡ ρ mod 3 for a cusp ρ ∈ {0, ∞, ±1, ±i}.
- **Pole of j** (`scripts/verify/verify_lemma1.py`, sympy).
  - j(s) = 16·N(s)³ / (s⁴(s−1)⁴(s+1)⁴(s²+1)⁴), with N = (s⁴ − 2s³ + 2s² + 2s + 1)(s⁴ + 2s³ + 2s² − 2s + 1).
  - deg N³ = 24 and deg denominator = 20, so the pole at ∞ also has order 4.
  - N(0)³·16 = 16 and N(±1)³·16 = N(±i)³·16 = 2¹⁶, and the leading coefficient is 16. All are 3-adic units.
  - So v₃(j) = −4·v₃(s − ρ) < 0 exactly.
- **Semistability** comes from Raynaud's criterion (E[4] ⊂ E(K), 3 ∤ 4). ✓

### Theorem A (square degree) [re-read]
- v_P(q′) = v_P(q) because j(Ē) = σ(j(E)), and σ fixes the inert prime 3.
- deg φ = #C = δ·ε. The formula v(q′) = v(q)·δ/ε then forces δ = ε. ✓

### The Kummer description of K(E_s[8]) [now verified exactly]
`scripts/verify/verify_kummer8.py` uses the full-2-torsion halving criterion: P ∈ 2E(F) iff
x(P) − e is a square in F for each e ∈ {0, 1, λ}. It applies this to the six 4-torsion
x-coordinates over Q(i)(s):

    ±i(s² − 1)/(2s),   (s + 1)²/(2s),   −(s − 1)²/(2s),   −(s² − 1)/2,   (s² − 1)/(2s²).

The resulting square classes are listed in the script output. Reduce them modulo squares of
Q(i)(s), using −1 = i², 2i = (1 + i)² and 2 ≡ i. They then span exactly ⟨i, s, s² + 1, s² − 1⟩.

Hence K(s)(E_s[8]) = K(s)(ζ₈, √s, √(s² + 1), √(s² − 1)), with explicit Kummer characters
for each 4-torsion point. This is the description Theorem B(3) uses; docs/04 had flagged it
as "computed, not proved". The caveat is now discharged by an exact, standard derivation.

### Lemma E: the "φ defined over K" caveat, closed by hand
docs/04 settled the possibility that G_K acts on φ₀ by a sign ε by computer enumeration
(`level8_centralizer.py`, twisted section). A hand proof:
- Suppose θ h = ε(h)·h θ, with h = I + 4A and ε(h) = −1. Then θ + 4θA ≡ −θ − 4Aθ (mod 8),
  so 2θ ≡ −4(θA + Aθ) (mod 8), so θ ≡ 0 (mod 2).
- Step 4 of Lemma E shows θ̄ ≠ 0: otherwise ker θ ⊇ E[2], which is not cyclic.
- So ε is trivial on H, i.e. φ₀ is G_K-invariant and defined over K.

**Lemma E, and with it Theorems A, B and D, now have no exhaustive computation anywhere in
their proofs.** The remaining computational inputs are:
- the rank values from Cremona's tables (50b, 49a, 784h);
- the a_p identification E′ ~ 50b;
- the explicit local checks above.

Theorem C (docs/03, the triangle-group commensurator) is still to be verified independently.

## Addendum 2 (Dec 6, 2026, ~2:20 PM MST): arithmetic inputs of Theorem C (docs/03)
Checked by `scripts/verify/verify_theoremC_inputs.py`, using mpmath and hand Hilbert symbols, without PARI.

1. **The algebra A = (−3, √2) over F = Q(√2).**
   - At the two real places: split where √2 > 0, ramified where √2 < 0.
   - At the inert prime 3 (residue field F₉): √2 ≡ i has order 4 in the cyclic group F₉*
     of order 8, so it is a square and A splits there.
   - Odd primes other than 3: both entries are units, so A splits.
   - Parity of the ramification set then forces A to ramify at p₂ = (√2). So
     Ram(A) = {p₂, ∞₂}, matching Takeuchi's data for Δ(2,3,8). ✓
2. **Covolume.** In closed form L(2, χ₈) = π²/(8√2), so ζ_F(2) = π⁴/(48√2), and
   vol(O¹) = 8π·8^{3/2}·ζ_F(2)·(2 − 1)/(4π²)² = **π/6 exactly**. This equals
   area Δ(3,3,4) = 2·area Δ(2,3,8). It is confirmed numerically to 30 digits via Hurwitz zeta.
   - A first numerical run with a naive series was off by 1%. That was only slow
     convergence; the closed form is exact.
   - Δ⁽²⁾ has integral traces, so it lies in O¹/{±1} for some maximal order O. Equal
     covolume then gives Δ⁽²⁾ = O¹/{±1}. ✓
3. **The local count.** A prime 𝔭 of F splits in L = F(i) iff N𝔭 ≡ 1 mod 4. For norms
   of primes of F this is the same as N𝔭 ≡ 1 mod 8.
   - The smallest such norm is 9, from the prime above 3.
   - So r/ψ ≤ 2/(N𝔭 + 1) ≤ 1/5 < 1/3 for every level n ≠ (1). ✓
   - At inert primes the stable sublattices of O_{L,𝔭} are 𝔭^m·O_{L,𝔭}, which have
     non-cyclic quotients, so r = 0 there. ✓ (re-read)

**Not recomputed, only re-read:**
- the strong-approximation product decomposition of Γ′\Δ⁽²⁾;
- the identification of the cusps with the orbit of z₈;
- the incidence bound N ≥ 4M.

These are standard but should still be checked by an expert.

**Overall status of open question 4.**
- Theorems A, B and D are independently verified: exact or table-based, with the one
  a_p-identification caveat.
- Theorem C's numerical and arithmetic inputs are verified; its group-theoretic steps
  were re-read but need an expert.

## Addendum 3 (Dec 6, 2026, ~2:55 PM MST): the last caveat removed
`scripts/verify/verify_Eprime_50b.py` checks the following exactly.
- **Weierstrass model.** Substitute X = 2 + 1/z and V = Yz². This gives
  V² = −16z³ − 7z² + 2z + 1. Then z = −u/16 and y = 16V turn
  E′ : Y² = (X − 2)(X³ − 4X² − 3X − 2) into **y² = u³ − 7u² − 32u + 256**.
- **Invariants.** (c₄, c₆) = (2320, −134720), so j = −121945/32.
- **Identification.** This is **isomorphic over Q to Cremona's 50b1 = [1,1,1,−3,1]**: c₄ and c₆
  agree up to w⁴ and w⁶ for a rational w. The quadratic twist 50a3, which has the same j, is
  *not* isomorphic to E′.
- **Consequence.** Cremona's tables, computed with proofs, give rank 0 and torsion Z/5 for 50b1.
  So E′(Q) has exactly 5 points with no a_p argument.

**Theorem D is now verified end to end, independently of PARI.** The inputs are:
- exact algebra (sympy);
- finite-field and local checks;
- three rank entries from Cremona's tables: 50b1 rank 0, 49a1 rank 0, 784h1 rank 1. Each of
  those curves is matched exactly by its equation, or, for 784h1, by being the −1 twist.

The 784h1 identification is still by a_p. It can be made exact the same way: compare the
−1-twist model y² = x³ − 35x + 98 with the invariants of the twist of 49a1.

**Done (exact).** 49a1 has (c₄, c₆) = (105, 1323). Its −1 twist has (c₄, c₆) = (105, −1323).
784h1 = [0,0,0,−35,98] has (c₄, c₆) = (1680, −84672) = (2⁴·105, −2⁶·1323), so it is that
twist exactly (w = 2). Every curve identification in Theorem D is therefore exact.
