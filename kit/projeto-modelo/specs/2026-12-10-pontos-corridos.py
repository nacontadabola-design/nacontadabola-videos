NAME = 'pontos-corridos-quiz'
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Quem é o maior campeão dos pontos corridos? Responde rápido.', items=[
   dict(t='QUEM TEM', size=190, color='INK', slam=0.02), dict(t='MAIS?', size=280, color='INK'), dict(badges=['Flamengo', 'Palmeiras', 'Corinthians'], size=96), dict(t='Brasileirão desde 2003', size=70, color='INK', font='sans')]),
 dict(bg='escuro', say='Desde 2003, foram vinte e quatro edições.', cap='Desde 2003, foram 24 edições.', items=[
   dict(t='24', size=420, color='Y', slam=0.5), dict(t='edições desde 2003', size=90)]),
 dict(bg='marca', say='E só nove clubes levantaram a taça.', cap='E só 9 clubes levantaram a taça.', items=[
   dict(t='9', size=460, color='Y', slam=0.4), dict(t='clubes campeões', size=100)]),
 dict(bg='blog', say='E só três clubes passaram de três títulos.', cap='E só 3 clubes passaram de 3 títulos.', items=[
   dict(t='3', size=420, color='Y', slam=0.5), dict(t='clubes com mais de 3', size=90), dict(t='quem são eles?', size=66, font='sans')]),
 dict(bg='claro', panel='Y', say='Pensa aí. Três, dois, um.', cap='Pensa aí. 3, 2, 1.', items=[
   dict(t='3, 2, 1...', size=220, color='INK', slam=0.6), dict(t='quem tem mais?', size=90, color='INK')]),
 dict(bg='escuro', say='Fluminense tem dois: 2010 e 2012.', items=[
   dict(badge='Fluminense'), dict(t='2', size=360, color='Y', slam=0.5), dict(t='2010 e 2012', size=70, font='sans')]),
 dict(bg='claro', say='Cruzeiro tem três: 2003, 2013 e 2014.', items=[
   dict(badge='Cruzeiro'), dict(t='3', size=360, color='GREEN', slam=0.5), dict(t='2003, 2013 e 2014', size=70, color='INK', font='sans')]),
 dict(bg='blog', say='São Paulo também tem três, o tri seguido de 2006 a 2008.', items=[
   dict(badge='São Paulo'), dict(t='3', size=360, color='Y', slam=0.6), dict(t='tri seguido: 2006 a 2008', size=66, font='sans')]),
 dict(bg='escuro', say='Corinthians tem quatro, o último em 2017.', items=[
   dict(badge='Corinthians'), dict(t='4', size=360, color='Y', slam=0.5), dict(t='2005, 2011, 2015 e 2017', size=62, font='sans')]),
 dict(bg='claro', say='Palmeiras também tem quatro, o último em 2023.', items=[
   dict(badge='Palmeiras'), dict(t='4', size=360, color='GREEN', slam=0.6), dict(t='2016, 2018, 2022 e 2023', size=62, color='INK', font='sans')]),
 dict(bg='claro', panel='Y', say='Mas o maior campeão é...', items=[
   dict(t='O MAIOR É...', size=170, color='INK', slam=0.3)]),
 dict(bg='escuro', say='Flamengo, com cinco títulos.', cap='Flamengo, com 5 títulos.', items=[
   dict(badge='Flamengo', size=130), dict(t='5', size=460, color='Y', slam=0.3), dict(t='títulos', size=90)]),
 dict(bg='marca', say='Um em 2009, e quatro desde 2019.', cap='Um em 2009, e 4 desde 2019.', items=[
   dict(t='2009', size=110), dict(t='2019, 2020', size=110), dict(t='2025, 2026', size=130, color='Y', slam=1.4)]),
 dict(bg='claro', say='O quinto veio em novembro, no empate com o Palmeiras.', items=[
   dict(duel=['Palmeiras', '1 x 1', 'Flamengo']), dict(t='36ª rodada, 21/11', size=70, color='INK', font='sans'), dict(t='TÍTULO', size=200, color='RED', slam=1.5)]),
 dict(bg='blog', say='E o Palmeiras foi vice nas duas últimas edições.', items=[
   dict(badge='Palmeiras'), dict(t='VICE', size=280, color='Y', slam=0.9), dict(t='2025 e 2026', size=90)]),
 dict(bg='escuro', say='Nas últimas onze edições, os dois ganharam oito.', cap='Nas últimas 11 edições, os dois ganharam 8.', items=[
   dict(badges=['Flamengo', 'Palmeiras'], size=100), dict(t='8 de 11', size=300, color='Y', slam=1.2), dict(t='títulos desde 2016', size=70, font='sans')]),
 dict(bg='claro', say='Só Corinthians, Atlético e Botafogo furaram a fila.', items=[
   dict(badges=['Corinthians', 'Atlético-MG', 'Botafogo'], size=96), dict(t='2017, 2021, 2024', size=110, color='INK', slam=1.0)]),
 dict(bg='marca', say='Santos, Atlético e Botafogo têm um título cada.', cap='Santos, Atlético e Botafogo têm 1 título cada.', items=[
   dict(badges=['Santos', 'Atlético-MG', 'Botafogo'], size=96), dict(t='1 cada', size=260, color='Y', slam=1.1)]),
 dict(bg='claro', panel='Y', say='O Palmeiras alcança o Flamengo? Comenta o seu time e marca o rival.', items=[
   dict(duel=['Flamengo', '5 x 4', 'Palmeiras']), dict(t='ALCANÇA?', size=200, color='INK', slam=0.9)]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Flashscore, Tribuna de Jundiaí e iMirante', size=34, color='INK', font='sans', muted=True)]),
]
