# Informe — Laboratorio 4: sistema frontal de junio 2023 en el Maule

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

### 1.1 Tabla de diferencias divididas (nodos no equiespaciados)
Fórmula: f[xᵢ,…,xᵢ₊ₖ] = (f[xᵢ₊₁,…,xᵢ₊ₖ] − f[xᵢ,…,xᵢ₊ₖ₋₁]) / (xᵢ₊ₖ − xᵢ)

| xᵢ | f[xᵢ] (mm) | Orden 1 | Orden 2 | Orden 3 | Orden 4 |
|---|---|---|---|---|---|
| 39 | 74,4000 | 0,9000 | −0,0778 | 0,0213 | −0,0024 |
| 42 | 77,1000 | 0,4333 | 0,1778 | −0,0145 | |
| 45 | 78,4000 | 2,0333 | 0,0037 | | |
| 51 | 90,6000 | 2,0667 | | | |
| 54 | 96,8000 | | | | |

Ejemplo: f[39,42] = (77,1 − 74,4)/(42 − 39) = 0,9000 mm/h.

### 1.2 Fórmula de Newton y P(48)
Distancias: |48 − 39| = 9 y |48 − 54| = 6, así que t = 48 está más cerca de x₄ = 54 → se usa la fórmula regresiva (nodos en orden 54, 51, 45, 42, 39):

N(t) = f[x₄] + f[x₄,x₃] (t−x₄) + f[x₄,x₃,x₂] (t−x₄)(t−x₃) + f[x₄,…,x₁] (t−x₄)(t−x₃)(t−x₂) + f[x₄,…,x₀] (t−x₄)(t−x₃)(t−x₂)(t−x₁)

N(48) = 96,8000 + 2,0667(−6) + 0,0037(−6)(−3) + (−0,0145)(−6)(−3)(3) + (−0,0024)(−6)(−3)(3)(6)
= 96,8000 − 12,4000 + 0,0667 − 0,7833 − 0,7733 = 82,9100 mm

¿Cambia con la otra fórmula? No. Por 5 nodos pasa un único polinomio de grado ≤ 4; la progresiva y la regresiva son dos formas de escribir el mismo polinomio (el script entrega 82,9100 mm con ambas). La regresiva solo es más conveniente porque sus primeros términos, los de mayor peso, usan los nodos más cercanos a t = 48.

### 1.3 Error estimado con el nodo t = 57
Nodos {39, 42, 45, 51, 54, 57}, P(57) = 108,7 mm → f[x₀,…,x₅] = 0,000171.
(t−x₀)(t−x₁)(t−x₂)(t−x₃)(t−x₄) = (9)(6)(3)(−3)(−6) = 2916

Error estimado = 0,000171 × 2916 = +0,5000 mm (el modelo sugiere P(48) ≈ 83,41 mm).

### 1.4 Error real
- Error real = P_real − N(48) = 82,4 − 82,9100 = −0,5100 mm
- Error absoluto = 0,5100 mm; error relativo = 0,5100/82,4 = 0,6189 %

Comparación: la magnitud coincide (0,50 vs 0,51 mm, mismo orden), pero el signo es opuesto: la estimación predecía que el valor real sería mayor que 82,91 y resultó menor. La hipótesis que falla es que f sea suficientemente suave, con derivada de orden 5 continua y casi constante en el intervalo: la lluvia acumulada crece a ráfagas (por ejemplo 122,7 → 148,2 mm en 3 h) y f⁽⁵⁾(ξ) varía mucho. Además f[x₀,…,x₅] solo aproxima f⁽⁵⁾(ξ)/5! en un ξ desconocido, y el nodo 57 está lejos de t = 48. Los datos son además una estimación de modelo (ERA5), no una medición.

---
## Pregunta 2 — ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)

Q(0) = 1.072,99; Q(1) = 3.442,50; Q(2) = 5.481,77; Q(3) = 5.210,95 m³/s.

