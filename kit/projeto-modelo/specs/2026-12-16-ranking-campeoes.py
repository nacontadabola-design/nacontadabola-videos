NAME = 'ranking-campeoes-brasileiros'
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Doze contra dez. Quem é o maior campeão brasileiro?', items=[
   dict(badges=['Palmeiras', 'Flamengo'], size=110), dict(t='12 x 10', size=300, color='INK', slam=0.02), dict(t='QUEM É O MAIOR?', size=120, color='RED')]),
 dict(bg='escuro', say='Em vinte e um de novembro, o Flamengo foi campeão de 2026.', cap='Em 21/11, o Flamengo foi campeão de 2026.', items=[
   dict(badge='Flamengo', size=110), dict(t='2026', size=320, color='Y', slam=1.6), dict(t='CAMPEÃO', size=120)]),
 dict(bg='marca', say='Um a um com o Palmeiras, na trigésima sexta rodada.', cap='1 x 1 com o Palmeiras, na 36ª rodada.', items=[
   dict(badges=['Palmeiras', 'Flamengo'], size=100), dict(t='1 x 1', size=320, color='Y', slam=0.5), dict(t='36ª rodada', size=100)]),
 dict(bg='claro', say='Foi o décimo título do Flamengo.', items=[
   dict(t='10º', size=380, color='RED', slam=0.9), dict(t='TÍTULO', size=150, color='INK')]),
 dict(bg='blog', say='Contando 1987, que a CBF e o STF dão só ao Sport.', cap='Contando 1987, que a CBF e o STF dão só ao Sport.', items=[
   dict(t='1987', size=300, color='Y', slam=0.6), dict(badge='Sport', size=100), dict(t='CBF e STF: só o Sport', size=70, font='sans')]),
 dict(bg='escuro', say='Agora, o ranking. Do quinto ao primeiro.', items=[
   dict(t='TOP 5', size=340, color='Y', slam=0.4), dict(t='títulos brasileiros', size=100)]),
 dict(bg='claro', say='Em quinto, o São Paulo, com seis títulos.', cap='Em 5º, o São Paulo, com 6 títulos.', items=[
   dict(t='5º', size=130, color='INK'), dict(badge='São Paulo', size=110), dict(t='6', size=360, color='RED', slam=1.2)]),
 dict(bg='marca', say='Três deles seguidos: 2006, 2007 e 2008.', items=[
   dict(t='TRI SEGUIDO', size=150, color='Y', slam=0.3), dict(t='2006, 2007 e 2008', size=100)]),
 dict(bg='claro', say='Em quarto, o Corinthians, com sete.', cap='Em 4º, o Corinthians, com 7.', items=[
   dict(t='4º', size=130, color='INK'), dict(badge='Corinthians', size=110), dict(t='7', size=360, color='RED', slam=1.0)]),
 dict(bg='escuro', say='O último veio em 2017.', items=[
   dict(t='ÚLTIMO', size=130), dict(t='2017', size=320, color='Y', slam=0.6)]),
 dict(bg='escuro', say='Em terceiro, o Santos, com oito.', cap='Em 3º, o Santos, com 8.', items=[
   dict(t='3º', size=130), dict(badge='Santos', size=110), dict(t='8', size=360, color='Y', slam=1.0)]),
 dict(bg='claro', say='Seis deles nos anos sessenta.', cap='6 deles nos anos 60.', items=[
   dict(t='6', size=360, color='RED', slam=0.4), dict(t='nos anos 60', size=110, color='INK')]),
 dict(bg='escuro', say='Em segundo, o Flamengo, com dez.', cap='Em 2º, o Flamengo, com 10.', items=[
   dict(t='2º', size=130), dict(badge='Flamengo', size=110), dict(t='10', size=360, color='Y', slam=1.0)]),
 dict(bg='claro', say='Cinco deles nos pontos corridos. Ninguém tem mais.', cap='5 deles nos pontos corridos. Ninguém tem mais.', items=[
   dict(t='5', size=360, color='RED', slam=0.4), dict(t='nos pontos corridos', size=95, color='INK')]),
 dict(bg='claro', panel='Y', say='E em primeiro lugar...', items=[
   dict(t='E O', size=200, color='INK'), dict(t='MAIOR...', size=240, color='RED', slam=0.6)]),
 dict(bg='escuro', say='O Palmeiras, com doze títulos.', cap='O Palmeiras, com 12 títulos.', items=[
   dict(t='1º', size=130), dict(badge='Palmeiras', size=120), dict(t='12', size=380, color='Y', slam=0.6)]),
 dict(bg='marca', say='Dois deles no mesmo ano: 1967, Taça Brasil e Robertão.', cap='2 em 1967: Taça Brasil e Robertão.', items=[
   dict(t='2 EM 1967', size=200, color='Y', slam=1.0), dict(t='Taça Brasil e Robertão', size=90)]),
 dict(bg='claro', say='O último foi em 2023.', items=[
   dict(t='ÚLTIMO', size=130, color='INK'), dict(t='2023', size=320, color='RED', slam=0.5)]),
 dict(bg='blog', say='Ao todo, dezessete clubes já foram campeões brasileiros.', cap='Ao todo, 17 clubes já foram campeões brasileiros.', items=[
   dict(t='17', size=380, color='Y', slam=0.6), dict(t='CLUBES CAMPEÕES', size=110)]),
 dict(bg='escuro', say='Logo atrás do top 5: Cruzeiro, Fluminense e Vasco, com quatro cada.', cap='Logo atrás: Cruzeiro, Fluminense e Vasco, com 4 cada.', items=[
   dict(badges=['Cruzeiro', 'Fluminense', 'Vasco'], size=95), dict(t='4 CADA', size=220, color='Y', slam=2.0)]),
 dict(bg='claro', panel='Y', say='O Flamengo alcança o Palmeiras? Comenta aí e marca o palmeirense.', cap='O Flamengo alcança o Palmeiras? Comenta e marca o palmeirense.', items=[
   dict(badges=['Flamengo', 'Palmeiras'], size=95), dict(t='ALCANÇA?', size=180, color='RED', slam=0.8), dict(t='marca o palmeirense', size=66, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Flashscore, Imirante e ABC do ABC', size=34, color='INK', font='sans', muted=True)]),
]
