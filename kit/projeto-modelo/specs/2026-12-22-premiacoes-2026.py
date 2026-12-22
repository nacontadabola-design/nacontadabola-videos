NAME = 'premiacoes-2026'
# Fonte principal: ranking de premiacoes 2026 do ge (Gato Mestre) reproduzido pelo Netvasco em 14/12/2026 04h41
# ("Vasco esta na 7a posicao do ranking de premiacoes de 2026; Campeonato Brasileiro ainda nao foi computado").
# Inclui estaduais da elite, CBF (Copa do Brasil, Supercopa), Conmebol e Fifa; SEM o Brasileirao (Libra nao divulgou).
# PAL 309.193.427; FLA 85.178.451; FLU 68.759.093; GRE 62.188.678; COR 57.448.597; CAM 51.723.088; VAS 46.742.888;
# CRU 39.250.327; MIR 37.271.961; SAN 25.315.783; BOT 22.511.823; SAO 17.280.758; ... 20o Madureira 9.180.000; 21o INT 9.000.000.
# Conferido: BPMoney 12/12/2026 (PAL 301,785; FLA 84,681; FLU 68,336; GRE ~62; COR 57,071) e Times Brasil 13/12/2026.
# PAL > FLA+FLU+GRE+COR nas duas fontes (ge: 273,6; BPMoney: ~272). Copa do Brasil R$ 96 mi ao PAL (BPMoney, Netvasco).
# Com Brasileirao: PAL R$ 361 mi (Netvasco) / R$ 353,9 mi (Times Brasil) -> "mais de 350 milhoes".
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='O Palmeiras ganhou mais em prêmios do que quatro gigantes juntos.', items=[
   dict(badge='Palmeiras', size=130), dict(t='R$ 309 MI', size=200, color='INK', slam=0.02), dict(t='MAIS QUE 4', size=130, color='RED'), dict(t='GIGANTES JUNTOS', size=100, color='RED')]),
 dict(bg='escuro', say='Foram trezentos e nove milhões em prêmios em 2026.', cap='Foram R$ 309 milhões em prêmios em 2026.', items=[
   dict(t='PREMIAÇÕES 2026', size=110), dict(t='R$ 309 MI', size=200, color='Y', slam=1.4)]),
 dict(bg='marca', say='E isso sem contar o Brasileirão.', items=[
   dict(t='SEM CONTAR', size=130), dict(t='O BRASILEIRÃO', size=150, color='Y', slam=0.7)]),
 dict(bg='claro', say='Só a Copa do Brasil rendeu noventa e seis milhões.', cap='Só a Copa do Brasil rendeu R$ 96 milhões.', items=[
   dict(t='COPA DO BRASIL', size=120, color='INK'), dict(t='R$ 96 MI', size=230, color='RED', slam=1.2)]),
 dict(bg='claro', panel='Y', say='Agora, o ranking. Veja onde está o seu time.', items=[
   dict(t='O RANKING', size=170, color='INK', slam=0.4), dict(t='ONDE ESTÁ O SEU TIME?', size=80, color='RED')]),
 dict(bg='escuro', say='Décimo segundo: São Paulo, dezessete milhões.', cap='12º São Paulo: R$ 17,3 milhões.', items=[
   dict(t='12º', size=120), dict(badge='São Paulo', size=120), dict(t='R$ 17,3 MI', size=180, color='Y', slam=1.3)]),
 dict(bg='marca', say='Décimo primeiro: Botafogo, vinte e dois e meio.', cap='11º Botafogo: R$ 22,5 milhões.', items=[
   dict(t='11º', size=120), dict(badge='Botafogo', size=120), dict(t='R$ 22,5 MI', size=180, color='Y', slam=1.2)]),
 dict(bg='blog', say='Décimo: Santos, vinte e cinco milhões.', cap='10º Santos: R$ 25,3 milhões.', items=[
   dict(t='10º', size=120), dict(badge='Santos', size=120), dict(t='R$ 25,3 MI', size=180, color='Y', slam=1.1)]),
 dict(bg='escuro', say='Nono: o Mirassol, com trinta e sete milhões.', cap='9º Mirassol: R$ 37,3 milhões.', items=[
   dict(t='9º', size=120), dict(badge='Mirassol', size=120), dict(t='R$ 37,3 MI', size=180, color='Y', slam=1.3)]),
 dict(bg='marca', say='Oitavo: Cruzeiro, trinta e nove milhões.', cap='8º Cruzeiro: R$ 39,3 milhões.', items=[
   dict(t='8º', size=120), dict(badge='Cruzeiro', size=120), dict(t='R$ 39,3 MI', size=180, color='Y', slam=1.1)]),
 dict(bg='blog', say='Sétimo: Vasco, quarenta e seis milhões.', cap='7º Vasco: R$ 46,7 milhões.', items=[
   dict(t='7º', size=120), dict(badge='Vasco', size=120), dict(t='R$ 46,7 MI', size=180, color='Y', slam=1.1)]),
 dict(bg='escuro', say='Sexto: Atlético Mineiro, cinquenta e um milhões.', cap='6º Atlético-MG: R$ 51,7 milhões.', items=[
   dict(t='6º', size=120), dict(badge='Atlético-MG', size=120), dict(t='R$ 51,7 MI', size=180, color='Y', slam=1.3)]),
 dict(bg='marca', say='Quinto: Corinthians, cinquenta e sete milhões.', cap='5º Corinthians: R$ 57,4 milhões.', items=[
   dict(t='5º', size=120), dict(badge='Corinthians', size=120), dict(t='R$ 57,4 MI', size=180, color='Y', slam=1.2)]),
 dict(bg='blog', say='Quarto: Grêmio, sessenta e dois milhões.', cap='4º Grêmio: R$ 62,2 milhões.', items=[
   dict(t='4º', size=120), dict(badge='Grêmio', size=120), dict(t='R$ 62,2 MI', size=180, color='Y', slam=1.1)]),
 dict(bg='escuro', say='Terceiro: Fluminense, sessenta e oito milhões.', cap='3º Fluminense: R$ 68,8 milhões.', items=[
   dict(t='3º', size=120), dict(badge='Fluminense', size=120), dict(t='R$ 68,8 MI', size=180, color='Y', slam=1.2)]),
 dict(bg='marca', say='Segundo: Flamengo, oitenta e cinco milhões.', cap='2º Flamengo: R$ 85,2 milhões.', items=[
   dict(t='2º', size=120), dict(badge='Flamengo', size=120), dict(t='R$ 85,2 MI', size=180, color='Y', slam=1.2)]),
 dict(bg='claro', panel='Y', say='E em primeiro, disparado, o Palmeiras.', items=[
   dict(t='1º', size=120, color='INK'), dict(badge='Palmeiras', size=130), dict(t='R$ 309 MI', size=200, color='RED', slam=1.2)]),
 dict(bg='escuro', say='Mais de três vezes o que ganhou o Flamengo.', items=[
   dict(t='MAIS DE', size=120), dict(t='3 VEZES', size=230, color='Y', slam=0.8), dict(t='o Flamengo', size=90)]),
 dict(bg='marca', say='Do segundo ao quinto, somados: duzentos e setenta e quatro milhões.', cap='Do 2º ao 5º, somados: R$ 274 milhões.', items=[
   dict(badges=['Flamengo', 'Fluminense', 'Grêmio', 'Corinthians'], size=90), dict(t='R$ 274 MI', size=200, color='Y', slam=2.0)]),
 dict(bg='claro', say='Menos que o Palmeiras sozinho.', items=[
   dict(t='MENOS QUE', size=130, color='INK'), dict(badge='Palmeiras', size=120), dict(t='SOZINHO', size=200, color='RED', slam=0.9)]),
 dict(bg='blog', say='E o Inter? Só vigésimo primeiro, com nove milhões.', cap='E o Inter? Só 21º, com R$ 9 milhões.', items=[
   dict(badge='Internacional', size=120), dict(t='21º', size=260, color='Y', slam=1.5), dict(t='R$ 9 MI', size=100)]),
 dict(bg='escuro', say='Ganhou menos que o Madureira.', items=[
   dict(t='MENOS QUE O', size=120), dict(t='MADUREIRA', size=180, color='Y', slam=0.8), dict(t='R$ 9,18 mi', size=80)]),
 dict(bg='marca', say='Com o Brasileirão, o Palmeiras passa de trezentos e cinquenta milhões.', cap='Com o Brasileirão, o Palmeiras passa de R$ 350 milhões.', items=[
   dict(t='COM O BRASILEIRÃO', size=100), dict(t='+ R$ 350 MI', size=190, color='Y', slam=2.6)]),
 dict(bg='claro', panel='Y', say='Seu time ganhou mais ou menos do que você esperava? Comenta aí.', items=[
   dict(t='E O SEU TIME?', size=140, color='INK'), dict(t='GANHOU POUCO?', size=118, color='RED', slam=1.4), dict(t='comenta aí', size=70, color='INK', font='sans')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fonte: ge via Netvasco (14/12/2026), sem o Brasileirão', size=30, color='INK', font='sans', muted=True)]),
]
