"""Funções de desenho sobre o modelo do IFC, para montar.py.

Vêm de estagio/apresentacao/montar_apresentacao.py e de
estagio/defesa/prototipo/gerar_prototipo.py, com duas mudanças:
- nenhum texto abaixo de 16 pt (slide "Orientações" do modelo do IFC);
- registrar(): cada slide entra numa lista com o código, o tempo e se é do
  modelo, e essa lista dá a ordem final e o titulos.md.
"""
import copy
import os
import tempfile
from itertools import count

from lxml import etree
from PIL import Image, ImageOps
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

AQUI = os.path.dirname(os.path.abspath(__file__))
ESTAGIO = os.path.dirname(os.path.dirname(AQUI))
REPO = os.path.dirname(ESTAGIO)
TMP = tempfile.mkdtemp(prefix="defesa-v2-")
_n = count()

# Cores do modelo do IFC
VERMELHO = "CC0000"   # títulos
AZUL = "0B5394"       # rótulos
VERDE = "009933"      # linha do título
TEXTO = "333333"
CINZA = "666666"
VERDE_CLARO = "E8F4EC"
AZUL_CLARO = "E9F0F8"
NEUTRO = "F1F4F2"
AMBAR = "B45309"      # pendências ("a confirmar")

MIN_PT = 16           # regra do modelo do IFC
L, R = 0.55, 10.47    # margens do conteúdo (polegadas)
CW = R - L


# ---------------------------------------------------------------- caminhos
def F(*partes):
    return os.path.join(ESTAGIO, "fotos", *partes)


def K(nome):
    return os.path.join(REPO, "katita-3d", "img", nome)


def NOD(nome):
    return os.path.join(ESTAGIO, "animacao-nodulectomia", "referencias", nome)


def fotos_da_clinica():
    """Extrai do PDF da defesa da Yasmin (2025) as fotos dos ambientes (págs. 3 a 12).

    Os nomes seguem a numeração do pdfimages usada em montar_apresentacao.py
    (y-PÁGINA-ÍNDICE), mas a extração é feita com o pymupdf.
    """
    import pymupdf

    pasta = os.path.join(TMP, "amb")
    os.makedirs(pasta, exist_ok=True)
    doc = pymupdf.open(os.path.join(ESTAGIO, "pdfs", "defesa-yasmin-2025.pdf"))
    caminhos, n = {}, 0
    for pno in range(2, 12):
        for img in doc[pno].get_images(full=True):
            info = doc.extract_image(img[0])
            nome = "y-%03d-%03d" % (pno + 1, n)
            caminho = os.path.join(pasta, "%s.%s" % (nome, info["ext"]))
            with open(caminho, "wb") as f:
                f.write(info["image"])
            caminhos[nome] = caminho
            n += 1
    nomes = {
        "fachada": "y-003-001", "recepcao": "y-004-003", "petshop": "y-004-004",
        "espera": "y-007-012", "banho": "y-010-021", "cirurgia": "y-012-027",
    }
    return {k: caminhos[v] for k, v in nomes.items()}


# ---------------------------------------------------------------- imagens
def preparar(src, aspecto, caixa=None, foco=(0.5, 0.5), largura_max=1800):
    """Recorta a imagem para preencher o quadro sem distorcer.

    caixa: recorte prévio em frações (x0, y0, x1, y1), para tirar rostos e nomes.
    foco: onde fica a janela de recorte (0 = esquerda/topo, 1 = direita/base).
    """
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


def foto(slide, src, x, y, w, h, caixa=None, foco=(0.5, 0.5), raio=0.1, forma="roundRect", alt=""):
    caminho = preparar(src, w / h, caixa, foco, largura_max=max(600, int(w * 230)))
    pic = slide.shapes.add_picture(caminho, Inches(x), Inches(y), Inches(w), Inches(h))
    geom = pic._element.spPr.find(qn("a:prstGeom"))
    geom.set("prst", forma)
    if forma == "roundRect":
        av = geom.find(qn("a:avLst"))
        if av is None:
            av = etree.SubElement(geom, qn("a:avLst"))
        gd = etree.SubElement(av, qn("a:gd"))
        gd.set("name", "adj")
        gd.set("fmla", f"val {int(raio / min(w, h) * 100000)}")
    pic._element.nvPicPr.cNvPr.set("descr", alt)
    return pic


