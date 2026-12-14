for c in range(1, 202):
    salida = ""
    if c % 3 == 0:
        salida += "pin"
    if c % 5 == 0:
        salida += "pon"
    
    # Si salida está vacía (False), imprime el número c
    print(salida or c)
