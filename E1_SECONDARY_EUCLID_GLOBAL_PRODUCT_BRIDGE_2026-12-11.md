# M-178 — global product bridge between the E1 roots and the secondary Euclid pair

**Date:** 2026-12-11  
**Type:** exact cross-theorem product identity and primewise allocation table.  
**Status:** hand proof from M-40, M-41, M-44, M-85, M-86, M-87, M-117, M-141, M-142, M-148, M-154, M-156, M-164, M-171, M-172, and M-177. This is a necessary compatibility identity in the hypothetical perfect-cuboid/E1-square setting; it is not an E1 proof or a nonexistence result.

## 1. Question

The E1 Brahmagupta roots \(r_+,r_-\) and the secondary Euclid factors \(r'-s'\), \(r'+s'\) are different arithmetic channels. M-148 gives the E1-root product, while M-39/M-40 identify the secondary Pythagorean triple with the primitive body triangle \((G,A,D)\). The balanced ordinary-edge results add a third channel: some balanced primes are absent from both E1 roots but occur in a secondary factor and in the area normalizer.

The task is to combine these channels without treating all three balanced ordinary atoms as if they divided the same secondary product.

## 2. Theorem (M-178): exact global product identity

Assume the hypothetical primitive perfect-cuboid setting with the E1 square condition. Put
\[
h=gq_A,\qquad T=\frac{D}{q_Aq_Bq_C}.
\]
M-148 gives
\[
r_+r_-=gq_AT,
\tag{1}
\]
and M-39/M-40 give
\[
(r'-s')(r'+s')=\frac{U_1U_2}{gq_A}=\frac{A}{q_A}.
\tag{2}
\]
Consequently
\[
\boxed{
r_+r_-(r'-s')(r'+s')=TU_1U_2.
}
\tag{3}
\]
This is an exact identity of positive integers: the master gcd \(gq_A\) cancels between the E1-root product and the secondary Euclid product.

## 3. Balanced-prime selectors: only the two A-incident atoms enter the secondary pair

Let
\[
\mathcal P_{\rm bal}
=
\{p:\ p\mid v,\ p\mid x_E\}
\cup
\{p:\ p\mid u,\ p\mid x_F\}
\cup
\{p:\ p\mid e,\ p\mid x_G\}
\]
be the full balanced set from M-171. Split it into
\[
\mathcal P_{\rm sec}
=
\{p:\ p\mid v,\ p\mid x_E\}
\cup
\{p:\ p\mid u,\ p\mid x_F\},
\qquad
\mathcal P_{\rm blind}
=
\{p:\ p\mid e,\ p\mid x_G\}.
\]
For each balanced prime let \(c_p\) be its valuation in the corresponding ordinary atom. For \(p\in\mathcal P_{\rm sec}\), M-156 (and its symmetric \(u,x_F\) case in §2A of that note) gives a sign \(\eta_p\in\{+1,-1\}\) and exact valuation \(c_p\) in one of the two secondary factors. Define
\[
\mathfrak b_+
=
\prod_{\substack{p\in\mathcal P_{\rm sec}\\\eta_p=+1}}p^{c_p},
\qquad
\mathfrak b_-
=
\prod_{\substack{p\in\mathcal P_{\rm sec}\\\eta_p=-1}}p^{c_p},
\qquad
\mathfrak b_{\rm sec}=\mathfrak b_+\mathfrak b_-.
\tag{4}
\]
Also define the full balanced area-content factor
\[
\mathfrak b_{\rm area}
=
\prod_{p\in\mathcal P_{\rm bal}}p^{c_p}.
\tag{5}
\]

