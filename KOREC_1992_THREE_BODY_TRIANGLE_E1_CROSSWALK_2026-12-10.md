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

## 2. Identification of Korec's three triangles with the physical (q_A,q_B,q_C) triangles

The three body-diagonal triangles in the repository are
\[
(G,A,D),\qquad(F,B,D),\qquad(E,C,D),
\]
with hypotenuse (D). Their leg gcds are exactly
\[
q_A=\gcd(G,A),\quad q_B=\gcd(F,B),\quad q_C=\gcd(E,C).
\]
These are the three physical atoms incident to the space-diagonal vertex in the original K4.

For a fixed prime (q\mid D), the rational Gaussian factor (q+0i) can be extracted from the Gaussian integer of a body-diagonal triangle exactly when (q) divides both of that triangle's legs. Indeed,
\[
q\mid x,\ q\mid y
\quad\Longleftrightarrow\quad
q\mid(x+iy)
\quad\Longleftrightarrow\quad
x+iy=q\,\beta\quad(\beta\in\mathbb Z[i]).
\]
In Korec's factorization this is precisely the trivial (q^2=q^2+0^2) allocation, (k_i=0). If (q) does not divide both legs, the (q)-factor cannot be rational and the selected (q^2)-block is one of the two conjugate nontrivial allocations (k_i=1,2).

Consequently, after matching the order of Korec's three body triangles with ((G,A,D),(F,B,D),(E,C,D)), the repository's atoms give the exact interpretation:
\[
\boxed{
\begin{aligned}
q\mid q_A&\iff q\text{ is common to both legs of }(G,A,D),\
q\mid q_B&\iff q\text{ is common to both legs of }(F,B,D),\
q\mid q_C&\iff q\text{ is common to both legs of }(E,C,D).
\end{aligned}}
\]
Equivalently, the (k_i=0) state is the rational-prime allocation corresponding to the appropriate (q_i)-content; (k_i=1,2) are the two conjugate allocations after the common-leg content is absent. This identifies what the three physical diagonal atoms mean in Korec's three-way prime-allocation language.

The six-atom theorem adds facts not supplied by this local allocation alone:
- (q_A,q_B,q_C) are pairwise coprime;
- every prime in any (q_i) is (1\bmod4);
- the three (q_i) are exact normalizers of the three primitive body-diagonal Gaussian integers;
- (q_Aq_Bq_C\mid D).

In the all-odd rank-two Kummer-T branch, M-25 further says that a prime (p\mid N\) supported on (D) cannot be D-only. Hence, if (p\mid D\) in that branch, it lies in one of (q_A,q_B,q_C), and M-25 identifies the unique nonunit (t_i) by that atom. This makes the selected (q_i) and the selected torsion index agree. It is a branch-specific strengthening of the support classification, not a theorem of Korec.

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

Korec's Theorems 3.1–3.3 directly anticipate the **simultaneous prime-by-prime factorization and compatibility of the last three**. Therefore M-50 must not present the idea of coordinating three body-diagonal Gaussian representations, or the existence of a shared compatibility relation among their local Gaussian allocations, as new.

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

## 4. Comparison with M-51: Korec's compatibility equation is a candidate tool for the missing residual relation

For (p\mid q_B), M-51 gives
\[
\lambda_p=\rho_2(p)\,\theta_B(p)\,\overline{K/T},
\qquad
\theta_B=\overline{(F/p^h)/(B/p^h)}.
\]
For (p\mid q_C),
\[
\lambda_p=\rho_3(p)\,\theta_C(p)\,\overline{K/T},
\qquad
\theta_C=\overline{(E/p^h)/(C/p^h)}.
\]
M-54 shows both residual selectors equal the same physical ratio \(\overline{EF/BC}\) on their equal-valuation strata. M-52 supplies a 13-adic countermodel to the tempting but false shortcut \(\lambda_p=\rho_i\).

The factors \(\theta_B,\theta_C\) are precisely normalized leg-orientation data from the body-diagonal Gaussian integers \((F+iB)/q_B\) and \((E+iC)/q_C\). Korec's (a_i,b_i) parameters in Theorem 3.1 encode the complementary (n)-parts of these three body-triangle Gaussian factorizations, while (k_i) records the selected (q^2)-allocation. His Theorem 3.2 is not a new source of compatibility: it is exactly the face equation B²+C²=G². Only Theorem 3.1's simultaneous Gaussian parameterization remains potentially useful for a finer parameter-level analysis.

The exact physical indexing is
\[
(x_1,y_1)=(B,F),\quad(x_2,y_2)=(C,E),\quad(x_3,y_3)=(A,G),
\]
because Korec's defining equations are
\[
x_1^2+x_2^2=y_3^2,\quad
x_1^2+x_3^2=y_2^2,\quad
x_2^2+x_3^2=y_1^2,\quad
x_i^2+y_i^2=z^2.
\]
Thus k_1=0 corresponds to q_B, k_2=0 to q_C, and k_3=0 to q_A. On a selected rational q-block, Theorem 3.1 gives
\[
\boxed{
\theta_B=F/B=a_1/(4b_1)\ (k_1=0),\qquad
\theta_C=E/C=a_2/(4b_2)\ (k_2=0),\qquad
\theta_A=G/A=4b_3/a_3\ (k_3=0),
}
\]
with common p-adic valuations removed before reduction. For the nonselected i=1,2 coordinates, the exact slopes are
\[
\frac{y_i}{x_i}=
\begin{cases}
\dfrac{|a_i u+16b_i v|}{4|b_i u-a_i v|},&k_i=1,\\[4pt]
\dfrac{|a_i u-16b_i v|}{4|b_i u+a_i v|},&k_i=2.
\end{cases}
\]
For i=3 the orientation is reversed in the displayed theorem formulas:
\[
\frac{y_3}{x_3}=
\begin{cases}
\dfrac{4|b_3u-a_3v|}{|a_3u+16b_3v|},&k_3=1,\\[4pt]
\dfrac{4|b_3u+a_3v|}{|a_3u-16b_3v|},&k_3=2.
\end{cases}
\]

