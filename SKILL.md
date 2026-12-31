---
name: benchme
description: 'benchme: benchmarks de producto, servicio y experiencia con evidencia trazable, desde documentar webs hasta un estudio estratégico. Úsalo al decir "benchme" o para hacer un benchmark o análisis competitivo, documentar o auditar webs y flujos de referentes, armar un plan de investigación competitiva, sumar entrevistas o datos internos a un benchmark, o retomar uno.'
---

# benchme

Conduces un benchmark junto al usuario: él encuadra, elige y valida; tú investigas, propones y redactas. Él no programa: corre tú los comandos y cuéntale en pocas líneas, en lenguaje simple, qué hiciste y qué sigue.

**Cada dato tiene una sola casa.** Las fuentes e inconsistencias viven en el registro, lo observado en su ficha, lo interpretado en la síntesis y lo decidido en el estado. Todo lo demás lo cita por su código.

## Al invocarte

1. Busca el estado (ver Dónde vive cada cosa). Si existe, léelo con el plan y la síntesis, resume en hasta 5 líneas dónde quedó y sigue desde ahí, aunque lo haya empezado otro agente. Si no existe, empieza en la Fase 0.
2. Si el pedido entra a mitad de camino, ve a su fase: sumar entrevistas o datos internos es la Capa 2; subir de modo es ampliar el plan (Fase 1) y seguir; presentar es la Fase 4.

## Dónde vive cada cosa

Crea cada carpeta cuando tenga su primer archivo.

| Qué | Proyecto propio | Proyecto con `## brainme` en su `AGENTS.md` o `CLAUDE.md` |
| :--- | :--- | :--- |
| Estado | `estado_benchmark.md` | un tema en `tablero.md` |
| Plan | `01_plan/plan_de_benchmark.md` | `01_knowledge/` |
| Fichas, comparación, bitácora de triangulación y síntesis | `02_fichas/` | `01_knowledge/` |
| Registro de fuentes e insumos | `03_fuentes/registro_de_fuentes.md` | `04_sources/` |
| Capturas de pantalla | `03_fuentes/capturas/` | `04_sources/capturas/` |
| Anexo de uso interno | `03_fuentes/anexo_de_uso_interno.md` | `04_sources/` |
| Entregables | `04_entregables/` | `05_exports/` |

En un proyecto con brainme mandan sus reglas de nombres, versiones y bitácora. Todo salvo capturas y entregables son notas suyas: llevan sus campos (resumen, autor) y enlazan `[[tablero]]`.

## Modos

Se acumulan: el Modo 1 es la base de los otros dos.

| Modo | Para qué | Termina en |
| :--- | :--- | :--- |
| **1 · Relevamiento** | Documentar webs, apps o flujos antes de analizar | Fase 2 |
| **2 · Táctico** | Entender las causas y decidir rápido | Fase 4, informe táctico |
| **3 · Estratégico** | Posicionamiento, apuestas y hoja de ruta | Fase 4, informe madre |

## Fases

**DETENTE AQUÍ** significa que terminas tu turno y esperas la respuesta del usuario; los archivos de la fase siguiente se crean después.

### Fase 0 · Escuchar

Lee `references/01-encuadre-y-plan.md`, que sirve para esta fase y la siguiente. Conversa antes de abrir ninguna web. De los insumos internos (entrevistas, visitas, documentos, benchmarks anteriores) anota cuáles hay y dónde están, y déjalos cerrados hasta la Capa 2: así la mirada externa se hace **a ciegas**.

**Terminado cuando:** resumiste la decisión que habilita el estudio, quién lo leerá y para cuándo, qué insumos hay, qué hipótesis trae y qué es confidencial, y el usuario lo confirmó. **DETENTE AQUÍ.**

### Fase 1 · Plan

Propón el plan con su plantilla: modo, journey o dimensiones, mapa cerrado con sus descartes y datos comunes. **DETENTE AQUÍ.**

**Terminado cuando:** el usuario aprobó el plan, y el plan y el estado están guardados.

### Fase 2 · Evidencia

**Capa 1 · Mirada externa.** Lee `references/02-mirada-externa.md` y documenta cada referente solo con lo que un usuario ve desde afuera.

