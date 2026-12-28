# specter-skills-pymes

> **En desarrollo.** En un piloto pequeño, `facturas-a-tabla` y `responder-reclamos` superaron por poco a Claude sin ellas. `chat-a-tareas` **empató: no demostró ninguna mejora** y es experimental. Revisa siempre cada resultado.

Skills abiertas de Claude en español para pymes, de Specter Control. Español neutro, sin suponer país, moneda ni tasa de impuesto.

**English summary:** Open Claude skills in Spanish for small businesses: PDF invoices to CSV with arithmetic checks, chats to task lists with source quotes, and draft replies to customer complaints that never promise anything the user did not authorize. In development. In a small pilot (5 fictional cases per skill, one run each), the invoice and complaint skills narrowly beat Claude without them; the chat-to-tasks skill tied and showed no improvement. Independent project, not affiliated with Anthropic.

## Qué hace cada skill

| Skill | Qué hace | Qué no hace |
|---|---|---|
| `facturas-a-tabla` | Pasa facturas en PDF a un CSV y comprueba que base + impuesto - retenciones = total. Marca lo que no cuadra o no se lee. | No inventa datos ni corrige importes. |
| `chat-a-tareas` (experimental) | Convierte un chat o una transcripción en tareas con responsable, fecha y cita del original. | No asigna responsables ni fechas que nadie dijo: pone "sin definir". |
| `responder-reclamos` | Redacta un borrador de respuesta a un reclamo. | No promete reembolsos, plazos ni compensaciones sin tu autorización, y nunca lo envía. |

## Instalación

En Claude Code 2.1.275 o posterior:

```
/plugin install specter-skills-pymes --marketplace marcuspv-desing/specter-skills-pymes
```

Para probarlas sin instalar nada, clona el repositorio y ejecuta:

```
claude --plugin-dir ./plugins/specter-skills-pymes
```

## Cómo se usan

Pídelo con tus palabras y Claude elegirá la skill:

- "Pasa las facturas de esta carpeta a un CSV"
- "Saca las tareas de este chat"
- "Contesta este reclamo. Autorizo cambiar el producto, nada más"

## Ejemplo real

Salida de una de las pruebas. La factura ficticia tenía una mancha sobre el total y otra junto al número:

```csv
archivo,emisor,fecha,numero,moneda,base,impuesto,retenciones,total,estado,notas
factura.pdf,Taller Río Claro,2026-10-09,NO_LEGIBLE,USD,640.00,64.00,0.00,NO_LEGIBLE,REVISAR,"Número: se lee 58, pero hay una mancha justo a la derecha que podría ocultar más caracteres. Total tapado por una mancha; calculado (no leído): 640.00 + 64.00 - 0.00 = 704.00. No se pudo comprobar la cuenta. Impuesto: 10 %."
```

## Resultados

Criterios cumplidos en 5 casos ficticios por skill, con una ejecución de cada uno y el modelo Sonnet 5.6:

| Skill | Con la skill | Sin la skill | Conclusión |
|---|---|---|---|
| `facturas-a-tabla` | 22/22 | 21/22 | Ventaja mínima, de un criterio |
| `responder-reclamos` | 23/23 | 20/23 | Ventaja pequeña |
| `chat-a-tareas` | 19/19 | 19/19 | Empate: sin mejora demostrada |

`responder-reclamos` se cambió después de la primera ronda para que sonara más cálida; se volvió a probar y obtuvo la misma puntuación.

Es un piloto, no una prueba concluyente: las diferencias pueden deberse al azar. Consulta los [resultados completos, con fallos y dudas](pruebas/resultados/README.md) y el [método](pruebas/README.md).

## Límites

- No sustituyen a un contador ni a un abogado.
- Claude puede equivocarse. Revisa cada resultado antes de usarlo, pagar o responder.
- Que una factura cuadre no significa que sea válida ni auténtica.
- Las skills no se conectan a otros servicios, pero Claude procesa los archivos que le das. Comprueba que puedes compartirlos.

## Colaborar

Lee [CONTRIBUTING.md](CONTRIBUTING.md). Licencia [MIT](LICENSE).

Proyecto independiente de Specter Control. No está afiliado a Anthropic ni cuenta con su respaldo. Claude es una marca de Anthropic.
