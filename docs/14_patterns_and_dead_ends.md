# 14. Patterns across all attempts, and the rules they imply

Date: Dec 6, 2026 (Idaho time). Synthesis of docs/01–13. The aim is to stop re-exploring dead ends,
and to state precisely what kind of idea is still possible.

## The four barriers

Every failed line failed for one of these reasons.

**B1. Twist / local barrier.**
- Some tools see only local, ramification or parity data. Examples: Kummer classes, local
  solvability, Riemann–Hurwitz counts, Tate-curve conditions at a fixed prime, Brauer–Manin,
  Chabauty in fibrations.
- All of that data is the twist class c. Locally solvable classes with points exist at every size
  (docs/01).
- This includes Q-specific local conditions, such as the toric line at the inert prime 3: those
  are already part of local solvability.
- Examples: LS1–LS12 (docs/08), Riemann–Hurwitz and degree-form attempts on Conjecture Y (docs/11).

**B2. Field barrier.**
- Some tools give a statement valid over every number field, or over every quadratic extension of
  Q(i).
- Near-cuboids kill these: Colman's over Q(i, √209), and Euler bricks, edge-type and face-type
  near-cuboids over Q(i, √D).
- This rules out every purely geometric argument about B. Examples: injectivity of the Kummer map
  fails over these fields (docs/13), and 2^∞-lifting is killed by Colman (LS1).

**B3. Artifact barrier.** Every "pattern" found so far in search data was explained by elementary
forcing:
- the p = 5 collisions come from PGL₂(F₅) ≅ S₅ symmetry, since S = P¹(F₅) (docs/11);
- the even class numbers of near-cuboid fields come from genus theory and Rédei: D is a sum of two
  squares, so its prime factors are ≡ 1 mod 4, prime D are ≡ 1 mod 8, and then 4 | h(Q(√−p))
  (docs/13);
- "D has ≥ 2 prime factors" is simply false: there are 4 prime D, namely 14281, 86161, 313921 and
  842209.

**B4. Special-locus ceiling.**
- Every *success* excludes a closed subset:
  - the isogenous locus (Theorems A, B, D; Lemma E);
  - the étale correspondences (Theorems C, C′);
  - the octahedral graphs (the Y ⇒ R reduction).
- These methods use structure that exists only on the special locus: an isogeny, or an isometric
  lift to H. They cannot reach the generic point.

## What the searches show (all consistent, no exceptions)

| Setting | Nontrivial κ-collisions |
|---|---|
| Q(i), height ≤ 40 (7.1M s) | none |
| Q, height ≤ 2000 | none |
| F₁₃, F₁₇ (degree ≤ 2) | none |
| F₅ | many, all PGL₂(F₅) artifacts |
| quadratic extensions Q(i, √D) | many, **all of the form t = σ(s)** (Galois-conjugate pairs) |

**Pattern P (conjugate pairs only).** Every known nontrivial point of B over any number field is a
Galois-conjugate pair, up to octahedral maps. No "sporadic" pair (s, t) with t unrelated to s
has ever appeared.
- By the Hilbert 90 computation in docs/13, such pairs are exactly K-points of twists of B.
- So the observable arithmetic of B is entirely "twisted descent from smaller fields". That is
  the global form of B1.

## Rules for future work (do not retry)
1. **No local or parity invariant**, however Q-specific (B1).
2. **No statement valid over all quadratic extensions of Q(i).** Every proposed lemma must be tested
   against Colman's point and at least one Euler brick (B2).
3. **No data pattern pursued without first asking whether genus theory, sums of squares, small
   characteristic or symmetry force it** (B3).
4. **No further special-locus exclusions** unless the locus is shown to contain a putative cuboid
   (B4).
5. **No more bound-raising searches:**
   - Q(i) to height 40, Q to height 2000 and F_p to degree 2 or 4 are recorded;
   - raising them is the CLAUDE.md trap.

## What kind of idea remains possible
A proof must be all three of:
- **global**, beating B1, so it must use a product formula or reciprocity coupling many places;
- **Q-specific**, beating B2: true for (s, s̄) over Q(i) but false for (s, σs) over Q(i, √D);
- **generic**, beating B4: it must apply at points with no extra isogeny or étale structure.

The only Q-specific global input used successfully so far is in Theorem A: **complex conjugation
fixes the inert prime 3, where E_s is always multiplicative.** That gave v(q) = v(q′).

**Concrete open question (finite to state).** Is there a global invariant of the pair
(E_s, Ē_s) that:
- vanishes on degenerate and mirror points;
- is forced nonzero at the inert multiplicative prime 3 for every non-degenerate point;
- satisfies a reciprocity law ∑_v inv_v = 0 whose other local terms can be controlled?

