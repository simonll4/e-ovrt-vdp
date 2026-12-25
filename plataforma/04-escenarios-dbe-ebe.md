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

En vivo no siempre se llega a analizar todo. Si el detector es más lento que la cámara, se descarta
el cuadro más viejo para no acumular atraso, y los descartes se cuentan.

## Cómo se mide el tiempo

| Tramo | Desde | Hasta |
|---|---|---|
| De la cámara al equipo (`capture_to_host`) | la cámara toma el cuadro | el detector lo recibe |
| Latencia por cuadro (G2A) | el detector recibe el cuadro | termina de analizarlo |
| Demora de la alerta (`t_alert-system`) | empieza el episodio, según la referencia | se confirma la alerta |
| Entrega del aviso (`t_alert-notification`) | se publica la alerta confirmada | el servidor MQTT confirma que la recibió |

La demora de la alerta es de varios segundos a propósito: la regla exige que la falta dure 4 segundos si
es de casco, o 7 si es de chaleco. Los otros tramos se miden en milésimas.

**Los tramos no se suman.** Cada uno tiene su reloj, y el p95 de uno más el p95 de otro no dan el p95
del total. Las cifras están en [¿Funciona en vivo?](../resultados/README.md#5-funciona-en-vivo).

---

[← 3 · De una detección a una alerta](03-flujo-de-una-alerta.md) · [Inicio](../README.md) ·
[5 · Método experimental →](05-metodo-experimental.md)
