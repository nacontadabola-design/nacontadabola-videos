NAME = 'fla-ou-pal-2026'
SPEED = 1.06
# Fontes (conferidas em 31/12/2026):
# Exame 31/12/2026 ("Os campeoes do futebol brasileiro em 2026"): Flamengo campeao brasileiro com 82 pontos (bi seguido); Palmeiras Copa do Brasil
#   2 x 1 Gremio em jogo unico em Brasilia (5o titulo); Carioca Flamengo; Paulista Palmeiras.
# Flashscore 03/12/2026: Flamengo 0 x 0 Chapecoense na 38a rodada; 82 pontos, 24V 10E 4D; "3a melhor campanha" dos pontos corridos com 20 clubes
#   (1o Flamengo 2019 90, 2o Atletico-MG 2021, Flamengo 2026 supera Palmeiras 2022); Pedro 21 gols, artilheiro.
# Diario do Rio 23/11/2026: tabela de pontos dos campeoes (2019 FLA 90, 2021 CAM 84, 2022 PAL 81, 2015 COR 81) -> 82 e a 3a maior com 20 clubes.
# Correio da Manha 22/11/2026 e Revista Oeste 21/11/2026: titulo garantido em 21/11 no 1 x 1 com o Palmeiras, na 36a rodada, duas rodadas antes do fim.
# Lance! 04/12/2026, O Tempo 03/12/2026, PortalR3 29/12/2026: Flamengo melhor ataque com 76 gols; Pedro e Viveros 21.
# Buenos Aires Herald 28/11/2026: Palmeiras 1 x 0 Estudiantes, Estadio Centenario, Montevideu; 4o titulo (1999, 2020, 2021). IstoE: tetracampeao.
# O Povo 28/12/2026 (retrospectiva EBC): Copa do Brasil em Brasilia em 6/12, 2 x 1 no Gremio, 5o titulo; Libertadores 1 x 0 Estudiantes em Montevideu.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='2026 foi do Flamengo ou do Palmeiras? Vamos aos números.', items=[
   dict(duel=['Flamengo', 'x', 'Palmeiras']), dict(t='2026', size=290, color='INK', slam=0.02), dict(t='O ANO DE QUEM?', size=110, color='RED')]),
 dict(bg='marca', say='Primeiro, o Flamengo: campeão brasileiro com oitenta e dois pontos.', cap='Primeiro, o Flamengo: campeão brasileiro com 82 pontos.', items=[
   dict(badge='Flamengo', size=120), dict(t='82', size=340, color='Y', slam=2.6), dict(t='PONTOS', size=130)]),
 dict(bg='escuro', say='Vinte e quatro vitórias, dez empates e só quatro derrotas.', cap='24 vitórias, 10 empates e só 4 derrotas.', items=[
   dict(t='24V 10E 4D', size=180, color='Y', slam=0.4), dict(t='EM 38 JOGOS', size=100)]),
 dict(bg='claro', say='É a terceira maior pontuação de um campeão com vinte clubes.', cap='É a terceira maior pontuação de um campeão com 20 clubes.', items=[
   dict(t='3ª', size=340, color='RED', slam=1.0), dict(t='MAIOR PONTUAÇÃO', size=110, color='INK'), dict(t='de um campeão com 20 clubes', size=64, color='INK', font='sans')]),
 dict(bg='escuro', min=4.0, say='Só perde para o Flamengo de 2019 e o Galo de 2021.', cap='Só perde para o Flamengo de 2019 (90) e o Atlético-MG de 2021 (84).', items=[
   dict(bars=[['FLA 2019', 90], ['CAM 2021', 84], ['FLA 2026', 82]], h=110, gap=50, hi=['FLA 2026'], labelW=330, barW=330, numW=130, max=90)]),
 dict(bg='marca', say='O título saiu duas rodadas antes, num um a um com o próprio Palmeiras.', cap='O título saiu 2 rodadas antes, num 1 a 1 com o próprio Palmeiras.', items=[
   dict(duel=['Palmeiras', '1 x 1', 'Flamengo']), dict(t='21/11', size=260, color='Y', slam=2.4)]),
 dict(bg='claro', say='E ainda teve o melhor ataque, com setenta e seis gols.', cap='E ainda teve o melhor ataque, com 76 gols.', items=[
   dict(t='76', size=340, color='RED', slam=1.9), dict(t='GOLS', size=140, color='INK'), dict(t='MELHOR ATAQUE', size=90, color='INK')]),
 dict(bg='blog', say='Pedro foi artilheiro, com vinte e um, empatado com o Viveros.', cap='Pedro foi artilheiro, com 21, empatado com o Viveros.', items=[
   dict(badge='Flamengo', size=110), dict(t='21', size=320, color='Y', slam=1.6), dict(t='PEDRO ARTILHEIRO', size=96)]),
 dict(bg='escuro', say='Somando o Carioca, foram duas taças.', items=[
   dict(t='2', size=360, color='Y', slam=1.2), dict(t='TAÇAS', size=150), dict(t='Carioca e Brasileirão', size=70, font='sans')]),
 dict(bg='claro', panel='Y', say='E o Palmeiras?', items=[
   dict(badge='Palmeiras', size=130), dict(t='E O PALMEIRAS?', size=120, color='INK', slam=0.4)]),
 dict(bg='marca', say='Campeão da Libertadores: um a zero no Estudiantes, em Montevidéu.', cap='Campeão da Libertadores: 1 a 0 no Estudiantes, em Montevidéu.', items=[
   dict(duel=['Palmeiras', '1 x 0', 'Estudiantes']), dict(t='LIBERTADORES', size=140, color='Y', slam=0.9)]),
 dict(bg='escuro', say='É a quarta Libertadores do Palmeiras.', cap='É a quarta Libertadores do Palmeiras: 1999, 2020, 2021 e 2026.', items=[
   dict(t='4ª', size=340, color='Y', slam=1.0), dict(t='1999 · 2020 · 2021 · 2026', size=76, font='sans')]),
 dict(bg='claro', say='Na Copa do Brasil, dois a um no Grêmio. É o quinto título.', cap='Na Copa do Brasil, 2 a 1 no Grêmio. É o quinto título.', items=[
   dict(duel=['Palmeiras', '2 x 1', 'Grêmio']), dict(t='COPA DO BRASIL', size=120, color='RED', slam=0.5), dict(t='5º TÍTULO', size=110, color='INK', slam=2.2)]),
 dict(bg='marca', say='Somando o Paulistão, foram três taças.', items=[
   dict(t='3', size=360, color='Y', slam=1.2), dict(t='TAÇAS', size=150), dict(t='Paulistão, Copa do Brasil', size=60, font='sans'), dict(t='e Libertadores', size=60, font='sans')]),
 dict(bg='escuro', say='Nas taças, três a dois para o Palmeiras. No Brasileirão, deu Flamengo.', cap='Nas taças, 3 a 2 para o Palmeiras. No Brasileirão, deu Flamengo.', items=[
   dict(duel=['Palmeiras', '3 x 2', 'Flamengo']), dict(t='NAS TAÇAS', size=120, color='Y', slam=0.4)]),
 dict(bg='claro', panel='Y', say='E pra você, 2026 foi de quem? Comenta um pra Flamengo, dois pra Palmeiras.', cap='E pra você, 2026 foi de quem? Comenta 1 pra Flamengo, 2 pra Palmeiras.', items=[
   dict(t='DE QUEM FOI?', size=140, color='INK', slam=0.6), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=2.6), dict(t='1 Flamengo · 2 Palmeiras', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Exame, Flashscore, Lance!,', size=30, color='INK', font='sans', muted=True), dict(t='Correio da Manhã, O Povo, Buenos Aires Herald', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['2026', '82', '24V 10E 4D', '24', '10', '4', '38', '3ª', '20', '2019', '90', '2021', '84', '81', '2022', 'FLA 2019', 'CAM 2021', 'FLA 2026', 'PAL 2022', '1 x 1', '1 a 1', '21/11', '2', '76', '21', '1 x 0', '1 a 0', '4ª', '1999', '2020', '1999 · 2020 · 2021 · 2026', '2 x 1', '2 a 1', '5º', '3', '3 x 2', '3 a 2', '1', 'x']
