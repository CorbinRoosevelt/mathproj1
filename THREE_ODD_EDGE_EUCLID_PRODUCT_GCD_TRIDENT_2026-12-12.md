# M-191: the three odd-edge Euclid products have one exact common gcd

**Date:** 2026-12-12  
**Scope:** every hypothetical primitive perfect cuboid, in the notation of M-188.  
**Status:** exact corollary of the M-188 cross-parametrization; useful prime-support organization, but no new obstruction or nonexistence result.

## 1. Setup

Write the unique odd edge as (a), and the even edges as
[
B=2gb,qquad C=2gc,qquad gcd(b,c)=1,
]
where (g=gcd(B/2,C/2)). Put (k^2=b^2+c^2). Then ((b,c,k)) is a primitive Pythagorean triple, so (b,c,k) are pairwise coprime. Let
[
d_b=gcd(a,b),quad d_c=gcd(a,c),quad d_k=gcd(a,k).
]
M-188 proves that (d_b,d_c,d_k) are pairwise coprime and (d_k=H_a=gcd(D,a)).

Parametrize the three odd-edge right triangles by coprime opposite-parity pairs:
[
egin{aligned}
a/d_b&=r^2-s^2,& gb/d_b&=rs,\
a/d_c&=p^2-q^2,& gc/d_c&=pq,\
a/d_k&=m^2-n^2,& gk/d_k&=mn.
end{aligned}
	ag{1}
]
The pair labels are chosen independently; swapping the two even-leg coordinates within a Euclid pair does not affect its product.

## 2. Exact common-gcd theorem

The three parameter products satisfy
[
oxed{gcd(rs,pq)=gcd(rs,mn)=gcd(pq,mn)=g.}
	ag{2}
]

**Proof.** From (1),
[
rs=grac b{d_b},qquad
pq=grac c{d_c},qquad
mn=grac k{d_k}.
]
Since (b,c,k) are pairwise coprime and (d_bmid b,d_cmid c,d_kmid k), the three quotients
[
R=rac b{d_b},qquad S=rac c{d_c},qquad T=rac k{d_k}
]
are pairwise coprime. Thus
[
rs=gR,quad pq=gS,quad mn=gT,
]
and (2) follows. (square)

Equivalently,
[
oxed{rac{rs}{g},quadrac{pq}{g},quadrac{mn}{g}
	ext{ are pairwise coprime positive integers}.}
	ag{3}
]
The primitive Pythagorean relation on ((b,c,k)) becomes
[
oxed{(d_bR)^2+(d_cS)^2=(d_kT)^2.}
	ag{4}
]
This is exactly the third odd-edge triangle, not an additional equation.

## 3. Prime-support interpretation

For every rational prime (ell
mid g), at most one of (rs,pq,mn) is divisible by (ell). For every (ell^tVert g), all three products have valuation at least (t), and
[
v_ell(rs)-t,quad v_ell(pq)-t,quad v_ell(mn)-t
]
are the valuations of the pairwise-coprime integers (R,S,T). Consequently at most one of these three excess valuations is nonzero.

Because each Euclid pair is internally coprime, a prime dividing one of its products divides exactly one coordinate of that pair. Hence each (ellmid g) selects one coordinate from each of the three pairs ((r,s),(p,q),(m,n)): there are eight possible coordinate-orientation patterns. The common exponent (v_ell(g)) occurs in all three products; any extra exponent can occur in only one of the three products.

Also (g) is odd: (B/2) and (C/2) have opposite parity in a primitive cuboid, so their gcd has no factor 2.

This is a concise three-pair version of the shared-parameter-product phenomenon. It sharpens the two-pair identity (gcd(rs,pq)=g) by showing that the third odd-edge parametrization has the same common gcd, and that the residual products are pairwise coprime.


## 4. Explicit dictionary to the standard master tuple

