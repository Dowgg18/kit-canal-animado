---
name: configurar-canal
description: Configura um canal novo de shorts animados neste kit. Instala o que falta, entrevista o dono (nicho, público, formatos, estilo 2D ou 3D, personagens, vozes, cenários), lê as referências em imagem que ele mandar (desenhos, prints de vídeos, fotos de lugares), escreve o canal.json, gera a folha do elenco para aprovação e prepara o primeiro episódio. Use quando não existir canal.json, ou quando o dono disser "quero começar meu canal", "configurar o canal", "mudar os personagens", "trocar a voz", "trocar para 3D/2D" ou "novo personagem".
---

# Configurar o canal

O objetivo é sair desta conversa com um `canal.json` aprovado, uma folha do elenco que o dono gostou e o tema do primeiro episódio escolhido. Converse como um diretor de criação: proponha, mostre e deixe o dono escolher. Não despeje perguntas técnicas.

Use a ferramenta de perguntas (AskUserQuestion) quando houver opções claras, com a sua recomendação em primeiro. Quando a resposta for livre (o nicho, o nome), pergunte em texto.

## Passo 0. Boas-vindas (sempre, antes de qualquer pergunta)

O dono pode nunca ter usado o Claude Code nem ter feito vídeo. Antes de perguntar qualquer coisa, explique o kit em poucas linhas e mostre o caminho. Mande algo assim, com as suas palavras e no idioma dele:

> **Bem-vindo ao seu estúdio de animação!** 🎬
>
> Aqui você não precisa saber editar nem programar. Você me diz o que quer e eu faço: roteiro, vozes, animação, legenda, capa e revisão. Você aprova e posta.
>
> **Como vai ser (uns 20 a 30 minutos, uma vez só):**
> 1. Confiro se o seu computador tem tudo o que precisa.
> 2. Você me conta sobre o que é o canal e para quem.
> 3. Escolhemos o estilo: 2D (desenho, roda em qualquer PC) ou 3D (estilo brinquedo, precisa de placa de vídeo).
> 4. Criamos 2 ou 3 personagens: visual, jeito e voz. Te mostro todos juntos para você aprovar.
> 5. Escolhemos os cenários e as cores.
> 6. Te dou 3 ideias para o primeiro vídeo.
>
> **Depois disso**, é só pedir "faz um vídeo sobre X". Toda vez que você reclamar ou elogiar algo, eu anoto como regra do canal, e os próximos vídeos já saem melhores.
>
> **Tem referências?** Desenho ou foto de como imagina os personagens, prints de vídeos que você queria fazer igual, cores e lugares que curte: cola aqui no chat ou joga na pasta `referencias/`. Não tem? Tudo bem, eu proponho.
>
> Bora? Primeiro vou dar uma olhada no seu computador.

Mostre também como fica um vídeo pronto: abra `docs/quadros.jpg` (quadros do episódio de exemplo) e, se ele quiser ver o vídeo, rode o exemplo do README.

Durante a configuração, diga em que etapa está ("Etapa 3 de 6: estilo") e faça **uma rodada de perguntas por vez**. Nunca mande uma lista de 10 perguntas de uma vez.

## Roteiro das perguntas

| Etapa | Pergunta | Como perguntar |
|---|---|---|
| 2 | Sobre o que é o canal? | Texto livre, com exemplos: curiosidades, finanças, receitas, futebol, saúde, história, "E se...?" |
| 2 | Para quem? | Opções: "13 a 17 anos (Recomendado)", "18 a 24", "adultos", "crianças" |
| 2 | Tem vídeos que você queria copiar? | Texto: links ou prints. Depois, traga você 3 ou 4 formatos que viralizaram no nicho e deixe ele escolher (opções, multiSelect) |
| 3 | 2D ou 3D? | Opções, com a recomendação da máquina em primeiro. Abra `docs/elenco-2d.jpg` e `docs/elenco-3d.jpg` para ele ver a diferença |
| 4 | Quantos personagens e quais papéis? | Proponha você 2 ou 3 papéis para o nicho (especialista, espectador, azarado) e peça o ok |
| 4 | Como você imagina cada um? | Texto ou imagem. Sem ideia, proponha 2 opções de visual por personagem |
| 4 | Gostou das vozes? | Gere as amostras e peça para ele ouvir; opções "aprovada", "mais grave", "mais aguda", "mais rápida" |
| 5 | Onde as histórias acontecem? | Proponha 2 ou 3 cenários do nicho; opções, multiSelect |
| 6 | Qual tema primeiro? | 3 temas com o gancho em uma frase; opções |

Em toda pergunta com opções, deixe ele responder "você decide": nesse caso, escolha a recomendação e siga.

