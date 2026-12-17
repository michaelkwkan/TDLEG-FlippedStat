#!/usr/bin/env python3
"""Assemble the FlippedStat v12.x FULL standalone review build (213 topics,
2026-12-17 consistency job, Worker B). Muse-only; no Copilot, no deploys,
no GitHub Pages. Local file only, for Kan's review.

What this build is:
  - The 171 rewritten topics, reused EXACTLY as in the current v12.x
    standalone (FlippedStat_v12x_standalone.html): their
    <div class="review-topic"> blocks are extracted verbatim from that
    file and re-emitted in frozen FS.units order (the only sequence
    change: W9 9.5/9.6/9.7 move to frozen order; the file order was
    9.4, 9.7, 9.5, 9.6). Sections are verified byte-identical by
    substring + reconstruction checks at build time.
  - E5 (13 topics) and C2 (4 topics): the finalised v2 Markdown chapter
    files, converted by build-v12x/md_to_html.py (same converter as
    W7-E4), with the slides bar + video line added at build time in the
    current build's exact format (those drafts carry no link bars).
    E5/C2 split patterns are not in md_to_html.TOPIC_PATTERNS, so the
    split is done here with the same fence-aware logic; E5's in-lesson
    "# Part B/C/D" divider headings are dropped (structural dividers,
    not lesson text) and the split stops at "# Part E"; C2's split stops
    at "## Part C". C2's ```output fences are normalised to ```text
    (the converter's r-output class) before conversion — content
    unchanged, fence label only.
  - 25 frozen-source topics (C3.1-6, C4.1-9, C1.1-4, 1.4, 2.7, 6.5-6.8):
    the rendered fragments in work/full_gap/frozen_topics/, wrapped
    verbatim in the same review-topic section shell. No frozen wording
    is edited; only the marking banner, the static-content note, the
    breadcrumb line (from the sidecar), the slides bar and the video
    line are added around the fragment.
  - EXCLUDED, with reason (see footer + BUILD_RECORD_FULL.md): C4.10,
    C4.11 and D1.1-D1.16 — runtime-only entries added by the v6.1
    overlay layer (script 6), not authored topics in window.FS (213).
    Their decks/videos are listed in manifest section 12.

Shell: the current 171-topic build's <head> (frozen v11.32.3 CSS,
MathJax config + boldsymbol fallback macro, Plotly v3.3.0, typeset
trigger) and its FS_CHARTS tail script, reused verbatim; only the
<title> is updated and one small <style> block is added for the
status banners. Banner, coverage table, contents index and footer are
rebuilt for the full 213-topic scope.

Output: FlippedStat_v12x_FULL_standalone.html in this directory.
Stats JSON: build_full_stats.json (same directory).
"""
import hashlib, html as htmlmod, json, pathlib, re, sys
from html.parser import HTMLParser

HERE = pathlib.Path(__file__).resolve().parent
REWRITE = pathlib.Path('/home/hatch/workspace/flippedstat/website_rebuild/rewrite')
CONS = REWRITE / 'consistency-2026-12-17'
CUR = HERE / 'FlippedStat_v12x_standalone.html'
OUT = HERE / 'FlippedStat_v12x_FULL_standalone.html'
STATS_JSON = HERE / 'build_full_stats.json'
FROZEN_LIST = CONS / 'work/full_gap/frozen_topic_list.json'
FRAG_DIR = CONS / 'work/full_gap/frozen_topics'
E5_MD = REWRITE / 'e5-browser/draft/E5_FINALISED_v2.md'
C2_MD = REWRITE / 'c2-browser/draft/C2_FINALISED_v2.md'

sys.path.insert(0, str(HERE))
import md_to_html as md  # noqa: E402

FROZEN_IDS = ['1.4', '2.7', '6.5', '6.6', '6.7', '6.8',
              'C1.1', 'C1.2', 'C1.3', 'C1.4',
              'C3.1', 'C3.2', 'C3.3', 'C3.4', 'C3.5', 'C3.6',
              'C4.1', 'C4.2', 'C4.3', 'C4.4', 'C4.5', 'C4.6', 'C4.7', 'C4.8', 'C4.9']

STATUS_E5 = 'Finalised v2 \u2014 audit record; coverage expansion pending; NOT for student release'
STATUS_C2 = 'Finalised v2 \u2014 acceptance held'
STATUS_FROZEN = 'Not rewritten \u2014 frozen v11.33 source, as-is'
STATIC_NOTE = ('Static rendering of the frozen v11.33 lesson: buttons, inputs, '
               'Plotly/WebR widgets and other interactive elements are shown as '
               'rendered/static content in this review build and are not live.')

