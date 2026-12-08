NAME = 'copa-do-brasil-ranking'
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Só um clube tem seis Copas do Brasil. Sabe qual?', items=[
   dict(t='SÓ UM CLUBE TEM', size=110, color='INK'), dict(t='6', size=560, color='INK', slam=0.02), dict(t='COPAS DO BRASIL', size=110, color='INK')]),
 dict(bg='escuro', say='Com o penta do Palmeiras no domingo, o ranking mudou.', items=[
   dict(duel=['Palmeiras', '2 x 1', 'Grêmio']), dict(t='PENTA', size=260, color='Y', slam=0.5), dict(t='no domingo, em Brasília', size=60, font='sans')]),
 dict(bg='marca', say='Esse é o top cinco dos maiores campeões da Copa do Brasil.', cap='O top 5 dos maiores campeões da Copa do Brasil.', items=[
   dict(t='TOP 5', size=260, color='Y', slam=0.3), dict(t='maiores campeões', size=90), dict(t='da Copa do Brasil', size=64, font='sans')]),
 dict(bg='claro', say='Em quinto lugar...', items=[dict(t='5º', size=460, color='GREEN', slam=0.15)]),
 dict(bg='escuro', say='o Corinthians, com quatro títulos.', cap='o Corinthians, com 4 títulos.', items=[
   dict(badge='Corinthians'), dict(t='Corinthians', size=130), dict(t='4', size=300, color='Y', slam=0.6), dict(t='títulos', size=64, font='sans')]),
 dict(bg='blog', say='O último veio no ano passado, em 2025.', items=[
   dict(t='1995', size=110), dict(t='2002', size=110), dict(t='2009', size=110), dict(t='2025', size=170, color='Y', slam=0.9)]),
 dict(bg='claro', panel='Y', say='Agora, um empate triplo no segundo lugar.', cap='Agora, um empate triplo em 2º lugar.', items=[
   dict(t='EMPATE', size=210, color='INK', slam=0.3), dict(t='TRIPLO', size=210, color='INK'), dict(t='em 2º lugar', size=64, color='INK', font='sans')]),
 dict(bg='escuro', say='O Grêmio tem cinco.', cap='O Grêmio tem 5.', items=[
   dict(badge='Grêmio'), dict(t='Grêmio', size=130), dict(t='5', size=300, color='Y', slam=0.5), dict(t='títulos', size=64, font='sans')]),
 dict(bg='claro', say='E foi o primeiro campeão da história, em 1989.', items=[
   dict(t='1989', size=300, color='GREEN', slam=0.4), dict(t='o primeiro campeão', size=80, color='INK'), dict(t='da história da Copa', size=64, color='INK', font='sans')]),
 dict(bg='marca', say='O Flamengo também tem cinco, dois deles nesta década.', cap='O Flamengo também tem 5, dois deles nesta década.', items=[
   dict(badge='Flamengo'), dict(t='Flamengo', size=130), dict(t='5', size=300, color='Y', slam=0.5), dict(t='2022 e 2024', size=64, font='sans')]),
 dict(bg='escuro', say='E o Palmeiras chegou ao quinto no domingo.', cap='E o Palmeiras chegou ao 5º no domingo.', items=[
   dict(badge='Palmeiras'), dict(t='Palmeiras', size=130), dict(t='5', size=300, color='Y', slam=0.5), dict(t='o último em 2026', size=64, font='sans')]),
 dict(bg='claro', say='Dois a um no Grêmio, gols de Flaco López e Arias.', cap='2 a 1 no Grêmio, gols de Flaco López e Arias.', items=[
   dict(t='2 x 1', size=300, color='INK', slam=0.3), dict(t='Flaco López e Arias', size=80, color='INK'), dict(t='Wallace descontou', size=60, color='INK', font='sans', muted=True)]),
 dict(bg='blog', say='Na primeira final em jogo único da história.', items=[
   dict(t='1ª', size=320, color='Y', slam=0.3), dict(t='final em jogo único', size=90), dict(t='da história da Copa', size=64, font='sans')]),
 dict(bg='claro', panel='Y', say='E em primeiro lugar...', items=[dict(t='1º', size=520, color='INK', slam=0.15)]),
 dict(bg='escuro', say='o Cruzeiro, com seis títulos.', cap='o Cruzeiro, com 6 títulos.', items=[
   dict(badge='Cruzeiro'), dict(t='Cruzeiro', size=130), dict(t='6', size=340, color='Y', slam=0.6), dict(t='títulos', size=64, font='sans')]),
 dict(bg='claro', say='Noventa e três, noventa e seis, dois mil e dois mil e três.', cap='Foram em 1993, 1996, 2000 e 2003.', items=[
   dict(t='1993', size=120, color='INK'), dict(t='1996', size=120, color='INK'), dict(t='2000', size=120, color='INK'), dict(t='2003', size=120, color='INK')]),
 dict(bg='marca', say='E o bi de 2017 e 2018, único da história.', cap='E o bi seguido de 2017 e 2018, único da história.', items=[
   dict(t='BI', size=320, color='Y', slam=0.3), dict(t='2017 e 2018', size=110), dict(t='o único bi seguido', size=64, font='sans')]),
 dict(bg='escuro', say='Em trinta e oito edições, só dezoito clubes foram campeões.', cap='Em 38 edições, só 18 clubes foram campeões.', items=[
   dict(t='38', size=300, color='Y', slam=0.3), dict(t='edições', size=90), dict(t='18', size=200, color='Y', slam=1.4), dict(t='campeões diferentes', size=64, font='sans')]),
 dict(bg='claro', say='Palmeiras, Flamengo e Grêmio estão a um título do Cruzeiro.', cap='Palmeiras, Flamengo e Grêmio estão a 1 título do Cruzeiro.', items=[
   dict(badges=['Palmeiras', 'Flamengo', 'Grêmio']), dict(t='a 1 título', size=150, color='INK', slam=0.7), dict(badge='Cruzeiro', size=90)]),
 dict(bg='claro', panel='Y', say='Quem chega ao sexto primeiro? Comenta e marca o amigo rival.', cap='Quem chega ao 6º primeiro? Comenta e marca o amigo rival.', items=[
   dict(t='Quem chega', size=140, color='INK'), dict(t='ao 6º primeiro?', size=120, color='INK'), dict(badges=['Palmeiras', 'Flamengo', 'Grêmio'], size=80), dict(t='Comenta e marca o amigo rival', size=56, color='INK', font='sans')]),
 dict(bg='claro', min=3.0, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Palmeiras, Diário do Nordeste, SBT News e Revista Oeste', size=34, color='INK', font='sans', muted=True)]),
]
