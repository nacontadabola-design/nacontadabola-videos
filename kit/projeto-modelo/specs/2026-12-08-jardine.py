NAME = 'jardine-flamengo-numeros'
SHOTS = [
 dict(bg='escuro', still=True, nocap=True, say='Cento e sessenta e três jogos e um tri no México: o favorito do Flamengo.', items=[
   dict(t='JARDINE NO FLAMENGO?', size=92), dict(t='163', size=470, color='Y', slam=0.02), dict(t='jogos e um tri no México', size=66, font='sans')]),
 dict(bg='claro', say='Leonardo Jardim deixou o Flamengo no dia três de dezembro.', cap='Leonardo Jardim deixou o Flamengo no dia 3 de dezembro.', items=[
   dict(t='Leonardo Jardim', size=120, color='INK'), dict(t='saiu em', size=64, color='INK', font='sans'), dict(t='3/12', size=300, color='RED', slam=0.6)]),
 dict(bg='marca', say='O favorito para a vaga é André Jardine, de quarenta e sete anos.', cap='O favorito para a vaga é André Jardine, de 47 anos.', items=[
   dict(badge='Flamengo'), dict(t='André Jardine', size=120), dict(t='47', size=300, color='Y', slam=0.9), dict(t='anos', size=64, font='sans')]),
 dict(bg='escuro', say='A proposta é de um ano, até o fim de 2027.', cap='A proposta é de 1 ano, até o fim de 2027.', items=[
   dict(t='Oferta', size=140), dict(t='1 ano', size=300, color='Y', slam=0.4), dict(t='de contrato, até o fim de 2027', size=60, font='sans')]),
 dict(bg='claro', panel='Y', say='Mas atenção: ainda não há anúncio oficial.', items=[
   dict(t='ATENÇÃO', size=180, color='INK', slam=0.3), dict(t='ainda sem', size=110, color='INK'), dict(t='anúncio oficial', size=110, color='INK')]),
 dict(bg='blog', say='No currículo, o ouro olímpico em Tóquio com a seleção sub-vinte e três.', cap='No currículo, o ouro olímpico em Tóquio com a seleção sub-23.', items=[
   dict(t='OURO', size=300, color='Y', slam=0.4), dict(t='olímpico em Tóquio', size=96), dict(t='com a seleção sub-23', size=64, font='sans')]),
 dict(bg='claro', say='No América do México, foram cento e sessenta e três jogos.', cap='No América do México, foram 163 jogos.', items=[
   dict(t='América do México', size=110, color='INK'), dict(t='163', size=340, color='GREEN', slam=0.8), dict(t='jogos', size=64, color='INK', font='sans')]),
 dict(bg='escuro', say='Oitenta e uma vitórias,', cap='81 vitórias,', items=[
   dict(t='81', size=420, color='Y', slam=0.15), dict(t='vitórias', size=120)]),
 dict(bg='marca', say='quarenta e seis empates e trinta e seis derrotas.', cap='46 empates e 36 derrotas.', items=[
   dict(t='46', size=230, slam=0.15), dict(t='empates', size=80, font='sans'), dict(t='36', size=230, color='RED', slam=1.1), dict(t='derrotas', size=80, font='sans')]),
 dict(bg='claro', say='Dá cinquenta e nove por cento de aproveitamento.', cap='Dá 59% de aproveitamento.', items=[
   dict(t='59%', size=380, color='GREEN', slam=0.5), dict(t='de aproveitamento', size=90, color='INK'), dict(t='cálculo com 3 pontos por vitória', size=48, color='INK', font='sans', muted=True)]),
 dict(bg='claro', panel='Y', say='E o principal: três títulos mexicanos seguidos.', cap='E o principal: 3 títulos mexicanos seguidos.', items=[
   dict(t='TRI', size=420, color='INK', slam=0.5), dict(t='mexicano seguido', size=100, color='INK')]),
 dict(bg='escuro', say='Apertura vinte e três, Clausura e Apertura vinte e quatro.', cap='Apertura 2023, Clausura 2024 e Apertura 2024.', items=[
   dict(t='Apertura 2023', size=110), dict(t='Clausura 2024', size=110), dict(t='Apertura 2024', size=110, color='Y')]),
 dict(bg='blog', say='Ao todo, seis títulos em menos de três anos no clube.', cap='Ao todo, 6 títulos em menos de 3 anos no clube.', items=[
   dict(t='6', size=400, color='Y', slam=0.6), dict(t='títulos no América', size=90), dict(t='em menos de 3 anos', size=64, font='sans')]),
 dict(bg='claro', say='Neste ano, nos Emirados: dezoito jogos e nove vitórias.', cap='Em 2026, nos Emirados: 18 jogos e 9 vitórias.', items=[
   dict(t='Shabab Al-Ahli', size=110, color='INK'), dict(t='18', size=300, color='GREEN', slam=1.3), dict(t='jogos e 9 vitórias', size=64, color='INK', font='sans')]),
 dict(bg='escuro', say='E Eduardo Barroca deve chegar como coordenador técnico.', items=[
   dict(t='Barroca', size=170), dict(t='coordenador técnico', size=84, color='Y'), dict(t='perto do acerto', size=60, font='sans', muted=True)]),
 dict(bg='blog', say='Rodrigo Caio é cotado para a comissão técnica permanente.', items=[
   dict(t='Rodrigo Caio', size=150), dict(t='cotado', size=200, color='Y', slam=0.9), dict(t='para a comissão permanente', size=60, font='sans')]),
 dict(bg='marca', say='Quem chegar herda o campeão brasileiro de 2026.', items=[
   dict(badge='Flamengo'), dict(t='Campeão brasileiro', size=96), dict(t='2026', size=300, color='Y', slam=1.2)]),
 dict(bg='claro', panel='Y', say='Jardine é o nome certo? Comenta sim ou não e marca o amigo.', cap='Jardine é o nome certo? Comenta SIM ou NÃO e marca o amigo.', items=[
   dict(t='Jardine é o', size=140, color='INK'), dict(t='nome certo?', size=140, color='INK'), dict(t='SIM ou NÃO', size=150, color='GREEN', slam=1.6)]),
 dict(bg='claro', min=3.0, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: ESPN, Goal, Revista Oeste e aRede', size=34, color='INK', font='sans', muted=True)]),
]
