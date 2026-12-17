# Fixed edge-to-space-diagonal ratio ledger

**Purpose.** This file collects fixed-ratio exclusions for a hypothetical perfect cuboid. It is a claim ledger, not a claim that the unrestricted perfect-cuboid problem is solved. Each entry records the exact range of denominators, the proof mechanism, and any exceptional denominator.

## Conventions and common reduction

A perfect cuboid has positive integer edges \(a,b,c\), all three face diagonals integral, and an integral space diagonal \(d\). We consider a chosen edge and its ratio \(a/d=r/n\), with \(r,n\) positive and coprime.

Because \(b,c>0\), necessarily \(d>a\), so \(n>r\). After dividing all seven lengths by their common edge gcd, we may assume the edges are primitive. If \(a=rk\) and \(d=nk\), the face diagonal \(f\) on the face opposite \(a\) must satisfy
\[
 f^2=b^2+c^2=d^2-a^2=(n^2-r^2)k^2. \tag{0.1}
\]
Thus \(n^2-r^2\) must be a square in \(\mathbb Z\): if \((f/k)^2\) is an integer, then the rational number \(f/k\) is in fact an integer.

The elementary part of the ledger is therefore controlled by the integer-square equation
\[
m^2=n^2-r^2,\qquad (n-m)(n+m)=r^2. \tag{0.2}
\]
When (0.2) has no solution with \(m\geq0\), (0.1) is already impossible. The few exceptional square cases require additional face-diagonal information.

## Summary table

| Numerator \(r\) | Denominator range | Status | Main reason |
|---|---:|---|---|
| \(1\) | \(n\geq2\) | Excluded | \(n^2-1\) lies strictly between consecutive squares |
| \(2\) | \(n\geq3\) | Excluded | \((n-m)(n+m)=4\) has no admissible solution |
| \(3\) | \(n\geq4,\ n\ne5\) | Excluded | The only exceptional square case is \(n=5\) |
| \(3\) | \(n=5\) | **Excluded** | Two-factor branch split reduces either case to a positive square coordinate on a rank-zero elliptic curve |
| \(4\) | \(n\geq5,\ n\ne5\) | Excluded | The only exceptional square case is \(n=5\) |
| \(4\) | \(n=5\) | **Excluded** | Two-factor squarefree descent leaves two branches, both excluded by the audited quartic and 2-isogeny descent |
| \(7\) | \(n=25\) | User-replayed Magma certificate; independent maintainer replay pending | Linked rational points on \(Y^2=X(X-49)(X+625)\), height bound, exact finite search |
| \(11\) | \(n=61\) | Open after audit | Exact simultaneous-Pythagorean system; local condition \(399\mid ab\) |


The rows for \(r=4\) together exclude every reduced ratio \(4/n\) with \(n>4\). Ratios that are not reduced must first be simplified; for example \(4/6=2/3\), which is covered by the \(r=2\) row.

---

## 1. Numerator \(1\): every \(1/n\) is impossible

**Claim.** No perfect cuboid has a chosen edge-to-space-diagonal ratio \(1/n\) for any integer \(n\geq2\).

Write \(a=k\), \(d=nk\). Equation (0.1) gives
\[
 f^2=(n^2-1)k^2.
\]
Hence \(n^2-1\) would have to be a perfect square. But for every \(n\geq2\),
\[
 (n-1)^2<n^2-1<n^2,
\]
so it lies strictly between consecutive integer squares. Contradiction.

The value \(n=1\) is not a possible cuboid ratio in the first place: \(d>a\) because the other two edges are positive.

**Status:** complete elementary proof for the entire family.

## 2. Numerator \(2\): every \(2/n\) is impossible

**Claim.** No perfect cuboid has a chosen edge-to-space-diagonal ratio \(2/n\) for any integer \(n\geq3\).

Write \(a=2k\), \(d=nk\). Then
\[
 f^2=(n^2-4)k^2,
\]
so \(m^2=n^2-4\) for some integer \(m\geq0\). Factoring gives
\[
 (n-m)(n+m)=4.
\]
The two factors are positive integers of the same parity. The only same-parity factor pair of \(4\) is \((2,2)\), which gives \(n=2,m=0\), contrary to \(n\geq3\). Thus no admissible square exists.

