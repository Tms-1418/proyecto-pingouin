import pingouin as pg
import pandas as pd

grupo_A = [3.5, 4.0, 4.2, 3.8, 4.1]
grupo_B = [2.9, 3.1, 3.0, 3.2, 2.8]

datos = pd.DataFrame({
    "Notas": grupo_A + grupo_B,
    "Grupo": ["A"] * len(grupo_A) + ["B"] * len(grupo_B)
})

print("=== Datos originales ===")
print(datos)
print()

print("=== Estadísticas descriptivas ===")
descripcion = datos.groupby("Grupo")["Notas"].describe()
print(descripcion)
print()

print("=== Prueba de normalidad ===")
normalidad = pg.normality(datos, dv="Notas", group="Grupo")
print(normalidad)
print()

print("=== Resultado del T-test ===")
resultado_ttest = pg.ttest(
    x=datos[datos["Grupo"] == "A"]["Notas"],
    y=datos[datos["Grupo"] == "B"]["Notas"],
    correction=False
)
print(resultado_ttest)
print()

p_valor = resultado_ttest["p-val"].values[0]

if p_valor < 0.05:
    print("Conclusión: Existe una diferencia significativa entre los grupos.")
else:
    print("Conclusión: No existe una diferencia significativa entre los grupos.")