**Referências em imagem.** Uma imagem diz mais que dez perguntas, e você consegue ver imagens: por isso as boas-vindas já pedem referências. Leia tudo o que estiver em `referencias/` (abra cada imagem) antes dos passos 2, 4 e 5. Imagem colada no chat: salve uma cópia em `referencias/` com um nome que diga o que é (ex.: `personagem-lia.png`, `video-gancho-zack.png`), para as próximas sessões também verem. Referência é opcional: se o dono não tiver nenhuma, siga com as perguntas.

## Como ler uma referência

| O dono mandou | O que tirar dela | Onde vai |
|---|---|---|
| Desenho, foto ou print de personagem | Cor da pele, do cabelo e da roupa (em hex), estilo do cabelo, formato do corpo, acessórios, a "cara" (sério, bobo, fofo) | `visual` do personagem; o que o kit não tem vira peça nova no código |
| Print ou link de vídeo que ele quer copiar | Gancho do quadro 1, enquadramento (close ou aberto), ritmo de corte, tamanho e cor da legenda, uso de texto na tela | Formato do canal e "Regras do meu canal" no `REGRAS.md` |
| Print de lugar, paleta ou logo | 3 a 5 cores principais, o tipo de lugar | `cenarios` e `cores` do `canal.json` |
| Imagem pronta para usar como fundo | Confira se é dele, CC0 ou gerada com licença comercial; ajuste para 1080 x 1920 | `public/imagens/` + cenário `"base": "imagem"` |

Depois de ler, **diga ao dono em 2 ou 3 linhas o que você entendeu** de cada referência ("cabelo laranja em topete, camisa verde, cara de bobo; vou usar corpo feijão e altura 0.95") antes de escrever o `canal.json`. Ele corrige ali, e não depois do render.

Referência é inspiração, não cópia: o kit desenha no estilo próprio dele (2D cartoon ou 3D brinquedo). **Personagem famoso** (de desenho, jogo ou outro canal) vira uma versão original "inspirada no papel", com outras cores e outro nome; explique o risco de remoção por direito autoral.

## Passo 1. A máquina

```
python scripts/checar_maquina.py
```

- Se faltar pacote Python ou o `node_modules`, **peça licença** e rode `pip install -r requirements.txt` e `npm install`.
- Se faltar programa (Python, Node, ffmpeg, Blender), explique em uma linha o que é e passe o link oficial (python.org, nodejs.org, ffmpeg.org, blender.org). No Windows, ofereça o `winget install` correspondente, mas só rode com o "sim" do dono.
- Guarde a recomendação de estilo (2D ou 3D) para o passo 3.

## Passo 2. Nicho, público e formato

Pergunte, uma rodada por vez:

1. **Sobre o que é o canal?** Exemplos para destravar: curiosidades de ciência, finanças para adolescentes, história, receitas, futebol, saúde, tecnologia, "E se...?", conselhos de relacionamento.
2. **Para quem?** Idade e o que essa pessoa deseja ou teme. Lembre o dono: quem espalha shorts tem de 13 a 24 anos.
3. **Idioma e plataformas** (padrão: português do Brasil; YouTube Shorts, TikTok e Instagram Reels).

Se o dono mandou vídeos de referência, comece por eles: decomponha cada um (gancho, ritmo, enquadramento, texto na tela) e mostre a estrutura em uma linha. Depois **pesquise formatos que já viralizaram no nicho**: busque na web por "<nicho> shorts animação viral", "<nicho> tiktok animated", canais de referência e vídeos com milhões de views. Traga 3 ou 4 formatos com o nome, um exemplo real (link e views) e a estrutura em uma linha. Veja `guias/METODO.md` ("Formatos que funcionam") para os que já são comprovados. Deixe o dono escolher 1 ou 2 formatos principais.

## Passo 3. Estilo: 2D ou 3D

Mostre a diferença em uma frase cada, com a recomendação da máquina:

- **2D (recomendado para começar):** personagens desenhados, render em segundos, roda em qualquer computador. Um episódio inteiro sai em minutos.
- **3D:** personagens de "brinquedo" no Blender, mais impacto visual, mas cada tomada leva de 30 s a vários minutos para renderizar. Pede placa de vídeo boa.

Os dois usam o mesmo roteiro e os mesmos personagens: dá para trocar depois mudando só o `estilo` no `canal.json`.

## Passo 4. Personagens

**Recomende de 2 a 3 personagens**, cada um com um papel claro (é o que dá ritmo ao diálogo):

| Papel | Função | Exemplo |
|---|---|---|
| Narrador ou especialista | explica, seco e calmo | o professor, a médica, o chef |
| Espectador | faz a pergunta que quem assiste está pensando | o aluno, a amiga curiosa |
| Azarado (opcional) | faz tudo errado e se dá mal: o motor da piada | o amigo que gasta tudo, o vizinho |

