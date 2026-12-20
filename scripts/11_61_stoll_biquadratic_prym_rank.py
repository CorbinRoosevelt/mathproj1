#!/usr/bin/env python3
"""Stoll Step 4 rank screen for the degree-four Prym fields.

This targets only the two twists whose Jacobians genuinely require the full
quartic field K=Q(i,sqrt(3842)). The eight twists descending to quadratic
subfields are handled by scripts/11_61_stoll_quadratic_only_prym_rank.py.
For each full-K model we construct F_{T,xi} by Stoll's conic parameterization,
compute its Jacobian over K, and ask Denis Simon's PARI/GP bnfellrank 2-descent
for a rank lower bound and 2-Selmer upper bound.

The script reports the upper bound rank(E/K) = dim Sel_2(E/K)-dim E[2](K).
A bound <=3 is the necessary rank condition for elliptic Chabauty on the
degree-four field.  This is only Step 4a; Step 4b still needs a finite-index
Mordell-Weil subgroup and an EC-Chabauty computation.
"""
from contextlib import redirect_stdout
from importlib.util import spec_from_file_location,module_from_spec
from io import StringIO
from pathlib import Path
from fractions import Fraction
import argparse
import subprocess,shutil
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"research"/"scripts"/"5_13_stoll_rational_quotients.py"
GP_LIBRARY=Path("/tmp/ell.gp")
D1=3842
D2=-1
THETA_POLY="y^4-7682*y^2+3843^2"
MODEL_TIMEOUT=2400


def load_source():
    spec=spec_from_file_location("stoll_rational_models",SOURCE)
    mod=module_from_spec(spec)
    with redirect_stdout(StringIO()):
        spec.loader.exec_module(mod)
    return mod


def rational(q):
    q=sp.Rational(q)
    return f"({q.p}/{q.q})"


def field_coefficients(expr,r):
    """Return c0,c1,c2,c3 for c0+c1*r+c2*i+c3*i*r."""
    poly=sp.Poly(sp.expand(sp.radsimp(expr)),r,extension=sp.I)
    assert poly.degree()<=1,poly
    a0=sp.expand(poly.coeff_monomial(1))
    a1=sp.expand(poly.coeff_monomial(r))
    c0=sp.Rational(sp.re(a0));c2=sp.Rational(sp.im(a0))
    c1=sp.Rational(sp.re(a1));c3=sp.Rational(sp.im(a1))
    assert sp.simplify(expr-(c0+c1*r+c2*sp.I+c3*sp.I*r))==0
    return c0,c1,c2,c3


def theta_coefficients(c):
    c0,c1,c2,c3=c
    out=(
        sp.simplify(c0-sp.Rational(3841,2)*c3),
        sp.simplify((11525*c1-3839*c2)/7686),
        sp.simplify(c3/2),
        sp.simplify((c2-c1)/7686),
    )
    r=sp.sqrt(D1);theta=r+sp.I
    original=c0+c1*r+c2*sp.I+c3*sp.I*r
    reconstructed=out[0]+out[1]*theta+out[2]*theta**2+out[3]*theta**3
    assert sp.simplify(original-reconstructed)==0
    return out


def gp_polynomial(coeffs):
    return "+".join(f"({rational(c)})*y^{i}" for i,c in enumerate(coeffs) if c!=0) or "0"


def square_root_in_K(mod,q,r):
    d=mod.squareclass(q)
    scale=mod.sqrt_fraction(Fraction(q)/Fraction(d))
    if scale is None:raise ValueError((q,d))
    if d==1:return sp.Rational(scale.numerator,scale.denominator)
    if d==D1:return sp.Rational(scale.numerator,scale.denominator)*r
    if d==D2:return sp.Rational(scale.numerator,scale.denominator)*sp.I
    if d==-D1:return sp.Rational(scale.numerator,scale.denominator)*sp.I*r
    raise ValueError(("unexpected squareclass",q,d))


def poly_expr(coeffs,t):
    return sp.expand(sum(sp.Rational(c.numerator,c.denominator)*t**i
                         for i,c in enumerate(coeffs)))


def build_stoll_curve(mod,kind,indices,A,B,r1,r2,Pbase,r):
    P=(mod.choose_case1_point(indices,A,B,Pbase) if kind=="I"
       else mod.choose_case2_point(indices,A,B,Pbase))
    if P is None:return None
    i,j,k,l,m=indices
    s1=square_root_in_K(mod,r1,r)
    s2=square_root_in_K(mod,r2,r)
    t=sp.symbols("t")
    if kind=="I":
        X,Z,Y=mod.parameterized_conic(A,B,P[l],P[j],P[m])
        gamma=(sp.Rational(P[m].numerator,P[m].denominator)
               -s1*sp.Rational(P[l].numerator,P[l].denominator))*(
               sp.Rational(P[m].numerator,P[m].denominator)
               -s2*sp.Rational(P[j].numerator,P[j].denominator))
        Xp,Zp,Yp=poly_expr(X,t),poly_expr(Z,t),poly_expr(Y,t)
        quartic=sp.expand((Yp-s1*Xp)*(Yp-s2*Zp)/gamma)
    else:
        X,Z,Y=mod.parameterized_conic(A,B,P[i],P[m],P[l])
        gamma=(sp.Rational(P[l].numerator,P[l].denominator)
               -s1*sp.Rational(P[m].numerator,P[m].denominator))*(
               sp.Rational(P[l].numerator,P[l].denominator)
               -s2*sp.Rational(P[m].numerator,P[m].denominator))
        Xp,Zp,Yp=poly_expr(X,t),poly_expr(Z,t),poly_expr(Y,t)
        quartic=sp.expand((Yp-s1*Zp)*(Yp-s2*Zp)/gamma)
    q=sp.Poly(quartic,t)
    coeff=q.all_coeffs()
    coeff=[sp.Rational(0)]*(5-len(coeff))+coeff
    I=sp.factor(12*coeff[0]*coeff[4]-3*coeff[1]*coeff[3]+coeff[2]**2)
    J=sp.factor(72*coeff[0]*coeff[2]*coeff[4]+9*coeff[1]*coeff[2]*coeff[3]
                -27*coeff[0]*coeff[3]**2-27*coeff[1]**2*coeff[4]-2*coeff[2]**3)
    return P,sp.Integer(0),I,J

