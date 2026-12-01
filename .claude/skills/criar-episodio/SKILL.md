---
name: criar-episodio
description: Produz um episódio de short animado deste canal, do tema ao MP4 montado, no estilo do canal.json (2D no Remotion ou 3D no Blender). Cobre pesquisa de formato viral, roteiro, JSON das tomadas, vozes, encenação, prévia, render, montagem e thumbnail, e também a produção em lote (vários episódios seguidos). Use quando o dono pedir "faz um vídeo", "episódio novo", "faz um ep sobre X", "faz 3 vídeos pra semana", "não faça X", "E se...?", "como construir X", ou qualquer etapa de um episódio (roteiro, vozes, render, montagem, thumb).
---

# Criar um episódio

Antes de tudo, leia `canal.json` e `REGRAS.md` inteiros. Se não existir `canal.json`, pare e rode a skill `configurar-canal`.

Todos os comandos rodam na raiz do repositório. Use o `id` do episódio em minúsculas com hífen (ex.: `pix-errado`).

## O caminho

| # | Etapa | Comando ou arquivo | O dono aprova? |
|---|---|---|---|
| 1 | Tema e formato de referência | pesquisa na web | sim: escolhe o tema |
| 2 | Roteiro em texto | `roteiros/roteiro_<id>.md` | sim, antes de produzir |
| 3 | JSON das tomadas | `roteiros/episodios/<id>.json` ([references/roteiro-json.md](references/roteiro-json.md)) | não |
| 4 | Vozes e tempos | `python scripts/preparar_episodio.py roteiros/episodios/<id>.json` | não |
| 5 | Encenação | 2D: o JSON já basta ([references/2d.md](references/2d.md)); 3D: prévia + `blender/encenacao_<id>.py` se precisar ([references/3d.md](references/3d.md)) | não |
| 6 | Render (só 3D) | `python scripts/renderizar_3d.py public/ep/<id>/plano.json` | não |
| 7 | Montagem | `npm run montar -- public/ep/<id>/plano.json` | não |
| 8 | Thumb | `npm run thumb -- public/ep/<id>/plano.json` | não |
| 9 | Revisão e entrega | skill `revisar-e-entregar` | sim: assiste o vídeo |

## 1. Tema e formato

- **Olhe `referencias/` primeiro.** Se o dono mandou print ou link de um vídeo para este episódio (no chat ou na pasta), ele é o ponto de partida: decomponha esse vídeo. Imagem de um objeto ou lugar do episódio (o bolo, a piscina, a sala) serve de guia para o prop e o cenário.
- **Parta de um vídeo que já viralizou** no formato escolhido para o canal (`guias/METODO.md`, "Formatos que funcionam"). Pesquise na web, anote o link, as views e a data, e decomponha o vídeo beat a beat: gancho, escada, virada, fim. **Copie a estrutura, nunca as falas.**
- **O tema é desejo ou absurdo do público** do `canal.json`. Prefira temas que usem os cenários que já existem: cenário novo custa caro.
- Proponha 3 temas, cada um com o gancho em uma frase afirmativa, e deixe o dono escolher.

## 2. Roteiro em texto (`roteiros/roteiro_<id>.md`)

Para o dono ler e aprovar:
- **Cabeçalho:** título, formato e vídeo de referência (link, views), duração estimada.
- **A escada em 1 linha** (ex.: "1 semana → 1 mês → 1 ano → 10 anos → virada").
- **Fatos com fonte** (quando o vídeo afirma algo checável).
- **Tabela** `| # | Quem | Fala | Rótulo | Na tela |`, uma linha por tomada. "Na tela" descreve plano, ação e objeto o bastante para encenar sem perguntar. Em toda ação: `preparação / AÇÃO em close / reação`.

