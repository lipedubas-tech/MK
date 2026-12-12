#!/usr/bin/env python3
"""Gera a folha do cronômetro do dia 15/12 a partir das escolhas feitas depois do ensaio.

Entrada: folha-dia15-escolhas.json (nesta pasta).
Saída:   folha-cronometro-dia15.html e folha-cronometro-dia15.pdf (uma página A4).

Os tempos de base são os da folha-cronometro-v3 (11/12, 16h41: total 20:30; 12/12, 13h41: 31 slides, + 0:45 do slide do Gatito = 21:15).
Não mexe em nenhum outro arquivo. Uso: python3 gerar-folha-dia15.py [--sem-pdf]
"""
import json, sys, html, pathlib

AQUI = pathlib.Path(__file__).resolve().parent

# (nº, título, segundos, nota da v3) — copiado da folha-cronometro-v3.html
BASE = [
    (1, "Capa", 32, ""),
    (2, "Histórico da clínica (o Rangel)", 45, ""),
    (3, "Informações do estagiário e da empresa", 28, "só apontar a ficha"),
    (4, "Área do estágio", 29, "destacar período e carga horária"),
    (5, "Serviços: consultas e exames", 24, ""),
    (6, "Serviços: cirurgia e cuidados", 23, ""),
    (7, "Infraestrutura: recepção e apoio", 28, ""),
    (8, "Infraestrutura: ambientes clínicos", 21, ""),
    (9, "Equipamentos", 38, ""),
    (10, "Atividades realizadas", 48, "“sob supervisão”"),
    (11, "Seleção de casos", 32, "só os nomes"),
    (12, "O primeiro dia (28/10)", 39, ""),
    (13, "Katita + link 3D", 154, "abrir o link; etapa 3 até o fim da 6"),
    (14, "Criocirurgia", 42, ""),
    (15, "Quimioterapia", 28, "não dizer a dose"),
    (16, "Quimioterapia: a aplicação", 36, ""),
    (17, "Castrações + link 3D", 100, "abrir o link de verdade"),
    (18, "Nodulectomia + link 3D", 66, "link depende do cdnjs"),
    (19, "Esporotricose", 61, ""),
    (20, "Fecaloma", 37, ""),
    (21, "Filhotes", 31, ""),
    (22, "Filhote com parvovirose", 38, ""),
    (23, "Coelho com miíase", 53, ""),
    (24, "Cadela de 17 anos", 35, ""),
    (25, "Cesariana de emergência", 52, ""),
    (26, "Dificuldades (três itens)", 44, ""),
    (27, "Considerações finais", 35, ""),
    (28, "Dúvidas e perguntas?", 8, ""),
    (29, "Agradecimentos", 13, ""),
    (30, "O Gatito · Obrigado!!", 45, "slide novo; a fala é sua"),
    (31, "Colagem", 10, ""),
]
assert sum(s for _, _, s, _ in BASE) == 21 * 60 + 15, "a base deve somar 21:15, como a folha v3 de 12/12"

MARCOS = [10, 13, 19, 24, 25, 31]  # fim de cada trecho ◆
TRECHOS = [(1, 10), (11, 13), (14, 19), (20, 24), (25, 25), (26, 31)]

JEITO = {"A": (0, "jeito A: contar"), "B": (-37, "jeito B: uma frase"), "C": (-47, "jeito C: passar em silêncio")}

