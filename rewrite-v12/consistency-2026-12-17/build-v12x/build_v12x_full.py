#!/usr/bin/env python3
"""Assemble the FlippedStat v12.x full standalone review build (Phase 5,
2026-12-17 consistency job): all 171 in-scope topics (46 W1-W6 + 125
W7-W14/E1-E4) in one self-contained, offline-capable HTML file.

Build route (see BUILD_RECORD.md):
  - W1-W6 sections: reused from the official builder
    rewrite/compiled/build_v12x_46topics.py (imported as a module) — same
    sources, same chart injection from compiled/charts.json, same frozen
    v11.32.3 CSS/MathJax/Plotly extraction. The 46 produced sections are
    verified byte-identical to the verified compiled review file before
    assembly.
  - W7-W14 / E1-E4 sections: the 12 Markdown chapter files, converted by
    build-v12x/md_to_html.py (no existing route: no markdown library or
    pandoc on the VM; the files' ::: fences, <details> blocks and $ math
    need the frozen site's classes and MathJax delimiters anyway).
  - Shell: the 46-topic review build's shell (banner, coverage table,
    contents index, review-topic divs, footer, FS_CHARTS script, MathJax
    trigger), extended to the full unit list. The frozen v11.33 standalone
    is a JS-driven SPA whose lesson text lives in JS data layers; it was
    studied and deliberately NOT reused — the static-section review-build
    architecture is the established v12.x route, and the section/topic
    structure + anchor navigation is preserved for direct comparison.

Only Part A lesson text is built in. Chapter front matter, Part 0, Part B
(word counts), Part C/D/E (verification / execution / open items) and the
W7/W8 change-notes appendices stay in the workspace files, exactly as the
46-topic builder strips change notes.

Output: FlippedStat_v12x_standalone.html in this directory. Local file only;
never uploaded, never deployed.
"""
import argparse, html as htmlmod, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
REWRITE = pathlib.Path('/home/hatch/workspace/flippedstat/website_rebuild/rewrite')
COMPILED = REWRITE / 'compiled'
OUT = HERE / 'FlippedStat_v12x_standalone.html'

sys.path.insert(0, str(COMPILED))
import build_v12x_46topics as b46  # noqa: E402
import md_to_html as md  # noqa: E402

MD_FILES = [
    ('W7', REWRITE / 'w7-browser/draft/W7_CORRECTED_v3.md', 10),
    ('W8', REWRITE / 'w8-browser/draft/W8_v3.md', 9),
    ('W9', REWRITE / 'w9-browser/draft/W9_FINALISED_v4.md', 7),
    ('W10', REWRITE / 'w10-browser/draft/W10_FINALISED_v2.md', 8),
    ('W11', REWRITE / 'w11-browser/draft/W11_FINALISED_v2.md', 8),
    ('W12', REWRITE / 'w12-browser/draft/W12_FINALISED_v2.md', 8),
    ('W13', REWRITE / 'w13-browser/draft/W13_FINALISED_v2.md', 7),
    ('W14', REWRITE / 'w14-browser/draft/W14_FINALISED_v2.md', 6),
    ('E1', REWRITE / 'e1-browser/draft/E1_FINALISED_v2.md', 16),
    ('E2', REWRITE / 'e2-browser/draft/E2_FINALISED_v2.md', 15),
    ('E3', REWRITE / 'e3-browser/draft/E3_FINALISED_v2.md', 17),
    ('E4', REWRITE / 'e4-browser/draft/E4_FINALISED_v2.md', 14),
]

