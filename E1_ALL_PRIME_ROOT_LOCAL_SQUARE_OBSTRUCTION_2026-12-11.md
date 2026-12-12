# All-prime local square conditions for the E1 Brahmagupta roots

**Date:** 2026-12-11  
**Claim:** M-183  
**Status:** exact necessary local condition at every odd prime dividing \(N=V_2^2-U_2^2\), with a reproducible bounded Master-Hit audit. This extends the \(p\equiv7\pmod8\) test of M-181 to the \(p\equiv1\pmod8\) primes and resolves the common-prime branch \(p\mid a^4+b^4\). It is a stronger adaptive sieve, not a proof of E1.

**Logical direction.** Conjecture E1 asserts that the normalized pair is not Pythagorean. This note assumes a hypothetical counterexample to Conjecture E1: a Master-Hit for which the normalized pair is Pythagorean, equivalently \(R/H\) and \(L/H\) are integer squares. Every local condition below is necessary for such a counterexample; none is being asserted as a consequence of Conjecture E1 itself.


## 1. Setup

Let
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2
\]
for primitive opposite-parity Euclid pairs. A **Master-Hit** means
\[
M=(V_1U_2)^2+(U_1V_2)^2=T^2.
\]
This is distinct from the additional square condition whose impossibility is asserted by Conjecture E1. Put
\[
q_B=\gcd(W_2,V_1),\quad q_C=\gcd(W_1,V_2),\quad H=q_Bq_C,
\]
\[
R=W_1W_2+V_1V_2,\qquad L=W_1W_2-V_1V_2,\qquad
N=V_2^2-U_2^2,
\]
and \(Q=a^4+b^4\). The exact identity is
\[
RL=(W_1U_2)^2+(U_1V_2)^2=f_1.
\]
For a Master-Hit, the counterexample hypothesis requires the two coprime integers \(R/H,L/H\) to be squares.

## 2. Prime support over \(N\)

**Lemma.** If \(p\) is an odd prime dividing \(N\), then
\[
p\nmid U_2V_2W_2H,\qquad p\equiv1\text{ or }7\pmod8.
\]

**Proof.** Since \(\gcd(U_2,V_2)=1\) and \(U_2^2\equiv V_2^2\pmod p\), neither \(U_2\) nor \(V_2\) is divisible by p. Then
\[
W_2^2=U_2^2+V_2^2\equiv2V_2^2\not\equiv0\pmod p,
\]
so p does not divide \(W_2\). Thus p divides neither \(q_B=\gcd(W_2,V_1)\) nor \(q_C=\gcd(W_1,V_2)\), hence p∤H. The same congruence says 2 is a square modulo p, so p≡±1 mod8. \(\square\)

A second exact congruence, valid at every such p, is
\[
\boxed{RL\equiv2V_2^2Q\pmod p.}
\tag{1}
\]
Indeed, substitute \(W_2^2\equiv2V_2^2\) into
\[
RL=W_1^2W_2^2-V_1^2V_2^2
\]
and use \(2W_1^2-V_1^2=2(a^4+b^4)\).

## 3. Theorem (M-183): complete local case split

Assume a hypothetical counterexample to Conjecture E1, so \(r=R/H\) and \(\ell=L/H\) are integer squares. Let p be any odd prime dividing N. Write
\[
\omega=W_2/V_2\pmod p,\qquad
\mathfrak p=(p,\sqrt2-\omega)\subset\mathbb Z[\sqrt2],
\qquad \epsilon=1+\sqrt2.
\]
Then \(\mathfrak p\mid\theta=W_2-V_2\sqrt2\). The fundamental-unit character has the exact identity
\[
\boxed{\left(\frac{V_2}{p}\right)
=\left(\frac{\epsilon}{\mathfrak p}\right).}
\tag{1a}
\]
To prove it, put \(x=m/n\pmod p\), which is defined since p∤mn. If \(U_2\equiv V_2\), then \(x^2-2x-1=0\) and \(\omega=(x^2+1)/(2x)\), giving \(x=\omega+1\). If \(U_2\equiv -V_2\), then \(x^2+2x-1=0\), giving \(x=\omega-1\). Since \((\omega+1)(\omega-1)=1\), the two values have the same Legendre symbol. Finally \(V_2=2n^2x\) and \((2/p)=1\), proving (1a).

Whenever \(\alpha=V_1+W_1\sqrt2\) is a \(\mathfrak p\)-unit, reduction of
\[
R=V_2\alpha+W_1\theta
\]
gives \(R\equiv V_2\alpha\pmod{\mathfrak p}\). the counterexample's square condition on R/H therefore becomes the exact local character equation
\[
\boxed{\left(\frac{\alpha}{\mathfrak p}\right)
=\left(\frac{\epsilon H}{\mathfrak p}\right).}
\tag{1b}
\]
For \(p\equiv7\pmod8\), M-181 guarantees \(\alpha\) is a unit. For \(p\equiv1\pmod8\) with \(p\mid Q\), this also applies in the orientation where p divides L (the conjugate prime of \(\alpha\)); it fails to apply only in the ideal-common orientation p|R, which is treated by the leading-unit refinement below.


