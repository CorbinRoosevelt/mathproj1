# Gaussian gcd channels as the two signed halves of the master gcd

**Date:** 2026-12-10  
**Claim:** M-41  
**Status:** exact gcd identities in the standard primitive opposite-parity master-tuple domain, plus an exact bridge to the q_A torsion residue. This is a repository-level synthesis of M-38 with Peschmann's §4.5 Gaussian gcds; it is not a perfect-cuboid obstruction and makes no absolute novelty claim.

## 1. The four signed channels

Assume
\[
a>b>0,\quad m>n>0,\quad
\gcd(a,b)=\gcd(m,n)=1,\quad
a-b\equiv m-n\equiv1\pmod2.
\]
As in the master-tuple notes, put
\[
d_{++}=\gcd(a+b,m+n),\quad d_{--}=\gcd(a-b,m-n),
\]
\[
d_{+-}=\gcd(a+b,m-n),\quad d_{-+}=\gcd(a-b,m+n).
\]
These four factors are pairwise coprime and
\[
g=\gcd(U_1,U_2)=d_{++}d_{--}d_{+-}d_{-+}.
\]

Peschmann's earlier master-tuple paper already defines these as g_+=gcd(A,B) and g_-=gcd(|C|,|D|), and Theorem 2.1 proves g_+g_-=g, gcd(g_+,g_-)=1, and g_±²|f1 (arXiv:2604.28072, §2.1). His later E1 paper independently records their disjoint supports as Proposition 4.21 and uses them as square-extracting gcds in Remark 4.20 (arXiv:2605.00573, §4.5). The repository-level addition here is the explicit four-channel resolution and its exact identification with the M-38 torsion residue, not the underlying disjointness or product theorem. The two integer gcds are
\[
G_+=\gcd(am+bn,an+bm),\qquad
G_- =\gcd(am-bn,an-bm).
\]
The exact identities are
\[
\boxed{G_+=d_{+-}d_{-+},\qquad G_-=d_{++}d_{--}.}
\]
Thus the two Gaussian gcd channels are not merely disjoint: they are the two complementary pairings of the four signed master-gcd channels.

## 2. Proof of the exact factorization

Set
\[
P_+=am+bn,\quad Q_+=an+bm.
\]
Then
\[
P_++Q_+=(a+b)(m+n),\qquad
P_+-Q_+=(a-b)(m-n).
\]
For every odd prime p,
\[
v_p(G_+)=\min\{v_p(P_++Q_+),v_p(P_+-Q_+)\},
\]
because the change of coordinates from (P_+,Q_+) to their sum and difference has determinant 2, a p-adic unit.

If p divides both a+b and a-b, then p divides 2a and 2b, contradicting gcd(a,b)=1. Similarly p cannot divide both m+n and m-n. Therefore the only compatible cross-supports in the two displayed products are
\[
p\mid(a+b,m-n)\quad\text{or}\quad p\mid(a-b,m+n),
\]
namely d_{+-} and d_{-+}. In the first case, m+n and a-b are p-units, so the two valuations in the minimum are exactly v_p(a+b) and v_p(m-n); their minimum is v_p(d_{+-}). The second case gives v_p(d_{-+}). No other odd prime divides G_+.

The same argument with
\[
P_-=am-bn,\quad Q_-=an-bm,
\]
and
\[
P_-+Q_-=(a-b)(m+n),\qquad
P_--Q_-=(a+b)(m-n)
\]
gives the supports d_{--} and d_{++}, with the exact minimum valuations. Finally G_+,G_- are odd: since a,b have opposite parity and m,n have opposite parity, exactly one of am,bn is odd and exactly one of an,bm is odd, so each of P_+,Q_+,P_-,Q_- has at least one odd summand and is odd. Hence no factor 2 is missing. This proves both boxed identities.

In particular,
\[
\gcd(G_+,G_-)=1,
\]
which recovers Peschmann's Proposition 4.21, while giving the precise signed-channel decomposition behind it.

## 3. The q_A torsion character is exactly the Gaussian-channel label

For a primitive Euler brick in the standard master coordinates, the trident theorem gives
\[
q_A\mid g=d_{++}d_{--}d_{+-}d_{-+}.
\]
Because the four d-channels are pairwise coprime, every odd prime p dividing q_A lies in exactly one of them.

M-38 gives the q_A torsion residue
\[
\rho_1=\overline{(W_1/V_1)(W_2/V_2)}\in\{+1,-1\}.
\]
Its signed-channel table was
\[
\begin{array}{c|c}
\text{channel containing }p&\rho_1(p)\\\hline
d_{++}&+1\\
d_{--}&+1\\
d_{+-}&-1\\
d_{-+}&-1.
\end{array}
\]
Combining this with the exact gcd identities gives the new compact equivalence
\[
\boxed{
p\mid G_-\iff\rho_1(p)=+1,\qquad
p\mid G_+\iff\rho_1(p)=-1
\quad(p\mid q_A).
}
\]
So the sign of the q_A torsion valuation is precisely the choice between Peschmann's two disjoint Gaussian gcd channels. This is an exact identification, not a numerical correlation.

