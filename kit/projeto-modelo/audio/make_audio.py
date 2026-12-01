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
    hits = [EV['g_quem'], EV['gn_num'], EV['f_logo']]
    S.groove(mx, G, 0.0, DUR - 0.5, chords=('Am', 'F', 'C', 'G'), level=LV['music'], kick_skip=hits)
    n = 0
    for k in ['g_kicker', 'g_times', 'g_vagas', 'c_title', 'c_faltam', 'ch_title', 'p_title', 'gn_intro', 'gn_txt', 'gn_fact', 'f_q', 'f_cta', 'f_handle']:
        t = EV[k]; whoosh_to(mx, t, n); popat(mx, t, k); n += 1
    notes = ['C5', 'E5', 'G5', 'A5', 'C6']
    for i, t in enumerate(EV['c_cards']):
        whoosh_to(mx, t, n); popat(mx, t, f'card{i}', notes[i]); n += 1
    for grp in ('ch_rows', 'p_rows'):
        for i, t in enumerate(EV[grp]):
            whoosh_to(mx, t, n); popat(mx, t, f'{grp}{i}', notes[i]); n += 1
    # impactos: Quem cai? e 58,1%
    for t, lab in [(EV['g_quem'], 'quem'), (EV['gn_num'], 'num')]:
        r0 = max(0.0, t - 0.9)
        mx.add('trans', S.riser(t - 0.06 - r0, f'riser_{lab}'), r0, LV['riser'], 0.0, {'hall': 0.15})
        S.logo_hit(mx, t, lab, big=False, gain_db=LV['impact'])
        mx.duck.append((t, 5.0, 0.01, 0.3, 0.5))
    t = EV['f_logo']
    r0 = t - 1.0
    mx.add('trans', S.riser(t - 0.06 - r0, 'riser_logo'), r0, LV['riser'], 0.0, {'hall': 0.15})
    S.logo_hit(mx, t, 'logo', big=True, gain_db=LV['logo'])
    mx.duck.append((t, 6.0, 0.01, 0.4, 0.6))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--quick', action='store_true'); a = ap.parse_args()
    mx = S.Mixer(DUR); score(mx)
    total, stems = S.mixdown(mx, fade_out=(DUR - 1.5, DUR))
    res = S.finish(mx, total, stems, C, quick=a.quick)
    if not a.quick and not res['ok']:
        sys.exit(1)

if __name__ == '__main__':
    main()
