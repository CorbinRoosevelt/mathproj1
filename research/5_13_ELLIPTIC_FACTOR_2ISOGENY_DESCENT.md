# Exact 2-isogeny descents for the elliptic factors of the 5/13 genus-two quotient

**Date:** 2026-12-17  
**Result:** the two elliptic factors of \(J(C_2)\) have exact ranks \(1\) and \(2\). Consequently
\[
\boxed{\operatorname{rank}J(C_2)(\mathbb Q)=3.}
\]
The rank calculations use explicit 2-isogeny descents and exhaustive finite-modulus obstructions; no computer algebra system is used. The exact standard-library audit is research/scripts/5_13_elliptic_factor_2isogeny_descent.py.

## 1. Descent framework and source

For
\[
E:\ y^2=x^3+ax^2+bx,\qquad T=(0,0),
\]
the 2-isogenous curve is
\[
E':\ y^2=x^3-2ax^2+(a^2-4b)x.
\]
The descent maps \(\alpha:E(\mathbb Q)\to\mathbb Q^\*/\mathbb Q^{\*2}\) and \(\beta:E'(\mathbb Q)\to\mathbb Q^\*/\mathbb Q^{\*2}\) send a nonexceptional point to the squareclass of its x-coordinate, and send \(O\) to 1 and \((0,0)\) to the squareclass of the relevant \(b\)-coefficient. The class \(d\) is represented by the quartic
\[
N^2=dM^4+aM^2e^2+(b/d)e^4,\qquad de\ne0.
\]
The rank formula is
\[
2^r=\frac{|\operatorname{Im}\alpha|\,|\operatorname{Im}\beta|}{4}.
\]

These formulas, the 2-isogeny maps, the restriction to squarefree divisors of \(b\), and the fact that only primes dividing \(2\Delta\) need local testing are given in A. Dujella, “15.5 Rank of elliptic curves,” pp. 507–512, especially equations (15.29)–(15.33):
https://web.math.pmf.unizg.hr/~duje/pdf/section15-5.pdf

Dujella explicitly warns that local solubility of a quartic does not in general imply a rational point. We do not use such an implication: every class that survives our local obstructions is represented by an explicit rational point (or an explicit integer solution of its quartic). Every excluded class fails a necessary congruence at a specified prime power.

The script tests all primitive projective pairs \((M:e)\) modulo \(p^k\): the two charts \(e=1\) and \(M=1\) exhaust them. A quartic with no square value modulo \(p^k\) has no \(\mathbb Q_p\)-point. The square-residue test is exact: for odd \(p\), valuation must be even and the unit a quadratic residue modulo \(p\); for \(p=2\), the usual unit congruence modulo \(8\) (or \(4,2\) at the final low-precision cases) is used.

## 2. The factor \(E_+\) has rank exactly one

Use the minimal integral model
\[
E_+:\ y^2=x^3-288x^2+37636x.
\]
Its 2-isogenous curve is
\[
E_+':\ y^2=x^3+576x^2-67600x.
\]

For \(E_+\), the squarefree divisor candidates for \(d\) are
\[
\{\pm1,\pm2,\pm97,\pm194\},
\]
because \(37636=2^2\cdot97^2\). The following necessary local obstructions leave only \(d=1,194\):
- modulo \(5\), the quartics for \(d=2,97,-2,-97\) have no primitive solution;
- modulo \(2^4=16\), the quartics for \(d=-1,-2,-97,-194\) have no primitive solution.

Both surviving classes are global:
- \(d=1\) is represented by \(O\);
- \(d=194\) is represented by \((M,e,N)=(1,1,10)\), since
  \[
  10^2=194-288+194.
  \]
  The corresponding point is \((x,y)=(194,1940)\in E_+(\mathbb Q)\).

Hence
\[
|\operatorname{Im}\alpha_+|=2.
\]

For \(E_+'\), the squarefree divisor candidates are
\[
\{\pm1,\pm2,\pm5,\pm10,\pm13,\pm26,\pm65,\pm130\}.
\]
The local obstructions are:
- modulo \(16\), eliminate \(d=\pm2,\pm10,\pm26,\pm130\);
- modulo \(256\), eliminate \(d=\pm5,\pm13\).

The remaining four classes \(1,-1,65,-65\) are all global:
- \(1\): \(O\);
- \(-1\): \((0,0)\), since \(b'=-67600\) has squareclass \(-1\);
- \(65\): \((585,18915)\);
- \(-65\): \((-1040/9,100880/27)\).

Therefore
\[
|\operatorname{Im}\beta_+|=4,\qquad
2^{\operatorname{rank}E_+}=\frac{2\cdot4}{4}=2,
\]
so
\[
\boxed{\operatorname{rank}E_+(\mathbb Q)=1.}
\]

The discriminant prime support for both curves in this isogeny pair is \(\{2,5,13,97\}\); all modular obstructions above occur at primes dividing \(2\Delta\).

## 3. The congruent-number factor \(E_{65}\) has rank exactly two

Use
\[
E_{65}:\ y^2=x^3-65^2x=x^3-4225x
\]
and its 2-isogenous curve
\[
E_{65}':\ y^2=x^3+4\cdot65^2x=x^3+16900x.
\]

For \(E_{65}\), the squarefree divisor candidates are
\[
\{\pm1,\pm5,\pm13,\pm65\}.
\]
Modulo \(16\), the quartics for \(d=\pm5,\pm13\) have no primitive solution. The four remaining classes \(1,-1,65,-65\) are represented by \(O\) and the three rational 2-torsion points \((0,0),(65,0),(-65,0)\). Thus
\[
|\operatorname{Im}\alpha_{65}|=4.
\]

For \(E_{65}'\), the prime \(2\) must be included in the squarefree divisor list because \(16900=2^2\cdot5^2\cdot13^2\). The candidates are
\[
\{\pm1,\pm2,\pm5,\pm10,\pm13,\pm26,\pm65,\pm130\}.
\]
Negative \(d\) are impossible over \(\mathbb R\), since both \(dM^4\) and \((16900/d)e^4\) are negative. For positive \(d\):
- \(d=5\) is obstructed modulo \(5^2=25\);
- \(d=13\) is obstructed modulo \(13^2=169\);
- \(d=130\) is obstructed modulo \(25\);
- \(d=2\) is obstructed modulo \(5^3=125\).

The four surviving classes \(1,10,26,65\) are global:
- \(1\): \(O\);
- \(10\): \((M,e,N)=(3,1,50)\), since \(50^2=10\cdot3^4+1690\), giving \((x,y)=(90,1500)\);
- \(26\): \((M,e,N)=(1,1,26)\), since \(26^2=26+650\), giving \((x,y)=(26,676)\);
- \(65\): \((M,e,N)=(1,2,65)\), since \(65^2=65+260\cdot16\), giving \((x,y)=(65/4,4225/8)\).

Thus
\[
|\operatorname{Im}\beta_{65}|=4,\qquad
2^{\operatorname{rank}E_{65}}=\frac{4\cdot4}{4}=4,
\]
and
\[
\boxed{\operatorname{rank}E_{65}(\mathbb Q)=2.}
\]

## 4. Exact rank of the genus-two quotient Jacobian

The second elliptic quotient from the genus-two curve is
\[
E_-:\ y^2=x^3+18720^2x.
\]
Since \(18720=2\cdot9360\), this is the 2-isogenous curve to
\[
y^2=x^3-9360^2x,
\]
which is \(\mathbb Q\)-isomorphic to \(E_{65}\) by the scaling \(x=144X,\ y=1728Y\). Therefore
\[
\operatorname{rank}E_-(\mathbb Q)=2.
\]

The two quotient maps from \(C_2\) give the \((2,2)\)-isogeny
\[
J(C_2)\sim_{\mathbb Q}E_+\times E_-.
\]
Consequently
\[
\boxed{\operatorname{rank}J(C_2)(\mathbb Q)
=\operatorname{rank}E_++\operatorname{rank}E_-=1+2=3.}
\]

This is an exact rank, not just a lower bound. It is larger than the genus \(2\), so ordinary Chabauty on \(C_2\) is unavailable. The interval \(0<\tau<1024\) remains a necessary condition for an original solution; rational points on \(C_2\) still need to be determined and then tested for lifting to \(C_5\) and \(X_9\).

## 5. What this does and does not establish

**Established:** exact 2-isogeny image sets for \(E_+\), \(E_+'\), \(E_{65}\), and \(E_{65}'\); exact ranks \(\operatorname{rank}E_+=1\), \(\operatorname{rank}E_{65}=\operatorname{rank}E_-=2\), and \(\operatorname{rank}J(C_2)=3\). All finite local obstructions and rational representatives are reproducibly checked by the script.

**Not established:** \(C_2(\mathbb Q)\) in \(0<\tau<1024\), the lift to \(C_5\) or \(X_9\), or 5/13 impossibility. A higher-rank method (for example quadratic Chabauty or a carefully certified Mordell–Weil sieve) is now required for the genus-two quotient.
