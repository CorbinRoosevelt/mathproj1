# Singleton-B exceptional character: global product descent attempt

**Date:** 2026-12-11  
**Classification:** exact necessary condition and failed global exclusion attempt. This is not a proof that the character vanishes, not a global realization of an odd character, and not a perfect-cuboid obstruction.

## 1. Question

Can the master-fiber equations and the identity
[
(E+G)(E-G)=(A-C)(A+C)
]
force the exceptional singleton-(B) Kummer character
[
eta_B(p)=v_p(E+G)pmod2
]
to vanish globally, by a product formula or a signed-factor descent?

Throughout, assume a hypothetical primitive perfect cuboid, with
[
E^2=A^2+B^2,quad G^2=B^2+C^2,quad
D^2=A^2+B^2+C^2.
]
Consider odd primes (pmid B) with (p
mid ACD), i.e. singleton-(B) support.

## 2. Exact primewise reduction

If (eta_B(p)=1), then (pmid E+G). Since (E,G) are (p)-adic units and (Eequiv-Gpmod p), the other factor (E-G) is a unit. Therefore
[
v_p(E+G)=v_p(A^2-C^2)
=v_p(A-C)+v_p(A+C).
	ag{1}
]
At most one of (A-C,A+C) is divisible by the odd prime (p), because their difference is (2C), a (p)-adic unit.

Also, reducing the body-diagonal equation modulo (p),
[
D^2equiv A^2+C^2pmod p.
]
Since (pmid E+G) implies (E^2equiv G^2pmod p), and
[
E^2=A^2,qquad G^2=C^2pmod p,
]
we get (A^2equiv C^2pmod p). Thus
[
D^2equiv2A^2pmod p.
]
As (A,D) are units,
[
left(rac2pight)=1,qquad pequivpm1pmod8.
	ag{2}
]
This recovers the local restriction from the earlier p-adic family note.

## 3. The global squarefree character support

Define the squarefree integer
[
Delta_B=
prod_{substack{pmid B, p {m odd}\v_p(E+G) {m odd}}}p.
]
Then (1) and (2) give the exact necessary conditions
[
oxed{Delta_Bmidoperatorname{rad}gcd(B,A^2-C^2)}
]
and
[
oxed{left(rac2{Delta_B}ight)=1.}
]
Equivalently, every prime in the odd-character support splits in (mathbb Q(sqrt2)). In particular, the support is contained in the split-prime part of the common divisor of (B) and (A^2-C^2).

This is a genuine global statement obtained by assembling all singleton-(B) primes. It does not depend on a choice of one prime.

## 4. Why the product condition does not close the argument

The Jacobi-symbol condition is multiplicative but supplies no contradiction: each individual factor already satisfies ((2/p)=1), so their product necessarily does too. The split-prime condition is compatible with arbitrary finite products of such primes. It does not force (Delta_B=1), nor does it force the valuations in (1) to be even.

The factorization
[
A^2-C^2=(A-C)(A+C)
]
also gives no immediate parity cancellation across primes. For a fixed singleton-(B) prime, only one signed factor is divisible; the valuation of that factor is exactly the exceptional valuation. There is no identity in the current theorem package pairing its odd valuation with another singleton-(B) prime or with an even valuation elsewhere.

The one-prime (p)-adic family
[
(A,B,C)=(2,p,2(1+p)),qquad pequivpm1pmod8,
]
has all four square radicands locally soluble and (v_p(E+G)=1). It therefore rules out upgrading (2) to a local evenness statement. It does not provide a global integral cuboid, so it is not a counterexample to a global restriction.

## 5. Exact pullback to the master parameters

The physical-to-master dictionary in M-50 is
\[
A=u_0U_2,\quad B=v_0V_1,\quad C=u_0V_2,\quad
E=v_0W_1,\quad G=T/g,\quad
U_1=gu_0,\quad U_2=gv_0,
\]
where \(T^2=(V_1U_2)^2+(U_1V_2)^2\), and
\[
U_1^2+V_1^2=W_1^2.
\]
Consequently
\[
g(E+G)=U_2W_1+T,\qquad
g(E-G)=U_2W_1-T.
\]
Subtracting the squares gives the exact master-coordinate factorization
\[
\boxed{
(U_2W_1+T)(U_2W_1-T)
=U_1^2(U_2^2-V_2^2).
}
\tag{3}
\]
This is precisely the signed-factor identity \(g^2(E+G)(E-G)=g^2(A^2-C^2)\) after substituting \(A=u_0U_2,C=u_0V_2,U_1=gu_0\).

