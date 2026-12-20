#!/usr/bin/env python3
"""Construct the rational-field Stoll genus-one models for both H0'/H1 cosets.

The legacy exact model generator is under research/scripts/5_13_* but is
explicitly documented there as the 11/61 curve.  Its K=Q model subset is
reused here. Unlike its historical single-basepoint choice, this script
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
    for kind,indices,A,B,r1,r2 in mod.models:
        s1=mod.sqrt_fraction(r1)
        s2=mod.sqrt_fraction(r2)
        if s1 is None or s2 is None:
            continue
        i,j,k,l,m=indices
        for coset,Pbase in PBASES:
            if kind=="I":
                P=mod.choose_case1_point(indices,A,B,Pbase)
                if P is None:continue
                X,Z,Y=mod.parameterized_conic(A,B,P[l],P[j],P[m])
                gamma=mod.gamma_case1(indices,r1,r2,P)
                L1=mod.psub(Y,mod.pscale(s1,X))
                L2=mod.psub(Y,mod.pscale(s2,Z))
            else:
                P=mod.choose_case2_point(indices,A,B,Pbase)
                if P is None:continue
                X,Z,Y=mod.parameterized_conic(A,B,P[i],P[m],P[l])
                gamma=mod.gamma_case2(indices,r1,r2,P)
                L1=mod.psub(Y,mod.pscale(s1,Z))
                L2=mod.psub(Y,mod.pscale(s2,Z))
            assert gamma!=0
            quartic_low=mod.pscale(1/gamma,mod.pmul(L1,L2))
            quartic_low += [mod.F(0)]*(5-len(quartic_low))
            quartic_high=list(reversed(quartic_low))
            I,J=mod.quartic_invariants(quartic_high)
            jinv=mod.j_invariant(I,J)
            out.append((coset,kind,indices,P,gamma,quartic_high,I,J,jinv))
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
