# Chuleta del módulo 6: álgebra lineal

Todo vive en `np.linalg`.

| Pieza | Qué hace |
|---|---|
| `a @ b` | Producto matricial. Ejemplo: `precios @ cantidades` |
| `a.T` | Traspuesta (vista) |
| `np.eye(3)` | La identidad de 3 por 3 |
| `np.linalg.det(a)` | Determinante |
| `np.linalg.inv(a)` | Inversa |
| `np.linalg.matrix_rank(a)` | Rango |
| `np.trace(a)` | Suma de la diagonal |
| `np.linalg.solve(a, b)` | Resuelve `a @ x = b` |
| `np.linalg.lstsq(a, b, rcond=None)` | Mínimos cuadrados (regresión) |
| `np.linalg.pinv(a)` | Pseudoinversa |
| `np.linalg.norm(b)` | Norma de un vector |
| `np.linalg.cond(a)` | Número de condición |
| `np.linalg.eigvals(a)` | Autovalores |
| `np.linalg.eig(a)` | Autovalores y autovectores |
| `np.linalg.svd(a)` | Descomposición en valores singulares |

## Antes de resolver

- `solve` necesita una matriz cuadrada e invertible: si el determinante es 0 o cercano a 0,
  no hay solución única.
- Con más ecuaciones que incógnitas casi nunca hay solución exacta: usa `lstsq`.
- `lstsq` devuelve cuatro cosas; la solución es la primera, `solucion[0]`.
- Un número de condición grande significa que un cambio pequeño en los datos
  mueve mucho la solución.
- Para ajustar una recta, la matriz tiene una columna de unos:
  `np.column_stack([np.ones(n), x])`.
