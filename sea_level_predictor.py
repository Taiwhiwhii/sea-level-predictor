import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Leer datos
    df = pd.read_csv("epa-sea-level.csv")

    # 2. Crear gráfico de dispersión
    plt.figure(figsize=(10, 6))
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], label="Datos")

    # 3. Línea de mejor ajuste (usando todos los datos)
    slope_all, intercept_all, r_value, p_value, std_err = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_extended = pd.Series(range(1880, 2051))
    plt.plot(years_extended, intercept_all + slope_all * years_extended, 'r', label='Línea de tendencia (1880-2050)')

    # 4. Línea de mejor ajuste (solo desde el año 2000)
    df_2000 = df[df["Year"] >= 2000]
    slope_2000, intercept_2000, r_value, p_value, std_err = linregress(df_2000["Year"], df_2000["CSIRO Adjusted Sea Level"])
    years_2000 = pd.Series(range(2000, 2051))
    plt.plot(years_2000, intercept_2000 + slope_2000 * years_2000, 'green', label='Línea de tendencia (2000-2050)')

    # 5. Etiquetas y título
    plt.title("Rise in Sea Level")
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.legend()

    # 6. Guardar y devolver la figura
    plt.savefig("sea_level_plot.png")
    return plt.gca()