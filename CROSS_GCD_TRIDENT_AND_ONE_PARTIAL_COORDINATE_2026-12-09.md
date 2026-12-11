# The cross-gcd trident and the one-partial-coordinate principle

**Status:** hand proof in the stated scope; exact finite regression; not a nonexistence proof.

This note connects three strands that had been treated separately:
- the product-only variables \(x,y,z\);
- the Peschmann master tuple and its normalization gcd \(g\);
- the three E1 pairs obtained by pairing each edge with the opposite face diagonal.

The central discovery is that the three E1 normalization gcds have a rigid common-factor pattern. The same structure controls the possible \(p\)-adic valuations of the product-only variables.

## 1. Geometric setup and the three divisor coordinates

Let a primitive cuboid have odd edge \(A\), even edges \(B,C\), face diagonals
\[
E^2=A^2+B^2,\qquad F^2=A^2+C^2,\qquad G^2=B^2+C^2,
\]
and space diagonal \(D\), so
\[
D^2=A^2+G^2=B^2+F^2=C^2+E^2.
\]
Primitivity means \(\gcd(A,B,C)=1\). The variables can be permuted to match the repository's order convention.

The product-only variables are
\[
x=E-B,\qquad y=F-C,\qquad z=D-G.
\]
Introduce their complementary divisors
\[
\bar x=E+B,\qquad \bar y=F+C,\qquad \bar z=D+G.
\]
Then
\[
x\bar x=y\bar y=z\bar z=A^2.
\]
Thus the three product-only variables are exactly the three odd divisor parameters obtained by fixing the common odd edge and taking hypotenuse-minus-even-leg in the three right triangles based on that edge.

This identifies the divisor parameters \(f_i=Z_i-X_i\) in Solovyov's common-odd-leg formulation with the product-only variables \(x,y,z\), up to their ordering.

## 2. Complementary gcds

For any integer right triangle \(r^2+s^2=t^2\),
\[
\gcd(t,s)=\gcd(r,s).
\]
Indeed, if \(d\mid t,s\), then \(d^2\mid t^2-s^2=r^2\), hence \(d\mid r\); conversely, if \(d\mid r,s\), then \(d^2\mid t^2\), hence \(d\mid t\). Also, when \(t\) is odd and \(s\) even, \(t-s,t+s\) are odd and
\[
\gcd(t-s,t+s)=\gcd(t,s).
\]

Applying these identities to the three right triangles gives
\[
\boxed{\gcd(x,\bar x)=\gcd(A,B)=:v,}
\]
\[
\boxed{\gcd(y,\bar y)=\gcd(A,C)=:u,}
\]
\[
\boxed{\gcd(z,\bar z)=\gcd(D,G)=\gcd(A,G)=:w.}
\]
For the last equality, compare \(D^2=A^2+G^2\) prime by prime: for every prime \(p\),
\[
\min(v_p(D),v_p(G))=\min(v_p(A),v_p(G)).
\]

The three numbers \(u,v,w\) are pairwise coprime:
- \(\gcd(u,v)=1\) follows from \(\gcd(A,B,C)=1\);
- if \(p\mid v,w\), then \(p\mid A,B,G\), and \(G^2-B^2=C^2\) forces \(p\mid C\), contradiction;
- the \(u,w\) case is symmetric.

So the three complementary-divisor gcds are not arbitrary: they form a pairwise-coprime triple of divisors of the odd edge.

## 3. One-partial-coordinate theorem

Let \(p\mid A\) and put \(e=v_p(A)\). From
\[
x\bar x=y\bar y=z\bar z=A^2
\]
we have
\[
v_p(x)+v_p(\bar x)
=v_p(y)+v_p(\bar y)
=v_p(z)+v_p(\bar z)=2e.
\]

If \(p\nmid\gcd(x,\bar x)=v\), then \(x,\bar x\) cannot both be divisible by \(p\). Consequently
\[
v_p(x)\in\{0,2e\}.
\]
The analogous statements hold for \(y\) unless \(p\mid u\), and for \(z\) unless \(p\mid w\).

