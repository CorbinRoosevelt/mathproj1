# E1 parameter-product quadratic-residue obstruction

**Date:** 2026-12-10  
**Status:** exact necessary local criterion, hand proof; bounded audit on all primitive Euclid-pair quadruples with parameters at most 100. The simple universal obstruction via (N) modulo (M) is **false**. A five-prime screen was disproved at parameter bound 300. A larger nine-prime screen survives the exact bounded tests through parameter bound 500, but remains unproved. No perfect-cuboid nonexistence result is claimed.

## 1. The parameter-product form

Use
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\qquad
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2.
\]
Let
\[
H=q_Bq_C=\gcd(W_1W_2,V_1V_2),
\quad
N=\frac{W_1W_2}{H},
\quad
M=\frac{2abmn}{H}=\frac{V_1V_2}{2H}.
\]
The exact M-44/M-45 reduction says that E1 is equivalent to the existence of coprime, opposite-parity positive integers \(r>s>0\) such that
\[
\boxed{r^2+s^2=N,\qquad rs=M.}\tag{1}
\]
In particular, \(\gcd(N,M)=1\).

## 2. The local residue lemma

**Lemma.** If (1) has a solution, then:

1. \(N\equiv1\pmod8\);
2. for every odd prime \(p\mid M\),
   \[
   \boxed{\left(\frac Np\right)=1.}\tag{2}
   \]
Equivalently, \(N\) is a square modulo \(M\).

**Proof.** Since \(r,s\) are coprime and of opposite parity, exactly one is even. From
\[
v_2(M)=1+v_2(abmn)\ge3
\]
and \(rs=M\), the even one is divisible by \(8\). Hence \(r^2+s^2\equiv1\pmod8\).

Now let \(p\) be an odd prime dividing \(M=rs\). Coprimality implies that \(p\) divides exactly one of \(r,s\). Reducing \(N=r^2+s^2\) modulo \(p\), the other parameter is a unit, so \(N\) is a nonzero square modulo \(p\). This proves (2).

For odd prime powers, a unit is a square modulo \(p^e\) exactly when it is a quadratic residue modulo \(p\). For the 2-primary part, an odd integer is a square modulo \(2^e\), \(e\ge3\), exactly when it is \(1\bmod8\). Since \(\gcd(N,M)=1\), these conditions together are equivalent to \(N\) being a square modulo \(M\). \(\square\)

This is a useful sieve: any odd \(p\mid M\) with \((N/p)=-1\), or \(N\not\equiv1\bmod8\), rules out E1 for that Master-Hit.

## 3. Why the universal residue-obstruction lemma fails

A tempting global strengthening would be:

> Every admissible Master-Hit has either \(N\not\equiv1\pmod8\), or an odd prime \(p\mid M\) with \((N/p)=-1\).

The bounded exact audit disproves this strengthening. With each Euclid parameter bounded by 100:

- 2,040 primitive opposite-parity Euclid pairs were generated;
- 270 ordered quadruples satisfied the master-square condition;
- 116 of those passed \(N\equiv1\bmod8\);
- 38 passed every odd-prime Legendre-symbol test;
- 18 passed both local conditions.

Thus the residue sieve removes 252 of the 270 Master-Hits, but it does not eliminate all of them. The remaining 18 are counterexamples to the **proposed universal local obstruction**, not counterexamples to E1 and not perfect cuboids.

Two explicit survivors illustrate the distinction.

### Survivor A: one normalized factor is already a square

For
\[
(a,b,m,n)=(8,5,11,2),
\]
one obtains
\[
H=5,\quad N=2225,\quad M=352=2^5\cdot11.
\]
Here \(N\equiv1\bmod8\) and
\[
\left(\frac{2225}{11}\right)=1.
\]
But the two coprime Brahmagupta factors are
\[
R_0=\frac{W_1W_2+V_1V_2}{H}=2929,
\qquad
L_0=\frac{W_1W_2-V_1V_2}{H}=1521=39^2.
\]
The other factor \(2929\) is not a square, so E1 still fails.

### Survivor B: both normalized factors are nonsquares

For
\[
(a,b,m,n)=(11,8,32,13),
\]
one obtains
\[
H=1,\quad N=220705,\quad M=73216=2^9\cdot11\cdot13.
\]
Again \(N\equiv1\bmod8\), and
\[
\left(\frac{N}{11}\right)=
\left(\frac{N}{13}\right)=1.
\]
Nevertheless,
\[
R_0=367137,\qquad L_0=74273
\]
are both nonsquares. Thus even complete success of the local square-residue tests does not imply the two global coprime square conditions.

The companion script e1_parameter_product_quadratic_residue_audit.py reproduces the bounded enumeration using exact integer arithmetic and trial-division factorization.

## 4. Fixed-prime screens: the five-prime candidate fails, a larger screen survives bounded tests

For each Master-Hit, inspect
\[
R_0=(W_1W_2+V_1V_2)/H,\qquad
L_0=(W_1W_2-V_1V_2)/H.
\]
If E1 holds, both are integer squares. A nonzero quadratic nonresidue for either factor modulo any prime is therefore an immediate obstruction.

### 4.1 The original five-prime candidate is false

