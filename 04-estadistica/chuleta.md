# Chuleta del módulo 4: estadística y azar

Medidas descriptivas y generadores reproducibles.

| Pieza | Qué hace |
|---|---|
| `a.mean()`, `np.median(a)` | Media y mediana |
| `a.var()`, `a.std()` | Varianza y desviación típica |
| `np.percentile(a, 95)`, `np.quantile(a, 0.25)` | Percentiles y cuantiles |
| `np.percentile(a, 75) - np.percentile(a, 25)` | Rango intercuartílico |
| `np.min`, `np.max`, `np.ptp(a)` | Mínimo, máximo y rango |
| `np.corrcoef(x, y)[0, 1]` | Correlación entre dos columnas |
| `np.cov(a)` | Covarianza |
| `np.histogram(a, bins=10)` | Conteos por intervalo |
| `np.unique(a, return_counts=True)` | Valores distintos y cuántas veces sale cada uno, para buscar la moda |
| `np.random.default_rng(semilla)` | Un generador propio y repetible. Ejemplo: `rng = np.random.default_rng(42)` |
| `rng.integers(bajo, alto, size=n)` | Enteros aleatorios |
| `rng.uniform(bajo, alto, size=n)` | Números entre dos extremos |
| `rng.normal(media, desvio, size=n)` | Distribución normal (simular demanda) |
| `rng.choice(valores, size=n, replace=True)` | Elegir con o sin reemplazo (remuestrear) |
| `rng.permutation(a)`, `rng.shuffle(a)` | Barajar |
| `rng.random(size=n)` | Decimales entre 0 y 1 |
| `rng.multinomial(n, p, size=k)` | Reparto entre varias opciones |
| `muestras.mean(axis=1)` | La media de cada fila de una matriz |

## Antes de simular

- No llames a `np.random` directamente: crea el generador con `default_rng(semilla)` y
  pásalo a quien lo necesite. Así la simulación se puede repetir.
- `np.random.seed(42)` sigue funcionando, pero usa un generador global que
  comparten todas las partes del programa. Es código antiguo.
- Un `nan` en la media devuelve `nan`: revisa los huecos antes de medir.
- La correlación mide relación lineal: dos columnas pueden correlacionar sin
  que una explique la otra.
- Sin semilla, cada ejecución da cifras distintas y nadie puede comprobar las
  tuyas.