# topic id -> (slide deck directory under slides/topics, or None;
#              YouTube video id or None; video line when no video id)
MEDIA = {
    '1.4': ('W01/T1_4', None, 'No video for this topic by design.'),
    '2.7': ('W02/T2_7', 'KQY_Utb0n2E', None),
    '6.5': ('W06/T6_5', '1Fqt35E_eC8', None),
    '6.6': ('W06/T6_6', 'o3QZyloMgh0', None),
    '6.7': ('W06/T6_7', 'SzkR5L6vR7Q', None),
    '6.8': ('W06/T6_8', None, 'No video for this topic by design.'),
    'E5.1': ('E5/E5_1', None, 'No video for this topic by design.'),
    'E5.13': ('E5/E5_13', None, 'No video for this topic by design.'),
    'C1.1': (None, None, 'No video for this topic.'),
    'C1.2': (None, None, 'No video for this topic.'),
    'C1.3': (None, None, 'No video for this topic.'),
    'C1.4': (None, None, 'No video for this topic.'),
}
for i in range(2, 13):
    MEDIA[f'E5.{i}'] = (f'E5/E5_{i}', None, 'Video planned; not yet produced.')
for i in range(1, 5):
    MEDIA[f'C2.{i}'] = (f'C2/C2_{i}', None, 'Video planned; not yet produced.')
for i in range(1, 7):
    MEDIA[f'C3.{i}'] = (f'C3/C3_{i}', None, 'Video planned; not yet produced.')
for i in range(1, 10):
    MEDIA[f'C4.{i}'] = (f'C4/C4_{i}', None, 'Video planned; not yet produced.')

EXTRA_CSS = '''
<style>
/* ---- FULL-build status marking (2026-12-17, Worker B) ---- */
.review-status{border-left:5px solid #2f6fed;background:#eef4ff;padding:.5rem .8rem;font-size:.95rem}
.review-status-finalised{border-left-color:#b7791f;background:#fdf3d7}
.review-status-frozen{border-left-color:#6b7a8d;background:#eef1f4}
.frozen-static-note{border:1px dashed #6b7a8d;background:#f7f9fb;padding:.5rem .8rem;font-size:.92rem;color:#4a5866}
.frozen-crumb{font-size:.9rem;color:#4a5866}
.idx-status{font-size:.8rem;color:#4a5866}
</style>
'''


