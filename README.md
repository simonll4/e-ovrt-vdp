# E-OVRT-VDP

**Plataforma experimental de detección open-vocabulary en video en tiempo real para monitoreo
asistivo de riesgos en construcción**

[![Licencia: CC BY 4.0](https://img.shields.io/badge/licencia-CC_BY_4.0-6e7781.svg)](LICENSE)
[![Informe: se publica con la entrega](https://img.shields.io/badge/informe-se_publica_con_la_entrega-2f6fb3.svg)](informe/README.md)
[![Evidencia: acceso autorizado](https://img.shields.io/badge/evidencia-acceso_autorizado-8a6d3b.svg)](#evidencia-acceso-autorizado)

Proyecto Integrador · Ingeniería en Informática · IUA Córdoba, Facultad de Ingeniería · 2026<br>
Matías Lautaro Carrizo · Gabriel Agustín Guillaumet · Simon Llamosas — Tutor: Mariano García Mattio

[Resultados](resultados/README.md) · [Cómo funciona](plataforma/01-problema-y-enfoque.md) ·
[Glosario](glosario.md) · [Código](repositorios/README.md) · [Informe (resumen)](informe/README.md) ·
[Evidencia](#evidencia-acceso-autorizado) · [English](#abstract)

---

## En pocas palabras

El proyecto construyó un sistema que mira el video de una cámara y avisa cuando una persona está
**sin casco** o **sin chaleco de alta visibilidad** durante varios segundos.

Lo particular es cómo reconoce las cosas. Usa modelos a los que se les **escribe** qué buscar
—«persona», «casco», «chaleco»— en lugar de entrenarlos con fotos de cada obra. A eso se le
llama detección *open-vocabulary*, de vocabulario abierto. El proyecto midió hasta dónde
alcanza, y cuánto agrega lo que se construyó alrededor: reglas que esperan a que la falta se
sostenga, seguimiento de cada persona y envío del aviso.

El nombre es una sigla: *Experimental Open-Vocabulary Real-Time Video Detection Platform*.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="evidencia/figuras/fig-c-alerta-confirmada-anotada-oscuro.png">
  <img alt="Una persona con chaleco y sin casco, marcada por el sistema; arriba, el aviso de alerta; abajo, la línea de tiempo del episodio: 4 segundos de espera, la alerta y el cierre" src="evidencia/figuras/fig-c-alerta-confirmada-anotada.png">
</picture>

Una alerta sobre un clip propio, una escena actuada: **1** el aviso, persona sin casco (`CR-01`), de
gravedad alta (*high*); **2** la persona, que sí lleva el chaleco (*vest*); **3** el casco, que quedó
sobre el escritorio; **4** la espera: avisó a los 4 segundos de empezada la falta. El 7,3 es el momento
del video. [Cómo se llega de una imagen a una alerta](plataforma/03-flujo-de-una-alerta.md). El video de
esta escena [se pide acá](#evidencia-acceso-autorizado).

## ¿Sirve hoy en una obra? Todavía no

Es un prototipo experimental, y los resultados dicen con claridad dónde deja de servir. Puede
trabajar de dos modos: **mirar la escena entera**, con una sola cuenta para todos los que aparecen, o
**seguir a cada persona**, con una cuenta para cada una.

| Dónde se probó | Mirando la escena entera | Siguiendo a cada persona |
|---|---|---|
| **Escenas actuadas** por los autores, casi siempre con una persona. Hay 33 infracciones | avisó 29 y dio 7 falsas alarmas | avisó 32 y dio 2 falsas alarmas |
| **Obra real**, en videos de internet de una sola obra. Hay 2 infracciones, y 14 minutos sin nada que avisar | avisó 1 y dio 26 falsas alarmas en esos 14 minutos | avisó 1 y dio 137 |

Cuenta como acierto solo el aviso que sale a tiempo. Uno adelantado cuenta como falsa alarma aunque la
falta sea real: son 3 de las 7 de la primera fila. Tampoco se mira a quién señala. En obra real, siguiendo a
cada persona, el que cuenta es el de un compañero que sí tenía casco. A la otra persona sin casco le avisó
bien, pero 1,6 segundos antes de tiempo.

- **Por qué falla en obra real.** En 126 de esas 137, la persona tenía puesto el casco o el chaleco, y el
  detector no lo vio o lo vio de a ratos. Siguiendo a cada persona son más porque cada una suma la suya.
- **Cada cuánto suena sin motivo.** En esos 14 minutos, casi dos veces por minuto mirando la escena y casi
  diez siguiendo a cada persona. Uno solo de los videos, el más largo y con más gente, junta 96 de las 137.
  Es lo que pasó ahí, no una tasa que se pueda prometer.
- **A quién no juzga.** Siguiendo a cada persona, de cada 100 veces que el detector marcó a alguien en un
  cuadro, 43 no se tuvieron en cuenta, porque todavía no lo había visto con confianza suficiente. Mientras
  tanto, el sistema no puede avisar por esa persona. No son 43 de cada 100 personas.
- **En vivo**, con la cámara de la demostración y un guion, avisó 14 de 17 faltas de casco y solo 2 de 6
  de chaleco. Con otro chaleco, amarillo, y una remera negra, no avisó ninguna de las 10: al sacárselo, el
  detector seguía viendo uno sobre la ropa. Y una gorra puede pasar por casco: en las dos tomas con gorra
  no avisó.

**Qué no hace.** No identifica a las personas ni decide si se cumple una norma. Avisa solo por el casco y
el chaleco: ni altura, ni maquinaria, ni zonas restringidas. El aviso es un texto con códigos, escrito
para que lo lea otro programa, sin foto ni video; no trae una aplicación, una sirena ni una pantalla que
lo reciba, y no comprueba que alguien lo haya leído. Los cuadros que analiza quedan guardados, con las cajas
dibujadas, en la computadora donde corre, salvo que se apague esa opción.
No reemplaza la supervisión de seguridad: señala algo para que una persona lo revise.

El detalle está en [qué pasa en obra real](resultados/README.md#6-qué-pasa-en-obra-real) y en
[los límites](resultados/README.md#límites).

## Qué se encontró

Son 55 pruebas, cada una escrita antes de correrla. Cada pregunta lleva a su respuesta con los
números y las pruebas que la sostienen.

| Pregunta | Respuesta corta |
|---|---|
| [¿Qué se construyó?](resultados/README.md#1-qué-se-construyó) | Una plataforma completa, en [contenedores](glosario.md#las-partes-de-la-plataforma): cámara, detector, reglas y envío del aviso. En las pruebas en vivo hechas para controlarlo no se perdió ningún mensaje entre los servicios, y volver a evaluar lo grabado dio las mismas alertas. |
| [¿Qué detecta un modelo sin entrenar?](resultados/README.md#2-qué-detecta-un-modelo-sin-entrenar) | Personas y cascos, bien; chalecos, a medias; cabezas descubiertas, mal: encuentra 3 de cada 10. Para reconocer algo nuevo, como una máquina, puede bastar con escribir la palabra, aunque no todas funcionan. Avisar por un riesgo nuevo pide además una regla. |
| [¿Cómo conviene expresar la infracción?](resultados/README.md#3-cómo-conviene-expresar-la-infracción) | Conviene buscar por separado a la persona y al casco, y deducir lo que falta. Pedirle al modelo directamente «persona sin casco» da mucho peor. |
| [¿Qué agrega la plataforma sobre la detección?](resultados/README.md#4-qué-agrega-la-plataforma-sobre-la-detección) | Convierte miles de detecciones en unas pocas alertas. En el rodaje detecta 29 de 33 infracciones mirando la escena y 32 siguiendo a cada persona. |
| [¿Funciona en vivo?](resultados/README.md#5-funciona-en-vivo) | Sigue el ritmo de la cámara: en las 23 tomas del guion analizó sus 5 cuadros (imágenes) por segundo sin descartar ninguno, y avisa unos 6 segundos después de pedirle a la persona que se saque el casco. Avisó 14 de 17 faltas de casco y solo 2 de 6 de chaleco. |
| [¿Qué pasa en obra real?](resultados/README.md#6-qué-pasa-en-obra-real) | Todavía no sirve para una obra. En 14 minutos de video sin infracciones que avisar dio 26 falsas alarmas mirando la escena y 137 siguiendo a cada persona. De las 2 infracciones que había avisó 1 a tiempo. |
| [¿Cuánto se puede confiar en estas cifras?](resultados/README.md#7-cuánto-se-puede-confiar-en-estas-cifras) | Las 55 pruebas se escribieron antes de correrlas: 22 repiten en el equipo final un resultado ya conocido, 5 son controles y 28 son mediciones nuevas. Cada clip de la referencia lo anotó una sola persona, sin una segunda que la controle. |

## Cómo funciona

```mermaid
flowchart LR
    A["<b>1 · Cámara</b><br/>en vivo, o un<br/>video grabado"] --> B["<b>2 · Detección</b><br/>encuentra personas,<br/>cascos y chalecos<br/>en cada cuadro"]
    B --> C["<b>3 · Reglas</b><br/>¿a quién le falta algo,<br/>y hace cuánto?"]
    C --> D["<b>4 · Aviso</b><br/>se publica para<br/>quien esté suscripto"]
    E["<b>Consola web</b>"] -. "configura, lanza y muestra" .-> B
    E -.-> C
    E -.-> D
```

Un cuadro suelto nunca dispara una alerta. Las reglas esperan a que la falta dure 4 segundos si es el
casco, o 7 si es el chaleco, y recién entonces confirman. El aviso sale por MQTT, un protocolo de
mensajería: ahí termina el sistema, y un celular, una sirena o una pantalla podrían suscribirse. En
cinco páginas cortas, desde el problema hasta el método:
[`plataforma/`](plataforma/01-problema-y-enfoque.md).

## Cómo recorrer este repositorio

| Si querés… | Andá a |
|---|---|
| ver los resultados, con la prueba que respalda cada número | [`resultados/`](resultados/README.md) |
| entender la idea y la arquitectura en veinte minutos | [`plataforma/`](plataforma/01-problema-y-enfoque.md): cinco páginas cortas, en orden |
| saber qué quiere decir una palabra o una sigla | [el glosario](glosario.md) |
| ver capturas de la plataforma | [la consola](evidencia/consola/README.md) y [las figuras](evidencia/figuras/README.md). Son imágenes: los videos [se piden](#evidencia-acceso-autorizado) |
| ir al código, instalarlo o levantar todo | [`repositorios/`](repositorios/README.md) |
| encontrar la prueba detrás de una tabla del informe | [`informe/`](informe/README.md): índice y correspondencias; el PDF se publica con la entrega |
| saber de dónde sale cada video, y cómo se anotó | [`evidencia/material-de-video.md`](evidencia/material-de-video.md) |
| ubicar un archivo y comprobar su huella | [`evidencia/mapa-de-artefactos.md`](evidencia/mapa-de-artefactos.md) |
| comprobar que el código pasa sus pruebas | [`evidencia/verificacion.md`](evidencia/verificacion.md) |
| ver los videos y la evidencia cruda | [la carpeta con acceso autorizado](#evidencia-acceso-autorizado) |
| corregir o agregar algo acá | [`CONTRIBUTING.md`](CONTRIBUTING.md), y `herramientas/`, que verifica esas reglas |

## Los repositorios

| En el dibujo | Cómo se llama en el código | Repositorio | Qué hace |
|---|---|---|---|
| **1 y 2** · Cámara y detección | plano de medios | [e-ovrt-vdp-media-plane](https://github.com/simonll4/e-ovrt-vdp-media-plane) | Recibe video o imágenes y detecta personas, cascos y chalecos |
| **3** · Reglas | plano de control | [e-ovrt_control-plane](https://github.com/Pandulc/e-ovrt_control-plane) | Aplica las reglas y confirma la alerta cuando la falta se sostiene |
| **4** · Aviso | distribución | [e-ovrt-vdp-alert-distribution](https://github.com/simonll4/e-ovrt-vdp-alert-distribution) | Entrega cada alerta confirmada por MQTT |
| **Consola web** | `webconsole/` | [e-ovrt-vdp-experimental-setup](https://github.com/simonll4/e-ovrt-vdp-experimental-setup) | La consola y, además, los experimentos, los resultados y el despliegue de la plataforma completa |
| — | — | [e-ovrt_datasets](https://github.com/Pandulc/e-ovrt_datasets) | Los datos: bancos de evaluación, anotaciones de referencia y los scripts que los arman |
| — | — | **[e-ovrt-vdp](https://github.com/simonll4/e-ovrt-vdp)** | **La portada: qué es el proyecto, cómo funciona y qué resultados dio** ← este repositorio |

**Qué versión mirar.** Los resultados finales están en `main`. Los
[tags](glosario.md#con-qué-se-midió) del 2 de octubre de 2026, `informe-2026` en los otros cinco
repositorios y `v1.0` en este, congelan el estado anterior a la campaña final: sirven para la
[etapa de desarrollo](resultados/etapa-de-desarrollo.md), no para los resultados vigentes. Los
commits están en [`repositorios/`](repositorios/README.md#versiones).

## Evidencia: acceso autorizado

Casi todo está en GitHub y se lee sin pedir nada: los resultados prueba por prueba, los bancos
congelados, la referencia anotada y el código. Lo que git no guarda —los videos propios, las
corridas completas de la etapa de desarrollo y los modelos ajustados— está en una carpeta de
Google Drive **con acceso autorizado**. Las corridas completas de la campaña final, con lo que se
detectó en cada cuadro, todavía no están publicadas.

<p align="center">
  <a href="https://drive.google.com/drive/folders/1LFLf3XXeZoY2zKFLfhfBB1lMT4ux4vHY?usp=sharing"><b>Carpeta de evidencia de E-OVRT-VDP</b></a><br>
  <sub>acceso restringido · se solicita desde el mismo enlace</sub>
</p>

La carpeta no es pública. Para entrar hay que abrir el enlace con una cuenta de Google y elegir
**«Solicitar acceso»**; los autores aprueban cada pedido.

| Carpeta | Qué contiene |
|---|---|
| `1-ver-la-plataforma-funcionando/` | cinco videos armados con corridas reales, que se ven en el navegador: una alerta que se confirma, una falta breve que no llega a alertar y la comparación entre mirar la escena y seguir a cada persona sobre el mismo clip |
| `2-banco-de-video-y-su-GT/` | los 34 clips del rodaje propio sobre los que se midieron las alertas, y su referencia anotada, en la versión de septiembre ([la vigente está en GitHub](evidencia/material-de-video.md#qué-cambió-en-la-referencia-y-cuándo)) |
| `3-artefactos-de-resultados/` | los archivos que respaldan las cifras de la etapa de desarrollo |
| `4-fine-tuning/` | los modelos que salieron de los dos ajustes finos y su evaluación contra el banco de imágenes |
| `5-datos-de-campana/` | los datos crudos de las campañas de medición de la etapa de desarrollo |

La carpeta se armó antes de la campaña final. Lo que verifica los resultados finales está en git:
[una carpeta por prueba](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/README.md#las-55-pruebas),
con lo que se escribió antes, lo que dio y con qué corrió.

**Lo que no está, a propósito:**

- **Los 13 clips de obra real.** Son recortes de videos del canal @HospitalConstruction, bajo la
  licencia estándar de YouTube; el informe declara un uso académico y evaluativo, con cita y sin
  redistribución (Anexo F). Se consiguen en su
  [lista de reproducción](https://www.youtube.com/playlist?list=PLVG3-xIaXtKzAC9JJnZJUY4aBCg0BNPKV),
  y su referencia y sus métricas sí están publicadas.
- **Las imágenes de los conjuntos de terceros.** Las evaluaciones se comparten sin las imágenes
  del banco, y cada una se obtiene de su fuente, citada en la ficha de `bench_v3`.
- **La filmación original del rodaje**, de la que salen los 34 clips, y **los pesos
  preentrenados** de los modelos, que se descargan de su fuente original.

Cada paquete se puede verificar después de bajarlo: las huellas SHA-256 están en
[`evidencia/mapa-de-artefactos.md`](evidencia/mapa-de-artefactos.md#4-evidencia-con-acceso-autorizado).

## Cómo citar

[`CITATION.cff`](CITATION.cff) trae la referencia; GitHub la genera con el botón «Cite this
repository». Este repositorio se distribuye bajo licencia CC BY 4.0, y cada repositorio de
código declara la suya en su propio archivo `LICENSE`.

## Abstract

E-OVRT-VDP is an experimental platform that watches construction-site video and raises an alert
when a person goes without a helmet (CR-01) or without a high-visibility vest (CR-02) for several
seconds. It relies on open-vocabulary detectors, which are told in words what to look for instead
of being trained on site images. Around them, the platform adds temporal rules, per-person
tracking, MQTT alert delivery and a web console for reproducible experiments. It was evaluated
through 55 tests, each written down before it was run, over 6,477 images from three sources, 47
video clips with a human-annotated reference, and live camera takes. On scripted clips it caught
29 of 33 violations when reading the whole scene and 32 when following each person, with 7 and 2
false alarms, none of them in the four clips where nothing happens. In live takes it caught 14 of 17
missing helmets but only 2 of 6 missing vests. On real construction footage it is not usable yet: 14
minutes with nothing to report produced 26 and 137 false alarms, respectively. When following each
person, 43% of the person detections were left unjudged. In 126 of those 137 the helmet or vest was
being worn, but the detector missed it or kept losing sight of it.
