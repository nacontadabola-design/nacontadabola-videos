#!/usr/bin/env python3
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import synth as S  # noqa: E402

C = S.load_cues(); G = S.grid(C); EV = C['events']; DUR = C['duration']
LV = {'music': -4.0, 'pop': -8.0, 'whoosh': -15.0, 'riser': -19.0, 'logo': -1.0, 'blip': -14.0, 'impact': -6.0}

def whoosh_to(mx, t, i):
    d = 0.24
    if t - d > 0:
        mx.add('sfx', S.whoosh(d - 0.02, 900, 4200, f'w{i}', peak_at=0.9, a_pow=1.6, d_pow=0.6), t - d, LV['whoosh'], 0.0)

def popat(mx, t, label, note='G5', gain=0.0):
    mx.hit('sfx', S.pop(S.nf(note), label, tau=0.05, glide=0.6), t, label, (500, 3000),
           gain_db=LV['pop'] + gain, send={'room': 0.15}, duck=(3.0, 0.01, 0.06, 0.15))

def score(mx):
    slams = EV['slams']
    S.groove(mx, G, 0.0, DUR - 0.5, chords=('Am', 'F', 'C', 'G'), level=LV['music'], kick_skip=slams)
    notes = ['C5', 'D5', 'E5', 'G5', 'A5', 'C6']
    for i, scn in enumerate(C['scenes']):
        t = scn['start']
        if t > 0.3:
            whoosh_to(mx, t + 0.02, i)
        popat(mx, t + 0.1, f'cut{i}', notes[i % len(notes)], gain=-2.0)
    for i, t in enumerate(slams):
        if t > 0.5:
            r0 = max(0.0, t - 0.5)
            mx.add('trans', S.riser(t - 0.06 - r0, f'riser{i}'), r0, LV['riser'], 0.0, {'hall': 0.15})
        S.logo_hit(mx, t, f'slam{i}', big=False, gain_db=LV['impact'])
        mx.duck.append((t, 5.0, 0.01, 0.25, 0.4))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--quick', action='store_true'); a = ap.parse_args()
    mx = S.Mixer(DUR); score(mx)
    total, stems = S.mixdown(mx, fade_out=(DUR - 1.5, DUR))
    res = S.finish(mx, total, stems, C, quick=a.quick)
    if not a.quick and not res['ok']:
        sys.exit(1)

if __name__ == '__main__':
    main()
