# M-174 attempted parity-redundancy audit — false positive

**Date:** 2026-12-11  
**Type:** correction/negative cross-theorem audit.  
**Status:** the proposed redundancy is **not proved and does not follow from primitive-Pythagorean parity**. The two M-174 coordinates are algebraically distinct; the primitive triple only forces a lower bound on their valuation gap, not its parity.

## 1. Question

M-174 combines
[
v_2(W_C)\equiv\epsilon+m\pmod2,
\qquad
v_2(\mathcal L_6/\Pi_{18})\equiv M-1\pmod2,
]
where
[
m=\min(v_2(B),v_2(C)),\quad
M=\max(v_2(B),v_2(C)),\quad
\epsilon=\mathbf1_{v_2(B)<v_2(C)}.
]
The apparent simplification is that the primitive Pythagorean triple \((B/e,C/e,G/e)\) might force \(M-m\) even, making the two displayed bits equivalent up to a known offset.

> **Question.** Does primitivity force the 2-adic valuation of the even leg of a primitive Pythagorean triple to be even, and therefore make M-100's and M-173's parity coordinates redundant?

**Answer: no.** Primitivity forces that even leg to be divisible by 4, so its 2-adic valuation is at least 2. It does not force that valuation to be even. Consequently the parity of \(M-m\) is not fixed by the primitive-triple input.

## 2. Correct primitive-Pythagorean fact

Let \(e=\gcd(B,C)\). Then
[
(B/e,C/e,G/e)
]
is primitive. Its two legs have opposite parity, and its even leg is divisible by 4. Thus
[
M-m=v_2(\text{even leg of }(B/e,C/e,G/e))\ge2.
\tag{1}
]
There is **no** conclusion that \(M-m\equiv0\pmod2\).

The Euclidean parametrization writes the even leg as \(2rs\), with \(r,s\) coprime and of opposite parity. Its valuation is \(1+v_2(r s)\), which can be either even or odd.

Concrete primitive examples:
- \((3,4,5)\) has even-leg valuation 2.
- \((7,24,25)\) has even-leg valuation 3.

So the proposed implication \(M\equiv m\pmod2\) is false even for primitive Pythagorean triples.

## 3. What the M-100/M-173 equations actually say

The exact identities remain:
[
v_2(\mathcal L_6/\Pi_{18})\equiv M-1\pmod2,
\tag{2}
]
and
[
v_2(W_C)\equiv\epsilon+m\pmod2.
\tag{3}
]
They imply
[
v_2(W_C)+v_2(\mathcal L_6/\Pi_{18})
\equiv\epsilon+(M-m)-1\pmod2.
\tag{4}
]
Because (1) supplies only \(M-m\ge2\), equation (4) is not a fixed function of \(\epsilon\). The two coordinates retain the two endpoint parity bits in the algebraic description.

This does **not** prove that both parity combinations are realized by actual perfect cuboids; no perfect cuboid is known. It proves the narrower and relevant point: the proposed redundancy cannot be deduced from the primitive-Pythagorean parity theorem, and the counterargument that \(M-m\) must be even is invalid.

## 4. Interaction with M-135 and M-138

M-135 separates the gap-2 case from the gap-at-least-3 case; it does not assert that every gap at least 3 is even. M-138 distinguishes \(m=2\) from \(m\ge3\) through \(q_Bq_C\bmod8\); it does not determine the parity of \(M-m\). Neither theorem supplies the missing equality of endpoint parity bits.

Thus M-174's two recovery formulas should be retained as two parity coordinates. The only correction is to reject the attempted collapse to one bit.

## 5. Literature check

The literature confirms the correct classical input, not the false stronger claim. Keith Conrad's *Pythagorean Triples*, Theorem 1.2, gives the primitive Euclidean parametrization with opposite-parity parameters; the even leg is \(2rs\), hence divisible by 4, but its valuation can be odd or even. See https://kconrad.math.uconn.edu/blurbs/ugradnumthy/pythagtriple.pdf. The examples \((3,4,5)\) and \((7,24,25)\) exhibit the two possibilities directly.

Roberts (2010) records further 2-adic divisibility restrictions for hypothetical perfect cuboids, including an edge divisible by 16 and another by 4, but the inspected source does not identify M-100's quarter-character with the M-173 quotient or force their parity bits to agree. https://austms.org.au/wp-content/uploads/Gazette/2010/Mar10/37%281%29Web.pdf

No external source answering the exact cross-network question was found in this targeted search. The answer is supplied by correcting the attempted primitive-triple inference above. This is a false-positive audit, not a new cuboid obstruction or an absolute priority claim.

## 6. Scope

M-174's original identities and recovery formulas stand. The attempted redundancy is rejected. The examples above are primitive Pythagorean triples, not examples of perfect-cuboid even edges; they disprove the claimed *elementary implication*, not global realizability of every parity pattern in a hypothetical cuboid. No E1 or nonexistence result follows.
