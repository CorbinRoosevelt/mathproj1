# Direct crosswalk: Korec's three body-diagonal Gaussian allocations and the six-atom/E1 network

**Date:** 2026-12-10  
**Primary source:** Ivan Korec, “Lower Bounds for Perfect Rational Cuboids,” *Mathematica Slovaca* 42(5) (1992), 565–582, especially Lemma 2.2 and Theorems 3.1–3.3. Full primary PDF: https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf  
**Scope:** formula-level comparison with M-50, M-51, M-35, M-49, and the physical six-atom decomposition. This is a literature crosswalk and a new research target, not a completed obstruction.

## 1. Korec's exact local construction

Korec assumes a primitive perfect cuboid with body diagonal (z=nq), where (q) is a prime divisor of (z). Lemma 2.1 proves (q\equiv1\pmod4). Lemma 2.2 starts from
\[
n^2q^2=x^2+y^2
\]
and factors (x+iy) in \(\mathbb Z[i]\). It partitions the Gaussian prime factors into an (n)-part and a (q)-part:
\[
x+iy=(a+bi)(u+wi),\qquad
n^2=a^2+b^2,\quad q^2=u^2+w^2.
\]
The parity normalization in the paper gives (b,w\) divisible by 4, and explicit bilinear formulas recover (x,y).

Because (q\) is split in \(\mathbb Z[i]\), its square has exactly the three relevant representations (up to the stated signs and coordinate convention):
\[
q^2=q^2+0^2,\qquad q^2=u^2+(4v)^2,\qquad q^2=u^2+(4v)^2
\]
with the last two corresponding to the two conjugate allocations (the paper keeps the sign of (v), so these are distinct oriented cases). Korec labels these alternatives by (k_i\in\{0,1,2\}).

Theorem 3.1 applies Lemma 2.2 to each of the **three body-diagonal right triangles**. It obtains three sets of parameters (a_i,b_i,k_i), with the same (q)-representation data (u,v), and writes all three Gaussian factorizations explicitly. Theorem 3.2 then combines the three sets into coefficients
\[
\alpha=\alpha_1+\alpha_2-\alpha_3,\quad
\beta=\beta_1+\beta_2-\beta_3,\quad
\gamma=\gamma_1+\gamma_2-\gamma_3
\]
(depending on (a_i,b_i,k_i)) and proves the common compatibility equation
\[
\boxed{\alpha u^2+2\beta uv+\gamma v^2=0.}
\]
Theorem 3.3 extracts congruence and valuation restrictions from this relation. Thus Korec already has a simultaneous three-triangle Gaussian prime-allocation scheme with a shared local orientation state and a nontrivial compatibility equation. This is more specific prior art than merely “Gaussian factorization is known.”

**Important qualification:** Korec's (k_i) are allocation labels for the selected (q^2)-factor in a Gaussian factorization. They are not, without a further normalization argument, the repository's torsion signs \(\rho_i\), E1 residual selector \(\lambda_p\), or the signs of the six half-Kummer coordinates.

## 2. Correct physical indexing of Korec's three triangles

The cuboid equations in the repository are
\[
A^2+B^2=E^2,\quad A^2+C^2=F^2,\quad B^2+C^2=G^2,
\]
\[
B^2+F^2=D^2,\quad C^2+E^2=D^2,\quad A^2+G^2=D^2.
\]
Korec writes
\[
x_1^2+x_2^2=y_3^2,\quad
x_1^2+x_3^2=y_2^2,\quad
x_2^2+x_3^2=y_1^2,quad
x_i^2+y_i^2=z^2,
\]
with x_1,x_2 even, x_3 odd, y_1,y_2 odd, and y_3 even. The correct identification is
\[
\boxed{
(x_1,y_1)=(B,F),\quad
(x_2,y_2)=(C,E),\quad
(x_3,y_3)=(A,G),\quad z=D.
}
\]
Thus Korec's three hypotenuse-z triangles are exactly the physical q_B, q_C, q_A triangles, in that order. The rational q-block k_i=0 corresponds respectively to
\[
\boxed{k_1=0\leftrightarrow q_B,\quad
k_2=0\leftrightarrow q_C,\quad
k_3=0\leftrightarrow q_A.}
\]
The repository's Gaussian coordinates may be written (F+iB)/q_B, (E+iC)/q_C, (G+iA)/q_A; these differ from Korec's even-first x_i+i y_i by multiplication by i and conjugation, so the prime support is the same but the orientation must be tracked.

