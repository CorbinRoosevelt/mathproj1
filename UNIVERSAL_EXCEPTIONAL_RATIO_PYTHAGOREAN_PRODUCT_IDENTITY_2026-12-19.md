# A universal Pythagorean product identity for exceptional prime ratios

**Date:** 2026-12-19  
**Status:** exact theorem and cross-case reduction; no new impossibility result is claimed.

## 1. The common exceptional system

Let \(p\) be an odd prime and set
\[
n=\frac{p^2+1}{2},\qquad m=\frac{p^2-1}{2}.
\]
Then \(n^2-p^2=m^2\). The exceptional fixed-ratio problem reduces to the simultaneous positive-integer system
\[
a^2+b^2=H^2,\qquad
M^2=n^2a^2+p^2b^2,\qquad
N^2=p^2a^2+n^2b^2,
\tag{1}
\]
with \(\gcd(a,b)=1\).

The cases of present interest are
\[
(p,n,m)=(3,5,4),(5,13,12),(7,25,24),(11,61,60),(13,85,84).
\]

## 2. Product identity: a second Pythagorean triple

Multiplying the last two equations of (1) gives
\[
\begin{aligned}
M^2N^2
&=(n^2a^2+p^2b^2)(p^2a^2+n^2b^2)\\
&=n^2p^2(a^4+b^4)+(n^4+p^4)a^2b^2\\
&=n^2p^2(a^2+b^2)^2+(n^2-p^2)^2a^2b^2\\
&=(npH^2)^2+(m^2ab)^2.
\end{aligned}
\]
Thus every solution of (1) yields the exact integer Pythagorean triple
\[
\boxed{(npH^2,\ m^2ab,\ MN).}
\tag{2}
\]
This is not an approximation, a congruence, or a consequence of one selected factorization branch. It follows directly from the original simultaneous-square system and is uniform in $p$.

Equivalently, the same identity factors as
\[
\boxed{(MN-npH^2)(MN+npH^2)=m^4a^2b^2.}
\tag{2a}
\]
Both factors on the left are positive. This paired-factor equation has square product; its gcd and squarefree branches are natural objects to compare with the separate factorization branches in the existing 3/5 and 5/13 proofs.

There are also the companion identities
\[
\boxed{M^2+N^2=(n^2+p^2)H^2,}
\tag{3}
\]
\[
\boxed{M^2-N^2=m^2(a^2-b^2).}
\tag{4}
\]
The new point is that (2), (3), and (4) hold simultaneously for the *same* \(a,b,H,M,N\).

## 3. Exact gcd and primitive parametrization

First, \(\gcd(H,ab)=1\). Indeed, if a prime divided both \(H\) and \(a\), then \(a^2+b^2=H^2\) would force it to divide \(b\), contrary to \(\gcd(a,b)=1\); the argument for \(b\) is symmetric.

Also
\[
\gcd(np,m)=1,
\]
because \(n-m=1\), \(\gcd(n,p)=1\), and \(\gcd(p,m)=1\). Therefore
\[
\begin{aligned}
\gcd(npH^2,m^2ab)
&=\gcd(npH^2,ab)\\
&=\gcd(np,ab).
\end{aligned}
\]
Consequently the common factor of the two legs in (2) is exactly
\[
\boxed{g:=\gcd(npH^2,m^2ab)=\gcd(np,ab)\mid np.}
\tag{5}
\]
Since \(p,n,H\) are odd and \(m\) is divisible by \(4\), the first leg in (2) is odd and the second is even. Thus, after dividing by \(g\), the triple is primitive, with odd first leg and even second leg.

Euclid's parametrization now gives coprime positive integers \(u>v\) of opposite parity such that
\[
\boxed{
npH^2=g(u^2-v^2),\qquad
m^2ab=2guv,\qquad
MN=g(u^2+v^2).
}
\tag{6}
\]
Equations (1) and (6) are a new, equivalent necessary system for every exceptional prime case. Conversely, (6) alone is not sufficient: the individual equations for \(M^2,N^2\) in (1) must still be retained.

For comparison, write the original primitive Pythagorean triple as
\[
a=2rs,\quad b=r^2-s^2,\quad H=r^2+s^2
\]
after swapping \(a,b\) if necessary, with \(\gcd(r,s)=1\), \(r>s>0\), and opposite parity. Then (6) becomes
\[
np(r^2+s^2)^2=g(u^2-v^2),
\qquad
m^2rs(r^2-s^2)=guv,
\tag{7}
\]
where \(g=\gcd(np,2rs(r^2-s^2))\). This is a coupled pair of multiplicative constraints between two primitive Pythagorean parametrizations. It is a natural place to seek a uniform descent or square-class obstruction.

## 4. Cross-case coefficient table

The exact coefficients in (2)–(4) are:

| \(p/n\) | \(m\) | \(np\) | \(m^2\) | \(n^2+p^2\) |
|---:|---:|---:|---:|---:|
| \(3/5\) | 4 | 15 | 16 | 34 |
| \(5/13\) | 12 | 65 | 144 | 194 |
| \(7/25\) | 24 | 175 | 576 | 674 |
| \(11/61\) | 60 | 671 | 3600 | 3842 |
| \(13/85\) | 84 | 1105 | 7056 | 7394 |

The same pattern is visible in every row:
\[
(MN)^2-(npH^2)^2=(m^2ab)^2.
\]
The common factor \(g\) is not automatically \(1\); it must be evaluated from the prime support of \(ab\). In particular, the known local conditions in the 11/61 and 13/85 cases do not by themselves exclude every prime divisor of \(np\). The nine exact gcd cases already recorded for 13/85 should be reconciled with (5), not bypassed.