Antes de propor, pergunte: **"tem algum desenho, print ou foto de como imagina cada personagem?"** Com referência, parta dela (veja "Como ler uma referência"); sem referência, proponha você.

Para cada personagem, defina com o dono:
- **Nome e papel.** Num formato "E se o [nome]...?", troque o nome a cada episódio.
- **Visual** (campos de `visual` no `canal.json`): `pele`, `cabelo` (cor), `estilo_cabelo` (careca, curto, topete, longo, coque, cacheado, bone), `roupa` (camisa), `roupa2` (calça), `corpo` (feijao, quadrado, pera), `acessorio` (nenhum, oculos, bigode, barba, oculos_barba), `olhos` (cor), `altura` (0.85 a 1.15). Proponha cores que contrastem entre si e com os cenários.
- **Voz.** Liste as vozes do idioma com `python -m edge_tts --list-voices` (filtre pelo código, ex.: `pt-BR`). O português do Brasil tem poucas vozes: diferencie pelo `tom` (ex.: `-8Hz` grave, `+14Hz` jovem) e pela `velocidade` (`+15%` a `+25%`). Gere uma amostra de cada para o dono ouvir:
  ```
  python -m edge_tts --voice pt-BR-AntonioNeural --rate=+15% --pitch=-8Hz --text "Uma frase do personagem" --write-media saida/voz-<chave>.mp3
  ```
  Abra a pasta `saida/` para ele ouvir. Voz paga (ElevenLabs, Fish Audio) soa melhor, mas só com o dono pedindo; nunca escreva chave de API em arquivo do repositório.
- **Cor da legenda** (`cor_legenda`): uma por personagem, para quem assiste saber quem fala.

**Personagens próprios.** Se o dono pedir (ou mandar imagem de) um personagem famoso (de desenho, de jogo, de outro canal), explique o risco de remoção por direito autoral e proponha uma versão original "inspirada no papel".

**Visual que o kit ainda não tem** (chapéu de chef, jaleco, orelha de bicho, rabo)? Acrescente no código. No 2D é um caso novo de SVG em `src/2d/Personagem2D.tsx`; no 3D é uma peça nova no `Boneco` de `blender/kit3d.py`. Depois, crie o campo no `visual`.

## Passo 5. Cenários

Os cenários base são: `quarto`, `rua`, `natureza`, `espaco`, `estudio`, `liso` e `imagem` (um fundo seu em `public/imagens/`). Cada um aceita cores: `ceu`, `ceu2`, `chao`, `parede`, `detalhe`.

Pergunte se ele tem **print de algum lugar ou paleta de cores** que combine com o canal; tire as cores dali. Ligue os cenários ao nicho com nomes próprios. Exemplo para culinária:
```json
"cenarios": { "cozinha": { "base": "quarto", "cores": { "parede": "#f4e3c1", "chao": "#c8553d" } } }
```
Se o nicho pede um cenário que não existe (cozinha de verdade, sala de aula, academia), crie uma base nova: copie uma base em `src/2d/Cenario2D.tsx` (2D) ou em `cenario()` de `blender/kit3d.py` (3D) e troque as formas. Comece com 2 ou 3 cenários: o canal ganha mais variando a encenação que os fundos.

## Passo 6. Escrever o canal.json e mostrar a folha

Use `canal.exemplo.json` como modelo. Campos: `nome`, `nicho`, `idioma`, `estilo`, `publico`, `cores` (`titulo`, `destaque`, `rotulo`), `personagens`, `cenarios`.

Gere a folha do elenco e **mostre ao dono** (abra a imagem):
- 2D: `npm run folha` → `saida/folha-personagens.png`
- 3D: `blender -b -P blender/folha_personagens.py` → `saida/folha-personagens-3d.png` (o caminho do Blender sai no `checar_maquina.py`)

Olhe a folha você também antes de mostrar: cabelo cobrindo olho, cores iguais entre dois personagens, roupa sumindo no fundo. Se houve referência, ponha as duas lado a lado (a referência e a folha) e diga o que ficou parecido e o que o estilo do kit mudou. Ajuste até o dono aprovar. **Só siga com o elenco aprovado.**

## Passo 7. Fechar

1. Escreva no topo de `REGRAS.md`, seção "Regras do meu canal", as decisões que valem para sempre (ex.: "- 2026-12-01: o Beto sempre se dá mal no fim. Por quê: é a piada do canal.").
2. Proponha 3 temas para o primeiro episódio, no formato escolhido, e deixe o dono escolher.
3. Siga para a skill `criar-episodio`.

## Mudanças depois (personagem novo, troca de voz, troca de estilo)

Edite o `canal.json`, gere a folha de novo e mostre. Episódios antigos não mudam sozinhos. Se o dono quiser um episódio antigo com o visual novo, rode o `preparar_episodio.py` e a montagem de novo (e, no 3D, o render).
