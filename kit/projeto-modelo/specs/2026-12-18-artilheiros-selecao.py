NAME = 'artilheiros-selecao'
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Oitenta gols. Ninguém marcou tanto pela Seleção Brasileira.', items=[
   dict(t='80 GOLS', size=209, color='INK', slam=0.02), dict(t='NINGUÉM FEZ MAIS', size=91, color='RED'), dict(t='pela Seleção', size=90, color='INK', font='sans')]),
 dict(bg='escuro', say='Quem são os cinco maiores artilheiros da história da Seleção?', items=[
   dict(t='TOP 5', size=293, color='Y', slam=1.2), dict(t='artilheiros da Seleção', size=66)]),
 dict(bg='marca', say='Contando só jogos oficiais, contra seleções, como faz a FIFA.', items=[
   dict(t='SÓ JOGOS', size=130), dict(t='OFICIAIS', size=183, color='Y', slam=0.9), dict(t='critério FIFA', size=80, font='sans')]),
 dict(bg='claro', say='Em quinto lugar, Zico.', items=[
   dict(t='5º', size=200, color='RED'), dict(t='ZICO', size=230, color='INK', slam=0.7)]),
 dict(bg='escuro', say='O Galinho fez quarenta e oito gols.', cap='O Galinho fez 48 gols.', items=[
   dict(t='48', size=360, color='Y', slam=0.9), dict(t='gols', size=110)]),
 dict(bg='marca', say='Em quarto, Romário.', items=[
   dict(t='4º', size=200, color='Y'), dict(t='ROMÁRIO', size=209, slam=0.5)]),
 dict(bg='claro', say='O Baixinho chegou a cinquenta e cinco.', cap='O Baixinho chegou a 55.', items=[
   dict(t='55', size=360, color='RED', slam=0.9), dict(t='gols', size=110, color='INK')]),
 dict(bg='blog', say='Em terceiro, o Fenômeno, Ronaldo.', items=[
   dict(t='3º', size=200, color='Y'), dict(t='RONALDO', size=209, slam=1.0)]),
 dict(bg='escuro', say='Sessenta e dois gols pela Seleção.', cap='62 gols pela Seleção.', items=[
   dict(t='62', size=360, color='Y', slam=0.6), dict(t='gols', size=110)]),
 dict(bg='claro', panel='Y', say='E quinze em Copas do Mundo, o recorde do Brasil.', cap='E 15 em Copas do Mundo, o recorde do Brasil.', items=[
   dict(t='15', size=340, color='INK', slam=0.6), dict(t='GOLS EM COPAS', size=112, color='RED'), dict(t='recorde do Brasil', size=80, color='INK', font='sans')]),
 dict(bg='marca', say='Em segundo, o Rei Pelé.', items=[
   dict(t='2º', size=200, color='Y'), dict(t='PELÉ', size=260, slam=0.6)]),
 dict(bg='escuro', say='Setenta e sete gols em jogos oficiais.', cap='77 gols em jogos oficiais.', items=[
   dict(t='77', size=360, color='Y', slam=0.6), dict(t='em jogos oficiais', size=86)]),
 dict(bg='claro', say='A CBF conta noventa e cinco, somando amistosos contra clubes.', cap='A CBF conta 95, somando amistosos contra clubes.', items=[
   dict(t='CBF', size=150, color='INK'), dict(t='95', size=330, color='RED', slam=0.7), dict(t='com jogos contra clubes', size=73, color='INK', font='sans')]),
 dict(bg='blog', say='E em primeiro, Neymar.', items=[
   dict(t='1º', size=220, color='Y'), dict(t='NEYMAR', size=230, slam=0.7)]),
 dict(bg='claro', panel='Y', say='Oitenta gols em cento e trinta jogos.', cap='80 gols em 130 jogos.', items=[
   dict(t='80', size=360, color='INK', slam=0.3), dict(t='GOLS', size=140, color='RED'), dict(t='em 130 jogos', size=90, color='INK')]),
 dict(bg='escuro', say='Ele passou Pelé em setembro de 2023.', items=[
   dict(t='PASSOU PELÉ', size=133), dict(t='2023', size=320, color='Y', slam=1.0)]),
 dict(bg='marca', say='Com dois gols nos cinco a um sobre a Bolívia.', cap='Com 2 gols nos 5 a 1 sobre a Bolívia.', items=[
   dict(t='5 x 1', size=293, color='Y', slam=0.9), dict(t='x Bolívia', size=110)]),
 dict(bg='claro', say='E o último gol veio na Copa de 2026.', items=[
   dict(t='ÚLTIMO GOL', size=146, color='INK'), dict(t='COPA 2026', size=162, color='RED', slam=0.9)]),
 dict(bg='escuro', say='De pênalti, na derrota por dois a um para a Noruega.', cap='De pênalti, na derrota por 2 a 1 para a Noruega.', items=[
   dict(t='1 x 2', size=293, color='Y', slam=1.0), dict(t='x Noruega, oitavas', size=81)]),
 dict(bg='blog', say='Depois, ele anunciou que não joga mais pela Seleção.', items=[
   dict(t='ADEUS', size=260, color='Y', slam=1.2), dict(t='à Seleção', size=110)]),
 dict(bg='claro', say='Em Copas, foram nove gols. Só Ronaldo e Pelé fizeram mais.', cap='Em Copas, foram 9 gols. Só Ronaldo e Pelé fizeram mais.', items=[
   dict(t='9', size=340, color='RED', slam=0.7), dict(t='GOLS EM COPAS', size=112, color='INK'), dict(t='só 2 fizeram mais', size=86, color='INK')]),
 dict(bg='claro', panel='Y', say='E aí, para você, o maior artilheiro é Neymar ou Pelé? Comenta aí.', cap='Para você, o maior artilheiro é Neymar ou Pelé? Comenta aí.', items=[
   dict(t='NEYMAR', size=180, color='INK'), dict(t='OU PELÉ?', size=183, color='RED', slam=1.4), dict(t='comenta aí', size=70, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Placar, Lance!, Band e Folhapress', size=34, color='INK', font='sans', muted=True)]),
]
