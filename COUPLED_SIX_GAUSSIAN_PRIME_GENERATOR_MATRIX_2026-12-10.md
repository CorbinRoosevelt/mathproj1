# Coupled six-triangle Gaussian prime generator matrix

**Date:** 2026-12-10  
**Status:** exact local factorization and orientation-character crosswalk within the primitive six-triangle network. The matrix is a generator for the six Gaussian-prime exponent pairs; the shared-side gluing remains nonlinear in those exponents. This is a refinement inside M-78/M-79, not a new global obstruction.

## 1. The six normalized Gaussian integers

Use
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,
\]
\[
D^2=A^2+G^2=B^2+F^2=C^2+E^2,
\]
and the six pairwise-coprime leg gcds
\[
v=(A,B),\quad u=(A,C),\quad e=(B,C),\quad
q_A=(G,A),\quad q_B=(F,B),\quad q_C=(E,C).
\]
The primitive Gaussian integers are
\[
\alpha_v=(A+iB)/v,\quad \alpha_u=(A+iC)/u,\quad
\alpha_e=(B+iC)/e,
\]
\[
\alpha_A=(G+iA)/q_A,\quad
\alpha_B=(F+iB)/q_B,\quad
\alpha_C=(E+iC)/q_C.
\]
Their hypotenutes are respectively
\[
H_v=E/v,\ H_u=F/u,\ H_e=G/e,\ 
H_A=D/q_A,\ H_B=D/q_B,\ H_C=D/q_C.
\]
Each \(\alpha_j\) is primitive and \(N(\alpha_j)=H_j^2\).

## 2. The exponent generator matrix

Fix an odd rational prime \(p\equiv1\pmod4\), choose \(p=\pi\bar\pi\), and write
\[
w_p=(v_p(E),v_p(F),v_p(G),v_p(D),
v_p(v),v_p(u),v_p(e),v_p(q_A),v_p(q_B),v_p(q_C))^T.
\]
The six normalized hypotenuse valuations are the linear image
\[
h_p=H w_p,\qquad
H=\begin{pmatrix}
1&0&0&0&-1&0&0&0&0&0\\
0&1&0&0&0&-1&0&0&0&0\\
0&0&1&0&0&0&-1&0&0&0\\
0&0&0&1&0&0&0&-1&0&0\\
0&0&0&1&0&0&0&0&-1&0\\
0&0&0&1&0&0&0&0&0&-1
\end{pmatrix}.
\]
Thus
\[
h_p=(v_p(H_v),v_p(H_u),v_p(H_e),v_p(H_A),v_p(H_B),v_p(H_C))^T.
\]

**Primitive Gaussian orientation lemma.** For each \(j\), if \(h_{p,j}>0\), exactly one of \(\pi,\bar\pi\) divides \(\alpha_j\), and it occurs to exponent \(2h_{p,j}\). In particular
\[
v_\pi(\alpha_j)+v_{\bar\pi}(\alpha_j)=2h_{p,j},
\qquad
v_\pi(\alpha_j)v_{\bar\pi}(\alpha_j)=0.
\]
If \(h_{p,j}=0\), both exponents are zero.

Proof: \(N(\alpha_j)=H_j^2\), so the two exponents sum to \(2v_p(H_j)\). Primitivity gives \(\gcd(\alpha_j,\bar\alpha_j)\) no odd Gaussian prime factor: a common divisor over \(\pi\) would force \(p\) to divide both integer coordinates of the primitive leg pair. Hence the two conjugate prime factors cannot both occur. This is the standard UFD argument used in the single-triangle literature.

