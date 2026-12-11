# The unramified rational-curve case: only the 32 conics

Status: **PROVED here (unreviewed)**. This settles the "finite Hecke check, still pending"
of `00_prior_findings.md` section 8. The check turns out to be empty: no nontrivial Hecke level can occur.

## Setting
- Box variety S = (X(8) x X(8))/G, with G = (Z/2)^3 acting diagonally.
- A rational curve D on S is x -> (s(x), t(x)) with deg s = a, deg t = b, and with
  s t, (s^2+1)(t^2+1), (s^2-1)(t^2-1) all squares in C(x).
- W: the (Z/2)^3-cover of P^1_x given by sqrt s, sqrt(s^2+1), sqrt(s^2-1) (equivalently, by t).
  It is the normalisation of a component of the preimage of D in X(8)^2, so W -> X(8)^2 is birational
  onto its image, and the two projections p_1, p_2 : W -> X(8) have degrees a and b.
- M: the number of branch points of W -> P^1_x (the points where the common parity vector is nonzero).
- `01_verification_report.md`, step 3 shows M >= 2 max(a,b) + 4, and that the **unramified case** M = 2a + 4 = 2b + 4
  is exactly the case where p_1 and p_2 are both étale.

## Arithmetic input (verified in `scripts/triangle238.gp` and a PARI check)
1. Delta = Delta(2,3,8). Its invariant quaternion algebra is A = (-3, sqrt 2) over F = Q(sqrt 2),
   ramified exactly at the prime p2 = (sqrt 2) and at one real place.
2. Delta^(2) = Delta(3,3,4) is contained in O^1/{+-1} for a maximal order O (traces are integral), and the
   covolumes agree: vol(O^1) = 8 pi d_F^{3/2} zeta_F(2) (N p2 - 1)/(4 pi^2)^2 = pi/6 = 2 area(Delta).
   Hence **Delta^(2) = O^1/{+-1}**.
3. X(8) = Lambda\H with Lambda normal and torsion-free in Delta (Delta/Lambda = PSL_2(Z/8), order 192).
   The 24 cusps of X(8) form the image of C = Delta . z_8, the orbit of the order-8 elliptic point.
   Under Delta^(2), C is a single orbit and Stab(z_8) = S is cyclic of order 4.
4. z_8 is a CM point for L = F(zeta_8) = Q(zeta_8), via an embedding iota_0 with iota_0(O_L) in O.
   A point w of H lies in C iff its stabiliser contains iota'(zeta_8), where iota' is an embedding with iota'(O_L) in O.

## Theorem
In the unramified case a = b = 1. Hence the rational curves are exactly the 32 conics:
t in {s, -s, 1/s, -1/s}, with 8 lifts each (`scripts/degree_one_curves.py`).

## Proof
**(i) W is a Hecke curve.** g(W) = 2M - 7 = 4a + 1 >= 2, and p_1, p_2 are étale, hence local
isometries for the hyperbolic metrics. So W = Pi\H with Pi contained in Lambda, the lift of p_1 is the identity, and
the lift of p_2 is some gamma in PSL_2(R) with gamma Pi gamma^{-1} contained in Lambda. Then gamma commensurates
Lambda, so gamma lies in the commensurator of Delta^(2), which is the image of A^*_+ (A arithmetic).
Put Gamma' = Delta^(2) ∩ gamma^{-1} Delta^(2) gamma. Then Pi is contained in Gamma'.

**(ii) The cusp-incidence density.** Let
N = #{ w in W : p_1(w), p_2(w) both cusps } = #{ z in Pi\C : gamma z in C }.
Write C = Delta^(2) z_8 and D = { delta in Delta^(2) : gamma delta z_8 in C }.
- D is left Gamma'-invariant: for g in Gamma', gamma g gamma^{-1} lies in Delta^(2) and preserves C.
- D is right S-invariant.
- Pi is torsion-free, so S acts freely on Pi\Delta^(2).
Therefore N = #(Pi\D)/4 and 24a = #(Pi\C) = #(Pi\Delta^(2))/4. Since D and Delta^(2) are unions of
Gamma'-cosets,

  N / (24 a) = #(Gamma'\D) / [Delta^(2) : Gamma'] = r / psi,

