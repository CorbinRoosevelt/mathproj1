# 11/61 degree-four Stoll model chart and T-class table

The degree-four field is (K=\mathbb Q(i,\sqrt{3842})). The 8 underlying models give 10 valid coset twists because two models admit both P0 and P1. T-class IDs are the exact F2 quotient labels from research/scripts/5_13_stoll_prym_class_enumeration.py, computed as the reduction of the relevant edge-pair class.

| Coset | Case | Indices (i,j,k,l,m) | T-class ID | Coefficient field of E | Complement d for K/L |
|:---:|:---:|:---|---:|:---|---:|
| P1 | I | `(2,0,3,1,4)` | 34 | Q(i) | 3842 |
| P1 | I | `(2,0,3,4,1)` | 166 | Q(√−3842) | −1 |
| P1 | I | `(2,0,4,3,1)` | 166 | Q(√3842) | −1 |
| P1 | I | `(4,0,2,1,3)` | 23 | Q(√3842) | −1 |
| P0 | I | `(2,1,3,4,0)` | 180 | Q(√3842) | −1 |
| P0 | I | `(2,1,4,3,0)` | 180 | Q(√−3842) | −1 |
| P0 | II | `(0,2,4,1,3)` | 5 | K full | — |
| P1 | II | `(0,2,4,1,3)` | 5 | Q(√3842) | −1 |
| P0 | II | `(1,2,3,0,4)` | 48 | Q(√3842) | −1 |
| P1 | II | `(1,2,3,0,4)` | 48 | K full | — |

For the eight models whose coefficients lie in a quadratic subfield (L), compute
[
\operatorname{rank} E(K)=\operatorname{rank} E(L)+\operatorname{rank} E^{(d)}(L).
]
The complement is (d=3842) for (L=\mathbb Q(i)), and (d=-1) for (L=\mathbb Q(\sqrt{3842})) or (\mathbb Q(\sqrt{-3842})). The two full-K models require direct quartic-field descent.

The T-class IDs identify which cases share the same Stoll class: P1 case-I class166 has two representations; P0 case-I class180 has two; case-II classes5 and48 each have a P0 and P1 twist. Rank computations are still pending; this table is a model/field classification, not a rank result.
