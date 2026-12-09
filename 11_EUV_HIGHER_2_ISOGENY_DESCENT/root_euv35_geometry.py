"""Independent primary reviewer EuV35 master-tuple, birational-chart and torsion audit.

Uses exact Sage rationals and brute finite-field counting. The rank input is
deliberately separate. This file never changes the canonical ledger.
"""
from sage.all import *
from sage.env import SAGE_VERSION
from pathlib import Path
import hashlib,json
proof.all(True)
ROOT=Path(__file__).resolve().parents[1]
source=ROOT/'agents/baseline_ledger/conditional_rankzero_targets.json'
rank=ROOT/'audit/root_euv43_primary_rank_audit_v2.json'
rankrows=json.loads(rank.read_text())['rows']
keys={tuple(r['fiber']) for r in rankrows if r['rank_audit']['rank_bound']==0}
assert len(keys)==35
rows=[]
for d in json.loads(source.read_text())['targets']:
    key=(int(d['fiber']['m']),int(d['fiber']['n']))
    if key not in keys: continue
    m,n=map(ZZ,key);U,V,W=m*m-n*n,2*m*n,m*m+n*n
    assert gcd(m,n)==1 and (m-n)%2==1 and m>n>0
    # Original master tuple: M and F are the remaining face/space squares.
    R=PolynomialRing(QQ,names=('a','b'));a,b=R.gens()
    U1,V1,W1=a*a-b*b,2*a*b,a*a+b*b
    M=(U*V1)**2+(V*U1)**2;F=(U*W1)**2+(V*U1)**2
    t=a/b;u=t+1/t
    assert M/(a*b)**2==V*V*u*u+4*(U*U-V*V)
    assert F/(a*b)**2==W*W*u*u-4*V*V
    # If M=h²,F=d², Y=hd/(ab)² lies on the quartic. Since a>b>0,
    # u>2 and Y>0; neither u=0 nor a projective pole can occur.
    A=V*W;B=4*(W*W*(U*U-V*V)-V**4);C=-16*V*V*(U*U-V*V)
    E=EllipticCurve(QQ,[0,B,0,-4*A*A*C,-4*A*A*B*C])
    assert list(map(str,E.ainvs()))==d['quotient_curve']['raw_ainvs']
    assert E.discriminant()!=0 and not C.is_square()
    # Verify the birational identity in the quartic function field.
    P=PolynomialRing(QQ,names=('u','Y'));uu,YY=P.gens()
    mod=P.ideal(YY*YY-(A*A*uu**4+B*uu*uu+C))
    X=YY+A*uu*uu;xx=2*A*X
    assert mod.reduce(4*A*A*(X*X-C)**2-uu*uu*(xx+B)*(xx*xx-4*A*A*C))==0
    mapped=[]; finite=[]
    for u0,Y0 in [(QQ(sign*2),QQ(sg*4*U*U)) for sign in (-1,1) for sg in (-1,1)]+[(QQ(sign*2*V/W),QQ(0)) for sign in (-1,1)]:
        assert Y0*Y0==A*A*u0**4+B*u0*u0+C
        X0=Y0+A*u0*u0;x0=2*A*X0;y0=2*A*(X0*X0-C)/u0
        point=E(x0,y0);assert not point.is_zero() and y0!=0
        assert (x0*x0-4*A*A*C)/(2*A*y0)==u0
        assert 8*point==E(0)
        mapped.append(point);finite.append({'u':str(u0),'Y':str(Y0),'x':str(x0),'y':str(y0)})
    mapped += [E(0),E(-B,0)]
    assert len(set(tuple(Pt) for Pt in mapped))==8
    assert any(4*Pt!=E(0) for Pt in mapped)
    # The prime-to-p torsion injection is combined at distinct good primes.
    # Every chosen p is odd; a power-of-two gcd has no p-primary exception.
    bound=ZZ(0); counts=[]
    for p in prime_range(3,1000):
        if E.discriminant()%p==0:continue
        cp=1+sum(1+kronecker(ZZ((j+B)*(j*j-4*A*A*C)%p),p) for j in range(p))
        counts.append([int(p),int(cp)]);bound=gcd(bound,cp)
        if bound in (8,16) and len(counts)>=3:break
    assert bound in (8,16),(key,bound)
    half_cert=None
    if bound==16:
        # Isogenous curves can force every good reduction order to be
        # divisible by16 even when rational torsion is cyclic8. Exclude an
        # order16 point by exact rational-root testing of the duplication
        # quartic above a known order8 generator. Unique rational 2-torsion
        # rules out a noncyclic enlargement.
        Z=PolynomialRing(QQ,'z');z=Z.gen();f=z**3+B*z*z-4*A*A*C*z-4*A*A*B*C
        roots=f.roots(QQ);assert len(roots)==1 and roots[0][0]==-B
        G=next(Pt for Pt in mapped if 4*Pt!=E(0))
        a2,a4,a6=E.a2(),E.a4(),E.a6()
        numerator=z**4-2*a4*z*z-8*a6*z+a4*a4-4*a2*a6
        dup=numerator-4*G[0]*f
        rational_x=dup.roots(QQ)
        candidates=[]
        for x0,_ in rational_x:
            ys=f(x0)
            if ys.is_square():
                for y0 in set([ys.sqrt(),-ys.sqrt()]):
                    H=E(x0,y0)
                    if 2*H in (G,-G):candidates.append(H)
        assert not candidates,(key,'rational half of order8')
        half_cert={'generator':[str(c) for c in G],
          'duplication_quartic':list(map(str,dup.list())),
          'rational_x_roots':[[str(x),int(mult)] for x,mult in rational_x],
          'rational_halves':0,'unique_rational_order2':str(-B)}
    assert all(QQ(r['u'])<=2 for r in finite)
    # A mapped original point has x>0 and y>0, so cannot equal O or (-B,0).
    # The six remaining points have inverse u<=2, contradicting u>2.
    rows.append({'fiber':list(key),'UVW':list(map(int,(U,V,W))),
      'A':str(A),'B':str(B),'C':str(C),'raw_ainvs':list(map(str,E.ainvs())),
      'master_map_checked':True,'quartic_map_identity_checked':True,
      'explicit_torsion_points':finite+[{'point':'O'},{'x':str(-B),'y':'0'}],
      'reduction_torsion_order_bound':int(bound),'torsion_order_upper_bound':8,
      'halving_obstruction':half_cert,'good_prime_counts':counts,
      'positive_master_parameter_u_gt_2':True,'rank_zero_would_exclude':True})
assert len(rows)==35
out={'status':'PASS_EXACT_GEOMETRY_TORSION_35','rank_claim_in_this_file':False,
     'ledger_changed':False,'sage':SAGE_VERSION,'rows':rows,
     'hashes':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (source,rank,Path(__file__).resolve())}}
(ROOT/'audit/root_euv35_geometry.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS_MASTER_MAP_QUARTIC_IDENTITY_TORSION_AND_LIFT_OBSTRUCTION',len(rows))
print('ALL_GOOD_PRIME_TORSION_BOUNDS',[(r['fiber'],r['good_prime_counts']) for r in rows])
