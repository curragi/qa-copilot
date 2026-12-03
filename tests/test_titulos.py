"""Tests de normalizar_titulo (escritos antes que la función: TDD)."""

from qa_copilot.titulos import normalizar_titulo


def test_titulo_normal():
    assert normalizar_titulo("reservar habitación") == "Reservar habitación"


def test_espacios_sobrantes():
    assert (
        normalizar_titulo("   reservar    una   habitación  ")
        == "Reservar una habitación"
    )


def test_cadena_vacia():
    # Decisión de diseño: una cadena vacía devuelve cadena vacía.
    assert normalizar_titulo("") == ""


def test_palabra_mayusculas():
    assert normalizar_titulo("reservar API de pagos") == "Reservar API de pagos"


def test_espacios():
    assert normalizar_titulo("   ") == ""