# (unit label, included, excluded HOLD, not yet rewritten / out of scope)
UNITS = [
    ('W1', ['1.1', '1.2', '1.3', '1.5', '1.6', '1.7', '1.8', '1.9'], ['1.4 (HOLD)'], []),
    ('W2', ['2.1', '2.2', '2.3', '2.4', '2.5', '2.6', '2.8'], ['2.7 (HOLD)'], []),
    ('W3', ['3.1', '3.2', '3.3', '3.4', '3.5', '3.6', '3.7', '3.8'], [], []),
    ('W4', ['4.1', '4.2', '4.3', '4.4', '4.5', '4.6', '4.7', '4.8', '4.9'], [], []),
    ('W5', ['5.1', '5.2', '5.3', '5.4', '5.5', '5.6', '5.7', '5.8', '5.9', '5.10'], [], []),
    ('W6', ['6.1', '6.2', '6.3', '6.4'], [], ['6.5', '6.6', '6.7', '6.8']),
    ('W7', ['7.1', '7.2', '7.3', '7.4', '7.5', '7.6', '7.7', '7.8', '7.9', '7.10'], [], []),
    ('W8', ['8.1', '8.2', '8.3', '8.4', '8.5', '8.6', '8.7', '8.8', '8.9'], [], []),
    ('W9', ['9.1', '9.2', '9.3', '9.4', '9.5', '9.6', '9.7'], [], []),
    ('W10', ['10.1', '10.2', '10.3', '10.4', '10.5', '10.6', '10.7', '10.8'], [], []),
    ('W11', ['11.1', '11.2', '11.3', '11.4', '11.5', '11.6', '11.7', '11.8'], [], []),
    ('W12', ['12.1', '12.2', '12.3', '12.4', '12.5', '12.6', '12.7', '12.8'], [], []),
    ('W13', ['13.1', '13.2', '13.3', '13.4', '13.5', '13.6', '13.7'], [], []),
    ('W14', ['14.1', '14.2', '14.3', '14.4', '14.5', '14.6'], [], []),
    ('E1', ['E1.%d' % i for i in range(1, 17)], [], []),
    ('E2', ['E2.%d' % i for i in range(1, 16)], [], []),
    ('E3', ['E3.%d' % i for i in range(1, 18)], [], []),
    ('E4', ['E4.%d' % i for i in range(1, 15)], [], []),
    ('E5', [], [], ['out of scope for this build']),
    ('C1–C4', [], [], ['out of scope for this build']),
]

