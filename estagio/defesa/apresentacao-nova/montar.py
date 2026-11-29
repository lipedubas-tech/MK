"""Monta a apresentação nova da defesa, bloco a bloco, sobre o modelo do IFC.

Uso:  python estagio/defesa/apresentacao-nova/montar.py

Gera, nesta pasta:
- Defesa-de-Estagio-Felipe-v2.pptx (fora do git até a versão final);
- titulos.md, os títulos em sequência, com palavras e tempo.

Cada bloco segue estagio/defesa/apresentacao-nova/lista-de-slides.md, aprovada
pelo Felipe antes de entrar aqui. Não toca em estagio/apresentacao/.

Estilo (decisão do Felipe, 29/11): títulos curtos de tema, como nas defesas
orientadas pela Fran (pasta "Relatório de Estágio Curricular" do IFC). A frase
que resume cada slide vai para a fala, nas notas.
"""
import copy
import os
import sys

from pptx import Presentation
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ifc import (AQUI, AZUL, CINZA, CW, ESTAGIO, NEUTRO, VERDE,  # noqa: E402
                 NOD, F, L, R, caixa, duplicar, escrever_titulos, fonte, foto, fotos_da_clinica,
                 grade, legenda, notas, ordenar, pend, registrar, rot, texto, tirar_corpo, titulo, video)

MODELO = os.path.join(ESTAGIO, "Modelo Defesa de estágio Técnico.pptx")
FONTE = "Fonte: O autor, 2026."   # todas as fotos, inclusive as da Yasmin (decisão do Felipe, 29/11)

# --so B  (ou --so BC): gera só os blocos pedidos, num arquivo à parte, para importar
# no Canva e juntar ao design principal sem refazer o que o Felipe ajustou à mão.
SO = sys.argv[sys.argv.index("--so") + 1].upper() if "--so" in sys.argv else ""
SAIDA = os.path.join(AQUI, f"Defesa-bloco-{SO}.pptx" if SO else "Defesa-de-Estagio-Felipe-v2.pptx")

prs = Presentation(MODELO)
s_capa, s_orient, s_info, s_area, s_ativ, s_dific, s_consid, s_refs = list(prs.slides)
# Cópia limpa do quadro vazio (fundo, título, linha verde e logo), feita antes de
# preencher qualquer slide. Todos os slides novos saem dela.
base = duplicar(prs, s_ativ)
AMB = fotos_da_clinica()


def novo(t, tam=30):
    """Slide em branco do modelo, com um título curto de tema."""
    s = duplicar(prs, base)
    titulo(s, t, tam)
    tirar_corpo(s)
    return s


# ======================================================================
# Bloco A: Parte 1, a clínica (revisto em 29/11: títulos curtos, fachada na
# história, atividades sem números)
# ======================================================================

# ---- A1. Capa (modelo)
_t = titulo(s_capa, "Defesa de Estágio - Estudante")
_p = _t.text_frame.paragraphs[0]
_p.add_line_break()
_r = copy.deepcopy(_p.runs[0]._r)
_r.find(qn("a:t")).text = "Felipe de Oliveira Dubas Pires"
_p._p.find(qn("a:endParaRPr")).addprevious(_r)
_t.width = Inches(9.1)   # termina antes da faixa vermelha da capa
for sh in s_capa.shapes:
    if sh.shape_type == 13 and Emu(sh.width).inches > 5:   # logo do curso
        sh.left, sh.top, sh.width, sh.height = Inches(2.75), Inches(1.6), Inches(4.9), Inches(3.47)
texto(s_capa, 0.8, 5.15, 8.8, 2.0, [
    [rot("Orientadora: "), ("Profa. Dra. Franciele de Oliveira", {})],
    [rot("Banca: "), pend()],
    [rot("Supervisora: "), ("Cláudia Helena Bratti da Silva", {})],
    [rot("Local: "), ("Mundo Animal Clínica Veterinária, Sombrio (SC)", {})],
    [("Santa Rosa do Sul, dezembro de 2026 ", {"cor": CINZA}), pend("data")],
], tam=18, alinh=PP_ALIGN.CENTER, depois=2)
notas(s_capa, """
Apresentar-se: Felipe de Oliveira Dubas Pires, Técnico em Agropecuária integrado ao Ensino Médio, IFC Campus Santa Rosa do Sul.
Estágio na Mundo Animal Clínica Veterinária, em Sombrio, de 28/10 a 07/12/2026.
Orientadora: Profa. Dra. Franciele de Oliveira. Supervisora na clínica: Cláudia Helena Bratti da Silva.
A CONFIRMAR: a data da defesa e a banca (pendência 2). As defesas orientadas pela Fran trazem a banca na capa.
""")
registrar(s_capa, "A1", 15, modelo=True)

