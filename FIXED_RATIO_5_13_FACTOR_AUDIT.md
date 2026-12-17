# Fixed ratio 5/13 — factorization audit of the exact system

**Status: exploratory.** The exact simultaneous-square reduction is established, and the two face-diagonal equations admit a useful paired factorization. The remaining squarefree branches have not been eliminated. No impossibility claim is made.

## 1. Exact starting system

For a hypothetical perfect cuboid with edge/body-diagonal ratio \(5/13\), the opposite face diagonal is \(12k\). The standard exact reduction is
\[
U^2+V^2=k^2,\qquad
x^2=169U^2+25V^2,\qquad
y^2=25U^2+169V^2,
\]
where \(U,V,k,x,y\) are positive integers, \(\gcd(U,V)=1\), and \(U,V\) have opposite parity. Conversely, every such solution gives a cuboid with edges \((5k,12U,12V)\) and space diagonal \(13k\).

The primitive Pythagorean condition gives \(k\) odd and
\[
\gcd(U,k)=\gcd(V,k)=1,\qquad 3\nmid k.
\]
Also \(x,y\) are odd, and
\[
x^2-25k^2=144U^2,\qquad
y^2-25k^2=144V^2.
\]

## 2. Factor both face-diagonal equations

Since \(x>5k\) and \(x,5k\) are odd, define
\[
P_-=\frac{x-5k}{2},\qquad P_+=\frac{x+5k}{2}.
\]
They are positive integers of opposite parity, and
\[
P_-P_+=36U^2,\qquad P_-+P_+=x.
\]

If an odd prime \(q\) divides both \(P_-,P_+\), then \(q\mid x,5k\), and \(q\mid36U^2\). If \(q\ne3,5\), then \(q\mid U,k\), contradicting \(\gcd(U,k)=1\). Thus every common odd prime divisor is \(3\) or \(5\). Since the product \(36U^2\) is a square, the two factors have the same positive squarefree part \(d\), supported on \(3,5\). The even factor has even 2-adic valuation because the product is a square and the other factor is odd. Hence
\[
P_-=d r^2,\qquad P_+=d s^2
\]
for positive integers \(r,s\) of opposite parity, with \(s>r\), and
\[
\boxed{x=d(r^2+s^2),\quad 5k=d(s^2-r^2),\quad 6U=drs,\quad d\mid15.} \tag{2.1}
\]

The same argument applied to \(y^2-25k^2=144V^2\) gives positive \(u,v\) of opposite parity, \(v>u\), and
\[
\boxed{y=d'(u^2+v^2),\quad 5k=d'(v^2-u^2),\quad 6V=d'uv,\quad d'\mid15.} \tag{2.2}
\]

## 3. Eliminate the factors divisible by 3

