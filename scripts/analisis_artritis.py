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
