NAME = 'danilo-4-propostas'
# Fontes (conferidas em 25/12/2026), todas citando o ge: Placar (24/12 12h), Goal Brasil (24/12), Sportbuzz (24/12 10h44), FogaoNET (24/12 7h27).
# 4 propostas: Palmeiras EUR 15 mi + Romulo (pacote > EUR 20 mi para o Palmeiras: Placar, Goal); Dinamo Moscou EUR 19 mi; Besiktas EUR 18,5 mi
# (considera estar no teto: Sportbuzz, FogaoNET); clube ingles EUR 17 mi fixos + EUR 2 mi em metas. Botafogo pede cerca de EUR 25 mi.
# Contrato ate 2029 (todas). Danilo prioriza o Palmeiras, ja tem bases salariais acertadas (Goal, Sportbuzz). Botafogo recusou EUR 28 mi do
# Palmeiras no meio de 2026 (Goal, Sportbuzz). Libertadores 2020 e 2021 pelo Palmeiras (Sportbuzz). Botafogo na Serie B 2027 (Sportbuzz, Terra);
# nao descarta permanencia na Serie B (FogaoNET). Derivados: 25 - 19 = 6; 28 - 15 = 13.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='O Botafogo caiu, mas quer vinte e cinco milhões de euros pelo Danilo.', items=[
   dict(t='€ 25 MI', size=270, color='INK', slam=0.02), dict(t='PELO DANILO', size=130, color='RED'), dict(badge='Botafogo', size=110)]),
 dict(bg='escuro', say='E já tem quatro propostas na mesa.', cap='E já tem 4 propostas na mesa.', items=[
   dict(t='4', size=420, color='Y', slam=0.9), dict(t='PROPOSTAS', size=150)]),
 dict(bg='marca', say='Vamos da menor para a maior, em dinheiro.', items=[
   dict(t='DA MENOR', size=150), dict(t='PARA A MAIOR', size=150, color='Y', slam=0.7)]),
 dict(bg='claro', say='Palmeiras: quinze milhões de euros e o volante Rômulo.', cap='Palmeiras: 15 milhões de euros e o volante Rômulo.', items=[
   dict(badge='Palmeiras', size=120), dict(t='€ 15 MI', size=230, color='GREEN', slam=1.0), dict(t='+ RÔMULO', size=120, color='INK')]),
 dict(bg='blog', say='Pelas contas do Palmeiras, o pacote passa de vinte milhões.', cap='Pelas contas do Palmeiras, o pacote passa de 20 milhões.', items=[
   dict(t='MAIS DE', size=130), dict(t='€ 20 MI', size=225, color='Y', slam=1.2), dict(t='no pacote, para o Palmeiras', size=66, font='sans')]),
 dict(bg='escuro', say='Um clube inglês: dezessete milhões fixos, mais dois em metas.', cap='Um clube inglês: 17 milhões fixos, mais 2 em metas.', items=[
   dict(t='CLUBE INGLÊS', size=120), dict(t='€ 17 MI', size=225, color='Y', slam=1.0), dict(t='+ € 2 mi em metas', size=76, font='sans')]),
 dict(bg='claro', say='Besiktas, da Turquia: dezoito milhões e meio.', cap='Besiktas, da Turquia: 18,5 milhões.', items=[
   dict(t='BESIKTAS', size=160, color='INK'), dict(t='€ 18,5 MI', size=190, color='RED', slam=1.0), dict(t='diz que chegou ao teto', size=70, color='INK', font='sans')]),
 dict(bg='marca', say='E o Dínamo de Moscou: dezenove milhões. A maior em dinheiro.', cap='E o Dínamo de Moscou: 19 milhões. A maior em dinheiro.', items=[
   dict(t='DÍNAMO MOSCOU', size=110), dict(t='€ 19 MI', size=225, color='Y', slam=1.2), dict(t='a maior em dinheiro', size=70, font='sans')]),
 dict(bg='escuro', say='Ainda faltam seis milhões para o que o Botafogo pede.', cap='Ainda faltam 6 milhões para o que o Botafogo pede.', items=[
   dict(t='FALTAM', size=150), dict(t='€ 6 MI', size=300, color='Y', slam=0.6), dict(badge='Botafogo', size=96)]),
 dict(bg='claro', panel='Y', say='E o Danilo? Prefere o Palmeiras.', items=[
   dict(t='E O DANILO?', size=150, color='INK'), dict(badge='Palmeiras', size=120), dict(t='PREFERE', size=200, color='RED', slam=1.1)]),
 dict(bg='blog', say='Ele já tem as bases do salário acertadas com o clube.', items=[
   dict(t='SALÁRIO', size=200, color='Y', slam=0.5), dict(t='JÁ ACERTADO', size=140), dict(t='com o Palmeiras', size=70, font='sans')]),
 dict(bg='escuro', say='Seria uma volta. Foi no Palmeiras que ele ganhou duas Libertadores.', cap='Seria uma volta. No Palmeiras, ele ganhou 2 Libertadores.', items=[
   dict(t='2', size=380, color='Y', slam=1.4), dict(t='LIBERTADORES', size=130), dict(t='2020 e 2021', size=76, font='sans')]),
 dict(bg='marca', say='Só que, no meio de 2026, o Botafogo já tinha dito não ao Palmeiras.', cap='Só que, no meio de 2026, o Botafogo já tinha dito não ao Palmeiras.', items=[
   dict(t='NÃO', size=360, color='Y', slam=1.0), dict(t='AO PALMEIRAS', size=130), dict(t='no meio de 2026', size=70, font='sans')]),
 dict(bg='escuro', say='Recusou vinte e oito milhões de euros.', cap='Recusou 28 milhões de euros.', items=[
   dict(t='€ 28 MI', size=230, color='Y', slam=0.6), dict(t='RECUSADOS', size=150, color='RED')]),
 dict(bg='claro', say='A proposta de agora tem treze milhões a menos em dinheiro.', cap='A proposta de agora tem 13 milhões a menos em dinheiro.', items=[
   dict(t='€ 13 MI', size=225, color='RED', slam=1.0), dict(t='A MENOS', size=150, color='INK'), dict(t='em dinheiro', size=70, color='INK', font='sans')]),
 dict(bg='escuro', say='O contrato do Danilo vai até 2029.', items=[
   dict(t='ATÉ', size=150), dict(t='2029', size=360, color='Y', slam=0.8), dict(t='contrato com o Botafogo', size=70, font='sans')]),
 dict(bg='blog', say='E o Botafogo não descarta segurar o volante na Série B.', items=[
   dict(t='SÉRIE B', size=220, color='Y', slam=1.2), dict(t='com o Danilo?', size=110)]),
 dict(bg='claro', panel='Y', say='E aí: vende pelos dezenove ou segura? Comenta aí, botafoguense.', cap='Vende pelos 19 ou segura? Comenta aí, botafoguense.', items=[
   dict(t='VENDE', size=210, color='INK', slam=0.3), dict(t='OU SEGURA?', size=150, color='RED', slam=1.2), dict(t='comenta aí, botafoguense', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: ge via Placar, Goal, Sportbuzz, FogãoNET (24/12)', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['€ 15 MI', '€ 20 MI', '€ 17 MI', '€ 2 mi', '€ 18,5 MI', '€ 19 MI', '€ 6 MI', '€ 28 MI', '€ 13 MI', '€ 25 MI', '2020', '2021', '2026', '2029', '18,5']
