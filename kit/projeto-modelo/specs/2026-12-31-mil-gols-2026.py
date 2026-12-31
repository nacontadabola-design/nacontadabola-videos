NAME = 'mil-gols-2026'
SPEED = 1.06
# Fontes (conferidas em 31/12/2026):
# Lance! 04/12/2026 ("Brasileirao rompe marca dos mil gols"): 1.011 gols, 380 jogos, media 2,66, maior desde 2011; 2011 media 2,68;
#   Flamengo 76 gols (melhor ataque), Palmeiras 65, Cruzeiro 63; Chapecoense 37 (pior ataque); Pedro e Viveros 21.
# O Tempo 03/12/2026: "1.011 vezes nos 380 jogos"; "nao era alcancada desde os 1.017 gols em 2011"; tabela ano a ano
#   (2006 1.030, 2007 1.047, 2008 1.035, 2009 1.094, 2011 1.017, 2018 827); Flamengo 76, Palmeiras 65, Cruzeiro 63.
# CBF 13/02/2026 (tabela historica de gols por edicao desde 2006, mesmos totais: 2009 1.094 maior da era de 20 clubes, 2018 827 menor).
# PortalR3 29/12/2026 (com informacoes da CBF): 1.011 gols, 2,66; Flamengo 76; Pedro e Viveros 21.
# NetVasco 27/12/2026 (fonte: perfil oficial do Campeonato Brasileiro no X): 1.011 gols em 380 jogos, primeira vez em 15 anos.
# Edicoes com 20 clubes: 2006 a 2026 = 21 edicoes. 2026 e a 6a em gols (1.094, 1.047, 1.035, 1.030, 1.017, 1.011). 1.011 - 827 = 184.
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='Mil e onze gols. O Brasileirão fez o que não fazia há quinze anos.', items=[
   dict(t='1.011', size=300, color='INK', slam=0.02), dict(t='GOLS', size=160, color='INK'), dict(t='O MAIOR DESDE 2011', size=92, color='RED')]),
 dict(bg='marca', say='Foram mil e onze gols em trezentos e oitenta jogos.', cap='Foram 1.011 gols em 380 jogos.', items=[
   dict(t='380', size=320, color='Y', slam=1.4), dict(t='JOGOS', size=140)]),
 dict(bg='escuro', say='Média de dois vírgula sessenta e seis gols por jogo.', cap='Média de 2,66 gols por jogo.', items=[
   dict(t='2,66', size=320, color='Y', slam=0.9), dict(t='GOLS POR JOGO', size=104)]),
 dict(bg='claro', say='A última vez que o campeonato passou de mil gols foi em 2011.', items=[
   dict(t='ÚLTIMA VEZ', size=130, color='INK'), dict(t='2011', size=320, color='RED', slam=2.2)]),
 dict(bg='blog', say='Naquele ano, foram mil e dezessete.', cap='Naquele ano, foram 1.017.', items=[
   dict(t='2011', size=130), dict(t='1.017', size=300, color='Y', slam=1.0), dict(t='GOLS', size=120)]),
 dict(bg='claro', panel='Y', say='E o recorde com vinte clubes?', items=[
   dict(t='E O RECORDE?', size=135, color='INK', slam=0.5), dict(t='com 20 clubes', size=80, color='RED', font='sans')]),
 dict(bg='escuro', min=4.0, say='É de 2009: mil e noventa e quatro gols. 2026 ficou em sexto.', cap='É de 2009: 1.094 gols. 2026 ficou em sexto.', items=[
   dict(bars=[['2009', 1094], ['2007', 1047], ['2008', 1035], ['2006', 1030], ['2011', 1017], ['2026', 1011]], h=96, gap=34, hi=['2009', '2026'], numW=250, labelW=190, barW=380, max=1094)]),
 dict(bg='marca', say='Entre as vinte e uma edições com vinte clubes, desde 2006.', cap='Entre as 21 edições com 20 clubes, desde 2006.', items=[
   dict(t='21', size=320, color='Y', slam=0.6), dict(t='EDIÇÕES', size=140)]),
 dict(bg='claro', say='E o fundo do poço? 2018, com oitocentos e vinte e sete.', cap='E o fundo do poço? 2018, com 827.', items=[
   dict(t='2018', size=150, color='INK'), dict(t='827', size=320, color='RED', slam=1.9), dict(t='O MENOR', size=110, color='INK')]),
 dict(bg='escuro', say='De lá pra cá, foram cento e oitenta e quatro gols a mais.', cap='De lá pra cá, foram 184 gols a mais.', items=[
   dict(t='+184', size=330, color='Y', slam=1.4), dict(t='GOLS', size=140)]),
 dict(bg='claro', panel='Y', say='E quem fez mais gols?', items=[
   dict(t='QUEM FEZ', size=190, color='INK'), dict(t='MAIS GOLS?', size=160, color='RED', slam=0.6)]),
 dict(bg='marca', say='O Flamengo, campeão, com setenta e seis gols.', cap='O Flamengo, campeão, com 76 gols.', items=[
   dict(badge='Flamengo', size=120), dict(t='76', size=340, color='Y', slam=1.4), dict(t='MELHOR ATAQUE', size=104)]),
 dict(bg='escuro', min=3.6, say='Depois, Palmeiras com sessenta e cinco e Cruzeiro com sessenta e três.', cap='Depois, Palmeiras com 65 e Cruzeiro com 63.', items=[
   dict(bars=[['Flamengo', 76], ['Palmeiras', 65], ['Cruzeiro', 63]], h=112, gap=50, hi=['Flamengo'])]),
 dict(bg='claro', say='O pior ataque foi da Chapecoense: trinta e sete gols.', cap='O pior ataque foi da Chapecoense: 37 gols.', items=[
   dict(badge='Chapecoense', size=120), dict(t='37', size=340, color='RED', slam=2.0), dict(t='PIOR ATAQUE', size=104, color='INK')]),
 dict(bg='blog', say='Na artilharia, empate: Pedro e Kevin Viveros, vinte e um gols cada.', cap='Na artilharia, empate: Pedro e Kevin Viveros, 21 gols cada.', items=[
   dict(badges=['Flamengo', 'Athletico-PR'], size=100), dict(t='21', size=320, color='Y', slam=2.6), dict(t='PEDRO E VIVEROS', size=96)]),
 dict(bg='claro', panel='Y', say='E aí: o Brasileirão de 2027 passa de mil gols de novo? Comenta um pra sim, dois pra não.', cap='O Brasileirão de 2027 passa de mil gols de novo? Comenta 1 pra sim, 2 pra não.', items=[
   dict(t='2027', size=150, color='INK'), dict(t='+1.000?', size=250, color='INK', slam=1.0), dict(t='COMENTA 1 OU 2', size=110, color='RED', slam=3.0), dict(t='1 sim · 2 não', size=62, color='INK', font='sans')]),
 dict(bg='claro', min=4.4, nocap=True, say='Segue o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=81, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Lance!, O Tempo, CBF, PortalR3, NetVasco', size=30, color='INK', font='sans', muted=True)]),
]
NUMS = ['1.011', '2011', '380', '2,66', '1.017', '20', '2009', '1.094', '2007', '1.047', '2008', '1.035', '2006', '1.030', '2026', '21', '2018', '827', '+184', '184', '76', '65', '63', '37', '2027', '+1.000?', '1.000', '1', '2', '15']
