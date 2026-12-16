# Filas, columnas y ejes

`tablas.ipynb`: el código de la lección (Construir la tabla de 6 por 12; Elegir casillas, filas y bloques; Sumar por filas o por columnas; El eje equivocado no da error; Cambiar la forma con reshape y T).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 02-tablas/01-dos-dimensiones/tablas.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
