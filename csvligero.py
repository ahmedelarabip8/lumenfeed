"""CSV sencillo, sin comillas y sin dependencias."""

__all__ = ["con_cabecera", "escribe", "lee_lineas"]


def lee_lineas(texto, sep=","):
    """Parte el texto en filas de campos, saltando las lineas en blanco."""
    return [linea.split(sep) for linea in texto.splitlines() if linea.strip()]


def con_cabecera(texto, sep=","):
    """Lee el CSV tomando la primera fila como nombres de campo."""
    if not texto.strip():
        raise ValueError("el texto no tiene ni cabecera")
    filas = lee_lineas(texto, sep)
    cabecera = filas[0]
    return [dict(zip(cabecera, f)) for f in filas[1:]]


def escribe(filas, sep=","):
    """Escribe las filas como CSV, una linea por fila."""
    return "".join(sep.join(str(c) for c in f) + "\n" for f in filas)
