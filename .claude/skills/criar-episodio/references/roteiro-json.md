# O JSON do episódio (`roteiros/episodios/<id>.json`)

É o que o pipeline lê. O mesmo arquivo serve para 2D e 3D. Exemplo completo: `roteiros/episodios/exemplo-5-reais.json`.

## Topo

```json
{
  "id": "pix-errado",
  "titulo": "Mandou o Pix pra pessoa errada? NÃO faça isso!",
  "titulo_capa": "PIX ERRADO",
  "descricao": "Uma frase de gancho. Marca aquele amigo que vive fazendo isso.",
  "hashtags": ["dinheiro", "pix", "shorts"],
  "postar_em": "terça 18h30",
  "formato": "não faça X → faça Y",
  "referencia": "link do vídeo copiado, views e data",
  "fatos": [{ "afirmacao": "...", "fonte": "link oficial" }],
  "musica": "musica/tema.mp3",
  "estilo": "2d",
  "thumb": { "tomada": 6, "segundo": 0.8, "linhas": ["MANDOU PIX", "ERRADO?"], "destaque": [1] },
  "ritmo": { "respiro": 0.12, "entre_falas": 0.06 },
  "tomadas": [ ... ]
}
```

| Campo | Para quê |
|---|---|
| `titulo_capa` | Texto grande do quadro 1 (o gancho). Curto e afirmativo |
| `postar_em` | Vai para o `texto.txt` da pasta de entrega |
| `musica` | Opcional. Arquivo em `public/` (fica a 7% do volume, em loop). Só música livre de direitos |
| `estilo` | Opcional. Sobrescreve o do `canal.json` só neste episódio |
| `canal` | Opcional. Outro arquivo de canal (o exemplo usa `canal.exemplo.json`) |
| `thumb` | Tomada e segundo do quadro da capa, as linhas e quais ficam em vermelho |
| `ritmo` | Opcional. Pausas entre falas (segundos) |

## Tomada

```json
{
  "id": 3,
  "cenario": "quarto",
  "camera": "close",
  "foco": "lia",
  "tremor": 0.5,
  "rotulo": "1 SEMANA",
  "personagens": [
    { "quem": "beto", "pos": "esquerda", "para": "centro", "acao": "andar", "expressao": "feliz" },
    { "quem": "lia", "pos": "direita", "acao": "bracos_cruzados", "expressao": "desconfiado", "olhando": "esquerda" }
  ],
  "objetos": [
    { "tipo": "emoji", "valor": "💸", "x": 850, "y": 980, "tamanho": 220, "entra": 0.3, "anim": "voa" },
    { "tipo": "texto", "valor": "R$ 35", "tamanho": 260, "cor": "#9ef07a" },
    { "tipo": "imagem", "valor": "imagens/logo.png", "x": 540, "y": 600, "tamanho": 300 }
  ],
  "na_tela": "descrição livre para quem encena (não aparece no vídeo)",
  "falas": [{ "quem": "lia", "texto": "Isso não paga nem um lanche.", "atraso": 0.0 }],
  "sfx": [{ "som": "boing", "em": "fim", "volume": 0.5 }],
  "minimo": 1.5,
  "minimo_extra": 0.3
}
```

| Campo | Valores | Observação |
|---|---|---|
| `cenario` | nome em `canal.json` → `cenarios`, ou uma base (`quarto`, `rua`, `natureza`, `espaco`, `estudio`, `liso`) | |
| `camera` | `close`, `medio` (padrão), `aberto` | close = rosto e ombros; medio = da cabeça ao joelho |
| `foco` | chave do personagem | Quem a câmera enquadra. Padrão: quem fala |
| `tremor` | 0 a 1 | Câmera tremendo (explosão, susto) |
| `rotulo` | texto | Amarelo no topo. Só nos degraus da escada, no máximo 8 por vídeo |
| `personagens[].pos` / `para` | `esquerda`, `centro`, `direita` ou número | `para` faz o personagem andar até lá durante a tomada |
| `personagens[].acao` | `parado`, `falar`, `apontar`, `comemorar`, `susto`, `pensar`, `tchau`, `bracos_cruzados`, `andar`, `correr` | Sem `acao`: fala quando é a vez dele, senão fica parado olhando quem fala |
| `personagens[].expressao` | `neutro`, `feliz`, `susto`, `bravo`, `triste`, `desconfiado`, `apaixonado` | |
| `personagens[].olhando` | `camera`, `esquerda`, `direita` | |
| `personagens[].escala` / `virado` | número / true | Tamanho relativo; `virado` espelha (2D) |
| `objetos[].anim` | `pop` (padrão), `cai`, `treme`, `cresce`, `voa` | |
| `objetos[].x`, `y` | pixels no quadro 1080 x 1920 | Sem `y`, o objeto vai para o lugar livre do plano: `medio` y 480 (entre o rótulo e o cabelo), `close` y 1340 (peito, abaixo da legenda), `aberto` y 560. Na maioria das vezes, deixe sem `y`. Emoji ao lado do rosto: `x` 850. **Nunca em cima de um rosto** |
| `falas[].atraso` | segundos | Pausa antes da fala (só quando a pausa é a piada) |
| `sfx[].som` | nome de arquivo em `public/sons/` sem `.wav` | Prontos: whoosh, pop, boom, ding, boing, erro, tic, sucesso, suspense, tremor, risadinha |
| `sfx[].em` | segundos ou `"fim"` | `"fim"` = quando a última fala da tomada acaba |
| `minimo` / `minimo_extra` | segundos | Duração mínima; tempo extra depois da fala (reação, piada) |

Tomada sem fala (reação, impacto) é bem-vinda: use `"falas": []` e `"minimo": 1.0`.

## Som novo

Escreva uma função em `scripts/sons.py` (o padrão está lá) ou ponha um `.wav` livre de direitos em `public/sons/` e use pelo nome.
