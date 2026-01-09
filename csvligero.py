"""CSV sencillo, sin comillas y sin dependencias."""

from __future__ import annotations

__all__ = ["con_cabecera", "desde_dicts", "escribe", "lee_lineas", "numeros",
           "problemas"]


def lee_lineas(texto: str, sep: str = ",") -> list[list[str]]:
    """Parte el texto en filas de campos, saltando las lineas en blanco."""
    return [linea.split(sep) for linea in texto.splitlines() if linea.strip()]


def con_cabecera(texto: str, sep: str = ",") -> list[dict]:
    """Lee el CSV tomando la primera fila como nombres de campo."""
    if not texto.strip():
        raise ValueError("el texto no tiene ni cabecera")
    filas = lee_lineas(texto, sep)
    cabecera = filas[0]
    return [dict(zip(cabecera, f)) for f in filas[1:]]


def escribe(filas: list, sep: str = ",") -> str:
    """Escribe las filas como CSV, una linea por fila."""
    return "".join(sep.join(str(c) for c in f) + "\n" for f in filas)


def desde_dicts(registros: list, claves: list | None = None,
                sep: str = ",") -> str:
    """Escribe una lista de diccionarios poniendo la cabecera delante."""
    if not registros:
        raise ValueError("registros no puede estar vacio")
    if claves is None:
        claves = list(registros[0])
    filas = [claves] + [[r.get(c, "") for c in claves] for r in registros]
    return escribe(filas, sep)


def numeros(registros: list, clave: str) -> list[float]:
    """Los valores de una columna como float, saltando los vacios."""
    salida = []
    for r in registros:
        bruto = str(r.get(clave, "")).strip()
        if bruto:
            salida.append(float(bruto))
    return salida


def problemas(filas: list, sep: str = ",") -> list[tuple]:
    """Las posiciones de los campos que llevan el separador dentro."""
    malos = []
    for i, f in enumerate(filas):
        for j, c in enumerate(f):
            if sep in str(c) or "\n" in str(c):
                malos.append((i, j))
    return malos
