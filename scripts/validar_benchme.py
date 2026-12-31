#!/usr/bin/env python3
"""Validador determinista del harness para proyectos hechos con el skill `benchme`.

Sin dependencias externas (solo biblioteca estándar de Python 3). Funciona en cualquier motor
(OpenAI Codex, Anthropic Claude, Google Gemini/Antigravity) para detectar fallos objetivos:
  - Citas huérfanas [F-XX] o [P-XX] que no existen en el Registro de Fuentes.
  - Códigos repetidos en el registro (dos fuentes o inconsistencias con el mismo número).
  - Inconsistencias INC-XX citadas que no están en el registro.
  - Entrevistas [E-XX] citadas que no están en la muestra de entrevistas.
  - Códigos mal escritos ([F-1] en vez de [F-01]).
  - Capturas de pantalla anotadas en el registro que no existen en disco.
  - Marcadores sin completar (TODO:, TBD, [completar], [pendiente]) en entregables.
  - Ausencia de archivo de estado (estado_benchmark.md o tablero.md).
Y avisa, de forma aproximada, de porcentajes, montos y proporciones sin código de fuente.

Los códigos terminados en 00 (F-00, P-00) son contadores en cero, no citas.

Uso:
    python3 validar_benchme.py [ruta_del_proyecto]
"""

import os
import re
import sys
from pathlib import Path

IGNORAR_DIRS = {".git", ".brainme", "archive", "node_modules", "__pycache__", ".obsidian"}
PATRON_ID = re.compile(r"\b([FPE])-(\d{2,3})\b")
# Rangos: `[F-01]`–`[F-04]`, F-01 a F-04 o F-01–04. Con "a" se exige el segundo prefijo,
# para no confundir "[F-01] a 20 minutos" con un rango.
PATRON_RANGO = re.compile(r"\b([FPE])-(\d{2,3})[\]`]*\s*(?:a|al|hasta|–|—|-)\s*[\[`]*\1-(\d{2,3})\b")
PATRON_RANGO_CORTO = re.compile(r"\b([FPE])-(\d{2,3})[–—-](\d{2,3})\b")
PATRON_MAL_ESCRITO = re.compile(r"\[((?:F|P|E|INC)-\d)\]")
PATRON_CODIGO = re.compile(r"\b(?:[FPE]|INC)-\d{2,3}\b")
PATRON_INC = re.compile(r"\bINC-(\d{2,3})\b")
PATRON_PLACEHOLDER = re.compile(
    r"(?:\bTODO:|\[TODO\]|^\W*TODO\W*$|\bTBD\b|(?i:\[completar\]|\[pendiente\]|\[insertar[^\]]*\]))"
)
PATRON_CIFRA = re.compile(
    r"\d\s?%|(?:S/\.?|US\$|\$|€|£|USD|PEN|EUR)\s?\d|\d\s?(?:€|USD|PEN|EUR|soles|dólares|euros)\b"
    r"|\b\d+ de cada \d+\b|\b\d[\d.,]*\s(?:mil|millones)\b",
    re.IGNORECASE,
)
PATRON_CIFRA_DECLARADA = re.compile(
    r"no disponible en fuentes públicas|no verificado en vivo|propuesta de la ia|hipótesis", re.IGNORECASE
)
PATRON_IMAGEN = re.compile(r"[^`,|\[\]()<>]+\.(?:png|jpe?g|webp|gif|pdf|html?)\b", re.IGNORECASE)
CARPETAS_CON_CIFRAS = {"02_fichas", "04_entregables", "05_exports"}
ARCHIVOS_DE_CONTROL = {
    "estado_benchmark.md", "tablero.md", "bitacora.md", "historial.md",
    "readme.md", "agents.md", "claude.md", "plan_de_benchmark.md", "plan-de-benchmark.md",
}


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
        for prefijo, num in PATRON_ID.findall(primera) + [("INC", n) for n in PATRON_INC.findall(primera)]:
            if int(num):
                definidos.add(f"{prefijo}-{int(num):02d}")
    return definidos


