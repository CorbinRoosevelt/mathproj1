# Exact translation of Wongpradit–Sangwisut Lemma 10 into the E1 Gaussian composition

**Date:** 2026-12-10  
**Claim:** M-53  
**Status:** hand proof in the standard primitive opposite-parity master-tuple domain. This gives an exact prime-power translation of the published conjugate-composition selector to the two Gaussian representations of the E1 norm. It does not select the residual \(R\)-versus-\(L\) cancellation side.

## 1. Setup and the target

Use the master Euclid coordinates
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2.
\]
Put
\[
P_+=am+bn,\quad Q_+=an+bm,\qquad
P_-=am-bn,\quad Q_-=an-bm,
\]
and
\[
R=P_+^2+Q_+^2,\qquad L=P_-^2+Q_-^2.
\]
The exact E1 identities are
\[
RL=f_1=(W_1U_2)^2+(U_1V_2)^2.
\]
The physical common-content theorem gives
\[
H=\gcd(R,L)=q_Bq_C,\qquad
q_B=\gcd(W_2,V_1),\quad q_C=\gcd(W_1,V_2).
\]

For an odd rational prime \(p\mid H\), let \(h=v_p(H)\). Then
\[
p^h\mid R,\qquad p^h\mid L.
\]
The goal is to identify exactly what Lemma 10 says at this prime.

## 2. Prime-power form of Lemma 10

The published Lemma 10 of Wongpradit–Sangwisut is stated modulo the square of an odd Gaussian prime. The same proof gives the following prime-power version.

**Lemma (prime-power conjugate-composition selector).** Let \(\pi\) be an odd Gaussian prime, \(h\ge1\), and \(x,y,z,w\in\mathbb Z[i]\) be units modulo \(\pi\). If
\[
\pi^h\mid x^2+y^2,\qquad \pi^h\mid z^2+w^2,
\]
then exactly one of the following alternatives holds:
\[
\pi^h\mid xz+yw,\qquad \pi^h\mid yz-xw;
\tag{I}
\]
or
\[
\pi^h\mid xz-yw,\qquad \pi^h\mid yz+xw.
\tag{II}
\]

**Proof.** Set \(S=xz+yw\), \(T=xz-yw\). Then
\[
ST=z^2(x^2+y^2)-y^2(z^2+w^2),
\]
so \(\pi^h\mid ST\). But \(S-T=2yw\) is a \(\pi\)-unit, since \(\pi\) is odd and \(y,w\) are units. Thus at most one of \(S,T\) is divisible by \(\pi\); the product divisibility forces exactly one to be divisible by \(\pi^h\). If \(\pi^h\mid S\), use
\[
S^2+(yz-xw)^2=(x^2+y^2)(z^2+w^2)
\]
to conclude \(\pi^{2h}\mid(yz-xw)^2\), hence \(\pi^h\mid yz-xw\). The other case is identical, using
\[
T^2+(yz+xw)^2=(x^2+y^2)(z^2+w^2).
\]
The two alternatives cannot both hold because that would make both \(S,T\) divisible by \(\pi\), contradicting \(S-T=2yw\) a unit. \(\square\)

For a rational split prime \(p\equiv1\pmod4\), choose \(p=\varepsilon\pi\bar\pi\). If all displayed quantities are rational integers, \(\pi^h\)-divisibility of one of them also gives \(\bar\pi^h\)-divisibility by conjugation, hence \(p^h\)-divisibility. Every odd prime in \(q_B\) or \(q_C\) splits in \(\mathbb Z[i]\), because it divides one of the primitive sums of two squares \(W_2=m^2+n^2\) or \(W_1=a^2+b^2\).

## 3. The exact substitution

Apply the lemma with
\[
(x,y)=(P_+,Q_+),\qquad (z,w)=(P_-,Q_-).
\]
The two norm hypotheses are exactly
\[
x^2+y^2=R,\qquad z^2+w^2=L.
\]
The four cross-coordinate expressions simplify, by direct expansion, to
\[
\begin{aligned}
xz+yw&=P_+P_-+Q_+Q_-=U_1W_2,\\
yz-xw&=Q_+P_--P_+Q_-=V_1U_2,\\
xz-yw&=P_+P_--Q_+Q_-=W_1U_2,\\
yz+xw&=Q_+P_-+P_+Q_-=U_1V_2.
\end{aligned}
\tag{*}
\]
Thus the published conjugate-composition dichotomy becomes exactly
\[
\boxed{
\begin{array}{ll}
p^h\mid U_1W_2,\quad p^h\mid V_1U_2,
&\text{or}\\[2mm]
p^h\mid W_1U_2,\quad p^h\mid U_1V_2.
\end{array}}
\tag{**}
\]

The two Gaussian products underlying these alternatives are
\[
(P_++iQ_+)(P_--iQ_-)
=U_1W_2+iV_1U_2,
\tag{Z_B}
\]
and
\[
(P_++iQ_+)(P_-+iQ_-)
=W_1U_2+iU_1V_2.
\tag{Z_C}
\]
Both have norm \(RL=f_1\). The first is the conjugate-composition choice; the second is the direct-composition choice.

