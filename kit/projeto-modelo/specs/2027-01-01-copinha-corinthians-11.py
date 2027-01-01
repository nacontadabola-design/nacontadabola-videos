NAME = 'copinha-corinthians-11'
SPEED = 1.06
# Fontes (conferidas em 01/01/2027):
# O Liberal / Estadao Conteudo 25/01/2026 ("lista de campeoes da Copinha atualizada apos o titulo do Cruzeiro"):
#   Corinthians 11 (1969, 1970, 1995, 1999, 2004, 2005, 2009, 2012, 2015, 2017, 2024); Fluminense 5; Internacional 5;
#   Sao Paulo 5 (... 2019, 2025); Flamengo 4; Atletico-MG 3; Santos 3; Cruzeiro 2 (2007, 2026); Palmeiras 2 (2022, 2023).
#   2026: Cruzeiro 2 x 1 Sao Paulo no Pacaembu, 100% de aproveitamento em 9 jogos, 2o titulo (o 1o em 2007).
# ABC do ABC 24/11/2026 (lancamento da Copinha 2027): 57a edicao, 128 equipes em 32 grupos, Cruzeiro atual campeao,
#   Corinthians maior vencedor; mesma tabela de titulos (Cruzeiro 2007 e 2026).
# Lance! 25/01/2025: Sao Paulo campeao de 2025 (3 x 2 no Corinthians), Corinthians 11.
# TV Sim Brasil 01/01/2027 (calendario CBF 2027): Copinha de 2 a 25 de janeiro.
# Contas: 11 - 5 = 6. 11 > 2 x 5 = 10 (mais que o dobro).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Onze títulos. Ninguém ganhou mais a Copinha que o Corinthians.', items=[
   dict(badge='Corinthians', size=120), dict(t='11', size=340, color='INK', slam=0.02), dict(t='COPINHAS', size=150, color='INK'), dict(t='NINGUÉM TEM MAIS', size=92, color='RED')]),
 dict(bg='marca', say='E a Copinha começa amanhã, dois de janeiro.', cap='E a Copinha começa amanhã, 2 de janeiro.', items=[
   dict(t='AMANHÃ', size=130), dict(t='2/1', size=320, color='Y', slam=1.2), dict(t='COMEÇA A COPINHA', size=90)]),
 dict(bg='escuro', say='São cento e vinte e oito times, na quinquagésima sétima edição.', cap='São 128 times, na 57ª edição.', items=[
   dict(t='128', size=320, color='Y', slam=0.9), dict(t='TIMES', size=140), dict(t='57ª EDIÇÃO', size=92)]),
 dict(bg='claro', panel='Y', say='Mas quem manda na Copinha?', items=[
   dict(t='QUEM MANDA', size=140, color='INK'), dict(t='NA COPINHA?', size=130, color='RED', slam=0.6)]),
 dict(bg='marca', say='O Corinthians, com onze taças. A última foi em 2024.', cap='O Corinthians, com 11 taças. A última foi em 2024.', items=[
   dict(badge='Corinthians', size=120), dict(t='11', size=330, color='Y', slam=0.9), dict(t='ÚLTIMA: 2024', size=100)]),
 dict(bg='escuro', min=4.0, say='Atrás dele, três empatados com cinco: Fluminense, Inter e São Paulo.', cap='Atrás dele, três empatados com 5: Fluminense, Inter e São Paulo.', items=[
   dict(bars=[['Corinthians', 11], ['Fluminense', 5], ['Internacional', 5], ['São Paulo', 5]], h=104, gap=40, hi=['Corinthians'])]),
 dict(bg='claro', say='Ou seja: o Timão tem mais que o dobro do segundo colocado.', items=[
   dict(t='11 x 5', size=280, color='INK', slam=1.6), dict(t='MAIS QUE O DOBRO', size=104, color='RED')]),
 dict(bg='blog', min=3.8, say='O Flamengo tem quatro. Atlético Mineiro e Santos, três cada.', cap='O Flamengo tem 4. Atlético-MG e Santos, 3 cada.', items=[
   dict(bars=[['Flamengo', 4], ['Atlético-MG', 3], ['Santos', 3]], h=112, gap=50, hi=['Flamengo'], max=11)]),
 dict(bg='claro', panel='Y', say='E o Palmeiras?', items=[
   dict(badge='Palmeiras', size=130), dict(t='E O PALMEIRAS?', size=140, color='INK', slam=0.4)]),
 dict(bg='escuro', say='Só dois títulos, em 2022 e 2023. Nenhum antes disso.', cap='Só 2 títulos, em 2022 e 2023. Nenhum antes disso.', items=[
   dict(t='2', size=340, color='RED', slam=0.5), dict(t='TÍTULOS', size=130), dict(t='2022 E 2023', size=100, color='Y')]),
 dict(bg='marca', say='O atual campeão é o Cruzeiro, que venceu os nove jogos em 2026.', cap='O atual campeão é o Cruzeiro, que venceu os 9 jogos em 2026.', items=[
   dict(badge='Cruzeiro', size=120), dict(t='9 DE 9', size=280, color='Y', slam=2.3), dict(t='JOGOS VENCIDOS', size=100)]),
 dict(bg='escuro', say='Na final, dois a um no São Paulo, no Pacaembu.', cap='Na final, 2 a 1 no São Paulo, no Pacaembu.', items=[
   dict(duel=['Cruzeiro', '2 x 1', 'São Paulo'], slam=0.8), dict(t='FINAL 2026', size=100, color='Y')]),
 dict(bg='claro', say='Foi só a segunda taça do Cruzeiro. A primeira, em 2007.', cap='Foi só a segunda taça do Cruzeiro. A primeira, em 2007.', items=[
   dict(t='2007', size=230, color='INK'), dict(t='2026', size=230, color='GREEN', slam=1.9)]),
 dict(bg='blog', say='E o São Paulo, campeão em 2025, ficou com o vice.', items=[
   dict(badge='São Paulo', size=110), dict(t='2025 CAMPEÃO', size=120, color='Y'), dict(t='2026 VICE', size=120, slam=1.6)]),
 dict(bg='marca', say='Pra alcançar o Corinthians, o segundo colocado precisa de mais seis títulos.', cap='Pra alcançar o Corinthians, o segundo colocado precisa de mais 6 títulos.', items=[
   dict(t='+6', size=340, color='Y', slam=2.4), dict(t='SÓ PRA EMPATAR', size=110)]),
 dict(bg='claro', panel='Y', say='E aí: o Corinthians chega ao décimo segundo título? Comenta um pra sim, dois pra não.', cap='O Corinthians chega ao 12º título? Comenta 1 pra sim, 2 pra não.', items=[
   dict(badge='Corinthians', size=110), dict(t='12º?', size=260, color='INK', slam=0.9), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=3.0), dict(t='1 sim · 2 não', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: O Liberal/Estadão, ABC do ABC, Lance!, CBF', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['11', '2', '2/1', '128', '57ª', '57', '2024', '5', '4', '3', '2022', '2023', '9 DE 9', '9', '2026', '2 x 1', '2007', '2025', '+6', '6', '11 x 5', '12º', '1', '12']
