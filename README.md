# Laboratorio 4 — Cálculo Numérico: sistema frontal de junio 2023 en el Maule

**Estudiante:** Hong i Hsiao · **Sección:** 2

## Descripción
Se aplican interpolación (Newton, Vandermonde, Lagrange), diferenciación numérica (3 puntos) e integración de Newton-Cotes a dos registros del temporal del 22–26 de junio de 2023: lluvia acumulada en Talca (Tabla 1, ERA5) y caudal medio diario del río Maule en Constitución (Tabla 2, GloFAS).

## Estructura
```
computacionnumerica_lab4_hongihsiao
├─ README.md
├─ informe.md
├─ requirements.txt
├─ .gitignore
├─ data/      # lluvia_talca.csv, caudal_maule.csv
├─ src/       # comun.py, p1_newton.py, p2_vandermonde_lagrange.py,
│              p3_derivacion.py, p4_integracion.py, p5_volumenes.py
└─ results/   # tablas generadas por cada script (.md)
```

## Cómo ejecutar
Python 3.8 o superior. No requiere instalar nada.
```
cd src
python p1_newton.py
python p2_vandermonde_lagrange.py
python p3_derivacion.py
python p4_integracion.py
python p5_volumenes.py
```
Cada script imprime sus resultados y los guarda en `results/`.

## Herramientas de IA
- Claude (Anthropic).
