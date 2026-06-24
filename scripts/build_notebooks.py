#!/usr/bin/env python3
"""Genera los notebooks del curso a partir de especificaciones compactas.

Fuente única de verdad para los notebooks de `content/`. Cada modulo se define
como una lista de celdas; las celdas de ejercicio llevan version de enunciado y
version de solucion, de modo que se generan dos notebooks: el del modulo y su
correspondiente en `content/soluciones/`.

Uso:
    python scripts/build_notebooks.py
"""
from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
SOLUCIONES = os.path.join(CONTENT, "soluciones")

KERNELSPEC = {
    "metadata": {
        "kernelspec": {
            "display_name": "Python (Pyodide)",
            "language": "python",
            "name": "python",
        },
        "language_info": {"name": "python"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}


# --- Helpers para construir celdas -----------------------------------------

def md(text):
    """Celda markdown (identica en enunciado y solucion)."""
    return ("md", text)


def code(src):
    """Celda de codigo identica en enunciado y solucion."""
    return ("code", src)


def ex(enunciado, solucion):
    """Celda de codigo que difiere: enunciado vs solucion."""
    return ("ex", enunciado, solucion)


def _cell(cell_type, source):
    src = source if source.endswith("\n") else source
    lines = src.splitlines(keepends=True)
    cell = {"cell_type": cell_type, "metadata": {}, "source": lines}
    if cell_type == "code":
        cell["execution_count"] = None
        cell["outputs"] = []
    return cell


def _build(cells, solution):
    out = []
    for c in cells:
        if c[0] == "md":
            out.append(_cell("markdown", c[1]))
        elif c[0] == "code":
            out.append(_cell("code", c[1]))
        elif c[0] == "ex":
            out.append(_cell("code", c[2] if solution else c[1]))
    nb = {"cells": out}
    nb.update(KERNELSPEC)
    return nb


def write_module(filename, cells):
    """Escribe content/<filename> y soluciones/<filename>."""
    os.makedirs(CONTENT, exist_ok=True)
    os.makedirs(SOLUCIONES, exist_ok=True)
    with open(os.path.join(CONTENT, filename), "w", encoding="utf-8") as f:
        json.dump(_build(cells, solution=False), f, ensure_ascii=False, indent=1)
    with open(os.path.join(SOLUCIONES, filename), "w", encoding="utf-8") as f:
        json.dump(_build(cells, solution=True), f, ensure_ascii=False, indent=1)
    print(f"  {filename}")


# ===========================================================================
#  MODULOS
# ===========================================================================
from modulos_a import MODULOS as MODULOS_A  # noqa: E402
from modulos_b import MODULOS as MODULOS_B  # noqa: E402

ALL = {}
ALL.update(MODULOS_A)
ALL.update(MODULOS_B)


def main():
    print("Generando notebooks:")
    for filename, cells in ALL.items():
        write_module(filename, cells)
    print(f"Listo: {len(ALL)} modulos (+ soluciones).")


if __name__ == "__main__":
    main()
