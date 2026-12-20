# 11/61 rational-field Stoll rank screen

Source: [GitHub Actions run 50579725069](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50579725069), PARI/GP ellrank on the 41 valid rational-field twists built independently for P0 and P1.

Summary: 41 models (19 P0, 22 P1). No model has a certified rank upper bound 0. All but one have exact rank 1–3; the exceptional P0 model has interval 0–2. Since the rational-field étale algebra is split into four Q-components, the total Prym rank bound is four times the corresponding elliptic rank bound. Thus none of these models yields total Prym rank below 4.

| # | Coset | Case | Indices | Gamma | Rank interval |
|---:|:---:|:---:|:---|---:|:---:|
| 0 | P0 | I | `(0, 2, 1, 3, 4)` | 7684 | 1–1 |
| 1 | P1 | I | `(0, 2, 1, 3, 4)` | 1584 | 2–2 |
| 2 | P0 | I | `(0, 2, 1, 4, 3)` | 7684 | 1–1 |
| 3 | P1 | I | `(0, 2, 1, 4, 3)` | 8784 | 2–2 |
| 4 | P1 | I | `(2, 0, 1, 4, 3)` | 14762 | 2–2 |
| 5 | P0 | I | `(0, 3, 1, 2, 4)` | 8784 | 2–2 |
| 6 | P1 | I | `(0, 3, 1, 2, 4)` | 7684 | 1–1 |
| 7 | P0 | I | `(0, 3, 2, 1, 4)` | 14762 | 2–2 |
| 8 | P1 | I | `(0, 3, 2, 1, 4)` | 3842 | 1–1 |
| 9 | P0 | I | `(0, 3, 1, 4, 2)` | 144/11 | 2–2 |
| 10 | P1 | I | `(0, 3, 1, 4, 2)` | 144/11 | 2–2 |
| 11 | P0 | I | `(0, 3, 2, 4, 1)` | 121/30 | 2–2 |
| 12 | P1 | I | `(0, 3, 2, 4, 1)` | 61/60 | 2–2 |
| 13 | P0 | I | `(0, 4, 1, 2, 3)` | 1584 | 2–2 |
| 14 | P1 | I | `(0, 4, 1, 2, 3)` | 7684 | 1–1 |
| 15 | P0 | I | `(0, 4, 1, 3, 2)` | 144/61 | 2–2 |
| 16 | P1 | I | `(0, 4, 1, 3, 2)` | 144/61 | 2–2 |
| 17 | P0 | I | `(0, 4, 3, 1, 2)` | 242/61 | 2–2 |
| 18 | P1 | I | `(0, 4, 3, 1, 2)` | 72/61 | 2–2 |
| 19 | P1 | I | `(4, 0, 1, 3, 2)` | 242/61 | 2–2 |
| 20 | P1 | I | `(4, 0, 3, 1, 2)` | 121/61 | 2–2 |
| 21 | P0 | I | `(0, 4, 3, 2, 1)` | 121/30 | 3–3 |
| 22 | P1 | I | `(0, 4, 3, 2, 1)` | 11/60 | 1–1 |
| 23 | P0 | I | `(1, 3, 4, 2, 0)` | 11/60 | 1–1 |
| 24 | P1 | I | `(1, 3, 4, 2, 0)` | 121/30 | 3–3 |
| 25 | P0 | I | `(1, 4, 2, 3, 0)` | 61/60 | 2–2 |
| 26 | P1 | I | `(1, 4, 2, 3, 0)` | 121/30 | 2–2 |
| 27 | P0 | II | `(2, 0, 1, 3, 4)` | 7684 | 2–2 |
| 28 | P1 | II | `(2, 0, 1, 3, 4)` | 7684 | 2–2 |
| 29 | P0 | II | `(3, 0, 1, 2, 4)` | 144/11 | 1–1 |
| 30 | P1 | II | `(3, 0, 1, 2, 4)` | 144/61 | 1–1 |
| 31 | P0 | II | `(3, 0, 2, 1, 4)` | 121/30 | 3–3 |
| 32 | P1 | II | `(3, 0, 2, 1, 4)` | 121/3660 | 1–1 |
| 33 | P0 | II | `(3, 1, 4, 0, 2)` | 61/60 | 0–2 |
| 34 | P1 | II | `(3, 1, 4, 0, 2)` | 121/30 | 1–1 |
| 35 | P0 | II | `(4, 0, 1, 2, 3)` | 144/61 | 1–1 |
| 36 | P1 | II | `(4, 0, 1, 2, 3)` | 144/11 | 1–1 |
| 37 | P0 | II | `(4, 0, 3, 1, 2)` | 121/30 | 1–1 |
| 38 | P1 | II | `(4, 0, 3, 1, 2)` | 61/60 | 0–2 |
| 39 | P0 | II | `(4, 1, 2, 0, 3)` | 121/3660 | 1–1 |
| 40 | P1 | II | `(4, 1, 2, 0, 3)` | 121/30 | 3–3 |

The two intervals 0–2 are model 33 (P0, case II, indices (3,1,4,0,2)) and model 38 (P1, case II, indices (4,0,3,1,2)). Neither is a certified rank-0 result. This report is a rank screen only; no rational-point exclusion is asserted.
