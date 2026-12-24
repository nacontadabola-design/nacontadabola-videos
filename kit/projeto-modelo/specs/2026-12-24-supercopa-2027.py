NAME = 'supercopa-2027'
# Fontes (conferidas em 24/12/2026): Lance! (22/12, CBF confirma Mane Garrincha; 2021 2 x 2 e 6 x 5 nos penaltis; 2023 PAL 4 x 3;
# 11 gols; Corinthians 2 x 0 em 2026; PAL buscaria o 2o titulo), Band (22/12, 24/01 16h, jogo unico; PAL 2 x 1 Gremio na final da
# Copa do Brasil em 06/12, penta), Maquina do Esporte (22/12, Brasilia, 1/2/2026 Corinthians 2 x 0), Revista Oeste (06/12, retrospecto
# FLA x PAL na Supercopa; FLA 3 titulos 2020, 2021, 2025), A Critica (06/12, lista de campeoes 1990, 1991, 2020-2026).
# Derivado da lista: FLA jogou 6 das 7 Supercopas de 2020 a 2026 (venceu 2020, 2021, 2025; perdeu 2022 CAM, 2023 PAL, 2026 COR).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Flamengo e Palmeiras vão decidir a Supercopa pela terceira vez. E está um a um.', items=[
   dict(badges=['Flamengo', 'Palmeiras'], size=110), dict(t='1 x 1', size=330, color='INK', slam=0.02), dict(t='O DESEMPATE', size=130, color='RED')]),
 dict(bg='escuro', say='A CBF confirmou a data: vinte e quatro de janeiro, às dezesseis horas.', cap='A CBF confirmou: 24 de janeiro, às 16h.', items=[
   dict(t='24/01', size=280, color='Y', slam=1.6), dict(t='ÀS 16H', size=130)]),
 dict(bg='marca', say='No Mané Garrincha, em Brasília. Jogo único.', items=[
   dict(t='MANÉ GARRINCHA', size=110), dict(t='BRASÍLIA', size=210, color='Y', slam=0.7), dict(t='jogo único', size=72, font='sans')]),
 dict(bg='claro', say='O Flamengo está lá como campeão brasileiro de 2026.', items=[
   dict(badge='Flamengo', size=120), dict(t='CAMPEÃO', size=170, color='RED', slam=1.0), dict(t='BRASILEIRO 2026', size=110, color='INK')]),
 dict(bg='blog', say='O Palmeiras, como campeão da Copa do Brasil: dois a um no Grêmio.', cap='O Palmeiras, como campeão da Copa do Brasil: 2 x 1 no Grêmio.', items=[
   dict(badge='Palmeiras', size=120), dict(t='COPA DO BRASIL', size=112, color='Y', slam=1.0), dict(duel=['Palmeiras', '2 x 1', 'Grêmio'])]),
 dict(bg='escuro', say='Foi o penta do Palmeiras na Copa do Brasil.', items=[
   dict(t='PENTA', size=260, color='Y', slam=0.5), dict(t='na Copa do Brasil', size=80, font='sans')]),
 dict(bg='claro', panel='Y', say='Agora, o histórico do duelo na Supercopa.', items=[
   dict(t='O HISTÓRICO', size=170, color='INK', slam=0.5), dict(t='DO DUELO', size=130, color='RED')]),
 dict(bg='escuro', say='Em 2021, dois a dois no tempo normal.', cap='Em 2021, 2 x 2 no tempo normal.', items=[
   dict(t='2021', size=220, color='Y', slam=0.3), dict(duel=['Flamengo', '2 x 2', 'Palmeiras'])]),
 dict(bg='marca', say='Nos pênaltis, o Flamengo venceu por seis a cinco.', cap='Nos pênaltis, o Flamengo venceu por 6 x 5.', items=[
   dict(badge='Flamengo', size=120), dict(t='6 x 5', size=300, color='Y', slam=1.3), dict(t='nos pênaltis', size=80, font='sans')]),
 dict(bg='claro', say='Em 2023, deu Palmeiras: quatro a três.', cap='Em 2023, deu Palmeiras: 4 x 3.', items=[
   dict(t='2023', size=220, color='RED', slam=0.3), dict(duel=['Palmeiras', '4 x 3', 'Flamengo'])]),
 dict(bg='blog', say='Os dois jogos foram em Brasília, com onze gols no tempo normal.', cap='Os dois jogos foram em Brasília: 11 gols no tempo normal.', items=[
   dict(t='11 GOLS', size=230, color='Y', slam=1.9), dict(t='em 2 finais', size=110)]),
 dict(bg='escuro', say='Um título para cada lado.', items=[
   dict(badges=['Flamengo', 'Palmeiras'], size=110), dict(t='1 x 1', size=320, color='Y', slam=0.5)]),
 dict(bg='marca', say='No total, o Flamengo tem três Supercopas.', cap='No total, o Flamengo tem 3 Supercopas.', items=[
   dict(badge='Flamengo', size=120), dict(t='3', size=380, color='Y', slam=0.8), dict(t='2020, 2021 e 2025', size=76, font='sans')]),
 dict(bg='claro', say='O Palmeiras tem uma, a de 2023.', cap='O Palmeiras tem 1, a de 2023.', items=[
   dict(badge='Palmeiras', size=120), dict(t='1', size=380, color='GREEN', slam=0.6), dict(t='2023', size=90, color='INK', font='sans')]),
 dict(bg='blog', say='Das últimas sete Supercopas, o Flamengo jogou seis.', cap='Das últimas 7 Supercopas, o Flamengo jogou 6.', items=[
   dict(badge='Flamengo', size=110), dict(t='6 DE 7', size=280, color='Y', slam=1.5), dict(t='de 2020 a 2026', size=72, font='sans')]),
 dict(bg='escuro', say='Ganhou três e perdeu três.', cap='Ganhou 3 e perdeu 3.', items=[
   dict(t='3 VITÓRIAS', size=150, color='Y', slam=0.3), dict(t='3 DERROTAS', size=150, color='RED', slam=1.0)]),
 dict(bg='marca', say='A última foi em fevereiro: dois a zero para o Corinthians.', cap='A última foi em fevereiro: 2 x 0 para o Corinthians.', items=[
   dict(duel=['Corinthians', '2 x 0', 'Flamengo']), dict(t='FEV/2026', size=150, color='Y', slam=1.4)]),
 dict(bg='claro', say='Se o Palmeiras ganhar, chega ao segundo título.', cap='Se o Palmeiras ganhar, chega ao 2º título.', items=[
   dict(badge='Palmeiras', size=120), dict(t='2º', size=380, color='GREEN', slam=1.3), dict(t='TÍTULO', size=130, color='INK')]),
 dict(bg='escuro', say='Se der Flamengo, é o quarto.', cap='Se der Flamengo, é o 4º.', items=[
   dict(badge='Flamengo', size=120), dict(t='4º', size=380, color='Y', slam=0.9), dict(t='TÍTULO', size=130)]),
 dict(bg='claro', panel='Y', say='Quem leva o desempate? Flamengo ou Palmeiras? Comenta aí.', items=[
   dict(t='QUEM LEVA?', size=170, color='RED', slam=0.4), dict(badges=['Flamengo', 'Palmeiras'], size=100), dict(t='comenta aí', size=64, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: CBF via Lance!, Band, Máquina do Esporte, Revista Oeste', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['1 x 1', '2 x 2', '6 x 5', '4 x 3', '2 x 1', '2 x 0', '6 DE 7', '24/01']
