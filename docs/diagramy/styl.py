"""Paleta diagramów Zwolnione."""
INK = "#122c3b"
MUTED = "#405766"
ACCENT = "#006c70"
IMPROVED_FILL = "#d8d8d8"


def render(path, svg, scale=2):
    import subprocess
    subprocess.run(["rsvg-convert", "-z", str(scale), "-o", path],
                   input=svg.encode(), check=True)
