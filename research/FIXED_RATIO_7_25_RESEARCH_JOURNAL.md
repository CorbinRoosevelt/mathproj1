# Fixed-ratio 7/25 research journal

**Purpose.** Persistent audit log for the numerator-7 fixed-ratio family. The elementary opposite-face argument leaves only (7/25). Continue from the latest entry; do not silently upgrade user-supplied computational output to an independently reproduced certificate.

## Stable starting point

For a reduced ratio (7/n), the opposite face requires
[
m^2=n^2-49,quad (n-m)(n+m)=49.
]
The only feasible exception is (n=25,m=24). Thus the entire numerator-7 family reduces to the (7/25) case.

The exceptional case is equivalent, after normalizing the body diagonal to 1, to the rational system
[
x^2+y^2=576,quad p^2=x^2+49,quad q^2=y^2+49,
]
with (x,y\ne0). A circle parametrization sends its positive branch to linked points (R,S) on
[
E:Y^2=X(X-49)(X+625)
]
satisfying (x(R)>2800/9) and
[
x(S)=-175\frac{x(R)+175}{x(R)-175}.
]

## Entry 1 — independent exact-rational audit rerun

### What was checked

The existing companion script `scripts/m214_fixed_7_25_exact_audit.py` was rerun using Python's exact `Fraction` arithmetic. It passed:
- 45,729-digit height calculation for (x(256P));
- exact rational Taylor bounds used in the logarithmic estimates;
- rational lower bound (\hat h(P)>1.606), conditional on the supplied CPS interval;
- index bound (|n^2-m^2|<16), conditional on that same interval;
- 4,096 bounded index/torsion configurations and 826 exact admissible (x)-coordinate comparisons, with no solutions.

The geometric substitutions were also re-expanded symbolically: the circle parameter gives the two quartics exactly, and both elliptic maps and the fractional-linear relation agree.

### Evidence boundary

The Magma V2.30-1 transcript is user-supplied and reports
[
E(\mathbb Q)\cong\mathbb Z\oplus(\mathbb Z/2\mathbb Z)^2
]
with free generator ((-175,4200)), and CPS bounds
[
L=-6.8864030669\ldots,quad U=8.4214010294\ldots.
]
This session did not run Magma. Consequently the full Mordell–Weil group and CPS bounds remain user-replayed rather than independently maintained. The 7/25 exclusion is conditional on those global inputs until independently reproduced.

### Closeout

**Proved:** the numerator-7 family has only one possible denominator, (25), after the opposite-face test. The algebraic reduction and exact finite arithmetic audit are checked.

**Computationally rerun:** companion Python audit, 4,096 configurations, 826 exact comparisons, zero matches.

**Unresolved:** independent verification of the full Mordell–Weil group and CPS bounds; alternatively, a self-contained descent can replace Magma.

**Errors corrected:** none found in the audited algebra or exact-rational script.

**Next concrete task:** independently replay the Magma certificate or derive the full Mordell–Weil group and height bounds by descent.
