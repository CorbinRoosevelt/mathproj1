# A 3-adic asymmetry forced by the all-odd torsion-T branch

**Date:** 2026-12-09  
**Branch:** research/internet-update-2026-12-09  
**Status:** exact local refinement; not a global exclusion.

## 1. Statement

Assume
\[
N\eta_i^2=t_i(1-t_i^2),\quad 0<t_i<1,\qquad
t_1t_2+t_1t_3+t_2t_3=1,
\]
with \(N\) squarefree, and assume the all-odd Kummer-\(T\) conditions
\[
q/N\in\mathbb Q^{*2},\qquad
A:=\prod_i(1+t_i)\in\mathbb Q^{*2},\qquad
B:=\prod_i(1-t_i)\in\mathbb Q^{*2}.
\]
Suppose \(3\mid N\). The established local allocation theorem says that exactly one \(t_i\) has nonzero 3-adic valuation. Relabel so
\[
e=v_3(t_1)\ne0,\qquad v_3(t_2)=v_3(t_3)=0.
\]
For \(j=2,3\), put \(f_j=v_3(1-t_j^2)\). These are positive odd integers.

**Theorem.** Exactly one of \(f_2,f_3\) equals \(|e|\), and the other is strictly larger:
\[
\boxed{\{f_2,f_3\}=\{|e|,f\}\quad\text{for some odd }f>|e|.}
\]
Thus a hypothetical all-odd torsion-\(T\) configuration with \(3\mid N\) has an unavoidable 3-adic asymmetry between the two unit coordinates.

This is a refinement, not an exclusion: rational examples below show that the local conditions are compatible.

## 2. Proof

Write \(N=3m\), where \(m\in\mathbb Z_3^\times\). A 3-adic unit is a square in \(\mathbb Q_3\) exactly when its residue modulo 3 is 1.

### Case \(e>0\)

The local sign refinement gives \(t_2,t_3\equiv\epsilon\pmod3\) for one \(\epsilon\in\{1,-1\}\). Write
\[
t_1=3^e u,\qquad
t_2=\epsilon+3^{f_2}a,\qquad
t_3=\epsilon+3^{f_3}b,
\]
with \(u,a,b\in\mathbb Z_3^\times\).

The individual square conditions imply
\[
\frac{t_1(1-t_1^2)}N
=3^{e-1}\frac{u(1-3^{2e}u^2)}m,
\]
and, for \(j=2,3\), the unit part of \(t_j(1-t_j^2)/N\) is respectively
\(-2a/m\) and \(-2b/m\). Since \(e-1\) is even and all three quotients are squares,
\[
u\equiv a\equiv b\equiv m\pmod3.
\]

Compatibility can be written
\[
3^eu( t_2+t_3)=1-t_2t_3.
\]
Equivalently, after expansion,
\[
2\epsilon 3^e u+\epsilon3^{f_2}a+\epsilon3^{f_3}b
+3^{f_2+f_3}ab
+3^eu(3^{f_2}a+3^{f_3}b)=0. \tag{1}
\]
If \(\min(f_2,f_3)<e\), the lowest-valuation term in (1) cannot cancel: if the two \(f_j\) are equal its leading coefficient is \(a+b\equiv2m\ne0\), and if they differ there is a unique lowest term. If both \(f_j>e\), the first term is uniquely lowest. Therefore
\[
\min(f_2,f_3)=e.
\]
If both were equal to \(e\), dividing (1) by \(3^e\) and reducing modulo 3 would give
\[
2u+a+b\equiv4m\equiv m\not\equiv0\pmod3,
\]
a contradiction. Exactly one \(f_j\) is therefore \(e\), and the other is larger.

### Case \(e<0\)

Now the local sign refinement gives \(t_2\equiv\epsilon\) and \(t_3\equiv-\epsilon\pmod3\). Write
\[
t_1=3^e u,\qquad
t_2=\epsilon+3^{f_2}a,\qquad
t_3=-\epsilon+3^{f_3}b.
\]
The unit part of \(t_1(1-t_1^2)/N\), after removing its even valuation \(3e-1\), is \(-u^3/m\). The unit parts for the other two coordinates are \(-2a/m\) and \(-2b/m\). Their being squares gives
\[
u\equiv-m,\qquad a\equiv b\equiv m\pmod3. \tag{2}
\]

