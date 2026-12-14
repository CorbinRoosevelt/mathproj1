# M-208: literature audit and comparison with Peschmann–Cipollini (2026-12-13)

Status: preliminary literature audit based on the primary arXiv manuscripts and their public computational repositories. This note records exact overlaps and non-overlaps; it makes no priority claim.

## 1. Primary literature read

1. René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328 (10 Apr 2026): https://arxiv.org/abs/2604.09328
   - Genus-three family (C_A:w^2=\lambda^8+A\lambda^4+1).
   - Three elliptic quotients (E_A,E'_A,E''_A), with (operatorname{Jac}(C_A)\sim E_A\times E'_A\times E''_A).
   - On (E_A:y^2=(x+A)(x-2)(x+2)), the function
     (f(P)=2y(P)/((x(P)-2)(x(P)+2))) encodes the square-lift condition.
   - Theorem 5.4 proves the Kummer character is nontrivial on every rational order-four point. Theorem 6.2 excludes the (delta_3=1) descent class and constrains primes in the residual classes.
   - The paper explicitly leaves a residual descent class open and proposes a genus-five cover (C_{T_4}) with Jacobian (E_A\times\mathrm{Prym}_4); the four-dimensional Prym is not decomposed and no uniform rank bound is proved there.
   - The paper's own status statement is careful: no unconditional global perfect-cuboid nonexistence theorem is claimed.

2. René Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072 (30 Apr 2026): https://arxiv.org/abs/2604.28072
   - Proves nonexistence on 1,072 explicit ((m,n))-fibres with (m\le100), not globally.
   - Uses the genus-three fibre (H_{m,n}), three elliptic quotients, certified rank-zero specializations, and torsion-intersection/lift-count arguments to show that all eight rational points on each covered fibre are degenerate.
   - Rank zero is certified by exact 2-descent or, in ambiguous cases, a modular-symbol (L(E,1)/\Omega_E) calculation combined with modularity/Kolyvagin and the semistable Manin-constant bound.
   - Public code: https://github.com/renpe/euler-brick-obstructions/tree/main/paper3

3. Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526 (13 Sep 2026): https://arxiv.org/abs/2609.14526
   - Eliminates the complementary 968 fibres in the same bounded set. Together with Peschmann's theorem, all 2,040 admissible fibres with (m\le100) are covered.
   - This remains a bounded-fibre theorem; the paper explicitly does not claim the global conjecture.
   - Introduces the direct genus-five curve
     (C_{U,V,W}: y_U^2=T^2+U^2,\ y_V^2=T^2+V^2,\ y_W^2=T^2+W^2).
   - The 968-fibre proof uses full 2-descent, a uniform (\mathbb Q(i))-trace argument, rank-zero quotient curves, genus-two/bielliptic methods, and for the final fibres a correlated (p)-adic height/Kummer sieve with exact local-disk congruences.
   - Public code: https://github.com/mrricky22/968-fibers

## 2. Exact elliptic-family overlap with the two-rotation model

Our M-204 model has
[
E_r: Y^2=X(X-1)(X-h^2),\qquad h=\frac{1+r^2}{1-r^2}.
]
Peschmann's distinguished quotient is
[
E_A:y^2=(x+A)(x-2)(x+2),\qquad A=2-4c(s)^2,
]
where
[
c(s)=\frac{s^4-6s^2+1}{(1+s^2)^2}.
]

Set
[
r=\frac{2s}{s^2-1}.
]
A direct simplification gives
[
c(s)=\frac{1-r^2}{1+r^2}=\frac1{h(r)}.
]
For the cubic with roots (-A,2,-2), a Legendre parameter is
[
\lambda_A=\frac{A-2}{A+2}
=-\frac{c(s)^2}{1-c(s)^2}
=\frac1{1-h(r)^2}.
]
This is the standard (S_3)-transform (\lambda\mapsto1/(1-\lambda)) of the parameter (\lambda=h(r)^2) of (E_r). Thus (E_A) is (\mathbb Q(s))-isomorphic to the pullback of (E_r) under (r=2s/(s^2-1)).

