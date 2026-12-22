# Chuleta del módulo 7: ficheros, registros y memoria

Guardar y leer arrays, tipos estructurados y medir memoria.

| Pieza | Qué hace |
|---|---|
| `np.save("a.npy", a)` | Un array a disco, con su tipo |
| `np.load("a.npy")` | Volver a leerlo |
| `np.savez("a.npz", x=x, y=y)` | Varios arrays en un fichero |
| `np.load("a.npz")["x"]` | Un array de ese fichero |
| `np.savetxt("a.csv", a, delimiter=",")` | Escribir texto |
| `np.loadtxt("a.csv", delimiter=",", skiprows=1)` | Leer texto |
| `np.genfromtxt("a.csv", delimiter=",", names=True)` | Leer con cabecera y huecos |
| `np.dtype([("id", "i8"), ("nota", "f4")])` | Un tipo estructurado |
| `np.array(lista, dtype=mi_dtype)` | Rellenar arrays estructurados |
| `registro["nota"]`, `registro["nota"].mean()` | Un campo como array |
| `array.astype("float32")` | Mitad de memoria por valor |
| `array.nbytes`, `array.itemsize` | Memoria total y por valor |
| `np.ascontiguousarray(a)` | Orden C, valores pegados en memoria |
| `a.T.copy(order="F")` | Orden de Fortran |
| `np.empty(n)` | Reserva sin escribir |
| `np.einsum("ij,jk->ik", a, b)` | Producto matricial con subíndices |
| `%timeit linea` | Cuánto tarda una línea |

## Memoria, en el orden que importa

- Crea el array del tamaño final una vez y rellénalo: `np.append` en un bucle
  copia el array entero en cada vuelta.
- `float32` en lugar de `float64` duplica el número de valores que caben en la
  misma memoria, a cambio de precisión.
- Recorrer un array por bloques (`a[i:i + 1000]`) mantiene los datos cerca y
  evita crear copias grandes.
- El orden de memoria cambia lo que tarda un recorrido por columnas:
  `order="F"` para trabajar por columnas.
- Mide antes de cambiar: los tiempos dependen del equipo y de la carga.