For a hypothetical perfect cuboid, the product-only gcd argument already excludes p dividing d_{--} when p divides q_A. The surviving channels are therefore:
- d_{++}, detected by G_-, with positive rho_1;
- d_{+-} or d_{-+}, detected by G_+, with negative rho_1.

Both signs remain possible. The two exact Master-Hit examples in M-38 realize the two alternatives: (13,2,32,13) has 5 in d_{++} and G_-; (72,23,94,39) has 5 in d_{+-} and G_+. Neither is a perfect cuboid.

## 4. Consequence for E1 blocker bookkeeping

Peschmann's Remark 4.20 states that G_+^2 and G_-^2 each divide f_1 on every Master-Hit. The identities above therefore imply
\[
p\mid q_A\quad\Longrightarrow\quad
p\mid G_+G_-\quad\Longrightarrow\quad v_p(f_1)\ge2.
\]
Thus a q_A-supported prime can never be an exponent-one blocker of f_1. Moreover q_A|g|U_1U_2, so such a prime divides entries of the canonical parameter list and cannot be an outside-parameter blocker in Conjecture 4.1. This does **not** say its f_1-exponent is even: exponents 3,5,... are not excluded by the divisibility G_±^2|f_1.

This cleanly separates three prime roles:
1. q_A support controls a physical torsion sign;
2. the sign selects one of the two Gaussian gcd channels;
3. the same prime is parameter-coincidental and square-extracted to at least second order in f_1, so it cannot witness the generic exponent-one blocker conjecture.

Do not identify these q_A primes with all E1 blockers. Peschmann's generic blocker, if Conjecture 4.1 holds, must lie outside the 29 canonical expressions and therefore outside q_A.

## 5. What is new and what remains open

The repository previously recorded (i) four signed d-channels, (ii) Peschmann's two disjoint Gaussian gcds, and (iii) the M-38 q_A residue table, but had not written their exact channel-by-channel identification. M-41 supplies the identities
\[
G_+=d_{+-}d_{-+},\qquad G_-=d_{++}d_{--},
\]
and hence translates the q_A torsion sign directly into the Gaussian gcd label.

This still does not determine the Gaussian conjugate valuation difference of
\[
\zeta=W_1U_2+iU_1V_2,
\]
nor does it show that the E1 norm is nonsquare. The Gaussian gcd channels are square-extracting factors, not a complete factorization of f_1; Peschmann notes that many exponent-two occurrences are not seen by any of the three displayed gcd expressions. The remaining E1 problem includes the symmetric Gaussian-prime part.

## 6. Verification and dependencies

- Exact audit: `gaussian_gcd_signed_channel_audit.py`; checks both identities over all admissible tuples in a bounded box and the two M-38 examples.
- M-38: `QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md`.
- M-04: `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md`.
- E1 primary-source audit: `LITERATURE_PRIMARY_SOURCE_AUDIT_E1_GAUSSIAN_ATOM_2026-12-10.md`.
- Peschmann, arXiv:2604.28072, Theorem 2.1 and Corollary 2.3 (g_+g_-=g, disjointness, and square divisibility): <https://arxiv.org/pdf/2604.28072>.
- Peschmann, arXiv:2605.00573, §4.5, especially Remarks 4.20 and Proposition 4.21: <https://arxiv.org/html/2605.00573>.

The algebraic identities are proved above; the script is a regression check only. No universal E1 obstruction, sign selection, or perfect-cuboid nonexistence theorem is claimed.


## M-42: the Gaussian channel is the signed torsion coordinate

M-42 composes this channel factorization with M-35–M-37. The Gaussian channel indicator 1_{p|G_+} is precisely the torsion-sign bit and equals the sum of the two normalized orientation bits (E/B) and (F/C). The 5-adic involution changes this channel without changing the M-28/M-34 sum-parity fingerprint. See GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md.


## M-44: channel placement in the two coprime E1 factors

Peschmann's refined divisibilities G_+^2|R and G_-^2|L combine with the exact gcd(R,L)=q_Bq_C. Since q_A is coprime to q_Bq_C, a q_A prime selected by rho=-1 is square-extracted on the normalized R-side, while rho=+1 is square-extracted on the normalized L-side. M-44 proves E1 is equivalent to both normalized factors being squares independently. See BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md.


## M-49 extension: the signed channel on all of g

The exact residue table in Section 3 is not restricted to q_A once the M-35 torsion index is known to be t_1. Every odd p|g=gcd(U_1,U_2) lies in exactly one signed d-channel; the same ratios W_1/V_1 and W_2/V_2 give rho_1=+1 on d_{++},d_{--} and rho_1=-1 on d_{+-},d_{-+}. M-24/M-25 show that all such p have t_1 as the unique nonunit. Thus rho_1 selects G_- or G_+ for all g-primes, including the g-internal parts of u and v, not only q_A. See FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md.
