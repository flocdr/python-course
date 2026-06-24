#!/usr/bin/env python3
"""Genera content/datos/pinguinos.csv (version simplificada, sintetica).

Datos inspirados en el conjunto Palmer Penguins: valores medios realistas por
especie con algo de dispersion aleatoria. Suficiente para una clasificacion
didactica. Reproducible (semilla fija).
"""
import csv
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "content", "datos", "pinguinos.csv")

random.seed(42)

# especie: (long_pico, prof_pico, long_aleta, masa)  -> (media, desv)
ESPECIES = {
    "Adelia": {
        "isla": ["Torgersen", "Biscoe", "Dream"],
        "longitud_pico_mm": (38.8, 2.7),
        "profundidad_pico_mm": (18.3, 1.2),
        "longitud_aleta_mm": (190, 6.5),
        "masa_g": (3700, 460),
    },
    "Barbijo": {
        "isla": ["Dream"],
        "longitud_pico_mm": (48.8, 3.3),
        "profundidad_pico_mm": (18.4, 1.1),
        "longitud_aleta_mm": (196, 7.1),
        "masa_g": (3733, 384),
    },
    "Papua": {  # Gentoo
        "isla": ["Biscoe"],
        "longitud_pico_mm": (47.5, 3.1),
        "profundidad_pico_mm": (15.0, 1.0),
        "longitud_aleta_mm": (217, 6.5),
        "masa_g": (5076, 504),
    },
}

N_POR_ESPECIE = 60


def muestra(media, desv, decimales=1):
    return round(random.gauss(media, desv), decimales)


def main():
    filas = []
    for especie, p in ESPECIES.items():
        for _ in range(N_POR_ESPECIE):
            filas.append(
                {
                    "especie": especie,
                    "isla": random.choice(p["isla"]),
                    "longitud_pico_mm": muestra(*p["longitud_pico_mm"]),
                    "profundidad_pico_mm": muestra(*p["profundidad_pico_mm"]),
                    "longitud_aleta_mm": int(muestra(*p["longitud_aleta_mm"], 0)),
                    "masa_g": int(muestra(*p["masa_g"], 0)),
                    "sexo": random.choice(["macho", "hembra"]),
                }
            )
    random.shuffle(filas)
    campos = [
        "especie",
        "isla",
        "longitud_pico_mm",
        "profundidad_pico_mm",
        "longitud_aleta_mm",
        "masa_g",
        "sexo",
    ]
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)
    print(f"Escrito {OUT} ({len(filas)} filas)")


if __name__ == "__main__":
    main()
