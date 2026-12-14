# M-208: literature audit and comparison with Peschmann–Cipollini (2026-12-13)

Status: primary-paper literature audit. This note records exact overlaps and non-overlaps; it makes no priority claim.

## 1. Primary literature read

1. René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328 (10 Apr 2026): https://arxiv.org/abs/2604.09328
   - Genus-three family \(C_A:w^2=\lambda^8+A\lambda^4+1\).
   - Three elliptic quotients \(E_A,E'_A,E''_A\), with \(\operatorname{Jac}(C_A)\sim E_A\times E'_A\times E''_A\).
   - On \(E_A:y^2=(x+A)(x-2)(x+2)\), the function
     \(f(P)=2y(P)/((x(P)-2)(x(P)+2))\) encodes the square-lift condition.
   - Theorem 5.4 proves the Kummer character is nontrivial on every rational order-four point. Theorem 6.2 excludes the \(\delta_3=1\) descent class and constrains primes in the residual classes.
   - The paper explicitly leaves a residual descent class open and proposes a genus-five cover \(C_{T_4}\) with Jacobian \(E_A\times\mathrm{Prym}_4\); the four-dimensional Prym is not decomposed and no uniform rank bound is proved there.
   - The paper does not claim global perfect-cuboid nonexistence.

2. René Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072 (30 Apr 2026): https://arxiv.org/abs/2604.28072
   - Proves nonexistence on 1,072 explicit \((m,n)\)-fibres with \(m\le100\), not globally.
   - Uses the genus-three fibre \(H_{m,n}\), three elliptic quotients, certified rank-zero specializations, and torsion-intersection/lift-count arguments to show that all eight rational points on each covered fibre are degenerate.
   - Rank zero is certified by exact 2-descent or, in ambiguous cases, a modular-symbol \(L(E,1)/\Omega_E\) calculation combined with modularity/Kolyvagin and the semistable Manin-constant bound.
   - Public code: https://github.com/renpe/euler-brick-obstructions/tree/main/paper3

3. Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526 (13 Sep 2026): https://arxiv.org/abs/2609.14526
   - Eliminates the complementary 968 fibres in the same bounded set. Together with Peschmann's theorem, all 2,040 admissible fibres with \(m\le100\) are covered.
   - This remains a bounded-fibre theorem; the paper explicitly does not claim the global conjecture.
   - Introduces the direct genus-five curve
     \[
     C_{U,V,W}:\quad y_U^2=T^2+U^2,\quad
     y_V^2=T^2+V^2,\quad y_W^2=T^2+W^2.
     \]
   - The 968-fibre proof uses full 2-descent, a uniform \(\mathbb Q(i)\)-trace argument, rank-zero quotient curves, genus-two/bielliptic methods, and for the final fibres a correlated \(p\)-adic height/Kummer sieve with exact local-disk congruences.
   - Public code: https://github.com/mrricky22/968-fibers

## 2. Exact elliptic-family overlap with the two-rotation model

Our M-204 model has
\[
E_r:Y^2=X(X-1)(X-h^2),\qquad h=\frac{1+r^2}{1-r^2}.
\]
Peschmann's distinguished quotient is
\[
E_A:y^2=(x+A)(x-2)(x+2),\qquad A=2-4c(s)^2,
\]
where
\[
c(s)=\frac{s^4-6s^2+1}{(1+s^2)^2}.
\]

Set
\[
r=\frac{2s}{s^2-1}.
\]
A direct simplification gives
\[
c(s)=\frac{1-r^2}{1+r^2}=\frac1{h(r)}.
\]
For the cubic with roots \(-A,2,-2\), a Legendre parameter is
\[
\lambda_A=\frac{A-2}{A+2}
=-\frac{c(s)^2}{1-c(s)^2}
=\frac1{1-h(r)^2}.
\]
This is the standard \(S_3\)-transform \(\lambda\mapsto1/(1-\lambda)\) of the parameter \(\lambda=h(r)^2\) of \(E_r\). The associated quadratic-twist class is \(\lambda-1=h(r)^2-1=z(r)^2\), so the twist is trivial over \(\mathbb Q(r)\). Moreover,
\[
1-c(s)^2=
\left(\frac{4s(1-s^2)}{(1+s^2)^2}\right)^2,
\]
so \(A+2=4(1-c^2)\) is a square in \(\mathbb Q(s)\); the cubic-to-Legendre rescaling is defined over the base field. Thus \(E_A\) is \(\mathbb Q(s)\)-isomorphic to the pullback of \(E_r\) under \(r=2s/(s^2-1)\).

