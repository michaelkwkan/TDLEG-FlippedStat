# FlippedStat

FlippedStat is CUHK's self-paced statistical learning platform for responsible
AI-assisted analysis: draft, check, then judge.

## Public website

<https://michaelkwkan.github.io/TDLEG-FlippedStat/>

Current version: **v11.33** (Expo edition, deployed 2026-12-11), including a
teacher page (`#teachers`) and a guided demo (`#demo`). A frozen copy of the
Expo edition is preserved at
<https://michaelkwkan.github.io/TDLEG-FlippedStat/expo/>. See
[DEPLOYMENT.md](DEPLOYMENT.md) for packaging, hashes, the versioning policy,
and the update procedure.

Companion slide PDFs (teaching + self-study, 210 decks; Topic 1.4 withheld
pending official wording) are under `slides/topics/<unit>/<topic>/main.pdf`
and `main-selfstudy.pdf`, linked from each topic page. Student scripts
(Python and R), LaTeX sources, prompts, datasets and outputs are under
[`assets/`](assets/README.md).

## Run locally

From the repository root, start a local web server:

```sh
python3 -m http.server 8000
```

Open <http://localhost:8000> in a modern browser with JavaScript enabled.
There is no build step or package installation. The loader in `index.html`
fetches `part-1.txt` … `part-6.txt` and reconstructs the standalone
FlippedStat page in the browser.
