"""Does a generated song hold the tempo you asked for, and does it start at full level?
usage: python3 music_check.py <target_bpm> song.mp3 [...]
bpm    measured tempo (target ±10)
phase  offset of the beat from the target grid in each 6s window; a steady number means one tempo, a drifting one means
       cuts will slip off the beat later in the film
dB/s   level of every second; a first second far below the rest is an intro, which weakens a frame-0 hook"""
import subprocess, sys
import numpy as np
if len(sys.argv) < 3: sys.exit(__doc__)
T = float(sys.argv[1]); per = 60 / T
for f in sys.argv[2:]:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    h = 160; n = len(a) // h
    F = np.abs(np.fft.rfft(a[:n * h].reshape(n, h) * np.hanning(h), axis=1))
    o = np.maximum(0, np.diff(np.log1p(50 * F), axis=0)).sum(1); o = o - o.mean(); t = np.arange(len(o)) * h / 16000
    bpm = max(np.arange(T - 10, T + 10.01, .05), key=lambda b: abs(np.sum(o * np.exp(-2j * np.pi * t * b / 60))))
    ph = []
    for i in range(0, len(o) - 599, 600):
        z = np.sum(o[i:i + 600] * np.exp(-2j * np.pi * t[i:i + 600] / per))
        ph.append(round(float(-np.angle(z) / (2 * np.pi) * per), 3))
    db = [int(round(20 * np.log10(np.sqrt((a[i:i + 16000] ** 2).mean()) + 1e-6))) for i in range(0, len(a) - 15999, 16000)]
    print(f, "\n  bpm", round(float(bpm), 2), " phase", ph, "\n  dB/s", db)
