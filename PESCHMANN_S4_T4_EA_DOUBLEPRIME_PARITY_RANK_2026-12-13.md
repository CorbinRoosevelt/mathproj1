> **SUPERSEDED BY AN EXACT RANK COMPUTATION (2026-12-13).** The claimed root number -1 and the resulting parity discussion below contain an incorrect 2-adic local-root-number calculation. On the explicit minimal model [1,-144,0,1548,396], PARI/GP 2.17.3 gives global root number +1 and exact 2-descent output [0,0,2,[]], proving rank E_A''(Q)=0. See [the exact rank certificate](PESCHMANN_S4_EA_DOUBLE_PRIME_EXACT_RANK_2026-12-13.md) and [the successful reproducible workflow](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49157175238). The historical analysis below is retained for audit only; its root-number and unresolved-rank conclusions must not be used.

# Remaining s=4 elliptic factor: twist relation and root-number parity

Date: 2026-12-13

## Result and scope

For
`E_A'': y^2=(U+289)(U+240)(U-240)`,
the existing 2-isogeny descent proves

$$0 \leq \operatorname{rank} E_A''(\mathbb Q) \leq 2.$$

A new exact calculation shows that E_A'' is the quadratic twist of E_A' by -1, and that both curves have global root number -1. The Dokchitser--Dokchitser 3-parity theorem therefore gives odd 3-infinity-Selmer corank for both curves.

**This does not unconditionally prove that the Mordell--Weil rank of E_A'' is odd.** The difference between the 3-infinity-Selmer corank and the Mordell--Weil rank is the corank of the divisible part of Sha(E_A'')[3-infinity]. Without proving that this divisible part vanishes (for example, by proving finiteness of Sha(E_A'')[3-infinity]), the rank cannot be identified with the Selmer corank. Thus the rank-one conclusion and the genus-five Chabauty condition remain conditional.

## 1. Unconditional 2-isogeny upper bound

Translate x=U+289. Then

$$E_A'': y^2=x(x-49)(x-529)=x^3-578x^2+25921x.$$

Using the kernel at x=0, the exact local 2-isogeny descent in
`scripts/peschmann_s4_t4_rank_bounds.py` gives

$$|\alpha(E_A''(\mathbb Q))|\leq1,\qquad
|\alpha'(E_A''{}'(\mathbb Q))|\leq16.$$

The standard rank formula gives rank at most 0+4-2=2. Surviving covering classes are upper-bound candidates only; they are not asserted to be globally soluble.

## 2. E_A'' is the negative quadratic twist of E_A'

The adjacent factor, translated at its kernel root, is

$$E_A': y^2=x(x+480)(x-49)=x^3+431x^2-23520x.$$

For y^2=x^3+A x^2+B x,

$$c_4=16(A^2-3B),\quad
c_6=-64A^3+288AB,\quad
\Delta=16B^2(A^2-4B).$$

The invariants are:

| Curve | c4 | c6 | Delta |
|---|---:|---:|---:|
| E_A' | 4101136 | -8043521984 | 2476885675622400 |
| E_A'' | 4101136 | +8043521984 | 2476885675622400 |

Thus c4 and Delta agree and c6 changes sign. Since the common j-invariant is neither 0 nor 1728, the curves are quadratic twists by -1.

## 3. Direct root-number calculation

The common invariants factor as

$$\Delta=2^{14}3^2 5^2 7^4 23^4,\qquad
c_4=2^4\cdot13\cdot19717.$$

At the odd bad primes 3, 5, 7, 23, c4 is a unit and Delta is divisible by p, so the reduction is multiplicative.

For E_A', use the correct translated model y^2=x(x+480)(x-49). At the singular point modulo each bad odd prime, the tangent cone is y^2=c z^2. The data are:

| p | double root mod p | c mod p | split? | local root number |
|---:|---:|---:|---|---:|
| 3 | 0 | -49 = 2 | no | +1 |
| 5 | 0 | -49 = 1 | yes | -1 |
| 7 | 0 | 4 | yes | -1 |
| 23 | 3 | 3 | yes | -1 |

So the product of odd finite local root numbers for E_A' is -1.

At 2, v2(c4)=4, v2(c6)=6, v2(Delta)=14, so v2(j)=3*4-14=-2: reduction is additive potentially multiplicative. The local formula is

$$w_2(E)=(-1,-c_6(E))_{\mathbb Q_2}.$$

Since 8043521984=2^6*125680031, with 125680031 congruent to 3 mod 4 and -125680031 congruent to 1 mod 4, the 2-adic local root numbers are

$$w_2(E_A')=-1,\qquad w_2(E_A'')=+1.$$

The real local root number is -1 for both. Hence

$$W(E_A')=(-1)_\infty(-1)_2(-1)_{\{3,5,7,23\}}=-1.$$

The ratio of odd local root numbers under the unramified twist by -1 is the product of Legendre symbols

$$(-1/3)(-1/5)(-1/7)(-1/23)=(-1)(+1)(-1)(-1)=-1.$$

The 2-adic ratio is also -1, so the two ratio contributions cancel:

$$W(E_A'')/W(E_A')=(-1)(-1)=+1.$$

Therefore W(E_A'')=W(E_A')=-1.

The exact invariant and local residue computations are reproduced by
`scripts/peschmann_s4_eadoubleprime_parity.py`.

## 4. What parity gives, and what it does not

Dokchitser--Dokchitser prove that for every elliptic curve over Q and every prime p, the p-infinity-Selmer corank has parity equal to the analytic rank, hence to the root number. Applying this with p=3 gives

$$\operatorname{rk}_3(E_A'/\mathbb Q)
\equiv\operatorname{rk}_3(E_A''/\mathbb Q)
\equiv1\pmod2.$$

Here rk_3(E/Q)=rank E(Q)+corank_{Z_3} Sha(E/Q)[3-infinity]. It is not valid to drop the second term without an additional finiteness/vanishing result.

If Sha(E_A'')[3-infinity] is finite, then the 3-infinity-Selmer corank equals the Mordell--Weil rank. In that case rank E_A'' is odd, and the unconditional upper bound at most 2 forces rank exactly 1. Without that extra hypothesis or an explicit non-torsion rational point, the rank remains unresolved in {0,1,2}.

## 5. Consequence for the genus-five Jacobian

The rational isogeny decomposition is

$$J(C_{T_4})\sim_{\mathbb Q}
E_A\times E_A'\times E_A''\times E_+\times E_-.$$

The four resolved factor ranks are 1, 1, 1, 0, so the unconditional total rank bound remains

$$\operatorname{rank}J(C_{T_4})(\mathbb Q)\leq5.$$

If the missing factor has rank one, then the total rank is four and classical Chabauty applies to the genus-five curve. The actual Chabauty computation and rational-point classification have not been done.

## References

- T. Dokchitser and V. Dokchitser, *On the Birch--Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics 172 (2010), Theorem 1.4: the p-parity theorem for p-infinity-Selmer coranks of all elliptic curves over Q. https://annals.math.princeton.edu/2010/172-1/p11
- L. Cowland Kellock and V. Dokchitser, *Root numbers and parity phenomena*, Bulletin of the London Mathematical Society 55 (2023), Theorem 2.3(vi): w2(E)=(-1,-c6) over Q2 for additive potentially multiplicative reduction. https://doi.org/10.1112/blms.12931
