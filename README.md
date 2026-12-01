# Kit Canal Animado

Monte um canal de **shorts animados de qualquer nicho**, em **2D ou 3D**, dirigido pelo [Claude Code](https://claude.com/claude-code). Você clona o repositório, abre a pasta no Claude e diz *"quero começar meu canal"*. O Claude pergunta o tema, o público, os personagens, o estilo e as vozes, e daí em diante produz os episódios do mesmo jeito que um canal real de animação produz: roteiro com formato viral, vozes, encenação, montagem com legenda, capa e revisão quadro a quadro.

| 2D: roda em qualquer computador | 3D: Blender, precisa de placa de vídeo boa |
|---|---|
| Personagens desenhados, episódio pronto em minutos | Personagens estilo brinquedo, de 30 s a minutos por tomada |

Os dois usam o mesmo roteiro e os mesmos personagens: dá para começar no 2D e trocar depois.

## O que você precisa

- **[Claude Code](https://claude.com/claude-code)**: aplicativo para desktop ou terminal, com uma conta Claude.
- **[Python 3.10+](https://www.python.org/downloads/)**, **[Node.js 18+](https://nodejs.org/)** e **[ffmpeg](https://ffmpeg.org/download.html)**.
- **Só para 3D:** [Blender 4.2+](https://www.blender.org/download/) e, de preferência, uma placa NVIDIA.

Não sabe se tem? O Claude confere para você no primeiro passo.

## Começar

```
git clone https://github.com/Dowgg18/kit-canal-animado.git
cd kit-canal-animado
```

Abra a pasta no Claude Code e escreva:

> quero começar meu canal

O Claude vai:
1. conferir o computador e instalar o que faltar (pedindo licença antes);
2. pedir suas referências em imagem (se tiver): desenho ou foto dos personagens, prints de vídeos que você quer copiar, lugares e cores;
3. perguntar o nicho e o público, e pesquisar formatos que já viralizaram nesse nicho;
4. ajudar a escolher entre 2D e 3D;
5. criar 2 ou 3 personagens com você (visual, papel e voz) e mostrar uma folha do elenco para aprovar;
6. propor temas para o primeiro episódio.

**Dica:** antes de começar, jogue na pasta `referencias/` tudo o que inspira você (prints, desenhos, fotos). Também dá para colar a imagem direto no chat.

Depois é só pedir: *"faz um vídeo sobre X"*, *"faz 3 vídeos pra semana"*, *"tá pronto?"*, *"que horas posto?"*.

## Testar sem configurar nada

Já vem um canal de exemplo (finanças para adolescentes) com um episódio de 26 s:

```
pip install -r requirements.txt
npm install
python scripts/preparar_episodio.py roteiros/episodios/exemplo-5-reais.json
npm run montar -- public/ep/exemplo-5-reais/plano.json
```
O vídeo sai em `saida/exemplo-5-reais.mp4`.

## Como funciona

```
você ─ pede ─▶ Claude Code ─ lê ─▶ skills + REGRAS.md + canal.json
                     │
                     ▼
   roteiro (.md) ─▶ JSON das tomadas ─▶ vozes (edge-tts) ─▶ 2D: Remotion
                                                           3D: Blender ─▶ Remotion
                     │
                     ▼
   revisão de 4 quadros por tomada ─▶ postar/epN/ (vídeo, 2 capas, texto.txt) ─▶ você posta
```

- **Skills** (`.claude/skills/`): o "manual do estúdio" que o Claude segue. `configurar-canal`, `criar-episodio` e `revisar-e-entregar`.
- **`REGRAS.md`**: as regras do método e, embaixo, as regras do **seu** canal. Toda vez que você reclamar ou elogiar algo, o Claude grava uma regra nova. É por isso que o canal melhora a cada vídeo.
- **`guias/METODO.md`**: o método completo (formatos, gancho, ritmo, direção, números), para você ler.

## Estrutura

| Pasta | O que tem |
|---|---|
| `canal.json` | Seu canal (criado na configuração). `canal.exemplo.json` é o modelo |
| `referencias/` | Suas imagens de referência (fica fora do git) |
| `roteiros/` | Roteiros em texto e os JSONs dos episódios |
| `src/` | Remotion: personagens e cenários 2D, legenda, montagem, capas |
| `blender/` | 3D: personagem, cenários, câmera e render de cada tomada |
| `scripts/` | Python: vozes, sons, render 3D, revisão, entrega |
| `public/` | Sons, músicas e imagens que os vídeos usam |
| `saida/`, `postar/` | O que é gerado (fora do git) |

## Avisos

- **Quem posta é você.** O Claude não faz login nem publica em rede social.
- **Vozes:** o padrão é o edge-tts (vozes da Microsoft, grátis). Leia os termos antes de monetizar; para vozes melhores, dá para trocar por um serviço pago.
- **Direitos:** use personagens, músicas e imagens próprios ou livres (CC0). Personagem famoso derruba o vídeo por direito autoral.
- **Rótulo de IA:** cada rede tem sua regra para conteúdo sintético (voz gerada, por exemplo). Confira a política da plataforma.

## Licença

MIT. Use, modifique e compartilhe.
