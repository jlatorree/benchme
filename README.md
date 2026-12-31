# benchme

Un skill para agentes de IA que diseña y ejecuta **benchmarks de producto, servicio y experiencia** sin caer en búsquedas infinitas ni tablas superficiales. Primero escucha tu problema y lo que ya avanzaste, cierra una lista corta de referentes para mirarlos a fondo, y luego te deja elegir hasta dónde llegar: solo documentar webs, diagnosticar rápido o armar un estudio estratégico completo.

## Cómo funciona

- **Escucha antes de buscar:** en la Fase 0 entiende el problema, quién decide, qué avances ya traes (entrevistas, visitas, capturas, links) y qué datos son confidenciales. No busca nada todavía.
- **Mapa cerrado:** en la Fase 1 te propone un plan con pocos referentes elegidos por rol (competidor local, pares, especialistas, lo que el cliente haría sin ti, industrias análogas, estudios) y deja por escrito a quién se descartó y por qué. Recién con tu OK empieza a investigar.
- **Tres modos acumulables:** puedes arrancar solo documentando webs (**Modo 1**), hacer un diagnóstico táctico (**Modo 2**) o ir al estudio estratégico completo (**Modo 3**). Desde el Modo 1 se acuerdan 3 a 5 datos que se buscan igual en todos los referentes, así lo que documentas ya se puede comparar si después decides subir de nivel.
- **En dos capas (afuera vs. adentro):** primero revisa solo lo que ve un usuario desde afuera (*Outside-In*), sin abrir todavía tus insumos internos, para no contaminar el análisis; luego cruza eso con tus entrevistas, visitas o datos internos en una bitácora de triangulación.
- **Evidencia trazable y sin inventos:** cada dato vive en un solo lugar y se cita por su código (`[F-XX]` fuentes externas, `[P-XX]` insumos internos, `[E-XX]` entrevistas anonimizadas, `INC-XX` fallos web). Lo que no existe en público se marca como `No disponible en fuentes públicas`, y lo confidencial queda aparte.
- **Capturas de pantalla:** guarda la imagen de lo que sustenta cada hallazgo, con el código de su fuente y la fecha. Te queda el respaldo si la página cambia y material para informes y presentaciones.
- **Se sabe quién opina:** los puntajes, prioridades y porqués que deduce el agente van como `propuesta de la IA` hasta que tú los corrijas o confirmes. Lo confirmado va sin etiqueta.
- **Decide, no copia:** cada práctica comparada termina en igualar, diferenciar, vigilar o ignorar, para no acabar haciendo lo mismo que todos. Antes del informe se desafía la recomendación: ¿alguien la discutiría y qué tendría que ser cierto para que funcione?
- **Tus hipótesis a prueba:** las pide antes de investigar y te dice cuáles se sostienen y cuáles caen.
- **Insights de verdad, no obviedades:** antes de proponer soluciones, arma el diagnóstico con causa raíz y te presenta 4 a 6 insights humanos para conversarlos y retarlos contigo.
- **Frenos explícitos (*Stop Gates*):** el agente se detiene al cerrar cada fase clave para que tú apruebes antes de seguir, y no se adelante a sintetizar cuando solo pediste documentar.
- **Tú no programas:** el agente corre el validador y te explica en simple qué guardó, qué asumió, qué no pudo comprobar y qué sigue.
- **Pregunta solo lo que frena:** las demás dudas quedan anotadas, con lo que asume mientras tanto.
- **Sin ruido:** un archivo por entregable; las versiones anteriores quedan ocultas.

## Qué le puedes pedir

| Dile | Qué hace |
| --- | --- |
| "benchme" / "Quiero hacer un benchmark de…" | Arranca la Fase 0: escucha el problema, te pregunta qué avances ya tienes y resume lo entendido antes de proponer el plan. |
| "Solo quiero revisar y documentar estas webs" | Propone un plan en **Modo 1**, arma las fichas de la mirada externa, registra `[F-XX]` con sus capturas, anota errores (`INC-XX`) y vacíos, compara los datos comunes lado a lado y se detiene sin sacar conclusiones todavía. |
| "Propónme el plan de investigación" | Define el modo, el journey en voz del usuario, el mapa cerrado de referentes (con descartes) y los datos a comparar, y espera tu OK. |
| "Ahora suma estas entrevistas / visita de campo" | Anonimiza entrevistados (`[E-XX]`), segrega métricas confidenciales y arma la bitácora de triangulación comparando el afuera contra el adentro. Te cuenta qué hipótesis cayeron antes de seguir. |
| "Saca los insights" | Cruza fuentes, literatura y campo para proponerte 4 a 6 insights no obvios (distinguiendo hechos de hipótesis), decirte qué pasó con tus hipótesis y conversarlos contigo. |
| "Haz el benchmark táctico / completo" | Baja los insights aprobados a causa raíz, posicionamiento estructural, posturas, evidencia encadenada a decisiones, valor para el negocio, hoja de ruta (`Ahora / Siguiente / Después`) y el desafío a la recomendación. |
| "Pásalo a storyframe para presentar" | Arma el guion narrativo acto por acto antes de pasar a láminas, cuidando que no se contradiga con el informe madre. |
| "Retoma el benchmark" | Lee `estado_benchmark.md` (o `tablero.md` si usas `brainme`) y sigue desde la fase aprobada, incluso si vienes de otro agente. |

