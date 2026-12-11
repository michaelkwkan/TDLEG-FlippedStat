#!/usr/bin/env python3
"""Check slide PDFs are real PDFs. Orphaned .b64 with a real PDF beside it = warning (bulk delete unavailable); .b64 without PDF = failure."""
import glob,os,sys
bad=[];warn=[]
pdfs=glob.glob('slides/topics/**/*.pdf',recursive=True)
for p in pdfs:
    with open(p,'rb') as f:
        if not f.read(5).startswith(b'%PDF'): bad.append(p+' not a real PDF')
for b in glob.glob('slides/**/*.b64',recursive=True):
    if os.path.exists(b[:-4]): warn.append(b)
    else: bad.append(b+' has no real PDF beside it')
print(f'PDFs checked: {len(pdfs)}; problems: {len(bad)}; orphaned .b64 warnings: {len(warn)}')
for b in bad[:50]: print(b)
if warn: print(f'WARNING: {len(warn)} orphaned .b64 files remain (real PDFs present, unlinked), e.g. {warn[0]}')
sys.exit(1 if bad else 0)
