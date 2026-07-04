import pytest

from comparador import mejor_precio, ordenar_por_precio


def test_mejor_precio_devuelve_el_mas_barato():
    precios = {"Tienda A": 1200.50, "Tienda B": 999.99, "Tienda C": 1050.00}
    assert mejor_precio(precios) == ("Tienda B", 999.99)


def test_mejor_precio_lista_vacia_lanza_error():
    with pytest.raises(ValueError):
        mejor_precio({})


def test_ordenar_por_precio():
    precios = {"Tienda A": 1200.50, "Tienda B": 999.99, "Tienda C": 1050.00}
    assert ordenar_por_precio(precios) == [
        ("Tienda B", 999.99),
        ("Tienda C", 1050.00),
        ("Tienda A", 1200.50),
    ]


def test_ordenar_por_precio_lista_vacia():
    assert ordenar_por_precio({}) == []