For a prime q dividing D, q divides both legs of the i-th Korec triangle precisely when the q Gaussian factor can be extracted as a rational factor q+0i. This is k_i=0. The other two states k_i=1,2 are the two conjugate q² allocations.
## 3. Comparison with M-50: what is prior art and what remains distinct

M-50's six Gaussian integers are
\[
\begin{aligned}
\alpha_v&=(A+iB)/v,&\alpha_u&=(A+iC)/u,&\alpha_e&=(B+iC)/e,\\
\alpha_{q_A}&=(G+iA)/q_A,&
\alpha_{q_B}&=(F+iB)/q_B,&
\alpha_{q_C}&=(E+iC)/q_C.
\end{aligned}
\]
The first three are the face triangles; the last three are the body-diagonal triangles.

Korec's Theorem 3.1 directly anticipates the **simultaneous Gaussian parameterization of the last three body-diagonal triangles** using a shared n,q and three allocation labels. Theorem 3.2 does not add an independent compatibility condition: it is the existing face equation B²+C²=G² written in those parameters. Therefore M-50 must not present simultaneous body-triangle Gaussian parameterization as new, but it may still study the exact six-atom normalization and cross-triangle/E1 interfaces.

What Korec does not provide in the form used by M-50:
1. the six pairwise-coprime physical normalizers (u,v,e,q_A,q_B,q_C) as one K4 incidence system across all six face/body triangles;
2. the exact master-tuple identities
   \[
   \gcd(W_1U_2,U_1V_2)=gq_C,\quad
   \gcd(W_2U_1,U_2V_1)=gq_B,\quad
   \gcd(T,U_1U_2)=gq_A;
   \]
3. the identification that all three body-diagonal Gaussian integers are representations of the same E1 norm (f_1=RL), with their three different physical normalizers;
4. the E1 common-content identity (H=\gcd(R,L)=q_Bq_C), and the disjoint signed channels (G_+,G_-\);
5. the physical six-atom-to-genus-five Kummer and torsion-index crosswalk.

Thus the correct novelty boundary is not “three Gaussian representations” but the **exact six-atom/master/E1 normalization dictionary and its coupling to the Kummer and torsion data**.

## 4. Comparison with M-51: exact parameterization, no extra lambda constraint

On the equal-valuation q_B and q_C strata, M-51 gives
\[
\lambda_p=\rho_2\theta_B(K/T),\qquad
\lambda_p=\rho_3\theta_C(K/T),
\]
while M-54 gives the common physical identity
\[
\lambda_p=\theta_B\theta_C=\overline{EF/BC}.
\]
The physical body-triangle slopes are
\[
\theta_B=F/B,\quad\theta_C=E/C,\quad\theta_A=G/A.
\]