## 5. Why this may connect the existing proofs

### 3/5

The existing proof factors
\[
M^2+16b^2=25H^2,\qquad
N^2+16a^2=25H^2
\]
separately, tracks both squarefree branches, and reaches a rank-zero elliptic curve. The product identity adds a different global constraint:
\[
(MN)^2=(15H^2)^2+(16ab)^2.
\]
Its primitive Pythagorean parameters must be compatible with *both* factorization branches. This is not used in the current proof.

### 5/13

The existing proof uses paired factorization, Gaussian parametrization, and a genus-two quotient to exclude the required positive interval. The new identity reads
\[
(MN)^2=(65H^2)^2+(144ab)^2.
\]
It may impose a second Pythagorean parametrization on the same variables that generate the genus-five cover. The useful question is whether (6) maps to a simpler quotient or forces an additional square-class restriction before the genus-two step.

### 7/25, 11/61, and 13/85

For these cases the identity gives, respectively,
\[
(MN)^2=(175H^2)^2+(576ab)^2,
\]
\[
(MN)^2=(671H^2)^2+(3600ab)^2,
\]
\[
(MN)^2=(1105H^2)^2+(7056ab)^2.
\]
The second triple may supply the common language missing from the current elliptic, local, and factor-gcd approaches. In 13/85, for example, (5) says the gcd of its legs is exactly \(\gcd(1105,ab)\), which can be compared directly with the nine \((g,h)\) allocations in the existing case note.

## 6. Research tests and proof boundary

The most promising next tests are:

1. **Reconcile gcd data.** For each of the five cases, determine the exact possible values of \(g=\gcd(np,ab)\) from the existing local conditions and factor-gcd analysis. Do not assume \(g=1\).
2. **Compare the two Euclid parametrizations.** Combine (7) with the original parameterization of \(a,b,H\), retaining every coprimality and parity condition. Search for a forced common square class or a strict descent.
3. **Revisit the small proofs.** Determine whether the 3/5 two-branch argument and the 5/13 paired-factor argument can both be recovered as special consequences of (6), or whether (6) gives genuinely new restrictions in each case.
4. **Only then specialize to 13/85.** The aim is a uniform lemma whose hypotheses can be checked in every exceptional case, not another isolated finite computation.

A proof of impossibility does **not** follow from (2) alone: primitive Pythagorean triples with these coefficient patterns are not ruled out merely by their existence. The individual-square constraints in (1), positivity, and the exact gcd \(g\) remain essential. This note records a rigorously derived common structure and a research program, not a claimed solution of any still-open case.


## 7. A necessary gcd distinction in the 13/85 case

For \(p=13,n=85,m=84\), the gcd in the universal product triple is
\[
G:=\gcd(1105,ab)=\gcd(5\cdot13\cdot17,ab).
\]
This is **not automatically one of the nine ordered pairs** \((g,h)\) in the earlier 13/85 factor-gcd reduction. To avoid overloading notation, write those earlier factors as
\[
g_0=\gcd(b,85),\qquad h_0=\gcd(a,85).
\]
The exact earlier result gives
\[
g_0h_0=\gcd(ab,85)=\gcd(ab,5\cdot17).
\]
Since \(\gcd(a,b)=1\) and \(1105\) is squarefree, the universal product-triple gcd is therefore exactly
\[
\boxed{G=g_0h_0\,13^{\epsilon_{13}},\qquad
\epsilon_{13}=
\begin{cases}
1&13\mid ab,\\
0&13\nmid ab.
\end{cases}}
\]
Thus the nine old ordered \((g_0,h_0)\) cases classify the 5- and 17-allocation only; a separate 13-adic split is required. The local support condition \(3\cdot11\cdot19\cdot23\mid ab\) is coprime to 1105 and does not decide this split. Also \(\gcd(H,ab)=1\), so if \(13\mid ab\), then \(v_{13}(1105H^2)=1\), and the primitive product triple has its first leg divided by exactly one factor of 13 when normalized by \(G\). Any use of the second Euclid parametrization in this case must retain this extra 13-adic alternative rather than silently identifying \(G\) with \(g_0h_0\).

In particular, the eight algebraically allowed gcd values from these known gcd classifications are
\[
\boxed{G\in\{1,5,13,17,65,85,221,1105\}.}
\]
This is a list of allowed gcd values, not a claim that each is realized by a solution; additional local or global conditions may remove cases.

The \(13\mid ab\) alternative is not eliminated even by the 13-adic completion of the original three-square system. For example, take \(a=78=13\cdot6\), \(b=1\). Then
\[
H^2=6085,\qquad M=13M_1,\quad M_1^2=7225\cdot36+1,\qquad
N^2=169\cdot6084+7225.
\]
Modulo 13, the three right sides for \(H^2,M_1^2,N^2\) are respectively \(1,10,10\), all nonzero squares modulo 13. Each has a square root modulo 13 with nonzero derivative, so Hensel's lemma gives \(H,M_1,N\in\mathbb Z_{13}\) satisfying these equations exactly. Thus the branch \(13\mid a\) has a genuine \(\mathbb Z_{13}\)-point; swapping \(a,b\) gives one for \(13\mid b\). This is only local solvability at 13, not a global solution, but it confirms that the extra 13-adic split cannot be discarded by a one-prime obstruction.

This is an exact bookkeeping refinement, not an exclusion of \(13\mid ab\) and not an impossibility proof., not an exclusion of \(13\mid ab\) and not an impossibility proof.
