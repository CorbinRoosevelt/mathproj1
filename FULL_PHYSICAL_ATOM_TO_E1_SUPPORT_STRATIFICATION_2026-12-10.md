# The full diagonal/ordinary-atom support stratification of the E1 norm

**Date:** 2026-12-10  
**Claim:** M-49  
**Status:** hand proof in the standard primitive opposite-parity master-tuple domain, composed with the all-odd rank-two Kummer-T support/index theorems where torsion labels are invoked. This extends M-47 from q_A primes to every odd prime in the master normalization g, and combines it with M-48 to classify all six physical gcd atoms relative to the two E1 Brahmagupta factors. It is not a global obstruction.

## 1. Master dictionary with physical atom names kept distinct

Write
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\qquad
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
and \(g=\gcd(U_1,U_2)\). To avoid collision with the physical gcd atoms, put
\[
u_0=U_1/g,\qquad v_0=U_2/g.
\]
The physical lengths and face diagonals are
\[
A=gu_0v_0,\quad B=v_0V_1,\quad C=u_0V_2,\quad
E=v_0W_1,\quad F=u_0W_2,\quad G=T/g,
\]
where
\[
T^2=(V_1U_2)^2+(U_1V_2)^2.
\]
The physical gcd atoms are
\[
u=\gcd(A,C)=u_0,\quad v=\gcd(A,B)=v_0,\quad
e=\gcd(B,C)=\gcd(V_1,V_2),
\]
\[
q_A=\gcd(A,D),\quad q_B=\gcd(B,F)=\gcd(W_2,V_1),\quad
q_C=\gcd(C,E)=\gcd(W_1,V_2).
\]
These exact identities are recorded in CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md and M-44.

For the E1 Brahmagupta factorization, put
\[
P_\pm=am\pm bn,\qquad Q_\pm=an\pm bm,
\]
\[
R=P_+^2+Q_+^2=W_1W_2+V_1V_2,\quad
L=P_-^2+Q_-^2=W_1W_2-V_1V_2,
\]
\[
H=\gcd(R,L)=q_Bq_C,\quad R_0=R/H,\quad L_0=L/H.
\]
Then \(\gcd(R_0,L_0)=1\). Also
\[
G_+=\gcd(P_+,Q_+)=d_{+-}d_{-+},\qquad
G_-=\gcd(P_-,Q_-)=d_{++}d_{--},
\]
and \(G_+^2\mid R,\ G_-^2\mid L\).

## 2. The master gcd g is exactly the exclusive E1 layer

**Lemma 1.** For every odd prime p,
\[
p\mid g\iff p\mid U_1\text{ and }p\mid U_2.
\]
Such a prime lies in exactly one of the four pairwise-coprime signed channels
\[
d_{++},d_{--},d_{+-},d_{-+},
\]
and hence in exactly one of \(G_-\) or \(G_+\). More precisely,
\[
p\mid G_-\iff p\mid d_{++}d_{--},\qquad
p\mid G_+\iff p\mid d_{+-}d_{-+}.
\]

**Proof.** Since \(U_1=(a-b)(a+b)\), an odd prime dividing \(U_1\) divides exactly one of \(a-b,a+b\); it cannot divide both because \(\gcd(a,b)=1\). Similarly a prime dividing \(U_2=(m-n)(m+n)\) divides exactly one of \(m-n,m+n\). Thus p lies in exactly one signed cross-gcd. The factorizations of \(G_\pm\) are M-41. \(\square\)

The physical support of a prime p|g is also rigid. Let
\[
r_1=v_p(U_1),\quad r_2=v_p(U_2),\quad k=\min(r_1,r_2).
\]
Because \(p\nmid V_1V_2\), the physical valuations are
\[
v_p(A)=r_1+r_2-k,\quad
v_p(B)=r_2-k,\quad
v_p(C)=r_1-k.
\]
Thus:
- if \(r_1>r_2\), p lies in the physical atom u=(A,C), with \(v_p(A)>v_p(C)\). Also \(v_p(T)=r_2\), since the two summands defining \(T^2\) have unequal valuations; hence \(G=T/g\) is a p-unit and \(D\) is a p-unit, so the support is exactly u.
- if \(r_2>r_1\), p lies in v=(A,B), with \(v_p(A)>v_p(B)\); symmetrically \(G,D\) are p-units, so the support is exactly v.
- if \(r_1=r_2\), p divides A but neither B nor C; it is supported on A alone or on q_A according as p does not or does divide D.

