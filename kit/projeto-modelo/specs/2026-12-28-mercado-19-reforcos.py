NAME = 'mercado-19-reforcos'
SPEED = 1.06
# Fontes (conferidas em 28/12/2026), levantamento do ge/Gato Mestre ate 28/12:
# Piaui Hoje 28/12 07:14: "anunciaram apenas 19 contratacoes"; "somente sete equipes oficializaram"; manchete "65% dos clubes ainda nao anunciaram reforcos";
#   tabela: Novorizontino 7, Vila Nova 7, Gremio 1, Athletico-PR 1, Coritiba 1, Juventude 1, Mirassol 1; "outras 33 negociacoes estao encaminhadas";
#   grafico dezembro: 2023 81, 2025 21, 2026 19; Serie A "inicio previsto para 27 de janeiro"; transfer ban COR SAN FOR; Lucas Barbosa RBB -> PAL encaminhado.
# Agencia Razao 28/12 04:58: "os 20 clubes da elite oficializaram apenas 19 reforcos, e so sete deles tem ao menos um nome novo confirmado";
#   "Desde que a CBF implementou as janelas de transferencias, em 2022, nunca houve um fim de ano com tao poucas contratacoes"; anterior 21 (temporada passada); recorde 2023 81; 33 acertos encaminhados.
# TV Sim 27/12: sem reforco anunciado: Atletico-MG, Cruzeiro, Flamengo, Fluminense, Corinthians, Fortaleza, Santos; "Corinthians, Santos e Fortaleza seguem impedidos de registrar jogadores por transfer bans da Fifa".
# Tribuna do Sertao 27/12: Brasileirao comeca 27/01.
# Derivados: 20 - 7 = 13 sem reforco; 7 + 7 = 14 de 19.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Vinte clubes na Série A, e só dezenove reforços anunciados.', cap='20 clubes na Série A, e só 19 reforços anunciados.', items=[
   dict(t='19', size=360, color='INK', slam=0.02), dict(t='REFORÇOS', size=170, color='RED'), dict(t='PARA 20 CLUBES', size=110, color='INK')]),
 dict(bg='escuro', say='A um mês do Brasileirão, é o mercado mais parado desde 2022.', items=[
   dict(t='O MAIS PARADO', size=118, color='Y', slam=1.4), dict(t='DESDE 2022', size=150)]),
 dict(bg='marca', say='Foi quando a CBF criou as janelas de transferência.', items=[
   dict(t='JANELAS', size=200, color='Y', slam=0.8), dict(t='DA CBF', size=150)]),
 dict(bg='claro', say='No ano passado, no mesmo período, eram vinte e uma.', cap='No ano passado, no mesmo período, eram 21.', items=[
   dict(t='2025', size=170, color='INK'), dict(t='21', size=360, color='RED', slam=1.7)]),
 dict(bg='blog', say='E em 2023, oitenta e uma.', cap='E em 2023, 81.', items=[
   dict(t='2023', size=170), dict(t='81', size=380, color='Y', slam=0.8)]),
 dict(bg='claro', panel='Y', say='Pior: treze dos vinte clubes não anunciaram ninguém.', cap='Pior: 13 dos 20 clubes não anunciaram ninguém.', items=[
   dict(t='13 DE 20', size=200, color='INK', slam=0.9), dict(t='SEM REFORÇO', size=118, color='RED')]),
 dict(bg='escuro', say='Sessenta e cinco por cento da Série A.', cap='65% da Série A.', items=[
   dict(t='65%', size=360, color='Y', slam=0.3), dict(t='DA SÉRIE A', size=140)]),
 dict(bg='marca', say='No zero estão Flamengo, Corinthians e Fluminense.', items=[
   dict(badges=['Flamengo', 'Corinthians', 'Fluminense'], size=110), dict(t='ZERO', size=300, color='Y', slam=0.4)]),
 dict(bg='claro', say='E também Cruzeiro, Atlético Mineiro, Santos e Fortaleza.', items=[
   dict(badges=['Cruzeiro', 'Atlético-MG', 'Santos', 'Fortaleza'], size=88), dict(t='ZERO', size=300, color='RED', slam=0.3)]),
 dict(bg='escuro', say='Corinthians, Santos e Fortaleza nem podem registrar jogadores.', items=[
   dict(badges=['Corinthians', 'Santos', 'Fortaleza'], size=110), dict(t='IMPEDIDOS', size=170, color='Y', slam=2.0)]),
 dict(bg='blog', say='Estão com transfer ban da Fifa.', items=[
   dict(t='TRANSFER', size=165, color='Y', slam=0.5), dict(t='BAN', size=260)]),
 dict(bg='claro', panel='Y', say='Então, quem está contratando?', items=[
   dict(t='QUEM ESTÁ', size=140, color='INK'), dict(t='CONTRATANDO?', size=112, color='RED', slam=0.5)]),
 dict(bg='marca', say='Novorizontino e Vila Nova: sete reforços cada um.', cap='Novorizontino e Vila Nova: 7 reforços cada um.', items=[
   dict(badges=['Novorizontino', 'Vila Nova'], size=120), dict(t='7 + 7', size=300, color='Y', slam=1.6)]),
 dict(bg='escuro', say='São catorze das dezenove contratações da Série A.', cap='São 14 das 19 contratações da Série A.', items=[
   dict(t='14 DE 19', size=200, color='Y', slam=0.9), dict(t='SÃO DOS DOIS', size=120)]),
 dict(bg='claro', say='Grêmio, Athletico, Coritiba, Juventude e Mirassol anunciaram um cada.', items=[
   dict(badges=['Grêmio', 'Athletico-PR', 'Coritiba'], size=95), dict(badges=['Juventude', 'Mirassol'], size=95), dict(t='1 CADA', size=220, color='RED', slam=2.4)]),
 dict(bg='blog', say='Mas tem muita coisa engatilhada: trinta e três negociações encaminhadas.', cap='Mas tem muita coisa engatilhada: 33 negociações encaminhadas.', items=[
   dict(t='33', size=380, color='Y', slam=2.0), dict(t='ENCAMINHADAS', size=112)]),
 dict(bg='marca', say='Uma delas: Lucas Barbosa, do Bragantino para o Palmeiras.', items=[
   dict(badges=['Bragantino', 'Palmeiras'], size=120), dict(t='LUCAS', size=170), dict(t='BARBOSA', size=170, color='Y', slam=1.2)]),
 dict(bg='escuro', say='E a bola rola em vinte e sete de janeiro.', cap='E a bola rola em 27 de janeiro.', items=[
   dict(t='27/01', size=300, color='Y', slam=1.2), dict(t='COMEÇA A SÉRIE A', size=100)]),
 dict(bg='claro', panel='Y', say='E o seu time: já contratou ou ainda está no zero? Comenta aí.', items=[
   dict(t='E O SEU', size=170, color='INK'), dict(t='TIME?', size=260, color='RED', slam=0.6), dict(t='já contratou ou está no zero?', size=60, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: ge via Piauí Hoje e Agência Razão, TV Sim', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['19', '20', '2022', '2025', '21', '2023', '81', '13 DE 20', '13', '65%', '7 + 7', '7', '14 DE 19', '14', '1 CADA', '1', '33', '27/01', '27']