def words_of(html_text):
    return len(re.sub(r'<[^>]+>', ' ', html_text).split())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=None)
    ap.add_argument('--verify-json', default=None,
                    help='JSON with Playwright verification numbers for the footer')
    args = ap.parse_args()
    out = pathlib.Path(args.out) if args.out else OUT
    verify = json.loads(pathlib.Path(args.verify_json).read_text()) if args.verify_json else None

    charts, charts_by_topic = b46.load_charts()
    print(f'charts: {len(charts)} specs from {b46.CHARTS_JSON.name}')

    # ---- frozen assets (same extraction as the 46-topic builder) ----
    frozen = b46.FROZEN.read_text(encoding='utf-8', errors='replace')
    styles = re.findall(r'<style[^>]*>(.*?)</style>', frozen, re.S)
    assert len(styles) == 28, len(styles)
    css = '\n'.join(styles)
    assert not re.search(r'url\(\s*["\']?https?://', css), 'external CSS refs'
    scripts = re.findall(r'<script([^>]*)>(.*?)</script>', frozen, re.S)
    mj_config, mj_lib = scripts[0][1], scripts[1][1]
    assert 'MathJax=' in mj_config and 'webpack' in mj_lib[:200], 'MathJax blocks'
    # E3 (ridge/lasso formulas, E3.5/E3.6) uses \boldsymbol — 6 uses, the only
    # extension-dependent macro in the build. The frozen bundle carries no
    # boldsymbol extension file (/input/tex/extensions/boldsymbol.js does
    # not exist), and the lazy load aborts the whole typeset (verified:
    # mjx-containers 0 with page error "Can't load .../boldsymbol.js",
    # while the 46-topic file typesets 704 containers under the same setup).
    # Fix at the config layer, source files untouched: define \boldsymbol as
    # a fallback macro in the frozen config's own macro table — the same
    # mechanism as the site's resp/var/pounds macros — mapping to \mathbf
    # (bold, same meaning; bold-italic vs bold-upright is the only change).
    assert mj_config.count('macros:{resp:') == 1, 'MathJax macro table anchor'
    mj_config = mj_config.replace("macros:{resp:",
        "macros:{boldsymbol:['\\\\mathbf{#1}',1],resp:", 1)
    assert mj_config.count('boldsymbol') == 1, 'boldsymbol macro patch'
    plotly_lib = scripts[2][1]
    assert 'plotly.js v3.3.0' in plotly_lib[:200], 'Plotly library block'

    # ---- W1-W6 sections (official builder code path) ----
    sections = []  # (topic_id, title, words, body_html)
    for t in b46.ORDER:
        body = b46.extract_body(t)
        body = b46.inject_charts(t, body, charts_by_topic.get(t, []))
        title = re.search(r'<h2>(.*?)</h2>', body, re.S).group(1)
        title = re.sub(r'<[^>]+>', '', title).strip()
        sections.append((t, title, words_of(body), body))
    w16_words = sum(w for _, _, w, _ in sections)
    print(f'W1-W6: {len(sections)} topics, {w16_words:,} words (banner figure in the '
          f'verified compiled file: 132,384)')
    assert w16_words == 132384, f'W1-W6 word total changed: {w16_words}'
    # verify byte-identical to the verified compiled review file's sections
    compiled_html = (COMPILED / 'FlippedStat_v12x_review_2026-12-15_46topics.html').read_text(encoding='utf-8')
    for t, title, _, body in sections:
        m = re.search(r'<div class="review-topic" id="t-%s">\n(.*?</section>)\n</div>' % re.escape(t),
                      compiled_html, re.S)
        assert m, f'{t}: section missing from verified compiled file'
        assert m.group(1).strip() == body.strip(), f'{t}: rebuilt section differs from verified compiled file'
    print('W1-W6: all 46 sections byte-identical to the verified compiled file')

    # ---- W7-W14 / E1-E4 sections (Markdown conversion) ----
    stats = {}
    for unit, path, expected in MD_FILES:
        lines = path.read_text(encoding='utf-8').split('\n')
        topics = md.split_topics(lines, str(path))
        assert len(topics) == expected, f'{unit}: {len(topics)} topics, expected {expected}'
        print(f'{unit}: {len(topics)} topics from {path.name}')
        for tid, title, body_lines, topic_level in topics:
            ctx = f'{unit}/{tid}'
            sec = md.convert_topic(tid, title, body_lines, topic_level, stats, ctx)
            # per-topic link-bar assertions (linking pass: every MD topic linked)
            assert sec.count('Companion slides for Topic') == 1, f'{ctx}: slides bar count {sec.count("Companion slides for Topic")}'
            assert sec.count('Lesson video:') == 1, f'{ctx}: video line count {sec.count("Lesson video:")}'
            assert 'Study time' in sec, f'{ctx}: no Study time header'
            assert '⟦' not in sec and '⟧' not in sec, f'{ctx}: placeholder in output'
            sections.append((tid, re.sub(r'<[^>]+>', '', title).strip(), words_of(sec), sec))
    print(f'total topics: {len(sections)}')
    assert len(sections) == 171, len(sections)
    total_words = sum(w for _, _, w, _ in sections)
    print(f'total words (builder method): {total_words:,}')

    # ---- global assertions on the assembled sections ----
    all_html = '\n'.join(b for _, _, _, b in sections)
    assert all_html.count('Companion slides for Topic') == 171, all_html.count('Companion slides for Topic')
    assert all_html.count('Lesson video:') == 171
    assert len(re.findall(r'https://youtu\.be/[A-Za-z0-9_-]{11}', all_html)) == 93, \
        len(re.findall(r'https://youtu\.be/[A-Za-z0-9_-]{11}', all_html))
    assert all_html.count('main-selfstudy.pdf') == 171
    assert all_html.count('main.pdf') == 171
    for bad in ['id="t-1.4"', 'id="t-2.7"', 'id="t-6.5"', 'id="t-6.6"', 'id="t-6.7"',
                'id="t-6.8"', 'id="t-E5', 'id="t-C']:
        assert bad not in all_html, f'out-of-scope section present: {bad}'
    assert '<script' not in all_html, 'script tag in lesson bodies'
    assert 'TODO' not in all_html and 'FIXME' not in all_html and 'XXX' not in all_html
    assert '⟦' not in all_html
    assert 'jamovi' not in all_html.lower(), 'jamovi in lesson text'
    print('global assertions passed: 171 slides bars, 171 video lines, 93 YouTube links, '
          '342 slide PDF links, no out-of-scope topics, no placeholders')

    # ---- shell ----
    def cov_rows():
        rows = []
        for u, inc, exc, todo in UNITS:
            rows.append(f'<tr><td><strong>{u}</strong></td>'
                        f'<td>{", ".join(inc) if inc else "—"}</td>'
                        f'<td>{", ".join(exc) if exc else "—"}</td>'
                        f'<td>{", ".join(todo) if todo else "—"}</td></tr>')
        return '\n'.join(rows)

    def index():
        parts = []
        cur = None
        for t, title, _, _ in sections:
            u = t.split('.')[0]
            if t[0].isdigit():
                u = 'W' + u
            if u != cur:
                if cur:
                    parts.append('</ul>')
                parts.append(f'<h3>{u}</h3><ul>')
                cur = u
            parts.append(f'<li><a href="#t-{t}">{t} — {htmlmod.escape(title)}</a></li>')
        parts.append('</ul>')
        return '\n'.join(parts)

    body_html = '\n'.join(
        f'<div class="review-topic" id="t-{t}">\n{b}\n</div>' for t, _, _, b in sections)

    if verify:
        if verify.get('note'):
            render_note = verify['note'] + ' See <code>rewrite/consistency-2026-12-17/build-v12x/BUILD_RECORD.md</code>.'
        else:
            render_note = (f'This file was loaded in Chromium (Playwright) after the build: '
                           f'{verify["sections"]}/{verify["sections_expected"]} topic sections present, '
                           f'{verify["charts_rendered"]}/{verify["charts_total"]} charts rendered, '
                           f'{verify["mjx_containers"]} MathJax containers with {verify["mjx_merror"]} errors, '
                           f'{verify["extension_boxes"]} Extension boxes, {verify["study_time_headers"]} Study time headers, '
                           f'{verify["page_errors"]} page errors, {verify["failed_requests"]} failed requests. '
                           f'See <code>rewrite/consistency-2026-12-17/build-v12x/BUILD_RECORD.md</code>.')
    else:
        render_note = ('Rendering check: pending — run Playwright against this file and see '
                       '<code>rewrite/consistency-2026-12-17/build-v12x/BUILD_RECORD.md</code>. '
                       'This copy was built without a render check in the footer.')

    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>FlippedStat v12.x — Alternate website (full review build, 2026-12-17)</title>
