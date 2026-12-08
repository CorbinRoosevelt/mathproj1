# 21. Gaussian product: audited gcd and local orientation formulas

Status: exact arithmetic lemmas under the primitive-cuboid hypothesis. This note records a derivation and its limitations; it does **not** claim a new uniform bound on prime support or a solution to the perfect-cuboid problem.

## 1. Setup and triangle scales

Let a primitive integer cuboid have positive integer edges \(a,b,c\), face diagonals \(x,y,z\), and space diagonal \(g\):
\[
x^2=a^2+b^2,\quad y^2=a^2+c^2,\quad z^2=b^2+c^2,
\quad g^2=a^2+b^2+c^2.
\]
Here primitive means \(\gcd(a,b,c)=1\).

Use the three right triangles containing \(g\):
\[
r_4=\gcd(x,c,g),\quad r_5=\gcd(y,b,g),\quad
r_6=\gcd(z,a,g).
\]
Each \(r_j\mid g\). They are pairwise coprime. For example, if a prime divided both \(r_4\) and \(r_5\), it would divide \(x,c,g,y,b\); from \(x^2=a^2+b^2\) and \(p\mid x,b\), it would divide \(a\), and hence all three edges \(a,b,c\), a contradiction. The other pairs are cyclically identical.

A primitive cuboid has exactly one odd edge: no two edges can be odd, since their squared sum would be \(2\pmod4\), and not all edges are even. Thus \(g\) is odd. Put
\[
R=r_4r_5r_6.
\]
Pairwise coprimality and \(r_j\mid g\) imply \(R\mid g\).

The three scaled triples
\[
(x/r_4,c/r_4,g/r_4),\quad
(y/r_5,b/r_5,g/r_5),\quad
(z/r_6,a/r_6,g/r_6)
\]
are primitive Pythagorean triples with odd hypotenuse.

## 2. Gaussian-square factorization

For a primitive Pythagorean triple \((U,V,H)\) with odd hypotenuse, there is a Gaussian integer \(\gamma=m+in\), with \(\gcd(m,n)=1\), \(N(\gamma)=H\), and a Gaussian unit \(\epsilon\), such that
\[
U+iV=\epsilon\gamma^2.
\]
The unit accounts for the possible order and sign of the two legs.

Consequently choose primitive Gaussian integers \(\gamma_4,\gamma_5,\gamma_6\) with
\[
x+ic=r_4\epsilon_4\gamma_4^2,\quad
y+ib=r_5\epsilon_5\gamma_5^2,\quad
z+ia=r_6\epsilon_6\gamma_6^2,
\]
and
\[
N(\gamma_j)=g/r_j.
\]
Set
\[
\Gamma=\gamma_4\gamma_5\gamma_6=m+in,\qquad d=\gcd(m,n).
\]
Then
\[
\mathcal Z=(x+ic)(y+ib)(z+ia)=R\epsilon\Gamma^2
\]
for a Gaussian unit \(\epsilon\).

Since \(N(\Gamma)=g^3/R\) is odd, \(m,n\) have opposite parity. Writing \(m=dM,n=dN\), with \(\gcd(M,N)=1\), gives
\[
\gcd(M^2-N^2,2MN)=1.
\]
Indeed, an odd prime dividing both would divide both \(M,N\), while \(M^2-N^2\) is odd. Hence
\[
\boxed{\gcd(\Re\mathcal Z,\Im\mathcal Z)=R d^2.}
\tag{21.1}
\]

## 3. Proof that \(d\mid g\)

Let \(p\mid d\), and write
\[
e=v_p(g),\qquad t_j=v_p(r_j),\qquad w_j=e-t_j=v_p(N(\gamma_j)).
\]
Then \(p\mid g\), since \(p\mid d\) implies \(p\mid N(\Gamma)=g^3/R\), and every prime divisor of this norm divides \(g\).

As the scales are pairwise coprime, at most one \(t_j\) is positive. In particular each \(w_j\) lies between \(0\) and \(e\).

