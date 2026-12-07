# d7-carrosseis

Imagens e gerador dos carrosséis de notícia da D7 Foundation (Instagram @d7foundation).
O dono (Gabriel) lê em português e não domina inglês: tudo o que for para ele vai em português simples.

## Estrutura

- `AAAA-MM-DD/<slug>/01.jpg ...`: slides publicados (1080x1350, JPG). O link público de cada um é
  `https://raw.githubusercontent.com/sxssga/d7-carrosseis/main/AAAA-MM-DD/<slug>/NN.jpg`.
- `exemplos/`: o JSON de cada carrossel já feito. `2026-12-07-bitcoin.json` é o molde aprovado.
- `tools/gerar.py`: gera os JPGs a partir de um JSON. `tools/d7.css` é o visual; `tools/icones.json`, os ícones.

## Gerar um carrossel

```
(cd tools && npm install)          # uma vez por sessão, baixa as fontes
python3 tools/gerar.py exemplos/AAAA-MM-DD-slug.json AAAA-MM-DD/slug
```

Sai `01.jpg`...`NN.jpg` e `_visao-geral.jpg` (folha de conferência, fica fora do git). Sempre abra a
folha e confira antes de mostrar: texto cortado, título com palavra órfã, cartão estourando.

## Visual (aprovado em 07/12/2026, não mudar sem o dono pedir)

Fundo preto com brilho azul em degradê (`g1`, `g2`, `g3`, alternar), azul D7 `#3B82F6`, fonte Space Grotesk.
Peças disponíveis no CSS, todas usadas no molde do Bitcoin:

- `.ghost`: palavra gigante ao fundo, uma por slide, curta (até 7 letras). Vai em `extra`.
- `.chip` / `.chip.w`: destaque flutuante com número, só na capa. Vai em `extra`.
- `.pill`: etiqueta acima do título. `h1` na capa e no CTA, `h2` nos demais; trecho em azul com `<span class="a">`.
- `.huge`: número gigante. `.lead`: texto de apoio.
- `.cards` (2 colunas) e `.cards.c3` (3): cartões com `{{ic:nome}}`, `h3` e `p`.
- `.call`: frase de fechamento com barra azul. `.flow`: diagrama de caixas. `.tl`: linha do tempo.
- `.btn` + `.tag`: último slide. `.src`: fontes, no penúltimo slide.

Estrutura padrão, 8 slides: capa, o número, o gatilho, por que importa, linha do tempo ou comparação,
o contraponto, o impacto na vida real (com fontes), pergunta final.

## Regras editoriais

- Régua: o que afeta a economia e o bolso do brasileiro. Temas: economia do Brasil, mercado,
  tecnologia e IA, criptomoedas, geopolítica.
- Um assunto por carrossel. Notícias repetidas do mesmo assunto viram um carrossel só.
- Todo número conferido em pelo menos duas fontes. Se divergirem, usar a forma aproximada
  ("na casa dos", "perto de") e avisar o dono.
- Política: neutro, sem indicar que um lado é o certo. Só o que foi anunciado e quem é afetado.
- Não inventar aspas. Fala de autoridade entra como paráfrase atribuída.
- CTA de engajamento: pergunta nos comentários e seguir a D7. Sem link e sem citar ferramenta do site.
- Assinatura: "O mundo está mudando. A minoria estará preparada."
- Sem imagem gerada por IA paga, a não ser que o dono peça.

## Legenda do Instagram

Gancho em 1 ou 2 frases, o fato, o contraponto, a frase de ponte ("O dólar e o juro você não controla..."
ou equivalente), a pergunta, "Segue a @d7foundation." com a assinatura, e no máximo 5 hashtags.

## Publicação

Nada é publicado sem o dono escolher a pauta e aprovar o carrossel e a legenda.
Horários fixos: 12h e 19h de Brasília, todos os dias.
