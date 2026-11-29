"""Junta as prévias (previas/slide-NN.png) numa folha só, para conferir o bloco de uma vez.

Uso:  python estagio/defesa/apresentacao-nova/folha.py
"""
import glob
import os

from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
PREVIAS = os.path.join(AQUI, "previas")

arquivos = sorted(glob.glob(os.path.join(PREVIAS, "slide-*.png")))
cols, W = 3, 640
ims = []
for a in arquivos:
    im = Image.open(a).convert("RGB")
    im.thumbnail((W, W))
    ims.append((os.path.basename(a), im))
H = max(im.height for _, im in ims) if ims else 0
linhas = (len(ims) + cols - 1) // cols
folha = Image.new("RGB", (cols * (W + 10) + 10, linhas * (H + 34) + 10), "white")
d = ImageDraw.Draw(folha)
for i, (nome, im) in enumerate(ims):
    x = 10 + (i % cols) * (W + 10)
    y = 10 + (i // cols) * (H + 34)
    d.text((x, y), nome, fill="black")
    folha.paste(im, (x, y + 18))
saida = os.path.join(PREVIAS, "folha.jpg")
folha.save(saida, quality=85)
print("folha:", saida, "-", len(ims), "slides")
