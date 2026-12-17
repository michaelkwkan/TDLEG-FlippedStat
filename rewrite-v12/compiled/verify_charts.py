#!/usr/bin/env python3
"""Playwright verification for compiled/TEST_v12x_charts.html (Stage D).

Serves rewrite/compiled over local HTTP, loads the test file in the fs-venv
Chromium, and checks: 46/46 topic sections, every chart div rendered
(non-empty Plotly svg), 0 mjx-merror, 0 page errors, 0 failed requests.
Usage: ~/workspace/tools/fs-venv/bin/python compiled/verify_charts.py
"""
import json, subprocess, sys, time
from playwright.sync_api import sync_playwright

COMPILED = '/home/hatch/workspace/flippedstat/website_rebuild/rewrite/compiled'
PORT = 8931
URL = f'http://127.0.0.1:{PORT}/TEST_v12x_charts.html'

charts = json.load(open(f'{COMPILED}/charts.json'))['charts']
ids = [c['id'] for c in charts]

server = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT),
                           '--bind', '127.0.0.1'], cwd=COMPILED,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
errors, failed = [], []
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1280, 'height': 900})
        pg.on('pageerror', lambda e: errors.append(str(e)))
        pg.on('console', lambda m: errors.append(f'console.{m.type}: {m.text}') if m.type == 'error' else None)
        pg.on('requestfailed', lambda r: failed.append(f'{r.url} :: {r.failure}'))
        pg.on('response', lambda r: failed.append(f'{r.url} :: HTTP {r.status}') if r.status >= 400 else None)
        pg.goto(URL, wait_until='load', timeout=120000)
        # 51 Plotly.newPlot calls take a while; wait until all hosts have an svg
        pg.wait_for_function(
            """(n) => document.querySelectorAll('.plotly-host svg').length >= n""",
            arg=len(ids), timeout=120000)
        pg.wait_for_timeout(3000)  # let MathJax finish typesetting
        res = pg.evaluate("""() => {
          const hosts = [...document.querySelectorAll('.plotly-host')];
          const rendered = hosts.filter(h => h.querySelector('svg')).length;
          const empty = hosts.filter(h => !h.querySelector('svg')).map(h => h.id);
          const svgEmpty = hosts.filter(h => {
            const s = h.querySelector('svg');
            return s && (s.getBoundingClientRect().width === 0 || s.querySelectorAll('*').length < 5);
          }).map(h => h.id);
          return {
            sections: document.querySelectorAll('section.lesson').length,
            reviewTopics: document.querySelectorAll('.review-topic').length,
            hosts: hosts.length,
            rendered: rendered,
            emptyHosts: empty,
            svgEmpty: svgEmpty,
            mjxMerror: document.querySelectorAll('mjx-merror').length,
            mjxContainers: document.querySelectorAll('mjx-container').length,
            figures: document.querySelectorAll('figure.fs-chart').length,
            plotlyLoaded: !!window.Plotly,
            chartSpecs: Object.keys(window.FS_CHARTS || {}).length,
            title: document.title,
          };
        }""")
        print(json.dumps(res, indent=1))
        print('page errors:', errors)
        print('failed requests:', failed)
        ok = (res['sections'] == 46 and res['reviewTopics'] == 46
              and res['hosts'] == len(ids) and res['rendered'] == len(ids)
              and not res['emptyHosts'] and not res['svgEmpty']
              and res['mjxMerror'] == 0 and not errors and not failed)
        print('VERDICT:', 'PASS' if ok else 'FAIL')
        b.close()
finally:
    server.terminate()
