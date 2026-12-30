NAME = 'andre-napoli-metade'
SPEED = 1.06
# Fontes (conferidas em 30/12/2026):
# Gazeta Esportiva 28/12/2026: venda por 11 mi de euros (~R$ 66 mi), 5,5 mi de euros (R$ 33,3 mi) com o Corinthians; jogador 40%, empresario Diogo Silva 10%;
#   cria da base; oferta anterior do Napoli 15 mi fixos + 5 mi bonus; 56 jogos e 8 gols; "resta apenas a assinatura".
# Lance! 29/12/2026: 11 mi, ~R$ 33 mi ao Corinthians, 40% jogador; em dezembro acionou o clube na Justica do Trabalho pedindo rescisao, alegando 5 meses sem FGTS; 8 gols.
# Terra 27/12, Meu Timao 27/12 e Identidade Corinthiana 27-28/12: 11 mi, metade ao Corinthians, 40/10; no pior cenario o clube estimava 2 mi de euros; 8 gols.
# Meu Timao 29/12 21:06: oferta de 15 mi em 8/12; embarcou para Roma para exames antes de assinar; convocado para a Selecao em 2026 (tambem Terra).
# Status: acordo noticiado por todas, sem assinatura/anuncio oficial ate 30/12 -> dito no video ("falta assinar").
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Sessenta e seis milhões. O Corinthians vendeu o André e vai ficar só com a metade.', items=[
   dict(badge='Corinthians', size=110), dict(t='R$ 66 MI', size=230, color='INK', slam=0.02), dict(t='SÓ A METADE', size=130, color='RED'), dict(t='fica com o Corinthians', size=62, color='INK', font='sans')]),
 dict(bg='marca', say='O volante, cria da base, vai para o Napoli, da Itália.', items=[
   dict(duel=['Corinthians', 'PARA', 'Napoli']), dict(t='ITÁLIA', size=130, color='Y', slam=1.6)]),
 dict(bg='escuro', say='O acordo é de onze milhões de euros.', cap='O acordo é de 11 milhões de euros.', items=[
   dict(t='€ 11 MI', size=270, color='Y', slam=1.0), dict(t='cerca de R$ 66 milhões', size=70, font='sans')]),
 dict(bg='claro', say='Mas o Corinthians fica com cinco milhões e meio.', cap='Mas o Corinthians fica com 5,5 milhões.', items=[
   dict(badge='Corinthians', size=100), dict(t='€ 5,5 MI', size=250, color='RED', slam=1.3), dict(t='cerca de R$ 33 milhões', size=66, color='INK', font='sans')]),
 dict(bg='blog', say='Quarenta por cento ficam com o próprio André.', cap='40% ficam com o próprio André.', items=[
   dict(t='40%', size=340, color='Y', slam=0.2), dict(t='PARA O JOGADOR', size=110)]),
 dict(bg='marca', say='E dez por cento vão para o empresário.', cap='E 10% vão para o empresário.', items=[
   dict(t='10%', size=340, color='Y', slam=0.5), dict(t='PARA O EMPRESÁRIO', size=100)]),
 dict(bg='escuro', say='Metade para o clube. Metade para o jogador e o empresário.', items=[
   dict(t='50% x 50%', size=200, color='Y', slam=0.4), dict(t='CLUBE x JOGADOR E EMPRESÁRIO', size=58, font='sans')]),
 dict(bg='claro', panel='Y', say='Por que o clube ficou com tão pouco?', items=[
   dict(t='POR QUE', size=200, color='INK'), dict(t='TÃO POUCO?', size=170, color='RED', slam=0.8)]),
 dict(bg='escuro', say='No começo de dezembro, o André foi à Justiça do Trabalho contra o clube.', items=[
   dict(t='DEZEMBRO', size=130), dict(t='JUSTIÇA DO TRABALHO', size=96, color='Y', slam=2.0)]),
 dict(bg='marca', say='Alegou cinco meses sem depósito do FGTS e pediu a rescisão.', cap='Alegou 5 meses sem depósito do FGTS e pediu a rescisão.', items=[
   dict(t='5 MESES', size=230, color='Y', slam=0.6), dict(t='SEM FGTS', size=150)]),
 dict(bg='claro', say='Antes da briga, o Napoli oferecia quinze milhões de euros fixos.', cap='Antes da briga, o Napoli oferecia 15 milhões de euros fixos.', items=[
   dict(badge='Napoli', size=100), dict(t='€ 15 MI', size=270, color='RED', slam=2.4), dict(t='OFERTA ANTERIOR', size=96, color='INK')]),
 dict(bg='blog', say='Com o processo, o valor caiu para onze.', cap='Com o processo, o valor caiu para 11.', items=[
   dict(t='15', size=220, color='#bbbbbb'), dict(t='CAIU PARA', size=90, color='Y'), dict(t='11', size=300, color='Y', slam=1.4)]),
 dict(bg='escuro', say='E no pior cenário, o Corinthians calculava receber só dois milhões.', cap='No pior cenário, o Corinthians calculava receber só 2 milhões.', items=[
   dict(t='PIOR CENÁRIO', size=120), dict(t='€ 2 MI', size=280, color='Y', slam=2.0)]),
 dict(bg='marca', say='Pelo Corinthians, o André fez oito gols.', cap='Pelo Corinthians, o André fez 8 gols.', items=[
   dict(t='8', size=360, color='Y', slam=1.0), dict(t='GOLS', size=140)]),
 dict(bg='blog', say='E chegou à Seleção em 2026.', items=[
   dict(t='SELEÇÃO', size=180, color='Y', slam=0.6), dict(t='2026', size=150)]),
 dict(bg='escuro', say='No Napoli, o contrato deve ser de cinco temporadas.', cap='No Napoli, o contrato deve ser de 5 temporadas.', items=[
   dict(badge='Napoli', size=110), dict(t='5', size=320, color='Y', slam=1.4), dict(t='TEMPORADAS', size=120)]),
 dict(bg='claro', say='Ele já viajou para fazer exames na Itália. Falta assinar.', items=[
   dict(t='EXAMES', size=170, color='INK'), dict(t='FALTA ASSINAR', size=130, color='RED', slam=1.9)]),
 dict(bg='claro', panel='Y', say='E aí: o Corinthians fez bom negócio? Comenta um pra sim, dois pra não.', cap='O Corinthians fez bom negócio? Comenta 1 pra sim, 2 pra não.', items=[
   dict(badge='Corinthians', size=110), dict(t='BOM NEGÓCIO?', size=140, color='INK', slam=0.5), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=2.6), dict(t='1 sim · 2 não', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Gazeta Esportiva, Lance!, Terra, Meu Timão', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['50% x 50%', '50%', 'R$ 66 MI', '66', '€ 11 MI', '11', '€ 5,5 MI', '5,5', '33', '40%', '10%', '5 MESES', '5', '€ 15 MI', '15', '€ 2 MI', '2', '8', '2026', '1']
