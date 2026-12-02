# Site da Mundo Animal: versão de produção (começo em 26/11/2026)

Pedido do Felipe em 26/11: começar a produção do site com o material coletado do Instagram (`../dados-instagram/`, `../identidade-visual/`), inspirado no site do Hospital Veterinário Criciúma (`../../estagio/defesa/site-prototipo/referencia-hospital-criciuma.md`). Prioridades: **identidade visual** e **intuitividade**. Como no site de Criciúma, a **profissional em primeiro plano e as instalações ao fundo**: a foto da Tamiris no pet shop, recortada do reel do Cartão Fidelidade.

**Ainda não está publicado em lugar nenhum.** O protótipo anterior continua em `estagio/defesa/site-prototipo/` (não foi mexido).

## Como abrir

Abra `index.html` no navegador, no computador ou no celular, e mantenha a pasta inteira junta (`css/`, `js/`, `img/`). Sem internet a página funciona; só a letra dos títulos vira a do sistema e o mapa não carrega.

Prévias, na versão limpa (sem as marcações amarelas): `previa-computador.png`, `previa-celular.png` e `previa-pagina-inteira.jpg`.

## Itens a confirmar (botão amarelo no canto)

Tudo o que ainda depende da clínica aparece **marcado em amarelo**. O botão "Itens a confirmar" no canto inferior esquerdo mostra ou esconde as marcações. Escondidas, a página fica como ficaria publicada: é a versão para mostrar à Tamiris. Para publicar, tire `class="revisao"` da primeira linha do `index.html` e apague o botão `.alternar-revisao`.

## Identidade visual

| Elemento | De onde vem | No site |
|---|---|---|
| Verde-musgo `#1f3315` e dourado `#b09759` | Emblema atual (globo com o cão) | Abertura, cartão fidelidade e rodapé; anel dourado em volta das fotos |
| Globo com meridianos | O "mundo" do emblema | Desenhado em dourado atrás da foto da abertura (a linha se desenha ao abrir a página) |
| Verde `#068d50` e ícones amarelos em círculo verde | Capas dos destaques do Instagram | Faixa de diferenciais e ícones dos serviços |
| Verde vivo `#39be34` | Post "Nossos serviços" | Só no botão do WhatsApp sobre o verde-musgo, com texto verde-musgo |
| Creme `#eee5cd` | Fundo do emblema | Arco atrás do casal na abertura e seção "Desde 2005", a última da página |
| Patinhas verde-água | Fundo dos posts | Fundo da seção de serviços |
| Painel xadrez verde e branco | Painel do "Pet do dia" | Fundo da seção "Pet do dia", em tom claro |
| Marcellus (títulos) e Nunito (texto) | Serifada romana do emblema e sans arredondada dos posts | Google Fonts |

Cores e letras são aproximações (ver `../identidade-visual/identidade-visual.md`). O emblema no topo é um recorte da foto de perfil do Instagram (baixa resolução): **trocar pelo logo em vetor** quando a clínica mandar.

## Seções (de cima para baixo)

1. **Barra de contato:** WhatsApp, endereço e Instagram, sempre no topo (como em Criciúma).
2. **Menu fixo:** Serviços, Estrutura, Equipe, Dúvidas, Contato e o botão **Agendar horário**. No celular vira o botão "Menu".
3. **Abertura:** "Quem é da família é cuidado aqui.", botões **Chamar no WhatsApp** e **Agendar horário**, o telefone para quem prefere ligar e o casal recortado, sem fundo, na frente de um arco creme com contorno dourado, com as cabeças saindo do arco (trocado em 28/11; antes era a foto da Tamiris), e a etiqueta "Peça o seu cartão fidelidade". No celular, a foto aparece logo depois do título.
4. **Diferenciais:** exames de sangue na clínica, raio-X e ultrassom, internação, banho e tosa, busca e entrega.
5. **O que o seu pet precisa hoje?** O visitante toca na necessidade e sai com a mensagem de WhatsApp pronta (ou vai para o agendamento com o serviço já escolhido).
6. **Serviços:** clínica veterinária e pet shop e estética, com os produtos e marcas que aparecem nos reels.
7. **Por dentro da clínica:** 9 ambientes num mosaico; tocar abre a foto maior.
8. **Quem cuida do seu pet:** Tamiris, Dra. Cláudia e Dr. Rangel.
9. **Cliente da casa ganha mais:** o cartão fidelidade (desenhado com carimbos de patinha) e o primeiro banho grátis com a vacinação completa.
10. **Pet do dia:** convite para seguir o Instagram.
11. **Agendar horário:** o formulário do protótipo, agora com a opção de busca e entrega no banho e tosa.
12. **Dúvidas frequentes:** 6 perguntas.
13. **Venha nos visitar:** endereço, WhatsApp, telefone fixo, horário, **Como chegar** e o mapa do Google.
14. **Desde 2005 no centro de Sombrio:** a fachada e a história (com o Rangel). Fica por último, a pedido do Felipe (26/11), logo antes do rodapé.
15. **Rodapé** e o **botão fixo do WhatsApp** em todas as telas.

