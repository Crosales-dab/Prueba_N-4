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
    return edad.isdigit() and int(edad) > 0

def val_rendimiento(rendimiento):
    try:
        valor = float(rendimiento.strip())
        return 0.0 <= valor <= 10.0
    except ValueError:
        return False

def agregar_atleta(lista_atletas):
    nombre = input("Ingrese el nombre completo del atleta: ").strip()
    edad = input("Ingrese la edad del atleta: ").strip()
    rendimiento = input("Ingrese el rendimiento del atleta (0.0 - 10.0): ").strip()

    if not val_nombre(nombre):
        print("El nombre no debe estar vacio ni solo ser espacios en blanco.")
        return
    if not val_edad(edad):
        print("La edad debe ser un entero mayor que cero.")
        return
    if not val_rendimiento(rendimiento):
        print("El rendimiento debe ser un número decimal entre 0.0 y 10.0 (incluidos)")
        return

    atleta = {
        "nombre" : nombre,
        "edad" : int(edad),
        "rendimiento" : float(rendimiento),
        "activo" : False,
    }

    lista_atletas.append(atleta)
    print(f"Se agregó al atleta: '{nombre}'")

def buscar_atleta(lista_atletas,nombre):
    for posicion, atleta in enumerate(lista_atletas):
        if atleta["nombre"] == nombre :
            return posicion
    return -1

def eliminar_atleta(lista_atletas,nombre):
    posicion = buscar_atleta(lista_atletas,nombre)
    if posicion == -1 :
        print(f"El atleta '{nombre}' no se encuentra registrado.")
    else:
        lista_atletas.pop(posicion)
        print(f"Se eliminó al atleta '{nombre}' correctamente.")

def actualizar_estado(lista_atletas):
    for atleta in lista_atletas:
        if atleta["rendimiento"] >= 7.5 :
            atleta["activo"] = True
        else:
            atleta["activo"] = False

def mostrar_atleta(atleta):
    if atleta["activo"]:
        estado = "ACTIVO"
    else:
        estado = "INACTIVO"

    print("Nombre:",atleta["nombre"])
    print("Edad:",atleta["edad"])
    print("Rendimiento:",atleta["rendimiento"])
    print("Estado:",estado)
    print("********************************************")

def mostrar_atletas(lista_atletas):
    actualizar_estado(lista_atletas)
    print("=== LISTA DE ATLETAS ===")

    if not lista_atletas:
        print("No hay atletas registrados")
    for atleta in lista_atletas:
        mostrar_atleta(atleta)

def main():
    lista_atletas = []
    ejecute = True

    while ejecute:
        mostrar_menu()
        opcion = leer_opc()

        match opcion:
            case 1: #Agregar atleta
                agregar_atleta(lista_atletas)
            case 2: #Buscar atleta
                if not lista_atletas:
                    print("No se encuentran atletas registrados.")
                else:
                    nombre = input("Ingrese el nombre del atleta a buscar: ").strip()
                    posicion = buscar_atleta(lista_atletas, nombre)
                    if posicion == -1:
                        print("No hay ningun atleta registrado con ese nombre.")
                    else:
                        print(f"Atleta encontrado en la posición: {posicion}")
                        mostrar_atleta(lista_atletas[posicion])

            case 3: #Eliminar atleta
                if not lista_atletas:
                    print("No se encuentran atletas registrados.")
                else:
                    nombre = input("Ingrese el nombre del atleta a eliminar: ").strip()
                    eliminar_atleta(lista_atletas, nombre)

            case 4: #Actualizar estado atleta
                if not lista_atletas:
                    print("No se encuentran atletas registrados.")
                else:
                    actualizar_estado(lista_atletas)
                    print("Atletas actualizados.")

            case 5: #Mostrar atletas 
                mostrar_atletas(lista_atletas)

            case 6: #Salida
                print("Gracias por usar el sistema. Vuelva Pronto.")
                ejecute = False

            case _:
                print("Opción ingresada no válida, por favor ingresar un número entre 1 y 6.")

#Inicialización del programa
main()            
