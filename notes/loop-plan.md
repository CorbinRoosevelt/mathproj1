# Autonomous loop: running plan

Each round ends by updating this file. Criteria for choosing what to try next:
- **Uniform in p.** No case-by-case proofs of infinite families.
- **Elliptic-free.**
- **Not already known to fail**: check the literature first.
- **A short path to a checkable statement**: computation or Lean.

## Closed or parked tracks
- **Hurwitz–Klein + Zhang (the brief's route).** Vacuous: rank J₀(ℚ) > 0 (Gross–Rohrlich).
- **Generic Fermat quotients, rank 0.** Closed by root numbers, except class (1,1).
- **Bartolomé–Mihăilescu / Mihăilescu 2025.** Lemma 5 gap; at p = 7 it is equivalent to SFLT₇.
- **SFLT₇ descent.** Parked (round 1). The local part is classical; the global part is
  per-p Chabauty.

## Closed in round 2
- AHBF / Krasner / Thaine-style density routes: barrier 2 (`notes/ahbf-frontier.md`).

## Queue for round 2 (done)
1. **Map the elliptic-free uniform frontier**, with exact statements and where each method
   stops:
   - Adleman–Heath-Brown–Fouvry: first case for infinitely many p (sieve plus Sophie
     Germain-type criteria).
   - Thaine and Euler systems of cyclotomic units (class-group control, uniform).
   - Terjanian (even exponents, first case).
   - The Wieferich/Mirimanoff criteria and their limits (Granville–Monagan).
2. **Look for a gap between two uniform results that might combine**, e.g. a density-one
   statement plus a complementary criterion. Check that nobody has already combined them.
3. **Drop anything that needs Vandiver's conjecture**, or the absence of primes that are
   Wieferich to many bases at once.

## Queue for round 3 (screen against the brief's barrier map FIRST)
Candidate: Fontaine–Schoof-type nonexistence ("no finite flat group schemes / abelian varieties
over Z[1/N]"), via discriminant bounds, applied to the p-torsion of a *higher-dimensional*
Frey-type variety. This is allowed by the brief: no modularity. It uses Minkowski/Odlyzko,
which is specific to Z.
- Known obstruction to check: Fontaine's bound on the root discriminant, rd < p^{1+1/(p-1)},
  grows with p, while Odlyzko's lower bounds are constant (about 22.3, or 44.7 under GRH).
  So this works only for small p.
- The question: does extra structure (an RM/CM action; ordinary at p; the RM field
  Q(zeta_p)^+) let one pass to a subquotient whose field has p-independent root
  discriminant? If not, close it quickly.

## Closed in round 3
- Discriminant-bound nonexistence (Fontaine–Schoof–Odlyzko): Q(zeta_p) ⊂ K makes rd grow
  like p, while Odlyzko's bounds are constant. Small p only.
- McCallum–Chabauty: the second case needs saturation of A(Q) in A(Q_p). The obstruction is
  an unramified extension in some eigenspace of Cl(Q(zeta_p))[p] (barrier 5a); the first
  case gets only counting bounds (barrier 2).

## Queue for round 4
1. **Quick computation.** Work out the eigencharacter j(a,b,c,m) of the obstruction in
   McCallum's Remark 1. If its parity is forced *plus* for every m (or for a suitable
   choice of (a,b,c)), the second case reduces to p ∤ h⁺ (Vandiver), a single uniform
   statement. That would be a clean reduction, not a proof, and needs a literature check
   (Vandiver's second-case criteria may already say it).
2. **Otherwise**, re-examine the brief's viability test (v), "use something specific to Z",
   for a fresh global ingredient: the Arakelov/Faltings-height identity for CM abelian
   varieties (averaged Colmez, now a theorem) applied to the Fermat-quotient CM Jacobians
   with a rational point. Screen it against barrier 2 and abc (5b) first.

## Closed in round 4
- McCallum's obstruction eigenspace: it is ω^{t_j}, with t_j the twists of the integral
  Mordell–Weil lattice. That is circular and forces no parity (barrier 5a).
- Faltings heights / Colmez: barrier 5b. Test (v) analysis: notes/round4.md §C.

## Queue for round 5: the Catalan → FLT transfer gap
Mihăilescu's proof of Catalan (2002–04) is a **successful, uniform, elliptic-free cyclotomic
proof** of a two-exponent equation. Ingredients:
- Stickelberger annihilation;
- Thaine's theorem for the q-part of Cl(Q(ζ_p)^+), with q ≠ p ("tame");
- double-Wieferich conditions;
- archimedean smallness of ζ/x.

Task:
1. List each step and test whether FLT supplies the same input.
2. The candidate gaps are (a) tame q ≠ p versus wild q = p, and (b) archimedean smallness.
   In FLT the relative smallness is only about (x/y)^p/p.
3. Literature check: Bilu's Bourbaki exposés, the Bilu–Bugeaud–Mignotte book, and
   Mihăilescu's remarks on FLT. Is the transfer failure documented? Look for a reasonable
   step nobody seems to have tried.

## Closed in round 5
- Catalan → FLT transfer: it needs tameness (q ≠ p) and archimedean smallness; FLT has
  neither. See notes/round5-catalan-transfer.md.

## Round 6 plan
Consolidate everything into a single **barrier atlas**: every route tried in this project,
the exact step where it fails, and the barrier label from the brief. This is a deliverable
for the user and a filter for future ideas. Then decide honestly whether any lead remains
that is worth a further round. If none, stop the loop with a summary rather than churn.

## Round 6: loop stopped
I built the barrier atlas (notes/barrier-atlas.md) and checked the three "what would change
the picture" items:
- Archimedean smallness for balanced solutions: closeness only at primes ℓ | xyz gives a
  Vojta/Roth-type inequality (5b).
- Group schemes over ℤ[1/2] uniformly in p: Serre level 2, weight 2, which needs modularity.
- Eigenspace control for all p: stronger than Vandiver.

No uniform, elliptic-free lead remains, so I stopped the loop rather than churn. Restart
criteria:
- a new idea that names an ingredient failing in every viability test (i)–(vii); or
- a bounded concrete task, e.g. SFLT₇ (A)–(C) by Chabauty given Magma, or a formal write-up
  of any closure.
