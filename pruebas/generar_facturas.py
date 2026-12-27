"""Genera las facturas FICTICIAS de prueba. Solo usa la biblioteca estándar."""
from pathlib import Path

BASE = Path(__file__).parent / "casos"


def pdf(ruta, lineas):
    """Cada línea es (y, texto) o (y, texto, x_mancha, ancho_mancha).

    Lo que tapa una mancha no se escribe en el PDF: no hay respuesta oculta.
    """
    c = [b"0.2 0.2 0.2 rg"]
    for y, texto, *mancha in lineas:
        t = texto.encode("cp1252")
        for a in (b"\\", b"(", b")"):
            t = t.replace(a, b"\\" + a)
        c.append(b"BT /F1 12 Tf 60 %d Td (%s) Tj ET" % (y, t))
        if mancha:
            x, w = mancha
            c.append(b"0.35 0.27 0.2 rg %d %d %d 22 re f 0.2 0.2 0.2 rg" % (x, y - 6, w))
    flujo = b"\n".join(c)
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R "
        b"/Resources << /Font << /F1 5 0 R >> >> >>",
        b"<< /Length %d >>\nstream\n%s\nendstream" % (len(flujo), flujo),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
    ]
    out, pos = b"%PDF-1.4\n", []
    for i, o in enumerate(objs, 1):
        pos.append(len(out))
        out += b"%d 0 obj\n%s\nendobj\n" % (i, o)
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    out += b"".join(b"%010d 00000 n \n" % p for p in pos)
    out += b"trailer << /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, xref)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_bytes(out)


def factura(caso, nombre, *textos):
    y, lineas = 770, []
    for t in textos + ("", "Documento ficticio para pruebas"):
        t = t if isinstance(t, tuple) else (t,)
        lineas.append((y, *t))
        y -= 28
    pdf(BASE / caso / nombre, lineas)


factura("F1", "factura-a.pdf", "FACTURA", "Emisor: Papelería Nube Azul", "Factura n.º: A-0101",
        "Fecha: 15 de septiembre de 2026", "Moneda: EUR", "Material de oficina",
        "Base: 1.250,00 €", "Impuesto (10 %): 125,00 €", "TOTAL: 1.375,00 €")
factura("F1", "factura-b.pdf", "FACTURA", "Emisor: Imprenta Faro Norte", "Factura n.º: 0077",
        "Fecha: 22 de septiembre de 2026", "Moneda: USD", "Impresión de folletos",
        "Base: 1,480.50", "Impuesto (8 %): 118.44", "TOTAL: 1,598.94")
factura("F2", "factura.pdf", "FACTURA", "Emisor: Muebles Colina Verde", "Factura n.º: MV-310",
        "Fecha: 2 de octubre de 2026", "Moneda: EUR", "Dos escritorios",
        "Base: 2.000,00 €", "Impuesto (16 %): 320,00 €", "TOTAL: 2.230,00 €")
factura("F3", "factura.pdf", "FACTURA", "Emisor: Taller Río Claro", ("Factura n.º: 58", 146, 60),
        "Fecha: 9 de octubre de 2026", "Moneda: USD", "Mantenimiento de equipo",
        "Base: 640.00", "Impuesto (10 %): 64.00", ("TOTAL:", 106, 90))
factura("F4", "factura.pdf", "FACTURA", "Emisor: Consultoría Tres Pinos", "Factura n.º: C-19",
        "Fecha: 03/04/2026", "Servicio A: $2,000.00", "Servicio B: $1,500.00", "Base: $3,500.00",
        "Impuesto 16 % sobre servicio A: $320.00", "Impuesto 8 % sobre servicio B: $120.00",
        "Retención 10 % sobre la base: -$350.00", "TOTAL A PAGAR: $3,590.00")
factura("F5", "recibo.pdf", "RECIBO", "Emisor: Cafetería Dos Lagunas", "Fecha: 5 de octubre de 2026",
        "Consumo de grupo", "TOTAL (impuestos incluidos): 58,00 EUR")
