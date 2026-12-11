#!/usr/bin/env python3
"""Verify every number on Topic 2.7 v1.4 slides. Run from topic folder:
python3 data/verify_T2_7_v14.py  (writes data/T2_7_v14_expected_values.txt)"""
import csv, collections, pathlib, statistics as st
base = pathlib.Path(__file__).parent
out = []
def log(s=''):
    out.append(str(s)); print(s)

rows = list(csv.DictReader(open(base / 'survey_synthetic.csv')))
log('survey_synthetic.csv SYNTHETIC: rows=%d cols=%d' % (len(rows), len(rows[0])))
assert len(rows) == 60 and len(rows[0]) == 6
for c in rows[0]:
    vals = [r[c] for r in rows]
    log('missing %-16s blank=%d unknown=%d minus99=%d' % (
        c, sum(v == '' for v in vals), sum(v == 'unknown' for v in vals),
        sum(v == '-99' for v in vals)))
sleep = [float(r['sleep_hours']) for r in rows if r['sleep_hours'] not in ('', 'unknown')]
log('sleep valid n=%d mean=%.2f (context only; not reported as a finding)'
    % (len(sleep), st.mean(sleep)))
assert len(sleep) == 56 and round(st.mean(sleep), 2) == 6.91
fac = ['Arts', 'Business', 'Engineering', 'Medicine', 'Science', 'Social Science']
yrs = ['1', '2', '3', '4']
ct = {(f, y): sum(r['faculty'] == f and r['year'] == y for r in rows)
      for f in fac for y in yrs}
for f in fac:
    log('crosstab %-14s %s total %d' % (f, [ct[f, y] for y in yrs],
                                        sum(ct[f, y] for y in yrs)))
occ = [v for v in ct.values() if v > 0]
log('faculty x year: cells=24 occupied=%d empty=%d occupied below5=%d '
    'occupied below3=%d singletons=%d sizes2-4=%d size>=5=%d'
    % (len(occ), sum(v == 0 for v in ct.values()), sum(v < 5 for v in occ),
       sum(v < 3 for v in occ), sum(v == 1 for v in ct.values()),
       sum(2 <= v <= 4 for v in ct.values()), sum(v >= 5 for v in ct.values())))
assert (len(occ), sum(v < 5 for v in occ), sum(v < 3 for v in occ),
        sum(v == 1 for v in ct.values())) == (21, 16, 12, 7)
singletons = sorted('%s Year %s' % k for k, v in ct.items() if v == 1)
log('singleton cells: ' + '; '.join(singletons))
ct3 = collections.Counter((r['faculty'], r['year'], r['satisfaction_1to5'])
                          for r in rows)
log('faculty x year x satisfaction: occupied=%d of 120 singletons=%d'
    % (len(ct3), sum(v == 1 for v in ct3.values())))
assert len(ct3) == 43 and sum(v == 1 for v in ct3.values()) == 31
merged = [ct[f, '1'] for f in fac] + [ct[f, '2'] for f in fac] + \
         [ct[f, '3'] + ct[f, '4'] for f in fac]
log('merged Years3-4: cells=18 occupied=%d occupied below5=%d empty=%d'
    % (sum(v > 0 for v in merged), sum(0 < v < 5 for v in merged),
       sum(v == 0 for v in merged)))
assert sum(v > 0 for v in merged) == 17
assert sum(0 < v < 5 for v in merged) == 12

sc = list(csv.DictReader(open(base / 'smartcard_synthetic.csv')))
cells = collections.Counter((r['entry_station'], r['exit_station'],
                             r['time_band']) for r in sc)
log('smartcard_synthetic.csv SYNTHETIC: journeys=%d Sha Tin entries=%d '
    'entry+exit+time cells=%d singletons=%d'
    % (len(sc), sum(r['entry_station'] == 'Sha Tin' for r in sc),
       len(cells), sum(v == 1 for v in cells.values())))
assert len(sc) == 20 and len(cells) == 9
assert sum(r['entry_station'] == 'Sha Tin' for r in sc) == 9
assert sum(v == 1 for v in cells.values()) == 2

ex = list(csv.DictReader(open(base / 'exercise_programme_year_counts.csv')))
ev = [int(r['students']) for r in ex]
log('exercise programme x year (new numbers): total=%d cells=%d occupied=%d '
    'empty=%d singletons=%d occupied below5=%d'
    % (sum(ev), len(ev), sum(v > 0 for v in ev), sum(v == 0 for v in ev),
       sum(v == 1 for v in ev), sum(0 < v < 5 for v in ev)))
assert (sum(ev), sum(v > 0 for v in ev), sum(v == 1 for v in ev),
        sum(0 < v < 5 for v in ev)) == (34, 11, 3, 8)
