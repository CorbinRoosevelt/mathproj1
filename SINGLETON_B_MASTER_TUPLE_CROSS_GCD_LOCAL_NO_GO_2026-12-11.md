# Singleton-B character in master-tuple coordinates: exact cross-intersection and local no-go

**Date:** 2026-12-11  
**Classification:** exact master-coordinate translation plus a (p)-adic local no-go. This is not a global parity theorem, a rational-point construction, or an E1/perfect-cuboid result.

## 1. Question

Can the two master-square conditions for a perfect cuboid force the exceptional singleton-(B) Kummer character
[
\eta_B(p)=v_p(E+G)\pmod2
]
to be even?

**Answer in the local/master-equation setting: no.** The character has an exact description as the parity of one factor valuation in (U^2-V^2), while the two master-square radicands are automatically (p)-adic squares whenever the necessary residue condition ((2/p)=1) holds. Thus the master equations at a single prime do not control this parity.

## 2. Exact translation of singleton-B support

Use the standard coprime opposite-parity Euclid pairs
[
U_1=a^2-b^2,quad V_1=2ab,quad W_1=a^2+b^2,
]
[
U=m^2-n^2,quad V=2mn,quad W=m^2+n^2,
qquad g=\gcd(U_1,U),
]
and the primitive edges
[
A=\frac{U_1U}{g},qquad
B=\frac{V_1U}{g},qquad
C=\frac{U_1V}{g}.
]
Let (p) be an odd prime with
[
p\mid B,qquad p\nmid ACD.
]
Since
[
v_p(A)=v_p(U_1)+v_p(U)-v_p(g)
      =\max\{v_p(U_1),v_p(U)\},
]
the condition (p\nmid A) implies
[
p\nmid U_1U,qquad p\nmid g.
]
It follows from (p\mid B) and (p\nmid U/g) that
[
\boxed{p\mid V_1=2ab.}
]
Also (p\nmid C) gives (p\nmid V). Thus
[
p\nmid U_1UV,qquad p\mid 2ab.
]

The physical exceptional identity is
[
(E+G)(E-G)=A^2-C^2.
]
The master-coordinate identity
[
A^2-C^2=
\left(\frac{U_1}{g}\right)^2(U^2-V^2)
]
has a (p)-adic unit prefactor. Since (p\mid E+G) implies (p\nmid E-G) in singleton-(B) support, we obtain
[
v_p(E+G)=v_p(A^2-C^2)=v_p(U^2-V^2).
]
Because (gcd(U,V)=1), (p) divides exactly one of (U-V,U+V). Therefore
[
\boxed{
\eta_B(p)=
\begin{cases}
v_p(U-V)\pmod2,&p\mid U-V,\\
v_p(U+V)\pmod2,&p\mid U+V.
\end{cases}}
	ag{1}
]
In particular, every exceptional prime is a cross-intersection:
[
\boxed{p\mid 2ab\quad\text{and}\quad
p\mid m^2-n^2\pm2mn.}
	ag{2}
]
The two signs are mutually exclusive for odd (p).

## 3. What the master-square equations say locally

The two nontrivial master square conditions are
[
M=(V_1U)^2+(U_1V)^2=\square,
]
[
F_{\rm master}=(W_1U)^2+(U_1V)^2=\square.
]
Under singleton-(B) support, (U_1,V,U) are (p)-adic units and (p\mid V_1).

For the first radicand,
[
M=(U_1V)^2
\left(1+\left(\frac{V_1U}{U_1V}\right)^2\right).
]
The fraction in parentheses has positive (p)-adic valuation. Hence the unit in parentheses is (1\pmod p), and is a square in (\mathbb Q_p) by Hensel's lemma. Thus the (M)-square condition imposes no further restriction at (p).

For the second radicand, put
[
r=\frac{W_1U}{U_1V}.
]
Since (p\mid a) or (p\mid b), we have (W_1\equiv U_1) or (W_1\equiv -U_1\pmod p). Since (p\mid U-V) or (p\mid U+V), we also have (U\equiv V) or (U\equiv -V\pmod p). Therefore
[
r\equiv\pm1\pmod p,qquad
F_{\rm master}=(U_1V)^2(1+r^2),qquad
1+r^2\equiv2\pmod p.
]
Consequently:
- if ((2/p)=-1), the body-diagonal master square is locally impossible;
- if ((2/p)=1), then (1+r^2) is a nonzero square residue and Hensel's lemma lifts it to a square in (\mathbb Q_p).

