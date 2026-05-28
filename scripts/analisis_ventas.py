# Análisis de ventas - TechStore
# Autor: Nicolás Freites
# Materia: Organización Empresarial - UTN TUPaD

#Importamos pandas para leer y maninpular el csv como tabla.
import pandas as pd
#Importamos matplotlib para hacer el gráfico
import matplotlib.pyplot as plt

# Cargamos el archivo CSV con los datos de ventas
# Usamos ruta relativa para que funcione en cualquier entorno
df = pd.read_csv("datos/ventas.csv") 

# Calculamos el total de cada venta multiplicando cantidaad por precio unitario
df["Total"] = df["Cantidad"] * df["Precio_Unitario"]

# Imprimimos las ventas totales del periodo
total_ventas = df["Total"].sum()
print("Ventas totales:", total_ventas)

# Imprimimos el producto más vendido por cantidad de unidades
producto_mas_vendido = df.groupby("Producto")["Cantidad"].sum().idxmax()
print("Producto más vendido:", producto_mas_vendido)

# Ventas por mes
df["Mes"] = pd.to_datetime(df["Fecha"]).dt.to_period("M")
ventas_por_mes = df.groupby("Mes")["Total"].sum()
print("\nVentas por mes:")
print(ventas_por_mes)

# Generamos el gráfico de ventas por mes
ventas_por_mes.plot(kind="bar", color="steelblue")
plt.title("Evolución de ventas por mes")
plt.xlabel("Mes")
plt.ylabel("Total vendido ($)")
plt.tight_layout()

# Guardamos el gráfico en la carpeta resultados
plt.savefig("resultados/grafico_ventas.png")
print("Gráfico guardado en resultados/grafico_ventas.png")