### 2.1 Sistema AX = B
```
| 0  0  0  1 | |a3|   | 1072,99 |
| 1  1  1  1 | |a2| = | 3442,50 |
| 8  4  2  1 | |a1|   | 5481,77 |
| 27 9  3  1 | |a0|   | 5210,95 |
```
Resuelto por eliminación gaussiana: a₃ = −329,9750; a₂ = 824,8050; a₁ = 1.874,6800; a₀ = 1.072,9900

P₃(t) = −329,9750 t³ + 824,8050 t² + 1.874,6800 t + 1.072,9900 (m³/s)

### 2.2 Forma de Lagrange y verificación en t = 2,5
P₃(t) = Σ Qᵢ Lᵢ(t), con Lᵢ(t) = Π_{j≠i} (t − tⱼ)/(tᵢ − tⱼ).
L₀(2,5) = 0,0625; L₁(2,5) = −0,3125; L₂(2,5) = 0,9375; L₃(2,5) = 0,3125 (suman 1).

P₃(2,5) = 1.072,99(0,0625) + 3.442,50(−0,3125) + 5.481,77(0,9375) + 5.210,95(0,3125) = 5.758,8619 m³/s

Con Vandermonde: P₃(2,5) = 5.758,8619 m³/s. Ambas formas coinciden (mismo polinomio único).

### 2.3 Peak
P₃′(t) = −989,9250 t² + 1.649,6100 t + 1.874,6800 = 0
Discriminante = 10.144.383,5481 → t = −0,7755 y t = 2,4419

- t = −0,7755 d: P₃″ > 0 (es un mínimo) y queda antes del 22 de junio, fuera del rango de los datos → se descarta.
- t = 2,4419 d: P₃″ < 0 (es un máximo) dentro de [0, 3] → raíz con sentido físico.

t\* = 2,4419 d: 0,4419 × 24 = 10,6 h después del 24 de junio 00:00 → 24 de junio, ≈ 10:36 (GMT)
Q máx = P₃(t\*) = 5.764,2986 m³/s, algo mayor que el máximo diario de la tabla (5.481,77 m³/s), lo que es coherente: el peak instantáneo supera a un promedio diario. (Supuesto: Q(t) se ubica en t = 0 del día correspondiente.)

### 2.4 Grado 2 con S = {1, 2, 3}
P₂(t) = −1.155,0450 t² + 5.504,4050 t − 906,8600; P₂′(t) = 0 → t\* = 5.504,4050/(2·1.155,0450) = 2,3828 d → 24 de junio, ≈ 09:11 (GMT); Q máx = 5.650,9958 m³/s.

| | Grado 3 | Grado 2 |
|---|---|---|
| t\* | 2,4419 d (10:36) | 2,3828 d (09:11) |
| Q máx (m³/s) | 5.764,2986 | 5.650,9958 |

El grado 2 adelanta el peak ≈ 1,4 h y lo estima ≈ 113,3 m³/s menor. Ambos cálculos son interpolación: t\* queda dentro de [0,3] y de [1,3], respectivamente.

---
## Pregunta 3 — Tasas de variación (Diferenciación numérica)

Fórmula central de 3 puntos: f′(t) ≈ [f(t+h) − f(t−h)] / (2h), error O(h²).

### 3.1 P′(t) con h = 3 h
| t [h] | Reemplazo | P′(t) [mm/h] |
|---|---|---|
| 6 | (23,6 − 1,4)/6 | 3,7000 |
| 18 | (53,0 − 36,7)/6 | 2,7167 |
| 30 | (70,7 − 55,8)/6 | 2,4833 |
| 54 | (102,2 − 90,6)/6 | 1,9333 |
| 78 | (149,7 − 122,7)/6 | 4,5000 |

La lluvia fue más intensa en t = 78 h (25 de junio, 06:00)**: **4,5000 mm/h.

