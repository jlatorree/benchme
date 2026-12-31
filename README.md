# benchme

Un skill para agentes de IA que diseña y ejecuta **benchmarks de producto, servicio y experiencia** sin caer en búsquedas infinitas ni tablas superficiales. Primero escucha tu problema y lo que ya avanzaste, cierra una lista corta de referentes para mirarlos a fondo, y luego te deja elegir hasta dónde llegar: solo documentar webs, diagnosticar rápido o armar un estudio estratégico completo.

## Cómo funciona

- **Escucha antes de buscar:** en la Fase 0 entiende el problema, quién decide, qué avances ya traes (entrevistas, visitas, capturas, links) y qué datos son confidenciales. No busca nada todavía.
- **Mapa cerrado:** en la Fase 1 te propone un plan con pocos referentes elegidos por rol (competidor local, pares, especialistas, industrias análogas, estudios) y deja por escrito a quién se descartó y por qué. Recién con tu OK empieza a investigar.
- **Tres modos acumulables:** puedes arrancar solo documentando webs (**Modo 1**), hacer un diagnóstico táctico (**Modo 2**) o ir al estudio estratégico completo (**Modo 3**). Lo que documentas en Modo 1 sirve tal cual si después decides subir de nivel.
- **En dos capas (afuera vs. adentro):** primero revisa solo lo que ve un usuario desde afuera (*Outside-In*) para no contaminar el análisis; luego cruza eso con tus entrevistas, visitas o datos internos en una bitácora de triangulación.
- **Evidencia trazable y sin inventos:** cada dato lleva código (`[F-XX]` fuentes externas, `[P-XX]` insumos internos, `[E-XX]` entrevistas anonimizadas, `INC-XX` fallos web). Lo que no existe en público se marca como `No disponible en fuentes públicas`, y lo confidencial queda aparte.
- **Insights de verdad, no obviedades:** antes de proponer soluciones, arma el diagnóstico con causa raíz y te presenta 4 a 6 insights humanos para conversarlos y retarlos contigo.
- **Frenos explícitos (*Stop Gates*):** el agente se detiene al cerrar cada fase clave para que tú apruebes antes de seguir, y no se adelante a sintetizar cuando solo pediste documentar.
- **Tú no programas:** el agente corre el validador y te explica en simple qué encontró y qué sigue.

## Qué le puedes pedir

| Dile | Qué hace |
| --- | --- |
| "benchme" / "Quiero hacer un benchmark de…" | Arranca la Fase 0: escucha el problema, te pregunta qué avances ya tienes y resume lo entendido antes de proponer el plan. |
| "Solo quiero revisar y documentar estas webs" | Propone un plan en **Modo 1**, arma las fichas *Outside-In*, registra `[F-XX]`, anota errores (`INC-XX`) y vacíos, y se detiene sin sacar conclusiones todavía. |
| "Propónme el plan de investigación" | Define el modo, el journey en voz del usuario, el mapa cerrado de referentes (con descartes) y las métricas a comparar, y espera tu OK. |
| "Ahora suma estas entrevistas / visita de campo" | Anonimiza entrevistados (`[E-XX]`), segrega métricas confidenciales y arma la bitácora de triangulación comparando el afuera contra el adentro. |
| "Saca los insights" | Cruza fuentes, literatura y campo para proponerte 4 a 6 insights no obvios (distinguiendo hechos de hipótesis) y conversarlos contigo. |
| "Haz el benchmark táctico / completo" | Baja los insights aprobados a causa raíz, posicionamiento estructural, evidencia encadenada a decisiones, valor para el negocio, hoja de ruta (`Ahora / Siguiente / Después`), anti-patrones y descartes. |
| "Pásalo a storyframe para presentar" | Arma el guion narrativo acto por acto antes de pasar a láminas, cuidando que no se contradiga con el informe madre. |
| "Retoma el benchmark" | Lee `estado_benchmark.md` (o `tablero.md` si usas `brainme`) y sigue desde la fase aprobada, incluso si vienes de otro agente. |

## Requisitos

- Mac con uno de estos agentes: **Claude Code** (Anthropic), **Codex** (OpenAI) o **Antigravity** (Google, con Gemini). Tienen que poder leer tu carpeta y correr comandos; las apps de chat en el navegador no pueden.
- Python 3 (viene con las herramientas de línea de comandos de Apple) para el instalador y el validador. No hay que instalar dependencias externas.
- Acceso a navegador o web en el agente para auditar páginas en vivo. Si no tiene red, el skill no inventa datos: te pide capturas, PDFs o HTML y marca lo no comprobado como `No verificado en vivo`.

## Instalación

**Claude Code**, en el chat (no en la terminal):

    /plugin marketplace add jlatorree/benchme
    /plugin install benchme@benchme

**Codex y Antigravity:** descarga este repositorio y, desde su carpeta, pide a tu agente que corra:

    python3 scripts/instalar.py

