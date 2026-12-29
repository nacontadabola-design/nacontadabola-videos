NAME = '19x19-titulos-nacionais'
SPEED = 1.06
# Fontes (conferidas em 29/12/2026):
# Tribuna de Jundiai 21/11/2026 e ABC do ABC 21/11/2026: ranking de titulos nacionais (Brasileiro, Copa do Brasil, Supercopa, Copa dos Campeoes):
#   Flamengo 19 (10 Brasileiros, 5 Copas do Brasil, 3 Supercopas, 1 Copa dos Campeoes), Palmeiras 18 (12, 4, 1, 1); "Antes do duelo, as duas equipes dividiam a lideranca";
#   Corinthians 13, Cruzeiro 10, Santos 9, Sao Paulo 8, Gremio 7, Atletico-MG 7 (CAM fora do video: parcelas somam 6).
# Tribuna de Jundiai 06/12/2026: "os dois clubes voltaram a ficar empatados, com 19 titulos cada"; "O Palmeiras alcancou os 19 titulos apos levantar sua quinta Copa do Brasil";
#   "A Supercopa sera disputada em partida unica, no dia 24 de janeiro"; top 10 PAL 19 FLA 19 COR 13 CRU 10 SAN 9 SAO 8.
# Imirante 21/11/2026: Palmeiras 12 Brasileiros (maior campeao), Flamengo 10 contando a Copa Uniao de 1987.
# Band 02/12/2025: empate anterior 17 a 17 (sem Copa dos Campeoes) -> consistente com 19 a 19.
# Derivado: 19 + 1 = 20 para quem ganhar a Supercopa.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Dezenove a dezenove. Quem é o maior campeão nacional do Brasil?', items=[
   dict(badges=['Flamengo', 'Palmeiras'], size=120), dict(t='19 x 19', size=250, color='INK', slam=0.02), dict(t='QUEM É O MAIOR?', size=118, color='RED'), dict(t='títulos nacionais', size=66, color='INK', font='sans')]),
 dict(bg='marca', say='Contando Brasileirão, Copa do Brasil, Supercopa e Copa dos Campeões.', items=[
   dict(t='BRASILEIRÃO', size=110), dict(t='COPA DO BRASIL', size=100, color='Y'), dict(t='SUPERCOPA', size=110), dict(t='COPA DOS CAMPEÕES', size=86, color='Y')]),
 dict(bg='escuro', min=3.6, say='Olha o ranking dos títulos nacionais.', items=[
   dict(bars=[['Flamengo', 19], ['Palmeiras', 19], ['Corinthians', 13], ['Cruzeiro', 10], ['Santos', 9], ['São Paulo', 8]], h=112, gap=44, hi=['Flamengo', 'Palmeiras'])]),
 dict(bg='claro', say='O Flamengo tem dez Brasileiros, com a Copa União de 1987.', cap='O Flamengo tem 10 Brasileiros, com a Copa União de 1987.', items=[
   dict(badge='Flamengo', size=110), dict(t='10', size=340, color='RED', slam=1.0), dict(t='BRASILEIROS', size=130, color='INK')]),
 dict(bg='blog', say='Mais cinco Copas do Brasil, três Supercopas e uma Copa dos Campeões.', cap='Mais 5 Copas do Brasil, 3 Supercopas e 1 Copa dos Campeões.', items=[
   dict(t='5 + 3 + 1', size=230, color='Y', slam=0.4), dict(t='COPAS DO BRASIL', size=84), dict(t='SUPERCOPAS', size=84), dict(t='COPA DOS CAMPEÕES', size=84)]),
 dict(bg='marca', say='O Palmeiras é o maior campeão brasileiro: doze títulos.', cap='O Palmeiras é o maior campeão brasileiro: 12 títulos.', items=[
   dict(badge='Palmeiras', size=110), dict(t='12', size=340, color='Y', slam=1.5), dict(t='BRASILEIROS', size=130)]),
 dict(bg='claro', say='Mais cinco Copas do Brasil, uma Supercopa e uma Copa dos Campeões.', cap='Mais 5 Copas do Brasil, 1 Supercopa e 1 Copa dos Campeões.', items=[
   dict(t='5 + 1 + 1', size=230, color='RED', slam=0.4), dict(t='COPAS DO BRASIL', size=84, color='INK'), dict(t='SUPERCOPA', size=84, color='INK'), dict(t='COPA DOS CAMPEÕES', size=84, color='INK')]),
 dict(bg='claro', panel='Y', say='E essa liderança já trocou de mão.', items=[
   dict(t='A LIDERANÇA', size=140, color='INK'), dict(t='TROCOU DE MÃO', size=120, color='RED', slam=0.9)]),
 dict(bg='escuro', say='Em novembro, o Flamengo ganhou o Brasileirão e abriu dezenove a dezoito.', cap='Em novembro, o Flamengo ganhou o Brasileirão e abriu 19 a 18.', items=[
   dict(t='NOVEMBRO', size=130), dict(badges=['Flamengo', 'Palmeiras'], size=110), dict(t='19 x 18', size=230, color='Y', slam=2.4)]),
 dict(bg='marca', say='Em dezembro, o Palmeiras ganhou a quinta Copa do Brasil e empatou de novo.', items=[
   dict(t='DEZEMBRO', size=130), dict(badges=['Flamengo', 'Palmeiras'], size=110), dict(t='19 x 19', size=230, color='Y', slam=2.4), dict(t='PENTA DA COPA DO BRASIL', size=72)]),
 dict(bg='blog', say='Bem atrás vem o Corinthians, com treze.', cap='Bem atrás vem o Corinthians, com 13.', items=[
   dict(badge='Corinthians', size=120), dict(t='13', size=360, color='Y', slam=1.2)]),
 dict(bg='escuro', say='Depois, Cruzeiro com dez, Santos com nove e São Paulo com oito.', cap='Depois, Cruzeiro com 10, Santos com 9 e São Paulo com 8.', items=[
   dict(badges=['Cruzeiro', 'Santos', 'São Paulo'], size=110), dict(t='10 · 9 · 8', size=200, color='Y', slam=1.0)]),
 dict(bg='claro', panel='Y', say='E quem desempata?', items=[
   dict(t='QUEM', size=200, color='INK'), dict(t='DESEMPATA?', size=170, color='RED', slam=0.5)]),
 dict(bg='marca', say='A Supercopa, dia vinte e quatro de janeiro: Flamengo contra Palmeiras.', cap='A Supercopa, dia 24 de janeiro: Flamengo contra Palmeiras.', items=[
   dict(t='SUPERCOPA', size=150), dict(t='24/01', size=260, color='Y', slam=1.2), dict(badges=['Flamengo', 'Palmeiras'], size=110)]),
 dict(bg='escuro', say='Quem ganhar fica sozinho no topo, com vinte títulos.', cap='Quem ganhar fica sozinho no topo, com 20 títulos.', items=[
   dict(t='20', size=380, color='Y', slam=2.0), dict(t='SOZINHO NO TOPO', size=110)]),
 dict(bg='claro', panel='Y', say='E aí, quem leva? Comenta um pra Flamengo, dois pra Palmeiras.', cap='Quem leva? Comenta 1 pra Flamengo, 2 pra Palmeiras.', items=[
   dict(badges=['Flamengo', 'Palmeiras'], size=120), dict(t='QUEM LEVA?', size=150, color='INK', slam=0.3), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=1.4), dict(t='1 Flamengo · 2 Palmeiras', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Tribuna de Jundiaí, ABC do ABC, Imirante, Band', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['19 x 19', '19', '10', '1987', '5 + 3 + 1', '12', '5 + 1 + 1', '19 x 18', '13', '10 · 9 · 8', '24/01', '20', '1', '2']
