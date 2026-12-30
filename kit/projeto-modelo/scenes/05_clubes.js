// Selos dos clubes: sigla + cores (sem escudo, sem foto). Inclua no index.html ANTES das cenas.
// Uso numa cena: const b = makeClub(root, 'Internacional', { size: 72 }); depois L.tf(b, {...}).
// Aceita o nome do clube ou a sigla. Cores: [principal, secundaria, cor do texto].
(function () {
  const CLUBES = {
    'Athletico-PR':  ['CAP', '#C8102E', '#111111', '#FFFFFF'],
    'Atlético-MG':   ['CAM', '#111111', '#FFFFFF', '#FFFFFF'],
    'Bahia':         ['BAH', '#0057A8', '#E30613', '#FFFFFF'],
    'Botafogo':      ['BOT', '#111111', '#FFFFFF', '#FFFFFF'],
    'Bragantino':    ['RBB', '#FFFFFF', '#D6001C', '#D6001C'],
    'Chapecoense':   ['CHA', '#00843D', '#FFFFFF', '#FFFFFF'],
    'Corinthians':   ['COR', '#111111', '#FFFFFF', '#FFFFFF'],
    'Coritiba':      ['CFC', '#00543C', '#FFFFFF', '#FFFFFF'],
    'Cruzeiro':      ['CRU', '#0033A0', '#FFFFFF', '#FFFFFF'],
    'Flamengo':      ['FLA', '#C8102E', '#111111', '#FFFFFF'],
    'Fluminense':    ['FLU', '#7A1E3A', '#00704A', '#FFFFFF'],
    'Grêmio':        ['GRE', '#0D80BF', '#111111', '#FFFFFF'],
    'Internacional': ['INT', '#D50000', '#FFFFFF', '#FFFFFF'],
    'Mirassol':      ['MIR', '#F7D117', '#00843D', '#0B1F17'],
    'Palmeiras':     ['PAL', '#006437', '#FFFFFF', '#FFFFFF'],
    'Remo':          ['REM', '#0A1F5C', '#FFFFFF', '#FFFFFF'],
    'Santos':        ['SAN', '#FFFFFF', '#111111', '#111111'],
    'São Paulo':     ['SAO', '#E30613', '#111111', '#FFFFFF'],
    'Vasco':         ['VAS', '#111111', '#E30613', '#FFFFFF'],
    'Vitória':       ['VIT', '#E30613', '#111111', '#FFFFFF'],
    'Ceará':         ['CEA', '#111111', '#FFFFFF', '#FFFFFF'],
    'Fortaleza':     ['FOR', '#E30613', '#0033A0', '#FFFFFF'],
    'Sport':         ['SPO', '#E30613', '#111111', '#FFFFFF'],
    'Juventude':     ['JUV', '#00843D', '#FFFFFF', '#FFFFFF'],
    'Goiás':         ['GOI', '#00843D', '#FFFFFF', '#FFFFFF'],
    'Atlético-GO':   ['ACG', '#E30613', '#111111', '#FFFFFF'],
    'América-MG':    ['AME', '#00843D', '#111111', '#FFFFFF'],
    'Cuiabá':        ['CUI', '#00843D', '#F7D117', '#FFFFFF'],
    'Avaí':          ['AVA', '#0057A8', '#FFFFFF', '#FFFFFF'],
    'Paraná':        ['PAR', '#0033A0', '#E30613', '#FFFFFF'],
    'Figueirense':   ['FIG', '#111111', '#FFFFFF', '#FFFFFF'],
    'Toluca':        ['TOL', '#D50032', '#FFFFFF', '#FFFFFF'],
    'Mamelodi Sundowns': ['MSU', '#FFD100', '#00843D', '#0B1F17'],
    'PSG':           ['PSG', '#004170', '#DA291C', '#FFFFFF'],
    'TP Mazembe':    ['TPM', '#111111', '#FFFFFF', '#FFFFFF'],
    'Raja Casablanca': ['RCA', '#00853F', '#FFFFFF', '#FFFFFF'],
    'Estudiantes':   ['EST', '#E30613', '#FFFFFF', '#FFFFFF'],
    'Novorizontino': ['NOV', '#F7D117', '#111111', '#111111'],
    'Vila Nova':     ['VIL', '#D50000', '#FFFFFF', '#FFFFFF'],
    'Napoli':        ['NAP', '#12A0D7', '#FFFFFF', '#FFFFFF'],
  };
  const ALIAS = { Inter: 'Internacional', Galo: 'Atlético-MG', Athletico: 'Athletico-PR', 'Red Bull Bragantino': 'Bragantino', Timão: 'Corinthians', Mazembe: 'TP Mazembe', Raja: 'Raja Casablanca', Sundowns: 'Mamelodi Sundowns' };
  const bySigla = Object.fromEntries(Object.entries(CLUBES).map(([n, v]) => [v[0], n]));
  window.CLUBES = CLUBES;
  window.clubInfo = (nome) => {
    const n = CLUBES[nome] ? nome : (ALIAS[nome] || bySigla[nome]);
    const v = CLUBES[n];
    return v ? { nome: n, sigla: v[0], cor1: v[1], cor2: v[2], texto: v[3] } : null;
  };
  // Selo: retangulo arredondado na cor principal, faixa vertical na secundaria a direita e a sigla.
  window.makeClub = (parent, nome, { size = 64, x = null, y = null } = {}) => {
    const c = window.clubInfo(nome) || { sigla: String(nome).slice(0, 3).toUpperCase(), cor1: '#333', cor2: '#666', texto: '#fff' };
    const w = Math.round(size * 2.2), h = size;
    const b = L.el('div', '', parent);
    L.css(b, { position: x == null ? 'relative' : 'absolute', display: 'inline-flex', alignItems: 'center', justifyContent: 'center',
      width: `${w}px`, height: `${h}px`, borderRadius: `${Math.round(h * 0.28)}px`, overflow: 'hidden', verticalAlign: 'middle',
      background: `linear-gradient(90deg, ${c.cor1} 0 82%, ${c.cor2} 82% 88%, ${c.cor1} 88% 100%)`, paddingRight: `${Math.round(w * 0.14)}px`, boxSizing: 'border-box',
      boxShadow: '0 0 0 2px rgba(255,255,255,0.18) inset' });
    if (x != null) L.css(b, { left: `${x}px`, top: `${y}px` });
    const s = L.el('div', 'display', b, c.sigla);
    L.css(s, { fontSize: `${Math.round(h * 0.56)}px`, color: c.texto, letterSpacing: '0.02em', lineHeight: '1', fontWeight: '800',
      textShadow: c.texto === '#FFFFFF' ? '0 1px 3px rgba(0,0,0,0.35)' : 'none' });
    return b;
  };
})();