# ---------------------------------------------------------------- texto
def _bullet(p, nivel_pol=0.28):
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(Inches(nivel_pol)))
    pPr.set("indent", str(-Inches(nivel_pol)))
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum", "a:buFont"):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    buFont = etree.SubElement(pPr, qn("a:buFont"))
    buFont.set("typeface", "Arial")
    buChar = etree.SubElement(pPr, qn("a:buChar"))
    buChar.set("char", "•")


def texto(slide, x, y, w, h, paras, tam=18, cor=TEXTO, negrito=False, alinh=PP_ALIGN.LEFT,
          ancora=MSO_ANCHOR.TOP, fonte="Calibri", depois=6, nome=None, entrelinhas=None):
    """paras: lista de str, de listas de (texto, opções) ou de dicts {runs, bullet, depois}.

    entrelinhas: espaçamento entre linhas (ex.: 1.5). O Canva ignora o espaço depois do
    parágrafo ao importar, mas respeita o entrelinhas.
    """
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if nome:
        tb.name = nome
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = ancora
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        opts = {}
        if isinstance(para, dict):
            opts = para
            runs = para["runs"]
        else:
            runs = para
        if isinstance(runs, str):
            runs = [(runs, {})]
        runs = [(r, {}) if isinstance(r, str) else r for r in runs]
        p.alignment = opts.get("alinh", alinh)
        p.space_after = Pt(opts.get("depois", depois))
        if entrelinhas:
            p.line_spacing = entrelinhas
        if opts.get("bullet"):
            _bullet(p)
        for t, o in runs:
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = o.get("fonte", fonte)
            tamanho = o.get("tam", tam)
            assert tamanho >= MIN_PT, f"texto abaixo de {MIN_PT} pt: {t!r}"
            f.size = Pt(tamanho)
            f.bold = o.get("negrito", negrito)
            f.italic = o.get("italico", False)
            f.color.rgb = RGBColor.from_string(o.get("cor", cor))
    return tb


def rot(t):
    """Rótulo em azul e negrito."""
    return (t, {"cor": AZUL, "negrito": True})


def pend(t="a confirmar"):
    """Pendência em âmbar e itálico, para achar fácil e trocar."""
    return (f"[{t}]", {"cor": AMBAR, "italico": True})


def legenda(slide, x, y, w, t, h=0.4, tam=MIN_PT, alinh=PP_ALIGN.LEFT):
    return texto(slide, x, y, w, h, [t], tam=tam, cor=TEXTO, alinh=alinh, nome="legenda")


def fonte(slide, t="Fonte: O autor."):
    return texto(slide, L, 7.38, 7.0, 0.32, [t], tam=MIN_PT, cor=CINZA, nome="fonte")


def caixa(slide, x, y, w, h, cor, raio=0.14):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.adjustments[0] = min(0.5, raio / min(w, h))
    s.fill.solid()
    s.fill.fore_color.rgb = RGBColor.from_string(cor)
    s.line.fill.background()
    s.shadow.inherit = False
    return s


def video(slide, mp4, capa, x, y, w, h):
    """Vídeo dentro do slide (mp4), com a imagem de capa. Gerado por gravar-videos.cjs."""
    return slide.shapes.add_movie(mp4, Inches(x), Inches(y), Inches(w), Inches(h),
                                  poster_frame_image=capa, mime_type="video/mp4")


def notas(slide, t):
    slide.notes_slide.notes_text_frame.text = t.strip()


# ---------------------------------------------------------------- slides
def titulo(slide, t, tam=None):
    """Troca o texto do título do modelo, mantendo a formatação (Arial, vermelho)."""
    for sh in slide.shapes:
        if sh.has_text_frame and Emu(sh.top).inches < 1.0 and sh.text_frame.text.strip():
            p = sh.text_frame.paragraphs[0]
            p.runs[0].text = t
            if tam:
                p.runs[0].font.size = Pt(tam)
            for r in p.runs[1:]:
                r._r.getparent().remove(r._r)
            for extra in sh.text_frame.paragraphs[1:]:
                extra._p.getparent().remove(extra._p)
            sh.text_frame.word_wrap = True
            sh.name = "titulo"
            return sh
    raise ValueError("título não encontrado")


