#!/usr/bin/env python3
"""FIG-D — Cuánto se pierde mirando menos cuadros por segundo (resultados finales).

Qué muestra: para cuatro ritmos —todos los cuadros del video, uno de cada 7, uno de
cada 15 y uno de cada 26—, el F1 de las alertas por escena y por sujeto (izquierda), y
cuánto suma seguir a cada persona, con su intervalo de confianza (derecha). La lectura
que la figura existe para fijar: **seguir a cada persona suma en los cuatro ritmos,
pero la ventaja es firme sólo en dos**.

Fuentes, leídas de la evidencia publicada —nunca transcriptas—:
  · F1: `metricas.f1_micro` del `resultado.json` de ALR-01, ALR-02 y DEN-01 a DEN-06.
  · Ventaja e intervalo: `bootstrap.json` de DEN-07 (bootstrap pareado por clip).
El script falla si el ritmo que declara una prueba no es el de su fila, o si la ventaja
publicada no es la resta de los dos F1.

La versión con los datos de la etapa de desarrollo es `fig_b_calidad_vs_densidad.py`.

Uso:
    python3 fig_d_f1_segun_cuadros.py  (requiere matplotlib y PyYAML; ver README del directorio)
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from estilo import ANCHO_IN, coma, con_signo, generar  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

# Repo hermano `e-ovrt_experimental-setup` clonado al lado por defecto; EOVRT_RESULTS
# sobrescribe la ubicación de su carpeta `results/` (ver README del directorio).
_DEFAULT_RESULTS = Path(__file__).resolve().parents[4] / "e-ovrt_experimental-setup" / "results"
RESULTS = Path(os.environ.get("EOVRT_RESULTS", str(_DEFAULT_RESULTS)))
PRUEBAS = RESULTS / "gen2"
SALIDA = Path(__file__).resolve().parents[1] / "fig-d-f1-segun-cuadros"

# (rótulo, descripción, uno de cada N cuadros, prueba por escena, prueba por sujeto, clave en DEN-07)
FILAS = [
    ("30 por segundo", "todos los cuadros", 1, "ALR-01", "ALR-02", "G1−T1"),
    ("unos 4 por segundo", "uno de cada 7", 7, "DEN-01", "DEN-02", "R2−R1"),
    ("2 por segundo", "uno de cada 15", 15, "DEN-03", "DEN-04", "R4−R3"),
    ("cerca de 1 por segundo", "uno de cada 26", 26, "DEN-05", "DEN-06", "R6−R5"),
]


def leer_f1(prueba: str, cada: int) -> float:
    carpeta = PRUEBAS / prueba
    config = yaml.safe_load((carpeta / "prueba.yaml").read_text(encoding="utf-8")).get("config") or {}
    declarado = int(config.get("stride", 1))
    if declarado != cada:
        raise SystemExit(f"FIG-D: {prueba} declara uno de cada {declarado} cuadros y su fila dice {cada}.")
    return float(json.loads((carpeta / "resultado.json").read_text(encoding="utf-8"))["metricas"]["f1_micro"])


def leer_y_verificar() -> list[dict]:
    ventajas = json.loads((PRUEBAS / "DEN-07" / "evals" / "bootstrap.json").read_text(encoding="utf-8"))["bootstrap"]
    datos = []
    for rotulo, _, cada, escena, sujeto, clave in FILAS:
        f1_escena, f1_sujeto = leer_f1(escena, cada), leer_f1(sujeto, cada)
        ventaja = ventajas[clave]
        if abs((f1_sujeto - f1_escena) - ventaja["obs"]) > 1e-4:
            raise SystemExit(f"FIG-D: a {rotulo}, DEN-07 publica {ventaja['obs']:.4f} y la resta da "
                             f"{f1_sujeto - f1_escena:.4f}. La figura no puede contradecir la fuente.")
        datos.append({
            "escena": f1_escena, "sujeto": f1_sujeto, "ventaja": ventaja["obs"],
            "inferior": ventaja["ic95"][0], "superior": ventaja["ic95"][1], "firme": bool(ventaja["excluye_0"]),
        })
    return datos


DATOS: list[dict] = []


def dibujar(t, tema):
    fig = plt.figure(figsize=(ANCHO_IN, 4.5))
    y_filas = [4, 3, 2, 1]
    ylim = (0.45, 4.65)
    abajo, alto = 0.15, 0.69

    # --- Rótulos de fila ---
    for y, (rotulo, desc, *_rest) in zip(y_filas, FILAS):
        yf = abajo + (y - ylim[0]) / (ylim[1] - ylim[0]) * alto
        fig.text(0.0, yf + 0.025, rotulo, fontsize=12, fontweight="bold", color=t["tinta"], va="center")
        fig.text(0.0, yf - 0.035, desc, fontsize=10, color=t["tinta_2"], va="center")

    # --- Panel izquierdo: escena y sujeto unidos por su diferencia ---
    ax = fig.add_axes([0.235, abajo, 0.42, alto])
    ax.set_xlim(0.55, 1.00)
    ax.set_ylim(*ylim)
    ax.set_xticks([0.6, 0.7, 0.8, 0.9, 1.0])
    ax.set_xticklabels(["0,6", "0,7", "0,8", "0,9", "1,0"])
    ax.set_yticks([])
    ax.grid(axis="x", color=t["grilla"], linewidth=1.0)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.spines["bottom"].set_color(t["grilla"])
    ax.tick_params(axis="x", length=0, pad=6)
    for y, d in zip(y_filas, DATOS):
        ax.plot([d["escena"], d["sujeto"]], [y, y], color=t["tinta_3"], linewidth=2.6, solid_capstyle="round", zorder=2)
        ax.plot(d["escena"], y, "o", markersize=11, color=t["escena"], markeredgecolor=t["fondo"],
                markeredgewidth=2.0, zorder=3)
        ax.plot(d["sujeto"], y, "s", markersize=10, color=t["sujeto"], markeredgecolor=t["fondo"],
                markeredgewidth=2.0, zorder=3)
    # Valores sólo en la primera y la última fila: el resto está en la tabla de resultados.
    # El recuadro del color de la página evita que la grilla cruce el número.
    recuadro = {"facecolor": t["fondo"], "edgecolor": "none", "pad": 1.2}
    for y, d in ((y_filas[0], DATOS[0]), (y_filas[-1], DATOS[-1])):
        ax.text(d["escena"] - 0.013, y, coma(d["escena"]), ha="right", va="center", fontsize=10,
                color=t["tinta_2"], bbox=recuadro)
        ax.text(d["sujeto"] + 0.013, y, coma(d["sujeto"]), ha="left", va="center", fontsize=10,
                color=t["tinta_2"], bbox=recuadro)
    ax.text(0.0, 1.11, "F1 de las alertas", transform=ax.transAxes, fontsize=11, fontweight="bold",
            color=t["tinta"], va="center")
    ax.legend(
        handles=[
            Line2D([], [], marker="o", linestyle="none", markersize=9, color=t["escena"], label="por escena"),
            Line2D([], [], marker="s", linestyle="none", markersize=8.5, color=t["sujeto"], label="por sujeto"),
        ],
        loc="center left", bbox_to_anchor=(0.40, 1.11), ncol=2, fontsize=10, labelcolor=t["tinta_2"],
        handletextpad=0.3, columnspacing=1.2, borderaxespad=0,
    )

    # --- Panel derecho: la ventaja y su intervalo; la línea del cero es la lectura ---
    bx = fig.add_axes([0.70, abajo, 0.135, alto])
    bx.set_xlim(-0.06, 0.26)
    bx.set_ylim(*ylim)
    bx.set_xticks([0.0, 0.1, 0.2])
    bx.set_xticklabels(["0", "0,1", "0,2"])
    bx.set_yticks([])
    for lado in ("top", "right", "left"):
        bx.spines[lado].set_visible(False)
    bx.spines["bottom"].set_color(t["grilla"])
    bx.tick_params(axis="x", length=0, pad=6)
    bx.axvline(0.0, color=t["tinta_2"], linewidth=1.3, zorder=1)
    for y, d in zip(y_filas, DATOS):
        # Rombo lleno: el intervalo no toca el cero. Rombo vacío: lo toca.
        bx.plot([d["inferior"], d["superior"]], [y, y], color=t["sujeto"], linewidth=2.6,
                solid_capstyle="round", zorder=2)
        bx.plot(d["ventaja"], y, "D", markersize=8, color=t["sujeto"] if d["firme"] else t["fondo"],
                markeredgecolor=t["fondo"] if d["firme"] else t["sujeto"],
                markeredgewidth=1.8 if d["firme"] else 2.0, zorder=3)
        bx.text(1.07, y + 0.13, con_signo(d["ventaja"]), transform=bx.get_yaxis_transform(), fontsize=11,
                fontweight="bold", color=t["tinta"], va="center", ha="left")
        bx.text(1.07, y - 0.2, f"[{con_signo(d['inferior'])}; {con_signo(d['superior'])}]",
                transform=bx.get_yaxis_transform(), fontsize=9.5, color=t["tinta_2"], va="center", ha="left")
    bx.text(0.0, 1.11, "cuánto suma seguir a cada persona", transform=bx.transAxes, fontsize=11,
            fontweight="bold", color=t["tinta"], va="center")
    bx.legend(
        handles=[
            Line2D([], [], marker="D", linestyle="none", markersize=7.5, color=t["sujeto"], label="firme"),
            Line2D([], [], marker="D", linestyle="none", markersize=7, markerfacecolor="none",
                   markeredgecolor=t["sujeto"], markeredgewidth=1.8, label="no es firme: su intervalo toca el cero"),
        ],
        loc="center left", bbox_to_anchor=(-0.42, -0.165), ncol=2, fontsize=9.5, labelcolor=t["tinta_2"],
        handletextpad=0.3, columnspacing=1.2, borderaxespad=0,
    )
    return fig


if __name__ == "__main__":
    DATOS.extend(leer_y_verificar())
    for (rotulo, *_rest), d in zip(FILAS, DATOS):
        print(f"{rotulo}: escena {d['escena']:.3f} · sujeto {d['sujeto']:.3f} · ventaja {d['ventaja']:+.3f} "
              f"[{d['inferior']:+.3f}; {d['superior']:+.3f}] {'firme' if d['firme'] else 'no firme'}")
    print("leído de results/gen2/ y verificado contra DEN-07")
    raise SystemExit(generar(dibujar, SALIDA))
