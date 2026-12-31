#!/usr/bin/env python3
"""Instala el skill `benchme` en los 3 entornos (OpenAI Codex, Anthropic Claude Code y
Google Antigravity/Gemini) mediante enlaces simbólicos hacia una única carpeta canónica.

Uso:
    python3 scripts/instalar.py            instala o verifica enlaces en los 3 motores
    python3 scripts/instalar.py --estado   muestra qué motores ven el skill hoy
    python3 scripts/instalar.py --quitar   quita los enlaces (sin borrar la carpeta canónica)
"""

import os
import sys

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Nombre fijo: la carpeta puede llamarse distinto (el ZIP de GitHub se descomprime como benchme-main).
SKILL_NAME = "benchme"

# Rutas globales estándar de descubrimiento por motor:
# - OpenAI Codex (y estándar abierto Agent Skills): ~/.agents/skills/<name>
# - Anthropic Claude Code:                          ~/.claude/skills/<name>
# - Google Antigravity / Gemini:                    ~/.gemini/config/skills/<name>
DESTINOS = [
    ("OpenAI Codex (estándar ~/.agents)", os.path.expanduser(f"~/.agents/skills/{SKILL_NAME}")),
    ("Anthropic Claude Code", os.path.expanduser(f"~/.claude/skills/{SKILL_NAME}")),
    ("Google Antigravity / Gemini", os.path.expanduser(f"~/.gemini/config/skills/{SKILL_NAME}")),
]


def estado():
    print(f"Carpeta canónica: {SKILL_DIR}\n")
    for motor, ruta in DESTINOS:
        if os.path.realpath(ruta) == os.path.realpath(SKILL_DIR) and os.path.exists(ruta):
            tipo = "enlace" if os.path.islink(ruta) else "carpeta canónica"
            print(f"  [OK]   {motor}: {ruta} ({tipo})")
        elif os.path.exists(ruta) or os.path.islink(ruta):
            print(f"  [DIFF] {motor}: existe algo distinto en {ruta}")
        else:
            print(f"  [FALTA] {motor}: {ruta}")


def procesar(quitar: bool):
    real_origen = os.path.realpath(SKILL_DIR)
    for motor, ruta in DESTINOS:
        if os.path.realpath(ruta) == real_origen and not os.path.islink(ruta):
            print(f"{motor}: es la carpeta canónica ({ruta}).")
            continue

        if os.path.islink(ruta):
            if os.path.realpath(ruta) == real_origen:
                if quitar:
                    os.remove(ruta)
                    print(f"{motor}: enlace quitado ({ruta}).")
                else:
                    print(f"{motor}: ya estaba enlazado ({ruta}).")
                continue
            if os.path.exists(ruta):
                print(f"{motor}: {ruta} apunta a otra carpeta ({os.path.realpath(ruta)}); no lo toqué.")
                if not quitar:
                    print("  Para usar esta copia, corre antes `instalar.py --quitar` desde la otra carpeta.")
                continue
            if quitar:
                print(f"{motor}: {ruta} es un enlace roto a otra carpeta; no lo toqué.")
                continue
            os.remove(ruta)  # enlace roto: su carpeta ya no existe, se reemplaza
        elif os.path.exists(ruta):
            print(f"{motor}: ya existe una carpeta distinta en {ruta}; no la toqué.")
            continue

        if quitar:
            print(f"{motor}: no había enlace.")
            continue

        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        os.symlink(SKILL_DIR, ruta)
        print(f"{motor}: instalado en {ruta} -> {SKILL_DIR}")

    if not quitar:
        print("\nTerminado. Abre una sesión nueva en cada motor para cargar `benchme`.")


def main():
    args = set(sys.argv[1:])
    if "--estado" in args:
        estado()
    elif "--quitar" in args:
        procesar(quitar=True)
    else:
        procesar(quitar=False)


if __name__ == "__main__":
    main()
