# Regras do canal

O Claude lê este arquivo antes de todo episódio. Tem duas partes:

1. **Regras do método:** vieram de um canal real de shorts animados que chegou a 780 mil views num episódio, somando YouTube, TikTok e Instagram. Valem para qualquer nicho até que os seus números provem o contrário.
2. **Regras do meu canal:** começa vazia. Cada vez que você reclamar de algo ("a ação não apareceu", "essa voz ficou ruim") ou aprovar algo ("isso ficou ótimo, faz sempre assim"), o Claude grava aqui uma linha com a data e o porquê. **É assim que o canal melhora a cada vídeo: o mesmo erro não volta.**

## 1. Regras do método

### Formato e tema
- **Copie formatos que já viralizaram, nunca as falas.** Parta de um vídeo real com as views conferidas. Copie a estrutura, o ritmo e os recursos visuais, e escreva o texto do zero. Narração copiada derruba o vídeo por "conteúdo reutilizado".
- **O tema tem que ser desejo ou absurdo do público que espalha.** Quem compartilha shorts tem de 13 a 24 anos. Tema "de adulto" morre mesmo com a fórmula certa.
- **Cada episódio precisa de cenas novas.** Reaproveitar cenário pode; repetir a mesma encenação de outro episódio enjoa e derruba a retenção.

### Gancho (os 2 primeiros segundos)
- **Quadro 1 = a premissa inteira na tela**, com a imagem mais forte do vídeo. Sem "oi", sem nome do canal.
- **Afirme, não pergunte.** "A Terra acabou de parar de girar" segurou 85,8% das pessoas; "E se a Terra tivesse anéis?" segurou 78,7%.
- **O título da capa segue a mesma regra:** curto, afirmativo, com 1 palavra em vermelho.

### Ritmo
- **3,0 a 3,4 palavras por segundo** no vídeo todo. O `preparar_episodio.py` mostra a conta.
- **Tomadas de 1,5 a 2,5 s**, uma ideia por tomada, falas de até 12 palavras.
- **Escada de 6 a 8 degraus** (DIA 1, DIA 7, 1 ANO... ou ERRO 1, ERRO 2...), com um rótulo amarelo em cada degrau e no máximo 8 por vídeo.
- **Virada perto do fim e loop:** a última fala e o último plano emendam no começo.
- **Duração:** no canal de origem, 60 a 85 s foi o que mais rendeu. Vídeos de 45 s e "remix" de cenas foram os piores. Teste no seu nicho.

### Direção (o que a fala conta, a tela MOSTRA)
- Toda ação dita (quebra, cai, explode, acerta, voa) aparece **grande e inteira na tela**, em 3 tempos: **preparação → AÇÃO em close → reação**. O impacto nunca fica entre dois cortes.
- Fala que conta uma ação sem um plano que a mostre está errada: corte a fala ou acrescente o plano.
- **Rosto entre y 460 e 1100 do quadro.** Legenda em y 1100–1248. Texto entre x 120 e 888 (a coluna de botões cobre a direita).
- Objeto na tela (emoji, número) nunca cobre um rosto.

### Humor (quando o nicho pede)
- **Desastre visível** vale mais que explicação. Sem aula, sem excesso de números.
- **Um refrão** que volta no começo e no fim ("Parabéns, você construiu...") cria marca.
- **Um personagem azarado** que sempre se dá mal é o motor das piadas.

### Revisão
- **Olhe 4 quadros de TODA tomada antes de entregar** (`python scripts/revisar.py`). Ninguém posta quadro bugado.
- Mudou um objeto ou personagem: refaça todas as tomadas onde ele aparece.

### Postagem e números
- **O número que decide é o "ficou para assistir"** (YouTube Studio → vídeo → Análise → Engajamento). Com 84% ou mais, o feed empurra; entre 74% e 79%, trava entre 10 e 25 mil; abaixo de 70%, morre.
- **Não apague e reposte** um vídeo que foi mal: isso zera a distribuição. Poste o próximo.
- **No canal de origem:** YouTube e Instagram renderam mais à tarde (16h–19h); TikTok, à noite (18h30–22h30). Agendar rendeu mais que postar na hora pelo celular. 2 a 3 posts por dia não atrapalham.

### Direitos e segurança
- **Personagens próprios.** Nada de copiar personagem, música ou cena de desenho famoso.
- **Sons e músicas:** use os de `scripts/sons.py`, sons CC0 ou a Biblioteca de Áudio do YouTube.
- **Fato checável:** número afirmado no vídeo tem fonte no campo `fatos` do roteiro.
- **O Claude não posta, não faz login e não digita senha.** Quem publica é você.

## 2. Regras do meu canal

<!-- O Claude acrescenta aqui, uma por linha: - AAAA-MM-DD: regra. Por quê: motivo. -->
