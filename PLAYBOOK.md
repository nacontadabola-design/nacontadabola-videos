# Playbook: Na Conta da Bola

Canal de futebol brasileiro em numeros (quiz, curiosidades, dados, estatisticas, analises).
TikTok @nacontadabola_ · Instagram @nacontadabola · Kwai @nacontadabola (Kwai: o Thiago posta manual).

## Regras de conteudo
- Sem trechos de jogos, transmissoes, fotos de jogadores, escudos ou musica comercial. Imagens reais = banco de imagens livre (estadio, torcida, bola, gramado), com credito ao autor na legenda.
- Todo numero com fonte publicada e conferida (citar a fonte na tela e na legenda quando for o centro do video).
- Video vertical 1080x1920, 30 fps, entre 61 e 75 s. Uma ideia por cena, texto parado 2 s ou mais. Pergunta final pedindo comentario.
- Sem travessao nem emoji no texto do video.

## FORMATO PADRAO: NARRADO + IMAGENS REAIS (obrigatorio desde 2026-12-05, sem excecao)
- Pedido do Thiago: o video narrado do Botafogo (03/12) foi de longe o melhor em views e curtidas. TODO video, 12h e 18h, sai narrado e com imagens reais de fundo.
- Estrutura: narracao do comeco ao fim (gancho na 1a frase), imagem real trocando a cada 3-4 s, tarjas/placares/numeros por cima (motion graphics so como camada), legenda queimada das falas.
- Capa (quadro 0): imagem real escurecida + texto enorme amarelo/branco com o numero ou a pergunta.
- Formatos antigos (quiz, ranking, lado a lado, 5 fatos, linha do tempo) continuam valendo como ROTEIRO, mas sempre narrados sobre imagens reais.

## Publicacao automatica (desde 2026-12-15, pedido do Thiago)
- O Thiago pediu: "poste todos os dias independente de aprovacao". NAO pedir OK. A tarefa da manha produz e AGENDA os dois videos (Instagram + TikTok direto, 12h e 18h) e manda a ele os videos e as legendas para o Kwai.
- A unica trava e de qualidade: video com numero nao confirmado em fonte ou defeito visual nao sai; avisar o motivo.
- Ficar sem postar zerou o alcance (07-14/12 nada saiu por falta de OK). Constancia vem primeiro.

## Banco de imagens reais
- Pasta `assets/broll/` (clipes e fotos livres do Pexels/Pixabay: estadio, torcida, bola, gramado, rede, vestiario, treino), com `assets/broll/creditos.csv` (arquivo, autor, fonte). Credite os autores usados na legenda.
- Voz: Kokoro local `pm_alex` (escolha do Thiago em 05/12).
- Enquanto `assets/broll/` nao tiver clipes, use motion graphics de fundo e diga isso na mensagem do dia.

## Identidade dos clubes (desde 2026-12-02)
- Nunca usar escudos nem fotos de jogadores. Cada clube aparece com o SELO de sigla + cores (`kit/projeto-modelo/scenes/05_clubes.js`: `makeClub(root, 'Grêmio', {size})`, `clubInfo(nome)`), ao lado do nome sempre que um time for citado (tabelas, cartões, comparações).
- Use as cores do clube em barras, faixas e destaques ligados a ele (ex.: barra de porcentagem na cor do time).
- Jogadores: nome em texto + numeros da temporada em grafico, nunca foto.
- Clube fora da tabela do arquivo: acrescente sigla e cores conferidas antes de usar.

## Como produzir (skill video-motion)
1. Rode `node <SKILL>/template/tools/setup.mjs` (uma vez por sessao).
2. Copie `kit/video-marca` para `<trabalho>/.claude/video-marca` e crie o projeto com `new_project.py <pasta> --name <slug> --duration <s> --bpm 120 --blank` a partir de `<trabalho>`.
3. Siga o "Estilo DINAMICO". Copie `kit/projeto-modelo/scenes/05_clubes.js` para o projeto e inclua no index.html antes das cenas. Use `kit/projeto-modelo` (scenes/10_quemcai.js, roteiro.yaml, audio/make_audio.py) como molde de estilo: cartoes, contagem de numeros, fundos escuro/marca/claro, final com icone e @.
4. fps 30, render com `--workers 2 --sub 2` (a maquina tem 2 CPUs).
5. Copie o MP4 para `videos/AAAA-MM-DD-<slug>.mp4`, commit e push na branch main.
6. URL publica: https://raw.githubusercontent.com/nacontadabola-design/nacontadabola-videos/main/videos/<arquivo>.mp4 -> vidiq_video_upload(url) -> uploadId.