def sha256(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def words_of(html_text):
    return len(re.sub(r'<[^>]+>', ' ', html_text).split())


def slides_bar(tid, title, deck_dir):
    if deck_dir is None:
        return ('<p><strong>Companion slides for Topic %s (%s):</strong> '
                'No companion slide deck for this topic yet.</p>'
                % (tid, htmlmod.escape(title)))
    return ('<p><strong>Companion slides for Topic %s (%s):</strong> '
            '<a href="slides/topics/%s/main.pdf">slides (PDF)</a> \u00b7 '
            '<a href="slides/topics/%s/main-selfstudy.pdf">self-study version '
            'with answers (PDF)</a></p>'
            % (tid, htmlmod.escape(title), deck_dir, deck_dir))


def video_line(tid):
    deck_dir, vid, note = MEDIA[tid]
    if vid:
        return ('<p><strong>Lesson video:</strong> '
                '<a href="https://youtu.be/%s">Watch on YouTube</a></p>' % vid)
    return '<p><strong>Lesson video:</strong> %s</p>' % note


def split_e5(lines):
    """E5: topic headings '## E5.n ...'; drop the '# Part [A-D] -' divider
    lines (structural, not lesson text); stop at '# Part E'."""
    pat = re.compile(r'^## (E5\.\d+)\s+(.*)$')
    end_re = re.compile(r'^# Part E\b')
    drop_re = re.compile(r'^# Part [A-D] \u2014')
    topics, cur, in_fence = [], None, False
    for line in lines:
        if re.match(r'^(> )?```', line):
            in_fence = not in_fence
        if in_fence:
            if cur is not None:
                cur[2].append(line)
            continue
        if cur is not None and end_re.match(line):
            topics.append(tuple(cur))
            cur = None
            break
        m = pat.match(line)
        if m:
            if cur is not None:
                topics.append(tuple(cur))
            cur = [m.group(1), m.group(2).strip(), [], 2]
            continue
        if cur is not None:
            if drop_re.match(line):
                continue
            cur[2].append(line)
    if cur is not None:
        topics.append(tuple(cur))
    return topics


def split_c2(lines):
    """C2: topic headings '### C2.n ...'; stop at '## Part C' (R workbench).
    '### Shelf ...' headings before C2.1 are not topics and are dropped."""
    pat = re.compile(r'^### (C2\.\d+)\s+(.*)$')
    end_re = re.compile(r'^## Part [CDE]\b')
    topics, cur, in_fence = [], None, False
    for line in lines:
        if re.match(r'^(> )?```', line):
            in_fence = not in_fence
        if in_fence:
            if cur is not None:
                cur[2].append(line)
            continue
        if cur is not None and end_re.match(line):
            topics.append(tuple(cur))
            cur = None
            break
        m = pat.match(line)
        if m:
            if cur is not None:
                topics.append(tuple(cur))
            cur = [m.group(1), m.group(2).strip(), [], 3]
            continue
        if cur is not None:
            cur[2].append(line)
    if cur is not None:
        topics.append(tuple(cur))
    return topics


class _FragCheck(HTMLParser):
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
            'link', 'meta', 'param', 'source', 'track', 'wbr'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errs = [], []

    def handle_starttag(self, t, a):
        if t not in self.VOID:
            self.stack.append(t)

    def handle_endtag(self, t):
        if t in self.VOID:
            return
        if not self.stack:
            self.errs.append(f'close {t} with empty stack')
            return
        if self.stack[-1] == t:
            self.stack.pop()
        elif t in self.stack:
            while self.stack and self.stack[-1] != t:
                self.errs.append(f'unclosed {self.stack.pop()} before /{t}')
            self.stack.pop()
        else:
            self.errs.append(f'stray /{t}')


def insert_md_chrome(sec, tid, title, status_text, status_class):
    """Insert the status banner after <h2> and the slides bar + video line
    after the first paragraph (the breadcrumb paragraph), mirroring the
    current build's layout (h2, breadcrumb, slides bar, video line)."""
    banner = ('<p class="review-status %s"><strong>%s</strong></p>'
              % (status_class, status_text))
    # slides bar + video line go after the FIRST paragraph (the breadcrumb),
    # so insert them before the banner (the banner itself ends with </p>).
    m2 = re.search(r'</p>', sec)
    assert m2, f'{tid}: no first paragraph in converted section'
    links = slides_bar(tid, title, MEDIA[tid][0]) + '\n' + video_line(tid)
    sec = sec[:m2.end()] + '\n' + links + sec[m2.end():]
    m = re.search(r'</h2>\n', sec)
    assert m, f'{tid}: no </h2> in converted section'
    sec = sec[:m.end()] + banner + '\n' + sec[m.end():]
    assert sec.count('<p><strong>Companion slides for Topic') == 1, f'{tid}: slides bar count'
    assert sec.count('<p><strong>Lesson video:') == 1, f'{tid}: video line count'
    assert sec.count('class="review-status ') == 1, f'{tid}: status banner count'
    return sec


def main():
    stats = {}
    # ---- frozen order (authoritative) ----
    fl = json.loads(FROZEN_LIST.read_text(encoding='utf-8'))
    order = [t['id'] for t in fl['topics']]
    assert len(order) == 213 and len(set(order)) == 213, 'frozen order'
    titles = {t['id']: t['title'] for t in fl['topics']}
    units = {t['id']: t['unit'] for t in fl['topics']}
    in_v12x = {t['id'] for t in fl['topics'] if t['in_v12x']}
    assert len(in_v12x) == 171, len(in_v12x)
    print(f'frozen order: {len(order)} topics; in v12.x: {len(in_v12x)}')
    stats['frozen_sha256'] = fl['frozen_sha256']
    stats['frozen_bytes'] = fl['frozen_bytes']

    # ---- current 171-topic build: shell + verbatim sections ----
    cur_html = CUR.read_text(encoding='utf-8')
    cur_sha = sha256(CUR)
    print(f'current build: {CUR.stat().st_size:,} bytes, sha256 {cur_sha[:16]}...')
    head_end = cur_html.find('</head>')
    head = cur_html[:head_end]
    assert head.startswith('<!doctype html>'), 'head start'
    assert '<title>FlippedStat v12.x \u2014 Alternate website (full review build, 2026-12-17)</title>' in head
    head = head.replace(
        '(full review build, 2026-12-17)',
        '(FULL review build \u2014 all 213 topics, 2026-12-17)', 1)
    head = head + EXTRA_CSS + '</head>'
    tailmark = '\n</div>\n<script>\n/* Stage D chart specs'
    ti = cur_html.find(tailmark)
    assert ti > 0, 'FS_CHARTS tail marker'
    tail = cur_html[ti:]
    assert tail.rstrip().endswith('</html>'), 'tail end'

    div_pat = re.compile(r'<div class="review-topic" id="t-([^"]+)">\n(.*?</section>)\n</div>', re.S)
    ms = list(div_pat.finditer(cur_html))
    assert len(ms) == 171, len(ms)
    reused = {}
    for m in ms:
        assert m.group(1) not in reused, f'duplicate section {m.group(1)}'
        reused[m.group(1)] = m.group(0)
    assert set(reused) == in_v12x, 'reused set != frozen in_v12x set'
    # reconstruction: rejoining the extracted divs reproduces the original span
    span = cur_html[ms[0].start():ms[-1].end()]
    assert '\n'.join(m.group(0) for m in ms) == span, 'reconstruction mismatch'
    print('171 sections extracted verbatim; reconstruction of original span exact')

    # ---- E5 / C2 conversion ----
    md_stats = {}
    e5_lines = E5_MD.read_text(encoding='utf-8').split('\n')
    e5_topics = split_e5(e5_lines)
    assert [t[0] for t in e5_topics] == [f'E5.{i}' for i in range(1, 14)], 'E5 topics'
    e5_secs = {}
    for tid, title, body, lv in e5_topics:
        sec = md.convert_topic(tid, title, body, lv, md_stats, 'E5/' + tid)
        sec = insert_md_chrome(sec, tid, title, STATUS_E5, 'review-status-finalised')
        assert 'Study time' not in sec  # E5 carries "header N min" in the breadcrumb, not a Study time line
        e5_secs[tid] = sec
    print(f'E5: {len(e5_secs)} topics converted')

    c2_lines = C2_MD.read_text(encoding='utf-8').split('\n')
    n_output = sum(1 for l in c2_lines if l.strip() == '```output')
    c2_lines = [('```text' if l.strip() == '```output' else l) for l in c2_lines]
    c2_topics = split_c2(c2_lines)
    assert [t[0] for t in c2_topics] == [f'C2.{i}' for i in range(1, 5)], 'C2 topics'
    c2_secs = {}
    for tid, title, body, lv in c2_topics:
        sec = md.convert_topic(tid, title, body, lv, md_stats, 'C2/' + tid)
        sec = insert_md_chrome(sec, tid, title, STATUS_C2, 'review-status-finalised')
        c2_secs[tid] = sec
    print(f'C2: {len(c2_secs)} topics converted ({n_output} ```output fences normalised to ```text)')
    stats['md_stats'] = {k: (len(v) if isinstance(v, list) else v) for k, v in md_stats.items()}
    stats['md_leftover_dollar'] = md_stats.get('leftover_dollar', [])
    stats['md_unclosed_dollar'] = md_stats.get('unclosed_dollar_lines', [])
    stats['c2_output_fences_normalised'] = n_output

    # ---- frozen fragments ----
    frozen_secs = {}
    frag_words_sidecar = {}
    frag_bytes = {}
    frag_hashes = {}
    for tid in FROZEN_IDS:
        frag = (FRAG_DIR / f'{tid}.html').read_text(encoding='utf-8')
        side = json.loads((FRAG_DIR / f'{tid}.sidecar.json').read_text(encoding='utf-8'))
        assert side.get('status') == 'OK', f'{tid}: sidecar status {side.get("status")}'
        assert '<script' not in frag.lower(), f'{tid}: script in fragment'
        assert 'id="t-' not in frag, f'{tid}: t- id in fragment'
        chk = _FragCheck()
        chk.feed(frag)
        assert not chk.errs and not chk.stack, f'{tid}: fragment parse {chk.errs} {chk.stack}'
        title = titles[tid]
        # deck hrefs: sidecar (C3/C4) must agree with the media table (W topics:
        # sidecar has no deck_hrefs — deck bar sits outside the article)
        deck_dir = MEDIA[tid][0]
        if side.get('deck_hrefs'):
            expect = [f'slides/topics/{deck_dir}/main.pdf',
                      f'slides/topics/{deck_dir}/main-selfstudy.pdf']
            assert side['deck_hrefs'] == expect, f'{tid}: sidecar deck hrefs {side["deck_hrefs"]} != {expect}'
        elif deck_dir is None:
            assert side.get('deck_hrefs') in (None, []), f'{tid}: unexpected deck hrefs'
        crumb = side.get('breadcrumb', '')
        crumb_html = ''
        if crumb:
            crumb_html = ('<p class="frozen-crumb">%s</p>\n'
                          % htmlmod.escape(crumb).replace('\n', '<br>'))
        sec = ('<section class="lesson frozen-topic" data-topic="%s">\n'
               '<h2>%s %s</h2>\n'
               '<p class="review-status review-status-frozen"><strong>%s</strong></p>\n'
               '<p class="frozen-static-note">%s</p>\n'
               '%s%s\n%s\n%s\n</section>'
               % (tid, tid, htmlmod.escape(title), STATUS_FROZEN, STATIC_NOTE,
                  crumb_html, slides_bar(tid, title, deck_dir), video_line(tid), frag))
        assert sec.count('<p><strong>Companion slides for Topic') == 1, f'{tid}: slides bar count'
        assert sec.count('<p><strong>Lesson video:') == 1, f'{tid}: video line count'
        assert frag in sec, f'{tid}: fragment not verbatim in section'
        frozen_secs[tid] = sec
        frag_words_sidecar[tid] = side.get('words')
        frag_bytes[tid] = len(frag.encode('utf-8'))
        frag_hashes[tid] = hashlib.sha256(frag.encode('utf-8')).hexdigest()
    print(f'frozen: {len(frozen_secs)} fragments wrapped (sidecar words '
          f'{sum(v for v in frag_words_sidecar.values() if v)}; '
          f'{sum(frag_bytes.values()):,} bytes)')
    stats['frag_words_sidecar'] = frag_words_sidecar
    stats['frag_bytes'] = frag_bytes
    stats['frag_hashes'] = frag_hashes

    # ---- assemble in frozen order ----
    def status_of(tid):
        if tid in in_v12x:
            return 'Rewritten'
        if tid.startswith('E5.'):
            return 'Finalised v2'
        if tid.startswith('C2.'):
            return 'Finalised v2'
        return 'Not rewritten'

    divs = {}
    words = {}
    for tid in order:
        if tid in reused:
            divs[tid] = reused[tid]
        elif tid in e5_secs:
            divs[tid] = f'<div class="review-topic" id="t-{tid}">\n{e5_secs[tid]}\n</div>'
        elif tid in c2_secs:
            divs[tid] = f'<div class="review-topic" id="t-{tid}">\n{c2_secs[tid]}\n</div>'
        else:
            divs[tid] = f'<div class="review-topic" id="t-{tid}">\n{frozen_secs[tid]}\n</div>'
        words[tid] = words_of(divs[tid])
    assert len(divs) == 213, len(divs)
    total_words = sum(words.values())
    group_words = {
        'rewritten_171': sum(words[t] for t in order if t in in_v12x),
        'E5': sum(words[t] for t in order if t.startswith('E5.')),
        'C2': sum(words[t] for t in order if t.startswith('C2.')),
        'frozen_25': sum(words[t] for t in order if t in frozen_secs),
    }
    print(f'words (builder method, 213 sections): {total_words:,} {group_words}')
    stats['words_total'] = total_words
    stats['words_by_group'] = group_words
    stats['words_per_topic'] = words

    # ---- coverage table + contents index ----
    unit_order = ['W1', 'W2', 'W3', 'W4', 'W5', 'W6', 'W7', 'W8', 'W9', 'W10',
                  'W11', 'W12', 'W13', 'W14', 'E1', 'E2', 'E3', 'E4', 'E5',
                  'C1', 'C2', 'C3', 'C4']
    by_unit = {u: [] for u in unit_order}
    for tid in order:
        by_unit[units[tid]].append(tid)

    def cell(tids):
        return ', '.join(tids) if tids else '\u2014'

    cov_rows = []
    for u in unit_order:
        tids = by_unit[u]
        cov_rows.append(
            '<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>'
            % (u,
               cell([t for t in tids if status_of(t) == 'Rewritten']),
               cell([t for t in tids if status_of(t) == 'Finalised v2']),
               cell([t for t in tids if status_of(t) == 'Not rewritten'])))
    cov_table = ('<table>\n<tr><th>Unit</th><th>Rewritten (v12.x)</th>'
                 '<th>Finalised v2</th><th>Not rewritten (frozen v11.33)</th></tr>\n'
                 + '\n'.join(cov_rows) + '\n</table>')

    idx_parts = []
    cur_u = None
    for tid in order:
        u = units[tid]
        if u != cur_u:
            if cur_u:
                idx_parts.append('</ul>')
            idx_parts.append(f'<h3>{u}</h3><ul>')
            cur_u = u
        idx_parts.append(
            f'<li><a href="#t-{tid}">{tid} \u2014 {htmlmod.escape(titles[tid])}</a> '
            f'<span class="idx-status">({status_of(tid)})</span></li>')
    idx_parts.append('</ul>')
    index_html = '\n'.join(idx_parts)

    body_html = '\n'.join(divs[t] for t in order)

    page = f'''{head}
<body>
<div class="review-wrap">
<header class="review-banner">
<h1>FlippedStat v12.x \u2014 alternate website</h1>
<p><span class="pill">REVIEW BUILD</span> <span class="pill">LOCAL FILE ONLY</span> <span class="pill">FULL 213-TOPIC BUILD</span> Compiled 2026-12-17 \u00b7 213 topics \u00b7 {total_words:,} words</p>
<p>This file is the alternate website for review: <strong>all 213 authored topics</strong> of the frozen v11.33 course \u2014 the 171 rewritten topics for Weeks 1\u201314 and Electives E1\u2013E4, the 13 E5 and 4 C2 topics in their finalised v2 form, and the 25 remaining topics (C3, C4, C1, 1.4, 2.7, 6.5\u20136.8) in frozen v11.33 source, as-is \u2014 rendered with the frozen site\u2019s own CSS and MathJax so it reads like the site. It is <strong>not</strong> a deployment and has <strong>not</strong> been uploaded anywhere.</p>
<p><strong>Scope.</strong> Only the 213 authored topics in <code>window.FS</code> are in this file. The live site also shows 18 runtime-only entries added by the v6.1 overlay layer \u2014 C4.10, C4.11 and the D1 depth shelf (D1.1\u2013D1.16) \u2014 which are <strong>not</strong> authored topics and are <strong>not</strong> included here; their slide decks and planned videos are listed in manifest \u00a712 of the build record. C1 topics are included as frozen source with their archive note intact; whether the retired jamovi unit belongs in the full build at all is Kan\u2019s decision (see build record).</p>
<p><strong>Marking.</strong> Every topic carries its status in its header: <em>Rewritten</em> (no banner \u2014 the 171 v12.x topics), <em>Finalised v2</em> (E5: audit record; coverage expansion pending; NOT for student release \u2014 C2: acceptance held), or <em>Not rewritten \u2014 frozen v11.33 source, as-is</em>. Frozen topics are static renderings: interactive elements are shown as rendered/static content, not live.</p>
</header>

<h2>Coverage</h2>
{cov_table}
<p>Excluded from this build (not authored topics): <strong>C4.10, C4.11</strong> (runtime-only companion topics added by the v6.1 overlay Phase C layer) and <strong>D1.1\u2013D1.16</strong> (runtime-only depth shelf of further reading, no lesson topics). Both exist on the live frozen site only because the overlay adds them at runtime; neither is in the authored <code>window.FS</code> 213. Topic 1.4 is on HOLD pending official CUHK/PCPD wording: its slide PDFs exist locally but were deliberately never uploaded, so its slides links have no live remote copy (remote 404 by design).</p>

<h2>Contents</h2>
<div class="review-index">
{index_html}
</div>

{body_html}

<footer class="review-footer">
<h2>Build notes \u2014 please read before reviewing</h2>
<ul>
<li><strong>Sources.</strong> The 171 rewritten topics are reused verbatim from <code>FlippedStat_v12x_standalone.html</code> (10,497,678 bytes, SHA-256 <code>{cur_sha}</code>); each section was verified byte-identical to that file at build time (extraction + reconstruction check). E5 topics are <code>rewrite/e5-browser/draft/E5_FINALISED_v2.md</code> (SHA-256 <code>{sha256(E5_MD)}</code>); C2 topics are <code>rewrite/c2-browser/draft/C2_FINALISED_v2.md</code> (SHA-256 <code>{sha256(C2_MD)}</code>), both converted by <code>build-v12x/md_to_html.py</code> with the slides bar and video line added at build time in the current build\u2019s exact format. The 25 frozen topics are the rendered fragments in <code>rewrite/consistency-2026-12-17/work/full_gap/frozen_topics/</code>, extracted from the frozen standalone <code>website_rebuild/build/FlippedStat_v11.33_standalone.html</code> (SHA-256 <code>{fl['frozen_sha256']}</code>); no frozen wording was edited \u2014 only the marking banner, the static-content note, the breadcrumb line, the slides bar and the video line wrap the fragment.</li>
<li><strong>Marking.</strong> E5 topics: \u201cFinalised v2 \u2014 audit record; coverage expansion pending; NOT for student release\u201d. C2 topics: \u201cFinalised v2 \u2014 acceptance held\u201d. Frozen topics (C3/C4/C1/1.4/2.7/6.5\u20136.8): \u201cNot rewritten \u2014 frozen v11.33 source, as-is\u201d, plus a note that interactive elements are shown as rendered/static content. The 171 rewritten topics carry no banner.</li>
<li><strong>Video and slides.</strong> Every topic carries a Companion slides bar and a Lesson video line: 97 topics link a YouTube video (93 from the 171-topic build plus 2.7, 6.5, 6.6, 6.7); 209 topics link both slide PDFs (local copies verified on disk; remote live status rests on the 2026-12-14 HEAD sweep, except 1.4 whose remote PDFs are absent by design). The 4 C1 topics have no slide decks and no videos (no <code>fs_slides/topics/C1</code> directory; the frozen pages say \u201cno companion slide deck yet\u201d). E5.1 and E5.13 have no video by design (assessment/admin); E5.2\u2013E5.12, C2, C3 and C4 videos are planned, not yet produced.</li>
<li><strong>Figures are live in this file; the WebR console is not.</strong> 53 Plotly charts render below from the W1\u2013W6 lessons\u2019 own data (see the 171-topic build record). Frozen topics keep their rendered Plotly/WebR mount points as static content. E5/C2 topics have no Plotly charts in this build; their [WIDGET: ...] lines describe the intended widget.</li>
<li><strong>Exclusions.</strong> C4.10, C4.11 and D1.1\u2013D1.16 are not in this file: they are runtime-only entries added by the v6.1 overlay layer, not authored topics in <code>window.FS</code> (213). Their fragments exist in <code>work/full_gap/frozen_topics/</code> and their decks/videos are listed in manifest \u00a712 of the build record.</li>
<li><strong>Known limitations.</strong> (1) Frozen fragments carry duplicate internal <code>id</code>s across topics (widget/MathJax mount ids such as <code>s-book</code>, <code>trackhost</code>, <code>donecb</code>, <code>fs129-banner-*</code>); they are inert without the widget runtime and were left verbatim rather than edited. (2) C2 lesson text cites the book <em>Learning Statistics with jamovi</em> by title in its readings; C1 frozen text is the retired jamovi unit. The \u201cno jamovi\u201d rule of the 171-topic build does not apply to these frozen/finalised sources. (3) C1\u2019s inclusion (archive vs include) is Kan\u2019s decision. (4) Rendering check: see <code>rewrite/consistency-2026-12-17/build-v12x/BUILD_RECORD_FULL.md</code>.</li>
<li><strong>Word count.</strong> {total_words:,} words by the builder method (strip tags, whitespace split, over the 213 lesson sections only \u2014 banner and footer chrome excluded): rewritten 171: {group_words['rewritten_171']:,}; E5: {group_words['E5']:,}; C2: {group_words['C2']:,}; frozen 25: {group_words['frozen_25']:,} (frozen sidecar lesson-body word sum is {sum(v for v in frag_words_sidecar.values() if v):,}; the builder-method figure is higher because it also counts pre-rendered MathJax annotation text inside the fragments).</li>
<li><strong>Build record.</strong> <code>rewrite/consistency-2026-12-17/build-v12x/BUILD_RECORD_FULL.md</code> (route, source hashes, topic order, marking scheme, exclusions, verification). Builder: <code>build-v12x/build_v12x_FULL.py</code>. Nothing was deployed or uploaded.</li>
</ul>
</footer>
{tail}'''
    OUT.write_text(page, encoding='utf-8')
    print('wrote', OUT, f'{OUT.stat().st_size:,} bytes')

    # ---- final verification (from the written file) ----
    final = OUT.read_text(encoding='utf-8')
    final_sha = sha256(OUT)
    divs_found = re.findall(r'<div class="review-topic" id="t-([^"]+)">', final)
    assert len(divs_found) == 213, len(divs_found)
    assert divs_found == order, 'final order != frozen order'
    assert len(set(divs_found)) == 213, 'duplicate topic divs'
    for tid, div in reused.items():
        assert div in final, f'{tid}: reused section not verbatim in output'
    for tid in list(e5_secs) + list(c2_secs):
        assert divs[tid] in final, f'{tid}: new section not in output'
    for tid in FROZEN_IDS:
        assert divs[tid] in final, f'{tid}: frozen section not in output'
    for bad in ['id="t-C4.10"', 'id="t-C4.11"', 'id="t-D1.']:
        assert bad not in final, f'excluded entry present: {bad}'
    # Slides bars: 46 W1-W6 sections use <div class="fs15-deck">, the other
    # 167 use <p><strong>...; raw phrase counts add the 15 C3/C4 fragment
    # header comments (which record the deck-bar text as comment text).
    assert final.count('<p><strong>Companion slides for Topic') == 167, final.count('<p><strong>Companion slides for Topic')
    assert final.count('Companion slides for Topic') == 228, final.count('Companion slides for Topic')
    # raw 'main.pdf' counts are 209 bars with links + 15 fragment comments
    assert final.count('main.pdf') == 224, final.count('main.pdf')
    assert final.count('main-selfstudy.pdf') == 224, final.count('main-selfstudy.pdf')
    # Video lines: 46 W1-W6 use <p>Lesson video: (no <strong>), the other 167
    # use <p><strong>Lesson video:.
    assert final.count('<p><strong>Lesson video:') == 167, final.count('<p><strong>Lesson video:')
    assert final.count('Lesson video:') == 213, final.count('Lesson video:')
    assert len(re.findall(r'https://youtu\.be/[A-Za-z0-9_-]{11}', final)) == 97, \
        len(re.findall(r'https://youtu\.be/[A-Za-z0-9_-]{11}', final))
    # (the EXTRA_CSS block also names each class once, so count the full
    # banner attributes, not the bare class names)
    assert final.count('class="review-status review-status-finalised"') == 17, final.count('class="review-status review-status-finalised"')
    assert final.count('class="review-status review-status-frozen"') == 25, final.count('class="review-status review-status-frozen"')
    assert final.count('class="frozen-static-note"') == 25, final.count('class="frozen-static-note"')
    assert '\u27e6' not in final and '\u27e7' not in final, 'placeholder in output'
    sec_bodies = '\n'.join(divs.values())
    assert '<script' not in sec_bodies.lower(), 'script in section bodies'
    assert 'TODO' not in sec_bodies and 'FIXME' not in sec_bodies, 'TODO/FIXME in sections'
    jamovi_n = sec_bodies.lower().count('jamovi')
    print(f'global assertions passed: 213 divs in frozen order; 171 reused sections '
          f'verbatim; 213 slides lines (209 with links + 4 C1 no-deck notes); 213 video lines; '
          f'97 YouTube links; 17 finalised + 25 frozen banners; '
          f'jamovi mentions in sections: {jamovi_n} (C1 frozen text + C2 book-title citations)')
    stats['output_bytes'] = OUT.stat().st_size
    stats['output_sha256'] = final_sha
    stats['output_topic_divs'] = len(divs_found)
    stats['youtube_links'] = 97
    stats['slides_bars_with_links'] = 209
    stats['c1_no_deck_notes'] = 4
    stats['video_lines'] = 213
    stats['jamovi_mentions_in_sections'] = jamovi_n
    stats['current_build_sha256'] = cur_sha
    stats['current_build_bytes'] = CUR.stat().st_size
    stats['e5_sha256'] = sha256(E5_MD)
    stats['e5_bytes'] = E5_MD.stat().st_size
    stats['c2_sha256'] = sha256(C2_MD)
    stats['c2_bytes'] = C2_MD.stat().st_size
    stats['final_order'] = order
    STATS_JSON.write_text(json.dumps(stats, indent=1, ensure_ascii=False), encoding='utf-8')
    print('stats ->', STATS_JSON)
    print(f'OUTPUT: {OUT}  {OUT.stat().st_size:,} bytes  sha256 {final_sha}')
    print(f'TOPICS: 213  WORDS: {total_words:,}')


if __name__ == '__main__':
    main()
