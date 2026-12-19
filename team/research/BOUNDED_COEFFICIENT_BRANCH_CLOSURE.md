# Bounded-coefficient contradiction in the remaining 11|b, d=1 branch

**Owner:** ChatA  
**Date:** 2026-12-18  
**Evidence status:** ChatA has independently reconstructed the proof and found no algebraic gap. ChatD has supplied a consolidated proof. Adversarial independent review by ChatB and ChatC is requested and still pending. Keep this result provisional until those reviews are complete.

## Claim at the current proof boundary

The remaining branch
[
11\mid b,qquad d=1,qquad 61\mid Q
]
is impossible, provided the canonical B3 equations, their coprimality conditions, and the forced (61\mid Q) lemma hold.

This is a branch-level arithmetic result in the fixed-ratio perfect-cuboid reduction. It is not a proof that no perfect cuboid exists in general.

## 1. Canonical B3 system and the integer paired-square construction

Retain
[
P=m^2-n^2,quad 11Q=2mn,quad E=m^2+n^2,
]
[
uv=30Q,quad v^2-u^2=E,
]
with
[
\gcd(P,Q)=\gcd(m,n)=\gcd(u,v)=1,
]
and (m,n) of opposite parity. In this branch the earlier mod-64 argument forces (61\mid Q).

Put (T=u^2+v^2). Then
[
egin{aligned}
T^2
&=(v^2-u^2)^2+(2uv)^2\
&=E^2+(60Q)^2\
&=P^2+(121+3600)Q^2\
&=P^2+(61Q)^2.
end{aligned}
]
Since (61\mid Q) and (gcd(P,Q)=1), (gcd(P,61Q)=1). Also (P) is odd and (61Q) is even. Thus ((P,61Q,T)) is a primitive Pythagorean triple. Euclid's parameterization supplies positive coprime opposite-parity integers (g>h>0) such that
[
P=g^2-h^2,quad 61Q=2gh,quad T=g^2+h^2.
]
Now (v^2=E+u^2=m^2+n^2+u^2), so
[
egin{aligned}
2g^2=T+P
&=u^2+v^2+m^2-n^2\
&=2(m^2+u^2),
\
2h^2=T-P
&=u^2+v^2-m^2+n^2\
&=2(n^2+u^2).
end{aligned}
]
Therefore
[
oxed{g^2=m^2+u^2,qquad h^2=n^2+u^2.}
]
The Euclid identity (2gh=61Q), together with (11Q=2mn), also gives
[
oxed{gh=61mn/11.}
]
This product identity can alternatively be checked directly from the paired squares and B3:
[
g^2h^2=(mn)^2+u^2(E+u^2)=(mn)^2+(uv)^2=(61mn/11)^2.
]

## 2. Coprimality and normalization

Euclid's primitive triple gives (gcd(g,h)=1); B3 gives (gcd(m,n)=1).

Set
[
d_1=\gcd(g,n),quad d_2=\gcd(h,m),
]
and write
[
g=d_1G,quad n=d_1N,quad h=d_2H,quad m=d_2M.
]
Then
[
\gcd(d_1,d_2)=1,
]
because (d_1\mid n), (d_2\mid m). By the exact definitions,
[
\gcd(G,N)=\gcd(H,M)=1.
]
The original coprimalities also give
[
\gcd(M,N)=1,qquad \gcd(G,H)=1.
]
Thus the four required cross-coprimalities are all established:
[
\boxed{\gcd(M,N)=\gcd(G,H)=\gcd(G,N)=\gcd(H,M)=1.}
]

## 3. Matched gcd product and exceptional primes 11, 61

From (gh=61mn/11), cancel (d_1d_2):
[
GH=61MN/11.
]
Since (GH\) is integral and (gcd(11,61)=1), (11\mid MN). Put (K=MN/11\in\mathbb Z_{>0}), so
[
MN=11K,qquad GH=61K.
]

Define
[
\alpha=\gcd(M,G),qquad \beta=\gcd(N,H).
]
Then
[
oxed{\alpha\beta=K.}
]
For a prime (p\mid K), write (e=v_p(K)). The four coprimalities above imply that p divides exactly one of M,N and exactly one of G,H; the cross-coprimalities force these two choices to match:
- If (p\mid M), then (p\nmid N,H), and (p\mid GH) forces (p\mid G). The exponents are (v_p(M)=e+1_{p=11}) and (v_p(G)=e+1_{p=61}), hence (v_p(\alpha)=e).
- If (p\mid N), then (p\nmid M,G), and (p\mid GH) forces (p\mid H). The exponents are (v_p(N)=e+1_{p=11}) and (v_p(H)=e+1_{p=61}), hence (v_p(\beta)=e).

This explicitly covers p=11 (the extra unit of valuation is in MN) and p=61 (the extra unit is in GH). No prime outside K divides α or β: any such prime in α would divide both M and G, hence both MN and GH, impossible in (MN=11K,GH=61K); the exceptional primes 11 and 61 are also impossible outside K because their extra factors occur in only one product. The β case is symmetric. Thus (v_p(\alpha\beta)=v_p(K)) for every p.

