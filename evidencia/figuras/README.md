# Las figuras

Las figuras de estas páginas, con sus archivos y el script que dibuja cada una. Tres son las del informe,
vueltas a dibujar para leerse en pantalla: la A es su Figura 4.5; la C, la 4.6; y la E, la 4.3, acá con los
estados en castellano.

| Figura | Qué muestra | Dónde se usa | Archivos |
|---|---|---|---|
| **A** | Los tres servicios, la consola, los dos canales por los que se hablan y el orden en que arrancan | [Arquitectura](../../plataforma/02-arquitectura.md) | [claro](fig-a-vista-de-procesos.svg) · [oscuro](fig-a-vista-de-procesos-oscuro.svg) · [PNG](fig-a-vista-de-procesos.png) |
| **C** | Un cuadro de video con una alerta confirmada, y cuatro llamadas que lo explican | [Inicio](../../README.md) · [Flujo de una alerta](../../plataforma/03-flujo-de-una-alerta.md#cómo-se-ve) | [claro](fig-c-alerta-confirmada-anotada.png) · [oscuro](fig-c-alerta-confirmada-anotada-oscuro.png) · [sin llamadas](fig-c-alerta-confirmada.png) · [el cuadro original](fig-c-alerta-confirmada-completa.png) |
| **D** | Cuánto se pierde mirando menos cuadros por segundo, por escena y por sujeto | [Resultados](../../resultados/README.md#5-funciona-en-vivo) | [claro](fig-d-f1-segun-cuadros.svg) · [oscuro](fig-d-f1-segun-cuadros-oscuro.svg) · [PNG](fig-d-f1-segun-cuadros.png) |
| **E** | Los cinco estados por los que pasa una falta, y un episodio en el tiempo | [Flujo de una alerta](../../plataforma/03-flujo-de-una-alerta.md) | [claro](fig-e-maquina-de-estados.svg) · [oscuro](fig-e-maquina-de-estados-oscuro.svg) · [PNG](fig-e-maquina-de-estados.png) |

**Dos son de la etapa de desarrollo** y no muestran los resultados finales:

| Figura | Qué muestra | Dónde se usa | Archivos |
|---|---|---|---|
| **B** | Lo mismo que la D, con las mediciones de entonces | [Etapa de desarrollo](../../resultados/etapa-de-desarrollo.md#4-el-costo-del-tiempo-real-densidad-de-evidencia) | [claro](fig-b-calidad-vs-densidad.svg) · [oscuro](fig-b-calidad-vs-densidad-oscuro.svg) · [PNG](fig-b-calidad-vs-densidad.png) |
| **F** | Hasta dónde se alcanza a ver un chaleco, según el tamaño de la persona, la luz y lo que la tapa | [Etapa de desarrollo](../../resultados/etapa-de-desarrollo.md#5-obra-real-no-guionada-13-clips-de-internet) | [claro](fig-f-frontera-juzgabilidad.svg) · [oscuro](fig-f-frontera-juzgabilidad-oscuro.svg) · [PNG](fig-f-frontera-juzgabilidad.png) |

## Para no leerlas mal

- **A.** El control arranca primero, después la distribución y al final los medios. Así, quien escucha ya
  está listo cuando alguien empieza a hablar.
- **C.** El casco de la llamada 3 está sobre el escritorio, no puesto. En esta imagen el detector no lo
  marca.
- **D.** La ventaja de seguir a cada persona está en los cuatro ritmos, pero es firme en dos: en los otros
  el intervalo toca el cero.
- **E.** Si la falta vuelve después de resolverse, pasa otra vez a «confirmando», no a «en regla»: es otro
  episodio.

## De dónde sale cada una

- **A y E** se dibujan desde el diseño: la arquitectura y los estados que define el plano de control.
- **C** parte de un cuadro del clip `a_p1_c04`, del rodaje propio, con las cajas que dibujó el programa de
  `defensa/` de `e-ovrt-vdp-experimental-setup`. El script agrega las llamadas y cambia la barra de tiempo del
  video por una línea a escala, con los tiempos que registró la prueba
  [ALR-01](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/ALR-01/README.md).
- **D** lee los resultados de ocho pruebas y los intervalos de
  [DEN-07](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/main/results/gen2/DEN-07/README.md). **Falla** si
  la ventaja publicada no es la resta de los dos F1.
- **B** lee las ocho campañas equivalentes de la etapa de desarrollo, con el mismo control.
- **F** lleva sus datos escritos en el script: salen de tablas de análisis que no tienen archivo propio.

## Volver a dibujarlas

```bash
pip install matplotlib pyyaml
cd evidencia/figuras/scripts
python3 fig_a_vista_de_procesos.py
python3 fig_b_calidad_vs_densidad.py
python3 fig_c_alerta_anotada.py
python3 fig_d_f1_segun_cuadros.py
python3 fig_e_maquina_de_estados.py
python3 fig_f_frontera_juzgabilidad.py
```

La B y la D necesitan el repositorio `e-ovrt-vdp-experimental-setup` clonado al lado de éste, en la carpeta `e-ovrt_experimental-setup`, o la variable
`EOVRT_RESULTS` con la ruta de su carpeta `results/`. La C lo usa, si está, para comprobar sus tiempos.
Si los datos no cambiaron, los archivos salen idénticos. Hacen falta las fuentes Lato y Ubuntu Mono: sin
ellas cambia el aspecto, no el contenido.

**El estilo común** está en [`scripts/estilo.py`](scripts/estilo.py): cambiarlo ahí cambia todas. Cada
figura dibujada sale en dos versiones, clara y oscura, y GitHub muestra la que corresponde al tema del
lector. En la B y la D, el azul es la lectura por escena y el naranja, la lectura por sujeto.

---

[← Etapa de desarrollo](../../resultados/etapa-de-desarrollo.md) · [Inicio](../../README.md) ·
[La consola →](../consola/README.md)
