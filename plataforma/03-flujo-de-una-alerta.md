# 3 · De una detección a una alerta

## Los pasos

**1. Se detecta, cuadro por cuadro.** El plano de medios publica una caja por cada persona, casco y
chaleco que encuentra, con su confianza. Es lo único que dice el detector: todavía no hay ninguna
noción de riesgo.

**2. Se ve qué le falta a cada persona.** En cada cuadro, el plano de control busca un casco en la
parte alta de cada persona y un chaleco en su torso. Si no lo encuentra, anota una falta. Por eso un
casco que el detector no ve cuenta igual que uno que no está, y ahí nace la mayoría de las
[falsas alarmas en obra real](../resultados/README.md#6-qué-pasa-en-obra-real).

Hay otra forma: pedirle al modelo la infracción misma, «persona sin casco». Se probaron las dos, y
también sumarlas ([qué dio](../resultados/README.md#3-cómo-conviene-expresar-la-infracción)). En el
informe se llaman E-IND, E-DIR y E-HYB.

**3. Se lleva la cuenta del tiempo.** Hay dos lecturas de la misma regla, y cada corrida declara cuál
usa:

- **Por escena**, una sola cuenta para todo el cuadro. Alcanza cuando hay una persona.
- **Por sujeto**, una cuenta para cada persona. Para eso hay que saber que la de este cuadro es la
  misma del anterior, y de eso se ocupa un algoritmo de seguimiento, BoT-SORT. Lo agrega el plano de
  control: el detector y sus datos no cambian.

**4. Se confirma.** Un cuadro suelto nunca alcanza. La falta de casco se confirma a los **4 segundos**
y la de chaleco, a los **7**. En ese momento sale la alerta, una sola vez: mientras la falta siga, no
se repite.

Si en el medio el detector ve el casco un instante, la cuenta no vuelve a cero. Para darlo por puesto
tiene que verlo 2 segundos seguidos, o 3 si es el chaleco. Ahí el episodio se cierra, y si la falta
vuelve empieza otro. Eso absorbe los parpadeos del detector, pero también explica muchas falsas
alarmas: un casco puesto que se ve de a ratos no alcanza a cortar la cuenta. Y hace que una misma falta pueda
tener más de una alerta, si el detector cree ver el casco unos segundos y después lo pierde: en los clips del
rodaje se repitieron 8.

**5. Se avisa.** La alerta pasa al servicio de distribución, que la publica en el momento. La excepción:
si en los últimos 30 segundos ya avisó la misma falta en la misma cámara, la anota y no la envía, para
no llenar de mensajes a quien los recibe. Por eso puede haber más alertas que avisos.

## Los estados de una falta

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../evidencia/figuras/fig-e-maquina-de-estados-oscuro.svg">
  <img alt="Los cinco estados de una falta: en regla; confirmando, mientras corre la cuenta; alerta, cuando se sostiene 4 segundos sin casco o 7 sin chaleco; sigue la alerta, sin volver a avisar; y resuelta. Abajo, un episodio en el tiempo" src="../evidencia/figuras/fig-e-maquina-de-estados.svg">
</picture>

**Figura E.** Los cinco estados por los que pasa una falta y, abajo, un episodio en el tiempo, como
esquema sin escala. Una falta que se corrige antes de tiempo se resuelve sin avisar. Una que vuelve es otro
episodio, con otra alerta. Los nombres chicos son los del código. La pantalla de demostración usa los grandes,
con una diferencia: mientras la alerta sigue abierta dice «alerta» y, cuando el casco o el chaleco vuelve a
verse, «resolviendo». El informe los llama inactivo, candidato, confirmado, sostenido y resuelto (Figura 4.3).

## Dónde termina la alerta

El aviso sale por **MQTT**, un protocolo de mensajería: un programa publica en un canal de un
servidor intermediario, el *broker*, y el servidor se lo pasa a quien esté suscripto. La falta de
casco va al canal `eovrt/alerts/high` y la de chaleco, a `eovrt/alerts/medium`.

El mensaje es un texto con formato (JSON), sin fotos ni video. Dice qué pasó y con qué gravedad
(`condition_id`, `severity`), en qué cámara o video (`source_id`), sobre qué persona o escena
(`subject_key`), en qué momento (`media_timestamp_ms` y, en vivo, `confirmed_wall_ms`), un resumen
corto (`summary_text`) y de qué corrida salió.

Está escrito para otro programa, no para leerlo directo. Un resumen, por ejemplo, es
`[high] CR-01 confirmada en camara-1 (sujeto CR-01:camara-1)`. Quiere decir: gravedad alta, persona sin
casco, en la cámara 1. Traducirlo para quien lo recibe le toca a la aplicación que se conecte.

**Ahí termina.** Un celular, una sirena o una pantalla de avisos pueden suscribirse al canal, pero el
proyecto no los incluye. Para comprobar la entrega, la consola sí se suscribe en sus pantallas de
demostración y muestra [el mensaje tal como llegó](../evidencia/consola/README.md#el-aviso-tal-como-llega).

«Entregado» quiere decir que el servidor lo recibió, no que alguien lo leyó. Si no responde, hay tres
intentos, separados por medio segundo. Un registro en disco evita volver a publicar un aviso ya
entregado cuando se distribuyen otra vez las mismas alertas
([el detalle](https://github.com/simonll4/e-ovrt-vdp-alert-distribution/blob/main/README.md#dónde-termina-una-alerta)).

## Cómo se ve

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../evidencia/figuras/fig-c-alerta-confirmada-anotada-oscuro.png">
  <img alt="Una persona con chaleco y sin casco, marcada por el sistema; arriba, el aviso de alerta; abajo, la línea de tiempo del episodio: 4 segundos de espera, la alerta y el cierre" src="../evidencia/figuras/fig-c-alerta-confirmada-anotada.png">
</picture>

**Figura C** (Figura 4.6 del informe). Un fotograma del clip `a_p1_c04` del rodaje, a los 8,5 s, con
la alerta ya confirmada:

1. el aviso: persona sin casco, gravedad alta, confirmada a los 7,3 s;
2. la persona, sobre la que se mira la falta: lleva chaleco y no lleva casco;
3. el casco, que quedó sobre el escritorio. En este cuadro el detector no lo marca. En otros sí, y a
   veces cae dentro de la zona donde se busca un casco puesto, pero nunca durante los 2 segundos
   seguidos que darían la falta por terminada;
4. la espera: entre que se ve la falta y la alerta pasan 4 segundos. Después sigue el mismo episodio, sin
   volver a avisar, hasta que se cierra a los 28,7 s.

---

[← 2 · Arquitectura](02-arquitectura.md) · [Inicio](../README.md) ·
[4 · Dos escenarios →](04-escenarios-dbe-ebe.md)