### Case I: \(p\nmid Q\)

By (1), p divides neither R nor L. Since p∤H, both r and \(\ell\) are p-adic units. the counterexample hypothesis therefore forces
\[
\boxed{\left(\frac{R/H}{p}\right)=
\left(\frac{L/H}{p}\right)=1.}
\tag{2}
\]
This includes every \(p\equiv7\pmod8\) prime from M-181, and also the \(p\equiv1\pmod8\) primes not shared with Q.

### Case II: \(p\mid Q\)

Since \(\gcd(a,b)=1\), p divides neither a nor b. Thus
\[
(a/b)^4\equiv-1\pmod p,
\]
so \(a/b\) has order exactly eight in \(\mathbb F_p^\times\), and
\[
\boxed{p\equiv1\pmod8.}
\tag{3}
\]
By (1), p divides RL. The exact gcd identity \(\gcd(R,L)=H\), together with p∤H, shows that **exactly one** of R,L is divisible by p. The other is a p-adic unit. Since
\[
R+L=2W_1W_2
\]
and p∤W_1W_2, the unit root satisfies
\[
\boxed{\frac{\text{unit root}}{H}
\equiv\frac{2W_1W_2}{H}\pmod p.}
\tag{4}
\]
Here p∤W_1: otherwise \(W_1^2=Q+2a^2b^2\equiv2a^2b^2\not\equiv0\pmod p\), a contradiction.

Consequently the counterexample hypothesis forces the explicit unit-residue condition
\[
\boxed{\left(\frac{2W_1W_2/H}{p}\right)=1.}
\tag{5}
\]
It also forces the *divisible* normalized root to be a p-adic square: its p-valuation must be even, and after removing that even power of p its unit part must be a quadratic residue modulo p.

### Leading-unit refinement in the common-prime branch

This common-prime case is precisely where the two \(\mathbb Q(\sqrt2)\) factors meet. Let \(\mathfrak p=(p,\sqrt2-W_2/V_2)\), so \(\mathfrak p\mid\theta=W_2-V_2\sqrt2\). If \(p\mid R\), then \(R=V_2\alpha+W_1\theta\) and reduction modulo \(\mathfrak p\) shows \(\mathfrak p\mid\alpha\), where
\[
\alpha=V_1+W_1\sqrt2,\qquad
\theta=W_2-V_2\sqrt2.
\]
Put \(s=v_{\mathfrak p}(\alpha)=v_p(Q)\) and \(e=v_{\mathfrak p}(\theta)=v_p(N)\). Since \(p\nmid V_2W_1\), the nonarchimedean valuation rule gives
\[
v_p(R)=
\begin{cases}
s,&s<e,\\
e,&e<s,\\
\ge s,&e=s.
\end{cases}
\tag{5a}
\]
When \(s<e\), the leading unit of \(R/p^s\) is \(V_2(\alpha/p^s)\) modulo \(\mathfrak p\); when \(e<s\), the leading unit of \(R/p^e\) is \(W_1(\theta/p^e)\). If \(s=e\), the two leading terms may cancel and the valuation can rise. The \(p\mid L\) branch is the conjugate statement using
\[
L=W_1\bar\theta-V_2\alpha,\qquad
\bar\theta=W_2+V_2\sqrt2.
\]
Thus, when \(s\ne e\), the counterexample hypothesis forces \(\min(s,e)\) to be even as well as the displayed leading unit to be a square. When \(s=e\), the counterexample hypothesis forces the cancellation result itself to have even valuation and square leading unit. This is the local leading-unit datum that a global reciprocity argument must retain.

Equivalently, in both cases the exact unified test is
\[
\boxed{
v_p(R/H),v_p(L/H)\equiv0\pmod2,\qquad
\left(\frac{(R/H)p^{-v_p(R/H)}}p\right)
=
\left(\frac{(L/H)p^{-v_p(L/H)}}p\right)=1.
}
\tag{6}
\]
The case split explains which residues are directly visible modulo p and why the common-prime case cannot be handled by simply applying M-181's unit-root formula to both factors.

### Product over the non-common prime ideals