Korec's correct indexed correspondence is
\[
(x_1,y_1)=(B,F),\quad(x_2,y_2)=(C,E),\quad(x_3,y_3)=(A,G),
\]
where x_i^2+y_i^2=D^2. The q_B, q_C, q_A rational common-leg states are k_1=0,k_2=0,k_3=0, respectively. In those selected states, Theorem 3.1 gives
\[
\theta_B=a_1/(4b_1),\quad
\theta_C=a_2/(4b_2),\quad
\theta_A=G/A=4b_3/a_3.
\]
For i=1,2 and k_i=1,2, the other slope formulae are
\[
\frac{y_i}{x_i}=
\begin{cases}
\dfrac{|a_i u+16b_i v|}{4|b_i u-a_i v|},&k_i=1,\\[4pt]
\dfrac{|a_i u-16b_i v|}{4|b_i u+a_i v|},&k_i=2.
\end{cases}
\]
The i=3 formula is reversed because Korec writes y_3/4 and x_3 in the opposite positions:
\[
\frac{y_3}{x_3}=
\begin{cases}
\dfrac{4|b_3u-a_3v|}{|a_3u+16b_3v|},&k_3=1,\\[4pt]
\dfrac{4|b_3u+a_3v|}{|a_3u-16b_3v|},&k_3=2.
\end{cases}
\]

This makes the q_B/q_C residual selector explicit in Korec's parameters:
\[
\lambda_p=\frac{a_1}{4b_1}\,
\frac{|a_2u\pm16b_2v|}{4|b_2u\mp a_2v|}
\quad (k_1=0,\ k_2\in\{1,2\}),
\]
with the signs paired according to k_2, and the symmetric expression when k_2=0. This is a parameter expression for the already-known physical ratio, not a new restriction.

The decisive point is Theorem 3.2. It defines
\[
Q_i=
\begin{cases}
b_i^2(u^2+16v^2),&k_i=0,\\
(b_i u-a_i v)^2,&k_i=1,\\
(b_i u+a_i v)^2,&k_i=2,
\end{cases}
\]
and Theorem 3.1 gives
\[
Q_1=(x_1/4)^2,\quad Q_2=(x_2/4)^2,\quad Q_3=(y_3/4)^2.
\]
Therefore Q_1+Q_2−Q_3=0 is exactly
\[
x_1^2+x_2^2=y_3^2
\quad\Longleftrightarrow\quad
\boxed{B^2+C^2=G^2.}
\]
Korec's proof explicitly starts from this face equation as (3.2.5) and derives the parameter identity by substitution. It is not a new three-body compatibility law. Consequently Theorem 3.2 cannot eliminate the Korec factor coordinates to yield an independent lambda-only congruence or side-selection rule.

Theorem 3.1 remains relevant prior art for simultaneous Gaussian parameterization of all three body-diagonal triangles with common n,q. But its parameters are simply coordinates for the existing six Pythagorean equations. M-52's 13-adic model already shows that those six local equations do not force lambda_p=rho_i or lambda_p in {+1,-1}. Any global strengthening must use integral positivity, gcd, parity, or height information not captured by the local face equation.
## 5. Other Korec antecedents relevant to M-75/M-79

- Lemma 2.1: every prime divisor of the primitive body diagonal is (1\bmod4). This is direct prior art for split-prime support of (D), but does not classify the six physical atoms.
- Lemma 2.2: Gaussian factor allocation in a right-triangle representation (n^2q^2=x^2+y^2). This is prior art for allocating the square of a selected prime between conjugate Gaussian factors.
- Theorem 3.1: simultaneous parameterization of the three body-diagonal right triangles. Theorem 3.2: parameterized form of the already-known face equation x_1^2+x_2^2=y_3^2, not an additional compatibility condition. Theorem 3.3: modular/valuation consequences of that equation.
- Theorem 5.1: (D) is neither a prime power nor a product of two primes. This is a global restriction on the prime-factor count of (D), but not a local q-atom normalizer theorem.
- Korec 1983's auxiliary-variable p-adic sieve is separate: do not merge its variables with the six atoms or with the 1992 Gaussian (n,q) decomposition.

## 6. Result of the attempted elimination and the next genuine target

The proposed elimination using Theorem 3.2 is complete and yields no new condition:
[
Q_1+Q_2-Q_3=0
iff B^2+C^2=G^2.
]
It is therefore closed as a source of an independent residual-selector restriction.

