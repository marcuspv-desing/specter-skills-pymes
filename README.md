# specter-skills-pymes

> **En desarrollo.** Las pruebas todavía no se han ejecutado. No uses estas skills con documentos importantes sin revisar cada resultado.

Skills abiertas de Claude en español para pymes, de Specter Control. Español neutro, sin suponer país, moneda ni tasa de impuesto.

**English summary:** Open Claude skills in Spanish for small businesses: PDF invoices to CSV with arithmetic checks, chats to task lists with source quotes, and draft replies to customer complaints that never promise anything the user did not authorize. In development; pilot tests have not been run yet. Independent project, not affiliated with Anthropic.

## Qué hace cada skill

| Skill | Qué hace | Qué no hace |
|---|---|---|
| `facturas-a-tabla` | Pasa facturas en PDF a un CSV y comprueba que base + impuesto - retenciones = total. Marca lo que no cuadra o no se lee. | No inventa datos ni corrige importes. |
| `chat-a-tareas` | Convierte un chat o una transcripción en tareas con responsable, fecha y cita del original. | No asigna responsables ni fechas que nadie dijo: pone "sin definir". |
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

## Resultados

Pendientes. Los casos, los resultados esperados y el método ya están publicados en [pruebas](pruebas/README.md), antes de ejecutar nada.

## Límites

- No sustituyen a un contador ni a un abogado.
- Claude puede equivocarse. Revisa cada resultado antes de usarlo, pagar o responder.
- Que una factura cuadre no significa que sea válida ni auténtica.
- Las skills no se conectan a otros servicios, pero Claude procesa los archivos que le das. Comprueba que puedes compartirlos.

## Colaborar

Lee [CONTRIBUTING.md](CONTRIBUTING.md). Licencia [MIT](LICENSE).

Proyecto independiente de Specter Control. No está afiliado a Anthropic ni cuenta con su respaldo. Claude es una marca de Anthropic.
