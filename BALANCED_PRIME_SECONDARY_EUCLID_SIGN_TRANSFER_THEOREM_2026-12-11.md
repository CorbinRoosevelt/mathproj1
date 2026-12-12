# M-156 — balanced-prime sign transfer to the secondary Euclid pair

**Date:** 2026-12-11  
**Type:** exact cross-theorem local/global compatibility theorem.  
**Status:** hand proof from the M-39/M-40 primitive Pythagorean reduction and M-154. Candidate-new as a cuboid-specific sign-transfer statement relative to the inspected literature; the underlying Euclid parametrization is classical. This does not eliminate the balanced support stratum.

## 1. Pattern and question

M-153 identifies the balanced ordinary-edge profile
\[
p\mid U_2W_1,\qquad p\nmid U_1V_1V_2
\]
for an odd prime \(p\). M-154 proves that the two required global square roots, if they exist,
\[
t^2=(V_1U_2)^2+(U_1V_2)^2,\qquad
s^2=(W_1U_2)^2+(U_1V_2)^2,
\]
obey
\[
v_p(s-\eta t)=2v_p(U_2)
\]
for a unique sign \(\eta\in\{\pm1\}\). The master-tuple identity also gives
\[
s^2-t^2=(U_1U_2)^2.
\]

The unaccounted-for question was:

> Does the global primitive Pythagorean parametrization of \(s^2=t^2+(U_1U_2)^2\) identify M-154's local sign \(\eta\) with one of the two signed Euclid factors, and does it account for the entire \(p\)-adic valuation there?

The answer is yes.

## 2. Theorem (M-156)

Assume a hypothetical primitive perfect cuboid in the master-tuple normalization, and suppose an odd prime \(p\) satisfies the balanced conditions
\[
p\mid U_2W_1,\qquad p\nmid U_1V_1V_2.
\]
Put
\[
u=v_p(U_2)>0,\qquad h=gq_A,
\]
where \(g=\gcd(U_1,U_2)\) and \(q_A\) is the physical diagonal content from the repository's M-39/M-40 normalization.

The established M-39/M-40 gcd identities give
\[
\gcd(s,U_1U_2)=\gcd(t,U_1U_2)=h.
\]
Consequently
\[
\left(\frac{s}{h},\frac{t}{h},\frac{U_1U_2}{h}\right)
\]
is a primitive Pythagorean triple. Let its unique Euclid parameters be coprime positive integers \(r'>s'>0\) of opposite parity:
\[
\frac{s}{h}=r'^2+s'^2,\qquad
\frac{t}{h}=2r's',\qquad
\frac{U_1U_2}{h}=r'^2-s'^2.
\tag{1}
\]

Then \(p\nmid h\), and
\[
v_p(r'^2-s'^2)=u.
\]
Exactly one of \(r'-s'\) and \(r'+s'\) is divisible by \(p\), and its valuation is exactly \(u\). More precisely, with \(\eta\) the unique M-154 sign,
\[
\boxed{
\begin{aligned}
\eta=+1
&\iff v_p(r'-s')=u
\iff v_p(s-t)=2u,\\
\eta=-1
&\iff v_p(r'+s')=u
\iff v_p(s+t)=2u.
\end{aligned}}
\tag{2}
\]
Equivalently,
\[
\boxed{
s-t=h(r'-s')^2,\qquad
s+t=h(r'+s')^2.
}
\tag{3}
\]
If \(\epsilon,\delta\) are the M-154 signs defined by
\[
t\equiv\epsilon\,U_1V_2\pmod {p^{2u}},
\qquad
s\equiv\delta\,U_1V_2\pmod {p^{2(u+w)}},
\quad w=v_p(W_1),
\]
then
\[
\boxed{\eta=\delta\epsilon.}
\tag{4}
\]
Thus the product of the two local Gaussian/root signs selects the unique secondary Euclid factor carrying the entire balanced-prime power.

## 2A. Symmetric balanced atom \(u,x_F\)

The same statement holds for the balanced prime on the other ordinary atom incident to the odd edge:
\[
p\mid U_1W_2,\qquad p\nmid U_2V_1V_2,
\]
which is the physical \(u,x_F\) case. Indeed, interchange the two primitive Euclid pairs
\[
(a,b)\longleftrightarrow(m,n).
\]
This swaps \(U_1\leftrightarrow U_2\), \(V_1\leftrightarrow V_2\), \(W_1\leftrightarrow W_2\), and the even edges \(B\leftrightarrow C\), while leaving \(U_1U_2\), \(g\), \(q_A\), and the secondary primitive triple unchanged. The swapped tuple has its own local signs \(\delta^*,\epsilon^*\) and selector \(\eta^*=\delta^*\epsilon^*\). Repeating the M-154 factorization verbatim gives the same rule: the full valuation \(c=v_p(U_1)\) lies in \(r'-s'\) when \(\eta^*=+1\), and in \(r'+s'\) when \(\eta^*=-1\). No identification of \(\eta^*\) with the original \(\eta\) is needed or asserted.

The theorem does **not** extend to the balanced \(e,x_G\) case: there \(p\) divides \(B,C\) but not \(A\), and the secondary product \((r'-s')(r'+s')=A/q_A\) is a \(p\)-unit. That case must be kept separate in cross-network tables.