### What Theorem 3.2 actually says

Theorem 3.2 defines
\[
Q_i=
\begin{cases}
b_i^2(u^2+16v^2),&k_i=0,\\
(b_i u-a_i v)^2,&k_i=1,\\
(b_i u+a_i v)^2,&k_i=2.
\end{cases}
\]
But by the explicit formulas of Theorem 3.1, these are not three independent body-slope constraints:
\[
Q_1=(x_1/4)^2,\qquad Q_2=(x_2/4)^2,\qquad Q_3=(y_3/4)^2.
\]
Therefore its equation
\[
Q_1+Q_2-Q_3=0
\]
is exactly
\[
x_1^2+x_2^2=y_3^2,
\]
which under the physical identification is simply
\[
\boxed{B^2+C^2=G^2.}
\]
That is already one of the cuboid's defining face-diagonal equations. The proof on p. 570 of Korec's paper explicitly starts from this equation (3.2.5) and obtains the parameter form by substitution. Thus Theorem 3.2 supplies no additional independent restriction on the residual selector \(\lambda_p\).

For q_B and q_C, M-54 remains
\[
\lambda_p=\theta_B\theta_C.
\]
Korec's Theorem 3.1 expresses the selected factor as a_i/(4b_i) and the other slope by the formulas above, but Theorem 3.2 merely restates the face triangle B²+C²=G². It does not eliminate the factor coordinates to give a new lambda-only congruence or sign rule. The earlier proposed elimination target based on Theorem 3.2 is therefore closed: it is a reformulation of an existing cuboid identity, not a new obstruction.

This does not invalidate the usefulness of Korec's Theorem 3.1 as a parameterization of the three body-diagonal Gaussian factorizations. It does invalidate the claim that Theorem 3.2 contributes a new three-body compatibility law beyond the original cuboid equations.

## 5. Other Korec antecedents relevant to M-75/M-79

- Lemma 2.1: every prime divisor of the primitive body diagonal is (1\bmod4). This is direct prior art for split-prime support of (D), but does not classify the six physical atoms.
- Lemma 2.2: Gaussian factor allocation in a right-triangle representation (n^2q^2=x^2+y^2). This is prior art for allocating the square of a selected prime between conjugate Gaussian factors.
- Theorem 3.1: simultaneous parameterization of the three body-diagonal right triangles. Theorem 3.2: parameterized form of the already-known face equation x_1^2+x_2^2=y_3^2, not an additional compatibility condition. Theorem 3.3: modular/valuation consequences of that equation.
- Theorem 5.1: (D) is neither a prime power nor a product of two primes. This is a global restriction on the prime-factor count of (D), but not a local q-atom normalizer theorem.
- Korec 1983's auxiliary-variable p-adic sieve is separate: do not merge its variables with the six atoms or with the 1992 Gaussian (n,q) decomposition.

## 6. Precise next proof target

Theorem 3.2 is now fully translated and found tautological relative to the cuboid equations. The remaining possible use of Korec is to compare Theorem 3.1's explicit Gaussian factor parameters with M-51, without treating Theorem 3.2 as an extra constraint:

1. Fix an odd prime (p\mid D), write (D=np), and apply Korec's three Gaussian factorizations to ((G+iA),(F+iB),(E+iC)).
2. Identify the rational (p)-allocation (k_i=0) with the corresponding physical (q_i)-content, and retain the two conjugate states (k_j\in\{1,2\}) on the other body triangles.
3. Express the (n)-parts (a_i+4b_i i) in terms of the primitive normalized body-triangle Gaussian integers and the residual (p)-adic unit data.
4. Substitute the master tuple and the exact gcds (gq_A,gq_B,gq_C).
5. Rewrite Korec's quadratic compatibility equation in terms of the M-51 factors \(\theta_B,\theta_C,K/T\), and determine whether it implies a relation on \(\lambda_p=EF/BC\) stronger than M-54's \(\lambda_p^2-1=\delta_p^2\).

The first obstacle is bookkeeping: Korec's (n)-part is not simply the primitive body-triangle Gaussian integer when (p)-adic common content is present. The prime-power allocation and normalization must be tracked before any residue comparison. A successful translation would be a genuine new synthesis; a failed translation would still establish exactly why Korec's local compatibility does not settle M-51.

## 7. Primary-source access and limitations

The primary PDF was read at the relevant portions:
- pp. 566–567: Lemmas 2.1–2.3, Gaussian factorization and the three representations of a split prime square;
- pp. 569–570: Theorems 3.1 and 3.2, the three body-triangle decompositions and their common quadratic relation;
- pp. 570–571: Theorem 3.3, congruence and valuation consequences;
- p. 579: Theorem 5.1, exclusion of prime-power and two-prime body diagonals.

The paper says its main lower bounds rely on computer computation and does not provide the full program source in the article. The structural lemmas and Theorems 3.1–3.3 are mathematical theorems, distinct from the finite computations proving numerical lower bounds. The theorem's parameter labels should be treated as existential factorization data; do not claim a canonical unique (k_i)-vector without proving uniqueness under the relevant prime-power hypotheses.
