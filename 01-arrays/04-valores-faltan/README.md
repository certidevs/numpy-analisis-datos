# Datos que faltan con nan

`valores_faltan.ipynb`: el código de la lección (La pregunta: el total de la semana sale nan; Encontrar los huecos; Sumar sin los huecos; Rellenar el hueco; y 2 secciones más).

Ábrelo en VS Code con el entorno del proyecto (*Select Kernel*) y ejecuta las
celdas en orden, o compruébalo sin abrirlo:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-arrays/04-valores-faltan/valores_faltan.ipynb > /dev/null
```

Lee los CSV de `datos/`, que se descargan con `uv run python datos/descargar.py`.
La explicación paso a paso está en la lección del curso.
