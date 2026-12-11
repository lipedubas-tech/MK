# Teste offline e plano B (P13 e o item "Plano B offline")

> **Execução de 20/11/2026, às 21h41.** As 7 peças da defesa foram abertas num Chromium sem rede, pelo Playwright em modo offline. Toda requisição para fora do computador era bloqueada e registrada. A tela era de 1280 × 720, o tamanho típico de um projetor.
>
> Nenhuma peça foi alterada. O roteiro do teste ficou fora do repositório. Para refazer, peça "rodar o teste offline de novo".

## Resultado

| Peça | Arquivo | Abriu? | Tempo até carregar | Pedidos à internet | Imagens | Fontes | Erros no console |
|---|---|---|---|---|---|---|---|
| **Katita 3D** | `katita-3d/dist/katita-offline.html` | ✅ | 0,6 s | nenhum | 15 de 15 | do sistema | nenhum |
| **Castração (OSH) 3D** | `castracao-osh/osh-3d.html` | ✅ | 2,0 s | nenhum | 1 de 1 | do sistema | nenhum |
| **Nodulectomia 3D** | `estagio/animacao-nodulectomia/index.html` | ✅ | 3,3 s | nenhum | — | do sistema | nenhum |
| **Quimio, "A seringa vermelha"** | `estagio/quimioterapia/dist/quimio-offline.html` | ✅ | 0,15 s | nenhum | 1 de 1 | Archivo e IBM Plex Mono, embutidas no arquivo, carregaram | nenhum |
| **Linha do tempo** | `estagio/defesa/linha-do-tempo/index.html` | ✅ | instantâneo | nenhum | 119 de 119 caminhos existem | do sistema | nenhum |
| **Corpo do estágio** | `estagio/defesa/corpo-do-estagio/index.html` | ✅ | instantâneo | nenhum | 15 de 15 fotos ao clicar nos 19 pontos | do sistema | nenhum |
| **Odisseu e Argos** | `estagio/defesa/odisseu-argos/slides.html` | ✅ | 0,2 s | nenhum | 1 de 1 | do sistema | nenhum |

**Conclusão: as 7 peças funcionam sem internet.** As três animações 3D desenharam a cena no teste, numa placa de vídeo simulada, então um notebook comum deve dar conta.

## Pontos de atenção

1. **A Katita abre na página do relato de caso, não na animação.** Para chegar à animação, clique na aba **"2. A cirurgia"** antes de começar a apresentar. No dia, deixe essa aba já aberta.
2. **As fotos da linha do tempo e do corpo do estágio vêm de outras pastas do repositório**, por caminhos como `../../fotos/`. Se você copiar só a página para um pendrive, as fotos somem. **Copie a pasta `estagio/` inteira e a `katita-3d/`**, ou leve o PDF da linha do tempo, que já é independente.
3. **O corpo do estágio:** uma foto grande, a da quimio, levou cerca de 2 s para aparecer depois do clique. Clique uma vez em cada ponto antes da defesa, para o navegador guardar as fotos.
4. **Odisseu:** com a tela de 1280 × 720, o fim do texto da variante de abertura fica cortado ("…e o cão morre em seguida"). Use a tela cheia (F11) ou teste no projetor da sala.
5. **A criocirurgia não tem versão offline.** Ela existe só no claude.ai. Sem internet, use a foto do spray (`fotos/dia06/01-criocirurgia-spray.jpg`), como já propõe `tempo-animacoes.md`.

## A duração da Katita (o que faltava no P12)

A duração de cada etapa está no código (`katita-3d/src/app.js`, a lista `DUR`), na velocidade normal:

| Etapa | 1 | 2 | 3 | 4 | 5 | 6 | 7 | **Total** |
|---|---|---|---|---|---|---|---|---|
| Segundos | 8 | 8 | 14 | 11 | 14 | 12 | 11 | **78 s (1 min 18 s)** |

Ao tocar só as etapas propostas no P12 (2, 3, 5 e 6), a soma é **48 s**. Fica abaixo dos 60 a 75 s previstos, e isso sobra para você falar por cima ou pausar.

---

## Plano B: o que gravar e levar

Ordem de segurança: **1) as páginas offline no notebook** → **2) os vídeos gravados** → **3) os PDFs e as imagens dentro do `.pptx`**.

