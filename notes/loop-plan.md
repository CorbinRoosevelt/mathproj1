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
