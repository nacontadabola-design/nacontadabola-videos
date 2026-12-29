NAME = 'gabigol-3-milhoes'
SPEED = 1.06
# Fontes (conferidas em 29/12/2026):
# A Tarde 28/12/2026 22:04: Santos paga salarios e luvas, "aproximadamente R$ 3 milhoes mensais"; "permanecera no clube paulista ate o fim de 2027"; em 2026 dividiam;
#   contrato com o Cruzeiro "valido ate dezembro de 2028"; 2026: "53 partidas, marcou 26 gols e distribuiu 12 assistencias"; acordo depende de detalhes (nao oficial).
# Terra/Jogada10 28/12/2026: "ate dezembro de 2027"; Santos "pagara integralmente os salarios e as luvas", "em torno de R$ 3 milhoes mensais"; "26 gols e 12 assistencias em 53 partidas"; contrato "ate 2028".
# A Tribuna 29/12/2026 06:55: "Santos encaminha novo emprestimo de Gabigol, mas tera de pagar mais de R$ 3 milhoes por mes".
# O Tempo 28/12/2026: Santos arca com "100% de seus custos" em 2027; contrato ate o fim de 2028; oficializacao prevista antes de 2/1.
# CNN Brasil 28/12/2026: Cruzeiro se livra de "100% dos salarios e das luvas"; contrato "vai ate o fim de 2028". (CNN: 52 jogos/11 assist., divergente; usamos 53/12 de A Tarde, Terra, Diario Celeste.)
# Diario Celeste 28/12/2026: 100% do salario; 26 gols e 12 assistencias em 53 jogos; vaga na Libertadores de 2027.
# Cruzeiro 2025: 13 gols (Band 09/12/2025, Itatiaia 28/12/2025, ABC do ABC e DGABC 19/10/2026).
# Derivados: 26 + 12 = 38 participacoes; 26 = 2 x 13; 3 x 12 = 36 (A Tarde: economia do Cruzeiro "mais de R$ 35 milhoes ao longo do ano").
# Evitado: clausula de compra de 5 mi euros (Diario Celeste/A Tribuna; Terra diz que o valor esta em sigilo).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Três milhões de reais por mês. É o preço pra manter o Gabigol.', items=[
   dict(t='R$ 3 MI', size=240, color='INK', slam=0.02), dict(t='POR MÊS', size=150, color='RED'), dict(t='pelo Gabigol', size=70, color='INK', font='sans')]),
 dict(bg='escuro', say='O Cruzeiro topou emprestar o Gabigol de novo ao Santos.', items=[
   dict(badges=['Cruzeiro', 'Santos'], size=120), dict(t='DE NOVO', size=200, color='Y', slam=1.6)]),
 dict(bg='marca', say='Agora, até o fim de 2027.', items=[
   dict(t='ATÉ O FIM DE', size=110), dict(t='2027', size=300, color='Y', slam=0.6)]),
 dict(bg='claro', say='E a conta mudou: o Santos vai pagar cem por cento do salário e das luvas.', cap='E a conta mudou: o Santos vai pagar 100% do salário e das luvas.', items=[
   dict(badge='Santos', size=110), dict(t='100%', size=320, color='RED', slam=2.4), dict(t='SALÁRIO + LUVAS', size=100, color='INK')]),
 dict(bg='blog', say='Em 2026, os dois clubes dividiam essa conta.', items=[
   dict(t='2026', size=170), dict(badges=['Cruzeiro', 'Santos'], size=110), dict(t='DIVIDIAM', size=170, color='Y', slam=1.4)]),
 dict(bg='escuro', say='Agora são cerca de três milhões por mês só para o Santos.', cap='Agora são cerca de 3 milhões por mês só para o Santos.', items=[
   dict(t='R$ 3 MI', size=240, color='Y', slam=1.0), dict(t='POR MÊS', size=150)]),
 dict(bg='marca', say='Em doze meses, uns trinta e seis milhões de reais.', cap='Em 12 meses, uns 36 milhões de reais.', items=[
   dict(t='EM 12 MESES', size=120), dict(t='R$ 36 MI', size=230, color='Y', slam=1.2)]),
 dict(bg='claro', panel='Y', say='Mas ele vale isso?', items=[
   dict(t='ELE VALE', size=180, color='INK'), dict(t='ISSO?', size=240, color='RED', slam=0.5)]),
 dict(bg='escuro', say='Em 2026, pelo Santos, Gabigol fez vinte e seis gols.', cap='Em 2026, pelo Santos, Gabigol fez 26 gols.', items=[
   dict(badge='Santos', size=110), dict(t='26', size=360, color='Y', slam=1.5), dict(t='GOLS', size=150)]),
 dict(bg='claro', say='Em cinquenta e três jogos.', cap='Em 53 jogos.', items=[
   dict(t='53', size=360, color='RED', slam=0.4), dict(t='JOGOS', size=160, color='INK')]),
 dict(bg='blog', say='E ainda deu doze assistências.', cap='E ainda deu 12 assistências.', items=[
   dict(t='12', size=360, color='Y', slam=0.8), dict(t='ASSISTÊNCIAS', size=120)]),
 dict(bg='marca', say='São trinta e oito participações em gol.', cap='São 38 participações em gol.', items=[
   dict(t='38', size=360, color='Y', slam=0.6), dict(t='PARTICIPAÇÕES', size=110), dict(t='EM GOL', size=110)]),
 dict(bg='escuro', say='Um ano antes, no Cruzeiro, tinham sido só treze gols.', cap='Um ano antes, no Cruzeiro, tinham sido só 13 gols.', items=[
   dict(badge='Cruzeiro', size=110), dict(t='2025', size=150), dict(t='13', size=340, color='Y', slam=1.9)]),
 dict(bg='claro', say='No Santos, ele fez o dobro.', items=[
   dict(t='13 PARA 26', size=150, color='INK'), dict(t='O DOBRO', size=220, color='RED', slam=0.9)]),
 dict(bg='blog', say='E ajudou o Santos a voltar pra Libertadores.', items=[
   dict(badge='Santos', size=110), dict(t='LIBERTADORES', size=118, color='Y', slam=1.2), dict(t='2027', size=150)]),
 dict(bg='escuro', say='Detalhe: o contrato com o Cruzeiro vai até o fim de 2028.', items=[
   dict(badge='Cruzeiro', size=110), dict(t='2028', size=320, color='Y', slam=2.0), dict(t='CONTRATO', size=130)]),
 dict(bg='marca', say='O acordo está encaminhado. Falta oficializar.', items=[
   dict(t='ENCAMINHADO', size=125, color='Y', slam=0.4), dict(t='falta oficializar', size=72, font='sans')]),
 dict(bg='claro', panel='Y', say='Três milhões por mês: vale ou não vale? Comenta um pra vale, dois pra não vale.', cap='3 milhões por mês: vale? Comenta 1 pra vale, 2 pra não vale.', items=[
   dict(t='VALE?', size=240, color='INK', slam=0.3), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=2.0), dict(t='1 vale · 2 não vale', size=64, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: A Tarde, Terra, A Tribuna, O Tempo, CNN, Band', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['R$ 3 MI', '2027', '100%', '2026', '12', 'R$ 36 MI', '26', '53', '38', '2025', '13', '13 PARA 26', '2028', '1', '2', '3']
