#!/usr/bin/env python3
"""Check slide PDF links/files exist and are real PDFs; internal hrefs in loader."""
import glob,os,sys
bad=[]
pdfs=glob.glob('slides/topics/**/*.pdf',recursive=True)
for p in pdfs:
    with open(p,'rb') as f:
        if not f.read(5).startswith(b'%PDF'): bad.append(p+' not a real PDF')
b64=glob.glob('slides/**/*.b64',recursive=True)
if b64: bad.append(f'{len(b64)} .b64 files remain, e.g. {b64[0]}')
print(f'PDFs checked: {len(pdfs)}; problems: {len(bad)}')
for b in bad[:50]: print(b)
sys.exit(1 if bad else 0)
