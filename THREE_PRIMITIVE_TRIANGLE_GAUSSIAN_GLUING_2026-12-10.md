# The three primitive Pythagorean triangles hidden in the master/E1 Gaussian squares

**Date:** 2026-12-10  
**Claim:** M-40  
**Status:** exact gcd-identification theorem and exact side-gluing parameterization; no contradiction.

## 1. Master-tuple coordinates and the physical lengths

Write
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\qquad
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
and let
\[
g=\gcd(U_1,U_2),\quad
A=\frac{U_1U_2}{g},\quad
B=\frac{V_1U_2}{g},\quad
C=\frac{U_1V_2}{g},\quad
E=\frac{W_1U_2}{g}.
\]
On a Master-Hit, put
\[
T^2=(V_1U_2)^2+(U_1V_2)^2,\qquad G=T/g.
\]
Then the master-square equation is exactly
\[
B^2+C^2=G^2.
\]
The E1 norm is
\[
f_1=(W_1U_2)^2+(U_1V_2)^2
=g^2(E^2+C^2).
\]
Thus E1 is precisely the additional assertion that the space diagonal \(D=\sqrt{E^2+C^2}\) is an integer.

For a perfect cuboid, the three relevant right triangles are
\[
B^2+C^2=G^2,\qquad
E^2+C^2=D^2,\qquad
A^2+G^2=D^2.
\]
They are the face triangle on \(B,C\), and the two body-diagonal triangles sharing \(D\).

## 2. The three gcd normalizations are exactly physical triangle gcds

Define
\[
e=\gcd(B,C),\qquad
q_C=\gcd(E,C),\qquad
q_A=\gcd(A,G).
\]
The standard identity \(\gcd(x,y)=\gcd(x,\sqrt{x^2+y^2})\) for integer right triangles shows that each is also the gcd of either leg with its hypotenuse. In a perfect cuboid these are the corresponding three-atom gcds; they are pairwise coprime.

The master normalization from M-39 is
\[
d=\gcd(V_1U_2,U_1V_2).
\]
Since \(V_1U_2=gB\) and \(U_1V_2=gC\),
\[
\boxed{d=g e.}
\]

The E1 normalization is
\[
g_0=\gcd(W_1U_2,U_1V_2).
\]
Since \(W_1U_2=gE\) and \(U_1V_2=gC\),
\[
\boxed{g_0=g q_C.}
\]
In particular, the earlier factorization \(g_0=g\,c\), with \(c=\gcd(W_1,V_2)\), identifies the cross-factor as the physical atom:
\[
\boxed{c=q_C.}
\]
This follows directly from \(g_0=g\gcd(E,C)\), so it does not require a separate coprimality guess about the Euclid parameters.

Finally, M-39 used
\[
h=\gcd(T,U_1U_2).
\]
But \(T=gG\) and \(U_1U_2=gA\), hence
\[
\boxed{h=g q_A.}
\]

Therefore the three normalization factors in M-39 are not abstract gcds:
\[
\boxed{(d,g_0,h)=g(e,q_C,q_A).}
\]

## 3. M-39's three Gaussian integers are the three cuboid triangles

After dividing by their exact gcds, the three Gaussian integers become
\[
\boxed{
\frac{V_1U_2+iU_1V_2}{d}=\frac{B+iC}{e},
}
\]
\[
\boxed{
\frac{W_1U_2+iU_1V_2}{g_0}=\frac{E+iC}{q_C},
}
\]
and
\[
\boxed{
\frac{T+iU_1U_2}{h}=\frac{G+iA}{q_A}.
}
\]
Their norms are respectively
\[
(G/e)^2,\qquad (D/q_C)^2,\qquad (D/q_A)^2
\]
when the corresponding hypotenuses are integral. The first is integral already on every Master-Hit; the second and third become integer squares exactly on the E1 branch.

This clarifies the status of M-39: its two linked Gaussian squares and its difference-of-squares Pythagorean triple are exactly the three primitive right triangles of a hypothetical cuboid, written in master coordinates. The identity is useful as a cross-program bridge, but by itself it is **not an additional obstruction beyond the cuboid equations**.

## 4. The exact side-gluing equations

For a perfect cuboid, each normalized triangle is primitive. Since \(E/q_C\) is odd and \(C/q_C\) is even, there are coprime \(r>s>0\), of opposite parity, such that
\[
\frac{E}{q_C}=r^2-s^2,\quad
\frac{C}{q_C}=2rs,\quad
\frac{D}{q_C}=r^2+s^2.
\]
Similarly, since \(A/q_A\) is odd and \(G/q_A\) is even, there are coprime \(R>S>0\), of opposite parity, such that
\[
\frac{A}{q_A}=R^2-S^2,\quad
\frac{G}{q_A}=2RS,\quad
\frac{D}{q_A}=R^2+S^2.
\]
For the face triangle, let \((x,y)\) be its coprime opposite-parity Euclid parameters. Its two legs \(B/e,C/e\) have opposite parity, so one is \(x^2-y^2\), the other \(2xy\), and
\[
\frac{G}{e}=x^2+y^2.
\]

