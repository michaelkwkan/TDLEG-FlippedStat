#!/usr/bin/env python3
"""Playwright verification for the FlippedStat v12.x full standalone build.

Opens the built file (file:// URL — the file is self-contained; external
URLs are only hrefs, never fetched) in the cached headless Chromium and
checks: every topic section renders, 0 page errors, Plotly charts render,
MathJax typesets without errors, Extension boxes / Study-time headers /
video & slide link bars are present per topic, and no placeholder or
unconverted-Markdown artefacts survive.

The file is 10.5 MB with inline MathJax + Plotly bundles; on this shared
1.5-CPU VM the parse + first typeset can take several minutes, so the
script polls for (readyState complete, 53 chart SVGs, mjx-containers > 0)
for up to 10 minutes instead of relying on Playwright's default timeouts.

Run with the build venv:  .venv/bin/python verify_playwright.py
Writes verify_results.json next to this script (also printed).
"""
import json, pathlib, sys, time

HERE = pathlib.Path(__file__).resolve().parent
HTML = HERE / 'FlippedStat_v12x_standalone.html'
OUT = HERE / 'verify_results.json'

def main():
    from playwright.sync_api import sync_playwright
    errors, failed_reqs, console_errors = [], [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path='/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome',
            args=['--no-sandbox'])
        page = browser.new_page(viewport={'width': 1280, 'height': 900})
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('console', lambda m: console_errors.append(m.text) if m.type == 'error' else None)
        page.on('requestfailed', lambda r: failed_reqs.append(f'{r.url}: {r.failure}'))
        page.goto(HTML.as_uri(), wait_until='domcontentloaded', timeout=180000)
        # Poll for the load-driven work (Plotly renders + MathJax typeset
        # both run on window 'load'): readyState complete, 53 chart SVGs,
        # and at least one mjx-container.
        deadline = time.time() + 600
        last = {}
        while time.time() < deadline:
            last = page.evaluate("""() => ({
              readyState: document.readyState,
              svgs: document.querySelectorAll('.plotly-host svg').length,
              mjx: document.querySelectorAll('mjx-container').length,
            })""")
            print('poll:', last, flush=True)
            if last['readyState'] == 'complete' and last['svgs'] >= 53 and last['mjx'] > 0:
                break
            page.wait_for_timeout(10000)
        print('poll end:', last, flush=True)
        page.wait_for_timeout(5000)  # let MathJax finish its typeset pass
        res = page.evaluate("""() => {
          const q = s => document.querySelectorAll(s).length;
          const topics = [...document.querySelectorAll('div.review-topic')];
          const perTopic = topics.map(el => {
            const id = el.id;
            return {
              id,
              slidesBars: el.textContent.includes('Companion slides for Topic') ? 1 : 0,
              videoLines: [...el.querySelectorAll('p,li')].filter(e => e.textContent.trim().startsWith('Lesson video:')).length,
              studyTime: [...el.querySelectorAll('strong')].filter(e => e.textContent.startsWith('Study time')).length,
              youtube: [...el.querySelectorAll('a[href*="youtu.be"]')].map(a => a.href),
              pdfs: [...el.querySelectorAll('a[href$=".pdf"]')].map(a => a.href),
              hasNoVideoNote: el.textContent.includes('No video for this topic'),
              hasAwaitingNote: el.textContent.includes('awaiting upload approval'),
            };
          });
          return {
            readyState: document.readyState,
            sections: topics.length,
            chartsRendered: q('.plotly-host svg'),
            chartHosts: q('.plotly-host'),
            mjxContainers: q('mjx-container'),
            mjxMerror: q('mjx-merror'),
            extensionBoxes: q('div.callout.extension'),
            blockquotes: q('blockquote'),
            studyTimeHeaders: perTopic.reduce((a,t)=>a+t.studyTime,0),
            slidesBarsTotal: perTopic.reduce((a,t)=>a+t.slidesBars,0),
            videoLinesTotal: perTopic.reduce((a,t)=>a+t.videoLines,0),
            youtubeTotal: perTopic.reduce((a,t)=>a+t.youtube.length,0),
            pdfTotal: perTopic.reduce((a,t)=>a+t.pdfs.length,0),
            noVideoTopics: perTopic.filter(t=>t.hasNoVideoNote).length,
            awaitingTopics: perTopic.filter(t=>t.hasAwaitingNote).length,
            noYoutubeTopics: perTopic.filter(t=>t.youtube.length===0).length,
            badTopics: perTopic.filter(t=>t.slidesBars!==1||t.videoLines!==1||t.studyTime<1).map(t=>t.id),
            placeholderInText: document.body.innerText.includes('⟦'),
            title: document.title,
          };
        }""")
        res['pageErrors'] = errors
        res['consoleErrors'] = console_errors
        res['failedRequests'] = failed_reqs
        browser.close()
    OUT.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({k: v for k, v in res.items() if k != 'sectionIds'}, indent=2, ensure_ascii=False))
    return 0

if __name__ == '__main__':
    sys.exit(main())
