# Plantillas del módulo

`simulador.py` es un esqueleto para llevar a tu proyecto: lee las ventas,
simula cuánto puede variar la media del importe y deja un informe de texto y un
CSV con las medias en `informes/`. Ejecutado tal cual funciona. Cambia lo que
marca `# Cambia esto`.

```bash
uv run python 04-estadistica/plantillas/simulador.py
```

Sus pruebas están en `pruebas/` y no necesitan los datos del curso:

```bash
uv run pytest 04-estadistica/plantillas/pruebas
```
