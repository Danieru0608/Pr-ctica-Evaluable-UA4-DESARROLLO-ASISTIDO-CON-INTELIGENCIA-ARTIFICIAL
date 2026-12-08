import pytest

from notas import anadir_alumno, buscar_alumno, califica, crear_bd, media


def test_media():
    assert media([5, 7, 9]) == 7.0
    assert media([10, 10]) == 10.0


def test_media_vacia():
    with pytest.raises(ValueError):
        media([])


def test_califica():
    assert califica(3) == "Insuficiente"
    assert califica(5) == "Suficiente"
    assert califica(6.5) == "Bien"
    assert califica(8) == "Notable"
    assert califica(9.5) == "Sobresaliente"


def test_califica_fuera_de_rango():
    with pytest.raises(ValueError):
        califica(-1)
    with pytest.raises(ValueError):
        califica(11)


def test_buscar_alumno():
    con = crear_bd()
    anadir_alumno(con, "Ana", 7.5)
    anadir_alumno(con, "Luis", 4.0)
    resultado = buscar_alumno(con, "Ana")
    assert resultado == [(1, "Ana", 7.5)]
