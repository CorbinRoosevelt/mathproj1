# M-148 — complete one-coordinate support allocation to the two E1 square roots

**Date:** 2026-12-11  
**Status:** hand-proved cross-program theorem for every hypothetical primitive perfect cuboid in the product-only/master-tuple normalization, conditional on the E1 square condition. Candidate-new relative to the inspected sources; no E1 proof or cuboid nonexistence conclusion.

## 1. Setup

Let \(A\) be the odd edge, \(B,C\) the even edges, \(E,F,G\) the face diagonals, and \(D\) the space diagonal. Put
\[
x=E-B,\qquad y=F-C,\qquad z=D-G,
\]
so
\[
x(E+B)=y(F+C)=z(D+G)=A^2.
\]
Use the master tuple
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\quad g=\gcd(U_1,U_2),\quad u=U_1/g,\quad v=U_2/g.
\]
The product-only/master-tuple crosswalk gives
\[
A=guv,\qquad x=v(a-b)^2,\qquad y=u(m-n)^2.
\]

Let \(h_1\) be the full prime-power part of the product-only gcd \(h=\gcd(xyz,\kappa)\) supported on primes dividing exactly one of \(x,y,z\). Its coordinate factors are
\[
h_1=h_{1,x}h_{1,y}h_{1,z},\qquad
h_{1,x}=\gcd(h_1,v),\quad
h_{1,y}=\gcd(h_1,u),\quad
h_{1,z}=\gcd(h_1,z),
\]
and are pairwise coprime.

Resolve the master gcd into its four pairwise-coprime signed channels:
\[
d_{++}=\gcd(a+b,m+n),\quad d_{--}=\gcd(a-b,m-n),
\]
\[
d_{+-}=\gcd(a+b,m-n),\quad d_{-+}=\gcd(a-b,m+n),
\]
so \(g=d_{++}d_{--}d_{+-}d_{-+}\). Put
\[
G_-=\gcd(am-bn,an-bm)=d_{++}d_{--},
\]
\[
G_+=\gcd(am+bn,an+bm)=d_{+-}d_{-+}.
\]

For the E1 square case, put
\[
R=W_1W_2+V_1V_2,\quad L=W_1W_2-V_1V_2,\quad H=q_Bq_C,
\]
and write
\[
R/H=r_+^2,\qquad L/H=r_-^2,\qquad \gcd(r_+,r_-)=1.
\]
Finally let \(T=D/(q_Aq_Bq_C)\). The standard identities give
\[
r_+r_-=\frac{gD}{H}=gq_AT.
\tag{1}
\]
Also \(G_+^2\mid R\), \(G_-^2\mid L\), and \(\gcd(g,H)=1\); hence
\[
G_+\mid r_+,\qquad G_-\mid r_-.
\tag{2}
\]

## 2. Theorem

Define the three signed pieces of the one-coordinate content by
\[
h_{1,++}=\gcd(h_1,d_{++}),\quad
h_{1,+-}=\gcd(h_1,d_{+-}),\quad
h_{1,-+}=\gcd(h_1,d_{-+}).
\]
Then, for every hypothetical primitive perfect cuboid satisfying the E1 square condition,
\[
\boxed{\gcd(h_1,r_-)=h_{1,++}=\gcd(h_1,d_{++}),}
\tag{3}
\]
\[
\boxed{\gcd(h_1,r_+)=h_{1,+-}h_{1,-+}
=\gcd(h_1,d_{+-}d_{-+}).}
\tag{4}
\]
In particular,
\[
\boxed{\gcd(h_1,r_+r_-)=\gcd(h_1,g)
=h_{1,++}h_{1,+-}h_{1,-+}.}
\tag{5}
\]
No prime of \(h_1\) lies in \(d_{--}\). Thus the complete \(g\)-supported part of the product-only one-coordinate content is allocated, prime power by prime power, between the two coprime E1 roots according to the signed Gaussian channel: \(d_{++}\) goes to the \(L\)-root \(r_-\), while \(d_{+-}\) and \(d_{-+}\) go to the \(R\)-root \(r_+\). The part of \(h_1\) outside \(g\) is coprime to both roots.

The coordinate-resolved form is
\[
\begin{aligned}
\gcd(h_{1,x},r_-)&=\gcd(h_{1,x},d_{++}),&
\gcd(h_{1,x},r_+)&=\gcd(h_{1,x},d_{-+}),\\
\gcd(h_{1,y},r_-)&=\gcd(h_{1,y},d_{++}),&
\gcd(h_{1,y},r_+)&=\gcd(h_{1,y},d_{+-}),\\
\gcd(h_{1,z},r_-)&=h_{1,z},&
\gcd(h_{1,z},r_+)&=1.
\end{aligned}
\tag{6}
\]
Here \(h_{1,z}\mid d_{++}\), as in the corrected product-only support theorem. M-147 sharpens this last coordinate identity to \(h_{1,z}=\gcd(q_A,d_{++})\).

## 3. Proof

Fix an odd prime \(p\mid h_1\). By definition, \(p\) divides exactly one of \(x,y,z\), and \(p\mid A\) because each of \(x,y,z\) divides \(A^2\).

