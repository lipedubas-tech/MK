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

Os três abrem e têm a duração inteira. **São os vídeos completos**: na defesa, a fala usa só um trecho (Katita 51 s, da etapa 3 ao fim da 6, desde 11/12; castração 36 s, nodulectomia 27 s). O vídeo da Katita é da versão antiga, de 5 etapas: ver a atualização de 11/12, 7h41. No plano B, adiante o vídeo até o trecho ou fale por cima e pare quando terminar. Os vídeos estão no PR #127, que ainda não foi juntado: **copie-os para o pendrive a partir dele** (ou junte o PR).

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
- [ ] A colagem do slide **30** (era o 29 antes da cesariana; corrigido em 11/12): todos os que aparecem toparam?
- [ ] Nenhuma tela de computador com dados de tutor nas fotos.

**Ainda nas notas do apresentador do Canva** (anotado no PR #127): as do slide 13 citam o desenho; as do 21 falam da eutanásia; as do 24 dizem "até 25/11". Corrija antes, se for usar o modo apresentador.

## No dia 15/12, antes de começar

- [ ] Abrir os 3 links 3D e o "Site" em abas, com tudo já carregado (no site, conferir que o botão no canto diz "ocultos").
- [ ] **A ordem das abas, numa linha** (11/12, 16h41): **1** Canva (v3) · **2** Katita (13) · **3** Castração (17) · **4** Nodulectomia (18) · **5** Site (26) · **6, 7, 8** as versões do computador da Katita, da castração e da nodulectomia. No slide, **Ctrl + o número da aba**; para voltar, **Ctrl + 1**. A Katita fica parada no início: no slide 13, clique na etapa 3 e pause no fim da 6. *Testar no ensaio de 13/12 se o Canva continua em tela cheia ao voltar; se sair, clique em "Apresentar" de novo.* **[testar]**
- [ ] Deixar o PDF da v3 e a pasta dos vídeos abertos, minimizados.
- [ ] Água e a folha do ensaio com os marcos (◆): a cópia limpa da `folha-cronometro-v3.pdf` (ver "As folhas de papel", no fim).
- [ ] No bolso: a `respostas-de-emergencia.pdf` impressa em 14/12.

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

## Atualização de 09/12/2026, às 10h41: as folhas de papel

Desde 07/12 a pasta `ensaio/` ganhou três folhas para imprimir. As três foram conferidas hoje: cada PDF tem **uma página A4** e foi aberto **em tons de cinza**, como sai de uma impressora sem cor. Tudo continua legível.

| Folha | Para quê | Imprimir até | Cópias | Depois |
|---|---|---|---|---|
| `folha-cronometro-v3.pdf` | anotar o tempo nos ensaios de 12 e 13/12 (uma coluna para cada) e seguir os marcos (◆) no dia | **sexta, 11/12** | **2**: uma para os ensaios, uma limpa para 15/12 | se a ordem dos slides mudar depois do ensaio, a folha precisa ser refeita antes de imprimir a cópia do dia |
| `folha-termos-v3.pdf` | marcar na coluna "Entra?" as frases dos termos que vão para a fala | **sexta, 11/12** | **2**: uma sua, uma para a pessoa de fora da veterinária que assiste ao ensaio (passo 2 da folha) | não vai para a defesa: o que você marcar vira fala |
| `respostas-de-emergencia.pdf` | ler na véspera e levar no bolso | **segunda, 14/12** (a versão final) | **1** para o bolso; se quiser, **1 de rascunho em 11/12**, para quem assistir ao ensaio fazer o papel da banca | as marcas **[a confirmar]** que a Cláudia, o Thiago ou a Fran responderem até lá: risque à mão (o rodapé da folha já diz isso) ou peça uma versão nova antes de imprimir |

**Por que sexta, 11/12:** os ensaios caem no **sábado (12/12) e no domingo (13/12)**. Se você imprime numa gráfica ou no IFC, eles podem estar fechados no fim de semana. A folha de emergência fica para **segunda, 14/12**, para sair com o que mudar até lá. Se tiver impressora em casa, as datas não importam.

**Como imprimir:**
- **Tamanho real (100%)**, nunca "ajustar à página": a folha de emergência usa letra de 7,9 pt, e reduzir mais a deixa difícil de ler.
- Preto e branco serve. Só um cuidado: na folha dos termos, o "mínimo sugerido em amarelo" (fluidoterapia, côndilos e parvovirose, slides 10, 13 e 22) vira um **cinza bem claro**. Se imprimir sem cor, circule essas três linhas à caneta. Na folha do cronômetro, as linhas dos marcos (◆) também ficam cinza claro, mas o ◆ e o negrito continuam à vista.
- A folha de emergência dobrada em quatro cabe no bolso.

**No checklist:**
- [ ] Sexta, 11/12: imprimir 2 folhas do cronômetro e 2 folhas dos termos (e, se quiser, 1 rascunho da de emergência para o ensaio).
- [ ] Sexta, 11/12: imprimir também 1 cópia do `roteiro-ensaio-12-12.pdf` (09/12, 16h41: a ordem do ensaio de sábado em uma página, com as seis perguntas da banca de mentira).
- [ ] Domingo, 13/12, depois do segundo ensaio: a ordem dos slides mudou? Se mudou, pedir a folha do cronômetro refeita.
- [ ] Segunda, 14/12: imprimir a folha de emergência final, **frente e verso** (`respostas-de-emergencia-verso.pdf`, 11/12, 10h41: as perguntas do simulado sem linha na frente e cinco perguntas pessoais para responder à mão; se quiser, imprima o verso já hoje para escrever antes do ensaio de sábado) (e a cópia limpa do cronômetro, se foi refeita).
- [ ] Terça, 15/12: cronômetro limpo na mesa, emergência no bolso.

## Atualização de 09/12/2026, às 13h41: o que ainda falta mudar no Canva

Lido direto da v3 no Canva (**somente leitura**, nada foi alterado): "Defesa — v3 (layout do coelho nos casos)", 30 slides. Comparei o texto dos slides e as notas do apresentador com as propostas de `notas-apresentador-v3.md` (07/12). **Nenhuma das notas propostas foi colada ainda:** as 30 notas são as mesmas de 07/12.

### O que aparece na tela (a banca vê): resolver antes de baixar o PDF

| Slide | O que está na tela | O que fazer | De quem depende |
|---|---|---|---|
| **1 (capa)** | **"Banca: [a confirmar]"**, em laranja, e "data: 15/12" numa linha solta embaixo de "dezembro de 2026" | trocar pelos nomes da banca; se quiser, juntar a data na linha de cima ("Santa Rosa do Sul, 15 de dezembro de 2026") | os nomes: a Fran |
| **1 (capa)** | "Orientadora: Profa. **Dra.** Franciele de Oliveira": o título de doutora não está registrado (conferido em 10/12, 10h41) | confirmar; se ela não for doutora, deixar "Profa. Franciele de Oliveira" | você ou a Fran |
| **24** | "29 de outubro a 27 de novembro" e "**três sessões** de fluidoterapia" | o diário registra duas datas (29/10 e 25/11). Confirmar a terceira sessão; se não houver, trocar por "duas sessões" e "25 de novembro" (pendência 32) | a Cláudia ou você |
| **11** | "29/10 a 27/11 · Soro na Cadela de 17 anos" | acompanhar a decisão do slide 24 | idem |
| **6, 7 e 8** | "Fonte: O autor, 2026." embaixo das três fotos, mas **banho e tosa (6), espera e pesagem (7) e sala de cirurgia (8) são recortes das fotos da defesa da Yasmin** (conferido em 09/12, 22h41, em `conferencia-respostas-ensaio.md`, parte 2) | trocar a linha da fonte nesses slides (decisão de 24/11: não "O autor"), por exemplo "Fotos: o autor, 2026, e cedidas (2025)", ou trocar as três fotos por suas | você |
| **29** | "À **M**inha mãe e meu padrasto": M maiúsculo no meio da frase (conferido em 10/12, 13h41) | trocar por "À minha mãe e ao meu padrasto" | você |
| **27** | "BRITON RIVIERE - ULISSES E ARGOS, **1885**" | escolher a legenda (pendência 33): manter, "Briton Rivière, *Argus*, 1873", ou sem o ano. O nome leva acento: Rivière | você |

### Só nas notas (a banca não vê; importa se usar o modo apresentador)

O texto para colar está em `notas-apresentador-v3.md`, seção 2. Em ordem de prioridade:

- [ ] **13 (Katita):** ainda diz "Este é o desenho de como o osso rachou"; a imagem agora é o raio-X depois da cirurgia.
- [ ] **10 (atividades):** números "até 26/11" (11 procedimentos); a contagem até 04/12 é 16.
- [ ] **11 (seleção):** "29/10 a 25/11" e sem a cesariana.
- [ ] **24 (cadela de 17 anos):** "dois registros", enquanto o slide diz "três sessões".
- [ ] **1 (capa)** e **4 (área do estágio):** ainda pedem para confirmar a data da defesa e dizem "08:00–13:00 e 13:00–18:00", enquanto o slide diz "9h às 18h".
- [ ] **21 (filhotes):** ainda conta a eutanásia, que agora também está no slide 26 (decisão sua).
- [ ] **26 (dificuldades):** fala da versão anterior (ultrassom e Katita), não dos três itens da lista.
- [ ] **27 e 29:** a 27 não fala do seu texto; a 29 não cita a mãe e o padrasto.

### Dois cuidados com a ordem das coisas

- **O PDF não leva as notas.** Se o plano B for o PDF (Canva sem internet), as notas do apresentador não aparecem. Leve a folha do cronômetro e a de emergência no papel; elas já têm o essencial.
- **Corrigir antes de baixar.** O PDF e o PPTX da véspera (14/12) são uma cópia do Canva naquele momento. Qualquer mudança da tabela acima precisa estar feita **antes** do download; o que mudar depois não vai para o pendrive.

### Pequena correção neste checklist

Na seção "Privacidade", a colagem é o **slide 30** (o 29 agora é dos agradecimentos, desde que a cesariana entrou no 25).

### No checklist

- [ ] Até sábado, 12/12 (antes do primeiro ensaio): a capa sem "[a confirmar]", se a Fran já tiver dito quem é a banca.
- [ ] Depois da resposta da Cláudia: os slides 11 e 24 com o número certo de sessões.
- [ ] A legenda do slide 27 escolhida.
- [ ] Slide 29: "À minha mãe e ao meu padrasto" (sem o M maiúsculo).
- [ ] A linha "Fonte" dos slides 6, 7 e 8 corrigida (três fotos são da Yasmin).
- [ ] Se for usar o modo apresentador: as notas dos slides 13, 10, 11 e 24 coladas (as outras, se der tempo).
- [ ] Segunda, 14/12: baixar PDF e PPTX **só depois** de tudo isso.

## Atualização de 10/12/2026, às 16h41: a folha das correções na tela

A tabela "O que aparece na tela" acima virou uma folha de uma página para imprimir ou deixar aberta ao lado do Canva: `correcoes-na-tela-v3.html` e `.pdf`. Antes de montar a folha, a v3 foi lida de novo no Canva (somente leitura, 16h41): **os oito itens continuam iguais na tela**. A folha separa as 4 correções que só dependem de você (data da capa, fonte dos slides 6 a 8, legenda do 27, "Minha" do 29) das 4 que esperam resposta (banca e "Dra." na capa, Fran; slides 11 e 24, Cláudia) e dá, para estas, uma saída segura se a resposta não vier até domingo.

- [ ] Fazer as 4 correções que só dependem de você antes do ensaio de sábado (12/12), se possível.

## Atualização de 10/12/2026, às 19h41: as folhas prontas para imprimir na sexta

As quatro folhas de papel (cronômetro, termos, roteiro do ensaio e emergência) foram conferidas com a fala dos 30 slides
e refeitas: cada PDF continua com **uma página A4**, conferida em tons de cinza. A conta do tempo subiu **19 s**
(20:27 em vez de 20:08), porque a fala corrigida hoje ficou um pouco mais longa; os marcos ◆ do cronômetro e do roteiro
já estão com os tempos novos. A folha de emergência ganhou as respostas dos slides 4 (216 horas) e 24 (as sessões).
Detalhes em `conferencia-respostas-ensaio.md`, parte 6.

- [ ] Sexta, 11/12: imprimir as versões de hoje (o rodapé do cronômetro diz "recontado em 10/12"). Se imprimiu antes, os marcos ◆ estão até 19 s adiantados.

## Atualização de 11/12/2026, às 7h41: se o link 3D não abrir

Uma folha de uma página para deixar ao lado do computador: `se-o-link-nao-abrir.html` e `.pdf`. Para os slides 13, 17 e 18, a regra ("conte até 15") e três saídas em ordem: a versão do computador, o vídeo do plano B (com o minuto exato de cada cena, medido segundo a segundo nos vídeos do PR #127) e uma frase de 15 a 25 s para falar só com as fotos do slide, tirada da fala conferida.

**Achado ao medir os vídeos:** o `katita-3d.mp4` é de uma versão antiga da animação, com **5 etapas**, e termina nas placas (1:26). O olécrano voltando com pinos e fio (a etapa 6 da versão atual, que a fala do slide 13 narra) **não está no vídeo**. No plano B, diga essa frase olhando o raio-X de baixo, que mostra os pinos e o fio. Os vídeos da castração e da nodulectomia têm as cenas que a fala usa.

- [ ] Imprimir `se-o-link-nao-abrir.pdf` com as outras folhas (1 cópia, para ficar ao lado do computador; em cinza fica legível).
- [ ] Na véspera, abrir os três vídeos uma vez e pular para os minutos da folha (0:19, 0:24 e 0:25), para ver se o player do computador da sala aceita o pulo.

## Atualização de 11/12/2026, às 13h41: o reteste do plano B

- As três versões do computador (Katita, castração, nodulectomia) abriram sem internet com os arquivos de hoje, e os quatro vídeos (três do PR #127 e o do Gatito, do PR #129) decodificam inteiros. Tabela em `plano-b/teste-offline.md`, reteste de 11/12.
- **Na véspera, teste só isso:** os 4 links da v3 na rede da sala, as 3 versões do computador com o wi-fi desligado e os 4 vídeos. A linha do tempo, o corpo do estágio, a quimio e o Odisseu em HTML não estão na v3.
- **Katita:** a animação não para entre as etapas. Clique na etapa 3 e pause (espaço) no fim da 6, cerca de 51 s. **Castração e nodulectomia:** cada cena para; use a seta → para passar.
- A v3 relida no Canva às 13h41 (slides 1, 6, 7, 8, 11, 24, 27 e 29): as 8 correções da folha `correcoes-na-tela-v3` continuam por fazer.

## Atualização de 11/12/2026, às 19h41: todas as folhas numa tabela só

As folhas de papel foram aparecendo em atualizações separadas (09/12, 10/12 e 11/12). Esta tabela junta tudo e substitui as listas de impressão de cima. Foi conferida com o `roteiro-ensaio-12-12`: os dois agora dizem o mesmo.

| Folha (`ensaio/`) | Imprimir | Cópias | Sábado e domingo (ensaios) | Terça, 15/12 |
|---|---|---|---|---|
| `folha-cronometro-v3.pdf` | **hoje, 11/12** (versão de 11/12, 16h41: marcos 9:01, 14:34…) | 2 | uma, para anotar os dois ensaios | a outra, limpa, na mesa (refazer antes se a ordem dos slides mudar) |
| `folha-termos-v3.pdf` | hoje | 2 | uma sua, uma da pessoa de fora | não vai |
| `roteiro-ensaio-12-12.pdf` | hoje (**versão de 11/12, 19h41**) | 1 | é o roteiro dos dois dias | não vai |
| `respostas-de-emergencia.pdf` (frente) | hoje, rascunho; **segunda, 14/12**, a final | 1 + 1 | o rascunho fica com a pessoa de fora (bloco 3) | a final, no bolso |
| `respostas-de-emergencia-verso.pdf` | hoje, solta; segunda, no verso da final | 1 + 1 | responda à mão as 5 perguntas pessoais **antes** do sábado | no verso da final; copie à mão o que escreveu |
| `se-o-link-nao-abrir.pdf` | hoje (versão de 11/12, 16h41, com a ordem das abas no rodapé) | 1 | ao lado do computador, se um link travar | ao lado do computador |
| `correcoes-na-tela-v3.pdf` | opcional | 1 | ao lado do Canva, enquanto corrige | não vai |

**Hoje são 8 páginas** (9 com a das correções); **na segunda, 1 folha frente e verso** (mais o cronômetro limpo, se for refeito).

**O que o roteiro não dizia e agora diz** (o PDF foi refeito e continua em uma página, conferida em cinza):
- no bloco 2, que na Katita se clica na **etapa 3** e se pausa no fim da 6, e que um link parado por 15 s manda para a folha *Se o link não abrir*;
- na caixa da folha de emergência, que o **verso** é para responder à mão antes;
- no domingo, a **ordem das abas** do dia 15 (antes dizia "os três links"; são cinco abas com o Site) e o teste da tela cheia ao voltar ao Canva.

**Três números velhos corrigidos em outros lugares:**
- `ensaio-canva-v3.md`, slide 13: a indicação de cena ainda dizia "etapas 2, 3, 5 e 6, cerca de 48 s" (a tabela já estava certa); agora diz etapa 3 até o fim da 6, cerca de 51 s. Em "O que a conta mostra", os 3 links passam de 2 min 35 s para **2 min 39 s** e a Katita de 2 min 30 s para **2 min 34 s**.
- Neste checklist, no item dos vídeos: "Katita 48 s" → 51 s; e, em "Privacidade", a colagem como slide **30** na própria linha.

**Um ponto que fica para você:** em "No computador da sala", o item do cronômetro fala em "alguém avisando aos 15 min". Com a fala em cerca de 20 min 30 s, os 15 min caem perto do fim do slide 19 (marco 14:34). Se quiser um aviso que sirva de corte, os marcos da folha do cronômetro são mais úteis; o minuto do aviso depende do tempo da defesa, que a Fran ainda não confirmou.

**Para levar:**
- **Sábado:** roteiro, cronômetro, as 2 folhas dos termos, o rascunho da emergência, o verso já respondido, *Se o link não abrir*, caneta e celular para o cronômetro.
- **Terça, 15/12:** cronômetro limpo, emergência (frente e verso) no bolso, *Se o link não abrir* ao lado do computador, o pendrive (PDF e PPTX da v3, as pastas e os 4 vídeos, ver "Material" acima), água.

## Atualização de 11/12/2026, às 22h41: a conta dos tempos depois do ensaio

- **`ensaio/tempos-do-ensaio.html`** (abre no navegador, sem internet; também publicada como página privada no claude.ai, para abrir no celular): depois do ensaio de sábado, digite os 6 tempos ◆ da folha do cronômetro. A página mostra a diferença de cada trecho em relação ao previsto (verde até ±30 s; amarelo de 30 s a 1 min; vermelho acima de 1 min a mais; azul mais de 30 s a menos), projeta o total se o ensaio parou no meio e, com o tempo máximo da defesa, diz quantos itens da lista de corte da folha resolvem, na ordem da folha. O domingo tem a sua coluna.
- O tempo máximo fica em branco até a Fran confirmar. A reserva de 1 min é sugestão; mude se quiser.
- Não precisa imprimir.

**Atualização de 12/12, 7h41 (manhã do ensaio):** as folhas que você leva hoje (roteiro, cronômetro, termos, emergência frente e verso, *Se o link não abrir*) foram conferidas entre si e com a página `tempos-do-ensaio.html`: nenhum número em desacordo. Pode usar as que já imprimiu. Detalhes em `conferencia-respostas-ensaio.md`, parte 9.

**Atualização de 12/12, 10h41:** a cópia limpa do cronômetro para o dia 15 agora é uma folha própria, `folha-cronometro-dia15.pdf`, gerada a partir das escolhas que você fizer depois dos ensaios (`depois-do-ensaio.md`). Ela tem, em cada ◆, o horário de atraso e o que tirar dali para a frente. Hoje ela sai marcada **RASCUNHO**: não imprima até as escolhas chegarem. Se nada chegar até segunda, imprima a `folha-cronometro-v3.pdf` limpa, como estava previsto.

## Atualização de 12/12/2026, às 13h41: a v3 passou a 31 slides

Lido no Canva (somente leitura): a v3 foi salva hoje às 13h13 com **31 slides**. Entrou o **slide 30, o Gatito** (quatro fotos, "Figura 45 – O Gatito no gatil" e o "Obrigado!!"), e a **colagem passou a 31**. Também apareceram legendas "Figura 1" a "Figura 46" com "Fonte" em todas as imagens, a foto do **São Francisco** no slide 12 e os **dois raios-X** (antes e depois) no slide 13. A ordem de 1 a 29 não mudou, e os links continuam os mesmos quatro.

- **O que foi refeito:** `folha-cronometro-v3` (31 linhas; total **21:15**, com 0:45 estimados para o Gatito; o 6º ◆ agora é o fim do slide 31), `roteiro-ensaio-12-12` (o marco final), `tempos-do-ensaio.html`, `gerar-folha-dia15.py` e a folha do dia 15 (rascunho), `correcoes-na-tela-v3` e a tabela de `ensaio-canva-v3.md`. Os PDFs continuam em uma página.
- **Se você já imprimiu a folha do cronômetro:** some 0:45 só no último ◆ (20:30 → 21:15) e anote o Gatito entre o 29 e a colagem. Os outros cinco ◆ não mudam.
- **Na seção "Privacidade":** a colagem agora é o **slide 31**. As fotos do Gatito mostram o seu rosto; nenhuma tem tutor ou tela.
- As folhas dos termos, de emergência e *Se o link não abrir* não dependem dessa mudança.

> **12/12, 16h41:** a v3 foi salva de novo às 13h42, sem mudança no texto. As notas do apresentador continuam as de 07/12. Em `notas-apresentador-v3.md`, seção 4: a tabela de onde está cada figura (1 a 46), as notas que falam de fotos conferidas com as legendas (a do slide 13 continua a primeira a colar; a do 17 ganhou uma troca mínima) e uma proposta de nota para o slide 30, só com o tempo, as deixas e os fatos do seu material. Nada para imprimir.

> **12/12, 19h41:** as notas para colar no Canva estão num arquivo só, em ordem de slide e com o botão de copiar do GitHub: `notas-para-colar-v3.md` (cerca de 10 minutos, no domingo; a ordem de prioridade está no topo). A v3 foi salva às 16h42, sem mudança no texto nem nas notas. Achado: as notas que ficam como estão (19, 20, 22 e 23) prometem cerca de 1 min 40 s a mais do que a folha do cronômetro. Nada para imprimir.
>
> **12/12, 22h41:** a mesma coisa em `notas-para-colar-v3.html` e `.pdf` (4 páginas), para abrir no celular ao lado do Canva ou imprimir **só a página 1** (a lista com caixas para marcar). Opcional: não é uma das três folhas da defesa. A v3 foi salva de novo às 19h42, mas o texto dos 31 slides e as notas são os mesmos (nenhuma nota colada ainda).

> **13/12, 7h41:** domingo e segunda numa página só, em ordem: `plano-13-e-14-12.html` e `.pdf`. Começa pela pergunta "o ensaio de sábado aconteceu?" (caminho A, só a passada; caminho B, o roteiro de 12/12 inteiro, com as abas abertas antes), depois as correções e notas no Canva antes de ensaiar, o que mandar até as 19h e a véspera na ordem certa. **Correção neste checklist:** no "Checklist do dia 14/12", o PDF da v3 tem **31** páginas (não 30). A v3 foi lida às 7h41: mesmo texto e as notas ainda as de 07/12. Imprimir é opcional (serve para domingo e segunda).

> **Atualização de 13/12/2026, às 10h41.** A folha de emergência (frente e verso) foi conferida com os 31 slides da v3 (Canva lido às 10h41, sem mudança no texto nem nas notas desde 12/12). Na frente: "31 slides" no topo e a pergunta do Gatito passou do slide 26 para o **30**. No verso: a linha nova do **slide 12 (São Francisco, pergunta provável da professora Talita)**. As duas continuam em uma página cada; se já imprimiu, só reimprima se quiser essas duas linhas. A `se-o-link-nao-abrir` bate com a v3 (links dos slides 13, 17, 18 e 26 iguais; as três versões do computador estão no repositório; os três vídeos continuam só no PR #127).

> **Atualização de 13/12/2026, 13h41 — o pendrive.** A lista final, com os caminhos exatos e um link de download para cada arquivo, está em [`pendrive.md`](pendrive.md). Foi testada numa pasta isolada, sem internet: os três HTML abrem sozinhos, então **não é preciso copiar a pasta `estagio/` inteira** (o item "Material" acima vale para a v2). Cerca de 31 MB, mais o PDF e o PPTX do Canva.

**Atualização de 13/12, 19h41:** se os tempos do ensaio e as escolhas não chegarem até segunda, imprima a **`folha-cronometro-dia15-sem-ensaio.pdf`** (uma página, marcada PROVISÓRIA) no lugar da `folha-cronometro-v3.pdf` limpa. Ela já tem a coluna "Se atrasar aqui" em cada ◆ e usa o padrão seguro: cesariana no jeito A, nenhum corte feito antes, nenhum acréscimo e só os 3 termos do mínimo (fluidoterapia, côndilos, parvovirose). Total previsto: 21:39. Qualquer escolha sua no `folha-dia15-escolhas.json` vale por cima do padrão; com todas feitas, volta a valer a `folha-cronometro-dia15.pdf`.

**Achado de 13/12, 19h41:** o PDF que você mandou à Fran às 18h33 de 13/12 é a v3 salva às 18h21. Relida no Canva (somente leitura), ela ainda tem na tela as linhas de `correcoes-na-tela-v3` (entre elas "Banca: [a confirmar]" em laranja na capa). Se você corrigir o Canva antes do dia 15, a cópia da Fran fica diferente da que você vai projetar: decidir se manda a versão nova a ela. **[decisão sua]**

**Atualização de 13/12, 22h41:** a v3 relida no Canva (somente leitura): salva às 19h57, mas o texto da tela e as notas são os mesmos de 12/12. Se você corrigir a tela na segunda e baixar o PDF novo, mande-o à Fran respondendo ao e-mail de domingo (18h33): texto pronto em `mensagem-para-a-fran.md`. O `plano-13-e-14-12` (página da segunda) agora aponta para a folha provisória, para a pasta `DEFESA-15-12/` de `pendrive.md` e para esse envio; o `montar-pendrive.sh` passou a copiar também a folha provisória.

**Atualização de 14/12, 7h41 (véspera):** conferência final em [`conferencia-vespera-14-12.md`](conferencia-vespera-14-12.md): a v3 no Canva continua com a tela de 12/12 (salva às 3h30, sem mudança no texto nem nas notas); os arquivos dos links 17, 18 e do Site existem no GitHub; o pendrive foi montado de novo e as três animações abriram sem internet, sem erros; os 4 vídeos e as 5 folhas estão inteiros. No fim, a lista do que fazer hoje, em ordem.
