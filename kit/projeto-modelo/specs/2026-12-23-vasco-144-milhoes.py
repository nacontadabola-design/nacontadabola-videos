NAME = 'vasco-144-milhoes'
# Fontes (conferidas em 23/12/2026): levantamento do ge (17/12) reproduzido por netVasco (17/12, tabela R$ 144,2 mi: Robert Renan
# 49,3; Cuiabano 43,2; Mosquera 27,1; Lucas Rodrigues 24,6; Carlos Vinicius sem custo; Renan + Cuiabano 15 mi de euros = R$ 92,5 mi;
# pagamentos parcelados; "clube da Serie A mais ativo no mercado"), Revista Oeste (20/12, atualizada 22/12: R$ 144 mi; Renan 8 mi euros
# ~R$ 49 mi, contrato ate dez/2030, compra oficializada; Cuiabano ~7 mi euros ~R$ 43 mi, opcao era 10 mi; Mosquera R$ 27-28 mi;
# Lucas Rodrigues ~R$ 25 mi; Carlos Vinicius pre-contrato sem custo), Bolavip (18/12), Canal GOAT (19/12: 8 mi e 7 mi de euros,
# opcao de 10 mi, parcelado, Pedro Emanuel), DGRJ (18/12), Sopa Cultural (22/12: Robert Renan oficializado ate 2030).
# Status: Renan oficial; Cuiabano acordo; Mosquera e Lucas encaminhados sem anuncio; Carlos Vinicius pre-contrato.
# Evitado: soma Mosquera+Lucas em euros (9,5 x 8,5 divergente); idades e estatisticas de fonte unica.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Cento e quarenta e quatro milhões. O Vasco abriu o cofre.', items=[
   dict(badge='Vasco', size=130), dict(t='R$ 144 MI', size=200, color='INK', slam=0.02), dict(t='PARA 2027', size=140, color='RED')]),
 dict(bg='escuro', say='É o valor que o clube já comprometeu no mercado, segundo o g e.', cap='É o valor que o clube já comprometeu no mercado, segundo o ge.', items=[
   dict(t='JÁ COMPROMETIDOS', size=100), dict(t='R$ 144 MI', size=200, color='Y', slam=1.5), dict(t='levantamento do ge', size=64, font='sans')]),
 dict(bg='marca', say='Nenhum clube da Série A foi tão ativo até aqui.', items=[
   dict(t='O MAIS ATIVO', size=150, color='Y', slam=0.8), dict(t='DA SÉRIE A', size=130)]),
 dict(bg='claro', say='São cinco nomes. Quatro pagos e um de graça.', cap='São 5 nomes: 4 pagos e 1 de graça.', items=[
   dict(t='5', size=400, color='RED', slam=0.3), dict(t='NOMES', size=150, color='INK')]),
 dict(bg='blog', say='O mais caro: o zagueiro Robert Renan, que veio do Zenit.', items=[
   dict(t='O MAIS CARO', size=110, color='Y'), dict(t='ROBERT RENAN', size=130, slam=1.2), dict(t='zagueiro, ex-Zenit', size=70, font='sans')]),
 dict(bg='escuro', say='O Vasco pagou oito milhões de euros.', cap='O Vasco pagou 8 milhões de euros.', items=[
   dict(t='€ 8 MI', size=280, color='Y', slam=0.9), dict(t='R$ 49 MILHÕES', size=110)]),
 dict(bg='marca', say='Cerca de quarenta e nove milhões de reais, com contrato até 2030.', cap='Cerca de R$ 49 milhões, com contrato até 2030.', items=[
   dict(t='CONTRATO ATÉ', size=120), dict(t='2030', size=320, color='Y', slam=2.0)]),
 dict(bg='claro', say='Depois, o lateral Cuiabano, do Nottingham Forest.', items=[
   dict(t='CUIABANO', size=190, color='INK', slam=0.9), dict(t='lateral, ex-Nottingham Forest', size=66, color='INK', font='sans')]),
 dict(bg='escuro', say='A opção de compra era de dez milhões de euros.', cap='A opção de compra era de 10 milhões de euros.', items=[
   dict(t='OPÇÃO DE COMPRA', size=110), dict(t='€ 10 MI', size=260, color='RED', slam=1.4)]),
 dict(bg='marca', say='O Vasco negociou e baixou para sete.', cap='O Vasco negociou e baixou para 7.', items=[
   dict(t='BAIXOU PARA', size=120), dict(t='€ 7 MI', size=280, color='Y', slam=1.0), dict(t='cerca de R$ 43 milhões', size=70, font='sans')]),
 dict(bg='claro', panel='Y', say='Só nos dois defensores, são noventa e dois milhões de reais.', cap='Só nos 2 defensores: R$ 92 milhões.', items=[
   dict(t='SÓ NA DEFESA', size=130, color='INK'), dict(t='R$ 92 MI', size=230, color='RED', slam=1.6)]),
 dict(bg='blog', say='Do Bragantino, vem o atacante Henry Mosquera.', items=[
   dict(badge='Bragantino', size=100), dict(t='MOSQUERA', size=180, color='Y', slam=1.1), dict(t='atacante', size=70, font='sans')]),
 dict(bg='escuro', say='Negócio de cerca de vinte e sete milhões de reais.', cap='Negócio de cerca de R$ 27 milhões.', items=[
   dict(t='R$ 27 MI', size=250, color='Y', slam=0.9), dict(t='MOSQUERA', size=110)]),
 dict(bg='marca', say='Do Goiás, o volante Lucas Rodrigues.', items=[
   dict(badge='Goiás', size=100), dict(t='LUCAS RODRIGUES', size=110, color='Y', slam=0.8), dict(t='volante', size=70, font='sans')]),
 dict(bg='claro', say='Mais vinte e cinco milhões de reais.', cap='Mais R$ 25 milhões.', items=[
   dict(t='+ R$ 25 MI', size=230, color='RED', slam=0.5), dict(t='LUCAS RODRIGUES', size=100, color='INK')]),
 dict(bg='escuro', say='Esses dois ainda não foram anunciados oficialmente.', items=[
   dict(t='AINDA SEM', size=120), dict(t='ANÚNCIO OFICIAL', size=108, color='Y', slam=1.0)]),
 dict(bg='marca', say='E o quinto nome não custou nada: o centroavante Carlos Vinícius.', items=[
   dict(t='CARLOS VINÍCIUS', size=110), dict(t='R$ 0', size=300, color='Y', slam=2.4), dict(t='pré-contrato, sem custo', size=70, font='sans')]),
 dict(bg='blog', say='Ele assinou pré-contrato e chega quando acabar o vínculo com o Grêmio.', items=[
   dict(badges=['Grêmio', 'Vasco'], size=104), dict(t='DE GRAÇA', size=200, color='Y', slam=1.8)]),
 dict(bg='claro', say='O dinheiro não sai de uma vez: os pagamentos são parcelados.', cap='O dinheiro não sai de uma vez: pagamentos parcelados.', items=[
   dict(t='PARCELADO', size=190, color='RED', slam=1.6), dict(t='não é à vista', size=80, color='INK', font='sans')]),
 dict(bg='escuro', say='Agora é com o técnico Pedro Emanuel.', items=[
   dict(t='TÉCNICO', size=120), dict(t='PEDRO EMANUEL', size=130, color='Y', slam=0.8)]),
 dict(bg='claro', panel='Y', say='Com esse elenco, o Vasco briga por título em 2027? Comenta aí, vascaíno.', cap='Com esse elenco, o Vasco briga por título em 2027? Comenta aí, vascaíno.', items=[
   dict(badge='Vasco', size=100), dict(t='BRIGA POR', size=140, color='INK'), dict(t='TÍTULO?', size=200, color='RED', slam=2.2),
   dict(t='comenta aí, vascaíno', size=64, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: ge via netVasco, Revista Oeste e Canal GOAT (dez/2026)', size=30, color='INK', font='sans', muted=True)]),
]
