NAME = 'fabio-1400-jogos'
SPEED = 1.06
# Fontes (conferidas em 30/12/2026):
# Correio Braziliense/1News 15/12/2026 e O Hoje 15/12/2026: Guinness reconhece Fabio (Fluminense, 46 anos) como jogador com mais partidas da historia, 1.419 partidas oficiais.
# Terra/Jogada10 15/12/2026: Guinness 2027, 1.468 jogos ate o fim de 2026 (diverge do total) -> no video so "mais de 1.400" (as duas contagens passam de 1.400).
# Goal 19/08/2025: recorde de Peter Shilton 1.390; Fabio passou em 19/08/2025, 1.391o jogo, contra o America de Cali (Sul-Americana); Cruzeiro 976 jogos.
# Soccerway/Reuters ago/2025: Shilton 1.390 (1966-1997); Cruzeiro 976, Vasco 150, Uniao Bandeirante 30.
# ESPN 02/01/2026: renovou ate o fim de 2027, quando tera 47 anos; Cruzeiro 2005-2021; Vasco 2000-2004; Uniao Bandeirante 1997; Libertadores 2023 com o Fluminense (tambem Terra).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Mais de mil e quatrocentos jogos. Ninguém na história jogou mais que o Fábio.', items=[
   dict(badge='Fluminense', size=110), dict(t='+1.400', size=290, color='INK', slam=0.02), dict(t='JOGOS', size=150, color='INK'), dict(t='NINGUÉM JOGOU MAIS', size=96, color='RED')]),
 dict(bg='marca', say='O goleiro do Fluminense entrou para o Guinness, o livro dos recordes.', items=[
   dict(t='GUINNESS', size=170, color='Y', slam=1.2), dict(t='LIVRO DOS RECORDES', size=96)]),
 dict(bg='escuro', say='O reconhecimento saiu em quinze de dezembro.', cap='O reconhecimento saiu em 15 de dezembro.', items=[
   dict(t='15/12', size=300, color='Y', slam=1.1), dict(t='2026', size=120)]),
 dict(bg='claro', say='O recorde antigo era do inglês Peter Shilton.', items=[
   dict(t='RECORDE ANTIGO', size=110, color='INK'), dict(t='PETER SHILTON', size=130, color='RED'), dict(t='Inglaterra', size=70, color='INK', font='sans')]),
 dict(bg='blog', say='Mil trezentos e noventa jogos, até 1997.', cap='1.390 jogos, até 1997.', items=[
   dict(t='1.390', size=300, color='Y', slam=0.5), dict(t='ATÉ 1997', size=120)]),
 dict(bg='marca', say='Em agosto de 2025, contra o América de Cali,', cap='Em agosto de 2025, contra o América de Cali,', items=[
   dict(t='AGOSTO', size=170, color='Y', slam=0.3), dict(t='2025', size=150)]),
 dict(bg='escuro', say='o Fábio fez o jogo mil trezentos e noventa e um.', cap='o Fábio fez o jogo 1.391.', items=[
   dict(t='1.391', size=320, color='Y', slam=1.5), dict(t='PASSOU O RECORDE', size=96)]),
 dict(bg='claro', panel='Y', say='E onde ele jogou tudo isso?', items=[
   dict(t='ONDE ELE', size=180, color='INK'), dict(t='JOGOU TUDO ISSO?', size=110, color='RED', slam=0.6)]),
 dict(bg='escuro', min=3.8, say='Só no Cruzeiro, foram novecentos e setenta e seis jogos.', cap='Só no Cruzeiro, foram 976 jogos.', items=[
   dict(bars=[['Cruzeiro', 976], ['Vasco', 150], ['União Bandeirante', 30]], h=112, gap=50, hi=['Cruzeiro'])]),
 dict(bg='marca', say='De 2005 a 2021. Quase mil jogos por um clube só.', items=[
   dict(badge='Cruzeiro', size=110), dict(t='976', size=320, color='Y', slam=0.4), dict(t='2005 a 2021', size=100)]),
 dict(bg='claro', say='No Vasco, cento e cinquenta.', cap='No Vasco, 150.', items=[
   dict(badge='Vasco', size=110), dict(t='150', size=320, color='RED', slam=0.5), dict(t='JOGOS', size=120, color='INK')]),
 dict(bg='blog', say='E a carreira começou em 1997, no União Bandeirante.', items=[
   dict(t='1997', size=300, color='Y', slam=0.9), dict(t='União Bandeirante', size=80, font='sans')]),
 dict(bg='blog', say='No Fluminense, ganhou a Libertadores de 2023.', items=[
   dict(badge='Fluminense', size=110), dict(t='LIBERTADORES', size=130), dict(t='2023', size=260, color='Y', slam=1.4)]),
 dict(bg='escuro', say='Hoje, ele tem quarenta e seis anos.', cap='Hoje, ele tem 46 anos.', items=[
   dict(t='46', size=380, color='Y', slam=0.9), dict(t='ANOS', size=150)]),
 dict(bg='claro', say='O contrato vai até o fim de 2027, quando ele terá quarenta e sete anos.', cap='O contrato vai até o fim de 2027, quando ele terá 47 anos.', items=[
   dict(t='ATÉ 2027', size=170, color='INK'), dict(t='47', size=330, color='RED', slam=2.6), dict(t='ANOS', size=110, color='INK')]),
 dict(bg='claro', panel='Y', say='E aí: o Fábio chega a mil e quinhentos jogos? Comenta um pra sim, dois pra não.', cap='O Fábio chega a 1.500 jogos? Comenta 1 pra sim, 2 pra não.', items=[
   dict(t='1.500?', size=260, color='INK', slam=1.0), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=2.6), dict(t='1 sim · 2 não', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Correio Braziliense, O Hoje, Terra, Goal, ESPN, Soccerway', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['+1.400', '15/12', '2026', '1.390', '1966 a 1997', '1.391', '2025', '976', '2005 a 2021', '150', '1997', '2023', '46', '2027', '47', '1.500?', '1.500', '1', '2']