Brauer–Manin is the obvious candidate, and docs/08 shows it fails: the degenerate rational points
make the Brauer–Manin set open. So the invariant would have to be **non-abelian**, of étale-homotopy
or descent type. Whether it could exist is the honest frontier.

**Current status.** No candidate invariant is known, and no tool in the literature (checks 1–11)
supplies one. This is where the project stands.

## Addendum: the "non-abelian invariant" candidate is also closed (Dec 6, 2026)
- **Finite descent, étale–Brauer.** B is simply connected (arXiv:2310.12710), so every torsor
  under a finite group comes from the base field. These obstructions therefore reduce to
  Brauer–Manin, which fails (docs/08).
- **Descent on the open surface U = B ∖ (known curves ∪ nodes).** π₁(U) is large, but its covers
  ramify along the known curves. A rational point of U lifts to twists of those covers indexed by
  Kummer classes, i.e. by the twist classes c. That is B1 again.
- **Chabauty–Kim.** π₁^un(B) is trivial. On U, rational points of B are not S-integral for any
  fixed S, because cuboids can reduce into the known curves at arbitrary primes. So the method
  does not apply. This is the same obstruction as Minkowski / Chevalley–Weil in docs/09 §3.

**Conclusion.** Every currently known obstruction theory for rational points falls under B1, B2
or simple connectivity. Settling the problem needs a genuinely new kind of global, Q-specific,
generic argument, and none exists in the literature. The project's further useful outputs are:
- the reductions (Y ⇒ R; GC over Q(i));
- the verified special-locus theorems (A–D, C′);
- the dead-end map (this file).

These are what an expert would need to see.

## Addendum 2 (Dec 6, 2026, ~3:30 PM MST): the pattern behind B1, and a pattern I had missed
New checklist step 4 (look for missed patterns), applied to literature checks 1–12 and docs/01–13.

**Missed pattern: every finiteness tool in the literature needs a bounded set S of bad primes, and the
twist class c is exactly the unbounded part of S.**

| Tool | Where it needs bounded S |
|---|---|
| Faltings / Shafarevich | abelian varieties with good reduction outside S |
| Parshin / Kodaira–Parshin, Lawrence–Venkatesh | the family has good reduction outside S |
| Fan–von Känel (2501.17155) | the model must miss the boundary, so S is automatically bounded |
| Chevalley–Weil, étale descent | covers unramified outside S |
| Chabauty–Kim on open U | S-integral points |

- On B the boundary (degenerate boxes, cusps) is a union of curves inside B. A rational point reduces
  into it at every prime dividing an edge-type quantity, so its bad set is unbounded.
- B1 (twist barrier), the Minkowski / Chevalley–Weil failures and the Fan–von Känel failure are
  **one phenomenon**: points of B reduce into the boundary at arbitrarily many primes.

**A side observation, recorded as a possible lead and then closed.**
- docs/03 shows X(8) = Λ\H with Λ cocompact inside Δ(2,3,8), the unit group of a quaternion *division*
  algebra over Q(√2). So X(8) is also a compact Shimura curve, and in that model the 24 "cusps" are
  the orbit of the order-8 elliptic point.
- In a compact Shimura moduli interpretation every abelian variety has potentially good reduction
  everywhere, so the boundary obstruction disappears.
- But the obstruction comes back as **twists**. The set of abelian varieties over K with potentially
  good reduction everywhere is infinite, closed under twisting by arbitrary characters, and Faltings
  needs actual good reduction outside S. Changing c changes the twist, so the same barrier returns.
- Verdict: no new leverage, but this is the precise reason why.

**What a genuinely new approach must provide, sharpened:** a finiteness or rigidity statement that is
**uniform over all bad-reduction sets S**, i.e. over all twists, and is false over Q(i, √D) (B2).

The only uniform-in-S statements known are of three kinds, and none gives the Q-specific rigidity
needed:
- Mazur / Merel-type torsion and isogeny bounds, which are uniform and Q-specific. They gave
  Theorem D, but only on the isogeny locus.
- Uniform Mordell bounds (Dimitrov–Gao–Habegger), which depend on the rank.
- Counting results (sparsity, polylog coverings).

**Candidate test, kept for the next run.** Is there a uniform, Q-specific, Mazur-type statement about
**pairs** (E, E′) that are 8- or 16-congruent and non-isogenous? An example would be a bound on the
2-adic image of the pair, from Rouse–Zureick-Brown applied to the 2-adic image of E × E′, of the
kind that could exclude the specific "conjugate, anti-symplectic, full level-4" image a cuboid needs.
- Kill test: it must fail for Colman's pair over Q(√−209).
- docs/00 notes that RZB is blind to the cuboid condition for a single curve. The *pair* image
  (E_s and Ē_s as a G_Q-module of rank 4, i.e. A = Res E_s) has not been checked.

