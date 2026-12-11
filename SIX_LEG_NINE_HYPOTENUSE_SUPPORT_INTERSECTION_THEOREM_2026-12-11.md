# M-163 — exact support overlap between the six matching legs and nine primitive hypotenuses

**Date:** 2026-12-11  
**Status:** exact hand-proved cross-family theorem for every hypothetical primitive perfect cuboid with integral face and body diagonals. It is a support identity, not an existence or nonexistence result.

## 1. The pattern and question

The main branch contains two primewise product laws developed in different stages:

- M-107 says every odd prime dividing (N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2))) occurs to **odd** total valuation in the product \(\mathcal L_6\) of the six normalized matching-triangle legs. In particular, \(\gcd(N_{\rm odd},\mathcal L_6)=N_{\rm odd}\).
- M-139 says the product of the nine primitive face-, body-, and matching-derived hypotenuses is \((DZ)^3\), with \(Z=x_Ex_Fx_G\) and \(\gcd(D,Z)=1\).

This suggested the cross-network question:

> **Question.** Among primes in the early physical squarefree support \(N_{\rm odd}\), which ones survive in the later nine-hypotenuse network? Is the overlap all of \(N_{\rm odd}\), just the body-diagonal part, or something more complicated?

The answer is exact: **the overlap is precisely the prime support of the body diagonal**.

## 2. Definitions

Let
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\quad Q=q_Aq_Bq_C.
\]
Put
\[
x_E=\frac{E}{vq_C},\quad x_F=\frac{F}{uq_B},\quad
x_G=\frac{G}{eq_A},\quad Z=x_Ex_Fx_G.
\]
The nine primitive hypotenuses are
\[
\mathcal H_9=\{q_Ax_G,q_Bx_F,q_Cx_E,
D/q_A,D/q_B,D/q_C,
x_Ex_F,x_Ex_G,x_Fx_G\}.
\]
Let \(\mathcal L_6\) be the product of the six normalized matching-triangle legs from M-107, and let
\[
N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
\]

## 3. Theorem (M-163)

For every hypothetical primitive perfect cuboid with integral face and body diagonals,
\[
\boxed{\gcd\!\left(N_{\rm odd},\prod_{H\in\mathcal H_9}H\right)
=\operatorname{rad}(D).}
\tag{1}
\]
At the same time,
\[
\boxed{\gcd(N_{\rm odd},\mathcal L_6)=N_{\rm odd}.}
\tag{2}
\]
Equivalently, for an odd prime \(p\mid N_{\rm odd}\), its occupancy in the nine-hypotenuse family is exactly:
\[
\#\{H\in\mathcal H_9:p\mid H\}=
\begin{cases}
0,&p\nmid D,\\
3\text{ or }4,&p\mid D.
\end{cases}
\tag{3}
\]
In particular,
\[
\operatorname{supp}(N_{\rm odd})\cap
\operatorname{supp}\!\left(\prod\mathcal H_9\right)
=\operatorname{supp}(D).
\]

There is also an exact valuation refinement. If \(p\mid N_{\rm odd}\), then
\[
v_p\!\left(\prod\mathcal H_9\right)=
\begin{cases}
0,&p\nmid D,\\
3v_p(D),&p\mid D.
\end{cases}
\tag{4}
\]
Meanwhile M-107 gives \(v_p(\mathcal L_6)\equiv1\pmod2\). Thus
\[
v_p\!\left(\frac{\mathcal L_6}{\prod\mathcal H_9}\right)
\equiv
\begin{cases}
1,&p\nmid D,\\
1+v_p(D),&p\mid D
\end{cases}
\pmod2.
\tag{5}
\]
The quotient here is a positive rational number; (5) is a valuation-parity statement.

## 4. Proof

First, every odd prime dividing \(D\) divides \(N_{\rm odd}\): the body diagonal is odd in a primitive perfect cuboid, and \(D\mid ABCD/2\).

Now fix an odd prime \(p\mid N_{\rm odd}\).

