NAME = 'maiores-goleadas'
SPEED = 1.06
# Fontes (conferidas em 26/12/2026):
# Lance! Lancepedia (28/03/2025, atual. 08/12/2025): COR 10 x 1 Tiradentes-PI 09/02/1983 Caninde "a maior goleada ja registrada";
#   VAS 9 x 0 Tuna Luso 19/02/1984 Sao Januario; SAN 9 x 2 BAH 10/10/1968 Pacaembu; FLA 8 x 0 VIT 2025 Maracana 21a rodada, Pedro 3.
# O Hoje (26/08/2025): ranking 1o COR 10x1 Tiradentes 1983, 2o VAS 9x0 Tuna Luso 1984, 3o 8x0 (FLU-Fonseca 1960, GRE-Perdigao 1967,
#   FLA-Fortaleza 1981, FLA-Vitoria 2025), 7o SAN 9x2 BAH 1968; FLA 8x0 "a maior de um clube na era dos pontos corridos, iniciada em 2003".
# Diario do Para (15/06/2026): COR 10x1 Tiradentes 1983 e VAS 9x0 Tuna Luso 1984 no topo da Serie A.
# FLA 8 x 0 VIT, 25/08/2025, 21a rodada, Maracana: Band, IstoE, Bahia Noticias, 90min ("maior goleada desde 2003").
#   Gols: Pedro 3, Samuel Lino 2, Arrascaeta, Luiz Araujo, Bruno Henrique (Band, IstoE, Bahia Noticias, 90min).
# Recorde anterior dos pontos corridos 7 x 0: Goias x Juventude 2003, Cruzeiro x Bahia 2003, Sao Paulo x Paysandu 2004 (90min; Trivela 2023 lista os tres).
# Derivados: 10 + 1 = 11 gols; 9 + 2 = 11 gols; 2025 - 1983 = 42 anos; 8 gols; 4 times com 8 x 0 (O Hoje).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='A maior goleada da história do Brasileirão foi dez a um.', items=[
   dict(t='10 x 1', size=300, color='INK', slam=0.02), dict(t='A MAIOR GOLEADA', size=110, color='RED'), dict(t='da história do Brasileirão', size=66, color='INK', font='sans')]),
 dict(bg='escuro', say='E o seu time pode estar nessa lista.', items=[
   dict(t='SEU TIME', size=190, color='Y', slam=0.7), dict(t='ESTÁ AQUI?', size=150)]),
 dict(bg='marca', say='Vamos às quatro maiores, de trás para frente.', cap='Vamos às 4 maiores, de trás para frente.', items=[
   dict(t='TOP 4', size=300, color='Y', slam=0.6), dict(t='DE TRÁS PARA FRENTE', size=90)]),
 dict(bg='claro', say='Quarto lugar: Santos nove, Bahia dois. Em 1968.', cap='4º lugar: Santos 9 x 2 Bahia, em 1968.', items=[
   dict(t='4º', size=150, color='RED'), dict(duel=['Santos', '9 x 2', 'Bahia']), dict(t='1968', size=130, color='INK', slam=1.3)]),
 dict(bg='blog', say='Onze gols num jogo só, no Pacaembu.', cap='11 gols num jogo só, no Pacaembu.', items=[
   dict(t='11', size=380, color='Y', slam=0.4), dict(t='GOLS NUM JOGO', size=130)]),
 dict(bg='escuro', say='Terceiro lugar: um placar que se repetiu quatro vezes. Oito a zero.', cap='3º lugar: um placar que se repetiu 4 vezes. 8 x 0.', items=[
   dict(t='3º', size=150, color='RED'), dict(t='8 x 0', size=330, color='Y', slam=2.4), dict(t='4 vezes', size=90, font='sans')]),
 dict(bg='claro', say='O mais recente foi em 2025: Flamengo oito, Vitória zero.', cap='O mais recente foi em 2025: Flamengo 8 x 0 Vitória.', items=[
   dict(t='2025', size=150, color='INK'), dict(duel=['Flamengo', '8 x 0', 'Vitória'], slam=1.4)]),
 dict(bg='marca', say='Pedro fez três gols, no Maracanã.', cap='Pedro fez 3 gols, no Maracanã.', items=[
   dict(t='PEDRO', size=170), dict(t='3 GOLS', size=260, color='Y', slam=0.7)]),
 dict(bg='escuro', say='É a maior goleada dos pontos corridos, desde 2003.', items=[
   dict(t='A MAIOR', size=150), dict(t='DESDE 2003', size=170, color='Y', slam=1.2), dict(t='nos pontos corridos', size=72, font='sans')]),
 dict(bg='blog', say='Antes, o recorde era sete a zero.', cap='Antes, o recorde era 7 x 0.', items=[
   dict(t='ANTES', size=150), dict(t='7 x 0', size=330, color='Y', slam=0.9)]),
 dict(bg='claro', say='Goiás e Cruzeiro, em 2003. São Paulo, em 2004.', items=[
   dict(badges=['Goiás', 'Cruzeiro', 'São Paulo'], size=80), dict(t='2003 e 2004', size=140, color='INK', slam=1.0), dict(t='os três 7 x 0 anteriores', size=66, color='INK', font='sans')]),
 dict(bg='escuro', say='Segundo lugar: Vasco nove, Tuna Luso zero.', cap='2º lugar: Vasco 9 x 0 Tuna Luso.', items=[
   dict(t='2º', size=150, color='RED'), dict(badge='Vasco', size=110), dict(t='9 x 0', size=300, color='Y', slam=1.2), dict(t='TUNA LUSO', size=110)]),
 dict(bg='marca', say='Foi em 1984, em São Januário.', items=[
   dict(t='1984', size=320, color='Y', slam=0.4), dict(t='SÃO JANUÁRIO', size=120)]),
 dict(bg='claro', panel='Y', say='E o primeiro lugar?', items=[
   dict(t='E O 1º?', size=300, color='INK', slam=0.3)]),
 dict(bg='escuro', say='Corinthians dez, Tiradentes do Piauí, um.', cap='Corinthians 10 x 1 Tiradentes, do Piauí.', items=[
   dict(badge='Corinthians', size=120), dict(t='10 x 1', size=300, color='Y', slam=1.0), dict(t='TIRADENTES-PI', size=110)]),
 dict(bg='blog', say='Foi em fevereiro de 1983, no Canindé.', cap='Foi em fevereiro de 1983, no Canindé.', items=[
   dict(t='1983', size=320, color='Y', slam=0.9), dict(t='NO CANINDÉ', size=130)]),
 dict(bg='claro', say='Também onze gols, mas com nove de saldo.', cap='Também 11 gols, mas com 9 de saldo.', items=[
   dict(t='+9', size=360, color='RED', slam=1.4), dict(t='DE SALDO', size=150, color='INK')]),
 dict(bg='escuro', say='Mais de quarenta anos depois, o recorde continua de pé.', cap='Mais de 40 anos depois, o recorde continua de pé.', items=[
   dict(t='+40', size=360, color='Y', slam=0.9), dict(t='ANOS DE RECORDE', size=120)]),
 dict(bg='claro', panel='Y', say='E aí: qual a maior goleada que você viu o seu time dar? Comenta aí.', cap='Qual a maior goleada que você viu o seu time dar? Comenta aí.', items=[
   dict(t='E O SEU', size=180, color='INK', slam=0.3), dict(t='TIME?', size=220, color='RED', slam=1.4), dict(t='comenta a maior goleada', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Lance!, O Hoje, Band, IstoÉ, 90min, Trivela', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['10 x 1', '9 x 0', '9 x 2', '8 x 0', '7 x 0', '1968', '1983', '1984', '2003', '2004', '2025', '11', '+9', '+40', '40', '3', '4', '4º', '3º', '2º', '1º']