def ids_repetidos(texto: str):
    """Códigos que abren más de una fila del registro."""
    vistos, repetidos = set(), set()
    for linea in texto.splitlines():
        ids = extraer_ids_definidos(linea)
        repetidos |= ids & vistos
        vistos |= ids
    return sorted(repetidos)


def extraer_ids_citados(texto: str):
    citados = set()
    for prefijo, num in PATRON_ID.findall(texto):
        if int(num):
            citados.add(f"{prefijo}-{int(num):02d}")
    for prefijo, inicio, fin in PATRON_RANGO.findall(texto) + PATRON_RANGO_CORTO.findall(texto):
        a, b = int(inicio), int(fin)
        if a <= b and (b - a) <= 200:
            for n in range(max(a, 1), b + 1):
                citados.add(f"{prefijo}-{n:02d}")
    return citados


def cifras_sin_fuente(texto: str):
    """Líneas con porcentajes, montos o proporciones cuyo bloque no cita ningún código.

    Un bloque es una fila de tabla, una viñeta con su continuación o un párrafo. Los títulos no
    se revisan: su sustento va en el texto que sigue.
    """
    bloques, actual, en_codigo = [], [], False
    for idx, linea in enumerate(texto.splitlines(), start=1):
        limpia = linea.strip()
        if limpia.startswith("```"):
            en_codigo = not en_codigo
        cierra = en_codigo or not limpia or limpia.startswith(("```", "#"))
        if cierra or limpia.startswith("|") or re.match(r"(?:[-*+]|\d+[.)])\s", limpia):
            if actual:
                bloques.append(actual)
            actual = []
        if not cierra:
            actual.append((idx, limpia))
    if actual:
        bloques.append(actual)

    hallazgos = []
    for bloque in bloques:
        completo = " ".join(l for _, l in bloque)
        if PATRON_CODIGO.search(completo) or PATRON_CIFRA_DECLARADA.search(completo):
            continue
        hallazgos += [(i, l) for i, l in bloque if PATRON_CIFRA.search(l)][:1]
    return hallazgos


