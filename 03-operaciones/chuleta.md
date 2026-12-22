# Chuleta del módulo 3: operar sin bucles

Aritmética, broadcasting, funciones universales y reducciones por eje.

| Pieza | Qué hace |
|---|---|
| `a + b`, `a * b`, `a / b`, `a ** 2` | Operación valor a valor |
| `a @ b` | Producto matricial |
| `a > b`, `a == b`, `(a > 1) & (b < 2)` | Comparaciones y lógica |
| `np.where(cond, a, b)` | Elige un valor u otro en cada posición |
| `np.clip(a, 0, 1)` | Recorta al rango |
| `a / a.sum(axis=0)` | Broadcasting: dividir por la suma de su columna |
| `a.sum(axis=1, keepdims=True)` | La suma con forma `(filas, 1)` (para dividir entre filas) |
| `np.sqrt`, `np.exp`, `np.log`, `np.log1p` | Funciones universales |
| `np.sin`, `np.cos`, `np.degrees`, `np.radians` | Trigonométricas |
| `np.round(a, 2)`, `np.floor`, `np.ceil` | Redondeos |
| `np.abs`, `np.maximum`, `np.minimum` | Valor absoluto y máximos por posición |
| `np.isclose(a, b)` | Comparación tolerante entre decimales |
| `np.sum`, `np.mean`, `np.median`, `np.std` | Reducciones: un valor por array |
| `a.max(axis=0)`, `a.argmin()`, `a.argmax(axis=1)` | Extremos y sus posiciones |
| `a.cumsum(axis=1)` | Acumulado a lo largo de un eje |
| `np.diff(a, axis=1)` | Cambio entre posiciones consecutivas |
| `np.prod(a)`, `np.cumprod(a)` | Producto y producto acumulado |
| `np.unique(a, return_counts=True)` | Valores distintos y sus repeticiones |
| `np.sort(a)`, `np.argsort(a)` | Ordenar y las posiciones que lo ordenan |
| `np.percentile(a, 90)` | Percentil |
| `f.reduce(a)`, `f.accumulate(a)` | Reducción y acumulado de una ufunc. Ejemplo: `np.add.reduce(a)` |

## El broadcasting, en tres reglas

1. Las formas se comparan por el final: `(6, 12)` con `(12,)` se alinea.
2. Una dimensión que vale 1 se estira hasta la del otro array.
3. Si dos ejes no coinciden y ninguno vale 1, error. Ahí usa
   `keepdims=True` o `reshape(-1, 1)`.

## Antes de fiarte del resultado

- Un eje mal escrito no da error: da otra forma. Comprueba `shape`.
- Las comparaciones con decimales son traicioneras: usa `np.isclose`.
- `%timeit` compara dos formas de calcular en tu equipo, no en el de nadie más.
