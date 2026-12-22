NAME = 'neymar-renova'
# Fontes (21-22/12/2026): anuncio oficial do Santos na noite de 21/12 reproduzido por Folha Vitoria/Estadao (21/12 21h01),
# Campo Grande News (21/12 22h39), aRede (21/12 22h32), SBT News (22/12 00h31), CBN Santos (22/12 07h15), Tupi (22/12 08h22).
# Contrato ate 31/12/2027 (todas). 34 anos (Campo Grande). Desde a volta (jan/2025): 59 jogos, 23 gols, 13 assistencias
# (Folha/Estadao; bate com Tupi 28+31 jogos, 11+12 gols, 4+9 assist.). Total nas duas passagens: 291 jogos e 162 gols,
# 9o maior artilheiro do clube (Tupi, Campo Grande, aRede, CBN, SBT). Santos 7o com 56 pontos, Libertadores 2027 na fase
# preliminar (Tupi, Campo Grande, CBN); estreia contra o Everton (CHI) em fevereiro (CBN, Campo Grande); mais duas fases ate os
# grupos (CBN, Campo Grande). Campeao da Libertadores 2011; nao disputa desde 2012 (CBN). Salario nao divulgado.
# Divergencia evitada: jogos de 2026 (33 x 31) nao entram no video.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Neymar fica. O Santos renovou com ele até o fim de 2027.', items=[
   dict(badge='Santos', size=130), dict(t='ATÉ 2027', size=210, color='INK', slam=0.02), dict(t='NEYMAR FICA', size=140, color='RED')]),
 dict(bg='escuro', say='O anúncio oficial saiu na noite desta segunda, dia vinte e um.', cap='O anúncio oficial saiu na noite desta segunda, dia 21.', items=[
   dict(t='ANÚNCIO OFICIAL', size=120), dict(t='21/12', size=250, color='Y', slam=1.6)]),
 dict(bg='marca', say='O novo contrato vai até trinta e um de dezembro de 2027.', cap='O novo contrato vai até 31 de dezembro de 2027.', items=[
   dict(t='CONTRATO ATÉ', size=120), dict(t='31/12/2027', size=170, color='Y', slam=1.6)]),
 dict(bg='claro', say='O Príncipe da Vila segue em casa, disse o clube.', items=[
   dict(t='PRÍNCIPE DA VILA', size=110, color='INK'), dict(t='SEGUE EM CASA', size=125, color='RED', slam=0.9)]),
 dict(bg='blog', say='Neymar tem trinta e quatro anos.', cap='Neymar tem 34 anos.', items=[
   dict(t='34', size=330, color='Y', slam=0.6), dict(t='ANOS', size=130)]),
 dict(bg='escuro', say='Desde a volta ao Santos, em 2025, foram cinquenta e nove jogos.', cap='Desde a volta ao Santos, em 2025: 59 jogos.', items=[
   dict(t='DESDE A VOLTA', size=120), dict(t='59 JOGOS', size=190, color='Y', slam=2.1)]),
 dict(bg='marca', say='Vinte e três gols.', cap='23 gols.', items=[
   dict(t='23', size=330, color='Y', slam=0.3), dict(t='GOLS', size=150)]),
 dict(bg='claro', say='E treze assistências.', cap='E 13 assistências.', items=[
   dict(t='13', size=330, color='RED', slam=0.4), dict(t='ASSISTÊNCIAS', size=120, color='INK')]),
 dict(bg='blog', say='São trinta e seis participações em gol.', cap='São 36 participações em gol.', items=[
   dict(t='36', size=330, color='Y', slam=0.9), dict(t='PARTICIPAÇÕES EM GOL', size=80)]),
 dict(bg='escuro', say='Somando as duas passagens, são cento e sessenta e dois gols.', cap='Somando as duas passagens: 162 gols.', items=[
   dict(t='PELO SANTOS', size=120), dict(t='162 GOLS', size=190, color='Y', slam=2.0)]),
 dict(bg='marca', say='Em duzentos e noventa e um jogos.', cap='Em 291 jogos.', items=[
   dict(t='EM', size=110), dict(t='291 JOGOS', size=180, color='Y', slam=0.6)]),
 dict(bg='claro', panel='Y', say='Ele é o nono maior artilheiro da história do clube.', cap='Ele é o 9º maior artilheiro da história do clube.', items=[
   dict(t='9º', size=330, color='INK', slam=0.7), dict(t='MAIOR ARTILHEIRO', size=110, color='RED'), dict(badge='Santos', size=100)]),
 dict(bg='escuro', say='E agora vem a Libertadores.', items=[
   dict(t='AGORA VEM A', size=120), dict(t='LIBERTADORES', size=140, color='Y', slam=0.8)]),
 dict(bg='marca', say='O Santos terminou o Brasileirão em sétimo, com cinquenta e seis pontos.', cap='O Santos terminou o Brasileirão em 7º, com 56 pontos.', items=[
   dict(badge='Santos', size=110), dict(t='7º', size=260, color='Y', slam=2.0), dict(t='56 pontos', size=100)]),
 dict(bg='blog', say='Neymar foi campeão da Libertadores em 2011.', cap='Neymar foi campeão da Libertadores em 2011.', items=[
   dict(t='CAMPEÃO', size=150), dict(t='2011', size=280, color='Y', slam=1.8)]),
 dict(bg='escuro', say='E não joga o torneio desde 2012.', items=[
   dict(t='FORA DESDE', size=130), dict(t='2012', size=280, color='RED', slam=1.0)]),
 dict(bg='claro', panel='Y', say='Em 2027, serão quinze anos de espera.', cap='Em 2027, serão 15 anos de espera.', items=[
   dict(t='15 ANOS', size=200, color='INK', slam=1.2), dict(t='DE ESPERA', size=140, color='RED')]),
 dict(bg='marca', say='A estreia é na fase preliminar, em fevereiro, contra o Everton, do Chile.', items=[
   dict(t='FASE PRELIMINAR', size=110), dict(t='x EVERTON', size=160, color='Y', slam=2.6), dict(t='do Chile, em fevereiro', size=80)]),
 dict(bg='escuro', say='Para chegar aos grupos, são mais duas fases eliminatórias.', cap='Para chegar aos grupos, são mais 2 fases eliminatórias.', items=[
   dict(t='ATÉ OS GRUPOS', size=120), dict(t='+2 FASES', size=230, color='Y', slam=1.8)]),
 dict(bg='claro', panel='Y', say='Neymar leva o Santos à fase de grupos? Comenta aí e marca o santista.', items=[
   dict(t='NEYMAR LEVA', size=140, color='INK'), dict(t='O SANTOS?', size=170, color='RED', slam=1.2), dict(t='comenta e marca o santista', size=64, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Santos FC via Estadão, CBN Santos e Tupi (22/12/2026)', size=30, color='INK', font='sans', muted=True)]),
]
