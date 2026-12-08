#!/usr/bin/env python3
"""Gera narracao (Kokoro pm_alex), roteiro.yaml e cena dinamica a partir de um spec.
Uso: python3 build.py <projeto> <spec.py>"""
import sys, json, re, importlib.util
from pathlib import Path
import numpy as np, soundfile as sf, yaml

proj = Path(sys.argv[1]).resolve(); spec_p = Path(sys.argv[2]).resolve()
sp = importlib.util.spec_from_file_location('spec', spec_p); spec = importlib.util.module_from_spec(sp); sp.loader.exec_module(spec)
SHOTS = spec.SHOTS
from kokoro_onnx import Kokoro
K = Kokoro('/tmp/claude-0/sp/kokoro.onnx', '/tmp/claude-0/sp/voices.bin')

def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    return a[max(0, idx[0] - 240): idx[-1] + 1200] if len(idx) else a

clips = []; t = 0.0; scenes = []; shots_js = {}; slams = []; nums = set()
for i, sh in enumerate(SHOTS):
    sid = f's{i+1:02d}'
    a, sr = K.create(sh['say'], voice='pm_alex', speed=getattr(spec, 'SPEED', 1.15), lang='pt-br')
    a = trim(a)
    lead = 0.0 if i == 0 else 0.08
    vl = len(a) / sr
    dur = max(sh.get('min', 2.2), lead + vl + 0.22)
    if dur > 4.3: print(f'AVISO {sid} longo: {dur:.2f}s  "{sh["say"]}"')
    dur = round(dur * 30) / 30
    clips.append((t + lead, a, sr))
    scenes.append({'id': sid, 'start': round(t, 4), 'end': round(t + dur, 4), 'bg': sh.get('bg', 'escuro')})
    d = {k: v for k, v in sh.items() if k not in ('say', 'bg', 'min')}
    d['cap'] = sh.get('cap', sh['say'])
    shots_js[sid] = d
    for it in sh['items']:
        if 'slam' in it: slams.append(round(t + it['slam'], 4))
        for k in ('t',):
            if k in it: nums.update(re.findall(r'[\d][\d.,%ºª/x ]*', str(it[k])))
    nums.update(re.findall(r'[\d][\d.,%ºª/]*', d['cap']))
    t += dur
total = round(t, 3)
print('duracao', total, 'cenas', len(scenes))
# narracao 48k
n = int(total * 48000) + 48000
voz = np.zeros(n)
spans = []
for t0, a, sr in clips:
    x = np.interp(np.arange(0, len(a) * 48000 / sr) * sr / 48000, np.arange(len(a)), a)
    i0 = int(t0 * 48000); voz[i0:i0 + len(x)] += x[: n - i0]
    spans.append([round(t0, 3), round(t0 + len(x) / 48000, 3)])
(proj / 'audio').mkdir(exist_ok=True)
sf.write(proj / 'audio' / 'narracao.wav', voz[: int(total * 48000)], 48000)
rot = {'name': spec.NAME, 'duration': total, 'fps': 30, 'bpm': 120, 'cover': 0.0,
       'scenes': scenes, 'events': {'slams': slams}, 'words': [],
       'data': {'shots': shots_js, 'voz': spans},
       'numeros_ok': sorted({x.strip() for x in nums if x.strip()} | set(getattr(spec, 'NUMS', [])), key=len, reverse=True)}
(proj / 'roteiro.yaml').write_text(yaml.safe_dump(rot, allow_unicode=True, sort_keys=False, width=200))
print('ok')
