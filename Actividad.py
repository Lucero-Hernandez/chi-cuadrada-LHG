# importamos la libreria panda y se le asigna el alias pd para(ya que es una biblioteca estandar y 
#con ello podemos facilmente manipular datos tabulares (data frame))
import pandas as pd

#Importa el submódulo stats de *SciPy* con el alias stats. Contiene funciones estadísticas, entre ellas chi2_contingency
#  para la prueba de Chi-cuadrado de independencia.
import scipy.stats as stats

# Ruta completa del archivo Excel
archivo = r"C:\Users\lucero\Documents\Simulacion U2-E1.xlsx"  

# Leer el archivo Excel(La r delante de la cadena la convierte en raw string (cadena cruda), lo cual evita que las barras invertidas \ se interpreten como escapes (por ejemplo \n). )
df = pd.read_excel(archivo)

# Tabla de frecuencias observadas (O) se crea la tabla 
tabla_observada = pd.crosstab(df['Grupo de edad'], df['Género favorito'])

#  Agregar totales por fila y columna: cuántas veces ocurre cada combinación entre las dos variables que estás analizando,
#pd.crosstab()Es una función de Pandas que genera una tabla de contingencia (frecuencia cruzada) entre dos columnas del DataFrame.
tabla_observada.loc['Total'] = tabla_observada.sum(axis=0)
tabla_observada['Total'] = tabla_observada.sum(axis=1)

print(" Tabla de Frecuencias Observadas (O):")
print(tabla_observada, "\n")

#La tabla esperada muestra las frecuencias teóricas que se esperarían si las dos variables NO tuvieran relación (es decir, si fueran independientes).
# Prueba de Chi Cuadrada se ejecuta
chi2, p, dof, tabla_esperada = stats.chi2_contingency(pd.crosstab(df['Grupo de edad'], df['Género favorito']))

# Tabla de frecuencias esperadas (E)
# Convierte la matriz de frecuencias esperadas en un DataFrame de pandas, asignándole los mismos *índices (filas)* y *columnas* que la tabla_observada, para que la correspondencia sea clara al imprimir.
tabla_esperada_df = pd.DataFrame(tabla_esperada, index=pd.crosstab(df['Grupo de edad'], df['Género favorito']).index,
                                 columns=pd.crosstab(df['Grupo de edad'], df['Género favorito']).columns)

#  Agregar totales por fila y columna también en la tabla esperada:
tabla_esperada_df.loc['Total'] = tabla_esperada_df.sum(axis=0)
tabla_esperada_df['Total'] = tabla_esperada_df.sum(axis=1)

##2 se imprime el encabezado
print(" Tabla de Frecuencias Esperadas (E):")

#Muestra la tabla de esperadas redondeada a 2 decimales para legibilidad.
print(tabla_esperada_df.round(2), "\n")

# Cálculo del chi-cuadrada para cada celda: (O - E)^2 / E
#  Para este cálculo, quitamos la fila y columna "Total", ya que no forman parte de la prueba.
tabla_sin_totales = tabla_observada.drop('Total', axis=0).drop('Total', axis=1)
esperada_sin_totales = tabla_esperada_df.drop('Total', axis=0).drop('Total', axis=1)

chi_cuadrada_tabla = (tabla_sin_totales - esperada_sin_totales)**2 / esperada_sin_totales

# Encabezado para la tabla de contribuciones.
print(" Tabla del cálculo de Chi-cuadrada por celda:")
print(chi_cuadrada_tabla.round(4), "\n")

# Suma total del estadístico chi-cuadrada(ahora sumamos todas las contribuciones para verificar el valor chi2.)
suma_chi2 = chi_cuadrada_tabla.values.sum()

# Imprime la suma total con formato (4 decimales).
print(f" Suma total del estadístico Chi-cuadrada: {suma_chi2:.4f}\n")

# Define el nivel de significancia (\alpha = 0.05)
alpha = 0.05

#Muestra los grados de libertad calculados por la prueba.
print(f" Grados de libertad: {dof}")

#Imprime el valor p redondeado a 4 decimales
print(f" Valor p: {p:.4f}")

# Conclusión final
if p < alpha:
    print(" Conclusión: Existe una asociación significativa entre grupo de edad y género favorito (se rechaza H₀).")
else:
    print(" Conclusión: No hay evidencia suficiente para afirmar una asociación (no se rechaza H₀).")
