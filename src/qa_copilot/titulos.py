def normalizar_titulo(texto: str) -> str:
    """Limpia espacios y pone en mayúscula la primera letra de un título.

    Quita los espacios del principio y del final, reduce los espacios
    repetidos a uno solo y convierte en mayúscula el primer carácter.
    Si el texto está vacío (o solo tiene espacios), devuelve "".
    """
    limpio = " ".join(texto.split())
    if not limpio:
        return ""
    return limpio[0].upper() + limpio[1:]