Thus the exact local condition is
[
\boxed{\left(\frac2p\right)=1
\iff p\equiv\pm1\pmod8,}
	ag{3}
]
and once (3) holds, neither master-square radicand controls the parity in (1). In particular, they do not force (v_p(U\pm V)) to be even.

This is a local statement about the two master radicands. It does not assert that the two radicands are global integer squares for an actual perfect cuboid.

## 4. The local family confirms sharpness

The repository's existing family
[
(A,B,C)=(2,p,2(1+p)),qquad p\equiv\pm1\pmod8
]
has all four face/body radicands nonzero squares in (\mathbb Q_p), with singleton-(B) support and
[
v_p(E+G)=1.
]
It is therefore a direct local witness that the odd character survives even after imposing all four local Pythagorean square conditions. The master-coordinate calculation above explains the same phenomenon in the ((a,b,m,n)) chart: the two master radicands have no additional local parity leverage beyond the splitting condition for (2).

## 5. What remains global

For an integral perfect cuboid, (2) says every odd singleton-(B) prime carrying (eta_B=1) must divide one of (a,b) and one of (U-V,U+V). This is a concrete global cross-gcd problem. Define
[
d_{a,+}=\gcd(a,U+V),\quad d_{a,-}=\gcd(a,U-V),
]
[
d_{b,+}=\gcd(b,U+V),\quad d_{b,-}=\gcd(b,U-V).
]
Their odd prime factors are disjoint across the two signs, and (a,b) are coprime. The parity character is the parity of the relevant valuations in these four cross-gcds, restricted further by the physical singleton-(B) condition (p\nmid ACD).

No identity among the two master-square equations forces these four cross-gcd valuations to be even. A genuine global result would have to couple them to additional conditions—e.g. the remaining master-tuple factorization, the common rational point on the genus-five curve, or a global simultaneous Selmer/height constraint. The local calculation cannot supply that missing relation.

## 6. Literature check

The targeted literature search found no theorem imposing even valuation on the selected factors (U\pm V) at singleton-(B) primes.

Cipollini's 2026 genus-five paper uses correlated elliptic halves and a height/Kummer sieve to eliminate all admissible master fibers with (m\le100), together with Peschmann's complementary bounded-fiber result. Its abstract explicitly describes the outcome as bounded in the master parameters, not as a uniform parity theorem for the four cross-gcds: https://arxiv.org/abs/2609.14526. This is consistent with the distinction here: fixed-fiber global height information can rule out rational specializations without yielding a universal one-prime parity law.

The elementary local lifting step is Hensel's lemma; the square-residue criterion for (2) is the standard supplementary law for the Legendre symbol. The search did not locate a published statement of the specific cross-intersection (2) or a uniform parity restriction for (1). This is a targeted search, not an exhaustive priority claim.

## 7. Finding

- **Proved:** singleton-(B) support translates to (p\mid2ab) and (p\mid U\pm V), with exactly one sign.
- **Proved:** (eta_B) is the parity of the selected (v_p(U\pm V)).
- **Proved:** the two master-square radicands locally impose only ((2/p)=1) in this stratum; for (p\equiv\pm1\pmod8), both are automatically local squares and do not constrain (eta_B).
- **Proved:** the stronger four-radicand (\mathbb Q_p)-family already gives (eta_B=1) examples.
- **Open:** whether the four cross-gcds can carry odd selected valuations in a global positive integral master-tuple specialization satisfying all square conditions and the common genus-five rational-point constraints.

This is a local false-positive audit, not a global exclusion or realization theorem.

## Dependencies

- `SINGLETON_B_CORRELATED_HALVES_GLOBAL_CHARACTER_AUDIT_2026-12-11.md`
- `SINGLETON_B_ODD_CHARACTER_PADIC_FAMILY_NO_GO_2026-12-11.md`
- `GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md`
- `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md`