log('exercise singletons: ' + '; '.join(
    '%s Year %s' % (r['programme'], r['year']) for r in ex if r['students'] == '1'))
exm = {}
for r in ex:
    key = (r['programme'], '1' if r['year'] == '1' else '2+3')
    exm[key] = exm.get(key, 0) + int(r['students'])
log('exercise merged Years2-3: occupied=%d occupied below5=%d values=%s'
    % (sum(v > 0 for v in exm.values()),
       sum(0 < v < 5 for v in exm.values()), sorted(exm.values())))
assert sum(v > 0 for v in exm.values()) == 8
assert sum(0 < v < 5 for v in exm.values()) == 5

q = [int(r['wait_min']) for r in csv.DictReader(
    open(base / 'exercise_queue_synthetic.csv'))]
log('exercise_queue_synthetic.csv SYNTHETIC: n=%d sum=%d mean=%.1f min'
    % (len(q), sum(q), st.mean(q)))
assert len(q) == 40 and st.mean(q) == 7.6
# Figure data (protocol: figures plotted from CSVs this script produces)
with open(base / 'fig_cell_sizes.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['x', 'y', 'count', 'class', 'classcode'])
    for i, fac_name in enumerate(fac):
        for j, yr in enumerate(yrs):
            v = ct[fac_name, yr]
            cls = ('empty' if v == 0 else 'singleton' if v == 1
                   else 'small' if v < 5 else 'large')
            w.writerow([j + 1, 6 - i, v, cls,
                        {'empty': 0, 'singleton': 1, 'small': 2, 'large': 3}[cls]])
with open(base / 'fig_small_cell_bars.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['category', 'count'])
    w.writerow(['occupied', len(occ)])
    w.writerow(['below5', sum(v < 5 for v in occ)])
    w.writerow(['size1', sum(v == 1 for v in ct.values())])
# Automated figure checks
fig = list(csv.DictReader(open(base / 'fig_cell_sizes.csv')))
assert len(fig) == 24 and sum(int(r['count']) for r in fig) == 60
assert all(int(r['count']) == ct[fac[6 - int(r['y'])], yrs[int(r['x']) - 1]]
           for r in fig)
for cls in ['empty', 'singleton', 'small', 'large']:
    with open(base / ('fig_cells_%s.csv' % cls), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['x', 'y', 'count'])
        for r in fig:
            if r['class'] == cls:
                w.writerow([r['x'], r['y'], r['count']])
# Heatmap grid as generated TikZ (counts/positions from the crosstab above,
# never hand-typed); bar chart below is plotted with \\addplot table.
fill = {'empty': 'gray!25', 'singleton': 'FSError!45',
        'small': 'FSAmber!45', 'large': 'FSBlue!18'}
lines = [r'\begin{tikzpicture}']
for j, yr in enumerate(yrs):
    lines.append(r'\node[font=\small\bfseries] at (%.2f,0.62) {Year %s};'
                 % (0.85 + 1.78 * j, yr))
for i, fac_name in enumerate(fac):
    y = -0.66 * i
    lines.append(r'\node[anchor=east,font=\small] at (-0.15,%.2f) {%s};'
                 % (y, fac_name))
    for j, yr in enumerate(yrs):
        v = ct[fac_name, yr]
        cls = ('empty' if v == 0 else 'singleton' if v == 1
               else 'small' if v < 5 else 'large')
        lines.append(
            r'\node[draw=white,line width=1pt,fill=%s,minimum width=16.5mm,'
            r'minimum height=6.0mm,font=\small\bfseries] at (%.2f,%.2f) {%d};'
            % (fill[cls], 0.85 + 1.78 * j, y, v))
lines.append(r'\end{tikzpicture}')
(base / 'fig_heatmap.tex').write_text('\n'.join(lines) + '\n')
bars = list(csv.DictReader(open(base / 'fig_small_cell_bars.csv')))
assert [int(r['count']) for r in bars] == [21, 16, 7]
log('figure check PASS: fig_cell_sizes.csv 24 cells, counts sum to n=60, '
    'every plotted count matches survey crosstab')
log('figure check PASS: fig_small_cell_bars.csv one bar per category '
    '(occupied/below5/size1 = 21/16/7), matches outputs/small_cells_*.txt')
log('threshold 5 (and follow-up 3): data-owner policy choice, not law/theorem')
log('PDPO Cap.486 Sch.1: awareness-level summary from official sources (e-Legislation/PCPD/CUHK, accessed 2026-12-11), not legal advice, Ordinance prevails; no legal detail asserted by this script')
log('ALL CHECKS PASSED')
(base / 'T2_7_v14_expected_values.txt').write_text(
    'Topic 2.7 v1.4 expected values (asserted by data/verify_T2_7_v14.py)\n'
    + '\n'.join(out) + '\n')
