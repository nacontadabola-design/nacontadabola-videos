NAME = 'palmeiras-toluca-recordes'
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Treze mata-matas seguidos. O Palmeiras não para de ganhar.', items=[
   dict(t='13', size=440, color='INK', slam=0.02), dict(t='MATA-MATAS SEGUIDOS', size=82, color='INK'), dict(badge='Palmeiras', size=100)]),
 dict(bg='escuro', say='Palmeiras dois, Toluca um, em Doha.', cap='Palmeiras 2 x 1 Toluca, em Doha.', items=[
   dict(duel=['Palmeiras', '2 x 1', 'Toluca']), dict(t='VENCEU', size=220, color='Y', slam=0.9), dict(t='Copa Intercontinental da FIFA', size=56, font='sans')]),
 dict(bg='marca', say='E levou o troféu Dérbi das Américas, da FIFA.', items=[
   dict(t='DÉRBI', size=240, color='Y', slam=0.7), dict(t='das Américas', size=120), dict(t='troféu da FIFA', size=60, font='sans')]),
 dict(bg='claro', say='Flaco López abriu o placar aos treze minutos.', cap='Flaco López abriu o placar aos 13 minutos.', items=[
   dict(badge='Palmeiras'), dict(t='Flaco López', size=130, color='INK'), dict(t="13'", size=320, color='GREEN', slam=1.1)]),
 dict(bg='escuro', say='Quatro minutos depois, Nicolás Castro empatou.', items=[
   dict(badge='Toluca'), dict(t='Nicolás Castro', size=110), dict(t="17'", size=320, color='Y', slam=1.0)]),
 dict(bg='blog', say='O Toluca chegou descansado: poupou os titulares antes da viagem.', items=[
   dict(t='POUPOU', size=240, color='Y', slam=0.8), dict(t='os titulares', size=100), dict(t='antes de ir ao Catar', size=60, font='sans')]),
 dict(bg='marca', say='Mas Sosa decidiu no segundo tempo, com passe de Andreas Pereira.', items=[
   dict(t='SOSA', size=300, color='Y', slam=0.4), dict(t='gol da vitória', size=90), dict(t='passe de Andreas Pereira', size=60, font='sans')]),
 dict(bg='claro', panel='Y', say='E vieram os recordes.', items=[
   dict(t='RECORDES', size=175, color='INK', slam=0.3)]),
 dict(bg='escuro', say='Treze vitórias seguidas em mata-mata. Recorde do clube.', cap='13 vitórias seguidas em mata-mata. Recorde do clube.', items=[
   dict(t='13', size=420, color='Y', slam=0.4), dict(t='mata-matas seguidos', size=90), dict(t='recorde do Palmeiras', size=60, font='sans')]),
 dict(bg='claro', say='O recorde anterior era dez, em 2020 e 2021.', cap='O recorde anterior era 10, em 2020 e 2021.', items=[
   dict(t='10', size=380, color='RED', slam=1.0), dict(t='era o recorde anterior', size=80, color='INK'), dict(t='2020 e 2021', size=66, color='INK', font='sans')]),
 dict(bg='marca', say='Abel Ferreira chegou a catorze títulos, recorde no Palmeiras.', cap='Abel Ferreira chegou a 14 títulos, recorde no Palmeiras.', items=[
   dict(t='Abel Ferreira', size=120), dict(t='14', size=400, color='Y', slam=0.9), dict(t='títulos', size=90)]),
 dict(bg='escuro', say='Oswaldo Brandão, o segundo, tem dez.', cap='Oswaldo Brandão, o segundo, tem 10.', items=[
   dict(t='Oswaldo Brandão', size=110), dict(t='10', size=380, color='Y', slam=1.1), dict(t='títulos', size=80)]),
 dict(bg='claro', say='E Gustavo Gómez chegou a dezesseis títulos pelo Palmeiras.', cap='E Gustavo Gómez chegou a 16 títulos pelo Palmeiras.', items=[
   dict(badge='Palmeiras'), dict(t='Gustavo Gómez', size=120, color='INK'), dict(t='16', size=380, color='GREEN', slam=1.3), dict(t='títulos', size=80, color='INK')]),
 dict(bg='blog', say='Desde 2020, são quinze títulos do clube.', cap='Desde 2020, são 15 títulos do clube.', items=[
   dict(badge='Palmeiras'), dict(t='15', size=400, color='Y', slam=0.7), dict(t='títulos desde 2020', size=90)]),
 dict(bg='claro', say='É o terceiro campeão do Dérbi, depois de Pachuca e Flamengo.', items=[
   dict(t='3º', size=380, color='GREEN', slam=0.6), dict(t='campeão do Dérbi', size=90, color='INK'), dict(t='Pachuca 2024, Flamengo 2025', size=60, color='INK', font='sans')]),
 dict(bg='escuro', say='No Dérbi, o Brasil já tem duas vitórias contra uma do México.', cap='No Dérbi, o Brasil já tem 2 vitórias contra 1 do México.', items=[
   dict(t='2 x 1', size=330, color='Y', slam=1.3), dict(t='Brasil x México', size=100), dict(t='no Dérbi das Américas', size=60, font='sans')]),
 dict(bg='marca', say='Sábado, às catorze horas, o rival é o Mamelodi Sundowns.', cap='Sábado, às 14h, o rival é o Mamelodi Sundowns.', items=[
   dict(duel=['Palmeiras', 'x', 'Mamelodi Sundowns']), dict(t='SÁB 12/12', size=170, color='Y', slam=0.4), dict(t='14h de Brasília, Copa Challenger', size=56, font='sans')]),
 dict(bg='escuro', say='Se passar, a final é contra o PSG, quarta, dia dezesseis.', cap='Se passar, a final é contra o PSG, quarta, dia 16.', items=[
   dict(duel=['Palmeiras', 'x', 'PSG']), dict(t='FINAL', size=260, color='Y', slam=0.9), dict(t='quarta, 16/12', size=80)]),
 dict(bg='claro', panel='Y', say='Vai ser campeão do mundo? Comenta sim ou não e marca o palmeirense.', items=[
   dict(badge='Palmeiras', size=110), dict(t='CAMPEÃO', size=170, color='INK', slam=0.8), dict(t='DO MUNDO?', size=170, color='INK')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Palmeiras, Flashscore, O Povo e TVT News', size=34, color='INK', font='sans', muted=True)]),
]
