NAME = 'libertadores-4x4'
# Fontes (conferidas em 23/12/2026): Lance! (28/11, ranking "Palmeiras e tetra e iguala o Flamengo"), Itatiaia (28/11, anos de cada
# titulo), Revista Oeste (27-28/11, anos, 8 seguidas 2019-2026, bicampeoes seguidos, Brasil 26 x Argentina 25, 12 clubes),
# Jornal Grande Bahia (01/12, Brasil 26 x Argentina 25, Independiente 7), IstoE (28/11, final: 1 x 0 Estudiantes, gol de Sosa,
# Centenario, Montevideu, 28/11/2026).
# PAL 4 (1999, 2020, 2021, 2026); FLA 4 (1981, 2019, 2022, 2025); SAO 3 (92, 93, 2005); SAN 3 (62, 63, 2011); GRE 3 (83, 95, 2017);
# CRU 2 (76, 97); INT 2 (2006, 2010); VAS 1998, COR 2012, CAM 2013, FLU 2023, BOT 2024.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Quatro a quatro. Quem é o maior do Brasil na Libertadores?', items=[
   dict(badges=['Palmeiras', 'Flamengo'], size=110), dict(t='4 x 4', size=320, color='INK', slam=0.02), dict(t='QUEM É O MAIOR?', size=120, color='RED')]),
 dict(bg='escuro', say='Em vinte e oito de novembro, o Palmeiras bateu o Estudiantes por um a zero.', cap='Em 28/11, o Palmeiras bateu o Estudiantes por 1 x 0.', items=[
   dict(duel=['Palmeiras', '1 x 0', 'Estudiantes']), dict(t='28/11', size=250, color='Y', slam=1.4)]),
 dict(bg='marca', say='Gol de Sosa, no Centenário, em Montevidéu.', items=[
   dict(t='GOL DE', size=110), dict(t='SOSA', size=280, color='Y', slam=0.4), dict(t='Centenário, Montevidéu', size=70, font='sans')]),
 dict(bg='claro', say='Foi o quarto título do Palmeiras.', items=[
   dict(badge='Palmeiras', size=110), dict(t='4º', size=380, color='GREEN', slam=0.8), dict(t='TÍTULO', size=150, color='INK')]),
 dict(bg='blog', say='Noventa e nove, 2020, 2021 e 2026.', cap='1999, 2020, 2021 e 2026.', items=[
   dict(t='1999', size=150, color='Y', slam=0.2), dict(t='2020  2021', size=150), dict(t='2026', size=190, color='Y', slam=1.8)]),
 dict(bg='escuro', say='E igualou o Flamengo, que também tem quatro.', cap='E igualou o Flamengo, que também tem 4.', items=[
   dict(badge='Flamengo', size=110), dict(t='4', size=400, color='Y', slam=1.4), dict(t='TAMBÉM', size=110)]),
 dict(bg='marca', say='Oitenta e um, 2019, 2022 e 2025.', cap='1981, 2019, 2022 e 2025.', items=[
   dict(t='1981', size=150, color='Y', slam=0.2), dict(t='2019  2022', size=150), dict(t='2025', size=190, color='Y', slam=1.8)]),
 dict(bg='claro', panel='Y', say='Agora, o ranking brasileiro completo.', items=[
   dict(t='O RANKING', size=170, color='INK', slam=0.5), dict(t='BRASILEIRO', size=140, color='RED')]),
 dict(bg='escuro', say='Com três títulos, o São Paulo.', cap='Com 3 títulos: São Paulo.', items=[
   dict(badge='São Paulo', size=120), dict(t='3', size=380, color='Y', slam=0.8), dict(t='1992, 1993 e 2005', size=70, font='sans')]),
 dict(bg='marca', say='O Santos, de Pelé e de Neymar.', items=[
   dict(badge='Santos', size=120), dict(t='3', size=380, color='Y', slam=0.4), dict(t='1962, 1963 e 2011', size=70, font='sans')]),
 dict(bg='claro', say='E o Grêmio, também com três.', cap='E o Grêmio, também com 3.', items=[
   dict(badge='Grêmio', size=120), dict(t='3', size=380, color='RED', slam=0.5), dict(t='1983, 1995 e 2017', size=70, color='INK', font='sans')]),
 dict(bg='blog', say='Cruzeiro e Internacional têm dois cada.', cap='Cruzeiro e Internacional: 2 cada.', items=[
   dict(badges=['Cruzeiro', 'Internacional'], size=110), dict(t='2', size=380, color='Y', slam=1.2), dict(t='CADA', size=110)]),
 dict(bg='escuro', say='E cinco clubes têm um título.', cap='E 5 clubes têm 1 título.', items=[
   dict(t='5 CLUBES', size=200, color='Y', slam=0.4), dict(t='COM 1 TÍTULO', size=120)]),
 dict(bg='marca', say='Vasco, Corinthians, Atlético Mineiro, Fluminense e Botafogo.', items=[
   dict(badges=['Vasco', 'Corinthians', 'Atlético-MG'], size=96), dict(badges=['Fluminense', 'Botafogo'], size=96)]),
 dict(bg='claro', panel='Y', say='Ao todo, são doze campeões brasileiros.', cap='Ao todo, são 12 campeões brasileiros.', items=[
   dict(t='12', size=420, color='INK', slam=0.9), dict(t='CLUBES CAMPEÕES', size=100, color='RED')]),
 dict(bg='escuro', say='Entre os países, Brasil vinte e seis, Argentina vinte e cinco.', cap='Entre os países: Brasil 26, Argentina 25.', items=[
   dict(t='BRASIL x ARGENTINA', size=88), dict(t='26 x 25', size=280, color='Y', slam=2.6)]),
 dict(bg='marca', say='O Brasil venceu as últimas oito edições, desde 2019.', cap='O Brasil venceu as últimas 8 edições, desde 2019.', items=[
   dict(t='8', size=420, color='Y', slam=1.2), dict(t='SEGUIDAS', size=150), dict(t='2019 a 2026', size=80, font='sans')]),
 dict(bg='blog', say='Mas o recorde de um clube ainda é do Independiente, com sete.', cap='Mas o recorde ainda é do Independiente, com 7.', items=[
   dict(t='RECORDE', size=130), dict(t='7', size=420, color='Y', slam=2.4), dict(t='Independiente, da Argentina', size=70, font='sans')]),
 dict(bg='claro', say='No Brasil, só três clubes ganharam duas seguidas.', cap='No Brasil, só 3 clubes ganharam 2 seguidas.', items=[
   dict(t='SÓ 3', size=300, color='RED', slam=1.0), dict(t='BICAMPEÕES SEGUIDOS', size=90, color='INK')]),
 dict(bg='escuro', say='Santos, São Paulo e Palmeiras.', items=[
   dict(badges=['Santos', 'São Paulo', 'Palmeiras'], size=104), dict(t='62-63  92-93  20-21', size=78, color='Y', font='sans')]),
 dict(bg='marca', say='O Flamengo nunca conseguiu duas em sequência.', items=[
   dict(badge='Flamengo', size=110), dict(t='NUNCA', size=260, color='Y', slam=0.9), dict(t='DUAS SEGUIDAS', size=110)]),
 dict(bg='claro', panel='Y', say='Quem chega ao quinto título primeiro? Palmeiras ou Flamengo? Comenta aí.', items=[
   dict(t='QUEM FAZ', size=130, color='INK'), dict(t='O 5º?', size=300, color='RED', slam=1.0), dict(badges=['Palmeiras', 'Flamengo'], size=96),
   dict(t='comenta aí', size=64, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Lance!, Itatiaia, Revista Oeste e IstoÉ (nov/2026)', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['1 x 0', '2020 2021', '62-63 92-93 20-21']
