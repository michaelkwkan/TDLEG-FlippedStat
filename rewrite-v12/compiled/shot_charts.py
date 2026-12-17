#!/usr/bin/env python3
"""Screenshot selected chart figures from the TEST file for visual inspection.
Usage: ~/workspace/tools/fs-venv/bin/python compiled/shot_charts.py [id ...]
Screenshots go to rewrite/compiled/chartshots/."""
import os, subprocess, sys, time
from playwright.sync_api import sync_playwright

COMPILED = '/home/hatch/workspace/flippedstat/website_rebuild/rewrite/compiled'
PORT = 8932
URL = f'http://127.0.0.1:{PORT}/TEST_v12x_charts.html'
DEFAULT_IDS = ['5-2-venn-econ-psych', '5-8-tree-sunburst', '4-2-anscombe',
               '4-4-encode-40-44', '3-4-journeys-box', '6-4-unif-exp',
               '5-3-coin-settle', '3-5-bus-routes', '5-9-confusion', '6-3-three-pairs']
IDS = sys.argv[1:] or DEFAULT_IDS
OUT = os.path.join(COMPILED, 'chartshots')
os.makedirs(OUT, exist_ok=True)

server = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT),
                           '--bind', '127.0.0.1'], cwd=COMPILED,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1280, 'height': 900})
        pg.goto(URL, wait_until='load', timeout=120000)
        pg.wait_for_function(
            """(n) => document.querySelectorAll('.plotly-host svg').length >= n""",
            arg=51, timeout=120000)
        pg.wait_for_timeout(2000)
        for cid in IDS:
            el = pg.locator(f'#fig-{cid}')
            el.scroll_into_view_if_needed()
            pg.wait_for_timeout(400)
            el.screenshot(path=f'{OUT}/{cid}.png')
            print('shot', cid)
        b.close()
finally:
    server.terminate()
