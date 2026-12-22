# Chuleta del módulo 2: el array

Crear arrays, describirlos, elegir valores y transformar su forma.

| Pieza | Qué hace |
|---|---|
| `np.array(lista)` | Una lista como array. Ejemplo: `np.array([10, 20, 30])` |
| `np.asarray(lista)` | Lo mismo, sin copiar si ya es array |
| `np.zeros(n)`, `np.ones(n)`, `np.full(n, 7)` | Rellenar con 0, 1 o un valor. Ejemplo: `np.zeros((2, 3))` |
| `np.empty(n)` | Sin inicializar: su contenido no vale |
| `np.arange(0, 10, 2)` | Rango con paso |
| `np.linspace(0, 1, 5)` | Cinco valores equidistantes, extremos incluidos |
| `array.shape`, `array.ndim`, `array.size` | Forma, número de ejes, cuántos valores. Ejemplo: `(6, 12)`, `2`, `72` |
| `array.dtype`, `array.itemsize`, `array.nbytes` | Tipo, bytes por valor, memoria total. Ejemplo: `float64` |
| `array[2]`, `array[-1]` | Por posición, desde el final |
| `array[2:5]`, `array[::2]`, `array[::-1]` | Segmento, de dos en dos, al revés |
| `array[[0, 4, 9]]` | Posiciones concretas, en ese orden |
| `array[importes > 100]` | Máscara booleana: filtra valores |
| `array[(a > 1) & (b < 2)]` | Varias condiciones: paréntesis y `&` |
| `np.isnan(array)`, `np.nan_to_num(a)` | Detectar y sustituir huecos |
| `matriz[fila, columna]` | Una casilla. Ejemplo: `matriz[2, 4]` |
| `matriz[:, 0]`, `matriz[0]` | Una columna entera, una fila entera |
| `matriz[:3, 4:]` | Un bloque |
| `matriz.sum(axis=0)`, `matriz.sum(axis=1)` | Un valor por columna, uno por fila |
| `array.reshape(filas, columnas)` | Cambiar la forma. Ejemplo: `a.reshape(6, 12)` |
| `matriz.flatten()`, `matriz.T` | Copia plana, transpuesta (vista) |
| `np.concatenate([a, b])`, `np.vstack`, `np.hstack` | Juntar arrays |
| `np.append`, `np.delete`, `np.insert` | Añadir, quitar, meter |
| `array.copy()` | Copia independiente: deja de compartir |
| `array.base` | De dónde vienen los datos; `None` si es propio |
| `np.shares_memory(a, b)` | Si dos arrays miran la misma memoria |

## Copia o vista, la duda de siempre

- Un segmento (`a[2:5]`), `T` y, siempre que puede, `reshape` devuelven
  **vistas**: comparten memoria con el original. Cambiarlas cambia el original.
- Las operaciones aritméticas devuelven arrays nuevos.
- `a.astype(...)` copia siempre, aunque el tipo sea el mismo. Para no copiar
  cuando no hace falta, `a.astype(tipo, copy=False)`.
- Si vas a modificar sin tocar el original, `copy()` antes.

## Los huecos

- `np.nan` es un float: un array que lleva un `nan` se vuelve `float64`.
- `np.isnan` cuenta los huecos; `np.nansum` y `np.nanmean` los ignoran.
- Dividir entre cero no da error: da `inf` (o `nan` si divides cero entre cero)
  y un aviso.
