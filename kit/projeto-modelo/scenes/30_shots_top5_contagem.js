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
      { t: 'QUEM FEZ', size: 130, color: INK },
      { t: '34', size: 480, color: INK, slam: 0.05 },
      { t: 'GOLS NUM SÓ', size: 110, color: INK },
      { t: 'BRASILEIRÃO?', size: 110, color: INK } ] },
    s02: { items: [
      { t: 'TOP 5', size: 260, color: Y, slam: 0.3 },
      { t: 'mais gols em uma', size: 64, font: 'sans' },
      { t: 'única edição da Série A', size: 64, font: 'sans' } ] },
    s03: { items: [
      { t: 'Do 5º', size: 150 },
      { t: 'ao 1º', size: 150, color: Y },
      { t: 'Arrisca o número 1', size: 60, font: 'sans' },
      { t: 'antes de ver.', size: 60, font: 'sans', muted: true } ] },
    s04: { items: [ { t: '5º', size: 460, color: Y, slam: 0.15 } ] },
    s05: { items: [
      { badge: 'São Paulo', size: 110 },
      { t: 'Luís Fabiano', size: 120, color: INK },
      { t: '29', size: 300, color: '#E30613', slam: 0.7 },
      { t: 'gols em 2003', size: 64, color: INK, font: 'sans' } ] },
    s06: { items: [ { t: '4º', size: 460, color: Y, slam: 0.15 } ] },
    s07: { items: [
      { badge: 'Vasco', size: 110 },
      { t: 'Edmundo', size: 130 },
      { t: '29', size: 300, color: Y, slam: 0.7 },
      { t: 'em 1997, em só 28 jogos', size: 60, font: 'sans' } ] },
    s08: { items: [ { t: '3º', size: 460, color: Y, slam: 0.15 } ] },
    s09: { items: [
      { badge: 'Paraná', size: 110 },
      { t: 'Renaldo', size: 130, color: INK },
      { t: '30', size: 300, color: '#0033A0', slam: 0.7 },
      { t: 'gols em 2003', size: 64, color: INK, font: 'sans' } ] },
    s10: { items: [ { t: '2º', size: 460, color: Y, slam: 0.15 } ] },
    s11: { items: [
      { badge: 'Goiás', size: 110 },
      { t: 'Dimba', size: 140 },
      { t: '31', size: 300, color: Y, slam: 0.7 },
      { t: 'gols em 2003', size: 64, font: 'sans' } ] },
    s12: { items: [
      { t: '2003', size: 300, color: Y, slam: 0.3 },
      { t: '3 dos 5 nomes', size: 90 },
      { t: 'são do mesmo ano', size: 64, font: 'sans' } ] },
    s13: { panel: Y, items: [ { t: '1º', size: 520, color: INK, slam: 0.15 } ] },
    s14: { items: [
      { badge: 'Athletico-PR', size: 110 },
      { t: 'Washington', size: 140 },
      { t: '34', size: 340, color: Y, slam: 0.7 },
      { t: 'gols em 2004', size: 64, font: 'sans' } ] },
    s15: { items: [
      { t: 'Recorde', size: 140, color: INK },
      { t: 'reconhecido', size: 110, color: INK },
      { t: 'pelo Guinness', size: 110, color: GREEN },
      { t: 'até hoje ninguém passou', size: 60, color: INK, font: 'sans' } ] },
    s16: { items: [
      { t: 'Mas atenção:', size: 100 },
      { t: '46', size: 340, color: Y, slam: 0.5 },
      { t: 'rodadas em 2003 e 2004,', size: 60, font: 'sans' },
      { t: 'com 24 clubes', size: 60, font: 'sans', muted: true } ] },
    s17: { items: [
      { t: 'Com 20 clubes (desde 2006)', size: 56, color: INK, font: 'sans' },
      { badge: 'Fluminense', size: 110 },
      { t: 'Germán Cano', size: 120, color: INK },
      { t: '26', size: 300, color: '#7A1E3A', slam: 0.8 },
      { t: 'gols em 2022', size: 64, color: INK, font: 'sans' } ] },
    s18: { items: [
      { t: 'Artilheiro de 2025:', size: 64, font: 'sans' },
      { badge: 'Cruzeiro', size: 100 },
      { t: 'Kaio Jorge', size: 120 },
      { t: '21', size: 280, color: Y, slam: 0.6 } ] },
    s19: { panel: Y, items: [
      { t: 'Alguém', size: 150, color: INK },
      { t: 'passa dos 34?', size: 130, color: INK },
      { t: 'SIM ou NÃO', size: 150, color: GREEN, slam: 0.9 },
      { t: 'Comenta o seu palpite', size: 60, color: INK, font: 'sans' } ] },
    s20: { items: [
      { icon: true },
      { t: 'Futebol brasileiro', size: 84, color: INK },
      { t: 'em números', size: 84, color: GREEN },
      { t: '@nacontadabola', size: 80, color: GREEN },
      { t: 'Fontes: Goal, Guinness e Wikipedia', size: 36, color: INK, font: 'sans', muted: true } ] },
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
