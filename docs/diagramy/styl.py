"""Paleta diagramów SlotIn."""
INK = "#06261b"
MUTED = "#4a6158"
ACCENT = "#00704a"
IMPROVED_FILL = "#bfe3d0"


def render(path, svg, scale=2):
    import subprocess
    subprocess.run(["rsvg-convert", "-z", str(scale), "-o", path],
                   input=svg.encode(), check=True)
