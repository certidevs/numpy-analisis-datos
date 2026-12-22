# Chuleta del módulo 5: pandas y Matplotlib

Cómo pasar de NumPy a pandas y volver, y dibujar arrays.

| Pieza | Qué hace |
|---|---|
| `pd.Series(array)` | Un array como columna |
| `pd.DataFrame(matriz)` | Un array de dos dimensiones como tabla |
| `pd.DataFrame({"a": a, "b": b})` | Tabla con nombres de columna |
| `df.to_numpy()` | La tabla o la columna como array |
| `df["columna"].to_numpy()` | Una columna como array |
| `df.values` | La tabla entera como array |
| `df.index`, `df.columns` | Etiquetas de filas y de columnas |
| `a.dtype` frente a `df.dtypes` | Un tipo para el array, uno por columna |
| `df.describe()` | Resumen por columna |
| `plt.plot(x, y)` | Línea |
| `plt.scatter(x, y)` | Dispersión |
| `plt.hist(a, bins=20)` | Histograma |
| `plt.imshow(matriz)` | Una matriz como imagen |
| `plt.axhline(valor)` | Una línea de referencia |
| `plt.title`, `plt.xlabel`, `plt.ylabel` | Títulos y etiquetas |
| `plt.legend()` | Poner nombre a las series |
| `plt.savefig("figura.png")` | Guardar la figura |
| `plt.show()` | Dibujar la figura |

## Qué se comparte y qué no

- Las operaciones son las mismas: `a * 2` y `df["importe"] * 2` calculan lo
  mismo, pero pandas guarda los nombres y el índice.
- La desviación típica no es la misma: NumPy divide entre `n`, pandas entre
  `n - 1`. Usa `df.std(ddof=0)` si quieres la de NumPy.
- Un array de enteros no admite `nan`. En pandas, una columna de enteros a la que
  le falta un dato pasa a tener decimales.
- Al pasar a array se pierden los nombres: `to_numpy()` deja solo los valores.

## Dibujar sin ventana

- Cada celda que crea una figura termina en `plt.show()`. Si termina en `fig`,
  la figura se pinta dos veces.
- Para comparar dos series en el mismo gráfico, pinta las dos líneas antes de
  `plt.show()` y añade `plt.legend()`.