For odd \(p\), if \(p\mid N(\gamma_j)\), then \(-1\) is a square modulo \(p\), so \(p\) splits in \(\mathbb Z[i]\). Since \(\gamma_j\) is primitive, its valuations at the two Gaussian primes above \(p\) are either \((w_j,0)\) or \((0,w_j)\); they cannot both be positive, since that would mean \(p\mid\gamma_j\) in \(\mathbb Z[i]\), contradicting coprimality of its coordinates.

Call these two choices the two orientations. Let \(W_+\) and \(W_-\) be the sums of the weights \(w_j\) assigned to the two orientations. The two Gaussian-prime valuations of \(\Gamma\) are \(W_+,W_-\), so
\[
v_p(d)=\min(W_+,W_-).
\]
There are at most three weights, each at most \(e\). For any distribution of at most three such weights into two bins, the smaller bin has sum at most \(e\): one bin contains at most one of the at most three weights, and the smaller bin is no larger than that bin. Thus
\[
v_p(d)\le e=v_p(g).
\]
This holds for every prime dividing \(d\), proving
\[
\boxed{d\mid g.}
\tag{21.2}
\]
The argument includes primes dividing cuboid edges: such primes are not excluded; their possible scale valuations are included in the \(t_j\).

## 4. Pairwise Gaussian cross-products

Write \(\gamma_j=m_j+in_j\), and set
\[
S_{ij}=m_im_j+n_in_j,\qquad
D_{ij}=m_in_j-n_im_j.
\]
Then
\[
\overline{\gamma_i}\gamma_j=S_{ij}+iD_{ij}.
\]
Define the normalized triangle coordinates
\[
(U_4,V_4)=(x/r_4,c/r_4),\quad
(U_5,V_5)=(y/r_5,b/r_5),\quad
(U_6,V_6)=(z/r_6,a/r_6),
\]
and
\[
P_{ij}=U_iU_j+V_iV_j,\qquad
Q_{ij}=U_iV_j-V_iU_j.
\]
Because \(U_j+iV_j=\epsilon_j\gamma_j^2\),
\[
P_{ij}+iQ_{ij}
=\overline{(U_i+iV_i)}(U_j+iV_j)
=\eta_{ij}(S_{ij}+iD_{ij})^2
\]
for a Gaussian unit \(\eta_{ij}\). The unit must be retained; it can rotate or change signs of the two coordinates.

Explicitly,
\[
\begin{array}{c|c|c}
ij&P_{ij}&Q_{ij}\\ \hline
45&(xy+bc)/(r_4r_5)&(xb-cy)/(r_4r_5)\\
56&(yz+ab)/(r_5r_6)&(ya-bz)/(r_5r_6)\\
64&(zx+ac)/(r_6r_4)&(zc-ax)/(r_6r_4)
\end{array}
\]
and the norm identity is
\[
\boxed{P_{ij}^2+Q_{ij}^2
=\frac{g^4}{r_i^2r_j^2}
= (S_{ij}^2+D_{ij}^2)^2.}
\tag{21.3}
\]
For odd \(p\), squaring a Gaussian integer doubles the common coordinate valuation, so
\[
v_p(\gcd(P_{ij},Q_{ij}))
=2v_p(\gcd(S_{ij},D_{ij})).
\tag{21.4}
\]

The norm identity also proves that every prime dividing \(\gcd(P_{ij},Q_{ij})\) divides \(g\): if \(p\) divides both coordinates, then \(p^2\mid P_{ij}^2+Q_{ij}^2=(g^2/(r_ir_j))^2\), hence \(p\mid g^2/(r_ir_j)\), and therefore \(p\mid g\). Since (21.4) holds for odd primes and all these norms are odd, the corresponding \(\gcd(S_{ij},D_{ij})\) also has support only among primes dividing \(g\).

