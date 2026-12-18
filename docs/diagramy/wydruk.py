"""Uruchom w katalogu diagramów. A4 z zakładką do złożenia arkuszy."""
import math
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

import cdgen
import ucgen


def arkusze(path, svg, zoom):
    # 14 jednostek SVG daje 9 pt. Margines co najmniej 9 mm.
    import xml.etree.ElementTree as ET
    root = ET.fromstring(svg)
    w, h = (int(root.get(k)) for k in ("width", "height"))
    pw, ph = (595, 842) if h < 1250 else (842, 595)
    scale = 9 / 14
    cols, rows = [int((v - 52) / scale) for v in (pw, ph)]

    def offsets(length, span):
        if length <= span:
            return [(length - span) / 2]
        n = math.ceil((length - span) / (span - 125))
        return [i * (length - span) / n for i in range(n + 1)]

    root.set("width", f"{pw}pt")
    root.set("height", f"{ph}pt")
    root.set("viewBox", f"0 0 {pw} {ph}")
    group = ET.Element("g")
    group.extend(list(root)[1:])
    del root[1:]
    window = ET.SubElement(root, "svg", x="26", y="26", width=str(cols * scale),
                           height=str(rows * scale), overflow="hidden")
    window.append(group)
    label = ET.SubElement(root, "text", x="26", y="18", fill="#405766")
    label.set("font-size", "10")
    for row, y in enumerate(offsets(h, rows), 1):
        for col, x in enumerate(offsets(w, cols), 1):
            label.text = f"{Path(path).stem}    /    {row} · {col}"
            window.set("viewBox", f"{x} {y} {cols} {rows}")
            page = folder / f"{len(pages)}.pdf"
            subprocess.run(["rsvg-convert", "-f", "pdf", "-o", page],
                           input=ET.tostring(root), check=True)
            pages.append(page)


if __name__ == "__main__":
    pages = []
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        cdgen.render = ucgen.render = arkusze
        for script in sorted(Path(".").glob("*_?_*.py")):
            runpy.run_path(str(script))
        subprocess.run(["pdfunite", *pages, "diagramy-A4.pdf"], check=True)
