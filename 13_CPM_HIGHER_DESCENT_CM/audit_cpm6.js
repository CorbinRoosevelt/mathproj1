const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const ROOT = process.cwd();
const failures = [];
const checks = {};
function rel(p) { return p.replace(/\\/g, '/'); }
function abs(p) { return path.join(ROOT, p); }
function read(p) { return fs.readFileSync(abs(p)); }
function text(p) { return read(p).toString('utf8'); }
function sha(p) { return crypto.createHash('sha256').update(read(p)).digest('hex'); }
function check(name, ok, detail) {
  checks[name] = { ok: !!ok, ...(detail === undefined ? {} : { detail }) };
  if (!ok) failures.push(`${name}${detail ? ': ' + detail : ''}`);
}
function eq(a, b) { return JSON.stringify(a) === JSON.stringify(b); }
function parseInts(s) { return (s.match(/-?\d+/g) || []).map(x => BigInt(x)); }
function parseNumInts(s) { return parseInts(s).map(x => Number(x)); }
function factorPrimes(x) {
  x = x < 0n ? -x : x;
  const out = [];
  if (x < 2n) return out;
  if (x % 2n === 0n) { out.push(2n); while (x % 2n === 0n) x /= 2n; }
  for (let p = 3n; p * p <= x; p += 2n) {
    if (x % p === 0n) { out.push(p); while (x % p === 0n) x /= p; }
  }
  if (x > 1n) out.push(x);
  return out;
}
function gf2Rank(M) {
  const a = M.map(r => r.map(x => x & 1));
  let row = 0;
  for (let col = 0; col < (a[0] ? a[0].length : 0) && row < a.length; col++) {
    let pivot = row;
    while (pivot < a.length && a[pivot][col] === 0) pivot++;
    if (pivot === a.length) continue;
    [a[row], a[pivot]] = [a[pivot], a[row]];
    for (let i = 0; i < a.length; i++) if (i !== row && a[i][col]) {
      for (let j = col; j < a[i].length; j++) a[i][j] ^= a[row][j];
    }
    row++;
  }
  return row;
}
function leftKernelDim(M) { return M.length - gf2Rank(M); }
function transpose(M) {
  const nr = M.length, nc = nr ? M[0].length : 0;
  return Array.from({length:nc}, (_,j)=>Array.from({length:nr},(_,i)=>M[i][j]));
}
function matrixEqual(A,B) { return eq(A,B); }
function matrixRowsFromReport(p) { return (p.matrix || []).map(r => r.map(Number)); }

