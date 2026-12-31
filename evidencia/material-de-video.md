# Los videos: de dónde sale cada uno y cómo se anotaron

Las alertas se midieron sobre **47 clips de dos orígenes**. La diferencia importa: unos son escenas
actuadas y los otros, obra real. Por eso los resultados se dan siempre por separado.

| Origen | Clips | Qué hay que avisar | Dónde está el video |
|---|---|---|---|
| **Rodaje propio** | 34 | 33 infracciones, en 30 clips. En los otros 4 no pasa nada | En la [carpeta con acceso autorizado](mapa-de-artefactos.md#4-evidencia-con-acceso-autorizado) |
| **Obra real**, de internet | 13 | 2 infracciones, en 2 clips. En los otros 11 no hay nada que avisar | En su fuente original: no se redistribuye |

Este repositorio no publica ningún video. Lo que se anotó sobre ellos sí es público, para los 47:
[la referencia y las anotaciones de cada clip](https://github.com/Pandulc/e-ovrt_datasets/tree/main/datasets/processed/clip_bench).

## El rodaje propio: 34 clips

**No es una obra.** Se filmó en una jornada, el 25 de julio de 2026, en una sala que una empresa de
Córdoba le prestó al equipo. Los que aparecen son los autores, que actúan siguiendo un guion, con
casco y chalecos de seguridad reales. Casi siempre hay una sola persona en cuadro. Se usaron dos
cámaras, una OAK-D Pro PoE (26 clips) y una cámara IP (8), y se grabó y recortó desde la consola. Son
casi 18 minutos en total.

Todos los clips están comprimidos en H.264, a 30 cuadros por segundo. La cámara IP grabó a 15, así que en
sus 8 clips cada cuadro está dos veces. Lo comprobamos sin la copia, con los dos perfiles de Grounding DINO:
salen las mismas alertas. Qué cámara grabó cada uno está en [la ficha del rodaje](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets-videos/docs/ficha-eventos-rodaje.md)
(la cámara IP figura como DVR).

El número que sigue a la `p` en el nombre del clip dice qué guion es:

| Guion | Qué pasa | Clips |
|---|---|---|
| `p1` | La persona se queda sin casco | 11 |
| `p2` | Se queda sin chaleco | 5 |
| `p3` | Se saca el casco unos 3 segundos, menos de lo que pide la regla: no tiene que haber alerta | 2 |
| `p4` | Se vuelve a poner el casco y sigue en cuadro: la alerta tiene que cerrarse | 2 |
| `p5` | Lleva todo puesto: no tiene que haber alerta | 2 |
| `p6` | Se queda sin casco y sin chaleco | 2 |
| `p7` | Hay más de una persona, y una está sin casco. En algunos clips se cruzan | 4 |
| `p8` | Sin casco, sale de cuadro y vuelve a entrar: son dos infracciones | 1 |
| `p9` | Algo que se confunde con un casco puesto: un gorro, una gorra o el casco en la mano | 5 |

**Cómo verlos.** Se piden desde la [carpeta con acceso autorizado](../README.md#evidencia-acceso-autorizado),
y los autores aprueban cada pedido. Cada clip se comprueba contra la huella que registra el
[manifiesto](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/processed/clip_bench/manifest.yaml).

## Obra real: 13 clips de internet

Son recortes de 9 videos que el canal de YouTube
[@HospitalConstruction](https://www.youtube.com/@HospitalConstruction) publicó sobre la construcción
de un hospital. Están reunidos en la lista
[*"Raw" construction videos*](https://www.youtube.com/playlist?list=PLVG3-xIaXtKzAC9JJnZJUY4aBCg0BNPKV),
la misma que cita el informe (Anexo F). Nadie actuó para el proyecto. Suman 15 minutos.

| Clip | Dura | Qué hay | Clip | Dura | Qué hay |
|---|---|---|---|---|---|
| `v01_c01` | 0:37 | nada que avisar | `v04_c03` | 0:32 | nada que avisar · de noche |
| `v01_c02` | 0:33 | **una persona sin casco** | `v05_c01` | 1:19 | nada que avisar |
| `v02_c01` | 0:49 | nada que avisar | `v06_c01` | 6:10 | nada que avisar · el más largo |
| `v03_c01` | 0:22 | nada que avisar | `v07_c01` | 0:27 | nada que avisar |
| `v03_c02` | 1:45 | nada que avisar | `v09_c01` | 0:45 | nada que avisar |
| `v04_c01` | 0:19 | **una persona sin casco** · de noche | `v10_c01` | 0:59 | nada que avisar |
| `v04_c02` | 0:28 | nada que avisar · de noche | | | |

**Por qué no se comparten.** Rige la licencia estándar de YouTube, no Creative Commons, y que un video
se pueda ver no autoriza a redistribuirlo. El proyecto declaró un uso académico y evaluativo, con cita
y **sin redistribución**. Quien quiera verlos va a la lista de reproducción. Un decimocuarto clip,
`v08_c01`, de un décimo video, se preparó y quedó afuera sin anotar, con su motivo registrado.

## Cómo se anotó la referencia

Un detector propuso las primeras cajas, y **una persona corrigió el video en CVAT**, una herramienta de
anotación: dónde está cada uno, si lleva el casco y si lleva el chaleco. Con eso se calcula cuándo
empieza y termina cada infracción. Las reglas están en el
[protocolo de anotación](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets-videos/docs/etiquetado-cvat.md). Las primeras cajas las propuso Grounding DINO base, y no el modelo del
perfil operativo, para no medirlo contra sí mismo. Base también se evalúa, como perfil de contraste.

**Fue uno de los trabajos más largos del proyecto**: del orden de 50 horas, estimadas por las fechas que guarda
CVAT. Hubo que seguir a cada persona de principio a fin, y decidir en cada tramo si llevaba el casco y el
chaleco, si no los llevaba o si no se podía ver:

| | Rodaje | Obra real | Total |
|---|---:|---:|---:|
| Duración | 17 min 53 s | 15 min 4 s | 32 min 57 s |
| Trayectorias de persona seguidas | 52 | 222 | 274 |
| Cajas de persona | 37.423 | 163.120 | 200.543 |
| Infracciones que daba el borrador del modelo | 48 | 55 | 103 |
| Infracciones en la referencia | 33 | 2 | 35 |

Las cajas no se dibujaron una por una: se fijan en algunos cuadros y CVAT completa los del medio. La última
diferencia es la que justifica el trabajo: sin corregir, la obra real habría tenido 55 infracciones, y tiene 2. El
clip más largo, de seis minutos, llevó más de una jornada y no tiene ninguna que alcance el mínimo. El paso a paso, las decisiones
difíciles y cómo volver a sacar estas cifras están en
[cómo se anotó el banco de video](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets-videos/docs/como-se-anoto.md).

Tres cosas que conviene saber:

- **Cada clip lo anotó una sola persona, integrante del equipo.** La anotación se repartió entre los
  autores del proyecto, los mismos que actúan en el rodaje. No hay una segunda anotación independiente ni un
  coeficiente de acuerdo. La ficha de los clips de obra real dice quién anotó cada uno; la de los del rodaje,
  no.
- **En 8 clips del rodaje la persona queda tapada unos segundos** en medio de la infracción. Ahí se
  decidió, con firma y motivo, que la falta seguía. Los bordes de esos episodios dependen de ese
  criterio.
- **Correr los bordes al azar casi no cambia las comparaciones, pero sí el valor.** Moviéndolos hasta medio segundo, 10 de las
  12 comparaciones se sostienen siempre, y las otras dos, en el 98 % y el 73 % de los casos. El F1, en cambio, se mueve: de 0,754 a 0,870 mirando la
  escena y de 0,866 a 0,955 siguiendo a cada persona
  ([GT-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/GT-02/README.md); los rangos, en
  [su evaluación](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/GT-02/evals/gt02.json)).

## Qué cambió en la referencia, y cuándo

La referencia se revisó dos veces, y las dos veces hubo que corregirla. Cada versión está en git; si un
documento cuenta otra cantidad de infracciones, es de una versión anterior.

| Fecha (2026) | Qué pasó | Infracciones |
|---|---|---|
| 3 de agosto | Primera versión, solo con el rodaje | 35 |
| 9 de agosto | Entran los 13 clips de obra real | 40 |
| 9 de agosto | **Revisión a ciegas** de las infracciones de obra real: tres eran errores de anotación. Se había marcado una falta donde no se alcanzaba a ver si la había | 37 |
| **26 de octubre** | **Revisión de 8 clips del rodaje**: dos infracciones estaban partidas en dos, y se corrigieron otros comienzos y finales | **35**, la vigente |

**¿Cambió después de ver resultados? Sí.** En octubre ya se conocían los de la etapa de desarrollo; la
campaña final todavía no había empezado. Por eso los 8 clips se eligieron con criterios que no miran lo
que hizo el sistema. La pantalla de revisión mostraba los cuadros y una pregunta, sin el valor anotado,
las alertas ni las métricas. Las 318 respuestas las propuso una IA (Claude), que ya había visto las
alertas de la etapa de desarrollo: por eso no la llamamos revisión a ciegas. Una persona del equipo había
contestado antes 50 por su cuenta, y coincidieron 46; las demás las aceptó en conjunto, después de ver la
propuesta. Donde difieren manda la persona. No es una segunda anotación independiente.

**Qué efecto tuvo.** Con las mismas alertas, el F1 del rodaje por escena pasó de 0,789 a 0,841, y por
sujeto, de 0,930 a 0,899. No favoreció a las dos lecturas por igual. Está todo en la
[constancia de la revisión](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/revision_dirigida_2026-10/README.md),
y cómo se llega de ahí a las cifras vigentes, en
[qué cambió desde la etapa de desarrollo](../resultados/README.md#qué-cambió-desde-la-etapa-de-desarrollo).

**Con qué versión se midió.** La huella que identifica la referencia vigente es la del archivo
`clip_bench.sha256`, en el [mapa de artefactos](mapa-de-artefactos.md#1-materiales-congelados-y-su-huella).

---

[← Las pruebas de código](verificacion.md) · [Inicio](../README.md) ·
[Mapa de artefactos →](mapa-de-artefactos.md)
