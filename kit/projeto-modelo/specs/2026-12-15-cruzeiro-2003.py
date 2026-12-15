NAME = 'cruzeiro-2003-100-pontos'
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Cem pontos num Brasileirão. Só um time conseguiu.', items=[
   dict(t='100', size=400, color='INK', slam=0.02), dict(t='PONTOS', size=150, color='INK'), dict(t='SÓ UM TIME FEZ', size=110, color='RED'), dict(t='quem?', size=80, color='INK', font='sans')]),
 dict(bg='escuro', say='Foi o Cruzeiro de 2003.', items=[
   dict(badge='Cruzeiro', size=130), dict(t='2003', size=320, color='Y', slam=0.6)]),
 dict(bg='claro', say='O primeiro campeão dos pontos corridos.', items=[
   dict(t='1º CAMPEÃO', size=170, color='INK', slam=0.5), dict(t='dos pontos corridos', size=90, color='INK')]),
 dict(bg='marca', say='Eram vinte e quatro times e quarenta e seis rodadas.', cap='Eram 24 times e 46 rodadas.', items=[
   dict(t='24 TIMES', size=190, color='Y'), dict(t='46', size=330, color='Y', slam=1.4), dict(t='rodadas', size=100)]),
 dict(bg='escuro', say='O Cruzeiro venceu trinta e uma vezes.', cap='O Cruzeiro venceu 31 vezes.', items=[
   dict(t='31', size=420, color='Y', slam=0.5), dict(t='vitórias', size=110)]),
 dict(bg='blog', say='Empatou sete e perdeu oito.', cap='Empatou 7 e perdeu 8.', items=[
   dict(t='7 empates', size=150), dict(t='8 derrotas', size=150, color='Y', slam=0.9)]),
 dict(bg='claro', panel='Y', say='Total: cem pontos, setenta e dois e meio por cento de aproveitamento.', cap='Total: 100 pontos, 72,5% de aproveitamento.', items=[
   dict(t='100 PONTOS', size=180, color='INK', slam=0.3), dict(t='72,5%', size=260, color='RED', slam=1.6), dict(t='de aproveitamento', size=80, color='INK', font='sans')]),
 dict(bg='escuro', say='O ataque fez cento e dois gols.', cap='O ataque fez 102 gols.', items=[
   dict(t='102', size=420, color='Y', slam=0.6), dict(t='gols marcados', size=100)]),
 dict(bg='marca', say='Mais de dois gols por jogo.', cap='Mais de 2 gols por jogo.', items=[
   dict(t='2,2', size=400, color='Y', slam=0.4), dict(t='gols por jogo', size=100)]),
 dict(bg='claro', say='Sofreu quarenta e sete. Saldo de cinquenta e cinco.', cap='Sofreu 47. Saldo de +55.', items=[
   dict(t='47 sofridos', size=150, color='INK'), dict(t='+55', size=330, color='GREEN', slam=1.2), dict(t='de saldo', size=90, color='INK')]),
 dict(bg='escuro', say='O craque do time era Alex: vinte e três gols.', cap='O craque do time era Alex: 23 gols.', items=[
   dict(t='ALEX', size=200), dict(t='23', size=360, color='Y', slam=1.2), dict(t='gols', size=100)]),
 dict(bg='blog', say='E Aristizábal fez mais vinte e um.', cap='E Aristizábal fez mais 21.', items=[
   dict(t='ARISTIZÁBAL', size=130), dict(t='21', size=380, color='Y', slam=0.9), dict(t='gols', size=100)]),
 dict(bg='claro', say='A maior goleada: sete a zero no Bahia.', cap='A maior goleada: 7 a 0 no Bahia.', items=[
   dict(t='MAIOR GOLEADA', size=120, color='INK'), dict(duel=['Cruzeiro', '7 x 0', 'Bahia'], slam=1.0)]),
 dict(bg='claro', panel='Y', say='Alex fez cinco gols nesse jogo.', cap='Alex fez 5 gols nesse jogo.', items=[
   dict(t='ALEX', size=170, color='INK'), dict(t='5 GOLS', size=280, color='RED', slam=0.5), dict(t='num jogo só', size=90, color='INK')]),
 dict(bg='marca', say='O título veio na rodada quarenta e quatro, em trinta de novembro.', cap='O título veio na rodada 44, em 30/11/2003.', items=[
   dict(t='TÍTULO', size=150), dict(t='RODADA 44', size=200, color='Y', slam=1.0), dict(t='30/11/2003', size=90, font='sans')]),
 dict(bg='escuro', say='Um ano depois, o Santos fez cento e três gols e passou esse ataque.', cap='Um ano depois, o Santos fez 103 gols e passou esse ataque.', items=[
   dict(badge='Santos', size=120), dict(t='103', size=380, color='Y', slam=1.6), dict(t='gols em 2004', size=90)]),
 dict(bg='blog', say='Mas os cem pontos, nunca mais.', cap='Mas os 100 pontos, nunca mais.', items=[
   dict(t='100', size=400, color='Y', slam=0.5), dict(t='NUNCA MAIS', size=150)]),
 dict(bg='claro', say='Desde 2006 são só trinta e oito rodadas.', cap='Desde 2006 são só 38 rodadas.', items=[
   dict(t='DESDE 2006', size=150, color='INK'), dict(t='38', size=380, color='RED', slam=0.9), dict(t='rodadas', size=100, color='INK')]),
 dict(bg='marca', say='E o recorde nesse formato é do Flamengo de 2019: noventa pontos.', cap='O recorde nesse formato é do Flamengo de 2019: 90 pontos.', items=[
   dict(badge='Flamengo', size=120), dict(t='90', size=380, color='Y', slam=2.0), dict(t='pontos em 2019', size=90)]),
 dict(bg='claro', panel='Y', say='Foi o melhor campeão da história? Comenta aí e marca o cruzeirense.', cap='Foi o melhor campeão da história? Comenta e marca o cruzeirense.', items=[
   dict(t='O MELHOR', size=180, color='INK'), dict(t='DA HISTÓRIA?', size=170, color='RED', slam=0.6), dict(t='marca o cruzeirense', size=66, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Goal, Jovem Pan, Band e O Povo', size=34, color='INK', font='sans', muted=True)]),
]
