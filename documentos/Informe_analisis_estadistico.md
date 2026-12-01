# Informe de análisis estadístico

## Datos generales

- Universidad: Universidad Privada San Juan Bautista.
- Carrera: Medicina Humana.
- Curso: Métodos Estadísticos.
- Autor: Zaira Stephany Aquino Fernandez.
- Grupo: 05.
- Periodo académico: 2026-2.

## 1. Título

Análisis descriptivo del uso de fármacos antirreumáticos modificadores de la enfermedad en registros de artritis.

## 2. Introducción

La estadística constituye una herramienta fundamental en las ciencias de la salud, ya que permite organizar, analizar e interpretar información relacionada con las enfermedades y sus tratamientos.

El presente trabajo documenta un análisis estadístico descriptivo mediante GitHub.

## 3. Planteamiento del problema

¿Cómo se distribuye el uso de DMARDs según el sexo en la población estudiada?

## 4. Objetivo general

Describir la distribución del uso de DMARDs según el sexo.

## 5. Objetivos específicos

- Identificar la distribución de los registros según sexo.
- Determinar la frecuencia de uso de DMARDs.
- Elaborar un cuadro de doble entrada.
- Representar los resultados mediante gráficos estadísticos.

## 6. Metodología

Se realizó un análisis descriptivo de 530 registros mediante frecuencias absolutas y relativas.

### Variables estudiadas

| Variable | Tipo | Categorías |
|---|---|---|
| Sexo | Cualitativa nominal | Femenino y masculino |
| Uso de DMARDs | Cualitativa nominal dicotómica | Sí y no |

Se identificó un dato faltante en la variable de tratamiento.

## 7. Resultados

- Total de registros: 530.
- Sexo femenino: 428 (80,8 %).
- Sexo masculino: 102 (19,2 %).
- Uso de DMARDs: 380 (71,8 % de los registros válidos).
- No uso de DMARDs: 149 (28,2 % de los registros válidos).
- Datos faltantes: 1.

[Consultar cuadro de doble entrada](../resultados/Cuadro_de_doble_entrada.md)

## 8. Representación gráfica

### Distribución según sexo

![Distribución según sexo](../graficos/sexo.png)

### Uso de DMARDs

![Uso de DMARDs](../graficos/dmards.png)

## 9. Conclusiones

- El sexo femenino presenta la mayor frecuencia en los registros estudiados.
- El uso de DMARDs predomina entre los registros con información disponible.
- Las tablas y los gráficos facilitan la interpretación de los resultados.
- GitHub permite organizar y documentar los procedimientos estadísticos mediante el control de versiones.
- Los resultados descriptivos no permiten establecer causalidad.

## 10. Fuente de datos

Base de datos académica: s02_treat_artritis.xlsx.

## 11. Código de análisis

[Consultar script estadístico en Python](../scripts/analisis_artritis.py)
