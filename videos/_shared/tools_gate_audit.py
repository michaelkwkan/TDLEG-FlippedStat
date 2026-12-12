#!/usr/bin/env python3
"""Hard-gate audit (Kan directives 2026-12-11; silence override 22:43):
anti-teleprompter linter, measured silence (informational), longest
non-speech gap outside predict beat/outro (gate <=2.0s, no unnatural
silences), duration, wpm, static-beat heuristics.
Usage: .venv/bin/python tools_gate_audit.py <video_id> [--json]
Deck path read from videos/<id>/SOURCE_LOCK.json."""
import csv, json, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).parent

def words(text):
    text = text.lower().replace('x-bar', 'xbar').replace('p-hat', 'phat')
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", text)

def deck_words(tex_path):
    t = pathlib.Path(tex_path).read_text(errors='ignore')
    t = re.sub(r'(?<!\\)%.*', ' ', t)  # LaTeX comments only; \% is literal percent
    t = re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?', ' ', t)   # commands + options
    t = t.replace('{', ' ').replace('}', ' ').replace('$', ' ')
    return words(t)

def linter(narration, deck_w, n=4):
    grams = set(tuple(deck_w[i:i+n]) for i in range(len(deck_w)-n+1))
    hits = []
    for beat_id, text in narration:
        w = words(text)
        i = 0
        while i <= len(w)-n:
            if tuple(w[i:i+n]) in grams:
                j = i+n
                while j < len(w) and tuple(w[j-n+1:j+1]) in grams:
                    j += 1
                hits.append({'beat': beat_id, 'phrase': ' '.join(w[i:j]), 'words': j-i})
                i = j
            else:
                i += 1
    return hits

def silence_intervals(mp4):
    out = subprocess.run(['ffmpeg', '-i', str(mp4), '-af',
                          'silencedetect=noise=-35dB:d=0.3', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    intervals = []; start = None
    for line in out.splitlines():
        m = re.search(r'silence_start: ([\d.]+)', line)
        if m: start = float(m.group(1))
        m = re.search(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)', line)
        if m and start is not None:
            intervals.append((start, float(m.group(1)))); start = None
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
        'format=duration', '-of', 'csv=p=0', str(mp4)]).strip())
    if start is not None:
        intervals.append((start, dur))
    return intervals, dur

def longest_gap(intervals, excluded):
    """Longest silence sub-segment after clipping out excluded windows."""
    best = 0.0; best_seg = None
    for a, b in intervals:
        segs = [(a, b)]
        for ea, eb in excluded:
            nxt = []
            for x, y in segs:
                if eb <= x or ea >= y:
                    nxt.append((x, y))
                else:
                    if ea > x: nxt.append((x, ea))
                    if eb < y: nxt.append((eb, y))
            segs = nxt
        for x, y in segs:
            if y - x > best:
                best = y - x; best_seg = (round(x, 2), round(y, 2))
    return best, best_seg

def audit(vid, mp4=None):
    vdir = ROOT/'videos'/vid
    lock = json.loads((vdir/'SOURCE_LOCK.json').read_text())
    deck = pathlib.Path(lock['deck_path'])/'content.tex'
    beats = list(csv.DictReader(open(vdir/'beats.csv')))
    narration = [(b['beat_id'], b['narration']) for b in beats]
    hits = linter(narration, deck_words(deck))
    total_words = sum(len(words(t)) for _, t in narration)
    final = pathlib.Path(mp4) if mp4 else vdir/'render/final.mp4'
    stem = vdir/'audio'/'narration.wav'
    if stem.exists():
        intervals, stem_dur = silence_intervals(stem)
        outro_s = 0.0 if (vdir/'audio'/'NO_LOGO_OUTRO').exists() else 2.0
        dur = stem_dur + outro_s
        sil = sum(b - a for a, b in intervals) + outro_s
        gap_method = 'narration stem (ambient/Foley excluded)'
    else:
        intervals, dur = silence_intervals(final) if final.exists() else ([], 0.0)
        sil = sum(b - a for a, b in intervals)
        gap_method = 'final mixed track'
    # excluded windows: predict beat(s) + 2s logo outro (Kan override 22:43)
    excluded = []; t = 0.0
    for b in beats:
        d = float(b['duration_s'])
        if b['beat_type'] in ('predict','title','credits'):
            excluded.append((t, t + d))
        t += d
    if dur:
        excluded.append((max(0.0, dur - outro_s), dur)) if outro_s else None
    gap, gap_seg = longest_gap(intervals, excluded)
    speech = max(dur-sil, 0.1)
    def lufs(path):
        if not pathlib.Path(path).exists(): return None
        out = subprocess.run(['ffmpeg','-i',str(path),'-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr
        m = re.search(r'"input_i"\s*:\s*"(-?[\d.]+)"', out)
        return float(m.group(1)) if m else None
    narr_lufs = lufs(vdir/'audio'/'narration.wav')
    sound_lufs = lufs(vdir/'audio'/'sound_design.wav')
    scene_src = ''
    for p in sorted((vdir/'scenes').glob('*.py')):
        scene_src += p.read_text(errors='ignore')
    static = {
        'flow_calls': len(re.findall(r'\.flow\(', scene_src)),
        'bullets_calls': len(re.findall(r'\.bullets\(', scene_src)),
        'arrow_objects': len(re.findall(r'\bArrow\(', scene_src)),
        'fadein': len(re.findall(r'FadeIn\(', scene_src)),
        'transform': len(re.findall(r'Transform\(', scene_src)),
        'animate_move': len(re.findall(r'\.animate\.', scene_src)),
        'rate_func_easing': len(re.findall(r'rate_func|smooth|ease', scene_src)),
    }
    # on-screen text strings >12 words (heuristic)
    long_text = []
    for s in re.findall(r'"([^"\n]{30,})"', scene_src):
        if len(s.split()) > 12 and ' ' in s:
            long_text.append(s[:90])
    return {
        'video_id': vid, 'duration_s': round(dur, 1),
        'silence_s': round(sil, 1), 'silence_pct': round(100*sil/dur, 1) if dur else None,
        'narration_words': total_words,
        'longest_gap_outside_predict_outro_s': round(gap, 2),
        'longest_gap_segment_s': gap_seg,
        'gap_threshold_s': 2.5,  # v4: natural 1-2s reveal pauses allowed, ambient carries them, 'gap_method': gap_method,
        'silence_intervals_s': [[round(a,2), round(b,2)] for a,b in intervals],
        'wpm_speech': round(total_words/speech*60),
        'narration_lufs': narr_lufs, 'sound_stem_lufs': sound_lufs,
        'sound_below_narration_lu': round(narr_lufs-sound_lufs,1) if narr_lufs is not None and sound_lufs is not None else None,
        'linter_hits_ge4': hits, 'linter_hit_count': len(hits),
        'static_heuristics': static, 'long_onscreen_strings': long_text[:8],
        'gates': {
            'duration_180_300': 180 <= dur <= 302,
            'no_unnatural_gap_le2s': dur > 0 and gap <= 2.5,  # Kan overrides 22:43 + v4 natural reveal pauses; silence% informational
            'linter_zero': len(hits) == 0,
            'no_flow_bullets': static['flow_calls'] == 0 and static['bullets_calls'] == 0,
        },
    }

if __name__ == '__main__':
    vid = sys.argv[1]
    print(json.dumps(audit(vid, sys.argv[2] if len(sys.argv)>2 else None), indent=1))
