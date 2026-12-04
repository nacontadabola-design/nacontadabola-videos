// Na Conta da Bola: tomadas curtas + COMPARACAO LADO A LADO (A x B) e capa DIVIDIDA.
// Novos itens: cmp (dois numeros lado a lado com nome e vencedor em destaque), split (capa metade amarela, metade escura).
(function () {
  const C = CUES;
  const K = (window.BRAND && window.BRAND.colores) || {};
  const Y = K.acento || '#FFD23F', INK = K.tinta || '#0B1F17', GREEN = K.primario || '#1E9E5A';
  const HOT = '#FF8A3D', FLA = '#C8102E';
  const sc = (id) => C.scenes.find((s) => s.id === id);
  const FONTE = 'Fontes: ESPN, TMC e Itatiaia';

  const SHOTS = {
    s01: { split: true, still: true },
    s02: { items: [
      { badge: 'Flamengo', size: 120 },
      { t: 'O campeão perdeu', size: 96 },
      { t: 'técnico E diretor', size: 96, color: Y } ] },
    s03: { items: [
      { t: 'Leonardo Jardim', size: 110 },
      { t: 'e José Boto', size: 110, color: Y },
      { t: 'não ficam para 2027', size: 64, font: 'sans' } ] },
    s04: { items: [
      { t: 'Anúncio em 2 de dezembro,', size: 58, font: 'sans', muted: true },
      { t: 'depois do', size: 58, font: 'sans', muted: true },
      { duel: ['Flamengo', '0 x 0', 'Chapecoense'], slam: 0.6 } ] },
    s05: { items: [
      { t: '"Só com dois', size: 110, color: Y },
      { t: 'títulos não é', size: 110, color: Y },
      { t: 'suficiente"', size: 110, color: Y },
      { t: 'Leonardo Jardim', size: 56, font: 'sans', muted: true } ] },
    s06: { items: [
      { t: 'Ele chegou em março', size: 92 },
      { t: 'no lugar de', size: 64, font: 'sans' },
      { t: 'Filipe Luís', size: 130, color: Y } ] },
    s07: { panel: Y, items: [
      { t: 'JARDIM', size: 190, color: INK },
      { t: 'x', size: 110, color: FLA },
      { t: 'FILIPE LUÍS', size: 150, color: INK },
      { t: 'em números', size: 70, color: INK, font: 'sans' } ] },
    s08: { items: [
      { t: 'APROVEITAMENTO', size: 80, color: Y },
      { cmp: ['Jardim', '72,7%', 'Filipe', '70,0%'], win: 0, slam: 0.6 },
      { t: FONTE, size: 34, font: 'sans', muted: true } ] },
    s09: { items: [
      { t: 'UMA DERROTA A CADA', size: 70, color: Y },
      { cmp: ['Jardim', '10', 'Filipe', '6,7'], win: 0, slam: 0.6 },
      { t: 'jogos', size: 64, font: 'sans' } ] },
    s10: { items: [
      { t: 'TÍTULOS GRANDES', size: 80, color: Y },
      { cmp: ['Jardim', '2', 'Filipe', '4'], win: 1, slam: 0.6 },
      { t: 'Filipe em 2025: Carioca, Supercopa,', size: 40, font: 'sans', muted: true },
      { t: 'Brasileiro e Libertadores', size: 40, font: 'sans', muted: true } ] },
    s11: { items: [
      { t: 'Jardim levou o', size: 76 },
      { t: '10º', size: 360, color: INK, slam: 0.4 },
      { t: 'Brasileiro do Flamengo', size: 64, font: 'sans' },
      { t: 'e o Carioca 2026', size: 64, font: 'sans' } ] },
    s12: { items: [
      { t: 'Mas caiu na', size: 80 },
      { t: 'semi da Libertadores', size: 92, color: HOT },
      { t: 'e na 5ª fase da Copa do Brasil', size: 56, font: 'sans' } ] },
    s13: { items: [
      { t: 'Filipe foi demitido', size: 90 },
      { t: '64', size: 380, color: Y, slam: 0.4 },
      { t: 'dias depois de renovar', size: 64, font: 'sans' } ] },
    s14: { panel: Y, items: [
      { t: 'E o diretor?', size: 140, color: INK },
      { t: 'José Boto', size: 110, color: FLA },
      { t: 'no cargo desde janeiro de 2025', size: 54, color: INK, font: 'sans' } ] },
    s15: { items: [
      { t: '6', size: 460, color: Y, slam: 0.4 },
      { t: 'títulos na gestão Boto', size: 70, font: 'sans' },
      { t: '2 Brasileiros, 1 Libertadores,', size: 46, font: 'sans', muted: true },
      { t: '2 Cariocas e 1 Supercopa', size: 46, font: 'sans', muted: true } ] },
    s16: { items: [
      { t: '11', size: 400, color: INK, slam: 0.4 },
      { t: 'contratações', size: 80, color: INK },
      { t: 'Paquetá, Saúl, Jorginho,', size: 54, font: 'sans' },
      { t: 'Danilo, Carrascal, Lino...', size: 54, font: 'sans' } ] },
    s17: { items: [
      { t: 'Boto não renovou.', size: 96 },
      { t: 'Disse que não se sentia', size: 60, font: 'sans' },
      { t: '"100% disponível"', size: 120, color: Y } ] },
    s18: { items: [
      { t: '3', size: 420, color: Y, slam: 0.4 },
      { t: 'auxiliares saem', size: 70, font: 'sans' },
      { t: 'junto com Jardim', size: 70, font: 'sans' } ] },
    s19: { items: [
      { t: 'E agora?', size: 150, color: Y },
      { t: 'Técnico: sem nome definido', size: 60, font: 'sans' },
      { t: 'Alessandro Brito é cotado', size: 60, font: 'sans', muted: true },
      { t: 'para o comando do futebol', size: 60, font: 'sans', muted: true } ] },
    s20: { items: [
      { t: 'Placar final', size: 96 },
      { cmp: ['Jardim', '2', 'Filipe', '4'], win: -1, label: 'títulos' },
      { cmp: ['Jardim', '72,7%', 'Filipe', '70,0%'], win: -1, label: 'aproveitamento' } ] },
    s21: { panel: Y, items: [
      { t: 'Quem foi', size: 150, color: INK },
      { t: 'melhor?', size: 150, color: INK },
      { t: 'JARDIM ou FILIPE', size: 104, color: FLA, slam: 0.8 },
      { t: 'Comenta J ou F', size: 64, color: INK, font: 'sans' } ] },
    s22: { items: [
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
        fontWeight: '800', lineHeight: '1.02', textAlign: 'center', whiteSpace: 'nowrap' }, font, it.t);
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
    if (it.cmp) {
      const [na, va, nb, vb] = it.cmp;
      const big = !it.label;
      const row = box(col, { display: 'flex', alignItems: 'stretch', justifyContent: 'center', gap: '22px', width: '920px' });
      const card = (n, v, win) => {
        const c = box(row, { flex: '1', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: '10px',
          padding: big ? '34px 10px' : '18px 10px', borderRadius: '30px',
          background: win ? Y : 'rgba(255,255,255,0.10)', border: win ? 'none' : '3px solid rgba(255,255,255,0.22)' });
        box(c, { fontSize: big ? '54px' : '44px', fontWeight: '800', color: win ? INK : 'rgba(255,255,255,0.85)' }, 'sans', n);
        box(c, { fontSize: big ? (v.length > 3 ? '122px' : '220px') : '96px', color: win ? INK : '#fff', lineHeight: '1', whiteSpace: 'nowrap' }, 'display', v);
        if (it.label) box(c, { fontSize: '36px', fontWeight: '700', color: 'rgba(255,255,255,0.72)' }, 'sans', it.label);
        return c;
      };
      card(na, va, it.win === 0);
      box(row, { alignSelf: 'center', fontSize: '80px', color: FLA }, 'display', 'x');
      card(nb, vb, it.win === 1);
      return row;
    }
  }

  // Capa dividida: metade de cima amarela (Jardim), metade de baixo escura (Filipe), "x" no meio.
  function buildSplit(root) {
    box(root, { position: 'absolute', left: '0', top: '0', width: '1080px', height: '960px', background: Y });
    box(root, { position: 'absolute', left: '0', top: '960px', width: '1080px', height: '960px', background: '#06150F' });
    box(root, { position: 'absolute', left: '0', top: '940px', width: '1080px', height: '40px', background: FLA });
    const top = box(root, { position: 'absolute', left: '0', top: '300px', width: '1080px', height: '620px', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: '30px' });
    box(top, { fontSize: '96px', color: INK, whiteSpace: 'nowrap' }, 'display', 'QUEM FOI MELHOR?');
    box(top, { fontSize: '240px', color: INK, lineHeight: '1' }, 'display', 'JARDIM');
    const bot = box(root, { position: 'absolute', left: '0', top: '1000px', width: '1080px', height: '560px', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: '36px' });
    box(bot, { fontSize: '170px', color: Y, lineHeight: '1', whiteSpace: 'nowrap' }, 'display', 'FILIPE LUÍS');
    const w = box(bot, { display: 'flex', alignItems: 'center', gap: '22px' });
    window.makeClub(w, 'Flamengo', { size: 90 });
    box(w, { fontSize: '64px', color: '#fff', fontWeight: '800' }, 'sans', 'em números');
    const vs = box(root, { position: 'absolute', left: '420px', top: '840px', width: '240px', height: '240px', borderRadius: '120px', background: INK,
      display: 'flex', alignItems: 'center', justifyContent: 'center', border: `10px solid ${Y}`, boxSizing: 'border-box' });
    box(vs, { fontSize: '150px', color: Y, lineHeight: '1', marginTop: '-18px' }, 'display', 'x');
    return { vs, all: [top, bot] };
  }

  Object.keys(SHOTS).forEach((id) => {
    const S = sc(id), D = SHOTS[id];
    const light = S.bg === 'claro';
    let panel, cam, items = [], split;
    registerScene({
      id, pre: 0, post: 0.05,
      build(root) {
        if (D.split) { cam = box(root, { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' }); split = buildSplit(cam); return; }
        if (D.panel) panel = box(root, { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px', background: D.panel });
        cam = box(root, { position: 'absolute', left: '0', top: '260px', width: '1080px', height: '1280px', display: 'flex', flexDirection: 'column',
          alignItems: 'center', justifyContent: 'center', gap: '34px' });
        D.items.forEach((it) => items.push({ it, el: buildItem(cam, it, light || !!D.panel) }));
      },
      render(tl, t) {
        const dur = S.end - S.start, u = t - S.start;
        const zin = L.ease.outQuint(L.seg(u, 0, 0.22));
        const zout = L.ease.inCubic(L.seg(u, dur - 0.16, dur));
        if (D.split) {
          L.tf(cam, { s: 1 + 0.04 * (u / dur), y: -zout * 300, blur: zout * 12, o: 1 - 0.7 * zout });
          const k = u - 0.05;
          const sh = k > 0 && k < 0.35 ? (1 - k / 0.35) * 12 : 0;
          L.tf(split.vs, { s: 1 + 0.05 * Math.sin(u * 7), x: sh ? Math.sin(u * 90) * sh : 0 });
          return;
        }
        let shake = 0;
        items.forEach(({ it }) => { if (it.slam != null) { const k = u - it.slam; if (k > 0 && k < 0.35) shake = Math.max(shake, (1 - k / 0.35) * 14); } });
        const sx = shake ? Math.sin(u * 90) * shake : 0, sy = shake ? Math.cos(u * 77) * shake * 0.6 : 0;
        L.tf(cam, { s: 1 + 0.07 * (u / dur), x: sx, y: (1 - zin) * 260 - zout * 300 + sy, blur: (1 - zin) * 10 + zout * 12, o: Math.min(1, 0.35 + zin * 1.4) * (1 - 0.7 * zout) });
        if (panel) L.tf(panel, { o: 1 - zout });
        items.forEach(({ it, el }, i) => {
          if (it.slam != null) {
            const k = L.seg(u, it.slam, it.slam + 0.28);
            const sp = L.springIn(t, S.start + it.slam, 5, 0.45);
            const before = u < it.slam;
            L.tf(el, { s: before ? 0 : 1.7 - 0.7 * Math.min(1, sp), o: before ? 0 : Math.min(1, k * 3) });
            return;
          }
          const at = i * 0.1;
          const p = L.ease.outBack(L.seg(u, at, at + 0.3));
          L.tf(el, { y: (1 - p) * 70, o: i === 0 ? 1 : Math.min(1, L.seg(u, at, at + 0.12)) });
        });
      },
    });
  });
})();
