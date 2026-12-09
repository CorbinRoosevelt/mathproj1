#!/usr/bin/env python3
"""Stage preserved source paths for replay without modifying package evidence."""
from pathlib import Path, PurePosixPath
from functools import lru_cache
import argparse, hashlib, json, os, subprocess, sys

ROOT = Path(__file__).resolve().parent

def safe(path):
    p = PurePosixPath(path)
    return bool(path) and not p.is_absolute() and '..' not in p.parts and ':' not in path and '\\' not in path

@lru_cache(maxsize=1)
def storage_aliases():
    p = ROOT / 'ALIASES.json'
    return json.loads(p.read_text(encoding='utf-8'))['aliases'] if p.is_file() else {}

def read_artifact(path):
    if not safe(path):
        raise ValueError('Unsafe artifact path: ' + path)
    a = storage_aliases().get(path)
    target = a['file'] if a else path
    if not safe(target):
        raise ValueError('Unsafe physical path: ' + target)
    p = ROOT / target
    if ROOT not in p.resolve().parents:
        raise ValueError('Artifact outside package: ' + target)
    data = p.read_bytes()
    if a:
        if 'offset' in a:
            start, size = a['offset'], a['bytes']
            if not isinstance(start, int) or start < 0 or size < 0 or start + size > len(data):
                raise ValueError('Invalid artifact slice: ' + path)
            data = data[start:start + size]
        if len(data) != a['bytes'] or hashlib.sha256(data).hexdigest() != a['sha256']:
            raise ValueError('Alias integrity mismatch: ' + path)
    return data

def verify_storage():
    manifest = json.loads((ROOT / 'MANIFEST_SHA256.json').read_text(encoding='utf-8'))
    # Only the root manifest is excluded; nested manifests are evidence.
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
              if p.is_file() and '__pycache__' not in p.parts and p != ROOT / 'MANIFEST_SHA256.json'}
    if actual != set(manifest):
        raise ValueError('Physical manifest coverage mismatch')
    for path, expected in manifest.items():
        if not safe(path) or ROOT not in (ROOT / path).resolve().parents:
            raise ValueError('Unsafe physical manifest path: ' + path)
        if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != expected:
            raise ValueError('Physical hash mismatch: ' + path)
    if len(set(manifest.values())) != len(manifest):
        raise ValueError('Duplicate physical payload')
    meta = json.loads((ROOT / 'ALIASES.json').read_text(encoding='utf-8'))
    if meta['format'] != 'EXACT_FILE_ALIASES_V1':
        raise ValueError('Unknown alias format')
    if sorted(p for p in manifest if p.lower().endswith('.md')) != sorted(meta['markdown_files']):
        raise ValueError('Markdown file set mismatch')
    for path, a in meta['aliases'].items():
        if a['file'] not in manifest:
            raise ValueError('Alias target not physically manifested: ' + path)
        read_artifact(path)
    print('PASS deduplicated storage:', len(manifest), 'physical payloads;',
          len(meta['aliases']), 'exact logical aliases; 2 Markdown files', flush=True)
    return manifest

def expand_package(destination, manifest=None):
    manifest = verify_storage() if manifest is None else manifest
    destination = Path(destination).resolve()
    if destination == ROOT or ROOT in destination.parents:
        raise ValueError('Expansion must be outside the package')
    destination.mkdir(parents=True, exist_ok=False)
    logical = (set(manifest) - {'ALIASES.json'}) | set(storage_aliases())
    expanded = {}
    for path in sorted(logical):
        data = read_artifact(path)
        p = destination / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        expanded[path] = hashlib.sha256(data).hexdigest()
    (destination / 'MANIFEST_SHA256.json').write_text(json.dumps(expanded, indent=2) + '\n', encoding='utf-8')
    print('PASS expanded original replay layout:', len(expanded), 'files at', destination, flush=True)


