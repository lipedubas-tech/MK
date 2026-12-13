#!/usr/bin/env python3
"""Folha do cronômetro do dia 15/12 em versão PROVISÓRIA, "sem ensaio" (13/12, 19h41).

Para o Felipe ter uma folha pronta na segunda mesmo que os tempos do ensaio e as escolhas não
cheguem. Usa o mesmo cálculo de gerar-folha-dia15.py (importado, sem alterá-lo) e preenche só o
que estiver null no JSON com as escolhas mais seguras, já sugeridas nas folhas anteriores:
  - cesariana: jeito A (a fala já ensaiada; os jeitos B e C continuam como corte na hora);
  - cortes já feitos: nenhum (ficam todos como "se atrasar aqui");
  - acréscimos: nenhum;
  - termos: só o mínimo em amarelo da folha-termos-v3 (fluidoterapia, côndilos, parvovirose: ~24 s).
Não decide nada: o que o Felipe preencher no JSON vale por cima do padrão.

Saída: folha-cronometro-dia15-sem-ensaio.html e .pdf (uma página A4). Não mexe na folha do dia.
Uso: python3 gerar-folha-dia15-sem-ensaio.py [--sem-pdf]
"""
import json, sys, pathlib, importlib.util

AQUI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("folha15", AQUI / "gerar-folha-dia15.py")
f15 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(f15)

PADRAO = {
    "jeito_cesariana": "A",
    "cortes": [],
    "extras": [],
    "termos": ["fluidoterapia", "condilos", "parvovirose"],
}


def main():
    esc = json.loads((AQUI / "folha-dia15-escolhas.json").read_text(encoding="utf-8"))
    usados = []
    for k, v in PADRAO.items():
        if esc.get(k) is None:
            esc[k] = v
            usados.append(k)
    r = f15.montar(esc)
    falta = [p for p in r["pendente"]]  # sobra só o que é dado (ensaio, tempo máximo)
    r["pendente"] = []  # o aviso de rascunho é trocado pelo aviso de provisória abaixo
    pagina = f15.html_folha(r)
    nomes = {"jeito_cesariana": "cesariana no jeito A", "cortes": "nenhum corte feito antes",
             "extras": "nenhum acréscimo", "termos": "só os 3 termos do mínimo"}
    aviso = ('<div class="aviso"><b>PROVISÓRIA: use só se o ensaio e as escolhas não chegarem.</b> '
             "Padrão seguro no lugar do que você não escolheu: "
             + ("; ".join(nomes[u] for u in usados) or "nada (todas as escolhas são suas)")
             + ". Ainda sem: " + ("; ".join(falta) or "nada")
             + ". Os tempos são os da conta, não do seu ritmo; tudo da lista de corte continua na última coluna.</div>")
    pagina = pagina.replace('<table>', aviso + '\n<table>', 1)
    pagina = pagina.replace("<b>O que ficou decidido</b>", "<b>Padrão desta folha (não é escolha sua)</b>")
    pagina = pagina.replace("A cópia limpa, com as escolhas feitas depois dos ensaios.",
                            "A cópia de reserva, para o caso de os tempos do ensaio e as escolhas não chegarem até segunda.")
    pagina = pagina.replace("<title>Folha do cronômetro: dia 15/12</title>",
                            "<title>Folha do cronômetro: dia 15/12 (provisória, sem ensaio)</title>")
    pagina = pagina.replace("Gerada por <code>ensaio/gerar-folha-dia15.py</code>",
                            "Gerada por <code>ensaio/gerar-folha-dia15-sem-ensaio.py</code> (padrões) sobre <code>gerar-folha-dia15.py</code>")
    out = AQUI / "folha-cronometro-dia15-sem-ensaio.html"
    out.write_text(pagina, encoding="utf-8")
    print("total", f15.mmss(r["total"]), "| padrões:", ", ".join(usados) or "nenhum", "| ainda sem:", "; ".join(falta) or "nada")
    if "--sem-pdf" not in sys.argv:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.goto(out.as_uri())
            pg.pdf(path=str(AQUI / "folha-cronometro-dia15-sem-ensaio.pdf"), format="A4", prefer_css_page_size=True)
            b.close()
        print("PDF gerado")


if __name__ == "__main__":
    main()
