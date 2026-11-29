"""Monta a apresentação nova da defesa, bloco a bloco, sobre o modelo do IFC.

Uso:  python estagio/defesa/apresentacao-nova/montar.py

Gera, nesta pasta:
- Defesa-de-Estagio-Felipe-v2.pptx (fora do git até a versão final);
- titulos.md, o teste dos títulos (a defesa contada só pelos títulos).

Cada bloco segue estagio/defesa/apresentacao-nova/lista-de-slides.md, aprovada
pelo Felipe antes de entrar aqui. Não toca em estagio/apresentacao/.
"""
import copy
import os
import sys

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ifc import (AQUI, AZUL, AZUL_CLARO, CINZA, CW, ESTAGIO, NEUTRO, TEXTO, VERDE,  # noqa: E402
                 VERDE_CLARO, F, L, NOD, R, caixa, duplicar, escrever_titulos, fonte, foto,
                 fotos_da_clinica, grade, legenda, notas, ordenar, pend, registrar, rot, texto,
                 tirar_corpo, titulo)

MODELO = os.path.join(ESTAGIO, "Modelo Defesa de estágio Técnico.pptx")
SAIDA = os.path.join(AQUI, "Defesa-de-Estagio-Felipe-v2.pptx")

prs = Presentation(MODELO)
s_capa, s_orient, s_info, s_area, s_ativ, s_dific, s_consid, s_refs = list(prs.slides)
# Cópia limpa do quadro vazio (fundo, título, linha verde e logo), feita antes de
# preencher qualquer slide. Todos os slides novos saem dela.
base = duplicar(prs, s_ativ)
AMB = fotos_da_clinica()


def novo(t, tam=None):
    """Slide em branco do modelo com um título em frase.

    Títulos longos (2 linhas) descem para 26 pt, para não encostar na linha verde.
    """
    s = duplicar(prs, base)
    longo = len(t) > 55
    sh = titulo(s, t, tam or (26 if longo else 28))
    if longo:   # a caixa do título é centrada; sobe 0,17" para a 2ª linha não tocar a linha verde
        sh.top = Inches(0.30)
    tirar_corpo(s)
    return s


def frase_do_modelo(slide, t, y=1.55):
    """Nos slides do modelo, a frase-afirmação entra logo abaixo do título do IFC."""
    return texto(slide, L, y, CW, 0.5, [[(t, {"negrito": True, "cor": AZUL})]], tam=22)


# ======================================================================
# Bloco A: Parte 1, a clínica (aprovado em 29/11; o Rangel antes das fichas)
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
        sh.left, sh.top, sh.width, sh.height = Inches(2.75), Inches(1.7), Inches(4.9), Inches(3.47)
texto(s_capa, 0.8, 5.35, 8.8, 1.8, [
    [rot("Orientadora: "), ("Franciele Oliveira", {})],
    [rot("Supervisora: "), ("Cláudia Helena Bratti da Silva", {})],
    [rot("Local: "), ("Mundo Animal Clínica Veterinária, Sombrio (SC)", {})],
    [("Santa Rosa do Sul, dezembro de 2026 ", {"cor": CINZA}), pend("data")],
], tam=18, alinh=PP_ALIGN.CENTER, depois=2)
notas(s_capa, """
Apresentar-se: Felipe de Oliveira Dubas Pires, Técnico em Agropecuária integrado ao Ensino Médio, IFC Campus Santa Rosa do Sul.
Estágio na Mundo Animal Clínica Veterinária, em Sombrio, de 28/10 a 07/12/2026.
Orientadora: Franciele Oliveira. Supervisora na clínica: Cláudia Helena Bratti da Silva.
A CONFIRMAR: a data da defesa e a banca (pendência 2).
""")
registrar(s_capa, "A1", 15, modelo=True)

# ---- A2. O Rangel (a história vem antes da clínica: pedido do Felipe, 29/11)
s = novo("O Rangel queria bois; a região pediu cães e gatos.")
foto(s, F("cirurgia-felino", "01-equipe-paramentada-anestesia.jpg"), L, 1.75, 6.2, 5.0,
     alt="O Rangel opera e a Cláudia faz a anestesia, 18/11")
