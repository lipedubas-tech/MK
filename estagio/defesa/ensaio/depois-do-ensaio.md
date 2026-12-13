# Depois do ensaio: o que muda e onde (12/12, 10h41)

Para que a versão final das folhas saia **numa execução só** quando os dados do ensaio chegarem.
Nada aqui decide por você: cada linha diz qual escolha é sua e o que muda quando ela vier.

## 1. A folha do cronômetro do dia 15 já está pronta para receber as escolhas

- `folha-dia15-escolhas.json`: os campos para preencher (hoje todos vazios).
- `gerar-folha-dia15.py`: lê o JSON e gera `folha-cronometro-dia15.html` e `.pdf` (uma página A4).
- Enquanto faltar alguma escolha, a folha sai com a faixa **"RASCUNHO, não imprimir para o dia"** e repete a conta da v3 (20:30). É o estado de hoje.

O que a folha do dia faz de diferente da `folha-cronometro-v3`:
- tira as colunas dos ensaios e põe uma coluna **"Se atrasar aqui"** em cada ◆: o horário em que você está mais de 1 min atrasado e o que tirar dali para a frente, na ordem (primeiro o que você acrescentou, depois a lista de corte da v3), até somar cerca de 1 min;
- aplica o jeito da cesariana, os cortes já escolhidos, os acréscimos (Gatito, Site, "30 dias depois", animação da quimio, Argos) e as frases dos termos, cada um no seu slide, com a nota do que fazer;
- com os 6 tempos ◆ de um ensaio, ajusta cada trecho ao seu ritmo real (o fator de cada trecho aparece no rodapé);
- com o tempo máximo da Fran e a reserva (1 min sugerido), diz se cabe ou quanto passa.

Testada com escolhas de exemplo (ensaio 1 min 20 s acima da conta, 20 min de limite, cesariana B, dois cortes, o Gatito, três termos): a conta fecha à mão e a folha continua em uma página. Os exemplos ficaram fora do repositório; o JSON gravado está vazio.

**Cuidado com o ritmo:** o ajuste supõe que o ensaio foi feito como a v3 prevê (cesariana A, sem Gatito, sem termos). Se você ensaiou já com termos ou com o Gatito, avise: a execução desconta antes de calcular, para não contar duas vezes.

## 2. O que chega de você e o que muda em cada arquivo

| Dado (só você tem) | Campo do JSON | Outros arquivos que mudam |
|---|---|---|
| Os 6 tempos ◆ do sábado (e do domingo) | `marcos_ensaio`, `ensaio_usado` | registro no `MELHORIAS.md`; `tempos-do-ensaio.html` não muda (você digita lá) |
| O custo real de cada link 3D (a conta usa 15 s) | `ajuste_por_slide` (13, 17, 18) | `se-o-link-nao-abrir` só se algum passar de 30 s |
| Tempo máximo da defesa (Fran) | `tempo_maximo_min` | `checklist-vespera.md` (o aviso "aos 15 min"); `roteiro-ensaio-12-12` não muda (o ensaio já passou) |
| Jeito da cesariana (A, B ou C) | `jeito_cesariana` | `ensaio-canva-v3.md` (slide 25: marcar o jeito escolhido); `simulado-banca/simulado.md` seção 13 só se for C |
| Cortes escolhidos | `cortes` | `ensaio-canva-v3.md` (riscar a fala cortada, sem apagar); `checklist-vespera.md` (abas: se cortar as duas animações, ficam 3 abas) |
| O que entra se sobrar | `extras` | `ensaio-canva-v3.md` (o trecho opcional vira fala); folha de emergência só se entrar o Site (a resposta "está no ar?") |
| Frases dos termos que entraram | `termos` | `ensaio-canva-v3.md` (a frase entra na fala do slide); `folha-termos-v3` não muda |
| Palavras novas que fizeram a mão subir | — | `termos-para-a-banca.md` e `folha-termos-v3` (linha nova, frase "a confirmar" se for clínica) |
| Perguntas com ✗ ou ~ na banca de mentira | — | `respostas-de-emergencia` (a resposta sobe para o topo; continua em uma página) |
| A ordem dos slides mudou no Canva | — | **a base do script** (lista `BASE`) e todas as folhas: avisar antes de imprimir |

## 3. O que a próxima execução faz com os dados

1. Preenche `folha-dia15-escolhas.json` só com o que você disse (o que não disse fica `null`).
2. Roda `python3 gerar-folha-dia15.py`, abre o PDF e confere uma página e a conta.
3. Faz as mudanças da tabela acima nos outros arquivos, sempre como acréscimo ou nota datada.
4. Avisa no e-mail se a folha do dia ainda é rascunho e o que falta.

A cópia do dia sai **na segunda, 14/12**, junto com a folha de emergência final (`checklist-vespera.md`, "As folhas de papel").

> **12/12, 13h41:** a v3 passou a 31 slides (o Gatito no 30, a colagem no 31). O script e o JSON já seguem a ordem nova: o 6º tempo ◆ é o **fim do slide 31**, a base soma **21:15** e o "gatito" saiu da lista de extras (agora é um slide da base, com 0:45 estimados; se o ensaio mostrar outro tempo, use `ajuste_por_slide`, por exemplo `{"30": -15}`).

> **13/12, 19h41:** existe também a versão de reserva, `gerar-folha-dia15-sem-ensaio.py` → `folha-cronometro-dia15-sem-ensaio.html` e `.pdf`. Ela importa o cálculo deste script sem alterá-lo, preenche só os campos `null` com o padrão seguro (cesariana A, sem cortes, sem acréscimos, termos fluidoterapia, côndilos e parvovirose) e sai marcada PROVISÓRIA, sem a faixa de rascunho. Total 21:39 (21:15 + 0:24 dos termos). Quando os dados chegarem, rode as duas: a do dia passa a valer.
