"""One-shot primary reviewer adjudication of six audited unconditional CPM upgrades."""
from pathlib import Path
import json, hashlib, collections, datetime, csv
R=Path(__file__).resolve().parents[1]
def read(p): return json.loads((R/p).read_text(encoding='utf-8-sig'))
def sha(p): return hashlib.sha256((R/p).read_bytes()).hexdigest()
def save(p,v): (R/p).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
keys={(42,41),(57,56),(73,24),(73,50),(88,83),(97,66)}
primary='audit/root_cpm6_primary_final.json'
independent='audit/root_cpm6_independent_final.json'
geometry='agents/cpm6_geometry/cpm6_geometry_certificate.json'
hostile='agents/cpm6_audit/report.json'
proof='audit/PROOF_CPM_6_UNCONDITIONAL.md'
parser='scripts/audit_higher_descent_transcripts_cpm.py'
pr,ind,geo,adv=map(read,[primary,independent,geometry,hostile])
assert adv['verdict']=='PASS' and adv['issues']==[]
assert all(v['ok'] for v in adv['checks'].values())
assert len(adv['checks'])==882
assert {tuple(x['fiber']) for x in geo['records']}==keys
assert read('audit/root_cm_infinity_bridge.json')['status']=='PASS_EXACT_CM_BRIDGE_ALGEBRA_AND_TERMINAL'
assert read('audit/root_s0_lift_identity.json')['count']==14
assert read('agents/magma_adversary/CM_HOSTILE_INTEGRATED_AUDIT.json')['status']=='PASS_CONDITIONAL_ON_FULL5_SIGN_ORBIT_REDUCTION'
pins={}
def pin(p): pins[p]=sha(p)
for p in [primary,independent,geometry,hostile,proof,parser,
          'scripts/root_cpm_forward_map.py','audit/root_cpm_forward_map.json',
          'scripts/accept_cpm6_upgrades.py','agents/cpm6_audit/audit_cpm6.js',
          'agents/cpm6_audit/report.md','agents/cpm6_geometry/verify_cpm6_geometry.sage',
          'agents/cpm6_geometry/cpm6_geometry.pass.log','agents/cpm6_geometry/CPM6_GEOMETRY_AUDIT.md',
          'agents/baseline_ledger/conditional_rankzero_targets.json',
          'audit/PROOF_FULL5_INFINITY_CM_BRIDGE.md','audit/root_cm_infinity_bridge.json',
          'scripts/root_cm_infinity_bridge.py','audit/PROOF_SAME_SOURCE_LIFT.md',
          'audit/root_s0_lift_identity.json','scripts/root_s0_lift_audit.py',
          'agents/magma_adversary/CM_HOSTILE_INTEGRATED_AUDIT.json',
          'agents/magma_adversary/CM_HOSTILE_INTEGRATED_AUDIT.md',
          'agents/model_paper/43_bridge_algebra/HINF_TO_CM_BRIDGE.md',
          'agents/model_paper/43_bridge_algebra/verify_hinf_to_cm.sage',
          'agents/model_paper/43_bridge_algebra/verify_hinf_to_cm.pass.log']:
    pin(p)
for report in [pr,ind]:
    assert report['status']=='PASS_RANK_CERTIFICATE_ARITHMETIC_ONLY'
    assert report['count']==6 and {tuple(x['fiber']) for x in report['rows']}==keys
    assert report['script_sha256']==sha(parser)
    assert report['frozen_ledger_sha256']==sha('agents/baseline_ledger/conditional_rankzero_targets.json')
    for row in report['rows']:
        assert row['rank_audit']['rank_bound']==0
        assert row['model_and_isogeny_check'] and row['raw_xml_matches_output']
        src=row['source_input']; out=row['source_output']; stem=src[:-2]
        assert sha(src)==row['input_sha256'] and sha(out)==row['rank_audit']['sha256']
        assert sha(stem+'.xml')==row['raw_xml_sha256'] and sha(stem+'.json')==row['metadata_sha256']
        for p in [src,out,stem+'.xml',stem+'.json']:pin(p)
base='agents/baseline_verifier/source_lane/nested_890/perfect_cuboid_853_bundle_FULL_AUDITED/'
full5=base+'evidence/full5_hardened_certificate_968.tsv'
assert sha(full5)=='a7f6d080c18fe8b2d56de3281370e421c06d51eb1be11476046f00b85f695505'
pin(full5)
for p in (R/base).rglob('*.py'):
    if p.name in ['full5_exact.py','selmer_full2.py']:pin(p.relative_to(R).as_posix())
rows=read('canonical_ledger.json')
before=dict(collections.Counter(x['current_status'] for x in rows))
assert before=={'CLOSED_UNCONDITIONAL':908,'CLOSED_CONDITIONAL(GRH)':16,'OPEN':44},before
archive='audit/canonical_ledger_before_cpm6.json'
assert not (R/archive).exists(), 'Stage already run; verify accepted record instead.'
(R/archive).write_bytes((R/'canonical_ledger.json').read_bytes())
changed=[]
for row in rows:
    key=(int(row['m']),int(row['n']))
    if key not in keys:continue
    assert row['current_status']=='CLOSED_CONDITIONAL(GRH)'
    row['baseline_status_before_v1']=row['current_status']
    row['baseline_conditionality_before_v1']=row.get('conditionality')
    row.update(current_status='CLOSED_UNCONDITIONAL',conditionality='NONE',proof_strength='UNCONDITIONAL',
      grh_only='False',new_method='CPM_HIGHER_DESCENT_WITH_EXACT_FULL5_BRIDGE',new_closure_in_v1=False,
      unconditional_upgrade_in_v1=True,new_certificate=primary,proof_note=proof,
      independent_audit_status='PASS: lvalue_adversary rank replay; cpm6_geometry; final_accepted_audit hostile 882 checks; CM hostile audit; primary reviewer theorem and evidence inspection')
    changed.append(list(key))
assert len(changed)==6
counts=dict(collections.Counter(x['current_status'] for x in rows))
assert counts=={'CLOSED_UNCONDITIONAL':914,'CLOSED_CONDITIONAL(GRH)':10,'OPEN':44}
save('canonical_ledger.json',rows)
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
accepted=dict(status='ACCEPTED_UNCONDITIONAL_BY_PRIMARY_REVIEWER',utc=utc,count=6,changed_fibers=sorted(changed),
  change='CLOSED_CONDITIONAL(GRH) -> CLOSED_UNCONDITIONAL',newly_closed_from_original46=0,
  counts=counts,before_sha256=sha(archive),after_sha256=sha('canonical_ledger.json'),decisive_artifact_sha256=pins,
  assumptions=[],scope='Six explicit previously GRH-conditional fibers; bounded ledger only, no global-exhaustion theorem',
  implementation_trust='Documented Magma algebraic higher isogeny descent independently replayed; exact Sage algebra and independent rational geometry. No independent implementation of every Hilbert pairing is claimed.',
  orbit_hypothesis='Discharged by inherited hardened full-five certificate, not an unproved assumption')
save('audit/accepted_cpm6_upgrades.json',accepted)
cp=read('checkpoint.json');cp['current_counts']=counts
cp['accepted_unconditional_upgrades']=sorted(cp['accepted_unconditional_upgrades']+changed)
assert len(cp['accepted_unconditional_upgrades'])==64
cp['last_updated_utc']=utc;cp['phase']='64 unconditional upgrades and two new closures accepted; genus-three and direct-genus-five terminal audits'
save('checkpoint.json',cp)
print(json.dumps({k:v for k,v in accepted.items() if k!='decisive_artifact_sha256'},indent=2))
