# Fixed ratio 7/25: an explicit 2-Selmer computation

This note gives a Magma-free proof that the elliptic curve
\[
E:\quad y^2=x(x-49)(x+625)
\]
has Mordell–Weil rank exactly one. The proof is implemented by the
standard-library script **research/scripts/7_25_two_selmer_exact.py**.

## 1. Squareclass coverings

Let \(e_1=0,e_2=49,e_3=-625\). For a rational point with \(x\ne e_i\),
write
\[
x-e_i=d_i(U_i/U_0)^2,
\]
where each \(d_i\) is a signed squarefree integer. The product \(d_1d_2d_3\) is a square. The covering equations are
\[
d_iU_i^2-d_jU_j^2=(e_j-e_i)U_0^2
\]
for each pair \(i,j\). Suppose a prime \(p\) divides \(d_i\). Since the
\(d_i\) are squarefree and their product is a square, \(p\) divides exactly
one other \(d_j\); let \(d_k\) be the remaining \(p\)-adic unit. If
\(p\nmid(e_i-e_j)(e_i-e_k)\), the two pair-difference equations with anchor
\(i\), reduced modulo \(p\), force \(U_0\equiv U_k\equiv0\pmod p\). In the
equation for the pair \(i,k\), the right side and \(d_kU_k^2\) then have
valuation at least two, so \(d_iU_i^2\) has valuation at least two; since
\(v_p(d_i)=1\), this forces \(U_i\equiv0\pmod p\). The equation for \(i,j\)
then forces \(U_j\equiv0\pmod p\). This contradicts primitivity. Therefore
every prime dividing \(d_i\) divides
\(b_i=(e_i-e_j)(e_i-e_k)\), so \(d_i\) is a signed squarefree divisor of
\(b_i\). In particular the only possible prime support is
\(\{2,5,7,337\}\).
The three squarefree divisor sets are
\[
\begin{aligned}
d_1&\in\{\pm1,\pm5,\pm7,\pm35\},\\
d_2&\in\{\pm1,\pm2,\pm7,\pm14,\pm337,\pm674,\pm2359,\pm4718\},\\
d_3&\in\{\pm1,\pm2,\pm5,\pm10,\pm337,\pm674,\pm1685,\pm3370\}.
\end{aligned}
\]
There are exactly 64 triples for which \(d_1d_2d_3\) is a rational square.

Subtracting the coordinate equations gives the covering intersection
\[
d_1U_1^2-d_2U_2^2=49U_0^2,\qquad
d_1U_1^2-d_3U_3^2=-625U_0^2. \tag{1}
\]
A rational point on the corresponding 2-covering gives a primitive solution
of (1) over every \(\mathbb Z_p\).

## 2. Finite local obstructions

For each of the 64 triples, the script tests whether (1) has a primitive
solution modulo \(p^k\) for
\[
(p,k)=(2,6),(5,2),(7,2),(337,1).
\]
It does this exhaustively over the square residues \(U_i^2\bmod p^k\), including
the case where a \(d_i\) is not a \(p\)-adic unit. A primitive solution means
that at least one of \(U_0,U_1,U_2,U_3\) is a unit modulo \(p\). If a rational
\(p\)-adic point existed, scaling its projective coordinates to be primitive
and reducing modulo \(p^k\) would produce one of the tested tuples. Thus
failure of the finite test is a rigorous local obstruction.

Exactly eight triples survive all four tests:
\[
\begin{gathered}
(1,1,1),\quad(-1,-1,1),\quad(1,674,674),\quad(-1,-674,674),\\
(-7,-14,2),\quad(7,14,2),\quad(-7,-2359,337),\quad(7,2359,337).
\end{gathered}
\]

## 3. The eight survivors are globally soluble

The following integer quadruples \((U_0,U_1,U_2,U_3)\) satisfy (1), in the
same order as the eight triples above:
\[
\begin{array}{c|c}
(d_1,d_2,d_3)&(U_0,U_1,U_2,U_3)\\\hline
(1,1,1)&(24,175,49,625)\\
(-1,-1,1)&(1,0,7,25)\\
(1,674,674)&(1,7,0,1)\\
(-1,-674,674)&(1,25,1,0)\\
(-7,-14,2)&(1,5,4,15)\\
(7,14,2)&(1,5,3,20)\\
(-7,-2359,337)&(4,15,1,5)\\
(7,2359,337)&(3,20,1,5).
\end{array}
\]
The first witness comes from
\(2P=(30625/576,-5359375/13824)\) for \(P=(-175,4200)\); the next three
are the rational 2-torsion points, and the last four are \(P+T\) for
\(T\in E[2]\). In particular all eight coverings have rational points, not
merely points modulo the tested primes.

All eight survivors have explicit rational points, so they are locally
soluble at every place. Every other candidate fails at one of the four tested
bad primes. Thus the eight classes are exactly the 2-Selmer group.

## 4. Rank

The standard 2-descent exact sequence injects
\(E(\mathbb Q)/2E(\mathbb Q)\) into \(\mathrm{Sel}^{(2)}(E/\mathbb Q)\).
Since \(E(\mathbb Q)[2]\) has four points,
\[
2^{r+2}=|E(\mathbb Q)/2E(\mathbb Q)|
\le |\mathrm{Sel}^{(2)}(E/\mathbb Q)|=8,
\]
so \(r\le1\).

For the reverse inequality, \(P=(-175,4200)\) is not torsion. The good
reduction point counts are
\[
\#E(\mathbb F_3)=4,\quad
\#E(\mathbb F_{11})=16,\quad
\#E(\mathbb F_{13})=16,\quad
\#E(\mathbb F_{17})=24.
\]
For the 2-primary torsion, reduction at \(3\) bounds its order by four.
For the 3-primary torsion use reduction at \(11\); for any other odd
prime-primary torsion use reduction at \(3\). Thus the full rational torsion
has order at most four. The four rational points
\(O,(0,0),(49,0),(-625,0)\) already give four 2-torsion points, so
\(E(\mathbb Q)_{\rm tors}=E[2]\). Since \(P\) is not one of them, it has
infinite order. Hence \(r\ge1\), and
\[
\boxed{\operatorname{rank}E(\mathbb Q)=1.}
\]

This exact descent is independent of Magma and does not depend on any database
rank entry.

## 5. Full generator and height certificate

Rank one alone does not prove that \(P\) generates the free quotient: it could
be an odd multiple of a smaller generator. The companion SageMath 10.10
certificate uses the mwrank library in proof mode, with database lookup
disabled, and verifies the full Mordell–Weil basis and saturation. The
minimal model is
\[
\widetilde E:y^2=x^3-141217x+20035776,
\]
with generator \((17,-4200)\), corresponding to the negative of the image
of \(P\). The same run certifies the absolute Silverman height bound
\[
|h(x(Q))-\widehat h(Q)|<13.373.
\]
The complete successful CI output is archived in
[GitHub Actions job 50130650189](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50130650189).
The exact height-index argument and finite point-pair search are given in
[M-214](../M214_FIXED_7_25_EDGE_RATIO_IMPOSSIBILITY_2026-12-14.md).

No Magma commands or Magma outputs are used in the proof.