## Rotina (desde 2026-12-03)
- DOIS videos por dia: A = dado/curiosidade/quiz atemporal (sai 12h); B = assunto quente do dia (sai 18h).
- 8h43: a tarefa da manha produz A e B, manda os dois ao Thiago e espera o OK. Depois do OK: agenda o Instagram (publishAt 12h e 18h) e grava `fila/AAAA-MM-DD.json`.
- 12h e 18h: a tarefa de postagem manda o video aprovado para a CAIXA DE ENTRADA do TikTok do Thiago (rascunho, para ele por musica em alta pelo app), espera 15 min e confere se ele postou. Se nao postou, publica o video original direto (configuracoes abaixo) e avisa para ele apagar o rascunho.

## Formato de fila/AAAA-MM-DD.json
{"data": "AAAA-MM-DD", "videos": [{"slot": "12h", "arquivo": "videos/....mp4", "uploadId": "...", "legenda": "...", "aprovado": true, "instagram_postId": "...", "tiktok": "pendente|caixa_de_entrada|postado_pelo_thiago|publicado_original"}, {"slot": "18h", ...}]}

## Semana de testes (2026-12-03 a 2026-12-09)
- Objetivo do Thiago: testar CAPAS e FORMATOS para ver o que repercute. Cada video varia uma coisa e registra em analise/desempenho.csv (coluna formato: tipo de capa + formato).
- Capas ja testadas: amarela com numero gigante (Flamengo, melhor ate agora); verde lisa (Gremio, pior); escura com FRASE entre aspas (Renato, 03/12).
- Formatos ja testados: cenarios/probabilidades, ranking, tomadas rapidas (Botafogo), quiz com contagem 3-2-1, LINHA DO TEMPO com selos de data (molde `30_shots_linha_do_tempo.js`).
- Proximos a testar: comparacao lado a lado (A x B), "voce sabia" com 5 fatos, mito ou verdade, top 5 em contagem regressiva.
- O Thiago escolhe as pautas quando pedir; pautas combinadas ficam em fila/pautas.md e tem prioridade sobre a escolha automatica.

## Estilo DINAMICO (obrigatorio desde 2026-12-03, pedido do Thiago)
- Molde: `kit/projeto-modelo/scenes/30_shots.js` + `roteiro-dinamico.yaml` + `audio/make_audio_dinamico.py` (quiz: `30_shots_quiz.js`, com contagem 3-2-1).
- Tomadas CURTAS: cada cena do roteiro dura 2 a 3 s (no maximo 4 s), uma ideia por tomada, 15 a 20 tomadas por video. Nada de tabela parada por mais de 4 s.
- Cada tomada entra em chicote (sobe com desfoque) e sai em chicote; camera com zoom continuo; numeros principais com `slam` (batem grandes, com tremida e impacto no audio em events.slams).
- Fundos alternando a cada tomada: escuro, marca, claro, blog e painel amarelo (panel: Y) nas viradas.
- Audio: whoosh e pop em todo corte, impacto em todo slam.
- Primeira tomada `still: true` com painel amarelo = capa (texto enorme, numero ou pergunta).
- Desempenho 2026-12-02: video da capa amarela (Flamengo) teve 24% assistido no IG contra 6% do video com capa verde (Gremio). Capa amarela + numero gigante e o padrao.

## Capa e gancho (regra desde 2026-12-02; o 1o video teve 67% de pulo e 7 s de media)
- O QUADRO 0 E A CAPA: fundo amarelo da marca (#FFD23F) ou claro, texto enorme em tinta escura (#0B1F17), a pergunta ou o numero forte do video (ex.: "QUEM CAI?", "58%"), legivel em miniatura. Nada de fundo verde liso nem texto pequeno na abertura.
- Primeiro segundo: a promessa do video (pergunta, numero chocante, polemica). Nada de data/rodada/kicker antes do gancho.
- Uma ideia nova a cada 3 a 5 s; numero sempre maior que o texto em volta.

## Publicacao (vidIQ)
- TikTok platformAccountId `_000rorjxIN9pVOLGGQU4Z2D9S2mCDjl2oQP`: privacyLevel PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true, isAiGenerated true (escolhas do Thiago em 2026-12-01).
- Instagram platformAccountId `29665312323105414`.
- Horario: 18:00 America/Sao_Paulo. So publicar depois do OK do Thiago no chat para aquele video.

## Analise
- `analise/desempenho.csv` (uma linha por video) e `analise/aprendizados.md`, atualizados toda segunda.
