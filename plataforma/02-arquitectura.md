# 2 · Arquitectura

La plataforma son **tres servicios en fila y una consola que los maneja**. El primero mira el video y dice
qué ve; el segundo decide si a alguien le falta algo desde hace demasiado, y el tercero avisa. Cada uno
corre aparte y se puede probar, cambiar o reemplazar sin tocar a los otros.

## Tres servicios y una consola

| Servicio | Puerto | Hace | No hace |
|---|---|---|---|
| **Plano de medios** · [`e-ovrt-vdp-media-plane`](https://github.com/simonll4/e-ovrt-vdp-media-plane) | `:8080` | Recibe imágenes, video grabado, una cámara IP (RTSP) o una OAK-D, busca lo que se le escribió y publica las detecciones de cada cuadro | No conoce los riesgos ni emite alertas |
| **Plano de control** · [`e-ovrt_control-plane`](https://github.com/Pandulc/e-ovrt_control-plane) | `:8081` | Ve a quién le falta el casco o el chaleco, espera a que la falta se sostenga y confirma la alerta. Puede seguir a cada persona | No mira el video ni avisa a nadie |
| **Distribución** · [`e-ovrt-vdp-alert-distribution`](https://github.com/simonll4/e-ovrt-vdp-alert-distribution) | `:8082` | Recibe las alertas confirmadas, decide si corresponde avisar y las publica por MQTT, sin repetir | No crea alertas ni cambia su gravedad |
| **Consola web** · [`webconsole/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/tree/main/webconsole) | `:8090` | Configura, lanza y muestra. Guarda lo necesario para repetir cada experimento | No escucha los canales internos |

## Cómo se conectan

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../evidencia/figuras/fig-a-vista-de-procesos-oscuro.svg">
  <img alt="Vista de procesos de la plataforma" src="../evidencia/figuras/fig-a-vista-de-procesos.svg">
</picture>

**Figura A** (Figura 4.5 del informe). Los tres servicios, con su puerto, y la consola que los
maneja por HTTP. Las detecciones van de medios a control, y las alertas confirmadas, de control a
distribución, que las publica por MQTT. Los números marcan el orden en que arrancan —control,
distribución, medios—, para que quien escucha esté listo antes de que alguien hable. Ninguna línea
une los canales internos con la consola, y es a propósito: a los servicios les habla solo por HTTP.

*Si no programás, con esto alcanza: seguí en [De una detección a una alerta](03-flujo-de-una-alerta.md).
Lo que sigue es para quien quiera ver cómo están hechos los mensajes, o cambiar algo.*

## Cómo se manejan

Las rutas, los umbrales y las reglas se declaran en archivos YAML. Los tres servicios se manejan
igual: `POST /api/runs` lanza una corrida, y `GET /healthz` y `GET /readyz` dicen si están vivos y
listos. El modelo se carga una sola vez, al arrancar el plano de medios, y no en cada corrida.

El modelo corre en la GPU con PyTorch, en media precisión. Sus pesos son los publicados y no se tocan: lo que se elige
es qué palabras buscar, a qué tamaño entra la imagen y desde qué puntaje vale una detección. El video de la cámara IP y
los clips lo descomprime FFmpeg, en el procesador.

No se usó un programa que acelere el modelo, como TensorRT u ONNX Runtime, ni el decodificador de la placa de video
(NVDEC). Acelerar así el modelo es usar otra versión de él: puede detectar distinto, y habría que volver a medir todo.
Cuánto daría no se midió. Descomprimir el video en la placa no cambiaría el ritmo, que lo pone el modelo. El detalle está en
[«Con qué se ejecuta»](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/architecture.md#con-qué-se-ejecuta).

## Lo que intercambian

Los servicios se entienden por formatos de datos con versión, no por acuerdos implícitos:

| Formato | Qué lleva |
|---|---|
| `media.detection.v1` | Lo que el detector vio en un cuadro: cajas, etiquetas y confianza. Todavía sin ninguna noción de riesgo |
| `bus.envelope.v1` | El sobre en que viaja cuando es en vivo: número de orden, corrida y marcas de tiempo |
| `control.alert.v1` | Una alerta confirmada, con la evidencia que la sostuvo |
| `run.lifecycle.v1` | El aviso, en vivo, de que una corrida terminó y cómo |

Los cambios solo agregan: quien emite puede sumar un campo sin romper a quien lee, y quien lee
tolera los que todavía no conoce.

Cómo se ve cada uno, con un ejemplo real: [una detección](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/contracts.md#el-evento) ·
[una alerta](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/docs/contracts.md#la-alerta) ·
[un aviso](https://github.com/simonll4/e-ovrt-vdp-alert-distribution/blob/main/docs/04-contratos-y-artefactos.md).

## Qué se puede cambiar, y qué hay que tocar

El modelo es una pieza más: se cambia sin tocar las reglas, y las reglas se cambian sin tocar el modelo.

| Para | Qué se toca | Cómo |
|---|---|---|
| usar otra variante de un modelo que ya está | un archivo de configuración | [Agregar un modelo](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/architecture.md#agregar-un-modelo) |
| sumar otra familia de modelos | un adaptador: una clase que recibe la imagen y devuelve, por cada objeto, qué es, con cuánta confianza y dónde está | en la misma página |
| buscar otro objeto | la lista de palabras, sin entrenar nada. Hay que probar cada palabra: [no todas funcionan](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/EXT-01/README.md) | [Las palabras de una corrida](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/usage.md#las-palabras) |
| vigilar otra falta del mismo tipo, por ejemplo guantes | una regla más, en un archivo YAML | [Agregar una condición](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/docs/architecture.md#agregar-una-condición) |
| vigilar un riesgo de otro tipo, por ejemplo entrar a una zona | un evaluador nuevo en el plano de control. No está hecho | en la misma página |
| sumar un dato a cada detección: velocidad, postura, máscara | un campo opcional en el evento, y declararlo en la regla que lo use. No está hecho | Los tres tramos: [al evento](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/contracts.md#cómo-sumar-un-dato-al-evento), [a la regla](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/docs/contracts.md#cómo-usar-un-dato-nuevo-del-evento) y [al aviso](https://github.com/simonll4/e-ovrt-vdp-alert-distribution/blob/main/docs/04-contratos-y-artefactos.md#cómo-sumar-un-dato-al-aviso) |
| avisar por otro medio, por ejemplo un correo | un canal nuevo en la distribución. No está hecho | [Agregar un canal](https://github.com/simonll4/e-ovrt-vdp-alert-distribution/blob/main/docs/02-arquitectura.md#agregar-un-canal) |

Se probaron las tres primeras: cuatro modelos de dos familias, y dos objetos que el proyecto nunca había buscado.

## Dos formas de conectarlos

**Por archivo.** El plano de medios escribe `detections.jsonl` y el plano de control lo lee después.
**Por bus de mensajes** (ZeroMQ, con los datos en msgpack), cuando los dos corren a la vez. En los
dos casos el archivo es la fuente de verdad: una corrida en vivo se puede volver a evaluar después,
y [da lo mismo](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-02/README.md).
Cuándo se usa cada una está en [4 · Dos escenarios](04-escenarios-dbe-ebe.md).

## Levantarla entera

Un solo archivo de Docker Compose describe los 13 contenedores: la consola, el plano de control, la
distribución, el servidor MQTT y nueve instancias del plano de medios, una por configuración del
modelo, que la consola prende y apaga. Así corrió la campaña final, y el registro de ese equipo está
en [PLAT-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PLAT-01/README.md).

Todo corre en una sola computadora con placa de video, al lado de la cámara y sin servicios en la nube. Es una
instalación de laboratorio:
[qué haría falta para usarla en una obra](04-escenarios-dbe-ebe.md#qué-haría-falta-para-usarla-en-una-obra).

La regla que la hace portable: la consola, el plano de control y la distribución ven la carpeta de
trabajo en la misma ruta que la máquina donde corren, porque se pasan rutas de archivos y no los
archivos. Los pasos están en
[`infra/platform/`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/infra/platform/README.md).

---

[← 1 · El problema y el enfoque](01-problema-y-enfoque.md) · [Inicio](../README.md) ·
[3 · De una detección a una alerta →](03-flujo-de-una-alerta.md)
