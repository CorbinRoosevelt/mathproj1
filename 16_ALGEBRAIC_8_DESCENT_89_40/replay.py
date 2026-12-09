#!/usr/bin/env python3
"""Canonical local replay for the stored exact (89,40) descent/torsion certificate.

This stages the two exact public-Magma inputs and their saved response transcripts,
recomputes the Sage torsion certificate, and reruns the transcript-binding/rank-formula
checker.  To regenerate the Magma transcripts themselves, submit the two retained .m
files to Magma 2.29-10 and compare against the retained .txt/.xml outputs.
"""
from pathlib import Path
import argparse, json, shutil, subprocess, sys, tempfile
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
PRIMARY=ROOT/'00_COMMON'/'artifacts'/'final120'/'evidence'/'work'/'v1'/'solo_grh_two_hours_20260910'
CLEAN=ROOT/'00_COMMON'/'artifacts'/'final120'/'evidence'/'work'/'solo_grh_clean_20260910_v1'/'work'/'v1'/'solo_grh_two_hours_20260910'
NAMES=['audit_89_torsion.py','verify_magma89.py']
for stem in ('magma_audit89_zero','magma_audit89_other'):
    NAMES += [stem+'.m',stem+'.xml',stem+'.txt',stem+'.submission.json']
for n in NAMES:
    p=PRIMARY/n
    if not p.is_file(): raise SystemExit('missing required file: '+str(p))
for n in ('audit_89_torsion.json','verify_magma89.json'):
    p=CLEAN/n
    if not p.is_file(): raise SystemExit('missing retained reference certificate: '+str(p))
ap=argparse.ArgumentParser(); ap.add_argument('--sage',default='sage'); ap.add_argument('--check-only',action='store_true'); a=ap.parse_args()
if a.check_only:
    print('PASS (89,40) replay dependencies and retained reference certificates'); raise SystemExit(0)
if shutil.which(a.sage) is None: raise SystemExit('SageMath executable not found: '+a.sage)
with tempfile.TemporaryDirectory(prefix='pc89_40_') as td:
    T=Path(td)
    for n in NAMES: shutil.copy2(PRIMARY/n,T/n)
    subprocess.run([a.sage,'-python',str(T/'audit_89_torsion.py')],cwd=T,check=True)
    subprocess.run([sys.executable,str(T/'verify_magma89.py')],cwd=T,check=True)
    for n in ('audit_89_torsion.json','verify_magma89.json'):
        got=json.loads((T/n).read_text()); ref=json.loads((CLEAN/n).read_text())
        if got!=ref: raise SystemExit('replayed certificate differs from retained reference: '+n)
    print('PASS exact (89,40) local replay matches retained certificates')