**Candidate test, done in the same run: closed (circular).**
- For a cuboid, A = Res_{K/Q} E_s has G_Q-image in GSp₄(Z₂) contained in a specific open subgroup 𝒢:
  - on G_K, the image is diagonal mod 16 under ψ (E_s[16] ≅ Ē_s[16]) and trivial mod 4;
  - complex conjugation acts by the swap twisted by ψ.
- So A is a Q-point of the Siegel modular threefold A₂(𝒢).
- Any Mazur- or RZB-type input would have to classify Q-points of A₂(𝒢) away from special loci. But
  the abelian surfaces of the form Res_{K/Q}(E) form a Humbert-type surface in A₂, and with this level
  structure that surface is the twisted B.
- Also, the mod-16 module W (E_s[16] with descent data) does **not** give a Q-point on a modular
  *curve* X_W(16): conj sends (E_s, α) to (Ē_s, ᾱ), and that is not isomorphic to (E_s, αM), because
  E_s ≇ Ē_s (Theorem D).
- So non-isogeny keeps the problem on a surface. **Theorem D's template (a bounded-level curve with
  known Q-points) cannot apply to the generic case, precisely because of Theorem D itself.**

This last point is a structural explanation of B4: the special-locus method works on the isogenous
locus *because* an isogeny collapses the pair to a single curve. On the complement there is no curve
to collapse to.

## Addendum 3 (Dec 6, 2026, ~2:10 PM MST): the 2-adic tower is saturated (docs/15)
- **Correction.** Addendum 2's "E_s[16] ≅ Ē_s[16]" should read E_s[8] ≅ Ē_s[8]. Near-cuboids are
  8- and **not** 16-congruent (mod-64 trace test). The argument stands at level 8.
- **New barrier B5 (saturation).** Near-cuboids over quadratic fields reach exactly the 2-adic depth a
  Q-cuboid needs (5, i.e. level 8), and the controls show this depth is not automatic. So no 2-adic
  level separates Q from quadratic fields: any 2-adic argument collapses back to B at level 8.
  Combined with B1 (odd primes are twist data), the only places left for a Q-specific obstruction
  are the real place and global (class-number / reciprocity) input.
- **Pattern-check lesson (B3 again).** Trace congruences mod 16 are automatic under full 4-torsion.
  Always run a control pair before reading a congruence depth.
- **B6 (thin-set formulation).** X → Y_ℓ (seven double covers, Y_body = Euler-brick surface) explains
  every quadratic near-cuboid. Q-cuboids = Q-points of Y_ℓ in the thin set {ℓ² is a square}. Deciding
  whether a dense point set meets a thin set is open in general, so this is a framing, not a tool.
  Odd-ℓ trace congruences of near-cuboid pairs are at control level (docs/15 addendum).

## Addendum 4 (Dec 6, 2026, ~3:00 PM MST): random attempts under checklist step 5
1. **Prime residues in the obstruction class** (`scripts/experiments/nearcuboid_sqfprimes.py`, edges ≤ 30 000):
   - Setup: 35 bricks (sqf(D)) and 54 face-type points (sqf(b² + c²)), primes taken mod 16.
   - Result: only residues 1, 5, 9, 13 occur, i.e. p ≡ 1 (mod 4), plus 2. That is forced by D = e² + c²
     (sum of two squares). Residues 1 and 5 (mod 8) both occur, so there is **no hidden constraint**.
   - Dead in one step.