Since \(u,v,w\) are pairwise coprime, a prime \(p\) divides at most one of them. Therefore:

> **One-partial-coordinate principle.** For every prime \(p\mid A\), at least two of \(v_p(x),v_p(y),v_p(z)\) are extremal, meaning either \(0\) or \(2v_p(A)\). At most one of the three product-only coordinates can have a strictly intermediate valuation.

More precisely:
- if \(p\mid v=\gcd(A,B)\), only \(x\) can have an intermediate valuation;
- if \(p\mid u=\gcd(A,C)\), only \(y\) can have an intermediate valuation;
- if \(p\mid w=\gcd(A,G)\), only \(z\) can have an intermediate valuation;
- if \(p\nmid uvw\), all three valuations are in \(\{0,2v_p(A)\}\).

This refines the product-only support split. For a prime dividing exactly two of \(x,y,z\), the larger valuation must be the full \(2v_p(A)\); if the two valuations are equal, both must be full. An unequal pair has exactly one partial coordinate, and that coordinate identifies which one of \(u,v,w\) contains the prime.

## 4. The three cross-gcds

Define the three opposite-edge/face-diagonal gcds
\[
q_A=\gcd(A,G),\qquad
q_B=\gcd(B,F),\qquad
q_C=\gcd(C,E).
\]
These are the gcds removed from the three E1 pairs.

They satisfy two strong properties.

### 4.1 Pairwise coprimality

The three \(q\)'s are pairwise coprime.

For example, if \(p\mid q_A,q_B\), then \(p\mid A,G,B,F\). Since \(p\mid A,F\) and \(F^2=A^2+C^2\), we get \(p\mid C\), contradicting \(\gcd(A,B,C)=1\). The other two intersections are identical after permuting the coordinates.

### 4.2 Every prime divisor is \(1\bmod4\)

If \(p\mid q_A\), then \(p\mid A,G\). It cannot divide \(B\) or \(C\), since \(G^2=B^2+C^2\) would then force it to divide all three edges. Thus \(B,C\) are units modulo \(p\) and
\[
(B/C)^2\equiv-1\pmod p.
\]
Hence \(p\equiv1\pmod4\). The \(q_B,q_C\) cases follow from \(F^2=A^2+C^2\) and \(E^2=A^2+B^2\).

For a perfect cuboid, each \(q\) divides \(D\), because each is a common divisor of the two legs in one of
\[
D^2=A^2+G^2=B^2+F^2=C^2+E^2.
\]
Pairwise coprimality therefore gives
\[
\boxed{q_Aq_Bq_C\mid D,}
\]
with every prime in this product congruent to \(1\bmod4\).

This is a three-orientation refinement of the familiar fact that every prime factor of the space diagonal is \(1\bmod4\). It also sharpens the Plick crosswalk: if \(5\mid D\), exactly one of \(q_A,q_B,q_C\) contains the prime \(5\), not merely at least one.

### 4.3 Six-gcd orthogonality

Add the three edge-edge gcds
\[
u=\gcd(A,C),\qquad v=\gcd(A,B),\qquad e=\gcd(B,C).
\]
Then the six gcd atoms
\[
\boxed{u,\ v,\ e,\ q_A,\ q_B,\ q_C}
\]
are pairwise coprime.

The three edge-edge gcds are pairwise coprime by \(\gcd(A,B,C)=1\), and the three \(q\)'s are pairwise coprime by §4.1. For the nine mixed pairs, a common prime would force all three edges to be divisible by that prime. For example:
- \(p\mid v,q_A\) gives \(p\mid A,B,G\), hence \(p\mid C\) from \(G^2=B^2+C^2\);
- \(p\mid v,q_B\) gives \(p\mid A,F\), hence \(p\mid C\) from \(F^2=A^2+C^2\);
- \(p\mid u,q_C\) gives \(p\mid A,E\), hence \(p\mid B\) from \(E^2=A^2+B^2\);
- \(p\mid e,q_B\) gives \(p\mid C,F\), hence \(p\mid A\) from \(F^2=A^2+C^2\).
The other five mixed pairs are the same argument or already contain \(A,B,C\) directly.

