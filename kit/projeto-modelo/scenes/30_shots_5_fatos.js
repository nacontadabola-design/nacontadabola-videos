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
    s01: { still: true, items: [
      { t: 'FINAL AMANHÃ', size: 120, color: INK },
      { duel: ['Grêmio', 'x', 'Palmeiras'] },
      { t: '5 FATOS', size: 250, color: GREEN, slam: 0.05 },
      { t: 'que você precisa saber', size: 66, color: INK, font: 'sans' } ] },
    s02: { items: [
      { t: 'Copa do Brasil', size: 110 },
      { t: 'domingo, 16h', size: 150, color: Y, slam: 0.5 },
      { t: 'Mané Garrincha, Brasília', size: 60, font: 'sans' } ] },
    s03: { panel: Y, items: [ { t: 'FATO 1', size: 220, color: INK, slam: 0.15 } ] },
    s04: { items: [
      { t: '1ª', size: 420, color: Y, slam: 0.3 },
      { t: 'final em jogo único', size: 90 },
      { t: 'da história da Copa do Brasil', size: 56, font: 'sans' } ] },
    s05: { items: [
      { t: 'Campo neutro', size: 130, color: INK },
      { t: 'cada torcida com', size: 64, color: INK, font: 'sans' },
      { t: '50%', size: 320, color: GREEN, slam: 0.6 },
      { t: 'dos ingressos', size: 64, color: INK, font: 'sans' } ] },
    s06: { items: [ { t: 'FATO 2', size: 220, color: Y, slam: 0.15 } ] },
    s07: { items: [
      { t: 'Empatou?', size: 160 },
      { t: 'Sem prorrogação.', size: 100, color: Y, slam: 0.6 },
      { t: 'Direto para os pênaltis.', size: 66, font: 'sans' } ] },
    s08: { panel: Y, items: [ { t: 'FATO 3', size: 220, color: INK, slam: 0.15 } ] },
    s09: { items: [
      { badge: 'Grêmio', size: 110 },
      { t: '5', size: 380, color: '#0D80BF', slam: 0.5 },
      { t: 'títulos do Grêmio', size: 90, color: INK },
      { t: '1989, 1994, 1997, 2001, 2016', size: 54, color: INK, font: 'sans' } ] },
    s10: { items: [
      { t: 'Se ganhar,', size: 110 },
      { t: '6', size: 380, color: Y, slam: 0.5 },
      { t: 'e iguala o maior campeão:', size: 56, font: 'sans' },
      { badge: 'Cruzeiro', size: 90 } ] },
    s11: { items: [
      { badge: 'Palmeiras', size: 110 },
      { t: '4', size: 380, color: Y, slam: 0.5 },
      { t: 'títulos do Palmeiras', size: 90 },
      { t: '1998, 2012, 2015, 2020', size: 56, font: 'sans' } ] },
    s12: { items: [ { t: 'FATO 4', size: 220, color: Y, slam: 0.15 } ] },
    s13: { items: [
      { t: 'É revanche', size: 140, color: Y },
      { t: 'a final de 2020', size: 64, font: 'sans' },
      { t: 'Ida, Porto Alegre', size: 48, font: 'sans', muted: true },
      { duel: ['Grêmio', '0 x 1', 'Palmeiras'] },
      { t: 'Volta, São Paulo', size: 48, font: 'sans', muted: true },
      { duel: ['Palmeiras', '2 x 0', 'Grêmio'] } ] },
    s14: { items: [
      { t: '3 x 0', size: 340, color: '#006437', slam: 0.4 },
      { t: 'no agregado,', size: 66, color: INK, font: 'sans' },
      { t: 'tetra do Palmeiras', size: 90, color: INK } ] },
    s15: { panel: Y, items: [ { t: 'FATO 5', size: 220, color: INK, slam: 0.15 } ] },
    s16: { items: [
      { t: 'O árbitro', size: 110 },
      { t: 'Bruno Arleu', size: 140, color: Y, slam: 0.5 },
      { t: 'apitou a volta de 2020', size: 62, font: 'sans' },
      { t: 'e apita a final de amanhã', size: 62, font: 'sans' } ] },
    s17: { items: [
      { t: 'No banco:', size: 64, color: INK, font: 'sans' },
      { t: 'Renato', size: 150, color: '#0D80BF' },
      { t: 'x', size: 100, color: INK },
      { t: 'Abel', size: 150, color: '#006437', slam: 0.6 },
      { t: 'Palmeiras vem do tetra da Libertadores', size: 46, color: INK, font: 'sans' } ] },
    s18: { panel: Y, items: [
      { t: 'Quem leva?', size: 170, color: INK },
      { duel: ['Grêmio', 'ou', 'Palmeiras'], slam: 0.9, dark: true },
      { t: 'Comenta: GRE ou PAL', size: 66, color: INK, font: 'sans' } ] },
    s19: { items: [
      { icon: true },
      { t: 'Futebol brasileiro', size: 84, color: INK },
      { t: 'em números', size: 84, color: GREEN },
      { t: '@nacontadabola', size: 80, color: GREEN },
      { t: 'Fontes: CNN Brasil, Gazeta Esportiva e GCMais', size: 34, color: INK, font: 'sans', muted: true } ] },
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
