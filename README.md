# FlippedStat

FlippedStat is CUHK's self-paced statistical learning platform for responsible
AI-assisted analysis: draft, check, then judge.

## Public website

<https://michaelkwkan.github.io/TDLEG-FlippedStat/>

Current version: **v11.31** (deployed 2026-12-11). See
[DEPLOYMENT.md](DEPLOYMENT.md) for packaging, hashes, and the update
procedure.

## Run locally

From the repository root, start a local web server:

```sh
python3 -m http.server 8000
```

Open <http://localhost:8000> in a modern browser with JavaScript enabled.
There is no build step or package installation. The loader in `index.html`
fetches `part-1.txt` … `part-6.txt` and reconstructs the standalone
FlippedStat page in the browser.
