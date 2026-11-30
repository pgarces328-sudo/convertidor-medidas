# ConverTech · Convertidor de magnitudes físicas (v2)

**Actividad 3.3.1 · Taller de aprendizaje — Física aplicada al ADSO**
Aplicación con **inicio de sesión y registro de usuarios** que convierte magnitudes físicas (longitud, área,
volumen, masa, tiempo y temperatura) aplicando factores de conversión, fórmulas especiales y validación de datos.

> **Acceso:** puedes **registrarte con cualquier correo** (Gmail, Outlook, institucional…). También existe una
> cuenta de prueba: `aprendiz@adso.sena.edu.co` · contraseña `adso2026` (botón «Usar cuenta de demostración»).
> Los usuarios se guardan en el navegador (`localStorage`) y la contraseña se almacena como hash didáctico con sal.

---

## 1. Contenido del paquete

| Archivo | Qué es |
|---|---|
| `index.html` | **Aplicación web v2.1** (producto 6): login y registro de usuarios con validaciones, riel de navegación, tarjeta de conversión, procedimiento paso a paso, tabla de equivalencias, historial, precisión configurable y vista **“Diseño del algoritmo”** (menú, variables, proceso y salida). Se abre con doble clic: no necesita servidor ni internet. |
| `index-v1-clasico.html` | Versión anterior (interfaz clara sin login), conservada como respaldo. |
| `convertidor.py` | **Versión consola** en Python 3 del mismo algoritmo (menú numérico, validaciones, factores, fórmulas de temperatura, resumen de sesión). |
| `informe-tecnico.html` | **Informe técnico** (productos 2, 3, 4 y 5): análisis, tabla de unidades, diseño del menú, diccionario de variables, pseudocódigo, validaciones, diagrama de flujo y casos de prueba. |
| `informe-tecnico.pdf` | El mismo informe listo para imprimir o entregar (15 páginas, A4). |
| `README.md` | Esta guía. |

## 2. Cómo usarlo

**Aplicación web**

1. Abrir `index.html` en cualquier navegador (Chrome, Edge, Firefox).
2. Iniciar sesión con tu correo y contraseña, o crear una cuenta con «Regístrate» (nombre, correo,
   contraseña con medidor de seguridad, confirmación y aceptación de datos).
3. Elegir la magnitud en el panel **Magnitudes** de la derecha (1 a 6).
4. Escribir el valor (acepta coma o punto decimal: `4,5` = `4.5`).
5. Elegir unidad de origen y de destino; el resultado aparece de inmediato.
6. Botones: **Convertir** (guarda en el historial), **Invertir** (`Alt + S`), **Copiar**, **Nueva**.
7. Riel izquierdo: Convertidor · Tabla de equivalencias · Historial · **Diseño del algoritmo** ·
   cerrar sesión.
8. Atajos: `Enter` convierte, `Alt + S` invierte las unidades.

**Versión consola**

```bash
python3 convertidor.py            # menú interactivo
python3 convertidor.py --autotest # 21 pruebas automáticas del motor
```

## 3. Cómo se resuelve cada producto del taller

| Producto | Dónde está |
|---|---|
| 1. Preguntas de comprensión | Cuaderno del aprendiz (trabajo personal) |
| 2. Tabla de magnitudes, unidades y factores | Informe, sección **02** (Tabla 1 y Tabla 2) |
| 3. Análisis del problema y solución | Informe, sección **01** |
| 4. Menú, variables, proceso y salida | Informe, secciones **03, 04, 05 y 07** + la propia app (riel → **Diseño del algoritmo**) |
| 5. Diagrama de flujo | Informe, sección **06** (Figura 1) |
| 6. Prototipo funcional | `index.html` y `convertidor.py` |

## 4. Reglas de cálculo implementadas

- **Magnitudes lineales:** `resultado = (valor × factor_origen) ÷ factor_destino`, con paso obligatorio
  por la unidad base del SI (m, m², m³, kg, s).
- **Temperatura:** siempre pasa por Celsius.
  `°F = (°C × 1,8) + 32` · `°C = (°F − 32) ÷ 1,8` · `K = °C + 273,15` · `°C = K − 273,15`.
- **Validaciones:** campo vacío, dato no numérico, negativos (excepto temperatura), valores bajo el cero
  absoluto (−273,15 °C), unidades ajenas a la magnitud y origen igual a destino.
- **Formato:** coma decimal y punto de miles (es-CO); precisión automática o fija (2, 3, 4, 6 decimales).

## 5. Verificación

- `python3 convertidor.py --autotest` → **21/21 pruebas correctas** (18 conversiones + 3 validaciones).
- Las mismas cifras se comprobaron en la app web; el detalle está en la Tabla 5 del informe.
- Casos de referencia: `8 mm = 0,3149606 in` · `15 ft = 4,572 m` · `24 in = 60,96 cm` · `1 m² = 10.000 cm²` ·
  `40 gal = 151,416471 L` · `4,5 lb = 2,0411657 kg` · `1,5 h = 5.400 s` · `75 °C = 167 °F` ·
  `350 K = 76,85 °C`.

## 6. Notas de precisión

- Se corrigió el apunte del cuaderno que decía «Kilómetro (Kg)»: el símbolo correcto es **km**
  (`kg` es kilogramo, unidad de masa).
- `1 m = 3,281 ft` del apunte es un redondeo; el software usa `0,3048` exacto y redondea solo al mostrar.

## 7. Novedades de la versión 2

- **Registro de usuarios** con cualquier correo: nombre, correo (con control de duplicados), contraseña con
  medidor de seguridad, confirmación y aceptación de tratamiento de datos.
- **Inicio de sesión** contra los usuarios registrados: correo no registrado, contraseña incorrecta,
  opción “Recordarme”, sesión persistente y cierre de sesión. Cuenta de prueba integrada.
- **Rediseño tipo tablero** con el estilo de la plantilla entregada: riel lateral morado, tarjetas blancas
  redondeadas, tarjeta morada degradada para la entrada/resultado, tarjeta rosa degradada para el
  procedimiento y tres tarjetas de resumen (magnitud, precisión, historial).
- **Navegación por vistas**: Convertidor, Tabla de equivalencias, Historial y **Diseño del algoritmo**
  (menú, variables y entrada, proceso y salida documentados dentro de la app).
- Sin dependencias externas: funciona sin internet y sin servidor.

## 8. Publicarla con un enlace gratuito

La app es un único `index.html` autónomo (sin backend, sin CDN, sin internet), así que se puede publicar en el plan gratuito de cualquier hosting estático y **no requiere pago ni tarjeta**:

- **GitHub Pages:** subir `index.html` a un repositorio público y activar *Settings → Pages* → `https://TU-USUARIO.github.io/convertech/`
- **Netlify Drop:** arrastrar la carpeta en `app.netlify.com/drop` → enlace inmediato
- **Cloudflare Pages:** *Upload assets* → `https://convertech.pages.dev`
- **Sin internet:** abrir `ConverTech-Convertidor-Unidades.html` con doble clic

Los usuarios registrados y el historial se guardan en el `localStorage` de cada navegador, no en un servidor. Guía paso a paso en `../PUBLICAR-GRATIS.md`.
