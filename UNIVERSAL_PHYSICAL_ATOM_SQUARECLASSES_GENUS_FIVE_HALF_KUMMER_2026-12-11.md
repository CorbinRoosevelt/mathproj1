# M-179 — universal physical-atom squareclasses in the genus-five half-Kummer graph

**Date:** 2026-12-11  
**Type:** exact squareclass theorem and universal extension of the half-Kummer incidence map.  
**Status:** hand proof for every hypothetical primitive positive perfect cuboid. It extends the first-five-coordinate part of M-77/M-78 beyond the all-odd rank-two Kummer-`T` branch. It is not an E1 proof or a perfect-cuboid nonexistence result.

## 1. Main finding

Cipollini's explicit elliptic halves on the genus-five curve have Kummer coordinates built from
\[
B+E,\quad B+G,\quad B+D,\quad E+G,\quad E+D,\quad G+D.
\]
Five of these six sums are a leg plus the hypotenuse in one of the cuboid's primitive right triangles. Their odd-prime squareclasses are therefore determined globally by five of the six physical gcd atoms. The only additional squareclass is the exceptional sum \(E+G\).

Write
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
and
\[
q_A=\gcd(A,D)=\gcd(A,G),\quad
q_B=\gcd(B,D)=\gcd(B,F),\quad
q_C=\gcd(C,D)=\gcd(C,E).
\]
All six atoms are pairwise coprime. In the positive primitive cuboid, \(A\) is odd, \(B,C\) are even, \(E,F,D\) are odd, and \(G\) is even.

**Theorem.** There are positive rational squares \(s_1^2,\ldots,s_5^2\) such that
\[
\boxed{
\begin{aligned}
B+E&=v\,s_1^2,\\
B+G&=e\,\kappa\,s_2^2,\qquad \kappa\in\{1,2\},\\
B+D&=q_B\,s_3^2,\\
E+D&=2q_C\,s_4^2,\\
G+D&=q_A\,s_5^2.
\end{aligned}}
\]
Here \(\kappa=1\) if \(B/e\) is the even leg of the primitive triangle \((B/e,C/e,G/e)\), and \(\kappa=2\) if \(B/e\) is its odd leg. In particular, for every odd prime \(p\),
\[
\boxed{
\begin{aligned}
v_p(B+E)&\equiv v_p(v),&
v_p(B+G)&\equiv v_p(e),&
v_p(B+D)&\equiv v_p(q_B),\\
v_p(E+D)&\equiv v_p(q_C),&
v_p(G+D)&\equiv v_p(q_A)
\end{aligned}\pmod2.}
\]
No branch, Kummer-rank, or \(p\mid N_{\rm odd}\) hypothesis is needed.

The sixth sum \(E+G\) is not one of these five leg–hypotenuse sums. Put
\[
\epsilon_{EG}(p)=v_p(E+G)\pmod2.
\]
For every odd prime the six sum-edge parity vector, in the order
\((BE,BG,BD,EG,ED,GD)\), is exactly
\[
\boxed{
k_p=(v_p(v),v_p(e),v_p(q_B),\epsilon_{EG}(p),
v_p(q_C),v_p(q_A))^T\pmod2.}
\tag{1}
\]
Thus the atom-to-half-Kummer transfer is universal on its five determined coordinates; the sole extra coordinate is \(E+G\). The atom \(u\) does not occur in this Kummer sum graph.

## 2. Proof of the five squareclass identities

Use the elementary primitive Pythagorean fact: if \((x,y,z)\) is primitive, \(x^2+y^2=z^2\), then
\[
z+x=
\begin{cases}
(r+s)^2,&x=2rs\text{ is the even leg},\\
2r^2,&x=r^2-s^2\text{ is the odd leg},
\end{cases}
\]
for coprime opposite-parity Euclid parameters \(r>s>0\). If a nonprimitive triple has common gcd \(h\), its corresponding sum has squareclass \([h]\) or \([2h]\), and hence has odd-prime valuation parity \(v_p(h)\).

Apply this to five right triangles:

1. \((A,B,E)\), with common gcd \(v\). Since \(v\mid A\) and \(A\) is odd, \(B/v\) is even. Hence \(B+E=v\times\text{square}\).
2. \((B,C,G)\), with common gcd \(e\). The parity of \(B/e\) determines \(\kappa=1\) or \(2\).
3. \((B,F,D)\), since \(B^2+F^2=D^2\), with common gcd \(q_B\). The gcd \(q_B\) is odd and \(B/q_B\) is even. Hence \(B+D=q_B\times\text{square}\).
4. \((C,E,D)\), since \(C^2+E^2=D^2\), with common gcd \(q_C\). The gcd is odd and \(E/q_C\) is odd. Hence \(E+D=2q_C\times\text{square}\).
5. \((A,G,D)\), since \(A^2+G^2=D^2\), with common gcd \(q_A\). The gcd is odd and \(G/q_A\) is even. Hence \(G+D=q_A\times\text{square}\).