def tirar_corpo(slide):
    """Remove a caixa de texto grande do corpo do modelo."""
    for sh in list(slide.shapes):
        if sh.has_text_frame and 1.7 < Emu(sh.top).inches < 2.0 and Emu(sh.width).inches > 9:
            sh._element.getparent().remove(sh._element)


def duplicar(prs, src):
    """Copia um slide do modelo (fundo, título, linha verde e logo)."""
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
    mc = "{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent"
    for filho in src._element:
        if filho.tag in (mc, qn("p:transition")):
            novo._element.append(copy.deepcopy(filho))
    return novo


def apagar(prs, slide):
    lst = prs.slides._sldIdLst
    for sldId in list(lst):
        if prs.part.related_part(sldId.rId) is slide.part:
            prs.part.drop_rel(sldId.rId)
            lst.remove(sldId)


def grade(slide, itens, y0=1.75, cols=3, h_foto=2.05, gap=0.25, h_leg=0.42, linha_gap=0.18):
    """Grade de fotos com legenda embaixo. itens: (src, legenda, kwargs)."""
    w = (CW - gap * (cols - 1)) / cols
    for i, (src, leg, kw) in enumerate(itens):
        c, lnh = i % cols, i // cols
        x = L + c * (w + gap)
        y = y0 + lnh * (h_foto + h_leg + linha_gap)
        foto(slide, src, x, y, w, h_foto, alt=leg, **kw)
        legenda(slide, x, y + h_foto + 0.06, w, leg, h=h_leg)


# ---------------------------------------------------------------- registro
REGISTRO = []   # (slide, código, segundos, do_modelo)


def registrar(slide, codigo, segundos, modelo=False):
    REGISTRO.append((slide, codigo, segundos, modelo))
    return slide


def ordenar(prs):
    """Põe os slides na ordem do registro e apaga os que não foram registrados."""
    partes = {s.part for s, *_ in REGISTRO}
    for s in list(prs.slides):
        if s.part not in partes:
            apagar(prs, s)
    lst = prs.slides._sldIdLst
    por_parte = {prs.part.related_part(e.rId): e for e in lst}
    for e in list(lst):
        lst.remove(e)
    for s, *_ in REGISTRO:
        lst.append(por_parte[s.part])


def _palavras(slide):
    """Palavras na tela, sem o título nem a linha de fonte."""
    n = 0
    for sh in slide.shapes:
        if sh.has_text_frame and sh.name not in ("titulo", "fonte"):
            n += len(sh.text_frame.text.split())
    return n


def escrever_titulos(caminho):
    """O teste dos títulos: a defesa contada só pelos títulos, com palavras e tempo."""
    linhas = [
        "# Os títulos em sequência (gerado por montar.py)",
        "",
        "> Lidos em ordem, os títulos têm que contar a defesa. Meta: de 15 a 25 palavras na tela "
        "(sem contar o título), menos nos slides do modelo do IFC, que são fichas.",
        "",
        "| # | Código | Título | Palavras | Tempo | Acumulado |",
        "|---|---|---|---|---|---|",
    ]
    total = 0
    for i, (s, cod, seg, modelo) in enumerate(REGISTRO, 1):
        tit = next((" ".join(sh.text_frame.text.split()) for sh in s.shapes if sh.name == "titulo"), "")
        pal = _palavras(s)
        alerta = "" if modelo or pal <= 25 else " ⚠️"
        total += seg
        linhas.append(f"| {i} | {cod} | {tit} | {pal}{' (modelo)' if modelo else ''}{alerta} | "
                      f"{seg // 60}:{seg % 60:02d} | {total // 60}:{total % 60:02d} |")
    linhas += ["", f"**Total: {total // 60} min {total % 60:02d} s em {len(REGISTRO)} slides.**", ""]
    with open(caminho, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))
    return total
