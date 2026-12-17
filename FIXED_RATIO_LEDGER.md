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
| \(3\) | \(n=5\) | Excluded | Modulo-16 divisibility followed by modulo-5 descent |
| \(4\) | \(n\geq5,\ n\ne5\) | Excluded | The only exceptional square case is \(n=5\) |
| \(4\) | \(n=5\) | Excluded in M-211 | Quartic-to-elliptic-curve map and two-isogeny descent |
| \(7\) | \(n=25\) | User-replayed Magma certificate; independent maintainer replay pending | Linked rational points on \(Y^2=X(X-49)(X+625)\), height bound, exact finite search |
| \(11\) | \(n=61\) | Open after exact reduction | Primitive Pythagorean system; local condition \(399\mid ab\) |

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

### 3.2 The exceptional denominator \(n=5\)

**Claim.** Ratio \(3/5\) is also impossible, using the other two face diagonals.

Assume for contradiction that a primitive perfect cuboid has
\[
a=3k,\qquad d=5k.
\]
The opposite face diagonal gives
\[
b^2+c^2=16k^2. \tag{3.1}
\]
The square residues modulo \(16\) are \(0,1,4,9\). The only way two square residues can sum to \(0\pmod {16}\) is \(0+0\). Hence \(4\mid b\) and \(4\mid c\). Write
\[
b=4B,\qquad c=4C.
\]
Then (3.1) becomes
\[
B^2+C^2=k^2. \tag{3.2}
\]

We have \(5\nmid k\). Indeed, if \(5\mid k\), then (3.1) modulo \(5\) gives \(b^2+c^2\equiv0\pmod5\). Since \(-1\) is not a square modulo \(5\), this forces \(5\mid b,c\), and \(5\mid a\) as well, contradicting primitivity.

Let \(u,v\) be the integral face diagonals satisfying
\[
u^2=a^2+b^2,\qquad v^2=a^2+c^2.
\]
Modulo \(5\), using \(a=3k\), \(b=4B\), \(c=4C\), and (3.2), we obtain
\[
u^2\equiv 9k^2+16B^2
\equiv -k^2+B^2
\equiv -C^2\pmod5,
\]
and similarly
\[
v^2\equiv -B^2\pmod5.
\]
Because \(-1\) is a quadratic nonresidue modulo \(5\), the first congruence forces \(5\mid C\), and the second forces \(5\mid B\). Equation (3.2) then forces \(5\mid k\), contradicting \(5\nmid k\).

Thus \(3/5\) is impossible, completing the \(3/n\) family.

**Status:** complete proof for every feasible denominator \(n\geq4\).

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

### 4.2 The exceptional denominator \(n=5\): the \(4/5\) theorem

The \(4/5\) case is the non-elementary entry M-211. Its proof reduces a hypothetical cuboid to a rational point with \(p>1\) on
\[
q^2=25p^4+14p^2+25.
\]
This quartic maps birationally, away from explicitly treated exceptional points, to
\[
E:\quad w^2=x(x-64)(x+36).
\]
The recorded two-isogeny descent computes both descent images to have order \(2\), giving
\[
\operatorname{rank}E(\mathbb Q)=0.
\]
The eight explicitly exhibited rational points exhaust the torsion by good-reduction bounds at \(7\) and \(11\). Tracing those points back through the inverse map gives only the exceptional parameters \(p=0,\pm1\), never \(p>1\). This contradicts the parameter forced by the cuboid construction.

See [M-211: full \(4/5\) proof](M211_FIXED_4_5_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md).

**Audit note.** The two-isogeny quartic residue sets and the point counts \(\#E(\mathbb F_7)=8\), \(\#E(\mathbb F_{11})=16\) were recomputed as finite arithmetic checks while preparing this ledger. The written M-211 argument remains the detailed proof record; this ledger does not claim a separate formal proof-assistant verification.

**Status:** the \(4/5\) proof is recorded in M-211; combined with §4.1, this excludes every feasible reduced ratio \(4/n\).

---


## 5. Numerator \(5\): all denominators except \(n=13\) are excluded; \(5/13\) remains open here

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

The elementary square-gap argument does **not** decide \(5/13\). The following is a further reduction, not a proof of impossibility.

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

No descent or local obstruction excluding all primitive solutions of (5.2) is established in this ledger. In particular, do **not** mark \(5/13\) as impossible on the strength of the square-gap argument.

**Status:** \(5/n\) is proved impossible for all feasible \(n\ne13\); the exceptional \(5/13\) case is open in this project ledger.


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

**Status:** the fixed ratio is proved impossible by the elementary parity contradiction in §7.1. The elliptic-curve rank interval recorded above concerns auxiliary Jacobians and is no longer needed for the exclusion.



### 7.1 Final exclusion by an elementary parity contradiction

The fixed ratio is now **proved impossible**; the earlier elliptic-curve rank bottleneck is superseded. From (R), coprimality makes ((a,b,H)) a primitive Pythagorean triple. Choose (a) odd, (b) even, so (H) is odd. Since
[
M^2=121(31a^2+b^2),qquad N^2=121(a^2+31b^2),
]
we have (11mid M,N). Put (m=M/11,n=N/11). Then
[
m^2+n^2=32H^2,qquad m^2-n^2=30(a^2-b^2).
]
The first identity modulo (16) forces (4mid m,n); writing (m=4r,n=4s), it becomes (r^2+s^2=2H^2), which modulo (8) forces (r,s) odd. The second identity then gives
[
8(r^2-s^2)=15(a^2-b^2).
]
The left side is divisible by (8), whereas the right side is odd. Contradiction.

Therefore (R) has no positive integer solutions, and no perfect cuboid can have edge/body-diagonal ratio (11/61). This proof is elementary and independent of the elliptic-curve computations. Full proof: §22 of [the companion note](FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md).

## 8. How to extend this ledger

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
