#!/usr/bin/env python3
from pathlib import Path
import json, csv, hashlib, sys, ast, argparse, subprocess
ROOT=Path(__file__).resolve().parent

# Resolve storage aliases before invoking unchanged logical proof checks.
if (ROOT / 'ALIASES.json').is_file():
    import tempfile, os
    sys.dont_write_bytecode = True
    from replay import verify_storage, expand_package
    physical_manifest = verify_storage()
    with tempfile.TemporaryDirectory(prefix='pc968_') as scratch:
        expanded_root = Path(scratch) / '968_fiber_package'
        expand_package(expanded_root, physical_manifest)
        result = subprocess.run([sys.executable, '-B', str(expanded_root / 'verify_package.py')] + sys.argv[1:],
                                cwd=expanded_root,
                                env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1', PYTHONIOENCODING='utf-8'))
    raise SystemExit(result.returncode)
parser=argparse.ArgumentParser(description='Check package integrity and proof bindings; optionally replay the packaged legacy certificates under Sage Python.')
parser.add_argument('--certificates',action='store_true')
args=parser.parse_args()
EXPECTED={"01_CORE_585_CONCORDANT_CPM":585,"02_QI_TRACE_RANK_ZERO":96,"03_CONCORDANT_ONO_RANK_ZERO":93,"04_CPM_EXACT_RANK_ZERO":34,"05_NEGATIVE_BRANCH_GENUS2":12,"06_BIELLIPTIC_QUADRATIC_CHABAUTY":15,"07_EUV_EXACT_RANK_ZERO":1,"08_GAUSSIAN_MORDELL_WEIL_CRT":12,"09_CORRELATED_PADIC_HEIGHT_KUMMER_VARIANTS":44,"10_POSITIVE_THREE_SQUARE_ALGEBRAIC":2,"11_EUV_HIGHER_2_ISOGENY_DESCENT":35,"12_EUW_CENTRAL_LVALUE_RANK_ZERO":23,"13_CPM_HIGHER_DESCENT_CM":6,"14_RANK_ONE_HEIGHT_KUMMER":8,"15_TWO_PRIMARY_2ADIC_71_64":1,"16_ALGEBRAIC_8_DESCENT_89_40":1}
NAMES={
"01_CORE_585_CONCORDANT_CPM":"585 core: whole-fiber concordant forms plus C± identity cross-covers",
"02_QI_TRACE_RANK_ZERO":"Q(i)-trace rank-zero argument",
"03_CONCORDANT_ONO_RANK_ZERO":"Exact concordant / Ono-type rank-zero argument",
"04_CPM_EXACT_RANK_ZERO":"C± exact rank-zero argument",
"05_NEGATIVE_BRANCH_GENUS2":"Negative-branch genus-two companion argument",
"06_BIELLIPTIC_QUADRATIC_CHABAUTY":"Bielliptic quadratic-Chabauty / Mordell-Weil sieve argument",
"07_EUV_EXACT_RANK_ZERO":"EuV exact rank-zero argument",
"08_GAUSSIAN_MORDELL_WEIL_CRT":"Isogeny-aware Gaussian Mordell-Weil and exact CRT argument",
"09_CORRELATED_PADIC_HEIGHT_KUMMER_VARIANTS":"Correlated p-adic height/Kummer variants for the former open fibers",
"10_POSITIVE_THREE_SQUARE_ALGEBRAIC":"Positive-three-square algebraic rank-zero target",
"11_EUV_HIGHER_2_ISOGENY_DESCENT":"EuV higher 2-isogeny descent",
"12_EUW_CENTRAL_LVALUE_RANK_ZERO":"EUW rigorous central L-value enclosure and rank-zero theorem",
"13_CPM_HIGHER_DESCENT_CM":"C± higher descent plus full-five / CM infinity bridge",
"14_RANK_ONE_HEIGHT_KUMMER":"Rank-one height/Kummer sieve",
"15_TWO_PRIMARY_2ADIC_71_64":"Exact 2-primary projection at 2 for (71,64)",
"16_ALGEBRAIC_8_DESCENT_89_40":"Full algebraic 8-descent for (89,40)"}
FORMER46={(28,27),(40,1),(43,8),(43,42),(48,25),(48,29),(49,48),(53,30),(61,14),(62,61),(63,22),(64,7),(64,39),(65,12),(65,34),(67,12),(67,20),(67,66),(70,19),(72,37),(73,14),(76,29),(79,12),(79,58),(80,33),(81,10),(83,36),(83,54),(83,58),(83,70),(84,47),(85,66),(86,19),(87,28),(88,43),(91,72),(92,21),(92,47),(94,93),(95,12),(95,72),(96,89),(97,20),(97,24),(97,68),(98,81)}
HEIGHT8={(38,29),(41,18),(64,49),(64,55),(73,64),(74,3),(92,13),(100,59)}
CPM6={(57,56),(42,41),(73,24),(88,83),(73,50),(97,66)}

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def fail(msg): print('FAIL',msg); raise SystemExit(1)

manifest=json.loads((ROOT/'MANIFEST_SHA256.json').read_text())
actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p!=ROOT/'MANIFEST_SHA256.json'}
if actual!=set(manifest): fail('manifest file coverage')
for rel,h in manifest.items():
 if Path(rel).is_absolute() or '..' in Path(rel).parts or ':' in rel or '\\' in rel: fail('unsafe manifest path '+rel)
 p=ROOT/rel
 if not p.is_file(): fail('missing '+rel)
 if sha(p)!=h: fail('hash '+rel)