The gcd identifications in items 3–5 follow from the corresponding Pythagorean equations: for example, \(\gcd(B,D)=\gcd(B,F)\), and similarly for the other two triangles. This proves the theorem.

## 3. Universal Kummer-half formula

Cipollini's three pairwise elliptic halves have Kummer coordinates
\[
\begin{aligned}
\delta(Q_{UV})={}&([(B+E)(B+G)],[(B+E)(E+G)],[(B+G)(E+G)]),\\
\delta(Q_{UW})={}&([(B+E)(B+D)],[(B+E)(E+D)],[(B+D)(E+D)]),\\
\delta(Q_{VW})={}&([(B+G)(B+D)],[(B+G)(G+D)],[(B+D)(G+D)]),
\end{aligned}
\]
and the fourth half has
\[
\delta(Q_\Sigma)=
([(E+G)(E+D)],[(E+G)(G+D)],[(E+D)(G+D)]).
\]
These are the exact M-27 formulas. Substituting (1), the four triples become
\[
\begin{aligned}
\delta(Q_{UV})&=(v+e,\ v+\epsilon_{EG},\ e+\epsilon_{EG}),\\
\delta(Q_{UW})&=(v+q_B,\ v+q_C,\ q_B+q_C),\\
\delta(Q_{VW})&=(e+q_B,\ e+q_A,\ q_B+q_A),\\
\delta(Q_\Sigma)&=(\epsilon_{EG}+q_C,\ \epsilon_{EG}+q_A,\ q_C+q_A),
\end{aligned}
\tag{2}
\]
where addition is in \(\mathbb F_2\), and each symbol on the right denotes its valuation parity at \(p\).

Consequences:

- Formula (2) is valid for every odd prime of every hypothetical primitive perfect cuboid, not just odd primes in \(N_{\rm odd}\) and not just the all-odd rank-two \(T\)-branch.
- The stacked 12-coordinate map has rank five and common diagonal kernel: adding 1 to all six edge bits changes none of the pairwise sums. This is the same rank/kernel statement as M-29, now with a universal arithmetic input vector.
- The five physical atom coordinates \((v,e,q_B,q_C,q_A)\) are globally determined. The sixth coordinate \(\epsilon_{EG}\) is the one genuine extra Kummer character. No formula here forces it to vanish or determines it from the six gcd atoms.

The doubled points \(P_{ij}=2Q_{ij}\) still have trivial Kummer images, as they must. The potentially nontrivial data in (2) belong to the explicit halves \(Q_{ij}\), not to their doubles.

## 4. New balanced-prime resolution: the e,x_G atom is visible in the half-Kummer graph

Consider the third balanced stratum from M-171/M-178:
\[
p\mid e,\quad p\mid x_G,\quad
c=v_p(e)>0,\quad \alpha=v_p(x_G)>0.
\]
Then \(v_p(B)=v_p(C)=c\) and \(v_p(G)=c+\alpha\). Also \(p\nmid A,E,D\). Therefore
\[
v_p(B+G)=c,
\]
while each of
\[
B+E,\ B+D,\ E+G,\ E+D,\ G+D
\]
is a \(p\)-adic unit. For the last one, use
\((D-G)(D+G)=A^2\) and \(p\nmid A\).

Thus the universal Kummer edge vector is
\[
k_p=(0,c,0,0,0,0).
\]
The four half-point Kummer vectors are consequently
\[
\boxed{
\delta(Q_{UV})=(c,0,c),\quad
\delta(Q_{UW})=(0,0,0),\quad
\delta(Q_{VW})=(c,c,0),\quad
\delta(Q_\Sigma)=(0,0,0).
}
\tag{3}
\]
If \(c\) is odd, the balanced \(e,x_G\) prime gives a nontrivial Kummer class on exactly the two pairwise quotients whose triangles contain the edge \(BG\).

This resolves a visibility gap in M-178: the balanced \(e,x_G\) prime is absent from both E1 roots and from the secondary Euclid product, but it is not invisible to the genus-five half-Kummer system. It is recorded by the single sum edge \(B+G\), and the same parity \(c\) is seen by M-177's eighteen-triangle aggregate.

The three balanced atoms now have a complete and complementary half-Kummer/secondary-Euclid routing:

- **\(v,x_E\):** the sum-edge parity vector is \((c,0,0,0,0,0)\). Only edge \(BE\) is nontrivial, and M-156 also sends the prime to exactly one secondary Euclid factor. The half-points \(Q_{UV}\) and \(Q_{UW}\) see it.
- **\(e,x_G\):** the vector is \((0,c,0,0,0,0)\). Only edge \(BG\) is nontrivial, while the secondary Euclid pair is blind. The half-points \(Q_{UV}\) and \(Q_{VW}\) see it.
- **\(u,x_F\):** all six sum-edge parities are zero, even though M-156 sends the prime to exactly one secondary Euclid factor. The only potentially ambiguous edge is \(EG\), but its valuation is always even in this balanced profile.