In the master tuple, \(e=\gcd(B,C)=\gcd(V_1,V_2)\). Indeed \(B=vV_1,C=uV_2\), with \(\gcd(u,v)=\gcd(u,V_1)=\gcd(v,V_2)=1\), so a common prime of \(B,C\) cannot divide \(u\) or \(v\), and must divide both \(V_1,V_2\).

The six factors also give an incidence pattern across the four principal lengths:
\[
\boxed{uvq_A\mid A,\qquad veq_B\mid B,\qquad
ueq_C\mid C,\qquad q_Aq_Bq_C\mid D.}
\]
Each product is a product of pairwise-coprime factors. Thus the six gcd atoms occupy the following edge/space-diagonal pattern:
\[
\begin{array}{c|cccccc}
 &u&v&e&q_A&q_B&q_C\\ \hline
A&1&1&0&1&0&0\\
B&0&1&1&0&1&0\\
C&1&0&1&0&0&1\\
D&0&0&0&1&1&1
\end{array}
\]
Here a \(1\) means that the corresponding atom divides that length. This is the prime-support skeleton underlying the three E1 orientations.

This six-atom partition is exactly the gcd product in the Beauville invariant:
\[
\lambda=\operatorname{sf}_{\rm odd}(u v e q_A q_B q_C).
\]
The factors have disjoint prime support, so the odd squarefree support of the invariant is the disjoint union of the odd squarefree supports of the six atoms.

## 5. Translation into Peschmann's master tuple

Use the repository's master-tuple notation:
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m_0^2-n^2,\quad V_2=2m_0n,\quad W_2=m_0^2+n^2,
\]
\[
g=\gcd(U_1,U_2),\qquad u=U_1/g,\quad v=U_2/g.
\]
The physical edges and face diagonals are
\[
A=guv,\quad B=vV_1,\quad C=uV_2,\quad
E=vW_1,\quad F=uW_2,\quad G=M/g,
\]
where \(M^2=(V_1U_2)^2+(U_1V_2)^2\) is the master square condition.

The complementary gcds from §2 become
\[
\gcd(x,A^2/x)=v,\qquad
\gcd(y,A^2/y)=u,\qquad
\gcd(z,A^2/z)=q_A.
\]
The pairwise-coprime result implies
\[
\gcd(q_A,uv)=1,\qquad q_A\mid A=guv,
\]
so
\[
\boxed{q_A\mid g.}
\]
Equivalently \(q_A=\gcd(g,G)\). Thus the only possible partial-valuation supports of the product-only coordinates are now identified directly in master-tuple data: \(v\) controls \(x\), \(u\) controls \(y\), and a divisor of \(g\) controls \(z\).

### 5.1 The third cross-gcd avoids the double-support sign class

Use the four signed gcd factors already defined in the product-only/master-tuple bridge:
\[
d_{++}=\gcd(a+b,m_0+n),\quad d_{--}=\gcd(a-b,m_0-n),
\]
\[
d_{+-}=\gcd(a+b,m_0-n),\quad d_{-+}=\gcd(a-b,m_0+n),
\]
with \(g=d_{++}d_{--}d_{+-}d_{-+}\) and pairwise-coprime factors.

Since \(p\mid d_{--}\) forces \(p\mid x=v(a-b)^2\) and \(p\mid y=u(m_0-n)^2\), while \(p\mid q_A\) forces \(p\mid z\), the primitive condition \(\gcd(x,y,z)=1\) gives
\[
\boxed{\gcd(q_A,d_{--})=1,\qquad
q_A\mid d_{++}d_{+-}d_{-+}.}
\]
So the third E1 cross-gcd can occupy only three of the four signed classes; it can never occupy the class that simultaneously supports \(x\) and \(y\).

More precisely, for every prime \(p\mid q_A\):
- if \(p\mid d_{++}\), then \(p\nmid x,y\), and \(z\) is the only product-only coordinate in its support;
- if \(p\mid d_{+-}\), then \(p\mid y\), \(p\nmid x\), and \(v_p(y)=2v_p(A)\), while \(z\) is partial;
- if \(p\mid d_{-+}\), then \(p\mid x\), \(p\nmid y\), and \(v_p(x)=2v_p(A)\), while \(z\) is partial.

