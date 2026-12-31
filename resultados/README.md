# Resultados

**Qué se midió en el proyecto y qué dio.** Son 55 pruebas, cada una escrita antes de correrla,
hechas entre el 29 de octubre y el 29 de noviembre de 2026 en el equipo donde se despliega la
plataforma. Acá está el resumen, pregunta por pregunta. **Cada código lleva a la página de su prueba**,
con lo que se esperaba, todos sus números y sus archivos
([qué quieren decir las letras](#sobre-las-55-pruebas)).

Si viste una cifra distinta en otro lado, puede ser de la etapa anterior:
[qué cambió y por qué](#qué-cambió-desde-la-etapa-de-desarrollo).

[En una mirada](#en-una-mirada) · [1 Qué se construyó](#1-qué-se-construyó) ·
[2 Qué detecta](#2-qué-detecta-un-modelo-sin-entrenar) ·
[3 Cómo expresarlo](#3-cómo-conviene-expresar-la-infracción) ·
[4 Qué agrega la plataforma](#4-qué-agrega-la-plataforma-sobre-la-detección) ·
[5 En vivo](#5-funciona-en-vivo) · [6 Obra real](#6-qué-pasa-en-obra-real) ·
[7 Confianza](#7-cuánto-se-puede-confiar-en-estas-cifras) · [¿Y entrenando?](#y-si-se-entrena-con-fotos-de-obra) ·
[Qué cambió](#qué-cambió-desde-la-etapa-de-desarrollo) · [Las 55 pruebas](#sobre-las-55-pruebas) ·
[Límites](#límites)

## En una mirada

| Dónde se probó | En qué acertó | En qué falló | Pruebas |
|---|---|---|---|
| **El rodaje**: 34 clips actuados con un guion, casi siempre con una persona. Hay 33 infracciones que avisar | Avisó 29 mirando la escena y 32 siguiendo a cada persona. Ninguna falsa alarma en los 4 clips donde no pasa nada | 7 y 2 falsas alarmas en los otros 30 clips. Además, cada lectura repitió 8 avisos ya dados | [ALR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-01/README.md) · [ALR-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-02/README.md) |
| **En vivo**: 23 tomas con guion, una cámara a 5 cuadros por segundo | 16 salieron como decía el guion. Avisó la falta de casco en 14 de 17 | Avisó la falta de chaleco solo en 2 de 6 | [RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md) |
| **Obra real**: 13 clips de internet, 11 de ellos sin nada que avisar (14 minutos) | Avisó 1 de las 2 infracciones | En esos 11 clips, 26 falsas alarmas mirando la escena y 137 siguiendo a cada persona | [ALR-07](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-07/README.md) · [ALR-08](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-08/README.md) |
| **Imágenes sueltas**: 6.477 fotos de tres fuentes | Encuentra bien personas (0,78 de 1) y cascos (0,74) | Chalecos, a medias (0,55). Cabezas descubiertas, mal (0,13) | [IMG-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/IMG-01/README.md) |

**Para leer los números.** *Recall*: de lo que había que avisar, qué parte se avisó. *Precisión*:
de lo que se avisó, qué parte era cierto. *F1* junta las dos, de 0 a 1. *Por escena*: el sistema
mira el cuadro entero. *Por sujeto*: sigue a cada persona y le lleva la cuenta por separado. El
*perfil operativo* es el modelo que la plataforma usa por defecto, Grounding DINO tiny, elegido con
un criterio escrito antes de medir. Las demás palabras están en el [glosario](../glosario.md).

Las tablas cuentan alertas confirmadas. Los mensajes pueden ser menos, porque la misma falta en la misma
cámara no se vuelve a enviar hasta que pasan 30 segundos.

## 1. ¿Qué se construyó?

Una plataforma completa, en contenedores: un servicio detecta, otro aplica las reglas y confirma la
alerta, un tercero entrega el aviso, y una consola web maneja todo y guarda lo que pasó. Por eso
cualquier corrida en vivo se puede volver a evaluar después.

| Qué se comprobó | Resultado | Prueba |
|---|---|---|
| La plataforma completa se levanta en contenedores | Sí, con todos los servicios arriba y el detector listo | [PLAT-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PLAT-01/README.md) |
| Eventos perdidos entre los servicios, en las corridas de control en vivo | 0 | [RT-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-02/README.md) · [RT-10](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-10/README.md) |
| Volver a evaluar lo grabado, comparado con el vivo | Las mismas alertas | [RT-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-02/README.md) · [RT-10](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-10/README.md) |
| Cuánto tarda en salir el aviso, una vez confirmada la alerta | 22,9 milésimas de segundo o menos en 95 de cada 100 entregas | [DIST-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DIST-01/README.md) |

Se probó con cuatro modelos y **ninguno gana en todo**. Escenario por escenario:
[la comparación completa](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/preguntas/que-se-construyo.md#los-cuatro-modelos-escenario-por-escenario).

## 2. ¿Qué detecta un modelo sin entrenar?

El proyecto no entrenó estos modelos: se les escribe qué buscar. La tabla dice qué tan bien
encuentra cada uno, de 0 a 1 (AP50), sobre
[6.477 imágenes de tres fuentes](../plataforma/05-metodo-experimental.md#el-banco-de-imágenes-bench_v3).
El promedio de las cuatro columnas es el mAP50.

| Modelo | Promedio | Persona | Casco | Chaleco | Cabeza descubierta | Prueba |
|---|---|---|---|---|---|---|
| **Grounding DINO tiny**, el perfil operativo | **0,551** | 0,784 | 0,735 | 0,551 | 0,132 | [IMG-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/IMG-01/README.md) |
| Grounding DINO base | 0,525 | 0,707 | 0,420 | 0,577 | 0,396 | [IMG-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/IMG-02/README.md) |
| YOLOE-26x | 0,442 | 0,784 | 0,742 | 0,241 | 0,000 | [IMG-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/IMG-03/README.md) |
| YOLOE-26s | 0,426 | 0,721 | 0,654 | 0,328 | 0,000 | [IMG-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/IMG-05/README.md) |

- Una diferencia de dos o tres centésimas no alcanza para decir cuál es mejor. La ventaja de
  Grounding DINO base en cabezas descubiertas sale de una sola de las dos fuentes que las anotan, SHEL5K. Para
  ese modelo, además, no son fotos nuevas: sus autores declaran haberlo entrenado con una colección que las
  incluye. Cuánto pesó no se midió.
- Algo nuevo se agrega escribiendo la palabra, sin entrenar nada: «maquinaria» sale con 0,66. Pero
  hay que probar cada palabra: «vehículo» casi no sale, 0,03
  ([EXT-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/EXT-01/README.md)).

[La respuesta completa, clase por clase y fuente por fuente](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/preguntas/que-detecta.md)

## 3. ¿Cómo conviene expresar la infracción?

Hay dos formas. **Deducirla**: buscar a la persona, el casco y el chaleco, y ver qué le falta a
cada una. O **pedirla directamente**: escribirle al modelo «persona sin casco». Los números son F1.

| Dónde se comparó | Deducir lo que falta | Pedirlo directamente | Prueba |
|---|---|---|---|
| Falta de casco, fotos de cascos y cabezas (SHEL5K) | **0,546** | 0,188 | [PER-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PER-01/README.md) |
| Falta de casco, fotos de obra | **0,408** | 0,189 | [PER-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PER-01/README.md) |
| Falta de chaleco, fotos de obra | 0,479 | 0,418 | [PER-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PER-01/README.md) |
| Alertas en el rodaje, por escena | **0,841** | 0,162 | [ALR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-01/README.md) · [ALR-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-04/README.md) |

- Para la falta de casco conviene deducir, y se repite con el modelo más grande de la misma familia
  ([PER-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PER-02/README.md)). Para el
  chaleco la diferencia es chica y la comparación quedó abierta.
- Lo que mejor lo muestra es SHEL5K. En las fotos de obra la diferencia va para el mismo lado, pero son solo 28
  personas sin casco, 11 de ellas en fotos que no son de obra: con tan pocas, no alcanza para asegurarla.
- La última fila junta las dos faltas, y con el chaleco la forma directa no se llegó a probar
  ([por qué](#4-qué-agrega-la-plataforma-sobre-la-detección)).
- Sumar las dos formas tampoco mejora
  ([ALR-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-05/README.md)): la directa
  marca sin casco a personas que lo tienen puesto, y eso tapa la alerta verdadera.
- Mirar un solo cuadro no alcanza en video de obra real: de cada 100 veces que marcó a alguien sin
  casco, unas 2 eran ciertas
  ([PER-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PER-03/README.md)).

[La respuesta completa](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/preguntas/como-expresar.md)

## 4. ¿Qué agrega la plataforma sobre la detección?

Un detector no es una alarma: puede ver el casco en un cuadro y perderlo en el siguiente. Las reglas
esperan a que la falta se sostenga —4 segundos sin casco, 7 sin chaleco— y recién entonces avisan.
La tabla cuenta alertas sobre las 33 infracciones del rodaje.

| Qué se probó | Detectó, de 33 | Falsas alarmas en los 30 clips con infracción | Y en los 4 sin infracción | F1 | Prueba |
|---|---|---|---|---|---|
| **Perfil operativo, por escena** | **29** | **7** | **0** | **0,841** | [ALR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-01/README.md) |
| **Perfil operativo, por sujeto** | **32** | **2** | **0** | **0,955** | [ALR-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-02/README.md) |
| Grounding DINO base, por escena | 24 | 14 | 0 | 0,676 | [ALR-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-03/README.md) |
| Grounding DINO base, por sujeto | 30 | 5 | 0 | 0,882 | [ALR-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-03/README.md) |
| YOLOE-26s, por escena | 17 | 41 | 7 | 0,374 | [ALR-11](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-11/README.md) |
| YOLOE-26s, por sujeto | 23 | 37 | 8 | 0,495 | [ALR-11](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-11/README.md) |
| YOLOE-26x, por escena | 16 | 41 | 6 | 0,356 | [ALR-15](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-15/README.md) |
| YOLOE-26x, por sujeto | 20 | 42 | 7 | 0,421 | [ALR-15](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-15/README.md) |
| Pedir la infracción directamente | 6 | 35 | 2 | 0,162 | [ALR-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-04/README.md) |
| Sumar las dos formas | 13 | 34 | 2 | 0,325 | [ALR-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-05/README.md) |
| Buscar cabezas descubiertas | 13 | 24 | 1 | 0,371 | [ALR-06](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-06/README.md) |

Las tres últimas filas son por escena, y ninguna de esas formas se puso a prueba con el chaleco, que son 7 de
las 33 infracciones:

- Al pedir la infracción directamente, la frase del chaleco no recibió ninguna caja, por cómo se armó la
  consulta. Esas 7 le cuentan como no detectadas.
- Al sumar las dos formas, esas 7 las detecta la deducida.
- La última fila busca solo la falta de casco, y esas 7 también le cuentan como no detectadas.

El F1 se calcula con los totales de la tabla, no promediando clip por clip. No cuenta las falsas alarmas de los clips
sin infracción, que van aparte. Además:

- Seguir a cada persona suma por dos motivos parecidos: lleva la cuenta de cada identidad por
  separado, y no juzga a quien se ve con poca confianza
  ([DEN-07](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-07/README.md)).
- Una regla más exigente para dar por puesto el casco o el chaleco empeora el resultado. Pide más
  confianza y, para el casco, mira además una zona más chica de la cabeza
  ([ALR-13](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-13/README.md)).

[La respuesta completa](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/preguntas/que-agrega.md)

## 5. ¿Funciona en vivo?

Con la cámara a 5 cuadros por segundo, como se usa en la demostración, los analiza todos, y avisa casi
siempre la falta de casco: 14 de 17. En dos de las tres que no avisó, la persona llevaba una gorra, que el
detector toma por casco; en la otra sostenía el casco a la altura de la cintura. Después se pidió que colgara
al costado: la falla cuenta, pero esa pose no se volvió a probar. La de chaleco falla más: 2 de 6. Con una
cámara más rápida, el perfil operativo analiza entre 5 y 7 cuadros por segundo y descarta el resto. Cada fila
es una serie de tomas con guion, con el perfil operativo.

| Qué se probó | Tomas como el guion | Avisó sin casco, cuando correspondía | Avisó sin chaleco, cuando correspondía | Prueba |
|---|---|---|---|---|
| La cámara de la demostración, a 5 cuadros por segundo | 16 de 23 | 14 de 17 | 2 de 6 | [RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md) |
| Una cámara IP común, en sus dos calidades de video | 7 de 8 | 3 de 3 | 3 de 3 | [RT-06](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-06/README.md) |
| Otro chaleco, amarillo y sin bandas reflectantes | 2 de 9 | 6 de 6 | 0 de 7 | [RT-07](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-07/README.md) |
| Ese mismo chaleco, con la cámara IP | 3 de 6 | 3 de 3 | 0 de 3 | [RT-08](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-08/README.md) |

En la toma que falló con la cámara IP no faltó un aviso, sobraron dos: eran dos personas muy juntas, con todo
puesto, y el sistema avisó las dos faltas sin motivo.

La falta de chaleco es el punto débil. Cuando la persona se lo saca, el detector a veces sigue viendo
uno sobre la ropa, y eso apaga la alerta sin que nadie lo note. Cambió con la remera y con el modelo:
con una negra, el perfil operativo avisó en 0 de 2 tomas y Grounding DINO base, con otra persona, en
2 de 2; con una blanca, el operativo avisó en 2 de 2, aunque otras veces falló con esa misma remera.
También pesó la pose, y son muy pocas tomas para separar las causas
([RT-09](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-09/README.md)).

**¿Cuánto tarda en avisar?** La mayor parte es espera a propósito: la regla exige que la falta dure 4
segundos si es de casco, y 7 si es de chaleco. El resto es lo que tarda la persona en sacárselo y el
detector en dejar de verlo.

| Qué se midió | Cuánto tarda | Prueba |
|---|---|---|
| Desde que se le pide a la persona sacarse el casco hasta la alerta | 6,2 segundos, la mediana de 14 tomas | [RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md) |
| Lo mismo con el chaleco | 13,2 segundos, en las 2 tomas en que avisó | [RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md) |
| Sin casco, con la cámara IP | 7,6 segundos con el video secundario (2 tomas) y 6,9 con el principal (1). Incluyen una demora fija, de unos 1,1 y 0,7 segundos: los cuadros que retiene, al descomprimir, el programa que lee el video | [RT-06](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-06/README.md) |
| De que la cámara capta un cuadro a que está analizado | 288 milésimas de segundo o menos, en 95 de cada 100 cuadros | [RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md) |
| De la alerta confirmada a la entrega del aviso | 22,9 milésimas o menos, en 95 de cada 100 | [DIST-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DIST-01/README.md) |

En una prueba aparte, de tres tomas, la misma cuenta por cuadro dio 495 milésimas: en una de ellas hubo
unos 12 segundos en que todo tardó más, y no se encontró la causa
([RT-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-03/README.md)).

Antes de medir, el equipo había estimado hasta 0,25 segundos de la captura al resultado. En las tomas del guion lo pasó uno
de cada cinco cuadros: la cámara y el modelo tardaron más de lo previsto. Casi no cambia cuándo sale la alerta, porque lo que manda es la espera de la regla.

**Los cuatro modelos con el mismo guion**, una persona cerca de la cámara. Lo que tardó en avisar va en
segundos desde que se le pide a la persona sacarse la prenda, y es la mediana de las tomas en que avisó. Lo
que tarda cada cuadro va de la captura al resultado, en milésimas, para 95 de cada 100:

| Modelo y cámara | Avisó sin casco | Avisó sin chaleco | Tardó: casco · chaleco | Cuadros analizados por segundo | Cuadros descartados | Tarda cada cuadro | Prueba |
|---|---|---|---|---|---|---|---|
| Grounding DINO tiny, a 5 por segundo | 3 de 3 | 1 de 3 | 6,2 · 19,8 | 5,00 | 0 | 274 | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| Grounding DINO tiny, a 15 | 3 de 3 | 1 de 3 | 6,0 · 10,0 | 5,70 | 1.493 | 416 | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| Grounding DINO base, a 5 | 3 de 3 | 3 de 3 | 5,9 · 9,0 | 5,00 | 0 | 322 | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| Grounding DINO base, a 15 | 1 de 1 | 1 de 1 | 6,2 · 9,6 | 4,93 | 545 | 448 | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| YOLOE-26s, a 5 | 3 de 3 | 3 de 3 | 5,6 · 8,6 | 5,00 | 0 | 148 | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| YOLOE-26s, a 15 | 3 de 3 | 3 de 3 | 5,7 · 8,5 | 14,99 | 0 | 124 | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| YOLOE-26x, a 5 | 1 de 1 | 1 de 1 | 5,9 · 8,8 | 5,00 | 0 | 166 | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| YOLOE-26x, a 15 | 2 de 2 | 2 de 2 | 5,8 · 8,6 | 14,94 | 4 | 141 | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |

Lo que esta tabla muestra bien es la velocidad: con la cámara a 15 cuadros por segundo, solo los dos YOLOE
siguen el ritmo. Los aciertos son muy pocas tomas y no ordenan a los modelos. En los clips del rodaje, con
más infracciones, el orden es otro.

**¿Cuánto se pierde mirando menos cuadros?** El mismo rodaje, salteando cuadros:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../evidencia/figuras/fig-d-f1-segun-cuadros-oscuro.svg">
  <img alt="F1 de las alertas por escena y por sujeto con 30, 4, 2 y 1 cuadros por segundo, y cuánto suma seguir a cada persona, con su intervalo del 95 %. La ventaja es firme en 30 y en 4; en 2 y en 1 el intervalo toca el cero" src="../evidencia/figuras/fig-d-f1-segun-cuadros.svg">
</picture>

**Figura D.** A la izquierda, el F1 de las alertas del rodaje. A la derecha, cuánto suma seguir a
cada persona, con su intervalo del 95 %: la ventaja está en los cuatro ritmos, pero es firme en dos.
«Firme» vale para el sorteo de clips, que son tomas repetidas de 13 escenas; sorteando escenas enteras,
queda firme en uno solo, el de 4.

| Cuadros por segundo | Por escena | Por sujeto | Pruebas |
|---|---|---|---|
| 30, todos | 0,841 | 0,955 | [ALR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-01/README.md) · [ALR-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-02/README.md) |
| unos 4, uno de cada 7 | 0,746 | 0,844 | [DEN-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-01/README.md) · [DEN-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-02/README.md) |
| 2, uno de cada 15 | 0,719 | 0,820 | [DEN-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-03/README.md) · [DEN-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-04/README.md) |
| cerca de 1, uno de cada 26 | 0,615 | 0,700 | [DEN-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-05/README.md) · [DEN-06](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-06/README.md) |

[La respuesta completa, con todas las demoras](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/preguntas/en-vivo.md)

## 6. ¿Qué pasa en obra real?

El buen resultado del rodaje **no se traslada a una obra**. De las 2 infracciones reales que había avisó
1, mirando la escena y siguiendo a cada persona; son muy pocas para sacar un porcentaje. Siguiendo a cada
persona, además, hay que mirarlas una por una, porque se cuenta la falta y el momento, no a quién señala el
aviso. El que cuenta es el de un compañero que sí tenía casco y el detector no se lo vio. A la otra persona
sin casco le avisó bien, pero 1,6 segundos antes de lo que se cuenta como acierto.

En los otros 11 clips, 14 minutos sin nada que avisar, dio estas falsas alarmas:

| Con qué | Por escena | Por sujeto | Pruebas |
|---|---|---|---|
| **Perfil operativo** | **26** | **137** | [ALR-07](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-07/README.md) · [ALR-08](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-08/README.md) |
| El mismo modelo, exigiéndole más confianza | 25 | 179 | [ALR-10](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-10/README.md) |
| Lo anterior, con una imagen más grande | 27 | 180 | [ALR-09](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-09/README.md) |
| Reglas más exigentes para dar por puesto el casco y el chaleco | 23 | 241 | [ALR-14](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-14/README.md) |
| Grounding DINO base | 29 | 108 | [ALR-17](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-17/README.md) |
| YOLOE-26s | 23 | 223 | [ALR-12](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-12/README.md) |
| YOLOE-26x | 23 | 253 | [ALR-16](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-16/README.md) |

En los 2 clips con infracción hubo otras: con el perfil operativo, 3 por escena y 11 por sujeto. Van aparte
porque ahí sí había algo que avisar.

**Cada cuánto suena sin motivo.** Con el perfil operativo, casi dos veces por minuto mirando la escena, y
sonó en los 11 clips; siguiendo a cada persona, casi diez, y sonó en 10 de los 11. Es lo que pasó en esos
videos, no una tasa que se pueda prometer.

**Por sujeto son más porque cada persona suma la suya.** Mirando la escena, el cuadro entero tiene como
mucho una alerta abierta por cada falta; siguiendo a cada persona, puede haber una por cada una de las que
están en el cuadro.

**Las cifras por sujeto no comparan modelos.** Cada uno deja sin juzgar a una parte distinta de las
personas que detecta. Con el perfil operativo es el 43 % de las detecciones de persona
([SEG-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/SEG-01/README.md)): de cada
100 veces que el detector marcó a alguien en un cuadro, 43 no se tuvieron en cuenta, porque todavía no lo había
visto con confianza suficiente. No son 43 de cada 100 personas. Con los demás modelos no se midió.

**Por qué se equivoca.** Cada una de las 137 se comparó con la referencia, con un criterio escrito
antes ([ERR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ERR-01/README.md)):

| Causa | Falsas alarmas |
|---|---|
| Tenía puesto el casco o el chaleco, y el detector lo vio de a ratos | 77 |
| Lo tenía puesto, y el detector no lo vio | 49 |
| No se puede saber mirando el video | 6 |
| No era una persona de la referencia | 2 |
| Otras: persona a medias, casco fuera de la zona que mira la regla, falta breve según la referencia | 3 |

El límite es que el detector no ve, o ve de a ratos, el casco o el chaleco que la persona tiene puesto. Esas
personas ocupan poco del cuadro (la mitad mide menos de 195 píxeles de alto, sobre 1.080), pero cuánto
pesa el tamaño no se midió aparte. De las 137, 38 son de más: esa persona ya tenía una alerta. Acá sí cuentan como falsas alarmas, porque no había nada que avisar.

Tampoco están repartidas: 96 de las 137 salen de un solo clip, `v06_c01`, el más largo y el que tiene más
gente ([clip por clip](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-08/README.md#clip-por-clip)). Junta dos tercios del tiempo de personas anotado en esos 11. Las dos causas principales son las
mismas que en el resto, aunque acá pesa más que el detector no vea el casco o el chaleco.

La causa la asigna un programa. Para controlarlo, una IA miró 20 de esos cuadros sin saber qué causa
tenían y una persona revisó sus respuestas, sin cambiar ninguna: coincidieron con el programa en el 75 %
(kappa 0,561, un acuerdo moderado).

[La respuesta completa](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/preguntas/obra-real.md)

## 7. ¿Cuánto se puede confiar en estas cifras?

- **Lo que se esperaba quedó escrito antes**, con su commit, en la página de cada prueba.
- **No siempre se midió a ciegas.** En 27 de las 55 ya se sabía qué tenía que dar: se corrieron para
  comprobar que el resultado se repite en el equipo final, y se repitió. Las otras 28 son mediciones nuevas,
  aunque en seis de ellas la lectura por sujeto ya se conocía. Las dos cifras por sujeto que más se citan,
  0,955 y 137 falsas alarmas, repiten lo que se midió al
  [elegir el algoritmo](#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha): no son una predicción.
- **Los datos son los declarados**: 6.477 imágenes, 47 videos y 33 archivos de los modelos (los pesos y su
  configuración) coinciden con su huella ([INT-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/INT-01/README.md),
  [INT-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/INT-02/README.md),
  [INT-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/INT-03/README.md)).
- **Las conclusiones aguantan errores chicos en los tiempos anotados.** Moviendo al azar los bordes de cada
  infracción hasta medio segundo, 10 de las 12 comparaciones se sostienen siempre (en la de obra
  real solo se mueven faltas más cortas que el mínimo); las otras dos, en el 98 % y el 73 % de los casos
  ([GT-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/GT-02/README.md)).
- **Lo que falta:** cada clip de la referencia lo anotó una sola persona, sin una segunda que la
  controle.

[La respuesta completa](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/preguntas/confianza.md)

## ¿Y si se entrena con fotos de obra?

Se probó, en la etapa de desarrollo, con el modelo más chico (YOLOE-26s) y 2.946 imágenes. Antes de
medir se fijó qué tenía que pasar: ganar en cabezas descubiertas sin olvidar lo que ya sabía.

| Ajuste fino | Qué ganó | Qué perdió | Detalle |
|---|---|---|---|
| **1.** Una parte mínima del modelo | Cabeza descubierta, de 0,000 a 0,045. Se pedía subir 0,050 | Persona, −11,6 %. El tope era −10 % | [`t1_go_no_go`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/finetuning/manifests/t1_go_no_go_1167640.json) |
| **2.** El modelo completo | Cabeza descubierta, de 0,000 a 0,091. Cumple | Persona, −49,7 %; casco, −40,6 %; chaleco, −65,6 % | [`t2_go_no_go`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/finetuning/manifests/t2_go_no_go_1167982.json) |

Ninguno cumplió todo y ninguno se adoptó: la plataforma sigue con los modelos sin entrenar.

- **Cuántas personas sin casco encuentra cada uno.** De las 5.308 del banco de fotos: 1 sin entrenar, 1.109
  con el primero y 29 con el segundo. El segundo cumple la ganancia por cómo se calcula el AP50 cuando hay
  tan pocos aciertos, no porque encuentre a más personas.
- **Por qué no alcanzó.** El primero cambió muy poco del modelo. El segundo lo cambió casi entero, 10,35
  millones de parámetros, con las mismas 2.946 imágenes: dejó de mejorar después de la primera vuelta y
  olvidó buena parte de lo que sabía.
- **Por qué no se siguió.** Por dos reglas escritas antes de conocer el resultado del segundo. Era el
  último que se iba a medir contra el banco, para no probar hasta que alguno saliera bien por azar. Y un
  tercero, con Grounding DINO, solo se corría si uno de los anteriores cumplía todo.

Vale para YOLOE-26s con estas imágenes; no dice que entrenar no sirva.
[Las condiciones, los resultados y las curvas](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/finetuning/README.md).

## Qué cambió desde la etapa de desarrollo

Antes de la campaña final hubo una etapa de desarrollo, de julio a septiembre de 2026 y en otro
equipo, que sirvió para elegir el modelo y las reglas. Sus resultados se conservan
[en su página](etapa-de-desarrollo.md). Si encontrás una de las cifras de la izquierda, la vigente es
la de la derecha.

| Resultado | Desarrollo | Final | Por qué cambió | Prueba |
|---|---|---|---|---|
| Alertas del rodaje, por escena (F1) | 0,789 | **0,841** | En octubre se [corrigió la referencia](../evidencia/material-de-video.md#qué-cambió-en-la-referencia-y-cuándo) de ocho clips. El detector y la regla son los mismos | [ALR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-01/README.md) |
| Alertas del rodaje, por sujeto (F1) | 0,930 | **0,955** | Esa corrección la bajó a 0,899. Después [se cambió el algoritmo que sigue a las personas](#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha) | [ALR-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-02/README.md) |
| Falsas alarmas en obra real, por sujeto | 323 | **137** | El mismo reemplazo: el algoritmo nuevo no juzga a una persona hasta que el detector la ve con confianza alta. Aparte, acierta una infracción menos: a esa persona la avisa antes de tiempo | [ALR-08](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-08/README.md) |
| Ritmos en los que es firme la ventaja de seguir a cada persona | 4 de 4 | **2 de 4** | Las dos correcciones anteriores. Sigue en los cuatro, pero es menos segura de lo que se había dicho | [DEN-07](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-07/README.md) |
| Rodaje con Grounding DINO base, por escena (F1) | 0,704 | **0,676** | La referencia corregida, y una parte de sus pesos que la biblioteca no cargaba, sin avisar. Se detectó al verificar las huellas y se arregló antes de la campaña | [ALR-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-03/README.md) |
| YOLOE en vivo | ninguna alerta confiable en 3 tomas, con YOLOE-26x | **6 de 6 tomas como el guion con YOLOE-26s**, y 3 de 3 con YOLOE-26x en una serie que quedó incompleta | Otro equipo, otra configuración de cámara y la persona más cerca. En una de las tomas con YOLOE-26x hubo además un aviso de chaleco antes de tiempo. En el rodaje los dos siguen lejos del perfil operativo | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| Cuadros analizados por segundo, en vivo | 1,2 a 4,4 | **5 de 5** | Otro equipo y otra configuración de cámara, y una cuenta corregida: antes se dividía por toda la corrida, incluido abrir y cerrar la cámara | [RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md) |
| Entrega del aviso, 95 de cada 100 | 64,5 ms | **22,9 ms** | Otro equipo y otro servidor de mensajes | [DIST-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DIST-01/README.md) |

### El algoritmo de seguimiento se cambió con la campaña en marcha

El 23 de noviembre, con las cifras por sujeto ya firmadas (0,899 y 323 falsas alarmas), se comparó el
algoritmo que seguía a las personas con cuatro publicados, y se lo reemplazó por uno de ellos, BoT-SORT. La
regla para elegir se escribió antes de medir a tres de los cuatro; el anterior y ByteTrack ya estaban medidos.
El 25 se volvieron a leer 22 pruebas, sobre las mismas detecciones; lo que se lee por escena no cambió.

**Tuvo un costo.** En obra real las falsas alarmas bajaron a 137, pero de las 2 infracciones deja de
contar una, una escena nocturna que el algoritmo anterior acertaba: el nuevo avisa a la persona correcta, pero
antes de que abra la ventana en que se espera el aviso.

**Mirando a quién señala cada aviso, la regla habría elegido a ByteTrack.** La cuenta compara la falta y el momento,
no a la persona, y el único acierto de BoT-SORT en obra real es de un compañero que sí tenía casco. Contando solo los
avisos que señalan a quien estaba en falta, ByteTrack queda en 33 de 35 y BoT-SORT en 32. Se vio con la campaña
cerrada. Lo que se concluye es lo mismo: en el rodaje dan igual, y en obra real avisan de más los dos.

**Una variante daba menos falsas alarmas, y no era candidata.** El algoritmo anterior, sin juzgar a nadie visto
con menos de 0,70 de confianza, da el mismo F1 en el rodaje y 74 falsas alarmas en obra real, contra 137. Se midió
para otra cosa: separar cuánto de la mejora viene de seguir mejor a la gente y cuánto de no juzgarla. Juzga
todavía menos, porque deja afuera el 62 % de las detecciones de persona, contra el 43 %. Y ese 0,70 lo habríamos
elegido nosotros, sobre los mismos videos con los que se mide; el de BoT-SORT es el que publicaron sus autores.
[La regla, los cinco algoritmos y los resultados anteriores](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha).

## Sobre las 55 pruebas

Se corrieron en una notebook con una placa NVIDIA RTX 4060. 52 quedaron completas y a 3
[les faltó una parte](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/README.md#las-pruebas-parciales):

- [RT-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-03/README.md):
  una configuración de la cámara que la red de ese equipo no soportaba.
- [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md):
  5 de sus 24 tomas. Faltaba tiempo, y el equipo recortó donde daba el resultado por decidido. Como se
  eligió mirando resultados, esas combinaciones no se leen como un resultado propio.
- [RT-09](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-09/README.md):
  una combinación de remera y palabras. La falla que buscaba ya estaba documentada.

La lista completa está en el
[índice de resultados](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/README.md#las-55-pruebas).
Las letras de cada código dicen de qué trata: IMG, imágenes · EXT, clases nuevas · PER, estado de cada
persona · ALR, alertas en los clips · DEN, menos cuadros por segundo · RT, en vivo · DIST, envío del
aviso · ERR, causas de error · SEG, identidad de cada persona · VIS, cuadros anotados · GT, la
referencia · INT, integridad de los datos · PLAT, el equipo.

## Límites

- **No es un sistema listo para una obra.** En video real da demasiadas falsas alarmas.
  [Qué haría falta](../plataforma/04-escenarios-dbe-ebe.md#qué-haría-falta-para-usarla-en-una-obra).
- **Siguiendo a cada persona, no juzga a todas.** En obra real deja afuera el 43 % de las detecciones de
  persona ([SEG-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/SEG-01/README.md)),
  y con 2 infracciones no se puede medir cuántas faltas se pierden por eso.
- **En vivo, la falta de chaleco se escapa.** La avisó en 2 de 6 tomas, y en ninguna de 10 con un chaleco
  amarillo y una remera negra. Depende de la ropa que hay debajo
  ([RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md) ·
  [RT-07](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-07/README.md) ·
  [RT-08](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-08/README.md)).
- **Los videos no son material nuevo.** Son los mismos 47 de la etapa de desarrollo; no se guardó una parte
  aparte para el final. El modelo, las palabras y las reglas se fijaron antes de grabar el rodaje. El
  algoritmo de seguimiento, en cambio, se eligió sobre estos mismos videos.
- **El rodaje son escenas actuadas**, en un espacio interior, casi siempre con una sola persona.
  Permite medir con precisión, no prometer lo mismo en una obra.
- **En obra real hay solo 2 infracciones y 14 minutos sin ninguna, y es una sola obra**, la construcción
  de un hospital. Alcanza para ver que falla, no para calcular una tasa de falsas alarmas por hora que
  sirva como promesa de uso.
- **En vivo son pocas tomas**, actuadas y con una cámara por vez, conectada por cable. Se cuentan de a una; no
  dan porcentajes ni dicen cómo andaría en una obra.
- **Una sola persona anotó cada clip**, sin una segunda anotación ni una medida de acuerdo.
- **La referencia se corrigió con resultados a la vista.** En octubre, antes de la campaña, se revisaron 8 clips del
  rodaje con ayuda de una IA que ya había visto las alertas de la etapa de desarrollo. Con las mismas alertas, el F1
  por escena pasó de 0,789 a 0,841
  ([ALR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-01/README.md)), y por
  sujeto, de 0,930 a 0,899
  ([ALR-02](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-02/README.md);
  [cómo se hizo](../evidencia/material-de-video.md#qué-cambió-en-la-referencia-y-cuándo)).
- **No se midió si el sistema identifica a quien está en falta entre varias personas.** Se cuenta la falta y el
  momento. En el rodaje los 32 aciertos siguiendo a cada persona señalan bien, pero en 29 había una sola persona en
  cuadro; en obra real, con la configuración final, ningún aviso salió a tiempo y sobre la persona correcta.
- **En 18 de las 147 fotos «de obra» no se ve una obra.** El banco no se modificó, y sin ellas la conclusión
  es la misma ([cuáles son](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/curation_bench_obra.md#qué-quedó-adentro)).
- **Los cuatro modelos no quedan ordenados del mejor al peor.** Cada prueba mide otra cosa.
- **Cada número vale para su combinación**: ese modelo, esas palabras, esos umbrales y esas imágenes.

---

[← Método experimental](../plataforma/05-metodo-experimental.md) · [Inicio](../README.md) ·
[Mapa de artefactos →](../evidencia/mapa-de-artefactos.md)