print('PASS manifest',len(manifest))

rows=json.loads((ROOT/'FIBER_METHOD_INDEX.json').read_text())
if len(rows)!=968: fail('fiber count')
keys=[(int(r['m']),int(r['n'])) for r in rows]
if len(set(keys))!=968: fail('duplicate fibers')
if any(r['status']!='CLOSED_UNCONDITIONAL' for r in rows): fail('non-unconditional status')
counts={}
for r in rows: counts[r['method_id']]=counts.get(r['method_id'],0)+1
if counts!=EXPECTED: fail('method counts '+repr(counts))
for mid,cnt in EXPECTED.items():
 p=ROOT/mid/'fibers.csv'; rr=list(csv.DictReader(p.open()))
 if len(rr)!=cnt: fail(mid+' fibers.csv count')
 local={(int(x['m']),int(x['n'])) for x in rr}; globalset={(int(x['m']),int(x['n'])) for x in rows if x['method_id']==mid}
 if local!=globalset: fail(mid+' fiber mismatch')
 obj=json.loads((ROOT/mid/'METHOD.json').read_text())
 if obj['paper_method_name']!=NAMES[mid]: fail(mid+' paper method name mismatch')
print('PASS exact 968-fiber method partition and paper method names')

# Paper accounting blocks.
if sum(EXPECTED[x] for x in list(EXPECTED)[:8])!=848: fail('paper first-848 count')
former={(int(r['m']),int(r['n'])) for r in rows if r['method_id'] in {'09_CORRELATED_PADIC_HEIGHT_KUMMER_VARIANTS','10_POSITIVE_THREE_SQUARE_ALGEBRAIC'}}
if former!=FORMER46: fail('paper former-46 pair set mismatch')
if {(int(r['m']),int(r['n'])) for r in rows if r['method_id']=='14_RANK_ONE_HEIGHT_KUMMER'}!=HEIGHT8: fail('paper height-8 set mismatch')
if {(int(r['m']),int(r['n'])) for r in rows if r['method_id']=='13_CPM_HIGHER_DESCENT_CM'}!=CPM6: fail('paper CPM6 set mismatch')
if sum(EXPECTED[x] for x in ['11_EUV_HIGHER_2_ISOGENY_DESCENT','12_EUW_CENTRAL_LVALUE_RANK_ZERO','13_CPM_HIGHER_DESCENT_CM','14_RANK_ONE_HEIGHT_KUMMER','15_TWO_PRIMARY_2ADIC_71_64','16_ALGEBRAIC_8_DESCENT_89_40'])!=74: fail('paper final-74 count')
print('PASS paper accounting: 848 + 46 + 74 = 968')

paper=ROOT/'proofs'/'PROOF_UNIFORM_HEIGHT_UPGRADES.md'
if not paper.is_file(): fail('paper-cited all-order proof missing')
print('PASS paper-cited proof path')

arts=json.loads((ROOT/'SOURCE_ARTIFACT_MAP.json').read_text()); seen=set()
for r in arts:
 rel=r['path']; p=ROOT/rel
 if rel in seen: fail('duplicate artifact index '+rel)
 seen.add(rel)
 if not p.is_file(): fail('missing artifact '+rel)
 if sha(p)!=r['sha256']: fail('artifact hash '+rel)
 if p.stat().st_size!=r['bytes']: fail('artifact size '+rel)
print('PASS artifact map',len(arts))
for mid in ['00_COMMON']+list(EXPECTED):
 local=json.loads((ROOT/mid/'ARTIFACT_INDEX.json').read_text())
 if local!=[r for r in arts if r['method']==mid]: fail('method artifact index '+mid)
