"""Synthesized sound design (Kan extra comment 2026-12-11 23:00).
No third-party samples: ambient pad + soft plucks + Foley pops/clinks/whooshes
generated with numpy, written as a separate stem so it is easily removable.
Mixed low under narration by build_video.py."""
import math, pathlib, random, wave
import numpy as np

SR = 48000

def _add(buf, start, sig):
    i = int(start * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[:j - i]

def _tone(freq, dur, amp, decay=3.0, harmonics=(1.0, 0.35, 0.12)):
    t = np.arange(int(dur * SR)) / SR
    sig = sum(a * np.sin(2 * np.pi * freq * (k + 1) * t) for k, a in enumerate(harmonics))
    return amp * sig * np.exp(-decay * t) * np.minimum(1, t * 40)

def _pop(amp=0.10):
    t = np.arange(int(0.09 * SR)) / SR
    freq = 620 * np.exp(-9 * t) + 240
    phase = 2 * np.pi * np.cumsum(freq) / SR
    return amp * np.sin(phase) * np.exp(-38 * t)

def _clink(amp=0.05):
    return _tone(1760, 0.28, amp, decay=14, harmonics=(1.0, 0.5, 0.22))

def _whoosh(amp=0.045, seed=7):
    rng = np.random.default_rng(seed)
    n = int(0.7 * SR)
    noise = rng.standard_normal(n)
    # crude moving-average lowpass with rising/falling envelope
    kernel = np.ones(240) / 240
    sig = np.convolve(noise, kernel, mode='same')
    env = np.sin(np.pi * np.arange(n) / n) ** 2
    return amp * 8 * sig * env

def generate(total_s, beats, out_path):
    n = int(total_s * SR)
    buf = np.zeros(n)
    # ambient pad: slow chord cycle Am7 - Fmaj7 - Cmaj7 - G6, very low
    chords = [[110.0, 164.81, 261.63, 392.0], [87.31, 174.61, 261.63, 329.63],
              [130.81, 196.0, 261.63, 329.63], [98.0, 196.0, 246.94, 329.63]]
    chord_len = 8.0
    t_all = np.arange(n) / SR
    for ci in range(int(total_s / chord_len) + 1):
        start = ci * chord_len
        seg = min(chord_len + 2.0, total_s - start)
        if seg <= 0:
            break
        tt = np.arange(int(seg * SR)) / SR
        env = np.minimum(1, tt / 2.0) * np.minimum(1, np.maximum(0, (seg - tt) / 2.0))
        sig = sum(np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)
                  for f in chords[ci % len(chords)])
        _add(buf, start, 0.014 * sig * env)  # v4: audible ambient (was inaudible at 0.006)
    # soft pluck arpeggio, sparse
    rng = random.Random(1206)
    scale = [220.0, 261.63, 329.63, 392.0, 440.0, 523.25]
    tt = 1.0
    while tt < total_s - 1:
        _add(buf, tt, _tone(rng.choice(scale), 1.6, 0.028, decay=2.2))
        tt += rng.choice([2.0, 2.5, 3.0, 4.0])
    # Foley events from beat structure
    starts = {}
    t = 0.0
    for b in beats:
        starts[b['beat_id']] = (t, float(b['duration_s']))
        t += float(b['duration_s'])
    for bid, (st, d) in starts.items():
        if bid == 'B01':
            for k in range(4):
                _add(buf, st + 1.6 + 0.55 * k, _pop(0.07))
            _add(buf, st + d * 0.62, _clink(0.035))
        elif bid in ('B03', 'B04', 'B05'):
            _add(buf, st + d * 0.18, _whoosh(0.03, seed=hash(bid) % 999))
            _add(buf, st + d * 0.58, _clink(0.05))
            _add(buf, st + d * 0.82, _pop(0.11))
        elif bid == 'B06':
            for k in range(3):
                _add(buf, st + d * (0.30 + 0.24 * k), _clink(0.04))
                _add(buf, st + d * (0.42 + 0.24 * k), _pop(0.10))
        elif bid == 'B07M':
            _add(buf, st + 0.4, _whoosh(0.05, seed=42))
            rain_rng = random.Random(537)
            for _ in range(140):
                _add(buf, st + 2.0 + rain_rng.random() * (d - 5.0),
                     _pop(rain_rng.uniform(0.012, 0.03)))
            _add(buf, st + d * 0.86, _clink(0.045))
        elif bid in ('B02', 'B08', 'B12', 'B13'):
            _add(buf, st + 0.3, _whoosh(0.04, seed=hash(bid) % 999))
        elif bid in ('B07', 'B10', 'B11'):
            _add(buf, st + d * 0.45, _clink(0.04))
            _add(buf, st + d * 0.75, _pop(0.06))
    # gentle fade in/out, peak limit
    fade = int(1.2 * SR)
    buf[:fade] *= np.linspace(0, 1, fade)
    buf[-fade:] *= np.linspace(1, 0, fade)
    peak = np.max(np.abs(buf)) or 1.0
    if peak > 0.6:
        buf *= 0.6 / peak
    pcm = (np.clip(buf, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(out_path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return out_path
