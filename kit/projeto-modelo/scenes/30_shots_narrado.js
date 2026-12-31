// Na Conta da Bola: video dinamico NARRADO em tomadas curtas. As tomadas vem de CUES.data.shots
// (gerado por build.py junto com a narracao). Cada tomada tem a legenda queimada da fala (cap).
(function () {
  const C = CUES;
  const K = (window.BRAND && window.BRAND.colores) || {};
  const Y = K.acento || '#FFD23F', INK = K.tinta || '#0B1F17', GREEN = K.primario || '#1E9E5A';
  const RED = '#E5484D';
  const COL = { Y, INK, GREEN, RED, W: '#fff' };
  const sc = (id) => C.scenes.find((s) => s.id === id);
  const SHOTS = C.data.shots;
  const box = (parent, css, cls = '', html = '') => L.css(L.el('div', cls, parent, html), css);

  function buildItem(col, it, light) {
    const fg = COL[it.color] || it.color || (light ? INK : '#fff');
    if (it.t != null) {
      const font = it.font === 'sans' ? 'sans' : 'display';
      return box(col, { fontSize: `${it.size}px`, color: it.muted ? (light ? 'rgba(11,31,23,0.65)' : 'rgba(255,255,255,0.72)') : fg,
        fontWeight: '800', lineHeight: '1.02', textAlign: 'center', whiteSpace: 'nowrap' }, font, it.t);
    }
    if (it.badge) {
      const w = box(col, { display: 'flex', justifyContent: 'center' });
      window.makeClub(w, it.badge, { size: it.size || 110 });
      return w;
    }
    if (it.badges) {
      const w = box(col, { display: 'flex', justifyContent: 'center', gap: '30px' });
      it.badges.forEach((b) => window.makeClub(w, b, { size: it.size || 90 }));
      return w;
    }
    if (it.bars) {
      // barras horizontais: [[clube, valor], ...]; crescem no render (el._bars)
      const max = it.max || Math.max(...it.bars.map((b) => b[1]));
      const wrap = box(col, { display: 'flex', flexDirection: 'column', gap: `${it.gap || 22}px`, width: '900px' });
      wrap._bars = [];
      it.bars.forEach(([club, v], i) => {
        const clubOk = !!window.clubInfo(club);
        const info = window.clubInfo(club) || { cor1: (it.hi && it.hi.includes(club)) ? (light ? RED : Y) : (light ? GREEN : '#F2F2F2') };
        const dark = (h) => { const x = parseInt(h.slice(1), 16); return ((x >> 16) * 0.3 + ((x >> 8) & 255) * 0.59 + (x & 255) * 0.11) < 60; };
        let barCol = info.cor1; if (dark(barCol) && !light) barCol = '#F2F2F2';
        const row = box(wrap, { display: 'flex', alignItems: 'center', gap: '20px', height: `${it.h || 96}px` });
        if (clubOk) window.makeClub(row, club, { size: it.h || 96 });
        else box(row, { fontSize: `${(it.h || 96) * 0.7}px`, color: light ? INK : '#fff', width: `${it.labelW || 190}px`, flexShrink: '0', whiteSpace: 'nowrap' }, 'display', club);
        const track = box(row, { flex: '1', height: `${(it.h || 96) * 0.62}px`, position: 'relative' });
        const bar = box(track, { position: 'absolute', left: '0', top: '0', height: '100%', width: '0px', background: barCol, borderRadius: '10px',
          border: dark(info.cor1) && light ? '0' : `3px solid ${light ? 'rgba(11,31,23,0.25)' : 'rgba(255,255,255,0.35)'}` });
        const num = box(row, { fontSize: `${(it.h || 96) * 0.82}px`, color: it.hi && it.hi.includes(club) ? (light ? RED : Y) : (light ? INK : '#fff'),
          width: `${it.numW || 130}px`, textAlign: 'right', flexShrink: '0', whiteSpace: 'nowrap' }, 'display', '0');
        wrap._bars.push({ bar, num, v, full: (it.barW || 420) * v / max, i });
      });
      return wrap;
    }
    if (it.icon) {
      const img = L.el('img', '', col);
      img.src = 'brand/assets/icone-claro.svg';
      L.css(img, { width: '230px', height: '230px' });
      return img;
    }
    if (it.duel) {
      const [a, s, b] = it.duel;
      const row = box(col, { display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '26px' });
      window.makeClub(row, a, { size: 104 });
      box(row, { fontSize: '120px', color: light ? INK : Y, whiteSpace: 'nowrap' }, 'display', s);
      window.makeClub(row, b, { size: 104 });
      return row;
    }
  }

  Object.keys(SHOTS).forEach((id) => {
    const S = sc(id), D = SHOTS[id];
    const light = S.bg === 'claro' || !!D.panel;
    let panel, cam, cap, items = [];
    registerScene({
      id, pre: 0, post: 0.05,
      build(root) {
        if (D.panel) panel = box(root, { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px', background: COL[D.panel] || D.panel });
        cam = box(root, { position: 'absolute', left: '0', top: '230px', width: '1080px', height: '1150px', display: 'flex', flexDirection: 'column',
          alignItems: 'center', justifyContent: 'center', gap: '30px' });
        D.items.forEach((it) => items.push({ it, el: buildItem(cam, it, light) }));
        if (D.cap && !D.nocap) {
          cap = box(root, { position: 'absolute', left: '90px', width: '900px', top: '1410px', display: 'flex', justifyContent: 'center' });
          box(cap, { fontSize: '46px', lineHeight: '1.18', fontWeight: '800', textAlign: 'center', padding: '14px 26px', borderRadius: '22px',
            color: light ? '#fff' : INK, background: light ? 'rgba(11,31,23,0.88)' : 'rgba(255,255,255,0.94)' }, 'sans', D.cap);
        }
      },
      render(tl, t) {
        const dur = S.end - S.start, u = t - S.start;
        const zin = L.ease.outQuint(L.seg(u, 0, 0.22));
        const zout = L.ease.inCubic(L.seg(u, dur - 0.16, dur));
        let shake = 0;
        items.forEach(({ it }) => { if (it.slam != null) { const k = u - it.slam; if (k > 0 && k < 0.35) shake = Math.max(shake, (1 - k / 0.35) * 14); } });
        const sx = shake ? Math.sin(u * 90) * shake : 0, sy = shake ? Math.cos(u * 77) * shake * 0.6 : 0;
        const first = D.still && u < 0.05;
        L.tf(cam, { s: 1 + 0.07 * (u / dur), x: sx, y: (first ? 0 : (1 - zin) * 260) - zout * 300 + sy, blur: first ? 0 : (1 - zin) * 10 + zout * 12, o: first ? 1 : Math.min(1, 0.35 + zin * 1.4) * (1 - 0.7 * zout) });
        if (panel) L.tf(panel, { o: 1 - zout });
        if (cap) L.tf(cap, { o: D.still ? 1 - zout : Math.min(1, L.seg(u, 0.05, 0.18)) * (1 - zout), y: D.still ? 0 : (1 - L.ease.outQuint(L.seg(u, 0.05, 0.3))) * 30 });
        items.forEach(({ it, el }, i) => {
          if (el._bars) el._bars.forEach((b) => {
            const p = D.still ? 1 : L.ease.outCubic(L.seg(u, 0.15 + b.i * (it.stagger || 0.08), 0.15 + b.i * (it.stagger || 0.08) + (it.grow || 1.0)));
            b.bar.style.width = `${b.full * p}px`; b.num.textContent = Math.round(b.v * p).toLocaleString('pt-BR');
          });
          if (it.slam != null && D.still && it.slam < 0.1) { L.tf(el, { s: 1 + 0.03 * Math.sin(u * 7), o: 1 }); return; }
          if (it.slam != null) {
            const k = L.seg(u, it.slam, it.slam + 0.28);
            const sp = L.springIn(t, S.start + it.slam, 5, 0.45);
            const before = u < it.slam;
            L.tf(el, { s: before ? 0 : 1.7 - 0.7 * Math.min(1, sp), o: before ? 0 : Math.min(1, k * 3) });
            return;
          }
          const at = D.still ? 0 : i * 0.1;
          const p = D.still ? 1 : L.ease.outBack(L.seg(u, at, at + 0.3));
          L.tf(el, { y: (1 - p) * 70, o: D.still ? 1 : (i === 0 ? 1 : Math.min(1, L.seg(u, at, at + 0.12))) });
        });
      },
    });
  });
})();