| Peça | Vídeo (trecho do roteiro) | PDF ou imagem | Já existe? |
|---|---|---|---|
| Katita 3D | Etapas 2, 3, 5 e 6, cerca de 48 s | As 4 capturas em `estagio/apresentacao/capturas-3d/`, que já estão no slide 11 | ✅ imagens; ❌ vídeo |
| Castração (OSH) | Cenas 4, 6 e 8, cerca de 36 s | Prévias em `castracao-osh/previas/` | ✅ imagens; ❌ vídeo |
| Nodulectomia | Cenas 3, 5 e 7, cerca de 27 s | — | ❌ |
| Quimio | A abertura e a cena "21 dias", cerca de 50 a 60 s | — | ❌ |
| Criocirurgia | — | A foto do spray | ✅ |
| Linha do tempo | Não precisa | `linha-do-tempo/linha-do-tempo.pdf` | ✅ |
| Corpo do estágio | Não precisa | `corpo-do-estagio/previa-estatica.png` | ✅ |
| Odisseu | Não precisa | `odisseu-argos/previa-*.png` | ✅ |

**Proposta para uma próxima execução:** gravar os 4 vídeos dos trechos (Katita, OSH, nodulectomia e quimio) automaticamente, pelo navegador, em `estagio/defesa/plano-b/videos/`. Assim eles podem entrar no `.pptx` como vídeo. Cada um deve ter de 2 a 6 MB. **[decisão sua: vale o espaço no repositório?]**

---

## Checklist do dia da defesa

**Na véspera**
- [ ] Copiar para o notebook **e** para um pendrive: as pastas `estagio/` e `katita-3d/`, o `castracao-osh/osh-3d.html` e o `.pptx` final.
- [ ] Abrir cada peça uma vez **com o wi-fi desligado**.
- [ ] Abrir o corpo do estágio e clicar em todos os pontos.
- [ ] Carregar o notebook. Levar o carregador e um adaptador HDMI.

**Na sala, 15 min antes**
- [ ] Ligar o projetor e testar a resolução. Abrir Odisseu em tela cheia e ver se o texto cabe.
- [ ] Abrir as abas na ordem do roteiro: Katita, já na aba "2. A cirurgia" → quimio → OSH → nodulectomia → corpo do estágio.
- [ ] Deixar cada animação parada na primeira cena do trecho.
- [ ] Desligar as notificações e a economia de energia (a tela não pode apagar).
- [ ] Testar o passador de slides e as teclas (→ avança na quimio; "Próximo" na OSH e na nodulectomia).

**Se algo falhar na hora**
- Se a animação não abrir, use a imagem que já está no slide e conte em uma frase. Não perca mais de 10 s tentando.
- Se o notebook falhar, use o `.pptx` no computador da sala, pelo pendrive. As capturas da Katita já estão dentro dele.

## O que depende de você

1. **Gravar os vídeos do plano B no repositório?** São 4 vídeos, de cerca de 10 a 25 MB no total.
2. **Testar no notebook que você vai levar**, de preferência no projetor da sala. O teste daqui usou um computador simulado.

## Reteste de 25/11/2026, às 23h41

Retestei sem internet o que mudou desde 20/11, com o mesmo método (Chromium pelo Playwright, toda requisição para fora bloqueada, tela de 1280 × 720):

