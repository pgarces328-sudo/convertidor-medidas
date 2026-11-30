#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=============================================================================
 CONVERTECH · Convertidor de magnitudes físicas (versión consola)
 Actividad 3.3.1 · Física aplicada al Análisis y Desarrollo de Software
-----------------------------------------------------------------------------
 Producto 6 del taller: prototipo funcional en Python.
 Implementa: menú de magnitudes, lectura y validación de datos, factores de
 conversión, fórmulas especiales de temperatura, salida con símbolo de unidad
 y repetición del proceso sin reiniciar el programa.

 Ejecución:  python3 convertidor.py
 Pruebas:    python3 convertidor.py --autotest
=============================================================================
"""

from __future__ import annotations

import sys
from datetime import datetime

CERO_ABSOLUTO_C = -273.15

# ---------------------------------------------------------------------------
# 1. DATOS: magnitudes, unidades y factores de conversión
#    Cada unidad guarda su factor respecto a la unidad base del SI.
# ---------------------------------------------------------------------------
MAGNITUDES: dict[str, dict] = {
    "1": {
        "clave": "longitud", "nombre": "Longitud", "base": "m",
        "unidades": {
            "m":  ("Metro",      1.0),
            "mm": ("Milímetro",  0.001),
            "cm": ("Centímetro", 0.01),
            "km": ("Kilómetro",  1000.0),
            "in": ("Pulgada",    0.0254),
            "ft": ("Pie",        0.3048),
        },
    },
    "2": {
        "clave": "area", "nombre": "Área", "base": "m²",
        "unidades": {
            "m²":  ("Metro cuadrado",      1.0),
            "cm²": ("Centímetro cuadrado", 0.0001),
            "in²": ("Pulgada cuadrada",    0.00064516),
            "ft²": ("Pie cuadrado",        0.09290304),
        },
    },
    "3": {
        "clave": "volumen", "nombre": "Volumen", "base": "m³",
        "unidades": {
            "m³":  ("Metro cúbico", 1.0),
            "L":   ("Litro",        0.001),
            "mL":  ("Mililitro",    0.000001),
            "ft³": ("Pie cúbico",   0.028316846592),
            "gal": ("Galón (US)",   0.003785411784),
        },
    },
    "4": {
        "clave": "masa", "nombre": "Masa", "base": "kg",
        "unidades": {
            "kg": ("Kilogramo", 1.0),
            "g":  ("Gramo",     0.001),
            "mg": ("Miligramo", 0.000001),
            "lb": ("Libra",     0.45359237),
            "oz": ("Onza",      0.028349523125),
        },
    },
    "5": {
        "clave": "tiempo", "nombre": "Tiempo", "base": "s",
        "unidades": {
            "s":   ("Segundo",     1.0),
            "ms":  ("Milisegundo", 0.001),
            "min": ("Minuto",      60.0),
            "h":   ("Hora",        3600.0),
        },
    },
    "6": {
        "clave": "temperatura", "nombre": "Temperatura", "base": "°C",
        "especial": True,
        "unidades": {
            "°C": ("Grado Celsius",    None),
            "°F": ("Grado Fahrenheit", None),
            "K":  ("Kelvin",           None),
        },
    },
}

ANCHO = 74


# ---------------------------------------------------------------------------
# 2. UTILIDADES DE FORMATO
# ---------------------------------------------------------------------------
def num(valor: float, decimales: int = 6) -> str:
    """Formatea un número al estilo español: coma decimal y punto de miles."""
    if valor == 0:
        return "0"
    if abs(valor) >= 1e12 or abs(valor) < 1e-7:
        return f"{valor:.4e}".replace(".", ",")
    txt = f"{valor:,.{decimales}f}".rstrip("0").rstrip(".")
    return txt.replace(",", "\u00a0").replace(".", ",").replace("\u00a0", ".")


def linea(car: str = "─", ancho: int = ANCHO) -> str:
    return car * ancho


def titulo(texto: str) -> None:
    print("\n" + linea("═"))
    print(texto.center(ANCHO))
    print(linea("═"))


# ---------------------------------------------------------------------------
# 3. LÓGICA DE CONVERSIÓN
# ---------------------------------------------------------------------------
def a_celsius(valor: float, unidad: str) -> float:
    if unidad == "°C":
        return valor
    if unidad == "°F":
        return (valor - 32) / 1.8
    if unidad == "K":
        return valor - 273.15
    raise ValueError(f"Unidad de temperatura no válida: {unidad}")


def desde_celsius(celsius: float, unidad: str) -> float:
    if unidad == "°C":
        return celsius
    if unidad == "°F":
        return celsius * 1.8 + 32
    if unidad == "K":
        return celsius + 273.15
    raise ValueError(f"Unidad de temperatura no válida: {unidad}")


def convertir(magnitud: dict, valor: float, origen: str, destino: str) -> dict:
    """Convierte y devuelve resultado + traza del procedimiento."""
    unidades = magnitud["unidades"]
    if origen not in unidades or destino not in unidades:
        return {"ok": False, "error": "Unidad incompatible con la magnitud elegida."}

    pasos: list[str] = []

    if magnitud.get("especial"):                       # ---- Temperatura
        if a_celsius(valor, origen) < CERO_ABSOLUTO_C:
            return {"ok": False,
                    "error": "Valor por debajo del cero absoluto (-273,15 °C)."}
        if origen == destino:
            return {"ok": True, "resultado": valor, "pasos": ["Misma unidad: sin cambios."],
                    "iguales": True}
        c = a_celsius(valor, origen)
        if origen == "°F":
            pasos.append(f"°C = (°F - 32) ÷ 1,8 = ({num(valor)} - 32) ÷ 1,8 = {num(c)} °C")
        elif origen == "K":
            pasos.append(f"°C = K - 273,15 = {num(valor)} - 273,15 = {num(c)} °C")
        else:
            pasos.append(f"Partimos de Celsius: {num(valor)} °C")

        if destino == "°F":
            r = desde_celsius(c, "°F")
            pasos.append(f"°F = (°C × 1,8) + 32 = ({num(c)} × 1,8) + 32 = {num(r)} °F")
        elif destino == "K":
            r = desde_celsius(c, "K")
            pasos.append(f"K = °C + 273,15 = {num(c)} + 273,15 = {num(r)} K")
        else:
            r = c
            pasos.append(f"Resultado en Celsius: {num(r)} °C")
        return {"ok": True, "resultado": r, "pasos": pasos}

    # ---- Magnitudes con factor multiplicativo
    f_origen = unidades[origen][1]
    f_destino = unidades[destino][1]
    if origen == destino:
        return {"ok": True, "resultado": valor, "pasos": ["Misma unidad: sin cambios."],
                "iguales": True}

    en_base = valor * f_origen
    pasos.append(f"Paso 1 · a la unidad base ({magnitud['base']}): "
                 f"{num(valor)} {origen} × {num(f_origen)} = {num(en_base)} {magnitud['base']}")
    resultado = en_base / f_destino
    pasos.append(f"Paso 2 · a la unidad destino ({destino}): "
                 f"{num(en_base)} {magnitud['base']} ÷ {num(f_destino)} = {num(resultado)} {destino}")
    directo = f_origen / f_destino
    pasos.append(f"Factor directo: 1 {origen} = {num(directo)} {destino}")
    return {"ok": True, "resultado": resultado, "pasos": pasos, "factor": directo}


# ---------------------------------------------------------------------------
# 4. VALIDACIÓN DE ENTRADAS
# ---------------------------------------------------------------------------
def leer_numero(mensaje: str, magnitud: dict, unidad: str) -> float | None:
    """Lee un número validando: campo vacío, dato no numérico y signo."""
    while True:
        crudo = input(mensaje).strip().replace(" ", "")
        if crudo == "":
            print("  ✗ Error: el campo no puede quedar vacío.")
            continue
        try:
            valor = float(crudo.replace(".", "").replace(",", ".")) \
                if crudo.count(",") == 1 and crudo.count(".") > 0 \
                else float(crudo.replace(",", "."))
        except ValueError:
            print(f"  ✗ Error: «{crudo}» no es un número válido. Intenta de nuevo.")
            continue

        if magnitud.get("especial"):
            if a_celsius(valor, unidad) < CERO_ABSOLUTO_C:
                print("  ✗ Error: temperatura inferior al cero absoluto (-273,15 °C).")
                continue
        elif valor < 0:
            print(f"  ✗ Error: la {magnitud['nombre'].lower()} no admite valores negativos.")
            continue
        return valor


def elegir_unidad(magnitud: dict, etiqueta: str) -> str:
    simbolos = list(magnitud["unidades"].keys())
    print(f"\n  Unidades de {etiqueta}:")
    for i, s in enumerate(simbolos, start=1):
        print(f"    {i}. {s:<5} {magnitud['unidades'][s][0]}")
    while True:
        op = input(f"  Selecciona el número de la unidad de {etiqueta}: ").strip()
        if op.isdigit() and 1 <= int(op) <= len(simbolos):
            return simbolos[int(op) - 1]
        print("  ✗ Opción inválida: elige un número del listado.")


# ---------------------------------------------------------------------------
# 5. MENÚ Y FLUJO PRINCIPAL
# ---------------------------------------------------------------------------
def mostrar_menu() -> None:
    titulo("CONVERTECH · CONVERTIDOR DE MAGNITUDES FÍSICAS")
    print(" Empresa de soporte tecnológico · unificación de unidades")
    print(linea())
    for clave, m in MAGNITUDES.items():
        unidades = ", ".join(m["unidades"].keys())
        print(f"  {clave}. {m['nombre']:<12} ({unidades})")
    print("  0. Salir")
    print(linea())


def main() -> None:
    historial: list[str] = []
    while True:                                   # repetición sin reiniciar
        mostrar_menu()
        opcion = input("  Selecciona una magnitud: ").strip()

        if opcion == "0":
            if historial:
                print("\n" + linea("═"))
                print("RESUMEN DE LA SESIÓN".center(ANCHO))
                print(linea("═"))
                for i, h in enumerate(reversed(historial), start=1):
                    print(f"  {i}. {h}")
            print("\n  Gracias por usar ConverTech. ¡Éxitos en el proyecto!\n")
            return

        if opcion not in MAGNITUDES:
            print("  ✗ Opción inválida: digita un número del 0 al 6.")
            continue

        magnitud = MAGNITUDES[opcion]
        titulo(f"{magnitud['nombre'].upper()} · unidad base {magnitud['base']}")

        origen = elegir_unidad(magnitud, "origen")
        valor = leer_numero(f"\n  Valor en {origen}: ", magnitud, origen)
        if valor is None:
            continue
        destino = elegir_unidad(magnitud, "destino")

        resultado = convertir(magnitud, valor, origen, destino)
        if not resultado["ok"]:
            print(f"\n  ✗ {resultado['error']}")
            continue

        print("\n" + linea("·"))
        print("  PROCEDIMIENTO")
        for paso in resultado["pasos"]:
            print(f"   • {paso}")
        print(linea("·"))
        print(f"  ✔ RESULTADO: {num(valor)} {origen} = "
              f"{num(resultado['resultado'])} {destino}")
        print(linea("·"))

        historial.append(f"{datetime.now():%H:%M}  {num(valor)} {origen} → "
                         f"{num(resultado['resultado'])} {destino}")

        otra = input("\n  ¿Realizar otra conversión? (s/n): ").strip().lower()
        if otra == "n":
            print("\n  Sesión finalizada. Conversiones realizadas: "
                  f"{len(historial)}")
            for i, h in enumerate(historial, start=1):
                print(f"   {i}. {h}")
            print()
            return


# ---------------------------------------------------------------------------
# 6. PRUEBAS AUTOMÁTICAS (evidencia de validación)
# ---------------------------------------------------------------------------
def autotest() -> int:
    casos = [
        ("longitud", 15, "ft", "m", 4.572),
        ("longitud", 8, "mm", "in", 0.3149606299),
        ("longitud", 1, "m", "mm", 1000.0),
        ("longitud", 24, "in", "cm", 60.96),
        ("longitud", 6.5, "m", "ft", 21.3254593176),
        ("area", 1, "m²", "cm²", 10000.0),
        ("area", 1, "in²", "cm²", 6.4516),
        ("volumen", 1, "gal", "L", 3.785411784),
        ("volumen", 2, "ft³", "L", 56.633693184),
        ("masa", 1, "kg", "lb", 2.2046226218),
        ("masa", 4.5, "lb", "kg", 2.041165665),
        ("masa", 64, "oz", "kg", 1.81436948),
        ("tiempo", 1, "h", "s", 3600.0),
        ("tiempo", 2500, "ms", "s", 2.5),
        ("temperatura", 75, "°C", "°F", 167.0),
        ("temperatura", 77, "°F", "°C", 25.0),
        ("temperatura", 350, "K", "°C", 76.85),
        ("temperatura", 300, "K", "°F", 80.33),
    ]
    fallos = 0
    print(linea("═"))
    print("PRUEBAS AUTOMÁTICAS DEL MOTOR DE CONVERSIÓN".center(ANCHO))
    print(linea("═"))
    for clave, v, de, a, esperado in casos:
        magnitud = next(m for m in MAGNITUDES.values() if m["clave"] == clave)
        r = convertir(magnitud, v, de, a)
        ok = r["ok"] and abs(r["resultado"] - esperado) < max(1e-6, abs(esperado) * 1e-9)
        estado = "OK  " if ok else "FALLA"
        print(f"  [{estado}] {v:>8} {de:<4}→ {a:<4} = {num(r['resultado']):<14} (esperado {num(esperado)})")
        fallos += 0 if ok else 1

    # Casos de validación que DEBEN fallar
    print(linea("·"))
    negativo = convertir(MAGNITUDES["1"], -5, "m", "cm")
    print(f"  [{'OK  ' if negativo['ok'] else 'FALLA'}] valor negativo en longitud → rechazado por validación")
    bajo_cero = convertir(MAGNITUDES["6"], -300, "°C", "K")
    print(f"  [{'OK  ' if not bajo_cero['ok'] else 'FALLA'}] -300 °C → {bajo_cero.get('error', 'no rechazado')}")
    incompatible = convertir(MAGNITUDES["1"], 1, "m", "kg")
    print(f"  [{'OK  ' if not incompatible['ok'] else 'FALLA'}] unidad incompatible m→kg → {incompatible.get('error')}")

    print(linea("═"))
    print(("TODAS LAS PRUEBAS PASARON" if fallos == 0 else f"{fallos} PRUEBAS FALLARON").center(ANCHO))
    print(linea("═") + "\n")
    return fallos


if __name__ == "__main__":
    if "--autotest" in sys.argv:
        sys.exit(autotest())
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\n  Programa interrumpido por el usuario.\n")
