# Mapa de artefactos: dónde está cada cosa y cómo se comprueba

El informe describe los materiales por lo que son, sin nombres de archivo ni rutas. Esta página dice
qué archivo es cada uno, dónde está y cómo se comprueba que es el mismo que se usó.

Los enlaces van a la rama `main`, donde están los resultados finales. La versión anterior a la campaña
final es el tag `informe-2026` ([qué versión mirar](../repositorios/README.md#versiones)).

## 1. Materiales congelados y su huella

Una huella SHA-256 se calcula con el contenido de un archivo: si cambia una letra, cambia la huella.
Quien baje un archivo y obtenga la misma tiene exactamente lo que se usó para medir.

| Material | Archivo | Huella SHA-256 |
|---|---|---|
| **El banco de imágenes**, `bench_v3`: 6.477 imágenes de tres fuentes, con su anotación | [`bench_v3.json`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/processed/coco/bench/curated/bench_v3.json) | `4557024ecc4ee497ab1fad01d6819206395c10fd794010ed8c1d9198b19a4462` |
| **La referencia de los 47 clips**: qué pasa en cada uno y cuándo | [`clip_bench.sha256`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/processed/clip_bench/clip_bench.sha256) | `df45a01cdb99bd098e658acb7d4b28686fd11616fb432980288ddcd268bc3b57` |
| **La lista de los 47 clips**, con la huella de cada video | [`manifest.yaml`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/processed/clip_bench/manifest.yaml) | `3f14f50a53c0d6c57b429378544dcfb6ed87fc942640db302c53ba1470001a75` |

**La segunda dice con qué referencia se midió.** Es la huella del archivo que reúne las de todas las
anotaciones, así que cambia si cambia cualquiera. La tercera no cambió cuando se corrigió la referencia
en octubre, porque los videos son los mismos:
[qué cambió y cuándo](material-de-video.md#qué-cambió-en-la-referencia-y-cuándo).

Se comprueban desde la carpeta de `e-ovrt_datasets`:

```bash
sha256sum datasets/processed/coco/bench/curated/bench_v3.json
cd datasets/processed/clip_bench
sha256sum clip_bench.sha256 manifest.yaml
sha256sum -c --quiet clip_bench.sha256        # no muestra nada: ninguna anotación cambió
```

Otras huellas: las de las tres fuentes del banco de imágenes están en su
[manifiesto de composición](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/processed/coco/bench/curated/bench_v3_manifest.json),
y las de los 33 archivos de los modelos (los pesos y su configuración), en
[INT-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/INT-03/README.md).

## 2. Cada material, y dónde está

Los nombres son los del Anexo E del informe (Tabla E.1).

| Material | Qué archivos son | Cómo se comprueba |
|---|---|---|
| **Banco de imágenes** | [La carpeta del banco](https://github.com/Pandulc/e-ovrt_datasets/tree/main/datasets/processed/coco/bench/curated) y [su ficha](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/bench_v3.md), con la procedencia de cada fuente | La huella de arriba. [El programa que lo arma](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/scripts/curate/build_bench_v3.py) vuelve a dar el mismo archivo |
| **Vocabulario**: las palabras que se le escriben al modelo | [`prompts/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/tree/main/prompts): `cr01_cr02_v2_short` (clips y vivo), `cr01_cr02_bench_v2` (imágenes), `eind_v1` y `edir_v1` (deducir o pedir la falta) | Lo identifica su contenido, no su nombre |
| **Banco temporal**: los 47 clips | [`clip_bench/`](https://github.com/Pandulc/e-ovrt_datasets/tree/main/datasets/processed/clip_bench): los episodios (`gt/`), las anotaciones (`annotations/`) y las fichas (`meta/`) | La huella de arriba. Los 34 clips propios se piden (§4); los 13 de internet están [en su fuente](material-de-video.md#obra-real-13-clips-de-internet) |
| **Reglas** | [`cr01_cr02_v2.yaml`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml), por escena, y [`cr01_cr02_v2_subject.yaml`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml), por sujeto | Cada prueba guarda la configuración con que corrió |
| **Lo que se escribió antes de medir** | [`experiments/evidencia/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/experiments/evidencia/README.md): una carpeta por prueba, con lo que se esperaba | La fecha del commit, en la página de cada prueba |
| **Resultados finales** | [`results/gen2/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/README.md#qué-hay-en-cada-carpeta): una carpeta por prueba, con sus métricas, la evaluación de cada clip, la configuración, los comandos y el equipo. [Las mismas cifras en tablas](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/tablas/README.md), para abrir con una planilla | Las páginas se vuelven a generar desde esos archivos con un comando, que avisa si algo no coincide |
| **Resultados de la etapa de desarrollo** | [Su índice](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/index.md), y [el resumen de este repositorio](../resultados/etapa-de-desarrollo.md) | Cada tabla enlaza sus archivos |
| **Ajuste fino** | [`finetuning/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/finetuning/README.md): recetas, criterios escritos antes y decisiones | La evaluación de cada tramo está en git; los modelos ajustados se piden (§4) |
| **La plataforma empaquetada** | [`infra/platform/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/infra/platform/README.md): los 13 servicios en contenedores | [PLAT-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PLAT-01/README.md) registra que se levanta, y la huella de cada imagen |
| **Procedencia y licencias** | [`license_registry.md`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/license_registry.md) y [`download_log.md`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/download_log.md) | Es lo que declara el Anexo F |

**Lo que todavía no está publicado:** las corridas completas de la campaña final, con lo que se detectó en
cada cuadro. Las conserva el equipo. En git está lo que sale de ellas y con qué se evaluó.

## 3. Cómo se vuelve a hacer

| Qué | Dónde están los pasos |
|---|---|
| Comprobar que las páginas de resultados salen de la evidencia guardada | [`e-ovrt-vdp-experimental-setup`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/README.md#probarlo) |
| Volver a calcular los episodios de un clip, o rearmar el banco de imágenes | [`e-ovrt_datasets`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/README.md#probarlo) |
| Detectar sobre imágenes o video | [`e-ovrt-vdp-media-plane`](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/README.md#probarlo) |
| Aplicar las reglas a unas detecciones y evaluar las alertas | [`e-ovrt_control-plane`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/README.md#probarlo) |
| Levantar la plataforma completa y correr un clip de punta a punta | [`infra/platform/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/infra/platform/README.md) |

## 4. Evidencia con acceso autorizado

Lo que git no guarda está en una carpeta de Google Drive **con acceso restringido**:

> **[Carpeta de evidencia de E-OVRT-VDP](https://drive.google.com/drive/folders/1LFLf3XXeZoY2zKFLfhfBB1lMT4ux4vHY?usp=sharing)**
> Se abre con una cuenta de Google. Quien no tenga acceso lo pide con «Solicitar acceso» desde el mismo
> enlace, y los autores aprueban cada pedido.

**Se armó el 2 de octubre de 2026, antes de la campaña final:** respalda la etapa de desarrollo. Esto es
lo que hay, y cómo se comprueba cada paquete después de bajarlo:

| Paquete | Contenido | Archivos | Peso | SHA-256 |
|---|---|---|---|---|
| `1-ver-la-plataforma-funcionando/` | Cinco videos armados con corridas reales, sueltos para verlos en el navegador | 5 | 105 MB | — |
| `2-banco-de-video-y-su-GT/clips/` | Los 34 clips del rodaje propio, sueltos | 34 | 1,00 GB | Uno por clip, en [`manifest.yaml`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/processed/clip_bench/manifest.yaml) |
| `2-banco-de-video-y-su-GT/gt-humano.zip` | La referencia **como estaba en septiembre**. La vigente es la de GitHub | 261 | 4 MB | `23c11a282bcb08b3147130e9a414ad7af2f405e759e7d13b198da58009e382f6` |
| `3-artefactos-de-resultados/artefactos-de-results.zip` | Los archivos de las corridas que respaldan cada cifra de la etapa de desarrollo | 11.503 | 74 MB | `0377695d3c82d66343e0f47c896a7919ef8bced165be6b6181395ceb40685312` |
| `4-fine-tuning/checkpoints.zip` | Los modelos que salieron de los dos tramos del ajuste fino | 76 | 1,92 GB | `6f9f2b2d22668983aa5ae4ebc613c039ec1dff04871f48ca160eed891041596c` |
| `4-fine-tuning/corridas-y-evaluaciones.zip` | La evaluación de cada uno, y la del modelo sin ajustar, contra `bench_v3` | 61 | 8 MB | `3283f2f2f681339700c40ae2a540b2727b3da18fa0219c179ca794cec7f8b00b` |
| `5-datos-de-campana/datos-de-operacion.zip` | Los datos crudos de las campañas de medición de entonces | 11.323 | 160 MB | `bc342e58733b21282292147e21e0a349b714daba1ec82dd17de1b9aa18212292` |

Para comprobar una descarga alcanza con `sha256sum <archivo>` y comparar con la tabla.

**Lo que la carpeta no tiene, y por qué:**

- **Los 13 clips de internet.** El informe declara un uso con cita y sin redistribución (Anexo F). Se
  consiguen en la lista de reproducción que cita [el material de video](material-de-video.md#obra-real-13-clips-de-internet).
- **Imágenes de conjuntos de terceros.** Las evaluaciones del ajuste fino van sin las imágenes del banco
  con las cajas dibujadas, porque `bench_v3` incluye CHV y sus imágenes no se redistribuyen (Anexo F). Las
  decisiones salen de los archivos de evaluación, que sí están.
- **La filmación original del rodaje** y **los pesos preentrenados** de los modelos, que se descargan de su
  fuente original.

---

[← Material de video](material-de-video.md) · [Inicio](../README.md) ·
[Las pruebas de código →](verificacion.md)