function parseOutputTranscript(row, lane) {
  const src = `work/v1/${row.source_input}`;
  const out = `work/v1/${row.source_output}`;
  const meta = src.replace(/\.m$/, '.json');
  const xml = src.replace(/\.m$/, '.xml');
  const code = text(src).split(/\r?\n/).map(x => x.split('//')[0]).join('\n');
  const txt = text(out).trim();
  check(`${lane}/${row.family}_${row.fiber.join('_')}/files`, fs.existsSync(abs(src)) && fs.existsSync(abs(out)) && fs.existsSync(abs(meta)) && fs.existsSync(abs(xml)));
  check(`${lane}/${row.family}_${row.fiber.join('_')}/hash_input`, sha(src) === row.input_sha256, `${sha(src)} != ${row.input_sha256}`);
  check(`${lane}/${row.family}_${row.fiber.join('_')}/hash_xml`, sha(xml) === row.raw_xml_sha256, `${sha(xml)} != ${row.raw_xml_sha256}`);
  check(`${lane}/${row.family}_${row.fiber.join('_')}/hash_meta`, sha(meta) === row.metadata_sha256, `${sha(meta)} != ${row.metadata_sha256}`);
  const md = JSON.parse(text(meta));
  const stem = path.basename(src, '.m');
  const [m,n] = row.fiber;
  const U = m*m-n*n, V = 2*m*n, W = m*m+n*n;
  const sourceTarget = [...code.matchAll(/print\s+"TARGET"\s*,\s*"([^"]+)"\s*;/g)].map(x=>x[1]);
  const printedTarget = (txt.match(/^TARGET\s+(\S+)/m)||[])[1];
  check(`${lane}/${stem}/target_literal`, sourceTarget.length===1 && printedTarget===sourceTarget[0] && [stem,`${row.family}_${m}_${n}`].includes(sourceTarget[0]), {sourceTarget,printedTarget});
  const uvw = (txt.match(/^UVW\s+([^\n]+)/m)||[])[1];
  check(`${lane}/${stem}/uvw`, !!uvw && eq(parseNumInts(uvw),[U,V,W]), uvw);
  const raw = (txt.match(/^RAW_AINVS\s+(\[[^\n]*\])/m)||[])[1];
  check(`${lane}/${stem}/raw_model`, !!raw && eq(parseInts(raw).map(String),row.raw_ainvs), raw);
  const seed = (txt.match(/^FIXED_LOCAL_SEED\s+(\d+)/m)||[])[1];
  const result = (txt.match(/^RESULT rankbound\s+(\d+)\s*$/m)||[])[1];
  const phi = (txt.match(/^IMAGE_DIMS_phi\s+(\[[^\n]*\])/m)||[])[1];
  const dual = (txt.match(/^IMAGE_DIMS_dual\s+(\[[^\n]*\])/m)||[])[1];
  check(`${lane}/${stem}/markers`, seed===String(row.explicit_seed) && result==='0' && !!phi && !!dual, {seed,result,phi,dual});
  check(`${lane}/${stem}/metadata`, md.target===stem && md.input_file===path.basename(src) && md.raw_output_file===path.basename(out) && md.raw_xml_file===path.basename(xml) && md.http_status===200 && String(md.rankbound)==='0' && md.no_grh_setting_in_input===true && md.no_analytic_rank_call===true && md.no_ledger_change===true && (!('input_sha256' in md) || md.input_sha256===sha(src)) && (!('response_xml_sha256' in md) || md.response_xml_sha256===sha(xml)), md);
  check(`${lane}/${stem}/source_guard`, !/(SetClassGroupBounds|RankBounds|AnalyticRank|LSeries|BadPrimesHypothesis)/.test(code) && code.replace(/\s/g,'').includes('MaxSteps:=6') && code.replace(/\s/g,'').includes('Cutoff:=0') && !code.includes('ReturnFourCoverings'));
  const xmltxt = text(xml);
  const entities = s => s.replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&').replace(/&quot;/g,'"').replace(/&#39;/g,"'");
  const lines = [...xmltxt.matchAll(/<line>([\s\S]*?)<\/line>/g)].map(x=>entities(x[1]));
  check(`${lane}/${stem}/xml_output_equal`, lines.join('\n').trim()===txt);
  const hdrSeed = (xmltxt.match(/<seed>(\d+)<\/seed>/)||[])[1], hdrVer=(xmltxt.match(/<version>([^<]+)<\/version>/)||[])[1];
  check(`${lane}/${stem}/xml_headers`, hdrSeed===String(md.service_seed) && md.software_version===`Magma V${hdrVer}` && !/<error>|<warning>/.test(xmltxt));
  const bases = {};
  for (const m0 of txt.matchAll(/The vector space (S\d+'?) = [^\n]* has basis\s*\n(\[[^\]]*\])/g)) bases[m0[1]] = parseInts(m0[2]);
  const reportBases = row.rank_audit.bases;
  check(`${lane}/${stem}/bases_parsed`, Object.keys(bases).length===Object.keys(reportBases).length && Object.keys(reportBases).every(k=>eq(bases[k].map(String),reportBases[k])), Object.keys(bases));
  const parsedPairings = [];
  for (const m0 of txt.matchAll(/The pairing (Theta\d+'?) : [^\n]* has matrix\n/g)) {
    const label=m0[1], rest=txt.slice(m0.index+m0[0].length);
    const empty=rest.match(/^Matrix with (\d+) rows and (\d+) columns/);
    let M=[];
    if (empty) M=Array.from({length:Number(empty[1])},()=>Array(Number(empty[2])).fill(0));
    else {
      for (const line of rest.split(/\r?\n/)) {
        if (!/^\[[01 ]+\]$/.test(line.trim())) break;
        M.push(line.trim().slice(1,-1).trim()===''?[]:line.trim().slice(1,-1).trim().split(/\s+/).map(Number));
      }
    }
    parsedPairings.push({pairing:label,shape:[M.length,M[0]?M[0].length:(empty?Number(empty[2]):0)],rank:gf2Rank(M),left_kernel_dimension:leftKernelDim(M),matrix:M});
  }
  const rp = row.rank_audit.pairings;
  check(`${lane}/${stem}/pairing_parse`, parsedPairings.length===rp.length && parsedPairings.every((p,i)=>eq(p,rp[i])), {parsed:parsedPairings.length,reported:rp.length});
  check(`${lane}/${stem}/dimension_parse`, !!phi && !!dual && eq(parseNumInts(phi),row.rank_audit.phi_dimensions) && eq(parseNumInts(dual),row.rank_audit.dual_dimensions));
  check(`${lane}/${stem}/rank_formula`, row.rank_audit.rank_bound===row.rank_audit.phi_dimensions.at(-1)+row.rank_audit.dual_dimensions.at(-1)-2);
  const allVals = Object.values(bases).flat();
  const primes = [...new Set(allVals.flatMap(factorPrimes).map(String))].map(BigInt).sort((a,b)=>a<b?-1:a>b?1:0);
  const vec = v => { let x=v<0n?-v:v; const r=[v<0n?1:0]; for(const p of primes){let k=0;while(x%p===0n){x/=p;k^=1;}r.push(k);} return r; };
  for(const [name,vals] of Object.entries(bases)){check(`${lane}/${stem}/basis_independent_${name}`,gf2Rank(vals.map(vec))===vals.length); const stage=Number(name.match(/\d+/)[0]), suf=name.endsWith("'")?"'":""; if(stage>1){const old=bases[`S${stage-1}${suf}`];check(`${lane}/${stem}/basis_nested_${name}`,gf2Rank(old.concat(vals).map(vec))===old.length);}}
  const byLabel=Object.fromEntries(parsedPairings.map(p=>[p.pairing,p]));
  for(const p of parsedPairings){const stage=Number(p.pairing.match(/\d+/)[0]), primeLabel=p.pairing.endsWith("'"); const sn=`S${stage}${primeLabel?"'":""}`; const other=stage%2?sn:`S${stage}${primeLabel?"":"'"}`; check(`${lane}/${stem}/${p.pairing}_shape`,p.shape[0]===bases[sn].length&&p.shape[1]===bases[other].length); check(`${lane}/${stem}/${p.pairing}_kernel`,p.left_kernel_dimension===bases[`S${stage+1}${primeLabel?"'":""}`].length); if(stage%2){check(`${lane}/${stem}/${p.pairing}_alternating`,matrixEqual(p.matrix,transpose(p.matrix))&&p.matrix.every((r,i)=>r[i]===0));} else if(primeLabel){const q=byLabel[`Theta${stage}`];const trShape=[q.shape[1],q.shape[0]];let ok=p.shape[0]===trShape[0]&&p.shape[1]===trShape[1];for(let i=0;i<p.matrix.length&&ok;i++)for(let j=0;j<p.matrix[i].length&&ok;j++)ok=p.matrix[i][j]===(q.matrix[j]||[])[i];check(`${lane}/${stem}/${p.pairing}_transpose`,ok);}}
  return {source:src,output:out,metadata:meta,xml,source_sha256:sha(src),output_sha256:sha(out),metadata_sha256:sha(meta),xml_sha256:sha(xml),parsed_bases:Object.fromEntries(Object.entries(bases).map(([k,v])=>[k,v.map(String)])),parsed_pairings:parsedPairings,primes:primes.map(String)};
}

// Exact rational arithmetic for the raw cubic geometry and torsion catalog.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a;}
class F { constructor(n,d=1n){if(d===0n)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;} add(o){o=toF(o);return new F(this.n*o.d+o.n*this.d,this.d*o.d)} sub(o){o=toF(o);return new F(this.n*o.d-o.n*this.d,this.d*o.d)} mul(o){o=toF(o);return new F(this.n*o.n,this.d*o.d)} div(o){o=toF(o);return new F(this.n*o.d,this.d*o.n)} neg(){return new F(-this.n,this.d)} eq(o){o=toF(o);return this.n===o.n&&this.d===o.d;} toString(){return this.d===1n?String(this.n):`${this.n}/${this.d}`;} }
function toF(x){return x instanceof F?x:new F(BigInt(x));}
function onCurve(P,a2,a4,a6){if(P.O)return true;const x=P.x,y=P.y;return y.mul(y).eq(x.mul(x).mul(x).add(a2.mul(x).mul(x)).add(a4.mul(x)).add(a6));}
function Padd(P,Q,a2,a4){if(P.O)return Q;if(Q.O)return P;if(P.x.eq(Q.x)&&P.y.eq(Q.y.neg()))return {O:true};let lam;if(P.x.eq(Q.x)){if(P.y.n===0n)return {O:true};lam=P.x.mul(P.x).mul(3).add(a2.mul(P.x).mul(2)).add(a4).div(P.y.mul(2));}else lam=Q.y.sub(P.y).div(Q.x.sub(P.x));const x3=lam.mul(lam).sub(a2).sub(P.x).sub(Q.x);const y3=lam.mul(P.x.sub(x3)).sub(P.y);return {O:false,x:x3,y:y3};}
function Pmul(P,n,a2,a4){let R={O:true},Q=P;while(n>0){if(n&1)R=Padd(R,Q,a2,a4);Q=Padd(Q,Q,a2,a4);n>>=1;}return R;}
function pointKey(P){return P.O?'O':`${P.x.toString()},${P.y.toString()}`;}
function countFp(a2,a4,a6,p){let n=1;for(let x=0;x<p;x++){let rhs=(x*x%p*x + Number(a2.n%BigInt(p))*x*x + Number(a4.n%BigInt(p))*x + Number(a6.n%BigInt(p)))%p;if(rhs<0)rhs+=p;if(rhs===0)n++;else{let sq=false;for(let y=1;y<p;y++)if(y*y%p===rhs){sq=true;break;}if(sq)n+=2;}}return n;}
function ratFrom(s){if(s==='infinity'||s===null)return null;const q=String(s).split('/');return new F(BigInt(q[0]),q[1]?BigInt(q[1]):1n);}
function auditGeometry(primaryRows, geom) {
  const gmap=new Map(geom.records.map(r=>[`${r.fiber[0]},${r.fiber[1]}`,r]));
  for(const row of primaryRows){const key=row.fiber.join(','), r=gmap.get(key); check(`geometry/${key}/record`,!!r); if(!r)continue; const [m,n]=row.fiber,U=m*m-n*n,V=2*m*n,W=m*m+n*n; const R=row.family==='Cplus'?U+V:U-V, A=BigInt(W), B=BigInt(R), a=2n*A*B, c=A*A+B*B; const raw=[0n,-c,0n,-a*a,a*a*c].map(String); check(`geometry/${key}/uvw`,eq(r.UVW,[U,V,W])&&r.R===R); check(`geometry/${key}/raw_model`,eq(r.raw_model.ainvs,raw)&&r.raw_model.discriminant_nonzero===true); check(`geometry/${key}/scope`,r.scope_flags.fiber_closure_claimed===false&&r.scope_flags.sign_infinity_bridge_claimed===false); const cat=r.torsion_and_inverse_catalog; const a2=new F(-c),a4=new F(-a*a),a6=new F(a*a*c); const points=cat.torsion_points.map(z=>z.point[2]==='0'?{O:true}:{O:false,x:new F(BigInt(z.point[0])),y:new F(BigInt(z.point[1]))}); const keys=new Set(); let orders=[]; let on=true; for(const P of points){keys.add(pointKey(P));on=on&&onCurve(P,a2,a4,a6);let Q={O:true};let ord=0;do{Q=Padd(Q,P,a2,a4);ord++;if(ord>16)break;}while(!Q.O);orders.push(ord);}
    check(`geometry/${key}/torsion_points`,points.length===8&&keys.size===8&&on&&eq(orders,cat.torsion_points.map(z=>z.order)));
    const primes=cat.torsion_reduction_upper_bound.rows.map(z=>z.p); let gg=0; for(const p of primes){const card=countFp(a2,a4,a6,p); const rr=cat.torsion_reduction_upper_bound.rows.find(z=>z.p===p);check(`geometry/${key}/good_prime_${p}`,card===rr.cardinality);gg=gg?Number(gcd(BigInt(gg),BigInt(card))):card;} check(`geometry/${key}/torsion_gcd`,gg===cat.torsion_reduction_upper_bound.gcd&&gg===cat.torsion_order);
    const support={}; for(const [i,z] of cat.torsion_points.entries()){const P=points[i];let s=z.s,q=z.q;if(P.O){check(`geometry/${key}/O_map`,s==='0'&&ratFrom(q).eq(new F(B,A)));} else if(P.x.eq(new F(a))||P.x.eq(new F(-a))){check(`geometry/${key}/pole_map_${i}`,s==='infinity');} else {const den=P.x.mul(P.x).sub(new F(a*a)); const sv=new F(2n*B).mul(P.y).div(den), qv=new F(B).mul(P.x.sub(new F(2n*A*A))).mul(P.x.sub(new F(2n*B*B))).div(new F(A).mul(den)); const expected=ratFrom(s); check(`geometry/${key}/map_${i}`,expected && sv.eq(expected) && qv.eq(ratFrom(q)) && qv.mul(qv).eq(sv.mul(sv).sub(1).mul(sv.mul(sv).sub(new F(B*B,A*A)))));}
      support[s]=(support[s]||0)+1; }
    check(`geometry/${key}/inverse_support`,eq(Object.keys(support).sort(),Object.keys(cat.inverse_s_multiplicities).sort())&&Object.keys(support).every(k=>support[k]===cat.inverse_s_multiplicities[k]));
  }
}

const primary=JSON.parse(text('work/v1/audit/root_cpm6_primary_final.json'));
const independent=JSON.parse(text('work/v1/audit/root_cpm6_independent_final.json'));
check('reports/primary_status',primary.status==='PASS_RANK_CERTIFICATE_ARITHMETIC_ONLY'&&primary.ledger_changed===false&&primary.count===6);
check('reports/independent_status',independent.status==='PASS_RANK_CERTIFICATE_ARITHMETIC_ONLY'&&independent.ledger_changed===false&&independent.count===6);
check('reports/frozen_sha',primary.frozen_ledger_sha256==='dec4bb8c6beae918da2fd167fec988ee7ed6488afa2bfe8bdb46d46b9103d0ed'&&independent.frozen_ledger_sha256===primary.frozen_ledger_sha256);
check('reports/parser_script_pin',primary.script_sha256===sha('work/v1/scripts/audit_higher_descent_transcripts_cpm.py')&&independent.script_sha256===primary.script_sha256);
const expectedFibers=['42,41','57,56','73,24','73,50','88,83','97,66'];
check('reports/fibers',eq(primary.rows.map(r=>r.fiber.join(',')),expectedFibers)&&eq(independent.rows.map(r=>r.fiber.join(',')),expectedFibers));
for(const lane of [['primary',primary],['independent',independent]]) for(const row of lane[1].rows){check(`rank/${lane[0]}/${row.fiber.join(',')}`,row.rank_audit.rank_bound===0&&row.model_and_isogeny_check===true&&row.raw_xml_matches_output===true&&row.rank_audit.phi_dimensions.at(-1)+row.rank_audit.dual_dimensions.at(-1)-2===0); parseOutputTranscript(row,lane[0]);}
for(let i=0;i<6;i++){const a=primary.rows[i],b=independent.rows[i]; const strip=x=>{const y=JSON.parse(JSON.stringify(x));delete y.sha256;return y;};check(`rank/lanes_agree/${a.fiber.join(',')}`,a.family===b.family&&eq(a.raw_ainvs,b.raw_ainvs)&&eq(strip(a.rank_audit),strip(b.rank_audit)));}

const geom=JSON.parse(text('work/v1/agents/cpm6_geometry/cpm6_geometry_certificate.json'));
check('geometry/certificate_status',geom.status==='PASS_EXACT_CPM_SIX_GEOMETRY'&&geom.target_count===6&&geom.proof_all===true&&geom.geometry_scope.fiber_closure_claimed===false&&geom.geometry_scope.sign_infinity_bridge_claimed===false);
check('geometry/certificate_targets',eq(geom.targets.map(x=>`${x[0]},${x[1]}`).sort(),expectedFibers.slice().sort()));
auditGeometry(primary.rows,geom);

const frozen=JSON.parse(text('work/v1/agents/baseline_ledger/conditional_rankzero_targets.json'));
check('frozen/sha',sha('work/v1/agents/baseline_ledger/conditional_rankzero_targets.json')==='dec4bb8c6beae918da2fd167fec988ee7ed6488afa2bfe8bdb46d46b9103d0ed');
for(const key of expectedFibers){const [m,n]=key.split(',');const row=frozen.targets.find(x=>String(x.fiber.m)===m&&String(x.fiber.n)===n);check(`frozen/target/${key}`,!!row&&row.family&&(row.canonical_ledger_row.current_status==='CLOSED_CONDITIONAL(GRH)')&&row.canonical_ledger_row.conditionality==='GRH'&&row.canonical_ledger_row.proof_strength==='GRH');}
const canonical=Object.values(JSON.parse(text('work/v1/canonical_ledger.json')));const counts={};for(const r of canonical)counts[r.current_status]=(counts[r.current_status]||0)+1;check('canonical/counts',eq(counts,{CLOSED_UNCONDITIONAL:908,OPEN:44,'CLOSED_CONDITIONAL(GRH)':16}),counts);check('canonical/sha',sha('work/v1/canonical_ledger.json')==='0857065c160eb4b325abe7a4185e77c02c84c99415fcc68314165a82b3851918');

const full5='work/v1/agents/baseline_verifier/source_lane/nested_890/perfect_cuboid_853_bundle_FULL_AUDITED/evidence/full5_hardened_certificate_968.tsv';
const full5Lines=text(full5).trim().split(/\r?\n/);const full5Head=full5Lines.shift().split('\t');const full5Rows=new Map(full5Lines.map(x=>{const c=x.split('\t');return [`${c[0]},${c[1]}`,c];}));
check('full5/hash',sha(full5)==='a7f6d080c18fe8b2d56de3281370e421c06d51eb1be11476046f00b85f695505');check('full5/coverage',full5Rows.size===968&&expectedFibers.every(k=>full5Rows.has(k)));for(const key of expectedFibers){const c=full5Rows.get(key);check(`full5/row/${key}`,c&&c[7]==='8'&&c[8]==='3'&&c[9]==='True'&&c[12]==='True',c);}

const cm=JSON.parse(text('work/v1/audit/root_cm_infinity_bridge.json'));check('cm/root_status',cm.status==='PASS_EXACT_CM_BRIDGE_ALGEBRA_AND_TERMINAL'&&cm.original_fiber_status_changed===false&&cm.CM_Q_rank===0&&cm.CM_minus1_twist_rank===0&&cm.CM_Qi_rank===0&&cm.good_split_prime_counts['5']===8&&cm.good_split_prime_counts['13']===8&&cm.checks.length===9);check('cm/root_hash',cm.source_sha256===sha('work/v1/scripts/root_cm_infinity_bridge.py'));check('cm/proof_hash',sha('work/v1/audit/PROOF_FULL5_INFINITY_CM_BRIDGE.md')==='55063f5c08612faaa26a54b3e228b9e2e9ff08304408e6c9f87c966b6cac99fc');check('cm/model_paper_hash',sha('work/v1/agents/model_paper/43_bridge_algebra/HINF_TO_CM_BRIDGE.md')==='828dbfd433b9c6222b16ca325b998666c20b41ef3c738d497f4201dabbac4a1c');check('cm/hostile_hash',sha('work/v1/agents/magma_adversary/CM_HOSTILE_INTEGRATED_AUDIT.md')==='2701101740db449b80ddf8dd071d3cfb1d8ee25723f03638fee8938fe01fcb18');check('cm/hostile_verdict',/PASS for the exact canonical infinity-orbit bridge/.test(text('work/v1/agents/magma_adversary/CM_HOSTILE_INTEGRATED_AUDIT.md')));const finite=JSON.parse(text('work/v1/agents/magma_adversary/infinity_cm_bridge_finite_test.json'));let sel=0,sq=0,ns=0;for(const run of finite.runs)for(const z of run.records){sel+=z.selected;sq+=z.square;ns+=z.nonsquare;}check('cm/finite_sanity',finite.counterexample_found===false&&finite.ledger_changed===false&&finite.network_used===false&&sel===232&&sq===232&&ns===0,{runs:finite.runs.length,sel,sq,ns});
const s0=JSON.parse(text('work/v1/audit/root_s0_lift_identity.json'));check('bridge/identity_lift',s0.status==='PASS_EXACT_SAME_SOURCE_CROSSCOVER_IDENTITY'&&s0.count===14&&s0.sign_generators_crosscover_squareclass==='1'&&s0.infinity_coset_crosscover_squareclass==='2'&&s0.source_sha256===sha('work/v1/scripts/root_s0_lift_audit.py'));
check('bridge/sign_orbit',/PASS_SIGN_ORBIT_CPM/.test(text('work/v1/agents/full_cover_geometry/verify_sign_orbit_cpm.pass.log')));
check('bridge/model_paper_replay',/PASS_HINF_TO_CM/.test(text('work/v1/agents/model_paper/43_bridge_algebra/verify_hinf_to_cm.pass.log')));
check('bridge/geometry_replay',/PASS_HINF_CM_BRIDGE/.test(text('work/v1/agents/full_cover_geometry/verify_hinf_cm_bridge.pass.log'))&&/PASS_CM_INFINITY/.test(text('work/v1/agents/full_cover_geometry/verify_cm_infinity.pass.log')));

const report={schema:'cpm6_proposed_upgrade_adversarial_audit_v1',generated_utc:new Date().toISOString(),verdict:failures.length?'FAIL':'PASS',scope:{proposal_count:6,fibers:expectedFibers,canonical_ledger_unchanged:true},checks,metrics:{primary_rows:primary.count,independent_rows:independent.count,rank_rows_passed:primary.rows.filter(r=>r.rank_audit.rank_bound===0).length+independent.rows.filter(r=>r.rank_audit.rank_bound===0).length,geometry_records:geom.records.length,full5_rows:full5Rows.size,cm_finite_selected:sel,cm_finite_square:sq,cm_finite_nonsquare:ns,canonical_counts:counts},pins:{audit_script_sha256:sha('work/v1/agents/cpm6_audit/audit_cpm6.js'),parser_script_sha256:sha('work/v1/scripts/audit_higher_descent_transcripts_cpm.py'),canonical_ledger_sha256:sha('work/v1/canonical_ledger.json'),frozen_ledger_sha256:sha('work/v1/agents/baseline_ledger/conditional_rankzero_targets.json'),primary_report_sha256:sha('work/v1/audit/root_cpm6_primary_final.json'),independent_report_sha256:sha('work/v1/audit/root_cpm6_independent_final.json'),geometry_certificate_sha256:sha('work/v1/agents/cpm6_geometry/cpm6_geometry_certificate.json'),full5_certificate_sha256:sha(full5),cm_json_sha256:sha('work/v1/audit/root_cm_infinity_bridge.json'),cm_proof_sha256:sha('work/v1/audit/PROOF_FULL5_INFINITY_CM_BRIDGE.md'),identity_lift_json_sha256:sha('work/v1/audit/root_s0_lift_identity.json'),hostile_cm_audit_sha256:sha('work/v1/agents/magma_adversary/CM_HOSTILE_INTEGRATED_AUDIT.md')},issues:failures};
fs.writeFileSync(abs('work/v1/agents/cpm6_audit/report.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify({verdict:report.verdict,failures,metrics:report.metrics},null,2));
