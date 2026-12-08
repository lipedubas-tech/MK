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
- [ ] Abrir o PDF da v3 no computador da sala e conferir as **30** páginas (a v3 passou de 29 para 30 em 07/12, com a cesariana no slide 25).

**Links (na rede que vai usar no dia)**
- [ ] Slide 13: o link da Katita abre? Quanto tempo leva? Chega na parte da cirurgia?
- [ ] Slide 17: o link da castração abre o modelo da gata?
- [ ] Slide 18: o link da nodulectomia abre **e o modelo aparece** (não fica em "Carregando")?
- [ ] Slide 26: o link "Site" abre o site da Mundo Animal? **Esconder os itens a confirmar** (ver a atualização de 08/12, abaixo).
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

- [ ] Abrir os 3 links 3D e o "Site" em abas, com tudo já carregado (no site, conferir que o botão no canto diz "ocultos").
- [ ] Deixar o PDF da v3 e a pasta dos vídeos abertos, minimizados.
- [ ] Água e a folha do ensaio com os marcos (◆).

## Atualização de 08/12/2026, às 13h41: os links da v3 de 30 slides

Lido direto do Canva (somente leitura): a v3 tem **30 slides**, salva pela última vez em 08/12 às 10h42. São **quatro links**, não três:

| Slide | Texto do link | Para onde vai | Versão |
|---|---|---|---|
| 13 | Katita · Explorar a fratura em 3D | site externo (`katita-caso-3d…chatgpt.site/#cirurgia`) | fora do GitHub |
| 17 | Castração da gata · Abrir modelo 3D | htmlpreview → `modelos-3d.html#castracao` | fixa (commit `44875d5`, modelo do `c8cc38b`) |
| 18 | Nodulectomia · Abrir modelo 3D | htmlpreview → `modelos-3d.html#nodulectomia` | fixa (mesmos commits) |
| 26 | Site | raw.githack → `site-mundo-animal/site/index.html` | **muda**: abre a versão mais nova do branch principal |

Os links 17 e 18 apontam para versões fixas: nada que for juntado até o dia 15 muda o que eles mostram. O "Site" acompanha o branch principal, então qualquer mudança no site que for juntada até lá aparece na defesa.

### Teste de hoje (Chromium, 1280 × 720)

Os sites htmlpreview, raw.githack, chatgpt.site e cdnjs continuam bloqueados nesta máquina; só o GitHub abre. Por isso os links foram testados abrindo a mesma página que eles abrem, direto do repositório:

- **Castração (slide 17):** o modelo da gata apareceu em cerca de **1 s** depois de a página abrir (duas tentativas), sem erros. Os 13 s de 07/12 incluíam o caminho todo; com o htmlpreview no meio, conte com 5 a 15 s.
- **Nodulectomia (slide 18):** igual a 07/12, ficou em "Carregando" porque a biblioteca 3D vem do cdnjs, bloqueado aqui. O erro é `THREE is not defined`. Com internet comum deve abrir, mas continua sendo o link mais frágil: **teste no dia 14 na rede da sala** e deixe o vídeo `nodulectomia-3d.mp4` pronto.
- **Site (slide 26):** abriu em menos de 1 s, sem erros, mesmo sem internet (só as fontes do Google não carregam; o navegador usa outra parecida). Com a data de 15/12, a faixa e a seção da **Black Friday somem sozinhas** (o site as esconde a partir de 08/12). **Mas o site abre no modo de revisão:**
  - no topo, uma faixa amarela: *"Versão de produção, ainda não publicada. O que está marcado em amarelo precisa ser confirmado pela clínica."*;
  - 10 marcas amarelas pelo meio da página ("itens e preços a confirmar", "nome e CRMV a confirmar", "confirmar" ao lado do telefone…);
  - um botão no canto de baixo à esquerda: "Itens a confirmar: visíveis".

### O que fazer com o modo de revisão

Clicar uma vez no botão do canto ("Itens a confirmar: visíveis") esconde a faixa e as marcas, e **o navegador guarda a escolha**: depois de recarregar, o site continua sem as marcas. Então, **na véspera, no computador da sala e no navegador que vai usar**, abra o link do slide 26 e clique no botão uma vez. Se o computador for outro no dia, repita antes de começar.

Mostrar com as marcas também tem argumento (é um protótipo, e a faixa diz isso com honestidade). **A escolha é sua.**

**Um defeito pequeno no site:** com as marcas escondidas, ainda aparece "função a confirmar" embaixo do nome da Tamiris, na seção da equipe. A causa é uma linha do CSS (`.funcao{display:block}` vem depois de `.conf{display:none}` e ganha). A correção seria acrescentar `.funcao.conf{display:none}` em `site-mundo-animal/site/css/estilo.css`, mas isso é código: só com a sua autorização, em PR em rascunho. Enquanto isso, se a banca rolar até a equipe, a frase aparece.

### Itens novos no checklist

- [ ] Dia 14, no computador da sala: abrir o link "Site" do slide 26 e clicar uma vez em "Itens a confirmar" (ou decidir mostrar com as marcas).
- [ ] Dia 14: a seção Black Friday não aparece (deve ter sumido sozinha).
- [ ] Não juntar mudanças no site entre 14 e 15/12 sem testar o link de novo.
