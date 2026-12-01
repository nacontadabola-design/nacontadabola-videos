# Playbook: Na Conta da Bola

Canal de futebol brasileiro em numeros (quiz, curiosidades, dados, estatisticas, analises).
TikTok @nacontadabola_ · Instagram @nacontadabola · Kwai @nacontadabola (Kwai: o Thiago posta manual).

## Regras de conteudo
- Sem trechos de jogos, transmissoes, fotos de jogadores, escudos ou musica comercial. So motion graphics, dados e trilha sintetizada.
- Todo numero com fonte publicada e conferida (citar a fonte na tela e na legenda quando for o centro do video).
- Video vertical 1080x1920, 30 fps, entre 61 e 75 s. Uma ideia por cena, texto parado 2 s ou mais. Pergunta final pedindo comentario.
- Sem travessao nem emoji no texto do video.

## Identidade dos clubes (desde 2026-12-02)
- Nunca usar escudos nem fotos de jogadores. Cada clube aparece com o SELO de sigla + cores (`kit/projeto-modelo/scenes/05_clubes.js`: `makeClub(root, 'Grêmio', {size})`, `clubInfo(nome)`), ao lado do nome sempre que um time for citado (tabelas, cartões, comparações).
- Use as cores do clube em barras, faixas e destaques ligados a ele (ex.: barra de porcentagem na cor do time).
- Jogadores: nome em texto + numeros da temporada em grafico, nunca foto.
- Clube fora da tabela do arquivo: acrescente sigla e cores conferidas antes de usar.

## Como produzir (skill video-motion)
1. Rode `node <SKILL>/template/tools/setup.mjs` (uma vez por sessao).
2. Copie `kit/video-marca` para `<trabalho>/.claude/video-marca` e crie o projeto com `new_project.py <pasta> --name <slug> --duration <s> --bpm 120 --blank` a partir de `<trabalho>`.
3. Copie `kit/projeto-modelo/scenes/05_clubes.js` para o projeto e inclua no index.html antes das cenas. Use `kit/projeto-modelo` (scenes/10_quemcai.js, roteiro.yaml, audio/make_audio.py) como molde de estilo: cartoes, contagem de numeros, fundos escuro/marca/claro, final com icone e @.
4. fps 30, render com `--workers 2 --sub 2` (a maquina tem 2 CPUs).
5. Copie o MP4 para `videos/AAAA-MM-DD-<slug>.mp4`, commit e push na branch main.
6. URL publica: https://raw.githubusercontent.com/nacontadabola-design/nacontadabola-videos/main/videos/<arquivo>.mp4 -> vidiq_video_upload(url) -> uploadId.

## Publicacao (vidIQ)
- TikTok platformAccountId `_000rorjxIN9pVOLGGQU4Z2D9S2mCDjl2oQP`: privacyLevel PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true, isAiGenerated true (escolhas do Thiago em 2026-12-01).
- Instagram platformAccountId `29665312323105414`.
- Horario: 18:00 America/Sao_Paulo. So publicar depois do OK do Thiago no chat para aquele video.

## Analise
- `analise/desempenho.csv` (uma linha por video) e `analise/aprendizados.md`, atualizados toda segunda.
