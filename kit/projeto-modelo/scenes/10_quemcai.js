// Na Conta da Bola #01: Quem cai? Todas as cenas leem tempos e dados de CUES (roteiro.yaml).
(function () {
  const C = CUES, E = C.events, D = C.data;
  const K = (window.BRAND && window.BRAND.colores) || {};
  const Y = K.acento || '#FFD23F';
  const HOT = '#FF8A3D';
  const MUTED = 'rgba(255,255,255,0.72)';
  const sc = (id) => C.scenes.find((s) => s.id === id);
  const outF = (t, end) => 1 - L.seg(t, end + 0.1, end + 0.35);
  const fmt = (v, ref) => {
    const dec = ref < 0.1 ? 2 : 1;
    return v.toFixed(dec).replace('.', ',') + '%';
  };
  const box = (parent, css, cls = '', html = '') => L.css(L.el('div', cls, parent, html), Object.assign({ position: 'absolute' }, css));
  // entrada padrão: sobe 60 px com desfoque e curva que termina
  const enter = (e, t, at, { dist = 60, dx = 0, out = null, end = 0.5 } = {}) => {
    const p = L.ease.outQuint(L.seg(t, at, at + end));
    const o = Math.min(1, L.seg(t, at, at + 0.12)) * (out != null ? outF(t, out) : 1);
    L.tf(e, { x: (1 - p) * dx, y: (1 - p) * dist, o, blur: (1 - p) * 8 });
  };

  // ── 1. Gancho ───────────────────────────────────────────────
  {
    const S = sc('gancho');
    let kicker, w1, w2, w3, l1, l2;
    registerScene({
      id: 'gancho', post: 0.4,
      build(root) {
        kicker = box(root, { left: '0', width: '1080px', top: '470px', textAlign: 'center', fontSize: '40px', fontWeight: '700', letterSpacing: '0.06em', color: Y }, 'sans', D.rodada);
        w1 = L.makeWord(root, '5 times.', { at: E.g_times, y: 590, size: 210, freq: 4, zeta: 0.7 });
        l1 = box(root, { left: '0', width: '1080px', top: '850px', textAlign: 'center', fontSize: '130px', color: '#fff' }, 'display', '2 vagas na');
        l2 = box(root, { left: '0', width: '1080px', top: '985px', textAlign: 'center', fontSize: '130px', color: '#fff' }, 'display', 'Série B.');
        w3 = L.makeWord(root, 'Quem cai?', { at: E.g_quem, y: 1200, size: 200, color: Y, from: 0.4, freq: 4, zeta: 0.62 });
      },
      render(tl, t) {
        const end = S.end;
        enter(kicker, t, E.g_kicker, { out: end });
        w1.render(t); w1.el.style.opacity = String(Number(w1.el.style.opacity || 0) * outF(t, end));
        enter(l1, t, E.g_vagas, { out: end });
        enter(l2, t, E.g_vagas + 0.08, { out: end });
        w3.render(t); w3.el.style.opacity = String(Number(w3.el.style.opacity || 0) * outF(t, end));
      },
    });
  }

  // ── 2. Já caíram ────────────────────────────────────────────
  {
    const S = sc('cairam');
    let title, cards = [], f1, f2;
    registerScene({
      id: 'cairam', pre: 0, post: 0.4,
      build(root) {
        title = box(root, { left: '0', width: '1080px', top: '470px', textAlign: 'center', fontSize: '52px', fontWeight: '700', color: MUTED }, 'sans', 'Já estão na Série B');
        D.rebaixados.forEach((nm, i) => {
          const c = box(root, { left: '90px', top: `${580 + i * 200}px`, width: '900px', height: '170px', borderRadius: '36px', background: 'rgba(255,255,255,0.07)', border: '2px solid rgba(255,255,255,0.10)' });
          box(c, { left: '50px', top: '42px', fontSize: '80px', color: '#fff' }, 'display', nm);
          const pill = box(c, { right: '40px', top: '55px', padding: '10px 22px', borderRadius: '999px', background: '#E5484D', fontSize: '34px', fontWeight: '800', color: '#fff', letterSpacing: '0.05em' }, 'sans', 'REBAIXADO');
          cards.push({ c, pill });
        });
        f1 = box(root, { left: '0', width: '1080px', top: '1060px', textAlign: 'center', fontSize: '150px', color: '#fff' }, 'display', 'Faltam');
        f2 = box(root, { left: '0', width: '1080px', top: '1210px', textAlign: 'center', fontSize: '150px', color: Y }, 'display', 'duas vagas.');
      },
      render(tl, t) {
        const end = S.end;
        enter(title, t, E.c_title, { out: end });
        cards.forEach(({ c, pill }, i) => {
          const at = E.c_cards[i];
          enter(c, t, at, { dist: 0, dx: 260, out: end, end: 0.55 });
          const sp = L.springIn(t, at + 0.3, 4, 0.55);
          L.tf(pill, { s: t < at + 0.3 ? 0 : 0.6 + 0.4 * sp, o: t < at + 0.3 ? 0 : 1 });
        });
        enter(f1, t, E.c_faltam, { out: end });
        enter(f2, t, E.c_faltam + 0.1, { out: end });
      },
    });
  }

  // ── 3. Chances de cair ──────────────────────────────────────
  {
    const S = sc('chances');
    let title, sub, rows = [];
    registerScene({
      id: 'chances', post: 0.4,
      build(root) {
        title = box(root, { left: '90px', top: '300px', fontSize: '124px', color: '#fff' }, 'display', 'Chance de cair');
        sub = box(root, { left: '92px', top: '448px', fontSize: '40px', fontWeight: '600', color: MUTED }, 'sans', 'UFMG, antes da última rodada');
        D.chances.forEach((r, i) => {
          const y = 545 + i * 190;
          const card = box(root, { left: '70px', top: `${y}px`, width: '940px', height: '170px', borderRadius: '32px', background: 'rgba(0,0,0,0.28)', overflow: 'hidden' });
          box(card, { left: '36px', top: '22px', fontSize: '64px', color: '#fff' }, 'display', r.time);
          box(card, { left: '38px', top: '100px', fontSize: '36px', fontWeight: '600', color: MUTED }, 'sans', `${r.pts} · ${r.jogo}`);
          const col = r.pct > 50 ? HOT : Y;
          const num = box(card, { right: '36px', top: '34px', fontSize: '96px', color: col, textAlign: 'right' }, 'display', r.txt);
          const track = box(card, { left: '0', bottom: '0', width: '940px', height: '10px', background: 'rgba(255,255,255,0.08)' });
          const fill = box(track, { left: '0', top: '0', height: '10px', width: '0px', background: col });
          rows.push({ card, num, fill, r });
        });
      },
      render(tl, t) {
        const end = S.end;
        enter(title, t, E.ch_title, { out: end });
        enter(sub, t, E.ch_title + 0.12, { out: end });
        rows.forEach(({ card, num, fill, r }, i) => {
          const at = E.ch_rows[i];
          enter(card, t, at, { out: end });
          const p = L.ease.outCubic(L.seg(t, at + 0.2, at + 1.4));
          num.textContent = p >= 1 ? r.txt : fmt(r.pct * p, r.pct);
          fill.style.width = `${Math.max(r.pct > 0.5 ? 0 : 6, 940 * r.pct / 100 * p)}px`;
        });
      },
    });
  }

  // ── 4. O que cada um precisa ────────────────────────────────
  {
    const S = sc('precisa');
    let t1, t2, rows = [];
    registerScene({
      id: 'precisa', post: 0.4,
      build(root) {
        t1 = box(root, { left: '90px', top: '300px', fontSize: '124px', color: '#fff' }, 'display', 'O que cada');
        t2 = box(root, { left: '90px', top: '420px', fontSize: '124px', color: Y }, 'display', 'um precisa');
        D.precisa.forEach((r, i) => {
          const y = 600 + i * 176;
          const card = box(root, { left: '70px', top: `${y}px`, width: '940px', height: '156px', borderRadius: '32px', background: 'rgba(255,255,255,0.07)', border: '2px solid rgba(255,255,255,0.08)' });
          box(card, { left: '36px', top: '18px', fontSize: '46px', color: Y, whiteSpace: 'nowrap' }, 'display', `${r.time} <span class="sans" style="font-size:36px;font-weight:600;color:${MUTED};letter-spacing:0">${r.jogo}</span>`);
          box(card, { left: '36px', top: '78px', fontSize: '58px', fontWeight: '800', color: '#fff' }, 'sans', r.need);
          rows.push(card);
        });
      },
      render(tl, t) {
        const end = S.end;
        enter(t1, t, E.p_title, { out: end });
        enter(t2, t, E.p_title + 0.1, { out: end });
        rows.forEach((card, i) => enter(card, t, E.p_rows[i], { dist: 0, dx: -200, out: end }));
      },
    });
  }

  // ── 5. Gre-Nal ──────────────────────────────────────────────
  {
    const S = sc('grenal');
    let intro, num, a1, a2, f1, f2, src;
    registerScene({
      id: 'grenal', post: 0.4,
      build(root) {
        intro = box(root, { left: '0', width: '1080px', top: '420px', textAlign: 'center', fontSize: '52px', fontWeight: '700', color: MUTED }, 'sans', 'E o pior cenário para o Sul:');
        num = box(root, { left: '0', width: '1080px', top: '520px', textAlign: 'center', fontSize: '270px', color: Y }, 'display', '58,1%');
        a1 = box(root, { left: '0', width: '1080px', top: '880px', textAlign: 'center', fontSize: '92px', color: '#fff' }, 'display', 'de chance de Grêmio');
        a2 = box(root, { left: '0', width: '1080px', top: '985px', textAlign: 'center', fontSize: '92px', color: '#fff' }, 'display', 'e Inter caírem juntos');
        f1 = box(root, { left: '0', width: '1080px', top: '1190px', textAlign: 'center', fontSize: '56px', fontWeight: '700', color: '#fff' }, 'sans', 'Os dois nunca caíram');
        f2 = box(root, { left: '0', width: '1080px', top: '1262px', textAlign: 'center', fontSize: '56px', fontWeight: '700', color: '#fff' }, 'sans', 'no mesmo ano.');
        src = box(root, { left: '0', width: '1080px', top: '1400px', textAlign: 'center', fontSize: '36px', fontWeight: '600', color: MUTED }, 'sans', 'Fonte: UFMG');
      },
      render(tl, t) {
        const end = S.end;
        enter(intro, t, E.gn_intro, { out: end });
        const sp = L.springIn(t, E.gn_num, 3.2, 0.6);
        const p = L.ease.outCubic(L.seg(t, E.gn_num, E.gn_num + 1.2));
        num.textContent = p >= 1 ? '58,1%' : fmt(58.1 * p, 58.1);
        L.tf(num, { s: t < E.gn_num ? 0.6 : 0.6 + 0.4 * sp, o: L.seg(t, E.gn_num, E.gn_num + 0.1) * outF(t, end), origin: '50% 60%' });
        enter(a1, t, E.gn_txt, { out: end });
        enter(a2, t, E.gn_txt + 0.1, { out: end });
        enter(f1, t, E.gn_fact, { out: end });
        enter(f2, t, E.gn_fact + 0.1, { out: end });
        enter(src, t, E.gn_src, { out: end });
      },
    });
  }

  // ── 6. Final ────────────────────────────────────────────────
  {
    let icon, q, cta, handle;
    registerScene({
      id: 'final',
      build(root) {
        icon = L.el('img', '', root);
        icon.src = 'brand/assets/icone-claro.svg';
        L.css(icon, { position: 'absolute', left: '390px', top: '400px', width: '300px', height: '300px' });
        q = box(root, { left: '0', width: '1080px', top: '780px', textAlign: 'center', fontSize: '190px', color: K.tinta || '#0B1F17' }, 'display', 'Quem cai?');
        cta = box(root, { left: '0', width: '1080px', top: '1020px', textAlign: 'center', fontSize: '58px', fontWeight: '800', color: K.tinta || '#0B1F17' }, 'sans', 'Crava os dois nos comentários');
        handle = box(root, { left: '0', width: '1080px', top: '1140px', textAlign: 'center', fontSize: '76px', color: K.primario || '#1E9E5A' }, 'display', '@nacontadabola');
      },
      render(tl, t) {
        const sp = L.springIn(t, E.f_logo, 3, 0.5);
        L.tf(icon, { s: t < E.f_logo ? 0 : sp, r: (1 - Math.min(1, sp)) * -40, o: t < E.f_logo ? 0 : 1 });
        enter(q, t, E.f_q);
        enter(cta, t, E.f_cta);
        enter(handle, t, E.f_handle);
      },
    });
  }
})();
