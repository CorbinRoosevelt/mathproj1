# M-164 — balanced ordinary-edge primes: even-support blindness and cross-network visibility

**Date:** 2026-12-11  
**Type:** exact conditional cross-family synthesis, with an open global-realizability question.  
**Status:** hand proof from M-83/M-107/M-116/M-139/M-148/M-154/M-156. This is not a perfect-cuboid construction or obstruction.

## 1. The pattern found by scanning the full M-series

The early valuation-star system (M-83/M-107) is organized around
\[
N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
\]
The later balanced-prime work (M-153/M-154/M-156) concerns an ordinary-edge prime that can divide both a physical gcd atom and a normalized face hypotenuse. These systems appear at first to conflict: the star system says primes of \(N_{\rm odd}\) occupy a rigid three-leg pattern, while the balanced-prime system allows an extra overlap in the matching-square-root coordinate.

The missing observation is that a balanced prime has **even total physical valuation**, so it is not in \(N_{\rm odd}\) at all. It is invisible to the early squarefree-support decoder, but remains visible in later Gaussian, hypotenuse, and Euclid-factor coordinates.

This leads to the question:

> **Question.** Is a balanced ordinary-edge prime actually excluded by the global perfect-cuboid equations, or is it a distinct even-support state that the \(N_{\rm odd}\)-based star theorems cannot see? If it survives, how is it routed through the matching-hypotenuse, E1-root, and secondary-Euclid networks?

The exact answer is: the local equations allow it; conditional on a global perfect cuboid with such a prime, its complete visibility signature is determined below. Whether any genuine perfect cuboid realizes the state remains open.

## 2. Balanced-prime hypotheses and physical coordinates

Use the master tuple
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\qquad
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
with \(g=\gcd(U_1,U_2)\), and the physical normalization
\[
A=g u_0v_0,\quad B=v_0V_1,\quad C=u_0V_2,
\qquad E=v_0W_1,\quad F=u_0W_2.
\]
Let \(p\) be an odd prime satisfying the balanced conditions of M-153/M-154:
\[
p\mid U_2W_1,\qquad p\nmid U_1V_1V_2.
\]
Put
\[
u=v_p(U_2)>0,\qquad w=v_p(W_1)>0.
\]
Then \(p\nmid g u_0 V_1V_2W_2\), and the physical coordinates satisfy
\[
v_p(A)=v_p(B)=u,\qquad v_p(C)=v_p(D)=0.
\]
In particular,
\[
v_p(v)=u,\qquad p\mid x_E=\frac{E}{v q_C},\qquad
v_p(x_E)=w,
\]
while
\[
p\nmid q_Aq_Bq_Cu e x_Fx_G.
\]
Here \(u,v,e\) in the last display denote the physical gcd atoms, not the master Euclid parameters. Thus \(p\mid Z=x_Ex_Fx_G\), and it is the single-coordinate Z-support case \((v_p(x_E),v_p(x_F),v_p(x_G))=(w,0,0)\).

## 3. The even-support blind spot

Since the only physical edge valuations are \(v_p(A)=v_p(B)=u\),
\[
v_p(ABCD/2)=2u\equiv0\pmod2.
\]
Therefore
\[
\boxed{p\nmid N_{\rm odd}.}
\]
This is the key reconciliation. M-83, M-107, M-112, M-114, and M-163 make assertions for primes in \(N_{\rm odd}\); none of those assertions classifies this balanced prime. In particular, M-107's odd six-leg product valuation is not contradicted: the six normalized matching-leg valuations here are
\[
\boxed{(0,0,0,0,0,2u)}
\]
in the order \((AD/K_A,BC/K_A,BD/K_B,AC/K_B,CD/K_C,AB/K_C)\). Their total is even, exactly as it must be for a prime outside \(N_{\rm odd}\).

So the early K4 star is not wrong or incomplete on its stated domain. Its domain is the odd squarefree support; balanced ordinary-edge primes form a separate even-support layer.

## 4. Visibility in the nine-hypotenuse network

M-139 applies to every prime dividing \(Z\), not only to primes in \(N_{\rm odd}\). Since only \(x_E\) is p-divisible, the nine primitive hypotenuse valuations are
\[
\boxed{(0,0,w,0,0,0,w,w,0)}
\]
in the order
\[
(F_A,F_B,F_C,H_A,H_B,H_C,h_A,h_B,h_C).
\]
Thus p occurs in exactly three hypotenuses, namely \(F_C=q_Cx_E\), \(h_A=x_Ex_F\), and \(h_B=x_Ex_G\), each to exponent \(w\). This is precisely the one-coordinate Z-side case of M-139, not a violation of its 3/5 occupancy trichotomy.