Let Peschmann's two Euclid pairs be ((alpha,eta)) and ((mu,
u)), and set
\[
U_1=\alpha^2-\beta^2,\quad V_1=2\alpha\beta,\qquad
U_2=\mu^2-\nu^2,\quad V_2=2\mu\nu,
\]
with (h=\gcd(U_1,U_2)), (U_1=hu_1), (U_2=hu_2). The standard primitive Euler-brick edges are
\[
a=hu_1u_2,\qquad B=V_1u_2,\qquad C=u_1V_2.
\]
The M-188 odd-edge gcds and the first two M-191 Euclid pairs are exactly
\[
d_b=u_2,\quad d_c=u_1,\quad (r,s)=(\alpha,\beta),\quad(p,q)=(\mu,\nu),
\]
up to the harmless ordering convention within each pair. Also
\[
g=\gcd(B/2,C/2)=\gcd(\alpha\beta,\mu\nu)=\gcd(rs,pq).
\]
The third pair ((m,n)) is the Euclid pair for the body-diagonal triangle ((a,G,D)), where (G=2gk), and (d_k=\gcd(a,k)=\gcd(a,D)). The identity
\[
(d_brs)^2+(d_cpq)^2=(d_kmn)^2
\]
therefore reads
\[
(B/2)^2+(C/2)^2=(G/2)^2,
\]
which is exactly the standard master condition (B^2+C^2=G^2), divided by four. Thus the three-pair presentation is not a competing parametrization: it is Peschmann's complete two-pair master tuple, together with the Euclid parametrization of the space-diagonal triangle. The third pair records the square root of the master condition in a second way; it does not create an independent degree of freedom.


### Refinement: the third scale is the master gcd's (G)-part

In the master-tuple notation above, put (q_A=gcd(a,G)), where (G^2=B^2+C^2). Then
\[
\boxed{d_k=q_A=\gcd(h,G),\qquad \ell=\frac{h}{q_A}.}
\]
Indeed, if a prime divided (u_1) and (G), then it would divide (C=u_1V_2) and (G), hence (B=V_1u_2); since (gcd(u_1,u_2)=1), it would divide (V_1), contradicting (gcd(U_1,V_1)=1) and (u_1\mid U_1). Thus (gcd(u_1,G)=1), and symmetrically (gcd(u_2,G)=1). Therefore
\[
\gcd(a,G)=\gcd(hu_1u_2,G)=\gcd(h,G).
\]
M-188 gives (d_k=\gcd(a,G)=\gcd(a,k)), and (a/(d_bd_cd_k)=h/q_A). This makes the relation between M-188's five-factor split and the standard master-tuple gcd explicit: the two first odd-edge gcds remove (u_2,u_1), while the third removes precisely the (G)-supported part (q_A) of (h).

## 5. Relation to existing parametrizations and limits

Peschmann's 2026 master-tuple reduction parametrizes every primitive Euler brick using two coprime opposite-parity Euclid pairs and imposes a third Pythagorean square condition (arXiv:2604.28072, Theorem 1.2 and §1.2). Thus the existence of a two-pair master parametrization is established prior art. M-191 does not replace it or provide a new parametrization of all bricks; it records the exact common-gcd organization when all three odd-edge triangles are parametrized at once.

Peschmann's 1,072-fibre result and Cipollini's subsequent elimination of the other 968 fibres cover all admissible master fibres with (mle100), but remain bounded in that master parameter. M-191 does not change that boundary.

The theorem is an exact repackaging of M-188 and the primitive relation (b^2+c^2=k^2). It does **not** force (g=1), constrain the eight orientation patterns incompatibly, bound the parameters, or imply that any factor vanishes. It should be used only as a bookkeeping interface if a later argument genuinely couples the three parameter pairs' coordinate orientations.

## 6. Crosslinks

- M-188: `ODD_EDGE_GCD_COMMON_HYPOTENUSE_SCALE_BRIDGE_2026-12-12.md`.
- M-50: `SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md`.
- Peschmann, arXiv:2604.28072; Cipollini, arXiv:2609.14526.
