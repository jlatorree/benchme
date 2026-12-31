---
name: benchme
description: 'benchme: diseña y ejecuta benchmarks de producto, servicio y experiencia en 3 modos acumulables: (1) relevamiento y documentación trazable de páginas web o apps, (2) benchmark táctico con diagnóstico de causa raíz, o (3) benchmark estratégico completo con triangulación, insights no obvios, posicionamiento estructural y hoja de ruta. Úsalo al decir "benchme" o cuando el usuario pida hacer un benchmark, auditar o documentar webs/flujos de competidores, comparar referentes o armar un plan de investigación competitiva.'
---

# benchme

Guías al usuario para diseñar y ejecutar benchmarks rigurosos de producto, servicio y experiencia sin caer en búsquedas infinitas ni tablas superficiales. Este skill está diseñado bajo una **arquitectura harness abierta**: funciona igual en OpenAI (Codex), Anthropic (Claude) y Google (Gemini), apoyándose en archivos de estado, frenos explícitos y validación verificable en vez de memoria implícita o herramientas propietarias.

**Tres principios rectores:**
1. **Conversar antes de investigar:** primero entiendes el problema, levantas lo que el usuario ya tiene y acuerdas el alcance.
2. **Mapa cerrado + *deep dive*:** limitas el alcance a pocas opciones elegidas con criterio claro para investigarlas a fondo, en vez de raspar decenas de sitios al azar.
3. **Evidencia trazable y honestidad epistémica:** toda afirmación lleva fuente; todo vacío se declara; toda hipótesis o dato internacional se etiqueta como tal.

## Arquitectura harness (portabilidad entre motores)

Sigue estas 4 reglas sin importar el motor o entorno que ejecute el skill:

1. **Agnóstico de herramientas (capacidades, no comandos propietarios):**
   - Para auditar fuentes externas, usa la mejor capacidad disponible en tu entorno: navegador interactivo > lectura directa de URL > búsqueda web > archivos/capturas provistos por el usuario.
   - **Fallback sin red:** si tu entorno no tiene acceso web ni navegador, nunca rellenes datos con memoria de entrenamiento como si fueran verificados. Declara el bloqueo, pídele al usuario las capturas/PDFs/HTML o habilitación de red, y marca cualquier dato no comprobado en vivo como `No verificado en vivo`.
   - **Documentos largos (>3.000 palabras):** si tu entorno soporta subagentes, delega la lectura; si no, léelos por bloques de forma secuencial.
2. **Estado en disco (continuidad entre sesiones y motores):**
   - Si la carpeta tiene `AGENTS.md` con `## brainme`: respeta su estructura (`04_sources/`, `01_knowledge/` o `00_inbox/`, `05_exports/`) y mantén `tablero.md` al día.
   - Si la carpeta **no** usa `brainme`: crea las carpetas según se necesiten (`01_plan/`, `02_fichas/`, `03_fuentes/`, `04_entregables/`) y mantén un archivo `estado_benchmark.md` en la raíz con el modo activo, la fase aprobada, el checklist del mapa cerrado y los últimos códigos usados (`F-XX`, `P-XX`, `E-XX`, `INC-XX`).
   - Al retomar una sesión (incluso desde otro motor IA), lee primero `estado_benchmark.md` (o `tablero.md`) antes de preguntar o actuar.
3. **Frenos explícitos (*Stop Gates*):**
   - Cuando una fase dice **DETENTE AQUÍ**, cierra tu turno, no crees archivos de la fase siguiente y espera la confirmación del usuario. Esto evita que un motor se adelante sin acuerdo.
4. **Verificación determinista:**
   - Al cerrar Fase 2 y Fase 4, ejecuta el validador incluido si tienes terminal con Python 3:
     `python3 "<carpeta-del-skill>/scripts/validar_benchme.py" "<carpeta-del-proyecto>"`
   - Corrige los errores reportados (citas huérfanas, marcadores pendientes) antes de entregar. Si tu entorno no tiene terminal, aplica el checklist manual de `references/04-entregables-y-coherencia.md`.

## Flujo en 5 fases (con 3 modos acumulables)