The proposed set \(\{3,5,7,11,17\}\) covered every Master-Hit through parameter bound 250, but fails at bound 300. For
\[
(a,b,m,n)=(139,32,296,65),
\]
the exact values are
\[
H=65,\quad R_0=34\,012\,665,\quad L_0=23\,479\,801.
\]
Their residues modulo the five primes are
\[
\begin{array}{c|cc}
p&R_0\bmod p&L_0\bmod p\\\hline
3&0&1\\
5&0&1\\
7&1&2\\
11&5&4\\
17&0&13
\end{array}
\]
and every displayed residue is a square (zero is allowed). Both integers are nonsquares. The second survivor is
\[
(a,b,m,n)=(87,16,308,95),\quad
H=5,\quad R_0=195\,170\,221,\quad L_0=130\,002\,349,
\]
which also passes all five tests while both factors are nonsquares. Thus the five-prime candidate lemma is disproved.

### 4.2 A nine-prime empirical screen

Expanding the fixed set to the first nine odd primes,
\[
\mathcal P_9=\{3,5,7,11,13,17,19,23,29\},
\]
gives the following exact bounded census:

| Parameter bound | Master-Hits | Blocked by at least one prime in \(\mathcal P_9\) | Survivors |
|---:|---:|---:|---:|
| 100 | 270 | 270 | 0 |
| 250 | 894 | 894 | 0 |
| 300 | 1,104 | 1,104 | 0 |
| 350 | 1,320 | 1,320 | 0 |
| 400 | 1,522 | 1,522 | 0 |
| 500 | 2,026 | 2,026 | 0 |

Here a hit is “blocked” if \(R_0\) or \(L_0\) is a nonzero quadratic nonresidue modulo at least one prime in \(\mathcal P_9\). The screen is not a proof of a universal statement. It is simply the next surviving finite pattern after the five-prime version was falsified.

The optimized exact audit is e1_fixed_prime_screen.cpp (compile with c++ -O3 -std=c++17 e1_fixed_prime_screen.cpp -o e1_fixed_prime_screen; run, for example, ./e1_fixed_prime_screen 500). It checks the master-square condition with 128-bit integer arithmetic and reports every hit not blocked by the nine primes. The Python companion e1_parameter_product_quadratic_residue_audit.py --bound 100 checks the same screen at smaller bounds while also reporting the N mod M necessary conditions.

**Why this is not yet a lemma.** More strongly, no finite collection of congruence conditions can by itself establish this screen. Let \(q\) be any positive modulus, write \(q=2^e q_{\rm odd}\), and choose \(K\) divisible by \(q_{\rm odd}\). Choose \(t\) sufficiently large and set
\[
(a,b,m,n)=(2^tK,1,2^tK,1).
\]
These are primitive opposite-parity Euclid pairs. Writing
\[
U=4^tK^2-1,\quad V=2^{t+1}K,\quad W=4^tK^2+1,
\]
we have \(U_1=U_2=U\), \(V_1=V_2=V\), \(W_1=W_2=W\), and
\[
q_B=q_C=1,\quad H=1,\quad R_0=W^2+V^2,\quad L_0=W^2-V^2.
\]
By choosing \(K\) and \(t\) as above, \(V\equiv0\) and \(W\equiv1\pmod q\), while \(2(VU)^2\equiv0\pmod q\). Hence
\[
M_{\rm master}=(V_1U_2)^2+(U_1V_2)^2
=2(VU)^2\equiv0\pmod q,\qquad
R_0\equiv L_0\equiv1\pmod q.
\]
So the master norm and both normalized factors are simultaneously quadratic residues modulo **any prescribed finite modulus**. (The master norm is exactly twice a square and therefore is not an integer square; this construction is a local-solubility witness, not a Master-Hit.) Consequently, no proof based solely on congruence obstructions modulo a fixed finite set of moduli can settle E1. The essential missing input must distinguish the exact global square equation from its local reductions.

## 5. What this says about the missing lemma

The local conditions are not the missing global fact. They only show that the hypothetical Euclid factors \(r,s\) are locally possible at every prime dividing their product. A successful global obstruction must use more than the square class of \(N\) modulo \(M\).

The remaining exact target can be stated in either of two equivalent ways:

- **Divisor form:** for every admissible Master-Hit, no divisor \(d\mid M\) with \(\gcd(d,M/d)=1\) and the required parity can satisfy
  \[
  d^2+(M/d)^2=N.
  \]
- **Coprime-factor form:** at least one of
  \[
  R_0=\frac{W_1W_2+V_1V_2}{H},\qquad
  L_0=\frac{W_1W_2-V_1V_2}{H}
  \]
  is nonsquare.

The second formulation is exactly the universal E1 obstruction already identified in the repository; it is not proved here. The useful advance is a rigorously proved local sieve and a finite, explicit diagnosis of its limitation. The next attempt should target a global constraint on the **actual complementary divisors** \(r,s\), using the master-square equation and six-triangle side-gluing, rather than trying to force a nonsquare residue at a prime dividing \(M\).

## 6. Scope and literature boundary

Peschmann's *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (arXiv:2605.00573) treats the universal E1 obstruction as a conjectural phenomenon supported by extensive factorization data. The local lemma above is elementary and is not claimed as a novel theorem in the literature. The finite audit does not establish a universal statement. See the repository's E1/M-44/M-45 notes for the exact factorization and gcd dependencies.
