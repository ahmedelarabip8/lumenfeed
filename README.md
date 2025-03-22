# lumenfeed

Lee y escribe CSV sencillo sin dependencias.

## Uso

```python
from csvligero import con_cabecera

con_cabecera("id,nombre\n1,ana\n")  # [{"id": "1", "nombre": "ana"}]
```

## Estructura

```
csvligero.py  modulo principal
tests/        tests con pytest
docs/         notas de diseno
```
