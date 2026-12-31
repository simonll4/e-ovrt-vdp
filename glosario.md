# Glosario

**Las palabras y las siglas de este repositorio, cada una en una o dos frases.** El vocabulario
completo, con el nombre que tiene cada cosa en el código, está en
[cómo leer la consola](evidencia/consola/como-leer.md).

[Qué se quiere avisar](#qué-se-quiere-avisar) · [Cómo lo hace el sistema](#cómo-lo-hace-el-sistema) ·
[Con qué se midió](#con-qué-se-midió) · [Los números](#los-números) ·
[Las partes](#las-partes-de-la-plataforma) · [Los códigos](#los-códigos)

## Qué se quiere avisar

| Palabra | Qué quiere decir |
|---|---|
| **EPP** | Elementos de protección personal. Acá se miran dos: el casco y el chaleco de alta visibilidad. |
| **CR-01** | Persona sin casco. La alerta se confirma cuando la falta dura 4 segundos. |
| **CR-02** | Persona sin chaleco de alta visibilidad. Se confirma a los 7 segundos. |
| **Episodio** | Una infracción con principio y fin en el video. Es lo que hay que avisar, una sola vez. |
| **Falsa alarma** | Una alerta que no corresponde a ninguna infracción de la referencia, o que sale antes o después de tiempo. Para ser un acierto tiene que salir entre 4 y 10 segundos después de que empieza la falta de casco, o entre 7 y 20 si es de chaleco, con medio segundo de tolerancia. Si sale durante una falta anotada demasiado corta para avisar, se cuenta aparte; con la configuración de la plataforma no pasó nunca. |
| **Aviso repetido** | Una alerta más sobre un episodio ya avisado a tiempo: el sistema lo había dado por terminado, pero la falta seguía. Se cuenta aparte y no es falsa alarma. El informe lo llama *re-alerta*. No confundir con las 38 «de más» de obra real: ahí no había ningún episodio que avisar, así que sí son falsas alarmas. |

## Cómo lo hace el sistema

| Palabra | Qué quiere decir |
|---|---|
| **Cuadro** | Una de las imágenes sueltas que forman un video. En un segundo de video grabado hay 25 o 30. |
| **Clip** | Un recorte de video, de unos segundos a unos minutos. |
| **Toma** | Una grabación o una prueba con cámara de principio a fin, con un guion. |
| **Modelo** | El programa ya entrenado que busca objetos en una imagen. Acá también se le dice *detector*. |
| **Detección** | Algo que el modelo cree ver en un cuadro: qué es, dónde está y con cuánta confianza. |
| **Confianza** | Qué tan seguro está el modelo de una detección, de 0 a 1. No es una probabilidad de acierto. |
| **Evento** | El mensaje con todas las detecciones de un cuadro. Es lo que un servicio le pasa al otro. |
| **Corrida** | Una ejecución del sistema sobre un video, unas fotos o una cámara, con una configuración fija. |
| ***Open-vocabulary*** | De vocabulario abierto: un detector al que se le escribe qué buscar, en lugar de entrenarlo para una lista fija de cosas. |
| ***Prompt*** | Las palabras que se le dan al detector. La plataforma usa tres: `person`, `helmet` y `vest`. |
| **Umbral** | La confianza mínima para tener en cuenta algo que el detector cree ver. |
| **Deducir la falta (E-IND)** | Buscar por separado a la persona, el casco y el chaleco, y ver qué le falta a cada una. Es lo que hace la plataforma. |
| **Pedirla directamente (E-DIR)** | Escribirle al detector la infracción misma, como «persona sin casco». |
| **Sumar las dos (E-HYB)** | Dar por cierta la falta si la marca cualquiera de las dos formas. |
| **Por escena** | El sistema mira el cuadro entero y lleva una sola cuenta para todos los que aparecen. Alcanza cuando hay una persona. |
| **Por sujeto** | Sigue a cada persona y le lleva la cuenta por separado. |
| **BoT-SORT** | El algoritmo que sigue a las personas: decide que la de este cuadro es la misma del anterior. No reconoce quién es. |
| **Perfil operativo** | El modelo que la plataforma usa por defecto, Grounding DINO tiny, elegido con un criterio escrito antes de medir. |
| **Perfiles de contraste** | Los otros tres, medidos para comparar: Grounding DINO base, YOLOE-26s y YOLOE-26x. |

## Con qué se midió

| Palabra | Qué quiere decir |
|---|---|
| **Rodaje** | 34 clips propios, que los autores actuaron con un guion en un espacio interior. No es una obra. |
| **Obra real** | 13 clips de la construcción de un hospital, publicados en internet por terceros. Nadie actuó para el proyecto. |
| **`bench_v3`** | El banco de 6.477 imágenes, de tres fuentes, con que se mide qué detecta cada modelo. |
| **CHV y SHEL5K** | Dos de esas fuentes: conjuntos públicos de fotos, armados por otros autores. El primero aporta sobre todo chalecos; el segundo, cascos y cabezas descubiertas. |
| **Referencia (GT)** | Lo que una persona anotó mirando el video: dónde está cada uno, qué lleva puesto y cuándo empieza y termina cada infracción. Contra eso se comparan las alertas. *GT* viene de *ground truth*. |
| **Pre-registro** | Escribir, antes de correr una prueba, qué se va a medir y qué se espera. Evita acomodar la pregunta al resultado. |
| **Campaña final** | Las 55 pruebas de octubre y noviembre de 2026. Son los resultados vigentes. |
| **Etapa de desarrollo** | Lo medido antes, de julio a septiembre de 2026, para construir y elegir. Se conserva como historia. |
| **Repetición / medición nueva** | Repetición: ya se sabía qué tenía que dar, y la prueba comprobó que en el equipo final da lo mismo (la evidencia la llama «idéntica»). Medición nueva: no había una igual con que compararla («otra combinación»). |
| **Ajuste fino** | Seguir entrenando con datos propios un modelo que ya venía entrenado. Se probó dos veces y no se adoptó. |
| **GO / NO-GO** | Si algo cumplió, o no, todo lo que se le exigía antes de medir. |
| **Pesos** | El archivo con lo que un modelo aprendió: millones de números. Sin él, el modelo no detecta nada. |
| **Commit y tag** | Un *commit* es una versión guardada de los archivos, con su fecha y su autor. Un *tag* le pone nombre a una, para volver a encontrarla. |

## Los números

| Palabra | Qué quiere decir |
|---|---|
| **Precisión** | De lo que el sistema avisó, qué parte era cierto. |
| ***Recall*** | De lo que tenía que avisar, qué parte avisó. |
| **F1** | Junta precisión y *recall* en un número de 0 a 1. Con 1 no se escapa ni sobra nada. En las alertas se suman los aciertos, las falsas alarmas y las infracciones perdidas de todos los clips que tienen alguna infracción, y se calcula una sola vez (promedio *micro*); las falsas alarmas de los otros clips van aparte. |
| **AP50 y mAP50** | Qué tan bien encuentra un modelo un tipo de objeto en imágenes, de 0 a 1. Un acierto pide que la caja del modelo y la anotada se superpongan en la mitad o más (IoU de 0,5). Entre fuentes, se promedia según cuántos objetos anotados tiene cada una. El mAP50 es el promedio de los cuatro tipos. |
| **Intervalo del 95 %** | Entre qué valores cae una diferencia 95 de cada 100 veces, cuando se repite la cuenta sorteando los clips. Si no toca el cero, acá se dice que es *firme*. |
| **SDR** | Cobertura del episodio: qué parte de su duración quedó cubierta por la detección de la falta. Un corte de un solo cuadro no la interrumpe. |
| **fps** | Cuadros por segundo. Dice cuántos se analizan, no [cuánto tarda cada uno](plataforma/04-escenarios-dbe-ebe.md#qué-pasa-cuando-el-detector-no-da-abasto). |
| **Tiempo real** | Acá: analizar una cámara en vivo a 5 cuadros por segundo, sin que el atraso crezca y con un máximo para el aviso, de 10 segundos sin casco y 20 sin chaleco. No es que el aviso salga al instante: la regla espera a propósito 4 segundos sin casco, o 7 sin chaleco. |
| **Mediana, p50 y p95** | La mediana, o p50, es el valor del medio: la mitad de los casos dio eso o menos. El p95, lo mismo con 95 de cada 100. |
| **G2A** | Latencia por cuadro: desde que la plataforma lee un cuadro hasta que el detector termina de analizarlo. Incluye la espera en la cola, si la hay. No cuenta lo que tarda en llegar desde la cámara ni lo que sigue, que es la regla y el aviso ([por qué](plataforma/04-escenarios-dbe-ebe.md#cómo-se-mide-el-tiempo)). |
| **De la captura al resultado** | Desde que la cámara toma el cuadro hasta que está analizado. Incluye el viaje y la espera. |
| **Huella (SHA-256)** | Un código que cambia si el archivo cambia. Sirve para comprobar que es el mismo. |

## Las partes de la plataforma

| Palabra | Qué quiere decir |
|---|---|
| **Plano de medios** | El servicio que recibe el video y detecta. |
| **Plano de control** | El que aplica las reglas y confirma la alerta. |
| **Distribución** | El que entrega el aviso. |
| **Consola web** | La pantalla desde donde se maneja todo y se recorren los resultados. |
| **Contenedor** | Un programa empaquetado con todo lo que necesita, para que arranque igual en cualquier equipo. Se usa Docker. |
| **Bus** | El canal interno por el que viajan las detecciones y las alertas entre los servicios, en vivo. |
| **MQTT** | Un protocolo de mensajería. Un programa publica en un canal de un servidor intermediario, el *broker*, y el servidor se lo pasa a quien esté suscripto. |
| **DBE** | *Dataset-Based Evaluation*: evaluar en diferido, sobre videos o imágenes guardados. |
| **EBE** | *Environment-Based Evaluation*: evaluar en vivo, con una cámara. |
| **OAK-D** | La cámara de la demostración, conectada por red. Es programable: la plataforma le carga qué capturar y cómo. Usa un protocolo propio, XLink. |
| **RTSP** | El protocolo con que transmiten las cámaras IP comunes. Acá va sobre TCP, para que no se pierdan partes de la imagen. |

## Los códigos

**De las pruebas.** Las letras dicen de qué trata cada una: IMG, imágenes · EXT, clases nuevas ·
PER, estado de cada persona · ALR, alertas en los clips · DEN, menos cuadros por segundo · RT, en
vivo · DIST, envío del aviso · ERR, causas de error · SEG, identidad de cada persona · VIS, cuadros
anotados · GT, la referencia · INT, integridad de los datos · PLAT, el equipo.

**De los clips.** `a_p1_c04` es del rodaje: guion 1, clip 4. `v06_c01` es de obra real: video 6,
recorte 1.

**De la etapa de desarrollo.** Aparecen en [su página](resultados/etapa-de-desarrollo.md) y en las
figuras B y F: T1 es la lectura por escena y G1, la lectura por sujeto; D1, pedir la infracción
directamente; H1, sumar las dos formas; R1 a R6, lo mismo con menos cuadros por segundo. «Nivel A»
es el estado por persona y «Nivel B», la alerta por episodio. T1 y T2 nombran además a los dos
ajustes finos, que son otra cosa.

---

[Inicio](README.md) · [Resultados](resultados/README.md) ·
[Cómo funciona](plataforma/01-problema-y-enfoque.md)