# ---- A2. Histórico da clínica (vem antes das fichas: pedido do Felipe, 29/11)
s = novo("Histórico da clínica")
foto(s, AMB["fachada"], L, 1.75, 6.2, 5.0, caixa=(0.03, 0.05, 0.97, 0.93), alt="Fachada da Mundo Animal")
legenda(s, L, 6.82, 6.2, "Fachada da Mundo Animal, em Sombrio.")
caixa(s, 7.0, 1.75, R - 7.0, 5.0, NEUTRO)
texto(s, 7.25, 2.05, R - 7.5, 4.6, [
    [("2005", {"tam": 40, "negrito": True, "cor": VERDE})],
    ["o Rangel abre um consultório de pequenos animais"],
    {"runs": [("", {})], "depois": 4},
    [("hoje", {"tam": 40, "negrito": True, "cor": VERDE})],
    ["deixou as consultas, mas ainda opera"],
], tam=21, depois=6)
fonte(s, FONTE)
notas(s, """
"A Mundo Animal começou com o Rangel. Ele se formou em 2005 e queria trabalhar com grande porte, com bois e cavalos, mas a demanda daqui era de pet. Então abriu um consultório para pequenos animais."
"Vinte anos depois, ele se afastou das consultas pelo peso de ter a vida dos animais nas mãos todos os dias. Hoje ele só vem para operar. Eu vi ele operar um gato no dia 18."
A CONFIRMAR: o ano em que ele deixou as consultas (o diário diz "há 2 anos"; a reflexão, "cerca de 20 anos" de profissão).
Fonte da fala: conversa de 18/11, contada com autorização do Rangel.
Foto da fachada: da defesa da Yasmin (2025), com "Fonte: O autor" por decisão do Felipe em 29/11. Se ele tirar uma foto nova até 07/12, ela entra no lugar.
Cerca de 60 s.
""")
registrar(s, "A2", 60)

# ---- A3. Informações do estagiário (modelo)
titulo(s_info, "Informações do estagiário")
tirar_corpo(s_info)
texto(s_info, L, 1.85, 5.25, 5.3, [
    [rot("Nome do estagiário: "), ("Felipe de Oliveira Dubas Pires", {})],
    [rot("Nome da orientadora: "), ("Franciele de Oliveira", {})],
    {"runs": [("", {})], "depois": 2},
    [("Identificação da empresa", {"cor": AZUL, "negrito": True, "tam": 20})],
    [rot("Nome: "), ("Mundo Animal Clínica Veterinária", {})],
    [rot("Razão social: "), ("Comercial Agropecuária Rangel LTDA", {})],
    [rot("Responsável legal: "), ("Rangel Ramos Cardoso", {})],
], tam=18, depois=2, entrelinhas=1.6)
texto(s_info, 6.0, 1.85, R - 6.0, 5.3, [
    [rot("Endereço: "), ("Avenida Antonio Sant'Helena, 165", {})],
    [rot("Bairro: "), ("Centro", {})],
    [rot("CEP: "), ("88960-000", {})],
    [rot("Cidade/Estado: "), ("Sombrio/SC", {})],
    [rot("Telefone: "), ("(48) 99924-7977", {})],
    [rot("Site: "), ("não possui ", {}), pend()],
], tam=18, depois=2, entrelinhas=1.6)
notas(s_info, """
Só o essencial: a banca lê a ficha.
Mundo Animal é o nome; a razão social leva o nome do fundador, o Rangel (por isso os laudos dizem "Clínica Veterinária Rangel").
A CONFIRMAR com a clínica: endereço, telefone e responsável legal continuam iguais? Há site?
""")
registrar(s_info, "A3", 30, modelo=True)

# ---- A4. Área do estágio (modelo)
titulo(s_area, "Área na empresa onde foi realizado o estágio")
tirar_corpo(s_area)
texto(s_area, L, 1.85, 6.1, 5.2, [
    [rot("Data de início: "), ("28/10/2026", {})],
    [rot("Data de término: "), ("07/12/2026", {})],
    [rot("Carga horária semanal: "), pend()],
    [rot("Carga horária total: "), pend()],
    [rot("Setor: "), ("clínica médica e cirúrgica de pequenos animais ", {}), pend()],
    [rot("Supervisora de estágio: "), ("Cláudia Helena Bratti da Silva", {})],
    [rot("Formação da supervisora: "), ("Medicina Veterinária", {})],
], tam=20, depois=2, entrelinhas=1.6)
caixa(s_area, 6.95, 1.95, 3.52, 2.3, "E8F4EC")
texto(s_area, 7.2, 2.15, 3.02, 2.0, [
    [("28/10 a 07/12", {"tam": 34, "negrito": True, "cor": VERDE})],
    [("período do estágio", {"tam": 18})],
], depois=2)
caixa(s_area, 6.95, 4.5, 3.52, 2.3, "E9F0F8")
texto(s_area, 7.2, 4.7, 3.02, 2.0, [
    [("8h às 18h", {"tam": 40, "negrito": True, "cor": AZUL})],
    [("horário no estágio", {"tam": 18})],
], depois=2)
notas(s_area, """
Período: 28/10 a 07/12/2026. Horário: 08:00–13:00 e 13:00–18:00.
A CONFIRMAR: a carga horária semanal e total (quantas horas contam por dia) e o nome do setor (pendência 3). Nas defesas de referência: 40 h por semana, 210 a 216 h no total.
LEMBRETE do modelo do IFC: entregar em separado, no dia da defesa, o plano de atividades de estágio (estagiário/orientador e empresa).
""")
registrar(s_area, "A4", 30, modelo=True)