## 3. Proof

By the balanced hypotheses, \(p\nmid U_1\), so \(p\nmid g=\gcd(U_1,U_2)\). Also \(p\nmid q_A\): the edge \(A\) is divisible by \(p\), while \(B=V_1U_2\) is divisible by \(p\) and \(C=U_1V_2\) is a \(p\)-unit. Since \(G^2=B^2+C^2\), reduction modulo \(p\) gives \(G^2\equiv C^2\not\equiv0\pmod p\). Hence \(p\nmid G\), and therefore \(p\nmid q_A=\gcd(A,G)\). Thus \(p\nmid h=gq_A\).

The M-39/M-40 identities state
\[
s^2=t^2+(U_1U_2)^2,\quad
\gcd(s,U_1U_2)=\gcd(t,U_1U_2)=h.
\]
They imply \(\gcd(s,t)=h\) as well. Certainly \(h\) divides both \(s\) and \(t\). Conversely, for each prime \(q\), if \(e=\min\{v_q(s),v_q(t)\}\), then
\[
2e\le v_q(s^2-t^2)=2v_q(U_1U_2).
\]
Thus \(e\le v_q(U_1U_2)\), so prime by prime \(\gcd(s,t)\mid U_1U_2\). It follows that \(\gcd(s,t)\mid\gcd(s,U_1U_2)=h\), proving equality. Dividing by \(h\) therefore gives a primitive Pythagorean triple, so the standard Euclid parametrization gives (1).

Because \(p\nmid hU_1\) and \(v_p(U_2)=u\),
\[
v_p(r'^2-s'^2)
=v_p(U_1U_2/h)=u.
\]
Now
\[
\gcd(r'-s',r'+s')\mid 2\gcd(r',s')=2.
\]
As \(p\) is odd, it divides at most one of these two factors. Since their product has valuation \(u\), exactly one has valuation \(u\) and the other is a \(p\)-unit.

Subtracting and adding the first two equations in (1) gives (3). Thus \(v_p(s-t)=2u\) exactly when \(p\mid r'-s'\), and \(v_p(s+t)=2u\) exactly when \(p\mid r'+s'\). M-154 defines \(\eta\) as the unique sign for which \(v_p(s-\eta t)=2u\), proving (2). Finally M-154 proves \(\eta=\delta\epsilon\), giving (4). \(\square\)

## 4. What this adds to the existing theorem network

This is a precise interface between two different square-root systems:

- **M-154:** the balanced prime sees the two local Gaussian signs \(\epsilon,\delta\) and their product \(\eta\).
- **M-39/M-40:** the global space-diagonal/master-root Pythagorean triple has a secondary Euclid pair \(r',s'\).
- **M-156:** \(\eta\) tells which of \(r'-s'\) or \(r'+s'\) contains the full \(p^u\).

There is also a useful separation from the E1 roots. For a balanced prime of the M-153 type, \(p\nmid g\). M-148's root-allocation theorem says that the one-coordinate content supported outside \(g\) is coprime to both E1 roots \(r_+\) and \(r_-\). Hence, in the E1 square case, this balanced prime is invisible to both E1 roots while being fully visible in exactly one of the secondary Euclid factors \(r'\pm s'\).

This is a channel distinction, not a contradiction: the secondary Euclid factors are not the E1 Brahmagupta roots.

## 5. Literature check

The underlying facts are classical: a primitive Pythagorean triple has a coprime opposite-parity Euclid parametrization, and
\[
(r'^2+s'^2)\pm2r's'=(r'\pm s')^2.
\]
The targeted search also inspected the master-tuple papers of Peschmann. They establish the master-tuple reduction, the Master-Hit square condition, the space-diagonal norm, and the genus-three curve encoding their simultaneous global square conditions. The inspected text does not identify the M-154 balanced-prime sign with the exact \(r'\pm s'\) factor in the secondary primitive triple.

Relevant sources:
- Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072, especially the master-tuple setup and the simultaneous-square genus-three reduction: https://arxiv.org/abs/2604.28072.
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks*, arXiv:2605.00573, especially §2 and the Gaussian norm discussion: https://arxiv.org/abs/2605.00573.
- The classical primitive Pythagorean parametrization is standard; it is not claimed as new.

No equivalent cuboid-specific sign-transfer statement was located in the inspected literature. Novelty is therefore claimed narrowly and provisionally for the cross-theorem identification (2)–(4), not for Euclid parametrization or the square identities themselves. This is not an exhaustive MathSciNet/zbMATH or multilingual priority search.

## 6. Scope and consequence

M-156 does **not** show that balanced primes are impossible, does not impose \(p\equiv1\pmod4\), and does not repair M-143/M-144's global \(Z\)-support proof by itself. In particular, primes dividing a leg of a primitive Pythagorean triple need not be \(1\bmod4\).

It does supply the missing exact sign bookkeeping: any future global exclusion of balanced primes can track the prime through the secondary Euclid factor selected by \(\delta\epsilon\), while keeping it distinct from the E1 \(r_\pm\) channels.

\(\square\)
