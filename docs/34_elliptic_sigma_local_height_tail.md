# Elliptic sigma-function route to the uniform height tail

Date: 2026-12-08

## 1. The exact object in the terminal sieve

Cipollini's equation (9) on the genus-five curve is
\[
\rho(T)=\lambda_B(P_B(T))-\lambda_C(P_C(T))
-\alpha_B L_B(P_B(T))^2+\alpha_C L_C(P_C(T))^2.
\]
Here \(P_B,P_C\) are points on two split elliptic quotients, \(L_B,L_C\) are their elliptic abelian logarithms, and
\(\alpha_i=h_p(G_i)/L_i(G_i)^2\) for chosen non-torsion generators. The right-hand side of the height equation is a finite target set from the bad-prime calculation. Thus the all-order tail question is specifically a coefficient bound for two local elliptic height functions and two squared elliptic logarithms, pulled back to the same curve disk.

This structure is more useful than treating \(\rho\) as an arbitrary analytic function.

## 2. Literature identity for the local height

Francesca Bianchi, *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture*, arXiv:1904.04622v2, gives the relevant elliptic local-height identities.

For good ordinary reduction, on the formal group,
\[
\lambda_p(P)=-2\log_p(\sigma_p(P)),
\]
where \(\sigma_p(t)=t+\cdots\) is the Mazur--Tate \(p\)-adic sigma function and \(t=-x/y\) is the formal parameter. The local-height multiplication formula is
\[
\lambda_p([m]P)=m^2\lambda_p(P)-2\log_p(f_m(P)),
\]
with \(f_m\) the \(m\)-th division polynomial (up to the fixed normalization convention). Bianchi also explains that on a residue disk the local expansions of \(\sigma_p([m]P)\) and \(f_m(P)\) have precisely the same zeros, with the same multiplicity one. See her Proposition 2.5 and the discussion around the sigma/division-polynomial replacement in §4.1.

Consequently, on a residue disk \(D\) whose reduced point \(\bar P_0\) has order \(m\) prime to \(p\), \([m]P\) lies in the formal group throughout \(D\), and
\[
\lambda_p(P)=-\frac{2}{m^2}
 \log_p\!\left(\frac{\sigma_p(t([m]P))}{f_m(P)}\right).
\]
The quotient is an analytic unit on the disk: the numerator and denominator have the same simple zero divisor there. With integral good-ordinary sigma and an integral local parameter, Weierstrass preparation gives an integral analytic unit after cancellation of that common divisor. Its logarithm therefore has the standard coefficient loss of a single logarithm:
\[
v_p([s^N]\log U(s))\ge -\lfloor\log_p(N+1)\rfloor
\]
for \(U(s)\in 1+s\mathbb Z_p[[s]]\). Since \(p\nmid m\), the factor \(2/m^2\) costs no \(p\)-adic valuation for odd \(p\).

This is the key local normal form to verify on Cipollini's accepted finite charts. It also resolves the apparent singularity of \(\log\sigma_p(t)\) at the origin: the division-polynomial factor cancels it before taking the logarithm.

## 3. Concrete finite-field check for (38,29)

For \((m,n)=(38,29)\),
\[
U=603,\qquad V=2204,\qquad W=2285.
\]
The two quotient curves in the terminal row are
\[
E_{UV}:y^2=x(x+U^2)(x+V^2),\qquad
E_{UW}:y^2=x(x+U^2)(x+W^2).
\]

Direct finite-field point counts give:

