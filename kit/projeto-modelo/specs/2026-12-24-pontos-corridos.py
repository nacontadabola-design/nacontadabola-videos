NAME = 'pontos-corridos'
# Fontes (conferidas em 24/12/2026): Tribuna de Jundiai (21/11, "Flamengo chega a 5 titulos e se torna maior campeao dos pontos corridos"),
# ABC do ABC (21/11), Revista Oeste (21/11, recordes dos pontos corridos), Correio da Manha (22/11, titulo na 36a rodada, 1 x 1 com o
# Palmeiras, Cruzeiro 2003 com 100 pontos). Lista 2003-2026 igual nas quatro: FLA 5 (2009, 2019, 2020, 2025, 2026); PAL 4 (2016, 2018,
# 2022, 2023); COR 4 (2005, 2011, 2015, 2017); SAO 3 (2006, 2007, 2008); CRU 3 (2003, 2013, 2014); FLU 2 (2010, 2012); SAN 2004;
# CAM 2021; BOT 2024. 24 edicoes, 9 campeoes. Gremio, Inter e Vasco fora da lista (derivado da lista completa).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Só nove clubes foram campeões brasileiros nos pontos corridos. O seu está na lista?', items=[
   dict(t='SÓ 9', size=360, color='INK', slam=0.02), dict(t='CAMPEÕES', size=140, color='RED'), dict(t='nos pontos corridos', size=72, color='INK', font='sans')]),
 dict(bg='escuro', say='Desde 2003, são vinte e quatro edições.', cap='Desde 2003, são 24 edições.', items=[
   dict(t='24', size=400, color='Y', slam=1.0), dict(t='EDIÇÕES', size=150), dict(t='de 2003 a 2026', size=70, font='sans')]),
 dict(bg='marca', say='Vamos do menor para o maior.', items=[
   dict(t='DO MENOR', size=150), dict(t='PARA O MAIOR', size=150, color='Y', slam=0.6)]),
 dict(bg='claro', say='Com um título: Santos, Atlético Mineiro e Botafogo.', cap='Com 1 título: Santos, Atlético-MG e Botafogo.', items=[
   dict(badges=['Santos', 'Atlético-MG', 'Botafogo'], size=104), dict(t='1', size=360, color='GREEN', slam=0.9), dict(t='2004   2021   2024', size=72, color='INK', font='sans')]),
 dict(bg='blog', say='O Fluminense tem dois, em 2010 e 2012.', cap='O Fluminense tem 2: 2010 e 2012.', items=[
   dict(badge='Fluminense', size=120), dict(t='2', size=380, color='Y', slam=0.9), dict(t='2010 e 2012', size=80, font='sans')]),
 dict(bg='escuro', say='Com três, o Cruzeiro: 2003, 2013 e 2014.', cap='Com 3, o Cruzeiro: 2003, 2013 e 2014.', items=[
   dict(badge='Cruzeiro', size=120), dict(t='3', size=380, color='Y', slam=0.5), dict(t='2003, 2013 e 2014', size=76, font='sans')]),
 dict(bg='marca', say='Em 2003, o Cruzeiro fez cem pontos.', cap='Em 2003, o Cruzeiro fez 100 pontos.', items=[
   dict(t='100', size=400, color='Y', slam=1.0), dict(t='PONTOS', size=150), dict(t='Cruzeiro, 2003', size=72, font='sans')]),
 dict(bg='claro', say='O São Paulo também tem três. Todos seguidos.', cap='O São Paulo também tem 3. Todos seguidos.', items=[
   dict(badge='São Paulo', size=120), dict(t='3', size=380, color='RED', slam=0.5), dict(t='2006, 2007 e 2008', size=76, color='INK', font='sans')]),
 dict(bg='blog', say='Ninguém mais ganhou três seguidos.', items=[
   dict(t='TRI', size=320, color='Y', slam=0.4), dict(t='SEGUIDO', size=150), dict(t='ninguém mais conseguiu', size=72, font='sans')]),
 dict(bg='claro', panel='Y', say='Agora, o pódio.', items=[
   dict(t='O PÓDIO', size=230, color='INK', slam=0.3)]),
 dict(bg='escuro', say='Em segundo, o Corinthians, com quatro.', cap='Em 2º, o Corinthians, com 4.', items=[
   dict(badge='Corinthians', size=120), dict(t='4', size=380, color='Y', slam=0.6), dict(t='2005  2011  2015  2017', size=72, font='sans')]),
 dict(bg='claro', say='E o Palmeiras, também com quatro.', cap='E o Palmeiras, também com 4.', items=[
   dict(badge='Palmeiras', size=120), dict(t='4', size=380, color='GREEN', slam=0.6), dict(t='2016  2018  2022  2023', size=72, color='INK', font='sans')]),
 dict(bg='marca', say='E no topo, sozinho, o Flamengo, com cinco.', cap='E no topo, sozinho, o Flamengo, com 5.', items=[
   dict(badge='Flamengo', size=120), dict(t='5', size=420, color='Y', slam=1.2), dict(t='SOZINHO', size=130)]),
 dict(bg='blog', say='2009, 2019 e 2020.', items=[
   dict(t='2009', size=170, color='Y', slam=0.2), dict(t='2019', size=170, color='Y', slam=1.0), dict(t='2020', size=170, color='Y', slam=1.8)]),
 dict(bg='claro', say='E agora, 2025 e 2026. Bicampeão.', cap='E agora, 2025 e 2026. Bicampeão.', items=[
   dict(t='2025', size=200, color='INK', slam=0.3), dict(t='2026', size=200, color='RED', slam=1.2), dict(t='BICAMPEÃO', size=130, color='GREEN')]),
 dict(bg='escuro', say='O de 2026 veio na trigésima sexta rodada, num um a um com o Palmeiras.', cap='O de 2026 veio na 36ª rodada, num 1 x 1 com o Palmeiras.', items=[
   dict(duel=['Flamengo', '1 x 1', 'Palmeiras']), dict(t='36ª RODADA', size=150, color='Y', slam=1.2)]),
 dict(bg='claro', panel='Y', say='E quem nunca ganhou nos pontos corridos?', items=[
   dict(t='E QUEM', size=150, color='INK'), dict(t='NUNCA', size=280, color='RED', slam=0.5), dict(t='GANHOU?', size=150, color='INK')]),
 dict(bg='escuro', say='Grêmio, Internacional e Vasco. Zero títulos.', cap='Grêmio, Internacional e Vasco: zero títulos.', items=[
   dict(badges=['Grêmio', 'Internacional', 'Vasco'], size=104), dict(t='ZERO', size=300, color='Y', slam=1.6), dict(t='nos pontos corridos', size=70, font='sans')]),
 dict(bg='marca', say='Vinte e quatro taças. Só nove donos.', cap='24 taças. Só 9 donos.', items=[
   dict(t='24 TAÇAS', size=200, color='Y', slam=0.2), dict(t='SÓ 9 DONOS', size=180, slam=1.2)]),
 dict(bg='claro', panel='Y', say='E aí, o seu time está na lista? Marca o amigo que não está. Comenta aí.', items=[
   dict(t='SEU TIME', size=150, color='INK'), dict(t='ESTÁ AQUI?', size=180, color='RED', slam=0.6), dict(t='marca o amigo que não está', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Tribuna de Jundiaí, Revista Oeste, Correio da Manhã', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['2004 2021 2024', '2005 2011 2015 2017', '2016 2018 2022 2023', '2009 2019', '2020 2025', '1 x 1']
