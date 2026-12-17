# Fixed ratio 7/25 — independent Magma-free closeout

**Closed: fixed ratio 7/25 is impossible.**

This is a fixed-ratio result only. It does not address arbitrary ratios or the
unrestricted perfect-cuboid problem.

## Verified proof chain

1. **Geometric reduction.** The rational-diagonal conditions reduce to linked
   rational points on \(E:y^2=x(x-49)(x+625)\), with
   \(x(R)>2800/9\) and
   \(x(S)=-175(x(R)+175)/(x(R)-175)\). The complete reversible derivation is
   in the main proof, M-214.

2. **Rank one, explicit 2-descent.** The 64 signed squareclass triples are
   tested at \(2^6,5^2,7^2,337\). Exactly eight survive, and all eight are
   exhibited by rational covering points; every other candidate fails at one
   of the four tested primes. This proves the 2-Selmer group has order eight and
   \(\operatorname{rank}E(\mathbb Q)=1\). The standard-library implementation
   is **research/scripts/7_25_two_selmer_exact.py**; the derivation is
   **research/7_25_TWO_SELMER_DESCENT.md**.

3. **Full Mordell–Weil basis, no database.** SageMath 10.10 in proof mode,
   with database lookup disabled, certifies the full mwrank basis and
   saturation. On the reduced minimal model
   \[
   \widetilde E:y^2=x^3-141217x+20035776,
   \]
   the generator is \((17,-4200)\), corresponding to the negative of the
   image of \((-175,4200)\). The mwrank transcript says the points were
   already saturated and the rank and full Mordell–Weil basis were determined
   unconditionally. The rational torsion is exactly \(E[2]\), as independently
   bounded by good reductions \(3,11,13,17\).

4. **Height and finite search.** Sage certifies the absolute Silverman height
   bound \(B=13.372366912947014\ldots<13.373\) on the minimal model. Exact
   rational arithmetic gives a canonical-height lower bound \(>1.606\), a
   fractional-linear height bound \(<11.126\), and hence
   \(|n^2-m^2|\le23\). The equal-absolute-index case is excluded by explicit
   torsion-translation quadratics. The remaining range is
   \(-12\le n,m\le12\), \(|n|\ne|m|\).

5. **Exhaustive exact check.** The standard-library script
   **research/scripts/7_25_no_magma_exact_audit.py** checks all 9,216
   index/torsion configurations using fractions.Fraction. It makes 1,820
   admissible exact \(x\)-coordinate comparisons and finds zero matches.

## Reproducible run

[GitHub Actions job 50130650189 — success](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50130650189)

The successful run executed, in order:
- exact 2-Selmer local sieve;
- exact rational height and 9,216-case point-pair audit;
- SageMath 10.10 / mwrank full-group, saturation, torsion, and Silverman-bound
  certificate.

The key finite-search output was:

~~~text
7/25 exact rational finite-search audit: PASS
x(256P) height maximum digits: 45729
Canonical-height lower bound: > 1.606
Index range: -12 <= n,m <= 12
Bounded configurations: 9216
Admissible exact x comparisons: 1820
Solutions: 0
~~~

The mwrank output includes:

~~~text
points were already saturated.
Generator 1 is [17:-4200:1]
The rank and full Mordell-Weil basis have been determined unconditionally.
Silverman absolute height bound on minimal model: 13.372366912947014
Magma-free Mordell-Weil and height certificate: PASS
~~~

**No Magma commands, outputs, or databases are used in this proof.** The
historical Magma transcript remains in the repository but is not a dependency
of this closeout.
