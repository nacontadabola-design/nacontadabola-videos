// Na Conta da Bola: video dinamico em tomadas curtas (2 a 3 s), com entrada em chicote,
// zoom continuo, numeros que batem com impacto e tremida. Cada tomada = uma cena do roteiro.
(function () {
  const C = CUES;
  const K = (window.BRAND && window.BRAND.colores) || {};
  const Y = K.acento || '#FFD23F', INK = K.tinta || '#0B1F17', GREEN = K.primario || '#1E9E5A';
  const HOT = '#FF8A3D', RED = '#E5484D';
  const sc = (id) => C.scenes.find((s) => s.id === id);

  // ── Tomadas ──────────────────────────────────────────────
  // tipos: t (texto), badge (selo), duel (selo placar selo), rows (tabela curta), gap (espaco)
  const SHOTS = {
    s01: { panel: Y, still: true, items: [ { t: 'TOP 5', size: 200, color: INK, slam: 0.05 }, { t: 'ARTILHEIROS', size: 140, color: INK }, { t: 'da história do Brasileirão', size: 64, color: INK, font: 'sans' }, { t: 'Acerta os 5?', size: 90, color: GREEN } ] },
    s02: { items: [ { t: 'Você tem', size: 100 }, { t: '3 segundos', size: 150, color: Y }, { t: 'para cada um.', size: 70, font: 'sans' } ] },
    a5: { items: [ { t: 'Quem é o 5º?', size: 110 }, { t: '135 gols', size: 190, color: Y }, { t: 'jogou de 1971 a 1989', size: 58, font: 'sans', muted: true }, { count: true } ] },
    r5: { items: [ { t: 'ZICO', size: 210, slam: 0.3 }, { t: '5º · 135 gols', size: 62, font: 'sans' } ] },
    a4: { items: [ { t: 'Quem é o 4º?', size: 110 }, { t: '153 gols', size: 190, color: Y }, { t: 'jogou de 1992 a 2008', size: 58, font: 'sans', muted: true }, { count: true } ] },
    r4: { items: [ { t: 'EDMUNDO', size: 210, slam: 0.3 }, { t: '4º · 153 gols', size: 62, font: 'sans' } ] },
    a3: { items: [ { t: 'Quem é o 3º?', size: 110 }, { t: '154 gols', size: 190, color: Y }, { t: 'jogou de 1985 a 2007', size: 58, font: 'sans', muted: true }, { count: true } ] },
    r3: { items: [ { t: 'ROMÁRIO', size: 210, slam: 0.3 }, { t: '3º · 154 gols', size: 62, font: 'sans' } ] },
    a2: { items: [ { t: 'Quem é o 2º?', size: 110 }, { t: '158 gols', size: 190, color: Y }, { t: 'jogou de 2004 a 2022', size: 58, font: 'sans', muted: true }, { count: true } ] },
    r2: { items: [ { t: 'FRED', size: 210, slam: 0.3 }, { t: '2º · 158 gols', size: 62, font: 'sans' } ] },
    a1: { items: [ { t: 'Quem é o 1º?', size: 110 }, { t: '190 gols', size: 190, color: Y }, { t: 'jogou de 1971 a 1992', size: 58, font: 'sans', muted: true }, { count: true } ] },
    r1: { panel: Y, items: [ { t: 'ROBERTO', size: 170, color: INK, slam: 0.3 }, { t: 'DINAMITE', size: 170, color: INK }, { t: '1º · 190 gols', size: 66, color: INK, font: 'sans' } ] },
    f1: { items: [ { t: '190 gols', size: 170, color: Y }, { t: 'em 328 jogos', size: 100 } ] },
    f2: { items: [ { t: '32', size: 380, color: Y, slam: 0.35 }, { t: 'gols de vantagem', size: 76 }, { t: 'para o 2º colocado', size: 60, font: 'sans', muted: true } ] },
    s16: { panel: Y, items: [ { t: 'Quantos', size: 150, color: INK }, { t: 'você acertou?', size: 120, color: INK }, { t: 'Comenta: 0 a 5', size: 70, color: INK, font: 'sans' } ] },
    s17: { items: [ { icon: true }, { t: 'Futebol brasileiro', size: 84, color: INK }, { t: 'em números', size: 84, color: GREEN }, { t: '@nacontadabola', size: 80, color: GREEN } ] },
  };

  const box = (parent, css, cls = '', html = '') => L.css(L.el('div', cls, parent, html), css);

  function buildItem(col, it, light) {
    const fg = it.color || (light ? INK : '#fff');
    if (it.t != null) {
      const font = it.font === 'sans' ? 'sans' : 'display';
      return box(col, { fontSize: `${it.size}px`, color: it.muted ? (light ? 'rgba(11,31,23,0.65)' : 'rgba(255,255,255,0.72)') : fg,
        fontWeight: font === 'sans' ? '800' : '800', lineHeight: '1.02', textAlign: 'center', whiteSpace: 'nowrap' }, font, it.t);
    }
    if (it.count) {
      const ring = box(col, { width: '200px', height: '200px', borderRadius: '50%', border: `10px solid ${Y}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '120px', color: '#fff', boxSizing: 'border-box' }, 'display', '3');
      return ring;
    }
    if (it.badge) {
      const w = box(col, { display: 'flex', justifyContent: 'center' });
      window.makeClub(w, it.badge, { size: it.size });
      return w;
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
      box(row, { fontSize: s.length > 3 ? '150px' : '90px', color: it.dark || light ? INK : Y, whiteSpace: 'nowrap' }, 'display', s);
      window.makeClub(row, b, { size: 104 });
      return row;
    }
    if (it.rows) {
      const tab = box(col, { display: 'flex', flexDirection: 'column', gap: '16px', width: '860px' });
      it.rows.forEach((r) => {
        if (!r) {
          box(tab, { height: '62px', borderTop: `6px dashed ${RED}`, color: RED, fontSize: '40px', fontWeight: '800', textAlign: 'center', paddingTop: '10px', letterSpacing: '0.08em' }, 'sans', 'LINHA DA QUEDA');
          return;
        }
        const rr = box(tab, { display: 'flex', alignItems: 'center', gap: '24px', height: '118px', padding: '0 30px', borderRadius: '26px', background: 'rgba(0,0,0,0.25)' });
        window.makeClub(rr, r[0], { size: 64 });
        box(rr, { flex: '1', fontSize: '54px', fontWeight: '800', color: '#fff' }, 'sans', r[0]);
        box(rr, { fontSize: '84px', color: '#fff' }, 'display', r[1]);
      });
      return tab;
    }
  }

  Object.keys(SHOTS).forEach((id) => {
    const S = sc(id), D = SHOTS[id];
    const light = S.bg === 'claro';
    let panel, cam, items = [];
    registerScene({
      id, pre: 0, post: 0.05,
      build(root) {
        if (D.panel) panel = box(root, { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px', background: D.panel });
        cam = box(root, { position: 'absolute', left: '0', top: '260px', width: '1080px', height: '1280px', display: 'flex', flexDirection: 'column',
          alignItems: 'center', justifyContent: 'center', gap: '34px' });
        D.items.forEach((it) => items.push({ it, el: buildItem(cam, it, light || !!D.panel) }));
      },
      render(tl, t) {
        const dur = S.end - S.start, u = t - S.start;
        // camera: zoom continuo + chicote de entrada e saida
        const zin = L.ease.outQuint(L.seg(u, 0, 0.22));
        const zout = L.ease.inCubic(L.seg(u, dur - 0.16, dur));
        let shake = 0;
        items.forEach(({ it }) => { if (it.slam != null) { const k = u - it.slam; if (k > 0 && k < 0.35) shake = Math.max(shake, (1 - k / 0.35) * 14); } });
        const sx = shake ? Math.sin(u * 90) * shake : 0, sy = shake ? Math.cos(u * 77) * shake * 0.6 : 0;
        const first = D.still && u < 0.05;
        L.tf(cam, { s: 1 + 0.07 * (u / dur), x: sx, y: (first ? 0 : (1 - zin) * 260) - zout * 300 + sy, blur: first ? 0 : (1 - zin) * 10 + zout * 12, o: first ? 1 : Math.min(1, 0.35 + zin * 1.4) * (1 - 0.7 * zout) });
        if (panel) L.tf(panel, { o: 1 - zout });
        // itens: escada de 0,12 s; slams batem grandes
        items.forEach(({ it, el }, i) => {
          if (it.slam != null && D.still && it.slam < 0.1) {
            L.tf(el, { s: 1 + 0.03 * Math.sin(u * 7), o: 1 });
            return;
          }
          if (it.slam != null) {
            const k = L.seg(u, it.slam, it.slam + 0.28);
            const sp = L.springIn(t, S.start + it.slam, 5, 0.45);
            const before = u < it.slam && !(D.still && it.slam < 0.1);
            L.tf(el, { s: before ? 0 : 1.7 - 0.7 * Math.min(1, sp), o: before ? 0 : Math.min(1, k * 3) });
            return;
          }
          if (it.count) {
            const k = u - 0.9;
            const n = k < 0 ? 3 : Math.max(1, 3 - Math.floor(k));
            el.textContent = String(n);
            const ph = k < 0 ? 0 : k - Math.floor(k);
            L.tf(el, { s: 1 + 0.25 * Math.max(0, 1 - ph * 4), o: Math.min(1, L.seg(u, 0.4, 0.55)) });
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