For an orientation vector \(s_p\in\{0,1\}^6\), with \(s_j=1\) meaning that \(\pi\) (rather than \(\bar\pi\)) divides \(\alpha_j\), the complete exponent vector is
\[
\boxed{
\begin{pmatrix}
v_\pi(\alpha_v)\\v_\pi(\alpha_u)\\v_\pi(\alpha_e)\\
v_\pi(\alpha_A)\\v_\pi(\alpha_B)\\v_\pi(\alpha_C)\\
v_{\bar\pi}(\alpha_v)\\v_{\bar\pi}(\alpha_u)\\v_{\bar\pi}(\alpha_e)\\
v_{\bar\pi}(\alpha_A)\\v_{\bar\pi}(\alpha_B)\\v_{\bar\pi}(\alpha_C)
\end{pmatrix}
=
2\begin{pmatrix}
\operatorname{diag}(s_p)\\
I-\operatorname{diag}(s_p)
\end{pmatrix}H w_p.}
\tag{G}
\]
This is the requested 12-coordinate generator matrix, parameterized by the six local orientation bits. It is exact for every odd split prime. The ramified prime \(2\) is excluded and must be handled by the existing quarter-character/2-adic layer. Inert primes \(p\equiv3\pmod4\) cannot divide any \(H_j\), since each \(\alpha_j\) is primitive.

The six \(h_{p,j}\) are nonnegative by divisibility of each physical hypotenuse by its leg gcd. Formula (G) records the prime exponents, not the unit multiplying the Gaussian integer.

## 3. Shared-side gluing: exact equations, not linear exponent equations

The six Gaussian integers are coupled by the following coordinate equalities:
\[
\begin{aligned}
A&=v\Re\alpha_v=u\Re\alpha_u=q_A\Im\alpha_A,\\
B&=v\Im\alpha_v=e\Re\alpha_e=q_B\Im\alpha_B,\\
C&=u\Im\alpha_u=e\Im\alpha_e=q_C\Im\alpha_C,\\
G&=e\sqrt{N(\alpha_e)}=q_A\Re\alpha_A,\\
F&=u\sqrt{N(\alpha_u)}=q_B\Re\alpha_B,\\
E&=v\sqrt{N(\alpha_v)}=q_C\Re\alpha_C,\\
D&=q_A\sqrt{N(\alpha_A)}
=q_B\sqrt{N(\alpha_B)}
=q_C\sqrt{N(\alpha_C)}.
\end{aligned}
\tag{S}
\]
These equations are the simultaneous shared-side/shared-hypotenuse system. They are not linear equations in the twelve Gaussian-prime exponents: real and imaginary coordinates are sums of conjugate Gaussian factors, and their p-adic valuations can exhibit cancellation. Therefore simply appending rows to (G) and treating side valuations as linear combinations of Gaussian exponents would be invalid. The correct object is the pair (G),(S), with residue/unit data retained wherever coordinate cancellation occurs.

## 4. A concrete orientation-character matrix on the diagonal-atom strata

Assume the all-odd rank-two Kummer-T branch, and let p be an odd prime of N supported on one of q_A,q_B,q_C. M-25 identifies the unique nonunit t_i from that atom, so the corresponding M-35 torsion character is defined. The following local identities are restricted to these branch-specific strata; the exponent generator (G) itself is branch-independent. The torsion signs have a clean expression in the body-triangle Gaussian orientations. Fix a square root \(\iota_p\in\mathbb F_p\) of \(-1\). Whenever \(p\mid H_j\), define the slope character
\[
\sigma_j(p)=\frac{x_j/y_j}{\iota_p}\in\{+1,-1\},
\]
where \((x_j,y_j)\) is the ordered pair of integer coordinates of \(\alpha_j\). This is equivalent to the \(\pi\)-versus-\(\bar\pi\) exponent choice in (G), once the prime \(\pi\) (hence \(\iota_p\)) is fixed.

For \(p\mid q_A\), pairwise coprimality gives \(p\nmid q_Bq_C\), while \(p\mid A,D,G\). Thus \(p\mid H_B,H_C\), so \(\sigma_B,\sigma_C\) are defined. The M-35 identity
\[
\rho_1=(E/B)(F/C)=(E/C)(F/B)
\]
and \(D^2=C^2+E^2=B^2+F^2\) give
\[
E/C=\sigma_C\iota_p,\qquad F/B=\sigma_B\iota_p,
\]
hence
\[
\boxed{\rho_1=-\sigma_B\sigma_C.}
\]

