# Números aleatorios que se repiten

`numeros_aleatorios.ipynb`: el código de la lección (Revisar 20 pedidos al azar; Elegir 20 con una semilla; La sorpresa: la misma celda, otros pedidos; Otras formas de elegir al azar; y 2 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 03-simular/01-numeros-aleatorios/numeros_aleatorios.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
