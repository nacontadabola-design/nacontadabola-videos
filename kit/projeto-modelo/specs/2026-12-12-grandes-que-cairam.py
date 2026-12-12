NAME = 'grandes-que-cairam'
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Só dois dos doze grandes do Brasil nunca caíram para a Série B.', items=[
   dict(t='SÓ 2', size=330, color='INK', slam=0.02), dict(t='dos 12 grandes', size=110, color='INK'), dict(t='NUNCA CAÍRAM', size=120, color='RED'), dict(t='quais?', size=80, color='INK', font='sans')]),
 dict(bg='escuro', say='Com Botafogo e Inter rebaixados em 2026, a lista mudou.', items=[
   dict(badges=['Botafogo', 'Internacional'], size=110), dict(t='2026', size=300, color='Y', slam=0.6), dict(t='caíram juntos', size=90)]),
 dict(bg='marca', say='Agora, dez dos doze grandes já jogaram a Série B.', cap='Agora, 10 dos 12 grandes já jogaram a Série B.', items=[
   dict(t='10', size=420, color='Y', slam=0.6), dict(t='de 12 grandes', size=100), dict(t='já caíram', size=80, font='sans')]),
 dict(bg='claro', panel='Y', say='Quem caiu mais vezes? Vamos do topo.', items=[
   dict(t='QUEM CAIU', size=170, color='INK'), dict(t='MAIS?', size=260, color='INK', slam=0.5)]),
 dict(bg='escuro', say='Botafogo: quatro quedas.', cap='Botafogo: 4 quedas.', items=[
   dict(badge='Botafogo', size=130), dict(t='4', size=420, color='Y', slam=0.4), dict(t='quedas', size=100)]),
 dict(bg='claro', say='Em 2002, 2014 e 2020.', items=[
   dict(t='2002', size=150, color='INK'), dict(t='2014', size=150, color='INK'), dict(t='2020', size=150, color='INK', slam=1.2)]),
 dict(bg='blog', say='E agora, em 2026.', items=[
   dict(t='2026', size=320, color='RED', slam=0.4), dict(t='4ª queda', size=110)]),
 dict(bg='marca', say='Vasco também tem quatro.', cap='Vasco também tem 4.', items=[
   dict(badge='Vasco', size=130), dict(t='4', size=420, color='Y', slam=0.4), dict(t='quedas', size=100)]),
 dict(bg='claro', say='Em 2008, 2013, 2015 e 2020.', items=[
   dict(t='2008, 2013', size=140, color='INK'), dict(t='2015', size=140, color='INK'), dict(t='2020', size=230, color='RED', slam=1.3)]),
 dict(bg='escuro', say='Grêmio: três quedas, a última em 2021.', cap='Grêmio: 3 quedas, a última em 2021.', items=[
   dict(badge='Grêmio', size=130), dict(t='3', size=400, color='Y', slam=0.4), dict(t='1991, 2004 e 2021', size=70, font='sans')]),
 dict(bg='claro', say='E em 2026 escapou de novo.', items=[
   dict(badge='Grêmio', size=110), dict(t='ESCAPOU', size=220, color='GREEN', slam=0.5), dict(t='em 2026', size=90, color='INK')]),
 dict(bg='marca', say='Internacional: duas, em 2016 e 2026.', cap='Internacional: 2, em 2016 e 2026.', items=[
   dict(badge='Internacional', size=130), dict(t='2', size=400, color='Y', slam=0.5), dict(t='2016 e 2026', size=80, font='sans')]),
 dict(bg='blog', say='Palmeiras também tem duas: 2002 e 2012.', cap='Palmeiras também tem 2: 2002 e 2012.', items=[
   dict(badge='Palmeiras', size=130), dict(t='2', size=400, color='Y', slam=0.6), dict(t='2002 e 2012', size=80, font='sans')]),
 dict(bg='escuro', say='Com uma queda só, são cinco grandes.', cap='Com 1 queda só, são 5 grandes.', items=[
   dict(t='5', size=420, color='Y', slam=0.6), dict(t='grandes com', size=90), dict(t='1 queda', size=120, color='Y')]),
 dict(bg='claro', say='Atlético Mineiro em 2005, Corinthians em 2007.', cap='Atlético-MG em 2005, Corinthians em 2007.', items=[
   dict(badges=['Atlético-MG', 'Corinthians'], size=120), dict(t='2005', size=170, color='INK'), dict(t='2007', size=170, color='RED', slam=1.4)]),
 dict(bg='marca', say='Fluminense em 1997.', items=[
   dict(badge='Fluminense', size=130), dict(t='1997', size=300, color='Y', slam=0.6)]),
 dict(bg='blog', say='Cruzeiro em 2019.', items=[
   dict(badge='Cruzeiro', size=130), dict(t='2019', size=300, color='Y', slam=0.5)]),
 dict(bg='escuro', say='E o Santos, que nunca tinha caído, desceu em 2023.', items=[
   dict(badge='Santos', size=130), dict(t='2023', size=300, color='RED', slam=1.2), dict(t='primeira queda', size=90)]),
 dict(bg='claro', panel='Y', say='Sobraram só dois.', items=[
   dict(t='SOBRARAM', size=170, color='INK'), dict(t='2', size=460, color='INK', slam=0.4)]),
 dict(bg='escuro', say='Flamengo e São Paulo: zero quedas.', cap='Flamengo e São Paulo: 0 quedas.', items=[
   dict(badges=['Flamengo', 'São Paulo'], size=130), dict(t='0', size=440, color='Y', slam=0.7), dict(t='quedas', size=100)]),
 dict(bg='claro', say='Os dois nunca jogaram a Série B.', items=[
   dict(t='NUNCA', size=260, color='GREEN', slam=0.4), dict(t='jogaram', size=110, color='INK'), dict(t='a Série B', size=110, color='INK')]),
 dict(bg='claro', panel='Y', say='E o seu time, já caiu? Comenta e marca o amigo que vive zoando.', items=[
   dict(t='SEU TIME', size=180, color='INK'), dict(t='JÁ CAIU?', size=200, color='RED', slam=0.6), dict(t='marca o amigo que zoa', size=70, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fonte: Revista Oeste, dez/2026', size=34, color='INK', font='sans', muted=True)]),
]
