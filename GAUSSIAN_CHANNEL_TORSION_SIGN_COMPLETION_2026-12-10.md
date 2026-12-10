# The Gaussian channel is the missing torsion-sign coordinate

**Date:** 2026-12-10  
**Claim:** M-42  
**Status:** exact synthesis of M-35–M-41. It identifies the remaining signed torsion bit with Peschmann's Gaussian gcd channel and proves that the existing atom/valuation/half-Kummer parity matrices cannot recover that bit. No global cuboid obstruction is claimed.

## 1. The missing coordinate

For an odd prime \(p\mid q_A=(A,D)\) in the all-odd rank-two Kummer-\(T\) branch, put
\[
a=v_p(A),\quad d=v_p(D),\quad m=v_p(E)=v_p(B),\quad n=v_p(F)=v_p(C).
\]
The physical support and M-32 determine the unique nonunit \(t_1\) and
\[
|v_p(t_1)|=a+d.
\]
M-35 gives its sign through
\[
\rho_1(p)=
\overline{E/B}\,\overline{F/C}\in\{+1,-1\},
\qquad
v_p(t_1)=
\begin{cases}
+(a+d),&\rho_1=+1,\\
-(a+d),&\rho_1=-1.
\end{cases}
\]
The two normalized orientation characters are
\[
\epsilon_{EB}=\overline{E/B},\qquad
\epsilon_{FC}=\overline{F/C}.
\]
Writing a sign as a bit (zero for \(+1\), one for \(-1\)), the torsion-sign bit is their sum in \(\mathbb F_2\):
\[
\boxed{\sigma_1=\epsilon_{EB}+\epsilon_{FC}.}
\]

## 2. Exact identification with the Gaussian gcd channel

Use the four pairwise-coprime signed master-gcd channels
\[
d_{++},d_{--},d_{+-},d_{-+}
\]
and Peschmann's two Gaussian gcds
\[
G_+=\gcd(am+bn,an+bm)=d_{+-}d_{-+},
\]
\[
G_-=\gcd(am-bn,an-bm)=d_{++}d_{--}.
\]
The exact M-41 calculation gives, for every odd \(p\mid q_A\),
\[
\rho_1(p)=+1\iff p\mid G_-,
\qquad
\rho_1(p)=-1\iff p\mid G_+.
\]
Consequently, if \(\gamma_1(p)\) is the indicator of \(p\mid G_+\), then
\[
\boxed{\gamma_1(p)=\sigma_1(p)=\epsilon_{EB}(p)+\epsilon_{FC}(p)\pmod2.}
\]
This is the compact interface between the physical hypotenuse/leg orientations, the sign of the torsion valuation, and Peschmann's Gaussian gcd decomposition.

For a hypothetical perfect cuboid, the existing product-only gcd argument excludes \(p\mid d_{--}\). Thus the two sign cases reduce to:
- \(\sigma_1=0\): the prime lies in \(d_{++}\) (and hence \(G_-\));
- \(\sigma_1=1\): the prime lies in \(d_{+-}\) or \(d_{-+}\) (and hence \(G_+\)).

Both signs remain possible; the exclusion of \(d_{--}\) does not select one.

## 3. Why the existing Kummer matrices cannot see this bit

For \(q_A\)-support, M-28's six sum-parity vector is supported, if nonzero, only on the \(GD\) edge:
\[
\mathbf s_p=(0,0,0,0,0,\epsilon_{q_A}),\qquad
\epsilon_{q_A}=\min(a,d)\pmod2.
\]
The half-Kummer matrices M-27–M-31 are linear functions of these six sum-parity bits. They therefore see the \(GD\) bit, but not the full orientation product \(\epsilon_{EB}+\epsilon_{FC}\).

This is not just a rank-count observation. M-36 supplies two \(p=5\) local branches with the same physical valuations
\[
(a,d)=(2,1),\quad (v_5(B),v_5(C),v_5(E),v_5(F))=(0,0,0,0),
\]
the same unique nonunit index \(t_1\), the same magnitude \(|v_5(t_1)|=3\), and the same four coupled Pythagorean square equations. Replacing the valid \(5\)-adic root \(E\) by \(-E\) leaves every squared equation and every valuation unchanged, but flips \(\epsilon_{EB}\), hence \(\rho_1\), \(\sigma_1\), and the Gaussian channel \(G_-\leftrightarrow G_+\). It leaves the six sum-valuation parities unchanged: in particular \(v_5(B+E)\) switches between an even positive valuation and zero, so its parity remains zero; the other five entries are unchanged in parity. Thus the full M-28/M-34 half-Kummer parity fingerprint is identical on the two branches while the signed torsion valuation reverses.

