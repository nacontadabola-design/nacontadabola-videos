// Ultima rodada minuto a minuto: tabela dos 4 ameacados que se reordena a cada gol.
(function () {
  const C = CUES, E = C.events;
  const K = (window.BRAND && window.BRAND.colores) || {};
  const Y = K.acento || '#FFD23F', RED = '#E5484D';
  const S = C.scenes.find((s) => s.id === 'vivo');

  // ordem (de cima para baixo) e pontos ao vivo em cada momento; as 2 de baixo estao no Z4
  const EVENTS = [
    { clock: 'INÍCIO', l1: 'Dez jogos ao mesmo tempo', l2: 'às 21h30', order: [['Mirassol', 44], ['Botafogo', 43], ['Internacional', 41], ['Grêmio', 41]] },
    { clock: "1T 3'", l1: 'Santos 1x0 Botafogo', l2: 'na Vila Belmiro', order: [['Mirassol', 44], ['Botafogo', 43], ['Internacional', 41], ['Grêmio', 41]] },
    { clock: "1T 23'", l1: 'Inter 1x0 Cruzeiro!', l2: 'O Botafogo cai para o Z4', order: [['Internacional', 44], ['Mirassol', 44], ['Botafogo', 43], ['Grêmio', 41]] },
    { clock: "1T 27'", l1: 'Santos já faz 3x0', l2: 'três gols de Cebolinha', order: [['Internacional', 44], ['Mirassol', 44], ['Botafogo', 43], ['Grêmio', 41]] },
    { clock: "2T 14'", l1: 'Cruzeiro empata: 1x1', l2: 'O Inter volta para o Z4', order: [['Mirassol', 44], ['Botafogo', 43], ['Internacional', 42], ['Grêmio', 41]] },
    { clock: "2T 22'", l1: 'Grêmio 1x0 e Cruzeiro 2x1', l2: 'Grêmio sai, Botafogo entra', order: [['Grêmio', 44], ['Mirassol', 44], ['Botafogo', 43], ['Internacional', 41]] },
    { clock: "2T 31'", l1: 'Carbonero empata: 2x2', l2: 'Inter ainda precisa de um gol', order: [['Grêmio', 44], ['Mirassol', 44], ['Botafogo', 43], ['Internacional', 42]] },
    { clock: 'ACRÉSCIMOS', l1: 'Wesley: Cruzeiro 3x2', l2: 'Acabou para o Inter', order: [['Grêmio', 44], ['Mirassol', 44], ['Botafogo', 43], ['Internacional', 41]] },
    { clock: 'FIM', l1: 'Botafogo e Inter', l2: 'jogarão a Série B em 2027', order: [['Grêmio', 44], ['Mirassol', 44], ['Botafogo', 43], ['Internacional', 41]], fim: true },
  ];
  const TEAMS = ['Mirassol', 'Botafogo', 'Internacional', 'Grêmio'];
  const ROW_Y0 = 860, ROW_H = 184;

  const box = (parent, css, cls = '', html = '') => L.css(L.el('div', cls, parent, html), Object.assign({ position: 'absolute' }, css));
  let head, dot, clock, l1, l2, line, rows = {};

  function idx(t) { let k = 0; E.ev.forEach((at, i) => { if (t >= at) k = i; }); return k; }
  function slotOf(ev, team) { return EVENTS[ev].order.findIndex((r) => r[0] === team); }
  function ptsOf(ev, team) { return EVENTS[ev].order.find((r) => r[0] === team)[1]; }

  registerScene({
    id: 'vivo', post: 0.05,
    build(root) {
      head = box(root, { left: '0', width: '1080px', top: '300px', textAlign: 'center', fontSize: '46px', fontWeight: '800', color: '#fff', letterSpacing: '0.08em' }, 'sans', 'ÚLTIMA RODADA · AO VIVO');
      dot = box(root, { left: '130px', top: '312px', width: '26px', height: '26px', borderRadius: '50%', background: RED });
      clock = box(root, { left: '0', width: '1080px', top: '400px', textAlign: 'center', fontSize: '170px', color: Y }, 'display', '');
      l1 = box(root, { left: '0', width: '1080px', top: '620px', textAlign: 'center', fontSize: '76px', color: '#fff', whiteSpace: 'nowrap' }, 'display', '');
      l2 = box(root, { left: '0', width: '1080px', top: '720px', textAlign: 'center', fontSize: '52px', fontWeight: '700', color: 'rgba(255,255,255,0.75)' }, 'sans', '');
      line = box(root, { left: '70px', width: '940px', top: `${ROW_Y0 + 2 * ROW_H - 32}px`, height: '0', borderTop: `6px dashed ${RED}` });
      box(line, { left: '320px', width: '300px', top: '-24px', textAlign: 'center', fontSize: '30px', fontWeight: '800', color: '#fff', background: RED, borderRadius: '999px', padding: '4px 0', letterSpacing: '0.08em' }, 'sans', 'LINHA DA QUEDA');
      TEAMS.forEach((tm) => {
        const r = box(root, { left: '70px', width: '940px', height: `${ROW_H - 26}px`, top: '0', borderRadius: '28px', display: 'flex', alignItems: 'center', gap: '26px', padding: '0 34px', boxSizing: 'border-box', background: 'rgba(255,255,255,0.08)' });
        window.makeClub(r, tm, { size: 70 });
        L.css(L.el('div', 'sans', r, tm), { flex: '1', fontSize: '56px', fontWeight: '800', color: '#fff' });
        const pts = L.css(L.el('div', 'display', r, ''), { fontSize: '92px', color: '#fff' });
        const stamp = box(r, { right: '170px', top: '36px', padding: '6px 18px', borderRadius: '12px', background: RED, color: '#fff', fontSize: '36px', fontWeight: '800', opacity: '0' }, 'sans', 'SÉRIE B');
        rows[tm] = { r, pts, stamp };
      });
    },
    render(tl, t) {
      const k = idx(t), at = E.ev[k], u = t - at;
      const ev = EVENTS[k], prev = EVENTS[Math.max(0, k - 1)];
      const intro = L.ease.outQuint(L.seg(t, S.start, S.start + 0.3));
      L.tf(head, { o: intro });
      L.tf(dot, { o: 0.4 + 0.6 * Math.abs(Math.sin(t * 4)) });
      // relogio e textos batem a cada evento
      clock.textContent = ev.clock; l1.textContent = ev.l1; l2.textContent = ev.l2;
      const sp = L.springIn(t, at, 5, 0.5);
      L.tf(clock, { s: 1.5 - 0.5 * Math.min(1, sp), o: Math.min(1, u * 6) });
      const p1 = L.ease.outBack(L.seg(u, 0.1, 0.45));
      L.tf(l1, { y: (1 - p1) * 60, o: Math.min(1, L.seg(u, 0.1, 0.2)) });
      const p2 = L.ease.outBack(L.seg(u, 0.25, 0.6));
      L.tf(l2, { y: (1 - p2) * 60, o: Math.min(1, L.seg(u, 0.25, 0.35)) });
      L.tf(line, { o: intro });
      // linhas trocam de lugar em 0,7 s depois do lance
      const m = L.ease.inOutCubic(L.seg(u, 0.5, 1.2));
      const shake = u > 0 && u < 0.35 && k > 0 ? (1 - u / 0.35) * 10 : 0;
      TEAMS.forEach((tm) => {
        const a = slotOf(k > 0 ? k - 1 : 0, tm), b = slotOf(k, tm);
        const slot = a + (b - a) * m;
        const y = ROW_Y0 + slot * ROW_H;
        const inZone = b >= 2;
        const moved = a !== b;
        const o = rows[tm];
        o.r.style.top = `${y}px`;
        o.r.style.background = inZone && m > 0.5 ? 'rgba(229,72,77,0.28)' : 'rgba(255,255,255,0.08)';
        const pPrev = ptsOf(k > 0 ? k - 1 : 0, tm), pNow = ptsOf(k, tm);
        o.pts.textContent = String(u < 0.5 ? pPrev : pNow);
        o.pts.style.color = pNow > pPrev && u >= 0.5 ? Y : (pNow < pPrev && u >= 0.5 ? '#FF8A3D' : '#fff');
        const sc = moved ? 1 + 0.06 * Math.sin(Math.PI * m) : 1;
        L.tf(o.r, { s: sc, x: shake ? Math.sin(t * 90) * shake : 0, o: Math.min(1, L.seg(t, S.start + 0.1 + TEAMS.indexOf(tm) * 0.08, S.start + 0.4 + TEAMS.indexOf(tm) * 0.08)) });
        L.tf(o.stamp, { o: ev.fim && inZone ? Math.min(1, L.seg(u, 0.4, 0.6)) : 0, s: ev.fim && inZone ? 1 + 0.4 * (1 - Math.min(1, L.seg(u, 0.4, 0.7))) : 1 });
      });
    },
  });
})();
