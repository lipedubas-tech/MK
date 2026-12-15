# Conferência final da véspera — segunda, 14/12/2026, 7h41

Feita pela execução agendada, antes de você acordar, para a defesa de amanhã.
Nada foi alterado no Canva, nas animações, nos vídeos, no site ou nas informações puras.

## Resumo em três linhas

1. **Tudo o que depende do repositório está pronto:** os links 17, 18 e o "Site" apontam para arquivos que existem; o pendrive foi montado de novo hoje e abre **sem internet**.
2. **O Canva continua como em 12/12:** a v3 foi salva às 3h30 de hoje, mas a tela e as notas são as mesmas. As 8 correções de `correcoes-na-tela-v3` ainda estão por fazer (a capa mostra "Banca: [a confirmar]").
3. **Só você consegue testar hoje:** os 4 links na rede da sala (daqui, os sites do meio do caminho são bloqueados) e baixar o PDF e o PPTX do Canva **depois** de corrigir a tela.

## 1. A v3 no Canva (somente leitura, 7h41)

- 31 slides, salva às 3h30 de 14/12. Texto da tela e notas iguais aos de 12/12 e 13/12 (notas de 07/12; 30 e 31 sem nota).
- Na tela, continuam: "Banca: [a confirmar]" e "Profa. Dra." na capa; "Fonte: O autor, 2026." nas fotos da Yasmin (slides 6 a 8); "três sessões" no 24; "Riviere" sem acento no 27; "À Minha mãe" no 29.
- Os 4 links da tela são os mesmos de `checklist-vespera.md` (13, 17, 18 e "Site" no 26).
- **Lembrete:** a Fran tem o PDF de 13/12 (18h33), igual à tela de agora. Se corrigir hoje, a resposta pronta está em `mensagem-para-a-fran.md`. **[decisão sua]**

## 2. Os links (teste daqui)

| Slide | O que foi conferido hoje | Resultado |
|---|---|---|
| 13 Katita | site externo (chatgpt.site) | **não testável daqui** (bloqueado). Teste na rede da sala. |
| 17 Castração | `modelos-3d.html` no commit fixo `44875d5` existe no GitHub (resposta 200 em 0,2 s); aberto com o modelo do commit `c8cc38b` | ✅ a gata na tela, cena 1 de 11, sem erros |
| 18 Nodulectomia | a mesma página, `#nodulectomia` | ⚠️ igual a 07/12 e 08/12: aqui fica em "Carregando" porque a biblioteca 3D vem do cdnjs, bloqueado nesta máquina. Com internet comum deve abrir, mas é o link mais frágil: **teste na sala** e deixe o vídeo pronto. |
| 26 Site | `site-mundo-animal/site/index.html` no branch principal (o "HEAD" do link é esse branch, conferido) | ✅ existe; a última mudança no site é de 30/11, então é a mesma versão testada em 08/12. Lembre de esconder as marcas "a confirmar" (botão no canto). |

Os sites do meio do caminho (htmlpreview, raw.githack, chatgpt.site, cdnjs) continuam bloqueados daqui. **Nenhum link quebrou por causa do repositório.**

## 3. O pendrive, montado de novo hoje

`bash estagio/defesa/ensaio/montar-pendrive.sh <destino>` gerou os 12 arquivos de `pendrive.md`:

