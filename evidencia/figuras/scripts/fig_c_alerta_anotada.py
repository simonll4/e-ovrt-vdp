#!/usr/bin/env python3
"""FIG-C — Fotograma con la alerta confirmada, con llamadas (Figura 4.6 del informe).

Parte del fotograma que dibujó el renderizador de `defensa/` de
`e-ovrt_experimental-setup` sobre el clip `a_p1_c04` del rodaje propio
(`fig-c-alerta-confirmada-completa.png`, que no se modifica). De ahí toma la imagen con
las cajas y el aviso, y abajo dibuja la línea de tiempo del episodio, a escala, en lugar
de la barra que trae el video. La explicación de cada llamada va en el pie de figura del
markdown:

  1. el aviso de la alerta confirmada (CR-01, severidad alta, t = 7,3 s);
  2. la persona: la condición se evalúa sobre ella;
  3. el casco sobre la mesa: está en cuadro pero no asociado al sujeto, y no
     suprime la condición;
  4. la espera: de la primera evidencia a la ALERTA.

Los tiempos son los cambios de estado que registró el plano de control para ese clip en la
prueba ALR-01. Si el repositorio de resultados está al lado, el script los compara con su
evaluación publicada y falla si no coinciden.

Salen la versión con llamadas, clara y oscura, y la versión sin llamadas.

Uso:
    python3 fig_c_alerta_anotada.py  (requiere matplotlib; ver README del directorio)
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from estilo import TEMAS, aplicar_estilo, caja, coma, franjas, insignia  # noqa: E402
import matplotlib.image as mpimg  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.patheffects as pe  # noqa: E402
from matplotlib.patches import FancyArrowPatch  # noqa: E402

FIGURAS = Path(__file__).resolve().parents[1]
ENTRADA = FIGURAS / "fig-c-alerta-confirmada-completa.png"
BASE = FIGURAS / "fig-c-alerta-confirmada.png"

_DEFAULT_RESULTS = Path(__file__).resolve().parents[4] / "e-ovrt_experimental-setup" / "results"
RESULTS = Path(os.environ.get("EOVRT_RESULTS", str(_DEFAULT_RESULTS)))
EVALUACION = RESULTS / "gen2" / "ALR-01" / "evals" / "eval_a_p1_c04.json"

# Segundos del video.
FALTA, ALERTA, RESUELTA, FIN = 3.3, 7.3, 28.7, 30.7
CUADRO = 8.5

# El fotograma sin el título de arriba ni la barra de abajo.
ARRIBA, ABAJO = 79, 997
ALTO_PANEL = 262
MARGEN = 44

# (número, posición de la insignia, punto señalado) en píxeles de la foto recortada.
LLAMADAS = [
    (1, (680, 46), (604, 46)),
    (2, (965, 150), (1225, 150)),
    (3, (1640, 250), (1372, 330)),
]


def verificar_tiempos() -> str:
    if not EVALUACION.exists():
        return "sin comparar: no está e-ovrt_experimental-setup al lado"
    datos = json.loads(EVALUACION.read_text(encoding="utf-8"))
    espera = (datos["avg_latency_ms_from_episode_start"] - datos["avg_ttfd_ms"]) / 1000
    if abs(espera - (ALERTA - FALTA)) > 0.05 or abs(datos["observed_duration_ms"] / 1000 - FIN) > 0.05:
        raise SystemExit(f"FIG-C: ALR-01 da una espera de {espera:.3f} s y un video de "
                         f"{datos['observed_duration_ms'] / 1000:.3f} s; la figura dice otra cosa.")
    return "tiempos comparados con ALR-01"


def linea_de_tiempo(ax, t, ancho: int, y0: int, *, con_llamadas: bool) -> None:
    """El episodio a escala: 0 a FIN segundos, de margen a margen."""
    def x(segundo: float) -> float:
        return MARGEN + segundo / FIN * (ancho - 2 * MARGEN)

    eje, medio_alto = y0 + 132, 32
    arriba, abajo = eje - medio_alto, eje + medio_alto

    ax.plot([x(0), x(FALTA)], [eje, eje], color=t["tinta_3"], linewidth=3.4, solid_capstyle="round", zorder=2)
    ax.plot([x(RESUELTA), x(FIN)], [eje, eje], color=t["tinta_3"], linewidth=3.4, solid_capstyle="round", zorder=2)
    caja(ax, x(FALTA), arriba, x(ALERTA) - x(FALTA), 2 * medio_alto, relleno=t["escena_suave"], borde=t["escena"],
         grosor=2.6, radio=7)
    caja(ax, x(ALERTA), arriba, x(RESUELTA) - x(ALERTA), 2 * medio_alto, relleno=t["sujeto_suave"],
         borde=t["sujeto"], grosor=2.6, radio=7)
    franjas(ax, x(ALERTA) - 9, arriba - 10, 18, 2 * medio_alto + 20, color=t["sujeto"], fondo=t["fondo"],
            paso=16, z=4)

    ax.text((x(FALTA) + x(ALERTA)) / 2, eje, "espera", ha="center", va="center", fontsize=23, color=t["tinta"], zorder=5)
    ax.text((x(CUADRO) + x(RESUELTA)) / 2, eje, "sigue la alerta: no se vuelve a avisar", ha="center", va="center",
            fontsize=23, color=t["tinta"], zorder=5)

    for segundo, nombre, fuerte in ((FALTA, "falta el casco", False), (ALERTA, "ALERTA", True), (RESUELTA, "resuelta", False)):
        ax.text(x(segundo), arriba - 56, nombre, ha="center", va="center", fontsize=23,
                fontweight="bold" if fuerte else "normal", color=t["tinta"], zorder=5)
        ax.text(x(segundo), arriba - 25, f"{coma(segundo, 1)} s", ha="center", va="center", fontsize=20,
                color=t["tinta_2"], zorder=5)

    # La espera, medida debajo de su tramo.
    y_cota = abajo + 28
    ax.add_patch(FancyArrowPatch((x(FALTA), y_cota), (x(ALERTA), y_cota), arrowstyle="<|-|>", mutation_scale=20,
                                 linewidth=2.2, color=t["tinta_2"], shrinkA=0, shrinkB=0, zorder=4))
    ax.text((x(FALTA) + x(ALERTA)) / 2, y_cota + 34, f"{coma(ALERTA - FALTA, 0)} segundos", ha="center", va="center",
            fontsize=23, fontweight="bold", color=t["tinta"], zorder=5)
    if con_llamadas:
        insignia(ax, x(FALTA) - 48, y_cota + 16, 4, TEMAS["claro"], radio=26, color=TEMAS["claro"]["sujeto"], tam=26)

    # El momento de la foto.
    ax.plot([x(CUADRO), x(CUADRO)], [arriba, y_cota], color=t["tinta"], linewidth=3.4, solid_capstyle="round", zorder=6)
    ax.plot(x(CUADRO), eje, "o", markersize=13, color=t["tinta"], markeredgecolor=t["fondo"], markeredgewidth=2.4, zorder=7)
    ax.text(x(CUADRO) + 16, y_cota, f"esta imagen, {coma(CUADRO, 1)} s", ha="left", va="center", fontsize=20,
            color=t["tinta_2"], zorder=5)
    ax.text(x(FIN), y_cota, f"el video dura {coma(FIN, 1)} s", ha="right", va="center", fontsize=20, color=t["tinta_2"],
            zorder=5)


def dibujar(salida: Path, tema: str, *, con_llamadas: bool) -> None:
    t = TEMAS[tema]
    aplicar_estilo(t)
    foto = mpimg.imread(ENTRADA)[ARRIBA:ABAJO]
    alto_foto, ancho = foto.shape[:2]
    alto = alto_foto + ALTO_PANEL
    fig = plt.figure(figsize=(ancho / 100, alto / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(foto, extent=(0, ancho, alto_foto, 0), interpolation="none")
    ax.set_xlim(0, ancho)
    ax.set_ylim(alto, 0)
    ax.axis("off")
    if con_llamadas:
        contorno = [pe.Stroke(linewidth=6.5, foreground="#1f2328"), pe.Normal()]
        for numero, (bx, by), (px, py) in LLAMADAS:
            ax.plot([bx, px], [by, py], color="#ffffff", linewidth=3.2, solid_capstyle="round", zorder=5,
                    path_effects=contorno)
            ax.plot(px, py, "o", markersize=9, color="#ffffff", markeredgecolor="#1f2328", markeredgewidth=2.2, zorder=6)
            insignia(ax, bx, by, numero, TEMAS["claro"], radio=26, color=TEMAS["claro"]["sujeto"], tam=26)
    linea_de_tiempo(ax, t, ancho, alto_foto, con_llamadas=con_llamadas)
    fig.savefig(salida, dpi=100, facecolor=t["fondo"])
    plt.close(fig)
    print(f"escrito: {salida}")


def main() -> int:
    print(verificar_tiempos())
    dibujar(BASE, "claro", con_llamadas=False)
    dibujar(BASE.with_name(BASE.stem + "-anotada.png"), "claro", con_llamadas=True)
    dibujar(BASE.with_name(BASE.stem + "-anotada-oscuro.png"), "oscuro", con_llamadas=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
