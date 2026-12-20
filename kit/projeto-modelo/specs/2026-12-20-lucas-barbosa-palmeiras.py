NAME = 'lucas-barbosa-palmeiras'
# Fontes: ESPN (18/12/2026 21h34: 5 mi euros ~ R$ 30 mi, Erick Bele 19 anos, recompra 6 mi euros, contrato de 5 anos,
# 50 jogos 9 gols 10 assist. em 2026, 25 anos); Lance! (19/12/2026: R$ 45 mi por 80%, primeiro reforco para 2027, recompra);
# Terra (18/12: Juventude 2024 14 gols em 56 jogos; falta o sim do Bragantino); Revista Oeste (18/12: canhoto,
# Bragantino pagou ~R$ 16 mi no inicio de 2025, revelado pelo Santos); Futebol Interior (19/12 20h17: anuncio oficial aguardado).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='O Bragantino pagou dezesseis milhões. Agora pode vender por até quarenta e cinco.', items=[
   dict(badges=['Bragantino', 'Palmeiras'], size=100), dict(t='R$ 16 MI', size=150, color='INK'), dict(t='R$ 45 MI?', size=200, color='RED', slam=0.02), dict(t='Lucas Barbosa', size=90, color='INK', font='sans')]),
 dict(bg='escuro', say='O Palmeiras está perto de fechar com Lucas Barbosa, do Bragantino.', items=[
   dict(badges=['Palmeiras', 'Bragantino'], size=110), dict(t='LUCAS', size=170, color='Y', slam=1.4), dict(t='BARBOSA', size=170, color='Y')]),
 dict(bg='marca', say='Seria o primeiro reforço do Palmeiras para 2027.', items=[
   dict(t='1º REFORÇO', size=150), dict(t='2027', size=280, color='Y', slam=1.2)]),
 dict(bg='claro', say='Ele tem vinte e cinco anos e é canhoto.', cap='Ele tem 25 anos e é canhoto.', items=[
   dict(t='25 ANOS', size=230, color='INK', slam=0.5), dict(t='canhoto', size=110, color='GREEN')]),
 dict(bg='blog', say='Em 2026, foram cinquenta jogos pelo Bragantino.', cap='Em 2026, foram 50 jogos pelo Bragantino.', items=[
   dict(badge='Bragantino', size=110), dict(t='50 JOGOS', size=220, color='Y', slam=1.0)]),
 dict(bg='escuro', say='Nove gols e dez assistências.', cap='9 gols e 10 assistências.', items=[
   dict(t='9 GOLS', size=210, color='Y', slam=0.2), dict(t='10 ASSIST.', size=170, color='W', slam=0.9)]),
 dict(bg='claro', panel='Y', say='Dezenove participações em gol na temporada.', cap='19 participações em gol na temporada.', items=[
   dict(t='19', size=330, color='INK', slam=0.3), dict(t='PARTICIPAÇÕES', size=120, color='RED'), dict(t='EM GOL', size=120, color='RED')]),
 dict(bg='marca', say='Mas quanto o Palmeiras vai pagar? Aí as contas não batem.', items=[
   dict(t='QUANTO?', size=215, color='Y', slam=0.4), dict(t='as contas não batem', size=80)]),
 dict(bg='escuro', say='A ESPN fala em cinco milhões de euros, cerca de trinta milhões de reais.', cap='A ESPN fala em 5 milhões de euros, cerca de R$ 30 milhões.', items=[
   dict(t='ESPN', size=120), dict(t='R$ 30 MI', size=230, color='Y', slam=1.3), dict(t='5 milhões de euros', size=80)]),
 dict(bg='claro', say='O Lance fala em quarenta e cinco milhões por oitenta por cento dos direitos.', cap='O Lance! fala em R$ 45 milhões por 80% dos direitos.', items=[
   dict(t='LANCE!', size=120, color='INK'), dict(t='R$ 45 MI', size=230, color='RED', slam=1.3), dict(t='por 80% dos direitos', size=80, color='INK')]),
 dict(bg='blog', say='E tem mais: o meia Erick Belé, de dezenove anos, entra no negócio.', cap='E tem mais: o meia Erick Belé, de 19 anos, entra no negócio.', items=[
   dict(badge='Palmeiras', size=100), dict(t='ERICK BELÉ', size=170, color='Y', slam=1.6), dict(t='19 anos, vai ao Bragantino', size=70)]),
 dict(bg='escuro', say='Com recompra de seis milhões de euros, segundo a ESPN.', cap='Com recompra de 6 milhões de euros, segundo a ESPN.', items=[
   dict(t='RECOMPRA', size=150), dict(t='6 MI DE EUROS', size=150, color='Y', slam=0.9)]),
 dict(bg='claro', say='O contrato de Lucas Barbosa seria de cinco anos.', cap='O contrato de Lucas Barbosa seria de 5 anos.', items=[
   dict(t='CONTRATO', size=130, color='INK'), dict(t='5 ANOS', size=250, color='RED', slam=1.2)]),
 dict(bg='marca', say='E o Bragantino pagou cerca de dezesseis milhões por ele, no início de 2025.', cap='E o Bragantino pagou cerca de R$ 16 milhões por ele, no início de 2025.', items=[
   dict(badge='Bragantino', size=110), dict(t='R$ 16 MI', size=230, color='Y', slam=1.5), dict(t='início de 2025', size=80)]),
 dict(bg='escuro', say='Se o valor do Lance se confirmar, é quase o triplo.', items=[
   dict(t='QUASE', size=130), dict(t='O TRIPLO', size=200, color='Y', slam=1.0), dict(t='R$ 16 MI x R$ 45 MI', size=80)]),
 dict(bg='claro', say='Antes, no Juventude, foram catorze gols em cinquenta e seis jogos, em 2024.', cap='Antes, no Juventude: 14 gols em 56 jogos, em 2024.', items=[
   dict(badge='Juventude', size=110), dict(t='14 GOLS', size=220, color='RED', slam=1.4), dict(t='em 56 jogos (2024)', size=80, color='INK')]),
 dict(bg='blog', say='Ele foi revelado pelo Santos.', items=[
   dict(badge='Santos', size=130), dict(t='REVELADO', size=180, color='Y', slam=0.7), dict(t='clube formador', size=80)]),
 dict(bg='escuro', say='Até agora, não há anúncio oficial do Palmeiras.', items=[
   dict(t='SEM ANÚNCIO', size=135, color='Y', slam=0.9), dict(t='oficial, por enquanto', size=80)]),
 dict(bg='marca', say='Vale o investimento? Comenta aí e marca o palmeirense.', items=[
   dict(t='VALE?', size=280, color='Y', slam=0.5), dict(t='marca o palmeirense', size=70, font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: ESPN, Lance!, Terra, Revista Oeste', size=30, color='INK', font='sans', muted=True)]),
]
