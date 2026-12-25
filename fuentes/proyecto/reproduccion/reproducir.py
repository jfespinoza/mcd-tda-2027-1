"""Ejemplo didáctico mínimo para Python 3.12. No requiere bibliotecas externas."""
from collections import defaultdict
import csv
from html import escape
from itertools import combinations
from math import dist, isclose
from pathlib import Path
import tempfile

BASE = Path(__file__).resolve().parent
TOLERANCIA = 1e-6


def fusiones(points):
    labels = list(range(len(points)))
    edges = sorted((dist(points[i], points[j]), i, j)
                   for i, j in combinations(range(len(points)), 2))
    for length, i, j in edges:
        a, b = labels[i], labels[j]
        if a != b:
            labels = [a if k == b else k for k in labels]
            yield length


def main():
    samples = defaultdict(list)
    with (BASE / "puntos.csv").open(encoding="utf-8", newline="") as file:
        for r in csv.DictReader(file):
            samples[r["grupo"]].append((float(r["x"]), float(r["y"])))
    with (BASE / "referencia.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.reader(file))
    if set(samples) != {r[0] for r in rows[1:]}:
        raise ValueError("La lista de grupos no coincide.")
    table = [rows[0]]
    height = 86 + 105 * len(samples)
    figure = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="{height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<g font-family="sans-serif" font-size="17" fill="#102949">',
        '<text x="24" y="34">Muertes finitas en grado cero · distancia euclidiana</text>',
    ]
    for i, (name, *reference) in enumerate(rows[1:]):
        values = list(fusiones(samples[name]))
        for got, expected in zip(values, reference, strict=True):
            if not isclose(got, float(expected), rel_tol=0, abs_tol=TOLERANCIA):
                raise ValueError(f"{name} · calculado {got}, esperado {expected}")
        table.append([name, *values])
        y = 69 + 105 * i
        figure.append(f'<text x="24" y="{y+28}">{escape(name)}</text>')
        for j, value in enumerate(values):
            h, end = y + 25 * j, 169 + value * 145
            figure.append(f'<path d="M169 {h} H{end}" stroke="#2149d7" stroke-width="6"/>')
            figure.append(f'<text x="{end+12}" y="{h+5}">{value:g}</text>')
    figure.append("</g></svg>")
    output = Path(tempfile.mkdtemp(prefix="resultado-", dir=BASE))
    (output / "figura.svg").write_text("\n".join(figure), encoding="utf-8")
    with (output / "tabla.csv").open("w", encoding="utf-8", newline="") as file:
        csv.writer(file).writerows(table)
    print("Coincidencia dentro de la tolerancia. Revisa", output.name)


if __name__ == "__main__":
    main()
