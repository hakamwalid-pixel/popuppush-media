# Ramadan music bed (synth, royalty-free): Hijaz on D, oud-like plucks, darbuka maqsum, soft drone.
# usage: python3 music_hijaz.py OUT.wav SECONDS [seed]
import sys, wave, numpy as np
SR = 44100
out, total = sys.argv[1], float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 7
rng = np.random.default_rng(seed)
n = int(SR * (total + 0.5)); L = np.zeros(n); R = np.zeros(n)
def add(sig, at, g, pan=0.0):
    i = int(at * SR)
    if i >= n: return
    j = min(n, i + len(sig)); s = sig[: j - i] * g
    L[i:j] += s * (1 - pan) * 0.5 * 2 ** 0.5; R[i:j] += s * (1 + pan) * 0.5 * 2 ** 0.5
def oud(f, d=0.9):
    t = np.arange(int(d * SR)) / SR; s = np.zeros_like(t)
    for k, a in enumerate([1, .55, .38, .22, .15, .1, .06], 1):
        s += a * np.sin(2 * np.pi * f * k * t * (1 + 0.0008 * k)) * np.exp(-t * (3.2 + 1.9 * k))
    atk = np.minimum(1, t / 0.004); return s * atk
def doum(): t = np.arange(int(.35 * SR)) / SR; return np.sin(2 * np.pi * (70 + 60 * np.exp(-t * 25)) * t) * np.exp(-t * 9)
def tek():
    m = int(.09 * SR); t = np.arange(m) / SR
    s = np.sin(2 * np.pi * 820 * t) * np.exp(-t * 60) * .6 + np.diff(rng.standard_normal(m), prepend=0) * np.exp(-t * 70) * .5
    return s
bpm = 96; b = 60 / bpm
D = 146.83; hz = lambda semis: D * 2 ** (semis / 12)
# Hijaz on D: D Eb F# G A Bb C D
sc = {0: 0, 1: 1, 2: 4, 3: 5, 4: 7, 5: 8, 6: 10, 7: 12}
motif = [(4, 1), (3, .5), (2, .5), (3, 1), (2, .5), (1, .5), (2, 1), (0, 1),   # A G F# G F# Eb F# D
         (2, .5), (3, .5), (4, 1), (5, .5), (4, .5), (3, 1), (2, .5), (1, .5), (0, 2)]
x = 0.0; i = 0
while x < total:
    deg, dur = motif[i % len(motif)]
    add(oud(hz(sc[deg]) * 2, 1.1), x, .32, -.15)
    if dur >= 1: add(oud(hz(sc[deg]) * 2, .5), x + b * .5, .12, -.15)  # tremolo pick
    x += dur * b; i += 1
# maqsum: D T - T D - T -  (eighths)
pat = ['D', 'T', None, 'T', 'D', None, 'T', None]
x = 0.0; k = 0
while x < total:
    p = pat[k % 8]
    if p == 'D': add(doum(), x, .55, .1)
    elif p == 'T': add(tek(), x, .22, .2)
    if k % 2: add(tek(), x + b * .25, .06, .3)  # ghost
    x += b / 2; k += 1
t = np.arange(n) / SR
drone = (np.sin(2 * np.pi * D / 2 * t) + .5 * np.sin(2 * np.pi * D * 3 / 4 * t) + .3 * np.sin(2 * np.pi * D * t)) * .05
L += drone; R += drone
mix = np.stack([L, R], 1)[: int(SR * total)]
tt = np.arange(len(mix)) / SR
mix *= np.interp(tt, [0, .04, total - .5, total], [0, 1, 1, 0])[:, None]
mix = mix / (np.abs(mix).max() + 1e-9) * .89
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('ok', out)