The common physical sides force
\[
\boxed{
C=e\,(C/e)=q_C(2rs),\quad
G=e(x^2+y^2)=q_A(2RS),\quad
D=q_C(r^2+s^2)=q_A(R^2+S^2).
}
\]
Also
\[
E=q_C(r^2-s^2),\qquad A=q_A(R^2-S^2).
\]
Because \(\gcd(e,q_C)=\gcd(e,q_A)=\gcd(q_C,q_A)=1\), these yield the divisibility consequences
\[
q_C\mid C/e,\qquad q_A\mid G/e,
\]
and
\[
q_A\mid r^2+s^2,\qquad q_C\mid R^2+S^2.
\]
Writing \(k=C/(e q_C)\) and \(\ell=G/(e q_A)\), the first two side equations simplify to
\[
\boxed{2rs=e k,\qquad 2RS=e\ell,}
\]
while the shared space diagonal gives a positive integer \(w=D/(q_Aq_C)\) with
\[
\boxed{r^2+s^2=q_A w,\qquad R^2+S^2=q_C w.}
\]
These are exact simultaneous constraints on the three primitive Pythagorean parameter pairs. They expose the crossed placement of \(q_A\) and \(q_C\) in the two hypotenuse sums.

## 5. What is and is not gained

The useful sharpening is the exact identification
\[
d=g e,\quad g_0=g q_C,\quad h=g q_A,
\]
and the resulting side-gluing system. In particular, the M-39 shared-coordinate ratio becomes the simple physical ratio
\[
\frac{d}{g_0}=\frac{e}{q_C}.
\]
The two Gaussian squares are the primitive triangles \((B,C,G)\) and \((E,C,D)\), while the difference identity supplies \((A,G,D)\).

This does **not** prove that the side-gluing system is insoluble. The conditions are a reformulation of the three linked Pythagorean triangles, and a new contradiction would require an additional argument using the coprimality and prime-support constraints on \(e,q_A,q_C\), or a global descent on the three parameter pairs. No such argument is claimed here.

The 5-adic one-atom theorem remains compatible with this description: exactly one of the six physical gcd atoms contains 5, so at most one of \(e,q_A,q_C\) contains 5. The side-gluing equations do not yet force which one it is.

## 6. Exact audit and crosslinks

- Audit: `three_triangle_gaussian_gluing_audit.py`.
- M-39 nested Gaussian-square reduction: `NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md`.
- Master/E1 gcd split: `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md`.
- Physical gcd trident: `CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md`.
- 5-adic E1 signatures: `E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md`.

The script checks the three gcd identities and primitive normalization identities on the two M-38 Master-Hits. Their E1 and space-diagonal norms are intentionally left nonsquare; only the first triangle is asserted to have an integer hypotenuse on those examples.


## M-41 Gaussian signed-channel crosslink (2026-12-10)

The q_A torsion sign rho_1 is now identified with Peschmann's Gaussian gcd bundle: rho_1=+1 iff p divides G_-=gcd(am-bn,an-bm)=d_{++}d_{--}, and rho_1=-1 iff p divides G_+=gcd(am+bn,an+bm)=d_{+-}d_{-+}. Peschmann 2604.28072 Theorem 2.1 already gives the disjoint product g_+g_-=g; M-41 resolves the four signed subchannels and links them to M-38. Since G_±²|f1, q_A primes have f1 valuation at least two and cannot be generic exponent-one blockers. See GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md.


## M-43 split-prime consequence

The crossed hypotenuse equations in this note immediately imply q_A|r^2+s^2 and q_C|R^2+S^2. Since both parameter pairs are primitive, every odd prime dividing q_A or q_C must be 1 mod 4. For p|q_A, E/C≡r/s is a square root of -1 mod p; the face triangle also gives (B/C)^2≡-1, and E/B is their relative sign. See CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md.


## M-44 E1 Brahmagupta factor gcd

The two Peschmann Brahmagupta factors R and L satisfy gcd(R,L)=q_Bq_C, where q_B=gcd(F,B) and q_C=gcd(E,C). Thus the cross-atoms q_B,q_C are exactly the common content of the two factors of f1=RL. After dividing by q_Bq_C, the factors are coprime; E1 requires each to be a square. See BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md.


## M-50 completion: the q_B body-diagonal triangle

The third body-diagonal primitive Gaussian integer is alpha_qB=(F+iB)/q_B=(U_1W_2+iU_2V_1)/(gq_B), with norm (D/q_B)^2. It is the missing symmetric companion to the q_A and q_C representations displayed above. All three body-diagonal Gaussian integers have the same unnormalized norm g^2D^2 and coordinate gcds gq_A,gq_B,gq_C. See SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md.
