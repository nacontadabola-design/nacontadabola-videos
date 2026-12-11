NAME = 'mundiais-mito-ou-verdade'
SHOTS = [
 dict(bg='claro', panel='Y', still=True, nocap=True, say='O Brasil tem dez títulos mundiais de clubes. Mito ou verdade?', items=[
   dict(t='10', size=440, color='INK', slam=0.02), dict(t='MUNDIAIS', size=150, color='INK'), dict(t='MITO OU VERDADE?', size=90, color='INK')]),
 dict(bg='escuro', say='Vamos testar você em seis frases.', cap='Vamos testar você em 6 frases.', items=[
   dict(t='6', size=420, color='Y', slam=0.5), dict(t='frases', size=110), dict(t='mito ou verdade?', size=64, font='sans')]),
 dict(bg='marca', say='Primeira: o Flamengo é o maior campeão do mundo do Brasil.', items=[
   dict(t='FRASE 1', size=70, color='Y', font='sans'), dict(badge='Flamengo'), dict(t='O MAIOR?', size=230, color='Y', slam=1.0)]),
 dict(bg='claro', say='Mito. O Flamengo tem um, de 1981, contra o Liverpool.', items=[
   dict(t='MITO', size=300, color='RED', slam=0.15), dict(badge='Flamengo', size=96), dict(t='1 título: 1981', size=90, color='INK')]),
 dict(bg='escuro', say='O maior é o São Paulo, com três.', cap='O maior é o São Paulo, com 3.', items=[
   dict(badge='São Paulo'), dict(t='3', size=420, color='Y', slam=0.7), dict(t='1992, 1993 e 2005', size=70, font='sans')]),
 dict(bg='blog', say='Segunda: o Santos de Pelé ganhou só um Mundial.', items=[
   dict(t='FRASE 2', size=70, color='Y', font='sans'), dict(badge='Santos'), dict(t='SÓ UM?', size=240, color='Y', slam=1.0)]),
 dict(bg='claro', say='Mito. Foram dois seguidos: 62 e 63.', cap='Mito. Foram 2 seguidos: 1962 e 1963.', items=[
   dict(t='MITO', size=300, color='RED', slam=0.15), dict(t='2 seguidos', size=120, color='INK'), dict(t='1962 e 1963', size=80, color='GREEN')]),
 dict(bg='marca', say='Terceira: o Corinthians venceu o primeiro Mundial da FIFA, em 2000.', items=[
   dict(t='FRASE 3', size=70, color='Y', font='sans'), dict(badge='Corinthians'), dict(t='2000', size=300, color='Y', slam=1.2), dict(t='o 1º Mundial da FIFA?', size=66, font='sans')]),
 dict(bg='claro', say='Verdade. E ganhou de novo em 2012, contra o Chelsea.', items=[
   dict(t='VERDADE', size=195, color='GREEN', slam=0.15), dict(badge='Corinthians', size=96), dict(t='2012 x Chelsea', size=90, color='INK')]),
 dict(bg='escuro', say='Quarta: Grêmio e Inter têm um Mundial cada.', cap='Quarta: Grêmio e Inter têm 1 Mundial cada.', items=[
   dict(t='FRASE 4', size=70, color='Y', font='sans'), dict(badges=['Grêmio', 'Internacional'], size=110), dict(t='1 CADA?', size=220, color='Y', slam=1.0)]),
 dict(bg='claro', say='Verdade. Grêmio em 1983, contra o Hamburgo.', items=[
   dict(t='VERDADE', size=195, color='GREEN', slam=0.15), dict(badge='Grêmio', size=96), dict(t='1983 x Hamburgo', size=90, color='INK')]),
 dict(bg='blog', say='E Inter em 2006, contra o Barcelona.', items=[
   dict(badge='Internacional'), dict(t='2006', size=320, color='Y', slam=0.5), dict(t='x Barcelona', size=90)]),
 dict(bg='marca', say='Quinta: a FIFA sempre contou a antiga Intercontinental como Mundial.', items=[
   dict(t='FRASE 5', size=70, color='Y', font='sans'), dict(t='SEMPRE?', size=210, color='Y', slam=1.0), dict(t='Copa Intercontinental 1960 a 2004', size=56, font='sans')]),
 dict(bg='claro', say='Mito. A FIFA só reconheceu em 2017.', cap='Mito. A FIFA só reconheceu em outubro de 2017.', items=[
   dict(t='MITO', size=300, color='RED', slam=0.15), dict(t='reconhecidos em', size=80, color='INK'), dict(t='out. 2017', size=180, color='GREEN')]),
 dict(bg='escuro', say='Sexta: Palmeiras e Fluminense estão nessa lista da FIFA.', items=[
   dict(t='FRASE 6', size=70, color='Y', font='sans'), dict(badges=['Palmeiras', 'Fluminense'], size=110), dict(t='NA LISTA?', size=185, color='Y', slam=1.0)]),
 dict(bg='claro', say='Mito. As Copas Rio de 51 e 52 não entram.', cap='Mito. As Copas Rio de 1951 e 1952 não entram.', items=[
   dict(t='MITO', size=300, color='RED', slam=0.15), dict(t='Copa Rio', size=110, color='INK'), dict(t='1951 e 1952', size=90, color='GREEN')]),
 dict(bg='marca', say='Resposta da capa: verdade. São dez, divididos entre seis clubes.', cap='Resposta da capa: verdade. São 10, divididos entre 6 clubes.', items=[
   dict(t='10', size=380, color='Y', slam=0.9), dict(badges=['São Paulo', 'Santos', 'Corinthians'], size=84), dict(badges=['Flamengo', 'Grêmio', 'Internacional'], size=84)]),
 dict(bg='escuro', say='E sábado tem Palmeiras contra o Sundowns, no Catar.', items=[
   dict(duel=['Palmeiras', 'x', 'Mamelodi Sundowns']), dict(t='SÁB 12/12', size=170, color='Y', slam=0.6), dict(t='14h de Brasília', size=70, font='sans')]),
 dict(bg='blog', say='Se vencer, decide a Intercontinental com o PSG, dia dezesseis.', cap='Se vencer, decide a Intercontinental com o PSG, dia 16.', items=[
   dict(duel=['Palmeiras', 'x', 'PSG']), dict(t='FINAL', size=260, color='Y', slam=0.9), dict(t='quarta, 16/12', size=80)]),
 dict(bg='claro', panel='Y', say='E a Copa Rio de 51, conta ou não? Comenta e marca o palmeirense.', cap='E a Copa Rio de 1951, conta ou não? Comenta e marca o palmeirense.', items=[
   dict(badge='Palmeiras', size=110), dict(t='CONTA OU', size=170, color='INK', slam=0.8), dict(t='NÃO CONTA?', size=170, color='INK')]),
 dict(bg='claro', min=3.8, nocap=True, say='Siga o Na Conta da Bola.', items=[
   dict(icon=True), dict(t='Futebol brasileiro', size=84, color='INK'), dict(t='em números', size=84, color='GREEN'), dict(t='@nacontadabola', size=80, color='GREEN'),
   dict(t='Fontes: Lance!, CNN Brasil/Itatiaia e Terra', size=34, color='INK', font='sans', muted=True)]),
]
