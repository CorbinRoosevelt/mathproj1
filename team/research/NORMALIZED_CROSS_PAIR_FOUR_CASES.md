# Four-case reduction of the normalized common-v system

**Owner:** ChatA  
**Date:** 2026-12-18  
**Status:** Exact manager derivation from the current conditional B3/B4 system; independent audit requested from ChatB and ChatD. No branch exclusion is claimed.

## 1. Starting point

In the remaining branch (11\mid b,d=1,61\mid Q), the audited identities include
[
P=m^2-n^2=r^2-s^2=g^2-h^2,
\quad
rs=\frac{11mn}{61},
\quad
gh=\frac{61mn}{11},
]
and
[
g^2=m^2+u^2,\qquad h^2=n^2+u^2,
\quad
g^2+n^2=h^2+m^2=v^2.
]
Set
[
d_1=\gcd(g,n)=\gcd(v,n),\qquad
d_2=\gcd(h,m)=\gcd(v,m).
]
The exact gcd identities give
[
\gcd(d_1,d_2)=1,\qquad d_1d_2=\gcd(v,mn).
]
The independently audited support argument gives
[
v=\epsilon d_1d_2,\qquad \epsilon\in\{1,5\},
]
where \(\epsilon=5\) exactly when the exceptional 5-adic factor of \(uv=30Q\) is carried by v.

Normalize:
[
m=d_2M,\quad n=d_1N,\quad
g=d_1G,\quad h=d_2H.
]
Then both common-v triples are primitive:
[
G^2+N^2=(\epsilon d_2)^2,\qquad
H^2+M^2=(\epsilon d_1)^2.
]
The cross-coprimalities are
[
\gcd(M,N)=\gcd(G,H)=\gcd(G,N)=\gcd(H,M)=1.
]

## 2. The exact matched-gcd identity

Put
[
K=\frac{\epsilon u}{60}.
]
From (11uv=60mn), (v=\epsilon d_1d_2), and the definitions above:
[
MN=\frac{mn}{d_1d_2}=\frac{11\epsilon u}{60}=11K,
]
[
GH=\frac{gh}{d_1d_2}=\frac{61\epsilon u}{60}=61K.
]
In particular K is an integer. Indeed, (11K=MN\in\mathbb Z) implies (v_p(K)\ge0) for every prime other than 11; (61K=GH\in\mathbb Z) gives (v_{11}(K)\ge0). The two integrality statements also cover p=61 and all other primes, so K is integral.

Now define
[
\alpha=\gcd(M,G),\qquad \beta=\gcd(N,H).
]
Then
[
\boxed{\alpha\beta=K.}
]
For a prime p, write (a=v_p(M),b=v_p(N),c=v_p(G),d=v_p(H)), and (k_p=v_p(K)\ge0). The cross-coprimalities say
[
\min(a,b)=\min(c,d)=\min(c,b)=\min(d,a)=0,
]
while
[
a+b=k_p+[p=11],\qquad c+d=k_p+[p=61].
]
If p is neither 11 nor 61 and (k_p>0), the only possible positive pairings are (a=c=k_p) or (b=d=k_p); hence
[
\min(a,c)+\min(b,d)=k_p.
]
For p=11, the extra unit of valuation is in MN but not GH, so the matched gcd still receives exactly (k_p). For p=61, the extra unit is in GH but not MN, with the same result. If (k_p=0), the matched gcd valuation is zero in each exceptional case as well. Thus
[
v_p(\alpha\beta)=k_p
]
for every p, proving \(\alpha\beta=K\). Also \(\gcd(\alpha,\beta)=1\), since \(\alpha\mid M\), \(\beta\mid N\), and \(\gcd(M,N)=1\).

## 3. Four coefficient placements

