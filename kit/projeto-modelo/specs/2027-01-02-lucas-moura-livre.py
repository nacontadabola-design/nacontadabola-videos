NAME = 'lucas-moura-livre'
SPEED = 1.06
# Fontes (conferidas em 02/01/2027):
# Goal 31/12/2026 (Luis Felipe Goncalves): livre, prioridade renovar; 34 anos; 2024 47 J 14 G 10 A; 2025 26 J 5 G 1 A;
#   2026 24 J 4 G 1 A; fratura de 2 costelas em marco, tendao de Aquiles em maio, volta em outubro; Copa do Brasil 2023, Supercopa 2024.
# SPFC.net 01/01/2027 18h13 (cita ge): livre desde 1/1, nao se reapresenta no sabado 2/1, prioridade ficar; 34 anos; 2026 24 J 4 G 1 A.
# Canal GOAT 02/01/2027 07h (cita ge e UOL): fora da reapresentacao de 2/1 no CT da Barra Funda; corte superior a 50%; 2 anos;
#   parte ligada a desempenho e participacao; lesoes (Aquiles em maio, volta em outubro); 34 anos.
# Correio Braziliense 28/12/2026 (cita UOL): reducao de pelo menos 50%, 2 anos, bonus por desempenho e minutagem; 24 J em 2026.
# Tribuna de Jundiai / ABC do ABC 30/12: proposta com salario proximo da metade; reapresentacao 2/1 sem ele.
# Evitados: salario de R$ 2 mi (so Correio), divida R$ 9 mi x R$ 10 mi (divergem), gols de 2025 (GOAT diz 0), total desde 2023 (116 J so de uma agencia).
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Lucas Moura está sem clube. E o São Paulo quer cortar mais da metade do salário.', items=[
   dict(badge='São Paulo', size=120), dict(t='-50%', size=320, color='INK', slam=0.02), dict(t='NO SALÁRIO', size=130, color='INK'), dict(t='LUCAS FICA?', size=100, color='RED')]),
 dict(bg='escuro', say='O contrato com o São Paulo acabou no dia trinta e um.', cap='O contrato com o São Paulo acabou no dia 31/12.', items=[
   dict(t='31/12', size=300, color='Y', slam=1.7), dict(t='FIM DO CONTRATO', size=100)]),
 dict(bg='marca', say='E ele ficou fora da reapresentação deste sábado.', items=[
   dict(t='LIVRE', size=300, color='Y', slam=0.9), dict(t='FORA DA', size=100), dict(t='REAPRESENTAÇÃO', size=96)]),
 dict(bg='claro', panel='Y', say='Por que não renovou?', items=[
   dict(t='POR QUE NÃO', size=130, color='INK'), dict(t='RENOVOU?', size=170, color='RED', slam=0.8)]),
 dict(bg='escuro', say='Segundo o UOL, o clube quer um corte de mais de cinquenta por cento.', cap='Segundo o UOL, o clube quer um corte de mais de 50%.', items=[
   dict(t='-50%', size=320, color='Y', slam=1.9), dict(t='OU MAIS', size=120)]),
 dict(bg='blog', say='Num contrato de dois anos, com parte do salário em bônus.', cap='Num contrato de 2 anos, com parte do salário em bônus.', items=[
   dict(t='2 ANOS', size=260, color='Y', slam=1.2), dict(t='+ BÔNUS POR JOGO', size=96)]),
 dict(bg='claro', say='O motivo está nos números.', items=[
   dict(t='OS NÚMEROS', size=140, color='INK'), dict(t='CAÍRAM', size=190, color='RED', slam=0.8)]),
 dict(bg='escuro', say='Em 2024, foram catorze gols em quarenta e sete jogos.', cap='Em 2024, foram 14 gols em 47 jogos.', items=[
   dict(t='2024', size=110), dict(t='14 GOLS', size=240, color='Y', slam=1.0), dict(t='47 JOGOS', size=120)]),
 dict(bg='marca', say='Em 2025, cinco gols em vinte e seis jogos.', cap='Em 2025, 5 gols em 26 jogos.', items=[
   dict(t='2025', size=110), dict(t='5 GOLS', size=240, color='Y', slam=0.9), dict(t='26 JOGOS', size=120)]),
 dict(bg='escuro', say='Em 2026, só quatro gols em vinte e quatro jogos.', cap='Em 2026, só 4 gols em 24 jogos.', items=[
   dict(t='2026', size=110), dict(t='4 GOLS', size=240, color='RED', slam=1.0), dict(t='24 JOGOS', size=120)]),
 dict(bg='blog', min=3.6, say='De catorze para quatro em dois anos.', cap='De 14 para 4 em dois anos.', items=[
   dict(bars=[['2024', 14], ['2025', 5], ['2026', 4]], h=104, gap=44, hi=['2026'], labelW=230)]),
 dict(bg='claro', say='Em 2026, ele fraturou duas costelas em março.', cap='Em 2026, ele fraturou duas costelas em março.', items=[
   dict(t='MARÇO', size=220, color='INK', slam=1.5), dict(t='2 COSTELAS', size=120, color='RED')]),
 dict(bg='escuro', say='E rompeu o tendão de Aquiles em maio. Só voltou em outubro.', items=[
   dict(t='MAIO', size=220, color='RED', slam=0.5), dict(t='TENDÃO DE AQUILES', size=84), dict(t='VOLTOU EM OUTUBRO', size=84, color='Y')]),
 dict(bg='marca', say='Mas tem título: Copa do Brasil em 2023 e Supercopa em 2024.', cap='Mas tem título: Copa do Brasil em 2023 e Supercopa em 2024.', items=[
   dict(badge='São Paulo', size=110), dict(t='2023', size=150, color='Y', slam=1.1), dict(t='COPA DO BRASIL', size=84), dict(t='2024', size=150, color='Y', slam=2.4), dict(t='SUPERCOPA', size=84)]),
 dict(bg='escuro', say='Aos trinta e quatro anos, a prioridade dele é ficar no Morumbis.', cap='Aos 34 anos, a prioridade dele é ficar no Morumbis.', items=[
   dict(t='34', size=320, color='Y', slam=0.6), dict(t='ANOS', size=130), dict(t='QUER FICAR', size=100)]),
 dict(bg='claro', panel='Y', say='E aí: o São Paulo deve renovar com o Lucas? Comenta um pra sim, dois pra não.', cap='O São Paulo deve renovar com o Lucas? Comenta 1 pra sim, 2 pra não.', items=[
   dict(badge='São Paulo', size=110), dict(t='RENOVA?', size=220, color='INK', slam=1.0), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=3.0), dict(t='1 sim · 2 não', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Goal, UOL/Correio Braziliense, ge/SPFC.net, Canal GOAT', size=28, color='INK', font='sans', muted=True)]),
]
NUMS = ['50%', '-50%', '50', '31/12', '31', '2', '2 ANOS', '2024', '14', '47', '2025', '5', '26', '2026', '4', '24', '2023', '34', '1']
