NAME = 'santos-evolucao'
# Fonte principal: Lance!, 20/12/2026 05h00 ("Santos e o time do Campeonato Brasileiro que mais aumentou a pontuacao; veja ranking"),
# levantamento so com clubes que jogaram a Serie A em 2025 e 2026.
# Conferido: tabela final 2026 (Arquibancada Tricolor, atualizada 19/12/2026; 365Scores): FLA 82, RBB 53, VAS 53, CAM 52, SAN 56 (7o).
# Contas: 2025 12V 11E 15D = 47; 2026 15V 11E 12D = 56; fora 2026 8V 4E 7D = 28; returno fora 8V 2D em 10 = 24/30 = 80%.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Nenhum time evoluiu mais no Brasileirão 2026 do que o Santos.', items=[
   dict(badge='Santos', size=130), dict(t='+9 PONTOS', size=200, color='INK', slam=0.02), dict(t='QUEM MAIS', size=120, color='RED'), dict(t='EVOLUIU', size=120, color='RED')]),
 dict(bg='escuro', say='Em 2025, o Santos fez quarenta e sete pontos.', cap='Em 2025, o Santos fez 47 pontos e ficou em 12º.', items=[
   dict(t='2025', size=120), dict(t='47 PONTOS', size=190, color='Y', slam=1.1), dict(t='12º lugar', size=90)]),
 dict(bg='marca', say='Em 2026, foram cinquenta e seis, e o sétimo lugar.', cap='Em 2026, foram 56 pontos e o 7º lugar.', items=[
   dict(t='2026', size=120), dict(t='56 PONTOS', size=190, color='Y', slam=1.0), dict(t='7º lugar', size=90)]),
 dict(bg='claro', say='Nove pontos a mais, entre quem jogou a Série A nos dois anos.', cap='9 pontos a mais, entre quem jogou a Série A nos dois anos.', items=[
   dict(t='+9', size=330, color='RED', slam=0.5), dict(t='PONTOS', size=140, color='INK')]),
 dict(bg='blog', say='O ataque também cresceu: de quarenta e cinco para cinquenta e oito gols.', cap='O ataque também cresceu: de 45 para 58 gols.', items=[
   dict(t='GOLS', size=120), dict(t='45', size=150), dict(t='58', size=260, color='Y', slam=1.9)]),
 dict(bg='escuro', say='Mas o segredo estava longe de casa.', items=[
   dict(t='O SEGREDO', size=150), dict(t='FORA DE CASA', size=150, color='Y', slam=0.8)]),
 dict(bg='claro', panel='Y', say='Como visitante, o Santos saltou de dezessete para vinte e oito pontos.', cap='Como visitante, o Santos saltou de 17 para 28 pontos.', items=[
   dict(t='COMO VISITANTE', size=110, color='INK'), dict(t='17', size=150, color='INK'), dict(t='28', size=270, color='RED', slam=2.2)]),
 dict(bg='marca', say='Foi o quarto melhor visitante da Série A.', cap='Foi o 4º melhor visitante da Série A.', items=[
   dict(t='4º', size=300, color='Y', slam=0.5), dict(t='MELHOR VISITANTE', size=110)]),
 dict(bg='escuro', say='Desde 2020, o Santos não chegava a vinte pontos fora de casa.', cap='Desde 2020, o Santos não chegava a 20 pontos fora de casa.', items=[
   dict(t='DESDE', size=120), dict(t='2020', size=260, color='Y', slam=0.6), dict(t='sem 20 pontos fora', size=90)]),
 dict(bg='claro', say='No returno, oito vitórias em dez jogos como visitante.', cap='No returno: 8 vitórias em 10 jogos como visitante.', items=[
   dict(t='RETURNO FORA', size=110, color='INK'), dict(t='8 EM 10', size=230, color='RED', slam=1.4)]),
 dict(bg='blog', say='Oitenta por cento de aproveitamento.', cap='80% de aproveitamento.', items=[
   dict(t='80%', size=330, color='Y', slam=0.3), dict(t='de aproveitamento', size=90)]),
 dict(bg='escuro', say='No começo do returno, o Santos era só o décimo quinto.', cap='No começo do returno, o Santos era só o 15º.', items=[
   dict(t='INÍCIO DO RETURNO', size=100), dict(t='15º', size=300, color='RED', slam=1.6), dict(t='com 21 pontos', size=90)]),
 dict(bg='marca', say='Terminou com vaga na Libertadores, depois de cinco anos.', items=[
   dict(t='LIBERTADORES', size=150, color='Y', slam=0.9), dict(t='depois de 5 anos', size=100)]),
 dict(bg='claro', panel='Y', say='Agora, o top cinco de quem mais evoluiu.', cap='Agora, o top 5 de quem mais evoluiu.', items=[
   dict(t='TOP 5', size=280, color='INK', slam=0.4), dict(t='QUEM MAIS EVOLUIU', size=100, color='RED')]),
 dict(bg='escuro', say='Quinto: Flamengo, o campeão. De setenta e nove para oitenta e dois.', cap='5º Flamengo, o campeão: de 79 para 82.', items=[
   dict(t='5º', size=120), dict(badge='Flamengo', size=120), dict(t='+3', size=230, color='Y', slam=2.0), dict(t='79 para 82', size=80)]),
 dict(bg='marca', say='Quarto: Atlético Mineiro. De quarenta e oito para cinquenta e dois.', cap='4º Atlético-MG: de 48 para 52.', items=[
   dict(t='4º', size=120), dict(badge='Atlético-MG', size=120), dict(t='+4', size=230, color='Y', slam=1.6), dict(t='48 para 52', size=80)]),
 dict(bg='blog', say='Terceiro: Bragantino. De quarenta e oito para cinquenta e três.', cap='3º Bragantino: de 48 para 53.', items=[
   dict(t='3º', size=120), dict(badge='Bragantino', size=120), dict(t='+5', size=230, color='Y', slam=1.5), dict(t='48 para 53', size=80)]),
 dict(bg='escuro', say='Segundo: Vasco. De quarenta e cinco para cinquenta e três.', cap='2º Vasco: de 45 para 53.', items=[
   dict(t='2º', size=120), dict(badge='Vasco', size=120), dict(t='+8', size=230, color='Y', slam=1.4), dict(t='45 para 53', size=80)]),
 dict(bg='claro', panel='Y', say='E em primeiro, o Santos, com nove pontos a mais.', cap='1º Santos: de 47 para 56.', items=[
   dict(t='1º', size=120, color='INK'), dict(badge='Santos', size=130), dict(t='+9', size=250, color='RED', slam=1.5)]),
 dict(bg='marca', say='E o seu time, evoluiu ou piorou em 2026? Comenta aí.', items=[
   dict(t='E O SEU TIME?', size=140), dict(t='EVOLUIU?', size=180, color='Y', slam=1.0), dict(t='comenta aí', size=70, font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fonte: Lance! (20/12/2026) e tabela final do Brasileirão', size=30, color='INK', font='sans', muted=True)]),
]
