"""Składa dokument do oddania z rozdziałów .md.

Uruchomienie: uv run --with markdown-it-py python docs/oddanie/zloz.py
"""
import re
import subprocess
import zipfile
from pathlib import Path

from markdown_it import MarkdownIt

TU = Path(__file__).resolve().parent
# Kolejne rozdziały dopisujemy po przejściu ich z użytkownikiem.
ROZDZIALY = ["01_analiza_i_usprawnienia.md", "02_wymagania.md", "03_przypadki_uzycia_i_aktywnosc.md",
             "04_diagram_klas.md", "05_harmonogram_i_ryzyka.md",
             "06_wzorce_i_testy.md"]

ZRODLA = []

TYTUL = """<section class="tytul">
<div class="slot" style="top:30mm"></div><div class="slot" style="top:73mm"></div>
<div class="slot gap" style="top:116mm"></div><div class="slot go" style="top:119mm">Wolne? Biorę.</div>
<div class="slot" style="top:159mm"></div>
<h1>SlotIn</h1><p class="haslo">Żaden termin nie przepada.</p>
<p class="opis">Projekt systemu rezerwacji wizyt z usprawnieniami względem Booksy</p>
<dl><dt>Przedmiot</dt><dd>Inżynieria Oprogramowania</dd><dt>Uczelnia</dt><dd>WSEI, rok akademicki 2026/27</dd>
<dt>Autorzy</dt><dd>Kacper Adamczyk <span class="brak">[nr albumu]</span><br>Jakub Minorczyk <span class="brak">[nr albumu]</span></dd>
<dt>Data</dt><dd>styczeń 2027</dd></dl>
</section>"""


def wymaganie(m):
    """Układa WF zwarcie: metryka w jednym wierszu, scenariusze obok siebie."""
    h = m[0]
    h = re.sub(r"<p>(<strong>(?:Aktor|Usprawnienie):</strong>.*?)</p>\s*", r'<span class="meta">\1</span> ', h)
    h = re.sub(r"<p><strong>Opis:</strong> (.)", lambda o: "<p>" + o[1].upper(), h)
    h = re.sub(
        r"<p><strong>Scenariusz podstawowy:</strong></p>(.*?</ol>)\s*<p><strong>Scenariusze alternatywne:</strong></p>(.*?</ul>)",
        r'<div class="scen"><div><b>Scenariusz podstawowy</b>\1</div><div><b>Scenariusze alternatywne</b>\2</div></div>', h, flags=re.S)
    h = re.sub(r"<p><strong>Warunki poprawności:</strong>", '<p class="reguly">Reguły:', h)
    h = re.sub(r"^(<h3>.*?</h3>.*?<p>.*?</p>)", r'<div class="glowa">\1</div>', h, flags=re.S)
    dlugi = len(re.sub(r"<[^>]+>", "", h)) > 1300  # tylko długie wymagania dzielimy między strony
    return f'<section class="wf{" dlugi" if dlugi else ""}">{h}</section>'


def rozdzial(plik):
    md = (TU.parent / plik).read_text()
    md = re.sub(r"<!-- repo -->.*?<!-- /repo -->", "", md, flags=re.S)
    md = re.sub(r"(?<![(<\"])(https://[^\s<>)]+)", r"<\1>", md)
    md = re.sub(r"^---$", "", md, flags=re.M)
    html = MarkdownIt("commonmark").enable("table").render(md)
    html = re.sub(r"<!-- rysunek: (\w+) -->", lambda m: (TU / f"{m[1]}.html").read_text(), html)
    html = html.replace("<blockquote>", '<blockquote class="wstep">', 1)
    html = re.sub(
        r'<p><img src="(diagramy/(\w+)\.png)" alt="([^"]*)" /></p>',
        r'<figure class="diagram \2"><img src="../\1" alt=""><figcaption>\3</figcaption></figure>', html)
    # źródła wszystkich rozdziałów trafiają na wspólny koniec dokumentu
    html, _, zrodla = html.partition("<h2>Źródła</h2>")
    ZRODLA.append(zrodla)
    html = re.sub(r"(?<=[\s(>])([aiouwzAIOUWZ]) ", r"\1&nbsp;", html)  # bez spójników na końcu wiersza
    html = re.sub(r"(\d) (zł|min|h|m|mies)\b", r"\1&nbsp;\2", html)
    html = re.sub(r"<h3>WF-.*?(?=<h[23]>)", wymaganie, html, flags=re.S)
    html = re.sub(r"\b((?:WF|RB|NF|UC|R)-\d\d)\b(?![^<]*>)", r'<span class="id">\1</span>', html)
    # krótkich tabel nie dzielimy między strony
    html = re.sub(r"<table>.*?</table>", lambda m: m[0].replace("<table>", '<table class="krotka">') if m[0].count("<tr>") < 12 else m[0], html, flags=re.S)
    assert "<!-- " not in html and '.md"' not in html, f"{plik}: nierozwinięty znacznik albo link do .md"
    return f'<section class="rozdzial">{html}</section>'


