NAME = 'brasileirao-2026-quiz'
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Quatro perguntas do Brasileirão 2026. Você acerta todas?', items=[
   dict(t='VOCÊ ACERTA', size=150, color='INK'), dict(t='4 DE 4?', size=300, color='INK', slam=0.02), dict(t='quiz do Brasileirão 2026', size=72, color='INK', font='sans')]),
 dict(bg='escuro', say='O Flamengo foi campeão com vinte e quatro vitórias.', cap='O Flamengo foi campeão com 24 vitórias.', items=[
   dict(badge='Flamengo', size=120), dict(t='24', size=400, color='Y', slam=1.0), dict(t='vitórias', size=100)]),
 dict(bg='marca', say='Dez empates e só quatro derrotas.', cap='10 empates e só 4 derrotas.', items=[
   dict(t='10 empates', size=130), dict(t='4', size=380, color='Y', slam=0.9), dict(t='derrotas', size=100)]),
 dict(bg='claro', panel='Y', say='Pergunta um: quem teve a melhor defesa?', cap='Pergunta 1: quem teve a melhor defesa?', items=[
   dict(t='PERGUNTA 1', size=110, color='INK'), dict(t='MELHOR', size=220, color='INK', slam=0.6), dict(t='DEFESA?', size=220, color='INK')]),
 dict(bg='escuro', say='Flamengo, Palmeiras ou Corinthians? Três, dois, um.', cap='Flamengo, Palmeiras ou Corinthians? 3, 2, 1...', items=[
   dict(badges=['Flamengo', 'Palmeiras', 'Corinthians'], size=84), dict(t='3, 2, 1', size=220, color='Y', slam=1.6)]),
 dict(bg='marca', say='Palmeiras: só trinta gols sofridos.', cap='Palmeiras: só 30 gols sofridos.', items=[
   dict(badge='Palmeiras', size=120), dict(t='30', size=400, color='Y', slam=0.6), dict(t='gols sofridos', size=96)]),
 dict(bg='claro', say='E dezesseis jogos sem sofrer gol, o máximo do campeonato.', cap='E 16 jogos sem sofrer gol, o máximo do campeonato.', items=[
   dict(t='16', size=400, color='GREEN', slam=0.5), dict(t='jogos sem', size=100, color='INK'), dict(t='sofrer gol', size=100, color='INK')]),
 dict(bg='claro', panel='Y', say='Pergunta dois: quem deu mais assistências?', cap='Pergunta 2: quem deu mais assistências?', items=[
   dict(t='PERGUNTA 2', size=110, color='INK'), dict(t='MAIS', size=240, color='INK', slam=0.6), dict(t='ASSISTÊNCIAS?', size=140, color='INK')]),
 dict(bg='escuro', say='Pedro, Andreas Pereira ou Josué? Três, dois, um.', cap='Pedro, Andreas Pereira ou Josué? 3, 2, 1...', items=[
   dict(t='Pedro', size=110), dict(t='Andreas Pereira', size=110), dict(t='Josué', size=110), dict(t='3, 2, 1', size=180, color='Y', slam=1.6)]),
 dict(bg='marca', say='Josué, do Coritiba: treze assistências.', cap='Josué, do Coritiba: 13 assistências.', items=[
   dict(badge='Coritiba', size=120), dict(t='13', size=400, color='Y', slam=0.6), dict(t='assistências', size=96)]),
 dict(bg='blog', say='Andreas Pereira, do Palmeiras, deu dez.', cap='Andreas Pereira, do Palmeiras, deu 10.', items=[
   dict(badge='Palmeiras', size=110), dict(t='Andreas Pereira', size=110), dict(t='10', size=300, color='Y', slam=0.9)]),
 dict(bg='claro', panel='Y', say='Pergunta três: quem participou de mais gols?', cap='Pergunta 3: quem participou de mais gols?', items=[
   dict(t='PERGUNTA 3', size=110, color='INK'), dict(t='GOLS +', size=220, color='INK', slam=0.6), dict(t='ASSISTÊNCIAS', size=140, color='INK')]),
 dict(bg='escuro', say='Pedro, Viveros ou Samuel Lino? Três, dois, um.', cap='Pedro, Viveros ou Samuel Lino? 3, 2, 1...', items=[
   dict(t='Pedro', size=110), dict(t='Viveros', size=110), dict(t='Samuel Lino', size=110), dict(t='3, 2, 1', size=180, color='Y', slam=1.6)]),
 dict(bg='marca', say='Pedro: vinte e um gols e vinte e sete participações.', cap='Pedro: 21 gols e 27 participações.', items=[
   dict(badge='Flamengo', size=110), dict(t='Pedro', size=130), dict(t='27', size=380, color='Y', slam=1.4)]),
 dict(bg='blog', say='Viveros teve vinte e quatro. Samuel Lino, vinte e três.', cap='Viveros teve 24. Samuel Lino, 23.', items=[
   dict(t='Viveros 24', size=140), dict(t='Lino 23', size=140, color='Y', slam=1.3)]),
 dict(bg='claro', panel='Y', say='Pergunta quatro: quem levou mais cartão amarelo?', cap='Pergunta 4: quem levou mais cartão amarelo?', items=[
   dict(t='PERGUNTA 4', size=110, color='INK'), dict(t='MAIS', size=220, color='INK', slam=0.6), dict(t='AMARELOS?', size=180, color='INK')]),
 dict(bg='escuro', say='Matheus Pereira, Camilo ou Juninho Capixaba? Três, dois, um.', cap='Matheus Pereira, Camilo ou Juninho Capixaba? 3, 2, 1...', items=[
   dict(t='Matheus Pereira', size=100), dict(t='Camilo', size=100), dict(t='Juninho Capixaba', size=100), dict(t='3, 2, 1', size=170, color='Y', slam=1.9)]),
 dict(bg='marca', say='Juninho Capixaba, do Bragantino: catorze amarelos.', cap='Juninho Capixaba, do Bragantino: 14 amarelos.', items=[
   dict(badge='Bragantino', size=120), dict(t='14', size=400, color='Y', slam=0.9), dict(t='amarelos', size=100)]),
 dict(bg='claro', say='Matheus Pereira, do Cruzeiro, levou treze.', cap='Matheus Pereira, do Cruzeiro, levou 13.', items=[
   dict(badge='Cruzeiro', size=110), dict(t='Matheus Pereira', size=110, color='INK'), dict(t='13', size=300, color='RED', slam=0.9)]),
 dict(bg='escuro', say='Bônus: o melhor ataque foi do Flamengo, com setenta e seis gols.', cap='Bônus: o melhor ataque foi do Flamengo, com 76 gols.', items=[
   dict(t='BÔNUS', size=110, color='Y'), dict(badge='Flamengo', size=110), dict(t='76', size=380, color='Y', slam=1.3), dict(t='gols', size=90)]),
 dict(bg='claro', panel='Y', say='Quantas você acertou? Comenta de zero a quatro.', cap='Quantas você acertou? Comenta de 0 a 4.', items=[
   dict(t='QUANTAS', size=170, color='INK'), dict(t='ACERTOU?', size=200, color='INK', slam=0.6), dict(t='comenta de 0 a 4', size=72, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fonte: Diário da Manhã, dez/2026', size=34, color='INK', font='sans', muted=True)]),
]
