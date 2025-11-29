import pytest

from csvligero import (con_cabecera, desde_dicts, escribe, lee_lineas,
                       numeros, problemas)


def test_lee_lineas():
    assert lee_lineas("a,b\n1,2\n") == [["a", "b"], ["1", "2"]]


def test_lee_lineas_salta_las_blancas():
    assert lee_lineas("a\n\nb\n") == [["a"], ["b"]]


def test_lee_lineas_con_otro_separador():
    assert lee_lineas("a;b\n", sep=";") == [["a", "b"]]


def test_con_cabecera():
    filas = con_cabecera("id,nombre\n1,ana\n")
    assert filas == [{"id": "1", "nombre": "ana"}]


def test_con_cabecera_sin_filas():
    assert con_cabecera("id,nombre\n") == []


def test_con_cabecera_con_campos_de_menos():
    assert con_cabecera("a,b\n1\n") == [{"a": "1"}]


def test_con_cabecera_de_un_texto_vacio():
    with pytest.raises(ValueError):
        con_cabecera("   ")


def test_escribe():
    assert escribe([["a", "b"], [1, 2]]) == "a,b\n1,2\n"


def test_escribe_deshace_lo_que_lee_lineas_hace():
    texto = "a,b\n1,2\n"
    assert escribe(lee_lineas(texto)) == texto


def test_desde_dicts_pone_la_cabecera():
    assert desde_dicts([{"a": 1}]) == "a\n1\n"


def test_desde_dicts_respeta_el_orden_pedido():
    salida = desde_dicts([{"a": 1, "b": 2}], claves=["b", "a"])
    assert salida.splitlines()[0] == "b,a"


def test_desde_dicts_deja_el_hueco_vacio():
    assert desde_dicts([{"a": 1}], claves=["a", "b"]) == "a,b\n1,\n"


def test_desde_dicts_sin_registros():
    with pytest.raises(ValueError):
        desde_dicts([])


def test_numeros_convierte_la_columna():
    assert numeros([{"n": "1.5"}, {"n": "2"}], "n") == [1.5, 2.0]


def test_numeros_salta_los_huecos():
    assert numeros([{"n": ""}, {"n": "3"}], "n") == [3.0]


def test_problemas_encuentra_el_separador_metido():
    assert problemas([["a", "b,c"]]) == [(0, 1)]


def test_problemas_no_avisa_de_lo_que_esta_bien():
    assert problemas([["a", "b"]]) == []


def test_problemas_tambien_ve_los_saltos_de_linea():
    assert problemas([["a\nb"]]) == [(0, 0)]