| prime | quotient | residues of the two parameters | discriminant factor \(A^2-B^2\) mod \(p\) | \(\#E(\mathbb F_p)\) |
|---|---|---:|---:|---:|
| 11 | \(E_{UV}\) | \(U=9,V=4\) | 10 | 8 |
| 11 | \(E_{UW}\) | \(U=9,W=8\) | 6 | 16 |
| 13 | \(E_{UV}\) | \(U=5,V=7\) | 2 | 16 |
| 13 | \(E_{UW}\) | \(U=5,W=10\) | 3 | 16 |

All four curves have good reduction, and all four group orders are prime to \(p\). Their traces are respectively \(4,-4,-2,-2\), so all four reductions are ordinary. Therefore, for every finite residue point on either quotient at either sieve prime, its reduction order \(m\) divides the displayed group order and is prime to \(p\). This removes the potentially serious \(p\)-divisibility loss in the multiplication-by-\(m\) sigma formula, uniformly over all finite residue disks.

The point counts can be reproduced by summing \(1+\chi(x(x+A^2)(x+B^2))\) over \(x\in\mathbb F_p\), with the point at infinity added.

## 4. Coefficient budget for \(\rho\)

On a finite residue disk, if the sigma/division-polynomial quotient above is an integral unit for each quotient, the two local-height terms are logarithms of integral units times \(p\)-adic units. Their coefficient losses are at most one logarithmic loss each.

The abelian logarithm \(L_i(P_i(s))\), after multiplying by the prime-to-\(p\) order of the reduced point to enter the formal group, is a formal-group logarithm. Its degree-\(j\) coefficient has valuation at least \(-v_p(j)\). Thus
\[
v_p([s^N]L_i(P_i(s))^2)\ge
-2\lfloor\log_p(N+1)\rfloor.
\]
It follows that the target estimate
\[
v_p([s^N]\rho)\ge -4-2\lfloor\log_p(N+1)\rfloor
\]
is implied if the two fixed coefficients satisfy
\[
v_p(\alpha_B)\ge -4,\qquad v_p(\alpha_C)\ge -4,
\]
and the local chart substitutions and sigma/division-polynomial unit quotients are integral. The local-height terms themselves fit within this same budget. More generally, the exact condition is that the minimum valuation of all fixed prefactors in the four summands is at least \(-4\).

At infinity, the individual local heights have logarithmic singularities because both elliptic points tend to \(O\), but their difference is regular. Put \(z=1/T\) and write
\[
y_i=T\,s_i(z),\qquad s_i(z)^2=1+d_i^2z^2,\quad s_i(0)\in\{\pm1\}.
\]
For \(P_{ij}=(T^2,T y_i y_j)\), the elliptic formal parameter is
\[
t_{ij}=-x/y=-z/(s_i(z)s_j(z)).
\]
Hence the ratio \(t_B/t_C\) is an integral analytic unit at \(z=0\), and so is
\(\sigma_p(t_B)/\sigma_p(t_C)\). The difference
\(\lambda_B(P_B)-\lambda_C(P_C)=-2\log_p(\sigma_p(t_B)/\sigma_p(t_C))\)
is therefore a logarithm of an integral unit. The elliptic logarithms themselves vanish analytically at \(O\), so their squares are regular. This gives a candidate uniform treatment of the infinity chart, subject to checking the exact pair of quotient maps and chosen signs.

At a branch disk, \(T\) may not be a valid local parameter on the genus-five curve. The local parameter must be taken on the curve (for example one of the \(y_i\)); the quotient maps must then be checked to have integral expansions. No claim of chart uniformity is made until that is done.

## 5. Remaining exact obligations

1. Verify that Cipollini's \(\lambda_i\) and \(L_i\) use exactly the local-height and abelian-logarithm normalizations above; record any scalar conversion.
2. Extract the exact \(\alpha_{UV},\alpha_{UW}\) values (or enough exact \(p\)-adic precision to determine their valuations) for \(p=11,13\). The sufficient threshold remains \(v_p(\alpha_i)\ge-4\), after all normalization factors are included. No generic rank-one argument alone supplies this bound: the denominator \(\log_p(G)^2\) can be unusually \(p\)-divisible, so the actual generators and height normalization matter.
3. Verify integrality of the cancelled sigma/division-polynomial unit in the exact minimal models and invariant-differential normalizations used in the package. The prime-to-\(p\) reduction orders needed for this step have been exhaustively computed: \(m=2\) on all eight finite disks at \(p=11\); at \(p=13\), \(m=2,4\) on the \(UV\) disks and \(m=2\) on the \(UW\) disks.
4. Verify that the quotient maps and local parameters in the package agree with the integral finite-chart formulas. The genus-five model is smooth at 11 and 13, and the explicit maps \(P_{ij}=(T^2,T y_i y_j)\) are integral; their pullbacks remain integral at the ramification points. The finite branch-disk order enumeration is included in the script.
5. Close the infinity cancellation using the exact quotient-pair signs and height/differential normalizations in the package.
6. Only after these checks pass, compare the reconstructed coefficient proof with the companion derivation and then repeat the audit on the other seven terminal fibers. Do not assume their reduction-order or scalar bounds are the same.

## 6. Assessment

The finite-disk part is now substantially narrowed: the exact Bianchi residue-disk identity applies with prime-to-\(p\) multiplication indices on every finite disk, and the quotient maps are integral on the smooth finite model, including branch points. The remaining load-bearing checks are the normalization-aware \(\alpha_i\) valuations, integrality of the cancelled unit in those exact models, and the infinity-chart cancellation. This is not yet an all-order tail proof, but the finite/branch geometry is no longer an open search problem.


## References and normalization notes

- F. Bianchi, *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture*, arXiv:1904.04622v2, Proposition 2.5 and §2.1.2 for the ordinary local-height/sigma formula; §4.1 for the common-zero comparison of \(\sigma_p([m]Q)\) and \(f_m(Q)\).
- B. Mazur, W. Stein, and J. Tate, *Computation of p-adic heights and log convergence*, Doc. Math. (Extra Volume, 2006), especially the theorem characterizing \(\sigma(t)=t+\cdots\in t\mathbb Z_p[[t]]\) at good ordinary primes. Sage's padic_sigma reference documents the same integral output convention for a minimal model at a good ordinary prime.
- The local-height formula must be transported to Cipollini's chosen invariant differentials and logarithm conventions. Any change of invariant differential rescales the formal parameter and sigma normalization; any height normalization rescales the displayed fixed prefactor. Those are included in the still-open scalar-budget check, not silently assumed to be units.

The finite-field counts in §3 are independently reproducible with [scripts/check_38_29_quotient_reductions.py](../scripts/check_38_29_quotient_reductions.py), which asserts good reduction, ordinarity, the exact group orders, and (p\nmid\#E(\mathbb F_p)).


### Stronger disk-by-disk finite-field check

The script now enumerates every affine \(\mathbb F_p\)-point of the genus-five fiber, not just the ambient elliptic groups. It computes the actual orders of the induced quotient points
\[
P_{UV}=(T^2,T y_Uy_V),\qquad P_{UW}=(T^2,T y_Uy_W).
\]
The exact distributions are:
- \(p=11\): eight affine curve points; all eight give order \(2\) on both quotients.
- \(p=13\): sixteen affine curve points; the \(UV\)-quotient orders are \(2\) (eight points) and \(4\) (eight points), while all sixteen \(UW\)-quotient points have order \(2\).

The smooth projective curve has eight rational points at infinity, treated separately by the sigma-ratio cancellation in §4. Thus every finite residue disk of the genus-five curve at these two primes has an explicitly checked, prime-to-\(p\) multiplication index: \(m=2\) at \(p=11\), and \(m\in\{2,4\}\) for \(UV\) and \(m=2\) for \(UW\) at \(p=13\). This is stronger than merely knowing \(p\nmid\#E(\mathbb F_p)\), and directly matches the local-disk parameterization needed by the sieve.


### Branch-disk simplification

The finite-disk argument is naturally made on the elliptic quotient, then pulled back to the genus-five curve. On the finite affine chart the quotient maps are given by the integral formulas
\[
P_{ij}=(T^2,T y_i y_j).
\]
At \(p=11,13\), the genus-five model has good reduction: \(U,V,W\) are nonzero modulo \(p\), and \(U^2,V^2,W^2\) are pairwise distinct modulo \(p\), so its six branch values remain distinct. The enumeration in the script covers every affine \(\mathbb F_p\)-point of this smooth model. Each such point maps into an elliptic residue disk whose reduction order is \(2\) or \(4\), as listed above.

Therefore the local sigma/division-polynomial unit on the elliptic residue disk can be pulled back through \(P_{ij}\). Since the map is given by integral functions on the finite affine chart, the pullback remains an integral analytic unit even when the map is ramified at a branch point. In particular, branch points do not require a separate nonintegral change from \(T\) to a square-root parameter for the coefficient estimate; they require only that the quotient map be used as a morphism on the integral model. The explicit formulas provide that on the finite chart.

Likewise, the elliptic abelian logarithm pulls back integrally: on each finite disk,
\[
L_i(P_i)=m_i^{-1}\log_{\widehat E_i}([m_i]P_i),
\]
where \(m_i\in\{2,4\}\) is a \(p\)-adic unit and \([m_i]P_i\) lies in the formal group. The formal logarithm has coefficient loss at most \(v_p(n)\), and composition with the integral quotient map preserves the bound.

This reduces the finite/branch chart obligation to checking the local model and normalizations, rather than computing a separate series at each branch. Infinity remains separate because the quotient points map to \(O\) there and the two singular local heights must be cancelled against each other.


## 7. Exact residue-disk identity from Bianchi (important sharpening)

Bianchi's paper gives the precise identity needed here, not merely the formal-group formula. In §4.1, equation (11), for a good ordinary prime and a residue disk represented by \(Q\), choose \(m\) prime to \(p\) such that \(m\overline Q=O\) (one may take \(m=\operatorname{ord}(\overline Q)\)). Then
\[
\lambda_p(Q)=
-\frac{2}{m^2}\log_p\!\left(
\frac{\sigma_p^{(\gamma)}(mQ)}{f_m(Q)}
\right),
\]
where \(\sigma_p^{(\gamma)}\) is the sigma function associated to the local height splitting. In the ordinary case, \(\gamma\) is the unit-root Frobenius constant and this is the Mazur–Tate sigma function. The formula is Bianchi's equation (11), derived from Proposition 2.5 and the quasi-quadratic multiplication law. Bianchi notes that the numerator and denominator have precisely the same zeros, each with multiplicity one, so the quotient gives the analytic expression throughout the entire residue disk. Her footnote 7 explicitly recommends using the order of the reduced point for \(m\), which is exactly the disk-by-disk integer enumerated by our script.

This clarifies the role of the gamma parameter: the local height \(\lambda_p\) already includes the \(\gamma\operatorname{Log}^2\) term in the Coleman-integral representation. The identity above expresses that *whole local height* as one logarithm of a sigma/division-polynomial quotient. In Cipollini's equation (9), the separate \(\alpha_i L_i^2\) terms are then additional global-rank-one corrections; they are not to be absorbed into \(\gamma\) without checking the height conventions.

For an integral coefficient statement, one must still check the local model and the exact differential normalization. On a minimal good ordinary model, \(\sigma_p^{(\gamma)}(t)=t+\cdots\) has integral coefficients. Since \(m\) is prime to \(p\), multiplication by \(m\) is étale on the special fiber; at a residue point killed by \(m\), both numerator and denominator vanish simply. Their quotient after cancellation is therefore an integral analytic unit, after dividing by its constant unit. Its logarithm has degree-\(N\) coefficient valuation at least \(-\lfloor\log_p(N+1)\rfloor\).

For the two \((38,29)\) quotients, the finite-disk orders found above are all \(m=2\) at \(p=11\), and \(m=2\) or \(4\) at \(p=13\). Thus the exact hypotheses \(p\nmid m\) hold on every finite disk. The remaining independent coefficient-budget check is the valuation of the global rank-one scalars \(\alpha_{UV},\alpha_{UW}\), with the sufficient threshold \(v_p(\alpha_i)\ge-4\). No numerical value for these scalars is asserted here.

**Reference:** F. Bianchi, *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture*, Algebra & Number Theory 14 (2020), no. 9, 2369–2416, arXiv:1904.04622v2, Proposition 2.5, §2.1.2, and §4.1, equation (11), especially footnote 7.


## 8. Conditional all-order coefficient lemma

Here is the coefficient argument in a form that can be checked chart by chart.

**Lemma (formal-log coefficient bound on a residue disk).** Let
\[
u(s)\in p\mathbb Z_p+s\mathbb Z_p[[s]],\qquad
\ell(t)=\sum_{n\ge1}\frac{b_n}{n}t^n,\quad b_n\in\mathbb Z_p.
\]
Then for every \(N\ge1\),
\[
v_p([s^N]\ell(u(s)))\ge-\lfloor\log_p(N+1)\rfloor.
\]
Indeed, for \(n\le N\), the coefficient of \(s^N\) in \(u(s)^n\) is integral and division by \(n\) costs at most \(\lfloor\log_p N\rfloor\). For \(n>N\), at least \(n-N\) factors in every contribution to \([s^N]u(s)^n\) come from the constant term of \(u\), so that coefficient has valuation at least \(n-N\). After division by \(n\), this is still at least \(-\lfloor\log_p(N+1)\rfloor\). The sum converges \(p\)-adically.

Likewise, if \(U(s)\in1+s\mathbb Z_p[[s]]\), then
\[
v_p([s^N]\log U(s))\ge-\lfloor\log_p N\rfloor.
\]
This follows by expanding \(\log U=\sum_{k\ge1}(-1)^{k+1}(U-1)^k/k\); only \(k\le N\) contribute to degree \(N\).

For a finite residue disk on \(C_{U,V,W}\), let \(m_i\in\{2,4\}\) be the order of the reduced quotient point and let \(s\) be an integral local parameter on the genus-five curve. The quotient map is integral, and
\[
u_i(s)=t_i([m_i]P_i(s))\in p\mathbb Z_p+s\mathbb Z_p[[s]].
\]
Since \(m_i\) is a \(p\)-adic unit,
\[
L_i(P_i(s))=m_i^{-1}\ell_i(u_i(s))
\]
has the coefficient bound in the lemma. Consequently
\[
v_p([s^N]L_i(P_i(s))^2)
\ge-2\lfloor\log_p(N+1)\rfloor.
\]
Bianchi's residue-disk identity expresses \(\lambda_i(P_i(s))\) as the logarithm of the cancelled sigma/division-polynomial unit. If that unit is in \(1+s\mathbb Z_p[[s]]\) after its constant is normalized, its degree-\(N\) coefficient has valuation at least \(-\lfloor\log_p N\rfloor\).

It follows that on every finite disk, if
\[
v_p(\alpha_{UV})\ge-4,\qquad
v_p(\alpha_{UW})\ge-4,
\]
then
\[
v_p([s^N]\rho)\ge-4-2\lfloor\log_p(N+1)\rfloor.
\]
The local-height terms satisfy the stronger one-log bound and hence fit inside this budget.

At infinity, write \(z=1/T\), \(t_{UV}=-z/(s_U s_V)\), and \(t_{UW}=-z/(s_U s_W)\). Since \(\sigma_i(t)=tS_i(t)\) with \(S_i\in1+t\mathbb Z_p[[t]]\), the ratio \(\sigma_{UV}(t_{UV})/\sigma_{UW}(t_{UW})\) is an integral unit after its constant \(\pm1\) is normalized. Its logarithm obeys the one-log bound. Each \(L_i=\ell_i(t_i(z))\) obeys the formal-log lemma with \(u_i(z)\in z\mathbb Z_p[[z]]\), so the same two-log bound applies. Thus the identical coefficient estimate holds at infinity under the same \(\alpha_i\) and normalization conditions.

**What is still conditional:** the exact \(\alpha_i\) valuations, the invariant-differential/height normalization match, and the integral-unit assertion for each cancelled quotient in the precise minimal model. The lemma itself is all-order and does not require numerical truncation.


### Integral-unit cancellation on an elliptic residue disk

The unit assertion can be justified locally before pulling back to the genus-five curve. Let \(\bar Q\in E(\mathbb F_p)\) have order \(m\) with \(p\nmid m\). Good reduction and the étaleness of \(E[m]\) imply that there is a unique \(m\)-torsion lift \(Q_0\) in the residue disk of \(\bar Q\). In an integral local parameter \(r\) centered at \(Q_0\), the functions
\[
N(r)=\sigma_p^{(\gamma)}(t([m]Q(r))),\qquad
D(r)=f_m(Q(r))
\]
belong to \(\mathbb Z_p[[r]]\). Both vanish to order one: multiplication by \(m\) is étale, the sigma series begins with \(t\), and the division polynomial has a simple zero at every prime-to-\(p\) torsion point. Their linear coefficients are units. Hence
\[
N(r)=rN_1(r),\qquad D(r)=rD_1(r),
\quad N_1,D_1\in\mathbb Z_p[[r]]^\times,
\]
and \(N/D=N_1/D_1\in\mathbb Z_p[[r]]^\times\). After dividing by its constant unit, it lies in \(1+r\mathbb Z_p[[r]]\). If the genus-five-to-elliptic map is ramified, the quotient is simply composed with the integral local map; a unit remains a unit. At the rational branch disks at \(p=13\), the ramification index is 2, which is tame.

This supplies the integral-unit step for the finite charts, provided the exact Weierstrass differential and sigma normalization in the companion agree with the minimal good ordinary model. It also explains why the common-zero cancellation is stronger than mere analytic continuation: it gives integral coefficients after cancellation.


### Integral sigma-series reference

For the coefficient argument, the integral-series input is explicit in David Harvey, *Efficient computation of p-adic heights*, Theorem 2: for good ordinary reduction the Mazur–Tate sigma function is a series \(\sigma_p(t)\in\mathbb Z_p[[t]]\), with \(t=-x/y\). This complements Bianchi's residue-disk identity: Bianchi supplies the analytic quotient on the whole disk; Harvey supplies the integral coefficient ring for the formal sigma series. The exact invariant differential and minimal-model convention must still agree with the companion's implementation.


### Coefficient-bound clarification: finite-disk logarithms have a constant term

On a finite residue disk, \(L_i(P_i(s))\) need not vanish at the disk center. The product estimate must therefore include the constant term rather than silently treating the logarithm as a series in \(s\) with zero constant term. Write
\[
L_i(P_i(s))=c_i+\widetilde L_i(s),\qquad
\widetilde L_i(s)\in s\mathbb Q_p[[s]].
\]
Since \(m_iP_i(0)\) reduces to \(O\), its formal parameter lies in \(p\mathbb Z_p\); the formal-log lemma gives \(c_i\in p\mathbb Z_p\). For \(N\ge1\),
\[
[s^N]L_i(P_i(s))^2
=2c_i[s^N]\widetilde L_i(s)
+\sum_{j=1}^{N-1}[s^j]\widetilde L_i(s)\,[s^{N-j}]\widetilde L_i(s).
\]
The first term has valuation at least \(1-\lfloor\log_p(N+1)\rfloor\); the convolution has valuation at least \(-2\lfloor\log_p(N+1)\rfloor\). Thus the claimed two-logarithm bound remains valid, now with the constant term explicitly accounted for. At infinity the logarithms do vanish at \(z=0\), but the same bound applies.


### Exact support of the finite residue disks

A further refinement of the enumeration records the \(T\)-coordinates themselves:
- At \(p=11\), all eight affine points have \(T=0\). There are no other affine residue disks.
- At \(p=13\), the eight points with \(T=0\) are joined by exactly eight more points: four at \(T=2\) and four at \(T=-2\equiv11\pmod{13}\). These are precisely the rational \(W\)-branch points, since \(T^2+W^2=0\) there. No other finite \(T\)-coordinate occurs.

Thus the finite-chart audit for these primes is unusually small: at 11 only the eight \(T=0\) boundary disks occur; at 13 the only additional finite disks are the two \(W\)-branch disks. At a \(W\)-branch disk, \(y_W\) is a local parameter; the map to \(E_{UW}\) is unramified to first order, while the map to \(E_{UV}\) is ramified of order 2. Since 2 is a unit at 13, the pullback of the cancelled elliptic unit and of the formal logarithm remains integral. The script now asserts the exact \(T\)-support as well as the quotient-point order distributions.


The order data can be refined by \(T\)-stratum:
| prime | \(T\) | number of curve points | order on \(E_{UV}\) | order on \(E_{UW}\) |
|---|---:|---:|---:|---:|
| 11 | 0 | 8 | 2 (all) | 2 (all) |
| 13 | 0 | 8 | 2 (all) | 2 (all) |
| 13 | 2 or 11 | 4 at each value | 4 (all) | 2 (all) |

So the two nonzero \(T\)-strata at 13 are precisely the tame \(W\)-branch disks, and their quotient reduction orders are explicitly \(4\) and \(2\), respectively. This makes the local multiplication indices completely transparent.


### Explicit integral local parameters for all finite strata

At \(T=0\), each of the eight residue points is described by
\[
y_d(T)=\epsilon_d d\left(1+\frac{T^2}{d^2}\right)^{1/2},
\qquad \epsilon_d\in\{\pm1\},\quad d\in\{U,V,W\}.
\]
Since \(d\) is a \(p\)-adic unit at 11 and 13, the binomial series has coefficients in \(\mathbb Z_p\), and \(T\) is an integral local parameter.

At a \(W\)-branch point for \(p=13\), choose \(\iota\in\mathbb Z_{13}\) with \(\iota^2=-1\) and \(T_0=\pm\iota W\), with residue \(T_0\equiv\pm2\pmod{13}\). Set \(s=y_W\). Then
\[
T(s)=T_0\left(1+\frac{s^2}{T_0^2}\right)^{1/2},
\qquad
y_U(s)^2=T_0^2+U^2+s^2,\quad
y_V(s)^2=T_0^2+V^2+s^2.
\]
The last two square roots have nonzero residues at these points, so Hensel's lemma gives integral power series in \(s^2\). Consequently \(P_{UV}\) is an even series in \(s\) (ramification index 2), while the \(Y\)-coordinate of \(P_{UW}\) is \(T(s)y_U(s)s\), with unit linear coefficient (unramified map). This explicitly verifies the tame integral pullback at both \(W\)-branch disks.

At infinity, \(z=1/T\) and
\[
y_d/T=\epsilon_d(1+d^2z^2)^{1/2}\in\mathbb Z_p[[z]]^\times.
\]
Thus the formal parameters \(t_{ij}=-z/(s_i s_j)\) are integral series with unit linear coefficient, and the sigma-ratio argument in §4 is an integral-unit calculation.


## 9. Height-normalization reconciliation (corrected)

A direct comparison of the defining formulas corrects the provisional warning that mixing Bianchi's and Harvey's conventions necessarily costs one factor of \(p\). It does **not**.

Bianchi defines her global cyclotomic height by
\[
h_p^{\mathrm{Bia}}=(-2p)\,h_p^{\mathrm{MST06}}
\]
(Theorem 1.7, p. 2373). Harvey states that his computational height is the height of Mazur--Stein--Tate [7] multiplied by \(2p\) (Theorem 3 discussion, p. 46), and on the formal subgroup gives
\[
h_p^{\mathrm{Har}}(P)=2\log_p\!\left(\frac{\sigma_p(P)}{d(P)}\right).
\]
Thus the two cited conventions differ by a **sign**, not by a factor of \(p\):
\[
h_p^{\mathrm{Bia}}=-h_p^{\mathrm{Har}}
\]
when the underlying MST06 convention and the local/global decomposition are identified as in those papers. At \(p=11,13\), this sign does not affect any valuation, and \(2\) is a \(p\)-adic unit. In particular, the earlier statement that switching between these two published normalizations could shift \(v_p(\alpha_i)\) by one was incorrect and is withdrawn.

Bianchi's local sigma formula is
\[
\lambda_p(Q)=-\frac{2}{m^2}
\log_p\!\left(\frac{\sigma_p^{(\gamma)}(mQ)}{f_m(Q)}\right).
\]
Harvey's formula on the formal subgroup has the opposite sign in the displayed global-height convention. This is consistent with the sign difference above; it is not evidence of an extra factor \(p\) in the local term. Sage's padic_height_via_multiply documentation separately describes its sign and factor conventions relative to the p-adic BSD normalization, so the exact routine used by the companion should still be identified. But the Harvey-vs-Bianchi comparison alone supplies no one-unit valuation penalty.

**Corrected consequence for the tail audit.** The normalization issue is now primarily a sign / model / differential compatibility check. The \(\alpha_i\) valuation condition is unchanged by the Bianchi-Harvey sign. The remaining arithmetic task is still to obtain the actual \(h_p(G_i)\) and \(\log_p(G_i)\) at adequate precision, and verify the companion uses the same invariant differential and height convention in both the global scalar and local sigma expression. No value or valuation of \(\alpha_i\) has yet been certified.

**References:** Bianchi, *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture*, Theorem 1.7 and §4.1; Harvey, *Efficient computation of p-adic heights*, pp. 45–46, especially the normalization paragraph and equation (2); SageMath documentation for padic_height_via_multiply.


### Sage implementation cross-check

The Sage source for padic_height_via_multiply (the routine documented for good ordinary primes and attributed to Harvey's point-multiplication algorithm) forms the sigma value and returns
\[
-\frac{2}{n^2}\log_p(\text{sigma-value}),
\]
with the multiplication factors included in \(n\). The source comment says the minus sign was changed to make the result correct for the \(p\)-adic BSD normalization. This matches the sign and factor \(2\) in Bianchi's local sigma formula on the formal subgroup, rather than introducing a new factor \(p\). The current Sage source available for inspection is 10.10; Sage 9.4/10.8 documentation records the same routine and normalization description. The package reports SageMath 10.9, so the 10.9 source should be treated as the relevant version to verify if the companion calls this routine directly. The package's actual call site is not visible in the public ZIP-only repository, so this is a strong convention match, not proof of the companion's implementation path.


## 2026-12-12 update: scalar budget has a uniform integrality proof

The earlier statement in §§4–6 that the exact values of \(\alpha_{UV,p},\alpha_{UW,p}\) are the decisive remaining arithmetic input is superseded for the *lower-bound requirement*. The global local-height decomposition gives a direct p-integrality criterion: if \(p\nmid\#E(\mathbb F_p)\) and every bad-prime component-correction denominator is a p-adic unit, then
\[
\log_p(P),h_p(P)\in p\mathbb Z_p,
\qquad
v_p\!\left(h_p(P)/\log_p(P)^2\right)\ge-1
\]
under the standard normalization. For all 38 curve/prime combinations in the eight rank-one rows of Table (14), the point counts, ordinarity, odd component indices, and 2-adic index possibilities have now been checked. The documented \(\pm2p\) height normalization only strengthens the bound; even one inverse factor of p would leave the valuation at least -2, still above -4.

Thus exact generator coordinates and exact alpha digits are not needed to establish the coefficient-budget hypothesis, once the package normalization is matched. See [docs/69](69_general_rank_one_height_scalar_integrality_criterion.md) for the general criterion and the full 38-row arithmetic record, and [scripts/check_rank1_height_scalar_integrality.py](../scripts/check_rank1_height_scalar_integrality.py) for the reproducible checker.

This closes the scalar *inequality* conditionally. It does not close the infinity-chart sign/differential comparison or the retained-polynomial precision propagation, and it does not replace those obligations with a numerical computation.