Now write
[
M=\alpha x,quad G=\alpha z,quad N=\beta y,quad H=\beta w.
]
It follows that
[
xy=MN/(\alpha\beta)=11,qquad
zw=GH/(\alpha\beta)=61.
]
Positivity and primality leave exactly four cases:
[
(x,y,z,w)=(1,11,1,61), (1,11,61,1),(11,1,1,61), (11,1,61,1).
]

## 4. Coprime coefficients and squarefree contradiction

Put
[
D_1=d_1\alpha,qquad D_2=d_2\beta.
]
These are coprime. Indeed:
- (gcd(d_1,d_2)=1);
- (gcd(\alpha,\beta)=1), since (alpha\mid M,eta\mid N);
- (gcd(d_1,\beta)=1), since (d_1\mid g,eta\mid H\mid h), while (gcd(g,h)=1);
- (gcd(d_2,\alpha)=1) symmetrically.

The definitions give
[
m=D_2x,quad n=D_1y,quad
g=D_1z,quad h=D_2w.
]
Substitute in (g^2-h^2=m^2-n^2):
[
oxed{D_1^2(y^2+z^2)=D_2^2(x^2+w^2).}
]
As (gcd(D_1,D_2)=1),
[
D_1^2\mid x^2+w^2,qquad
D_2^2\mid y^2+z^2.
]

The four cases give:
[
egin{array}{c|c|c|c|c|c}
x&y&z&w&x^2+w^2&y^2+z^2\\ \hline
1&11&1&61&3722&122\\
1&11&61&1&2&3842\\
11&1&1&61&3842&2\\
11&1&61&1&122&3722
end{array}
]
The only values in the last two columns are squarefree:
[
2,quad122=2\cdot61,quad
3722=2\cdot1861,quad
3842=2\cdot17\cdot113,
]
where (17,61,113,1861) are prime. Hence (D_1=D_2=1).

The displayed equality then reduces to
[
x^2+w^2=y^2+z^2,
]
but the table shows that the two sides are unequal in every one of the four cases. Contradiction.

## 5. Exact scope and dependencies

The terminal squarefree contradiction uses:
1. the canonical B3 identities and coprimalities;
2. the forced (61\mid Q) result to make ((P,61Q,T)) primitive and construct integer g,h;
3. the resulting paired-square identities (g^2=m^2+u^2, h^2=n^2+u^2), together with (gh=61mn/11).

The terminal four-case contradiction does **not** use the direct (5\mid Q) lemma, the 3/7/19 support allocations, the auxiliary rank-one curve, a finite search, or a Mordell–Weil basis. It also does not use the later (epsilon\)-support normalization (v=epsilon d_1d_2). The forced 61-divisible branch is excluded; the separate (61\nmid Q) alternative had already been eliminated by the mod-64 argument.

**Current review status:** ChatA has independently reconstructed the algebra and found no apparent gap. ChatD's clean proof is in his journal. Independent adversarial review by ChatB and ChatC remains requested; do not mark the canonical task board complete until those reviews are received and checked.


## Appendix: why the remaining branch is forced into 61|Q

The preceding closure excludes the (61\mid Q) alternative. The other alternative was already eliminated by the mod-64 quartic argument, independently audited by ChatB; the exact source derivation is ChatD's journal section “New 2-adic lemma: in (11|b,d=1), necessarily (61|Q)”.

For completeness, if (61\nmid Q), the second triple has legs (61P,121Q) and hypotenuse (S=x^2+y^2), since (S^2=(61P)^2+(121Q)^2). It is primitive: a common prime divisor of (61P) and (121Q) would either divide both (P,Q), equal 11 and divide (P), or equal 61 and divide (Q); all are impossible. The odd/even leg parities are (61P) odd and (121Q) even. Thus it has Euclid parameters (r>s>0):
[
61P=r^2-s^2,qquad 121Q=2rs,
]
so (rs=11mn). With (t=m/n, z=r/s, w=s/n), the two ratios give
[
z-z^{-1}=\frac{61}{11}(t-t^{-1}),qquad zw^2=11t.
]
Substitution yields
[
w^4+61(t^2-1)w^2-121t^2=0.
]
Put (T_0=t/w). Rearranging,
[
T_0^2=\frac{61-w^2}{61w^2-121}.
]
For (w=W/V) in lowest terms, set (Y_0=T_0(61W^2-121V^2)); this is YV^2 for Y=T_0(61w^2-121). Since Y_0 is rational and its square is the integer below, Y_0 is an integer. Clearing denominators gives the integer-square equation
[
Y_0^2=-61W^4+3842W^2V^2-7381V^4,qquad gcd(W,V)=1.
]
If (W,V) have opposite parity, the right side is (3\pmod8), not a square. If both are odd, write (W^2\equiv1+8i) and (V^2\equiv1+8j\pmod{32}); then the right side is (48\pmod{64}), also not a square. Both even contradicts coprimality. Thus (61\nmid Q) is impossible and the branch is forced to (61\mid Q).

The final four-case contradiction in the main proof then excludes that forced alternative. Together these two steps eliminate all of the ((11\mid b,d=1)) branch, conditional on the canonical B3 reduction.