## Fotos (`img/`)

| Arquivo | Origem |
|---|---|
| `abertura-recorte.png` | Foto do casal enviada pelo Felipe por WhatsApp em 28/11, **sem fundo** (PNG transparente). O fundo foi tirado no Chrome do Felipe com o modelo de recorte da IMG.LY (`@imgly/background-removal`), sem mandar a foto para fora do computador. Cortada na altura das coxas, que encostam no fim da abertura. Tratada em seguida: a borda perdeu a cor clara do tijolo (o contorno pega a cor do interior e fecha meio pixel), mais nitidez leve, contraste +7% e saturação +6%. A foto veio pelo WhatsApp (768 px); **se a clínica mandar o original como documento, o recorte fica mais nítido**. Para publicar, vale converter para WebP (hoje são 830 KB) |
| `bf-loja.jpg` | Recorte de `pet-shop.jpg` (arara de roupinhas e expositor de petiscos) para a seção da Black Friday |
| `equipe-tamiris.jpg` | Captura do reel do Cartão Fidelidade enviada pelo Felipe em 26/11 (recortada sem a barra do celular e sem a legenda). Desde 28/11 só o rosto aparece, na equipe; `equipe-tamiris.jpg` ficou guardada caso a abertura volte a ser ela |
| `fachada.jpg` | Foto enviada pelo Felipe em 26/11 (866 px de largura). Mostra também a placa lateral com os telefones. Se veio do Google Maps, confirmar quem tirou antes de publicar |
| `recepcao.jpg`, `pet-shop.jpg`, `sala-de-espera.jpg`, `raio-x.jpg`, `centro-cirurgico.jpg`, `banho-e-tosa.jpg` | Fotos cedidas, tiradas da defesa da Yasmin (2025), que dispensou o crédito |
| `consultorio.jpg`, `laboratorio.jpg` | Fotos do Felipe no estágio (`estagio/fotos/dia-24-11/`, `geral/`) |
| `internacao.jpg` | Filhotes comendo na baia, foto do Felipe escolhida por ele para a internação (26/11) |
| `pet-*.jpg` | Fotos de exemplo do estágio, as mesmas do protótipo |
| `emblema.png`, `favicon.png`, `apple-touch-icon.png` | Recorte circular da foto de perfil do Instagram |

O letreiro da fachada ainda tem o logo antigo (filhote de golden); o site usa o emblema novo. Não foi preciso baixar nada do Instagram.

## Black Friday (27/11, refeita em 28/11)

Pedido do Felipe: mostrar à dona, na segunda (30/11), como a Black Friday ficaria no site. Desenhada com a taste-skill. Os dados vêm do cartaz dos stories (`../dados-instagram/black-friday-2026.md`): **Primeira Black Friday Mundo Animal, até 70% em itens selecionados, sexta e sábado, 27 e 28 de novembro**.
- **Faixa preta no topo:** "Black Friday · até 70% em itens selecionados, 27 e 28 de novembro · Ver as ofertas". No celular fica só "Black Friday · Ver as ofertas".
- **Aba no menu:** "Black Friday", com um ponto dourado, antes de Serviços. Some entre 901 e 1180 px de largura, onde o menu não cabe; ali a faixa do topo leva à seção.
- **Seção "Black Friday"** logo depois dos diferenciais, em preto liso e dourado (o dourado do emblema, como no cartaz): "A primeira da Mundo Animal", o **70%** bem grande, quando e horário, os setores da loja, o botão **Ver as ofertas no WhatsApp** e o link **Como chegar à loja**. Ao lado, a foto do pet shop, que "revela" do cinza para a cor uma vez quando entra na tela (o momento `picture-develops` da taste-skill, refeito em `js/site.js` para funcionar abrindo o arquivo direto; com movimento reduzido a foto já aparece pronta).
- **Some sozinha em 08/12** (atributo `data-ate` na faixa, no item do menu e na seção). A data ficou depois da demonstração de propósito; numa campanha de verdade, ponha o dia seguinte ao fim.
- **A confirmar (marcado em amarelo):** quais itens entram e os preços. Os setores ("Roupinhas", "Peitorais e coleiras", "Brinquedos", "Caminhas", "Rações") são os do pet shop no Instagram e nos vídeos da Black Friday, não uma lista de ofertas.
- **Vídeo:** se a clínica mandar o vídeo dos stories, ele pode entrar no lugar da foto (`.bf-foto`), como `<video src="img/black-friday.mp4" controls playsinline poster="img/bf-loja.jpg"></video>`.
- As prévias (`previa-*.png`, `previa-pagina-inteira.jpg`) são de antes de 28/11: ainda mostram a Tamiris na abertura e a versão antiga da seção.