Use
\[
t_1(t_2+t_3)=1-t_2t_3.
\]
The right side is a 3-adic unit congruent to 2. Also \(t_2+t_3\) has valuation \(\min(f_2,f_3)\): if the exponents are equal, its leading coefficient is \(a+b\equiv2m\ne0\). It follows that
\[
\min(f_2,f_3)=-e.
\]
If both exponents equalled \(-e\), the leading-coefficient equation would be
\[
u(a+b)\equiv2\pmod3.
\]
But (2) makes its left side congruent to
\[
(-m)(2m)=-2m^2\equiv1\pmod3,
\]
a contradiction. Hence exactly one \(f_j=-e\), and the other is larger. This proves the theorem.

## 3. Exact local examples: the asymmetry is not an obstruction

Both sign cases occur with positive rational \(t_i\), exact compatibility, and all the required square classes in \(\mathbb Q_3\). The following examples use \(N=3\).

| Case | \(t_1\) | \(t_2\) | \(t_3\) | \(e\) | \((f_2,f_3)\) |
|---|---:|---:|---:|---:|---:|
| \(e>0\) | \(3/10\) | \(788/1043\) | \(74/101\) | \(1\) | \((1,3)\) |
| \(e<0\) | \(175/699\) | \(5/8\) | \(53/55\) | \(-1\) | \((1,3)\) |

For each row, direct rational arithmetic gives
\[
t_1t_2+t_1t_3+t_2t_3=1.
\]
Each of the three numbers \(t_i(1-t_i^2)/3\) has even 3-adic valuation and unit residue 1, so it is a square in \(\mathbb Q_3\). The same is true of \(q/3,A,B\). Thus the local all-odd torsion-\(T\) conditions do not rule out \(3\mid N\).

The companion script torsion_t_branch_3adic_asymmetry_audit.py checks these exact rational examples, their compatibility, valuations, and square-unit residues.

## 4. Scope

The theorem gives a rigid local pattern at the prime 3, but it does not bound the rational heights, eliminate \(3\mid N\), or produce a global contradiction. In particular, it should not be promoted to a perfect-cuboid nonexistence result. Its possible value is as an input to a future global denominator or descent argument.


## Cross-program links (second-generation)

Cross-program links: ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md supplies the complete local one-nonzero framework; TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md gives the global N allocation; ATOM_VISIBILITY_MATRIX_2026-12-09.md shows 3|e q_Bq_C iff 3|e. The missing result is a theorem linking this physical e-atom orientation to the T-branch coordinate/sign.


## Minimal-decoder crosslink (M-22)

When 3|N in the all-odd torsion-T branch, exactly one t_i is nonunit and the two unit coordinates have unequal 3-adic defect orders. The atom-visibility result separately says 3 cannot divide q_A,q_B,q_C, so any physical atom carrying 3 must be among u,v,e; a lone-vertex contribution to N is a distinct case. The M-22 six-observation decoder recovers the full six-atom parity vector, but does not identify i or the signed Delta factor. See MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md.


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## Edge-supported prime partition (M-25)

Let \(N_i\) be the product of odd primes \(p\mid N\) for which \(t_i\) is the unique nonunit. The completed support-to-index theorem gives
\[
N_{\rm odd}=N_1N_2N_3,\qquad \gcd(N_i,N_j)=1,\qquad
N_1\mid A,\quad N_2\mid B,\quad N_3\mid C.
\]
The F2 decoder identifies the six-atom support; M-24 uses the valuation leader on \(u,v,e\), and M-25 fixes the diagonal atoms \(q_A,q_B,q_C\) and excludes D-only support. The parity matrix itself does not encode the valuation leader. See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md.


## New half-point Kummer interface (M-27)

For any odd prime in the all-odd T branch, M-25 identifies its unique torsion index and signed sum/difference factor. M-27 expresses the Kummer images of the genus-five elliptic halves using six physical sums (B+E,B+G,B+D,E+G,E+D,G+D). A prime-local comparison of the selected (Delta_i^pm) with these six sums is a new target; the present 3-adic asymmetry theorem does not yet supply that comparison.


## M-28 3-adic crosslink

When `3|N` in the all-odd rank-two T branch, M-25 assigns the prime to its unique physical atom and T-index. M-28 supplies the corresponding local parity vector on the six genus-five half-point sums. This is separate from the existing unequal-defect-order theorem for the two unit torsion coordinates; no implication between those defect orders and the half-Kummer sum bits has been proved.
