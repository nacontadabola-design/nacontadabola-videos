NAME = 'paulistao-31-27'
SPEED = 1.06
# Fontes (conferidas em 27/12/2026):
# Band 08/03/2026 (maiores campeoes do Paulistao): COR 31, PAL 27, SAN 22, SAO 22, Paulistano 11; PAL campeao 08/03/2026 sobre o Novorizontino,
#   "3 a 1 no placar agregado"; PAL "disputou as ultimas 7 finais do Paulistao e venceu 5"; vice em 2025.
# BNews SP 09/03/2026: PAL 27a taca; COR 31; SAN e SAO 22.
# Jovem Pan 28/03/2025: COR 31o titulo, 0 x 0 com o PAL na Neo Quimica Arena; PAL "vinha de tres titulos seguidos" (2022-2024).
# Placar 2024: Paulistano tetra 1916-1919, unico tetra.
# Bolavip 27/12/2026 (guia Paulistao 2027): comeca 9 de janeiro de 2027, 16 equipes, 8 melhores ao mata-mata, 2 ultimos caem para a A2.
# Futebol Interior 26/12/2026: FPF divulga campeoes de 2026, Palmeiras lidera com cinco titulos (inclui base e feminino).
# Derivados: 31 - 27 = 4.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Corinthians trinta e um, Palmeiras vinte e sete. Esse é o placar do Paulistão.', items=[
   dict(t='31 x 27', size=270, color='INK', slam=0.02), dict(badges=['Corinthians', 'Palmeiras'], size=100), dict(t='NO PAULISTÃO', size=120, color='RED')]),
 dict(bg='escuro', say='São quatro títulos de diferença entre os rivais.', cap='São 4 títulos de diferença entre os rivais.', items=[
   dict(t='4', size=400, color='Y', slam=0.5), dict(t='DE DIFERENÇA', size=140)]),
 dict(bg='marca', say='E a próxima chance começa já: o Paulistão 2027 abre em nove de janeiro.', cap='E a próxima chance começa já: o Paulistão 2027 abre em 9 de janeiro.', items=[
   dict(t='2027', size=150), dict(t='9 DE JANEIRO', size=180, color='Y', slam=2.6)]),
 dict(bg='claro', say='Dezesseis clubes. Os oito melhores vão ao mata-mata.', cap='16 clubes. Os 8 melhores vão ao mata-mata.', items=[
   dict(t='16 CLUBES', size=180, color='INK', slam=0.3), dict(t='8 no mata-mata', size=110, color='RED')]),
 dict(bg='blog', say='E os dois últimos caem.', cap='E os 2 últimos caem.', items=[
   dict(t='2', size=380, color='Y', slam=0.5), dict(t='CAEM', size=180)]),
 dict(bg='claro', panel='Y', say='Mas quem manda em São Paulo hoje?', items=[
   dict(t='QUEM MANDA?', size=140, color='INK', slam=0.3)]),
 dict(bg='escuro', say='Em 2026, deu Palmeiras: três a um no agregado contra o Novorizontino.', cap='Em 2026, deu Palmeiras: 3 x 1 no agregado contra o Novorizontino.', items=[
   dict(badge='Palmeiras', size=120), dict(t='3 x 1', size=300, color='Y', slam=1.4), dict(t='NOVORIZONTINO', size=100)]),
 dict(bg='claro', say='O vigésimo sétimo título da história do clube.', cap='O 27º título da história do clube.', items=[
   dict(t='27º', size=380, color='INK', slam=0.5), dict(t='TÍTULO', size=150, color='RED')]),
 dict(bg='marca', say='O Palmeiras jogou as últimas sete finais e ganhou cinco.', cap='O Palmeiras jogou as últimas 7 finais e ganhou 5.', items=[
   dict(t='7 FINAIS', size=200), dict(t='5 TÍTULOS', size=220, color='Y', slam=1.9)]),
 dict(bg='escuro', say='Foi tricampeão seguido, de 2022 a 2024.', items=[
   dict(t='TRI', size=300, color='Y', slam=0.6), dict(t='2022 a 2024', size=150)]),
 dict(bg='claro', say='Em 2025, o Corinthians quebrou a sequência, em cima do Palmeiras.', items=[
   dict(badge='Corinthians', size=120), dict(t='2025', size=300, color='INK', slam=0.5), dict(t='campeão em cima do rival', size=66, color='INK', font='sans')]),
 dict(bg='blog', say='Foi o trigésimo primeiro título corintiano. Ninguém tem mais.', cap='Foi o 31º título corintiano. Ninguém tem mais.', items=[
   dict(t='31º', size=380, color='Y', slam=0.7), dict(t='O MAIOR CAMPEÃO', size=110)]),
 dict(bg='escuro', say='Atrás dos dois, Santos e São Paulo, com vinte e dois cada.', cap='Atrás dos dois, Santos e São Paulo, com 22 cada.', items=[
   dict(badges=['Santos', 'São Paulo'], size=110), dict(t='22', size=360, color='Y', slam=2.0)]),
 dict(bg='marca', say='E o Paulistano, com onze, dono do único tetra seguido.', cap='E o Paulistano, com 11, dono do único tetra seguido.', items=[
   dict(t='PAULISTANO', size=140), dict(t='11', size=300, color='Y', slam=1.0), dict(t='tetra de 1916 a 1919', size=66, font='sans')]),
 dict(bg='claro', say='E em 2026, o Palmeiras foi o clube com mais títulos da Federação Paulista.', items=[
   dict(t='FPF 2026', size=150, color='INK'), dict(badge='Palmeiras', size=110), dict(t='5 TÍTULOS', size=200, color='RED', slam=2.4)]),
 dict(bg='escuro', say='Cinco, contando base e futebol feminino.', cap='5, contando base e futebol feminino.', items=[
   dict(t='5', size=380, color='Y', slam=0.4), dict(t='COM BASE E FEMININO', size=90)]),
 dict(bg='claro', panel='Y', say='Então: em 2027, o Palmeiras encosta ou o Corinthians abre? Comenta aí.', cap='Em 2027, o Palmeiras encosta ou o Corinthians abre? Comenta aí.', items=[
   dict(t='ENCOSTA', size=190, color='INK', slam=0.3), dict(t='OU ABRE?', size=200, color='RED', slam=1.6), dict(t='comenta e marca o rival', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Band, BNews, Jovem Pan, Placar, Bolavip, Futebol Interior', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['31 x 27', '9 DE JANEIRO', '2027', '2026', '2025', '2022 a 2024', '1916 a 1919', '16', '3 x 1', '27º', '31º', '22', '11', '7', '5', '4', '2', '8']
