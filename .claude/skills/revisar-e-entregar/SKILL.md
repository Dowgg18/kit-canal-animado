---
name: revisar-e-entregar
description: Revisa um episódio montado quadro a quadro, conserta o que estiver bugado e monta a pasta de postagem (postar/epN/ com vídeo, thumbs e texto.txt). Também orienta horários de postagem e a leitura dos números depois de postar. Use quando o dono perguntar "tá pronto?", "revisa", "tem quadro bugado?", "monta a pasta", "que horas posto?", "o vídeo foi mal, por quê?" ou depois que a skill criar-episodio terminar a montagem.
---

# Revisar e entregar

Nenhum episódio vai para `postar/` sem passar por aqui. O dono vê quadro a quadro, e um quadro bugado derruba a retenção e a confiança dele no processo.

## 1. Revisão (obrigatória)

```
python scripts/revisar.py public/ep/<id>/plano.json
```
Gera `saida/<id>/revisao/rev-NN.jpg`: 6 tomadas por folha, 4 quadros por tomada (início, 1/3, 2/3, fim), com a fala e o "na tela" ao lado. **Abra e olhe todas as folhas.** Para ver um quadro grande: `ffmpeg -ss <segundo> -i saida/<id>.mp4 -frames:v 1 saida/q.png`.

O que procurar:

| Defeito | Onde olhar |
|---|---|
| A fala conta uma ação que não aparece | Compare a fala com os 4 quadros da tomada |
| Rosto cortado, fora da zona segura (y 460–1100) ou coberto por objeto, rótulo ou legenda | Close e medio |
| Personagem de costas ou olhando para o nada enquanto fala | Toda tomada com fala |
| Olho fechado no primeiro quadro de uma tomada | Coluna 1 |
| Objeto atravessando o corpo (3D) | Quadros do meio e do fim |
| Texto passando de x 888 (a coluna de botões cobre) | Rótulos e objetos de texto |
| Quadro preto, tomada repetida, cenário errado | Folha inteira |
| Gancho fraco: o quadro 1 não mostra a premissa | Tomada 1, coluna 1 |
| Loop: o último plano não emenda com o primeiro | Última tomada × primeira |

Depois **assista ao vídeo inteiro uma vez** com som: falas cortadas, efeito mais alto que a voz, silêncio longo.

Achou defeito: conserte no JSON ou na encenação, rode de novo só o necessário (preparar se mudou fala; render 3D só das tomadas afetadas; montagem) e **revise de novo** as tomadas mexidas.

## 2. Bugs conhecidos e o conserto

| Sintoma | Causa | Conserto |
|---|---|---|
| "No frame found at position" na montagem 3D | Ler o MP4 no Remotion perde quadros | Já resolvido: a montagem usa os JPGs. Se voltar, confira se `saida/ep/<id>/tomada-NN/` tem todos os quadros |
| "Falta renderizar tomada-NN" | Render 3D parou no meio | `python scripts/renderizar_3d.py <plano> NN` |
| Render 3D muito lento ou travado | Notebook na bateria, ou dois Blenders abertos | Ligue na tomada; feche o outro Blender |
| Personagem pisca no quadro 1 | Piscada no início da tomada | Já resolvido no kit (piscada nunca no começo). Se voltar, mude a `semente` |
| Número na tela em cima do rosto | `y` do objeto escolhido à mão | Tire o `y` (o padrão de cada plano já evita o rosto) ou use `x` 850 (ao lado) |
| Voz robótica ou rápida demais | `velocidade` alta no `canal.json` | No máximo `+30%`; prefira cortar palavras |
| Som não toca | Nome em `sfx` sem `.wav` em `public/sons/` | `python scripts/sons.py` ou crie o som |
| Erro de rede no `preparar_episodio.py` | edge-tts fora do ar por um instante | Rode de novo |

Bug novo que você consertou: acrescente uma linha nesta tabela.

## 3. Entrega

```
python scripts/entregar.py public/ep/<id>/plano.json [epN]
```
Cria `postar/epN/` com `<id>.mp4`, `thumb-vertical.png` (1080 x 1920), `thumb-horizontal.jpg` (1280 x 720) e `texto.txt` (dia sugerido, título, descrição e hashtags). Sem `epN`, usa o próximo número livre. Antes, **olhe as duas thumbs**: texto legível, nada cobrindo o rosto, 1 palavra em vermelho.

Abra a pasta para o dono e diga em 2 linhas o que foi conferido e o que ficou pendente.

## 4. Postagem (quem posta é o dono)

- **Nunca faça login nem publique.** Se o dono pedir ajuda, explique o passo a passo; ele clica.
- **Horários que renderam no canal de origem:** YouTube e Instagram entre 16h e 19h; TikTok entre 18h30 e 22h30. Espace 2 a 3 h entre posts na mesma rede. 2 a 3 posts por dia não atrapalham.
- **Agendar** pelo YouTube Studio, TikTok Studio (no computador) e Meta Business Suite rendeu mais que postar na hora pelo celular.
- **Título curto**, sem explicar o vídeo; 3 a 5 hashtags genéricas do nicho; thumb = o quadro mais forte, com pouco texto.
- **Não apague e reposte** vídeo que foi mal: isso zera a distribuição. Poste o próximo.

## 5. Depois de postar: ler os números

Peça ao dono, 1 ou 2 dias depois, o **"ficou para assistir"** de cada vídeo (YouTube Studio → vídeo → Análise → Engajamento) e as views nas 3 redes. Registre e compare:

| Ficou para assistir | O que acontece | O que fazer |
|---|---|---|
| 84% ou mais | O feed empurra | Repita o formato e o tipo de tema |
| 74% a 79% | Trava entre 10 e 25 mil | O gancho ou o tema estão mornos: teste um gancho mais forte |
| Abaixo de 70% | Morre | Tema errado para o público ou quadro 1 fraco: mude |

Grave em `REGRAS.md` o que os números ensinaram (ex.: "- 2026-12-10: tema de receita doce segurou 86%, salgada 71%. Por quê: o público quer sobremesa.").