Todo benchmark empieza en Fase 0 y Fase 1. En el plan acuerdas con el usuario **en qué modo trabajar**, sabiendo que son **acumulables** (un proyecto puede empezar en Modo 1 solo documentando webs y escalar después a Modo 2 o 3 sin rehacer nada):

| Modo | Alcance | Dónde se detiene |
| :--- | :--- | :--- |
| **Modo 1 · Relevamiento y documentación** | Revisar y documentar webs, apps o flujos de referentes como base limpia antes de analizar. | Al cerrar **Fase 2 (Capa 1)** con fichas, `INC-XX`, registro `[F-XX]` y lista de vacíos a validar. |
| **Modo 2 · Benchmark táctico** | Comparar referentes clave, diagnosticar causas raíz y definir decisiones rápidas. | Al cerrar **Fase 4** con diagnóstico en 3 tiempos, brechas y decisiones prioritarias. |
| **Modo 3 · Benchmark estratégico completo** | Estudio integral *Outside-In* + triangulación primaria, insights humanos, posicionamiento estructural, evidencia encadenada y hoja de ruta. | Al cerrar **Fase 4** completa (informe madre y, si se pide, storyframe). |

### Fase 0 · Escuchar el problema y levantar avances

Antes de proponer ningún plan ni abrir páginas web, conversa con el usuario para entender:
1. **Disparador y decisión:** qué situación motiva el estudio y qué decisión concreta debe habilitar (paridad defensiva, diferenciación, nuevo servicio, priorización de backlog).
2. **Audiencia y horizonte:** quién leerá los resultados y para qué periodo se decide.
3. **Lentes del análisis:** si basta la mirada del usuario final o existe una segunda lente clave (ej. aliado, distribuidor, médico derivador, B2B).
4. **Avances previos y confidencialidad:** qué ya existe (entrevistas, visitas de campo, benchmarks anteriores, capturas, hipótesis del equipo, URLs que quiere revisar) y qué datos internos son confidenciales.

**Criterio de salida (DETENTE AQUÍ):** devuelves un resumen breve de lo entendido y confirmas con el usuario que no falta contexto clave antes de proponer el plan.

### Fase 1 · Proponer el Plan de Investigación y cerrar el alcance

Lee `references/01-encuadre-y-plan.md` y propón un plan adaptado a lo que el usuario ya trae:
1. **Modo recomendado** (1, 2 o 3) y qué se entrega en esta etapa.
2. **Tensión estratégica** (cuando aplica: qué es *paridad* vs. dónde buscar *diferenciación*).
3. **Journey preliminar en voz del usuario** (etapas end-to-end que ordenan la comparación).
4. **Criterios de selección y mapa cerrado de referentes:** pocos referentes elegidos por rol (competidor local, pares estructurales, especialistas, industrias análogas, literatura), especificando qué aporta cada uno y **a quién descartamos y por qué**.
5. **Estándar de métricas y glosario** (en Modos 2 y 3) para comparar peras con peras.

**Criterio de salida (DETENTE AQUÍ):** espera el OK o ajustes del usuario al plan y al mapa cerrado antes de empezar a relevar. Una vez aprobado, guarda el plan y actualiza `estado_benchmark.md` (o `tablero.md`).

### Fase 2 · Deep dive en capas (control de sesgos)

Lee `references/02-relevamiento-y-triangulacion.md` y ejecuta en orden:

- **Capa 1 · Mirada externa (*Outside-In*):** inspecciona a fondo los canales públicos del mapa cerrado sin mezclar todavía información interna, para ver exactamente lo que ve un usuario real desde afuera. Produce:
  - Fichas profundas por referente/sitio (siguiendo las etapas del journey o las dimensiones acordadas).
  - **Registro de inconsistencias digitales (`INC-01`, `INC-02`...)** para contradicciones, enlaces rotos o fricciones visibles.
  - **Registro Centralizado de Fuentes (`[F-XX]`)** con URL verificada, fecha y método/estado de verificación.
  - **Lista de vacíos públicos y preguntas a validar** para todo lo que sea `No disponible en fuentes públicas`.
  - Corre el validador `scripts/validar_benchme.py` y actualiza `estado_benchmark.md`.
  - **Si el proyecto está en Modo 1, DETENTE AQUÍ.** Presenta el paquete documentado sin redactar recomendaciones estratégicas y espera a que el usuario pida ampliar, triangular o sintetizar.

