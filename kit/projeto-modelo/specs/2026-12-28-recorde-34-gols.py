NAME = 'recorde-34-gols'
SPEED = 1.06
# Fontes (conferidas em 28/12/2026):
# Goal (13/11/2022, tabela de maiores artilheiros de uma edicao): Washington CAP 2004 34; Dimba GOI 2003 31; Edmundo VAS 1997 29; Guilherme CAM 1999 28; Gabigol FLA 2019 25.
# Guinness World Records: Washington 34 gols em 2004 pelo Atletico Paranaense, batendo a marca anterior de 31 de Dimba no ano anterior.
# DCI (28/09/2020, atual. 29/07/2022): Washington 34 "campanha do vice-campeonato do Athletico-PR"; Dimba 31 Goias 2003; Edmundo 29 Vasco 1997 "trajetoria vitoriosa"; Guilherme CAM 1999 28; Gabriel Barbosa FLA 2019 25.
# Flashscore: Gabigol 2019 "terminou o campeonato como artilheiro e campeao brasileiro".
# CBF 03/12/2026 e A Tarde 03/12/2026: Pedro (FLA) e Kevin Viveros (Athletico-PR) artilheiros de 2026 com 21 gols cada.
# Derivados: 34-25 = 9; 34-21 = 13; 2004 -> 2026 = 22 anos; 35 para novo recorde.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Trinta e quatro gols num Brasileirão só. Ninguém fez mais.', items=[
   dict(t='34 GOLS', size=235, color='INK', slam=0.02), dict(t='NUM SÓ', size=130, color='RED'), dict(t='BRASILEIRÃO', size=130, color='RED'), dict(t='o recorde de 2004', size=66, color='INK', font='sans')]),
 dict(bg='escuro', say='O dono do recorde é Washington, do Athletico Paranaense.', items=[
   dict(badge='Athletico-PR', size=120), dict(t='WASHINGTON', size=150, color='Y', slam=1.2)]),
 dict(bg='marca', say='Em 2004, ele fez trinta e quatro gols.', cap='Em 2004, ele fez 34 gols.', items=[
   dict(t='2004', size=200), dict(t='34', size=380, color='Y', slam=1.0)]),
 dict(bg='claro', say='E o Athletico nem foi campeão: terminou como vice.', items=[
   dict(badge='Athletico-PR', size=110), dict(t='VICE', size=300, color='RED', slam=1.4)]),
 dict(bg='blog', say='Ele quebrou a marca de Dimba, do Goiás.', items=[
   dict(badge='Goiás', size=120), dict(t='DIMBA', size=220, color='Y', slam=0.9)]),
 dict(bg='escuro', say='Trinta e um gols, um ano antes, em 2003.', cap='31 gols, um ano antes, em 2003.', items=[
   dict(t='31', size=380, color='Y', slam=0.5), dict(t='EM 2003', size=150)]),
 dict(bg='claro', panel='Y', say='E outros craques que chegaram perto?', items=[
   dict(t='OUTROS QUE', size=130, color='INK'), dict(t='CHEGARAM PERTO', size=110, color='RED', slam=0.9)]),
 dict(bg='marca', say='Edmundo fez vinte e nove em 1997, no Vasco campeão.', cap='Edmundo fez 29 em 1997, no Vasco campeão.', items=[
   dict(badge='Vasco', size=110), dict(t='EDMUNDO', size=160), dict(t='29', size=300, color='Y', slam=1.0)]),
 dict(bg='claro', say='Guilherme, do Atlético Mineiro, fez vinte e oito em 1999.', cap='Guilherme, do Atlético Mineiro, fez 28 em 1999.', items=[
   dict(badge='Atlético-MG', size=110), dict(t='GUILHERME', size=150, color='INK'), dict(t='28', size=300, color='RED', slam=1.4)]),
 dict(bg='escuro', say='Gabigol fez vinte e cinco em 2019, artilheiro e campeão pelo Flamengo.', cap='Gabigol fez 25 em 2019, artilheiro e campeão pelo Flamengo.', items=[
   dict(badge='Flamengo', size=110), dict(t='GABIGOL', size=160), dict(t='25', size=300, color='Y', slam=0.9)]),
 dict(bg='blog', say='Mesmo assim, ficou nove gols atrás de Washington.', cap='Mesmo assim, ficou 9 gols atrás de Washington.', items=[
   dict(t='9 GOLS', size=260, color='Y', slam=1.0), dict(t='ATRÁS', size=160)]),
 dict(bg='claro', panel='Y', say='E em 2026?', items=[
   dict(t='E EM', size=170, color='INK'), dict(t='2026?', size=280, color='RED', slam=0.3)]),
 dict(bg='marca', say='Pedro, do Flamengo, e Kevin Viveros, do Athletico, dividiram a artilharia.', items=[
   dict(badges=['Flamengo', 'Athletico-PR'], size=110), dict(t='PEDRO', size=150), dict(t='E VIVEROS', size=150, color='Y', slam=1.8)]),
 dict(bg='escuro', say='Vinte e um gols cada um.', cap='21 gols cada um.', items=[
   dict(t='21', size=380, color='Y', slam=0.4), dict(t='GOLS CADA', size=150)]),
 dict(bg='claro', say='Treze a menos que o recorde.', cap='13 a menos que o recorde.', items=[
   dict(t='13', size=380, color='RED', slam=0.3), dict(t='A MENOS', size=170, color='INK')]),
 dict(bg='blog', say='O recorde de Washington já dura vinte e dois anos.', cap='O recorde de Washington já dura 22 anos.', items=[
   dict(t='22 ANOS', size=215, color='Y', slam=1.4), dict(t='DE RECORDE', size=140)]),
 dict(bg='escuro', say='E olha a coincidência: Viveros joga no mesmo Athletico de Washington.', items=[
   dict(badge='Athletico-PR', size=130), dict(t='MESMO', size=200, color='Y', slam=1.6), dict(t='CLUBE', size=200)]),
 dict(bg='marca', say='Para quebrar o recorde, alguém vai precisar de trinta e cinco gols.', cap='Para quebrar o recorde, alguém vai precisar de 35 gols.', items=[
   dict(t='35', size=380, color='Y', slam=2.2), dict(t='PARA O RECORDE', size=100)]),
 dict(bg='claro', panel='Y', say='E aí: alguém ainda bate os trinta e quatro? Comenta aí quem você acha.', cap='Alguém ainda bate os 34? Comenta aí quem você acha.', items=[
   dict(t='34', size=300, color='INK', slam=0.3), dict(t='ALGUÉM BATE?', size=125, color='RED', slam=1.4), dict(t='comenta o seu palpite', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Goal, Guinness, DCI, CBF, A Tarde', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['34 GOLS', '34', '2004', '31', '2003', '29', '1997', '28', '1999', '25', '2019', '9 GOLS', '2026', '21', '13', '22 ANOS', '35']