# corte: (rótulo, {slide: segundos}, nota no slide)
CORTES = {
    "animacao-nodulectomia": ("Animação da nodulectomia (fica só o slide 18)", {18: -40}, "sem abrir a animação"),
    "slides-3-4-apontados": ("Slides 3 e 4 só apontados", {3: -15, 4: -15}, "“os dados estão aqui”"),
    "slide-16-uma-frase": ("Slide 16 numa frase", {16: -20}, "“seringa, e não bolsa”"),
    "cesariana-B": ("Cesariana no jeito B (uma frase)", {25: -37}, "jeito B: uma frase"),
    "animacao-castracao": ("Animação da castração (fica só o slide 17)", {17: -50}, "sem abrir a animação"),
    "slides-5-8-uma-frase": ("Slides 5 a 8 numa frase só", {5: -15, 6: -15, 7: -15, 8: -15}, "numa frase só"),
}
ORDEM_CORTES = ["animacao-nodulectomia", "slides-3-4-apontados", "slide-16-uma-frase",
                "cesariana-B", "animacao-castracao", "slides-5-8-uma-frase"]

EXTRAS = {
    "site": ("Abrir o “Site”", {26: 30}, "+ abrir o Site"),
    "katita-30-dias": ("Katita: “30 dias depois”", {13: 30}, "+ “30 dias depois”"),
    "animacao-quimio": ("Animação da quimio", {16: 60}, "+ animação da quimio"),
    "argos": ("Argos nas considerações", {27: 13}, "+ Argos"),
}

TERMOS = {  # folha-termos-v3: slide, segundos, palavra
    "fluidoterapia": (10, 3, "fluidoterapia"), "grade": (11, 5, "“explico cada termo no caso”"),
    "condilos": (13, 11, "úmero e côndilos"), "ulna": (13, 4, "ulna"), "melanoma": (14, 7, "melanoma"),
    "sarcoma": (15, 10, "sarcoma"), "acesso": (16, 9, "acesso"), "colar": (19, 8, "colar"),
    "parvovirose": (22, 10, "parvovirose"),
}


def mmss(s):
    s = int(round(s))
    sinal = "− " if s < 0 else ""
    s = abs(s)
    return f"{sinal}{s // 60}:{s % 60:02d}"


def ler_mmss(t):
    m, s = str(t).strip().split(":")
    return int(m) * 60 + int(s)


def montar(esc):
    pendente = []
    tempo = {n: s for n, _, s, _ in BASE}
    notas = {n: ([nota] if nota else []) for n, _, _, nota in BASE}
    aplicados = []

    jeito = esc.get("jeito_cesariana")
    if jeito is None:
        pendente.append("jeito da cesariana (usando A)")
        jeito = "A"
    d, txt = JEITO[jeito]
    tempo[25] += d
    notas[25].append(txt)

    cortes = esc.get("cortes")
    if cortes is None:
        pendente.append("cortes")
        cortes = []
    for c in cortes:
        if c == "cesariana-B":
            continue  # o jeito da cesariana decide
        rot, deltas, nota = CORTES[c]
        for sl, dd in deltas.items():
            tempo[sl] += dd
            notas[sl].append(nota)
        aplicados.append(rot)

    extras = esc.get("extras")
    if extras is None:
        pendente.append("o que entra se sobrar")
        extras = []
    for e in extras:
        rot, deltas, nota = EXTRAS[e]
        for sl, dd in deltas.items():
            tempo[sl] += dd
            notas[sl].append(nota)

    termos = esc.get("termos")
    if termos is None:
        pendente.append("frases dos termos")
        termos = []
    for t in termos:
        sl, dd, pal = TERMOS[t]
        tempo[sl] += dd
        notas[sl].append("explicar: " + pal)

    for sl, dd in (esc.get("ajuste_por_slide") or {}).items():
        tempo[int(sl)] += dd

    # ritmo do ensaio, trecho a trecho
    marcos = esc.get("marcos_ensaio") or [None] * 6
    fatores = [1.0] * 6
    base_s = {n: s for n, _, s, _ in BASE}
    if any(marcos):
        anterior = 0
        for i, (a, b) in enumerate(TRECHOS):
            m = marcos[i]
            if m is not None and anterior is not None:
                real = ler_mmss(m) - anterior
                prev = sum(base_s[n] for n in range(a, b + 1))
                fatores[i] = real / prev
            anterior = ler_mmss(m) if m is not None else None
        for i, (a, b) in enumerate(TRECHOS):
            for n in range(a, b + 1):
                tempo[n] = tempo[n] * fatores[i]
    else:
        pendente.append("tempos do ensaio")

    tmax = esc.get("tempo_maximo_min")
    if tmax is None:
        pendente.append("tempo máximo (Fran)")

    # socorro: o que ainda dá para tirar depois de cada ◆ (primeiro os acréscimos, depois a lista)
    socorro_pool = []
    for e in extras:
        rot, deltas, _ = EXTRAS[e]
        for sl, dd in deltas.items():
            socorro_pool.append((sl, "tirar: " + rot, dd))
    for c in ORDEM_CORTES:
        if c in cortes or (c == "cesariana-B" and jeito != "A"):
            continue
        rot, deltas, _ = CORTES[c]
        socorro_pool.append((min(deltas), rot, -sum(deltas.values())))

    linhas, acum = [], 0
    for n, tit, _, _ in BASE:
        acum += tempo[n]
        soc = ""
        if n in MARCOS and n != 31:
            depois = [(rot, g) for sl, rot, g in socorro_pool if sl > n]
            escolha, ganho = [], 0
            for rot, g in depois:
                if ganho >= 60:
                    break
                escolha.append(f"{html.escape(rot)} (<span style='white-space:nowrap'>{mmss(-g)}</span>)")
                ganho += g
            soc = (f"Passou de <b>{mmss(acum + 60)}</b>: " + "; ".join(escolha)) if escolha else "Nada mais a cortar depois daqui."
        linhas.append((n, tit, "; ".join(notas[n]), tempo[n], acum, n in MARCOS, soc))
    total = acum
    return dict(linhas=linhas, total=total, pendente=pendente, jeito=jeito, aplicados=aplicados,
                extras=[EXTRAS[e][0] for e in extras], termos=[TERMOS[t][2] for t in termos],
                fatores=fatores, marcos=marcos, tmax=tmax, reserva=esc.get("reserva_s", 60),
                ensaio=esc.get("ensaio_usado"))


