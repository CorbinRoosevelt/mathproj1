"""Root exact adjudication; rank input is the independently replayed Magma descent.

Run with Sage's Python -B. Does not itself run Magma or infer rank from a search.
"""
from sage.all import *
from sage.env import SAGE_VERSION
from pathlib import Path
import hashlib, json, datetime

proof.all(True)
root=Path(__file__).resolve().parents[1]
md=root/'audit/80_33_primary_verbose2_frozen.md'
inp=root/'agents/magma_adversary/replay_input_20260908.m'
out=root/'agents/magma_adversary/replay_output_20260908.txt'
meta=root/'agents/magma_adversary/replay_metadata_20260908.json'
tors=root/'agents/model_paper/positive3_rankzero_80_33_audit.json'
raw=json.loads(meta.read_text()); ts=json.loads(tors.read_text())
assert raw['result']['rank_upper_bound']==0
assert raw['result']['image_dims_phi']==[1,1,1,1,0,0]
assert raw['result']['image_dims_dual']==[5,3,3,3,2,2]
assert raw['grh_global_setting'] is False
code='\n'.join(line.split('//')[0] for line in inp.read_text().splitlines())
assert 'SetClassGroupBounds' not in code
assert 'RESULT rankbound 0' in out.read_text()
assert 'The pairing Theta4 : S4 x S4\' -> Z/2Z has matrix\n[0 0 1]' in md.read_text()
M1=matrix(GF(2),[[0,0,0,0,0],[0,0,1,1,0],[0,1,0,1,0],[0,1,1,0,0],[0,0,0,0,0]])
M4=matrix(GF(2),[[0,0,1]])
assert M1.rank()==2 and M1.left_kernel().dimension()==3
assert M4.left_kernel().dimension()==0 and M4.right_kernel().dimension()==2

m,n=ZZ(80),ZZ(33)
U,V,W=m*m-n*n,2*m*n,m*m+n*n
assert (U,V,W)==(5311,5280,7489) and W*W==U*U+V*V
E=EllipticCurve(QQ,[0,U**4+V**4,0,U**4*V**4,0])
assert list(map(str,E.ainvs()))==raw['curve']['ainvs']==ts['E_Z_ainvs']
# Master tuple square identities; h^2=M, d^2=f1.
R=PolynomialRing(QQ,names=('a','b')); a,b=R.gens()
U1,V1,W1=a*a-b*b,2*a*b,a*a+b*b
t=U*V1/U1
assert (U*W1/U1)**2==t*t+U*U
M=(U*V1)**2+(V*U1)**2
f1=(U*W1)**2+(V*U1)**2
assert M/U1**2==t*t+V*V and f1/U1**2==t*t+W*W
# Necessary cubic map, exact rational-function identities.
T=PolynomialRing(QQ,'t'); t=T.gen(); K=U*U*V*V*W*W; base=U*U*V*V
x=K/t**2+base
assert K**2*(t*t+U*U)*(t*t+V*V)*(t*t+W*W)/t**6 == x*(x+U**4)*(x+V**4)
# Audit all listed torsion points and their orders directly. Upper bound uses
# explicit good-prime point counts, independently of torsion_subgroup().
points=[]
for r in ts['torsion_points']:
    P=E(0) if r['coords']==['O'] else E([QQ(c) for c in r['coords']])
    order=ZZ(r['order'])
    assert order*P==E(0)
    assert all((order//q)*P!=E(0) for q in order.prime_divisors())
    points.append(P)
assert len(set(tuple(P) for P in points))==16
counts=[]; bound=ZZ(0)
for p in prime_range(3,200):
    if E.discriminant()%p==0: continue
    # Brute-force count from y^2=f(x), not a cached elliptic cardinality.
    count=1+sum(1+kronecker(ZZ((j*(j+U**4)*(j+V**4))%p),p) for j in range(p))
    counts.append([int(p),int(count)]); bound=gcd(bound,count)
    if bound==16 and len(counts)>=2: break
assert bound==16
above=[P for P in points if not P.is_zero() and P[0]>base]
assert len(above)==2 and set(P[0] for P in above)=={QQ(4583287289856000)}
t2=K/(above[0][0]-base)
assert t2==n*(m-n)*W==11615439 and t2.valuation(3)==1
files=[md,inp,out,meta,tors,Path(__file__).resolve()]
result={'status':'PASS_UNCONDITIONAL_CLOSURE','fiber':[80,33],
 'conditional_assumptions':[], 'software_sage':SAGE_VERSION,
 'rank_upper_bound':0,'rank_provenance':'Magma V2.29-10 higher 2-power isogeny descent, independent fresh replay',
 'independent_auditors':['magma_adversary','model_paper'],
 'root_checks':{'master_tuple_map':True,'positive_three_square_map':True,
   'pairing_kernel_dimensions':[0,2],'torsion_points_checked':16,
   'good_prime_counts':counts,'torsion_order_upper_bound':int(bound),
   'positive_candidates':2,'candidate_t_squared':str(t2),'odd_3_adic_valuation':1},
 'hashes':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
 'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(root/'audit/root_80_33_adjudication.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
