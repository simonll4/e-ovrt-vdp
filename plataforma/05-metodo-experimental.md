# 5 · Método experimental

## Cuatro niveles de medición

| Nivel | Con qué | Pregunta |
|---|---|---|
| **Detección en imágenes** | `bench_v3`, 6.477 imágenes | ¿Qué ve el detector sin entrenar? ¿Cuánto cuesta agregar una clase? |
| **Estado por persona** | `bench_v3` y clips | En un cuadro, ¿se sabe quién está sin casco o sin chaleco? ¿Conviene deducir la falta o pedirla? |
| **Alerta por episodio** | 47 clips con una referencia humana | ¿Las alertas coinciden con las infracciones anotadas? |
| **Operación en vivo** | tomas con cámara | ¿Se pierde algo? ¿Cuánto tarda? ¿Sigue alertando bien? |

Cada nivel usa su material y responde otra pregunta; ninguno reemplaza a los demás. Un modelo puede
ver bien los cascos en fotos y alertar mal en video, y eso
[pasó](../resultados/README.md#4-qué-agrega-la-plataforma-sobre-la-detección).

## El banco de imágenes: `bench_v3`

Reúne tres fuentes, y cada imagen conserva la marca de cuál viene:

| Fuente | Imágenes | Qué aporta | Licencia |
|---|---|---|---|
| [`bench_obra`](https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety) | 147 | Fotos de obra. Es la única que tiene anotadas las cuatro clases | CC BY 4.0 |
| [`chv`](https://github.com/ZijianWang-ZW/PPE_detection) | 1.330 | La mayoría de los chalecos | Uso académico con cita, sin redistribuir |
| [`shel5k`](https://data.mendeley.com/datasets/9rcv8mm682/4) | 5.000 | La mayoría de las cabezas descubiertas | CC BY 4.0 |

Las tres son públicas y de otros autores; cada nombre lleva a su origen. La primera tenía 196 fotos y se
sacaron 49 que no eran de obras: se reconocieron por el nombre del archivo, y además se miró una muestra
de 36. No alcanzó a todas. En diciembre, después de la campaña, se miraron las 147 una por una, y **en 18 no
se ve una obra**. El banco no se modificó, porque con él se había medido todo. Sin esas fotos, el orden de los
modelos y la conclusión son los mismos
([qué quedó adentro](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/curation_bench_obra.md#qué-quedó-adentro)).

**Los resultados se dan por fuente y además agregados.** Con un solo promedio, la fuente más grande
taparía a las otras dos.

**Cada clase se evalúa donde está anotada.** `chv` no marca cabezas descubiertas y `shel5k` no marca
chalecos. Una clase que la fuente no anota no cuenta como cero, ni sus detecciones como errores: la
referencia no puede juzgarlas. Es el criterio de los bancos de anotación federada, como LVIS (Gupta et
al., 2019). El valor de una clase es el promedio de las fuentes que la anotan, según cuántas cajas
tiene cada una, y el mAP50 es el promedio simple de las cuatro clases.

De ahí salen dos cuidados al leer. El chaleco sale casi todo de `chv`, y la cabeza descubierta, casi
toda de `shel5k`. Y el mAP50 de una fuente no se compara con el de otra, porque promedian clases
distintas. La procedencia y las salvedades de cada una están en la
[ficha del banco](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/bench_v3.md).

## El banco de video: 47 clips con referencia humana

| Origen | Clips | Con infracción | Sin infracción | Episodios |
|---|---|---|---|---|
| **Rodaje**: actuado por los autores, con guion, en un espacio interior | 34 | 30 | 4 | 33 |
| **Obra real**: videos de una construcción, publicados por terceros | 13 | 2 | 11 | 2 |

Los dos orígenes se informan siempre por separado. Un modelo propuso un borrador y una persona corrigió cada clip,
mirando el video: quién es quién y, en cada tramo, si lleva el casco y el chaleco. De ahí se calcula cuándo empieza y
cuándo termina cada infracción. [Cuánto trabajo fue](../evidencia/material-de-video.md#cómo-se-anotó-la-referencia).
Esa anotación también puede tener errores, y buscarlos fue parte
del trabajo: hubo dos revisiones, en agosto y en octubre de 2026, y las dos la corrigieron.
[Qué cambió en la referencia, y cuándo](../evidencia/material-de-video.md#qué-cambió-en-la-referencia-y-cuándo).

**Una alerta es un acierto si sale a tiempo:** entre 4 y 10 segundos después de que empieza la falta de
casco, o entre 7 y 20 si es de chaleco, con medio segundo de tolerancia. Si sale antes o después, cuenta como falsa
alarma aunque la falta sea real: de las 7 del rodaje por escena, 3 son así.

La tolerancia es de la evaluación y no acorta la espera de la regla. La regla cuenta sus 4 o 7 segundos desde que ve
la falta por primera vez; la evaluación mide desde el inicio que anotó una persona.

**La cuenta no mira a qué persona señala el aviso.** Mide si se avisó a tiempo que en la escena había una infracción,
no si se identificó a quien la comete. Se revisó aparte: en el rodaje, los 32 aciertos siguiendo a cada persona
señalan a quien estaba en falta, pero en 29 había una sola persona en cuadro. En obra real, el único acierto señala a
otra persona ([los detalles](../resultados/README.md#6-qué-pasa-en-obra-real)).

**Un aviso repetido no es un acierto ni una falsa alarma.** Es otra alerta por una falta que ya se había avisado a
tiempo y que sigue. Se cuenta aparte y no entra en el F1. En el rodaje hubo 8 mirando la escena y 8 siguiendo a cada
persona; si contaran como falsas alarmas, el F1 bajaría de 0,841 a 0,753 y de 0,955 a 0,853. Por eso, antes de
comparar un F1 con el de otro trabajo hay que mirar qué cuenta cada uno. En los clips sin infracciones no hay avisos
repetidos: ahí, cada alerta que se repite es una falsa alarma más, salvo que salga durante una falta anotada más corta que el
mínimo, que también se cuenta aparte.

**El F1 sale de los totales, no de promediar clips.** Se suman los aciertos, las falsas alarmas y las infracciones
perdidas de todos los clips que tienen alguna infracción, y con esos totales se hace una sola cuenta (es lo que se
llama promedio *micro*):

```
F1 = 2 × aciertos / (2 × aciertos + falsas alarmas + perdidas)
```

| Rodaje, perfil operativo | Infracciones | Aciertos | Perdidas | Falsas alarmas | Precisión | *Recall* | F1 |
|---|---|---|---|---|---|---|---|
| Mirando la escena | 33 | 29 | 4 | 7 | 0,806 | 0,879 | **0,841** |
| Siguiendo a cada persona | 33 | 32 | 1 | 2 | 0,941 | 0,970 | **0,955** |

Los clips sin infracciones no entran en esa cuenta. Es una elección, no una obligación: ahí no hay nada que acertar, así
que agregar ese material solo podría bajar el F1, aunque el sistema fuera el mismo. Sus falsas alarmas se informan aparte, y el F1 se lee siempre junto con ellas: en el rodaje son 0; en obra real, 26 mirando la escena y 137
siguiendo a cada persona. Si la única alerta de una infracción sale fuera de tiempo, pesa dos veces: como falsa alarma y como infracción
perdida.

## Primero se escribe, después se mide

Cada una de las 55 pruebas tiene un archivo escrito antes de correrla: qué se quiere saber, con qué
modelo, qué datos y qué reglas, y qué se espera. Queda en git con su fecha, y el programa que las
corre se niega a seguir si ese archivo cambió. Al terminar, una persona revisa el resultado y confirma
el cierre. Si hubo que cambiar algo, queda como enmienda, también fechada.

Eso permite tratar un «no cumplió» como un resultado y no como un fracaso. Los archivos están en
[`experiments/evidencia/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/experiments/evidencia/README.md).

**No quiere decir que siempre se midiera a ciegas.** En 27 pruebas ya se sabía qué tenía que dar, y se
corrieron para comprobar que se repite en el equipo final. En 22 había una medición anterior; ocho de
esas, que siguen a cada persona, repiten lo que se midió en noviembre, sobre los mismos clips, al
[elegir el algoritmo de seguimiento](../resultados/README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha).
En las otras cinco no la había: cuatro comprueban que los archivos y el despliegue son los declarados,
y una, que en vivo no se pierde nada y que releer da lo mismo. Las 28 restantes son mediciones nuevas. La página de cada una dice de qué clase es.

En lo posible, cada comparación cambia **una** sola cosa: el modelo, la forma de expresar la falta, la
lectura por escena o por sujeto, la cantidad de cuadros por segundo o el material.

**El trabajo tuvo dos etapas.** La de desarrollo, de julio a septiembre de 2026, sirvió para construir
y para elegir. La campaña final, de octubre y noviembre, midió en el equipo donde se despliega la
plataforma, y es la que vale:
[qué cambió entre una y otra](../resultados/README.md#qué-cambió-desde-la-etapa-de-desarrollo).

El ajuste fino con fotos de obra siguió su propio protocolo, con sus criterios fijados antes de medir:
[cómo fue](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/finetuning/README.md).

## Cómo leer las cifras

- **Cada número vale para su combinación**: ese modelo, esas palabras, esos umbrales y ese material.
- **Se mira por origen.** Las cifras del rodaje no se mezclan con las de obra real.
- **Las falsas alarmas se dan como cantidad.** En 14 minutos de obra real no alcanza para prometer
  cuántas habría por hora.
- **En vivo se cuentan tomas**, no porcentajes: son pocas.

## Los modelos y sus licencias

Grounding DINO se distribuye bajo Apache-2.0. YOLOE, bajo AGPL-3.0, y se usó para comparar. Los pesos
preentrenados no se redistribuyen: cada uno se descarga de su fuente. Los modelos que salieron del
ajuste fino, que no se adoptaron, están solo en la
[carpeta con acceso autorizado](../README.md#evidencia-acceso-autorizado).

---

[← 4 · Dos escenarios](04-escenarios-dbe-ebe.md) · [Inicio](../README.md) ·
[Resultados →](../resultados/README.md)
