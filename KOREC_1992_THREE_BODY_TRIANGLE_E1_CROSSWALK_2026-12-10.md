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

The factors \(\theta_B,\theta_C\) are precisely normalized leg-orientation data from the body-diagonal Gaussian integers \((F+iB)/q_B\) and \((E+iC)/q_C\). Korec's (a_i,b_i) parameters in Theorem 3.1 encode the complementary (n)-parts of these three body-triangle Gaussian factorizations, while (k_i) records the selected (q^2)-allocation. His Theorem 3.2's relation is therefore a plausible source of a nontrivial compatibility among the three body-triangle orientations, and should be translated into the M-51 variables before declaring the residual λ problem wholly open.

There is an exact identification on the selected q_i stratum. Match Korec's even-first, odd-second leg convention with
\[
(x_1,y_1)=(G,A),\quad(x_2,y_2)=(B,F),\quad(x_3,y_3)=(C,E).
\]
If p=q divides both legs of the i-th triangle, choose the rational q-block, so k_i=0 and
\[
x_i+i y_i=q(a_i+4b_i i).
\]
If p divides the corresponding physical atom to exponent h, the n-part can retain the remaining common p^{h-1}; after removing that common valuation, its coordinate ratio is unchanged. Therefore the repository's normalized body-triangle slopes are exactly
\[
\boxed{
\theta_A=\overline{A/G}=\overline{4b_1/a_1},\quad
\theta_B=\overline{F/B}=\overline{4b_2/a_2},\quad
\theta_C=\overline{E/C}=\overline{4b_3/a_3}.
}
\]
Here each ratio is interpreted after removing the common p-adic valuation. In particular, on the equal-valuation strata of M-51,
\[
\lambda_p=\rho_2(p)\,\overline{4b_2/a_2}\,\overline{K/T}
\quad(p\mid q_B),
\]
\[
\lambda_p=\rho_3(p)\,\overline{4b_3/a_3}\,\overline{K/T}
\quad(p\mid q_C).
\]
Since M-51 also has K/T=A/G, the q_B and q_C residual selectors are now expressed using Korec's n-part coordinates, the two face-orientation characters, and the common body-diagonal factor. This is an exact substitution, not an analogy.

The remaining issue is that Korec's Theorem 3.2 couples all three pairs (a_i,b_i) and the three k_i through
\[
\alpha u^2+2\beta uv+\gamma v^2=0,
\]
where the coefficients depend on the k_i and a_i,b_i. The theorem therefore supplies a concrete equation involving the body-triangle slopes, but it does not by itself state a formula for the face character rho_2 or rho_3. The next step is to substitute the explicit Theorem 3.1 formulas for the other two triangles into this relation and combine it with the face-triangle identities that define rho_2,rho_3. The k_i=1,2 labels are still not equal to the torsion signs; the common quadratic relation must be transformed, not relabelled.

This is now a formula-level translation task: express Korec's Theorem 3.2 in the variables (theta_A,theta_B,theta_C,rho_2,rho_3,K/T), then test whether it strengthens M-54's product-diagonal relation for lambda_p.

## 5. Other Korec antecedents relevant to M-75/M-79

- Lemma 2.1: every prime divisor of the primitive body diagonal is (1\bmod4). This is direct prior art for split-prime support of (D), but does not classify the six physical atoms.
- Lemma 2.2: Gaussian factor allocation in a right-triangle representation (n^2q^2=x^2+y^2). This is prior art for allocating the square of a selected prime between conjugate Gaussian factors.
- Theorems 3.1–3.3: simultaneous three-body-triangle allocation and compatibility, as detailed above.
- Theorem 5.1: (D) is neither a prime power nor a product of two primes. This is a global restriction on the prime-factor count of (D), but not a local q-atom normalizer theorem.
- Korec 1983's auxiliary-variable p-adic sieve is separate: do not merge its variables with the six atoms or with the 1992 Gaussian (n,q) decomposition.

## 6. Precise next proof target

Translate Korec's Theorem 3.2 into the M-50/M-51 coordinate system:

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