Then
\[
\boxed{
\mathfrak b_+\mid r'-s',\qquad
\mathfrak b_-\mid r'+s',\qquad
\mathfrak b_{\rm sec}\mid\frac{A}{q_A}
=\frac{U_1U_2}{gq_A}.
}
\tag{6}
\]
The two selectors are coprime:
\[
\gcd(\mathfrak b_+,\mathfrak b_-)=1.
\tag{7}
\]
Every balanced prime is absent from both E1 roots and from \(T\), so
\[
\boxed{
\gcd(\mathfrak b_{\rm area},r_+r_-)=
\gcd(\mathfrak b_{\rm area},T)=1.
}
\tag{8}
\]
Finally, the exact M-142 normalizer formula and the equal-endpoint balanced support give
\[
\boxed{\mathfrak b_{\rm area}^{\,3}\mid W.}
\tag{9}
\]
In particular, \(\mathfrak b_{\rm sec}^{\,3}\mid W\). The primes in \(\mathcal P_{\rm blind}\) also occur to exponent \(3c_p\) in \(W\), but they do **not** divide \(r'-s'\) or \(r'+s'\), since they do not divide \(A\).

## 4. Proof

Equation (3) follows by multiplying (1) and (2).

Fix \(p\in\mathcal P_{\rm sec}\). The M-164/M-156 master-tuple dictionary identifies \(p\mid v,x_E\) with the stratum \(p\mid U_2W_1\), \(p\nmid U_1V_1V_2\). Swapping the two primitive Euclid pairs gives the symmetric \(u,x_F\) stratum \(p\mid U_1W_2\), \(p\nmid U_2V_1V_2\). In either case \(p\nmid gq_A\), \(v_p(A)=c_p\), and M-156 gives
\[
v_p(r'-s')+v_p(r'+s')=c_p,
\]
with the full exponent \(c_p\) in the factor selected by \(\eta_p\). Since \(r',s'\) are coprime and of opposite parity,
\[
\gcd(r'-s',r'+s')\mid2.
\]
All these primes are odd, so the two selector products are coprime. Taking products proves (6)–(7).

Now fix \(p\in\mathcal P_{\rm blind}\). It divides \(e,x_G\), hence \(B,C\), but not \(A,D\) or any diagonal atom. Thus \(p\nmid A/q_A\), and (2) shows \(p\nmid(r'-s')(r'+s')\). It is nevertheless absent from \(r_+r_-\) and \(T\), because \(p\nmid D\) and the balanced ordinary atoms are disjoint from the q-atoms and the master gcd. This proves (8) and the stated distinction between \(\mathcal P_{\rm sec}\) and \(\mathcal P_{\rm blind}\).

For every \(p\in\mathcal P_{\rm bal}\), the M-142 formula
\[
W=\frac{A^3B^3C^3D}{32( uveq_Aq_Bq_C)^3}
\]
gives \(v_p(W)=3c_p\): exactly two physical edges and their ordinary gcd atom have valuation \(c_p\), while \(D\) and all q-atoms are p-units. Multiplying over the balanced set proves (9).

## 6. Primewise table: the three diagonal atoms versus the balanced ordinary atoms

For \(p\mid q_X\), \(X\in\{A,B,C\}\), put
\[
x=v_p(q_X),\quad d=v_p(D),\quad t=v_p(T)=d-x,\quad a=v_p(X).
\]
For \(X=A\), also put \(\gamma=v_p(g)\). The M-142 normalizer valuation is
\[
v_p(W)=3a+d-3x.
\tag{10}
\]

| Prime stratum | \(\lambda_p=v_p(r_+r_-)\) | E1 root allocation | \(\sigma_p=v_p((r'-s')(r'+s'))\) | \(v_p(W)\) |
|---|---:|---|---:|---:|
| \(p\mid q_A\) | \(\gamma+x+t\) | \(r_-\) if \(p\mid d_{++}\); \(r_+\) if \(p\mid d_{+-}d_{-+}\) | \(a-x=\max(a-d,0)\) | \(3a+d-3x\) |
| \(p\mid q_B\) | \(t\) | If \(t>0\), \(r_+\) if \(p\mid d_{B,+}\), \(r_-\) if \(p\mid d_{B,-}\); if \(t=0\), neither root | \(0\), since \(p\nmid A/q_A\) | \(3v_p(B)+d-3x\) |
| \(p\mid q_C\) | \(t\) | If \(t>0\), \(r_+\) if \(p\mid d_{C,+}\), \(r_-\) if \(p\mid d_{C,-}\); if \(t=0\), neither root | \(0\), since \(p\nmid A/q_A\) | \(3v_p(C)+d-3x\) |
| balanced \(v,x_E\) or \(u,x_F\) | \(0\) | Neither E1 root | \(c_p\), all in the factor selected by \(\eta_p\) | \(3c_p\) |
| balanced \(e,x_G\) | \(0\) | Neither E1 root | \(0\), since \(p\nmid A\) | \(3c_p\) |