## Correções do Felipe (26/11)

- A clínica **não faz anestesia inalatória**: saiu do texto das cirurgias, que agora diz "Das mais simples às mais complexas, com todo o cuidado e monitoração".
- **Fluidoterapia é o soro:** ficou só "soro" na internação.
- **Especialistas:** novo item, "vários especialistas cadastrados na clínica", com quimioterapia e ortopedia.
- **Banho e tosa, rações e medicações:** textos novos ("os melhores shampoos e condicionadores", "todas as linhas de ração", "medicações para todas as situações, em opções que cabem no seu bolso"). Os nomes de marcas saíram.
- **Equipe:** a Cláudia ficou só como clínica geral, e o Thiago saiu. Em 28/11, a foto da Tamiris saiu da equipe (ficou a inicial, como os outros).
- **Horário:** de segunda a sexta, das 8h às 12h e das 13h às 18h; sábado, das 8h às 12h; domingo fechado. Está no contato, na barra do topo, nos horários do agendamento e nos dados para o Google.

## Antes de publicar: o que a clínica precisa confirmar

- **Tamiris:** a função dela e a autorização para usar a foto e o nome.
- **Foto da abertura (casal):** os nomes, para o texto alternativo (hoje "Casal da Mundo Animal"), e a autorização dos dois.
- **Veterinários:** autorização, fotos de rosto e CRMV de cada um; **responsável técnico** com CRMV no rodapé.
- **Urgências:** a clínica atende fora do horário? Se sim, vale uma faixa como a de Criciúma.
- **Telefone fixo (48) 3533-4232:** lido na placa da fachada de 2025.
- **Ano de abertura:** o Instagram diz "22 anos"; desde 2005 seriam 21.
- **Texto da história:** aprovação do Rangel.
- **Cartão fidelidade:** como funciona (carimbos e prêmio). O desenho com 10 carimbos é ilustrativo.
- **Primeiro banho grátis com vacinação completa:** a promoção de nov/2025 ainda vale?
- **Especialistas:** a lista completa das áreas (hoje o site cita quimioterapia e ortopedia).
- **Busca e entrega:** área atendida e se há taxa.
- **Orientações e respostas das dúvidas:** revisão da veterinária.
- **Agendamento:** dias e horários reais e para onde vão os pedidos (as opções estão no LEIAME do protótipo). Hoje só o WhatsApp chega à clínica.
- **Fotos de pacientes:** trocar as de exemplo por fotos do Instagram, com autorização dos tutores.
- **Perfil no Google** com avaliações (o link já está no site).

## Para publicar (quando a clínica aprovar)

O site é estático (HTML, CSS e JS, sem servidor). Dá para publicar de graça no GitHub Pages, Netlify ou Cloudflare Pages, com um domínio como `mundoanimalsombrio.com.br` (registro no Registro.br, cerca de R$ 40 por ano).

### GitHub Pages (preparado em 29/11)

O workflow `.github/workflows/site-mundo-animal.yml` publica esta pasta (só `index.html`, `css/`, `js/` e `img/`; as prévias e este LEIAME ficam de fora) toda vez que ela muda no branch principal, ou à mão pela aba **Actions > Publicar site Mundo Animal > Run workflow**.

- **Ligar uma vez:** no GitHub, **Settings > Pages > Build and deployment > Source: GitHub Actions**.
- **Endereço:** `https://lipedubas-tech.github.io/MK/` (aparece também no resultado do workflow).
- **O link é público**, mesmo com o repositório privado (e Pages em repositório privado só funciona em plano pago). Enquanto a clínica não confirmar os itens acima, quem tiver o link vê as fotos e os nomes.
- **As marcações amarelas aparecem** enquanto o `index.html` tiver `class="revisao"`; para a versão limpa, siga o passo de "Itens a confirmar".