html = TU / "projekt.html"
pdf = TU / "SlotIn-projekt.pdf"
tresc = "".join(map(rozdzial, ROZDZIALY)) + f'<section class="rozdzial zrodla"><h1>Źródła</h1>{"".join(ZRODLA)}</section>'
NAGLOWKI = []


def kotwica(m):
    NAGLOWKI.append((m[1], m[2]))
    return f'<{m[1]} id="n{len(NAGLOWKI)}">{m[2]}</{m[1]}>'


tresc = re.sub(r"<(h[12])>(.*?)</h[12]>", kotwica, tresc)


def spis(strony):
    poz = "".join(f'<li class="{t}"><a href="#n{i}"><span>{n}</span><i></i><b>{s}</b></a></li>'
                  for i, ((t, n), s) in enumerate(zip(NAGLOWKI, strony), 1))
    return f'<section class="rozdzial spis"><h1>Spis treści</h1><ol>{poz}</ol></section>'


def drukuj(strony):
    html.write_text('<!doctype html><html lang="pl"><meta charset="utf-8"><title>SlotIn: projekt</title>'
                    '<link rel="stylesheet" href="styl.css">' + TYTUL + spis(strony) + tresc + "</html>")
    subprocess.run(["chromium", "--headless", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", html.as_uri()],
                   check=True, capture_output=True)


def numery_stron():
    """Szuka nagłówków po kolei w tekście PDF-a, zaczynając za spisem treści."""
    norm = lambda t: re.sub(r"\s|&nbsp;|<[^>]+>", "", t)
    strony = [norm(t) for t in subprocess.run(["pdftotext", str(pdf), "-"], check=True, capture_output=True,
                                              text=True).stdout.split("\f")]
    wynik, nr, od = [], 2, 0
    for _, n in NAGLOWKI:
        while (gdzie := strony[nr].find(norm(n), od)) < 0:
            nr, od = nr + 1, 0
        od = gdzie + len(norm(n))
        wynik.append(nr + 1)
    return wynik


drukuj(["00"] * len(NAGLOWKI))
numery = numery_stron()
drukuj(numery)
assert numery_stron() == numery, "spis treści przesunął strony"

# Paczka do wysłania: dokument i komplet diagramów, także tych, których nie ma w PDF-ie.
with zipfile.ZipFile(TU / "SlotIn-projekt.zip", "w", zipfile.ZIP_DEFLATED) as paczka:
    paczka.write(TU / "SlotIn-projekt.pdf", "SlotIn-projekt.pdf")
    for wzor, folder in [("uc_*.png", "rozdzial-3"), ("ad_*.png", "rozdzial-3"),
                         ("cd_*.png", "rozdzial-4"), ("c4_*.png", "rozdzial-4"),
                         ("gantt.png", "rozdzial-5"),
                         ("wzorzec_observer.png", "rozdzial-6"), ("piramida_testow.png", "rozdzial-6")]:
        for png in sorted((TU.parent / "diagramy").glob(wzor)):
            paczka.write(png, f"diagramy/{folder}/{png.name}")
