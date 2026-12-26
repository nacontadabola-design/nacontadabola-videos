NAME = 'clubes-mais-valiosos'
SPEED = 1.15
# Fontes (conferidas em 26/12/2026): estudo "Valuation dos TOP 30 Clubes do Brasil" 2026, da Sports Value (7a edicao).
# DGABC/Estadao Conteudo (25/12/2026 18:50) e Futebol Interior/Agencia Estado (25/12/2026): ranking completo; metodologia "ativos circulantes
#   e imobilizados, valor da marca, valor do elenco e tambem as receitas garantidas"; total R$ 54,4 bi.
# NetVasco (02/12/2026), Mais Goias (21/12/2026), UmDois (02/12/2026): top 10 identico: FLA 6,229; PAL 5,162; COR 4,762; SAO 4,073;
#   CAM 3,983; CRU 3,472; FLU 3,158; BOT 2,866; INT 2,665; CAP 2,052 (R$ bi). VAS 12o 1,988; SAN 13o 1,967; GRE 14o 1,786.
# Forbes Brasil (02/12/2026): FLA de 5,096 (2025) para 6,229, +22%; SAO +26% e passou o CAM (4o); FLU 2,085 -> 3,158 (+51%, tambem UmDois
#   e NetVasco); BOT recuou de 3,047 para 2,866; total 54,4 x 47,4 em 2025 (+15%, tambem NetVasco e UmDois).
# NetVasco: diferenca FLA x PAL "era de R$ 701 milhoes em 2025, saltou para R$ 1,067 bilhao"; PAL +17%.
# Na tela e na fala, valores arredondados para 1 casa (6,229 -> 6,2; 2,052 -> 2,1; 3,983 -> quase 4).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='O Flamengo vale seis vírgula dois bilhões de reais. Ninguém no Brasil vale mais.', items=[
   dict(t='R$ 6,2 BI', size=250, color='INK', slam=0.02), dict(badge='Flamengo', size=110), dict(t='O MAIS VALIOSO', size=120, color='RED')]),
 dict(bg='escuro', say='É o novo ranking da Sports Value, com os trinta mais valiosos.', cap='É o novo ranking da Sports Value, com os 30 mais valiosos.', items=[
   dict(t='TOP 30', size=300, color='Y', slam=1.2), dict(t='Sports Value 2026', size=80, font='sans')]),
 dict(bg='claro', say='Seu time está no top 10? Vamos de trás para frente.', cap='Seu time está no top 10? Vamos de trás para frente.', items=[
   dict(t='TOP 10', size=280, color='INK', slam=0.5), dict(t='DE TRÁS PARA FRENTE', size=90, color='RED')]),
 dict(bg='escuro', say='Athletico, décimo, com dois vírgula um bilhões.', cap='Athletico, 10º, com 2,1 bilhões.', items=[
   dict(t='10º', size=140, color='RED'), dict(badge='Athletico-PR', size=110), dict(t='R$ 2,1 BI', size=220, color='Y', slam=1.1)]),
 dict(bg='blog', say='Inter, nono, com dois vírgula sete.', cap='Inter, 9º, com 2,7 bilhões.', items=[
   dict(t='9º', size=140, color='Y'), dict(badge='Internacional', size=110), dict(t='R$ 2,7 BI', size=220, slam=0.8)]),
 dict(bg='claro', say='Botafogo, oitavo, com dois vírgula nove. Perdeu valor.', cap='Botafogo, 8º, com 2,9 bilhões. Perdeu valor.', items=[
   dict(t='8º', size=140, color='RED'), dict(badge='Botafogo', size=110), dict(t='R$ 2,9 BI', size=220, color='INK', slam=1.0), dict(t='era R$ 3,0 bi em 2025', size=66, color='RED', font='sans')]),
 dict(bg='escuro', say='Fluminense, sétimo, com três vírgula dois. Subiu cinquenta e um por cento.', cap='Fluminense, 7º, com 3,2 bilhões. Subiu 51%.', items=[
   dict(t='7º', size=140, color='RED'), dict(badge='Fluminense', size=110), dict(t='R$ 3,2 BI', size=200, slam=0.9), dict(t='+51%', size=150, color='Y', slam=2.4)]),
 dict(bg='marca', say='Cruzeiro, sexto, com três vírgula cinco.', cap='Cruzeiro, 6º, com 3,5 bilhões.', items=[
   dict(t='6º', size=140, color='Y'), dict(badge='Cruzeiro', size=110), dict(t='R$ 3,5 BI', size=220, slam=0.8)]),
 dict(bg='claro', say='Atlético Mineiro, quinto, com quase quatro bilhões.', cap='Atlético-MG, 5º, com quase 4 bilhões.', items=[
   dict(t='5º', size=140, color='RED'), dict(badge='Atlético-MG', size=110), dict(t='R$ 4,0 BI', size=220, color='INK', slam=1.0)]),
 dict(bg='blog', say='O São Paulo passou o Galo e é o quarto: quatro vírgula um.', cap='O São Paulo passou o Galo e é o 4º: 4,1 bilhões.', items=[
   dict(t='4º', size=140, color='Y'), dict(badge='São Paulo', size=110), dict(t='R$ 4,1 BI', size=220, slam=1.6)]),
 dict(bg='escuro', say='Corinthians, terceiro, com quatro vírgula oito.', cap='Corinthians, 3º, com 4,8 bilhões.', items=[
   dict(t='3º', size=140, color='RED'), dict(badge='Corinthians', size=110), dict(t='R$ 4,8 BI', size=220, color='Y', slam=0.9)]),
 dict(bg='claro', say='Palmeiras, segundo, com cinco vírgula dois bilhões.', cap='Palmeiras, 2º, com 5,2 bilhões.', items=[
   dict(t='2º', size=140, color='RED'), dict(badge='Palmeiras', size=110), dict(t='R$ 5,2 BI', size=220, color='GREEN', slam=1.0)]),
 dict(bg='claro', panel='Y', say='E o Flamengo, primeiro: seis vírgula dois.', cap='E o Flamengo, 1º: 6,2 bilhões.', items=[
   dict(t='1º', size=150, color='RED'), dict(badge='Flamengo', size=120), dict(t='R$ 6,2 BI', size=230, color='INK', slam=1.0)]),
 dict(bg='escuro', say='A distância para o Palmeiras passou de um bilhão de reais.', cap='A distância para o Palmeiras passou de 1 bilhão de reais.', items=[
   dict(badges=['Flamengo', 'Palmeiras'], size=90), dict(t='+ R$ 1 BI', size=240, color='Y', slam=1.4), dict(t='de diferença', size=80, font='sans')]),
 dict(bg='marca', say='Em 2025, a diferença era de setecentos milhões.', cap='Em 2025, a diferença era de 701 milhões.', items=[
   dict(t='2025', size=150), dict(t='R$ 701 MI', size=230, color='Y', slam=1.1)]),
 dict(bg='blog', say='Em um ano, o Flamengo cresceu vinte e dois por cento.', cap='Em um ano, o Flamengo cresceu 22%.', items=[
   dict(badge='Flamengo', size=100), dict(t='+22%', size=330, color='Y', slam=1.4), dict(t='em um ano', size=90)]),
 dict(bg='claro', say='E o Vasco? Décimo segundo. Santos, décimo terceiro. Grêmio, décimo quarto.', cap='E o Vasco? 12º. Santos, 13º. Grêmio, 14º.', items=[
   dict(t='FORA DO TOP 10', size=110, color='RED', slam=0.4), dict(badges=['Vasco', 'Santos', 'Grêmio'], size=84), dict(t='12º, 13º e 14º', size=110, color='INK')]),
 dict(bg='escuro', say='Somados, os trinta clubes valem cinquenta e quatro vírgula quatro bilhões.', cap='Somados, os 30 clubes valem 54,4 bilhões.', items=[
   dict(t='R$ 54,4 BI', size=210, color='Y', slam=1.5), dict(t='os 30 somados', size=100)]),
 dict(bg='claro', panel='Y', say='E aí: o seu time vale o que mostra em campo? Comenta aí.', cap='O seu time vale o que mostra em campo? Comenta aí.', items=[
   dict(t='VALE O QUE', size=170, color='INK', slam=0.3), dict(t='JOGA?', size=240, color='RED', slam=1.3), dict(t='comenta o seu time', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fonte: Sports Value 2026, via Estadão, Forbes e NetVasco', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['R$ 6,2 BI', 'R$ 5,2 BI', 'R$ 4,8 BI', 'R$ 4,1 BI', 'R$ 4,0 BI', 'R$ 3,5 BI', 'R$ 3,2 BI', 'R$ 2,9 BI', 'R$ 2,7 BI', 'R$ 2,1 BI', 'R$ 3,0 bi',
        'R$ 1 BI', 'R$ 701 MI', 'R$ 54,4 BI', '+51%', '+22%', '6,2', '5,2', '4,8', '4,1', '3,5', '3,2', '2,9', '2,7', '2,1', '54,4', '701', '2025', '2026', '30', '10',
        '1º', '2º', '3º', '4º', '5º', '6º', '7º', '8º', '9º', '10º', '12º', '13º', '14º', '12º, 13º e 14º', '51%', '22%', '1', '4']
