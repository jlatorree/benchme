# Encuadre, Selección de Modo y Mapa Cerrado de Referentes

Guía para las **Fases 0 y 1** del skill `benchme`.

---

## 1. Preguntas de encuadre (Fase 0)

Haz solo las preguntas que el usuario no haya respondido ya en su mensaje inicial, agrupadas de forma ligera en un solo turno:

- **Decisión de fondo:** ¿qué problema dispara este benchmark y qué decisión quieren tomar con él? (ej. igualar un estándar local, diferenciarse, diseñar un flujo nuevo, armar backlog).
- **Qué ya existe:** ¿tienes páginas/URLs específicas que quieras revisar, entrevistas, visitas de campo, investigaciones pasadas, capturas o hipótesis del equipo?
- **Lentes y audiencia:** ¿quién leerá esto y a qué perfiles afecta? (ej. solo usuario final, o también un actor intermedio/B2B como socios, médicos, vendedores).
- **Profundidad inicial:** ¿quieres arrancar solo documentando bien las fuentes/webs antes de analizar (**Modo 1**), hacer un diagnóstico táctico rápido (**Modo 2**) o ir a un benchmark estratégico completo (**Modo 3**)?
- **Confidencialidad y restricciones:** ¿hay datos internos que no deban salir en entregables compartidos o cosas fuera de alcance?

---

## 2. Regla del Mapa Cerrado de Referentes (profundidad sobre cantidad)

El principal error de un benchmark es buscar infinitamente competidores y terminar con 20 nombres superficiales. En Fase 1 debes **cerrar la lista** asignando un **criterio explícito** a cada referente elegido.

### Arquetipos de criterios (elige solo los que apliquen al caso)

| Rol del referente | Para qué entra al estudio | Tope sugerido para asegurar *deep dive* |
| :--- | :--- | :--- |
| **Competidor local / línea base** | Fija el estándar real que hoy percibe el usuario en el mercado local. | 1 a 2 principales (+ revisión acotada de 1–2 pares secundarios *solo* para detectar diferenciales verificables puntuales). |
| **Pares estructurales (mismo modelo)** | Comparten modelo de negocio, regulación o perfil de usuario parecido (local o regional). | 1 a 2 referentes. |
| **Referente global de modelo** | Estándar aspiracional en integración operativa o modelo de negocio. | 1 a 2 referentes. |
| **Especialistas del dominio** | Sobresalen en momentos críticos específicos del journey (producto, confort, claridad, B2B). | 2 a 4 referentes (cada uno asignado a una etapa o problema concreto). |
| **Industrias análogas** | Resuelven mejor una fricción transversal que moldea expectativas cotidianas (check-in, seguimiento en vivo, transparencia de cobro, hospitalidad). | 2 a 3 referentes (solo en Modo 3 o si el problema lo exige). |
| **Evidencia / literatura revisada** | Estudios empíricos que validan por qué una solución funciona o por qué conviene descartar un mito del sector. | 5 a 10 estudios clave (solo en Modo 3 o decisiones de alto riesgo). |

### Reglas al cerrar el mapa
1. **Cada referente justifica su silla:** indica en qué etapa del journey o dimensión aporta valor transferible. Si dos referentes repiten el mismo ángulo, quédate con uno.
2. **Documenta los descartes:** incluye explícitamente 1–3 opciones descartadas y el motivo (redundancia, segmento distinto, barrera de idioma/fuentes). Eso blinda el plan ante preguntas del comité (*"¿y por qué no miraron a X?"*).
3. **En Modo 1 (relevamiento web):** si el usuario ya trae su lista de URLs o competidores, respeta esa lista como mapa cerrado y propón ajustes solo si ves un vacío obvio o un exceso de sitios que diluiría la profundidad.

---

## 3. Journey preliminar en voz del usuario

Cuando el benchmark evalúa un servicio o experiencia (y no solo una ficha técnica puntual), define **5 a 8 etapas escritas en primera persona desde la voz del usuario** (ej. *"Obtengo mi orden y autorización"*, *"Agendo por el canal que prefiero"*, *"Conozco cuánto pago y pago"*, *"Me preparo"*, *"Vivo el servicio"*, *"Recibo y entiendo el resultado"*, *"Hago seguimiento"*).

Usar la voz del usuario evita estructurar el benchmark según áreas internas de la empresa y hace visibles las caídas entre áreas.

---

## 4. Plantilla del Plan de Investigación (salida de Fase 1)

Presenta el plan de forma concisa para pedir aprobación del usuario:

```markdown
# Plan de Benchmark: [Nombre del tema]

## 1. Propósito, modo y alcance
- **Disparador y decisión:** ...
- **Modo acordado:** [Modo 1: Relevamiento / Modo 2: Táctico / Modo 3: Estratégico completo]
- **Tensión estratégica:** Paridad (...) vs. Diferenciación (...) *(si aplica)*
- **Lentes:** [Usuario final / B2B / otro] · **Horizonte:** [ej. 2027]
- **Insumos que ya tenemos:** [lista o "ninguno todavía"]

## 2. Dimensiones o Journey a evaluar
1. [Etapa o dimensión 1]
2. [Etapa o dimensión 2]
...

## 3. Mapa cerrado de referentes
| Grupo / Rol | Referentes seleccionados | Qué vamos a mirar / Etapas donde aporta |
| :--- | :--- | :--- |
| ... | ... | ... |

**Descartados y motivo:** [X por redundancia con Y; Z por segmento distinto...]

## 4. Estándar de métricas y rigor *(Modos 2 y 3)*
- **Métricas clave:** [definición operativa uniforme para comparar]
- **Reglas:** trazabilidad `[F-XX]`, vacíos como `No disponible en fuentes públicas`, confidenciales segregados.

## 5. Entregables de esta etapa
- [Lista exacta según el Modo elegido]
```

Espera confirmación explícita del usuario antes de pasar a Fase 2.

---

## 5. Archivo de estado en disco (`estado_benchmark.md`)

Si el proyecto **no** usa `brainme`, crea `estado_benchmark.md` al aprobar el plan y actualízalo al cerrar cada fase. Esto permite retomar el trabajo en otra sesión o cambiar de motor IA (Codex, Claude, Gemini) sin perder contexto ni duplicar códigos:

```markdown
# Estado del Benchmark

- **Tema:** [Nombre del proyecto]
- **Modo activo:** [1 / 2 / 3]
- **Fase actual:** [Fase 1 aprobada / Fase 2 Capa 1 / Fase 2 Capa 2 / Fase 3 / Fase 4 cerrada]
- **Último motor / fecha:** [Codex / Claude / Gemini · AAAA-MM-DD]
- **Contadores de códigos:** F-00 · P-00 · E-00 · INC-00

## Mapa cerrado (avance)
- [ ] Referente 1 (`02_fichas/referente_1.md`)
- [ ] Referente 2 (`02_fichas/referente_2.md`)

## Decisiones y pendientes abiertos
- ...
```
