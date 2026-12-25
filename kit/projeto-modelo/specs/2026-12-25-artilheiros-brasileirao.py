NAME = 'artilheiros-brasileirao'
# Fontes (conferidas em 25/12/2026): Lance! Lancepedia (28/03/2025), Itatiaia (11/03/2024), NetVasco (10/01/2023), TNH1 com oGol (24/08/2021).
# Top 5 igual em Lance!, Itatiaia e NetVasco: Roberto Dinamite 190 (328 jogos: Lance!, Itatiaia), Fred 158 (343 jogos), Romario 154 (251 jogos),
# Edmundo 153 (316 jogos: Itatiaia, TNH1), Zico 135 (249 jogos: Itatiaia, TNH1). Todos aposentados (totais fechados).
# Fred 2004-2022 (NetVasco) e 1o dos pontos corridos com 158 (Itatiaia). Medias (TNH1/oGol): Serginho Chulapa 127/184 = 0,69 (maior do top 10),
# Romario 0,61, Dinamite 0,58. Serginho 127 em 184 tambem na Itatiaia. 190 - 158 = 32 (derivado).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Ninguém fez mais gols no Brasileirão que Roberto Dinamite. Cento e noventa.', items=[
   dict(t='190 GOLS', size=205, color='INK', slam=0.02), dict(t='NINGUÉM FEZ MAIS', size=110, color='RED'), dict(t='artilheiros do Brasileirão', size=66, color='INK', font='sans')]),
 dict(bg='escuro', say='E o segundo colocado ficou trinta e dois gols atrás.', cap='E o 2º colocado ficou 32 gols atrás.', items=[
   dict(t='32', size=400, color='Y', slam=1.0), dict(t='GOLS ATRÁS', size=140), dict(t='do 2º colocado', size=70, font='sans')]),
 dict(bg='marca', say='Esse é o top cinco de todos os tempos.', cap='Esse é o top 5 de todos os tempos.', items=[
   dict(t='TOP 5', size=300, color='Y', slam=0.5), dict(t='DE TODOS OS TEMPOS', size=96)]),
 dict(bg='claro', say='Em quinto, Zico. Cento e trinta e cinco gols.', cap='Em 5º, Zico. 135 gols.', items=[
   dict(t='5º  ZICO', size=150, color='INK'), dict(t='135', size=360, color='GREEN', slam=1.0), dict(t='em 249 jogos', size=72, color='INK', font='sans')]),
 dict(bg='blog', say='Em quarto, Edmundo. Cento e cinquenta e três.', cap='Em 4º, Edmundo. 153 gols.', items=[
   dict(t='4º  EDMUNDO', size=140), dict(t='153', size=360, color='Y', slam=1.0), dict(t='em 316 jogos', size=72, font='sans')]),
 dict(bg='escuro', say='Só um gol a menos que o terceiro.', items=[
   dict(t='1 GOL', size=320, color='Y', slam=0.5), dict(t='A MENOS', size=150), dict(t='que o 3º colocado', size=70, font='sans')]),
 dict(bg='claro', say='O terceiro é Romário. Cento e cinquenta e quatro.', cap='O 3º é Romário. 154 gols.', items=[
   dict(t='3º  ROMÁRIO', size=140, color='INK'), dict(t='154', size=360, color='RED', slam=1.1), dict(t='em 251 jogos', size=72, color='INK', font='sans')]),
 dict(bg='marca', say='Em segundo, Fred. Cento e cinquenta e oito.', cap='Em 2º, Fred. 158 gols.', items=[
   dict(t='2º  FRED', size=150), dict(t='158', size=380, color='Y', slam=0.9), dict(t='em 343 jogos', size=72, font='sans')]),
 dict(bg='blog', say='Todos nos pontos corridos, de 2004 a 2022.', cap='Todos nos pontos corridos, de 2004 a 2022.', items=[
   dict(t='2004', size=200, color='Y', slam=0.3), dict(t='A 2022', size=200, slam=1.0), dict(t='nos pontos corridos', size=70, font='sans')]),
 dict(bg='escuro', say='Ninguém fez mais gols nessa era.', items=[
   dict(t='NINGUÉM', size=190, color='Y', slam=0.3), dict(t='FEZ MAIS', size=170), dict(t='na era dos pontos corridos', size=66, font='sans')]),
 dict(bg='claro', panel='Y', say='E o primeiro?', items=[
   dict(t='E O', size=180, color='INK'), dict(t='1º?', size=360, color='RED', slam=0.3)]),
 dict(bg='marca', say='Roberto Dinamite. Cento e noventa gols.', cap='Roberto Dinamite. 190 gols.', items=[
   dict(t='DINAMITE', size=200), dict(t='190', size=420, color='Y', slam=1.0)]),
 dict(bg='escuro', say='Em trezentos e vinte e oito jogos.', cap='Em 328 jogos.', items=[
   dict(t='328', size=380, color='Y', slam=0.4), dict(t='JOGOS', size=150), dict(t='média de 0,58 por jogo', size=70, font='sans')]),
 dict(bg='claro', panel='Y', say='Mas a melhor média do top dez nem está no top cinco.', cap='Mas a melhor média do top 10 nem está no top 5.', items=[
   dict(t='A MELHOR', size=150, color='INK'), dict(t='MÉDIA', size=240, color='RED', slam=0.8), dict(t='está fora do top 5', size=70, color='INK', font='sans')]),
 dict(bg='blog', say='Serginho Chulapa. Cento e vinte e sete gols em cento e oitenta e quatro jogos.', cap='Serginho Chulapa: 127 gols em 184 jogos.', items=[
   dict(t='SERGINHO', size=170), dict(t='127', size=330, color='Y', slam=1.2), dict(t='em 184 jogos', size=72, font='sans')]),
 dict(bg='escuro', say='Média de zero vírgula sessenta e nove por jogo. A maior do top dez.', cap='Média de 0,69 por jogo. A maior do top 10.', items=[
   dict(t='0,69', size=380, color='Y', slam=0.6), dict(t='POR JOGO', size=150), dict(t='a maior do top 10', size=70, font='sans')]),
 dict(bg='claro', say='Romário vem logo atrás, com zero vírgula sessenta e um.', cap='Romário vem logo atrás, com 0,61.', items=[
   dict(t='ROMÁRIO', size=170, color='INK'), dict(t='0,61', size=340, color='GREEN', slam=1.0), dict(t='gols por jogo', size=72, color='INK', font='sans')]),
 dict(bg='marca', say='Cento e noventa gols. Alguém ainda alcança?', cap='190 gols. Alguém ainda alcança?', items=[
   dict(t='190', size=360, color='Y', slam=0.3), dict(t='ALGUÉM ALCANÇA?', size=96, slam=1.3)]),
 dict(bg='claro', panel='Y', say='Quem é o maior artilheiro que você viu jogar? Comenta aí.', items=[
   dict(t='QUEM É O', size=130, color='INK'), dict(t='MAIOR', size=280, color='RED', slam=0.7), dict(t='que você viu jogar? comenta aí', size=60, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Lance!, Itatiaia, NetVasco, TNH1/oGol', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['2004', '2022', '1º', '2º', '3º', '4º', '5º', '0,58', '0,61', '0,69']