print('PASS artifact sizes and method-local artifact indexes')

# Check the embedded atomic/joint bindings that an outer hash inventory cannot
# validate. Mathematical assertions remain in the original Sage checkers.
B=ROOT/'06_BIELLIPTIC_QUADRATIC_CHABAUTY'/'artifacts'/'baseline_922_six'
A=B/'agent_computational_attack'
routes=[
 (B/'atomic_99_28_Q_compact10.json',B/'joint_99_28_Q/joint_mw_states_v10_1.json',B/'qc_99_28_Q'),
 (B/'atomic_93_44_P_compact10.json',B/'joint_93_44_P/joint_mw_states_v10_1.json',B/'qc_93_44_P'),
 (A/'replay_93_44_P/atomic_P.json',A/'replay_93_44_P/joint/joint_mw_states_v10_1.json',A/'replay_93_44_P/qc'),
 (A/'atomic_87_40_B_compact10.json',A/'joint_87_40_B/joint_mw_states_v10_1.json',A/'qc_87_40_B'),
 (A/'replay_87_40_B/atomic_B.json',A/'replay_87_40_B/joint/joint_mw_states_v10_1.json',A/'replay_87_40_B/qc'),
 (A/'atomic_88_73_P_compact10.json',A/'joint_88_73_P/joint_mw_states_v10_1.json',A/'qc_88_73_P'),
 (A/'atomic_88_73_Q_compact10.json',A/'joint_88_73_Q/joint_mw_states_v10_1.json',A/'qc_88_73_Q'),
 (A/'replay_88_73_P/atomic_P.json',A/'replay_88_73_P/joint/joint_mw_states_v10_1.json',A/'replay_88_73_P/qc'),
]
bindings=0
for atom,joint,qc in routes:
 ah,jh=sha(atom),sha(joint);j=json.loads(joint.read_text())
 if j['seed']['sha256']!=ah:fail('joint atomic provenance '+str(joint.relative_to(ROOT)))
 found=0
 for cp in qc.rglob('*.json'):
  c=json.loads(cp.read_text())
  if isinstance(c,dict) and 'atomic_sha256' in c and 'joint_sha256' in c:
   if (c['atomic_sha256'],c['joint_sha256'])!=(ah,jh):fail('QC atomic/joint provenance '+str(cp.relative_to(ROOT)))
   found+=1
 if not found:fail('no bound QC certificates '+str(qc.relative_to(ROOT)))
 bindings+=found
print('PASS embedded atomic/joint provenance',bindings)
for p in ROOT.rglob('*'):
 if p.is_file() and p.suffix in ('.py','.sage') and (b're.'+b'furevieweratch') in p.read_bytes():fail('corrupted regular-expression function '+str(p.relative_to(ROOT)))
subprocess.run([sys.executable,'-B',str(ROOT/'replay.py'),'--check-only'],check=True)

# Repaired replay plumbing.
helper=ROOT/'00_COMMON'/'artifacts'/'baseline_842'/'890'/'scan_remaining184_six_curves.py'
if not helper.is_file() or sha(helper)!='7a11601233ed5c7b7380fea10644b5f1fea91fcdd785a322408949c8430c0b2c': fail('restored six-curve helper')
for rel in ['01_CORE_585_CONCORDANT_CPM/replay.py','02_QI_TRACE_RANK_ZERO/replay.py','05_NEGATIVE_BRANCH_GENUS2/replay.py','16_ALGEBRAIC_8_DESCENT_89_40/replay.py']:
 p=ROOT/rel
 if not p.is_file(): fail('missing replay wrapper '+rel)
 try: ast.parse(p.read_text())
 except SyntaxError as e: fail('replay wrapper syntax '+rel+': '+str(e))
idx=json.loads((ROOT/'REPLAY_INDEX.json').read_text())
if idx.get('schema')!='perfect_cuboid_968_replay_index_v2': fail('replay index schema')
print('PASS repaired replay plumbing')

status=json.loads((ROOT/'STATUS.json').read_text())
if status['counts']!={'CLOSED_UNCONDITIONAL':968,'CLOSED_CONDITIONAL':0,'OPEN':0,'NEEDS_REVIEW':0}: fail('status counts')
if args.certificates:
 for paths in idx['self_verifying_legacy_components'].values():
  for rel in paths:
   print('REPLAY',rel,flush=True)
   subprocess.run([sys.executable,'-B',str(ROOT/rel)],cwd=ROOT,check=True)
 print('PASS all listed legacy certificate replays')
print('FINAL: 968 PACKAGE INTEGRITY, ACCOUNTING AND CHECKED PROVENANCE PASSED')
