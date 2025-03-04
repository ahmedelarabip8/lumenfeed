import pytest

from csvligero import con_cabecera, lee_lineas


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
