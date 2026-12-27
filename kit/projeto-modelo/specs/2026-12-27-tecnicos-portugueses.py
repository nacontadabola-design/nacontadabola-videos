NAME = 'tecnicos-portugueses'
SPEED = 1.06
# Fontes (conferidas em 27/12/2026):
# Jornal de Brasilia 22/11/2026 ("Titulo de Jardim no Flamengo amplia dominio de tecnicos portugueses no Brasileiro"): lista 2019-2026:
#   2019 Jorge Jesus FLA, 2020 Rogerio Ceni FLA, 2021 Cuca CAM, 2022 e 2023 Abel Ferreira PAL, 2024 Artur Jorge BOT, 2025 Filipe Luis FLA,
#   2026 Leonardo Jardim (POR) FLA, titulo "com duas rodadas de antecedencia". Flashscore: 1 x 1 com o Palmeiras em 21/11/2026, 2 rodadas antes.
# Netvasco 18/02/2021: Luxemburgo 5 (1993 e 1994 PAL, 1998 COR, 2003 CRU, 2004 SAN); Lula 5 (1961-1965); Muricy 4 (2006, 2007, 2008, 2010);
#   Minelli 4 (1969, 1975, 1976, 1977). Trivela 15/10/2024 confirma Luxemburgo, Lula, Muricy e Minelli 4. Goal 2019: Muricy SAO 2006-2008, FLU 2010.
# Derivados: portugueses 2019, 2022, 2023, 2024, 2026 = 5 de 8 (2019-2026); brasileiros 2020, 2021, 2025 = 3; Abel 2 -> faltam 3 para 5.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Técnico português ganhou cinco dos últimos oito Brasileirões.', items=[
   dict(t='5 DE 8', size=290, color='INK', slam=0.02), dict(t='BRASILEIRÕES', size=120, color='RED'), dict(t='com técnico português', size=66, color='INK', font='sans')]),
 dict(bg='escuro', say='Começou em 2019, com Jorge Jesus no Flamengo.', items=[
   dict(t='2019', size=300, color='Y', slam=0.6), dict(badge='Flamengo', size=110), dict(t='JORGE JESUS', size=110)]),
 dict(bg='marca', say='Depois, Abel Ferreira: bicampeão com o Palmeiras, em 2022 e 2023.', items=[
   dict(t='ABEL FERREIRA', size=110), dict(badge='Palmeiras', size=110), dict(t='2022 e 2023', size=165, color='Y', slam=1.6)]),
 dict(bg='claro', say='Em 2024, Artur Jorge levou o Botafogo.', items=[
   dict(t='2024', size=300, color='INK', slam=0.5), dict(badge='Botafogo', size=110), dict(t='ARTUR JORGE', size=110, color='INK')]),
 dict(bg='blog', say='Foram três títulos seguidos de portugueses.', cap='Foram 3 títulos seguidos de portugueses.', items=[
   dict(t='3', size=380, color='Y', slam=0.7), dict(t='SEGUIDOS', size=150)]),
 dict(bg='escuro', say='E em 2026, Leonardo Jardim fez o Flamengo campeão.', items=[
   dict(t='2026', size=300, color='Y', slam=0.5), dict(badge='Flamengo', size=110), dict(t='LEONARDO JARDIM', size=100)]),
 dict(bg='marca', say='Com duas rodadas de antecedência.', cap='Com 2 rodadas de antecedência.', items=[
   dict(t='2 RODADAS', size=170, color='Y', slam=0.4), dict(t='DE ANTECEDÊNCIA', size=100)]),
 dict(bg='claro', say='E os brasileiros? Só três: Rogério Ceni, Cuca e Filipe Luís.', cap='E os brasileiros? Só 3: Rogério Ceni, Cuca e Filipe Luís.', items=[
   dict(t='SÓ 3', size=300, color='RED', slam=1.0), dict(t='CENI, CUCA E FILIPE LUÍS', size=70, color='INK')]),
 dict(bg='claro', panel='Y', say='Mas quem é o maior campeão de todos?', items=[
   dict(t='E O MAIOR?', size=170, color='INK', slam=0.3)]),
 dict(bg='escuro', say='Abel Ferreira tem dois. Ainda longe do topo.', cap='Abel Ferreira tem 2. Ainda longe do topo.', items=[
   dict(t='ABEL', size=170), dict(t='2', size=380, color='Y', slam=0.6)]),
 dict(bg='marca', say='Muricy Ramalho tem quatro.', cap='Muricy Ramalho tem 4.', items=[
   dict(t='MURICY', size=170), dict(t='4', size=380, color='Y', slam=0.6)]),
 dict(bg='claro', say='Três seguidos com o São Paulo, de 2006 a 2008.', cap='3 seguidos com o São Paulo, de 2006 a 2008.', items=[
   dict(badge='São Paulo', size=120), dict(t='2006 a 2008', size=160, color='INK', slam=1.2), dict(t='tricampeão seguido', size=66, color='INK', font='sans')]),
 dict(bg='blog', say='E mais um com o Fluminense, em 2010.', items=[
   dict(badge='Fluminense', size=120), dict(t='2010', size=300, color='Y', slam=1.0)]),
 dict(bg='escuro', say='Rubens Minelli também tem quatro.', cap='Rubens Minelli também tem 4.', items=[
   dict(t='MINELLI', size=170), dict(t='4', size=380, color='Y', slam=0.6)]),
 dict(bg='claro', panel='Y', say='No topo, só dois técnicos, com cinco títulos.', cap='No topo, só 2 técnicos, com 5 títulos.', items=[
   dict(t='5', size=400, color='INK', slam=0.8), dict(t='TÍTULOS', size=150, color='RED')]),
 dict(bg='marca', say='Lula, cinco seguidos, de 1961 a 1965.', cap='Lula: 5 seguidos, de 1961 a 1965.', items=[
   dict(t='LULA', size=200), dict(t='1961 a 1965', size=160, color='Y', slam=1.0)]),
 dict(bg='escuro', say='E Vanderlei Luxemburgo, campeão por quatro clubes.', cap='E Vanderlei Luxemburgo, campeão por 4 clubes.', items=[
   dict(t='LUXEMBURGO', size=125), dict(badges=['Palmeiras', 'Corinthians', 'Cruzeiro', 'Santos'], size=80), dict(t='4 CLUBES', size=170, color='Y', slam=1.6)]),
 dict(bg='claro', say='Palmeiras duas vezes, Corinthians, Cruzeiro e Santos.', items=[
   dict(t='1993 e 1994', size=120, color='INK'), dict(t='1998, 2003, 2004', size=110, color='INK'), dict(t='5 TÍTULOS', size=190, color='RED', slam=1.5)]),
 dict(bg='blog', say='Para alcançar os dois, Abel precisa de mais três.', cap='Para alcançar os dois, Abel precisa de mais 3.', items=[
   dict(t='+3', size=380, color='Y', slam=1.2), dict(t='PARA O ABEL', size=130)]),
 dict(bg='claro', panel='Y', say='E aí: o próximo campeão vai ter técnico português? Comenta aí.', cap='O próximo campeão vai ter técnico português? Comenta aí.', items=[
   dict(t='PORTUGAL', size=170, color='INK', slam=0.3), dict(t='DE NOVO?', size=200, color='RED', slam=1.4), dict(t='comenta o seu palpite', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Jornal de Brasília, Flashscore, NetVasco, Trivela, Goal', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['5 DE 8', '2019', '2022 e 2023', '2024', '2026', '2010', '2006 a 2008', '1961 a 1965', '1993 e 1994', '1998, 2003, 2004', '+3', '2', '3', '4', '5', '8']
