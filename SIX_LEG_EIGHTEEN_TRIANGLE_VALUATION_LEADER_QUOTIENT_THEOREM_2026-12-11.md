# M-173 — six-leg / eighteen-triangle quotient recovers valuation-leader parity

**Date:** 2026-12-11  
**Status:** exact hand-proved cross-theorem identity and primewise interpretation for every hypothetical primitive perfect cuboid with integral body diagonal. It connects the early M-83 weighted valuation-leader star and M-107 six-leg parity law to the later M-172 eighteen-triangle aggregate. It is not an E1 theorem or a cuboid obstruction.

## 1. The pattern and question

A scan across the early physical/K4 and matching-triangle results and the later nine-triangle area/hypotenuse results reveals three distinct pieces of prime-local information:

- **M-83:** the three positive normalized matching-leg valuations are controlled by the unique valuation-leading vertex. For singleton support of valuation (t), they are ((t,t,t)). For a two-vertex atom with endpoint valuations (r,s), they are ((r+s,|r-s|,|r-s|)), with the star centered at the larger endpoint.
- **M-107:** for every odd (pmid N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2))), the total valuation of the six normalized matching legs is odd. More precisely, on two-vertex support it is (3\max(r,s)-\min(r,s)).
- **M-172:** the product of all nine primitive triangle areas and all nine primitive triangle hypotenuses has valuation (6t) on singleton support and (6\max(r,s)+\min(r,s)) on two-vertex support.

These statements had not been pulled together as a quotient invariant. The question is:

> **Question.** Does the rational squareclass of the six normalized matching-leg product divided by the eighteen-object area/hypotenuse product encode the valuation leader from M-83, prime by prime on (N_{\rm odd})?

**Answer: yes.** Its local parity is exactly the parity of the largest physical endpoint valuation.

## 2. Definitions

Let
\[
\mathcal L_6=\prod_{L\text{ a normalized matching leg}}L
\]
be the product of the six normalized matching-triangle legs from M-107, and let
\[
\Pi_A=\prod_{U\in\mathcal A_9}U,\qquad
\Pi_H=\prod_{K\in\mathcal H_9}K,\qquad
\Pi_{18}=\Pi_A\Pi_H
\]
be the products of the nine primitive triangle areas and nine primitive triangle hypotenuses. Write
\[
P=uveq_Aq_Bq_C,\qquad Z=EFG/P,\qquad
N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
\]
All products are positive integers, while \(\mathcal L_6/\Pi_{18}\) is a positive rational number. Squareclasses are taken in \(\mathbb Q_{>0}^*/\mathbb Q_{>0}^{*2}\).

## 3. Exact quotient squareclass

M-161 gives
\[
\left[\frac{\mathcal L_6}{\Pi_H}\right]=[2NDZ],
\qquad N=\operatorname{sf}(ABCD/2).
\]
M-142 gives
\[
\Pi_A=2DEFGW^2
\]
for its integer parameter \(W\). Since \(EFG=PZ\), division of these two squareclasses yields
\[
\boxed{
\left[\frac{\mathcal L_6}{\Pi_{18}}\right]
=\left[\frac{2NDZ}{2DEFG}\right]
=[N/P]=[NP].
}
\tag{1}
\]
The last equality uses that every squareclass has order at most two. The odd part of \(N\) is \(N_{\rm odd}\); the possible factor of 2 is irrelevant at odd primes.

Thus the quotient squareclass is not an unspecified residual: it is exactly the product of the physical squarefree support class and the six-atom class.

## 4. Primewise valuation-leader interpretation

Fix an odd prime \(p\mid N_{\rm odd}\), and write
\[
(a,b,c,d)=(v_p(A),v_p(B),v_p(C),v_p(D)).
\]
By M-75, the support among the four physical lengths is either a singleton or one two-vertex physical atom. Let
\[
\lambda_p=\max(a,b,c,d).
\]
M-83 proves this maximum is unique.

Taking the \(p\)-valuation of (1) modulo two gives
\[
v_p(\mathcal L_6)-v_p(\Pi_{18})
\equiv 1+v_p(P)\pmod2.
\tag{2}
\]

There are two exhaustive cases.

**Singleton support.** If the only positive coordinate is \(t\), then \(p\nmid P\), so the right side of (2) is 1. Since \(p\mid N\), the singleton valuation \(t\) is odd; hence \(\lambda_p=t\equiv1\pmod2\).

