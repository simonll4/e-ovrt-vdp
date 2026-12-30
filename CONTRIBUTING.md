# Cómo se escribe en este repositorio

Este repositorio es la cara pública del proyecto y **la única referencia externa que cita el informe**. Lo
lee gente que no participó del trabajo. Seis reglas:

1. **Que se entienda sin haber estado.** Oraciones cortas y palabras comunes. Primero la conclusión,
   después el detalle. Todo término técnico se explica la primera vez o está en el
   [glosario](glosario.md).
2. **Autocontenido hacia afuera.** No se referencia ningún documento de trabajo interno del equipo:
   bitácoras, registros de decisión, identificadores de hallazgos ni rutas de una máquina. Solo se cita
   este repositorio, los cinco públicos de código, el informe y la bibliografía. Para quien viene de
   afuera, cualquier otra cosa es un enlace muerto.
3. **Ninguna cifra sin su fuente.** Cada fila con una cifra de resultado enlaza a la prueba de donde sale,
   en `results/` o `finetuning/` de `e-ovrt-vdp-experimental-setup`. Este repositorio muestra cifras; no las
   produce.
4. **Sin binarios pesados.** Sí: figuras, capturas de la consola y el PDF del informe. No: videos,
   documentos `.docx`, conjuntos de datos, pesos de modelos ni corridas.
5. **Un solo nombre por cosa**, el del informe y el [glosario](glosario.md): *perfil operativo*, *por
   escena* y *por sujeto*, *estado por persona* y *alerta por episodio*, *resultados finales* y *etapa de
   desarrollo*.
6. **Lo que el informe declara sin redistribución no se redistribuye por ningún canal**: ni acá ni en la
   carpeta de evidencia con acceso autorizado. Hoy son los 13 clips de internet y las imágenes de CHV y de
   la copia de MOCS (Anexo F). Quien abra un canal nuevo repite la exclusión ahí: citar la fuente no es
   permiso para redistribuir.

**Cómo se cuentan los resultados.** Cada número es el dato de una combinación —ese modelo, esas palabras,
esos umbrales, esas imágenes—, no un aprobado o un desaprobado. Lo que salió mal se cuenta igual que lo que
salió bien.

## Antes de publicar un cambio

```bash
python3 herramientas/verificar.py              # tiene que decir: OK: 0 violaciones
python3 -m pytest herramientas/tests -q        # las pruebas del verificador
```

El verificador comprueba las reglas 2 y 3, que cada enlace lleve a un archivo y a un apartado que existen, y
que no falte ninguna imagen. Las demás las cuida quien escribe. Una línea puntual se exime con
`<!-- verificar:permitir -->` al final.

## Dónde se cambia cada cosa

| Si cambia… | Se toca |
|---|---|
| un resultado | primero `results/` en `e-ovrt-vdp-experimental-setup`; después, [`resultados/`](resultados/README.md) y las cifras de la [portada](README.md) |
| la explicación de un término de la consola | el texto de la consola en `e-ovrt-vdp-experimental-setup`, y se vuelve a exportar [`como-leer.md`](evidencia/consola/como-leer.md), que no se edita a mano |
| una figura | su script, en [`evidencia/figuras/scripts/`](evidencia/figuras/README.md#volver-a-dibujarlas) |
| un comando para instalar o probar | el `README` del repositorio de código, y el resumen de [`repositorios/`](repositorios/README.md) |