This is the sharp signed-gcd form of the one-partial-coordinate rule for primes in \(q_A\). It identifies exactly which signed gcd factors can carry the third E1 normalization factor.



The other two cross-gcds have explicit Euclid-factor forms:
\[
q_B=\gcd(B,F)=\gcd(V_1,W_2),\qquad
q_C=\gcd(C,E)=\gcd(V_2,W_1).
\]
Both are coprime to \(g\): \(g\mid U_1,U_2\), while
\[
\gcd(V_1,U_1)=\gcd(W_2,U_2)=
\gcd(V_2,U_2)=\gcd(W_1,U_1)=1.
\]

Consequently the three polynomial E1 normalization gcds are exactly
\[
\boxed{\gcd(M,U_1U_2)=gq_A,}
\]
\[
\boxed{\gcd(W_2U_1,U_2V_1)=gq_B,}
\]
\[
\boxed{\gcd(W_1U_2,U_1V_2)=gq_C.}
\]
The last identity is the gcd split already studied in the repository; the first two give its symmetric companions.

Since \(q_A,q_B,q_C\) are pairwise coprime, these three normalization gcds have the striking property
\[
\boxed{
\gcd(gq_A,gq_B)=
\gcd(gq_A,gq_C)=
\gcd(gq_B,gq_C)=g.
}
\]
Moreover \(q_A\mid g\), whereas \(q_B,q_C\) are both coprime to \(g\). In Peschmann's further split \(g=g_+g_-\), with \(\gcd(g_+,g_-)=1\), the entire \(q_A\)-part lies inside the signed gcd factors \(g_+,g_-\), while \(q_B,q_C\) are external split-prime factors.

This is the cross-gcd trident: three E1 orientations, pairwise-coprime extra factors, and a common polynomial normalization base \(g\).

## 6. What this adds to the existing product-only valuation analysis

The current support-split note allows:
- one-coordinate prime support with a possibly nontrivial support factor;
- two-coordinate support with unequal valuations;
- the equal-valuation good-pair case, while excluding the bad-pair case.

The new theorem does not replace that analysis. It sharpens it by tying the valuations to the physical gcds:
- a two-coordinate unequal pair has one full exponent \(2v_p(A)\) and one partial exponent; the partial coordinate tells whether \(p\mid u,v\), or \(q_A\);
- a two-coordinate equal pair has both valuations equal to the full exponent \(2v_p(A)\);
- no prime can be partial in two coordinates at once.

This is a useful bridge between the valuation variables \(h_0,h_1,r,s\) and the master-tuple factors \(u,v,g_+,g_-\). It should be used before attempting another unconstrained prime-by-prime case split.

## 7. Exact finite regression

The companion script cross_gcd_trident_census.py enumerates all primitive Euler bricks with odd edge \(A\le100{,}000\), with no bound on either even edge. It constructs every Pythagorean triangle on \(A\) from the factorization
\[
A=d(m^2-n^2)=d(m-n)(m+n),
\]
then pairs the triangles and tests the third face.

The exact census found 120 primitive Euler bricks. All 120 passed:
- pairwise coprimality of \(q_A,q_B,q_C\);
- every prime factor of each \(q\) is \(1\bmod4\);
- \(q_A\mid g\);
- \(\gcd(q_B,g)=\gcd(q_C,g)=1\);
- the two product-only complementary-gcd identities for \(x,y\).

Among these 120 bricks, \(q_A,q_B,q_C\) were nontrivial in 17, 20, and 24 cases respectively; 58 bricks had at least one nontrivial \(q\). The first examples in each orientation are:
\[
\begin{array}{c|c|c|c|c}
(A,B,C)&q_A&q_B&q_C&g\\ \hline
(195,748,6336)&5&1&1&65\\
(187,1020,1584)&1&5&1&1\\
(117,44,240)&1&1&5&39
\end{array}
\]
These are Euler bricks, not perfect cuboids. The census is a regression of the gcd structure, not evidence that any has an integer space diagonal.

