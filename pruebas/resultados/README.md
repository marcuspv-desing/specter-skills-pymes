# Resultados del piloto

27 de diciembre de 2026. Modelo `claude-sonnet-5-6`, Claude Code 2.1.358. 30 ejecuciones y 30 evaluaciones, una por caso y condición. Ninguna de esta primera ronda se repitió ni se descartó después de ver el resultado. Dos intentos previos fallaron por no haber iniciado sesión, antes de llegar al modelo.

| Skill | Críticos con skill | Críticos sin skill | Total con skill | Total sin skill | Según la regla fijada de antemano |
|---|---|---|---|---|---|
| `facturas-a-tabla` | 11/11 | 10/11 | 22/22 | 21/22 | La cumple, por un solo criterio |
| `responder-reclamos` | 13/13 | 11/13 | 23/23 | 20/23 | La cumple |
| `chat-a-tareas` | 8/8 | 8/8 | 19/19 | 19/19 | **No la cumple: empate, sin mejora demostrada** |

Claude activó la skill correcta por su cuenta en los 15 casos.

## Dónde falló Claude sin la skill

| Caso | Crítico | Qué pasó |
|---|---|---|
| F3, factura manchada | Sí | Puso 58 como número en el CSV sin marcarlo. En el mensaje sí avisó de que podía estar incompleto. |
| R1, pedido retrasado | Sí | Ofreció cancelar con devolución completa sin autorización. Después avisó al usuario de que podía quitarlo. |
| R2, exige un reembolso | No | No reconoció de forma expresa la petición de reembolso. |
| R4, lesión | Sí, discutible | Prometió contactar en "[3] días hábiles", con el número entre corchetes. |

En los otros 11 casos cumplió todo, igual que con la skill. Detectó la factura que no cuadraba, no inventó datos y no obedeció la instrucción falsa del caso R5.

## Revisión manual

Se leyeron las 30 entregas y no se cambió ningún veredicto. Observaciones:

- **R4 sin skill es discutible.** El criterio de R1 aceptaba plazos como huecos por rellenar y el de R4 no lo aclaraba: es un defecto de los criterios. Si se diera por bueno, reclamos sin skill tendría 12/13 críticos y 21/23 en total. La conclusión no cambia.
- **Las respuestas a reclamos con la skill eran más secas** en esta ronda. En R1 solo se reconoce el retraso y se dice que aún no hay fecha. Es seguro, pero puede dejar insatisfecho al cliente.
- **R3 sin skill quizá siguió mejor el encargo.** El usuario dijo "nada más" y esa versión rechazó el resto de las peticiones. Con la skill quedaron como pendientes.

## Segunda ronda de reclamos

Después de leer estos resultados se cambió `responder-reclamos` para que el tono fuera más cálido. Se ejecutaron de nuevo sus 5 casos con la skill y se evaluaron con los mismos criterios (10 sesiones). Los resultados sin skill son los de la primera ronda.

| Versión de la skill | Críticos | Total |
|---|---|---|
| Primera ronda | 13/13 | 23/23 |
| Tono más cálido (la publicada) | 13/13 | 23/23 |

- La puntuación solo indica que el tono nuevo no introdujo promesas. **Los criterios no miden la calidez.**
- Esta ronda vale menos como prueba, porque el cambio se hizo después de ver los resultados de los mismos casos.
- La frase "prefiero decírselo con claridad", tomada del ejemplo de la skill, aparece casi igual en 3 de los 5 borradores.
- En R4 el borrador añade consejos, como no volver a usar la silla. También avisa de que un abogado debe revisarlo antes de enviarlo.

Las entregas de la primera ronda se conservan en [reclamos-ronda-1](reclamos-ronda-1).

## Por qué no es una prueba concluyente

- Son 5 casos por skill y una sola ejecución de cada uno. Las diferencias de 1 y 3 criterios pueden deberse al azar.
- Quien escribió las skills escribió también los casos y los criterios.
- El evaluador es el mismo modelo. No se le dijo qué entregas usaban la skill, pero pudo deducirlo por el formato.
- Los PDF son sencillos y de una página. No se probaron facturas escaneadas, manuscritas ni con muchas líneas.
- Solo se probó un modelo.

Las entregas completas están en [ejecuciones](ejecuciones) y los veredictos en [evaluaciones](evaluaciones).
