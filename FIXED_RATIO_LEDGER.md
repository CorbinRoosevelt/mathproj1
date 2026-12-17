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
| \(3\) | \(n=5\) | Open after audit | The recorded modulo-5 argument used the false claim that \(-1\) is a nonsquare modulo \(5\) |
| \(4\) | \(n\geq5,\ n\ne5\) | Excluded | The only exceptional square case is \(n=5\) |
| \(4\) | \(n=5\) | Open after audit | The recorded quartic reduction relies on the false claim that \(-1\) is a nonsquare modulo 5 |
| \(7\) | \(n=25\) | User-replayed Magma certificate; independent maintainer replay pending | Linked rational points on \(Y^2=X(X-49)(X+625)\), height bound, exact finite search |
| \(11\) | \(n=61\) | Open after audit | Exact simultaneous-Pythagorean system; local condition \(399\mid ab\) |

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

The five exceptional ratios \(3/5,4/5,5/13,7/25,11/61\) correspond respectively to primitive triples \((3,4,5),(4,3,5),(5,12,13),(7,24,25),(11,60,61)\). The common structure is real, but the residual simultaneous-square system is not uniformly eliminated by the methods presently recorded. In particular, \(3/5\) and \(11/61\) must not be listed as proved impossible on the basis of the withdrawn arguments.
### 4.2 The exceptional denominator \(n=5\): proof withdrawn; case open

The former M-211 argument is withdrawn. Its first reduction asserts that \(5\nmid k\), because \(b^2+c^2\equiv0\pmod5\) would force \(5\mid b,c\) when \(5\mid k\). That implication is false: \(-1\) is a square modulo \(5\), since \(2^2\equiv-1\pmod5\). Nonzero solutions to \(b^2+c^2\equiv0\pmod5\) exist.

The subsequent assertion that exactly one of \(b,c\) is divisible by \(5\), and hence the later two-Pythagorean-triples/quartic reduction, depends on the unproved condition \(5\nmid k\). The elliptic descent may correctly analyze its quartic, but it cannot exclude \(4/5\) without a valid derivation of that quartic from every hypothetical cuboid.

**Status:** the opposite-face square test excludes all feasible \(4/n\) with \(n\ne5\); the exceptional \(4/5\) case is open in this project pending a repaired reduction.