**Case 1: \(p\nmid D\).** M-116/M-119 give \(\gcd(N_{\rm odd},Z)=1\), so \(p\nmid Z\). Also each \(q_X\mid D\), hence \(p\nmid q_Aq_Bq_C\). Every face hypotenuse has the form \(q_Xx_\bullet\), with \(x_\bullet\mid Z\); every body hypotenuse \(D/q_X\) divides \(D\); and every matching hypotenuse is a product of two of the \(x_E,x_F,x_G\), hence divides \(Z^2\). Therefore none of the nine hypotenuses is divisible by \(p\). This proves the zero case in (3) and (4).

**Case 2: \(p\mid D\).** Since \(D\) is odd, \(p\mid N_{\rm odd}\). M-139 gives
\[
\prod_{H\in\mathcal H_9}H=(DZ)^3,
\qquad \gcd(D,Z)=1.
\]
Thus \(v_p(Z)=0\) and
\[
v_p\!\left(\prod_{H\in\mathcal H_9}H\right)=3v_p(D),
\]
which proves (4). The M-139 occupancy trichotomy gives exactly three or four hypotenuses in this case: three for singleton-\(D\) support or an edge-atom with the edge endpoint valuation larger, and four when the body-diagonal endpoint is larger. This proves (3).

Since \(N_{\rm odd}\) is squarefree, (3) says that the gcd in (1) contains exactly the primes dividing \(D\), each to exponent one. Hence (1) follows. Equation (2) is exactly M-107. Finally, subtracting (4) from the odd-parity statement of M-107 gives (5). \(\square\)

## 5. Why this is a real cross-family pattern

The two networks have sharply different visibility:

- Every odd prime of the physical squarefree support is visible in the six normalized matching legs, with odd total multiplicity.
- A prime from that same support is invisible in **all nine** primitive hypotenuses unless it divides the body diagonal.
- If it does divide the body diagonal, it appears in three or four hypotenuses, and its total exponent across the nine is exactly three times its body-diagonal exponent.

Thus the body diagonal is the exact support boundary between the two product networks. This is stronger than merely observing that both products satisfy rigid valuation laws: it identifies their common prime support by a closed gcd formula.

The statement does not say that \(\mathcal L_6/\prod\mathcal H_9\) is an integer or a square. Its parity refinement (5) is compatible with M-161/M-162's squareclass formula \([\mathcal L_6/\prod\mathcal H_9]=[2NDZ]\); it is the primewise support interpretation of that comparison on \(N_{\rm odd}\).

## 6. Literature check

The search targeted the support identity (1), or an equivalent statement comparing the normalized six matching legs with the nine primitive face/body/matching hypotenuses.

Inspected adjacent sources:

- John Leech, *A Remark on Rational Cuboids*, Canadian Mathematical Bulletin 24 (1981), 377–378. It discusses rational-cuboid constructions and simultaneous quadratic conditions, but the inspected paper does not use these normalized six-leg and nine-hypotenuse families or state (1). https://doi.org/10.4153/CMB-1981-058-1
- Ivan Korec, *Lower Bounds for Perfect Rational Cuboids*, Mathematica Slovaca 42 (1992), 565–582. It gives body-diagonal prime restrictions and computational lower bounds, but the inspected text does not state the six-leg/nine-hypotenuse support intersection (1). https://dml.cz/handle/10338.dmlcz/132903
- René Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573. It develops the master-tuple/E1 and Gaussian framework, but the targeted search did not locate the two-network support identity.

The web search also queried the exact phrases “product of all nine primitive hypotenuses,” “normalized matching legs,” and “perfect cuboid” together; it returned adjacent cuboid literature, not an equivalent theorem. **No answer from the inspected literature was found.** The proof above answers the question directly from M-107, M-116/M-119, and M-139. This is a candidate-new cross-family packaging relative to the inspected corpus, not an absolute priority claim; the search was not exhaustive across MathSciNet, zbMATH, dissertations, or multilingual sources.

## 7. Dependencies and limitations

- M-107: odd total valuation in the six normalized matching legs.
- M-116/M-119: the matching square-root \(Z\) is coprime to the physical squarefree support and to \(D\).
- M-139: nine-hypotenuse product \((DZ)^3\), LCM \(DZ\), and the 3/4/5 occupancy trichotomy.

The theorem is an exact necessary-condition identity for a hypothetical primitive perfect cuboid. It does not prove E1, construct a perfect cuboid, exclude a support stratum, or prove nonexistence.
