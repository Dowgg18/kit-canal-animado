# Kit Canal Animado: instruções para o Claude

Este repositório é um estúdio de shorts animados (2D ou 3D) de qualquer nicho. O dono fala com você em linguagem comum; você roda o pipeline, mostra o resultado e grava o que aprendeu.

## Primeira coisa em toda sessão

1. **Não existe `canal.json`?** O canal ainda não foi configurado e o dono provavelmente acabou de baixar o kit. Seja qual for a primeira mensagem ("oi", "como funciona?", "faz um vídeo"), rode a skill **`configurar-canal`** começando pelas boas-vindas (Passo 0): explique o kit em poucas linhas, mostre o caminho e só então pergunte.
2. **Existe?** Leia o `canal.json` e o `REGRAS.md` inteiros antes de escrever qualquer roteiro.

## Qual skill usar

| O dono diz algo como | Skill |
|---|---|
| "quero começar meu canal", "configurar", "mudar os personagens", "trocar para 3D" | `configurar-canal` |
| "faz um vídeo", "episódio novo", "faz 3 vídeos pra semana", "um sobre X" | `criar-episodio` |
| "tá pronto?", "revisa", "tem quadro bugado?", "monta a pasta", "que horas posto?" | `revisar-e-entregar` |

## Regras de trabalho

- **Fale no idioma do canal** (`canal.json` → `idioma`; padrão português do Brasil), com palavras simples. O dono pode não ser programador: explique o que ele precisa decidir e esconda o resto.
- **Referências em imagem:** o dono pode colar imagens no chat ou pôr em `referencias/`. Olhe todas antes de criar personagem, cenário ou roteiro, e guarde as do chat na pasta.
- **Mostre antes de gastar tempo.** A folha do elenco e o roteiro são aprovados antes do render. Prévia antes do render 3D completo.
- **Toda reclamação ou elogio do dono vira regra.** Ao fim da conversa (ou na hora), acrescente uma linha em `REGRAS.md`, na seção "Regras do meu canal", no formato `- AAAA-MM-DD: regra. Por quê: motivo.`. Antes de gravar, confira se ela já não existe.
- **Bug com conserto novo** (algo que quebrou e você descobriu como arrumar) vai para a tabela de bugs da skill `revisar-e-entregar`.
- **Nunca publique, faça login ou digite senha** em rede social. Quem posta é o dono.
- **Pergunte antes** de instalar programa ou pacote, de baixar arquivo e de usar serviço pago (voz paga, imagem gerada por IA).
- **Um Blender por vez.** Dois renders ao mesmo tempo estouram a memória da placa.
- **Não apague** `postar/` nem vídeos prontos sem o dono pedir.

## Onde fica cada coisa

| Pasta | O que tem |
|---|---|
| `canal.json` | O canal: nicho, estilo (2d/3d), personagens, vozes, cenários, cores |
| `REGRAS.md` | Regras do método + regras aprendidas com o dono |
| `guias/METODO.md` | O método completo: formatos, gancho, ritmo, direção, números |
| `referencias/` | Imagens que o dono mandou: personagens, vídeos para copiar, lugares, cores. Leia antes de criar personagem, cenário ou roteiro |
| `roteiros/` | `roteiro_<id>.md` (texto para o dono ler) e `episodios/<id>.json` (o que o pipeline lê) |
| `scripts/` | Python: falas, sons, render 3D, revisão, entrega, checagem da máquina |
| `src/` | Remotion: personagens e cenários 2D, legendas, montagem, thumb, folha do elenco |
| `blender/` | 3D: `kit3d.py` (personagem, cenários, câmera) e `renderizar_tomada.py` |
| `public/` | Arquivos que o vídeo usa: sons, músicas, imagens; `public/ep/` é gerado |
| `saida/` | Tudo que é gerado (vídeos, prévias, revisões). Pode apagar e refazer |
| `postar/epN/` | Pasta final de cada episódio: vídeo, 2 thumbs e `texto.txt` |
