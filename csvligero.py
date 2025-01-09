def lee_lineas(texto, sep=","):
    """Parte el texto en filas de campos, saltando las lineas en blanco."""
    return [linea.split(sep) for linea in texto.splitlines() if linea.strip()]
