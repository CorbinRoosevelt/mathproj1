#!/usr/bin/env python3
"""Construct the rational-field Stoll genus-one models for both H0'/H1 cosets.

The legacy exact model generator is under research/scripts/5_13_* but is
explicitly documented there as the 11/61 curve.  Its 22 K=Q models are
reused here.  Unlike its historical single-basepoint choice, this script
tries both P0 and P1 separately, producing the two twists F_{T,xi}.
"""
from contextlib import redirect_stdout
from importlib.util import spec_from_file_location,module_from_spec
from io import StringIO
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"research"/"scripts"/"5_13_stoll_rational_quotients.py"
spec=spec_from_file_location("stoll_rational_quotients_both",SOURCE)
mod=module_from_spec(spec)
with redirect_stdout(StringIO()):
    spec.loader.exec_module(mod)


def build_models():
    PBASES=(("P0",mod.P0),("P1",mod.P1))
    out=[]
    for kind,indices,b,bp in mod.models:
        s1=mod.sqrt_fraction(b)
        s2=mod.sqrt_fraction(bp)
        if s1 is None or s2 is None:
            continue
        for coset,Pbase in PBASES:
            if kind=="I":
                chosen=mod.choose_case1_point(indices,b,bp,Pbase)
                if chosen is None:continue
                P,_,_=chosen
                gamma=mod.gamma_case1(indices,b,bp,P)
                quartic=mod.quartic_case1(indices,b,bp,gamma)
            else:
                chosen=mod.choose_case2_point(indices,b,bp,Pbase)
                if chosen is None:continue
                P,_,_=chosen
                gamma=mod.gamma_case2(indices,b,bp,P)
                quartic=mod.quartic_case2(indices,b,bp,gamma)
            I,J=mod.invariants(quartic)
            j=mod.j_from_IJ(I,J)
            out.append((coset,kind,indices,P,gamma,quartic,I,J,j))
    return out


def main():
    out=build_models()
    counts={c:sum(1 for r in out if r[0]==c) for c in ("P0","P1")}
    print("Both-coset rational-field twists:",len(out),counts)
    for r in out:
        coset,kind,indices,P,gamma,q,I,J,j=r
        print(coset,kind,indices,"P=",P,"gamma=",gamma,"I=",I,"J=",J,"j=",j)
    print("These are genus-one Jacobians for Stoll Step 4; ranks are not yet inferred.")

if __name__=="__main__":
    main()
