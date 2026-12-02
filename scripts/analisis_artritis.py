# Análisis estadístico del tratamiento de la artritis
# Métodos Estadísticos - UPSJB
# Autor: Zaira Stephany Aquino Fernandez 

# Frecuencias obtenidas de la base de datos
femenino = 428
masculino = 102
total = femenino + masculino

# Uso de DMARDs
tratamiento_si = 380
tratamiento_no = 149
sin_datos = 1

total_validos = tratamiento_si + tratamiento_no

# Cálculo de porcentajes
print("ANÁLISIS ESTADÍSTICO")
print("Total de registros:", total)

print("\nDistribución según sexo")
print("Femenino:", round(femenino / total * 100, 2), "%")
print("Masculino:", round(masculino / total * 100, 2), "%")

print("\nUso de DMARDs")
print("Sí:", round(tratamiento_si / total_validos * 100, 2), "%")
print("No:", round(tratamiento_no / total_validos * 100, 2), "%")
print("Datos faltantes:", sin_datos)

print("\nCuadro de doble entrada")
print("Sexo       Sí    No    Sin datos")
print("Femenino   307   120   1")
print("Masculino  73    29    0")

import matplotlib.pyplot as plt

# 1. Gráfico de distribución según sexo
sexos = ['Femenino', 'Masculino']
frecuencias = [428, 102]

plt.figure(figsize=(7, 5))
plt.bar(sexos, frecuencias)
plt.title('Distribución de pacientes según sexo')
plt.xlabel('Sexo')
plt.ylabel('Frecuencia')
plt.show()


# 2. Gráfico de uso de DMARDs
tratamientos = ['Sí', 'No']
cantidades = [380, 149]

plt.figure(figsize=(7, 5))
plt.pie(cantidades, labels=tratamientos, autopct='%1.2f%%',
        startangle=90)
plt.title('Uso de DMARDs en pacientes con artritis')
plt.show()


# 3. Gráfico de doble entrada: sexo y tratamiento
import numpy as np

datos = np.array([
    [307, 120],
    [73, 29]
])

categorias = ['Sí', 'No']
sexos = ['Femenino', 'Masculino']

x = np.arange(len(sexos))
ancho = 0.35

plt.figure(figsize=(8, 5))
plt.bar(x - ancho/2, datos[:, 0], ancho, label='Sí')
plt.bar(x + ancho/2, datos[:, 1], ancho, label='No')

plt.xticks(x, sexos)
plt.ylabel('Frecuencia')
plt.xlabel('Sexo')
plt.title('Uso de DMARDs según sexo')
plt.legend()
plt.show()