def descends_to_quadratic(a4,a6):
    for i,j in ((1,3),(2,3),(1,2)):
        if a4[i]==a4[j]==a6[i]==a6[j]==0:
            return True
    return False


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--model-index",type=int,required=True,
                        help="stable index 0 or 1 in the audited full-K model table")
    args=parser.parse_args()
    if not GP_LIBRARY.exists():raise RuntimeError("download /tmp/ell.gp first")
    gp=shutil.which("gp")
    if gp is None:raise RuntimeError("PARI/GP is required")
    mod=load_source()
    r=sp.sqrt(D1)
    records=[]
    for kind,indices,A,B,r1,r2 in mod.models:
        d1,d2=mod.squareclass(r1),mod.squareclass(r2)
        if d1==1 or d2==1 or d1==d2:continue
        product_class=mod.squareclass(Fraction(d1*d2))
        if product_class==1:continue
        if {d1,d2,product_class}!={D1,D2,-D1}:
            raise ValueError(("unexpected quartic field",indices,d1,d2,product_class))
        for coset,Pbase in (("P0",mod.P0),("P1",mod.P1)):
            model=build_stoll_curve(mod,kind,indices,A,B,r1,r2,Pbase,r)
            if model is None:continue
            P,tP,I,J=model
            a4=field_coefficients(-27*I,r)
            a6=field_coefficients(-27*J,r)
            if descends_to_quadratic(a4,a6):
                continue
            a4theta=theta_coefficients(a4)
            a6theta=theta_coefficients(a6)
            records.append((coset,kind,indices,P,tP,I,J,a4theta,a6theta))

    counts={c:sum(1 for rec in records if rec[0]==c) for c in ("P0","P1")}
    print("Degree-four K=Q(i,sqrt(3842)) models:",len(records),counts,flush=True)
    assert counts=={"P0":1,"P1":1}
    if not 0 <= args.model_index < len(records):
        raise ValueError(f"model index must be in 0..{len(records)-1}")
    coset,kind,indices,P,tP,I,J,a4,a6=records[args.model_index]
    a4p=gp_polynomial(a4)
    a6p=gp_polynomial(a6)
    lines=[f'\\r {GP_LIBRARY}',
           "default_ell(); default(parisizemax,2000000000); allocatemem(512000000);",
           f'pol={THETA_POLY}; bnf=bnfinit(pol); if(!bnfcertify(bnf),error("base field class group uncertified"));',
           f'E=[0,0,0,Mod({a4p},pol),Mod({a6p},pol)];',
           'rank=bnfellrank(bnf,E);',
           f'fac=nffactor(bnf.nf,x^3+Mod({a4p},pol)*x+Mod({a6p},pol));',
           'n2=sum(j=1,matsize(fac)[1],poldegree(fac[j,1])==1);',
           f'if(type(rank)==t_VEC,print("RESULT {args.model_index} {coset} {kind} {indices} P={P}: ",rank," linear 2-torsion roots=",n2," rank upper=",rank[2]-if(n2==3,2,if(n2==1,1,0))," method=",if(n2==0,"GRH generic 2-descent","2-torsion descent")),print("MODEL FAILED"));',
           "quit"]
    print(f"START full-K model {args.model_index}: {coset} {kind} {indices} P={P}",flush=True)
    try:
        run=subprocess.run([gp,"-q","-s","512000000"],input="\\n".join(lines)+"\\n",
                           text=True,capture_output=True,timeout=MODEL_TIMEOUT,check=True)
    except subprocess.TimeoutExpired as exc:
        print(f"TIMEOUT model {args.model_index} after {MODEL_TIMEOUT}s; no rank bound",flush=True)
        if exc.stdout:
            print("partial GP stdout:",exc.stdout,flush=True)
        if exc.stderr:
            print("partial GP stderr:",exc.stderr,flush=True)
        raise
    print(run.stdout,flush=True)
    if run.stderr.strip():
        print("PARI stderr:",run.stderr.strip(),flush=True)
        raise RuntimeError("PARI reported errors; no rank bound is certified")
    if "MODEL FAILED" in run.stdout or f"RESULT {args.model_index} " not in run.stdout:
        raise RuntimeError("Selected full-K Stoll twist did not return a rank bound")


if __name__=="__main__":
    main()