For the last assertion, write \(v_p(A)=v_p(C)=c\) and \(v_p(F)=c+\alpha\), with \(\alpha>0\). Since \(F^2=A^2+C^2\),
\[
v_p(A^2+C^2)=2(c+\alpha)>2c.
\]
Writing \(A=p^cA_0\), \(C=p^cC_0\), we have \(A_0^2+C_0^2\equiv0\pmod p\), hence
\[
A_0^2-C_0^2\equiv-2C_0^2\not\equiv0\pmod p,
\qquad v_p(A^2-C^2)=2c.
\]
Now \((E+G)(E-G)=E^2-G^2=A^2-C^2\), and \(E,G\) are \(p\)-adic units. Exactly one of \(E+G,E-G\) is divisible by \(p\); if it is \(E+G\), its valuation is exactly \(2c\), which is even. Thus \(\epsilon_{EG}(p)=0\) as well. Consequently the entire six-edge Kummer vector is zero on \(u,x_F\).

There is also an exact sign interpretation. Define \(\sigma_E,\sigma_G\in\{\pm1\}\) by \(E\equiv\sigma_E B\) and \(G\equiv\sigma_G B\pmod p\). Then \(p\mid E+G\) exactly when \(\sigma_E=-\sigma_G\). The sign \(\sigma_G\) is the swapped M-154 sign \(\epsilon^*\), while \(\sigma_E=+1\) iff \(p\mid a-b\) and \(\sigma_E=-1\) iff \(p\mid a+b\), since \(E/B=W_1/V_1\) and \(W_1\mp V_1=(a\mp b)^2\). This relative sign can change which of \(E+G\) and \(E-G\) carries the valuation, but it cannot make the \(EG\) Kummer parity odd in this balanced stratum.

These are support/valuation statements conditional on the corresponding balanced local profile. They do not assert that any of the three profiles occurs in a genuine perfect cuboid.

## 5. Relation to M-166, M-178, and the remaining E1 bottleneck

M-166 correctly identifies a missing exceptional Kummer bit when one tries to decode all six sum edges from the six physical atom parities alone. The present result sharpens the interpretation: five sum-edge squareclasses are universally fixed by the five physical atoms \(v,e,q_B,q_C,q_A\); the only extra datum is the squareclass of \(E+G\). The physical atom \(u\) is not a coordinate of this second K4.

M-178's global product
\[
r_+r_-(r'-s')(r'+s')=TU_1U_2
\]
remains exact. M-179 supplies an independent genus-five half-Kummer location for the balanced \(e,x_G\) primes that M-178 showed to be absent from the secondary factors. It does not relate the full \(p\)-adic unit squareclass of \(B+G\) to the signed selector in the other two balanced strata, nor does it constrain the global product of exceptional \(E+G\) factors.

The sharp remaining global target is now:

> Determine whether the exceptional squareclass \([E+G]\), together with the master-square and E1-square conditions, is constrained by the simultaneous genus-five half-point Kummer classes and the global M-178 factorization.

A proof that \([E+G]\) is forced into a forbidden Selmer/height state would be substantive. The local formula alone does not do this: nontrivial Kummer classes of rational halves are permitted.

## 6. Literature boundary

The explicit genus-five curve, four elliptic quotients, and rational half-points are imported from Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526, especially the genus-five curve and the explicit doubling formulas. The Kummer coordinates in M-27 are obtained by direct substitution into the standard split-cubic Kummer map.

The primitive Pythagorean fact used here is classical. The specific five-triangle identification
\[
(B+E,B+G,B+D,E+D,G+D)
\longleftrightarrow
(v,e,q_B,q_C,q_A)
\]
and its use to extend the half-Kummer transfer to every odd prime are an exact cross-coordinate synthesis. The inspected Peschmann/Cipollini texts provide the master-tuple and half-point frameworks, but no equivalent universal five-atom squareclass statement was located in the targeted review. This is a narrow candidate contribution, not an absolute priority claim; no exhaustive MathSciNet/zbMATH or multilingual search is claimed.

## 7. Dependencies and limits

- M-27: explicit Kummer coordinates of the genus-five elliptic halves.
- M-29/M-30: fourth quotient and two-face incidence.
- M-77/M-78: prior branch-restricted atom-to-Kummer transfer.
- M-166: exceptional Kummer coordinate and atom-only decoder no-go.
- M-178: balanced-prime distinction between E1 roots and secondary Euclid factors.
- Cipollini, arXiv:2609.14526: genus-five curve and explicit elliptic halves.

No E1 proof, perfect-cuboid construction, or unrestricted nonexistence theorem follows.
