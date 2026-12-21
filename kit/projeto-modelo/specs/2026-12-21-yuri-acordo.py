NAME = 'yuri-acordo'
# Fontes: nota oficial do Corinthians de 20/12/2026 reproduzida por Gazeta Esportiva (18h22), Band (18h16), Metropoles (18h40)
# e Lance! (18h34). R$ 164 mi = mais de R$ 19 mi (dividas: salarios e imagem) + R$ 145 mi (restante do contrato).
# Vinculo ate 4/1/2027; contrato original ate julho de 2030 (Gazeta, Band); Zenit 50% dos direitos; venda ate 4/1 -> COR 50%.
# Carreira (Gazeta, Metropoles): 246 jogos, 87 gols, 25 assistencias; 11 gols em 2026 (Gazeta); titulos Paulista e Copa do Brasil 2025, Supercopa 2026 (Gazeta).
# Oferecido a clubes do Brasil e do exterior, entre eles o Santos; prioridade Europa (so Gazeta).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='O Corinthians fechou acordo com Yuri Alberto e evitou um prejuízo de cento e sessenta e quatro milhões.', items=[
   dict(badge='Corinthians', size=130), dict(t='R$ 164 MI', size=210, color='INK', slam=0.02), dict(t='ACORDO', size=150, color='RED'), dict(t='FIM DA NOVELA', size=80, color='INK', font='sans')]),
 dict(bg='escuro', say='A nota oficial saiu neste domingo, vinte de dezembro.', cap='A nota oficial saiu neste domingo, 20 de dezembro.', items=[
   dict(t='NOTA OFICIAL', size=130), dict(t='20/12', size=250, color='Y', slam=0.9)]),
 dict(bg='marca', say='O vínculo de Yuri termina em quatro de janeiro de 2027.', cap='O vínculo de Yuri termina em 4 de janeiro de 2027.', items=[
   dict(t='VÍNCULO ATÉ', size=120), dict(t='4/1/2027', size=200, color='Y', slam=1.2)]),
 dict(bg='claro', say='O contrato original ia até julho de 2030.', items=[
   dict(t='CONTRATO ORIGINAL', size=100, color='INK'), dict(t='JUL 2030', size=220, color='RED', slam=1.0)]),
 dict(bg='blog', say='Os cento e sessenta e quatro milhões têm duas partes.', cap='Os R$ 164 milhões têm duas partes.', items=[
   dict(t='R$ 164 MI', size=200, color='Y', slam=0.9), dict(t='em duas partes', size=90)]),
 dict(bg='escuro', say='Primeira: Yuri abriu mão de mais de dezenove milhões em atrasados.', cap='1: Yuri abriu mão de mais de R$ 19 milhões em atrasados.', items=[
   dict(t='MAIS DE', size=110), dict(t='R$ 19 MI', size=220, color='Y', slam=1.6), dict(t='salários e direitos de imagem', size=64, font='sans')]),
 dict(bg='marca', say='Segunda: cento e quarenta e cinco milhões do resto do contrato.', cap='2: R$ 145 milhões do resto do contrato.', items=[
   dict(t='R$ 145 MI', size=220, color='Y', slam=1.4), dict(t='resto do contrato', size=90)]),
 dict(bg='claro', panel='Y', say='E tem um terceiro personagem: o Zenit, da Rússia.', items=[
   dict(t='E O', size=120, color='INK'), dict(t='ZENIT?', size=250, color='RED', slam=0.9)]),
 dict(bg='escuro', say='O Zenit é dono de cinquenta por cento dos direitos de Yuri.', cap='O Zenit é dono de 50% dos direitos de Yuri.', items=[
   dict(t='ZENIT', size=120), dict(t='50%', size=300, color='Y', slam=1.0), dict(t='dos direitos', size=90)]),
 dict(bg='blog', say='Se Yuri for vendido até quatro de janeiro, o Corinthians fica com metade.', cap='Se Yuri for vendido até 4 de janeiro, o Corinthians fica com metade.', items=[
   dict(badge='Corinthians', size=110), dict(t='50%', size=280, color='Y', slam=2.2), dict(t='da venda até 4/1', size=90)]),
 dict(bg='marca', say='O acordo ainda evita uma cobrança do Zenit na Justiça.', items=[
   dict(t='SEM BRIGA', size=150, color='Y', slam=0.9), dict(t='com o Zenit', size=100)]),
 dict(bg='claro', say='Agora, os números de Yuri pelo Corinthians.', items=[
   dict(t='YURI NO', size=130, color='INK'), dict(badge='Corinthians', size=130)]),
 dict(bg='escuro', say='Duzentos e quarenta e seis jogos.', cap='246 jogos.', items=[
   dict(t='246', size=330, color='Y', slam=0.3), dict(t='JOGOS', size=130)]),
 dict(bg='marca', say='Oitenta e sete gols.', cap='87 gols.', items=[
   dict(t='87', size=330, color='Y', slam=0.3), dict(t='GOLS', size=130)]),
 dict(bg='blog', say='Vinte e cinco assistências.', cap='25 assistências.', items=[
   dict(t='25', size=330, color='Y', slam=0.3), dict(t='ASSISTÊNCIAS', size=110)]),
 dict(bg='claro', panel='Y', say='E três títulos: Paulista e Copa do Brasil em 2025, Supercopa em 2026.', items=[
   dict(t='3 TÍTULOS', size=200, color='RED', slam=0.6), dict(t='Paulista 2025', size=80, color='INK', font='sans'), dict(t='Copa do Brasil 2025', size=80, color='INK', font='sans'), dict(t='Supercopa 2026', size=80, color='INK', font='sans')]),
 dict(bg='escuro', say='Segundo a Gazeta Esportiva, ele foi oferecido a clubes do Brasil e do exterior, como o Santos.', items=[
   dict(t='PRÓXIMO DESTINO?', size=96), dict(badge='Santos', size=120), dict(t='prioridade: Europa', size=90, color='Y')]),
 dict(bg='marca', say='Foi bom negócio para o Corinthians? Comenta e marca o corintiano.', items=[
   dict(t='BOM NEGÓCIO?', size=150, color='Y', slam=1.0), dict(t='marca o corintiano', size=70, font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Gazeta Esportiva, Band, Metrópoles, Lance! (20/12/2026)', size=30, color='INK', font='sans', muted=True)]),
]