<style>
/* ---- Review-build chrome (not site content) ---- */
.review-banner{{background:#16263d;color:#fff;padding:1.2rem 1.4rem;margin:0 0 1rem;border-radius:0 0 12px 12px}}
.review-banner h1{{margin:.1rem 0 .4rem;font-size:1.5rem}}
.review-banner p{{margin:.25rem 0;color:#dbe7f2}}
.review-banner .pill{{display:inline-block;background:#f2c94c;color:#16263d;font-weight:700;border-radius:10px;padding:.1rem .6rem;margin-right:.4rem;font-size:.85rem}}
.review-wrap{{max-width:960px;margin:0 auto;padding:0 1rem 3rem;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#16263d;line-height:1.55}}
.review-wrap table{{border-collapse:collapse;width:100%;margin:.6rem 0 1.2rem;font-size:.92rem}}
.review-wrap th,.review-wrap td{{border:1px solid #d5dde6;padding:.4rem .6rem;text-align:left;vertical-align:top}}
.review-wrap th{{background:#eef3f7}}
.review-index ul{{columns:2;column-gap:2rem}}
.review-topic{{border-top:3px solid #1f6f8b;margin-top:2.5rem;padding-top:.5rem}}
.review-footer{{border-top:2px solid #d5dde6;margin-top:3rem;padding-top:1rem;font-size:.92rem;color:#4a5866}}
.review-footer h2{{font-size:1.1rem;color:#16263d}}
/* ---- Extension boxes (BRIEF §10, Kan 2026-12-15) ---- */
.callout.extension{{background:#eef4ff;border-left:5px solid #2f6fed}}
/* ---- Plotly charts (Stage D, 2026-12-16) ---- */
.fs-chart{{margin:1.2rem 0}}
.fs-chart figcaption{{font-size:.92rem;color:#4a5866;margin-top:.4rem}}
.plotly-host{{min-height:300px}}
</style>
{''.join(f'<style>{s}</style>' for s in styles)}
<script>{mj_config}</script>
<script>{mj_lib}</script>
<script>{plotly_lib}</script>
<script>
/* The frozen site's MathJax bundle is driven by the site app (it typesets
   each topic on render), so its automatic startup typeset does not fire on
   this static file. Trigger one explicit typeset once the page is loaded;
   typesetPromise() waits for MathJax startup to finish first. */
window.addEventListener('load', function () {{
  if (window.MathJax && window.MathJax.typesetPromise) {{ window.MathJax.typesetPromise(); }}
}});
</script>
</head>
<body>
<div class="review-wrap">
<header class="review-banner">
<h1>FlippedStat v12.x — alternate website</h1>
<p><span class="pill">REVIEW BUILD</span> <span class="pill">LOCAL FILE ONLY</span> Compiled 2026-12-17 · 171 topics · {total_words:,} words</p>
<p>This file is the alternate website for review: the rewritten topics for Weeks 1–14 and Electives E1–E4 (171 topics), rendered with the frozen site's own CSS and MathJax so it reads like the site. It is <strong>not</strong> a deployment and has <strong>not</strong> been uploaded anywhere. Topics not listed here are not in this file — they still show the frozen v11.33 text on the live site and are untouched by this build.</p>
<p>HOLD topics <strong>1.4 and 2.7 are excluded</strong> and were never rewritten; W6 topics <strong>6.5–6.8</strong> are not yet rewritten. Elective E5 and C1–C4 are out of scope for this build.</p>
</header>

<h2>Coverage</h2>
<table>
<tr><th>Unit</th><th>Included in this build</th><th>Excluded (HOLD)</th><th>Not yet rewritten / out of scope</th></tr>
{cov_rows()}
</table>

<h2>Contents</h2>
<div class="review-index">
{index()}
</div>

{body_html}

<footer class="review-footer">
<h2>Build notes — please read before reviewing</h2>
<ul>
<li><strong>Sources.</strong> W1–W6 topics are the verified-passed final text from the 46-topic review build (rebuilt with <code>compiled/build_v12x_46topics.py</code>; sections verified byte-identical to that file). W7–W14 and E1–E4 topics are the finalised chapter files (<code>rewrite/&lt;unit&gt;-browser/draft/</code>), converted from Markdown by <code>rewrite/consistency-2026-12-17/build-v12x/md_to_html.py</code> — lesson text, numbers, R code and link bars unchanged; only Markdown syntax was rendered to the site's HTML classes and <code>$...$</code> maths translated to the site's <code>\\(...\\)</code> / <code>\\[...\\]</code> delimiters. Change notes, audits, word-count tables and verification records stay in the workspace, not in this file.</li>
<li><strong>Video and slides.</strong> Every topic carries a Companion slides bar (slides PDF + self-study PDF) and a Lesson video line: 93 topics link a YouTube video; the rest carry an honest note (no video by design, produced awaiting upload approval, or video planned). Six topics (1.4, 2.7, 6.5–6.8) have no rewritten page and so no links here yet.</li>
<li><strong>Figures are live in this file; the WebR console is not.</strong> {len(charts)} Plotly charts render below from the W1–W6 lessons' own data (see Figures). "Try the interactive" widgets other than charts, and the WebR workbench console, are still described as text / code listings — the live console belongs to the site build, not this review file. W7–W14 / E1–E4 topics have no Plotly charts in this build; their [WIDGET: ...] lines describe the intended widget.</li>
<li><strong>R code was executed in R.</strong> The W1–W6 R-execution pass is closed (165 blocks in R 4.3.3) except 4.8 #4, still BLOCKED — README.txt is unrecoverable from every source searched. W7–W14 / E1–E4 R blocks were executed in R 4.3.3 during finalisation (see each chapter's Part D execution record in the workspace); the E3 corrected run is the authoritative E3 record.</li>
<li><strong>Readings / credits.</strong> Readings are recorded per topic in the ledger entries and change notes, not rendered inside the lesson bodies (by design).</li>
<li><strong>Topic 6.3 was rewritten from scratch</strong> under the 2026-12-15 07:44 correction (one author's voice) and then §10-conformance-revised: total 8,549 words (core 7,446, extension 1,103, 5 Extension boxes). The core is still ~3× the §10 guide; split-vs-accept is flagged for Kan in <code>rewrite/AUDIT_MANUAL.md</code> (coordinator recommends accept).</li>
<li><strong>Rendering check.</strong> {render_note}</li>
<li><strong>Figures.</strong> {len(charts)} Plotly charts (plotly.js v3.3.0, extracted from the frozen standalone like MathJax) render in this file from the W1–W6 lessons' own data — deck CSVs, recomputation from stated parameters, or the lessons' own R code run with Rscript. Every chart's data source is recorded in <code>rewrite/fixpass/notes-chart-build.md</code>. Figures whose data could not be traced were not built; they are flagged there, not rendered from the frozen specs' unprovenanced arrays.</li>
</ul>
</footer>
</div>
<script>
/* Stage D chart specs (generated by compiled/build_charts.py; see
   rewrite/fixpass/notes-chart-build.md for provenance per chart). */
window.FS_CHARTS = {json.dumps({c['id']: {'data': c['traces'], 'layout': c['layout']} for c in charts}, ensure_ascii=False)};
window.addEventListener('load', function () {{
  if (!window.Plotly) {{ return; }}
  Object.keys(window.FS_CHARTS).forEach(function (id) {{
    var spec = window.FS_CHARTS[id];
    Plotly.newPlot('fig-' + id, spec.data, spec.layout,
                   {{responsive: true, displayModeBar: false}});
  }});
}});
</script>
</body>
</html>
'''
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    print('wrote', out, f'{out.stat().st_size:,} bytes')

    # ---- conversion stats ----
    print('\n--- conversion stats (W7-W14/E1-E4) ---')
    for k in sorted(stats):
        v = stats[k]
        if isinstance(v, list):
            print(f'{k}: {len(v)}')
        else:
            print(f'{k}: {v}')
    if stats.get('leftover_dollar'):
        print('\nleftover $ samples (should be HK$ currency only):')
        for ctx, s in stats['leftover_dollar'][:10]:
            print(' ', ctx, '|', s[:90])
    if stats.get('unclosed_dollar_lines'):
        print('\nWARNING unclosed $ lines:', stats['unclosed_dollar_lines'][:5])

if __name__ == '__main__':
    main()
