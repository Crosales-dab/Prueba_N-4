def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar atleta")
    print("2. Buscar atleta")
    print("3. Eliminar atleta")
    print("4. Actualizar estado")
    print("5. Mostrar atletas")
    print("6. Salir")
    print("=====================================")

def leer_opc():
    while True:
        try:
            opc = int(input("Ingrese una opción: "))
            if 1 <= opc <= 6 :
                return opc
            print("La opción debe ser un número entre 1 y 6")
        except ValueError:
            print("La opción ingresada no es válida (Debe ingresar un número entre 1 y 6)")

def val_nombre (nombre):
    return nombre.strip() != ""

def val_edad (edad):
    edad = edad.strip()
    return edad.isdigit and int(edad) > 0

def val_rendimiento (rendimiento):
    return rendimiento.strip().isdigit()
