"""Slide de homenagem ao Gatito, o gato de rua do dia 02 (pedido do Felipe em 03/12).

Uso:  python3 estagio/defesa/homenagem-gatito/gerar_slide.py

Gera homenagem-gatito.pptx nesta pasta, sobre o modelo do IFC, com duas
variantes (A: homenagem simples; B: ligada a Odisseu e Argos). Não toca na
apresentação de estagio/apresentacao/. As funções de desenho são uma cópia das
de estagio/defesa/prototipo/gerar_prototipo.py.
"""
import copy
import os
import tempfile
from itertools import count

from lxml import etree
from PIL import Image, ImageOps
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

AQUI = os.path.dirname(os.path.abspath(__file__))
ESTAGIO = os.path.dirname(os.path.dirname(AQUI))
REPO = os.path.dirname(ESTAGIO)
MODELO = os.path.join(ESTAGIO, "Modelo Defesa de estágio Técnico.pptx")
SAIDA = os.path.join(AQUI, "homenagem-gatito.pptx")
TMP = tempfile.mkdtemp(prefix="gatito-")
_n = count()

VERMELHO, AZUL, VERDE = "CC0000", "0B5394", "009933"
TEXTO, CINZA, AMBAR = "333333", "666666", "B45309"
VERDE_CLARO, AZUL_CLARO, NEUTRO = "E8F4EC", "E9F0F8", "F1F4F2"
L, R = 0.55, 10.47
CW = R - L


def F(*p):
    return os.path.join(ESTAGIO, "fotos", *p)


def preparar(src, aspecto, caixa=None, foco=(0.5, 0.5), largura_max=1800):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    if caixa:
        W, H = im.size
        im = im.crop((int(caixa[0] * W), int(caixa[1] * H), int(caixa[2] * W), int(caixa[3] * H)))
    W, H = im.size
    if W / H > aspecto:
        nw = int(H * aspecto)
        x0 = int((W - nw) * foco[0])
        im = im.crop((x0, 0, x0 + nw, H))
    else:
        nh = int(W / aspecto)
        y0 = int((H - nh) * foco[1])
        im = im.crop((0, y0, W, y0 + nh))
    if im.width > largura_max:
        im = im.resize((largura_max, int(largura_max / aspecto)), Image.LANCZOS)
    caminho = os.path.join(TMP, f"img{next(_n)}.jpg")
    im.save(caminho, quality=86)
    return caminho


def foto(slide, src, x, y, w, h, caixa=None, foco=(0.5, 0.5), raio=0.1, alt=""):
    caminho = preparar(src, w / h, caixa, foco, largura_max=max(600, int(w * 230)))
    pic = slide.shapes.add_picture(caminho, Inches(x), Inches(y), Inches(w), Inches(h))
    geom = pic._element.spPr.find(qn("a:prstGeom"))
    geom.set("prst", "roundRect")
    av = geom.find(qn("a:avLst"))
    if av is None:
        av = etree.SubElement(geom, qn("a:avLst"))
    gd = etree.SubElement(av, qn("a:gd"))
    gd.set("name", "adj")
    gd.set("fmla", f"val {int(raio / min(w, h) * 100000)}")
    pic._element.nvPicPr.cNvPr.set("descr", alt)
    return pic


def texto(slide, x, y, w, h, paras, tam=16, cor=TEXTO, negrito=False, alinh=PP_ALIGN.LEFT,
          ancora=MSO_ANCHOR.TOP, depois=6):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = ancora
    for i, runs in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = alinh
        p.space_after = Pt(depois)
        if isinstance(runs, str):
            runs = [(runs, {})]
        for item in runs:
            t, o = (item, {}) if isinstance(item, str) else item
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = "Calibri"
            f.size = Pt(o.get("tam", tam))
            f.bold = o.get("negrito", negrito)
            f.italic = o.get("italico", False)
            f.color.rgb = RGBColor.from_string(o.get("cor", cor))
    return tb


def pend(t="a confirmar"):
    return (f" [{t}]", {"cor": AMBAR, "italico": True})