**Important limitation.** The map (s\mapsto r) has degree two, not degree one. The function-field extension is
[
\mathbb Q(s)=\mathbb Q(r,\sqrt{1+r^2}).
]
For an elliptic curve (E/\mathbb Q(r)), rank after this quadratic extension is the sum of the rank over (\mathbb Q(r)) and the rank of its quadratic twist by (1+r^2) over (\mathbb Q(r)) (over the corresponding constant algebraic closure as well). Therefore M-204's geometric rank-zero theorem for (E_r/\overline{\mathbb Q}(r)) does **not** by itself prove rank zero for Peschmann's (E_A/\overline{\mathbb Q}(s)). The missing anti-invariant/twist rank must be computed or bounded.

This is a concrete bridge between the two projects and a high-priority follow-up: determine the rank of the (1+r^2)-twist of (E_r) over (\overline{\mathbb Q}(r)), and compare its elliptic surface with the factors already present in the M-204 five-factor decomposition.

## 3. Relation of the M-205/M-207 torsion work to Peschmann

Peschmann's Theorem 5.4 studies the translation Kummer character
[
\chi_f(T)=[f(P+T)/f(P)]
\]
on the generic torsion subgroup of (E_A), and proves nontriviality for order-four (T). This is directly relevant prior art for any claim that order-four torsion is obstructed by a square-lifting character.

Our M-205/M-207 results address a different, more specialized statement in the M-204 family: for every nondegenerate rational specialization (r\in\mathbb Q\setminus\{0,\pm1\}), all eight torsion points on (E_r) have been treated as possible images of rational points on the genus-two quotient (D_r). The identity and order-four cases are excluded uniformly by exact rational-point arguments; the three nonzero 2-torsion points have only degenerate preimages.

The M-207 auxiliary elliptic curve (Y^2=u^3+u^2-u) is not, from the comparison made here, identified with Peschmann's (E_A). Nor have we identified the M-206 genus-three fibre product with Peschmann's proposed genus-five cover (C_{T_4}). Thus:
- the general idea “order-four torsion plus a Kummer/square-lift obstruction” is already in Peschmann;
- the exact uniform specialization theorem proved in M-207 may be a distinct strengthening in a related but not yet fully identified model;
- no novelty or priority claim is made until the covers, maps, and function fields are compared explicitly.

## 4. Relation of M-204's genus-five curve to Cipollini's genus-five curve

Cipollini's direct necessary curve (C_{U,V,W}) is a ((\mathbb Z/2)^3)-cover of the (T)-line branched at (\pm iU,\pm iV,\pm iW). M-204's curve (C_r) is another ((\mathbb Z/2)^3)-cover of a rational parameter line, with branch values (in the displayed (y)-coordinate)
[
\pm1,\qquad \pm h/z,\qquad y^2=-z^2/(1-z^2).
]
These displayed branch configurations are different. That observation alone does not rule out an abstract isomorphism of the genus-five curves, since it does not prove uniqueness of the displayed degree-eight maps. No birational or isogeny identification of the two genus-five curves has been established.

Cipollini's methods are nevertheless relevant as a methodological reference. In particular, the final 120 fibres are treated with a correlated (p)-adic height/Kummer sieve on the direct genus-five curve, retaining every local disk and using exact congruences rather than bounded point searches. This is a candidate toolkit for future special-fibre work, but a transfer to M-204's (C_r/D_r) requires an explicit map and compatible Mordell–Weil data; it is not automatic.

## 5. Consequences for the project's claims and next work

