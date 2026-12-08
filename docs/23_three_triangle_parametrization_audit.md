# 23. Audit of the three-triangle parametrization

Status: correction and scope clarification. This note audits the parametrization proposed after docs/21. It records an important parity correction and closes the resulting equation as a reparametrization of the original space-diagonal equation, not a new arithmetic obstruction.

## 1. Parity of the three shared edges

For a primitive cuboid, exactly one of (a,b,c) is odd. Since (g) is odd and each body-diagonal triangle has odd hypotenuse, its two legs have opposite parity. The scales (r_4,r_5,r_6) divide (g), so they are odd and do not change the parity of the shared edges (c,b,a).

Consequently, among the three shared edges (c,b,a), exactly one is odd and two are even. It is therefore incorrect to parametrize all three shared edges as (2r_jm_jn_j).

For each primitive Pythagorean triple choose coprime (m_j,n_j) of opposite parity, with
[
h_j=m_j^2+n_j^2=g/r_j.
]
Up to signs and interchange of the two legs, the shared edge is
[
egin{aligned}
c/r_4&=L_4,quad L_4in{2m_4n_4, m_4^2-n_4^2},\
b/r_5&=L_5,quad L_5in{2m_5n_5, m_5^2-n_5^2},\
a/r_6&=L_6,quad L_6in{2m_6n_6, m_6^2-n_6^2}.
end{aligned}
]
Exactly one of (L_4,L_5,L_6) is odd; the other two are even.

## 2. The proposed compatibility equation

The space-diagonal equation becomes
[
r_4^2L_4^2+r_5^2L_5^2+r_6^2L_6^2=g^2.
]
Using (g=r_jh_j) gives
[
oxed{left(rac{L_4}{h_4}ight)^2+
left(rac{L_5}{h_5}ight)^2+
left(rac{L_6}{h_6}ight)^2=1.}
	ag{23.1}
]
This identity is correct, but it is exactly
[
(c/g)^2+(b/g)^2+(a/g)^2=1.
]
Thus it is the original space-diagonal equation in normalized Pythagorean parameters. It is not an additional relation and does not couple distinct primes in a new way.

The individual identities (r_jh_j=g) are just the hypotenuse parametrizations. No cross-prime restriction follows from (23.1) without an additional argument.

## 3. What this closes

The idea “eliminate the triangle scales from the three Gaussian/Pythagorean parametrizations and obtain a new rational-point obstruction” does not, by itself, produce a new obstruction. Equation (23.1) is a reparametrization of the cuboid equation.

Any continuation along this route must derive a further consequence using the simultaneous integrality, pairwise-coprime scale conditions, or the face-diagonal compatibility—not merely restate the sum-of-squares identity.

## 4. Correction log

- The earlier schematic claim that all three shared edges can be written (2r_jm_jn_j) was wrong: one shared edge is odd and must be represented by the difference-of-squares leg.
- The corrected mixed-leg parametrization above is exhaustive up to the usual signs/interchanges.
- The equation obtained after eliminating (r_j) is valid but tautological. It is not a new theorem or a support-bound mechanism.