If \(3\mid d\), then \(5k=d(s^2-r^2)\) forces \(3\mid k\), impossible for a primitive Pythagorean triple \(U^2+V^2=k^2\). Similarly \(3\nmid d'\). Thus
\[
d,d'\in\{1,5\}.
\]

The pair \((d,d')=(5,5)\) is impossible, because (2.1)–(2.2) would give \(5\mid U,V\), contradicting \(\gcd(U,V)=1\). The only possible squarefree branches are therefore
\[
\boxed{(d,d')=(1,1),\ (1,5),\ (5,1).} \tag{3.1}
\]

This is a complete necessary branch reduction. None of these three branches has yet been excluded.

## 4. Further exact consequences

- In the \((1,5)\) branch, \(5\mid V\) and \(5\nmid U\); in the \((5,1)\) branch, \(5\mid U\) and \(5\nmid V\). The nondivisibility follows from \(\gcd(U,V)=1\).
- In the \((1,1)\) branch, neither leg is forced to be divisible by \(5\).
- The two difference-of-squares equations are
  \[
  s^2-r^2=5k,\qquad v^2-u^2=5k
  \]
  in the \((1,1)\) branch;
  \[
  s^2-r^2=5k,\qquad v^2-u^2=k
  \]
  in the \((1,5)\) branch; and
  \[
  s^2-r^2=k,\qquad v^2-u^2=5k
  \]
  in the \((5,1)\) branch.

These identities, together with \(6U=drs\), \(6V=d'uv\), and \(U^2+V^2=k^2\), are the current exact factorization form.

## 5. A Gaussian-integer parametrization of the two face diagonals

The identities give
\[
x^2+y^2=194k^2,\qquad x^2-y^2=144(U^2-V^2).
\]
In fact,
\[
\gcd(x,y)=1.
\]
To see this, let an odd prime \(q\) divide both \(x,y\). Then \(q^2\mid194k^2\), which forces \(q\mid k\), including \(q=97\) because \(194=2\cdot97\). If \(q=3\), this contradicts \(3\nmid k\). Otherwise \(q\nmid144\), so the difference identity gives \(q\mid U^2-V^2\); together with \(q\mid k\) and \(U^2+V^2=k^2\), this forces \(q\mid U,V\), contradiction. Since \(x,y\) are odd, no factor \(2\) divides their gcd.

Put
\[
R=\frac{x+y}{2},\qquad S=\frac{x-y}{2}.
\]
Then \(\gcd(R,S)=1\), \(R,S\) have opposite parity, and
\[
R^2+S^2=97k^2,\qquad RS=36(U^2-V^2).
\]
Because \(97=9^2+4^2=(9+4i)(9-4i)\) splits into Gaussian primes and \(R+iS,R-iS\) are coprime in \(\mathbb Z[i]\), unique factorization gives
\[
\boxed{R+iS=\varepsilon(9+4i)(m+in)^2
\quad\text{or}\quad
R+iS=\varepsilon(9-4i)(m+in)^2,}
\]
where \(\varepsilon\in\{\pm1,\pm i\}\) and \(m,n\in\mathbb Z\). Taking norms gives
\[
\boxed{k=m^2+n^2.}
\]
Also \(\gcd(m,n)=1\), since a common prime divisor would divide both \(R,S\), and \(m,n\) have opposite parity because \(k\) is odd. Put
\[
A=m^2-n^2,\qquad B=2mn.
\]
Then \((A,B,k)\) is itself a primitive Pythagorean triple, and
\[
R+iS=\varepsilon(9\pm4i)(A+iB).
\]
For example, with \(\varepsilon=1\) and the plus sign,
\[
R=9A-4B,\qquad S=4A+9B.
\]
The remaining compatibility condition is
\[
RS=36(U^2-V^2),
\]
where \((U,V,k)\) is a second primitive Pythagorean triple. For the two choices \(9\pm4i\) and the four units, direct multiplication shows
\[
RS\equiv \pm65AB\pmod{36}.
\]
Since \(RS\) is divisible by \(36\) and \(\gcd(65,36)=1\), it follows that
\[
36\mid AB.
\]
Now \(B=2mn\) is divisible by \(4\), while \(\gcd(A,B)=1\). Hence
\[
\boxed{9\mid A\quad\text{or}\quad9\mid B.}
\]
Equivalently, in the primitive Pythagorean triple \((A,B,k)\), the leg divisible by \(3\) is in fact divisible by \(9\). This is an additional exact 3-adic restriction, not a contradiction.

Thus the Gaussian factorization converts the problem into a relation between two primitive Pythagorean triples with the same hypotenuse, one of whose legs is divisible by \(9\). This is an exact parametrization, not yet a solution.

## 6. Finite local support sieve through \(p\le500\)

For a prime \(p\), if \(p\nmid UV\), set \(t=U^2V^{-2}\pmod p\). Then \(t\) is a nonzero square and the three equations require
\[
1+t,\qquad169t+25,\qquad25t+169
\]
all to be quadratic residues modulo \(p\). Exhaustive enumeration of the nonzero square classes \(t\) shows that the intersection is empty for
\[
p\in\{3,7,11,19,43,59\}.
\]
The coordinate-axis cases do survive: \(U\equiv0,V\not\equiv0\) gives square factors \(V^2,25V^2,169V^2\), and the other axis is symmetric. Since \(\gcd(U,V)=1\), exactly one of \(U,V\) is divisible by each of these six primes. Therefore
\[
\boxed{3\cdot7\cdot11\cdot19\cdot43\cdot59=11\,134\,893\mid UV.}
\]

This is a necessary support condition, not a contradiction: the primes may be distributed between the two coprime legs. The standard-library script research/scripts/5_13_local_residue_screen.py checks every primitive residue pair modulo every prime \(p\le500\); no other prime in that range forces a coordinate-axis case. This finite search makes no claim about primes beyond \(500\).

## 7. Audit status and next task

**Proved:** the exact equivalent system; primitive Pythagorean consequences; both paired factorizations; the squarefree parameters \(d,d'\mid15\); elimination of all \(3\)-divisible factors and the \((5,5)\) branch; the three-branch list \((1,1),(1,5),(5,1)\); the finite local support condition \(11\,134\,893\mid UV\); and the coprime Gaussian parametrization
\[
R+iS=\varepsilon(9\pm4i)(m+in)^2,\qquad k=m^2+n^2,
\]
together with the further restriction \(9\mid(m^2-n^2)\) or \(9\mid2mn\).

**Unresolved:** whether any of the three squarefree branches is globally soluble; no complete descent or nonexistence proof is established.

**Next task:** combine \(k=m^2+n^2\), the Gaussian expression for \(R,S\), the identity \(RS=36(U^2-V^2)\), and the primitive Euclid parametrization of \(U,V,k\). Determine whether these simultaneous representations force a strict descent or eliminate one of the three branches.