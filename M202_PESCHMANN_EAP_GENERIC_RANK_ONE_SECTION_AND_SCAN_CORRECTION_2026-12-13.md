# M-202 — the actual \(E_A'\) family has generic rank at least one

**Date:** 2026-12-13  
**Status:** unconditional rational section, independent non-torsion certificate by good reduction, and a complete 119-specialization PARI audit. This corrects the interpretation of Paper 1's \(E_A'\) rank scan; it does not affect its separate \(E_A\) obstruction or its main theorem.

## Theorem

Let
\[
c(s)=\frac{s^4-6s^2+1}{(1+s^2)^2},\qquad
A(s)=2-4c(s)^2,\qquad
V(s)=\frac{8s(1-s^2)}{(1+s^2)^2}.
\]
Peschmann's actual quartic quotient
\[
E_A':\quad u^2=\eta^4-4\eta^2+(A(s)+2)
\]
is birational over \(\mathbb Q(s)\) to
\[
F_s:\quad y^2=x^3+8x^2+(16-4V(s)^2)x.
\]
It has the rational section
\[
\boxed{P(s)=(-4,\,4V(s)).}
\]
This section is non-torsion over \(\mathbb Q(s)\). Consequently,
\[
\boxed{\operatorname{rank} E_A'(\mathbb Q(s))\ge1.}
\]

In particular, the generic rank of the actual quotient is **not zero**.

## 1. The section

The birational transformation is
\[
z=u+\eta^2,\qquad x=2z-4,\qquad y=2\eta x.
\]
As in M-201, it gives
\[
y^2=x\bigl((x+4)^2-4(A+2)\bigr).
\]
The parameter identity is
\[
A+2=4(1-c(s)^2)=\frac{64s^2(1-s^2)^2}{(1+s^2)^4}=V(s)^2,
\]
so this is exactly \(F_s\).

At \(x=-4\),
\[
x^3+8x^2+(16-4V^2)x
=-64+128-64+16V^2
=16V^2.
\]
Hence \(P(s)=(-4,4V(s))\) is a rational point over \(\mathbb Q(s)\). On the quartic itself, this section comes from the explicit rational point
\[
(\eta,u)=\left(-\frac{V(s)}2,-\frac{V(s)^2}{4}\right),
\]
which satisfies \(u^2=\eta^4-4\eta^2+V(s)^2\).

## 2. Proving the section is non-torsion

Specialize at \(s=1/4\). Then
\[
V=\frac{480}{289},\qquad
F_1:\ y^2=x\left(x+\frac{196}{289}\right)
                \left(x+\frac{2116}{289}\right),
\]
and
\[
P_0=\left(-4,\frac{1920}{289}\right).
\]

There is an independent reduction certificate that \(P_0\) is not torsion.

- Modulo \(19\), the reduced curve is
  \[
  y^2=x^3+8x^2+5x,
  \]
  and \(P_0\) reduces to \((15,5)\). Its multiples satisfy
  \[
  4P_0=(0,0)\ne O,\qquad 8P_0=O,
  \]
  so its order is \(8\).
- Modulo \(31\), the reduced curve is
  \[
  y^2=x^3+8x^2+7x,
  \]
  and \(P_0\) reduces to \((27,6)\). Its multiples satisfy
  \[
  5P_0=(24,0)\ne O,\qquad 10P_0=O,
  \]
  so its order is \(10\).

Both are good reductions: the discriminant satisfies \(\Delta\equiv6\pmod{19}\) and \(\Delta\equiv14\pmod{31}\). By the prime-to-residue-characteristic injectivity of reduction on torsion (Silverman, *The Arithmetic of Elliptic Curves*, Thm. VII.3.1) and Mazur's rational torsion theorem, a rational torsion point has order at most \(12\); since \(19,31>12\), reduction at both primes would preserve its order. The incompatible orders \(8\) and \(10\) prove that \(P_0\) is non-torsion.

If \(P(s)\) were torsion over \(\mathbb Q(s)\), every good specialization would be torsion. Since \(P_0\) is not, \(P(s)\) is non-torsion. This proves the generic rank lower bound.

PARI independently gives
\[
\operatorname{ellrank}(F_1)
=[1,1,0,[[-4,1920/289]]],
\]
consistent with the reduction proof.

## 3. The 119-specialization audit

Paper 1's Remark 4.3 reports 54 rank-zero specializations for \(E_A'\) among the 119 coprime pairs \(1\le a<b\le19\). The companion script's model is not the quartic quotient: M-201 proves that it is the twist by \(d(s)=-s(1-s^2)\).

We ran PARI/GP on all 119 pairs, comparing the actual quotient model
\[
F_{\rm actual}(s):y^2=x^3+8x^2+(16-4V(s)^2)x
\]
with the companion-code model
\[
F_{\rm code}(s):y^2=x^3+\frac{2}{V(s)}x^2-x-\frac{2}{V(s)}.
\]
The successful audit gives:
\[
\begin{array}{c|r}
\text{quantity}&\text{count}\\ \hline
\text{coprime pairs tested}&119\\
\text{actual quotient rank certified }0&0\\
\text{actual quotient rank certified positive}&119\\
\text{actual quotient rank uncertain}&0\\
\text{companion-code rank certified }0&54\\
\text{code rank }0\text{ but actual rank positive}&54
\end{array}
\]
Thus every one of the 54 code-model rank-zero cases is a positive-rank specialization of the actual \(E_A'\) quotient. In fact, none of the 119 actual quotient specializations has rank zero.

This is stronger than the single counterexample \(s=1/4\): the published count of 54 is the rank-zero count of the companion-code twist, not of the quotient defined in the paper.

## 4. Scope

This finding corrects the \(E_A'\) computational rank scan and shows that the actual \(E_A'\) family has generic rank at least one. It does **not** affect:
- the companion script's separate \(E_A\) model, which agrees with the paper's \(E_A\) quotient and its reported 42 rank-zero specializations;
- Paper 1's unconditional Kummer and 2-descent obstructions;
- Paper 3's 1,072-fiber proof, whose companion code constructs its quartic elliptic factors using ellfromeqn rather than the Paper 1 hand-written \(E_A'\) model;
- the global perfect-cuboid conjecture, which remains open.

The result does not determine the exact generic rank of \(E_A'\); it proves only the lower bound \(\ge1\).

## 5. Reproducibility and references

- Explicit 119-pair PARI script: scripts/peschmann_paper1_actual_eap_rank_scan.gp
- Successful workflow run: https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49182956598
- Single-specialization model/twist audit: https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49181578578
- Peschmann, Paper 1, §4.1, §6.4, Remark 4.3: https://arxiv.org/abs/2604.09328
- Peschmann Paper 1 companion code: https://github.com/renpe/euler-brick-obstructions
- PARI/GP ellrank: https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank
- B. Mazur, *Modular curves and the Eisenstein ideal*, Publ. Math. IHÉS 47 (1977), 33–186: https://www.numdam.org/article/PMIHES_1977__47__33_0.pdf
- J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., GTM 106, Springer (2009), Theorem VII.3.1.
- M-201: [the companion-code twist discrepancy](M201_PESCHMANN_EAP_COMPANION_MODEL_TWIST_DISCREPANCY_2026-12-13.md)
- M-200: [the actual quotient and its negative twist](M200_PESCHMANN_S4_QUADRATIC_TWIST_SHA_ACTIVATION_2026-12-13.md)
