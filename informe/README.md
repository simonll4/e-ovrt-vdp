# El informe

*Plataforma experimental de detección open-vocabulary en video en tiempo real para monitoreo
asistivo de riesgos en construcción*

Proyecto Integrador · Ingeniería en Informática · IUA Córdoba, Facultad de Ingeniería · 2026<br>
Matías Lautaro Carrizo · Gabriel Agustín Guillaumet · Simon Llamosas — Tutor: Mariano García Mattio

**El PDF todavía no está acá.** Se publica en esta carpeta, con el nombre `E-OVRT-VDP-informe.pdf`, junto
con la versión entregada. Mientras tanto, lo principal ya se puede leer en este repositorio:
[qué se encontró](../resultados/README.md), [cómo funciona](../plataforma/01-problema-y-enfoque.md) y
[cómo se midió](../plataforma/05-metodo-experimental.md).

## De qué trata

**La pregunta.** ¿Se puede avisar que a una persona le falta el casco o el chaleco usando modelos a los
que se les escribe qué buscar, sin entrenarlos con fotos de esa obra?

**Lo que se hizo.** Una plataforma completa —detección, reglas que esperan a que la falta se sostenga y
envío del aviso— y 55 pruebas, cada una escrita antes de correrla, sobre imágenes, videos actuados, videos
de obra real y cámaras en vivo.

**Lo que dio.** En las escenas actuadas detecta 29 de 33 infracciones mirando el cuadro entero y 32
siguiendo a cada persona. En video de obra real, en cambio, da demasiadas falsas alarmas para usarse. El
aporte es una plataforma que permite medir el efecto de cada decisión, y la medición de hasta dónde
llega.

## De una cifra a su prueba

Las que más se citan. Cada enlace lleva a la página de la prueba, con todos sus números y sus archivos.

| Cifra | Qué es | Prueba |
|---|---|---|
| 0,841 | F1 de las alertas del rodaje, mirando la escena: 29 de 33 y 7 falsas alarmas | [ALR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-01/README.md) |
| 0,955 | Lo mismo, siguiendo a cada persona: 32 de 33 y 2 falsas alarmas | [ALR-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-02/README.md) |
| 0,676 · 0,374 · 0,356 | F1 del rodaje, mirando la escena, con los otros tres modelos | [ALR-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-03/README.md) · [ALR-11](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-11/README.md) · [ALR-15](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-15/README.md) |
| 0,162 | F1 del rodaje si se pide la infracción directamente | [ALR-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-04/README.md) |
| 26 | Falsas alarmas en obra real, mirando la escena | [ALR-07](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-07/README.md) |
| 137 | Falsas alarmas en obra real, siguiendo a cada persona, y la causa de cada una | [ALR-08](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-08/README.md) · [ERR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ERR-01/README.md) |
| 43 % | Detecciones de persona que quedan sin juzgar en obra real | [SEG-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/SEG-01/README.md) |
| 0,551 | mAP50 del perfil operativo en 6.477 imágenes | [IMG-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/IMG-01/README.md) |
| 0,525 · 0,442 · 0,426 | Lo mismo con los otros tres modelos | [IMG-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/IMG-02/README.md) · [IMG-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/IMG-03/README.md) · [IMG-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/IMG-05/README.md) |
| 0,408 contra 0,189 | Deducir la falta de casco o pedirla, en fotos de obra (F1) | [PER-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PER-01/README.md) |
| 14 de 17 y 2 de 6 | Faltas de casco y de chaleco que avisó en vivo | [RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md) |
| 214 y 288 ms | De la captura de un cuadro a su resultado, en vivo: lo típico, y lo que no superan 95 de cada 100 (p50 y p95) | [RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md) |
| 22,9 ms | De la alerta confirmada a la entrega del aviso (p95) | [DIST-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DIST-01/README.md) |
| 2 de 4 | Ritmos en que es firme la ventaja de seguir a cada persona | [DEN-07](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-07/README.md) |
| 0,045 y 0,091 | AP50 de la cabeza descubierta después de cada ajuste fino | [El ajuste fino](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/finetuning/README.md) |

## De una tabla del informe a su prueba

| Tabla | Qué muestra | Pruebas |
|---|---|---|
| 51 | Qué detecta cada modelo en imágenes | IMG-01 a IMG-05 · EXT-01 y EXT-02 |
| 52 | Deducir la falta o pedirla, persona por persona | PER-01 a PER-03 |
| 53 | Alertas por episodio en el rodaje y, en el texto que la sigue, en obra real | ALR-01 a ALR-07 · ALR-11 · ALR-15 |
| 54 | El camino en vivo: ritmo, demoras y entrega del aviso | DEN-01 a DEN-07 · DIST-01 · RT-01 a RT-10 |
| 55 | El ajuste fino | [Sus dos tramos](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/finetuning/README.md), de la etapa de desarrollo |
| B.1 y B.3 | El equipo y el despliegue | PLAT-01 |
| B.6 | Los pesos de los modelos | INT-03 |

