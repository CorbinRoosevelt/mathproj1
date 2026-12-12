# E1 inert-prime local square obstruction

**Date:** 2026-12-11  
**Claim:** M-181  
**Status:** exact necessary local condition for E1 at every inert prime dividing the second Euclid difference, plus a bounded reproducible audit. This is an adaptive prime test, not a proof of E1.

## 1. E1 root factorization

Use
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2.
\]
Put
\[
q_B=\gcd(W_2,V_1),\quad q_C=\gcd(W_1,V_2),\quad H=q_Bq_C,
\]
\[
R=W_1W_2+V_1V_2,\qquad L=W_1W_2-V_1V_2.
\]
For a Master-Hit, E1 is equivalent to
\[
\boxed{R/H=r_+^2,\qquad L/H=r_-^2,\qquad \gcd(r_+,r_-)=1.}
\tag{1}
\]
Define the second-parameter difference
\[
N=V_2^2-U_2^2.
\]

## 2. The inert-prime theorem

**Theorem (M-181).** Let \(p\equiv7\pmod8\) be an odd prime dividing \(N\). Then
\[
p\nmid H R L.
\]
Consequently, if E1 holds, both normalized root factors must be quadratic residues modulo p:
\[
\boxed{
\left(\frac{R/H}{p}\right)=
\left(\frac{L/H}{p}\right)=1.
}
\tag{2}
\]
In particular,
\[
\boxed{
\left(\frac{a^4+b^4}{p}\right)=1.
}
\tag{3}
\]

**Proof.** Since \(\gcd(U_2,V_2)=1\) and \(p\mid V_2^2-U_2^2\), p divides neither \(U_2\) nor \(V_2\). Thus
\[
W_2^2=U_2^2+V_2^2\equiv2V_2^2\not\equiv0\pmod p,
\]
so p does not divide \(W_2\). It follows that p does not divide \(q_B=\gcd(W_2,V_1)\); and since p does not divide \(V_2\), it does not divide \(q_C=\gcd(W_1,V_2)\). Hence \(p\nmid H\).

Next suppose p divides \(R\) or \(L\). Since p divides neither \(W_2\) nor \(V_2\), the relation
\[
W_1W_2\equiv\pm V_1V_2\pmod p
\]
shows that p cannot divide \(V_1\): otherwise it would divide \(W_1\), contradicting \(\gcd(W_1,V_1)=1\). It also cannot divide \(W_1\). We may therefore divide by \(V_1W_2\), obtaining
\[
\left(\frac{W_1}{V_1}\right)^2
\equiv\left(\frac{V_2}{W_2}\right)^2
\equiv\frac12\pmod p.
\]
Since \(W_1^2=U_1^2+V_1^2\), this forces
\[
\left(\frac{U_1}{V_1}\right)^2\equiv-\frac12\pmod p.
\]
But for p≡7 mod8, \((2/p)=1\) and \((-1/p)=-1\), so \((-1/2/p)=-1\). Contradiction. Thus p divides neither R nor L.

If (1) holds, both R/H and L/H are integer squares. Since p is coprime to H,R,L, their residues are nonzero squares, proving (2). Finally,
\[
\begin{aligned}
RL
&=(W_1W_2)^2-(V_1V_2)^2\\
&\equiv V_2^2(2W_1^2-V_1^2)\\
&=V_2^2(2U_1^2+V_1^2)\\
&=2V_2^2(a^4+b^4)\pmod p.
\end{aligned}
\]
By (2), RL is a square modulo p; \(V_2^2\) is a nonzero square and \((2/p)=1\). Hence (3). \(\square\)

## 3. A quadratic-residue symbol in Q(sqrt(2))

The full condition (2) has a useful number-field form. Since p≡7 mod8, 2 is a square modulo p. Let
\[
\omega_p=W_2/V_2\pmod p,\qquad \omega_p^2=2,
\]
and let
\[
\mathfrak p_p=(p,\sqrt2-\omega_p)
\]
be the corresponding prime of \(\mathbb Z[\sqrt2]\). It divides
\[
\theta=W_2-V_2\sqrt2,\qquad
N_{\mathbb Q(\sqrt2)/\mathbb Q}(\theta)=U_2^2-V_2^2=-N.
\]
Set
\[
\alpha=V_1+W_1\sqrt2
=\sqrt2\bigl(a^2+b^2+ab\sqrt2\bigr).
\]
Its norm is
\[
N(\alpha)=V_1^2-2W_1^2=-2(a^4+b^4).
\]
Also
\[
\theta=(m-n-n\sqrt2)(m+n-n\sqrt2),
\]
so the two factors correspond to \(U_2-V_2\) and \(U_2+V_2\). Then
\[
R/V_2\equiv\alpha\pmod{\mathfrak p_p}.
\]
The exact two-factor identities are
\[
R=V_2\alpha+W_1\theta,\qquad
L=W_1\bar\theta-V_2\alpha.
\]
They expose the leading-unit issue at primes where alpha and theta share a prime ideal: the two terms in R can have equal valuation and cancel, while the E1 condition requires the resulting rational valuations in R/H and L/H to be even. At p≡7 the preceding proof shows alpha is a unit at the selected prime, so this cancellation issue does not arise.