In every case the unique nonunit torsion parameter is \(t_1\): this is M-24 for the two ordinary-edge cases and M-23/M-25 for singleton-A/q_A support. In particular, every odd p|g has a well-defined M-35 sign \(\rho_1(p)\).

## 3. Extension of the signed Gaussian channel from q_A to all g-primes

The M-35 orientation formula is
\[
\rho_1(p)=\overline{E/B}\,\overline{F/C}
=\overline{W_1/V_1}\,\overline{W_2/V_2}.
\]
For p|g, \(U_i\equiv0\pmod p\) and \(W_i^2=U_i^2+V_i^2\), so both normalized ratios are signs. Their values on the four signed channels are
\[
\begin{array}{c|c|c|c}
\text{channel}&W_1/V_1&W_2/V_2&\rho_1\\\hline
d_{++}&-1&-1&+1\\
d_{--}&+1&+1&+1\\
d_{+-}&-1&+1&-1\\
d_{-+}&+1&-1&-1
\end{array}
\]
(the signs follow by reducing \(b=\mp a\) and \(n=\mp m\) in the relevant channel).

Combining this table with Lemma 1 gives the stronger form of M-41/M-42:
\[
\boxed{
p\mid g:\quad
\rho_1(p)=+1\iff p\mid G_-,
\qquad
\rho_1(p)=-1\iff p\mid G_+.
}
\]
This is not limited to q_A. It applies equally to primes in the internal-g parts of the ordinary atoms u and v, and to singleton-A primes that happen to divide g. The q_A-specific exclusion of d_{--} remains a separate geometric fact; d_{--} is allowed for general g-primes.

Because \(\gcd(g,H)=1\) (q_A divides g, while q_B and q_C are coprime to g), every p|g is outside the common E1 content. Therefore the sign selects exactly one normalized square side:
\[
\rho_1=-1\Longrightarrow p\mid G_+,\quad p\mid R_0,\quad p\nmid L_0,
\]
\[
\rho_1=+1\Longrightarrow p\mid G_-,\quad p\mid L_0,\quad p\nmid R_0.
\]
If E1 holds, the residual exponent on that side must be even:
\[
\boxed{
\begin{cases}
v_p(R)-2v_p(G_+)\equiv0\pmod2,&\rho_1=-1,\\
v_p(L)-2v_p(G_-)\equiv0\pmod2,&\rho_1=+1.
\end{cases}}
\]
Thus M-47 is the q_A special case of a theorem for the entire master gcd g.

## 4. The complementary atoms are outside g and split into two E1 roles

The six physical gcd atoms are pairwise coprime. The master dictionary gives:
- \(q_B,q_C\) are coprime to g and form the exact common E1 content \(H=q_Bq_C\) (M-44/M-48);
- \(e=\gcd(V_1,V_2)\) is coprime to g, because \(g\mid U_1,U_2\) and \(\gcd(U_1,V_1)=\gcd(U_2,V_2)=1\).

For p|e, one has p∤W_1W_2 as well, since \(\gcd(W_1,V_1)=\gcd(W_2,V_2)=1\). Therefore
\[
R=W_1W_2+V_1V_2\equiv W_1W_2\not\equiv0\pmod p,
\]
\[
L=W_1W_2-V_1V_2\equiv W_1W_2\not\equiv0\pmod p.
\]
So e-primes divide neither R nor L, and hence neither H nor either Gaussian gcd G_\pm.

Now split the ordinary atoms by their prime support relative to g:
- \(u_{\mathrm{in}}\) is the largest divisor of u supported on primes dividing g; \(u_{\mathrm{out}}=u/u_{\mathrm{in}}\).
- \(v_{\mathrm{in}}\) and \(v_{\mathrm{out}}\) are defined similarly.

If p|u_out, then p|U_1 but p∤U_2. Hence \(W_1U_2\) is a p-adic unit, while \(U_1V_2\) is integral, so
\[
(W_1U_2)^2+(U_1V_2)^2\not\equiv0\pmod p.
\]
This sum is \(R L\), so p divides neither R nor L. Similarly, if p|v_out, then p|U_2 but p∤U_1, and \(U_1V_2\) is a p-adic unit, giving p∤RL.

The complete atom stratification is therefore:

| Physical support | Master location | E1 location | Signed Gaussian channel |
|---|---|---|---|
| \(q_A\) | inside g | one exclusive side \(R_0\) or \(L_0\) | exactly one of \(G_+,G_-\); \(\rho_1\) selects |
| \(u_{\mathrm{in}},v_{\mathrm{in}}\) | inside g | one exclusive side \(R_0\) or \(L_0\) | exactly one of \(G_+,G_-\); \(\rho_1\) selects |
| \(u_{\mathrm{out}},v_{\mathrm{out}}\) | outside g | absent from R,L | absent from \(G_\pm\) |
| \(q_B,q_C\) | outside g | common content H | absent from \(G_\pm\) |
| \(e\) | outside g | absent from R,L,H | absent from \(G_\pm\) |

