# Singleton-B odd-character local family: no one-prime p-adic exclusion

**Date:** 2026-12-11  
**Classification:** exact p-adic construction / local-obstruction no-go. This is not an integral Euler brick, not a rational point on the global genus-five curve, and not a perfect-cuboid counterexample.

## 1. Question

Can the selected (E+G) branch and the four cuboid square equations force
[
\eta_B=v_p(E+G)\equiv0\pmod2
]
at a singleton-(B) prime?

**Answer: no, not locally.** For every odd prime
[
p\equiv\pm1\pmod8,
]
there is a primitive-parity (p)-adic cuboid datum with (p) dividing only (B), all four face/body radicands squares in (mathbb Q_p), and (v_p(E+G)=1).

This is stronger than a formal solution of the two face equations: the space-diagonal square condition is included.

## 2. Explicit family

Set
[
A=2,\qquad B=p,\qquad C=2(1+p).
]
The four required radicands are
[
\begin{aligned}
E^2&=A^2+B^2=4+p^2,\\
G^2&=B^2+C^2=4(1+p)^2+p^2,\\
F^2&=A^2+C^2=4+4(1+p)^2,\\
D^2&=A^2+B^2+C^2=8+8p+5p^2.
\end{aligned}
]
Modulo (p), these are respectively
[
4,\quad4,\quad8,\quad8.
]
For (p\equiv\pm1\pmod8), the Legendre symbol ((2/p)=1), so (8) is a nonzero square modulo (p). The four radicands are therefore nonzero quadratic residues modulo (p). By Hensel's lemma, each has a square root in (mathbb Q_p).

Choose the roots in the two relevant coordinates with
[
E\equiv2\pmod p,\qquad G\equiv-2\pmod p.
]
The roots for (F,D) can be chosen in either residue branch of their square roots of (8).

The physical edge data are primitive in the integer sense:
[
\gcd(A,B,C)=\gcd(2,p,2(1+p))=1.
]
At (p), (p\mid B), but (p\nmid A,C), and (D) is a (p)-adic unit because (D^2\equiv8\not\equiv0\pmod p). Thus the prime support is singleton (B).

## 3. The exceptional character is odd

The exact identity is
[
(E+G)(E-G)=E^2-G^2=A^2-C^2=(A-C)(A+C).
]
With the chosen roots,
[
E-G\equiv4\pmod p,
]
so (E-G) is a (p)-adic unit. On the other hand,
[
A^2-C^2=4-4(1+p)^2=-4p(2+p),
]
which has (p)-adic valuation exactly one for every odd (p). Hence
[
\boxed{v_p(E+G)=1,\qquad\eta_B=1.}
]

For example, at (p=7), the integer data are ((A,B,C)=(2,7,16)), and
[
(E^2,G^2,F^2,D^2)=(53,305,260,309).
]
Modulo (7), these are ((4,4,1,1)); choose (E\equiv2), (G\equiv5). The same valuation calculation gives (v_7(E+G)=1).

## 4. A necessary congruence for any integral realization

The same calculation gives a genuine restriction on a hypothetical integer Euler brick or perfect cuboid. If an odd singleton-(B) prime satisfies (p\mid E+G), then
[
p\mid A^2-C^2,
]
so (C\equiv\pm A\pmod p). Since (p\nmid A,B,D) and (p\mid B),
[
D^2=A^2+B^2+C^2\equiv A^2+C^2\equiv2A^2\pmod p.
]
As (A,D) are nonzero modulo (p), this forces
[
\boxed{\left(\frac2p\right)=1,\quad p\equiv\pm1\pmod8.}
]
Thus primes (p\equiv3,5\pmod8) cannot carry the odd singleton-(B) character in an integral cuboid. The (p\equiv\pm1\pmod8) local family above shows that this necessary congruence is sharp at the level of the four local square equations.

## 5. What this rules out—and what it does not

This family proves that no argument based only on:
- singleton-(B) support at one odd prime;
- the four local square conditions (E^2=A^2+B^2), (F^2=A^2+C^2), (G^2=B^2+C^2), (D^2=A^2+B^2+C^2);
- the selected (E+G) root branch; and
- the local four-quotient Kummer incidence pattern

can force (eta_B=0) at that prime. The four radicands are all local squares and the odd character is explicitly present.

The construction is only (p)-adic. It does not produce integer (E,F,G,D), a rational point on the global genus-five curve, or a global perfect cuboid. In particular, it does not show that the exceptional state is globally realizable. A global argument must couple different primes or use a global height/Selmer constraint; a single-prime local exclusion is unavailable in this generality.

## 5. Literature check

The targeted search found no published theorem asserting that this singleton-(B), (E+G)-branch character must be even. The broader literature is consistent with the distinction above:
- Cipollini's 2026 genus-five elimination is explicitly a bounded-fiber result (all admissible fibers with (m\le100)), using correlated Kummer and height sieves on the difficult fibers; it does not claim a uniform all-fiber parity theorem. [arXiv:2609.14526](https://arxiv.org/abs/2609.14526).
- Existing perfect-cuboid local-obstruction work proves other congruence restrictions, but the inspected sources do not identify this particular character or exclude the (p\equiv\pm1\pmod8) local family. [Roberts, *Some constraints on the existence of a perfect cuboid*](https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf).
- Hensel's lemma supplies the local lifting used here: a nonzero square residue modulo an odd prime lifts to a square in (mathbb Q_p). [Local-fields notes](https://kokunoyumeto.github.io/open-math-courses-public/courses/NT-LOC/NT-LOC-03.html).

This is a targeted literature check, not an exhaustive priority search.

## 6. Finding and next target

The proposed local parity obstruction is a **false positive**. In fact, the odd character occurs in a uniform one-parameter local family for every (p\equiv\pm1\pmod8), with the body diagonal square condition imposed.

The next viable question is global: can the product formula, the master-parameter Gaussian factorizations, or the simultaneous rational-point image of the four elliptic quotients prevent these locally admissible odd characters from occurring with the required global valuations? That question is not settled here.

No new M-number, E1 proof, global realization, or perfect-cuboid nonexistence result is claimed.
