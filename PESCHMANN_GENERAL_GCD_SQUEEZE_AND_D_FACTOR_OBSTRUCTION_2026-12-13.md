# A general gcd-squeeze obstruction for the first 2-isogeny quartics

Date: 2026-12-13

## Factor the quartic before doing descent

For coprime opposite-parity integers (a,b), put
[
d=a^2+b^2,qquad e=a^2-b^2.
]
For a normalized positive Kummer representative (deltamid e_1), where (e_1) is the product of primes (qmid e) with (q\equiv1\pmod4), the covering is
[
N^2=delta U^4-(d^2+e^2)U^2V^2+rac{d^2e^2}{delta}V^4.
]
It factors over (mathbb Q) as
[
N^2=AB,qquad
A=U^2-rac{e^2}{delta}V^2,quad
B=delta U^2-d^2V^2.
	ag{1}
]
Because (deltamid e), both factors are integral for integral (U,V).

Take a primitive pair (gcd(U,V)=1). Then (gcd(A,V)=1), and
[
B-delta A=-(d^2-e^2)V^2=-4a^2b^2V^2.
]
It follows that
[
gcd(A,B)mid4a^2b^2.
	ag{2}
]
Indeed, the gcd divides the right side, and it is coprime to (V) because it divides (A).

If (AB=N^2), the two coprime quotients (A/g,B/g), for (g=gcd(A,B)), must be signed squares with the same sign. Thus (A) and (B) have a common signed squareclass whose squarefree support is contained in the primes dividing (2ab).

This is a useful general replacement for searching for a rational point: any prime at which all those possible common squareclasses become squares, but where (A,B) cannot both be squares, gives a global obstruction.

## Prime-divisor obstruction theorem

Suppose there is a prime (pmid d) such that
[
p\equiv1\pmod8,qquad
left(\frac{q}{p}\right)=1quad	ext{for every odd prime }qmid ab,
qquad
left(\frac{\delta}{p}\right)=-1.
	ag{3}
]
Then the covering (1) has no rational point.

**Proof.** Since (pmid d) and (gcd(d,e)=1), we have (p
mid edelta). By (2), the common signed squareclass of (A,B) is supported on (2ab). Conditions (3), together with (p\equiv1\pmod8), make every such signed squareclass a square modulo (p). Hence a rational point would force both (A) and (B) to be quadratic residues modulo (p), with zero allowed.

But modulo (p),
[
B\equiv\delta U^2,qquad
A\equiv U^2-\frac{e^2}{\delta}V^2.
]
If (U\not\equiv0\pmod p), then (B) is a nonresidue because ((\delta/p)=-1). If (U\equiv0\pmod p), primitivity gives (V\not\equiv0\pmod p), and
[
A\equiv-\frac{e^2}{\delta}V^2
]
is a nonresidue because ((-1/p)=1), (e^2) is a square, and ((\delta/p)=-1). Contradiction. (square)

## The obstructed coverings are nevertheless locally soluble

For the examples below, (delta\equiv1\pmod8), so (V=0,U=1) gives a point over (mathbb Q_2) and over (mathbb R). At each odd prime (qmid ab), the listed data satisfy ((\delta/q)=1), so the same (V=0,U=1) point lifts by Hensel. At odd primes dividing (de), the local analysis in the companion notes shows solubility: if the prime divides (delta), it is (1\bmod4) and the local point is automatic; otherwise local solubility is automatic. At all other primes the quartic has good reduction and the Hasse bound supplies a smooth point.

Thus the examples in the table are everywhere locally soluble but have no rational points.

## Examples found for (1\le a<b\le100)

The scan below considered coprime opposite-parity pairs and normalized (deltamid e_1). The table gives 16 locally soluble coverings for which the prime-divisor obstruction applies. A pair may contribute more than one class.

| ((a,b)) | (delta) | obstructing (pmid d) |
|---|---:|---:|
| (1,38) | 481 | 17 |
| (1,64) | 65 | 17 |
| (1,86) | 145 | 569 |
| (1,86) | 2465 | 569 |
| (2,19) | 17 | 73 |
| (2,43) | 41 | 17 |
| (2,53) | 17 | 97 |
| (2,71) | 73 | 1009 |
| (2,83) | 17 | 113 |
| (8,83) | 65 | 17 |
| (16,67) | 17 | 73 |
| (16,89) | 73 | 17 |
| (32,83) | 17 | 41 |
| (38,89) | 17 | 1873 |
| (47,64) | 17 | 97 |
| (58,97) | 65 | 241 |

For each row, direct factorization confirms (pmid d), (p\equiv1\pmod8), ((\delta/p)=-1), and ((q/p)=1) for every odd (qmid ab); also (delta\equiv1\pmod8) and ((\delta/q)=1) for every odd (qmid ab). The exact criterion (3) and the local checks above therefore apply row by row.

## What this does and does not establish

Each listed (delta) is a nontrivial locally soluble 2-isogeny covering with no rational point. It therefore gives a concrete nontrivial Selmer-to-rational-image obstruction for that elliptic factor. In the ((2,19)) case, combining this with the already completed dual descent determines the factor's rank to be 1.

The table is a finite computational scan, not a theorem that all pairs in the range have been classified, and these factor-level results do not by themselves prove nonexistence of perfect cuboids. The useful new result is the general gcd-squeeze criterion, which can be tested on larger ranges and on further Selmer candidates.


A reproducible SymPy scan for the table is committed at
`scripts/peschmann_gcd_squeeze_scan.py`. Running it over (1\le a<b\le100) returns the 16 rows above.