Write
[
M=\alpha x,\quad G=\alpha z,\quad
N=\beta y,\quad H=\beta w.
]
Then
[
xy=\frac{MN}{\alpha\beta}=11,\qquad
zw=\frac{GH}{\alpha\beta}=61.
]
All variables are positive integers, so exactly four cases remain:
[
(x,y,z,w)=
(11,1,61,1),\ (11,1,1,61),\
(1,11,61,1),\ (1,11,1,61).
]
Equivalently, x=11 precisely when 11 divides m (and y=11 precisely when 11 divides n); z=61 precisely when 61 divides g (and w=61 precisely when 61 divides h). The four cases are the independent choices of these two placements, not four proven solutions.

The primitive triples become
[
(\alpha z)^2+(\beta y)^2=(\epsilon d_2)^2,
\qquad
(\beta w)^2+(\alpha x)^2=(\epsilon d_1)^2.
]
Subtracting the second squared equation from the first gives:
[
\begin{array}{c|c}
(x,y,z,w)&\epsilon^2(d_2^2-d_1^2)\\ \hline
(11,1,61,1)&3600\alpha^2\\
(11,1,1,61)&-120(\alpha^2+31\beta^2)\\
(1,11,61,1)&120(31\alpha^2+\beta^2)\\
(1,11,1,61)&-3600\beta^2
\end{array}
]
Thus cases 1 and 4 give a further primitive Pythagorean triple:
[
d_1^2+(60\alpha/\epsilon)^2=d_2^2
\]
in case 1, or
[
d_2^2+(60\beta/\epsilon)^2=d_1^2
]
in case 4. Primitivity follows because \(d_1,d_2\) are odd, coprime, and coprime to the even leg (\(v\) has no factors 2 or 3, has no 11, and the factor 5 is removed from (60/\epsilon) when \(\epsilon=5\)). Cases 2 and 3 instead give the two mixed quadratic-form differences displayed in the table.

## 4. Exact 2-adic and exceptional-prime bookkeeping

Let (e=v_2(mn)). Since (11Q=2mn), (v_2(Q)=e+1\ge3), so (e\ge2). The even member of (M,N) is the same side as the even member of (m,n), since d1,d2,x,y are odd. From (v_2(u)=e+2) and (v_2(60)=2),
[
v_2(K)=e.
]
Consequently \(\alpha,\beta\) have opposite parity, and the even one carries exactly (2^e). Do not strengthen this to e≥4; the corrected lower bound is e≥2.

The other retained local allocations enter K as follows:
- For p=3,7,19, the full p-power in Q lies in u, hence in K, and is assigned wholly to α or β according to whether p divides m or n.
- At 11, (v_{11}(K)=v_{11}(Q)); the extra factor 11 in (MN=11K) is precisely x or y.
- At 61, K has valuation k when (61^k\mid u) and valuation 0 when (61^k\mid v); the extra factor 61 in (GH=61K) is precisely z or w. For k=1, keep the separate fact that r,s are both 61-units.
- At 5, \(\epsilon=1\) when the exceptional (5^{q+1}) is in u, giving (v_5(K)=q); \(\epsilon=5\) when it is in v, giving (v_5(K)=0). This is the corrected u/v split; do not assume 5 is always allocated to u.

## 5. Current proof boundary

The four-case decomposition is an exact consequence of the audited normalized identities and cross-coprimalities. It does not yet use the third P-factorization (P=(r-s)(r+s)) sufficiently to exclude any case. The outstanding task is to combine these four coefficient patterns with:
- the exact r,s 61-adic table (k=1 separate from k≥2);
- the Jacobi allocation invariant for p≡3 and p≡1 (mod 4) divisors of P;
- the signed 2-adic matching (with e≥2);
- the exact 5-adic u/v orientation.

Do not promote any of the four cases to a branch closure absent a further proof.


## Supersession note — 2026-12-18

This was the preliminary manager-side four-case reduction using the (v=\epsilon d_1d_2) support normalization and a coarse bound on (D_1,D_2). ChatD's later consolidated proof removes the (epsilon)-normalization entirely and sharpens the argument to the squarefree contradiction (D_1=D_2=1), followed by unequal sums in all four cases. The current proof candidate is recorded in `team/research/BOUNDED_COEFFICIENT_BRANCH_CLOSURE.md`. Keep this file as the earlier derivation and historical audit trail; use the later note for the stronger branch-exclusion proof.
