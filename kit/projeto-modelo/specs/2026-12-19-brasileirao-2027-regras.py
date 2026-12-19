NAME = 'brasileirao-2027-regras'
# Fontes: CBF (REC/PGA Serie A 2027, 14/12/2026), Maquina do Esporte 15/12, Flashscore, Tribuna de Jundiai 15/12,
# Times Brasil 21/09/2026 (reducao de estrangeiros aprovada com CBF e clubes)
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Acabou o limite de doze jogos no Brasileirão.', items=[
   dict(t='12 JOGOS', size=190, color='INK'), dict(t='ACABOU', size=230, color='RED', slam=0.02), dict(t='Brasileirão 2027', size=80, color='INK', font='sans')]),
 dict(bg='escuro', say='A CBF divulgou o regulamento da Série A de 2027.', items=[
   dict(t='REGULAMENTO', size=140), dict(t='2027', size=320, color='Y', slam=1.0)]),
 dict(bg='marca', say='Em 2026, o teto era de doze jogos por um clube.', cap='Em 2026, o teto era de 12 jogos por um clube.', items=[
   dict(t='2026', size=140), dict(t='12 JOGOS', size=200, color='Y', slam=1.0), dict(t='teto por clube', size=90)]),
 dict(bg='claro', say='Passou disso, não podia jogar por outro time da Série A.', items=[
   dict(t='PASSOU?', size=180, color='INK'), dict(t='TRAVADO', size=200, color='RED', slam=1.2)]),
 dict(bg='escuro', say='E antes de 2026, o limite era de só seis.', cap='E antes de 2026, o limite era de só 6.', items=[
   dict(t='ANTES', size=150), dict(t='6 JOGOS', size=220, color='Y', slam=1.1)]),
 dict(bg='blog', say='Em 2027, não tem limite de jogos.', items=[
   dict(t='2027', size=150), dict(t='SEM LIMITE', size=170, color='Y', slam=0.9)]),
 dict(bg='marca', say='Só continua valendo: no máximo dois clubes da Série A no mesmo ano.', cap='Continua valendo: no máximo 2 clubes da Série A na mesma edição.', items=[
   dict(t='MÁXIMO', size=140), dict(t='2 CLUBES', size=200, color='Y', slam=1.6), dict(t='por jogador', size=90)]),
 dict(bg='claro', panel='Y', say='E tem mais: cada clube inscreve até cinquenta atletas.', cap='E tem mais: cada clube inscreve até 50 atletas.', items=[
   dict(t='50', size=340, color='INK', slam=1.2), dict(t='INSCRITOS', size=150, color='RED')]),
 dict(bg='escuro', say='Trinta na lista A, para quem tem mais de vinte e três anos.', cap='30 na lista A, para quem tem mais de 23 anos.', items=[
   dict(t='LISTA A', size=150), dict(t='30', size=300, color='Y', slam=0.7), dict(t='acima de 23 anos', size=86)]),
 dict(bg='claro', say='E vinte na lista B, para os abaixo de vinte e três.', cap='E 20 na lista B, para os abaixo de 23.', items=[
   dict(t='LISTA B', size=150, color='INK'), dict(t='20', size=300, color='RED', slam=0.7), dict(t='abaixo de 23 anos', size=86, color='INK')]),
 dict(bg='blog', say='Em 2026, os sub-23 tiveram só treze vírgula oito por cento dos minutos.', cap='Em 2026, os sub-23 tiveram só 13,8% dos minutos da Série A.', items=[
   dict(t='SUB-23', size=150), dict(t='13,8%', size=240, color='Y', slam=1.8), dict(t='dos minutos em 2026', size=80)]),
 dict(bg='marca', say='A inscrição vai até a véspera da trigésima rodada.', cap='A inscrição vai até a véspera da 30ª rodada.', items=[
   dict(t='INSCRIÇÃO ATÉ', size=120), dict(t='30ª RODADA', size=170, color='Y', slam=1.4)]),
 dict(bg='escuro', say='E menos estrangeiros: o limite por jogo cai de nove para oito.', cap='E menos estrangeiros: o limite por jogo cai de 9 para 8.', items=[
   dict(t='ESTRANGEIROS', size=130), dict(t='9 PARA 8', size=210, color='Y', slam=1.9)]),
 dict(bg='claro', say='E vai cair até cinco, em 2030.', cap='E vai cair até 5, em 2030.', items=[
   dict(t='2030', size=150, color='INK'), dict(t='SÓ 5', size=260, color='RED', slam=1.0)]),
 dict(bg='blog', say='Em 2013, eram só três por jogo.', cap='Em 2013, eram só 3 por jogo.', items=[
   dict(t='2013', size=150), dict(t='3', size=320, color='Y', slam=0.8), dict(t='estrangeiros por jogo', size=80)]),
 dict(bg='marca', say='E a lista B cresce até vinte e cinco vagas em 2030.', cap='E a lista B cresce até 25 vagas em 2030.', items=[
   dict(t='LISTA B 2030', size=130), dict(t='25', size=300, color='Y', slam=1.4)]),
 dict(bg='escuro', say='Quem ganha? Quem tem dinheiro para tirar jogador do rival no meio do ano.', cap='Quem ganha? Quem tem dinheiro para tirar jogador do rival no meio do ano.', items=[
   dict(t='QUEM', size=200), dict(t='GANHA?', size=210, color='Y', slam=0.5)]),
 dict(bg='claro', panel='Y', say='Resumo: sem limite de jogos, cinquenta inscritos e oito estrangeiros.', cap='Resumo: sem limite de jogos, 50 inscritos e 8 estrangeiros.', items=[
   dict(t='SEM LIMITE', size=150, color='INK', slam=0.4), dict(t='50 INSCRITOS', size=130, color='RED'), dict(t='8 GRINGOS', size=130, color='INK')]),
 dict(bg='escuro', say='Isso ajuda ou atrapalha o seu time? Comenta aí.', items=[
   dict(t='AJUDA OU', size=170), dict(t='ATRAPALHA?', size=170, color='Y', slam=1.0), dict(t='comenta o seu time', size=70, font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: CBF, Máquina do Esporte, Flashscore e Times Brasil', size=30, color='INK', font='sans', muted=True)]),
]
