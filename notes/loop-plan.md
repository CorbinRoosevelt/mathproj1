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

## Queue for round 2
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
