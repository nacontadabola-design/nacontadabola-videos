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
    s01: { panel: Y, still: true, items: [
      { t: 'CAIU POR', size: 120, color: INK },
      { t: '1 PONTO', size: 250, color: INK, slam: 0.05 },
      { badge: 'Botafogo', size: 120 },
      { t: 'e está na Série B', size: 70, color: INK, font: 'sans' } ] },
    s02: { items: [
      { t: 'Remo e Chapecoense', size: 88 },
      { t: 'já tinham caído.', size: 66, font: 'sans', muted: true } ] },
    s03: { items: [
      { t: 'Faltavam', size: 100 },
      { t: '2 vagas', size: 220, color: Y },
      { t: 'e 5 times na briga', size: 64, font: 'sans' } ] },
    s04: { items: [
      { t: '21h30', size: 240, color: Y },
      { t: '10 jogos ao mesmo tempo', size: 62, font: 'sans' } ] },
    s05: { items: [
      { t: 'Vila Belmiro', size: 52, font: 'sans', muted: true },
      { duel: ['Santos', '4 x 0', 'Botafogo'], slam: 0.6 } ] },
    s06: { items: [
      { t: 'Mineirão', size: 52, font: 'sans', muted: true },
      { duel: ['Cruzeiro', '3 x 2', 'Internacional'], slam: 0.6 } ] },
    s07: { items: [
      { t: 'Porto Alegre', size: 52, font: 'sans', muted: true },
      { duel: ['Grêmio', '1 x 0', 'Mirassol'], slam: 0.6 } ] },
    s08: { items: [
      { t: '23h04', size: 250, color: Y, slam: 0.35 },
      { t: 'O Grêmio sai do Z4.', size: 66, font: 'sans' },
      { t: 'O Inter entra.', size: 66, font: 'sans', color: HOT } ] },
    s09: { items: [
      { t: 'Como terminou', size: 100 },
      { rows: [['Grêmio', '44'], ['Mirassol', '44'], null, ['Botafogo', '43'], ['Internacional', '41']] } ] },
    s10: { panel: Y, items: [
      { t: '1', size: 520, color: INK, slam: 0.35 },
      { t: 'ponto separou o Botafogo', size: 64, color: INK, font: 'sans' },
      { t: 'da Série A.', size: 64, color: INK, font: 'sans' } ] },
    s11: { items: [
      { t: 'Há 2 anos,', size: 100 },
      { t: 'campeão da', size: 100, color: Y },
      { t: 'Libertadores.', size: 100, color: Y } ] },
    s12: { items: [
      { t: '4º', size: 420, color: Y, slam: 0.35 },
      { t: 'rebaixamento da', size: 66, font: 'sans' },
      { t: 'história do Botafogo', size: 66, font: 'sans' } ] },
    s13: { items: [
      { badge: 'Internacional', size: 110 },
      { t: '2ª queda do Inter', size: 96 },
      { t: 'A 1ª foi em 2016.', size: 62, font: 'sans', muted: true } ] },
    s14: { items: [
      { badge: 'Grêmio', size: 110 },
      { t: 'E o Grêmio?', size: 120, color: INK },
      { t: 'Venceu e fechou com 44 pontos.', size: 56, color: INK, font: 'sans' } ] },
    s15: { items: [
      { t: 'E ainda joga a', size: 76 },
      { t: 'Libertadores 2027', size: 112, color: Y },
      { t: 'como finalista da Copa do Brasil', size: 50, font: 'sans', muted: true } ] },
    s16: { panel: Y, items: [
      { t: 'Qual queda', size: 140, color: INK },
      { t: 'doeu mais?', size: 140, color: INK },
      { duel: ['Botafogo', 'ou', 'Internacional'], slam: 0.9, dark: true },
      { t: 'Comenta: BOT ou INT', size: 60, color: INK, font: 'sans' } ] },
    s17: { items: [
      { icon: true },
      { t: 'Futebol brasileiro', size: 84, color: INK },
      { t: 'em números', size: 84, color: GREEN },
      { t: '@nacontadabola', size: 80, color: GREEN } ] },
  };

  const box = (parent, css, cls = '', html = '') => L.css(L.el('div', cls, parent, html), css);

  function buildItem(col, it, light) {
    const fg = it.color || (light ? INK : '#fff');
    if (it.t != null) {
      const font = it.font === 'sans' ? 'sans' : 'display';
      return box(col, { fontSize: `${it.size}px`, color: it.muted ? (light ? 'rgba(11,31,23,0.65)' : 'rgba(255,255,255,0.72)') : fg,
        fontWeight: font === 'sans' ? '800' : '800', lineHeight: '1.02', textAlign: 'center', whiteSpace: 'nowrap' }, font, it.t);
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
          const at = D.still ? 0 : i * 0.1;
          const p = D.still ? 1 : L.ease.outBack(L.seg(u, at, at + 0.3));
          L.tf(el, { y: (1 - p) * 70, o: D.still ? 1 : (i === 0 ? 1 : Math.min(1, L.seg(u, at, at + 0.12))) });
        });
      },
    });
  });
})();
