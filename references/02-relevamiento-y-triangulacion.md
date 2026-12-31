# Relevamiento Profundo (*Outside-In*), Registro de Fuentes y Triangulación

Guía para la **Fase 2** del skill `benchme`.

---

## 1. Protocolo agnóstico de verificación web (cross-harness)

Antes de auditar, identifica qué nivel de acceso tiene tu entorno actual (Codex, Claude o Gemini) y usa el nivel más alto disponible:

1. **Nivel 1 (ideal) — Navegador o inspección directa de página:** abre las URLs oficiales para ver flujos reales, formularios, errores HTTP (`403`, `404`, `503`) y muros de autenticación.
2. **Nivel 2 — Lectura HTTP / búsqueda web:** cuando no hay navegador interactivo, contrasta páginas oficiales directamente y declara qué flujos interactivos (apps, formularios con pasos) no se pudieron probar en vivo.
3. **Nivel 3 — Sin acceso a red (sandbox cerrado):** nunca rellenes hechos con memoria del modelo como si estuvieran verificados. Pide al usuario capturas, PDFs o exportaciones HTML de las páginas del mapa cerrado, o marca cualquier vacío como `No verificado en vivo (sin acceso web)`.

---

## 2. Capa 1 · Auditoría *Outside-In* (Base de Modo 1, 2 y 3)

Evalúa cada referente del mapa cerrado mirando únicamente lo que un usuario real puede ver y experimentar desde canales públicos (webs, apps, FAQs, flujos de reserva/compra, portales, documentación pública, literatura).

Si el usuario ya compartió entrevistas o documentos internos, **no los mezcles dentro de la ficha externa**: guárdalos para la Capa 2. Separar lo que se ve afuera de lo que pasa adentro suele revelar brechas invisibles de alto valor (capacidades reales que nadie comunica, o promesas comerciales que al usuario no le importan).

### Estructura de una ficha *Outside-In* (por referente o grupo)

```markdown
# Ficha Outside-In: [Nombre del referente]

> **Rol en el mapa:** [Competidor local / Especialista / etc.]  
> **Fecha de verificación:** AAAA-MM-DD | **Fuentes:** `[F-XX]`–`[F-YY]`

## 1. Propuesta de valor y oferta comunicada
- Qué promete en sus canales públicos, diferenciadores declarados, catálogo/portafolio y cobertura.

## 2. Evaluación por etapa del journey (o dimensiones del plan)
### [Etapa / Dimensión 1]
- Evidencia concreta y verificada `[F-XX]`.
- Qué resuelve bien y qué fricciones públicas presenta.
- Lo que no se pudo comprobar: `No disponible en fuentes públicas`.

*(Repetir por cada etapa o dimensión acordada)*

## 3. Lente secundaria / B2B *(si aplica)*
- Portales, canales, herramientas y propuesta visible para el actor intermedio.

## 4. Inconsistencias y hallazgos críticos (`INC-XX`) *(clave para el propio servicio y competidor principal)*
| Código | Qué se observó | Fuente | Impacto visible |
| :---: | :--- | :---: | :--- |
| `INC-01` | Contradicción, enlace roto, flujo incompleto o desalineamiento entre canales | `[F-XX]` | Alto / Medio |

## 5. Vacíos públicos y preguntas para validar después
- Lista concreta de datos marcados como `No disponible en fuentes públicas` que convendrá validar en campo, con entrevistas o con el equipo interno.
```

### Reglas de verificación en Capa 1
- **Reseñas públicas:** trátalas solo como señales cualitativas exploratorias, declarando explícitamente su sesgo y tamaño de muestra.
- **Manejo de bloqueos técnicos:** si un referente del mapa cerrado da timeout o bloqueo WAF (`HTTP 403`), regístralo igual en el Registro de Fuentes con la nota técnica y, si afecta un ángulo clave, propón o documenta un reemplazo equivalente.

---

## 3. Registro Centralizado de Fuentes

Mantén un único archivo de fuentes (nombrado con `registro_de_fuentes` en el nombre, ej. `99_registro_de_fuentes.md` o `03_fuentes/registro_de_fuentes.md`) actualizado desde el primer hallazgo.

### Esquema de códigos
- **`[F-01]`, `[F-02]`...** Fuentes externas verificadas (webs oficiales, portales, papers, notas de prensa, capturas de apps).
- **`[P-01]`, `[P-02]`...** Insumos primarios o internos (visitas de campo, entrevistas agrupadas, sesiones operativas, documentación interna).
- **`[E-01]`, `[E-02]`...** Entrevistados individuales anonimizados (usados dentro de la síntesis cualitativa para trazar verbatims sin exponer nombres).

### Tabla del Registro de Fuentes

```markdown
## 1. Fuentes Externas (Capa Outside-In)
| ID | Tipo | Entidad / Tema | Descripción | URL verificada / Insumo | Fecha | Nota de verificación |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| `[F-01]` | Web oficial | ... | ... | https://... | AAAA-MM-DD | Inspección directa (HTTP 200) |

## 2. Insumos Primarios (Capa Interna / Campo) *(si aplica)*
| ID | Tipo | Entidad / Muestra | Descripción | Archivo en repo | Fecha | Nota de confidencialidad |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| `[P-01]` | Visita / Entrevistas | ... | ... | ... | AAAA-MM-DD | Anonimizado / Anexo interno segregado |
```

---

## 4. Parada de Modo 1 (solo relevamiento y documentación)

Si el usuario eligió **Modo 1**, detente al cerrar Capa 1, corre el validador `scripts/validar_benchme.py` (si tienes terminal), actualiza `estado_benchmark.md` (o `tablero.md`) y entrega:
1. Las fichas *Outside-In* por referente/sitio.
2. El Registro Centralizado de Fuentes `[F-XX]`.
3. Una tabla resumen objetiva (solo hechos observados + inconsistencias `INC-XX` + vacíos `No disponible en fuentes públicas` que quedan para validar).

**No redactes todavía recomendaciones estratégicas ni hoja de ruta.** Pregunta al usuario si quiere profundizar en algún sitio, sumar insumos internos o pasar ahora a análisis y síntesis (Modo 2 o 3).

---

## 5. Capa 2 · Triangulación con Insumos Primarios *(cuando hay entrevistas, campo o datos internos)*

### Reglas de privacidad y segregación
1. **Anonimización obligatoria:** asigna códigos `E-01`, `E-02`... con una ficha de muestra por segmento (sin nombres propios ni datos identificables en síntesis ni informes). Declara si el estudio cualitativo es exploratorio y no probabilístico.
2. **Anexo de Uso Interno:** si las visitas o documentos internos contienen métricas operativas confidenciales (volúmenes, costos internos, tiempos reales sensibles, nombres de colaboradores), colócalas únicamente en un anexo marcado como uso interno y exclúyelas del informe compartible.

### Bitácora de Triangulación (el corazón del contraste)

Documenta explícitamente cómo cambiaron las hipótesis al contrastar el afuera con el adentro:

```markdown
# Bitácora de Triangulación (Mirada Externa vs. Realidad Interna)

| Eje de análisis | Hipótesis inicial *(Mirada externa)* | Realidad confirmada *(Entrevistas / Campo)* | Implicancia estratégica |
| :--- | :--- | :--- | :--- |
| **1. [Tema]** | Qué parecía desde las webs/apps `[F-XX]` | Qué viven realmente usuarios y operación `[P-XX]` `[E-XX]` | Qué cambia en nuestra prioridad |
```

Esta bitácora protege la trazabilidad metodológica sin ensuciar el informe final con el "detrás de cámaras".
