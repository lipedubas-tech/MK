# Lista de slides da apresentação nova

> Montada bloco a bloco com o Felipe, a partir de 29/11/2026. Cada bloco só vai para o `.pptx` depois de aprovado aqui.
> As regras estão em `.claude/skills/academic-pptx/ADAPTACAO-MK.md`:
> - título curto de tema e uma ideia por slide, com a frase na fala (29/11);
> - de 15 a 25 palavras na tela, e a fala nas notas;
> - nada inventado, e o que é clínico fica `[a confirmar]`.
>
> **Regras do modelo do IFC** (slide "Orientações"): título em Arial, texto em Calibri, nenhum texto abaixo de 16 pt.
>
> **Os slides próprios do modelo** (informações do estagiário, área do estágio, atividades realizadas, dificuldades e considerações finais) mantêm o título do modelo. São fichas que a banca lê, então não seguem o limite de palavras.

---

## No Canva (desde 29/11)

O Felipe passou a ver e apresentar a defesa no Canva, porque o PowerPoint deste notebook está sem licença.
- **O design:** "Defesa-de-Estagio-Felipe-v2.pptx" (id `DAHcTytEGtc`), na conta Canva do Felipe. Foi importado do `.pptx` gerado por `montar.py`, pelo Chrome.
- **O que veio na importação:** o modelo do IFC, as fotos e as notas da fala de cada slide.
- **Os próximos blocos:** cada um é gerado e importado à parte e depois juntado a esse design. Assim, o que o Felipe ajustar à mão no Canva não se perde.
  - Para gerar só um bloco: `python montar.py --so B`, que grava `Defesa-bloco-B.pptx`, fora do git.
  - **Bloco B no Canva:** o design "Defesa-bloco-B.pptx" (id `DAHcT1grHrw`). Espera o Felipe aprovar para juntar ao principal.

## Bloco A: Parte 1, a clínica (8 slides, cerca de 6 min)

Fontes: `parte1-clinica/esboco.md`, `parte1-clinica/atividades-contagem.md` e as defesas orientadas pela Fran (pasta "Relatório de Estágio Curricular" do IFC, nº 83 e 85).

**Revisto em 29/11, a pedido do Felipe:**
- **Títulos curtos, de tema.** A frase de cada slide foi para a fala.
- **O histórico do Rangel fica, com a foto da fachada** no lugar da foto da cirurgia.
- **As atividades realizadas ficam sem números.**

| # | Título | Na tela | Tempo |
|---|---|---|---|
| A1 | **Capa** (modelo) | O logo do curso; a orientadora (Profa. Dra. Franciele de Oliveira), a banca `[a confirmar]`, a supervisora, o local e a data `[a definir]` | 0:15 |
| A2 | Histórico da clínica | A fachada (foto da Yasmin) e duas marcas: "2005: o Rangel abre um consultório de pequenos animais" e "hoje: deixou as consultas, mas ainda opera" | 1:00 |
| A3 | Informações do estagiário (modelo) | A ficha do modelo, em duas colunas, sem foto. O site fica `[a confirmar]` | 0:30 |
| A4 | Área na empresa onde foi realizado o estágio (modelo) | A ficha, com a carga horária e o setor `[a confirmar]`, e os quadros "28/10 a 07/12" e "8h às 18h" | 0:30 |
| A5 | Serviços da clínica | 6 fotos: consulta (você com o filhote de 25/11 no consultório), cirurgia, exame de sangue, exame de imagem (raio-X de 23/11 sem nomes), vacina, banho e tosa | 1:00 |
| A6 | Infraestrutura | 6 fotos: recepção, consultório, internamento, espera e pesagem, pet shop, sala de cirurgia | 0:50 |
| A7 | Equipamentos | Raio-X, ultrassom (sem rostos), analisador e microscópio. Embaixo: as autoclaves e a geladeira de vacinas | 1:00 |
| A8 | Atividades realizadas (modelo) | "Sempre sob supervisão" e 6 quadros sem números: clínica médica (com as eutanásias), cirurgia, diagnóstico, terapias, prevenção e rotina. As contagens ficam nas notas | 1:00 |

Todas as fotos levam "Fonte: O autor, 2026.", no formato das defesas de referência.

**Fala de saída do bloco** (A8): "Desses, escolhi os casos que mais me ensinaram."

**Notas de cada slide:** a fala do esboço e do protótipo. O que não está confirmado aparece nas notas como `A CONFIRMAR`, por exemplo o ano em que o Rangel deixou as consultas e se a foto de 18/11 pode ir para a banca (pendência 14).

**Decisões deste bloco:**
- [x] **29/11:** a fachada (A2), a recepção e o pet shop (A6) usam as fotos da Yasmin. Se chegarem fotos suas até 07/12, elas entram no lugar.
- [x] **29/11:** as fotos da Yasmin levam "Fonte: O autor". O Felipe confirmou depois de ver o risco (a defesa dela é do mesmo campus). Isso substitui a proposta de 24/11.
- [ ] A carga horária semanal e total, e o nome do setor (A3). Ficam `[a confirmar]` até ele responder.
- [x] **29/11:** as 2 eutanásias entram no A8, no quadro "Clínica médica". A grade de números saiu.
- [x] **29/11:** a história (o Rangel) vem logo depois da capa, antes das fichas da clínica, com a foto da fachada.
- [x] **29/11:** os títulos são curtos, de tema, como nas defesas orientadas pela Fran. A frase vai para a fala.

