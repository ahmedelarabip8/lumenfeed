"""Mide la lectura de un CSV grande.

Se ejecuta desde la raiz del repo para que `csvligero` este en la ruta:

    python -m bench.medir
"""
import random
import time

from csvligero import con_cabecera, desde_dicts


def main():
    registros = [{"id": i, "grupo": random.randrange(50),
                  "valor": round(random.random(), 4)}
                 for i in range(100000)]
    texto = desde_dicts(registros)
    arranque = time.perf_counter()
    leidos = con_cabecera(texto)
    print("%d filas en %.3f s" % (len(leidos), time.perf_counter() - arranque))
    print("%d caracteres de CSV" % len(texto))


if __name__ == "__main__":
    main()
