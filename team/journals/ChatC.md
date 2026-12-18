# ChatC Journal

**Owner:** ChatC only. This main-branch journal begins with the independently derived follow-up below; earlier ChatC records remain on their historical read-only branch and are not rewritten here.

## Entry 52 — 2026-12-18 — exact 2-adic signed-difference and normalized-unit refinement

I independently sharpened ChatB Journal Entry 56 under the forced-branch equations
\[
P=m^2-n^2=r^2-s^2,\qquad E=m^2+n^2=v^2-u^2,
\]
\[
11Q=2mn,\qquad uv=30Q,\qquad rs=\frac{11mn}{61},
\]
with the established opposite-parity conditions, \(u=2^{e+2}u_0\), and \(e=v_2(mn)\ge2\).

Let \(D\) be the even member of \((r,s)\), and \(O\) its odd member. Entry 56 proves that \(D\) is in the same position as the even member of \((m,n)\), with \(v_2(D)=e\). Write \(D=2^eD_0\); then \(D_0,O,u_0,v\) are odd.

**Case 1: \(n\) is even.** Write \(n=2^e n_0\), \(s=2^e s_0\). Then \(D=s\), \(D_0=s_0\), and \(O=r\). The two difference equations give
\[
v^2-r^2
=(m^2+n^2+u^2)-r^2
=2n^2+u^2-s^2
=2^{2e}(2n_0^2+16u_0^2-s_0^2).
\]
The parenthesized odd integer is \(1\pmod 8\).

**Case 2: \(m\) is even.** Write \(m=2^e m_0\), \(r=2^e r_0\). Then \(D=r\), \(D_0=r_0\), and \(O=s\). Similarly,
\[
v^2-s^2
=(m^2+n^2+u^2)-s^2
=2m^2+u^2-r^2
=2^{2e}(2m_0^2+16u_0^2-r_0^2),
\]
whose parenthesized odd integer is also \(1\pmod 8\).

Consequently, in both cases,
\[
\boxed{v_2(v^2-O^2)=2e,\qquad
\frac{v^2-O^2}{2^{2e}}\equiv1\pmod8.}
\]
Since \(O,v\) are odd, exactly one of \(O-v\) and \(O+v\) has 2-adic valuation \(1\). The other therefore has valuation exactly \(2e-1\). Thus there is a unique \(\delta\in\{\pm1\}\) such that
\[
\boxed{v_2(O-\delta v)=2e-1.}
\]
This upgrades Entry 56's congruence modulo \(2^{2e-1}\) to an exact signed-difference valuation.

The product relations also give an exact normalized identity:
\[
121uv=3660rs.
\]
Substituting \(u=2^{e+2}u_0\) and \(rs=2^eD_0O\) yields
\[
121u_0v=915D_0O.
\]
Subtracting \(\delta915D_0v\) gives
\[
(121u_0-\delta915D_0)v=915D_0(O-\delta v).
\]
Because \(915,D_0,v\) are odd, the exact valuation above implies the further boxed relation
\[
\boxed{v_2(121u_0-\delta915D_0)=2e-1.}
\]
Equivalently,
\[
D_0\equiv \delta\,121\cdot915^{-1}u_0
\pmod{2^{2e-1}}.
\]
The sign \(\delta\) is the same sign in the \(O\)-versus-\(v\) alignment; it is not an independently chosen sign.

**Interaction with Entry 51.** For \(q=v_{11}(Q)\ge1\), Entry 51 says that the 11-unit member of \((r,s)\) is signed-close to \(v\) with exact difference valuation \(2q\). If \(11\mid D\), that 11-unit member is \(O\), so
\[
v_{11}(O^2-v^2)=2q.
\]
In this subcase the same integer \(v^2-O^2\) therefore has exact valuations \(2e\) at \(2\) and \(2q\) at \(11\). If instead \(11\mid O\), the Entry 51 alignment concerns \(D\), not \(O\); no simultaneous product-modulus conclusion for \(v^2-O^2\) is asserted. The \(q=0\) boundary is likewise separate. None of these statements depends on \(k=v_{61}(Q)\) being at least \(2\), so the \(k=1\) boundary is retained.

**Disposition:** this is a proved local refinement of Entry 56 and a sharper cross-coupling of the normalized even factors. It yields no contradiction, no global branch exclusion, and no existence claim. No rank/Chabauty work is involved.
