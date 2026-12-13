# Gap-variable sign-resolved factorization of the edge-pair gcds

**Status:** exact arithmetic factorization for a hypothetical primitive perfect cuboid. It refines the common-hypotenuse factor-pair picture but gives no contradiction by itself.

## 1. Six factors and three square products

Use
\[
\alpha=D-u,\quad b=(D-v)/2,\quad c=(D-w)/2,\quad
Y=y/2,\quad Z=z/2,
\]
and
\[
D=\alpha+2b+2c+2h,\qquad
h^2=\alpha(b+c)+2bc.
\]
Define
\[
A_-=\alpha,\quad A_+=2D-\alpha,
\]
\[
B_-=b,\quad B_+=D-b,\qquad
C_-=c,\quad C_+=D-c.
\]
Then
\[
A_-A_+=x^2,\qquad B_-B_+=Y^2,\qquad C_-C_+=Z^2. \tag{1}
\]
The primitive condition gives \(\gcd(\alpha,b,c)=1\).

For each cross-cell define
\[
R^{AB}_{ij}=\sqrt{\gcd(A_i,B_j)},\quad
R^{AC}_{ik}=\sqrt{\gcd(A_i,C_k)},\quad
R^{BC}_{jk}=\sqrt{\gcd(B_j,C_k)}
\]
for \(i,j,k\in\{-,+\}\). The square roots are integers, as proved below.

## 2. Every cross-cell gcd is a square

Consider an odd prime \(p\) dividing \(A_i\) and \(B_j\). Then \(p\mid x,y\). If it also divided the other \(A\)-factor, it would divide \(2D=A_-+A_+\), hence \(D\); together with \(p\mid x,y\), the body-diagonal equation would force \(p\mid z\), contradicting primitiveness. Thus the other \(A\)-factor is a \(p\)-unit, and \(v_p(A_i)=2v_p(x)\) is even. The same argument with \(B_-+B_+=D\) shows \(v_p(B_j)=2v_p(Y)\) is even. Hence \(v_p(\gcd(A_i,B_j))\) is even.

The \(A,C\) case is identical. For \(B,C\), the same argument works for odd primes. At \(p=2\), exactly one of \(B_-,B_+\) is even and exactly one of \(C_-,C_+\) is even, since each pair sums to odd \(D\). If 2 divides a cross-cell gcd, it is the unique even-even cell; its two valuations are even because \(Y^2=B_-B_+\) and \(Z^2=C_-C_+\), with the other factor in each product odd.

Thus all twelve cross-cell gcds are perfect squares.

## 3. The twelve square roots are pairwise coprime

If a prime divides two cells in the same \(2\times2\) matrix, it divides both factors in at least one row. It therefore divides \(D\) and the corresponding edge, as well as another edge; the body-diagonal equation forces the third edge to be divisible by that prime.

If it divides cells from two different matrices, either it divides one factor from each of the three rows, hence all three edges, or it divides both factors in one row and at least one factor in each of the other two rows. Again it divides \(D\) and all three edges. Both cases contradict primitiveness.

The prime 2 occurs in at most one cell, namely the even-even cell of the \(B,C\) matrix. Therefore all twelve \(R\)'s are pairwise coprime.

## 4. Exact reconstruction of the pairwise edge gcds

Every odd prime dividing \(x,y\) lies in exactly one \(A,B\) cell. Since the other factor in each row is a unit at that prime, its exponent in the corresponding \(R^{AB}_{ij}\) is exactly its exponent in \(\gcd(x,y)\). The same applies to \(x,z\). For \(y,z\), the \(B,C\) cells reconstruct \(\gcd(Y,Z)\); the extra factor 2 in \(y,z\) is kept separate. Hence
\[
\boxed{\gcd(x,y)=\prod_{i,j}R^{AB}_{ij},\qquad
\gcd(x,z)=\prod_{i,k}R^{AC}_{ik},}
\]
\[
\boxed{\gcd(y,z)=2\prod_{j,k}R^{BC}_{jk}.} \tag{2}
\]
All products range over the four sign cells in the indicated matrix.

## 5. The gap equation routes each sign cell into a linear factor

The gap equation gives the following divisibilities:
\[
\begin{array}{c|cccc}
AB\text{ cell} & (--)&(-+)&(+-)&(++)\\ \hline
R^{AB}_{ij}\text{ divides} & h & h+2c & h+2c & h+4c
\end{array}
\]
\[
\begin{array}{c|cccc}
AC\text{ cell} & (--)&(-+)&(+-)&(++)\\ \hline
R^{AC}_{ik}\text{ divides} & h & h+2b & h+2b & h+4b
\end{array}
\]
\[
\begin{array}{c|cccc}
BC\text{ cell} & (--)&(-+)&(+-)&(++)\\ \hline
R^{BC}_{jk}\text{ divides} & h & h+\alpha & h+\alpha & h+2\alpha.
\end{array} \tag{3}
\]

For clarity, the nontrivial \(AB\) congruences are as follows. If \(p^k\) divides the cell gcd, then \(k\) is even. In the \((-+)\) cell, \(p^k\mid\alpha,B_+\), so
\[
b\equiv-\alpha-2c-2h\pmod{p^k}.
\]
Substitution into \(h^2=\alpha(b+c)+2bc\) gives
\[
(h+2c)^2\equiv-\alpha(\alpha+3c+2h)\equiv0\pmod{p^k}.
\]
In the \((+-)\) cell, \(p^k\mid A_+,b\), so \(\alpha\equiv-4(c+h)\) and \(h^2\equiv\alpha c\); again \((h+2c)^2\equiv0\pmod{p^k}\).

In the \((++)\) cell, \(p^k\mid A_+,B_+\). Subtracting the two factor congruences gives \(3b+2c+2h\equiv0\); using \(B_+\equiv0\) and the gap equation gives
\[
(b-2c)^2\equiv0,\qquad
(h+4c)^2\equiv0\pmod{p^k}.
\]
The \((--)\) cell gives \(h^2\equiv0\). Since \(k\) is even, these square congruences imply the stated divisibilities by the corresponding square roots. The \(AC\) table is symmetric. For \(BC\), the mixed cells use
\[
(h+\alpha)^2\equiv\alpha(\alpha+c+2h)
\quad\text{or}\quad
\alpha(\alpha+b+2h)\equiv0,
\]
and the \((++)\) cell uses \(b\equiv c\), \(\alpha+3b+2h\equiv0\), giving
\[
(h+2b)^2\equiv0,\qquad (h+2\alpha)^2\equiv0.
\]
These congruences also cover the 2-primary \(BC\) cell.

Because the twelve roots are pairwise coprime, the two middle roots in each matrix, which divide the same linear factor, have product dividing that factor. Combining (2) and (3) yields the compact consequences
\[
\boxed{\gcd(x,y)\mid h(h+2c)(h+4c),}
\]
\[
\boxed{\gcd(x,z)\mid h(h+2b)(h+4b),}
\]
\[
\boxed{\gcd(y/2,z/2)\mid h(h+\alpha)(h+2\alpha).} \tag{4}
\]

## 6. Relation to the common-hypotenuse gcd coordinates

In M-188's notation, \(\gcd(x,y)=d_b\), \(\gcd(x,z)=d_c\), and \(\gcd(y/2,z/2)=g\). Thus (4) refines those three pairwise edge-gcd factors by routing each prime into one of four sign cells. The result is compatible with M-188's pairwise-coprime gcd architecture; it does not yet force any of \(d_b,d_c,g\) to be 1.

**No contradiction or proof of nonexistence is claimed.**