First suppose \(p\nmid g\). Since \(q_A\mid g\), we have \(p\nmid q_A\). If \(p\mid D\), then \(p\mid A,D\) and \(D^2=A^2+G^2\) imply \(p\mid G\), hence \(p\mid q_A=\gcd(A,G)\), a contradiction. Thus \(p\nmid D\), and in particular \(p\nmid T\). Equation (1) now gives \(p\nmid r_+r_-\). Therefore no prime of \(h_1\) outside \(g\) contributes to either gcd in (3)–(5).

Now suppose \(p\mid g\). It lies in exactly one of the four signed channels. The channel \(d_{--}\) is impossible: \(p\mid a-b,m-n\) would imply \(p\mid x=v(a-b)^2\) and \(p\mid y=u(m-n)^2\), contrary to the one-coordinate support of \(h_1\).

If \(p\mid d_{++}\), then (2) gives \(p^{v_p(d_{++})}\mid r_-\), and coprimality of \(r_+,r_-\) gives \(p\nmid r_+\). Write \(e=v_p(d_{++})=v_p(g)\). If \(p\mid z\), the product-only support crosswalk gives \(v_p(h_1)=v_p(h_{1,z})\le e\), so the full \(p\)-part of \(h_1\) lies in \(r_-\). If instead \(p\nmid z\), then \(p\nmid q_A\); as \(p\mid A\), the same Pythagorean implication as above gives \(p\nmid D\), hence \(p\nmid T\). Equation (1) then has \(v_p(r_+r_-)=v_p(g)=e\). Since \(p\mid r_-\) and \(p\nmid r_+\), this forces \(v_p(r_-)=e\). In either subcase,
\[
v_p(\gcd(h_1,r_-))=\min\{v_p(h_1),e\}
=v_p(\gcd(h_1,d_{++})).
\]

If \(p\mid d_{+-}\), then \(p\mid m-n\), so \(p\mid y\). Since \(p\mid h_1\), it must be \(y\)-only, and in particular \(p\nmid z\). Thus \(p\nmid q_A,D,T\). Equations (1)–(2) give \(v_p(r_+r_-)=v_p(g)=v_p(d_{+-})\), \(p^{v_p(d_{+-})}\mid r_+\), and \(p\nmid r_-\). Hence
\[
v_p(\gcd(h_1,r_+))=\min\{v_p(h_1),v_p(d_{+-})\},
\]
with no contribution to the \(r_-\)-gcd. The \(d_{-+}\) case is symmetric: it forces \(x\)-only support and allocates the full channel exponent to \(r_+\).

This proves (3)–(5). The coordinate refinement (6) follows from the same support implications: an \(x\)-only prime in \(g\) can lie only in \(d_{++}\) or \(d_{-+}\); a \(y\)-only prime only in \(d_{++}\) or \(d_{+-}\); and a \(z\)-only prime only in \(d_{++}\). ∎

## 4. Why this is a distinct synthesis

The product-only support theorem separates \(h_1\) into the three coordinate contents \(h_{1,x},h_{1,y},h_{1,z}\) and places them in the master variables \(u,v,g\). The signed Gaussian theorem separately identifies \(G_-=d_{++}d_{--}\), \(G_+=d_{+-}d_{-+}\), and their square divisibility into \(L,R\). M-147 identifies the special \(z\)-only piece with the \(q_A\)-part on \(d_{++}\), but does not state the allocation of the entire one-coordinate content.

M-148 adds the exact root gcds for all three one-coordinate pieces. In particular, it distinguishes the \(x\)-only and \(y\)-only content that is carried by the two different \(G_+\) subchannels from the \(z\)-only content carried by \(G_-\), while proving that any one-coordinate content outside \(g\) is invisible to both E1 roots. This is an exact prime-power statement, not just a support inclusion.

## 5. Literature and novelty assessment

The primary source inspected was Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573. Its Remark 4.20 and Proposition 4.21 establish the squared divisibility and disjointness of the two Gaussian gcd channels; its §4.5 gives the E1 square normalization. These are prior art for the Gaussian channels and the two square sides, not for the product-only \(h_1\)-allocation in (3)–(6). See the primary text, especially [§4.5–4.6](https://arxiv.org/html/2605.00573).

The product-only normal form and its local one-/two-coordinate valuation analysis were inspected in Kantharr's PerfectCuboidResearch Lean source, especially lean/PerfectCuboid/Valuation.lean and the associated converse development. That source provides the local support mechanism but does not state the E1-root gcd formulas (3)–(6). The repository's M-41/M-44/M-147 notes provide the signed-channel crosswalk and the z-only refinement.

Targeted searches for the exact root gcds gcd(h_1,r_±), the coordinate-resolved formulas (6), and the signed-channel allocation of the product-only one-coordinate content did not locate an equivalent published statement. Accordingly, M-148 is **candidate-new relative to the inspected corpus**, not an absolute priority claim. No exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

## 6. Scope and proof status

This is a necessary condition for a hypothetical primitive perfect cuboid in the stated product-only/master-tuple normalization. The theorem is conditional on the E1 square case, which is the perfect-space-diagonal condition in the master-tuple setting. It does not prove E1, eliminate a support stratum, force \(h_1\) to be trivial or square, or prove perfect-cuboid nonexistence.

Evidence: complete hand proof by primewise support and valuation allocation. No computational audit, independent CAS verification, or Lean formalization is claimed.
