# Inert-prime parity crosswalk between the fifth Kummer factor and the four-quotient affine map

**Date:** 2026-12-11  
**Claim:** M-182  
**Status:** exact conditional local compatibility theorem. It shows that M-180's primewise K± selector is precisely the local valuation-parity output predicted by M-91's affine fifth-factor gluing. It is a consistency result, not an E1 obstruction.

## 1. Setup

Assume a hypothetical primitive perfect cuboid satisfying E1, so the associated genus-five curve has its rational point and the M-90/M-91 five-half Kummer package applies.

Write the second primitive Euclid triple as
\[
U=U_2,\quad V=V_2,\quad W=W_2,\qquad W^2=U^2+V^2.
\]
Let p be an odd prime with
\[
p\equiv7\pmod8,\qquad p\mid V^2-U^2,
\]
and put
\[
e=v_p(V^2-U^2).
\]
As in M-180, define \(\kappa,\sigma\in\{\pm1\}\) by
\[
U\equiv\kappa V\pmod p,\qquad E\equiv-\sigma G\pmod p.
\]
M-180 proves p∤EG and says K_+=VE+UG is the selected factor exactly when \(\kappa=\sigma\).

The fifth elliptic half uses
\[
K_{UV}=VE+UG,\quad K_{UW}=WE+UD,\quad K_{VW}=WG+VD.
\]
Its Kummer vector is
\[
\delta_B=
\left(
\left[\frac{K_{UV}K_{UW}}{VW}\right],
\left[\frac{K_{UV}K_{VW}}{UW}\right],
\left[\frac{K_{UW}K_{VW}}{UV}\right]
\right)
\in(\mathbb Q^\times/\mathbb Q^{\times2})^3.
\]
For a squareclass vector, write \(\nu_p(\delta_B)\in\mathbb F_2^3\) for its three p-valuation parities.

## 2. Theorem (M-182)

Under the assumptions above,
\[
\boxed{
\nu_p(\delta_B)=
\begin{cases}
(e,e,0),&\kappa=\sigma,\\
(0,0,0),&\kappa\ne\sigma.
\end{cases}
}
\tag{1}
\]
Equivalently, the fifth Kummer vector has its first two local valuation bits switched on together exactly when M-180 selects K_+; its third bit is always zero.

Moreover, this is exactly the value predicted by M-91's affine relation from the six unweighted sum-edge parities. Thus the primewise selector of M-180 is not a new Kummer rank: it is the explicit local realization of the affine fifth-factor gluing already encoded by the four earlier quotients.

## 3. Proof from the weighted-sum side

Since p|V²−U² and gcd(U,V)=1, p∤UV. Also
\[
W^2\equiv2V^2\pmod p,
\]
so p∤W. Under E1, the M-181/M-178 valuation argument gives p∤D; M-180 gives p∤E,G.

M-180's exact valuation formula is
\[
v_p(K_{\rm sel})=2v_p(B)+e.
\]
Exactly one of K_+,K_- is divisible. Therefore
\[
v_p(K_{UV})\equiv
\begin{cases}
e\pmod2,&\kappa=\sigma,\\
0\pmod2,&\kappa\ne\sigma.
\end{cases}
\tag{2}
\]

For the other two weighted pairs, M-90 gives
\[
K_{UW}K_{UW}^-=V^2B^2,\qquad
K_{VW}K_{VW}^-=U^2B^2,
\]
where \(K_{UW}^-=WE-UD\) and \(K_{VW}^-=WG-VD\). Since p∤U,V,W,E,G,D, the two members of either pair cannot both be divisible by p: if both were, their sum would force p|WE or p|WG, respectively. Their product has even p-valuation, so each individual member has even p-valuation. In particular,
\[
v_p(K_{UW})\equiv v_p(K_{VW})\equiv0\pmod2.
\tag{3}
\]
The denominators U,V,W in \(\delta_B\) are p-units. Equations (2)–(3) give (1).

## 4. The same vector from M-91's affine gluing

Let
\[
s_p=
\bigl(
v_p(B+E),v_p(B+G),v_p(B+D),
v_p(E+G),v_p(E+D),v_p(G+D)
\bigr)\pmod2.
\]
We first show
\[
s_p=(0,0,0,\eta,0,0),
\qquad
\eta\equiv e\,\mathbf1_{\{\sigma=+1\}}\pmod2.
\tag{4}
\]