### 3.2 P′(78) con h = 1 h
P′(78) = (148,7 − 141,5)/2 = 3,6000 mm/h (vs 4,5000 mm/h con h = 3 h).
Representa mejor la intensidad a las 06:00 el de h = 1 h: su error es O(h²), 9 veces menor en el factor h², y usa datos de las 05:00 y 07:00. Con h = 3 h se promedia una ventana de 6 h (03:00–09:00) que incluye el salto 122,7 → 148,2 mm, mezclando lluvia de instantes lejanos y sobrestimando la intensidad en 06:00.

### 3.3 Volumen por hora sobre Talca
1 mm = 0,001 m³/m²; 232 km² = 232.000.000 m².
4,5000 mm/h × 0,001 m/mm × 232.000.000 m² = 1.044.000,0000 m³/h (con h = 1 h sería 835.200 m³/h).

### 3.4 Q′(t) del Maule, h = 1 día
| t [d] | Fecha | Reemplazo | Q′(t) [(m³/s)/día] |
|---|---|---|---|
| 1 | 23 jun | (5.481,77 − 1.072,99)/2 | 2.204,3900 |
| 2 | 24 jun | (5.210,95 − 3.442,50)/2 | 884,2250 |
| 3 | 25 jun | (3.530,83 − 5.481,77)/2 | −975,4700 |
| 4 | 26 jun | (2.414,46 − 5.210,95)/2 | −1.398,2450 |
| 5 | 27 jun | (1.980,53 − 3.530,83)/2 | −775,1500 |
| 6 | 28 jun | (1.658,59 − 2.414,46)/2 | −377,9350 |
| 7 | 29 jun | (1.457,81 − 1.980,53)/2 | −261,3600 |

- Subió más rápido: t = 1 (23 de junio), +2.204,3900 (m³/s)/día.
- Bajó más rápido: t = 4 (26 de junio), −1.398,2450 (m³/s)/día.
- Q′ cambia de signo entre t = 2 y t = 3 (24 y 25 de junio).
- Relación con P2: el máximo ocurre donde Q′ = 0; el cambio de signo de + a − entre t = 2 y 3 contiene t\* = 2,4419 d (24 jun, ≈ 10:36), por lo que ambas preguntas dan el mismo resultado.

---
## Pregunta 4 —  ¿Cuántos metros cúbicos evacuó el Maule? (Integración de Newton-Cotes por tramos)

Nodos y₀…y₁₂ = Q(0)…Q(12). Todas las reglas se aplican bloque a bloque y se suman.

| Inciso | Regla (por bloque) | Suma ponderada Σ | V [m³] | V [Mm³] |
|---|---|---|---|---|
| 4.1 | Trapecio: (h/2)(yᵢ + yᵢ₊₁), 12 tramos | y₀ + 2(y₁+…+y₁₁) + y₁₂ = 61.394,7900 | 2.652.254.928 | 2.652,2549 |
| 4.2 | Simpson 1/3: (h/3)(y₀ + 4y₁ + y₂), 6 bloques | Σ(yᵢ + 4yᵢ₊₁ + yᵢ₊₂) = 92.573,9300 | 2.666.129.184 | 2.666,1292 |
| 4.3 | Simpson 3/8: (3h/8)(y₀ + 3y₁ + 3y₂ + y₃), 4 bloques | Σ(…) = 82.290,5800 | 2.666.214.792 | 2.666,2148 |
| 4.4 | Newton-Cotes n=4: (2h/45)(7y₀ + 32y₁ + 12y₂ + 32y₃ + 7y₄), 3 bloques | Σ(…) = 692.698,7700 | 2.659.963.277 | 2.659,9633 |

Ejemplo (4.2): V = (86.400/3) × 92.573,9300 = 2.666.129.184 m³ = 2.666,1292 Mm³.

### 4.5 Exceso respecto de la base y comparación con Colbún
- Volumen sin temporal: 268,15 m³/s × 12 × 86.400 s = 278.017.920 m³ = 278,0179 Mm³
- Exceso = 2.666,1292 − 278,0179 = 2.388,1113 Mm³
- Exceso / Colbún = 2.388,1113 / 1.544 = 154,6704 %: el río evacuó en exceso ≈ 1,55 veces la capacidad completa del embalse Colbún.

