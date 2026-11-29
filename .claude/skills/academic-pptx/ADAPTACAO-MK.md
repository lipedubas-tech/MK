# Adaptação para a defesa de estágio do Felipe (repositório MK)

> Origem: [Gabberflast/academic-pptx-skill](https://github.com/Gabberflast/academic-pptx-skill), commit `9f2b703`, licença MIT. Instalada em 29/11/2026.
> `SKILL.md`, `content_guidelines.md` e `slide_patterns.md` são os arquivos originais. Só o topo do `SKILL.md` ganhou um aviso que aponta para esta nota.

**Ordem de prioridade:** o `CLAUDE.md` do repositório e as "Decisões do Felipe", no topo de `estagio/defesa/MELHORIAS.md`, vêm primeiro. Depois vem esta nota, e só então os arquivos da skill.

## Títulos curtos (decisão do Felipe, 29/11): vale mais que a skill

- **O Felipe achou os títulos em frase longos demais.** Os títulos são curtos, de tema, com 1 a 5 palavras, como nas defesas orientadas pela Fran: "Histórico da clínica", "Infraestrutura", "Equipamentos", "Atividades realizadas".
- **A frase que resume o slide vai para a fala**, como primeira linha das notas do apresentador.
- **Referência de estilo:** a pasta do IFC "Relatório de Estágio Curricular", no Google Drive (`1LXX4TQFP4se1_eFS65B2HoImQ48aW1Sz`), com as defesas dos anos anteriores. Duas foram orientadas pela Fran, em clínica veterinária: a nº 85 (João Pedro Hainzenreder Fraga) e a nº 83 (Iandara Perdoná Morelli). O padrão delas:
  - a banca vai na capa;
  - as atividades aparecem em lista, sem contagem na tela;
  - a foto leva "O autor, 2025";
  - no fim vêm "Agradecimentos" e "Dúvidas e perguntas?".
- **Sem números nas Atividades realizadas.** As contagens ficam só nas notas, para a fala.

## O que vale da skill

- ~~**Título em frase**~~: substituído pelos títulos curtos acima. O que fica dela: cada slide tem **uma ideia só**, e a frase dessa ideia vai para a fala.
- **Planejar antes de montar:** primeiro a lista dos slides (título em frase, a prova e o tempo de cada um). O Felipe aprova, e só então o slide é montado.
- **Teste dos títulos** (*ghost deck test*): lidos em sequência, só os títulos têm que contar a defesa.
- **Uma prova por slide:** uma foto, um raio-X, um esquema ou um trecho de animação. O resto vai para a fala, nas notas do apresentador.
- **Slides de reserva para a banca:** montados a partir de `estagio/defesa/simulado-banca/simulado.md`, depois do fim, para abrir só se perguntarem.
- **Tempo:** no máximo um slide por minuto. Ensaiar para terminar de 1 a 2 minutos antes do limite e marcar quais slides cortar se o tempo apertar.
- **Leitura:** nenhum texto abaixo de 16 pt (regra do slide "Orientações" do modelo do IFC, que também pede título em Arial e texto em Calibri). No corpo, de preferência 20 pt. Bom contraste.

## O que muda

1. **O visual é o do modelo do IFC, que é obrigatório.** Ignorar as cores, a fonte Arial, o fundo branco, a regra "sem brasão da instituição" e todo o código de `slide_patterns.md` (que monta slides do zero com PptxGenJS). Montar sempre sobre `estagio/Modelo Defesa de estágio Técnico.pptx`, pelo `estagio/apresentacao/montar_apresentacao.py` (python-pptx) ou pelo `estagio/defesa/prototipo/gerar_prototipo.py`.
2. **Sem slide de referências e sem citações** (decisão de 19/11), a não ser que a Fran diga que o slide de referências é obrigatório (pendência 15 de `estagio/defesa/LEIAME.md`). Ignorar as regras "References slide" e "cite everything" das listas de checagem. Os créditos de obras de terceiros continuam: a gravura de Flaxman (domínio público) e as fotos cedidas, com "Fotos cedidas" ou sem linha de fonte, nunca "Fonte: O autor".
3. **De 15 a 25 palavras por slide** (a meta da auditoria), e não 40.
4. **A estrutura segue o roteiro e o modelo do IFC**, e não a de um artigo científico (pergunta de pesquisa, métodos, resultados). São duas partes: a clínica, enxuta, e depois os casos, como em `estagio/defesa/roteiro/roteiro.md`. Os slides que o modelo do IFC pede ficam: informações do estagiário, área do estágio, atividades realizadas, dificuldades e considerações finais. A tese e os eixos em camadas substituem a "pergunta de pesquisa".
5. **O fim fica para o Felipe decidir.** A skill propõe terminar nas considerações finais, e não no "Obrigado", para que elas fiquem na tela durante as perguntas. As defesas orientadas pela Fran terminam em "Agradecimentos" e "Dúvidas e perguntas?". Só mudar se ele aprovar.
6. **Sem contato nem QR code** no último slide, a não ser que o Felipe peça.
7. **Português claro, com frases completas.** Nada de estilo telegráfico.
8. **Nada inventado.** As frases vêm do roteiro, de `roteiro/fala-completa.md`, dos casos e do diário. A interpretação clínica é sempre "a confirmar" com a Cláudia ou o Thiago, e as fotos seguem `estagio/defesa/privacidade/checklist-fotos.md`.
9. **Parte técnica:** usar a skill `pptx` (`anthropic-skills:pptx`), com o `editing.md` para editar sobre o modelo e as prévias em imagem para conferir cada bloco. Mexer em `estagio/apresentacao/` é mudança estrutural: PR em rascunho, e esperar o Felipe aprovar.