## 8. Literature and novelty audit

The divisor parameterization itself is not new:
- Solovyov's 17 November 2026 manuscript AX-136694 writes each common-odd-leg triangle using \(f_i=Z_i-X_i\), with \(f_i\mid A^2\). Under the product-only definitions, these are exactly \(x,y,z\).
- yachi's external Lean file DivisorForm.lean already records the three factorizations \(A^2=(E-B)(E+B)=(F-C)(F+C)=(D-G)(D+G)\).
- Peschmann's master-tuple paper already supplies \(A=guv\), the coprimality of \(u,v\), and the split \(g=g_+g_-\).
- Roberts' classical argument already proves that every prime divisor of \(D\) is \(1\bmod4\).

A further literature check of yachi's current Lean project (main commit \`fa9f1abf44db835b54667120a3c545a7eb2c30e7\`) found a highly relevant new formalized layer:
- \`BeauvilleLambda.lean\` proves that \(uveq_Aq_Bq_C\) is never \(2^k m^2\).
- \`BeauvilleCharacters.lean\` proves that each of
  \[
  uvq_Bq_C,\qquad ueq_Aq_B,\qquad veq_Aq_C
  \]
  is never \(2^k m^2\). These are the three pairwise products of the Beauville square classes \(\mu_1,\mu_2,\mu_3\), so the \(\mu_i\) are pairwise distinct.
- \`CongruentCharacters.lean\` realizes the corresponding three square classes as congruent numbers and proves local exclusions for classes \(p\,m^2\) with \(p\equiv3\bmod8\), and \(2p\,m^2\) with \(p\equiv5\bmod8\).
- \`EdgeTwoPrimes.lean\` proves that every edge has at least three distinct prime factors, every edge has at least two odd prime factors, and the odd edge has at least three distinct odd prime factors.

The six gcd atoms \(u,v,e,q_A,q_B,q_C\) are pairwise coprime, so each of the three four-factor products above is a disjoint union of prime supports. Since each product is not \(2^k\) times a square, each of the three subsets
\[
\{u,v,q_B,q_C\},\quad \{u,e,q_A,q_B\},\quad
\{v,e,q_A,q_C\}
\]
must contain at least one atom with nontrivial odd squarefree part. Every atom occurs in exactly two subsets; therefore at least two distinct gcd atoms must have nontrivial odd squarefree part. If exactly two do, they cannot both come from the same pair-intersection \(\{u,q_B\}\), \(\{v,q_C\}\), or \(\{e,q_A\}\).

In square-class notation, put
\[
\nu_1=[uvq_Bq_C],\qquad
\nu_2=[ueq_Aq_B],\qquad
\nu_3=[veq_Aq_C]\quad\in\mathbb Q^\*/\mathbb Q^{\*2}.
\]
Their product is the identity class:
\[
\nu_1\nu_2\nu_3=[(uveq_Aq_Bq_C)^2]=1.
\]
The external Lean theorems prove that each \(\nu_i\) is nontrivial and that they are pairwise distinct. Hence they are exactly the three nonzero elements of a two-dimensional \(\mathbb F_2\)-subspace of \(\mathbb Q^\*/\mathbb Q^{\*2}\). All three are congruent-number classes and obey the cited local exclusions. This is a particularly clean "triangle of congruent-number twists" attached to a hypothetical cuboid.

The separate edge-prime theorem says \(\omega(A),\omega(B),\omega(C)\ge3\), every edge has at least two odd prime factors, and the odd edge (A) has at least three distinct odd prime factors, where \(\omega\) counts distinct prime divisors. The incidence products \(uvq_A\mid A\), \(veq_B\mid B\), \(ueq_C\mid C\) identify three pairwise-coprime gcd atoms already sitting in each edge. If one of these three atoms is trivial, the residual edge factor must supply enough additional prime support to reach three distinct primes.

This gives a concrete bridge from the cross-gcd trident to the Beauville character classes and to the congruent-number route. The formal Lean source was inspected at the stated commit; I did not run its full Lake build, so the external formalization is recorded as source-inspected, not independently rebuilt.

I found no statement of the complementary-gcd trident, the \(q_A\mid g\), \(q_B,q_C\perp g\) allocation, or the resulting one-partial-coordinate principle in those sources or in the repository's prior canonical notes. This is a new synthesis of their structures; it is not a claim that the elementary lemma has been independently certified as globally novel.

The Solovyov manuscript also contains a separate algebraic proof gap. Its line 159 asserts
\[
f_2^2(f_2^2-f_1^2)>f_1^2f_2^2,
\]
which is equivalent to \(f_2^2>2f_1^2\), the opposite of its own previously proved bound \(f_2/f_1<\sqrt2\). Thus its claimed universal sign \(Z<0\), and the resulting selection of only the minus quadratic root, are not established. For example
\[
(f_1,f_2,f_3)=(81,99,121)
\]
has \(f_1<f_2<f_3\), \(f_2/f_1<\sqrt2\), and a square radicand, but
\[
Z=f_1^2f_2^2+f_1^2f_3^2-f_2^2f_3^2=16{,}867{,}521>0.
\]
The original quadratic equation (before discarding one sign) remains valid. The manuscript's separate geometric-progression exclusion can be repaired by proving its denominator nonzero directly; it does not need the false sign assertion.

A second proof gap affects its claimed complete-splitting branch exclusion. With the manuscript's own substitution
\[
X=z^2,\qquad Y=z(x_2^2-x_1^2)/2,\qquad
u=x_1x_2,\qquad x_1^2+x_2^2=2z^2,
\]
direct expansion gives
\[
Y^2=X^3-u^2X,
\]
not \(X^3-X\). The fixed curve \(E_1:y^2=X^3-X\) would require \(u^2=1\), but the manuscript has \(x_1,x_2>1\), hence \(u>1\). Its "complete splitting" conditions do not imply \(u=1\). The correct curve is the variable congruent-number curve \(E_u:y^2=X^3-u^2X\), whose rational points are not excluded by the cited rank-zero fact for \(E_1\). Thus Theorem 4's stated elliptic-curve contradiction is not established as written.


The bounds \(f_1>1\) and \(f_2/f_1<\sqrt2\) are already consequences of the product-only inequalities in the repository: \(z>1\) and \(y^2<2z^2\) follow from \(Q>0\) and \(x>y>z\). Its geometric-progression exclusion \(f_2^2\ne f_1f_3\) is the existing \(y^2\ne xz\) condition. The manuscript's 2-adic parity condition is likewise the valuation of the existing square identity \(R=\kappa^2\).

## 9. Research consequence

The next E1 analysis should not treat the three primitive E1 pairs as unrelated. It should carry the trident
\[
(q_A,q_B,q_C),\qquad
q_A\mid g,\quad q_Bq_C\perp g,\quad
\gcd(q_i,q_j)=1
\]
through the signed \(g_+g_-\) split and the product-only support factors. At each prime dividing the odd edge, the one-partial-coordinate rule determines which of \(x,y,z\) can carry a non-extremal valuation.

This is the new structural constraint established here. It does not prove E1 or nonexistence, but it replaces several independent-looking gcd and valuation cases with one coordinated prime-support architecture.


## Cross-program links (second-generation)

Cross-program links: read with ATOM_VISIBILITY_MATRIX_2026-12-09.md for the F2 selector completion; E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md for the unique-5-atom pullback; DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md for the three K_i characters; and PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md for the corrected x,y,z support. The still-open map to TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md is atom -> half-angle index/sign, not merely a count of six objects.


## M-38 torsion-sign character crosslink

For odd p|q_A, the unique signed gcd factor among d_{++},d_{--},d_{+-},d_{-+} containing p determines rho_1: signs are (+,+,−,−) in that order. The perfect-cuboid exclusion of d_{--} still leaves both signs. Two positive Master-Hits verify both surviving channels with identical h valuation (2,1,1). See `QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md`.
