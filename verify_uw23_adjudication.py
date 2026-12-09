from sage.all import *
from pathlib import Path
import datetime, hashlib, json
root=Path(__file__).resolve().parents[1]
R=PolynomialRing(QQ,['t','A','B']);t,A,B=R.gens();K=R.fraction_field()
S=t+A+B;T=t*A+t*B+A*B
u2=A*A-t*t;w2=B*B-t*t
x=t*t+T;y=t*A*B-S*T
assert y*y==x*(x+u2)*(x+w2)
slope=K((3*x*x+2*(u2+w2)*x+u2*w2)/(2*y))
xd=slope*slope-(u2+w2)-2*x;yd=-y+slope*(x-xd)
assert xd==t*t and yd==-t*A*B
rp=root/'audit/lvalue_rankzero_all23.jsonl'
ip=root/'agents/lvalue_adversary/independent_replay_all23.json'
rootrows=[r for r in map(json.loads,rp.read_text().splitlines()) if r['type']=='L_nonzero_certificate']
indrows=json.loads(ip.read_text())['records']
ma=json.loads((root/'agents/lvalue_adversary/model_audit.json').read_text())['rows']
assert len(rootrows)==len(indrows)==23
I={tuple(r['fiber']):r for r in indrows};M={tuple(r['fiber']):r for r in ma}
checks=[]
for r in rootrows:
    key=tuple(r['fiber']);s=I[key]
    assert r['raw_ainvs']==s['raw_ainvs'] and r['minimal_ainvs']==s['minimal_ainvs']
    lo,hi,il,iu=map(QQ,[r['L_lower_exact'],r['L_upper_exact'],s['L_lower_exact'],s['L_upper_exact']])
    assert lo>0 and il>0 and max(lo,il)<=min(hi,iu)
    assert QQ(r['partial_lower_exact'])-QQ(r['tail_upper_exact'])==lo
    assert QQ(r['partial_upper_exact'])+QQ(r['tail_upper_exact'])==hi
    assert QQ(s['partial_lower_exact'])-QQ(s['tail_upper_exact'])==il
    assert QQ(s['partial_upper_exact'])+QQ(s['tail_upper_exact'])==iu
    assert ZZ(M[key]['torsion_gcd'])==8
    assert r['double_torsion_points_raw']==[['0','0','1'],['0','1','0']]
    checks.append({'fiber':list(key),'intervals_positive_and_overlap':True,'torsion_reduction_gcd':8,'root_adjudication':'PASS'})
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'symbolic_explicit_half_map':'PASS',
 'root_certificate_sha256':hashlib.sha256(rp.read_bytes()).hexdigest(),
 'independent_certificate_sha256':hashlib.sha256(ip.read_bytes()).hexdigest(),
 'count':23,'checks':checks,'status':'PASS_FOR_UNCONDITIONAL_UPGRADE'}
(root/'audit/root_uw23_adjudication.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
