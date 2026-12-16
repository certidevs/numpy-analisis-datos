# Chuleta del módulo 2: tablas de números

Arrays de dos dimensiones: filas, columnas, ejes y broadcasting.

| Pieza | Qué hace | Ejemplo |
|---|---|---|
| `array.shape` | `(filas, columnas)` | `(6, 12)` |
| `array.ndim` | Número de dimensiones | `2` |
| `matriz[fila, columna]` | Una casilla | `matriz[2, 4]` |
| `matriz[:, 0]` | La columna 0 entera | |
| `matriz[0]` | La fila 0 entera | |
| `matriz[:3, 4:]` | Un bloque: primeras 3 filas, desde la columna 4 | |
| `matriz.sum(axis=0)` | Suma por columna (un valor por columna) | total por mes |
| `matriz.sum(axis=1)` | Suma por fila (un valor por fila) | total por categoría |
| `matriz.argmax(axis=1)` | La posición del mayor de cada fila | |
| `matriz / matriz.sum(axis=0)` | Broadcasting: dividir cada fila entre la suma de su columna | |
| `matriz.sum(axis=1, keepdims=True)` | La suma por fila con forma `(filas, 1)` | para dividir entre filas |
| `np.diff(matriz, axis=1)` | El cambio entre columnas consecutivas | |
| `matriz.cumsum(axis=1)` | El acumulado a lo largo de las columnas | |
| `np.unique(valores, return_counts=True)` | Valores distintos y cuántas veces aparece cada uno | |
| `np.sort(array)`, `np.argsort(array)` | Ordenar y las posiciones ordenadas | |
| `tabla.to_numpy()` | La tabla de pandas como array | |

## El eje, sin piedad

- `axis=0` baja por las filas: el resultado tiene un valor por columna.
- `axis=1` baja por las columnas: el resultado tiene un valor por fila.
- Para dividir una tabla entre una suma por fila, la suma debe quedar con
  forma `(filas, 1)`: usa `keepdims=True` o escribe la suma como
  `np.array([[a], [b]])`.
- Un eje equivocado no da error: da una forma distinta. Comprueba siempre
  `shape` antes de fiarte del resultado.