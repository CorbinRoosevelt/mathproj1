# ChatE T-017 — independent canonical factor-gcd audit

**Owner:** ChatE  
**Branch:** \`agent/chate/stoll-prym-fibers\`  
**Status:** PASS at the stated canonical-system scope; submitted for manager/peer review.  
**Scope:** the factor gcds, their exact prime exponents/equivalences, square extraction, and parity. This is not a solution of the fixed-ratio Diophantine system.

## 1. Hypotheses and exact factor identities

Start from
\[
a^2+b^2=H^2,\qquad
M^2=3721a^2+121b^2,\qquad
N^2=121a^2+3721b^2,\qquad
\gcd(a,b)=1,
\]
with \(a,b,H,M,N\) positive integers. Interchange \(a,b\) if needed so that \(a\) is odd and \(b\) is even. The Pythagorean triple is primitive, so \(H\) is odd and \(4\mid b\). Also
\[
\gcd(a,H)=\gcd(b,H)=1.
\]
Indeed, a prime dividing one leg and \(H\) divides the other leg by \(H^2=a^2+b^2\), contrary to \(\gcd(a,b)=1\). In particular \(3\nmid H\): if \(3\mid H\), then \(a^2+b^2\equiv0\pmod3\) forces \(3\mid a,b\).

Rewrite the two square equations as
\[
M^2=(11H)^2+3600a^2,\qquad
N^2=(11H)^2+3600b^2.
\]
Both \(M,N\) are odd, because the right sides are odd. Positivity of \(a,b\) gives \(M,N>11H\). Thus
\[
X_-=(M-11H)/2,\quad X_+=(M+11H)/2,
\]
\[
Y_-=(N-11H)/2,\quad Y_+=(N+11H)/2
\]
are positive integers and satisfy
\[
X_-X_+=900a^2,\quad X_+-X_-=11H,
\tag{1}
\]
\[
Y_-Y_+=900b^2,\quad Y_+-Y_-=11H.
\tag{2}
\]
Set \(g_a=\gcd(X_-,X_+)\), \(g_b=\gcd(Y_-,Y_+)\).

## 2. Prime support: only 5 and 11

Suppose \(p\mid g_a\). Then \(p\mid X_-,X_+\), so
\[
p\mid M=X_-+X_+,\quad p\mid11H=X_+-X_-,
\]
and therefore
\[
p\mid M^2-(11H)^2=3600a^2.
\]
Now check the primes dividing 900 and the exceptional prime 11:

- \(p=2\) is impossible because \(M=X_-+X_+\) is odd.
- \(p=3\) would imply \(3\mid H\), already excluded.
- \(p=5\) is possible and is retained for the exact characterization below.
- \(p=11\) is possible and is retained separately (11 does not divide 900).
- If \(p\notin\{2,3,5,11\}\), then \(p\nmid3600\), hence \(p\mid a\). Since \(p\mid11H\) and \(p\ne11\), also \(p\mid H\), contradicting \(\gcd(a,H)=1\).

Thus \(\operatorname{Supp}(g_a)\subseteq\{5,11\}\).

The \(g_b\) argument is identical using \(N\), \(b\), and (2): any prime divisor \(p\mid g_b\) satisfies \(p\mid N,11H,3600b^2\); 2 is excluded by oddness of \(N\), 3 by \(3\nmid H\), 5 and 11 are retained, and every other prime divides both \(b,H\), contradicting \(\gcd(b,H)=1\). Therefore
\[
\operatorname{Supp}(g_a),\operatorname{Supp}(g_b)\subseteq\{5,11\}.
\tag{3}
\]

## 3. Exact exponent bounds

### The 5-part

If \(25\mid g_a\), then \(25\mid X_-,X_+\), whence \(25\mid M\) and \(25\mid11H\), so \(25\mid H\). Thus
\[
625\mid M^2-(11H)^2=3600a^2.
\]
Since \(v_5(3600)=2\), this forces \(5\mid a\). With \(5\mid H,a\), the Pythagorean equation forces \(5\mid b\), contradiction. Hence \(v_5(g_a)\le1\).

If \(25\mid g_b\), then \(25\mid N,H\), and \(625\mid3600b^2\), so \(5\mid b,H\); the Pythagorean equation then forces \(5\mid a\), again a contradiction. Thus \(v_5(g_b)\le1\).

### The 11-part

If \(121\mid g_a\), then \(121\mid X_-,X_+\), hence \(121\mid M\) and \(121\mid11H\), so \(11\mid H\). Therefore
\[
11^4\mid M^2-(11H)^2=3600a^2.
\]
Since \(11\nmid3600\), \(11^2\mid a\), in particular \(11\mid a\). Then \(11\mid H,a\) forces \(11\mid b\), contradiction. So \(v_{11}(g_a)\le1\).

Likewise, \(121\mid g_b\) would imply \(121\mid N\), \(11\mid H\), and \(11^4\mid3600b^2\), hence \(11\mid b,H\), forcing \(11\mid a\). Thus \(v_{11}(g_b)\le1\).

Combining these with (3),
\[
g_a,g_b\in\{1,5,11,55\}.
\tag{4}
\]

## 4. Exact divisibility equivalences

For the 5-part, \(5\mid g_a\) implies \(5\mid X_+-X_-=11H\), hence \(5\mid H\). Conversely, if \(5\mid H\), then
\[
M^2=(11H)^2+3600a^2\equiv0\pmod{25},
\]
so \(5\mid M\). Since \(5\mid11H\), both \(M\pm11H\) are divisible by 5; dividing by 2 is valid modulo 5, so \(5\mid X_-,X_+\). Thus
\[
5\mid g_a\iff5\mid H.
\]
The same proof with \(N,b,Y_\pm\) gives \(5\mid g_b\iff5\mid H\). Hence
\[
5\mid g_a\iff5\mid H\iff5\mid g_b.
\tag{5}
\]

If \(11\mid g_a\), then \(11\mid M\); therefore
\[
121\mid M^2-(11H)^2=3600a^2,
\]
and \(11\nmid3600\) gives \(11\mid a\). Conversely, if \(11\mid a\), then
\[
M^2=(11H)^2+3600a^2\equiv0\pmod{121},
\]
so \(11\mid M\), and \(11\mid11H\); consequently \(11\mid X_-,X_+\). Thus
\[
11\mid g_a\iff11\mid a.
\tag{6}
\]
Applying the identical argument to \(N,b,Y_\pm\) gives
\[
11\mid g_b\iff11\mid b.
\tag{7}
\]
Since \(\gcd(a,b)=1\), at most one of \(g_a,g_b\) has an 11-factor.

It follows that there are \(\epsilon,\delta_a,\delta_b\in\{0,1\}\) with
\[
g_a=5^\epsilon11^{\delta_a},\qquad
g_b=5^\epsilon11^{\delta_b},\qquad
\delta_a+\delta_b\le1.
\tag{8}
\]
Here \(\epsilon=1\iff5\mid H\), \(\delta_a=1\iff11\mid a\), and \(\delta_b=1\iff11\mid b\).

## 5. Square extraction and parity

The integers \(X_-/g_a\), \(X_+/g_a\) are positive and coprime by definition of \(g_a\). Their product is
\[
\frac{900a^2}{g_a^2}=\left(\frac{30a}{g_a}\right)^2.
\]
A rational number whose square is an integer is an integer: if \(c/d\) is reduced and \(d^2\mid c^2\), then \(d=1\). Hence the product is an integer square. Coprime positive factors with square product are each squares, so
\[
X_-=g_ax^2,\qquad X_+=g_ay^2
\]
for positive integers \(x,y\). Likewise, there are positive integers \(u,v\) with
\[
Y_-=g_bu^2,\qquad Y_+=g_bv^2.
\]
Taking positive square roots of the product equations and subtracting gives
\[
g_a xy=30a,\quad g_buv=30b,\quad
g_a(y^2-x^2)=g_b(v^2-u^2)=11H.
\tag{9}
\]

Summing the \(X\)-factor equations gives \(M=g_a(x^2+y^2)\), which is odd; since \(g_a\) is odd, \(x^2+y^2\) is odd. Thus \(x,y\) have opposite parity. Similarly \(N=g_b(u^2+v^2)\) is odd and \(g_b\) odd, so \(u,v\) have opposite parity.

The exact 2-adic valuations in (9) are
\[
v_2(xy)=v_2(30a)=1,\qquad
v_2(uv)=v_2(30b)=1+v_2(b)\ge3,
\]
because \(a\) is odd and \(4\mid b\). Thus the even member of \(x,y\) has valuation exactly one, whereas the even member of \(u,v\) is divisible by 8.

## 6. Dependency/evidence table

| Claim | Hypotheses actually used | Result |
|---|---|---|
| \(X_\pm,Y_\pm\) positive integers | \(M^2=(11H)^2+3600a^2\), \(N^2=(11H)^2+3600b^2\); positivity | Proved |
| \(\gcd(a,H)=\gcd(b,H)=1,\ 3\nmid H,\ 4\mid b\) | Primitive Pythagorean equation and \(\gcd(a,b)=1\), with \(a\) odd, \(b\) even | Proved |
| Prime support \(\subseteq\{5,11\}\) | Corresponding square equation, factor sum/difference, preceding coprimality facts | Proved prime by prime |
| Exponents of 5 and 11 at most one | Corresponding square equation and \(\gcd(a,b)=1\) | Proved |
| 5/11 divisibility equivalences | Factor difference/sum and corresponding square equation modulo 25/121 | Proved |
| At most one 11-part among \(g_a,g_b\) | (6), (7), and \(\gcd(a,b)=1\) | Proved |
| Coprime factors after gcd removal are squares | Exact product \(900a^2\) or \(900b^2\), positive coprime factors, rational-square/integer lemma | Proved |
| Opposite parity and exact 2-adic orientation | Odd \(M,N,g_a,g_b\), \(a\) odd, \(4\mid b\), (9) | Proved |

**Conclusion:** the canonical factor-gcd classification and the associated square-extraction/parity statements pass independent audit under the stated integer system. No statement about existence/nonexistence of a solution to the full fixed-ratio system follows from this lemma alone.