By the M-181/M-178 valuation argument, p∤D. Since p∤U,V, any physical edge support is one of:
- ordinary AC support, p|u and p|A,C,F, with p∤B;
- singleton-B support, p|B and p∤A,C,F;
- no edge support.

The five nonexceptional sum/difference products are
\[
\begin{gathered}
(B+E)(E-B)=A^2,\quad
(B+G)(G-B)=C^2,\quad
(B+D)(D-B)=F^2,\\
(E+D)(D-E)=C^2,\quad
(G+D)(D-G)=A^2.
\end{gathered}
\]
In each of the three support cases, the two endpoints of each displayed pair cannot both be divisible by p. Its product has even valuation (twice an edge valuation, or zero), so the sum factor has even valuation. Thus the five corresponding entries of s_p are zero.

For the exceptional pair,
\[
(E+G)(E-G)=A^2-C^2=u^2(U^2-V^2).
\]
Since p∤EG, exactly one of E+G,E−G is divisible. If \(\sigma=+1\), then p|E+G and
\[
v_p(E+G)=2v_p(u)+e\equiv e\pmod2.
\]
If \(\sigma=-1\), E+G is a p-unit. This proves (4).

Applying the valuation-parity homomorphism to M-91's unconditional §2 affine Kummer identity gives
\[
\nu_p(\delta_B)=\nu_p(c)+\phi(s_p),
\]
where. Unlike M-91 §4A's use of M-28's all-odd rank-two Kummer-T branch, no such branch assumption is used here: we derive the required (s_p) directly from the five nonexceptional sum/difference identities and the exceptional (E,G) identity.
\[
\begin{aligned}
c_1&=\left[\frac{(U+V)(U+W)}{VW}\right],\\
c_2&=\left[\frac{(U+V)(V+W)}{UW}\right],\\
c_3&=\left[\frac{(U+W)(V+W)}{UV}\right],
\end{aligned}
\]
and
\[
\phi(BE,BG,BD,EG,ED,GD)
=(BG+BD+EG+ED,\ BE+BD+EG+GD,\ BE+BG+ED+GD).
\]
Because p|U²−V², exactly one of U−V,U+V is divisible. Also p divides neither U+W nor V+W: either divisibility, together with W²≡2V² and U²≡V², would force p|V. Hence the p-valuation parity of c is
\[
\nu_p(c)=
\begin{cases}
(e,e,0),&\kappa=-1,\\
(0,0,0),&\kappa=+1.
\end{cases}
\tag{5}
\]
From (4), \(\phi(s_p)=(\eta,\eta,0)\), so
\[
\nu_p(\delta_B)
=
\bigl(e\,\mathbf1_{\{\kappa=-1\}}+
e\,\mathbf1_{\{\sigma=+1\}},
\ e\,\mathbf1_{\{\kappa=-1\}}+
e\,\mathbf1_{\{\sigma=+1\}},
\ 0\bigr).
\]
The first two entries equal e exactly when \(\kappa=\sigma\), and otherwise vanish. This is precisely (1), proving that the direct weighted-sum computation and the M-91 affine prediction agree. \(\square\)

## 5. What the compatibility does—and does not—settle

This closes the valuation-parity crosswalk left implicit by M-91/M-92: the local K_+ versus K_- selector is exactly the affine image of the old four-quotient sum-edge state. There is no parity-level contradiction and no additional fifth-factor Kummer rank.

M-181 supplies a different condition at these same primes: p∤H R L, and E1 forces
\[
\left(\frac{R/H}{p}\right)=
\left(\frac{L/H}{p}\right)=1.
\]
M-182 does not determine the unit part of K_+ at p, nor express that unit character in terms of the E1 root-residue character. The remaining target is therefore genuinely unit-level (or higher p-adic leading-unit level), not another valuation-parity comparison.

No E1 proof or perfect-cuboid nonexistence result is claimed.

## 6. Dependencies

- M-90: fifth elliptic half and the three weighted sum/difference product identities.
- M-91: affine fifth-factor Kummer gluing and the six-edge linear map.
- M-178/M-181: p∤D under E1.
- M-180: inert-prime signed selector and exact valuation of K_sel.
- M-181: complementary E1 root-unit residue condition.