CSS = """
@page { size: A4; margin: 9mm 11mm; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 8.4pt; line-height: 1.22; color: #111; margin: 0; }
h1 { font-size: 14pt; margin: 0 0 1mm; }
.sub { font-size: 7.9pt; color: #444; margin: 0 0 1.6mm; }
.aviso { border: 1.4pt solid #111; background: #eee; padding: 1.2mm 2mm; margin-bottom: 1.8mm; font-size: 8pt; }
table { width: 100%; border-collapse: collapse; }
td, th { border-bottom: .5pt solid #bbb; padding: .6mm 1.2mm; vertical-align: middle; text-align: left; }
th { font-size: 7.6pt; background: #eee; }
td.n { width: 7mm; font-weight: bold; text-align: center; }
td.t { width: 13mm; text-align: right; font-variant-numeric: tabular-nums; }
td i { color: #555; font-size: 7.3pt; }
td.s { font-size: 7.2pt; width: 72mm; }
tr.m td { background: #fff4d6; font-weight: bold; border-top: 1pt solid #111; }
tr.m td i, tr.m td.s { font-weight: normal; }
.total td { border-top: 1.2pt solid #111; font-weight: bold; background: #f4f4f4; }
.res { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; margin-top: 1.8mm; font-size: 7.6pt; }
.res b { display: block; font-size: 8.4pt; margin-bottom: .4mm; }
.rodape { margin-top: 1.4mm; font-size: 6.9pt; color: #444; }
"""


