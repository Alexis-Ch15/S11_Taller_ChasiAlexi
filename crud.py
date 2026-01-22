notas = {}
def agregarNota(notas, titulo):
    if titulo in notas:
        print("La materia ya existe")
    else:
        contenido = float(input("Ingrese la nota: "))
        notas[titulo] = contenido

def verNotas(notas):
    if not notas:
        print("No existen Notas")
    else:
        for titulo, contenido in notas.items():
            print(f"{titulo} : {contenido}")

def editarNota(notas,titulo):
    if titulo in notas:
        nuevoContenido = float(input("Ingrese la nueva nota: "))
        notas[titulo] = nuevoContenido
        print("La nota se actualizo exitosamente: ")
    else:
        print("La materia no existe")

def eliminarNota(notas,titulo):
    if titulo in notas:
        del notas[titulo]
        print("La materia se ha eliminado exitosamente.")
    else:
        print("La materia no esta registrada")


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
                agregarNota(notas,titulo)
                print("La nota se agrego exitosamente")
            case 2:
                print("--Ver Nota--")
                verNotas(notas)
            case 3:
                print("--Editar Nota--")
                titulo = input("Ingrese el titulo de la nota a cambiar: ")
                editarNota(notas,titulo)
            case 4:
                print("--Eliminar Nota--")
                titulo =input("Ingrese el titulo a eliminar la nota: ")
                eliminarNota(notas,titulo)

            case 5:
                print("Saliendo...")
                break
            case _:
                print("Opcion incorrecta")
menuNotas()