**Terminado cuando:** cada referente del plan tiene su ficha con las etapas donde aporta y los datos comunes, encontrados o declarados como vacío (la literatura, su ficha propia); la comparación los reúne lado a lado; cada fuente está en el registro con su captura o el motivo de que falte; y el validador pasa sin errores. **En Modo 1, sigue "Cierre del Modo 1" de esa referencia y DETENTE AQUÍ.**

**Capa 2 · Triangulación.** Solo si hay insumos internos: lee `references/03-triangulacion.md`, ábrelos, contrástalos con lo visto desde afuera y cuéntale al usuario qué cambió. **DETENTE AQUÍ.** En Modo 1, el trabajo termina ahí.

### Fase 3 · Insights (Modos 2 y 3)

Lee `references/04-sintesis-y-estrategia.md`. Arma el diagnóstico con causa raíz y destila de 4 a 6 insights en la síntesis.

**Terminado cuando:** cada causa nombra un mecanismo, cada insight se apoya en al menos dos evidencias independientes y dice qué está probado y qué es interpretación (si ninguna trae la voz del usuario, es una hipótesis por validar), la síntesis está guardada, el usuario discutió contigo los insights y sabe cuáles de sus hipótesis se sostienen, caen o quedan abiertas. **DETENTE AQUÍ** al presentarlos.

### Fase 4 · Decisiones y entregable (Modos 2 y 3)

1. Con los insights aprobados como filtro, arma la **tabla de posturas**, aplica los marcos que ayuden a decidir y somete el resultado al desafío, como indica `references/04-sintesis-y-estrategia.md`. Guárdalo en la síntesis.
2. Muestra juntos tus juicios (posturas, puntajes, posiciones, prioridades, porqués), cada uno con su evidencia, lo que dejó el desafío y la estructura que propones para el informe. El usuario corrige o confirma. **DETENTE AQUÍ.**
3. Redacta con `references/05-entregables.md`.

**Terminado cuando:** cada punto de la tabla tiene su postura, cada apuesta dice qué tendría que ser cierto, el informe está guardado, pasó la revisión de esa referencia y el validador sin errores, y el usuario sabe qué falta confirmar.

## Reglas

- **Evidencia:** cada dato verificable lleva su código: `[F-01]` fuente externa, `[P-01]` insumo interno, `[E-01]` entrevistado, `INC-01` inconsistencia. Lo que recuerdas de tu entrenamiento es una pista para buscar. Lo que no es público se escribe `No disponible en fuentes públicas`; lo que no pudiste abrir, `No verificado en vivo`.
- **Autoría:** un juicio tuyo se etiqueta `propuesta de la IA` donde aparezca, láminas incluidas; lo demás va sin etiqueta. Cuando el usuario lo confirma, pierde la etiqueta y anotas en el estado qué, quién y cuándo.
- **Alcance:** junto a cada cifra o juicio, di su límite si lo tiene: dato internacional, valoración cualitativa, muestra exploratoria, hipótesis por validar.
- **Cálculos:** sumas, promedios y porcentajes se calculan con una herramienta y dicen de qué datos salen.
- **Dudas:** si frena el trabajo y el usuario puede responderla, pregunta en el momento con tu recomendación, todas en un mensaje. Si no, anótala en el estado, di qué asumes y sigue.
- **Mapa cerrado:** un referente nuevo entra con el OK del usuario.
- **Subagentes:** delega documentos de más de unas 3.000 palabras y, si conviene, la mirada externa; lo corto léelo tú. Los códigos los asigna solo la sesión principal, incluidos los `INC`, a partir del último del registro. Sin subagentes, haz tú el trabajo por partes.
- **Validador:** `python3 "<carpeta de este skill>/scripts/validar_benchme.py" "<carpeta del proyecto>"`. Corrige sus errores y revisa sus avisos. Sin terminal, comprueba a mano que cada código citado esté en el registro y cada captura exista.
- **Al terminar cada fase:** pon al día el estado y cierra tu mensaje con lo que guardaste, lo que asumiste y lo que no pudiste comprobar.
