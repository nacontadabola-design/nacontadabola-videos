NAME = 'ganso-livre'
SPEED = 1.06
# Fontes (conferidas em 01/01/2027):
# 365Scores 11/12/2026 ("Fluminense anuncia saida de Ganso; veja numeros e titulos"): 341 jogos, 30 gols, 37 assistencias;
#   8 titulos (Taca Rio 2020; Cariocas 2022 e 2023; Tacas Guanabara 2022, 2023 e 2026; Libertadores 2023; Recopa 2024);
#   clube ofereceu reducao salarial "superior a 50%", contraproposta recusada; Santos "um dos possiveis destinos".
# 365Scores 31/12/2026 (despedida): "Hoje termino o meu contrato com o Fluminense"; "Foi uma honra ser o camisa 10 de voces";
#   "Ainda tenho muitos sonhos, muita vontade de jogar futebol".
# Diario do Para 11/12/2026: 341/30/37, 37 anos, chegou no inicio de 2019, oito temporadas, mesmos 8 titulos; Santos por especulacao.
# O Rebate 14/12/2026: 341/30/37, 37 anos, inicio de 2019, "a questao financeira pesou"; nenhum acordo com outro clube.
# DGRJ 15/12/2026: 341/30/37, 37 anos, 2019, camisa 10, Libertadores 2023 titulo inedito, Recopa 2024; "Sem acordo para a permanencia".
# Agenda do Poder 31/12/2026: saida anunciada por Ganso em 31/12, "data do encerramento de seu contrato"; contraproposta recusada (ge).
# Contas: 1 Libertadores + 1 Recopa + 2 Cariocas + 3 Tacas Guanabara + 1 Taca Rio = 8.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Trezentos e quarenta e um jogos. E o Ganso está sem clube.', items=[
   dict(t='341', size=330, color='INK', slam=0.02), dict(t='JOGOS', size=150, color='INK'), dict(t='E AGORA, GANSO?', size=104, color='RED')]),
 dict(bg='marca', say='O contrato com o Fluminense acabou no último dia de 2026.', items=[
   dict(badge='Fluminense', size=120), dict(t='31/12', size=300, color='Y', slam=2.0), dict(t='FIM DO CONTRATO', size=100)]),
 dict(bg='escuro', say='Foram oito temporadas, desde o começo de 2019.', cap='Foram 8 temporadas, desde o começo de 2019.', items=[
   dict(t='8', size=340, color='Y', slam=0.6), dict(t='TEMPORADAS', size=130), dict(t='DESDE 2019', size=100)]),
 dict(bg='claro', min=4.0, say='Trezentos e quarenta e um jogos, trinta gols e trinta e sete assistências.', cap='341 jogos, 30 gols e 37 assistências.', items=[
   dict(t='341 JOGOS', size=150, color='INK', slam=0.4), dict(t='30 GOLS', size=150, color='GREEN', slam=1.5), dict(t='37 ASSIST.', size=150, color='RED', slam=2.6)]),
 dict(bg='blog', say='E foi o dono da camisa dez.', items=[
   dict(t='CAMISA', size=130), dict(t='10', size=360, color='Y', slam=0.9)]),
 dict(bg='claro', panel='Y', say='E os títulos?', items=[
   dict(t='E OS', size=160, color='INK'), dict(t='TÍTULOS?', size=200, color='RED', slam=0.4)]),
 dict(bg='marca', say='Foram oito pelo Fluminense.', cap='Foram 8 pelo Fluminense.', items=[
   dict(t='8', size=360, color='Y', slam=0.6), dict(t='TÍTULOS', size=140)]),
 dict(bg='escuro', say='O maior: a Libertadores de 2023, a primeira da história do clube.', items=[
   dict(t='LIBERTADORES', size=130), dict(t='2023', size=300, color='Y', slam=1.5), dict(t='A PRIMEIRA DO FLU', size=92)]),
 dict(bg='claro', say='Depois veio a Recopa, em 2024.', items=[
   dict(t='RECOPA', size=150, color='INK'), dict(t='2024', size=300, color='GREEN', slam=1.1)]),
 dict(bg='blog', say='Mais dois Cariocas, em 2022 e 2023.', cap='Mais dois Cariocas, em 2022 e 2023.', items=[
   dict(t='2 CARIOCAS', size=150, color='Y', slam=0.5), dict(t='2022 E 2023', size=110)]),
 dict(bg='marca', say='E ainda três Taças Guanabara e uma Taça Rio.', items=[
   dict(t='3 + 1', size=300, color='Y', slam=1.2), dict(t='TAÇAS GUANABARA', size=92), dict(t='E TAÇA RIO', size=92)]),
 dict(bg='claro', panel='Y', say='Então por que ele saiu?', items=[
   dict(t='POR QUE', size=190, color='INK'), dict(t='SAIU?', size=230, color='RED', slam=0.5)]),
 dict(bg='escuro', say='Não houve acordo para renovar.', items=[
   dict(badge='Fluminense', size=110), dict(t='SEM ACORDO', size=150, color='Y', slam=0.5)]),
 dict(bg='blog', min=3.8, say='Segundo o 365Scores, o clube ofereceu cortar mais da metade do salário.', items=[
   dict(t='-50%', size=320, color='RED', slam=2.2), dict(t='NO SALÁRIO', size=110), dict(t='segundo o 365Scores', size=56, font='sans', muted=True)]),
 dict(bg='claro', say='Aos trinta e sete anos, ele diz que ainda tem vontade de jogar.', cap='Aos 37 anos, ele diz que ainda tem vontade de jogar.', items=[
   dict(t='37', size=340, color='INK', slam=0.6), dict(t='ANOS', size=140, color='INK'), dict(t='NÃO VAI PARAR', size=100, color='RED')]),
 dict(bg='marca', say='O Santos, que o revelou, é um destino possível. Mas nada foi acertado.', items=[
   dict(badge='Santos', size=130), dict(t='VOLTA PRA CASA?', size=120, color='Y', slam=1.0), dict(t='NADA ACERTADO', size=92)]),
 dict(bg='claro', panel='Y', say='E aí: o Ganso deveria voltar pro Santos? Comenta um pra sim, dois pra não.', cap='O Ganso deveria voltar pro Santos? Comenta 1 pra sim, 2 pra não.', items=[
   dict(badge='Santos', size=110), dict(t='VOLTA?', size=240, color='INK', slam=0.8), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=2.8), dict(t='1 sim · 2 não', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: 365Scores, Diário do Pará, O Rebate, DGRJ', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['341', '31/12', '2026', '8', '2019', '30', '37', '10', '2023', '2024', '2', '2022', '3 + 1', '3', '1', '-50%', '50%', '365', '365Scores']
