#!/usr/bin/env python3
"""Gera notas-para-colar-v3.html (e o PDF, com Playwright) a partir de notas-para-colar-v3.md.

Pagina 1: a lista de conferencia (o que colar, em ordem de prioridade, com caixas para marcar).
Paginas seguintes: os blocos de texto, identicos aos do .md, em ordem de slide.
Uso: python3 gerar-notas-para-colar.py   (roda na pasta estagio/defesa/ensaio/)
"""
import html
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MD = AQUI / "notas-para-colar-v3.md"
SAIDA = AQUI / "notas-para-colar-v3.html"

texto = MD.read_text(encoding="utf-8")
# so as secoes de slide (antes do "Achado")
corpo = texto.split("\n## Achado", 1)[0]
secoes = re.split(r"\n## ", corpo)[1:]

slides = []
for s in secoes:
    titulo, _, resto = s.partition("\n")
    if titulo.startswith("Como usar"):
        continue
    blocos = []
    rotulo = None
    for linha_bloco in re.finditer(r"(?:\*\*(Opção [AB][^*]*)\*\*[^\n]*\n\n)?```text\n(.*?)```", resto, re.S):
        blocos.append((linha_bloco.group(1), linha_bloco.group(2).rstrip()))
    # texto de apoio (fora dos blocos), so a primeira frase
    apoio = re.sub(r"```text.*?```", "", resto, flags=re.S)
    apoio = re.sub(r"\*\*(Opção [AB][^*]*)\*\*[^\n]*", "", apoio)
    apoio = " ".join(l.strip() for l in apoio.splitlines() if l.strip())
    apoio = re.sub(r"\*\*(.*?)\*\*", r"\1", apoio)
    apoio = re.sub(r"`(.*?)`", r"\1", apoio)
    slides.append({"titulo": titulo.strip(), "blocos": blocos, "apoio": apoio})

def prioridade(t):
    m = re.search(r"prioridade (\d)", t)
    return int(m.group(1)) if m else 9

com_texto = [s for s in slides if s["blocos"]]
sem_mudanca = [s["titulo"].split(" —")[0] for s in slides if "sem mudança" in s["titulo"]]

# ---------- pagina 1: lista ----------
linhas = []
def num(t):
    m = re.search(r"Slide (\d+)", t)
    return int(m.group(1)) if m else 0

for s in sorted(com_texto, key=lambda s: (prioridade(s["titulo"]), num(s["titulo"]))):
    t = s["titulo"]
    nome = t.split(" · ")[0]
    decisao = ""
    if "[decisão sua]" in t or "[só você sabe]" in t:
        decisao = "escolha sua: A ou B"
    elif any(b[0] for b in s["blocos"]):
        decisao = "escolha sua: A ou B"
    pedacos = [x for x in t.split(" · ") if re.search(r"\d:\d\d", x)]
    tempo = pedacos[0] if pedacos else ""
    linhas.append(
        f"<tr><td class='p'>{prioridade(t) if prioridade(t) < 9 else 'opc.'}</td><td>☐</td><td>{html.escape(nome)}</td>"
        f"<td>{html.escape(decisao)}</td><td class='t'>{html.escape(tempo)}</td></tr>"
    )

# ---------- paginas seguintes: blocos ----------
cartoes = []
for s in com_texto:
    partes = [f"<h3>☐ {html.escape(s['titulo'].replace('**', ''))}</h3>"]
    for rot, txt in s["blocos"]:
        if rot:
            partes.append(f"<p class='op'>☐ {html.escape(rot)}</p>")
        partes.append(f"<pre>{html.escape(txt)}</pre>")
    rotulos = [r for r, _ in s["blocos"] if r]
    if len(rotulos) == 1:
        outra = "B" if rotulos[0].startswith("Opção A") else "A"
        partes.append(f"<p class='op'>☐ Opção {outra}: não mexer na nota atual.</p>")
    cartoes.append("<section>" + "".join(partes) + "</section>")

doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Notas para colar no Canva (v3, 31 slides)</title>
<style>
  @page {{ size: A4; margin: 12mm; }}
  body {{ font-family: "DejaVu Sans", Arial, sans-serif; font-size: 10.5pt; color: #111; max-width: 190mm; margin: 0 auto; padding: 8px; }}
  h1 {{ font-size: 15pt; margin: 0 0 4px; }}
  h2 {{ font-size: 12pt; margin: 14px 0 6px; }}
  h3 {{ font-size: 10.5pt; margin: 0 0 4px; }}
  .sub {{ color: #444; margin: 0 0 10px; }}
  table {{ border-collapse: collapse; width: 100%; }}
  td, th {{ border-bottom: 1px solid #bbb; padding: 4px 5px; text-align: left; vertical-align: top; }}
  th {{ font-size: 9pt; color: #444; }}
  td.p {{ font-weight: bold; text-align: center; width: 22px; }}
  td.t {{ white-space: nowrap; }}
  ol {{ margin: 6px 0 0 18px; padding: 0; }}
  ol li {{ margin-bottom: 3px; }}
  .quebra {{ break-before: page; }}
  section {{ break-inside: avoid; border: 1px solid #999; border-radius: 4px; padding: 6px 8px; margin: 0 0 8px; }}
  pre {{ white-space: pre-wrap; font-family: "DejaVu Sans Mono", Consolas, monospace; font-size: 8.6pt; background: #f3f3f3; padding: 5px 6px; margin: 3px 0; }}
  .op {{ margin: 6px 0 0; font-weight: bold; font-size: 9.5pt; }}
  .rodape {{ font-size: 8.5pt; color: #555; margin-top: 10px; }}
</style></head><body>
<h1>Notas para colar no Canva — v3, 31 slides</h1>
<p class="sub">Para o domingo, 13/12 (cerca de 10 min). Gerado de <b>notas-para-colar-v3.md</b>; o texto dos blocos é o mesmo.
Para copiar e colar, use o GitHub ou esta página no celular; o papel serve para marcar o que já foi.</p>

<table>
<tr><th>Prior.</th><th>Feito</th><th>Slide</th><th>Antes de colar</th><th>Tempo</th></tr>
{''.join(linhas)}
</table>
<p><b>Não mexer:</b> {html.escape(', '.join(sem_mudanca))}.</p>
<ol>
<li>No Canva: slide → <b>Notas</b> → apagar o texto antigo → colar o bloco.</li>
<li>Seguir a ordem da coluna <b>Prior.</b>: se o tempo acabar, o que fica de fora é o que menos importa.</li>
<li>Onde houver <b>Opção A / B</b>, cole só uma (slide 4: o termo de estágio; 24: duas ou três sessões; 21 e 26: o seu jeito de contar).</li>
<li>O que está entre colchetes <b>[a confirmar]</b> é lembrete: não dizer como fato.</li>
<li>Depois de colar: as notas dos slides 19, 20, 22 e 23 ficam como estão, mas o "Tempo:" delas é maior que o da folha do cronômetro (cerca de 1 min 40 s a mais somados). Vale o tempo do ensaio.</li>
<li>Por último: baixar o PDF da v3 de novo só depois de colar (checklist da véspera).</li>
</ol>

<div class="quebra"></div>
<h2>Os blocos, em ordem de slide</h2>
{''.join(cartoes)}
<p class="rodape">Trabalho derivado (estagio/defesa/ensaio/). Interpretação clínica sempre "a confirmar" com a Cláudia ou o Thiago.</p>
</body></html>
"""
SAIDA.write_text(doc, encoding="utf-8")
print("ok:", SAIDA.name, "|", len(com_texto), "slides com texto;", "sem mudança:", sem_mudanca)

try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(SAIDA.as_uri())
        pg.pdf(path=str(SAIDA.with_suffix(".pdf")), format="A4", print_background=True,
               margin={"top": "12mm", "bottom": "12mm", "left": "12mm", "right": "12mm"})
        b.close()
    print("ok:", SAIDA.with_suffix(".pdf").name)
except Exception as e:  # sem Playwright: so o HTML
    print("PDF não gerado:", e)