# ---- A5. Serviços da clínica
s = novo("Serviços da clínica")
grade(s, [
    (F("consulta-filhote", "01-filhote-na-mesa-de-exame.jpg"), "Consulta", {}),
    (NOD("foto3-mesa-instrumentais.jpg"), "Cirurgia", {}),
    (F("geral", "01-analisador-hematologico.jpg"), "Exame de sangue", {"foco": (0.5, 0.4)}),
    (F("dia-23-11", "01-rx-lateral-esquerda-14h38.jpg"), "Exame de imagem", {"caixa": (0, 0.2, 1, 0.78)}),
    (F("geral", "19-vacina-vanguard-plus.jpg"), "Vacina", {"foco": (0.5, 0.45)}),
    (AMB["banho"], "Banho e tosa", {}),
])
fonte(s, FONTE)
notas(s, """
"Na Mundo Animal, tudo acontece no mesmo prédio: a consulta, a cirurgia, os exames de sangue e de imagem, a vacina e o banho e tosa, além do pet shop."
Um serviço por foto, uma frase cada. Os casos vão mostrar cada um de perto.
Consulta: filhote na mesa de exame do consultório (foto enviada pelo Felipe em 29/11; data e paciente a confirmar).
Exame de imagem: raio-X de 23/11, recortado sem o nome da paciente e da tutora.
Foto do banho e tosa: da defesa da Yasmin (2025); o ambiente continua igual (Felipe, 24/11).
Cerca de 60 s.
""")
registrar(s, "A5", 60)

# ---- A6. Infraestrutura
s = novo("Infraestrutura")
grade(s, [
    (AMB["recepcao"], "Recepção", {}),
    (F("dia-24-11", "03-consultorio.jpg"), "Consultório", {}),
    (F("dia-24-11", "04-internamento.jpg"), "Internamento", {"foco": (0.5, 0.55)}),
    (AMB["espera"], "Espera e pesagem", {}),
    (AMB["petshop"], "Pet shop", {}),
    (AMB["cirurgia"], "Sala de cirurgia", {}),
])
fonte(s, FONTE)
notas(s, """
"Do balcão à sala de cirurgia": percorrer rápido a recepção, o consultório, o internamento, a espera e pesagem, o pet shop e a sala de cirurgia.
Fotos do consultório e do internamento: suas, de 24/11. As outras: da defesa da Yasmin (2025); os ambientes continuam iguais (Felipe, 24/11).
Cerca de 50 s.
""")
registrar(s, "A6", 50)

# ---- A7. Equipamentos
s = novo("Equipamentos")
fw, fh, g = 2.3, 3.0, 0.22
for i, (src, leg, kw) in enumerate([
    (F("dia02", "13-gerador-de-raio-x.jpg"), "Raio-X digital", {"foco": (0.5, 0.3)}),
    (F("dia07", "01-ultrassom-gato-paraplegico.jpg"), "Ultrassom", {"caixa": (0.28, 0.12, 0.56, 0.72)}),
    (F("geral", "05-vetscan-vs2.jpg"), "Analisador", {"foco": (0.5, 0.35)}),
    (F("geral", "06-microscopio.jpg"), "Microscópio", {"foco": (0.5, 0.3)}),
]):
    x = L + i * (fw + g)
    foto(s, src, x, 1.95, fw, fh, alt=leg, **kw)
    legenda(s, x, 1.95 + fh + 0.06, fw, leg)
caixa(s, L, 5.6, CW, 1.55, NEUTRO)
foto(s, F("dia-18-11", "01-autoclave-cristofoli-vitale-21.jpg"), L + 0.15, 5.72, 1.6, 1.3, foco=(0.5, 0.45),
     alt="Autoclave")
foto(s, F("geral", "26-geladeira-de-vacinas.jpg"), L + 1.9, 5.72, 1.6, 1.3, foco=(0.5, 0.3), alt="Geladeira de vacinas")
texto(s, L + 3.75, 5.75, CW - 3.95, 1.3, [
    [rot("Biossegurança: "), ("autoclaves para os instrumentos e geladeira de vacinas a 6 °C.", {})],
], tam=18)
fonte(s, FONTE)
notas(s, """
"O que não se vê a olho nu, a clínica vê com raio-X, ultrassom, analisador e microscópio. Esses equipamentos vão aparecer nos casos: o raio-X da Katita, o ultrassom do gato paraplégico, a cistocentese guiada por ultrassom."
Raio-X digital: gerador portátil no suporte de teto e detector na mesa; a imagem sai no notebook.
Analisador bioquímico VetScan VS2: o rotor de reagentes gira e cada câmara é lida por fotometria.
Autoclaves (Cristófoli Vitale 21 e Bioex, 18/11): esterilizam os instrumentos com vapor sob pressão.
Geladeira de vacinas: 6 °C no dia da foto, dentro da faixa de 2 a 8 °C.
Foto do ultrassom: recortada para tirar os rostos (checklist de privacidade, item 1).
Cerca de 60 s.
""")
registrar(s, "A7", 60)

