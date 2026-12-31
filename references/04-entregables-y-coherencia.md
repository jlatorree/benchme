# Arquitectura de Entregables y Checklist de Coherencia

Guía para cerrar cada modo del skill `benchme` sin desfases entre fuentes, informe y presentación.

---

## 1. Qué entrega cada modo

### Modo 1 · Paquete de Relevamiento y Documentación
- Documento de alcance y mapa cerrado (`metodologia_y_alcance.md`).
- Fichas *Outside-In* por referente o grupo (con inconsistencias `INC-XX` y vacíos `No disponible en fuentes públicas`).
- Registro Centralizado de Fuentes (`registro_de_fuentes.md`).
- Resumen factual de cierre: qué se inspeccionó, qué bloqueos técnicos hubo, qué inconsistencias aparecieron y qué preguntas quedan listas para validar si se escala a Modo 2 o 3.

### Modo 2 · Informe Táctico de Benchmark
Todo lo del Modo 1, integrado en un documento ágil con:
1. Contexto y alcance.
2. Diagnóstico en 3 tiempos (propio y competidor clave) con causa raíz.
3. Brechas prioritarias y decisiones (*Eliminar / Reducir / Incrementar / Crear*).
4. Acciones recomendadas (`Ahora` vs. `Siguiente`), dueños y qué falta confirmar.

### Modo 3 · Informe Madre Estratégico (canon) + Storyframe opcional
El **informe madre** es la fuente de verdad trazable del estudio. Estructura recomendada:
1. **Resumen ejecutivo:** mandato estratégico (paridad vs. diferenciación), 4–6 hallazgos centrales (en lenguaje directo) y nota de confidencialidad.
2. **Metodología y alcance:** fuentes trianguladas (desglosando externas, estudios científicos, entrevistas y campo), criterios de referentes y glosario.
3. **Diagnóstico comparativo:** causa raíz propio vs. competidor, doble lente (si aplica), curva comparativa + decisiones, mapa de posicionamiento **con porqués estructurales**.
4. **Insights humanos como hilo conductor:** los 4–6 insights que filtran las mejores prácticas + tabla de evidencia encadenada a decisiones.
5. **Valor para el negocio y hoja de ruta:** qué gana el negocio (hipótesis), journey ideal, horizontes (`Ahora / Siguiente / Después`), dueños y disciplinas, habilitadores de otras áreas, anti-patrones y descartes.
6. **Mirada a futuro y decisiones abiertas:** señales de futuro (si aplica) y cierre con **qué queda claro** y **qué falta confirmar** (roles, inversión/esfuerzo, medición).

---

## 2. Paso de Informe Madre a Presentación (Storyframe primero)

Si el usuario pide llevar el benchmark a una presentación ejecutiva:
1. **Nunca pases directo del informe largo a láminas densas.** Escribe primero un **Storyframe** (guion narrativo acto por acto con el mensaje de cada lámina y qué decisión busca).
2. **Si los insights o fechas evolucionan al iterar la presentación:** anota explícitamente cualquier diferencia respecto del informe madre para decidir con el usuario si se sincroniza el informe. Nunca dejes dos versiones contradiciéndose en silencio.
3. **Pies con honestidad epistémica:** en cada lámina con cifras o juicios, conserva el matiz de origen (*"estudios internacionales, no locales"*, *"valoración cualitativa del equipo"*, *"hipótesis por validar"*, *"las fallas son casos reportados"*).

---

## 3. Verificación automática + Checklist final de coherencia

Antes de entregar el cierre de Fase 2 o Fase 4:

1. **Verificación determinista (si el entorno tiene terminal con Python 3):**
   ```bash
   python3 "<carpeta-del-skill>/scripts/validar_benchme.py" "<carpeta-del-proyecto>"
   ```
   Resuelve todos los errores (`[ERROR]`) y revisa las advertencias (`[AVISO]`) antes de entregar.

2. **Checklist manual de coherencia (siempre; obligatorio si no hubo terminal):**
   - [ ] **Trazabilidad completa:** toda cifra, fecha y afirmación factual remite a un código real (`[F-XX]`, `[P-XX]`, `[E-XX]`) del Registro de Fuentes.
   - [ ] **Cero contradicciones internas:** el número de acciones, las fechas de horizontes (`Ahora / Siguiente / Después`), las cifras clave y los nombres de sedes/servicios coinciden en todas las secciones.
   - [ ] **Honestidad epistémica visible:** los datos internacionales, las valoraciones cualitativas, las muestras no probabilísticas y las hipótesis del equipo están claramente identificados como tales.
   - [ ] **Confidencialidad intacta:** cero nombres propios de entrevistados y cero métricas internas sensibles fuera del Anexo de Uso Interno.
   - [ ] **Cierre accionable:** incluye explícitamente lo que se deja fuera (descartes), lo que se evita (anti-patrones) y lo que falta confirmar para pasar a ejecución (roles, esfuerzo/inversión, medición).
   - [ ] **Estado en disco actualizado:** `estado_benchmark.md` (o `tablero.md` + bitácora si el proyecto usa `brainme`) refleja la fase cerrada y los contadores al día.