caixa(s, 7.0, 1.75, R - 7.0, 5.0, NEUTRO)
texto(s, 7.25, 2.05, R - 7.5, 4.6, [
    [("2005", {"tam": 40, "negrito": True, "cor": VERDE})],
    ["abriu um consultório de pequenos animais"],
    {"runs": [("", {})], "depois": 4},
    [("hoje", {"tam": 40, "negrito": True, "cor": VERDE})],
    ["deixou as consultas, mas ainda opera"],
], tam=21, depois=6)
legenda(s, L, 6.82, 6.2, "18/11: o Rangel opera; a Cláudia anestesia.")
fonte(s)
notas(s, """
[Frase-afirmação. A história da clínica contada pelo fundador.]
"O Rangel se formou em 2005 e queria trabalhar com grande porte, mas a demanda daqui era de pet. Então abriu um consultório para pequenos animais.
Vinte anos depois, se afastou das consultas pelo peso de ter a vida dos animais nas mãos todos os dias. Hoje ele só vem para operar. Eu vi ele operar um gato no dia 18."
Camadas: tese (a clínica é feita de pessoas) e caráter (o desgaste da profissão).
A CONFIRMAR: o ano em que ele deixou as consultas (o diário diz "há 2 anos"; a reflexão, "cerca de 20 anos" de profissão).
A CONFIRMAR com o Rangel e a Cláudia: a foto de 18/11 pode ir para a banca? (pendência 14; o uso no estágio foi autorizado).
Fonte da fala: conversa de 18/11, contada com autorização do Rangel. Cerca de 60 s.
""")
registrar(s, "A2", 60)

