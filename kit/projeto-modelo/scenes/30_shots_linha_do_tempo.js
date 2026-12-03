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
    r01: { still: true, items: [
      { badge: 'Grêmio', size: 100 },
      { t: '"QUERIAM UM', size: 120 },
      { t: 'SUPER-HOMEM?"', size: 128, color: Y, slam: 0.05 },
      { t: 'Renato Gaúcho, depois de salvar o Grêmio', size: 48, font: 'sans', muted: true } ] },
    r02: { items: [
      { t: 'Ele foi para a coletiva', size: 84 },
      { t: 'vestindo uma capa.', size: 96, color: Y } ] },
    r03: { items: [
      { t: 'Mas como o Grêmio', size: 96, color: INK },
      { t: 'chegou até aqui?', size: 96, color: GREEN } ] },
    r04: { items: [
      { chip: 'MARÇO' },
      { t: 'Renato assume', size: 100 },
      { t: 'o Vasco', size: 140, color: Y },
      { t: 'e sai em junho', size: 62, font: 'sans', muted: true } ] },
    r05: { items: [
      { chip: '14 DE SETEMBRO' },
      { t: 'Volta ao Grêmio', size: 110 },
      { t: '5ª passagem como técnico', size: 62, font: 'sans' } ] },
    r06: { items: [
      { t: 'No lugar de Luís Castro', size: 76 },
      { t: 'com o time em', size: 66, font: 'sans', muted: true },
      { t: '15º', size: 300, color: Y } ] },
    r07: { items: [
      { t: '13 jogos', size: 200, color: Y, slam: 0.35 },
      { dots: [['V', 5, '#1E9E5A'], ['E', 5, '#8A9A93'], ['D', 3, '#E5484D']] },
      { t: '5 vitórias, 5 empates, 3 derrotas', size: 52, font: 'sans' } ] },
    r08: { items: [
      { chip: '2 DE DEZEMBRO' },
      { t: 'Última rodada', size: 90 },
      { duel: ['Grêmio', '1 x 0', 'Mirassol'], slam: 0.7 } ] },
    r09: { items: [
      { t: 'Ficou na', size: 110, color: INK },
      { t: 'Série A', size: 200, color: GREEN },
      { t: 'com 44 pontos', size: 66, color: INK, font: 'sans' } ] },
    r10: { items: [
      { t: 'E garantiu a', size: 90 },
      { t: 'Libertadores 2027', size: 112, color: Y },
      { t: 'como finalista da Copa do Brasil', size: 50, font: 'sans', muted: true } ] },
    r11: { items: [
      { t: 'No apito final,', size: 90 },
      { t: 'ajoelhou', size: 150, color: Y },
      { t: 'no gramado, emocionado.', size: 62, font: 'sans' } ] },
    r12: { panel: Y, items: [
      { t: 'Domingo, 6/12', size: 110, color: INK, slam: 0.35 },
      { t: 'Final da Copa do Brasil', size: 70, color: INK, font: 'sans' },
      { duel: ['Grêmio', 'x', 'Palmeiras'], dark: true } ] },
    r13: { items: [
      { t: 'O contrato', size: 110 },
      { t: 'acaba em dezembro.', size: 110, color: Y } ] },
    r14: { items: [
      { t: 'No Grêmio desde', size: 90 },
      { t: '1980', size: 300, color: Y },
      { t: 'quando chegou como jogador', size: 58, font: 'sans' } ] },
    r15: { panel: Y, items: [
      { t: 'Renato tem', size: 140, color: INK },
      { t: 'que renovar?', size: 140, color: INK },
      { t: 'SIM ou NÃO', size: 120, color: GREEN, slam: 0.9 },
      { t: 'Comenta aí', size: 62, color: INK, font: 'sans' } ] },
    r16: { items: [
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
    if (it.chip) {
      return box(col, { padding: '14px 34px', borderRadius: '999px', background: Y, color: INK, fontSize: '48px', fontWeight: '800', letterSpacing: '0.06em' }, 'sans', it.chip);
    }
    if (it.dots) {
      const wrap = box(col, { display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: '18px', width: '860px' });
      it.dots.forEach(([lab, n, cor]) => { for (let k = 0; k < n; k++) box(wrap, { width: '96px', height: '96px', borderRadius: '50%', background: cor, color: '#fff', fontSize: '48px', display: 'flex', alignItems: 'center', justifyContent: 'center' }, 'display', lab); });
      return wrap;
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
