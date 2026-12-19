NAME = 'maiores-torcidas'
# Fonte: Datafolha, campo 22 e 23/07/2026, 2.004 entrevistados, 139 municipios, margem 2 pontos
# (Exame 01/08/2026, Diario do Rio 01/08/2026, Tribuna de Jundiai 01/08/2026, O Globo via Tribuna do Sertao)
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Vinte e dois por cento dos brasileiros torcem para um só time.', items=[
   dict(badge='Flamengo', size=110), dict(t='22%', size=330, color='INK', slam=0.02), dict(t='UM SÓ TIME', size=150, color='RED'), dict(t='Datafolha 2026', size=80, color='INK', font='sans')]),
 dict(bg='escuro', say='É o Flamengo, na pesquisa Datafolha de 2026.', items=[
   dict(badge='Flamengo', size=120), dict(t='FLAMENGO', size=170, color='Y', slam=0.9)]),
 dict(bg='marca', say='Mas quem vem atrás? Vamos ao top cinco.', cap='Mas quem vem atrás? Vamos ao top 5.', items=[
   dict(t='TOP 5', size=300, color='Y', slam=1.0), dict(t='maiores torcidas', size=90)]),
 dict(bg='claro', say='Em quinto, o Cruzeiro, com quatro por cento.', cap='Em quinto, o Cruzeiro, com 4%.', items=[
   dict(t='5º', size=150, color='GREEN'), dict(badge='Cruzeiro', size=120), dict(t='4%', size=260, color='RED', slam=1.2)]),
 dict(bg='escuro', say='Em quarto, o São Paulo: seis por cento.', cap='Em quarto, o São Paulo: 6%.', items=[
   dict(t='4º', size=150, color='Y'), dict(badge='São Paulo', size=120), dict(t='6%', size=260, color='Y', slam=1.0)]),
 dict(bg='blog', say='Em terceiro, o Palmeiras: sete por cento.', cap='Em terceiro, o Palmeiras: 7%.', items=[
   dict(t='3º', size=150, color='Y'), dict(badge='Palmeiras', size=120), dict(t='7%', size=260, color='Y', slam=1.0)]),
 dict(bg='claro', panel='Y', say='Em segundo, o Corinthians: quatorze por cento.', cap='Em segundo, o Corinthians: 14%.', items=[
   dict(t='2º', size=150, color='INK'), dict(badge='Corinthians', size=120), dict(t='14%', size=260, color='RED', slam=1.1)]),
 dict(bg='marca', say='Exatamente o dobro do Palmeiras.', items=[
   dict(badges=['Corinthians', 'Palmeiras'], size=100), dict(t='O DOBRO', size=200, color='Y', slam=0.8), dict(t='14% x 7%', size=110)]),
 dict(bg='escuro', say='E em primeiro, o Flamengo: vinte e dois por cento.', cap='E em primeiro, o Flamengo: 22%.', items=[
   dict(t='1º', size=150, color='Y'), dict(badge='Flamengo', size=120), dict(t='22%', size=280, color='Y', slam=1.2)]),
 dict(bg='claro', say='Na pesquisa anterior, de 2024, eram dezenove.', cap='Na pesquisa anterior, de 2024, eram 19%.', items=[
   dict(t='2024', size=140, color='INK'), dict(t='19%', size=280, color='RED', slam=1.1)]),
 dict(bg='blog', say='Em 1993, eram dezessete por cento.', cap='Em 1993, eram 17%.', items=[
   dict(t='1993', size=140), dict(t='17%', size=280, color='Y', slam=0.9)]),
 dict(bg='escuro', say='Mas tem um empate curioso nessa pesquisa.', items=[
   dict(t='EMPATE', size=210, color='Y', slam=0.9), dict(t='curioso', size=100)]),
 dict(bg='claro', panel='Y', say='Vinte e dois por cento não torcem para nenhum time.', cap='22% não torcem para nenhum time.', items=[
   dict(t='22%', size=300, color='INK', slam=0.3), dict(t='SEM TIME', size=170, color='RED')]),
 dict(bg='marca', say='Ou seja, o Flamengo empata com quem não torce para ninguém.', cap='O Flamengo empata com quem não torce para ninguém.', items=[
   dict(badge='Flamengo', size=100), dict(t='22% x 22%', size=150, color='Y', slam=1.3), dict(t='FLA x SEM TIME', size=90)]),
 dict(bg='escuro', say='No Sudeste, quem lidera é o Corinthians, com vinte.', cap='No Sudeste, quem lidera é o Corinthians, com 20%.', items=[
   dict(t='SUDESTE', size=150), dict(badge='Corinthians', size=110), dict(t='20%', size=240, color='Y', slam=1.4)]),
 dict(bg='claro', say='No Sul, dá Grêmio, com vinte, contra quinze do Inter.', cap='No Sul, dá Grêmio, com 20%, contra 15% do Inter.', items=[
   dict(t='SUL', size=150, color='INK'), dict(badges=['Grêmio', 'Internacional'], size=110), dict(t='20% x 15%', size=150, color='RED', slam=1.5)]),
 dict(bg='blog', say='No Norte e no Centro-Oeste, o Flamengo chega a trinta e quatro.', cap='No Norte e no Centro-Oeste, o Flamengo chega a 34%.', items=[
   dict(t='NORTE E C-OESTE', size=110), dict(badge='Flamengo', size=110), dict(t='34%', size=260, color='Y', slam=1.6)]),
 dict(bg='marca', say='Foram duas mil e quatro pessoas, em cento e trinta e nove cidades.', cap='Foram 2.004 pessoas, em 139 cidades.', items=[
   dict(t='2.004', size=220, color='Y', slam=0.6), dict(t='entrevistados', size=90), dict(t='139 cidades', size=110, color='Y')]),
 dict(bg='escuro', say='E o seu time, onde fica? Comenta aí e marca o amigo rival.', cap='E o seu time, onde fica? Comenta e marca o amigo rival.', items=[
   dict(t='E O SEU', size=170), dict(t='TIME?', size=210, color='Y', slam=1.0), dict(t='marca o amigo rival', size=70, font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fonte: Datafolha (Exame, Diário do Rio, Tribuna de Jundiaí)', size=30, color='INK', font='sans', muted=True)]),
]
