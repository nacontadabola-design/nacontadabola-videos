NAME = 'libertadores-brasil-26'
SPEED = 1.06
# Fontes (conferidas em 02/01/2027), todas de 28/11/2026, dia da final:
# O Liberal / Estadao Conteudo, Band / Estadao Conteudo, Flashscore, Revista Oeste, Jornal de Brasilia.
#   Ranking por pais: Brasil 26, Argentina 25, Uruguai 8, Colombia 3, Paraguai 3, Chile 1, Equador 1 (todas).
#   Empate 25 x 25 em 2025 com o 4o titulo do Flamengo (O Liberal, Band, Oeste).
#   8 titulos brasileiros seguidos 2019-2026 (todas); FLA e PAL ganharam 6 dos 8.
#   Final 2026: Palmeiras 1 x 0 Estudiantes, Centenario, Montevideu (Flashscore, Oeste, JdB); PAL 4 = FLA 4.
#   Ultimo titulo argentino: River Plate 2018 (Flashscore, Oeste, JdB).
#   Seculo 21 (2001-2026, 26 edicoes): Brasil 15 (Oeste; confere com a lista do JdB).
#   Maior campeao: Independiente 7 (todas).
# Evitado: "primeira vez a frente" (pela lista, o Brasil liderou em 1962-64); dizemos so "agora e o pais com mais titulos".
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Vinte e seis a vinte e cinco. O Brasil agora é o país com mais Libertadores.', items=[
   dict(t='26 x 25', size=290, color='INK', slam=0.02), dict(t='LIBERTADORES', size=124, color='INK'), dict(t='BRASIL NA FRENTE', size=96, color='RED')]),
 dict(bg='escuro', say='Com o tetra do Palmeiras, o Brasil chegou a vinte e seis títulos.', cap='Com o tetra do Palmeiras, o Brasil chegou a 26 títulos.', items=[
   dict(badge='Palmeiras', size=120), dict(t='26', size=330, color='Y', slam=1.6), dict(t='TÍTULOS DO BRASIL', size=92)]),
 dict(bg='marca', say='A Argentina ficou com vinte e cinco.', cap='A Argentina ficou com 25.', items=[
   dict(t='25', size=330, color='Y', slam=1.0), dict(t='ARGENTINA', size=140)]),
 dict(bg='claro', panel='Y', say='Mas como o Brasil virou esse jogo?', items=[
   dict(t='COMO O BRASIL', size=124, color='INK'), dict(t='VIROU?', size=170, color='RED', slam=0.9)]),
 dict(bg='escuro', say='Oito títulos brasileiros seguidos, de 2019 a 2026.', cap='8 títulos brasileiros seguidos, de 2019 a 2026.', items=[
   dict(t='8', size=340, color='Y', slam=0.6), dict(t='SEGUIDOS', size=140), dict(t='2019 A 2026', size=100, color='Y')]),
 dict(bg='blog', say='Flamengo e Palmeiras ganharam seis desses oito.', cap='Flamengo e Palmeiras ganharam 6 desses 8.', items=[
   dict(badges=['Flamengo', 'Palmeiras'], size=110), dict(t='6 DE 8', size=260, color='Y', slam=1.4)]),
 dict(bg='marca', say='Em 2025, o quarto título do Flamengo empatou a conta.', cap='Em 2025, o 4º título do Flamengo empatou a conta.', items=[
   dict(badge='Flamengo', size=110), dict(t='25 x 25', size=260, color='Y', slam=1.8), dict(t='EMPATE EM 2025', size=96)]),
 dict(bg='escuro', say='Em 2026, o Palmeiras fez um a zero no Estudiantes.', cap='Em 2026, o Palmeiras fez 1 a 0 no Estudiantes.', items=[
   dict(badge='Palmeiras', size=110), dict(t='1 x 0', size=300, color='Y', slam=2.2), dict(t='NO ESTUDIANTES', size=96)]),
 dict(bg='claro', say='E igualou o Flamengo: quatro taças cada.', cap='E igualou o Flamengo: 4 taças cada.', items=[
   dict(badges=['Palmeiras', 'Flamengo'], size=110), dict(t='4 x 4', size=280, color='INK', slam=1.3)]),
 dict(bg='escuro', min=4.0, say='O ranking: Brasil vinte e seis, Argentina vinte e cinco, Uruguai oito.', cap='O ranking: Brasil 26, Argentina 25, Uruguai 8.', items=[
   dict(bars=[['Brasil', 26], ['Argentina', 25], ['Uruguai', 8]], h=100, gap=44, hi=['Brasil'], labelW=330, barW=360)]),
 dict(bg='blog', min=3.8, say='Colômbia e Paraguai têm três. Chile e Equador, um cada.', items=[
   dict(bars=[['Colômbia', 3], ['Paraguai', 3], ['Chile', 1], ['Equador', 1]], h=96, gap=36, max=26, labelW=330, barW=360)]),
 dict(bg='claro', panel='Y', say='E a Argentina?', items=[
   dict(t='E A', size=150, color='INK'), dict(t='ARGENTINA?', size=160, color='RED', slam=0.4)]),
 dict(bg='escuro', say='O último título argentino foi do River Plate, em 2018.', cap='O último título argentino foi do River Plate, em 2018.', items=[
   dict(t='2018', size=300, color='Y', slam=2.0), dict(t='RIVER PLATE', size=120), dict(t='ÚLTIMO TÍTULO', size=90)]),
 dict(bg='marca', say='Neste século, o Brasil venceu quinze das vinte e seis edições.', cap='Neste século, o Brasil venceu 15 das 26 edições.', items=[
   dict(t='15 DE 26', size=240, color='Y', slam=1.9), dict(t='DESDE 2001', size=110)]),
 dict(bg='claro', say='Mas o maior campeão ainda é argentino: o Independiente, com sete.', cap='Mas o maior campeão ainda é argentino: o Independiente, com 7.', items=[
   dict(t='7', size=340, color='INK', slam=2.6), dict(t='INDEPENDIENTE', size=110, color='RED'), dict(t='MAIOR CAMPEÃO', size=90, color='INK')]),
 dict(bg='claro', panel='Y', say='Em 2027 a Argentina empata de novo? Comenta um pra sim, dois pra não.', cap='Em 2027 a Argentina empata de novo? Comenta 1 pra sim, 2 pra não.', items=[
   dict(t='2027', size=250, color='INK', slam=0.9), dict(t='EMPATA DE NOVO?', size=104, color='INK'), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=3.0), dict(t='1 sim · 2 não', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Estadão/O Liberal, Flashscore, Revista Oeste, J. de Brasília', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['26', '25', '26 x 25', '25 x 25', '8', '2019', '2026', '6', '6 DE 8', '2025', '4', '4º', '1 x 0', '1', '0', '4 x 4', '3', '2018', '15', '15 DE 26', '2001', '7', '2027', '2', '12']