# ---- A3. Informações do estagiário (modelo)
titulo(s_info, "Informações do estagiário")
tirar_corpo(s_info)
texto(s_info, L, 1.85, 6.0, 5.3, [
    [rot("Nome do estagiário: "), ("Felipe de Oliveira Dubas Pires", {})],
    [rot("Nome da orientadora: "), ("Franciele Oliveira", {})],
    {"runs": [("", {})], "depois": 2},
    [("Identificação da empresa", {"cor": AZUL, "negrito": True, "tam": 18})],
    [rot("Razão social: "), ("Comercial Agropecuária Rangel LTDA", {})],
    [rot("Nome: "), ("Mundo Animal Clínica Veterinária", {})],
    [rot("Responsável legal: "), ("Rangel Ramos Cardoso", {})],
    [rot("Endereço: "), ("Avenida Antonio Sant'Helena, 165", {})],
    [rot("Bairro: "), ("Centro", {})],
    [rot("CEP: "), ("88960-000", {})],
    [rot("Cidade/Estado: "), ("Sombrio/SC", {})],
    [rot("Telefone: "), ("(48) 99924-7977", {})],
    [rot("Site: "), ("não possui ", {}), pend()],
], tam=17, depois=5)
foto(s_info, AMB["fachada"], 6.85, 1.95, 3.62, 3.25, caixa=(0.03, 0.05, 0.97, 0.93), alt="Fachada da clínica")
legenda(s_info, 6.85, 5.28, 3.62, "Fachada da clínica")
fonte(s_info)
notas(s_info, """
Só o essencial: a banca lê a ficha.
Mundo Animal é o nome; a razão social leva o nome do fundador, o Rangel (por isso os laudos dizem "Clínica Veterinária Rangel").
A CONFIRMAR com a clínica: endereço, telefone e responsável legal continuam iguais? Há site?
Foto da fachada: da defesa da Yasmin (2025), com "Fonte: O autor" por decisão do Felipe em 29/11. Se ele tirar uma foto nova até 07/12, ela entra no lugar.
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
], tam=20, depois=12)
caixa(s_area, 6.95, 1.95, 3.52, 2.3, VERDE_CLARO)
texto(s_area, 7.2, 2.15, 3.02, 2.0, [
    [("28/10 a 07/12", {"tam": 34, "negrito": True, "cor": VERDE})],
    [("período do estágio", {"tam": 18})],
    [("2026", {"tam": 16, "cor": CINZA})],
], depois=2)
caixa(s_area, 6.95, 4.5, 3.52, 2.3, AZUL_CLARO)
texto(s_area, 7.2, 4.7, 3.02, 2.0, [
    [("8h às 18h", {"tam": 40, "negrito": True, "cor": AZUL})],
    [("horário no estágio", {"tam": 18})],
    [("manhã e tarde no mesmo dia", {"tam": 16, "cor": CINZA})],
], depois=2)
notas(s_area, """
Período: 28/10 a 07/12/2026. Horário: 08:00–13:00 e 13:00–18:00.
A CONFIRMAR: a carga horária semanal e total (quantas horas contam por dia) e o nome do setor (pendência 3).
LEMBRETE do modelo do IFC: entregar em separado, no dia da defesa, o plano de atividades de estágio (estagiário/orientador e empresa).
""")
registrar(s_area, "A4", 30, modelo=True)

# ---- A5. Serviços
s = novo("Num mesmo prédio: consulta, cirurgia, exame, vacina, banho e tosa.")
grade(s, [
    (F("geral", "15-exame-fisico-cao.jpg"), "Consulta", {"caixa": (0, 0.14, 1, 1), "foco": (0.5, 0.4)}),
    (NOD("foto3-mesa-instrumentais.jpg"), "Cirurgia", {}),
    (F("geral", "01-analisador-hematologico.jpg"), "Exame de sangue", {"foco": (0.5, 0.4)}),
    (F("dia-23-11", "01-rx-lateral-esquerda-14h38.jpg"), "Exame de imagem", {"caixa": (0, 0.2, 1, 0.78)}),
    (F("geral", "19-vacina-vanguard-plus.jpg"), "Vacina", {"foco": (0.5, 0.45)}),
    (AMB["banho"], "Banho e tosa", {}),
])
fonte(s)
notas(s, """
[Frase-afirmação + mosaico: uma foto por serviço.]
Um serviço por foto, uma frase cada. Não descrever cada um: os casos da Parte 2 vão mostrar.
"Na Mundo Animal, tudo acontece no mesmo prédio: a consulta, a cirurgia, os exames de sangue e de imagem, a vacina e o banho e tosa, além do pet shop."
Exame de imagem: raio-X de 23/11, recortado sem o nome da paciente e da tutora.
Foto do banho e tosa: da defesa da Yasmin (2025); o ambiente continua igual (Felipe, 24/11). "Fonte: O autor" por decisão do Felipe em 29/11.
Cerca de 60 s.
""")
registrar(s, "A5", 60)

# ---- A6. Ambientes
s = novo("Do balcão à sala de cirurgia, a clínica tem 12 ambientes.")
grade(s, [
    (AMB["recepcao"], "Recepção", {}),
    (F("dia-24-11", "03-consultorio.jpg"), "Consultório", {}),
    (F("dia-24-11", "04-internamento.jpg"), "Internamento", {"foco": (0.5, 0.55)}),
    (AMB["espera"], "Espera e pesagem", {}),
    (AMB["petshop"], "Pet shop", {}),
    (AMB["cirurgia"], "Sala de cirurgia", {}),
])
fonte(s)
notas(s, """
[Frase-afirmação + os ambientes.]
Percorrer rápido: recepção, consultório, internamento, espera e pesagem, pet shop, sala de cirurgia.
Fotos do consultório e do internamento: suas, de 24/11. As outras: da defesa da Yasmin (2025); os ambientes continuam iguais (Felipe, 24/11). "Fonte: O autor" por decisão do Felipe em 29/11.
A CONFIRMAR: o número de ambientes (12 vem do esboço da Parte 1).
Cerca de 50 s.
""")
registrar(s, "A6", 50)

# ---- A7. Equipamentos
s = novo("O que não se vê a olho nu, a clínica vê com raio-X, ultrassom, analisador e microscópio.")
fw, fh, g = 2.3, 3.0, 0.22
fotos = [
    (F("dia02", "13-gerador-de-raio-x.jpg"), "Raio-X digital", {"foco": (0.5, 0.3)}),
    (F("dia07", "01-ultrassom-gato-paraplegico.jpg"), "Ultrassom", {"caixa": (0.28, 0.12, 0.56, 0.72)}),
    (F("geral", "05-vetscan-vs2.jpg"), "Analisador", {"foco": (0.5, 0.35)}),
    (F("geral", "06-microscopio.jpg"), "Microscópio", {"foco": (0.5, 0.3)}),
]
for i, (src, leg, kw) in enumerate(fotos):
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
fonte(s)
notas(s, """
[Frase-afirmação + 4 equipamentos. Camada: tornar visível o oculto.]
"Esses equipamentos vão aparecer nos casos: o raio-X da Katita, o ultrassom do gato paraplégico, a cistocentese guiada por ultrassom."
Raio-X digital: gerador portátil no suporte de teto e detector na mesa; a imagem sai no notebook.
Analisador bioquímico VetScan VS2: o rotor de reagentes gira e cada câmara é lida por fotometria.
Autoclaves (Cristófoli Vitale 21 e Bioex, 18/11): esterilizam os instrumentos com vapor sob pressão.
Geladeira de vacinas: 6 °C no dia da foto, dentro da faixa de 2 a 8 °C.
Foto do ultrassom: recortada para tirar os rostos (checklist de privacidade, item 1).
Cerca de 60 s.
""")
registrar(s, "A7", 60)

# ---- A8. Atividades realizadas (modelo)
titulo(s_ativ, "Atividades realizadas")
tirar_corpo(s_ativ)
frase_do_modelo(s_ativ, "Acompanhei e auxiliei, sob supervisão, a rotina inteira da clínica.")
numeros = [
    ("11", "procedimentos sob anestesia"), ("2", "castrações"), ("3", "nodulectomias"),
    ("5", "ultrassons"), ("4", "pacientes no raio-X"), ("1", "quimioterapia"),
    ("1", "criocirurgia"), ("1", "transfusão de sangue"), ("2", "eutanásias acompanhadas"),
]
cw_, ch_, gx, gy = (CW - 2 * 0.25) / 3, 1.32, 0.25, 0.2
for i, (n, rotulo) in enumerate(numeros):
    x = L + (i % 3) * (cw_ + gx)
    y = 2.25 + (i // 3) * (ch_ + gy)
    caixa(s_ativ, x, y, cw_, ch_, VERDE_CLARO if i % 2 == 0 else AZUL_CLARO)
    texto(s_ativ, x + 0.2, y + 0.12, 1.1, ch_ - 0.24, [[(n, {"tam": 44, "negrito": True,
                                                             "cor": VERDE if i % 2 == 0 else AZUL})]],
          alinh=PP_ALIGN.CENTER)
    texto(s_ativ, x + 1.35, y + 0.2, cw_ - 1.5, ch_ - 0.3, [rotulo], tam=19)
texto(s_ativ, L, 6.85, CW, 0.45, [[("Também: vacinas, consultas, testes rápidos, banho e tosa.",
                                    {"italico": True, "cor": CINZA})]], tam=18)
fonte(s_ativ, "Contagem do diário, de 28/10 a 26/11.")
notas(s_ativ, """
Visão geral do que foi acompanhado. Usar sempre "acompanhei" e "auxiliei sob supervisão": incisão, ligadura, sutura e eutanásia são atos do médico veterinário (Lei 5.517/68; a confirmar com a Fran).
Os 11 procedimentos sob anestesia: odontologia em cão (28/10); Katita (29/10); Barão, extrações (04/11); nodulectomia da pálpebra (05/11); castração de cadela (11/11, com o meu auxílio); castração de gata (17/11); nodulectomia da axila (17/11); fecaloma (18/11); nodulectomia (24/11); 2 profilaxias com extração (25/11).
Transfusão: Mel Serafina (06/11). Eutanásias: 28/10 e 19/11 (na grade por decisão do Felipe, 29/11).
ATUALIZAR até 07/12: os números são um mínimo (atividades-contagem.md).
Fala de saída: "Desses, escolhi os casos que mais me ensinaram."
Cerca de 60 s.
""")
registrar(s_ativ, "A8", 60, modelo=True)


# ======================================================================
ordenar(prs)
prs.core_properties.title = "Defesa de Estágio - Felipe de Oliveira Dubas Pires"
prs.core_properties.author = "Felipe de Oliveira Dubas Pires"
prs.save(SAIDA)
total = escrever_titulos(os.path.join(AQUI, "titulos.md"))
print("salvo:", SAIDA, "-", len(prs.slides), "slides,", f"{total // 60} min {total % 60:02d} s")
