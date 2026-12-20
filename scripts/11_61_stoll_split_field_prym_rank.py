#!/usr/bin/env python3
"""Optimized Stoll rank screen using quadratic subfields of K=Q(i,sqrt3842).

Eight of the ten valid degree-four twists have Jacobian coefficients in a
quadratic subfield L.  For K=L(sqrt(d)),
rank(E/K)=rank(E/L)+rank(E^(d)/L).
This script computes the two quadratic-field 2-Selmer bounds and sums them.
Only the two twists whose Jacobians require the full quartic field use
bnfellrank directly over K.
"""
from contextlib import redirect_stdout
import argparse
from importlib.util import spec_from_file_location,module_from_spec
from io import StringIO
from pathlib import Path
from fractions import Fraction
import subprocess,shutil
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
HELPER=ROOT/"scripts"/"11_61_stoll_biquadratic_prym_rank.py"
GP_LIBRARY=Path("/tmp/ell.gp")
D1=3842
D2=-1
THETA_POLY="y^4-7682*y^2+3843^2"
MODEL_TIMEOUT=2400


def load_helper():
    spec=spec_from_file_location("stoll_biquadratic_helpers",HELPER)
    mod=module_from_spec(spec)
    with redirect_stdout(StringIO()):
        spec.loader.exec_module(mod)
    return mod


def gp_rational(q):
    q=sp.Rational(q)
    return f"({q.p}/{q.q})"


def gp_polynomial(coeffs):
    return "+".join(f"({gp_rational(c)})*y^{i}" for i,c in enumerate(coeffs) if c!=0) or "0"


def subfield_coefficients(a4,a6):
    """Return (field key, complement d, a4_L, a6_L), or None for full K."""
    a4c0,a4c1,a4c2,a4c3=a4
    a6c0,a6c1,a6c2,a6c3=a6
    if a4c1==a4c3==a6c1==a6c3==0:
        return "i",D1,(a4c0,a4c2),(a6c0,a6c2)
    if a4c2==a4c3==a6c2==a6c3==0:
        return "r",D2,(a4c0,a4c1),(a6c0,a6c1)
    if a4c1==a4c2==a6c1==a6c2==0:
        return "ir",D2,(a4c0,a4c3),(a6c0,a6c3)
    return None


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--model-index",type=int,required=True,
                        help="stable index 0..9 in the audited ten-model table")
    args=parser.parse_args()
    if not GP_LIBRARY.exists():raise RuntimeError("download /tmp/ell.gp first")
    gp=shutil.which("gp")
    if gp is None:raise RuntimeError("PARI/GP is required")
    helper=load_helper()
    source=helper.load_source()
    r=sp.sqrt(D1)
    records=[]
    for kind,indices,A,B,r1,r2 in source.models:
        d1,d2=source.squareclass(r1),source.squareclass(r2)
        if d1==1 or d2==1 or d1==d2:continue
        product_class=source.squareclass(Fraction(d1*d2))
        if product_class==1:continue
        if {d1,d2,product_class}!={D1,D2,-D1}:continue
        for coset,Pbase in (("P0",source.P0),("P1",source.P1)):
            model=helper.build_stoll_curve(source,kind,indices,A,B,r1,r2,Pbase,r)
            if model is None:continue
            P,tP,I,J=model
            a4=helper.field_coefficients(-27*I,r)
            a6=helper.field_coefficients(-27*J,r)
            sf=subfield_coefficients(a4,a6)
            if sf is None:
                a4theta=helper.theta_coefficients(a4)
                a6theta=helper.theta_coefficients(a6)
                records.append((coset,kind,indices,P,"K",None,a4theta,a6theta))
            else:
                key,d,a4L,a6L=sf
                records.append((coset,kind,indices,P,key,d,a4L,a6L))

    counts={k:sum(1 for rec in records if rec[4]==k) for k in ("i","r","ir","K")}
    cosets={c:sum(1 for rec in records if rec[0]==c) for c in ("P0","P1")}
    print("Degree-four twists:",len(records),"by field:",counts,"by coset:",cosets)
    assert cosets=={"P0":4,"P1":6}
    assert counts=={"i":1,"r":5,"ir":2,"K":2}

    if not 0 <= args.model_index < len(records):
        raise ValueError(f"model index must be in 0..{len(records)-1}")
    coset,kind,indices,P,key,d,a4,a6=records[args.model_index]
    field_data={
        "i":("y^2+1",D1),
        "r":("y^2-3842",D2),
        "ir":("y^2+3842",D2),
        "K":(THETA_POLY,None),
    }
    pol,_=field_data[key]
    a4p=gp_polynomial(a4);a6p=gp_polynomial(a6)
    lines=[f'\\r {GP_LIBRARY}',
           "default_ell(); default(parisizemax,2000000000); allocatemem(512000000);",
           f'pol={pol}; bnf=bnfinit(pol); if(!bnfcertify(bnf),error("base field class group uncertified"));',
           f'E=[0,0,0,Mod({a4p},pol),Mod({a6p},pol)];',
           'rank=bnfellrank(bnf,E);',
           f'fac=nffactor(bnf.nf,x^3+Mod({a4p},pol)*x+Mod({a6p},pol));',
           'n2=sum(j=1,matsize(fac)[1],poldegree(fac[j,1])==1);']
    if key=="K":
        lines.append(
            f'if(type(rank)==t_VEC,print("RESULT {args.model_index} {coset} {kind} {indices} P={P} field=K: ",rank,'
            f'" n2=",n2," upper=",rank[2]-if(n2==3,2,if(n2==1,1,0)),'
            f'" method=",if(n2==0,"GRH generic 2-descent","2-torsion descent")),print("MODEL FAILED"));'
        )
    else:
        d2=d*d;d3=d*d*d
        lines += [
            f'Et=[0,0,0,Mod(({gp_rational(d2)})*({a4p}),pol),Mod(({gp_rational(d3)})*({a6p}),pol)];',
            'rankt=bnfellrank(bnf,Et);',
            f'if(type(rank)==t_VEC && type(rankt)==t_VEC,print("RESULT {args.model_index} {coset} {kind} {indices} P={P} field={key}: E=",rank," Etwist=",rankt," n2=",n2,'
            f'" total upper=",rank[2]+rankt[2]-2*if(n2==3,2,if(n2==1,1,0)),'
            f'" method=",if(n2==0,"GRH generic 2-descent","2-torsion descent")),print("MODEL FAILED"));'
        ]
    lines.append("quit")
    print(f"START model {args.model_index}: {coset} {kind} {indices} P={P} field={key}",flush=True)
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
        raise RuntimeError("Selected Stoll twist did not return a rank bound")


if __name__=="__main__":
    main()
