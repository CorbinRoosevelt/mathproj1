# Rational polynomial sections on the torsion-T elliptic surface

Date: 2026-12-09

This note records an exact coefficient-ideal calculation. It classifies every section of the bounded integral-polynomial form whose coefficients lie in \(\mathbb Q\). It does **not**, by itself, determine the rank of \(E(\mathbb Q(k))\), because rational points can be non-integral and Galois-invariant combinations of non-rational integral sections must also be considered.

## 1. Model and bounded integral sections

Work on
\[
E_k:\quad W^2=X^3+(4+12k)X^2+(32k^2+96k)X
+16k^2(k^2-8k+36).
\]
The rational elliptic-surface theorem of Butler--Elsenhans (Theorem 1.2, proof in Section 3) uses the fact that the at most 240 sections
\[
X=ak^2+bk+c,\qquad W=dk^3+ek^2+fk+g
\]
with algebraic coefficients generate the full geometric Mordell--Weil group. Their coefficients satisfy the following seven equations, obtained by equating coefficients of \(k^6,\ldots,k^0\):
\[
\begin{aligned}
d^2-a^3&=0,\\
-3a^2b-12a^2+2de&=0,\\
-3a^2c-4a^2-3ab^2-24ab-32a+2df+e^2-16&=0,\\
-6abc-8ab-24ac-96a-b^3-12b^2-32b+2dg+2ef+128&=0,\\
-3ac^2-8ac-3b^2c-4b^2-24bc-96b-32c+2eg+f^2-576&=0,\\
-3bc^2-8bc-12c^2-96c+2fg&=0,\\
-c^3-4c^2+g^2&=0.
\end{aligned}
\]
All calculations below are over exact rational coefficients, with lexicographic Gröbner bases. A reproducible SymPy script is supplied alongside this note.

## 2. Rational solutions with \(a\ne0\)

The lexicographic Gröbner basis contains the polynomial
\[
ad(a-1)^5(a+1)(a^2+4)^5(25a^2-16a+4).
\]
For a rational solution with \(a\ne0\), the first equation gives \(d\ne0\). Hence the displayed product vanishes only if
\[
a\in\{1,-1\}
\]
or \(a\) is a root of one of the two quadratics \(a^2+4\) and \(25a^2-16a+4\). The latter have no rational roots, and \(a=-1\) is impossible because \(d^2=a^3=-1\). Thus \(a=1\), and \(d=\pm1\).

The same Gröbner basis contains
\[
ad(4a+b+4)
(9a^8-24a^7+138a^6-288a^5+717a^4-1152a^3
+3016a^2+800ab+1664a+100b^2+800b+2320).
\]
At \(a=1\), the second factor is \(100(b+8)^2\). Since \(ad\ne0\), this forces \(b=-8\). Substitution into the original equations gives exactly
\[
(c,e,f,g)=(0,-6,8,0)\quad(d=1),
\]
or
\[
(c,e,f,g)=(0,6,-8,0)\quad(d=-1).
\]
These are the two signs of the section
\[
S=(k^2-8k,\;k^3-6k^2+8k).
\]

## 3. Rational solutions with \(a=0\)

If \(a=0\), the first equation forces \(d=0\), and the third forces \(e=\pm4\). The lexicographic Gröbner basis of the specialized ideal contains
\[
(b-4)^3(b+12)^3(b+4)^5(b^2+16)^3(b^2+16b+80)^3.
\]
The two quadratic factors have negative discriminant, so a rational solution must have
\[
b\in\{-4,4,-12\}.
\]
Substitution into the original equations gives exactly the following six points:
\[
\begin{array}{c|c|c|c}
b&c&(e,f,g)&\text{section}\\ \hline
-4&0&(4,-16,0)&R\\
-4&0&(-4,16,0)&-R\\
4&0&(4,32,0)&Q-R\\
4&0&(-4,-32,0)&-Q+R\\
-12&32&(-4,64,-192)&Q\\
-12&32&(4,-64,192)&-Q
\end{array}
\]
where
\[
Q=(32-12k,\,-4(k-12)(k-4)),\qquad
R=(-4k,\,4k(k-4)),\qquad 3R=O.
\]

The section from the \(a=1\) branch is not new:
\[
S=-(Q+R)=-Q+2R.
\]
Consequently, **every \(\mathbb Q\)-coefficient integral section in this bounded family lies in \(\langle Q,R\rangle\)**, and the listed sections show that all the displayed possibilities do occur.

## 4. What this does and does not prove

Butler--Elsenhans prove that the algebraic-coefficient integral sections in this bounded family generate \(E(\overline{\mathbb Q}(k))\). The calculation above classifies only the rational-coefficient members of that finite set. It shows that no second independent generator is itself represented by a rational-coefficient integral section.

It does not yet prove
\[
\operatorname{rank}E(\mathbb Q(k))=1.
\]
A Galois-invariant combination of non-rational integral sections could be a rational point without itself being one of the rational-coefficient integral sections. To determine the arithmetic rank, we still need the Galois action on the geometric Mordell--Weil lattice (equivalently, its fixed subspace after tensoring with \(\mathbb Q\)). The prepared Magma runner in this branch is intended to compute that action. It has not yet been executed.

## 5. Literature

Butler--Elsenhans, *Arithmetic information of rational elliptic surfaces, and Shioda's rank 68 elliptic surface*, Theorem 1.2 and its proof, especially the bounded integral-section generation result and the Galois representation:
https://link.springer.com/article/10.1007/s40993-026-00803-5

The authors' Magma implementation:
https://github.com/BlairButler/Rational-Elliptic-Surface