| Peça | Arquivo | Abriu? | Pedidos à internet | Erros no console |
|---|---|---|---|---|
| **Nodulectomia 3D, com a cauterização** (PR #43) | `estagio/animacao-nodulectomia/index.html` | ✅ desenhou a cena | nenhum | nenhum |
| **Coelho com miíase 3D** (em construção, passo 1) | `estagio/animacao-miiase-coelho/index.html` | ✅ abertura com o coelho e o crédito do modelo | nenhum | nenhum |
| **Linha do tempo** (agora com 142 fotos) | `estagio/defesa/linha-do-tempo/index.html` | ✅ | nenhum | nenhum; 142 de 142 fotos carregaram |

**Atenção:** `estagio/animacao-nodulectomia/dist/nodulectomia.html` é a versão **para publicar**. Ela busca o three.js e a fonte na internet e, **sem rede, não abre** (erro "THREE is not defined"). No dia, use o `index.html` da mesma pasta.

## Reteste de 26/11/2026, às 17h41: a Katita com a etapa 8

| Peça | Arquivo | Abriu? | Pedidos à internet | Imagens | Erros no console |
|---|---|---|---|---|---|
| **Katita 3D, com a etapa 8** (PR #116) | `katita-3d/dist/katita-offline.html` | ✅ | nenhum | 20 de 20, incluindo as 3 novas de 30 dias | nenhum |

A galeria mostra as figuras 9 e 10, ambas da "etapa 8: Controle de 30 dias". **Continua valendo o ponto de atenção 1:** a página abre no relato de caso. Antes de apresentar, clique em "2. A cirurgia".

## Reteste de 11/12/2026, às 13h41: só o que a v3 do Canva usa

A v3 (30 slides) não abre mais as peças direto do computador: ela usa **três links 3D** (slides 13, 17 e 18) e, se falharem, as versões do computador e os vídeos do plano B (folha `ensaio/se-o-link-nao-abrir.pdf`). A linha do tempo, o corpo do estágio, a quimio e o Odisseu em HTML **não estão na v3**: não precisam de teste na véspera. Os links em si dependem de internet e são testados no `ensaio/checklist-vespera.md`.

Mesmo método (Chromium pelo Playwright, modo offline, tela de 1280 × 720, placa de vídeo simulada), com os arquivos do branch principal de hoje:

| Peça (saída 1 da folha) | Arquivo | Abriu? | Carregou em | Pedidos à internet | Erros | Cenas |
|---|---|---|---|---|---|---|
| Katita 3D (slide 13) | `katita-3d/dist/katita-offline.html` | ✅ desenhou o esqueleto na aba "A cirurgia" | 1,6 s | nenhum | nenhum | 8 etapas; 20 de 20 imagens |
| Castração (slide 17) | `castracao-osh/osh-3d.html` | ✅ a gata em 3D, com o crédito do modelo | 0,7 s | nenhum | nenhum | 11 cenas |
| Nodulectomia (slide 18) | `estagio/animacao-nodulectomia/index.html` | ✅ o cão em 3D | 1,1 s | nenhum | nenhum | 10 cenas |

| Vídeo (saída 2) | Onde está | Duração | Tamanho | Decodifica do início ao fim? |
|---|---|---|---|---|
| `katita-3d.mp4` | PR #127 | 1 min 26 s | 4,3 MB | ✅ |
| `castracao-3d.mp4` | PR #127 | 1 min 59 s | 6,5 MB | ✅ |
| `nodulectomia-3d.mp4` | PR #127 | 1 min 58 s | 11 MB | ✅ |
| `video-gatito-recorte.mp4` | PR #129 | 4,9 s | 0,5 MB | ✅ (sem som) |

**Conclusão:** as três saídas 1 abrem sem internet, e os quatro vídeos estão inteiros. Os vídeos continuam só nos PRs #127 e #129: para o pendrive, copie de lá ou junte os PRs.

### O achado: como cada animação avança

Conferido no código e na tela, cena por cena:

- **Katita: toca sem parar** de uma etapa para a outra (até a 8). As etapas são 1 esqueleto, **2 a fratura em Y**, **3 osteotomia do olécrano**, **4 redução e parafuso**, **5 placas e parafusos**, **6 banda de tensão e pinos**, 7 fechamento, 8 controle de 30 dias. O plano "etapas 2, 3, 5 e 6" (48 s) pularia a 4, mas a fala do slide 13 diz "aqui os côndilos são juntados e presos por um parafuso", que é a 4. E, como a animação não para sozinha, pular exige cliques no meio da fala. **Proposta:** clicar na etapa 3 e pausar (barra de espaço) quando a 6 terminar: 14 + 11 + 14 + 12 = **51 s pelo código (+ 3 s)**, e a tela acompanha a fala. Começando na 2, são 59 s. (No teste daqui, com a placa simulada, as etapas demoraram mais que no código; o tempo real sai do ensaio de 12/12.)
- **Castração e nodulectomia: cada cena para no fim.** A seta → (ou "Próximo") vai para a cena seguinte. As cenas 4, 6 e 8 da castração são "Localizar o útero", "Pedículo ovariano" e "Corpo do útero" (11 + 13 + 12 = 36 s), e as 3, 5 e 7 da nodulectomia são "Marcação", "Dissecção" e "Retirada" (8 + 10 + 9 = 27 s): batem com a fala. Para pular a do meio, aperte → duas vezes.
- O link do slide 13 vai a um site de fora (chatgpt.site), que não pôde ser testado daqui. Se ele for outra versão da Katita, as etapas podem ser diferentes: confira na rede da sala em 14/12.

A folha `ensaio/se-o-link-nao-abrir` (html e pdf, uma página) e a nota do slide 13 em `ensaio/ensaio-canva-v3.md` já dizem isso. A folha do cronômetro não mudou (+ 3 s não mexem nos marcos).
