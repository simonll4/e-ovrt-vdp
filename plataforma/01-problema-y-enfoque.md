# 1 · El problema y el enfoque

## El riesgo que se mira

En una obra se ve a simple vista si una persona lleva puestos el casco y el chaleco de alta
visibilidad. Lo difícil es estar siempre mirando. La plataforma se concentra en esas dos faltas:

| Código | Qué es | Gravedad |
|---|---|---|
| **CR-01** | Persona sin casco | alta |
| **CR-02** | Persona sin chaleco de alta visibilidad | media |

Se eligieron porque se pueden observar en video, son frecuentes en el día a día de una obra y
tienen consecuencias de gravedad distinta. El informe describe otras cuatro condiciones, sobre
trabajo en altura, maquinaria y zonas restringidas, que quedaron diseñadas y no se evaluaron.

El sistema señala algo para que una persona lo revise. No decide si se cumple una norma y no
identifica a nadie.

## Por qué un modelo al que se le escribe qué buscar

Un detector común reconoce la lista de cosas para la que fue entrenado. Agregarle una exige juntar
fotos, marcarlas a mano y volver a entrenar. Un detector *open-vocabulary*, de vocabulario abierto,
recibe escrito lo que tiene que buscar —`person`, `helmet`, `vest`—, y con otra palabra busca otra
cosa.

Esa capacidad es lo que este trabajo pone a prueba. La apuesta **no** es que reconozca cascos mejor
que un modelo entrenado solo para eso. Es medir qué da hoy un detector así, sin que el proyecto lo
haya entrenado con imágenes de obra, y cuánto le agrega la plataforma que lo rodea.

## La hipótesis de la plataforma

Ver a alguien sin casco en un cuadro no es una alerta: el detector puede perder el casco un
instante. Entre una cosa y la otra hay que saber de quién es la falta, esperar a que se sostenga,
confirmarla y decidir cómo se avisa. Ese tramo es la plataforma, y es lo que este trabajo diseña,
construye y mide; no solamente el detector.

## Qué se mide

| Qué se mira | La pregunta |
|---|---|
| **Imágenes sueltas** | ¿Qué ve el detector? |
| **El estado de cada persona** | En un cuadro, ¿se sabe quién está sin casco o sin chaleco? |
| **Las alertas** | ¿Coinciden con las infracciones que anotó una persona mirando el video? |
| **En vivo** | ¿Sigue funcionando con una cámara y a su ritmo? ¿Cuánto tarda? |

Cómo se midió cada una está en [5 · Método experimental](05-metodo-experimental.md), y qué dio, en
[los resultados](../resultados/README.md).

---

[Inicio](../README.md) · [2 · Arquitectura →](02-arquitectura.md)
