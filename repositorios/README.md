# Los cinco repositorios de código

Cada uno se puede probar solo, sin cámara y sin placa de video. Su `README` trae los pasos completos y lo
que tiene que salir; acá está lo mínimo para empezar.

| Repositorio | Qué hace | Python | Puerto |
|---|---|---|---|
| [e-ovrt-vdp-media-plane](#e-ovrt-vdp-media-plane-detectar) | Recibe el video y detecta personas, cascos y chalecos | 3.11 o 3.12 | `:8080` |
| [e-ovrt_control-plane](#e-ovrt_control-plane-aplicar-las-reglas) | Aplica las reglas y confirma la alerta | 3.11 o superior | `:8081` |
| [e-ovrt-vdp-alert-distribution](#e-ovrt-vdp-alert-distribution-entregar-el-aviso) | Entrega cada alerta por MQTT | 3.11 | `:8082` |
| [e-ovrt-vdp-experimental-setup](#e-ovrt-vdp-experimental-setup-experimentos-resultados-y-consola) | Experimentos, resultados, consola web y despliegue completo | 3.11 | `:8090` |
| [e-ovrt_datasets](#e-ovrt_datasets-los-datos) | Bancos de evaluación, referencia anotada y los programas que los arman | 3.11 o superior | — |

**Si vas a usar más de uno**, van uno al lado del otro en la misma carpeta, porque se buscan entre sí con
rutas relativas:

```bash
mkdir e-ovrt && cd e-ovrt
git clone https://github.com/simonll4/e-ovrt-vdp-media-plane.git e-ovrt_media-plane
git clone https://github.com/Pandulc/e-ovrt_control-plane.git
git clone https://github.com/simonll4/e-ovrt-vdp-alert-distribution.git e-ovrt_alert-distribution
git clone https://github.com/simonll4/e-ovrt-vdp-experimental-setup.git e-ovrt_experimental-setup
git clone https://github.com/Pandulc/e-ovrt_datasets.git
```

El último dato de cada línea es la carpeta. Tiene que llamarse así, sin `vdp`: es el nombre con el que se
buscan.

**Para levantar la plataforma entera**, con Docker:
[`infra/platform/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/infra/platform/README.md). Para
detectar de verdad hace falta una placa NVIDIA; con el detector simulado, no.

## e-ovrt-vdp-media-plane: detectar

[Repositorio](https://github.com/simonll4/e-ovrt-vdp-media-plane) ·
[pasos completos](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/README.md#probarlo)

Lee imágenes, video o una cámara, le pasa cada cuadro al modelo y guarda lo que encontró. El modelo se
carga una sola vez, al arrancar. `mock` es un modelo simulado, para ver el recorrido sin descargar nada.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install torch==2.12.1 torchvision==0.27.1 --index-url https://download.pytorch.org/whl/cpu
pip install -c constraints.txt -e ".[dev]"
EOVRT_MODEL_REF=mock make serve
```

Queda escuchando en `http://localhost:8080`, con todas sus rutas en `/docs`.

## e-ovrt_control-plane: aplicar las reglas

[Repositorio](https://github.com/Pandulc/e-ovrt_control-plane) ·
[pasos completos](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/README.md#probarlo)

Recibe las detecciones, mira a quién le falta el casco o el chaleco y confirma una alerta cuando la falta
se sostiene. También evalúa las alertas contra una referencia. El ejemplo trae su propia escena, inventada:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
eovrt-control replay configs/replay_simulated_cr01_cr02_temporal.yaml
```

Tiene que terminar en `Alertas: 2`.

## e-ovrt-vdp-alert-distribution: entregar el aviso

[Repositorio](https://github.com/simonll4/e-ovrt-vdp-alert-distribution) ·
[pasos completos](https://github.com/simonll4/e-ovrt-vdp-alert-distribution/blob/main/README.md#probarlo)

Recibe las alertas confirmadas y las publica por MQTT. Lleva un registro de lo entregado, para no repetir
un aviso si se vuelven a distribuir las mismas alertas en la misma carpeta.

```bash
python3.11 -m venv .venv
.venv/bin/pip install -e ".[mqtt,dev]"
.venv/bin/python -m pytest -q
```

Su `README` trae un ejemplo que distribuye dos alertas sin necesitar un servidor de mensajes.

## e-ovrt-vdp-experimental-setup: experimentos, resultados y consola

[Repositorio](https://github.com/simonll4/e-ovrt-vdp-experimental-setup) ·
[pasos completos](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/README.md#probarlo)

Es donde se junta todo: lo que se escribió antes de medir (`experiments/`), **lo que dio** (`results/`), la
consola (`webconsole/`), las palabras que se le escriben al modelo (`prompts/`), el ajuste fino
(`finetuning/`) y el despliegue completo (`infra/platform/`).

**Para leer los resultados no hay que instalar nada**:
[el índice, con las 55 pruebas](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/README.md). Para
abrir la consola con esos resultados, sin ningún servicio prendido, hacen falta Python 3.11 o posterior y
Node 20 o posterior. Con `e-ovrt_datasets` al lado muestra, además, qué se esperaba en cada video:

```bash
cd webconsole && make install && make serve
```

Se abre en `http://localhost:8090`.

## e-ovrt_datasets: los datos

[Repositorio](https://github.com/Pandulc/e-ovrt_datasets) ·
[pasos completos](https://github.com/Pandulc/e-ovrt_datasets/blob/main/README.md#probarlo)

Tiene la anotación de los dos bancos con que se midió, el de imágenes y el de video, y los programas que los
arman desde las fuentes. Las imágenes y los videos no se publican: cada uno se consigue en su origen. Con lo
que está en git ya se puede comprobar que la referencia es la misma:

```bash
cd datasets/processed/clip_bench
sha256sum -c --quiet clip_bench.sha256 && echo "sin cambios"
```

## Versiones

| Qué querés ver | Qué mirar |
|---|---|
| **Los resultados finales**, de octubre y noviembre de 2026 | La rama `main` de cada repositorio |
| La etapa de desarrollo, tal como estaba el 2 de octubre de 2026 | El tag `informe-2026`; en este repositorio, `v1.0` |

**Con qué se obtuvo cada resultado.** Cada prueba guarda, en su archivo `entorno.json`, el commit de cada
repositorio con que corrió. El registro de cierre es
[PLAT-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PLAT-01/README.md): la
plataforma completa, el 29 de noviembre de 2026.

| Repositorio | Commit que registró PLAT-01 | Tag `informe-2026` |
|---|---|---|
| e-ovrt-vdp-media-plane | [`eb49e0d`](https://github.com/simonll4/e-ovrt-vdp-media-plane/commit/eb49e0d) | [`7fabbc9`](https://github.com/simonll4/e-ovrt-vdp-media-plane/tree/informe-2026) |
| e-ovrt_control-plane | [`59e363f`](https://github.com/Pandulc/e-ovrt_control-plane/commit/59e363f) | [`a0f9f89`](https://github.com/Pandulc/e-ovrt_control-plane/tree/informe-2026) |
| e-ovrt-vdp-alert-distribution | [`eccd202`](https://github.com/simonll4/e-ovrt-vdp-alert-distribution/commit/eccd202) | [`eccd202`](https://github.com/simonll4/e-ovrt-vdp-alert-distribution/tree/informe-2026) |
| e-ovrt-vdp-experimental-setup | [`365612c`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/365612c) | [`01b0dda`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/tree/informe-2026) |
| e-ovrt_datasets | [`cd24c18c`](https://github.com/Pandulc/e-ovrt_datasets/commit/cd24c18c) | [`9a9fb842`](https://github.com/Pandulc/e-ovrt_datasets/tree/informe-2026) |

Para bajar la versión de octubre, agregá `--branch informe-2026` después de `git clone` en cada línea de
más arriba.

---

[← El informe](../informe/README.md) · [Inicio](../README.md) ·
[Las pruebas de código →](../evidencia/verificacion.md)
