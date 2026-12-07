# Checklist da véspera (14/12) e do dia (15/12), para a versão do Canva

> **Execução de 07/12/2026, às 13h41.** O teste offline de 20/11 (`plano-b/teste-offline.md`) foi feito com as peças abertas direto do computador. A v3 do Canva mudou isso: **os modelos 3D agora abrem por links nos títulos dos slides 13, 17 e 18**, que precisam de internet. Esta execução testou esses caminhos e os vídeos do plano B. Nada foi alterado nas peças.

## O que foi testado hoje

### Os links dos modelos 3D (`defesa/modelos-3d.html`)

O link dos slides 17 e 18 abre `modelos-3d.html` pelo site htmlpreview. Essa página baixa o modelo do GitHub (raw.githubusercontent.com, versão fixa `c8cc38b`) e o mostra na tela. Teste no Chromium, com internet só para o GitHub, tela de 1280 × 720:

| Modelo | Endereço | Resultado | Tempo até aparecer |
|---|---|---|---|
| Katita | `modelos-3d.html#katita` | ✅ abriu, sem erros | cerca de 9 s |
| Castração | `modelos-3d.html#castracao` | ✅ abriu, a gata em 3D na tela, sem erros | cerca de 13 s |
| Nodulectomia | `modelos-3d.html#nodulectomia` | ⚠️ ficou em "Carregando o modelo 3D..." | — |

**Por que a nodulectomia travou no teste:** o arquivo que o link abre (`animacao-nodulectomia/dist/nodulectomia.html`) busca a biblioteca 3D (three.js) num terceiro site, o cdnjs.cloudflare.com, e uma fonte no Google Fonts. Neste teste, esse site estava bloqueado, então o modelo não carregou. **Com internet comum, deve abrir**, mas esse link depende de **quatro** sites funcionando na hora (Canva, htmlpreview, GitHub e cdnjs), um a mais que os outros. A versão do computador, `animacao-nodulectomia/index.html`, abriu sem internet nenhuma, como em 20/11.

**Não testados daqui** (o acesso a esses sites é bloqueado nesta máquina): o site htmlpreview e o link da Katita no slide 13, que vai para um site externo (chatgpt.site). **Teste os dois no dia 14, na rede que vai usar.**

**Os 9 a 13 s de espera** já pesam no ensaio: a folha `ensaio-canva-v3.md` conta 15 s para abrir e voltar em cada link. Abrir os três links antes de começar (em abas) elimina essa espera.

### Os vídeos do plano B (`plano-b/videos/`, no PR lipedubas-tech/MK#127)

| Vídeo | Duração | Tamanho | Imagem |
|---|---|---|---|
| `katita-3d.mp4` | 1 min 26 s | 4,3 MB | 1280 × 960, H.264 |
| `castracao-3d.mp4` | 1 min 59 s | 6,5 MB | 1280 × 720, H.264 |
| `nodulectomia-3d.mp4` | 1 min 58 s | 11 MB | 1280 × 720, H.264 |

Os três abrem e têm a duração inteira. **São os vídeos completos**: na defesa, a fala usa só um trecho (Katita 48 s, castração 36 s, nodulectomia 27 s). No plano B, adiante o vídeo até o trecho ou fale por cima e pare quando terminar. Os vídeos estão no PR #127, que ainda não foi juntado: **copie-os para o pendrive a partir dele** (ou junte o PR).

## Checklist do dia 14/12 (véspera)

**Material**
- [ ] Baixar a v3 do Canva em **PDF** e em **PPTX** para o pendrive (o Canva sem internet não abre).
- [ ] No pendrive: a pasta `estagio/` inteira, a `katita-3d/` e a `castracao-osh/` (os caminhos das fotos dependem delas), os 3 vídeos do plano B e o vídeo do Gatito, se ele entrar (`homenagem-gatito/video-gatito-recorte.mp4`, PR #129).
- [ ] Abrir o PDF da v3 no computador da sala e conferir as 29 páginas.

**Links (na rede que vai usar no dia)**
- [ ] Slide 13: o link da Katita abre? Quanto tempo leva? Chega na parte da cirurgia?
- [ ] Slide 17: o link da castração abre o modelo da gata?
- [ ] Slide 18: o link da nodulectomia abre **e o modelo aparece** (não fica em "Carregando")?
- [ ] Se algum falhar: usar o vídeo do plano B ou a versão do computador (`katita-3d/dist/katita-offline.html`, `castracao-osh/osh-3d.html`, `estagio/animacao-nodulectomia/index.html`).

**No computador da sala**
- [ ] Os vídeos tocam (e com o som desligado, já que não têm fala).
- [ ] O projetor mostra a tela inteira (Odisseu e Argos ficou cortado em 1280 × 720 no teste de 20/11: use tela cheia).
- [ ] O cronômetro: celular no modo avião, à vista, ou alguém na sala avisando aos 15 min.

**Privacidade (ver `privacidade/checklist-fotos.md`)**
- [ ] Nenhum raio-X com o nome do tutor (o da Katita na v3 já está recortado).
- [ ] A colagem do slide 29: todos os que aparecem toparam?
- [ ] Nenhuma tela de computador com dados de tutor nas fotos.

**Ainda nas notas do apresentador do Canva** (anotado no PR #127): as do slide 13 citam o desenho; as do 21 falam da eutanásia; as do 24 dizem "até 25/11". Corrija antes, se for usar o modo apresentador.

## No dia 15/12, antes de começar

- [ ] Abrir os 3 links 3D em abas, com o modelo já carregado.
- [ ] Deixar o PDF da v3 e a pasta dos vídeos abertos, minimizados.
- [ ] Água e a folha do ensaio com os marcos (◆).
