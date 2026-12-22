# numpy-analisis-datos

Código, datos y prácticas del curso **Ciencia de datos con NumPy** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: los cuadernos y los scripts de cada
lección, ejecutables de principio a fin con los datos de Brújula, y algún extra
para practicar. **No sustituye al curso**: las explicaciones, las capturas y
los retos evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/)
con las extensiones de Python y Jupyter. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en VS Code y elige el entorno del proyecto en tus cuadernos
(*Select Kernel*). Los datos no se suben al repositorio: se descargan, porque
son grandes y siempre salen iguales.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Introducción e instalación | 2 | [`01-introduccion`](01-introduccion/) |
| 2. Arrays | 7 | [`02-arrays`](02-arrays/) |
| 3. Operaciones y broadcasting | 4 | [`03-operaciones`](03-operaciones/) |
| 4. Estadística y números aleatorios | 4 | [`04-estadistica`](04-estadistica/) |
| 5. Integración con pandas y Matplotlib | 2 | [`05-integracion`](05-integracion/) |
| 6. Álgebra lineal | 2 | [`06-algebra-lineal`](06-algebra-lineal/) |
| 7. Avanzado: ficheros, registros y rendimiento | 3 | [`07-avanzado`](07-avanzado/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el código de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso. La lección de instalación no trae carpeta: son
órdenes para tu terminal.

### Extras para practicar

| Módulo | Prácticas | Además |
|---|---|---|
| 1. Introducción e instalación | [`practicas/`](01-introduccion/practicas/) | Sin extras aparte |
| 2. Arrays | [`practicas/`](02-arrays/practicas/) | [`chuleta.md`](02-arrays/chuleta.md) del array |
| 3. Operaciones y broadcasting | [`practicas/`](03-operaciones/practicas/) | [`chuleta.md`](03-operaciones/chuleta.md) de broadcasting y ufuncs |
| 4. Estadística y números aleatorios | [`practicas/`](04-estadistica/practicas/) | [`chuleta.md`](04-estadistica/chuleta.md) y [`plantillas/simulador.py`](04-estadistica/plantillas/simulador.py) |
| 5. Integración con pandas y Matplotlib | [`practicas/`](05-integracion/practicas/) | [`chuleta.md`](05-integracion/chuleta.md) de las dos bibliotecas |
| 6. Álgebra lineal | [`practicas/`](06-algebra-lineal/practicas/) | [`chuleta.md`](06-algebra-lineal/chuleta.md) de `np.linalg` |
| 7. Avanzado | [`practicas/`](07-avanzado/practicas/) | [`chuleta.md`](07-avanzado/chuleta.md) y [`plantillas/cargar_arrays.py`](07-avanzado/plantillas/cargar_arrays.py) |

Las prácticas son nuevas: distintas de los ejemplos de las lecciones y de los
retos evaluables. El enunciado está al principio de cada `practica_N.py` y las
comprobaciones del final fallan hasta que las resuelves. Su solución está en
`practicas/soluciones/`. Las plantillas son piezas enteras para llevar a tu
propio proyecto, con sus pruebas en `pruebas/`.

### Módulo 1. Introducción e instalación

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Introducción a NumPy y el ecosistema científico de Python | [`01-que-es-numpy`](01-introduccion/01-que-es-numpy/) | `que_es_numpy.ipynb` |
| Instalación de NumPy | Sin carpeta | Solo las órdenes de instalación |

### Módulo 2. Arrays

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Creación de arrays | [`01-creacion-de-arrays`](02-arrays/01-creacion-de-arrays/) | `primer_array.ipynb` |
| Propiedades y atributos de arrays | [`02-propiedades-y-atributos`](02-arrays/02-propiedades-y-atributos/) | `atributos_arrays.ipynb` |
| Indexación y segmentación | [`03-indexacion-y-segmentacion`](02-arrays/03-indexacion-y-segmentacion/) | `indexacion_segmentacion.ipynb` |
| Datos que faltan con nan | [`04-valores-faltantes`](02-arrays/04-valores-faltantes/) | `valores_faltan.ipynb` |
| Filas, columnas y ejes | [`05-filas-columnas-y-ejes`](02-arrays/05-filas-columnas-y-ejes/) | `tablas.ipynb` |
| Modificación de arrays | [`06-modificacion-de-arrays`](02-arrays/06-modificacion-de-arrays/) | `modificacion_arrays.ipynb` |
| Copias, vistas y memoria | [`07-copias-y-vistas`](02-arrays/07-copias-y-vistas/) | `copias_vistas.ipynb` |

### Módulo 3. Operaciones y broadcasting

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Operaciones matemáticas con arrays | [`01-operaciones-con-arrays`](03-operaciones/01-operaciones-con-arrays/) | `operaciones_arrays.ipynb` |
| Broadcasting | [`02-broadcasting`](03-operaciones/02-broadcasting/) | `porcentajes.ipynb` |
| Funciones universales | [`03-funciones-universales`](03-operaciones/03-funciones-universales/) | `ufuncs.ipynb` |
| Comparar, acumular y ordenar | [`04-comparar-acumular-ordenar`](03-operaciones/04-comparar-acumular-ordenar/) | `comparar.ipynb` |

### Módulo 4. Estadística y números aleatorios

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Estadística descriptiva | [`01-estadistica-descriptiva`](04-estadistica/01-estadistica-descriptiva/) | `estadistica_descriptiva.ipynb` |
| Números aleatorios que se repiten | [`02-numeros-aleatorios`](04-estadistica/02-numeros-aleatorios/) | `numeros_aleatorios.ipynb` |
| Cuánto puede variar una media | [`03-remuestrear`](04-estadistica/03-remuestrear/) | `remuestreo.ipynb` |
| Simular una campaña | [`04-simular-campana`](04-estadistica/04-simular-campana/) | `campana.ipynb` |

### Módulo 5. Integración con pandas y Matplotlib

| Lección | Carpeta | Qué lleva |
|---|---|---|
| De NumPy a pandas | [`01-de-numpy-a-pandas`](05-integracion/01-de-numpy-a-pandas/) | `numpy_pandas.ipynb` |
| Integración con Matplotlib | [`02-integracion-con-matplotlib`](05-integracion/02-integracion-con-matplotlib/) | `matplotlib.ipynb` |

### Módulo 6. Álgebra lineal

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Operaciones de álgebra lineal | [`01-operaciones-algebra-lineal`](06-algebra-lineal/01-operaciones-algebra-lineal/) | `algebra_lineal.ipynb` |
| Sistemas de ecuaciones lineales | [`02-sistemas-de-ecuaciones`](06-algebra-lineal/02-sistemas-de-ecuaciones/) | `sistemas_ecuaciones.ipynb` |

### Módulo 7. Avanzado: ficheros, registros y rendimiento

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Entrada y salida de datos | [`01-entrada-y-salida`](07-avanzado/01-entrada-y-salida/) | `entrada_salida.ipynb` |
| Arrays estructurados | [`02-arrays-estructurados`](07-avanzado/02-arrays-estructurados/) | `arrays_estructurados.ipynb` |
| Memoria y velocidad en arrays grandes | [`03-rendimiento`](07-avanzado/03-rendimiento/) | `rendimiento.ipynb` |

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 02-arrays/03-indexacion-y-segmentacion/indexacion_segmentacion.ipynb > /dev/null
```

Y los scripts, desde la carpeta del repositorio:

```bash
uv run python 07-avanzado/plantillas/cargar_arrays.py
```

Cuatro detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Algunos cuadernos guardan su resultado o
  dibujan gráficos. Esos ficheros no están en el repositorio: `.gitignore` los
  deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan a leer un mensaje de
  error, y en el curso esas celdas fallan. Aquí el error se captura con `try` y
  `except`, se escribe su tipo y su motivo, y el cuaderno llega al final.
- **Los números aleatorios.** Las simulaciones usan semilla, así que dan
  siempre el mismo resultado en tu equipo y en el de los demás.

Ningún ejemplo de este repositorio llama a un modelo ni a una API de pago, así
que ejecutarlo todo no gasta saldo.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos, ejecuta todos los cuadernos y todos los
scripts del repositorio, y pasa las pruebas de las plantillas. Las prácticas,
que se rellenan a mano, solo se comprueban de que compilan; lo que se ejecuta es
su solución.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que
trae el zip, explica qué hay en cada fichero.

| Fichero | Qué es |
|---|---|
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `lineas_pedido.csv` | Los productos de cada pedido |
| `productos.csv` | Catálogo: categoría, precio y coste |
| `clientes.csv` | Clientes: ciudad, fecha de alta y captación |
| `opiniones.csv` | Puntuación de 1 a 5 de algunos pedidos |
| `exportacion_pedidos.csv` | Una exportación sin limpiar, con sus errores |

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final del curso. Eso está en el
campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.