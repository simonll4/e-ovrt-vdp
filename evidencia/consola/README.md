# La consola web

La consola es la pantalla desde la que se maneja la plataforma: muestra qué está encendido, lanza
pruebas, sigue una demostración en vivo y deja recorrer los resultados.

**Se puede abrir sin cámara, sin placa de video y sin ningún otro servicio**, con los resultados finales
adentro: [cómo abrirla y qué hay en cada pantalla](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/webconsole/README.md).
Qué quiere decir cada término está en [cómo leer la consola](como-leer.md).

## La plataforma encendida

![Dos tablas. La primera, «Núcleo»: consola, plano de control, distribución y broker MQTT, los cuatro corriendo. La segunda, «Detección»: nueve servicios, con uno solo activo, mp-gdino-tiny-560, y la placa con 2,2 de 8 GB en uso](01-plataforma.png)

**Qué mirar.** Arriba, los cuatro servicios de base, todos en «Corriendo». Abajo, los de detección: hay
uno por modelo, más `mp-mock`, que simula las detecciones para probar sin modelo. Uno solo está activo,
porque todos usan la misma placa de video.

**Qué significa.** La plataforma entera corre en una notebook. Con el modelo que se usa por defecto ya
cargado, la placa tiene ocupados 2,2 de sus 8 GB. La captura es del 29 de noviembre de 2026 y forma parte
de una prueba, la que registra con qué se obtuvieron los resultados finales
([PLAT-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/PLAT-01/README.md)).

## El aviso, tal como llega

<img src="06-aviso-recibido.png" width="420" alt="El mensaje que recibió el broker: un JSON con el patrón CR-01, la severidad high, la clase que falta, helmet, y la caja de la persona. Abajo, dos tiempos: 4,2 segundos hasta confirmar y 14 milésimas de segundo hasta el broker">

**Qué mirar.** El aviso es un mensaje de texto en formato JSON. `pattern_id` dice cuál es la falta
(`CR-01`, sin casco); `missing_class`, qué no se encontró; `severity`, la gravedad; y `subject`, la
persona y el lugar de la imagen donde estaba.

**Qué significa.** Al pie están las dos esperas. Los 4,2 segundos hasta confirmar son a propósito: la
regla exige que la falta se sostenga 4. Una vez confirmada, el aviso llegó en 14 milésimas de segundo. Es
de una toma en vivo del 7 de noviembre de 2026
([RT-04](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-04/README.md)).
Qué se hace con él depende de quién esté suscripto:
[dónde termina la alerta](../../plataforma/03-flujo-de-una-alerta.md#dónde-termina-la-alerta).

## Pantallas anteriores

Son las que usa el equipo para armar y revisar corridas. Hoy no están en el menú, pero siguen
funcionando. **Las capturas son de agosto de 2026**, de la etapa de desarrollo: desde entonces cambió el
aspecto, y los números que se ven no son los resultados finales.

<details>
<summary>Ver las seis capturas</summary>

| | |
|---|---|
| ![Formulario en tres pasos: fuente, conjunto de prompts y lanzar](02-componer-corrida.png)<br>**Nueva corrida.** Se elige de dónde sale el video y qué palabras buscar, y se lanza. | ![Tabla de corridas con su estado, modelo, fuente, cuadros por segundo y duración](03-corridas.png)<br>**Corridas.** Todo lo que se corrió, con su modelo, su velocidad y su estado. También lo que falló. |
| ![Tarjetas con velocidad, demora, memoria, detecciones, descartes y alertas; debajo, una línea de tiempo cuadro por cuadro](04-detalle-de-corrida.png)<br>**Una corrida por dentro.** Cuadro por cuadro: qué se detectó, qué se descartó y dónde salió una alerta. La de la captura es un ensayo de agosto, sin nadie delante de la cámara, que descartó casi todos los cuadros; no es un resultado. | ![Lista de once experimentos, con un botón para lanzar y otro para derivar](05-experimentos.png)<br>**Experimentos.** Cada uno está escrito en un archivo. Desde acá se lanza, o se copia para armar otro. |
| ![Lista de corridas evaluadas, para elegir cuáles comparar](07-comparar.png)<br>**Comparar.** Pone lado a lado corridas que ya se evaluaron contra una referencia. | ![Tabla de siete conjuntos de prompts, algunos congelados y otros exploratorios](08-prompt-sets.png)<br>**Conjuntos de prompts.** Las palabras que se le escriben al modelo. Un conjunto congelado ya no se puede cambiar. |

</details>

---

[← Las figuras](../figuras/README.md) · [Inicio](../../README.md) · [Cómo leer la consola →](como-leer.md)
