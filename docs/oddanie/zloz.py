"""Składa dokument do oddania z rozdziałów .md.

Uruchomienie: uv run --with markdown-it-py python docs/oddanie/zloz.py
"""
import re
import subprocess
from pathlib import Path

from markdown_it import MarkdownIt

TU = Path(__file__).resolve().parent
# Kolejne rozdziały dopisujemy po przejściu ich z użytkownikiem.
ROZDZIALY = ["01_analiza_i_usprawnienia.md"]

TYTUL = """<section class="tytul">
<div class="slot" style="top:30mm"></div><div class="slot" style="top:73mm"></div>
<div class="slot gap" style="top:116mm"></div><div class="slot go" style="top:119mm">Wolne? Biorę.</div>
<div class="slot" style="top:159mm"></div>
<h1>SlotIn</h1><p class="haslo">Żaden termin nie przepada.</p>
<p class="opis">Projekt systemu rezerwacji wizyt z usprawnieniami względem Booksy</p>
<dl><dt>Przedmiot</dt><dd>Inżynieria Oprogramowania</dd><dt>Uczelnia</dt><dd>WSEI, rok akademicki 2026/27</dd>
<dt>Autorzy</dt><dd>Kacper Adamczyk <span class="brak">[nr albumu]</span><br>Jakub Minorczyk <span class="brak">[nr albumu]</span></dd>
<dt>Prowadzący</dt><dd><span class="brak">[imię i nazwisko]</span></dd><dt>Data</dt><dd>styczeń 2027</dd></dl>
</section>"""


def rozdzial(plik):
    md = (TU.parent / plik).read_text()
    md = re.sub(r"<!-- repo -->.*?<!-- /repo -->", "", md, flags=re.S)
    md = re.sub(r"(?<![(<\"])(https://[^\s<>)]+)", r"<\1>", md)
    md = re.sub(r"^---$", "", md, flags=re.M)
    html = MarkdownIt("commonmark").enable("table").render(md)
    html = re.sub(r"<!-- rysunek: (\w+) -->", lambda m: (TU / f"{m[1]}.html").read_text(), html)
    html = html.replace("<blockquote>", '<blockquote class="wstep">', 1)
    html = re.sub(r"(<h2>Źródła</h2>.*)", r'<div class="zrodla">\1</div>', html, flags=re.S)
    html = re.sub(r"(?<=[\s(>])([aiouwzAIOUWZ]) ", r"\1&nbsp;", html)  # bez spójników na końcu wiersza
    html = re.sub(r"(\d) (zł|min|h|m|mies)\b", r"\1&nbsp;\2", html)
    # krótkich tabel nie dzielimy między strony
    html = re.sub(r"<table>.*?</table>", lambda m: m[0].replace("<table>", '<table class="krotka">') if m[0].count("<tr>") < 12 else m[0], html, flags=re.S)
    assert "<!-- " not in html and '.md"' not in html, f"{plik}: nierozwinięty znacznik albo link do .md"
    return f'<section class="rozdzial">{html}</section>'


html = TU / "projekt.html"
html.write_text(
    '<!doctype html><html lang="pl"><meta charset="utf-8"><title>SlotIn: projekt</title>'
    '<link rel="stylesheet" href="styl.css">' + TYTUL + "".join(map(rozdzial, ROZDZIALY)) + "</html>"
)
subprocess.run(
    ["chromium", "--headless", "--no-pdf-header-footer", f"--print-to-pdf={TU / 'SlotIn-projekt.pdf'}", html.as_uri()],
    check=True, capture_output=True,
)
