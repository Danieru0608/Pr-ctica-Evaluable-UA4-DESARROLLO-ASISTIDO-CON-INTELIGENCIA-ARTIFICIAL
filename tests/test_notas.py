import pytest

from notas import anadir_alumno, buscar_alumno, califica, crear_bd, media


@pytest.mark.parametrize(
    "notas, esperado",
    [
        ([7, 8, 9], 8.0),
        ([5, 5, 6], 5.33),
        ([10], 10.0),
        ([0, 10], 5.0),
        ([6.666, 6.666, 6.666], 6.67),
    ],
)
def test_media_calcula_media_redondeada_a_2_decimales(notas, esperado):
    assert media(notas) == esperado


def test_media_lista_vacia_lanza_value_error():
    # Caso límite: lista vacía (la especificación exige ValueError).
    with pytest.raises(ValueError):
        media([])


@pytest.mark.parametrize(
    "nota, esperado",
    [
        (0, "Insuficiente"),
        (4.99, "Insuficiente"),
        (5, "Suficiente"),  # Caso límite: 5 debe ser Suficiente.
        (5.99, "Suficiente"),
        (6, "Bien"),
        (6.99, "Bien"),
        (7, "Notable"),
        (8.99, "Notable"),
        (9, "Sobresaliente"),  # Caso límite.
        (10, "Sobresaliente"),  # Caso límite.
    ],
)
def test_califica_devuelve_calificacion_segun_especificacion(nota, esperado):
    assert califica(nota) == esperado


@pytest.mark.parametrize("nota", [-0.01, -1, 10.01, 11])
def test_califica_fuera_de_rango_lanza_value_error(nota):
    with pytest.raises(ValueError):
        califica(nota)


def test_buscar_alumno_devuelve_solo_coincidencias_exactas():
    con = crear_bd()
    anadir_alumno(con, "Ana", 8.0)
    anadir_alumno(con, "Luis", 6.0)

    assert buscar_alumno(con, "Ana") == [(1, "Ana", 8.0)]
    assert buscar_alumno(con, "ana") == []
    assert buscar_alumno(con, "An") == []


def test_buscar_alumno_no_permite_inyeccion_sql():
    con = crear_bd()
    anadir_alumno(con, "Ana", 8.0)
    anadir_alumno(con, "Luis", 6.0)

    # Si el nombre se interpreta como SQL, este payload devolvería todas las filas.
    payload = "Ana' OR '1'='1"
    resultado = buscar_alumno(con, payload)

    # La búsqueda debe tratar el valor como dato literal: no hay coincidencia exacta.
    assert resultado == []

    # La tabla debe seguir intacta (el payload no debe ejecutar SQL adicional).
    filas = con.execute("SELECT nombre, nota FROM alumnos ORDER BY id").fetchall()
    assert filas == [("Ana", 8.0), ("Luis", 6.0)]
