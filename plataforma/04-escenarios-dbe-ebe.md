# 4 · Dos escenarios: en diferido y en vivo

La misma plataforma se evalúa de dos maneras. El informe las llama **DBE** (*Dataset-Based
Evaluation*, sobre archivos guardados) y **EBE** (*Environment-Based Evaluation*, en vivo con una
cámara).

## En diferido (DBE): los servicios se pasan un archivo

El plano de medios escribe cada detección en `runs/<id>/detections.jsonl` y el plano de control lee
ese archivo después. Sirve para medir: todos los cuadros se procesan, y la misma grabación se puede
volver a evaluar con otras reglas sin pasar otra vez por el detector. Cambiar las palabras que se le
dan al modelo, en cambio, sí exige correrlo de nuevo.

## En vivo (EBE): los servicios se hablan por un bus

Los tres servicios corren a la vez y se comunican por un bus de mensajes ZeroMQ. Cada mensaje lleva un
número de orden. Si falta uno, se cuenta como evento perdido (`bus_dropped_events`) y la corrida queda
marcada: una pérdida nunca pasa en silencio.

En este tipo de bus, quien se conecta tarde se pierde lo que ya se dijo. Por eso la consola arranca
los servicios en este orden:

1. **Plano de control**, que queda escuchando las detecciones antes de que alguien las emita.
2. **Distribución**, que necesita saber de qué corrida de control va a recibir alertas.
3. **Plano de medios**, al final.

Que no se pierda ninguna alerta no depende de ese orden: el plano de control espera a que la
distribución esté suscripta antes de emitir la primera.

## Las cámaras

La plataforma se probó con una cámara OAK-D Pro PoE, conectada por red y manejada con el SDK DepthAI,
y con una cámara IP común, por RTSP. La OAK-D admite además un filtro previo de personas que corre
dentro de la cámara: es opcional y viene apagado. La consola puede grabar el video en vivo y recortar
clips.

## Qué pasa cuando el detector no da abasto

Leer la cámara y detectar corren en paralelo, con una cola corta en el medio. Si el detector es más lento
que la cámara, los cuadros se acumulan ahí. Hay dos salidas, y cada escenario usa una:

- **En vivo**, en la cola entran dos cuadros. Si llega otro, se descarta el más viejo, y se cuenta. Se analizan
  menos cuadros, pero el atraso no crece.
- **En diferido**, la lectura espera. No se pierde ningún cuadro, y la medición se puede repetir igual.

Para no llegar a eso, en la demostración la cámara entrega 5 cuadros por segundo, menos de los que el
detector puede analizar. Tiene un costo: con menos cuadros hay menos evidencia, y
[se pierden alertas](../resultados/README.md#4-qué-agrega-la-plataforma-sobre-la-detección), sobre todo las de chaleco.

Ese costo se midió salteando cuadros con un paso fijo, por ejemplo uno de cada 7. No es igual que perderlos
porque el detector no da abasto, que deja huecos desparejos. Lo comprobamos aparte y
[el resultado casi no cambia](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-01/README.md#los-números).

**Cuadros por segundo no es lo mismo que demora.** Analizar 5 por segundo no quiere decir que cada uno tarde
un quinto de segundo: mientras se analiza uno, el siguiente ya viene en camino o está en la cola. En la
tabla, lo que tarda cada cuadro es de la captura al resultado, y 95 de cada 100 no lo superan:

| Modelo y cámara | Analiza por segundo | Tarda cada cuadro | Prueba |
|---|---|---|---|
| YOLOE-26s, a 5 por segundo | 5,00 | 148 milésimas | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| Grounding DINO tiny, a 5 | 5,00 | 274 milésimas | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |
| Grounding DINO tiny, a 15 | 5,70 | 416 milésimas | [RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md) |

Los dos primeros analizan la misma cantidad y uno tarda casi el doble. El tercero analiza un poco más que el
segundo, pero cada cuadro tarda más, porque espera su turno. Por eso las dos cosas se miden por separado.

## Cómo se mide el tiempo

| Tramo | Desde | Hasta |
|---|---|---|
| De la cámara al equipo (`capture_to_host`) | la cámara toma el cuadro | la plataforma lo lee |
| Latencia por cuadro (G2A) | la plataforma lee el cuadro | el detector termina de analizarlo, con la espera en la cola incluida |
| Demora de la alerta (`t_alert-system`) | empieza el episodio, según la referencia | se confirma la alerta |
| Entrega del aviso (`t_alert-notification`) | se publica la alerta confirmada | el servidor MQTT confirma que la recibió |

La demora de la alerta es de varios segundos a propósito: la regla exige que la falta dure 4 segundos si
es de casco, o 7 si es de chaleco. Los otros tramos se miden en milésimas.

**Por qué la latencia por cuadro termina en el detector.** Porque mide cuánto cuesta *ver* un cuadro, que es lo
que cambia con el modelo, el tamaño de la imagen y la placa de video. La regla va aparte: no decide sobre un
cuadro, sino sobre varios segundos. Y lo que tarda en evaluarse casi no pesa: menos de media milésima de segundo
en 95 de cada 100 cuadros ([RT-10](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-10/evals/paridad.json)). Lo que se nota es la espera de 4 o 7 segundos, que es a propósito.

El nombre viene de *Glass-to-Algorithm*, pero no mide lo mismo que en la bibliografía. En el
[artículo que lo define](https://doi.org/10.1109/TMM.2017.2726189) va desde el lente de la cámara hasta que la
imagen queda lista para el algoritmo. Acá va desde que se lee el cuadro hasta que el detector da su resultado.

**Los tramos no se suman.** Cada uno tiene su reloj, y el p95 de uno más el p95 de otro no dan el p95
del total. Las cifras están en [¿Funciona en vivo?](../resultados/README.md#5-funciona-en-vivo).

---

[← 3 · De una detección a una alerta](03-flujo-de-una-alerta.md) · [Inicio](../README.md) ·
[5 · Método experimental →](05-metodo-experimental.md)