The corrected integer identities for the first pair are
\[
x(xy+bc)-c(xb-cy)=yg^2,
\qquad
y(xy+bc)+b(xb-cy)=xg^2.
\]
Cyclically,
\[
y(yz+ab)-b(ya-bz)=zg^2,\
z(yz+ab)+a(ya-bz)=yg^2,
\]
\[
z(zx+ac)-a(zc-ax)=xg^2,\
x(zx+ac)+c(zc-ax)=zg^2.
\]
These are exact but the support conclusion above uses the norm identity (21.3), not these linear identities alone.

## 5. Exact local formula for the cyclic gcd product

Put
\[
G_{ij}=\gcd(S_{ij},D_{ij}),\qquad
\mathcal G=G_{45}G_{56}G_{64}.
\]
Fix an odd prime \(p\mid g\), and use the weights \(w_j=e-t_j\) and orientations from Section 3. An index with \(w_j=0\) is inactive; its orientation is immaterial.

For a pair \(i,j\), the Gaussian integer \(\overline{\gamma_i}\gamma_j\) has valuations at the two primes above \(p\) equal to \((w_j,w_i)\) if the two \(\gamma\)-orientations agree, and has all its valuation on one side if they disagree. Therefore
\[
\boxed{
v_p(G_{ij})=
\begin{cases}
\min(w_i,w_j),&\text{if the orientations agree},\\
0,&\text{if they disagree}.
\end{cases}}
\tag{21.5}
\]
Consequently
\[
\boxed{
v_p(\mathcal G)=
\sum_{i<j\,:,\sigma_i=\sigma_j}\min(w_i,w_j),
\qquad
v_p(d)=\min(W_+,W_-).
}
\tag{21.6}
\]
These formulas cover all cases, including primes dividing edges or triangle scales.

For clarity, the exhaustive cases are:
- Weights \((e,e,e)\): all orientations equal gives \((v_p(d),v_p(\mathcal G))=(0,3e)\); a \(2+1\) split gives \((e,e)\).
- Weights \((e,e,e-t)\), \(0<t<e\): all equal gives \((0,3e-2t)\); a split with the reduced weight alone gives \((e-t,e)\); a split with the reduced weight paired with one full weight gives \((e,e-t)\).
- Weights \((e,e,0)\): the two active orientations equal gives \((0,e)\); opposite gives \((e,0)\).

In particular, the previously circulated case table omitted the all-equal orientation when the scale valuation is strictly between \(0\) and \(e\). Its correct value is \((0,3e-2t)\), as recorded above.

## 6. What this does and does not establish

Established:
1. \(r_4,r_5,r_6\) are pairwise coprime and their product divides \(g\).
2. The exact gcd identity (21.1).
3. The divisibility \(d\mid g\).
4. The pairwise cross-product norm identity and the local formulas (21.5)–(21.6), with the scale-prime cases included.

Not established:
- Any uniform bound on the prime support of \(g\), \(d\), or the triangle scales.
- Any restriction on the number of distinct primes dividing \(g\).
- Any global relation between the local orientation assignments at different primes that yields such a bound.
- Any contradiction to the existence of a perfect cuboid.

The formulas are a precise description of the Gaussian-product gcd, not a solution strategy by themselves. The next useful step, if this branch is continued, must find a genuinely global relation among the three primitive Gaussian factors; further rearrangements of (21.3) or (21.6) alone are unlikely to help.

## 7. Correction log for this branch

- The cross-product identities for \(P_{45}=xy+bc\), \(Q_{45}=xb-cy\) previously appeared with incorrect coefficients. The corrected identities are those in Section 4.
- The claim that the linear identities alone prove support on \(g\) was insufficient. The valid proof uses the norm identity (21.3).
- The local table previously omitted the all-equal orientation for weights \((e,e,e-t)\). The missing case is \(v_p(d)=0\), \(v_p(\mathcal G)=3e-2t\).
- No claim of novelty in the literature is made here; this note records the derivation and its audited scope.
