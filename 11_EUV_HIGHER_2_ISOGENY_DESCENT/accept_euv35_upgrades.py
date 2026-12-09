"""primary reviewer's stage-specific transition; verifies and pins every decisive input."""
from pathlib import Path
import collections, datetime, hashlib, json
R = Path(__file__).resolve().parents[1]
def read(p): return json.loads((R/p).read_text(encoding='utf-8-sig'))
def sha(p): return hashlib.sha256((R/p).read_bytes()).hexdigest()
def save(p, obj): (R/p).write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
primary_path='audit/root_euv43_primary_rank_audit_v2.json'
independent_path='audit/root_euv35_independent_rank_audit_v2.json'
geometry_path='audit/root_euv35_geometry.json'
hostile_path='agents/magma_adversary/root_euv35_geometry_hostile_audit.json'
pr, ind, geo, hostile = map(read,[primary_path,independent_path,geometry_path,hostile_path])
assert pr['count']==43 and ind['count']==35
assert pr['status']==ind['status']=='PASS_RANK_CERTIFICATE_ARITHMETIC_ONLY'
assert geo['status']=='PASS_EXACT_GEOMETRY_TORSION_35'
assert hostile['status']=='PASS_GEOMETRY_TORSION_AND_POSITIVE_CHART_35'
assert hostile['count']==35 and hostile['all_rank0_rows_match_current_v2']
assert hostile['all_finite_field_counts_recomputed']
assert hostile['all_duplication_quartics_have_modular_no_root_witness']
assert hostile['all_positive_chart_signs_proved']
keys={tuple(x['fiber']) for x in geo['rows']}
assert len(keys)==len(geo['rows'])==35
assert keys=={tuple(x['fiber']) for x in hostile['rows']}
assert keys=={tuple(x['fiber']) for x in pr['rows'] if x['rank_audit']['rank_bound']==0}
assert keys=={tuple(x['fiber']) for x in ind['rows'] if x['rank_audit']['rank_bound']==0}
verification=read('agents/lvalue_adversary/magma_euv35_replay/verification.json')
assert verification['count']==verification['pass_count']==verification['rankbound0_count']==35
assert verification['fail_count']==0
pins={}
def pin(p): pins[p]=sha(p)
for p in [primary_path, independent_path, geometry_path, hostile_path,
          'scripts/audit_higher_descent_transcripts.py','scripts/root_euv35_geometry.py',
          'scripts/accept_euv35_upgrades.py','audit/PROOF_EUV_35_UNCONDITIONAL.md',
          'agents/baseline_ledger/conditional_rankzero_targets.json',
          'agents/lvalue_adversary/magma_euv35_replay/verification.json',
          'agents/magma_adversary/root_euv35_geometry_hostile_audit.py',
          'agents/magma_adversary/ROOT_EUV35_GEOMETRY_HOSTILE_AUDIT.md']:
    pin(p)
for p,h in geo['hashes'].items(): assert sha(p)==h
for report in [pr,ind]:
    assert report['script_sha256']==sha('scripts/audit_higher_descent_transcripts.py')
    assert report['frozen_ledger_sha256']==sha('agents/baseline_ledger/conditional_rankzero_targets.json')
    assert len({tuple(x['fiber']) for x in report['rows']})==report['count']
    for row in report['rows']:
        assert row['model_and_isogeny_check'] and row['raw_xml_matches_output']
        source=row['source_input']; out=row['source_output']; stem=source[:-2]
        assert sha(source)==row['input_sha256']
        assert sha(out)==row['rank_audit']['sha256']
        assert sha(stem+'.xml')==row['raw_xml_sha256']
        assert sha(stem+'.json')==row['metadata_sha256']
        for p in [source,out,stem+'.xml',stem+'.json']: pin(p)
        if (R/(stem+'.page.txt')).exists():pin(stem+'.page.txt')
for row in geo['rows']:
    assert row['master_map_checked'] and row['quartic_map_identity_checked']
    assert row['torsion_order_upper_bound']==8 and row['halving_obstruction']['rational_halves']==0
    assert row['rank_zero_would_exclude']
ledger='canonical_ledger.json'; rows=read(ledger)
assert len(rows)==len({(int(x['m']),int(x['n'])) for x in rows})==968
before=collections.Counter(x['current_status'] for x in rows)
assert before=={'CLOSED_UNCONDITIONAL':873,'CLOSED_CONDITIONAL(GRH)':51,'OPEN':44},before
archive='audit/canonical_ledger_before_euv35.json'
assert not (R/archive).exists(), 'This stage is one-shot; use accepted record for verification.'
(R/archive).write_bytes((R/ledger).read_bytes())
changed=[]
for row in rows:
    key=(int(row['m']),int(row['n']))
    if key not in keys:continue
    assert row['current_status']=='CLOSED_CONDITIONAL(GRH)'
    row['baseline_status_before_v1']=row['current_status']
    row['baseline_conditionality_before_v1']=row.get('conditionality')
    row.update(current_status='CLOSED_UNCONDITIONAL',conditionality='NONE',
        proof_strength='UNCONDITIONAL',grh_only='False',
        new_method='EUV_HIGHER_ISOGENY_DESCENT',new_closure_in_v1=False,
        unconditional_upgrade_in_v1=True,new_certificate=primary_path,
        proof_note='audit/PROOF_EUV_35_UNCONDITIONAL.md',
        independent_audit_status='PASS: fresh lvalue_adversary Magma replay; baseline_verifier and magma_adversary geometry; primary reviewer transcript and theorem adjudication')
    changed.append(list(key))
assert len(changed)==35
counts=dict(collections.Counter(x['current_status'] for x in rows))
assert counts=={'CLOSED_UNCONDITIONAL':908,'CLOSED_CONDITIONAL(GRH)':16,'OPEN':44}
save(ledger,rows)
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
accepted=dict(status='ACCEPTED_UNCONDITIONAL_BY_PRIMARY_REVIEWER',utc=utc,count=35,
    changed_fibers=sorted(changed),change='CLOSED_CONDITIONAL(GRH) -> CLOSED_UNCONDITIONAL',
    newly_closed_from_original46=0,counts=counts,before_sha256=sha(archive),after_sha256=sha(ledger),
    decisive_artifact_sha256=pins,
    assumptions=[],implementation_trust='Documented Magma higher 2-power isogeny descent, freshly replicated; exact Sage algebra and independent Python geometry. No separate reimplementation of Hilbert pairings claimed.',
    scope='35 explicit previously conditional fibers only; no global-exhaustion claim')
save('audit/accepted_euv35_upgrades.json',accepted)
cp=read('checkpoint.json');cp['current_counts']=counts
cp['accepted_unconditional_upgrades']=sorted(cp['accepted_unconditional_upgrades']+changed)
assert len(cp['accepted_unconditional_upgrades'])==58
cp['last_updated_utc']=utc;cp['phase']='58 unconditional upgrades and two new closures accepted; genus3 lift and terminal audits; direct genus5 height computations'
save('checkpoint.json',cp)
print(json.dumps({k:v for k,v in accepted.items() if k!='decisive_artifact_sha256'},indent=2))
