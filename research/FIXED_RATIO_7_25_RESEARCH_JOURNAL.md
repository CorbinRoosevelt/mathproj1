# Fixed-ratio 7/25 research journal

**Status: closed.** The fixed ratio \(7/25\) is excluded by the Magma-free
proof recorded in M-214. The unrestricted perfect-cuboid problem remains open.

## Stable starting point

For a reduced ratio \(7/n\), the opposite face requires
\[
m^2=n^2-49,\qquad (n-m)(n+m)=49.
\]
The only feasible exception is \(n=25,m=24\). Thus the numerator-7 family
reduces to \(7/25\).

The exceptional case is equivalent, after normalizing the body diagonal to 1,
to the rational system
\[
x^2+y^2=576,\qquad p^2=x^2+49,\qquad q^2=y^2+49,
\]
with \(x,y\ne0\). A circle parametrization sends its admissible branch to
linked points \(R,S\) on
\[
E:y^2=x(x-49)(x+625)
\]
with \(x(R)>2800/9\) and
\[
x(S)=-175\frac{x(R)+175}{x(R)-175}.
\]

## Entry 1 — initial exact-rational audit

The earlier audit reran the original finite point-pair check on the original
Weierstrass model. It found 4,096 configurations, 826 exact comparisons, and
no solutions. At that time the full Mordell–Weil basis and CPS bounds were
still user-replayed Magma outputs, so that version was explicitly conditional.

## Entry 2 — Magma-free rank and full-group certification

An exact 2-Selmer computation now proves rank one independently. It enumerates
64 signed squareclass triples, checks primitive local solubility modulo
\(2^6,5^2,7^2,337\), and leaves exactly eight classes. Explicit rational
covering points show all eight are globally soluble; every other candidate
fails at one of the four tested primes. See
**research/7_25_TWO_SELMER_DESCENT.md** and
**research/scripts/7_25_two_selmer_exact.py**.

SageMath 10.10, proof mode, database lookup disabled, and the mwrank library
certify the full Mordell–Weil basis and saturation. On the minimal model
\[
y^2=x^3-141217x+20035776
\]
the generator is \((17,-4200)\). Good-reduction counts at \(3,11,13,17\)
bound the torsion exactly by the four 2-torsion points. Sage also certifies
the absolute Silverman height bound \(B<13.373\).

## Entry 3 — final exact finite exclusion

The minimal-model coordinate is \(Z=X+192\), and the linked-point map is
\[
F(Z)=\frac{17Z-67489}{Z-367}.
\]
Its matrix and adjugate row sums are at most 67,856, giving
\[
|h(F(Z))-h(Z)|<11.126.
\]
The exact 45,729-digit height calculation gives
\(\widehat h(P)>1.606\). Together with the absolute Silverman bound this
forces \(|n^2-m^2|\le23\), hence \(|n|,|m|\le12\) when their absolute values
differ. The equal-absolute-index case is eliminated algebraically.

The exact rational audit checks 9,216 index/torsion configurations and
performs 1,820 admissible comparisons; none match. The successful complete
Magma-free run is [GitHub Actions job 50130650189](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50130650189).
The standard-library finite audit is
**research/scripts/7_25_no_magma_exact_audit.py**; the Sage certificate is
**research/scripts/7_25_sage_certificate.sage**.

## Closeout

- **Proved:** no rational cuboid configuration has fixed ratio \(7/25\).
- **No Magma:** SageMath/mwrank plus exact standard-library Python scripts.
- **CI:** all steps passed in the linked workflow run.
- **Scope:** fixed ratio only; the unrestricted perfect-cuboid problem remains
  open.

No further work on this fixed-ratio case is required unless an independent
review finds an error in the proof or certificate.
