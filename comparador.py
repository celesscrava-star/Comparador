def mejor_precio(precios):
    """Recibe un dict {producto: precio} y devuelve (producto, precio) del más barato."""
    if not precios:
        raise ValueError("La lista de precios no puede estar vacia")
    return min(precios.items(), key=lambda item: item[1])


def ordenar_por_precio(precios):
    """Recibe un dict {producto: precio} y devuelve una lista de tuplas ordenada de menor a mayor precio."""
    return sorted(precios.items(), key=lambda item: item[1])


if __name__ == "__main__":
    precios = {
        "Tienda A": 1200.50,
        "Tienda B": 999.99,
        "Tienda C": 1050.00,
    }
    producto, precio = mejor_precio(precios)
    print(f"La mejor opcion es {producto} con ${precio}")