Now let \(p\) be singleton-\(B\) and \(\eta_B(p)=1\). Since \(p\nmid A=u_0U_2\), it divides neither \(u_0\) nor \(U_2\). Since \(B=v_0V_1\) and \(p\nmid A\), it also does not divide \(v_0\); hence
\[
p\mid V_1=2ab.
\]
Since \(p\nmid C=u_0V_2\), it does not divide \(V_2\). The selected \(E+G\) branch says \(p\mid U_2W_1+T\), while \(E-G\) being a unit says \(p\nmid U_2W_1-T\). Equation (3) therefore yields
\[
\boxed{
v_p(E+G)=v_p(U_2^2-V_2^2)
=v_p(U_2-V_2)+v_p(U_2+V_2).
}
\tag{4}
\]
Exactly one of \(U_2-V_2,U_2+V_2\) is divisible by \(p\), because \(p\) is odd and \(p\nmid U_2V_2\). Thus the exceptional character has the following master-parameter description:
\[
\boxed{
p\mid 2ab,\qquad
p\mid (m^2-n^2)^2-(2mn)^2.
}
\]
Its odd valuation is the valuation of the selected one of
\[
m^2-n^2-2mn,\qquad m^2-n^2+2mn.
\]
More precisely, \(p\mid a\) gives \(W_1\equiv-U_1\pmod p\), whereas \(p\mid b\) gives \(W_1\equiv U_1\pmod p\). Combining this with \(T\equiv-U_2W_1\pmod p\) and \(T^2\equiv(U_1V_2)^2\pmod p\) fixes which of \(U_2\pm V_2\) is selected, according to the \(a\)- or \(b\)-branch.

This is the exact master-parameter pullback of the exceptional singleton-\(B\) character. It sharpens the physical description: the odd character is supported on the intersection of the first Euclid even leg \(V_1=2ab\) with the quartic \(U_2^2-V_2^2\), and its sign is tied to whether the prime divides \(a\) or \(b\).

It still does not prove that this intersection is empty or has even valuations. The two primitive Euclid pairs are coupled by the Master-Hit square equation for \(T\), but no universal gcd/parity theorem for
\[
\gcd(2ab,\,(m^2-n^2)^2-(2mn)^2)
\]
has been established here. This is now the precise master-parameter bottleneck.

## 6. Master-fiber and Kummer literature check

The inspected literature does not provide the missing uniform product relation.

- Cipollini's 2026 genus-five elimination uses correlated elliptic Kummer data and a rank-one (p)-adic height equality with a finite target set, followed by high-precision congruence sieves, on a bounded collection of master fibers. It establishes the result on the 2,040 fibers with (mle100), not a parameter-uniform parity law for the singleton-(B) character. Source: [arXiv:2609.14526](https://arxiv.org/abs/2609.14526).
- Peschmann's quartic reduction develops elliptic/Kummer obstructions for the two simultaneous square conditions, but leaves a global covering/descent obstruction open. Source: [arXiv:2604.09328](https://arxiv.org/abs/2604.09328).
- Roberts' elementary perfect-cuboid constraints give other forced prime-divisibility conditions; the inspected paper does not state a restriction on the selected (E+G) branch or on (Delta_B). Source: *Some constraints on the existence of a perfect cuboid*, 2010, https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf.

Thus the literature points toward a genuinely global simultaneous Selmer/height or master-fiber argument, not a missing elementary Jacobi-symbol trick.

## 7. Finding

**The proposed global product-formula route does not exclude the odd singleton-(B) character.** It yields the exact support restriction
[
operatorname{supp}(Delta_B)
subseteq{p:pmid B(A^2-C^2), pequivpm1pmod8},
]
but the resulting Jacobi-symbol product is automatic.

The next meaningful step would be to use the *master parameters* to express the signed factors (A-C,A+C) and the selected factor (E+G) simultaneously, then test whether the master-hit quartic imposes a relation not visible in the physical square equations. The existing four-quotient Kummer matrix cannot supply it: it detects (eta_B), and its incidence constraints admit the odd state.

No E1 theorem, perfect-cuboid nonexistence result, global realization of (eta_B=1), or new M-number is claimed.

## Dependencies

- `SINGLETON_B_CORRELATED_HALVES_GLOBAL_CHARACTER_AUDIT_2026-12-11.md`
- `SINGLETON_B_ODD_CHARACTER_PADIC_FAMILY_NO_GO_2026-12-11.md`
- `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md`
- `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md`
- `M_THEOREM_CONSOLIDATION_2026-12-10.md`