Cyclically:
\[
\boxed{
\begin{array}{c|c|c}
\text{support atom}&\text{two always-active body orientations}&\text{torsion character}\\
\hline
q_A&\sigma_B,\sigma_C&\rho_1=-\sigma_B\sigma_C\\
q_B&\sigma_A,\sigma_C&\rho_2=-\sigma_A\sigma_C\\
q_C&\sigma_A,\sigma_B&\rho_3=-\sigma_A\sigma_B
\end{array}}
\tag{O}
\]
For example, on \(p\mid q_B\), \(p\mid D\) and \(p\nmid q_Aq_C\), so \(p\mid H_A,H_C\); the identities \(D^2=A^2+G^2=C^2+E^2\) give \(G/A=\sigma_A\iota_p\), \(E/C=\sigma_C\iota_p\), and M-35 gives \(\rho_2=(E/A)(G/C)=-\sigma_A\sigma_C\). The \(q_C\) case is identical.

In F2 sign bits \(r_i=1_{\{\rho_i=-1\}}\) and \(s_A,s_B,s_C=1_{\{\sigma_A,\sigma_B,\sigma_C=-1\}}\), (O) is
\[
\begin{pmatrix}r_1\\r_2\\r_3\end{pmatrix}
=
\underbrace{\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix}}_{J-I\text{ over }\mathbb F_2}
\begin{pmatrix}s_A\\s_B\\s_C\end{pmatrix}
+
\begin{pmatrix}1\\1\\1\end{pmatrix}.
\tag{O2}
\]
The matrix has rank two and formal kernel \(\langle(1,1,1)\rangle\). This is a stacked incidence matrix across the three different atom-support strata, not a simultaneous local map at one prime: pairwise coprimality of q_A,q_B,q_C means a fixed p lies in at most one of these three rows. In each actual local stratum, only the indicated pair of body orientations and its one torsion sign are observed. The common-flip kernel describes the global bookkeeping ambiguity under simultaneous conjugation of the three oriented body Gaussian representations; it must not be read as a same-prime three-sign relation.

### First-order residue test: no extra sign constraint

The six Pythagorean equations impose no additional relation among the three active orientation signs at the first residue level. For any split prime p and any choice of \(\iota_p^2=-1\), the following residue templates satisfy all six equations modulo p, with the indicated signs independently arbitrary in \(\{\pm1\}\):

- On q_A support:
  \[
  (A,B,C,D,E,F,G)\equiv
  (0,\epsilon_e\iota_p,1,0,\epsilon_C\iota_p,-\epsilon_B\epsilon_e,0).
  \]
  The active orientations are \((\sigma_e,\sigma_B,\sigma_C)=(\epsilon_e,\epsilon_B,\epsilon_C)\).
- On q_B support:
  \[
  (A,B,C,D,E,F,G)\equiv
  (1,0,\epsilon_u\iota_p,0,-\epsilon_C\epsilon_u,0,\epsilon_A\iota_p).
  \]
  The active orientations are \((\sigma_u,\sigma_A,\sigma_C)=(\epsilon_u,\epsilon_A,\epsilon_C)\).
- On q_C support:
  \[
  (A,B,C,D,E,F,G)\equiv
  (1,\epsilon_v\iota_p,0,0,0,-\epsilon_B\epsilon_v,\epsilon_A\iota_p).
  \]
  The active orientations are \((\sigma_v,\sigma_A,\sigma_B)=(\epsilon_v,\epsilon_A,\epsilon_B)\).

Substitution uses only \(\iota_p^2=-1\). Hence all \(2^3\) sign assignments occur in the mod-p solution set on each diagonal-atom stratum. The torsion character is the stated product of the two body signs; the face sign is free at this first order and cancels from that product. This is a finite-field compatibility statement, not a Hensel lift or an integral/global realization theorem. It shows that no obstruction can come solely from the first residue layer of the six Pythagorean equations.

The face-triangle orientation bits \(s_v,s_u,s_e\) do not occur in (O2). They remain in (G),(S) and may be coupled to body orientations by the shared-side equations, but M-35's torsion products cancel them. The full six-triangle generator therefore has six orientation coordinates; the three torsion signs see only a rank-two quotient of the three body coordinates.

## 5. Relation to M-42, M-53, M-83, M-22, and genus-five Kummer