def legenda(slide, x, y, w, t, h=0.4, tam=15, alinh=PP_ALIGN.LEFT):
    return texto(slide, x, y, w, h, [t],
                 tam=tam, cor=CINZA, alinh=alinh)


def fonte(slide, t="Fonte: O autor."):
    return texto(slide, L, 7.42, 7.0, 0.3, [t], tam=12, cor=CINZA)


def caixa(slide, x, y, w, h, cor, raio=0.14):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.adjustments[0] = min(0.5, raio / min(w, h))
    s.fill.solid()
    s.fill.fore_color.rgb = RGBColor.from_string(cor)
    s.line.fill.background()
    s.shadow.inherit = False
    return s


def notas(slide, t):
    slide.notes_slide.notes_text_frame.text = t.strip()


def titulo(slide, t, tam=30):
    """Título em frase-afirmação: maior que um rótulo, então pode ocupar 2 linhas."""
    for sh in slide.shapes:
        if sh.has_text_frame and Emu(sh.top).inches < 1.0 and sh.text_frame.text.strip():
            p = sh.text_frame.paragraphs[0]
            p.runs[0].text = t
            p.runs[0].font.size = Pt(tam)
            for r in p.runs[1:]:
                r._r.getparent().remove(r._r)
            for extra in sh.text_frame.paragraphs[1:]:
                extra._p.getparent().remove(extra._p)
            sh.text_frame.word_wrap = True
            return sh
    raise ValueError("título não encontrado")


def tirar_corpo(slide):
    for sh in list(slide.shapes):
        if sh.has_text_frame and 1.7 < Emu(sh.top).inches < 2.0 and Emu(sh.width).inches > 9:
            sh._element.getparent().remove(sh._element)


def duplicar(prs, src):
    novo = prs.slides.add_slide(src.slide_layout)
    for sh in list(novo.shapes):
        sh._element.getparent().remove(sh._element)
    mapa = {}
    for rId, rel in src.part.rels.items():
        if rel.reltype.endswith("/image"):
            mapa[rId] = novo.part.relate_to(rel.target_part, rel.reltype)
    bg = src._element.cSld.find(qn("p:bg"))
    if bg is not None:
        novo._element.cSld.insert(0, copy.deepcopy(bg))
    for el in src.shapes._spTree.iterchildren():
        if el.tag in (qn("p:nvGrpSpPr"), qn("p:grpSpPr")):
            continue
        novo.shapes._spTree.append(copy.deepcopy(el))
    for el in novo._element.iter():
        v = el.get(qn("r:embed"))
        if v in mapa:
            el.set(qn("r:embed"), mapa[v])
    return novo


def apagar(prs, slide):
    lst = prs.slides._sldIdLst
    for sldId in list(lst):
        if prs.part.related_part(sldId.rId) is slide.part:
            prs.part.drop_rel(sldId.rId)
            lst.remove(sldId)




def G(nome):
    return os.path.join(ESTAGIO, "fotos", "gatito", nome)


# ======================================================================
prs = Presentation(MODELO)
orig = list(prs.slides)
base = duplicar(prs, orig[4])   # quadro do slide "Atividades": fundo, título, linha verde, logo


def novo(t, tam=30):
    s = duplicar(prs, base)
    titulo(s, t, tam)
    tirar_corpo(s)
    return s


# ---- A. Homenagem: três momentos, do vidro ao colo
s = novo("Foi um gato de rua que me ensinou a gostar de gatos.", tam=28)
y, h = 1.75, 3.85
w = (CW - 2 * 0.25) / 3
fotos = [
    (G("01-internado-acesso-venoso-1.jpg"), (0.5, 0.35), "29/10 · internado",
     "Eu punha a mão por baixo do vidro, e ele vinha se esfregar."),
    (G("04-gatil-04-11-story.jpg"), (0.5, 0.45), "04/11 · no gatil",
     "Ele me reconheceu e veio direto aos meus pés."),
    (G("07-gatil-no-colo-3.jpg"), (0.5, 0.5), "no gatil",
     "Fui visitá-lo umas três vezes."),
]
for i, (src, foco, quando, frase) in enumerate(fotos):
    x = L + i * (w + 0.25)
    foto(s, src, x, y, w, h, foco=foco, alt=frase)
    texto(s, x, y + h + 0.12, w, 0.32, [[(quando, {"negrito": True, "cor": AZUL})]], tam=14)
    texto(s, x, y + h + 0.44, w, 0.7, [frase], tam=14, cor=TEXTO)