1. Do not present genus-three elliptic quotients, a 4-torsion Kummer obstruction, torsion-intersection arguments, or bounded-fibre elimination as novel in isolation. They are established in the cited Peschmann/Cipollini literature.
2. The M-204 geometric rank-zero computation is not yet the same as Peschmann's generic-rank problem because the explicit parameter map is quadratic. Compute the associated quadratic-twist rank.
3. Compare M-206/M-207's square-lift genus-three curve with the Kummer cover (C_{T_4}) from Peschmann §8. A birational map, quotient map, or proof of non-isomorphism would settle the main novelty question for this branch.
4. Compare the M-204 genus-five curve with (C_{U,V,W}) at the level of function fields and Jacobian factors; do not infer equivalence from matching genus or cover degree.
5. For the remaining specialized non-torsion points on (E_r), study whether Cipollini's exact Mordell–Weil/Kummer and (p)-adic height framework can be adapted. Any such adaptation needs its own explicit rank, local, and completeness certificates.
6. All 2,040 fibres with (m\le100) have been treated by the two cited bounded-fibre papers. This is useful prior art but leaves all fibres with (m>100) and the global perfect-cuboid problem unresolved.

## 6. Source links

- Peschmann paper 1: https://arxiv.org/abs/2604.09328
- Peschmann paper 3: https://arxiv.org/abs/2604.28072
- Cipollini: https://arxiv.org/abs/2609.14526
- Peschmann scripts: https://github.com/renpe/euler-brick-obstructions
- Cipollini scripts/data: https://github.com/mrricky22/968-fibers


## 2.1. Geometric rank zero after the quadratic base change

The local fibre calculation sharpens the preceding rank comparison all the way to rank zero.

The map
[
r=\frac{2s}{s^2-1}
]
has degree two and is branched over (r=\pm i). The M-204 elliptic surface
[
E_r:Y^2=X(X-1)(X-h(r)^2)
]
has six multiplicative fibres of type (I_4), at (r=0,\infty,\pm1,\pm i). This follows directly from the Legendre discriminant
[
\Delta=16\lambda^2(1-\lambda)^2,\qquad \lambda=h(r)^2,
]
together with the fact that (c_4=16(1-\lambda+\lambda^2)) is a unit at the relevant local minimal models. At (r=0,\infty), (1-\lambda) has order two; at (r=\pm i), (lambda) has order two; and at (r=\pm1), (1/\lambda) has order two after the standard Legendre change of model. In each case the minimal discriminant has valuation four and (c_4) is a unit.

Under the degree-two base change:
- the four unramified singular values (0,\infty,1,-1) each have two preimages, giving eight (I_4) fibres;
- the two ramified values (i,-i) each have one ramified preimage. A ramified base change of index two sends a multiplicative (I_4) fibre to (I_8).

There are no other singular fibres, since the original elliptic surface is smooth away from those six values and base change preserves smoothness there. The relatively minimal base-changed surface therefore has fibre configuration
[
I_4^8 I_8^2.
]
Its Euler number is (8\cdot4+2\cdot8=48), so (chi(\mathcal O)=48/12=4). For a relatively minimal elliptic surface with section over (mathbb P^1), (q=0), (p_g=\chi(\mathcal O)-1=3), and
[
h^{1,1}=b_2-2p_g=(48-2)-6=40.
]
The reducible-fibre root lattice is (A_3^8\oplus A_7^2), of rank
[
8\cdot3+2\cdot7=38.
]
Shioda–Tate gives
[
\rho=2+38+\operatorname{rank}E_A(\overline{\mathbb Q}(s)).
]
Since (\rho\le h^{1,1}=40), the geometric Mordell–Weil rank is at most zero, hence exactly zero:
[
\boxed{\operatorname{rank}E_A(\overline{\mathbb Q}(s))=0.}
]

This appears to close the generic-rank gap identified in Peschmann §4.3 for the distinguished quotient (E_A). The argument is geometric, not a specialization heuristic. It does not settle the ranks of (E'_A,E''_A), the residual Kummer descent class on (E_A), or the genus-five Prym problem. The proof depends on the exact Legendre identification in §2 and the local fibre analysis above; those identities and fibre types should be independently checked in the dedicated M-209 proof note before treating the result as fully audited.
