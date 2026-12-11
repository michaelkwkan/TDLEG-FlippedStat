#!/usr/bin/env python3
"""Run topic verify_*.py under assets/topics; changed-only on push/PR, all on dispatch."""
import os, subprocess, sys, glob
changed=None
if os.environ.get('GITHUB_EVENT_NAME') in ('push','pull_request'):
    base=os.environ.get('GITHUB_BASE_REF') or 'HEAD~1'
    try:
        out=subprocess.check_output(['git','diff','--name-only',base,'HEAD'],text=True)
        changed={ '/'.join(p.split('/')[:4]) for p in out.splitlines() if p.startswith('assets/topics/')}
    except Exception: changed=None
scripts=sorted(glob.glob('assets/topics/**/verify_*.py',recursive=True)+glob.glob('assets/topics/**/data/verify_*.py',recursive=True))
if changed is not None:
    scripts=[s for s in scripts if '/'.join(s.split('/')[:4]) in changed]
print(f'verify scripts to run: {len(scripts)}')
fail=0
for s in scripts:
    r=subprocess.run([sys.executable,s],capture_output=True,text=True,timeout=900)
    ok=r.returncode==0
    print(('PASS' if ok else 'FAIL'),s)
    if not ok: fail+=1; print(r.stdout[-2000:],r.stderr[-2000:])
sys.exit(1 if fail else 0)