Thus the R-side of (2) is equivalently
\[
\boxed{
\left(\frac{\alpha}{\mathfrak p_p}\right)
=
\left(\frac{V_2H}{p}\right).
}
\tag{4}
\]
This places the inert-prime E1 test on the prime ideals selected by the factorization of \(W_2-V_2\sqrt2\). Multiplying (4) over these primes suggests a quadratic-reciprocity approach in \(\mathbb Q(\sqrt2)\). The p≡1 mod8 factors of N, common factors of alpha and theta, and the 2-adic contribution still need to be controlled; no global reciprocity contradiction is established.

## 4. Exact bounded audit

The companion script e1_inert_prime_local_square_sieve.py enumerates primitive opposite-parity Euclid pairs up to a command-line parameter bound (100 by default), tests the master-square condition exactly, factors N by trial division, and applies (2) at every p≡7 mod8 dividing N. Run `python3 e1_inert_prime_local_square_sieve.py 150` to reproduce the second column.

| Exact bounded test | Bound 100 | Bound 150 |
|---|---:|---:|
| Primitive Euclid pairs | 2,040 | 4,582 |
| Master-Hits | 270 | 462 |
| Master-Hits with at least one p≡7 mod8 dividing N | 264 | 452 |
| Master-Hits with no such inert prime | 6 | 10 |
| Fail the weaker product condition (3) somewhere | 222 | 362 |
| Pass the weaker product condition everywhere | 42 | 90 |
| Fail the full two-root condition (2) somewhere | 250 | 424 |
| Pass the full two-root condition everywhere | 14 | 28 |
| Pass (3) but fail the full condition (2) | 28 | 62 |

The 14 survivors are survivors of this *local test only*, not E1 solutions. For example,
\[
(a,b,m,n)=(15,4,91,80),\quad H=1,\quad N=208455439
\]
has the single inert prime \(p=31\) in N, and both normalized factors are quadratic residues modulo 31, although R/H and L/H are not both integer squares.

A sample failure is
\[
(a,b,m,n)=(6,5,8,5),\quad N=4879.
\]
Here p=7 divides N and L/H is a nonresidue modulo 7, so E1 is ruled out for this Master-Hit by M-181.

These are finite computational observations only. They do not prove that every Master-Hit fails the inert-prime test.

## 5. E1 research significance and next target

M-180 routes every p≡7 prime dividing N into exactly one of the weighted factors \(K_+=VE+UG\) or \(K_-=VE-UG\), with
\[
\sum_{p\equiv7(8)}v_p(K_{\rm sel(p)})
\equiv\mathbf1_{\{C>A\}}\pmod2.
\]
M-181 shows that the *same* primes are absent from the two E1 root factors and from H, so E1 imposes a nontrivial residue condition on their unit parts. This is a genuine bridge between the inert weighted-Kummer channel and the E1 Brahmagupta roots. Since M-128's Smith resonance divisor J divides H, these inert primes are also coprime to J. Thus M-128 controls the valuation channel at primes in H, while M-181 controls unit residue characters at a disjoint inert-prime channel outside H. They are also absent from all four M-145 root-labelled overlaps d_{B,+}, d_{B,-}, d_{C,+}, d_{C,-}, since those divide q_Bq_C and the roots r_±. Under E1, M-178's product bridge further forces \(p\nmid T\): we have \(p\nmid gq_AU_2\) and \(p\nmid r_+r_-\), while
\[
r_+r_-(r'-s')(r'+s')=TU_1U_2,\qquad
(r'-s')(r'+s')=\frac{U_1U_2}{gq_A}.
\]
Taking p-valuations gives \(v_p(T)=0\), hence \(p\nmid D\). The only possible physical edge supports are therefore the ordinary AC edge (p|u), singleton B, or no edge support. M-117's activation table is empty in all three cases: none of the three body Gaussian representations is active at such a prime. So the inert primes tested by M-181 are outside H and J, outside the E1 root factors, and outside the active body-Gaussian support, even though M-180 routes their weighted K± valuation. M-182 shows that the valuation-parity vector of the fifth Kummer factor at these primes is exactly the M-91 affine prediction; the unresolved bridge is therefore the unit character, not valuation parity. They are also outside M-171's balanced set \(\mathcal P_{\rm bal}\): in the ordinary-AC case \(p\mid u\) but \(p\nmid x_F=W_2/q_B\); in the singleton-B and no-edge-support cases none of the balanced atoms is divisible by p. Hence \(p\nmid\mathfrak b_{\rm area}\). The M-142 normalizer has the exact remaining valuation
\[
v_p(W)=
\begin{cases}
3v_p(u),&p\mid u\quad(\text{ordinary AC}),\\
3v_p(B),&p\mid B\quad(\text{singleton B}),\\
0,&\text{no edge support}.
\end{cases}
\]
So these are unbalanced edge/singleton/no-support contributions, not part of the balanced-prime correction.

The next global target is to combine (4) over the selected prime ideals of \(W_2-V_2\sqrt2\), while incorporating the p≡1 factors and the 2-adic term. The bounded survivors show that the p≡7 conditions alone are not sufficient. No E1 proof or perfect-cuboid nonexistence result is claimed.

## 6. Dependencies

- M-106: E1 equivalence to the two coprime square factors R/H and L/H.
- M-111: aggregate p≡7 parity of \(V_2^2-U_2^2\).
- M-180: primewise signed allocation of every inert exceptional prime to K+ or K−.
- M-183: all-prime extension, including the p≡1 mod8 common-prime branch.
- E1_PARAMETER_PRODUCT_QUADRATIC_RESIDUE_OBSTRUCTION_2026-12-10.md: fixed-modulus and parameter-product local tests.
- e1_inert_prime_local_square_sieve.py: exact reproducible bound-100 audit.
