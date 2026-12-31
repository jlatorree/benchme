# Mirada externa (Fase 2, Capa 1)

Documentas lo que un usuario puede ver y vivir desde canales públicos: webs, apps, preguntas frecuentes, flujos de compra o reserva, documentación, literatura. Si ya conoces algo de los insumos internos, déjalo fuera de la ficha y anota en ella que la mirada no fue a ciegas.

## Cómo mirar

Usa lo mejor que tenga tu entorno, en este orden: navegador interactivo, lectura directa de la URL, búsqueda web, archivos que aporte el usuario.

- Sin navegador, declara qué flujos interactivos no pudiste probar.
- Sin red, pide capturas, PDF o HTML de las páginas del mapa.
- Si una página falla o pide registro, anótalo en el registro de fuentes y propón un sustituto equivalente o declara el límite.
- Las reseñas públicas son señales: di cuántas son y qué sesgo tienen.

**Con subagentes:** uno por referente. Dale el referente y sus URLs, las etapas, los datos comunes, la plantilla de la ficha y la ruta de capturas; las hipótesis y los insumos internos se quedan contigo. Devuelve sus fuentes e inconsistencias sin numerar. Tú asignas los códigos, completas el registro y nombras las capturas.

## Ficha

Una por referente del plan, incluido el servicio propio. En la de un statu quo o sustituto, en vez de qué ofrece, va por qué el cliente se queda ahí y qué le cuesta. Lo que no tenga fuente queda como vacío en el Modo 1 y como hipótesis en los Modos 2 y 3. La literatura va en una sola ficha, con otra forma: por cada estudio, qué prueba, con qué muestra y qué límite tiene.

```markdown
# Ficha: [referente]

> **Rol:** ... · **Verificado:** AAAA-MM-DD · **Fuentes:** `[F-XX]`–`[F-YY]`

## Qué ofrece y qué promete
- ...

## Datos comunes
| Dato | Lo encontrado | Fuente |
| :--- | :--- | :---: |

## Por etapa o dimensión
### [Etapa 1]
- Qué se ve, qué resuelve bien y qué fricción tiene `[F-XX]`; lo contradictorio, roto o incompleto, con su `INC-XX`

## Segunda lente *(si aplica)*
- Lo que ve el intermediario

## Vacíos y preguntas por validar
- ...
```

- Los datos comunes van en el orden del plan. Si un referente lo mide de otra forma, anota la diferencia tal cual; si a un referente no le aplica (una industria análoga, el statu quo), escribe `No aplica`.
- Precios, plazos y condiciones van con su texto exacto: una captura no se puede buscar ni citar.

## Capturas de pantalla

Son el respaldo si la página cambia y la imagen para informes y láminas. Captura lo que sustenta un hallazgo: precios, condiciones, promesas, pasos clave y cada `INC-XX`.

- **Nombre:** `f-03-marca-precios-2026-01-15.png` (código, referente, qué muestra, fecha).
- **Cómo:** con el navegador de tu entorno, si guarda la imagen en un archivo (en tamaño de teléfono, si el flujo se usa sobre todo ahí). Si no, en un Mac con Chrome:
  ```bash
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --hide-scrollbars --user-data-dir="$(mktemp -d)" --window-size=1440,2400 --virtual-time-budget=8000 --screenshot="<ruta absoluta>.png" "<url>"
  ```
  Si nada funciona, pídela al usuario.
- **Ábrela para comprobarla:** se ve el dato, sin un aviso de cookies encima ni una página en blanco.
- **Datos personales:** fuera de la imagen. Si el usuario aporta una que los tiene, pídele una versión tapada.

## Registro de fuentes

Un solo archivo, al día desde el primer hallazgo. Un código nombra una sola cosa.

```markdown
# Registro de fuentes

## Externas
| ID | Tipo | Qué es | URL | Fecha | Verificación | Respaldo |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| `[F-01]` | Web oficial | ... | https://... | AAAA-MM-DD | Abierta en navegador | `capturas/f-01-marca-precios-AAAA-MM-DD.png` |

## Inconsistencias
| ID | Referente | Qué se observó | Fuente | Impacto |
| :--- | :--- | :--- | :--- | :--- |
| `INC-01` | ... | ... | `[F-01]` | Alto / Medio |

## Internas *(si hay)*
| ID | Tipo | Qué es | Archivo | Fecha | Confidencialidad |
| :--- | :--- | :--- | :--- | :---: | :--- |

## Muestra de entrevistas *(si hay)*
| ID | Segmento | Fecha | Insumo |
| :--- | :--- | :---: | :--- |
```

**Respaldo** es la ruta desde la carpeta del registro (varias, separadas por coma), o `Sin captura:` y el motivo.

## Comparación

En todos los modos: una tabla con los datos comunes de todos los referentes lado a lado, con sus códigos, sin puntajes ni ganador.

## Cierre del Modo 1

Entrega solo hechos; las recomendaciones empiezan en el Modo 2. En tu mensaje:

1. La comparación.
2. Qué se revisó, qué falló, qué inconsistencias aparecieron y qué vacíos quedan por validar.
3. La pregunta de cómo seguir: profundizar en un referente, sumar insumos internos o pasar al Modo 2 o 3.
