#!/usr/bin/env python3
"""
Upgrades a 16:9 Chalkboard + Inside-Out lesson's audio track using procedural SFX
and a ducked background music bed (adapted from faceless-shorts tools/mix.py).

Reads:
  - <work>/cut.wav          (synthesized voice track)
  - <work>/timings.json     (pageStart, introEnd, rowTimings)
Writes:
  - <work>/sfx.wav          (stereo 48 kHz procedural SFX + ducked music bed)
  And copies/mixes cleanly into <work>/cut_enhanced.wav and replaces <work>/cut.wav
  after backing up <work>/cut_voice_raw.wav so render.py outputs Voice + SFX + Music!
"""
import argparse
import json
import os
import shutil
import subprocess
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
rng = np.random.default_rng(42)


def lp(x, f, o=2):
    b, a = signal.butter(o, min(f, SR / 2 - 100) / (SR / 2), "low")
    return signal.lfilter(b, a, x)


def bp(x, f0, f1, o=2):
    b, a = signal.butter(o, [f0 / (SR / 2), f1 / (SR / 2)], "band")
    return signal.lfilter(b, a, x)


def db(x):
    return 10 ** (x / 20)


def tt(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.005, r=None):
    e = np.ones(n)
    na = max(1, int(a * SR))
    e[:na] = np.linspace(0, 1, na)
    rest = n - na
    e[na:] = np.exp(-np.linspace(0, r or 5, rest)) if rest > 0 else 1
    return e


def sweep(f0, f1, d, shape="exp"):
    t = tt(d)
    f = f0 * (f1 / f0) ** (t / d) if shape == "exp" else f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def noise(d):
    return rng.standard_normal(int(d * SR))


def sfx_whoosh(d=0.36):
    n = noise(d)
    lo, hi = lp(n, 480), lp(n, 1900)
    k = np.sin(np.pi * np.linspace(0, 1, len(n)))
    x = (lo * (1 - k) + hi * k) * (k ** 1.5)
    return x / (np.abs(x).max() + 1e-9) * 0.42


def sfx_pop():
    d = 0.11
    x = sweep(520, 230, d) * env(int(d * SR), 0.002, 6)
    return lp(x, 2800) * 0.55