## 4. q_B and q_C select opposite composition orientations

The unit hypotheses in the lemma hold on both support strata.

### q_B stratum

Let \(p\mid q_B=\gcd(W_2,V_1)\). Since \(p\) is odd and the Euclid pairs are primitive, exactly one of \(a,b\) is divisible by \(p\), while \(m,n\) are both \(p\)-units (because \(p\mid m^2+n^2\) and \(\gcd(m,n)=1\)). It follows directly that all four of
\[
P_+,Q_+,P_-,Q_-
\]
are \(p\)-units. Thus the prime-power lemma applies.

By the master gcd identities and pairwise coprimality of the physical atoms,
\[
p\nmid U_1U_2W_1V_2.
\]
Consequently the second alternative in (**) is impossible, while the first is exactly the q_B divisibility:
\[
\boxed{p^h\mid U_1W_2,\ V_1U_2
\quad\Longleftrightarrow\quad
p^h\mid W_2,\ V_1.}
\]
So every q_B prime selects the conjugate product \(Z_B\).

### q_C stratum

Let \(p\mid q_C=\gcd(W_1,V_2)\). Now \(a,b\) are both \(p\)-units, and exactly one of \(m,n\) is divisible by \(p\). Again all four \(P_\pm,Q_\pm\) are \(p\)-units. Here
\[
p\nmid U_1U_2V_1W_2.
\]
The first alternative in (**) is impossible, and the second is exactly the q_C divisibility:
\[
\boxed{p^h\mid W_1U_2,\ U_1V_2
\quad\Longleftrightarrow\quad
p^h\mid W_1,\ V_2.}
\]
So every q_C prime selects the direct product \(Z_C\).

This proves an exact orientation statement:
\[
\boxed{
q_B\text{-primes divide both coordinates of }Z_B,\qquad
q_C\text{-primes divide both coordinates of }Z_C,
}
\]
to their full common-content exponents. The two alternatives are mutually exclusive at each such prime.

## 5. What this adds—and what it does not

This is a genuine translation of the published Lemma 10 into the E1 master-tuple coordinates. It explains the q_B/q_C split as a choice between multiplying the two Brahmagupta Gaussian factors with the second one conjugated or unconjugated. It also works at the actual exponent \(h=v_p(H)\), including \(h=1\), rather than only at exponent two.

However, it is **not** a selector between \(R\) and \(L\). The inputs to the lemma have norms \(R,L\); its outputs are the coordinates of the two Gaussian representations \(Z_B,Z_C\) of their product \(f_1=RL\). It says which representation absorbs the q_B or q_C common content. It does not say whether \(X+Y=R\) or \(X-Y=L\) receives extra cancellation beyond \(p^h\), and it does not determine
\[
\lambda_p=\overline{(X/p^h)/(Y/p^h)}.
\]
That ratio remains the M-51 residual selector.

This distinction is confirmed by M-52. In its q_B 13-adic model, \(h=1\), and modulo 13 one has
\[
(a,b,m,n)\equiv(1,0,1,5),
\]
so
\[
(P_+,Q_+,P_-,Q_-)\equiv(1,5,1,5).
\]
The lemma's q_B alternative is visible:
\[
(U_1W_2,V_1U_2)\equiv(0,0),\qquad
(W_1U_2,U_1V_2)\equiv(2,10)\pmod{13}.
\]
At the same time M-52 has \(\lambda_{13}=6\), neither \(+1\) nor \(-1\). Thus the translation passes the local countermodel and confirms that the composition-orientation bit and the residual \(R/L\) cancellation value are distinct data.

## 6. Research consequence

The literature tool is now integrated exactly at the level it supports:

- **Established:** q_B/q_C primes select the conjugate/direct Gaussian composition of the two Brahmagupta factors, respectively.
- **Not established:** the q_B/q_C torsion signs \(\rho_2,\rho_3\) determine \(\lambda_p\), or the selected composition forces extra cancellation in \(R\) or \(L\).
- **Completed next comparison (M-54):** \(Z_B=g(F+iB)\) and \(Z_C=g(E+iC)\) exactly. Combining these with M-51 collapses both residual formulas to \(\lambda_p=EF/BC\) after p-adic normalization. The identity \((EF)^2=(BC)^2+(AD)^2\) gives \(\lambda_p^2-1\) a square residue. This preserves the M-52 value \(\lambda_{13}=6\); it supplies no fixed selector or global obstruction. See `E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md`.

The source is Wongpradit–Sangwisut (2023), Lemma 10, primary text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/. Their lemma is stated for \(p^2\); the arbitrary-\(h\) extension above is proved here directly from the same identities. No global perfect-cuboid obstruction is claimed.


## M-82: composition does not create an E1 parity blocker

M-53 determines which Gaussian product absorbs q_B or q_C common content. M-82 is orthogonal: it shows that after removing H=q_Bq_C, the residual valuation at such a prime is always 0 or 2(v_p(D)-v_p(q_i)), hence even. The composition bit still does not determine the residual side; in the all-odd rank-two T branch, q_B/q_C primes in N have zero residual valuation. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.
