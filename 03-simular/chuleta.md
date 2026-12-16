# Chuleta del módulo 3: simular escenarios

Números aleatorios con semilla, remuestreo y memoria.

| Pieza | Qué hace | Ejemplo |
|---|---|---|
| `np.random.default_rng(semilla)` | Un generador propio; la misma semilla da la misma secuencia | `rng = np.random.default_rng(42)` |
| `rng.choice(valores, size=n)` | Elige n valores; con `replace=True`, con reemplazo | remuestrear |
| `rng.integers(bajo, alto, size=n)` | Enteros aleatorios | |
| `rng.normal(media, desvio, size=n)` | Números con distribución normal | simular demanda |
| `rng.uniform(bajo, alto, size=n)` | Números entre dos extremos | |
| `muestras.mean(axis=1)` | La media de cada fila de una matriz de muestras | |
| `np.percentile(x, 95)` | El valor por debajo del cual cae el 95 % | |
| `array.astype("float32")` | Mitad de memoria por valor, menos precisión | |
| `array.nbytes` | Cuántos bytes ocupa el array | |
| `%timeit linea` | Cuánto tarda una línea, repetida muchas veces | |
| `array.tolist()` | El array como lista de Python | |

## Reglas de la casa

- Nunca `np.random` a pelo: crea un generador con `default_rng(semilla)` y
  pásalo a quien lo necesite. Así la simulación se puede repetir.
- `np.random.seed(42)` sigue funcionando, pero usa un generador global que
  comparten todas las partes del programa. Es código antiguo.
- Para comparar dos formas de calcular, mide las dos con `%timeit` antes de
  cambiar nada; los tiempos dependen del equipo.
- Un `nan` o un `inf` en un array de enteros no es posible: convierten el tipo
  a `float64` o revientan. Comprueba el `dtype` después de limpiar.