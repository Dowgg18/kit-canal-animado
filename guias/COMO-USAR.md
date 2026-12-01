# Como usar, passo a passo

Para quem nunca mexeu com Claude Code nem com edição de vídeo. Na primeira vez são uns 30 minutos; depois, cada vídeo é só um pedido.

## 1. Instalar os programas (uma vez só)

| Programa | Para quê | Onde baixar |
|---|---|---|
| **Claude Code** | o "diretor" que faz tudo | [claude.ai/download](https://claude.ai/download): instale o app do Claude, entre com uma conta **Pro ou Max** e use a aba **Code** |
| **Python** | vozes, sons, revisão | [python.org](https://www.python.org/downloads/). No Windows, marque **"Add Python to PATH"** |
| **Node.js** | monta o vídeo | [nodejs.org](https://nodejs.org/), versão LTS |
| **ffmpeg** | corta e junta áudio e vídeo | [ffmpeg.org](https://ffmpeg.org/download.html) |
| **Git** | baixa e atualiza o kit | [git-scm.com](https://git-scm.com/downloads) |
| **Blender** (só para 3D) | anima os personagens 3D | [blender.org](https://www.blender.org/download/). Precisa de placa de vídeo boa |

**No Windows, dá para instalar tudo de uma vez** no PowerShell:

```powershell
winget install Python.Python.3.12 OpenJS.NodeJS.LTS Gyan.FFmpeg Git.Git
```

Feche e abra o PowerShell depois de instalar. Não sabe se já tem algum? Tudo bem: no passo 4, o Claude confere e ajuda a instalar o que faltar.

## 2. Baixar o kit

```powershell
git clone https://github.com/Dowgg18/kit-canal-animado.git
```

Sem Git: na página do repositório, clique em **Code → Download ZIP** e descompacte.

## 3. Separar referências (opcional, mas ajuda muito)

Jogue na pasta `referencias/` do kit:
- desenho (pode ser rabisco no papel, fotografado), foto ou print de como você imagina os personagens;
- prints ou links (num `links.txt`) de shorts que você queria fazer igual;
- prints de lugares ou cores que você curte.

## 4. Configurar o canal

1. Abra o Claude, vá na aba **Code** e escolha a pasta `kit-canal-animado`.
2. Escreva: **quero começar meu canal**.

O Claude explica tudo e faz as perguntas, uma rodada por vez:

| Etapa | O que ele pergunta |
|---|---|
| 1 | Nada: confere o seu computador e pede licença para instalar o que faltar |
| 2 | Sobre o que é o canal, para quem, e quais vídeos você queria copiar. Ele pesquisa formatos que já viralizaram no seu tema |
| 3 | 2D ou 3D (mostra os dois e recomenda pelo seu PC) |
| 4 | Os personagens: quantos, o papel de cada um, como você imagina, e a voz (gera amostras para você ouvir) |
| 5 | Os cenários e as cores |
| 6 | Mostra a folha com todos os personagens e te dá 3 ideias para o primeiro vídeo |

Não sabe responder? Diga **"você decide"**: ele escolhe a melhor opção e segue.

## 5. Fazer vídeos

Peça do jeito que falaria com uma pessoa:
- *"faz um vídeo sobre X"*
- *"faz 3 vídeos pra semana"*
- *"me dá ideias de vídeo"*

Ele mostra o roteiro antes de produzir: aprove ou peça mudança. Depois anima, monta, revisa quadro a quadro e entrega na pasta `postar/ep1/`:
- o vídeo pronto;
- 2 capas (vertical e horizontal);
- `texto.txt` com título, descrição e hashtags.

## 6. Postar (é você que posta)

- **Agende** pelo YouTube Studio, pelo TikTok Studio (no computador) e pelo Meta Business Suite: rendeu mais que postar na hora pelo celular.
- **2 a 3 vídeos por dia.** YouTube e Instagram entre 16h e 19h; TikTok entre 18h30 e 22h30.
- Dúvida? Pergunte *"que horas posto?"*.

## 7. Melhorar com os números

1 ou 2 dias depois, abra o YouTube Studio → o vídeo → **Análise → Engajamento** e veja o **"ficou para assistir"**. Passe para o Claude junto com as views das 3 redes.

| Ficou para assistir | Quer dizer |
|---|---|
| 84% ou mais | O formato funciona: repita |
| 74% a 79% | Morno: teste um gancho mais forte |
| Abaixo de 70% | Troque o tema ou o primeiro segundo |

**Reclame e elogie à vontade.** Tudo o que você disser vira regra do canal (`REGRAS.md`), e os próximos vídeos já saem melhores.

## Atualizar o kit

Dentro da pasta do kit:

```powershell
git pull
```

## Deu problema?

Conte para o Claude o que aconteceu, do seu jeito ("o vídeo saiu sem som", "o personagem ficou cortado"). Ele investiga e conserta.