def load_index():
    entries = json.loads((ROOT / 'SOURCE_ARTIFACT_MAP.json').read_text(encoding='utf-8'))
    out = {}
    for r in entries:
        source = r['source_path'].replace('\\', '/').replace('.zip::', '/')
        if source.startswith('evidence/'):
            source = source[len('evidence/'):]
        if not safe(source) or not safe(r['path']):
            raise ValueError('Unsafe replay path: ' + source)
        if source in out and out[source]['sha256'] != r['sha256']:
            raise ValueError('Conflicting replay inputs: ' + source)
        if r['path'] not in storage_aliases() and not (ROOT / r['path']).is_file():
            raise FileNotFoundError(r['path'])
        out[source] = r
    by_path = {r['path']: r for r in entries}
    aliases = json.loads((ROOT / 'REPLAY_INDEX.json').read_text(encoding='utf-8')).get('staged_source_aliases', {})
    for source, artifact in aliases.items():
        if not safe(source) or artifact not in by_path:
            raise ValueError('Invalid staged source alias: ' + source)
        r = by_path[artifact]
        if source in out and out[source]['sha256'] != r['sha256']:
            raise ValueError('Conflicting staged source alias: ' + source)
        out[source] = r
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--expand', help='New directory for the original method layout and direct legacy commands')
    ap.add_argument('--stage', help='New directory in which to reconstruct the original source paths')
    ap.add_argument('--check-only', action='store_true', help='Check replay-map paths without creating a directory')
    ap.add_argument('--run', nargs=argparse.REMAINDER, help='Relative staged script followed by its arguments; use Sage Python for Sage scripts')
    args = ap.parse_args()
    if args.expand:
        if args.stage or args.run or args.check_only:
            ap.error('--expand must be used alone')
        expand_package(args.expand)
        return
    entries = load_index()
    required = [
        'work/v1/agents/baseline_ledger/conditional_rankzero_targets.json',
        'work/v1/scripts/audit_higher_descent_transcripts.py',
        'work/v1/scripts/audit_higher_descent_transcripts_cpm.py',
        'work/solo_audit_2228/h98_affine_fresh.sage',
        'work/v1/agents/g3_bad_heights/genus3_bad_omega_generic.sage',
        'work/v1/agents/g3_bad_heights/genus3_bad_omega_exact_98_81.json',
        'work/v1/agents/generator_61/independent_hensel_6114_p19.py',
        'work/v1/agents/generator_61/genus5_direct_series_61_14_p19_deg24_prec64_strict.json',
        'work/v1/agents/covering_collections/genus5_direct_omega_61_14_exact.json',
    ]
    for path in required:
        if path not in entries:
            raise FileNotFoundError('Missing shared replay dependency: ' + path)
    if args.run and (not args.run[0] or not safe(args.run[0]) or args.run[0] not in entries):
        raise ValueError('Script is not a staged source artifact')
    if args.check_only:
        print('PASS replay map:', len(entries), 'source paths; all required shared inputs present')
        return
    if not args.stage:
        ap.error('Supply --stage NEW_DIRECTORY or --check-only')
    stage = Path(args.stage).resolve()
    if stage == ROOT or ROOT in stage.parents:
        raise ValueError('Replay directory must be outside the package')
    stage.mkdir(parents=True, exist_ok=False)
    substitutions = []
    for path, r in entries.items():
        src, dst = ROOT / r['path'], stage / path
        dst.parent.mkdir(parents=True, exist_ok=True)
        data = read_artifact(r['path'])
        if len(data) != r['bytes'] or hashlib.sha256(data).hexdigest() != r['sha256']:
            raise ValueError('Replay input hash/size mismatch: ' + r['path'])
        # Historical placeholders are executable path literals. Certificates
        # and their embedded provenance strings remain byte-for-byte intact.
        if dst.suffix in ('.py', '.sage') and b'PROJECT_ROOT' in data:
            replacement = stage.as_posix().encode('utf-8')
            new = data.replace(b'PROJECT_ROOT', replacement)
            substitutions.append({'path': path, 'before_sha256': r['sha256'],
                                  'after_sha256': hashlib.sha256(new).hexdigest(),
                                  'replacement_count': data.count(b'PROJECT_ROOT')})
            data = new
        dst.write_bytes(data)
    result = {'source_package': str(ROOT), 'staged_files': len(entries),
              'stage': str(stage), 'path_substitutions': substitutions,
              'evidence_json_modified': False}
    (stage / 'STAGING_REPORT.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print('PASS staged', len(entries), 'files at', stage, flush=True)
    if args.run:
        env = dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8', PYTHONDONTWRITEBYTECODE='1')
        subprocess.run([sys.executable, '-B', str(stage / args.run[0])] + args.run[1:],
                       cwd=stage, env=env, check=True)

if __name__ == '__main__':
    main()
