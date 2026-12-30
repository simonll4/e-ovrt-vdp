# Las pruebas de código de los cinco repositorios

Cada repositorio trae pruebas automáticas: programas cortos que comprueban que el código hace lo que
tiene que hacer. **Comprueban el software, no los resultados**: qué tan bien detecta la plataforma está en
[resultados](../resultados/README.md).

## La última vez que se corrieron

El **25 de diciembre de 2026**, sobre la rama `main` con los cambios de ese día en documentación y pruebas, en la
PC de desarrollo. Se copia la última línea de cada una, tal como salió.

| Repositorio o módulo | Comando | Resultado |
|---|---|---|
| e-ovrt_datasets | `python3 -m pytest datasets/tests/ -q` | `449 passed` |
| e-ovrt-vdp-media-plane | `.venv/bin/python -m pytest -q` | `675 passed, 5 skipped` |
| e-ovrt_control-plane | `.venv/bin/python -m pytest -q` | `364 passed` |
| e-ovrt-vdp-alert-distribution | `.venv/bin/python -m pytest -q` | `133 passed, 1 deselected` |
| e-ovrt-vdp-experimental-setup · experimentos y resultados | `.venv/bin/python -m pytest tests/ -q` | `199 passed` |
| e-ovrt-vdp-experimental-setup · ajuste fino | `.venv/bin/python -m pytest finetuning/tests/ -q` | `46 passed` |
| e-ovrt-vdp-experimental-setup · consola, servidor | `cd webconsole/backend && ../../.venv/bin/python -m pytest -q` | `1253 passed` |
| e-ovrt-vdp-experimental-setup · consola, pantallas | `cd webconsole/frontend && npm test` | `Test Files 100 passed (100)` · `Tests 758 passed (758)` |
| **Total** | | **3.877 pasaron · 0 fallaron** |

Cómo se instala cada uno: [los repositorios](../repositorios/README.md).

**Para no llevarse una sorpresa:**

- De las 5 que se saltean en el plano de medios, cuatro piden una cámara OAK-D conectada y la otra no
  corresponde a esa instalación. La que queda afuera en la distribución pide un servidor de mensajes MQTT
  prendido.
- En un clon recién bajado tampoco falla ninguna, pero algunas se saltean porque necesitan algo que no se
  publica: 8 en `e-ovrt_datasets`, 2 en las de experimentos y resultados, y unas 25 en el servidor de la
  consola. Por eso el total da menos.
- Cada tanto, las del plano de control se cortan a la mitad por un aborto de la biblioteca de mensajería,
  ZeroMQ, en una prueba de carga. Se vuelven a correr.

## Con la versión de octubre

El **2 de octubre de 2026** se corrieron sobre el commit que lleva el tag `informe-2026` de cada
repositorio, antes de la campaña final:

| Repositorio o módulo | Commit | Resultado |
|---|---|---|
| e-ovrt_datasets | `9a9fb842` | `431 passed in 1.70s` |
| e-ovrt-vdp-media-plane | `7fabbc9` | `665 passed, 5 skipped, 2 warnings in 41.47s` |
| e-ovrt_control-plane | `a0f9f89` | `312 passed, 2 warnings in 6.68s` |
| e-ovrt-vdp-alert-distribution | `eccd202` | `133 passed, 1 deselected, 1 warning in 4.06s` |
| e-ovrt-vdp-experimental-setup · experimentos y resultados | `01b0dda` | `88 passed in 1.56s` |
| e-ovrt-vdp-experimental-setup · ajuste fino | `01b0dda` | `46 passed in 1.82s` |
| e-ovrt-vdp-experimental-setup · consola, servidor | `01b0dda` | `934 passed in 153.96s` |
| e-ovrt-vdp-experimental-setup · consola, pantallas | `01b0dda` | `Test Files 76 passed (76)` · `Tests 541 passed (541)` |
| **Total** | | **3.150 pasaron · 0 fallaron** |

Ese día, la primera corrida había dado una falla en el servidor de la consola. El error estaba en la
prueba, no en el código: pasaba solo si había un plano de control prendido en la misma máquina. Se arregló
en `01b0dda`, el mismo commit que lleva el tag.

## Las reglas de este repositorio

Que no haya enlaces rotos, cifras sin fuente ni referencias a documentos que un lector no puede abrir
también se verifica con un programa: `python3 herramientas/verificar.py` tiene que terminar en
`OK: 0 violaciones`. Sus propias pruebas se corren con `python3 -m pytest herramientas/tests -q`, y las
reglas están en [`CONTRIBUTING.md`](../CONTRIBUTING.md).

---

[← Mapa de artefactos](mapa-de-artefactos.md) · [Inicio](../README.md) ·
[Material de video →](material-de-video.md)