Cada código, con su enlace, está en
[la misma tabla del índice de resultados](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/README.md#de-una-tabla-del-informe-a-la-prueba).
Los números de tabla son los de la última versión del informe. Si una cifra que leíste ahí no es la que
encontrás acá, es de antes de la campaña final: [qué cambió y por qué](../resultados/README.md#qué-cambió-desde-la-etapa-de-desarrollo).

### Y de una sección a sus pruebas

Para las cifras que están en el texto y no en una tabla.

| § | Sección | Pruebas |
|---|---|---|
| 17.3.10 | Escenarios experimentales y topología de referencia | RT-06 |
| 17.5.1 | Encuadre y reglas de lectura | IMG-05 · ALR-15 a ALR-17 · EXT-02 |
| 17.5.2 | Percepción sobre imágenes | IMG-04 |
| 17.5.3 | Estado por persona | PER-03 · EXT-01 |
| 17.5.4 | Alerta por episodio contra la referencia temporal humana | ALR-01 a ALR-17 · ERR-01 y ERR-02 · INT-02 · VIS-01 |
| 17.5.5 | Tiempo real | RT-01 a RT-10 · DEN-01 a DEN-07 · DIST-01 · ALR-11 |
| 17.5.7 | Lo no ejecutado y lo no implementado | ALR-13 · ERR-01 · RT-09 · SEG-01 · GT-01 y GT-02 |
| 17.6.4 | Estado de entrega y límites de reproducibilidad | PLAT-01 |
| 18.2 | Expresividad semántica, selección del perfil y extensibilidad | EXT-02 |
| 18.3 | Aporte temporal de la plataforma y cambio de régimen en obra real | ALR-08 a ALR-10 · ALR-12 · ALR-14 · ALR-16 y ALR-17 · ERR-01 y ERR-02 · VIS-01 |
| 18.6 | Balance de objetivos y líneas de continuidad | SEG-01 |
| Anexo E | Reproducibilidad y comprobación de la evidencia | INT-01 a INT-03 · GT-01 · VIS-01 |

La página de cada prueba también dice a qué parte del informe corresponde.

## Qué tiene cada capítulo

| § | Capítulo | En este repositorio |
|---|---|---|
| 12 | Introducción | [El problema y el enfoque](../plataforma/01-problema-y-enfoque.md) |
| 13 | Objetivos del proyecto | — |
| 14 | Plan de trabajo | — |
| 15 | Estado del arte | — |
| 16 | Marco teórico | [Glosario](../glosario.md) |
| 17.1 | Consolidación metodológica del protocolo experimental | [Método experimental](../plataforma/05-metodo-experimental.md) |
| 17.2 | Costos asociados | — |
| 17.3 | Diseño arquitectónico | [Arquitectura](../plataforma/02-arquitectura.md) |
| 17.4 | Implementación del prototipo experimental | [De una detección a una alerta](../plataforma/03-flujo-de-una-alerta.md) · [Los repositorios](../repositorios/README.md) |
| 17.5 | Evaluación y validación del prototipo | [Resultados](../resultados/README.md) |
| 17.6 | Documentación técnica, repositorio y evidencias de cierre | [Mapa de artefactos](../evidencia/mapa-de-artefactos.md) |
| 18 | Cierre del proyecto | [Límites](../resultados/README.md#límites) |

| Anexo | Contenido | En este repositorio |
|---|---|---|
| A | Comparativas técnicas y estado del arte complementario | — |
| B | Infraestructura, nodos y parámetros experimentales | [Arquitectura](../plataforma/02-arquitectura.md) · [En diferido y en vivo](../plataforma/04-escenarios-dbe-ebe.md) |
| C | Prompts, datos, datasets, benchmarks y logística | [Método experimental](../plataforma/05-metodo-experimental.md) |
| D | Métricas, instrumentación y bitácora experimental | [Resultados](../resultados/README.md) |
| E | Reproducibilidad y comprobación de la evidencia | [Mapa de artefactos](../evidencia/mapa-de-artefactos.md) |
| F | Procedencia, licencias y tratamiento del material | [Material de video](../evidencia/material-de-video.md) |

---

[← Resultados](../resultados/README.md) · [Inicio](../README.md) ·
[Los repositorios →](../repositorios/README.md)
