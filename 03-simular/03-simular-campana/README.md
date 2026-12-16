# Simular una campaña

`campana.ipynb`: el código de la lección (Una campaña, una pregunta; El margen de hoy; El punto de equilibrio; Diez mil escenarios; y 2 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 03-simular/03-simular-campana/campana.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