For the q-atoms, the first two columns follow from M-148, M-141, and M-41/M-44's signed Gaussian gcd allocation. Equation (2) identifies the secondary product with \(A/q_A\), giving \(\sigma_p=a-x\) on q_A and zero on q_B/q_C. For balanced primes, M-156 and its symmetric case determine the secondary sign exactly on the two A-incident atoms; the e-atom is invisible to this secondary pair. The area-normalizer column follows from (10).

At every listed prime,
\[
\boxed{\lambda_p+\sigma_p=t+v_p(U_1U_2).}
\tag{11}
\]
This is the primewise form of the global product identity (3).

## 7. The q_A two-sign refinement from M-87

For \(p\mid q_A\), let \(\rho_1(p)\) be the M-38/M-41 signed Gaussian character. M-41/M-44 give the E1-root side (also recorded in the q_A part of M-147's product-only refinement):
\[
\rho_1=+1\quad(d_{++})\Longrightarrow r_-,
\qquad
\rho_1=-1\quad(d_{+-}\text{ or }d_{-+})\Longrightarrow r_+.
\]
Thus the q_A prime has an E1-root selector \(\rho_1\).

In the M-87 all-odd rank-two Kummer-\(T\) branch, there is a second local sign
\[
\tau_p=\overline{\frac{ED}{EG+AC}}
      =\overline{\frac{FD}{FG+AB}},
\]
with quotients normalized after cancelling their common p-adic valuation. If \(a=v_p(A)>d=v_p(D)\), then \(p\mid A/q_A\), while \(G/q_A,D/q_A\) are p-units. By uniqueness of the primitive Euclid parametrization in M-39/M-40, these are the same parameters \(R=r'\), \(S=s'\). M-40 writes
\[
\frac{A}{q_A}=R^2-S^2,\qquad
\frac{G}{q_A}=2RS,\qquad
\frac{D}{q_A}=R^2+S^2.
\]
Since \(p\nmid B,C,E,F\), \(v_p(EG)=d<a=v_p(AC)\), so the first M-87 quotient reduces to
\[
\tau_p=\overline{D/G}
=\overline{\frac{R^2+S^2}{2RS}}.
\]
Now \(p\mid R^2-S^2\), so \(R\equiv S\) or \(R\equiv-S\pmod p\). Therefore
\[
\boxed{
\tau_p=+1\iff p\mid R-S,\qquad
\tau_p=-1\iff p\mid R+S.
}
\tag{12}
\]
The exponent in the selected factor is \(a-d\). If \(d>a\), then \(p\nmid A/q_A\), so neither secondary factor contains \(p\); in M-117 language the \(A\)-body Gaussian orientation is active precisely in this D-leading case.

M-87 also connects this same twist to the other two matching-triangle Euclid pairs. Write
\[
\epsilon_{EB}=\overline{E/B},\qquad
\epsilon_{FC}=\overline{F/C},\qquad
\rho_1=\epsilon_{EB}\epsilon_{FC}.
\]
Then
\[
\bar t_2=\tau_p\epsilon_{EB},\qquad
\bar t_3=\tau_p\epsilon_{FC}.
\]
By M-86, these signs place \(p\) in the exact matching-triangle factors:
\[
\bar t_2=-1\iff p\mid m_2,\qquad
\bar t_2=+1\iff p\mid n_2,
\]
\[
\bar t_3=-1\iff p\mid m_3+n_3,\qquad
\bar t_3=+1\iff p\mid m_3-n_3.
\]
M-85 supplies the corresponding parity check for the three matching-triangle factors \(C_i=m_i(m_i+n_i)\):
\[
v_p(C_1)\equiv v_p(C_2C_3)
\equiv \frac{1-\rho_1}{2}\pmod2.
\]
Hence \(C_1C_2C_3\) has even p-valuation for either value of \(\rho_1\), as required by \(C_1C_2C_3=W^2\). The common twist \(\tau_p\) refines the placement inside \(C_2,C_3\), but this parity identity does not determine \(\tau_p\).

Thus the same local data have three distinct outputs:
\[
\boxed{
\begin{array}{c|c}
\text{network}&\text{selector}\\ \hline
\text{E1 root }r_\pm&\rho_1=\epsilon_{EB}\epsilon_{FC}\\
\text{body secondary factor }r'-s'\text{ if }\tau_p=+1;\ r'+s'\text{ if }\tau_p=-1&\tau_p\\
\text{matching factors in triangles 2,3}&
(\tau_p\epsilon_{EB},\tau_p\epsilon_{FC})
\end{array}}
\]
The q_A E1 root is therefore not selected by the same bit as the secondary body factor: the former sees the product of the two Gaussian orientations, while the latter sees the common twist. M-85/M-87 show that both pieces of information are needed to locate the p-adic contribution across the three matching triangles.

The two signs have different meanings:
- \(\rho_1\) selects which E1 square root contains \(p\);
- \(\tau_p\) selects which secondary Euclid factor contains \(p\), when \(A\) is valuation-leading.

M-87 gives \(\tau_p\) from the two Gaussian orientations and a common twist, but does not force \(\tau_p\) from \(\rho_1\). Hence this refines the local allocation without yet coupling the E1-root side to the secondary-factor side.

## 8. Relation to the master quartic and remaining gap

The secondary triple also satisfies
\[
S_0^2-T_0^2=(U_1U_2)^2,
\]
where \((S_0,T_0,U_1U_2)\) is the primitive normalization of M-39's difference-of-squares triple. Its Euclid factors are precisely the q_A body-triangle factors in M-40. Equation (3) is therefore the exact product-level coupling of this secondary representation with the E1 roots.

The current global information fixes:
- the E1 root receiving each q_A prime through \(d_{++},d_{+-},d_{-+}\);
- the q_B/q_C root overlap through \(d_{X,+},d_{X,-}\) and M-54;
- the secondary sign on the balanced \(v,x_E\) and \(u,x_F\) atoms through M-156;
- the secondary sign on q_A in the M-87 branch through \(\tau_p\);
- the fact that balanced \(e,x_G\) primes are absent from both the E1 roots and the q_A secondary pair, despite \(v_p(W)=3c_p\).

There is also a definite support-level limitation, not merely a missing sign lemma: for \(p\in\mathcal P_{\rm blind}\) (the balanced \(e,x_G\) atom), \(p\) divides neither E1 root nor either factor \(r'\pm s'\), but it can still divide the squarefree correction \(\operatorname{sf}(\mathcal B)\) whenever \(\alpha_p\) is odd and \(\alpha_p\le2c_p\). Therefore the M-156 secondary pair cannot by itself encode the full balanced correction \(\mathcal B\), even before asking for a global sign synchronization. Any global squareclass argument must also use a channel that sees the \(e,x_G\) primes.

What is not known is a global relation forcing the two q_A signs \(\rho_1,\tau_p\) to obey a restrictive cross-prime law, or a global compatibility law between the q_B/q_C E1 root selectors and their M-85/M-86 matching-triangle factor allocations. M-85/M-86 give local factor placement, but do not solve the shared-side/global lifting problem. The common twist \(\tau_p\) remains an independent local bit in M-87.

No theorem currently proves that the balanced correction is nontrivial or nonsquare globally, that \(W/\mathfrak b_{\rm area}^3\) has a prescribed squareclass, or that the simultaneous E1 conditions are impossible. M-178 is an exact global product bridge and allocation table, not a contradiction.

## 9. Dependencies

- M-40: the secondary Euclid pair is the primitive \((G,A,D)\) triangle.
- M-117: body Gaussian activation on q_A diagonal support.
- M-141/M-41/M-44/M-148: q_A signed root allocation, q_B/q_C root allocation, and the E1-root product identity.
- M-154/M-156: balanced local signs and secondary factor allocation.
- M-164/M-171/M-172/M-177: balanced-prime support, area correction, and normalizer valuation.
- M-85/M-86: cross-triangle Euclid-factor compensation and exact matching-triangle factor placement.
- M-87: q_A common twist and its exact residue formula.