M-37 realizes the same flip in local master coordinates by \(a/b\mapsto-b/a\): \(U_1/V_1\) is preserved while \(W_1/V_1\) changes sign. M-41 then identifies that change with switching the Gaussian gcd bundle. The chain is therefore
\[
\boxed{
\text{Euclid orientation flip}
\longleftrightarrow
\text{torsion sign flip}
\longleftrightarrow
\text{Gaussian channel switch},
}
\]
while the physical support, valuation weight, and half-Kummer parity data stay fixed.

## 4. Augmented local data model

For \(q_A\)-supported odd primes, the existing prime fingerprint should be regarded as
\[
(\text{atom }q_A,\ i=1,\ |v_p(t_1)|=a+d,\ 
\mathbf s_p,\ \gamma_1).
\]
The first four entries are supplied by M-25, M-28, and M-32. The last bit is the Gaussian channel and is exactly the missing torsion-sign bit. It is not recoverable from the preceding entries alone, even after imposing the four local square equations.

This gives a useful design rule for future searches: do not try to infer the torsion sign from another unweighted \(\mathbb F_2\) incidence matrix. Add the Gaussian channel (or equivalently one of the two orientation characters) as an independent signed coordinate. To eliminate a sign globally, one must use additional global constraints on the Euclid parameters or on the simultaneous Gaussian-square/E1 conditions.

## 5. Scope and novelty boundary

- The identities for \(\rho_1\), \(G_\pm\), and their signed-channel factorization are already proved in M-35/M-41. M-42 is their explicit composition with the M-28–M-37 Kummer-blindness and local-involution results.
- The two local branches are \(\mathbb Q_5\)-points, not positive coprime integer master tuples and not perfect cuboids.
- The note does not prove either Gaussian channel is realized by a perfect cuboid, nor that a global E1 square is impossible.
- The statement is a repository-level synthesis; no absolute literature-priority claim is made.

## 6. Crosslinks

- TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md — M-35 orientation-character formula.
- Q_A_5ADIC_TORSION_SIGN_LOCAL_FIBER_2026-12-10.md — M-36 same-fingerprint opposite-sign local branches.
- MASTER_TUPLE_5ADIC_TORSION_SIGN_INVOLUTION_2026-12-10.md — M-37 Euclid-parameter involution.
- QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md — M-38 opposite signs in positive integer Master-Hits.
- GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md — M-41 exact G± channel factorization.
- UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md — M-34 support, weight, and half-Kummer matrix.
- GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md — M-28 six-sum parity matrix.
- NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md — M-39 global square-condition target.


## M-43 root-of-minus-one interpretation

For every odd p|q_A, M-43 shows p≡1 mod 4 and identifies E/C and B/C as roots of -1 modulo p. The orientation bit E/B records their relative choice; combined with F/C it is precisely the torsion/Gaussian-channel sign in M-42. Thus M-42's signed Gaussian channel has a concrete primitive-triangle root interpretation, while both signs remain possible. See CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md.


## M-44: the signed channel chooses an E1 square side

M-44 identifies the exact common divisor of the two Brahmagupta factors as q_Bq_C and shows E1 requires both coprime quotients to be squares. The M-42 Gaussian-channel bit now has a global square-side meaning: rho=-1 places q_A primes in G_+^2|R, while rho=+1 places them in G_-^2|L. Both square sides are required, so this is an allocation theorem, not a sign obstruction. See BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md.

## Prime-generator interpretation from Gaussian Pythagorean group literature

Wongpradit–Sangwisut (2023) proves that primitive Gaussian Pythagorean triples modulo common Gaussian scaling form a free abelian group generated by prime-Gaussian-hypotenuse triples, with independent orientation signs. This supplies a natural factor-coordinate language for the Gaussian sign channel in M-42. However, the theorem is for each triple separately; shared physical sides among the six cuboid triangles impose additional compatibility. A coupled six-triangle exponent matrix is the next target, not a consequence of the individual group theorem. See THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md.


## M-85: Gaussian channel read from the other two Euclid factors

For odd p|q_A cap N in the all-odd rank-two T branch, the q_A index is t_1. M-85 proves that the Gaussian sign bit is the parity of the other two matching-triangle factors:
1_{p|G_+}=v_p(m_2(m_2+n_2)m_3(m_3+n_3)) mod 2.
Thus G_+ corresponds to exactly one of C_2,C_3 carrying odd p-valuation; G_- corresponds to both or neither. This is a cross-triangle factorization of the already-known sign, not an independent sign selector. See CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md.


## M-87: common twist resolves the two unit half-angle residues

On q_A support in the all-odd T branch, the two Gaussian orientation signs epsilon_EB and epsilon_FC have product rho_1, and the two unit half-angle residues t_2,t_3 also have product rho_1. Hence t_2=tau_p epsilon_EB and t_3=tau_p epsilon_FC for a common local sign tau_p. This common twist, together with the two Gaussian orientations, determines the exact Euclid factors in triangles 2 and 3 via M-86. It is not yet constrained across primes. See QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md.