**Important limitation.** The map \(s\mapsto r\) has degree two, not degree one. The function-field extension is
\[
\mathbb Q(s)=\mathbb Q(r,\sqrt{1+r^2}).
\]
Therefore M-204's rank-zero theorem over \(\overline{\mathbb Q}(r)\) does not, by itself, determine the rank after base change. For a quadratic extension, the new rank contribution is the rank of the corresponding quadratic twist by \(1+r^2\).

## 2.1. Geometric rank zero after the quadratic base change

The local fibre calculation sharpens the comparison all the way to rank zero; the complete proof is M-209.

The M-204 elliptic surface \(E_r\to\mathbb P^1_r\) has six multiplicative fibres \(I_4\), at \(r=0,\infty,\pm1,\pm i\). This follows from the Legendre discriminant
\[
\Delta=16\lambda^2(1-\lambda)^2,\qquad \lambda=h(r)^2.
\]
At \(r=0,\infty\), \(1-\lambda\) has order two; at \(r=\pm i\), \(\lambda\) has order two; and at \(r=\pm1\), \(1/\lambda\) has order two in the alternate Legendre chart. In each local minimal model \(c_4\) is a unit and the minimal discriminant valuation is four.

The degree-two map \(r=2s/(s^2-1)\) is branched over \(r=\pm i\). The four unramified singular values \(0,\infty,1,-1\) each split into two \(I_4\) fibres, while the two ramified \(I_4\) fibres become \(I_8\). Thus the base-changed surface has fibre configuration
\[
I_4^8I_8^2.
\]
Its Euler number is \(48\), so \(\chi(\mathcal O)=4\). For an elliptic surface with section over \(\mathbb P^1\), \(q=0\), \(p_g=3\), \(b_2=46\), and \(h^{1,1}=40\). The reducible-fibre root lattice \(A_3^8\oplus A_7^2\) has rank \(38\). Shioda–Tate gives
\[
\rho=2+38+\operatorname{rank}E_A(\overline{\mathbb Q}(s))
\le40,
\]
hence
\[
\boxed{\operatorname{rank}E_A(\overline{\mathbb Q}(s))=0.}
\]