def sfx_sparkle(d=0.95):
    notes = [784, 988, 1175, 1568]
    x = np.zeros(int(d * SR) + SR // 2)
    for k, f in enumerate(notes):
        st = int(k * d / len(notes) * SR)
        n = int(0.32 * SR)
        t = tt(0.32)
        x[st : st + n] += (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * env(n, 0.004, 7) * 0.22
    return lp(x, 4200)


def sfx_bubbles(d=1.4):
    x = np.zeros(int(d * SR))
    for _ in range(int(d * 6)):
        st = rng.integers(0, max(1, len(x) - int(0.08 * SR)))
        f = rng.uniform(380, 860)
        b = sweep(f, f * 1.55, 0.06) * env(int(0.06 * SR), 0.003, 5)
        x[st : st + len(b)] += b * rng.uniform(0.2, 0.45)
    return lp(x, 2400) * 0.42


def sfx_ding():
    d = 0.45
    t = tt(d)
    x = (np.sin(2 * np.pi * 880 * t) + 0.4 * np.sin(2 * np.pi * 1320 * t)) * env(len(t), 0.003, 6)
    return lp(x, 3800) * 0.40


def music_bed(dur_sec):
    n_samples = int(dur_sec * SR) + SR // 10
    bpm = 92
    beat = 60 / bpm
    bar = beat * 4
    chords = [
        [261.6, 329.6, 392.0],
        [220.0, 261.6, 329.6],
        [174.6, 220.0, 261.6],
        [196.0, 246.9, 293.7],
    ]
    x = np.zeros(n_samples)
    nb = int(np.ceil(dur_sec / bar)) + 1
    for b in range(nb):
        ch = chords[b % 4]
        st = int(b * bar * SR)
        n = int(bar * SR)
        if st >= n_samples:
            break
        t = tt(bar)
        e = np.minimum(1, t / 0.45) * np.minimum(1, (bar - t) / 0.45)
        pad = sum(np.sin(2 * np.pi * f / 2 * t) + 0.20 * np.sin(2 * np.pi * f * t) for f in ch) * e * 0.09
        take = min(n, n_samples - st)
        x[st : st + take] += pad[:take]
        for k in range(8):
            f = ch[[0, 1, 2, 1, 2, 0, 1, 2][k]] * (2 if k % 4 == 2 else 1)
            ps = st + int(k * beat / 2 * SR)
            pn = int(0.45 * SR)
            if ps + pn >= n_samples:
                continue
            pt = tt(0.45)
            pl = (np.sin(2 * np.pi * f * pt) + 0.3 * np.sin(4 * np.pi * f * pt)) * env(pn, 0.004, 7) * 0.09
            x[ps : ps + pn] += pl
    x = lp(x, 2600)
    fade = np.ones(n_samples)
    fi = int(min(1.0, dur_sec * 0.1) * SR)
    fo = int(min(1.5, dur_sec * 0.1) * SR)
    if fi > 1:
        fade[:fi] = np.linspace(0, 1, fi)
    if fo > 1:
        fade[-fo:] = np.linspace(1, 0, fo)
    return x / (np.abs(x).max() + 1e-9) * fade


def load_wav_f64(path, max_n):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
        capture_output=True,
        check=True,
    ).stdout
    a = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)
    out = np.zeros((max_n, 2), dtype=np.float64)
    take = min(len(a), max_n)
    out[:take] = a[:take]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work", help="Lesson folder containing cut.wav and timings.json")
    ap.add_argument("--music-db", type=float, default=-26.0, help="Base music level relative to full scale")
    args = ap.parse_args()

    work = args.work
    timings = json.load(open(os.path.join(work, "timings.json")))
    dur = float(timings["total_duration"])
    max_n = int(dur * SR) + SR // 10

    raw_backup = os.path.join(work, "cut_voice_raw.wav")
    cut_wav = os.path.join(work, "cut.wav")
    if not os.path.exists(raw_backup):
        shutil.copy2(cut_wav, raw_backup)

    voice = load_wav_f64(raw_backup, max_n)
    rms = np.sqrt(np.mean(voice ** 2) + 1e-12)
    voice *= db(-19) / rms

    # Ambient study synth bed, ducked smoothly under narration
    m = music_bed(dur)[:max_n]
    mus = np.stack([m, m], axis=1) * db(args.music_db)
    lev = np.abs(voice.mean(axis=1))
    lev = signal.lfilter([1 - 0.9995], [1, -0.9995], lev)
    lev /= lev.max() + 1e-9
    mus *= (1 - 0.58 * np.clip(lev * 3.0, 0, 1))[:, None]

    sfx_track = np.zeros((max_n, 2), dtype=np.float64)
    cues_count = 0

    def add_cue(t_sec, sig, gain_db=-16.0):
        nonlocal cues_count
        idx = int(t_sec * SR)
        if idx < 0 or idx >= max_n:
            return
        s = lp(sig, 4500)
        s = s / (np.abs(s).max() + 1e-9) * db(gain_db)
        n = min(len(s), max_n - idx)
        sfx_track[idx : idx + n, 0] += s[:n]
        sfx_track[idx : idx + n, 1] += s[:n]
        cues_count += 1

    for b in timings["beats"]:
        for p in b["pages"]:
            add_cue(p["pageStart"], sfx_whoosh(), -17.5)
            vis = str(p.get("visual", ""))
            if any(k in vis for k in ["water", "acid", "steam", "displacement", "alkali"]):
                add_cue(p["pageStart"] + 0.35, sfx_bubbles(1.3), -22.0)
            for ri, rt in enumerate(p["rows"]):
                add_cue(rt["audioStart"], sfx_pop(), -17.0)
                if ri == len(p["rows"]) - 1:
                    add_cue(rt["audioEnd"] - 0.12, sfx_ding(), -19.5)
            if "amphoteric" in vis or "series" in vis or "anodising" in vis:
                add_cue(p["introEnd"], sfx_sparkle(0.9), -20.0)

    combined = voice + mus + sfx_track
    combined = np.tanh(combined * 1.15) / 1.15
    combined *= db(-1.2) / (np.abs(combined).max() + 1e-9)

    wavfile.write(cut_wav, SR, (combined * 32767).astype(np.int16))
    print(f"Enhanced {cut_wav}: {dur:.2f}s | Music Bed (ducked) + {cues_count} procedural SFX cues mixed cleanly!")


if __name__ == "__main__":
    main()
