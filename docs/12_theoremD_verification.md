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