def revisar_respaldos(texto: str, carpeta: Path, raiz: Path):
    """Revisa la columna Respaldo del registro. Devuelve (hay_columna, faltantes, vacíos)."""
    columna, hay_columna, faltantes, vacios = None, False, [], []
    for linea in texto.splitlines():
        if not linea.lstrip().startswith("|"):
            columna = None
            continue
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        titulos = [c.lower() for c in celdas]
        if "respaldo" in titulos:
            columna, hay_columna = titulos.index("respaldo"), True
            continue
        codigo = re.search(r"\bF-\d{2,3}\b", celdas[0])
        if columna is None or not codigo:
            continue
        valor = celdas[columna] if len(celdas) > columna else ""
        if valor.lower().startswith("sin captura") or "http" in valor:
            continue
        rutas = [r.strip() for r in PATRON_IMAGEN.findall(valor)]
        if not rutas:
            vacios.append(codigo.group())
        faltantes += [
            f"{codigo.group()} ({r})" for r in rutas
            if not (carpeta / r).is_file() and not (raiz / r).is_file()
        ]
    return hay_columna, faltantes, vacios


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
    muestra_entrevistas = set()
    inc_definidas = set()
    if not registro:
        errores.append(
            "No se encontró el Registro Centralizado de Fuentes (archivo con 'registro' y 'fuente' en el nombre)."
        )
    else:
        texto_registro = registro.read_text(encoding="utf-8", errors="ignore")
        en_registro = extraer_ids_definidos(texto_registro)
        ids_definidos = {i for i in en_registro if i[0] in "FP"}
        muestra_entrevistas = {i for i in en_registro if i.startswith("E-")}
        inc_definidas = {i for i in en_registro if i.startswith("INC-")}
        sueltos = sorted(extraer_ids_citados(texto_registro) - en_registro)
        hay_columna, faltantes, vacios = revisar_respaldos(texto_registro, registro.parent, raiz)
        repetidos = ids_repetidos(texto_registro)
        if repetidos:
            errores.append(f"Códigos repetidos en el registro, cada uno debe nombrar una sola cosa: {', '.join(repetidos)}")
        if sueltos:
            errores.append(f"Códigos mencionados dentro del registro que no tienen su propia fila: {', '.join(sueltos)}")
        if faltantes:
            errores.append(f"Capturas anotadas en el registro que no existen en disco: {', '.join(faltantes)}")
        if vacios:
            avisos.append(f"Fuentes sin captura ni motivo en la columna Respaldo: {', '.join(vacios)}")
        if ids_definidos and not hay_columna:
            avisos.append("El registro no tiene la columna Respaldo: no se pudo revisar si hay capturas.")
        if not ids_definidos:
            errores.append(
                f"El registro {registro.relative_to(raiz)} no contiene IDs en formato tabla (`[F-01]`, `[P-01]`)."
            )

    # La muestra de entrevistas también puede estar en su propio archivo
    for archivo in archivos:
        if archivo != registro and re.search(r"muestra|entrevistad", archivo.name.lower()):
            ids = extraer_ids_definidos(archivo.read_text(encoding="utf-8", errors="ignore"))
            muestra_entrevistas |= {i for i in ids if i.startswith("E-")}

    # 3. Revisión archivo por archivo
    ids_citados_global = set()
    entrevistas_citadas = set()
    inc_detectadas = set()
    cifras = []

    for archivo in archivos:
        rel = archivo.relative_to(raiz)
        if archivo == registro:
            continue
        # Ignorar transcripciones crudas en carpetas de fuentes originales
        if "entrevistas" in archivo.parts and archivo.name.startswith("transcript"):
            continue

        texto = archivo.read_text(encoding="utf-8", errors="ignore")
        todos = extraer_ids_citados(texto)
        citados = {i for i in todos if not i.startswith("E-")}
        entrevistas = todos - citados
        entrevistas_citadas |= entrevistas
        if archivo.name.lower() not in ARCHIVOS_DE_CONTROL:
            ids_citados_global |= citados

        if ids_definidos:
            huerfanos = sorted(citados - ids_definidos)
            if huerfanos:
                errores.append(
                    f"Citas sin respaldo en el Registro de Fuentes en `{rel}`: {', '.join(huerfanos)}"
                )

        sin_muestra = sorted(entrevistas - muestra_entrevistas)
        if sin_muestra:
            errores.append(
                f"Entrevistas citadas en `{rel}` que no están en la muestra de entrevistas: {', '.join(sin_muestra)}"
            )

        mal_escritos = sorted(set(PATRON_MAL_ESCRITO.findall(texto)))
        if mal_escritos:
            errores.append(
                f"Códigos mal escritos en `{rel}` (usa dos dígitos, como F-01): {', '.join(mal_escritos)}"
            )

        inc_citadas = {f"INC-{int(n):02d}" for n in PATRON_INC.findall(texto) if int(n)}
        inc_detectadas |= inc_citadas
        inc_sueltas = sorted(inc_citadas - inc_definidas)
        if registro and inc_sueltas:
            errores.append(f"Inconsistencias citadas en `{rel}` que no están en el registro: {', '.join(inc_sueltas)}")

        # Cifras sin fuente: en fichas y entregables, o en notas que ya citan códigos
        if archivo.name.lower() not in ARCHIVOS_DE_CONTROL and (
            CARPETAS_CON_CIFRAS & set(rel.parts) or todos
        ):
            cifras += [f"`{rel}:{i}`: {l[:90]}" for i, l in cifras_sin_fuente(texto)]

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

    if cifras:
        extra = f"\n      (+{len(cifras) - 15} más)" if len(cifras) > 15 else ""
        avisos.append(
            "Cifras sin código de fuente en su párrafo, viñeta o fila (revisión aproximada):\n      "
            + "\n      ".join(cifras[:15]) + extra
        )

    # Resumen
    print(f"=== Validación harness `benchme` · {raiz.name} ===")
    print(f"Archivos .md revisados : {len(archivos)}")
    print(f"Registro de fuentes    : {registro.relative_to(raiz) if registro else 'NO ENCONTRADO'}")
    print(f"Fuentes definidas      : {len(ids_definidos)} ({len(ids_citados_global)} citadas)")
    print(f"Entrevistas citadas    : {len(entrevistas_citadas)} | Inconsistencias INC: {len(inc_detectadas)}")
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
