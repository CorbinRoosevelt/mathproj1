from sage.all import *
from pathlib import Path
import hashlib,json
P=PolynomialRing(QQ,names=('s','q','A','B'),order='lex');s,q,A,B=P.gens()
K=P.fraction_field();relation=q*q-(s*s-1)*(s*s-B*B/(A*A))
def zero(v):return P(K(v).numerator()).reduce([P(K(relation).numerator())])==0
X=2*A*B*(q+B/A)/(s*s)
Y=s*(X*X-(2*A*B)**2)/(2*B)
assert zero(Y*Y-(X-2*A*B)*(X+2*A*B)*(X-A*A-B*B))
assert zero(2*B*Y/(X*X-(2*A*B)**2)-s)
assert zero(B*(X-2*A*A)*(X-2*B*B)/(A*(X*X-(2*A*B)**2))-q)
# X=+/-2AB would imply q=+/-s^2-B/A, whose quartic substitution is
# s^2*(B/A +/-1)^2=0. Thus a finite nonzero s and A != +/-B
# give nonzero inverse denominator, as required for original positive chart.
assert K(relation.subs(q=s*s-B/A))==s*s*(1-B/A)**2
assert K(relation.subs(q=-s*s-B/A))==s*s*(1+B/A)**2
out={'status':'PASS_EXACT_FORWARD_CPM_MAP_AND_INVERSE',
 'forward_X':'2*A*B*(q+B/A)/s^2','forward_Y':'s*(X^2-(2*A*B)^2)/(2*B)',
 'exception_proof':'At X=2AB the quartic gives s^2*(1-B/A)^2=0; at X=-2AB it gives s^2*(1+B/A)^2=0. A= W, B=U+/-V are nonzero with A^2!=B^2. All constructed nondegenerate s are finite nonzero.',
 'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
outpath=Path(__file__).resolve().parents[1]/'audit/root_cpm_forward_map.json'
outpath.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