---
## Pregunta 5 — Metros cúbicos llovidos sobre Talca y análisis crítico

### 5.1 Volumen total
V = P(96) × 0,001 × 232.000.000 = 155,8 × 0,001 × 232.000.000 = 36.145.600 m³
Piscinas = 36.145.600 / 2.500 = 14.458,2400 piscinas olímpicas.

### 5.2 Lluvia diaria con P(48)
| Día | Con P(48) = 82,9100 (estimado) | Con P(48) = 82,4 (real) | Cambio |
|---|---|---|---|
| 23 jun: P(48) − P(24) | 82,91 − 54,6 = 28,3100 mm | 82,4 − 54,6 = 27,8000 mm | +0,5100 mm |
| 24 jun: P(72) − P(48) | 114,8 − 82,91 = 31,8900 mm | 114,8 − 82,4 = 32,4000 mm | −0,5100 mm |

El error de 0,51 mm cambia cada día en sentido opuesto y la suma de ambos días no cambia (60,2 mm), porque P(24) y P(72) son datos conocidos.

### 5.3 Teorema Fundamental del Cálculo
Como i(t) = P′(t), el Teorema Fundamental del Cálculo da ∫₀⁹⁶ i(t) dt = P(96) − P(0) = 155,8 − 0 = 155,8 mm: la lluvia acumulada es la suma de toda la intensidad. Con la Pregunta 3 se obtiene i = P′ al derivar, y con la Pregunta 4 se hace la operación inversa, integrar una tasa (el caudal Q, en m³/s, o la intensidad i, en mm/h) para recuperar una cantidad (volumen o lluvia acumulada). Derivar e integrar son operaciones inversas, y por eso integrar la i(t) de la Pregunta 3 devolvería la P(t) de la Tabla 1.

### 5.4 Volumen más confiable (≤ 6 líneas)
El más confiable es Simpson 1/3 (2.666,1292 Mm³): tiene error O(h⁴), mucho menor que el trapecio O(h²), que subestima 0,5 % en la zona curva del peak. Simpson 3/8 (O(h⁴)) coincide con él en 0,003 %. Newton-Cotes n=4 tiene error teórico O(h⁶), pero exige derivadas de orden 6 acotadas, y con la subida brusca (268 → 1.073 → 3.443 → 5.482 m³/s) esa hipótesis no se cumple, y solo usa 3 bloques. Además, Q son promedios diarios modelados (GloFAS), no mediciones instantáneas, así que la diferencia de 0,5 % entre reglas es menor que la incertidumbre de los datos.

---
## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---|---|---|---|---|---|
| 1 | P1–P5 | Claude | “Entregame las formulas matematicas, el desarrollo con reemplazo de valores trabajando con 4 decimales y la estructura del codigo en Python implementando los metodos numericos desde cero, no uses funciones de librerias que reemplacen los algoritmos” | Las formulas de cada metodo numerico, la estructura base de los 5 scripts en Python | Ejecute mis scripts propios comprobando que Lagrange y Vandermonde dieran el mismo valor en $t=2,5$, y revise manualmente todas las conversiones de unidades ($mm \rightarrow m^3$ y días $\rightarrow$ segundos) |
| 2 | P1–P5 | Gemini | “Revisa la redaccion de mis respuestas para informe.md. Asegurate de que cada inciso tenga formula, reemplazo de valores, resultado con 4 decimales, unidades y una interpretacion breve de 1 o 2 líneas, manteniendo intactos mis calculos” | Mejoras de claridad y cohesion en las interpretaciones de P1 a P5 | Revise linea por linea que no alterara mis resultados numericos ni omitiera las unidades exigidas |

Errores o limites de la IA: La IA supuso que Q(t) corresponde a las 00:00 GMT de cada dia al convertir t\* a fecha y hora, y la tabla de Tabla 2 son promedios diarios.