**Status:** complete elementary proof for the entire family.

**Example of simplification:** \(4/6\) reduces to \(2/3\), so it is excluded here.

## 3. Numerator \(3\): every \(3/n\) is impossible

### 3.1 All denominators except \(n=5\)

**Claim.** If \(n\geq4\) and \(n\ne5\), ratio \(3/n\) is impossible from the opposite face diagonal alone.

The necessary square equation is
\[
m^2=n^2-9,\qquad (n-m)(n+m)=9.
\]
The positive factor pairs of \(9\) with the same parity are \((1,9)\) and \((3,3)\). They give respectively
\[
(n,m)=(5,4),\qquad (3,0).
\]
Only \(n=5\) lies in the feasible range \(n\geq4\). Therefore all \(n\geq4\), \(n\ne5\), are excluded.

### 3.2 The exceptional denominator \(n=5\): excluded

The former modulo-5 proof was invalid and remains withdrawn. It is replaced by the proof in [FIXED_RATIO_3_5_IMPOSSIBILITY.md](FIXED_RATIO_3_5_IMPOSSIBILITY.md).

The exact simultaneous-square system is
\[
a^2+b^2=H^2,\quad M^2=25a^2+9b^2,\quad N^2=9a^2+25b^2,\quad \gcd(a,b)=1.
\]
Take \(a\) odd and \(b\) even. Factoring both identities
\[
M^2+16b^2=N^2+16a^2=25H^2
\]
gives two common squarefree factors \(e,e'\in\{1,5\}\), with
\[
b=e xy,\quad 5H=e(x^2+4y^2),\qquad
a=e'uv,\quad 5H=e'(u^2+4v^2),
\]
where \(x,u\) are odd, \(y\) is even, and \(u,v\) are odd. Modulo \(8\), the case \((e,e')=(1,1)\) is impossible; coprimality excludes \((5,5)\). Thus the only cases are \((5,1)\) and \((1,5)\).

In the first case,
\[
a^2=(x^2-y^2)(x^2-16y^2);
\]
in the second,
\[
b^2=(u^2-v^2)(u^2-16v^2).
\]
In each case a gcd and modulo-\(8\) argument forces both factors to be integer squares. Writing the roots as \(R>S>0\) gives a rational point with \(X=t^2>0\) on
\[
E:\quad Y^2=X(X+9)(X+25).
\]

A hand-checked 2-isogeny descent proves \(\operatorname{rank}E(\mathbb Q)=0\). An essential detail is that the dual curve \(E':y^2=x(x-4)(x-64)\) has possible positive descent classes \(1,2\); class \(2\), not excluded by the real-locus argument alone, is ruled out modulo \(3\). Reduction at \(7,11\) then gives the complete rational-point set, whose only positive \(x\)-coordinate is \(15\), not a rational square. This contradicts \(X=t^2>0\). Full two-branch proof and descent audit: [FIXED_RATIO_3_5_IMPOSSIBILITY.md](FIXED_RATIO_3_5_IMPOSSIBILITY.md).

**Status:** \(3/5\) is excluded. Together with §3.1, every feasible ratio \(3/n\) is now excluded.

## 4. Numerator \(4\): every \(4/n\) is impossible

### 4.1 All denominators except \(n=5\)

The necessary square equation is
\[
m^2=n^2-16,\qquad (n-m)(n+m)=16.
\]
The positive same-parity factor pairs of \(16\) are \((2,8)\) and \((4,4)\). They give
\[
(n,m)=(5,3),\qquad (4,0).
\]
Since a cuboid requires \(n>4\), the only feasible exceptional denominator is \(n=5\). Hence every \(4/n\) with \(n\geq5\), \(n\ne5\), is excluded by the opposite face diagonal alone.

### 4.2 The exceptional denominator \(n=5\): excluded

The former M-211 proof was invalid because it incorrectly claimed that \(-1\) is a nonsquare modulo \(5\). That original argument remains withdrawn. The theorem is now proved by a different, complete branch analysis.

Starting from
\[
a^2+b^2=H^2,\quad M^2=25a^2+16b^2,\quad N^2=16a^2+25b^2,
\]
factor both weighted-square identities. Their common squarefree parts \(d,d'\) divide \(15\), and the modulo-\(16\) comparison and coprimality leave six pairs. A modulo-\(3\) argument eliminates \((1,1)\); the three pairs with \(3\mid d\) are impossible because \(5H=d(x^2+y^2)\) forces \(3\mid H\), contrary to primitivity of \(a^2+b^2=H^2\). Thus only
\[
(d,d')=(1,5)\quad\text{or}\quad(5,1)
\]
remain.

In these two cases exactly one of \(a,b\) is divisible by \(5\), and \(5\nmid H\). The two other face diagonals then give two primitive Pythagorean triples with common hypotenuse \(H\). Euclid parametrization in both parity cases yields
\[
q^2=25p^4+14p^2+25,\qquad p>1.
\]
A hand-checked 2-isogeny descent on \(E:y^2=x(x-64)(x+36)\) proves rank zero and determines all eight rational points; the inverse quartic parameter is only \(0,\pm1\), never \(p>1\). This contradiction excludes both surviving branches.

Full proof, residue audits, point counts, and rational-point substitutions: [4/5 factorization and elliptic descent](FIXED_RATIO_4_5_FACTOR_AUDIT.md). The old M-211 argument remains annotated as withdrawn; the present proof is independent of its invalid first step.

**Status:** \(4/5\) is excluded. Together with §4.1, every feasible ratio \(4/n\) is now excluded.
## 5. Numerator \\(5\\): all feasible ratios except \\(5/13\\) are excluded; \\(5/13\\) remains open

### 5.1 The elementary denominator reduction

For a reduced ratio \(5/n\), feasibility requires \(n>5\). The opposite-face condition is
\[
m^2=n^2-25,\qquad (n-m)(n+m)=25.
\]
The positive factor pairs of \(25\) with the same parity are \((1,25)\) and \((5,5)\). They give
\[
(n,m)=(13,12),\qquad(n,m)=(5,0).
\]
The second is the infeasible boundary \(n=5\). Thus every feasible denominator \(n>5\), except \(n=13\), is ruled out by the opposite face diagonal.

### 5.2 The exceptional ratio \(5/13\): reduced simultaneous-square system

The elementary square-gap argument leaves only \(5/13\). The following reduction sets up the unresolved genus-two lifting problem; the attempted rank-zero obstruction in [the correction note](FIXED_RATIO_5_13_IMPOSSIBILITY.md) was withdrawn.

Assume a primitive perfect cuboid has
\[
a=5k,\qquad d=13k.
\]
The opposite face diagonal gives
\[
b^2+c^2=144k^2.
\]
Modulo \(3\), a sum of two squares is zero only when both terms are zero, so \(3\mid b,c\). Write \(b=3B,c=3C\). Then
\[
B^2+C^2=16k^2.
\]
Modulo \(16\), the only way two square residues sum to zero is \(0+0\), so \(4\mid B,C\). Write
\[
b=12U,\qquad c=12V.
\]
It follows that
\[
\boxed{U^2+V^2=k^2.} \tag{5.1}
\]

Moreover \(\gcd(U,V)=1\): a prime dividing both \(U,V\) also divides \(k\) by (5.1), and hence divides all three edges \(5k,12U,12V\), contradicting primitivity. Thus \(U,V\) are coprime and of opposite parity.

Let \(x,y\) be the two face diagonals involving the edge \(a=5k\). Their integrality requires
\[
x^2=25k^2+144U^2,\qquad
y^2=25k^2+144V^2.
\]
Using (5.1), these become
\[
\boxed{
x^2=169U^2+25V^2,\qquad
y^2=25U^2+169V^2,\qquad
U^2+V^2=k^2,
}
\tag{5.2}
\]
with positive coprime \(U,V\) of opposite parity.

Conversely, any positive integer solution of (5.2) gives the three face-diagonal conditions and space diagonal for the candidate edges \((5k,12U,12V)\). Thus (5.2) is an exact equivalent Diophantine system for this ratio after the stated normalization.

A paired factorization of the two face-diagonal equations gives squarefree parameters \(d,d'\mid15\), then eliminates the 3-divisible factors and the \((5,5)\) pair, leaving \((d,d')=(1,1),(1,5),(5,1)\); see [the factorization audit](FIXED_RATIO_5_13_FACTOR_AUDIT.md). A finite residue sieve through \(p\le500\) proves \(11,134,893\mid UV\). A coprime Gaussian parametrization gives \(k=m^2+n^2\), and the full unit/conjugate audit strengthens \(36\mid AB\) to \(72\mid AB\), where \(A=m^2-n^2\), \(B=2mn\). Thus either \(A=9a,B=8b\) or \(A=a,B=72b\), and the resulting square products have factor gcd supported on \(5,13\). Splitting those factors gives smooth genus-one coverings (two quadrics in \(\mathbb P^3\)) with common Jacobian \(E_0:y^2=x(x+65^2)(x+97^2)\), whose rational torsion has order 8 and whose rank is proved exactly 1 by a 2-isogeny descent and an explicit non-torsion point. Exact local enumeration modulo 32 and 97² removes four of the nine coprime squarefree pairs \((d,e)\), leaving five pairs in each normal form/sign; all five pass the projective tests modulo every prime \(p\le500\) and the recorded higher prime powers. The original branch \((d_0,d'_0)=(1,1)\) is eliminated by a modulo-25 contradiction. The two asymmetric branches force at least one new squarefree part to contain \(5\), removing the new pair \((1,1)\); four new pairs \((1,65),(5,13),(13,5),(65,1)\) remain. The product-only quotient has positive rank, and each of the four remaining full coverings has a rational boundary point and rank-one Jacobian, hence infinitely many rational points. A bare rational-point nonexistence argument cannot finish the case. These are still necessary reductions only; the rank-one result describes the auxiliary Jacobian and does not exclude all primitive solutions of (5.2). A proposed elliptic obstruction was withdrawn after correcting a twist error; see the audit note [FIXED_RATIO_5_13_IMPOSSIBILITY.md](FIXED_RATIO_5_13_IMPOSSIBILITY.md).


Further exact progress (2026-12-17) is documented in [the full-cover map/genus-five note](research/5_13_FULL_COVER_E0_AND_GENUS5.md) and checked by [its standard-library script](research/scripts/5_13_full_cover_E0_maps.py). All sixteen remaining full-cover models map birationally to E0; positivity is exactly -9409<x<-6305, y>0. Restoring the omitted Pythagorean condition on the Gaussian legs gives a universal genus-three curve C3, genus-five quotient C5, and genus-nine fiber product X9. Every original solution gives a point on C5 in that interval and a lift to X9. The genus-five quotient C5 further maps to the genus-two curve C2: v^2=tau((tau-5184)^4+18720^2*tau^2), with the positive region 0<tau<1024 and v<0. J(C2) is isogenous to E+ x E-. Exact 2-isogeny descents give rank(E+)=1 and rank(E-)=2, so rank J(C2)=3; ordinary genus-two Chabauty does not apply. The quotient and exact rank certificates are in research/5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md, research/5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md, and their scripts. This open status remains. The attempted rank-zero elliptic obstruction was withdrawn after correcting the twist; see the audit note [FIXED_RATIO_5_13_IMPOSSIBILITY.md](FIXED_RATIO_5_13_IMPOSSIBILITY.md).

Attribution correction: the earlier 5/13 diagonal genus-five/Stoll route used coefficients 61^2,11^2 and belongs to 11/61. It is preserved as FIXED_RATIO_11_61_GENUS5_COVERING_LITERATURE_ROUTE.md and is not evidence for 5/13.

**Status:** all feasible reduced ratios \\(5/n\\) with \\(n\\ne13\\) are excluded by the opposite-face square argument; the exceptional 5/13 case remains open.


## 6. Numerator \(7\): the exceptional denominator \(25\)

For \(r=7\), the opposite-face condition is
\[
m^2=n^2-49,\qquad (n-m)(n+m)=49.
\]
The factor pair \((1,49)\) gives \((n,m)=(25,24)\), so \(7/25\) is an exceptional case not eliminated by the opposite face alone.

M-214 reduces the remaining face-diagonal conditions to linked rational points on
\[
E:\quad Y^2=X(X-49)(X+625),\qquad
x(S)=-175\frac{x(R)+175}{x(R)-175},\quad x(R)>2800/9.
\]
The user-replayed Magma V2.30-1 computation gives a certified full Mordell–Weil group
\(\mathbb Z\oplus(\mathbb Z/2)^2\), with free generator \((-175,4200)\).
CPS height bounds reduce the unequal-index cases to \(|n|,|m|\le8\);
the equal-index cases are excluded by explicit torsion-translation quadratics.
An exact-rational audit checks all 4,096 bounded index/torsion configurations
and finds no admissible pair.

**Evidence status:** the user has replayed the full-group, CPS-height, finite-search,
and equal-index discriminant commands in Magma V2.30-1; verbatim output is archived.
The exact rational height inequalities and bounded point-pair enumeration have
also been independently checked in Python. The Magma computations have not been
independently rerun by the repository maintainer. See [M-214](M214_FIXED_7_25_EDGE_RATIO_IMPOSSIBILITY_2026-12-14.md),
the [Python audit](scripts/m214_fixed_7_25_exact_audit.py), and the
[Magma certificate](scripts/m214_fixed_7_25_magma_certificate.m).

## 7. Numerator \(11\): the exceptional denominator \(61\)

The opposite-face condition is
\[
m^2=n^2-121,\qquad (n-m)(n+m)=121.
\]
The factor pair \((1,121)\) gives \((n,m)=(61,60)\). Thus \(11/61\) is the exceptional denominator not excluded by the opposite-face square test.

For this ratio, write the chosen edge and body diagonal as \(11k\) and \(61k\). The opposite face diagonal is \(60k\). Dividing the other two edges by their gcd gives the exact equivalent system
\[
\boxed{
a^2+b^2=H^2,\quad
M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2,\quad
\gcd(a,b)=1.
}
\]
Conversely, every positive solution gives a cuboid with edges \((11H,60a,60b)\), face diagonals \(60H,M,N\), and space diagonal \(61H\).

A direct residue test proves \(3\mid ab\), \(7\mid ab\), and \(19\mid ab\), hence
\[
\boxed{399\mid ab.}
\]
For each \(p\in\{3,7,19\}\), if \(p\nmid ab\), then \(t=a^2b^{-2}\) is a nonzero square and the four quantities
\[
t,\quad 1+t,\quad 3721t+121,\quad 121t+3721
\]
must all be quadratic residues modulo \(p\). Exhaustive residue sets have empty intersection for each of the three primes; the full sets and calculations are recorded in [the attached derivation](FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md). Since \(\gcd(a,b)=1\), the divisibility by each prime is assigned to exactly one leg. This is a necessary condition only.

The two-isogeny descents on the three elliptic Jacobian factors give
[
r(E_{ab})=2,\qquad r(E_{MN})=1,\qquad 1\le r(E_H)\le3,
]
and therefore
[
7\le\operatorname{rank}\operatorname{Jac}(C)(\mathbb Q)\le9.
]
The ranks of (E_{ab}) and (E_{MN}) are exact. For (E_H), the local calculation is now an exact Selmer computation, not merely a bounded prime sieve: the first-isogeny Selmer group has order 32 and the dual-isogeny Selmer group order 1. The remaining gap is between these Selmer classes and the global Kummer image (equivalently, the relevant possible (Sha)[phi] classes), so the Mordell–Weil rank of (E_H) is still only bounded between 1 and 3. Full details and reproducible code are in the companion note's §§20–21 and the research journal.

**Status:** the fixed ratio is open. The local condition (399\mid ab) is necessary but is not a contradiction. The previously recorded §7.1 parity proof is withdrawn; its factorization (3721=121\cdot31) was arithmetically false.



### 7.1 Withdrawn argument

The former elementary parity proof is invalid. It relied on
\[
3721=121\cdot31,
\]
but \(3721=61^2\), whereas \(121\cdot31=3751\). Thus the asserted divisibility \(11\mid M,N\) and every subsequent step using \(M/11,N/11\) are unsupported. The exact system (R) in §7 remains valid, but it has not been shown to have no positive solutions.

**Correct status:** \(11/61\) is open after the exact reduction and the necessary local condition \(399\mid ab\). The old elliptic/Selmer work is auxiliary and does not settle the integer system.

## 8. Universal simultaneous-Pythagorean reduction

Let \(r,n\) be coprime positive integers with \(n>r\), and suppose the opposite-face condition survives, so \(s^2=n^2-r^2\) for an integer \(s>0\). Then \((r,s,n)\) is a primitive Pythagorean triple. For a hypothetical cuboid with chosen edge \(rk\) and space diagonal \(nk\), write the other edges \(B=ga,\ C=gb\), with \(\gcd(a,b)=1\). The opposite face gives
\[
a^2+b^2=H^2,\qquad H=sk/g\in\mathbb Z.
\]
If \(U,V\) are the remaining face diagonals and \(M=sU/g,\ N=sV/g\), the rational-square lemma makes \(M,N\) integers and yields
\[
\boxed{a^2+b^2=H^2,\qquad M^2=n^2a^2+r^2b^2,\qquad N^2=r^2a^2+n^2b^2,\qquad\gcd(a,b)=1.}
\]
Conversely, every positive integer solution gives a perfect cuboid with edges \((rH,sa,sb)\) and space diagonal \(nH\). Thus this is an exact equivalent system for every exceptional ratio.

The five exceptional ratios \(3/5,4/5,5/13,7/25,11/61\) correspond respectively to primitive triples \((3,4,5),(4,3,5),(5,12,13),(7,24,25),(11,60,61)\). The \(3/5\) system is now excluded by the audited two-branch elliptic descent in §3.2. The \(4/5,5/13,11/61\) systems remain open in this ledger; the \(7/25\) entry retains its user-replayed, independently-not-yet-replayed certificate status.


## 9. How to extend this ledger

For a new numerator \(r\):

1. Reduce the proposed ratio to coprime positive integers \(r/n\).
2. Require \(n>r\).
3. Test whether \(n^2-r^2\) can be a square by factoring
   \[
   (n-m)(n+m)=r^2.
   \]
4. Record every exceptional denominator where this elementary obstruction vanishes.
5. For each exception, use the remaining face-diagonal equations; do not infer impossibility merely because the opposite-face test is inconclusive.
6. Give every claim a status: **proved**, **conditional**, **computational evidence only**, or **open**. Keep a separate proof file for non-elementary cases.

## Scope

These are fixed-ratio exclusions. Even excluding every ratio in a finite or infinite family of forms does not by itself prove that no perfect cuboid exists. The general perfect-cuboid existence problem remains a separate open problem.



The \(E_H\) local sieve has now been extended through \(p\le2000\) with no reduction of its 32 survivor classes. The eight known classes are generated by the rational points \((0,0)\), \((464882,1729825922)\), and \((-116875,459131750)\). The other 24 covering quartics have no primitive integer point with \(0\le U,V\le5000\); this is bounded evidence only and leaves the rank interval \(7\le\operatorname{rank}J(\mathbb Q)\le9\) unchanged. Reproducible code: research/scripts/11_61_eh_extended_search.cpp.



An attempted extension of the \(E_H\) covering search to \(U,V\le10000\) timed out before producing a result and is explicitly excluded from completed evidence. The last completed bound remains 5000.



The 32 \(E_H\) local survivors are partitioned into four cosets of the known eight-element image subgroup. Since the global Kummer image is a subgroup, only three representative classes \(5,22,110\) remain to decide. Their covering quartics have no primitive integer points with \(U,V\le10000\); this is bounded evidence, not a global exclusion. The exact \(E_H\) rank remains \(1,2,\) or \(3\).



The three remaining \(E_H\) representative coverings \(d=5,22,110\) pass the exact primitive projective local tests modulo \(p^e\) for \(p=2\) and \(7\le e\le12\), \(p=3\) and \(7\le e\le10\), \(p=5\) and \(7\le e\le8\), \(p=11,17\) and \(e=5,6\), and \(p=61,113\) and \(e=4\). These finite tests do not establish local solubility at all precisions. The \(61^5\) attempt timed out and is excluded. Source: research/scripts/11_61_eh_local_precision.cpp.


**Exact Selmer upgrade (2026-12-16):** the 32 first-isogeny (E_H) classes are now proved locally soluble at every place, not merely survivors of a bounded prime sieve. The proof checks all 128 signed squarefree divisors modulo (p^2) at the seven bad primes, gives explicit Hensel witnesses for the three nontrivial coset representatives at odd bad primes, explicit (2)-adic square witnesses, and uses smooth genus-one reduction plus Hasse's bound at all other primes. The dual-isogeny Selmer group is exactly trivial (the only positive candidate besides (1), namely (61), fails modulo (11^2) and (17^2)). Thus the exact Selmer orders are (32) and (1), respectively, giving (1le r(E_H)le3). This still does not decide which remaining classes are global points; the Mordell–Weil rank and the original (11/61) cuboid question remain open. Reproducible source: [exact local Selmer certificate](research/scripts/11_61_eh_exact_selmer_local.py).

- [5/13 C2 square-coordinate descent](research/5_13_C2_SQUARE_NUMERATOR_DESCENT.md) — proves every rational C2 point has square tau; positive points lift to a genus-three curve and the C5 lift imposes an additional genus-one quartic.

- [C5 discriminant elliptic descent](research/5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md) — exact rank one of the genus-one quartic D0, with a reproducible 2-isogeny certificate.


### 5.3 Final exclusion of the exceptional ratio \(5/13\)

The square-coordinate descent proves \(\tau=\rho^2\) with \(0<\rho<32\). The rational discriminant condition from the \(C_5\) lift supplies \(z_0^2=(\rho^2-1024)(\rho^2-26244)\). Multiplying this by the \(D\)-equation gives a rational point on the genus-two curve
\[
\eta^2=Q(t)(t-1024)(t-26244),\qquad t=\rho^2\in(0,1024).
\]
Its reciprocal involution quotient maps to
\[
E:y^2=x^3+704545920^2x,
\]
with elliptic x-coordinate
\[
x=780420096\left(1-\frac{37636}{u}\right),\qquad
u=\frac{(t+5184)^2}{t}.
\]
For \(0<t<1024\), one has \(u>37636\), hence \(x>0\). But E is Q-isomorphic to \(Y^2=X^3+X\), which has rank zero and rational points only \(O,(0,0)\). Neither has positive finite x-coordinate. Contradiction.

Full proof and exact arithmetic audit: [FIXED_RATIO_5_13_IMPOSSIBILITY.md](FIXED_RATIO_5_13_IMPOSSIBILITY.md), [verification script](research/scripts/5_13_G2_rankzero_obstruction.py).


### 5.3 Final exclusion of the exceptional ratio \(5/13\)

The square-coordinate descent proves \(\tau=\rho^2\) with \(0<\rho<32\). The rational discriminant condition from the \(C_5\) lift supplies \(z_0^2=(\rho^2-1024)(\rho^2-26244)\). Multiplying this by the \(D\)-equation gives a rational point on the genus-two curve
\[
\eta^2=Q(t)(t-1024)(t-26244),\qquad t=\rho^2\in(0,1024).
\]
Its reciprocal involution quotient maps to
\[
E:y^2=x^3+704545920^2x,
\]
with elliptic x-coordinate
\[
x=780420096\left(1-\frac{37636}{u}\right),\qquad
u=\frac{(t+5184)^2}{t}.
\]
For \(0<t<1024\), one has \(u>37636\), hence \(x>0\). But E is Q-isomorphic to \(Y^2=X^3+X\), which has rank zero and rational points only \(O,(0,0)\). Neither has positive finite x-coordinate. Contradiction.

Full proof and exact arithmetic audit: [FIXED_RATIO_5_13_IMPOSSIBILITY.md](FIXED_RATIO_5_13_IMPOSSIBILITY.md), [verification script](research/scripts/5_13_G2_rankzero_obstruction.py).