caixa(s, L, 6.62, CW, 0.62, VERDE_CLARO)
texto(s, L + 0.25, 6.62, CW - 0.5, 0.62, [[
    ("Gatito", {"negrito": True, "cor": VERDE}),
    ("  ·  29/10 – 03/12/2026  ·  ", {"cor": CINZA}),
    ("Ele era muito carinhoso.", {"italico": True}),
]], tam=18, ancora=MSO_ANCHOR.MIDDLE, depois=0)
notas(s, """
[Homenagem. Fala curta, cerca de 30 s. Sugestão: no fim, antes do agradecimento.]
"Eu cheguei ao estágio sem nunca ter tido gato. No segundo dia, havia um gato de rua branco internado, que ainda não tinha nome. Eu punha a mão por baixo do vidro da baia, e ele vinha se esfregar.
Ele teve alta e voltou para o gatil. Na primeira vez que fui visitá-lo, ele me reconheceu e veio até os meus pés. Eu o chamava de Gatito.
No dia 3 de dezembro ele voltou à clínica com parada cardíaca e não resistiu. Ele era muito carinhoso."
Fotos 05 a 08 do gatil mostram o rosto do Felipe; a 07 foi a escolhida. Não há outra pessoa nas fotos deste slide.
""")

# ---- B. Variante ligada a Odisseu e Argos (fechamento)
s = novo("Argos reconheceu Odisseu. O Gatito me reconheceu.", tam=28)
wA = 5.7
y, h = 1.85, 5.7 * 0.75
foto(s, os.path.join(ESTAGIO, "defesa", "odisseu-argos", "flaxman-ulisses-e-seu-cao.jpg"),
     L, y, wA, h, alt="John Flaxman, Ulisses e seu cão")
xG = L + wA + 0.3
foto(s, G("04-gatil-04-11-story.jpg"), xG, y, R - xG, h, foco=(0.5, 0.42),
     alt="O Gatito encosta a cabeça na mão do Felipe, no gatil, 04/11")
legenda(s, L, y + h + 0.08, wA,
        "John Flaxman, Ulisses e seu cão (Odisseia, canto XVII). Domínio público.", tam=12)
legenda(s, xG, y + h + 0.08, R - xG, "Gatito, no gatil, 04/11/2026", tam=12)
caixa(s, L, 6.62, CW, 0.55, VERDE_CLARO)
texto(s, L + 0.25, 6.62, CW - 0.5, 0.55, [[
    ("Gatito", {"negrito": True, "cor": VERDE}),
    ("  ·  29/10 – 03/12/2026  ·  ", {"cor": CINZA}),
    ("Ele era muito carinhoso.", {"italico": True}),
]], tam=17, ancora=MSO_ANCHOR.MIDDLE, depois=0)
notas(s, """
[Variante para o fechamento, se o slide de Odisseu e Argos entrar na abertura: a defesa começa e termina com um animal que reconhece alguém.]
"Comecei com Argos, o cão que reconheceu Odisseu depois de vinte anos. Termino com o Gatito, um gato de rua branco que estava internado no segundo dia do meu estágio. Eu nunca tinha tido gato. Punha a mão por baixo do vidro da baia, e ele vinha se esfregar. Depois da alta, fui visitá-lo no gatil, e ele me reconheceu.
No dia 3 de dezembro ele voltou com parada cardíaca e não resistiu. Ele era muito carinhoso."
Cerca de 40 s.
""")

for sl in orig + [base]:
    apagar(prs, sl)
prs.core_properties.title = "Homenagem ao Gatito"
prs.core_properties.author = "Felipe de Oliveira Dubas Pires"
prs.save(SAIDA)
print("salvo:", SAIDA, "-", len(prs.slides), "slides")
