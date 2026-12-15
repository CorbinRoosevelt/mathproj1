# M-214 — verbatim Magma V2.30-1 run transcript

Date recorded: 2026-12-14 (conversation transcript).

This file preserves the actual outputs pasted by the user after running the
commands shown in chat. They are not fabricated CI output and are not claimed
to be an independent run by the repository maintainer.

## 1. Full Mordell–Weil group

Command:

```magma
Q := Rationals();
E := EllipticCurve([Q | 0, 576, 0, -30625, 0]);
P := E![-175, 4200, 1];
G, mp, rankKnown, groupKnown := MordellWeilGroup(E : Effort := 2);
print "Rank certified:", rankKnown;
print "Full Mordell-Weil group certified:", groupKnown;
print "Generators:", Generators(E);
```

User-pasted output:

```text
Rank certified: true
Full Mordell-Weil group certified: true
Generators: [ (49 : 0 : 1), (0 : 0 : 1), (-175 : 4200 : 1) ]
true true

# 1.5s · Magma V2.30-1 | 0.83s | 85.16MB | seed 1780599541
```

## 2. Canonical height and CPS height bounds

Command:

```magma
Q := Rationals();
E := EllipticCurve([Q | 0, 576, 0, -30625, 0]);
P := E![-175, 4200, 1];
SetSeed(1);
print "Canonical height of P:";
print CanonicalHeight(P);
print "CPS height bounds:";
print CPSHeightBounds(E);
```

User-pasted output:

```text
Canonical height of P:
1.60666561569944050604807572556
CPS height bounds:
-6.88640306691676866640144668220 8.42140102937966757126792074795

# 546ms · Magma V2.30-1 | 0.169s | 32.09MB | seed 1780600077
```

## 3. Unequal-index finite enumeration

The user ran the Magma loop over n,m in {-8,...,8} with |n| != |m|, all four
rational 2-torsion translations on each point, the admissibility condition
X > 2800/9, and x(S) = -175(X+175)/(X-175).

User-pasted output:

```text
Number of matches: 0
Matches: []

# 503ms · Magma V2.30-1 | 0.18s | 32.09MB | seed 1780600105
```

## 4. Equal-index discriminants

The three distinct quadratic polynomials obtained from the four torsion
translations (the first polynomial occurs twice) were checked over Q.

User-pasted output:

```text
Polynomial: x^2 + 30625
Discriminant: -122500
Rational roots: []
Polynomial: 8*x^2 + 1575*x - 245000
Discriminant: 10320625
Rational roots: []
Polynomial: 9*x^2 - 5600*x - 275625
Discriminant: 41282500
Rational roots: []

# 10.8s · Magma V2.30-1 | 0.12s | 32.09MB | seed 2497655735
```

## Evidence interpretation

- The Mordell–Weil rank and full-group flags were reported true.
- The CPS bounds and canonical height agree with the numerical values used.
- The finite unequal-index search returned no matches.
- The equal-index quadratics have no rational roots.

This transcript records a user-executed Magma V2.30-1 run. It should not be
described as an independent maintainer replay. The geometric reduction,
circle-parameter arc, birational substitutions, height inequalities, and
torsion formulas remain mathematical proof obligations in the accompanying
note; Magma output does not replace those derivations.