def html_folha(r):
    e = html.escape
    rows = []
    for n, tit, nota, t, ac, marco, soc in r["linhas"]:
        rows.append(
            f'<tr class="{"m" if marco else ""}"><td class="n">{n}</td><td>{e(tit)}'
            + (f" <i>{e(nota)}</i>" if nota else "")
            + f'</td><td class="t">{mmss(t)}</td><td class="t">{"◆ " if marco else ""}{mmss(ac)}</td>'
            f'<td class="s">{soc}</td></tr>')
    total = r["total"]
    if r["tmax"]:
        limite = r["tmax"] * 60 - r["reserva"]
        folga = limite - total
        conta = (f"Tempo máximo {r['tmax']} min, reserva {mmss(r['reserva'])}: "
                 + (f"sobra <b>{mmss(folga)}</b>." if folga >= 0 else f"<b>passa {mmss(-folga)}</b>: escolha mais cortes antes de imprimir."))
    else:
        conta = "Tempo máximo da defesa: <b>ainda sem o número da Fran</b>."
    aviso = ""
    if r["pendente"]:
        aviso = ('<div class="aviso"><b>RASCUNHO, não imprimir para o dia.</b> Ainda falta: '
                 + e("; ".join(r["pendente"])) + ". Sem essas escolhas, a folha repete a da v3.</div>")
    ritmo = "Sem tempos de ensaio: tempos da conta (100 palavras por minuto)."
    if any(r["marcos"]):
        partes = [f"{a}–{b}: ×{f:.2f}" for (a, b), f in zip(TRECHOS, r["fatores"])]
        ritmo = f"Tempos ajustados ao seu ritmo do ensaio {e(str(r['ensaio'] or ''))} (por trecho: " + ", ".join(partes) + ")."
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Folha do cronômetro: dia 15/12</title>
<style>{CSS}</style></head><body>
<h1>Folha do cronômetro: dia da defesa, 15/12</h1>
<p class="sub">A cópia limpa, com as escolhas feitas depois dos ensaios. Olhe o relógio só nas linhas amarelas (◆). Se estiver mais de 1 min atrasado ali, faça o que a última coluna diz, na ordem, e siga.</p>
{aviso}
<table>
<tr><th>#</th><th>Slide</th><th style="text-align:right">Tempo</th><th style="text-align:right">Acumulado</th><th>Se atrasar aqui</th></tr>
{''.join(rows)}
<tr class="total"><td></td><td>Total previsto</td><td></td><td class="t">{mmss(total)}</td><td class="s">{conta}</td></tr>
</table>
<div class="res">
<div><b>O que ficou decidido</b>
Cesariana: {e(JEITO[r['jeito']][1])}.<br>
Cortes já feitos: {e('; '.join(r['aplicados']) or 'nenhum')}.<br>
Acréscimos: {e('; '.join(r['extras']) or 'nenhum')}.<br>
Termos explicados: {e(', '.join(r['termos']) or 'nenhum')}.</div>
<div><b>Lembre</b>
Não corte a Katita nem a esporotricose.<br>
Link parado 15 s: folha <i>Se o link não abrir</i>.<br>
Abas: 1 Canva, 2 Katita, 3 Castração, 4 Nodulectomia, 5 Site (Ctrl + número).<br>
{ritmo}</div>
</div>
<p class="rodape">Gerada por <code>ensaio/gerar-folha-dia15.py</code> a partir de <code>folha-dia15-escolhas.json</code>, sobre a conta da <code>folha-cronometro-v3</code> (12/12, 13h41: 31 slides, 21:15). Se a ordem dos slides mudar no Canva, a base do script precisa ser refeita.</p>
</body></html>"""


def main():
    esc = json.loads((AQUI / "folha-dia15-escolhas.json").read_text(encoding="utf-8"))
    r = montar(esc)
    out = AQUI / "folha-cronometro-dia15.html"
    out.write_text(html_folha(r), encoding="utf-8")
    print("total", mmss(r["total"]), "| pendente:", "; ".join(r["pendente"]) or "nada")
    if "--sem-pdf" not in sys.argv:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.goto(out.as_uri())
            pg.pdf(path=str(AQUI / "folha-cronometro-dia15.pdf"), format="A4", prefer_css_page_size=True)
            b.close()
        print("PDF gerado")


if __name__ == "__main__":
    main()
