# SFX-only bed per D-20261209-6 (8): no instruments, no melody, no music.
# Soft night-air ambience + whoosh on transitions + app "tick" + short "ding".
# usage: python3 sfx_bed.py OUT.wav SECONDS "whoosh_t1,whoosh_t2" "tick_t" "ding_t"
import sys, wave, numpy as np
SR = 44100
out, total = sys.argv[1], float(sys.argv[2])
ts = lambda s: [float(x) for x in s.split(',') if x] if s else []
wh, tk, dg = ts(sys.argv[3]), ts(sys.argv[4]), ts(sys.argv[5])
rng = np.random.default_rng(5); n = int(SR * total); mix = np.zeros((n, 2))
def add(sig, at, g):
    i = int(at * SR)
    if i >= n or i < 0: return
    j = min(n, i + len(sig)); mix[i:j] += sig[: j - i] * g
t = np.arange(n) / SR
air = rng.standard_normal((n, 2)); k = np.ones(300) / 300
air = np.stack([np.convolve(air[:, c], k, 'same') for c in range(2)], 1) * (0.7 + 0.3 * np.sin(2 * np.pi * t / 5))[:, None]
mix += air / np.abs(air).max() * 0.12
def whoosh(d=0.55):
    m = int(d * SR); s = rng.standard_normal((m, 2)); s = np.stack([np.convolve(s[:, c], np.ones(14) / 14, 'same') for c in range(2)], 1)
    e = np.sin(np.pi * np.linspace(0, 1, m)) ** 2; return s * e[:, None]
def tick():
    m = int(.05 * SR); x = np.arange(m) / SR; s = np.sin(2 * np.pi * 1800 * x) * np.exp(-x * 120); return np.stack([s, s], 1)
def ding():
    m = int(.7 * SR); x = np.arange(m) / SR; s = (np.sin(2 * np.pi * 1318.5 * x) + .3 * np.sin(2 * np.pi * 2637 * x)) * np.exp(-x * 6) * np.minimum(1, x / .005)
    return np.stack([s, s], 1)
for a in wh: add(whoosh(), a - 0.3, 0.55)
for a in tk: add(tick(), a, 0.5)
for a in dg: add(ding(), a, 0.28)
mix *= np.interp(t, [0, .2, total - .5, total], [0, 1, 1, 0])[:, None]
mix = mix / (np.abs(mix).max() + 1e-9) * .8
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok', out)