- **Animações (abertas sem internet, Chromium 1280 × 720):** Katita abre em "1. O caso" em poucos segundos (clique em "2. A cirurgia" e vá à etapa 3); castração com a gata na tela; nodulectomia com o cão na tela, cena 1 de 10. **0 pedidos à internet e 0 erros nas três.**
- **Vídeos:** katita 1:26, castração 1:59, nodulectomia 1:58, gatito 0:05 (os branches dos PRs #127 e #129 continuam lá).
- **Folhas:** as 5 em PDF, uma página cada. A do cronômetro do dia continua RASCUNHO; sem os tempos do ensaio, **leve a `folha-cronometro-dia15-sem-ensaio.pdf` (PROVISÓRIA, 21:39)**.
- Falta só o que vem do Canva: o PDF e o PPTX da v3, na raiz.

## 4. O que fazer hoje, na ordem

1. [ ] Corrigir a tela no Canva (`correcoes-na-tela-v3.pdf`; as 4 que só dependem de você levam cerca de 10 min).
2. [ ] Baixar a v3 em PDF (31 páginas) e PPTX **depois** de corrigir.
3. [ ] Se corrigiu: responder à Fran com o PDF novo (`mensagem-para-a-fran.md`).
4. [ ] Montar o pendrive (`pendrive.md` ou o script) e pôr o PDF e o PPTX na raiz.
5. [ ] Na rede que vai usar: abrir os links 13, 17, 18 e o Site; no Site, clicar uma vez em "Itens a confirmar".
6. [ ] Imprimir: emergência (frente e verso), *Se o link não abrir* e a folha do cronômetro (a provisória, se os tempos não chegarem).
7. [ ] Se quiser a folha do dia com os seus tempos: mande os 6 ◆ e as escolhas até as 19h.

## 5. Reconferência das 10h41

- **Canva (somente leitura):** a v3 foi salva às 7h42, mas o texto dos 31 slides e as notas são os mesmos das 7h41. As 8 correções de `correcoes-na-tela-v3` continuam por fazer: "Banca: [a confirmar]" e "Profa. Dra." na capa, "Fonte: O autor, 2026." nos slides 6 a 8, "três sessões" no 24, "Riviere" no 27, "À Minha mãe" no 29.
- **Links:** os arquivos por trás dos slides 17, 18 e "Site" continuam no GitHub (`modelos-3d.html` no commit `44875d5`; `site-mundo-animal/site/index.html` no branch principal, sem mudança). Os branches dos PRs #127 e #129, de onde saem os vídeos do pendrive, continuam lá.
- **E-mail:** nenhuma mensagem sua nem da Fran desde a manhã. Os tempos do ensaio e as escolhas não chegaram, então a folha do dia 15 continua sendo a **provisória** (`folha-cronometro-dia15-sem-ensaio.pdf`, 21:39).
- Nada novo foi criado: a lista da seção 4 continua valendo, na mesma ordem.

## 6. Reconferência das 13h41

- **Canva (somente leitura):** a v3 foi salva às 10h42, mas a capa e os slides 24, 27 e 29 têm o mesmo texto da manhã: "Banca: [a confirmar]" e "Profa. Dra." na capa, "três sessões" no 24, "Riviere" no 27, "À Minha mãe" no 29. As 8 correções de `correcoes-na-tela-v3` continuam por fazer.
- **Links:** `modelos-3d.html` no commit `44875d5` e o arquivo do Site no branch principal continuam no GitHub, sem mudança. Os branches dos PRs #127 e #129 também continuam lá.
- **E-mail:** nenhuma mensagem sua nem da Fran desde a manhã. A folha do dia 15 continua sendo a **provisória** (`folha-cronometro-dia15-sem-ensaio.pdf`, 21:39).
- Nada novo foi criado: a lista da seção 4 continua valendo. Se for corrigir a tela, o melhor é fazer isso agora à tarde, para dar tempo de baixar o PDF e o PPTX, montar o pendrive e, se quiser, mandar o PDF novo à Fran.

## 7. Reconferência das 16h41

- **Canva (somente leitura):** a v3 foi salva às 13h42 (logo depois da leitura da execução anterior), mas a capa e os slides 6, 24, 27 e 29 têm o mesmo texto da manhã: "Banca: [a confirmar]" e "Profa. Dra." na capa, "Fonte: O autor, 2026." nas fotos da Yasmin, "três sessões" no 24, "Riviere" no 27, "À Minha mãe" no 29. As 8 correções de `correcoes-na-tela-v3` continuam por fazer.
- **Links:** `estagio/defesa/modelos-3d.html` no commit `44875d5` continua no GitHub (conferido pela API); o arquivo do Site continua no branch principal. Os branches dos PRs #127 e #129 também continuam lá.
- **E-mail:** nenhuma mensagem sua nem da Fran hoje. A folha do dia 15 continua sendo a **provisória** (`folha-cronometro-dia15-sem-ensaio.pdf`, 21:39).
- Nada novo foi criado. Faltam poucas horas: se não for corrigir a tela, a v3 como está funciona (a única marca que aparece para a banca é "[a confirmar]" na capa; dá para dizer o nome da banca em voz alta). Os passos 2 a 6 da seção 4 (baixar PDF e PPTX, pendrive, testar os links na sala, imprimir) valem com ou sem correção.

## 8. Reconferência das 19h41

- **Canva (somente leitura):** a v3 foi salva às 18h22, mas a capa e os slides 6, 24, 27 e 29 têm o mesmo texto da manhã: "Banca: [a confirmar]" e "Profa. Dra." na capa, "Fonte: O autor, 2026." nas fotos da Yasmin, "três sessões" no 24, "Riviere" no 27, "À Minha mãe" no 29. As 8 correções de `correcoes-na-tela-v3` continuam por fazer.
- **Links:** `estagio/defesa/modelos-3d.html` no commit `44875d5` continua no GitHub (conferido pela API); `site-prototipo/index.html` continua no branch principal. Os branches dos PRs #127 (`5166418`) e #129 (`7506016`) também continuam lá.
- **E-mail:** nenhuma mensagem sua nem da Fran hoje. Passou das 19h sem os tempos do ensaio: a folha de amanhã fica sendo a **provisória** (`folha-cronometro-dia15-sem-ensaio.pdf`, 21:39).
- Nada novo foi criado. Para esta noite, o mínimo da seção 4: baixar da v3 o PDF e o PPTX (do jeito que estiverem), rodar o pendrive, imprimir a folha provisória e dormir cedo. Se a capa ficar com "[a confirmar]", dizer o nome da banca em voz alta na abertura.

## 9. Reconferência das 22h41 (a última antes da defesa)

- **Canva (somente leitura):** a v3 foi salva às 19h57, mas a capa e os slides 6, 24, 27 e 29 têm o mesmo texto da manhã: "Banca: [a confirmar]" e "Profa. Dra." na capa, "Fonte: O autor, 2026." nas fotos da Yasmin, "três sessões" no 24, "Riviere" no 27, "À Minha mãe" no 29. As 8 correções de `correcoes-na-tela-v3` continuam por fazer.
- **Repositório:** nenhum commit novo seu desde as 19h41; os PRs abertos são os mesmos (#1, #125, #127, #129).
- **E-mail:** nenhuma mensagem sua nem da Fran hoje. A folha de amanhã é a **provisória** (`folha-cronometro-dia15-sem-ensaio.pdf`, 21:39).
- Nada novo foi criado. **Amanhã de manhã, antes de sair:** se ainda não baixou, baixar da v3 o PDF e o PPTX do jeito que estiverem e pôr no pendrive; levar a folha de emergência e a provisória; abrir os links 13, 17, 18 e o Site na rede da sala antes de começar. Se a capa continuar com "[a confirmar]", dizer o nome da banca em voz alta na abertura.

## 10. Reconferência das 7h41 de 15/12 (dia da defesa)

- **Canva (somente leitura):** a v3 foi salva de madrugada (cerca de 3h30), mas a capa e os slides 6, 24, 27 e 29 têm o mesmo texto de ontem: "Banca: [a confirmar]" e "Profa. Dra." na capa, "Fonte: O autor, 2026." nas fotos da Yasmin, "três sessões" no 24, "Riviere" no 27, "À Minha mãe" no 29. A v3 funciona como está.
- **Repositório:** nenhum commit novo seu desde a execução das 22h41; os PRs abertos são os mesmos (#1, #125, #127, #129). `modelos-3d.html` no commit `44875d5` continua no GitHub.
- **E-mail:** nenhuma mensagem sua nem da Fran desde ontem à noite. A folha de hoje é a **provisória** (`folha-cronometro-dia15-sem-ensaio.pdf`, 21:39).
- **Antes de sair:** PDF e PPTX da v3 no pendrive (se ainda não estão); folha de emergência e a provisória impressas; na sala, abrir os links 13, 17, 18 e o Site antes de começar; se a capa continuar com "[a confirmar]", dizer o nome da banca em voz alta na abertura. Boa defesa.
