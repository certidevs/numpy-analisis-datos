# numpy-analisis-datos

Código, datos y prácticas del curso **NumPy para análisis de datos** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: los cuadernos de cada lección,
ejecutables de principio a fin con los datos de Brújula, y algún extra para
practicar. **No sustituye al curso**: las explicaciones, las capturas y los
retos evaluables están en el campus.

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
| 1. Calcular sin bucles | 4 | [`01-arrays`](01-arrays/) |
| 2. Tablas de números | 4 | [`02-tablas`](02-tablas/) |
| 3. Simular escenarios | 4 | [`03-simular`](03-simular/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el cuaderno de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

### Módulo 1. Calcular sin bucles

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Tu primer array | `01-primer-array` | `primer_array.ipynb` |
| Operar con columnas enteras | `02-operaciones-tipos` | `operaciones_tipos.ipynb` |
| Elegir y filtrar valores | `03-elegir-filtrar` | `elegir_filtrar.ipynb` |
| Datos que faltan con nan | `04-valores-faltan` | `valores_faltan.ipynb` |

### Módulo 2. Tablas de números

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Filas, columnas y ejes | `01-dos-dimensiones` | `tablas.ipynb` |
| Porcentajes y broadcasting | `02-broadcasting` | `porcentajes.ipynb` |
| Comparar, acumular y ordenar | `03-comparar-meses` | `comparar.ipynb` |
| De NumPy a pandas | `04-numpy-pandas` | `numpy_pandas.ipynb` |

### Módulo 3. Simular escenarios

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Números aleatorios que se repiten | `01-numeros-aleatorios` | `numeros_aleatorios.ipynb` |
| Cuánto puede variar una media | `02-remuestrear` | `remuestreo.ipynb` |
| Simular una campaña | `03-simular-campana` | `campana.ipynb` |
| Memoria y velocidad en arrays grandes | `04-rendimiento` | `rendimiento.ipynb` |

Cada módulo termina con una [chuleta](01-arrays/chuleta.md) con las funciones
que más se usan y una carpeta `practicas/` con prácticas nuevas y sus
soluciones en `practicas/soluciones/`.

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-arrays/01-primer-array/primer_array.ipynb > /dev/null
```

Tres detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Algunos cuadernos guardan su resultado o
  dibujan gráficos. Esos ficheros no están en el repositorio: `.gitignore`
  los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan a leer un mensaje de
  error, y en el curso esas celdas fallan. Aquí el error se captura con `try` y
  `except`, se escribe su tipo y su motivo, y el cuaderno llega al final.
- **Los números aleatorios.** Las simulaciones usan semilla, así que dan
  siempre el mismo resultado en tu equipo y en el de los demás.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos y ejecuta todos los cuadernos y todos los
scripts del repositorio. Las prácticas, que se rellenan a mano, solo se
comprueban de que compilan; lo que se ejecuta es su solución.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que
trae el zip, explica qué hay en cada fichero.

| Fichero | Qué es |
|---|---|
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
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