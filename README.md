<div align="center">

# 🎬 Kit Canal Animado

**Seu estúdio de shorts animados, dirigido pelo Claude.**
Você diz o tema. Ele faz roteiro, vozes, animação, legenda, capa e revisão.

<img src="docs/quadros.jpg" alt="Quadros de um episódio feito com o kit" width="100%">

*Episódio de exemplo: "E se você guardasse 5 reais por dia?", feito do zero pelo kit*

</div>

---

## O que é

Um kit para montar um canal de **shorts animados de qualquer tema** (finanças, receitas, ciência, futebol, o que você quiser) para YouTube Shorts, TikTok e Reels, **sem saber editar nem programar**.

Você baixa o kit, abre no [Claude Code](https://claude.com/claude-code) e diz **"quero começar meu canal"**. O Claude te entrevista, cria seus personagens com você e, daí em diante, cada vídeo é só um pedido: *"faz um vídeo sobre X"*.

Por trás, ele segue um método que veio de um canal animado de verdade: formatos que já viralizaram, gancho no primeiro segundo, ritmo rápido e revisão quadro a quadro antes de entregar.

## Escolha o estilo

| 2D: desenho | 3D: estilo brinquedo |
|---|---|
| <img src="docs/elenco-2d.jpg" alt="Elenco 2D"> | <img src="docs/elenco-3d.jpg" alt="Elenco 3D"> |
| Roda em **qualquer computador**. Um vídeo fica pronto em minutos. | Mais impacto. Precisa do **Blender** e de uma **placa de vídeo boa**. |

Os personagens e os roteiros são os mesmos nos dois: dá para começar no 2D e trocar depois.

## Começar em 3 passos

**1. Instale os programas** (uma vez só): o [Claude Code](https://claude.ai/download) (conta Pro ou Max), o [Python](https://www.python.org/downloads/), o [Node.js](https://nodejs.org/), o [ffmpeg](https://ffmpeg.org/download.html) e o [Git](https://git-scm.com/downloads). Para 3D, também o [Blender](https://www.blender.org/download/). No Windows, dá para instalar quase tudo de uma vez:

```powershell
winget install Python.Python.3.12 OpenJS.NodeJS.LTS Gyan.FFmpeg Git.Git
```

**2. Baixe o kit:**

```powershell
git clone https://github.com/Dowgg18/kit-canal-animado.git
```

**3. Abra a pasta `kit-canal-animado` no Claude Code e escreva:**

> quero começar meu canal

Pronto. O Claude explica o resto e confere se falta alguma coisa no seu computador.

📖 Passo a passo detalhado, para quem nunca usou nada disso: **[guias/COMO-USAR.md](guias/COMO-USAR.md)**

## O que o Claude vai te perguntar

| Etapa | Pergunta |
|---|---|
| 1 | Nenhuma: confere o computador e pede licença para instalar o que faltar |
| 2 | Sobre o que é o canal, para quem, e quais vídeos você queria copiar |
| 3 | 2D ou 3D (ele recomenda pelo seu PC) |
| 4 | Os personagens: papel, visual e voz (você ouve as amostras) |
| 5 | Os cenários e as cores |
| 6 | Qual dos 3 temas sugeridos vira o primeiro vídeo |

💡 **Tem referências?** Jogue na pasta `referencias/` (ou cole no chat) desenhos ou fotos de como imagina os personagens, prints de vídeos que você queria fazer igual, cores e lugares. O Claude olha tudo e transforma no seu canal.

Não sabe responder alguma pergunta? Diga **"você decide"**.

## Depois de configurado

| Você diz | O Claude faz |
|---|---|
| *"faz um vídeo sobre X"* | pesquisa o formato, escreve o roteiro (você aprova), gera as vozes, anima, monta e revisa |
| *"faz 3 vídeos pra semana"* | produz em sequência e numera na ordem de postar |
| *"tá pronto?"* | entrega em `postar/epN/`: o vídeo, 2 capas e o texto com título, descrição e hashtags |
| *"que horas posto?"* | os horários que mais renderam em cada rede |
| *"o vídeo foi mal, por quê?"* | lê os seus números e muda o que precisa |
| *"não gostei de X"* | conserta e grava como regra do canal, para nunca mais repetir |

<div align="center">
<img src="docs/demo.gif" alt="Começo do episódio de exemplo" width="260">
&nbsp;&nbsp;&nbsp;
<img src="docs/revisao.jpg" alt="Folha de revisão" width="420">

*À esquerda, o começo do vídeo. À direita, a folha de revisão: 4 quadros por cena, conferidos antes de entregar.*
</div>

## Testar sem configurar nada

O kit já vem com um canal de exemplo (finanças para adolescentes). Para gerar o vídeo das imagens acima:

```powershell
pip install -r requirements.txt
npm install
python scripts/preparar_episodio.py roteiros/episodios/exemplo-5-reais.json
npm run montar -- public/ep/exemplo-5-reais/plano.json
```

O vídeo sai em `saida/exemplo-5-reais.mp4`.

## Como funciona por dentro

```
você ─ pede ─▶ Claude Code ─ lê ─▶ skills + REGRAS.md + canal.json + referencias/
                     │
                     ▼
   roteiro ─▶ tomadas (JSON) ─▶ vozes (edge-tts) ─▶ 2D: Remotion
                                                  3D: Blender ─▶ Remotion
                     │
                     ▼
   revisão de 4 quadros por tomada ─▶ postar/epN/ ─▶ você posta
```

| Pasta | O que tem |
|---|---|
| `.claude/skills/` | O "manual do estúdio" que o Claude segue: `configurar-canal`, `criar-episodio`, `revisar-e-entregar` |
| `REGRAS.md` | As regras do método e, embaixo, as regras do **seu** canal, que crescem a cada vídeo |
| `guias/` | [COMO-USAR.md](guias/COMO-USAR.md) (passo a passo) e [METODO.md](guias/METODO.md) (formatos, gancho, ritmo, números) |
| `referencias/` | Suas imagens de referência (ficam fora do git) |
| `canal.json` | O seu canal, criado na configuração. `canal.exemplo.json` é o modelo |
| `roteiros/` | Roteiros em texto e as tomadas de cada episódio |
| `src/` | Remotion: personagens e cenários 2D, legendas, montagem, capas |
| `blender/` | 3D: personagens, cenários, câmera e render |
| `scripts/` | Python: vozes, sons, render 3D, revisão, entrega |
| `saida/`, `postar/` | O que é gerado (fora do git) |

## Avisos

- **Quem posta é você.** O Claude não faz login nem publica nada em rede social.
- **Vozes:** o padrão é o edge-tts (vozes da Microsoft, grátis). Leia os termos antes de monetizar. Para vozes melhores, dá para trocar por um serviço pago.
- **Direitos:** use personagens, músicas e imagens próprios ou livres (CC0). Personagem famoso derruba o vídeo por direito autoral; o Claude cria uma versão original.
- **Conteúdo sintético:** cada rede tem regra própria para voz gerada por IA. Confira a política da plataforma.

## Licença

[MIT](LICENSE). Use, modifique e compartilhe.
