# M-178 — global product bridge between the E1 roots and the secondary Euclid pair

**Date:** 2026-12-11  
**Type:** exact cross-theorem product identity and balanced-prime divisor allocation.  
**Status:** hand proof from M-148, M-156, M-164, M-172, and M-177. This is a necessary compatibility identity in the hypothetical perfect-cuboid/E1-square setting; it is not an E1 proof or a nonexistence result.

## 1. Question

The E1 Brahmagupta roots \(r_+,r_-\) and the secondary Euclid factors \(r'-s'\), \(r'+s'\) are different arithmetic channels:

- M-148 allocates the physical one-coordinate content to the E1 roots and gives
  \[
  r_+r_-=gq_AT,
  \qquad T=\frac{D}{q_Aq_Bq_C}.
  \]
- M-156 parametrizes the primitive secondary Pythagorean triple by coprime opposite-parity \(r'>s'>0\), with
  \[
  (r'-s')(r'+s')=\frac{U_1U_2}{gq_A}.
  \]
- M-164/M-177 show that a balanced ordinary-edge prime is absent from both E1 roots, but appears in exactly one secondary factor and three times as strongly in the area normalizer \(W\).

The question is whether these channels admit an exact global product identity, rather than only separate prime-local descriptions.

## 2. Theorem (M-178)

Assume the hypothetical primitive perfect-cuboid setting with the E1 square condition, and retain the M-148/M-156 notation. Put
\[
h=gq_A.
\]
Then
\[
\boxed{
r_+r_-(r'-s')(r'+s')=TU_1U_2.
}
\tag{1}
\]
Equivalently, the master gcd \(gq_A\) cancels exactly between the E1-root product and the secondary Euclid product:
\[
(r_+r_-)\bigl(r'^2-s'^2\bigr)=T\,U_1U_2.
\]

Now let \(\mathcal P_{\rm bal}\) be the balanced-prime set of M-171/M-176. For each \(p\in\mathcal P_{\rm bal}\), put
\[
c_p=v_p(v)\quad\text{or cyclically }v_p(u),v_p(e),
\]
and let \(\eta_p\in\{+1,-1\}\) be the M-154/M-156 sign. Define
\[
\mathfrak b_+
=\prod_{\substack{p\in\mathcal P_{\rm bal}\\\eta_p=+1}}p^{c_p},
\qquad
\mathfrak b_-
=\prod_{\substack{p\in\mathcal P_{\rm bal}\\\eta_p=-1}}p^{c_p},
\qquad
\mathfrak b=\mathfrak b_+\mathfrak b_-.
\tag{2}
\]
Then
\[
\boxed{
\mathfrak b_+\mid r'-s',\qquad
\mathfrak b_-\mid r'+s',\qquad
\mathfrak b\mid \frac{U_1U_2}{gq_A}.
}
\tag{3}
\]
The two selectors are coprime:
\[
\gcd(\mathfrak b_+,\mathfrak b_-)=1.
\tag{4}
\]
Moreover,
\[
\boxed{
\gcd(\mathfrak b,r_+r_-)=1,\qquad
\gcd(\mathfrak b,T)=1.
}
\tag{5}
\]

Finally, let \(W\) be the M-142 area normalizer
\[
W=\frac{A^3B^3C^3D}{32P^3},\qquad P=uveq_Aq_Bq_C.
\]
M-177 gives \(v_p(W)=3c_p\) for every balanced prime. Consequently
\[
\boxed{\mathfrak b^3\mid W.}
\tag{6}
\]

Thus the balanced-prime contribution is routed as follows: its full \(p^{c_p}\) lies in one signed secondary Euclid factor; it is absent from the E1 root product; and its cube \(p^{3c_p}\) lies in the area normalizer.

## 3. Proof

M-148 gives
\[
r_+r_-=gq_AT.
\tag{7}
\]
M-156 gives the primitive secondary Euclid parametrization
\[
s-t=h(r'-s')^2,\qquad
s+t=h(r'+s')^2,\qquad h=gq_A,
\]
and
\[
(r'-s')(r'+s')=\frac{U_1U_2}{h}.
\tag{8}
\]
Multiplying (7) and (8) cancels \(gq_A=h\), proving (1).

Fix \(p\in\mathcal P_{\rm bal}\). In the M-164 master-tuple dictionary,
\[
c_p=v_p(U_2)>0,
\]
and M-156 proves \(p\nmid h\) and that exactly one of \(r'-s'\), \(r'+s'\) has valuation \(c_p\). The M-156 sign convention assigns it to \(r'-s'\) when \(\eta_p=+1\), and to \(r'+s'\) when \(\eta_p=-1\). Taking the product over the finite balanced-prime set proves (3). Since \(r',s'\) are coprime and of opposite parity,
\[
\gcd(r'-s',r'+s')\mid2.
\]
All balanced primes are odd, so the two selectors are coprime, proving (4).

M-164/M-148 show that a balanced prime divides neither E1 root, proving the first identity in (5). It also does not divide \(D\), and \(Q\mid D\), so it does not divide \(T=D/Q\); this proves the second identity.

For each balanced prime, M-177 proves \(v_p(W)=3c_p\). Multiplying these exact prime-power divisibilities gives \(\mathfrak b^3\mid W\), proving (6). \(\square\)

## 4. The normalized residual identity