2. **Unit equations uniform in the rank.**
   - Setup: a cuboid is a solution of Σ_j (w_j + w_j⁻¹) = −2 with w_j = e^{2iA_j} in the norm-1
     torus T(Q) of Q(i)/Q, where the A_j are the angles between the space diagonal and the edges.
   - Evertse–Schlickewei–Schmidt bound the number of solutions by a function of the rank of the group
     alone (here ≤ 3), *not* of S. So at first sight this sidesteps B1.
   - **Dead: new barrier B7 (self-generated group).** The bound counts solutions *inside one group*, and
     every solution generates its own rank-≤3 group. To get a contradiction a cuboid would have to force
     more than ~2^{32} non-degenerate solutions into its own group, while its symmetries give 48.
   - Rank-uniform finiteness theorems (ESS, Beukers–Schlickewei, Evertse's S-unit bounds) cannot apply
     unless something else produces many solutions per group. That leads back to heights, i.e. B1.
3. **Recent claimed proof (Yelle, arXiv:2602.00239).** Flawed, and the claim is withdrawn in v2 (docs/02,
   check 14).

## Addendum 5 (Dec 6, 2026, ~3:30 PM MST): the degree barrier and what it demands
**Random attempt (step 5).**
- Hypothesis OD: "X has no non-degenerate points over odd-degree fields". If true, it would have escaped
  B2 (B2 only knew quadratic counterexamples).
- **Killed by the literature:** Bremner (2017) gives perfect cuboids over infinitely many cubic fields
  and over a field of every degree n ≥ 2.

**B2′ (degree barrier).** Every degree n ≥ 2 carries perfect cuboids. A proof must therefore use
[L : Q] = 1 itself: it must be **Mazur-like** (true over Q, false over fields of every higher degree).

**Side observation (B3-type, recorded so it is not re-derived).**
- Edge-type fields Q(√t), t < 0 (11 fields, |t| ≤ 486 591, including Colman's −209) all have ≥ 2
  prime factors and 4 | h.
- But the class-group input comes from the irrational length c itself: u² − c² = a² gives ideals
  (u ± c) with square-class product, i.e. classes in Cl[2].
- A Q-cuboid has no irrational length, so no such mechanism can transfer.

**B8 (no Mazur-type tool on X).**
- The known degree-1 mechanisms:
  - Mazur's rank-0 quotient (Eisenstein ideal) method;
  - Chabauty–Coleman;
  - formal immersion at a fixed prime.
- All of them need a nonconstant map from the variety to an abelian variety, or étale covers.
- X (= B) has q = 0 and π₁ = 1. Any map to a curve of genus ≥ 1 would pull back a nonzero 1-form, so
  there is no Albanese, no étale cover and no map to a positive-genus curve. So **every classical
  degree-1 tool is structurally unavailable on X**, while B2′ says only a degree-1 tool can work.
- The only Q-specific input type left is **classification of Galois images over Q**: Theorem D used
  exactly that, on the isogenous locus.
- For the generic point this would be an RZB-type classification of 2-adic images of *abelian
  surfaces* A = Res_{K/Q} E over Q (GSp₄, image in the normaliser of GL₂ × GL₂, ≡ I mod 4 on G_K,
  with the level-8 gluing). No such classification exists. It is the single concrete
  "degree-1 tool" the problem appears to need.

## Addendum 6 (Dec 6, 2026, ~3:50 PM MST): the missing tool is the problem itself
Addendum 5 named one remaining Q-specific input: an RZB-type classification of 2-adic images of
A = Res_{K/Q} E_s over Q. Literature check 16 found none. On reflection it is **circular**:
- RZB classifies images by finding the rational points of each relevant modular *curve*. It uses
  Chabauty, rank-0 quotients and formal immersion, and it works because those curves have Jacobians.
- For A, the moduli space of abelian surfaces with the cuboid-type level-8 image is the twisted
  Humbert-type surface, i.e. **B itself**. B has q = 0 and π₁ = 1, so it has no Jacobian (B8).
- So "classify the images" for this image type is literally "find B(Q) on the twists": the cuboid
  problem. The other known non-existence technique (Brumer–Kramer: small conductor and discriminant
  bounds) needs bounded ramification, which is B1.

**Consolidated diagnosis after B1–B8.**
- The cuboid problem is an instance of Lang's conjecture (rational points on a simply connected surface
  of general type) for a surface that has points over fields of every degree ≥ 2.
- Every known unconditional Q-specific tool works on curves or on varieties with non-trivial Albanese
  or π₁. The surface has neither, and every reduction to curves found so far is either:
  - special (B4: isogenous locus, étale correspondences, octahedral graphs), or
  - twist-indexed (B1: infinitely many curves).
- **A resolution therefore needs a genuinely new technique for rational points on surfaces with q = 0
  and π₁ = 1.** No such unconditional technique is known for any such surface with points.
- Step-5 random attempts remain worthwhile only if they bring a structure *other than*:
  - a map to a curve or an abelian variety;
  - a 2-adic or ℓ-adic congruence (B5, odd ℓ);
  - a field-uniform statement (B2′).

## Addendum 7 (Dec 6, 2026, ~4:10 PM MST): step-5 attempt with a symmetry structure
**Idea.**
- Euler's derived brick (a, b, c) ↦ (bc, ac, ab) is an involution of the brick surface Y.
- If it lifted to the double cover X (D·D′ a square on Y), it would add an automorphism of X(Q). Symmetry
  is a structure outside the B5–B8 list.
**Result.** It does not lift.
- On 7 primitive bricks, sqf(D) and sqf(D′) are different non-trivial classes, e.g.
  (44, 117, 240): 2929 vs 6434041, and (140, 480, 693): 4321 vs 28249.
- Derivation pairs bricks and **swaps** their obstruction classes. (429, 880, 2340) is the derived brick
  of (44, 117, 240), with classes 6434041 and 2929.
- For a perfect cuboid, D′ = (abc)²(a⁻² + b⁻² + c⁻²) is a square iff a⁻² + b⁻² + c⁻² is one. That is not
  forced, so derivation sends a perfect cuboid to a plain Euler brick.
- Dead: it gives no new automorphism of X. The known automorphisms of X are finite and already used
  (octahedral, docs/11).