- **M-42 (q_A signed channel).** The identity \(\rho_1=-\sigma_B\sigma_C\) turns the known M-42 rule \(\rho_1=+1\iff p\mid G_-\), \(\rho_1=-1\iff p\mid G_+\) into a direct Gaussian-orientation character formula for the exclusive E1 channel. It does not say either body orientation alone selects the channel.
- **M-53 (q_B/q_C composition).** The conjugate/direct Brahmagupta composition bit is a different coordinate: q_B primes enter \(Z_B=U_1W_2+iU_2V_1\), q_C primes enter \(Z_C=W_1U_2+iU_1V_2\). Formula (O) identifies \(\rho_2,\rho_3\) from body-triangle orientations, but does not identify the M-53 composition bit with either \(\sigma_A,\sigma_B,\sigma_C\), nor determine the residual \(\lambda_p=EF/BC\).
- **M-83 (weighted valuation star).** On \(p\mid q_i\), the star center compares the endpoint valuations \(v_p(i)\) and \(v_p(D)\). The corresponding own body triangle \(\alpha_i\) has \(p\mid H_i=D/q_i\) precisely when \(v_p(D)>v_p(i)\); if the physical-edge endpoint is larger, that own normalized hypotenuse is p-unit. The two other body triangles in (O) are always active because their \(q_j\) normalizers are p-units and \(p\mid D\). Thus M-83 predicts whether a third body orientation is present, while (O) uses the two guaranteed orientations.
- **M-22 (six-atom decoder).** M-22 reconstructs the six gcd-atom parity vector. Matrix (G) instead maps full p-adic valuations of six hypotenuse normalizers to twelve Gaussian-prime exponents. They are different coordinate systems; \(H\) records how the six atom normalizers subtract from the shared physical hypotenuse valuations. It is a valuation-level incidence map, not a lift of M-22 by itself: the atom parity decoder does not supply the full valuations of E,F,G,D.
- **Genus-five Kummer matrices.** The second K4 records parity of six physical sums and has its own rank-five/common-twist structure. The orientation map (O2) is rank two and lives on body Gaussian prime choices. No canonical equality between these Kummer coordinates and Gaussian orientation bits is asserted. The crossed-visibility table remains the required support dictionary.

## 6. Prior-art boundary and open part

Wongpradit–Sangwisut (2023), Theorems 9 and 12, already give the free-abelian prime-generator decomposition for an individual primitive Gaussian Pythagorean triple; their Lemma 10 gives the conjugate/direct composition dichotomy. Zanardo–Zannier (1991) give the norm-one torus and split-prime ideal framework over number fields. Busenhart–Halbeisen–Hungerbühler–Riesen (2021) and Yekutieli (2023) give explicit individual-triangle orientation parametrizations. These are prior art for each separate Gaussian factorization and its orientation variables.

The repository-specific result here is the simultaneous six-row exponent generator (G), its exact physical gluing equations (S), and the diagonal-atom torsion character matrix (O2). The literature located in this sweep treats individual triples or common hypotenutes, not this six-triangle cuboid gluing system. This is a targeted literature assessment, not an exhaustive priority search.

**Open:** solve (G),(S) prime-by-prime with the residue/unit data retained, then determine whether the solution space imposes any additional condition on the M-53 composition bit or the E1 residual selector. No global obstruction is obtained here.

## 7. Crosslinks

- SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md (M-50)
- TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md (M-35)
- GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md (M-42)
- E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md (M-53)
- QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md (M-51/M-54)
- VALUATION_LEADER_STAR_THEOREM_2026-12-10.md and WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md (M-83)
- CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md
- M_THEOREM_CONSOLIDATION_2026-12-10.md


## Genus-five B-star crosslink

The genus-five curve uses exactly the three Gaussian rows indexed by v,e,q_B: its square roots are (U/A)(v H_v,e H_e,q_B H_B), with H_v=E/v, H_e=G/e, H_B=D/q_B. Its six Kummer linear forms are the second K4 on {B,E,G,D}. The repeated 3-bit matrix H_3 in the pairwise Kummer map is exactly the linear part of the affine torsion-orientation map O2; both have the common-flip kernel, but their inputs are not identified. See `GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md`.
