"""primary reviewer exact arithmetic audit of fixed-seed higher-isogeny descent logs.

Sage Python -B; no network and no ledger mutation. Matrix arithmetic checks
do not replace the documented Magma implementation of local pairings.
"""
from sage.all import *
from sage.env import SAGE_VERSION
from pathlib import Path
import argparse, hashlib, json, re, xml.etree.ElementTree as ET

proof.all(True)
ROOT = Path(__file__).resolve().parents[1]
FROZEN = ROOT/'agents/baseline_ledger/conditional_rankzero_targets.json'
assert hashlib.sha256(FROZEN.read_bytes()).hexdigest() == 'dec4bb8c6beae918da2fd167fec988ee7ed6488afa2bfe8bdb46d46b9103d0ed'

def h(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def ints(s):
    # Magma wraps very large integer tokens with a backslash-newline.
    # Join only that explicit continuation before tokenizing integers.
    s=re.sub(r'\\\s*\n\s*','',s)
    return [ZZ(x) for x in re.findall(r'-?\d+', s)]

def transcript(path):
    txt = path.read_text()
    result = re.findall(r'^RESULT rankbound\s+(\d+)\s*$',txt,re.M)
    assert len(result)==1, str(path)
    dimensions=[]
    for label in ('phi','dual'):
        a=re.findall(r'^IMAGE_DIMS_'+label+r'\s+(\[[\s\d,]*\])',txt,re.M)
        assert len(a)==1,(path,label)
        dimensions.append(ints(a[0]))
    assert int(result[0])==dimensions[0][-1]+dimensions[1][-1]-2
    bases={}
    for name,seq in re.findall(r"The vector space (S\d+'?) = [^\n]* has basis\s*\n(\[[^\]]*\])",txt):
        vals=ints(seq)
        assert name not in bases,(path,name)
        bases[name]=vals
    assert 'S1' in bases and "S1'" in bases
    primes=sorted(set(p for a in bases.values() for v in a for p in abs(v).prime_divisors()))
    def vectors(vals):
        return matrix(GF(2),len(vals),len(primes)+1,
          [e for v in vals for e in [int(v<0)]+[int(v.valuation(p)%2) for p in primes]])
    for name,vals in bases.items():
        assert all(v!=0 for v in vals)
        assert vectors(vals).rank()==len(vals),(path,name,'dependent basis')
        stage=int(name[1:].rstrip("'")); suffix="'" if name.endswith("'") else ''
        if stage>1:
            old=bases['S'+str(stage-1)+suffix]
            assert vectors(old+vals).rank()==len(old),(path,name,'not nested')
    records=[]; matrices={}
    for match in re.finditer(r"The pairing (Theta(\d+)('?)?) : [^\n]* has matrix\n",txt):
        label,stage,prime=match.group(1),int(match.group(2)),match.group(3)
        rest=txt[match.end():]
        empty=re.match(r'Matrix with (\d+) rows and (\d+) columns',rest)
        if empty:
            nr,nc=map(int,empty.groups()); M=matrix(GF(2),nr,nc)
        else:
            rs=[]
            for line in rest.splitlines():
                if not re.fullmatch(r'\[[01 ]+\]',line.strip()): break
                rs.append([int(v) for v in line.strip()[1:-1].split()])
            assert rs,(path,label,'missing matrix')
            M=matrix(GF(2),rs)
        suffix="'" if prime else ''
        sn='S'+str(stage)+suffix; nextsn='S'+str(stage+1)+suffix
        other=sn if stage%2 else 'S'+str(stage)+('' if prime else "'")
        assert M.nrows()==len(bases[sn]) and M.ncols()==len(bases[other]),(path,label,'shape')
        assert M.left_kernel().dimension()==len(bases[nextsn]),(path,label,'kernel')
        if stage%2:
            assert M==M.transpose() and all(M[i,i]==0 for i in range(M.nrows()))
        elif prime:
            assert M==matrices['Theta'+str(stage)].transpose()
        matrices[label]=M
        records.append({'pairing':label,'shape':[M.nrows(),M.ncols()],
          'rank':int(M.rank()),'left_kernel_dimension':int(M.left_kernel().dimension()),
          'matrix':[[int(x) for x in row] for row in M.rows()]})
    assert len(records)>=7,(path,'incomplete staged transcript')
    for i,label in enumerate(('',"'")):
        assert dimensions[i]==[len(bases['S'+str(k+1)+label]) for k in range(len(dimensions[i]))],(path,'dimension sequence')
    return {'rank_bound':int(result[0]),'phi_dimensions':list(map(int,dimensions[0])),
      'dual_dimensions':list(map(int,dimensions[1])),'bases':{k:list(map(str,v)) for k,v in bases.items()},
      'pairings':records,'sha256':h(path)}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--family',choices=['EuV','CPM'],required=True)
    ap.add_argument('--lane',required=True); ap.add_argument('--out',required=True)
    args=ap.parse_args(); lane=ROOT/args.lane
    target=json.loads(FROZEN.read_text())['targets']; ans=[]
    for row in target:
        family=row['family']
        if (args.family=='EuV' and family!='EuV') or (args.family=='CPM' and family not in ('Cplus','Cminus')): continue
        m,n=ZZ(row['fiber']['m']),ZZ(row['fiber']['n']); U,V,W=m*m-n*n,2*m*n,m*m+n*n
        stem=f'{family}_{m}_{n}_U{U}_V{V}'; src=lane/(stem+'.m'); log=lane/(stem+'.txt')
        if not src.exists() or not log.exists(): continue
        code='\n'.join(l.split('//')[0] for l in src.read_text().splitlines())
        text=log.read_text(); xp=lane/(stem+'.xml'); mp=lane/(stem+'.json')
        xm=ET.parse(xp).getroot(); metadata=json.loads(mp.read_text())
        xmltext='\n'.join(''.join(el.itertext()) for el in xm.findall('./results/line'))
        assert text.strip()==xmltext.strip(),(stem,'XML/text mismatch')
        assert not xm.findall('.//error') and not xm.findall('.//warning')
        seedmatch=re.findall(r'\bSetSeed\((\d+)\)',code)
        assert len(seedmatch)==1 and int(seedmatch[0])==int(metadata['local_script_seed'])
        assert re.findall(r'^FIXED_LOCAL_SEED\s+(\d+)',text,re.M)==seedmatch
        # Early CPM submissions print the exact short fiber identifier, while
        # independent replays print the full UV stem. Bind the literal in the
        # submitted source as well as its model/UVW and metadata below.
        printed_target=re.findall(r'^TARGET\s+(\S+)',text,re.M)
        source_target=re.findall(r'print\s+"TARGET"\s*,\s*"([^"]+)"\s*;',code)
        assert len(source_target)==1 and printed_target==source_target
        allowed_targets=[stem]
        if family in ('Cplus','Cminus'):allowed_targets.append(f'{family}_{m}_{n}')
        assert source_target[0] in allowed_targets
        uvwmatch=re.findall(r'^UVW\s+([^\n]+)',text,re.M)
        assert len(uvwmatch)==1 and ints(uvwmatch[0])==[U,V,W]
        assert metadata['target']==stem and metadata['http_status']==200
        assert metadata['input_file']==src.name and metadata['raw_output_file']==log.name
        assert metadata['raw_xml_file']==xp.name and metadata.get('error') is None
        assert metadata['software_version']=='Magma V'+xm.findtext('./headers/version')
        assert int(metadata['service_seed'])==int(xm.findtext('./headers/seed'))
        assert float(metadata['total_time_seconds'])==float(xm.findtext('./headers/time'))
        if 'input_sha256' in metadata:assert metadata['input_sha256'].lower()==h(src)
        if 'response_xml_sha256' in metadata:assert metadata['response_xml_sha256'].lower()==h(xp)
        assert not any(word in code for word in ('SetClassGroupBounds','RankBounds','AnalyticRank','LSeries','BadPrimesHypothesis'))
        assert 'MaxSteps:=6' in code.replace(' ','') and 'Cutoff:=0' in code.replace(' ','')
        assert 'ReturnFourCoverings' not in code
        E=EllipticCurve(QQ,[QQ(x) for x in row['quotient_curve']['raw_ainvs']])
        expected_min=EllipticCurve(QQ,[QQ(x) for x in row['quotient_curve']['minimal_ainvs']])
        assert E.is_isomorphic(expected_min)
        assert E.discriminant()!=0 and E.a1()==E.a3()==0
        if family=='EuV':
            twos=[P for P in E.torsion_points() if not P.is_zero() and 2*P==E(0)]
            assert len(twos)==1
            r=twos[0][0]; A=3*r+E.a2(); B=3*r*r+2*E.a2()*r+E.a4()
            assert B.is_square()
            Erun=EllipticCurve(QQ,[0,-2*A,0,A*A-4*B,0])
            phi=E.isogeny(twos[0]); assert phi.degree()==2 and phi.codomain().is_isomorphic(Erun)
            origmatch=re.findall(r'\bE0\s*:=\s*EllipticCurve\((\[[^\]]*\])\)',code)
            assert len(origmatch)==1 and ints(origmatch[0])==list(E.ainvs())
            origT=re.findall(r'\bT0\s*:=\s*E0!\[([^\]]+)\]',code)
            assert len(origT)==1 and E(ints(origT[0]))==twos[0]
            printedorig=re.findall(r'^ORIGINAL_RAW_AINVS\s+(\[[^\]]*\])',text,re.M)
            assert len(printedorig)==1 and ints(printedorig[0])==list(E.ainvs())
            roots=[QQ(0),A-2*B.sqrt(),A+2*B.sqrt()]
            iso={'degree':2,'kernel_point':[str(x) for x in twos[0]],
                 'translated_A':str(A),'translated_B':str(B),'run_ainvs':[str(x) for x in Erun.ainvs()]}
        else:
            R=U+V if family=='Cplus' else U-V; aa=2*W*R; cc=W*W+R*R
            assert E==EllipticCurve(QQ,[0,-cc,0,-aa*aa,aa*aa*cc])
            Erun=E; roots=[aa,-aa,cc]; iso=None
        assert len(set(roots))==3
        assert all(Erun([x,0])!=Erun(0) and 2*Erun([x,0])==Erun(0) for x in roots)
        coeffmatch=re.findall(r'\bE\s*:=\s*EllipticCurve\((\[[^\]]*\])\)',code)
        assert len(coeffmatch)==1
        cs=coeffmatch[0]
        for var in ('a2','a4','a6'):
            if re.search(r'\b'+var+r'\b',cs):
                vv=re.findall(r'\b'+var+r'\s*:=\s*(-?\d+)\s*;',code)
                assert len(vv)==1
                cs=re.sub(r'\b'+var+r'\b',vv[0],cs)
        assert ints(cs)==list(Erun.ainvs()),(stem,'run coefficients')
        tm=re.findall(r'\bT\s*:=\s*E!\[([^\]]+)\]',code)
        assert len(tm)==1
        TP=Erun(ints(tm[0])); assert not TP.is_zero() and 2*TP==Erun(0)
        printedT=re.findall(r'^T\s+\(([^\)]+)\)',text,re.M)
        assert len(printedT)==1 and Erun(ints(printedT[0]))==TP
        printedlabel='ISOGENOUS_AINVS' if family=='EuV' else 'RAW_AINVS'
        printedcoeff=re.findall(r'^'+printedlabel+r'\s+(\[[^\]]*\])',text,re.M)
        assert len(printedcoeff)==1 and ints(printedcoeff[0])==list(Erun.ainvs())
        rr=transcript(log)
        ans.append({'fiber':[int(m),int(n)],'family':family,'raw_ainvs':[str(x) for x in E.ainvs()],
          'model_and_isogeny_check':True,'isogeny':iso,'rank_audit':rr,'input_sha256':h(src),
          'source_input':str(src.relative_to(ROOT)),'source_output':str(log.relative_to(ROOT)),
          'raw_xml_sha256':h(xp),'metadata_sha256':h(mp),'explicit_seed':int(seedmatch[0]),
          'service_seed':int(metadata['service_seed']),'raw_xml_matches_output':True})
        print(stem,'RANK_BOUND',rr['rank_bound'],'PAIRINGS',len(rr['pairings']),flush=True)
    report={'status':'PASS_RANK_CERTIFICATE_ARITHMETIC_ONLY','sage':SAGE_VERSION,
      'ledger_changed':False,'frozen_ledger_sha256':h(FROZEN),'script_sha256':h(Path(__file__)),
      'rank_provenance':'Documented Magma higher isogeny descent implementation; matrix/nesting/model audit by primary reviewer',
      'count':len(ans),'rows':ans}
    (ROOT/args.out).write_text(json.dumps(report,indent=2)+'\n')
    print('ALL_PASS',len(ans),flush=True)

if __name__=='__main__': main()