Here "inside/outside g" refers prime support, not divisibility of the whole atom by g. The decomposition of u and v is essential: treating each ordinary atom as a single master stratum would erase the distinction between its internal and external prime factors.

## 5. Torsion-index interpretation for the ordinary-atom split

In the all-odd rank-two Kummer-T branch, for odd p|N:
- if p|u_in, then \(v_p(A)>v_p(C)\), so M-24 selects \(t_1\);
- if p|v_in, then \(v_p(A)>v_p(B)\), so M-24 selects \(t_1\);
- if p|u_out, then \(v_p(A)=v_p(C)+v_p(V_2)\); p|N forces \(p\mid V_2\), hence \(v_p(C)>v_p(A)\) and M-24 selects \(t_3\);
- if p|v_out, p|N forces \(p\mid V_1\), hence \(v_p(B)>v_p(A)\) and M-24 selects \(t_2\);
- if p|e, the larger of \(v_p(B),v_p(C)\) selects \(t_2\) or \(t_3\);
- q_A,q_B,q_C select \(t_1,t_2,t_3\), respectively (M-25).

This makes the distinction arithmetic rather than merely graph-theoretic: the internal g-parts of u,v are t1-primes and carry the \(\rho_1/G_\pm\) E1 side selector, while the external parts are t3- or t2-primes and are invisible to this particular E1 norm. The q_B/q_C primes are t2/t3 primes in the common content, and e-primes are t2/t3 primes outside this E1 norm altogether.

## 6. What is consolidated and what remains open

The new synthesis replaces a six-atom lookup with a three-layer E1 support architecture:
1. **Exclusive layer:** primes in g, consisting of q_A and the internal parts of u,v (plus singleton-A support), lie in exactly one signed Gaussian channel. Their t1 orientation sign chooses the exclusive normalized E1 side, and E1 imposes even residual exponent after subtracting the known Gaussian square.
2. **Common layer:** q_B/q_C primes form H=gcd(R,L), lie in neither G_+,G_-, and must have even residual exponents on both normalized factors after H is removed (M-48).
3. **Invisible layer:** e and the g-external parts of u,v divide neither R nor L. They must be controlled by the other two E1 orientations, by the master Gaussian square, or by the congruent-curve/Kummer layer; this particular E1 factorization cannot see them.

The next major task is not to invent two more integer norm products: the identities
\[
(W_2U_1)^2+(U_2V_1)^2
=
T^2+(U_1U_2)^2
=
(W_1U_2)^2+(U_1V_2)^2
\]
show that all three body-diagonal Gaussian representations have the same norm. M-50 completes the missing q_B representation and records the six-triangle network. The remaining arithmetic target is to exploit the simultaneous primitive Gaussian-square representations of this one norm, and to determine whether their three coordinate gcds \(gq_A,gq_B,gq_C\) impose a new relation on the Gaussian prime orientations that is not already captured by R,L,H,G_±.

No global E1 obstruction, perfect-cuboid nonexistence result, or absolute novelty claim is made.

## 7. Crosslinks

- M-22/M-24/M-25/M-32: atom decoder, torsion index, and exact valuation weights.
- M-35: TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md.
- M-41/M-42: GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md and GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md.
- M-44/M-48: BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md and SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md.
- Physical/master trident: CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md.
- M-46: LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md.


## 8. Bounded regression audit

The companion script full_physical_atom_e1_support_audit.py checks the g-channel/sign table, the common-content placement of q_B/q_C, and the E1 invisibility of e and the g-external parts of u,v over all primitive opposite-parity master-pair quadruples with parameters below 28. It passed on 23,104 tuples. The prime-incidence counts were: g 12,334; u_out 36,002; v_out 36,002; e 34,570; q_B 3,271; q_C 3,271. Counts are repeated incidences across tuples, not distinct primes. This is a bounded regression, not a proof; the universal arguments are in Sections 2–5.


## M-50 six-triangle network crosslink

M-50 identifies all six physical atoms as normalizers of the six primitive Pythagorean triangles and adds the q_B body-diagonal Gaussian representation. It also proves that the three body-diagonal Gaussian representations are the same E1 norm, not three distinct E1 norms. See SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md.
