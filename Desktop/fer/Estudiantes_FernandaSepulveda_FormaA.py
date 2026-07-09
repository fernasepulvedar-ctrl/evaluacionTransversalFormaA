def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Elija una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Opción inválida. Debe estar entre 1 y 6.")
        except ValueError:
            print("Debe ingresar un número válido.")

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_edad(edad):
    try:
        edad = int(edad)
        return edad > 0
    except ValueError:
        return False

def validar_nota(nota):
    try:
        nota = float(nota)
        return 1.0 <= nota <= 7.0
    except ValueError:
        return False

def agregar_estudiante(lista):
    nombre = input("Ingrese nombre: ")
    if not validar_nombre(nombre):
        print("Nombre inválido.")
        return
    edad = input("Ingrese edad: ")
    if not validar_edad(edad):
        print("Edad inválida.")
        return
    nota = input("Ingrese nota: ")
    if not validar_nota(nota):
        print("Nota inválida.")
        return
    estudiante = {
        "nombre": nombre.strip(),
        "edad": int(edad),
        "nota": float(nota),
        "aprobado": False
    }
    lista.append(estudiante)
    print("Estudiante agregado correctamente.")

def buscar_estudiante(lista, nombre):
    for i, estudiante in enumerate(lista):
        if estudiante["nombre"] == nombre:
            return i
    return -1

def eliminar_estudiante(lista):
    nombre = input("Ingrese el nombre del estudiante a eliminar: ")
    pos = buscar_estudiante(lista, nombre)
    if pos != -1:
        lista.pop(pos)
        print(f"Estudiante '{nombre}' eliminado.")
    else:
        print(f"El estudiante '{nombre}' no se encuentra registrado.")

def actualizar_estados(lista):
    for estudiante in lista:
        estudiante["aprobado"] = estudiante["nota"] >= 4.0
def mostrar_estudiantes(lista):
    actualizar_estados(lista)
    print("=== LISTA DE ESTUDIANTES ===")
    for estudiante in lista:
        estado = "APROBADO" if estudiante["aprobado"] else "REPROBADO"
        print(f"Nombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']}")
        print(f"Estado: {estado}")
        print("********************************************")

def main():
    estudiantes = []
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        if opcion == 1:
            agregar_estudiante(estudiantes)
        elif opcion == 2:
            nombre = input("Ingrese el nombre a buscar: ")
            pos = buscar_estudiante(estudiantes, nombre)
            if pos != -1:
                est = estudiantes[pos]
                print(f"Posición: {pos}")
                print(f"Nombre: {est['nombre']}")
                print(f"Edad: {est['edad']}")
                print(f"Nota: {est['nota']}")
                print(f"Aprobado: {est['aprobado']}")
            else:
                print("Estudiante no encontrado.")
        elif opcion == 3:
            eliminar_estudiante(estudiantes)
        elif opcion == 4:
            actualizar_estados(estudiantes)
            print("Estados actualizados.")
        elif opcion == 5:
            mostrar_estudiantes(estudiantes)
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break
if __name__ == "__main__":
    main()