The prime is therefore:
- invisible to \(N_{\rm odd}\);
- visible in the matching-square-root coordinate \(x_E\) and in \(Z\);
- visible in exactly one of the six normalized matching legs, with exponent \(2u\);
- visible in exactly three of the nine primitive hypotenuses, each with exponent \(w\).

The explicit Euler brick \((85,720,132)\) from M-153 realizes \(p=5,u=w=1\), with \(v=5\) and \(x_E=145\). Its body diagonal is not integral, so it witnesses the Euler-brick/local profile only, not a perfect cuboid.

## 5. E1 roots and the secondary Euclid pair

Assume the global perfect-cuboid square conditions, so the two E1 Brahmagupta roots \(r_+,r_-\) exist. M-148's one-coordinate root-allocation theorem, as applied in M-156, places a balanced prime outside \(g\) outside both E1 roots:
\[
\boxed{p\nmid r_+r_-.}
\]
This is not an absence from all Gaussian arithmetic. M-154 proves that if the global master and space-diagonal roots \(t,s\) exist, then a unique sign \(\eta\) satisfies
\[
v_p(s-\eta t)=2u.
\]
M-156 then writes the primitive secondary Pythagorean triple
\[
\left(\frac{s}{h},\frac{t}{h},\frac{U_1U_2}{h}\right)
=(r'^2+s'^2,\ 2r's',\ r'^2-s'^2),
\qquad h=gq_A,
\]
and proves
\[
\boxed{v_p(r'^2-s'^2)=u.}
\]
Exactly one of \(r'-s'\) and \(r'+s'\) carries the full p-power:
\[
\eta=+1\iff v_p(r'-s')=u,
\qquad
\eta=-1\iff v_p(r'+s')=u.
\]
Hence the balanced prime has a sharp channel signature: it is absent from both E1 Brahmagupta roots, but present in exactly one secondary Euclid factor. The secondary pair \(r'\pm s'\) is not the E1 root pair \(r_\pm\).

## 6. What the simultaneous square conditions do locally

M-154 proves that, under the balanced hypotheses, both radicands
\[
(V_1U_2)^2+(U_1V_2)^2,
\qquad
(W_1U_2)^2+(U_1V_2)^2
\]
are automatically squares in \(\mathbb Z_p\) for every odd p. Thus no one-prime valuation or Hensel obstruction removes this state. If global roots exist, the exact signed congruence above follows.

This does **not** prove global realizability. It says only that a proof excluding the state must use a genuinely global relation, not the local square conditions at p alone.

## 7. Literature check

The search looked for the balanced condition \(p\mid U_2W_1\), \(p\nmid U_1V_1V_2\), or an equivalent theorem routing its prime through the ordinary gcd atom, normalized hypotenuse, E1 roots, and secondary Euclid factors.

The inspected literature supplies adjacent ingredients:
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (arXiv:2605.00573), gives the master-tuple norm, the separate space-diagonal square condition, and the exponent-one blocker program. It does not state this balanced-prime cross-network signature. https://arxiv.org/abs/2605.00573
- Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks* (arXiv:2604.09328), supplies the simultaneous-square/genus-three framework, not this ordinary-atom/normalized-hypotenuse allocation. https://arxiv.org/abs/2604.09328
- Peschmann, *A torsion-intersection proof ... on 1,072 explicit master-tuple fibers* (arXiv:2604.28072), treats explicit master-tuple fibers and the genus-five/Kummer obstruction, but the inspected material does not state this prime-routing signature. https://arxiv.org/abs/2604.28072
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), gives a Gaussian-integer cuboid parametrization, not the four-network valuation dictionary. https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Wongpradit–Sangwisut (2023), *The group of primitive Pythagorean triples over Gaussian integers*, supplies the standard Gaussian Pythagorean-triple structure, not the cuboid-specific balanced-prime routing. https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/

**Literature answer:** no equivalent result was found in the inspected sources. The local square-solubility and Euclid-factor identities are standard consequences of the displayed equations; the candidate-new content is their exact synthesis with the physical atom, six-leg, nine-hypotenuse, and E1-root support layers. This is a targeted literature assessment, not an absolute priority certificate.

## 8. Conclusion and remaining question

The seeming conflict is a false positive: balanced ordinary-edge primes have even valuation in \(ABCD/2\), so the \(N_{\rm odd}\)-based star and support laws never claimed to classify them. The later networks do see them, in a rigid way. The local square conditions permit the profile, and the secondary Euclid pair records its sign; the E1 roots do not.

**Open global question:** can the M-154 congruence and M-156 secondary-factor assignment be coupled to the other two Gaussian body representations or to the exponent-one blocker to prove that no balanced ordinary-edge prime can occur in a genuine perfect cuboid? No such global exclusion is established here.

\(\square\)
