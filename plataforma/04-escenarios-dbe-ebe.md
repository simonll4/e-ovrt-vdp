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

En vivo, la plataforma se probó con una cámara OAK-D Pro PoE y con una cámara IP común, de a una por vez y
conectada por cable a la misma computadora donde corre todo. El video se analiza ahí, sin servicios en la nube.
Fueron escenas actuadas: no se probó con varias cámaras a la vez ni en la red de una obra.

La diferencia entre las dos es quién decide lo que hace la cámara. La cámara IP trae su programa de fábrica
y ofrece un video ya armado: la plataforma lo recibe. La OAK-D es programable: al conectarse, la plataforma le
carga qué capturar, a qué tamaño y a qué ritmo, y cada cuadro trae su hora de captura. En los resultados las
dos se usaron igual, como fuente de video: la detección corre siempre en la computadora.

La OAK-D puede además correr redes chicas adentro. Con eso hicimos un experimento: un filtro que no manda los
cuadros donde no ve personas. Funciona, pero lo probamos un solo día y no medimos a cuántas personas deja de
ver. Viene apagado y ningún resultado lo usa
([detalle](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/contexto/oak-d-integration.md#prefilter-en-2-y-latencia)).

La consola puede grabar el video en vivo y recortar clips.

Cada una usa su protocolo, los dos sobre TCP. La cámara IP usa RTSP y entrega el video comprimido, en H.264;
la plataforma lo descomprime. La OAK-D usa XLink, el de su SDK (DepthAI), y manda los cuadros enteros, a
960×540. A 1080p y 30 por segundo no entraban en la conexión del equipo que usamos
([RT-03](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-03/README.md)).
Comprimirlos habría permitido mantener esa resolución, pero el detector no la aprovecha: reduce cada cuadro a
560 píxeles de ancho. No medimos cuánto le costaría la compresión.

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

**Con la cámara IP, a la latencia por cuadro le falta una parte.** Al descomprimir el video, el programa que lo lee
retiene unos 11 cuadros, y la plataforma les pone la hora recién cuando salen. Son alrededor de 1,1 segundos con el
video secundario y 0,7 con el principal. La demora de la alerta sí los incluye. Lo encontramos después de las pruebas
([RT-06](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-06/README.md),
[cómo evitarlo](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/usage.md#la-fuente)). Con la OAK-D no
pasa, porque manda los cuadros enteros.

**Por qué la latencia por cuadro termina en el detector.** Porque mide cuánto cuesta *ver* un cuadro, que es lo
que cambia con el modelo, el tamaño de la imagen y la placa de video. La regla va aparte: no decide sobre un
cuadro, sino sobre varios segundos. Y lo que tarda en evaluarse casi no pesa: menos de media milésima de segundo
en 95 de cada 100 cuadros ([RT-10](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-10/evals/paridad.json)). Lo que se nota es la espera de 4 o 7 segundos, que es a propósito.

El nombre viene de *Glass-to-Algorithm*, pero no mide lo mismo que en la bibliografía. En el
[artículo que lo define](https://doi.org/10.1109/TMM.2017.2726189) va desde el lente de la cámara hasta que la
imagen queda lista para el algoritmo. Acá va desde que se lee el cuadro hasta que el detector da su resultado.

**Los tramos no se suman.** Cada uno tiene su reloj, y el p95 de uno más el p95 de otro no dan el p95
del total. Las cifras están en [¿Funciona en vivo?](../resultados/README.md#5-funciona-en-vivo).

## Qué haría falta para usarla en una obra

Esto es una propuesta: lo de la última columna no está hecho ni medido.

**La forma de instalarla sería la misma:** una computadora con placa de video en el lugar, que reciba las
cámaras por la red local y mande afuera solo los avisos, que no llevan imagen. El video no saldría de la obra.

**Lo primero no es la instalación, es que vea mejor.** Las otras filas no sirven de nada sin la primera.

| Qué | Hoy | Para una obra |
|---|---|---|
| Ver bien el casco y el chaleco | Siguiendo a cada persona, 137 falsas alarmas en 14 minutos sin nada que avisar ([ALR-08](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-08/README.md)). Casi siempre la prenda estaba puesta y el modelo no la vio, o la vio de a ratos ([ERR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ERR-01/README.md)) | Probar con cámaras más cerca, otro modelo o uno ajustado con imágenes de ese lugar, y volver a medir |
| Varias cámaras | Una por vez. Con el perfil operativo, una sola, a 5 cuadros por segundo, ya usa casi todo lo que el equipo puede analizar: con la cámara a 15 llegó a 5,70 ([RT-05](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/RT-05/README.md)) | Más equipo o un modelo más rápido, y una instancia de los servicios por cámara |
| Funcionar todo el día | Se probó en tomas de un minuto o menos. Si la cámara se corta y no vuelve, la corrida termina y [no sale ningún aviso](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/implementation-status.md#límites-conocidos) | Que se reinicie sola, y una señal de vida que distinga «no pasó nada» de «no hay cámara» |
| Quién puede entrar | Los servicios no piden usuario ni clave: es para [una red de confianza](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/infra/platform/README.md#seguridad) | Usuarios, permisos y comunicación cifrada |
| Quién recibe el aviso | Termina en el servidor MQTT, [escrito para otro programa](03-flujo-de-una-alerta.md#dónde-termina-la-alerta) | Una pantalla o una aplicación para quien supervisa, probada con esas personas |
| Las imágenes de la gente | Los cuadros analizados quedan en la computadora, salvo que se apague esa opción. El [borrado automático](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/usage.md#levantar-el-servicio) existe, pero esta instalación no lo usa | Avisar a las personas, tener permiso y fijar cuánto tiempo se guarda |

**Cómo se empezaría.** Con la plataforma en el lugar, pero sin avisarle a nadie: una persona revisa cada alerta y se
cuenta cuántas son falsas y cuántas faltas se escapan. El límite aceptable se escribe antes de empezar. Recién si
se cumple, se conectan los avisos.

Para un uso comercial hay que mirar además [la licencia de cada modelo](05-metodo-experimental.md#los-modelos-y-sus-licencias).

---

[← 3 · De una detección a una alerta](03-flujo-de-una-alerta.md) · [Inicio](../README.md) ·
[5 · Método experimental →](05-metodo-experimental.md)