**Two-vertex support.** Let the positive endpoint valuations be \(r,s\). Since \(p\mid N\), their sum is odd. M-75's pairwise-coprime atom decomposition says exactly one atom contains \(p\), and its valuation in \(P\) is \(\min(r,s)\). Thus
\[
1+v_p(P)\equiv1+\min(r,s)
\equiv\max(r,s)=\lambda_p\pmod2,
\]
because \(r+s\) is odd.

Combining the cases,
\[
\boxed{
v_p\!\left(\frac{\mathcal L_6}{\Pi_{18}}\right)
\equiv\lambda_p\pmod2
\quad\text{for every odd }p\mid N_{\rm odd}.
}
\tag{3}
\]
Equivalently, if
\[
N_{\rm lead,odd}:=
\prod_{\substack{p\mid N_{\rm odd}\\
\lambda_p\text{ odd}}}p,
\]
then
\[
\boxed{
\gcd\!\left(N_{\rm odd},
\operatorname{sf}_{\mathbb Q}(\mathcal L_6/\Pi_{18})\right)
=N_{\rm lead,odd},
}
\tag{4}
\]
where \(\operatorname{sf}_{\mathbb Q}\) denotes the squarefree rational squareclass, represented by a squarefree integer.

This is the promised answer: the quotient reads the **leader-valuation parity**, not merely the support atom and not merely the parity of the smaller endpoint.

## 5. Direct valuation cross-check

The same result follows without the global squareclass identity.

- On singleton support of valuation \(t\), M-107 gives \(v_p(\mathcal L_6)=3t\), while M-172 gives \(v_p(\Pi_{18})=6t\). Their difference is \(-3t\equiv t=\lambda_p\pmod2\), since \(t\) is odd on \(N_{\rm odd}\).
- On two-vertex support, put \(M=\max(r,s)\), \(m=\min(r,s)\). M-107 gives \(3M-m\); M-172 gives \(6M+m\). Hence
\[
(3M-m)-(6M+m)=-3M-2m\equiv M=\lambda_p\pmod2.
\]

The direct calculation identifies the mechanism: M-172's aggregate carries the smaller-endpoint parity, while the six-leg total is odd. Their quotient leaves the larger-endpoint parity. Since the endpoints have opposite parity on \(N_{\rm odd}\), the two endpoint bits are complementary.

## 6. Literature check and answer boundary

Targeted searches and inspection covered the standard perfect-cuboid constraints and Gaussian-integer treatments, including:

- Leech, *A Remark on Rational Cuboids* (1981): simultaneous quadratic conditions and derived-cuboid transformations.
- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010): congruence restrictions and prime divisors of the body diagonal.
- Plick, *A New Constraint on Perfect Cuboids* (2017): divisibility constraints among the seven segment lengths.
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): Gaussian-integer parametrization of cuboid equations.
- The recent AMRAL common-hypotenuse/search programme: prime-supported construction and exhaustive bounded search in the body diagonal.

These sources supply adjacent cuboid, Gaussian, congruence, and search methods. The targeted search found no published identity comparing the product of the six normalized matching legs with the product of all eighteen primitive triangle areas/hypotenuses, and no stated quotient law recovering the parity of the physical valuation leader. The answer above is therefore supplied by the exact composition of M-75, M-83, M-107, M-142, M-161, and M-172. This is a candidate-new synthesis relative to the inspected sources only, not an absolute priority claim or exhaustive bibliographic search.

The abstract K4 star/cut-space language in M-83 is standard graph theory; the new content here is the arithmetic quotient and its primewise valuation interpretation. No new general Kummer or graph-cohomology theorem is claimed.

## 7. What it does not prove

- It does not force \(\mathcal L_6/\Pi_{18}\) to be a square or nonsquare globally; primes outside \(N_{\rm odd}\) are not controlled by (3).
- It does not determine the leader's identity from parity alone; M-83's star support pattern still supplies the vertex label.
- It does not prove E1, construct a perfect cuboid, or prove nonexistence.
- It does not repair or alter the M-153/M-171 correction to the area–hypotenuse cross-gcd energy; it uses only the separate area and hypotenuse product identities.

## 8. Crosslinks

- M-75: six pairwise-coprime physical gcd atoms and singleton/edge support.
- M-83: unique valuation leader and weighted matching-leg star.
- M-107/M-112: odd total valuation and stronger six-leg product divisibility.
- M-142/M-167: nine primitive area product and its support valuation.
- M-161: six-leg / nine-hypotenuse quotient squareclass.
- M-172: eighteen-triangle aggregate product and endpoint-minimum parity.