where psi = [Delta^(2) : Gamma'] is the degree of the Hecke correspondence and r is the number of its
indices delta with gamma delta z_8 in C.

**(iii) Local count.** Strong approximation (A is indefinite, and F has narrow class number 1) identifies
Gamma'\Delta^(2) with a product of local coset spaces. Normalise gamma, up to F^*, to be primitive of level n
(with the p2-part a normaliser element: in the division algebra at p2 every element normalises O_p2,
so the local index is 1 and the cusp condition holds automatically there).
- If gamma delta z_8 is in C, the stabiliser of that point is iota'(L^*) with iota' = (gamma delta) iota_0 (gamma delta)^{-1},
  and its order-4 elements iota'(zeta_8^{+-1}) lie in O. So the lattice O gamma delta is stable under
  right multiplication by iota_0(zeta_8), i.e. the index is S-fixed.
- At p | n (p not p2, M_2 locally), the S-fixed cyclic sublattices of index p^k are the iota_0(zeta_8)-eigenlines:
  2 if p splits in L/F (N p = 1 mod 8), and 0 if p is inert.
Hence r <= 2^{omega(n)}, with r = 0 if some p | n is inert in L, while psi = prod N p^k (1 + 1/N p).

**(iv) Counting cone points.** W -> W/G = P^1_x has M = 2a + 4 branch points, each with 4 preimages
fixed by an involution of G. Those preimages are pairs of cusps, so N >= 4M = 8a + 16. Hence

  r / psi = N/(24a) >= (a+2)/(3a) > 1/3.

If n != (1): every prime with r != 0 has N p = 1 (mod 8), so N p >= 9 (3 is inert in Q(sqrt 2), with norm 9) and
r/psi <= prod 2/(N p + 1) <= 2/10 < 1/3. Contradiction.

So n = (1). Then Gamma' = Delta^(2), so gamma normalises Delta^(2), and the normaliser of Delta^(2) is Delta,
because Delta(2,3,8) is maximal. Since Lambda is normal in Delta, p_2 = phi_gamma o p_1 for an automorphism phi_gamma of X(8).
The image of W in X(8)^2 is then the graph of phi_gamma, and W maps birationally onto it, so a = deg p_1 = 1. QED.

## Remarks
- Relation to the literature (`02_literature.md`, second check): Stoll–Testa Lemma 7.7 gives only
  C.E >= 8 for non-conic rational curves, i.e. it excludes M = 6. This theorem excludes the whole étale family M = 2a+4.
  No prior use of this Hecke-density argument was found.
- The density identity N/(24a) = r/psi is the "fixed-point" heuristic of the addendum to
  `01_verification_report.md`, now exact.
- Only the **unramified** case is settled. The general case 2 max(a,b) + 4 < M is still open.
  W is then a genuinely ramified correspondence on X(8)^2, with no group-theoretic description.
- This should be checked by an expert before being relied upon. The points that most need checking:
  the identification Delta^(2) = O^1 (covolume check), and the local count at split primes.

## Addendum (Dec 6, 2026, ~12:15 AM MST): curves of any genus, unramified case
**Theorem C′ [PROVED here, unreviewed].** Let D ⊂ B be an irreducible curve of geometric genus g_D. Let W be its lift to X(8)² (normalisation of a component of the preimage), and suppose both projections p₁, p₂ : W → X(8) are étale (the *unramified case*), of degrees a, b. Then:
1. If g_D ≤ 1, then D is one of the 32 conics. **There are no unramified elliptic curves on B.**
2. In general, either the Hecke level is n = (1) and D is the image of the graph of an automorphism of X(8) commuting with G (so g_D = 0), or a ≤ 5(g_D − 1). So for each genus there are only finitely many possible Hecke degrees, and unramified curves of genus g_D on B lie on Hecke correspondences of bounded degree.

*Proof.* As in the main theorem, with W/G = D in place of P¹_x.
- **Genus of W.** W → D is Galois with group (Z/2)³ and M branch points, each with 4 preimages of ramification index 2. So 2g(W) − 2 = 8(2g_D − 2) + 4M.
- **p₁ étale.** 2g(W) − 2 = 8a, so M = 2a − 4g_D + 4.
- **Incidences.** Each branch point has 4 preimages fixed by a nontrivial element of G. Those map to cusps under both projections, so N ≥ 4M. The density identity gives
  r/ψ = N/(24a) ≥ (2a − 4g_D + 4)/(6a) = 1/3 − (4g_D − 4)/(6a).
- **The Hecke bound.** The local count of steps (iii)–(iv) is unchanged. If n ≠ (1), then r/ψ ≤ 2/10, which needs (4g_D − 4)/(6a) ≥ 2/15, i.e. a ≤ 5(g_D − 1).
  - For g_D ≤ 1 the left side is ≥ 1/3 > 1/5, a contradiction. So n = (1).
- **The case n = (1).** p₂ = φ_γ ∘ p₁ with φ_γ ∈ Aut X(8), and W maps birationally onto the graph, so a = 1.
  - The (Z/2)³ acting on W is the diagonal ΔG, so φ_γ commutes with G, and D = W/ΔG ≅ X(8)/G = P¹.
  - So D is rational, one of the 32 conics (`scripts/degree_one_curves.py`). □

**Remark.** This settles the unramified part of the genus-1 half of Stoll–Testa's question (classify curves of genus ≤ 1 on B). The ramified case (some p_i branched) remains open for both genus 0 and 1. Stoll–Testa's bound (rational curves have degree ≤ 176) makes the genus-0 ramified case a finite problem.
