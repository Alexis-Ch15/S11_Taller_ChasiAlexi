notas = {}
def agregarNota(notas, titulo,contenido):
    notas[titulo] = contenido

def verNotas(notas):
    if not notas:
        print("No existen Notas")
    else:
        for titulo, contenido in notas.items():
            print(f"{titulo} : {contenido}")

def editarNota(notas,nuevoContenido):

    titulo =(input("Ingrese el titulo: "))
    if titulo in notas:
        notas[titulo] = nuevoContenido
        print("La nota se actualizo exitosamente: ")
    else:
        print("La materia no existe")

def eliminarNota(notas,eliminarContenido):
    notas.pop(eliminarContenido)


def menuNotas():
    while True:
        print("###MENU NOTAS")
        print("1. Agregar nota")
        print("2. Ver Nota")
        print("3. Editar Nota")
        print("4. Eliminar Nota")
        print("5. Salir")

        opcion=int(input("Ingrese una opcion: "))
        match opcion:
            case 1:
                print("--Agregar Nota--")
                titulo = input("Ingrese el titulo de la nota: ")
                contenido = float(input("Ingrese el contendido de la nota: "))
                agregarNota(notas,titulo,contenido)
                print("La nota se agrego exitosamente")
            case 2:
                print("--Ver Nota--")
                verNotas(notas)
            case 3:
                print("--Editar Nota--")
                nuevoContenido = float(input("Ingrese la nueva nota: "))
                editarNota(notas,nuevoContenido)
            case 4:
                print("--Eliminar Nota--")
                eliminarContenido =input("Ingrese el titulo a eliminar la nota: ")
                eliminarNota(notas,eliminarContenido)
            case 5:
                print("Saliendo...")
                break
            case _:
                print("Opcion incorrecta")
menuNotas()
