# Independent audit of the fixed-ratio 7/25 argument

**Scope.** This note records an independent exact-rational rerun of the companion audit and a fresh algebraic check of the geometric reduction. It does not upgrade the Magma Mordell–Weil certificate: the reported full-group certification remains user-replayed, not independently rerun by the repository maintainer.

## 1. Elementary reduction for numerator 7

For a reduced edge/body-diagonal ratio (7/n), write the chosen edge and space diagonal as (7k,nk). The opposite face diagonal (m k) must satisfy
[
m^2=n^2-49,qquad (n-m)(n+m)=49.
]
The positive same-parity factor pairs of 49 are ((1,49)) and ((7,7)), giving ((n,m)=(25,24)) and ((7,0)). Since a cuboid has (n>7), only (n=25) survives. Thus every feasible reduced ratio (7/n), except (7/25), is excluded by the opposite face alone.

## 2. Recheck of the rational geometry

Normalize the space diagonal to 1 and write the selected edge as (7/25). If the other edges are (b,c), put (x=25b), (y=25c). The remaining conditions are equivalent to
[
x^2+y^2=576,qquad p^2=x^2+49,qquad q^2=y^2+49.
]
Choosing signs (p>0,q<0) gives (p>7,q<-7), and addition gives (p^2+q^2=674).

The rational circle parametrization
[
p=\frac{25r^2-14r-25}{1+r^2},qquad
q=\frac{7-50r-7r^2}{1+r^2}
]
satisfies (p^2+q^2=674). Its arc conditions are
[
p-7=\frac{2(9r-16)(r+1)}{1+r^2},qquad
q+7=\frac{2(14-50r)}{1+r^2}.
]
Together, (p>7) and (q<-7) imply (r>16/9). Setting
[
u=\frac{y(1+r^2)}2,qquad v=\frac{x(1+r^2)}2
]
gives, by direct factorization,
[
u^2=r(25r-7)(7r+25),qquad
v^2=(r^2-1)(16r+9)(9r-16).
]
The substitutions are reversible on the admissible arc.

With (X=175r,Y=175u), the first equation becomes
[
E:quad Y^2=X(X-49)(X+625),qquad X>2800/9.
]
The second gives another point (Sin E(\mathbb Q)), and the two points satisfy
[
x(S)=f(x(R)),qquad f(X)=-175\frac{X+175}{X-175}.
]
The rational-function identity and the two elliptic substitutions were independently expanded and checked exactly.

## 3. Exact-rational companion audit rerun

I reran `scripts/m214_fixed_7_25_exact_audit.py` using Python's `fractions.Fraction` arithmetic. The run completed successfully and printed:

```text
M-214 exact rational audit: PASS
Configurations: 4096 comparisons: 826 solutions: 0 digits: 45729
```

The run independently verifies:
- the curve equation for (P=(-175,4200)) and the four listed 2-torsion points;
- the two equal-index discriminant factorizations;
- rational Taylor-series bounds used for (log(10)>2.302) and (log(30800)<10.336);
- the 45,729-digit height numerator/denominator maximum for (x(256P));
- the strict rational lower bound (\hat h(P)>1.606), conditional on the supplied CPS upper bound (U<8.422);
- the deduction (|n^2-m^2|<16) from the supplied CPS interval;
- all 4,096 bounded index/torsion configurations, including the 826 admissible exact (x)-coordinate comparisons, with no match.

No floating-point arithmetic is used in this Python audit.

## 4. Remaining proof dependency

The crucial global input is
[
E(\mathbb Q)=\mathbb Z(-175,4200)\oplus(\mathbb Z/2\mathbb Z)^2,
]
with the reported Magma V2.30-1 flags certifying both the rank and the full Mordell–Weil group, together with the CPS height interval
[
-6.8864030669ldots < h(x(Q))-\widehat h(Q)
<8.4214010294ldots.
]
The user-supplied Magma transcript records those outputs. The current audit did not execute Magma and therefore does not independently certify those global inputs. The exact finite search is a proof only after the full Mordell–Weil generation and CPS bounds are established.

Magma's handbook defines the CPS bounds as bounds for naive logarithmic (x)-height minus canonical height; see [Magma handbook, height difference bounds](https://magma.maths.usyd.edu.au/magma/handbook/text/1568). The canonical height convention is the limit (4^{-j}h(x(2^jP))), as used in the height estimate; see [Magma handbook, canonical height](https://magma.maths.usyd.edu.au/magma/handbook/text/1567).

## 5. Status and next task

- **Proved elementary:** all feasible reduced ratios (7/n) with (n\ne25) are excluded.
- **Independently rerun:** the exact-rational height arithmetic and bounded point-pair search in the companion Python script.
- **Still conditional on user-replayed Magma output:** the full Mordell–Weil group and CPS bounds for (E).
- **Not claimed:** unrestricted perfect-cuboid nonexistence.

**Next concrete task:** obtain an independent Magma V2.30-1 replay of `scripts/m214_fixed_7_25_magma_certificate.m`, or replace that dependency with a transparent descent proving the full Mordell–Weil group and a certified height interval.