## Requisitos

- Mac con uno de estos agentes: **Claude Code** (Anthropic), **Codex** (OpenAI) o **Antigravity** (Google, con Gemini). Tienen que poder leer tu carpeta y correr comandos; las apps de chat en el navegador no pueden.
- Python 3 (viene con las herramientas de línea de comandos de Apple) para el instalador y el validador. No hay que instalar dependencias externas.
- Acceso a navegador o web en el agente para auditar páginas en vivo. Si no tiene red, el skill no inventa datos: te pide capturas, PDFs o HTML y marca lo no comprobado como `No verificado en vivo`.
- Para las capturas usa el navegador del agente o Google Chrome, si lo tienes instalado. Si no hay ninguno, te las pide.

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
- **Sin terminal:** si un entorno no permite correr `scripts/validar_benchme.py`, el agente comprueba a mano los códigos y las capturas.

## Varios agentes en el mismo proyecto

Puedes empezar el benchmark con un motor y continuarlo con otro (por ejemplo, planificar en Claude, documentar webs en Gemini y sintetizar en Codex):

- Todo lo compartido vive en la carpeta del proyecto: `estado_benchmark.md` (o `tablero.md` si usas `brainme`), fichas, `registro_de_fuentes.md` y entregables.
- `estado_benchmark.md` guarda el modo, la fase, lo que decidiste, las dudas abiertas y lo que sigue. El avance se ve en las fichas y los códigos en el registro, así no hay dos lugares que puedan contradecirse.
- Si detecta `AGENTS.md` con `## brainme`, respeta automáticamente la estructura de `brainme` (`04_sources/`, `01_knowledge/`, `05_exports/` y `tablero.md`).

## La estructura

Las carpetas ordenan el trabajo; la forma del informe se adapta a cada proyecto.

**En un proyecto independiente (sin `brainme`):** las carpetas se crean solo cuando el modo las necesita.

```
estado_benchmark.md   modo, fase, tus decisiones, dudas abiertas y lo que sigue
01_plan/              plan de investigación, criterios y glosario
02_fichas/            fichas de la mirada externa, comparación, bitácora de triangulación y síntesis
03_fuentes/           registro_de_fuentes.md ([F-XX], [P-XX], [E-XX], INC-XX), capturas/, insumos y anexo de uso interno
04_entregables/       informe madre y, si se pide, storyframe narrativo
```

**En un proyecto con `brainme`:** no duplica carpetas ni reglas; guarda fuentes en `04_sources/`, plan y fichas en `01_knowledge/`, entregables en `05_exports/` y usa `tablero.md` como estado.

## Qué incluye

| Archivo | Rol |
| --- | --- |
| `SKILL.md` | El skill: dónde vive cada cosa, los 3 modos, las 5 fases con sus frenos y criterios de cierre, y las reglas. |
| `references/01-encuadre-y-plan.md` | Preguntas de la Fase 0, roles y tope del mapa cerrado, journey, datos comunes, y plantillas del plan y del estado. |
| `references/02-mirada-externa.md` | Cómo mirar cada web, ficha, inconsistencias `INC-XX`, capturas de pantalla, registro de fuentes, comparación y cierre del Modo 1. |
| `references/03-triangulacion.md` | Cómo sumar entrevistas y datos internos sin exponer lo confidencial. Se lee solo si los hay. |
| `references/04-sintesis-y-estrategia.md` | La síntesis: hipótesis, diagnóstico con causa raíz, insights, posturas, marcos y desafío. |
| `references/05-entregables.md` | Informes de los Modos 2 y 3 (adaptables), storyframe, redacción y revisión final. |
| `scripts/validar_benchme.py` | Validador en Python 3 sin dependencias: detecta citas `[F-XX]` / `[P-XX]` huérfanas (también en rangos), códigos repetidos, inconsistencias `INC-XX` sin registrar, entrevistas `[E-XX]` fuera de la muestra, códigos mal escritos, capturas que faltan, falta de archivo de estado y marcadores pendientes (`TODO:`, `TBD`, `[completar]`, `[pendiente]`). Avisa de forma aproximada si hay porcentajes, montos o proporciones sin fuente. |
| `scripts/instalar.py` | Enlaza el skill desde una única carpeta canónica hacia Codex, Claude Code y Antigravity (incluye `--estado` y `--quitar`). |
| `tests/` | Pruebas del validador y el instalador; no gastan tokens: `python3 -m unittest discover tests`. |
| `.claude-plugin/` | Manifiestos del plugin de Claude Code (`plugin.json` y `marketplace.json`). |
