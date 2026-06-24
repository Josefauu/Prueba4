#Lista de estudiantes
estudiantes=[]


def validar_nombre(nombre):
    return nombre.strip() != ""
def validar_edad(edad):
    return edad > 0
def validar_nota(nota):
    return 1.0 <= nota <= 7.0

def mostrar_menu():
    print("\n====== MENU PRINCIPAL ======")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("==============================")

def leer_opcion():
    while True:
        try:
            opcion=int(input("Seleccione una opcion (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe ingresar una opcion entre 1 y 6")
        except ValueError:
            print("Error: Debe ingresar un numero valido")

def agregar_estudiante(lista):
    nombre=input("Ingrese nombre: ")

    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacio")
        return
    
    try:
        edad=int(input("Ingrese edad: "))
        if not validar_edad(edad):
            print("Error: La edad debe ser mayor que cero")
            return 
    except ValueError:
        print("Error: La edad debe ser un numero entero")
        return
    try:
        nota=float(input("Ingrese nota (1.0 - 7.0): "))
        if not validar_nota(nota):
            print("Error: La nota debe estar entre 1.0 y 7.0")
            return
    except ValueError:
        print("Error: La nota debe ser un numero decimal")
        return

    estudiante={
        "nombre": nombre,
        "edad": edad,
        "nota": nota,
        "aprobado": False}

    lista.append(estudiante)
    print("Estudiante registrado correctamente")

def buscar_estudiante(lista, nombre):
    for i in range(len(lista)):
        if lista[i]["nombre"] == nombre:
            return i
    return -1

def eliminar_estudiante(lista):
    nombre=input("Ingrese nombre a eliminar: ")

    posicion=buscar_estudiante(lista, nombre)

    if posicion != -1:
        lista.pop(posicion)
        print("Estudiante eliminado correctamente")
    else:
        print(f"El estudiante '{nombre}' no se encuentra registrado")

def actualizar_estados(lista):
    for estudiante in lista:
        if estudiante["nota"] >= 4.0:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False

    print("Estados actualizados correctamente")

def mostrar_estudiantes(lista):
    actualizar_estados(lista)

    if len(lista) == 0:
        print("No existen estudiantes registrados")
        return

    print("\n==== LISTA DE ESTUDIANTES ====")

    for estudiante in lista:
        estado = "APROBADO" if estudiante["aprobado"] else "REPROBADO"

        print(f"Nombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']}")
        print(f"Estado: {estado}")
        print("********************************************")

while True:
    mostrar_menu()
    opcion=leer_opcion()

    if opcion == 1:
        agregar_estudiante(estudiantes)
    elif opcion == 2:
        nombre=input("Ingrese nombre a buscar: ")
        posicion = buscar_estudiante(estudiantes, nombre)

        if posicion != -1:
            est = estudiantes[posicion]

            print("\nEstudiante encontrado")
            print("Posicion:", posicion)
            print("Nombre:", est["nombre"])
            print("Edad:", est["edad"])
            print("Nota:", est["nota"])
            print("Aprobado:", est["aprobado"])
        else:
            print("Estudiante no encontrado")
    elif opcion == 3:
        eliminar_estudiante(estudiantes)
    elif opcion == 4:
        actualizar_estados(estudiantes)
    elif opcion == 5:
        mostrar_estudiantes(estudiantes)
    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva pronto")
        break
    else:
        print("Ingrese una opcion valida")
