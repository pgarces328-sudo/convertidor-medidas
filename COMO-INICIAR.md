# Cómo iniciar ConverTech

Todo funciona **sin internet y sin instalar nada**. Hay tres cosas que puedes abrir.

---

## 1. La aplicación web (lo principal)

1. **Descarga** el archivo `ConverTech-Convertidor-Unidades.html` (botón de descarga del visor).
2. **Doble clic** sobre el archivo. Se abre en tu navegador (Chrome, Edge o Firefox).
   - También puedes arrastrarlo a una pestaña del navegador.
   - No necesita servidor, ni XAMPP, ni instalar programas.
3. Verás la pantalla de **Iniciar sesión**. Tienes dos caminos:

   **a) Entrar rápido con la cuenta de prueba**
   - Clic en **“Usar cuenta de demostración”** → se llenan los datos
   - Clic en **“Iniciar sesión”**
   - Usuario: `aprendiz@adso.sena.edu.co` · Contraseña: `adso2026`

   **b) Crear tu propia cuenta**
   - Clic en **“Regístrate”** (abajo, junto a “¿No tienes cuenta?”)
   - Escribe nombre, tu correo normal (Gmail, Outlook, etc.), contraseña (mínimo 6 caracteres) y repítela
   - Marca la casilla de tratamiento de datos → **“Crear cuenta y entrar”**

4. Ya dentro, para convertir:
   - Elige la magnitud en el panel **Magnitudes** de la derecha (Longitud, Área, Volumen, Masa, Tiempo, Temperatura)
   - Escribe el **valor** (puedes usar coma: `4,5`)
   - Elige **unidad de origen** y **unidad de destino**
   - Clic en **Convertir** → el resultado aparece en la tarjeta morada y el procedimiento en la rosa

5. En el **riel morado de la izquierda**:
   - ⇄ Convertidor · ▤ Tabla de equivalencias · 🕐 Historial · 📄 Diseño del algoritmo · ⎋ Cerrar sesión

**Atajos:** `Enter` convierte · `Alt + S` invierte las unidades.

> Si abres el archivo solo en la vista previa del chat, el navegador puede bloquear el
> almacenamiento: para que **recuerde las cuentas y el historial**, ábrelo descargado en Chrome/Edge.

---

## 2. La versión de consola (Python)

Requisito: tener Python 3 instalado (`python --version` en la terminal debe responder).

Desde la carpeta del proyecto:

```bash
python3 convertidor.py            # abre el menú numérico 1–6 (0 = salir)
python3 convertidor.py --autotest # corre las 21 pruebas automáticas
```

En Windows normalmente se escribe `python convertidor.py`.

---

## 4. Abrirlo en Visual Studio Code

El proyecto ya incluye la carpeta **`.vscode/`** con todo configurado.

1. **Descarga el ZIP** `ConverTech-convertidor-unidades.zip` y **descomprímelo** (clic derecho → Extraer todo).
   Debe quedarte una carpeta llamada `convertidor-unidades`.
2. Abre **Visual Studio Code** → menú **Archivo → Abrir carpeta…** (File → Open Folder)
   y selecciona la carpeta `convertidor-unidades`. *No abras solo el archivo suelto: abre la carpeta.*
3. VS Code mostrará un aviso **“Este espacio de trabajo tiene recomendaciones de extensiones”** →
   clic en **Instalar** (instala *Live Server* y *Python*). Si no aparece, instálalas desde el panel
   de extensiones (`Ctrl + Shift + X`): **Live Server** (Ritwick Dey) y **Python** (Microsoft).
4. **Para ver la app:** en el explorador de la izquierda, clic derecho sobre **`index.html`** →
   **“Open with Live Server”**. Se abre el navegador en `http://localhost:5500/index.html`.
   *(Así el navegador no bloquea el guardado de usuarios ni el botón Copiar.)*
   - Alternativa sin extensión: `Ctrl + ñ` para abrir la terminal y ejecutar
     `python -m http.server 5500`, luego abrir `http://localhost:5500/index.html`.
   - Alternativa más simple: clic derecho sobre `index.html` → **Reveal in File Explorer** → doble clic.
5. **Para la versión de consola:** `Ctrl + ñ` (terminal integrada) y escribe
   `python convertidor.py` (en Windows) o `python3 convertidor.py` (Mac/Linux).
6. **Atajos ya listos** en el menú **Terminal → Run Task…** (`Ctrl + Shift + P` → “Run Task”):
   - `1 · Abrir la app en el navegador (servidor local)`
   - `2 · Convertidor en consola`
   - `3 · Pruebas automáticas (21)`
   Y para depurar: panel **Run and Debug** (`Ctrl + Shift + D`) → **“Depurar convertidor.py”**.

### Qué hay dentro de la carpeta

```
convertidor-unidades/
├── index.html                 ← la aplicación (ábrela con Live Server)
├── convertidor.py             ← versión consola en Python
├── informe-tecnico.html       ← informe para ver en el navegador
├── informe-tecnico.pdf        ← informe para imprimir / entregar
├── verificacion-unidades.md   ← matriz de las 127 conversiones probadas
├── README.md · COMO-INICIAR.md
├── index-v1-clasico.html      ← versión anterior (respaldo)
└── .vscode/                   ← extensiones, tareas y depuración listas
```

---

## 3. El informe (para entregar)

- `informe-tecnico.pdf` → ábrelo con cualquier lector de PDF (16 páginas, listo para imprimir).
- `informe-tecnico.html` → se abre en el navegador; desde ahí puedes usar **Ctrl + P → Guardar como PDF**.
- `verificacion-unidades.md` → matriz completa de las 127 conversiones probadas.

---

## Problemas frecuentes

| Situación | Solución |
|---|---|
| No abre nada al hacer doble clic | Clic derecho → **Abrir con** → Chrome / Edge |
| “Este navegador no permite copiar” | El portapapeles requiere HTTPS o archivo local; abre el archivo descargado, no la vista previa |
| La cuenta no queda guardada | El navegador está en modo incógnito o bloqueó el almacenamiento; usa una ventana normal |
| Quiero empezar de cero (borrar usuarios e historial) | Ctrl + Shift + Supr → borrar datos del sitio, o abrir en una ventana de incógnito |
| `python` no se reconoce | Instala Python desde python.org y marca “Add Python to PATH” |