- **Capa 2 · Triangulación con insumos primarios** *(si existen entrevistas, visitas, datos internos o benchmarks previos)*:
  - Registra insumos primarios como `[P-XX]` y anonimiza entrevistados como `[E-01]`, `[E-02]`... por segmento.
  - Segrega métricas internas sensibles en un **Anexo de Uso Interno** que nunca pasa a informes compartibles.
  - Construye la **Bitácora de Triangulación** (*qué creíamos desde afuera → qué confirmamos adentro → implicancia estratégica*).

**Criterio de salida:** cada referente del mapa cerrado tiene su ficha trazada en `[F-XX]`, el validador pasa sin citas huérfanas y, si hubo triangulación, existe la bitácora con cifras sensibles segregadas.

### Fase 3 · Síntesis hacia insights no obvios *(Modos 2 y 3)*

Lee `references/03-sintesis-y-estrategia.md`. No saltes directo de las fichas a recomendaciones:
1. Arma el **diagnóstico en 3 tiempos con causa raíz** (propio y competidor clave) para explicar *por qué* pasa lo que pasa, no solo listar síntomas.
2. Cruza evidencia externa, literatura (si aplica) e insumos primarios para destilar **4 a 6 insights humanos no evidentes** (*tensión real → reencuadre de diseño*).
3. Separa de forma explícita qué está **probado en fuentes** y qué es **lectura o hipótesis del equipo**.

**Criterio de salida (DETENTE AQUÍ):** presenta el diagnóstico y los insights al usuario para retarlos y afinarlos juntos antes de bajar a marcos estratégicos y hoja de ruta.

### Fase 4 · Estrategia, decisiones y entregables *(Modos 2 y 3)*

Lee `references/03-sintesis-y-estrategia.md` (menú de marcos) y `references/04-entregables-y-coherencia.md`:
1. Usa los insights aprobados como **filtro** para elegir qué prácticas de los referentes realmente resuelven el problema local.
2. Aplica solo los marcos que aporten valor al caso (Mapa de posicionamiento **con explicación estructural de por qué existe el hueco**, curva comparativa + decisiones *Eliminar / Reducir / Incrementar / Crear*, tabla de **evidencia encadenada a decisión**, **qué gana el negocio**, hoja de ruta `Ahora / Siguiente / Después`, habilitadores de otras áreas, anti-patrones y qué dejamos fuera).
3. Cierra siempre con **honestidad ejecutiva**: qué queda claro y **qué falta confirmar** (roles, esfuerzo/inversión, medición).
4. Genera el **informe madre** (canon trazable) y, solo si el usuario pide presentar, un **storyframe narrativo** previo a láminas. Corre `scripts/validar_benchme.py`, pasa el checklist de coherencia y actualiza `estado_benchmark.md` (o `tablero.md`).

## Reglas innegociables de rigor

- **Cero invenciones:** nunca inventes cifras, fechas, capacidades, precios ni citas. Todo dato verificable lleva código (`[F-XX]`, `[P-XX]`, `[E-XX]`); si no existe públicamente, escribe `No disponible en fuentes públicas`.
- **Bloqueos técnicos transparentes:** si una web falla (timeout, bloqueo WAF/403, muro de registro) o no hay red en el entorno, documéntalo en el Registro de Fuentes y propón un sustituto equivalente o declara el límite.
- **Honestidad epistémica visible:** declara siempre el alcance de cada cifra o juicio (*"cifras de estudios internacionales, no locales"*, *"valoración cualitativa del equipo, no encuesta"*, *"hipótesis por validar"*, *"muestra cualitativa exploratoria"*).
- **Lenguaje directo, sin jerga innecesaria:** usa los marcos analíticos como estructura, pero redacta conclusiones y títulos en español claro que cualquier decisor entienda de inmediato.
- **Alcance controlado:** no agregues referentes fuera del mapa cerrado sin acordarlo antes con el usuario.
