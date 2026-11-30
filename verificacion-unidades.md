# Verificación de funcionalidad · ConverTech

**Actividad 3.3.1 · Física aplicada al ADSO**

Prueba automática en navegador de **todas las combinaciones** de unidades del convertidor.

Valor de prueba: **7,5** en cada unidad de origen. Cada resultado se comparó contra el cálculo independiente con los factores exactos del SI (tolerancia relativa 2 × 10⁻⁷).

## Resumen

| Magnitud | Unidades | Conversiones probadas | Unidad base | Resultado |
|---|---|---|---|---|
| Longitud | 6 (m, mm, cm, km, in, ft) | 36 | m | ✅ 36/36 correctas |
| Área | 4 (m², cm², in², ft²) | 16 | m² | ✅ 16/16 correctas |
| Volumen | 5 (m³, L, mL, ft³, gal) | 25 | m³ | ✅ 25/25 correctas |
| Masa | 5 (kg, g, mg, lb, oz) | 25 | kg | ✅ 25/25 correctas |
| Tiempo | 4 (s, ms, min, h) | 16 | s | ✅ 16/16 correctas |
| Temperatura | 3 (°C, °F, K) | 9 | °C | ✅ 9/9 correctas |
| **Total** | **27** | **127** | — | ✅ **127/127** |

> Incluye los 27 casos de origen = destino (que devuelven el mismo valor sin operar). Conversiones distintas: **100**.

## Longitud (base m)

Resultado de convertir **7,5** desde la unidad de la fila hacia la unidad de la columna:

| de \ a | m | mm | cm | km | in | ft |
|---|---|---|---|---|---|---|
| **m** | **7,5** | 7.500 | 750 | 0,0075 | 295,275591 | 24,6062992 |
| **mm** | 0,0075 | **7,5** | 0,75 | 0,0000075 | 0,295275591 | 0,0246062992 |
| **cm** | 0,075 | 75 | **7,5** | 0,000075 | 2,95275591 | 0,246062992 |
| **km** | 7.500 | 7.500.000 | 750.000 | **7,5** | 295.275,591 | 24.606,2992 |
| **in** | 0,1905 | 190,5 | 19,05 | 0,0001905 | **7,5** | 0,625 |
| **ft** | 2,286 | 2.286 | 228,6 | 0,002286 | 90 | **7,5** |

## Área (base m²)

Resultado de convertir **7,5** desde la unidad de la fila hacia la unidad de la columna:

| de \ a | m² | cm² | in² | ft² |
|---|---|---|---|---|
| **m²** | **7,5** | 75.000 | 11.625,0233 | 80,7293281 |
| **cm²** | 0,00075 | **7,5** | 1,16250233 | 0,00807293281 |
| **in²** | 0,0048387 | 48,387 | **7,5** | 0,0520833333 |
| **ft²** | 0,6967728 | 6.967,728 | 1.080 | **7,5** |

## Volumen (base m³)

Resultado de convertir **7,5** desde la unidad de la fila hacia la unidad de la columna:

| de \ a | m³ | L | mL | ft³ | gal |
|---|---|---|---|---|---|
| **m³** | **7,5** | 7.500 | 7.500.000 | 264,86 | 1.981,29039 |
| **L** | 0,0075 | **7,5** | 7.500 | 0,26486 | 1,98129039 |
| **mL** | 0,0000075 | 0,0075 | **7,5** | 0,00026486 | 0,00198129039 |
| **ft³** | 0,212376349 | 212,376349 | 212.376,349 | **7,5** | 56,1038961 |
| **gal** | 0,0283905884 | 28,3905884 | 28.390,5884 | 1,00260417 | **7,5** |

## Masa (base kg)

Resultado de convertir **7,5** desde la unidad de la fila hacia la unidad de la columna:

| de \ a | kg | g | mg | lb | oz |
|---|---|---|---|---|---|
| **kg** | **7,5** | 7.500 | 7.500.000 | 16,5346697 | 264,554715 |
| **g** | 0,0075 | **7,5** | 7.500 | 0,0165346697 | 0,264554715 |
| **mg** | 0,0000075 | 0,0075 | **7,5** | 0,0000165346697 | 0,000264554715 |
| **lb** | 3,40194278 | 3.401,94278 | 3.401.942,78 | **7,5** | 120 |
| **oz** | 0,212621423 | 212,621423 | 212.621,423 | 0,46875 | **7,5** |

## Tiempo (base s)

Resultado de convertir **7,5** desde la unidad de la fila hacia la unidad de la columna:

| de \ a | s | ms | min | h |
|---|---|---|---|---|
| **s** | **7,5** | 7.500 | 0,125 | 0,00208333333 |
| **ms** | 0,0075 | **7,5** | 0,000125 | 0,00000208333333 |
| **min** | 450 | 450.000 | **7,5** | 0,125 |
| **h** | 27.000 | 27.000.000 | 450 | **7,5** |

## Temperatura (base °C)

Resultado de convertir **7,5** desde la unidad de la fila hacia la unidad de la columna:

| de \ a | °C | °F | K |
|---|---|---|---|
| **°C** | **7,5** | 45,5 | 280,65 |
| **°F** | -13,6111111 | **7,5** | 259,538889 |
| **K** | -265,65 | -446,17 | **7,5** |

## Otras verificaciones

| Control | Caso | Comportamiento observado | Estado |
|---|---|---|---|
| Entrada no numérica | `abc` m → cm | «abc» no es un número válido. | ✅ |
| Valor negativo | −5 m → cm | La longitud no admite cantidades negativas. | ✅ |
| Cero absoluto | −300 °C → K | Valor por debajo del cero absoluto (−273,15 °C). | ✅ |
| Negativo permitido en temperatura | −40 °C → °F | −40 °F (correcto) | ✅ |
| Coma decimal | 4,5 lb → kg | 2,04116567 kg | ✅ |
| Origen = destino | 7 h → h | 7 h sin operar | ✅ |
| Precisión 2 decimales | 15 ft → m | 4,57 m | ✅ |
| Precisión 4 decimales | 15 ft → m | 4,5720 m | ✅ |
| Precisión 6 decimales | 15 ft → m | 4,572000 m | ✅ |
| Tabla de equivalencias | 6 magnitudes | Filas correctas en todas (temperatura usa fórmulas) | ✅ |
| Vista «Diseño del algoritmo» | 4 pestañas | Menú, Variables, Proceso y Salida abren | ✅ |
| Historial | 12 conversiones | Se guardan y se pueden reutilizar | ✅ |
| Errores de JavaScript | Sesión completa | Ninguno | ✅ |

## Qué está cubierto y qué no

**Cubierto (todo funcional):** las 6 magnitudes del taller con las 27 unidades del material de estudio,
las 127 combinaciones posibles, las fórmulas especiales de temperatura, la validación de datos, el control
de precisión, el historial y las cuatro pestañas del diseño del algoritmo.

**No incluido (fuera del alcance del taller):** otras unidades del mismo sistema —yarda, milla, hectárea,
acre, onza líquida, galón imperial— y magnitudes derivadas como velocidad, presión, fuerza o energía.
El catálogo está centralizado en `DATA` (JavaScript) y `MAGNITUDES` (Python), de modo que agregar una unidad
solo requiere una línea con su factor respecto a la unidad base.