**Situação:** montado em 29/11 e refeito no mesmo dia com os títulos curtos. Espera o Felipe ver no PowerPoint.

---

## Bloco B: a abertura dos casos (2 slides, cerca de 1 min 30 s)

Fontes: roteiro, blocos 2 e 3; `corpo-do-estagio/`; o slide extra 1 do protótipo; o diário de 28/10 (`informacoes-do-estagio.md`, linhas 112 a 115).

| # | Título | Na tela | Tempo |
|---|---|---|---|
| B1 | Casos acompanhados | **Opção 1, o corpo do estágio:** o cão e o gato de perfil, com um ponto em cada lugar do corpo onde houve um caso. **Opção 2, uma lista simples:** os casos que vão ser apresentados, em ordem de data, cada um com uma foto pequena | 0:45 |
| B2 | O primeiro dia (28/10) | Três quadros, sem foto de animal morto: a pastora alemã que já estava morta quando você chegou; o golden que morreu no ultrassom, com a família presente; o cão idoso, com a eutanásia depois de uma longa conversa com a dona. Embaixo, a sua anotação do dia: "o trabalho do veterinário é quase mais com humanos do que com animais" | 0:45 |

**Cuidado com a opção 1:** a silhueta do cão vem do modelo 3D `cao.glb`, cuja origem e licença não estão registradas (pendência 19). A do gato é CC BY 4.0 e pede crédito na tela. Sem confirmar a do cão, a opção 2 é a segura.

**Decisões deste bloco:**
- [x] **29/11:** B1 é a lista simples dos casos, cada um com uma foto pequena.
- [x] **29/11, os casos que entram** (pendências 4, 25 e 26), em ordem de data:
  - Katita (29/10);
  - criocirurgia (05/11);
  - quimioterapia (12/11);
  - castrações, com os fetos (11/11 e 17/11);
  - nodulectomia (17/11);
  - esporotricose (28/10 e 18/11);
  - fecaloma (18/11);
  - os filhotes e a eutanásia (19/11);
  - o filhote com parvovirose (25/11);
  - o coelho com miíase (25/11);
  - a cadela de 17 anos (de 29/10 a 25/11).

  **O Bob sai.**
- **Atenção ao tempo:** sem o Bob e com os três casos novos, a conta do roteiro passa de 26 para cerca de 29 min. O ensaio diz o que corta (a lista de corte do roteiro continua valendo).

---

## Bloco C: a Katita (4 slides, cerca de 3 min 30 s)

Fontes: roteiro, bloco 4; `roteiro/fala-completa.md` (Katita, de a até e); `informacoes-do-estagio.md` 4.1; `fotos/dia-26-11/LEIAME.md`. As imagens vêm de `katita-3d/img/`, já recortadas sem nomes.

| # | Título | Na tela | Tempo |
|---|---|---|---|
| C1 | Katita: a fratura | Raio-X de antes (26/10) e o desenho da fratura em Y; embaixo, paciente (cadela SRD, 7 anos, 35 kg, atropelada) e lesão | 0:45 |
| C2 | Katita: a cirurgia | O acesso ao cotovelo e a placa no osso; ao lado, "mais de 4 h" com o Thiago, o acesso e a fixação | 0:45 |
| C3 | Katita: a cirurgia em 3D | **Ao vivo:** Alt+Tab para o navegador (`abrir-katita.cmd`), nas etapas 2, 3, 5 e 6. Na tela do slide ficam as 4 capturas, como plano B | 1:15 |
| C4 | Katita: depois da cirurgia | Raio-X de depois (29/10), raio-X de 30 dias (26/11) e a Katita em 26/11; "ainda não apoia a pata; fisioterapia recomendada" | 0:45 |

**Falta:** o vídeo de reserva da Katita (etapas 2, 3, 5 e 6), num slide oculto logo depois do C3. Entra na etapa dos vídeos.

**No Canva:** o design "Defesa-bloco-C.pptx" (id `DAHcUAu1VTc`). Espera o Felipe aprovar para juntar ao principal.

---

## Bloco D: criocirurgia e quimioterapia (4 slides, cerca de 3 min 30 s)

Fontes: roteiro, blocos 6 e 7; `roteiro/fala-completa.md`; `informacoes-do-estagio.md` 4.3 e 4.4; `estagio/quimioterapia/LEIAME.md`.

| # | Título | Na tela | Tempo |
|---|---|---|---|
| D1 | Criocirurgia | O spray sobre a lesão e o criocautério (recortado sem o rosto de quem segura o cão); 05/11, melanoma pequeno na pele do traseiro, a técnica e o que esperar em casa | 1:00 |
| D2 | Quimioterapia | O frasco de doxorrubicina e a contenção com proteção; 12/11, cão de 17 anos com sarcoma, a cada 21 dias, 7 meses com a oncologista | 0:45 |
| D3 | Quimioterapia: a aplicação | A seringa no acesso; "seringa, e não bolsa" (ele arrancava o acesso), vesicante, proteção | 0:45 |
| D4 | Quimioterapia: por que 21 dias | **Vídeo** da animação (37 s, `videos/quimio.mp4`): a abertura e a cena do intervalo | 1:00 |

**O vídeo:** gravado por `gravar-videos.cjs` (`videos/quimio.mp4`, 0,7 MB). Na importação, o Canva trouxe o vídeo junto.

**No Canva:** o design "Defesa-bloco-D.pptx" (id `DAHcUJjBTsk`). Espera o Felipe aprovar para juntar ao principal.
