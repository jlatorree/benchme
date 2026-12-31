# Encuadre y plan (Fases 0 y 1)

## Preguntas de la Fase 0

Haz en un solo mensaje las que el usuario aún no respondió:

- **Decisión:** ¿qué dispara este benchmark y qué decisión debe habilitar? (igualar un estándar, diferenciarse, diseñar un flujo nuevo, priorizar)
- **Audiencia y horizonte:** ¿quién lo leerá y para qué periodo se decide?
- **Lentes:** ¿basta la mirada del usuario final o importa también un intermediario (socio, distribuidor, vendedor)?
- **Qué ya existe:** ¿tienes webs que quieras revisar, entrevistas, visitas, estudios anteriores o capturas?
- **Hipótesis:** ¿qué crees que vamos a encontrar? Dos o tres, antes de ver nada mío.
- **Profundidad:** ¿documentar primero (Modo 1), diagnóstico rápido (Modo 2) o estudio completo (Modo 3)?
- **Límites:** ¿qué datos son confidenciales y qué queda fuera?

Las hipótesis se guardan textuales en el plan, para contrastarlas después. Si no tiene, anótalo y sigue.

## Mapa cerrado

Pocos referentes, mirados a fondo. Elige los roles que la decisión necesita:

| Rol | Para qué entra |
| :--- | :--- |
| **Competidor local** | Fija el estándar que hoy percibe el usuario |
| **Par estructural** | Comparte modelo de negocio, regulación o perfil de usuario |
| **Referente global** | Muestra hasta dónde llega el modelo |
| **Especialista** | Sobresale en una etapa concreta |
| **Statu quo o sustituto** | Lo que haría el cliente si la oferta no existiera: nada, resolverlo por su cuenta o usar algo de otra categoría |
| **Industria análoga** | Resuelve mejor una fricción que también existe aquí (Modo 3, o si el problema lo pide) |
| **Literatura** | Estudios que prueban o desmienten una solución: 5 a 10 (Modo 3, o decisiones de alto riesgo) |

**Tope total, sin contar literatura:** Modo 1, hasta 6 o la lista que trae el usuario; Modo 2, 3 a 5; Modo 3, 6 a 8. Si el usuario quiere más, dile cuánta profundidad se pierde y decidan juntos.

- Si el benchmark es para un servicio que ya existe, ese servicio también se documenta desde afuera, con las mismas etapas y datos comunes. No cuenta en el tope.
- Todo mapa incluye al menos un statu quo o sustituto, también cuando el usuario trae su lista. No cuenta en el tope.
- Cada referente dice en qué etapa o dimensión aporta. Su ficha cubre esas etapas; la del servicio propio y la del competidor local, todas. Si dos aportan lo mismo, queda uno.
- Anota de 1 a 3 descartados con su motivo: responde por adelantado al "¿y por qué no miraron a X?".
- Una lista que trae el usuario es el mapa; propón ajustes solo ante un vacío claro.

## Journey

Para un servicio o experiencia, define de 5 a 8 etapas en primera persona y con la voz del usuario ("Entiendo cuánto voy a pagar", en vez de "Cotización"). Salen del servicio que se estudia y dejan ver lo que se pierde entre áreas. Para un producto puntual bastan dimensiones.

## Datos comunes

De 3 a 5 datos que se buscan igual en cada referente, en todos los modos, para poder comparar sin volver a las webs:

- Elígelos por la decisión del estudio y porque se vean desde afuera.
- Define unidad y condiciones ("plazo de entrega: días hábiles desde el pago hasta la puerta, en la capital").
- Son un mínimo: cada ficha recoge además lo particular.
- Si después hace falta otro, acuérdalo con el usuario y complétalo en las fichas ya hechas.

## Plantilla del plan

```markdown
# Plan de benchmark: [tema]

## Propósito
- **Decisión que habilita:** ...
- **Modo:** ... · **Audiencia:** ... · **Horizonte:** ...
- **Paridad y diferenciación:** qué basta con igualar y dónde se busca ser distinto *(si aplica)*
- **Lentes:** ...
- **Fuera de alcance:** ...

## Journey o dimensiones
1. ...

## Mapa cerrado
| Referente | Rol | Etapas donde aporta |
| :--- | :--- | :--- |
| [Servicio propio, si existe] | Punto de partida | Todas |
| [No hacer nada o sustituto] | Statu quo o sustituto | ... |

**Descartados:** [referente: motivo]

## Datos comunes
| Dato | Definición, unidad y condiciones |
| :--- | :--- |

**Otras métricas y glosario** *(Modos 2 y 3)*: ...

## Insumos internos (cerrados hasta la Capa 2)
- [qué es · dónde está · si es confidencial]

## Hipótesis iniciales del equipo (textuales)
- ...

## Qué se entrega
- ...
```

## Plantilla del estado

Se crea al aprobar el plan. Es lo que lee otra sesión u otro agente para continuar; el avance se ve en las fichas y los códigos en el registro.

```markdown
# Estado del benchmark: [tema]

- **Modo:** ...
- **Fase:** [última cerrada y en curso]
- **Qué sigue:** ...
- **Última sesión:** [Claude Code / Codex / Antigravity · AAAA-MM-DD]

## Decisiones del usuario
- [qué aprobó, corrigió o validó · quién · AAAA-MM-DD]

## Dudas abiertas
- [pregunta · qué frena · quién responde · qué se asume mientras tanto]
```

Con brainme, lo mismo va en `tablero.md`: modo, fase y decisiones en Lo vigente; las dudas y lo que sigue, en sus secciones.