Define the positive integers
\[
W_{\rm res}=\frac{W}{\mathfrak b^3},\qquad
U_{\rm res}=\frac{U_1U_2}{gq_A\mathfrak b}.
\]
Their integrality follows from (3) and (6). Equation (1) becomes
\[
\boxed{
r_+r_-\,\mathfrak b\,U_{\rm res}=T\,U_1U_2.
}
\tag{9}
\]
The balanced part has therefore been removed from both the secondary product and the area normalizer, but not from the master-side integer \(U_1U_2\): it remains exactly once there, while appearing cubically in \(W\).

This is the precise global comparison currently justified by the theorem chain. It does **not** identify \(W_{\rm res}\) with a square, a factor of \(r_+r_-\), or a function of \(U_{\rm res}\). In particular, the exponent-three occurrence in \(W\) and exponent-one occurrence in the secondary Euclid product are not by themselves contradictory.

## 5. Primewise table: the three diagonal atoms versus the balanced ordinary atom

The global identity (1) can be resolved on each physical diagonal atom. For \(p\mid q_X\), put
\[
x=v_p(q_X),\qquad d=v_p(D),\qquad t=v_p(T)=d-x,\qquad a=v_p(X).
\]
For \(X=A\), also put \(\gamma=v_p(g)\). The valuation of the M-142 area normalizer follows directly from
\[
W=\frac{A^3B^3C^3D}{32( uveq_Aq_Bq_C)^3}:
\qquad
v_p(W)=3a+d-3x.
\tag{10}
\]
For \(X=B,C\), M-141 gives \(p\nmid gq_A\). For \(X=A\), M-147 gives \(q_A\mid g\), so \(\gamma\ge x\).

| Prime stratum | E1-root product valuation \(\lambda_p=v_p(r_+r_-)\) | E1 root receiving \(p\) | Secondary product valuation \(\sigma_p=v_p((r'-s')(r'+s'))\) | \(v_p(W)\) |
|---|---:|---|---:|---:|
| \(p\mid q_A\) | \(\gamma+x+t\) | \(r_-\) if \(p\mid d_{++}\); \(r_+\) if \(p\mid d_{+-}d_{-+}\) | \(v_p(U_1U_2)-\gamma-x\) | \(3v_p(A)+d-3x\) |
| \(p\mid q_B\) | \(t\) | If \(t>0\), the unique root labelled by \(d_{B,+}\) or \(d_{B,-}\); if \(t=0\), neither root. M-54 gives the local selector in its scope | \(v_p(U_1U_2)\) | \(3v_p(B)+d-3x\) |
| \(p\mid q_C\) | \(t\) | If \(t>0\), the unique root labelled by \(d_{C,+}\) or \(d_{C,-}\); if \(t=0\), neither root. M-54 gives the local selector in its scope | \(v_p(U_1U_2)\) | \(3v_p(C)+d-3x\) |
| balanced ordinary atom, valuation \(c_p\) | \(0\) | Neither E1 root | \(c_p\), all in the factor selected by \(\eta_p\) | \(3c_p\) |

For the first three rows, the entries follow from M-148, M-141, M-147, and the global product identity (1). In every row,
\[
\boxed{\lambda_p+\sigma_p=t+v_p(U_1U_2).}
\tag{11}
\]
For the balanced row, M-164/M-156 give \(p\nmid gq_AT\), \(v_p(U_1U_2)=c_p\), and the exact sign-selected secondary valuation \(c_p\); M-177 gives \(v_p(W)=3c_p\).

This table is the requested separation of the three diagonal physical atoms from the balanced ordinary-edge state. It also isolates the remaining issue: for \(q_A,q_B,q_C\), the repository determines the E1 root side and the *total* secondary Euclid valuation, but does not yet relate the E1 root selector to the secondary sign selecting \(r'-s'\) versus \(r'+s'\). For balanced ordinary primes the secondary sign is known, but both E1 roots are blind. No contradiction follows from the table alone.

## 6. Relation to the master quartic and E1 roots

The secondary triple also satisfies
\[
s^2-t^2=(U_1U_2)^2.
\]
Using (8), this is the same identity as
\[
(s-t)(s+t)=h^2(r'-s')^2(r'+s')^2.
\]
The E1 roots enter through their product \(r_+r_-=hT\), so the exact cancellation in (1) is the only global relation between the two root systems presently forced by M-148 and M-156.

At a balanced prime, the valuation table is now completely synchronized:
\[
\begin{array}{c|c}
\text{quantity}&v_p(\text{quantity})\\ \hline
r_+r_-&0\\
r'-s'\text{ or }r'+s'\text{ (selected)}&c_p\\
(r'-s')(r'+s')&c_p\\
T&0\\
U_1U_2&c_p\\
W&3c_p
\end{array}
\]
This table confirms that the balanced prime is not an E1-root obstruction by itself. It is a prime dividing the master-side quartic difference and the secondary Euclid pair, while the area normalizer records its triple valuation.

## 7. What remains open

The next useful target is not another local sign lemma. It is to find an independent global relation involving \(W\) and the normalized secondary product \(U_{\rm res}\), or to show that the simultaneous E1 square equations force a restriction on the signed selector pair \((\mathfrak b_+,\mathfrak b_-)\) beyond (3)–(6).

At present, no theorem proves any of the following:
- that \(\mathfrak b>1\) for a genuine perfect cuboid;
- that \(\mathfrak b\) must be a square;
- that \(W_{\rm res}\) or \(U_{\rm res}\) has a prescribed squareclass;
- that the sign-selected secondary factors are incompatible with the E1 roots;
- that E1 or perfect-cuboid nonexistence follows.

This is an exact global compatibility identity and a sharpened prime-allocation theorem, not a contradiction.
