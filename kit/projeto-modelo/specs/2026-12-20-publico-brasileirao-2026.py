NAME = 'publico-brasileirao-2026'
# Fonte: Maquina do Esporte, 08/12/2026 ("Publico do Brasileirao cai 5,3% em 2026, mas receita com bilheteria alcanca R$ 539,5 milhoes")
# e 15/12/2026 ("Brasileirao fica abaixo de 10 milhoes de torcedores pela primeira vez em quatro edicoes").
# Conferido: 9.550.316 / 380 = 25.132; 10.089.319 - 9.550.316 = 539.003 (5,3%); 539,5 mi / 9.550.316 = R$ 56,49.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='O Brasileirão 2026 perdeu quinhentos e trinta e nove mil torcedores.', items=[
   dict(t='539 MIL', size=240, color='INK', slam=0.02), dict(t='TORCEDORES', size=130, color='RED'), dict(t='A MENOS', size=130, color='RED'), dict(t='Brasileirão 2026', size=80, color='INK', font='sans')]),
 dict(bg='escuro', say='No ano, foram nove milhões e meio de pessoas nos estádios.', cap='No ano, foram 9.550.316 pessoas nos estádios.', items=[
   dict(t='9.550.316', size=190, color='Y', slam=0.9), dict(t='torcedores em 2026', size=80)]),
 dict(bg='marca', say='Pela primeira vez em quatro edições, abaixo de dez milhões.', cap='Pela primeira vez em quatro edições, abaixo de 10 milhões.', items=[
   dict(t='ABAIXO DE', size=120), dict(t='10 MILHÕES', size=190, color='Y', slam=1.2)]),
 dict(bg='claro', say='Uma queda de cinco vírgula três por cento.', cap='Uma queda de 5,3%.', items=[
   dict(t='5,3%', size=300, color='RED', slam=0.7), dict(t='DE QUEDA', size=140, color='INK')]),
 dict(bg='blog', say='A média caiu para vinte e cinco mil por jogo.', cap='A média caiu para 25.132 por jogo.', items=[
   dict(t='25.132', size=250, color='Y', slam=0.8), dict(t='por jogo em 2026', size=80)]),
 dict(bg='escuro', say='Em 2025, eram vinte e seis mil e quinhentos.', cap='Em 2025, eram 26.551 por jogo.', items=[
   dict(t='2025', size=130), dict(t='26.551', size=250, color='Y', slam=0.7)]),
 dict(bg='claro', panel='Y', say='Mas o dinheiro foi na contramão.', items=[
   dict(t='MAS O DINHEIRO', size=120, color='INK'), dict(t='SUBIU', size=280, color='RED', slam=0.7)]),
 dict(bg='marca', say='A bilheteria bruta chegou a quinhentos e trinta e nove milhões de reais.', cap='A bilheteria bruta chegou a R$ 539,5 milhões.', items=[
   dict(t='BILHETERIA', size=120), dict(t='R$ 539,5 MI', size=180, color='Y', slam=1.3)]),
 dict(bg='escuro', say='Quatro vírgula um por cento a mais que em 2025.', cap='4,1% a mais que em 2025.', items=[
   dict(t='+4,1%', size=280, color='Y', slam=0.6), dict(t='contra 2025', size=90)]),
 dict(bg='claro', say='O motivo? O ingresso ficou mais caro.', items=[
   dict(t='INGRESSO', size=170, color='INK'), dict(t='MAIS CARO', size=165, color='RED', slam=0.9)]),
 dict(bg='blog', say='Em 2025, o tíquete médio era de cinquenta e um reais.', cap='Em 2025, o tíquete médio era de R$ 51,35.', items=[
   dict(t='TÍQUETE MÉDIO 2025', size=90), dict(t='R$ 51,35', size=230, color='Y', slam=1.0)]),
 dict(bg='escuro', say='Em 2026, subiu para cinquenta e seis e quarenta e nove.', cap='Em 2026, subiu para R$ 56,49.', items=[
   dict(t='TÍQUETE MÉDIO 2026', size=90), dict(t='R$ 56,49', size=230, color='Y', slam=0.9)]),
 dict(bg='claro', panel='Y', say='No Flamengo, o tíquete médio chegou a oitenta e cinco reais.', cap='No Flamengo, o tíquete médio chegou a R$ 85,41.', items=[
   dict(badge='Flamengo', size=120), dict(t='R$ 85,41', size=230, color='RED', slam=1.1), dict(t='por ingresso', size=80, color='INK')]),
 dict(bg='marca', say='Quem mais perdeu público foi o Cruzeiro.', items=[
   dict(badge='Cruzeiro', size=130), dict(t='MAIS PERDEU', size=140, color='Y', slam=0.9)]),
 dict(bg='escuro', say='A média caiu vinte e quatro vírgula cinco por cento.', cap='A média caiu 24,5%: de 45.668 para 34.459.', items=[
   dict(t='45.668', size=130), dict(t='34.459', size=200, color='Y', slam=0.5), dict(t='24,5% a menos', size=100, color='RED')]),
 dict(bg='claro', say='O Palmeiras também caiu: dezesseis vírgula três por cento.', cap='O Palmeiras também caiu: 16,3% a menos.', items=[
   dict(badge='Palmeiras', size=120), dict(t='16,3%', size=250, color='RED', slam=1.1), dict(t='a menos por jogo', size=80, color='INK')]),
 dict(bg='blog', say='Quem mais cresceu foi o Grêmio: vinte e nove vírgula cinco por cento.', cap='Quem mais cresceu foi o Grêmio: 29,5% a mais.', items=[
   dict(badge='Grêmio', size=120), dict(t='+29,5%', size=250, color='Y', slam=1.0)]),
 dict(bg='escuro', say='De vinte e cinco mil para trinta e três mil por jogo.', cap='De 25.515 para 33.050 por jogo.', items=[
   dict(t='25.515', size=130), dict(t='33.050', size=220, color='Y', slam=0.6), dict(t='média por jogo', size=80)]),
 dict(bg='marca', say='Menos gente e ingresso mais caro. Você ainda vai ao estádio? Comenta aí.', cap='Menos gente e ingresso mais caro. Você ainda vai ao estádio? Comenta aí.', items=[
   dict(t='E VOCÊ', size=150), dict(t='AINDA VAI?', size=190, color='Y', slam=1.5), dict(t='comenta o seu time', size=70, font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fonte: Máquina do Esporte (08 e 15/12/2026)', size=30, color='INK', font='sans', muted=True)]),
]
