NAME = 'africanos-final'
SHOTS = [
 dict(bg='claro', still=True, nocap=True, say='Todo time africano que chegou à final do Mundial eliminou um brasileiro.', items=[
   dict(t='3 DE 3', size=330, color='INK', slam=0.02), dict(t='africanos na final', size=96, color='INK'), dict(t='ELIMINARAM BRASILEIRO', size=84, color='RED')]),
 dict(bg='marca', say='Só três times africanos chegaram à final.', cap='Só 3 times africanos chegaram à final.', items=[
   dict(t='3', size=440, color='Y', slam=0.5), dict(t='africanos', size=110), dict(t='na final', size=90, font='sans')]),
 dict(bg='escuro', say='O primeiro foi o Mazembe, do Congo, em 2010.', items=[
   dict(badge='Mazembe', size=130), dict(t='2010', size=300, color='Y', slam=0.9)]),
 dict(bg='claro', say='Na semifinal, dois a zero no Internacional.', cap='Na semifinal, 2 a 0 no Internacional.', items=[
   dict(t='SEMIFINAL', size=110, color='INK'), dict(duel=['Internacional', '0 x 2', 'Mazembe'], slam=0.5)]),
 dict(bg='blog', say='Na final, perdeu de três a zero para a Inter de Milão.', cap='Na final, perdeu de 3 a 0 para a Inter de Milão.', items=[
   dict(t='FINAL', size=120), dict(t='3 x 0', size=300, color='Y', slam=0.9), dict(t='para a Inter de Milão', size=72, font='sans')]),
 dict(bg='marca', say='Em 2013, foi a vez do Raja Casablanca, do Marrocos.', items=[
   dict(badge='Raja', size=130), dict(t='2013', size=300, color='Y', slam=0.6)]),
 dict(bg='claro', say='Três a um no Atlético Mineiro.', cap='3 a 1 no Atlético-MG.', items=[
   dict(t='SEMIFINAL', size=110, color='INK'), dict(duel=['Atlético-MG', '1 x 3', 'Raja'], slam=0.4)]),
 dict(bg='escuro', say='O gol do Galo foi de Ronaldinho.', items=[
   dict(t='Ronaldinho', size=150, color='Y', slam=0.5), dict(t='fez o gol do Galo', size=80, font='sans')]),
 dict(bg='blog', say='E o Raja perdeu a final para o Bayern, dois a zero.', cap='E o Raja perdeu a final para o Bayern: 2 a 0.', items=[
   dict(t='FINAL', size=120), dict(t='2 x 0', size=300, color='Y', slam=0.9), dict(t='para o Bayern', size=72, font='sans')]),
 dict(bg='claro', panel='Y', say='Ontem veio o terceiro.', items=[
   dict(t='ONTEM', size=200, color='INK'), dict(t='O 3º', size=300, color='INK', slam=0.4)]),
 dict(bg='escuro', say='Palmeiras e Mamelodi Sundowns, zero a zero em Doha.', cap='Palmeiras e Mamelodi Sundowns: 0 a 0 em Doha.', items=[
   dict(duel=['Palmeiras', '0 x 0', 'Mamelodi Sundowns'], slam=0.4), dict(t='em Doha', size=90, font='sans')]),
 dict(bg='marca', say='Cento e vinte minutos sem gol.', cap='120 minutos sem gol.', items=[
   dict(t='120', size=400, color='Y', slam=0.3), dict(t='minutos sem gol', size=96)]),
 dict(bg='claro', say='Nos pênaltis, cinco a quatro para o Sundowns.', cap='Nos pênaltis, 5 a 4 para o Sundowns.', items=[
   dict(t='PÊNALTIS', size=130, color='INK'), dict(t='5 x 4', size=320, color='RED', slam=0.9), dict(badge='Mamelodi Sundowns', size=100)]),
 dict(bg='escuro', say='O goleiro Williams pegou duas cobranças.', cap='O goleiro Williams pegou 2 cobranças.', items=[
   dict(t='Williams', size=150), dict(t='2', size=380, color='Y', slam=0.6), dict(t='pênaltis defendidos', size=72, font='sans')]),
 dict(bg='blog', say='As de Gustavo Gómez e Filipe Anderson.', items=[
   dict(t='Gustavo Gómez', size=130), dict(t='e', size=80, font='sans'), dict(t='Filipe Anderson', size=130)]),
 dict(bg='claro', panel='Y', say='E não é a primeira vez do Palmeiras.', items=[
   dict(t='NÃO É A', size=170, color='INK'), dict(t='1ª VEZ', size=260, color='RED', slam=0.5)]),
 dict(bg='escuro', say='Em 2021, perdeu nos pênaltis para o Al Ahly.', items=[
   dict(t='Al Ahly', size=150), dict(t='2021', size=280, color='Y', slam=1.0), dict(t='disputa de 3º lugar', size=72, font='sans')]),
 dict(bg='marca', say='Já são quatro derrotas de brasileiros para africanos.', cap='Já são 4 derrotas de brasileiros para africanos.', items=[
   dict(t='4', size=440, color='Y', slam=0.4), dict(t='derrotas', size=110), dict(t='para africanos', size=90, font='sans')]),
 dict(bg='claro', say='E duas delas são do Palmeiras.', items=[
   dict(badge='Palmeiras', size=120), dict(t='2 DE 4', size=280, color='RED', slam=0.6)]),
 dict(bg='escuro', say='Na quarta, o Sundowns pega o PSG na final, à uma da tarde.', cap='Quarta, 16/12, 13h: Sundowns x PSG na final.', items=[
   dict(t='FINAL', size=120), dict(duel=['Mamelodi Sundowns', 'x', 'PSG']), dict(t='quarta, 16/12, 13h', size=80, color='Y', slam=1.4)]),
 dict(bg='claro', panel='Y', say='Quem leva? Comenta Sundowns ou PSG. E marca o palmeirense.', items=[
   dict(t='QUEM LEVA?', size=170, color='INK', slam=0.3), dict(badges=['Mamelodi Sundowns', 'PSG'], size=100), dict(t='marca o palmeirense', size=70, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Terra e Metrópoles, dez/2026', size=34, color='INK', font='sans', muted=True)]),
]