# ---- A8. Atividades realizadas (modelo), sem números (pedido do Felipe, 29/11)
titulo(s_ativ, "Atividades realizadas")
tirar_corpo(s_ativ)
texto(s_ativ, L, 1.6, CW, 0.4, [[("Acompanhamento e auxílio na rotina, sempre sob supervisão da médica veterinária",
                                  {"italico": True, "cor": CINZA})]], tam=18)
cards = [
    (F("consulta-filhote", "01-filhote-na-mesa-de-exame.jpg"), "Clínica médica",
     "Consultas, exame físico, internamento, fluidoterapia e eutanásias"),
    (NOD("foto3-mesa-instrumentais.jpg"), "Cirurgia",
     "Ortopedia, castrações, nodulectomias, criocirurgia e odontologia"),
    (F("geral", "04-rotor-de-reagentes.jpg"), "Diagnóstico",
     "Hemograma, bioquímico, testes rápidos, raio-X e ultrassom"),
    (F("quimio", "01-doxorrubicina-frasco.jpg"), "Terapias",
     "Quimioterapia e transfusão de sangue"),
    (F("geral", "19-vacina-vanguard-plus.jpg"), "Prevenção",
     "Vacinas e antiparasitários"),
    (F("dia-18-11", "01-autoclave-cristofoli-vitale-21.jpg"), "Rotina da clínica",
     "Esterilização de instrumentos, banho e tosa"),
]
cw_, ch_, g = (CW - 0.5) / 3, 2.4, 0.25
for i, (src, cab, desc) in enumerate(cards):
    x = L + (i % 3) * (cw_ + g)
    y = 2.15 + (i // 3) * (ch_ + g)
    caixa(s_ativ, x, y, cw_, ch_, NEUTRO)
    kw = {"caixa": (0.33, 0.1, 0.67, 0.7)} if "consulta-filhote" in src else {}
    foto(s_ativ, src, x + 0.2, y + 0.2, 0.95, 0.95, forma="ellipse", alt=cab, **kw)
    texto(s_ativ, x + 1.3, y + 0.2, cw_ - 1.45, 0.95, [cab], tam=19, cor=AZUL, negrito=True,
          ancora=MSO_ANCHOR.MIDDLE)
    texto(s_ativ, x + 0.2, y + 1.3, cw_ - 0.4, 1.0, [desc], tam=16)
fonte(s_ativ, FONTE)
notas(s_ativ, """
Visão geral do que foi acompanhado. Usar sempre "acompanhei" e "auxiliei sob supervisão": incisão, ligadura, sutura e eutanásia são atos do médico veterinário (Lei 5.517/68; a confirmar com a Fran).
Para a fala (sem números na tela, pedido do Felipe em 29/11), até 26/11:
- 11 procedimentos sob anestesia: odontologia em cão (28/10); Katita (29/10); Barão, extrações (04/11); nodulectomia da pálpebra (05/11); castração de cadela (11/11, com o meu auxílio); castração de gata (17/11); nodulectomia da axila (17/11); fecaloma (18/11); nodulectomia (24/11); 2 profilaxias com extração (25/11).
- 5 ultrassons; 4 pacientes no raio-X; 1 quimioterapia; 1 criocirurgia; 1 transfusão (Mel Serafina, 06/11); 2 eutanásias (28/10 e 19/11).
Fala de saída: "Desses, escolhi os casos que mais me ensinaram."
Cerca de 60 s.
""")
registrar(s_ativ, "A8", 60, modelo=True)


# ======================================================================
# Bloco B: a abertura dos casos (aprovado em 29/11: lista simples, sem o Bob)
# ======================================================================

# ---- B1. Casos acompanhados: os casos da defesa, em ordem de data
s = novo("Casos acompanhados")
casos = [
    (F("legendas", "04-katita-sentada.jpg"), "29/10", "Katita", {"caixa": (0.0, 0.05, 1, 0.5)}),
    (F("dia06", "01-criocirurgia-spray.jpg"), "05/11", "Criocirurgia", {"foco": (0.5, 0.3)}),
    (F("quimio", "05-quimio-seringa-no-acesso.jpg"), "12/11", "Quimioterapia", {"foco": (0.5, 0.45)}),
    (os.path.join(ESTAGIO, "animacao-osh", "referencias", "foto3-pos-operatorio.jpg"), "11 e 17/11", "Castrações",
     {"foco": (0.5, 0.3)}),
    (NOD("foto4-pos-operatorio.jpg"), "17/11", "Nodulectomia", {"foco": (0.5, 0.45)}),
    (F("dia-18-11", "07-esporotricose-lesao-olho.jpg"), "28/10 e 18/11", "Esporotricose",
     {"caixa": (0.0, 0.35, 0.75, 0.8)}),
    (F("cirurgia-felino", "09-pos-operatorio-intubado.jpg"), "18/11", "Fecaloma", {"foco": (0.5, 0.5)}),
    (F("dia-19-11", "02-tres-filhotes-comendo.jpg"), "19/11", "Filhotes e eutanásia", {"caixa": (0.2, 0, 1, 1)}),
    (F("dia-26-11", "03-filhote-parvovirose-internado.jpg"), "25/11", "Filhote com parvovirose", {"foco": (0.5, 0.3)}),
    (F("dia-25-11", "10-coelho-internado-soro-na-orelha.jpg"), "25/11", "Coelho com miíase", {"foco": (0.5, 0.5)}),
    (F("dia-25-11", "02-fluidoterapia-cadela-17-anos.jpg"), "29/10 a 25/11", "Cadela de 17 anos",
     {"caixa": (0.25, 0.22, 0.9, 0.72)}),
]
cols, gx, gy = 4, 0.2, 0.12
cw_ = (CW - gx * (cols - 1)) / cols
fh_, lh_ = 1.05, 0.62
for i, (src, data, nome, kw) in enumerate(casos):
    x = L + (i % cols) * (cw_ + gx)
    y = 1.72 + (i // cols) * (fh_ + lh_ + gy)
    foto(s, src, x, y, cw_, fh_, alt=nome, **kw)
    texto(s, x, y + fh_ + 0.04, cw_, lh_, [
        [(data, {"cor": VERDE, "negrito": True})],
        [nome],
    ], tam=16, depois=0, entrelinhas=1.0)
fonte(s, FONTE)
notas(s, """
"Desses, escolhi os casos que mais me ensinaram. Vou seguir a ordem em que eles apareceram, do primeiro dia até a última semana."
Ler só os nomes, sem explicar: cada um tem o seu slide.
A cadela de 17 anos fica por último: é a única paciente que acompanhei do começo ao fim do estágio (29/10 a 25/11).
Fotos: os recortes tiram as mãos sem luva da esporotricose e a maior parte da mão na foto dos filhotes (checklist de privacidade).
Cerca de 45 s.
""")
registrar(s, "B1", 45)

# ---- B2. O primeiro dia (28/10)
s = novo("O primeiro dia (28/10)")
quadros = [
    ("Pastora alemã", "já estava morta quando eu cheguei"),
    ("Golden retriever", "morreu durante o ultrassom, com a família presente"),
    ("Cão idoso", "eutanásia, depois de uma longa conversa com a dona"),
]
qw = (CW - 2 * 0.3) / 3
for i, (cab, desc) in enumerate(quadros):
    x = L + i * (qw + 0.3)
    caixa(s, x, 1.85, qw, 2.1, NEUTRO)
    texto(s, x + 0.25, 2.05, qw - 0.5, 1.8, [
        [(cab, {"negrito": True, "cor": AZUL, "tam": 22})],
        [desc],
    ], tam=19, depois=6, entrelinhas=1.15)
caixa(s, L, 4.35, CW, 2.2, "E8F4EC")
texto(s, L + 0.5, 4.65, CW - 1.0, 1.7, [
    {"runs": [("“O trabalho do veterinário é quase mais com humanos do que com animais.”",
               {"italico": True, "tam": 26})], "alinh": PP_ALIGN.CENTER, "depois": 10},
    {"runs": [("minha anotação do dia 1, 28/10", {"cor": CINZA, "tam": 17})], "alinh": PP_ALIGN.CENTER},
], entrelinhas=1.15)
notas(s, """
"No primeiro dia, a morte apareceu três vezes. Quando cheguei, já havia uma pastora alemã morta. Depois, um golden retriever morreu durante o ultrassom, com a família presente. E acompanhei uma eutanásia de um cão idoso, depois de uma longa conversa com a dona.
Naquele dia eu escrevi que o trabalho do veterinário é quase mais com humanos do que com animais."
De propósito, sem foto de animal morto.
Fonte: diário, 28/10 (informacoes-do-estagio.md). Cerca de 45 s.
""")
registrar(s, "B2", 45)


# ======================================================================
# Bloco C: a Katita (29/10), com o 3D ao vivo no navegador
# ======================================================================
KAT = os.path.join(os.path.dirname(ESTAGIO), "katita-3d", "img")   # já recortadas sem nomes
C3D = os.path.join(ESTAGIO, "apresentacao", "capturas-3d")

# ---- C1. A fratura
s = novo("Katita: a fratura")
foto(s, os.path.join(KAT, "rx_pre_lat.jpg"), L, 1.75, 4.85, 3.55, alt="Raio-X antes da cirurgia")
legenda(s, L, 5.35, 4.85, "Raio-X antes, 26/10")
foto(s, F("dia02", "05-desenho-fratura-em-Y.jpg"), L + 5.07, 1.75, 4.85, 3.55, alt="Desenho da fratura em Y")
legenda(s, L + 5.07, 5.35, 4.85, "O desenho da fratura em Y")
caixa(s, L, 5.9, CW, 1.25, NEUTRO)
texto(s, L + 0.3, 6.05, CW - 0.6, 1.0, [
    [rot("Paciente: "), ("cadela SRD, 7 anos, 35 kg, atropelada", {})],
    [rot("Lesão: "), ("fratura em Y no úmero distal, junto ao cotovelo esquerdo", {})],
], tam=19, depois=2, entrelinhas=1.3)
fonte(s, FONTE)
notas(s, """
"Uma fratura em Y no cotovelo de uma cadela de 35 quilos. A Katita, de 7 anos, foi atropelada. No raio-X, o úmero se partiu em três: o corpo do osso e os dois côndilos, como um Y. Este é o desenho de como o osso rachou."
O raio-X é de 26/10, dois dias antes de eu começar o estágio. O marcador "E" indica o lado esquerdo.
A CONFIRMAR com o Thiago: o lado, o número de pinos e a duração.
Cerca de 45 s.
""")
registrar(s, "C1", 45)

# ---- C2. A cirurgia
s = novo("Katita: a cirurgia")
foto(s, os.path.join(KAT, "foto_acesso.jpg"), L, 1.75, 2.95, 4.1, alt="Acesso ao cotovelo")
legenda(s, L, 5.9, 2.95, "O acesso ao cotovelo")
foto(s, os.path.join(KAT, "foto_placa.jpg"), L + 3.15, 1.75, 2.95, 4.1, alt="A placa no úmero")
legenda(s, L + 3.15, 5.9, 2.95, "A placa no osso")
caixa(s, L + 6.35, 1.75, CW - 6.35, 4.6, NEUTRO)
texto(s, L + 6.6, 1.95, CW - 6.85, 4.3, [
    [("mais de 4 h", {"tam": 38, "negrito": True, "cor": VERDE})],
    [("de cirurgia, com o Thiago, ortopedista", {})],
    {"runs": [("", {})], "depois": 2},
    [rot("Acesso: "), ("osteotomia do olécrano", {})],
    [rot("Fixação: "), ("2 placas, parafuso entre os côndilos e banda de tensão", {})],
], tam=18, depois=4, entrelinhas=1.2)
fonte(s, FONTE)
notas(s, """
"Foram mais de quatro horas de cirurgia, com o Thiago, que é ortopedista. Eu pulei o almoço para acompanhar, porque queria sentir como é a rotina. O veterinário brincou que, depois dessa, eu ia desistir da veterinária. O papel do anestesista foi garantir que ela sobrevivesse até o fim."
Acesso: osteotomia do olécrano, "para não precisar cortar mais". Fixação: 2 placas, parafuso intercondilar e banda de tensão com pino. Fechamento: músculo com fio absorvível e pele com nylon.
Meu papel: acompanhar (a cirurgia é ato do médico veterinário).
A CONFIRMAR com o Thiago: o número de pinos e a duração.
Cerca de 45 s.
""")
registrar(s, "C2", 45)

# ---- C3. A cirurgia em 3D (ao vivo no navegador; as capturas são o plano B)
s = novo("Katita: a cirurgia em 3D")
for i, (arq, leg) in enumerate([
    ("etapa2-lesao-em-Y.jpg", "A lesão em Y"),
    ("etapa4-reducao-parafuso.jpg", "Os côndilos unidos pelo parafuso"),
    ("etapa6-banda-de-tensao.jpg", "A banda de tensão no olécrano"),
    ("etapa6-modo-raio-x.jpg", "O modo raio-X"),
]):
    x = L + (i % 2) * (CW / 2 + 0.1)
    y = 1.72 + (i // 2) * 2.72
    foto(s, os.path.join(C3D, arq), x, y, CW / 2 - 0.1, 2.25, alt=leg)
    legenda(s, x, y + 2.29, CW / 2 - 0.1, leg)
fonte(s, "Fonte: animação 3D feita pelo autor, 2026.")
notas(s, """
AO VIVO: Alt+Tab para o navegador, onde a Katita 3D já está aberta (katita-3d/dist/katita-offline.html#cirurgia), em tela cheia (F) e parada na etapa 2.
Teclas: → ou PageDown avança uma etapa (o passador também); ← volta; espaço pausa; X liga o raio-X; o mouse gira e aproxima.
Trecho: etapas 2, 3, 5 e 6 (cerca de 48 s). Se der tempo, a etapa 8, o controle de 30 dias. Depois, Alt+Tab de volta.
Se o 3D falhar: mostrar este slide e contar em uma frase. Não perder mais de 10 s.
"Para alcançar a articulação, foi preciso cortar o osso. O Thiago fez uma osteotomia do olécrano: cortou a ponta da ulna para abrir o cotovelo, sem precisar cortar mais.
Aqui os côndilos são juntados e presos por um parafuso. Depois, duas placas prendem os côndilos ao corpo do úmero. E no fim o olécrano volta para o lugar, preso com pinos e fio: a banda de tensão, que transforma a força do músculo em compressão."
Cerca de 1 min 15 s.
""")
registrar(s, "C3", 75)

# ---- C4. Depois da cirurgia
s = novo("Katita: depois da cirurgia")
foto(s, os.path.join(KAT, "rx_pos_anot.jpg"), L, 1.75, 2.55, 3.4, caixa=(0.04, 0.03, 0.96, 0.62),
     alt="Raio-X depois, anotado")
legenda(s, L, 5.2, 2.55, "29/10: raio-X depois")
foto(s, os.path.join(KAT, "rx_30d_lat.jpg"), L + 2.72, 1.75, 4.45, 3.4, alt="Raio-X de 30 dias")
legenda(s, L + 2.72, 5.2, 4.45, "26/11: controle de 30 dias")
foto(s, os.path.join(KAT, "foto_katita_30d.jpg"), L + 7.34, 1.75, CW - 7.34, 3.4, foco=(0.5, 0.3),
     alt="A Katita 30 dias depois")
legenda(s, L + 7.34, 5.2, CW - 7.34, "A Katita em 26/11")
caixa(s, L, 5.85, CW, 1.3, NEUTRO)
texto(s, L + 0.3, 6.0, CW - 0.6, 1.0, [
    [("Ela ainda não apoia a pata no chão. O Thiago recomendou fisioterapia.", {})],
    [("Verde: as placas e o parafuso. Vermelho: o pino da banda de tensão.", {"cor": CINZA})],
], tam=19, depois=2, entrelinhas=1.3)
fonte(s, FONTE)
notas(s, """
"Duas placas e um parafuso uniram o cotovelo partido. No raio-X de depois: em verde, as duas placas e o parafuso entre os côndilos; em vermelho, o pino da banda de tensão."
"A cirurgia não é o fim da história. No controle de 30 dias, em 26 de novembro, ela fez raio-X de novo. Mas ela ainda não apoia a pata no chão, e o Thiago recomendou fisioterapia. A placa segura o osso; quem devolve o movimento é a recuperação, e ela leva tempo."
"O resultado da fisioterapia vai vir depois do fim do meu estágio. A Katita continua em tratamento."
A CONFIRMAR com o Thiago: o que ele leu no raio-X de 30 dias.
Cerca de 45 s.
""")
registrar(s, "C4", 45)


# ======================================================================
# Bloco D: criocirurgia (05/11) e quimioterapia (12/11), com o vídeo da quimio
# ======================================================================
VIDEOS = os.path.join(AQUI, "videos")

# ---- D1. Criocirurgia
s = novo("Criocirurgia")
foto(s, F("dia06", "01-criocirurgia-spray.jpg"), L, 1.75, 3.0, 4.1, alt="Spray de nitrogênio líquido sobre a lesão")
legenda(s, L, 5.9, 3.0, "O spray sobre a lesão")
foto(s, F("dia06", "02-criocauterio.jpg"), L + 3.2, 1.75, 3.0, 4.1, caixa=(0.05, 0.12, 0.62, 1.0),
     alt="O criocautério")
legenda(s, L + 3.2, 5.9, 3.0, "O criocautério")
caixa(s, L + 6.45, 1.75, CW - 6.45, 4.6, NEUTRO)
texto(s, L + 6.7, 1.95, CW - 6.95, 4.3, [
    [("05/11", {"tam": 30, "negrito": True, "cor": VERDE})],
    [("melanoma pequeno na pele do traseiro", {})],
    {"runs": [("", {})], "depois": 2},
    [rot("Técnica: "), ("nitrogênio líquido em spray, a cerca de −196 °C", {})],
    [rot("Em casa: "), ("inchaço e sangramento leve; a lesão cai em semanas", {})],
], tam=18, depois=4, entrelinhas=1.2)
fonte(s, FONTE)
notas(s, """
"Congelar a lesão para que ela caia sozinha. Era um melanoma pequeno na pele, na região do traseiro. A veterinária aplicou nitrogênio líquido em spray, a cerca de 196 graus negativos. O gelo rompe as células e fecha os vasos que alimentam a lesão.
O tutor foi avisado do que esperar em casa: vai inchar, sangrar um pouco, escurecer, e a crosta cai em algumas semanas. Se doer, dipirona em gotas."
Se perguntarem: melanoma de pele em cão costuma ser benigno (melanocitoma); os da boca e das unhas são os mais agressivos. A confirmação vem por citologia ou histopatologia. [a confirmar com a Cláudia]
A animação da criocirurgia só existe online; por isso, as fotos.
Cerca de 1 min.
""")
registrar(s, "D1", 60)

# ---- D2. Quimioterapia: o paciente
s = novo("Quimioterapia")
foto(s, F("quimio", "01-doxorrubicina-frasco.jpg"), L, 1.75, 3.0, 4.1, foco=(0.5, 0.4), alt="Frasco de doxorrubicina")
legenda(s, L, 5.9, 3.0, "A doxorrubicina")
foto(s, F("quimio", "03-quimio-contencao.jpg"), L + 3.2, 1.75, 3.0, 4.1, alt="Contenção e paramentação")
legenda(s, L + 3.2, 5.9, 3.0, "Contenção e proteção")
caixa(s, L + 6.45, 1.75, CW - 6.45, 4.6, NEUTRO)
texto(s, L + 6.7, 1.95, CW - 6.95, 4.3, [
    [("12/11", {"tam": 30, "negrito": True, "cor": VERDE})],
    [("cão de 17 anos, com sarcoma na cabeça e no pescoço", {})],
    {"runs": [("", {})], "depois": 2},
    [rot("Remédio: "), ("doxorrubicina, a cada 21 dias", {})],
    [rot("Tratamento: "), ("há 7 meses, com uma oncologista", {})],
], tam=18, depois=4, entrelinhas=1.2)
fonte(s, FONTE)
notas(s, """
"Um cão de 17 anos, uma seringa vermelha a cada 21 dias. Ele tem um sarcoma na cabeça e no pescoço e está há sete meses em tratamento com uma oncologista. O remédio é a doxorrubicina, e o vermelho vem da própria molécula."
NÃO dizer a dose: as unidades não estão confirmadas.
A foto da contenção: o rosto da veterinária está coberto pelos EPIs; o cão usa focinheira. [a confirmar: autorização da foto]
Cerca de 45 s.
""")
registrar(s, "D2", 45)

# ---- D3. Quimioterapia: a aplicação
s = novo("Quimioterapia: a aplicação")
foto(s, F("quimio", "05-quimio-seringa-no-acesso.jpg"), L, 1.75, 6.1, 4.1, foco=(0.5, 0.45),
     alt="A seringa vermelha no acesso venoso")
legenda(s, L, 5.9, 6.1, "A seringa no acesso venoso")
caixa(s, L + 6.35, 1.75, CW - 6.35, 4.6, NEUTRO)
texto(s, L + 6.6, 1.95, CW - 6.85, 4.3, [
    [("Seringa, e não bolsa", {"tam": 24, "negrito": True, "cor": AZUL})],
    [("a dose é pequena, e ele arrancava o acesso mordendo", {})],
    {"runs": [("", {})], "depois": 2},
    [rot("Vesicante: "), ("aplicação lenta e acesso seguro", {})],
    [rot("Proteção: "), ("avental, respirador e protetor facial", {})],
], tam=18, depois=4, entrelinhas=1.2)
fonte(s, FONTE)
notas(s, """
"Seringa, e não bolsa: ele arrancava o acesso. A dose é pequena, e ele mordia o acesso. E a doxorrubicina é vesicante: se vazar da veia, lesa o tecido. Por isso a aplicação é lenta, o acesso tem que estar seguro e quem aplica usa avental, respirador e protetor facial."
Se perguntarem da bolsa de soro (NaCl 0,9%, 250 mL): provavelmente para lavar o acesso. [a confirmar]
Cerca de 45 s.
""")
registrar(s, "D3", 45)

# ---- D4. Quimioterapia: por que 21 dias (vídeo da animação)
s = novo("Quimioterapia: por que 21 dias")
vw = CW
vh = vw * 9 / 16
if os.path.exists(os.path.join(VIDEOS, "quimio.mp4")):
    video(s, os.path.join(VIDEOS, "quimio.mp4"), os.path.join(VIDEOS, "quimio.jpg"), L, 1.7, vw, vh)
else:
    caixa(s, L, 1.7, vw, vh, NEUTRO)
    texto(s, L, 1.7 + vh / 2 - 0.3, vw, 0.6, [[pend("vídeo da quimio a gravar")]], alinh=PP_ALIGN.CENTER)
fonte(s, "Fonte: animação feita pelo autor, 2026.")
notas(s, """
O vídeo toca sozinho (cerca de 40 s): a seringa enchendo de vermelho e a cena "por que 21 dias".
"E por que 21 dias? Porque é o tempo de a medula voltar: o remédio derruba as células do sangue, e o intervalo deixa que elas se recuperem antes da próxima dose." [confirmar com a oncologista]
Plano B: a animação inteira abre sem internet em estagio/quimioterapia/dist/quimio-offline.html (teclas 1 e 4 pulam para as cenas).
Cerca de 1 min.
""")
registrar(s, "D4", 60)


# ======================================================================
if SO:   # só os blocos pedidos, para importar no Canva
    import ifc
    ifc.REGISTRO[:] = [r for r in ifc.REGISTRO if r[1][0] in SO]
ordenar(prs)
prs.core_properties.title = "Defesa de Estágio - Felipe de Oliveira Dubas Pires"
prs.core_properties.author = "Felipe de Oliveira Dubas Pires"
prs.save(SAIDA)
if not SO:
    total = escrever_titulos(os.path.join(AQUI, "titulos.md"))
    print("salvo:", SAIDA, "-", len(prs.slides), "slides,", f"{total // 60} min {total % 60:02d} s")
else:
    print("salvo:", SAIDA, "-", len(prs.slides), "slides (blocos", SO + ")")