This appears to close the generic-rank gap identified in Peschmann §4.3 for the distinguished quotient \(E_A\). It does not settle the ranks of \(E'_A,E''_A\), the residual Kummer descent class on \(E_A\), or the genus-five Prym problem. See [M-209](M209_PESCHMANN_EA_GEOMETRIC_GENERIC_RANK_ZERO_2026-12-13.md) for the explicit parameter map, local fibre analysis, and Shioda–Tate proof.

## 3. Relation of the M-205/M-207 torsion work to Peschmann

Peschmann's Theorem 5.4 studies the translation Kummer character
\[
\chi_f(T)=[f(P+T)/f(P)]
\]
on the generic torsion subgroup of \(E_A\), and proves nontriviality for order-four \(T\). This is direct prior art for the general idea that order-four torsion can be obstructed by a square-lifting/Kummer character.

Our M-205/M-207 results address a different specialized statement in the M-204 family: for every nondegenerate rational specialization \(r\in\mathbb Q\setminus\{0,\pm1\}\), all eight torsion points on \(E_r\) have been treated as possible images of rational points on the genus-two quotient \(D_r\). The identity and order-four cases are excluded uniformly by exact rational-point arguments; the three nonzero 2-torsion points have only degenerate preimages.

The M-207 auxiliary elliptic curve \(Y^2=u^3+u^2-u\) is not, from the comparison made here, identified with Peschmann's \(E_A\). Nor have we identified the M-206 genus-three fibre product with Peschmann's proposed genus-five cover \(C_{T_4}\). Thus:
- the general idea “order-four torsion plus a Kummer/square-lift obstruction” is already in Peschmann;
- the exact uniform specialization theorem proved in M-207 may be a distinct strengthening in a related but not yet fully identified model;
- no novelty or priority claim is made until the covers, maps, and function fields are compared explicitly.

## 4. Relation of M-204's genus-five curve to Cipollini's genus-five curve

Cipollini's direct necessary curve \(C_{U,V,W}\) is a \((\mathbb Z/2)^3\)-cover of the \(T\)-line branched at \(\pm iU,\pm iV,\pm iW\). M-204's curve \(C_r\) is another \((\mathbb Z/2)^3\)-cover of a rational parameter line, with branch values in the displayed \(y\)-coordinate
\[
\pm1,\qquad \pm h/z,\qquad y^2=-z^2/(1-z^2).
\]
These displayed branch configurations differ. That observation alone does not rule out an abstract isomorphism of the genus-five curves, since it does not prove uniqueness of the displayed degree-eight maps. No birational or isogeny identification of the two genus-five curves has been established.

Cipollini's methods are nevertheless relevant as a methodological reference. In particular, the final 120 fibres are treated with a correlated \(p\)-adic height/Kummer sieve on the direct genus-five curve, retaining every local disk and using exact congruences rather than bounded point searches. This is a candidate toolkit for future special-fibre work, but a transfer to M-204's \(C_r/D_r\) requires an explicit map and compatible Mordell–Weil data; it is not automatic.

## 5. Consequences for the project's claims and next work

1. Do not present genus-three elliptic quotients, a 4-torsion Kummer obstruction, torsion-intersection arguments, or bounded-fibre elimination as novel in isolation. They are established in the cited Peschmann/Cipollini literature.
2. M-209 proves geometric generic rank zero for Peschmann's distinguished \(E_A\) by a quadratic base change of M-204's elliptic surface. It does not prove rank zero for the other two elliptic quotients.
3. Compare M-206/M-207's square-lift genus-three curve with the Kummer cover \(C_{T_4}\) from Peschmann §8. A birational map, quotient map, or proof of non-isomorphism would settle the main novelty question for this branch.
4. Compare the M-204 genus-five curve with \(C_{U,V,W}\) at the level of function fields and Jacobian factors; do not infer equivalence from matching genus or cover degree.
5. For the remaining specialized non-torsion points on \(E_r\), study whether Cipollini's exact Mordell–Weil/Kummer and \(p\)-adic height framework can be adapted. Any such adaptation needs its own explicit rank, local, and completeness certificates.
6. All 2,040 fibres with \(m\le100\) have been treated by the two cited bounded-fibre papers. This leaves fibres with \(m>100\) and the global perfect-cuboid problem unresolved.

## 6. Source links

- Peschmann paper 1: https://arxiv.org/abs/2604.09328
- Peschmann paper 3: https://arxiv.org/abs/2604.28072
- Cipollini: https://arxiv.org/abs/2609.14526
- Peschmann scripts: https://github.com/renpe/euler-brick-obstructions
- Cipollini scripts/data: https://github.com/mrricky22/968-fibers


## 7. Peschmann's Master-Hit/E1 paper: direct overlap with the remaining obstruction

A further primary paper is René Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573 (1 May 2026; manuscript dated 24 Aug 2026): https://arxiv.org/abs/2605.00573

This paper is especially close to the project's remaining E1 bottleneck.

- It defines the Master condition
  \[
  M=(V_1U_2)^2+(U_1V_2)^2=\square
  \]
  and the space-diagonal expression
  \[
  f_1=(W_1U_2)^2+(U_1V_2)^2.
  \]
  A Master-Hit is a parameter tuple satisfying the first square condition; it is a perfect cuboid exactly when the second expression is also a square.
- It records the canonical decomposition
  \[
  f_1=g_0^2(\xi^2+\eta^2),\quad
  g_0=\gcd(W_1U_2,U_1V_2),\quad
  \gcd(\xi,\eta)=1,
  \]
  and formulates Conjecture E1: \(\xi^2+\eta^2\) is never a square for a Master-Hit. This is equivalent to the existence of an odd-exponent prime blocker for \(f_1\).
- A stronger exponent-one blocker conjecture is verified on all 151,575 fully factorised Master-Hits in the database, but remains a conjecture. The basis-form blocker statement is likewise empirical, not a theorem.
- The paper's Mordell–Weil generator is a rigorous construction algorithm: every emitted tuple is checked exactly and is a Master-Hit. Its finite database contains 1,284,670 Master-Hits and no perfect cuboid; this is a finite exact computation, not a universal nonexistence proof.
- The fixed-\((m,n)\) Master condition is a genus-one quartic \(H_{m,n}\), with an explicit rational function \(\tau\) whose positive-square values lift to rational \(a/b\). The paper notes that the Mordell–Weil ranks of these fibres can be at least five and leaves the supremum of their ranks open.
- The paper explicitly identifies the remaining global problem as proving Conjecture E1 (or the exponent-one blocker conjecture), and suggests descent on \(H_{m,n}\) together with height/discriminant estimates.

This is direct prior art for the Master-Hit plus E1-square formulation pursued in M-204. The M-204 two-rotation family packages the simultaneous square conditions into a genus-five fibration and its genus-two/elliptic quotients. The exact change of variables between the paper's \((a,b,m,n,\lambda)\) coordinates and the M-204 \((r,y)\) coordinates should be documented separately before claiming an isomorphism of the full genus-five fibres. The elliptic quotient comparison with Peschmann's \(E_A\), however, is already exact and is proved in M-209.

The bounded-fibre results of Peschmann arXiv:2604.28072 and Cipollini arXiv:2609.14526 complement, rather than replace, this E1 route: they eliminate all 2,040 admissible fixed-\((m,n)\) fibres with \(m\le100\), while Conjecture E1 is a uniform statement over all Master-Hits.

Source and code:
- Paper: https://arxiv.org/abs/2605.00573
- Full HTML: https://arxiv.org/html/2605.00573v1
- Companion code: https://github.com/renpe/euler-brick-obstructions/tree/main/paper2


## 8. Internal torsion-label consistency check in Peschmann §5.4

A close reading of arXiv:2604.09328 reveals a likely index swap in the proof of Theorem 5.4(c). The theorem's conclusion may still be correct, but the displayed choice of generator is incompatible with the paper's own 2-torsion labels.

The paper defines
\[
T_1=(-A,0),\qquad T_2=(2,0),\qquad T_3=(-2,0)
\]
on
\[
E_A:y^2=(x+A)(x-2)(x+2),\qquad A=2-4c^2,
\]
and records
\[
1-c^2=\left(\frac{4s(s^2-1)}{(1+s^2)^2}\right)^2.
\]
For a full-rational-2-torsion model \(y^2=(x-e_1)(x-e_2)(x-e_3)\), the standard halving criterion says that \((e_i,0)\) is in \(2E(K)\) precisely when both \(e_i-e_j\) and \(e_i-e_k\) are squares in \(K\).

Here the differences have squareclasses:
\[
\begin{array}{c|cc}
 & e_i-e_j & e_i-e_k\\
T_1 & -4(1-c^2)\sim -1 & 4c^2\sim 1\\
T_2 & 4(1-c^2)\sim 1 & 4\sim 1\\
T_3 & -4c^2\sim -1 & -4\sim -1.
\end{array}
\]
Since \(-1\) is not a square in \(\mathbb Q(s)\), \(T_2\) is the unique nonzero 2-torsion point divisible by 2 over \(\mathbb Q(s)\). Thus every rational order-four point \(T_4\) has
\[
2T_4=T_2,
\]
not \(2T_4=T_1\).

In the proof of Theorem 5.4(c), the sentence “we carry out the computation for \(2T_4=T_1\)” and the subsequent identities \(T_1=2T_4\), \(T_3=2T_4+T_2\) should therefore read
\[
2T_4=T_2,\qquad T_3=T_1+2T_4.
\]
With this correction, the support of the translated divisor still consists of eight distinct 4-torsion points with coefficients \(\pm1\), so the parity-of-divisor argument appears to go through unchanged. This is therefore a likely typographical/indexing error in the proof, not evidence that the theorem's conclusion is false.

Before relying on the published proof verbatim, check the corrected divisor calculation and confirm that the theorem's quantifier over rational order-four points is intended over \(\mathbb Q(s)\). The independent M-207 uniform order-four lift exclusion in our model does not rely on this Kummer-character argument.


M-210 uses the M-209 rank-zero theorem plus an independently certified rational torsion classification to exclude every nondegenerate \(\mathbb Q(s)\)-section of Peschmann's genus-three \(C_A\). It still leaves isolated rational points on special fibres open.


For clarity, with the corrected relation \(2T_4=T_2\) and \(T_3=T_1+2T_4\), the divisor of \(g(P)=f(P+T_4)/f(P)\) is
\[
(T_1+3T_4)+(3T_4)+(T_2)+(T_3)
-(T_1)-(O)-(T_4)-(T_1+T_4).
\]
All eight points are distinct in the subgroup \(\langle T_1,T_4\rangle\cong\mathbb Z/2\times\mathbb Z/4\), and every coefficient is odd. Hence \(g\) cannot be a square in the function field. This explicitly repairs the parity step, subject to the paper's intended base field for \(T_4\).
