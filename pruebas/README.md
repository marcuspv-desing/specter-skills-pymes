# Pruebas

Piloto de 15 casos ficticios, 5 por skill. Los resultados esperados están en [casos.py](casos.py) y se escribieron antes de ejecutar nada; el historial de Git lo muestra.

## Casos de desarrollo

La carpeta [desarrollo](desarrollo) contiene 3 casos ficticios aparte, que sirvieron para corregir las skills antes de la comparación. Se probaron con agentes de Sonnet que recibieron la skill de forma explícita y sin comparar con Claude solo: no demuestran ninguna mejora y no cuentan en los resultados.

## Método

- Cada caso se ejecuta una vez con el plugin y una vez sin él, en sesiones nuevas y separadas, con el mismo modelo, el mismo encargo y las mismas herramientas.
- No se nombra la skill en el encargo: si Claude no la activa por su cuenta, también queda registrado.
- Otra sesión evalúa cada resultado con los criterios de `casos.py`, sin saber si se usó la skill. Después una revisión manual comprueba los veredictos; cualquier corrección se publica.

## Regla de decisión, fijada de antemano

Una skill solo se presenta como lista si cumple las dos condiciones:

1. Con la skill se cumplen todos los criterios críticos de sus 5 casos.
2. Con la skill se cumplen más criterios en total que sin ella.

Si empata o empeora, se publica que no se demostró una mejora.

## Repetirlas

Consume uso de tu cuenta. Sin `--ejecutar` solo muestra cuántas sesiones serían.

```
python pruebas/generar_facturas.py
python pruebas/ejecutar.py --modelo claude-sonnet-5-6
python pruebas/ejecutar.py --modelo claude-sonnet-5-6 --ejecutar
```
