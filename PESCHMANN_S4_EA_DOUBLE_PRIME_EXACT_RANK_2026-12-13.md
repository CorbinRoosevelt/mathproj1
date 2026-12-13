# Exact Mordell--Weil rank of the remaining elliptic factor

Date: 2026-12-13

## The result

For
\[
E_A'': y^2=x(x-49)(x-529),
\]
the Mordell--Weil rank is exactly
\[
\boxed{\operatorname{rank} E_A''(\mathbb Q)=0.}
\]

This resolves the previously open elliptic factor in the Peschmann genus-five decomposition.

## Minimal model and conductor

Starting with
\[
y^2=x^3-578x^2+25921x,
\]
make the integral change of variables
\[
x=4X+1,\qquad y=8Y+4X.
\]
The resulting model is
\[
E: Y^2+XY=X^3-144X^2+1548X+396,
\]
with PARI/GP coefficient vector
\[
[a_1,a_2,a_3,a_4,a_6]=[1,-144,0,1548,396].
\]
Its invariants are
\[
c_4=256321=13\cdot19717,
\]
\[
c_6=125680031=17^2\cdot431\cdot1009,
\]
\[
\Delta=604708416900
=2^2\cdot3^2\cdot5^2\cdot7^4\cdot23^4.
\]
Since \(c_4\) is coprime to \(\Delta\), this minimal model has multiplicative reduction at every bad prime, and
\[
N=2\cdot3\cdot5\cdot7\cdot23=4830.
\]

## Exact PARI/GP computation

Reproducible source:
- scripts/peschmann_s4_eadoubleprime_pari.gp
- .github/workflows/pari-elliptic-audit.yml

The workflow installed PARI/GP 2.17.3 and executed:
\[
\texttt{E = ellinit([1,-144,0,1548,396]);}
\]
\[
\texttt{ellrank(E)}
\qquad\text{and}\qquad
\texttt{ellrank(E,10).}
\]

Both calls returned exactly:
\[
\boxed{[0,0,2,[]].}
\]
PARI's documented output format is \([r_1,r_2,s,L]\), with
\[
r_1\leq \operatorname{rank}E(\mathbb Q)\leq r_2.
\]
Thus the first two entries give the unconditional rank bounds \(0\leq r\leq0\), proving rank zero. The third entry records the descent's information about the 2-primary Tate--Shafarevich group; it is not an additional Mordell--Weil rank.

The same run returned
\[
\texttt{ellrootno(E)}=+1
\]
and
\[
\texttt{ellanalyticrank(E)}
=[0,\ 4.47776722188234957731289016249555723349\ldots].
\]
The analytic calculation is a consistency check, not the rank proof. The rank proof is the exact 2-descent bound [0,0,2,[]]; it assumes neither BSD nor GRH.

Workflow evidence:
- Run: https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49157175238
- Run ID: 49157175238
- Job ID: 151217319923
- Artifact ID: 16693653308 (pari-elliptic-audit)
- Workflow conclusion: success
- Commit containing the source and workflow: 13e074958671bd60c6dd93835bb3344ec725738a

PARI documentation for ellrank specifies the unconditional lower and upper rank bounds and the auxiliary Sha datum: https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html

## Corrections to the previous investigation

1. The earlier assertion that the global root number of E_A'' was -1 was incorrect. PARI computes +1 on the explicit minimal model.
2. The previous 2-isogeny descent gave an upper bound of 2, but the full 2-descent is sharper and proves rank 0.
3. The finite rational-height searches were never rank evidence; they are now superseded as a method for deciding this factor. Their negative results remain valid only within their explicitly stated finite search boxes.

## Consequence for the genus-five Jacobian

With the other four elliptic factors having ranks 1, 1, 1, 0, the genus-five Jacobian decomposition now gives
\[
\boxed{\operatorname{rank}J(C_{T_4})(\mathbb Q)=3.}
\]
In particular, the rank is strictly less than the genus 5. Classical Chabauty is therefore available in principle for C_T4(Q). This does not itself compute the rational points on the genus-five curve or settle the perfect-cuboid problem; that is the next distinct task.
