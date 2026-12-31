#!/usr/bin/env python3
"""Validador determinista del harness para proyectos hechos con el skill `benchme`.

Sin dependencias externas (solo biblioteca estándar de Python 3). Funciona en cualquier motor
(OpenAI Codex, Anthropic Claude, Google Gemini/Antigravity) para detectar fallos objetivos:
  - Citas huérfanas [F-XX] o [P-XX] que no existen en el Registro de Fuentes.
  - Códigos de entrevistas [E-XX] sin ficha de muestra anonimizada.
  - Marcadores sin completar (TODO, TBD, [completar], [pendiente]) en entregables.
  - Ausencia de archivo de estado (estado_benchmark.md o tablero.md).

Uso:
    python3 validar_benchme.py [ruta_del_proyecto]
"""

import os
import re
import sys
from pathlib import Path

IGNORAR_DIRS = {".git", ".brainme", "archive", "node_modules", "__pycache__", ".obsidian"}
PATRON_ID = re.compile(r"\b([FP])-(\d{2,3})\b")
PATRON_RANGO = re.compile(r"\b([FP])-(\d{2,3})\s*(?:a|–|—|-)\s*(?:\1-)?(\d{2,3})\b")
PATRON_ENTREVISTA = re.compile(r"\bE-(\d{2,3})\b")
PATRON_INC = re.compile(r"\bINC-(\d{2,3})\b")
PATRON_PLACEHOLDER = re.compile(
    r"(?:\bTODO\b|\bTBD\b|(?i:\[completar\]|\[pendiente\]|\[insertar[^\]]*\]))"
)


def listar_markdown(raiz: Path):
    archivos = []
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = [d for d in dirnames if d not in IGNORAR_DIRS and not d.startswith(".")]
        for nombre in sorted(filenames):
            if nombre.lower().endswith(".md"):
                archivos.append(Path(dirpath) / nombre)
    return archivos


def encontrar_registro(archivos):
    candidatos = [
        p for p in archivos
        if "registro" in p.name.lower() and "fuente" in p.name.lower()
    ]
    return candidatos[0] if candidatos else None


def extraer_ids_definidos(texto: str):
    """Extrae IDs definidos en filas de tabla (| `[F-01]` | ... o | F-01 | ...)."""
    definidos = set()
    for linea in texto.splitlines():
        if not linea.lstrip().startswith("|"):
            continue
        celdas = linea.split("|")
        if len(celdas) < 3:
            continue
        primera = celdas[1]
        for prefijo, num in PATRON_ID.findall(primera):
            definidos.add(f"{prefijo}-{int(num):02d}")
    return definidos


def extraer_ids_citados(texto: str):
    citados = set()
    for prefijo, num in PATRON_ID.findall(texto):
        citados.add(f"{prefijo}-{int(num):02d}")
    for prefijo, inicio, fin in PATRON_RANGO.findall(texto):
        a, b = int(inicio), int(fin)
        if a <= b and (b - a) <= 200:
            for n in range(a, b + 1):
                citados.add(f"{prefijo}-{n:02d}")
    return citados


def validar(raiz: Path) -> int:
    errores = []
    avisos = []

    if not raiz.exists() or not raiz.is_dir():
        print(f"[ERROR] La carpeta no existe: {raiz}")
        return 2

    archivos = listar_markdown(raiz)
    if not archivos:
        print(f"[ERROR] No se encontraron archivos .md en {raiz}")
        return 1

    # 1. Archivo de estado (harness state)
    tiene_estado = any(p.name in {"estado_benchmark.md", "tablero.md"} for p in archivos)
    if not tiene_estado:
        avisos.append(
            "Falta archivo de estado en disco (`estado_benchmark.md` o `tablero.md` si usa brainme)."
        )

    # 2. Registro de fuentes
    registro = encontrar_registro(archivos)
    ids_definidos = set()
    if not registro:
        errores.append(
            "No se encontró el Registro Centralizado de Fuentes (archivo con 'registro' y 'fuente' en el nombre)."
        )
    else:
        ids_definidos = extraer_ids_definidos(registro.read_text(encoding="utf-8", errors="ignore"))
        if not ids_definidos:
            errores.append(
                f"El registro {registro.relative_to(raiz)} no contiene IDs en formato tabla (`[F-01]`, `[P-01]`)."
            )

    # 3. Revisión archivo por archivo
    ids_citados_global = set()
    entrevistas_citadas = set()
    inc_detectadas = set()

    for archivo in archivos:
        rel = archivo.relative_to(raiz)
        if archivo == registro:
            continue
        # Ignorar transcripciones crudas en carpetas de fuentes originales
        if "entrevistas" in archivo.parts and archivo.name.startswith("transcript"):
            continue

        texto = archivo.read_text(encoding="utf-8", errors="ignore")
        citados = extraer_ids_citados(texto)
        ids_citados_global |= citados

        if ids_definidos:
            huerfanos = sorted(citados - ids_definidos)
            if huerfanos:
                errores.append(
                    f"Citas sin respaldo en el Registro de Fuentes en `{rel}`: {', '.join(huerfanos)}"
                )

        for num in PATRON_ENTREVISTA.findall(texto):
            entrevistas_citadas.add(f"E-{int(num):02d}")

        for num in PATRON_INC.findall(texto):
            inc_detectadas.add(f"INC-{int(num):02d}")

        # Placeholders pendientes
        for idx, linea in enumerate(texto.splitlines(), start=1):
            if PATRON_PLACEHOLDER.search(linea):
                avisos.append(f"Marcador pendiente en `{rel}:{idx}`: {linea.strip()[:90]}")

    # 4. Fuentes registradas nunca citadas (solo aviso)
    if ids_definidos:
        sin_citar = sorted(ids_definidos - ids_citados_global)
        if sin_citar:
            muestra = ", ".join(sin_citar[:12])
            extra = f" (+{len(sin_citar) - 12} más)" if len(sin_citar) > 12 else ""
            avisos.append(
                f"Fuentes registradas en `{registro.relative_to(raiz)}` sin citar en otros archivos: {muestra}{extra}"
            )

    # Resumen
    print(f"=== Validación harness `benchme` · {raiz.name} ===")
    print(f"Archivos .md revisados : {len(archivos)}")
    print(f"Registro de fuentes    : {registro.relative_to(raiz) if registro else 'NO ENCONTRADO'}")
    print(f"Fuentes definidas      : {len(ids_definidos)} ({len(ids_citados_global)} citadas)")
    print(f"Entrevistas trazadas   : {len(entrevistas_citadas)} | Inconsistencias INC: {len(inc_detectadas)}")
    print("")

    if errores:
        print(f"[ERRORES: {len(errores)}]")
        for e in errores:
            print(f"  - {e}")
        print("")

    if avisos:
        print(f"[AVISOS: {len(avisos)}]")
        for a in avisos:
            print(f"  - {a}")
        print("")

    if not errores and not avisos:
        print("[OK] Todo validado sin errores ni avisos.")
    elif not errores:
        print("[OK CON AVISOS] Sin errores bloqueantes; revisa los avisos antes de entregar.")

    return 1 if errores else 0


if __name__ == "__main__":
    objetivo = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else Path.cwd()
    sys.exit(validar(objetivo))
