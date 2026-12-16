# Chuleta del módulo 1: calcular sin bucles

Las operaciones y funciones sobre arrays de una dimensión.

| Pieza | Qué hace | Ejemplo |
|---|---|---|
| `np.array(lista)` | Convierte una lista en array | `np.array([10, 20, 30])` |
| `len(array)`, `array.shape` | Cuántos valores hay y su forma | `(12638,)` |
| `array.dtype` | El tipo de cada valor | `float64` |
| `array.astype(int)` | Cambia el tipo de todos los valores | `array.astype("float32")` |
| `array * 1.03`, `array + 1` | Opera con todos los valores a la vez | |
| `array.sum()`, `array.mean()` | Suma y media del array | |
| `array.max()`, `array.min()`, `array.std()` | Extremos y dispersión | |
| `np.round(array, 2)` | Redondea a dos decimales | |
| `np.percentile(array, 95)` | El valor por debajo del cual cae el 95 % | |
| `np.isclose(a, b)` | Compara dos números con tolerancia | |
| `array > 200`, `array == "App"` | Una máscara booleana por valor | |
| `(a > 1) & (b < 5)` | Combina máscaras: entre paréntesis siempre | |
| `~mascara` | La máscara al revés | |
| `array[mascara]` | Solo los valores donde la máscara es True | |
| `mascara.mean()` | Qué fracción de valores cumple la condición | |
| `np.where(cond, a, b)` | Elige valor a valor entre `a` y `b` | `np.where(np.isnan(x), 0, x)` |
| `array.argmax()` | La posición del valor mayor | |
| `np.argsort(array)` | Las posiciones ordenadas | `np.argsort(x)[-3:]` |
| `np.isnan(array)` | Dónde hay un `nan` | |
| `np.nansum(array)`, `np.nanmean(array)` | Suma y media saltándose los `nan` | |

## Recordatorios

- `np.nan == np.nan` es `False`: un `nan` no es igual a nada, ni a sí mismo.
- Un array de un solo valor se muestra como `np.float64(866688.47)`; con
  `print(round(...))` se ve limpio.
- Una lista no se puede multiplicar por un decimal: conviértela en array
  primero con `np.array`.