Let
\[
\mathfrak t_{\rm nc}
=\prod_{\substack{\mathfrak p\mid(\theta)\\
\mathfrak p\nmid(\alpha)}}\mathfrak p^{v_{\mathfrak p}(\theta)},
\qquad
\alpha=V_1+W_1\sqrt2,\quad \theta=W_2-V_2\sqrt2.
\]
This ideal is coprime to \((\alpha)\), and \(H\) is a unit at every prime dividing it. Multiplying the local identities (1b) gives the exact Jacobi-symbol consequence
\[
\boxed{
\left(\frac{\alpha}{\mathfrak t_{\rm nc}}\right)_{\mathbb Q(\sqrt2)}
=
\left(\frac{\epsilon H}{\mathfrak t_{\rm nc}}\right)_{\mathbb Q(\sqrt2)}.
}
\tag{7}
\]
Thus a hypothetical E1 counterexample imposes a global quadratic-character identity on the part of \((\theta)\) disjoint from \((\alpha)\). The omitted common prime ideals are precisely the leading-unit cases in (5a). M-184 evaluates the coprime-stratum Hilbert product and shows its cancellation to the mod-8 condition. M-186 computes the common-prime Hilbert factors, and M-187 shows that the full quadratic Hilbert product cancels to the known mod-8 condition. M-185 retains the paired prime-by-prime characters at Q-primes. \(\square\`

## 4. Exact bounded audit

The companion script e1_all_prime_root_square_sieve.py enumerates primitive opposite-parity Euclid pairs, selects Master-Hits using the correct master norm
\[
M=(V_1U_2)^2+(U_1V_2)^2,
\]
factors N exactly by trial division, and tests the full p-adic square criterion (6) at **every** odd prime divisor of N. In the common-prime case it also checks the explicit unit-root congruence (4).

| Exact audit | Bound 100 | Bound 150 | Bound 200 |
|---|---:|---:|---:|
| Primitive Euclid pairs | 2,040 | 4,582 | 8,156 |
| Master-Hits | 270 | 462 | 698 |
| Master-Hits satisfying both global normalized root-square conditions | 0 | 0 | 0 |
| Odd prime occurrences tested over all N | 905 | 1,625 | 2,527 |
| Common-prime occurrences \(p\mid N,Q\) | 38 | 60 | 91 |
| Disjoint occurrences \(p\mid N,\ p\nmid Q\) | 867 | 1,565 | 2,436 |
| Master-Hits failing at least one all-prime local test | 266 | 454 | 683 |
| Master-Hits passing every all-prime local test | 4 | 8 | 15 |

For comparison, M-181's \(p\equiv7\pmod8\)-only test leaves 20, 38, and 60 cases respectively when the cases with no such prime are included. The all-prime test reduces these to 4, 8, and 15. Thus the \(p\equiv1\pmod8\) factors supply additional exclusions, including the common-prime branch.

A concrete example shows why that branch matters:
\[
(a,b,m,n)=(15,4,91,80),\quad H=1,
\]
\[
N=208455439=31\cdot41\cdot401\cdot409,
\]
\[
R=5285321,\qquad L=1790921,\qquad Q=50881=41\cdot1241.
\]
At p=31, the two M-181 root residues are both squares, so the \(p\equiv7\pmod8\)-only test passes. But p=41 is a common prime: \(41\mid L\), \(v_{41}(L)=1\), and
\[
\left(\frac{R}{41}\right)=-1,\qquad
\left(\frac{L/41}{41}\right)=1.
\]
Thus the unit root fails the common-prime condition (5), and the divisible root also fails the p-adic square criterion because its valuation is odd. This Master-Hit is ruled out by the new \(p\equiv1\pmod8\) local test.

The bounded survivors are not counterexamples to E1: they pass only these local tests. The exact enumeration finds no Master-Hit satisfying both global normalized root-square conditions through bound 200, but this remains bounded evidence only.

## 5. Research interpretation

M-181 isolated the inert \(p\equiv7\pmod8\) channel, where both Brahmagupta roots are units. M-183 completes the prime-support case split over N: every odd prime divisor is \(1\) or \(7\pmod8\), and the \(1\pmod8\) primes either give two unit-root symbols or the explicitly resolved common-prime branch \(p\mid Q\).

The next useful global step is not to multiply only the M-181 symbols. It is to aggregate the full local square data in (6), including the even valuation and leading-unit characters at common primes, and compare that aggregate with the signed Gaussian/Kummer factorization. The finite audit shows that this stronger local sieve is substantially sharper, but its 15 bound-200 survivors make clear that it is still not sufficient.

No E1 proof or perfect-cuboid nonexistence result is claimed.

## 6. Dependencies

- M-44/M-106: \(\gcd(R,L)=H\), equivalence between an E1 counterexample and the two normalized square factors.
- M-181: the \(p\equiv7\pmod8\) unit-root case.
- M-180/M-182: inert-prime signed routing and fifth-Kummer parity compatibility.
- e1_all_prime_root_square_sieve.py: exact reproducible all-prime audit.