Deja enlaces simbólicos hacia la misma carpeta en `~/.agents/skills/benchme` (Codex), `~/.claude/skills/benchme` (Claude Code, si no lo instalaste como plugin) y `~/.gemini/config/skills/benchme` (Antigravity). Para comprobar qué motores lo ven hoy, corre `python3 scripts/instalar.py --estado`; para quitar los enlaces, `python3 scripts/instalar.py --quitar`.

Abre una sesión nueva para que el agente cargue `benchme`.

## Actualizar

- **Claude Code:** `/plugin marketplace update benchme` y `/plugin update benchme@benchme`.
- **Codex y Antigravity:** `git pull` en la carpeta del repositorio; los enlaces ya apuntan ahí.

## Qué cambia según el agente

El skill usa una **arquitectura harness abierta**: las reglas no dependen de un motor en particular, sino de archivos de estado, frenos explícitos y validación verificable.

- **Cómo inspecciona webs:** usa la mejor opción que tenga tu entorno en este orden: navegador interactivo > lectura directa de URL > búsqueda web > archivos/capturas que tú le pases.
- **Documentos largos (>3.000 palabras):** si el agente puede lanzar subagentes, delega la lectura; si no, los lee por bloques en la misma sesión.
- **Sin terminal:** si un entorno no permite correr `scripts/validar_benchme.py`, el agente aplica el mismo checklist manualmente desde `references/04-entregables-y-coherencia.md`.

## Varios agentes en el mismo proyecto

Puedes empezar el benchmark con un motor y continuarlo con otro (por ejemplo, planificar en Claude, documentar webs en Gemini y sintetizar en Codex):

- Todo lo compartido vive en la carpeta del proyecto: `estado_benchmark.md` (o `tablero.md` si usas `brainme`), fichas, `registro_de_fuentes.md` y entregables.
- `estado_benchmark.md` guarda el modo activo, la fase aprobada, el avance del mapa cerrado y los últimos códigos usados (`F-XX`, `P-XX`, `E-XX`, `INC-XX`) para que el siguiente agente no pierda el hilo ni duplique números.
- Si detecta `AGENTS.md` con `## brainme`, respeta automáticamente la estructura de `brainme` (`04_sources/`, `01_knowledge/` o `00_inbox/`, `05_exports/` y `tablero.md`).

## La estructura

**En un proyecto independiente (sin `brainme`):** las carpetas se crean solo cuando el modo las necesita.

```
estado_benchmark.md   modo activo, fase aprobada, mapa cerrado y contadores de códigos
01_plan/              plan de investigación, criterios y glosario
02_fichas/            fichas Outside-In (con INC-XX y vacíos) y bitácora de triangulación
03_fuentes/           registro_de_fuentes.md ([F-XX], [P-XX], [E-XX]) e insumos originales
04_entregables/       informe madre y, si se pide, storyframe narrativo
```

**En un proyecto con `brainme`:** no duplica carpetas ni reglas; guarda fuentes en `04_sources/`, fichas y metodología en `01_knowledge/` (o `00_inbox/`), entregables en `05_exports/` y usa `tablero.md` como estado.

## Qué incluye

| Archivo | Rol |
| --- | --- |
| `SKILL.md` | El skill: principios, arquitectura harness multi-motor, los 3 modos, las 5 fases con frenos y las reglas de rigor. |
| `references/01-encuadre-y-plan.md` | Preguntas de Fase 0, arquetipos y topes del mapa cerrado, journey en voz del usuario, plantilla del plan y formato de `estado_benchmark.md`. |
| `references/02-relevamiento-y-triangulacion.md` | Protocolo de verificación web según capacidades del entorno, ficha *Outside-In*, códigos `INC-XX`, registro de fuentes, parada de Modo 1 y bitácora de triangulación. |
| `references/03-sintesis-y-estrategia.md` | Diagnóstico en 3 tiempos con causa raíz, cómo destilar insights no obvios y menú de marcos (mapa con *por qué* estructural, curva y decisiones, evidencia encadenada, valor de negocio, hoja de ruta, anti-patrones y descartes). |
| `references/04-entregables-y-coherencia.md` | Qué entrega cada modo, paso a storyframe antes de láminas y checklist final de coherencia. |
| `scripts/validar_benchme.py` | Validador en Python 3 sin dependencias: detecta citas `[F-XX]` / `[P-XX]` huérfanas, falta de archivo de estado y marcadores pendientes (`TODO`, `TBD`, `[completar]`, `[pendiente]`). |
| `scripts/instalar.py` | Enlaza el skill desde una única carpeta canónica hacia Codex, Claude Code y Antigravity (incluye `--estado` y `--quitar`). |
| `.claude-plugin/` | Manifiestos del plugin de Claude Code (`plugin.json` y `marketplace.json`). |
