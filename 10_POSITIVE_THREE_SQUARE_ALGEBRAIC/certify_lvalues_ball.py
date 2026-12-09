"""Rigorous nonzero L(E,1) enclosures; no GRH or Manin-constant input.

Run with Sage's Python, -B. Uses exact a_n and Arb ball arithmetic.
The conservative tail bound uses |a_n| <= d(n)*sqrt(n) <= 2*n.
With root number +1, modularity gives L(E,1)=2 sum a_n*z^n/n.
This script certifies L nonzero, not the whole fiber theorem on its own.
"""
from sage.all import *
from sage.env import SAGE_VERSION
from pathlib import Path
import argparse, datetime, hashlib, inspect, json, platform, time

parser = argparse.ArgumentParser()
parser.add_argument('--max-conductor', type=int, default=100_000_000_000)
parser.add_argument('--precision', type=int, default=128)
parser.add_argument('--sqrt-multiple', type=int, default=4)
parser.add_argument('--families', default='EUW,UWplus')
parser.add_argument('--output', default='lvalue_rankzero_attempts.jsonl')
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
input_path = root/'agents/baseline_ledger/conditional_rankzero_targets.json'
rows = json.loads(input_path.read_text())['targets']
families = set(args.families.split(','))
rows = sorted([r for r in rows if r['family'] in families and int(r['quotient_curve']['conductor']) <= args.max_conductor], key=lambda r:int(r['quotient_curve']['conductor']))
outpath = root/'audit'/args.output
outpath.parent.mkdir(exist_ok=True)
R = RealBallField(args.precision)
proof.all(True)

def qstr(x):
    return str(QQ(x))

def point(P):
    return [str(x) for x in P]

metadata = {'type':'environment','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'sage':SAGE_VERSION,'python':platform.python_version(),'pari':str(pari.version()),
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'input_sha256':hashlib.sha256(input_path.read_bytes()).hexdigest(),
 'arguments':vars(args),'selected_fibers':[[r['fiber']['m'],r['fiber']['n']] for r in rows],
 'method':'Arb ball partial sum plus unconditional Hasse/Deligne-divisor geometric tail bound',
 'conditional_assumptions':[]}
with outpath.open('w') as out:
    out.write(json.dumps(metadata)+'\n');out.flush()
    print(json.dumps(metadata),flush=True)
    for row in rows:
        begin=time.monotonic()
        m,n=ZZ(row['fiber']['m']),ZZ(row['fiber']['n'])
        U,V,W=m*m-n*n,2*m*n,m*m+n*n
        assert U*U+V*V==W*W
        raw=EllipticCurve(QQ,[0,U*U+W*W,0,U*U*W*W,0])
        assert list(raw.a_invariants())==list(map(ZZ,row['quotient_curve']['raw_ainvs']))
        E=raw.global_minimal_model()
        assert list(E.a_invariants())==list(map(ZZ,row['quotient_curve']['minimal_ainvs']))
        N=E.conductor()
        assert N==ZZ(row['quotient_curve']['conductor'])
        eps=E.root_number()
        assert eps==1
        k=int(args.sqrt_multiple*(N.isqrt()+1))
        an=E.anlist(k)
        coeff_hash=hashlib.sha256(','.join(str(x) for x in an).encode()).hexdigest()
        z=(-2*R.pi()/R(N).sqrt()).exp()
        zn=R(1); total=R(0)
        for j in range(1,k+1):
            zn*=z
            total+=R(an[j])*zn/j
        total*=2
        tail=4*zn*z/(1-z)
        # Exact dyadic outward endpoints. The radius added below exceeds tail.
        partial_lo=total.lower().exact_rational();partial_hi=total.upper().exact_rational()
        tail_hi=tail.upper().exact_rational()
        lower=partial_lo-tail_hi;upper=partial_hi+tail_hi
        tors=raw.torsion_subgroup()
        torspoints=list(tors.points())
        doubles=sorted(set(tuple(point(2*P)) for P in torspoints))
        expected=sorted([tuple(point(raw(0))),tuple(point(raw(0,0)))])
        assert list(tors.invariants())==[2,4]
        assert doubles==expected
        record={'type':'L_nonzero_certificate','fiber':[int(m),int(n)],'family':row['family'],
          'U':str(U),'V':str(V),'W':str(W),'raw_ainvs':list(map(str,raw.a_invariants())),
          'minimal_ainvs':list(map(str,E.a_invariants())),'isomorphism':str(raw.isomorphism_to(E)),
          'conductor':str(N),'root_number':int(eps),'k':k,'precision':args.precision,
          'an_sha256':coeff_hash,'partial_sum_ball':str(total),'tail_bound_ball':str(tail),
          'partial_lower_exact':str(partial_lo),'partial_upper_exact':str(partial_hi),
          'tail_upper_exact':str(tail_hi),'L_lower_exact':str(lower),'L_upper_exact':str(upper),
          'L_display':str(total),'nonzero_certified':bool(lower>0 or upper<0),
          'torsion_invariants':list(map(int,tors.invariants())),
          'torsion_points_raw':[point(P) for P in torspoints],
          'double_torsion_points_raw':doubles,
          'elapsed_seconds':time.monotonic()-begin,
          'fiber_status':'NEEDS_REVIEW','conditional_assumptions':[]}
        out.write(json.dumps(record)+'\n');out.flush()
        print(json.dumps(record),flush=True)
        assert record['nonzero_certified'], 'Increase k/precision; no theorem claim on failure'