Regras de texto (detalhe em `guias/METODO.md`):
- **Gancho afirmativo** no quadro 1, com a imagem mais forte. Nada de "oi".
- **Falas de até 12 palavras**, uma ideia por tomada, segunda pessoa ("você"), números concretos.
- **O espectador pergunta, o especialista responde seco**, o azarado se dá mal.
- **6 a 8 degraus**, rótulo amarelo só nos degraus, virada perto do fim, **loop** (última fala emenda na primeira).
- **Duração-alvo** de 60 a 85 s (~200 a 270 palavras), a não ser que o dono tenha outra regra.

**Mostre o roteiro ao dono e espere o "ok"** antes da etapa 3. No modo lote (abaixo), siga sem esperar e deixe tudo para ele revisar depois.

## 3. JSON das tomadas

Formato completo em [references/roteiro-json.md](references/roteiro-json.md). O exemplo pronto é `roteiros/episodios/exemplo-5-reais.json`. Em cada tomada:
- `personagens` com `pos`, `acao` e `expressao` que **mostrem** o que a fala conta;
- `camera`: `close` em reação e piada, `medio` no padrão, `aberto` só para escala (no máximo 1 s);
- `objetos` (emoji, texto, imagem) para tudo que precisa aparecer e não é personagem: dinheiro, celular, comida, números;
- `sfx` no instante da ação (`"em": "fim"` = quando a fala acaba).

## 4. Vozes e tempos

```
python scripts/preparar_episodio.py roteiros/episodios/<id>.json
```
Confira a saída: **palavras/s entre 3,0 e 3,4**, nenhum aviso de fala longa e a duração total. Fora do alvo, corte palavras (melhor) ou acelere as vozes no `canal.json` (no máximo `+30%`). Rode de novo sempre que mudar uma fala.

## 5 a 8. Encenar, renderizar, montar, thumb

**2D:**
```
npm run montar -- public/ep/<id>/plano.json --rascunho     (meia resolução, em segundos: confira ritmo)
npm run montar -- public/ep/<id>/plano.json                (final: saida/<id>.mp4)
npm run thumb -- public/ep/<id>/plano.json
```
**3D:**
```
python scripts/renderizar_3d.py public/ep/<id>/plano.json --previa     (3 quadros por tomada, rápido)
python scripts/renderizar_3d.py public/ep/<id>/plano.json              (render final, em segundo plano)
npm run montar -- public/ep/<id>/plano.json
npm run thumb -- public/ep/<id>/plano.json
```
- No 3D, **olhe as prévias** (`saida/ep/<id>/previa/`) antes do render completo: rosto cortado, personagem atravessando objeto, câmera dentro de parede.
- O render 3D demora: rode em segundo plano e avise o dono do tempo estimado (o `render.log` mostra os segundos por tomada).
- Só **um Blender por vez**.
- Mudou uma tomada? Renderize só ela: `renderizar_3d.py <plano> 3,7`.
- Campo `thumb` no JSON: a tomada com a imagem mais forte e 2 ou 3 linhas curtas, com 1 em vermelho (`destaque`).

Depois, siga a skill `revisar-e-entregar`.

## Modo lote (vários episódios seguidos)

Quando o dono pede N vídeos ou deixa o PC trabalhando:
1. Escolha os N temas de uma vez e priorize os que reaproveitam cenários. Escreva todos os roteiros e JSONs no começo.
2. Trabalhe em esteira: enquanto o Blender renderiza o episódio N em segundo plano, escreva a encenação do N+1. No 2D, que é rápido, faça um por vez até o fim.
3. Numere as pastas na ordem de postagem (`postar/ep4`, `ep5`...) e sugira o dia no `texto.txt` (campo `postar_em` do JSON).
4. No fim, mande ao dono a lista de pastas, o que foi conferido e o que ficou pendente. Grave em `REGRAS.md` o que aprendeu.

## Quando o dono reclama

Reclamação é dado. Conserte a tomada, refaça só o necessário e **grave a regra** em `REGRAS.md` ("Regras do meu canal") com a data e o porquê. Se a reclamação mostra um defeito do kit (ex.: a câmera sempre corta a cabeça no close), conserte o código do kit e não só o episódio.