The remaining possible use of Korec is Theorem 3.1's simultaneous parameterization itself. To get beyond the local cuboid equations, one would need to use the fact that the three parameter pairs share the same integer n and the selected prime q, together with the global conditions:
1. (a_i) odd and (b_i) even, with (a_i^2+16b_i^2=n^2);
2. (u^2+16v^2=q^2), with q prime and u,v from the unique representation of q;
3. all three body-triangle formulas in Theorem 3.1 simultaneously, not just their reductions modulo q;
4. the primitive gcd and positivity constraints on the physical edges and their six atom normalizers.

A useful next question is whether those integral conditions, when combined with M-51/M-54, can constrain the *valuation lifts* of (	heta_B,	heta_C) or the exponent split in (R,L). This is a global integral problem. The local residue equation (Q_1+Q_2-Q_3=0) itself has already been accounted for by the face triangle and should not be counted as additional evidence.

A particularly concrete route is to compare the three Gaussian factors from Theorem 3.1 with the normalized master Gaussian integers
[
(B+iF)/q_B,quad(C+iE)/q_C,quad(A+iG)/q_A
]
using the correct leg order and exact q_i powers. Track the n-part at every prime dividing n, not just the selected q. The target is a prime-by-prime identity for the normalized conjugate valuations that can be combined with (H=gcd(R,L)=q_Bq_C). No such identity or contradiction has yet been proved.
## 7. Primary-source access and limitations

The primary PDF was read at the relevant portions:
- pp. 566–567: Lemmas 2.1–2.3, Gaussian factorization and the three representations of a split prime square;
- pp. 569–570: Theorems 3.1 and 3.2, the three body-triangle decompositions and their common quadratic relation;
- pp. 570–571: Theorem 3.3, congruence and valuation consequences;
- p. 579: Theorem 5.1, exclusion of prime-power and two-prime body diagonals.

The paper says its main lower bounds rely on computer computation and does not provide the full program source in the article. The structural lemmas and Theorems 3.1–3.3 are mathematical theorems, distinct from the finite computations proving numerical lower bounds. The theorem's parameter labels should be treated as existential factorization data; do not claim a canonical unique (k_i)-vector without proving uniqueness under the relevant prime-power hypotheses.


## M-82 residual-parity boundary

Korec's Theorem 3.2 remains exactly the face equation B^2+C^2=G^2 and does not determine lambda_p. A separate physical product-diagonal valuation argument now proves that q_B/q_C residual E1 exponents are automatically even (and vanish for q_B/q_C primes in N in the all-odd T branch). This is M-82, not a consequence of Korec's k_i allocation. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.

## Third-wave common-hypotenuse literature crosslink

The AMRAL 2026 body-diagonal paper independently reworks the common-hypotenuse Gaussian allocation picture and extends its case analysis to (g=p^2q). This confirms that the 3-body Gaussian allocation and conjugate-state distinctions are established prior art; its 22 open orbits are a finite unresolved frontier, not an exclusion. Its 2-adic seven-state lemma may be translated into the repository's (q_A,q_B,q_C) primitive normalizations, but no such exact translation is yet proved. See THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md.


## Korec Theorem 5.1 composed with the physical atom equality case (M-95)

Korec's Theorem 5.1 (p. 579) excludes a prime-power body diagonal. M-94 proves that the equality case omega(N_odd)=4 would force D=p_D^d. Thus Korec's prior-art theorem eliminates the entire four-prime boundary once M-80's edge-prime incidence input is assumed, giving M-95: omega(N_odd)>=5. This is a new repository cross-source deduction, not a new Korec theorem. See FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md.


## Korec Theorem 5.1 composed with the physical atom equality case (M-95)

Korec's Theorem 5.1 (p. 579) excludes a prime-power body diagonal. M-94 proves that the equality case omega(N_odd)=4 would force D=p_D^d. Thus Korec's prior-art theorem eliminates the entire four-prime boundary once M-80's edge-prime incidence input is assumed, giving M-95: omega(N_odd)>=5. This is a new repository cross-source deduction, not a new Korec theorem. See FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md.
